# X-ENS M prime — Deuxième composition de mathématiques 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures. L’option M′ comporte la question préliminaire, repérée ici par Q0, et les trois parties. On étudie successivement les sous-algèbres irréductibles, les groupes linéaires d’exposant fini et les groupes dont chaque orbite non nulle reste à distance positive de l’origine.

On considère un espace vectoriel complexe $E$ de dimension $n\ge 2$ et l’on pose $\mathcal L=\mathcal L(E)$. Le produit $ab$ désigne $a\circ b$. Une sous-algèbre ne contient pas nécessairement l’identité $I$.

## Question préliminaire

### Q0
#### Solution

Toute droite est stable par l’endomorphisme nul. Comme une droite est ici un sous-espace non nul et propre, **la partie $\{0\}$ est réductible**.

Soit $F$ un sous-espace stable par $\mathcal L$ contenant un vecteur non nul $x$. Complétons $x$ en une base et fixons un vecteur $y\in E$.

On définit un endomorphisme envoyant $x$ sur $y$ et les autres vecteurs de la base sur zéro. Par stabilité, $y\in F$, donc $F=E$. **La partie $\mathcal L$ est irréductible.**

## Partie I — Sous-algèbres irréductibles

Soit $\mathcal A$ une sous-algèbre irréductible de $\mathcal L$. Pour tout $x\in E$, on considère l’évaluation $\widehat x:\mathcal A\to E$ définie par

$$
\widehat x(a)=a(x).
$$

### Q1
#### Solution

**a.** D’après Q0, $\mathcal A$ est non nulle. Elle est stable par multiplication à gauche par ses éléments. Parmi ses sous-espaces non nuls ayant cette stabilité, on peut donc choisir $\mathcal M$ de dimension minimale, puisque les dimensions possibles forment un ensemble non vide d’entiers positifs.

**b.** Choisissons $m_0\in\mathcal M$ et $e\in E$ tels que $m_0(e)\ne 0$. Pour $a\in\mathcal A$ et $m\in\mathcal M$,

$$
a(m(e))=(am)(e).
$$

Comme $am\in\mathcal M$, l’image $\widehat e(\mathcal M)$ est stable par $\mathcal A$. Elle contient $m_0(e)$, donc l’irréductibilité donne

$$
\boxed{\widehat e(\mathcal M)=E}.
$$

Par le théorème du rang, $\dim\mathcal M\ge n$.

**c.** Si $b\in\ker\widehat e$, alors $(ab)(e)=a(0)$ pour tout $a\in\mathcal A$. Ainsi $ab\in\ker\widehat e$. L’intersection de ce noyau avec $\mathcal M$ est stable à gauche et ne contient pas $m_0$. La minimalité impose

$$
\boxed{\dim(\mathcal M\cap\ker\widehat e)=0}.
$$

**d.** La restriction $T_e=\widehat e|_{\mathcal M}$ est surjective par b et injective par c. **C’est un isomorphisme de $\mathcal M$ sur $E$**, d’où

$$
\boxed{\dim\mathcal M=n}.
$$

### Q2
#### Solution

**a.** Pour $x\in E$, posons $T_x=\widehat x|_{\mathcal M}$ et

$$
h_x=T_x\circ T_e^{-1}.
$$

On a $h_x(m(e))=m(x)$ pour tout $m\in\mathcal M$. L’image de $T_x$ est stable par $\mathcal A$ comme en Q1.b.

Par irréductibilité, elle est nulle ou égale à $E$. Dans le second cas, $T_x$ est bijective puisque $\dim\mathcal M=n$. Ainsi **$h_x$ est nul ou inversible**.

**b.** Pour $a\in\mathcal A$ et $m\in\mathcal M$, la stabilité de $\mathcal M$ à gauche donne

$$
\begin{aligned}
ah_xm(e)&=a(m(x))\\
&=(am)(x)\\
&=h_xam(e).
\end{aligned}
$$

Les $m(e)$ parcourant $E$, on obtient **$ah_x=h_xa$**.

**c.** Soit $\mu$ une valeur propre de $h_x$, qui existe sur $\mathbb C$. La commutation donne, pour $F_\mu=\ker(h_x-\mu I)$,

$$
a(F_\mu)\subseteq F_\mu.
$$

Ce sous-espace non nul est donc égal à $E$. Ainsi $h_x=\lambda(x)I$. L’application $x\mapsto T_x$ est linéaire, donc $x\mapsto h_x$ aussi.

La formule $\lambda(x)=\operatorname{tr}(h_x)/n$ établit que **$\lambda$ est une forme linéaire**. De plus $h_e=I$, donc $\lambda(e)=1$.

**d.** Pour tout $m\in\mathcal M$,

$$
m(x-\lambda(x)e)=0.
$$

Ainsi $m(x)=\lambda(x)m(e)$. Pour $m\ne 0$, l’injectivité de $T_e$ donne $m(e)\ne 0$.

L’image de $m$ est la droite engendrée par $m(e)$ et son noyau est l’hyperplan $H=\ker\lambda$. Ce noyau commun est l’intersection des noyaux des éléments de $\mathcal M$, donc dépend seulement de $\mathcal M$.

Réciproquement, soit $u\in\mathcal L$ de noyau $H$. Choisissons $m\in\mathcal M$ tel que $m(e)=u(e)$, ce qui est possible par Q1.d.

Les deux applications s’annulent sur $H$ et coïncident sur $e$. Comme $E=H\oplus\mathbb C e$, elles sont égales. **Les éléments non nuls de $\mathcal M$ sont exactement les endomorphismes de noyau $H$, tous de rang un.**

### Q3
#### Solution

**a.** Reprenons les notations $\mathcal M_1,e_1,H_1$. Si $\mathcal A=\mathcal M_1$, tous ses éléments annuleraient $H_1$. Cet hyperplan serait stable, propre et non nul puisque $n\ge 2$, en contradiction avec l’irréductibilité. Ainsi **$\mathcal M_1\subsetneq\mathcal A$**.

**b.** Pour $a\in\mathcal A$, il existe un unique $m\in\mathcal M_1$ tel que $m(e_1)=a(e_1)$, par Q1.d. Alors $a-m$ appartient au noyau de $\widehat e_1$. L’unicité donne la somme directe

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}.
$$

**c.** Ce noyau est non nul d’après a et b, et stable à gauche d’après Q1.c. Il contient donc un sous-espace non nul $\mathcal M_2$ stable à gauche de dimension minimale parmi ceux qu’il contient. Tout sous-espace stable à gauche inclus dans $\mathcal M_2$ est encore dans ce noyau. L’argument de Q1 s’applique donc en choisissant $e_2$ où un élément de $\mathcal M_2$ ne s’annule pas. Il donne **$\dim\mathcal M_2=n$**.

**d.** Partons de $R_0=\mathcal A$. Tant que $R_{i-1}$ est non nul, choisissons dans celui-ci un sous-espace minimal $\mathcal M_i$ comme en c. La restriction de $\widehat e_i$ à $\mathcal M_i$ est bijective pour un certain $e_i\in E$. Posons

$$
R_i=R_{i-1}\cap\ker\widehat e_i.
$$

Ce reste est stable à gauche. En soustrayant à chaque élément de $R_{i-1}$ l’unique élément de $\mathcal M_i$ qui prend la même valeur en $e_i$, on obtient

$$
R_{i-1}=\mathcal M_i\oplus R_i.
$$

La dimension diminue de $n$ à chaque étape, donc un reste $R_r$ est nul. Ainsi

$$
\boxed{\mathcal A=\mathcal M_1\oplus\cdots\oplus\mathcal M_r}.
$$

### Q4
#### Solution

**a.** Pour chaque $i$, notons $H_i$ l’hyperplan commun de Q2.d appliquée à $\mathcal M_i$. Chaque composante d’un élément de l’algèbre annule donc l’hyperplan correspondant. Par Q3.d, pour $V=\bigcap_{i=1}^r H_i$ et tout $a\in\mathcal A$,

$$
a(V)=\{0\}.
$$

Ainsi $V$ est stable et contenu dans l’hyperplan $H_1$. Par irréductibilité, **$V=\{0\}$**.

**b.** Posons $L(x)=(\ell_1(x),\ldots,\ell_r(x))$ avec $\ker\ell_i=H_i$. Le noyau de $L$ est $V$.

Soit $f$ une forme linéaire nulle sur $V$. Si $L(x)=L(y)$, alors $x-y\in V$, d’où $f(x)=f(y)$. On définit donc une forme linéaire sur l’image de $L$ par

$$
F(L(x))=f(x).
$$

Prolongeons $F$ à $\mathbb C^r$ en complétant une base. En exprimant ce prolongement à l’aide des formes coordonnées, on obtient $f$ comme combinaison des $\ell_i$. Réciproquement, les $\ell_i$ s’annulent sur $V$. Ainsi

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}.
$$

Comme $V$ est nul, son orthogonal est $E^*$.

**c.** Les $r$ formes engendrent un espace de dimension $n$, donc $r\ge n$. La somme directe de Q3.d et l’inclusion de $\mathcal A$ dans $\mathcal L$ donnent

$$
\begin{aligned}
rn&=\dim\mathcal A\\
&\le\dim\mathcal L\\
&=n^2.
\end{aligned}
$$

On a donc également $r\le n$. Par conséquent **$r=n$**.

### Q5
#### Solution

La sous-algèbre $\mathcal A$ est un sous-espace de $\mathcal L$ de même dimension $n^2$. Elle lui est donc égale. Réciproquement, Q0 établit l’irréductibilité de $\mathcal L$. **La seule sous-algèbre irréductible de $\mathcal L$ est $\mathcal L$ elle-même.**

## Partie II — Groupes linéaires d’exposant fini

Soit $G$ un sous-groupe de $\mathrm{GL}(E)$. On note $\langle G\rangle$ son enveloppe vectorielle. Pour $a\in\mathcal L$, on définit $t_a$ par $t_a(b)=\operatorname{tr}(ab)$.

### Q6
#### Solution

**a.** La bilinéarité du produit et la linéarité de la trace donnent la linéarité de $a\mapsto t_a$. Dans une base fixée, notons $E_{ij}$ les unités matricielles. Le produit $aE_{ji}$ a pour seule colonne éventuellement non nulle la colonne $i$, égale à la colonne $j$ de la matrice initiale. Ainsi

$$
t_a(E_{ji})=a_{ij}.
$$

Ainsi $t_a=0$ entraîne $a=0$. Les espaces $\mathcal L$ et $\mathcal L^*$ étant de même dimension, **l’application est bijective**.

**b.** Un produit de combinaisons linéaires d’éléments de $G$ est encore une telle combinaison, car $G$ est stable par produit. Tout sous-espace stable par $\langle G\rangle$ est stable par $G$.

Si $G$ est irréductible, **$\langle G\rangle$ est une sous-algèbre irréductible**, donc égale à $\mathcal L$ par Q5. L’isomorphisme de a donne

$$
\boxed{\operatorname{Vect}\big((t_g)_{g\in G}\big)=\mathcal L^*}.
$$

### Q7
#### Solution

On suppose désormais, jusqu’à la fin de la partie II, qu’un même entier $s\ge 1$ vérifie $g^s=I$ pour tout $g\in G$.

**a.** Si $g,g'\in G$, alors $gg'\in G$. Ses valeurs propres sont donc des racines $s$-ièmes de l’unité. Comme $t_g(g')$ est leur somme avec multiplicités, il prend **au plus $s^n$ valeurs**.

**b.** Supposons $G$ irréductible. Q6.b permet de choisir dans le groupe des éléments $g_1,\ldots,g_{n^2}$ tels que les formes $t_{g_i}$ constituent une base de $\mathcal L^*$. L’application linéaire

$$
\Phi(u)=\big(t_{g_1}(u),\ldots,t_{g_{n^2}}(u)\big)
$$

est injective, car si toutes ces coordonnées sont nulles, toute forme sur $\mathcal L$ s’annule en $u$, donc $u=0$. Chaque coordonnée prend un nombre fini de valeurs sur $G$ par Q7.a. Le produit de ces ensembles étant fini, **$G$ est fini**.

### Q8
#### Solution

**a.** Soit $V$ un sous-espace stable par $G$, non nul et propre. Choisissons un supplémentaire $W$ et notons $p,q$ les projections sur $V,W$ associées.

Avec $g_V=g|_V$ et $g_W=(qg)|_W$, on obtient dans une base adaptée à $E=V\oplus W$

$$
g=\begin{pmatrix}g_V & (pg)|_W\\ 0 & g_W\end{pmatrix}.
$$

Le produit par blocs donne

$$
\begin{aligned}
(gh)_V&=g_Vh_V,\\
(gh)_W&=g_Wh_W.
\end{aligned}
$$

L’identité a pour blocs diagonaux $I_V$ et $I_W$. En prenant $h=g^{-1}$, on obtient $(g^{-1})_V=(g_V)^{-1}$ et $(g^{-1})_W=(g_W)^{-1}$.

Notons $G_V$ et $G_W$ les ensembles des blocs correspondants lorsque $g$ parcourt le groupe. **Ce sont des sous-groupes** de $\mathrm{GL}(V)$ et $\mathrm{GL}(W)$ respectivement.

**b.** Si les deux blocs diagonaux de $g$ sont les identités, $g-I$ est nul sur $V$. Sur $W$, sa restriction coïncide avec celle de $pg$. Ainsi

$$
g=I+pgq.
$$

Puisque $qp=0$, on a $(pgq)^2=0$. Le binôme donne

$$
\boxed{g^s=I+s\,pgq}.
$$

L’hypothèse $g^s=I$ entraîne $pgq=0$ puisque $s$ est non nul dans le corps des complexes. Il vient $g=I$. Le morphisme $g\mapsto(g_V,g_W)$ a un noyau trivial, **il est injectif**.

**c.** Par a, les blocs diagonaux de $g^s$ sont les puissances des blocs de $g$. Ainsi

$$
\begin{aligned}
(g_V)^s&=I_V,\\
(g_W)^s&=I_W.
\end{aligned}
$$

Raisonnons par récurrence forte sur la dimension. En dimension un, le groupe s’identifie à un sous-groupe des racines $s$-ièmes de l’unité. En dimension supérieure, Q7.b traite le cas irréductible.

Dans le cas réductible, $V$ et $W$ ont des dimensions strictement comprises entre zéro et $n$. Par récurrence, $G_V$ et $G_W$ sont finis. D’après b, $G$ s’injecte dans leur produit.

**Tout sous-groupe d’exposant fini de $\mathrm{GL}(E)$ est fini.**

## Partie III — Valeurs propres et orbites

On munit $E$ d’une norme $\|\cdot\|$ et l’on note $|a|$ la norme d’opérateur associée. Pour $G$ sous-groupe de $\mathrm{GL}(E)$, posons

$$
d_G(x)=\inf_{g\in G}\|g(x)\|.
$$

### Q9
#### Solution

Supposons $d_G(x)>0$ pour tout $x\ne 0$. Fixons $g\in G$ et un vecteur propre $x$ associé à $\lambda$.

L’inversibilité donne $\lambda\ne 0$ et $g^{-1}(x)=\lambda^{-1}x$. Pour tout $k\in\mathbb Z$,

$$
\|g^k(x)\|=|\lambda|^k\|x\|.
$$

Cette quantité est minorée par $d_G(x)$ puisque toutes les puissances entières appartiennent à $G$. Si $|\lambda|<1$, elle tend vers zéro quand $k\to+\infty$. Si $|\lambda|>1$, elle tend vers zéro quand $k\to-\infty$. Ces deux contradictions montrent que **toute valeur propre de tout élément du groupe est de module un**.

### Q10
#### Solution

**a.** Supposons que toutes les valeurs propres des éléments de $G$ soient de module un et que $G$ soit irréductible. Reprenons la base de formes de Q7.b, dont l’existence résulte de Q6.b sans hypothèse sur les puissances.

L’application $\Phi$ est un isomorphisme de $\mathcal L$ sur $\mathbb C^{n^2}$ par égalité des dimensions. Notons $B_i$ les images par $\Phi^{-1}$ des vecteurs de la base canonique. Alors

$$
g=\sum_i\operatorname{tr}(g_i g)B_i.
$$

Puisque $g_i g\in G$, sa trace, somme de $n$ nombres de module un avec multiplicités, est de module au plus $n$. L’inégalité triangulaire fournit une borne indépendante de $g$,

$$
\boxed{|g|\le n\sum_i|B_i|}.
$$

**b.** Notons $C$ le majorant précédent, strictement positif puisqu’il majore la norme de l’identité. Il majore également $|g^{-1}|$ puisque $g^{-1}\in G$. En appliquant $g^{-1}$ à $g(x)$, on obtient $\|x\|\le C\|g(x)\|$. Par conséquent

$$
\boxed{d_G(x)\ge \frac{\|x\|}{C}}.
$$

Ce minorant est strictement positif pour $x\ne 0$.

### Q11
#### Solution

**a.** On conserve l’hypothèse spectrale de Q10 dans le cas réductible. Avec les notations de Q8, la matrice triangulaire par blocs donne la factorisation des polynômes caractéristiques

$$
\chi_g=\chi_{g_V}\chi_{g_W}.
$$

En particulier, **toute valeur propre de $g_W$ est valeur propre de $g$**, et de même pour $g_V$.

**b.** Montrons par récurrence forte sur la dimension que l’hypothèse spectrale entraîne la stricte positivité de $d_G$ hors de zéro. En dimension un, chaque élément est une homothétie de rapport de module un et conserve la norme. Le cas irréductible est acquis par Q10.

Dans le cas réductible, Q8.a et la question a permettent d’appliquer l’hypothèse de récurrence aux groupes $G_V$ et $G_W$, pour les normes induites. Soit $x\ne 0$.

Si $x\in V$, on a $d_G(x)=d_{G_V}(x)$, quantité strictement positive.

Si $x\notin V$, alors $q(x)\ne 0$. Puisque $g(p(x))$ appartient à $V$, on a

$$
\begin{aligned}
q(g(x))&=q(g(q(x)))\\
&=g_W(q(x)).
\end{aligned}
$$

La projection $q$ est non nulle et continue en dimension finie, d’où

$$
\|g(x)\|\ge \frac{\|g_W(q(x))\|}{|q|}.
$$

En prenant la borne inférieure, on obtient $d_G(x)\ge d_{G_W}(q(x))/|q|$. Ce dernier minorant est strictement positif. La récurrence donne donc **$d_G(x)>0$ pour tout $x\ne 0$**.

### Q12
#### Solution

**a.** Pour $n\in\mathbb Z$, la matrice de $g_n$ dans la base canonique est

$$
g_n=\begin{pmatrix}1&0\\n&1\end{pmatrix}.
$$

On a $g_mg_n=g_{m+n}$ et $g_0=I$, donc $g_n^{-1}=g_{-n}$. La famille constitue un sous-groupe de $\mathrm{GL}_2(\mathbb C)$. Par triangularité, **chaque $g_n$ a pour unique valeur propre $1$, de multiplicité deux**.

**b.** Le groupe fixe point par point la droite $\{0\}\times\mathbb C$, donc il est réductible. Pour $x=(\xi,\eta)$,

$$
\|g_n(x)\|=|\xi|+|n\xi+\eta|.
$$

Si $\xi\ne 0$, cette norme est minorée par $|\xi|$. Si $\xi=0$ et $x\ne 0$, elle vaut $|\eta|>0$. On retrouve ainsi Q11.

Par ailleurs, $\|g_n(x)\|\le (1+|n|)\|x\|$, avec égalité en $(1,0)$. Ainsi

$$
\boxed{|g_n|=1+|n|}.
$$

**Le groupe est non borné.** L’hypothèse spectrale seule ne suffit donc pas à la conclusion de Q10.a. De plus, pour les vecteurs unitaires $x_n=(1,-n)/(1+n)$ avec $n\ge 1$,

$$
\|g_n(x_n)\|=\frac{1}{1+n}.
$$

Il n’existe donc **aucun minorant strictement positif commun à tous les vecteurs unitaires** dans cet exemple.

## Bilan

L’irréductibilité d’une sous-algèbre complexe impose qu’elle contienne tous les endomorphismes. Les coordonnées données par la trace permettent alors de prouver la finitude des groupes d’exposant fini, puis de borner les groupes irréductibles à spectres de module un.

Pour tout sous-groupe de $\mathrm{GL}(E)$, la condition spectrale de Q9 équivaut à la stricte positivité de $d_G(x)$ pour chaque vecteur non nul. Les cisaillements de Q12 montrent que ce minorant peut dépendre du vecteur, même sur la sphère unité.
