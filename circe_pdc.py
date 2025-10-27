# WARNING: Uranie software must be sourced before executing this script. 

import ROOT
from URANIE import DataServer, UncertModeler
import pandas as pd 
import numpy as np

data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]

n = 27

# Array des observations expérimentales z_i
z = (Delta_P - 64 / Re ).reshape(n, 1)

# Calcul de h(x_i) pour les n essais
h = 64 / Re 
h = h.reshape(n,1)

# Array des écarts types expérimentaux pour les n essais
sd = 0.02 * 64 / Re 
sd = sd.reshape(n, 1)

# Array des simulations nominales après linéarisation, comme le code est linéaire, c'est un vecteur nul
y_nom = np.repeat(0., n)
y_nom = y_nom.reshape(n, 1)

# Array indexant les données de 0 à n-1
it = np.arange(n)
it = it.reshape(n,1)

# Création du DataServer
DataForCirce = np.concatenate((it, z, y_nom, h, sd), 1)
tds=DataServer.TDataServer()
tds.addAttribute("exp")
tds.addAttribute("code")
tds.addAttribute("h")
tds.addAttribute("sd")
tds.createTuple()
for i in range(n):
	tds.getTuple().Fill(DataForCirce[i,])

#Création d'un objet TCirce, on utilise la methode estimate() pour calculer les estimateurs de m et sigma
tc = UncertModeler.TCirce(tds, "exp", "code", "h", "sd")
tc.estimate()

# Recupération des estimateurs

m_estim = tc.getBVector()(0)
sigma2_estim = tc.getCMatrix()(0,0)
print(f"le biais est de = {m_estim}")
print(f" l'écart type est de {np.sqrt(sigma2_estim)}")