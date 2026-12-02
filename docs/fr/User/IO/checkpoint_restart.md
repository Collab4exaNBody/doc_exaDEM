---
icon: material/content-save-outline
---

# Reprise

## Écrire des points de reprise

`write_dump_particle_interaction` écrit un fichier `.dump` (MPI-IO) qui contient toutes les données des particules,
ainsi que les interactions, nécessaires à la reprise de la simulation.

| Paramètre | Description |
| :--- | :--- |
| `compression_level` | niveau de compression zlib |
| `filename` | fichier de sortie |

Par défaut, le batch `dump_data_particles` écrit un point de reprise tous les `simulation_dump_frequency` pas (bloc
`global`) dans `<dir_name>/CheckpointFiles/exadem_%010d.dump`, accompagné des drivers (`dump_drivers`) et, pour les
polyèdres, des formes (`RestartShapeFile.shp`).

## Lire des points de reprise

`read_dump_particle_interaction` lit un fichier `.dump` produit par `write_dump_particle_interaction`, interactions
comprises (frottement et moment des contacts actifs).

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier à lire |
| `bounds` | surcharge les bornes du domaine et supprime les particules hors bornes (`[[infx, infy, infz], [supx, supy, supz]]`) |
| `expandable` | surcharge l'extensibilité du domaine stockée dans le fichier |
| `periodicity` | surcharge la périodicité stockée dans le fichier (par exemple `[false, true, false]`) |
| `timestep` | surcharge le numéro de pas |
| `scale_cell_size` | change la taille des cellules ; à cause du stockage du frottement par cellule, seulement par un entier (1, 2, 4, 8, ...) ou par $1/2^n$ (0.5, 0.25, ...) |
| `shrink_to_fit` | avec `bounds`, réduit la grille à la taille minimale contenant les bornes |
| `enable_extra_data` | lit les interactions |

```yaml linenums="1"
- read_dump_particle_interaction:
    filename: last.dump
```

Pour des polyèdres, lisez d'abord les formes (`read_shape_file`), puis appelez `radius_from_shape` après la lecture du
dump ; sans cela, les interactions ne sont pas définies :

```yaml linenums="1"
input_data:
  - read_shape_file:
     filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
  - read_dump_particle_interaction:
     filename: ExaDEMOutputDir/CheckpointFiles/exadem_0001400000.dump
  - radius_from_shape
```

## `restart`

`restart` retrouve et lit, en un seul opérateur, tout ce qui est nécessaire à la reprise d'une simulation : le dernier
point de reprise `exadem_*.dump` (ou celui demandé) dans `<dir_name>/CheckpointFiles/`, le fichier de formes
correspondant (`RestartShapeFile.shp` par défaut) si la simulation comporte des polyèdres, et le fichier des drivers
correspondant (`drivers_<iteration>.msp`, écrit par `dump_drivers`) si elle comporte des drivers. Il évite d'enchaîner
à la main `read_dump_particle_interaction`, un lecteur de formes et la restauration des drivers.

| Paramètre | Description |
| :--- | :--- |
| `dir_name` | répertoire de sortie principal, en général fixé par `io_config` (optionnel) |
| `restart_iteration` | point de reprise à utiliser ; par défaut le dernier `exadem_*.dump` (optionnel) |
| `shape_filename` | remplace `<dir_name>/CheckpointFiles/RestartShapeFile.shp` (optionnel) |
| `drivers_filename` | remplace `<dir_name>/CheckpointFiles/drivers_<iteration>.msp` (optionnel) |

Les simulations de sphères n'ont pas de fichier de formes, et toutes les simulations ne comportent pas de drivers :
un fichier absent (non précisé et introuvable à son emplacement par défaut) est donc simplement ignoré, sans erreur.

```yaml linenums="1"
input_data:
  - restart

# ou
input_data:
  - restart:
     restart_iteration: 12345
     shape_filename: OtherCheckpointDir/shapes.shp
```

!!! note

    Le bloc `domain:` doit toujours être défini dans le fichier `.msp` (taille de la grille, périodicité, ...) : seul
    l'état des particules, des formes et des drivers provient du point de reprise.

## Script de jeu de données de reprise

`scripts/tools/restart_template.py` transforme un fichier `.msp` de lancement existant en jeu de données de reprise,
ce qui évite de modifier `input_data:` et `setup_drivers:` à la main. Il écrit un nouveau fichier `<nom>_restart.msp`
à côté du fichier d'origine :

```bash
python3 scripts/tools/restart_template.py path/to/my_simulation.msp
# -> écrit path/to/my_simulation_restart.msp
```

!!! warning "Comment il réécrit `input_data:`"

    Le bloc `input_data:` du fichier généré n'est **pas** une copie de l'original. Toutes ses entrées sont remplacées
    par un unique `- restart`, **à l'exception** de celles dont le nom se termine par `_params`
    (`multimat_contact_params:`, `drivers_contact_params:`, `inner_bond_params:`, ...), conservées dans leur ordre
    d'origine juste après `- restart` :

    ```yaml linenums="1"
    # avant, input_data: de my_simulation.msp
    input_data:
      - init_rcb_grid
      - particle_type: { type: [ Sphere1, Sphere2 ] }
      - lattice: { structure: BCC, types: [ Sphere1, Sphere2 ], size: [ 1.0, 1.0, 1.0 ] }
      - set_fields: { polyhedra: false, type: [ Sphere1, Sphere2 ], radius: [ 0.5, 0.25 ] }
      - multimat_contact_params: { group1: [0], group2: [0], kn: [5000], kt: [4000], kr: [0.0], mu: [0.1], damprate: [0.999] }

    # après, input_data: de my_simulation_restart.msp
    input_data:
      - restart
      - multimat_contact_params: { group1: [0], group2: [0], kn: [5000], kt: [4000], kr: [0.0], mu: [0.1], damprate: [0.999] }
    ```

    Si le `input_data:` d'origine fait appel à un autre opérateur pour (re)construire l'état de la simulation — par
    exemple un opérateur de champ personnalisé dont le nom ne se termine pas par `_params` —, celui-ci est **supprimé
    sans avertissement** et doit être rajouté à la main.

    Le bloc `setup_drivers:` est entièrement supprimé (`restart` restaure les drivers à partir du fichier écrit par
    `dump_drivers`), et `apply_particle_sticking` est forcé à `false` dans `global:` : les liaisons restaurées indiquent
    déjà quelles particules sont collées, et les recalculer à partir des positions actuelles serait erroné. Tous les
    autres blocs (`domain:`, `compute_force:`, `includes:`, ...) sont repris à l'identique, et les commentaires sont
    supprimés.

## Format des drivers

L'état des drivers (position, vitesse, paramètres de mouvement, ...) est sauvegardé à part des particules, dans un
fichier `.msp` dédié. L'écriture et la relecture sont automatiques : `simulation_dump_frequency` déclenche
`dump_drivers`, et `restart` relit le fichier au moyen de `read_drivers`. Il est donc rarement nécessaire d'appeler ces
opérateurs directement.

!!! note

    La chaîne de traitement par défaut écrit aussi un fichier à l'ancien format, `driver_%010d.msp` (opérateur
    `write_op_drivers`), destiné à une reprise manuelle sans l'opérateur `restart` ; voir
    [Entrées / sorties des drivers](../Drivers/io.md).

### `dump_drivers`

Écrit les drivers dans `<dir_name>/CheckpointFiles/drivers_%010d.msp`, sous la forme d'une liste `drivers:` (une
entrée par driver : type, identifiant, état, paramètres, ainsi que filename/minkowski pour les drivers RShape) que
`read_drivers` sait relire. Il fait partie du batch par défaut `dump_data_particles`, aux côtés de
`write_dump_particle_interaction` et de `write_op_drivers`.

| Paramètre | Description |
| :--- | :--- |
| `dir_name` | répertoire de sortie principal |
| `timestep` | numéro de pas (utilisé dans le nom du fichier) |

Format de sortie, par exemple pour une surface fixe :

```yaml linenums="1"
drivers:
  - type: SURFACE
    id: 2
    state: {offset: -10, center: [0, 0, -10], normal: [0, 0, 1], vel: [0, 0, 0], vrot: [0, 0, 0], surface: 0}
    params: {motion_type: STATIONARY, motion_vector: [0, 0, 0], motion_start_threshold: 0, motion_end_threshold: 1e+300}
```

### `read_drivers`

Lit un fichier de drivers écrit par `dump_drivers` et déclare chacun des drivers qu'il contient, sans passer par
`setup_drivers:` / `register_*:` ni par `includes:`. `restart` l'appelle automatiquement : ne l'utilisez directement
que pour restaurer des drivers sans passer par `restart`.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier de drivers écrit par `dump_drivers` |

```yaml
- read_drivers:
   filename: ExaDEMOutputDir/CheckpointFiles/drivers_0001400000.msp
```
