---
icon: material/tune-variant
---

# Opérateurs de loi de contact

Les opérateurs de loi de contact sélectionnent une loi de contact et fixent ses paramètres. Leur nom est construit
selon la règle suivante :

```text
contact_[material_mode]_[particle_type]_[pure_contact_law]_[cohesion_law]
```

<div class="center-table" markdown>

| Champ | Valeurs | Description |
| :--- | :--- | :--- |
| `[material_mode]` | `singlemat`, `multimat` | un seul jeu de paramètres, ou des paramètres par groupe ([Multi-matériaux](multimat.md)) |
| `[particle_type]` | `sphere`, `polyhedron` | type de particule |
| `[pure_contact_law]` | `hooke`, `hertz` | loi de contact pur (`hertz` : sphères uniquement, voir ci-dessous) |
| `[cohesion_law]` | `cohesive`, `dmt`, `none` | loi de cohésion / d'adhésion |

</div>

!!! note "Noms courts"

    Des noms abrégés, strictement équivalents aux noms complets, sont disponibles :

    | Nom court | Nom complet |
    | :--- | :--- |
    | `contact_sphere` | `contact_singlemat_sphere_hooke` ou `contact_singlemat_sphere_hooke_none` |
    | `contact_multimat_sphere` | `contact_multimat_sphere_hooke_none` |
    | `contact_polyhedron` | `contact_singlemat_polyhedron_hooke` ou `contact_singlemat_polyhedron_hooke_none` |
    | `contact_multimat_polyhedron` | `contact_multimat_polyhedron_hooke_none` |

!!! note "Opérateurs de Hertz"

    La loi `hertz` repose sur les matériaux des particules, définis par groupe (voir
    [Paramètres de contact de Hertz](multimat.md#parametres-de-contact-de-hertz)). Elle n'est donc disponible qu'en mode
    multi-matériaux, avec les opérateurs `contact_sphere_hertz_[cohesion_law]` : `contact_sphere_hertz_none`,
    `contact_sphere_hertz_cohesive` et `contact_sphere_hertz_dmt`. Ces opérateurs n'ont pas de
    paramètre `config` / `config_driver` : leurs paramètres sont lus dans `multimat_contact_params_hertz` et
    `drivers_contact_params_hertz`.

!!! note

    Les lois de contact sont symétriques : une interaction entre deux particules n'est stockée qu'une fois dans les
    listes d'interactions, et la loi de contact calcule en une seule passe la force (et le moment) appliquée à chacune
    des deux particules.

## Paramètres

Un opérateur de contact `hooke` accepte les paramètres suivants :

| Paramètre | Description |
| :--- | :--- |
| `config` | paramètres de contact (`dncut`, `kn`, `kt`, `kr`, `fc`, `mu`, `damp_rate`, et `gamma` pour DMT), type `exaDEM::ContactParams`, sans défaut |
| `config_driver` | paramètres de contact entre particules et drivers, même type, optionnel |
| `save_interactions` | stocke les interactions dans le classifier, `false` par défaut |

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

    La loi `cohesive` ajoute une force de cohésion entre `rcut` et `rcut + dncut`, dont l'intensité est fixée par
    `fc`.

!!! note

    - Les opérateurs `contact_[*]_sphere_[*]_[*]` traitent les interactions construites par `nbh_sphere` (incluez
      `config_spheres.msp`).
    - Les opérateurs `contact_[*]_polyhedron_[*]_[*]` traitent les interactions construites par `nbh_polyhedron`
      (incluez `config_polyhedra.msp`). Voir les [types d'interactions](../Particles/polyhedra.md#interactions).
