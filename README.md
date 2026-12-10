# Marine Mammal Strandings: Point Pattern and Distance Analysis

ENV859 Final Project · Fall 2026  
Isabella Yang · December 9, 2026

In my master’s project, I found evidence of spatial segregation between Pacific harbor seal strandings with and without documented fishery or vessel interactions. For California sea lions, I found no significant evidence of segregation. Here, I use HI for records with a documented fishery or vessel interaction and non-HI for records with no such interaction recorded.

This project asks two related questions:

1. How does clustering within each group change with distance? I use Ripley’s K to examine HI and non-HI records separately for each species.
2. How far are HI and non-HI stranding locations from the nearest dock? For California harbor seals, I also examine the distance to the nearest surveyed haul-out.

## Setup

1. Download and unzip the repository, or clone it with Git.
2. Open a Conda-enabled terminal in the project folder containing `environment.yml`. Run these commands one at a time:

   ```bash
   conda env create -f environment.yml
   conda activate env859
   ```

3. Open the notebooks in VS Code or JupyterLab and select `env859` as the Python kernel. Run all cells in `notebooks/01_point_pattern.ipynb`, then in `notebooks/02_distance_analysis.ipynb`. The maps need an internet connection to load the Esri basemap.

## Structure

- `data/raw/` contains the stranding records, dock locations, and harbor seal haul-out survey. Data sources are listed in `data/raw/sources.md`.
- `notebooks/` contains the two analyses and their interpretations.
- `results/` contains the figures saved by the notebooks as PNG files.

## Proposed grading weights

| Category | Points |
|---|---:|
| Organization | 10 |
| Documentation | 10 |
| Obtaining and wrangling geospatial data | 20 |
| Spatial data analysis | 35 |
| Results | 20 |
| Post mortem | 5 |
| **Total** | **100** |

## Post mortem

**Did it go as planned?**  
Mostly. I originally planned to use a distance tool similar to the Near tool in ArcGIS to compare stranding locations with several human-activity layers. After my advisor, Dr. Pat Halpin, suggested exploring the spatial patterns from my master’s project at distances measured in kilometers, I added the Ripley’s K analysis. I narrowed the distance analysis to docks and surveyed haul-outs.

**What would I change?**

- For Ripley’s K, I would use a study area and random model that better reflect coastal stranding locations. The current uniform simulations include inland and offshore areas, which may partly explain the observed departures from randomness.
- HI records had a higher median haul-out distance, as expected. What surprised me was that most records in both groups were within 5 km of a surveyed site (60% of HI and 66% of non-HI records).
- For California sea lions, dock-distance patterns varied by state: HI records were farther from docks in California and closer in Oregon and Washington.

**What was unexpected?**

- Coast-wide, HI harbor seal records were closer to docks. When I looked within states, the median distances were nearly identical in Washington and Oregon. California still showed a difference. Most HI harbor seal records came from Washington, where both groups tended to strand close to docks.
- For California sea lions, I expected little difference between groups. The HI group had higher observed L values at short distances. The dock pattern also varied by state. HI records were farther from docks in California and closer in Oregon and Washington.
- I expected HI harbor seal records in California to be farther from haul-outs. Most records in both groups were within 5 km of a surveyed site (60% of HI and 66% of non-HI records).

**What could the class cover more?**  
I’d like to learn more about choosing a random model for spatial data, especially for features that follow a coastline or river.

## AI use

I used ChatGPT (OpenAI) and Claude (Anthropic) to help plan the workflow, debug code, and revise the wording in the notebooks. I ran the code, checked the results, and made the final decisions about methods and interpretation.