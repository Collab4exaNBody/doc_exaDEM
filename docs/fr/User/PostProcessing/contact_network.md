---
icon: material/graph-outline
---

# Réseau de contacts

Le réseau de contacts permet de visualiser les contacts dans ParaView : chaque contact actif y apparaît comme un
segment portant la force normale calculée par la loi de contact. Il est écrit en même temps que les autres fichiers
ParaView lorsque `enable_contact_network` vaut `true` :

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

    - Il est possible d'écrire d'autres grandeurs par contact : modifiez le `StorageType` de la structure
      `NetworkFunctor`, renseignez-le dans son opérateur
      `() (exaDEM::Interaction* I, const size_t offset, const size_t size)`, puis ajoutez le champ correspondant dans
      `write_pvtp` et `write_vtp`.
    - L'opérateur est rapide et rarement appelé ; il n'est toutefois pas parallélisé avec OpenMP, le réseau étant
      stocké dans une `std::map`.
