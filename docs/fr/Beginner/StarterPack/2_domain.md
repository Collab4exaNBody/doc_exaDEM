---
icon: lucide/box
---

# Domaine

L'opérateur `domain` définit la boîte de simulation et la grille de cellules utilisée pour la recherche de voisins et
la décomposition de domaine MPI :

```yaml linenums="1"
domain:
  cell_size: 4
  periodic: [false, true, false]
  grid_dims: [5, 5, 5]
  bounds: [ [0, 0, 0], [20, 20, 20] ]
  expandable: true
```

??? note "Description des paramètres"

    | Paramètre | Description |
    | :--- | :--- |
    | `bounds` | coins inférieur et supérieur de la boîte de simulation |
    | `cell_size` | taille d'une cellule ; elle doit dépasser le plus grand diamètre de particule plus `rcut_inc` |
    | `grid_dims` | nombre de cellules par direction |
    | `periodic` | périodicité par direction |
    | `expandable` | la boîte peut s'agrandir dans les directions non périodiques quand des particules en sortent |

!!! warning "Attention"

    `cell_size`, `grid_dims` et `bounds` doivent être cohérents : `bounds` couvre `grid_dims` cellules de taille
    `cell_size` (ici 5 × 4 = 20 dans chaque direction).

Certains lecteurs (`read_xyz`, `read_dump_particle_interaction`, `restart`, ...) prennent la boîte dans leur fichier
d'entrée : le bloc `domain` ne donne alors que la taille des cellules et la périodicité, par exemple :

```yaml linenums="1"
domain:
  cell_size: 4 m
  periodic: [false, true, false]
```
