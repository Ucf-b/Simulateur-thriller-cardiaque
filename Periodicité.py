"""
Ce fichier simule un système dynamique, détecte des cycles limites, et estime leur période via analyse spectrale. Il retourne les états du cycle limite et sa période ou signale l'absence de périodicité.
"""
from Simul_Python import *
import numpy as np
from scipy.integrate import odeint
from scipy.spatial.distance import euclidean
from scipy.fft import fft, fftfreq

# ################################# À MODIFIER POUR LA SIMULATION #################################### #
initial_state = [7, 7, 77, 77, 0,0]  # États initiaux [7,7,77,77,0,0]
t = np.linspace(0, 100, 10000)           # Intervalle de temps pour la simulation
pump = False                             # Indique si la pompe est activée ou non
tolerance = 1                   # Tolérance pour détecter la périodicité
# #################################################################################################### #

#Pour les valeurs par défaut, le système est bien périodique pour ces tolérances
tolerance_min_sans_pompe = 0.3046875
tolerance_min_avec_pompe = 0.609375

def find_limit_cycle(system, initial_state, t, pump, tolerance):
    """
    Simule un système dynamique et détecte un cycle limite.

    Retourne :
    - Les états du cycle limite (array) et sa période (float),
    - (None, None) si aucun cycle limite n'est détecté.
    """
    states = odeint(system, initial_state, t, args=(pump,))
    period_found = False

    period_guess = len(t) // 2
    for i in range(period_guess, len(t) - 1):
        if euclidean(states[i], states[i - period_guess]) < tolerance:
            cycle_states = states[i - period_guess:i]
            period_found = True
            break

    if period_found:
        signal = states[:, 0]  # Utilisation de la première variable d'état
        N = len(t)
        dt = t[1] - t[0]
        fft_result = fft(signal)
        freqs = fftfreq(N, dt)
        positive_freqs = freqs[:N // 2]
        positive_fft = np.abs(fft_result[:N // 2])

        dominant_freq_idx = np.argmax(positive_fft[1:]) + 1
        dominant_freq = positive_freqs[dominant_freq_idx]
        period = 1 / dominant_freq
        return cycle_states, period

    return None, None

# Simulation et détection du cycle limite
cycle_states, period = find_limit_cycle(systeme_cardiaque, initial_state, t, pump, tolerance)

# Affichage des résultats
if cycle_states is not None:
    print("Cycle limite trouvé.")
    print("Période estimée :", period)
else:
    print("Aucun cycle limite détecté.")
