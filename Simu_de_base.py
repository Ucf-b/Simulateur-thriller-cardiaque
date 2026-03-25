"""" Ce fichier réalise les simualtions de base du modèle cardiovasculaire dynamique. """
from Simul_Python import *

################################## A modifier pour la simulation #############################################

num_cycles = 10 # Nombre de cycles à simuler
X0 = [7, 7, 77, 77, 0, 0] #Conditions initiales [7,7,77,77,0,0]
pump = False # Etat de la pompe

##############################################################################################################


V0 = 10 #Volume ventriculaire initial


simulation_time = num_cycles * Tc  # Durée totale de la simulation
t = np.linspace(0, simulation_time, 1000)  # Intervalle de temps

# Simulation avec odeint
solution = odeint(systeme_cardiaque, X0, t, args=(pump,))



# Créer une figure pour tous les graphiques
plt.figure(figsize=(14, 10))

# Subplot 1 : Vitesse (omega)
plt.subplot(2, 2, 1)
speed = [omega(t,pump) for t in t]
plt.plot(t, speed, label='Speed', color='blue')
plt.xlabel('Temps (s)')
plt.ylabel('Vitesse')
plt.title('Profil de vitesse de la pompe')
plt.grid()
plt.legend()

# Subplot 2 : X1, X2 et X4
plt.subplot(2, 2, 2)
plt.plot(t, solution[:, 0], label='LVP', color='red')
plt.plot(t, solution[:, 1], label='LAP', color='green')
plt.plot(t, solution[:, 3], label='AoP', color='blue')
plt.xlabel('Temps (s)')
plt.ylabel('États')
plt.title('Simulation : LVP, LAP et AoP')
plt.grid()
plt.legend()

# Subplot 3 : X4 seul
LVP = solution[:, 0]  # LVP (Left Ventricular Pressure)
LVV = C(t)*LVP + V0

plt.subplot(2, 2, 3)
plt.plot(t, LVV, label='LVV', color='purple')
plt.xlabel('Temps (s)')
plt.ylabel('Volume Ventricule Gauche')
plt.title('Simulation LVV')
plt.grid()
plt.legend()

# Subplot 4 : X5 seul
plt.subplot(2, 2, 4)
plt.plot(t, solution[:, 4], label='Débit total', color='orange')
plt.xlabel('Temps (s)')
plt.ylabel('Débit total')
plt.title('Débit total')
plt.grid()
plt.legend()

# Ajuster les espaces entre les graphiques
plt.subplots_adjust(hspace=0.4, wspace=0.3)  # Plus d'espace entre les lignes et colonnes """
plt.show()
"""
# Afficher la figure
plt.show()
plt.plot(LVV,LVP)
plt.title("Boucle PV")
plt.xlabel("Volume Ventriculaire (mL)")
plt.ylabel("Pression ventriculaire (mmHg)")
plt.grid()
plt.show() """