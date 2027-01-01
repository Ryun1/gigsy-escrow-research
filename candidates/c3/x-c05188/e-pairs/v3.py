from v2 import *
print('---')
cut = lambda k, sel, **a: show(k, prog(frame(sel, **a)))
cut("UNSAFE-d-single", f"[(\\ _ (case tag cre {DLI})) {MAP}]")
cut("UNSAFE-d-tag", f"(case [#tailList [#unMapData {MAP}]] error cre)")
cut("d-null", f"(case [(case tag #tailList #nullList) [#unMapData {MAP}]] {DLI} cre)")
