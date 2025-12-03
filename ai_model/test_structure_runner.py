# defensive test runner for ai_model/structure_classifier.py
# Save this file as ai_model/test_structure_runner.py

import importlib
import inspect
import traceback
from pathlib import Path
import pandas as pd

MODULE = "ai_model.structure_classifier"
CSV = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

print("TEST RUNNER -> module:", MODULE)
print("CSV path:", CSV)

# try to load data (if available)
df = None
if CSV.exists():
    try:
        df = pd.read_csv(CSV)
        print("Loaded CSV shape:", df.shape)
    except Exception:
        print("Failed to load CSV:")
        traceback.print_exc()
else:
    print("CSV not found, continuing without data")

# import the module
try:
    mod = importlib.import_module(MODULE)
    print("Imported module:", MODULE)
except Exception:
    print("IMPORT ERROR:")
    traceback.print_exc()
    raise SystemExit(1)

# list top-level names
names = [n for n in dir(mod) if not n.startswith("_")]
print("Top-level names:", names)

# find classes defined in the module
classes = [name for name, obj in inspect.getmembers(mod, inspect.isclass) if obj.__module__ == MODULE]
print("Classes found:", classes)

# try instantiate classes with no-arg constructor (best-effort)
instances = {}
for cname in classes:
    C = getattr(mod, cname)
    try:
        inst = C()  # try no-arg
        instances[cname] = inst
        print(f"Instantiated {cname}")
    except Exception:
        print(f"Could not instantiate {cname} with no args (ok)")

# try common methods on instances (run/predict/detect/transform)
methods = ("run", "predict", "detect", "transform")
for cname, inst in instances.items():
    for m in methods:
        if hasattr(inst, m):
            try:
                print(f"Calling {cname}.{m}() ...")
                out = getattr(inst, m)(df.copy() if df is not None else None)
                print(f" -> returned type: {type(out)}")
            except Exception:
                print(f"Error calling {cname}.{m}():")
                traceback.print_exc()

# if module has a main() function, try calling it safely
if hasattr(mod, "main") and inspect.isfunction(mod.main):
    try:
        print("Calling module.main() ...")
        mod.main()
    except Exception:
        print("Error in module.main():")
        traceback.print_exc()

print("TEST RUNNER COMPLETE")
