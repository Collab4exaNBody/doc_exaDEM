---
icon: material/star-outline
---

# Démonstrations

## Sur un portable ou un seul nœud

### Simulation d'un tambour tournant

48 000 sphères dans un tambour tournant dont la géométrie est lue dans un fichier `.stl`. Le calcul prend environ
1 h 10 min sur un portable à 12 cœurs (OpenMP). Fichier d'entrée : `example/spheres/cylinder_stl/cylinder_stl.msp`.

<figure markdown="span">
  ![Cylindre STL](../../en/images/cyl_stl.gif){ width="700" }
</figure>

### Pale

140 000 sphères tombent dans une cuve, puis une pale se met en mouvement, en rotation et en translation. Le calcul
dure 4 à 5 jours sur un nœud de 32 cœurs. Une version avec des polyèdres est décrite dans le
[tutoriel de la pale](blade.md).

<figure markdown="span">
  ![Pale](../../en/images/pale-0.5.gif){ width="700" }
</figure>

## Sur un supercalculateur

### Simulation d'un mélangeur

<figure markdown="span">
  ![Mélangeur](../../en/images/mixer_low.gif){ width="700" }
</figure>

Des sphères de plus en plus petites tombent dans un mélangeur dont l'hélice tourne à 0,25 rad/s. Cette simulation
reprend un exemple du code `Chrono::GPU`, décrit dans *Chrono::GPU: An open-source simulation package for
granular dynamics using the discrete element method* [[2]](../References/index.md#fang2021). Pour réduire le temps
de calcul, le pas de temps a été porté à $10^{-3}$ et les paramètres de la loi de contact adaptés en conséquence.

Les fichiers d'entrée sont dans `example/spheres/mixer` :

- `mixer_57k_sph.msp`
- `mixer_3M_sph.msp`
- `mixer_29M_sph.msp`

Les différents scénarios, selon le nombre de particules :

<figure markdown="span">
  ![Fin du mélangeur](../../en/images/MIXER_END.png){ width="800" }
</figure>

### Performances

Voir [Performances](../Performance/index.md) pour des simulations allant jusqu'à 100 millions de sphères et
1,6 million de polyèdres.
