---
icon: lucide/shapes
---

# Particles

`exaDEM` handles two kinds of particles:

- [**Spheres**](spheres.md): one radius per particle, selected with `config_spheres.msp`;
- [**Sphero-polyhedra (R-shapes)**](polyhedra.md): vertices, edges and faces dilated by a Minkowski radius, read from
  shape files, selected with `config_polyhedra.msp`.

Both share the same particle fields (position, velocity, mass, radius, orientation, angular velocity, inertia, type,
group, stress, ...) and the same interaction structure. The fields are initialized with the
[field operators](fields.md), and a group of particles can be driven as a rigid [frame](frame.md).
