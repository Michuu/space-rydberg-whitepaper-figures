# Regenerate all data tables and figures, then assemble the open-data package.
#   make            -> data/output/*.csv and figures/*.pdf
#   make dataset    -> dist/rydberg-space-figures-data/ and its .zip (for Dataverse)
#   make check      -> regenerate and confirm Fig. 2 ranges reproduce Table A2

PY := uv run python

FIG2_IN := data/input/spaceborne_instruments.csv data/input/category_ranges_published.csv \
           data/input/fig2_reference_points.csv output.bbl figcommon.py
FIG5_IN := data/input/rydberg_nef_literature.csv output.bbl figcommon.py

.PHONY: all figures check dataset clean
all: figures

figures: figures/bandwidth_vs_efield.pdf figures/Progress.pdf figures/rydberg_transitions.pdf

figures/bandwidth_vs_efield.pdf data/output/fig2_category_ranges.csv &: fig-bandwidth-vs-efield.py $(FIG2_IN)
	$(PY) fig-bandwidth-vs-efield.py

figures/Progress.pdf data/output/fig5_nef_progress.csv &: fig-sensitivity-comparison.py $(FIG5_IN)
	$(PY) fig-sensitivity-comparison.py

# Slow (a few minutes): ARC computes ~2000 dipole matrix elements
figures/rydberg_transitions.pdf data/output/fig3_rydberg_transitions.csv &: fig-transitions.py figcommon.py
	$(PY) fig-transitions.py

check:
	$(PY) fig-bandwidth-vs-efield.py

dataset: figures
	$(PY) make-dataset.py

clean:
	rm -rf dist
