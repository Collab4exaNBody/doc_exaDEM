---
icon: lucide/circle
---

# Sphères

Cette page rassemble les informations nécessaires pour simuler des particules sphériques. La classe
`exaDEM::Interaction` et les formes sont présentées plus en détail sur la page [Polyèdres](polyhedra.md).

## Interactions

La classe `exaDEM::Interaction` modélise les interactions entre sphères, et entre sphères et
[drivers](../Drivers/index.md). Elle repère les deux éléments dans la grille de données et précise la nature de leur
interaction. Par souci de cohérence, sphères et polyèdres partagent la même structure d'interaction, et le champ `type`
y prend les mêmes valeurs.

**Attributs**

- $id_i$ et $id_j$ : identifiants des deux sphères ;
- $cell_i$ et $cell_j$ : indices des cellules contenant les sphères ;
- $p_i$ et $p_j$ : positions des sphères dans leurs cellules ;
- $sub_i$ et $sub_j$ : indice du sommet, de l'arête ou de la face impliqué dans l'interaction ;
- `type` : type d'interaction (voir le glossaire ci-dessous) ;
- `friction` et `moment` : stockage utilisé par la loi de contact.

!!! note

    Lorsque l'interaction concerne une sphère et un driver, la particule $j$ sert à repérer le driver : $cell_j$
    contient alors l'indice du driver. Si ce driver possède une forme (`RShapeDriver`), $sub_j$ contient en outre
    l'indice du sommet, de l'arête ou de la face concerné.

<div class="center-table" markdown>

| Valeur | Type | Description |
| :---: | :--- | :--- |
| 0 | Sphère - Sphère | contact entre deux sphères |
| 4 | Sphère - Cylindre | contact entre une sphère et un cylindre |
| 5 | Sphère - Surface | contact entre une sphère et une surface rigide ou une paroi |
| 6 | Sphère - Boule | contact entre une sphère et une boule |
| 7 | Sphère - Sommet (driver) | contact entre une sphère et un sommet d'un driver RShape |
| 8 | Sphère - Arête (driver) | contact entre une sphère et une arête d'un driver RShape |
| 9 | Sphère - Face (driver) | contact entre une sphère et une face d'un driver RShape |

</div>

Les interactions constituent l'unité de travail de la parallélisation au sein d'un nœud, sur `CPU` comme sur `GPU`.
Elles sont construites par `nbh_sphere` puis traitées par les opérateurs `contact_[*]_sphere_[*]`.

## `randomize_radius`

Modifie aléatoirement le rayon des sphères et met à jour leurs propriétés physiques en conséquence. Pour chaque
particule, un nouveau rayon est tiré selon une loi gaussienne centrée sur le rayon actuel, dont la largeur est fixée
par `relative_deviation` ; la variation est bornée afin d'éviter des valeurs irréalistes. La masse et l'inertie sont
ensuite recalculées à densité constante.

| Paramètre | Type | Défaut | Description |
| :--- | :---: | :---: | :--- |
| `relative_deviation` | `double` | *requis* | écart relatif du rayon, par exemple `0.2` pour environ ±20 % |
| `allow_exceed` | `bool` | `true` | si `false`, le rayon ne peut pas dépasser le rayon initial |
| `region` | `ParticleRegionCSG` | | restreint l'opérateur à une région |
| `particle_regions` | | | régions utilisées pour évaluer `region` |

```yaml linenums="1"
- randomize_radius:
    relative_deviation: 0.2

- randomize_radius:
    relative_deviation: 0.15
    allow_exceed: true
    region: my_region
```
