# Data and code for the figures of *Rydberg Receivers for Space Applications*

This package holds the data shown in the figures and appendix tables of the
review ([arXiv:2601.20631](https://arxiv.org/abs/2601.20631)), and the code that turns the input tables into the published figures.

| Paper item | Content | Input | Code | Output data | Figure file |
|---|---|---|---|---|---|
| Fig. 2 | Bandwidth vs noise-equivalent free-space E-field of spaceborne receiver classes | `data/input/spaceborne_instruments.csv`, `data/input/fig2_reference_points.csv` | `fig-bandwidth-vs-efield.py` | `data/output/fig2_*.csv` | `figures/bandwidth_vs_efield.pdf` |
| Table A1 | Synthesised dataset of spaceborne receivers | `data/input/spaceborne_instruments.csv` | `fig-bandwidth-vs-efield.py` | `data/output/fig2_instruments_with_efree.csv` | – |
| Table A2 | Receiver category ranges | derived from Table A1; published values in `data/input/category_ranges_published.csv` | `fig-bandwidth-vs-efield.py` | `data/output/fig2_category_ranges.csv` | – |
| Fig. 3 (right) | Rb-87 Rydberg–Rydberg transition frequencies and dipole moments | computed (ARC) | `fig-transitions.py` | `data/output/fig3_rydberg_transitions.csv` | `figures/rydberg_transitions.pdf` |
| Fig. 5 | Noise-equivalent field of Rydberg receivers vs publication date | `data/input/rydberg_nef_literature.csv` | `fig-sensitivity-comparison.py` | `data/output/fig5_nef_progress.csv` | `figures/Progress.pdf` |

Figs. 1, 4, A1 and the left panel of Fig. 3 are schematic drawings and
contain no data. The composite Fig. 3 was assembled from
`figures/rydberg_transitions.pdf` in a vector editor.

Bibliography keys (`bibkey`, `refs`) are those of the paper's BibTeX file.
Reference numbers printed in the figures come from `output.bbl`, a copy of the
paper's compiled bibliography. All CSV files are UTF-8, comma-separated, with
a header row; quantities are in SI units unless the column name says otherwise.
Multiple keys in one cell are separated by `;`.

## Licence

The data in this package are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), as required
by the funder (NCN). Please cite the paper and this dataset when you use them.

## Reproducing

Requires [uv](https://docs.astral.sh/uv/) (or Nix: `nix develop`). The Python
environment is pinned in `uv.lock`.

```sh
uv sync
make            # all output tables and figures
make dataset    # this package, as dist/rydberg-space-figures-data.zip
```

`fig-transitions.py` takes a few minutes. `fig-bandwidth-vs-efield.py` exits
with an error if the category ranges computed from Table A1 differ from the
published Table A2.

## Methods

### Fig. 2 and Tables A1, A2

For each instrument the noise-equivalent free-space field is

    E_free = sqrt(k_B * T_sys * eta_0 / (rho2 * A_e))   [V m^-1 Hz^-1/2]

with eta_0 = mu_0 c. rho2 = 1 for coherent, polarisation-matched systems
and 0.5 for single-channel incoherent systems.

Category ranges (Annex of the paper): within each category, take the minimum
and maximum of bandwidth, A_e, T_sys and f_0. Multiply lower bounds by 0.8 and
upper bounds by 1.2, except f_0. Then

    E_free,min = sqrt(k_B * 0.8 T_sys,min * eta_0 / (rho2 * 1.2 A_e,max))
    E_free,max = sqrt(k_B * 1.2 T_sys,max * eta_0 / (rho2 * 0.8 A_e,min))

Bandwidth and E_free bounds are rounded to two significant digits. These
rounded bounds are the rectangles in Fig. 2. Corner markers are the
rectangle corners, not individual instruments.

### Fig. 3

Generated with ARC (Šibalić et al., Comput. Phys. Commun. 220, 319 (2017)),
version recorded in the `atom` column. For n = 10–150, Δn = −2…+2 and
l = 0, 1, 2 → l + 1, the transition |n, l, j = l+1/2, m_j = j⟩ →
|n', l+1, j' = l+3/2, m_j' = j'⟩ (σ+) is evaluated. Transitions with
frequencies between 1 MHz and 1 THz are kept.

### Fig. 5

Values compiled from the cited publications. Values reported in V/cm are
converted to V/m (`nef_reported`, `nef_reported_unit` → `nef_V_m_sqrtHz`).
Only measurements whose readout is linear in the field are included.

## Files and columns

### `data/input/spaceborne_instruments.csv` (Table A1)

| column | description |
|---|---|
| instrument, mission | instrument and mission name |
| category | receiver class (as in Fig. 2 and Table A2) |
| coherence | `coherent` or `incoherent` |
| f0_GHz | centre frequency [GHz] |
| bandwidth_Hz | instantaneous RF bandwidth [Hz] |
| bandwidth_type | `RF`: RF bandwidth; `noise`: radiometer channel; `chirp`: radar/altimeter chirp bandwidth |
| Ae_m2 | effective aperture [m²] |
| Ae_method | `physical`: A_e = η_ap A_phys (η_ap = 0.65 unless given); `gain`: A_e = G λ²/(4π) |
| TA_K, TA_note | antenna temperature [K]; `assumed`, or `coh-eq` (bookkeeping equivalent, not an observed antenna temperature) |
| TRx_K, TRx_method | receiver noise temperature [K]; `NF`: T_Rx = (10^(NF/10) − 1)·290 K |
| Tsys_K, Tsys_method | system noise temperature [K]; `sum`: T_A + T_Rx; `NEDT`: from NEDT = T_sys/sqrt(Bτ); `reported`: as reported |
| rho2 | polarisation coupling factor |
| Efree_V_m_sqrtHz_published | E_free as printed in Table A1 |
| refs | bibliography keys |

### `data/input/category_ranges_published.csv` (Table A2 as published)

Columns `<quantity>_min`, `<quantity>_max` for f0_GHz, Ae_m2, Tsys_K,
bandwidth_Hz, Efree_V_m_sqrtHz. Used only to check the computation.

### `data/input/fig2_reference_points.csv`

| column | description |
|---|---|
| id, kind, in_figure, label | identifier; `point` or `hline`; `yes` if drawn; legend text |
| bibkey | source |
| carrier_frequency_Hz, temperature_K | where applicable |
| bandwidth_Hz, Efree_V_m_sqrtHz | coordinates in the figure |
| provenance | how the value was obtained |

### `data/input/rydberg_nef_literature.csv` (Fig. 5)

| column | description |
|---|---|
| method | receiver architecture (legend group) |
| bibkey, label | source; label printed next to the point (bibkey replaced by its number) |
| year_plotted, year_source_expr | horizontal position (decimal year) and the expression it was entered as |
| carrier_frequency_Hz | carrier frequency (not plotted) |
| nef_reported, nef_reported_unit | noise-equivalent field as reported |
| nef_V_m_sqrtHz, nef_source_expr | value plotted [V m⁻¹ Hz⁻¹ᐟ²] and the expression it was entered as |
| note | remarks |

### `data/output/fig2_instruments_with_efree.csv`

Table A1 plus `Efree_V_m_sqrtHz` (recomputed from T_sys, A_e, rho2) and
`Efree_rel_dev_from_published` (recomputed / published − 1).

### `data/output/fig2_category_ranges.csv`

Per category: rho2, `n_instruments`, f0 range, margin-expanded Ae, Tsys and
bandwidth ranges, E_free range, and `*_rounded` versions of the plotted
bounds.

### `data/output/fig2_bandwidth_vs_efield_plotted.csv`

The rectangles in Fig. 2, in plot units (MHz, µV m⁻¹ Hz⁻¹ᐟ²).

### `data/output/fig3_rydberg_transitions.csv`

`atom`, `n_initial`, `n_final`, `l_initial`, `l_final`, `j_initial`,
`j_final`, `frequency_GHz` (absolute transition frequency),
`dipole_moment_a0e` (|⟨d⟩| in units of e·a₀).

### `data/output/fig5_nef_progress.csv`

The input table plus `nef_uV_m_sqrtHz_plotted` (vertical position),
`reference_number` and `label_in_figure`.

## Known issues

- Fig. 2, Rydberg reference point: the submitted version showed the
  MW-optical converter (borowka2024conversion; 16 MHz, 4 nV cm⁻¹ Hz⁻¹ᐟ²).
  The revision replaces it with the electrometer of tu2024approaching,
  because photon counting is a power measurement without a linear field
  sensitivity. The old point stays in `fig2_reference_points.csv` with
  `in_figure = no`.
- Fig. 2, thermal line (7.8×10⁻³ µV m⁻¹ Hz⁻¹ᐟ² at 290 K): value taken from
  the original script; its derivation was not preserved.
- Table A1: for several instruments the printed E_free differs by more than
  rounding from the value computed from the printed T_sys and A_e (see
  `Efree_rel_dev_from_published`). The category ranges in Table A2 and Fig. 2
  are computed from T_sys and A_e and are not affected.
- Fig. 5: see the `note` column for entries with undocumented factors or
  label/frequency mismatches.
- Label positions in Fig. 5 are set by adjustText and differ slightly from
  the published figure. The data points are identical.
