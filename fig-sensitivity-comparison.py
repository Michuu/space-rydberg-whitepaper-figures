import numpy as np
import scipy as sp
import matplotlib.pyplot as plt
from arc import *


Rb = Rubidium()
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

plt.rcParams.update({'font.size': 15})

plt.figure(figsize=(10*np.sqrt(2),10/np.sqrt(2)))

plt.plot(2023.8,NEF_mu(13.9e9,0.4e-6),'bo',label='Wave-mixing')
plt.annotate('13.9 GHz',(2023.8,NEF_mu(13.918e9,0.4e-6)),size=9.5)


plt.plot(2024.4,NEF_mu(10.2e9,1.58e-6),'go')
plt.annotate('10.2 GHz',(2024.4,NEF_mu(10.22e9,1.58e-6)),size=9.5)

plt.plot(2022,NEF_mu(10.68e9,1.25e-6),'go')
plt.annotate('10.68 GHz',(2022,NEF_mu(10.68e9,1.25e-6)),size=9.5)

plt.plot(2021.8,NEF_mu(17.04e9,3e-6),'go',label='Heterodyning')
plt.annotate('17.04 GHz',(2021.8,NEF_mu(17.04e9,3e-6)),size=9.5)

plt.plot(2019,NEF_mu(19.626e9,79e-6),'go')
plt.annotate('19.6 GHz',(2019,NEF_mu(19.626e9,79e-6)),size=9.5)

plt.plot(2017.4,NEF_mu(5.047e9,5e-6/1e-2),'yo',label='AT Splitting')
plt.annotate('5.05 GHz',(2017.4,NEF_mu(5.047e9,5e-6/1e-2)),size=9.5)

plt.plot(2020,NEF_mu(6.947e9,5.5e-6),'go')
plt.annotate('6.95 GHz',(2020,NEF_mu(6.947e9,5.5e-6)),size=9.5)

plt.plot(2024.1,NEF_mu(19.626e9,0.25*30e-6),'ro',label='Fluorescence')
plt.annotate('19.6 GHz',(2024.1,NEF_mu(19.626e9,0.25*30e-6)),size=9.5)

plt.plot(2017.4,NEF_mu(14e9,30e-6/1e-2),'yo')
plt.annotate('14 GHz (2012)',(2017.4,NEF_mu(14e9,30e-6/1e-2)),size=9.5)

plt.plot(2024.5,NEF_mu(338.7e9,2.88e-6/1e-2),'go')
plt.annotate('339 GHz',(2024.5,NEF_mu(338.7e9,2.88e-6/1e-2)),size=9.5)

plt.plot(2024.5,NEF_mu(10e9,10e-9/1e-2),'mo',label='Misc.')
plt.annotate('10 GHz',(2024.5,NEF_mu(10e9,10e-9/1e-2)),size=9.5)

plt.plot(2023.7,NEF_mu(96e9,7.9e-6),'go')
plt.annotate('96 GHz',(2023.2,NEF_mu(96e9,7.9e-6)),size=9.5)

plt.plot(2023.4,NEF_mu(7.6e9,5.1e-9/1e-2),'go')
plt.annotate('7 GHz',(2023.5,NEF_mu(7.6e9,5.1e-9/1e-2)),size=9.5)

plt.plot(2024 + 11/12,NEF_mu(36.9e9,10e-9/1e-2),'go')
plt.annotate('36.9 GHz',(2024 + 11/12,NEF_mu(36.9e9,10e-9/1e-2)),size=9.5)

plt.plot(2023 + 3/12,NEF_mu( 0.655e9,13e-6),'go')
plt.annotate('655 MHz',(2023 + 3/12,NEF_mu( 0.655e9,13e-6)),size=9.5)

plt.plot(2022 + 7/13,NEF_mu( 0.03e9,37.3e-6/1e-2),'co')
plt.annotate('30 MHz',(2022 + 7/13,NEF_mu( 0.03e9,37.3e-6/1e-2)),size=9.5)

plt.plot(2024 + 1/13,NEF_mu( 16.03e9,62e-9/1e-2),'go')
plt.annotate('16.03 GHz',(2024 + 1/13,NEF_mu( 16.03e9,62e-9/1e-2)),size=9.5)

plt.plot(2023 + 7/13,NEF_mu( 2.3e9,70e-6),'go')
plt.annotate('2.3 GHz',(2023 + 7/13,NEF_mu(2.3e9,70e-6)),size=9.5)

plt.plot(2020 + 5/13,NEF_mu(0.03e9,0.34e-3),'co',label='OR Stark')
plt.annotate('1 kHz',(2020 + 5/13,NEF_mu( 0.03e9,0.34e-3)),size=9.5)

plt.plot(2022+5/13,NEF_mu(1.3e9,5.5e-6),'go')
plt.annotate('1.3 GHz',(2022+5/13,NEF_mu(1.3e9,5.5e-6)),size=9.5)

plt.plot(2024+11/13,NEF_mu(1.3e9,1.71e-6),'co')
plt.annotate('10.1 MHz',(2024+11/13,NEF_mu(1.3e9,1.71e-6)),size=9.5)

plt.plot(2024+11/13,NEF_mu(109e9,1.25e-6/1e-2),'mo')
plt.annotate('109 GHz',(2024+11/13,NEF_mu(109e9,1.25e-6/1e-2)),size=9.5)

plt.plot(2025+3/13,NEF_mu(18.3e9,45e-9/1e-2),'mo')
plt.annotate('10.7 GHz',(2025+3/13,NEF_mu(1.3e9,45e-9/1e-2)),size=9.5)


# Noise temp ranges (in Kelvin) at different frequencies
ranges = {
    "3 GHz LNA": (30, 50),
    "30 GHz LNA": (100, 200),
    "100 GHz LNA": (300, 600)
}
freqs = {
    "3 GHz LNA": 3e9,
    "30 GHz LNA": 30e9,
    "100 GHz LNA": 100e9
}

def NEF_Ryd(f, T):
    G=3/2
    return np.sqrt(8*np.pi*f**2/(sp.constants.epsilon_0*sp.constants.c**3*G))*np.sqrt(sp.constants.k*T)

# Plot spans
colors = ['lightblue', 'lightgreen', 'lightcoral']
for (label, (Tmin, Tmax)), color in zip(ranges.items(), colors):
    f = freqs[label]
    ymin = NEF_Ryd(f, Tmin)*1e6
    ymax = NEF_Ryd(f, Tmax)*1e6
    plt.axhspan(ymin, ymax, facecolor=color, alpha=0.4, label=label)

# Optional single reference lines at midpoints
for label, (Tmin, Tmax) in ranges.items():
    f = freqs[label]
    ymid = NEF_Ryd(f, 0.5*(Tmin+Tmax))*1e6
    plt.axhline(ymid, ls='--',alpha=0.4, color='grey')




plt.xlabel('Publication Date (Year)')
plt.xlim([2017,2027])
plt.yscale('log')
plt.ylabel(r'Noise Equivalent Field (μVm$^{-1}/\sqrt{\rm Hz}$)')
plt.legend(prop={'size': 10},loc=3)
plt.show()