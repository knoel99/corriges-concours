# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/641cb62c4fff504658676a39a7badfbd7e8da152#diff-3850673b713e973c7b4b5328ff82fa481c4efe3bd6c502638a568372f2436811) |

## Présentation du sujet

L'épreuve dure quatre heures. L'usage de la calculatrice est autorisé dans les conditions précisées sur le sujet. Les quatre exercices portent sur les probabilités (6 points), la géométrie dans l'espace sous forme de QCM (4 points), une étude de fonction suivie d'une étude de suite (6 points) et des équations différentielles (4 points).

## Exercice 1 — Partie A

### Q1

#### Solution

Les probabilités des branches complémentaires se déduisent en retranchant à $1$ les probabilités données.

```text
Contrôle
├── T (0,10)
│   ├── E (0,30)
│   └── non E (0,70)
└── non T (0,90)
    ├── E (0,15)
    └── non E (0,85)
```

L'événement $\overline{T}\cap E$ correspond au chemin qui passe par $\overline{T}$ (contrôle partiel) et mène à $E$. On multiplie $0{,}90$ par $0{,}15$.

$$
\boxed{P(\overline{T}\cap E)=0{,}135}
$$

### Q2

#### Solution

On applique la formule des probabilités totales à la partition formée par $T$ et $\overline T$.

$$
P(E)=0{,}10\times0{,}30+0{,}90\times0{,}15
$$

$$
\boxed{P(E)=0{,}165}
$$

### Q3

#### Solution

Pour calculer $P(T\mid E)$, on divise $P(T\cap E)$ par $P(E)$.

$$
P(T\mid E)=\frac{0{,}03}{0{,}165}
$$

$$
\boxed{P(T\mid E)\simeq 0{,}18}
$$

## Exercice 1 — Partie B

### Q1

#### Solution

La variable $X$ compte les détections au cours de $15$ contrôles indépendants, avec une probabilité de détection égale à $0{,}165$ à chaque contrôle.

$$
\boxed{X\sim\mathcal B(15\,;0{,}165)}
$$

### Q2

#### Solution

La formule de la loi binomiale donne

$$
P(X=5)=\binom{15}{5}(0{,}165)^5(0{,}835)^{10}.
$$

Au centième, **la probabilité vaut $0{,}06$**.

### Q3

#### Solution

L'événement contraire d'au moins une détection est l'absence de détection lors des $15$ contrôles.

$$
P(X\ge 1)=1-(0{,}835)^{15}
$$

Au centième, **la probabilité vaut $0{,}93$**.

### Q4

#### Solution

Pour $n$ contrôles, la probabilité recherchée est $1-(0{,}835)^n$. Pour qu'elle dépasse $0{,}99$, il faut et il suffit que $(0{,}835)^n<0{,}01$.

Le logarithme est strictement croissant et $\ln(0{,}835)$ est négatif. L'inégalité équivaut donc à

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}835)}.
$$

Le quotient vaut environ $25{,}538$. La caisse doit déclencher **au moins $26$ contrôles par jour**.

## Exercice 1 — Partie C

### Q1

#### Solution

Pour une loi binomiale de paramètres $n$ et $p$, l'espérance vaut $np$. Sa variance vaut $np(1-p)$. Ici $n=20$ et $p=0{,}165$.

$$
\mathbb E(X_1)=20\times0{,}165
$$

$$
V(X_1)=20\times0{,}165\times0{,}835
$$

Les valeurs exactes sont **$3{,}3$ pour l'espérance et $2{,}7555$ pour la variance**.

### Q2

#### Solution

Par linéarité de l'espérance, $\mathbb E(S)$ vaut $3\times3{,}3$. Les trois variables étant indépendantes, leurs variances s'ajoutent et $V(S)$ vaut $3\times2{,}7555$.

$$
\boxed{\mathbb E(S)=9{,}9}
$$

$$
\boxed{V(S)=8{,}2665}
$$

### Q3

#### Solution

On centre le calcul en $10$, comme demandé. Soit $F$ l'événement $|S-10|\ge 4$, contraire de $6<S<14$.

En prenant $10$ pour l'espérance, l'inégalité de Bienaymé-Tchebychev donne le minorant $1-8{,}2665/16$, soit $0{,}48334375$.

Pour justifier le résultat avec l'espérance exacte, on utilise que $(S-10)^2$ vaut au moins $16$ sur $F$ et est positif ou nul partout. L'argument de la preuve de l'inégalité donne alors

$$
16\,P(F)\le \mathbb E\big[(S-10)^2\big].
$$

En développant le carré autour de la moyenne exacte, le terme croisé est d'espérance nulle.

$$
\mathbb E\big[(S-10)^2\big]=V(S)+(\mathbb E(S)-10)^2
$$

Le second membre vaut $8{,}2765$. On en déduit

$$
P(\overline F)\ge 1-\frac{8{,}2765}{16}.
$$

Ce minorant vaut $0{,}48271875$. **La probabilité que le nombre total soit strictement compris entre 6 et 14 est supérieure à $0{,}48$.**

## Exercice 2

### Q1

#### Solution

Pour $t=1$, la droite $(d)$ passe par $A$. Les droites ont pour vecteurs directeurs $\overrightarrow{AB}(4\,;4\,;-2)$ et $\vec v(3\,;0\,;-5)$. Les deuxièmes coordonnées établissent la non-colinéarité.

Le produit scalaire vaut $4\times3+(-2)\times(-5)$, soit $22$.

**Réponse a. Les droites sont sécantes non perpendiculaires.**

### Q2

#### Solution

Un vecteur normal à $\mathcal P$ a pour coordonnées $(4\,;4\,;-2)$. C'est le vecteur $\overrightarrow{AB}$.

**Réponse d. La droite $(AB)$ est orthogonale au plan $\mathcal P$.**

### Q3

#### Solution

Les vecteurs normaux aux plans ont pour coordonnées $(4\,;4\,;-2)$ et $(2\,;1\,;6)$. Leur produit scalaire vaut $4\times2+4\times1-2\times6$, soit $0$.

**Réponse b. Les plans sont perpendiculaires.**

### Q4

#### Solution

On utilise les vecteurs $\overrightarrow{AB}(4\,;4\,;-2)$ et $\overrightarrow{AC}(3\,;0\,;-5)$. Leur produit scalaire vaut $22$ et leurs normes sont $6$ et $\sqrt{34}$.

$$
\cos\big(\widehat{BAC}\big)=\frac{22}{6\sqrt{34}}
$$

**Réponse b. L'angle $\widehat{BAC}$ mesure $51^\circ$ au degré près.**

## Exercice 3 — Partie A

### Q1

#### Solution

Lorsque $x\to-1^+$, on a $x+1\to 0^+$. Ainsi, $\ln(x+1)$ tend vers $-\infty$. Le terme $-x^2/25$ tend vers $-1/25$.

$$
\boxed{\lim_{x\to-1^+}f(x)=-\infty}
$$

### Q2

#### Solution

On dérive le logarithme de $x+1$ et le terme quadratique.

$$
f'(x)=\frac{4}{x+1}-\frac{2x}{25}
$$

En réduisant au dénominateur commun $25(x+1)$, on obtient, pour tout $x>-1$,

$$
\boxed{f'(x)=\frac{100-2x-2x^2}{25(x+1)}}.
$$

### Q3

#### Solution

Le dénominateur de $f'(x)$ est strictement positif pour $x>-1$. Son numérateur, $-2(x^2+x-50)$, s'annule en $\frac{-1-\sqrt{201}}2$ et en $r=\frac{-1+\sqrt{201}}2$.

La première racine est inférieure à $-1$. Le numérateur est positif sur $]-1\,;r[$ et négatif sur $]r\,;+\infty[$.

**La fonction $f$ croît strictement sur $]-1\,;r]$ puis décroît strictement sur $[r\,;+\infty[$.** Elle atteint son maximum en $r$.

Par croissance comparée, $\ln(x+1)/x^2$ tend vers zéro lorsque $x\to+\infty$. Ainsi, $f(x)/x^2\to-1/25$ et $f(x)\to-\infty$.

Comme $\sqrt{201}>14$, on a $r>6{,}5$. **La fonction $f$ est strictement croissante sur $[2\,;6{,}5]$.**

### Q4

#### Solution

La fonction $h$ est continue sur $[2\,;6{,}5]$. On retrouve les variations du tableau à partir de sa dérivée.

$$
h'(x)=\frac{75-27x-2x^2}{25(x+1)}
$$

Sur l'intervalle étudié, le numérateur est strictement décroissant et s'annule en $m=\frac{\sqrt{1329}-27}{4}$, soit environ $2{,}364$. Le dénominateur est positif. Ainsi, $h$ croît strictement sur $[2\,;m]$ et décroît strictement sur $[m\,;6{,}5]$.

$$
h(2)\simeq 2{,}234
$$

$$
h(6{,}5)\simeq -0{,}130
$$

Sur $[2\,;m]$, $h$ est strictement positive. Sur $[m\,;6{,}5]$, $h$ est continue et passe d'une valeur positive à une valeur négative. Le théorème des valeurs intermédiaires y donne l'existence d'un zéro et la stricte décroissance en assure l'unicité. **L'équation admet donc une unique solution $\alpha$ sur $[2\,;6{,}5]$.**

### Q5.a

#### Solution

Avec $n=2$, le pas vaut $0{,}01$ et les valeurs testées partent de $6$.

La fonction $h$ est strictement décroissante sur $[6\,;6{,}5]$. Les signes de $h(6{,}36)\simeq 0{,}00626$ et de $h(6{,}37)\simeq -0{,}00341$ montrent que la boucle s'arrête à $6{,}37$.

La commande `bornes(2)` renvoie, **au centième, $6{,}36$ et $6{,}37$**.

### Q5.b

#### Solution

Les valeurs de $h$ aux deux bornes sont de signes opposés. Par continuité et unicité du zéro, **$6{,}36<\alpha<6{,}37$**. On obtient un encadrement de $\alpha$ d'amplitude $0{,}01$.

## Exercice 3 — Partie B

### Q1

#### Solution

Au rang $0$, on a $u_0=2$. Les évaluations de $h$ aux bornes donnent $f(2)>2$ et $f(6{,}5)<6{,}5$.

Comme $f$ est croissante sur l'intervalle, $u_1=f(2)\le f(6{,}5)$. La propriété est donc vraie au rang $0$.

Supposons que $2\le u_n\le u_{n+1}\le 6{,}5$ pour un entier naturel $n$. En appliquant $f$ à l'inégalité $u_n\le u_{n+1}$, on obtient $u_{n+1}\le u_{n+2}$.

De plus, $u_{n+2}=f(u_{n+1})\le f(6{,}5)<6{,}5$ et l'hypothèse donne $u_{n+1}\ge 2$. La propriété est héréditaire.

Par récurrence, **$2\le u_n\le u_{n+1}\le 6{,}5$ pour tout entier naturel $n$**.

### Q2

#### Solution

La suite $(u_n)$ est croissante et majorée par $6{,}5$. Par le théorème de convergence monotone, **elle converge vers un réel $\ell$ appartenant à $[2\,;6{,}5]$**.

### Q3

#### Solution

Par continuité sur $[2\,;6{,}5]$, on a $f(u_n)\to f(\ell)$. Or $f(u_n)=u_{n+1}$, donc $f(u_n)\to\ell$.

Il vient $f(\ell)=\ell$, soit $h(\ell)=0$. Par unicité du zéro de $h$ sur l'intervalle,

$$
\boxed{\ell=\alpha}.
$$

## Exercice 4 — Partie A

### Q1

#### Solution

La fonction $h$ est constante, donc $h'=0$. Pour tout $t\ge 0$, on a

$$
h'(t)+0{,}48h(t)=\frac{0{,}48}{120}.
$$

Ce quotient vaut $1/250$. **La fonction $h$ est solution de $(E_1)$.**

### Q2

#### Solution

L'équation homogène s'écrit $y'=-0{,}48y$. Ses solutions sont les fonctions de la forme suivante, avec $C$ réel.

$$
\boxed{y(t)=C\mathrm e^{-0{,}48t}}
$$

### Q3

#### Solution

Puisque $h$ est une solution particulière, résoudre $(E_1)$ revient à demander que $y-h$ vérifie l'équation homogène. Les solutions sont donc, pour $C$ parcourant $\mathbb R$,

$$
\boxed{y(t)=\frac{1}{120}+C\mathrm e^{-0{,}48t}}.
$$

## Exercice 4 — Partie B

### Q1

#### Solution

Comme $p$ est dérivable et strictement positive, $y=1/p$ est dérivable. La dérivée d'un inverse et l'équation $(E_2)$ donnent

$$
y'(t)=-\frac{p'(t)}{p(t)^2}
$$

$$
y'(t)=-\frac{120-p(t)}{250p(t)}.
$$

En utilisant $120/250=0{,}48$ et $1/p(t)=y(t)$, on obtient

$$
\boxed{y'(t)+0{,}48y(t)=\frac1{250}}.
$$

Ainsi, **$y$ est solution de $(E_1)$**.

### Q2

#### Solution

D'après la partie A, $y(t)=\frac1{120}+C\mathrm e^{-0{,}48t}$ avec $C\in\mathbb R$. On prend l'inverse et on multiplie le numérateur et le dénominateur par $120$. En posant $K=120C$, on obtient pour tout $t\ge 0$

$$
\boxed{p(t)=\frac{120}{1+K\mathrm e^{-0{,}48t}}}.
$$

### Q3

#### Solution

En $t=0$, l'exponentielle vaut $1$. La condition initiale donne

$$
30=\frac{120}{1+K}.
$$

Ainsi $1+K=4$, d'où **$K=3$**.

### Q4

#### Solution

Lorsque $t\to+\infty$, le terme $\mathrm e^{-0{,}48t}$ tend vers zéro. Le dénominateur de $p(t)$ tend donc vers $1$.

$$
\boxed{\lim_{t\to+\infty}p(t)=120}
$$

La population se rapproche à long terme de **120 000 bactéries**, puisque $p(t)$ compte les individus en milliers.

### Q5

#### Solution

On cherche les instants où $p(t)>60$. Comme le dénominateur de $p(t)$ est strictement positif, cette inégalité équivaut à

$$
1+3\mathrm e^{-0{,}48t}<2.
$$

Après simplification puis passage au logarithme, on obtient

$$
-0{,}48t<-\ln 3.
$$

En divisant par $-0{,}48$, on trouve

$$
\boxed{t>\frac{\ln 3}{0{,}48}}.
$$

Le seuil vaut environ $2{,}2888$ heures, soit $137{,}33$ minutes. Le dépassement a lieu après cet instant, qui s'arrondit à **2 h 17 min**.

## Bilan

Le logarithme permet de résoudre les deux problèmes de franchissement de seuil, avec un nombre entier de contrôles dans l'exercice 1 et un temps continu dans l'exercice 4. L'équation $h(x)=0$ relie le balayage numérique à la limite de la suite dans l'exercice 3.
