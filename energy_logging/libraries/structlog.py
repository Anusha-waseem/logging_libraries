from __future__ import annotations
from pathlib import Path
import logging
import structlog
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    base_logger = logging.getLogger(f"structlog::{log_path.stem}")
    base_logger.setLevel(logging.INFO)
    base_logger.propagate = False

    for h in list(base_logger.handlers):
        try:
            h.flush()
            h.close()
        finally:
            base_logger.removeHandler(h)

    handler = logging.FileHandler(str(log_path), mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))
    base_logger.addHandler(handler)

    structlog.configure(
        processors=[
            structlog.processors.KeyValueRenderer(key_order=["event"])
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=False,
    )
    slog = structlog.get_logger(f"structlog::{log_path.stem}")

    try:
        def emit_once():
            slog.info(msg)  # becomes event=<msg>
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
    finally:
        for h in list(base_logger.handlers):
            try:
                h.flush()
                h.close()
            finally:
                base_logger.removeHandler(h)
