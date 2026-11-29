---
icon: lucide/table-properties
---

# Champs des particules

Cette page présente les opérateurs de champs d'`exaDEM` : l'opérateur unifié `set_fields` (sphères et polyèdres), les
opérateurs pour tous les types de particules, et les opérateurs propres aux polyèdres.

## `set_fields`

!!! warning "Attention"

    `set_fields` accepte de nombreuses combinaisons de paramètres, et toutes n'ont pas été testées. Si une combinaison
    donne un résultat inattendu, merci de le signaler.

| Paramètre | Type | Description |
| :--- | :--- | :--- |
| `polyhedra` | `bool` | *requis* : `true` pour des polyèdres, `false` pour des sphères |
| `type` | `vector<string>` | *requis* : noms des types de particules |
| `density` | `vector<double>` | densités, 1 par défaut |
| `radius` | `vector<double>` | rayons, 0.5 par défaut pour les sphères ; ne pas le donner pour les polyèdres |
| `velocity` | `vector<Vec3d>` | vitesses, `[0,0,0]` par défaut |
| `sigma_velocity` | `vector<double>` | écart-type d'une perturbation normale de la vitesse, aucune par défaut |
| `angular_velocity` | `vector<Vec3d>` | vitesses angulaires, `[0,0,0]` par défaut |
| `sigma_angular_velocity` | `vector<double>` | écart-type d'une perturbation normale de la vitesse angulaire, aucune par défaut |
| `quaternion` | `vector<Quaternion>` | orientations, `[w = 1, 0, 0, 0]` par défaut |
| `random_quaternion` | `vector<bool>` | orientations aléatoires, `false` par défaut |
| `group` | `vector<uint32_t>` | groupe de chaque type (même ordre que `type`), 0 par défaut |

Tous les vecteurs suivent l'ordre de `type`. Les valeurs aléatoires sont générées à partir de l'identifiant de la
particule : elles ne dépendent ni du nombre de processus MPI ni de l'ordre des types.

!!! note

    Pour les sphères, appelez d'abord l'opérateur `particle_type` pour créer la table des noms de types utilisée par
    `set_fields`.

!!! info "`group` (depuis exaDEM 1.2.3)"

    Le champ `group` choisit le jeu de paramètres de contact des opérateurs multi-matériaux
    (`multimat_contact_params`, `drivers_contact_params`, `inner_bond_params`). Avant la 1.2.3, c'était le `type` de la
    particule qui était utilisé. Avec les groupes, plusieurs types peuvent partager les mêmes paramètres de contact, ce
    qui découple la forme (`type`) de la loi de contact (`group`). Voir [Multi-matériaux](../ForceField/multimat.md).
    Les groupes peuvent être (ré)affectés ensuite avec [`set_group`](#set_group).

=== "Sphères"

    ```yaml linenums="1"
    - particle_type:
       type: [ Sphere1, Sphere2 ]
    - lattice:
       structure: BCC
       types: [ Sphere1, Sphere2 ]
       size: [ 1.0, 1.0, 1.0 ]
    - set_fields:
       polyhedra: false
       type:           [ Sphere1, Sphere2 ]
       group:          [       0,       1 ]
       radius:         [     0.5,    0.25 ]
       density:        [    0.02,    0.01 ]
       velocity:       [ [0,0,0], [0,0,0] ]
       sigma_velocity: [    0.01,    0.01 ]
    ```

=== "Polyèdres"

    ```yaml linenums="1"
    - read_shape_file:
       filename: alpha3.shp
    - read_shape_file:
       filename: octahedron.shp
    - lattice:
        structure: BCC
        types: [ alpha3, Octahedron ]
        size: [ 1.5, 1.5, 1.5 ]
        repeats: [ 30, 30, 30 ]
        enlarge_bounds: 0.0 m
    - set_fields:
       polyhedra: true
       type:              [  alpha3, Octahedron ]
       group:             [       0,          1 ]
       velocity:          [ [0,0,0],    [0,0,0] ]
       sigma_velocity:    [     0.1,        0.1 ]
       random_quaternion: [    true,       true ]
    ```

L'ancienne implémentation reste disponible sous le nom `set_fields_deprecated`.

## Opérateurs pour toutes les particules

Ces opérateurs modifient des champs, surtout à l'initialisation.

| Opérateur | Paramètres | Description |
| :--- | :--- | :--- |
| `set_densities_multiple_materials` | `densities` (`vector<double>`) | une densité par type ; la masse est déduite de la densité et du rayon |
| `set_density` | `density` (`double`) | la même densité pour toutes les particules |
| `set_homothety` | `homothety` (`double`) | la même homothétie (facteur d'échelle) pour toutes les particules |
| `set_type` | `type` (`uint32_t`) | le même type pour toutes les particules |
| `set_material_properties` | `type`, `rad`, `density`, `quat` | rayon, densité et orientation en un seul appel |
| `set_quaternion` | `quat`, `random` (défaut `false`) | la même orientation pour toutes les particules, ou une orientation aléatoire |
| `set_radius` | `rad` (`double`) | le même rayon pour toutes les particules |
| `set_radius_multiple_materials` | `radius` (`vector<double>`) | un rayon par type |
| `set_rand_vrot_arot` | `var_vrot`, `var_arot` (variances, défaut 0), `mean_vrot`, `mean_arot` (défaut `[0,0,0]`) | vitesse et accélération angulaires tirées selon une loi normale |
| `set_rand_velocity` | `var` (variance, défaut 0), `mean` (défaut `[0,0,0]`) | vitesse tirée selon une loi normale |
| `update_inertia` | | recalcule l'inertie à partir de la masse et du rayon ($0.4\,m\,r^2$) |
| `set_group` | `type`, `group` ; sortie `n_groups` | affecte le groupe de chaque particule selon son type (depuis la 1.2.3) |

!!! note

    Le slot `region` restreint `set_homothety`, `set_type`, `set_quaternion`, `set_rand_velocity`,
    `set_material_properties`, `set_radius` et `update_inertia` à une zone de l'espace.

```yaml linenums="1"
- set_radius:
   rad: 0.5
- set_quaternion
- set_rand_velocity:
   var: 0.1
   mean: [0.0, 0.0, 0.0]
- set_density:
   density: 0.02
- set_rand_vrot_arot
```

### `set_group`

`set_group` (depuis exaDEM 1.2.3) affecte le champ `group` de chaque particule selon son type, par exemple pour
redéfinir les groupes après `set_fields` sans redéfinir les autres champs.

| Paramètre | Type | Description |
| :--- | :--- | :--- |
| `type` | `vector<string>` | *requis* : noms des types de particules |
| `group` | `vector<uint32_t>` | *requis* : groupe de chaque type (même ordre que `type`) |
| `n_groups` | `uint32_t` (sortie) | nombre de groupes (plus grand indice + 1), lu par `multimat_contact_params`, `drivers_contact_params` et `check_group_completeness` |

```yaml linenums="1"
init_polyhedra:
  - set_group:
     type:  [ alpha3, Octahedron, Cube ]
     group: [      0,          1,    0 ]

init_spheres:
  - set_group:
     type:  [ Sphere1, Sphere2, Sphere3 ]
     group: [       0,       1,       0 ]
```

Voir [Ajouter son propre opérateur de champ](../../Developer/mutator_field.md) pour écrire un nouvel opérateur de champ.

## Opérateurs pour les polyèdres

Ces opérateurs utilisent les données des [formes](polyhedra.md#forme).

| Opérateur | Paramètres | Description |
| :--- | :--- | :--- |
| `density_from_shape` | `density` | masse à partir du volume de la forme et de la densité |
| `inertia_from_shape` | | inertie à partir de la constante I/m de la forme et de la masse |
| `radius_from_shape` | | rayon de coupure de chaque particule à partir de sa forme |

!!! note

    `radius_from_shape` accepte le slot `region`.
