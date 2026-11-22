# Distance from marine mammal strandings to human activity

ENV 859 course project, Fall 2026. Isabella Yang.

Tests whether human-caused (HI) strandings lie closer to vessel and fishing
infrastructure than non-HI strandings, in harbor seals (spatially segregated
in the Master's Project analysis) and California sea lions (not segregated).

## Setup
conda env create -f environment.yml
conda activate env859

## Structure
- data/raw/      strandings subset and downloaded feature layers (see sources.md)
- data/derived/  processed layers and distance tables (rebuilt by scripts)
- scripts/       numbered steps, run in order
- notebooks/     walkthrough and figures
- results/       test tables and figures
