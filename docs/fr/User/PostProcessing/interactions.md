---
icon: material/vector-link
---

# Interactions

## Sortie des interactions

Les opérateurs de contact peuvent exporter les principales informations de chaque interaction (voir les types
d'interactions des [sphères](../Particles/spheres.md#interactions) et des [polyèdres](../Particles/polyhedra.md#interactions))
en vue d'analyses après simulation. Il suffit de définir `analysis_interaction_dump_frequency` dans le bloc `global` :

```yaml linenums="1"
global:
  analysis_interaction_dump_frequency: 500
```

Les fichiers sont écrits dans `<dir_name>/ExaDEMAnalyses/` : pour chaque pas de sortie `XXX`, un dossier contient un
fichier par processus MPI, `Interaction_XXX/Interaction_XXX_MPIRANK.txt`. Chaque interaction y occupe une ligne, avec
les colonnes suivantes :

- l'identifiant de la particule $i$ (`uint64_t`) ;
- l'identifiant de la particule $j$, ou du driver pour les types 4 à 12 (`uint64_t`) ;
- les sous-identifiants des particules $i$ et $j$ (`int`) ;
- le type d'interaction (`int`, ≤ 13) ;
- le recouvrement (`double`, ≤ 0, > 0 pour les contacts cohésifs) ;
- la position du contact, la force normale et la force tangentielle (`Vec3d`) ;
- les positions des particules $i$ et $j$ (`Vec3d`, `[0,0,0]` pour un driver).

!!! warning "Attention"

    Les interactions inactives sont exclues, et chaque interaction symétrique n'est écrite qu'une fois.

!!! note

    Exemple : `example/polyhedra/analyses/interaction.msp`.

`scripts/post_processing/interaction_summary.py` lit l'ensemble des fichiers d'interactions et trace, en fonction du
pas, le nombre d'interactions par type (`types.pdf`) et leur nombre total (`count.pdf`). Il peut servir de point de
départ à d'autres analyses :

```bash
cd ExaDEMOutputDir/ExaDEMAnalyses
python3 PATH_TO_ExaDEM/scripts/post_processing/interaction_summary.py
```

Exemple : environ 104 000 octaèdres tombant dans un cylindre, sur 200 000 pas de $5\cdot10^{-5}$ s :

<figure markdown="span">
  ![Analyses](../../../en/images/Analyses/analyses.png){ width="600" }
</figure>

<div class="gallery" markdown>

<figure markdown="span">
  ![Types](../../../en/images/Analyses/types.png)
  <figcaption>`types.pdf`</figcaption>
</figure>

<figure markdown="span">
  ![Nombre](../../../en/images/Analyses/count.png)
  <figcaption>`count.pdf`</figcaption>
</figure>

</div>

!!! note

    Les interactions symétriques sont comptées deux fois par `interaction_summary.py`.

## `stats_interactions`

Affiche, par type, le nombre d'interactions actives et le nombre total d'interactions. Une interaction est active s'il
y a contact, c'est-à-dire si le frottement cumulé n'est pas nul. Cet opérateur, sans paramètre, se place de préférence
dans des étapes peu fréquentes, comme les sorties ParaView ou les points de reprise :

```yaml linenums="1"
+dump_data_paraview:
  - stats_interactions
```

```text
=====================================================
* Type of interaction      = active / total / ghost
* Number of interactions   = 369404 / 369404 / 0
* Vertex - Vertex          = 41623 / 41623 / 0
* Vertex - Edge            = 85161 / 85161 / 0
* Vertex - Face            = 21997 / 21997 / 0
* Edge   - Edge            = 23922 / 23922 / 0
* Vertex - Cylinder        = 0 / 0 / 0
* Vertex - Surface         = 3770 / 3770 / 0
* Vertex - Ball            = 0 / 0 / 0
* Vertex - Vertex (Driver) = 0 / 0 / 0
* Vertex - Edge (Driver)   = 0 / 0 / 0
* Vertex - Face (Driver)   = 0 / 0 / 0
* Edge   - Edge (Driver)   = 0 / 0 / 0
* Edge (Driver) - Vertex   = 0 / 0 / 0
* Face (Driver) - Vertex   = 0 / 0 / 0
* Vertice - Vertex (Stick) = 192931 / 192931 / 0
=====================================================
```
