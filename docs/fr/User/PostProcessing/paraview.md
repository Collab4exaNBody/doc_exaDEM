---
icon: material/eye-outline
---

# ParaView

## Sorties par défaut

Les sorties ParaView par défaut (particules, drivers et réseau de contacts) sont toutes définies dans
`config_paraview.msp`. Le batch `dump_data_paraview` les écrit tous les `simulation_paraview_frequency` pas, en
appelant :

- `particle_write_paraview_generic` : les particules, c'est-à-dire `write_paraview` avec des sphères, et
  `write_paraview_polyhedra` + `write_paraview_obb_particles` avec des polyèdres ;
- `paraview_driver` : les drivers ;
- `contact_network_paraview` : le réseau de contacts, uniquement si `enable_contact_network` vaut `true`.

Pour modifier les sorties des particules, redéfinissez `particle_write_paraview_generic` dans votre jeu de données
(voir les exemples ci-dessous). Pour exécuter un opérateur supplémentaire à chaque sortie ParaView, ajoutez-le à
`dump_data_paraview` :

```yaml linenums="1"
+dump_data_paraview:
  - stats_interactions
```

## Sphères

Avec des sphères, chaque particule est écrite comme un point portant ses champs :

```yaml linenums="1"
write_paraview_generic_fields:
  - write_paraview:
     binary: true
     write_ghost: false
     write_box: true
     fields: ["processor_id", "radius", "type", "velocity", "id", "orient", "stress"]
```

Pour les afficher dans ParaView, utilisez la représentation « Point Gaussian » et ajustez le rayon (une seule taille),
ou cochez « Use Scale Array » avec `radius` comme « Gaussian Scale Array », décochez « Use Scale Transfer Function » et
mettez « Gaussian Radius » à 1.

## Polyèdres

Il existe deux façons d'afficher des polyèdres dans ParaView :

1. écrire la géométrie réelle de chaque polyèdre (sommets et faces) dans des fichiers VTK parallèles de grille non
   structurée (`.pvtu`/`.vtu`), avec des champs par particule tels que la vitesse, la masse ou la contrainte. C'est le
   comportement par défaut avec `config_polyhedra.msp` (opérateur `write_paraview_polyhedra`) ;
2. utiliser la sortie générique (un point par particule) avec les champs d'orientation et, en option, d'homothétie,
   puis associer dans ParaView un maillage à chaque point, par exemple le fichier `octahedron.vtk` écrit par
   `read_shape_file`.

!!! note

    ParaView ne représente pas la couche de Minkowski des formes : les faces sont tracées à partir des centres des
    sommets.

### `write_paraview_polyhedra`

Écrit, pour chaque processus MPI, un fichier `.vtu` contenant les polyèdres dont il a la charge (les particules
fantômes sont exclues), ainsi qu'un fichier `.pvtu` qui rassemble ces morceaux. Avec `filename: "ParaviewOutputFiles/exadem_0000010000"` :

```text
ParaviewOutputFiles/exadem_0000010000.pvtu          # fichier à ouvrir avec ParaView
ParaviewOutputFiles/exadem_0000010000/000000.vtu    # données du processus MPI 0
ParaviewOutputFiles/exadem_0000010000/000001.vtu    # données du processus MPI 1
...
```

Chaque polyèdre forme une cellule de la grille non structurée : les champs sont donc des données de cellule (une
valeur par polyèdre).

| Paramètre | Type | Défaut | Description |
| :--- | :---: | :---: | :--- |
| `filename` | `string` | `output` | préfixe des fichiers ; fixé par le graphe par défaut à `ParaviewOutputFiles/exadem_%010d` |
| `fields` | `liste de string` | `[".*"]` | expressions régulières choisissant les champs : `id`, `type`, `velocity`, `vrot`, `arot`, `mass`, `radius`, `inertia`, `stress`, `group`, `cluster` (si les particules ont un champ cluster) et `mpi_rank` (si `mpi_rank` est activé) |
| `mpi_rank` | `bool` | `false` | ajoute un champ avec le rang MPI |
| `binary_mode` | `bool` | `true` | tableaux binaires (compressés zlib, encodés base64) ou ascii |
| `compression` | `string` | `default` | niveau zlib en mode binaire : `default` (niveau 6), `min` (0, sans compression), `max` (9), ou un chiffre dans `[0-9]` |

!!! note

    Les fichiers binaires sont bien plus compacts et plus rapides à lire que les fichiers ascii, qui servent surtout
    au débogage. Un niveau de compression plus élevé réduit la taille des fichiers, au prix d'un temps d'écriture plus
    long.

```yaml linenums="1"
# Défaut : fichiers binaires, compression moyenne, tous les champs
particle_write_paraview_generic:
  - write_paraview_polyhedra:
     mpi_rank: true
  - write_paraview_obb_particles
```

```yaml linenums="1"
# Compression maximale et seulement quelques champs
particle_write_paraview_generic:
  - write_paraview_polyhedra:
     fields: ["id", "type", "velocity"]
     compression: max
```

```yaml linenums="1"
# Fichiers ascii lisibles
particle_write_paraview_generic:
  - write_paraview_polyhedra:
     binary_mode: false
```

850 000 octaèdres :

<figure markdown="span">
  ![850k polyèdres](../../../en/images/850kpolyzoom.png){ width="600" }
</figure>

### Sortie générique avec des glyphes

| Paramètre | Description |
| :--- | :--- |
| `binary_mode` | format binaire, `true` par défaut |
| `compression` | niveau de compression, `default` par défaut (vtkZLibDataCompressor) |
| `filename` | préfixe des fichiers parallèles, `output` par défaut |
| `write_ghost` | écrit les particules fantômes, `false` par défaut |
| `write_box` | écrit la boîte dans un fichier `box.vtp`, `true` par défaut |
| `write_external_box` | écrit la boîte externe (zone fantôme), `false` par défaut |

```yaml linenums="1"
write_paraview_generic:
  binary: false
  write_ghost: false
  fields: ["vx", "vy", "vz", "id", "orient"]
```

Dans ParaView :

1. chargez le maillage de référence (ici `Octahedron.vtk`) ;
2. chargez les fichiers des particules ;
3. choisissez la représentation « 3D Glyphs » et la coloration ;

    <figure markdown="span">
      ![Étape 1](../../../en/images/tuto1_dump_polyhedra.png){ width="300" }
    </figure>

4. dans les « Glyph Parameters », choisissez « Orient » avec le mode d'orientation « Quaternion » et `orient` comme
   vecteur d'orientation. Pour régler la taille, cochez « Scaling » et choisissez un « Scale Array ». Enfin, dans le
   menu « Glyph Type », sélectionnez « Pipeline Connection » avec `Octahedron.vtk` comme « Input ».

    <figure markdown="span">
      ![Étape 2](../../../en/images/tuto2_dump_polyhedra.png){ width="300" }
    </figure>

1 000 octaèdres tombant dans un cylindre, colorés selon leur identifiant :

<figure markdown="span">
  ![Résultat](../../../en/images/tuto3_dump_polyhedra.png){ width="600" }
</figure>

## OBB

`write_paraview_obb_particles` écrit les OBB des polyèdres dans des fichiers distincts, par défaut
`<dir_name>/ParaviewOutputFiles/obb_%010d.pvtp`, avec l'identifiant et le type de chaque polyèdre.

| Paramètre | Description |
| :--- | :--- |
| `basedir` | répertoire de sortie |
| `basename` | préfixe des fichiers, `obb` par défaut |
| `timestep` | pas courant |

!!! note

    Il est appelé après `write_paraview_polyhedra` (voir `config_polyhedra.msp`), tous les
    `simulation_paraview_frequency` pas.

!!! warning "Attention"

    Cet opérateur ne fonctionne pas avec des sphères.

```yaml
- write_paraview_obb_particles
```

<div class="gallery" markdown>

![OBB début](../../../en/images/obb_cylinder_start.png)

![OBB fin](../../../en/images/obb_cylinder_end.png)

</div>

## Drivers

`paraview_driver` écrit les drivers : les drivers RShape dans des fichiers `shape_name_iteration.vtk`, ainsi que les
cylindres. Pour les drivers analytiques, on peut aussi passer par les sources de ParaView
(« Sources » → « Geometric Shapes » → « Cylinder » / « Plane » / « Sphere »).
