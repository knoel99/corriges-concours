# Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/06644a341990617f8fc95b90b87c25904e136380#diff-435956dae564978454c5f05644aeb011b8f4311919e02016d2ed87d3e7a72fc9) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre. Chaque exercice vaut sept points et le total est ramené sur vingt. La calculatrice est autorisée en mode examen actif ou, pour un modèle de type collège, sans mémoire. Ce corrigé traite les quatre exercices.

## Exercice 1 — Probabilités

### Q1

#### Solution

**a)** L’événement $\overline D$ désigne un tir à trois points et $\overline R$ un tir raté. L’arbre pondéré est le suivant.

```text
Départ
├── 0,25 → D
│   ├── 0,60 → R
│   └── 0,40 → non R
└── 0,75 → non D
    ├── 0,35 → R
    └── 0,65 → non R
```

**b)** On multiplie les probabilités le long du chemin de $\overline D$ à $R$.

$$
\begin{aligned}
P(\overline D\cap R)&=P(\overline D)\,P_{\overline D}(R)\\
&=0{,}75\times0{,}35\\
&=\boxed{0{,}2625}
\end{aligned}
$$

**c)** Les événements $D$ et $\overline D$ forment une partition. Par la formule des probabilités totales,

$$
\begin{aligned}
P(R)&=P(D)\,P_D(R)+P(\overline D\cap R)\\
&=0{,}25\times0{,}60+0{,}2625\\
&=\boxed{0{,}4125}
\end{aligned}
$$

**d)** Parmi les tirs réussis, la probabilité que le tir soit à trois points vaut

$$
\begin{aligned}
P_R(\overline D)&=\frac{P(\overline D\cap R)}{P(R)}\\
&=\frac{0{,}2625}{0{,}4125}\\
&=\frac{7}{11}\\
&\approx\boxed{0{,}64}
\end{aligned}
$$

### Q2

#### Solution

**a)** Un tir constitue une épreuve de Bernoulli dont le succès, « le tir est réussi », a pour probabilité $0{,}35$. Les dix épreuves sont indépendantes et de même probabilité de succès. Comme $X$ compte les succès, il suit **la loi binomiale de paramètres $10$ et $0{,}35$**.

**b)** L’espérance est

$$
\begin{aligned}
\mathbb E(X)&=10\times0{,}35\\
&=\boxed{3{,}5}
\end{aligned}
$$

Sur un grand nombre de séries de dix tirs à trois points, le nombre moyen de tirs réussis par série est proche de $3{,}5$.

**c)** Le nombre de tirs ratés est $10-X$. Rater au moins quatre tirs revient à en réussir au plus six. La probabilité cherchée est donc

$$
\begin{aligned}
P(X\le 6)&=\sum_{k=0}^{6}\binom{10}{k}(0{,}35)^k(0{,}65)^{10-k}\\
&\approx 0{,}973976\\
&\approx\boxed{0{,}97}
\end{aligned}
$$

**d)** Rater au plus quatre tirs revient à en réussir au moins six. La probabilité cherchée est donc

$$
\begin{aligned}
P(X\ge 6)&=\sum_{k=6}^{10}\binom{10}{k}(0{,}35)^k(0{,}65)^{10-k}\\
&\approx 0{,}094934\\
&\approx\boxed{0{,}09}
\end{aligned}
$$

### Q3

#### Solution

Soit $A_n$ l’événement « au moins un des $n$ tirs est réussi ». Son contraire est « les $n$ tirs sont ratés ». Par indépendance,

$$P(A_n)=1-(0{,}65)^n$$

La condition $P(A_n)\ge 0{,}99$ équivaut à

$$(0{,}65)^n\le 0{,}01$$

Le logarithme est croissant, donc

$$n\ln(0{,}65)\le \ln(0{,}01)$$

Comme $\ln(0{,}65)$ est négatif, on obtient

$$n\ge \frac{\ln(0{,}01)}{\ln(0{,}65)}$$

Le quotient vaut environ $10{,}69$. **Stéphanie doit réaliser au minimum $11$ tirs.**

## Exercice 2 — Fonctions et logarithme

### Q1

#### Solution

**a)** Pour tout $x>0$, la dérivée du produit $x\ln x$ vaut $\ln x+x\cdot\frac{1}{x}$. Ainsi,

$$
\begin{aligned}
f'(x)&=\ln x+x\cdot\frac{1}{x}-1\\
&=\boxed{\ln x}
\end{aligned}
$$

**b)** On a $f'(\mathrm e)=1$ et $f(\mathrm e)=-2$. L’équation de la tangente au point d’abscisse $\mathrm e$ est donc

$$
\begin{aligned}
y&=f'(\mathrm e)(x-\mathrm e)+f(\mathrm e)\\
&=\boxed{x-\mathrm e-2}
\end{aligned}
$$

**c)** Sur $]0\,;\,+\infty[$, on a

$$f''(x)=\frac{1}{x}$$

Cette dérivée seconde est strictement positive. **La fonction $f$ est convexe sur $]0\,;\,+\infty[$.**

**d)** Par convexité, **la courbe $\mathcal C_f$ est au-dessus de $T$**.

L’écart $h(x)=f(x)-(x-\mathrm e-2)$ a pour dérivée $h'(x)=\ln x-1$, strictement négative avant $\mathrm e$ et strictement positive après. Il atteint donc son minimum $0$ au seul point d’abscisse $\mathrm e$.

### Q2

#### Solution

**a)** Par croissance comparée, $x\ln x$ tend vers zéro lorsque $x$ tend vers zéro par valeurs positives. Comme $-x$ tend aussi vers zéro,

$$\boxed{\lim_{x\to 0^+}f(x)=-2}$$

**b)** Pour $x>0$, on écrit

$$f(x)=x(\ln x-1)-2$$

Les deux facteurs du produit tendent vers $+\infty$ lorsque $x$ tend vers $+\infty$. Il en résulte

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q3

#### Solution

Sur $]0\,;\,1[$, $\ln x$ est négatif. Il est nul en $1$ et positif sur $]1\,;\,+\infty[$. De plus, $f(1)=-3$. On obtient le tableau de variations suivant.

| $x$ | $0$ à droite | $]0\,;\,1[$ | $1$ | $]1\,;\,+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ |  | $-$ | $0$ | $+$ |  |
| Variations de $f$ | $-2$ | $\searrow$ | $-3$ | $\nearrow$ | $+\infty$ |

### Q4

#### Solution

**a)** Sur $]0\,;\,1]$, $f$ décroît à partir de la limite $-2$ et reste strictement négative.

Sur $[1\,;\,+\infty[$, elle est continue et strictement croissante. La limite $+\infty$ assure qu’elle prend une valeur positive en un certain $b>1$.

Comme $f(1)<0$, le théorème des valeurs intermédiaires sur $[1\,;\,b]$ donne un zéro et la stricte croissance en garantit l’unicité. **L’équation $f(x)=0$ admet une unique solution $\alpha$ sur $]0\,;\,+\infty[$.**

**b)** À la calculatrice, $f(4{,}3)\approx -0{,}02796$ et $f(4{,}4)\approx 0{,}11906$. Par continuité et unicité du zéro,

$$\boxed{\alpha\in]4{,}3\,;\,4{,}4[}$$

**c)** La fonction est négative sur $]0\,;\,1]$. Sur $[1\,;\,+\infty[$, sa stricte croissance et $f(\alpha)=0$ donnent le reste du signe.

| $x$ | $]0\,;\,\alpha[$ | $\alpha$ | $]\alpha\,;\,+\infty[$ |
| --- | --- | --- | --- |
| Signe de $f(x)$ | $-$ | $0$ | $+$ |

### Q5

#### Solution

Pour le pas $0{,}01$, les premières valeurs testées, exprimées au centième, sont les suivantes.

| $x$ | $4{,}30$ | $4{,}31$ | $4{,}32$ |
| --- | --- | --- | --- |
| $f(x)$, valeur approchée | $-0{,}02796$ | $-0{,}01336$ | $0{,}00126$ |

La boucle s’arrête au premier test où $f(x)$ est positif ou nul. **La valeur renvoyée au centième est $4{,}32$** (le flottant Python s’affiche sous la forme `4.319999999999999`). Les deux derniers tests donnent

$$\boxed{\alpha\in]4{,}31\,;\,4{,}32[}$$

Ainsi, $4{,}32$ est une valeur approchée de la racine par excès, avec une erreur inférieure à $0{,}01$.

## Exercice 3 — Géométrie dans l’espace

### Q1

#### Solution

$$\boxed{B(6\,;\,4\,;\,0)}$$

$$\boxed{E(0\,;\,4\,;\,4)}$$

$$\boxed{F(6\,;\,4\,;\,4)}$$

$$\boxed{G(6\,;\,0\,;\,4)}$$

### Q2

#### Solution

Le pavé a pour dimensions $6$, $4$ et $4$. Son volume est

$$
\begin{aligned}
V_{\text{pavé}}&=6\times4\times4\\
&=96
\end{aligned}
$$

La base $EFGH$ de la pyramide est un rectangle de côtés six et quatre, contenu dans le plan d’équation $z=4$. Le sommet $S$ a pour cote $6$, d’où une hauteur de $2$ unités de longueur. Le volume de la pyramide vaut

$$
\begin{aligned}
V_{\text{pyramide}}&=\frac{1}{3}\times(6\times4)\times2\\
&=16
\end{aligned}
$$

Le volume total est de $96+16$, soit $112$ unités de volume. La part de la pyramide dans ce volume vaut

$$
\begin{aligned}
\frac{V_{\text{pyramide}}}{V_{\text{maison}}}&=\frac{16}{112}\\
&=\boxed{\frac17}
\end{aligned}
$$

### Q3

#### Solution

**a)** Les deux vecteurs suivants sont non colinéaires et dirigent le plan $(EFS)$.

$$\overrightarrow{EF}=\begin{pmatrix}6\\0\\0\end{pmatrix}$$

$$\overrightarrow{ES}=\begin{pmatrix}3\\-2\\2\end{pmatrix}$$

Avec $\vec n$ de coordonnées $(0\,;\,1\,;\,1)$, on a

$$\vec n\cdot\overrightarrow{EF}=0\times6+1\times0+1\times0$$

$$\vec n\cdot\overrightarrow{ES}=0\times3+1\times(-2)+1\times2$$

Les deux produits scalaires sont nuls. **Le vecteur non nul $\vec n$ est donc normal au plan $(EFS)$.**

**b)** Le plan a une équation de la forme $y+z+d=0$. Le point $E(0\,;\,4\,;\,4)$ donne $4+4+d=0$, donc $d=-8$. Ainsi, une équation cartésienne de $(EFS)$ est

$$\boxed{y+z-8=0}$$

### Q4

#### Solution

**a)** La droite $(PQ)$ passe par $Q(2\,;\,3\,;\,5{,}5)$ et a pour vecteur directeur $\vec k$.

Ses points $M$ vérifient $\overrightarrow{QM}=t\vec k$. Comme $\vec k$ a pour coordonnées $(0\,;\,0\,;\,1)$, on obtient la représentation suivante, avec $t\in\mathbb R$.

$$
\begin{cases}
x=2\\
y=3\\
z=5{,}5+t
\end{cases}
$$

**b)** Puisque $P$ est sur la droite et dans le plan $(EFS)$, ses coordonnées vérifient

$$3+(5{,}5+t)-8=0$$

Cette équation donne $t=-0{,}5$, d’où **$P(2\,;\,3\,;\,5)$**.

**c)** Les deux points ont la même abscisse et la même ordonnée. Leur distance est la valeur absolue de la différence de leurs cotes.

$$
\begin{aligned}
PQ&=\lvert5{,}5-5\rvert\\
&=\boxed{0{,}5}
\end{aligned}
$$

L’antenne mesure $0{,}5$ unité de longueur.

### Q5

#### Solution

Pour que le point courant de $\Delta$ ait pour abscisse $2$, il faut $-4+6s=2$. Cela impose $s=1$. L’ordonnée vaut alors $7-4=3$ et la cote $2+4=6$.

**Les droites $(PQ)$ et $\Delta$ sont sécantes en $M(2\,;\,3\,;\,6)$.**

Les points de l’antenne ont une cote comprise entre $5$ et $5{,}5$. La cote $6$ place $M$ au-dessus de $Q$. **L’oiseau passe au-dessus de l’antenne sans la percuter.**

## Exercice 4 — QCM sur les suites, les limites et les primitives

### Q1

#### Solution

**Réponse d.** Pour tout entier naturel $n$,

$$|u_n|=\frac{1}{n+1}$$

Ce quotient tend vers zéro, donc $(u_n)$ converge vers $0$.

### Q2

#### Solution

**Réponse a.** Puisque $a>0$,

$$
\begin{aligned}
w_0&=\mathrm e^{-2\ln a}+2\\
&=(\mathrm e^{\ln a})^{-2}+2\\
&=\boxed{\frac{1}{a^2}+2}
\end{aligned}
$$

### Q3

#### Solution

**Réponse b.** Comme $(v_n)$ est croissante, $(-2v_n)$ est décroissante. L’exponentielle est croissante et strictement positive. Ainsi, $(w_n)$ est décroissante et $w_n>2$ pour tout entier naturel $n$. Elle est donc minorée par $2$.

### Q4

#### Solution

**Réponse b.** En retranchant $4$ aux termes de la récurrence, on obtient

$$a_{n+1}-4=\frac13(a_n-4)$$

La suite $(a_n-4)$ est géométrique de raison $\frac13$ et de premier terme $a_0-4=-2$. Par conséquent,

$$\boxed{a_n=4-\frac{2}{3^n}}$$

### Q5

#### Solution

**Réponse b.** Pour tout $n$, $b_n^2+3$ est au moins égal à $3$. Ainsi,

$$\frac{2}{b_n^2+3}\in]0\,;\,1[$$

Son logarithme est strictement négatif. Comme $b_{n+1}-b_n$ vaut ce logarithme, $(b_n)$ est strictement décroissante.

### Q6

#### Solution

**Réponse b.** Lorsque $x$ tend vers zéro par valeurs positives, le numérateur de $g$ tend vers $1$ et le dénominateur vers zéro par valeurs positives. Ainsi, $g$ tend vers $+\infty$ et la droite $x=0$ est une asymptote verticale.

Par croissance comparée, $\mathrm e^x/x$ tend vers $+\infty$ en $+\infty$. La courbe ne possède donc aucune asymptote horizontale.

### Q7

#### Solution

**Réponse d.** Pour la fonction $F_0$ proposée en d, on calcule

$$
\begin{aligned}
F_0'(x)&=\frac12(2x)\,\mathrm e^{x^2+1}\\
&=x\,\mathrm e^{x^2+1}\\
&=f(x)
\end{aligned}
$$

La proposition d donne donc une primitive. Toutes les primitives sur $\mathbb R$ sont de la forme $F_0+C$, où $C$ est une constante réelle.

## Bilan

Le seuil de réussite à trois points est de $11$ tirs. La racine de $x\ln x-x-2$ appartient à $]4{,}31\,;\,4{,}32[$. En géométrie, la trajectoire rencontre la droite qui porte l’antenne au-dessus du segment. Les réponses du QCM sont **d, a, b, b, b, b, d**.
