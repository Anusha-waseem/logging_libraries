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
        for size in sorted(g["msg_size_bytes"].unique()):
            d2 = g[g["msg_size_bytes"] == size].sort_values("rate_msg_per_s")
            plt.plot(d2["rate_msg_per_s"], d2["work_energy_kwh"], marker="o", label=f"{size} B")

        plt.xscale("log")
        plt.xlabel("Logging rate (msg/sec)")
        plt.ylabel("Mean energy (kWh)")
        plt.title(f"Energy vs Logging Rate — {lib}")
        plt.legend(title="Message size")

        out = PLOTS_DIR / f"energy_vs_rate_{lib}.png"
        plt.savefig(out, dpi=200, bbox_inches="tight")
        plt.close()
        print("Saved", out)

if __name__ == "__main__":
    main()
