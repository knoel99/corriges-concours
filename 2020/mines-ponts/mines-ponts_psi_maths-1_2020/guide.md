# Mines-Ponts PSI — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, pose une question de réduction : si tous les éléments d'un espace vectoriel $V$ d'endomorphismes sont nilpotents, **qu'est-ce qui permet de choisir une seule base pour tous ?** L'hypothèse décisive est ici la dimension de $V$. On admet que $n(n-1)/2$ est une borne supérieure (théorème A) et on caractérise les espaces qui l'atteignent (théorème B).

- **I, Q1 à Q4.** Les puissances d'un nilpotent ont une trace nulle. Les vecteurs obtenus en itérant un nilpotent forment des chaînes dont la longueur est limitée par la dimension.
- **II, Q5 à Q7.** Le produit scalaire donne une écriture des endomorphismes à image dans une droite. Leur trace se lit directement sur les deux vecteurs qui les définissent.
- **III, Q8 à Q12.** Le développement de $(u+tv)^k$ donne deux outils : une identité de traces et un critère d'existence d'un vecteur non nul annulé par tout $V$.
- **IV, Q13 à Q23.** Un bilan de dimensions prépare le passage de $n$ à $n-1$. La difficulté finale est de choisir le premier vecteur d'une base commune.

**Organisation possible.** Consacrer 40 minutes aux deux premières parties, 45 minutes à la troisième et 80 minutes à la quatrième laisse 15 minutes de relecture. Les Q5 à Q7 et Q13 à Q14 sont accessibles même si l'on a buté sur une question de chaînes ou de polynômes. Les enchaînements Q11–Q12 et Q19–Q23 méritent davantage de temps : noter à chaque étape si le vecteur $x$ est arbitraire ou choisi dans un ensemble particulier.

## Partie I — Généralités sur les endomorphismes nilpotents

On note $\nu(u)$ le plus petit exposant qui annule $u$. La convention $u^0=\mathrm{id}_E$ est utile : sur un espace non nul, même l'endomorphisme nul a pour nilindice $1$, et non $0$.

### Q1
> [!INDICATION]
> Dans quel corps le polynôme caractéristique est-il nécessairement scindé ? Après le changement de base, examiner la diagonale d'une puissance triangulaire.

#### Solution

Regardons la matrice réelle $M$ comme une matrice complexe. Son polynôme caractéristique est scindé sur $\mathbb C$ ; le critère de trigonalisation donne une matrice inversible complexe $P$ telle que $T=P^{-1}MP$ soit triangulaire supérieure.

Posons $r=\nu(u)$. Comme $M^r=0$, on a également $T^r=0$. Dans un produit de matrices triangulaires supérieures, les coefficients diagonaux se multiplient indice par indice. Il en résulte que $T_{ii}^r=0$ pour chaque $i$, donc que $T$ est **strictement** triangulaire supérieure.

Pour toute puissance $k\ge 1$, les coefficients diagonaux de $T^k$ sont encore nuls. Leur somme est la trace de $T^k$, mais aussi celle de $M^k$ par similitude. Ainsi
$$\boxed{\operatorname{tr}(u^k)=0\qquad(k\ge 1)}$$

### Q2
> [!INDICATION]
> Utiliser l'isomorphisme « endomorphisme $\mapsto$ matrice dans une base fixée ». Pour le nilindice, suivre les images successives du dernier vecteur de la base.

#### Solution

L'application $\operatorname{Mat}_{\mathcal B}$ identifie $N_{\mathcal B}$ au sous-espace des matrices triangulaires supérieures strictes. La condition sur les coefficients est linéaire ; les seules entrées libres sont celles de positions $(i,j)$ avec $i<j$. Il s'ensuit que $N_{\mathcal B}$ est un sous-espace de $\mathcal L(E)$ de dimension
$$\boxed{\dim N_{\mathcal B}=\frac{n(n-1)}2}$$

Notons $F_j$ l'espace engendré par les $j$ premiers vecteurs de la base, et $F_0=\{0\}$. Une matrice triangulaire supérieure stricte représente une application qui envoie $F_j$ dans $F_{j-1}$ pour $j\ge 1$. Au bout de $n$ applications, tout vecteur de $E$ est donc envoyé sur zéro.

Pour obtenir exactement le nilindice $n$, définissons $s$ par $s(e_1)=0$ et par $s(e_i)=e_{i-1}$ pour $i\ge 2$. Cet endomorphisme appartient à $N_{\mathcal B}$. Après $n-1$ applications, $e_n$ a pour image $e_1$ et non zéro. La puissance suivante est nulle sur tout l'espace, donc $\nu(s)=n$. Ce raisonnement inclut $n=1$.

### Q3
> [!INDICATION]
> Dans une relation entre les vecteurs d'une chaîne, repérer le plus petit exposant de coefficient non nul. Quelle puissance de $u$ élimine les termes qui le suivent ?

> [!INDICATION]
> Pour réunir deux chaînes libres, on peut étudier l'intersection des deux sous-espaces qu'elles engendrent. Où se trouve le dernier itéré non nul d'un vecteur de cette intersection ?

#### Solution

Notons $X$ l'espace engendré par $x,u(x),\ldots,u^{p-1}(x)$. Supposons qu'il existe une relation linéaire non triviale entre ces vecteurs. Si $j$ est le premier indice de coefficient non nul $\alpha_j$, appliquons $u^{p-1-j}$ à la relation. Tout terme d'indice strictement supérieur à $j$ devient nul, car $u^p(x)=0$. Il reste
$$\alpha_j u^{p-1}(x)=0,$$
en contradiction avec les hypothèses. La chaîne est donc une base de $X$. De même, la chaîne issue de $y$ est une base de l'espace $Y$ qu'elle engendre.

Sur $X$, l'application $u$ décale chaque vecteur de cette base vers le suivant, et envoie le dernier sur zéro. Par indépendance des vecteurs de la base, une combinaison est annulée par $u$ si et seulement si tous ses coefficients, sauf éventuellement le dernier, sont nuls. Ainsi
$$X\cap\ker u=\mathbb R u^{p-1}(x).$$
De même, $Y\cap\ker u$ est la droite engendrée par $u^{q-1}(y)$.

Si $z$ était non nul dans $X\cap Y$, ses itérés resteraient dans cette intersection, les deux espaces étant stables par $u$. Comme $u^p$ annule $X$, il y aurait un dernier itéré non nul de $z$. Ce vecteur serait dans $\ker u$, donc dans les deux droites précédentes. Or elles ont une intersection nulle par indépendance des vecteurs terminaux. Ainsi $X\cap Y=\{0\}$ ; en concaténant leurs bases, on obtient **une famille libre**.

### Q4
> [!INDICATION]
> Le nilindice garantit l'existence d'au moins une chaîne de longueur $p$. Pour obtenir une deuxième chaîne, prendre un antécédent d'un vecteur non nul de $\operatorname{Im}u\cap\ker u$.

> [!INDICATION]
> Si les extrémités de ces chaînes n'étaient pas colinéaires, combien de vecteurs libres Q3 fournirait-elle ?

#### Solution

La minimalité de $p$ donne $u^{p-1}\ne 0$. Choisissons $x$ tel que $w=u^{p-1}(x)\ne 0$. Comme $u^p(x)=0$, la première assertion de Q3 fournit $p$ vecteurs libres dans $E$, d'où $p\le n$.

Sous les hypothèses supplémentaires, $\operatorname{Im}u^{p-1}$ est incluse dans $\operatorname{Im}u$ car $p\ge 2$. Elle est aussi incluse dans $\ker u$ car $u^p=0$. En particulier, l'intersection $\operatorname{Im}u\cap\ker u$ contient le vecteur non nul $w$.

Si elle n'était pas réduite à la droite engendrée par $w$, on y trouverait un vecteur $z$ indépendant de $w$. Écrivons $z=u(y)$. Le vecteur $y$ donne une chaîne de longueur exactement $2$, puisque $u(y)\ne 0$ mais $u^2(y)=u(z)=0$. La deuxième assertion de Q3 rendrait libres les $p+2$ vecteurs des deux chaînes. C'est impossible puisque $p\ge n-1$. L'intersection est donc la droite $\mathbb Rw$. L'image de $u^{p-1}$ est incluse dans cette droite et contient $w$ ; finalement,
$$\boxed{\operatorname{Im}u^{p-1}=\operatorname{Im}u\cap\ker u}$$
et la dimension commune vaut $1$.

> [!PIEGE]
> Ce n'est pas nécessairement le noyau entier qui est une droite. En dimension trois, si $u(e_2)=e_1$ et si $u$ annule $e_1$ et $e_3$, son nilindice vaut $2$, son noyau est un plan et seule la droite $\mathbb Re_1$ est à la fois dans le noyau et dans l'image.

## Partie II — Endomorphismes de rang 1 d'un espace euclidien

Pour un vecteur $a$, la forme $\varphi_a$ associe à $z$ le scalaire $(a\mid z)$. Dans la notation $a\otimes x$ du problème, c'est **$x$ qui donne la direction de sortie** et $a$ qui permet de calculer le coefficient dans cette direction.

### Q5
> [!INDICATION]
> Combien de valeurs peut-on prescrire librement pour définir une forme linéaire ? Pour tester l'injectivité de $a\mapsto\varphi_a$, bien choisir le vecteur sur lequel évaluer $\varphi_a$.

#### Solution

Fixons une base de $E$ à $n$ vecteurs. La liste des valeurs d'une forme linéaire sur la base détermine la forme par linéarité. Réciproquement, toute liste de $n$ réels définit une telle forme. Cette correspondance est linéaire et bijective, d'où
$$\dim\mathcal L(E,\mathbb R)=n.$$

Par bilinéarité du produit scalaire réel, $a\mapsto\varphi_a$ est linéaire. Un vecteur du noyau de cette application est orthogonal à tous les vecteurs de $E$, en particulier à lui-même. Il est donc nul par définition positive du produit scalaire. La linéarité, l'injectivité et l'égalité des dimensions montrent qu'il s'agit d'**un isomorphisme**.

### Q6
> [!INDICATION]
> Pour une application à valeurs dans $\mathbb Rx$, isoler la coordonnée de l'image dans la base $(x)$ de cette droite. Quel type d'application scalaire obtient-on ?

#### Solution

Posons $\Theta_x(a)=a\otimes x$. La formule $\Theta_x(a)(z)=(a\mid z)x$ donne un endomorphisme d'image incluse dans $\mathbb Rx$. Elle est linéaire par rapport à $a$. Si $\Theta_x(a)=0$, le fait que $x$ soit non nul impose $(a\mid z)=0$ pour tout $z$. Par Q5, $a=0$ : $\Theta_x$ est injective.

Soit maintenant $w$ à image dans $\mathbb Rx$. En écrivant $w(z)=\ell(z)x$, on peut lire le coefficient par produit scalaire :
$$\ell(z)=\frac{(x\mid w(z))}{\|x\|^2}.$$
Cette formule montre que $\ell$ est linéaire. L'isomorphisme de Q5 donne un vecteur $a$ tel que $\ell=\varphi_a$. Alors $w(z)=(a\mid z)x$ pour tout $z$, ce qui signifie $w=\Theta_x(a)$. La surjectivité sur l'ensemble demandé est établie.

> [!METHODE]
> Factoriser une application à image dans une droite revient à séparer deux opérations : calculer une coordonnée par une forme linéaire, puis multiplier un vecteur fixé par cette coordonnée. L'application nulle correspond ici à $a=0$.

### Q7
> [!INDICATION]
> Dans une base orthonormée, comment exprimer par un produit scalaire le coefficient diagonal de la matrice d'un endomorphisme ?

#### Solution

Prenons une base orthonormée $(b_1,\ldots,b_n)$. Le coefficient diagonal d'indice $i$ de l'endomorphisme étudié est le produit scalaire de $b_i$ avec l'image de $b_i$. Donc
$$\begin{aligned}
\operatorname{tr}(a\otimes x)
 &=\sum_{i=1}^n (b_i\mid (a\otimes x)(b_i))\\
 &=\sum_{i=1}^n (a\mid b_i)(b_i\mid x)\\
 &= (a\mid x).
\end{aligned}$$
La dernière égalité vient de la décomposition de $x$ dans la base orthonormée. On retiendra la formule
$$\boxed{\operatorname{tr}(a\otimes x)=(a\mid x)}$$
Elle reste vraie lorsque $x$ est nul, ce qui permettra de l'utiliser sans distinguer les itérés nuls des itérés non nuls en Q16.

## Partie III — Deux lemmes

Le nilindice générique $p$ est le maximum des $\nu(w)$ pour $w\in V$. Il existe car ces entiers sont majorés par $n$, et il vaut au moins $2$ car $V\ne\{0\}$. Notons $K=K(V)$ l'espace engendré par $V^\bullet$, réunion des images des $w^{p-1}$. La méthode de la partie consiste à faire varier $w$ sur une droite $u+tv$ de $V$ et à comparer des coefficients de polynômes.

### Q8
> [!INDICATION]
> Développer le produit des $k$ facteurs en conservant leur ordre. Comment reconnaître le degré en $t$ d'un terme ?

> [!INDICATION]
> Pour l'unicité, se ramener aux polynômes scalaires en choisissant une base de $E$.

#### Solution

Dans chaque facteur, choisissons soit $u$, soit $tv$. Si $tv$ est choisi $i$ fois, on peut sortir le facteur scalaire $t^i$. Le produit d'endomorphismes restant est un mot de longueur $k$ contenant exactement $i$ fois $v$, et l'ordre de ses lettres est celui des facteurs de départ. En notant $f_i^{(k)}$ la somme de tous les mots ainsi obtenus à $i$ fixé, la distributivité donne
$$(u+tv)^k=\sum_{i=0}^k t^i f_i^{(k)}.$$

Pour l'unicité, soustrayons deux expressions possibles. Dans une base de $E$, chaque entrée de la différence est un polynôme scalaire nul sur $\mathbb R$. Tous ses coefficients sont donc nuls. Cela vaut pour toutes les entrées, donc les endomorphismes coefficients sont respectivement égaux.

À l'ordre zéro, il n'y a que le mot $u^k$. À l'ordre un, un mot dont l'unique $v$ a $i$ lettres à sa gauche s'écrit $u^i v u^{k-1-i}$. Ainsi $f_0^{(k)}=u^k$ et
$$\boxed{f_1^{(k)}=\sum_{i=0}^{k-1}u^i v u^{k-1-i}}$$

> [!PIEGE]
> Rien n'assure que $u$ et $v$ commutent. Déjà pour $k=2$, le coefficient linéaire est $uv+vu$, que l'on ne peut pas remplacer par $2uv$.

### Q9
> [!INDICATION]
> Quel exposant permet d'annuler $u+tv$ pour toutes les valeurs de $t$, même si son nilindice varie avec $t$ ?

#### Solution

La stabilité de $V$ par combinaison linéaire est essentielle : pour tout réel $t$, l'endomorphisme $u+tv$ reste dans $V$. Son nilindice est donc inférieur ou égal au même entier $p$. Il en résulte que $(u+tv)^p=0$ pour tout $t$.

Le polynôme à coefficients endomorphismes de Q8, pour $k=p$, est ainsi identiquement nul. En identifiant le coefficient de degré un, il vient
$$\boxed{\sum_{i=0}^{p-1}u^i v u^{p-1-i}=0}$$
Il s'agit d'une identité **d'endomorphismes**, avant toute prise de trace.

### Q10
> [!INDICATION]
> Dans chaque terme de la somme de Q8, faire passer un bloc de puissances de $u$ d'un bout à l'autre **sous la trace**.

> [!INDICATION]
> À quel coefficient du polynôme $t\mapsto\operatorname{tr}((u+tv)^{k+1})$ cette somme contribue-t-elle ?

#### Solution

La règle de cours est $\operatorname{tr}(AB)=\operatorname{tr}(BA)$. En prenant pour second bloc $u^{k-i}$, on obtient
$$\begin{aligned}
\operatorname{tr}(u^i v u^{k-i})
 &=\operatorname{tr}(u^{k-i}u^i v)\\
 &=\operatorname{tr}(u^k v).
\end{aligned}$$
Pour la puissance $k+1$, la somme donnant $f_1^{(k+1)}$ contient $k+1$ termes. Par linéarité,
$$\operatorname{tr}\big(f_1^{(k+1)}\big)=(k+1)\operatorname{tr}(u^k v).$$

D'autre part, $u+tv$ est nilpotent. Par Q1, la trace de sa puissance $k+1$ est donc nulle pour tout $t$. Le coefficient de $t$ dans cette trace est précisément la trace de $f_1^{(k+1)}$. En divisant par $k+1$, on obtient le lemme C :
$$\boxed{\operatorname{tr}(u^k v)=0\qquad(k\ge 0)}$$
Le cas $k=0$ est bien couvert : c'est l'identité $\operatorname{tr}(v)=0$.

### Q11
> [!INDICATION]
> Pour montrer qu'un vecteur est dans $K$, le tester contre tous les vecteurs de $K^\perp$. À quel ensemble appartient la valeur du polynôme vectoriel avant ce test ?

> [!INDICATION]
> Dans la somme de Q9, isoler le terme où $v$ est tout à gauche. Que peut-on mettre en facteur à gauche des termes restants ?

#### Solution

Fixons $y\in E$. Pour chaque $t$, le vecteur $(u+tv)^{p-1}(y)$ appartient à l'image de la puissance $(p-1)$-ième d'un élément de $V$ : il est dans $V^\bullet$, donc dans $K$. Pour tout $a\in K^\perp$, le polynôme scalaire
$$P_a(t)=(a\mid (u+tv)^{p-1}(y))$$
est ainsi identiquement nul. Son coefficient de degré un est $(a\mid f_1^{(p-1)}(y))$ d'après Q8. Ce coefficient est nul pour tout $a\in K^\perp$. Par l'identité du double orthogonal en dimension finie, **$f_1^{(p-1)}(y)$ appartient à $K$**.

Revenons à Q9. Son premier terme est $vu^{p-1}$ ; la somme des autres, après factorisation par $u$ à gauche, est $u f_1^{(p-1)}$. Appliquons l'identité à $y$ :
$$v(u^{p-1}(y))=-u\big(f_1^{(p-1)}(y)\big).$$
Le membre de droite est l'image par $u$ d'un vecteur de $K$ (qui est un sous-espace). Comme $u^{p-1}(y)$ parcourt toute l'image de $u^{p-1}$, on a bien
$$\boxed{v(x)\in u(K)\qquad\big(x\in\operatorname{Im}u^{p-1}\big)}$$

> [!METHODE]
> Si un polynôme vectoriel prend ses valeurs dans un sous-espace $F$, le produit scalaire avec tout $a\in F^\perp$ donne un polynôme scalaire nul. On en déduit l'appartenance à $F$ de chacun des coefficients vectoriels, sans avoir à calculer ces coefficients dans une base.

### Q12
> [!INDICATION]
> Combiner l'inclusion supposée pour $K$ avec Q11 pour décomposer un premier vecteur de $K$. On pourra ensuite décomposer de la même manière le vecteur qui reste sous $u$.

> [!INDICATION]
> Que vaut $u(x)$ pour ce choix de $u$ ? Quel rang de récurrence permettra d'éliminer entièrement le reste ?

#### Solution

Le vecteur $x$ étant dans $\operatorname{Im}u^{p-1}$, son image par $u$ est nulle. De plus, Q11 s'applique à chaque $v\in V$, ce qui donne $Vx\subset u(K)$. L'hypothèse $K\subset\mathbb Rx+Vx$ entraîne donc la propriété suivante : tout $z\in K$ s'écrit
$$z=\mu x+u(z'),\qquad z'\in K.$$

Fixons $y\in K$. Au rang $0$, on a la représentation demandée avec $y_0=y$ et $\lambda_0=0$. Au rang $1$, la propriété précédente, appliquée à $y$, fournit $y=\lambda_1x+u(y_1)$. Pour passer d'un rang $k\ge 1$ au suivant, supposons $y=\lambda_kx+u^k(y_k)$. Décomposons $y_k=\mu x+u(y_{k+1})$, où $y_{k+1}$ appartient à $K$. Comme $u^k(x)=0$ pour $k\ge 1$, on obtient
$$y=\lambda_kx+u^{k+1}(y_{k+1}).$$
Il suffit donc de garder $\lambda_{k+1}=\lambda_k$. Ceci prouve la représentation pour tout $k$.

En prenant $k=p$, la puissance de $u$ disparaît : tout $y\in K$ est sur la droite $\mathbb Rx$. En fait $K=\mathbb Rx$, car $x\in K$. Cette droite est annulée par $u$, donc $u(K)=\{0\}$. L'inclusion $Vx\subset u(K)$ donne enfin **$Vx=\{0\}$**. C'est le lemme D.

> [!PIEGE]
> Il n'est pas nécessaire de prouver que $K$ est stable par $u$. À chaque étape, c'est l'existence d'un antécédent $z'$ dans $K$ pour le reste $z-\mu x$ qui permet de recommencer.

## Partie IV — Démonstration du théorème B

On suppose le théorème acquis en dimension $n-1$, avec $n\ge 2$. On travaille d'abord avec un $x\ne 0$ **arbitraire**. Posons $D=\mathbb Rx$ et $H=D^\perp$, et notons $\pi$ la projection orthogonale sur $H$. On ne suppose pas que $H$ est stable par les endomorphismes considérés : c'est pourquoi on projette leurs images.

### Q13
> [!INDICATION]
> Chercher deux applications linéaires telles que chacun des quatre ensembles soit une image ou un noyau.

#### Solution

La première application est l'évaluation en $x$ :
$$\varepsilon_x:V\longrightarrow E,\qquad v\longmapsto v(x).$$
Elle est linéaire par définition des opérations sur les applications. Son image $Vx$ est donc un sous-espace de $E$. Son noyau $W$, formé des éléments de $V$ qui annulent $x$, est un sous-espace de $V$.

Pour $u\in W$, posons $\bar u=\pi\circ u|_H$. La restriction à $H$ est linéaire en $u$ et la composition à gauche par l'application fixée $\pi$ l'est aussi. Ainsi la seconde application,
$$\rho:W\longrightarrow\mathcal L(H),\qquad u\longmapsto\bar u,$$
est linéaire. Son image $\bar V$ est un sous-espace de $\mathcal L(H)$. Son noyau $Z$ est un sous-espace de $W$, donc aussi de $V$.

### Q14
> [!INDICATION]
> Appliquer le théorème du rang aux deux applications de Q13. La dimension du noyau de la première réapparaît comme dimension de départ pour la seconde.

#### Solution

Le théorème du rang pour l'évaluation donne
$$\dim V=\dim W+\dim(Vx).$$
Pour $\rho$, l'espace de départ est $W$, le noyau est $Z$ et l'image est $\bar V$. On a donc
$$\dim W=\dim Z+\dim\bar V.$$
En substituant, on obtient
$$\boxed{\dim V=\dim(Vx)+\dim Z+\dim\bar V}$$
La suite va majorer séparément $\dim(Vx)+\dim Z$ et $\dim\bar V$.

### Q15
> [!INDICATION]
> Pour $w\in Z$, examiner l'image de $D$, puis celle de $H$. À quel domaine d'application de Q6 cela ramène-t-il ?

#### Solution

Soit $w\in Z$. D'une part $w(x)=0$ puisque $w\in W$. D'autre part $\pi(w(h))=0$ pour chaque $h\in H$ puisque $\bar w=0$. L'image de $H$ par $w$ est donc contenue dans $\ker\pi$, qui est $D$. Tout vecteur de $E$ se décomposant sur $D$ et $H$, on en déduit $\operatorname{Im}w\subset D$.

L'application $\Theta_x:a\mapsto a\otimes x$ de Q6 est un isomorphisme de $E$ sur l'espace de tous les endomorphismes d'image incluse dans $D$. Le sous-espace $Z$ est dans cet espace d'arrivée. Prenons son image réciproque $L=\Theta_x^{-1}(Z)$. Alors $L$ est un sous-espace et $\Theta_x$ induit un isomorphisme de $L$ sur $Z$. On a les deux propriétés demandées :
$$Z=\{a\otimes x:a\in L\},$$
$$\dim L=\dim Z.$$

Enfin, pour chaque $a\in L$, l'endomorphisme $a\otimes x$ doit annuler $x$. Sa valeur en $x$ étant $(a\mid x)x$, et $x$ étant non nul, on a $(a\mid x)=0$. Ainsi **$x\in L^\perp$**.

### Q16
> [!INDICATION]
> Le lemme C annule une trace, tandis que Q7 transforme certaines traces en produits scalaires. Calculer l'action de $u^k(a\otimes x)$ sur un vecteur test pour relier ces deux résultats.

#### Solution

Fixons $a\in L$. Par Q15, $a\otimes x$ appartient à $Z$, donc à $V$. Pour chaque $u\in V$, le lemme C s'applique au couple $(u,a\otimes x)$. Le produit qui intervient dans la trace agit ainsi sur $z$ :
$$\begin{aligned}
\big(u^k(a\otimes x)\big)(z)
 &=u^k\big((a\mid z)x\big)\\
 &=(a\mid z)u^k(x).
\end{aligned}$$
Ce produit est donc $a\otimes u^k(x)$. D'après Q7, sa trace est $(a\mid u^k(x))$, tandis que le lemme C assure qu'elle est nulle. Le vecteur $u^k(x)$ est ainsi orthogonal à chaque $a\in L$. On a démontré
$$\boxed{u^k(x)\in L^\perp\qquad(u\in V,\ k\ge 0)}$$
Pour $k=1$, en faisant varier $u$, cela donne bien $Vx\subset L^\perp$.

> [!PIEGE]
> On n'a pas besoin que $u^k$ appartienne à $V$. L'hypothèse du lemme C porte sur $u$ et sur le second facteur ; la puissance apparaît dans sa conclusion.

### Q17
> [!INDICATION]
> Si un multiple non nul de $x$ appartenait à $Vx$, quel serait le statut de $x$ pour l'endomorphisme qui réalise cette valeur ?

#### Solution

Supposons $\lambda x\in Vx$ avec $\lambda\ne 0$. Il existerait alors $v\in V$ tel que $v(x)=\lambda x$. Le vecteur $x\ne 0$ serait propre pour la valeur propre non nulle $\lambda$. C'est impossible pour un nilpotent : en itérant jusqu'à un exposant $r$ qui annule $v$, on obtiendrait $0=\lambda^r x$.

Il s'ensuit que la somme de $D$ et de $Vx$ est directe. Ses deux termes sont contenus dans $L^\perp$ par Q15 et Q16. La dimension de cette somme est $1+\dim(Vx)$, alors que celle de $L^\perp$ est $n-\dim L$. La comparaison donne
$$\boxed{\dim(Vx)+\dim L\le n-1}$$

> [!PIEGE]
> La somme est directe parce que l'intersection est nulle. Rien ne dit ici que $x$ est orthogonal à $Vx$.

### Q18
> [!INDICATION]
> Pour $u\in W$, comparer $u(y)$ à $u(\pi(y))$ en examinant $y-\pi(y)$. Utiliser cette comparaison pour itérer $\bar u$.

#### Solution

Pour tout $y\in E$, la différence $y-\pi(y)$ appartient à $D$. Or $u$ annule toute la droite $D$ puisqu'il annule $x$. Ainsi $u\circ\pi=u$ sur $E$.

Montrons par récurrence, pour $z\in H$, la formule
$$\bar u^k(z)=\pi(u^k(z)).$$
Pour $k=0$, elle dit que $z=\pi(z)$, ce qui est vrai sur $H$. Si elle vaut au rang $k$, la définition de $\bar u$ donne
$$\begin{aligned}
\bar u^{k+1}(z)
 &=\pi\big(u(\bar u^k(z))\big)\\
 &=\pi\big(u(\pi(u^k(z)))\big)\\
 &=\pi(u^{k+1}(z)).
\end{aligned}$$
La dernière étape utilise $u\circ\pi=u$, et non une commutation de $u$ avec $\pi$.

Prenons $k=\nu(u)$. Le membre de droite est alors nul pour tout $z\in H$, donc $\bar u$ est nilpotent, avec $\nu(\bar u)\le\nu(u)$. Tout élément de $\bar V$ étant ainsi obtenu à partir d'un élément de $W$, **le sous-espace $\bar V$ est nilpotent**.

### Q19
> [!INDICATION]
> Appliquer la borne admise en dimension $\dim H$. Dans la formule de Q14, comparer la somme des majorants à la dimension imposée à $V$.

> [!INDICATION]
> Revenir ensuite à l'inclusion de sous-espaces utilisée en Q17. Quelle information supplémentaire donne maintenant la dimension ?

#### Solution

Le théorème A est applicable à $\bar V$ par Q18, et $H$ a pour dimension $n-1$. Il donne
$$\dim\bar V\le\frac{(n-1)(n-2)}2.$$
D'autre part, $\dim Z=\dim L$ par Q15, et Q17 majore $\dim(Vx)+\dim L$ par $n-1$. Dans l'identité de Q14, ces deux majorations donnent donc
$$\dim V\le (n-1)+\frac{(n-1)(n-2)}2.$$
Or le membre de droite vaut $n(n-1)/2$, dimension exacte de $V$. Si l'une des deux majorations était stricte, la somme serait strictement inférieure à cette dimension. On obtient donc séparément
$$\boxed{\dim\bar V=\frac{(n-1)(n-2)}2}$$
et $\dim(Vx)+\dim L=n-1$. En ajoutant $1$ et en utilisant que $D$ est en somme directe avec $Vx$, cette dernière identité devient
$$\boxed{\dim(D\oplus Vx)+\dim L=n}$$

L'espace $D\oplus Vx$ est contenu dans $L^\perp$ et a maintenant la même dimension que lui. Il vient
$$\boxed{D\oplus Vx=L^\perp}$$
Par Q16, on peut donc affirmer que **tous les itérés $v^k(x)$ sont dans $D\oplus Vx$**, même si $v^k$ n'est pas lui-même dans $V$.

### Q20
> [!INDICATION]
> Après application de la récurrence sur $H$, a-t-on seulement une inclusion dans l'espace des matrices triangulaires supérieures strictes ? Chercher dans cet espace l'élément construit en Q2.

> [!INDICATION]
> Si tout $V$ annule $x$, compléter la base trouvée sur $H$. Où placer $x$ pour que la composante effacée par $\pi$ ne gêne pas la triangularité ?

#### Solution

**Nilindice générique.** La première égalité de Q19 dit que $\bar V$ atteint en dimension $n-1$ la borne du théorème A. Comme $\bar V$ est nilpotent, l'hypothèse de récurrence donne une base $\mathcal H=(h_1,\ldots,h_{n-1})$ de $H$ dans laquelle tous ses éléments sont triangulaires supérieurs stricts. L'inclusion $\bar V\subset N_{\mathcal H}$ est une égalité : les deux espaces ont la même dimension par Q2 et Q19.

Ainsi, le décalage de Q2 sur cette base de $H$ appartient à $\bar V$. Il a pour nilindice $n-1$ ; si $n=2$, il s'agit du décalage nul sur une droite, de nilindice $1$. Choisissons $u\in W$ qui se projette sur ce décalage. Q18 montre que son nilindice est au moins aussi grand que celui du décalage. Comme $W\subset V$, on a
$$\boxed{p\ge n-1}$$

**Cas d'un vecteur annulé par tout $V$.** Si $Vx=\{0\}$, on a $W=V$. Prenons la base $\mathcal B=(x,h_1,\ldots,h_{n-1})$ de $E$. La première colonne de la matrice de tout $v\in V$ est nulle. Pour les autres colonnes, les composantes dans $H$ sont celles de la matrice $T_v$ de $\bar v$ dans $\mathcal H$, puisque $\pi(v(h_j))=\bar v(h_j)$. La matrice entière est donc de la forme
$$\operatorname{Mat}_{\mathcal B}(v)=\begin{pmatrix}0&\ell_v\\0&T_v\end{pmatrix},$$
où $\ell_v$ est une ligne. Comme $T_v$ est triangulaire supérieure stricte, la matrice entière l'est aussi. **La base ne dépend pas de $v$.**

### Q21
> [!INDICATION]
> Distinguer les endomorphismes qui atteignent le nilindice générique des autres. Dans le premier cas, quelle information Q4 fournit-elle sur l'image recherchée ?

> [!INDICATION]
> Parmi les itérés de $x$ par $v$, considérer le dernier qui ne soit pas nul. À quoi sert exactement l'hypothèse $v(x)\ne 0$ ?

#### Solution

Changeons le choix de $x$ : prenons-le dans $V^\bullet\setminus\{0\}$. C'est possible car $V$ est non nul pour $n\ge 2$ et un élément de nilindice maximal $p$ a sa puissance $(p-1)$-ième non nulle. Les résultats de Q19 restent valables, car ils avaient été établis pour tout vecteur non nul. Pour ce choix, notons $S=\mathbb Rx\oplus Vx$.

Soit $v$ comme dans la question. Si $\nu(v)<p$, l'image de $v^{p-1}$ est nulle et l'inclusion est immédiate. Reste le cas $\nu(v)=p$. On sait que $p\ge n-1$ par Q20 et que $p\ge 2$ car $V$ contient un élément non nul. D'après Q4,
$$\operatorname{Im}v^{p-1}=\operatorname{Im}v\cap\ker v,$$
et cet espace est une droite. Pour montrer que cette droite est incluse dans $S$, il suffit d'en trouver **un seul vecteur non nul** dans $S$.

Soit $m$ le dernier exposant tel que $v^m(x)\ne 0$. Cet exposant existe par nilpotence. L'hypothèse $v(x)\ne 0$ garantit $m\ge 1$, donc $v^m(x)$ est dans l'image de $v$. Il est dans le noyau de $v$ par définition de $m$. C'est ainsi un générateur de la droite cherchée, et il appartient à $S$ par Q19. Par conséquent,
$$\boxed{\operatorname{Im}v^{p-1}\subset S}$$

> [!PIEGE]
> Même si $v$ a pour nilindice $p$, rien n'oblige $v^{p-1}(x)$ à être non nul. On utilise le dernier itéré non nul **de ce vecteur $x$**, sans imposer son exposant.

### Q22
> [!INDICATION]
> L'équation $(v+tv_0)(x)=0$ peut-elle avoir deux solutions distinctes en $t$ ? Examiner ensuite les autres valeurs du paramètre.

> [!INDICATION]
> Adapter à l'espace $S$ le test par orthogonalité de Q11. De combien de zéros a-t-on besoin pour conclure qu'un polynôme est identiquement nul ?

#### Solution

Supposons $v_0(x)\ne 0$ et fixons un élément quelconque $v\in V$, y compris un élément qui annule $x$. Pour deux réels distincts $t_1,t_2$, les valeurs de $(v+tv_0)(x)$ diffèrent de $(t_1-t_2)v_0(x)$, qui est non nul. Le vecteur $(v+tv_0)(x)$ ne peut donc s'annuler que pour une valeur de $t$ au plus.

Pour tout autre $t$, on applique Q21 à $v+tv_0$, qui appartient à $V$. Ainsi $(v+tv_0)^{p-1}(z)$ appartient à $S$ pour tout $z\in E$. Prenons un vecteur $a\in S^\perp$. À $z$ fixé, la fonction
$$t\longmapsto (a\mid(v+tv_0)^{p-1}(z))$$
est polynomiale par Q8 et s'annule pour tous les $t$ sauf éventuellement un. Elle est donc nulle sur $\mathbb R$ tout entier. En particulier sa valeur en zéro est nulle, **même si zéro était la valeur exceptionnelle**.

Le vecteur $v^{p-1}(z)$ est donc orthogonal à $S^\perp$. Il appartient à $S$ par double orthogonalité. Cela valant pour chaque $z$, on a étendu l'inclusion de Q21 à **tout $v\in V$** sous l'hypothèse de Q22.

### Q23
> [!INDICATION]
> Partir de la négation de ce que l'on souhaite pour $Vx$. Passer ensuite des images individuelles de Q22 à l'espace qu'elles engendrent. Quel lemme de la partie III devient applicable ?

#### Solution

Le $x$ choisi est non nul et appartient à $V^\bullet$. S'il n'était pas annulé par tout $V$, il existerait $v_0\in V$ tel que $v_0(x)\ne 0$. La conclusion de Q22 s'appliquerait. Puisque $\operatorname{Im}v^{p-1}\subset S$ pour chaque $v\in V$, leur réunion $V^\bullet$ serait incluse dans $S$. Et puisque $S$ est un espace vectoriel, on aurait aussi
$$K(V)\subset\mathbb Rx+Vx.$$
Ce sont exactement les hypothèses du lemme D. D'après ce lemme, tous les $v\in V$ annuleraient $x$, contrairement au choix de $v_0$.

Ainsi $Vx=\{0\}$. La seconde assertion de Q20 construit alors la base commune cherchée. Le cas initial $n=1$ étant vérifié (seul l'espace nul est de la dimension imposée), **le théorème B est établi par récurrence**.

## Bilan

- **Chaînes de nilpotence.** Pour obtenir des vecteurs libres, choisir un vecteur dont le dernier itéré non nul est connu. Pour contrôler l'intersection d'une image et d'un noyau, chercher si une seconde chaîne pourrait coexister avec la première compte tenu de la dimension.
- **Identités polynomiales.** Une propriété valable sur toute la droite $u+tv$ contraint chaque coefficient du développement. La trace permet de permuter circulairement des facteurs ; le produit scalaire avec un vecteur de l'orthogonal permet de tester l'appartenance à un sous-espace.
- **Cas d'égalité d'une borne.** Les deux applications linéaires de Q13 décomposent la dimension en contributions que l'on sait majorer. Lorsque leur somme atteint la borne, chacune l'atteint : c'est ce qui autorise la récurrence sur $H$.
- **Base commune.** Le point décisif n'est pas de trigonaliser séparément chaque élément. Il faut d'abord trouver le **même premier vecteur** annulé par tous. Les Q21 à Q23 le trouvent parmi les extrémités des chaînes de longueur maximale ; Q20 montre alors comment compléter la base.
