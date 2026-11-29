---
icon: material/baby-carriage
---

# Tutorials & Examples

The examples are the input decks of the `example` directory of the exaDEM repository. Many of them have a minimal
version (`*_mini.msp`, `*_minimal.msp`), mainly used for the tests (`ctest`), because the full examples can take a long
time to run.

## Running an example

From the build directory:

```bash linenums="1"
./exaDEM ../exaDEM/example/spheres/rigid-surface/rigid_surface.msp --omp_num_threads 4                     # full run
./exaDEM ../exaDEM/example/spheres/rigid-surface/rigid_surface.msp --set-global-simulation_end_iteration 100   # a few steps
```

Outputs are written under the current directory, in the directory set by `io_config` (`dir_name`) in each deck, or
`ExaDEMOutputDir` by default.

## Visualization in ParaView

- Spheres: use the "Point Gaussian" representation and adjust the radius (one type), or select "Use Scale Array" with
  `radius` as "Gaussian Scale Array", unselect "Use Scale Transfer Function" and set "Gaussian Radius" to 1.
- Polyhedra: see [ParaView for polyhedra](../User/PostProcessing/paraview.md#polyhedra),
  [OBBs](../User/PostProcessing/paraview.md#obbs) and the [contact network](../User/PostProcessing/contact_network.md).
- Drivers: only meshes have ParaView outputs; for cylinders, surfaces and balls, use "Sources" → "Geometric Shapes" →
  "Cylinder" / "Plane" / "Sphere".

## Contents

<div class="center-table" markdown>

| Page | Content |
| :--- | :--- |
| [Examples with spheres](spheres_examples.md) | rotating drums, rigid surface, imposed velocity, movable wall, STL mesh, RSA, jet, mirror boundary conditions |
| [Examples with polyhedra](polyhedra_examples.md) | generator, rotating drums, balls, STL box, funnel, rescaled shapes, fragmentation, impact |
| [Show-cases](showcases.md) | large simulations on a laptop and on supercomputers |
| [Hexapods in a rotating drum](hexapod_drum.md) | step-by-step tutorial: generation, deposit, rotation |
| [Blade in a silo](blade.md) | step-by-step tutorial with STL meshes |
| [Public examples](public_examples.md) | examples of the exadem-public-examples repository |

</div>

<div class="grid cards" markdown>

-   [__Examples with spheres__](spheres_examples.md)

    ---

    ![rotating drum](../images/rotating_drum_end.png)

-   [__Examples with polyhedra__](polyhedra_examples.md)

    ---

    ![polyhedra](../images/ExaDEM/stl_mixte_end.png)

-   [__Show-cases__](showcases.md)

    ---

    ![mixer](../images/mixer_low.gif)

-   [__Hexapods in a rotating drum__](hexapod_drum.md)

    ---

    ![hexapods](../images/ExaDEM/step3-end.png)

-   [__Blade in a silo__](blade.md)

    ---

    ![blade](../images/blade.gif)

-   [__Public examples__](public_examples.md)

    ---

    ![public](../images/ex2_beyblades.gif)

</div>
