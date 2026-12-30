#!/bin/bash
# publish.sh OUTDIR: copies everything git would track into OUTDIR (which must be new or a clone of the public repo), without this machine's user name,
# absolute links or claim tokens. It never commits or pushes.
set -e; O=$1; [ -n "$O" ] || { sed -n 2,3p "$0"; exit 1; }; cd "$(dirname "$0")/.."; R=$PWD; mkdir -p "$O"; O=$(cd "$O" && pwd)
find "$O" -mindepth 1 -maxdepth 1 ! -name .git | grep -q . && [ ! -d "$O/.git" ] && { echo "$O isn't empty and isn't a clone"; exit 1; }
git ls-files -z --cached --others --exclude-standard | while IFS= read -r -d '' f; do { [ -e "$f" ] || [ -L "$f" ]; } && printf '%s\0' "$f"; done > /tmp/publish.$$; rsync -a --from0 --files-from=/tmp/publish.$$ ./ "$O"/; rm /tmp/publish.$$
python3 - "$R" "$O" <<'P'
import getpass, os, re, stat, subprocess, sys
root, out = sys.argv[1:]; me = getpass.getuser().encode(); X = b"x" * len(me); n = t = l = s = 0
for d, ds, fs in os.walk(out):
    if ".git" in ds: ds.remove(".git")
    for f in fs + [x for x in ds if os.path.islink(os.path.join(d, x))]:
        p = os.path.join(d, f)
        if os.path.islink(p):
            a = os.readlink(p)
            if a.startswith(root): os.remove(p); os.symlink(os.path.relpath(out + a[len(root):], d), p); l += 1
            elif a.startswith("/"): print("absolute link:", p, a)
            continue
        b = open(p, "rb").read(); c = re.sub(rb"(Users[/-])" + me + rb"(?![A-Za-z0-9])", rb"\1" + X, b); n += c != b
        e = re.sub(rb"(?i)(token[^\n]{0,60}?\b)[0-9a-f]{32}\b", lambda m: m[1] + b"0" * 32, c); t += e != c
        if e != b:
            m = os.stat(p).st_mode; os.chmod(p, m | stat.S_IWUSR); open(p, "wb").write(e); os.chmod(p, m)
            if b[:4] == b"\xcf\xfa\xed\xfe": subprocess.run(["codesign", "-s", "-", "-f", p], check=True, capture_output=True); s += 1
print(f"{n} files without the user name, {t} without claim tokens, {l} links made relative, {s} programs signed again")
P
