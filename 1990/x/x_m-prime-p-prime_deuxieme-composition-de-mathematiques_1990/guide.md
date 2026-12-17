# X M prime-P prime — Deuxième composition de mathématiques 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures comprend une question préliminaire et douze questions numérotées. Les options M′ et P′ traitent le tronc commun formé des parties I et II. La partie III est réservée à M′.

- La partie I (Q1 à Q5) démontre un résultat de Burnside sur les algèbres d’endomorphismes. En évaluant des endomorphismes sur des vecteurs bien choisis, on construit une décomposition qui permet de déterminer la dimension de la sous-algèbre.
- La partie II (Q6 à Q8) utilise la trace pour établir qu’un sous-groupe de $\operatorname{GL}(E)$ est fini lorsque tous ses éléments satisfont une même relation $g^s=I$. Dans le cas réductible, une récurrence sur la dimension complète l’argument de trace.
- La partie III (Q9 à Q12) reprend les mêmes coordonnées pour transformer une hypothèse spectrale en minoration le long des orbites. L’exemple final précise dans quel cas on peut en déduire une borne sur les normes d’opérateur du groupe.

Q1 à Q4 forment le passage le plus long, avec deux usages distincts de la stabilité et une itération à organiser. En cas de blocage, on peut passer à Q6 ou à Q9 en admettant Q5, dont l’énoncé donne le résultat. La question préliminaire, le calcul matriciel de Q6a et l’étude des puissances de Q9 sont de bons points d’entrée. Lisez une indication en cas de blocage, puis reprenez la recherche avant de déplier la solution.

On travaille sur un espace vectoriel complexe $E$ de dimension $n\ge 2$. On note $\mathcal L=\operatorname{End}(E)$ et $I=\operatorname{Id}_E$. Le produit des endomorphismes est leur composition. Une sous-algèbre est ici un sous-espace vectoriel stable par composition, éventuellement sans unité.

## Question préliminaire

La stabilité d’un sous-espace $V$ par une famille signifie que chaque endomorphisme de cette famille envoie $V$ dans $V$. Pour montrer l’irréductibilité, on part d’un tel sous-espace contenant un vecteur non nul et on cherche quels autres vecteurs il doit contenir.

### Q0

> [!INDICATION]
> Choisir une droite de $E$ et regarder son image par l’endomorphisme nul. Pour la seconde affirmation, compléter en une base un vecteur non nul d’un sous-espace stable.

#### Solution

Toute droite de $E$ est stable par l’endomorphisme nul. Comme $n\ge 2$, **$\{0\}$ n’est pas irréductible**.

Soit $V$ un sous-espace stable par $\mathcal L$ et contenant un vecteur $x\ne 0$. Pour tout $y\in E$, on construit un endomorphisme $a$ envoyant $x$ sur $y$ en complétant $x$ en une base et en donnant des images arbitraires aux autres vecteurs de cette base. La stabilité impose $y\in V$. Ainsi $V=E$ et **$\mathcal L$ est irréductible**.

## Partie I

On fixe une sous-algèbre irréductible $\mathcal A$ de $\mathcal L$. Pour $x\in E$, on note $\widehat x$ l’application de $\mathcal A$ dans $E$ définie par $\widehat x(a)=a(x)$.

**Rappels de cours.** L’image d’une application linéaire est un sous-espace de son espace d’arrivée. Le noyau de sa restriction à un sous-espace s’obtient par intersection avec ce sous-espace. Un endomorphisme complexe de dimension finie non nulle possède au moins une valeur propre, puisque son polynôme caractéristique admet une racine.

### Q1

> [!INDICATION]
> Pour étudier l’évaluation en $e$, utiliser l’irréductibilité dans $E$ et la minimalité dans $\mathcal A$.

> [!INDICATION]
> Écrire $a(m(e))$ comme une évaluation. Appliquer un calcul analogue aux endomorphismes qui annulent $e$.

#### Solution

**a.** L’algèbre $\mathcal A$ est non nulle d’après la question préliminaire. Elle est stable par multiplication à gauche par ses éléments. Il existe donc, parmi ses sous-espaces non nuls possédant cette stabilité, un sous-espace $\mathcal M$ de dimension minimale.

**b.** On choisit $m_0\in\mathcal M$ non nul et $e\in E$ tel que $m_0(e)\ne 0$. Pour $a\in\mathcal A$ et $m\in\mathcal M$, on a $a(m(e))=(am)(e)$ et $am\in\mathcal M$. L’image $\widehat e(\mathcal M)$ est donc stable par $\mathcal A$. Elle est non nulle par le choix de $e$. Par irréductibilité, $\widehat e(\mathcal M)=E$, d’où **$\dim\mathcal M\ge n$**.

**c.** Si $b\in\ker\widehat e$ et $a\in\mathcal A$, alors $(ab)(e)=a(b(e))=0$. Ainsi $\ker\widehat e$ est stable par multiplication à gauche, de même que $\mathcal M\cap\ker\widehat e$. Cette intersection est stricte dans $\mathcal M$, puisque $\widehat e(\mathcal M)=E$. La minimalité de $\mathcal M$ donne **$\dim(\mathcal M\cap\ker\widehat e)=0$**.

**d.** La restriction $\widehat e|_{\mathcal M}$ est **bijective de $\mathcal M$ sur $E$**, par b et c. En particulier **$\dim\mathcal M=n$**.

> [!METHODE]
> Pour exploiter une hypothèse de dimension minimale, chercher un sous-espace de l’espace choisi qui hérite de la stabilité. Si ce sous-espace est strict, il est nul. Ici, cette argumentation se déroule dans $\mathcal M$, tandis que l’irréductibilité sert à déterminer l’image dans $E$.

### Q2

> [!INDICATION]
> Utiliser l’isomorphisme de Q1 pour faire correspondre à chaque $m(e)$ le vecteur $m(x)$.

> [!INDICATION]
> Après la commutation, suivre l’image par $a$ d’un vecteur propre de $h_x$. Pour la réciproque de d, comparer les endomorphismes sur l’hyperplan et sur une droite supplémentaire.

#### Solution

**a.** Posons

$$
h_x=\bigl(\widehat x|_{\mathcal M}\bigr)\circ\bigl(\widehat e|_{\mathcal M}\bigr)^{-1}
$$

Cette expression est bien définie par Q1d. Elle donne $h_x(m(e))=m(x)$ pour tout $m\in\mathcal M$. Le calcul de Q1b, appliqué à $x$, montre que $\operatorname{Im}h_x=\widehat x(\mathcal M)$ est stable par $\mathcal A$. Cette image vaut donc $\{0\}$ ou $E$. Ainsi **$h_x$ est nul ou inversible**.

**b.** On calcule la première expression en utilisant Q2a, puis la seconde en appliquant la même identité à $am\in\mathcal M$.

$$
a(h_x(m(e)))=(am)(x)
$$

$$
h_x(a(m(e)))=(am)(x)
$$

La bijection de Q1d assure que les $m(e)$ parcourent $E$. Ces deux égalités prouvent donc que **$ah_x=h_xa$**.

**c.** Si $h_x(v)=\mu v$, la commutation donne $h_x(a(v))=\mu a(v)$. Chaque sous-espace propre de $h_x$ est donc stable par $\mathcal A$. Sur $\mathbb C$, $h_x$ possède une valeur propre. Son sous-espace propre est non nul et vaut $E$ par irréductibilité. Il existe ainsi un scalaire $\lambda(x)$ tel que **$h_x=\lambda(x)I$**. L’expression obtenue en Q2a et la linéarité de $x\mapsto\widehat x$ montrent que $x\mapsto h_x$ est linéaire. Comme $I\ne 0$, $x\mapsto\lambda(x)$ l’est aussi. Enfin $h_e=I$ donne $\lambda(e)=1$. On peut aussi lire directement $\lambda$ en fixant un $m_0$ tel que $m_0(e)\ne 0$. On choisit une forme linéaire $\varphi$ qui vaut $1$ sur $m_0(e)$, puis on l’applique à l’expression de $h_x(m_0(e))$ pour obtenir

$$
\lambda(x)=\varphi(m_0(x))
$$

**d.** Pour tout $m\in\mathcal M$, on a

$$
m(x-\lambda(x)e)=0
$$

On peut donc écrire

$$
m(x)=\lambda(x)m(e)
$$

Si $m\ne 0$, alors $m(e)\ne 0$ par Q1d. Comme $\lambda(e)=1$, cet endomorphisme est de **rang un et de noyau $H=\ker\lambda$**, hyperplan commun aux éléments non nuls de $\mathcal M$.

Réciproquement, soit $u\in\mathcal L$ de noyau $H$. Tout $x\in E$ s’écrit $x-\lambda(x)e+\lambda(x)e$, avec $x-\lambda(x)e\in H$. On a donc $u(x)=\lambda(x)u(e)$. Par Q1d, on choisit $m\in\mathcal M$ tel que $m(e)=u(e)$. Alors $u=m$, ce qui établit la caractérisation exacte.

En particulier, $\mathcal M$ se paramètre par $y\in E$ en associant à $y$ l’endomorphisme $x\mapsto\lambda(x)y$. Chaque paramètre est la valeur en $e$ et le paramètre nul donne l’endomorphisme nul.

### Q3

> [!INDICATION]
> Pour établir a, examiner l’action de tous les éléments de $\mathcal M_1$ sur $H_1$.

> [!INDICATION]
> Retrancher à $a$ l’unique élément de $\mathcal M_1$ qui a la même valeur en $e_1$. Pour répéter ce procédé, vérifier la stabilité du noyau dans lequel il reste à travailler.

#### Solution

**a.** On reprend les notations $\mathcal M_1$, $e_1$ et $H_1$ du sujet. Tout élément de $\mathcal M_1$ annule $H_1$. Si $\mathcal M_1=\mathcal A$, cet hyperplan, non nul et strict puisque $n\ge 2$, serait stable par $\mathcal A$. Ainsi **$\mathcal M_1\subsetneq\mathcal A$**.

**b.** Pour $a\in\mathcal A$, la bijectivité de $\widehat e_1|_{\mathcal M_1}$ donne un unique $m_1\in\mathcal M_1$ tel que $m_1(e_1)=a(e_1)$. Alors $a-m_1\in\ker\widehat e_1$. L’intersection étant nulle d’après Q1c, on obtient

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}
$$

**c.** Le sous-espace $K_1=\ker\widehat e_1$ est non nul par a et b. Il est stable par multiplication à gauche par $\mathcal A$ d’après Q1c. On choisit donc un sous-espace non nul $\mathcal M_2$ de $K_1$ de dimension minimale parmi ceux qui possèdent cette stabilité. On choisit $e_2$ sur lequel un élément de $\mathcal M_2$ prend une valeur non nulle. Le raisonnement de Q1b–d s’applique. L’image de $\mathcal M_2$ par $\widehat e_2$ est stable et non nulle dans $E$. Son noyau dans $\mathcal M_2$ est stable, strict et inclus dans $K_1$, donc nul par minimalité. Ainsi $\widehat e_2|_{\mathcal M_2}$ est bijective et **$\dim\mathcal M_2=n$**.

**d.** On pose $K_0=\mathcal A$. Tant que $K_{i-1}\ne\{0\}$, on choisit dans $K_{i-1}$ un sous-espace $\mathcal M_i$ par la même minimalité. On prend $e_i$ tel que $\widehat e_i|_{\mathcal M_i}$ soit non nulle, donc bijective sur $E$ par c. On pose

$$
K_i=K_{i-1}\cap\ker\widehat e_i
$$

L’argument de b appliqué dans $K_{i-1}$ donne

$$
K_{i-1}=\mathcal M_i\oplus K_i
$$

Chaque $K_i$ est stable par multiplication à gauche et de dimension strictement inférieure à celle de $K_{i-1}$. Le procédé s’arrête donc à un indice $r$ avec $K_r=\{0\}$. Ainsi

$$
\boxed{\mathcal A=\bigoplus_{i=1}^r\mathcal M_i}
$$

Chaque $\mathcal M_i$ possède les propriétés demandées et a pour dimension $n$. La stabilité de $\mathcal M_i$ et la bijectivité de l’évaluation en $e_i$ permettent de lui appliquer Q2.

À chaque étape, on peut voir la décomposition comme un calcul de projection. L’application

$$
a\longmapsto (\widehat e_i|_{\mathcal M_i})^{-1}\bigl(a(e_i)\bigr)
$$

est le projecteur de $K_{i-1}$ sur $\mathcal M_i$ parallèlement à $K_i$. Le résidu $K_i$ est constitué des éléments de $\mathcal A$ qui s’annulent simultanément en $e_1,\ldots,e_i$.

> [!PIEGE]
> Le choix de dimension minimale se fait dans le résidu courant. La stabilité, elle, s’entend toujours par multiplication à gauche par tous les éléments de $\mathcal A$.

### Q4

> [!INDICATION]
> Examiner l’action sur $V$ des éléments de chaque $\mathcal M_i$. Utiliser ensuite la somme directe de Q3d.

> [!INDICATION]
> Regrouper les $\ell_i$ en une application à valeurs dans $\mathbb C^r$. Une forme qui s’annule sur son noyau prend-elle la même valeur sur deux vecteurs ayant même image par cette application ?

#### Solution

**a.** Soit $V=\bigcap_{i=1}^r H_i$. Tout élément de chaque $\mathcal M_i$ s’annule sur $V$. Par Q3d, cela vaut pour tout $a\in\mathcal A$. Ainsi $a(V)=\{0\}$ et $V$ est stable par $\mathcal A$. Comme $V\subset H_1$, l’irréductibilité entraîne **$V=\{0\}$**.

**b.** On note $V^\perp$ l’ensemble des formes linéaires qui s’annulent sur $V$. Posons $L\colon E\to\mathbb C^r$, défini par $L(x)=(\ell_1(x),\ldots,\ell_r(x))$. Son noyau est $V$. Si $f\in V^\perp$ et $L(x)=L(y)$, alors $x-y\in V$. Donc $f(x)=f(y)$ et l’application $L(x)\mapsto f(x)$ est bien définie sur $\operatorname{Im}L$. Sa linéarité découle de celle de $L$ et de $f$.

On prolonge cette forme à $\mathbb C^r$ en complétant une base de $\operatorname{Im}L$. Dans les coordonnées canoniques de $\mathbb C^r$, ce prolongement est de la forme $(z_1,\ldots,z_r)\mapsto\sum_i c_i z_i$. En revenant à $L(x)$, on trouve que $f$ est une combinaison linéaire des $\ell_i$. Réciproquement, chaque $\ell_i$ s’annule sur $V$. Ainsi

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}
$$

**c.** Puisque $V=\{0\}$, les $\ell_i$ engendrent $E^*$. Il en résulte $r\ge n$. La somme directe en Q3d donne $\dim\mathcal A=rn$. Comme $\mathcal A\subset\mathcal L$ et $\dim\mathcal L=n^2$, on a $r\le n$. Ainsi **$r=n$**.

On pouvait déjà obtenir $r\ge n$ avec le théorème du rang. En effet, $V=\ker L=\{0\}$ rend l’application $L\colon E\to\mathbb C^r$ injective. La question b apporte en plus une description de toutes les formes qui s’annulent sur $V$.

### Q5

> [!INDICATION]
> Calculer la dimension de la somme directe de Q3d et la comparer à celle de l’espace ambiant.

#### Solution

Par Q3d et Q4c, $\dim\mathcal A=n^2$. Comme $\mathcal A$ est un sous-espace de $\mathcal L$ de même dimension, on obtient

$$
\boxed{\mathcal A=\mathcal L}
$$

Réciproquement, $\mathcal L$ est irréductible d’après la question préliminaire.

La preuve donne aussi une lecture en termes de colonnes. Puisque les $n$ formes $\ell_i$ engendrent $E^*$, on peut prendre la base $(v_i)_{1\le i\le n}$ de $E$ telle que $\ell_i(v_j)=\delta_{ij}$. Un élément de $\mathcal M_i$ annule $v_j$ pour $j\ne i$ et prend en $v_i$ une valeur arbitraire, par Q2d. En combinant ces contributions, on obtient les colonnes de n’importe quel endomorphisme dans cette base.

## Partie II

On fixe un sous-groupe $G$ de $\operatorname{GL}(E)$ et l’on note $\langle G\rangle$ le sous-espace de $\mathcal L$ qu’il engendre.

L’outil central est la forme linéaire obtenue en multipliant par un endomorphisme fixé puis en prenant la trace. On choisit ainsi des coordonnées adaptées au groupe. Les deux blocs diagonaux d’une matrice adaptée à un sous-espace stable serviront ensuite à réduire la dimension.

**Rappels de cours.** Sur $\mathbb C$, une matrice est trigonalisable. Dans une base de trigonalisation, les coefficients diagonaux sont les valeurs propres comptées avec multiplicité algébrique, et leur somme est la trace. En dimension finie, un espace et son dual ont la même dimension. Les évaluations par les formes d’une base du dual donnent les coordonnées dans la base correspondante de l’espace.

### Q6

> [!INDICATION]
> Pour étudier le noyau de $a\mapsto t_a$, tester $t_a$ sur les unités matricielles.

> [!INDICATION]
> Pour b, développer le produit de deux combinaisons linéaires d’éléments de $G$, puis utiliser le résultat de la partie I.

#### Solution

**a.** Pour $a\in\mathcal L$, la forme $t_a$ définie par $t_a(b)=\operatorname{tr}(ab)$ est linéaire en $b$, et $a\mapsto t_a$ est linéaire. Dans une base de $E$, notons $A=(a_{ij})$ la matrice de $a$ et $E_{ij}$ l’unité matricielle de ligne $i$ et colonne $j$. Si la base choisie est $(u_1,\ldots,u_n)$, alors $E_{ij}$ envoie $u_j$ sur $u_i$ et annule les autres vecteurs de la base. Le produit $AE_{ij}$ n’a donc qu’une colonne éventuellement non nulle, la colonne $j$, égale à la colonne $i$ de $A$. Son seul coefficient diagonal éventuellement non nul est celui d’indice $j$. Ainsi

$$
\operatorname{tr}(AE_{ij})=a_{ji}
$$

Si $t_a=0$, tous les coefficients de $A$ s’annulent. L’application $a\mapsto t_a$ est injective. Comme $\mathcal L$ et $\mathcal L^*$ ont même dimension finie, **c’est un isomorphisme**.

**b.** Soient $a=\sum_i\alpha_i g_i$ et $b=\sum_j\beta_j h_j$ deux éléments de $\langle G\rangle$, avec $g_i,h_j\in G$. La bilinéarité donne

$$
ab=\sum_{i,j}\alpha_i\beta_j g_i h_j
$$

Chaque produit $g_i h_j$ appartient à $G$. Le produit $ab$ appartient donc à $\langle G\rangle$, qui est une sous-algèbre. Un sous-espace de $E$ stable par $\langle G\rangle$ est stable par $G$, donc, si $G$ est irréductible, $\langle G\rangle$ l’est aussi. Par Q5, $\langle G\rangle=\mathcal L$. L’isomorphisme de a envoie la famille génératrice $(g)_{g\in G}$ de $\mathcal L$ sur la famille **$(t_g)_{g\in G}$ génératrice de $\mathcal L^*$**.

> [!METHODE]
> Quand une identité de trace vaut pour tout argument, tester les unités matricielles permet de retrouver les coefficients un à un. L’unité d’indices $i,j$ révèle le coefficient d’indices $j,i$.

### Q7

> [!INDICATION]
> Appliquer l’hypothèse sur les puissances aux vecteurs propres du produit $gg'$.

> [!INDICATION]
> Extraire de la famille de Q6b assez de formes linéaires pour déterminer un endomorphisme. Compter les valeurs que peuvent prendre les coordonnées ainsi obtenues.

#### Solution

**a.** On suppose, jusqu’à la fin de la partie II, que $g^s=I$ pour tout $g\in G$, avec $s\ge 1$ fixé. Pour $g,g'\in G$, le produit $gg'$ appartient à $G$. Soit $x\ne 0$ un vecteur propre de $gg'$ associé à $\zeta$. On obtient $(gg')^s(x)=\zeta^s x$ en itérant. Comme $(gg')^s=I$, il vient $\zeta^s=1$. On note $\mu_s$ l’ensemble de ces racines $s$-ièmes de l’unité. Notons $T$ l’ensemble des sommes de $n$ éléments de $\mu_s$. La trace étant la somme des valeurs propres comptées avec multiplicité, toutes les valeurs de $t_g(g')$ appartiennent à $T$, qui est fini.

**b.** Si $G$ est irréductible, Q6b permet d’extraire une base $(t_{g_1},\ldots,t_{g_{n^2}})$ de $\mathcal L^*$ avec $g_i\in G$. Soit $(b_1,\ldots,b_{n^2})$ la base de $\mathcal L$ caractérisée par $t_{g_i}(b_j)=\delta_{ij}$. Alors

$$
g=\sum_{i=1}^{n^2} t_{g_i}(g)b_i
$$

Chaque coordonnée $t_{g_i}(g)$ appartient à $T$. Les $n^2$ coordonnées déterminent $g$ et ne prennent qu’un nombre fini de valeurs. **Le groupe $G$ est fini.**

Le même raisonnement fournit une majoration du cardinal. Il y a au plus $s^n$ choix pour une somme de $n$ racines $s$-ièmes de l’unité. Chacune des $n^2$ coordonnées appartient au même ensemble de valeurs $T$, d’où

$$
\#G\le s^{n^3}
$$

### Q8

> [!INDICATION]
> Écrire les blocs de $g$ relativement à $V\oplus W$. Quel bloc s’annule du fait de la stabilité de $V$ ?

> [!INDICATION]
> Étudier le noyau du morphisme qui associe à $g$ ses deux blocs diagonaux. Calculer le carré de $pgq$ avant de développer $g^s$.

> [!INDICATION]
> Pour c, faire passer l’hypothèse sur les puissances aux deux groupes images et examiner leurs dimensions.

#### Solution

**a.** Soit $V$ un sous-espace non nul et strict de $E$ stable par $G$. On écrit $E=V\oplus W$ avec les projections $p$ sur $V$ et $q$ sur $W$. La stabilité de $V$ implique $qgp=0$ pour tout $g\in G$. Dans des bases adaptées, la matrice de $g$ a donc la forme

$$
\begin{pmatrix}
[g_V] & B_g\\
0 & [g_W]
\end{pmatrix}
$$

où $g_V=g|_V$, $g_W=(qg)|_W$ et $B_g$ représente $(pg)|_W$. Le produit par blocs donne

$$
(gh)_V=g_Vh_V
$$

$$
(gh)_W=g_Wh_W
$$

Les blocs diagonaux de $I$ sont $I_V$ et $I_W$. En appliquant les identités à $gh$ avec $h=g^{-1}$, dans les deux ordres, on voit que les blocs diagonaux de $g$ sont inversibles. Les ensembles $G_V=\{g_V:g\in G\}$ et $G_W=\{g_W:g\in G\}$ sont donc **des sous-groupes de $\operatorname{GL}(V)$ et $\operatorname{GL}(W)$**.

**b.** Si $g_V=I_V$ et $g_W=I_W$, la décomposition en blocs donne $g=I+pgq$. Posons $N=pgq$. Comme $qp=0$, on a $N^2=0$. Le binôme de Newton donne

$$
g^s=I+s\,pgq
$$

Comme $g^s=I$, on trouve $s\,pgq=0$. Le corps $\mathbb C$ étant de caractéristique nulle, $pgq=0$ et $g=I$. Le morphisme $g\mapsto(g_V,g_W)$ a donc un noyau trivial et **est injectif**.

**c.** Les deux morphismes de a donnent

$$
(g_V)^s=I_V
$$

$$
(g_W)^s=I_W
$$

On raisonne par récurrence forte sur la dimension. En dimension un, le groupe est contenu dans les scalaires qui sont racines $s$-ièmes de l’unité. En dimension supérieure, le cas irréductible est traité en Q7b. Dans le cas réductible, $V$ et $W$ ont des dimensions strictement inférieures et les deux groupes satisfont la même hypothèse. Ils sont finis par récurrence. L’injection de $G$ dans $G_V\times G_W$ obtenue en b montre que **$G$ est fini dans tous les cas**.

> [!PIEGE]
> Le supplémentaire $W$ est arbitraire. L’image de $w\in W$ par $g$ peut avoir une composante dans $V$. C’est la projection de cette image sur $W$ qui définit $g_W(w)$.

## Partie III

On note $\lVert x\rVert$ la norme de $x\in E$ et $|a|$ la norme d’opérateur de $a\in\mathcal L$.

On considère un sous-groupe arbitraire $G$ de $\operatorname{GL}(E)$. La propriété à établir porte sur des bornes le long de chaque orbite.

**Rappels de cours.** Pour la norme d’opérateur induite, $|a|$ est le supremum de $\lVert a(x)\rVert$ sur les vecteurs unitaires. On a $\lVert a(x)\rVert\le |a|\lVert x\rVert$ pour tout $x$, par homogénéité. En dimension finie, toute application linéaire est continue, y compris un projecteur associé à une somme directe quelconque. Sa norme d’opérateur est finie.

### Q9

> [!INDICATION]
> Évaluer la condition sur un vecteur propre de $g$. Examiner les puissances de $g$ et celles de son inverse.

#### Solution

Supposons que $\inf_{h\in G}\lVert h(x)\rVert>0$ pour tout $x\ne 0$. Soit $\lambda$ une valeur propre de $g\in G$ et $x\ne 0$ un vecteur propre associé. L’inversibilité de $g$ donne $\lambda\ne 0$. Pour tout $k\in\mathbb Z$, $g^k$ appartient à $G$ et

$$
\lVert g^k(x)\rVert=|\lambda|^k\lVert x\rVert
$$

Si $|\lambda|<1$, on fait tendre $k$ vers $+\infty$. Si $|\lambda|>1$, on fait tendre $k$ vers $-\infty$. Dans chaque cas l’infimum de l’orbite serait nul. Ainsi **$|\lambda|=1$**.

> [!PIEGE]
> Les puissances positives excluent les valeurs propres de module inférieur à $1$. Pour celles de module supérieur à $1$, le vecteur propre est contracté par l’inverse.

### Q10

> [!INDICATION]
> Reprendre les formes linéaires de Q6b pour former un système de coordonnées. Utiliser l’hypothèse spectrale sur les produits d’éléments du groupe.

> [!INDICATION]
> Pour obtenir la borne inférieure de b, appliquer la borne supérieure de a à l’élément qui ramène $g(x)$ à $x$.

#### Solution

**a.** Supposons $G$ irréductible et que toutes les valeurs propres de ses éléments soient de module $1$. On extrait comme en Q7b une base $(t_{g_i})_{1\le i\le n^2}$ de $\mathcal L^*$ grâce à Q6b, et on note $(b_i)_{1\le i\le n^2}$ la base correspondante de $\mathcal L$. Pour tout $g\in G$, les valeurs propres de $g_i g\in G$ sont de module $1$. En sommant ces valeurs propres avec multiplicité, on obtient

$$
|t_{g_i}(g)|\le n
$$

Par la décomposition de $g$ dans la base $(b_i)$ et l’inégalité triangulaire,

$$
|g|\le n\sum_{i=1}^{n^2}|b_i|
$$

Le membre de droite est indépendant de $g$. **$G$ est borné dans $\mathcal L$.** En Q7b, les mêmes coordonnées avaient chacune un ensemble fini de valeurs. Ici, la majoration de chaque coordonnée suffit au résultat demandé.

**b.** Soit $C>0$ un majorant des normes des éléments de $G$. Pour tout $g\in G$, l’inverse $g^{-1}$ appartient à $G$. En appliquant $g^{-1}$ à $g(x)$, on obtient $\lVert x\rVert\le C\lVert g(x)\rVert$. Par conséquent,

$$
\boxed{\inf_{g\in G}\lVert g(x)\rVert\ge\frac{\lVert x\rVert}{C}}
$$

Le membre de droite est strictement positif pour tout $x\ne 0$.

> [!METHODE]
> Pour borner une famille en dimension finie, on peut choisir les coordonnées à partir des quantités que l’énoncé permet de majorer. Ici, les formes coordonnées sont des traces de produits.

### Q11

> [!INDICATION]
> Dans une base adaptée à $V\oplus W$, calculer le déterminant de $XI-g$ par blocs.

> [!INDICATION]
> Distinguer les vecteurs de $V$ des autres. Si $x\notin V$, chercher une composante non nulle de $x$ dont l’évolution est décrite par un des groupes de Q8a.

#### Solution

**a.** On reprend les notations de Q8. La matrice de $g$ est triangulaire par blocs. En calculant le déterminant de $XI-g$, on obtient

$$
\chi_g(X)=\chi_{g_V}(X)\chi_{g_W}(X)
$$

Toute valeur propre de $g_W$ est donc valeur propre de $g$. La même conclusion vaut pour $g_V$.

**b.** On démontre la propriété par récurrence forte sur la dimension. En dimension un, chaque élément agit par un scalaire de module $1$, donc préserve la norme. En dimension supérieure, Q10b règle le cas irréductible. Dans le cas réductible, les groupes $G_V$ et $G_W$ de Q8a satisfont l’hypothèse spectrale par a. Comme $V$ et $W$ sont de dimensions strictement inférieures à celle de $E$, la propriété s’applique à chacun par récurrence, pour la norme induite par celle de $E$.

Si $x\in V\setminus\{0\}$, alors $g(x)=g_V(x)$. L’infimum sur $G$ est celui sur $G_V$ et est strictement positif. Si $x\notin V$, posons $w=q(x)\ne 0$. La relation $qgp=0$ donne $qg(x)=g_W(w)$. Le projecteur $q$ fixe le sous-espace non nul $W$, donc sa norme d’opérateur est positive. Pour chaque $g\in G$, on a

$$
\lVert g_W(w)\rVert\le |q|\lVert g(x)\rVert
$$

Les $g_W$ parcourent le groupe $G_W$ quand $g$ parcourt $G$. En passant à l’infimum, on obtient

$$
\inf_{g\in G}\lVert g(x)\rVert\ge\frac{1}{|q|}\inf_{h\in G_W}\lVert h(w)\rVert
$$

Le membre de droite est strictement positif par récurrence. Ainsi **l’orbite de tout vecteur non nul reste à distance strictement positive de l’origine**.

Le découpage selon la position de $x$ isole une composante qui évolue de façon autonome. Sur $V$, l’action est la restriction $g_V$. Hors de $V$, le bloc $B_g$ peut modifier la composante dans $V$, mais il disparaît après la projection $q$.

### Q12

> [!INDICATION]
> Composer les applications en suivant la seconde coordonnée, puis lire le spectre sur la matrice.

> [!INDICATION]
> Pour b, chercher une coordonnée conservée afin de minorer la norme à vecteur fixé. Pour la norme d’opérateur, tester un vecteur de la base canonique.

#### Solution

**a.** Dans la base canonique, $g_k(\xi,\eta)=(\xi,k\xi+\eta)$ pour $k\in\mathbb Z$ et

$$
[g_k]=\begin{pmatrix}1&0\\k&1\end{pmatrix}
$$

On a $g_k g_\ell=g_{k+\ell}$, $g_0=I$ et $g_k^{-1}=g_{-k}$. Ainsi **$G=\{g_k:k\in\mathbb Z\}$ est un sous-groupe**. Sa matrice étant triangulaire, **$1$ est l’unique valeur propre de $g_k$, de multiplicité algébrique deux**.

**b.** La droite $\{(0,\eta):\eta\in\mathbb C\}$ est fixée point par point, donc $G$ est réductible. Pour $\xi\ne 0$, la norme $\lVert g_k(\xi,\eta)\rVert$ est minorée par $|\xi|>0$, uniformément en $k$. Pour $\xi=0$ et $\eta\ne 0$, elle vaut $|\eta|$. L’exemple illustre ainsi Q11b.

D’autre part, le vecteur $(1,0)$ est de norme $1$ et

$$
\lVert g_k(1,0)\rVert=1+|k|
$$

Par conséquent **$G$ n’est pas borné**, malgré la condition spectrale et les minorations orbite par orbite. La conclusion de Q10a peut donc échouer dans le cas réductible.

On peut calculer la norme d’opérateur exactement. Pour $x=(\xi,\eta)$, l’inégalité triangulaire donne

$$
\lVert g_k(x)\rVert\le (1+|k|)|\xi|+|\eta|
$$

Cette expression est au plus $(1+|k|)\lVert x\rVert$, et le vecteur $(1,0)$ réalise cette borne. Ainsi $|g_k|=1+|k|$.

La distinction entre une minoration pour chaque orbite et une minoration uniforme sur la sphère unité se voit sur $x_k=(1,-k)/(1+|k|)$. Ce vecteur est de norme $1$. Pourtant,

$$
\lVert g_k(x_k)\rVert=\frac{1}{1+|k|}
$$

Cette quantité tend vers zéro quand $|k|$ tend vers l’infini. Une borne inférieure indépendante du vecteur unitaire peut donc échouer dans Q11.

## Bilan

- **Q1 à Q5.** La stabilité de l’image d’une évaluation et celle du noyau de sa restriction jouent des rôles complémentaires. Le passage d’un endomorphisme commutant avec l’algèbre à une homothétie repose sur l’existence d’une valeur propre sur $\mathbb C$. Revoir le théorème du rang, le prolongement d’une forme linéaire et le calcul de dimension dans une somme directe.
- **Q6 à Q8.** Retenir le test sur les unités matricielles et le choix de formes coordonnées dans une famille génératrice du dual. La finitude vient du nombre de valeurs possibles de chaque coordonnée. Pour descendre en dimension, former les morphismes associés aux blocs diagonaux et étudier leur noyau commun.
- **Q9 à Q12.** Les puissances d’un élément et de son inverse permettent de tester la condition sur une droite propre. L’évaluation par la trace donne ensuite la bornitude dans le cas irréductible. Dans le cas réductible, la restriction au sous-espace stable et la projection sur un supplémentaire suffisent à établir la minoration de chaque orbite. L’exemple final permet de vérifier la différence entre les deux conclusions.

Le calcul d’une coordonnée avec une unité matricielle (Q6a), le calcul d’une puissance à partir d’un terme de carré nul (Q8b) et la factorisation du polynôme caractéristique par blocs (Q11a) sont trois techniques à réutiliser dans d’autres problèmes.
