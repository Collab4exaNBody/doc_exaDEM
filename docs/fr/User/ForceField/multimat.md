---
icon: material/layers-triple-outline
---

# Multi-matériaux

Avec les opérateurs `singlemat`, la loi de contact applique les mêmes paramètres à toutes les interactions. En mode
`multimat`, les paramètres dépendent des **groupes** des deux particules en interaction, ou du driver concerné pour un
contact particule-driver.

!!! note

    Pour la loi `hooke`, contrairement à d'autres codes DEM, les coefficients ne sont **pas** déduits de propriétés
    matériaux (coefficient de Poisson, module d'Young). Pour la loi `hertz` en revanche, la force normale découle du
    module d'Young et du coefficient de Poisson de chaque groupe ; voir
    [Paramètres de contact de Hertz](#parametres-de-contact-de-hertz).

!!! info "Groupes (depuis exaDEM 1.2.3)"

    Les paramètres multi-matériaux sont désormais indexés par le `group` (un champ entier des particules) et non plus
    par le `type`. La forme (`type`) est ainsi découplée de la loi de contact (`group`), et plusieurs types peuvent
    partager un même groupe. Les groupes s'affectent avec le paramètre `group` de `set_fields` ou avec `set_group` ;
    voir
    [Champs des particules](../Particles/fields.md). Les anciens paramètres `mat1`/`mat2`/`mat` (noms de types) sont
    remplacés par `group1`/`group2`/`group`.

Utilisez l'un des opérateurs `contact_multimat_[*]_[*]_[*]` :

=== "Polyèdres"

    ```yaml linenums="1"
    compute_force:
      - gravity_force
      - contact_multimat_polyhedron
    ```

=== "Sphères"

    ```yaml linenums="1"
    compute_force:
      - gravity_force
      - contact_multimat_sphere
    ```

=== "Sphères, loi de Hertz"

    ```yaml linenums="1"
    compute_force:
      - gravity_force
      - contact_sphere_hertz_none
    ```

Les exemples ci-dessous définissent les paramètres pour deux groupes (**0** et **1**) et un driver d'identifiant
**0**.

## Paramètres particule-particule

`multimat_contact_params` définit les paramètres de contact entre groupes de particules. Chaque liste contient une
valeur par paire de groupes.

| Paramètre | Description |
| :--- | :--- |
| `group1` | premier groupe de chaque paire |
| `group2` | second groupe de chaque paire |
| `kn` | raideur normale |
| `kt` | raideur tangentielle |
| `kr` | raideur de résistance au roulement |
| `mu` | coefficient de frottement |
| `damprate` | taux d'amortissement |
| `default_config` | jeu de paramètres appliqué à toutes les paires non listées |
| `n_groups` | nombre de groupes (entrée/sortie, depuis la 1.2.3). En général non donné : il est alors déduit de `group1`/`group2` (plus grand indice + 1). S'il a été fixé en amont (par exemple par `set_group`), il est vérifié par rapport à `group1`/`group2`, et un `default_config` doit couvrir les paires non listées |

```yaml linenums="1"
- multimat_contact_params:
   group1:    [      0,     0,     1 ]
   group2:    [      0,     1,     1 ]
   kn:        [   5000, 10000, 15000 ]
   kt:        [   4000,  8000, 12000 ]
   kr:        [    0.0,   0.0,   0.0 ]
   mu:        [    0.1,   0.2,   0.3 ]
   damprate:  [  0.999, 0.999, 0.999 ]
```

Avec `default_config` :

```yaml linenums="1"
- multimat_contact_params:
   group1:    [      0 ]
   group2:    [      0 ]
   kn:        [   5000 ]
   kt:        [   4000 ]
   kr:        [    0.0 ]
   mu:        [    0.1 ]
   damprate:  [  0.999 ]
   default_config: { kn: 15000, kt: 12000, kr: 0.0, mu: 0.3, damp_rate: 0.999 }
```

Exemple complet : [`rotating-multimat.msp`](https://github.com/Collab4exaNBody/exaDEM/blob/main/example/polyhedra/multimat/rotating-multimat.msp).

## Paramètres particule-driver

`drivers_contact_params` définit les paramètres de contact entre les groupes de particules et les drivers. Chaque
liste contient une valeur par paire (groupe, driver).

| Paramètre | Description |
| :--- | :--- |
| `group` | groupe de particules de chaque paire |
| `driver_id` | driver de chaque paire |
| `kn`, `kt`, `kr`, `mu`, `damprate` | comme ci-dessus |
| `default_config` | jeu de paramètres appliqué à toutes les paires non listées |

```yaml linenums="1"
- drivers_contact_params:
   group:     [      0,     1 ]
   driver_id: [      0,     0 ]
   kn:        [  10000, 15000 ]
   kt:        [   8000, 12000 ]
   kr:        [    0.0,   0.1 ]
   mu:        [    0.5,   0.5 ]
   damprate:  [  0.999, 0.999 ]
```

!!! note

    Tout driver ajouté à une simulation multi-matériaux doit disposer de paramètres de contact avec les groupes de
    particules.

## Paramètres de contact de Hertz

La loi `hertz` dispose de ses propres opérateurs de paramètres, `multimat_contact_params_hertz` (particule-particule)
et `drivers_contact_params_hertz` (particule-driver), qui remplacent `multimat_contact_params` et
`drivers_contact_params` lorsque l'on utilise les opérateurs `contact_sphere_hertz_[*]`. Il n'y a pas de `kn` : la
force normale est déterminée par le module d'Young réduit $E^*$ de chaque paire, calculé à partir du module d'Young et
du coefficient de Poisson des matériaux
(voir [la loi `hertz`](contact_laws.md#hertz-force-normale-elastique-non-lineaire-spheres)). Les autres paramètres ont
le même sens que pour la loi `hooke`.

### `multimat_contact_params_hertz`

Les matériaux (`young`, `poisson`) sont donnés **par groupe** (une valeur par groupe), et $E^*$ est calculé pour
chaque paire de groupes. Les autres listes contiennent une valeur par paire de groupes déclarée.

| Paramètre | Description |
| :--- | :--- |
| `group1`, `group2` | groupes de chaque paire |
| `young` | module d'Young de chaque groupe (une valeur par groupe), nécessite `poisson` |
| `poisson` | coefficient de Poisson de chaque groupe (une valeur par groupe), nécessite `young` |
| `kt` | raideur tangentielle (par paire, requis) |
| `kr` | raideur de résistance au roulement (par paire, optionnel, défaut 0) |
| `mu` | coefficient de frottement (par paire, requis) |
| `damprate` | taux d'amortissement $\zeta$ (par paire, requis) |
| `fc`, `dncut` | seuil de force et distance de coupure de la cohésion (par paire, optionnels, à définir ensemble) |
| `gamma` | énergie d'adhésion DMT par unité de surface (par paire, optionnel, défaut 0) |
| `default_config` | jeu de paramètres appliqué à toutes les paires non listées (voir ci-dessous) |
| `n_groups` | nombre de groupes (entrée/sortie), comme dans `multimat_contact_params` |
| `verbosity` | affiche le tableau des paramètres, `false` par défaut |

```yaml linenums="1"
- multimat_contact_params_hertz:
   group1:    [      0,     0,     1 ]
   group2:    [      0,     1,     1 ]
   young:     [   70e9, 200e9 ]
   poisson:   [   0.33,  0.30 ]
   kt:        [   4000,  8000, 12000 ]
   kr:        [    0.0,   0.0,   0.0 ]
   mu:        [    0.1,   0.2,   0.3 ]
   damprate:  [  0.999, 0.999, 0.999 ]
```

`default_config` est un jeu unique de paramètres comprenant les clés `kt`, `kr`, `mu`, `damp_rate` (et, en option,
`fc`/`dncut` et `gamma`), ainsi que soit `estar` (le module d'Young réduit, donné directement), soit `young` et
`poisson` (le contact est alors celui de deux particules de ce matériau).

### `drivers_contact_params_hertz`

Les matériaux des groupes sont repris de `multimat_contact_params_hertz`, qui doit donc être appelé auparavant avec
`young` et `poisson` ; ceux des drivers sont donnés par `driver_young` et `driver_poisson` (une valeur par driver).

| Paramètre | Description |
| :--- | :--- |
| `group`, `driver_id` | paires (groupe, driver) |
| `driver_young` | module d'Young de chaque driver (une valeur par driver), nécessite `driver_poisson` |
| `driver_poisson` | coefficient de Poisson de chaque driver (une valeur par driver), nécessite `driver_young` |
| `kt`, `kr`, `mu`, `damprate`, `fc`, `dncut`, `gamma` | comme dans `multimat_contact_params_hertz`, une valeur par paire |
| `default_config` | jeu de paramètres appliqué à toutes les paires non listées |
| `verbosity` | affiche le tableau des paramètres, `false` par défaut |

```yaml linenums="1"
- drivers_contact_params_hertz:
   group:          [      0,     1 ]
   driver_id:      [      0,     0 ]
   kt:             [   8000, 12000 ]
   kr:             [    0.0,   0.1 ]
   mu:             [    0.5,   0.5 ]
   damprate:       [  0.999, 0.999 ]
   driver_young:   [ 200e9 ]
   driver_poisson: [  0.30 ]
```

!!! note

    Un driver rigide (un plan, par exemple) se modélise avec un très grand module d'Young, tel que
    `driver_young: [ 1.e40 ]` ; on obtient alors $E^* = E / (1 - \nu^2)$, où $E$ et $\nu$ caractérisent le matériau de
    la particule.

!!! note

    Les opérateurs `contact_sphere_hertz_[*]` arrêtent la simulation si $E^*$ n'est pas défini pour une paire de
    groupes (`young` et `poisson` absents de `multimat_contact_params_hertz`), et affichent un simple avertissement
    s'il manque pour une paire (groupe, driver).

## Vérifier les groupes

`check_group_completeness` (depuis la 1.2.3, sans paramètre) vérifie que le nombre de groupes configuré dans
`multimat_cp` (par `multimat_contact_params` et/ou `drivers_contact_params`) ou dans `multimat_hertz_cp` (par
`multimat_contact_params_hertz` et/ou `drivers_contact_params_hertz`) couvre bien le plus grand indice `group` présent
parmi les particules. La simulation s'arrête si une particule appartient à un groupe dépourvu de paramètres de
contact.

```yaml
- check_group_completeness
```

!!! note

    Cet opérateur ne fait rien tant que ni `multimat_cp` ni `multimat_hertz_cp` n'existe : on peut donc le placer
    n'importe où après les opérateurs de paramètres de contact, en général juste avant `compute_force`.
