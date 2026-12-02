---
icon: lucide/cylinder
---

# Tambour tournant / cylindre

Le driver cylindre représente un cylindre infini, éventuellement en rotation autour de son axe. Il est défini par son
centre, son axe, son rayon, sa vitesse et sa vitesse angulaire.

<figure markdown="span">
  ![Tambour tournant](../../../en/images/rotating_drum_end.png){ width="400" }
</figure>

## `register_cylinder`

| Paramètre | Description |
| :--- | :--- |
| `id` | indice du driver |
| `state` | état du cylindre : `radius` et `center` (requis), `axis`, `vel` (défaut `[0,0,0]`), `vrot` (défaut `[0,0,0]`), `rv`, `ra` |
| `params` | paramètres de mouvement, défaut `{ motion_type: STATIONARY }` |

`axis` indique les directions qui forment la section du cylindre : `[1, 0, 1]` donne un cylindre infini selon $y$.

### `STATIONARY`

```yaml linenums="1"
- register_cylinder:
   id: 0
   state: {center: [2.5, 2.5, 2.5], axis: [1, 0, 1], radius: 4}
   params: { motion_type: STATIONARY }
```

Un tambour tournant n'est autre qu'un cylindre fixe doté d'une vitesse angulaire, par exemple `vrot: [0, 0.5, 0]`.

### `SHAKER`

```yaml linenums="1"
- register_cylinder:
   id: 0
   state: {center: [25, 25, 25], axis: [1, 0, 1], radius: 25}
   params: { motion_type: SHAKER, amplitude: 0.5, omega: 1., shaker_dir: [0, 0, 1] }
```

Exemple : `example/spheres/shaker_cylinder/shaker_cylinder.msp`.
