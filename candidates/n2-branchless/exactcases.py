import sys; from core import *
from ctx import C, ref, datum, out, context, h28, value, ADA
def cases():
    own, d = ref(5), datum(); r=[]
    for st in (C(1), C(0, C(0, C(0, h28(0x12))))):
        w = C(0, C(1, h28(1)), st); pay = C(0, w, value(100 * ADA), C(0), C(1))
        runs = [mk(context([(own, out("contract", 100 * ADA, d))], [pay], ["poster"], C(0, w), own, d))]
        r.append((runs, allowed(REAL, runs)))
    return r
