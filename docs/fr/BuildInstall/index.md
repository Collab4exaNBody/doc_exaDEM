---
icon: material/hammer-wrench
---

# **Guide d'installation**

`exaDEM` est écrit en `C++` (`C++20` ; `CUDA` optionnel) et compilé avec `CMake` sous Linux. Il dépend de `MPI`,
`yaml-cpp`, `onika` et `exaNBody`, compilés dans cet ordre :

```mermaid
flowchart LR
  yaml[yaml-cpp] --> onika
  mpi[MPI] --> onika
  cuda["CUDA (optionnel)"] -.-> onika
  onika --> exaNBody
  exaNBody --> exaDEM
  rsa["RSA_MPI (optionnel)"] -.-> exaDEM
```

Deux méthodes d'installation sont disponibles :

- [**Installation CMake**](cmake_installation.md) : recommandée pour les développeurs, ou pour compiler la version
  `GPU`.
- [**Installation Spack**](spack_installation.md) : la plus simple pour les utilisateurs (`CPU` uniquement, versions
  stables uniquement).
- [**Paquets optionnels**](optional_packages.md) : `RSA_MPI` (génération de particules) et `Rockable` (visualisation).
- [**Lancer une simulation**](running.md) : l'exécutable `exaDEM`, les threads, MPI et la suite de tests.
