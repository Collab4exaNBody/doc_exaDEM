---
icon: material/file-cog-outline
---

# Rockable Format

## `read_conf_rockable`

Reads a Rockable configuration file. Some lines are not processed, such as the contact law and its parameters.

| Parameter | Description |
| :--- | :--- |
| `filename` | file to read |
| `bounds` | simulation domain, e.g. `[[0,0,0],[1,1,1]]`; if not given, computed from the particle positions |
| `enlarge_bounds` | empty layer added around the domain, default 0 |
| `bounds_mode` | `COMPUTED_BOUNDS` (default: bounds computed from the particles and shapes) or `DOMAIN` (bounds of the `domain` block) |
| `region` | keeps only the particles of a region |

```yaml linenums="1"
input_data:
  - read_conf_rockable:
     filename: input_file/518_poly.conf

# or
input_data:
  - read_conf_rockable:
     filename: input_a10.txt
     bounds_mode: DOMAIN
     region: AREA
```

<div class="grid" markdown>

!!! success "Read"

    `t`, `dt`, `density`, `periodicity`, `nDriven`, `shapeFile`, `precision`, particles, interactions (read but not
    used)

!!! failure "Not read"

    `Interfaces`, `gravity`, `AddOrRemoveInteractions`, `UpdateNL`, `forceLaw`, contact law parameters,
    `interVerlet`, `interConf`, `tmax`, `DVerlet`, `dVerlet`, `ParamsInInterfaces`, `dynamicUpdateNL`,
    `ContactPartnership`, `cellMinSizes`, `iconf`, `boxForLinkCellsOpt`

</div>

## `write_conf_rockable`

Writes a minimal Rockable file (particles only) to use the Rockable `see` viewer. No parameter.

```yaml linenums="1"
iteration_dump_writer:
  - write_conf_rockable
```

!!! note

    To convert an existing `.dump` checkpoint to a Rockable file instead, see
    [`dump_to_rockable`](dump_tools.md#dump_to_rockable-convexademtorockable).
