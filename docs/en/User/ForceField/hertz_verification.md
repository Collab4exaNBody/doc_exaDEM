---
icon: material/check-decagram-outline
---

# Verification of the Hertz Law

The `hertz` law is verified against the normal impact tests (tests 1, 2 and 3) of Y. C. Chung and J. Y. Ooi,
*Benchmark tests for verifying discrete element modelling codes at particle impact level*, Granular Matter 13,
643-656 (2011), [doi:10.1007/s10035-011-0277-0](https://doi.org/10.1007/s10035-011-0277-0)
[[5]](../../References/index.md#chung2011), with the materials of Table 2 of the paper. The results are compared with
Table 3 of the paper (Hertz theory) and with a reference solution of the impact ($m^* \ddot{x} = -f_n$, integrated with
a 4th order Runge-Kutta scheme). The oblique impacts (tests 4 to 8) are not reproduced, since the tangential force of
exaDEM is a constant $k_t$ spring with a Coulomb limit, not Mindlin's theory ($k_t = \mu = 0$ in these tests).

In every test, the particles start in contact (zero gap) and there is no gravity. The rigid plane is a `surface`
driver with `driver_young: [ 1.e40 ]`.

<div class="center-table" markdown>

| Material | E [GPa] | $\nu$ | $\rho$ [kg/m³] |
| :--- | :---: | :---: | :---: |
| Glass | 48 | 0.20 | 2800 |
| Limestone | 20 | 0.25 | 2500 |
| Al. alloy | 70 | 0.30 | 2699 |
| Al. oxide | 380 | 0.23 | 4000 |

| Test | File | Description |
| :---: | :--- | :--- |
| 1 | `test1_two_spheres.msp` | elastic head-on impact of two identical spheres (R = 1 cm, ±10 m/s), Glass pair and Limestone pair |
| 2 | `test2_sphere_plane.msp` | elastic impact of an Al. alloy sphere (R = 0.1 m) on a rigid plane at 0.2 m/s |
| 3 | `test3_restitution_sweep.msp` | impacts of 4 Al. oxide spheres (R = 2.5 mm) on a rigid plane at 3.9 m/s, `damprate` set for $e_n$ = 0.9, 0.7, 0.5, 0.3 |

| Test | Quantity | exaDEM | Paper |
| :--- | :--- | :--- | :--- |
| 1, Glass | max overlap / max force / contact time | 274.1 µm / 10697 N / 40.3 µs | 274.1 µm / 10697 N / 40.3 µs |
| 1, Limestone | max overlap / max force / contact time | 368.3 µm / 7108 N / 54.2 µs | 368.3 µm / 7108 N / 54.2 µs |
| 2, Al. alloy | max overlap / max force / contact time | 49.72 µm / 11370 N / 731 µs | 49.7 µm / 11370 N / 731.6 µs |
| 3 | restitution coefficient | 0.9000, 0.7000, 0.5000, 0.2999 | 0.9, 0.7, 0.5, 0.3 |

</div>

In the figures below, crosses are exaDEM results, lines the reference solution, and stars / dotted lines the values
of Table 3 of the paper.

<figure markdown="span">
  ![Test 1](../../images/verif_hertz_test1.png)
  <figcaption>Test 1: elastic impact of two identical spheres (Glass and Limestone).</figcaption>
</figure>

<figure markdown="span">
  ![Test 2](../../images/verif_hertz_test2.png)
  <figcaption>Test 2: elastic impact of an Al. alloy sphere on a rigid plane.</figcaption>
</figure>

<figure markdown="span">
  ![Test 3](../../images/verif_hertz_test3.png)
  <figcaption>Test 3: impacts on a rigid plane with different restitution coefficients.</figcaption>
</figure>

Test 2 (sphere / rigid plane) is defined as follows:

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
     driver_young:   [ 1.e40 ]  # rigid plane
     driver_poisson: [     0 ]

setup_drivers:
  - register_surface:
     id: 0
     state: { normal: [0, 0, 1], offset: 0 }
     params: { motion_type: STATIONARY }

compute_force:
  - contact_sphere_hertz_none
```

The test files, the reference solution and the comparison / plotting scripts are in
[`example/spheres/verif_hertz`](https://github.com/Collab4exaNBody/exaDEM/tree/main/example/spheres/verif_hertz).
They are also run as non-regression tests (`Example_ExaDEM_VerifHertzTest<N>` and `Example_ExaDEM_VerifHertzDampRate`
in CTest).
