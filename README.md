# Figures and data for *Rydberg Receivers for Space Applications*

Code and source data for the data figures and appendix tables of the review
*Rydberg Receivers for Space Applications*
([arXiv:2601.20631](https://arxiv.org/abs/2601.20631)).
Every figure is regenerated from plain CSV tables. The same repository builds
the open-data package for deposit (Harvard Dataverse).

| Paper item | Script | Input (`data/input/`) | Output |
|---|---|---|---|
| Fig. 2, Tables A1/A2: bandwidth vs noise-equivalent free-space field of spaceborne receivers | `fig-bandwidth-vs-efield.py` | `spaceborne_instruments.csv`, `fig2_reference_points.csv` | `figures/bandwidth_vs_efield.pdf`, `data/output/fig2_*.csv` |
| Fig. 3 (right panel): Rb-87 Rydberg transition frequencies and dipole moments | `fig-transitions.py` | computed with [ARC](https://arc-alkali-rydberg-calculator.readthedocs.io) | `figures/rydberg_transitions.pdf`, `data/output/fig3_rydberg_transitions.csv` |
| Fig. 5: noise-equivalent field of Rydberg receivers vs publication date | `fig-sensitivity-comparison.py` | `rydberg_nef_literature.csv` | `figures/Progress.pdf`, `data/output/fig5_nef_progress.csv` |

Figs. 1, 3 (left), 4 and A1 are schematics and are not built here.

## Usage

The Python environment is managed with [uv](https://docs.astral.sh/uv/) and
pinned in `uv.lock`. With Nix, `nix develop` provides uv and syncs the
environment (flakes required).

```sh
uv sync
make            # all tables in data/output/ and figures in figures/
make check      # confirm the Fig. 2 category ranges reproduce Table A2
make dataset    # open-data package: dist/rydberg-space-figures-data.zip
```

`fig-transitions.py` takes a few minutes on the first run while ARC computes
and caches the matrix elements.

## Reference numbers

Labels such as `[35]` in the figures come from `output.bbl`, a copy of the
paper's compiled bibliography. The input tables use BibTeX keys. When the
paper's citation order changes, update `output.bbl` and rerun `make`. In the
paper repository, `nix develop -c refresh-figs` does both and copies the
figures into `graphics/`.

## Open data

[DATA.md](DATA.md) describes the methods, the provenance of each input and
every column; it becomes the README of the deposited dataset. `make dataset`
copies data, figures and code into `dist/`, adds a SHA-256 manifest and zips
it. Uploading the zip through the Dataverse web interface keeps the folder
structure. `dataverse/dataset.json` is the draft citation metadata for the
Dataverse native API; fill in its TODO fields before use.

Data are released under CC0 1.0 (funder requirement, NCN).

## Layout

```
data/input/      curated input tables (edit these)
data/output/     generated tables, as plotted
figures/         generated figures
figcommon.py     shared paths and bibliography helpers
dataverse/       draft deposit metadata
```

`Requirement Plotting.py` is the original Fig. 2 script, kept for reference.
`fig-bandwidth-vs-efield.py` replaces it.
