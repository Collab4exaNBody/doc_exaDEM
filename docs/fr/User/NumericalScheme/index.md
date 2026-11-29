---
icon: material/function-variant
---

# Schéma numérique

## Schéma de Verlet vitesse

L'intégration en temps d'`exaDEM` utilise la forme en vitesse de l'algorithme de Störmer-Verlet, plus connue sous le
nom de *Verlet vitesse* (velocity-Verlet). Elle est simple, stable et précise, et bien adaptée aux simulations DEM. À
chaque pas de temps :

1. position au pas complet :

    $$
    \mathbf{x}(t + \Delta t) = \mathbf{x}(t) + \mathbf{v}(t)\,\Delta t + \mathbf{a}(t)\,\frac{\Delta t^2}{2}
    $$

2. vitesse au demi-pas :

    $$
    \mathbf{v}\left(t + \tfrac{\Delta t}{2}\right) = \mathbf{v}(t) + \mathbf{a}(t)\,\frac{\Delta t}{2}
    $$

3. accélération au pas complet $\mathbf{a}(t + \Delta t)$, à partir des forces calculées avec les positions
   $\mathbf{x}(t + \Delta t)$ ;

4. vitesse au pas complet :

    $$
    \mathbf{v}(t + \Delta t) = \mathbf{v}\left(t + \tfrac{\Delta t}{2}\right) + \frac{1}{2}\,\mathbf{a}(t + \Delta t)\,\Delta t
    $$

Le schéma est défini dans `data/config/config_numerical_schemes.msp`. Écrit étape par étape (sans les optimisations de
chargement des champs décrites plus bas), il s'écrit :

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

    Pour éviter de charger plusieurs fois les mêmes champs, certains de ces opérateurs sont regroupés dans
    `combined_compute_prolog` et `combined_compute_epilog`, et la configuration par défaut intercale aussi les
    équivalents pour les drivers de plusieurs étapes (`push_f_v_r_driver`, `force_to_accel_driver`, ...) :

    ```yaml linenums="1" title="config_numerical_schemes.msp"
    --8<-- "docs/files/config_numerical_schemes.msp"
    ```

exaNBody fournit des opérateurs génériques d'intégration du premier ordre
(`exaNBody/src/exanb/push_vec3_1st_order_xform.cpp`) :

- `push_v_r` : positions à partir des vitesses ;
- `push_f_v` : vitesses à partir des forces (c'est-à-dire des accélérations) ;
- `push_f_r` : positions à partir des forces (c'est-à-dire des accélérations) ;

et un opérateur du second ordre (`exaNBody/src/exanb/push_vec3_2nd_order_xform.cpp`) :

- `push_f_v_r` : positions à partir des vitesses et des forces (c'est-à-dire des accélérations).

Les positions étant exprimées dans un repère réduit dans `exaDEM`, l'argument `xform_mode: INV_XFORM` est obligatoire
avec tout opérateur qui met à jour les positions des particules.

## Opérateurs

Chaque opérateur est décrit ci-dessous, pour pouvoir les réordonner, en ajouter ou en retirer afin de construire un
autre schéma d'intégration. Pour des raisons de performance, certains sont regroupés dans `combined_compute_prolog` et
`combined_compute_epilog`.

### `reset_force_moment`

Remet à zéro les champs de force et de moment.

```yaml
- reset_force_moment
```

### `force_to_accel`

Calcule les accélérations des particules à partir des forces et de la masse, $\mathbf{f} = m\,\mathbf{a}$, avec
$\mathbf{f}$ la somme des forces appliquées à la particule.

```yaml
- force_to_accel
```

### `push_to_quaternion`

Met à jour les orientations $Q$ des particules à partir des vitesses angulaires $\omega$ et des accélérations
angulaires $\dot\omega$. Paramètre : `dt_scale`, coefficient appliqué à $\Delta t$.

$$
Q \leftarrow Q + Q\,\omega\,\Delta t, \qquad Q \leftarrow \frac{Q}{\|Q\|}, \qquad
\omega \leftarrow \omega + \dot\omega\,\frac{\Delta t^2}{2}
$$

```yaml
- push_to_quaternion: { dt_scale: 1.0 }
```

### `push_to_angular_velocity`

Met à jour les vitesses angulaires, $\omega \leftarrow \omega + \dot\omega\,\frac{\Delta t^2}{2}$. Paramètre :
`dt_scale`, coefficient appliqué à $\Delta t$.

```yaml
- push_to_angular_velocity: { dt_scale: 1.0 }
```

!!! note

    Cet opérateur n'est pas utilisé directement : il est intégré à `combined_compute_epilog`.

### `push_to_angular_acceleration`

Calcule les accélérations angulaires à partir des moments et de l'inertie : la vitesse angulaire est exprimée dans le
repère de la particule, $\omega_b = \bar{Q}\,\omega$ (avec $\bar{Q}$ le conjugué de $Q$), $\dot\omega_b$ est calculée à
partir du moment et de l'inertie, et $\dot\omega = Q\,\dot\omega_b$.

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
