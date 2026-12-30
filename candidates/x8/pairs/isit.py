"""Is a given program (tokens compared, so names don't matter) among the files?"""
import sys,glob; sys.path[:0]=[str(__import__('pathlib').Path(__file__).resolve().parents[1]),'../../lab']; import tok,uplc
want=" ".join(tok.tok(uplc.parse(open(sys.argv[1]).read())))
fs=sorted(glob.glob(sys.argv[2])); hit=[f for f in fs if " ".join(tok.tok(uplc.parse(open(f).read())))==want]; print(len(fs),"files; the same program:",hit[:5])
