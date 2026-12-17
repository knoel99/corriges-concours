# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64c2643eb324997ca9b9523f87479b0d2478bbed#diff-565af163d9ab2288c772304f4c7f3c45f43ff43164fe2da6566e1179e60f2b33) |

## Présentation du sujet

L’épreuve dure quatre heures, avec calculatrice autorisée dans les conditions indiquées par le sujet. Les quatre exercices sont obligatoires.

- **Exercice 1 (6 points)** — Géométrie dans l’espace, projection orthogonale et volumes dans un cube.
- **Exercice 2 (5 points)** — Intégration par parties pour calculer le volume d’un bonbon, puis étude d’une fonction de bénéfice.
- **Exercice 3 (5 points)** — Cinq affirmations indépendantes sur des suites, dont une définie par un script Python.
- **Exercice 4 (4 points)** — Loi binomiale pour le nombre de cachets non conformes, puis étude de la masse totale d’une boîte.

## Exercice 1

### Q1.a

#### Solution

Les coordonnées sont **$D(0\,;\,1\,;\,0)$, $B(1\,;\,0\,;\,0)$ et $I(\frac12\,;\,\frac12\,;\,0)$**. Le dernier sommet demandé est **$G(1\,;\,1\,;\,1)$**.

### Q1.b

#### Solution

En soustrayant les coordonnées de $I$ à celles de $G$, on obtient

$$
\overrightarrow{IG}=\begin{pmatrix}\frac12\\\frac12\\1\end{pmatrix}.
$$

Par la relation de Chasles et la définition de $L$,

$$
\overrightarrow{AL}=\overrightarrow{AI}+\frac34\overrightarrow{IG}.
$$

On en déduit

$$
\boxed{L\left(\frac78\,;\,\frac78\,;\,\frac34\right)}.
$$

### Q2

#### Solution

L’équation proposée définit un plan, de vecteur normal non nul $\vec n=\begin{pmatrix}1\\1\\-1\end{pmatrix}$. Le membre de gauche s’annule en $B$, en $D$ et en $G$.

Tous les points de la droite $(BD)$ ont une cote nulle, alors que celle de $G$ vaut un. Les trois points sont donc non alignés, d’où l’équation du plan $(BDG)$.

$$
\boxed{x+y-z-1=0}
$$

### Q3.a

#### Solution

La droite $\Delta$ passe par $L$ et a pour vecteur directeur le vecteur normal $\vec n$ au plan $(BDG)$. Une représentation paramétrique, avec $t\in\mathbb R$, est

$$
\begin{cases}
x=\frac78+t\\
y=\frac78+t\\
z=\frac34-t
\end{cases}
$$

### Q3.b

#### Solution

Les points de $(AE)$ ont leurs deux premières coordonnées nulles. Sur $\Delta$, cette condition impose $t=-\frac78$ et donne

$$
z=\frac34+\frac78.
$$

Le paramètre est unique. Les deux droites sont donc sécantes en

$$
\boxed{K\left(0\,;\,0\,;\,\frac{13}{8}\right)}.
$$

### Q3.c

#### Solution

Comme $I\in[BD]$ et que $G$ est dans le plan $(BDG)$, la droite $(IG)$ est contenue dans ce plan. Le point $L$ appartient à cette droite par définition.

La droite $\Delta=(KL)$ est perpendiculaire à $(BDG)$ en $L$. **Le point $L$ est le projeté orthogonal de $K$ sur le plan $(BDG)$.**

### Q4.a

#### Solution

Dans le repère orthonormé,

$$
\overrightarrow{KL}=\begin{pmatrix}\frac78\\\frac78\\-\frac78\end{pmatrix}.
$$

La norme de ce vecteur vaut $\sqrt{3(\frac78)^2}$. Ainsi,

$$
\boxed{KL=\frac{7\sqrt3}{8}}.
$$

### Q4.b

#### Solution

La diagonale $DB$ du carré unité a pour longueur $\sqrt2$. Dans le triangle équilatéral $DBG$, la hauteur issue de $G$ coupe $[DB]$ en son milieu $I$. Le théorème de Pythagore donne

$$
GI=\sqrt{(\sqrt2)^2-\left(\frac{\sqrt2}{2}\right)^2}.
$$

Ainsi, $GI=\frac{\sqrt6}{2}$. L’aire vaut $\frac12\,DB\times GI$, d’où

$$
\boxed{\mathcal A(DBG)=\frac{\sqrt3}{2}}.
$$

### Q4.c

#### Solution

Pour la base $DBG$, la hauteur du tétraèdre est $KL$. Le volume est donc

$$
V_{KDBG}=\frac13\times\frac{\sqrt3}{2}\times\frac{7\sqrt3}{8}.
$$

$$
\boxed{V_{KDBG}=\frac7{16}}
$$

### Q5.a

#### Solution

La base $ABCD$ est un carré d’aire $1$. Le segment $[AK_a]$ est porté par l’axe des cotes, perpendiculaire au plan de la base. La hauteur est donc $AK_a=a$, puisque $a>0$. On obtient

$$
\boxed{V_a=\frac a3}.
$$

### Q5.b

#### Solution

On remplace les coordonnées $(t'\,;\,t'\,;\,a-t')$ d’un point de $\Delta_a$ dans l’équation du plan $(BDG)$. On obtient

$$
3t'-a-1=0.
$$

Il existe un seul paramètre solution, $t'=\frac{a+1}{3}$. La substitution dans la représentation paramétrique donne

$$
\boxed{L_a\left(\frac{a+1}{3}\,;\,\frac{a+1}{3}\,;\,\frac{2a-1}{3}\right)}.
$$

### Q5.c

#### Solution

La droite $\Delta_a$ passe par $K_a$ et est dirigée par $\vec n$. Le point $L_a$ est ainsi le projeté orthogonal de $K_a$ sur $(BDG)$. On a

$$
\overrightarrow{K_aL_a}=\frac{a+1}{3}\vec n.
$$

Comme $a+1>0$, la hauteur relative à la base $GBD$ vaut

$$
K_aL_a=\frac{(a+1)\sqrt3}{3}.
$$

Avec l’aire trouvée en Q4.b, le volume du tétraèdre vaut

$$
V_{GBDK_a}=\frac{a+1}{6}.
$$

L’égalité des volumes impose $\frac{a+1}{6}=\frac a3$, soit $2a=a+1$. L’unique solution est strictement positive.

$$
\boxed{a=1}
$$

## Exercice 2 — Partie A

### Q1.a

#### Solution

Pour $x\in[-1\,;\,1]$, on a $x^2\le 1$ et donc $1-x^2\ge 0$. Puisque $\mathrm e^x$ est strictement positif, **$f(x)\ge 0$ sur tout l’intervalle**.

### Q1.b

#### Solution

On intègre par parties avec $u(x)=1-x^2$ et $v(x)=\mathrm e^x$. Comme $u'(x)=-2x$ et $v'(x)=\mathrm e^x$, on obtient

$$
\int_{-1}^1 f(x)\,\mathrm dx
=\left[(1-x^2)\mathrm e^x\right]_{-1}^1+2\int_{-1}^1 x\mathrm e^x\,\mathrm dx.
$$

Le terme de bord est nul, car $1-x^2$ s’annule aux deux bornes.

$$
\boxed{\int_{-1}^1 f(x)\,\mathrm dx=2\int_{-1}^1 x\mathrm e^x\,\mathrm dx}
$$

### Q2

#### Solution

La fonction $x\mapsto (x-1)\mathrm e^x$ a pour dérivée $x\mapsto x\mathrm e^x$. Sa valeur en $1$ est nulle et sa valeur en $-1$ vaut $-2\mathrm e^{-1}$. Ainsi,

$$
\int_{-1}^1 x\mathrm e^x\,\mathrm dx=\frac2{\mathrm e}.
$$

Comme $f$ est positive ou nulle et que l’unité du repère est le centimètre, Q1.b donne

$$
S=\frac4{\mathrm e}\,\mathrm{cm}^2.
$$

La longueur de $3\,\mathrm{cm}$ donne le volume

$$
V=\frac{12}{\mathrm e}\,\mathrm{cm}^3.
$$

$$
\boxed{V\approx 4{,}4\,\mathrm{cm}^3}
$$

## Exercice 2 — Partie B

### Q1.a

#### Solution

Lorsque $q$ tend vers $+\infty$, le facteur $8q^2$ tend vers $+\infty$ et le facteur $2-3\ln q$ tend vers $-\infty$. Par produit et soustraction de la constante,

$$
\boxed{\lim_{q\to+\infty} B(q)=-\infty}.
$$

### Q1.b

#### Solution

La règle du produit et la dérivée du logarithme donnent

$$
B'(q)=8\left(2q(2-3\ln q)-3q^2\frac1q\right).
$$

En mettant $q$ en facteur, pour tout $q\ge 0{,}01$,

$$
\boxed{B'(q)=8q(1-6\ln q)}.
$$

### Q1.c

#### Solution

Comme $8q>0$, le signe de $B'$ est celui de $1-6\ln q$. Ce facteur s’annule pour $q_*=\mathrm e^{1/6}$.

La croissance du logarithme donne une dérivée strictement positive avant $q_*$ et strictement négative après. Les valeurs aux bornes utiles sont

$$
B(0{,}01)=8(0{,}01)^2(2-3\ln(0{,}01))-3.
$$

$$
B(q_*)=12\mathrm e^{1/3}-3.
$$

$$
\begin{array}{c|ccccc}
q & 0{,}01 & & q_* & & +\infty\\ \hline
B'(q) & & + & 0 & - & \\ \hline
 & & & 12\mathrm e^{1/3}-3 & & \\
B(q) & & \nearrow & & \searrow & \\
 & B(0{,}01) & & & & -\infty
\end{array}
$$

### Q1.d

#### Solution

Le maximum est atteint en $q_*$. En convertissant les dizaines d’euros en euros, on trouve

$$
10B(q_*)=(120\mathrm e^{1/3}-30)\,\text{euros}.
$$

Cette somme vaut environ $137{,}47$ euros. **Le bénéfice maximal est de 137 euros à l’euro près.**

### Q2.a

#### Solution

La fonction $B$ est continue sur $[1{,}2\,;\,+\infty[$ puisqu’elle y est dérivable. Comme $q_*\approx 1{,}181$ est inférieur à $1{,}2$, le tableau de variation montre qu’elle y est strictement décroissante.

Puisque $B(1{,}2)\approx 13{,}739$ et $B(2)\approx -5{,}542$, le théorème des valeurs intermédiaires donne une solution sur $[1{,}2\,;\,2]$. La stricte décroissance assure son unicité sur $[1{,}2\,;\,+\infty[$.

À la calculatrice, $B(1{,}558)>10$ et $B(1{,}5585)<10$. Par décroissance, $\beta$ est strictement entre $1{,}558$ et $1{,}5585$. Au millième près,

$$
\boxed{\beta\approx 1{,}558}.
$$

### Q2.b

#### Solution

Sur la branche croissante, $B(0{,}75)<10$ et $B(0{,}76)>10$. Donc $\alpha\in]0{,}75\,;\,0{,}76[$. La solution $\beta$ se trouve sur la branche décroissante. D’après les variations de $B$, le bénéfice est strictement supérieur à $100$ euros exactement pour

$$
q\in]\alpha\,;\,\beta[.
$$

L’encadrement de Q2.a donne $\beta\in]1{,}55\,;\,1{,}56[$. Comme $100q$ est le nombre entier de bonbons, **il faut en vendre au minimum 76 et au maximum 155**.

## Exercice 3

### Q1

#### Solution

La relation de récurrence donne

$$
w_{n+1}=-0{,}8t_n+18-10.
$$

Or $18-10$ vaut $8$, d’où

$$
w_{n+1}=-0{,}8(t_n-10).
$$

Ainsi, $w_{n+1}=-0{,}8w_n$ pour tout $n\in\mathbb N$. **Affirmation vraie**. La suite est géométrique de raison $-0{,}8$.

### Q2

#### Solution

En divisant l’encadrement par $n>0$, on obtient

$$
3-\frac4n\le u_n
$$

et

$$
u_n\le 3+\frac4n.
$$

Les deux bornes tendent vers $3$. Par le théorème des gendarmes, **l’affirmation est vraie** et

$$
\boxed{\lim_{n\to+\infty}u_n=3}.
$$

### Q3

#### Solution

**Initialisation.** Pour $n=1$, la formule proposée donne $2$, qui est bien $v_1$.

**Hérédité.** Supposons que $v_n=\frac{n+1}{n}$ pour un entier $n\ge 1$. Ce terme est non nul et

$$
v_{n+1}=2-\frac{n}{n+1}.
$$

En réduisant au même dénominateur,

$$
v_{n+1}=\frac{n+2}{n+1}.
$$

La propriété est donc vérifiée au rang $n+1$. **Affirmation vraie par récurrence.**

### Q4

#### Solution

On factorise le terme général.

$$
u_n=\mathrm e^n\left(1-\frac{n}{\mathrm e^n}\right).
$$

Par croissance comparée, $\frac{n}{\mathrm e^n}$ tend vers $0$. Le facteur entre parenthèses tend donc vers $1$, tandis que $\mathrm e^n$ tend vers $+\infty$.

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

**Affirmation fausse.**

### Q5

#### Solution

Le script initialise $u_0$ à $2$ et effectue à chaque tour la mise à jour

$$
u_{n+1}=\frac12\left(u_n+\frac2{u_n}\right).
$$

La suite est décroissante et minorée par $\sqrt2$. Elle converge donc vers un réel $\ell\ge\sqrt2$. Comme $\ell>0$, on peut passer à la limite dans la relation de récurrence.

$$
\ell=\frac12\left(\ell+\frac2\ell\right).
$$

On en tire $\ell^2=2$. Puisque $\ell$ est positif, **l’affirmation est vraie** et

$$
\boxed{\ell=\sqrt2}.
$$

## Exercice 4 — Partie A

### Q1

#### Solution

On répète $100$ épreuves de Bernoulli indépendantes. Pour chaque épreuve, le « succès » est l’obtention d’un cachet non conforme, de probabilité $0{,}02$. Comme $N$ compte ces succès,

$$
\boxed{N\sim\mathcal B(100\,;\,0{,}02)}.
$$

### Q2

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici,

$$
\mathrm E(N)=100\times 0{,}02.
$$

Une boîte de 100 cachets contient **en moyenne deux cachets non conformes**.

### Q3.a

#### Solution

La formule de la loi binomiale donne

$$
\mathbb P(N=3)=\binom{100}{3}(0{,}02)^3(0{,}98)^{97}.
$$

$$
\boxed{\mathbb P(N=3)\approx 0{,}182}
$$

### Q3.b

#### Solution

La boîte contient $100-N$ cachets conformes. En avoir au moins $95$ revient à avoir au plus $5$ non conformes. La probabilité cherchée est

$$
\mathbb P(N\in\{0,\ldots,5\})=\sum_{k=0}^{5}\binom{100}{k}(0{,}02)^k(0{,}98)^{100-k}.
$$

$$
\boxed{\mathbb P(N\le 5)\approx 0{,}985}
$$

### Q4

#### Solution

Pour une boîte de $n$ cachets, l’indépendance donne $(0{,}98)^n$ pour probabilité qu’ils soient tous conformes. Le critère $(0{,}98)^n>0{,}5$ équivaut, par croissance du logarithme, à

$$
n\ln(0{,}98)>\ln(0{,}5).
$$

Comme $\ln(0{,}98)<0$, la division renverse le sens de l’inégalité.

$$
n<\frac{\ln(0{,}5)}{\ln(0{,}98)}.
$$

Le quotient vaut environ $34{,}310$. Le plus grand entier admissible est donc **34 cachets par boîte**.

## Exercice 4 — Partie B

### Q1

#### Solution

Par linéarité de l’espérance,

$$
\mathrm E(S)=\sum_{i=1}^{100}\mathrm E(M_i).
$$

Chaque espérance vaut $2\,\mathrm g$. **La masse totale d’une boîte de 100 cachets est en moyenne de 200 grammes.**

### Q2

#### Solution

Les masses étant indépendantes, leurs variances s’additionnent.

$$
\operatorname{Var}(S)=\sum_{i=1}^{100}\operatorname{Var}(M_i).
$$

Chaque variance vaut $\sigma^2$, donc $\operatorname{Var}(S)=100\sigma^2$. En prenant la racine carrée, puisque $\sigma\ge 0$,

$$
\boxed{s=10\sigma}.
$$

### Q3.a

#### Solution

La condition $199<S<201$ équivaut à $\lvert S-200\rvert<1$. L’événement contraire est $\{\lvert S-200\rvert\ge 1\}$, de probabilité

$$
\mathbb P(\lvert S-200\rvert\ge 1)=1-\mathbb P(199<S<201).
$$

Pour que la probabilité demandée soit au moins $0{,}9$, il faut et il suffit que

$$
\boxed{\mathbb P(\lvert S-200\rvert\ge 1)\le 0{,}1}.
$$

### Q3.b

#### Solution

L’inégalité de Bienaymé–Tchebychev, avec seuil $1$ et espérance $200$, donne

$$
\mathbb P(\lvert S-200\rvert\ge 1)\le 100\sigma^2.
$$

Il suffit donc que $100\sigma^2\le 0{,}1$. Puisque $\sigma\ge 0$, la plus grande valeur garantie par cette majoration est

$$
\boxed{\sigma_{\max}=\frac{1}{10\sqrt{10}}\,\mathrm g}.
$$

$$
\sigma_{\max}\approx 0{,}0316\,\mathrm g.
$$

## Bilan

- **Géométrie** — Le tétraèdre $KDBG$ a pour volume $\frac7{16}$. Les deux pyramides de la dernière question ont le même volume pour $a=1$.
- **Analyse** — Un bonbon nécessite environ $4{,}4\,\mathrm{cm}^3$ de chocolat. Le bénéfice maximal est de 137 euros à l’euro près. Il dépasse 100 euros pour des ventes de 76 à 155 bonbons.
- **Suites** — Les affirmations 1, 2, 3 et 5 sont vraies. L’affirmation 4 est fausse.
- **Probabilités** — Le critère de conformité de toute la boîte autorise au plus 34 cachets. Le critère de masse est garanti par l’inégalité de Bienaymé–Tchebychev pour un écart-type individuel d’au plus $\frac{1}{10\sqrt{10}}\,\mathrm g$.
