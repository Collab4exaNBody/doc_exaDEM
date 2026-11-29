---
icon: material/rotate-3d-variant
---

# Hexapodes dans un tambour tournant

Ce tutoriel génère des hexapodes dans un tambour tournant puis lance la simulation. Les fichiers d'entrée sont dans
`example/tutorial/hexa-rotating-drum`. La simulation a trois étapes :

1. génération des hexapodes dans le cylindre (`generator.msp`) ;
2. dépôt de tous les hexapodes dans le cylindre (`wait.msp`) ;
3. rotation du cylindre (`run.msp`).

!!! warning "Attention"

    Le tutoriel ne fonctionne pas avec les fichiers d'exemple de la version `1.0.2` d'exaDEM. Utilisez une version plus
    récente, ou changez la région `AREA` de `generator.msp` en `bounds: [ [ 0, 0, 18 ], [ 20, 7.5, 20 ] ]`.

Les ingrédients de l'étape de génération sont :

- la forme du polyèdre ;
- le cylindre ;
- la loi de contact entre les polyèdres ;
- une zone de l'espace où les particules sont générées ;
- une fréquence de génération ;
- l'initialisation des polyèdres générés.

## Étape 1 : génération

### Forme

La forme est un hexapode :

```text
<
name alpha3
radius 0.237770037899799
preCompDone y
nv 6
0.475540075799599 0 0
-0.475540075799599 0 0
0 0.475540075799599 0
0 -0.475540075799599 0
0 0 0.475540075799599
0 0 -0.475540075799599
ne 3
0 1
2 3
4 5
nf 0
obb.extent 0.713310113699398 0.713310113699398 0.713310113699398
obb.e1 1 0 0
obb.e2 0 1 0
obb.e3 0 0 1
obb.center 0 0 0
volume 0.523598775598299
I/m 0.13266 0.13266 0.13266
>
```

Un polydata ParaView est fourni pour cette forme (`alpha3.vtk`) : exaDEM n'affiche pas correctement les hexapodes, qui
n'ont pas de face (sinon, un fichier `your_shape.vtk` est écrit à l'initialisation).

<figure markdown="span">
  ![alpha3](../../en/images/ExaDEM/tuto_alpha3.png){ width="400" }
</figure>

### Cylindre

Le tambour est un cylindre infini centré en (10, 3.75, 10) de rayon 16. Les contacts avec lui sont détectés pendant la
construction des listes de voisins (`nbh_polyhedron`).

```yaml linenums="1"
setup_drivers:
  - register_cylinder:
     id: 0
     state: {center: [10, 3.75, 10], axis: [1, 0, 1], radius: 16}
     params: { motion_type: STATIONARY }
```

!!! note

    `setup_drivers` fait partie du graphe d'exécution par défaut d'exaDEM, à `nop` (aucune opération) par défaut.

### Loi de contact

La loi de contact calcule les forces entre polyèdres et entre le cylindre et les polyèdres. La gravité s'applique
partout.

```yaml linenums="1"
compute_force:
  - gravity_force
  - contact_polyhedron:
     config: { kn: 10000, kt: 10000, kr: 0.0, mu: 0.1, damp_rate: 0.999 }
     config_driver: { kn: 10000, kt: 10000, kr: 0.0, mu: 0.1, damp_rate: 0.999 }
```

### Zone de génération et domaine

Les particules sont générées dans la boîte comprise entre (0, 0, 18) et (20, 7.5, 20) :

```yaml linenums="1"
particle_regions:
  - AREA:
     bounds: [ [ 0, 0, 18 ], [ 20, 7.5, 20 ] ]
```

et le domaine contient la région `AREA` :

```yaml linenums="1"
domain:
  cell_size: 1.5 m
  periodic: [false, true, false]
  grid_dims: [14, 5, 14]
  bounds: [[0 m, 0 m, 0 m], [21 m, 7.5 m, 21 m]]
  expandable: true
```

### Initialisation

Un générateur sur réseau crée les premières particules :

```yaml linenums="1"
add_particles:
  - lattice:
     structure: SC
     types: [ 0 ]
     size: [ 1.5, 1.5, 1.5 ]
     region: AREA
```

Les hexapodes de cette région sont ensuite initialisés. La densité par défaut vaut 1 ; le volume utilisé pour calculer
la masse est stocké dans la forme.

```yaml linenums="1"
init_new_particles:
  - set_fields:
     polyhedra: true
     type:           [    alpha3 ]
     group:          [         0 ]
     velocity:       [ [0,0,-10] ]
     sigma_velocity: [       0.1 ]
     density:        [         1 ]
     region: AREA
```

`input_data` enchaîne ces blocs. `init_rcb_grid` doit venir en premier : il construit la décomposition de domaine MPI
utilisée par tous les opérateurs de création de particules.

```yaml linenums="1"
input_data:
  - init_rcb_grid
  - read_shape_file:
     filename: alpha3.shp
  - add_particles
  - init_new_particles
```

### Générateur

`add_generated_particles` (`nop` par défaut) est appelé tous les `simulation_generator_frequency` pas, fixé dans le
bloc `global` (`simulation_generator_frequency: 40000`, `-1` par défaut) :

```yaml linenums="1"
add_generated_particles:
  - add_particles
  - init_new_particles
```

### Lancement

Environ 11 minutes sur 12 cœurs :

```bash
mpirun -n 2 ./exaDEM generator.msp --omp_num_threads 2
```

!!! note

    `alpha3.shp` doit se trouver dans le répertoire où la simulation est lancée.

<div class="gallery" markdown>

<figure markdown="span">
  ![Milieu de l'étape 1](../../en/images/ExaDEM/step1-mid.png)
  <figcaption>Milieu de la première étape</figcaption>
</figure>

<figure markdown="span">
  ![Fin de l'étape 1](../../en/images/ExaDEM/step1-end.png)
  <figcaption>Fin de la première étape</figcaption>
</figure>

</div>

## Étape 2 : dépôt

La deuxième étape attend la fin du dépôt, du pas 1 200 000 (12 s) au pas 1 400 000 (14 s). L'instantané du pas
1 200 000 est chargé et la génération désactivée. N'oubliez pas de définir le rayon de coupure des hexapodes avec
`radius_from_shape`, utilisé pour construire les listes de Verlet.

```yaml linenums="1"
input_data:
  - read_shape_file:
     filename: alpha3.shp
  - read_dump_particle_interaction:
     filename: ExaDEMOutputDir/CheckpointFiles/exadem_0001200000.dump
  - radius_from_shape

global:
  simulation_generator_frequency: -1
```

Environ 4 minutes sur 12 cœurs :

```bash
mpirun -n 2 ./exaDEM wait.msp --omp_num_threads 2
```

À la fin de la deuxième étape, le dépôt est stable (vitesse nulle) :

<figure markdown="span">
  ![Fin de l'étape 2](../../en/images/ExaDEM/step2-end.png){ width="700" }
</figure>

## Étape 3 : rotation

Le tambour tourne du pas 1 400 000 (14 s) au pas 5 000 000 (50 s). La vitesse angulaire se déduit du nombre de Froude
$Fr = \omega^2 R / g$, soit $\omega = \sqrt{Fr\,g/R}$. Pour un régime de cascade avec $Fr = 0.2$ :
$\omega = \sqrt{0.2 \times 9.81 / 16} \approx 0.35$ rad/s.

```yaml
      vrot: [0, 0.35, 0]
```

Le réseau de contacts (forces normales) entre les hexapodes est aussi écrit :

```yaml linenums="1"
global:
  enable_contact_network: true
```

```bash
mpirun -n 2 ./exaDEM run.msp --omp_num_threads 2
```

<div class="gallery" markdown>

<figure markdown="span">
  ![Réseau de contacts](../../en/images/ExaDEM/step3-net.png)
  <figcaption>Réseau de contacts à 50 s</figcaption>
</figure>

<figure markdown="span">
  ![Fin de l'étape 3](../../en/images/ExaDEM/step3-end.png)
  <figcaption>Fin de la troisième étape</figcaption>
</figure>

</div>
