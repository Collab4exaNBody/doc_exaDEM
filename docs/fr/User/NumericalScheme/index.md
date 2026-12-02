---
icon: material/function-variant
---

# Schéma numérique

## Schéma de Verlet vitesse

L'intégration en temps d'`exaDEM` repose sur la formulation en vitesse de l'algorithme de Störmer-Verlet, plus connue
sous le nom de *Verlet vitesse* (velocity-Verlet). Simple, stable et précise, elle convient bien aux simulations DEM.
Chaque pas de temps se déroule ainsi :

1. position au pas complet :

    $$
    \mathbf{x}(t + \Delta t) = \mathbf{x}(t) + \mathbf{v}(t)\,\Delta t + \mathbf{a}(t)\,\frac{\Delta t^2}{2}
    $$

2. vitesse au demi-pas :

    $$
    \mathbf{v}\left(t + \tfrac{\Delta t}{2}\right) = \mathbf{v}(t) + \mathbf{a}(t)\,\frac{\Delta t}{2}
    $$

3. calcul de l'accélération au pas complet $\mathbf{a}(t + \Delta t)$, à partir des forces évaluées aux positions
   $\mathbf{x}(t + \Delta t)$ ;

4. vitesse au pas complet :

    $$
    \mathbf{v}(t + \Delta t) = \mathbf{v}\left(t + \tfrac{\Delta t}{2}\right) + \frac{1}{2}\,\mathbf{a}(t + \Delta t)\,\Delta t
    $$

Le schéma est défini dans `data/config/config_numerical_schemes.msp`. Développé étape par étape, sans les
optimisations de chargement des champs décrites plus bas, il s'écrit :

```yaml linenums="1"
numerical_scheme: numerical_scheme_verlet

numerical_scheme_verlet:
  name: scheme
  body:
   - push_f_v_r: { dt_scale: 1.0 }
   - push_f_v: { dt_scale: 0.5 }
   - push_to_quaternion: { dt_scale: 1.0 }
   - check_and_update_particles
   - reset_force_moment
   - compute_force
   - force_to_accel
   - push_to_angular_acceleration
   - push_to_angular_velocity: { dt_scale: 1 }
   - push_f_v: { dt_scale: 0.5 }
```

!!! note

    Pour ne pas charger plusieurs fois les mêmes champs, certains de ces opérateurs sont regroupés dans
    `combined_compute_prolog` et `combined_compute_epilog`. La configuration par défaut insère également, pour
    plusieurs étapes, leur équivalent appliqué aux drivers (`push_f_v_r_driver`, `force_to_accel_driver`, ...) :

    ```yaml linenums="1" title="config_numerical_schemes.msp"
    --8<-- "docs/files/config_numerical_schemes.msp"
    ```

exaNBody fournit des opérateurs génériques d'intégration du premier ordre
(`exaNBody/src/exanb/push_vec3_1st_order_xform.cpp`) :

- `push_v_r` : positions à partir des vitesses ;
- `push_f_v` : vitesses à partir des forces (via les accélérations) ;
- `push_f_r` : positions à partir des forces (via les accélérations) ;

et un opérateur du second ordre (`exaNBody/src/exanb/push_vec3_2nd_order_xform.cpp`) :

- `push_f_v_r` : positions à partir des vitesses et des forces (via les accélérations).

Comme `exaDEM` exprime les positions dans un repère réduit, l'argument `xform_mode: INV_XFORM` est obligatoire pour
tout opérateur qui met à jour les positions des particules.

## Opérateurs

Les opérateurs sont décrits un par un ci-dessous : on peut ainsi les réordonner, en ajouter ou en retirer pour
construire un autre schéma d'intégration. Pour des raisons de performance, certains sont regroupés dans
`combined_compute_prolog` et `combined_compute_epilog`.

### `reset_force_moment`

Remet à zéro les champs de force et de moment.

```yaml
- reset_force_moment
```

### `force_to_accel`

Calcule l'accélération de chaque particule à partir des forces et de sa masse, selon $\mathbf{f} = m\,\mathbf{a}$, où
$\mathbf{f}$ est la somme des forces appliquées à la particule.

```yaml
- force_to_accel
```

### `push_to_quaternion`

Met à jour l'orientation $Q$ des particules à partir de leur vitesse angulaire $\omega$ et de leur accélération
angulaire $\dot\omega$. Paramètre : `dt_scale`, coefficient multiplicateur de $\Delta t$.

$$
Q \leftarrow Q + Q\,\omega\,\Delta t, \qquad Q \leftarrow \frac{Q}{\|Q\|}, \qquad
\omega \leftarrow \omega + \dot\omega\,\frac{\Delta t^2}{2}
$$

```yaml
- push_to_quaternion: { dt_scale: 1.0 }
```

### `push_to_angular_velocity`

Met à jour les vitesses angulaires, $\omega \leftarrow \omega + \dot\omega\,\frac{\Delta t^2}{2}$. Paramètre :
`dt_scale`, coefficient multiplicateur de $\Delta t$.

```yaml
- push_to_angular_velocity: { dt_scale: 1.0 }
```

!!! note

    Cet opérateur n'est pas utilisé directement : il est intégré à `combined_compute_epilog`.

### `push_to_angular_acceleration`

Calcule l'accélération angulaire à partir du moment et de l'inertie. La vitesse angulaire est d'abord exprimée dans
le repère propre de la particule, $\omega_b = \bar{Q}\,\omega$ (où $\bar{Q}$ est le conjugué de $Q$) ; on en déduit
$\dot\omega_b$ grâce au moment et à l'inertie, puis $\dot\omega = Q\,\dot\omega_b$.

```yaml
- push_to_angular_acceleration
```

!!! note

    Cet opérateur n'est pas utilisé directement : il est intégré à `combined_compute_epilog`.

### `combined_compute_prolog`

Regroupe, dans cet ordre et avec les valeurs de `dt_scale` des étapes 1, 2 et 3 du schéma ci-dessus (1.0, 0.5 et 1.0,
non modifiables) :

- `push_f_v_r`
- `push_f_v`
- `push_to_quaternion`

```yaml
- combined_compute_prolog
```

### `combined_compute_epilog`

Regroupe, dans cet ordre :

- `push_to_angular_acceleration`
- `push_to_angular_velocity`
- `push_f_v`

```yaml
- combined_compute_epilog
```
