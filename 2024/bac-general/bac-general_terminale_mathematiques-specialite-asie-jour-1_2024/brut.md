# Bac général Terminale — Mathématiques (spécialité) — Asie jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30bcb76c6a7e4dc0817af209daa225483eac4e8b#diff-96e7c3603978b3c7b73eb1c19b34756b26cc2be592c58806cb61e113b21e8e3b) |

## Présentation du sujet

L’épreuve dure quatre heures et a un coefficient de 16. Les quatre exercices sont indépendants, obligatoires et notés chacun sur cinq points. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège.

L’exercice 1 étudie une fonction par lecture graphique, puis par le calcul, avant d’appliquer une intégrale au profil d’une piste. L’exercice 2 calcule le volume d’une pyramide à base trapézoïdale. L’exercice 3 mobilise la loi binomiale et les probabilités conditionnelles. L’exercice 4 demande de juger cinq affirmations sur les suites, Python et les intégrales.

## Exercice 1 — Partie A

### Q1

#### Solution

Sur $[0\,;\,5]$, la courbe monte jusqu’à l’abscisse $\frac32$, puis descend. Les ordonnées lues sur le graphique donnent le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0 & & \frac32 & & 5 \\ \hline
f(x) & \approx -5{,}4 & \nearrow & \approx 2{,}4 & \searrow & \approx 0{,}3
\end{array}
$$

### Q2

#### Solution

Au voisinage de $A$, la courbe se trouve sous la tangente $T$ à gauche et au-dessus à droite. Elle semble passer de concave à convexe. **Le point $A$ semble être un point d’inflexion.**

### Q3

#### Solution

D’après les variations de $f$, sa dérivée est positive avant $\frac32$ et négative après, sur l’intervalle représenté. C’est le changement de signe observé sur **$C_2$, qui représente donc $f'$**.

La courbe $C_2$ décroît jusqu’à $\frac52$, puis croît. Sa dérivée change donc de signe du négatif au positif en $\frac52$. Ce changement correspond à **$C_1$, qui représente $f''$**.

### Q4

#### Solution

Sur $\left[0\,;\,\frac12\right[$, la courbe $C$ est sous l’axe des abscisses, donc $f$ est négative. Une primitive de $f$ décroît sur cet intervalle. Or la courbe $C_3$ y est croissante. **La courbe $C_3$ ne peut pas représenter une primitive de $f$.**

## Exercice 1 — Partie B

### Q1

#### Solution

**a)** En dérivant le produit, on obtient

$$
f'(x)=4\mathrm e^{1-x}-(4x-2)\mathrm e^{1-x}
$$

Après factorisation,

$$
\boxed{f'(x)=(6-4x)\mathrm e^{1-x}}
$$

**b)** Le facteur exponentiel est strictement positif. Ainsi, $f'$ a le signe de $6-4x$, qui s’annule en $\frac32$. Les valeurs aux abscisses $0$ et $\frac32$, ainsi que la limite donnée, conduisent au tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0 & & \frac32 & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & -2\mathrm e & \nearrow & 4\mathrm e^{-1/2} & \searrow & 0
\end{array}
$$

**c)** Une nouvelle dérivation du produit donne

$$
f''(x)=(4x-10)\mathrm e^{1-x}
$$

Ce produit est négatif pour $0\le x<\frac52$ et positif pour $x>\frac52$. **La fonction est concave sur $\left[0\,;\,\frac52\right]$ et convexe sur $\left[\frac52\,;\,+\infty\right[$.** Comme $f''$ change de signe en $\frac52$, **la courbe admet un point d’inflexion d’abscisse $\frac52$.**

### Q2

#### Solution

**a)** On dérive l’expression proposée.

$$
F'(x)=(-ax+a-b)\mathrm e^{1-x}
$$

Pour que $F'$ soit égale à $f$, on divise par le facteur exponentiel non nul et on identifie les coefficients. Le coefficient de $x$ impose $-a=4$ et le terme constant impose $a-b=-2$. On obtient

$$
\boxed{a=-4}
$$

$$
\boxed{b=-2}
$$

**b)** On évalue la primitive aux bornes.

$$
I=F(8)-F\!\left(\frac32\right)
$$

D’où la valeur exacte

$$
\boxed{I=8\mathrm e^{-1/2}-34\mathrm e^{-7}}
$$

Au centième,

$$
\boxed{I\approx4{,}82}
$$

### Q3

#### Solution

**a)** Le point de départ $D$ a pour abscisse $\frac32$. Sa hauteur $h_D$ est l’ordonnée correspondante.

$$
h_D=4\mathrm e^{-1/2}\ \mathrm m
$$

Au centimètre près,

$$
\boxed{h_D\approx2{,}43\ \mathrm m}
$$

**b)** Sur $\left[\frac32\,;\,8\right]$, $4x-2$ est positif, donc $f$ est positive. L’aire du mur sous la courbe vaut $I$ en mètres carrés. Le nombre entier $N$ de bombes doit fournir une surface de couverture suffisante.

$$
N\ge\frac{0{,}75 I}{0{,}8}
$$

Le membre de droite vaut environ $4{,}52$. Le plus petit entier qui convient est $5$. **Il faut prévoir cinq bombes.**

## Exercice 2

### Q1

#### Solution

$$
\overrightarrow{AB}=\begin{pmatrix}1\\0\\-1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\4\\1\end{pmatrix}
$$

La deuxième coordonnée de $\overrightarrow{AC}$ est non nulle et celle de $\overrightarrow{AB}$ est nulle. Puisque $\overrightarrow{AB}$ est non nul, ces vecteurs ne sont pas colinéaires. **Les points $A$, $B$ et $C$ ne sont pas alignés.**

### Q2

#### Solution

**a)** On a $\overrightarrow{CD}$ de coordonnées $(4\,;\,0\,;\,-4)$, donc $\overrightarrow{CD}=4\overrightarrow{AB}$. Par la relation de Chasles,

$$
\overrightarrow{AD}=\overrightarrow{AC}+4\overrightarrow{AB}
$$

Ce vecteur est une combinaison des deux vecteurs directeurs du plan $(ABC)$. Ainsi $D$ appartient à ce plan et **$A$, $B$, $C$ et $D$ sont coplanaires**.

**b)** La relation précédente entre $\overrightarrow{CD}$ et $\overrightarrow{AB}$ montre que les droites $(AB)$ et $(CD)$ sont parallèles. Elles sont distinctes puisque $C$ n’est pas sur $(AB)$. Les segments $[AB]$ et $[CD]$ sont des côtés opposés dans l’ordre $A$, $B$, $D$, $C$. **Le quadrilatère $ABDC$ est un trapèze de bases $[AB]$ et $[CD]$.**

### Q3

#### Solution

**a)** À partir de $\vec n$ de coordonnées $(2\,;\,1\,;\,2)$, on calcule

$$
\vec n\cdot\overrightarrow{AB}=2-2
$$

$$
\vec n\cdot\overrightarrow{AC}=-6+4+2
$$

Les deux produits sont nuls. Comme $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan, **$\vec n$ est normal à $(ABC)$**.

**b)** Une équation du plan de vecteur normal $\vec n$ est de la forme $2x+y+2z=d$. Le point $A$ appartient au plan et donne $d=2\times3-1+2$, soit $7$. Une équation cartésienne est donc

$$
\boxed{2x+y+2z=7}
$$

**c)** La droite $\Delta$ passe par $S(2\,;\,1\,;\,4)$ et a pour vecteur directeur $\vec n$. Pour $t\in\mathbb R$, une représentation paramétrique est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}2+2t\\1+t\\4+2t\end{pmatrix}}
$$

**d)** En substituant ces coordonnées dans l’équation du plan, on obtient

$$
2(2+2t)+(1+t)+2(4+2t)=7
$$

Cette équation donne $t=-\frac23$. On en déduit

$$
\boxed{I\left(\frac23\,;\,\frac13\,;\,\frac83\right)}
$$

Alors $\overrightarrow{SI}=-\frac23\vec n$. Comme l’unité du repère est le centimètre, la distance s’obtient par le calcul suivant.

$$
SI=\frac23\sqrt{2^2+1^2+2^2}\ \mathrm{cm}
$$

$$
\boxed{SI=2\ \mathrm{cm}}
$$

### Q4

#### Solution

**a)** Pour le point $H(3\,;\,3\,;\,-1)$, le vecteur $\overrightarrow{CH}$ a pour coordonnées $(3\,;\,0\,;\,-3)$. On a donc $\overrightarrow{CH}=\frac34\overrightarrow{CD}$ et $H$ appartient à $(CD)$. De plus,

$$
\overrightarrow{BH}=\begin{pmatrix}-1\\4\\-1\end{pmatrix}
$$

$$
\overrightarrow{BH}\cdot\overrightarrow{CD}=-4+4
$$

Ce produit est nul. **$H$ est donc le projeté orthogonal de $B$ sur $(CD)$.** La norme de $\overrightarrow{BH}$ vaut $\sqrt{1+16+1}$, d’où

$$
\boxed{HB=3\sqrt2\ \mathrm{cm}}
$$

**b)** Les bases ont pour longueurs $AB=\sqrt2\ \mathrm{cm}$ et $CD=4\sqrt2\ \mathrm{cm}$. Leur distance est $HB$ puisque $B\in(AB)$ et que $(BH)$ est perpendiculaire aux deux droites parallèles. L’aire vaut

$$
\mathcal A_{ABDC}=\frac{\sqrt2+4\sqrt2}{2}\times3\sqrt2\ \mathrm{cm}^2
$$

$$
\boxed{\mathcal A_{ABDC}=15\ \mathrm{cm}^2}
$$

### Q5

#### Solution

La distance de $S$ au plan de base est $SI>0$. C’est la hauteur de la pyramide, donc

$$
\mathcal V_{SABDC}=\frac13\times15\times2\ \mathrm{cm}^3
$$

$$
\boxed{\mathcal V_{SABDC}=10\ \mathrm{cm}^3}
$$

## Exercice 3 — Partie A

### Q1

#### Solution

La proportion de $5{,}7\,\%$ fournie par l’énoncé donne

$$
\boxed{P(I)=0{,}057}
$$

### Q2

#### Solution

**a)** Le prélèvement équivaut à $100$ épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}057$. Un succès correspond à un adulte ayant déjà été infecté. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(100\,;\,0{,}057)}
$$

**b)** L’espérance vaut $100\times0{,}057$, donc

$$
\boxed{\mathbb E(X)=5{,}7}
$$

Sur un grand nombre d’échantillons de $100$ adultes, on compte en moyenne **$5{,}7$ adultes ayant déjà été infectés par échantillon**.

**c)** La probabilité qu’aucune des personnes n’ait déjà été infectée vaut

$$
P(X=0)=0{,}943^{100}
$$

$$
\boxed{P(X=0)\approx0{,}0028}
$$

**d)** L’événement complémentaire est la réunion des cas où $X$ vaut $0$ ou $1$. Par la formule de la loi binomiale,

$$
P(X\ge2)=1-0{,}943^{100}-100\times0{,}057\times0{,}943^{99}
$$

$$
\boxed{P(X\ge2)\approx0{,}9801}
$$

**e)** On calcule à la calculatrice les probabilités cumulées données, pour tout entier $m$ entre $0$ et $100$, par

$$
P(X\le m)=\sum_{k=0}^{m}\binom{100}{k}(0{,}057)^k(0{,}943)^{100-k}
$$

$$
P(X\le8)\approx0{,}8829
$$

$$
P(X\le9)\approx0{,}9408
$$

Le premier cumul est inférieur à $0{,}9$ et le second est supérieur à $0{,}9$. Les cumuls étant croissants, **le plus petit entier est $n=9$**. Le prélèvement contient au plus neuf personnes ayant déjà été infectées avec une probabilité d’environ $94{,}08\,\%$.

## Exercice 3 — Partie B

### Q1

#### Solution

La première bifurcation utilise la proportion d’adultes déjà infectés et son complément. La sensibilité pondère la branche de $I$ vers $T$ et la spécificité celle de $\overline I$ vers $\overline T$. Les deux autres poids complètent chaque paire à $1$.

La spécificité de $0{,}99$ implique que $1\,\%$ des personnes jamais infectées ont un test positif. On retient donc les données chiffrées du test, qui contredisent la phrase de l’énoncé selon laquelle un test positif prouve une infection passée.

```text
Racine
|-- 0,057 --> I
|   |-- 0,80 --> T
|   \-- 0,20 --> non T
\-- 0,943 --> non I
    |-- 0,01 --> T
    \-- 0,99 --> non T
```

### Q2

#### Solution

Les événements $I$ et $\overline I$ forment une partition. La formule des probabilités totales donne

$$
P(T)=P(I)P(T\mid I)+P(\overline I)P(T\mid\overline I)
$$

$$
P(T)=0{,}057\times0{,}8+0{,}943\times0{,}01
$$

$$
\boxed{P(T)=0{,}05503}
$$

### Q3

#### Solution

Par la formule des probabilités conditionnelles,

$$
P(I\mid T)=\frac{P(I\cap T)}{P(T)}
$$

$$
P(I\mid T)=\frac{0{,}057\times0{,}8}{0{,}05503}
$$

$$
\boxed{P(I\mid T)\approx0{,}8286}
$$

## Exercice 3 — Partie C

### Q1

#### Solution

On note $p$ la probabilité d’avoir déjà été infecté dans ce nouveau groupe. La formule des probabilités totales appliquée à un test positif donne

$$
0{,}2944=0{,}8p+0{,}01(1-p)
$$

On isole $p$.

$$
p=\frac{0{,}2944-0{,}01}{0{,}8-0{,}01}
$$

$$
\boxed{p=0{,}36}
$$

La probabilité recherchée est de **$36\,\%$**.

## Exercice 4

### Q1

#### Solution

**L’affirmation 1 est fausse.** La suite définie par $w_n=1+(\frac12)^n$ est strictement décroissante et minorée par $0$. Comme $(\frac12)^n$ tend vers $0$, elle converge vers $1$.

### Q2

#### Solution

**L’affirmation 2 est vraie.** En divisant terme à terme par $7^n$, on obtient

$$
u_n\le-\left(\frac97\right)^n+\left(\frac37\right)^n
$$

Comme $\frac97>1$, la suite géométrique de terme général $\left(\frac97\right)^n$ tend vers $+\infty$. Comme $0<\frac37<1$, celle de terme général $\left(\frac37\right)^n$ tend vers $0$. Le majorant tend donc vers $-\infty$. Par comparaison,

$$
\boxed{\lim_{n\to+\infty}u_n=-\infty}
$$

### Q3

#### Solution

**L’affirmation 3 est vraie.** La variable `U` est initialisée à $1$. Avec `range(4)`, l’indice `i` prend successivement les valeurs $0$, $1$, $2$ et $3$. En ajoutant `i` à `U` à chaque tour, on obtient comme valeurs de `U` $1$, $2$, $4$ puis $7$. La fonction `terme(4)` renvoie donc $7$.

### Q4

#### Solution

**L’affirmation 4 est fausse.** Les montants totaux $S_A$ et $S_B$ des deux prix sont

$$
S_A=15\times1\,000\ \text{euros}
$$

$$
S_B=\left(\sum_{k=0}^{14}2^k\right)\text{ euros}
$$

La somme géométrique vaut $\frac{2^{15}-1}{2-1}$, soit $32\,767$. Le prix B rapporte donc **$32\,767$ euros**, contre $15\,000$ euros pour le prix A.

### Q5

#### Solution

**L’affirmation 5 est vraie.** Par la relation de Chasles, pour tout entier $n\ge1$,

$$
v_{n+1}-v_n=\int_n^{n+1}\ln x\,\mathrm dx
$$

Comme $\ln x$ est positif ou nul pour $x\ge1$, cette intégrale est positive ou nulle. Ainsi $v_{n+1}\ge v_n$ pour tout $n\ge1$, donc **la suite $(v_n)$ est croissante**.

## Bilan

- Les signes de $f'$ et de $f''$ donnent les variations et la convexité. La primitive évaluée aux bornes donne l’aire sous une courbe positive.
- En géométrie, la colinéarité établit le parallélisme et le produit scalaire établit l’orthogonalité. Les projections fournissent les deux hauteurs utilisées dans les calculs d’aire et de volume.
- La loi binomiale décrit le nombre de succès dans une série de $n$ épreuves de Bernoulli indépendantes de même paramètre. Les probabilités totales combinent les branches d’un arbre et le conditionnement fixe la population de référence.
- Un contre-exemple suffit à réfuter une affirmation générale. La comparaison, la trace d’une boucle, la somme géométrique et la différence de deux termes consécutifs justifient les autres réponses.
