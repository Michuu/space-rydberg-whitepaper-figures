# %%
import cmasher  # noqa: F401
import matplotlib.pyplot as plt
import numpy as np
from arc import Rubidium87
from fractions import Fraction
import pandas as pd
import seaborn as sb
from scipy.constants import c as c0
from tqdm import tqdm

plt.rcParams["font.family"] = ["sans-serif"]
plt.rcParams["font.size"] = 14

# %%
atom = Rubidium87()
ls = {
    0: "S",
    1: "P",
    2: "D",
    3: "F",
}
s = Fraction(1, 2)
# %%
transitions = []


def state_iterator(nmin, nmax, delta_n=(0, 1)):
    for n_start in range(nmin, nmax + 1):
        for n_stop in [n_start - 2, n_start - 1, n_start, n_start + 1, n_start + 2]:
            for l in list(ls.keys())[:-1]:
                yield n_start, l, l + s, n_stop, l + 1, l + 1 + s


for states in tqdm(state_iterator(10, 150)):
    n1, l1, j1, n2, l2, j2 = states
    freq = c0 / atom.getTransitionWavelength(n1, l1, j1, n2, l2, j2) / 1e9
    d = atom.getDipoleMatrixElement(n1, l1, j1, j1, n2, l2, j2, j2, j2 - j1)
    if freq > 1e-3 and freq < 1e3:
        transitions.append((n1, n2, l1, l2, freq, np.abs(d)))
    elif freq < -1e-3 and freq > -1e3:
        transitions.append((n1, n2, l1, l2, -freq, np.abs(d)))
# %%
transitions = pd.DataFrame(
    transitions, columns=["n", "n_e", "l", "l_e", "frequency", "dipole"]
)
transitions.sort_values(by=["n", "frequency", "dipole"], inplace=True)
min(transitions["frequency"]), max(transitions["frequency"])
# %%
fig, ax0 = plt.subplots(figsize=(10, 6))
ax1 = ax0.twinx()
transitions["dn"] = transitions["n_e"] - transitions["n"]
g = transitions.groupby(["dn", "l", "l_e"])
colors = sb.color_palette("cmr.flamingo", n_colors=len(g.groups))
for c, (typ, group) in zip(colors, g):
    dn, l, l_e = typ
    start = f"n{ls[typ[1]]}"
    stop = f"{f'(n+{{{dn}}})' if dn > 0 else (f'(n-{{{-dn}}})' if dn < 0 else 'n')}{ls[typ[2]]}"
    label = rf"${start}\to {stop}$"
    group.plot(x="n", y="dipole", ax=ax1, legend=False, label=label, color=c, ls="-")
    group.plot(
        x="n",
        y="frequency",
        ax=ax0,
        label=label,
        logy=True,
        color=c,
        legend=False,
        ls="--",
    )

ax0.text(47, 2.2e2, "$\propto n^{-3}$", color="black")
ax1.text(45, 2500, r"$\propto n^{2}$", color="black")

ax1.legend(loc=1)
ax1.set_ylabel(r"Transition dipole moment [$a_0e$]")
ax0.set_ylabel(r"Frequency of transition [GHz]")
ax0.set_xlabel(r"Principal quantum number $n$")

fig.savefig("figures/rydberg_transitions.pdf", bbox_inches="tight")
# %%

# %%

transitions.plot.scatter(
    x="n",
    y="frequency",
    c="l",
    colormap="Set1",
    figsize=(10, 6),
    s=10,
    alpha=1,
    colorbar=False,
)
# %%
fig0, ax0 = plt.subplots(figsize=(10, 6))
ax1 = ax0.twinx()

transitions.plot.scatter(x="n", y="frequency", ax=ax0)
transitions.plot.scatter(x="n", y="dipole", secondary_y=True, ax=ax1)
ax0.plot(
    transitions["n"],
    1e7 * 1 / transitions["n"] ** 3,
    color="black",
    linestyle="--",
    label=r"$\propto n^{-3}$",
)
ax0.set_yscale("log")

# %%
