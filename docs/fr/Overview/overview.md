---
icon: octicons/history-16
---

# Un peu de contexte

**exaDEM** est un code de calcul fondé sur la méthode des éléments discrets (DEM), conçu pour simuler de grands
milieux granulaires composés de particules sphériques ou non sphériques.

## Qu'est-ce qu'exaDEM ?

`exaDEM` est un code DEM écrit en `C++20` au sein du framework `exaNBody`, sur lequel reposent ses fonctionnalités
de base et ses optimisations de performance. Sa parallélisation est hybride : `MPI` entre les processus, threads
`OpenMP` au sein de chaque processus. `exaDEM` tourne également sur `GPU` (`MPI` + `CUDA`) grâce au modèle de
programmation fourni par la couche onika : les mêmes opérateurs tirent ainsi parti de la puissance de calcul des
cartes graphiques.

`exaDEM` vise à offrir aux chercheurs et aux ingénieurs un outil de simulation DEM moderne et performant à toutes les
échelles, de quelques centaines de grains sur un ordinateur portable à des centaines de millions de grains sur un
supercalculateur.

<figure markdown="span">
  ![exaDEM](../../en/images/exaDEMlogo2.png){ width="400" }
</figure>

## Particules

`exaDEM` gère deux types de particules ; c'est le fichier de configuration inclus en tête du jeu de données qui
détermine lequel est utilisé :

- les **sphères** (`config_spheres.msp`), décrites par un rayon ;
- les **sphéro-polyèdres** (`config_polyhedra.msp`), dont les sommets sont des sphères et les arêtes des cylindres. La
  description des formes et une partie de la détection des contacts sont reprises du code DEM [Rockable](https://github.com/richefeu/rockable)
  (CNRS). Cette approche permet aussi de représenter des particules non convexes, comme les hexapodes.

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

`exaDEM` s'appuie sur le système d'exécution d'opérateurs d'`exaNBody` : une simulation y est décrite en YAML sous la
forme d'un graphe d'opérateurs. Les opérateurs par défaut réalisent une simulation DEM complète, intégrée en temps par
un schéma de Verlet vitesse. L'inclusion de `config_spheres.msp` ou de `config_polyhedra.msp` en tête du fichier
d'entrée remplace certains opérateurs laissés à `nop` (aucune opération) par leur version pour sphères ou pour
polyèdres. **Si aucun de ces fichiers n'est inclus, la
simulation ne fonctionne pas.**

Le graphe ci-dessous montre l'enchaînement des principaux opérateurs de la version 1.2.2 d'`exaDEM`.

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

`exaDEM` est couplé au code Lattice Boltzmann `hippoLBM` au sein d'un code dédié, `ExaCoLD` (non open source), qui
simule des grains immergés dans un fluide.
