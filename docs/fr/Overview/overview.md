---
icon: octicons/history-16
---

# Un peu de contexte

**exaDEM** est un code de méthode des éléments discrets (DEM) pour les simulations granulaires de grande taille avec
des particules sphériques et non sphériques.

## Qu'est-ce qu'exaDEM ?

`exaDEM` est un code de simulation DEM développé en `C++20` dans le framework `exaNBody`, qui fournit la base des
fonctionnalités DEM et les optimisations de performance. Sa stratégie de parallélisation est hybride : `MPI` entre les
processus et des threads `OpenMP` dans chaque processus. `exaDEM` fonctionne aussi en `MPI` + `GPU` avec le modèle de
programmation `CUDA` fourni par la couche onika, de sorte que les mêmes opérateurs exploitent la puissance de calcul
des GPU.

L'objectif d'`exaDEM` est de fournir aux chercheurs et aux ingénieurs un outil moderne et passant à l'échelle pour les
simulations DEM, de quelques centaines de grains sur un portable à des centaines de millions de grains sur un
supercalculateur.

<figure markdown="span">
  ![exaDEM](../../en/images/exaDEMlogo2.png){ width="400" }
</figure>

## Particules

`exaDEM` gère deux types de particules, choisis par le fichier de configuration inclus en tête du jeu de données :

- les **sphères** (`config_spheres.msp`), décrites par un rayon ;
- les **sphéro-polyèdres** (`config_polyhedra.msp`), dont les sommets sont des sphères et les arêtes des cylindres. Les
  formes et une partie de la détection des contacts viennent du code DEM [Rockable](https://github.com/richefeu/rockable)
  (CNRS). Cette approche représente aussi des particules non convexes comme les hexapodes.

Voir [Particules](../User/Particles/index.md).

## Pile logicielle

`exaDEM` repose sur la même pile logicielle qu'`exaStamp` (dynamique moléculaire), `exaMPM` (méthode des points
matériels) et `hippoLBM` (Lattice Boltzmann) :

- **onika** fournit le runtime : opérateurs, graphe de simulation YAML, parallélisme OpenMP et CUDA, plugins.
- **exaNBody** fournit les structures de données N-corps (grille de particules, cellules, couches fantômes), la
  décomposition de domaine MPI avec équilibrage de charge (RCB), les listes de voisins, les régions et des opérateurs
  génériques (intégration en temps, entrées/sorties).
- **exaDEM** fournit les champs DEM, les formes, les interactions, les lois de contact, les drivers et les analyses.

<figure markdown="span">
  ![Pile logicielle](../../en/images/software_stack.png){ width="600" }
</figure>

## Graphe d'exécution par défaut

`exaDEM` utilise le système d'exécution d'opérateurs d'`exaNBody` : une simulation est un graphe d'opérateurs décrit en
YAML. Un ensemble d'opérateurs par défaut réalise une simulation DEM avec un schéma d'intégration de Verlet vitesse.
Inclure `config_spheres.msp` ou `config_polyhedra.msp` au début du fichier d'entrée remplace certains opérateurs laissés
à `nop` (aucune opération) par leur version sphères ou polyèdres. **Si aucun de ces fichiers n'est inclus, la
simulation ne fonctionne pas.**

Le graphe ci-dessous montre l'enchaînement des principaux opérateurs d'`exaDEM` version 1.2.2.

<figure markdown="span">
  ![Graphe exaDEM](../../en/images/ExaDEMGraph.png){ width="900" }
</figure>

- Violet : opérateurs appelés uniquement avec la variante polyèdres.
- Bleu : opérateurs du schéma numérique en temps.

??? note "Version précédente du graphe"

    <figure markdown="span">
      ![DAG exaDEM](../../en/images/ExaDEM/ExaDEM-DAG.png){ width="800" }
    </figure>

Voir [Graphe de simulation](../User/SimulationGraph/index.md) et [Schéma numérique](../User/NumericalScheme/index.md).

## Couplage

`exaDEM` est couplé avec le code Lattice Boltzmann `hippoLBM` dans un code dédié nommé `ExaCoLD` (non open source) pour
simuler des grains immergés dans un fluide.
