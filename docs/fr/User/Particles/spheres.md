---
icon: lucide/circle
---

# Sphères

Cette page décrit les informations utilisées pour construire des simulations avec des particules sphériques. La classe
`exaDEM::Interaction` et les formes sont décrites sur la page [Polyèdres](polyhedra.md).

## Interactions

La classe `exaDEM::Interaction` modélise les interactions entre sphères, et entre sphères et
[drivers](../Drivers/index.md). Elle identifie les deux éléments dans la grille de données et le type d'interaction
entre eux. Par cohérence, sphères et polyèdres utilisent la même structure d'interaction, et le champ `type` a les mêmes
valeurs.

**Attributs**

- $id_i$ et $id_j$ : identifiants des deux sphères ;
- $cell_i$ et $cell_j$ : indices des cellules contenant les sphères ;
- $p_i$ et $p_j$ : positions des sphères dans leurs cellules ;
- $sub_i$ et $sub_j$ : indice du sommet, de l'arête ou de la face impliqué dans l'interaction ;
- `type` : type d'interaction (voir le glossaire ci-dessous) ;
- `friction` et `moment` : stockage utilisé par la loi de contact.

!!! note

    Quand l'interaction concerne une sphère et un driver, la particule $j$ localise le driver : $cell_j$ est l'indice
    du driver. Si le driver a une forme (`RShapeDriver`), $sub_j$ stocke l'indice du sommet, de l'arête ou de la face.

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

Les interactions sont le niveau de granularité de la parallélisation intra-nœud, sur `CPU` et `GPU`. Elles sont
construites par `nbh_sphere` et traitées par les opérateurs `contact_[*]_sphere_[*]`.

## `randomize_radius`

Modifie aléatoirement le rayon des sphères et met à jour leurs propriétés physiques. Pour chaque particule, un nouveau
rayon est tiré selon une loi gaussienne centrée sur le rayon courant, dont la largeur est fixée par
`relative_deviation` ; la variation est bornée pour éviter des valeurs irréalistes. La masse et l'inertie sont ensuite
mises à jour à densité constante.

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
