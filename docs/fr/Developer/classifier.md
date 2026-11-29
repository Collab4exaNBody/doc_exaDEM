---
icon: material/sitemap-outline
---

# Vues, interactions et classifier

`exaDEM` stocke l'essentiel de ses données volumineuses par élément (interactions, grilles de projection des drivers,
sauvegardes des positions des polyèdres, gestion des listes de voisins sur GPU, ...) dans des conteneurs propriétaires
en structure de tableaux, et les expose aux noyaux de calcul par une `View` légère et non propriétaire construite sur
`onika::cuda::span`. Cette page a trois parties :

- [Vues](#vues) : ce qu'est une `View`, comme motif général du code ;
- [Interactions](#interactions) : les structures d'interaction (`InteractionPair`, `Interaction`,
  `InnerBondInteraction`, `PlaceholderInteraction`), et comment leur ajouter un champ ;
- [Classifier](#classifier-classifiercontainer-et-classifierdispatcher) : `Classifier`, `ClassifierContainer` et
  `ClassifierDispatcher`, la mécanique de stockage et de répartition construite sur les deux.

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

`View` n'est pas une classe unique mais une convention suivie par plusieurs classes de stockage propriétaires sans
autre lien entre elles. Une classe qui la suit déclare une `struct View` imbriquée et une méthode `.view()` :

- la classe propriétaire stocke ses données dans des `CudaMMVector<T>` (un par champ, pour les organisations en
  structure de tableaux) ou un autre conteneur propriétaire ;
- sa `View` imbriquée reprend les mêmes champs, chacun sous forme d'un `onika::cuda::span<T>`, une paire non
  propriétaire `{ T* data; size_t size; }` qui pointe sur la même mémoire (unifiée CUDA) ;
- `.view()` construit une `View` à partir de l'état courant de l'objet propriétaire.

Une `View` est trivialement copiable et peut être capturée par valeur dans un foncteur `parallel_for` / noyau GPU,
contrairement à l'objet propriétaire. C'est la raison d'être du motif : construire le stockage propriétaire sur l'hôte
(redimensionner, remplir, ...), puis donner au noyau une `View` peu coûteuse et appelable sur GPU.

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

Le cas le plus simple du motif, `DEMBackupData` (`polyhedron/backup_dem.hpp`) :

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

et son utilisation : construire une `View` à partir de l'objet propriétaire, puis lire/écrire un champ à travers elle
comme sur le `CudaMMVector` propriétaire (`operator[]` / `.data()`), sans posséder la mémoire :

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

Indépendamment de leur stockage, les interactions forment une petite famille de structures C++
(`exaDEM/interaction/`), les boîtes de gauche et de droite du schéma ci-dessus. Chacune commence par un
`InteractionPair pair_`, qui contient la *topologie* de l'interaction (qui interagit avec qui) et est identique pour
toutes les sortes d'interactions ; ce qui suit `pair_` contient l'*état physique* propre à chaque sorte, différent pour
un contact et une liaison interne.

<div class="center-table" markdown>

| Structure | Contenu |
| :--- | :--- |
| `InteractionPair` | topologie seulement, commune à toutes les sortes : `pi_`, `pj_` (chacun un `ParticleSubLocation` : `id_`, `cell_`, `p_`, `sub_`), `type_`, `swap_`, `ghost_` |
| `Interaction` | `pair_` + `friction` (`Vec3d`), `moment` (`Vec3d`) |
| `InnerBondInteraction` | `pair_` + `friction` (étiquette partagée avec `Interaction`), `en`, `tds`, `et`, `dn0`, `weight`, `criterion` (`RuptureCriteria`), `unbroken` |
| `PlaceholderInteraction` | `pair_` + un tampon d'octets opaque de taille fixe, assez grand pour contenir la plus grande des structures `Interaction` / `InnerBondInteraction` |

</div>

Les champs propres à chaque sorte ne sont pas de simples membres publics : ils se lisent et s'écrivent par
`operator[]` avec une étiquette de l'espace de noms `attr`, `I[attr::NOM]`, sur toute `Interaction` /
`InnerBondInteraction` :

```cpp
Vec3d f = I[attr::friction];
I[attr::moment] = Vec3d{0, 0, 0};
```

Le même `operator[](attr::NOM)` fonctionne aussi sur un `ClassifierContainer<IT>` entier ou sur sa `View`, et renvoie
alors le tableau du champ au lieu d'une valeur.

`PlaceholderInteraction` est la forme *à type effacé*, utilisée dès que le code conserve, déplace ou trie une
interaction sans savoir à la compilation si c'est un contact ou une liaison interne : son tampon est réinterprété comme
la vraie structure avec `.as<T>()` une fois la sorte connue (par `pair_.type_`).

!!! warning "Attention"

    Les fichiers de dump/reprise stockent `PlaceholderInteraction` en octets bruts : ajouter, supprimer ou réordonner
    des champs d'`Interaction` / `InnerBondInteraction` change son organisation en mémoire et **casse la compatibilité
    binaire avec les fichiers de dump** contenant des interactions écrits auparavant.

### Ajouter un attribut à une structure d'interaction

`Interaction`, `InnerBondInteraction`, `ClassifierContainer<IT>` et `ClassifierContainer<IT>::View` ne déclarent **pas**
leurs champs directement : chacun est généré à partir d'une liste de champs en X-macro par la mécanique de
`interaction_decoration.hpp` (voir le long commentaire « DANGER ZONE » en tête de ce fichier pour toutes les
précautions). En pratique, ajouter un champ à une interaction revient à ajouter une ligne à l'une de deux listes :

- `EXADEM_INTERACTION_FIELDS`, dans `src/interaction/include/exaDEM/interaction/interaction.hpp`, pour `Interaction`
  (contacts particule-particule et particule-driver) ;
- `EXADEM_INNER_BOND_FIELDS`, dans `src/interaction/include/exaDEM/interaction/inner_bond_interaction.hpp`, pour
  `InnerBondInteraction` (voir l'exemple détaillé ci-dessous).

```cpp linenums="1"
#define EXADEM_INTERACTION_FIELDS(X)    \
  X(exanb::Vec3d, friction, 0, NEW_TAG) \
  X(exanb::Vec3d, moment, 1, NEW_TAG)
```

Ajoutez une ligne `X(TYPE, NOM, INDEX, NEW_TAG)`, avec `INDEX` égal à la longueur courante de la liste (`2` ici).
L'étiquette `attr::NOM`, l'accesseur `operator[](attr::NOM)` et le stockage dans `ClassifierContainer<IT>` et sa `View`
sont tous générés à partir de cette ligne.

Utilisez `NEW_TAG`, sauf si le champ existe déjà sous le même nom dans l'*autre* liste (comme `friction`, utilisé par
`Interaction` et `InnerBondInteraction`) : écrivez alors `SHARED_TAG`, pour que le nom ne soit pas déclaré deux fois.

!!! danger

    `INDEX` doit correspondre à la position du champ dans la liste (`0, 1, 2, ...`). Rien ne le vérifie à la
    compilation : un mauvais indice lit/écrit silencieusement le mauvais champ à l'exécution.

### Tutoriel : ajouter un champ à `InnerBondInteraction`

Exemple détaillé de la recette ci-dessus : ajouter `dissipated_energy` (un `double` qui cumule l'énergie dissipée par
une liaison au cours du temps) aux liaisons internes.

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
   position correspondante : contrairement à `Interaction`, qui initialise tout à zéro, cette structure donne à la main
   une valeur par défaut pour chaque champ.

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

3. **Utiliser le champ.** Il est déjà disponible par `operator[](attr::dissipated_energy)` sur `InnerBondInteraction`,
   sur `ClassifierContainer<InnerBond>` et sur sa `View`. Par exemple, dans un noyau qui suit le motif de
   `apply_interface_fracture_criterion.hpp`, qui lit `interaction_[attr::en]` / `interaction_[attr::et]` de la même
   façon :

    ```cpp linenums="1"
    // mise à jour par interaction, par exemple dans un noyau travaillant sur un InnerBondInteraction& I
    I[attr::dissipated_energy] += I[attr::en] + I[attr::et];

    // ou, sur toute une View (comme apply_interface_fracture_criterion.hpp le fait pour en/et) :
    double* __restrict__ diss = interactions_[attr::dissipated_energy].data();
    diss[idx] += en[idx] + et[idx];
    ```

!!! danger

    Cela cassera très probablement la lecture des fichiers de reprise/dump écrits auparavant.

## Classifier, ClassifierContainer et ClassifierDispatcher

`exaDEM` stocke chaque interaction (contact particule-particule, contact particule-driver ou liaison interne) comme une
ligne d'un conteneur en structure de tableaux par type, les trois boîtes du milieu du schéma ci-dessus : un
`ClassifierContainer<IT>` par identifiant de type d'interaction, possédé par un `Classifier`, exposé aux noyaux par
`ClassifierContainer<IT>::View`, et aiguillé à l'exécution vers le bon `InteractionType` de compilation par
`ClassifierDispatcher`. Ses champs sont ceux décrits dans [Interactions](#interactions).

### ClassifierContainer

`ClassifierContainer<IT>` est le stockage propriétaire d'**un identifiant de type d'interaction** (par exemple
`VertexFace`) d'une catégorie `InteractionType` (`IT`). Il est spécialisé par `InteractionType`, car chaque catégorie
correspond à une structure d'interaction différente, donc à un ensemble de champs différent :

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

Chaque champ est accessible comme un tableau avec `container[attr::nom_du_champ]`. Pour construire un conteneur,
`resize`/`clear` puis remplissage par `insert`/`copy` depuis un `std::vector<PlaceholderInteraction>` ; pour l'utiliser
dans un noyau, appelez `view()` pour obtenir une `ClassifierContainer<IT>::View`.

### Classifier

<figure markdown="span">
  ![Détails du classifier](../../en/images/ClassifierDetails.png){ width="600" }
</figure>

`Classifier` possède un `ClassifierContainer<IT>` par identifiant de type d'interaction, regroupés en trois
`std::vector` par catégorie, plus un tampon pour les données temporaires de la loi de contact :

- `particles_` : types 0 à 3, un par paire d'éléments de polyèdres (sommet-sommet, sommet-arête, sommet-face,
  arête-arête), `std::vector<ClassifierContainer<ParticleParticle>>` ;
- `drivers_` : types 4 à 12, un par paire d'éléments particule/driver,
  `std::vector<ClassifierContainer<ParticleDriver>>` ;
- `innerbonds_` : type 13, `std::vector<ClassifierContainer<InnerBond>>` ;
- `contact_state_` : tampons temporaires par type pour les grandeurs calculées par la loi de contact mais non conservées
  sur l'interaction (recouvrement `dn`, point de contact, forces normale et tangentielle).

À partir d'un identifiant de type à l'exécution (0 à NTypes-1), `get_data<IT>(typeID)` / `get_info<IT>(typeID)`
renvoient le `ClassifierContainer<IT>&` correspondant (et sa taille pour le second) ; `IT` doit être connu à la
compilation et est en général fixé par le template appelant. `for_all_interactions(classifier, func, ...)` parcourt
tous les identifiants de type et appelle `func` une fois par conteneur non vide.

### ClassifierDispatcher

Il y a un décalage à résoudre : les noyaux de calcul sont templatés sur l'`InteractionType IT` connu à la compilation
(le compilateur doit savoir s'il génère du code pour `Interaction` ou `InnerBondInteraction`, et leurs `View`), mais à
l'exécution le code n'a qu'un identifiant de type entier, lu dans la liste de voisins.

<figure markdown="span">
  ![ClassifierDispatcher](../../en/images/ClassifierDispatcher.png){ width="700" }
  <figcaption><code>ClassifierDispatcher::dispatch</code> retrouve, à partir d'un identifiant de type à l'exécution, la
  <code>ClassifierContainer&lt;IT&gt;::View</code> correspondante, et appelle <code>func&lt;IT&gt;()</code> une fois par
  interaction de ce type, en parallèle : un thread OpenMP (CPU) ou CUDA (GPU) par appel.</figcaption>
</figure>

`ClassifierDispatcher` (alias `IDispatcher` pour les 3 catégories réelles) comble ce décalage : à partir de
l'identifiant de type, il détermine à quel élément de `Types...` il appartient et appelle
`func.template operator()<IT>(...)` avec cet `IT` de compilation, de sorte que le code dans `func` est de nouveau
entièrement typé statiquement. Avec `IT`, il passe à `func` la `View` correspondante, trouvée par un
`ClassifierViewAccessor` : une table de pointeurs simples, appelable sur GPU, vers 3 tableaux de `View`, un par
catégorie.

```cpp linenums="1"
ClassifierViewStorage wrappers(classifier);
ClassifierViewAccessor accessor = wrappers.accessor();
FunctorType func;
int typeID = 3;

IDispatcher::dispatch(typeID, accessor, func, args...);
```
