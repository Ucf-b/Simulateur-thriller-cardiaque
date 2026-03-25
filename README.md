# Un thriller caridaque LVAD

## Description
Modélisation d'un coeur humain muni d'une pompe rotative d'assistance ventricule gauche et analyse des paramètres

## Table of Contents
- [Installation](#installation)
- [Usage](#usage)
- [Analyse](#analyse)
- [License](#license)
- [Contact](#contact)

## Installation
```python
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from scipy.spatial.distance import euclidean
from scipy.fft import fft, fftfreq
```
## Usage
#Visualise les simulations de bases des différentes variables,
Possibilité de modifier les conditions initiales et les paramètres

py Simu_de_base.py

## Simule le système avec des perturbations aléatoires, possibilité de modifier la proportion des perturbations

py Perturbations.py

## Retourne la sortie pour différents scénarios simulés

py Scenarios.py

## Retourne les courbes Pression Volume pour des modifications de tous les paramètres, permet d'étudier leurs impacts

py variation_params.py

## Compare entre un état initial et un état légerment perturbé, possibilité de modifier la proportion des perturbations
py Etude_equilibre.py

## Analyse
Pour l'analyse détaillée des résultats, consulter le rapport.
## License
[MIT](https://choosealicense.com/licenses/mit/)

## Contact
youssef.ibn-seddik@student-cs.fr
yassir.ouhammou@student-cs.fr
asmae.el-mahdaouy@student-cs.fr
