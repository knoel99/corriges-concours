# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 2, session 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e55b212be44f9b79115acdbb0ef2a3c43631218f#diff-25c9730bb6bb91bb5f5369cb61bdb422ca401d92fb0ad5643835a03ca38bf929) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants de cinq points. Ils portent sur une suite définie par récurrence, les lois binomiales, la géométrie dans l’espace, puis cinq affirmations à justifier. La calculatrice est autorisée dans les conditions indiquées sur le sujet.

## Exercice 1 — Partie A

### Q1

#### Solution

Pour $x<\frac32$, la règle de dérivation d’un quotient donne

$$
f'(x)=\frac{(2x-3)-2(x-2)}{(2x-3)^2}
$$

$$
f'(x)=\frac{1}{(2x-3)^2}
$$

La dérivée est strictement positive sur l’intervalle, donc $f$ y est strictement croissante. Pour étudier les limites, on écrit

$$
f(x)=\frac12+\frac{1}{2(3-2x)}
$$

Quand $x$ tend vers $-\infty$, le dénominateur du second terme tend vers $+\infty$. Quand $x$ tend vers $\frac32$ par valeurs inférieures, ce dénominateur tend vers $0$ par valeurs positives. On obtient le tableau suivant.

$$
\begin{array}{c|cccc}
x & -\infty & & & \tfrac32 \\ \hline
f'(x) & & + & & \Vert \\ \hline
f(x) & \tfrac12 & \nearrow & +\infty & \Vert
\end{array}
$$

La double barre du sujet en $x=\frac32$ marque l’annulation du dénominateur.

### Q2

#### Solution

On calcule $f(0)=\frac23$ et $f(1)=1$. Par croissance, l’image de $[0\,;1]$ est incluse dans $[\frac23\,;1]$. **Pour tout $x\in[0\,;1]$, on a donc $f(x)\in[0\,;1]$.**

## Exercice 1 — Partie B

### Q1

#### Solution

Pour $n=0$, on a $u_0=0$ et $u_1=\frac23$. La propriété $0\le u_0\le u_1\le 1$ est vérifiée.

Supposons $0\le u_n\le u_{n+1}\le 1$ pour un entier naturel $n$. Comme $f$ est croissante sur $[0\,;1]$, on a $f(u_n)\le f(u_{n+1})$.

Les deux images appartiennent à $[0\,;1]$ d’après la partie A. Par définition de la suite, il vient $0\le u_{n+1}\le u_{n+2}\le 1$.

**Par récurrence, $0\le u_n\le u_{n+1}\le 1$ pour tout entier naturel $n$.**

### Q2

#### Solution

La suite $(u_n)$ est croissante et majorée par $1$. **Elle converge** d’après le théorème de convergence des suites monotones. Ses termes étant dans $[0\,;1]$, sa limite appartient à cet intervalle.

### Q3

#### Solution

Pour $x\in[0\,;1]$, le dénominateur $2x-3$ est non nul. L’équation $f(x)=x$ équivaut donc à

$$
x-2=x(2x-3)
$$

Après regroupement et factorisation, on obtient

$$
2(x-1)^2=0
$$

L’unique solution est $1$. Comme la limite $\ell$ satisfait l’équation, **$\ell=1$**.

### Q4

#### Solution

Le programme part de $u_0$ et teste avant chaque itération si $u_n<0{,}9999$. **Le premier rang où le terme atteint ou dépasse ce seuil est $5\,000$.** Comme les termes restent inférieurs ou égaux à la limite $1$, ce rang est le premier où l’écart à la limite est au plus $10^{-4}$.

### Q5.a

#### Solution

On a $u_0=\frac01$ et $u_1=\frac23$. La récurrence donne ensuite

$$
\begin{aligned}
u_2&=\frac{\frac23-2}{2\cdot\frac23-3} \\
&=\boxed{\frac45}
\end{aligned}
$$

$$
\begin{aligned}
u_3&=\frac{\frac45-2}{2\cdot\frac45-3} \\
&=\boxed{\frac67}
\end{aligned}
$$

Dans chacune de ces quatre fractions, le numérateur et le dénominateur sont premiers entre eux.

### Q5.b

#### Solution

Les premiers termes conduisent à conjecturer que $u_n=\frac{2n}{2n+1}$ pour tout entier naturel $n$. Au rang $0$, cette formule donne bien $0$.

Supposons la formule vraie au rang $n$. En remplaçant $u_n$ et en multipliant le numérateur et le dénominateur par $2n+1$, on obtient

$$
u_{n+1}=\frac{2n-2(2n+1)}{4n-3(2n+1)}
$$

$$
u_{n+1}=\frac{2(n+1)}{2(n+1)+1}
$$

La propriété est héréditaire. Par récurrence, pour tout entier naturel $n$, on a

$$
\boxed{u_n=\frac{2n}{2n+1}}
$$

## Exercice 2 — Partie A

### Q1

#### Solution

Chaque lancer est une épreuve de Bernoulli dont le succès est la réussite du lancer, de probabilité $0{,}492$. L’indépendance deux à deux indiquée dans l’énoncé ne suffit pas à justifier une loi binomiale. Pour appliquer le schéma de Bernoulli dans les deux parties, on suppose les lancers mutuellement indépendants. La variable $X$ compte les succès de ces seize épreuves, donc

$$
\boxed{X\sim\mathcal B(16\,;0{,}492)}
$$

### Q2

#### Solution

L’espérance de la loi binomiale vaut le produit du nombre de lancers par la probabilité de succès.

$$
\mathbb E(X)=16\times 0{,}492
$$

$$
\boxed{\mathbb E(X)=7{,}872}
$$

Sur un grand nombre de séries de seize lancers dans les mêmes conditions, **le joueur réussit en moyenne environ $7{,}872$ lancers par série**.

### Q3

#### Solution

La loi binomiale donne

$$
P(X=5)=\binom{16}{5}(0{,}492)^5(0{,}508)^{11}
$$

$$
\boxed{P(X=5)\simeq 0{,}073}
$$

### Q4

#### Solution

On note $C$ l’événement contraire de « réussir au moins six lancers ». Il correspond à « réussir au plus cinq lancers », donc

$$
P(C)=\sum_{k=0}^{5}\binom{16}{k}(0{,}492)^k(0{,}508)^{16-k}
$$

La probabilité cherchée vaut $1-P(C)$, d’où

$$
\boxed{P(X\ge 6)\simeq 0{,}883}
$$

## Exercice 2 — Partie B

### Q1

#### Solution

Le nombre de succès en trois lancers prend ses valeurs dans **$\{0,1,2,3\}$**. Dans le modèle binomial, ces quatre valeurs ont une probabilité strictement positive pour $p\in]0\,;1[$.

Si $p=0$, la probabilité d’obtenir $Y=0$ vaut $1$. Si $p=1$, la probabilité d’obtenir $Y=3$ vaut $1$.

### Q2

#### Solution

Les deux succès peuvent occuper trois couples de positions. Sous l’hypothèse d’indépendance mutuelle des lancers, chacun de ces trois scénarios a pour probabilité $p^2(1-p)$.

$$
\boxed{P(Y=2)=3p^2(1-p)}
$$

### Q3

#### Solution

Dans le même modèle, la loi binomiale de paramètres $3$ et $p$ donne le tableau suivant.

$$
\begin{array}{c|cccc}
k & 0 & 1 & 2 & 3 \\ \hline
P(Y=k) & (1-p)^3 & 3p(1-p)^2 & 3p^2(1-p) & p^3
\end{array}
$$

### Q4

#### Solution

Les événements $\{Y=2\}$ et $\{Y=3\}$ sont disjoints et leur réunion est $\{Y\ge 2\}$. Le tableau donne

$$
P(Y\ge 2)=3p^2(1-p)+p^3
$$

$$
\boxed{P(Y\ge 2)=-2p^3+3p^2}
$$

### Q5.a

#### Solution

Pour tout $x\in[0\,;1]$, on a

$$
f'(x)=6x(1-x)
$$

La dérivée s’annule aux bornes et elle est strictement positive sur $]0\,;1[$. Donc **$f$ est strictement croissante sur $[0\,;1]$**. Les valeurs aux bornes sont $f(0)=0$ et $f(1)=1$.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\ \hline
f'(x) & 0 & + & 0 \\ \hline
f(x) & 0 & \nearrow & 1
\end{array}
$$

### Q5.b

#### Solution

La fonction $f$ est continue sur $[0\,;1]$ car elle est polynomiale. Le nombre $0{,}9$ est strictement compris entre $f(0)$ et $f(1)$. Le théorème des valeurs intermédiaires garantit donc l’existence d’une solution.

La stricte croissance de $f$ garantit son unicité. **Il existe un unique $\alpha\in]0\,;1[$ tel que $f(\alpha)=0{,}9$.**

### Q5.c

#### Solution

On calcule $f(0{,}80)=0{,}896$ et $f(0{,}81)=0{,}905418$. Ces valeurs encadrent $0{,}9$. Par stricte croissance, l’encadrement d’amplitude $10^{-2}$ est **$0{,}80<\alpha<0{,}81$**.

### Q5.d

#### Solution

Dans le modèle binomial, $f(p)$ est la probabilité de réussir au moins deux lancers sur trois. Si la probabilité de réussite d’un lancer est $\alpha$, celle de réussir au moins deux des trois lancers vaut $90\,\%$. **$\alpha$ est la probabilité minimale de réussite par lancer pour atteindre ce seuil de $90\,\%$.** En effet, $f$ est croissante.

## Exercice 3

### Q1.a

#### Solution

On a $\overrightarrow{AB}=(-2\,;1\,;-2)$ et $\overrightarrow{AC}=(1\,;-1\,;3)$. Le rapport des premières coordonnées de ces deux vecteurs vaut $-2$. Celui des deuxièmes vaut $-1$.

Les vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ définissent un plan.**

### Q1.b

#### Solution

Dans le repère orthonormé, les produits scalaires sont

$$
\overrightarrow{AB}\cdot\vec n=-2+4-2
$$

$$
\overrightarrow{AC}\cdot\vec n=1-4+3
$$

Ils sont tous deux nuls. Comme $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan $(ABC)$, **$\vec n$ est normal à $(ABC)$**.

### Q1.c

#### Solution

Avec $\vec n$ pour vecteur normal, le plan a une équation de la forme $x+4y+z+d=0$. Les coordonnées de $A$ donnent $1+4\cdot2+3+d=0$, donc $d=-12$. Ainsi, une équation cartésienne de $(ABC)$ est

$$
\boxed{x+4y+z-12=0}
$$

### Q2.a

#### Solution

La droite $(d)$ passant par $D$ et perpendiculaire à $(ABC)$ a pour vecteur directeur $\vec n$. Une représentation paramétrique de $(d)$, avec $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=3+t \\
y=-2+4t \\
z=-1+t
\end{cases}}
$$

### Q2.b

#### Solution

Le projeté $H$ est le point d’intersection de $(d)$ et de $(ABC)$. On substitue les coordonnées d’un point de $(d)$ dans l’équation du plan.

$$
(3+t)+4(-2+4t)+(-1+t)-12=0
$$

On obtient $18t-18=0$, soit $t=1$. La représentation paramétrique donne **$H(4\,;2\,;0)$**.

### Q2.c

#### Solution

La distance de $D$ au plan est $DH$ puisque $H$ est son projeté orthogonal. On lit $\overrightarrow{DH}=(1\,;4\,;1)$, d’où

$$
DH=\sqrt{1^2+4^2+1^2}
$$

$$
\boxed{DH=3\sqrt2}
$$

### Q3.a

#### Solution

On a $AB=3$ et $AC=\sqrt{11}$ en calculant les normes des vecteurs. Leur produit scalaire vaut $(-2)\cdot 1+1\cdot(-1)+(-2)\cdot 3$, soit $-9$. Il vient

$$
\cos(\widehat{BAC})=\frac{-9}{3\sqrt{11}}
$$

$$
\boxed{\cos(\widehat{BAC})=-\frac{3\sqrt{11}}{11}}
$$

### Q3.b

#### Solution

L’identité trigonométrique donne

$$
\sin^2(\widehat{BAC})=1-\frac{9}{11}
$$

L’angle du triangle appartient à $]0\,;\pi[$. Son sinus est donc positif, d’où

$$
\boxed{\sin(\widehat{BAC})=\sqrt{\frac{2}{11}}}
$$

### Q3.c

#### Solution

La hauteur issue de $C$ a pour longueur $AC\sin(\widehat{BAC})$. Avec $[AB]$ comme base, l’aire du triangle vaut

$$
\mathcal A_{ABC}=\frac12\times 3\times\sqrt{11}\times\sqrt{\frac{2}{11}}
$$

$$
\boxed{\mathcal A_{ABC}=\frac{3\sqrt2}{2}}
$$

### Q4

#### Solution

Pour la base $ABC$, la hauteur du tétraèdre est $DH$. D’après la formule du volume,

$$
\mathcal V=\frac13\times\frac{3\sqrt2}{2}\times 3\sqrt2
$$

Le volume est de **trois unités de volume**.

## Exercice 4

### Q1

#### Solution

Pour $f(x)=(3-\frac{x}{2})^5$, on calcule

$$
f'(x)=-\frac52\left(3-\frac{x}{2}\right)^4
$$

$$
f''(x)=5\left(3-\frac{x}{2}\right)^3
$$

Pour $x>6$, la dérivée seconde est strictement négative. **L’affirmation 1 est fausse.**

### Q2

#### Solution

Les multiples de 8 présents dans l’urne sont 8, 16, 24 et 32. Il y a $\binom{32}{5}$ tirages au total et $\binom{28}{5}$ tirages qui évitent ces quatre jetons. Le nombre $N$ de tirages contenant au moins un multiple de 8 vérifie

$$
N=\binom{32}{5}-\binom{28}{5}
$$

$$
N=103\,096
$$

**L’affirmation 2 est vraie.**

### Q3

#### Solution

L’arbre du sujet donne $P(A)=\frac25$, $P_A(B)=\frac14$ et $P_{\overline A}(\overline B)=\frac7{10}$. Par complémentarité, on a $P(\overline A)=\frac35$ et $P_{\overline A}(B)=\frac3{10}$. Le produit des probabilités le long des chemins donne

$$
P(A\cap B)=\frac25\times\frac14
$$

$$
P(\overline A\cap B)=\frac35\times\frac3{10}
$$

Par la formule des probabilités totales,

$$
P(B)=\frac1{10}+\frac9{50}
$$

Ainsi, la probabilité conditionnelle cherchée est

$$
P_B(\overline A)=\frac{\frac9{50}}{\frac{14}{50}}
$$

$$
\boxed{P_B(\overline A)=\frac9{14}}
$$

**L’affirmation 3 est fausse.**

### Q4

#### Solution

**Affirmation 4.** En dérivant $h(x)=e^{-x}\sin x$, il vient

$$
h'(x)=-e^{-x}\sin x+e^{-x}\cos x
$$

$$
h'(x)+h(x)=e^{-x}\cos x
$$

La fonction $h$ vérifie $(E)$ sur $\mathbb R$. **L’affirmation 4 est vraie.**

**Affirmation 5.** Pour $C=0$, la famille proposée contient la fonction nulle. Celle-ci ne vérifie pas $(E)$, car son membre de gauche vaut $0$ en $x=0$ alors que le membre de droite vaut $1$. **L’affirmation 5 est fausse.**

Si $y$ est solution, $g=y-h$ vérifie $g'+g=0$. Réciproquement, ajouter à $h$ une solution de cette équation homogène donne une solution de $(E)$.

Les solutions de l’équation homogène sont les fonctions $x\mapsto Ce^{-x}$, pour $C\in\mathbb R$. On obtient donc la famille suivante.

$$
\boxed{y(x)=e^{-x}(\sin x+C)}
$$

## Bilan

- La suite converge vers $1$ et son terme général est $\frac{2n}{2n+1}$.
- Le modèle binomial donne $0{,}073$ pour exactement cinq réussites sur seize et $0{,}883$ pour au moins six. Le seuil de réussite par lancer de la partie B est compris entre $0{,}80$ et $0{,}81$.
- Le tétraèdre a pour hauteur $3\sqrt2$ sur la base $ABC$, pour aire de base $\frac{3\sqrt2}{2}$ et pour volume $3$.
- Les cinq affirmations sont, dans l’ordre, **fausse, vraie, fausse, vraie, fausse**.
