---
icon: lucide/circle
---

# Exemples avec des sphères

Les exemples avec des sphères se trouvent dans `example/spheres/`. Les temps de calcul sont donnés à titre indicatif.

## Exemple 1 : tambour tournant

Des sphères sont placées dans un tambour tournant périodique. La simulation montre comment les particules
interagissent, s'entrechoquent et se déplacent sous l'effet de la rotation : ségrégation, convection et mélange des
matériaux granulaires en rotation. Dans un second scénario, sans conditions périodiques, le tambour est fermé à ses
extrémités par deux surfaces rigides.

- `example/spheres/rotating-drum/rotating-drum-periodic.msp` : 5 520 sphères, 20 000 pas, 15,4 s sur 8 cœurs (OpenMP)
- `example/spheres/rotating-drum/rotating-drum-no-periodic.msp` : 27 000 sphères, 20 000 pas, 1 min 13 s sur 8 cœurs
- `example/spheres/rotating-drum/rotating-drum-periodic-cohesion.msp` : 1 200 sphères, 30 000 pas, 8 s sur 12 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/rotating_drum_start.png){ width="300" } | ![](../../en/images/rotating_drum_end.png){ width="300" } |
| ![](../../en/images/ExaDEM/rotating_drum_no_periodic_start.png){ width="300" } | ![](../../en/images/ExaDEM/rotating_drum_no_periodic_end.png){ width="300" } |
| ![](../../en/images/rotating_drum_cohesion_start.png){ width="300" } | ![](../../en/images/rotating_drum_cohesion_end.png){ width="300" } |

Le jeu de données du tambour périodique est décrit bloc par bloc dans le [Kit de démarrage](../Beginner/StarterPack/index.md).

## Exemple 2 : surface rigide

Des sphères tombent sous l'effet de la gravité sur une surface rigide.

- `example/spheres/rigid-surface/rigid_surface.msp` : 7 360 sphères, 10 000 pas, 6,6 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/rigid_surface_start.png){ width="300" } | ![](../../en/images/rigid_surface_end.png){ width="300" } |

??? example "rigid_surface.msp"

    ```yaml linenums="1"
    --8<-- "docs/files/rigid_surface.msp"
    ```

## Exemple 3 : vitesse imposée

Un groupe de particules animées d'une vitesse imposée occupe une zone de l'espace ; d'autres particules tombent dans
cette zone et voient leur trajectoire déviée au contact des premières. L'exemple `impose_velocity_hole` est dû à
P. Lafourcade.

- `example/spheres/impose_velocity/impose_velocity_full.msp` : 55 200 sphères, 10 000 pas, 1 min 40 s sur 8 cœurs
- `example/spheres/impose_velocity/impose_velocity_hole.msp` : 2 865 sphères, 2 000 pas, 1,3 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/impose_velocity_start.png){ width="300" } | ![](../../en/images/impose_velocity_end.png){ width="300" } |
| ![](../../en/images/ExaDEM/impose_vel_hole_start.png){ width="300" } | ![](../../en/images/ExaDEM/impose_vel_hole_end.png){ width="300" } |

## Exemple 4 : paroi mobile

Un amas de sphères est compacté contre une surface rigide par un piston dont la contrainte croît linéairement avec le
temps. Le bloc se déforme, et la contrainte se propage à travers lui.

- `example/spheres/movable-wall/movable_wall.msp` : 736 sphères, 30 000 pas, 4,1 s

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/movable_wall_start.png){ width="300" } | ![](../../en/images/movable_wall_end.png){ width="300" } |

## Exemple 5 : driver RShape (STL)

Des sphères tombent sur un maillage `.stl`, puis dans une boîte. Ce cas illustre l'emploi de maillages comportant de
nombreuses faces, qui permettent d'importer n'importe quelle géométrie issue de la CAO ou d'un logiciel de modélisation.

- `example/spheres/stl-mesh/mesh_stl.msp` : 5 000 sphères, 20 000 pas, 36,4 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/mesh_stl_start.png){ width="300" } | ![](../../en/images/mesh_stl_end.png){ width="300" } |

## Exemple 6 : génération de particules par RSA

287 642 sphères, générées par l'algorithme RSA parallèle [[1]](../References/index.md#josien2024), tombent par
gravité dans un tambour. Un second exemple montre comment attribuer une fraction volumique différente à chaque taille
de particule.

- `example/spheres/rsa/rsa-full.msp`
- `example/spheres/rsa/rsa_vol_frac.msp`

!!! note

    `rsa` est un paquet optionnel, voir [Paquets optionnels](../BuildInstall/optional_packages.md#rsa_mpi).

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/rsa_start.png){ width="300" } | ![](../../en/images/rsa_end.png){ width="300" } |
| ![](../../en/images/rsa_vol_frac_start.png){ width="300" } | ![](../../en/images/rsa_vol_frac_end.png){ width="300" } |

## Exemple 7 : jet

Un champ de vitesse est appliqué aux sphères à partir d'une projection sur une grille cartésienne. Sans prétendre
représenter un cas physique, l'exemple reproduit un effet de geyser : dans une zone cylindrique, la vitesse des
particules est ramenée vers une vitesse donnée. Des champs de vitesse non uniformes permettront à terme de simuler des
écoulements plus complexes.

- `example/spheres/jet/step1.msp` et `step2.msp` (moins de particules que sur les images)

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/jet_half_start.png){ width="250" } | ![](../../en/images/ExaDEM/jet_half_end.png){ width="250" } |
| ![](../../en/images/ExaDEM/jet_full_start.png){ width="250" } | ![](../../en/images/ExaDEM/jet_full_end.png){ width="250" } |

## Exemple 8 : conditions aux limites miroir

Cet exemple teste les conditions aux limites miroir d'exaNBody. Telles quelles, elles n'ont pas de sens physique : à
chaque pas, tous les champs (vitesse, moments, ...) sont recopiés sans traitement dans les cellules fantômes, à
l'exception des positions (symétrie axiale). Combinées à d'autres opérateurs, elles pourraient servir à construire de
nouvelles conditions aux limites (par exemple en annulant les vitesses pour modéliser une surface rigide). Ici,
33 120 sphères tombent par gravité, avec des conditions miroir dans toutes les directions.

- `example/spheres/mirror/mirror.msp` : 33 120 sphères, 5 000 pas, 21,8 s sur 8 cœurs

| Début | Fin |
| :---: | :---: |
| ![](../../en/images/ExaDEM/mirror_start.png){ width="250" } | ![](../../en/images/ExaDEM/mirror_end.png){ width="250" } |
