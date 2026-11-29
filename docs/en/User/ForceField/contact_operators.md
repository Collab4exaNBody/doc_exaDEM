---
icon: material/tune-variant
---

# Contact Law Operators

Contact law operators select a contact law and set its parameters. Their names follow the rule:

```text
contact_[material_mode]_[particle_type]_[pure_contact_law]_[cohesion_law]
```

<div class="center-table" markdown>

| Field | Values | Description |
| :--- | :--- | :--- |
| `[material_mode]` | `singlemat`, `multimat` | one parameter set, or parameters per group ([Multi-material](multimat.md)) |
| `[particle_type]` | `sphere`, `polyhedron` | particle type |
| `[pure_contact_law]` | `hooke`, `hertz` | pure contact law (`hertz`: spheres only, see below) |
| `[cohesion_law]` | `cohesive`, `dmt`, `none` | cohesion / adhesion law |

</div>

!!! note "Short names"

    Simplified names are strict equivalents of the full names:

    | Short name | Full name |
    | :--- | :--- |
    | `contact_sphere` | `contact_singlemat_sphere_hooke` or `contact_singlemat_sphere_hooke_none` |
    | `contact_multimat_sphere` | `contact_multimat_sphere_hooke_none` |
    | `contact_polyhedron` | `contact_singlemat_polyhedron_hooke` or `contact_singlemat_polyhedron_hooke_none` |
    | `contact_multimat_polyhedron` | `contact_multimat_polyhedron_hooke_none` |

!!! note "Hertz operators"

    The `hertz` law is defined from the materials of the particles, given per group (see
    [Hertz contact parameters](multimat.md#hertz-contact-parameters)). It is therefore only available in multi-material
    mode, with the operators `contact_sphere_hertz_[cohesion_law]`: `contact_sphere_hertz_none`,
    `contact_sphere_hertz_cohesive` and `contact_sphere_hertz_dmt`. They have no `config` / `config_driver`
    parameter: the parameters are read from `multimat_contact_params_hertz` and `drivers_contact_params_hertz`.

!!! note

    Contact laws are symmetric: an interaction between two particles is stored once in the interaction lists, and the
    contact law computes the force (and moment) of both particles at once.

## Parameters

A `hooke` contact operator has the following parameters:

| Parameter | Description |
| :--- | :--- |
| `config` | contact parameters (`dncut`, `kn`, `kt`, `kr`, `fc`, `mu`, `damp_rate`, and `gamma` for DMT), type `exaDEM::ContactParams`, no default |
| `config_driver` | contact parameters between particles and drivers, same type, optional |
| `save_interactions` | stores the interactions in the classifier, default `false` |

```yaml linenums="1"
- contact_sphere:
   config: { kn: 100000, kt: 100000, kr: 0.1, mu: 0.9, damp_rate: 0.9 }

- contact_polyhedron:
   config: { kn: 10000, kt: 10000, kr: 0.1, mu: 0.1, damp_rate: 0.9 }
   config_driver: { kn: 10000, kt: 10000, kr: 0.1, mu: 0.3, damp_rate: 0.9 }

- contact_singlemat_sphere_hooke_cohesive:
   config: { dncut: 0.1 m, kn: 100000, kt: 100000, kr: 0.1, fc: 0.05, mu: 0.9, damp_rate: 0.9 }

- contact_singlemat_polyhedron_hooke_cohesive:
   config: { dncut: 0.1 m, kn: 10000, kt: 10000, kr: 0.1, fc: 0.05, mu: 0.1, damp_rate: 0.9 }
   config_driver: { dncut: 0.1 m, kn: 10000, kt: 10000, kr: 0.1, fc: 0.05, mu: 0.3, damp_rate: 0.9 }

- contact_singlemat_sphere_hooke_dmt:
   config: { kn: 1000, kt: 1000, kr: 0.1, mu: 0.2, damp_rate: 0.9, gamma: 10. }
   config_driver: { kn: 1000, kt: 800, kr: 0.1, mu: 0.5, damp_rate: 0.9, gamma: 10. }

- contact_sphere_hertz_none
```

!!! note

    The `cohesive` law adds a cohesion force between `rcut` and `rcut + dncut`, scaled by the cohesion force `fc`.

!!! note

    - The `contact_[*]_sphere_[*]_[*]` operators process the interactions built by `nbh_sphere` (include
      `config_spheres.msp`).
    - The `contact_[*]_polyhedron_[*]_[*]` operators process the interactions built by `nbh_polyhedron` (include
      `config_polyhedra.msp`). See the [interaction types](../Particles/polyhedra.md#interactions).
