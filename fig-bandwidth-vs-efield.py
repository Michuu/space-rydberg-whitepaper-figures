# %%
"""Fig. 2: instantaneous RF bandwidth vs noise-equivalent free-space E-field.

Pipeline (Annex, "Methodology for Constructing Receiver Category Ranges"):

1. data/input/spaceborne_instruments.csv (Table A1) -> per-instrument
   E_free = sqrt(kB Tsys eta0 / (rho^2 Ae)), checked against the published column.
2. Per category: extrema of bandwidth, Ae, Tsys, f0; lower bounds x0.8 and upper
   bounds x1.2 (f0 not expanded); E_free bounds recomputed from the perturbed
   Tsys and Ae; rounded to two significant digits. Checked against Table A2
   (data/input/category_ranges_published.csv).
3. Plot the category envelopes with the reference points of
   data/input/fig2_reference_points.csv.

Outputs: data/output/fig2_*.csv and figures/bandwidth_vs_efield.pdf.
"""

import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from scipy.constants import Boltzmann as kB
from scipy.constants import c, mu_0

from figcommon import (
    DATA_IN,
    FIGURES,
    parse_bbl,
    replace_refkeys_with_numbers,
    write_csv,
)

ETA0 = mu_0 * c  # free-space impedance [Ohm]
MARGIN_LO, MARGIN_HI = 0.8, 1.2


def efree(tsys, ae, rho2):
    """Noise-equivalent free-space E-field spectral density [V/m/sqrt(Hz)]."""
    return np.sqrt(kB * tsys * ETA0 / (rho2 * ae))


def round_sig(x, sig=2):
    x = np.asarray(x, dtype=float)
    with np.errstate(divide="ignore"):
        mag = np.floor(np.log10(np.abs(x)))
    return np.round(x / 10**mag, sig - 1) * 10**mag


# %% 1. Per-instrument field metric
inst = pd.read_csv(DATA_IN / "spaceborne_instruments.csv")
inst["Efree_V_m_sqrtHz"] = efree(inst["Tsys_K"], inst["Ae_m2"], inst["rho2"])
inst["Efree_rel_dev_from_published"] = (
    inst["Efree_V_m_sqrtHz"] / inst["Efree_V_m_sqrtHz_published"] - 1
)
write_csv(inst, "fig2_instruments_with_efree.csv")

# %% 2. Category ranges with propagated margins
rows = []
for cat, g in inst.groupby("category", sort=False):
    (rho2,) = g["rho2"].unique()
    (coh,) = g["coherence"].unique()
    t_lo, t_hi = MARGIN_LO * g["Tsys_K"].min(), MARGIN_HI * g["Tsys_K"].max()
    a_lo, a_hi = MARGIN_LO * g["Ae_m2"].min(), MARGIN_HI * g["Ae_m2"].max()
    rows.append(
        dict(
            category=cat,
            coherence=coh,
            rho2=rho2,
            n_instruments=len(g),
            f0_GHz_min=g["f0_GHz"].min(),
            f0_GHz_max=g["f0_GHz"].max(),
            Ae_m2_min=a_lo,
            Ae_m2_max=a_hi,
            Tsys_K_min=t_lo,
            Tsys_K_max=t_hi,
            bandwidth_Hz_min=MARGIN_LO * g["bandwidth_Hz"].min(),
            bandwidth_Hz_max=MARGIN_HI * g["bandwidth_Hz"].max(),
            Efree_V_m_sqrtHz_min=efree(t_lo, a_hi, rho2),
            Efree_V_m_sqrtHz_max=efree(t_hi, a_lo, rho2),
        )
    )
ranges = pd.DataFrame(rows)
plotted = ["bandwidth_Hz_min", "bandwidth_Hz_max", "Efree_V_m_sqrtHz_min", "Efree_V_m_sqrtHz_max"]
for col in plotted:
    ranges[col + "_rounded"] = round_sig(ranges[col])
write_csv(ranges, "fig2_category_ranges.csv")

# Check against Table A2 of the paper
pub = pd.read_csv(DATA_IN / "category_ranges_published.csv").set_index("category")
mismatch = []
for _, r in ranges.iterrows():
    for col in plotted:
        if not np.isclose(r[col + "_rounded"], pub.loc[r["category"], col], rtol=1e-9):
            mismatch.append((r["category"], col, r[col + "_rounded"], pub.loc[r["category"], col]))
if mismatch:
    print("Category ranges differ from Table A2:", *mismatch, sep="\n  ")
    sys.exit(1)
print("Category ranges reproduce Table A2 (bandwidth and E_free).")

# %% 3. Plot
ref_map = parse_bbl()
refs = pd.read_csv(DATA_IN / "fig2_reference_points.csv").set_index("id")

# Plot units: MHz and uV/m/sqrt(Hz)
ranges["B_MHz_min"] = ranges["bandwidth_Hz_min_rounded"] * 1e-6
ranges["B_MHz_max"] = ranges["bandwidth_Hz_max_rounded"] * 1e-6
ranges["E_uV_min"] = ranges["Efree_V_m_sqrtHz_min_rounded"] * 1e6
ranges["E_uV_max"] = ranges["Efree_V_m_sqrtHz_max_rounded"] * 1e6

# Legend order and marker per category (styling only)
MARKERS = {
    "coherent": {
        "Deep-space comm.": "o",
        "GNSS/RO, satcom": "^",
        "Altimeter": "v",
        "SAR": "X",
    },
    "incoherent": {
        "Space VLBI": "s",
        "Radiometry, L band": "D",
        "Interferometric L band": "d",
        "Radiometry, 60 GHz": "P",
        "Radiometry, 183 GHz": ">",
        "Limb sounding, sub-mm": "<",
        "CMB radiometer / polarimeter": "*",
    },
}
COLORS = {"coherent": "#F2A07B", "incoherent": "#9DB7E0"}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.linewidth": 0.8,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "legend.title_fontsize": 11,
        "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    }
)

fig, ax = plt.subplots(figsize=(9.0, 5.86))
fig.subplots_adjust(left=0.087, right=0.638, bottom=0.097, top=0.972)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-1, 1e5)
ax.set_ylim(1e-6, 2e0)  # headroom for the Rydberg point at 1 uV/m/sqrt(Hz)
ax.set_xlabel("Instantaneous RF bandwidth (MHz)")
ax.set_ylabel(r"Noise equivalent free-space E-field ($\mu$V m$^{-1}$ Hz$^{-1/2}$)")

handles = {}
by_cat = ranges.set_index("category")
for coh, cats in MARKERS.items():
    color = COLORS[coh]
    handles[coh] = []
    for cat, marker in cats.items():
        r = by_cat.loc[cat]
        assert r["coherence"] == coh, cat
        # Envelope: independent min/max of bandwidth and E_free (Table A2).
        # Corner markers are not individual instrument operating points.
        ax.add_patch(
            Rectangle(
                (r["B_MHz_min"], r["E_uV_min"]),
                r["B_MHz_max"] - r["B_MHz_min"],
                r["E_uV_max"] - r["E_uV_min"],
                facecolor=color,
                edgecolor="none",
                alpha=0.40,
                zorder=1,
            )
        )
        ax.scatter(
            [r["B_MHz_min"], r["B_MHz_max"]],
            [r["E_uV_min"], r["E_uV_max"]],
            marker=marker,
            s=40,
            facecolor=color,
            edgecolor="black",
            linewidth=0.5,
            alpha=0.95,
            zorder=4,
        )
        handles[coh].append(
            Line2D(
                [],
                [],
                linestyle="none",
                marker=marker,
                markersize=6,
                markerfacecolor=color,
                markeredgecolor="0.35",
                markeredgewidth=0.7,
                label=cat,
            )
        )

# Free-space thermal field reference
th = refs.loc["free_space_thermal_290K"]
thermal_handle = ax.axhline(
    y=th["Efree_V_m_sqrtHz"] * 1e6,
    color="black",
    linestyle=":",
    linewidth=1.5,
    label="Free-space thermal field,\nno mode selection (290 K)",
    zorder=3,
)

# Rydberg reference point with guide lines to the axes
(ry_id,) = refs.index[(refs["kind"] == "point") & (refs["in_figure"] == "yes")]
ry = refs.loc[ry_id]
B_ry, E_ry = ry["bandwidth_Hz"] * 1e-6, ry["Efree_V_m_sqrtHz"] * 1e6
ax.plot([ax.get_xlim()[0], B_ry], [E_ry, E_ry], color="black", ls="--", lw=0.6, zorder=3)
ax.plot([B_ry, B_ry], [E_ry, ax.get_ylim()[1]], color="black", ls="--", lw=0.6, zorder=3)
ax.scatter(B_ry, E_ry, marker="*", s=120, facecolor="white", edgecolor="black", linewidth=1.0, zorder=6)
rydberg_handle = Line2D(
    [],
    [],
    linestyle="none",
    marker="*",
    markersize=11,
    markerfacecolor="white",
    markeredgecolor="black",
    markeredgewidth=1.0,
    label=replace_refkeys_with_numbers(f"{ry['label']} [{ry['bibkey']}]", ref_map),
)

ax.set_axisbelow(False)
ax.grid(True, which="major", linestyle=":", linewidth=0.6, color="0.69", alpha=0.65)
ax.grid(True, which="minor", linestyle=":", linewidth=0.4, color="0.78", alpha=0.45)
ax.tick_params(which="major", direction="out", length=4, width=0.8)
ax.tick_params(which="minor", direction="out", length=2, width=0.5)


def add_legend(handles, title, y):
    leg = ax.legend(
        handles=handles,
        title=title,
        loc="upper left",
        bbox_to_anchor=(1.02, y),
        borderaxespad=0.0,
        frameon=True,
        framealpha=0.95,
        facecolor="white",
        edgecolor="0.8",
        fancybox=True,
        handlelength=1.8,
        handletextpad=0.6,
        labelspacing=0.4,
        borderpad=0.5,
    )
    ax.add_artist(leg)
    leg.set_in_layout(True)
    return leg


legends = [
    add_legend(handles["coherent"], "Coherent", 1.0),
    add_legend(handles["incoherent"], "Incoherent", 0.75),
    add_legend([rydberg_handle, thermal_handle], "Reference lines / points", 0.375),
]

FIGURES.mkdir(exist_ok=True)
fig.savefig(
    FIGURES / "bandwidth_vs_efield.pdf",
    bbox_inches="tight",
    bbox_extra_artists=legends,
    pad_inches=0.12,
    metadata={"CreationDate": None},
)
print("wrote figures/bandwidth_vs_efield.pdf")

# Source data exactly as drawn (plot units)
plot_df = ranges[["category", "coherence", "B_MHz_min", "B_MHz_max", "E_uV_min", "E_uV_max"]].copy()
plot_df.columns = [
    "category",
    "coherence",
    "bandwidth_MHz_min",
    "bandwidth_MHz_max",
    "Efree_uV_m_sqrtHz_min",
    "Efree_uV_m_sqrtHz_max",
]
write_csv(plot_df, "fig2_bandwidth_vs_efield_plotted.csv")

# %%
