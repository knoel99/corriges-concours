# X M prime — Deuxième composition de mathématiques 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte 17 questions. Elle part du produit scalaire réel sur les matrices complexes, puis se sert de l'exponentielle pour étudier les courbes tracées sur les matrices unitaires.

- La partie I (Q1 à Q4) établit la décomposition orthogonale et les propriétés de l'exponentielle utilisées par la suite.
- La partie II (Q5 à Q9) transporte les tangentes et les projections depuis l'identité. Elle ramène l'équation des courbes à une dérivée nulle.
- La partie III (Q10 à Q13) impose le déterminant un. Pour les matrices d'ordre deux, le problème se traduit sur la sphère unité de $\mathbb R^4$.
- La partie IV (Q14 à Q17) est indépendante. Elle combine des calculs en dimension trois avec un argument de projection orthogonale.

Les premiers calculs de projection, la dérivée de l'exponentielle et le cas du cercle sont accessibles rapidement. Garder du temps pour Q13, qui demande une interprétation issue des matrices puis une preuve sur la sphère, et pour Q17, où il faut justifier la linéarité complexe du projecteur. La partie IV peut être abordée dès que l'on maîtrise les conventions sur les commutateurs.

On note $\mathcal H$ l'espace des matrices hermitiennes, $\mathcal G$ celui des matrices antihermitiennes, $\mathcal U$ l'ensemble des matrices unitaires et $I$ la matrice identité. Le commutateur de $a$ et $b$ est $[a,b]=ab-ba$.

## Partie I

**Rappel de cours.** Dans un espace euclidien décomposé en deux sous-espaces orthogonaux, la projection sur le premier extrait sa composante. Ici, l'adjointe est une involution réelle. Les sommes et différences avec l'adjointe isolent ses deux sous-espaces propres. Pour l'exponentielle, les majorations scalaires de la série s'appliquent dans une norme matricielle sous-multiplicative.

### Q1

> [!INDICATION]
> Écrire la trace en fonction des coefficients de $a$ et $b$. Pour la décomposition, comparer une matrice à son adjointe.

> [!INDICATION]
> Pour l'orthogonalité, conjuguer la trace d'un produit. Pour les dimensions, chercher comment la multiplication par $i$ transforme la condition sur l'adjointe. Pour c), simplifier $(ga)^*(gb)$.

#### Solution

**a)** Pour $a,b\in F$, le produit donné s'écrit

$$
(a\mid b)=\operatorname{Re}\sum_{j,k=1}^n\overline{a_{jk}}b_{jk}.
$$

Il est bilinéaire sur $\mathbb R$ et symétrique. Pour $b=a$, on obtient

$$
(a\mid a)=\sum_{j,k=1}^n |a_{jk}|^2.
$$

Cette somme est positive et s'annule seulement pour $a=0$. **C'est un produit scalaire sur $F$.**

**b)** Les conditions qui définissent $\mathcal H$ et $\mathcal G$ sont linéaires sur $\mathbb R$. Pour toute matrice $a$,

$$
a=\frac{a+a^*}{2}+\frac{a-a^*}{2}.
$$

Le premier terme est hermitien et le second est antihermitien. Leur intersection est nulle. Pour $h\in\mathcal H$ et $k\in\mathcal G$, la relation $(hk)^*=-kh$ et la cyclicité de la trace donnent

$$
\overline{\operatorname{tr}(hk)}=-\operatorname{tr}(hk).
$$

Ainsi $(h\mid k)=0$. La multiplication par $i$ est un isomorphisme réel de $\mathcal H$ sur $\mathcal G$. Comme $\dim_{\mathbb R}F=2n^2$, il vient

$$
\boxed{F=\mathcal H\overset{\perp}{\oplus}\mathcal G}.
$$

$$
\boxed{\dim_{\mathbb R}\mathcal H=n^2}.
$$

$$
\boxed{\dim_{\mathbb R}\mathcal G=n^2}.
$$

**c)** Pour $g\in\mathcal U$, l'identité $g^*g=I$ donne $(ga)^*(gb)=a^*b$. Par conséquent,

$$
\boxed{(ga\mid gb)=(a\mid b)}.
$$

> [!METHODE]
> Pour trouver les dimensions, on peut aussi compter les paramètres d'une matrice hermitienne. La diagonale fournit $n$ paramètres réels et chaque entrée strictement au-dessus de la diagonale en fournit deux. Les entrées du dessous s'en déduisent par conjugaison.

> [!PIEGE]
> Le produit scalaire du sujet est réel. Lorsque $h$ est hermitienne et $k$ antihermitienne, leur produit peut avoir une trace imaginaire non nulle. L'orthogonalité s'obtient en prenant sa partie réelle.

### Q2

> [!INDICATION]
> Prendre la composante donnée par Q1b et appliquer la règle de l'adjointe d'un produit.

#### Solution

La décomposition de Q1 donne $\Pi_I(x)=(x-x^*)/2$. Si $a,b\in\mathcal G$, alors $(ab)^*=b^*a^*=ba$. D'où

$$
\boxed{\Pi_I(ab)=\frac12[a,b]}.
$$

> [!METHODE]
> Pour tout produit, commencer par inverser l'ordre des facteurs en prenant l'adjointe. Avec deux facteurs antihermitiens, les signes se compensent. La partie antihermitienne capture alors le défaut de commutation, tandis que la partie hermitienne fait intervenir la somme $ab+ba$.

### Q3

> [!INDICATION]
> Utiliser la série pour relier l'adjointe de l'exponentielle à l'exponentielle de l'adjointe.

> [!INDICATION]
> Pour la réciproque, appliquer la diagonalisation admise et choisir un argument réel pour chaque valeur propre.

#### Solution

Dans une norme matricielle sous-multiplicative, la série exponentielle converge absolument par comparaison avec la série de l'exponentielle réelle. Lorsque $a$ et $b$ commutent, le binôme et le produit de Cauchy donnent $\exp(a+b)=\exp(a)\exp(b)$. Le passage à l'adjointe dans la série donne $\exp(a)^*=\exp(a^*)$. Ainsi, si $a\in\mathcal G$, alors $\exp(a)^*=\exp(-a)$, qui est l'inverse de $\exp(a)$. Donc $\exp(a)\in\mathcal U$.

Réciproquement, soit $g\in\mathcal U$. D'après la diagonalisation admise et le module de ses valeurs propres, il existe une matrice unitaire $v$ et des réels $\theta_1,\ldots,\theta_n$ tels que

$$
g=v\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_n})v^*.
$$

La matrice $a=v\operatorname{diag}(i\theta_1,\ldots,i\theta_n)v^*$ est antihermitienne. En exponentiant terme à terme par la série, on obtient $\exp(a)=g$. Ainsi

$$
\boxed{\exp(\mathcal G)=\mathcal U}.
$$

> [!PIEGE]
> L'identité de produit des exponentielles utilisée ici repose sur la commutation des exposants. Les matrices $a$ et $-a$ commutent toujours. Dans la réciproque, chaque argument est choisi séparément, à un multiple de $2\pi$ près. Le logarithme antihermitien obtenu dépend de ces choix.

### Q4

> [!INDICATION]
> Sortir les deux premiers termes de la série et majorer uniformément, pour $0<|t|\leq 1$, le reste divisé par $t^2$.

#### Solution

Pour $|t|\leq 1$, le reste après le terme de degré un est borné en norme par $|t|^2\sum_{k\geq2}\|a\|^k/k!$. Ainsi

$$
\exp(ta)=I+ta+O(t^2).
$$

La dérivée en $0$ est donc **$a$**. L'identité $\exp((t+h)a)=\exp(ta)\exp(ha)$ donne de même, pour tout $t$,

$$
\frac{d}{dt}\exp(ta)=\exp(ta)a.
$$

En particulier, cette application est de classe $\mathcal C^\infty$.

> [!METHODE]
> La dérivée en zéro suffit pour obtenir la dérivée à tout instant. Dans le taux d'accroissement en $t$, factoriser $\exp(ta)$ à gauche et ramener le quotient de différences à l'instant zéro. Chaque dérivation fait apparaître un facteur $a$, ce qui justifie la régularité des courbes exponentielles utilisées en Q5.

## Partie II

**Rappel de cours.** Pour transporter une projection orthogonale, on utilise une isométrie qui transporte en même temps le sous-espace et son orthogonal. Ici, la multiplication par une matrice unitaire ramène chaque calcul à l'identité. Le champ $X$ est une famille de vecteurs tangents le long de $\gamma$. Sa dérivée est calculée dans l'espace ambiant avant d'être projetée sur le tangent.

### Q5

> [!INDICATION]
> Dériver la relation d'unitarité. Pour réaliser une vitesse donnée à l'identité, reprendre la courbe exponentielle.

> [!INDICATION]
> Pour passer par $g$, transporter les courbes qui passent par $I$ à l'aide de la multiplication à gauche.

#### Solution

**a)** Pour une courbe $\gamma$ qui passe par $I$ en $0$, on dérive $\gamma\gamma^*=I$ en $0$. Il vient

$$
\gamma'(0)+\gamma'(0)^*=0.
$$

Donc $T_I\subseteq\mathcal G$. Réciproquement, si $a\in\mathcal G$, la courbe $t\mapsto\exp(ta)$ est tracée sur $\mathcal U$, passe par $I$ en $0$ et y a pour dérivée $a$ par Q3 et Q4. Ainsi

$$
\boxed{T_I=\mathcal G}.
$$

**b)** Si $\gamma(0)=g$, la courbe $g^{-1}\gamma$ passe par $I$ en $0$. Sa dérivée $g^{-1}\gamma'(0)$ appartient à $\mathcal G$. Inversement, pour $a\in\mathcal G$, la courbe $t\mapsto g\exp(ta)$ passe par $g$ en $0$ et sa dérivée en $0$ vaut $ga$. Donc

$$
\boxed{T_g=g\mathcal G}.
$$

C'est un sous-espace vectoriel réel de $F$, image de $\mathcal G$ par une application linéaire.

> [!METHODE]
> Dériver une contrainte donne une condition nécessaire sur les vitesses. Pour prouver l'égalité avec le tangent défini dans le sujet, il faut aussi réaliser chaque vitesse admissible. La courbe exponentielle fournit précisément cette réalisation.

### Q6

> [!INDICATION]
> Décomposer $g^{-1}a$ suivant les deux espaces de Q1b, puis utiliser l'isométrie de Q1c.

#### Solution

La multiplication à gauche par $g$ est une isométrie sur $F$ par Q1. Elle envoie $\mathcal G$ sur $T_g$ par Q5 et $\mathcal G^\perp$ sur $T_g^\perp$. En appliquant cette isométrie à la décomposition orthogonale de $g^{-1}a$, on obtient

$$
\boxed{\Pi_g(a)=g\Pi_I(g^{-1}a)}.
$$

> [!METHODE]
> La caractérisation d'une projection orthogonale permet de vérifier la formule directement. Le vecteur proposé appartient à $T_g$. Le résidu est l'image par la même isométrie d'un vecteur de $\mathcal G^\perp$, il est donc orthogonal à $T_g$.

### Q7

> [!INDICATION]
> Ramener les champs à l'identité et repérer dans quel sous-espace vivent $A$ et sa dérivée.

> [!INDICATION]
> Dériver le produit $\gamma A$ puis employer Q2 sur le terme qui contient deux matrices antihermitiennes.

#### Solution

Pour tout $t\in J$, en translatant le paramètre de la courbe, on a $\gamma'(t)\in T_{\gamma(t)}$. Ainsi $\alpha=\gamma^{-1}\gamma'$ et $A=\gamma^{-1}X$ sont à valeurs dans $\mathcal G$ d'après Q5. Elles sont lisses puisque $\gamma^{-1}=\gamma^*$. La dérivée $A'$ est encore à valeurs dans $\mathcal G$, qui est un sous-espace vectoriel réel fermé. En dérivant $X=\gamma A$, on trouve

$$
\gamma(t)^{-1}X'(t)=\alpha(t)A(t)+A'(t).
$$

Par définition, $(D_\gamma X)(t)=\Pi_{\gamma(t)}(X'(t))$. La formule de Q6 et la projection du produit obtenue en Q2 donnent

$$
\boxed{(D_\gamma X)(t)=\gamma(t)\left(\frac12[\alpha(t),A(t)]+A'(t)\right)}.
$$

> [!METHODE]
> Le facteur mobile $\gamma(t)$ transporte la donnée depuis l'identité. La règle de dérivation d'un produit fait donc intervenir à la fois $\alpha A$ et $A'$. Seul le premier terme demande un calcul de projection, car le second reste dans le sous-espace fixe des matrices antihermitiennes.

### Q8

> [!INDICATION]
> Prendre $X=\gamma'$ dans Q7 et examiner le commutateur obtenu.

> [!INDICATION]
> Si $\alpha$ est constante, chercher une exponentielle à multiplier à droite pour obtenir une dérivée nulle. Utiliser ensuite la conjugaison pour placer l'exponentielle du côté demandé.

#### Solution

Pour $X=\gamma'$, on a $A=\alpha$. Comme $[\alpha,\alpha]=0$, la question précédente donne $D_\gamma\gamma'=\gamma\alpha'$. Si $D_\gamma\gamma'=0$ sur $J$, alors $\alpha$ est constante sur l'intervalle $J$. Notons $b$ sa valeur dans $\mathcal G$. Puisque $\gamma'=\gamma b$, la dérivée de $\gamma(t)\exp(-tb)$ est nulle. Ce produit est donc une matrice constante $g_0\in\mathcal U$. En posant $a=g_0 b g_0^{-1}$, qui est antihermitienne, on obtient

$$
\gamma(t)=g_0\exp(tb).
$$

$$
\gamma(t)=\exp(ta)g_0.
$$

Réciproquement, pour une courbe de cette dernière forme avec $a\in\mathcal G$ et $g_0\in\mathcal U$, $\alpha(t)=g_0^{-1}ag_0$ est constante, donc $D_\gamma\gamma'=0$. **Les courbes cherchées sont exactement celles de la forme $\gamma(t)=\exp(ta)g_0$.**

> [!PIEGE]
> L'intervalle $J$ peut ne pas contenir zéro. La matrice $g_0$ s'obtient comme la valeur constante du produit $\gamma(t)\exp(-tb)$ sur $J$. Si on choisit $t_0\in J$, on peut la calculer par $g_0=\gamma(t_0)\exp(-t_0b)$. L'ordre des facteurs change l'exposant par conjugaison.

### Q9

> [!INDICATION]
> Le plan complexe est euclidien pour la partie réelle du produit hermitien. Repérer une direction tangente et une direction radiale au point $\gamma(t)$.

> [!INDICATION]
> Écrire la vitesse comme un multiple réel du vecteur tangent unitaire. Dériver pour isoler la composante tangentielle.

#### Solution

Pour $n=1$, $\mathcal U$ est le cercle unité de $\mathbb C$ et $\mathcal G=i\mathbb R$. Les solutions de Q8 sont les **parcours du cercle à vitesse angulaire constante**, y compris les courbes stationnaires.

Directement, $\gamma'(t)$ est orthogonale à $\gamma(t)$ puisque $|\gamma(t)|^2=1$. On peut donc écrire $\gamma'=i\omega\gamma$ avec $\omega$ réelle et lisse. Il vient

$$
\gamma''=-\omega^2\gamma+\omega' i\gamma.
$$

La tangente est la droite réelle engendrée par $i\gamma$ et la projection de l'accélération sur cette droite vaut $\omega'i\gamma$. Elle s'annule exactement lorsque $\omega$ est constante. Dans ce cas $e^{-i\omega t}\gamma(t)$ est constant. Réciproquement une telle courbe a une accélération radiale et satisfait la condition.

> [!METHODE]
> Sur le cercle unité, le module de la vitesse vaut $|\omega|$ et le signe de $\omega$ donne le sens du parcours. L'accélération peut être non nulle même lorsque sa projection tangentielle est nulle. Le terme radial est celui qui maintient la courbe sur le cercle.

## Partie III

**Rappel de cours.** Pour une courbe $x$ sur la sphère unité, la dérivée de la norme donne $x\cdot x'=0$. Le tangent en un point est l'hyperplan perpendiculaire au rayon. Une isométrie linéaire conserve les plans passant par l'origine et leurs intersections avec la sphère. Un facteur constant dans le produit scalaire conserve aussi les orthogonalités.

### Q10

> [!INDICATION]
> Partir de la composante antihermitienne de $ab$ et calculer sa trace. Où se situe alors l'autre composante par rapport à $\mathcal G^0$ ?

#### Solution

Pour $a,b\in\mathcal G$, la matrice $[a,b]$ est antihermitienne et de trace nulle. Le terme hermitien $(ab+ba)/2$ est orthogonal à $\mathcal G^0$ puisque $\mathcal G^0\subseteq\mathcal G$. On en déduit

$$
\boxed{\Pi_I^0(ab)=\frac12[a,b]}.
$$

> [!METHODE]
> Pour projeter une matrice quelconque sur $\mathcal G^0$, on projette d'abord sur $\mathcal G$ puis on retranche la composante suivant $iI$. En effet, $\mathcal G^0$ est l'orthogonal de $\mathbb R iI$ dans $\mathcal G$. Pour le produit considéré ici, cette dernière composante est déjà nulle puisque la trace du commutateur est nulle.

### Q11

> [!INDICATION]
> Former $\gamma^{-1}\gamma''$ à partir de $\gamma'=\gamma\alpha$. Identifier le type du carré de $\alpha$.

> [!INDICATION]
> Avant de conclure sur les courbes exponentielles, établir leur déterminant. Sur une matrice triangulaire, la série donne directement les coefficients diagonaux.

#### Solution

On utilise les formules admises en Q10. En posant $\alpha=\gamma^{-1}\gamma'$, on a $\alpha(t)\in\mathcal G^0$ et $\alpha'(t)\in\mathcal G^0$. La première inclusion résulte de la définition du tangent par translation du paramètre, et la seconde du fait que $\mathcal G^0$ est un sous-espace fermé. En dérivant $\gamma'=\gamma\alpha$, on obtient

$$
\gamma^{-1}\gamma''=\alpha^2+\alpha'.
$$

Le carré $\alpha^2$ est hermitien, donc $\Pi_I^0(\alpha^2)=0$. Il suit

$$
D_\gamma^0\gamma'=\gamma\alpha'.
$$

La condition cherchée équivaut à $\alpha'=0$. Pour $b\in\mathcal G^0$ fixé, $\exp(tb)$ est unitaire. En trigonalisant $b$ sur $\mathbb C$, les coefficients diagonaux de l'exponentielle de la matrice triangulaire sont les exponentielles des coefficients diagonaux de $tb$. D'où

$$
\det(\exp(tb))=\exp(t\operatorname{tr}b).
$$

Cette quantité vaut $1$, donc $\exp(tb)\in\mathcal U^0$. Si $\alpha=b$ est constante, la dérivée de $\gamma(t)\exp(-tb)$ est nulle. Ce produit est une constante $g_0\in\mathcal U^0$. Posons $a=g_0bg_0^{-1}\in\mathcal G^0$ car la conjugaison unitaire commute avec la prise d'adjointe et conserve la trace. La courbe s'écrit alors $\gamma(t)=\exp(ta)g_0$. Réciproquement, cette formule définit une courbe tracée sur $\mathcal U^0$ et donne une vitesse réduite $\alpha(t)=g_0^{-1}ag_0$ constante. **Les solutions sont les courbes $\gamma(t)=\exp(ta)g_0$ avec $a\in\mathcal G^0$ et $g_0\in\mathcal U^0$.**

On peut aussi obtenir le déterminant de l'exponentielle à partir de Q4. Pour $f(t)=\det(\exp(tb))$, la multiplicativité du déterminant et la propriété de l'exponentielle donnent $f(t+h)=f(t)f(h)$. La formule de Leibniz appliquée à l'identité perturbée donne

$$
\det(I+hb+O(h^2))=1+h\operatorname{tr}b+O(h^2).
$$

En effet, le produit des coefficients diagonaux fournit la somme des termes d'ordre un. Tout terme issu d'une permutation différente de l'identité contient au moins deux coefficients hors diagonale et contribue à partir de l'ordre deux. On obtient alors

$$
f'(t)=\operatorname{tr}(b)f(t).
$$

La donnée $f(0)=1$ donne la formule annoncée. Pour $\operatorname{tr}b=0$, cette démonstration établit directement que $f$ est constante égale à un.

### Q12

> [!INDICATION]
> Pour a), commencer par le carré de la norme de $\phi(x)$. Pour b), exponentier la diagonale puis lire les coordonnées dans la première ligne.

#### Solution

**a)** L'addition des carrés des modules des quatre entrées de $\phi(x)$ donne $\|\phi(x)\|_F^2=2\|x\|^2$, où $\|\cdot\|_F$ est la norme du produit scalaire sur $F$. Par polarisation réelle,

$$
\boxed{(\phi(x)\mid\phi(y))=2\sum_{j=1}^{4}x_jy_j}.
$$

**b)** L'exponentielle de $t\operatorname{diag}(i,-i)$ est $\operatorname{diag}(e^{it},e^{-it})$. Dans l'expression de $\phi$, ses entrées hors diagonale imposent que $x_3$ et $x_4$ soient nuls. Sa première entrée diagonale vaut $\cos t+i\sin t$. Ainsi

$$
\boxed{\phi^{-1}\big(\exp(t\operatorname{diag}(i,-i))\big)=(\cos t,\sin t,0,0)}.
$$

On peut vérifier la description de $\mathcal U^0$ utilisée par l'énoncé. Écrivons $z=x_1+ix_2$ et $w=x_3+ix_4$. Alors

$$
\phi(x)=\begin{pmatrix}z&w\\-\overline w&\overline z\end{pmatrix}.
$$

Son déterminant vaut $|z|^2+|w|^2$ et son produit par son adjointe est ce même scalaire fois $I$. Réciproquement, pour une matrice unitaire de déterminant un dont la première ligne est $(z,w)$, l'inverse donné par la transposée de la comatrice coïncide avec l'adjointe. La seconde ligne est donc $(-\overline w,\overline z)$ et la première est de norme un.

> [!PIEGE]
> L'application $\phi$ multiplie le produit scalaire par deux, donc la norme par $\sqrt 2$. L'orthogonalité des directions est conservée. Pour mesurer une vitesse dans l'espace des matrices, il faut tenir compte de ce facteur.

### Q13

> [!INDICATION]
> Construire une base propre orthonormée à partir d'un vecteur propre. Examiner le déterminant de la matrice de passage et la liberté de multiplier un vecteur propre par un scalaire unitaire.

> [!INDICATION]
> Relier le cercle modèle de Q12 à la courbe générale. Les multiplications unitaires préservent le produit scalaire réel et l'ensemble des matrices de déterminant un.

> [!INDICATION]
> Pour la preuve directe, traduire l'équation de projection en une condition sur $x''$ avec $x=\phi^{-1}(\gamma)$. Dériver les relations de norme et de tangence pour obtenir une équation différentielle à coefficients constants.

#### Solution

Soit $a\in\mathcal G^0$. Une valeur propre $\lambda$ de $a$ est imaginaire pure, car pour un vecteur propre unitaire $v$, $\lambda=v^*av$ et $\overline{v^*av}=-v^*av$. L'orthogonal complexe de $v$ est stable par $a$ puisque $a^*v=-\lambda v$. Il constitue une seconde droite propre. La trace nulle impose des valeurs propres $is$ et $-is$ pour un réel $s$. On prend une base propre orthonormée, puis on multiplie son premier vecteur par l'inverse du déterminant de la matrice de passage. Ce scalaire est de module un. La matrice de passage obtenue appartient à $\mathcal U^0$, d'où

$$
\boxed{a=g\operatorname{diag}(is,-is)g^{-1}}.
$$

La courbe de Q11 s'écrit donc $\gamma(t)=g\exp(ts\operatorname{diag}(i,-i))g^{-1}g_0$. Les multiplications à gauche et à droite par des éléments de $\mathcal U^0$ préservent $\mathcal U^0$ et son espace engendré réel $E=\phi(\mathbb R^4)$. Ce sont des isométries sur $F$, par Q1 pour la multiplication à gauche et par cyclicité de la trace pour celle à droite. Par Q12a, elles induisent des transformations orthogonales via $\phi$ sur $\mathbb R^4$. D'après Q12b, les courbes non stationnaires correspondent donc à des **grands cercles de la sphère unité de $\mathbb R^4$ parcourus à vitesse constante**, éventuellement sur un arc selon $J$.

Pour une preuve directe, écrivons $\gamma=\phi(x)$ avec $x$ à valeurs dans la sphère unité. Les vitesses en $x$ constituent $x^\perp$. En effet, la dérivation de la norme au carré donne l'inclusion, et tout $v\perp x$ est réalisé par la courbe $s\mapsto (x+sv)/\|x+sv\|$ au temps $0$. Ainsi, au point $\phi(x)$, le tangent $T_{\phi(x)}^0$ est $\phi(x^\perp)$. Par Q12a, la condition $D_\gamma^0\gamma'=0$ équivaut à $x''$ colinéaire à $x$. En dérivant deux fois $x\cdot x=1$, on obtient

$$
x''=-\|x'\|^2 x.
$$

Il en résulte que $(\|x'\|^2)'=0$, puisque $x'$ est orthogonal à $x''$. Notons $r=\|x'\|$ la vitesse constante. Si $r=0$, la courbe est stationnaire. Sinon, pour $t_0\in J$, l'équation $x''+r^2x=0$ donne

$$
x(t)=\cos(r(t-t_0))x(t_0)+\sin(r(t-t_0))\frac{x'(t_0)}{r}.
$$

Les deux vecteurs qui figurent dans cette expression sont orthonormés. On obtient le grand cercle de leur plan, parcouru à la vitesse $r$. Réciproquement, cette formule et le cas constant donnent une accélération normale à la sphère et vérifient donc l'équation.

> [!METHODE]
> Le grand cercle est l'intersection de la sphère avec le sous-espace engendré par la position initiale et la direction de la vitesse initiale. Pour retrouver la formule, résoudre l'oscillateur avec les données en $t_0$. Le coefficient du sinus s'obtient en imposant la dérivée initiale. Il a norme un lorsque $r>0$.

> [!PIEGE]
> Pour un petit cercle, le centre du cercle est décalé par rapport au centre de la sphère. Même à vitesse constante, l'accélération est alors dirigée vers le centre du petit cercle. Pour un grand cercle parcouru uniformément, elle est proportionnelle au rayon de la sphère.

## Partie IV

**Rappel de cours.** Un endomorphisme qui commute avec un autre préserve ses espaces propres. Un endomorphisme antisymétrique pour un produit scalaire réel stabilise l'orthogonal de tout sous-espace qu'il stabilise. Pour appliquer ce principe à un espace complexe, on vérifiera que l'orthogonal pour le produit scalaire réel est lui aussi complexe.

### Q14

> [!INDICATION]
> Utiliser $u^*=-u$ pour calculer l'adjointe du premier commutateur. Développer les deux traces et chercher ce qui se simplifie.

#### Solution

Pour $u\in\mathcal G^0$, le commutateur $[u,a]$ est de trace nulle et dépend $\mathbb C$-linéairement de $a$. Comme $u^*=-u$, on a $[u,a]^*=ua^*-a^*u$. Ainsi

$$
(\alpha(u)(a)\mid b)+(a\mid\alpha(u)(b))=\operatorname{Re}\operatorname{tr}(ua^*b-a^*bu).
$$

La trace d'un commutateur étant nulle, **la somme vaut $0$**.

> [!METHODE]
> On pourrait aussi travailler avec le produit hermitien complexe $\operatorname{tr}(a^*b)$. L'annulation a lieu avant la prise de la partie réelle. La preuve par la trace évite tout calcul des matrices de l'endomorphisme.

### Q15

> [!INDICATION]
> Calculer les trois commutateurs entre vecteurs de base. Exprimer chaque $u$ de l'énoncé dans cette base pour réutiliser ces produits.

> [!INDICATION]
> Fixer un $u$, puis calculer successivement les images de $E_1$, $E_2$ et $E_3$. Placer leurs coordonnées dans les colonnes.

#### Solution

Dans la base du sujet,

$$
E_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

$$
E_2=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

$$
E_3=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Les produits élémentaires donnent

$$
[E_1,E_2]=2E_2.
$$

$$
[E_1,E_3]=-2E_3.
$$

$$
[E_2,E_3]=E_1.
$$

Les trois matrices $u$ de l'énoncé sont $u_1=iE_1$, $u_2=E_2-E_3$ et $u_3=i(E_2+E_3)$. En plaçant les coefficients de $[u_j,E_k]$ dans la colonne $k$, on obtient dans la base $\mathcal B=(E_1,E_2,E_3)$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_1))=\begin{pmatrix}0&0&0\\0&2i&0\\0&0&-2i\end{pmatrix}}.
$$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_2))=\begin{pmatrix}0&1&1\\-2&0&0\\-2&0&0\end{pmatrix}}.
$$

$$
\boxed{\operatorname{Mat}_{\mathcal B}(\alpha(u_3))=\begin{pmatrix}0&-i&i\\-2i&0&0\\2i&0&0\end{pmatrix}}.
$$

Par exemple, la deuxième colonne de $\operatorname{Mat}_{\mathcal B}(\alpha(u_3))$ vient de $[i(E_2+E_3),E_2]$. Le terme en $[E_2,E_2]$ s'annule et l'autre est $i[E_3,E_2]$, d'où la colonne $(-i,0,0)^{\mathsf T}$. L'ordre des deux entrées du commutateur fixe ce signe.

### Q16

> [!INDICATION]
> Commencer par la matrice diagonale de Q15. Que fait un endomorphisme qui commute avec elle sur chacune de ses droites propres ?

> [!INDICATION]
> Utiliser la deuxième matrice pour comparer les coefficients de l'endomorphisme sur ces droites.

#### Solution

Un endomorphisme complexe $T$ qui commute avec tous les $\alpha(u)$ commute en particulier avec $\alpha(u_1)$. Les trois valeurs propres $0,2i,-2i$ de $\alpha(u_1)$ sont distinctes, donc $T$ préserve chacune des droites propres $\mathbb C E_j$. Écrivons $T(E_j)=\lambda_j E_j$. Puisque $\alpha(u_2)$ envoie $E_2$ et $E_3$ sur $E_1$, la commutation avec $\alpha(u_2)$ impose $\lambda_2=\lambda_1$ et $\lambda_3=\lambda_1$. Réciproquement, tout multiple scalaire de l'identité commute avec chaque $\alpha(u)$. **Les endomorphismes cherchés sont les $\lambda\operatorname{Id}_{\mathcal V}$ avec $\lambda\in\mathbb C$.**

> [!METHODE]
> Si $Bv=\mu v$ et si $TB=BT$, alors $B(Tv)=\mu Tv$. Lorsque l'espace propre de $\mu$ est une droite, $T$ agit par un scalaire sur cette droite. Un second opérateur qui envoie un vecteur propre sur un autre peut imposer l'égalité des scalaires correspondants.

### Q17

> [!INDICATION]
> Montrer à l'aide de Q14 que l'orthogonal est stable, puis examiner le projecteur dans la décomposition orthogonale.

> [!INDICATION]
> Vérifier que l'orthogonal est stable par multiplication par $i$. Une fois le projecteur complexe linéaire, appliquer Q16 puis son idempotence.

#### Solution

Soit $W$ un sous-espace complexe invariant par tous les $\alpha(u)$. On prend son orthogonal dans $\mathcal V$ pour le produit scalaire réel du sujet. Cet orthogonal est complexe car $(ix\mid w)=-(x\mid iw)$ pour $w\in W$. Pour $x\in W^\perp$ et $w\in W$, la question 14 donne

$$
(\alpha(u)(x)\mid w)=-(x\mid\alpha(u)(w)).
$$

Le membre de droite est nul par invariance de $W$, donc $W^\perp$ est invariant. La projection orthogonale $P$ sur $W$ est complexe linéaire et commute avec tous les $\alpha(u)$, puisque la décomposition en $W$ et $W^\perp$ est une décomposition en sous-espaces complexes invariants. D'après Q16, $P=\lambda\operatorname{Id}_{\mathcal V}$, et $P^2=P$ impose $\lambda\in\{0,1\}$. Les deux espaces correspondants sont invariants. **Les seuls sous-espaces cherchés sont $\{0\}$ et $\mathcal V$.**

Pour expliciter la linéarité complexe du projecteur, décomposons $x=w+z$ avec $w\in W$ et $z\in W^\perp$. La décomposition de $ix$ est alors $iw+iz$, donc $P(ix)=iP(x)$. De même, la composante dans $W$ de $\alpha(u)(x)$ est $\alpha(u)(w)$, ce qui donne la commutation requise.

> [!METHODE]
> Quand l'endomorphisme est antisymétrique, tout sous-espace invariant possède un complément orthogonal invariant. La recherche des sous-espaces se ramène ainsi à celle des projecteurs qui commutent avec les opérateurs, avec la contrainte $P^2=P$.

## Bilan

- **Projections et contraintes.** Refaire Q1, Q2 et Q10 en vérifiant à chaque fois l'appartenance de la composante projetée et l'orthogonalité du résidu. En Q5, distinguer la condition sur la vitesse et la construction d'une courbe qui réalise cette vitesse.
- **Équations de courbes.** Retenir deux démarches. Sur les matrices unitaires, la multiplication par $\gamma^{-1}$ exprime la vitesse dans un espace fixe. Sur une sphère, une accélération normale conduit à une vitesse constante et à l'équation de l'oscillateur. Q9 et Q13 permettent de comparer les deux calculs.
- **Commutation et invariance.** Q16 exploite un opérateur à valeurs propres simples pour réduire les inconnues. Q17 transforme le problème d'invariance en un problème de commutation grâce au projecteur orthogonal.
- **Prérequis à revoir.** Adjointe d'un produit, trace cyclique, projection orthogonale, série exponentielle matricielle, trigonalisation complexe et résolution de $y''+r^2y=0$ à données initiales fixées.
