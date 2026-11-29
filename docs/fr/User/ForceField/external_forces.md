---
icon: material/weather-windy
---

# Forces extérieures

Les forces extérieures agissent sur les particules depuis des sources extérieures au système de particules : gravité,
traînée d'un fluide, ou forces définies par l'utilisateur sur certaines particules ou régions.

## `gravity_force`

$$
\mathbf{f} = m\,\mathbf{g}
$$

avec $m$ la masse de la particule et $\mathbf{g}$ le vecteur gravité.

| Paramètre | Description |
| :--- | :--- |
| `gravity` | vecteur gravité, `[0, 0, -9.807]` par défaut |

```yaml
- gravity_force:
   gravity: [0, 0, -0.009807]
```

## `quadratic_force`

Traînée quadratique modélisant le frottement de l'air ou d'un fluide :

$$
\mathbf{f} = -\mu\,c_x\,\|\mathbf{v}\|\,\mathbf{v}
$$

avec $c_x$ le coefficient aérodynamique, $\mu$ le coefficient de traînée et $\mathbf{v}$ la vitesse de la particule.

| Paramètre | Description |
| :--- | :--- |
| `cx` | coefficient aérodynamique, 0.38 par défaut pour l'air |
| `mu` | coefficient de traînée, 0.000015 par défaut pour l'air |

```yaml
- quadratic_force:
   cx: 0.38
   mu: 0.0000015
```

Voir l'exemple `quadratic-force-test/QuadraticForceInput.msp`.

## `sphere_fluid_friction`

Traînée due à un champ de vitesse de fluide défini sur les cellules de la grille :

$$
\mathbf{dv} = \mathbf{fv} - \mathbf{pv}, \qquad \mathbf{f} = c_x\,\mathbf{dv}\,\|\mathbf{dv}\|\,\pi\,r^2
$$

avec $\mathbf{fv}$ la vitesse du fluide, $\mathbf{pv}$ la vitesse de la particule, $r$ son rayon et $c_x$ un
coefficient (1 par défaut).

!!! note

    La vitesse du fluide de chaque cellule est fixée par l'opérateur `set_cell_values` d'exaNBody. Voir
    [l'exemple du jet](../../Tutorials/spheres_examples.md#exemple-7-jet).
