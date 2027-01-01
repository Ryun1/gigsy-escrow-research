"""what the first slot job ran: all helpers up to 100 bits, both kinds, beside O (anyf.py is the program)"""
import subprocess, sys
for kind in ("rec", "list"): subprocess.run([sys.executable, "anyf.py", kind, "0", "100", "O", "0/1"], check=True)
