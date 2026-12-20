# Bac technologique STI2D — Mathématiques — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/246e33b310fc552d9e8b7296d8c7d08afac24299#diff-582a945a6e15df4f4c8576a3704be564d8aac8febf4f5eb2eb71250c252cab22) |

## Présentation du sujet

Ce sujet est l'épreuve d'enseignement de spécialité **Physique-Chimie et Mathématiques** du baccalauréat technologique STI2D, session 2025, Polynésie (sujet 25-2DPCMAPO1). Durée : 3 heures ; coefficient 16 ; calculatrice autorisée (mode examen actif, ou type collège). Le sujet compte 15 pages ; la page 15 est un document-réponse à rendre avec la copie. Le corrigé traite les quatre exercices, physique-chimie comprise.

Le barème annonce 14 points pour la physique-chimie et 6 points pour les mathématiques. Les quatre exercices sont indépendants et totalisent 36 questions ; la numérotation reprend à 1 dans chaque exercice.

- **Exercice 1** (4 points, physique-chimie et mathématiques) : accélération d'un véhicule électrique. Lecture d'un graphique de vitesse, dérivée, intégrale lue comme une aire, relation entre force et accélération. 7 questions.
- **Exercice 2** (6 points, physique-chimie) : préserver son audition pendant un concert. Intensité et niveau sonores, atténuation d'un bouchon, période et fréquence, spectre d'un son. 10 questions.
- **Exercice 3** (4 points, mathématiques) : forme exponentielle d'un nombre complexe, puis équation différentielle $y'=ay+b$. 5 questions.
- **Exercice 4** (6 points, physique-chimie) : rectifier le pH d'un étang. pH et concentration, dilution, réaction acide-base, masse de solide à apporter. 14 questions.

Les lectures graphiques (documents n°1, n°6, n°7 et document-réponse) sont données avec la précision que permettent les figures du sujet.

## Exercice 1 — Accélération d'un véhicule (4 points)

### Q1

#### Solution

La route est rectiligne : le mouvement est rectiligne sur les quatre intervalles. Sa nature se lit sur le sens de variation de la vitesse (document n°1).

| Intervalle de temps (s) | Vitesse lue sur le graphique | Nature du mouvement |
|---|---|---|
| [0 ; 5] | augmente de 0 à $10\ \mathrm{m\cdot s^{-1}}$ | rectiligne accéléré |
| [5 ; 10] | constante, égale à $10\ \mathrm{m\cdot s^{-1}}$ | rectiligne uniforme |
| [10 ; 30] | augmente de 10 à $20\ \mathrm{m\cdot s^{-1}}$ | rectiligne accéléré |
| [30 ; 50] | diminue de $20\ \mathrm{m\cdot s^{-1}}$ à 0 | rectiligne ralenti (décéléré), jusqu'à l'arrêt |

Sur les trois intervalles où la vitesse varie, la courbe n'est pas un segment de droite d'un bout à l'autre : l'accélération n'y est pas constante. Le mouvement n'est uniformément accéléré que par portions, par exemple entre 1 s et 4 s.

### Q2

#### Solution

L'accélération est la dérivée de la vitesse par rapport au temps. Sur [1 ; 4], $v(t)=2t$ : c'est une fonction linéaire de coefficient 2, dont la dérivée est la constante 2.

$$\boxed{a(t)=2\ \mathrm{m\cdot s^{-2}}}$$

L'accélération est constante sur [1 ; 4] : le mouvement y est uniformément accéléré.

### Q3

#### Solution

L'intégrale de la vitesse entre 0 s et 50 s est l'aire comprise entre la courbe et l'axe des temps. Le carré hachuré du document n°1, de côtés 5 s et $5\ \mathrm{m\cdot s^{-1}}$, vaut 25 u.a. : une unité d'aire correspond donc à 1 s multipliée par $1\ \mathrm{m\cdot s^{-1}}$, soit 1 m parcouru.

On estime cette aire par morceaux, en remplaçant chaque portion courbe par un segment de droite. Sur les portions en S, de 10 s à 50 s, la surface gagnée au-dessus compense à peu près celle perdue en dessous ; sur [0 ; 5], la courbe monte puis se stabilise, sans cette symétrie, et l'estimation y est moins sûre.

| Intervalle (s) | Forme approchée sous la courbe | Aire (u.a.) |
|---|---|---|
| [0 ; 5] | triangle de base 5 et de hauteur 10 | 25 |
| [5 ; 10] | rectangle de base 5 et de hauteur 10 | 50 |
| [10 ; 30] | trapèze de bases 10 et 20, de hauteur 20 | 300 |
| [30 ; 50] | triangle de base 20 et de hauteur 20 | 200 |

$$
\begin{aligned}
D &\approx 25+50+300+200 \\
&\approx 575\ \text{u.a.}
\end{aligned}
$$

$$\boxed{D\approx 575\ \mathrm{m}}$$

C'est une estimation graphique : un comptage direct des carreaux donne une valeur voisine, à quelques dizaines de mètres près.

### Q4

#### Solution

La vitesse moyenne est le quotient de la distance parcourue par la durée du parcours, ici 50 s.

$$
\begin{aligned}
v_{\text{moy}} &= \frac{D}{\Delta t} \\
&\approx \frac{575}{50} \\
&\approx 11{,}5\ \mathrm{m\cdot s^{-1}}
\end{aligned}
$$

Un mètre par seconde vaut 3,6 kilomètres par heure :

$$
\begin{aligned}
v_{\text{moy}} &\approx 11{,}5\times 3{,}6 \\
&\approx 41{,}4\ \mathrm{km\cdot h^{-1}}
\end{aligned}
$$

**La vitesse moyenne du véhicule est d'environ $41\ \mathrm{km\cdot h^{-1}}$.**

### Q5

#### Solution

Le véhicule en mouvement est soumis à :

- son **poids** $\vec P$, vertical, dirigé vers le bas, exercé par la Terre ;
- la **réaction normale de la route** $\vec R$, verticale, dirigée vers le haut, exercée par le sol sur les roues ;
- la **force de traction** $\vec F$, horizontale, dans le sens du mouvement ;
- les **forces de frottement** $\vec f$ (résistance de l'air, résistance au roulement), horizontales, de sens opposé au mouvement.

### Q6

#### Solution

Sur une route horizontale, le poids et la réaction normale se compensent. Avec toutes les forces horizontales, le principe fondamental de la dynamique s'écrirait :

$$\vec F+\vec f=M\,\vec a$$

La relation admise, $\vec F=M\,\vec a$, ne garde que la traction. **Les forces de frottement (résistance de l'air et résistance au roulement) sont négligées dans cette étude.**

### Q7

#### Solution

Les vecteurs $\vec F$ et $\vec a$ ont même direction et même sens. En norme :

$$
\begin{aligned}
F &= M\times a \\
&= 1\,600\times 0{,}5 \\
&= 800\ \mathrm{N}
\end{aligned}
$$

**Sur [15 ; 25], l'intensité de la force de traction vaut bien environ 800 N : la valeur annoncée par le constructeur est vérifiée.**

## Exercice 2 — Préserver son audition (6 points)

### Q1

#### Solution

1. Relier le GBF au haut-parleur et régler un signal sinusoïdal. Ne plus modifier ensuite ni sa fréquence ni son amplitude.
2. Placer le sonomètre face au haut-parleur, à une distance $D$ mesurée avec le mètre ruban, et relever le niveau sonore $L$, en décibels.
3. Recommencer pour une dizaine de distances, par exemple entre 0,30 m et 2,0 m, sans toucher aux réglages du GBF.
4. Dans le tableur-grapheur, calculer pour chaque mesure l'inverse du carré de la distance, $1/D^2$, et l'intensité sonore $I=I_0\times 10^{L/10}$ (document n°4). Tracer enfin $I$ en fonction de $1/D^2$.

L'oscilloscope et le microphone ne servent pas ici.

### Q2

#### Solution

La distance est de 40 cm, soit 0,40 m. L'abscisse du point est :

$$
\begin{aligned}
\frac{1}{D^2} &= \frac{1}{0{,}40^2} \\
&= 6{,}25\ \mathrm{m^{-2}}
\end{aligned}
$$

L'axe vertical est gradué en $10^{-6}\ \mathrm{W\cdot m^{-2}}$ : l'ordonnée du point est 18,6.

**On place une croix au point de coordonnées (6,25 ; 18,6)** : juste à droite de la graduation 6 de l'axe horizontal, un peu en dessous de la graduation 20 de l'axe vertical. Ce point se trouve dans l'alignement des autres mesures.

### Q3

#### Solution

Les points du document-réponse sont pratiquement alignés sur une droite qui passe par l'origine. **L'intensité sonore est donc proportionnelle à l'inverse du carré de la distance** :

$$I=k\times\frac{1}{D^2}$$

Quand $1/D^2$ augmente, c'est-à-dire quand on se rapproche de la source, l'intensité augmente ; quand on s'éloigne, elle diminue. Si la distance double, l'intensité est divisée par 4.

### Q4

#### Solution

D'après le document n°2, la place la plus éloignée est à 80 m des enceintes. Le modèle donne l'intensité sonore en $\mathrm{W\cdot m^{-2}}$ pour une distance en mètre :

$$
\begin{aligned}
I &= 14{,}3\times\frac{1}{80^2} \\
&= \frac{14{,}3}{6\,400} \\
&\approx 2{,}23\times 10^{-3}\ \mathrm{W\cdot m^{-2}}
\end{aligned}
$$

Le document n°4 donne alors le niveau sonore :

$$
\begin{aligned}
L &= 10\log\left(\frac{I}{I_0}\right) \\
&= 10\log\left(\frac{2{,}23\times 10^{-3}}{1{,}00\times 10^{-12}}\right) \\
&\approx 93{,}5\ \mathrm{dB}
\end{aligned}
$$

**Au plus loin des enceintes, le niveau sonore est d'environ 93 dB**, valeur annoncée par l'énoncé : le calcul donne 93,48 dB, que l'on arrondit à l'unité.

### Q5

#### Solution

Même à la place la plus éloignée, le niveau sonore (93 dB) dépasse la limite de 90 dB. Plus près de la scène, l'intensité est plus grande (Q3), donc le niveau sonore aussi. **S'éloigner ne suffit pas : le spectateur doit porter des protections auditives, où qu'il se place.**

### Q6

#### Solution

Sur chaque oscillogramme du document n°6, l'amplitude est la moitié de l'écart vertical entre un minimum et un maximum. Cet écart est d'environ 6 divisions sur les deux écrans, soit une amplitude d'environ 3,0 divisions.

Sans bouchon, à 500 mV par division :

$$
\begin{aligned}
U_{\text{sans}} &\approx 3{,}0\times 500\ \mathrm{mV} \\
&\approx 1{,}5\ \mathrm{V}
\end{aligned}
$$

Avec bouchon, à 50 mV par division :

$$
\begin{aligned}
U_{\text{avec}} &\approx 3{,}0\times 50\ \mathrm{mV} \\
&\approx 0{,}15\ \mathrm{V}
\end{aligned}
$$

D'où l'atténuation :

$$
\begin{aligned}
A &= 20\log\left(\frac{U_{\text{sans}}}{U_{\text{avec}}}\right) \\
&\approx 20\log\left(\frac{1{,}5}{0{,}15}\right) \\
&\approx 20\ \mathrm{dB}
\end{aligned}
$$

**La protection auditive atténue le son d'environ 20 dB.** La lecture des écrans se fait à environ 0,2 division près, ce qui fixe l'atténuation à 1 dB près ; le document n°8 indique 19,4 dB à 500 Hz pour la même protection, ce qui est cohérent.

### Q7

#### Solution

L'atténuation est la baisse du niveau sonore à la traversée de la protection :

$$
\begin{aligned}
L_{\text{perçu}} &= L-A \\
&\approx 102-20 \\
&\approx 82\ \mathrm{dB}
\end{aligned}
$$

**Juste devant la scène, le spectateur protégé perçoit environ 82 dB**, niveau inférieur à la limite de 90 dB.

### Q8

#### Solution

Les deux oscillogrammes ont la même sensibilité horizontale, 1,0 ms par division. Sur chacun, les 10 divisions de l'écran contiennent environ 5 périodes : une période occupe environ 2,0 divisions.

$$
\begin{aligned}
T &\approx 2{,}0\times 1{,}0\ \mathrm{ms} \\
&\approx 2{,}0\times 10^{-3}\ \mathrm{s}
\end{aligned}
$$

$$
\begin{aligned}
f &= \frac{1}{T} \\
&\approx \frac{1}{2{,}0\times 10^{-3}} \\
&\approx 5{,}0\times 10^{2}\ \mathrm{Hz}
\end{aligned}
$$

**La fréquence du son est d'environ 500 Hz, sans comme avec protection auditive.** Le bouchon réduit l'amplitude du signal et le déforme légèrement, mais il ne change pas sa période.

### Q9

#### Solution

Le spectre d'un son pur ne comporte qu'un seul pic. Celui du document n°7 en comporte de nombreux : le premier à 220 Hz, le fondamental, qui correspond à la note chantée ; les suivants à des fréquences multiples de 220 Hz (440 Hz, 660 Hz, 880 Hz, 1 100 Hz, 1 320 Hz…), les harmoniques. **La voix du chanteur est donc un son complexe.**

### Q10

#### Solution

D'après le document n°8, l'atténuation est pratiquement la même, de 19,2 à 19,4 dB, pour toutes les fréquences de 220 Hz à 2 500 Hz. Elle est plus faible à 3 000 Hz (18,2 dB) et à 3 500 Hz (16,9 dB).

- La protection ne change pas les fréquences (Q8) : le fondamental reste à 220 Hz, la hauteur de la note est conservée.
- Le fondamental et les harmoniques les plus intenses du spectre, situés en dessous de 2 500 Hz, sont atténués de la même façon : leurs proportions sont conservées.
- Les harmoniques aigus, visibles entre 3 000 Hz et 3 700 Hz environ sur le document n°7, sont un peu moins atténués que les autres : ils ressortent légèrement plus.

**Oui, mais légèrement : la voix est perçue moins fort (environ 19 dB de moins) et son timbre est un peu modifié du côté des aigus ; sa hauteur, elle, ne change pas.**

## Exercice 3 — Mathématiques (4 points)

### Partie I

### Q1

#### Solution

On calcule d'abord le module de $z_1=\sqrt3-\mathrm i$.

$$
\begin{aligned}
\lvert z_1\rvert &= \sqrt{\left(\sqrt3\right)^2+(-1)^2} \\
&= \sqrt{3+1} \\
&= 2
\end{aligned}
$$

On met ce module en facteur :

$$z_1=2\left(\frac{\sqrt3}{2}-\frac12\,\mathrm i\right)$$

Un argument $\theta$ de $z_1$ vérifie donc :

$$
\begin{aligned}
\cos\theta &= \frac{\sqrt3}{2} \\
\sin\theta &= -\frac12
\end{aligned}
$$

On reconnaît l'angle $-\dfrac{\pi}{6}$, à $2\pi$ près.

$$\boxed{z_1=2\,\mathrm e^{-\mathrm i\frac{\pi}{6}}}$$

### Q2

#### Solution

On utilise les formes exponentielles de $z_1$ et de $z_2$. Pour élever à une puissance, on élève le module à cette puissance et on multiplie l'argument par l'exposant.

$$
\begin{aligned}
z_1^3 &= 2^3\,\mathrm e^{-\mathrm i\frac{3\pi}{6}} \\
&= 8\,\mathrm e^{-\mathrm i\frac{\pi}{2}}
\end{aligned}
$$

$$
\begin{aligned}
z_2^2 &= 2^2\,\mathrm e^{\mathrm i\frac{2\pi}{4}} \\
&= 4\,\mathrm e^{\mathrm i\frac{\pi}{2}}
\end{aligned}
$$

Pour multiplier, on multiplie les modules et on ajoute les arguments.

$$
\begin{aligned}
Z &= 8\,\mathrm e^{-\mathrm i\frac{\pi}{2}}\times 4\,\mathrm e^{\mathrm i\frac{\pi}{2}} \\
&= 32\,\mathrm e^{\mathrm i\left(-\frac{\pi}{2}+\frac{\pi}{2}\right)} \\
&= 32\,\mathrm e^{0} \\
&= 32
\end{aligned}
$$

**Le nombre $Z$ est égal à 32 : c'est un nombre réel.**

### Partie II

### Q3

#### Solution

L'équation $(E)$ est de la forme $y'=ay+b$. Ici, $a=-4$ et $b=80$.

Les solutions d'une telle équation sont les fonctions $x\mapsto K\,\mathrm e^{ax}-\dfrac{b}{a}$, où $K$ est une constante réelle.

$$
\begin{aligned}
-\frac{b}{a} &= -\frac{80}{-4} \\
&= 20
\end{aligned}
$$

Les solutions de $(E)$ sont donc les fonctions définies sur $\mathbb R$ par la relation suivante, où $K$ est un réel quelconque :

$$\boxed{y(x)=K\,\mathrm e^{-4x}+20}$$

### Q4

#### Solution

La fonction $f$ est l'une de ces solutions : $f(x)=K\,\mathrm e^{-4x}+20$. Comme $\mathrm e^{0}=1$, la condition $f(0)=100$ s'écrit :

$$K+20=100$$

On en tire la valeur 80 pour la constante $K$.

$$\boxed{f(x)=80\,\mathrm e^{-4x}+20}$$

### Q5

#### Solution

$$\boxed{\lim_{x\to+\infty}f(x)=20}$$

## Exercice 4 — Un traitement respectueux de la biodiversité (6 points)

### Q1

#### Solution

Le pH d'une solution se mesure avec un **pH-mètre**, préalablement étalonné.

### Q2

#### Solution

À 25 °C, une solution est **acide** si son pH est inférieur à 7, **neutre** si son pH est égal à 7 et **basique** si son pH est supérieur à 7.

### Q3

#### Solution

Le pH est lié à la concentration en ions oxonium, exprimée en $\mathrm{mol\cdot L^{-1}}$, par la relation :

$$\mathrm{pH}=-\log\left[\mathrm{H_3O^+}\right]$$

Pour la concentration la plus faible :

$$
\begin{aligned}
\mathrm{pH} &= -\log\left(1{,}1\times 10^{-7}\right) \\
&\approx 6{,}96
\end{aligned}
$$

Pour la concentration la plus forte :

$$
\begin{aligned}
\mathrm{pH} &= -\log\left(3{,}2\times 10^{-7}\right) \\
&\approx 6{,}49
\end{aligned}
$$

**En milieu naturel, le pH doit donc rester compris entre 6,5 et 7,0 environ.**

### Q4

#### Solution

Préserver la biodiversité, c'est n'exposer à un risque fort ni les poissons, ni les plantes, ni les bactéries. Dans le document n°10, seules deux lignes ne contiennent aucun « Risque fort » :

- pH de 6 à 6,5 : risque faible pour les poissons et les bactéries, pas de risque pour les plantes ;
- pH de 6,5 à 7 : risque faible pour les trois.

**Les plages préconisées sont donc 6 – 6,5 et 6,5 – 7, soit un pH compris entre 6 et 7.** La plage 6,5 – 7 est celle du milieu naturel trouvée à la Q3.

### Q5

#### Solution

Un pH de 5,8 se situe dans la plage 5,5 – 6 du document n°10 : le risque est fort pour les poissons et pour les bactéries, nul pour les plantes. **Les poissons et les bactéries sont en danger.**

### Q6

#### Solution

La concentration en ions oxonium se déduit du pH mesuré, 5,8 :

$$
\begin{aligned}
C_i &= 10^{-\mathrm{pH}} \\
&= 10^{-5{,}8} \\
&\approx 1{,}58\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}
\end{aligned}
$$

Arrondie à deux chiffres significatifs, **la concentration initiale vaut bien $1{,}6\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$.**

### Q7

#### Solution

$$
\begin{aligned}
V &= L\times \ell\times p \\
&= 50{,}0\times 10{,}0\times 4{,}0 \\
&= 2{,}0\times 10^{3}\ \mathrm{m^3}
\end{aligned}
$$

Un mètre cube contient 1 000 litres :

$$
\begin{aligned}
V &= 2{,}0\times 10^{3}\times 10^{3}\ \mathrm{L} \\
&= 2{,}0\times 10^{6}\ \mathrm{L}
\end{aligned}
$$

**Le volume initial de l'étang est de $2{,}0\times 10^{3}\ \mathrm{m^3}$, soit $2{,}0\times 10^{6}\ \mathrm{L}$.**

### Q8

#### Solution

La relation donnée s'écrit aussi $n=C\times V$, avec le volume en litre.

$$
\begin{aligned}
n_i &= C_i\times V \\
&= 1{,}6\times 10^{-6}\times 2{,}0\times 10^{6} \\
&= 3{,}2\ \mathrm{mol}
\end{aligned}
$$

**L'eau de l'étang contient bien 3,2 mol d'ions oxonium.**

### Variation du pH par ajout d'eau dans l'étang

### Q9

#### Solution

Ajouter de l'eau pure, c'est diluer : la même quantité d'ions oxonium occupe un volume plus grand, leur concentration diminue. **Le pH de l'eau de l'étang augmente** : l'eau devient moins acide.

### Q10

#### Solution

Le pH souhaité est 6,8. La concentration finale en ions oxonium doit donc valoir :

$$
\begin{aligned}
C_f &= 10^{-6{,}8} \\
&\approx 1{,}6\times 10^{-7}\ \mathrm{mol\cdot L^{-1}}
\end{aligned}
$$

La quantité de matière d'ions oxonium ne varie pas pendant la dilution : $n_i=C_f\times V_f$.

$$
\begin{aligned}
V_f &= \frac{n_i}{C_f} \\
&= \frac{3{,}2}{1{,}6\times 10^{-7}} \\
&= 2{,}0\times 10^{7}\ \mathrm{L}
\end{aligned}
$$

**Le volume final serait de $2{,}0\times 10^{7}\ \mathrm{L}$, soit $2{,}0\times 10^{4}\ \mathrm{m^3}$.**

### Q11

#### Solution

Le volume final est dix fois le volume initial. Il faudrait ajouter :

$$
\begin{aligned}
V_f-V &= 2{,}0\times 10^{7}-2{,}0\times 10^{6} \\
&= 1{,}8\times 10^{7}\ \mathrm{L}
\end{aligned}
$$

soit 18 000 $\mathrm{m^3}$ d'eau pure dans un étang de 2 000 $\mathrm{m^3}$. **C'est irréalisable** : l'étang ne peut pas contenir dix fois son volume (à surface égale, sa profondeur passerait de 4 m à 40 m) et l'on ne dispose pas d'une telle quantité d'eau pure.

### Variation du pH par ajout de carbonate de calcium solide CaCO₃ (s) dans l'eau

### Q12

#### Solution

L'ion oxonium, acide du couple $\mathrm{H_3O^+/H_2O}$, cède un ion $\mathrm{H^+}$ à l'ion carbonate, base du couple $\mathrm{HCO_3^-/CO_3^{2-}}$.

$$\boxed{\mathrm{H_3O^+(aq)}+\mathrm{CO_3^{2-}(aq)}\longrightarrow\mathrm{H_2O(\ell)}+\mathrm{HCO_3^-(aq)}}$$

### Q13

#### Solution

Une mole de carbonate de calcium $\mathrm{CaCO_3}$ apporte une mole d'ions carbonate : il faut donc 3,4 mol de carbonate de calcium. Sa masse molaire vaut :

$$
\begin{aligned}
M &= M_{\mathrm{Ca}}+M_{\mathrm{C}}+3\,M_{\mathrm{O}} \\
&= 40{,}1+12{,}0+3\times 16{,}0 \\
&= 100{,}1\ \mathrm{g\cdot mol^{-1}}
\end{aligned}
$$

La relation donnée s'écrit aussi $m=n\times M$.

$$
\begin{aligned}
m &= 3{,}4\times 100{,}1 \\
&\approx 3{,}4\times 10^{2}\ \mathrm{g}
\end{aligned}
$$

**Il faut ajouter environ 340 g de carbonate de calcium à l'eau de l'étang.**

### Choix de la méthode pour faire varier le pH

### Q14

#### Solution

L'ajout d'eau exigerait 18 000 $\mathrm{m^3}$ d'eau pure, soit neuf fois le volume de l'étang en plus : c'est impossible en pratique (Q11). L'ajout de carbonate de calcium ne demande qu'environ 340 g de solide (Q13), faciles à peser et à répandre. **La méthode la plus réaliste est l'ajout de carbonate de calcium.**

## Bilan

- **Exercice 1.** Mouvement rectiligne accéléré sur [0 ; 5] et [10 ; 30], uniforme sur [5 ; 10], ralenti sur [30 ; 50]. Accélération de $2\ \mathrm{m\cdot s^{-2}}$ sur [1 ; 4]. Distance estimée par l'aire sous la courbe : environ 575 m, soit une vitesse moyenne d'environ $41\ \mathrm{km\cdot h^{-1}}$. Frottements négligés ; force de traction de 800 N pour une accélération de $0{,}5\ \mathrm{m\cdot s^{-2}}$.
- **Exercice 2.** Intensité sonore proportionnelle à $1/D^2$. À 80 m : $2{,}23\times 10^{-3}\ \mathrm{W\cdot m^{-2}}$, soit 93 dB, au-dessus de la limite de 90 dB ; les protections sont nécessaires partout. Atténuation du bouchon : environ 20 dB, d'où 82 dB perçus devant la scène. Fréquence de 500 Hz avec ou sans bouchon. Voix : son complexe (fondamental à 220 Hz et harmoniques), perçue moins fort, à la même hauteur, avec un timbre légèrement modifié dans les aigus.
- **Exercice 3.** Forme exponentielle $z_1=2\,\mathrm e^{-\mathrm i\pi/6}$ ; $Z=32$, nombre réel. Solutions de $(E)$ : $x\mapsto K\,\mathrm e^{-4x}+20$ ; solution cherchée $f(x)=80\,\mathrm e^{-4x}+20$, de limite 20 en $+\infty$.
- **Exercice 4.** pH-mètre ; pH du milieu naturel entre 6,5 et 7,0 ; plages préconisées de 6 à 7 ; poissons et bactéries en danger à pH 5,8. Concentration initiale de $1{,}6\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$ dans $2{,}0\times 10^{6}\ \mathrm{L}$, soit 3,2 mol d'ions oxonium. Dilution : volume final de $2{,}0\times 10^{7}\ \mathrm{L}$, irréalisable. Carbonate de calcium : environ 340 g, méthode retenue.
- **Lectures graphiques.** L'aire du document n°1, les amplitudes et la période du document n°6 sont des estimations ; les conclusions n'en dépendent pas.
