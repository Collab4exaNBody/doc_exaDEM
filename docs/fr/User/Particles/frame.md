---
icon: lucide/frame
---

# Cadre rigide

L'opérateur `compute_frame_velocity` pilote un groupe de particules (un *cadre*, par exemple le plateau de chargement
d'un essai mécanique) comme un corps rigide unique. Chaque composante de la vitesse du cadre peut être pilotée de deux
façons :

- un pilotage en `velocity` : la vitesse est imposée ;
- un pilotage en `force` : la vitesse est celle d'un corps rigide virtuel de masse $M$, soumis à une force cible :

$$
M \frac{dv}{dt} = F_{target}(t) + F_{specimen} - c\, v
$$

où $F_{specimen}$ est la somme des forces qui s'exercent sur les particules de la région du cadre (autrement dit, la
force exercée par l'échantillon sur le cadre), $F_{target}$ la force appliquée par la « machine » sur le cadre, et $c$
un coefficient d'amortissement visqueux. La vitesse est intégrée par un schéma d'Euler explicite, avec le pas de temps
de la simulation.

L'opérateur ne modifie **pas** les particules : il se contente de calculer le slot `frame_velocity`. Cette vitesse est
ensuite appliquée par les opérateurs existants `freeze_particles` et `set_velocity` (dont le slot `value` est relié à
`frame_velocity`).

## Paramètres

| Paramètre | Type | Défaut | Description |
| :--- | :---: | :---: | :--- |
| `region` | `ParticleRegionCSG` | *requis* | région du cadre, par exemple `TOP` ou `TOP or LEFT_UP` |
| `frame_mass` | `double` | *requis* | masse virtuelle $M$ du cadre (composantes pilotées en force) |
| `control_mode` | `vector<string>` | `[velocity, velocity, velocity]` | mode de pilotage de chaque composante (x, y, z) : `velocity` ou `force` |
| `imposed_velocity` | `Vec3d` | `[0,0,0]` | vitesse des composantes pilotées en vitesse |
| `target_force` | `Vec3d` | `[0,0,0]` | force appliquée **par la machine sur le cadre** (composantes pilotées en force) |
| `force_ramp_start` | `long` | `0` | pas auquel commence la montée linéaire de la force |
| `force_ramp_steps` | `long` | `0` | durée, en pas, de la montée linéaire de 0 à `target_force` (0 : force appliquée d'emblée) |
| `frame_damping` | `double` | `0` | coefficient d'amortissement visqueux $c$ |
| `frame_max_velocity` | `double` | `-1` | valeur absolue maximale de chaque composante pilotée en force (≤ 0 : pas de limite) |
| `frame_log_frequency` | `long` | `1000` | affiche l'état du cadre (particules, force cible, force de l'échantillon, vitesse) tous les n pas (≤ 0 : jamais) |
| `frame_velocity` | `Vec3d` (entrée/sortie) | | vitesse courante du cadre, c'est-à-dire l'état du corps virtuel ; elle est partagée par toutes les instances de l'opérateur, ce qui permet d'enchaîner plusieurs étapes de chargement sans discontinuité |
| `frame_force` | `Vec3d` (sortie) | | force exercée par l'échantillon sur le cadre ($F_{specimen}$) |

!!! note "Utilisation"

    - Placez `compute_frame_velocity` dans `compute_force`, **après** les opérateurs de contact et de liaisons
      internes (pour que les forces sur les particules soient complètes) et **avant** `freeze_particles` /
      `set_velocity`.
    - La `region` de `compute_frame_velocity` doit englober **toutes** les régions gelées et déplacées avec le cadre :
      une région déplacée mais exclue de la somme des forces ne serait pas en équilibre avec lui.
    - Les signes suivent la convention des forces : avec une force cible de $+F$ selon $y$ sur le cadre supérieur, la
      machine tire le cadre vers le haut (traction) et $F_{specimen}$ est alors négative.
    - Après une rupture brutale de l'échantillon, un cadre piloté en force n'est plus retenu et accélère librement.
      `frame_max_velocity` limite cet emballement ; il s'agit d'un artifice numérique, qu'il convient de mentionner
      lorsqu'il intervient.
    - Choix de $M$ et de $c$ : le cadre et l'échantillon forment un système masse-ressort de raideur $K$ (celle de
      l'échantillon). La période $2\pi\sqrt{M/K}$ doit être grande devant le pas de temps, et
      $c \approx 2\sqrt{K M}$ donne un amortissement critique.

## Exemples

=== "Compression (sphères)"

    Compression d'un échantillon par un cadre supérieur piloté en force, voir
    `example/spheres/impose_frame/movable_frame_force.msp` :

    ```yaml linenums="1"
    particle_regions:
      - FRAME: { bounds: [ [ -5., -5., 19.0 ], [ 15., 15., 25. ] ] }

    frame_box:
      - compute_frame_velocity:
          region: FRAME
          control_mode: [ velocity, velocity, force ]   # x, y, z
          target_force: [ 0., 0., -72. ]                # pousse le cadre vers -z
          imposed_velocity: [ 0., 0., 0. ]
          frame_mass: 1.0
          frame_log_frequency: 1000
      - freeze_particles: { region: FRAME }
      - apply_frame_velocity:
          rebind: { value: frame_velocity }
          body:
            - set_velocity: { region: FRAME }

    compute_force:
      - contact_singlemat_sphere_hooke_cohesive:
         ...
      - frame_box
    ```

=== "Traction (polyèdres)"

    Traction d'un bloc de polyèdres collés : cadre inférieur fixe, cadre supérieur piloté par une rampe de force selon
    $y$ :

    ```yaml linenums="1"
    particle_regions:
      - BOT: { bounds: [ [ -5., -5., -5. ], [ 15.,  3., 10. ] ] }
      - TOP: { bounds: [ [ -5., 17., -5. ], [ 15., 25., 10. ] ] }

    frame_traction:
      - compute_frame_velocity:
          region: TOP
          control_mode: [ velocity, force, velocity ]
          target_force: [ 0., 150., 0. ]
          force_ramp_start: 0
          force_ramp_steps: 100000
          frame_mass: 60.
          frame_damping: 3500.
          frame_max_velocity: 0.02
          frame_log_frequency: 200
      - freeze_particles: { region: TOP }
      - apply_frame_velocity:
          rebind: { value: frame_velocity }
          body:
            - set_velocity: { region: TOP }
      - freeze_particles: { region: BOT }

    compute_force:
      - contact_multimat_polyhedron
      - inner_bond_polyhedron
      - frame_traction
    ```

=== "Deux étapes de chargement"

    Une force latérale est d'abord appliquée progressivement, puis maintenue constante pendant qu'on impose une
    vitesse axiale. Les deux instances partagent le même état `frame_velocity`, et `target_force` /
    `force_ramp_steps` doivent avoir la même valeur dans les deux étapes :

    ```yaml linenums="1"
    eval_stage:
      rebind: { result: stage1 }
      body:
        - before_timestep: { end_at: 72000 }

    frame_stage1:
      condition: stage1
      body:
        - compute_frame_velocity:
            region: TOP or LEFT_UP
            control_mode: [ force, force, velocity ]
            target_force: [ 585., 0., 0. ]
            force_ramp_steps: 52000
            frame_mass: 60.
            frame_damping: 7000.
            frame_max_velocity: 0.02

    frame_stage2:
      condition: not stage1
      body:
        - compute_frame_velocity:
            region: TOP or LEFT_UP
            control_mode: [ force, velocity, velocity ]
            target_force: [ 585., 0., 0. ]
            imposed_velocity: [ 0., 0.002, 0. ]
            force_ramp_steps: 52000
            frame_mass: 60.
            frame_damping: 7000.
            frame_max_velocity: 0.02

    frame_loading:
      - eval_stage
      - frame_stage1
      - frame_stage2
      - freeze_particles: { region: TOP or LEFT_UP }
      - apply_frame_velocity:
          rebind: { value: frame_velocity }
          body:
            - set_velocity: { region: TOP or LEFT_UP }
    ```
