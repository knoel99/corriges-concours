# X-ENS P prime — Deuxième composition de mathématiques 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

En quatre heures, les candidats de l’option P′ traitent la question préliminaire, repérée ici Q0, et les parties I et II. La première détermine les sous-algèbres irréductibles d’endomorphismes complexes. La seconde en déduit la finitude des groupes linéaires dont tous les éléments vérifient une même équation $g^s=I$.

Soit $E$ un espace vectoriel complexe de dimension $n\ge 2$. On note $\mathcal L=\operatorname{End}_{\mathbb C}(E)$ et $I$ l’identité de $E$. Le produit $ab$ désigne $a\circ b$. Une sous-algèbre est un sous-espace stable par produit, sans hypothèse sur la présence de $I$. Une famille est irréductible si ses seuls sous-espaces stables communs sont $\{0\}$ et $E$.

## Question préliminaire

### Q0

#### Solution

Toute droite de $E$ est stable par l’endomorphisme nul et distincte de $E$ puisque $n\ge 2$. Donc **la famille $\{0\}$ est réductible**.

Soit $V$ stable par $\mathcal L$ et contenant $x\ne 0$. Complétons $x$ en une base. Pour tout $y\in E$, il existe un endomorphisme envoyant $x$ sur $y$ et annulant les autres vecteurs de cette base. Ainsi $y\in V$, donc $V=E$. **La famille $\mathcal L$ est irréductible.**

## Partie I

Soit $\mathcal A$ une sous-algèbre irréductible de $\mathcal L$. Pour $x\in E$, on définit l’évaluation $\widehat x$ sur $\mathcal A$ par la formule

$$
\widehat x(a)=a(x).
$$

### Q1

#### Solution

**a.** D’après Q0, $\mathcal A$ est non nulle. Elle est elle-même stable par multiplication à gauche par tout élément de $\mathcal A$. Les dimensions strictement positives des sous-espaces qui conviennent forment donc un ensemble non vide d’entiers. Son minimum est atteint par un sous-espace $\mathcal M$.

**b.** Choisissons $m_0\in\mathcal M$ et $e\in E$ tels que $m_0(e)\ne 0$. Ce choix est possible car $\mathcal M$ contient un endomorphisme non nul. Pour $m\in\mathcal M$ et $a\in\mathcal A$, on a $am\in\mathcal M$, donc

$$
a(m(e))\in\widehat e(\mathcal M).
$$

Ce sous-espace de $E$ est stable par $\mathcal A$ et contient $m_0(e)$. L’irréductibilité donne **$\widehat e(\mathcal M)=E$**. Par le théorème du rang, **$\dim\mathcal M\ge n$**.

**c.** Soit $b\in\ker\widehat e$. Pour tout $a\in\mathcal A$, la nullité de $b(e)$ entraîne celle de $(ab)(e)$. Le noyau est stable par multiplication à gauche, ainsi que son intersection avec $\mathcal M$. Cette intersection ne contient pas $m_0$. Par minimalité de la dimension de $\mathcal M$,

$$
\boxed{\dim(\mathcal M\cap\ker\widehat e)=0}.
$$

**d.** L’application $u_e=\widehat e|_{\mathcal M}$ est surjective par b et injective par c. C’est donc **un isomorphisme de $\mathcal M$ sur $E$**, et **$\dim\mathcal M=n$**.

### Q2

#### Solution

**a.** Pour tout $x\in E$, posons $u_x=\widehat x|_{\mathcal M}$. L’unique endomorphisme satisfaisant $h_x(m(e))=m(x)$ pour tout $m\in\mathcal M$ est

$$
\boxed{h_x=u_x\circ u_e^{-1}}.
$$

Son image est $u_x(\mathcal M)$. Comme $a(m(x))=(am)(x)$, cette image est stable par $\mathcal A$. Elle est nulle ou égale à $E$. En dimension finie, **$h_x$ est donc nul ou bijectif**.

**b.** Pour $a\in\mathcal A$ et $m\in\mathcal M$, on a $am\in\mathcal M$. La définition de $h_x$ s’applique donc aussi au produit $am$. Il vient

$$
\begin{aligned}
(ah_x)(m(e))&=a(m(x)),\\
(h_xa)(m(e))&=(am)(x).
\end{aligned}
$$

Les seconds membres coïncident et les $m(e)$ parcourent $E$. Ainsi **$ah_x=h_xa$**.

**c.** Pour toute valeur propre $\mu$ de $h_x$, la commutation implique

$$
a\bigl(\ker(h_x-\mu I)\bigr)\subseteq\ker(h_x-\mu I).
$$

Il existe une telle valeur propre car le corps est $\mathbb C$. Le sous-espace propre, non nul, est donc $E$ par irréductibilité. On obtient **$h_x=\lambda(x)I$**. L’application $x\mapsto u_x$ est linéaire, donc $x\mapsto h_x$ aussi. L’unicité du coefficient sur la droite $\mathbb C I$ donne la linéarité de $\lambda$. De plus $h_e=I$, donc $\lambda(e)=1$.

**d.** Pour tout $m\in\mathcal M$, on a $m(x)=\lambda(x)m(e)$, d’où

$$
\boxed{m(x-\lambda(x)e)=0}.
$$

Posons $H=\ker\lambda$. C’est un hyperplan puisque $\lambda(e)=1$. Si $m$ est un élément non nul de $\mathcal M$, l’injectivité de l’évaluation donne $m(e)\ne 0$. Ainsi **$\operatorname{Im}m=\mathbb C m(e)$ et $\ker m=H$**. Tous ces endomorphismes sont de rang un et $H$ est intrinsèque à $\mathcal M$, car c’est l’intersection des noyaux de ses éléments.

Réciproquement, soit $b\in\mathcal L$ de noyau $H$. Il existe $m\in\mathcal M$ tel que $m(e)=b(e)$. Les deux applications s’annulent sur $H$ et coïncident sur $\mathbb C e$. Comme $E=H\oplus\mathbb C e$, on a $b=m$. **Les éléments non nuls de $\mathcal M$ sont exactement les endomorphismes de noyau $H$.**

### Q3

#### Solution

**a.** Notons $\mathcal M_1,e_1,H_1$ les objets précédents. Tous les éléments de $\mathcal M_1$ annulent $H_1$. Cet hyperplan est propre et non nul puisque $n\ge 2$. L’égalité $\mathcal A=\mathcal M_1$ contredirait l’irréductibilité. Donc **$\mathcal M_1\subsetneq\mathcal A$**.

**b.** Pour tout $a\in\mathcal A$, il existe un unique $m\in\mathcal M_1$ tel que $m(e_1)=a(e_1)$. Alors $a-m$ appartient à $\ker\widehat e_1$ et l’unicité assure que la somme est directe. Ainsi

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}.
$$

**c.** Le sous-espace $K_1=\ker\widehat e_1$ est non nul par a et b, et stable par multiplication à gauche par $\mathcal A$ d’après Q1c. Il contient donc un sous-espace non nul $\mathcal M_2$ de dimension minimale pour cette stabilité. Choisissons $e_2$ tel que $\widehat e_2(\mathcal M_2)$ soit non nulle. Comme en Q1, cette image est $E$ et le noyau dans $\mathcal M_2$ est un sous-espace stable strict, donc nul par minimalité dans $K_1$. Ainsi **$\dim\mathcal M_2=n$**.

**d.** Partons de $K_0=\mathcal A$. Si $K_{i-1}$ est non nul et stable par multiplication à gauche par $\mathcal A$, le raisonnement de c y fournit un sous-espace stable $\mathcal M_i$. Pour un vecteur $e_i$ bien choisi, la restriction $\widehat e_i|_{\mathcal M_i}$ est un isomorphisme sur $E$. Posons $K_i=K_{i-1}\cap\ker\widehat e_i$. Ce sous-espace garde la même stabilité. En appliquant b dans $K_{i-1}$, on obtient

$$
K_{i-1}=\mathcal M_i\oplus K_i.
$$

La dimension diminue de $n$ à chaque étape. On atteint donc $K_r=\{0\}$ et

$$
\boxed{\mathcal A=\mathcal M_1\oplus\cdots\oplus\mathcal M_r}.
$$

### Q4

#### Solution

**a.** D’après Q2 appliquée à chaque $\mathcal M_i$, ses éléments annulent un même hyperplan $H_i$. Tout $a\in\mathcal A$ est somme de tels éléments. Pour $V=\bigcap_{i=1}^r H_i$, on a donc **$a(V)=\{0\}$**. Le sous-espace $V$ est stable et inclus dans $H_1$, donc propre. L’irréductibilité impose **$V=\{0\}$**.

**b.** Soit $\ell_i\in E^*$ de noyau $H_i$. Les $\ell_i$ s’annulent sur $V$. Réciproquement, considérons l’application linéaire de $E$ dans $\mathbb C^r$ définie par

$$
L(x)=(\ell_1(x),\ldots,\ell_r(x)).
$$

Son noyau est $V$. Soit $f$ une forme nulle sur $V$. Lorsque $L(x)=L(y)$, on a $x-y\in V$ et donc $f(x)=f(y)$. On définit ainsi une forme linéaire sur $\operatorname{Im}L$ par $L(x)\mapsto f(x)$. On la prolonge à $\mathbb C^r$ en complétant une base. Elle y est combinaison des formes coordonnées. En composant avec $L$, on trouve que $f$ est combinaison des $\ell_i$. Ainsi

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}.
$$

**c.** Puisque $V=\{0\}$, les $r$ formes engendrent $E^*$. Il vient $r\ge n$. Par Q3d, $\dim\mathcal A=rn$. L’inclusion de $\mathcal A$ dans $\mathcal L$ donne $rn\le n^2$. On conclut que **$r=n$**.

### Q5

#### Solution

La dimension de $\mathcal A$ est donc $n^2$, celle de $\mathcal L$. L’inclusion est une égalité. Avec Q0, cela prouve que **l’unique sous-algèbre irréductible de $\mathcal L$ est $\mathcal L$ elle-même**.

## Partie II

Soit $\mathcal G$ un sous-groupe de $\operatorname{GL}(E)$. On note $\langle\mathcal G\rangle$ le sous-espace de $\mathcal L$ qu’il engendre. Pour $a\in\mathcal L$, on définit $t_a\in\mathcal L^*$ par $t_a(b)=\operatorname{tr}(ab)$.

### Q6

#### Solution

**a.** La bilinéarité du produit et la linéarité de la trace assurent la linéarité de $T:a\mapsto t_a$. Fixons une base de $E$. Notons $E_{ij}$ l’unité matricielle de ligne $i$ et de colonne $j$. Écrivons $a_{ij}$ pour les coefficients de $a$. Le produit $aE_{ij}$ n’a qu’une colonne éventuellement non nulle, celle d’indice $j$. C’est la colonne d’indice $i$ de $a$. Ainsi

$$
t_a(E_{ij})=a_{ji}.
$$

Si $t_a$ est nulle, tous les coefficients de $a$ sont nuls. L’injectivité et l’égalité des dimensions donnent **un isomorphisme $T$ de $\mathcal L$ sur $\mathcal L^*$**.

**b.** Le produit de deux combinaisons linéaires d’éléments de $\mathcal G$ est encore une telle combinaison puisque $\mathcal G$ est stable par produit. Si $\mathcal G$ est irréductible, tout sous-espace stable par $\langle\mathcal G\rangle$ est stable par $\mathcal G$, donc trivial. Ainsi **$\langle\mathcal G\rangle$ est une sous-algèbre irréductible**. Par Q5, elle vaut $\mathcal L$. Le groupe $\mathcal G$ engendre donc $\mathcal L$ comme espace vectoriel. En appliquant l’isomorphisme $T$, on en déduit que **les formes $(t_g)_{g\in\mathcal G}$ engendrent $\mathcal L^*$**.

### Q7

#### Solution

**a.** On suppose désormais que $g^s=I$ pour tout $g\in\mathcal G$, avec un entier $s\ge 1$ fixé. Pour $g,g'\in\mathcal G$, le produit $gg'$ appartient au groupe. Il est donc annulé par le polynôme $X^s-1$. Ses valeurs propres appartiennent à l’ensemble $\mu_s$ des racines $s$-ièmes de l’unité. La trace est la somme de ces valeurs propres comptées avec multiplicité. Ainsi $t_g(g')$ appartient à l’ensemble

$$
F=\underbrace{\mu_s+\cdots+\mu_s}_{n\ \text{termes}}
$$

des sommes de $n$ éléments de $\mu_s$. Il y a **au plus $s^n$ traces possibles**.

**b.** Supposons $\mathcal G$ irréductible. Par Q6b, on peut extraire des $t_g$ une base $(t_{g_1},\ldots,t_{g_{n^2}})$ de $\mathcal L^*$. Si $b\in\mathcal L$ est annulé par tous les $t_{g_i}$, toute forme linéaire sur $\mathcal L$ l’annule, en particulier chacune des formes donnant ses coefficients dans une base. Ainsi $b=0$. Par différence, l’application

$$
g\longmapsto\bigl(t_{g_1}(g),\ldots,t_{g_{n^2}}(g)\bigr)
$$

est injective sur $\mathcal G$. Elle prend ses valeurs dans $F^{n^2}$, ensemble fini. **Le groupe $\mathcal G$ est fini.**

### Q8

#### Solution

**a.** Supposons $\mathcal G$ réductible. Prenons un sous-espace stable $V$ non nul et propre, ainsi qu’un supplémentaire $W$. Notons $p,q$ les projecteurs respectifs sur $V$ et sur $W$ associés à cette décomposition. Dans une base adaptée à $E=V\oplus W$, la stabilité de $V$ donne

$$
g=\begin{pmatrix}g_V&B_g\\0&g_W\end{pmatrix},
$$

où $g_V=g|_V$, $B_g=(pg)|_W$ et $g_W=(qg)|_W$. En multipliant les blocs, on trouve

$$
\begin{aligned}
(gh)_V&=g_Vh_V,\\
(gh)_W&=g_Wh_W.
\end{aligned}
$$

Les blocs diagonaux de $I$ sont $I_V$ et $I_W$. En appliquant les relations précédentes aux produits de $g$ et de $g^{-1}$ dans les deux ordres, on obtient

$$
\begin{aligned}
(g^{-1})_V&=(g_V)^{-1},\\
(g^{-1})_W&=(g_W)^{-1}.
\end{aligned}
$$

Les deux images sont donc **des sous-groupes de $\operatorname{GL}(V)$ et $\operatorname{GL}(W)$** respectivement.

**b.** Considérons le morphisme $\Phi:g\mapsto(g_V,g_W)$. Soit $g$ dans son noyau, de sorte que $g_V=I_V$ et $g_W=I_W$. Le seul bloc éventuellement non nul de $g-I$ est alors $B_g$. Or $pgq$ est nul sur $V$ et coïncide avec $B_g$ sur le supplémentaire. D’où

$$
\boxed{g=I+pgq}.
$$

Comme $qp=0$, l’endomorphisme $pgq$ est de carré nul. Le binôme donne

$$
\boxed{g^s=I+s\,pgq}.
$$

Or $g^s=I$ et $s$ est non nul dans $\mathbb C$. Ainsi $pgq=0$, donc $g=I$. Le noyau du morphisme est trivial et **$\Phi$ est injectif**.

**c.** Les identités multiplicatives de a et l’hypothèse sur $g^s$ donnent

$$
\begin{aligned}
(g_V)^s&=I_V,\\
(g_W)^s&=I_W.
\end{aligned}
$$

Raisonnons par récurrence forte sur la dimension. En dimension un, le groupe s’identifie à un sous-groupe de $\mu_s$, donc est fini. En dimension $n\ge 2$, supposons le résultat acquis en toute dimension strictement inférieure et positive. Le cas irréductible est réglé par Q7b. Dans le cas réductible, les deux espaces $V$ et $W$ sont non nuls et de dimension strictement inférieure à $n$. Les deux groupes images de Q8a vérifient la même hypothèse sur les puissances et sont donc finis par récurrence. Par b, $\mathcal G$ s’injecte dans leur produit fini. Ainsi **$\mathcal G$ est fini dans tous les cas**.

## Bilan

La décomposition de $\mathcal A$ fournit $n$ sous-espaces de dimension $n$, chacun composé d’endomorphismes de rang au plus un. On obtient ainsi toute l’algèbre $\mathcal L$. Pour un groupe irréductible, les traces de produits déterminent alors chaque élément par un nombre fini de coordonnées. Dans le cas réductible, l’équation $g^s=I$ assure que les deux blocs diagonaux déterminent chaque élément et permet de conclure par récurrence.
