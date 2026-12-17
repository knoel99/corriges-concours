# X MP — Deuxième composition de mathématiques 1997 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème d'interpolation comporte treize questions en quatre parties. La première étudie la division par le produit de Vandermonde, la deuxième applique cette division à des déterminants, la troisième construit l'interpolant de Lagrange et la dernière impose aussi des valeurs aux dérivées, selon le principe de l'interpolation d'Hermite. L'épreuve dure quatre heures et la calculatrice est interdite.

On reprend l'action $T_s(P)(x_1,\ldots,x_n)=P(x_{s(1)},\ldots,x_{s(n)})$ de l'énoncé et l'on pose

$$V_n(x_1,\ldots,x_n)=\prod_{1\le i<j\le n}(x_i-x_j).$$

Pour $n=1$, le produit vide vaut $1$ et, dans la deuxième partie, le déterminant se réduit à $P_f(x_1)=f(x_1)$, d'où $Q_f(x_1)=f(x_1)$.

## Première partie

### Q1

#### Solution

Pour $P\in F_2$, développons le polynôme $P(x_2+h,x_2)$ en puissances de $h$, à coefficients dans $\mathbb R[x_2]$. Son terme constant $P(x_2,x_2)$ est nul. Il existe donc un polynôme $B(h,x_2)$ tel que $P(x_2+h,x_2)=hB(h,x_2)$. En posant $Q_P(x_1,x_2)=B(x_1-x_2,x_2)$, on obtient

$$\boxed{P(x_1,x_2)=(x_1-x_2)Q_P(x_1,x_2)}.$$

Deux quotients éventuels coïncident lorsque $x_1\ne x_2$, puis partout par continuité. Pour $n>2$, on utilise la factorisation $P=V_nQ_P$ admise par l'énoncé.

### Q2

#### Solution

Soit $s\in S_n$ et soit $\varepsilon(s)$ sa signature. Dans $T_s(V_n)$, chaque paire d'indices apparaît une fois. La remise en ordre des facteurs change leur signe aux inversions de $s$.

$$T_s(V_n)=\varepsilon(s)V_n.$$

Comme $T_s(P)\in F_n$ et que $T_s$ respecte les produits, l'unicité du quotient donne

$$\boxed{Q_{T_s(P)}=\varepsilon(s)T_s(Q_P)}.$$

### Q3

#### Solution

On dérive $P=(x_1-x_2)Q_P$ avant d'évaluer en $(x,x)$. Le terme où la dérivée porte sur $Q_P$ s'annule en ce point. Les dérivées du facteur $x_1-x_2$ donnent respectivement $1$ et $-1$.

$$\boxed{Q_P(x,x)=(\partial_1P)(x,x)}.$$

$$\boxed{Q_P(x,x)=-(\partial_2P)(x,x)}.$$

### Q4

#### Solution

Le produit $V_3$ vaut $(x_1-x_2)(x_1-x_3)(x_2-x_3)$. En dérivant $P=V_3Q_P$ en $x_1$ et en prenant $x_1=x_2=x$ et $x_3=y$, seul subsiste le terme où l'on a dérivé $x_1-x_2$. Pour $x\ne y$, on obtient

$$\boxed{Q_P(x,x,y)=\frac{(\partial_1P)(x,x,y)}{(x-y)^2}}.$$

Pour la diagonale complète, on fixe plutôt $x_1=x_3=x$ après cette même dérivation. Seul subsiste le terme où la dérivée porte sur $x_1-x_3$, donc

$$(\partial_1P)(x,t,x)=-(t-x)^2Q_P(x,t,x).$$

On dérive deux fois en $t$, puis on évalue en $t=x$. Seule la dérivée seconde de $(t-x)^2$ contribue. Les dérivées partielles de $P$ commutent car $P$ est polynomial.

$$\boxed{Q_P(x,x,x)=-\frac12(\partial_1\partial_2^2P)(x,x,x)}.$$

## Deuxième partie

### Q5

#### Solution

Pour $f(X)=X^{n-1}$, les colonnes de $P_f$ portent les puissances décroissantes de $n-1$ à $0$. Pour $n\ge 2$, deux variables égales donnent deux lignes égales, donc $V_n$ divise $P_f$. Tous les termes du déterminant ont le même degré total $n(n-1)/2$, qui est aussi celui de $V_n$. Le quotient est donc constant. Le monôme $\prod_{i=1}^n x_i^{n-i}$ a pour coefficient $1$ dans le déterminant, par la permutation identité. Son coefficient vaut également $1$ dans $V_n$ puisque le degré en $x_1$ impose de choisir $x_1$ dans chacun des facteurs $x_1-x_j$, puis le degré en $x_2$ impose les choix suivants et ainsi de suite. Ainsi, y compris pour $n=1$,

$$\boxed{P_f(x_1,\ldots,x_n)=V_n(x_1,\ldots,x_n)}.$$

### Q6

#### Solution

Pour $n\ge 2$ et pour chaque $i$, soit $V_{\widehat i}$ le produit de Vandermonde avec le même ordre des indices et sans la variable $x_i$. Posons

$$\boxed{A_i(x_1,\ldots,x_n)=\prod_{j\ne i}(x_i-x_j)}.$$

Le développement suivant la première colonne, avec les mineurs de la Q5, donne

$$P_f=\sum_{i=1}^n(-1)^{i+1}f(x_i)V_{\widehat i}.$$

Les facteurs de $V_n$ qui font intervenir $x_i$ fournissent l'identité

$$V_n=(-1)^{i-1}A_iV_{\widehat i}.$$

La division par $V_n$ donne, sur les $n$-uplets à coordonnées deux à deux distinctes,

$$\boxed{Q_f(x_1,\ldots,x_n)=\sum_{i=1}^n\frac{f(x_i)}{A_i(x_1,\ldots,x_n)}}.$$

Pour $n=1$, le produit définissant $A_1$ est vide et la formule se réduit à $Q_f(x_1)=f(x_1)$.

Pour l'unicité, supposons qu'une famille $(B_i)$ de polynômes non nuls vérifie la même identité rationnelle. Choisissons un $n$-uplet $b$ à coordonnées distinctes où tous les $B_i$ sont non nuls. À $b$ fixé, on applique les deux identités au polynôme $f(X)=\prod_{j\ne i}(X-b_j)$. Seul le terme d'indice $i$ subsiste et $f(b_i)\ne 0$, donc $A_i(b)=B_i(b)$. L'ensemble de ces $b$ est dense, car son complément est l'ensemble des zéros du polynôme non nul $V_n\prod_{j=1}^n B_j$, qui ne peut s'annuler sur un ouvert. Les deux polynômes coïncident donc partout.

### Q7

#### Solution

Pour $n=1$, l'invariance est immédiate. Pour $n\ge 2$, la permutation des variables permute les lignes du déterminant de $P_f$, donc

$$T_s(P_f)=\varepsilon(s)P_f.$$

Par la Q2 et l'unicité du quotient, $\varepsilon(s)T_s(Q_f)=\varepsilon(s)Q_f$. Ainsi

$$\boxed{T_s(Q_f)=Q_f}.$$

### Q8

#### Solution

On note $\phi_k(X)=X^k$. Si $0\le k\le n-2$, deux colonnes du déterminant sont égales, donc

$$\boxed{Q_{\phi_k}=0}.$$

Pour $k=n-1$, la Q5 donne

$$\boxed{Q_{\phi_{n-1}}=1}.$$

Pour $k=n$, on pose $S=\sum_{i=1}^n x_i$ et l'on développe le produit monique $\prod_{i=1}^n(X-x_i)$. Son coefficient de degré $n-1$ vaut $-S$. On peut donc écrire

$$\prod_{i=1}^n(X-x_i)=X^n-SX^{n-1}+\sum_{k=0}^{n-2}c_kX^k.$$

En évaluant en chaque $x_i$, on exprime la colonne des $x_i^n$ comme $S$ fois celle des $x_i^{n-1}$ moins une combinaison des autres colonnes. Par linéarité, le déterminant vaut $S V_n$. Après division, il vient

$$\boxed{Q_{\phi_n}(x_1,\ldots,x_n)=\sum_{i=1}^n x_i}.$$

## Troisième partie

### Q9

#### Solution

Pour les nœuds distincts $a_1,\ldots,a_n$, on pose

$$L_i(X)=\prod_{j\ne i}\frac{X-a_j}{a_i-a_j}.$$

Le polynôme $L_i$ vaut $1$ en $a_i$ et $0$ aux autres nœuds. L'interpolant cherché est donc

$$\boxed{g_f(X)=\sum_{i=1}^n f(a_i)L_i(X)}.$$

Il a le degré requis. La différence de deux solutions aurait les $n$ racines distinctes $a_i$ et serait de degré au plus $n-1$. Elle est donc nulle.

### Q10

#### Solution

Le coefficient de $X^{n-1}$ de $L_i$ vaut $1/\prod_{j\ne i}(a_i-a_j)$. Il en résulte

$$R_f(a_1,\ldots,a_n)=\sum_{i=1}^n\frac{f(a_i)}{\prod_{j\ne i}(a_i-a_j)}.$$

Lorsque $f$ est un polynôme, la Q6 donne la même somme.

$$\boxed{R_f(a_1,\ldots,a_n)=Q_f(a_1,\ldots,a_n)}.$$

### Q11

#### Solution

Une condition suffisante est **$f\in C^{k+1}(\mathbb R)$**. Pour $x_1\ne x_2$, la Q10 sous sa forme de somme, valable pour toute fonction, donne

$$R_f(x_1,x_2)=\frac{f(x_1)-f(x_2)}{x_1-x_2}.$$

Le théorème fondamental de l'analyse, appliqué sur le segment paramétré entre $x_2$ et $x_1$, fournit le prolongement

$$\boxed{\widetilde R_f(x_1,x_2)=\int_0^1 f'\bigl(tx_1+(1-t)x_2\bigr)\,dt}.$$

Pour $p,q\ge 0$ avec $p+q\le k$, les dérivées en $(x_1,x_2)$ de l'intégrande sont continues. Sur tout compact de paramètres et pour $t\in[0,1]$, elles sont bornées par continuité. La dérivation sous l'intégrale donne

$$\partial_1^p\partial_2^q\widetilde R_f(x_1,x_2)=\int_0^1t^p(1-t)^q f^{(p+q+1)}\bigl(tx_1+(1-t)x_2\bigr)\,dt.$$

Le prolongement est donc de classe $C^k$ et sa valeur en $(x,x)$ est $f'(x)$.

## Quatrième partie

### Q12

#### Solution

On cherche dans $G=\mathbb R_r[X]$ les polynômes tels que $P_{i,j}^{(k)}(a_\ell)=\delta_{i,\ell}\delta_{j,k}$ pour tous les indices prescrits. On a $\dim G=r+1$.

**a) Unicité.** Si deux polynômes de $G$ satisfont les conditions pour un même couple $(i,j)$, leur différence $H$ vérifie $H^{(k)}(a_\ell)=0$ pour tout $\ell$ et tout $k$ de $0$ à $r_\ell$. La formule de Taylor pour les polynômes montre que $(X-a_\ell)^{r_\ell+1}$ divise $H$. Les $a_\ell$ étant distincts, le produit de ces facteurs divise $H$. Ce produit est de degré $r+1$, donc $H=0$.

**b) Base.** Dans une combinaison linéaire nulle des $P_{i,j}$, l'évaluation de la dérivée d'ordre $k$ au point $a_\ell$ isole le coefficient de $P_{\ell,k}$. La famille est libre. Elle a $\sum_i(r_i+1)$ éléments, soit $\dim G$, donc c'est une base.

**c) Existence.** On considère l'application linéaire

$$\mathcal E:G\longrightarrow\prod_{\ell=1}^n\mathbb R^{r_\ell+1}.$$

$$\mathcal E(H)=\bigl(H^{(k)}(a_\ell)\bigr)_{\ell,\,0\le k\le r_\ell}.$$

L'argument de a) donne $\ker\mathcal E=\{0\}$. Les deux espaces ont dimension $r+1$, donc $\mathcal E$ est bijective. Les antécédents de la base canonique de l'espace d'arrivée fournissent les $P_{i,j}$.

**d) Formules pour deux nœuds doubles.** Posons $h=a_2-a_1$ et $t=(X-a_1)/h$. Alors

$$\boxed{P_{1,0}(X)=(1+2t)(1-t)^2}.$$

$$\boxed{P_{1,1}(X)=h\,t(1-t)^2}.$$

$$\boxed{P_{2,0}(X)=t^2(3-2t)}.$$

$$\boxed{P_{2,1}(X)=h\,t^2(t-1)}.$$

Les deux premiers polynômes ont un zéro double en $t=1$ et les deux derniers en $t=0$. Puisque $P_{1,0}+P_{2,0}=1$, chacun de ces deux polynômes vaut $1$ avec une dérivée nulle au nœud qui lui correspond. Les deux polynômes d'indice $j=1$ s'annulent au nœud correspondant. Leur dérivée en $t$ y vaut $h$, donc leur dérivée en $X$ y vaut $1$. Ces vérifications et a) identifient la famille.

**e) Interpolant.** L'unique antécédent de $\bigl(f^{(k)}(a_\ell)\bigr)_{\ell,\,0\le k\le r_\ell}$ par $\mathcal E$ est

$$\boxed{g_f(X)=\sum_{i=1}^n\sum_{j=0}^{r_i}f^{(j)}(a_i)P_{i,j}(X)}.$$

### Q13

#### Solution

**a) Annulations sur la diagonale.** Pour $U(t)=(f(t),t^2,t,1)$, l'énoncé définit

$$D_f(x_1,x_2)=\det\begin{pmatrix}U(x_1)\\U'(x_1)\\U(x_2)\\U'(x_2)\end{pmatrix}.$$

Par multilinéarité et la formule de Leibniz, en dérivant seulement les deux premières lignes, on obtient

$$(\partial_1^kD_f)(x,x)=\sum_{p=0}^k\binom{k}{p}\det\begin{pmatrix}U^{(p)}(x)\\U^{(k-p+1)}(x)\\U(x)\\U'(x)\end{pmatrix}.$$

Soit $q=k-p$ le nombre de dérivations portant sur la deuxième ligne. Pour $p\le 1$ ou $q=0$, deux lignes coïncident. Quand $p\ge 2$ et $q\ge 1$, la condition $k\le 3$ impose $p=2$ et $q=1$. Les deux premières lignes sont alors égales à $U''(x)$. Ainsi, pour tout $k$ de $0$ à $3$,

$$\boxed{(\partial_1^k D_f)(x,x)=0}.$$

**b) Factorisation.** Pour un entier $M\ge 4$ majorant le degré en $x_1$ de $D_f$, la formule de Taylor exacte en $x_1$ autour de $x_2$ donne, grâce à a),

$$D_f(x_1,x_2)=\sum_{k=4}^M \frac{(\partial_1^kD_f)(x_2,x_2)}{k!}(x_1-x_2)^k.$$

Chaque coefficient est polynomial en $x_2$. On obtient donc $\Delta_f\in E_2$ tel que

$$\boxed{D_f(x_1,x_2)=(x_1-x_2)^4\Delta_f(x_1,x_2)}.$$

**c) Coefficient cubique.** Soit $c_3$ le coefficient de $X^3$ dans $g_f$. Comme $g_f$ et $f$ ont les mêmes valeurs et dérivées premières en $a_1,a_2$, on a $D_f(a_1,a_2)=D_{g_f}(a_1,a_2)$. La linéarité suivant la première colonne et les trois colonnes monomiales déjà présentes donnent

$$D_{g_f}(a_1,a_2)=c_3D_{\phi_3}(a_1,a_2).$$

Pour calculer $D_{\phi_3}$, on renverse les quatre colonnes, ce qui représente six transpositions. On remplace ensuite les monômes croissants par les puissances croissantes de $X-a_1$, via un changement triangulaire de diagonale unité. En posant $h=a_2-a_1$, les deux premières lignes isolent les deux premières colonnes. Il reste

$$D_{\phi_3}(a_1,a_2)=\det\begin{pmatrix}h^2&h^3\\2h&3h^2\end{pmatrix}.$$

$$D_{\phi_3}(a_1,a_2)=h^4.$$

En combinant avec b) et en divisant par $(a_1-a_2)^4$, on conclut

$$\boxed{\Delta_f(a_1,a_2)=c_3}.$$

## Bilan

La division par le produit des différences donne un quotient polynomial sur toutes les configurations de nœuds. Aux nœuds distincts, le quotient de la deuxième partie donne le coefficient de $X^{n-1}$ de l'interpolant de Lagrange. Pour deux nœuds doubles, le déterminant de la Q13 donne de même le coefficient de $X^3$ après division par la quatrième puissance de la différence des nœuds. Les deux constructions reposent sur le contrôle du degré et des multiplicités des racines.
