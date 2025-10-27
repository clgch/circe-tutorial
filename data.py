import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
from matplotlib import rc

rc('text', usetex=True)
rc('font', **{'family': 'serif', 'serif': ['Computer Modern'], 'size': 28})
rc('lines', linewidth=2)
rougeCEA = "#b81420"
orangeEDF = "#fe5716"
bleuEDF = "#10367a"

data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]
f = 64 / Re

tau = np.mean((np.abs(f - Delta_P) < 2 * 0.02 * f ) * 1.0)
print(tau)

# Simu nominale versus mesures

x = np.linspace(np.amin(f), np.amax(f), 100)

plt.figure(figsize=(14, 8))
plt.errorbar(f, Delta_P, yerr=[2 * 0.02 * f], fmt='o', capsize=5, label=r'$f_{\rm frot}^{\rm exp}$', color=bleuEDF)
plt.plot(f, f, 'x', markersize=15, color=orangeEDF, label=r"$f_{\rm frot}^{\rm mod}$")
plt.legend()
plt.xlabel(r"$f^{\rm mod}$ (s.u.)")
plt.ylabel(r"$f^{\rm exp}$ (s.u.)")
plt.tight_layout()
plt.show()
#plt.savefig(f"figures/ecart_nom_exp.pdf", format="pdf", dpi=300, bbox_inches='tight')

