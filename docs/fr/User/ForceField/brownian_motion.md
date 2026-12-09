---
icon: material/scatter-plot
---

# Mouvement brownien

L'opérateur `brownian_force` ajoute les forces exercées par un fluide visqueux au repos sur chaque particule : une
traînée de Stokes et une force aléatoire thermique. Ensemble, elles forment un thermostat de Langevin : les particules
atteignent l'équilibre thermique à la température $T$ et diffusent selon la loi de Stokes-Einstein. Il est destiné aux
particules colloïdales (typiquement de 0,1 à 10 µm), dont l'agitation thermique pilote l'agrégation.

## Modèle

Pour chaque particule et à chaque pas de temps, l'opérateur ajoute

$$
\mathbf{f} \mathrel{+}= -\zeta_t\,\mathbf{v} + \sqrt{\frac{2\,k_BT\,\zeta_t}{\Delta t}}\;\boldsymbol{\psi},
\qquad
\mathbf{m} \mathrel{+}= -\zeta_r\,\boldsymbol{\omega} + \sqrt{\frac{2\,k_BT\,\zeta_r}{\Delta t}}\;\boldsymbol{\phi}
$$

avec les coefficients de frottement de Stokes en translation et en rotation

$$
\zeta_t = 6\pi\eta\,a_h, \qquad \zeta_r = 8\pi\eta\,a_h^3, \qquad a_h = h\,r
$$

où $\eta$ est la viscosité du fluide, $r$ le champ `radius`, $h$ le paramètre `hydro_factor`, $\mathbf{v}$ et
$\boldsymbol{\omega}$ les vitesses de translation et de rotation de la particule, $\Delta t$ le pas de temps, et
$\boldsymbol{\psi}$, $\boldsymbol{\phi}$ deux vecteurs de nombres gaussiens centrés réduits indépendants, tirés à chaque
pas.

L'amplitude de la force aléatoire découle du théorème de fluctuation-dissipation. Elle garantit :

- l'équipartition : $\tfrac12 m\langle v^2\rangle = \tfrac32 k_BT$ ;
- la diffusion de Stokes-Einstein aux temps longs : $\langle |\Delta \mathbf{x}|^2\rangle = 6Dt$ avec $D = k_BT/\zeta_t$.

## Paramètres

| Paramètre | Description |
| :--- | :--- |
| `kT` | énergie thermique $k_BT$ (obligatoire) |
| `viscosity` | viscosité dynamique du fluide $\eta$ (obligatoire) |
| `hydro_factor` | rapport $h$ entre le rayon hydrodynamique et le champ `radius`, `1.0` par défaut |
| `seed` | graine du générateur aléatoire, `12345` par défaut |

```yaml
compute_force:
  - brownian_force:
     kT: 1.0
     viscosity: 1.0
     hydro_factor: 1.0
     seed: 2026
```

L'opérateur se place dans le batch `compute_force`, avec les opérateurs de contact. Il n'agit que sur les particules,
pas sur les drivers.

## Nombres aléatoires

Les nombres aléatoires sont un hachage (splitmix64) de la graine, de l'`id` de la particule et du numéro de pas.
L'opérateur ne garde aucun état aléatoire : les résultats ne dépendent ni du nombre de processus MPI, ni des threads
OpenMP, ni de l'ordre des cellules, ni de l'utilisation d'un GPU.

## Choix du pas de temps

Trois échelles de temps doivent être ordonnées :

| Échelle de temps | Expression |
| :--- | :--- |
| temps de contact | $\tau_C = \sqrt{m/k_n}$ |
| temps de relaxation inertielle | $\tau_I = m/\zeta_t$ |
| temps brownien (diffusion sur un rayon) | $\tau_B = a_h^2/D$ |

- $\Delta t \ll \tau_C$, comme pour toute simulation DEM, et $\tau_C$ au moins dix fois plus petit que $\tau_I$.
- $\tau_I/\tau_B < 0{,}01$ si l'inertie des particules doit être négligeable (Li *et al.*, 2023). La masse des
  particules peut être augmentée tant que ce rapport est respecté.

## Polyèdres et agrégats

Pour les polyèdres, le champ `radius` est le rayon de la sphère englobante, calculé par `set_fields`. Il sert aussi aux
listes de voisins et ne doit pas être modifié. Pour un agrégat fractal, le rayon hydrodynamique est plus petit que le
rayon englobant : utiliser `hydro_factor` < 1 pour corriger le frottement.

!!! note

    L'« énergie de rotation » affichée dans le log vaut $\tfrac12 m\,\omega^2$, et non $\tfrac12 I\omega^2$. À
    l'équilibre, sa valeur par particule est $\tfrac32 k_BT\,m/I$, soit $15\,k_BT$ pour une sphère de rayon 0,5.

## Exemple

`example/spheres/brownian/brownian-ball.msp` : environ 155 sphères dures (rayon 0,5) confinées dans une boule fixe de
rayon 6, en unités réduites ($\eta = 1$, $k_BT = 1$, masse volumique 1). L'énergie cinétique par particule affichée
dans le log converge vers $1{,}5 = \tfrac32 k_BT$, et les sphères occupent toute la boule.

## Références

- P. Langevin, « Sur la théorie du mouvement brownien », *C. R. Acad. Sci. Paris* 146, 530–533 (1908).
- X. Li, J. R. Royer, C. Ness, « Simulating the rheology of dense suspensions using pairwise formulation of contact,
  lubrication and Brownian forces », *J. Fluid Mech.* (2024), arXiv:2307.13802.
