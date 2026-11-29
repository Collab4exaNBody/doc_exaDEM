# **Simulation Starter Pack**

A minimal DEM deck defines, on top of the default configuration:

```yaml
includes:        # config_spheres.msp or config_polyhedra.msp
domain:          # simulation box, cell size, periodicity
input_data:      # particle creation and initialization
setup_drivers:   # boundaries and obstacles (optional)
compute_force:   # gravity, contact law
global:          # time step, number of steps, output frequencies
```

The following pages build, block by block, the deck of the periodic rotating drum example
(`example/spheres/rotating-drum/rotating-drum-periodic.msp`): 5,520 spheres in a drum rotating around the
periodic `y` axis.

- [**Global control**](1_global.md) — time step, number of steps, output frequencies through `global`
- [**Domain**](2_domain.md) — the simulation box and the cell grid through `domain`
- [**Particles**](3_particles.md) — particle types, lattice generation and fields through `input_data`
- [**Drivers**](4_drivers.md) — the rotating cylinder through `setup_drivers`
- [**Force field**](5_force_field.md) — gravity and the contact law through `compute_force`
- [**Output data**](6_output.md) — log, ParaView files, checkpoints
- [**Working example**](7_example.md) — the complete deck
