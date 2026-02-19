from __future__ import annotations
from pathlib import Path
import logbook
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    logger = logbook.Logger(f"logbook::{log_path.stem}")
    handler = logbook.FileHandler(str(log_path), mode="w", encoding="utf-8", bubble=True)

    with handler.applicationbound():
        def emit_once():
            logger.info(msg)
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
