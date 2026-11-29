---
icon: lucide/blocks
---

# Briques de base

## Opérateurs

Un **opérateur** est un petit composant C++ qui fait une seule chose : créer des particules sur un réseau, fixer leur
rayon, calculer les forces de contact, déplacer un driver, écrire un fichier... Chaque opérateur a des **slots**
typés : ses entrées et ses sorties.

```console
$ exaDEM --help set_radius
Operator    : set_radius

Description :
        This operator sets the radius value for every particles.

        YAML example:

          - set_radius:
             rad: 0.5

Slots       :
  grid
    flow IN/OUT
    type Grid<soatl::FieldIds<vx,vy,vz,ax,ay,az,mass,homothety,radius,orient,mom,vrot,arot,inertia,id,type,group,stress>>
  rad
    flow IN
    type double
    desc default radius value for all particles
  region
    flow IN
    type ParticleRegionCSG
  ...
```

Les slots sont connectés **par leur nom** : quand `domain` produit le slot `domain` et que `lattice` remplit le slot
`grid`, tous les opérateurs suivants qui ont une entrée `domain` ou `grid` lisent ces valeurs. On ne relie jamais les
opérateurs à la main.

## Batches

Une liste YAML d'opérateurs est un **batch** : les opérateurs s'exécutent dans l'ordre. Un batch peut recevoir un nom
et être utilisé comme un opérateur :

```yaml linenums="1"
init_fields:              # un batch nommé init_fields ...
  - set_radius:
     rad: 0.5
  - set_density:
     density: 0.02

input_data:               # le hook input_data ...
  - init_rcb_grid
  - lattice:
     structure: SC
     types: [ 0 ]
     size: [ 1.0, 1.0, 1.0 ]
  - init_fields           # ... appelle le batch init_fields
```

Un batch peut aussi boucler (`loop: true` avec un slot `condition`) ou s'exécuter sous condition (`condition:` avec un
slot booléen). La boucle en temps DEM `compute_loop` est un tel batch.

## Donner la valeur d'un slot

La valeur d'un slot se donne en YAML sous le nom de l'opérateur :

```yaml linenums="1"
- register_cylinder:
   id: 0
   state: {center: [10, 10, 10], axis: [1, 0, 1], radius: 10}
   params: { motion_type: STATIONARY }
```

Les valeurs non données gardent la valeur par défaut de l'opérateur (voir `exaDEM --help <opérateur>`). Les slots
requis doivent être donnés, ou produits par un opérateur précédent.

## Régions

De nombreux opérateurs acceptent un slot `region` optionnel pour n'agir que sur les particules d'une zone de l'espace.
Les régions sont déclarées une fois dans `particle_regions` (boîtes, quadriques, ...) et combinées avec `and`, `or`,
`not` :

```yaml linenums="1"
particle_regions:
  - CYL1:
      quadric:
        shape: cyly
        transform:
          - scale: [ 9.5, 1, 9.5 ]
          - translate: [ 10, 0, 10 ]
  - BOX:
      bounds: [ [0, 0, 18], [20, 7.5, 20] ]

input_data:
  - lattice:
     structure: SC
     types: [ 0 ]
     size: [ 1.0, 1.0, 1.0 ]
     region: CYL1 and BOX
```
