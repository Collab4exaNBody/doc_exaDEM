---
icon: material/puzzle-outline
---

# Fragmentation

`exaDEM` can model a grain as an assembly of several sphero-polyhedra (fragments) bonded together, and let this
assembly break apart when the bond between two fragments is overloaded. This page describes the mechanism
(pre-cutting, sticking, interface breakage), the cohesive force law of an intact bond, and the optional strategy that
keeps the contact stiffness consistent right after a bond breaks.

## Mechanism

Grains are pre-cut into small polyhedra, and springs are added between opposite vertices to bond their faces
together. To use this feature, include `config_fragmentation.msp` instead of `config_polyhedra.msp`.

<figure markdown="span">
  ![Fragmentation](../../images/fragmentation_pic.png){ width="700" }
</figure>

Particles stick together when the distance between opposite vertices is below `sticking_threshold` (e.g. `1.e-04`),
set in the `global` block with `apply_particle_sticking: true`.

<figure markdown="span">
  ![Sticking threshold](../../images/sticking_threshold.png){ width="350" }
</figure>

At each time step, `exaDEM` checks every interface — a set of `InnerBond` interactions (type 13, see the
[interaction types](../Particles/polyhedra.md#interactions)) — to see whether the released energy exceeds a threshold
that depends on the bonded surface and on a parameter `g`.

<figure markdown="span">
  ![Two fragments](../../images/two_fragments.gif){ width="600" }
</figure>

When an interface breaks, its interactions are removed and the interaction lists are rebuilt. Two particles stuck
together by an interface cannot have any other kind of contact (vertex-vertex, vertex-edge, ...) at the same time.

## Inner bond forces

The `inner_bond_force` law models a **cohesive bond** between two polyhedron faces in contact. It combines a linear
elastic and viscous **normal** force, a linear elastic **tangential** force accumulated over the contact history, and
a **fracture criterion** that breaks the bond once the stored elastic energy exceeds a material threshold.

With the overlap $\delta = d_n - d_{n0}$ and the relative normal velocity $v_n$:

$$
f_n = -k_n\, w\, \delta + \gamma\, v_n, \qquad f_t = w\, k_t\, \mathbf{t_{ds}}
$$

where $w$ is the weight of the interaction and $\gamma$ the viscous damping coefficient derived from `damp_rate`. The
stored elastic energies (tension only) are:

$$
E_n = \tfrac12\, w\, k_n\, \delta^2, \qquad E_t = \tfrac12\, w\, k_t\, \lVert \mathbf{t_{ds}} \rVert^2
$$

### Parameters

| Name | Unit | Description |
| :--- | :--- | :--- |
| `kn` | force/length | normal stiffness |
| `kt` | force/length | tangential stiffness |
| `damp_rate` | – | normal damping ratio |
| `g` | energy/area | **mixed mode** fracture energy release rate, exclusive with `gn`/`gt`; breaks when $E_n + E_t > 2\,A\,g$ |
| `gn` | energy/area | **separate modes** normal fracture energy release rate (requires `gt`); breaks when $E_n > 2\,A\,g_n$ |
| `gt` | energy/area | **separate modes** tangential fracture energy release rate (requires `gn`); breaks when $E_t > 2\,A\,g_t$ |

!!! note

    Exactly one fracture mode must be configured: `g` alone (mixed mode), or `gn` together with `gt` (separate modes).
    Mixing them, or omitting both, is rejected when the input is read.

### Usage

Single configuration (no groups):

=== "Mixed mode"

    ```yaml linenums="1"
    inner_bond_params:
      kn: 10000 N/m
      kt: 8000 N/m
      damp_rate: 0.1
      g: 5.0 J/m^2
    ```

=== "Separate modes"

    ```yaml linenums="1"
    inner_bond_params:
      kn: 10000 N/m
      kt: 8000 N/m
      damp_rate: 0.1
      gn: 5.0 J/m^2
      gt: 2.0 J/m^2
    ```

With several groups, `inner_bond_params` takes one entry per `(group1[p], group2[p])` pair, in parallel lists:

!!! info

    Since exaDEM 1.2.3, pairs are defined with `group1`/`group2` (particle groups) instead of the former `mat1`/`mat2`
    (type names). Groups are assigned with the `group` parameter of `set_fields` or with `set_group`.

```yaml linenums="1"
- inner_bond_params:
   group1:    [      0,     0,     1 ]
   group2:    [      0,     1,     1 ]
   kn:        [   5000, 10000, 15000 ]
   kt:        [   4000,  8000, 12000 ]
   damp_rate: [  0.999, 0.999, 0.999 ]
   gn:        [   1e-5,  1e-5,  1e-5 ]
   gt:        [   1e-5,  1e-5,  1e-5 ]

# or, mixed mode for every pair:
- inner_bond_params:
   group1:    [      0,     1 ]
   group2:    [      0,     1 ]
   kn:        [   5000, 15000 ]
   kt:        [   4000, 12000 ]
   damp_rate: [  0.999, 0.999 ]
   g:         [   1e-5,  1e-5 ]
```

Related operators:

- `stick_polyhedra` builds the inner bond interactions and computes the area term of the fracture criterion for each
  bonded face;
- `apply_interface_fracture_criterion` applies the configured mode (mixed or separate) to decide whether a bonded
  interface breaks.

## Weighted contact stiffness after rupture

When an inner bond breaks, the two fragments can remain in contact at several points at once (e.g. a shared face,
detected as several simultaneous `VertexVertex`/`VertexEdge`/`VertexFace`/`EdgeEdge` interactions between the same
pair of particles). Left untouched, each of these sub-contacts applies the full `kn`/`kt` stiffness, so the pair ends
up stiffer than a single contact between two particles of the same shape.

The `number_weight_contact_polyhedron` operator (no parameter) corrects this. For every active (overlapping)
particle-particle polyhedron contact, it computes a weight $w_{ij} = 1 / N_{ij}$, where $N_{ij}$ is the number of
simultaneously active contacts between the same pair of particles $(i, j)$. This weight is stored on the interaction
and scales `kn`/`kt` down in `contact_polyhedron`. Pairs with a single active contact get $w_{ij} = 1$.

!!! note

    This operator duplicates the geometric contact detection of `contact_polyhedron`. Only add it to fragmentation
    simulations where several simultaneous contacts between the same pair are expected right after rupture: most
    simulations have at most one active contact per pair and do not need it.

Add it to `compute_force`, before `contact_polyhedron` (or `contact_multimat_polyhedron`):

```yaml linenums="1"
compute_force:
  - gravity_force:
     gravity: [0, 0, -9.81]
  - number_weight_contact_polyhedron
  - contact_multimat_polyhedron
  - inner_bond_polyhedron
```

## Examples

See the [two fragments](../../Tutorials/polyhedra_examples.md#example-7-fragmentation-with-two-fragments) and
[impact](../../Tutorials/polyhedra_examples.md#example-8-impact-of-a-sphere) examples.
