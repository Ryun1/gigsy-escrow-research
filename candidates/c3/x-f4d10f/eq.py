"""eq.py A.src B.src: the same program apart from names?"""
import sys; from pathlib import Path
sys.argv, a = sys.argv[:1], sys.argv[1:]
exec((Path(__file__).parent/"same.py").read_text().split("for a in sys.argv")[0])
x,y=(engine.Program(f) for f in a); print("same" if bare(x.term)==bare(y.term) else "different", x.bits, y.bits)
