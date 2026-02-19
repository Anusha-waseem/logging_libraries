from __future__ import annotations
from pathlib import Path
import asyncio
from aiologger import Logger
from aiologger.handlers.files import AsyncFileHandler
from .common_sync import make_message, paced_loop_sync

def run(rate: float, size: int, duration_s: int, log_path: Path) -> int:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    msg = make_message(int(size))

    async def setup_logger():
        logger = Logger.with_default_handlers(name=f"aiologger::{log_path.stem}")
        # remove default handlers
        for h in list(logger.handlers):
            await h.flush()
            await h.close()
            logger.remove_handler(h)

        fh = AsyncFileHandler(filename=str(log_path), mode="w")
        logger.add_handler(fh)
        return logger, fh

    async def teardown(logger, fh):
        await fh.flush()
        await fh.close()
        await logger.shutdown()

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    logger, fh = loop.run_until_complete(setup_logger())

    try:
        def emit_once():
            loop.run_until_complete(logger.info(msg))
        return paced_loop_sync(int(duration_s), float(rate), emit_once)
    finally:
        loop.run_until_complete(teardown(logger, fh))
        loop.close()
