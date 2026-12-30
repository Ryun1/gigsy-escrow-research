"""final.py: copy the best program of every variant to r2fix-*/final-V-AWARD.src and .hex, priced under that variant's awards."""
import subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parent; C = H.parent
F = dict(E="e/e2", F="f/f2", A="a/a4", B="b/b1", C="c/c1", D="d/d4", EA="e/ea4", FA="f/fa4", EB="e/eb1", FB="f/fb1", EC="e/ec1", FC="f/fc1", EG="e/eg-H", EV="e/ev4", FV="f/fv4", ED="e/ed4", FD="f/fd4", DQ="d/dq4", EQ="e/eq4", FQ="f/fq4", CN="c/cn4")
if len(sys.argv) > 1:
    v = sys.argv[1]; f = sys.argv[2]; sys.argv = ["check", v.lower()]; sys.path.insert(0, str(H)); import check
    t = check.cost.load(f); s = check.cost.score(t); n = C / f"r2fix-{v[0].lower()}/final-{v}-{s['award']}"; n.with_suffix(".src").write_text(Path(f).read_text()); n.with_suffix(".hex").write_text(check.uplc.encode(t) + "\n")
    print(f"{v:3} {s['award']} {s['bytes']} bytes {s['bits']} bits {s['steps']:.1f} steps {s['mem']} mem {s['cpu']} cpu", n.name, "ref", check.cost.score(check.cost.load("Ennyw-1193"))["award"])
else:
    for v, f in F.items(): subprocess.run([sys.executable, __file__, v, str(C / f"r2fix-{f}.src")], check=True)
