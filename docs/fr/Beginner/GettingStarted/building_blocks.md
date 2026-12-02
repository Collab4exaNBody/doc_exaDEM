---
icon: lucide/blocks
---

# Briques de base

## Opérateurs

Un **opérateur** est un petit composant C++ qui remplit une tâche unique : créer des particules sur un réseau, fixer
leur rayon, calculer les forces de contact, déplacer un driver, écrire un fichier... Chaque opérateur possède des
**slots** typés, qui sont ses entrées et ses sorties.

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

Les slots sont reliés **par leur nom** : une fois que `domain` a produit le slot `domain` et que `lattice` a rempli le
slot `grid`, tous les opérateurs suivants ayant une entrée `domain` ou `grid` lisent ces valeurs. Les opérateurs n'ont
donc jamais besoin d'être connectés à la main.

## Batches

Une liste YAML d'opérateurs forme un **batch**, dont les opérateurs s'exécutent dans l'ordre. Un batch peut porter un
nom et s'utiliser ensuite comme un opérateur :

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

Un batch peut aussi s'exécuter en boucle (`loop: true` avec un slot `condition`) ou sous condition (`condition:` avec
un slot booléen). La boucle en temps de la simulation, `compute_loop`, est un batch de ce genre.

## Renseigner un slot

La valeur d'un slot s'écrit en YAML sous le nom de l'opérateur :

```yaml linenums="1"
- register_cylinder:
   id: 0
   state: {center: [10, 10, 10], axis: [1, 0, 1], radius: 10}
   params: { motion_type: STATIONARY }
```

Les slots non renseignés prennent la valeur par défaut de l'opérateur (voir `exaDEM --help <opérateur>`). Les slots
obligatoires doivent être renseignés, ou produits par un opérateur exécuté auparavant.

## Régions

De nombreux opérateurs acceptent un slot `region` facultatif, qui limite leur action aux particules d'une zone de
l'espace. Les régions se déclarent une fois pour toutes dans `particle_regions` (boîtes, quadriques, ...) et se
combinent avec `and`, `or` et `not` :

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
