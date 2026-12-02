---
icon: material/function
---

# Lois de contact

Une **loi de contact** donne la force entre deux particules en fonction de leur déplacement relatif. On distingue deux
sortes d'interactions : le contact pur et l'interaction cohésive. exaDEM propose les lois suivantes :

<div class="center-table" markdown>

| Nom | Nature | Description |
| :--- | :--- | :--- |
| `hooke` | contact pur | par défaut : force normale élastique linéaire, force normale visqueuse, frottement de Coulomb et résistance au roulement |
| `hertz` | contact pur | sphères uniquement : force normale élastique non linéaire (Hertz) définie par les matériaux (module d'Young, coefficient de Poisson), force normale visqueuse, frottement de Coulomb et résistance au roulement |
| `cohesive` | cohésive | ajoute une force normale de cohésion dépendant de la distance entre les particules |
| `dmt` | cohésive | ajoute une force d'adhésion au contact, modélisant la force de Van der Waals pour des particules dures |

</div>

Variables et constantes :

<div class="center-table" markdown>

| Variable | Description | | Constante | Description |
| :---: | :--- | --- | :---: | :--- |
| $cp$ | position du contact | | $\Delta t$ | pas de temps |
| $r_i$, $r_j$ | positions des particules $i$ et $j$ | | $\alpha_n$ | taux d'amortissement |
| $v_i$, $v_j$ | vitesses | | $k_n$ | raideur normale |
| $vrot_i$, $vrot_j$ | vitesses angulaires | | $k_t$ | raideur tangentielle |
| $m_i$, $m_j$ | masses | | $k_r$ | raideur en rotation |
| $\delta_n$ | interpénétration / recouvrement | | $\mu$ | coefficient de frottement |
| $v_t$ | vitesse tangentielle relative | | | |

</div>

## `hooke` : force normale élastique et frottement tangentiel

Dans la méthode des éléments discrets, les équations du mouvement (translations et rotations) sont discrétisées en
temps, et seuls les mouvements de corps rigide sont pris en compte. Les particules peuvent légèrement s'interpénétrer :
ces recouvrements jouent le rôle de variables de déformation. La force de contact totale entre les particules $i$ et
$j$ s'écrit

$$
\mathbf{f}_{ij} = f_n\,\mathbf{n} + \mathbf{f}_t
$$

où $f_n$ est la composante normale de la force de contact et $\mathbf{f}_t$ la force tangentielle ; toutes deux sont
exprimées dans le repère local du contact $(\mathbf{n}, \mathbf{t}, \mathbf{s})$ en fonction du recouvrement et du
déplacement tangentiel. Le recouvrement $\delta_n$ traduit une déformation normale localisée au voisinage du point de
contact. On suppose la force normale proportionnelle à $\delta_n$, ce qui revient à une formulation explicite par
pénalité : la répulsion élastique s'oppose à l'augmentation du recouvrement. Les particules étant quasi rigides, les
recouvrements doivent rester petits devant leur taille. La force normale vaut

$$
f_n = -k_n\,\delta_n + \nu_n\,v_n
$$

où $v_n$ est la composante normale de la vitesse relative et $\nu_n$ le coefficient d'amortissement visqueux. Ce
dernier se calcule à partir du taux d'amortissement $\alpha_n$ (`damp_rate`), lui-même lié au coefficient de
restitution $e_n$ :

$$
\nu_n = 2\,\alpha_n \sqrt{k_n\,m_{\text{eff}}}, \qquad
\alpha_n = \frac{-\ln e_n}{\sqrt{\ln^2 e_n + \pi^2}}, \qquad
m_{\text{eff}} = \frac{m_i\,m_j}{m_i + m_j}
$$

!!! note

    Les formules sont identiques à celles de Rockable (voir
    [les lois de force de Rockable](https://richefeu.github.io/rockable/forceLaws.html#default-model-keywork-default)),
    mais leur implémentation est adaptée aux structures de données d'exaDEM.

La force tangentielle traduit la résistance au glissement d'une particule sur l'autre. Elle dépend de la vitesse
tangentielle relative $v_t$ et d'une raideur tangentielle $k_t$ (`ktContact` dans Rockable), et elle est mise à jour de
manière incrémentale à chaque pas de temps depuis l'établissement du contact :

$$
f_t \leftarrow f_t + k_t\,v_t\,\Delta t
$$

La force tangentielle est bornée par le **critère de frottement de Coulomb** : $\|f_t\| \leq \mu\,f_n$. Elle est
remise à zéro dès que le contact est rompu.

## `hertz` : force normale élastique non linéaire (sphères)

La loi `hertz` n'est disponible que pour les sphères. Contrairement à la loi `hooke`, la raideur normale n'y est pas
un paramètre : elle dépend du recouvrement, des rayons des particules et des matériaux en contact, caractérisés par
leur module d'Young $E$ et leur coefficient de Poisson $\nu$.

<div class="center-table" markdown>

| Variable / constante | Description |
| :---: | :--- |
| $\delta = -\delta_n$ | recouvrement (positif en cas de contact) |
| $E_i$, $\nu_i$ | module d'Young et coefficient de Poisson du matériau de la particule (ou du driver) $i$ |
| $E^*$ | module d'Young réduit du contact |
| $R^*$ | rayon effectif du contact |
| $m^*$ | masse effective du contact |
| $\zeta$ | taux d'amortissement (`damp_rate`) |

</div>

$$
\frac{1}{E^*} = \frac{1 - \nu_i^2}{E_i} + \frac{1 - \nu_j^2}{E_j}, \qquad
R^* = \frac{R_i R_j}{R_i + R_j}, \qquad
m^* = \frac{m_i m_j}{m_i + m_j}
$$

La force normale est la somme de la force élastique de Hertz $f_e$ et d'une force d'amortissement visqueux ; elle
n'est jamais attractive :

$$
f_e = \frac{4}{3} E^* \sqrt{R^*}\,\delta^{3/2}, \qquad f_n = \max\left(0,\; f_e + c\,v_n\right)
$$

Le coefficient d'amortissement $c$ se déduit de la raideur tangente $k$ du contact :

$$
k = \frac{d f_e}{d\delta} = 2 E^* \sqrt{R^* \delta}, \qquad c = 2\,\zeta\sqrt{m^* k}
$$

$c$ croît donc comme $\delta^{1/4}$, et le coefficient de restitution $e_n$ ne dépend que de $\zeta$, et non de la
vitesse, des masses, des rayons ou de $E^*$. La relation entre $e_n$ et $\zeta$ n'est pas la même que pour la loi
`hooke` ; en voici quelques valeurs de référence :

<div class="center-table" markdown>

| $e_n$ | 0,9 | 0,7 | 0,5 | 0,3 |
| :--- | :---: | :---: | :---: | :---: |
| $\zeta$ (`damp_rate`) | 0,0312797 | 0,1115664 | 0,2330340 | 0,4539161 |

</div>

La force tangentielle et la résistance au roulement sont celles de la loi `hooke` ($k_t$ et $k_r$ constants). Le seuil
de Coulomb est calculé à partir de la force élastique de Hertz : $\|\mathbf{f}_t\| \leq \mu\,f_e$. Les lois
`cohesive` et `dmt` se combinent avec la loi `hertz` comme avec la loi `hooke`, $k_n \delta_n$ et le terme
d'amortissement étant alors remplacés par la force normale de Hertz.

!!! warning "Pas de temps"

    Le pas de temps critique n'est pas estimé pour la loi `hertz`. Choisissez un pas de temps égal à une petite
    fraction du temps de contact de Hertz :

    $$
    t_c \approx 2.87 \left( \frac{(m^*)^2}{R^* (E^*)^2 v_0} \right)^{1/5}
    $$

    avec $v_0$ la vitesse d'impact.

La validation de cette loi est présentée dans [Vérification de la loi de Hertz](hertz_verification.md).

## `cohesive` : force normale de cohésion

Cette loi nécessite deux paramètres supplémentaires :

| Constante | Description |
| :---: | :--- |
| $fc$ | seuil de force de cohésion |
| $dncut$ | distance de coupure de l'interaction cohésive |

Trois cas se présentent selon la valeur de l'interpénétration $\delta_n$ :

=== "$\delta_n < -dncut$"

    $$
    \mathbf{f}_{ij} = -k_n\,\delta_n + \nu_n\,v_n + k_t\,v_t\,\Delta t
    $$

    avec $\nu_n = 2\,\alpha_n\sqrt{k_n\,m_{eff}}$, $m_{eff} = \frac{m_i m_j}{m_i + m_j}$ et la vitesse relative

    $$
    v_n = \left(v_i - (cp - r_i) \wedge vrot_i\right) - \left(v_j - (cp - r_j) \wedge vrot_j\right)
    $$

=== "$-dncut < \delta_n < 0$"

    $$
    \mathbf{f}_{ij} = f_n + k_t\,v_t\,\Delta t, \qquad
    f_n = \max\left(-fc,\; -k_n\,\delta_n + \nu_n\,v_n\right)
    $$

=== "$0 < \delta_n < dncut$"

    $$
    \mathbf{f}_{ij} = \left(\frac{fc}{dncut}\,\delta_n - fc\right)\mathbf{n}
    $$

    avec $\mathbf{n}$ le vecteur unitaire de la particule $i$ vers la particule $j$.

!!! warning "Attention"

    La force de cohésion (`dncut`) n'est appliquée qu'avec les opérateurs `contact_[*]_[*]_[*]_cohesive`. Avec les
    autres opérateurs, seul le cas $\delta_n < 0$ est pris en compte.

## `dmt` : force normale d'adhésion (Van der Waals)

Le modèle DMT (Derjaguin–Muller–Toporov) sert habituellement à calculer des forces d'arrachement, c'est-à-dire la force
nécessaire pour séparer deux objets rigides en contact, à partir d'un bilan énergétique global. Il fait intervenir un
paramètre supplémentaire, $\gamma$, l'énergie d'adhésion par unité de surface. En cas de contact, une force $f_{DMT}$
s'ajoute à la force normale :

$$
f_n \leftarrow f_n - f_{DMT}, \qquad f_{DMT} = 2\pi R_{eff}\,\gamma, \qquad R_{eff} = \frac{R_i R_j}{R_i + R_j}
$$

!!! note

    La force DMT venant s'ajouter à la force normale, elle doit être associée à une loi de contact pur, `hooke` ou
    `hertz`.
