---
icon: material/check-decagram-outline
---

# Vérification de la loi de Hertz

La loi `hertz` a été vérifiée à l'aide des cas tests d'impact normal (tests 1, 2 et 3) de Y. C. Chung et J. Y. Ooi,
*Benchmark tests for verifying discrete element modelling codes at particle impact level*, Granular Matter 13,
643-656 (2011), [doi:10.1007/s10035-011-0277-0](https://doi.org/10.1007/s10035-011-0277-0)
[[5]](../../References/index.md#chung2011), avec les matériaux du tableau 2 de l'article. Les résultats sont
comparés au tableau 3 de l'article (théorie de Hertz) ainsi qu'à une solution de référence de l'impact
($m^* \ddot{x} = -f_n$, intégrée par un schéma de Runge-Kutta d'ordre 4). Les impacts obliques (tests 4 à 8) ne sont
pas reproduits : la force tangentielle d'exaDEM est un ressort de raideur $k_t$ constante, borné par le critère de
Coulomb, et non le modèle de Mindlin ($k_t = \mu = 0$ dans ces tests).

Dans tous les tests, les particules sont initialement au contact (écart nul) et la gravité est absente. Le plan
rigide est un driver `surface` avec `driver_young: [ 1.e40 ]`.

<div class="center-table" markdown>

| Matériau | E [GPa] | $\nu$ | $\rho$ [kg/m³] |
| :--- | :---: | :---: | :---: |
| Verre | 48 | 0,20 | 2800 |
| Calcaire | 20 | 0,25 | 2500 |
| Alliage d'aluminium | 70 | 0,30 | 2699 |
| Alumine | 380 | 0,23 | 4000 |

| Test | Fichier | Description |
| :---: | :--- | :--- |
| 1 | `test1_two_spheres.msp` | impact frontal élastique de deux sphères identiques (R = 1 cm, ±10 m/s), paire verre et paire calcaire |
| 2 | `test2_sphere_plane.msp` | impact élastique d'une sphère en alliage d'aluminium (R = 0,1 m) sur un plan rigide à 0,2 m/s |
| 3 | `test3_restitution_sweep.msp` | impacts de 4 sphères d'alumine (R = 2,5 mm) sur un plan rigide à 3,9 m/s, `damprate` choisi pour $e_n$ = 0,9, 0,7, 0,5, 0,3 |

| Test | Grandeur | exaDEM | Article |
| :--- | :--- | :--- | :--- |
| 1, verre | recouvrement max / force max / temps de contact | 274,1 µm / 10697 N / 40,3 µs | 274,1 µm / 10697 N / 40,3 µs |
| 1, calcaire | recouvrement max / force max / temps de contact | 368,3 µm / 7108 N / 54,2 µs | 368,3 µm / 7108 N / 54,2 µs |
| 2, alliage d'aluminium | recouvrement max / force max / temps de contact | 49,72 µm / 11370 N / 731 µs | 49,7 µm / 11370 N / 731,6 µs |
| 3 | coefficient de restitution | 0,9000, 0,7000, 0,5000, 0,2999 | 0,9, 0,7, 0,5, 0,3 |

</div>

Sur les figures ci-dessous, les croix représentent les résultats d'exaDEM, les traits pleins la solution de
référence, et les étoiles ou pointillés les valeurs du tableau 3 de l'article.

<figure markdown="span">
  ![Test 1](../../../en/images/verif_hertz_test1.png)
  <figcaption>Test 1 : impact élastique de deux sphères identiques (verre et calcaire).</figcaption>
</figure>

<figure markdown="span">
  ![Test 2](../../../en/images/verif_hertz_test2.png)
  <figcaption>Test 2 : impact élastique d'une sphère en alliage d'aluminium sur un plan rigide.</figcaption>
</figure>

<figure markdown="span">
  ![Test 3](../../../en/images/verif_hertz_test3.png)
  <figcaption>Test 3 : impacts sur un plan rigide avec différents coefficients de restitution.</figcaption>
</figure>

Le test 2 (sphère / plan rigide) est défini ainsi :

```yaml linenums="1"
input_data:
  - set_fields:
     polyhedra: false
     type:     [        Sphere ]
     group:    [             0 ]
     radius:   [           0.1 ]
     density:  [          2699 ]
     velocity: [ [0, 0, -0.2] ]
  - multimat_contact_params_hertz:
     group1:   [     0 ]
     group2:   [     0 ]
     young:    [ 70.e9 ]
     poisson:  [  0.30 ]
     kt:       [     0 ]
     kr:       [     0 ]
     mu:       [     0 ]
     damprate: [     0 ]
  - drivers_contact_params_hertz:
     group:          [     0 ]
     driver_id:      [     0 ]
     kt:             [     0 ]
     kr:             [     0 ]
     mu:             [     0 ]
     damprate:       [     0 ]
     driver_young:   [ 1.e40 ]  # plan rigide
     driver_poisson: [     0 ]

setup_drivers:
  - register_surface:
     id: 0
     state: { normal: [0, 0, 1], offset: 0 }
     params: { motion_type: STATIONARY }

compute_force:
  - contact_sphere_hertz_none
```

Les fichiers des tests, la solution de référence ainsi que les scripts de comparaison et de tracé se trouvent dans
[`example/spheres/verif_hertz`](https://github.com/Collab4exaNBody/exaDEM/tree/main/example/spheres/verif_hertz). Ils
font aussi partie des tests de non-régression (`Example_ExaDEM_VerifHertzTest<N>` et
`Example_ExaDEM_VerifHertzDampRate` dans CTest).
