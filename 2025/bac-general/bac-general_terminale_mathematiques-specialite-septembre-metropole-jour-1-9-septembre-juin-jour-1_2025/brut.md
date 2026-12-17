# Bac général Terminale — Mathématiques (spécialité) — Métropole, 9 septembre 2025, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a1c001ad846a32d6ef458b9adc14d3a7e1c424f5#diff-fd9782aa9472e6f4ec369a0d4f4151a05e2038c0cdf8a80e2f7d488c56e5a54c) |

## Présentation du sujet

L’épreuve dure quatre heures et les quatre exercices sont obligatoires. La calculatrice est autorisée dans les conditions indiquées en première page. L’exercice 1 (5 points) porte sur une équation différentielle et un modèle de glycémie. L’exercice 2 (5 points) traite de géométrie dans l’espace. L’exercice 3 (6 points) étudie deux suites et leurs rangs de franchissement d’un seuil. L’exercice 4 (4 points) demande de justifier quatre affirmations de dénombrement et de probabilités.

## Exercice 1 — Partie A

### Q1

#### Solution

La fonction $u$ est dérivable sur $\mathbb R$ comme produit de fonctions dérivables. Pour tout réel $t$,

$$
u'(t) = \mathrm e^{-0{,}4t}-0{,}4t\mathrm e^{-0{,}4t}.
$$

En ajoutant $0{,}4u(t)$, on obtient

$$
u'(t)+0{,}4u(t)=\mathrm e^{-0{,}4t}.
$$

**La fonction $u$ est solution de $(E)$.**

### Q2a

#### Solution

Supposons que $g$ soit solution de $(H)$. Puisque $f=g+u$, on a pour tout réel $t$

$$
\begin{aligned}
f'(t)+0{,}4f(t)&=\bigl(g'(t)+0{,}4g(t)\bigr)+\bigl(u'(t)+0{,}4u(t)\bigr)\\
&=\mathrm e^{-0{,}4t}.
\end{aligned}
$$

**La fonction $f$ est donc solution de $(E)$.**

### Q2b

#### Solution

L’équation $(H)$ s’écrit $y'=-0{,}4y$. Les solutions sur $\mathbb R$ sont les fonctions

$$
\boxed{g(t)=C\mathrm e^{-0{,}4t}}
$$

où $C$ parcourt $\mathbb R$.

### Q2c

#### Solution

Par la Q2a et sa réciproque admise, $f$ est solution de $(E)$ si et seulement si sa différence avec $u$ est solution de l’équation homogène. Les solutions sur $\mathbb R$ sont donc les fonctions

$$
\boxed{f(t)=(t+C)\mathrm e^{-0{,}4t}}
$$

avec $C\in\mathbb R$.

### Q2d

#### Solution

Dans la famille précédente, $f(0)=C$. La condition $f(0)=1$ impose $C=1$. L’unique solution demandée est

$$
\boxed{f(t)=(t+1)\mathrm e^{-0{,}4t}}.
$$

## Exercice 1 — Partie B

### Q1a

#### Solution

En dérivant le produit, on obtient pour tout $t\in[0\,;\,6]$

$$
\begin{aligned}
f'(t)&=\mathrm e^{-0{,}4t}-0{,}4(t+1)\mathrm e^{-0{,}4t}\\
&=\boxed{(-0{,}4t+0{,}6)\mathrm e^{-0{,}4t}}.
\end{aligned}
$$

### Q1b

#### Solution

L’exponentielle est strictement positive. Le facteur $-0{,}4t+0{,}6$ est positif avant $1{,}5$, nul en $1{,}5$ et négatif après. La fonction est donc **strictement croissante sur $[0\,;\,1{,}5]$, puis strictement décroissante sur $[1{,}5\,;\,6]$**.

$$
\begin{array}{c|ccccc}
t & 0 & & 1{,}5 & & 6 \\ \hline
f'(t) & & + & 0 & - & \\ \hline
 & & & 2{,}5\mathrm e^{-0{,}6} & & \\
f(t) & & \nearrow & & \searrow & \\
 & 1 & & & & 7\mathrm e^{-2{,}4}
\end{array}
$$

### Q2a

#### Solution

Sur $[0\,;\,1{,}5]$, la fonction est croissante, donc $f(t)\geq f(0)$ et $f(0)=1$. Sur $[1{,}5\,;\,6]$, elle est continue et strictement décroissante. On a $f(1{,}5)\geq 1$ et

$$
f(6)=7\mathrm e^{-2{,}4}.
$$

Cette dernière valeur est d’environ $0{,}635$, inférieure à $0{,}7$. Le théorème des valeurs intermédiaires donne l’existence d’une solution sur $]1{,}5\,;\,6[$ et la stricte décroissance donne son unicité. **L’équation admet donc une unique solution $\alpha$ sur $[0\,;\,6]$.**

### Q2b

#### Solution

Sur $[0\,;\,6]$, la glycémie est strictement inférieure à $0{,}7\ \mathrm{g}\cdot\mathrm{L}^{-1}$ exactement pour $t\in]\alpha\,;\,6]$. À la calculatrice, $f(5{,}615)>0{,}7$ et $f(5{,}616)<0{,}7$. On en déduit que $5{,}615<\alpha<5{,}616$, en heures.

Ce seuil correspond à un temps compris entre $336{,}9$ et $336{,}96$ minutes. **L’hypoglycémie commence pour $t>\alpha$, soit au bout d’environ 5 h 37 min après la fin du repas.**

### Q3a

#### Solution

Une primitive de $t\mapsto\mathrm e^{-0{,}4t}$ est $t\mapsto-2{,}5\mathrm e^{-0{,}4t}$. On intègre par parties en dérivant $t+1$.

$$
\begin{aligned}
\int_0^6 f(t)\,\mathrm dt
&=\left[-2{,}5(t+1)\mathrm e^{-0{,}4t}\right]_0^6
  +2{,}5\int_0^6\mathrm e^{-0{,}4t}\,\mathrm dt\\
&=\left[-\bigl(2{,}5(t+1)+6{,}25\bigr)\mathrm e^{-0{,}4t}\right]_0^6\\
&=\boxed{-23{,}75\mathrm e^{-2{,}4}+8{,}75}.
\end{aligned}
$$

### Q3b

#### Solution

La valeur moyenne $\overline f$ sur l’intervalle de durée six heures vaut

$$
\begin{aligned}
\overline f&=\frac{1}{6}\int_0^6 f(t)\,\mathrm dt\\
&=\frac{8{,}75-23{,}75\mathrm e^{-2{,}4}}{6}.
\end{aligned}
$$

**La glycémie moyenne est d’environ $1{,}10\ \mathrm{g}\cdot\mathrm{L}^{-1}$.**

### Q3c

#### Solution

En intégrant $(E)$ sur $[0\,;\,6]$, on obtient

$$
f(6)-f(0)+0{,}4\int_0^6 f(t)\,\mathrm dt
=\left[-2{,}5\mathrm e^{-0{,}4t}\right]_0^6.
$$

En isolant l’intégrale puis en remplaçant les valeurs aux bornes, on trouve

$$
\begin{aligned}
\int_0^6 f(t)\,\mathrm dt
&=\frac{2{,}5(1-\mathrm e^{-2{,}4})-7\mathrm e^{-2{,}4}+1}{0{,}4}\\
&=\boxed{8{,}75-23{,}75\mathrm e^{-2{,}4}}.
\end{aligned}
$$

**La division par six redonne la même glycémie moyenne.**

## Exercice 2 — Partie A

### Q1

#### Solution

Dans le cube, $(FG)$ est perpendiculaire aux droites $(FE)$ et $(FB)$. Ces deux droites sont sécantes en $F$ dans le plan $(ABF)$. La droite $(FG)$ est donc perpendiculaire à ce plan.

Comme $M$ est sur $(AB)$, la droite $(FM)$ est contenue dans ce plan. Elle coupe $(FG)$ en $F$.

**Les droites $(FG)$ et $(FM)$ sont perpendiculaires.**

### Q2

#### Solution

L’égalité $\overrightarrow{BM}=\overrightarrow{AB}$ implique que $(AM)$ est la droite $(AB)$. Les droites $(AB)$ et $(GH)$ sont parallèles et distinctes, donc elles déterminent un plan. Ce plan contient les quatre points A, M, G et H. **Ces points sont coplanaires.**

## Exercice 2 — Partie B

### Q1

#### Solution

Dans le repère donné, $G(1\,;\,1\,;\,1)$ et $H(0\,;\,1\,;\,1)$. Comme $B(1\,;\,0\,;\,0)$ et $\overrightarrow{BM}=\overrightarrow{AB}$, on a $M(2\,;\,0\,;\,0)$. Avec $A$ à l’origine, il vient

$$
\overrightarrow{GM}=\begin{pmatrix}1\\-1\\-1\end{pmatrix}.
$$

$$
\overrightarrow{AH}=\begin{pmatrix}0\\1\\1\end{pmatrix}.
$$

Le vecteur $\overrightarrow{AH}$ est non nul et tous ses multiples ont leur première coordonnée nulle. Celle de $\overrightarrow{GM}$ vaut $1$. **Ces vecteurs sont donc non colinéaires.**

### Q2a

#### Solution

La droite $(GM)$ passe par $G(1\,;\,1\,;\,1)$. Un vecteur directeur est $\overrightarrow{GM}$ de coordonnées $(1\,;\,-1\,;\,-1)$. Une représentation paramétrique de cette droite, avec $t\in\mathbb R$, est donc

$$
\boxed{\begin{cases}
x=1+t\\
y=1-t\\
z=1-t
\end{cases}}.
$$

### Q2b

#### Solution

Pour qu’un point de $(GM)$ soit sur $(AH)$, il faut que sa première coordonnée soit nulle. La relation $1+t=0$ impose $t=-1$.

Alors les deux autres coordonnées valent $2$ et le point appartient à $(AH)$ pour $k=2$. **L’unique point d’intersection est $N(0\,;\,2\,;\,2)$.**

### Q3a

#### Solution

Le vecteur $\overrightarrow{AM}$ a pour coordonnées $(2\,;\,0\,;\,0)$. Celles de $\overrightarrow{AN}$ sont $(0\,;\,2\,;\,2)$. Leur produit scalaire vaut

$$
\begin{aligned}
\overrightarrow{AM}\cdot\overrightarrow{AN}&=2\times 0+0\times 2+0\times 2\\
&=0.
\end{aligned}
$$

Les deux vecteurs sont non nuls. **Le triangle $AMN$ est rectangle en $A$.**

### Q3b

#### Solution

On a $AM=2$ et $AN=\sqrt{2^2+2^2}$. L’aire du triangle $AMN$ est donc

$$
\begin{aligned}
\mathcal A(AMN)&=\frac{AM\times AN}{2}\\
&=\boxed{2\sqrt 2}.
\end{aligned}
$$

L’aire est exprimée en unités d’aire du repère.

### Q4a

#### Solution

Le centre de la face carrée $BCGF$ est le milieu de la diagonale $[BG]$. En faisant la moyenne des coordonnées de $B$ et de $G$, on obtient **$J(1\,;\,\frac12\,;\,\frac12)$**.

### Q4b

#### Solution

Comme $F(1\,;\,0\,;\,1)$, on a

$$
\overrightarrow{FJ}=\begin{pmatrix}0\\\frac12\\-\frac12\end{pmatrix}.
$$

Le produit scalaire de $\overrightarrow{FJ}$ avec $\overrightarrow{AM}$ est nul. De plus,

$$
\begin{aligned}
\overrightarrow{FJ}\cdot\overrightarrow{AN}&=0+\tfrac12\times 2-\tfrac12\times 2\\
&=0.
\end{aligned}
$$

Les vecteurs $\overrightarrow{AM}$ et $\overrightarrow{AN}$ dirigent le plan et sont non colinéaires. Comme $\overrightarrow{FJ}$ est non nul, **c’est un vecteur normal au plan $(AMN)$.**

### Q4c

#### Solution

Par lecture des coordonnées, on a

$$
\overrightarrow{AJ}=\tfrac12\overrightarrow{AM}+\tfrac14\overrightarrow{AN}.
$$

Ainsi $J\in(AMN)$. D’après la Q4b, $(FJ)$ est perpendiculaire au plan $(AMN)$. **Le point $J$ est le projeté orthogonal de $F$ sur ce plan.**

### Q5

#### Solution

Le tétraèdre $AMNF$ a pour base le triangle $AMN$ et pour hauteur $FJ$. On calcule

$$
\begin{aligned}
FJ&=\sqrt{\left(\tfrac12\right)^2+\left(-\tfrac12\right)^2}\\
&=\frac{\sqrt 2}{2}.
\end{aligned}
$$

Son volume vaut

$$
\begin{aligned}
\mathcal V(AMNF)&=\frac13\mathcal A(AMN)\times FJ\\
&=\frac23.
\end{aligned}
$$

La pyramide $BCGFM$ a pour base le carré $BCGF$ d’aire $1$. La droite $(BM)$ est perpendiculaire aux droites $(BC)$ et $(BF)$, sécantes dans le plan de la base.

La droite $(BM)$ est donc perpendiculaire au plan de la base. La hauteur est $BM=1$ et le volume vaut

$$
\begin{aligned}
\mathcal V(BCGFM)&=\frac13\times 1\times 1\\
&=\frac13.
\end{aligned}
$$

Les volumes sont exprimés en unités de volume du repère. On a bien

$$
\boxed{\mathcal V(AMNF)=2\mathcal V(BCGFM)}.
$$

## Exercice 3 — Partie A

### Q1

#### Solution

La fonction $x\mapsto 3x-2$ est strictement croissante et prend des valeurs positives sur $[2\,;\,+\infty[$. La racine carrée est strictement croissante sur $[0\,;\,+\infty[$. Par composition, **$f$ est strictement croissante sur $[2\,;\,+\infty[$**. On a

$$
\begin{aligned}
f(2)&=\sqrt{3\times 2-2}\\
&=2.
\end{aligned}
$$

Le radicand $3x-2$ tend vers $+\infty$ lorsque $x$ tend vers l’infini. Par composition avec la racine carrée, on a

$$
\lim_{x\to+\infty} f(x)=+\infty.
$$

### Q2a

#### Solution

Au rang initial, on a $u_0=6$. Par la relation de récurrence, $u_1=\sqrt{3\times6-2}$, soit $u_1=4$. La propriété est vraie à ce rang.

Supposons $2\leq u_{n+1}\leq u_n\leq 6$ pour un entier $n\geq 0$. Par croissance de $f$ et puisque $f(2)=2$, on obtient $2\leq u_{n+2}\leq u_{n+1}$.

L’hypothèse fournit aussi $u_{n+1}\leq6$. La propriété est donc vraie au rang $n+1$.

Par récurrence, **$2\leq u_{n+1}\leq u_n\leq 6$ pour tout entier naturel $n$.**

### Q2b

#### Solution

D’après la Q2a, $(u_n)$ est décroissante et minorée par $2$. Le théorème de convergence des suites monotones assure que **$(u_n)$ converge**.

### Q3

#### Solution

La limite $\ell$ vérifie $\ell\geq 2$. D’après l’énoncé, elle satisfait $\sqrt{3\ell-2}=\ell$. En élevant au carré puis en factorisant, il vient

$$
\ell^2-3\ell+2=0.
$$

$$
(\ell-1)(\ell-2)=0.
$$

Seule la racine $2$ appartient à $[2\,;\,+\infty[$, donc **$\ell=2$**.

### Q4a

#### Solution

Dans la fonction `rang`, la variable `u` vaut $u_n$ lorsque le compteur vaut $n$. La boucle se poursuit tant que `u >= a` et s’arrête au premier rang tel que $u_n<a$. Comme $(u_n)$ converge vers $2$ et que $2<2{,}000001$, un tel rang existe pour ce seuil. **L’appel `rang(2.000001)` renvoie donc un entier.**

### Q4b

#### Solution

En calcul exact, pour $a>2$, la convergence vers $2$ garantit que $u_n<a$ à partir d’un certain rang. Pour $a\leq 2$, tous les termes vérifient $u_n\geq 2$ et la condition de boucle reste vraie. **Le programme renvoie un résultat exactement pour $a\in]2\,;\,+\infty[$.**

Avec les flottants usuels de Python, on observe que `u` décroît jusqu’à `2.0000000000000004` au rang $121$. L’itération suivante redonne la même valeur. La boucle s’arrête alors si et seulement si `a > 2.0000000000000004`.

## Exercice 3 — Partie B

### Q1

#### Solution

En utilisant $v_0=6$ dans la relation de récurrence, on obtient

$$
\begin{aligned}
v_1&=3-\frac{2}{6}\\
&=\boxed{\frac83}.
\end{aligned}
$$

### Q2a

#### Solution

La récurrence est bien définie, donc $v_n\neq 0$. Comme $v_n\neq 2$ par hypothèse, on peut écrire

$$
\begin{aligned}
w_{n+1}&=\frac{(3-2/v_n)-1}{(3-2/v_n)-2}\\
&=\frac{2(v_n-1)/v_n}{(v_n-2)/v_n}\\
&=2w_n.
\end{aligned}
$$

De plus,

$$
\begin{aligned}
w_0&=\frac{6-1}{6-2}\\
&=\frac54.
\end{aligned}
$$

**La suite $(w_n)$ est géométrique de raison $2$ et de premier terme $\frac54$.**

### Q2b

#### Solution

Le terme général est $w_n=1{,}25\times 2^n$. L’identité donnée et la positivité de $1{,}25\times2^n-1$ permettent d’inverser l’égalité. Pour tout entier naturel $n$,

$$
\boxed{v_n=2+\frac{1}{1{,}25\times2^n-1}}.
$$

### Q2c

#### Solution

Le dénominateur tend vers $+\infty$ par croissance sans borne de la puissance $2^n$. Son inverse tend vers $0$. On en déduit

$$
\boxed{\lim_{n\to+\infty}v_n=2}.
$$

### Q3

#### Solution

L’inéquation $v_n<2{,}01$ revient à comparer le terme ajouté à $2$ à $0{,}01$. Comme le dénominateur est strictement positif, on obtient successivement les conditions équivalentes

$$
\frac{1}{1{,}25\times 2^n-1}<0{,}01,
$$

$$
1{,}25\times 2^n-1>100,
$$

$$
2^n>80{,}8.
$$

On a $2^6=64$ et $2^7=128$. Les puissances de $2$ étant strictement croissantes, **le plus petit entier qui convient est $n=7$.**

## Exercice 3 — Partie C

### Q1

#### Solution

Tous les termes des deux suites sont supérieurs ou égaux à $2$. Pour $(v_n)$, la partie B établit que $v_n<2{,}01$ exactement pour $n\geq7$.

Pour $(u_n)$, les itérations de la fonction de la partie A, ou l’appel `rang(2.01)`, donnent le passage du seuil entre les rangs $16$ et $17$.

$$
\begin{array}{c|cc}
n & 16 & 17 \\ \hline
u_n\ \text{arrondi à }10^{-5} & 2{,}01161 & 2{,}00869
\end{array}
$$

On a $u_{16}>2{,}01$ et $u_{17}<2{,}01$. La décroissance de la suite assure que $u_n<2{,}01$ exactement dès le rang $17$. **Le plus petit rang qui convient aux deux suites est $N=17$.**

## Exercice 4

### Q1

#### Solution

On a $9$ choix pour le premier chiffre. Il reste $9$ chiffres disponibles pour le deuxième, puis $8$ pour le troisième et $7$ pour le quatrième. Le nombre de codes est

$$
9\times 9\times 8\times 7=4\,536.
$$

**L’affirmation 1 est fausse.**

### Q2

#### Solution

Notons $L$ l’événement « acheter son billet en ligne » et $A$ l’événement « choisir l’audioguide ». On a $P(\overline A\mid L)=0{,}2$. Par la formule des probabilités totales appliquée à $\overline A$,

$$
\begin{aligned}
P(\overline L\cap\overline A)&=P(\overline A)-P(L)P(\overline A\mid L)\\
&=0{,}32-0{,}7\times0{,}2\\
&=0{,}18.
\end{aligned}
$$

Avec $P(\overline L)=0{,}3$, il vient

$$
\begin{aligned}
P(\overline A\mid\overline L)&=\frac{0{,}18}{0{,}3}\\
&=\frac35.
\end{aligned}
$$

Comme $\frac35<\frac23$, **l’affirmation 2 est fausse.**

### Q3

#### Solution

La probabilité de choisir l’audioguide vaut $1-0{,}32$, soit $0{,}68$. Le nombre $Y$ de visiteurs qui le choisissent suit la loi binomiale de paramètres $12$ et $0{,}68$, car les choix sont indépendants et de même probabilité. En notant $p_6$ la probabilité de six succès, on obtient

$$
\begin{aligned}
p_6&=\binom{12}{6}0{,}68^6\times0{,}32^6\\
&=924\times 0{,}2176^6.
\end{aligned}
$$

**L’affirmation 3 est vraie.**

### Q4

#### Solution

En minutes, les durées possibles sont $50$, $80$ et $100$. L’espérance vaut

$$
\begin{aligned}
\mathbb E(X)&=50\times 0{,}1+80\times 0{,}6+100\times 0{,}3\\
&=83\ \mathrm{min}.
\end{aligned}
$$

**L’affirmation 4 est fausse.**

## Bilan

Le modèle donne un seuil d’hypoglycémie atteint après environ 5 h 37 min et une glycémie moyenne de $1{,}10\ \mathrm{g}\cdot\mathrm{L}^{-1}$. Les deux solides ont pour volumes $\frac23$ et $\frac13$ en unités de volume du repère. Les termes des deux suites appartiennent à l’intervalle demandé à partir du rang $17$. Les quatre affirmations sont, dans l’ordre, fausse, fausse, vraie et fausse.
