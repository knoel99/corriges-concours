# CCINP TPC — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/22b2ff913fda0ad6ea4587cc20e0211793230c03#diff-17ade8e16f138b247e15d15478cfc6366a01b501e76afec7246f30d1ed2369d2) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2021 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **55 questions** au total :

- **Problème 1 — Couche antireflet** (Q1 à Q15) : optique des dioptres et interférences en couche mince appliquées aux traitements antireflets — coefficients de Fresnel en incidence normale (Q1–Q2), conditions d'interférences destructives (Q3–Q7), dimensionnement à partir de la courbe CIE $V(\lambda)$ et du verre BK7 (Q8–Q12), contrôle interférométrique de l'épaisseur du dépôt (Q13–Q15) ;
- **Problème 2 — Effet Hall classique et quantique** (Q16 à Q55) : conduction dans le modèle de Drude (Q16–Q24), effet Hall classique et sondes de Hall (Q25–Q37), puis effet Hall quantique : puits infini à 1D puis 2D (Q38–Q45), niveaux de Landau en champ magnétique (Q46–Q50), remplissage et quantification de la résistance de Hall (Q51–Q55).

## Problème 1 — Couche antireflet

## Partie I — Intérêt d'une couche antireflet

### Q1
#### Solution
Ordres de grandeur usuels : air $n_1 \approx 1{,}00$ ; verre ordinaire $n_3 \approx 1{,}5$.

$$\begin{aligned}
r_{13} &= \frac{n_1 - n_3}{n_1 + n_3}\\
&= \frac{1{,}0 - 1{,}5}{1{,}0 + 1{,}5}\\
&= -0{,}20
\end{aligned}$$

$$R = r_{13}^{2} = 0{,}04$$

**Environ 4 % de l'intensité lumineuse incidente est réfléchie** à la face air → verre. Dans le sens verre → air, $r_{31} = (n_3 - n_1)/(n_3 + n_1) = +0{,}20$, donc le même coefficient énergétique $R = 0{,}04$ : **4 % également** (la réflexion énergétique est la même dans les deux sens).

### Q2
#### Solution
Chaque face transmet la fraction $T = 1 - R = 0{,}95$ du flux qui l'atteint. Si le flux traverse $n$ dioptres avant le capteur, le flux transmis vaut $I_0 T^n$. Lors de la prise de vue, le miroir est relevé. La figure 1b montre **quatre lentilles**, chacune traversée sur ses deux faces, soit $n = 8$.

$$\frac{I_{\text{capteur}}}{I_0} = T^{8} = 0{,}95^{8} \approx 0{,}663$$

**Environ 66 % du flux lumineux incident atteint effectivement le capteur**. Les réflexions font perdre environ un tiers du flux. Avec un objectif réel comportant $N$ lentilles ($2N$ faces), la fraction transmise serait $0{,}95^{2N}$ : la perte croît vite avec le nombre de faces. **Conclusion** : le traitement antireflet est d'intérêt général, et d'autant plus nécessaire que l'optique comporte de nombreuses lentilles.

## Partie II — Paramètres d'une couche antireflet

### Q3
#### Solution
Sous incidence normale, le rayon 2 effectue un aller-retour dans la couche d'indice $n_2$ et d'épaisseur $e_2$, soit une distance optique supplémentaire $2 n_2 e_2$ par rapport au rayon 1 réfléchi sur la face supérieure. Les deux réflexions (interfaces 1→2 et 2→3) se font chacune sur un milieu plus réfringent ($n_1 < n_2 < n_3$) : le déphasage de π à la réflexion est le même pour les deux rayons et se compense dans la différence de marche. D'où :

$$\boxed{\delta = 2 n_2 e_2}$$

### Q4
#### Solution
La différence de phase associée vaut :

$$\Delta\varphi = \frac{2\pi}{\lambda_0}\,\delta = \frac{4\pi n_2 e_2}{\lambda_0}$$

Interférences destructives : $\Delta\varphi = (2p+1)\pi$ avec $p \in \mathbb{N}$, d'où :

$$\boxed{e_2 = (2p+1)\,\frac{\lambda_0}{4 n_2}, \quad p \in \mathbb{N}}$$

### Q5
#### Solution
Par les formules admises en incidence normale :

$$\begin{aligned}
r_{12} &= \frac{n_1 - n_2}{n_1 + n_2}\\
r_{23} &= \frac{n_2 - n_3}{n_2 + n_3}
\end{aligned}$$

$r_{21}$ est le coefficient de réflexion en amplitude à l'interface 2→1, pour une onde incidente se propageant dans le milieu 2 :

$$r_{21} = \frac{n_2 - n_1}{n_2 + n_1} = -r_{12}$$

(relation de Stokes : le coefficient change de signe au passage de l'interface dans l'autre sens).

### Q6
#### Solution
Si $n_2 = n_3$, alors $r_{23} = 0$ et l'expression admise donne :

$$\begin{aligned}
I_r &= I_0\,\frac{r_{12}^{2}}{1}\\
&= I_0\, r_{12}^{2}\\
&= I_0 \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^{2}
\end{aligned}$$

On retrouve le résultat de la partie I : réflexion sur un **dioptre unique** air/verre (la couche étant optiquement identique au substrat), soit $R = \left(\dfrac{n_1 - n_3}{n_1 + n_3}\right)^{2}$.

### Q7
#### Solution
Des interférences destructives totales ($I_r = 0$) exigent $r_{12} = r_{23}$ (le dénominateur $1 - 2r_{12}r_{23} + r_{12}^2 r_{23}^2 = (1 - r_{12}r_{23})^2$ reste fini et non nul). Avec $n_1 < n_2 < n_3$, $r_{12} < 0$ et $r_{23} < 0$ :

$$\frac{n_1 - n_2}{n_1 + n_2} = \frac{n_2 - n_3}{n_2 + n_3}$$

En développant : $n_1 n_3 - n_2^2 = n_2^2 - n_1 n_3$, d'où :

$$\boxed{n_2 = \sqrt{n_1 n_3}}$$

## Partie III — Exploitation

### Q8
#### Solution
Il faut annuler la réflexion là où l'œil est le plus sensible : le maximum de la courbe d'efficacité lumineuse spectrale relative $V(\lambda)$ du document 1 (vision photopique, CIE) est atteint pour :

$$\boxed{\lambda_0 \approx 555\ \text{nm}}$$

(valeur usuelle, souvent arrondie à 550 nm). Les couches antireflet sont donc réalisées pour $\lambda_0 \approx 555$ nm.

### Q9
#### Solution
À $555\ \mathrm{nm}$, on se situe entre les raies e ($546{,}1\ \mathrm{nm}$) et d ($587{,}6\ \mathrm{nm}$) du document 2. Une interpolation linéaire donne

$$n_3 \simeq 1{,}51872 + \frac{555-546{,}1}{587{,}6-546{,}1}(1{,}51680-1{,}51872) \simeq 1{,}5183.$$

$$n_2 = \sqrt{n_1 n_3} \simeq 1{,}2322 \approx \boxed{1{,}23}$$

Épaisseur minimale ($p = 0$), avec $\lambda_0 = 555$ nm :

$$e_{2,\min} = \frac{\lambda_0}{4 n_2} \simeq \frac{555\ \mathrm{nm}}{4 \times 1{,}2322} \approx \boxed{113\ \mathrm{nm}}$$

L'épaisseur obtenue pour $p=0$ est de l'ordre du dixième de micromètre, réalisable par dépôt en couche mince. L'indice requis est en revanche plus faible que ceux des trois matériaux réels du tableau 1. **Aucun de ces trois dépôts ne peut annuler entièrement la réflexion.**

### Q10
#### Solution
À épaisseur $e_2$ fixée, la différence de phase entre les deux rayons réfléchis, $\Delta\varphi = 4\pi n_2 e_2/\lambda_0$, dépend de la longueur d'onde $\lambda_0$. La condition d'interférences destructives $e_2 = (2p+1)\lambda_0/(4n_2)$ n'est réalisée, pour la couche d'épaisseur minimale de Q9, qu'à une seule longueur d'onde du visible (environ 555 nm). La dispersion des indices modifie aussi les coefficients de réflexion. Aux autres longueurs d'onde du visible, la réflexion n'est que partiellement annulée. **L'intensité réfléchie dépend donc de la longueur d'onde.**

### Q11
#### Solution
**La courbe 1 correspond au verre sans traitement.** Dans le vert, $R=[(1-n_3)/(1+n_3)]^2 \simeq 4{,}24\,\%$. La légère décroissance de la courbe suit celle de l'indice du BK7 quand la longueur d'onde augmente (document 2).

Pour les dépôts, on remplace $r_{12}$ et $r_{23}$ par leurs expressions de Q5 dans la loi de Q7. Au minimum, vers $550\ \mathrm{nm}$, on obtient

$$\begin{aligned}
\frac{I_{r,\min}}{I_0}&=\left(\frac{r_{12}-r_{23}}{1-r_{12}r_{23}}\right)^2\\
&=\left(\frac{n_1n_3-n_2^2}{n_1n_3+n_2^2}\right)^2.
\end{aligned}$$

Plus l'indice est proche de l'indice optimal de Q9, plus le minimum est bas pour les matériaux proposés. On peut donc identifier les courbes de la figure 5 en les classant de haut en bas au voisinage du minimum.

- **Courbe 2** — M3 ($n_2=1{,}38$), minimum calculé de 1,27 %.
- **Courbe 3** — M2 ($n_2=1{,}35$), minimum de 0,83 %.
- **Courbe 4** — M1 ($n_2=1{,}33$), minimum de 0,58 %.
- **Courbe 5** — X ($n_2=1{,}23$), minimum presque nul.

### Q12
#### Solution
La condition d'interférences destructives n'étant réalisée qu'autour de $\lambda_0 = 555$ nm, les composantes spectrales éloignées — le **bleu** (≈ 450 nm) et le **rouge** (≈ 650–700 nm) — restent partiellement réfléchies (à 450 nm, $\Delta\varphi \simeq \pi\lambda_0/\lambda \approx 3{,}9$ rad au lieu de $\pi$). Le reflet résiduel est donc **coloré : violet / pourpre** (superposition du bleu et du rouge non annulés, le vert étant davantage atténué).

## Partie IV — Contrôle de l'épaisseur du dépôt

### Q13
#### Solution
D'après le tableau 2 : $I_1 = 2{,}00\,\%$ et $I_2 = 1{,}70\,\%$ de $I_0$, tandis que $I_3 = 6{,}10\times 10^{-4}\,\%$. Le troisième rayon réfléchi est négligeable devant les deux premiers :

$$\frac{I_3}{I_1} = \frac{6{,}10\times 10^{-4}}{2{,}00} \approx 3\times 10^{-4} \ll 1$$

À partir du rayon 2, chaque aller-retour supplémentaire multiplie l'intensité par $I_3/I_2 \simeq 3{,}6\times 10^{-4}$. Le rapport des amplitudes correspondantes vaut donc $\sqrt{I_3/I_2}\simeq 0{,}019$. Les deux premiers rayons ont des intensités comparables ($I_2/I_1=0{,}85$), ce qui assure un bon contraste. **Un modèle à deux ondes suffit en première approche.**

### Q14
#### Solution
Posons $\varphi=4\pi n_2 e_2/\lambda_0$. On utilise directement la loi du capteur donnée sous Q13, avec la référence $I_0$ de cette loi.

$$\begin{aligned}
I(e_2)&=2I_0(1+\cos\varphi),\\
\frac{dI}{de_2}&=-\frac{8\pi n_2 I_0}{\lambda_0}\sin\varphi.
\end{aligned}$$

Sur une branche de pente non nulle, au premier ordre autour de l'épaisseur mesurée, $\Delta I\simeq |dI/de_2|\,\Delta e_2$. Il vient

$$\boxed{\Delta e_2 \simeq \frac{\lambda_0}{8\pi n_2\left|\sin(4\pi n_2 e_2/\lambda_0)\right|}\,\frac{\Delta I}{I_0}}.$$

À un extremum, la pente s'annule et cette approximation ne s'applique plus.

### Q15
#### Solution
Pour M1, $n_2=1{,}33$. Avec $\lambda_0=550\ \mathrm{nm}$ et $e_2=100\ \mathrm{nm}$, la phase vaut $3{,}039\ \mathrm{rad}$ et son sinus vaut environ $0{,}103$. Pour $\Delta I/I_0=0{,}0200$, Q14 donne

$$\Delta e_2 \simeq \frac{550\ \mathrm{nm}\times 0{,}0200}{8\pi\times 1{,}33\times 0{,}103} \simeq \boxed{3{,}2\ \mathrm{nm}}.$$

L'estimation locale représente environ $3{,}2\,\%$ de l'épaisseur. Mais le premier minimum est à $\lambda_0/(4n_2)\simeq 103{,}4\ \mathrm{nm}$. À $100\ \mathrm{nm}$, $I/I_0 \simeq 1{,}06\,\%$ est déjà inférieur au seuil de $2\,\%$. **La mesure est donc peu fiable près de l'extinction.** La linéarisation y est fragile et deux épaisseurs de part et d'autre du minimum peuvent donner la même intensité.

## Problème 2 — Effet Hall classique et quantique

## Partie I — Effet Hall classique

### Q16
#### Solution
« Non relativiste » signifie que la vitesse des électrons vérifie $v \ll c$ (énergie cinétique très inférieure à $mc^2 \approx 511$ keV) : la mécanique newtonienne s'applique avec la masse au repos $m$, sans correction relativiste.

### Q17
#### Solution
La densité volumique de courant s'écrit $\vec{j} = n_v q \vec{v} = -n_v e \vec{v}$. Avec $\vec{v} = -v\,\vec{u_x}$ :

$$\vec{j} = n_v e v\,\vec{u_x}$$

Par définition de l'intensité, uniformément répartie sur la section $S = ab$ :

$$\boxed{I = j\,S = n_v e v\, a b}$$

### Q18
#### Solution
PFD sur un électron (poids négligé) : $m\dfrac{d\vec{v}}{dt} = -e\vec{E} - \alpha\vec{v}$. Après division par $m$, on obtient

$$\boxed{\frac{d\vec{v}}{dt}+\frac{\vec{v}}{\tau}=-\frac{e}{m}\vec{E}}$$

avec

$$\boxed{\tau = \frac{m}{\alpha}}$$

Comme $\vec{v}=-v\vec{u_x}$, l'équation pour la norme est $dv/dt+v/\tau=eE_0/m$. Si l'on coupe le champ, $v(t)=v(0)e^{-t/\tau}$. Ainsi $\tau$ est le **temps de relaxation** de la vitesse de dérive.

### Q19
#### Solution
De $\vec{j} = -n_v e \vec{v}$, on tire $\vec{v} = -\vec{j}/(n_v e)$ et $\dfrac{d\vec{v}}{dt} = -\dfrac{1}{n_v e}\dfrac{d\vec{j}}{dt}$. En reportant dans l'équation de Q18 et en multipliant par $-n_v e$ :

$$\boxed{\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} = \frac{n_v e^{2}}{m}\,\vec{E}}$$

### Q20
#### Solution
En régime stationnaire ($d\vec{j}/dt = 0$) :

$$\vec{j} = \frac{n_v e^{2}\tau}{m}\,\vec{E} = \gamma \vec{E}$$

avec

$$\boxed{\gamma = \frac{n_v e^{2}\tau}{m}}$$

C'est la **loi d'Ohm locale**.

### Q21
#### Solution
Aluminium : 3 électrons de valence par atome ($3s^2 3p^1$) ; maille CFC (4 atomes par maille), de paramètre $a = 2\sqrt{2}\,r_{\mathrm{Al}} = 2\sqrt{2}\times 125\ \text{pm} = 354$ pm. Densité d'atomes $4/a^3 \approx 9{,}05\times 10^{28}\ \mathrm{m}^{-3}$, d'où :

$$n_v = 3 \times \frac{4}{a^3} \approx 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$$

$$\tau = \frac{m\gamma}{n_v e^{2}} = \frac{9{,}1\times 10^{-31} \times 37{,}7\times 10^{6}}{2{,}7\times 10^{29} \times (1{,}6\times 10^{-19})^{2}} \approx \boxed{5{,}0\times 10^{-15}\ \text{s} \approx 5\ \text{fs}}$$

En régime sinusoïdal, le modèle donne en notation complexe $\underline{\vec{j}} = \gamma\underline{\vec{E}}/(1 + i\omega\tau)$ : la loi $\vec{j} = \gamma\vec{E}$ reste valable tant que $\omega\tau \ll 1$, soit $f \ll \dfrac{1}{2\pi\tau} \approx 3\times 10^{13}$ Hz. **La loi d'Ohm locale est valable dans tout le domaine usuel** (jusqu'à l'infrarouge lointain) ; elle cesse de s'appliquer aux fréquences optiques ($\sim 10^{14}$–$10^{15}$ Hz).

### Q22
#### Solution
Équation de conservation de la charge :

$$\boxed{\frac{\partial \rho}{\partial t} + \operatorname{div}\,\vec{j} = 0}$$

### Q23
#### Solution
Maxwell-Gauss : $\operatorname{div}\,\vec{E} = \rho/\varepsilon_0$. Avec la loi locale avec inertie (Q19), $\vec{E} = \dfrac{m}{n_v e^2}\left(\dfrac{d\vec{j}}{dt} + \dfrac{\vec{j}}{\tau}\right)$, d'où :

$$\frac{m}{n_v e^2}\left(\frac{d\,\operatorname{div}\,\vec{j}}{dt} + \frac{\operatorname{div}\,\vec{j}}{\tau}\right) = \frac{\rho}{\varepsilon_0}$$

Avec $\operatorname{div}\,\vec{j} = -\partial\rho/\partial t$ (Q22) :

$$\boxed{\frac{d^{2}\rho}{dt^{2}} + \frac{\omega_P}{Q}\,\frac{d\rho}{dt} + \omega_P^{2}\,\rho = 0}$$

avec

$$\boxed{\omega_P = \sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

$$\boxed{Q = \omega_P\tau = \frac{m}{\alpha}\sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

($\omega_P/Q = 1/\tau = \alpha/m$). La pulsation plasma $\omega_P$ conditionne la propagation des ondes électromagnétiques dans un **plasma**. Dans le modèle d'un plasma froid, non magnétisé et sans collisions, les ondes électromagnétiques transverses sont évanescentes pour $\omega < \omega_P$.

### Q24
#### Solution
Avec $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$ :

$$\omega_P = \sqrt{\frac{2{,}7\times 10^{29} \times (1{,}6\times 10^{-19})^{2}}{9{,}1\times 10^{-31} \times 8{,}8\times 10^{-12}}} = \sqrt{8{,}6\times 10^{32}} \approx \boxed{2{,}9\times 10^{16}\ \text{rad}\cdot\text{s}^{-1}}$$

$\tau = m/\alpha = \dfrac{9{,}1\times 10^{-31}}{1{,}9\times 10^{-17}}\simeq 4{,}8\times 10^{-14}$ s. Cette valeur découle du coefficient $\alpha$ imposé ici. Elle diffère de celle de Q21, où la conductivité conduisait à $\alpha=m/\tau \simeq 1{,}8\times10^{-16}\ \mathrm{kg\,s^{-1}}$. On obtient donc

$$Q = \omega_P\tau \approx 2{,}9\times 10^{16} \times 4{,}8\times 10^{-14} \approx \boxed{1{,}4\times 10^{3}}$$

$Q \gg 1$ : régime **pseudo-périodique** (pseudo-pulsation ≈ $\omega_P$). L'amplitude de $\rho$ décroît avec la constante de temps $2\tau = 2m/\alpha \approx 9{,}6\times 10^{-14}$ s ≈ **0,1 ps**. L'excès de charge dans le volume s'amortit donc sur une durée de l'ordre de $10^{-13}$ s, durée négligeable devant les échelles de temps usuelles d'utilisation d'un conducteur : **on peut prendre $\rho = 0$** dans le volume du conducteur en usage usuel (quasi-neutralité).

### Q25
#### Solution
Partie magnétique de la force de Lorentz :

$$\boxed{\vec{F_m} = q\,\vec{v} \wedge \vec{B}}$$

### Q26
#### Solution
Puissance de la force magnétique :

$$\begin{aligned}
\mathcal{P}(\vec{F_m}) &= \vec{F_m}\cdot\vec{v}\\
&= q\,(\vec{v}\wedge\vec{B})\cdot\vec{v}\\
&= 0
\end{aligned}$$

car $\vec{v}\wedge\vec{B}$ est orthogonal à $\vec{v}$. **La force magnétique ne travaille pas** : elle dévie la trajectoire des porteurs sans modifier la norme de $\vec{v}$, donc sans modifier l'énergie cinétique.

### Q27
#### Solution
Avec $\vec{v} = -v\vec{u_x}$ et $\vec{B} = B\vec{u_z}$ : $\vec{v}\wedge\vec{B} = (-v\vec{u_x})\wedge(B\vec{u_z}) = vB\,\vec{u_y}$, donc :

$$\vec{F_m} = -e\,\vec{v}\wedge\vec{B} = -evB\,\vec{u_y}$$

Sur la figure 10, les électrons s'accumulent sur la **face 1** ($-y$, $\ominus$). La **face 2** ($+y$, $\oplus$) présente un déficit d'électrons. En vue de dessus, $\vec B$ sort du plan ($\odot$). Les flèches verticales indiquent le champ de Hall étudié en Q28.

```text
               Face 2 (+y)
         ┌─ ⊕ ── ⊕ ── ⊕ ── ⊕ ─┐
         │  ↓    ↓    ↓    ↓  │
 I  →    │  ↓    ↓    ↓    ↓  │    →  I  (+x)
         │  ↓    ↓    ↓    ↓  │
         └─ ⊖ ── ⊖ ── ⊖ ── ⊖ ─┘
               Face 1 (−y)
         ⊙ B (+z)     ↓ E_H
```

### Q28
#### Solution
La séparation des charges crée un champ de Hall $\vec{E}_H$ perpendiculaire au courant. Hors des bords, ses lignes sont parallèles et vont **de la face 2 positive vers la face 1 négative**, dans le sens $-\vec{u_y}$ (flèches du schéma de Q27). En régime permanent sans courant transversal, la force électrique compense la force magnétique selon $y$. Ainsi $-eE_y-evB=0$, soit $E_y=-vB$.

### Q29
#### Solution
PFD avec la force de Lorentz complète et le frottement fluide :

$$m\frac{d\vec{v}}{dt} = -e(\vec{E} + \vec{v}\wedge\vec{B}) - \alpha\vec{v}$$

$$\boxed{\frac{d\vec{v}}{dt} + \frac{\vec{v}}{\tau} = -\frac{e}{m}(\vec{E} + \vec{v}\wedge\vec{B})}$$

avec $\tau = m/\alpha$.

### Q30
#### Solution
On multiplie l'équation de Q29 écrite pour $d\vec{v}/dt$ par $-n_v e$. Avec $\vec{j}=-n_v e\vec{v}$, le terme magnétique du membre de droite devient

$$-\frac{e}{m}\vec{j}\wedge\vec B=\frac{e}{m}\vec B\wedge\vec{j}.$$

En le passant à gauche et en utilisant Q20, on obtient

$$\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} - \vec{\omega}_c\wedge\vec{j} = \frac{\gamma}{\tau}\vec{E}$$

où $\vec{\omega}_c=\omega_c\vec{u_z}$, avec

$$\boxed{\omega_c = \frac{eB}{m}}$$

et $\gamma = n_v e^{2}\tau/m$.

### Q31
#### Solution
Pour $\vec v$ perpendiculaire à $\vec B$, la force magnétique seule conserve la vitesse en norme (Q26) et impose une accélération normale de norme constante. La trajectoire est un cercle de rayon $r$ tel que $mv^2/r=evB$. La vitesse angulaire $v/r=eB/m=\omega_c$ est la **pulsation cyclotron**.

### Q32
#### Solution
En régime permanent ($d\vec{j}/dt = 0$) : $\vec{j}/\tau - \omega_c(\vec{u_z}\wedge\vec{j}) = (\gamma/\tau)\vec{E}$. Avec $\vec{u_z}\wedge\vec{j} = j_x\vec{u_y} - j_y\vec{u_x}$, la projection sur $\vec{u_x}$ et $\vec{u_y}$ donne :

$$\frac{j_x}{\tau} + \omega_c j_y = \frac{\gamma}{\tau}E_x$$

$$-\omega_c j_x + \frac{j_y}{\tau} = \frac{\gamma}{\tau}E_y$$

On multiplie les deux équations par $\tau/\gamma$ et on obtient

$$E_x = \frac{1}{\gamma}j_x + \frac{\omega_c\tau}{\gamma}j_y$$

$$E_y = -\frac{\omega_c\tau}{\gamma}j_x + \frac{1}{\gamma}j_y$$

soit, sous forme matricielle :

$$\begin{pmatrix} E_x \\ E_y \end{pmatrix} = \begin{pmatrix} \rho_{xx} & \rho_{xy} \\ \rho_{yx} & \rho_{yy} \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix} = \begin{pmatrix} \rho & \rho\,\omega_c\tau \\ -\rho\,\omega_c\tau & \rho \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix}$$

avec $\rho = 1/\gamma$ : $\rho_{xx} = \rho_{yy} = 1/\gamma$, $\rho_{xy} = -\rho_{yx} = \omega_c\tau/\gamma$. **Unité des $\rho_{ij}$** : $(V/m)/(A/m^{2}) = V\cdot m/A =\ \boxed{\Omega\cdot m}$.

### Q33
#### Solution
Si $j_y = 0$ : $E_y = -(\omega_c\tau/\gamma)j_x$. Or $\omega_c\tau/\gamma = \dfrac{eB/m \times m/\alpha}{n_v e^2\tau/m} = \dfrac{B}{n_v e}$ (car $\alpha = m/\tau$). Avec $j_x = I/(ab)$ :

$$E_y = -\frac{B}{n_v e}\,\frac{I}{ab}$$

Le champ est uniforme et dirigé de la face 2 vers la face 1. La tension de Hall orientée $U_H=V_2-V_1=-aE_y$ est donc positive, d'où

$$\boxed{R_H = \frac{U_H}{I} = \frac{B}{n_v e b}}$$

### Q34
#### Solution
À courant et épaisseur fixés, $U_H=BI/(n_v e b)$. Si $n_v$ est connu, la tension est proportionnelle à $B$, ce qui permet de **mesurer le champ magnétique**. Inversement, sous champ connu, on détermine la **densité de porteurs** $n_v$, notamment dans un semi-conducteur. À orientations fixées, inverser le signe des porteurs inverse la polarité de la tension de Hall.

### Q35
#### Solution
$$\begin{aligned}
U_H &= \frac{BI}{n_v e b}\\
&= \frac{1{,}0 \times 1{,}0}{2{,}7\times 10^{29} \times 1{,}6\times 10^{-19} \times 1{,}0\times 10^{-4}}\\
&= \frac{1{,}0}{4{,}32\times 10^{6}}
\end{aligned}$$

$$\boxed{U_H \approx 2{,}3\times 10^{-7}\ \text{V} \approx 0{,}23\ \mu\text{V}}$$

**Commentaire** : pour $B \sim 1$ T et $I \sim 1$ A, la tension de Hall d'un métal est de l'ordre du dixième de microvolt — beaucoup trop faible pour une mesure courante (noyée dans les tensions parasites d’origine thermique et le bruit). D'où l'intérêt des semi-conducteurs (Q36).

### Q36
#### Solution
À $T=300\ \mathrm{K}$, $k_BT=4{,}14\times10^{-21}\ \mathrm{J}\simeq 25{,}9\ \mathrm{meV}$, donc $\xi/(k_BT)\simeq 6{,}65$. La densité de porteurs vaut

$$n_v=n_0 e^{-\xi/(k_BT)}\simeq \boxed{1{,}0\times10^{22}\ \mathrm{m}^{-3}}.$$

Comme $U_H$ est inversement proportionnelle à $n_v$, le gain en tension par rapport à l'aluminium est d'environ $2{,}7\times 10^7$. Dans les conditions de Q35, à température fixée, le modèle donne $U_H \simeq 6{,}2\ \mathrm{V}$. **La sonde à semi-conducteur est beaucoup plus sensible.**

### Q37
#### Solution
À champ et géométrie fixés, $R_H$ est proportionnelle à $1/n_v$, donc à $\exp[\xi/(k_BT)]$. Sa variation relative au premier ordre est

$$\frac{\Delta R_H}{R_H}\simeq -\frac{\Delta n_v}{n_v}\simeq -\frac{\xi}{k_BT^2}\,\Delta T.$$

Pour un réchauffement de $10\ \mathrm K$ à partir de $300\ \mathrm K$, on trouve ainsi $-6{,}65\times 10/300\simeq \boxed{-22\,\%}$. La loi exponentielle donne plus précisément

$$\frac{R_H(T+\Delta T)-R_H(T)}{R_H(T)}
=\exp\!\left[\frac{\xi}{k_B}\left(\frac{1}{T+\Delta T}-\frac{1}{T}\right)\right]-1,$$

soit $-19{,}3\,\%$ de 300 à 310 K et $+25{,}8\,\%$ de 300 à 290 K.

**Inconvénient** : forte dérive thermique de la sonde (≈ 2,2 %/K) — il faut la thermostater ou corriger la mesure en température.

## Partie II — Effet Hall quantique

### Q38
#### Solution
Inégalité de Heisenberg position–impulsion selon $x$ :

$$\boxed{\Delta x\,\Delta p_x \geq \frac{\hbar}{2}}$$

### Q39
#### Solution
Pour $0\le x\le \ell_x$, l'écart au milieu du puits est au plus $\ell_x/2$. En développant le carré dans $\langle(x-\ell_x/2)^2\rangle$, on obtient

$$\begin{aligned}
(\Delta x)^2
&=\left\langle(x-\ell_x/2)^2\right\rangle-\left(\langle x\rangle-\ell_x/2\right)^2\\
&\le \ell_x^2/4.
\end{aligned}$$

La Q38 donne alors $\Delta p_x\ge \hbar/\ell_x$. L'énergie potentielle est nulle dans le puits et $\langle p_x^2\rangle=(\Delta p_x)^2+\langle p_x\rangle^2$. On obtient

$$\begin{aligned}
E_x&=\frac{\langle p_x^2\rangle}{2m}\\
&\ge\frac{(\Delta p_x)^2}{2m}\\
&\ge \boxed{\frac{\hbar^2}{2m\ell_x^2}}.
\end{aligned}$$

La valeur annoncée en Q39 est donc **un minorant** de l'énergie de confinement. L'égalité ne découle pas de l'inégalité de Heisenberg. La Q44 donnera le minimum exact. Classiquement, la particule peut rester au repos en un point intérieur du puits avec une énergie nulle.

### Q40
#### Solution
$|\Psi_{1D}(x,t)|^2$ est la **densité de probabilité de présence**. La probabilité de trouver l'électron entre $x$ et $x+dx$ vaut $|\Psi_{1D}(x,t)|^2\,dx$. La fonction d'onde ne varie dans le temps que par le facteur de phase global $e^{-iE_x t/\hbar}$, de module 1. L'état est **stationnaire** et sa densité de probabilité $|\Psi_{1D}(x,t)|^2=|\varphi(x)|^2$ est indépendante du temps.

### Q41
#### Solution
Condition de normalisation (l'intégrale sur tout l'axe vaut 1, la fonction étant nulle hors du puits) :

$$\int_{0}^{\ell_x} |\varphi(x)|^{2}\,dx = 1$$

Conditions aux limites (continuité de $\Psi$ avec la solution nulle hors du puits de potentiel infini) :

$$\boxed{\varphi(0) = \varphi(\ell_x) = 0}$$

### Q42
#### Solution
La **corde vibrante fixée à ses deux extrémités** : mêmes conditions aux limites (nœuds aux extrémités, $\varphi(0) = \varphi(L) = 0$) et mêmes modes propres en sinus. (Autres exemples : colonne d'air fermée aux deux bouts, cavité électromagnétique.)

### Q43
#### Solution
À l'intérieur du puits ($V = 0$), l'équation de Schrödinger stationnaire $-\dfrac{\hbar^{2}}{2m}\Delta\Psi = E\Psi$ se réduit, en 1D, à :

$$-\frac{\hbar^{2}}{2m}\frac{d^{2}\varphi}{dx^{2}} = E_x\,\varphi$$

soit

$$\boxed{\frac{d^{2}\varphi}{dx^{2}} + k_x^{2}\,\varphi(x) = 0}$$

avec

$$\boxed{k_x = \frac{\sqrt{2mE_x}}{\hbar}}$$

### Q44
#### Solution
Solutions : $\varphi(x) = A\sin(k_x x) + B\cos(k_x x)$. La condition $\varphi(0) = 0$ donne $B = 0$.

La normalisation impose $A\ne 0$. Puis $\varphi(\ell_x) = 0$ donne $\sin(k_x\ell_x) = 0$, soit $k_x = m_x\pi/\ell_x$ avec $m_x \in \mathbb{N}^{*}$. L'énergie est donc quantifiée :

$$\boxed{E_x = \frac{\hbar^{2}k_x^{2}}{2m} = \frac{m_x^{2}\pi^{2}\hbar^{2}}{2m\ell_x^{2}}}$$

Le minimum exact, atteint pour $m_x=1$, vaut $E_1=\pi^2\hbar^2/(2m\ell_x^2)$. Il vaut **$\pi^2$ fois le minorant de Q39**. Le raisonnement par confinement donne bien la dépendance en $1/\ell_x^2$.

### Q45
#### Solution
Par analogie avec Q43–Q44, pour le confinement selon $y$ :

$$\boxed{k_y = \frac{m_y\pi}{\ell_y}, \qquad m_y \in \mathbb{N}^{*}}$$

## Partie II (effet Hall quantique, suite) — Modélisation en présence d'un champ magnétique

### Q46
#### Solution
Avec $\psi(x,y) = \Omega(x)\,e^{ik_y y}$ : $\partial\psi/\partial y = ik_y\psi$ et $\partial^{2}\psi/\partial y^{2} = -k_y^{2}\psi$. L'équation de Schrödinger donnée devient :

$$-\frac{\hbar^{2}}{2m}\left(\Omega'' - k_y^{2}\Omega\right) - \frac{\hbar e B k_y}{m}\,x\,\Omega + \frac{e^{2}B^{2}x^{2}}{2m}\Omega = E\Omega$$

Le trinôme en $x$ se factorise : $\dfrac{e^{2}B^{2}}{2m}x^{2} - \dfrac{\hbar eB k_y}{m}x + \dfrac{\hbar^{2}k_y^{2}}{2m} = \dfrac{e^{2}B^{2}}{2m}(x - x_0)^{2}$ avec $x_0 = \dfrac{\hbar k_y}{eB}$. D'où :

$$\boxed{-\frac{\hbar^{2}}{2m}\frac{d^{2}\Omega}{dx^{2}} + V_{\mathrm{eff}}(x)\,\Omega = E\,\Omega}$$

avec $\omega_0=eB/m$ et

$$\boxed{V_{\mathrm{eff}}(x)=\frac{1}{2}m\omega_0^2(x-x_0)^2}.$$

### Q47
#### Solution
Un **oscillateur harmonique unidimensionnel** (masse $m$ au bout d'un ressort de pulsation $\omega_0$), centré en $x_0$. Représentation de $V_{\mathrm{eff}}$ : parabole d'axe vertical passant par $(x_0, 0)$, d'allure $V_{\mathrm{eff}} \propto (x - x_0)^{2}$.

```text
V_eff
  ↑
  │  ╲                     ╱
  │   ╲                   ╱
  │    ╲                 ╱
  │     ╲               ╱
  │      ╲             ╱
  │       ╲           ╱
  │        ╲         ╱
  │         ╰─╮   ╭─╯
  └───────────╰─●─╯──────────→ x
                x₀
```

### Q48
#### Solution
Le centre $x_0$ de la parabole doit rester à l'intérieur du gaz d'électrons (origine au centre) : $|x_0| \leq \ell_x/2$. Avec $x_0 = \hbar k_y/(eB)$ :

$$\boxed{k_y \leq k_{y,\max} = \frac{eB\ell_x}{2\hbar}}$$

### Q49
#### Solution
La quantification de $k_y$ reste celle du puits (Q45) : $k_y = m_y\pi/\ell_y$. La condition $k_y \leq eB\ell_x/(2\hbar)$ donne $m_y\pi/\ell_y \leq eB\ell_x/(2\hbar)$, soit :

$$\boxed{m_y \leq \frac{eB\ell_x\ell_y}{2\pi\hbar} = \frac{eB\ell_x\ell_y}{h}}$$

### Q50
#### Solution
À niveau de Landau $p$ fixé, chaque entier $m_y$ autorisé par Q49 donne un centre $x_0$ distinct pour la **même énergie**. Chaque état spatial accepte deux états de spin, chacun occupé par un électron au plus. Comme $m_y$ commence à 1, le nombre d'états est

$$g=2\left\lfloor\frac{eB\ell_x\ell_y}{h}\right\rfloor.$$

En négligeant l'arrondi à l'entier inférieur pour un grand nombre d'états, on retient comme dans l'énoncé

$$\boxed{g\simeq\frac{2eB\ell_x\ell_y}{h}}.$$

### Q51
#### Solution
Le gaz contient $N_e$ électrons répartis uniformément dans le volume $\ell_x\ell_y b$ :

$$\boxed{N_e = n_v\,\ell_x\ell_y\,b}$$

### Q52
#### Solution
Seul le niveau fondamental est occupé si tous les électrons tiennent sur ce niveau (un électron par état) : $N_e \leq g$, soit $n_v\ell_x\ell_y b \leq 2eB\ell_x\ell_y/h$, d'où :

$$\boxed{B \geq B_{\min} = \frac{n_v h b}{2e}}$$

### Q53
#### Solution
Au plus $p$ niveaux occupés : $N_e \leq p\,g$, soit $n_v\ell_x\ell_y b \leq p \times \dfrac{2eB\ell_x\ell_y}{h}$, d'où :

$$\boxed{B \geq B_p = \frac{n_v h b}{2pe}}$$

### Q54
#### Solution
Avec la résistance Hall classique $R_H = B/(n_v e b)$ et $B = B_p$ :

$$\begin{aligned}
R_H(B_p) &= \frac{B_p}{n_v e b}\\
&= \frac{n_v h b/(2pe)}{n_v e b}\\
&= \boxed{\frac{1}{2p}\,\frac{h}{e^{2}}}.
\end{aligned}$$

Le document 5 donne $R_H=h/(\nu e^2)$, avec $\nu$ entier strictement positif et $h/e^2\simeq 25{,}8\ \mathrm{k}\Omega$. Le modèle retrouve les valeurs **d'indice pair** $\nu=2p$, car il compte deux états de spin de même énergie par état spatial.

Les valeurs d'indice impair, comme $1$ et $1/3$ en unités de $h/e^2$ sur la figure 11, lui échappent. De plus, le calcul donne des valeurs aux champs particuliers $B_p$ sans expliquer la constance de $R_H$ sur un intervalle de champ. **L'accord est partiel.**

### Q55
#### Solution
Les niveaux successifs sont séparés de $E_{p+1}-E_p=\hbar\omega_0$. Pour limiter les excitations thermiques entre eux, on cherche à rendre $k_BT$ petit devant cet écart. Avec les constantes de l'énoncé,

$$\frac{\hbar\omega_0}{k_B}=\frac{\hbar eB}{mk_B}\simeq 1{,}4\ \mathrm K \times \frac{B}{1\ \mathrm T}.$$

À $10\ \mathrm T$ par exemple, l'écart correspond à $14\ \mathrm K$. **Refroidir à $4\ \mathrm K$ sous champ intense** réduit donc le brouillage thermique des niveaux et facilite l'observation des plateaux. L'occupation du seul niveau fondamental exige aussi $N_e\le g$ (Q52).

## Bilan

- **Problème 1 (couche antireflet)** : coefficients de Fresnel en incidence normale ($r = (n_1-n_3)/(n_1+n_3)$, $R \approx 4\ \%$ par face air/verre) ; interférences à deux ondes en couche mince ($\delta = 2n_2e_2$, condition destructrice $e_2 = (2p+1)\lambda_0/(4n_2)$, indice optimal $n_2 = \sqrt{n_1n_3}$).
- Pour $\lambda_0 = 555$ nm (maximum de $V(\lambda)$), l'indice du BK7 vaut $n_3 \simeq 1{,}5183$. On obtient $n_2 = 1{,}23$ et $e_{2,\min} = 113$ nm. La réflexion est minimale dans le vert, d'où un reflet résiduel pourpre. Pour M1 à 100 nm, la pente locale donne $\Delta e_2 \simeq 3{,}2\ \mathrm{nm}$ au premier ordre, estimation fragile près du minimum.
- **Problème 2 (effet Hall)** : modèle de Drude ($\tau = m/\alpha$, $\gamma = n_v e^2\tau/m$, loi d'Ohm locale valable pour $f \ll 3\times 10^{13}$ Hz).
- Avec les données de Q24, $\omega_P = \sqrt{n_v e^2/(m\varepsilon_0)} \approx 2{,}9\times 10^{16}$ rad/s, $Q \approx 1{,}4\times 10^{3}$, relaxation de $\rho$ en environ 0,1 ps donc $\rho \approx 0$ dans le volume.
- Effet Hall classique ($R_H = B/(n_v e b)$ ; $U_H \approx 0{,}23\ \mu\mathrm{V}$ dans Al contre $6{,}2\ \mathrm{V}$ dans le semi-conducteur à 300 K où $n_v \sim 10^{22}\ \mathrm{m}^{-3}$, avec une variation de $-22\,\%$ au premier ordre pour $\Delta T = +10$ K).
- Effet Hall quantique (puits infini 1D/2D, $V_{\mathrm{eff}}$ harmonique centré en $x_0 = \hbar k_y/(eB)$, $g \simeq 2eB\ell_x\ell_y/h$, remplissage $B_p = n_v h b/(2pe)$) conduisant à $R_H(B_p) = h/(2pe^2)$. Le modèle retrouve les valeurs d'indice pair, sans expliquer l'ensemble des plateaux.
