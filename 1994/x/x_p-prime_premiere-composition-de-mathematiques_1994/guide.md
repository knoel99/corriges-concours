# X P prime — Première composition de mathématiques 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures porte sur l’espace $F_N$ des fonctions de classe $C^{N+1}(\mathbb R,\mathbb C)$, bornées ainsi que leurs dérivées jusqu’à l’ordre $N+1$. On cherche deux constantes strictement positives, indépendantes de $\varphi\in F_N$, vérifiant

$$
\|\varphi'\|_\infty\le C_1\|\varphi\|_\infty+C_2\|\varphi^{(N+1)}\|_\infty.
$$

La notation $\|\cdot\|_\infty$ désigne la norme uniforme. La partie I traite $N=1$ par la formule de Taylor. Les parties II et III étudient les déterminants et les polynômes caractéristiques nécessaires au cas $N=3$. La partie IV construit une fonction polynomiale par morceaux à décroissance géométrique et l’exploite par intégrations par parties.

Sur les quatorze questions, Q1 est indépendante et Q2, Q3, Q5 et Q7 reposent sur des calculs courts. Gardez du temps pour Q10–Q14, où il faut traduire les raccords en relations matricielles et contrôler les termes de bord d’une intégrale impropre.

## Partie I

**Rappel de cours.** La formule de Taylor à reste intégral pondère la dérivée seconde entre le point de départ et le point d’arrivée par la distance au point d’arrivée.

### Q1

> [!INDICATION]
> Écrire les formules de Taylor à reste intégral en un point $a$ dans les deux directions. Choisir un pas positif indépendant de $a$ et chercher une combinaison qui élimine $\varphi(a)$.

#### Solution

Soient $\varphi\in F_1$, $a\in\mathbb R$ et $h>0$. La formule de Taylor à reste intégral donne

$$
\varphi(a+h)=\varphi(a)+h\varphi'(a)+\int_0^h(h-t)\varphi''(a+t)\,\mathrm dt.
$$

En l’appliquant à $t\mapsto\varphi(a-t)$, on obtient également

$$
\varphi(a-h)=\varphi(a)-h\varphi'(a)+\int_0^h(h-t)\varphi''(a-t)\,\mathrm dt.
$$

Taylor s’applique aux parties réelle et imaginaire. En soustrayant les deux égalités, on isole

$$
2h\varphi'(a)=\varphi(a+h)-\varphi(a-h)-\int_0^h(h-t)\bigl(\varphi''(a+t)-\varphi''(a-t)\bigr)\,\mathrm dt.
$$

On borne les différences par deux fois les normes uniformes correspondantes. L’intégrale du poids $h-t$ sur $[0,h]$ vaut $h^2/2$, donc

$$
2h|\varphi'(a)|\le 2\|\varphi\|_\infty+h^2\|\varphi''\|_\infty.
$$

Après division par $2h$ et passage au supremum en $a$, il vient

$$
\boxed{\|\varphi'\|_\infty\le \frac1h\|\varphi\|_\infty+\frac h2\|\varphi''\|_\infty.}
$$

On peut prendre $h=1$, d’où $C_1=1$ et $C_2=1/2$.

## Partie II

Une similitude par une matrice diagonale permet d’isoler les facteurs en $x$ et simplifie le calcul du polynôme caractéristique.

### Q2

> [!INDICATION]
> Une multiplication à gauche par une matrice diagonale agit sur les lignes. Une multiplication à droite agit sur les colonnes. Relever les deux facteurs au coefficient d’indices $i,j$.

#### Solution

Fixons $x\ne 0$. La multiplication par $X(x)$ à droite multiplie la colonne $j$ par $x^j$. Son inverse, appliqué à gauche, multiplie la ligne $i$ par $x^{-i}$. Ainsi

$$
\bigl(xX(x)^{-1}AX(x)\bigr)_{i,j}=x\,x^{-i}a_{i,j}x^j.
$$

L’exposant total correspond à celui de $T(x)$, d’où

$$
\boxed{T(x)=xX(x)^{-1}AX(x).}
$$

La similitude conserve le déterminant. Le facteur scalaire $x$ intervient une fois par colonne, d’où

$$
\boxed{\det T(x)=x^N\det A.}
$$

La matrice $T(x)$ est donc inversible.

### Q3

> [!INDICATION]
> Retrouver le produit des racines à partir du terme constant du polynôme caractéristique, puis utiliser la multiplicativité du déterminant.

#### Solution

Notons $M=T(x)^{-1}T(y)$ et $\lambda_1,\ldots,\lambda_N$ les racines de son polynôme caractéristique unitaire $\chi_M$, comptées avec multiplicité. En évaluant sa forme factorisée en zéro, on obtient

$$
\chi_M(0)=(-1)^N\prod_{i=1}^{N}\lambda_i.
$$

Sa définition donne également $\chi_M(0)=\det(-M)$. Le produit des racines vaut donc $\det M$. Or

$$
\det M=\frac{\det T(y)}{\det T(x)}.
$$

Dans ce quotient, Q2 permet de simplifier le facteur $\det A$. Ainsi

$$
\boxed{\prod_{i=1}^{N}\lambda_i=\left(\frac yx\right)^N.}
$$

> [!METHODE]
> Le terme constant d’un polynôme caractéristique donne le produit des valeurs propres avec multiplicité. Cette lecture ne demande aucune hypothèse de diagonalisabilité.

### Q4

> [!INDICATION]
> Comparer les coefficients diagonaux de $X(-x)$ à ceux de $X(x)$ et repérer la matrice de signes du sujet.

> [!INDICATION]
> Remplacer les deux matrices $T$ par leur expression de Q2. Regrouper les facteurs en $X(x)$ aux extrémités du produit.

#### Solution

La définition de $J_N$ donne

$$
X(-x)=J_NX(x).
$$

La diagonale de $J_N$ est formée de signes, donc $J_N^{-1}=J_N$. D’après Q2,

$$
T(-x)=-xX(x)^{-1}J_N^{-1}AJ_NX(x).
$$

En inversant cette expression, on obtient

$$
T(-x)^{-1}=-\frac1xX(x)^{-1}J_N^{-1}A^{-1}J_NX(x).
$$

On multiplie par $T(x)$ et on simplifie les facteurs adjacents en $X(x)$.

$$
T(-x)^{-1}T(x)=-X(x)^{-1}J_N^{-1}A^{-1}J_NAX(x).
$$

La conjugaison par $X(x)$ laisse $\lambda I_N$ invariant. Par conséquent, pour tout $\lambda\in\mathbb C$,

$$
\boxed{\det\bigl(\lambda I_N-T(-x)^{-1}T(x)\bigr)=\det\bigl(\lambda I_N+J_N^{-1}A^{-1}J_NA\bigr).}
$$

> [!METHODE]
> Lorsque toute la dépendance en un paramètre apparaît sous la forme $S^{-1}MS$, elle disparaît du polynôme caractéristique. La partie IV exploitera cette propriété pour passer du pas $1$ au pas $1/2$.

## Partie III

Les colonnes de $A_N$ rassemblent des dérivées de monômes évaluées en $1$. Un choix de base simplifie le déterminant, puis une symétrie réduit le calcul du polynôme caractéristique.

### Q5

> [!INDICATION]
> Écrire les matrices pour les deux petites dimensions. En dimension trois, développer le déterminant selon la colonne qui comporte un zéro.

#### Solution

La définition donne

$$
A_2=\begin{pmatrix}1&1\\1&2\end{pmatrix}.
$$

$$
A_3=\begin{pmatrix}1&1&1\\1&2&3\\0&2&6\end{pmatrix}.
$$

Le déterminant en dimension deux donne

$$
\boxed{\det A_2=1.}
$$

Le développement selon la première colonne donne

$$
\det A_3=(2\cdot6-3\cdot2)-(1\cdot6-1\cdot2).
$$

$$
\boxed{\det A_3=2.}
$$

### Q6

> [!INDICATION]
> Quelle application linéaire représente $A_N$ si la colonne $j$ est obtenue en dérivant le monôme $x^j$ au point 1 ?

> [!INDICATION]
> Dans l’espace des polynômes qui s’annulent en 0, chercher pour chaque degré $j$ un polynôme unitaire qui s’annule à l’ordre $j-1$ au point 1.

#### Solution

Soit $V_N$ l’espace des polynômes de degré au plus $N$ et de terme constant nul. L’application linéaire $D_N$ associe à un polynôme ses dérivées d’ordres 0 à $N-1$ évaluées en 1.

La dérivée d’ordre $i-1$ du monôme $t^j$ en 1 vaut $a_{i,j}$. Ainsi, $A_N$ représente $D_N$ dans la base des monômes au départ et la base canonique à l’arrivée.

Pour chaque entier $j$ entre $1$ et $N$, posons

$$
q_j(t)=t(t-1)^{j-1}.
$$

Chaque $q_j$ appartient à $V_N$ et est unitaire de degré $j$. La matrice $S$ dont les colonnes sont les coordonnées des $q_j$ dans la base des monômes est triangulaire supérieure, avec des $1$ sur la diagonale.

Dans la colonne $j$ de $A_NS$, les dérivées d’ordres inférieurs à $j-1$ s’annulent en 1. Le coefficient de $(t-1)^{j-1}$ dans le développement de $q_j$ au point 1 vaut 1, donc

$$
q_j^{(j-1)}(1)=(j-1)!.
$$

La matrice $A_NS$ est triangulaire inférieure, avec ces valeurs sur la diagonale. Comme $\det S=1$, on en déduit

$$
\boxed{\det A_N=\prod_{j=1}^{N}(j-1)!.}
$$

Le produit positif assure l’inversibilité de $A_N$.

> [!METHODE]
> Pour un déterminant construit à partir de dérivées en un point, choisir au départ une base dont les ordres d’annulation en ce point sont échelonnés. Le caractère unitaire des polynômes de degrés successifs préserve le déterminant.

### Q7

> [!INDICATION]
> En dimension deux, la trace et le déterminant suffisent. Calculer la première et utiliser Q3 pour contrôler le second.

#### Solution

Par définition de $T_2$, on a

$$
T_2(1)=\begin{pmatrix}1&1\\1&2\end{pmatrix}.
$$

$$
T_2(-1)=\begin{pmatrix}-1&1\\1&-2\end{pmatrix}.
$$

Le déterminant de $T_2(-1)$ vaut $1$. Par inversion puis multiplication,

$$
T_2(-1)^{-1}=\begin{pmatrix}-2&-1\\-1&-1\end{pmatrix}.
$$

$$
T_2(-1)^{-1}T_2(1)=\begin{pmatrix}-3&-4\\-2&-3\end{pmatrix}.
$$

Le produit a pour trace $-6$ et, d’après Q3, pour déterminant $1$. En dimension deux, l’opposé de la trace et le déterminant sont les coefficients de degrés un et zéro. On conclut que

$$
\boxed{P_2(\lambda)=\lambda^2+6\lambda+1.}
$$

### Q8

> [!INDICATION]
> Comment la conjugaison par $J_N$ agit-elle sur les deux matrices $T_N(1)$ et $T_N(-1)$ ?

> [!INDICATION]
> Pour $\lambda\ne 0$, écrire $\lambda^N P_N(1/\lambda)$ sous forme d’un déterminant. Noter $B$ la matrice dont on étudie le polynôme caractéristique. Chercher la factorisation de $I_N-\lambda B$ qui fait apparaître $\lambda I_N-B^{-1}$.

#### Solution

Notons $B=T_N(-1)^{-1}T_N(1)$. Comme $X(1)=I_N$ et $X(-1)=J_N$, la formule de Q2 donne

$$
J_N^{-1}T_N(1)J_N=-T_N(-1).
$$

La conjugaison par $J_N$ est involutive. En l’appliquant une seconde fois, on obtient

$$
J_N^{-1}T_N(-1)J_N=-T_N(1).
$$

La conjugaison respecte les produits et les inverses. Les deux signes se compensent dans le calcul de

$$
J_N^{-1}BJ_N=T_N(1)^{-1}T_N(-1).
$$

Le membre de droite est $B^{-1}$, donc $B$ et $B^{-1}$ ont le même polynôme caractéristique. D’après Q3,

$$
\det B=(-1)^N.
$$

Ainsi $\det(-B)=1$. Pour $\lambda\ne 0$, la multilinéarité donne

$$
\lambda^N P_N(1/\lambda)=\det(I_N-\lambda B).
$$

On peut factoriser la matrice sous le déterminant sous la forme

$$
I_N-\lambda B=(-B)(\lambda I_N-B^{-1}).
$$

Le facteur $-B$ a pour déterminant 1 et $B^{-1}$ a pour polynôme caractéristique $P_N$. On obtient

$$
\boxed{P_N(\lambda)=\lambda^N P_N(1/\lambda).}
$$

Si $N$ est impair, la valeur $\lambda=-1$ donne $P_N(-1)=-P_N(-1)$. Ainsi

$$
\boxed{P_N(-1)=0.}
$$

> [!PIEGE]
> La similitude avec l’inverse suffit à identifier les racines réciproques. Pour établir l’identité entre les polynômes, vérifier aussi le facteur $\det(-B)$.

### Q9

> [!INDICATION]
> Calculer l’inverse de $T_3(-1)$ par cofacteurs ou par le pivot de Gauss. Pour la trace, calculer seulement les produits ligne-colonne diagonaux.

> [!INDICATION]
> Utiliser la symétrie de Q8 pour relier les coefficients du polynôme. Le terme de degré deux se lit dans la trace, puis la racine déjà connue permet de factoriser.

#### Solution

**a) Inverse et trace.** Par définition,

$$
T_3(-1)=\begin{pmatrix}-1&1&-1\\1&-2&3\\0&2&-6\end{pmatrix}.
$$

Le déterminant vaut $-2$ d’après Q2 et Q5. La transposée de la matrice des cofacteurs vaut

$$
\operatorname{adj}\bigl(T_3(-1)\bigr)=\begin{pmatrix}6&4&1\\6&6&2\\2&2&1\end{pmatrix}.
$$

Pour obtenir l’inverse, on divise cette matrice par le déterminant.

$$
\boxed{T_3(-1)^{-1}=\begin{pmatrix}-3&-2&-\frac12\\-3&-3&-1\\-1&-1&-\frac12\end{pmatrix}.}
$$

Par multiplication, les coefficients diagonaux du produit avec $T_3(1)$ sont $-5,\ -11,\ -7$. Leur somme donne

$$
\boxed{\operatorname{tr}\bigl(T_3(-1)^{-1}T_3(1)\bigr)=-23.}
$$

**b) Polynôme et racines.** Le polynôme est unitaire. Le coefficient de $\lambda^2$ est l’opposé de la trace, car il résulte des termes du déterminant où l’on choisit exactement deux facteurs $\lambda$ et un coefficient diagonal avec un signe moins. Q8 donne les deux autres coefficients.

$$
\boxed{P_3(\lambda)=\lambda^3+23\lambda^2+23\lambda+1.}
$$

La racine $-1$ donne la factorisation

$$
P_3(\lambda)=(\lambda+1)(\lambda^2+22\lambda+1).
$$

Le quart du discriminant du second facteur vaut $120$. **Les racines de $P_3$ sont $-1,\ -11+2\sqrt{30}$ et $-11-2\sqrt{30}$.**

Les deux dernières racines ont pour produit 1. Puisque $100<120<121$, le nombre $\alpha=-11+2\sqrt{30}$ appartient à $(-1,0)$. La troisième racine est donc $\alpha^{-1}<-1$.

## Partie IV

La régularité des polynômes par morceaux se traduit par une récurrence matricielle sur leurs coefficients. En dimension trois, le spectre sélectionne une fonction intégrable.

### Q10

> [!INDICATION]
> Le point $k+1/2$ se lit avec deux coordonnées locales différentes. Associer la ligne $i$ de $T_N(x)$ à une évaluation de dérivée et utiliser la régularité au point commun.

#### Solution

Pour $f\in E_N$, notons $p_k$ le polynôme

$$
p_k(x)=\sum_{n=1}^{N}c_{n,k}x^n.
$$

Si l’on inclut $N=1$, la définition se prolonge par $A_1=\begin{pmatrix}1\end{pmatrix}$ et $T_1(x)=\begin{pmatrix}x\end{pmatrix}$, ce qui donne le même calcul de raccord.

On a $f(k+x)=p_k(x)$ sur $[-1/2,1/2]$ si $k\ge 1$. Pour $k=0$, on retient $[0,1/2]$.

Évaluée en un point non nul $x$, la dérivée d’ordre $i-1$ du monôme de degré $j$ fournit le coefficient correspondant de la matrice. En appliquant $T_N(x)$ au vecteur de coefficients $v_k$, on obtient

$$
\bigl(T_N(x)v_k\bigr)_i=p_k^{(i-1)}(x).
$$

Au raccord $k+1/2$, les coordonnées locales sont $1/2$ à gauche et $-1/2$ à droite. Puisque $f$ est de classe $C^{N-1}$, ses dérivées jusqu’à cet ordre coïncident de part et d’autre, ainsi que sa valeur. Pour tout $k\ge 0$,

$$
\boxed{T_N(1/2)v_k=T_N(-1/2)v_{k+1}.}
$$

> [!METHODE]
> **Rappel de cours.** Deux polynômes se raccordent en classe $C^m$ si et seulement si leurs dérivées d’ordres $0$ à $m$ coïncident au point commun. Pour la réciproque, on part du raccord continu à l’ordre $0$, puis on utilise à chaque ordre l’égalité des dérivées unilatérales.

### Q11

> [!INDICATION]
> Se servir de l’inversibilité de la matrice au point $-1/2$ pour propager un vecteur initial arbitraire.

> [!INDICATION]
> Construire d’abord tous les polynômes. Vérifier ensuite que l’égalité des dérivées aux raccords suffit à définir une fonction de la régularité demandée, puis lire le vecteur initial dans le premier morceau.

#### Solution

D’après Q2 et Q6, $T_N(-1/2)$ est inversible, ce qui vaut aussi directement pour $N=1$. Posons

$$
B_N=T_N(-1/2)^{-1}T_N(1/2).
$$

La Q10 équivaut à la relation $v_{k+1}=B_Nv_k$. Pour tout vecteur initial $u\in\mathbb C^N$, on peut donc définir

$$
v_k=B_N^k u.
$$

Sur chaque morceau, on définit $f_u$ par le polynôme de coefficients $v_k$ et de terme constant nul, en gardant seulement le demi-intervalle positif pour le premier morceau. La récurrence assure l’égalité des dérivées d’ordres $0$ à $N-1$ aux raccords. Au bord $0$, la régularité provient du premier polynôme. Ainsi $f_u\in E_N$.

La construction est linéaire en $u$. Si $f_u$ est nulle, son premier polynôme s’annule sur un intervalle, donc $u=0$. Réciproquement, pour toute $f\in E_N$, Q10 impose les coefficients de chaque morceau à partir du premier. Cela donne l’injectivité et la surjectivité.

$$
\boxed{u\longmapsto f_u\text{ est un isomorphisme de }\mathbb C^N\text{ sur }E_N.}
$$

### Q12

> [!INDICATION]
> Traduire la condition $f(t)\to 0$ en une condition sur les coefficients de ses polynômes locaux. Pour le sens direct, évaluer chaque morceau aux mêmes trois abscisses locales non nulles.

> [!INDICATION]
> Décomposer le vecteur initial dans une base propre de $B_3$. Dans cette base, que deviennent les coordonnées après $k$ itérations ?

#### Solution

Par Q4, $B_3$ a pour polynôme caractéristique $P_3$. Ses trois valeurs propres sont distinctes, donc trois vecteurs propres associés forment une base de $\mathbb C^3$.

Montrons que la condition de limite de la question est équivalente à $v_k\to 0$. Si les coefficients tendent vers zéro, alors, pour tout $x$ du morceau de centre $k$,

$$
|f(k+x)|\le \sum_{j=1}^3 2^{-j}|c_{j,k}|.
$$

Cette borne uniforme tend vers zéro avec $k$. Pour la réciproque, fixons trois points distincts dans $(0,1/2)$. L’application qui associe à un polynôme de degré au plus trois et de terme constant nul ses valeurs en ces points est injective. Un polynôme du noyau a en effet quatre zéros distincts en comptant $0$. L’application est donc un isomorphisme en dimension trois.

Si $f(t)\to 0$, les trois valeurs du morceau de centre $k$ tendent vers zéro. Le vecteur $v_k$ s’obtient par multiplication par la matrice inverse fixe de l’évaluation, donc $v_k\to 0$.

Écrivons $u$ dans la base propre de $B_3$. Pour passer aux coordonnées de $B_3^ku$, on multiplie les coordonnées initiales respectivement par $\alpha^k,\ (-1)^k$ et $\alpha^{-k}$.

La première puissance tend vers zéro. La deuxième a pour module 1 et le module de la troisième tend vers l’infini. Le vecteur initial doit donc appartenir à la droite propre associée à $\alpha$. Par Q11,

$$
\boxed{\dim E_3^0=1.}
$$

En choisissant comme vecteur initial le vecteur propre non nul $w$ du sujet, on obtient $v_k=\alpha^kw$. La fonction non nulle correspondante est

$$
\boxed{f_0(k+x)=\alpha^k\bigl(w_1x+w_2x^2+w_3x^3\bigr).}
$$

La formule utilise les mêmes intervalles que Q10.

> [!PIEGE]
> Chaque polynôme local s’annule au centre du morceau. Les évaluations aux entiers donnent donc zéro pour toutes les fonctions de $E_3$. Pour établir la limite, il faut contrôler les coefficients ou disposer d’une borne uniforme sur le morceau entier.

### Q13

> [!INDICATION]
> Utiliser la prolongation impaire pour ramener l’intégrale à la demi-droite positive. Estimer le module de $f_0$ sur chaque morceau à partir de Q12.

> [!INDICATION]
> Intégrer par parties sur chaque morceau d’un intervalle fini $[0,m]$ où $m$ est entier. À l’intérieur d’un morceau, la dérivée d’ordre quatre du polynôme est nulle.

> [!INDICATION]
> Examiner séparément la borne $0$, les points de raccord et la borne $m$. Utiliser au raccord la continuité des dérivées jusqu’à l’ordre deux et en $0$ la parité de la différence des deux valeurs de $\varphi$.

#### Solution

Posons $r=|\alpha|<1$ et

$$
K=\sum_{j=1}^3 2^{-j}|w_j|.
$$

Sur le morceau de centre $k$, on a $|f_0|\le Kr^k$ par Q12. Chaque morceau mesure au plus 1, donc

$$
\int_0^\infty |f_0(t)|\,\mathrm dt\le \frac{K}{1-r}.
$$

Comme $f_0(0)=0$, sa prolongation impaire $f$ est bien définie et intégrable. Pour $\varphi\in F_3$, on a

$$
\int_{\mathbb R}|\varphi^{(4)}(t)f(t)|\,\mathrm dt\le \|\varphi^{(4)}\|_\infty\int_{\mathbb R}|f(t)|\,\mathrm dt.
$$

L’intégrale demandée est donc absolument convergente. Pour traiter les deux demi-droites à la fois, posons

$$
\psi(t)=\varphi(t)-\varphi(-t).
$$

Par changement de variable sur la demi-droite négative et par imparité de $f$, l’intégrale devient

$$
I=\int_0^\infty\psi^{(4)}(t)f_0(t)\,\mathrm dt.
$$

En effet, la dérivée quatrième de $\varphi(-t)$ est $\varphi^{(4)}(-t)$. Pour un entier strictement positif $m$, on découpe $[0,m]$ aux raccords $c_k=k+1/2$ qu’il contient. Quatre intégrations par parties sur chaque morceau donnent la différence des valeurs aux bornes de l’expression

$$
H=\psi'''f_0-\psi''f_0'+\psi'f_0''-\psi f_0'''.
$$

Chaque dérivée est prise à partir du polynôme du morceau considéré. Le terme intégral restant est nul, car ce polynôme est de degré au plus trois.

À la borne 0, la fonction $f_0$ s’annule, ainsi que $\psi$ et sa dérivée seconde par imparité. Il reste le terme en $\psi'(0)f_0''(0)$, affecté du signe de la borne inférieure. Comme $\psi'(0)=2\varphi'(0)$ et $f_0''(0)=2w_2$, on a

$$
-H(0)=-4w_2\varphi'(0).
$$

Les trois premiers termes de $H$ sont continus, car $f_0$ est de classe $C^2$. Au raccord $c_k$, sa dérivée troisième vaut $6w_3\alpha^k$ à gauche et $6w_3\alpha^{k+1}$ à droite. Ainsi

$$
H(c_k^-)-H(c_k^+)=6w_3(\alpha-1)\alpha^k\psi(c_k).
$$

À la borne $m$, les dérivées du morceau de centre $m$, d’ordres 0 à 3, sont de module au plus un multiple fixe de $r^m$ par Q12. Les dérivées de $\psi$ sont bornées, d’où $H(m)\to0$.

Les contributions des raccords forment une série absolument convergente, car $|\psi(c_k)|\le 2\|\varphi\|_\infty$ et $r<1$. On peut passer à la limite dans la somme et dans l’intégrale sur $[0,m]$. On obtient

$$
\boxed{I=\lambda\varphi'(0)+\mu\sum_{k=0}^{\infty}\alpha^k\bigl(\varphi(k+1/2)-\varphi(-k-1/2)\bigr).}
$$

$$
\boxed{\lambda=-4w_2.}
$$

$$
\boxed{\mu=6(\alpha-1)w_3.}
$$

> [!METHODE]
> Lors d’intégrations par parties sur des morceaux contigus, le terme intérieur en un raccord est la valeur à gauche moins la valeur à droite de la primitive de bord. Les facteurs comportant une dérivée continue se compensent. Écrire cette différence avant de substituer les valeurs du saut fixe le signe.

### Q14

> [!INDICATION]
> Isoler $\varphi'(0)$ dans l’identité précédente. Pour la série, majorer chaque différence par la norme uniforme de $\varphi$.

> [!INDICATION]
> Pour obtenir une estimation en un point quelconque de $\mathbb R$, appliquer l’inégalité en zéro à une translatée de $\varphi$.

#### Solution

L’énoncé autorise à admettre que $w_2\ne0$. On peut le prouver avec le raccord des dérivées secondes en $1/2$.

$$
2w_2+3w_3=\alpha(2w_2-3w_3).
$$

Si $w_2=0$, cette relation force $w_3=0$ puisque $\alpha\ne -1$. Le raccord des dérivées premières donne alors $w_1=\alpha w_1$, d’où $w_1=0$. Cela contredit le choix de $w$ non nul.

Ainsi $\lambda\ne0$. La même relation de raccord d’ordre deux montre que $w_3$ est non nul, car sinon $w_2$ s’annulerait vu que $\alpha\ne 1$. On a donc aussi $\mu\ne0$.

Par Q13 et par inégalité triangulaire,

$$
|\lambda|\,|\varphi'(0)|\le |I|+|\mu|\sum_{k=0}^\infty r^k|\varphi(k+1/2)-\varphi(-k-1/2)|.
$$

On majore $|I|$ par $\|f\|_{L^1(\mathbb R)}\|\varphi^{(4)}\|_\infty$. Chaque différence de valeurs de $\varphi$ est de module au plus $2\|\varphi\|_\infty$ et la somme des poids est $1/(1-r)$. Ainsi

$$
|\varphi'(0)|\le \frac{2|\mu|}{|\lambda|(1-r)}\|\varphi\|_\infty+\frac{\|f\|_{L^1(\mathbb R)}}{|\lambda|}\|\varphi^{(4)}\|_\infty.
$$

Pour tout réel $a$, appliquons cette estimation à la translatée $\varphi_a(t)=\varphi(a+t)$, qui appartient aussi à $F_3$. Comme $\varphi_a'(0)=\varphi'(a)$ et que les normes uniformes sont invariantes par translation, on obtient par passage au supremum

$$
\boxed{\|\varphi'\|_\infty\le C_1\|\varphi\|_\infty+C_2\|\varphi^{(4)}\|_\infty.}
$$

$$
C_1=\frac{2|\mu|}{|\lambda|(1-|\alpha|)}.
$$

$$
C_2=\frac{\|f\|_{L^1(\mathbb R)}}{|\lambda|}.
$$

Les deux constantes sont strictement positives. Pour la seconde, $f_0$ est une fonction continue non nulle, donc son module a une intégrale strictement positive.

## Bilan

- **Taylor à reste intégral (Q1).** Une différence centrée isole la dérivée première. Le même pas convient en tout point.
- **Similitude et choix de base (Q2–Q9).** La similitude diagonale conserve le polynôme caractéristique. Une base ajustée aux ordres d’annulation rend triangulaire la matrice des dérivées.
- **Raccords et spectre (Q10–Q12).** Les raccords imposent une récurrence matricielle dont la décroissance se lit dans une base propre.
- **Intégration par parties et translation (Q13–Q14).** Sur un découpage fini, les termes de bord continus se compensent. Une borne géométrique permet le passage à la limite, puis une translation donne l’estimation uniforme.

Pour revoir les méthodes transposables, reprendre Q6 sur le choix d’une base polynomiale, Q8 sur les valeurs propres réciproques et Q13 sur les intégrations par parties par morceaux.
