""" Ce fichier contient les fonctions nécessaires pour simuler le modèle cardiovasculaire dynamique. """
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from Simul_setup import *

def omega(t,pump=True):
    """ La vitesse de rotation de la pompe en fonction du temps."""
    if not pump :
        return False
    #return 1000/20*(t) + 9000
    return  9000

def E(t):
    """Élastance E(t) = 1 / C(t)"""
    tn = (t % Tc) / Tmax
    return (Emax - Emin) * En(tn) + Emin

def C(t):
    """Compliance C(t) = 1 / E(t)"""
    return 1 / E(t)

def dCdt(t):
    """Dérivée numérique de C(t)."""
    return numerical_derivative(C, t)

# Matrices dynamiques
def A_C(x,t,pump=True):
    """Matrice A_C(t)"""
    C_t = C(t)
    C_dot = dCdt(t)  # Utilisation de la dérivée numérique
    R_star = Ri + Ro + Rk(x[0])+beta0

    return np.array([
        [-C_dot / C_t, 0, 0, 0, 0,pump*-1/C_t],
        [0, -1 / (RS * CR), 1 / (RS * CR), 0, 0,0],
        [0, 1 / (RS * CS), -1 / (RS * CS), 0, 1/CS,0],
        [0, 0, 0, 0, -1 / CA,pump*1/CA],
        [0, 0, -1 / LS, 1 / LS, -RC / LS,0],
        [pump*1/L_star,0,0,pump*-1/L_star,0,pump*-R_star/L_star]
    ])


def P_C(t):
    """Matrice P_C(t)"""
    C_t = C(t)
    return np.array([
        [1 / C_t, -1 / C_t],
        [-1 / CR, 0],
        [0, 0],
        [0, 1/CA],
        [0, 0],
        [0,0]
    ])


def p(x):
    """Vecteur p(x) basé sur les diodes"""
    x1, x2, x3, x4, x5, x6 = x
    return np.array([
        1 / RM * ramp(x2 - x1),
        1 / RA * ramp(x1 - x4)
    ])


# Équations différentielles
def systeme_cardiaque(x, t, pump=False):
    """Modèle cardiovasculaire dynamique"""
    A = A_C(x,t,pump)
    P = P_C(t)
    px = p(x)
    u = omega(t,pump)**2
    dxdt = A @ x + P @ px + pump*u*b
    return dxdt

initial_state = [7, 7, 77, 77, 0,0]  # États initiaux

def perturbation_aleatoire(initial_state, percentage=50):
    """
    Génère une perturbation pour chaque élément de state,
    proportionnelle à l'élément correspondant dans initial_state.
    """
    bounds = np.array(initial_state) * (percentage / 100)
    perturbation = np.random.uniform(-bounds, bounds)
    return perturbation

# Simuler le système avec perturbations aléatoires
def simul_avec_perturbation(initial_state, t, pump=True, num_perturbations=5, percentage=50):
    """" Fais la résolution de l'ODE avec des perturbations aléatoires."""
    states = []
    perturbations = []  # Stockage des perturbations
    current_state = initial_state

    for i in range(len(t)):
        # Résoudre l'ODE sur un petit intervalle
        solution = odeint(systeme_cardiaque, current_state, t[i:i+2], args=(pump,))
        current_state = solution[-1]

        # Ajouter des perturbations aléatoires à des moments choisis
        if np.random.rand() < num_perturbations / len(t):  # Probabilité de perturbation
            perturbation = perturbation_aleatoire(initial_state, percentage)
            current_state += perturbation
            perturbations.append((t[i], perturbation))  # Stocker le temps et la perturbation

        states.append(current_state)

    return np.array(states), perturbations

def simul_sans_perturbation(initial_state,t, pump=True):
    """ Retourne le systeme sans perturbation."""
    return odeint(systeme_cardiaque, initial_state, t, args=(pump,))


