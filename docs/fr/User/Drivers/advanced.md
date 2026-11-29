---
icon: material/cog-outline
---

# Opérateurs avancés des drivers

Ces opérateurs font partie du graphe par défaut ; ils sont documentés pour les développeurs et les utilisateurs
avancés.

## `grid_rshape_driver`

Projette un RShape (sommets, arêtes et faces) sur les cellules de la grille pour accélérer la recherche des
interactions : chaque cellule reçoit la liste des sommets, arêtes et faces susceptibles d'être en contact avec ses
particules.

| Paramètre | Description |
| :--- | :--- |
| `force_reset` | force la reconstruction de la grille |

!!! note

    1. Le RShape n'est projeté que sur les cellules du sous-domaine du processus MPI. Si le sous-domaine change, la
       mise à jour doit être forcée.
    2. Si le RShape est fixe (vitesse et vitesse angulaire nulles), la grille n'est pas mise à jour, ce qui accélère les
       calculs pour les RShapes avec beaucoup d'éléments.

```yaml
- grid_rshape_driver:
   force_reset: true
```

## `driver_vertices`

Met à jour la position des sommets des drivers qui en ont (actuellement les drivers RShape), et remplit leur champ
`vertices`.

| Paramètre | Description |
| :--- | :--- |
| `force_host` | calcule sur l'hôte |

!!! note

    Pour des raisons de performance GPU, on peut choisir de ne pas mettre à jour les données GPU, puisqu'elles servent à
    construire les listes d'interactions sur le CPU.

```yaml
- driver_vertices:
   force_host: false
```

## `driver_displ_over`

Détecte si un driver s'est déplacé de plus de la moitié du rayon de Verlet depuis la dernière reconstruction des
listes d'interactions (il fonctionne avec `backup_drivers`, qui stocke les données des drivers à ce pas). Le résultat
déclenche une reconstruction des listes de voisins.

- boule : distance entre les deux centres ;
- RShape : déplacement de tous les sommets ;
- cylindre : désactivé ;
- paroi : différence entre les offsets.

Sur GPU, ces tests sont faits sur le CPU, sauf pour les RShapes qui demandent une réduction. Le seuil est fixé par la
simulation (déduit de `rcut_inc`).

```yaml
- driver_displ_over
```
