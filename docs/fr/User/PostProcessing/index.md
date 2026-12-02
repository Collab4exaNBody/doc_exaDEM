---
icon: material/chart-scatter-plot
---

# Post-traitement

- [**ParaView**](paraview.md) — particules, polyèdres, OBB et drivers dans ParaView
- [**Réseau de contacts**](contact_network.md) — forces normales des contacts actifs
- [**Projection sur une grille**](cell_projection.md) — grandeurs des champs sommées par cellule d'une grille cartésienne
- [**Interactions**](interactions.md) — sortie et statistiques des interactions
- [**Tenseur des contraintes**](stress_tensor.md) — tenseur des contraintes moyen du système
- [**Compteurs et barycentres**](counters.md) — particules par type dans une région

La plupart des analyses s'exécutent dans le batch `analyses`, tous les `simulation_analyses_frequency` pas, et
écrivent leurs résultats dans `<dir_name>/ExaDEMAnalyses/` :

```yaml linenums="1"
global:
  simulation_analyses_frequency: 10000

analyses:
  - particle_counter:
     name: "ParticleTypes0And1.txt"
     types: [0, 1]
     region: BOX
```
