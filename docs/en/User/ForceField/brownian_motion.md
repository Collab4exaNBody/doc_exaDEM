---
icon: material/scatter-plot
---

# Brownian Motion

The `brownian_force` operator adds the forces exerted by a quiescent viscous fluid on each particle: a Stokes drag and
a random thermal force. Together they form a Langevin thermostat: particles reach thermal equilibrium at temperature
$T$ and diffuse according to the Stokes-Einstein law. It is meant for colloidal particles (typically 0.1 to 10 µm)
whose thermal agitation drives aggregation.

## Model

For each particle and at each time step, the operator adds

$$
\mathbf{f} \mathrel{+}= -\zeta_t\,\mathbf{v} + \sqrt{\frac{2\,k_BT\,\zeta_t}{\Delta t}}\;\boldsymbol{\psi},
\qquad
\mathbf{m} \mathrel{+}= -\zeta_r\,\boldsymbol{\omega} + \sqrt{\frac{2\,k_BT\,\zeta_r}{\Delta t}}\;\boldsymbol{\phi}
$$

with the Stokes translational and rotational friction coefficients

$$
\zeta_t = 6\pi\eta\,a_h, \qquad \zeta_r = 8\pi\eta\,a_h^3, \qquad a_h = h\,r
$$

where $\eta$ is the fluid viscosity, $r$ the `radius` field, $h$ the `hydro_factor`, $\mathbf{v}$ and
$\boldsymbol{\omega}$ the particle translational and angular velocities, $\Delta t$ the time step, and
$\boldsymbol{\psi}$, $\boldsymbol{\phi}$ two vectors of independent standard Gaussian numbers drawn at each step.

The amplitude of the random force follows from the fluctuation-dissipation theorem. It ensures:

- equipartition: $\tfrac12 m\langle v^2\rangle = \tfrac32 k_BT$;
- Stokes-Einstein diffusion at long times: $\langle |\Delta \mathbf{x}|^2\rangle = 6Dt$ with $D = k_BT/\zeta_t$.

## Parameters

| Parameter | Description |
| :--- | :--- |
| `kT` | thermal energy $k_BT$ (required) |
| `viscosity` | fluid dynamic viscosity $\eta$ (required) |
| `hydro_factor` | ratio $h$ between the hydrodynamic radius and the `radius` field, default `1.0` |
| `seed` | seed of the random number generator, default `12345` |

```yaml
compute_force:
  - brownian_force:
     kT: 1.0
     viscosity: 1.0
     hydro_factor: 1.0
     seed: 2026
```

Place it in the `compute_force` batch, with the contact operators. It only acts on particles, not on drivers.

## Random numbers

The random numbers are a hash (splitmix64) of the seed, the particle `id` and the time step number. The operator keeps
no random state: results do not depend on the number of MPI processes, the OpenMP threads, the order of the cells, or
the use of a GPU.

## Choosing the time step

Three time scales must be ordered:

| Time scale | Expression |
| :--- | :--- |
| contact time | $\tau_C = \sqrt{m/k_n}$ |
| inertial relaxation time | $\tau_I = m/\zeta_t$ |
| Brownian time (diffusion over one radius) | $\tau_B = a_h^2/D$ |

- $\Delta t \ll \tau_C$, as for any DEM simulation, and $\tau_C$ at least ten times smaller than $\tau_I$.
- $\tau_I/\tau_B < 0.01$ if particle inertia must be negligible (Li *et al.*, 2023). The particle mass can be scaled
  up as long as this ratio holds.

## Polyhedra and aggregates

For polyhedra, the `radius` field is the radius of the bounding sphere, computed by `set_fields`. It is also used for
the neighbour lists and must not be modified. For a fractal aggregate, the hydrodynamic radius is smaller than the
bounding radius: use `hydro_factor` < 1 to correct the friction.

!!! note

    The "rotation energy" printed in the log is $\tfrac12 m\,\omega^2$, not $\tfrac12 I\omega^2$. At equilibrium, its
    value per particle is $\tfrac32 k_BT\,m/I$, i.e. $15\,k_BT$ for a sphere of radius 0.5.

## Example

`example/spheres/brownian/brownian-ball.msp`: about 155 hard spheres (radius 0.5) confined in a fixed ball of radius 6,
in reduced units ($\eta = 1$, $k_BT = 1$, density 1). The kinetic energy per particle printed in the log converges to
$1.5 = \tfrac32 k_BT$, and the spheres spread over the whole ball.

## References

- P. Langevin, « Sur la théorie du mouvement brownien », *C. R. Acad. Sci. Paris* 146, 530–533 (1908).
- X. Li, J. R. Royer, C. Ness, « Simulating the rheology of dense suspensions using pairwise formulation of contact,
  lubrication and Brownian forces », *J. Fluid Mech.* (2024), arXiv:2307.13802.
