---
icon: material/file-search-outline
---

# Outils d'inspection et d'export des dumps

Quelques opérateurs, chacun accompagné d'un script en ligne de commande dans `scripts/tools`, permettent d'inspecter
ou de convertir un point de reprise `.dump` sans avoir à écrire de jeu de données. CMake installe également des
lanceurs de ces scripts à côté de l'exécutable `exaDEM`, dans le répertoire de compilation.

!!! note

    Les opérateurs d'export n'écrivent que depuis le rang MPI 0 : pour obtenir un export complet, lancez-les sur un
    seul processus (`mpirun -n 1`).

## `dump_inspector`

Lit l'en-tête d'un fichier `.dump` et en affiche le contenu (version du format, nombre de particules, numéro de pas,
temps physique, champs, domaine), sans lire les données des particules.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier `.dump` à inspecter |

```yaml
- dump_inspector:
   filename: CheckpointFiles/exadem_0000012345.dump
```

```bash
./scripts/tools/dump_inspector.sh CheckpointFiles/exadem_0000012345.dump   # depuis les sources
./dump_inspector CheckpointFiles/exadem_0000012345.dump                    # depuis le répertoire de compilation
```

## `dump_to_txt` / `ConvExaDEMToTxt`

Exporte un fichier `.dump` sous forme de fichiers texte en colonnes : `<pattern_name>_particles.txt` (une ligne par
particule, avec les colonnes décrites dans l'en-tête du dump), `<pattern_name>_interactions.txt` (une ligne par
interaction, uniquement si le dump en contient) et `<pattern_name>_summary.txt`. La présence ou l'absence du champ
`cluster` (fragmentation) est détectée automatiquement.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier `.dump` à exporter |
| `pattern_name` | préfixe des fichiers de sortie |

```yaml
- dump_to_txt:
   filename: exadem_0000012345.dump
   pattern_name: exadem_0000012345
```

```bash
./scripts/tools/ConvExaDEMToTxt CheckpointFiles/exadem_0000012345.dump my_export   # depuis les sources
./ConvExaDEMToTxt CheckpointFiles/exadem_0000012345.dump my_export                 # depuis le répertoire de compilation
```

## `dump_to_rockable` / `ConvExaDEMToRockable`

Exporte les particules d'un fichier `.dump` dans un fichier Rockable `.conf`.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier `.dump` à convertir |
| `conf_filename` | fichier Rockable `.conf` de sortie |
| `shape_filename` | fichier `.shp` associant chaque indice de type à son nom de forme (optionnel) ; copié à côté de `conf_filename` sous le nom `shape.shp`, et utilisé pour écrire une ligne `density <groupe> <valeur>` par groupe présent. Sans lui, la colonne `name` est l'indice numérique du type, aucune ligne de densité n'est écrite et aucun `shape.shp` n'est copié |
| `dt` | pas de temps écrit sur la ligne `dt` (optionnel, `0` par défaut) : il n'est pas stocké dans un `.dump` |

!!! note

    Seules les particules sont exportées : les interactions et les drivers ne sont pas écrits (`nDriven` vaut toujours
    `0`).

```yaml linenums="1"
- dump_to_rockable:
   filename: ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump
   conf_filename: conf0.conf
   shape_filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
   dt: 0.0001
```

```bash linenums="1"
./scripts/tools/ConvExaDEMToRockable ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump conf0.conf
./scripts/tools/ConvExaDEMToRockable ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump conf0.conf ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
./ConvExaDEMToRockable ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump conf0.conf   # depuis le répertoire de compilation
```

L'option `--last` sélectionne le fichier `exadem_*.dump` le plus récent (ainsi que `RestartShapeFile.shp`, s'il
existe) dans `<input-dir>/CheckpointFiles/` ; `<input-dir>` vaut `ExaDEMOutputDir` par défaut et se modifie avec
`--input-dir=DIR`. L'option `--dt=VALEUR` fixe le pas de temps :

```bash
./scripts/tools/ConvExaDEMToRockable --last conf0.conf
./scripts/tools/ConvExaDEMToRockable --last conf0.conf --input-dir=OtherOutputDir --dt=0.0001
```

## `dump_to_xyz` / `ConvExaDEMToXYZ`

Exporte les particules d'un fichier `.dump` dans un fichier `.xyz` contenant le nombre de particules, le coin
supérieur du domaine, puis une ligne `type x y z` par particule. Les champs présents dans le dump
(interaction/fragmentation, avec ou sans `group`) sont identifiés à partir de son en-tête.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier `.dump` à convertir |
| `xyz_filename` | fichier `.xyz` de sortie |
| `shape_filename` | fichier `.shp` associant chaque indice de type à son nom de forme, utilisé pour la colonne `type` (optionnel) ; sans lui (et sans `type_map`), l'indice numérique est utilisé |
| `type_map` | liste de noms indexée par type, par exemple `[S1, S2, S3]` (optionnel) ; prioritaire sur `shape_filename` |

```yaml linenums="1"
- dump_to_xyz:
   filename: ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump
   xyz_filename: out.xyz
   shape_filename: ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
   type_map: [S1, S2, S3]
```

```bash linenums="1"
./scripts/tools/ConvExaDEMToXYZ ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump out.xyz
./scripts/tools/ConvExaDEMToXYZ ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump out.xyz ExaDEMOutputDir/CheckpointFiles/RestartShapeFile.shp
./ConvExaDEMToXYZ ExaDEMOutputDir/CheckpointFiles/exadem_0000012345.dump out.xyz   # depuis le répertoire de compilation
```

`--last` et `--input-dir=DIR` s'utilisent comme pour `ConvExaDEMToRockable` ; `--type-map=[S1,S2,S3]` associe
directement des noms aux indices de types, sans fichier `.shp` (et prend le pas sur celui-ci s'il est fourni) :

```bash
./scripts/tools/ConvExaDEMToXYZ --last out.xyz
./scripts/tools/ConvExaDEMToXYZ --last out.xyz --input-dir=OtherOutputDir --type-map=[S1,S2,S3]
```
