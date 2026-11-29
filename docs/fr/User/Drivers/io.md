---
icon: material/content-save-cog-outline
---

# Entrées / sorties des drivers

## Reprise

Les drivers sont écrits automatiquement avec les points de reprise des particules, tous les
`simulation_dump_frequency` pas : leur état est sauvegardé dans `<dir_name>/CheckpointFiles/drivers_%010d.msp`
(opérateur `dump_drivers`), sous forme d'une liste `drivers:`. Pour un driver `RShape`, un fichier `.shp` contenant sa
géométrie est aussi écrit dans `CheckpointFiles/`.

Pour reprendre avec des drivers, utilisez [l'opérateur `restart`](../IO/checkpoint_restart.md#restart) : il relit
automatiquement `drivers_%010d.msp` (avec `read_drivers`) ; rien n'est à ajouter dans `includes:`. Voir
[Format des drivers](../IO/checkpoint_restart.md#format-des-drivers) pour `dump_drivers` et `read_drivers`.

!!! note "Anciens fichiers de drivers"

    La chaîne de traitement écrit aussi un ancien format, `driver_%010d.msp` (opérateur `write_op_drivers`) : un
    extrait `setup_drivers:`/`register_*:` à ajouter dans une liste `includes:` de premier niveau pour une reprise
    manuelle, sans l'opérateur `restart`. Vous ne devriez pas en avoir besoin : préférez `dump_drivers` / `restart`.

    ```yaml linenums="1"
    grid_flavor: grid_flavor_dem
    includes:
      - config_spheres.msp
      - ExaDEMOutputDir/CheckpointFiles/driver_0000040000.msp
    global:
      simulation_dump_frequency: 10000
    ```

## ParaView

Les drivers `RShape` sont aussi écrits à chaque sortie ParaView (`simulation_paraview_frequency`), translatés et
orientés, dans `<dir_name>/ParaviewOutputFiles/` sous le nom `shape_name_iteration.vtk`.

## `print_drivers`

Affiche un résumé des drivers. Il est appelé par défaut à l'initialisation d'une simulation.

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
