---
icon: material/counter
---

# Compteurs et barycentres

## `particle_counter`

Compte les particules de chaque type présentes dans une région.

| Paramètre | Description |
| :--- | :--- |
| `name` | fichier de sortie, `ParticleCounter.txt` par défaut |
| `types` | types de particules, par exemple `[0, 1, 2]` (requis) |
| `region` | région, tout le domaine par défaut |

Ajoutez-le au batch `analyses` (voir `example/polyhedra/analyses/particle_counter.msp`) :

```yaml linenums="1"
global:
  simulation_analyses_frequency: 10000

analyses:
  - particle_counter:
     name: "ParticleTypes0And1.txt"
     types: [0, 1]
     region: BOX
```

Avec gnuplot :

```gnuplot linenums="1"
set key autotitle columnhead
set style data lines
plot for [i=2:3] 'ExaDEMOutputDir/ExaDEMAnalyses/ParticleTypes0And1.txt' using 1:i smooth mcsplines
```

<div class="gallery" markdown>

![Compteur](../../../en/images/particle_counter.gif)

![Courbe du compteur](../../../en/images/particle_counter_plot.png)

</div>

## `particle_barycenter`

Calcule, pour chaque type, le barycentre des particules situées dans une région.

| Paramètre | Description |
| :--- | :--- |
| `name` | fichier de sortie, `ParticleBarycenter.txt` par défaut |
| `types` | types de particules, par exemple `[0, 1, 2]` (requis) |
| `region` | région, tout le domaine par défaut |

Ajoutez-le au batch `analyses` (voir `example/polyhedra/analyses/particle_barycenter.msp`) :

```yaml linenums="1"
global:
  simulation_analyses_frequency: 10000

analyses:
  - particle_barycenter:
     name: BaraycenterBox.txt
     types: [0, 1]
     region: BOX
  - particle_barycenter:
     name: Baraycenter.txt
     types: [0, 1]
```

Avec gnuplot :

```gnuplot linenums="1"
set key autotitle columnhead
set style data lines
set title "Barycenter per particle type"
set xlabel "Position X"
set ylabel "Position Z"
plot "PolyhedraAnalysisBarycenterDir/ExaDEMAnalyses/Baraycenter.txt" u 2:4 w l title "Poly"
replot "PolyhedraAnalysisBarycenterDir/ExaDEMAnalyses/Baraycenter.txt" u 5:7 w l title "Octahedron"
set terminal png
set output "barycenter_plot.png"
replot
```

<div class="gallery" markdown>

![Barycentre](../../../en/images/particle_barycenter.gif)

![Courbe du barycentre](../../../en/images/barycenter_plot.png)

</div>
