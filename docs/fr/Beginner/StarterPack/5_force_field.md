---
icon: lucide/magnet
---

# Champ de forces

Le batch `compute_force`, appelé à chaque pas de temps par le schéma numérique, calcule les forces et les moments
appliqués aux particules :

```yaml linenums="1"
compute_force:
  - gravity_force
  - contact_sphere:
     config: { kn: 1000, kt: 1000, kr: 0.0, mu: 0.1, damp_rate: 0.999 }
     config_driver: { kn: 1000, kt: 800, kr: 0.0, mu: 0.3, damp_rate: 0.999 }
```

- `gravity_force` applique $\mathbf{f} = m\,\mathbf{g}$, avec $\mathbf{g} = (0, 0, -9.807)$ par défaut.
- `contact_sphere` applique la loi de contact `hooke` entre sphères (`config`) et entre sphères et drivers
  (`config_driver`).

| Paramètre | Description |
| :--- | :--- |
| `kn` | raideur normale |
| `kt` | raideur tangentielle |
| `kr` | raideur de résistance au roulement |
| `mu` | coefficient de frottement |
| `damp_rate` | taux d'amortissement de la force normale |

Avec des polyèdres, l'opérateur est `contact_polyhedron`. Voir [Champ de forces](../../User/ForceField/index.md) pour
les autres lois de contact (Hertz, cohésion, DMT), les paramètres multi-matériaux et les forces extérieures.
