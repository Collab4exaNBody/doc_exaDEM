---
icon: material/file-swap-outline
---

# Input / Output

- [**Checkpoint / Restart**](checkpoint_restart.md) — MPI-IO `.dump` files, the `restart` operator, driver files
- [**Dump tools**](dump_tools.md) — inspection and conversion of `.dump` files
- [**Rockable format**](rockable.md) — reading and writing Rockable `.conf` files
- [**XYZ format**](xyz.md) — reading and writing `.xyz` files
- [**Shapes**](shapes.md) — reading polyhedral shapes

## Output tree

`io_config` defines the tree of the output files. Its default values are defined in the default configuration; you
can change them by redefining the `io_tree` block.

| Parameter | Description |
| :--- | :--- |
| `dir_name` | main output directory, default `ExaDEMOutputDir` |
| `log_name` | log file, default `log.txt` |
| `avg_stress_tensor_name` | file of the average stress tensor, default `AvgStressTensor.txt` |
| `interaction_basename` | basename of the interaction files, default `InteractionOutputDir-` |

```yaml linenums="1"
io_tree:
  - io_config:
     dir_name: "ExaDEMOutputDir"
     log_name: "log.txt"
     avg_stress_tensor_name: "AvgStressTensor.txt"
     interaction_basename: "InteractionOutputDir-"
```

The main subdirectories of `dir_name` are:

| Directory | Content |
| :--- | :--- |
| `CheckpointFiles/` | checkpoint files (`exadem_%010d.dump`), drivers, shapes |
| `ParaviewOutputFiles/` | ParaView files |
| `ExaDEMAnalyses/` | outputs of the `analyses` batch |
