"""Validate local dependencies before importing Windows application code."""

import importlib
import socket
import sys
import argparse
import json
import os
import urllib.request
import webbrowser
from pathlib import Path


def check_environment(check_port=True, port=8080):
    problems = []
    if sys.platform != "win32":
        problems.append("Se requiere Windows")
    if sys.version_info[:2] != (3, 15):
        problems.append("Esta distribución se valida con Python 3.15")
    for module in ("flask", "numpy", "mss", "werkzeug"):
        try:
            importlib.import_module(module)
        except (ImportError, OSError) as exc:
            problems.append(f"Dependencia {module}: {exc}. Ejecuta instalar.bat")
    if check_port:
        try:
            with socket.socket() as probe:
                probe.bind(("127.0.0.1", port))
        except OSError:
            problems.append(
                f"Puerto {port} ocupado. Cierra la instancia anterior o la aplicación que lo utiliza"
            )
    return problems


def existing_instance(directory):
    try:
        descriptor = json.loads((Path(directory) / "instance.json").read_text(encoding="utf-8"))
        port = descriptor["port"]
        if type(port) is not int or not 1024 <= port <= 65535:
            return None
        url = f"http://127.0.0.1:{port}"
        with urllib.request.urlopen(url + "/api/instance", timeout=1) as response:
            identity = json.load(response)
        if identity.get("application") == "rinotrigger" and identity.get("id") == descriptor.get("id"):
            return url
    except OSError, ValueError, KeyError, TypeError:
        pass
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument(
        "--data-dir",
        default=str(Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "RinoTrigger" / "data"),
    )
    options, _ = parser.parse_known_args()
    if not 1024 <= options.port <= 65535:
        raise SystemExit("Puerto entre 1024 y 65535")
    if not any(arg in sys.argv for arg in ("--wait-parent", "--check", "--check-dependencies", "--demo")):
        existing = existing_instance(options.data_dir)
        if existing:
            print("Instancia existente: " + existing)
            if "--open" in sys.argv:
                webbrowser.open(existing)
            raise SystemExit(0)
    issues = check_environment(
        check_port=not any(arg in sys.argv for arg in ("--wait-parent", "--check-dependencies", "--demo")),
        port=options.port,
    )
    if issues:
        print("\n".join(issues), flush=True)
        raise SystemExit(1)
    if "--check" in sys.argv or "--check-dependencies" in sys.argv:
        print("Entorno preparado")
    elif "--demo" in sys.argv:
        from demo import main

        main()
    else:
        from app import main

        main()
