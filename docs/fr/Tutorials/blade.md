---
icon: material/fan
---

# Pale dans un silo

Ce tutoriel simule une pale qui s'enfonce dans un silo rempli de polyèdres.

<figure markdown="span">
  ![Pale](../../en/images/blade.gif){ width="700" }
</figure>

Comme dans le [tutoriel des hexapodes](hexapod_drum.md), la simulation comporte trois étapes, chacune avec son propre
fichier d'entrée :

1. génération des particules (`generator.msp`) ;
2. stabilisation du dépôt (`wait.msp`) ;
3. ajout de la pale et mise en mouvement (`run.msp`).

Les fichiers se trouvent dans `example/tutorial/blade`, et les fichiers STL dans le dépôt
[exaDEM-Data](https://github.com/Collab4exaNBody/exaDEM-Data.git) : les jeux de données vont chercher les fichiers
STL/SHP dans un dossier `exaDEM-Data` copié dans le répertoire de calcul.

## Étape 1 : génération

### Drivers

Les particules sont générées dans un cylindre d'axe $Oz$, fermé par un fond. Ce cylindre et ce fond sont deux
drivers, déclarés dans `setup_drivers` :

```yaml linenums="1"
setup_drivers:
  - register_stl_mesh:
     id: 0
     filename: exaDEM-Data/stl_files/mod_base.shp
     state: {center: [0, 0, -20]}
     params: { motion_type: STATIONARY }
     minkowski: 0.01
  - register_cylinder:
     id: 1
     state: {radius: 25, center: [0, 0, 0], axis: [1, 1, 0]}
     params: { motion_type: STATIONARY }
```

Le fond `mod_base` correspond à la grande forme ci-dessous :

<figure markdown="span">
  ![Fond](../../en/images/mod_base.png){ width="500" }
</figure>

### Particules

Le polyèdre utilisé dans cette simulation est défini dans `shape.shp` :

<figure markdown="span">
  ![Polyèdre](../../en/images/blade_polyhedron.png){ width="300" }
</figure>

Cette forme est lue dans `input_data`, puis les particules sont créées avec l'opérateur `lattice` :

```yaml linenums="1"
input_data:
  - read_shape_file:
     filename: shape.shp
  - init_rcb_grid
  - lattice:
      structure: SC
      types: [ PolyBig5 ]
      size: [ 4.0 m, 4.0 m, 4.0 m ]
      region: CYL1 and BOX
  - init_fields
```

### Domaine

Le domaine peut s'agrandir si nécessaire (`expandable: true`), dans les directions non périodiques. `cell_size`,
`grid_dims` et `bounds` doivent être cohérents entre eux.

```yaml linenums="1"
domain:
  cell_size: 5.0 m
  periodic: [false, false, false]
  grid_dims: [10, 10, 8]
  bounds: [[-25 m, -25 m, 0 m], [25 m, 25 m, 40 m]]
  expandable: true
```

### Zone de génération

Les particules sont générées dans une zone qui épouse la forme du cylindre, définie comme l'intersection de deux
régions :

```yaml linenums="1"
particle_regions:
  - CYL1:
      quadric:
        shape: cylz
        transform:
          - scale: [ 23 m, 23 m, 5 m ]
          - translate: [ 0 m, 0 m, 50 m ]
  - BOX:
      bounds: [ [ -25, -25, 35 m ], [ 25 m, 25 m, 40 m ] ]
```

### Générateur

De nouveaux polyèdres sont générés tous les 25 000 pas. Il faut pour cela définir la fréquence de génération dans
`global` :

```yaml linenums="1"
global:
  simulation_generator_frequency: 25000
```

ainsi que les opérateurs qui créent et initialisent les particules, dans `add_generated_particles` :

```yaml linenums="1"
init_fields:
  - radius_from_shape
  - set_rand_velocity:
     var: 0.0001
     mean: [0.0, 0.0, -0.5]
     region: CYL1 and BOX
  - set_rand_vrot_arot:
     region: CYL1 and BOX
  - set_quaternion:
     random: true
     region: CYL1 and BOX
  - set_homothety:
     region: CYL1 and BOX
  - set_density:
     density: 0.0026
     region: CYL1 and BOX
  - update_inertia:
     region: CYL1 and BOX

add_generated_particles:
  - lattice:
      structure: SC
      types: [ PolyBig5 ]
      size: [ 4.0 m, 4.0 m, 4.0 m ]
      region: CYL1 and BOX
  - init_fields
```

### Champ de forces

Les paramètres de la loi de contact et la gravité sont définis dans `compute_force` :

```yaml linenums="1"
compute_force:
  - gravity_force:
     gravity: [0, 0, -0.00981]
  - contact_polyhedron:
     config: { kn: 1.257, kt: 1.077, kr: 0.0, mu: 0.0, damp_rate: 0.999 }
     config_driver: { kn: 12.57, kt: 10.77, kr: 0.0, mu: 0.0, damp_rate: 0.999 }
```

!!! note

    Pendant le dépôt, le frottement est nul. Il prend sa valeur définitive lorsque la pale se met en mouvement, à
    l'étape 3.

### Paramètres globaux

Restent à fixer le pas de temps, le nombre de pas, le rayon de Verlet (`rcut_inc`) et la fréquence des points de
reprise et des sorties ParaView :

```yaml linenums="1"
global:
  simulation_dump_frequency: 100000
  simulation_end_iteration: 1400000
  simulation_log_frequency: 1000
  simulation_paraview_frequency: 5000
  simulation_load_balance_frequency: -1
  dt: 0.0005 s
  rcut_inc: 0.5 m
  simulation_generator_frequency: 25000
```

!!! tip "Performances"

    Un rayon de Verlet plus grand espace les mises à jour des listes d'interactions, mais allonge ces listes. Il faut
    trouver le bon compromis entre les deux.

### Lancement

```bash
./exaDEM generator.msp --omp_num_threads 12
```

Après 1 400 000 pas, on obtient la configuration ci-dessous. Le dépôt n'étant pas encore stabilisé, l'étape 2 le
laisse se terminer.

<figure markdown="span">
  ![Étape 1](../../en/images/blade-step1.png){ width="400" }
</figure>

## Étape 2 : dépôt

La simulation reprend là où elle s'était arrêtée, sans générateur cette fois. Tous les éléments sauvegardés (drivers,
formes, particules) se trouvent dans `ExaDEMOutputDir/CheckpointFiles/` : les drivers sont inclus à partir du fichier
`.msp` prévu à cet effet, tandis que les formes et les particules (avec leurs interactions actives) sont lues dans
`input_data` :

```yaml linenums="1"
includes:
  - config_polyhedra.msp
  - ExaDEMOutputDir/CheckpointFiles/driver_0001400000.msp

input_data:
  - read_shape_file:
     filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
  - read_dump_particle_interaction:
     filename: ExaDEMOutputDir/CheckpointFiles/exadem_0001400000.dump
  - radius_from_shape
```

!!! warning "Attention"

    N'oubliez pas d'appeler `radius_from_shape`, faute de quoi les interactions ne sont pas définies.

!!! tip "Astuce"

    L'opérateur [`restart`](../User/IO/checkpoint_restart.md#restart) permet désormais de faire la même chose en une
    seule ligne.

Après 100 000 pas (pas 1 500 000) :

<figure markdown="span">
  ![Étape 2](../../en/images/blade-step2.png){ width="400" }
</figure>

## Étape 3 : mouvement de la pale

Une fois le dépôt stabilisé, la pale est mise en mouvement. La simulation repart du point de reprise de l'étape 2,
comme précédemment (drivers, formes et particules), et l'on ajoute le maillage STL « palefine » comme driver de type
`LINEAR_MOTION` : la pale descend selon $-z$ tout en tournant autour de l'axe du cylindre. Le frottement est également
activé : maintenu à `0` pendant le dépôt pour que le lit se stabilise sans résistance, il prend maintenant sa valeur
finale (`mu: 0.1` entre particules, `mu: 0.3` entre particules et drivers), de sorte que la pale entraîne et compacte
les grains en tournant.

```yaml linenums="1"
includes:
  - config_polyhedra.msp
  - ExaDEMOutputDir/CheckpointFiles/driver_0001500000.msp

setup_drivers:
  - register_stl_mesh:
     id: 0
     filename: mod_base.shp
     state: {center: [0, 0, -20]}
     minkowski: 0.01
  - register_stl_mesh:
     id: 2
     filename: exaDEM-Data/stl_files/palefine.stl
     minkowski: 0.05 m
     state: {vrot: [0, 0, -0.004], center: [0, 0, 1.5]}
     params: { motion_type: LINEAR_MOTION, motion_vector: [0, 0, -1], const_vel: 0.0174 }
  - register_cylinder:
     id: 1
     state: {radius: 25, center: [0, 0, 0], axis: [1, 1, 0]}
     params: { motion_type: STATIONARY }

input_data:
  - read_shape_file:
     filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
  - read_dump_particle_interaction:
     filename: ExaDEMOutputDir/CheckpointFiles/exadem_0001500000.dump
  - radius_from_shape

compute_force:
  - gravity_force:
     gravity: [0, 0, -0.00981]
  - contact_polyhedron:
     config: { kn: 1.257, kt: 1.077, kr: 0.0, mu: 0.1, damp_rate: 0.999 }
     config_driver: { kn: 1.257, kt: 1.077, kr: 0.0, mu: 0.3, damp_rate: 0.999 }
```

!!! note

    `driver_0001500000.msp` (inclus ci-dessus) déclare déjà le fond et le cylindre de l'étape de dépôt ; seule la pale
    « palefine » est nouvelle. Ce point de reprise des drivers étant chargé par `includes`, et non par l'opérateur
    `restart`, il relève de l'ancien mécanisme de reprise des drivers ; voir
    [Entrées / sorties des drivers](../User/Drivers/io.md).

<figure markdown="span">
  ![Étape 3](../../en/images/blade-step3.png){ width="400" }
</figure>
