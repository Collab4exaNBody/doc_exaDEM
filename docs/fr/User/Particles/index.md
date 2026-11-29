---
icon: lucide/shapes
---

# Particules

`exaDEM` gère deux types de particules :

- les [**sphères**](spheres.md) : un rayon par particule, avec `config_spheres.msp` ;
- les [**sphéro-polyèdres (R-shapes)**](polyhedra.md) : des sommets, arêtes et faces dilatés par un rayon de
  Minkowski, lus dans des fichiers de formes, avec `config_polyhedra.msp`.

Les deux partagent les mêmes champs de particules (position, vitesse, masse, rayon, orientation, vitesse angulaire,
inertie, type, groupe, contrainte, ...) et la même structure d'interaction. Les champs sont initialisés par les
[opérateurs de champs](fields.md), et un groupe de particules peut être piloté comme un [cadre rigide](frame.md).
