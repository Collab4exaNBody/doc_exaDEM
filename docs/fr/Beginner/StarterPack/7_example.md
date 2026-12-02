---
icon: material/file-document-check-outline
---

# Exemple complet

Le jeu de données complet réunit tous les blocs des pages précédentes. Il se répartit en deux fichiers du dossier
`example/spheres/rotating-drum/`. Le premier contient la partie commune à plusieurs exemples de tambour tournant :

```yaml linenums="1" title="rotating-drum-common.msp"
--8<-- "docs/files/rotating-drum-common.msp"
```

Le second est le jeu de données proprement dit : il inclut le premier et ajoute la loi de contact à `compute_force`
grâce à `+compute_force` :

```yaml linenums="1" title="rotating-drum-periodic.msp"
--8<-- "docs/files/rotating-drum-periodic.msp"
```

Lancez-le depuis le répertoire de compilation :

```bash linenums="1"
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --omp_num_threads 4
# ou un calcul court de test
./exaDEM ../exaDEM/example/spheres/rotating-drum/rotating-drum-periodic.msp --set-global-simulation_end_iteration 100
```

Les sorties sont écrites dans `RotatingDrumPeriodicDir/`, sous le répertoire courant ; il suffit ensuite d'ouvrir
`RotatingDrumPeriodicDir/ParaviewOutputFiles/` dans ParaView.

<figure markdown="span">
  ![Tambour tournant](../../../en/images/rotating_drum_end.png){ width="400" }
</figure>

D'autres exemples sont présentés dans les [Tutoriels](../../Tutorials/index.md).
