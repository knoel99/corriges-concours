# Centrale-Supélec MP — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/23c6bfee059e59bcc585b9aaff9b97cc2dd3b71d#diff-2eceb6f102d560267926e0223914476d2c069ba3b5643d86cad6149cb0e4a6c8) |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures, comporte 49 questions. Après deux préliminaires, la partie II étudie les formes bilinéaires antisymétriques non dégénérées et leurs endomorphismes symplectiques. La partie III démontre de deux façons qu’une matrice symplectique réelle est de déterminant 1. La partie IV compare les contraintes de plongement d’une boule imposées par la conservation du déterminant et par celle de la forme symplectique standard.

## Partie I — Préliminaires

### Q1
#### Solution

Soit $e_i$ la $i$-ième colonne de la base canonique. Pour $X=e_i$ et $Y=e_j$, l’hypothèse donne $a_{ij}=b_{ij}$. Ceci valant pour tout couple d’indices, **$A=B$.**

### Q2
#### Solution

La matrice $H=M^\top M$ est symétrique réelle. Pour toute colonne réelle $X\ne 0$, l’inversibilité de $M$ donne
$$X^\top H X=\|MX\|^2>0.$$
Le théorème spectral fournit une base orthonormée de vecteurs propres réels de $H$. Pour un tel vecteur unitaire $X$ associé à $\lambda$, le membre de gauche vaut $\lambda$ : **toutes les valeurs propres sont strictement positives.**

Écrivons $H=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^\top$ avec $P$ orthogonale. La matrice
$$S=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^\top$$
est symétrique, à valeurs propres strictement positives, et vérifie **$S^2=M^\top M$.**

## Partie II — Objets symplectiques

## II.A — Structure d’espace vectoriel symplectique réel

### Q3
#### Solution

Par antisymétrie, $\omega(x,x)=-\omega(x,x)$. Le corps étant $\mathbb R$, **$\omega(x,x)=0$ pour tout $x\in E$.**

### Q4
#### Solution

Pour chaque $y\in F$, l’application $\omega(\cdot,y)$ est linéaire. L’ensemble
$$F^\omega=\bigcap_{y\in F}\ker\omega(\cdot,y)$$
est donc **un sous-espace vectoriel de $E$.**

### Q5
#### Solution

**Non.** Prenons $F=\mathbb R a$ avec $a\ne 0$. Par Q3 et bilinéarité, $\omega$ s’annule sur $F^2$. Ainsi $F\subset F^\omega$, et l’intersection contient $a$.

### Q6
#### Solution

La bilinéarité assure la linéarité de $d_\omega:E\to E^*$, où $E^*=\mathcal L(E,\mathbb R)$. Son noyau est nul par non-dégénérescence.

Pour tout espace réel $H$ de dimension finie $d$, l’évaluation sur les vecteurs d’une base définit un isomorphisme de $\mathcal L(H,\mathbb R)$ sur $\mathbb R^d$. En effet, les $d$ valeurs sur la base déterminent une unique forme linéaire et peuvent être choisies arbitrairement. Ainsi $\dim E^*=\dim E$ et **$d_\omega$ est un isomorphisme.**

### Q7
#### Solution

Soit $G$ un supplémentaire de $F$ dans $E$. Pour $h\in F^*$, on définit une forme linéaire sur $E$ par $\ell(y+z)=h(y)$ pour $y\in F$ et $z\in G$. Sa restriction à $F$ est $h$ : **$r_F$ est surjective.**

### Q8
#### Solution

Le noyau de $r_F\circ d_\omega$ est l’ensemble des $x$ tels que $\omega(x,y)=0$ pour tout $y\in F$, soit **$F^\omega$.** Par Q6 et Q7, la composée est surjective sur $F^*$. Le théorème du rang donne
$$\boxed{\dim F^\omega=\dim E-\dim F}$$

### Q9
#### Solution

La restriction $\omega_F$ est bilinéaire et antisymétrique. Son noyau dans le premier argument est $F\cap F^\omega$. Sa non-dégénérescence équivaut donc à la nullité de cette intersection. Comme les dimensions de $F$ et de $F^\omega$ ont pour somme $\dim E$ par Q8,
$$\boxed{\omega_F\text{ est symplectique}\iff E=F\oplus F^\omega}$$

## II.B — Structure symplectique standard sur $\mathbb R^n$

### Q10
#### Solution

Écrivons $x=\sum_i x_i e_i$ et $y=\sum_j y_j e_j$. Par bilinéarité,
$$\begin{aligned}
\omega(x,y)&=\sum_{i,j=1}^n x_i\,\omega(e_i,e_j)\,y_j\\
&=X^\top\Omega Y.
\end{aligned}$$

### Q11
#### Solution

L’antisymétrie donne $\Omega_{ji}=-\Omega_{ij}$, donc **$\Omega^\top=-\Omega$.** Si $\Omega^\top X=0$, alors $X^\top\Omega Y=0$ pour toute colonne $Y$. Par Q10 et non-dégénérescence, $X=0$. La matrice carrée $\Omega^\top$ est donc inversible, et **$\Omega$ aussi.**

### Q12
#### Solution

Le déterminant est invariant par transposition :
$$\begin{aligned}
\det\Omega&=\det\Omega^\top\\
&=\det(-\Omega)\\
&=(-1)^n\det\Omega.
\end{aligned}$$
Comme $\det\Omega\ne 0$, **$n$ est pair.**

### Q13
#### Solution

Dans la suite, $n=2m$. La matrice $J=\begin{pmatrix}0&-I_m\\ I_m&0\end{pmatrix}$ vérifie $J^\top=-J$ et $J^2=-I_n$. La forme $b_s(x,y)=X^\top JY$ est bilinéaire et, par transposition du scalaire, antisymétrique. Si $b_s(x,\cdot)=0$, alors
$$0=b_s(x,-j(x))=\|x\|^2.$$
Ainsi $x=0$ : **$b_s$ est symplectique.**

## II.C — Endomorphismes et matrices symplectiques réels

### Q14
#### Solution

Pour $x\in E_\lambda(u)$ et $y\in E_\mu(u)$, la conservation de la forme donne
$$\omega(x,y)=\omega(u(x),u(y))=\lambda\mu\,\omega(x,y).$$
Si $\lambda\mu\ne1$, alors $\omega(x,y)=0$ : **les deux sous-espaces propres sont $\omega$-orthogonaux.**

### Q15
#### Solution

La conservation de $b_s$ par $u$ s’écrit, pour toutes colonnes $X,Y$,
$$X^\top M^\top JMY=X^\top JY.$$
D’après Q1, cela équivaut à **$M^\top JM=J$.**

### Q16
#### Solution

En prenant les déterminants de $M^\top JM=J$ et en utilisant l’inversibilité de $J$, on trouve $(\det M)^2=1$. En particulier, $M$ est inversible. L’identité est symplectique. Pour $M,N$ symplectiques,
$$\begin{aligned}
(MN)^\top J(MN)&=N^\top(M^\top JM)N\\
&=J.
\end{aligned}$$
En multipliant la relation de $M$ à gauche par $(M^{-1})^\top$ et à droite par $M^{-1}$, on obtient celle de $M^{-1}$. Ainsi **$\mathrm{Sp}_n(\mathbb R)$ est un sous-groupe de $\mathrm{GL}_n(\mathbb R)$.**

Comme $J^\top J=I_n$, on a $J^\top JJ=J$ : **$J$ appartient au groupe.** Enfin la relation de $M$ donne $M^\top=JM^{-1}J^{-1}$, produit de matrices symplectiques. D’où **la stabilité par transposition.**

### Q17
#### Solution

Pour $M=\begin{pmatrix}A&B\\ C&D\end{pmatrix}$, on obtient
$$M^\top JM=
\begin{pmatrix}
C^\top A-A^\top C&C^\top B-A^\top D\\
D^\top A-B^\top C&D^\top B-B^\top D
\end{pmatrix}.$$
Les blocs diagonaux sont nuls si et seulement si $A^\top C$ et $B^\top D$ sont symétriques. Le bloc supérieur droit vaut $-I_m$ si et seulement si $A^\top D-C^\top B=I_m$ ; le bloc inférieur gauche est alors $I_m$ par transposition. **Ces trois conditions sont donc nécessaires et suffisantes.**

## Partie III — Déterminant d’une matrice symplectique réelle

## III.A — Le cas de la dimension 2

### Q18
#### Solution

Pour $m=1$, les conditions de symétrie de Q17 sont automatiques. La dernière condition sur $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ s’écrit $ad-cb=1$, d’où
$$\boxed{\mathrm{Sp}_2(\mathbb R)=\mathrm{SL}_2(\mathbb R)}$$

## III.B — Commutant de $J$

### Q19
#### Solution

Avec les blocs de Q17, les produits sont
$$\begin{aligned}
JM&=\begin{pmatrix}-C&-D\\ A&B\end{pmatrix},\\
MJ&=\begin{pmatrix}B&-A\\ D&-C\end{pmatrix}.
\end{aligned}$$
Ils sont égaux si et seulement si $D=A$ et $B=-C$. **Les matrices du commutant sont exactement** les matrices $\begin{pmatrix}U&-V\\V&U\end{pmatrix}$, avec $U,V\in\mathcal M_m(\mathbb R)$.

### Q20
#### Solution

Notons $I=I_m$ et $T=\begin{pmatrix}I&0\\ \mathrm iI&I\end{pmatrix}$. Son inverse s’obtient en changeant $\mathrm i$ en $-\mathrm i$. Pour $M$ sous la forme de Q19,
$$TMT^{-1}=\begin{pmatrix}U+\mathrm iV&-V\\0&U-\mathrm iV\end{pmatrix}.$$
Les deux blocs diagonaux sont conjugués. En prenant le déterminant de cette matrice triangulaire par blocs, on trouve
$$\boxed{\det M=|\det(U+\mathrm iV)|^2\ge 0}$$

## III.C — Décomposition polaire d’une matrice symplectique réelle

### Q21
#### Solution

$\mathrm{OSp}_n(\mathbb R)$ est un sous-groupe comme intersection des groupes orthogonal et symplectique. Les applications $M\mapsto M^\top JM$ et $M\mapsto M^\top M$ sont continues ; les égalités qui définissent l’intersection en font un fermé de $\mathcal M_n(\mathbb R)$. Il est borné car, pour toute matrice orthogonale, la somme des carrés des normes des colonnes vaut $n$. En dimension finie, ce fermé borné est compact : **$\mathrm{OSp}_n(\mathbb R)$ est un sous-groupe compact.**

### Q22
#### Solution

Pour $M\in\mathrm{OSp}_n(\mathbb R)$, on a $M^\top=M^{-1}$. La relation symplectique devient $M^{-1}JM=J$, donc $JM=MJ$. Ainsi **$\mathrm{OSp}_n(\mathbb R)\subset\mathcal C_J$.**

### Q23
#### Solution

Par Q20 et Q22, $\det M\ge0$ pour $M\in\mathrm{OSp}_n(\mathbb R)$. Comme $(\det M)^2=1$ par Q16, **$\det M=1$.**

### Q24
#### Solution

Par Q16, $S^2=M^\top M$ est symplectique. Soit $(v_i)$ une base propre de $S$, de valeurs propres $\sigma_i>0$. La conservation de $b_s$ par $S^2$ donne
$$(\sigma_i^2\sigma_j^2-1)b_s(v_i,v_j)=0.$$
Le facteur $\sigma_i\sigma_j+1$ étant non nul, il reste $(\sigma_i\sigma_j-1)b_s(v_i,v_j)=0$. Autrement dit, $b_s(Sv_i,Sv_j)=b_s(v_i,v_j)$ pour tous $i,j$. Par bilinéarité, la conservation vaut sur tout l’espace : **$S$ est symplectique.**

### Q25
#### Solution

Les valeurs propres de $S$ étant strictement positives, $S$ est inversible. Par Q16 et Q24, $O=MS^{-1}$ est symplectique. Comme $S^{-1}$ est symétrique,
$$\begin{aligned}
O^\top O&=S^{-1}M^\top M S^{-1}\\
&=S^{-1}S^2S^{-1}\\
&=I_n.
\end{aligned}$$
Ainsi **$O\in\mathrm{OSp}_n(\mathbb R)$.**

### Q26
#### Solution

Le déterminant de $S$, produit de ses valeurs propres, est positif. Comme $S$ est symplectique, Q16 donne alors $\det S=1$. Par Q23, $\det O=1$. La factorisation $M=OS$ donne donc **$\det M=1$.**

## III.D — Génération du groupe symplectique par les transvections symplectiques

## III.D.1) Transvection symplectique

### Q27
#### Solution

La forme linéaire $\ell=\lambda\omega(a,\cdot)$ vérifie $\ell(a)=0$. Ainsi $\tau_a^\lambda(x)=x+\ell(x)a$ est une transvection au sens de l’énoncé. Dans le développement de $\omega(\tau_a^\lambda(x),\tau_a^\lambda(y))$, le terme en $\lambda^2$ est nul car $\omega(a,a)=0$. La somme des termes en $\lambda$ est
$$\lambda\omega(a,y)\big(\omega(x,a)+\omega(a,x)\big)=0.$$
Il reste $\omega(x,y)$ : **la transvection est symplectique.**

### Q28
#### Solution

Puisque $\omega(a,a)=0$, on a $\omega(a,\tau_a^\lambda(x))=\omega(a,x)$. La seconde transvection ajoute donc $\mu\omega(a,x)a$ au vecteur déjà obtenu :
$$\boxed{\tau_a^\mu\circ\tau_a^\lambda=\tau_a^{\lambda+\mu}}$$

### Q29
#### Solution

Complétons $a$ en une base de $E$. La transvection fixe $a$ et ajoute à tout autre vecteur de la base un multiple de $a$. Sa matrice est triangulaire supérieure à diagonale unité. Ainsi **$\det(\tau_a^\lambda)=1>0$.**

### Q30
#### Solution

**Oui.** Comme $\tau_a^0=\mathrm{id}_E$, Q28 appliquée dans les deux ordres donne
$$\boxed{(\tau_a^\lambda)^{-1}=\tau_a^{-\lambda}}$$

## III.D.2) Un lemme

### Q31
#### Solution

Si $\omega(x,y)\ne0$, alors $a=y-x\ne0$ et $\omega(a,x)=\omega(y,x)\ne0$. Pour obtenir $\tau_a^\lambda(x)=x+a$, il suffit de prendre
$$\boxed{\lambda=\frac{1}{\omega(y,x)}}$$

### Q32
#### Solution

Par non-dégénérescence, il existe $p,q\in E$ tels que $\omega(x,p)\ne0$ et $\omega(y,q)\ne0$. Les fonctions de $t$ données par $\omega(x,p+tq)$ et $\omega(y,p+tq)$ sont affines. La première est non nulle en $0$ et la seconde a une pente non nulle. En évitant leurs éventuelles racines, **$z=p+tq$ vérifie les deux conditions.**

### Q33
#### Solution

Si $\omega(x,y)\ne0$, Q31 suffit. Sinon, prenons $z$ donné par Q32. Par Q31, une première transvection envoie $x$ sur $z$ et une seconde envoie $z$ sur $y$, puisque $\omega(z,y)\ne0$. **La composée envoie $x$ sur $y$ en au plus deux transvections.**

## III.D.3) Le théorème

### Q34
#### Solution

Comme $e_1\ne0$, il existe $h$ tel que $\omega(e_1,h)\ne0$. Posons
$$f_1=\frac{h}{\omega(e_1,h)}.$$
Alors **$\omega(e_1,f_1)=1$**, et $f_1$ n’est pas colinéaire à $e_1$ car $\omega(e_1,e_1)=0$.

### Q35
#### Solution

On a $\omega(u(e_1),u(f_1))=1$, donc $u(e_1)\ne0$. Le lemme de Q33 appliqué à $u(e_1)$ et à $e_1$ fournit **la composée $\delta_1$ demandée.**

### Q36
#### Solution

Écrivons $e=e_1$, $f=f_1$ et $g=\widetilde f_1$. Comme $\delta_1\circ u$ est symplectique et fixe $e$, on a $\omega(e,g)=\omega(e,f)=1$. Posons $H=\{h:\omega(e,h)=1\}$. Pour $p,q\in H$, la direction $q-p$ est $\omega$-orthogonale à $e$. Ainsi, lorsque $\omega(p,q)\ne0$, la transvection de Q31 envoyant $p$ sur $q$ **fixe aussi $e$.**

Si $g=f$, l’identité convient. Si $\omega(g,f)\ne0$, on applique directement ce résultat. Dans le cas restant, prenons $z=f+e\in H$. On a
$$\begin{aligned}
\omega(g,z)&=-1,\\
\omega(z,f)&=1.
\end{aligned}$$
Les passages de $g$ à $z$, puis de $z$ à $f$, sont donc réalisables par deux transvections fixant $e$. **Leur composée convient pour $\delta_2$.**

### Q37
#### Solution

Par construction, $v=\delta\circ u$ fixe $e_1$ et $f_1$. Par linéarité, il fixe tout vecteur de leur plan : **$P$ est stable et $v_P=\mathrm{id}_P$.**

### Q38
#### Solution

Pour $x\in P^\omega$ et $p\in P$, on a $v(p)=p$. La conservation de $\omega$ donne
$$\begin{aligned}
\omega(v(x),p)&=\omega(v(x),v(p))\\
&=\omega(x,p)\\
&=0.
\end{aligned}$$
Donc **$P^\omega$ est stable par $v$.**

### Q39
#### Solution

Dans la base $(e_1,f_1)$, la restriction à $P^2$ a pour matrice $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, inversible. Par Q9, $E=P\oplus P^\omega$. Si un vecteur de $P^\omega$ est orthogonal à tout $P^\omega$, il est donc orthogonal à tout $E$ et est nul. La restriction bilinéaire antisymétrique à $P^\omega$ est ainsi **symplectique**. Par Q38 et conservation de $\omega$ par $v$, **$v_{P^\omega}$ conserve cette restriction.**

### Q40
#### Solution

Raisonnons par récurrence sur $m$ pour tous les espaces symplectiques de dimension $2m$. Si $m=1$, le plan $P$ est $E$ ; par Q37, $v=\mathrm{id}_E$. Ainsi $u=\delta^{-1}$ est composée d’au plus quatre transvections par Q30.

Pour $m\ge2$, supposons le résultat acquis au rang $m-1$. Par Q8 et Q39, $W=P^\omega$ est symplectique de dimension $2(m-1)$ et $v_W$ est composé d’au plus $4(m-1)$ transvections de $W$. Chacune, de direction $a\in W$ et de paramètre $\lambda$, se prolonge en $\tau_a^\lambda$ sur $E$ : sa formule est inchangée sur $W$ et elle fixe $P$ car $\omega(a,P)=0$. La composée des prolongements coïncide avec $v$ sur les deux supplémentaires $P$ et $W$, donc sur $E$.

Enfin $u=\delta^{-1}\circ v$. Aux $4(m-1)$ facteurs au plus de $v$ s’ajoutent au plus quatre facteurs pour $\delta^{-1}$. **La borne est donc $4m=2n$.**

## III.D.4) Une conséquence topologique

### Q41
#### Solution

Par Q40, un élément du groupe standard s’écrit comme produit de transvections de directions $a_k$ et de paramètres $\lambda_k$, pour $1\le k\le p$. Dans la base canonique, prenons pour chemin la matrice de
$$t\longmapsto \tau_{a_p}^{t\lambda_p}\circ\cdots\circ\tau_{a_1}^{t\lambda_1},\qquad 0\le t\le1.$$
Ses coefficients sont polynomiaux en $t$. Tous ses points sont symplectiques par Q27, et ses extrémités sont l’identité et l’élément donné. En reliant deux éléments par l’intermédiaire de l’identité, on obtient **la connexité par arcs de $\mathrm{Sp}_n(\mathbb R)$.**

## III.D.5) Deuxième conséquence

### Q42
#### Solution

Tout déterminant d’une transvection symplectique vaut 1 par Q29. Par Q40 et multiplicativité du déterminant,
$$\boxed{\mathrm{Sp}_n(\mathbb R)\subset\mathrm{SL}_n(\mathbb R)}$$

## Partie IV — Exemples de problèmes de plongements symplectiques linéaires

## IV.A — Injection par $u\in\mathrm{SL}(\mathbb R^{2m})$ d’une boule dans un cylindre

### Q43
#### Solution

Comme $m\ge2$, on peut choisir $u$ diagonal, multipliant les coordonnées $x_1,y_1$ par $r$, les coordonnées $x_2,y_2$ par $r^{-1}$, et laissant les autres inchangées. Son déterminant vaut $r^2r^{-2}=1$. Pour un point de la boule unité, la somme des carrés des coordonnées de l’image sur les deux axes du cylindre vaut $r^2(x_1^2+y_1^2)\le r^2$. Donc **$u(B^{2m}(1))\subset Z^{2m}(r)$ pour tout $r>0$ avec ce choix de $u$.**

## IV.B — Injection par $u\in\mathrm{SL}(\mathbb R^{2m})$ d’une boule dans une autre

### Q44
#### Solution

L’hypothèse sur la boule et l’homogénéité donnent $\|UX\|\le r\|X\|$ pour toute colonne réelle $X$. Soit $P+\mathrm iQ\ne0$ une colonne propre pour $\lambda=\alpha+\mathrm i\beta$. Par identification,
$$\begin{aligned}
UP&=\alpha P-\beta Q,\\
UQ&=\beta P+\alpha Q.
\end{aligned}$$
En sommant les normes au carré, les termes croisés s’annulent :
$$\begin{aligned}
|\lambda|^2(\|P\|^2+\|Q\|^2)&=\|UP\|^2+\|UQ\|^2\\
&\le r^2(\|P\|^2+\|Q\|^2).
\end{aligned}$$
Le facteur commun est non nul, d’où **$|\lambda|\le r$.**

### Q45
#### Solution

Le déterminant est le produit des $2m$ valeurs propres complexes comptées avec multiplicité algébrique. Par Q44,
$$1=|\det U|\le r^{2m}.$$
Ainsi **$1\le r$.**

### Q46
#### Solution

La condition de Q45 est suffisante : si $r\ge1$, l’identité convient par inclusion des boules. **La condition nécessaire et suffisante est $r\ge1$.**

## IV.C — Injection symplectique d’une boule dans un cylindre

### Q47
#### Solution

Par Q16, $\psi^\top$ est symplectique. Comme $j(f_1)=-e_1$ dans la base canonique,
$$b_s(\psi^\top(e_1),\psi^\top(f_1))=b_s(e_1,f_1)=-1.$$
**La valeur absolue demandée est 1.** Comme $J$ est orthogonale, Cauchy-Schwarz donne $|b_s(a,b)|\le\|a\|\|b\|$. Le produit des normes de $\psi^\top(e_1)$ et de $\psi^\top(f_1)$ est donc au moins 1 : **l’une au moins des deux normes est supérieure ou égale à 1.**

### Q48
#### Solution

Fixons $h\in\{e_1,f_1\}$ et posons $w=\psi^\top(h)$. Pour tout $x$ unitaire, l’appartenance de $\psi(x)$ au cylindre implique
$$|\langle\psi(x),h\rangle|\le r.$$
Par transposition, on obtient $|\langle x,w\rangle|\le r$. Si $w\ne0$, le choix $x=w/\|w\|$ donne $\|w\|\le r$. Cette inégalité vaut aussi si $w=0$.

Comme l’une de ces deux normes est au moins 1 par Q47, **$1\le r$.**

### Q49
#### Solution

Par linéarité, $\psi(B^{2m}(R))\subset Z^{2m}(R')$ équivaut à $\psi(B^{2m}(1))\subset Z^{2m}(R'/R)$. Par Q48, cela impose $R\le R'$. Réciproquement, si $R\le R'$, la somme $x_1^2+y_1^2$ est au plus $R'^2$ sur la boule de rayon $R$ : l’identité, symplectique, convient.

**Le plongement symplectique demandé existe si et seulement si $R\le R'$.**

## Bilan

En dimension paire, la conservation de la forme standard impose le déterminant 1, aussi bien par décomposition polaire que par génération par les transvections. En dimension au moins 4, le déterminant 1 n’impose aucun rayon minimal au cylindre recevant la boule unité. La conservation de $b_s$ impose, elle, un rayon au moins égal à 1.
