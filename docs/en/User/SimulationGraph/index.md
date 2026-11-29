---
icon: material/graph-outline
---

# Simulation Graph

`exaDEM` is based on the operator execution system of exaNBody: the default configuration
(`data/config/main-config.msp` and the files it includes) defines a complete DEM simulation, and a deck only fills or
overrides some of its blocks (see [Configuration files](../../Beginner/GettingStarted/configuration_files.md)).

<figure markdown="span">
  ![exaDEM graph](../../images/ExaDEMGraph.png){ width="900" }
  <figcaption>Main operators of exaDEM 1.2.2. Violet: polyhedra variant only. Blue: numerical scheme.</figcaption>
</figure>

## Main blocks

<div class="center-table" markdown>

| Block | Role | Filled by the deck |
| :--- | :--- | :---: |
| `global` | global parameters, see [Global control](../../Beginner/StarterPack/1_global.md) | partially |
| `io_tree` | output directories (`io_config`) | optional |
| `drivers` | `init_drivers`, `setup_drivers`, `backup_drivers` | `setup_drivers` |
| `domain` | simulation box and grid | yes |
| `particle_regions` | spatial regions | optional |
| `input_data` | particle creation and initialization | yes |
| `first_iteration` | first force computation, `dt_critical`, first log and ParaView output | no |
| `compute_loop` | the time loop: `start_iteration`, `numerical_scheme`, `end_iteration` | no |
| `compute_force` | forces and moments, called by the numerical scheme | yes |
| `analyses` | analyses run every `simulation_analyses_frequency` steps | optional |
| `add_generated_particles` | particle generator run every `simulation_generator_frequency` steps | optional |
| `driver_motion_policy` | changes of driver motion types | optional |
| `simulation_epilog` | final state | no |

</div>

## Particle variants

The particle configuration file must be included at the top of the deck:

=== "Spheres"

    ```yaml linenums="1" title="config_spheres.msp"
    --8<-- "docs/files/config_spheres.msp"
    ```

=== "Polyhedra"

    ```yaml linenums="1" title="config_polyhedra.msp"
    --8<-- "docs/files/config_polyhedra.msp"
    ```

`config_fragmentation.msp` replaces `config_polyhedra.msp` for [fragmentation](../Fragmentation/index.md), and
`config_barostat.msp` is added after it for the [barostat](../Barostat/index.md).

## Default configuration

??? note "main-config.msp"

    ```yaml linenums="1"
    --8<-- "docs/files/main-config.msp"
    ```

??? note "config_globals.msp"

    ```yaml linenums="1"
    --8<-- "docs/files/config_globals.msp"
    ```
