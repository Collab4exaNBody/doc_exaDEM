---
icon: lucide/file-output
---

# Sorties

Chaque sortie est déclenchée par une fréquence du bloc `global` et écrite dans le répertoire de sortie, fixé par
`io_config` :

```yaml linenums="1"
io_tree:
  - io_config:
     dir_name: "RotatingDrumPeriodicDir"   # défaut : ExaDEMOutputDir
```

## Log

Tous les `simulation_log_frequency` pas, une ligne de log affiche le pas, le temps physique, le nombre de particules,
l'interpénétration maximale `|dn|`, les nombres moyens d'interactions actives et totales, les énergies cinétiques
moyennes de translation et de rotation, le volume, la masse et le débit :

```text
     Step     Time          Particles  Mv/Ext/Imb.       |dn|  avg. act. I     avg. I   avg. Ec   avg. Erot     Volume       Mass  Throughput
        0  0.000000e+00           250               0.000e+00        0.000      5.400  1.621e-04  0.000e+00  2.500e+02  2.618e+00  0.0000e+00
       10  1.000000e-03           250               3.369e-05        3.032      5.400  3.268e-05  5.499e-05  2.500e+02  2.618e+00  5.2526e+04
```

## Fichiers ParaView

Tous les `simulation_paraview_frequency` pas, les particules (ainsi que les drivers, et le réseau de contacts si
`enable_contact_network` est vrai) sont écrites dans `<dir_name>/ParaviewOutputFiles/`. Pour afficher des sphères dans
ParaView :

- utilisez la représentation « Point Gaussian » et ajustez le rayon (une seule taille de particule), ou
- cochez « Use Scale Array » avec `radius` comme « Gaussian Scale Array », décochez « Use Scale Transfer Function » et
  mettez « Gaussian Radius » à 1.

Pour les polyèdres, voir [ParaView](../../User/PostProcessing/paraview.md).

## Points de reprise

Tous les `simulation_dump_frequency` pas, les particules, les interactions et les drivers sont écrits dans
`<dir_name>/CheckpointFiles/` pour pouvoir reprendre la simulation, voir
[Reprise](../../User/IO/checkpoint_restart.md).
