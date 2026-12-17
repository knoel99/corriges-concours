# ENS PC — Mathématiques 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, commune aux ENS de Paris, Lyon et Cachan, se déroule sans calculatrice. Elle étudie les enveloppes convexes et les intersections de boules fermées de $\mathbb R^3$. Les parties I et II établissent les outils communs aux deux applications. La partie III détermine la meilleure majoration du diamètre de la boule circonscrite à un ensemble fini. La partie IV, indépendante de la partie III, prolonge à $\mathbb R^3$ une application $1$-lipschitzienne définie sur un ensemble fini.

## I. Préliminaires

### Q1

#### Solution

Soient $s,t\in\pi_j(F)$ et choisissons $x,y\in F$ tels que $\pi_j(x)=s$ et $\pi_j(y)=t$. Pour $\lambda\in[0,1]$, le point $(1-\lambda)x+\lambda y$ appartient à $\operatorname{co}_2(F)=F$. Par linéarité de $\pi_j$, son image est $(1-\lambda)s+\lambda t$. **Ainsi $\pi_j(F)$ est un intervalle**, éventuellement vide.

### Q2

#### Solution

Si $x\in\operatorname{co}_p(F)$, on complète sa représentation jusqu'à $q$ termes en répétant l'un des $p$ points avec des coefficients nuls. La somme des coefficients et le barycentre sont inchangés. Ainsi **$\operatorname{co}_p(F)\subseteq\operatorname{co}_q(F)$**.

### Q3

#### Solution

Soit $x\in\operatorname{co}(\operatorname{co}(F))$. Écrivons $x=\sum_{i=1}^m\lambda_i y^i$ avec les $y^i$ dans $\operatorname{co}(F)$ et les $\lambda_i$ positifs ou nuls de somme $1$. Pour chaque $i$, écrivons $y^i=\sum_{k=1}^{m_i}\mu_{ik}x^{ik}$ avec les $x^{ik}$ dans $F$ et les $\mu_{ik}$ positifs ou nuls de somme $1$. Alors

$$x=\sum_{i=1}^m\sum_{k=1}^{m_i}\lambda_i\mu_{ik}x^{ik}.$$

Les produits $\lambda_i\mu_{ik}$ sont positifs ou nuls et leur somme vaut $\sum_i\lambda_i=1$. D'où $x\in\operatorname{co}(F)$. L'inclusion inverse vient de $\operatorname{co}_1(\operatorname{co}(F))=\operatorname{co}(F)$. Ainsi **$\operatorname{co}(\operatorname{co}(F))=\operatorname{co}(F)$**.

### Q4

#### Solution

**(a)** La somme porte sur les indices $1$ à $p$. Puisque les $\mu_j$ sont de somme nulle et non tous nuls, il en existe au moins un strictement négatif. Posons

$$t=\min_{\mu_j<0}\frac{\lambda_j}{-\mu_j}.$$

Ce nombre est positif ou nul. Si $\mu_j\ge0$, alors $\lambda_j+t\mu_j\ge0$. Si $\mu_j<0$, cette inégalité découle de $t\le\lambda_j/(-\mu_j)$. Pour un indice qui réalise le minimum, **$\lambda_j+t\mu_j=0$**.

**(b)** Écrivons $x\in\operatorname{co}_5(F)$ sous la forme $x=\sum_{i=1}^5\lambda_i x^i$. Prenons une relation de dépendance affine $(\alpha_i)_{i=1}^5$ entre les $x^i$. D'après (a), on peut choisir $t$ de sorte que les nouveaux coefficients $\lambda'_i=\lambda_i+t\alpha_i$ soient positifs ou nuls et que l'un d'eux s'annule. Les deux égalités de la dépendance affine donnent

$$\sum_{i=1}^5\lambda'_i=1.$$

$$\sum_{i=1}^5\lambda'_i x^i=x.$$

On omet un terme de coefficient nul, ce qui donne $x\in\operatorname{co}_4(F)$. L'inclusion inverse résulte de Q2, d'où **$\operatorname{co}_5(F)=\operatorname{co}_4(F)$**.

**(c)** Dans une combinaison à $p>4$ termes, soit $s$ la somme des cinq premiers poids. Si $s=0$, ces cinq termes sont de poids nuls et l'on en supprime au moins un. Si $s>0$, on normalise les cinq premiers poids en les divisant par $s$. On représente le barycentre ainsi obtenu à l'aide de quatre points par (b), puis on multiplie les nouveaux poids par $s$. La somme des poids et la combinaison initiale sont conservées, avec au plus $p-1$ termes. En itérant puis, au besoin, en utilisant Q2, toute combinaison appartient à $\operatorname{co}_4(F)$. Par définition de $\operatorname{co}(F)$, **$\operatorname{co}(F)=\operatorname{co}_4(F)$**.

### Q5

#### Solution

**(a)** L'énoncé requiert $K$ non vide, car aucun $\hat a\in K$ n'existe si $K=\varnothing$. Sur le compact non vide $K$, la fonction continue $v\mapsto\|v-a\|$ atteint son minimum en un point **$\hat a\in K$**.

**(b)** Soit $y\in K$. Pour $t\in[0,1]$, le point $\hat a+t(y-\hat a)$ est dans $K$. La fonction $t\mapsto\|\hat a-a+t(y-\hat a)\|^2$ est donc minimale en $t=0$ sur $[0,1]$. Sa dérivée à droite en ce point est positive ou nulle, d'où

$$\boxed{\langle y-\hat a,\hat a-a\rangle\ge0.}$$

**(c)** Posons $d=\|\hat a-a\|>0$ et $u=(\hat a-a)/d$. Pour tout $y\in K$, (b) donne $\langle u,y\rangle\ge\langle u,\hat a\rangle$. L'infimum est atteint en $\hat a$, et

$$\inf_{y\in K}\langle u,y\rangle=\langle u,a\rangle+d.$$

**Le vecteur $u$ est unitaire et réalise la séparation stricte demandée.**

## II. Un lemme technique

### Q1

#### Solution

Pour $0\le s<t$ et tout $(a,r)\in P$, on a $B(a;rs)\subseteq B(a;rt)$. On intersecte ces inclusions sur $P$ et on obtient **$Y_s\subseteq Y_t$**.

### Q2

#### Solution

$Y_t$ est une intersection de fermés et il est borné, car $P$ est non vide et $Y_t$ est inclus dans l'une des boules de l'intersection. **Il est compact dans $\mathbb R^3$.**

### Q3

#### Solution

Pour $y,z\in Y_t$, $\lambda\in[0,1]$ et $(a,r)\in P$, l'inégalité triangulaire donne

$$\|(1-\lambda)y+\lambda z-a\|\le (1-\lambda)\|y-a\|+\lambda\|z-a\|.$$

Le second membre est au plus $rt$. On obtient $\operatorname{co}_2(Y_t)\subseteq Y_t$, et l'inclusion inverse vient de Q2 de la partie I. D'après I.1, $\pi_j(Y_t)$ est un intervalle. Comme $\pi_j$ est continue et $Y_t$ compact, **$\pi_j(Y_t)$ est un intervalle compact**, éventuellement vide.

### Q4

#### Solution

La fonction $(a,r)\mapsto\|a\|/r$ est continue sur le compact non vide $P$ puisque $r>0$. Soit $T$ son maximum. Pour tout $(a,r)\in P$, on a $\|a\|\le rT$, donc **$0\in Y_T$**.

### Q5

#### Solution

L'identité du parallélogramme appliquée à $y-a$ et $z-a$ donne

$$\left\|\frac{y+z}{2}-a\right\|^2+\left\|\frac{y-z}{2}\right\|^2=\frac{\|y-a\|^2+\|z-a\|^2}{2}.$$

Comme $y$ et $z$ appartiennent à $B(a;rt)$, **ce dernier membre est majoré par $r^2t^2$**.

### Q6

#### Solution

Si $t>c$, la définition de l'infimum fournit un paramètre inférieur à $t$ pour lequel l'intersection est non vide. Ainsi $Y_t\ne\varnothing$ par croissance. Soient $y,z\in Y_t$, $d=\|y-z\|$ et $m=(y+z)/2$. Le maximum $r_+$ existe par compacité de $P$. Par Q5, $d^2/4\le r^2t^2$ pour tout $(a,r)\in P$, donc $d^2/(4r_+^2)\le t^2$. Posons

$$s=\sqrt{t^2-\frac{d^2}{4r_+^2}}.$$

Pour tout $(a,r)\in P$, Q5 et $r\le r_+$ donnent

$$\|m-a\|^2\le r^2t^2-\frac{d^2}{4}.$$

$$r^2t^2-\frac{d^2}{4}\le r^2s^2.$$

Ainsi $m\in Y_s$ et $s\ge c$. On isole $d$ et on prend la borne supérieure sur $y,z$ pour obtenir

$$\boxed{\operatorname{diam}(Y_t)\le 2r_+\sqrt{t^2-c^2}.}$$

### Q7

#### Solution

Fixons $j$ et posons $I_n=\pi_j(Y_{c+1/n})$ pour $n\ge1$. Ces intervalles compacts non vides sont emboîtés. En prenant un point dans chacun et en extrayant une sous-suite convergente dans $I_1$, on obtient une limite appartenant à chaque $I_n$, car les $I_n$ sont fermés et emboîtés. Leur intersection est aussi celle des $\pi_j(Y_t)$ pour $t>c$, puisque, pour chaque $t>c$, il existe $n$ tel que $c+1/n<t$. Enfin,

$$\operatorname{diam}(I_n)\le 2r_+\sqrt{(c+1/n)^2-c^2}.$$

En effet, une différence de coordonnées est majorée en valeur absolue par la distance entre les points correspondants, puis on applique Q6. Ce majorant tend vers zéro, donc **l'intersection est un singleton $\{x_j\}$**.

### Q8

#### Solution

Pour $t>c$, les réels $\pi_j(y_t)$ et $x_j$ appartiennent tous deux à $\pi_j(Y_t)$. D'après Q6, pour chaque $j$,

$$|\pi_j(y_t)-x_j|\le 2r_+\sqrt{t^2-c^2}.$$

Ainsi $y_t$ tend vers $x=(x_1,x_2,x_3)$ lorsque $t$ tend vers $c$ par valeurs supérieures. Pour tout $(a,r)\in P$, on passe à la limite dans $\|y_t-a\|\le rt$ et l'on obtient $\|x-a\|\le rc$. Donc $x\in Y_c$. Réciproquement, tout point de $Y_c$ appartient à tous les $Y_t$ pour $t>c$ et a par Q7 les coordonnées de $x$. **On a $Y_c=\{x\}$.**

### Q9

#### Solution

**(a)** Puisque $u$ est unitaire et $\varepsilon\ne0$, le point $b-\varepsilon u$ est distinct de $b$. Il est donc extérieur à $Y_c=\{b\}$. Une boule de l'intersection l'exclut, tandis qu'elle contient $b$. Pour le couple $(a_\varepsilon,r_\varepsilon)\in P$ correspondant, on a

$$\|b-a_\varepsilon\|\le r_\varepsilon c.$$

$$r_\varepsilon c<\|b-\varepsilon u-a_\varepsilon\|.$$

**(b)** Pour $\varepsilon_n=1/n$, on extrait par finitude une sous-suite sur laquelle le couple est constant, égal à $(a,r)$. En passant à la limite dans (a), on trouve **$\|b-a\|=rc$**. Par ailleurs, pour tout $\varepsilon>0$, la comparaison des carrés des deux distances dans (a) donne

$$2\langle u,b-a_\varepsilon\rangle<\varepsilon.$$

Sur la sous-suite retenue, on passe à la limite et on obtient **$\langle u,b-a\rangle\le0$**.

**(c)** La conclusion de (b) vaut aussi pour $P$ compact. Pour un $u$ unitaire fixé, on extrait de la suite des couples associés à $\varepsilon_n=1/n$ une sous-suite qui converge dans $P$ vers un couple $(a,r)$. Les deux limites de (b) s'appliquent par continuité et fournissent un $a\in Q$ tel que $\langle u,b-a\rangle\le0$.

$Q$ est non vide d'après cette propriété. C'est l'image par projection de la partie fermée de $P$ définie par $\|b-a\|=rc$, donc $Q$ est compact. Par I.4(c), $\operatorname{co}(Q)$ est l'image continue du produit de $Q^4$ et du simplexe compact des quatre poids positifs ou nuls de somme $1$. Par I.3, $\operatorname{co}(Q)$ est convexe. Si $b$ était extérieur à ce compact convexe, I.5(c) donnerait un vecteur unitaire $v$ avec $\langle v,b\rangle<\langle v,a\rangle$ pour tout $a\in Q$. Pour $u=-v$, cela contredirait l'existence d'un $a\in Q$ tel que $\langle u,b-a\rangle\le0$. Ainsi **$b\in\operatorname{co}(Q)$**.

## III. Application : la boule circonscrite

### Q1

#### Solution

Pour $P=S\times\{1\}$, compact non vide, la condition $y\in Y_t$ équivaut à $\|y-a\|\le t$ pour tout $a\in S$, donc à $S\subseteq B(y;t)$. Par II.8, **$B(b;c)$ est l'unique boule de rayon minimal contenant $S$**, où $c$ est le premier paramètre réalisable et $b$ l'unique point de $Y_c$.

### Q2

#### Solution

Pour $k\in\{0,1,2,3\}$, on développe

$$\sum_{j=0}^3\lambda_j\|x^k-x^j\|^2=2c^2-2\left\langle x^k,\sum_{j=0}^3\lambda_jx^j\right\rangle.$$

Le produit scalaire est nul. Le terme d'indice $j=k$ est nul et les autres distances sont au plus $R$, d'où

$$\boxed{2c^2\le (1-\lambda_k)R^2.}$$

Au moins un poids est supérieur ou égal à $1/4$, puisque les quatre poids ont pour somme $1$. En choisissant cet indice,

$$\boxed{c^2\le\frac38R^2.}$$

### Q3

#### Solution

Soient $b$ et $c$ le centre et le rayon de la boule circonscrite. D'après II.9(c) pour $P=S\times\{1\}$, puis I.4(c), $b$ est une combinaison convexe de quatre points $a^0,\ldots,a^3$ de $S$ situés à distance $c$ de $b$. Les vecteurs $x^i=a^i-b$ ont une combinaison convexe nulle, une norme $c$ et des distances mutuelles au plus $R=\operatorname{diam}(S)$. Par Q2, $c^2\le3R^2/8$. Le diamètre de la boule vaut $2c$, par l'inégalité triangulaire et le choix de deux points diamétralement opposés. Ainsi

$$\boxed{\operatorname{diam}(B(b;c))\le\sqrt{\frac32}\operatorname{diam}(S).}$$

### Q4

#### Solution

Prenons pour $S$ les quatre points $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$ et $(-1,-1,1)$. Ils ont pour somme le vecteur nul et pour norme $\sqrt{3}$. Deux points distincts diffèrent de $2$ en valeur absolue en exactement deux coordonnées, donc $\operatorname{diam}(S)=2\sqrt{2}$. Pour tout centre $z$, on développe les carrés et on utilise la somme nulle des sommets pour obtenir

$$\frac14\sum_{a\in S}\|a-z\|^2=3+\|z\|^2.$$

Au moins une des distances à $z$ vaut au moins $\sqrt{3}$, et $B(0;\sqrt{3})$ contient $S$. Le diamètre circonscrit vaut $2\sqrt{3}$. **Le rapport $\sqrt{3/2}$ est atteint par ce tétraèdre régulier.**

## IV. Prolongement des applications lipschitziennes

### Q1

#### Solution

La relation $\prec$ est réflexive puisque tout domaine est inclus dans lui-même et que la restriction à ce domaine conserve la fonction. Dans les deux sens à la fois, les inclusions donnent l'égalité des domaines, et l'égalité des restrictions donne celle des fonctions. Enfin, pour trois couples en relation successive, les inclusions se composent et la restriction au plus petit domaine s'obtient en deux étapes. **La relation est donc un ordre.**

### Q2

#### Solution

Posons $T_0=\bigcup_k S_k$. Pour $x\in T_0$, définissons $g_0(x)=f_k(x)$ pour un indice $k$ tel que $x\in S_k$. La valeur est indépendante de l'indice, puisque les couples sont croissants. Pour $x,y\in T_0$, un même $S_k$ contient $x$ et $y$, ce qui donne $\|g_0(y)-g_0(x)\|\le\|y-x\|$. Le couple $(g_0,T_0)$ est de classe $L$ et prolonge chaque $(f_k,S_k)$. Tout prolongement commun contient $T_0$ dans son domaine et coïncide avec $g_0$ sur $T_0$. **$(g_0,T_0)$ est le plus petit prolongement commun.**

### Q3

#### Solution

On suppose $F$ non vide pour utiliser les objets de la partie II. Si $F=\varnothing$, ceux-ci ne sont pas définis et l'intersection de (d) vaut directement $\mathbb R^3$.

**(a)** Comme $\xi\notin F$, le $P$ de l'énoncé est fini non vide et ses rayons de base sont strictement positifs. Par II.9(c) puis I.4(c), $b$ est une combinaison convexe de quatre centres de contact. En choisissant pour chacun un antécédent $x^i\in F$ qui fournit un couple actif de $P$, on obtient des coefficients $\lambda_i\ge0$ de somme $1$ tels que

$$b=\sum_{i=1}^4\lambda_i g(x^i).$$

Pour chaque indice $i$, le contact donne

$$\|b-g(x^i)\|=c\|x^i-\xi\|.$$

**(b)** Pour quatre vecteurs $v_i$, le développement des carrés et $\sum_i\lambda_i=1$ donnent

$$\sum_{i,j=1}^4\lambda_i\lambda_j\|v_i-v_j\|^2=2\sum_{i=1}^4\lambda_i\|v_i\|^2-2\left\|\sum_{i=1}^4\lambda_i v_i\right\|^2.$$

Pour $v_i=g(x^i)-b$, le dernier terme est nul d'après (a). On trouve

$$\boxed{2\sum_{i=1}^4\lambda_i\|b-g(x^i)\|^2=\sum_{i,j=1}^4\lambda_i\lambda_j\|g(x^i)-g(x^j)\|^2.}$$

**(c)** Posons $u_i=x^i-\xi$ et $D=\sum_{i,j=1}^4\lambda_i\lambda_j\|x^i-x^j\|^2$. Par (b), les égalités de contact et le caractère $1$-lipschitzien de $g$ donnent

$$2c^2\sum_{i=1}^4\lambda_i\|u_i\|^2\le D.$$

L'identité de (b), appliquée aux $u_i$, réécrit le membre de gauche et donne

$$\boxed{2c^2\left\|\sum_{i=1}^4\lambda_i(x^i-\xi)\right\|^2+c^2 D\le D.}$$

**(d)** Posons $A=\sum_{i=1}^4\lambda_i\|x^i-\xi\|^2$. Comme aucun $x^i$ n'est égal à $\xi$ et qu'au moins un poids est strictement positif, on a $A>0$. L'identité de (b) appliquée aux $u_i$ donne

$$2A=D+2\left\|\sum_{i=1}^4\lambda_i u_i\right\|^2.$$

Avec (c), on obtient les deux inégalités

$$2c^2 A\le D.$$

$$D\le 2A.$$

D'où **$c\le1$**. Comme $b\in Y_c$ et $Y_c\subseteq Y_1$, on a

$$\boxed{b\in\bigcap_{x\in F}B(g(x);\|x-\xi\|).}$$

**L'intersection demandée est non vide.**

### Q4

#### Solution

**(a)** Choisissons $\xi\notin S$ et posons $T=S\cup\{\xi\}$. Si $S$ est non vide, choisissons $z$ dans l'intersection de Q3(d) pour $(g,F)=(f,S)$. Si $S=\varnothing$, prenons $z=0$. Définissons $g$ sur $T$ par $g|_S=f$ et $g(\xi)=z$. Pour toute paire formée de $\xi$ et de $x\in S$, on a $\|g(\xi)-g(x)\|\le\|\xi-x\|$ par le choix de $z$. Les paires dans $S$ satisfont déjà la condition. **$(g,T)$ est de classe $L$ et prolonge strictement $(f,S)$.**

**(b)** Énumérons $\mathbb Q^3$ par une suite $(q_k)_{k\ge1}$. Partons de $(f_0,S_0)=(f,S)$ et construisons des prolongements successifs de classe $L$ sur $S_k=S\cup\{q_1,\ldots,q_k\}$. Si $q_k\in S_{k-1}$, on garde la fonction. Sinon, on applique la construction de (a) en choisissant $\xi=q_k$. Par Q2, on obtient une fonction $g$ de classe $L$ sur $T_0=S\cup\mathbb Q^3$ qui prolonge $f$.

Pour $x\in\mathbb R^3$, soit $(x_n)$ une suite de $T_0$ convergeant vers $x$. La suite $(g(x_n))$ est de Cauchy par l'inégalité lipschitzienne, donc elle converge dans $\mathbb R^3$. Sa limite est indépendante de la suite choisie, car, si $x'_n\to x$ aussi, $\|g(x_n)-g(x'_n)\|\le\|x_n-x'_n\|\to0$. On définit $h(x)$ par cette limite. Une suite constante montre $h|_{T_0}=g$. Pour $x,y\in\mathbb R^3$, en passant à la limite dans l'inégalité pour deux suites de $T_0$ convergeant respectivement vers $x$ et $y$, on obtient

$$\boxed{\|h(x)-h(y)\|\le\|x-y\|.}$$

**Ainsi $h$ est un prolongement $1$-lipschitzien de $f$ à $\mathbb R^3$.**

## Bilan

La réduction des combinaisons convexes à quatre points et la séparation par le point le plus proche décrivent le premier point commun des boules à partir de leurs contraintes actives. Les mêmes contacts donnent la borne optimale $\sqrt{3/2}\operatorname{diam}(S)$ dans la partie III et rendent possible l'ajout d'un point dans la partie IV. Le prolongement à l'espace entier repose ensuite sur la densité de $\mathbb Q^3$ et la complétude de $\mathbb R^3$.
