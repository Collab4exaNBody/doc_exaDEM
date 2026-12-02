---
icon: lucide/hexagon
---

# Exemples avec des polyèdres

Les exemples avec des polyèdres se trouvent dans `example/polyhedra/`. Les temps de calcul sont donnés à titre indicatif.

## Exemple 1 : fréquence de génération de polyèdres

Tous les 45 000 pas, 100 nouveaux polyèdres sont générés et tombent dans un domaine initialement vide. L'exemple
montre comment générer un réseau de polyèdres dans une zone restreinte, puis initialiser les champs des polyèdres
ainsi créés à l'aide d'une série d'opérateurs.

- `example/polyhedra/generator/generator.msp` : 100, puis 200 et 300 octaèdres, 10 000 pas, 9,7 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/generator_start.png){ width="250" } | ![](../../en/images/generator_end.png){ width="250" } |

## Exemple 2 : octaèdres dans un tambour tournant

125 octaèdres tombent dans un tambour tournant. Le deuxième cas réunit 27 000 octaèdres (en jaune) et 27 000
hexapodes (en bleu).

- `example/polyhedra/rotating_drum/rotating-drum-mini.msp` : 125 octaèdres, 10 000 pas, 1 s sur 8 cœurs
- `example/polyhedra/rotating_drum/rotating-drum-mixte.msp` : 27 000 octaèdres et 27 000 hexapodes
    - 100 000 pas : 41 min 36 s sur 8 cœurs ; 6 min 31 s sur une A100 avec `rcut_inc = 0.4`
    - 200 000 pas : 11 min 24 s sur une A100 avec `rcut_inc = 0.4` (la phase de chute est coûteuse : les particules
      changent rapidement de cellule, et les listes de voisins sont reconstruites sur le CPU)
    - les images correspondent à 1 000 000 de pas
- `example/polyhedra/rotating_drum/rotating-drum.msp` : 5 520 octaèdres, 150 000 pas, 2 min 19 s sur 8 cœurs
- `example/polyhedra/rotating_drum/rotating-drum-mixte-mini.msp` : 125 octaèdres et 125 hexapodes, 20 000 pas,
  2,5 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/octahedra_rotating_drum_start.png){ width="250" } | ![](../../en/images/octahedra_rotating_drum_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/rotating_drum_mixte_start.png){ width="250" } | ![](../../en/images/ExaDEM/rotating_drum_mixte_end.png){ width="250" } |

## Exemple 3 : hexapodes dans une boule

64 hexapodes tombent par gravité à l'intérieur d'une grande sphère de rayon 20 centrée en (2, 2, 0). Dans leur chute,
ils rencontrent deux obstacles sphériques : une petite boule jaune de rayon 3 centrée en (2, 2, -5), et une grande
boule orange de rayon 7 centrée en (2, 2, -20), qui traverse la paroi de la sphère bleue. L'exemple illustre les
interactions avec plusieurs boules, et montre que les drivers peuvent servir aussi bien de parois que d'obstacles.

- `example/polyhedra/balls/balls.msp` : 64 hexapodes, 150 000 pas, 14,3 s sur 8 cœurs (une version à 25 000 pas
  prend 2,7 s)

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/polyhedra_ball_start.png){ width="250" } | ![](../../en/images/ExaDEM/polyhedra_ball_end.png){ width="250" } |

## Exemple 4 : polyèdres avec un driver RShape (boîte)

Des polyèdres (hexapodes, octaèdres, ou un mélange des deux) tombent par gravité dans une boîte ouverte, définie par
un maillage STL, jusqu'à la remplir.

- `example/polyhedra/stl_mesh/stl_mesh_box_hexapod.msp` : 7 344 hexapodes, 50 000 pas, 2 min 19 s sur 8 cœurs
- `example/polyhedra/stl_mesh/stl_mesh_box_octahedron.msp` : 2 430 octaèdres, 50 000 pas, 1 min 6 s sur 8 cœurs
- `example/polyhedra/stl_mesh/stl_mesh_box_mixte.msp` : 5 760 octaèdres et 5 760 hexapodes, 100 000 pas,
  8 min 36 s sur 8 cœurs, 2 min 34 s sur une A100 (`rcut_inc = 0.2`, `cell_size = 6`, `grid_dims = [3,3,10]`)

Ces exemples ont des versions minimales (`_mini.msp`).

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/stl_hexa_start.png){ width="250" } | ![](../../en/images/ExaDEM/stl_hexa_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/stl_octa_start.png){ width="250" } | ![](../../en/images/ExaDEM/stl_octa_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/stl_mixte_start.png){ width="250" } | ![](../../en/images/ExaDEM/stl_mixte_end.png){ width="250" } |

## Exemple 5 : entonnoir

1,3 million d'hexapodes tombent par gravité dans un entonnoir, représenté par un maillage de faces (driver RShape).

- `example/polyhedra/funnel/funnel.msp`

!!! warning "Attention"

    Cet exemple est prévu pour un supercalculateur ou des GPU récents : ne le lancez pas sur un ordinateur portable.

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/funnel_half_start.png){ width="250" } | ![](../../en/images/ExaDEM/funnel_half_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/funnel_full_start.png){ width="250" } | ![](../../en/images/ExaDEM/funnel_full_end.png){ width="250" } |

## Exemple 6 : remise à l'échelle des formes

Deux formes, PolyR et Octahedron, sont dupliquées avec une taille doublée (PolyRSize2 et OctahedronSize2, voir
[`read_shape_file`](../User/IO/shapes.md)). Les particules sont générées dans un tambour tournant selon deux méthodes,
FCC et RSA. La simulation compte 1 000 000 de pas, avec $dt = 5\cdot10^{-5}$.

- `example/polyhedra/rescale_shape/scale_2_shapes_fcc.msp` : 2 144 polyèdres (536 de chaque type), 1 h 23 min sur
  12 cœurs
- `example/polyhedra/rescale_shape/scale_2_shapes_rsa.msp` : 3 698 polyèdres, fraction volumique 0,055 par type,
  38 min sur 12 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/rescale_fcc_start.png){ width="250" } | ![](../../en/images/ExaDEM/rescale_fcc_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/rescale_rsa_start.png){ width="250" } | ![](../../en/images/ExaDEM/rescale_rsa_end.png){ width="250" } |

## Exemple 7 : fragmentation d'un grain en deux fragments

Un grain composé de deux fragments (voir [Fragmentation](../User/Fragmentation/index.md)) est projeté à grande vitesse
sur une surface rigide. Dans la première configuration, le grain reste intact, car le critère de rupture, réglé par
`g`, n'est pas atteint. Dans la seconde, une valeur de `g` plus faible entraîne la rupture de l'interface entre les deux
fragments.

- `example/polyhedra/fragmentation/two_fragments_break.msp` : rupture, 1 800 000 pas, 84 s sur 1 cœur
- `example/polyhedra/fragmentation/two_fragments_unbreak.msp` : pas de rupture, 1 800 000 pas, 68 s sur 1 cœur

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/two_fragments_start.png){ width="250" } | ![](../../en/images/two_fragments_end.png){ width="250" } |

## Exemple 8 : impact d'une sphère

Un projectile lancé à grande vitesse percute un mur de particules cubiques, reliées par des liaisons cohésives
(ressorts) entre les sommets de leurs faces. Le mur repose sur une surface à fort coefficient de frottement, qui
l'empêche de glisser, et le domaine est périodique dans la direction du mur.

- `example/polyhedra/basic_shape/impact_with_frag.msp` : 1 601 particules, 300 000 pas, 445 s sur 12 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/impact_with_frag_start.png){ width="250" } | ![](../../en/images/impact_with_frag_end.png){ width="250" } |

<div class="gallery" markdown>

<figure markdown="span">
  ![Vue de face](../../en/images/impact_with_frag_avant.gif)
  <figcaption>Vue de face</figcaption>
</figure>

<figure markdown="span">
  ![Vue arrière](../../en/images/impact_with_frag_arriere.gif)
  <figcaption>Vue arrière</figcaption>
</figure>

</div>

## Exemple 9 : compression tri-périodique

125 dodécaèdres sont comprimés par le [barostat](../User/Barostat/index.md) dans une cellule tri-périodique :
`example/polyhedra/triperiodic_compression/triperiodic_compression.msp`.

<figure markdown="span">
  ![Compression tri-périodique](../../en/images/barostat/triperiodic_compression.gif){ width="400" }
</figure>
