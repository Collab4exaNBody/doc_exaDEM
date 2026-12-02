---
icon: material/content-save-cog-outline
---

# Entrées / sorties des drivers

## Reprise

Les drivers sont sauvegardés automatiquement avec les points de reprise des particules, tous les
`simulation_dump_frequency` pas : leur état est écrit dans `<dir_name>/CheckpointFiles/drivers_%010d.msp` (opérateur
`dump_drivers`), sous la forme d'une liste `drivers:`. Pour un driver `RShape`, un fichier `.shp` décrivant sa
géométrie est également écrit dans `CheckpointFiles/`.

Pour reprendre un calcul comportant des drivers, utilisez [l'opérateur `restart`](../IO/checkpoint_restart.md#restart) :
il relit automatiquement `drivers_%010d.msp` (au moyen de `read_drivers`), sans qu'il soit nécessaire de modifier
`includes:`. Les opérateurs `dump_drivers` et `read_drivers` sont décrits dans
[Format des drivers](../IO/checkpoint_restart.md#format-des-drivers).

!!! note "Anciens fichiers de drivers"

    Un fichier à l'ancien format, `driver_%010d.msp` (opérateur `write_op_drivers`), est également écrit. Il contient
    un extrait `setup_drivers:`/`register_*:` destiné à être ajouté dans une liste `includes:` de premier niveau, pour
    une reprise manuelle sans l'opérateur `restart`. Vous ne devriez pas en avoir besoin : préférez la combinaison
    `dump_drivers` / `restart`.

    ```yaml linenums="1"
    grid_flavor: grid_flavor_dem
    includes:
      - config_spheres.msp
      - ExaDEMOutputDir/CheckpointFiles/driver_0000040000.msp
    global:
      simulation_dump_frequency: 10000
    ```

## ParaView

Les drivers `RShape` sont aussi écrits à chaque sortie ParaView (`simulation_paraview_frequency`), dans leur position
et leur orientation courantes, sous le nom `<dir_name>/ParaviewOutputFiles/shape_name_iteration.vtk`.

## `print_drivers`

Affiche un récapitulatif des drivers. Cet opérateur est appelé par défaut à l'initialisation de la simulation.

```yaml
- print_drivers
```

```text
==================== Driver Configurations =======================
===== Summary
Drivers Stats
Number of drivers: 3
Number of Cylinders: 1
Number of Surfaces: 0
Number of Balls: 0
Number of Stl_meshs: 2
Number of Undefined Drivers: 0
===== List Of Drivers
Driver [0]:
Driver Type: RSHAPE
Name   : base
Center : 0,0,-20
Vel    : 0,0,0
AngVel : 0,0,0
Quat   : 1 0 0 0
Number of faces    : 52
Number of edges    : 150
Number of vertices : 100
Driver [1]:
Driver Type: Cylinder
Radius: 25
Axis  : 1,1,0
Center: 0,0,0
Vel   : 0,0,0
AngVel: 0,0,0
Driver [2]:
Driver Type: RSHAPE
Name   : palefine
Center : 0,0,1.5
Vel    : 0,0,-0.0174
AngVel : 0,0,-0.004
Quat   : 1 0 0 0
Number of faces    : 25952
Number of edges    : 77856
Number of vertices : 31647
=================================================================
```
