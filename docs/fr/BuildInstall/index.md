---
icon: material/hammer-wrench
---

# **Guide d'installation**

`exaDEM` est écrit en `C++` (`C++20`, avec `CUDA` en option) et se compile avec `CMake` sous Linux. Il dépend de
`MPI`, `yaml-cpp`, `onika` et `exaNBody`, à compiler dans cet ordre :

```mermaid
flowchart LR
  yaml[yaml-cpp] --> onika
  mpi[MPI] --> onika
  cuda["CUDA (optionnel)"] -.-> onika
  onika --> exaNBody
  exaNBody --> exaDEM
  rsa["RSA_MPI (optionnel)"] -.-> exaDEM
```

Deux méthodes d'installation sont proposées :

- [**Installation CMake**](cmake_installation.md) : recommandée pour développer dans le code, et indispensable pour la
  version `GPU`.
- [**Installation Spack**](spack_installation.md) : la plus simple pour un usage courant (`CPU` uniquement, versions
  stables uniquement).
- [**Paquets optionnels**](optional_packages.md) : `RSA_MPI` (génération de particules) et `Rockable` (visualisation).
- [**Lancer une simulation**](running.md) : l'exécutable `exaDEM`, le choix des threads et des processus MPI, la suite
  de tests.
