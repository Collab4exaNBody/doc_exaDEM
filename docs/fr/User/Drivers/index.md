---
icon: material/cylinder
---

# Drivers

## Qu'est-ce qu'un driver ?

Dans `exaDEM`, un **driver** est un objet de grande taille — paroi, cylindre, boule, maillage — que le code traite
différemment des particules. Les structures de données et la parallélisation sont en effet optimisées pour des
particules de tailles comparables ; par leur taille et leurs propriétés, les drivers demandent un traitement à part.
Une simulation peut compter autant de drivers que nécessaire, rangés dans une liste, pour définir des conditions aux
limites et des obstacles.

<div class="center-table" markdown>

| Nom | Type de driver | Opérateur | Page |
| :--- | :--- | :--- | :--- |
| Cylindre | `CYLINDER` | `register_cylinder` | [Cylindre](cylinder.md) |
| Paroi / surface | `SURFACE` | `register_surface` | [Surface](surface.md) |
| Boule / sphère | `BALL` | `register_ball` | [Boule](ball.md) |
| RShape (maillage) | `RShapeDriver` | `register_stl_mesh` / `register_rshape` | [RShape](rshape.md) |
| Non défini | `UNDEFINED` | – | |

</div>

!!! note

    Avec des lois de contact multi-matériaux, chaque driver doit disposer de paramètres de contact avec les groupes de
    particules, définis par [`drivers_contact_params`](../ForceField/multimat.md#parametres-particule-driver). Avec
    des lois mono-matériau, ces paramètres sont donnés par `config_driver`.

## Ajouter un driver

Les drivers se déclarent dans le batch `setup_drivers` (`nop` par défaut), chacun avec un identifiant `id`. Déclarer
un driver avec un identifiant déjà utilisé remplace le précédent.

```yaml linenums="1"
setup_drivers:
  - register_cylinder:
     id: 0
     state: {center: [10, 3.75, 10], axis: [1, 0, 1], radius: 16}
     params: { motion_type: STATIONARY }
  - register_surface:
     id: 1
     state: {normal: [0, 0, 1], offset: -0.5}
     params: { motion_type: STATIONARY }
```

Les contacts avec les drivers sont des interactions à part entière (types 4 à 12) : construites par `nbh_sphere` /
`nbh_polyhedron`, elles sont traitées par les opérateurs de contact au même titre que les interactions
particule-particule. Le répertoire `example` contient un cas test pour chaque type de driver.

## Types de mouvement

Les paramètres communs à tous les drivers (classe `Driver_params`) indiquent surtout au schéma d'intégration en temps
comment le driver doit se déplacer. Ils se renseignent dans le slot `params`.

<div class="center-table" markdown>

| Type de mouvement | Description |
| :--- | :--- |
| `STATIONARY` | pas de translation ; les rotations sont autorisées |
| `LINEAR_MOTION` | mouvement rectiligne à vitesse constante |
| `COMPRESSIVE_FORCE` | mouvement piloté par une contrainte de compression, selon le type de driver |
| `LINEAR_FORCE_MOTION` | mouvement linéaire piloté par une force constante plus la force résultante de l'échantillon |
| `FORCE` | mouvement général dû aux forces appliquées : le driver se comporte comme une particule (R-shape) |
| `LINEAR_COMPRESSIVE_MOTION` | mouvement linéaire piloté par une contrainte de compression |
| `TABULATED` | mouvement défini par des positions tabulées |
| `SHAKER` | mouvement oscillant, qui imite un mécanisme vibrant |
| `PENDULUM_MOTION` | balancement autour d'un point de suspension |
| `EXPRESSION` | vitesse ou vitesse angulaire données par des expressions analytiques ([tinyexpr](https://github.com/codeplea/tinyexpr)) |

| Driver | `STATIONARY` | `LINEAR_MOTION` | `COMPRESSIVE_FORCE` | `LINEAR_FORCE_MOTION` | `FORCE` | `LINEAR_COMPRESSIVE_MOTION` | `TABULATED` | `SHAKER` | `PENDULUM_MOTION` | `EXPRESSION` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Cylindre | ✔ | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ | ✘ | ✘ |
| Surface | ✔ | ✔ | ✘ | ✘ | ✘ | ✔ | ✘ | ✔ | ✔ | ✘ |
| Boule | ✔ | ✔ | ✔ | ✘ | ✘ | ✘ | ✔ | ✘ | ✘ | ✘ |
| RShape | ✔ | ✔ | ✘ | ✔ | ✘ | ✔ | ✔ | ✔ | ✘ | ✔ |

</div>

Tous les types de mouvement sont intégrés par un schéma de Verlet vitesse. Les positions, forces ou vitesses se
calculent comme suit :

=== "`STATIONARY`"

    $$
    P = P, \qquad V = 0
    $$

    avec $P$ la position du driver et $V$ sa vitesse.

=== "`LINEAR_MOTION`"

    $$
    V = M_{vector}\, C_{velocity}
    $$

    avec $M_{vector}$ le vecteur de mouvement et $C_{velocity}$ la vitesse constante.

=== "`COMPRESSIVE_FORCE`"

    Pour une boule, c'est le rayon $R$ qui évolue, avec une vitesse $R_{velocity}$ et une accélération
    $R_{acceleration}$ :

    $$
    R_{acceleration} = \frac{F_{driver} - \sigma\, S - damprate\, R_{velocity}}{0.5\, m_{system}}
    $$

    avec $S$ la surface du driver, $m_{system}$ la masse du système et $damprate$ le taux d'amortissement.

=== "`LINEAR_FORCE_MOTION`"

    $$
    F = \left( F_{driver} \cdot M_{vector} + C_F \right) M_{vector}
    $$

    avec $F_{driver}$ la somme des forces appliquées par les particules sur le driver, $C_F$ la force constante et
    $M_{vector}$ le vecteur de mouvement.

=== "`FORCE`"

    $$
    F = F_{driver} + gravity
    $$

    avec $F_{driver}$ la somme des forces appliquées par les particules sur le driver.

=== "`LINEAR_COMPRESSIVE_MOTION`"

    $$
    F = \left( M_{vector} \cdot F_{driver} - \sigma\, S - damprate\, V \right) M_{vector}
    $$

    avec $V$ la vitesse du driver, $S$ sa surface, $damprate$ le taux d'amortissement et $M_{vector}$ le vecteur de
    mouvement.

=== "`SHAKER`"

    $$
    C = A \sin(\omega T)\, N_{shaker} + C_{initial}, \qquad V = \omega A \cos(\omega T)\, N_{shaker}
    $$

    avec $C$ le centre du driver, $C_{initial}$ le centre initial, $T = t -$ `motion_start_threshold`, $N_{shaker}$ la
    direction de vibration, $A$ l'amplitude et $\omega$ la fréquence.

=== "`PENDULUM_MOTION`"

    <figure markdown="span">
      ![Pendule](../../../en/images/pendulum_scheme.png){ width="350" }
    </figure>

    $$
    B_t = A \sin(\omega T)\, D + B_0, \qquad V = 0
    $$

    avec $B_0$ la position initiale, $B_t$ la position courante à $T = t -$ `motion_start_threshold`, $D$ la direction
    du balancement, $A$ l'amplitude, $\omega$ la fréquence, $Anchor$ le point d'ancrage (fixe, toujours situé sur la
    surface) et $N$ la normale de la surface, c'est-à-dire la nouvelle orientation de l'objet.

=== "`EXPRESSION`"

    $$
    V = Formula(t), \qquad V_{rot} = Formula(t)
    $$

    avec $V$ la vitesse et $V_{rot}$ la vitesse angulaire du driver. Les expressions sont données dans l'entrée `expr`
    (`Driver_expr`) du slot `params`.

Mots-clés du slot `params` :

<div class="center-table" markdown>

| Mot-clé | Symbole |
| :--- | :---: |
| `motion_type` | |
| `motion_vector` | $M_{vector}$ |
| `const_vel` | $C_{velocity}$ |
| `const_force` | $C_F$ |
| `sigma` | $\sigma$ |
| `damprate` | $damprate$ |
| `amplitude` | $A$ |
| `omega` | $\omega$ |
| `shaker_dir` | $N_{shaker}$ |
| `pendulum_anchor_point` | $Anchor$ |
| `pendulum_initial_position` | $B_0$ |
| `pendulum_swing_dir` | $D$ |
| `motion_start_threshold`, `motion_end_threshold` | temps de début et de fin du mouvement |
| `time`, `positions` | mouvement tabulé |
| `expr` | expressions de `EXPRESSION` |

</div>

## Pour aller plus loin

- [Changer le type de mouvement en cours de calcul](modify_motion.md)
- [Reprise et affichage des drivers](io.md)
- [Enregistrer des grandeurs des drivers dans un fichier](extractor.md)
- [Opérateurs avancés](advanced.md)
