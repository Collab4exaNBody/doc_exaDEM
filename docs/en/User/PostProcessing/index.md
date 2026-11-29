---
icon: material/chart-scatter-plot
---

# Post-processing

- [**ParaView**](paraview.md) — particles, polyhedra, OBBs and drivers in ParaView
- [**Contact network**](contact_network.md) — normal forces of the active contacts
- [**Projection on a grid**](cell_projection.md) — field quantities summed per cell of a Cartesian grid
- [**Interactions**](interactions.md) — dump and statistics of the interactions
- [**Stress tensor**](stress_tensor.md) — average stress tensor of the system
- [**Counters and barycenters**](counters.md) — particles per type in a region

Most analyses are run in the `analyses` batch, every `simulation_analyses_frequency` steps, and write in
`<dir_name>/ExaDEMAnalyses/`:

```yaml linenums="1"
global:
  simulation_analyses_frequency: 10000

analyses:
  - particle_counter:
     name: "ParticleTypes0And1.txt"
     types: [0, 1]
     region: BOX
```
