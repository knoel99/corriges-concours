# Bac général Terminale — Mathématiques (spécialité) (mars) — Métropole, Antilles-Guyane sujet 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fc8fd6a7ccdf7932cb3bfd76be8fc9c342a5f801#diff-512df0dbc09432e9538d19e3b45e93e3969b074c812f571451d20a9da16fcfdc) |

## Présentation du sujet

L’épreuve du 21 mars 2023 dure quatre heures et comporte quatre exercices obligatoires de cinq points chacun. Le QCM porte sur les probabilités conditionnelles et la loi binomiale. Les trois autres exercices étudient deux modèles d’évolution d’une population, des projections orthogonales dans l’espace et une fonction définie à l’aide du logarithme.

## Exercice 1 (5 points)

Le sujet demande uniquement les choix du QCM. Les calculs qui les déterminent figurent ci-dessous.

### Q1

#### Solution

On utilise le produit $P(A)P_A(G)$ pour calculer la probabilité de l’intersection.

$$
P(A\cap G)=\frac{2}{5}\times\frac{7}{10}
$$

**Réponse c.** La probabilité vaut $\frac{7}{25}$.

### Q2

#### Solution

Les événements $A$ et $B$ forment une partition. On a $P(B)=\frac35$ et $P(B\cap G)=P(G)-P(A\cap G)$.

$$
P_B(G)=\frac{\frac{12}{25}-\frac{7}{25}}{\frac35}
$$

**Réponse b.** La probabilité vaut $\frac13$.

### Q3

#### Solution

Les dix parties sont assimilées à des épreuves indépendantes, de même probabilité de gain $\frac{12}{25}$. Le nombre $X$ de parties gagnées suit la loi binomiale $\mathcal B\!\left(10,\frac{12}{25}\right)$.

$$
P(X=6)=\binom{10}{6}\left(\frac{12}{25}\right)^6\left(\frac{13}{25}\right)^4
$$

**Réponse c.** La valeur arrondie au millième est $0{,}188$.

### Q4

#### Solution

On calcule la probabilité de chaque nombre $k$ de gains à l’aide de la loi binomiale.

$$
P(X=k)=\binom{10}{k}\left(\frac{12}{25}\right)^k\left(\frac{13}{25}\right)^{10-k}
$$

On cumule ces probabilités de $0$ à $n$ gains.

| $n$ | $2$ | $3$ | $4$ | $5$ |
| --- | ---: | ---: | ---: | ---: |
| $P(X\le n)$ au millième | $0{,}070$ | $0{,}207$ | $0{,}427$ | $0{,}671$ |

**Réponse b.** L’entier cherché est $n=3$.

### Q5

#### Solution

L’événement contraire de « gagner au moins une partie » est « ne gagner aucune des dix parties ». Les parties sont indépendantes.

$$
\boxed{P(X\ge 1)=1-\left(\frac{13}{25}\right)^{10}}
$$

**Réponse d.**

## Exercice 2 (5 points)

Les deux suites expriment la population en millions d’insectes. Le plafond de $400\,000$ insectes correspond donc à $0{,}4$ million.

## Partie A — Étude d’un premier modèle en laboratoire

### Q1

#### Solution

Une hausse de $60\,\%$ correspond au coefficient multiplicateur $1{,}6$. Ainsi $u_{n+1}=1{,}6u_n$ pour tout entier naturel $n$. La suite est géométrique de raison $1{,}6$ et de premier terme $0{,}1$.

$$
\boxed{u_n=0{,}1\times 1{,}6^n}
$$

### Q2

#### Solution

La raison $1{,}6$ est strictement supérieure à $1$ et le premier terme est strictement positif.

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q3

#### Solution

L’inéquation $u_n>0{,}4$ équivaut à $1{,}6^n>4$. Par croissance du logarithme, elle équivaut à $n\ln(1{,}6)>\ln 4$. Comme $\ln(1{,}6)>0$, on obtient la condition suivante.

$$
n>\frac{\ln 4}{\ln(1{,}6)}
$$

Le quotient vaut environ $2{,}950$. **Le plus petit entier qui convient est $n=3$.**

### Q4

#### Solution

Dès le troisième mois, le modèle donne $u_3=0{,}4096$ million, soit $409\,600$ insectes. **L’équilibre du milieu naturel serait rompu**, puisque le plafond de $400\,000$ insectes serait dépassé.

## Partie B — Étude d’un second modèle

### Q1

#### Solution

$$
v_1=1{,}6\times 0{,}1-1{,}6\times (0{,}1)^2
$$

On trouve $v_1=0{,}144$ million. **Au bout d’un mois, le modèle donne $144\,000$ insectes.**

### Q2.a

#### Solution

$$
f(x)-x=x(0{,}6-1{,}6x)
$$

Le produit s’annule pour $x=0$ ou pour $x=\frac{0{,}6}{1{,}6}$. Ces deux valeurs appartiennent à l’intervalle $\left[0\,;\,\frac12\right]$.

$$
\boxed{\mathcal S=\left\{0\,;\,\frac38\right\}}
$$

### Q2.b

#### Solution

$$
f'(x)=1{,}6-3{,}2x
$$

Pour $x\in\left[0\,;\,\frac12\right]$, on a $3{,}2x\le 1{,}6$, donc $f'(x)\ge 0$. **La fonction $f$ est croissante sur $\left[0\,;\,\frac12\right]$.**

### Q3.a

#### Solution

On veut établir $0\le v_n\le v_{n+1}\le \frac12$ pour tout entier naturel $n$.

**Initialisation.** On a $v_0=0{,}1$ et $v_1=0{,}144$, ce qui vérifie l’encadrement au rang $0$.

**Hérédité.** Supposons l’encadrement vrai à un rang $n$. La croissance de $f$ sur $\left[0\,;\,\frac12\right]$ donne $f(0)\le f(v_n)\le f(v_{n+1})\le f(\frac12)$.

Or $f(0)=0$ et $f(\frac12)=0{,}4$. En utilisant la définition de la suite, on obtient $0\le v_{n+1}\le v_{n+2}\le 0{,}4$, ce qui établit l’encadrement au rang $n+1$ puisque $0{,}4\le\frac12$.

**L’encadrement demandé est donc vrai pour tout entier naturel $n$.**

### Q3.b

#### Solution

L’encadrement précédent montre que $(v_n)$ est croissante et majorée par $\frac12$. **La suite $(v_n)$ converge**, d’après le théorème de convergence des suites monotones.

### Q3.c

#### Solution

D’après l’énoncé, la limite $\ell$ vérifie $f(\ell)=\ell$. Les deux valeurs possibles sont $0$ et $\frac38$.

Comme $(v_n)$ est croissante, sa limite est au moins égale à $v_0$, soit $0{,}1$.

$$
\boxed{\ell=\frac38}
$$

La suite croît vers $0{,}375$ million, donc tous ses termes sont inférieurs ou égaux à $0{,}375$. **L’équilibre sera préservé**, puisque la population reste au plus égale à $375\,000$ insectes.

### Q4.a

#### Solution

Chaque passage dans la boucle remplace la valeur courante de `v` par le terme suivant de la suite. Tous les termes restent inférieurs ou égaux à $0{,}375$, donc strictement inférieurs à $0{,}4$. La condition `v < a` reste vraie. **L’appel `seuil(0.4)` tourne indéfiniment.**

### Q4.b

#### Solution

La fonction renvoie le premier rang $n$ tel que $v_n\ge 0{,}35$. Le calcul des termes successifs donne $v_5\simeq 0{,}33768$ et $v_6\simeq 0{,}35784$. Par croissance de la suite, le seuil est atteint pour la première fois au rang $6$.

**L’appel `seuil(0.35)` renvoie `6`. Il faut donc six mois pour atteindre au moins $350\,000$ insectes.**

## Exercice 3 (5 points)

### Q1.a

#### Solution

Les coefficients de $x$, $y$ et $z$ dans l’équation cartésienne de $\mathcal P_1$ donnent un vecteur normal.

$$
\boxed{\vec n_1=\begin{pmatrix}2\\1\\-1\end{pmatrix}}
$$

### Q1.b

#### Solution

Le produit scalaire des vecteurs normaux a pour valeur $2\times 1+1\times(-1)+(-1)\times 1$, soit $0$. Les deux vecteurs normaux sont orthogonaux. **Les plans $\mathcal P_1$ et $\mathcal P_2$ sont donc perpendiculaires.**

### Q2.a

#### Solution

Le vecteur normal donné pour $\mathcal P_2$ conduit à une équation de la forme $x-y+z+d=0$. Le point $B(1\,;\,1\,;\,2)$ appartient au plan, donc $1-1+2+d=0$. On en déduit $d=-2$.

$$
\boxed{\mathcal P_2:\ x-y+z-2=0}
$$

### Q2.b

#### Solution

Si un point appartient aux deux plans, l’addition des équations donne $3x=0$. On obtient $x=0$, puis $y=z-2$ dans la première équation. Réciproquement, ces deux conditions rendent vraies les deux équations de plan.

En posant $z=t$ pour $t\in\mathbb R$, on retrouve les coordonnées $(0\,;\,-2+t\,;\,t)$. **L’intersection des deux plans est la droite $\Delta$.**

### Q3.a

#### Solution

Pour tout $t\in\mathbb R$, le vecteur $\overrightarrow{AM_t}$ a pour coordonnées $(-1\,;\,t-3\,;\,t-1)$. Comme le repère est orthonormé, on a l’égalité suivante.

$$
AM_t^2=1+(t-3)^2+(t-1)^2
$$

En développant et en prenant la racine carrée, on obtient la distance.

$$
\boxed{AM_t=\sqrt{2t^2-8t+11}}
$$

### Q3.b

#### Solution

$$
2t^2-8t+11=2(t-2)^2+3
$$

Le projeté orthogonal $H$ est le point de $\Delta$ le plus proche de $A$. L’expression sous la racine atteint son minimum $3$ pour $t=2$.

$$
\boxed{AH=\sqrt3}
$$

### Q4.a

#### Solution

La droite $\mathcal D_1$ passe par $A(1\,;\,1\,;\,1)$ et a pour vecteur directeur $\vec n_1$. On obtient la représentation suivante, avec $s\in\mathbb R$.

$$
\begin{cases}
x=1+2s\\
y=1+s\\
z=1-s
\end{cases}
$$

### Q4.b

#### Solution

Le point $H_1$ appartient à $\mathcal D_1$ et à $\mathcal P_1$. On substitue les coordonnées paramétrées dans l’équation du plan.

$$
2(1+2s)+(1+s)-(1-s)+2=0
$$

Elle se réduit à $4+6s=0$, donc $s=-\frac23$. Il vient

$$
\boxed{H_1\left(-\frac13\,;\,\frac13\,;\,\frac53\right)}
$$

### Q5

#### Solution

Les coordonnées de $A$, $H_1$, $H$ et $H_2$ donnent

$$
\overrightarrow{AH_1}=\begin{pmatrix}-4/3\\-2/3\\2/3\end{pmatrix}
$$

$$
\overrightarrow{H_2H}=\begin{pmatrix}-4/3\\-2/3\\2/3\end{pmatrix}
$$

Les deux côtés issus de $A$ sont portés par les normales aux plans, car ils joignent $A$ à ses projetés orthogonaux. Leurs vecteurs sont non nuls et orthogonaux d’après la question 1.b. Le quadrilatère a donc un angle droit en $A$.

L’égalité des vecteurs $\overrightarrow{AH_1}$ et $\overrightarrow{H_2H}$ établit que ce quadrilatère est un parallélogramme. **Ainsi $AH_1HH_2$ est un rectangle.**

## Exercice 4 (5 points)

### Q1.a

#### Solution

Lorsque $x$ tend vers $-\infty$, on a $-x\to+\infty$, puis $1+\mathrm e^{-x}\to+\infty$. Le logarithme tend vers $+\infty$ quand son argument tend vers $+\infty$.

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}
$$

### Q1.b

#### Solution

Lorsque $x$ tend vers $+\infty$, $\mathrm e^{-x}$ tend vers $0$ et l’argument du logarithme tend vers $1$. La continuité du logarithme en $1$ donne la limite suivante.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**L’axe des abscisses, d’équation $y=0$, est une asymptote horizontale à $C$ en $+\infty$.**

### Q1.c

#### Solution

On dérive le logarithme composé avec $x\mapsto 1+\mathrm e^{-x}$. Pour tout réel $x$, on obtient l’expression suivante.

$$
f'(x)=\frac{-\mathrm e^{-x}}{1+\mathrm e^{-x}}
$$

En multipliant le numérateur et le dénominateur par $\mathrm e^x$, on obtient

$$
\boxed{f'(x)=-\frac{1}{1+\mathrm e^x}}
$$

### Q1.d

#### Solution

Le dénominateur $1+\mathrm e^x$ est strictement positif, donc $f'(x)<0$ pour tout réel $x$. En reportant les limites précédentes, on obtient le tableau de variations de **$f$ strictement décroissante sur $\mathbb R$**.

| $x$ | $-\infty$ | | $+\infty$ |
| --- | ---: | :---: | :--- |
| Signe de $f'(x)$ | | $-$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ |

### Q2.a

#### Solution

La tangente en $0$ a pour équation $y=f(0)+f'(0)x$. On a $f(0)=\ln 2$ et $f'(0)=-\frac12$.

$$
\boxed{T_0:\ y=-\frac12 x+\ln 2}
$$

### Q2.b

#### Solution

La dérivée $f'$ est dérivable sur $\mathbb R$ et on a, pour tout réel $x$,

$$
f''(x)=\frac{\mathrm e^x}{(1+\mathrm e^x)^2}
$$

Comme $f''(x)>0$ pour tout réel $x$, **la fonction $f$ est convexe sur $\mathbb R$**.

### Q2.c

#### Solution

La courbe d’une fonction dérivable et convexe se situe au-dessus de chacune de ses tangentes. En appliquant cette propriété à $T_0$, on obtient l’inégalité suivante pour tout $x\in\mathbb R$.

$$
\boxed{f(x)\ge -\frac12 x+\ln 2}
$$

### Q3.a

#### Solution

Pour tout réel $x$, les deux arguments du logarithme sont strictement positifs. La différence de logarithmes donne

$$
f(x)-f(-x)=\ln\left(\frac{1+\mathrm e^{-x}}{1+\mathrm e^x}\right)
$$

Or $1+\mathrm e^{-x}=\mathrm e^{-x}(1+\mathrm e^x)$, donc le quotient vaut $\mathrm e^{-x}$. Son logarithme est $-x$.

$$
\boxed{f(x)-f(-x)=-x}
$$

### Q3.b

#### Solution

Les abscisses de $N_a$ et de $M_a$ diffèrent de $2a$, qui est non nul. La pente de la sécante vaut

$$
m_{(M_aN_a)}=\frac{f(a)-f(-a)}{2a}
$$

Avec $f(a)-f(-a)=-a$, cette pente vaut $-\frac12$, comme celle de $T_0$. **Les droites $(M_aN_a)$ et $T_0$ sont parallèles.**

## Bilan

- Les probabilités totales permettent de retrouver la probabilité conditionnelle de gain. La loi binomiale donne ensuite les probabilités ponctuelles, cumulées et complémentaires.
- Un seuil pour une suite géométrique se calcule avec le logarithme. Dans le second modèle, la monotonie permet de choisir la limite parmi les points fixes et de justifier le résultat donné par la boucle.
- En géométrie, les vecteurs normaux donnent les directions des projections sur les plans. La forme canonique du carré de la distance donne le minimum sur la droite.
- La dérivée et la dérivée seconde donnent les variations et la convexité. L’identité entre $f(x)$ et $f(-x)$ permet de comparer la pente de la sécante à celle de la tangente.
