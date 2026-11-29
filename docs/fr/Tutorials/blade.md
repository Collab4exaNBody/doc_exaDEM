---
icon: material/fan
---

# Pale dans un silo

Ce tutoriel met en place une pale qui descend dans un silo rempli de polyèdres.

<figure markdown="span">
  ![Pale](../../en/images/blade.gif){ width="700" }
</figure>

Comme dans le [tutoriel des hexapodes](hexapod_drum.md), la simulation a trois étapes, avec un fichier d'entrée
chacune :

1. génération des particules (`generator.msp`) ;
2. stabilisation du dépôt (`wait.msp`) ;
3. ajout de la pale et mise en mouvement (`run.msp`).

Les fichiers sont dans `example/tutorial/blade`. Les fichiers STL sont dans le dépôt
[exaDEM-Data](https://github.com/Collab4exaNBody/exaDEM-Data.git) : les fichiers d'entrée lisent les fichiers STL/SHP
dans un dossier `exaDEM-Data` copié dans le répertoire de calcul.

## Étape 1 : génération

### Drivers

Les particules sont générées dans un cylindre d'axe $Oz$, fermé par un fond. Les deux sont des drivers, enregistrés
dans `setup_drivers` :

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

Le fond `mod_base` est la grande forme ci-dessous :

<figure markdown="span">
  ![Fond](../../en/images/mod_base.png){ width="500" }
</figure>

### Particules

Le polyèdre utilisé dans cette simulation est défini dans `shape.shp` :

<figure markdown="span">
  ![Polyèdre](../../en/images/blade_polyhedron.png){ width="300" }
</figure>

Il est lu dans `input_data`, et les particules sont créées avec l'opérateur `lattice` :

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

Le domaine peut s'agrandir si nécessaire (`expandable: true`, selon les directions non périodiques). `cell_size`,
`grid_dims` et `bounds` doivent être cohérents.

```yaml linenums="1"
domain:
  cell_size: 5.0 m
  periodic: [false, false, false]
  grid_dims: [10, 10, 8]
  bounds: [[-25 m, -25 m, 0 m], [25 m, 25 m, 40 m]]
  expandable: true
```

### Zone de génération

Les particules sont générées dans une zone qui épouse le cylindre, intersection de deux régions :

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

De nouveaux polyèdres sont générés tous les 25 000 pas. Il faut pour cela la fréquence, dans `global` :

```yaml linenums="1"
global:
  simulation_generator_frequency: 25000
```

et les opérateurs qui créent et initialisent les particules, dans `add_generated_particles` :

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

    Pendant le dépôt, le frottement est nul. Il est modifié quand la pale se met en mouvement, à l'étape 3.

### Paramètres globaux

Le pas de temps, le nombre de pas, le rayon de Verlet (`rcut_inc`) et les fréquences des points de reprise et des
sorties ParaView :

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

    Un rayon de Verlet plus grand espace les mises à jour des listes d'interactions, mais allonge les listes. Trouvez un
    bon compromis entre les deux.

### Lancement

```bash
./exaDEM generator.msp --omp_num_threads 12
```

Après 1 400 000 pas, on obtient la configuration ci-dessous. Le dépôt n'est pas encore terminé : l'étape 2 attend sa
stabilisation.

<figure markdown="span">
  ![Étape 1](../../en/images/blade-step1.png){ width="400" }
</figure>

## Étape 2 : dépôt

La simulation reprend là où elle s'est arrêtée, sans le générateur. Tous les éléments sauvegardés (drivers, formes,
particules) sont dans `ExaDEMOutputDir/CheckpointFiles/` : les drivers sont inclus depuis le fichier `.msp` écrit à cet
effet, et les formes et les particules (avec les interactions actives) sont lues dans `input_data` :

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

    Appelez `radius_from_shape`, sinon les interactions ne sont pas définies.

!!! tip "Astuce"

    L'opérateur [`restart`](../User/IO/checkpoint_restart.md#restart) fait désormais la même chose en une ligne.

Après 100 000 pas (pas 1 500 000) :

<figure markdown="span">
  ![Étape 2](../../en/images/blade-step2.png){ width="400" }
</figure>

## Étape 3 : mouvement de la pale

Une fois le dépôt stabilisé, la pale est mise en mouvement. La simulation reprend depuis le point de reprise de
l'étape 2 comme précédemment (drivers, formes et particules), et le driver maillage STL « palefine » est ajouté avec un
type `LINEAR_MOTION` : il descend selon $-z$ tout en tournant autour de l'axe du cylindre. Le frottement est aussi
activé : il était maintenu à `0` pendant le dépôt pour que le lit se stabilise sans résistance, et il prend maintenant
sa valeur finale (`mu: 0.1` particule-particule, `mu: 0.3` particule-driver) pour que la pale entraîne et compacte les
grains en tournant.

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

    `driver_0001500000.msp` (inclus ci-dessus) enregistre déjà le fond et le cylindre de l'étape de dépôt ; seule la
    pale « palefine » est nouvelle. Ce point de reprise des drivers étant chargé par `includes` et non par l'opérateur
    `restart`, il suit l'ancien mécanisme de reprise des drivers, voir
    [Entrées / sorties des drivers](../User/Drivers/io.md).

<figure markdown="span">
  ![Étape 3](../../en/images/blade-step3.png){ width="400" }
</figure>
