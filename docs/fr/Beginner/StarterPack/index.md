# **Kit de démarrage**

Un jeu de données DEM minimal complète la configuration par défaut avec les blocs suivants :

```yaml
includes:        # config_spheres.msp ou config_polyhedra.msp
domain:          # boîte de simulation, taille des cellules, périodicité
input_data:      # création et initialisation des particules
setup_drivers:   # frontières et obstacles (optionnel)
compute_force:   # gravité, loi de contact
global:          # pas de temps, nombre de pas, fréquences de sortie
```

Les pages suivantes construisent bloc par bloc le jeu de données de l'exemple du tambour tournant périodique
(`example/spheres/rotating-drum/rotating-drum-periodic.msp`) : 5 520 sphères dans un tambour qui tourne autour de
l'axe périodique `y`.

- [**Contrôle global**](1_global.md) — pas de temps, nombre de pas, fréquences de sortie avec `global`
- [**Domaine**](2_domain.md) — la boîte de simulation et la grille de cellules avec `domain`
- [**Particules**](3_particles.md) — types, génération sur un réseau et champs avec `input_data`
- [**Drivers**](4_drivers.md) — le cylindre tournant avec `setup_drivers`
- [**Champ de forces**](5_force_field.md) — gravité et loi de contact avec `compute_force`
- [**Sorties**](6_output.md) — log, fichiers ParaView, points de reprise
- [**Exemple complet**](7_example.md) — le jeu de données complet
