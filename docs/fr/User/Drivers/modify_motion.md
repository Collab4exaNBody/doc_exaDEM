---
icon: material/swap-horizontal
---

# Changer le type de mouvement

Le type de mouvement d'un driver peut être modifié en cours de simulation. Il suffit d'ajouter un ou plusieurs
opérateurs `modify_motion` au batch `driver_motion_policy` (`nop` par défaut), chacun désignant un driver par son
`id`.

## `modify_motion`

| Paramètre | Description |
| :--- | :--- |
| `id` | indice du driver |
| `motion` | nouveaux paramètres de mouvement, par exemple `{ motion_type: STATIONARY }` |
| `time` | temps de simulation auquel le mouvement change |
| `display` | affiche le nouveau type de mouvement, `false` par défaut |

```yaml linenums="1"
driver_motion_policy:
  - modify_motion:
      id: 0
      time: 0.5
      motion: { motion_type: LINEAR_COMPRESSIVE_MOTION, motion_vector: [1, 0, 0], sigma: 5, damprate: 0.999 }
      display: true
  - modify_motion:
      id: 0
      time: 1.5
      motion: { motion_type: STATIONARY }
  - modify_motion:
      id: 0
      time: 2.5
      motion: { motion_type: LINEAR_COMPRESSIVE_MOTION, motion_vector: [1, 0, 0], sigma: 5, damprate: 0.999 }
  - modify_motion:
      id: 0
      time: 4.0
      motion: { motion_type: LINEAR_MOTION, motion_vector: [1, 0, 0], const_vel: 3 }
```

<figure markdown="span">
  ![Changement de mouvement](../../../en/images/modify_motion.gif){ width="500" }
</figure>

Exemple : `example/polyhedra/rigid_surface/rigid_surface_modify_motion.msp`.
