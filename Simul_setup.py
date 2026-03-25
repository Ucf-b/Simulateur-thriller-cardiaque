""" Ce fichier contient les constantes du système et les fonctions auxiliires"""
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# Définition des constantes
Emax = 2      # mmHg/ml (2 pour un coeur sain, 0.7 pour un coeur malade)
Emin = 0.06   # mmHg/ml
HR = 60       # battements par minute
Tc = 60/HR      # Durée d'un cycle cardiaque
Tmax = 0.2 + 0.15*Tc # Temps maximal du cycle cardiaque


# Nombre de cycles cardiaques à simuler
num_cycles = 10 # Exemple : 5 cycles
simulation_time = num_cycles * Tc  # Durée totale de la simulation

# Intervalle de temps
t = np.linspace(0, simulation_time, 1000)  # 1000 points pour la simulation

# Paramètres physiologiques
RS = 1.0000   # Résistance vasculaire systémique (mmHg·s/ml)
RM = 0.0050   # Résistance valve mitrale (mmHg·s/ml)
RA = 0.0010   # Résistance valve aortique (mmHg·s/ml)
RC = 0.0398   # Résistance caractéristique (mmHg·s/ml)
CR = 4.4000   # Compliance de l'oreillette gauche (ml/mmHg)
CS = 1.3300   # Compliance systémique (ml/mmHg)
CA = 0.0800   # Compliance aortique (ml/mmHg)
LS = 0.0005   # Inertance du sang dans l'aorte (mmHg·s²/ml)

#Paramètres de la pompe
Ri = 0.0677
Ro = 0.0677
x1_m = 1
alpha = -3.5

Li = 0.0127
Lo = 0.0127

beta0 = 0.17070
beta1 = 0.02177
beta2 = -9.9025e-7

L_star = Li+Lo+beta1

b = np.array([0,0,0,0,0,-beta2/L_star])
V0 = 10 #Volume ventriculaire initial


def numerical_derivative(func, t, h=1e-6):
    """Calcul d'une dérivée numérique """
    return (func(t + h) - func(t - h)) / (2 * h)

def En(tn):
    """Fonction double hill normalisée En(tn)"""
    return 1.55 * ((tn / 0.7)**1.9 / (1 + (tn / 0.7)**1.9)) * (1 / (1 + (tn / 1.17)**21.9))

def Rk(x):
    return max(0,alpha*(x-x1_m))

def ramp(x):
    """Fonction rampe r(x)"""
    return np.maximum(0, x)