from __future__ import annotations
from pathlib import Path
import logging
import coloredlogs
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    logger = logging.getLogger(f"coloredlogs::{log_path.stem}")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    for h in list(logger.handlers):
        try:
            h.flush()
            h.close()
        finally:
            logger.removeHandler(h)

    # coloredlogs is mainly formatting; we still write to file via FileHandler
    handler = logging.FileHandler(str(log_path), mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)

    coloredlogs.install(level="INFO", logger=logger)

    try:
        def emit_once():
            logger.info(msg)
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
    finally:
        for h in list(logger.handlers):
            try:
                h.flush()
                h.close()
            finally:
                logger.removeHandler(h)
