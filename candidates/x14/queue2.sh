until ! pgrep -f "sh queue.sh" >/dev/null; do sleep 3; done
python3 run.py j.miss miss.log 30
