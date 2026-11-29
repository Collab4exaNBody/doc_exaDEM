---
icon: material/run-fast
---

# **Lancer une simulation**

## Ligne de commande

Une simulation `exaDEM` est décrite par un fichier d'entrée au format `YAML` (`.msp`), voir le
[Guide débutant](../Beginner/index.md) et le dossier `example` du dépôt. Depuis le répertoire de compilation :

```bash linenums="1"
source bin/setup-env.sh
export N_OMP=1
export N_MPI=1
export OMP_NUM_THREADS=$N_OMP
mpirun -n $N_MPI ./exaDEM test-case.msp
```

## Options de la ligne de commande

Les options se placent après le fichier d'entrée :

```bash linenums="1"
./exaDEM my_deck.msp --omp_num_threads 4                                # nombre de threads OpenMP
./exaDEM my_deck.msp --set-global-simulation_end_iteration 100          # surcharge une valeur du bloc global
./exaDEM --help command-line                                            # toutes les options
./exaDEM --help plugins                                                 # plugins et opérateurs
./exaDEM --help set_radius                                              # description et slots d'un opérateur
```

`--set-global-<clé> <valeur>` surcharge une valeur du bloc `global` du jeu de données, pratique pour lancer quelques
pas d'un exemple.

Avec Spack :

```bash
spack load exadem
exaDEM your_input_file.msp
```

## Alias

Pour appeler `exaDEM` depuis n'importe où, ajoutez un alias à votre `~/.bashrc` (remplacez `YOURDIR` par votre
répertoire de compilation) :

```bash
alias exaDEM='~/YOURDIR/build/exaDEM'
```

ou, pour le shell courant uniquement, depuis le répertoire de compilation :

```bash
alias exaDEM=$PWD/exaDEM
```

## Tests

Un ensemble de cas tests minimaux (tests de non-régression) se lance depuis le répertoire de compilation avec :

```bash
ctest --test-dir example
```

Voir [Contribuer](../Developer/contributing.md#tests).

## Supercalculateurs

`exaDEM` repose sur exaNBody : les instructions pour lancer des applications exaNBody sur supercalculateur (par
exemple Adastra) sont données dans la [documentation d'exaNBody](https://github.com/Collab4exaNBody/doc_exaNBody).
