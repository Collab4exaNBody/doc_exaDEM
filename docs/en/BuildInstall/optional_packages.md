---
icon: material/puzzle-plus-outline
---

# **Optional packages**

## RSA_MPI

[RSA_MPI](https://github.com/MarcJos/RSA_MPI) generates random packings of non-overlapping spheres with a parallel
RSA algorithm. It provides the `rsa_rnd_rad` and `rsa_vol_frac` operators, see
[External Packages](../User/External/index.md).

=== "cmake"

    ```bash linenums="1"
    export MY_ROOT_DIR=$PWD
    # module load gnu/13.2.0 cuda/12.4 mpi/openmpi/4.1.6 cmake/3.29.6 # Topaze
    git clone https://github.com/MarcJos/RSA_MPI.git
    mkdir ${MY_ROOT_DIR}/build-rsampi && cd ${MY_ROOT_DIR}/build-rsampi
    cmake ${MY_ROOT_DIR}/RSA_MPI/ -DINTERFACE_PYTHON=OFF -DCMAKE_INSTALL_PREFIX=${MY_ROOT_DIR}/install-rsampi
    make install -j 10
    export rsa_mpi_DIR=${MY_ROOT_DIR}/install-rsampi
    cd ${MY_ROOT_DIR}
    rm -r ${MY_ROOT_DIR}/RSA_MPI ${MY_ROOT_DIR}/build-rsampi
    ```

    Then configure exaDEM with:

    ```bash
    cmake ../exaDEM -DUSE_RSA=ON
    ```

=== "spack"

    ```bash linenums="1"
    git clone --depth=2 --branch=v1.1.0 https://github.com/spack/spack.git
    source spack/share/spack/setup-env.sh
    git clone https://github.com/Collab4exaNBody/spack-repos.git
    spack repo add spack-repos
    spack external find openmpi
    spack install rsampi
    ```

    Then configure exaDEM with:

    ```bash
    export rsa_mpi_DIR=`spack location -i rsampi`
    cmake ../exaDEM -DUSE_RSA=ON
    ```

## Rockable

[Rockable](https://github.com/richefeu/rockable) is the DEM code (CNRS) from which exaDEM takes its polyhedral shapes.
Its `see` tool can display the Rockable files written by exaDEM (see [Rockable format](../User/IO/rockable.md)).

```bash linenums="1"
git clone --depth=2 --branch=v1.1.0 https://github.com/spack/spack.git
source spack/share/spack/setup-env.sh
git clone https://github.com/Collab4exaNBody/spack-repos.git
spack repo add spack-repos
spack external find opengl
spack install rockable+see
```

Usage:

```bash
spack load rockable
rockable file.conf -j 10
see conf0
```
