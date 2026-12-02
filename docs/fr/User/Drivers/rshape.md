---
icon: lucide/triangle
---

# RShape / maillage

Le driver RShape est un maillage de faces construit à partir d'un fichier `.stl` (stéréolithographie) ou `.shp`
(forme). Il permet de mettre rapidement en place des géométries complexes, issues par exemple de la CAO. Ses faces sont
traitées comme celles d'un sphéro-polyèdre : une fine couche, d'épaisseur égale au rayon de Minkowski, entoure chacune
d'elles.

<figure markdown="span">
  ![RShape](../../../en/images/ExaDEM/stl_mixte_end.png){ width="400" }
</figure>

## `register_stl_mesh` / `register_rshape`

| Paramètre | Description |
| :--- | :--- |
| `id` | indice du driver |
| `filename` | fichier d'entrée (`.stl` ou `.shp`) |
| `minkowski` | rayon de Minkowski |
| `binary` | fichier STL binaire (`true`) ou ascii (`false`, défaut) ; ignoré pour les fichiers `.shp` |
| `scale` | facteur d'échelle appliqué à la forme, 1 par défaut |
| `deform` | facteurs de déformation non uniforme selon x, y et z, `[x, y, z]`, strictement positifs, `[1, 1, 1]` par défaut |
| `state` | centre, vitesse, vitesse angulaire et orientation, défaut `{center: [0,0,0], vel: [0,0,0], vrot: [0,0,0], quat: [1,0,0,0]}` ; `mass`, `surface`, `inertia` et `moment` pour certains mouvements |
| `params` | paramètres de mouvement, défaut `{ motion_type: STATIONARY }` |

### `STATIONARY`

```yaml linenums="1"
- register_stl_mesh:
   id: 0
   binary: false
   filename: mesh.stl
   minkowski: 0.001 m
   params: {motion_type: STATIONARY}
```

<figure markdown="span">
  ![STL fixe](../../../en/images/stl_stationary.gif){ width="500" }
</figure>

### `LINEAR_MOTION`

```yaml linenums="1"
- register_rshape:
   id: 0
   state: {center: [0.4, 0, 0]}
   params: { motion_type: LINEAR_MOTION, motion_vector: [-1, 0, 0], const_vel: 0.5 }
   filename: mesh.shp
   minkowski: 0.001 m
```

<figure markdown="span">
  ![STL en mouvement linéaire](../../../en/images/stl_linear_motion.gif){ width="500" }
</figure>

### `TABULATED`

```yaml linenums="1"
- register_stl_mesh:
   id: 0
   state: {}
   params:
      motion_type: TABULATED
      time: [0, 1, 1.5, 2]
      positions: [[0.4, 0, 0], [-1, 0, 0], [0.4, 0, 0], [0.4, 0, 0]]
   filename: mesh.stl
   minkowski: 0.001 m
```

<figure markdown="span">
  ![STL tabulé](../../../en/images/mesh_stl_tabulated.gif){ width="500" }
</figure>

### `LINEAR_FORCE_MOTION`

```yaml linenums="1"
- register_stl_mesh:
   id: 1
   filename: piston_haut.stl
   scale: 0.5002
   minkowski: 0.001
   state: { center: [0.0, 0.0, 9.], vel: [0, 0, -0.025], quat: [1, 0, 0, 0], mass: 1 }
   params: { motion_type: LINEAR_FORCE_MOTION, motion_vector: [0, 0, -1], const_force: 100 }
```

<figure markdown="span">
  ![STL piloté en force](../../../en/images/stl_force_motion.gif){ width="500" }
</figure>

!!! note

    La masse du driver (`mass`) doit être renseignée.

### `LINEAR_COMPRESSIVE_MOTION`

```yaml linenums="1"
- register_stl_mesh:
   id: 1
   filename: piston_haut.stl
   scale: 0.5002
   minkowski: 0.001
   state: { center: [0.0, 0.0, 9.], vel: [0, 0, -0.025], quat: [1, 0, 0, 0], mass: 1, surface: 1.6146970415e+02 }
   params: { motion_type: LINEAR_COMPRESSIVE_MOTION, motion_vector: [0, 0, -1], sigma: 0.5, damprate: 0.5 }
```

<figure markdown="span">
  ![STL en compression](../../../en/images/stl_compression.gif){ width="500" }
</figure>

!!! note

    La masse (`mass`) et l'aire (`surface`) du driver doivent être renseignées. Si `surface` est absent, `exaDEM`
    suggère la somme des aires des faces du RShape.

### `SHAKER`

```yaml linenums="1"
- register_rshape:
   id: 0
   minkowski: 0.1
   filename: shaker.stl
   binary: true
   state: {center: [0, 0, 0] }
   params: { motion_type: SHAKER, amplitude: 5, omega: 2, shaker_dir: [0, 1, 0], motion_start_threshold: 10 }
```

Exemple : `example/spheres/shaker/shaker_stl.msp`.

<figure markdown="span">
  ![STL vibrant](../../../en/images/shaker_stl_low.gif){ width="500" }
</figure>

### `EXPRESSION`

Exemple (le paquet RSA est requis) : `example/spheres/stl-mesh/tore_expression_motion.msp`.

<figure markdown="span">
  ![Tore](../../../en/images/tore_expr.png){ width="700" }
</figure>

```yaml linenums="1"
- register_stl_mesh:
   id: 0
   filename: tore.stl
   minkowski: 0.01
   state: { }
   params:
      motion_type: EXPRESSION
      expr:
         vz: 2.5 * cos( 10 * t)
         vrotz:  0.5 * cos(20 * t)
   binary: true
```

<figure markdown="span">
  ![Tore piloté par expression](../../../en/images/tore_expr.gif){ width="700" }
</figure>

Une expression peut également imposer un moment :

```yaml linenums="1"
- register_stl_mesh:
   id: 0
   filename: pale2.stl
   minkowski: 0.01
   binary: true
   state:
      vrot: [0, 0, 0]
      center: [2.5, 2.5, 2]
      quat: [0, -0.707107, -0.707107, 0]
      mass: 49.0454
      inertia: [77.238167282, 388.401803042, 344.515979122]
   params:
      motion_type: EXPRESSION
      expr:
         momx: 0
         momy: 0
         momz: 5
```

Exemple : `example/polyhedra/imposed_driver_moment/driver_expr_mom.msp`, en lien avec la section suivante. Un autre
exemple, `example/spheres/cylinder_stl`, propose une variante amusante du
[tambour tournant des démonstrations](../../Tutorials/showcases.md#simulation-dun-tambour-tournant) :

<figure markdown="span">
  ![Cylindre piloté par expression](../../../en/images/cylinder_expr.gif){ width="500" }
</figure>

## Moment constant avec rétroaction de l'échantillon

Il est possible d'appliquer un moment constant tout en tenant compte de la rétroaction de l'échantillon sur le
driver. La définition du driver doit alors comporter :

- `center` : le centre de rotation du driver ;
- `inertia` : l'inertie en rotation du driver ;
- `mass` : la masse du driver.

Comme le pilotage en vitesse angulaire, ce mécanisme ne relève pas d'un `motion_type`.

!!! note

    Le moment appliqué est limité à la direction indiquée dans le slot `moment` : seule sa composante selon cette
    direction est prise en compte.

```yaml linenums="1"
setup_drivers:
  - register_stl_mesh:
     id: 0
     filename: pale2.stl
     minkowski: 0.01
     binary: true
     state: { vrot: [0, 0, 0], center: [2.5, 2.5, 2], quat: [0, -0.707107, -0.707107, 0], mass: 49.0454, inertia: [77.238167282, 388.401803042, 344.515979122], moment: [0, 0, 1] } # vrot en rad/s
     params: { motion_type: STATIONARY }
```

<figure markdown="span">
  ![Moment appliqué](../../../en/images/applied_mom.gif){ width="500" }
</figure>

Exemples :

- à droite : `example/polyhedra/imposed_driver_moment/driver_counter_mom.msp` ;
- à gauche : `example/polyhedra/imposed_driver_moment/driver_applied_mom.msp`.
