from pathlib import Path

# Paper table values
RATES = [0.01, 0.10, 1.00, 10.00, 100.00, 1000.00]
SIZES = [64, 512, 1024, 1536, 2048, 8192]

REPS = 10
DURATION_S = 120


PRE_RUN_SLEEP_S = 60  

BASE_DIR = Path(".")
LOGS_DIR = BASE_DIR / "logs"
RESULTS_DIR = BASE_DIR / "results"
PLOTS_DIR = BASE_DIR / "plots"
CODECARBON_DIR = RESULTS_DIR / "codecarbon"

for d in (LOGS_DIR, RESULTS_DIR, PLOTS_DIR, CODECARBON_DIR):
    d.mkdir(parents=True, exist_ok=True)

CODECARBON_KWARGS = dict(
    save_to_file=True,
    output_dir=str(RESULTS_DIR / "codecarbon"),
    output_file="emissions.csv",
    log_level="error",
)

