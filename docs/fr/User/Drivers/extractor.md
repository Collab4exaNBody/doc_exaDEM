---
icon: material/chart-line
---

# Extracteur de drivers

L'**extracteur de drivers** enregistre des grandeurs des drivers dans un fichier de sortie. On ajoute des trackers,
chacun identifié par un identifiant de driver et les champs à enregistrer. L'extracteur fait partie du déroulement par
défaut, appelé tous les `simulation_driver_extractor_frequency` pas ; sans tracker, il ne fait rien.

## Champs disponibles

<div class="center-table" markdown>

| Nom | Type | Description |
| :--- | :---: | :--- |
| `type` | `int` | identifiant du type de driver |
| `rx`, `ry`, `rz` | `double` | position |
| `vx`, `vy`, `vz` | `double` | vitesse linéaire |
| `vrotx`, `vroty`, `vrotz` | `double` | vitesse angulaire |
| `fx`, `fy`, `fz` | `double` | force |
| `momx`, `momy`, `momz` | `double` | moment |

</div>

## Ajouter des trackers

Les trackers sont enregistrés avec `register_driver_extractor`, chacun avec un `id` de driver et une liste de
`fields` :

```yaml linenums="1"
setup_drivers:
  ...

input_data:
  - register_driver_extractor:
     trackers:
       - id: 2
         fields: [vroty, fx, fy, fz, momy]
       - id: 0
         fields: [fy]
       - id: 1
         fields: [fy]
     verbosity: true
```

Avec `verbosity: true`, l'extracteur affiche des informations sur les trackers à l'initialisation. Après
l'initialisation, `exaDEM` affiche aussi le résumé de l'extracteur :

```text
======= Driver Extractor ========
Tracked Driver Id: 2 | Fields: [ vroty fx fy fz momy ]
Tracked Driver Id: 0 | Fields: [ fy ]
Tracked Driver Id: 1 | Fields: [ fy ]
=================================
```

## Format de sortie

L'extracteur écrit un unique fichier texte, `DriverExtractor/data.txt`, avec l'historique en temps de tous les champs
suivis. Chaque colonne s'appelle `champ_idDriver`, et la première colonne est toujours le temps physique :

```text
time vroty_2 fx_2 fy_2 fz_2 momy_2 fy_0 fy_1
0.000500 0.250000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000
0.005000 0.250000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000
...
9.995000 0.250000 -9.204748 -0.436030 -82.881255 -78.163145 21.723900 -17.480386
10.000000 0.250000 -10.570360 -0.150192 -83.541703 -75.363659 21.616698 -16.890325
```

!!! note

    - Chaque tracker ajoute une ou plusieurs colonnes, dans l'ordre d'enregistrement des trackers et des champs.
    - Des drivers absents ou inactifs donnent des valeurs nulles ou inchangées, selon l'état de la simulation.
    - La colonne de temps est le temps physique, pas le numéro de pas.
    - Les forces et moments des drivers sont réduits sur les processus MPI.
