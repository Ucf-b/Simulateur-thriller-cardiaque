"""
Ce script simule le comportement d'un système dynamique en fonction de différents scénarios, à travers une fonction de simulation et des scénarios spécifiques. 

Le script permet de moduler les conditions de simulation, d'utiliser des fonctions de scénario variées et d'ajuster les paramètres de simulation, tels que la durée et la résolution temporelle.

### Paramètres modifiables :
1. **t** : Un tableau de temps (de type `numpy.ndarray`) représentant les instants de simulation. Modifier ce paramètre permet d'ajuster la durée ou la fréquence de la simulation.
2. **scenario_func** : Une fonction définissant le scénario spécifique à simuler. La fonction choisie influe sur l'évolution des variables du système. Les scénarios disponibles sont les suivants :
   - `scenario_1` : Alternance périodique.
   - `scenario_2` : Désactivation temporaire.
   - `scenario_3` : Activation si LVP < 40 (nécessite `base_solution` pour les scénarios avancés).
   - `scenario_4` : Activation si HR > 100.
   - `scenario_5` : Activation si X5 < 2 (nécessite `base_solution` pour les scénarios avancés).
3. **advanced** : Booléen déterminant si un scénario avancé est utilisé (True) ou un scénario simple (False). Lorsqu'il est True, la fonction de simulation s'adapte à des scénarios nécessitant une solution de base.
4. **base_solution** : Solution de base (tableau numpy) utilisée uniquement pour les scénarios avancés. Cette variable est requise si le paramètre `advanced` est activé.

### Sortie du script :
Le résultat de l'exécution de la fonction `simulate_system` est un tableau numpy représentant l'état du système à chaque instant de temps. Cette sortie permet de visualiser l'évolution des variables d'état du système selon les paramètres et scénarios définis.

L'ensemble du script peut être utilisé pour analyser la dynamique d'un système en fonction de différentes conditions, en ajustant les paramètres temporels et en choisissant le scénario approprié.
"""
import numpy as np
from matplotlib import pyplot as plt
from Simul_Python import *

# Temps de simulation
t = np.linspace(0, 30, 3000)

def omega(t, pump_enabled=True):
    base_omega = 0*(16 - 9) * 10**3 / 70 * t + 9000  # Profil linéaire
    return base_omega*pump_enabled

# Scénarios simples
def scenario_1(t): return (t % 10) < 5
def scenario_2(t): return ~(np.logical_and(10 <= t, t <= 20))
def scenario_4(t): return (60 + 2 * t) > 100

# Scénarios avancés (avec correction)
def scenario_3(t, solution):
    index = min(int(t * len(solution) / 30), len(solution) - 1)
    return solution[index, 0] < 40

def scenario_5(t, solution):
    index = min(int(t * len(solution) / 30), len(solution) - 1)
    return solution[index, 5] < 2


# Simulation principale
def simulate_system(t, scenario_func, advanced=False, base_solution=None):
    def system(x, t):
        pump_enabled = scenario_func(t, base_solution) if advanced else scenario_func(t)
        A = A_C(x, t, pump=pump_enabled)
        P = P_C(t)
        px = p(x)
        u = omega(t,pump_enabled)**2
        b_adjusted = b if pump_enabled else np.zeros_like(b)
        return A @ x + P @ px + u * b_adjusted
    return odeint(system, [7, 7, 77, 77, 0, 0], t)

# Pré-calcul de la solution pour les scénarios avancés
base_solution = simulate_system(t, lambda t: True)

# Résultats pour chaque scénario
scenarios = [
    (scenario_1, False, "Alternance périodique"),
    (scenario_2, False, "Désactivation temporaire"),
    (scenario_3, True, "Activation si LVP < 40"),
    (scenario_4, False, "Activation si HR > 100"),
    (scenario_5, True, "Activation si X5 < 2")
]

for func, advanced, name in scenarios:
    pump_enabled = np.array([func(ti, base_solution) if advanced else func(ti) for ti in t])
    print(f"Simulation : {name}")
    result = simulate_system(t, func, advanced, base_solution if advanced else None)

    # Visualisation
    fig, axs = plt.subplots(2, 1, figsize=(12, 8))
    axs[0].plot(t, result[:, 0], label='LVP', color='red')
    axs[0].plot(t, result[:, 1], label='LAP', color='green')
    axs[0].plot(t, result[:, 3], label='AoP', color='blue')
    axs[0].plot(t, result[:, 5], label="X5 (Débit aortique)", color="purple")
    axs[0].legend()
    axs[0].set_title(f"Scénario : {name}")
    axs[0].grid()
    axs[1].plot(t, omega(t,pump_enabled), label="Vitesse de la pompe (RPM)", color="orange")
    axs[1].legend()
    axs[1].set_title("Vitesse de la pompe")
    axs[1].grid()

    plt.tight_layout()
    plt.show()