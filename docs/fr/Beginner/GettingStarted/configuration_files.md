---
icon: lucide/files
---

# Fichiers de configuration

Chaque calcul lit, dans cet ordre :

1. `data/config/main-config.msp` — le graphe de simulation par défaut, installé avec exaDEM ;
2. les fichiers listés sous sa clé `includes:` (`config_defaults.msp`, `config_numerical_schemes.msp`,
   `config_globals.msp`, `config_iteration_log.msp`, `config_iteration_dump.msp`, `config_paraview.msp`, ...) ;
3. votre jeu de données, donné en ligne de commande, et les fichiers qu'il inclut.

Un fichier lu plus tard **surcharge** les définitions précédentes clé par clé. Le bloc `simulation` par défaut exécute
une séquence fixe :

```yaml linenums="1"
simulation:
  name: sim
  body:
    - print_logo_banner
    - hw_device_init      # MPI et CUDA
    - global              # paramètres globaux (pas de temps, fréquences, ...)
    - io_tree             # répertoires de sortie
    - drivers             # init_drivers + setup_drivers
    - domain
    - grid_flavor
    - particle_regions
    - input_data          # création et initialisation des particules
    - check_input_data
    - init_rcut_max
    - grid_post_processing
    - print_domain
    - print_drivers
    - first_iteration     # premier calcul des forces, pas de temps critique, premières sorties
    - compute_loop        # la boucle en temps DEM
    - simulation_epilog
    - hw_device_finalize
```

## Sphères ou polyèdres

Un jeu de données **doit** inclure le fichier de configuration de son type de particules :

```yaml linenums="1"
includes:
  - config_spheres.msp      # ou config_polyhedra.msp, ou config_fragmentation.msp
```

Ces fichiers remplacent les opérateurs laissés à `nop` dans le graphe par défaut par leur version sphères ou
polyèdres (recherche de voisins `nbh_sphere` / `nbh_polyhedron`, migration des interactions, sorties ParaView, ...).

## Hooks remplis par un jeu de données

Un jeu de données ne modifie jamais `simulation` : il remplit les **hooks** que ce bloc appelle. Un jeu de données
typique définit :

```yaml linenums="1"
includes:           # config_spheres.msp ou config_polyhedra.msp
io_tree:            # répertoire de sortie (optionnel)
domain:             # boîte de simulation, taille des cellules, périodicité
particle_regions:   # régions de l'espace (optionnel)
input_data:         # création et initialisation des particules
setup_drivers:      # parois, cylindres, maillages (optionnel)
compute_force:      # gravité, loi de contact, forces extérieures
global:             # pas de temps, nombre de pas, fréquences de sortie
```

## Surcharger et compléter

- `clé: valeur` remplace tout le bloc `clé` ;
- dans une map, seules les clés données sont remplacées (par exemple `global: { simulation_end_iteration: 1000 }`
  garde les autres valeurs globales) ;
- `+clé: [ ... ]` ajoute des opérateurs à la fin du batch `clé` au lieu de le remplacer.

```yaml linenums="1"
compute_force:          # remplace compute_force
  - gravity_force

+compute_force:         # complète compute_force (par exemple dans un jeu de données incluant un fichier commun)
  - contact_sphere:
     config: { kn: 1000, kt: 1000, kr: 0.0, mu: 0.1, damp_rate: 0.999 }
```
