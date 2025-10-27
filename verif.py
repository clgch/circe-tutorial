import pandas as pd 
import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt
from matplotlib import rc

rc('text', usetex=True)
rc('font', **{'family': 'serif', 'serif': ['Computer Modern'], 'size': 28})
rc('lines', linewidth=3)
rougeCEA = "#b81420"
orangeEDF = "#fe5716"
bleuEDF = "#10367a"

data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]

m_hat = 1.0058294255301192
sig_hat = 0.1042260573877458

white_noise = np.random.normal(size=27)

# Calcul des résidus standardisés
f = 64 / Re
sig_eps = 0.02 * f

R = (Delta_P - m_hat * f) / np.sqrt((sig_hat * f) ** 2 + sig_eps ** 2)

x = np.linspace(norm.ppf(0.001), norm.ppf(0.999), 1000)

plt.figure(figsize=(14, 8))
plt.hist(R, label=r"$r'_i$", density=True, color=orangeEDF)
plt.plot(x, norm.pdf(x), label=r"$\mathcal{N}(0, 1)$", color=bleuEDF)
plt.legend()
plt.tight_layout()
#plt.show()
plt.savefig(f"figures/std_res.pdf", format="pdf", dpi=300, bbox_inches='tight')