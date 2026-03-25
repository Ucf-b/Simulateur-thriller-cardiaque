"""Ce code permet de tester les influences des paramètres sur les boucles PV (Pression Volume) du coeur."""

import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from Simul_Python import *
################################## À MODIFIER POUR LA SIMULATION #################################### #
pump = True
X0 = [7, 7, 77, 77, 0, 0]  # Conditions initiales
t = np.linspace(0, 5 * Tc, 1000)  # Temps total pour 5 cycles
##################################################################################################### #


# Paramètres physiologiques de base
base_params = {
    "RS": 1.0000,
    "RM": 0.0050,
    "RA": 0.0010,
    "RC": 0.0398,
    "CR": 4.4000,
    "CS": 1.3300,
    "CA": 0.0800,
    "LS": 0.0005,
    "Li": 0.0127,
    "Lo": 0.0127,
    "Ri": 0.0677,
    "Ro": 0.0677,
    "beta0": 0.17070,
    "beta1": 0.02177,
    "beta2": -9.9025e-7,
}

def A_C(x, t, params, pump=True):
    C_t = C(t)
    C_dot = dCdt(t)
    R_star = params["Ri"] + params["Ro"] + Rk(x[0]) + params["beta0"]
    L_star = params["Li"] + params["Lo"] + params["beta1"]

    return np.array([
        [-C_dot / C_t, 0, 0, 0, 0, -1 / C_t if pump else 0],
        [0, -1 / (params["RS"] * params["CR"]), 1 / (params["RS"] * params["CR"]), 0, 0, 0],
        [0, 1 / (params["RS"] * params["CS"]), -1 / (params["RS"] * params["CS"]), 0, 1 / params["CS"], 0],
        [0, 0, 0, 0, -1 / params["CA"], 1 / params["CA"] if pump else 0],
        [0, 0, -1 / params["LS"], 1 / params["LS"], -params["RC"] / params["LS"], 0],
        [1 / L_star if pump else 0, 0, 0, -1 / L_star if pump else 0, 0, -R_star / L_star if pump else 0],
    ])

def P_C(t, params):
    return np.array([
        [1 / C(t), -1 / C(t)],
        [-1 / params["CR"], 0],
        [0, 0],
        [0, 1 / params["CA"]],
        [0, 0],
        [0, 0]
    ])

def p(x, params):
    x1, x2, x3, x4, x5, x6 = x
    return np.array([
        1 / params["RM"] * max(0, x2 - x1),
        1 / params["RA"] * max(0, x1 - x4)
    ])

def system(x, t, params, pump=True):
    A = A_C(x, t, params, pump)
    P = P_C(t, params)
    px = p(x, params)
    u = omega(t)**2
    b = np.array([0, 0, 0, 0, 0, -params["beta2"] / (params["Li"] + params["Lo"] + params["beta1"])])
    dxdt = A @ x + P @ px + pump * u * b
    return dxdt

# Simulations pour les variations de paramètres
def simulate_variations(base_params, param_name, variation_range, t, X0, pump):
    results = {}
    for value in variation_range:
        params = base_params.copy()
        params[param_name] = value
        solution = odeint(system, X0, t, args=(params, pump))
        results[value] = solution
    return results

# Configuration de la simulation pour 5 cycles cardiaques


for param in base_params:
    # Variation d'un paramètre et affichage des résultats
    param_to_vary = param
    val = base_params[param]
    variation_range = np.linspace(0.5 * val, 1.5 * val, 5)  # ±50% autour de la valeur initiale
    results = simulate_variations(base_params, param_to_vary, variation_range, t, X0, pump)

    # Tracé des PV loops (LVP en fonction de LVV) pour le 5e cycle
    plt.figure(figsize=(10, 6))
    for value, solution in results.items():
        # Index du 5e cycle
        t_5th_cycle = t[(t >= 4 * Tc) & (t <= 5 * Tc)]  # Temps du 5e cycle
        solution_5th_cycle = solution[(t >= 4 * Tc) & (t <= 5 * Tc)]  # Solutions correspondantes

        LVP = solution_5th_cycle[:, 0]  # LVP (Left Ventricular Pressure)
        LVV = C(t_5th_cycle) * LVP + V0  # LVV (Left Ventricular Volume)
        plt.plot(LVV, LVP, label=f"{param_to_vary}={value:.2f}")

    plt.title(f"PV Loops pour différentes valeurs de {param_to_vary} (5e cycle)")
    plt.xlabel("Volume Ventriculaire Gauche (LVV) [ml]")
    plt.ylabel("Pression Ventriculaire Gauche (LVP) [mmHg]")
    plt.legend()
    plt.grid()
    plt.show()

