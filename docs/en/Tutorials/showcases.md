---
icon: material/star-outline
---

# Show-cases

## On a laptop or a single node

### Rotating drum simulation

48,000 spheres in a rotating drum read from an `.stl` file. About 1 h 10 min on a laptop with 12 cores (OpenMP).
Input file: `example/spheres/cylinder_stl/cylinder_stl.msp`.

<figure markdown="span">
  ![Cylinder STL](../images/cyl_stl.gif){ width="700" }
</figure>

### Blade

140,000 spheres fall into a cell, then a blade moves with a rotation and a translation. About 4-5 days on a single
node of 32 cores. A version with polyhedra is described in the [blade tutorial](blade.md).

<figure markdown="span">
  ![Blade](../images/pale-0.5.gif){ width="700" }
</figure>

## On a supercomputer

### Mixer simulation

<figure markdown="span">
  ![Mixer](../images/mixer_low.gif){ width="700" }
</figure>

Spheres fall into a mixer whose propeller rotates at 0.25 rad/s, with progressively smaller grains. This simulation is
based on an example of the `Chrono::GPU` code, described in *Chrono::GPU: An open-source simulation package for
granular dynamics using the discrete element method* [[2]](../References/index.md#fang2021). To reduce the simulation
time, the time step was increased to $10^{-3}$ and the contact law parameters adjusted accordingly.

The input files are in `example/spheres/mixer`:

- `mixer_57k_sph.msp`
- `mixer_3M_sph.msp`
- `mixer_29M_sph.msp`

The different scenarios according to the number of particles:

<figure markdown="span">
  ![Mixer end](../images/MIXER_END.png){ width="800" }
</figure>

### Benchmarks

See [Performance](../Performance/index.md) for simulations of up to 100 million spheres and 1.6 million polyhedra.
