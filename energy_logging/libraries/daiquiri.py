from __future__ import annotations
from pathlib import Path
import logging
import daiquiri
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    # setup daiquiri to log to file
    daiquiri.setup(level=logging.INFO, outputs=(daiquiri.output.File(str(log_path)),))
    logger = daiquiri.getLogger(f"daiquiri::{log_path.stem}")

    def emit_once():
        logger.info(msg)

    return paced_loop_sync(int(duration_s), float(rate), emit_once)
