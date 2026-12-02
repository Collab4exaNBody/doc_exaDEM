---
icon: lucide/circle-dot
---

# Particules

Les particules sont créées et initialisées dans le batch `input_data`. Pour le tambour tournant :

```yaml linenums="1"
particle_regions:
  - CYL1:
      quadric:
        shape: cyly
        transform:
          - scale: [ 9.5, 1, 9.5 ]
          - translate: [ 10, 0, 10 ]

input_data:
  - init_rcb_grid                 # décomposition de domaine MPI, requise avant de créer des particules
  - particle_type:                # noms des types de particules
     type: [ Sphere1 ]
  - lattice:                      # particules sur un réseau cubique simple, dans la région CYL1
      structure: SC
      types: [ Sphere1 ]
      size: [ 1.0, 1.0, 1.0 ]
      region: CYL1
  - set_fields:                   # rayon, densité, vitesse... par type
     polyhedra: false
     type:           [ Sphere1 ]
     group:          [       0 ]
     radius:         [     0.5 ]
     density:        [    0.02 ]
     velocity:       [ [0,0,0] ]
     sigma_velocity: [     0.1 ]
```

- `init_rcb_grid` construit la décomposition de domaine MPI ; il doit être appelé avant tout opérateur de création
  de particules.
- `particle_type` déclare les noms des types utilisés par les opérateurs suivants (sphères uniquement ; pour des
  polyèdres, les types sont les formes lues par `read_shape_file`).
- `lattice` remplit une région de particules disposées sur un réseau (`SC`, `BCC`, `FCC`, ...).
- `set_fields` initialise les champs de chaque type : rayon, densité (dont est déduite la masse), vitesse avec une
  éventuelle perturbation aléatoire, orientation, ainsi que le `group`, qui détermine les paramètres de contact.

L'ensemble des opérateurs de champs est décrit dans [Champs des particules](../../User/Particles/fields.md), et le cas
des polyèdres dans [Particules](../../User/Particles/index.md).

!!! tip "Autres façons de créer des particules"

    Les particules peuvent aussi être lues depuis un fichier ([XYZ](../../User/IO/xyz.md),
    [Rockable](../../User/IO/rockable.md), [point de reprise](../../User/IO/checkpoint_restart.md)) ou générées avec
    l'algorithme RSA ([Paquets externes](../../User/External/index.md)).
