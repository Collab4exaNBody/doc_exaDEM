---
icon: octicons/versions-16
---

# Évolution du code

## **Versions**

Chaque version d'`exaDEM` correspond à une étiquette GitHub (`vX.Y.Z`). Le numéro de version est défini par
`EXADEM_VERSION` dans `CMakeLists.txt` ; la branche `main` correspond actuellement à la **1.2.3**, en cours de
développement.

## **Dépendances utilisées dans cette documentation**

<div class="center-table" markdown>

| exaDEM | onika | exaNBody | Spack |
|:------:|:-----:|:--------:|:-----:|
| v1.2.x | v1.1.0 | v2.1.0 | v1.1.0 |

</div>

## **Notes de version**

??? note "v1.2.3 (en développement)"

    Cette version est en cours de développement sur la branche `main` et n'a pas encore été étiquetée.

    **✨ Nouvelles fonctionnalités**

    - *Fragmentation*
        - `number_weight_contact_polyhedron` pondère `kn`/`kt` par le nombre de contacts simultanément actifs entre
          deux mêmes particules, afin que la raideur de contact reste cohérente juste après la rupture d'une liaison.
          Voir [Raideur de contact pondérée](../User/Fragmentation/index.md#raideur-de-contact-ponderee-apres-rupture).
        - La fragmentation n'est plus une fonctionnalité expérimentale.
    - *Champs*
        - Nouveau champ de particule `group`, qui sélectionne les paramètres de contact multi-matériaux
          indépendamment du `type` : plusieurs types peuvent ainsi partager un groupe, et donc une loi de contact.
        - Nouveau paramètre `group` de `set_fields`.
        - Nouvel opérateur `set_group`, qui (ré)affecte le champ `group` en fonction du type de particule.
    - *Champ de forces*
        - Nouvel opérateur `check_group_completeness` : arrête la simulation si une particule référence un groupe non
          couvert par `multimat_contact_params` / `drivers_contact_params`.
    - *Entrées / sorties*
        - Prise en charge du champ `group` par les lecteurs et écrivains de dump, y compris les anciens lecteurs
          Rockable (les anciens écrivains ne sont pas concernés).
        - Opérateur `dump_inspector` (et `scripts/tools/dump_inspector.sh`) : affiche l'en-tête d'un fichier `.dump`.
        - Opérateur `dump_to_txt` (et `scripts/tools/ConvExaDEMToTxt`) : exporte un fichier `.dump` en fichiers texte.
        - Opérateur `dump_to_rockable` (et `scripts/tools/ConvExaDEMToRockable`) : exporte les particules d'un fichier
          `.dump` dans un fichier Rockable `.conf`.
        - Opérateur `dump_to_xyz` (et `scripts/tools/ConvExaDEMToXYZ`) : exporte les particules d'un fichier `.dump`
          dans un fichier `.xyz`.
        - Opérateur `restart` : relance le calcul à partir du dernier point de reprise (ou d'un point donné) en lisant
          le fichier `.dump`, le fichier de formes et celui des drivers. Les drivers sont désormais sauvegardés dans un
          format dédié. `scripts/tools/restart_template.py` s'appuie sur cet opérateur.
        - `add_xyz` accepte des fichiers contenant plusieurs types de particules.
    - *Drivers*
        - Type de mouvement `SHAKER` pour les cylindres (exemple : `example/spheres/shaker_cylinder`).
    - *Conditions aux limites*
        - `compute_frame_velocity` pilote un cadre de particules (une région) en vitesse ou en force imposée,
          composante par composante (`control_mode`), avec en option une montée linéaire de la force. Exemples :
          `example/spheres/impose_frame` et `example/polyhedra/impose_frame_fragmentation`.

    **🔧 Modifications et améliorations**

    - *Champ de forces* : `multimat_contact_params`, `drivers_contact_params` et `inner_bond_params` désignent les
      paramètres par `group1`/`group2` (ou `group`) au lieu des noms de types (`mat1`/`mat2`/`mat`). Voir
      [Multi-matériaux](../User/ForceField/multimat.md).
    - *Champs* : réécriture de `set_fields`. Les valeurs sont appliquées en un seul parcours de la grille, et les
      valeurs aléatoires (`sigma_velocity`, `sigma_angular_velocity`, `random_quaternion`) sont tirées à partir de
      l'identifiant de la particule ; elles ne dépendent donc plus du nombre de processus MPI ni de l'ordre des types.
      L'ancienne implémentation reste disponible sous le nom `set_fields_deprecated`.
    - *Performances* : `number_weight_contact_polyhedron` tourne sur GPU ; nouveau modèle de coût DEM pour
      l'équilibrage de charge ; moins de redistributions de particules dans certains opérateurs d'E/S (`restart`,
      lecteur de dump des interactions) ; résumé de profilage désactivé par défaut, car son coût n'est pas négligeable
      sur les très longs calculs.
    - *Entrées / sorties* : l'écriture d'un dump en fin de simulation est désactivée par défaut.
    - *ParaView* : `write_paraview_polyhedra` écrit des grilles non structurées parallèles (`.pvtu`/`.vtu`), avec des
      champs par polyèdre sélectionnés par le slot `fields` ; c'est désormais la sortie par défaut des polyèdres, et
      l'ancienne version `.pvtp` a été supprimée. Les tableaux sont écrits en binaire par défaut (zlib + base64) :
      `compression` règle le niveau (`default`, `min`, `max` ou `[0-9]`) et `binary_mode: false` produit de l'ascii. Les sorties
      ParaView par défaut sont définies dans `config_paraview.msp`.
    - *Refactorisation* : `Interaction` et `Classifier` réécrits avec les spans et tuples d'onika ;
      `InteractionWrapper` remplacé par `ClassifierContainer::View` et `InteractionDispatcher` par
      `ClassifierDispatcher` ; plusieurs méthodes de forme/OBB renommées (`add_radius` → `set_radius`, `get_normal` →
      `compute_normal`, `OBB::rotate` → `rotate_in_place`, ...) et `mass` → `system_mass` dans `driver_params` ;
      corrections Doxygen.
    - *Tests / CI* : tests de vérification de la loi de Hooke dans `example/spheres/verif_hooke` ; test de non-régression
      de `restart` avec quatre types de drivers ; MPICH en CI.

    **🐛 Corrections**

    - `particle_counter` écrit le nombre global de particules au lieu de celui du processus MPI 0.
    - Les forces et moments des drivers sont sommés sur l'ensemble des processus MPI, ce dont l'extracteur de drivers
      a besoin en parallèle.
    - L'exécution s'arrête lorsque plusieurs formes portent le même nom.
    - Les pointeurs d'un `OBBTree` sont correctement réinitialisés.
    - Correction d'un interblocage dans le destructeur des verrous OpenMP et d'une petite fuite mémoire dans
      `grid_stl_mesh`.
    - `ghost_update` ne saute plus les sous-domaines sans particules (nécessaire au couplage avec LBM).
    - Les messages de contact présentent les distances négatives comme des interpénétrations.

??? note "v1.2.2 (07/26)"

    **✨ Nouvelles fonctionnalités**

    - *Fragmentation / liaisons internes* : opérateur de modification aléatoire du rayon des sphères ; liaisons
      internes et drivers dans la contrainte par particule ; modes de critère (mixte et séparé) ;
      `dump_broken_interface` et un script de post-traitement ParaView ; critère en énergie de contrainte ; liaisons
      internes dans la sortie du réseau de contacts.
    - *ParaView* : `ParaviewNetwork` et critère d'écriture des interactions améliorés ; champ `cluster` dans
      `paraview_polyhedra` ; sortie ParaView des cylindres ; export au format `pvtu`.
    - *Drivers* : `driver_params` et `MotionType` réécrits ; facteur d'échelle du pas de temps dans les schémas des
      drivers ; extracteur de drivers ; corrections de surface des drivers sur GPU.

    **🔧 Modifications et améliorations**

    - *Performances* : étape de construction des listes d'interactions intégrée ; `unclassify` optimisé par recherche
      dichotomique ; temps de compilation réduit pour contact polyhedron/sphere ; stockage dédié des données `rshape` ;
      mémoire scratch pour `nbh_polyhedron_gpu`.
    - *Refactorisation* : plugins drivers et shape nettoyés ; `classify`/`unclassify` et le gestionnaire d'interactions
      déplacés dans des fichiers `.cpp` ; `interaction_buffers` renommé `contact_state` ; nouvelle convention pour les
      membres de structures (`name` → `name_`).
    - *CI / compilation* : pipeline CI CUDA, avec CUDA 13.

    **🐛 Corrections**

    - Interactions fantômes dans `nbh_polyhedron_gpu` ; interactions mal formées dans les opérateurs `nbh` ;
      compilation en mode debug ; `grid_cell_values` mis à jour par `ghost_update` ; MEM PREFETCH avec CUDA 13 ; logs
      et tolérance d'identification des faces ; conditions périodiques avec le mode `DOMAIN_BOUNDS` (Rockable).

??? note "v1.2.1 (03/26)"

    - Nouveau plugin `deposit`, et nouvel opérateur d'ajout de particules à partir d'un fichier XYZ.
    - Sortie de grille passée de `grid_vtklegacy` à `grid_vtk`.
    - Prise en compte de poids dans le calcul des forces des liaisons internes.
    - Vérification supplémentaire dans `check_rcut`.

??? note "v1.2.0 (02/26)"

    **✨ Nouvelles fonctionnalités**

    - *Fragmentation* : interaction de liaison interne (refonte du système d'interactions), interfaces (ensembles de
      liaisons internes), routine de collage des polyèdres, champ `cluster`, `config_fragmentation.msp`.
    - *Formes* : bibliothèque de formes par défaut (`cube`, `sphere`, grain de riz `rice`).
    - *Drivers* : opérateur de déformation des maillages STL ; `Stl_mesh` renommé `RShapeDriver` ; `FORCE_MOTION`
      remplacé par le type de mouvement plus général `PARTICLE` ; opérateur de gel des particules ; les mouvements
      définis par expression prennent en compte les moments.

    **🔧 Modifications et améliorations**

    - *Performances* : interactions copiées dans la zone fantôme (MPI) ; critère d'interface de contact sur GPU ;
      structures `BackupDEM` mises à jour pour des points de reprise plus efficaces.
    - *Post-traitement* : cas de traction/cisaillement pour la validation de la fragmentation ; sorties ParaView des
      interfaces améliorées ; ordre des sommets corrigé dans l'export des interfaces.

    **🐛 Corrections** : compatibilité avec exaNBody 2.0.7 ; utilisation des régions dans `set_fields` ; détection du
    rayon depuis la forme.

??? note "v1.1.6 (12/25)"

    - Support de TinyExpr et quantités projetées ; opérateur de modification du mouvement ; pilotage des drivers STL
      par des moments ; script de visualisation des contraintes appliquées par les drivers par composante ; sortie
      ParaView des réseaux de contacts améliorée ; énumération DMT.
    - Corrections : comportement Rockable ; export ParaView des polyèdres et déplacement des sommets ; définition de la
      boîte de simulation et écrivain de dump Rockable ; bug MPI du mouvement de compression linéaire ; vérification de
      l'indicateur `preCompDone` dans les fichiers de formes.

??? note "v1.1.5 (10/25)"

    - Correction de `linear_compressive_forces` et de `linear_motion` lorsqu'une surface se déplace dans le sens négatif.
    - Nouveaux exemples : sphères avec mouvements linéaires, polyèdres avec force de compression linéaire.

??? note "v1.1.4 (09/25)"

    - Mouvement pendulaire pour le driver surface ; opérateur `check_consistency_grid_classifier` ; option de
      remise à l'échelle du rayon de Minkowski dans `read_shapes` ; génération du fichier `exadem-config`.
    - Exemples mis à jour et réorganisés (contrainte axiale, tambours tournants, `polyhedra/stl_mesh`,
      `polyhedra/balls`, `ball/driver`, `spheres/movable-wall`, analyses) ; exemples obsolètes de `depot` supprimés.
    - Tests de non-régression pour `sphere/cylinder_stl`, les conditions miroir, `polyhedra/defbox`,
      `polyhedra/stl_cylinder`, `spheres/piston` et l'entonnoir.

??? note "v1.1.3 (09/25)"

    - Exemple de mélangeur ; exemples avec de nombreux sommets ; OBBTree (issu de Rockable) pour la détection des
      collisions ; remise à l'échelle des formes à l'import.
    - Gestion des slots requis améliorée ; gestion des erreurs centralisée (`color_log::error`, `color_log::warning`).
    - Corrections : export ParaView des maillages STL ; fichiers MSP des drivers.

??? note "v1.1.2 (07/25)"

    - Fichiers de sortie Rockable ; nouvelle organisation interne des sommets ; options de `compute_cell_particles` ;
      mouvement vibrant (déplacement sinusoïdal) pour les drivers STL.
    - Correction : sortie ParaView des formes.

??? note "v1.1.1 (05/25)"

    - Opérateur `check_rcut` pour vérifier le rayon de coupure des interactions ; loi de contact multi-matériaux ;
      générateur RSA visant une fraction volumique ; slot pour surcharger les bornes du domaine dans `read_xyz` ;
      affichage du pas de temps critique.

??? note "v1.1.0 (03/25)"

    - Opérateur unifié d'initialisation des champs `set_fields`.
    - Types de mouvement des drivers `STATIONARY`, `LINEAR_MOTION`, `COMPRESSIVE_FORCE`, `LINEAR_FORCE_MOTION`,
      `FORCE_MOTION`, `LINEAR_COMPRESSIVE_MOTION`, `TABULATED` ; lecteur de fichiers STL binaires.
    - Analyses : barycentres et nombre de particules par type.
    - Sortie du réseau de contacts enrichie ; déformation du domaine pour les sphères et les polyèdres.

??? note "v1.0.2 (11/24)"

    - Drivers mobiles et tournants (avec un support particulier des maillages STL), opérateurs de pas de temps,
      opérateurs d'E/S des drivers.
    - Arborescence des fichiers de sortie (`io_config`), tenseur des contraintes du système, exemple d'écriture XYZ,
      scripts de post-traitement.
    - Grille de recherche plus rapide pour les maillages STL ; interactions stockées dans le classifier en structure de
      tableaux ; logs des interactions actives et de l'interpénétration maximale ; `hooke_force` renommé
      `contact_force` ; seules les cellules contenant des particules sont parcourues.
    - Corrections : chemins relatifs des formes ; statistiques d'interactions par driver.

??? note "v1.0.1 (06/24)"

    - Classifier des interactions ; conditions aux limites miroir d'exaNBody ; version GPU pour les polyèdres.
    - Drivers unifiés pour les sphères et les polyèdres.
    - Suppression des plugins obsolètes meshset et friction.
    - Nouveaux exemples : entonnoir, conditions miroir.
