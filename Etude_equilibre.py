import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from Simul_Python import *
from Periodicité import *
"""
Ce script analyse la stabilité d'un système dynamique en recherchant des cycles limites avant et après des perturbations.
Il compare les trajectoires et périodes des cycles limites trouvés et affiche les résultats sous forme de texte et de graphiques.
"""

################################## A modifier pour la simulation #############################################

initial_state = [7, 77, 7, 77, 0, 0] # État initial par défaut [7,77,7,77,0,0]
t_span = np.linspace(0, 50, 10000)  # Intervalle de simulation
grid_size = 10  # Taille de la grille pour explorer les conditions initiales
tol = 1 # Tolérance pour considérer une trajectoire comme périodique
pump = True
rapport_pert = 1.01 # Rapport de perturbation
#######################################################################################################


# Appliquer des perturbations
perturbed_conditions = [x * rapport_pert for x in initial_state]  # Exemple de perturbation : augmenter chaque composante de 1%

# Recherche du premier cycle limite (avant perturbations)
cycle_limite1, periode1 = find_limit_cycle(systeme_cardiaque,initial_state, t_span, pump, tol)

# Recherche du second cycle limite (après perturbations)
cycle_limite2, periode2 = find_limit_cycle(systeme_cardiaque, perturbed_conditions, t_span, pump, tol)

# Comparaison des cycles limites
if cycle_limite1 is not None and cycle_limite2 is not None:
    # Comparer les périodes
    periode_difference = abs(periode1 - periode2)
    print(f"Différence entre les périodes : {periode_difference:.5f} s")

    # Comparer les cycles limite (états)
    cycle_difference = np.linalg.norm(cycle_limite1 - cycle_limite2, axis=1).mean()

    # Vérification de la stabilité
    if periode_difference < 0.01 and cycle_difference < 10:
        print("Le système est stable : convergence après perturbations.")
    else:
        print("Le système est instable : pas de convergence après perturbations.")

    # Visualisation des cycles limites
    plt.figure(figsize=(10, 6))
    plt.plot(cycle_limite1[:, 0], cycle_limite1[:, 1], label="Cycle limite 1 (avant perturbations)")
    plt.plot(cycle_limite2[:, 0], cycle_limite2[:, 1], label="Cycle limite 2 (après perturbations)")
    plt.xlabel('LVP')
    plt.ylabel('LAP')
    plt.title(f"Comparaison des cycles limites avec perturbation de l'ordre de {(rapport_pert-1)*100:.2f} % (Période 1: {periode1:.2f}s, Période 2: {periode2:.2f}s)")
    plt.legend()
    plt.grid()
    plt.show()
else:
    print("Impossible de comparer les cycles limites : l'un des cycles est introuvable.")
