---
icon: material/puzzle-outline
---

# Fragmentation

`exaDEM` peut modéliser un grain comme un assemblage de plusieurs sphéro-polyèdres (fragments) collés entre eux, et
laisser cet assemblage se rompre quand la liaison entre deux fragments est trop sollicitée. Cette page décrit le
mécanisme (pré-découpage, collage, rupture des interfaces), la loi de force cohésive d'une liaison intacte, et la
stratégie optionnelle qui garde une raideur de contact cohérente juste après la rupture d'une liaison.

## Mécanisme

Les grains sont pré-découpés en petits polyèdres, et des ressorts sont ajoutés entre sommets opposés pour coller leurs
faces. Pour utiliser cette fonctionnalité, incluez `config_fragmentation.msp` à la place de `config_polyhedra.msp`.

<figure markdown="span">
  ![Fragmentation](../../../en/images/fragmentation_pic.png){ width="700" }
</figure>

Les particules se collent quand la distance entre sommets opposés est inférieure à `sticking_threshold` (par exemple
`1.e-04`), fixé dans le bloc `global` avec `apply_particle_sticking: true`.

<figure markdown="span">
  ![Seuil de collage](../../../en/images/sticking_threshold.png){ width="350" }
</figure>

À chaque pas de temps, `exaDEM` vérifie chaque interface — un ensemble d'interactions `InnerBond` (type 13, voir les
[types d'interactions](../Particles/polyhedra.md#interactions)) — pour savoir si l'énergie libérée dépasse un seuil qui
dépend de la surface collée et d'un paramètre `g`.

<figure markdown="span">
  ![Deux fragments](../../../en/images/two_fragments.gif){ width="600" }
</figure>

Quand une interface se rompt, ses interactions sont supprimées et les listes d'interactions sont reconstruites. Deux
particules collées par une interface ne peuvent pas avoir en même temps un autre type de contact (sommet-sommet,
sommet-arête, ...).

## Forces des liaisons internes

La loi `inner_bond_force` modélise une **liaison cohésive** entre deux faces de polyèdres en contact. Elle combine une
force **normale** élastique linéaire et visqueuse, une force **tangentielle** élastique linéaire cumulée sur l'histoire
du contact, et un **critère de rupture** qui casse la liaison quand l'énergie élastique stockée dépasse un seuil propre
au matériau.

Avec le recouvrement $\delta = d_n - d_{n0}$ et la vitesse normale relative $v_n$ :

$$
f_n = -k_n\, w\, \delta + \gamma\, v_n, \qquad f_t = w\, k_t\, \mathbf{t_{ds}}
$$

où $w$ est le poids de l'interaction et $\gamma$ le coefficient d'amortissement visqueux déduit de `damp_rate`. Les
énergies élastiques stockées (en traction uniquement) sont :

$$
E_n = \tfrac12\, w\, k_n\, \delta^2, \qquad E_t = \tfrac12\, w\, k_t\, \lVert \mathbf{t_{ds}} \rVert^2
$$

### Paramètres

| Nom | Unité | Description |
| :--- | :--- | :--- |
| `kn` | force/longueur | raideur normale |
| `kt` | force/longueur | raideur tangentielle |
| `damp_rate` | – | taux d'amortissement normal |
| `g` | énergie/surface | taux de restitution d'énergie de rupture en **mode mixte**, exclusif de `gn`/`gt` ; rupture quand $E_n + E_t > 2\,A\,g$ |
| `gn` | énergie/surface | taux de restitution d'énergie normal en **modes séparés** (nécessite `gt`) ; rupture quand $E_n > 2\,A\,g_n$ |
| `gt` | énergie/surface | taux de restitution d'énergie tangentiel en **modes séparés** (nécessite `gn`) ; rupture quand $E_t > 2\,A\,g_t$ |

!!! note

    Exactement un mode de rupture doit être configuré : `g` seul (mode mixte), ou `gn` avec `gt` (modes séparés). Les
    mélanger, ou n'en donner aucun, est refusé à la lecture du jeu de données.

### Utilisation

Configuration unique (sans groupes) :

=== "Mode mixte"

    ```yaml linenums="1"
    inner_bond_params:
      kn: 10000 N/m
      kt: 8000 N/m
      damp_rate: 0.1
      g: 5.0 J/m^2
    ```

=== "Modes séparés"

    ```yaml linenums="1"
    inner_bond_params:
      kn: 10000 N/m
      kt: 8000 N/m
      damp_rate: 0.1
      gn: 5.0 J/m^2
      gt: 2.0 J/m^2
    ```

Avec plusieurs groupes, `inner_bond_params` prend une entrée par paire `(group1[p], group2[p])`, dans des listes
parallèles :

!!! info

    Depuis exaDEM 1.2.3, les paires sont définies par `group1`/`group2` (groupes de particules) au lieu des anciens
    `mat1`/`mat2` (noms de types). Les groupes sont affectés avec le paramètre `group` de `set_fields` ou avec
    `set_group`.

```yaml linenums="1"
- inner_bond_params:
   group1:    [      0,     0,     1 ]
   group2:    [      0,     1,     1 ]
   kn:        [   5000, 10000, 15000 ]
   kt:        [   4000,  8000, 12000 ]
   damp_rate: [  0.999, 0.999, 0.999 ]
   gn:        [   1e-5,  1e-5,  1e-5 ]
   gt:        [   1e-5,  1e-5,  1e-5 ]

# ou, en mode mixte pour toutes les paires :
- inner_bond_params:
   group1:    [      0,     1 ]
   group2:    [      0,     1 ]
   kn:        [   5000, 15000 ]
   kt:        [   4000, 12000 ]
   damp_rate: [  0.999, 0.999 ]
   g:         [   1e-5,  1e-5 ]
```

Opérateurs associés :

- `stick_polyhedra` construit les interactions de liaison interne et calcule, pour chaque face collée, le terme de
  surface du critère de rupture ;
- `apply_interface_fracture_criterion` applique le mode configuré (mixte ou séparé) pour décider si une interface
  collée se rompt.

## Raideur de contact pondérée après rupture

Quand une liaison interne se rompt, les deux fragments peuvent rester en contact en plusieurs points à la fois (par
exemple une face commune, détectée comme plusieurs interactions simultanées `VertexVertex`/`VertexEdge`/`VertexFace`/
`EdgeEdge` entre la même paire de particules). Sans correction, chacun de ces sous-contacts applique la raideur
`kn`/`kt` complète, et la paire devient plus raide qu'un contact unique entre deux particules de même forme.

L'opérateur `number_weight_contact_polyhedron` (sans paramètre) corrige cela. Pour chaque contact polyèdre-polyèdre
actif (avec recouvrement), il calcule un poids $w_{ij} = 1 / N_{ij}$, où $N_{ij}$ est le nombre de contacts actifs
simultanés entre la même paire de particules $(i, j)$. Ce poids est stocké sur l'interaction et réduit `kn`/`kt` dans
`contact_polyhedron`. Les paires avec un seul contact actif ont $w_{ij} = 1$.

!!! note

    Cet opérateur duplique la détection géométrique des contacts de `contact_polyhedron`. Ne l'ajoutez qu'aux
    simulations de fragmentation où plusieurs contacts simultanés entre la même paire sont attendus juste après la
    rupture : la plupart des simulations ont au plus un contact actif par paire et n'en ont pas besoin.

Ajoutez-le à `compute_force`, avant `contact_polyhedron` (ou `contact_multimat_polyhedron`) :

```yaml linenums="1"
compute_force:
  - gravity_force:
     gravity: [0, 0, -9.81]
  - number_weight_contact_polyhedron
  - contact_multimat_polyhedron
  - inner_bond_polyhedron
```

## Exemples

Voir les exemples [deux fragments](../../Tutorials/polyhedra_examples.md#exemple-7-fragmentation-dun-grain-en-deux-fragments)
et [impact](../../Tutorials/polyhedra_examples.md#exemple-8-impact-dune-sphere).
