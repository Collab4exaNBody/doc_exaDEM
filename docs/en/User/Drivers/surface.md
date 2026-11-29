---
icon: lucide/square
---

# Wall / Surface

The surface driver is an infinite wall, defined by its normal vector, its offset and its velocity. No angular velocity
is defined for this driver.

<figure markdown="span">
  ![Rigid surface](../../images/rigid_surface_end.png){ width="400" }
</figure>

## `register_surface`

| Parameter | Description |
| :--- | :--- |
| `id` | driver index |
| `state` | surface state: `normal`, `offset` (position along the normal), `vel`, and `surface` (area, for compressive motions) |
| `params` | motion parameters, default `{ motion_type: STATIONARY }` |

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

Example: `example/spheres/rigid-surface/rigid_surface_linear_motion.msp`.

!!! note

    The motion vector can only be equal to the normal or to its opposite.

<figure markdown="span">
  ![Linear motion](../../images/rigid_surface_linear_motion.gif){ width="400" }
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
  ![Compression wall](../../images/compression_wall.gif)
  <figcaption>`example/spheres/rigid-surface/compression_wall.msp`</figcaption>
</figure>

<figure markdown="span">
  ![Compression polyhedra](../../images/rigid_surface_linear_motion_polyhedra.gif)
  <figcaption>`example/polyhedra/rigid_surface/rigid_surface_compression_motion.msp`</figcaption>
</figure>

</div>

!!! note

    - The `surface` area of the wall must be given in `state`.
    - The motion vector is set to the normal.
    - When $\sigma > 0$ and the surface is free of external forces, the wall moves in the direction opposite to its
      normal.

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
  ![Shaker surface](../../images/shaker_surface.gif){ width="400" }
</figure>

### `PENDULUM_MOTION`

```yaml linenums="1"
- register_surface:
   id: 3
   state: { normal: [1, 0, 0], offset: -1 } # ignored
   params: { motion_type: PENDULUM_MOTION, amplitude: 3, omega: 4, pendulum_anchor_point: [-1, 5, -1], pendulum_initial_position: [-1, 5, 11], pendulum_swing_dir: [1, 0, 0] }
```

<figure markdown="span">
  ![Pendulum surface](../../images/pendulum_surface.gif){ width="400" }
</figure>

Example: `example/spheres/rigid-surface/rigid_surface_pendulum_motion.msp`.
