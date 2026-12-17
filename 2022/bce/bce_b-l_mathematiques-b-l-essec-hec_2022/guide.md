# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70ab98a06fbdcafdb8184508b8dd1286c587f768#diff-80306b0f4758869868bd6812fa0721c54f0637cc83441a59526e70bf064678e9) |

## Présentation du sujet

Épreuve de **Mathématiques B/L (ESSEC-HEC)** du concours **BCE**, filière littéraire **B/L** (programme ENS B/L), session **2022**. Le sujet n° **284** du 9 mai 2022 comporte deux exercices et un problème en deux parties indépendantes. La durée est de quatre heures, sans calculatrice.

L’exercice 1 conduit d’une étude de variations à la somme de la série harmonique alternée. L’exercice 2 étudie les extrêmes d’un échantillon et la construction d’un intervalle de confiance. Dans le problème, la même forme de croix intervient dans deux questions différentes. Quand les valeurs propres d’une matrice sont-elles entières ? À partir de quelle probabilité d’apparition d’un $1$ une matrice aléatoire a-t-elle de fortes chances de contenir une croix ?

Ce guide accompagne le corrigé brut. Chercher seul sur le sujet, lire une indication en cas de blocage, réessayer, puis seulement lire la solution. On peut consacrer environ deux heures aux exercices et deux heures au problème. Les parties I et II du problème peuvent être abordées dans l’ordre de son choix. Prévoir du temps pour justifier la diagonalisation en Q12 et compter les covariances en Q27.

## Exercice 1 — Étude de fonctions et calcul d’une limite

Pour tout entier $n\ge 1$ et tout réel $x>-1$, on pose $f_n(x)=x^n\ln(1+x)$ et $h_n(x)=n\ln(1+x)+\frac{x}{1+x}$.

### Q1

> [!INDICATION]
> Écrire la fraction de $h_n$ sous la forme d’une constante moins un inverse. Cette écriture facilite aussi bien la dérivation que l’étude des limites.

#### Solution

Sur $]-1,+\infty[$, on a $\frac{x}{1+x}=1-\frac{1}{1+x}$. Ainsi,

$$
h_n'(x)=\frac{n}{1+x}+\frac{1}{(1+x)^2}>0.
$$

En $-1$ à droite, les deux termes de $h_n$ tendent vers $-\infty$. En $+\infty$, le logarithme tend vers $+\infty$ et la fraction tend vers $1$. Le signe de la dérivée donne la **stricte croissance** sur tout le domaine.

$$
\begin{array}{c|ccccc}
x & -1 && 0 && +\infty\\ \hline
h_n'(x) && + & n+1 & + &\\ \hline
h_n(x) & -\infty & \nearrow & 0 & \nearrow & +\infty
\end{array}
$$

### Q2

> [!INDICATION]
> Chercher une valeur de $x$ qui annule les deux termes de $h_n$. Utiliser ensuite la stricte monotonie établie en Q1.

#### Solution

**(a)** Puisque $\ln 1=0$, on a $h_n(0)=0$. La stricte croissance de $h_n$ garantit l’unicité de la solution.

$$
\boxed{x_0=0}
$$

**(b)** En comparant $h_n(x)$ à $h_n(0)$, on trouve

$$
\boxed{\begin{cases}
h_n(x)<0 & \text{si }-1<x<0,\\
h_n(x)=0 & \text{si }x=0,\\
h_n(x)>0 & \text{si }x>0.
\end{cases}}
$$

### Q3

> [!INDICATION]
> Dériver le produit $x\ln(1+x)$ et identifier la fonction obtenue à l’aide de Q2.

> [!INDICATION]
> En $-1$ à droite, examiner le signe de chacun des deux facteurs avant de prendre la limite.

#### Solution

**(a)** Par dérivation du produit, $f_1'(x)=\ln(1+x)+\frac{x}{1+x}=h_1(x)$. D’après Q2, $f_1$ décroît strictement sur $]-1,0]$ puis croît strictement sur $[0,+\infty[$. Son minimum vaut $f_1(0)=0$.

$$
\begin{array}{c|ccccc}
x & -1 && 0 && +\infty\\ \hline
f_1'(x) && - & 0 & + &\\ \hline
f_1(x) & +\infty & \searrow & 0 & \nearrow & +\infty
\end{array}
$$

**(b)** À gauche du tableau, $x$ tend vers $-1$ et $\ln(1+x)$ vers $-\infty$. À droite, les deux facteurs tendent vers $+\infty$. On obtient donc

$$
\boxed{\lim_{x\to-1^+}f_1(x)=\lim_{x\to+\infty}f_1(x)=+\infty.}
$$

### Q4

> [!INDICATION]
> Dans la dérivée du produit, mettre en facteur la plus petite puissance de $x$.

> [!INDICATION]
> Sur $]-1,0[$, distinguer la parité de l’exposant du facteur obtenu de celle de $n$.

#### Solution

**(a)** Pour $n\ge 2$ et $x>-1$, la règle du produit donne

$$
\begin{aligned}
f_n'(x)&=nx^{n-1}\ln(1+x)+\frac{x^n}{1+x}\\
&=\boxed{x^{n-1}h_n(x)}.
\end{aligned}
$$

**(b)** D’après Q2, $h_n(x)$ a le signe de $x$. Pour tout $n\ge 2$, on a $f_n'(0)=f_n(0)=0$ et $f_n'(x)>0$ pour $x>0$.

- **Si $n$ est impair**, $x^{n-1}>0$ pour $-1<x<0$. La dérivée y est négative. Ainsi $f_n$ **décroît strictement puis croît strictement**, avec un minimum en $0$.
- **Si $n$ est pair**, $x^{n-1}<0$ pour $-1<x<0$. La dérivée est positive de part et d’autre de $0$. La fonction $f_n$ est **strictement croissante sur $]-1,+\infty[$**.

En $-1$ à droite, $x^n$ tend vers $(-1)^n$ et le logarithme vers $-\infty$. En $+\infty$, les deux facteurs tendent vers $+\infty$. Les variations se résument ainsi.

$$
\begin{array}{c|ccccc}
x & -1 && 0 && +\infty\\ \hline
f_n(x)\ (n\ \text{impair}) & +\infty & \searrow & 0 & \nearrow & +\infty\\
f_n(x)\ (n\ \text{pair}) & -\infty & \nearrow & 0 & \nearrow & +\infty
\end{array}
$$

> [!PIEGE]
> Une dérivée nulle en un point ne suffit pas à établir un extremum. Pour $n$ pair, la tangente à l’origine est horizontale et la courbe la traverse.

### Q5

> [!INDICATION]
> En (a), multiplier par $1+x$ et comparer les coefficients de deux polynômes. En (b), dériver le logarithme dans une intégration par parties pour retrouver la fraction de (a).

> [!INDICATION]
> En (c), comparer deux intégrandes consécutifs sur tout le segment. En (d), majorer uniquement le logarithme afin de conserver un facteur qui dépend de $n$.

#### Solution

On pose $u_n=\int_0^1 x^n\ln(1+x)\,dx$ pour $n\ge 1$.

**(a)** Sur $[0,1]$, le facteur $1+x$ est non nul. Après multiplication par ce facteur, l’identité demandée équivaut à

$$
x^2=ax^2+(a+b)x+b+c.
$$

Deux polynômes qui coïncident sur un intervalle non réduit à un point ont les mêmes coefficients. Les conditions $a=1$, $a+b=0$ et $b+c=0$ sont donc nécessaires et suffisantes. Elles donnent l’unique triplet

$$
\boxed{(a,b,c)=(1,-1,1)}.
$$

**(b)** Par linéarité de l’intégrale des fonctions continues sur $[0,1]$,

$$
\begin{aligned}
\int_0^1\frac{x^2}{1+x}\,dx
&=\int_0^1\left(x-1+\frac{1}{1+x}\right)dx\\
&=\left[\frac{x^2}{2}-x+\ln(1+x)\right]_0^1\\
&=\boxed{\ln 2-\frac12}.
\end{aligned}
$$

Pour deux fonctions $u$ et $v$ de classe $C^1$ sur $[a,b]$, l’intégration par parties s’écrit

$$
\int_a^b u(t)v'(t)\,dt = \bigl[u(t)v(t)\bigr]_a^b - \int_a^b u'(t)v(t)\,dt
$$

On prend $u(x)=\ln(1+x)$ et $v(x)=x^2/2$. Ces fonctions sont de classe $C^1$ sur $[0,1]$. On obtient alors

$$
\begin{aligned}
u_1&=\int_0^1 x\ln(1+x)\,dx\\
&=\left[\frac{x^2}{2}\ln(1+x)\right]_0^1-\frac12\int_0^1\frac{x^2}{1+x}\,dx\\
&=\frac{\ln 2}{2}-\frac12\left(\ln 2-\frac12\right)\\
&=\boxed{\frac14}.
\end{aligned}
$$

**(c)** Sur $[0,1]$, on a $0\le x^{n+1}\le x^n$ et $\ln(1+x)\ge 0$. Les fonctions $f_{n+1}$ et $f_n$ sont continues sur ce segment et vérifient $0\le f_{n+1}\le f_n$.

Par croissance de l’intégrale, $0\le u_{n+1}\le u_n$. La suite $(u_n)$ est **décroissante et minorée par zéro**, donc **convergente**.

**(d)** Sur ce même segment, $0\le\ln(1+x)\le\ln 2$. En multipliant par $x^n\ge 0$ puis en intégrant ces fonctions continues, on obtient

$$
\begin{aligned}
0\le u_n&\le \ln 2\int_0^1x^n\,dx\\
&=\frac{\ln 2}{n+1}.
\end{aligned}
$$

Par encadrement,

$$
\boxed{\lim_{n\to+\infty}u_n=0}.
$$

> [!METHODE]
> La décroissance et la minoration établissent l’existence de la limite. Pour en connaître la valeur, la majoration de (d) exploite le calcul exact de l’intégrale de $x^n$.

### Q6

> [!INDICATION]
> Reconnaître une somme géométrique finie. Compter les termes en tenant compte de l’indice initial.

> [!INDICATION]
> Intégrer les deux écritures de $S_n$ sur $[0,1]$. Pour conclure, encadrer la valeur absolue de l’écart à la limite proposée.

#### Solution

**(a)** Pour $x\in[0,1]$, la raison $-x$ est différente de $1$. La somme géométrique à $n+1$ termes donne

$$
\begin{aligned}
S_n(x)&=\sum_{k=0}^{n}(-x)^k\\
&=\frac{1-(-x)^{n+1}}{1+x}\\
&=\boxed{\frac{1}{1+x}+\frac{(-1)^n x^{n+1}}{1+x}}.
\end{aligned}
$$

**(b)** Par linéarité, on peut intégrer terme à terme cette somme finie de fonctions continues sur $[0,1]$. Comme $\int_0^1 x^k\,dx=1/(k+1)$ et $\int_0^1\frac{dx}{1+x}=\ln 2$, les deux expressions de $\int_0^1 S_n(x)\,dx$ donnent

$$
\boxed{\sum_{k=0}^{n}\frac{(-1)^k}{k+1}
=\ln 2+(-1)^n\int_0^1\frac{x^{n+1}}{1+x}\,dx}.
$$

**(c)** Sur $[0,1]$, on a $0\le \frac{x^{n+1}}{1+x}\le x^{n+1}$. Par croissance de l’intégrale de fonctions continues,

$$
\begin{aligned}
\left|\sum_{k=0}^{n}\frac{(-1)^k}{k+1}-\ln 2\right|
&=\int_0^1\frac{x^{n+1}}{1+x}\,dx\\
&\le \int_0^1 x^{n+1}\,dx\\
&=\frac{1}{n+2}.
\end{aligned}
$$

Le majorant tend vers zéro, donc

$$
\boxed{\lim_{n\to+\infty}\sum_{k=0}^{n}\frac{(-1)^k}{k+1}=\ln 2}.
$$

> [!PIEGE]
> Au point $x=1$, $S_n(1)$ alterne entre $1$ et $0$. L’encadrement du reste intégré permet de conclure sans permuter limite et intégrale.

## Exercice 2 — Loi exponentielle translatée

On fixe $\theta>0$ et $s>0$. On a $f(t)=\frac1s e^{-(t-\theta)/s}$ pour $t\ge\theta$ et $f(t)=0$ pour $t<\theta$.

### Q1

> [!INDICATION]
> Repérer où $f$ est non nulle, puis intégrer sur un segment avant de faire tendre sa borne supérieure vers l’infini.

#### Solution

Comme $s>0$, la fonction $f$ est positive ou nulle sur $\mathbb R$ et continue sauf en $\theta$. Elle est nulle sur $]-\infty,\theta[$. Pour $b>\theta$,

$$
\begin{aligned}
\int_{\theta}^{b} f(t)\,dt
&=\left[-e^{-(t-\theta)/s}\right]_{\theta}^{b}\\
&=1-e^{-(b-\theta)/s}\\
&\xrightarrow[b\to+\infty]{}1.
\end{aligned}
$$

Ainsi, **$f$ est une densité de probabilité**.

### Q2

> [!INDICATION]
> Distinguer les positions de $x$ par rapport à $\theta$ pour calculer l’intégrale de $f$ jusqu’à $x$.

> [!INDICATION]
> Pour le quantile, chercher sur quel intervalle la fonction de répartition peut prendre la valeur $q$, puis isoler l’exponentielle.

#### Solution

**(a)** Si $X$ admet une densité $f$, on a pour tout intervalle $I$

$$
\mathbb{P}(X \in I) = \int_I f(x)\,dx
$$

Pour $I={]}-\infty,x]$, on obtient $F_X(x)=\int_{-\infty}^x f(t)\,dt$. En reprenant le calcul de Q1, on trouve

$$
\boxed{F_X(x)=
\begin{cases}
0 & \text{si }x<\theta,\\
1-e^{-(x-\theta)/s} & \text{si }x\ge\theta.
\end{cases}}
$$

**(b)** Soit $0<q<1$. Le quantile d’ordre $q$ est le plus petit réel $x_q$ tel que $F_X(x_q)\ge q$.

Sur $[\theta,+\infty[$, la fonction $F_X$ est continue et strictement croissante de $0$ vers $1$. Le quantile est donc l’unique solution de $F_X(x_q)=q$. L’égalité $e^{-(x_q-\theta)/s}=1-q$ donne

$$
\boxed{x_q=\theta-s\ln(1-q)}.
$$

### Q3

> [!INDICATION]
> Réécrire l’événement $[Y\le y]$ à l’aide de $X$. Comparer ensuite l’exposant à celui de la loi exponentielle de paramètre $\lambda$.

#### Solution

**(a)** Comme $Y=X-\theta$, on a $F_Y(y)=F_X(y+\theta)$. D’après Q2(a),

$$
\boxed{F_Y(y)=
\begin{cases}
0 & \text{si }y<0,\\
1-e^{-y/s} & \text{si }y\ge 0.
\end{cases}}
$$

Ainsi, **$Y$ suit la loi exponentielle de paramètre $1/s$**.

**(b)** Cette loi a pour espérance $s$ et pour variance $s^2$. La translation $X=Y+\theta$ ajoute $\theta$ à l’espérance et conserve la variance. Donc

$$
\boxed{\begin{aligned}
\mathbb E(X)&=\theta+s,\\
\mathbb V(X)&=s^2.
\end{aligned}}
$$

### Q4

> [!INDICATION]
> Pour le maximum, exprimer l’événement $[M_n\le x]$ comme une intersection. Pour le minimum, partir de $[T_n>x]$.

> [!INDICATION]
> Comparer la fonction de répartition du minimum à celle de Q2(a) pour réutiliser Q3(b).

#### Solution

**(a)** On considère $n$ variables indépendantes $X_1,\ldots,X_n$ de même loi que $X$.

Leur maximum $M_n$ est inférieur ou égal à $x$ si et seulement si tous les $X_k$ le sont. Le minimum $T_n$ dépasse $x$ si et seulement si tous les $X_k$ le dépassent. Par indépendance et identité des lois,

$$
\begin{aligned}
F_{M_n}(x)&=F_X(x)^n,\\
1-F_{T_n}(x)&=(1-F_X(x))^n.
\end{aligned}
$$

D’après Q2(a), il vient

$$
\boxed{F_{M_n}(x)=
\begin{cases}
0 & \text{si }x<\theta,\\
\left(1-e^{-(x-\theta)/s}\right)^n & \text{si }x\ge\theta,
\end{cases}}
$$

$$
\boxed{F_{T_n}(x)=
\begin{cases}
0 & \text{si }x<\theta,\\
1-e^{-n(x-\theta)/s} & \text{si }x\ge\theta.
\end{cases}}
$$

On reconnaît pour $T_n$ la **loi exponentielle translatée de paramètres $(\theta,s/n)$**.

**(b)** Il suffit de remplacer $s$ par $s/n$ dans Q3(b). On obtient

$$
\boxed{\begin{aligned}
\mathbb E(T_n)&=\theta+\frac{s}{n},\\
\mathbb V(T_n)&=\frac{s^2}{n^2}.
\end{aligned}}
$$

> [!PIEGE]
> Le complémentaire de $[T_n\le x]$ est $[T_n>x]$. On peut aussi utiliser $[T_n\ge x]$ pour calculer sa probabilité ici, car $T_n$ admet une densité et $\mathbb P(T_n=x)=0$.

### Q5

> [!INDICATION]
> Développer le carré de la différence des deux extrêmes. Examiner ensuite l’espérance du majorant obtenu.

> [!INDICATION]
> Centrer séparément les deux variables avant de développer le carré de leur somme.

> [!INDICATION]
> Pour deux observations, comparer leur somme avant et après classement. De quel côté peut-on utiliser l’indépendance pour calculer la variance ?

#### Solution

**(a)** Les variables sont positives et $(M_2-T_2)^2\ge 0$, d’où

$$
\boxed{0\le M_2T_2\le \frac{M_2^2+T_2^2}{2}}.
$$

Les moments fournis pour $M_2$ et ceux de Q4(b) pour $T_2$ assurent que les deux carrés ont une espérance finie. Le produit $M_2T_2$ est donc intégrable et **la covariance existe**.

**(b)** Posons $U=M_2-\mathbb E(M_2)$ et $V=T_2-\mathbb E(T_2)$. Par linéarité de l’espérance et définition de la covariance,

$$
\begin{aligned}
\mathbb V(M_2+T_2)
&=\mathbb E\bigl((U+V)^2\bigr)\\
&=\mathbb E(U^2)+\mathbb E(V^2)+2\mathbb E(UV)\\
&=\mathbb V(M_2)+\mathbb V(T_2)+2\operatorname{cov}(M_2,T_2).
\end{aligned}
$$

**(c)** Si $X_1\le X_2$, le couple $(T_2,M_2)$ vaut $(X_1,X_2)$. Dans le cas contraire, il vaut $(X_2,X_1)$. Ainsi **$M_2+T_2=X_1+X_2$**.

Par indépendance de $X_1$ et $X_2$ et d’après Q3(b), cette somme a pour variance $2s^2$. En utilisant (b), la variance de $M_2$ admise dans l’énoncé et celle de $T_2$ obtenue en Q4(b), il vient

$$
2\operatorname{cov}(M_2,T_2)=2s^2-\frac54s^2-\frac14s^2,
$$

soit

$$
\boxed{\operatorname{cov}(M_2,T_2)=\frac{s^2}{4}}.
$$

**(d)** Les variances sont strictement positives puisque $s>0$. Ainsi

$$
\begin{aligned}
\operatorname{cor}(M_2,T_2)
&=\frac{\operatorname{cov}(M_2,T_2)}{\sqrt{\mathbb V(M_2)\mathbb V(T_2)}}\\
&=\frac{s^2/4}{\sqrt{(5s^2/4)(s^2/4)}}\\
&=\boxed{\frac{1}{\sqrt 5}}.
\end{aligned}
$$

> [!PIEGE]
> L’indépendance concerne les observations initiales. Les deux extrêmes dépendent de ces mêmes observations et leur covariance non nulle exclut leur indépendance.

### Q6

> [!INDICATION]
> Examiner l’effet de la soustraction de $s$ sur les deux moments de Q3(b), puis celui du facteur $1/n$ dans la moyenne.

> [!INDICATION]
> Écrire l’événement où l’intervalle manque $\theta$ à l’aide de la valeur absolue de l’erreur. Appliquer l’inégalité de Bienaymé-Tchebychev avec le rayon de l’intervalle.

#### Solution

**(a)** D’après Q3(b), chaque $Z_k=X_k-s$ a pour espérance $\theta$ et pour variance $s^2$. Les $Z_k$ restent indépendantes, car chacune s’obtient en translatant le $X_k$ correspondant.

Pour $\overline Z_n=\frac1n\sum_{k=1}^n Z_k$, la linéarité de l’espérance et l’additivité des variances pour des variables indépendantes donnent

$$
\begin{aligned}
\mathbb E(\overline Z_n)&=\frac{n\theta}{n}=\boxed{\theta},\\
\mathbb V(\overline Z_n)&=\frac{ns^2}{n^2}=\boxed{\frac{s^2}{n}}.
\end{aligned}
$$

**(b)** Pour $0<\alpha<1$, posons $a=1/\sqrt{n\alpha}>0$. D’après (a), $\overline Z_n$ a une variance finie. On peut donc lui appliquer l’inégalité de Bienaymé-Tchebychev au seuil $a$. Comme $0<s<1$,

$$
\begin{aligned}
\mathbb P\bigl(|\overline Z_n-\theta|>a\bigr)
&\le \mathbb P\bigl(|\overline Z_n-\theta|\ge a\bigr)\\
&\le \frac{s^2}{na^2}\\
&=s^2\alpha<\alpha.
\end{aligned}
$$

En passant au complémentaire, on obtient

$$
\boxed{\mathbb P\left(\theta\in\left[\overline Z_n-\frac{1}{\sqrt{n\alpha}},\ \overline Z_n+\frac{1}{\sqrt{n\alpha}}\right]\right)\ge 1-\alpha}.
$$

## Problème

On note $\Omega$ l’ensemble des matrices carrées de taille $n\ge 3$ à coefficients dans $\{0,1\}$.

Pour $2\le k\le n-1$, une matrice possède la croix d’indice $k$ lorsque la case $(k,k)$ et ses quatre voisines horizontales et verticales contiennent toutes un $1$. Les autres coefficients sont libres.

## Partie I — Valeurs propres d’une matrice croix particulière

Dans $M_n$, la deuxième ligne et la deuxième colonne sont entièrement remplies de $1$. Tous les autres coefficients sont nuls.

## A — Étude d’un exemple

Pour $n=3$, on étudie

$$
M_3=\begin{pmatrix}0&1&0\\1&1&1\\0&1&0\end{pmatrix}.
$$

### Q1

> [!INDICATION]
> Comparer les colonnes de $M_3$, puis vérifier si les colonnes distinctes sont proportionnelles.

#### Solution

$$
\boxed{\operatorname{rg}(M_3)=2}
$$

### Q2

> [!INDICATION]
> Écrire le produit de $M_3$ par un vecteur de coordonnées $(x,y,z)$ et annuler chaque composante.

#### Solution

On a $M_3(x,y,z)=(y,x+y+z,y)$. Ce vecteur est nul si et seulement si $y=0$ et $z=-x$. Les solutions sont donc les multiples de $u=(1,0,-1)$.

La famille $(u)$ engendre le noyau et elle est libre car $u\ne 0$. **C’est une base de $\ker M_3$.**

> [!METHODE]
> Pour établir qu’une famille est une base, préciser à la fois pourquoi elle engendre l’espace et pourquoi elle est libre. Dans le cas d’une famille réduite à un seul vecteur, la liberté revient à vérifier que le vecteur est non nul.

### Q3

> [!INDICATION]
> Comparer l’équation du noyau à celle d’un sous-espace propre.

#### Solution

Comme $u\ne 0$ et $M_3u=0$, **$0$ est valeur propre**. Le sous-espace propre associé est $\ker M_3$, de **base $(u)$** d’après Q2.

### Q4

> [!INDICATION]
> Pour chacune des deux valeurs proposées, comparer la première et la dernière équation de $M_3(x,y,z)=\lambda(x,y,z)$.

> [!INDICATION]
> Exprimer $y$ et $z$ en fonction de $x$, puis vérifier l’équation du milieu.

#### Solution

Pour $\lambda\ne 0$, on utilise le produit calculé en Q2. Les équations $y=\lambda x$ et $y=\lambda z$ imposent $x=z$. Ainsi, $M_3(x,y,z)=\lambda(x,y,z)$ équivaut au système

$$
\begin{cases}
z=x,\\
y=\lambda x,\\
(2+\lambda-\lambda^2)x=0.
\end{cases}
$$

Pour $\lambda=-1$ comme pour $\lambda=2$, la dernière égalité est vérifiée pour tout $x$. Les solutions sont tous les multiples de $(1,\lambda,1)$. Ce vecteur engendre donc l’espace des solutions et forme à lui seul une famille libre car il est non nul. **Les deux nombres sont donc valeurs propres**, avec les bases respectives

$$
\begin{aligned}
\mathcal B_{-1}&=(v), & v&=(1,-1,1),\\
\mathcal B_2&=(w), & w&=(1,2,1).
\end{aligned}
$$

### Q5

> [!INDICATION]
> Placer les vecteurs propres en colonnes et ranger les valeurs propres dans le même ordre sur la diagonale.

#### Solution

Les vecteurs $u,v,w$ sont propres pour trois valeurs propres distinctes. Ils forment ainsi une famille libre de trois vecteurs de $\mathbb R^3$, donc une base. **La matrice $M_3$ est diagonalisable.** Prenons

$$
\begin{aligned}
P&=\begin{pmatrix}1&1&1\\0&-1&2\\-1&1&1\end{pmatrix},\\
D&=\begin{pmatrix}0&0&0\\0&-1&0\\0&0&2\end{pmatrix}.
\end{aligned}
$$

Alors $P$ est inversible et les relations de Q3 et Q4 donnent $M_3P=PD$. Ainsi

$$
\boxed{M_3=PDP^{-1}}.
$$

## B — Généralisation

On revient au cas $n\ge 3$. On note $e_1,\ldots,e_n$ les vecteurs de la base canonique de $\mathbb R^n$.

### Q6

> [!INDICATION]
> Comparer les colonnes de $M_n$ à la deuxième colonne.

#### Solution

$$
\boxed{\operatorname{rg}(M_n)=2}
$$

### Q7

> [!INDICATION]
> Appliquer le théorème du rang, puis utiliser l’hypothèse $n\ge 3$.

#### Solution

Pour une application linéaire $f:E\to F$ avec $E$ de dimension finie, le théorème du rang donne

$$
\dim E = \dim \ker f + \dim \operatorname{Im} f
$$

Ici l’espace de départ est $\mathbb R^n$ et Q6 donne la dimension de l’image. On en déduit

$$
\boxed{\dim\ker M_n=n-2}.
$$

Puisque $n\ge 3$, le noyau contient un vecteur non nul. Ainsi **$0$ est valeur propre de $M_n$.**

### Q8

> [!INDICATION]
> Lire les images des vecteurs de la base canonique dans les colonnes de $M_n$.

#### Solution

La deuxième colonne donne $M_ne_2=e'_1=(1,\ldots,1)$ et la première donne $M_ne_1=e_2$. Les deux vecteurs appartiennent donc à l’image.

Ils sont non nuls et non proportionnels puisque leurs premières coordonnées valent respectivement $1$ et $0$. Ils forment une famille libre dans un espace de dimension $2$ par Q6. Ainsi **$(e'_1,e_2)$ est une base de $\operatorname{Im} M_n$.**

### Q9

> [!INDICATION]
> À partir de la relation de vecteur propre, chercher un antécédent du vecteur par $M_n$.

#### Solution

Si $M_nx=\lambda x$ avec $\lambda\ne 0$, la linéarité donne $x=M_n(x/\lambda)$. Ainsi **$x\in\operatorname{Im}M_n$.**

### Q10

> [!INDICATION]
> Calculer $M_ne'_1$ en additionnant les colonnes de $M_n$.

> [!INDICATION]
> Comparer les coordonnées dans la base de Q8, puis éliminer $\alpha$ de la seconde équation.

#### Solution

Par Q8, $M_ne_2=e'_1$. En sommant les colonnes de $M_n$, on obtient $M_ne'_1=e'_1+(n-1)e_2$. Il vient

$$
M_n(e'_1+\alpha e_2)=(1+\alpha)e'_1+(n-1)e_2.
$$

Le vecteur $e'_1+\alpha e_2$ est non nul car sa première coordonnée vaut $1$. Il est propre pour $\lambda$ si et seulement si, dans la base de Q8,

$$
\begin{cases}
\lambda=1+\alpha,\\
\lambda\alpha=n-1
\end{cases}
\quad\Longleftrightarrow\quad
\boxed{\begin{cases}
\lambda=\alpha+1,\\
\lambda^2-\lambda-n+1=0.
\end{cases}}
$$

L’équivalence résulte de la substitution de $\lambda-1$ à $\alpha$ dans la seconde égalité.

> [!METHODE]
> D’après Q9, tout vecteur propre pour une valeur propre non nulle s’écrit $a e'_1+b e_2$. Si $a=0$, ce vecteur serait un multiple non nul de $e_2$ et son image un multiple non nul de $e'_1$. Ces deux vecteurs ne seraient pas proportionnels. On peut donc diviser par $a$ pour retrouver la forme proposée.

### Q11

> [!INDICATION]
> Calculer le discriminant en considérant $t$ comme un paramètre.

#### Solution

Le discriminant de $\lambda^2-\lambda-t+1$ est $\Delta=4t-3$. Le nombre de solutions réelles distinctes est donc

$$
\boxed{\begin{cases}
0 & \text{si } t<3/4,\\
1 & \text{si } t=3/4,\\
2 & \text{si } t>3/4.
\end{cases}}
$$

La racine double est $1/2$ et, pour $t>3/4$, les racines sont $\lambda_\pm=(1\pm\sqrt{4t-3})/2$.

### Q12

> [!INDICATION]
> Prendre $t=n$ dans Q11. Vérifier que les racines sont non nulles avant de compléter une base du noyau.

#### Solution

Pour $t=n\ge 3$, Q11 donne deux racines réelles distinctes

$$
\lambda_\pm=\frac{1\pm\sqrt{4n-3}}{2}.
$$

Elles sont non nulles car leur produit vaut $1-n$. Par Q10, les vecteurs $v_\pm=e'_1+(\lambda_\pm-1)e_2$ sont propres pour ces deux racines. Ils sont donc linéairement indépendants.

Ajoutons-les à une base du noyau. Toute relation linéaire dans cette famille s’écrit $z+a v_-+b v_+=0$, où $z$ est une combinaison des vecteurs de la base du noyau. En appliquant $M_n$, on obtient

$$
a\lambda_- v_-+b\lambda_+ v_+=0.
$$

La liberté de $(v_-,v_+)$ et la non-nullité des racines imposent $a=b=0$. Alors $z=0$ et tous les coefficients de $z$ dans la base du noyau sont nuls.

La famille obtenue est donc libre et compte $(n-2)+2=n$ vecteurs d’après Q7. C’est une base propre de $\mathbb R^n$. Ainsi **$M_n$ est diagonalisable sur $\mathbb R$** et ses seules valeurs propres sont $0,\lambda_-,\lambda_+$.

> [!PIEGE]
> Pour $n>3$, l’existence de trois valeurs propres distinctes ne suffit pas à conclure. La dimension du noyau fournit les vecteurs nécessaires.

### Q13

> [!INDICATION]
> Dans un sens, isoler $n$ dans l’équation vérifiée par une racine entière. Dans l’autre, factoriser le trinôme.

#### Solution

Si les valeurs propres sont entières, $r=\lambda_+$ est un entier et Q10–Q12 donnent $n=1+r(r-1)$. Réciproquement, pour un tel $n$,

$$
\lambda^2-\lambda-n+1=(\lambda-r)(\lambda+r-1).
$$

Les valeurs propres de Q12 sont alors $0,r,1-r$, toutes entières. On obtient bien la condition nécessaire et suffisante

$$
\boxed{n=1+r(r-1)\ \text{pour un }r\in\mathbb Z}.
$$

### Q14

> [!INDICATION]
> Comparer les valeurs de $1+r(r-1)$ obtenues avec $r$ et avec $1-r$.

#### Solution

Les choix $r=0$ et $r=1$ donnent $n=1$, exclu. Pour tout entier $r\le -1$, l’entier $1-r\ge 2$ donne la même taille de matrice.

Il suffit donc de prendre $r\ge 2$. Le passage de $r$ à $r+1$ augmente la taille de $2r>0$. Les trois premiers choix $r=2,3,4$ donnent, dans l’ordre,

$$
\boxed{3,\ 7,\ 13}.
$$

### Q15

> [!INDICATION]
> Pour le noyau, former des différences de vecteurs de la base canonique dont les images sont égales.

> [!INDICATION]
> Pour chaque valeur propre non nulle, reprendre la relation entre $\alpha$ et $\lambda$ de Q10.

#### Solution

Pour $n=1+r(r-1)$ avec $r$ entier et $r\ge 2$, Q13 donne les trois valeurs propres distinctes **$0$, $r$ et $1-r$**. Des bases des sous-espaces propres correspondants sont

$$
\boxed{\begin{aligned}
\mathcal B_0&=(e_j-e_1)_{3\le j\le n},\\
\mathcal B_r&=\bigl(e'_1+(r-1)e_2\bigr),\\
\mathcal B_{1-r}&=\bigl(e'_1-r e_2\bigr).
\end{aligned}}
$$

En effet, pour $j\ge 3$, les colonnes $j$ et $1$ sont identiques, donc $e_j-e_1$ appartient au noyau.

Ces $n-2$ vecteurs sont libres car, dans toute combinaison linéaire, la coordonnée $j$ redonne le coefficient de $e_j-e_1$. Ils forment donc une base du noyau par Q7. Les deux autres vecteurs sont ceux de Q12, qui complètent cette base en une base propre. Chacun engendre ainsi la droite propre associée.

## Partie II — Un espace probabilisé de matrices et une fonction de seuil

Chaque coefficient vaut $1$ avec probabilité $p\in{]}0,1{[}$ et $0$ avec probabilité $q=1-p$. On interprète l’hypothèse de l’énoncé comme l’**indépendance mutuelle des coefficients** de la matrice. La seule indépendance deux à deux ne suffirait pas à calculer la probabilité que cinq coefficients valent simultanément $1$.

## A — Étude d’un exemple

### Q16

> [!INDICATION]
> Comparer deux matrices dont chacune a ses neuf coefficients identiques.

#### Solution

Pour $n=3$, la matrice nulle a pour probabilité $q^9$ et la matrice remplie de $1$ a pour probabilité $p^9$, par indépendance. Comme $p$ et $q$ sont positifs et distincts, **ces deux probabilités sont différentes**.

### Q17

> [!INDICATION]
> Repérer les cases imposées par la définition d’une croix. Que peut-on écrire dans les quatre coins ?

#### Solution

La croix d’indice $2$ impose un $1$ au centre et dans les quatre cases voisines, sans condition sur les coins. Par indépendance des cinq coefficients concernés,

$$
\boxed{\mathbb P(\text{croix d’indice }2)=p^5}.
$$

> [!PIEGE]
> Pourquoi préciser l’indépendance mutuelle ? Pour $p=1/2$, prenons deux coefficients indépendants et un troisième valant $1$ exactement quand les deux premiers sont égaux. Quelle que soit la valeur fixée de l’un des deux premiers, le troisième garde la même loi de Bernoulli de paramètre $1/2$. L’indépendance deux à deux est vérifiée. La probabilité de trois succès simultanés est pourtant $1/4$. Si les deux autres cases de la croix sont tirées indépendamment entre elles et des trois premières, la probabilité de la croix vaut alors $1/16$ au lieu de $1/32$.

### Q18

> [!INDICATION]
> Compter les indices admissibles pour une croix lorsque $n=3$.

#### Solution

Le seul indice possible est $2$. Ainsi $Y$ vaut $1$ si la croix de Q17 est présente et $0$ sinon. Elle suit donc une **loi de Bernoulli** de paramètre $p^5$, d’où

$$
\boxed{\begin{aligned}
Y&\sim\operatorname{Bernoulli}(p^5),\\
\mathbb E(Y)&=p^5,\\
\mathbb V(Y)&=p^5(1-p^5).
\end{aligned}}
$$

## B — Une fonction de seuil

On suppose désormais $n\ge 5$. Chaque coefficient vaut $1$ avec probabilité $p_n\in{]}0,1{[}$. On note $\mathcal C_n$ l’ensemble des matrices qui possèdent au moins une croix.

### Q19

> [!INDICATION]
> Dans la somme définissant $X$, repérer les termes qui contribuent pour une unité.

#### Solution

Chaque indicatrice $X_k$ vaut $1$ si la croix d’indice $k$ est présente et $0$ sinon. La somme $X=\sum_{k=2}^{n-1}X_k$ est donc **le nombre de croix de la matrice** et

$$
\boxed{\{M\in\mathcal C_n\}=\{X\ge 1\}}.
$$

### Q20

> [!INDICATION]
> Reprendre le raisonnement de Q17 en déplaçant le centre de la croix.

#### Solution

Pour $2\le k\le n-1$, les cinq cases de la croix centrée en $(k,k)$ sont distinctes et toutes dans la matrice. Leurs coefficients sont indépendants, chacun valant $1$ avec probabilité $p_n$. Donc

$$
\boxed{\mathbb P(X_k=1)=p_n^5}.
$$

### Q21

> [!INDICATION]
> Utiliser la linéarité de l’espérance et compter les indices de $2$ à $n-1$ inclus.

#### Solution

Chaque indicatrice a pour espérance la probabilité calculée en Q20. Par linéarité de l’espérance, la somme des $n-2$ indicatrices vérifie

$$
\boxed{\mathbb E(X)=(n-2)p_n^5}.
$$

> [!PIEGE]
> La linéarité de l’espérance s’applique même si certaines croix ont des cases en commun. Pour la variance, il faudra tenir compte de ces recouvrements.

### Q22

> [!INDICATION]
> Traduire la présence d’au moins une croix par une inégalité sur $X$, puis choisir le seuil dans l’inégalité de Markov.

#### Solution

Comme $0\le X\le n-2$, la variable $X$ est positive et admet une espérance finie. Pour tout $a>0$, l’inégalité de Markov donne

$$
\mathbb{P}(X \ge a) \le \frac{\mathbb{E}(X)}{a}
$$

En prenant $a=1$ et en utilisant Q19 et Q21, on obtient

$$
\boxed{\mathbb P(M\in\mathcal C_n)\le(n-2)p_n^5}.
$$

### Q23

> [!INDICATION]
> Faire apparaître la suite de l’hypothèse en majorant $n-2$ par $n$.

#### Solution

Q22 entraîne

$$
0\le\mathbb P(M\in\mathcal C_n)\le \bigl(p_n\sqrt[5]{n}\bigr)^5.
$$

Comme $p_n\sqrt[5]{n}\to 0$ par hypothèse, le majorant tend vers $0$. Par encadrement,

$$
\boxed{\lim_{n\to+\infty}\mathbb P(M\in\mathcal C_n)=0}.
$$

### Q24

> [!INDICATION]
> Dessiner les deux croix sur une même grille et repérer leurs cases communes.

> [!INDICATION]
> Pour calculer l’espérance du produit de deux indicatrices, chercher l’événement sur lequel ce produit vaut $1$.

#### Solution

Pour $2\le k\le n-2$, les croix d’indices $k$ et $k+1$ ont exactement deux cases communes, $(k,k+1)$ et $(k+1,k)$.

Leur présence simultanée impose donc $5+5-2=8$ coefficients égaux à $1$. Par indépendance des coefficients, $\mathbb E(X_kX_{k+1})=p_n^8$.

D’après Q20 et la formule de la covariance,

$$
\begin{aligned}
\operatorname{cov}(X_k,X_{k+1})
&=p_n^8-p_n^{10}\\
&=\boxed{p_n^8(1-p_n^2)}.
\end{aligned}
$$

Cette covariance est strictement positive car $0<p_n<1$. Les variables $X_k$ et $X_{k+1}$ **ne sont donc pas indépendantes**.

### Q25

> [!INDICATION]
> Comparer les indices de ligne et de colonne des cases des deux croix, y compris lorsque $j=i+2$.

#### Solution

Supposons $2\le i<j-1$ et $j\le n-1$. Dans la croix d’indice $i$, les indices de ligne et de colonne sont tous deux au plus $i+1<j$. Dans celle d’indice $j$, au moins un de ces indices vaut $j$. Les deux croix imposent donc dix coefficients distincts. Par indépendance des coefficients et d’après Q20,

$$
\begin{aligned}
\mathbb P(X_i=1,X_j=1)&=p_n^{10}\\
&=\mathbb P(X_i=1)\mathbb P(X_j=1).
\end{aligned}
$$

Cette égalité suffit pour deux indicatrices, car les autres cas s’en déduisent par passage aux complémentaires. Ainsi **$X_i$ et $X_j$ sont indépendantes**. Cet argument couvre aussi le cas $j=n-1$ utile en Q27.

### Q26

> [!INDICATION]
> Sur l’événement $\{X=0\}$, calculer la distance de $X$ à son espérance.

#### Solution

La variable $X$ est bornée et admet donc un moment d’ordre deux fini. Pour tout $\varepsilon>0$, l’inégalité de Bienaymé-Tchebychev donne

$$
\mathbb{P}\bigl(|X - \mathbb{E}(X)| \ge \varepsilon\bigr) \le \frac{\mathbb{V}(X)}{\varepsilon^2}
$$

D’après Q21, $\mathbb E(X)>0$. Lorsque $X=0$, on a $|X-\mathbb E(X)|=\mathbb E(X)$. En prenant $\varepsilon=\mathbb E(X)$, on obtient

$$
\boxed{\mathbb P(X=0)\le\frac{\mathbb V(X)}{(\mathbb E(X))^2}}.
$$

> [!PIEGE]
> Une grande valeur de $X$ peut aussi donner un écart au moins égal à l’espérance. Seule l’inclusion de l’événement $\{X=0\}$ dans l’événement d’écart est utilisée.

### Q27

> [!INDICATION]
> Dans la formule de la variance donnée par l’énoncé, classer les paires d’indices selon la distance entre leurs centres.

> [!INDICATION]
> Comparer chaque variance et chaque covariance non nulle à l’espérance d’une indicatrice. Utiliser ensuite Q26.

#### Solution

Chaque $X_k$ suit une loi de Bernoulli de paramètre $p_n^5$. Parmi les paires $i<j$, seules les $n-3$ paires consécutives ont une covariance non nulle, d’après Q24 et Q25. La formule admise donne

$$
\begin{aligned}
\mathbb V(X)
&=(n-2)p_n^5(1-p_n^5)+2(n-3)p_n^8(1-p_n^2)\\
&\le(n-2)p_n^5+2(n-3)p_n^5\\
&\le 3\mathbb E(X),
\end{aligned}
$$

car $p_n^8\le p_n^5$. Par hypothèse $p_n\sqrt[5]{n}\to+\infty$, donc

$$
\mathbb E(X)=\left(1-\frac2n\right)\bigl(p_n\sqrt[5]{n}\bigr)^5
\longrightarrow +\infty.
$$

Q26 donne $0\le\mathbb P(X=0)\le 3/\mathbb E(X)$. Par encadrement puis passage à l’événement complémentaire,

$$
\boxed{\begin{aligned}
\lim_{n\to+\infty}\mathbb P(X=0)&=0,\\
\lim_{n\to+\infty}\mathbb P(M\in\mathcal C_n)&=1.
\end{aligned}}
$$

> [!METHODE]
> Une espérance qui tend vers l’infini ne garantit pas, à elle seule, la présence d’une croix avec une probabilité qui tend vers $1$. Ici, la variance est au plus proportionnelle à l’espérance, ce qui permet de contrôler la probabilité de n’observer aucune croix.

### Q28

> [!INDICATION]
> Écrire la quantité commune aux hypothèses de Q23 et Q27 sous la forme d’un quotient de numérateur $p_n$.

#### Solution

Pour $n\ge 5$, prenons

$$
\boxed{t_n=n^{-1/5}}.
$$

Alors $p_n/t_n=p_n\sqrt[5]{n}$. Lorsque ce quotient tend vers $0$, la probabilité d’au moins une croix tend vers $0$ par Q23. Lorsqu’il tend vers $+\infty$, cette probabilité tend vers $1$ par Q27. La suite proposée est donc une fonction de seuil.

## Bilan

- **Encadrer une erreur.** Dans l’exercice 1, la somme partielle à $n+1$ termes donne une approximation de $\ln 2$ à $1/(n+2)$ près. C’est le contrôle du reste qui autorise la conclusion.
- **Choisir l’événement adapté.** Dans l’exercice 2, le maximum se traite par sa fonction de répartition et le minimum par la probabilité de dépasser un seuil. Pour deux observations, leur somme est inchangée par le classement.
- **Compter les vecteurs d’une base.** Pour la matrice croix, le noyau fournit déjà $n-2$ vecteurs propres indépendants. Il reste à en trouver deux et à vérifier la liberté de la famille complète.
- **Repérer les dépendances.** Pour calculer l’espérance d’une somme d’indicatrices, il suffit de connaître leurs probabilités. Pour la variance, il faut aussi repérer les paires de croix qui partagent des cases. C’est ce décompte qui permet de conclure au-dessus du seuil.
