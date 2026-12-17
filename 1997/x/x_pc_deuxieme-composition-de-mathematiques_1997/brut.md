# X PC — Deuxième composition de mathématiques 1997 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, étudie l’algèbre $E$ des polynômes de Laurent réels, c’est-à-dire les sommes finies de puissances entières de $X$.

La première partie détermine les inversibles de $E$ et introduit l’involution $f\mapsto\widetilde f$ donnée par $\widetilde f(X)=f(X^{-1})$. La deuxième définit un produit scalaire et caractérise les multiplications orthogonales ou auto-adjointes. La troisième calcule les produits scalaires des monômes, puis construit deux familles orthonormales dans $\mathbb R[X]$.

On note $[X^r]F$ le coefficient de $X^r$ dans $F\in E$ et $\operatorname{TC}(F)$ son terme constant.

## Première partie

### Q1

#### Solution

**a)** Les combinaisons linéaires de sommes finies de monômes à exposants entiers sont de même forme. Comme $X^pX^q=X^{p+q}$ pour $p,q\in\mathbb Z$, leurs produits sont encore de cette forme. La constante $1$ appartient à $E$. Ainsi **$E$ est une sous-algèbre unitaire de $\mathcal A$**.

**b)** Si $\alpha(P)=0$, le polynôme $P$ s’annule sur $\mathbb R^*$. Un polynôme réel non nul n’a qu’un nombre fini de racines, donc $P=0$. **$\alpha$ est injective.**

### Q2

#### Solution

Pour $f=0$, $M_f$ est nul et son noyau est $E$.

Pour deux éléments non nuls $f,g$, soient $p,q$ leurs plus grands exposants de coefficient non nul. Le coefficient de $X^{p+q}$ dans $fg$ est le produit des coefficients dominants et est non nul. Donc **$\ker M_f=\{0\}$ si $f\ne 0$**.

### Q3

#### Solution

**a)** L’involution remplace chaque $X^n$ par $X^{-n}$. L’appliquer deux fois rend chaque exposant initial et le passage de $n$ à $-n$ fixe l’exposant nul. Il en résulte $\widetilde{\widetilde f}=f$ et $\operatorname{TC}(\widetilde f)=\operatorname{TC}(f)$.

**b)** Si $f=\sum_{n\in\mathbb Z}a_nX^n$, le terme constant du produit avec $\widetilde f$ provient des paires de monômes $a_nX^n$ et $a_nX^{-n}$. Ainsi

$$
\boxed{\operatorname{TC}(f\widetilde f)=\sum_{n\in\mathbb Z}a_n^2}.
$$

**c)** Pour $x\in\mathbb R^*$, on a $\widetilde{fg}(x)=f(x^{-1})g(x^{-1})$. Il en résulte **$\widetilde{fg}=\widetilde f\,\widetilde g$**.

### Q4

#### Solution

Pour $f\ne0$, notons $m(f)$ et $d(f)$ ses plus petit et plus grand exposants de coefficient non nul. Dans le produit de deux éléments non nuls, chaque exposant extrême est obtenu par une seule paire d’exposants. Donc

$$
m(fg)=m(f)+m(g)
$$

$$
d(fg)=d(f)+d(g).
$$

Si $fg=1$, il s’ensuit

$$
\bigl(d(f)-m(f)\bigr)+\bigl(d(g)-m(g)\bigr)=0.
$$

Les deux termes sont positifs ou nuls, donc $f$ et $g$ sont des monômes. Réciproquement, tout monôme $aX^n$ de coefficient non nul a pour inverse $a^{-1}X^{-n}$. **Les inversibles de $E$ sont exactement ces monômes.**

## Deuxième partie

### Q5

#### Solution

On pose $f_{[k]}=f(X-1)^k$. Par linéarité de $f\mapsto f_{[k]}$ et de l’involution, et par bilinéarité du produit, la forme

$$
(f\mid g)_k=\operatorname{TC}\bigl(f_{[k]}\widetilde{g_{[k]}}\bigr)
$$

est bilinéaire. Si $a_n$ et $b_n$ désignent les coefficients de $f_{[k]}$ et $g_{[k]}$, on a

$$
(f\mid g)_k=\sum_{n\in\mathbb Z}a_nb_n.
$$

La forme est symétrique et $(f\mid f)_k$ est une somme de carrés. Si celle-ci est nulle, alors $f_{[k]}=0$. La Q2 appliquée à $(X-1)^k$, qui est non nul, donne $f=0$. **La forme est donc un produit scalaire.**

### Q6

#### Solution

Pour $f,g,h\in E$, on utilise $(fg)_{[k]}=f g_{[k]}$ et, par Q3, $\widetilde{(\widetilde f h)_{[k]}}=f\widetilde{h_{[k]}}$. Les deux membres de l’égalité demandée sont alors le terme constant de $f g_{[k]}\widetilde{h_{[k]}}$. Ainsi

$$
\boxed{(M_fg\mid h)_k=(g\mid M_{\widetilde f}h)_k}.
$$

### Q7

#### Solution

D’après Q6,

$$
(M_fg\mid M_fh)_k=(g\mid f\widetilde f h)_k.
$$

**(i) implique (ii).** En prenant $h=1$ dans la condition d’orthogonalité, on obtient $(g\mid f\widetilde f-1)_k=0$ pour tout $g\in E$. Le choix $g=f\widetilde f-1$ et la positivité définie donnent $f\widetilde f=1$.

**(ii) implique (i).** Si $f\widetilde f=1$, l’égalité issue de Q6 donne directement l’orthogonalité.

**(ii) implique (iii).** Par Q4, l’inversibilité de $f$ impose $f=aX^n$, avec $a\ne0$. Alors $f\widetilde f=a^2$, donc $a\in\{-1,1\}$.

**(iii) implique (ii).** Si $f=\varepsilon X^n$ avec $\varepsilon\in\{-1,1\}$, alors $f\widetilde f=\varepsilon^2$ et vaut $1$. **Les trois assertions sont équivalentes.**

### Q8

#### Solution

Par Q6, $M_f$ est auto-adjoint si et seulement si $(g\mid(\widetilde f-f)h)_k=0$ pour tous $g,h$. Si cette condition est vérifiée, choisir $h=1$ et $g=\widetilde f-f$ donne $\widetilde f=f$. La réciproque est immédiate dans la même condition. Cela établit **l’équivalence de (i) et (ii)**.

Posons $S=X+X^{-1}$. On construit des polynômes en une indéterminée $T$ par $U_0(T)=2$, $U_1(T)=T$ et, pour $n\ge1$,

$$
U_{n+1}(T)=T U_n(T)-U_{n-1}(T).
$$

Par récurrence,

$$
U_n(S)=X^n+X^{-n}.
$$

En effet, pour $n\ge1$, multiplier $X^n+X^{-n}$ par $S$ donne la somme des deux expressions analogues aux rangs $n-1$ et $n+1$.

Si $f=\widetilde f$, alors $a_{-n}=a_n$ pour tout $n$ et

$$
f=a_0+\sum_{n\ge1}a_nU_n(S).
$$

Cette somme finie est un polynôme en $S$, d’où (iii). Réciproquement, $\widetilde S=S$ implique que tout polynôme en $S$ est fixé par l’involution. On obtient **l’équivalence de (ii) et (iii)**.

## Troisième partie

### Q9

#### Solution

**a)** Le poids qui apparaît dans le terme constant est

$$
(X-1)^k(X^{-1}-1)^k=(-1)^kX^{-k}(X-1)^{2k}.
$$

Le terme constant de son produit avec $X^{i-j}$ provient de la puissance $X^{k+j-i}$ de $(X-1)^{2k}$. Posons $d=|i-j|$. Le binôme de Newton et la symétrie des coefficients binomiaux donnent

$$
\boxed{(X^i\mid X^j)_k=(-1)^d\binom{2k}{k+d}}.
$$

On prend $\binom{2k}{q}=0$ pour $q\notin\{0,\ldots,2k\}$, ce qui donne un produit scalaire nul si $d>k$.

**b)** Pour $k=0$ le poids vaut $1$. Pour $k=1$ et $k=2$, il vaut respectivement $2-X-X^{-1}$ et $6-4(X+X^{-1})+X^2+X^{-2}$. On lit les valeurs suivantes.

| Écart $d=\lvert i-j\rvert$ | $(X^i\mid X^j)_0$ | $(X^i\mid X^j)_1$ | $(X^i\mid X^j)_2$ |
| --- | ---: | ---: | ---: |
| $0$ | $1$ | $2$ | $6$ |
| $1$ | $0$ | $-1$ | $-4$ |
| $2$ | $0$ | $0$ | $1$ |
| $d\ge3$ | $0$ | $0$ | $0$ |

**c)** Calculons $(X^\ell\mid 1)_k$ en appariant les coefficients de $X^\ell(X-1)^k$ et de $(X-1)^k$ de même exposant. Les exposants communs sont $p+\ell$ pour $0\le p\le k-\ell$.

Les signes des deux coefficients donnent ensemble $(-1)^{2k-2p-\ell}=(-1)^\ell$. Ainsi

$$
(X^\ell\mid 1)_k=(-1)^\ell\sum_{p=0}^{k-\ell}\binom{k}{p}\binom{k}{p+\ell}.
$$

La comparaison avec **a)** donne

$$
\boxed{\binom{2k}{k+\ell}=\sum_{p=0}^{k-\ell}\binom{k}{p}\binom{k}{p+\ell}}.
$$

### Q10

#### Solution

On travaille dans $F_k=\mathbb R[X]$ muni de la restriction du produit scalaire $(\,\cdot\mid\cdot\,)_k$.

**a)** D’après Q9b, les monômes sont orthonormaux pour $k=0$. Pour $k\ge1$, la Q9a donne $(1\mid X)_k=-\binom{2k}{k+1}\ne0$. **La famille est orthonormale exactement pour $k=0$.**

Pour la suite, le poids trouvé en Q9a donne, pour $A\in\mathbb R[X]$ et $m\in\mathbb N$,

$$
(A\mid X^m)_k=(-1)^k[X^{k+m}]\bigl(A(X-1)^{2k}\bigr).
$$

**b)** Le polynôme fourni est

$$
B_n=X^{n+2}-\frac{n+2}{n+1}X^{n+1}+\frac{1}{n+1}.
$$

On calcule $B_n(1)=0$ et $B_n'(1)=0$. Il admet donc un facteur $(X-1)^2$ et le quotient $A_n$ est unitaire de degré $n$.

On lit $(A_n\mid X^m)_1$ en prenant l’opposé du coefficient de degré $m+1$ dans $B_n$.

La valeur est $\frac{n+2}{n+1}$ pour $m=n$. Elle vaut $-1$ pour $m=n+1$ et s’annule aux autres rangs.

Si $m<n$, la linéarité et le degré de $A_m$ donnent $(A_n\mid A_m)_1=0$. La symétrie traite le cas $m>n$.

Pour $m=n$, on écrit $A_n=X^n+R_n$ avec un reste de degré inférieur à $n$ ou nul. Seul le terme $X^n$ contribue dans le deuxième argument. On obtient

$$
\boxed{(A_n\mid A_m)_1=\frac{n+2}{n+1}\delta_{nm}}
$$

où $\delta_{nm}$ vaut $1$ pour $n=m$ et $0$ autrement. Une famille orthonormale de polynômes de degré $n$ est donc donnée par

$$
\boxed{P_n^{(1)}=\sqrt{\frac{n+1}{n+2}}\frac{B_n}{(X-1)^2}}.
$$

**c)** Soit une famille $B_n^{(k)}=A_n^{(k)}(X-1)^{2k}$ vérifiant les conditions de l’énoncé. Chaque $A_n^{(k)}$ est unitaire de degré $n$. Pour $m<n$, le coefficient de $X^{k+m}$ dans $B_n^{(k)}$ est nul.

Ainsi $A_n^{(k)}$ est orthogonal à tout monôme de degré inférieur à $n$, donc à tout $A_m^{(k)}$ de degré inférieur. **La famille $(A_n^{(k)})_{n\in\mathbb N}$ est orthogonale.** En utilisant la monicité, sa norme s’obtient par

$$
\lVert A_n^{(k)}\rVert_k^2=(-1)^k[X^{k+n}]B_n^{(k)}.
$$

Pour $k=2$, le trou de coefficients aux degrés $2$ à $n+1$ impose, avec $r=n+2$,

$$
B_n^{(2)}=X^{r+2}+aX^{r+1}+bX^r+cX+d.
$$

La dérivée seconde est divisible par $X^{r-2}$, avec un quotient de degré $2$ et de coefficient dominant $(r+2)(r+1)$. Pour que cette dérivée seconde ait une racine double en $1$, on choisit donc

$$
\frac{\mathrm d^2 B_n^{(2)}}{\mathrm dX^2}=(r+2)(r+1)X^{r-2}(X-1)^2.
$$

On identifie les coefficients de la dérivée seconde, puis on fixe les deux constantes d’intégration en annulant la dérivée première et la valeur en $1$. Cela donne

$$
\boxed{B_n^{(2)}=X^{r+2}-\frac{2(r+2)}{r}X^{r+1}+\frac{(r+2)(r+1)}{r(r-1)}X^r-\frac{2(r+2)}{r(r-1)}X+\frac{2}{r}}.
$$

La racine $1$ est de multiplicité au moins $4$. Le polynôme est unitaire et, puisque $r\ge2$, possède le trou de coefficients demandé. La norme carrée de $A_n^{(2)}=B_n^{(2)}/(X-1)^4$ est le coefficient de $X^r$ dans $B_n^{(2)}$. La normalisation donne

$$
\boxed{P_n^{(2)}=\sqrt{\frac{(n+2)(n+1)}{(n+4)(n+3)}}\frac{B_n^{(2)}}{(X-1)^4}}.
$$

## Bilan

Les exposants extrêmes déterminent le noyau des multiplications et les inversibles. Le terme constant transforme l’involution en opération d’adjonction pour chaque produit scalaire. Enfin, les zéros dans les coefficients de $A(X-1)^{2k}$ traduisent l’orthogonalité aux monômes, tandis que la multiplicité en $1$ assure l’existence du quotient polynomial.
