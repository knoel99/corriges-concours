# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf896200f38a3f835d4751545758e575ec6045bf#diff-0a6b128d1c202a0709e462e0aa5cb874cb858d9f5ec95a4bb4b900fbee899af1) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure 3 h 30. Elle comprend trois exercices indépendants et une annexe de titrage à rendre avec la copie. Le kéfir de fruit mobilise la conductimétrie, la cinétique chimique et l’identification d’espèces. La yaourtière fait l’objet de bilans énergétiques et d’une étude de refroidissement. L’exercice sur TESS confronte la période prévue par la troisième loi de Kepler à celle estimée à partir d’un transit.

## Exercice 1 — Le kéfir de fruit (9 points)

## 1. Détermination de la concentration des ions chlorure présents dans l’eau du robinet

### Q1

#### Solution

```text
Support à pince ── Burette graduée
                   Solution titrante de nitrate d’argent
                         Robinet
                            ↓        ┌──── Conductimètre
               ┌                     │         ┐
               │ Eau du robinet      │         │  Bécher
               │ (solution titrée) Cellule     │
               │       Barreau aimanté         │
               └───────────────────────────────┘
                     Agitateur magnétique
```

Le bécher contient les **250,0 mL d’eau du robinet**. La cellule du conductimètre est immergée dans le mélange agité et la burette y délivre la solution titrante.

### Q2

#### Solution

```python
V1 = 250.0
C = 1.00e-2
```

Le volume est exprimé en millilitres et la concentration en moles par litre.

### Q3

#### Solution

À l’équivalence, la quantité d’ions argent ajoutés égale la quantité initiale d’ions chlorure, car les coefficients de la réaction sont tous deux égaux à 1. Le facteur de conversion des volumes se simplifie.

$$
C V_E = C_1 V_1
$$

```python
VE = C1 * V1 / C
```

### Q4

#### Solution

Il n’y a initialement aucun précipité. À l’équivalence, chaque mole d’ions argent ajoutée a produit une mole de chlorure d’argent. Au-delà, les ions chlorure ont tous été consommés et la quantité de précipité reste constante. Le facteur $0{,}001$ convertit le volume en litres.

```python
nproduit = [0, C * VE * 0.001, C * VE * 0.001]
```

### Q5

#### Solution

Dans la simulation, on suppose que le bécher ne contient initialement aucun ion nitrate. Chaque mole de nitrate d’argent versée apporte une mole d’ions nitrate. Ces ions sont spectateurs.

$$
\boxed{n(\mathrm{NO_3^-}) = C V}
$$

Pour $V$ exprimé en litres, cette relation donne la quantité de matière en moles. Sur l’annexe, **tracer le segment qui joint l’origine au point d’abscisse $25\ \mathrm{mL}$ et d’ordonnée $2{,}5\times10^{-4}\ \mathrm{mol}$**. Il se superpose à la courbe du précipité jusqu’à l’équivalence simulée, puis se prolonge avec la même pente.

### Q6

#### Solution

La conductivité du mélange dépend des concentrations des ions et de leurs conductivités molaires ioniques. **Avant l’équivalence, elle diminue**. Chaque ion chlorure consommé est remplacé par un ion nitrate, de conductivité molaire plus faible. La dilution accentue la baisse. Les ions argent sont consommés et le précipité est solide.

**Après l’équivalence, la conductivité augmente**. Les ions argent et nitrate apportés s’accumulent. L’effet de leurs apports l’emporte sur la dilution dans ce titrage. La conductivité présente ainsi **un minimum au voisinage de l’équivalence**.

### Q7

#### Solution

Sur la figure 2, l’intersection des prolongements des deux portions quasi rectilignes se situe au voisinage du minimum, pour $V_E\simeq 11\ \mathrm{mL}$.

La réaction étant de stœchiométrie un pour un, la concentration molaire initiale en ions chlorure s’écrit

$$
C_{\mathrm{Cl^-}} = \frac{C V_E}{V_1}
$$

La concentration en masse vaut donc

$$
C_m = M(\mathrm{Cl}) \frac{C V_E}{V_1}
$$

$$
\boxed{C_m \simeq 1{,}6\times10^{-2}\ \mathrm{g\cdot L^{-1}}}
$$

Cette valeur est très inférieure au seuil de $2\ \mathrm{g\cdot L^{-1}}$. **L’eau du robinet convient à la préparation de kéfir du point de vue de sa teneur en ions chlorure.**

## 2. Évolution de la cinétique de la réaction de fermentation

### Q8

#### Solution

On peut **mesurer au cours du temps le volume de dioxyde de carbone dégagé**, par exemple en le recueillant dans une seringue à gaz graduée. À température et pression constantes, le volume recueilli est proportionnel à la quantité de gaz recueillie.

### Q9

#### Solution

Une mole de glucose consommée forme deux moles d’éthanol. Si $x(t)$ est l’avancement et si l’éthanol est initialement absent, on a

$$
n_{\mathrm{glu}}(t) = n_{\mathrm{glu}}(t_0)-x(t)
$$

$$
n_{\text{éth}}(t) = 2x(t)
$$

Comme $n_{\text{éth}}(t)=C_{\text{éth}}(t)V_{\mathrm{Boisson}}$, l’élimination de l’avancement donne

$$
\boxed{n_{\mathrm{glu}}(t) = n_{\mathrm{glu}}(t_0)-\frac{C_{\text{éth}}(t)V_{\mathrm{Boisson}}}{2}}
$$

### Q10

#### Solution

La vitesse volumique de disparition du glucose est définie par

$$
v_{\mathrm{disp}}(t) = -\frac{\mathrm d C_{\mathrm{glu}}}{\mathrm dt}(t)
$$

Une loi de vitesse d’ordre 1 conduit à $v_{\mathrm{disp}}(t)=k C_{\mathrm{glu}}(t)$. On obtient

$$
\boxed{\frac{\mathrm d C_{\mathrm{glu}}}{\mathrm dt}(t)+k C_{\mathrm{glu}}(t)=0}
$$

### Q11

#### Solution

La fonction $C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}$ prend la valeur initiale attendue en $t=0$. Sa dérivée est

$$
\frac{\mathrm d}{\mathrm dt}\bigl(C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}\bigr) = -k C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}
$$

Elle satisfait donc l’équation différentielle et la condition initiale.

$$
\boxed{C_{\mathrm{glu}}(t)=C_{\mathrm{glu}}(0)\,\mathrm e^{-kt}}
$$

### Q12

#### Solution

En prenant le logarithme des valeurs des concentrations exprimées en moles par litre, le modèle d’ordre 1 donne la relation affine

$$
\ln C_{\mathrm{glu}}(t)=\ln C_{\mathrm{glu}}(0)-kt
$$

**Les points de la figure 3 sont proches d’une droite décroissante**, ce qui est compatible avec le modèle d’ordre 1 sur la durée du suivi. La pente de la droite modélisée est l’opposé de $k$.

### Q13

#### Solution

L’ordonnée à l’origine de la droite vaut $-2{,}22$. La concentration initiale vaut donc

$$
C_{\mathrm{glu}}(0) = \mathrm e^{-2{,}22}\ \mathrm{mol\cdot L^{-1}}
$$

La masse initiale de glucose dans $1\ \mathrm L$ de boisson se déduit de

$$
m_{\mathrm{glu},0}=M(\mathrm{C_6H_{12}O_6})\,C_{\mathrm{glu}}(0)\,V_{\mathrm{Boisson}}
$$

$$
\boxed{m_{\mathrm{glu},0}\simeq 19{,}5\ \mathrm g}
$$

La valeur obtenue est proche des **20 g de glucose** introduits d’après le protocole.

### Q14

#### Solution

Le coefficient directeur de la droite donne $k=5{,}34\times10^{-6}\ \mathrm{s^{-1}}$. Le temps de demi-réaction vaut

$$
t_{1/2}=\frac{\ln 2}{k}
$$

$$
t_{1/2}\simeq 1{,}30\times10^5\ \mathrm s
$$

$$
\boxed{t_{1/2}\simeq 36{,}1\ \mathrm h}
$$

À 24 h, durée inférieure à $t_{1/2}$, il reste plus de la moitié du glucose initial selon ce modèle. L’extrapolation de la loi donne une fraction restante $\mathrm e^{-k t}\simeq 0{,}63$ à cette date. **La durée minimale de 24 h de la recette laisse donc du sucre dans la boisson, dans les conditions du modèle.**

## 3. Arôme de la boisson végétale de kéfir

### Q15

#### Solution

Les deux spectres présentent une forte absorption au voisinage de $1\,700\ \mathrm{cm^{-1}}$, caractéristique du groupe carbonyle présent dans les deux molécules. Le spectre B présente aussi une large absorption dans le domaine des liaisons O–H, que possède l’acide citrique. Le citral est un aldéhyde dépourvu de liaison O–H, et le spectre A ne présente pas cette large bande.

**Le spectre A est celui du citral et le spectre B celui de l’acide citrique.**

### Q16

#### Solution

**L’acétate d’éthyle** est le solvant le plus approprié. Il est peu miscible avec l’eau du kéfir et dissout convenablement le citral et le limonène, ainsi que très bien l’acide citrique. L’eau dissout mal les deux premiers composés. Le cyclohexane ne dissout pas l’acide citrique.

### Q17

#### Solution

Sur la même plaque, la tache de l’extrait K est à la hauteur de la tache du témoin A, près de la ligne de dépôt. Elles ont donc le même rapport frontal. **L’espèce identifiée parmi les références proposées est l’acide citrique**, qui peut expliquer le goût acidulé de la boisson.

## Exercice 2 — La yaourtière (5,5 points)

## 1. Fabrication des yaourts dans la yaourtière

### Q1

#### Solution

L’énergie thermique nécessaire pour faire passer le système de la température ambiante à la température de fabrication vaut

$$
Q_{\mathrm{chauffage}} = C(\theta_{\mathrm{fab}}-\theta_{\mathrm{amb}})
$$

$$
\boxed{Q_{\mathrm{chauffage}}\simeq 9{,}2\times 10^4\ \mathrm J}
$$

On a utilisé une capacité thermique de $4{,}0\times10^3\ \mathrm{J\cdot K^{-1}}$ et une élévation de température de $23\ \mathrm K$.

### Q2

#### Solution

Le transfert thermique utile représente $85\,\%$ de l’énergie électrique $P_A\Delta t_A$. Ainsi

$$
\Delta t_A = \frac{Q_{\mathrm{chauffage}}}{0{,}85 P_A}
$$

$$
\boxed{\Delta t_A\simeq 7{,}2\times10^2\ \mathrm s}
$$

L’étape A dure environ 12 min. Le reste des 8 h correspond à l’étape B.

$$
\Delta t_B = 8\ \mathrm h-\Delta t_A
$$

$$
\boxed{\Delta t_B\simeq 7\ \mathrm h\,48\ \mathrm{min}}
$$

C’est bien de l’ordre de **7 h 50 min**.

### Q3

#### Solution

L’énergie électrique consommée par la yaourtière est la somme des énergies consommées aux deux étapes.

$$
E_{\text{élec}} = P_A\Delta t_A + P_B\Delta t_B
$$

En utilisant les puissances en kilowatts et les durées en heures, on trouve

$$
E_{\text{élec}}\simeq 0{,}186\ \mathrm{kWh}
$$

Le coût électrique est d’environ 0,037 €. Pour sept pots, le lait coûte environ 0,74 € (0,700 L à 1,05 € par litre) et les ferments coûtent 0,64 €. En additionnant les trois coûts et en divisant par sept, on obtient **environ 0,20 € par pot**, contre 0,35 € pour le yaourt du commerce. **L’argument économique est vérifié pour les dépenses chiffrées.**

## 2. Refroidissement des yaourts dans le réfrigérateur

### Q4

#### Solution

Les trois modes de transfert sont **la conduction** à travers les matériaux et les contacts, **la convection** avec l’air intérieur et **le rayonnement thermique** échangé avec les parois.

### Q5

#### Solution

La loi de Newton donne le flux initial cédé par le pot.

$$
\Phi_0 = hS(\theta_0-\theta_{\text{réfri}})
$$

$$
\boxed{\Phi_0 \simeq 4{,}9\ \mathrm W}
$$

Le pot se refroidit et la température de l’air reste constante. L’écart de température diminue, donc **le flux cédé décroît et tend vers zéro**.

### Q6

#### Solution

À l’équilibre thermique, le pot atteint la température de l’air du réfrigérateur, **$4{,}0\ ^\circ\mathrm C$**. L’énergie perdue, comptée positivement, vaut

$$
E_{\mathrm{perdue}} = m c_Y (\theta_0-\theta_{\text{réfri}})
$$

$$
\boxed{E_{\mathrm{perdue}}\simeq 12\ \mathrm{kJ}}
$$

La capacité thermique du système est de $475\ \mathrm{J\cdot K^{-1}}$ et la baisse de température de $26\ \mathrm K$.

### Q7

#### Solution

Si le flux restait constant et égal au flux initial, la durée nécessaire serait

$$
\Delta t_0 = \frac{E}{\Phi_0}
$$

Pour une énergie transférée $E=12\ \mathrm{kJ}$, on trouve

$$
\boxed{\Delta t_0\simeq 2{,}4\times10^3\ \mathrm s}
$$

Soit **environ 40 min**.

### Q8

#### Solution

La courbe part de **$30\ ^\circ\mathrm C$** et décroît vers l’asymptote horizontale **$4{,}0\ ^\circ\mathrm C$**. À $t=\tau$, la fraction restante de l’écart initial à l’asymptote est $\mathrm e^{-1}$.

$$
\theta(\tau)=\theta_{\text{réfri}}+\frac{\theta_0-\theta_{\text{réfri}}}{\mathrm e}
$$

On trace le niveau $\theta(\tau)\simeq 13{,}6\ ^\circ\mathrm C$ et on projette son intersection avec la courbe sur l’axe du temps pour **lire $\tau$**.

```text
θ (°C) ↑
  30   ●
       │╲
       │ ╲
       │   ╲
  13,6 ├·····●
       │     ┆ ╲__
       │     ┆    ╲______
   4,0 ├┄┄┄┄┄┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄ asymptote
       │     ┆
       └─────┴──────────────────→ t
       0     τ
```

### Q9

#### Solution

Le temps caractéristique est donné par

$$
\tau=\frac{m c_Y}{hS}
$$

$$
\boxed{\tau=2{,}5\times 10^3\ \mathrm s}
$$

Cela représente environ 42 min, valeur proche de $\Delta t_0$. En effet, avec l’énergie perdue avant arrondi, on a

$$
\frac{E_{\mathrm{perdue}}}{\Phi_0}=\frac{m c_Y}{hS}
$$

La coïncidence vient du calcul à flux initial constant. Dans le modèle à flux décroissant, à $t=\tau$ le pot est encore à environ $13{,}6\ ^\circ\mathrm C$ et n’a cédé qu’environ **63 %** de l’énergie qu’il perd jusqu’à l’équilibre. Il se rapproche de $4{,}0\ ^\circ\mathrm C$ asymptotiquement.

## Exercice 3 — Le satellite TESS (5,5 points)

## 1. Étude du système « TOI 270 »

### Q1

#### Solution

La force gravitationnelle exercée par l’étoile sur l’exoplanète 2 est dirigée vers le centre de l’étoile, dans le sens du vecteur normal de Frenet.

$$
\boxed{\vec F=\frac{G M_E M_2}{R_2^2}\,\vec u_N}
$$

### Q2

#### Solution

Dans le référentiel supposé galiléen, la deuxième loi de Newton donne $M_2\vec a=\vec F$, puisque seule la gravitation exercée par l’étoile est retenue. Le mouvement est circulaire uniforme et l’accélération est normale.

$$
\vec a=\frac{v_2^2}{R_2}\,\vec u_N
$$

En projetant sur $\vec u_N$ et en simplifiant par $M_2$, on obtient

$$
\frac{v_2^2}{R_2}=\frac{G M_E}{R_2^2}
$$

$$
\boxed{v_2=\sqrt{\frac{G M_E}{R_2}}}
$$

### Q3

#### Solution

L’exoplanète parcourt la circonférence de l’orbite pendant une période de révolution.

$$
v_2=\frac{2\pi R_2}{T_2}
$$

En portant le carré de cette expression dans la relation de la Q2, on trouve

$$
\frac{4\pi^2 R_2^2}{T_2^2}=\frac{G M_E}{R_2}
$$

$$
\boxed{M_E=\frac{4\pi^2 R_2^3}{G T_2^2}}
$$

### Q4

#### Solution

Le calcul en unités SI utilise $R_2=1{,}08\times10^{10}\ \mathrm m$ et $T_2=984\,960\ \mathrm s$.

$$
M_E=\frac{4\pi^2 R_2^3}{G T_2^2}
$$

$$
\boxed{M_E\simeq 7{,}69\times10^{29}\ \mathrm{kg}}
$$

Cette valeur est très proche de celle du tableau, $7{,}68\times10^{29}\ \mathrm{kg}$.

### Q5

#### Solution

Les deux planètes orbitent autour de la même étoile. La troisième loi de Kepler donne

$$
\frac{T_1^2}{R_1^3}=\frac{T_2^2}{R_2^3}
$$

$$
T_1=T_2\left(\frac{R_1}{R_2}\right)^{3/2}
$$

Le rapport des rayons est calculé avec les deux valeurs en kilomètres et $T_2$ est donné en jours.

$$
\boxed{T_1\simeq 5{,}66\ \mathrm{jours}}
$$

## 2. Mesure expérimentale de la période de révolution $T_1$ de l’exoplanète 1

### Q6

#### Solution

D’après la relation fournie, pour une étoile de rayon fixé, **plus l’exoplanète est grande, plus la diminution de puissance lumineuse relative est importante**. Cette diminution est proportionnelle au carré du rayon de la planète.

### Q7

#### Solution

La figure 3 donne un niveau hors transit proche de $1{,}000$ et un minimum proche de $0{,}996$. On lit donc une diminution relative $\Delta P_{\mathrm{lum}}\simeq 4{,}0\times10^{-3}$.

$$
r_1 = r_E\sqrt{\Delta P_{\mathrm{lum}}}
$$

$$
\boxed{r_1\simeq 1{,}7\times10^4\ \mathrm{km}}
$$

### Q8

#### Solution

Sur la figure 3, on lit $t_i\simeq -0{,}8\ \mathrm h$ et $t_f\simeq +0{,}8\ \mathrm h$. La durée du transit est donc d’environ $1{,}6\ \mathrm h$. Sur la figure 2, au début et à la fin du transit, la distance projetée du centre de la planète à l’axe étoile-caméra vaut $r_E+r_1$.

$$
\sin\alpha=\frac{r_E+r_1}{R_1}
$$

Puisque $\alpha$ est petit, $\sin\alpha\simeq\alpha$. On obtient $\alpha\simeq 4{,}1\times10^{-2}\ \mathrm{rad}$. La planète parcourt l’angle $2\alpha$ pendant le transit et l’angle $2\pi$ pendant une période, à vitesse angulaire constante.

$$
\frac{t_f-t_i}{T_1}=\frac{2\alpha}{2\pi}
$$

$$
T_1\simeq\frac{\pi R_1(t_f-t_i)}{r_E+r_1}
$$

$$
\boxed{T_1\simeq 5{,}1\ \mathrm{jours}}
$$

L’estimation est du même ordre que les $5{,}66\ \mathrm{jours}$ de la Q5, avec un écart d’environ 10 %. Elle dépend de la lecture des dates de contact et de la géométrie idéalisée du transit.

## Bilan

L’eau convient pour sa teneur en chlorures, le suivi est compatible avec une cinétique d’ordre 1 et la CCM désigne l’acide citrique. Le coût de fabrication estimé est de 0,20 € par yaourt et le refroidissement a un temps caractéristique d’environ 42 min. Pour l’exoplanète 1, les deux méthodes donnent une période de l’ordre de cinq à six jours.
