---
icon: material/feature-search
---

# **Principales fonctionnalités**

<div class="grid cards" markdown>

-   :simple-yaml:{ .lg .middle } __Entrées en YAML__

    ---

    Toute la simulation — mise en données, boucle en temps, sorties — est décrite en YAML (fichiers `.msp`) sous la
    forme d'un graphe d'opérateurs. Un jeu de données ne redéfinit que les blocs de la configuration par défaut dont il
    a besoin.

    [:octicons-arrow-right-24: Bases du YAML](../Beginner/GettingStarted/yaml_basics.md)

-   :fontawesome-solid-microchip:{ .lg .middle } __MPI x OpenMP x GPU__

    ---

    Décomposition de domaine MPI avec équilibrage de charge RCB, threads OpenMP et noyaux CUDA : un même code source
    sert sur CPU et sur GPU.

    [:octicons-arrow-right-24: Exécution](../BuildInstall/running.md)

-   :material-shape-outline:{ .lg .middle } __Sphères et polyèdres__

    ---

    Sphères, ou sphéro-polyèdres lus dans des fichiers de formes Rockable (`.shp`), éventuellement non convexes. Des
    formes simples (cube, sphère, grain de riz) sont également fournies.

    [:octicons-arrow-right-24: Particules](../User/Particles/index.md)

-   :material-function-variant:{ .lg .middle } __Lois de contact__

    ---

    - `hooke` : force normale linéaire, frottement de Coulomb, résistance au roulement
    - `hertz` : force normale non linéaire, calculée à partir du module d'Young et du coefficient de Poisson (sphères)
    - lois de cohésion `cohesive` et `dmt` (Van der Waals)
    - paramètres mono- ou multi-matériaux, définis par groupe de particules

    [:octicons-arrow-right-24: Champ de forces](../User/ForceField/index.md)

-   :material-cylinder:{ .lg .middle } __Drivers__

    ---

    Cylindres, parois, boules et maillages (`.stl`, `.shp`), utilisés comme parois ou comme obstacles. Ils peuvent
    être fixes ou animés d'un mouvement linéaire, piloté en compression, tabulé, vibratoire, pendulaire ou défini par
    une expression.

    [:octicons-arrow-right-24: Drivers](../User/Drivers/index.md)

-   :material-puzzle-outline:{ .lg .middle } __Fragmentation__

    ---

    Grains constitués de fragments collés entre eux, dont les interfaces se rompent selon un critère énergétique.

    [:octicons-arrow-right-24: Fragmentation](../User/Fragmentation/index.md)

-   :material-arrow-collapse-all:{ .lg .middle } __Barostat__

    ---

    Cellule périodique pilotée en contrainte, pour réaliser des compressions sans paroi.

    [:octicons-arrow-right-24: Barostat](../User/Barostat/index.md)

-   :material-chart-scatter-plot:{ .lg .middle } __Sorties et analyses__

    ---

    Fichiers ParaView (particules, OBB, drivers, réseau de contacts), tenseur des contraintes, projection sur une
    grille cartésienne, compteurs, barycentres, export des interactions.

    [:octicons-arrow-right-24: Post-traitement](../User/PostProcessing/index.md)

-   :material-content-save-outline:{ .lg .middle } __Reprise__

    ---

    Fichiers de reprise MPI-IO pour les particules, les interactions et les drivers, reprise en un seul opérateur
    (`restart`), et outils de conversion aux formats texte, XYZ et Rockable.

    [:octicons-arrow-right-24: Entrées / sorties](../User/IO/index.md)

</div>

## **Fonctionnalités par plateforme**

Le tableau ci-dessous récapitule les fonctionnalités d'`exaDEM` selon la plateforme (`CPU` ou `GPU`) et le type de
particule. Il est donné à titre indicatif et peut évoluer d'une version à l'autre.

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

    Depuis la version 1.0.1, `exaDEM` permet de simuler des polyèdres sur `GPU`. Des optimisations sont en cours pour
    obtenir de bonnes performances dans toutes les configurations.
