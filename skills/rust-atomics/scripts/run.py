"""Run from a linked installation or the checkout."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[3] / "run.py"), run_name="__main__")
