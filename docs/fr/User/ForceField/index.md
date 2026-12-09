---
icon: lucide/magnet
---

# Champ de forces

Le champ de forces regroupe les opérateurs qui calculent les forces s'exerçant sur les particules : forces de contact,
gravité et autres forces extérieures. Ces opérateurs sont appelés dans le batch `compute_force` du schéma numérique.

- [**Lois de contact**](contact_laws.md) — les lois `hooke`, `hertz`, `cohesive` et `dmt`
- [**Opérateurs de loi de contact**](contact_operators.md) — choisir une loi et fixer ses paramètres
- [**Multi-matériaux**](multimat.md) — paramètres de contact par groupe de particules et par driver
- [**Vérification de la loi de Hertz**](hertz_verification.md) — cas tests d'impact normal
- [**Forces extérieures**](external_forces.md) — gravité, traînée quadratique, force d'un fluide sur grille
- [**Mouvement brownien**](brownian_motion.md) — thermostat de Langevin : traînée de Stokes et force aléatoire thermique

La loi des liaisons cohésives entre les fragments d'un même grain est décrite dans
[Fragmentation](../Fragmentation/index.md#forces-des-liaisons-internes).

```yaml linenums="1"
compute_force:
  - gravity_force
  - contact_sphere:
     config: { kn: 100000, kt: 100000, kr: 0.1, mu: 0.9, damp_rate: 0.9 }
```
