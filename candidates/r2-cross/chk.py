"""check.py with 2 processes instead of 4 (shared machine)."""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"lab/r2")); import check
check.JOBS=2; sys.exit(check.main(["round2",*sys.argv[1:]]))
