cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/p.sh"
for p in "tl 125" "lt 125" "thu 119" "sthu 71" "str 122" "srt 122" "stl 77" "trf 132" "tfr 132"; do $R r-fd.txt $p 175 fdb; done
for i in 0 1 2 3; do $R r-fd.txt tr 140 175 fdb $i 4; done
for i in 0 1; do $R r-fd.txt tr 148 175 fdqb $i 2; done; for i in 0 1; do $R r-fd.txt rt 148 175 fdqb $i 2; done
for i in 0 1 2 3 4 5 6 7; do $R r-fd.txt tr 156 175 fdqb $i 8; done
