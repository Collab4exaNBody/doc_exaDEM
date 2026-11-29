---
icon: material/function
---

# Contact Laws

A **contact law** computes the force between two particles from their relative displacement. There are two kinds of
interaction: pure contact and cohesive interaction. The laws available in exaDEM are:

<div class="center-table" markdown>

| Name | Kind | Description |
| :--- | :--- | :--- |
| `hooke` | pure contact | default: linear elastic normal force, normal viscous force, Coulomb friction and rolling resistance |
| `hertz` | pure contact | spheres only: non-linear (Hertz) elastic normal force defined from the materials (Young modulus, Poisson ratio), normal viscous force, Coulomb friction and rolling resistance |
| `cohesive` | cohesive | adds a normal cohesive force depending on the distance between the particles |
| `dmt` | cohesive | adds an adhesive force at contact, modelling the Van der Waals force for hard particles |

</div>

Variables and constants:

<div class="center-table" markdown>

| Variable | Description | | Constant | Description |
| :---: | :--- | --- | :---: | :--- |
| $cp$ | contact position | | $\Delta t$ | time step |
| $r_i$, $r_j$ | positions of particles $i$ and $j$ | | $\alpha_n$ | damping rate |
| $v_i$, $v_j$ | velocities | | $k_n$ | normal stiffness |
| $vrot_i$, $vrot_j$ | angular velocities | | $k_t$ | tangential stiffness |
| $m_i$, $m_j$ | masses | | $k_r$ | rotational stiffness |
| $\delta_n$ | interpenetration / overlap | | $\mu$ | friction coefficient |
| $v_t$ | relative tangential velocity | | | |

</div>

## `hooke`: elastic normal force with tangential friction

In the Discrete Element Method, the equations of motion (translations and rotations) are discretized in time and only
rigid-body displacements are considered. Small overlaps between particles are allowed and used as strain variables.
The total contact force between particle $i$ and particle $j$ is

$$
\mathbf{f}_{ij} = f_n\,\mathbf{n} + \mathbf{f}_t
$$

where $f_n$ is the normal component of the contact force and $\mathbf{f}_t$ the tangential force vector, expressed in
the local contact frame $(\mathbf{n}, \mathbf{t}, \mathbf{s})$ as functions of the overlap and of the tangential
displacement. The overlap $\delta_n$ represents a normal strain localized near the contact point. A linear relation is
assumed between the normal force and $\delta_n$, consistent with a penalty-based explicit formulation: the elastic
repulsion prevents the overlap from growing. Particles being nearly rigid, the overlaps must stay small compared to
the particle size. The normal force is

$$
f_n = -k_n\,\delta_n + \nu_n\,v_n
$$

where $v_n$ is the normal component of the relative velocity and $\nu_n$ the viscous damping coefficient. $\nu_n$ is
computed from the damping rate $\alpha_n$ (`damp_rate`), itself related to the restitution coefficient $e_n$:

$$
\nu_n = 2\,\alpha_n \sqrt{k_n\,m_{\text{eff}}}, \qquad
\alpha_n = \frac{-\ln e_n}{\sqrt{\ln^2 e_n + \pi^2}}, \qquad
m_{\text{eff}} = \frac{m_i\,m_j}{m_i + m_j}
$$

!!! note

    The formulas are those of Rockable (see
    [Rockable force laws](https://richefeu.github.io/rockable/forceLaws.html#default-model-keywork-default)), with
    an implementation adapted to the exaDEM data structures.

The tangential force is the frictional resistance of particles sliding against each other. It is computed from the
relative tangential velocity $v_t$ and a tangential stiffness $k_t$ (`ktContact` in Rockable), and incrementally
updated at each time step from the onset of the contact:

$$
f_t \leftarrow f_t + k_t\,v_t\,\Delta t
$$

The **Coulomb friction model** limits the tangential force: $\|f_t\| \leq \mu\,f_n$. The friction force is reset to
zero as soon as the contact is lost.

## `hertz`: non-linear elastic normal force (spheres)

The `hertz` law is available for spheres only. Unlike with the `hooke` law, the normal stiffness is not a parameter:
it depends on the overlap, on the particle radii and on the materials in contact, described by their Young modulus
$E$ and Poisson ratio $\nu$.

<div class="center-table" markdown>

| Variable / constant | Description |
| :---: | :--- |
| $\delta = -\delta_n$ | overlap (positive in case of contact) |
| $E_i$, $\nu_i$ | Young modulus and Poisson ratio of the material of particle (or driver) $i$ |
| $E^*$ | reduced Young modulus of the contact |
| $R^*$ | effective radius of the contact |
| $m^*$ | effective mass of the contact |
| $\zeta$ | damping ratio (`damp_rate`) |

</div>

$$
\frac{1}{E^*} = \frac{1 - \nu_i^2}{E_i} + \frac{1 - \nu_j^2}{E_j}, \qquad
R^* = \frac{R_i R_j}{R_i + R_j}, \qquad
m^* = \frac{m_i m_j}{m_i + m_j}
$$

The normal force is the sum of the elastic Hertz force $f_e$ and of a viscous damping force, and is never attractive:

$$
f_e = \frac{4}{3} E^* \sqrt{R^*}\,\delta^{3/2}, \qquad f_n = \max\left(0,\; f_e + c\,v_n\right)
$$

The damping coefficient $c$ is computed from the tangent stiffness $k$ of the contact:

$$
k = \frac{d f_e}{d\delta} = 2 E^* \sqrt{R^* \delta}, \qquad c = 2\,\zeta\sqrt{m^* k}
$$

$c$ therefore grows with $\delta^{1/4}$, and the restitution coefficient $e_n$ only depends on $\zeta$ (not on the
velocity, the masses, the radii or $E^*$). The relation between $e_n$ and $\zeta$ differs from the `hooke` law; some
reference values are:

<div class="center-table" markdown>

| $e_n$ | 0.9 | 0.7 | 0.5 | 0.3 |
| :--- | :---: | :---: | :---: | :---: |
| $\zeta$ (`damp_rate`) | 0.0312797 | 0.1115664 | 0.2330340 | 0.4539161 |

</div>

The tangential force and the rolling resistance are those of the `hooke` law (constant $k_t$ and $k_r$). The Coulomb
limit is computed from the elastic Hertz force: $\|\mathbf{f}_t\| \leq \mu\,f_e$. The `cohesive` and `dmt` laws can
be combined with the `hertz` law as with the `hooke` law ($k_n \delta_n$ and the damping term are then replaced by the
Hertz normal force).

!!! warning "Time step"

    The critical time step is not estimated for the `hertz` law. Choose it as a small fraction of the Hertz contact
    time:

    $$
    t_c \approx 2.87 \left( \frac{{m^*}^2}{R^* {E^*}^2 v_0} \right)^{1/5}
    $$

    with $v_0$ the impact velocity.

The verification of this law is described in [Verification of the Hertz law](hertz_verification.md).

## `cohesive`: cohesive normal force

This law requires two additional parameters:

| Constant | Description |
| :---: | :--- |
| $fc$ | cohesive force threshold |
| $dncut$ | distance cutoff of the cohesive interaction |

There are three cases, depending on the interpenetration $\delta_n$:

=== "$\delta_n < -dncut$"

    $$
    \mathbf{f}_{ij} = -k_n\,\delta_n + \nu_n\,v_n + k_t\,v_t\,\Delta t
    $$

    with $\nu_n = 2\,\alpha_n\sqrt{k_n\,m_{eff}}$, $m_{eff} = \frac{m_i m_j}{m_i + m_j}$ and the relative velocity

    $$
    v_n = \left(v_i - (cp - r_i) \wedge vrot_i\right) - \left(v_j - (cp - r_j) \wedge vrot_j\right)
    $$

=== "$-dncut < \delta_n < 0$"

    $$
    \mathbf{f}_{ij} = f_n + k_t\,v_t\,\Delta t, \qquad
    f_n = \max\left(-fc,\; -k_n\,\delta_n + \nu_n\,v_n\right)
    $$

=== "$0 < \delta_n < dncut$"

    $$
    \mathbf{f}_{ij} = \left(\frac{fc}{dncut}\,\delta_n - fc\right)\mathbf{n}
    $$

    with $\mathbf{n}$ the unit vector from particle $i$ to particle $j$.

!!! warning

    The cohesive force (`dncut`) is only applied with the `contact_[*]_[*]_[*]_cohesive` operators. Otherwise only the
    case $\delta_n < 0$ is considered.

## `dmt`: adhesive normal force (Van der Waals)

The DMT (Derjaguin–Muller–Toporov) model is usually used to compute pull-off forces (the force needed to separate two
rigid objects in contact), from a global energy balance. It needs an additional parameter, $\gamma$, the adhesion
energy per unit surface. In case of contact, a force $f_{DMT}$ is added to the normal force:

$$
f_n \leftarrow f_n - f_{DMT}, \qquad f_{DMT} = 2\pi R_{eff}\,\gamma, \qquad R_{eff} = \frac{R_i R_j}{R_i + R_j}
$$

!!! note

    The DMT force is added to the normal force: it requires a pure contact law, `hooke` or `hertz`.
