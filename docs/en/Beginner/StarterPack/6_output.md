---
icon: lucide/file-output
---

# Output Data

Every output is triggered by a frequency of the `global` block and written under the output directory, set by
`io_config`:

```yaml linenums="1"
io_tree:
  - io_config:
     dir_name: "RotatingDrumPeriodicDir"   # default: ExaDEMOutputDir
```

## Log

Every `simulation_log_frequency` steps, a log line prints the step, the physical time, the number of particles, the
maximum overlap `|dn|`, the average numbers of active and total interactions, the average translational and
rotational kinetic energies, the volume, the mass and the throughput:

```text
     Step     Time          Particles  Mv/Ext/Imb.       |dn|  avg. act. I     avg. I   avg. Ec   avg. Erot     Volume       Mass  Throughput
        0  0.000000e+00           250               0.000e+00        0.000      5.400  1.621e-04  0.000e+00  2.500e+02  2.618e+00  0.0000e+00
       10  1.000000e-03           250               3.369e-05        3.032      5.400  3.268e-05  5.499e-05  2.500e+02  2.618e+00  5.2526e+04
```

## ParaView files

Every `simulation_paraview_frequency` steps, the particles (and the drivers, and the contact network if
`enable_contact_network` is true) are written in `<dir_name>/ParaviewOutputFiles/`. To display spheres in ParaView:

- use the "Point Gaussian" representation and adjust the radius (one particle size), or
- select "Use Scale Array" with `radius` as "Gaussian Scale Array", unselect "Use Scale Transfer Function" and set
  "Gaussian Radius" to 1.

For polyhedra, see [ParaView](../../User/PostProcessing/paraview.md).

## Checkpoint files

Every `simulation_dump_frequency` steps, the particles, the interactions and the drivers are written in
`<dir_name>/CheckpointFiles/` to restart the simulation, see
[Checkpoint / Restart](../../User/IO/checkpoint_restart.md).
