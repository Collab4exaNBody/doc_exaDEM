---
icon: material/file-document-check-outline
---

# Working Example

The complete deck gathers all the blocks of the previous pages. It is split in two files of
`example/spheres/rotating-drum/`: a common part shared by several rotating drum examples:

```yaml linenums="1" title="rotating-drum-common.msp"
--8<-- "docs/files/rotating-drum-common.msp"
```

and the deck itself, which includes it and appends the contact law to `compute_force` with `+compute_force`:

```yaml linenums="1" title="rotating-drum-periodic.msp"
--8<-- "docs/files/rotating-drum-periodic.msp"
```

Run it from the build directory:

```bash linenums="1"
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --omp_num_threads 4
# or a short test run
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --set-global-simulation_end_iteration 100
```

The outputs are written in `RotatingDrumPeriodicDir/`, under the current directory: open
`RotatingDrumPeriodicDir/ParaviewOutputFiles/` in ParaView.

<figure markdown="span">
  ![Rotating drum](../../images/rotating_drum_end.png){ width="400" }
</figure>

More examples are described in [Tutorials](../../Tutorials/index.md).
