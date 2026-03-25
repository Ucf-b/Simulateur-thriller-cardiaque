""" Ce fichier simule le modèle avec perturbations aléatoires """
from Simul_Python import *

################################## A modifier pour la simulation #######################################
initial_state = [7, 7, 77, 77, 0,0]  # États initiaux
num_cycles = 100 # Nommbre de cycles à simuler
pump = True # État de la pompe

num_perturbations = 10 # Nombre de perturbations à appliquer
percentage = 50 # Proportion des perturbation par rapport à l'état initial
#######################################################################################################




simulation_time = num_cycles * Tc  # Durée totale de la simulation

# Intervalle de temps
t = np.linspace(0, simulation_time, 1000)  # 1000 points pour la simulation
Etats_avec_pompe, perturbation_avec_pompe = simul_avec_perturbation(initial_state, t, pump, num_perturbations, percentage)
pompe_sans_perturbation = simul_sans_perturbation(initial_state,t,pump)


plt.figure(figsize=(14, 12))

# Sous-plot 1 : États avec pompe
plt.subplot(3, 1, 1)
plt.plot(t, Etats_avec_pompe[:, 0], label="LVP")
plt.plot(t, Etats_avec_pompe[:, 1], label="LAP")
plt.plot(t, Etats_avec_pompe[:, 3], label="AoP")
plt.title(f"États avec perturbations ({ "avec pompe" if pump else "sans pompe"})", fontsize=14)
plt.ylabel("États", fontsize=12)
plt.grid()
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))  # Légende à droite

# Sous-plot 2 : Perturbations
plt.subplot(3, 1, 2)
perturbation_times = [p[0] for p in perturbation_avec_pompe]
perturbation_values = np.array([p[1] for p in perturbation_avec_pompe])
for i in range(perturbation_values.shape[1]):
    plt.scatter(perturbation_times, perturbation_values[:, i], label=f'Pert X{i+1}')
    plt.title("Perturbations appliquées", fontsize=14)
    plt.ylabel("Valeurs des perturbations", fontsize=12)
    plt.grid()
    plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))  # Légende à droite
# Sous-plot 3 : État Simul sans perturbation
plt.subplot(3, 1, 3)
plt.plot(t, pompe_sans_perturbation[:, 0], label="LVP")
plt.plot(t, pompe_sans_perturbation[:, 1], label="LAP")
plt.plot(t, pompe_sans_perturbation[:, 3], label="AoP")
plt.title(f"États sans perturbations ({ "avec pompe" if pump else "sans pompe"})", fontsize=14)
plt.ylabel("États", fontsize=12)
plt.grid()
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))  # Légende à droite
# Ajustement des espacements pour éviter chevauchements
plt.subplots_adjust(hspace=0.6)  # Augmenter l'espace vertical entre les sous-graphiques

plt.show()