---
icon: material/file-delimited-outline
---

# Format XYZ

## `read_xyz`

Lit un fichier au format xyz.

| Paramètre | Description |
| :--- | :--- |
| `file` | nom du fichier (requis) |
| `bounds_mode` | mode de calcul de la boîte, `FILE_BOUNDS` par défaut (bornes lues dans le fichier) |
| `enlarge_bounds` | couche vide ajoutée autour du domaine, 0 par défaut |
| `pbc_adjust_xform` | ajuste la transformation du domaine |

```yaml linenums="1"
- read_xyz:
   file: input_file_rigid_surface.xyz
   bounds_mode: FILE
   enlarge_bounds: 1.0 m
```

Format d'un fichier de `nb` particules :

```text
nb
box_size_x box_size_y box_size_z
type_0 pos_x_0 pos_y_0 pos_z_0
type_1 pos_x_1 pos_y_1 pos_z_1
...
type_nb-1 pos_x_nb-1 pos_y_nb-1 pos_z_nb-1
```

Deux particules du même type dans le domaine `[[0,0,0],[10,10,10]]` :

```text
2
10 10 10
0 2.5 5.0 5.0
0 7.5 5.0 5.0
```

`add_xyz` ajoute les particules d'un fichier xyz à une simulation existante ; il accepte des fichiers contenant
plusieurs types de particules.

## `write_xyz`

Écrit un fichier texte (`.xyz`) contenant les champs choisis.

| Paramètre | Description |
| :--- | :--- |
| `fields` | champs à écrire, par exemple `[ id, velocity, radius ]` |
| `filename` | fichier de sortie |
| `units` | unités des champs, par exemple `{ velocity: "m/s", radius: "m" }` |

!!! note

    La première ligne indique le nombre de particules, la seconde la description du réseau (« Lattice »), utile pour
    Ovito.

Exemple : écrire des fichiers xyz à la place des points de reprise MPI-IO.

```yaml linenums="1"
dump_data_xyz:
  - timestep_file: "dem_pos_vel_%09d.xyz"
  - write_xyz:
     fields: [ id, velocity, radius ]
     units: { velocity: "m/s", radius: "m" }

iteration_dump_writer:
  - dump_data_xyz

global:
  simulation_dump_frequency: 500
```

`scripts/post_processing/profile_pos_vel.py`, un script minimal et facile à adapter, calcule à partir de ces fichiers
les moyennes des composantes de la position et de la vitesse, puis écrit `mean_r_v.pdf` :

<figure markdown="span">
  ![Position et vitesse moyennes](../../../en/images/Analyses/mean_r_v.png){ width="600" }
</figure>
