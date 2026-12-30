"""Verify that every required package can be imported."""
import importlib
import sys

PACKAGES = ["numpy", "pandas", "matplotlib", "seaborn", "sklearn", "jupyterlab", "pytest"]


def main():
    print(f"Python {sys.version.split()[0]}")
    missing = []
    for name in PACKAGES:
        try:
            module = importlib.import_module(name)
            print(f"OK       {name} {getattr(module, '__version__', '')}")
        except ImportError:
            print(f"MISSING  {name}")
            missing.append(name)
    if missing:
        sys.exit("Setup incomplete. Run: conda env update -f environment.yml")
    print("Setup complete.")


if __name__ == "__main__":
    main()
