---
icon: material/speedometer
---

# Performances

## Pale - CPU (polyèdres)

- Pale : 25 952 faces, 77 856 arêtes, 28 497 sommets
- 10 000 pas de temps, 1 651 637 polyèdres
- Reprise de la simulation du [tutoriel de la pale](../Tutorials/blade.md), avec des polyèdres 5 fois plus petits
  (voir les images ci-dessous)
- Parallélisation hybride `MPI + OpenMP`
- Machine : CCRT-IRENE, nœuds de deux processeurs Skylake de 24 cœurs à 2,7 GHz, jusqu'à 16 384 cœurs

<div class="gallery" markdown>

![Vue complète](../../en/images/Bench/full.0031.png)

![Tranche](../../en/images/Bench/tranche.0031.png)

</div>

<figure markdown="span">
  ![Performances de la pale](../../en/images/Bench/exadem-blade.png){ width="700" }
</figure>

- Le domaine est découpé en 39 000 cellules réparties entre les processus MPI. Certaines configurations échouent, faute
  d'un nombre suffisant de cellules par processus `MPI`.
- Les meilleurs résultats sont obtenus avec 24 threads `OpenMP` par processus MPI, ce qui correspond au nombre de
  cœurs par socket. Au-delà, les effets NUMA dégradent vraisemblablement les performances.

## Tambour tournant - GPU (polyèdres)

Le cas est défini dans [exaDEM-benchmark](https://github.com/Collab4exaNBody/exaDEM-benchmark/tree/main/rotating-drum-poly).
Il est exécuté sur un GPU A100 avec 32 cœurs CPU. Les résultats indiquent le temps de la boucle en secondes, avec
entre parenthèses la part de la mise à jour des particules et celle du champ de forces.

<div class="center-table" markdown>

| Version | Cas 10k | Cas 80k |
| :--- | :---: | :---: |
| v1.0.1 (06/24) | 28.1 (17.1 / 6.8) | 71.6 (37.8 / 26.0) |
| v1.0.2 (11/24) | 23.3 (17.7 / 4.1) | 48.9 (33.0 / 13.8) |
| master (05/12/24) | 6.38 (2.61 / 2.49) | 17.6 (11.65 / 4.3) |
| v1.1.0 (27/03/25) | 6.99 (2.43 / 2.56) | 17.3 (10.94 / 4.4) |
| v1.1.2 (22/07/25) | 10.4 (1.99 / 5.37) | 16.59 (9.35 / 4.2) |
| v1.1.3 (01/09/25) | 10.77 (1.9 / 5.7) | 16.23 (9.0 / 4.1) |
| v1.1.4 (24/09/25) | 8.36 (3.5 / 2.4) | 18.0 (10.8 / 4.1) |
| v1.1.5 (26/10/25) | 8.44 (3.3 / 2.6) | 18.0 (10.8 / 4.1) |
| v1.2.1 (11/03/26) | 9.44 (4.49 / 2.4) | 17.42 (10.1 / 5.05) |
| v1.2.2 (08/07/26) | 9.74 (4.73 / 2.4) | 18.55 (11.0 / 4.7) |
| master (09/11/26) | 19.14 (11.45 / 4.02) | 105.6 (85.44 / 14.43) |
| main (12/11/26, correction de la grille d'interactions) | 6.11 (2.31 / 2.5) | 16.2 (9.7 / 4.46) |

</div>

## Tambour tournant - CPU (sphères)

Ce cas a été présenté en 2023 dans l'article *ExaNBody: a HPC framework for N-Body applications*
[[3]](../References/index.md#carrard2024).

!!! note

    Ces performances ne sont plus reproductibles, le code ayant évolué depuis (en mieux, espérons-le) ; elles donnent
    toutefois une idée de celles du premier prototype. Les fichiers d'entrée ne sont plus disponibles non plus : les
    opérateurs et les structures de données ont changé, notamment avec le passage, en OpenMP comme sur GPU, d'une
    parallélisation par particule à une parallélisation par interaction.

Plusieurs répartitions OpenMP / MPI (nombre de cœurs ou de threads par processus MPI) ont été testées afin
d'équilibrer les différents niveaux de parallélisme. Les deux simulations ont été instrumentées sur 1 000 itérations
représentatives, sur un maximum de 256 nœuds équipés chacun de deux processeurs AMD EPYC Milan 7763 (64 cœurs,
2,45 GHz) et de 256 Go de mémoire.

Il s'agit d'un tambour tournant contenant 100 millions de sphères. Le cas est exigeant : sous l'effet de la gravité,
les particules se déplacent rapidement dans un domaine de densité très hétérogène ; le modèle de force de contact a
une faible intensité arithmétique ; enfin, les informations de frottement propres à chaque paire, mises à jour par le
noyau de calcul, doivent migrer d'un processus MPI à l'autre à chaque redistribution des sous-domaines.

<figure markdown="span">
  ![100M sphères](../../en/images/mpi-dem-example-100M-modified.png){ width="700" }
  <figcaption>Simulation DEM de 100 millions de sphères dans un tambour tournant.</figcaption>
</figure>

<figure markdown="span">
  ![Décomposition de domaine](../../en/images/mpi-dem-example-100M-mpi.png){ width="700" }
  <figcaption>Décomposition de domaine des sphères dans le tambour tournant.</figcaption>
</figure>

<figure markdown="span">
  ![Accélération](../../en/images/drum_dem_100M.png){ width="600" }
  <figcaption>Accélération pour différentes configurations OpenMP / MPI, avec 1, 8 et 128 threads par processus MPI.</figcaption>
</figure>

!!! note

    Les nœuds Milan comptent 128 cœurs répartis sur 8 domaines NUMA, et les effets NUMA pèsent sur les performances
    globales.

<figure markdown="span">
  ![Accélération des opérateurs](../../en/images/drum_dem_100M_comp.png){ width="600" }
  <figcaption>Accélération des opérateurs en fonction du nombre total de cœurs.</figcaption>
</figure>

<figure markdown="span">
  ![Répartition des opérateurs](../../en/images/drum_dem_100M_comp_pourcentage.png){ width="600" }
  <figcaption>Répartition du temps entre les opérateurs à différentes échelles de parallélisation.</figcaption>
</figure>
