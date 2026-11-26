"""Versioned configuration storage with atomic replacement."""

import json
import os
import tempfile
from pathlib import Path
import shutil
import uuid


def preserve_invalid(path):
    path = Path(path)
    backup = path.with_name(path.name + ".invalid-" + uuid.uuid4().hex[:10] + ".bak")
    shutil.copy2(path, backup)
    return str(backup)


def read_document(path):
    with open(path, encoding="utf-8") as stream:
        data = json.load(stream)
    if not isinstance(data, dict):
        raise ValueError("El archivo de configuración debe contener un objeto")
    return data


def atomic_write(path, data):
    path = Path(path)
    name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, prefix=path.name + ".", suffix=".tmp", delete=False
        ) as stream:
            name = stream.name
            json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)
