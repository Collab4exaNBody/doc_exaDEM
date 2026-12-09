---
icon: lucide/magnet
---

# Force Field

The force field gathers the operators that compute the forces acting on the particles: contact forces, gravity, and
other external forces. They are called in the `compute_force` batch of the numerical scheme.

- [**Contact laws**](contact_laws.md) — the `hooke`, `hertz`, `cohesive` and `dmt` laws
- [**Contact law operators**](contact_operators.md) — how to select a law and set its parameters
- [**Multi-material**](multimat.md) — contact parameters per particle group and per driver
- [**Verification of the Hertz law**](hertz_verification.md) — normal impact benchmarks
- [**External forces**](external_forces.md) — gravity, quadratic drag, fluid grid force
- [**Brownian motion**](brownian_motion.md) — Langevin thermostat: Stokes drag and thermal random force

The cohesive bond law between the fragments of a grain is described in
[Fragmentation](../Fragmentation/index.md#inner-bond-forces).

```yaml linenums="1"
compute_force:
  - gravity_force
  - contact_sphere:
     config: { kn: 100000, kt: 100000, kr: 0.1, mu: 0.9, damp_rate: 0.9 }
```
