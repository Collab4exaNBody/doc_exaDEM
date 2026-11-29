---
icon: material/lan
---

# Parallélisation

`exaDEM` combine trois niveaux de parallélisme, hérités d'exaNBody et d'onika :

- **MPI** : le domaine est découpé en sous-domaines (décomposition RCB) avec des couches fantômes ; les particules et
  leurs interactions persistantes migrent entre processus, et la charge est rééquilibrée tous les
  `simulation_load_balance_frequency` pas ;
- **OpenMP** : les cellules et les interactions sont traitées par des threads ;
- **GPU** : les mêmes opérateurs s'exécutent comme noyaux CUDA ; les interactions sont triées par type dans le
  [classifier](classifier.md) pour que chaque lancement de noyau ne traite qu'un type.

## Modèle de coût

Le poids de chaque cellule utilisé par l'équilibrage de charge RCB vaut :

$$
W_i = 1 + 3\,P_i + \sum_{j \in \{0, \dots, N_i\}} F(I_i[j].type)
$$

avec $W_i$ le poids de la cellule $i$, $P_i$ son nombre de particules, $I_i$ ses interactions, $N_i$ son nombre
d'interactions, et $F$ le coût de chaque type d'interaction :

<div class="center-table" markdown>

| Valeur | Type | F |
| :---: | :--- | :---: |
| 0 | Sommet - Sommet | 1 |
| 1 | Sommet - Arête | 3 |
| 2 | Sommet - Face | 5 |
| 3 | Arête - Arête | 4 |
| 4 | Sommet - Cylindre | 1 |
| 5 | Sommet - Surface | 1 |
| 6 | Sommet - Boule | 1 |
| 7 | Sommet - Sommet (driver RShape) | 1 |
| 8 | Sommet - Arête (driver RShape) | 3 |
| 9 | Sommet - Face (driver RShape) | 5 |
| 10 | Arête - Arête (driver RShape) | 4 |
| 11 | Sommet (driver RShape) - Arête | 3 |
| 12 | Sommet (driver RShape) - Face | 5 |

</div>

Le modèle de coût est l'opérateur `dem_cost_model`, branché dans `cost_model` par `config_spheres.msp` et
`config_polyhedra.msp`.

Des mesures de performance sont données dans [Performances](../Performance/index.md).
