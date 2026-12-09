```
ENV859 - Final Project
Fall 2026
Isabella Yang
12/09/2026
```

# Marine Mammal Strandings: Point Pattern and Distance Analysis

Some of my initial analysis from my master's project found spatial segregation between human-interaction (HI) and non-HI strandings for Pacific harbor seals, but not for California sea lions. This project looks at both species in two ways:

1. How clustering within each group (HI and non-HI) changes with distance (Ripley's K)?
2. How far HI and non-HI records are from docks and, for California harbor seals only, from surveyed haul-outs?

## Setup
conda env create -f environment.yml
conda activate env859

Run the notebooks in order from the `notebooks/` folder.

## Structure
- data/raw/      stranding records, docks and haul-out survey (sources in each notebook)
- notebooks/     01_point_pattern.ipynb, 02_distance_analysis.ipynb
- results/       figures saved by the notebooks

## Rubric
| Category | Points |
|---|---|
| Organization | 10 |
| Documentation | 10 |
| Obtaining and wrangling geospatial data | 20 |
| Spatial data analysis | 35 |
| Results | 20 |
| Post mortem | 5 |
| **Total** | **100** |

## Post mortem
- **Did it go as planned?** 
Mostly. I first planned to use a distance tool (similar to the Near tool in ArcGIS) to compare the stranding records with several human-activity layers. After my advisor, Dr. Pat Halpin, suggested checking my master's project result in kilometers, I added the Ripley's K analysis and narrowed the distance analysis to docks and haul-out sites.
- **What would I change?**
  - In the Ripley's K analysis, I would simulate random points along the coastline instead of across a rectangle. Strandings can only occur on the coast, so the rectangle makes every group look strongly clustered.
  - For the distance comparisons, I would add a statistical test, such as shuffling HI labels within each state, to see whether the HI and non-HI differences are larger than chance.
  - I would add haul-out site data from Washington and Oregon, and look for newer surveys that overlap with the stranding years.
- **What was unexpected?**
  - For harbor seals, HI records were closer to docks across the West Coast, but the difference mostly disappeared within states. Most HI records are from Washington, where strandings are close to docks in general.
  - For California sea lions, I expected little difference because my master's project found no segregation. Instead, HI records were more tightly clustered at short distances, and their dock distances differed by state (farther in California, closer in Oregon and Washington). Neither notebook tests segregation directly, so this is worth following up.
  - I expected HI records to be farther from haul-outs, but HI and non-HI California harbor seal records were about equally close (60% and 66% within 5 km).
- **What could the class cover more?** 
I would like to learn more about geospatial stats if we have more time.

## AI use
I used both ChatGPT (OpenAI) and Claude (Anthropic) to help plan the workflow, check and debug code, and improve notebook writings. I'm responsible for running all code, checking the results, and making the decisions on methods and interpretation.