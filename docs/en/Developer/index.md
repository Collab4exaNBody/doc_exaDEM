---
icon: material/code-braces
---

# Developer Guide

`exaDEM` is written in `C++20`, on top of onika and exaNBody. Its sources are organized in plugins (`src/<plugin>`),
each providing operators registered in the operator factory and called from the YAML graph.

- [**Parallelization**](parallelization.md) — MPI domain decomposition and the DEM cost model
- [**Views, Interactions & Classifier**](classifier.md) — the storage of the interactions and the GPU dispatch
- [**Add your own field operator**](mutator_field.md) — a minimal operator example
- [**Contributing**](contributing.md) — issues, pull requests, coding style, tests

The release notes are in [Code evolution](../Overview/releases.md).
