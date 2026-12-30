until ! pgrep -f "sh queue3.sh" >/dev/null; do sleep 3; done
python3 run.py j.p2 p2.log 60
