---
icon: lucide/cylinder
---

# Drivers

Un **driver** est un objet de grande taille — paroi, cylindre, boule ou maillage — que le code traite différemment des
particules. Les drivers sont déclarés dans le batch `setup_drivers`, chacun avec un identifiant `id` unique :

```yaml linenums="1"
setup_drivers:
  - register_cylinder:
     id: 0
     state: {radius: 10, center: [10, 10, 10], axis: [1, 0, 1], vrot: [0, 0.5, 0]}
     params: { motion_type: STATIONARY }
```

Le cylindre est infini selon l'axe dont la composante vaut `0` dans `axis` (ici `y`) et tourne à la vitesse angulaire
`vrot` (en rad/s). `STATIONARY` signifie que le driver ne se translate pas, ce qui ne l'empêche pas de tourner.

Au démarrage du calcul, `print_drivers` affiche la liste des drivers :

```text
==================== Driver Configurations =======================
===== Summary
Drivers Stats
Number of drivers: 1
Number of Cylinders: 1
...
```

Tous les types de drivers et de mouvements sont décrits dans [Drivers](../../User/Drivers/index.md).
