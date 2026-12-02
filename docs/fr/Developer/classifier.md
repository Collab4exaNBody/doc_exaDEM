---
icon: material/sitemap-outline
---

# Vues, interactions et classifier

`exaDEM` range l'essentiel de ses données volumineuses par élément (interactions, grilles de projection des drivers,
sauvegardes des positions des polyèdres, gestion des listes de voisins sur GPU, ...) dans des conteneurs propriétaires
organisés en structure de tableaux. Il les expose aux noyaux de calcul à travers une `View`, objet léger et non
propriétaire construit sur `onika::cuda::span`. Cette page comporte trois parties :

- [Vues](#vues) : ce qu'est une `View`, motif récurrent dans le code ;
- [Interactions](#interactions) : les structures d'interaction (`InteractionPair`, `Interaction`,
  `InnerBondInteraction`, `PlaceholderInteraction`), et comment leur ajouter un champ ;
- [Classifier](#classifier-classifiercontainer-et-classifierdispatcher) : `Classifier`, `ClassifierContainer` et
  `ClassifierDispatcher`, les mécanismes de stockage et d'aiguillage qui reposent sur les deux notions précédentes.

<figure markdown="span">
  ![Classifier](../../en/images/Classifier.png)
  <figcaption>Relations entre les classes de cette page, de gauche à droite : les interactions individuelles (tableau
  de structures) sont regroupées par type dans un <code>Classifier</code>, un tableau de conteneurs par type (tableau de
  structures de tableaux) ; chaque type est un <code>ClassifierContainer&lt;T&gt;</code> (une structure de tableaux
  propriétaire) ; une <code>View</code> expose les mêmes tableaux sans les posséder ; et une ligne d'une
  <code>View</code> est reconstruite en une <code>Interaction</code> (ou <code>InnerBondInteraction</code>).</figcaption>
</figure>

## Vues

### Qu'est-ce qu'une `View`

`View` n'est pas une classe à proprement parler, mais une convention adoptée par plusieurs classes de stockage
propriétaires, par ailleurs sans lien entre elles. Une classe qui la respecte déclare une `struct View` imbriquée et
une méthode `.view()` :

- la classe propriétaire stocke ses données dans des `CudaMMVector<T>` (un par champ, pour les organisations en
  structure de tableaux) ou un autre conteneur propriétaire ;
- sa `View` imbriquée reprend les mêmes champs, chacun sous forme d'un `onika::cuda::span<T>`, une paire non
  propriétaire `{ T* data; size_t size; }` qui pointe sur la même mémoire (unifiée CUDA) ;
- `.view()` construit une `View` à partir de l'état courant de l'objet propriétaire.

Contrairement à l'objet propriétaire, une `View` est trivialement copiable et peut être capturée par valeur dans un
foncteur `parallel_for` ou un noyau GPU. C'est toute la raison d'être de ce motif : on construit le stockage
propriétaire sur l'hôte (redimensionnement, remplissage, ...), puis on transmet au noyau une `View` peu coûteuse et
utilisable sur GPU.

<div class="center-table" markdown>

| Classe propriétaire | `View` |
| :--- | :--- |
| `ClassifierContainer<IT>` | `ClassifierContainer<IT>::View` |
| `DEMBackupData` | `DEMBackupData::View` |
| `RShapeDriverGridCellIndexes` | `RShapeDriverGridCellIndexes::View` |
| `CellStorage` / `CellPairStorage` | `CellStorage::View` / `CellPairStorage::View` |
| `InteractionHistory` | `InteractionHistory::View` |
| `IgnorePairsGPU` | `IgnorePairsGPU::View` |

</div>

### Exemple d'utilisation

L'exemple le plus simple de ce motif est `DEMBackupData` (`polyhedron/backup_dem.hpp`) :

```cpp linenums="1"
struct DEMBackupData {
  onika::memory::CudaMMVector<double> data_;
  onika::memory::CudaMMVector<uint32_t> index_map_;

  struct View {
    onika::cuda::span<double> data_;
    onika::cuda::span<uint32_t> index_map_;
  };

  inline View view() { return View{onika::cuda::make_span(data_), onika::cuda::make_span(index_map_)}; }
};
```

Pour l'utiliser, on construit une `View` à partir de l'objet propriétaire, puis on lit ou écrit un champ à travers
elle comme on le ferait sur le `CudaMMVector` propriétaire (`operator[]` / `.data()`), sans posséder la mémoire :

```cpp linenums="1"
int idx = 50;
int shift = 10;
DEMBackupData::View view = backup_dem.view();
view.index_map_[idx] = shift;
double value = view.data_[view.index_map_[idx]];
```

!!! note "`View` et performances"

    Les spans ne sont pas des pointeurs `restrict`. Dans les boucles critiques, récupérez le pointeur brut du champ avec
    `.data()` dans un pointeur `__restrict__`, comme dans l'exemple en fin de page.

## Interactions

Quel que soit leur mode de stockage, les interactions sont représentées par une petite famille de structures C++
(`exaDEM/interaction/`), qui correspondent aux boîtes de gauche et de droite du schéma ci-dessus. Chacune commence par
un `InteractionPair pair_`, qui décrit la *topologie* de l'interaction (qui interagit avec qui) et ne dépend pas de sa
nature ; les membres qui suivent `pair_` décrivent l'*état physique*, différent selon qu'il s'agit d'un contact ou
d'une liaison interne.

<div class="center-table" markdown>

| Structure | Contenu |
| :--- | :--- |
| `InteractionPair` | topologie seulement, commune à toutes les sortes : `pi_`, `pj_` (chacun un `ParticleSubLocation` : `id_`, `cell_`, `p_`, `sub_`), `type_`, `swap_`, `ghost_` |
| `Interaction` | `pair_` + `friction` (`Vec3d`), `moment` (`Vec3d`) |
| `InnerBondInteraction` | `pair_` + `friction` (étiquette partagée avec `Interaction`), `en`, `tds`, `et`, `dn0`, `weight`, `criterion` (`RuptureCriteria`), `unbroken` |
| `PlaceholderInteraction` | `pair_` + un tampon d'octets opaque de taille fixe, assez grand pour contenir la plus grande des structures `Interaction` / `InnerBondInteraction` |

</div>

Ces champs spécifiques ne sont pas de simples membres publics : on les lit et on les écrit au moyen d'`operator[]`
et d'une étiquette de l'espace de noms `attr`, sous la forme `I[attr::NOM]`, sur toute `Interaction` ou
`InnerBondInteraction` :

```cpp
Vec3d f = I[attr::friction];
I[attr::moment] = Vec3d{0, 0, 0};
```

Le même `operator[](attr::NOM)` s'applique aussi à un `ClassifierContainer<IT>` entier ou à sa `View` ; il renvoie
alors le tableau complet du champ au lieu d'une valeur unique.

`PlaceholderInteraction` en est la forme *à type effacé* : elle sert chaque fois que le code conserve, déplace ou
trie une interaction sans savoir, à la compilation, s'il s'agit d'un contact ou d'une liaison interne. Une fois la
nature connue (grâce à `pair_.type_`), son tampon est réinterprété comme la structure réelle avec `.as<T>()`.

!!! warning "Attention"

    Les fichiers de dump et de reprise stockent `PlaceholderInteraction` sous forme d'octets bruts : ajouter, supprimer
    ou réordonner des champs d'`Interaction` / `InnerBondInteraction` modifie son organisation en mémoire et **rompt la
    compatibilité binaire avec les fichiers de dump** contenant des interactions écrits auparavant.

### Ajouter un attribut à une structure d'interaction

`Interaction`, `InnerBondInteraction`, `ClassifierContainer<IT>` et `ClassifierContainer<IT>::View` ne déclarent
**pas** directement leurs champs : ceux-ci sont générés à partir d'une liste en X-macro par les mécanismes de
`interaction_decoration.hpp` (le long commentaire « DANGER ZONE » en tête de ce fichier détaille toutes les
précautions à prendre). En pratique, ajouter un champ à une interaction revient à ajouter une ligne dans l'une des
deux listes suivantes :

- `EXADEM_INTERACTION_FIELDS`, dans `src/interaction/include/exaDEM/interaction/interaction.hpp`, pour `Interaction`
  (contacts particule-particule et particule-driver) ;
- `EXADEM_INNER_BOND_FIELDS`, dans `src/interaction/include/exaDEM/interaction/inner_bond_interaction.hpp`, pour
  `InnerBondInteraction` (voir l'exemple détaillé ci-dessous).

```cpp linenums="1"
#define EXADEM_INTERACTION_FIELDS(X)    \
  X(exanb::Vec3d, friction, 0, NEW_TAG) \
  X(exanb::Vec3d, moment, 1, NEW_TAG)
```

Ajoutez une ligne `X(TYPE, NOM, INDEX, NEW_TAG)`, où `INDEX` est égal à la longueur actuelle de la liste (`2` ici).
L'étiquette `attr::NOM`, l'accesseur `operator[](attr::NOM)` et le stockage correspondant dans
`ClassifierContainer<IT>` et sa `View` sont tous générés à partir de cette seule ligne.

Utilisez `NEW_TAG`, sauf si un champ du même nom existe déjà dans l'*autre* liste (comme `friction`, commun à
`Interaction` et à `InnerBondInteraction`) : écrivez alors `SHARED_TAG`, pour éviter que le nom soit déclaré deux
fois.

!!! danger

    `INDEX` doit correspondre à la position du champ dans la liste (`0, 1, 2, ...`). Rien ne le vérifie à la
    compilation : avec un indice erroné, le code lit ou écrit silencieusement un autre champ à l'exécution.

### Tutoriel : ajouter un champ à `InnerBondInteraction`

Mise en pratique de la méthode ci-dessus : on ajoute aux liaisons internes un champ `dissipated_energy` (un `double`
qui cumule l'énergie dissipée par une liaison au cours du temps).

1. **Modifier la liste des champs** dans `exaDEM/interaction/inner_bond_interaction.hpp` : ajouter une ligne avec
   `INDEX = 8` (la liste a 8 entrées, indices `0` à `7`) :

    ```cpp linenums="1"
    #define EXADEM_INNER_BOND_FIELDS(X)         \
      X(exanb::Vec3d, friction, 0, SHARED_TAG)  \
      X(double, en, 1, NEW_TAG)                 \
      X(exanb::Vec3d, tds, 2, NEW_TAG)          \
      X(double, et, 3, NEW_TAG)                 \
      X(double, dn0, 4, NEW_TAG)                \
      X(double, weight, 5, NEW_TAG)             \
      X(RuptureCriteria, criterion, 6, NEW_TAG) \
      X(uint8_t, unbroken, 7, NEW_TAG)          \
      X(double, dissipated_energy, 8, NEW_TAG)  // <-- nouveau champ, NEW_TAG car il n'est pas réutilisé ailleurs
    ```

2. **Compléter la liste d'initialisation** d'`InnerBondInteraction` (même fichier) avec une valeur par défaut à la
   position correspondante : contrairement à `Interaction`, qui initialise tous ses champs à zéro, cette structure
   précise explicitement une valeur par défaut pour chacun d'eux.

    ```cpp linenums="1"
    fm_ = {
        {0, 0, 0},  // friction
        0.0,        // en
        {0, 0, 0},  // tds
        0.0,        // et
        0.0,        // dn0
        1.0,        // weight
        {},         // criterion
        true,       // unbroken
        0.0         // dissipated_energy
    };
    ```

3. **Utiliser le champ.** Il est d'ores et déjà accessible par `operator[](attr::dissipated_energy)` sur
   `InnerBondInteraction`, sur `ClassifierContainer<InnerBond>` et sur sa `View`. Par exemple, dans un noyau calqué
   sur `apply_interface_fracture_criterion.hpp`, qui lit `interaction_[attr::en]` / `interaction_[attr::et]` de la même
   manière :

    ```cpp linenums="1"
    // mise à jour par interaction, par exemple dans un noyau travaillant sur un InnerBondInteraction& I
    I[attr::dissipated_energy] += I[attr::en] + I[attr::et];

    // ou, sur toute une View (comme apply_interface_fracture_criterion.hpp le fait pour en/et) :
    double* __restrict__ diss = interactions_[attr::dissipated_energy].data();
    diss[idx] += en[idx] + et[idx];
    ```

!!! danger

    Cette modification rendra très probablement illisibles les fichiers de reprise et de dump écrits auparavant.

## Classifier, ClassifierContainer et ClassifierDispatcher

`exaDEM` range chaque interaction (contact particule-particule, contact particule-driver ou liaison interne) comme une
ligne d'un conteneur en structure de tableaux propre à son type ; ce sont les trois boîtes centrales du schéma
ci-dessus. Il existe un `ClassifierContainer<IT>` par identifiant de type d'interaction : ces conteneurs appartiennent
à un `Classifier`, sont exposés aux noyaux par `ClassifierContainer<IT>::View`, et `ClassifierDispatcher` aiguille à
l'exécution chaque type vers le bon `InteractionType` de compilation. Leurs champs sont ceux décrits dans
[Interactions](#interactions).

### ClassifierContainer

`ClassifierContainer<IT>` est le conteneur propriétaire associé à **un identifiant de type d'interaction** (par
exemple `VertexFace`) au sein d'une catégorie `InteractionType` (`IT`). Il est spécialisé pour chaque
`InteractionType`, car chaque catégorie correspond à une structure d'interaction, et donc à un ensemble de champs,
différents :

<figure markdown="span">
  ![ClassifierContainer](../../en/images/ClassifierContainer.png){ width="700" }
  <figcaption>Les champs communs (gris) sont partagés par les trois spécialisations ; les champs propres (vert)
  dépendent de <code>IT</code> : <code>friction</code>/<code>moment</code> pour
  <code>ParticleParticle</code>/<code>ParticleDriver</code> (structure <code>Interaction</code>), ou les champs des
  liaisons internes pour <code>InnerBond</code> (structure <code>InnerBondInteraction</code>).</figcaption>
</figure>

<div class="center-table" markdown>

| `IT` | Champs communs | Champs propres |
| :--- | :--- | :--- |
| `ParticleParticle` | `id_i`, `id_j`, `cell_i`, `cell_j`, `p_i`, `p_j`, `sub_i`, `sub_j`, `swap`, `ghost` | `friction`, `moment` |
| `ParticleDriver` | *(idem)* | `friction`, `moment` |
| `InnerBond` | *(idem)* | `friction`, `en`, `tds`, `et`, `dn0`, `weight`, `criterion`, `unbroken` |

</div>

Chaque champ est accessible sous forme de tableau avec `container[attr::nom_du_champ]`. Pour construire un conteneur,
on le dimensionne (`resize`/`clear`) puis on le remplit (`insert`/`copy`) à partir d'un
`std::vector<PlaceholderInteraction>` ; pour l'utiliser dans un noyau, on appelle `view()`, qui renvoie une
`ClassifierContainer<IT>::View`.

### Classifier

<figure markdown="span">
  ![Détails du classifier](../../en/images/ClassifierDetails.png){ width="600" }
</figure>

`Classifier` possède un `ClassifierContainer<IT>` par identifiant de type d'interaction, répartis en trois
`std::vector` selon leur catégorie, ainsi qu'un tampon pour les données temporaires de la loi de contact :

- `particles_` : types 0 à 3, un par paire d'éléments de polyèdres (sommet-sommet, sommet-arête, sommet-face,
  arête-arête), `std::vector<ClassifierContainer<ParticleParticle>>` ;
- `drivers_` : types 4 à 12, un par paire d'éléments particule/driver,
  `std::vector<ClassifierContainer<ParticleDriver>>` ;
- `innerbonds_` : type 13, `std::vector<ClassifierContainer<InnerBond>>` ;
- `contact_state_` : tampons temporaires par type pour les grandeurs calculées par la loi de contact mais non conservées
  sur l'interaction (recouvrement `dn`, point de contact, forces normale et tangentielle).

À partir d'un identifiant de type connu à l'exécution (de 0 à NTypes-1), `get_data<IT>(typeID)` et
`get_info<IT>(typeID)` renvoient le `ClassifierContainer<IT>&` correspondant (le second renvoie aussi sa taille) ;
`IT` doit, lui, être connu à la compilation, et il est généralement fixé par le template appelant.
`for_all_interactions(classifier, func, ...)` parcourt tous les identifiants de type et appelle `func` une fois pour
chaque conteneur non vide.

### ClassifierDispatcher

Une difficulté se pose : les noyaux de calcul sont des templates paramétrés par l'`InteractionType IT`, qui doit être
connu à la compilation (le compilateur doit savoir s'il génère du code pour `Interaction` ou pour
`InnerBondInteraction`, et pour leurs `View`) ; or, à l'exécution, le code ne dispose que d'un identifiant de type
entier, lu dans la liste de voisins.

<figure markdown="span">
  ![ClassifierDispatcher](../../en/images/ClassifierDispatcher.png){ width="700" }
  <figcaption><code>ClassifierDispatcher::dispatch</code> retrouve, à partir d'un identifiant de type à l'exécution, la
  <code>ClassifierContainer&lt;IT&gt;::View</code> correspondante, et appelle <code>func&lt;IT&gt;()</code> une fois par
  interaction de ce type, en parallèle : un thread OpenMP (CPU) ou CUDA (GPU) par appel.</figcaption>
</figure>

`ClassifierDispatcher` (alias `IDispatcher` pour les 3 catégories réelles) résout cette difficulté : à partir de
l'identifiant de type, il détermine l'élément de `Types...` auquel il correspond et appelle
`func.template operator()<IT>(...)` avec cet `IT` fixé à la compilation ; le code de `func` redevient ainsi
entièrement typé statiquement. En plus d'`IT`, il transmet à `func` la `View` correspondante, obtenue grâce à un
`ClassifierViewAccessor` : une table de pointeurs simples, utilisable sur GPU, vers trois tableaux de `View`, un par
catégorie.

```cpp linenums="1"
ClassifierViewStorage wrappers(classifier);
ClassifierViewAccessor accessor = wrappers.accessor();
FunctorType func;
int typeID = 3;

IDispatcher::dispatch(typeID, accessor, func, args...);
```
