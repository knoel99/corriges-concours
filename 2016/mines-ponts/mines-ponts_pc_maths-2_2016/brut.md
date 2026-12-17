# Mines-Ponts PC — Maths 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Wronskien et problème de Waring » comporte 20 questions en trois parties. La partie A établit des identités de déterminants. La partie B étudie le lien entre l'annulation du wronskien et la dépendance linéaire, d'abord pour des fonctions dérivables, puis pour des séries entières. La partie C applique ces résultats au nombre minimal $k(n)$ de puissances $n$-ièmes de polynômes complexes dont la somme vaut $X$.

On note $M_m(h_1,\ldots,h_m)$ la matrice dont l'entrée de ligne $r$ et de colonne $j$ est $h_j^{(r)}$, les lignes étant indexées de $0$ à $m-1$. Son déterminant est $W_m(h_1,\ldots,h_m)$. On pose $B_m=\binom{m}{2}$ et $(d)_0=1$.

## Partie A — Propriétés élémentaires du Wronskien

### Q1
#### Solution

Pour $0\le r<n$, le polynôme $P_r(T)=(T)_r$ est unitaire de degré $r$. La ligne $(P_r(d_j))_{1\le j\le n}$ est donc la somme de la ligne $(d_j^r)_{1\le j\le n}$ et d'une combinaison des lignes de puissances strictement inférieures. La matrice définissant $D$ s'obtient en multipliant à gauche celle de Vandermonde par une matrice triangulaire inférieure à diagonale unité. Ainsi,

$$\boxed{D(d_1,\ldots,d_n)=V(d_1,\ldots,d_n)}$$

### Q2
#### Solution

Pour des exposants réels quelconques, plaçons-nous en $x>0$. La dérivée d'ordre $r$ du $j$-ième monôme vaut $a_j(d_j)_r x^{d_j-r}$. Dans le wronskien, on extrait $a_jx^{d_j}$ de la colonne $j$ et $x^{-r}$ de la ligne $r$. Le déterminant restant est celui de Q1. Comme la somme des indices de ligne vaut $B_n$, on obtient

$$\boxed{W_n(a_1x^{d_1},\ldots,a_nx^{d_n})(x)=V(d_1,\ldots,d_n)\,x^{\sum_{j=1}^n d_j-B_n}\prod_{j=1}^n a_j}$$

Pour des exposants entiers naturels, c'est une identité polynomiale, prolongée en $0$ après simplification : si deux exposants coïncident, le wronskien est identiquement nul ; sinon leur somme est au moins $B_n$.

### Q3
#### Solution

La formule de Leibniz donne

$$(gf_j)^{(r)}=\sum_{s=0}^r\binom{r}{s}g^{(r-s)}f_j^{(s)}.$$

La matrice des dérivées des $gf_j$ est donc le produit de $M_n(f_1,\ldots,f_n)$, à gauche, par la matrice triangulaire inférieure de coefficients $\binom{r}{s}g^{(r-s)}$ pour $s\le r$. Sa diagonale est constituée de $g$. Par produit des déterminants,

$$\boxed{W_n(gf_1,\ldots,gf_n)=g^n W_n(f_1,\ldots,f_n)}$$

### Q4
#### Solution

Puisque $f_1$ ne s'annule pas, on peut poser $h_j=f_j/f_1$. La Q3 permet d'extraire le facteur $f_1^n$. Dans la matrice restante, $h_1=1$ donne une première colonne dont seul le premier terme, égal à $1$, est non nul. Le développement suivant cette colonne donne

$$\boxed{W_n(f_1,\ldots,f_n)=f_1^n W_{n-1}\!\left(\left(\frac{f_2}{f_1}\right)',\ldots,\left(\frac{f_n}{f_1}\right)'\right)}$$

## Partie B — Annulation du wronskien

### Q5
#### Solution

Soit une relation $\sum_{j=1}^n\lambda_j f_j=0$ sur $I$, à coefficients constants non tous nuls. En la dérivant aux ordres $0$ à $n-1$, on voit que le vecteur de coordonnées $\lambda_j$ appartient au noyau de $M_n(f_1,\ldots,f_n)(x)$ pour tout $x\in I$. Ainsi, **le wronskien est identiquement nul sur $I$.**

### Q6
#### Solution

Comme $f_1$ ne s'annule pas, on a sur $I$

$$\left(\frac{f_2}{f_1}\right)'=\frac{W_2(f_1,f_2)}{f_1^2}.$$

Cette dérivée est nulle. Le quotient est donc constant sur l'intervalle $I$ : il existe $c\in\mathbb R$ tel que $f_2=cf_1$. **La famille est liée.**

### Q7
#### Solution

Fixons $c\in I$ et notons $t_+=\max(t,0)$. Prenons

$$f_1(x)=(x-c)_+^n,\qquad f_2(x)=(c-x)_+^n.$$

Les morceaux polynomiaux se raccordent en $c$ avec des dérivées nulles jusqu'à l'ordre $n-1$ inclus. Ces fonctions sont donc de classe $C^{n-1}$. De chaque côté de $c$, l'une des fonctions est identiquement nulle ; en $c$, toutes deux sont nulles. Ainsi $W_2(f_1,f_2)=0$ sur $I$. Dans une relation entre elles, l'évaluation à droite de $c$ annule le coefficient de $f_1$, et l'évaluation à gauche annule celui de $f_2$. **La famille est libre.**

### Q8
#### Solution

Raisonnons par récurrence sur le nombre $m$ de fonctions, supposées $m-1$ fois dérivables. Au rang $1$, on a $W_1(f_1)=f_1$, ce qui donne l'assertion.

Supposons-la établie au rang $m-1$ et soit $W_m(f_1,\ldots,f_m)=0$ sur $I$. Si $f_1$ est identiquement nulle, la famille est liée sur $I$. Sinon, par continuité, il existe un intervalle ouvert non vide $U\subset I$ où $f_1$ ne s'annule pas. D'après Q4, les fonctions $(f_j/f_1)'$, pour $2\le j\le m$, ont un wronskien nul sur $U$. Elles sont $m-2$ fois dérivables. L'hypothèse de récurrence fournit un sous-intervalle ouvert non vide $J$ de $U$ et des constantes $\lambda_2,\ldots,\lambda_m$ non toutes nulles telles que

$$\sum_{j=2}^m\lambda_j\left(\frac{f_j}{f_1}\right)'=0\quad\text{sur }J.$$

La somme des quotients ainsi pondérés est constante, de valeur $c$, sur $J$. En multipliant par $f_1$, on obtient $\sum_{j=2}^m\lambda_j f_j-cf_1=0$ sur $J$. **Les restrictions y sont liées**, ce qui clôt la récurrence.

### Q9
#### Solution

Toute combinaison linéaire non triviale des $f_j$ possède un développement non nul : sinon, les fonctions coïncidant avec leurs séries sur $I$, cette combinaison y serait nulle.

Pour $n=2$, si les ordres sont distincts, la matrice identité convient. S'ils sont égaux, notons $c_1,c_2$ les premiers coefficients non nuls. Remplaçons $f_2$ par $f_2-(c_2/c_1)f_1$. Par liberté, cette fonction est non nulle ; son ordre est strictement supérieur à celui de $f_1$.

En général, plaçons en première position une fonction d'ordre minimal $d$. À chacune des suivantes, retranchons le multiple de cette première fonction qui annule son coefficient de degré $d$. Les fonctions restantes sont non nulles, car ces opérations préservent la liberté, et leurs ordres sont strictement supérieurs à $d$. En itérant sur les colonnes restantes, on obtient des ordres strictement croissants. Les permutations et soustractions effectuées correspondent à des multiplications à droite par des matrices inversibles réelles. Leur produit $A$ convient donc aussi sur $\mathbb C$ :

$$\boxed{(f_1,\ldots,f_n)A=(g_1,\ldots,g_n),\qquad d_1<\cdots<d_n}$$

### Q10
#### Solution

Notons $c_j$ le coefficient initial de $g_j$ et posons $s=\sum_{j=1}^n d_j-B_n$. Puisque $d_j\ge n-1$, la dérivation terme à terme fournit, pour $0\le r<n$,

$$g_j^{(r)}(x)=x^{d_j-r}\big(c_j(d_j)_r+O(x)\big).$$

Pour $x\ne0$, extrayons $x^{d_j}$ de chaque colonne $j$ et $x^{-r}$ de chaque ligne $r$. Le déterminant restant tend vers celui de la matrice de coefficients $c_j(d_j)_r$, soit, d'après Q1,

$$C=V(d_1,\ldots,d_n)\prod_{j=1}^n c_j.$$

Les ordres sont distincts et les $c_j$ sont réels non nuls pour le changement de base choisi. Donc $C$ est réel non nul et

$$\boxed{W_n(g_1,\ldots,g_n)(x)=Cx^s(1+o(1))}$$

### Q11
#### Solution

Choisissons $a\in\mathbb N$ tel que tous les $d_j+a$ soient au moins $n-1$. Les fonctions $h_j=x^ag_j$ ont pour ordres $d_j+a$ et pour coefficients initiaux $c_j$. La translation des ordres ne change pas le Vandermonde, dont les facteurs sont leurs différences. La Q10 donne donc

$$W_n(h_1,\ldots,h_n)(x)=Cx^{s+na}(1+o(1)).$$

Or, par Q3, ce wronskien est $x^{na}W_n(g_1,\ldots,g_n)$. En simplifiant pour $x\ne0$, **on obtient la formule (1) sans condition supplémentaire sur les ordres.**

### Q12
#### Solution

La matrice $A$ étant constante, la matrice des dérivées des $g_j$ est $M_n(f_1,\ldots,f_n)A$. Par conséquent,

$$W_n(f_1,\ldots,f_n)(x)=\frac{C}{\det A}x^s(1+o(1)).$$

Le coefficient est non nul. **Le wronskien ne s'annule donc pas dans un voisinage épointé de $0$** et n'est pas identiquement nul au voisinage de $0$. Il peut s'annuler en $0$ si $s>0$.

## Partie C — Problème de Waring sur $\mathbb C[X]$

### Q13
#### Solution

Si $P$ a pour terme dominant $cX^d$ avec $d\ge1$, le binôme de Newton montre que $\Delta P$ a pour terme dominant $dcX^{d-1}$. Après $n-1$ différences, il vient donc

$$\boxed{\Delta^{n-1}(X^n)=aX+b,\qquad a=n!}$$

Soit $T$ l'opérateur de translation $P(X)\mapsto P(X+1)$. En développant $(T-\mathrm{Id})^{n-1}$, et en posant $u_j=(-1)^{n-1-j}\binom{n-1}{j}$, on obtient

$$aY+b=\sum_{j=0}^{n-1}u_j(Y+j)^n.$$

Substituons $Y=(X-b)/a$. Pour chaque $j$, choisissons $\alpha_j\in\mathbb C$ tel que $\alpha_j^n=u_j$. Alors

$$X=\sum_{j=0}^{n-1}\left[\alpha_j\left(\frac{X-b}{a}+j\right)\right]^n.$$

Il existe donc une représentation à $n$ termes ; **le minimum $k(n)$ existe et $k(n)\le n$.**

### Q14
#### Solution

Partons d'une identité $Y=\sum_{j=1}^{k(n)}f_j(Y)^n$. La substitution $Y=g(X)$ donne

$$\boxed{g(X)=\sum_{j=1}^{k(n)}\big(f_j(g(X))\big)^n}$$

Les $g_j=f_j\circ g$ sont bien des polynômes complexes.

### Q15
#### Solution

La Q13 donne $k(2)\le2$. Or le carré d'un polynôme non nul a un degré pair et ne peut être égal à $X$. Ainsi,

$$\boxed{k(2)=2}$$

### Q16
#### Solution

Notons $k=k(n)$ et $F_i=f_i^n$ dans la représentation minimale donnée. Remplaçons la première colonne du wronskien $Z_1$ par la somme de toutes les colonnes : le déterminant est inchangé et cette colonne est celle de $X$. Ainsi $Z_1=Z_2$.

Montrons que les $F_i$ sont libres sur $\mathbb C$. Dans le cas contraire, soit une relation $\sum_i\lambda_iF_i=0$ avec $\lambda_j\ne0$. En la divisant par $\lambda_j$ et en la retranchant de la représentation de $X$, il vient

$$X=\sum_{i\ne j}\left(1-\frac{\lambda_i}{\lambda_j}\right)f_i^n.$$

Chaque coefficient possède une racine $n$-ième complexe, ce qui donne une représentation à au plus $k-1$ termes, impossible.

La preuve de Q9–Q12 s'applique aux polynômes à coefficients complexes : l'élimination sur les coefficients se fait sur $\mathbb C$, puis le produit des coefficients initiaux par le Vandermonde des ordres distincts est encore non nul. Le wronskien de cette famille libre n'est donc pas identiquement nul :

$$\boxed{Z_1=Z_2\not\equiv0}$$

### Q17
#### Solution

Dans chaque terme de la dérivée d'ordre $r$ du produit des $n$ facteurs $f_i$, au plus $r$ facteurs ont été dérivés. Pour $0\le r\le k-1$, cette dérivée est donc divisible par $f_i^{n-r}$ et, en particulier, par $f_i^{n-k+1}$, puisque $k\le n$. On extrait ce dernier facteur de toute la colonne $i$ de $Z_1$, d'où

$$\boxed{\prod_{i=1}^{k}f_i^{\,n-k+1}\mid Z_1}$$

### Q18
#### Solution

Dans $Z_2$, posons $P_1=X$ et $P_i=f_i^n$ pour $i\ge2$. Tous les $f_i$ sont non nuls par minimalité. Chaque produit non nul du développement du déterminant utilise une dérivée de chaque $P_i$ et utilise une fois chacun des ordres $0,\ldots,k-1$. Son degré est donc $\sum_i\deg P_i-B_k$. Le degré de la somme ne peut être supérieur, d'où

$$\boxed{\deg Z_2\le 1+n\sum_{i=2}^k\deg f_i-\frac{k(k-1)}2}$$

### Q19
#### Solution

Posons $S=\sum_{i=1}^k\deg f_i$. Par Q17 et puisque $Z_1$ est non nul, son degré est au moins $(n-k+1)S$. Par Q16 et Q18, on en déduit

$$(n-k+1)S\le 1+n(S-\deg f_1)-B_k.$$

En isolant le terme distingué, on obtient

$$\boxed{n\deg f_1\le (k-1)\sum_{i=1}^k\deg f_i-\frac{k(k-1)}2+1}$$

### Q20
#### Solution

En permutant les polynômes de la représentation, la Q19 vaut avec tout $f_i$ à la place de $f_1$. Sommons ces $k$ inégalités :

$$nS\le k(k-1)S-k(B_k-1).$$

On a $S>0$, car $X$ n'est pas constant, et $k\ge2$, car $X$ ne peut être une puissance $n$-ième pour une raison de degré. Ainsi $B_k\ge1$, d'où $n\le k(k-1)$. Pour $n\ge3$, cela exclut $k=2$. Alors $k\ge3$ et $B_k-1>0$, de sorte que l'inégalité est stricte après division par $S$ :

$$\boxed{n<k(n)^2-k(n)\qquad(n\ge3)}$$

## Bilan

Le Vandermonde des ordres donne le premier coefficient non nul du wronskien dans une base adaptée de séries entières. Appliqué aux puissances d'une représentation minimale de $X$, ce critère permet de comparer deux estimations de degré du même polynôme non nul. On obtient $k(2)=2$ et, pour $n\ge3$, la borne stricte annoncée, avec dans tous les cas $k(n)\le n$.
