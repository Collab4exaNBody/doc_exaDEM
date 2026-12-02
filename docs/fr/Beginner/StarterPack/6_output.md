---
icon: lucide/file-output
---

# Sorties

Chaque sortie est déclenchée selon une fréquence définie dans le bloc `global`, et écrite dans le répertoire de
sortie fixé par `io_config` :

```yaml linenums="1"
io_tree:
  - io_config:
     dir_name: "RotatingDrumPeriodicDir"   # défaut : ExaDEMOutputDir
```

## Log

Tous les `simulation_log_frequency` pas, une ligne de log affiche le numéro du pas, le temps physique, le nombre de
particules, l'interpénétration maximale `|dn|`, les nombres moyens d'interactions actives et totales, les énergies
cinétiques moyennes de translation et de rotation, le volume, la masse et le débit de calcul :

```text
     Step     Time          Particles  Mv/Ext/Imb.       |dn|  avg. act. I     avg. I   avg. Ec   avg. Erot     Volume       Mass  Throughput
        0  0.000000e+00           250               0.000e+00        0.000      5.400  1.621e-04  0.000e+00  2.500e+02  2.618e+00  0.0000e+00
       10  1.000000e-03           250               3.369e-05        3.032      5.400  3.268e-05  5.499e-05  2.500e+02  2.618e+00  5.2526e+04
```

## Fichiers ParaView

Tous les `simulation_paraview_frequency` pas, les particules sont écrites dans `<dir_name>/ParaviewOutputFiles/`,
ainsi que les drivers et, si `enable_contact_network` vaut `true`, le réseau de contacts. Pour afficher des sphères
dans ParaView :

- utilisez la représentation « Point Gaussian » et ajustez le rayon (une seule taille de particule), ou
- cochez « Use Scale Array » avec `radius` comme « Gaussian Scale Array », décochez « Use Scale Transfer Function » et
  mettez « Gaussian Radius » à 1.

Pour les polyèdres, voir la page [ParaView](../../User/PostProcessing/paraview.md).

## Points de reprise

Tous les `simulation_dump_frequency` pas, les particules, les interactions et les drivers sont sauvegardés dans
`<dir_name>/CheckpointFiles/` afin de pouvoir reprendre la simulation ; voir
[Reprise](../../User/IO/checkpoint_restart.md).
