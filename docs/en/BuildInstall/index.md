---
icon: material/hammer-wrench
---

# **Installation guide**

`exaDEM` is written in `C++` (`C++20`; `CUDA` optional) and built with `CMake` under Linux. It depends on `MPI`,
`yaml-cpp`, `onika` and `exaNBody`, built in this order:

```mermaid
flowchart LR
  yaml[yaml-cpp] --> onika
  mpi[MPI] --> onika
  cuda["CUDA (optional)"] -.-> onika
  onika --> exaNBody
  exaNBody --> exaDEM
  rsa["RSA_MPI (optional)"] -.-> exaDEM
```

Two installation methods are available:

- [**CMake installation**](cmake_installation.md): recommended for developers, or to build the `GPU` version.
- [**Spack installation**](spack_installation.md): the simplest way for users (`CPU` only, stable versions only).
- [**Optional packages**](optional_packages.md): `RSA_MPI` (particle generation) and `Rockable` (visualization).
- [**Running your simulation**](running.md): the `exaDEM` executable, threads, MPI and the test suite.
