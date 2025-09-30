import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 

data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]
f = 64 / Re

# Simu nominale versus mesures

x = np.linspace(np.amin(f), np.amax(f), 100)

plt.plot(x, x, 'b-')
plt.plot(x, 0.98 * x, 'b--')
plt.plot(x, 1.02 * x, 'b--')
plt.plot(f, Delta_P, '*')
plt.xlabel("DeltaP_nom")
plt.ylabel("DeltaP_sim")
plt.show()