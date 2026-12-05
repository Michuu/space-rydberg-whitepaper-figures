# %%
"""Fig. 3 (right panel): Rb-87 Rydberg-Rydberg transition frequencies and dipole moments.

Computed with ARC (Sibalic et al. 2017). Outputs: figures/rydberg_transitions.pdf and
data/output/fig3_rydberg_transitions.csv. The left panel and the composite
(graphics/principles.pdf) were assembled in Inkscape.
"""
import arc
import cmasher  # noqa: F401
import matplotlib.pyplot as plt
import numpy as np
from arc import Rubidium87
from fractions import Fraction
import pandas as pd
import seaborn as sb
from scipy.constants import c as c0
from tqdm import tqdm

from figcommon import FIGURES, write_csv

plt.rcParams["font.family"] = ["sans-serif"]
plt.rcParams["font.size"] = 14

# %%
atom = Rubidium87()
ls = {0: "S", 1: "P", 2: "D", 3: "F", 4: "G", 5: "H"}
s = Fraction(1, 2)


def state_iterator(nmin, nmax, delta_n_max, l_max):
    for n_start in range(nmin, nmax + 1):
        for n_stop in range(n_start - delta_n_max, n_start + delta_n_max + 1):
            for l in range(l_max):
                yield n_start, l, l + s, n_stop, l + 1, l + 1 + s


# %%
FREQ_MIN = 1e-3
FREQ_MAX = 1e3
DELTA_N_MAX = 2
L_MAX = 3
N_START = 10
N_STOP = 150

transitions = []

for states in tqdm(state_iterator(N_START, N_STOP, DELTA_N_MAX, L_MAX)):
    n1, l1, j1, n2, l2, j2 = states
    freq = c0 / atom.getTransitionWavelength(n1, l1, j1, n2, l2, j2) / 1e9
    d = atom.getDipoleMatrixElement(n1, l1, j1, j1, n2, l2, j2, j2, j2 - j1)
    if freq > FREQ_MIN and freq < FREQ_MAX:
        transitions.append((n1, n2, l1, l2, freq, np.abs(d)))
    elif freq < -FREQ_MIN and freq > -FREQ_MAX:
        transitions.append((n1, n2, l1, l2, -freq, np.abs(d)))
# %%
transitions = pd.DataFrame(
    transitions, columns=["n", "n_e", "l", "l_e", "frequency", "dipole"]
)
transitions.sort_values(by=["n", "frequency", "dipole"], inplace=True)
out = transitions.rename(columns={"n": "n_initial", "n_e": "n_final", "l": "l_initial", "l_e": "l_final",
                                  "frequency": "frequency_GHz", "dipole": "dipole_moment_a0e"})
out.insert(4, "j_initial", out["l_initial"] + 0.5)
out.insert(5, "j_final", out["l_final"] + 0.5)
out.insert(0, "atom", f"Rb87 (ARC {arc.__version__})")
write_csv(out, "fig3_rydberg_transitions.csv")
min(transitions["frequency"]), max(transitions["frequency"])


# %%
def transition_label(dn, l, l_e):
    if dn > 0:
        stop_n = f"(n+{dn})"
    elif dn < 0:
        stop_n = f"(n-{-dn})"
    else:
        stop_n = f"n"
    return rf"$n{ls[l]}\to {stop_n}{ls[l_e]}$"


fig, ax0 = plt.subplots(figsize=(10, 6))
ax1 = ax0.twinx()
transitions["dn"] = transitions["n_e"] - transitions["n"]
g = transitions.groupby(["dn", "l", "l_e"])
colors = sb.color_palette("cmr.flamingo", n_colors=len(g.groups))
for color, (typ, group) in zip(colors, g):
    group.plot(
        x="n",
        y="dipole",
        ax=ax1,
        legend=False,
        label=transition_label(*typ),
        color=color,
        ls="-",
    )
    group.plot(
        x="n",
        y="frequency",
        ax=ax0,
        label=transition_label(*typ),
        logy=True,
        color=color,
        legend=False,
        ls="--",
    )

ax0.text(47, 2.2e2, r"$\propto n^{-3}$", color="black")
ax1.text(45, 2500, r"$\propto n^{2}$", color="black")

ax1.legend(loc=1)
ax1.set_ylabel(r"Transition dipole moment [$a_0e$]")
ax0.set_ylabel(r"Frequency of transition [GHz]")
ax0.set_xlabel(r"Principal quantum number $n$")

fig.savefig(FIGURES / "rydberg_transitions.pdf", bbox_inches="tight", metadata={"CreationDate": None})

# %%
