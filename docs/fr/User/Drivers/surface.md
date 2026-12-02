---
icon: lucide/square
---

# Paroi / surface

Le driver surface représente une paroi plane infinie, définie par sa normale, sa position le long de cette normale
(`offset`) et sa vitesse. Ce driver ne peut pas tourner.

<figure markdown="span">
  ![Surface rigide](../../../en/images/rigid_surface_end.png){ width="400" }
</figure>

## `register_surface`

| Paramètre | Description |
| :--- | :--- |
| `id` | indice du driver |
| `state` | état de la surface : `normal`, `offset` (position selon la normale), `vel`, et `surface` (aire, pour les mouvements de compression) |
| `params` | paramètres de mouvement, défaut `{ motion_type: STATIONARY }` |

### `STATIONARY`

```yaml linenums="1"
- register_surface:
   id: 0
   state: {normal: [0, 0, 1], offset: -0.5}
   params: { motion_type: STATIONARY }
```

### `LINEAR_MOTION`

```yaml linenums="1"
- register_surface:
   id: 4
   state: { normal: [1, 0, 0], offset: 11 }
   params: { motion_type: LINEAR_MOTION, motion_vector: [-1, 0, 0], const_vel: 2.5 }
```

Exemple : `example/spheres/rigid-surface/rigid_surface_linear_motion.msp`.

!!! note

    Le vecteur de mouvement doit être égal à la normale ou à son opposé.

<figure markdown="span">
  ![Mouvement linéaire](../../../en/images/rigid_surface_linear_motion.gif){ width="400" }
</figure>

### `LINEAR_COMPRESSIVE_MOTION`

```yaml linenums="1"
- register_surface:
   id: 4
   state: { normal: [1, 0, 0], offset: 11, surface: 144 }
   params: { motion_type: LINEAR_COMPRESSIVE_MOTION, motion_vector: [1, 0, 0], sigma: 0.5, damprate: 0.999 }
```

<div class="gallery" markdown>

<figure markdown="span">
  ![Paroi en compression](../../../en/images/compression_wall.gif)
  <figcaption>`example/spheres/rigid-surface/compression_wall.msp`</figcaption>
</figure>

<figure markdown="span">
  ![Compression de polyèdres](../../../en/images/rigid_surface_linear_motion_polyhedra.gif)
  <figcaption>`example/polyhedra/rigid_surface/rigid_surface_compression_motion.msp`</figcaption>
</figure>

</div>

!!! note

    - L'aire de la paroi (`surface`) doit être renseignée dans `state`.
    - Le vecteur de mouvement est égal à la normale.
    - Lorsque $\sigma > 0$ et qu'aucune force ne s'exerce sur la surface, la paroi se déplace dans le sens opposé à sa
      normale.

### `SHAKER`

```yaml linenums="1"
- register_surface:
   id: 2
   state: {normal: [0, 0, 1], offset: -1}
   params:
      motion_type: SHAKER
      amplitude: 0.5
      omega: 1e1
      motion_start_threshold: 3.0
      motion_end_threshold: 8.0
```

<figure markdown="span">
  ![Surface vibrante](../../../en/images/shaker_surface.gif){ width="400" }
</figure>

### `PENDULUM_MOTION`

```yaml linenums="1"
- register_surface:
   id: 3
   state: { normal: [1, 0, 0], offset: -1 } # ignoré
   params: { motion_type: PENDULUM_MOTION, amplitude: 3, omega: 4, pendulum_anchor_point: [-1, 5, -1], pendulum_initial_position: [-1, 5, 11], pendulum_swing_dir: [1, 0, 0] }
```

<figure markdown="span">
  ![Surface pendulaire](../../../en/images/pendulum_surface.gif){ width="400" }
</figure>

Exemple : `example/spheres/rigid-surface/rigid_surface_pendulum_motion.msp`.
