---
icon: material/speedometer
---

# Performance

## Blade - CPU (polyhedra)

- Blade: 25,952 faces, 77,856 edges, 28,497 vertices
- 10,000 time steps, 1,651,637 polyhedra
- The [blade tutorial](../Tutorials/blade.md) simulation with polyhedra 5 times smaller (see the images below)
- Hybrid parallelization `MPI + OpenMP`
- Machine: CCRT-IRENE, nodes of two Skylake processors with 24 cores each at 2.7 GHz, up to 16,384 cores

<div class="gallery" markdown>

![Full](../images/Bench/full.0031.png)

![Slice](../images/Bench/tranche.0031.png)

</div>

<figure markdown="span">
  ![Blade benchmark](../images/Bench/exadem-blade.png){ width="700" }
</figure>

- The domain is split into 39,000 cells distributed among the MPI processes. Some configurations fail because there
  are not enough cells per `MPI` process.
- The best results are obtained with 24 `OpenMP` threads per MPI process, the number of cores per socket. NUMA
  effects likely reduce the performance beyond.

## Rotating drum - GPU (polyhedra)

The case is defined in [exaDEM-benchmark](https://github.com/Collab4exaNBody/exaDEM-benchmark/tree/main/rotating-drum-poly).
It runs on an A100 GPU with 32 cores. Results: loop time (update particles / force field), in seconds.

<div class="center-table" markdown>

| Version | Case 10k | Case 80k |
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
| main (12/11/26, fix of the interaction grid) | 6.11 (2.31 / 2.5) | 16.2 (9.7 / 4.46) |

</div>

## Rotating drum - CPU (spheres)

This benchmark was presented in 2023 in the paper *ExaNBody: a HPC framework for N-Body applications*
[[3]](../References/index.md#carrard2024).

!!! note

    This performance can no longer be reproduced as the code has changed (hopefully for the better), but it shows the
    performance of the first prototype. The input files are no longer available either, since the operators and the
    data structures have changed, notably with the parallelization per interaction instead of per particle with
    OpenMP / GPU.

Different OpenMP / MPI configurations (cores / threads per MPI process) were tested to balance the multi-level
parallelism. Both simulations were instrumented during 1,000 representative iterations, on up to 256 nodes of two
64-core AMD EPYC Milan 7763 processors at 2.45 GHz, with 256 GB of RAM.

The simulation is a rotating drum with 100 million spheres. It is a tough benchmark: particles move quickly in a
heterogeneously dense domain because of gravity, the contact force model has a low arithmetic intensity, and the
pairwise friction information, updated by the kernel, must migrate between MPI processes when the subdomains are
redistributed.

<figure markdown="span">
  ![100M spheres](../images/mpi-dem-example-100M-modified.png){ width="700" }
  <figcaption>DEM simulation of 100 million spheres in a rotating drum.</figcaption>
</figure>

<figure markdown="span">
  ![Domain decomposition](../images/mpi-dem-example-100M-mpi.png){ width="700" }
  <figcaption>Domain decomposition of the spheres in the rotating drum.</figcaption>
</figure>

<figure markdown="span">
  ![Speedup](../images/drum_dem_100M.png){ width="600" }
  <figcaption>Speedup for different OpenMP / MPI configurations, with 1, 8 and 128 threads per MPI process.</figcaption>
</figure>

!!! note

    Milan nodes have 128 cores spread over 8 NUMA nodes, and NUMA effects reduce the overall performance.

<figure markdown="span">
  ![Operator speedup](../images/drum_dem_100M_comp.png){ width="600" }
  <figcaption>Speedup of the operators according to the total number of cores.</figcaption>
</figure>

<figure markdown="span">
  ![Operator ratios](../images/drum_dem_100M_comp_pourcentage.png){ width="600" }
  <figcaption>Time ratios of the operators at different parallelization scales.</figcaption>
</figure>
