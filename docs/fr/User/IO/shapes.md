---
icon: lucide/hexagon
---

# Formes

## `read_shape_file`

Ajoute les formes d'un fichier à la collection de formes. Il peut être appelé autant de fois que nécessaire ; lire deux
fois la même forme crée un doublon (deux formes de même nom arrêtent la simulation). Les formes sont ordonnées selon
l'ordre de lecture : le type 0 est la première forme du premier fichier. Un polydata ParaView est créé pour chaque
forme, utilisé pour afficher les polyèdres.

| Paramètre | Défaut | Description |
| :--- | :---: | :--- |
| `filename` | *requis* | fichier d'entrée |
| `scale_factor` | | remet les formes à l'échelle (OBB, volume, sommets et inertie sont recalculés) ; une valeur par forme, dans l'ordre de lecture, par exemple `[1.2, 1, 5.2]` |
| `rename` | | renomme les formes, par exemple `[Shape1, Shape2, Shape3]` |
| `rescale_minkowski` | `true` | `false` pour garder le rayon de Minkowski quand `scale_factor` est appliqué |
| `verbosity` | `true` | affiche les noms et identifiants des types |
| `vtk` | `true` | écrit un fichier `.vtk` par forme, pour la visualisation |

!!! warning "Attention"

    - Le fichier doit être en ascii.
    - Le lecteur n'est pas protégé contre les fautes de frappe et ignore les valeurs incorrectes.
    - Ne définissez pas de grandes formes « pilotées » comme des parois ou des cylindres avec cet opérateur : la taille
      des cellules et le rayon de coupure des listes de voisins sont déduits des formes. Utilisez les
      [drivers](../Drivers/index.md) : drivers analytiques, ou [drivers RShape](../Drivers/rshape.md) (`.shp` ou `.stl`)
      pour les formes à nombreuses faces.

```yaml linenums="1"
- read_shape_file:
   filename: shapes.shp

- read_shape_file:
   filename: shapes.shp
   rename: [PolyR, Octahedron]

- read_shape_file:
   filename: shapes.shp
   rename:       [ PolyRSize2, OctahedronSize2]
   scale_factor: [        2.0,             2.0]
```

Le format du fichier est décrit dans [Polyèdres](../Particles/polyhedra.md#forme).

!!! note

    Le fichier ParaView n'inclut pas la partie « sphérique » des polyèdres : les faces relient les centres des sommets,
    les arêtes sont des segments (et non des cylindres) et les sommets des points (et non des sphères).

`Octahedron.vtk` dans ParaView :

<figure markdown="span">
  ![Octaèdre](../../../en/images/octahedron.png){ width="400" }
</figure>
