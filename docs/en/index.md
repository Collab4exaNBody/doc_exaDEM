---
icon: lucide/circle-dot
---

# Welcome to the exaDEM online documentation! { style="color: var(--md-primary-fg-color);" }

<div style="background: color-mix(in srgb, var(--md-primary-fg-color) 8%, var(--md-default-bg-color)); border-radius: 12px; padding: 1.5rem 2rem; box-shadow: 0 2px 8px rgba(0,0,0,0.08);">
  <div style="font-size: 1.4rem; font-weight: 700; line-height: 1.3;">
    <span style="color: var(--md-primary-fg-color);">exa</span><span style="color: var(--md-primary-fg-color);">D</span>iscrete
    <span style="color: var(--md-primary-fg-color);">E</span>lement
    <span style="color: var(--md-primary-fg-color);">M</span>ethod
  </div>
  <div style="margin-top: .5rem;">
    A high-performance Discrete Element Method code for spheres and sphero-polyhedra, written in C++ on top of the
    exaNBody framework and the onika runtime, with hybrid MPI + OpenMP parallelism on CPU and CUDA acceleration on
    GPU.
  </div>
</div>

<figure markdown="span">
  ![Mixer simulation](images/mixer_low.gif){ width="800" }
</figure>

<div class="grid cards" markdown>

-   :material-feature-search-outline:{ .lg .middle } __Features__

    ---

    - Spheres and sphero-polyhedra (Rockable shapes), on CPU and GPU
    - Hooke, Hertz, cohesive and DMT contact laws, multi-material parameters
    - Drivers: cylinders, walls, balls, STL / shape meshes, with many motion types
    - Fragmentation of bonded grains, stress-controlled periodic cell (barostat)
    - ParaView outputs, contact network, stress tensor, checkpoint / restart

    [:octicons-arrow-right-24: All features](Overview/features.md)

-   :octicons-mark-github-16:{ .lg .middle } __Access to the code__

    ---

    - [:material-code-braces: GitHub repository](https://github.com/Collab4exaNBody/exaDEM) to access the code and fork it.
    - [:octicons-issue-opened-16: Open an issue](https://github.com/Collab4exaNBody/exaDEM/issues) to report bugs.
    - [:octicons-git-pull-request-16: Create a pull request](https://github.com/Collab4exaNBody/exaDEM/pulls) to propose developments.

-   :material-rocket-launch-outline:{ .lg .middle } __Get started__

    ---

    - [Build & Install](BuildInstall/index.md) onika, exaNBody and exaDEM (CMake or Spack)
    - Write a first input deck with the [Beginner Guide](Beginner/index.md)
    - Run the [examples and tutorials](Tutorials/index.md)

-   :material-scale-balance:{ .lg .middle } __Open Source, Apache 2.0__

    ---

    exaDEM is distributed under the Apache License 2.0.

    [:octicons-arrow-right-24: License](About/index.md#license)

-   :fontawesome-solid-people-carry:{ .lg .middle } __Team__

    ---

    exaDEM is developed at CEA within the [Collab4exaNBody](https://github.com/Collab4exaNBody) collaboration.

    [:octicons-arrow-right-24: Contributors](About/index.md#contributors)

-   :fontawesome-solid-file-pdf:{ .lg .middle } __Previous documentation__

    ---

    PDF version of the former (Sphinx) documentation, without the animations:

    - [exaDEM 1.2.2 (37 MB)](_static/exadem-1-2-2.pdf)

    To cite exaDEM, see [References](References/index.md#citing-exadem).

</div>
