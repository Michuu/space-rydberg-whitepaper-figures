#%%
import numpy as np
import scipy as sp
import matplotlib.pyplot as plt
#from arc import *
from adjustText import adjust_text
import re
#%%
def parse_bbl(bbl_path):
    """
    Parse a .bbl file and return a dict mapping {bibkey: number}.
    Supports both classic BibTeX (\bibitem{key})
    and BibLaTeX (\bibitem[...]{key}) formats.
    """
    with open(bbl_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Match both forms:
    #   \bibitem{key}
    #   \bibitem[anything]{key}
    pattern = r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}"
    matches = re.findall(pattern, content)

    # Map keys to numeric order
    return {key.strip(): i + 1 for i, key in enumerate(matches)}

def replace_refkeys_with_numbers(label, ref_map):
    """
    Replace [refkey] in label with [refnum] from ref_map.
    Example: "13.9 GHz [borowka2024conversion]" → "13.9 GHz [39]"
    """
    def repl(match):
        key = match.group(1).strip()
        if key in ref_map:
            return f"[{ref_map[key]}]"
        else:
            return f"[{key}]"  # leave unchanged if key not found

    return re.sub(r"\[([^\]]+)\]", repl, label)

ref_map = parse_bbl('output.bbl')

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
    "Wave-mixing + photon-counting":  (141/255, 160/255, 203/255),  # bluish
    "Heterodyning": (102/255, 194/255, 165/255),  # greenish
    "Fluorescence": (252/255, 141/255, 98/255),   # orange
    "A-T Splitting": (231/255, 212/255, 124/255),  # yellow
    "Off-resonsant AC-Stark":     (220/255, 220/255, 220/255),  # grayish
    "Miscellaneous":        (0.6, 0.2, 0.6)               # purple-ish (custom)
}

markers = {
    "Wave-mixing + photon-counting":  "o",
    "Heterodyning": "o",
    "Fluorescence": "o",
    "A-T Splitting": "o",
    "Off-resonsant AC-Stark":     "o",
    "Miscellaneous":"o",
}

# ======================
# 2. Define Data
# ======================

data = {
    "A-T Splitting": [
        {"year": 2017.4, "freq": 5.047e9, "tau": 5e-6/1e-2, "label": "5.05 GHz [kumar2017lockin]"},
        {"year": 2017.4, "freq": 14e9, "tau": 30e-6/1e-2, "label": "14 GHz (2012) [sedlacek2012microwave]"},
        {"year": 2024 + 11/13, "freq": 109e9, "tau": 1.25e-6/1e-2, "label": "109 GHz [bohaichuk2023three]"},
        {"year": 2025 + 3/13, "freq": 18.3e9, "tau": 45e-9/1e-2, "label": "18.3 GHz [venu2025three]"},
    ],
    
    "Fluorescence": [
        {"year": 2024.1, "freq": 19.626e9, "tau": 0.25*30e-6, "label": "19.6 GHz [prajapati2024fluorescence]"},
    ],
            "Wave-mixing + photon-counting": [
        {"year": 2023.8, "freq": 13.9e9, "tau": 0.4e-6, "label": f"13.9 GHz [borowka2024conversion]"},
    ],
    "Heterodyning": [
        {"year": 2024.4, "freq": 10.2e9, "tau": 1.58e-6, "label": "10.2 GHz [sandidge2024structures]"},
        {"year": 2022.0, "freq": 10.68e9, "tau": 1.25e-6, "label": "10.68 GHz [cai2022sensitivity]"},
        {"year": 2021.8, "freq": 17.04e9, "tau": 3e-6, "label": "17.04 GHz [prajapati2021enhancement]"},
        {"year": 2019.0, "freq": 19.626e9, "tau": 79e-6, "label": "19.6 GHz [gordon2019weak]"},
        {"year": 2020.0, "freq": 6.947e9, "tau": 5.5e-6, "label": "6.95 GHz [jing2020superhet]"},
        {"year": 2023.7, "freq": 96e9, "tau": 7.9e-6, "label": "96 GHz [legaie2024mmwave]"},
        {"year": 2023.4, "freq": 7.6e9, "tau": 5.1e-9/1e-2, "label": "7 GHz [cai2023sensitivity]"},
        {"year": 2024 + 11/12, "freq": 36.9e9, "tau": 10e-9/1e-2, "label": "36.9 GHz [tu2024approaching]"},
        {"year": 2023 + 3/12, "freq": 0.655e9, "tau": 13e-6, "label": "655 MHz [brown2023very]"},
        {"year": 2024 + 1/13, "freq": 16.03e9, "tau": 62e-9/1e-2, "label": "16.03 GHz [yang2024highly]"},
        {"year": 2023 + 7/13, "freq": 2.3e9, "tau": 70e-6, "label": "2.3 GHz [elgee2023satellite]"},
        {"year": 2022 + 5/13, "freq": 1.3e9, "tau": 5.5e-6, "label": "1.3 GHz [holloway2022rydberg]"},
    ],

    "Off-resonsant AC-Stark": [
        {"year": 2020 + 5/13, "freq": 0.03e9, "tau": 0.34e-3, "label": "1 kHz [jau2020vapor]"},
    ],
    "Miscellaneous": [
        {"year": 2024.5, "freq": 10e9, "tau": 10e-9/1e-2, "label": "10 GHz [romalis2024rades]"},
        {"year": 2022 + 7/13, "freq": 0.03e9, "tau": 37.3e-6/1e-2, "label": "30 MHz [liu2022highly]"},
    ]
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
adjust_text(texts, arrowprops=dict(arrowstyle='->', color='grey', lw=0.8, alpha=0.5), expand=(1.2, 2.2), ax=ax)


plt.savefig('figures/Progress.pdf',transparent=True,dpi=600,bbox_inches='tight')
# %%
