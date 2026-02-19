from __future__ import annotations
from pathlib import Path
from loguru import logger
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    logger.remove()  # remove default handlers
    sink_id = logger.add(str(log_path), format="{message}", mode="w", enqueue=False)

    try:
        def emit_once():
            logger.info(msg)
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
    finally:
        logger.remove(sink_id)
