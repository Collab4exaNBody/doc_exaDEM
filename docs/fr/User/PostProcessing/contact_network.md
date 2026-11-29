---
icon: material/graph-outline
---

# Réseau de contacts

Le réseau de contacts affiche les contacts dans ParaView : chaque contact actif est un segment portant la force normale
calculée par la loi de contact. Il est écrit avec les autres fichiers ParaView quand `enable_contact_network` est vrai :

```yaml linenums="1"
global:
  enable_contact_network: true
```

## `dump_contact_network`

| Paramètre | Description |
| :--- | :--- |
| `filename` | nom du fichier ParaView |
| `timestep` | pas courant |

```yaml linenums="1"
- timestep_paraview_file: "ParaviewOutputFiles/contact_network_%010d"
- dump_contact_network
```

216 polyèdres après une chute dans un cylindre : la simulation (à gauche) et le réseau de contacts (à droite) :

<figure markdown="span">
  ![Réseau de contacts](../../../en/images/contact_network_example.png){ width="600" }
</figure>

Voir aussi le tutoriel des [hexapodes dans un tambour tournant](../../Tutorials/hexapod_drum.md).

!!! note "Étendre l'opérateur"

    - D'autres valeurs par contact peuvent être écrites : changez le `StorageType` de la structure `NetworkFunctor`,
      remplissez-le dans son opérateur `() (exaDEM::Interaction* I, const size_t offset, const size_t size)`, puis
      ajoutez un champ dans `write_pvtp` et dans `write_vtp`.
    - L'opérateur est rapide et rarement appelé, mais il n'est pas parallélisé avec OpenMP, car le réseau est stocké
      dans une `std::map`.
