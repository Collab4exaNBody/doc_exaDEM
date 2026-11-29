---
icon: lucide/circle
---

# Boule / sphère

Le driver boule est un objet sphérique, défini par son centre, son rayon, sa vitesse et sa vitesse angulaire. Il peut
servir de condition aux limites (particules à l'intérieur) ou d'obstacle (particules à l'extérieur).

<figure markdown="span">
  ![Boule](../../../en/images/ExaDEM/polyhedra_ball_end.png){ width="400" }
</figure>

## `register_ball`

| Paramètre | Description |
| :--- | :--- |
| `id` | indice du driver |
| `state` | état de la boule : `radius` et `center` (requis), `vel` (défaut `[0,0,0]`), `vrot` (défaut `[0,0,0]`), `rv`, `ra` |
| `params` | paramètres de mouvement, défaut `{ motion_type: STATIONARY }` |

!!! note

    - `ra` est l'« accélération du rayon » et `rv` la « vitesse du rayon », utilisées par la compression radiale : le
      rayon de la boule diminue ou augmente jusqu'à atteindre la pression demandée entre la boule et les particules à
      l'intérieur. Cela nécessite le type de mouvement `COMPRESSIVE_FORCE`.
    - Avec `LINEAR_MOTION`, la vitesse `vel` est calculée à partir de `motion_vector` et `const_vel`.
    - Avec `COMPRESSIVE_FORCE`, la vitesse `vel` est mise à 0.

### `STATIONARY`

```yaml linenums="1"
- register_ball:
   id: 2
   state: {center: [2, 2, -20], radius: 7}
   params: { motion_type: STATIONARY }
```

Exemple : `example/spheres/ball/driver-ball-stationary.msp`.

### `LINEAR_MOTION`

```yaml linenums="1"
- register_ball:
   id: 1
   state: {center: [30, 2, -10], radius: 8}
   params: { motion_type: LINEAR_MOTION, motion_vector: [-1, 0, 0], const_vel: 0.5 }
```

<figure markdown="span">
  ![Boule en mouvement linéaire](../../../en/images/ball_linear_motion.gif){ width="400" }
</figure>

Exemple : `example/spheres/ball/driver-ball-linear.msp`.

### `COMPRESSIVE_FORCE`

```yaml linenums="1"
- register_ball:
   id: 0
   state: {center: [0, 0, 0], radius: 11}
   params: {motion_type: COMPRESSIVE_FORCE, sigma: 1.0, damprate: 0.999}
```

<figure markdown="span">
  ![Contrainte radiale](../../../en/images/radial_stress.gif){ width="400" }
</figure>

Exemple : `example/spheres/ball/driver-ball-radial-stress.msp`.

### `TABULATED`

```yaml linenums="1"
- register_ball:
   id: 0
   state: {center: [0, 0, 0], radius: 7}
   params:
      motion_type: TABULATED
      time: [0, 25, 50, 75]
      positions: [[-20, 0, -20], [20, 0, -20], [20, 0, -15], [-20, 0, -15]]
```

<figure markdown="span">
  ![Boule tabulée](../../../en/images/ball_tab.gif){ width="400" }
</figure>

Exemple : `example/spheres/ball/driver-ball-tabulated.msp`.
