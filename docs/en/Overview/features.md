---
icon: material/feature-search
---

# **Main Features**

<div class="grid cards" markdown>

-   :simple-yaml:{ .lg .middle } __YAML-based input__

    ---

    The whole simulation — setup, time loop, outputs — is a graph of operators described in YAML (`.msp` files). A
    user deck only overrides the blocks it needs from the default configuration.

    [:octicons-arrow-right-24: YAML basics](../Beginner/GettingStarted/yaml_basics.md)

-   :fontawesome-solid-microchip:{ .lg .middle } __MPI x OpenMP x GPU__

    ---

    MPI domain decomposition with RCB load balancing, OpenMP threads, and CUDA kernels written once for CPU and GPU.

    [:octicons-arrow-right-24: Running](../BuildInstall/running.md)

-   :material-shape-outline:{ .lg .middle } __Spheres and polyhedra__

    ---

    Spheres, or sphero-polyhedra read from Rockable shape files (`.shp`), including non-convex shapes, with
    built-in cube, sphere and rice shapes.

    [:octicons-arrow-right-24: Particles](../User/Particles/index.md)

-   :material-function-variant:{ .lg .middle } __Contact laws__

    ---

    - `hooke`: linear normal force, Coulomb friction, rolling resistance
    - `hertz`: non-linear normal force from Young modulus and Poisson ratio (spheres)
    - `cohesive` and `dmt` (Van der Waals) cohesion laws
    - single- or multi-material parameters, selected by particle groups

    [:octicons-arrow-right-24: Force Field](../User/ForceField/index.md)

-   :material-cylinder:{ .lg .middle } __Drivers__

    ---

    Cylinders, walls, balls and meshes (`.stl`, `.shp`) used as boundaries or obstacles, with stationary, linear,
    compressive, tabulated, shaker, pendulum or expression-based motions.

    [:octicons-arrow-right-24: Drivers](../User/Drivers/index.md)

-   :material-puzzle-outline:{ .lg .middle } __Fragmentation__

    ---

    Grains made of bonded fragments, with an energy-based breakage criterion of the interfaces.

    [:octicons-arrow-right-24: Fragmentation](../User/Fragmentation/index.md)

-   :material-arrow-collapse-all:{ .lg .middle } __Barostat__

    ---

    Stress-controlled periodic cell for wall-free compressions.

    [:octicons-arrow-right-24: Barostat](../User/Barostat/index.md)

-   :material-chart-scatter-plot:{ .lg .middle } __Outputs and analyses__

    ---

    ParaView files for particles, OBBs, drivers and contact networks, stress tensors, projections on a Cartesian grid,
    counters, barycenters, interaction dumps.

    [:octicons-arrow-right-24: Post-processing](../User/PostProcessing/index.md)

-   :material-content-save-outline:{ .lg .middle } __Checkpoint / restart__

    ---

    MPI-IO checkpoint files of particles, interactions and drivers, a one-operator `restart`, and conversion tools to
    text, XYZ and Rockable files.

    [:octicons-arrow-right-24: Input / Output](../User/IO/index.md)

</div>

## **Features per platform**

The table below gives the features supported by `exaDEM` per platform (`CPU` or `GPU`) and particle type. It is
indicative and may change with the next versions.

<div class="center-table" markdown>

| Feature | Sphere (CPU) | Sphere (GPU) | Polyhedron (CPU) | Polyhedron (GPU) |
| :--- | :---: | :---: | :---: | :---: |
| Field set plugin | ✔ | ✔ | ✔ | ✔ |
| I/O files | ✔ | ✘ | ✔ | ✘ |
| ParaView files | ✔ | ✘ | ✔ | ✘ |
| Particle migration (MPI) | ✔ | ✘ | ✔ | ✘ |
| Load balancing (RCB) | ✔ | ✘ | ✔ | ✘ |
| Numerical scheme plugin | ✔ | ✔ | ✔ | ✔ |
| Regions | ✔ | ✔ | ✔ | ✔ |
| Particle generators | ✔ | ✘ | ✔ | ✘ |
| Contact law | ✔ | ✔ | ✔ | ✔ |
| Gravity force | ✔ | ✔ | ✔ | ✔ |
| Quadratic drag force | ✔ | ✔ | ✔ | ✔ |
| Driver cylinder | ✔ | ✔ | ✔ | ✔ |
| Driver wall / surface | ✔ | ✔ | ✔ | ✔ |
| Driver ball / sphere | ✔ | ✔ | ✔ | ✔ |
| Driver RShape | ✔ | ✔ | ✔ | ✔ |
| Contact network file | ✔ | ✘ | ✔ | ✘ |
| Fragmentation | ✘ | ✘ | ✔ | ✔ |

</div>

!!! note

    Since version 1.0.1, `exaDEM` runs `GPU` simulations with polyhedra. Optimizations are still in progress to get
    good performance in every configuration.
