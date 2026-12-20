# X M prime — Première composition de mathématiques 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c91c14dd2db80ac6bf0943805f8bc08af0ed1ea#diff-9680fc096dc3f28f3a68c8f796e6f17750315341fa7106237bc973fef075188e) |

## Présentation du sujet

Cette épreuve de quatre heures porte sur les endomorphismes d’un espace vectoriel réel $E$ de dimension $n\ge 2$. La partie I décompose un endomorphisme nilpotent en restrictions à des sous-espaces stables dont la dimension égale l’indice de nilpotence. La partie II étudie la relation $[A,B]=\alpha B$. La partie III ajoute un troisième endomorphisme et exploite la trace, les valeurs propres et les sous-espaces stables communs.

## Partie I

On note $p$ l’indice de nilpotence de $L$, $K_i=\ker L^i$ et $J_i=\operatorname{Im} L^i$ pour $i\ge 0$.

### Q1a

#### Solution

On a $K_i\subseteq K_{i+1}$ et $J_{i+1}\subseteq J_i$. Dans chaque inclusion, l’égalité équivaut à l’égalité des dimensions. Le théorème du rang donne $\dim K_i+\dim J_i=n$. Ainsi, **$K_i=K_{i+1}$ si et seulement si $J_i=J_{i+1}$**.

Si $J_i=J_{i+1}$, on obtient $J_{i+k}=J_{i+k+1}$ en appliquant $L^k$ pour tout entier $k\ge 0$. Ainsi **$J_j=J_i$ pour tout $j\ge i$**.

### Q1b

#### Solution

Si $K_i=K_{i+1}$, Q1a donne $J_i=J_j$ pour tout $j\ge i$. Pour $j\ge\max(i,p)$, on a $J_j=\{0\}$. Ainsi $L^i=0$ et $K_i=E$. Par contraposition, **si $K_i\ne E$, alors $K_i\subsetneq K_{i+1}$**.

### Q1c

#### Solution

Pour $i<p$, $L^i\ne 0$, donc Q1b rend stricte l’inclusion $K_i\subseteq K_{i+1}$. Les dimensions croissent strictement de $\dim K_0=0$ à $\dim K_p=n$, d’où $p\le n$ et **$L^n=0$**. Si $p=n$, les $n$ accroissements, entiers strictement positifs de somme $n$, valent tous $1$. Pour $0\le i\le n$, on obtient

$$\boxed{\dim\ker L^i=i}$$

### Q2a

#### Solution

L’hypothèse $\operatorname{rg}L^h=n-h>0$ donne $h<p$. Le théorème du rang donne $\dim K_h=h$. De $K_0$ à $K_h$, il y a donc $h$ accroissements entiers strictement positifs de somme $h$. Ils valent tous $1$, d’où, pour $1\le j\le h$,

$$\boxed{\operatorname{rg}L^j=n-j}$$

### Q2b

#### Solution

La restriction de $L$ à $J_i$, considérée à valeurs dans $J_{i+1}$, est surjective et son noyau est $J_i\cap\ker L$. Le théorème du rang donne

$$\boxed{\dim J_i=\dim J_{i+1}+\dim(J_i\cap\ker L)}$$

### Q2c

#### Solution

D’après Q2a, $\dim\ker L=1$. Pour $0\le i<p$, le rang diminue strictement de $J_i$ à $J_{i+1}$, par Q1c. D’après Q2b, cette diminution vaut au plus $1$, donc elle vaut $1$. Le rang passe ainsi de $n$ à $0$ en $p$ étapes, ce qui donne **$p=n$**.

### Q3a

#### Solution

Soit $F$ le sous-espace stable de dimension $r\ge 1$ et $M=L|_F$. La restriction $M$ est nilpotente. Son noyau vaut $F\cap\ker L$ et est non nul, donc il est de dimension $1$. Le théorème du rang appliqué à $M:\operatorname{Im}M^i\to\operatorname{Im}M^{i+1}$ donne une diminution d’au plus une unité à chaque étape. Elle vaut une unité jusqu’à zéro par Q1b appliquée à $M$. Ainsi, pour $1\le j\le r$, $\dim\ker M^j=j$.

Pour $L$ aussi, $\dim\ker L^j=j$ dans cet intervalle, par Q2c avec $h=1$ puis Q1c. Puisque $\ker M^j=F\cap\ker L^j$, l’inclusion et l’égalité des dimensions donnent, pour $1\le j\le r$,

$$\boxed{\ker M^j=\ker L^j}$$

En particulier, $\ker M^r=F$, donc **$\ker L^r=F$**.

### Q3b

#### Solution

Tous les sous-espaces stables non nuls sont de la forme $K_r$ par Q3a. Réciproquement, $L$ commute avec $L^r$, donc $K_r$ est stable par $L$ pour tout $0\le r\le n$. Comme $K_0=\{0\}$, **les sous-espaces stables par $L$ sont exactement $\ker L^r$ pour $0\le r\le n$**.

### Q4a

#### Solution

Choisissons $e$ tel que $L^{p-1}e\ne 0$. Si $\sum_{j=0}^{p-1}a_j L^j e=0$ est une relation à coefficients non tous nuls, soit $j_0$ le plus petit indice tel que $a_{j_0}\ne 0$. En appliquant $L^{p-1-j_0}$, on obtient $a_{j_0}L^{p-1}e=0$, une contradiction. **La famille $(e,Le,\ldots,L^{p-1}e)$ est libre.** Elle engendre un sous-espace $\mathcal B$ de dimension $p$, stable par $L$ puisque $L^p e=0$.

### Q4b

#### Solution

Sur $E^*$, posons $T={}^{t}L$, défini par $T\varphi=\varphi\circ L$. Pour tout $i\ge 0$, une récurrence donne $T^i\varphi=\varphi\circ L^i$. Ainsi

$$\boxed{T^i={}^{t}(L^i)}$$

Soit $e^*\in E^*$ tel que $e^*(L^{p-1}e)\ne 0$. On a $T^p=0$ et $(T^{p-1}e^*)(e)\ne 0$. Le même argument qu’en Q4a, appliqué à $T$ et à $e^*$, montre que les $p$ formes $e^*,Te^*,\ldots,T^{p-1}e^*$ sont libres. Elles engendrent $X^*$, puisque toutes les suivantes sont nulles.

Le sous-espace $X$ est l’annulateur de $X^*$ dans $E$. Les $p$ formes indépendantes qui engendrent $X^*$ définissent une application de $E$ vers $\mathbb R^p$ de rang $p$, de noyau $X$. D’où

$$\boxed{\dim X^*=p}$$

$$\boxed{\dim X=n-p}$$

### Q4c

#### Solution

Pour $x\in X$ et tout $i\ge 0$, on a

$$(T^ie^*)(Lx)=(T^{i+1}e^*)(x)$$

Le second membre est nul, donc $Lx\in X$. D’autre part, si $u=\sum_{j=0}^{p-1}a_jL^je$ est un vecteur non nul de $\mathcal B$, soit $j_0$ le premier indice tel que $a_{j_0}\ne 0$. Alors

$$(T^{p-1-j_0}e^*)(u)=a_{j_0}e^*(L^{p-1}e)$$

Cette valeur est non nulle, donc $u\notin X$. Ainsi $\mathcal B\cap X=\{0\}$, et $\dim\mathcal B+\dim X=p+(n-p)=n$ : **$X$ est stable par $L$ et $E=\mathcal B\oplus X$**.

### Q4d

#### Solution

Raisonnons par récurrence forte sur la dimension. Si $p=1$, $L=0$ et les droites d’une base donnent la décomposition. Si $p=n$, le seul terme $E$ convient. Ces cas couvrent notamment la dimension $1$.

Pour $1<p<n$, Q4a–Q4c donnent $E=\mathcal B\oplus X$. La restriction à $\mathcal B$ a pour indice $p=\dim\mathcal B$, car $L^{p-1}e\ne 0$ et $L^p=0$. La restriction à $X$ est nilpotente et $\dim X<n$, donc l’hypothèse de récurrence s’applique à $X$. En ajoutant $\mathcal B$ à la décomposition obtenue, **on décompose $E$ en somme directe de sous-espaces stables dont chacun a pour dimension l’indice de nilpotence de la restriction correspondante**.

## Partie II

On note $[U,V]=UV-VU$. Les endomorphismes $A,B$ et le réel $\alpha$ sont non nuls et vérifient $[A,B]=\alpha B$.

### Q1a

#### Solution

Dans $(UV-VU)W+V(UW-WU)$, les deux termes en $VUW$ se compensent. Il reste $UVW-VWU$, d’où

$$\boxed{[U,VW]=[U,V]W+V[U,W]}$$

### Q1b

#### Solution

Par récurrence, $[A,B^k]=k\alpha B^k$ pour tout $k\ge 0$. Le cas $k=0$ est immédiat et Q1a donne l’étape suivante par

$$[A,B^{k+1}]=[A,B^k]B+B^k[A,B]$$

En sommant avec les coefficients de $P$, il vient

$$\boxed{[A,P(B)]=\alpha BP'(B)}$$

Pour $x\in\ker B^k$, l’identité $B^kAx=AB^kx-k\alpha B^kx$ donne $B^kAx=0$. **Ainsi $\ker B^k$ est stable par $A$ pour tout $k\ge 0$.**

### Q1c

#### Solution

La famille $(I,B,\ldots,B^{n^2})$ est liée dans $\operatorname{End}(E)$, de dimension $n^2$. Il existe donc un polynôme annulateur non nul $P_0$, que l’on choisit de degré minimal $d$. Comme $I\ne 0$, $d\ge 1$. Par Q1b et $\alpha\ne 0$, on a $BP_0'(B)=0$.

Le polynôme $dP_0-XP_0'$ annule donc $B$. Son coefficient de degré $d$ est nul, donc par minimalité c’est le polynôme nul. Le coefficient de degré $j<d$ y vaut $(d-j)$ fois celui de $P_0$, ce qui impose $P_0=a_dX^d$. Ainsi **$B^d=0$ et $B$ est nilpotent**.

### Q2a

#### Solution

Si $\operatorname{rg}B=n-1$, les résultats de la partie I donnent l’indice $n$ et $\dim\ker B^k=k$ pour $0\le k\le n$. En particulier, **$\operatorname{rg}B^{n-1}=1$**.

Choisissons $x\notin\ker B^{n-1}$ et posons $x_k=B^{n-k}x$ pour $1\le k\le n$. Alors $Bx_1=0$ et $Bx_k=x_{k-1}$ pour $k\ge 2$. Ainsi $x_1,\ldots,x_k$ appartiennent à $\ker B^k$. Dans une relation non triviale, l’application de $B^{j-1}$, où $j$ est le plus grand indice de coefficient non nul, ne laisse que ce coefficient multiplié par $x_1\ne 0$. Cela prouve que **$(x_1,\ldots,x_k)$ est une base de $\ker B^k$ pour tout $1\le k\le n$**.

### Q2b

#### Solution

Les sous-espaces $\ker B^k$ étant stables par $A$, sa matrice dans $(x_1,\ldots,x_n)$ est triangulaire supérieure. Notons $a_k$ son $k$-ième coefficient diagonal. En particulier, $Ax_1=a_1x_1$ et $a_1=\lambda$.

Pour $2\le k\le n$, le coefficient de $x_{k-1}$ dans $ABx_k$ est $a_{k-1}$. Dans $BAx_k$, il est $a_k$, puisque $B$ décale chaque vecteur de la base d’un rang. En identifiant ce coefficient dans $[A,B]x_k=\alpha x_{k-1}$, on obtient $a_{k-1}-a_k=\alpha$. Ainsi, pour $1\le k\le n$,

$$\boxed{a_k=\lambda-(k-1)\alpha}$$

Les éléments de la diagonale d’une matrice triangulaire sont ses valeurs propres. En particulier, **$\lambda-(n-1)\alpha$ est une valeur propre de $A$**.

### Q2c

#### Solution

Si $Ax=\mu x$, la relation $AB=BA+\alpha B$ donne

$$A(Bx)=(\mu+\alpha)Bx$$

**Si $Bx$ est non nul, c’est un vecteur propre de $A$ de valeur propre $\mu+\alpha$.**

### Q2d

#### Solution

Soit $e_n$ un vecteur propre associé à $\lambda-(n-1)\alpha$. La restriction de $A$ à $\ker B^{n-1}$ est triangulaire dans $(x_1,\ldots,x_{n-1})$. Elle a pour valeurs propres les $n-1$ premiers termes de la diagonale calculée en Q2b. Comme $\alpha\ne 0$, $\lambda-(n-1)\alpha$ en est distincte. Ainsi $e_n\notin\ker B^{n-1}$.

Par Q2a, les $e_k=B^{n-k}e_n$ forment une base $\mathcal E=(e_1,\ldots,e_n)$. Par Q2c, $e_k$ est de valeur propre $\lambda-(k-1)\alpha$. Notons $u_1,\ldots,u_n$ les colonnes de la base canonique de $\mathbb R^n$ et $a_k=\lambda-(k-1)\alpha$. La matrice de $A$ est diagonale. Celle de $B$ a des $1$ sur sa surdiagonale et des zéros ailleurs. Leurs colonnes sont données par

$$\boxed{\operatorname{Mat}_{\mathcal E}(A)=\begin{pmatrix}a_1u_1&\cdots&a_nu_n\end{pmatrix}}$$

$$\boxed{\operatorname{Mat}_{\mathcal E}(B)=\begin{pmatrix}\mathbf{0}&u_1&\cdots&u_{n-1}\end{pmatrix}}$$

## Partie III

Les endomorphismes $A,B,C$ et les réels $\alpha,\beta$ sont non nuls. On suppose $[A,B]=\alpha B$, $[A,C]=\beta C$ et $[B,C]=A$.

### Q1

#### Solution

En développant $[A,BC]$ et $[A,CB]$ par II.1a, on obtient

$$[A,[B,C]]=[[A,B],C]+[B,[A,C]]$$

Selon les hypothèses, le membre de gauche vaut $[A,A]=0$ et celui de droite vaut $(\alpha+\beta)[B,C]$. Comme $[B,C]=A\ne 0$, on a

$$\boxed{\beta=-\alpha}$$

### Q2a

#### Solution

La trace de $BC$ égale celle de $CB$. Ainsi $\operatorname{tr}A=0$ et **la somme des valeurs propres vaut $0$**. Dans la base de II.2d, cette somme vaut $n\lambda-\alpha n(n-1)/2$. On en déduit, avec $a_k$ la valeur propre de $e_k$,

$$\lambda=\frac{\alpha(n-1)}{2}$$

$$\boxed{a_k=\frac{\alpha}{2}(n+1-2k)}$$

Cette liste s’annule exactement pour $k=(n+1)/2$ lorsque $n$ est impair. Ainsi **le rang de $A$ vaut $n$ si $n$ est pair, et $n-1$ si $n$ est impair**.

### Q2b

#### Solution

De $[A,C]=-\alpha C$ on déduit $A(Ce_k)=(a_k-\alpha)Ce_k$. Pour $k<n$, $a_k-\alpha=a_{k+1}$ et l’espace propre correspondant est la droite $\mathbb R e_{k+1}$. Pour $k=n$, $a_n-\alpha$ est absent du spectre, donc $Ce_n=0$.

Écrivons $Ce_k=c_ke_{k+1}$ pour $k<n$ et posons $c_0=c_n=0$. En appliquant $[B,C]=A$ à $e_k$, avec $Be_1=0$ et $Be_k=e_{k-1}$ pour $k\ge 2$, on obtient

$$c_k-c_{k-1}=a_k$$

En sommant les $k$ premiers termes de la progression arithmétique $(a_k)$, on trouve, pour $0\le k\le n$,

$$\boxed{c_k=\frac{\alpha}{2}k(n-k)}$$

Seule la sous-diagonale de la matrice demandée peut être non nulle. Avec les colonnes canoniques $u_k$ de II.2d, on obtient

$$\boxed{\operatorname{Mat}_{\mathcal E}(C)=\begin{pmatrix}c_1u_2&\cdots&c_{n-1}u_n&\mathbf{0}\end{pmatrix}}$$

Pour $k\ge 2$, $[A,B]e_k$ vaut $(a_{k-1}-a_k)Be_k$, soit $\alpha Be_k$. La relation reste vraie en $k=1$ puisque $Be_1=0$. Pour $k<n$, $[A,C]e_k$ vaut $(a_{k+1}-a_k)Ce_k$, soit $-\alpha Ce_k$. Pour $k=n$, les deux membres sont nuls puisque $Ce_n=0$. Enfin, $[B,C]e_k$ vaut $(c_k-c_{k-1})e_k$, soit $a_ke_k$, pour tout $k$ grâce à $c_0=c_n=0$. Comme les $n-1$ coefficients $c_k$ intermédiaires sont non nuls, **$\operatorname{rg}C=n-1$**.

### Q2c

#### Solution

D’après I.3b appliquée à $B$, tout sous-espace de dimension $0<r<n$ stable par $B$ vaut $\ker B^r=\operatorname{Vect}(e_1,\ldots,e_r)$. Or $Ce_r=c_re_{r+1}$ est extérieur à ce sous-espace, car $c_r\ne 0$. **Les seuls sous-espaces stables simultanément par $A,B,C$ sont $\{0\}$ et $E$.**

### Q3a

#### Solution

Ici $\alpha=2$ et $\beta=-2$. Par II.1b appliquée au couple $(A,C)$, on a, pour $k\ge 0$,

$$AC^k=C^k(A-2kI)$$

En développant le commutateur par II.1a et en utilisant $[B,C]=A$, pour $i\ge 1$,

$$[B,C^i]=\sum_{j=0}^{i-1}C^jAC^{i-1-j}$$

Le terme d’indice $j$ vaut $C^{i-1}(A-2(i-1-j)I)$. La somme donne

$$\boxed{[B,C^i]=iC^{i-1}(A-(i-1)I)}$$

Par II.1c appliquée à $(A,C)$, $C$ est nilpotent. Si $q$ est son indice, le membre de gauche est nul pour $i=q$. Alors

$$\operatorname{Im}(A-(q-1)I)\subseteq\ker C^{q-1}$$

Comme $C^{q-1}\ne 0$, le noyau de droite est strictement inclus dans $E$. L’endomorphisme $A-(q-1)I$ est donc non surjectif, puis non injectif, et **$q-1$ est une valeur propre réelle de $A$**.

### Q3b

#### Solution

Par II.1c, $B$ est nilpotent. Partons d’un vecteur propre réel de $A$ fourni par Q3a. En lui appliquant $B$ jusqu’à sa dernière image non nulle, on obtient, par II.2c, un vecteur propre $u$ de $A$ dans $\ker B$. Notons $\mu$ sa valeur propre et $r$ le premier entier positif tel que $C^ru=0$.

Pour $v_j=C^ju$ avec $0\le j<r$, Q3a donne

$$Av_j=(\mu-2j)v_j$$

Pour $1\le j\le r$, la même question donne, puisque $Bu=0$,

$$BC^ju=j(\mu-j+1)C^{j-1}u$$

La famille $(v_0,\ldots,v_{r-1})$ est libre, car ses vecteurs propres ont des valeurs propres distinctes. Son espace engendré est stable par $A$, par $C$ et, selon la dernière formule, par $B$. L’hypothèse sur les sous-espaces stables communs impose que cet espace soit $E$. Ainsi $r=n$ et la famille est une base qui diagonalise $A$.

En prenant $j=n$ dans la formule pour $BC^ju$, on a $\mu=n-1$, puisque $C^{n-1}u\ne 0$. Pour $1\le j<n$, $Bv_j=j(n-j)v_{j-1}$, avec un coefficient non nul. Puisque $Bv_0=0$, **$A$ est diagonalisable et $\operatorname{rg}B=n-1$**.

## Bilan

Le théorème du rang gouverne la croissance des noyaux et fournit la classification des sous-espaces stables quand $\dim\ker L=1$. La règle du produit pour les commutateurs impose la nilpotence de $B$. Les chaînes construites à partir des vecteurs propres rendent ensuite explicites les matrices et le rôle de l’hypothèse de stabilité commune.
