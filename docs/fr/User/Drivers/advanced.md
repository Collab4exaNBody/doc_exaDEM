---
icon: material/cog-outline
---

# Opérateurs avancés des drivers

Ces opérateurs font partie du graphe par défaut ; leur description s'adresse aux développeurs et aux utilisateurs
avancés.

## `grid_rshape_driver`

Projette un RShape (sommets, arêtes et faces) sur les cellules de la grille afin d'accélérer la recherche des
interactions : chaque cellule reçoit la liste des sommets, arêtes et faces susceptibles de toucher ses particules.

| Paramètre | Description |
| :--- | :--- |
| `force_reset` | force la reconstruction de la grille |

!!! note

    1. Le RShape n'est projeté que sur les cellules du sous-domaine propre au processus MPI. Si ce sous-domaine
       change, la mise à jour doit être forcée.
    2. Si le RShape est immobile (vitesse et vitesse angulaire nulles), la grille n'est pas recalculée, ce qui fait
       gagner beaucoup de temps pour les RShapes comportant de nombreux éléments.

```yaml
- grid_rshape_driver:
   force_reset: true
```

## `driver_vertices`

Met à jour la position des sommets des drivers qui en possèdent (pour l'instant, les drivers RShape) et remplit leur
champ `vertices`.

| Paramètre | Description |
| :--- | :--- |
| `force_host` | calcule sur l'hôte |

!!! note

    Pour des raisons de performance sur GPU, on peut choisir de ne pas mettre à jour les données côté GPU, puisqu'elles
    servent à construire les listes d'interactions sur le CPU.

```yaml
- driver_vertices:
   force_host: false
```

## `driver_displ_over`

Détecte si un driver s'est déplacé de plus de la moitié du rayon de Verlet depuis la dernière reconstruction des
listes d'interactions (il s'appuie sur `backup_drivers`, qui mémorise l'état des drivers à ce moment-là). Si c'est le
cas, les listes de voisins sont reconstruites.

- boule : distance entre les deux centres ;
- RShape : déplacement de tous les sommets ;
- cylindre : désactivé ;
- paroi : différence entre les offsets.

En version GPU, ces tests sont effectués sur le CPU, sauf pour les RShapes, qui nécessitent une réduction. Le seuil
est fixé par la simulation (il se déduit de `rcut_inc`).

```yaml
- driver_displ_over
```
