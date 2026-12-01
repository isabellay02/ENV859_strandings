"""Smoke test for Step 0: confirms the environment imports and config resolves."""
import importlib
import sys

from config import *

PACKAGES = ["pandas", "numpy", "scipy", "statsmodels", "geopandas", "shapely",
            "pyproj", "pyogrio", "matplotlib", "contextily", "pointpats",
            "folium", "osmnx"]

print(f"python {sys.version.split()[0]}")
failed = []
for name in PACKAGES:
    try:
        mod = importlib.import_module(name)
        print(f"ok   {name} {getattr(mod, '__version__', '')}")
    except Exception as err:
        failed.append(name)
        print(f"FAIL {name}: {err}")

print()
print(f"project root: {ROOT}")
for label, path in [("raw", RAW), ("derived", DERIVED), ("figures", FIGURES)]:
    print(f"{label:8s} {'exists' if path.exists() else 'MISSING'}  {path}")

if failed:
    sys.exit(f"Missing packages: {', '.join(failed)}")
print("\nEnvironment looks good.")
