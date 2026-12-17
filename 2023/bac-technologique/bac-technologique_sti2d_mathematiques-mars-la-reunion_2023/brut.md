# Bac technologique STI2D — Mathématiques (mars) — La Réunion 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/59de1594fac3b160b8423d8d5707992dd4c7fdba#diff-e16f2bac58781f3cbd3fb00bfb5f6f4bd37c035feb53504918a22d2757f4401f) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure trois heures. Le sujet répartit les 20 points entre la physique-chimie (14 points) et les mathématiques (6 points). Il comprend quatre exercices sur les transferts thermiques, l’alimentation électrique d’un poêle, les logarithmes, les nombres complexes et l’étude de fonctions, puis l’exploitation d’une mine de sel.

## Exercice 1 (4 points) — Bouteille isotherme avec indicateur de température interne

### Q1
#### Solution

L’ordonnée à l’origine du graphique n°1 donne **une température initiale de 4 °C**. Comme l’extérieur est à 20 °C, **le transfert thermique se fait de l’extérieur vers la boisson** à travers la paroi.

### Q2
#### Solution

Le graphique n°1 donne environ 9 °C au bout de 8 h. La température a donc augmenté de 5 °C. Cette hausse respecte le **critère n°1**.

La portion la plus pentue est au début de l’essai. La température passe d’environ 4 °C à 8 °C en 6 h.

$$
\frac{\Delta\theta}{\Delta t}\approx\frac{8-4}{6}\,\frac{{}^\circ\mathrm{C}}{\mathrm{h}}
$$

Ce taux d’environ 0,67 °C par heure reste inférieur à 1 °C par heure. Les portions suivantes sont moins pentues. **Le critère n°2 est aussi vérifié sur la courbe de cet essai.** D’après cet essai avec une boisson froide, le prototype satisfait les deux critères de mise en production.

### Q3
#### Solution

Le flux est proportionnel à l’écart $\theta_{\mathrm{ext}}-\theta$. La température extérieure est constante et celle de la boisson augmente en restant inférieure à 20 °C. L’écart diminue donc. **Le flux reste positif et décroît.** Il serait nul si les deux températures devenaient égales.

### Q4
#### Solution

On isole $R$ dans l’expression du flux.

$$
R=\frac{S(\theta_{\mathrm{ext}}-\theta)}{\Phi}
$$

À l’instant initial, les graphiques donnent environ 4 °C et 0,41 W. Un écart de température de 16 °C vaut 16 K.

$$
R\approx\frac{4{,}32\times10^{-2}\times(20-4)}{0{,}41}\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
\boxed{R\approx1{,}7\ \mathrm{m^2\cdot K\cdot W^{-1}}}
$$

### Q5
#### Solution

La résistance mesurée est supérieure à $1{,}40\ \mathrm{m^2\cdot K\cdot W^{-1}}$. **Le tableau indique la présence de vide entre les parois de la bouteille.**

### Q6
#### Solution

Une solution constante s’obtient en annulant le second membre.

$$
-0{,}044y+0{,}88=0
$$

La solution constante vaut 20. L’équation homogène associée est $y'=-0{,}044y$, de solutions $t\mapsto C\mathrm e^{-0{,}044t}$. En ajoutant la solution constante, on obtient sur $\mathbb R$ les solutions suivantes, où $C$ est un réel quelconque.

$$
\boxed{y(t)=20+C\mathrm e^{-0{,}044t}}
$$

### Q7
#### Solution

La température initiale impose $f(0)=60$. Comme $\mathrm e^0$ vaut 1, on obtient $20+C=60$, d’où $C=40$. Sur $[0\,;\,+\infty[$, on a donc

$$
\boxed{f(t)=40\mathrm e^{-0{,}044t}+20}
$$

### Q8
#### Solution

$$
f(8)=40\mathrm e^{-0{,}044\times 8}+20
$$

$$
\boxed{f(8)\approx48{,}1\,{}^\circ\mathrm{C}}
$$

La diminution est d’environ $60-48{,}1$, soit 11,9 °C. Elle dépasse la variation maximale tolérée de 5,5 °C. **Le critère n°1 échoue avec cette boisson chaude.**

## Exercice 2 (6 points) — Poêle à granulés autonome

### Q1
#### Solution

Les valeurs 50 W et 340 W correspondent à la **puissance électrique consommée** par le poêle.

### Q2
#### Solution

On place l’ampèremètre en série avec l’alimentation du poêle et le voltmètre en dérivation aux bornes du poêle. Le générateur du schéma fournit une tension alternative. **Les deux sélecteurs sont en position AC.**

```text
       ┌──(A)──●────[Poêle]────●──┐
       │       │               │  │
       │       └──────(V)──────┘  │
       └──────[Générateur]────────┘
```

### Q3
#### Solution

**12 VDC** désigne la tension continue de 12 V fournie par la batterie. **230 VAC** désigne la tension alternative de valeur efficace 230 V fournie au poêle. Le dispositif qui effectue cette conversion est un onduleur.

### Q4
#### Solution

Le dernier chiffre indiqué pour la phase 1 correspond à 1 W. Avec cette résolution, 10 digits correspondent à 10 W. Pour la mesure $P=335\ \mathrm{W}$, la demi-largeur de l’intervalle de précision vaut

$$
\Delta=(0{,}005\times335+10)\ \mathrm{W}
$$

$$
\Delta=11{,}675\ \mathrm{W}
$$

$$
u(P)=\frac{\Delta}{\sqrt{3}}
$$

$$
u(P)\approx6{,}74\ \mathrm{W}
$$

Au watt près, **la mesure s’écrit $(335\pm7)\ \mathrm{W}$.**

### Q5
#### Solution

$$
UI=(234\times1{,}44)\ \mathrm{V\cdot A}
$$

$$
UI=336{,}96\ \mathrm{V\cdot A}
$$

À trois chiffres significatifs, on obtient

$$
\boxed{UI\approx337\ \mathrm{VA}}
$$

### Q6
#### Solution

L’écart numérique entre la puissance apparente $UI$ et la puissance active $P$ vaut 1,96. En prenant l’incertitude demandée sur la mesure de $P$, on obtient

$$
\frac{\lvert UI-P\rvert}{u(P)}\approx\frac{1{,}96}{6{,}74}
$$

L’écart vaut **environ 0,29 incertitude-type**. Les deux valeurs numériques sont compatibles compte tenu de cette incertitude. Le facteur de puissance est voisin de 1, ce qui est cohérent avec le rôle prépondérant de la résistance d’allumage pendant la phase 1.

### Q7
#### Solution

Les produits $UI$ valent environ 480 VA en phase 2 et 363 VA en phase 3. Ils représentent la **puissance apparente**. Les valeurs 48,1 W et 58,0 W sont les **puissances actives** mesurées. Les moteurs des ventilateurs et de la vis peuvent déphaser le courant par rapport à la tension. Le facteur de puissance est alors inférieur à 1. Une déformation des signaux peut aussi contribuer à l’écart.

### Q8
#### Solution

On additionne les énergies $P\Delta t$ des trois phases, en convertissant les durées en secondes.

$$
E=(335\times4+48{,}1\times480+58{,}0\times20)\times60\ \mathrm{J}
$$

$$
\boxed{E\approx1{,}54\times10^6\ \mathrm{J}}
$$

### Q9
#### Solution

La durée totale est de 504 min, soit 30 240 s. La puissance moyenne vaut

$$
P_{\mathrm{moy}}=\frac{E}{\Delta t_{\mathrm{cycle}}}
$$

$$
P_{\mathrm{moy}}\approx\frac{1\,535\,280}{30\,240}\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{moy}}\approx50{,}8\ \mathrm{W}}
$$

Cette valeur est dans l’intervalle de 50 W à 340 W indiqué par le constructeur. Elle est proche du minimum, car la phase 2 occupe l’essentiel du cycle.

### Q10
#### Solution

Sur la photographie de l’oscilloscope, deux débuts successifs de palier haut sont séparés d’environ 9 à 10 divisions. Avec une base de temps de 2 ms par division, on lit une période d’environ 19 ms.

$$
f=\frac{1}{T}
$$

$$
\boxed{f\approx53\ \mathrm{Hz}}
$$

Cette lecture est de l’ordre de 50 Hz.

### Q11
#### Solution

La fréquence de l’harmonique de rang 3 est le triple de celle du fondamental. Avec la valeur de 50 Hz donnée dans cette question, on obtient

$$
\boxed{f_3=150\ \mathrm{Hz}}
$$

### Q12
#### Solution

Le spectre donne 298 V pour le fondamental. Les raies d’amplitude non nulle au-delà du fondamental sont de 37 V, 28 V, 45 V et 31 V, aux rangs 3, 5, 7 et 9.

$$
\mathrm{THD}=\frac{\sqrt{37^2+28^2+45^2+31^2}}{298}
$$

$$
\boxed{\mathrm{THD}\approx24{,}1\,\%}
$$

Cette valeur, calculée à partir des amplitudes arrondies du spectre, confirme celle affichée par l’analyseur.

### Q13
#### Solution

Un signal purement sinusoïdal possède seulement une composante fondamentale. Les amplitudes des harmoniques de rang supérieur sont nulles. **Le THD vaut 0 %.**

## Exercice 3 (4 points) — Mathématiques

### Q1
#### Solution

L’expression est définie pour $x>0$. Dans ce domaine, $\ln(3x)=\ln 3+\ln x$. De plus, $\ln 9=2\ln 3$. Par substitution,

$$
A(x)=-2\ln 3+2(\ln 3+\ln x)
$$

$$
\boxed{A(x)=2\ln x}
$$

### Q2
#### Solution

**1. Sinus de l’argument.** Le module de $z_M$ vaut 6, puisque $OM$ vaut 6. La partie imaginaire de $z_M$ est $6\sin\theta$ et vaut 3. On obtient

$$
\boxed{\sin\theta=\frac12}
$$

**2. Argument.** La partie réelle est négative et la partie imaginaire est positive. Le point est dans le deuxième quadrant. Sur le demi-cercle, le point d’ordonnée $\frac12$ dans ce quadrant correspond à l’angle

$$
\boxed{\theta=\frac{5\pi}{6}}
$$

**3. Forme exponentielle.** En utilisant le module 6 et cet argument, il vient

$$
\boxed{z_M=6\mathrm e^{\mathrm i5\pi/6}}
$$

### Q3
#### Solution

**1. Boucle Python.** La ligne 4 s’écrit **`while y <= 98:`**.

```python
from math import exp
def seuil():
    n = 0; y = -1
    while y <= 98:
        n = n + 1
        y = exp(0.01 * n) - 2
    return n
```

À chaque test, `y` est la valeur de $f(n)$. La boucle examine les entiers par ordre croissant et renvoie le premier dont l’image est strictement supérieure à 98.

**2. Résolution dans $\mathbb R$.** On ajoute 2 aux deux membres de l’inégalité, ce qui donne

$$
\mathrm e^{0{,}01x}>100
$$

Le logarithme népérien est strictement croissant. Après l’avoir appliqué aux deux membres, on divise par $0{,}01$, qui est positif. L’ensemble des solutions est

$$
\boxed{\mathcal S=]100\ln(100)\,;\,+\infty[}
$$

Le seuil réel vaut environ 460,517. La boucle de la question précédente renvoie donc **$461$**.

### Q4
#### Solution

**1. Variations.** Pour $t>0$, les facteurs $t$ et $\mathrm e^{-0{,}75t}$ sont positifs. Le signe de $f'(t)$ est donc celui de $15{,}76-5{,}91t$. Ce facteur s’annule au temps $t_*$ donné par

$$
t_*=\frac{15{,}76}{5{,}91}
$$

$$
t_*=\frac83
$$

De plus, $f'(0)=0$ et $f(0)=0$.

$$
\begin{aligned}
f\left(\frac83\right)&=7{,}88\left(\frac83\right)^2\mathrm e^{-2}\\
&\approx7{,}58\ \mu\mathrm{g}\cdot\mathrm{mL}^{-1}
\end{aligned}
$$

| $t$ | $0$ | $]0\,;\,\frac83[$ | $\frac83$ | $]\frac83\,;\,+\infty[$ |
| :-- | :--: | :--: | :--: | :--: |
| Signe de $f'(t)$ | $0$ | $+$ | $0$ | $-$ |
| Variations de $f$ | $0$ | $\nearrow$ | $f(\frac83)$ | $\searrow$ |

**2. Moment de l’examen.** Le passage de la croissance à la décroissance donne un maximum atteint à $\frac83$ h. Cela correspond à **2 h 40 après l’injection**, entre 2 h et 3 h.

## Exercice 4 (6 points) — Mine de sel

**Réponses partielles.** Les Q6, Q7 et Q9 à Q11 présentent uniquement les méthodes générales, sans les résultats propres au tir de mine.

### Q1
#### Solution

L’eau dissout le sel. Une infiltration peut amincir les piliers de sel, réduire leur résistance et **provoquer l’effondrement du toit des galeries**.

### Q2
#### Solution

Le volume de $1{,}85\ \mathrm{m^3}$ correspond à $1\,850\ \mathrm{L}$. Pour un skip plein, la masse du chargement vaut

$$
m=\rho_{\mathrm{sel}}V
$$

$$
m=(2{,}16\times1\,850)\ \mathrm{kg}
$$

$$
\boxed{m\approx4{,}00\times10^3\ \mathrm{kg}}
$$

### Q3
#### Solution

Le système subit son **poids**, vertical vers le bas et appliqué à son centre de gravité, et **la traction du câble**, verticale vers le haut au point d’attache.

```text
          ↑  Traction du câble
          ●  Skip et chargement
          ↓  Poids
```

### Q4
#### Solution

Sur la montée de hauteur $h$, le poids est opposé au déplacement.

$$
W(\vec P)=-mgh
$$

$$
W(\vec P)=-(3\,996\times9{,}81\times160)\ \mathrm{J}
$$

$$
\boxed{W(\vec P)\approx-6{,}27\ \mathrm{MJ}}
$$

Le travail du poids est **résistant**.

### Q5
#### Solution

Pour estimer la durée, on assimile la remontée à un trajet parcouru à la vitesse maximale donnée pour le sel.

$$
\Delta t\approx\frac{160}{7{,}0}\ \mathrm{s}
$$

La durée estimée vaut environ 23 s. La puissance moyenne du poids s’écrit

$$
\overline{\mathcal P}_{\vec P}=\frac{W(\vec P)}{\Delta t}
$$

$$
\overline{\mathcal P}_{\vec P}\approx-274\ \mathrm{kW}
$$

**Il faut environ 270 kW de puissance mécanique pour compenser le poids à cette vitesse**, dans le modèle à vitesse constante sans frottements. Les phases d’accélération et de ralentissement peuvent allonger le trajet.

### Q6
#### Solution

Dans un bilan énergétique, l’énergie totale est le produit de la masse totale $m$ et de l’énergie massique $e_m$.

$$
E=m e_m
$$

Une énergie massique exprimée en mégajoules par kilogramme et une masse en kilogrammes donnent une énergie en mégajoules.

### Q7
#### Solution

Une équation chimique s’ajuste en choisissant les coefficients devant les formules. Pour chaque élément, le nombre d’atomes total dans les réactifs doit être égal à celui dans les produits. Les indices des formules restent fixes et l’état physique se note après chaque formule.

### Q8
#### Solution

La transformation forme des gaz et dégage de la chaleur. **La formation de gaz chauds dans un espace confiné fait augmenter la pression** sur les parois.

### Q9
#### Solution

Pour les calculs stœchiométriques, on convertit une masse en quantité de matière à l’aide de la masse molaire.

$$
n=\frac{m}{M}
$$

Les coefficients d’une équation ajustée déterminent le rapport entre les quantités de matière consommées. Pour repasser à une masse, on emploie $m=nM$.

### Q10
#### Solution

Le pourcentage massique d’une espèce se calcule en divisant sa masse par la masse totale et en multipliant par 100.

$$
p_i=100\,\frac{m_i}{m_{\mathrm{total}}}
$$

Pour un mélange de deux espèces, les deux pourcentages ont une somme de 100 %.

### Q11
#### Solution

Dans un mélange binaire de réactifs, une fraction massique supérieure à la fraction stœchiométrique correspond à un réactif en excès. En quantités de matière, le réactif dont le quotient par le coefficient stœchiométrique est le plus faible est limitant. L’autre est en excès.

## Bilan

Les deux critères thermiques sont respectés dans l’essai avec la boisson froide. Pour la boisson chaude, le modèle donne environ 48,1 °C après 8 h, contre 60 °C au départ. La baisse de 11,9 °C dépasse les 5,5 °C autorisés. Le poêle consomme environ 1,54 MJ d’électricité par cycle. Le spectre donne un THD de 24,1 %.

En mathématiques, le seuil entier est 461 et la concentration maximale est atteinte 2 h 40 après l’injection. Pour la remontée du sel, le poids fournit un travail d’environ −6,27 MJ et sa compensation à la vitesse maximale demande environ 270 kW.
