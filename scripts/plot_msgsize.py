import pandas as pd
import matplotlib.pyplot as plt
from energy_logging.settings import RESULTS_DIR, PLOTS_DIR

def main():
    df = pd.read_csv(RESULTS_DIR / "phase1_ALL.csv")

    for lib in sorted(df["library"].unique()):
        sub = df[df["library"] == lib]
        g = (
            sub.groupby(["rate_msg_per_s", "msg_size_bytes"])["work_energy_kwh"]
            .mean()
            .reset_index()
        )

        plt.figure()
        for rate in sorted(g["rate_msg_per_s"].unique()):
            d2 = g[g["rate_msg_per_s"] == rate].sort_values("msg_size_bytes")
            plt.plot(d2["msg_size_bytes"], d2["work_energy_kwh"], marker="o", label=f"{rate} msg/s")

        plt.xscale("log")
        plt.xlabel("Message size (bytes)")
        plt.ylabel("Mean energy (kWh)")
        plt.title(f"Energy vs Message Size — {lib}")
        plt.legend(title="Logging rate")

        out = PLOTS_DIR / f"energy_vs_msgsize_{lib}.png"
        plt.savefig(out, dpi=200, bbox_inches="tight")
        plt.close()
        print("Saved", out)

if __name__ == "__main__":
    main()
