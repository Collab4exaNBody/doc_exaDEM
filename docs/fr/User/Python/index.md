---
icon: simple/python
---

# Outils Python

Le dossier `scripts` d'exaDEM rassemble des scripts Python de pré- et de post-traitement, qui servent à préparer les
données d'entrée et à analyser les résultats des simulations.

## Présentation

Ces outils se composent de deux parties :

- une bibliothèque (`scripts/lib`) avec les fonctionnalités génériques : structures de données (particules,
  interactions, géométries), utilitaires d'entrées/sorties et outils de calcul ;
- des scripts autonomes (`scripts/pre_processing` et `scripts/post_processing`), construits sur cette bibliothèque,
  qui répondent à des besoins précis comme la génération de configurations ou l'analyse de résultats.

La commande `source scripts/setenv.sh` configure le `PYTHONPATH` de sorte que la bibliothèque soit utilisable sans
installation ; les scripts peuvent alors être lancés depuis n'importe quel répertoire.

## Pré-traitement

### `tess2rockable.py`

Convertit un **fichier de tessellation Neper `.tess`** en une **configuration d'entrée Rockable** complète :

1. lit la tessellation Neper (`.tess`) ;
2. extrait les sommets, faces, arêtes et polyèdres ;
3. calcule les normales des faces, orientées vers le centre des cellules ;
4. érode chaque cellule (érosion de Minkowski) : chaque plan de face est décalé d'une distance `gap`, et les
   intersections des plans décalés définissent le polyèdre érodé ;
5. calcule le volume, le centre de masse et le tenseur d'inertie (intégration Monte Carlo) ;
6. écrit le fichier de formes Rockable (`.shp`) et le fichier de configuration (`_sticked.conf`).

**Entrées** : `input.tess` (tessellation Neper) et `radius` (flottant), le rayon des particules utilisé pour l'érosion
et la distance de collage.

**Sorties** :

- `output.shp` : fichier de géométrie Rockable (sommets, faces, arêtes, inertie, volume) ;
- `output_sticked.conf` : configuration complète de la simulation (particules, lois d'interaction, gravité et pas de
  temps, paramètre `stickVerticesInClusters`).

```bash
python tess2rockable.py input.tess 0.1 output.shp
```

**Hypothèses** : les cellules sont des polyèdres rigides ; l'érosion évite les recouvrements entre particules ; les
contacts suivent la loi `StickedLinks` de Rockable ; la distance de collage vaut `4 × gap` (avec `gap = 2 × radius`).

## Post-traitement

### `compute_clusters_stresses_tensors.py`

Calcule, à partir de séries temporelles d'instantanés de particules `.xyz` et de fichiers d'interactions :

- le tenseur des contraintes de chaque amas (cluster) de particules ;
- les forces globales sur les parois ;
- la déformation globale de l'assemblage.

Pour chaque pas, le script charge l'instantané et le fichier d'interactions correspondant, regroupe les particules
par amas et calcule le tenseur des contraintes à partir des forces et des positions de contact (normalisé par le volume
de l'amas, ou via la densité des particules). Il répartit ensuite les contacts selon leur position pour sommer les
forces sur les bords haut, bas, gauche et droit, et calcule la déformation à partir de la boîte englobante des
particules, par rapport à celle du premier pas.

**Entrées** :

- fichiers de particules `*.xyz` (position, vitesse, identifiant d'amas, ...), écrits par :

    ```yaml linenums="1"
    analyses:
    - timestep_file: "OutputRockableTestDir/ExaDEMAnalyses/dem_pos_vel_%09d.xyz"
    - write_xyz:
       fields: [ id, velocity, fx, fy, fz, vrot, arot, cluster, mass ]
    ```

- fichiers d'interactions `InteractionOutputDir-*/InteractionOutputDir-*_0.txt`, écrits avec :

    ```yaml linenums="1"
    global:
      analysis_interaction_dump_frequency: 500
    ```

**Sorties** :

- `clusters_stresses_tensor.txt` : tenseur des contraintes par amas,

    ```text
    time cluster_id sxx syy szz sxy sxz syx syz szx szy
    ```

- `wall_forces.txt` : réponse mécanique globale,

    ```text
    time delta_x delta_y delta_z eps_x eps_y eps_z Fx Fy Fz
    ```

```bash
python compute_clusters_stresses_tensors.py --dir . --density 2500
```

- `--dir` : répertoire des sorties de la simulation ;
- `--density` : densité des particules, utilisée pour normaliser les contraintes.

!!! warning "Limitation"

    Le script suppose que chaque fichier `.xyz` est bien associé au fichier d'interactions du même pas.

## Autres scripts

- `scripts/post_processing/interaction_summary.py` : [statistiques des interactions](../PostProcessing/interactions.md) ;
- `scripts/post_processing/profile_pos_vel.py` : [positions et vitesses moyennes](../IO/xyz.md#write_xyz) ;
- `scripts/post_processing/avg_stress.gnu` : [tracé du tenseur des contraintes](../PostProcessing/stress_tensor.md) ;
- `scripts/tools/restart_template.py` : [jeu de données de reprise](../IO/checkpoint_restart.md#script-de-jeu-de-donnees-de-reprise) ;
- `scripts/tools/*` : [outils de dump](../IO/dump_tools.md).
