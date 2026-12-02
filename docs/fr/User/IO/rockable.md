---
icon: material/file-cog-outline
---

# Format Rockable

## `read_conf_rockable`

Lit un fichier de configuration Rockable. Certaines informations sont ignorées, notamment la loi de contact et ses
paramètres.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier à lire |
| `bounds` | domaine de simulation, par exemple `[[0,0,0],[1,1,1]]` ; s'il n'est pas donné, il est calculé à partir des positions des particules |
| `enlarge_bounds` | couche vide ajoutée autour du domaine, 0 par défaut |
| `bounds_mode` | `COMPUTED_BOUNDS` (défaut : bornes calculées à partir des particules et des formes) ou `DOMAIN` (bornes du bloc `domain`) |
| `region` | ne garde que les particules d'une région |

```yaml linenums="1"
input_data:
  - read_conf_rockable:
     filename: input_file/518_poly.conf

# ou
input_data:
  - read_conf_rockable:
     filename: input_a10.txt
     bounds_mode: DOMAIN
     region: AREA
```

<div class="grid" markdown>

!!! success "Lu"

    `t`, `dt`, `density`, `periodicity`, `nDriven`, `shapeFile`, `precision`, particules, interactions (lues mais non
    utilisées)

!!! failure "Non lu"

    `Interfaces`, `gravity`, `AddOrRemoveInteractions`, `UpdateNL`, `forceLaw`, paramètres de la loi de contact,
    `interVerlet`, `interConf`, `tmax`, `DVerlet`, `dVerlet`, `ParamsInInterfaces`, `dynamicUpdateNL`,
    `ContactPartnership`, `cellMinSizes`, `iconf`, `boxForLinkCellsOpt`

</div>

## `write_conf_rockable`

Écrit un fichier Rockable minimal (particules uniquement), lisible par la visionneuse Rockable `see`. Sans paramètre.

```yaml linenums="1"
iteration_dump_writer:
  - write_conf_rockable
```

!!! note

    Pour convertir un point de reprise `.dump` existant en fichier Rockable, voir plutôt
    [`dump_to_rockable`](dump_tools.md#dump_to_rockable-convexademtorockable).
