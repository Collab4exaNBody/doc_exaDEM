---
icon: material/graph-outline
---

# Graphe de simulation

`exaDEM` repose sur le système d'exécution d'opérateurs d'exaNBody : la configuration par défaut
(`data/config/main-config.msp` et les fichiers qu'il inclut) décrit une simulation DEM complète, dont un jeu de données
se contente de renseigner ou de redéfinir certains blocs (voir
[Fichiers de configuration](../../Beginner/GettingStarted/configuration_files.md)).

<figure markdown="span">
  ![Graphe exaDEM](../../../en/images/ExaDEMGraph.png){ width="900" }
  <figcaption>Principaux opérateurs d'exaDEM 1.2.2. Violet : variante polyèdres uniquement. Bleu : schéma numérique.</figcaption>
</figure>

## Principaux blocs

<div class="center-table" markdown>

| Bloc | Rôle | Renseigné par le jeu de données |
| :--- | :--- | :---: |
| `global` | paramètres globaux, voir [Contrôle global](../../Beginner/StarterPack/1_global.md) | en partie |
| `io_tree` | répertoires de sortie (`io_config`) | optionnel |
| `drivers` | `init_drivers`, `setup_drivers`, `backup_drivers` | `setup_drivers` |
| `domain` | boîte de simulation et grille | oui |
| `particle_regions` | régions de l'espace | optionnel |
| `input_data` | création et initialisation des particules | oui |
| `first_iteration` | premier calcul des forces, `dt_critical`, premier log et première sortie ParaView | non |
| `compute_loop` | la boucle en temps : `start_iteration`, `numerical_scheme`, `end_iteration` | non |
| `compute_force` | calcul des forces et des moments, appelé par le schéma numérique | oui |
| `analyses` | analyses exécutées tous les `simulation_analyses_frequency` pas | optionnel |
| `add_generated_particles` | générateur de particules exécuté tous les `simulation_generator_frequency` pas | optionnel |
| `driver_motion_policy` | changements de type de mouvement des drivers | optionnel |
| `simulation_epilog` | état final | non |

</div>

## Variantes de particules

Le fichier de configuration correspondant au type de particules doit être inclus en tête du jeu de données :

=== "Sphères"

    ```yaml linenums="1" title="config_spheres.msp"
    --8<-- "docs/files/config_spheres.msp"
    ```

=== "Polyèdres"

    ```yaml linenums="1" title="config_polyhedra.msp"
    --8<-- "docs/files/config_polyhedra.msp"
    ```

Pour la [fragmentation](../Fragmentation/index.md), `config_fragmentation.msp` remplace `config_polyhedra.msp` ;
pour le [barostat](../Barostat/index.md), `config_barostat.msp` s'inclut à la suite du fichier des particules.

## Configuration par défaut

??? note "main-config.msp"

    ```yaml linenums="1"
    --8<-- "docs/files/main-config.msp"
    ```

??? note "config_globals.msp"

    ```yaml linenums="1"
    --8<-- "docs/files/config_globals.msp"
    ```
