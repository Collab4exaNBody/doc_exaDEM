---
icon: material/package-variant-closed
---

# **Installation Spack**

L'installation avec `spack` est à privilégier pour celles et ceux qui ne développent pas dans `exaDEM`. Seules les
versions stables sont disponibles avec `Spack`, en `CPU` uniquement.

!!! note

    La branche `main` d'`exaDEM` n'est jamais disponible avec cette méthode d'installation.

## Installer Spack

```bash linenums="1"
git clone --depth=2 --branch=v1.1.0 https://github.com/spack/spack.git
export SPACK_ROOT=$PWD/spack
source ${SPACK_ROOT}/share/spack/setup-env.sh
```

## Installer exaDEM

Récupérez le dépôt `spack` des projets Collab4exaNBody et ajoutez-le à spack ; il contient les paquets `exanbody` et
`exadem` :

```bash
git clone https://github.com/Collab4exaNBody/spack-repos.git
spack repo add spack-repos
```

Installez ensuite `exaDEM` (ce qui installe aussi `cmake`, `yaml-cpp`, `onika` et `exanbody`) :

```bash
spack install exadem
```

## Lancer un calcul

```bash
spack load exadem
exaDEM your_input_file.msp
```
