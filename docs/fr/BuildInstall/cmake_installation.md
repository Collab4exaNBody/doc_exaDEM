---
icon: simple/cmake
---

# **Installation CMake**

## Prérequis minimaux

### yaml-cpp

=== "spack"

    ```bash
    spack install yaml-cpp@0.6.3
    spack load yaml-cpp@0.6.3
    ```

=== "apt-get"

    ```bash
    sudo apt install libyaml-cpp-dev
    ```

=== "cmake"

    ```bash linenums="1"
    export CURRENT_HOME=$PWD
    git clone --depth 1 --branch yaml-cpp-0.6.3 https://github.com/jbeder/yaml-cpp.git
    mkdir ${CURRENT_HOME}/build-yaml-cpp && cd ${CURRENT_HOME}/build-yaml-cpp
    cmake ../yaml-cpp/ -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-yaml-cpp \
          -DYAML_BUILD_SHARED_LIBS=ON -DYAML_CPP_BUILD_TESTS=OFF
    make install -j 4
    cd ${CURRENT_HOME}
    export PATH_TO_YAML=$PWD/install-yaml-cpp
    ```

    Les répertoires `yaml-cpp` et `build-yaml-cpp` peuvent ensuite être supprimés. Lors de la compilation d'onika,
    d'exaNBody et d'exaDEM, ajoutez `-DCMAKE_PREFIX_PATH=${PATH_TO_YAML}` aux commandes `cmake`.

### onika et exaNBody

Une implémentation de `MPI` doit être disponible sur la machine. Compilez ensuite `onika` puis `exaNBody` :

=== "Ubuntu CPU"

    ```bash linenums="1"
    export CURRENT_HOME=$PWD
    git clone --branch v1.1.0 https://github.com/Collab4exaNBody/onika.git
    git clone --branch v2.1.0 https://github.com/Collab4exaNBody/exaNBody.git
    mkdir ${CURRENT_HOME}/build-onika && cd ${CURRENT_HOME}/build-onika
    cmake ${CURRENT_HOME}/onika -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-onika \
          -DONIKA_BUILD_CUDA=OFF
    make install -j 10
    export onika_DIR=${CURRENT_HOME}/install-onika
    mkdir ${CURRENT_HOME}/build-exanb && cd ${CURRENT_HOME}/build-exanb
    cmake ${CURRENT_HOME}/exaNBody -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-exanb \
          -DXNB_PARTICLE_TYPE_INT=uint32_t
    make install -j 10
    export exaNBody_DIR=${CURRENT_HOME}/install-exanb
    rm -rf ${CURRENT_HOME}/build-onika ${CURRENT_HOME}/build-exanb
    ```

=== "Ubuntu GPU"

    Dans `-DCMAKE_CUDA_ARCHITECTURES`, remplacez `86` par la *compute capability* de votre `GPU`.

    ```bash linenums="1"
    export CURRENT_HOME=$PWD
    git clone --branch v1.1.0 https://github.com/Collab4exaNBody/onika.git
    git clone --branch v2.1.0 https://github.com/Collab4exaNBody/exaNBody.git
    mkdir ${CURRENT_HOME}/build-onika && cd ${CURRENT_HOME}/build-onika
    cmake ${CURRENT_HOME}/onika -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-onika \
          -DONIKA_BUILD_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=86
    make install -j 10
    export onika_DIR=${CURRENT_HOME}/install-onika
    mkdir ${CURRENT_HOME}/build-exanb && cd ${CURRENT_HOME}/build-exanb
    cmake ${CURRENT_HOME}/exaNBody -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-exanb \
          -DXNB_PARTICLE_TYPE_INT=uint32_t
    make install -j 10
    export exaNBody_DIR=${CURRENT_HOME}/install-exanb
    rm -rf ${CURRENT_HOME}/build-onika ${CURRENT_HOME}/build-exanb
    ```

=== "Topaze GPU (CCRT)"

    Copiez au préalable les dépôts onika et exaNBody sur Topaze. `yaml-cpp` peut être chargé avec
    `module load yaml-cpp/`, en ajoutant `-DCMAKE_PREFIX_PATH=/ccc/products/yaml-cpp-0.6.3/system/default/` aux
    commandes `cmake`.

    ```bash linenums="1"
    module load gnu/13.2.0 cuda/12.4 mpi/openmpi/4.1.6 cmake/3.29.6
    cd $CCCSCRATCHDIR
    export CURRENT_HOME=$PWD
    # copier onika v1.1.0
    # copier exaNBody v2.1.0
    mkdir ${CURRENT_HOME}/build-onika && cd ${CURRENT_HOME}/build-onika
    cmake ${CURRENT_HOME}/onika -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-onika \
          -DONIKA_BUILD_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=80
    make install -j 10
    export onika_DIR=${CURRENT_HOME}/install-onika
    mkdir ${CURRENT_HOME}/build-exanb && cd ${CURRENT_HOME}/build-exanb
    cmake ${CURRENT_HOME}/exaNBody -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=${CURRENT_HOME}/install-exanb \
          -DXNB_PARTICLE_TYPE_INT=uint32_t
    make install -j 10
    export exaNBody_DIR=${CURRENT_HOME}/install-exanb
    rm -rf ${CURRENT_HOME}/build-onika ${CURRENT_HOME}/build-exanb
    ```

### Dépendances optionnelles

- `CUDA` ou `HIP`, à activer lors de la compilation d'onika ;
- `RSA_MPI`, voir [Paquets optionnels](optional_packages.md#rsa_mpi).

## Compiler exaDEM

Une fois `onika_DIR` et `exaNBody_DIR` définis et pointant vers les installations :

```bash linenums="1"
git clone https://github.com/Collab4exaNBody/exaDEM.git
mkdir build-exaDEM && cd build-exaDEM
```

=== "CPU"

    ```bash
    cmake ../exaDEM -DCMAKE_BUILD_TYPE=Release
    make -j 4
    source bin/setup-env.sh
    ```

=== "GPU (A100)"

    `exaDEM` n'a pas d'option `cmake` spécifique au GPU : le support GPU est hérité d'onika et d'exaNBody. Vérifiez que
    `onika_DIR` et `exaNBody_DIR` désignent des installations compilées avec `-DONIKA_BUILD_CUDA=ON` et la bonne valeur
    de `-DCMAKE_CUDA_ARCHITECTURES` (onglet « Ubuntu GPU » ci-dessus) ; la commande est ensuite la même que pour la
    version CPU.

    ```bash
    cmake ../exaDEM -DCMAKE_BUILD_TYPE=Release
    make -j 4
    source bin/setup-env.sh
    ```

=== "Spack"

    Voir [Installation Spack](spack_installation.md) pour installer `spack` lui-même.

    ```bash
    git clone https://github.com/Collab4exaNBody/spack-repos.git
    spack repo add spack-repos
    spack install exadem
    ```

!!! warning "Attention"

    Pensez à charger l'environnement d'`exaDEM` avant de lancer un calcul : `source bin/setup-env.sh`.

!!! note "Note historique (versions ≤ 1.1.1 uniquement)"

    Dans ces versions, une forme de particule comptait au plus 8 sommets par défaut, valeur modifiable avec
    `-DEXADEM_MAX_VERTICES=N`. Cette option a depuis disparu.

La commande `./exaDEM --help plugins` affiche la liste des plugins et de leurs opérateurs, par exemple :

```text
+ exadem_force_fieldPlugin
  operator    cylinder_wall
  operator    gravity_force
  operator    contact_force
  operator    rigid_surface
+ exadem_ioPlugin
  operator    print_simulation_state
  operator    read_xyz
  operator    read_dump_particles
```

## Supercalculateurs du CEA

Commencez par définir `export exaNBody_DIR=${path_to_exaNBody}` et `export onika_DIR=${path_to_onika}`.

=== "Topaze Milan"

    ```bash
    module load yaml-cpp/0.6.3 gnu/13.2.0 mpi/openmpi/4.1.6
    cmake ${path_to_exaDEM} -DCMAKE_BUILD_TYPE=Release
    ```

=== "Topaze A100"

    ```bash
    module load gnu/13.2.0 cuda/12.4 mpi/openmpi/4.1.6 cmake/3.29.6
    cmake ${path_to_exaDEM} -DCMAKE_BUILD_TYPE=Release
    ```

=== "Irene Skylake et Rome"

    ```bash
    module load yaml-cpp/0.6.3 gnu/13.2.0 mpi/openmpi/4.1.6
    cmake ${path_to_exaDEM} -DCMAKE_BUILD_TYPE=Release
    ```
