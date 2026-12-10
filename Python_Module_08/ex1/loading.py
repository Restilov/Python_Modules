import importlib
import importlib.metadata
import sys

DEPENDENCIES: dict[str, tuple[str, str]] = {
    "pandas": ("pandas", "Data manipulation ready"),
    "numpy": ("numpy", "Numerical computation ready"),
    "matplotlib": ("matplotlib", "Visualization ready"),
}

OUTPUT_FILE = "matrix_analysis.png"
DATA_POINTS = 1000


def is_installed(name: str) -> bool:
    try:
        importlib.import_module(name)
    except ImportError:
        return False
    return True


def get_version(dist_name: str) -> str:
    try:
        return importlib.metadata.version(dist_name)
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def check_dependencies() -> list[str]:
    print("Checking dependencies:")
    missing: list[str] = []
    for name, (dist, desc) in DEPENDENCIES.items():
        if is_installed(name):
            print(f"[OK] {name} ({get_version(dist)}) - {desc}")
        else:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
    return missing


def detect_manager() -> str:
    if sys.prefix == sys.base_prefix:
        return "global Python (no virtual environment)"
    if "pypoetry" in sys.prefix:
        return "Poetry virtual environment"
    return "virtual environment (venv + pip)"


def compare_managers() -> None:
    print("\nPackage manager comparison:")
    print(f"Running in: {detect_manager()}")
    print(f"Environment: {sys.prefix}")
    print("Installed versions:")
    for name, (dist, _) in DEPENDENCIES.items():
        print(f"  {name:<12} {get_version(dist)}")
    print("pip    -> requirements.txt: flat list of packages,")
    print("          installs into the active environment, no lock file.")
    print("Poetry -> pyproject.toml: declares dependencies, resolves")
    print("          them into poetry.lock and manages its own venv.")


def show_install_help() -> None:
    print("\nSome programs could not be loaded.")
    print("Install them with pip:")
    print("  python3 -m venv matrix_env")
    print("  source matrix_env/bin/activate")
    print("  pip install -r requirements.txt")
    print("Or with Poetry:")
    print("  poetry install")
    print("  poetry run python loading.py")


def analyze() -> None:
    np = importlib.import_module("numpy")
    pd = importlib.import_module("pandas")
    matplotlib = importlib.import_module("matplotlib")
    matplotlib.use("Agg")
    plt = importlib.import_module("matplotlib.pyplot")

    print("\nAnalyzing Matrix data...")
    print(f"Processing {DATA_POINTS} data points...")
    rng = np.random.default_rng(42)
    df = pd.DataFrame({
        "signal": rng.normal(loc=0.0, scale=1.0, size=DATA_POINTS),
        "agents": rng.poisson(lam=3, size=DATA_POINTS),
    })
    df["glitch"] = df["signal"].abs() > 2
    print(f"Mean signal: {df['signal'].mean():.3f}")
    print(f"Std signal: {df['signal'].std():.3f}")
    print(f"Glitches detected: {int(df['glitch'].sum())}")
    print(f"Max agents seen: {int(df['agents'].max())}")

    print("Generating visualization...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(df.index, df["signal"].cumsum(), color="green")
    ax1.set_title("Matrix signal (cumulative)")
    ax2.hist(df["signal"], bins=30, color="green")
    ax2.set_title("Signal distribution")
    fig.tight_layout()
    fig.savefig(OUTPUT_FILE)
    plt.close(fig)

    print("\nAnalysis complete!")
    print(f"Results saved to: {OUTPUT_FILE}")


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")
    if check_dependencies():
        show_install_help()
        sys.exit(1)
    compare_managers()
    try:
        analyze()
    except Exception as e:
        print(f"ERROR: analysis failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
