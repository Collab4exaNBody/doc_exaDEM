---
icon: material/baby-carriage
---

# Tutoriels et exemples

Les exemples correspondent aux jeux de données du répertoire `example` du dépôt exaDEM. Comme les exemples complets
peuvent être longs, beaucoup existent aussi en version minimale (`*_mini.msp`, `*_minimal.msp`), utilisée
principalement par les tests (`ctest`).

## Lancer un exemple

Depuis le répertoire de compilation :

```bash linenums="1"
./exaDEM ../exaDEM/example/spheres/rigid-surface/rigid_surface.msp --omp_num_threads 4                     # calcul complet
./exaDEM ../exaDEM/example/spheres/rigid-surface/rigid_surface.msp --set-global-simulation_end_iteration 100   # quelques pas
```

Les sorties sont écrites sous le répertoire courant, dans le dossier indiqué par `io_config` (`dir_name`) dans chaque
jeu de données, ou à défaut dans `ExaDEMOutputDir`.

## Visualisation dans ParaView

- Sphères : utilisez la représentation « Point Gaussian » et ajustez le rayon (un seul type), ou cochez « Use Scale
  Array » avec `radius` comme « Gaussian Scale Array », décochez « Use Scale Transfer Function » et mettez « Gaussian
  Radius » à 1.
- Polyèdres : voir [ParaView pour les polyèdres](../User/PostProcessing/paraview.md#polyedres),
  [OBB](../User/PostProcessing/paraview.md#obb) et le [réseau de contacts](../User/PostProcessing/contact_network.md).
- Drivers : seuls les maillages disposent de sorties ParaView ; pour les cylindres, surfaces et boules, passez par
  « Sources » → « Geometric Shapes » → « Cylinder » / « Plane » / « Sphere ».

## Contenu

<div class="center-table" markdown>

| Page | Contenu |
| :--- | :--- |
| [Exemples avec des sphères](spheres_examples.md) | tambours tournants, surface rigide, vitesse imposée, paroi mobile, maillage STL, RSA, jet, conditions miroir |
| [Exemples avec des polyèdres](polyhedra_examples.md) | générateur, tambours tournants, boules, boîte STL, entonnoir, formes remises à l'échelle, fragmentation, impact |
| [Démonstrations](showcases.md) | grandes simulations sur portable et sur supercalculateur |
| [Hexapodes dans un tambour tournant](hexapod_drum.md) | tutoriel pas à pas : génération, dépôt, rotation |
| [Pale dans un silo](blade.md) | tutoriel pas à pas avec des maillages STL |
| [Exemples publics](public_examples.md) | exemples du dépôt exadem-public-examples |

</div>

<div class="grid cards" markdown>

-   [__Exemples avec des sphères__](spheres_examples.md)

    ---

    ![tambour tournant](../../en/images/rotating_drum_end.png)

-   [__Exemples avec des polyèdres__](polyhedra_examples.md)

    ---

    ![polyèdres](../../en/images/ExaDEM/stl_mixte_end.png)

-   [__Démonstrations__](showcases.md)

    ---

    ![mélangeur](../../en/images/mixer_low.gif)

-   [__Hexapodes dans un tambour tournant__](hexapod_drum.md)

    ---

    ![hexapodes](../../en/images/ExaDEM/step3-end.png)

-   [__Pale dans un silo__](blade.md)

    ---

    ![pale](../../en/images/blade.gif)

-   [__Exemples publics__](public_examples.md)

    ---

    ![public](../../en/images/ex2_beyblades.gif)

</div>
