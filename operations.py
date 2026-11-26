"""Bounded, cancellable single-operation executor."""

import logging
import copy
import threading
import time
import uuid
from pathlib import Path
from rinotrigger.contracts import OperationResult, Outcome
from persistence import atomic_write, read_document
from contextvars import ContextVar

operation_context = ContextVar("operation_context", default=None)


class CancelledOperation(RuntimeError):
    pass


def outcome(message: str, status: Outcome = "success") -> OperationResult:
    return {"outcome": status, "message": message}


class OperationManager:
    def __init__(self):
        self.lock = threading.RLock()
        self.records = {}
        self.thread = None
        self.cancel = threading.Event()
        self.current = None
        self.history_path = None

    def start(self, function, name="operation"):
        with self.lock:
            if self.thread and self.thread.is_alive():
                raise RuntimeError("Ya hay una operación en curso")
            self.cancel.clear()
            key = uuid.uuid4().hex
            self.current = key
            self.records[key] = dict(
                id=key,
                name=name,
                state="running",
                result=None,
                error="",
                started=time.time(),
                applied=False,
                persisted=False,
                phase="queued",
                cancel_requested=False,
            )
            while len(self.records) > 50:
                del self.records[next(iter(self.records))]

            def run():
                try:
                    result = function()
                    with self.lock:
                        record = self.records[key]
                        cancelled = self.cancel.is_set() and not record["applied"]
                        record.update(
                            state="cancelled" if cancelled else "completed",
                            result=result,
                            outcome="cancelled"
                            if cancelled
                            else result.get("outcome", "success")
                            if isinstance(result, dict)
                            else "success",
                        )
                except CancelledOperation:
                    with self.lock:
                        self.records[key].update(state="cancelled", outcome="cancelled")
                except Exception as exc:
                    logging.exception("Operación %s fallida", name)
                    with self.lock:
                        self.records[key].update(state="failed", outcome="failure", error=str(exc))
                finally:
                    with self.lock:
                        self.records[key]["finished"] = time.time()
                    self.save_history()

            self.thread = threading.Thread(target=run, name="operation", daemon=True)
            self.thread.start()
            return key

    def configure_history(self, path):
        self.history_path = Path(path)
        try:
            import json

            data = json.loads(self.history_path.read_text(encoding="utf-8"))
            rows = data.get("records", []) if isinstance(data, dict) else data
            if not isinstance(rows, list):
                return
            with self.lock:
                for row in rows[-50:]:
                    if not isinstance(row, dict) or not isinstance(row.get("id"), str):
                        continue
                    if row.get("state") == "running":
                        row.update(state="failed", outcome="failure", error="Interrumpida al cerrar")
                    self.records[row["id"]] = row
        except OSError, ValueError:
            pass

    def save_history(self):
        if self.history_path is None:
            return
        keys = (
            "id",
            "name",
            "state",
            "outcome",
            "phase",
            "started",
            "finished",
            "applied",
            "persisted",
            "cancel_requested",
        )
        with self.lock:
            rows = [{k: r.get(k) for k in keys} for r in list(self.records.values())[-50:]]
        try:
            atomic_write(self.history_path, {"version": 1, "records": rows})
        except OSError:
            logging.exception("No se pudo guardar el historial de operaciones")

    def apply(self, function):
        """Cancellation and the commit boundary share one lock."""
        with self.lock:
            if self.cancel.is_set():
                raise CancelledOperation("Cancelada antes de aplicar")
            if self.current and self.records[self.current]["state"] == "running":
                self.records[self.current]["phase"] = "applying"
            key = self.current
        token = operation_context.set(key)
        try:
            result = function()
            self.mark(applied=True, phase="applied")
            return result
        finally:
            operation_context.reset(token)

    def authorized(self):
        with self.lock:
            active = self.thread and self.thread.is_alive()
            return not active or operation_context.get() == self.current

    def mark(self, **changes):
        key = operation_context.get()
        with self.lock:
            if key in self.records:
                self.records[key].update(changes)

    def request_cancel(self, key):
        with self.lock:
            record = self.records.get(key)
            if not record or record["state"] != "running":
                return "finished"
            record["cancel_requested"] = True
            self.cancel.set()
            return (
                "already_applied"
                if record["applied"]
                else "applying"
                if record["phase"] == "applying"
                else "requested"
            )

    def history(self):
        with self.lock:
            return copy.deepcopy(list(self.records.values())[::-1])

    def get(self, key):
        with self.lock:
            return copy.deepcopy(self.records.get(key))

    def shutdown(self, timeout=2):
        self.cancel.set()
        if self.thread:
            self.thread.join(timeout)
        return not (self.thread and self.thread.is_alive())
