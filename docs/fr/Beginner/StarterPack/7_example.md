---
icon: material/file-document-check-outline
---

# Exemple complet

Le jeu de données complet rassemble tous les blocs des pages précédentes. Il est réparti en deux fichiers de
`example/spheres/rotating-drum/` : une partie commune à plusieurs exemples de tambour tournant :

```yaml linenums="1" title="rotating-drum-common.msp"
--8<-- "docs/files/rotating-drum-common.msp"
```

et le jeu de données lui-même, qui l'inclut et ajoute la loi de contact à `compute_force` avec `+compute_force` :

```yaml linenums="1" title="rotating-drum-periodic.msp"
--8<-- "docs/files/rotating-drum-periodic.msp"
```

Lancez-le depuis le répertoire de compilation :

```bash linenums="1"
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --omp_num_threads 4
# ou un calcul court de test
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --set-global-simulation_end_iteration 100
```

Les sorties sont écrites dans `RotatingDrumPeriodicDir/`, sous le répertoire courant : ouvrez
`RotatingDrumPeriodicDir/ParaviewOutputFiles/` dans ParaView.

<figure markdown="span">
  ![Tambour tournant](../../../en/images/rotating_drum_end.png){ width="400" }
</figure>

D'autres exemples sont décrits dans [Tutoriels](../../Tutorials/index.md).
