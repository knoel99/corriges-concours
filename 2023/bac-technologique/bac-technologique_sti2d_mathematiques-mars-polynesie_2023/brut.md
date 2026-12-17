# Bac technologique STI2D — Mathématiques (mars) — Polynésie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00a1d076675ca15286198d0e5ca27e9bcefb7eca#diff-f5e7d9fbf27901cd5a049f2331e61541582fbf7aea8297d880a7eb6e577d301e) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure 3 h. Les quatre exercices portent sur la sécurité d’un four à pyrolyse, la mesure de température par la vitesse du son, l’étude d’une fonction et les nombres complexes, puis l’ajustement du pH d’un sol et d’une eau d’arrosage. Ils sont respectivement notés sur 4, 6, 4 et 6 points.

## Exercice 1 — Sécurité d’un four à pyrolyse

### Q1

#### Solution

La résistance s’échauffe au passage du courant par **effet Joule**.

### Q2

#### Solution

Un kilowattheure est l’énergie fournie par une puissance de 1 000 W pendant 3 600 s. La consommation se convertit donc en joules par

$$
E=2{,}6\times 1\,000\times 3\,600\,\mathrm J
$$

Le calcul donne $9{,}36\times10^6\,\mathrm J$, soit **$9{,}4\times10^6\,\mathrm J$ à deux chiffres significatifs**.

### Q3

#### Solution

Avec l’hypothèse de l’énoncé, l’énergie électrique reçue sert entièrement à élever la température du four de 480 K. La relation thermique donne

$$
c=\frac{E}{m\,\Delta T}
$$

En gardant la valeur de l’énergie avant arrondi, on obtient

$$
c=\frac{9{,}36\times10^6}{35\times480}\,\mathrm{J\cdot kg^{-1}\cdot K^{-1}}
$$

$$
\boxed{c\simeq 5{,}6\times10^2\,\mathrm{J\cdot kg^{-1}\cdot K^{-1}}}
$$

### Q4

#### Solution

Sur la figure 1, à droite, la courbe se rapproche de l’horizontale située à 20 °C. Cette lecture est confirmée par le modèle puisque $\mathrm e^{-t/95}$ tend vers zéro lorsque $t$ tend vers $+\infty$.

$$
\boxed{\lim_{t\to+\infty}\theta(t)=20}
$$

### Q5

#### Solution

Au cours du refroidissement, **la température du four se rapproche de la température de la pièce, 20 °C**.

### Q6

#### Solution

On isole l’exponentielle dans l’équation $\theta(t)=280$.

$$
\mathrm e^{-t/95}=\frac{280-20}{480}
$$

$$
\mathrm e^{-t/95}=\frac{13}{24}
$$

En prenant le logarithme népérien, on obtient

$$
-\frac{t}{95}=\ln\left(\frac{13}{24}\right)
$$

La solution est positive. Sa valeur exacte, en minutes, est

$$
\boxed{t=95\ln\left(\frac{24}{13}\right)}
$$

### Q7

#### Solution

L’exponentielle est croissante et son exposant $-t/95$ diminue quand $t$ augmente. Ainsi, $\theta$ est strictement décroissante. Le premier instant où la température est inférieure ou égale à 280 °C est donc la solution de Q6.

$$
95\ln\left(\frac{24}{13}\right)\,\mathrm{min}\simeq 58{,}24\,\mathrm{min}
$$

**La porte se déverrouille environ 58 min 15 s après la fin de la pyrolyse.**

## Exercice 2 — Une mesure originale de température

### Q1

#### Solution

```text
P                    d                    R
|<--------------------------------------->|
```

**P** représente le robot Persévérance, **R** la roche visée et **$d$** la distance parcourue par le son entre le point d’impact sur la roche et le microphone du robot.

### Q2

#### Solution

```text
P (réception) <--------- onde sonore --------- R (émission)
```

**La roche émet le son au point d’impact du laser. Le microphone placé sur le robot reçoit l’onde.**

### Q3

#### Solution

Il faut **un émetteur et un récepteur à ultrasons, un générateur produisant des salves, un oscilloscope à deux voies ou une interface d’acquisition, un mètre et un thermomètre**. On utilise une enceinte permettant de faire varier la température de l’air. À distance fixe, on compare les durées entre l’émission et la réception pour différentes températures.

### Q4

#### Solution

Pour la distance $d$ et le temps de propagation $\Delta t$, on a

$$
v_{\text{son}}=\frac{d}{\Delta t}
$$

Avec les données du laboratoire, on obtient

$$
v_{\text{son}}=\frac{1{,}80}{5{,}21\times10^{-3}}\,\mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v_{\text{son}}\simeq 345\,\mathrm{m\cdot s^{-1}}}
$$

### Q5

#### Solution

Les durées terrestres sont données au centième de milliseconde. Le dernier chiffre correspond donc à $0{,}01\,\mathrm{ms}$. La précision annoncée sur Mars vaut $\pm 0{,}01\,\mathrm{ms}$. **Les deux valeurs sont du même ordre de grandeur, $10^{-5}\,\mathrm s$.**

### Q6

#### Solution

La relation donnée s’écrit

$$
T=a\,v_{\text{son}}^2
$$

Pour le congélateur, à partir de la vitesse du tableau, on obtient

$$
T=2{,}49\times10^{-3}\times 324^2\,\mathrm K
$$

$$
\boxed{T\simeq 261\,\mathrm K}
$$

### Q7

#### Solution

La température en kelvins s’obtient en ajoutant 273,15 à la valeur en degrés Celsius.

$$
T_{\text{thermomètre}}=(273{,}15-10{,}8)\,\mathrm K
$$

Le calcul donne 262,35 K, soit **environ 262,4 K** au dixième.

### Q8

#### Solution

En conservant les valeurs calculées avant arrondi, l’écart entre les deux mesures vaut

$$
\lvert T_{\text{son}}-T_{\text{thermomètre}}\rvert\simeq 0{,}96\,\mathrm K
$$

**La méthode acoustique retrouve la température du congélateur à environ 1 K près.** Ce résultat appuie son utilisation sur Mars, avec un coefficient adapté à l’atmosphère martienne.

## Exercice 3 — Mathématiques

### Q1

#### Solution

**a)** On écrit $f(x)$ sous la forme $\dfrac{x}{\mathrm e^x}$. Par croissance comparée de l’exponentielle et de la fonction $x\mapsto x$, on obtient

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**b)** La règle de dérivation d’un produit et la dérivée de $x\mapsto\mathrm e^{-x}$ donnent, pour $x$ dans $[0\,;\,+\infty[$,

$$
f'(x)=\mathrm e^{-x}-x\,\mathrm e^{-x}
$$

$$
\boxed{f'(x)=\mathrm e^{-x}(1-x)}
$$

**c)** L’exponentielle est strictement positive, donc le signe de $f'(x)$ est celui de $1-x$. La dérivée est positive sur $[0\,;\,1[$, nulle en $1$, puis négative sur $]1\,;\,+\infty[$.

On a $f(0)=0$ et $f(1)=1/\mathrm e$. Avec la limite de la question a), on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\ \hline
\text{Signe de } f'(x) & & + & 0 & - & \\ \hline
\text{Variations de } f & 0 & \nearrow & \dfrac{1}{\mathrm e} & \searrow & 0
\end{array}
$$

**Le maximum de $f$ vaut $1/\mathrm e$ et est atteint en $x=1$.**

### Q2

#### Solution

**a)** Le module de $z_2$ est

$$
|z_2|=\sqrt{(-\sqrt3)^2+1^2}
$$

$$
|z_2|=2
$$

Un argument $\varphi$ de $z_2$ vérifie

$$
\cos\varphi=-\frac{\sqrt3}{2}
$$

$$
\sin\varphi=\frac12
$$

On peut donc prendre $\varphi=5\pi/6$.

$$
\boxed{z_2=2\,\mathrm e^{\mathrm i5\pi/6}}
$$

**b)** En élevant $z_2$ au cube, on obtient

$$
z_2^3=8\,\mathrm e^{\mathrm i5\pi/2}
$$

On divise alors les modules et on soustrait les arguments.

$$
Z=\frac{6}{8}\,\mathrm e^{\mathrm i(\pi/4-5\pi/2)}
$$

L’angle $-9\pi/4$ est congru à $-\pi/4$ modulo $2\pi$. D’où

$$
\boxed{Z=\frac34\,\mathrm e^{-\mathrm i\pi/4}}
$$

## Exercice 4 — Traitement de milieux biologiques naturels

### Q1

#### Solution

Le passage de 6,1 à 6,6 demande une hausse de 0,5 unité de pH. Pour la terre argileuse, la dose d’entretien $D$ est de $450\,\mathrm{g\cdot m^{-2}}$ d’après le document 1. On multiplie cette dose par la surface $S$.

$$
m_{\text{sol}}=D\,S
$$

$$
m_{\text{sol}}=450\times600\,\mathrm g
$$

$$
\boxed{m_{\text{sol}}=270\,\mathrm{kg}}
$$

### Q2

#### Solution

Au sens de Brønsted, **un acide est une espèce chimique capable de céder un proton $\mathrm{H^+}$ à une base**.

### Q3

#### Solution

Le couple **$\mathrm{H_3O^+}/\mathrm{H_2O}$** intervient dans la réaction. **L’ion oxonium $\mathrm{H_3O^+}$ est l’acide** puisqu’il cède un proton et devient une molécule d’eau.

### Q4

#### Solution

Les ions oxonium apparaissent parmi les réactifs de l’équation. Leur consommation diminue la concentration en $\mathrm{H_3O^+}$. Comme le pH est une fonction décroissante de cette concentration, **le pH du sol augmente**.

### Q5

#### Solution

On prélève un échantillon de l’eau du bassin, on y plonge l’électrode d’un **pH-mètre étalonné** et on relève le pH après stabilisation.

### Q6

#### Solution

Si $c$ est la valeur numérique de la concentration molaire en ions $\mathrm{H_3O^+}$ exprimée en $\mathrm{mol\cdot L^{-1}}$, alors

$$
\boxed{\mathrm{pH}=-\log_{10}(c)}
$$

### Q7

#### Solution

On inverse le logarithme décimal.

$$
c=10^{-\mathrm{pH}}
$$

Pour un pH de 5,6, on obtient

$$
[\mathrm{H_3O^+}]=10^{-5{,}6}\,\mathrm{mol\cdot L^{-1}}
$$

$$
\boxed{[\mathrm{H_3O^+}]\simeq 2{,}5\times10^{-6}\,\mathrm{mol\cdot L^{-1}}}
$$

### Q8

#### Solution

Le volume de $60\,\mathrm{m^3}$ correspond à $6{,}0\times10^4\,\mathrm L$. La quantité de matière d’ions oxonium est donnée par

$$
n(\mathrm{H_3O^+})=[\mathrm{H_3O^+}]\,V
$$

$$
n(\mathrm{H_3O^+})=10^{-5{,}6}\times6{,}0\times10^4\,\mathrm{mol}
$$

$$
\boxed{n(\mathrm{H_3O^+})\simeq0{,}15\,\mathrm{mol}}
$$

### Q9

#### Solution

La masse molaire du carbonate de calcium se calcule à partir de sa formule.

$$
M(\mathrm{CaCO_3})=M(\mathrm{Ca})+M(\mathrm C)+3M(\mathrm O)
$$

La somme $40+12+3\times16$ donne $100\,\mathrm{g\cdot mol^{-1}}$. La masse cherchée vaut

$$
m_{\text{eau}}=n(\mathrm{CaCO_3})\,M(\mathrm{CaCO_3})
$$

L’énoncé donne une dose de 1,3 mol.

$$
m_{\text{eau}}=1{,}3\times100\,\mathrm g
$$

$$
\boxed{m_{\text{eau}}=130\,\mathrm g}
$$

### Q10

#### Solution

La dose destinée à l’eau du bassin vaut $0{,}130\,\mathrm{kg}$ et celle pour le sol vaut $270\,\mathrm{kg}$.

$$
\frac{m_{\text{eau}}}{m_{\text{sol}}}\simeq 4{,}8\times10^{-4}
$$

La dose destinée à l’ensemble du bassin représente environ $0{,}05\,\%$ de celle du sol. **Au vu de cette comparaison, la correction préalable du pH de l’eau présente peu d’intérêt dans les conditions de l’exercice.**

## Bilan

Le modèle prévoit le déverrouillage du four au bout d’environ 58 min 15 s. La mesure acoustique du congélateur s’écarte de la mesure au thermomètre d’environ 1 K. La fonction de l’exercice 3 atteint son maximum en $1$ et le quotient complexe a pour module $3/4$ et pour argument $-\pi/4$. Les doses d’amendement sont de 270 kg pour le sol et de 130 g pour le bassin.
