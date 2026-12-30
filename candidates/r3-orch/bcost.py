"""bcost.py FILE: average cost per priced award of each builtin, from the evaluator's own cost model, by calling it with a wrapped run_builtin if available."""
import sys; sys.path[:0]=["lab/r2","lab"]
import inspect, engine, uplc
print([n for n in dir(engine) if not n.startswith("__")]); print(inspect.signature(engine.score)); print(inspect.getsource(engine.score)[:1800])
