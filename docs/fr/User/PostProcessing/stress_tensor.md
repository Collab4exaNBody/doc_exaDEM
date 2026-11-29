---
icon: material/sigma
---

# Tenseur des contraintes

Le tenseur des contraintes d'une particule vaut

$$
\sigma_{loc} = \sum_{ij \in I} f_{ij}\, c_{ij}^T
$$

avec $I$ les interactions actives, $f_{ij}$ la force entre les particules $i$ et $j$, et $c_{ij} = r_i - p_{ij}$ le
vecteur entre le centre $r_i$ de la particule $i$ et la position du contact $p_{ij}$. La contrainte du système vaut
$\sigma = \frac{1}{V} \sum_{loc} \sigma_{loc}$, avec $V$ le volume.

La contrainte par particule est calculée par `stress_tensor` (champ `stress`), la contrainte moyenne par
`avg_stress_tensor`, et le fichier de sortie est écrit par `write_stress_tensor`. Fixez
`analysis_dump_stress_tensor_frequency` dans le bloc `global` (`-1` par défaut, jamais) :

```yaml linenums="1"
global:
  simulation_end_iteration: 150000
  simulation_log_frequency: 1000
  simulation_paraview_frequency: 10000
  analysis_dump_stress_tensor_frequency: 1000
```

Le résultat est écrit dans `<dir_name>/AvgStressTensor.txt`, avec les colonnes
`Time Sxx Sxy Sxz Syx Syy Syz Szx Szy Szz`.

## Enchaînement

Cette fréquence déclenche le calcul des contraintes par particule, puis l'enchaînement de trois blocs : le volume, le
tenseur des contraintes moyen et la sortie.

```yaml linenums="1"
compute_volume:
  - domain_volume

global_stress_tensor:
  - avg_stress_tensor

dump_stress_tensor_if_triggered:
  condition: trigger_write_stress_tensor
  body:
    - compute_volume
    - global_stress_tensor
    - write_stress_tensor
```

Par défaut, le volume est celui du domaine de simulation. Pour un dépôt ou une autre simulation où le domaine ne
correspond pas au volume de l'échantillon, remplacez `compute_volume` par votre propre opérateur :

```yaml linenums="1"
compute_volume:
  - my_volume:
     my_param1: x
     my_param2: y
     my_param3: z
```

ou donnez un volume fixe :

```yaml linenums="1"
compute_volume: nop

global_stress_tensor:
  - avg_stress_tensor:
     volume: 21952
```

Exemple : `example/polyhedra/analyses/write_avg_stress.msp`, des hexapodes lâchés dans une boîte.

<div class="gallery" markdown>

![Début](../../../en/images/avgStressStart.png)

![Fin](../../../en/images/avgStressEnd.png)

</div>

`scripts/post_processing/avg_stress.gnu` trace les composantes :

```gnuplot linenums="1"
set key autotitle columnhead
N = system("awk 'NR==1{print NF}' AvgStressTensor.txt")
plot for [i=2:N] "AvgStressTensor.txt" u 1:i w l
set key autotitle columnhead
set term png
set output "avgStress.png"
replot
```

<figure markdown="span">
  ![Contrainte moyenne](../../../en/images/Analyses/avgStress.png){ width="500" }
</figure>
