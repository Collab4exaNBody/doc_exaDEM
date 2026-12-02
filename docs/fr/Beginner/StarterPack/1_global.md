---
icon: lucide/sliders-horizontal
---

# Contrôle global

L'opérateur `global` crée les slots communs à toute la simulation. Ses valeurs par défaut se trouvent dans
`data/config/config_globals.msp` :

```yaml linenums="1"
global:
  dt: 1.0e-4 s
  rcut_inc: 0.0 m
  simulation_end_iteration: 10000
  simulation_log_frequency: 10
  simulation_load_balance_frequency: 10000
  simulation_dump_frequency: 1000
  simulation_generator_frequency: -1
  simulation_analyses_frequency: -1
  simulation_driver_extractor_frequency: 100
  enable_contact_network: false
  analysis_interaction_dump_frequency: -1
  analysis_dump_stress_tensor_frequency: -1
  ...
```

??? note "Description des paramètres"

    | Paramètre | Description | Type | Défaut |
    | :--- | :--- | :---: | ---: |
    | `dt` | pas de temps | `double` | `1.0e-4 s` |
    | `rcut_inc` | distance supplémentaire des listes de Verlet, pour ne pas reconstruire les listes de voisins à chaque pas | `double` | `0.0 m` |
    | `simulation_end_iteration` | nombre de pas de temps | `int` | `10000` |
    | `simulation_log_frequency` | période des lignes de log (pas) | `int` | `10` |
    | `simulation_paraview_frequency` | période des sorties ParaView (pas), `-1` = jamais | `int` | `-1` |
    | `simulation_dump_frequency` | période des points de reprise (pas), `-1` = jamais | `int` | `1000` |
    | `simulation_load_balance_frequency` | période de l'équilibrage de charge MPI (pas) | `int` | `10000` |
    | `simulation_generator_frequency` | période du générateur de particules `add_generated_particles`, `-1` = jamais | `int` | `-1` |
    | `simulation_analyses_frequency` | période du batch `analyses`, `-1` = jamais | `int` | `-1` |
    | `simulation_driver_extractor_frequency` | période de l'[extracteur de drivers](../../User/Drivers/extractor.md) | `int` | `100` |
    | `enable_contact_network` | écrit le [réseau de contacts](../../User/PostProcessing/contact_network.md) avec les fichiers ParaView | `bool` | `false` |
    | `analysis_interaction_dump_frequency` | période de la [sortie des interactions](../../User/PostProcessing/interactions.md), `-1` = jamais | `int` | `-1` |
    | `analysis_dump_stress_tensor_frequency` | période de la sortie du [tenseur des contraintes](../../User/PostProcessing/stress_tensor.md), `-1` = jamais | `int` | `-1` |
    | `enable_load_balance`, `enable_domain_extension` | active l'équilibrage de charge et l'extension d'un domaine extensible | `bool` | `true` |
    | `timestep`, `physical_time` | pas et temps courants, fixés par la boucle (ou par une reprise) | | `0` |

Un jeu de données ne redéfinit que ce dont il a besoin :

```yaml linenums="1"
global:
  simulation_dump_frequency: -1
  simulation_end_iteration: 10000
  simulation_log_frequency: 1000
  simulation_paraview_frequency: 5000
  dt: 0.0005 s
  rcut_inc: 0.4
  enable_contact_network: true
```

!!! note "Pas de temps"

    Après le premier calcul des forces, `check_dt_critical` compare `dt` au pas de temps critique de la loi de contact
    et affiche un message tel que `The time step is correctly defined, dt_critical: 0.001017`.

!!! tip "Rayon de Verlet"

    Augmenter `rcut_inc` espace les reconstructions des listes de voisins, mais allonge les listes à parcourir à chaque
    pas. Le meilleur compromis dépend de la vitesse des particules.
