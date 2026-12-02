---
icon: material/arrow-collapse-all
---

# Barostat

Le plugin `barostat` fait de la cellule de simulation périodique un **degré de liberté dynamique** : la taille de la
cellule selon chaque axe périodique évolue au cours du temps, en fonction de l'écart entre la contrainte mesurée dans
l'assemblage granulaire et une contrainte cible. Son usage type est la **compression tri-périodique pilotée en
contrainte** : un empilement lâche est comprimé jusqu'à ce que la contrainte moyenne atteigne une valeur imposée, sans
aucune paroi, ce qui évite tout effet de paroi sur la structure de l'empilement.

Sa conception s'inspire de `PeriodicCell` et `cellControl` de Rockable. Seule la diagonale de la cellule est pilotée
(déformation axiale, sans cisaillement), et les axes non périodiques restent inchangés.

## Principe

### Cellule périodique et déformation

Dans `exaDEM`, les positions des particules sont stockées dans un espace de référence (celui de la grille), puis
ramenées dans l'espace physique par la transformation du domaine `xform`, une matrice $3\times3$. Le barostat n'agit
que sur sa diagonale :

$$
\mathbf{H} = \mathrm{diag}(h_x, h_y, h_z), \qquad
L_i = h_i\, L_{0,i}, \qquad
V = h_x h_y h_z\, L_{0,x} L_{0,y} L_{0,z}
$$

où $L_{0,i}$ est la taille du domaine donnée dans `domain: bounds`, $h_i$ est sans dimension (1 au départ), $L_i$ est
la longueur courante de la cellule selon l'axe $i$ et $V$ le volume de la cellule (calculé par `domain_volume`).
Modifier $h_i$ déplace toutes les particules de façon affine avec la cellule et modifie la distance entre images
périodiques, ce qui met les contacts en charge.

<figure markdown="span">
  ![Principe du barostat](../../../en/images/barostat/barostat_principle.png){ width="800" }
  <figcaption>Compression pilotée en contrainte d'une cellule périodique : les longueurs <span class="arithmatex">\(L_i = h_i L_{0,i}\)</span>
  diminuent jusqu'à ce que la contrainte mesurée <span class="arithmatex">\(\sigma_{ii}\)</span> atteigne la cible <span class="arithmatex">\(\sigma^*_i\)</span>.</figcaption>
</figure>

### Contrainte mesurée

La contrainte de l'assemblage est donnée par le tenseur des contraintes moyen (Love-Weber), calculé à partir des
forces de contact $\mathbf{f}_c$ et des vecteurs branches $\mathbf{b}_c$ (du centre de la particule au point de
contact) :

$$
\boldsymbol{\sigma} = \frac{1}{V} \sum_{p} \sum_{c \in p} \mathbf{f}_c \otimes \mathbf{b}_c
$$

La contribution de chaque particule est calculée par `stress_tensor` (champ `stress`), puis sommée sur tout le
domaine par `avg_stress_tensor`. Avec cette convention, une contrainte de **compression** a des composantes
diagonales **négatives**.

### Équation du mouvement de la cellule

Chaque axe périodique $i$ se comporte comme une particule de masse fictive $m$, soumise à un amortissement visqueux
$c$. La force motrice est l'écart de contrainte multiplié par l'aire de la face normale à $i$, soit $V / L_i$ :

$$
m\, \ddot h_i = \frac{V}{L_i}\left( -\sigma_{ii} - \sigma^*_i \right) - c\, \dot h_i
$$

où $\sigma^*_i$ est la contrainte cible `cell_sig` (la compression est **positive**), $m$ vaut `cell_mass` et $c$ vaut
`cell_damping`. Tant que l'assemblage est moins chargé que demandé ($-\sigma_{ii} < \sigma^*_i$), on a $\ddot h_i < 0$
et la cellule rétrécit ; une fois l'empilement bloqué, les forces de contact augmentent jusqu'à ce que
$-\sigma_{ii} = \sigma^*_i$, et la cellule s'immobilise.

!!! note

    $h_i$ est sans dimension alors que le membre de droite est une force : `cell_mass` est donc un paramètre fictif,
    homogène à une force × temps². Dépourvu de sens physique, il doit être ajusté (voir [Réglages](#reglages)).

### Intégration en temps

La cellule est intégrée avec le même schéma de Verlet vitesse que les particules, en deux demi-étapes placées de part
et d'autre du calcul des forces, avec $v_i = \dot h_i$ (slot `cell_vh`) et $a_i = \ddot h_i$ (slot `cell_ah`).

`cell_barostat_prolog` (avant la mise à jour des voisins et `compute_force`) :

$$
h_i^{n+1} = h_i^{n} + \Delta t\, v_i^{n} + \tfrac12\, \Delta t^2\, a_i^{n}, \qquad
v_i^{n+1/2} = v_i^{n} + \tfrac12\, \Delta t\, a_i^{n}
$$

`cell_barostat_epilog` (après le calcul du tenseur des contraintes de la nouvelle configuration) :

$$
a_i^{n+1} = \frac{1}{m}\left[ \frac{V^{n+1}}{L_i^{n+1}}\left( -\sigma_{ii}^{n+1} - \sigma^*_i \right) - c\, v_i^{n+1/2} \right], \qquad
v_i^{n+1} = v_i^{n+1/2} + \tfrac12\, \Delta t\, a_i^{n+1}
$$

Le prologue arrête la simulation si une longueur de cellule devient infinie, nulle ou négative, ou si
$h_i < 10^{-6}$ (cellule effondrée, le plus souvent parce que $\sigma^*$ est inatteignable avec la raideur de contact
choisie, ou parce que `cell_mass` et `cell_damping` sont trop faibles pour le `dt` utilisé).

### Exemple : compression tri-périodique de dodécaèdres

L'exemple `example/polyhedra/triperiodic_compression` comprime 125 dodécaèdres, disposés au départ sur un réseau
cubique simple dans une boîte tri-périodique $6\times6\times6$, sous une contrainte cible isotrope $\sigma^* = 0{,}5$.
Les orientations et les vitesses initiales des particules sont aléatoires.

```bash
cd build-exaDEM/example/polyhedra/triperiodic_compression
../../../exaDEM triperiodic_compression.msp
```

<figure markdown="span">
  ![Compression tri-périodique](../../../en/images/barostat/triperiodic_compression.gif){ width="600" }
  <figcaption>Compression tri-périodique de 125 dodécaèdres (colorés par la norme de la vitesse), de
  <span class="arithmatex">\(\phi \approx 0{,}21\)</span> à <span class="arithmatex">\(\phi \approx 0{,}64\)</span>.</figcaption>
</figure>

La cellule rétrécit d'abord à vitesse quasi constante, tant que les particules ne se touchent pas
($\sigma \approx 0$). Vers $t \approx 9$, l'empilement se bloque : la contrainte augmente, oscille autour de la
cible, puis se stabilise à $-\sigma_{ii} \approx \sigma^*$ (voir [Analyses](#analyses)).

## Mise en données

### Inclure le fichier de configuration

Le barostat n'est pas activé par défaut. Incluez `config_barostat.msp` **après** le fichier de configuration des
particules, et rendez périodiques tous les axes pilotés :

```yaml linenums="1"
includes:
  - config_polyhedra.msp     # ou config_spheres.msp
  - config_barostat.msp

domain:
  cell_size: 3.0
  periodic: [true, true, true]
  bounds: [[0, 0, 0], [6, 6, 6]]
  expandable: false
```

`config_barostat.msp` redéfinit le schéma numérique afin d'insérer l'intégration de la cellule autour du calcul des
forces :

```yaml linenums="1" title="config_barostat.msp"
--8<-- "docs/files/config_barostat.msp"
```

La taille de la cellule changeant à chaque pas, `nbh_dist` recalcule après chaque mise à jour la distance de
recherche des voisins et l'épaisseur de la couche fantôme dans l'espace de la grille : dans cet espace, une même
distance de coupure physique s'allonge à mesure que la cellule rétrécit. Sans ce recalcul, ces distances garderaient
leur valeur initiale et des contacts pourraient échapper à la détection pendant la compression.

### Fixer la contrainte cible

`config_barostat.msp` définit `compute_barostat` avec une contrainte cible nulle. Redéfinissez ce bloc dans votre jeu
de données :

```yaml linenums="1"
compute_barostat:
  - domain_volume              # volume V de la cellule
  - avg_stress_tensor          # tenseur des contraintes moyen sigma (utilise V)
  - cell_barostat_epilog:
     cell_sig: [ 0.5, 0.5, 0.5 ]  # contrainte cible par axe, la compression est positive
     cell_mass: 36.0
     cell_damping: 360.0
```

!!! warning "Attention"

    Donnez `cell_sig` directement dans `cell_barostat_epilog`, comme ci-dessus. Placée dans le bloc `global`, une liste
    entre crochets serait lue comme un `vector<double>`, incompatible avec le type `Vec3d` du slot.

Des valeurs différentes selon les axes produisent un chargement anisotrope (triaxial, piloté en contrainte), par
exemple `cell_sig: [ 1.0, 0.5, 0.5 ]`.

### Opérateurs

| Opérateur | Description |
| :--- | :--- |
| `cell_barostat_prolog` | dérive et premier demi-pas de la cellule ; met à jour la diagonale de `xform`. Une fois par pas, avant `compute_force` |
| `cell_barostat_epilog` | nouvelle accélération de la cellule et second demi-pas. Une fois par pas, après le recalcul du tenseur des contraintes |
| `domain_volume` | volume $V$ de la cellule (slot `volume`) |
| `avg_stress_tensor` | tenseur des contraintes moyen $\boldsymbol\sigma$ (slot `stress_tensor`) à partir des contraintes par particule |

Paramètres de `cell_barostat_epilog` :

| Nom | Type | Défaut | Description |
| :--- | :---: | :---: | :--- |
| `cell_sig` | `Vec3d` | *requis* | contrainte normale cible par axe $\sigma^*_i$, la compression est positive |
| `cell_mass` | `double` | *requis* | masse fictive $m$ de la cellule ; une valeur plus grande donne une réponse plus lente et plus douce |
| `cell_damping` | `double` | `0.0` | amortissement visqueux $c$ de la vitesse de la cellule ; à 0, la cellule oscille autour de la cible |

La vitesse et l'accélération de la cellule (slots `cell_vh` et `cell_ah`) partent de zéro et sont conservées d'un pas
à l'autre. Elles ne sont pas sauvegardées dans les fichiers de reprise : après une reprise, la cellule repart avec une
vitesse nulle, à partir de la `xform` stockée dans le dump.

### Réglages

- Il n'existe pas de formule générale pour `cell_mass` et `cell_damping` : ils doivent être ajustés pour chaque
  système. Le rapport $m/c$ est le temps de relaxation de la vitesse de la cellule (0,1 dans l'exemple ci-dessus) ; il
  doit être grand devant `dt` et petit devant la durée de la compression.
- Avec un `cell_mass` trop faible, la cellule réagit plus vite que les contacts ne transmettent la charge : la
  contrainte dépasse la cible, oscille, et la cellule peut s'effondrer.
- Avec un `cell_damping` trop faible, la contrainte oscille autour de la cible ; augmentez-le pour converger sans
  dépassement.
- La contrainte cible doit être compatible avec la raideur de contact : $\sigma^*$ doit conduire à des recouvrements
  petits devant la taille des particules ($\sigma^* d / k_n \ll 1$).

### Vérification de la taille des cellules

Comprimer la cellule réduit aussi la taille physique des cellules de la grille
($\mathrm{cell\_size} \times \min_i h_i$). Or la recherche de voisins exige que le plus grand diamètre de particule
reste inférieur à cette taille. `config_spheres.msp` et `config_polyhedra.msp` branchent `check_sphere_cell_size` et
`check_polyhedra_cell_size` dans `check_cell_size` : cette vérification, faite à chaque mise à jour des listes de
voisins, arrête la simulation avec un message explicite si les cellules deviennent trop petites. Choisissez donc
`cell_size` de sorte que $\mathrm{cell\_size} \times h_{\min}$ reste supérieur au plus grand diamètre en fin de
compression. Dans l'exemple, $h$ passe de 1 à environ 0,68, ce qui donne des cellules d'environ 2,0 pour des particules
d'un diamètre voisin de 1.

## Analyses

On suit généralement la compression à travers la compacité (fraction solide) et le tenseur des contraintes moyen. Les
opérateurs correspondants s'ajoutent au bloc `analyses`, exécuté tous les `simulation_analyses_frequency` pas ; leurs
sorties sont écrites dans `<dir_name>/ExaDEMAnalyses`.

```yaml linenums="1"
analyses:
  - domain_volume
  - polyhedra_compacity     # ou sphere_compacity

global:
  simulation_analyses_frequency: 5000
  analysis_dump_stress_tensor_frequency: 5000
```

### Compacité

La compacité $\phi$ est le rapport entre le volume des particules et le volume de la cellule :

$$
\phi = \frac{1}{V} \sum_{p} V_p, \qquad
V_p = \begin{cases}
  \tfrac43 \pi r_p^3 & \text{sphères} \\
  h_p^3\, V_{\text{shape}(p)} & \text{polyèdres}
\end{cases}
$$

où $h_p$ est le facteur d'homothétie du polyèdre. Les deux opérateurs ont besoin du volume $V$ de la cellule :
`domain_volume` doit donc être appelé avant eux. Les sommes sont calculées en parallèle (OpenMP / GPU et MPI) sur les
particules réelles, fantômes exclues.

| Opérateur | Fichier de sortie | Colonnes |
| :--- | :--- | :--- |
| `sphere_compacity` | `SphereCompacity.txt` | `Time NbParticles MeanRadius Compacity` |
| `polyhedra_compacity` | `PolyhedraCompacity.txt` | `Time NbParticles SolidVolume Compacity` |

Le paramètre `name` permet de changer le nom du fichier. Pour tracer la courbe avec gnuplot :

```bash
gnuplot -p -e "set xlabel 'Time'; set ylabel 'Compacity'; \
  plot 'PolyhedraTriperiodicCompressionDir/ExaDEMAnalyses/PolyhedraCompacity.txt' u 1:4 every ::1 w lp t ''"
```

<figure markdown="span">
  ![Compacité](../../../en/images/barostat/barostat_compacity.png){ width="600" }
  <figcaption>Compacité pendant la compression tri-périodique de dodécaèdres : elle croît linéairement tant que la
  cellule rétrécit librement, puis sature à <span class="arithmatex">\(\phi \approx 0{,}64\)</span> une fois l'empilement bloqué.</figcaption>
</figure>

### Tenseur des contraintes

Lorsque `analysis_dump_stress_tensor_frequency` est défini, le tenseur des contraintes moyen est écrit dans
`<dir_name>/AvgStressTensor.txt` (colonnes `Time Sxx Sxy Sxz Syx Syy Syz Szx Szy Szz`, voir
[Tenseur des contraintes](../PostProcessing/stress_tensor.md)). Une fois la compression convergée, la diagonale
vérifie $-\sigma_{ii} \approx \sigma^*_i$ et les termes hors diagonale fluctuent autour de zéro.

```bash
gnuplot -p -e "plot 'PolyhedraTriperiodicCompressionDir/AvgStressTensor.txt' u 1:(-\$2) w l t '-Sxx', \
  '' u 1:(-\$6) w l t '-Syy', '' u 1:(-\$10) w l t '-Szz', 0.5 dt 2 t 'target'"
```

<figure markdown="span">
  ![Contraintes](../../../en/images/barostat/barostat_stress.png){ width="600" }
  <figcaption>Diagonale du tenseur des contraintes moyen (compression positive) comparée à la cible
  <span class="arithmatex">\(\sigma^* = 0{,}5\)</span> : nulle avant le blocage, oscillations au blocage, puis convergence vers la cible.</figcaption>
</figure>

### Statistiques de contact (sphères)

Pour les empilements de sphères, `sphere_contact_stats` caractérise l'état micromécanique de l'empilement comprimé et
l'écrit dans `SphereContactStats.txt` (colonnes `Time NbContacts CoordinationNumber MeanContactForce`) :

$$
Z = \frac{2 N_c}{N_p}, \qquad
\langle f_n \rangle = \frac{1}{N_c} \sum_{c} \lVert \mathbf{f}_{n,c} \rVert
$$

où $N_c$ est le nombre de contacts sphère-sphère actifs (recouvrement $\delta_n < 0$), chacun compté une fois, et
$N_p$ le nombre de particules réelles.

```yaml linenums="1"
analyses:
  - domain_volume
  - sphere_compacity
  - sphere_contact_stats
```

### Test de non-régression

L'exemple est aussi un test de non-régression (`Example_ExaDEM_PolyhedraTriperiodicCompression`, calcul séquentiel).
Le script `check_compacity.py` lit `PolyhedraCompacity.txt` et vérifie que le nombre de particules et le volume solide
sont conservés, que la compacité augmente à chaque sortie et qu'elle dépasse 0,26 à la fin du calcul raccourci
(t = 2) :

```bash
cd build-exaDEM
ctest -R PolyhedraTriperiodicCompression
```
