---
icon: material/code-braces
---

# Guide développeur

`exaDEM` est écrit en `C++20`, au-dessus d'onika et d'exaNBody. Ses sources sont organisées en plugins
(`src/<plugin>`), chacun fournissant des opérateurs enregistrés dans la fabrique d'opérateurs et appelés depuis le
graphe YAML.

- [**Parallélisation**](parallelization.md) — décomposition de domaine MPI et modèle de coût DEM
- [**Vues, interactions et classifier**](classifier.md) — le stockage des interactions et la répartition sur GPU
- [**Ajouter son propre opérateur de champ**](mutator_field.md) — un exemple minimal d'opérateur
- [**Contribuer**](contributing.md) — issues, pull requests, style de code, tests

Les notes de version sont dans [Évolution du code](../Overview/releases.md).
