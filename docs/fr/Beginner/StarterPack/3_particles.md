---
icon: lucide/circle-dot
---

# Particules

Les particules sont créées et initialisées dans le batch `input_data`. Le jeu de données du tambour tournant :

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

- `init_rcb_grid` construit la décomposition de domaine MPI : il doit précéder tout opérateur de création de
  particules.
- `particle_type` déclare les noms de types utilisés par les opérateurs suivants (sphères uniquement : avec des
  polyèdres, les types sont les formes lues par `read_shape_file`).
- `lattice` remplit une région de particules (structures `SC`, `BCC`, `FCC`, ...).
- `set_fields` fixe les champs de chaque type : rayon, densité (la masse en est déduite), vitesse avec une
  perturbation aléatoire optionnelle, orientation, et le `group` qui choisit les paramètres de contact.

Voir [Champs des particules](../../User/Particles/fields.md) pour tous les opérateurs de champs, et
[Particules](../../User/Particles/index.md) pour les polyèdres.

!!! tip "Autres façons de créer des particules"

    Les particules peuvent aussi être lues dans un fichier ([XYZ](../../User/IO/xyz.md),
    [Rockable](../../User/IO/rockable.md), [point de reprise](../../User/IO/checkpoint_restart.md)) ou générées avec
    l'algorithme RSA ([Paquets externes](../../User/External/index.md)).
