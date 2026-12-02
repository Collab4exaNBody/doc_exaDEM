---
icon: material/package-variant-closed
---

# **Installation Spack**

L'installation par `spack` est la plus adaptée si vous n'avez pas besoin de modifier le code d'`exaDEM`. Seules les
versions stables sont proposées, et uniquement pour le `CPU`.

!!! note

    La branche `main` d'`exaDEM` n'est pas disponible par cette méthode d'installation.

## Installer Spack

```bash linenums="1"
git clone --depth=2 --branch=v1.1.0 https://github.com/spack/spack.git
export SPACK_ROOT=$PWD/spack
source ${SPACK_ROOT}/share/spack/setup-env.sh
```

## Installer exaDEM

Récupérez le dépôt `spack` des projets Collab4exaNBody, qui contient les paquets `exanbody` et `exadem`, puis
déclarez-le à spack :

```bash
git clone https://github.com/Collab4exaNBody/spack-repos.git
spack repo add spack-repos
```

Installez ensuite `exaDEM` ; `cmake`, `yaml-cpp`, `onika` et `exanbody` sont installés au passage :

```bash
spack install exadem
```

## Lancer un calcul

```bash
spack load exadem
exaDEM your_input_file.msp
```
