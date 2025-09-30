import ROOT
from URANIE import DataServer, UncertModeler
import pandas as pd 
import numpy as np

data = pd.read_csv("data.csv").values[:, 1:]

Re = data[:, 0]
Delta_P = data[:, 1]

n = 27
B = 20

m_estim = np.zeros(B)
sigma_estim = np.zeros(B)

m_hat = 1.0058294255301192
sig_hat = 0.1042260573877458

for b in range(B):

    Re_boot = np.random.choice(Re, size=n)
    Delta_P_boot = np.random.choice(Delta_P, size=n)

    # Array des observations expérimentales z_i
    z = Delta_P_boot.reshape(n, 1)

    # Calcul de h(x_i) pour les n essais
    h = 64 / Re_boot 
    h = h.reshape(n,1)

    # Array des écarts types expérimentaux pour les n essais
    sd = 0.02 * 64 / Re_boot 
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

    m_estim[b] = tc.getBVector()(0)
    sigma_estim[b] = np.sqrt(tc.getCMatrix()(0,0))


print(f"NEC pour m = {np.std(m_estim) / m_hat}")
print(f"NEC pour sigma = {np.std(sigma_estim) / sig_hat}")