# X P prime — Deuxième composition de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c46679a284c399d55d97608ff4e3376d92b66496#diff-1f4d9e6c665445846721ba15bcf4794a0e4e41c7ee69a7bb8f8ba8e4cd31dfa1) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle part d’un résultat optimal sur les polynômes trigonométriques, puis s’en sert pour contrôler la dérivation des polynômes usuels et celle des fonctions bornées sur $\mathbb R$.

- La **partie I** utilise les formules d’Euler, le théorème des valeurs intermédiaires et le théorème de Rolle. En I.3, repérez quels zéros restent distincts quand on les ramène sur une même période.
- La **partie II** introduit les polynômes de Tchebychev et l’interpolation de Lagrange. Les calculs de II.1 et II.2 établissent les deux estimations qui permettent de traiter II.3 b) de part et d’autre des racines extrêmes.
- La **partie III** mobilise l’inégalité de Taylor-Lagrange, la dérivation d’une fonction composée et l’estimation de Stirling rappelée dans le sujet. Le changement d’échelle en III.2 donne les exposants des normes.

I.1, I.2, II.1 a) et III.1 a) sont des points d’entrée courts. Si le comptage de I.3 ou l’estimation de II.3 b) vous retient, avancez en admettant provisoirement le résultat demandé, puis revenez à sa preuve.

## Partie I

On note $\mathcal T_n$ l’espace des polynômes trigonométriques d’ordre au plus $n$ et $\|f\|$ la norme uniforme sur $\mathbb R$.

Rolle s’applique entre deux zéros si la fonction est continue sur le segment et dérivable à l’intérieur. Sur une période, il faut aussi considérer le segment qui joint le dernier zéro au premier translaté d’un tour. L’intervalle semi-ouvert fournit ensuite un représentant par classe modulo $2\pi$.

### Q1

> [!INDICATION]
> Transformer les sinus et les cosinus en exponentielles complexes.

> [!INDICATION]
> Choisir une puissance de $e^{ix}$ qui élimine les exposants négatifs, puis vérifier quand deux réels de l’intervalle peuvent avoir la même exponentielle.

#### Solution

Par les formules d’Euler, il existe des coefficients complexes $c_j$ tels que

$$
f(x)=\sum_{j=-n}^{n}c_j e^{ijx}.
$$

Le polynôme $P(z)=\sum_{j=-n}^{n}c_j z^{j+n}$ est de degré au plus $2n$ et vérifie

$$
P(e^{ix})=e^{inx}f(x).
$$

Les $2n+1$ zéros donnés dans $[\alpha,\alpha+2\pi[$ fournissent autant de racines distinctes de $P$, puisque l’exponentielle $x\mapsto e^{ix}$ est injective sur cet intervalle. Ainsi $P=0$ et **$f$ est identiquement nulle**.

> [!PIEGE]
> Les fréquences de $f$ vont de $-n$ à $n$ dans la représentation complexe. Le polynôme obtenu après multiplication a donc un degré majoré par $2n$. Avec un intervalle fermé de longueur $2\pi$, les deux bornes représenteraient le même point du cercle.

### Q2

> [!INDICATION]
> Calculer séparément les deux normes en regardant quelles valeurs l’argument de la sinusoïde peut prendre.

#### Solution

Pour $s(x)=a\sin(nx+b)$ et $n\geq 1$, l’argument parcourt $\mathbb R$. On a donc $\|s\|=|a|$. En dérivant, $s'(x)=na\cos(nx+b)$, d’où

$$
\boxed{\|s'\|=n\|s\|}.
$$

### Q3

> [!INDICATION]
> Évaluer $h$ aux points où le sinus de comparaison prend successivement ses valeurs extrêmes. Utiliser I.1 après le théorème des valeurs intermédiaires.

> [!INDICATION]
> Pour appliquer Rolle, ajouter à la liste des zéros de $h$ le premier zéro translaté de $2\pi$. Ramener les points obtenus dans une période et examiner les deux bornes du segment de b).

> [!INDICATION]
> Exploiter le fait que $g'$ atteint son maximum en $u$. Après une nouvelle application de Rolle, utiliser I.1 sur la dérivée convenable et revenir à la définition de $h$.

#### Solution

**a)** Supposons $g'(u)=\|g'\|>n\|g\|$ et posons $A=\|g'\|/n$. On reprend la fonction de l’énoncé

$$
h(x)=A\sin\bigl(n(x-u)\bigr)-g(x).
$$

Pour $0\leq j\leq 2n$, posons $t_j=u+\pi/(2n)+j\pi/n$. On a

$$
h(t_j)=(-1)^j A-g(t_j).
$$

Puisque $A>\|g\|$, le signe de $h(t_j)$ est $(-1)^j$. Chaque intervalle $]t_j,t_{j+1}[$ contient donc au moins un zéro de $h$. Comme $h\in\mathcal T_n$ et $h(t_0)>0$, la question I.1 exclut tout autre zéro dans $[t_0,t_0+2\pi[$. Sur chacun des deux côtés du zéro unique, la continuité et l’absence d’autre zéro imposent un signe constant. Ces signes sont ceux des extrémités, donc ils sont opposés. **Il y a exactement $2n$ changements de signe sur l’intervalle demandé.**

**b)** On dérive la définition de $h$ en $u$.

$$
h'(u)=\|g'\|-g'(u).
$$

Ainsi $h'(u)=0$ et, par périodicité, $h'(u+2\pi)=0$. Comme $h$ est $2\pi$-périodique et, d'après a), n'a que $2n$ zéros dans $[t_0,t_0+2\pi[$, chaque classe modulo $2\pi$ de ses zéros a un représentant unique dans $[u,u+2\pi[$ : cet intervalle en contient donc exactement $2n$. Numérotons-les $r_1<\cdots<r_{2n}$ et posons $r_{2n+1}=r_1+2\pi$. Rolle fournit un zéro de $h'$ dans chaque $]r_j,r_{j+1}[$. Ces $2n$ zéros sont distincts modulo $2\pi$, car ils appartiennent à $]r_1,r_1+2\pi[$. Par périodicité, ils donnent $2n$ zéros distincts dans $[u,u+2\pi[$. Le passage de $]r_1,r_1+2\pi[$ à cet intervalle change éventuellement les représentants, tout en conservant leur distinction modulo la période. En ajoutant $u+2\pi$, on obtient **au moins $2n+1$ zéros dans $[u,u+2\pi]$**.

**c)** Comme $g'$ atteint son maximum en $u$, on a $g''(u)=0$. Le sinus intervenant dans $h$ s’annule en $u$, donc

$$
h''(u)=-g''(u).
$$

Ainsi $h''(u)=0$. Entre $2n+1$ zéros ordonnés de $h'$ dans $[u,u+2\pi]$, Rolle donne $2n$ zéros distincts de $h''$ dans $]u,u+2\pi[$. Avec $u$ cela fait $2n+1$ zéros distincts dans $[u,u+2\pi[$. La question I.1 appliquée à $h''\in\mathcal T_n$ donne $h''=0$. Puisque $h'(u)=0$, la fonction $h$ est constante, de valeur $-g(u)$. Par conséquent

$$
\boxed{g(x)=\frac{\|g'\|}{n}\sin\bigl(n(x-u)\bigr)+g(u)}.
$$

**d)** Le sinus prend les valeurs $1$ et $-1$. Les valeurs extrêmes de $g$ sont donc $g(u)+A$ et $g(u)-A$. En prenant le plus grand des deux modules, on obtient

$$
\|g\|=A+|g(u)|.
$$

Cela contredit $A>\|g\|$. **Les hypothèses sur $g$ sont incompatibles.**

> [!METHODE]
> Compter d’abord les zéros de $h'$ modulo la période, puis ajouter la borne terminale, qui est un zéro connu. Lors de l’application suivante de Rolle, les zéros obtenus dans les intervalles ouverts sont tous strictement intérieurs. On peut alors ajouter $u$ à cette seconde liste.

### Q4

> [!INDICATION]
> Choisir un point où $|f'|$ atteint sa norme et ajuster le signe de la fonction avant d’utiliser I.3.

> [!INDICATION]
> Vérifier que la dérivation conserve l’espace. Pour l’égalité, repartir d’une sinusoïde étudiée en I.2.

#### Solution

Pour $f\in\mathcal T_n$, la fonction continue $|f'|$ atteint sa norme sur une période. Si $\|f'\|>n\|f\|$, en choisissant $g=f$ ou $g=-f$ selon le signe de $f'$ au point d’atteinte, on vérifie les hypothèses de I.3. Cette contradiction donne $\|f'\|\leq n\|f\|$. Les dérivées successives restent dans $\mathcal T_n$, d’où par récurrence, pour tout entier $k\geq 0$,

$$
\boxed{\|f^{(k)}\|\leq n^k\|f\|}.
$$

Pour $f(x)=\sin(nx)$, la dérivée d’ordre $k$ est $n^k\sin(nx+k\pi/2)$ et sa norme vaut $n^k$. **L’égalité est atteinte pour tout $k$**, et pour toute fonction si $k=0$.

> [!METHODE]
> Pour itérer une estimation de dérivée, vérifier que la fonction dérivée satisfait encore les hypothèses. Ici le degré trigonométrique reste majoré par $n$, ce qui explique l’apparition de la même constante à chaque étape.

## Partie II

On note $\mathcal P_n$ l’espace des polynômes de degré au plus $n$. La quantité $N(P)$ est le maximum de $|P|$ sur $[-1,1]$ et $N'(P)$ est le plus grand module de ses coefficients.

Un polynôme de degré au plus $n-1$ est déterminé par ses valeurs en $n$ points distincts. L’interpolation de Lagrange réalise cette reconstruction en associant à chaque point un polynôme qui y vaut $1$ et s’annule aux autres. Ici, ces points seront les racines de $C$.

### Q1

> [!INDICATION]
> Exprimer $\cos((m+1)t)$ à partir de $\cos(mt)$, $\cos((m-1)t)$ et $\cos t$.

> [!INDICATION]
> Pour les sinus, utiliser l’addition et une récurrence. Pour la dérivée, travailler d’abord avec $x=\cos t$ à l’intérieur de l’intervalle, puis examiner la limite lorsque $t$ tend vers zéro.

#### Solution

**a)** Définissons les polynômes $T_0(X)=1$ et $T_1(X)=X$, puis, pour $m\geq 1$,

$$
T_{m+1}(X)=2XT_m(X)-T_{m-1}(X).
$$

La formule d’addition pour le cosinus donne par récurrence $T_m(\cos t)=\cos(mt)$. Chaque $T_m$ est de degré $m$, car le premier terme de la récurrence est de degré $m+1$ et le second de degré $m-1$. En prenant $t=\arccos x$, on obtient $C=T_n$ sur $[-1,1]$. Comme $|C(x)|\leq 1$ et $C(1)=1$,

$$
\boxed{N(C)=1}.
$$

**b)** Pour tout réel $t$, la formule d’addition donne

$$
|\sin((m+1)t)|\leq|\sin(mt)|+|\sin t|.
$$

Par récurrence à partir de $m=0$, on a $|\sin(nt)|\leq n|\sin t|$. Pour $0<t<\pi$, en dérivant $C(\cos t)=\cos(nt)$, on trouve

$$
C'(\cos t)=n\frac{\sin(nt)}{\sin t}.
$$

Ainsi $|C'(x)|\leq n^2$ sur $]-1,1[$, puis sur $[-1,1]$ par continuité. Si $n\geq 1$, le quotient des sinus tend vers $n$ lorsque $t$ tend vers zéro, donc $C'(1)=n^2$. Pour $n=0$, $C$ est constante. Dans tous les cas,

$$
\boxed{N(C')=n^2}.
$$

> [!PIEGE]
> La division par $\sin t$ se fait sur $]0,\pi[$. Pour calculer la norme de $C'$ sur le segment fermé, on complète le calcul par la continuité de la dérivée aux bornes. Le passage à la limite en $1$ fournit aussi un point où la borne est atteinte.

### Q2

> [!INDICATION]
> Écrire les zéros du cosinus lorsque son argument est dans $[0,n\pi]$, puis les convertir en abscisses.

> [!INDICATION]
> Sur le segment qui joint les racines extrêmes, repérer où le poids est minimal. Utiliser ensuite les deux formules de II.1 b) aux angles des racines.

#### Solution

Pour $n\geq 1$, les $n$ racines de $C$ sont, dans l’ordre décroissant,

$$
x_i=\cos\left(\frac{(2i-1)\pi}{2n}\right).
$$

En effet, les $n$ angles correspondants sont les zéros de $t\mapsto\cos(nt)$ sur $]0,\pi[$.

**a)** Les extrémités du segment sont opposées et $x_1=\cos(\pi/(2n))\geq 0$. Pour $x\in[x_n,x_1]$, on en déduit

$$
\sqrt{1-x^2}\geq\sin\left(\frac{\pi}{2n}\right).
$$

En appliquant l’inégalité de II.1 b) à $\pi/(2n)$, on obtient $1\leq n\sin(\pi/(2n))$. Par conséquent **$n\sqrt{1-x^2}\geq 1$ sur $[x_n,x_1]$**.

**b)** Pour $t_i=(2i-1)\pi/(2n)$, on a $|\sin(nt_i)|=1$ et $\sin t_i=\sqrt{1-x_i^2}>0$. La formule de II.1 b) donne

$$
\boxed{|C'(x_i)|=\frac{n}{\sqrt{1-x_i^2}}}.
$$

> [!METHODE]
> Pour minorer le poids sur $[x_n,x_1]$, il suffit de majorer $|x|$ par $x_1$. La symétrie des deux racines extrêmes évite de chercher un minimum par dérivation.

### Q3

> [!INDICATION]
> Pour chaque $i$, diviser $C$ par son facteur $X-x_i$, puis normaliser le quotient par sa valeur en $x_i$.

> [!INDICATION]
> Entre les racines extrêmes, utiliser directement le poids. À l’extérieur, comparer les signes des dénominateurs et dériver la factorisation de $C$ pour regrouper les termes.

#### Solution

On pose $M(Q)=\sup_{x\in[-1,1]}|Q(x)|\sqrt{1-x^2}$, avec $Q\in\mathcal P_{n-1}$ et $n\geq 1$.

**a)** Pour chaque $i$, le quotient $C(X)/(X-x_i)$ est un polynôme de degré $n-1$ dont la valeur en $x_i$ est $C'(x_i)$. Divisé par $C'(x_i)$, il vaut $1$ en $x_i$ et $0$ aux autres racines de $C$. Il en résulte que, pour $C(x)\ne 0$,

$$
\boxed{Q(x)=\sum_{i=1}^{n}Q(x_i)\frac{C(x)}{(x-x_i)C'(x_i)}}.
$$

En effet, les deux membres, en prolongeant les quotients par leurs valeurs polynomiales, sont de degré au plus $n-1$ et coïncident en $n$ points distincts.

**b)** Pour $x\in[x_n,x_1]$, II.2 a) donne directement

$$
|Q(x)|\leq nM(Q).
$$

Pour $x\in[-1,1]\setminus[x_n,x_1]$, tous les $x-x_i$ ont le même signe. En dérivant la factorisation de $C$, on obtient

$$
C'(x)=\sum_{i=1}^{n}\frac{C(x)}{x-x_i}.
$$

Les termes de cette somme sont de même signe, donc la somme de leurs modules vaut $|C'(x)|$. En outre, II.2 b) et la définition de $M$ donnent

$$
\frac{|Q(x_i)|}{|C'(x_i)|}\leq \frac{M(Q)}{n}.
$$

En appliquant la formule d’interpolation, il vient

$$
|Q(x)|\leq\frac{M(Q)}{n}|C'(x)|.
$$

Comme $N(C')=n^2$, la même borne $nM(Q)$ vaut à l’extérieur du segment. Ainsi

$$
\boxed{N(Q)\leq nM(Q)}.
$$

> [!PIEGE]
> Entre deux racines, certains $x-x_i$ sont positifs et d’autres négatifs. C’est la raison du découpage du segment. La somme des modules se regroupe à l’extérieur, tandis qu’à l’intérieur la minoration du poids suffit.

### Q4

> [!INDICATION]
> Vérifier que $t\mapsto P(\cos t)$ relève de la partie I, puis dériver cette composée.

> [!INDICATION]
> Appliquer II.3 b) à $P'$ et tenir compte de la diminution du degré lors de l’itération. Pour les coefficients, évaluer les dérivées successives en zéro.

#### Solution

**a)** Supposons $n\geq 1$. Les polynômes $T_0,\ldots,T_n$ de II.1 forment une base de $\mathcal P_n$ par leurs degrés distincts. Comme $T_j(\cos t)=\cos(jt)$, la fonction $F(t)=P(\cos t)$ appartient à $\mathcal T_n$. Le cosinus parcourt tout $[-1,1]$, donc $\|F\|=N(P)$. La dérivation de la composée donne

$$
F'(t)=-\sin t\,P'(\cos t).
$$

Ainsi, pour $0<t<\pi$, la valeur de $|F'(t)|$ est précisément le module de $P'$ multiplié par le poids de II.3. La question I.4 donne $|F'(t)|\leq nN(P)$. Pour $x\in]-1,1[$, on prend $t=\arccos x$ pour obtenir

$$
\boxed{|P'(x)|\leq nN(P)(1-x^2)^{-1/2}}.
$$

Pour $n=0$, la dérivée de $P$ est nulle, ce qui donne également cette inégalité.

**b)** Si $n=0$, seul $k=0$ est à considérer et la borne demandée est une égalité. Pour $n\geq 1$, la question a) entraîne $M(P')\leq nN(P)$, le poids étant nul aux extrémités. Comme $P'\in\mathcal P_{n-1}$, II.3 b) donne

$$
N(P')\leq n^2N(P).
$$

Itérons cette borne avec les degrés majorants $n,n-1,\ldots,n-k+1$. Pour $0\leq k\leq n$, y compris $k=0$ avec un produit vide, on obtient

$$
\boxed{N(P^{(k)})\leq\left(\frac{n!}{(n-k)!}\right)^2N(P)}.
$$

**c)** Pour $P(X)=\sum_{j=0}^n a_j X^j$, l’inégalité triangulaire sur $[-1,1]$ donne $N(P)\leq(n+1)N'(P)$. Réciproquement, $a_j=P^{(j)}(0)/j!$, donc la question b) donne

$$
|a_j|\leq\frac{1}{j!}\left(\frac{n!}{(n-j)!}\right)^2 N(P).
$$

Chaque facteur devant $N(P)$ est au plus $(n!)^2$. Les deux quantités sont bien des normes. En particulier, $N(P)=0$ force le polynôme à s’annuler sur tout un intervalle. Pour $P\ne 0$,

$$
\boxed{\frac{1}{n+1}\leq\frac{N'(P)}{N(P)}}
$$

$$
\boxed{\frac{N'(P)}{N(P)}\leq (n!)^2}.
$$

> [!METHODE]
> À chaque dérivation, le degré majorant baisse d’une unité. Conserver le même degré $n$ serait possible pour obtenir une borne plus faible. L’itération avec des degrés décroissants donne le quotient de factorielles demandé.

## Partie III

Soit $f$ une fonction $n$ fois dérivable sur $\mathbb R$, avec $n\geq 1$. On pose $A=\|f\|$ et $B=\|f^{(n)}\|$, finis par hypothèse.

L’inégalité de Taylor-Lagrange contrôle le reste par la borne de la dérivée d’ordre $n$ sur le segment entre les deux points. Le reste est donc estimable dès le départ, même si les normes des dérivées d’ordre intermédiaire restent à établir.

### Q1

> [!INDICATION]
> Reconnaître en $P_x(y)$ les premiers termes du développement de $f(x+y)$ autour de $x$.

> [!INDICATION]
> Identifier chaque dérivée intermédiaire de $f$ en $x$ à une dérivée de $P_x$ en zéro, puis utiliser II.4 b) avec un degré majorant adapté à la constante demandée.

#### Solution

**a)** Pour $x\in\mathbb R$, posons

$$
P_x(y)=\sum_{j=0}^{n-1}\frac{f^{(j)}(x)}{j!}y^j.
$$

L’inégalité de Taylor-Lagrange entre $x$ et $x+y$ donne

$$
|f(x+y)-P_x(y)|\leq\frac{B}{n!}|y|^n.
$$

Pour $|y|\leq 1$, on en déduit $|P_x(y)|\leq A+B/n!$. Ainsi, uniformément en $x$,

$$
\boxed{N(P_x)\leq A+\frac{B}{n!}}.
$$

**b)** Pour $0<k<n$, seuls les termes de degré au moins $k$ de $P_x$ subsistent après $k$ dérivations en $y$. À $y=0$, seul celui de degré $k$ contribue, avec un facteur $k!$ qui compense son dénominateur. Ainsi $P_x^{(k)}(0)=f^{(k)}(x)$. La borne de II.4 b), appliquée à $P_x$ considéré comme élément de $\mathcal P_n$, majore $|f^{(k)}(x)|$ par $\bigl(n!/(n-k)!\bigr)^2 N(P_x)$. Cette borne est uniforme en $x$, d’où

$$
\boxed{\|f^{(k)}\|\leq\left(\frac{n!}{(n-k)!}\right)^2\left(A+\frac{B}{n!}\right)}.
$$

> [!PIEGE]
> La dérivabilité $n$ fois suffit pour l’inégalité de Taylor-Lagrange. La preuve utilise la continuité des dérivées d’ordre inférieur à $n$ sur le segment et la dérivabilité nécessaire aux applications de Rolle dans son intérieur.

### Q2

> [!INDICATION]
> Écrire la nouvelle majoration avec $\varphi(x)=f(\lambda x)$ et identifier les puissances de $\lambda$ après division.

> [!INDICATION]
> Pour les deux normes non nulles, choisir l’échelle qui donne le même poids aux deux contributions. Examiner aussi la borne à échelle variable lorsque la norme de la dérivée d’ordre $n$ est nulle.

#### Solution

Soit $0<k<n$. Pour $\lambda>0$ et $\varphi(x)=f(\lambda x)$, on a $\|\varphi^{(j)}\|=\lambda^j\|f^{(j)}\|$ pour $0\leq j\leq n$. La borne de III.1 b), appliquée à $\varphi$ et divisée par $\lambda^k$, donne

$$
\|f^{(k)}\|\leq\left(\frac{n!}{(n-k)!}\right)^2\left(A\lambda^{-k}+\frac{B}{n!}\lambda^{n-k}\right).
$$

Si $A=0$, alors $f=0$. Si $B=0$, on fait tendre $\lambda$ vers $+\infty$ pour obtenir $\|f^{(k)}\|=0$. Si $A,B>0$, on choisit $\lambda=(n!A/B)^{1/n}$. Les deux termes de la parenthèse valent alors chacun $A^{1-k/n}(B/n!)^{k/n}$. Dans tous les cas,

$$
\boxed{\|f^{(k)}\|\leq 2\frac{(n!)^{2-k/n}}{[(n-k)!]^2}A^{1-k/n}B^{k/n}}.
$$

> [!METHODE]
> Mettre les deux termes à égalité fournit la constante $2$ demandée. Le calcul repose sur la loi d’échelle de chaque norme. Sous la dilatation, le membre de gauche et le produit final de normes sont tous deux multipliés par $\lambda^k$.

### Q3

> [!INDICATION]
> Insérer la borne $n^n\|f\|$ dans III.2, puis ramener la comparaison à un quotient de constantes.

> [!INDICATION]
> Dans le logarithme du quotient, écrire $n!/(n-k)!$ comme un produit de $k$ facteurs et réserver la formule rappelée au terme qui contient $\ln(n!)$.

#### Solution

Pour $f\in\mathcal T_{n_0}$ et $n\geq n_0$, on a $f\in\mathcal T_n$. On fixe $k\geq 1$ et on prend $n>k$. En reportant $\|f^{(n)}\|\leq n^n A$ dans III.2, il vient

$$
\|f^{(k)}\|\leq 2\frac{(n!)^{2-k/n}}{[(n-k)!]^2}n^k A.
$$

La borne directe de I.4 à indice $n$ est $n^k A$. Pour $A>0$, le quotient de la nouvelle borne par la borne directe est

$$
R_{n,k}=2\left(\frac{n!}{(n-k)!}\right)^2(n!)^{-k/n}.
$$

La moyenne des $k$ derniers termes de la suite croissante $(\ln j)_{j=1}^n$ est au moins sa moyenne globale. Ainsi $\ln(n!/(n-k)!)\geq (k/n)\ln(n!)$, ce qui donne $R_{n,k}\geq 2$.

On a

$$
\ln R_{n,k}=\ln 2+2\sum_{j=0}^{k-1}\ln(n-j)-\frac{k}{n}\ln(n!).
$$

À $k$ fixé, la somme vaut $k\ln n+O_k(1/n)$. La formule rappelée dans le sujet donne

$$
\frac{\ln(n!)}{n}=\ln n-1+O\left(\frac{\ln n}{n}\right).
$$

Il en résulte que $\ln R_{n,k}=k\ln n+k+\ln 2+O_k(\ln n/n)$, et donc

$$
\boxed{\ln R_{n,k}\underset{n\to\infty}{\sim} k\ln n}.
$$

Si l’on applique directement I.4 à l’ordre initial $n_0$, la borne plus fine est $n_0^k A$. Le quotient devient $R_{n,k}(n/n_0)^k$, dont le logarithme est équivalent à $2k\ln n$ pour $n_0$ et $k$ fixés.

> [!METHODE]
> Même lorsque $k$ peut varier entre $1$ et $n-1$, l’équivalent au même degré reste valable. La somme des $k$ plus grands logarithmes de $1$ à $n$ est comprise entre $k\ln(n!)/n$ et $k\ln n$. Elle vaut donc $k\ln n+O(k)$ avec une constante indépendante de $k$. Dans l’expression de $\ln R_{n,k}$, on obtient ainsi une erreur relative d’ordre $1/\ln n$.

## Bilan

- **Compter des zéros sur une période.** I.1 et I.3 combinent un changement de variable complexe, qui borne le nombre de zéros, avec Rolle, qui en produit. Pour réviser la méthode, refaites le comptage en décalant l’origine de la période et en indiquant la place de chaque borne.
- **Passer d’une norme pondérée à une norme uniforme.** II.2 et II.3 montrent comment faire coïncider le poids de l’estimation avec les valeurs de $|C'|$ aux nœuds d’interpolation. II.4 réutilise la même idée après la substitution $x=\cos t$, qui fait apparaître ce poids par dérivation.
- **Déduire une borne homogène par dilatation.** III.1 contrôle les coefficients d’un développement de Taylor avec un reste uniforme en son centre. III.2 fait varier l’échelle de ce développement. Pour contrôler les exposants de la borne, comparez les puissances sous $x\mapsto\lambda x$.

III.3 montre le coût du passage par l’inégalité générale lorsqu’on connaît déjà l’ordre trigonométrique de $f$. Pour comparer les deux méthodes, fixez le même indice de degré dans les deux bornes ou indiquez explicitement que la borne directe est calculée au degré initial $n_0$.
