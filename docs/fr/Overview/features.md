---
icon: material/feature-search
---

# **Principales fonctionnalités**

<div class="grid cards" markdown>

-   :simple-yaml:{ .lg .middle } __Entrées en YAML__

    ---

    Toute la simulation — mise en données, boucle en temps, sorties — est un graphe d'opérateurs décrit en YAML
    (fichiers `.msp`). Un jeu de données ne surcharge que les blocs dont il a besoin dans la configuration par défaut.

    [:octicons-arrow-right-24: Bases du YAML](../Beginner/GettingStarted/yaml_basics.md)

-   :fontawesome-solid-microchip:{ .lg .middle } __MPI x OpenMP x GPU__

    ---

    Décomposition de domaine MPI avec équilibrage de charge RCB, threads OpenMP, et noyaux CUDA écrits une seule fois
    pour CPU et GPU.

    [:octicons-arrow-right-24: Exécution](../BuildInstall/running.md)

-   :material-shape-outline:{ .lg .middle } __Sphères et polyèdres__

    ---

    Sphères, ou sphéro-polyèdres lus dans des fichiers de formes Rockable (`.shp`), y compris non convexes, avec des
    formes cube, sphère et grain de riz intégrées.

    [:octicons-arrow-right-24: Particules](../User/Particles/index.md)

-   :material-function-variant:{ .lg .middle } __Lois de contact__

    ---

    - `hooke` : force normale linéaire, frottement de Coulomb, résistance au roulement
    - `hertz` : force normale non linéaire à partir du module d'Young et du coefficient de Poisson (sphères)
    - lois de cohésion `cohesive` et `dmt` (Van der Waals)
    - paramètres mono- ou multi-matériaux, choisis par groupe de particules

    [:octicons-arrow-right-24: Champ de forces](../User/ForceField/index.md)

-   :material-cylinder:{ .lg .middle } __Drivers__

    ---

    Cylindres, parois, boules et maillages (`.stl`, `.shp`) utilisés comme frontières ou obstacles, avec des
    mouvements fixes, linéaires, en compression, tabulés, vibrants, pendulaires ou définis par une expression.

    [:octicons-arrow-right-24: Drivers](../User/Drivers/index.md)

-   :material-puzzle-outline:{ .lg .middle } __Fragmentation__

    ---

    Grains constitués de fragments collés, avec un critère énergétique de rupture des interfaces.

    [:octicons-arrow-right-24: Fragmentation](../User/Fragmentation/index.md)

-   :material-arrow-collapse-all:{ .lg .middle } __Barostat__

    ---

    Cellule périodique pilotée en contrainte, pour des compressions sans paroi.

    [:octicons-arrow-right-24: Barostat](../User/Barostat/index.md)

-   :material-chart-scatter-plot:{ .lg .middle } __Sorties et analyses__

    ---

    Fichiers ParaView des particules, OBB, drivers et réseaux de contacts, tenseurs des contraintes, projections sur
    une grille cartésienne, compteurs, barycentres, sorties des interactions.

    [:octicons-arrow-right-24: Post-traitement](../User/PostProcessing/index.md)

-   :material-content-save-outline:{ .lg .middle } __Reprise__

    ---

    Fichiers de reprise MPI-IO des particules, des interactions et des drivers, un opérateur `restart` unique, et des
    outils de conversion en texte, XYZ et Rockable.

    [:octicons-arrow-right-24: Entrées / sorties](../User/IO/index.md)

</div>

## **Fonctionnalités par plateforme**

Le tableau ci-dessous donne les fonctionnalités d'`exaDEM` par plateforme (`CPU` ou `GPU`) et par type de particule. Il
est indicatif et peut évoluer avec les prochaines versions.

<div class="center-table" markdown>

| Fonctionnalité | Sphère (CPU) | Sphère (GPU) | Polyèdre (CPU) | Polyèdre (GPU) |
| :--- | :---: | :---: | :---: | :---: |
| Plugin des champs | ✔ | ✔ | ✔ | ✔ |
| Fichiers d'E/S | ✔ | ✘ | ✔ | ✘ |
| Fichiers ParaView | ✔ | ✘ | ✔ | ✘ |
| Migration des particules (MPI) | ✔ | ✘ | ✔ | ✘ |
| Équilibrage de charge (RCB) | ✔ | ✘ | ✔ | ✘ |
| Plugin du schéma numérique | ✔ | ✔ | ✔ | ✔ |
| Régions | ✔ | ✔ | ✔ | ✔ |
| Générateurs de particules | ✔ | ✘ | ✔ | ✘ |
| Loi de contact | ✔ | ✔ | ✔ | ✔ |
| Gravité | ✔ | ✔ | ✔ | ✔ |
| Traînée quadratique | ✔ | ✔ | ✔ | ✔ |
| Driver cylindre | ✔ | ✔ | ✔ | ✔ |
| Driver paroi / surface | ✔ | ✔ | ✔ | ✔ |
| Driver boule / sphère | ✔ | ✔ | ✔ | ✔ |
| Driver RShape | ✔ | ✔ | ✔ | ✔ |
| Fichier du réseau de contacts | ✔ | ✘ | ✔ | ✘ |
| Fragmentation | ✘ | ✘ | ✔ | ✔ |

</div>

!!! note

    Depuis la version 1.0.1, `exaDEM` réalise des simulations `GPU` avec des polyèdres. Des optimisations sont encore en
    cours pour obtenir de bonnes performances dans toutes les configurations.
