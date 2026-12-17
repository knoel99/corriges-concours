# Mines-Ponts PSI — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le théorème A, admis, majore par $n(n-1)/2$ la dimension d'un sous-espace vectoriel nilpotent de $\mathcal L(E)$. Le problème caractérise le cas d'égalité : il s'agit de trouver **une même base** dans laquelle tous les éléments du sous-espace sont triangulaires supérieurs stricts. Les chaînes de vecteurs itérés, les endomorphismes de rang un et deux lemmes sur les espaces nilpotents préparent une récurrence sur $n$. On note $\nu(u)$ le nilindice de $u$.

## Partie I — Généralités sur les endomorphismes nilpotents

### Q1
#### Solution

Sur $\mathbb C$, le polynôme caractéristique de $M$ est scindé. Ainsi, $M$ est semblable sur $\mathbb C$ à une matrice triangulaire supérieure $T$. Pour $r=\nu(u)$, on a $T^r=0$ par similitude. Or le coefficient diagonal d'indice $i$ de $T^r$ est $T_{ii}^r$. Tous les $T_{ii}$ sont donc nuls.

Pour tout $k\ge 1$, la matrice $T^k$ a elle aussi sa diagonale nulle. Comme $M^k$ lui est semblable, l'invariance de la trace donne
$$\boxed{\operatorname{tr}(u^k)=0\qquad(k\ge 1)}$$

### Q2
#### Solution

L'application $\operatorname{Mat}_{\mathcal B}$ est un isomorphisme de $\mathcal L(E)$ sur $M_n(\mathbb R)$. L'espace $N_{\mathcal B}$ est l'image réciproque par cet isomorphisme du sous-espace $T_n^{++}(\mathbb R)$. C'est donc un sous-espace vectoriel et
$$\boxed{\dim N_{\mathcal B}=\frac{n(n-1)}2}$$

Posons $F_i=\operatorname{Vect}(e_1,\ldots,e_i)$, avec $F_0=\{0\}$. Tout élément de $N_{\mathcal B}$ envoie $F_i$ dans $F_{i-1}$ pour $i\ge 1$, donc sa puissance $n$-ième est nulle. En particulier, le décalage $s$ défini par $s(e_1)=0$ et $s(e_i)=e_{i-1}$ pour $i\ge 2$ appartient à $N_{\mathcal B}$. Comme $s^{n-1}(e_n)=e_1\ne 0$, **son nilindice est $n$**.

### Q3
#### Solution

Supposons qu'il existe une relation non triviale entre les $u^i(x)$, pour $0\le i<p$. Notons $j$ le plus petit indice de coefficient non nul $\alpha_j$. En appliquant $u^{p-1-j}$ à la relation, tous les termes d'indice supérieur à $j$ disparaissent. Il reste $\alpha_j u^{p-1}(x)=0$, ce qui est impossible. **La première chaîne est libre.**

Supposons maintenant les deux vecteurs terminaux indépendants. Dans une relation non triviale entre les deux chaînes, considérons le plus grand des entiers suivants : les $p-1-i$ pour lesquels le coefficient de $u^i(x)$ est non nul, et les $q-1-j$ pour lesquels celui de $u^j(y)$ est non nul. Notons $m$ ce maximum. Après application de $u^m$, seuls subsistent les termes réalisant le maximum, au plus un par chaîne. On obtient donc une relation entre $u^{p-1}(x)$ et $u^{q-1}(y)$ dont au moins un coefficient est non nul. C'est contradictoire. **La famille des deux chaînes concaténées est libre.**

### Q4
#### Solution

Par minimalité de $p$, il existe $x$ tel que $w=u^{p-1}(x)$ soit non nul. La chaîne issue de $x$ est libre par Q3 et compte $p$ vecteurs. Ainsi $\boxed{p\le n}$.

Supposons $p\ge n-1$ et $p\ge 2$. L'image de $u^{p-1}$ est incluse dans $\operatorname{Im}u\cap\ker u$, car $p-1\ge 1$ et $u^p=0$. Si cette intersection contenait un vecteur $z$ indépendant de $w$, on pourrait écrire $z=u(y)$, avec $u^2(y)=0$. Par Q3, la chaîne de longueur $p$ issue de $x$ et celle de longueur $2$ issue de $y$ formeraient une famille libre de $p+2>n$ vecteurs. C'est impossible. L'intersection est donc la droite $\mathbb Rw$, qui est contenue dans $\operatorname{Im}u^{p-1}$. Ainsi
$$\boxed{\operatorname{Im}u^{p-1}=\operatorname{Im}u\cap\ker u}$$
et cet espace est **de dimension un**.

## Partie II — Endomorphismes de rang 1 d'un espace euclidien

### Q5
#### Solution

Une forme linéaire est déterminée par ses valeurs, arbitraires, sur une base de $E$. Par conséquent,
$$\boxed{\dim\mathcal L(E,\mathbb R)=\dim E}$$
L'application $a\mapsto\varphi_a$, où $\varphi_a(z)=(a\mid z)$, est linéaire par bilinéarité du produit scalaire. Si $\varphi_a=0$, l'évaluation en $a$ donne $\|a\|^2=0$, donc $a=0$. L'application est injective entre espaces de même dimension finie : **c'est un isomorphisme**.

### Q6
#### Solution

Fixons $x\ne 0$. L'application $\Theta_x:a\mapsto a\otimes x$ est linéaire, puisque $(a\otimes x)(z)=(a\mid z)x$. Ses valeurs sont des endomorphismes d'image incluse dans $\mathbb Rx$.

Réciproquement, pour tout endomorphisme $w$ d'image incluse dans cette droite, écrivons $w(z)=\ell(z)x$. Le scalaire $\ell(z)$ est unique car $x\ne 0$. La linéarité de $w$ et cette unicité entraînent la linéarité de $\ell$. Par Q5, il existe un unique $a$ tel que $\ell=\varphi_a$. Ainsi $w=a\otimes x$, avec unicité de $a$ : **$\Theta_x$ est la bijection linéaire demandée**.

### Q7
#### Solution

Complétons $x$ en une base dont il est le premier vecteur. La matrice de $a\otimes x$ n'a de coefficients éventuellement non nuls que sur sa première ligne. Son premier coefficient diagonal vaut $(a\mid x)$, puisque l'image de $x$ est $(a\mid x)x$. Ainsi
$$\boxed{\operatorname{tr}(a\otimes x)=(a\mid x)}$$
La formule vaut également pour $x=0$, les deux membres étant nuls.

## Partie III — Deux lemmes

On pose $p=\max_{w\in V}\nu(w)$. Ce maximum existe par Q4, et $p\ge 2$ car $V$ contient un endomorphisme non nul. On note $V^\bullet$ la réunion des images des $w^{p-1}$ pour $w\in V$, et $K=K(V)$ l'espace engendré par cette réunion.

### Q8
#### Solution

Par distributivité, dans le produit des $k$ facteurs $u+tv$, chaque choix de $i$ facteurs $tv$ donne $t^i$ fois un produit ordonné de $k$ endomorphismes. En sommant ces produits pour chaque $i$, on obtient des coefficients $f_i^{(k)}$ tels que
$$(u+tv)^k=\sum_{i=0}^k t^i f_i^{(k)}.$$
Dans une base fixée, chaque entrée matricielle est un polynôme réel en $t$. Deux développements égaux pour tout $t$ ont donc, entrée par entrée, les mêmes coefficients. Cela établit l'unicité.

Le terme constant est $f_0^{(k)}=u^k$. En plaçant l'unique facteur $v$ à chacune des $k$ positions possibles, on obtient
$$\boxed{f_1^{(k)}=\sum_{i=0}^{k-1}u^i v u^{k-1-i}}$$

### Q9
#### Solution

Pour tout réel $t$, l'endomorphisme $u+tv$ appartient à $V$ et sa puissance $p$-ième est donc nulle. Par l'unicité de Q8, tous les coefficients de ce développement sont nuls. Celui de $t$ donne
$$\boxed{\sum_{i=0}^{p-1}u^i v u^{p-1-i}=0}$$

### Q10
#### Solution

Par cyclicité de la trace, $\operatorname{tr}(u^i v u^{k-i})=\operatorname{tr}(u^k v)$ pour $0\le i\le k$. Par Q8,
$$\operatorname{tr}\big(f_1^{(k+1)}\big)=(k+1)\operatorname{tr}(u^k v).$$
D'après Q1, le polynôme $\operatorname{tr}((u+tv)^{k+1})$ est nul pour tout réel $t$. Son coefficient de degré un est donc nul. Comme $k+1\ne 0$, le **lemme C** en résulte :
$$\boxed{\operatorname{tr}(u^k v)=0\qquad(k\ge 0)}$$

### Q11
#### Solution

Pour $y\in E$ et $a\in K^\perp$, le polynôme $t\mapsto(a\mid (u+tv)^{p-1}(y))$ est identiquement nul : le vecteur testé appartient à $V^\bullet$, donc à $K$. Son coefficient de degré un est $(a\mid f_1^{(p-1)}(y))$. Ainsi $f_1^{(p-1)}(y)$ est orthogonal à $K^\perp$, donc **appartient à $K$**.

En isolant le terme d'indice zéro dans Q9 et en utilisant Q8 pour les autres termes, on trouve
$$v u^{p-1}+u f_1^{(p-1)}=0.$$
Si $x=u^{p-1}(y)$, alors $v(x)=-u(f_1^{(p-1)}(y))$. Ainsi
$$\boxed{v(x)\in u(K)\qquad\big(x\in\operatorname{Im}u^{p-1}\big)}$$

### Q12
#### Solution

Comme $x\in\operatorname{Im}u^{p-1}$, on a $u(x)=0$. De plus $Vx\subset u(K)$ par Q11. L'hypothèse sur $K$ entraîne donc que tout $z\in K$ s'écrit $z=\mu x+u(z')$ avec $z'\in K$.

Soit $y\in K$. Pour $k=0$, prenons $\lambda_0=0$ et $y_0=y$. Supposons $y=\lambda_k x+u^k(y_k)$ avec $y_k\in K$. Décomposons $y_k=\mu x+u(y_{k+1})$ comme ci-dessus. Alors
$$y=\lambda_k x+\mu u^k(x)+u^{k+1}(y_{k+1}).$$
Comme $u^k(x)\in\mathbb Rx$ pour tout $k\ge 0$, les deux premiers termes se regroupent en $\lambda_{k+1}x$. La décomposition demandée existe donc à tout rang.

Au rang $p$, il reste $y=\lambda_p x$. Ainsi $K\subset\mathbb Rx$, et même $K=\mathbb Rx$ puisque $x\in V^\bullet$. Il s'ensuit que $u(K)=\{0\}$. Par Q11, **$v(x)=0$ pour tout $v\in V$**, ce qui établit le lemme D.

## Partie IV — Démonstration du théorème B

On suppose $n\ge 2$ et le théorème B acquis en dimension $n-1$. L'espace $V$ est nilpotent de dimension $n(n-1)/2$. Pour $x\ne 0$, notons $D=\mathbb Rx$ et $H=D^\perp$ ; $\pi$ désigne la projection orthogonale sur $H$. On note $\bar u=\pi\circ u|_H$ pour $u\in W$, et $\bar V$ l'espace image de cette opération.

### Q13
#### Solution

L'évaluation $\varepsilon_x:v\mapsto v(x)$ est linéaire sur $V$. Son image $Vx$ est un sous-espace de $E$, et son noyau $W$ un sous-espace de $V$. L'application $\rho:u\mapsto\bar u$ de $W$ dans $\mathcal L(H)$ est aussi linéaire, par linéarité de la restriction et de la composition avec $\pi$. Son image $\bar V$ est un sous-espace de $\mathcal L(H)$ et son noyau $Z$ un sous-espace de $W$, donc de $V$.

### Q14
#### Solution

Par le théorème du rang pour $\varepsilon_x$, on a $\dim V=\dim(Vx)+\dim W$. Appliqué à $\rho$, le même théorème donne $\dim W=\dim Z+\dim\bar V$. D'où
$$\boxed{\dim V=\dim(Vx)+\dim Z+\dim\bar V}$$

### Q15
#### Solution

Un élément $w\in Z$ annule $x$, et $w(H)\subset\ker\pi=D$ puisque $\bar w=0$. Comme $E=D\oplus H$, l'image de $w$ est incluse dans $D$. Par Q6, on peut donc prendre $L=\Theta_x^{-1}(Z)$. C'est un sous-espace de $E$, et la restriction de $\Theta_x$ à $L$ est un isomorphisme sur $Z$. Ainsi
$$\boxed{Z=\{a\otimes x:a\in L\}}$$
avec $\dim L=\dim Z$. Pour $a\in L$, l'endomorphisme $a\otimes x$ appartient à $W$. Il annule donc $x$, ce qui impose $(a\mid x)=0$ car $x\ne 0$. Ainsi **$x\in L^\perp$**.

### Q16
#### Solution

Pour $u\in V$ et $a\in L$, le lemme C donne $\operatorname{tr}(u^k(a\otimes x))=0$. Or, en appliquant le produit à un vecteur quelconque,
$$u^k(a\otimes x)=a\otimes u^k(x).$$
La trace du membre de droite est $(a\mid u^k(x))$ par Q7. Ce scalaire étant nul pour tout $a\in L$, on a
$$\boxed{u^k(x)\in L^\perp\qquad(u\in V,\ k\ge 0)}$$
En particulier, $Vx\subset L^\perp$.

### Q17
#### Solution

Si $v(x)=\lambda x$ pour un $v\in V$ et un $\lambda\ne 0$, alors $v^r(x)=\lambda^r x\ne 0$ pour tout $r\ge 1$, en contradiction avec la nilpotence de $v$. Aucun multiple non nul de $x$ n'appartient donc à $Vx$. Par Q15 et Q16, $D\oplus Vx$ est alors un sous-espace de $L^\perp$. En prenant les dimensions, on trouve $1+\dim(Vx)\le n-\dim L$, soit
$$\boxed{\dim(Vx)+\dim L\le n-1}$$

### Q18
#### Solution

Pour $u\in W$, on a $u\circ\pi=u$ car tout vecteur diffère de sa projection par un élément de $D$, que $u$ annule. Pour $z\in H$, l'égalité $\bar u^k(z)=\pi(u^k(z))$ est vraie au rang zéro puisque $\pi(z)=z$. Si elle vaut au rang $k$, alors
$$\begin{aligned}
\bar u^{k+1}(z)&=\pi\big(u(\pi(u^k(z)))\big)\\
&=\pi(u^{k+1}(z)).
\end{aligned}$$
Elle vaut donc pour tout $k\ge 0$. Toute puissance qui annule $u$ annule aussi $\bar u$. Ainsi **$\bar V$ est un sous-espace vectoriel nilpotent de $\mathcal L(H)$**.

### Q19
#### Solution

Par Q18 et le théorème A en dimension $n-1$,
$$\dim\bar V\le\frac{(n-1)(n-2)}2.$$
Dans la décomposition de Q14, la somme $\dim(Vx)+\dim Z$ est majorée par $n-1$ d'après Q15 et Q17. Les deux majorants ont pour somme $n(n-1)/2$, exactement la dimension de $V$. Les deux bornes sont donc atteintes :
$$\boxed{\dim\bar V=\frac{(n-1)(n-2)}2}$$
et, puisque $\dim D=1$,
$$\boxed{\dim(D\oplus Vx)+\dim L=n}$$
L'inclusion de Q17 est par conséquent une égalité :
$$\boxed{L^\perp=D\oplus Vx}$$
Par Q16, cet espace contient $v^k(x)$ pour tout $v\in V$ et tout $k\ge 0$.

### Q20
#### Solution

D'après Q18 et Q19, l'hypothèse de récurrence s'applique à $\bar V$. Dans une certaine base $\mathcal H=(h_1,\ldots,h_{n-1})$ de $H$, ses éléments sont tous triangulaires supérieurs stricts. Par égalité des dimensions, $\bar V=N_{\mathcal H}$. Par Q2, il existe donc $\bar u\in\bar V$ de nilindice $n-1$. Prenons un antécédent $u\in W$. D'après Q18, son nilindice est au moins celui de $\bar u$. On obtient
$$\boxed{p=\max_{v\in V}\nu(v)\ \ge n-1}$$

Si $Vx=\{0\}$, alors $W=V$. Pour tout $v\in V$, on a $v(x)=0$, et $v(h_j)$ ne diffère de $\bar v(h_j)$ que par un vecteur de $D$. Il appartient donc à $\operatorname{Vect}(x,h_1,\ldots,h_{j-1})$. Ainsi **la base $(x,h_1,\ldots,h_{n-1})$ convient simultanément pour tous les éléments de $V$**.

### Q21
#### Solution

Choisissons désormais $x\in V^\bullet\setminus\{0\}$ et posons $S=D\oplus Vx$ pour ce choix de $x$. Un tel choix est possible : $V\ne\{0\}$ et un élément de nilindice $p$ a sa puissance $(p-1)$-ième non nulle.

Soit $v\in V$ avec $v(x)\ne 0$. Si $\nu(v)<p$, alors $v^{p-1}=0$. Sinon $\nu(v)=p$, avec $p\ge n-1$ par Q20 et $p\ge 2$. Par Q4, l'image de $v^{p-1}$ est la droite $\operatorname{Im}v\cap\ker v$. Soit $m$ le plus grand entier tel que $v^m(x)\ne 0$. Comme $m\ge 1$, ce vecteur appartient à $\operatorname{Im}v$ ; il est également dans $\ker v$ et engendre donc la droite considérée. Or $v^m(x)\in S$ par Q19. Dans tous les cas,
$$\boxed{\operatorname{Im}v^{p-1}\subset S}$$

### Q22
#### Solution

Supposons $v_0(x)\ne 0$. Fixons $v\in V$. L'équation $v(x)+t v_0(x)=0$ a au plus une solution réelle. Pour tous les autres $t$, la question Q21 s'applique à $v+t v_0\in V$. Soient $z\in E$ et $a\in S^\perp$. Le polynôme
$$t\longmapsto (a\mid (v+t v_0)^{p-1}(z))$$
s'annule donc pour une infinité de valeurs de $t$. Il est identiquement nul. En $t=0$, il vient $(a\mid v^{p-1}(z))=0$. En faisant varier $a$, puis $z$, on obtient
$$\boxed{\operatorname{Im}v^{p-1}\subset S\qquad(v\in V)}$$

### Q23
#### Solution

Si $Vx\ne\{0\}$, il existe $v_0$ comme en Q22. Toutes les images dont la réunion forme $V^\bullet$ sont alors incluses dans $S$. Comme $S$ est un sous-espace vectoriel, $K(V)\subset S$. Le lemme D, applicable à ce $x\in V^\bullet\setminus\{0\}$, donne $Vx=\{0\}$, contradiction.

Ainsi $Vx=\{0\}$, et Q20 fournit la base voulue de $E$. En dimension $1$, l'espace $V$ est nul et toute base convient. **La récurrence établit le théorème B en toute dimension $n>0$.**

## Bilan

Les sous-espaces nilpotents de dimension $n(n-1)/2$ sont **exactement les espaces $N_{\mathcal B}$**, où $\mathcal B$ parcourt les bases de $E$ : le théorème B donne l'inclusion dans l'un de ces espaces, donc l'égalité par dimension ; la réciproque résulte de Q2.
