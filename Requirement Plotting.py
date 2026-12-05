
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

# ============================================================
# DATA
# Bandwidth: Hz
# Electric-field sensitivity: V/m/sqrt(Hz)
# ============================================================

coherent = [
    (
        "Deep-space comm.", "o",
        (1.6e7, 4.8e8),
        (5.5e-12, 1.7e-11)
    ),
    (
        "GNSS/RO, satcom", "^",
        (1.6e7, 2.4e7),
        (2.8e-9, 4.2e-9)
    ),
    (
        "Altimeter", "v",
        (2.6e8, 3.8e8),
        (1.3e-9, 2.5e-9)
    ),
    (
        "SAR", "X",
        (8.0e7, 3.6e8),
        (5.7e-10, 1.8e-9)
    ),
]

incoherent = [
    (
        "Space VLBI", "s",
        (1.3e7, 1.3e8),
        (1.1e-10, 3.3e-10)
    ),
    (
        "Radiometry, L band", "D",
        (1.9e7, 3.0e7),
        (4.3e-10, 2.2e-9)
    ),
    (
        "Interferometric L band", "d",
        (2.2e7, 3.2e7),
        (1.4e-8, 2.1e-8)
    ),
    (
        "Radiometry, 60 GHz", "P",
        (6.4e6, 3.7e8),
        (2.2e-8, 1.5e-7)
    ),
    (
        "Radiometry, 183 GHz", ">",
        (8.0e8, 1.2e9),
        (6.9e-8, 1.0e-7)
    ),
    (
        "Limb sounding, sub-mm", "<",
        (8.0e5, 3.0e6),
        (2.8e-9, 7.4e-8)
    ),
    (
        "CMB radiometer / polarimeter", "*",
        (3.2e9, 1.7e10),
        (4.2e-10, 8.3e-10)
    ),
]

# ============================================================
# THERMAL REFERENCE
# Original value retained
# ============================================================

T_thermal = 290.0  # K

# Noise-equivalent free-space electric field
# Units: uV/m/sqrt(Hz)

E_thermal = 7.8e-3

# ============================================================
# RYDBERG REFERENCE
#
# H.-T. Tu et al.,
# "Approaching the standard quantum limit of a
# Rydberg-atom microwave electrometer,"
# Science Advances 10, eads0683 (2024).
# DOI: 10.1126/sciadv.ads0683
#
# Carrier frequency: 36.9 GHz
# Instantaneous 3-dB bandwidth: 2.3 MHz
# Sensitivity: 10.0 nV/cm/sqrt(Hz)
# ============================================================

f_rydberg_Hz = 36.9e9
B_rydberg_Hz = 2.3e6

# Reported sensitivity in nV/cm/sqrt(Hz)
E_rydberg_nV_cm = 10.0

# Convert nV/cm/sqrt(Hz) to V/m/sqrt(Hz)
E_rydberg_SI = E_rydberg_nV_cm * 1e-9 * 100.0

# Convert to plotting units
B_rydberg = B_rydberg_Hz * 1e-6
E_rydberg = E_rydberg_SI * 1e6

# Result:
# B_rydberg = 2.3 MHz
# E_rydberg = 1.0 uV/m/sqrt(Hz)

# ============================================================
# MATPLOTLIB CONFIGURATION
# ============================================================

plt.rcParams.update({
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
})

# ============================================================
# FIGURE AND AXES
# ============================================================

fig, ax = plt.subplots(figsize=(9.0, 5.86))

# Reserve space on the right for the three legends

fig.subplots_adjust(
    left=0.087,
    right=0.638,
    bottom=0.097,
    top=0.972
)

ax.set_xscale("log")
ax.set_yscale("log")

ax.set_xlim(1e-1, 1e5)

# Extended upper limit for the new Rydberg reference
ax.set_ylim(1e-6, 2e0)

ax.set_xlabel(
    "Instantaneous RF bandwidth (MHz)"
)

ax.set_ylabel(
    r"Noise equivalent free-space E-field "
    r"($\mu$V m$^{-1}$ Hz$^{-1/2}$)"
)

# Original colour scheme

color_coh = "#F2A07B"
color_inc = "#9DB7E0"

# ============================================================
# CATEGORY ENVELOPES
# ============================================================

def plot_group(data, color):
    """
    Plot category envelopes and corner markers.

    Each rectangle represents the independent minimum and
    maximum values of bandwidth and electric-field
    sensitivity given in the overview table.

    Corner markers do not necessarily represent individual
    measured instrument operating points.
    """

    handles = []

    for label, marker, B_Hz, E_SI in data:

        # Convert bandwidth from Hz to MHz
        B_min, B_max = np.asarray(B_Hz) * 1e-6

        # Convert sensitivity from V/m/sqrt(Hz)
        # to uV/m/sqrt(Hz)
        E_min, E_max = np.asarray(E_SI) * 1e6

        # ----------------------------------------------------
        # Shaded category envelope
        # ----------------------------------------------------

        rect = Rectangle(
            (B_min, E_min),
            B_max - B_min,
            E_max - E_min,
            facecolor=color,
            edgecolor="none",
            alpha=0.40,
            zorder=1,
        )

        ax.add_patch(rect)

        # ----------------------------------------------------
        # Lower-left and upper-right corner markers
        # ----------------------------------------------------

        ax.scatter(
            [B_min, B_max],
            [E_min, E_max],
            marker=marker,
            s=40,
            facecolor=color,
            edgecolor="black",
            linewidth=0.5,
            alpha=0.95,
            zorder=4,
        )

        # ----------------------------------------------------
        # Legend marker
        # ----------------------------------------------------

        handle = Line2D(
            [],
            [],
            linestyle="none",
            marker=marker,
            markersize=6,
            markerfacecolor=color,
            markeredgecolor="0.35",
            markeredgewidth=0.7,
            label=label,
        )

        handles.append(handle)

    return handles


# Plot coherent and incoherent receiver classes

handles_coh = plot_group(
    coherent,
    color_coh
)

handles_inc = plot_group(
    incoherent,
    color_inc
)

# ============================================================
# FREE-SPACE THERMAL FIELD REFERENCE
# ============================================================

thermal_handle = ax.axhline(
    y=E_thermal,
    color="black",
    linestyle=":",
    linewidth=1.5,
    label=(
        "Free-space thermal field,\n"
        "no mode selection (290 K)"
    ),
    zorder=3,
)

# ============================================================
# RYDBERG ELECTROMETER REFERENCE
# Tu et al. (2024)
# ============================================================

# ------------------------------------------------------------
# Horizontal dashed projection
# ------------------------------------------------------------

ax.plot(
    [ax.get_xlim()[0], B_rydberg],
    [E_rydberg, E_rydberg],
    color="black",
    linestyle="--",
    linewidth=0.6,
    zorder=3,
)

# ------------------------------------------------------------
# Vertical dashed projection
# ------------------------------------------------------------

ax.plot(
    [B_rydberg, B_rydberg],
    [E_rydberg, ax.get_ylim()[1]],
    color="black",
    linestyle="--",
    linewidth=0.6,
    zorder=3,
)

# ------------------------------------------------------------
# Rydberg reference star
# ------------------------------------------------------------

ax.scatter(
    B_rydberg,
    E_rydberg,
    marker="*",
    s=120,
    facecolor="white",
    edgecolor="black",
    linewidth=1.0,
    zorder=6,
)

# ------------------------------------------------------------
# Rydberg legend marker
# ------------------------------------------------------------

rydberg_handle = Line2D(
    [],
    [],
    linestyle="none",
    marker="*",
    markersize=11,
    markerfacecolor="white",
    markeredgecolor="black",
    markeredgewidth=1.0,
    label="Free-space Rydberg electrometer [132]",
)

# ============================================================
# MAJOR AND MINOR GRID
# ============================================================

ax.set_axisbelow(False)

ax.grid(
    visible=True,
    which="major",
    axis="both",
    linestyle=":",
    linewidth=0.6,
    color="0.69",
    alpha=0.65,
)

ax.grid(
    visible=True,
    which="minor",
    axis="both",
    linestyle=":",
    linewidth=0.4,
    color="0.78",
    alpha=0.45,
)

# ============================================================
# TICK FORMATTING
# ============================================================

ax.tick_params(
    axis="both",
    which="major",
    direction="out",
    length=4,
    width=0.8,
)

ax.tick_params(
    axis="both",
    which="minor",
    direction="out",
    length=2,
    width=0.5,
)

# ============================================================
# THREE SEPARATE LEGEND BOXES
# ============================================================

def add_legend(handles, title, y):
    """
    Add an independent legend box outside the main axes.
    """

    legend = ax.legend(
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

    ax.add_artist(legend)

    return legend


# Coherent receiver classes

legend_coh = add_legend(
    handles=handles_coh,
    title="Coherent",
    y=1.0,
)

# Incoherent receiver classes

legend_inc = add_legend(
    handles=handles_inc,
    title="Incoherent",
    y=0.75,
)

# Reference lines and points

legend_ref = add_legend(
    handles=[
        rydberg_handle,
        thermal_handle,
    ],
    title="Reference lines / points",
    y=0.375,
)

# ============================================================
# EXPORT FIGURE
# ============================================================

# Vector PDF for LaTeX publications

# ============================================================
# AUTOMATIC FIGURE BOUNDING BOX AND EXPORT
# ============================================================

# Include all three legends in the bounding-box calculation
extra_artists = [
    legend_coh,
    legend_inc,
    legend_ref,
]

# Ensure all legends participate in the layout
for legend in extra_artists:
    legend.set_in_layout(True)

# Calculate the actual figure geometry
fig.canvas.draw()

# Vector PDF
fig.savefig(
    "bandwidth_vs_efield_tu2024.pdf",
    format="pdf",
    bbox_inches="tight",
    bbox_extra_artists=extra_artists,
    pad_inches=0.12,
)

# High-resolution PNG
fig.savefig(
    "bandwidth_vs_efield_tu2024.png",
    format="png",
    dpi=600,
    bbox_inches="tight",
    bbox_extra_artists=extra_artists,
    pad_inches=0.12,
)

plt.show()

plt.show()

# ============================================================
# PRINT REFERENCE PARAMETERS
# ============================================================

print("Rydberg electrometer reference: Tu et al. (2024)")
print(f"Carrier frequency: {f_rydberg_Hz / 1e9:.1f} GHz")
print(f"3-dB bandwidth: {B_rydberg:.2f} MHz")
print(f"Sensitivity: {E_rydberg_nV_cm:.1f} nV/cm/sqrt(Hz)")
print(f"Sensitivity (SI): {E_rydberg_SI:.3e} V/m/sqrt(Hz)")
print(f"Sensitivity (plot): {E_rydberg:.3f} uV/m/sqrt(Hz)")

# ============================================================
# DISPLAY
# ============================================================

plt.show()
