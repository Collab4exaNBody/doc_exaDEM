---
icon: material/content-save-outline
---

# Reprise

## Écrire des points de reprise

`write_dump_particle_interaction` écrit un fichier `.dump` (MPI-IO) contenant toutes les données des particules et les
interactions nécessaires pour reprendre la simulation.

| Paramètre | Description |
| :--- | :--- |
| `compression_level` | niveau de compression zlib |
| `filename` | fichier de sortie |

Par défaut, un point de reprise est écrit tous les `simulation_dump_frequency` pas (bloc `global`) par le batch
`dump_data_particles`, dans `<dir_name>/CheckpointFiles/exadem_%010d.dump`, avec les drivers (`dump_drivers`) et, pour
les polyèdres, les formes (`RestartShapeFile.shp`).

## Lire des points de reprise

`read_dump_particle_interaction` lit un fichier `.dump` écrit par `write_dump_particle_interaction`, y compris les
interactions (frottement et moment des contacts actifs).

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

Avec des polyèdres, lisez d'abord les formes (`read_shape_file`), puis appelez `radius_from_shape` après le dump, sinon
les interactions ne sont pas définies :

```yaml linenums="1"
input_data:
  - read_shape_file:
     filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
  - read_dump_particle_interaction:
     filename: ExaDEMOutputDir/CheckpointFiles/exadem_0001400000.dump
  - radius_from_shape
```

## `restart`

`restart` trouve et lit en un seul opérateur tout ce qu'il faut pour reprendre une simulation : le dernier point de
reprise `exadem_*.dump` (ou un point donné) dans `<dir_name>/CheckpointFiles/`, le fichier de formes correspondant
(`RestartShapeFile.shp` par défaut) si la simulation utilise des polyèdres, et le fichier des drivers correspondant
(`drivers_<iteration>.msp`, écrit par `dump_drivers`) s'il y a des drivers. Il remplace l'enchaînement manuel de
`read_dump_particle_interaction`, d'un lecteur de formes et d'une restauration des drivers.

| Paramètre | Description |
| :--- | :--- |
| `dir_name` | répertoire de sortie principal, en général fixé par `io_config` (optionnel) |
| `restart_iteration` | point de reprise à utiliser ; par défaut le dernier `exadem_*.dump` (optionnel) |
| `shape_filename` | remplace `<dir_name>/CheckpointFiles/RestartShapeFile.shp` (optionnel) |
| `drivers_filename` | remplace `<dir_name>/CheckpointFiles/drivers_<iteration>.msp` (optionnel) |

Pour les sphères il n'y a pas de fichier de formes, et toutes les simulations n'ont pas de drivers : un fichier absent
(non donné et introuvable à son chemin par défaut) est simplement ignoré, sans erreur.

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

    `domain:` doit toujours être défini dans le fichier `.msp` (taille de grille, périodicité, ...) : seul l'état des
    particules, des formes et des drivers vient du point de reprise.

## Script de jeu de données de reprise

`scripts/tools/restart_template.py` adapte un fichier `.msp` de lancement existant pour une reprise, pour ne pas avoir
à modifier `input_data:` et `setup_drivers:` à la main. Il écrit un nouveau fichier `<nom>_restart.msp` à côté du
fichier d'entrée :

```bash
python3 scripts/tools/restart_template.py path/to/my_simulation.msp
# -> écrit path/to/my_simulation_restart.msp
```

!!! warning "Comment il réécrit `input_data:`"

    Le `input_data:` du fichier généré n'est **pas** une copie de l'original. Toutes les entrées sont supprimées et
    remplacées par un unique `- restart`, **sauf** les entrées dont le nom se termine par `_params`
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

    Si le `input_data:` d'origine utilise un autre opérateur pour (re)construire l'état de la simulation — par exemple
    un opérateur de champ personnalisé qui n'est pas une entrée `*_params` — il est **supprimé sans avertissement** et
    doit être rajouté à la main.

    `setup_drivers:` est supprimé entièrement (les drivers sont restaurés par `restart` depuis le fichier de
    `dump_drivers`), et `apply_particle_sticking` est forcé à `false` dans `global:` (les liaisons restaurées indiquent
    déjà quelles particules sont collées ; les recalculer à partir des positions évoluées serait faux). Tous les autres
    blocs (`domain:`, `compute_force:`, `includes:`, ...) sont conservés tels quels, et les lignes de commentaire sont
    supprimées.

## Format des drivers

L'état des drivers (position, vitesse, paramètres de mouvement, ...) est sauvegardé séparément des particules, dans son
propre fichier `.msp`. Il est écrit et relu automatiquement : `simulation_dump_frequency` déclenche `dump_drivers`, et
`restart` relit son fichier avec `read_drivers`. En général, on n'appelle pas ces opérateurs directement.

!!! note

    La chaîne par défaut écrit aussi un ancien format, `driver_%010d.msp` (opérateur `write_op_drivers`), pour une
    reprise manuelle sans l'opérateur `restart`, voir [Entrées / sorties des drivers](../Drivers/io.md).

### `dump_drivers`

Écrit les drivers dans `<dir_name>/CheckpointFiles/drivers_%010d.msp`, sous forme d'une liste `drivers:` (une entrée
par driver : type, id, état, paramètres, et filename/minkowski pour les drivers RShape) relue par `read_drivers`. Il
fait partie du batch par défaut `dump_data_particles`, avec `write_dump_particle_interaction` et `write_op_drivers`.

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

Lit un fichier de drivers écrit par `dump_drivers` et enregistre chaque driver, sans opérateurs
`setup_drivers:` / `register_*:` ni `includes:`. `restart` l'appelle automatiquement : ne l'utilisez directement que
pour restaurer des drivers en dehors de `restart`.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier de drivers écrit par `dump_drivers` |

```yaml
- read_drivers:
   filename: ExaDEMOutputDir/CheckpointFiles/drivers_0001400000.msp
```
