---
icon: material/speedometer
---

# Performances

## Pale - CPU (polyèdres)

- Pale : 25 952 faces, 77 856 arêtes, 28 497 sommets
- 10 000 pas de temps, 1 651 637 polyèdres
- La simulation du [tutoriel de la pale](../Tutorials/blade.md) avec des polyèdres 5 fois plus petits (voir les images
  ci-dessous)
- Parallélisation hybride `MPI + OpenMP`
- Machine : CCRT-IRENE, nœuds de deux processeurs Skylake de 24 cœurs à 2,7 GHz, jusqu'à 16 384 cœurs

<div class="gallery" markdown>

![Vue complète](../../en/images/Bench/full.0031.png)

![Tranche](../../en/images/Bench/tranche.0031.png)

</div>

<figure markdown="span">
  ![Performances de la pale](../../en/images/Bench/exadem-blade.png){ width="700" }
</figure>

- Le domaine est découpé en 39 000 cellules réparties entre les processus MPI. Certaines configurations échouent faute
  de cellules en nombre suffisant par processus `MPI`.
- Les meilleurs résultats sont obtenus avec 24 threads `OpenMP` par processus MPI, soit le nombre de cœurs par socket.
  Au-delà, les effets NUMA réduisent probablement les performances.

## Tambour tournant - GPU (polyèdres)

Le cas est défini dans [exaDEM-benchmark](https://github.com/Collab4exaNBody/exaDEM-benchmark/tree/main/rotating-drum-poly).
Il tourne sur un GPU A100 avec 32 cœurs. Résultats : temps de la boucle (mise à jour des particules / champ de forces),
en secondes.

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

    Ces performances ne sont plus reproductibles car le code a changé (en mieux, espérons-le), mais elles montrent les
    performances du premier prototype. Les fichiers d'entrée ne sont plus disponibles non plus, car les opérateurs et
    les structures de données ont changé, notamment avec la parallélisation par interaction plutôt que par particule en
    OpenMP / GPU.

Différentes configurations OpenMP / MPI (cœurs / threads par processus MPI) ont été testées pour équilibrer le
parallélisme à plusieurs niveaux. Les deux simulations ont été instrumentées sur 1 000 itérations représentatives,
sur jusqu'à 256 nœuds de deux processeurs AMD EPYC Milan 7763 de 64 cœurs à 2,45 GHz, avec 256 Go de mémoire.

La simulation est un tambour tournant de 100 millions de sphères. C'est un cas exigeant : les particules se déplacent
vite dans un domaine de densité hétérogène à cause de la gravité, le modèle de force de contact a une faible intensité
arithmétique, et les informations de frottement par paire, mises à jour par le noyau, doivent migrer entre processus
MPI quand les sous-domaines sont redistribués.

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

    Les nœuds Milan ont 128 cœurs répartis sur 8 nœuds NUMA, et les effets NUMA réduisent les performances globales.

<figure markdown="span">
  ![Accélération des opérateurs](../../en/images/drum_dem_100M_comp.png){ width="600" }
  <figcaption>Accélération des opérateurs en fonction du nombre total de cœurs.</figcaption>
</figure>

<figure markdown="span">
  ![Répartition des opérateurs](../../en/images/drum_dem_100M_comp_pourcentage.png){ width="600" }
  <figcaption>Répartition du temps entre les opérateurs à différentes échelles de parallélisation.</figcaption>
</figure>
