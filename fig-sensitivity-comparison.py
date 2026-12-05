#%%
"""Fig. 5: NEF of Rydberg receivers vs publication date.

Input: data/input/rydberg_nef_literature.csv. Reference numbers come from output.bbl.
Outputs: figures/Progress.pdf and data/output/fig5_nef_progress.csv.
"""
import numpy as np
import pandas as pd
import scipy as sp
import matplotlib.pyplot as plt
from adjustText import adjust_text
from figcommon import DATA_IN, FIGURES, parse_bbl, replace_refkeys_with_numbers, write_csv
ref_map = parse_bbl()
# adjustText jitters overlapping labels randomly; fix the seed for reproducible output
np.random.seed(0)

texts = []

#Rb = Rubidium()
h_pl = sp.constants.h
c = sp.constants.c
kB = sp.constants.Boltzmann
a0 = 5.291772e-11
e_c = sp.constants.e
ep0 = sp.constants.epsilon_0

def T_n(f,NEF):
    G = 3/2
    Lmbda = np.sqrt( (8*np.pi*f**2) / (sp.constants.epsilon_0*(c**3)*G) )
    return (1/kB)*(NEF/Lmbda)**2

def NEF_mu(f,NEF):
    return 1e6*NEF

def NEF_Ryd(f, T):
    G=3/2
    return np.sqrt(8*np.pi*f**2/(sp.constants.epsilon_0*sp.constants.c**3*G))*np.sqrt(sp.constants.k*T)

plt.rcParams.update({'font.size': 15})

plt.figure(figsize=(11,5))

import matplotlib.pyplot as plt

# ======================
# 1. Define Styling
# ======================

colors = {
    "Heterodyning": (102/255, 194/255, 165/255),  # greenish
    "Fluorescence": (252/255, 141/255, 98/255),   # orange
    "A-T Splitting": (231/255, 212/255, 124/255),  # yellow
    "Off-resonant AC-Stark":     (220/255, 220/255, 220/255),  # grayish
    "Miscellaneous":        (0.6, 0.2, 0.6)               # purple-ish (custom)
}

markers = {
    "Heterodyning": "o",
    "Fluorescence": "o",
    "A-T Splitting": "o",
    "Off-resonant AC-Stark":     "o",
    "Miscellaneous":"o",
}

# ======================
# 2. Define Data
# ======================

lit = pd.read_csv(DATA_IN / "rydberg_nef_literature.csv")
data = {
    method: [
        {"year": r.year_plotted, "freq": r.carrier_frequency_Hz, "tau": r.nef_V_m_sqrtHz, "label": r.label}
        for r in g.itertuples()
    ]
    for method, g in lit.groupby("method", sort=False)
}



# ======================
# 4. Plot everything
# ======================
plt.xlabel('Publication Date (Year)')
plt.xlim([2017,2027.2])
plt.ylim([0.6e-1,1.2e4])
plt.yscale('log')
plt.ylabel(r'Noise Equivalent Field (μVm$^{-1}/\sqrt{\rm Hz}$)')
ax = plt.gca()

for method, points in data.items():
    color = colors[method]
    marker = markers[method]
    
    for i, p in enumerate(points):
        x = p["year"]
        y = NEF_mu(p["freq"], p["tau"])
        label = method if i == 0 else None  # label only once per group
        c1=[c*0.7 for c in color]
        c2=[1-0.6*(1-c) for c in color]
        plt.plot(x, y, marker=marker, color=c1, markerfacecolor=c2, markersize=10, label=label if label else None)
        t = ax.text(x, y, replace_refkeys_with_numbers(p["label"], ref_map), size=10,  bbox=dict(boxstyle='round',pad=0.09,facecolor=c2, alpha=0.2))
        texts.append(t)

# --- separate arrow for the (2012) point ---
# find the entry that has "(2012)" in its label
special_point = None
special_color = None

# find the entry that has "(2012)" in its label
for method, points in data.items():
    for p in points:
        if "(2012)" in p.get("label", ""):
            x = p["year"]
            y = NEF_mu(p["freq"], p["tau"])   # use tau, not time
            special_point = (x, y)
            special_color = [c*0.7 for c in colors[method]] # color from colors dict
            break
    if special_point:
        break

# draw the arrow (in data coordinates), short and thicker
if special_point:
    x, y = special_point
    delta_years = 0.3  # how far left the arrow goes (in years). adjust as needed
    plt.annotate(
        "",                      # no text, just the arrow
        xy=(x-0.03, y),               # tail at the data point
        xytext=(x - delta_years, y),  # head at x - delta_years (data coords)
        textcoords="data",       # interpret xytext in data coordinates
        arrowprops=dict(
            arrowstyle="<-",     # arrowhead points left (toward axis)
            color=special_color,
            lw=2.5               # thicker arrow
        ),
        va="center"
    )

# add legend
leg = plt.legend(prop={'size': 10},loc=3)

#plt.tight_layout()

# adjust text labels
# fixed iteration count (default is a 1 s time limit, which makes the layout machine-dependent)
adjust_text(texts, arrowprops=dict(arrowstyle='->', color='grey', lw=0.8, alpha=0.5), expand=(1.2, 2.2), ax=ax, iter_lim=1000)


plt.savefig(FIGURES / 'Progress.pdf',transparent=True,dpi=600,bbox_inches='tight',metadata={'CreationDate': None})

# Source data as plotted
out = lit.copy()
out["nef_uV_m_sqrtHz_plotted"] = 1e6 * out["nef_V_m_sqrtHz"]
out["reference_number"] = out["bibkey"].map(ref_map)
out["label_in_figure"] = [replace_refkeys_with_numbers(l, ref_map) for l in out["label"]]
write_csv(out, "fig5_nef_progress.csv")
# %%
