---
icon: lucide/magnet
---

# Champ de forces

Le batch `compute_force`, que le schéma numérique appelle à chaque pas de temps, calcule les forces et les moments
exercés sur les particules :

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

Pour des polyèdres, l'opérateur correspondant est `contact_polyhedron`. Les autres lois de contact (Hertz, cohésion,
DMT), les paramètres multi-matériaux et les forces extérieures sont décrits dans
[Champ de forces](../../User/ForceField/index.md).
