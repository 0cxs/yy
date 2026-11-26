"""Local demonstration. No capture worker or native input operations."""

from pathlib import Path
import os
import time
import numpy as np
from rinotrigger import state, configuration
from rinotrigger.api import app


def configure():
    state.DEMO = True
    root = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "RinoTrigger" / "demo"
    root.mkdir(parents=True, exist_ok=True)
    state.CFG_PATH = str(root / "config.json")
    configuration.load()
    state.OPERATIONS.configure_history(root / "operations.json")
    state.ST.update(loop=True, game=False, flags=0, fps=30, why="Demostración: sin captura ni entrada")
    original = app.view_functions["status"]

    def status():
        state.ST["last"] = time.perf_counter()
        region = state.CFG["region"]
        frame = np.zeros((region, region, 3), dtype=np.uint8)
        frame[:, :, 2] = 70
        frame[region // 3 : 2 * region // 3, region // 3 : 2 * region // 3] = [255, 70, 85]
        state.ST["pv"] = frame
        return original()

    app.view_functions["status"] = status


def main():
    configure()
    print("DEMOSTRACIÓN: http://127.0.0.1:8092 · sin captura ni entradas", flush=True)
    app.run(host="127.0.0.1", port=8092, threaded=True, use_reloader=False)


if __name__ == "__main__":
    main()
