from __future__ import annotations
import time
from pathlib import Path
import pandas as pd

from .settings import RATES, SIZES, REPS, DURATION_S, PRE_RUN_SLEEP_S, LOGS_DIR, RESULTS_DIR
from .utils import safe_name
from .measure import measure_run
from .libraries import LIBRARIES

def run_all():
    all_rows = []
    per_run_dir = RESULTS_DIR / "per_run"
    per_run_dir.mkdir(parents=True, exist_ok=True)

    for lib_name, lib_run in LIBRARIES.items():
        lib_log_dir = LOGS_DIR / lib_name
        lib_log_dir.mkdir(parents=True, exist_ok=True)

        for rate in RATES:
            for size in SIZES:
                for rep in range(1, REPS + 1):
                    # cooldown BEFORE each measured combination
                    time.sleep(PRE_RUN_SLEEP_S)

                    tag = f"rate{rate}_size{size}_dur{DURATION_S}_rep{rep}"
                    log_path = lib_log_dir / f"{tag}.log"
                    project_name = f"{lib_name}_{tag}"

                    kg, kwh, runtime_s, messages, cc_raw = measure_run(
                        project_name,
                        lib_run,
                        rate=rate,
                        size=size,
                        duration_s=DURATION_S,
                        log_path=log_path,
                    )

                    row = dict(
                        library=lib_name,
                        rate_msg_per_s=float(rate),
                        msg_size_bytes=int(size),
                        duration_s=int(DURATION_S),
                        rep=int(rep),
                        pre_run_sleep_s=float(PRE_RUN_SLEEP_S),

                        messages_emitted=int(messages),
                        work_runtime_s=float(runtime_s),
                        work_energy_kwh=float(kwh),
                        work_kgco2e=float(kg),

                        log_file=str(log_path),
                        codecarbon_project_name=project_name,
                    )
                    all_rows.append(row)

                    out_run = per_run_dir / f"phase1_{safe_name(lib_name)}_{safe_name(tag)}.csv"
                    pd.DataFrame([row]).to_csv(out_run, index=False)

    out_all = RESULTS_DIR / "phase1_ALL.csv"
    pd.DataFrame(all_rows).to_csv(out_all, index=False)
    return out_all
