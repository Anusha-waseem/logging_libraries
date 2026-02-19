# core libraries (always required)
from .stdlib import run as stdlib_run
from .loguru import run as loguru_run
from .structlog import run as structlog_run
from .coloredlogs import run as coloredlogs_run
from .daiquiri import run as daiquiri_run
from .logbook import run as logbook_run
from .pythonjsonlogger import run as pythonjsonlogger_run
from .aiologger import run as aiologger_run

LIBRARIES = {
    "stdlib": stdlib_run,
    "loguru": loguru_run,
    "structlog": structlog_run,
    "coloredlogs": coloredlogs_run,
    "daiquiri": daiquiri_run,
    "logbook": logbook_run,
    "pythonjsonlogger": pythonjsonlogger_run,
    "aiologger": aiologger_run,
}

# optional: eliot (API differs by version)
try:
    from .eliot import run as eliot_run
    LIBRARIES["eliot"] = eliot_run
except Exception as e:
    print("[WARN] Skipping eliot:", e)
