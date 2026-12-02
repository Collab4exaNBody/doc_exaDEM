---
icon: lucide/circle-dot
---

# Bienvenue dans la documentation en ligne d'exaDEM ! { style="color: var(--md-primary-fg-color);" }

<div style="background: color-mix(in srgb, var(--md-primary-fg-color) 8%, var(--md-default-bg-color)); border-radius: 12px; padding: 1.5rem 2rem; box-shadow: 0 2px 8px rgba(0,0,0,0.08);">
  <div style="font-size: 1.4rem; font-weight: 700; line-height: 1.3;">
    <span style="color: var(--md-primary-fg-color);">exa</span><span style="color: var(--md-primary-fg-color);">D</span>iscrete
    <span style="color: var(--md-primary-fg-color);">E</span>lement
    <span style="color: var(--md-primary-fg-color);">M</span>ethod
  </div>
  <div style="margin-top: .5rem;">
    Un code de calcul haute performance fondé sur la méthode des éléments discrets, pour des sphères comme pour des
    sphéro-polyèdres. Écrit en C++ sur le framework exaNBody et le runtime onika, il combine un parallélisme hybride
    MPI + OpenMP sur CPU et une accélération CUDA sur GPU.
  </div>
</div>

<figure markdown="span">
  ![Simulation d'un mélangeur](../en/images/mixer_low.gif){ width="800" }
</figure>

<div class="grid cards" markdown>

-   :material-feature-search-outline:{ .lg .middle } __Fonctionnalités__

    ---

    - Sphères et sphéro-polyèdres (formes Rockable), sur CPU et GPU
    - Lois de contact de Hooke, Hertz, cohésive et DMT, paramètres multi-matériaux
    - Drivers : cylindres, parois, boules, maillages STL / shape, avec de nombreux types de mouvement
    - Fragmentation de grains composés de fragments collés, cellule périodique pilotée en contrainte (barostat)
    - Sorties ParaView, réseau de contacts, tenseur des contraintes, reprise de calcul

    [:octicons-arrow-right-24: Toutes les fonctionnalités](Overview/features.md)

-   :octicons-mark-github-16:{ .lg .middle } __Accès au code__

    ---

    - [:material-code-braces: Dépôt GitHub](https://github.com/Collab4exaNBody/exaDEM) pour consulter le code ou en créer un fork.
    - [:octicons-issue-opened-16: Ouvrir une issue](https://github.com/Collab4exaNBody/exaDEM/issues) pour signaler un bug.
    - [:octicons-git-pull-request-16: Créer une pull request](https://github.com/Collab4exaNBody/exaDEM/pulls) pour proposer une contribution.

-   :material-rocket-launch-outline:{ .lg .middle } __Démarrer__

    ---

    - [Compiler et installer](BuildInstall/index.md) onika, exaNBody et exaDEM (CMake ou Spack)
    - Écrire son premier jeu de données avec le [Guide débutant](Beginner/index.md)
    - Lancer les [exemples et tutoriels](Tutorials/index.md)

-   :material-scale-balance:{ .lg .middle } __Open source, Apache 2.0__

    ---

    exaDEM est distribué sous licence Apache 2.0.

    [:octicons-arrow-right-24: Licence](About/index.md#licence)

-   :fontawesome-solid-people-carry:{ .lg .middle } __Équipe__

    ---

    exaDEM est développé au CEA dans le cadre de la collaboration [Collab4exaNBody](https://github.com/Collab4exaNBody).

    [:octicons-arrow-right-24: Contributeurs](About/index.md#contributeurs)

-   :fontawesome-solid-file-pdf:{ .lg .middle } __Documentation précédente__

    ---

    Version PDF de l'ancienne documentation (Sphinx, en anglais), sans les animations :

    - [exaDEM 1.2.2 (37 Mo)](../en/_static/exadem-1-2-2.pdf)

    Pour citer exaDEM, voir [Références](References/index.md#citer-exadem).

</div>
