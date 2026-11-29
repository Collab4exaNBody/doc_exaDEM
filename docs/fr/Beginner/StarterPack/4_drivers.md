---
icon: lucide/cylinder
---

# Drivers

Un **driver** est un objet de grande taille traité différemment des particules : une paroi, un cylindre, une boule ou
un maillage. Les drivers sont enregistrés dans le batch `setup_drivers`, chacun avec un `id` unique :

```yaml linenums="1"
setup_drivers:
  - register_cylinder:
     id: 0
     state: {radius: 10, center: [10, 10, 10], axis: [1, 0, 1], vrot: [0, 0.5, 0]}
     params: { motion_type: STATIONARY }
```

Le cylindre est infini selon l'axe dont la composante vaut `0` dans `axis` (ici `y`), et tourne à la vitesse `vrot`
(rad/s). `STATIONARY` signifie que le driver ne se translate pas ; il peut tout de même tourner.

Au début du calcul, `print_drivers` affiche les drivers :

```text
==================== Driver Configurations =======================
===== Summary
Drivers Stats
Number of drivers: 1
Number of Cylinders: 1
...
```

Voir [Drivers](../../User/Drivers/index.md) pour tous les types de drivers et de mouvements.
