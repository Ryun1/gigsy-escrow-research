import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"lab/r2")); import check,export
check.JOBS=2; export.main(["round2",str(Path(__file__).resolve().parent/"work")])
