"""cases for the optimiser: --full suites plus the trap suite, without impossible transactions"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import check,export,gen
check.JOBS=1; W=Path(__file__).resolve().parent
export.SETS["samekey"]=["credentials","output parts in the redeemer"]
export.SETS["extra"]=["tokens","amounts","outputs","not a spend"]
export.main(["round2",str(W)])
