---
icon: simple/yaml
---

# Bases du YAML

Les fichiers `.msp` sont écrits en YAML. Voici les constructions employées dans les jeux de données exaDEM :

```yaml linenums="1"
# un commentaire
global:                          # une map (bloc)
  simulation_end_iteration: 10000 # un scalaire
  dt: 0.0005 s                   # une valeur avec une unité

io_tree:
  - io_config:
     dir_name: "MySimDir"        # une chaîne

input_data:                      # une liste (batch d'opérateurs)
  - lattice:                     # opérateur avec paramètres, style bloc
     structure: SC
     types: [ Sphere1 ]          # un vecteur
     size: [ 1.0, 1.0, 1.0 ]
  - set_quaternion: { random: true }  # style en ligne

setup_drivers: nop               # un hook qui ne fait rien
```

## Extensions onika

<div class="center-table" markdown>

| Syntaxe | Signification |
|---|---|
| `includes: [ file.msp ]` | lit d'abord d'autres fichiers de configuration (cherchés dans le chemin de configuration d'exaDEM) |
| `+clé: [ ... ]` | ajoute au batch `clé` au lieu de le remplacer |
| `nom: autre_bloc` | le hook `nom` exécute le batch ou l'opérateur `autre_bloc` |
| `nom: nop` | le hook `nom` ne fait rien |
| `rebind: { slot: autre }` | dans un batch, lit/écrit le slot `slot` sous le nom `autre` |
| `loop: true`, `condition: slot` | répète le batch tant que le slot booléen est vrai |
| `condition: slot` (sans loop) | n'exécute le batch que si le slot est vrai |
| `0.5 m`, `1.0e-4 s` | valeur avec une unité, convertie dans les unités internes |

</div>

!!! tip "Déboguer un jeu de données"

    `--debug-graph true` affiche le graphe d'opérateurs effectivement exécuté, et `--debug-config true` la
    configuration finale, une fois tous les fichiers fusionnés.
