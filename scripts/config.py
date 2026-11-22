"""Shared settings for the ENV 859 strandings distance project.

Every script starts with `from config import *`, so species, CRS, radii and
paths are set in one place. Run scripts from anywhere; paths are built from
this file's location, not the working directory.
"""
from pathlib import Path

# Paths
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DERIVED = ROOT / "data" / "derived"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"

for _p in (DERIVED, FIGURES):
    _p.mkdir(parents=True, exist_ok=True)

# Analysis settings
CRS_M = "EPSG:5070"                  # CONUS Albers, meters
SPECIES = ["Phoca vitulina", "Zalophus californianus"]
STATES = ["WA", "OR", "CA"]
STRIP_M = 25_000                     # coastal strip width
RADII_M = [10_000, 25_000, 50_000]   # buffer radii for density counts
N_PERM = 999
SEED = 20260727                      # same master seed as the MP
