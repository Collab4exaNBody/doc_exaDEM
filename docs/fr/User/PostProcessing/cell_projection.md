---
icon: material/grid
---

# Projection sur une grille cartésienne

`quantities_cell_projection` projette la somme d'un ou de plusieurs champs sur une grille cartésienne calquée sur les
cellules de la grille DEM. Cette grille peut ensuite être écrite au format ParaView avec `write_grid_vtklegacy`.

| Paramètre | Type | Défaut | Description |
| :--- | :---: | :---: | :--- |
| `fields` | `liste de string` | | expressions régulières choisissant les champs à projeter, par exemple `[vx, ay, stress]` |
| `grid_subdiv` | `double` | `1` | nombre de subdivisions de chaque cellule (1 : pas de subdivision) |
| `splat_size` | `int ≥ 1` | `1.0` | facteur de lissage qui règle l'influence spatiale de chaque valeur projetée |

Le plus simple consiste à définir `simulation_analyses_frequency` et à ajouter l'opérateur au batch `analyses` (voir
`example/polyhedra/analyses/particle_cell_projection.msp`) :

```yaml linenums="1"
global:
  simulation_analyses_frequency: 1000

analyses:
  - timestep_paraview_file: "ParaviewOutputFiles/quantities_%010d.vtk"
  - message: { mesg: "Write ", endl: false }
  - print_dump_file:
      rebind: { mesg: filename }
      body:
      - message: { endl: true }
  - resize_grid_cell_values
  - quantities_cell_projection:
     splat_size: 0.99
     grid_subdiv: 2
     fields: [count, vnorm, vx, vy, vz, stress]
  - write_grid_vtklegacy
```

À gauche : vitesse relative (surface) ; au centre : glyphes de la grille (flèches) ; à droite : zoom sur les octaèdres.

<figure markdown="span">
  ![Projection sur la grille](../../../en/images/Analyses/quantities_cell_projection.gif){ width="900" }
</figure>

## Projections prédéfinies

`data/config/config_cell_projection.msp` fournit des projections prêtes à l'emploi :

| Bloc | Description | Sortie |
| :--- | :--- | :--- |
| `all_cell_proj` | tous les champs disponibles | `ParaviewOutputFiles/quantities_XXX.vtk` |
| `vnorm_cell_proj` | somme des normes des vitesses par cellule | `ParaviewOutputFiles/vnorm_XXX.vtk` |
| `velocity_cell_proj` | norme et composantes de la vitesse | `ParaviewOutputFiles/velocity_proj_XXX.vtk` |
| `stress_cell_proj` | contrainte | `ParaviewOutputFiles/stress_proj_XXX.vtk` |
| `count_cell_proj` | nombre de particules par cellule | `ParaviewOutputFiles/count_proj_%010d.vtk` |

!!! note

    Ces blocs écrivent également `count`, qui permet de calculer la moyenne des grandeurs projetées. Ils n'utilisent
    pas la subdivision de la grille.

Exemple complet : `example/polyhedra/analyses/particle_cell_projection_count_vnorm_v_stress.msp` :

```yaml linenums="1"
global:
  simulation_analyses_frequency: 1000

analyses:
  - vnorm_cell_proj
  - count_cell_proj
  - stress_cell_proj
  - velocity_cell_proj
```

<figure markdown="span">
  ![Projection sur la grille v2](../../../en/images/Analyses/quantities_cell_projection_v2.gif){ width="700" }
</figure>
