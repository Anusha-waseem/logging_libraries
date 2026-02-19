from __future__ import annotations
import time
from pathlib import Path
import pandas as pd
from codecarbon import EmissionsTracker

from .settings import CODECARBON_KWARGS

def read_last_codecarbon_row() -> dict:
    out_dir = Path(CODECARBON_KWARGS["output_dir"])
    out_file = CODECARBON_KWARGS["output_file"]
    csv_path = out_dir / out_file

    df = pd.read_csv(csv_path)
    last = df.iloc[-1].to_dict()

    energy_kwh = last.get("energy_consumed", last.get("energy_consumed_kwh"))
    kgco2e = last.get("emissions")

    return {
        "energy_kwh": float(energy_kwh) if energy_kwh is not None else float("nan"),
        "kgco2e": float(kgco2e) if kgco2e is not None else float("nan"),
        "raw": last,
    }

def measure_run(project_name: str, workload_fn, *args, **kwargs):
    tracker = EmissionsTracker(project_name=project_name, **CODECARBON_KWARGS)

    tracker.start()
    t0 = time.perf_counter()
    result = workload_fn(*args, **kwargs)
    runtime_s = time.perf_counter() - t0
    tracker.stop()

    cc = read_last_codecarbon_row()
    return cc["kgco2e"], cc["energy_kwh"], runtime_s, result, cc["raw"]
