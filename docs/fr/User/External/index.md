---
icon: material/puzzle-plus-outline
---

# Paquets externes

## RSA_MPI

`RSA_MPI` est une bibliothèque HPC qui génère des configurations aléatoires de boules sans recouvrement, au moyen
d'un algorithme RSA (Random Sequential Adsorption) non biaisé. La stratégie séquentielle repose sur les travaux
d'Ebeida et al. (2012), étendus au parallélisme MPI [[1]](../../References/index.md#josien2024). Voir
[Paquets optionnels](../../BuildInstall/optional_packages.md#rsa_mpi) pour l'installer.

### `rsa_rnd_rad`

| Paramètre | Description |
| :--- | :--- |
| `enlarge_bounds` | couche vide ajoutée autour du domaine, 0.0 par défaut |
| `periodicity` | surcharge la périodicité du domaine |
| `bounds` | surcharge les bornes du domaine et supprime les particules hors bornes |
| `type` | type de particule, 0 par défaut |
| `expandable` | surcharge l'extensibilité du domaine |
| `r_min` | plus petit rayon |
| `r_max` | plus grand rayon |
| `n_max` | nombre maximal de particules, `1e16` par défaut |
| `region` | région où l'échantillon est généré |

```yaml linenums="1"
- rsa_rnd_rad:
   bounds: [[ -4.97, -4.97, 1 ], [ 4.97, 4.97, 150 ]]
   r_min: 0.04
   r_max: 0.05
   n_max: 6000000
   region: MYSUPERZONE
   type: 0
```

### `rsa_vol_frac`

Remplit la grille de particules à l'aide de l'algorithme RSA, la génération étant contrôlée par des contraintes
géométriques, des fractions volumiques et des types de particules. Cet opérateur est réservé à l'initialisation d'une
simulation.

| Paramètre | Description |
| :--- | :--- |
| `particle_type_map` | correspondance entre les noms des types et leurs identifiants |
| `enlarge_bounds` | couche vide ajoutée autour du domaine, 0.0 par défaut |
| `bounds_mode` | définition des bornes : depuis le fichier ou surchargées |
| `periodicity` | surcharge la périodicité du domaine |
| `expandable` | surcharge l'extensibilité du domaine |
| `bounds` | surcharge les bornes du domaine et supprime les particules hors bornes |
| `params` | liste des paramètres des particules : `[rayon, fraction volumique, nom du type]`, ou `{vf, type}` avec `use_shape` |
| `region` | région CSG qui restreint le placement des particules (optionnel) |
| `use_shape` | utilise les données de la forme pour fixer le rayon ; ne pas l'utiliser avec des sphères |

=== "Sphères"

    ```yaml linenums="1"
    - particle_type:
       type: [ Sphere0, Sphere1, Sphere2 ]
    - rsa_vol_frac:
        periodic: [true, true, false]
        bounds: [ [ 10, 10, 10 ], [ 14, 14, 14] ]
        params: [[0.5, 0.1, Sphere2], [0.25, 0.1, Sphere1], [0.125, 0.1, Sphere0]]
    - set_fields:
       polyhedra: false
       type:              [ Sphere2, Sphere1, Sphere0 ]
       radius:            [     0.5,    0.25,   0.125 ]
       velocity:          [ [0,0,0], [0,0,0], [0,0,0] ]
       sigma_velocity:    [   0.001,   0.001,   0.001 ]
       density:           [    0.02,    0.02,    0.02 ]
    ```

    <figure markdown="span">
      ![Fraction volumique RSA](../../../en/images/rsa_vol_frac.gif){ width="500" }
    </figure>

=== "Polyèdres"

    ```yaml linenums="1"
    - read_shape_file:
       filename: shapes.shp
       rename: [PolyR, Octahedron]
    - rsa_vol_frac:
       bounds: [ [0, 0, 0], [40, 10, 40] ]
       params: [ {vf: 0.055, type: PolyR},
                 {vf: 0.055, type: Octahedron} ]
       use_shape: true
    - set_fields:
       polyhedra: true
       type:              [   PolyR, Octahedron ]
       velocity:          [ [0,0,0],    [0,0,0] ]
       sigma_velocity:    [     0.1,        0.1 ]
       random_quaternion: [    true,       true ]
    ```

    <figure markdown="span">
      ![Remise à l'échelle](../../../en/images/rescale_shape.gif){ width="700" }
    </figure>

!!! note

    Les dimensions du domaine défini par `bounds` doivent être des multiples de la taille de cellule du bloc
    `domain`. Cet opérateur ne nécessite pas `init_rcb_grid`.

Voir les exemples de [remise à l'échelle des formes](../../Tutorials/polyhedra_examples.md#exemple-6-remise-a-lechelle-des-formes)
et de [génération RSA](../../Tutorials/spheres_examples.md#exemple-6-generation-de-particules-par-rsa).
