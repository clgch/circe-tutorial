import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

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

plt.hist(R, alpha=.5, label="Résidus standardisés")
plt.hist(white_noise, alpha=.5, label="Gaussienne N(0,1)")
plt.legend()
plt.show()