from energy_logging.experiment import run_all

if __name__ == "__main__":
    out = run_all()
    print("Saved combined CSV:", out)
