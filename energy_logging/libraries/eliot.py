from __future__ import annotations
from pathlib import Path
from eliot import Message
from eliot.logwriter import FileDestination
from eliot import add_destinations, remove_destination
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    dest = FileDestination(file=open(str(log_path), "w", encoding="utf-8"))
    add_destinations(dest)

    try:
        def emit_once():
            Message.log(message=msg)
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
    finally:
        remove_destination(dest)
        try:
            dest.file.close()
        except Exception:
            pass
