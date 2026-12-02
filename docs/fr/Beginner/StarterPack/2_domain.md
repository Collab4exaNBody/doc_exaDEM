---
icon: lucide/box
---

# Domaine

L'opérateur `domain` définit la boîte de simulation ainsi que la grille de cellules qui sert à la recherche de voisins
et à la décomposition de domaine MPI :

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

    `cell_size`, `grid_dims` et `bounds` doivent être cohérents : la boîte `bounds` doit contenir exactement
    `grid_dims` cellules de taille `cell_size` (ici 5 × 4 = 20 dans chaque direction).

Certains lecteurs (`read_xyz`, `read_dump_particle_interaction`, `restart`, ...) lisent la boîte dans leur fichier
d'entrée ; le bloc `domain` se limite alors à la taille des cellules et à la périodicité, par exemple :

```yaml linenums="1"
domain:
  cell_size: 4 m
  periodic: [false, true, false]
```
