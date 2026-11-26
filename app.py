import sys, threading, logging, time, argparse, os, webbrowser
from pathlib import Path
from logging.handlers import RotatingFileHandler
from rinotrigger import state
from rinotrigger.schema import VER
from rinotrigger.configuration import load, save
from rinotrigger.windows import is_admin, wait_for_parent
from rinotrigger.lifecycle import supervisor, run_monitor
from rinotrigger.api import app
from rinotrigger.installation import configure_storage, InstanceLock
from persistence import atomic_write


def main():
    if "--wait-parent" in sys.argv:
        i = sys.argv.index("--wait-parent")
        pid = int(sys.argv[i + 1])
        del sys.argv[i : i + 2]
        if not wait_for_parent(pid):
            raise SystemExit("La instancia anterior no terminó; no se iniciará otra")
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--data-dir")
    parser.add_argument("--open", action="store_true")
    options, _ = parser.parse_known_args()
    if not 1024 <= options.port <= 65535:
        raise SystemExit("Puerto entre 1024 y 65535")
    data_root = configure_storage(options.data_dir)
    ownership = InstanceLock(data_root)
    if not ownership.acquire():
        raise SystemExit("Ya hay una instancia usando esta carpeta de datos")
    handler = RotatingFileHandler(data_root / "app.log", maxBytes=1000000, backupCount=3, encoding="utf-8")
    logging.basicConfig(
        level=logging.INFO, handlers=[handler], format="%(asctime)s %(levelname)s %(message)s"
    )
    logging.getLogger("werkzeug").setLevel(logging.ERROR)
    load()
    state.OPERATIONS.configure_history(Path(state.CFG_PATH).parent / "operations.json")
    print(f"[i] RinoTrigger v{VER} | menu: http://127.0.0.1:{options.port}", flush=True)
    print(
        f"[i] admin: {'SI' if is_admin() else 'NO'} | inyeccion: {state.CFG['inject']} "
        f"| perfil: {state.CFG['profile']}",
        flush=True,
    )
    print(
        f"[i] activación VK {state.CFG['act_vk']} | perfil VK {state.CFG['profile_vk']} | on/off VK {state.CFG['toggle_vk']}",
        flush=True,
    )
    from werkzeug.serving import make_server

    try:
        server = make_server("127.0.0.1", options.port, app, threaded=True)
    except OSError, SystemExit:
        ownership.close()
        logging.error("No se puede abrir el puerto %s; el monitor no se ha iniciado", options.port)
        raise SystemExit(1)
    atomic_write(data_root / "instance.json", dict(id=state.INSTANCE_ID, port=options.port, pid=os.getpid()))
    server.timeout = 0.5
    if options.open:
        webbrowser.open(f"http://127.0.0.1:{options.port}")
    try:
        state.WORKER = threading.Thread(target=run_monitor, daemon=True, name="monitor")
        state.WORKER.start()
        threading.Thread(target=supervisor, daemon=True, name="supervisor").start()
        while not state.STOP.is_set():
            server.handle_request()
    except KeyboardInterrupt:
        pass
    finally:
        state.DRAINING = True
        state.STOP.set()
        deadline = time.monotonic() + 5
        operations_stopped = state.OPERATIONS.shutdown()
        shutdown = {"operations_stopped": operations_stopped, "pending_threads": []}
        server.server_close()
        for worker in threading.enumerate():
            if worker is not threading.current_thread():
                worker.join(timeout=max(0, deadline - time.monotonic()))
                if worker.is_alive():
                    shutdown["pending_threads"].append(worker.name)
        shutdown["configuration_saved"] = save()
        shutdown["save_error"] = state.SAVE_ERROR
        ownership.close()
        logging.info("Resultado del cierre: %s", shutdown)
        if shutdown["pending_threads"] or not shutdown["configuration_saved"]:
            print("Cierre incompleto; consulta app.log:", shutdown, flush=True)


if __name__ == "__main__":
    main()
