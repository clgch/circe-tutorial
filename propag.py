import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


n = 27
data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]

m_hat = 1.0058294255301192
sigma_hat = 0.1042260573877458

# Propagation d'incertitudes CIRCE

q05 = np.zeros(n)
q95 = np.zeros(n)

for i in range(n):

    L = np.random.normal(loc=m_hat, scale=sigma_hat, size=500)
    DP = 64 / Re[i]
    eps = np.random.normal(loc=0, scale=(0.02 * DP), size=500)

    DP_sim = L * DP + eps

    q05[i] = np.quantile(DP_sim, 0.05)
    q95[i] = np.quantile(DP_sim, 0.95)

plt.vlines(Re, q05, q95)
plt.plot(Re, Delta_P, "*")
plt.xlabel("Re")
plt.ylabel("deltaP")
plt.show()



