---
icon: lucide/hexagon
---

# R-Shape / Polyèdres

Cette page décrit les notions utilisées pour construire des simulations avec des particules R-shape
(sphéro-polyèdres).

## Présentation

Les polyèdres d'`exaDEM` sont des sphéro-polyèdres : les sommets sont traités comme des sphères et les arêtes comme
des cylindres. `exaDEM` reprend de nombreuses fonctionnalités du code DEM [Rockable](https://github.com/richefeu/rockable)
développé au CNRS ([prise en main](https://richefeu.github.io/rockable/quickStart.html)), en particulier une classe
`Shape`, qui stocke la géométrie d'un polyèdre (sommets, arêtes, faces et rayon de Minkowski), et une classe
d'interaction qui décrit les contacts entre polyèdres. L'approche sphéro-polyèdre représente aussi des particules
complexes non convexes comme les hexapodes.

## Forme

La classe `Shape` stocke les sommets, arêtes et faces d'un polyèdre, ainsi que des données qui accélèrent les calculs,
comme une `OBB` (boîte englobante orientée) par élément. `exaDEM` fournit des opérateurs autour de cette classe, par
exemple pour lire les fichiers `.shp` (le format Rockable) ou exporter une forme en `.vtk` pour la visualisation.

<div class="center-table" markdown>

| Propriété | Attribut | Description |
| :--- | :--- | :--- |
| Sommets | `m_vertices` | liste des sommets |
| Arêtes | `m_edges` | liste des arêtes |
| Faces | `m_faces` | liste des faces |
| Rayon de Minkowski | `m_radius` | rayon des sommets |
| Volume | `m_volume` | volume du polyèdre |
| Coefficient d'inertie | `m_inertia_on_mass` | inertie divisée par la masse |
| Nom | `m_name` | nom de la forme (« undefined » par défaut) |
| OBB | `obb` | boîte englobante orientée du polyèdre |
| OBB des sommets | `m_obb_vertices` | une `OBB` par sommet (grandes formes uniquement) |
| OBB des arêtes | `m_obb_edges` | une `OBB` par arête |
| OBB des faces | `m_obb_faces` | une `OBB` par face |

</div>

!!! note

    Chaque OBB est élargie du rayon de Minkowski de la forme.

!!! warning "Formes de grande taille"

    Toutes les formes sont stockées dans une liste partagée, et le rayon de coupure de la simulation est déduit de la
    plus grande. Un rayon de coupure trop grand dégrade fortement les performances : n'ajoutez pas de très grandes
    formes avec `read_shape_file`, définissez-les plutôt comme [drivers](../Drivers/index.md).

=== "Octaèdre (6 sommets, 12 arêtes, 8 faces)"

    ```text
    <
    name Octahedron
    radius 0.1
    preCompDone y
    nv 6
    0.2310789034541148 -0.2310789034541148 0.0
    0.2310789034541148 0.2310789034541148 0.0
    0.0 0.0 0.32679491924311227
    -0.2310789034541148 -0.2310789034541148 0.0
    -0.2310789034541148 0.2310789034541148 0.0
    0.0 0.0 -0.32679491924311227
    ne 12
    0 1
    2 1
    2 0
    0 3
    2 3
    3 4
    4 2
    4 1
    5 0
    5 1
    5 4
    5 3
    nf 8
    3 0 1 2
    3 2 3 4
    3 1 2 4
    3 0 2 3
    3 0 5 1
    3 0 5 3
    3 3 5 4
    3 4 5 1
    obb.extent 0.33107890345411484 0.33107890345411484 0.4267949192431123
    obb.e1 1.0 0.0 0.0
    obb.e2 0.0 1.0 0.0
    obb.e3 0.0 0.0 1.0
    obb.center 0.0 0.0 0.0
    position 0.0 0.0 0.0
    orientation 1.0 0.0 0.0 0.0
    volume 0.16666666666666666
    I/m 0.04999999999999999 0.04999999999999999 0.04999999999999999
    >
    ```

=== "Sphère (1 sommet)"

    ```text
    <
    name alpha1
    radius 0.5
    preCompDone y
    nv 1
    0 0 0
    ne 0
    nf 0
    obb.extent 0.5 0.5 0.5
    obb.e1 1 0 0
    obb.e2 0 1 0
    obb.e3 0 0 1
    obb.center 0 0 0
    volume 0.523598775598299
    I/m 0.1 0.1 0.1
    >
    ```

    Utiliser une forme sphérique dans une simulation de polyèdres plutôt qu'une simulation de sphères est 2 à 3 fois
    plus lent dans nos tests, à cause de calculs inutiles comme l'application d'une orientation à un unique sommet.

### `read_shape_file`

Lit les formes d'un fichier `.shp` et les ajoute à la liste des formes.

| Paramètre | Description |
| :--- | :--- |
| `filename` | fichier d'entrée (`.shp`) |
| `scale_factor` | remet les formes à l'échelle (optionnel) |
| `rename` | renomme les formes (optionnel) |

```yaml linenums="1"
- read_shape_file:
   filename: shapes.shp
   rename: [PolyR, Octahedron]
- read_shape_file:
   filename: shapes.shp
   rename:       [ PolyRSize2, OctahedronSize2]
   scale_factor: [        2.0,             2.0]
```

Voir [Formes](../IO/shapes.md) pour tous ses paramètres, et l'exemple de
[remise à l'échelle des formes](../../Tutorials/polyhedra_examples.md#exemple-6-remise-a-lechelle-des-formes).

## Formes de base

`exaDEM` fournit des formes de base qui ne nécessitent pas de fichier.

| Opérateur | Paramètres | Description |
| :--- | :--- | :--- |
| `add_sphere` | `name` (défaut `sphere`), `minkowski` | ajoute une sphère à la liste des formes |
| `add_cube` | `length`, `name` (défaut `cube`), `minkowski` | ajoute un cube à la liste des formes |
| `add_rice` | `length`, `name` (défaut `rice`), `minkowski` | ajoute un grain de riz à la liste des formes |

```yaml linenums="1"
- add_sphere:
   name: MySphere
   minkowski: 1.0
- add_cube:
   name: MyCube
   length: 0.5
   minkowski: 0.25
- add_rice:
   name: MyRice
   length: 0.5
   minkowski: 0.025
```

<figure markdown="span">
  ![Grains de riz](../../../en/images/rice_bowl.gif){ width="400" }
</figure>

## Interactions

La classe `exaDEM::Interaction` modélise un contact entre deux polyèdres, ou entre un polyèdre et un driver. Elle
identifie les deux éléments concernés et la nature du contact.

!!! note

    Cette section décrit comment les interactions sont identifiées et stockées. Les lois de contact (`hooke`, `hertz`,
    `cohesive`, `dmt`) et leurs paramètres sont décrits dans [Champ de forces](../ForceField/index.md).

**Attributs**

- $id_i$ et $id_j$ : identifiants des deux polyèdres ;
- $cell_i$ et $cell_j$ : indices des cellules contenant les polyèdres ;
- $p_i$ et $p_j$ : positions des polyèdres dans leurs cellules ;
- $sub_i$ et $sub_j$ : indice du sommet, de l'arête ou de la face de chaque polyèdre impliqué dans l'interaction ;
- `type` : type d'interaction (voir le glossaire ci-dessous) ;
- `friction` et `moment` : stockage utilisé par la loi de contact.

!!! note

    Quand l'interaction concerne un polyèdre et un driver, la particule $j$ localise le driver : $cell_j$ est l'indice
    du driver et, pour les drivers avec une forme (`RShapeDriver`), $sub_j$ stocke l'indice du sommet, de l'arête ou de
    la face.

<div class="center-table" markdown>

| Valeur | Type | Description |
| :---: | :--- | :--- |
| 0 | Sommet - Sommet | deux sommets de deux polyèdres |
| 1 | Sommet - Arête | un sommet et une arête de deux polyèdres |
| 2 | Sommet - Face | un sommet et une face de deux polyèdres |
| 3 | Arête - Arête | deux arêtes de deux polyèdres |
| 4 | Sommet - Cylindre | un sommet d'un polyèdre et un cylindre |
| 5 | Sommet - Surface | un sommet d'un polyèdre et une surface rigide ou une paroi |
| 6 | Sommet - Boule | un sommet d'un polyèdre et une boule |
| 7 | Sommet - Sommet (driver) | un sommet d'un polyèdre et un sommet d'un driver RShape |
| 8 | Sommet - Arête (driver) | un sommet d'un polyèdre et une arête d'un driver RShape |
| 9 | Sommet - Face (driver) | un sommet d'un polyèdre et une face d'un driver RShape |
| 10 | Arête - Arête (driver) | une arête d'un polyèdre et une arête d'un driver RShape |
| 11 | Sommet (driver) - Arête | un sommet d'un driver RShape et une arête d'un polyèdre |
| 12 | Sommet (driver) - Face | un sommet d'un driver RShape et une face d'un polyèdre |
| 13 | Liaison interne | liaison à l'intérieur d'un grain constitué de fragments, voir [Fragmentation](../Fragmentation/index.md) |

</div>

Les interactions sont l'unité de la parallélisation intra-nœud, sur `CPU` et `GPU`. Elles sont construites par
`nbh_polyhedron` et traitées par `contact_polyhedron`.

**Grille d'interactions.** Les interactions sont stockées dans une grille de cellules (un tableau de structures de
tableaux) : chaque cellule contient un `GridExtraDynamicDataStorageT`, essentiellement un vecteur d'`Interaction`
associé à un vecteur d'informations sur les particules. Cette organisation facilite la migration entre processus `MPI`
des interactions qui restent actives d'un pas de temps au suivant. Voir
`src/interaction/include/exaDEM/interaction/grid_cell_interaction.hpp` et le paquet `extra_storage` d'exaNBody.

**Classifier.** Pour rendre les noyaux `GPU` plus efficaces, `exaDEM` trie aussi les interactions par type dans une
structure de tableaux, le `Classifier`, de sorte que chaque lancement de noyau ne traite qu'un type d'interaction, ce
qui réduit la divergence entre threads `GPU`. Les interactions y sont placées (`classify_interactions`) et renvoyées
dans la grille (`unclassify_interactions`) seulement quand les données changent réellement (migration entre cellules,
E/S) ; sinon elles restent classées d'un pas de temps au suivant. Le classifier est la stratégie par défaut pour les
sphères et les polyèdres. Voir [Vues, interactions et classifier](../../Developer/classifier.md).

## Organisation des sommets

Les sommets des polyèdres sont stockés dans une structure de grille séparée, `CellVertexField` (une grille de
`VertexField`), réallouée par l'opérateur `compute_vertices` :

<figure markdown="span">
  ![Organisation des sommets](../../../en/images/structure_vertices.png){ width="700" }
</figure>

### `compute_vertices`

Calcule les sommets de chaque polyèdre.

| Paramètre | Défaut | Description |
| :--- | :---: | :--- |
| `resize_vertex` | `true` | redimensionne le stockage des sommets selon les données courantes |
| `minimize_memory_footprint` | `false` | dimensionne le stockage de chaque cellule au plus grand nombre de sommets de ses formes, utile quand quelques particules ont beaucoup plus de sommets que les autres |

```yaml linenums="1"
compute_new_vertices:
  - compute_vertices:
     resize_vertex: true
compute_fast_vertices:
  - compute_vertices:
     resize_vertex: false
```
