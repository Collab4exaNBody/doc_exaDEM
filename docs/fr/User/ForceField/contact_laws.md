---
icon: material/function
---

# Lois de contact

Une **loi de contact** calcule la force entre deux particules à partir de leur déplacement relatif. Il y a deux sortes
d'interactions : le contact pur et l'interaction cohésive. Les lois disponibles dans exaDEM sont :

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
temps et seuls les déplacements de corps rigide sont considérés. De petits recouvrements entre particules sont
autorisés et servent de variables de déformation. La force de contact totale entre la particule $i$ et la particule
$j$ s'écrit

$$
\mathbf{f}_{ij} = f_n\,\mathbf{n} + \mathbf{f}_t
$$

où $f_n$ est la composante normale de la force de contact et $\mathbf{f}_t$ le vecteur force tangentielle, exprimés
dans le repère local du contact $(\mathbf{n}, \mathbf{t}, \mathbf{s})$ en fonction du recouvrement et du déplacement
tangentiel. Le recouvrement $\delta_n$ représente une déformation normale localisée près du point de contact. On
suppose une relation linéaire entre la force normale et $\delta_n$, cohérente avec une formulation explicite par
pénalité : la répulsion élastique empêche le recouvrement de croître. Les particules étant quasi rigides, les
recouvrements doivent rester petits devant leur taille. La force normale vaut

$$
f_n = -k_n\,\delta_n + \nu_n\,v_n
$$

où $v_n$ est la composante normale de la vitesse relative et $\nu_n$ le coefficient d'amortissement visqueux. $\nu_n$
est calculé à partir du taux d'amortissement $\alpha_n$ (`damp_rate`), lui-même relié au coefficient de restitution
$e_n$ :

$$
\nu_n = 2\,\alpha_n \sqrt{k_n\,m_{\text{eff}}}, \qquad
\alpha_n = \frac{-\ln e_n}{\sqrt{\ln^2 e_n + \pi^2}}, \qquad
m_{\text{eff}} = \frac{m_i\,m_j}{m_i + m_j}
$$

!!! note

    Les formules sont celles de Rockable (voir
    [les lois de force de Rockable](https://richefeu.github.io/rockable/forceLaws.html#default-model-keywork-default)),
    avec une implémentation adaptée aux structures de données d'exaDEM.

La force tangentielle représente la résistance au glissement des particules l'une contre l'autre. Elle est calculée à
partir de la vitesse tangentielle relative $v_t$ et d'une raideur tangentielle $k_t$ (`ktContact` dans Rockable), et
mise à jour de façon incrémentale à chaque pas de temps depuis le début du contact :

$$
f_t \leftarrow f_t + k_t\,v_t\,\Delta t
$$

Le **modèle de frottement de Coulomb** borne la force tangentielle : $\|f_t\| \leq \mu\,f_n$. La force de frottement
est remise à zéro dès que le contact est perdu.

## `hertz` : force normale élastique non linéaire (sphères)

La loi `hertz` n'est disponible que pour les sphères. Contrairement à la loi `hooke`, la raideur normale n'est pas un
paramètre : elle dépend du recouvrement, des rayons des particules et des matériaux en contact, décrits par leur module
d'Young $E$ et leur coefficient de Poisson $\nu$.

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

La force normale est la somme de la force élastique de Hertz $f_e$ et d'une force d'amortissement visqueux, et n'est
jamais attractive :

$$
f_e = \frac{4}{3} E^* \sqrt{R^*}\,\delta^{3/2}, \qquad f_n = \max\left(0,\; f_e + c\,v_n\right)
$$

Le coefficient d'amortissement $c$ est calculé à partir de la raideur tangente $k$ du contact :

$$
k = \frac{d f_e}{d\delta} = 2 E^* \sqrt{R^* \delta}, \qquad c = 2\,\zeta\sqrt{m^* k}
$$

$c$ croît donc comme $\delta^{1/4}$, et le coefficient de restitution $e_n$ ne dépend que de $\zeta$ (pas de la
vitesse, des masses, des rayons ni de $E^*$). La relation entre $e_n$ et $\zeta$ diffère de celle de la loi `hooke` ;
quelques valeurs de référence :

<div class="center-table" markdown>

| $e_n$ | 0.9 | 0.7 | 0.5 | 0.3 |
| :--- | :---: | :---: | :---: | :---: |
| $\zeta$ (`damp_rate`) | 0.0312797 | 0.1115664 | 0.2330340 | 0.4539161 |

</div>

La force tangentielle et la résistance au roulement sont celles de la loi `hooke` ($k_t$ et $k_r$ constants). La borne
de Coulomb est calculée à partir de la force élastique de Hertz : $\|\mathbf{f}_t\| \leq \mu\,f_e$. Les lois
`cohesive` et `dmt` peuvent être combinées avec la loi `hertz` comme avec la loi `hooke` ($k_n \delta_n$ et le terme
d'amortissement sont alors remplacés par la force normale de Hertz).

!!! warning "Pas de temps"

    Le pas de temps critique n'est pas estimé pour la loi `hertz`. Choisissez-le comme une petite fraction du temps de
    contact de Hertz :

    $$
    t_c \approx 2.87 \left( \frac{(m^*)^2}{R^* (E^*)^2 v_0} \right)^{1/5}
    $$

    avec $v_0$ la vitesse d'impact.

La vérification de cette loi est décrite dans [Vérification de la loi de Hertz](hertz_verification.md).

## `cohesive` : force normale de cohésion

Cette loi nécessite deux paramètres supplémentaires :

| Constante | Description |
| :---: | :--- |
| $fc$ | seuil de force de cohésion |
| $dncut$ | distance de coupure de l'interaction cohésive |

Trois cas se présentent, selon l'interpénétration $\delta_n$ :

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

    La force de cohésion (`dncut`) n'est appliquée qu'avec les opérateurs `contact_[*]_[*]_[*]_cohesive`. Sinon, seul le
    cas $\delta_n < 0$ est considéré.

## `dmt` : force normale d'adhésion (Van der Waals)

Le modèle DMT (Derjaguin–Muller–Toporov) sert en général à calculer des forces d'arrachement (la force nécessaire pour
séparer deux objets rigides en contact), à partir d'un bilan énergétique global. Il nécessite un paramètre
supplémentaire, $\gamma$, l'énergie d'adhésion par unité de surface. En cas de contact, une force $f_{DMT}$ s'ajoute à
la force normale :

$$
f_n \leftarrow f_n - f_{DMT}, \qquad f_{DMT} = 2\pi R_{eff}\,\gamma, \qquad R_{eff} = \frac{R_i R_j}{R_i + R_j}
$$

!!! note

    La force DMT s'ajoute à la force normale : elle nécessite une loi de contact pur, `hooke` ou `hertz`.
