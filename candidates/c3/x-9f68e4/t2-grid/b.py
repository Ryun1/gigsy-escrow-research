import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'lab')); import uplc
z=uplc.bits(uplc.parse('(\\ a b c d e f g h k m n s x y z r tx unit)'))
for t in sys.argv[1:]: print(uplc.bits(uplc.parse('(\\ a b c d e f g h k m n s x y z r tx %s)'%t))-z+uplc.bits(uplc.parse('(\\ a unit)'))-uplc.bits(uplc.parse('(\\ a a)'))+12,t)
