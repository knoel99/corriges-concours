# Bac technologique STI2D — Mathématiques (mars) — Métropole, Antilles-Guyane 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9e543a06bfe0e3928874008268cc7c5844dfe09#diff-e478b52fa444a9a2d83679c13bca5eb0c5ca29777a90009bfefbb423420d51b9) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 20 mars 2023 dure trois heures. Le barème répartit les 20 points entre physique-chimie (14 points) et mathématiques (6 points). Les quatre exercices portent sur un viscosimètre à chute de bille, l’aide au stationnement par ultrasons, des calculs d’analyse et de nombres complexes, puis les échanges thermiques d’une bouteille isotherme et la teneur en chlore libre de l’eau traitée.

## Exercice 1 — Le viscosimètre à chute de bille

### Q1

#### Solution

Pendant la descente, le poids est dirigé vers le bas, la poussée d’Archimède et le frottement fluide vers le haut. Les deux flèches ascendantes sont superposées sur le schéma, représenté sans échelle.

```text
    ↑ f
    │
    ↑ P_A
    │
    ● bille
    │
    ↓ P             ↓ z
```

Le poids et la poussée d’Archimède ont pour valeurs

$$
P=mg
$$

$$
P=0{,}0201\times9{,}8\ \mathrm{N}
$$

$$
\boxed{P\simeq 0{,}20\ \mathrm{N}}
$$

$$
P_A=\rho_{\mathrm{huile}}Vg
$$

$$
P_A=(8{,}40\times10^2)(5{,}6\times10^{-6})\times9{,}8\ \mathrm{N}
$$

$$
\boxed{P_A\simeq 0{,}046\ \mathrm{N}}
$$

Au lâcher, la vitesse est nulle, donc le frottement aussi. Le poids dépasse la poussée d’Archimède. La résultante est dirigée vers le bas et **la bille se met à descendre**.

### Q2

#### Solution

Dans le référentiel terrestre supposé galiléen, le principe fondamental de la dynamique appliqué à la bille donne

$$
\boxed{m\vec a=\vec P+\vec P_A+\vec f}
$$

### Q3

#### Solution

L’axe $(Oz)$ est orienté vers le bas. Le poids se projette positivement et les deux forces ascendantes se projettent négativement. Comme l’accélération selon cet axe vaut $v'(t)$,

$$
m v'(t)=mg-\rho_{\mathrm{huile}}Vg-6\pi\eta Rv(t)
$$

En divisant par $m$, on obtient

$$
\boxed{v'(t)=-\frac{6\pi\eta R}{m}v(t)+g-\frac{\rho_{\mathrm{huile}}Vg}{m}}
$$

### Q4

#### Solution

Pour l’équation $(E)$, la solution constante vaut $7{,}5/6{,}8$, soit $75/68$. Les solutions de l’équation homogène sont les multiples de $\mathrm{e}^{-6{,}8t}$. Les solutions de $(E)$ s’écrivent donc

$$
v(t)=C\mathrm{e}^{-6{,}8t}+\frac{75}{68}
$$

La condition $v(0)=0$ impose

$$
C=-\frac{75}{68}
$$

L’unique solution vérifiant la condition initiale est

$$
\boxed{v(t)=-\frac{75}{68}\mathrm{e}^{-6{,}8t}+\frac{75}{68}}
$$

### Q5

#### Solution

L’exponentielle $\mathrm{e}^{-6{,}8t}$ tend vers zéro quand $t$ tend vers $+\infty$. La vitesse limite vaut exactement

$$
\boxed{v_{\mathrm{lim}}=\frac{75}{68}\ \mathrm{m}\cdot\mathrm{s}^{-1}}
$$

### Q6

#### Solution

En utilisant le rayon $R=0{,}011\ \mathrm{m}$ et la vitesse limite mesurée, on trouve

$$
\eta=\frac{(m-\rho_{\mathrm{huile}}V)g}{6\pi Rv_{\mathrm{lim}}}
$$

$$
\eta=\frac{\bigl(0{,}0201-(8{,}40\times10^2)(5{,}6\times10^{-6})\bigr)\times9{,}8}{6\pi\times0{,}011\times1{,}1}\ \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-1}
$$

$$
\boxed{\eta\simeq0{,}66\ \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-1}}
$$

La valeur calculée coïncide avec celle du fabricant à la précision des données.

## Exercice 2 — Aide au stationnement

### Quelques caractéristiques des ultrasons

### Q1

#### Solution

**Les affirmations B et D sont exactes.** Les ultrasons sont des ondes mécaniques qui se propagent dans un milieu matériel.

### Q2

#### Solution

Sur le document 1 de la page 4, deux minima successifs se lisent aux environs de $25\ \mu\mathrm{s}$ et de $50\ \mu\mathrm{s}$. La période est donc d’environ $25\ \mu\mathrm{s}$.

$$
f=\frac{1}{T}
$$

$$
\boxed{f\simeq40\ \mathrm{kHz}}
$$

Cette fréquence dépasse la limite supérieure de l’audition indiquée, $20\ \mathrm{kHz}$.

### Utilisation des ultrasons pour déterminer une distance

### Q3

#### Solution

**Le signal 2 correspond à l’onde réfléchie.** Il débute après le signal 1, à cause du temps de propagation de l’onde jusqu’à l’obstacle puis jusqu’au récepteur. Son amplitude est plus faible, ce qui est cohérent avec l’atténuation de l’onde lors du trajet et de la réflexion.

### Q4

#### Solution

Sur le document 3, l’émission occupe environ quatre divisions, soit $800\ \mu\mathrm{s}$. Le début de l’écho est décalé d’environ trois divisions, soit $600\ \mu\mathrm{s}$ après le début de l’émission. L’écho arrive alors que le capteur combiné émet encore. **Cette durée d’impulsion empêche une détection correcte de l’obstacle à $10\ \mathrm{cm}$.**

### Principe de fonctionnement d’un système de stationnement automatique

### Q5

#### Solution

Le document 6 situe le début et la fin de la phase 2 aux abscisses $x_B\simeq5{,}0\ \mathrm{m}$ et $x_C\simeq10{,}5\ \mathrm{m}$. La voiture roule à la vitesse constante $v_0=1{,}3\ \mathrm{m}\cdot\mathrm{s}^{-1}$. On en déduit

$$
\Delta t_2=\frac{x_C-x_B}{v_0}
$$

$$
\boxed{\Delta t_2\simeq4{,}2\ \mathrm{s}}
$$

La longueur de la place est la distance parcourue pendant cette phase.

$$
L=v_0\Delta t_2
$$

$$
\boxed{L\simeq5{,}5\ \mathrm{m}}
$$

Le minimum demandé est de $5{,}1\ \mathrm{m}$. **La longueur est suffisante.**

### Q6

#### Solution

En phase 3, devant un véhicule stationné, le temps d’aller-retour se stabilise vers $t_{\mathrm{obs}}\simeq4{,}0\ \mathrm{ms}$. Le son parcourt deux fois la distance latérale $d$.

$$
d=\frac{c_{\mathrm{son}}t_{\mathrm{obs}}}{2}
$$

$$
d\simeq0{,}68\ \mathrm{m}
$$

Cette valeur est bien comprise entre $0{,}6\ \mathrm{m}$ et $0{,}7\ \mathrm{m}$. En phase 2, le son parcourt deux fois $d+h$ jusqu’au trottoir et retour. Le temps correspondant se lit autour de $t_{\mathrm{place}}\simeq19{,}5\ \mathrm{ms}$. Il vient

$$
h=\frac{c_{\mathrm{son}}}{2}(t_{\mathrm{place}}-t_{\mathrm{obs}})
$$

$$
h\simeq\frac{340}{2}(19{,}5-4{,}0)\times10^{-3}\ \mathrm{m}
$$

$$
\boxed{h\simeq2{,}6\ \mathrm{m}}
$$

La profondeur dépasse le minimum de $2{,}2\ \mathrm{m}$ du document 4. **La place permet le stationnement d’après les deux dimensions exigées.**

## Exercice 3 — Mathématiques

### Q1

#### Solution

**Réponse D.**

### Q2

#### Solution

En dérivant le produit, pour tout $x\in\mathbb R$,

$$
f'(x)=2\mathrm{e}^{2x}(-3x+1)-3\mathrm{e}^{2x}
$$

$$
\boxed{f'(x)=\mathrm{e}^{2x}(-6x-1)}
$$

### Q3

#### Solution

On pose $z=\sqrt{3}+\mathrm{i}$. Son module vaut

$$
|z|=\sqrt{(\sqrt{3})^2+1^2}
$$

$$
|z|=2
$$

Un argument $\theta$ vérifie

$$
\cos\theta=\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=\frac{1}{2}
$$

On peut donc prendre $\theta=\pi/6$. D’où la forme exponentielle

$$
\boxed{z=2\mathrm{e}^{\mathrm{i}\pi/6}}
$$

### Q4

#### Solution

Pour $x>0$, on ajoute $2{,}88$ aux deux membres puis on multiplie par $\frac{3\ln(10)}{2}$.

$$
\ln(x)=\frac{3\ln(10)}{2}\times6{,}88
$$

$$
\ln(x)=10{,}32\ln(10)
$$

L’exponentielle donne l’unique solution positive.

$$
\boxed{x=10^{10{,}32}}
$$

## Exercice 4 — Les boissons en randonnée

### Conservation d’une boisson chaude

### Q1

#### Solution

La masse d’eau est $m_{\mathrm{eau}}=\rho_{\mathrm{eau}}V$, soit $1{,}0\ \mathrm{kg}$. La variation d’énergie interne vaut

$$
\Delta U=m_{\mathrm{eau}}c_{\mathrm{eau}}(\theta_f-\theta_i)
$$

$$
\Delta U=1{,}0\times4{,}18\times(82-95)\ \mathrm{kJ}
$$

$$
\boxed{\Delta U\simeq-54\ \mathrm{kJ}}
$$

L’eau a donc perdu environ $54\ \mathrm{kJ}$.

### Q2

#### Solution

Le flux thermique est l’énergie transférée par unité de temps. On l’oriente ici de l’eau vers l’extérieur et on assimile l’énergie qui traverse la paroi à celle que perd l’eau. Sur une durée $\Delta t$ de six heures,

$$
\Phi_{\mathrm{moyen}}=\frac{-\Delta U}{\Delta t}
$$

$$
\Phi_{\mathrm{moyen}}\simeq\frac{54\,340}{6\times3\,600}\ \mathrm{W}
$$

$$
\boxed{\Phi_{\mathrm{moyen}}\simeq2{,}5\ \mathrm{W}}
$$

### Q3

#### Solution

L’écart de température avec l’extérieur est maximal à l’instant initial, puis diminue. Le flux initial est donc supérieur au flux moyen sur les six premières heures. **Seule la proposition a vérifie cette inégalité.**

Avec $\Phi_i=3{,}6\ \mathrm{W}$, on obtient

$$
R_{\mathrm{th}}=\frac{\theta_{\mathrm{int}}-\theta_{\mathrm{ext}}}{\Phi_i}
$$

$$
R_{\mathrm{th}}=\frac{95-25}{3{,}6}\ \mathrm{K}\cdot\mathrm{W}^{-1}
$$

$$
\boxed{R_{\mathrm{th}}\simeq19\ \mathrm{K}\cdot\mathrm{W}^{-1}}
$$

Avec cette résistance constante, le flux après six heures vaudrait encore $\frac{82-25}{95-25}\times3{,}6\ \mathrm{W}$, soit environ $2{,}9\ \mathrm{W}$. Cette valeur dépasse la moyenne de $2{,}5\ \mathrm{W}$ obtenue en Q2, ce qui est impossible pour un flux décroissant. Les données de l’énoncé ne sont donc pas toutes compatibles avec ce modèle.

### Q4

#### Solution

Dans le modèle de la paroi plane, la conductivité thermique de la paroi équivalente vaut

$$
\lambda=\frac{e}{R_{\mathrm{th}}S}
$$

En conservant la résistance thermique avant arrondi et en exprimant l’épaisseur en mètres,

$$
\lambda=\frac{0{,}010\times3{,}6}{0{,}098\times(95-25)}\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}
$$

$$
\boxed{\lambda\simeq0{,}0052\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}}
$$

### Q5

#### Solution

Le vide partiel raréfie le gaz entre les deux parois. Il réduit les transferts thermiques par conduction dans le gaz et par convection, ce qui ralentit le refroidissement de la boisson. Le rayonnement peut encore traverser cet espace.

### Approvisionnement en eau : les pastilles de purification

### Q6

#### Solution

Pour un comprimé dans un litre d’eau, la masse de NaDCC introduite est de $3{,}5\ \mathrm{mg}$. La quantité de matière correspondante vaut

$$
n_{\mathrm{NaDCC}}=\frac{m_{\mathrm{NaDCC}}}{M_{\mathrm{NaDCC}}}
$$

$$
n_{\mathrm{NaDCC}}=\frac{3{,}5\times10^{-3}}{219{,}95}\ \mathrm{mol}
$$

$$
\boxed{n_{\mathrm{NaDCC}}\simeq1{,}6\times10^{-5}\ \mathrm{mol}}
$$

### Q7

#### Solution

Le bilan de l’énoncé donne deux moles d’élément chlore par mole de NaDCC. Ainsi,

$$
m_{\mathrm{Cl}}=2n_{\mathrm{NaDCC}}M(\mathrm{Cl})
$$

$$
m_{\mathrm{Cl}}=2\times\frac{3{,}5\times10^{-3}}{219{,}95}\times35{,}5\ \mathrm{g}
$$

$$
\boxed{m_{\mathrm{Cl}}\simeq1{,}1\ \mathrm{mg}}
$$

### Q8

#### Solution

La teneur en chlore libre vaut

$$
C_m=\frac{m_{\mathrm{Cl}}}{V}
$$

$$
\boxed{C_m\simeq1{,}1\ \mathrm{mg}\cdot\mathrm{L}^{-1}}
$$

Cette teneur est inférieure au maximum de $5\ \mathrm{mg}\cdot\mathrm{L}^{-1}$ indiqué dans l’énoncé. La valeur de $0{,}1\ \mathrm{mg}\cdot\mathrm{L}^{-1}$ est un repère pour le réseau d’eau du robinet. **L’eau traitée satisfait le critère de potabilité relatif au chlore libre étudié dans l’exercice.**

## Bilan

Le modèle du viscosimètre et la mesure expérimentale concordent sur la vitesse limite. Les ultrasons établissent que la place est assez longue et assez profonde, à partir d’une mesure d’écho qui exige une impulsion suffisamment brève. Le bilan thermique quantifie la perte d’énergie de l’eau et le dosage de l’élément chlore permet de conclure sur le seuil indiqué.
