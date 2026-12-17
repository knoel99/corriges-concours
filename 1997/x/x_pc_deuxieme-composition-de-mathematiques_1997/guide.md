# X PC — Deuxième composition de mathématiques 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, fait construire des polynômes orthonormaux à partir d’un produit scalaire défini par extraction d’un coefficient. On travaille d’abord dans l’algèbre $E$ des polynômes de Laurent réels. Un élément de $E$ est une somme finie de monômes $X^n$ d’exposants entiers.

Pour $F\in E$, le coefficient de degré $r$ se note $[X^r]F$. Le terme constant se note $\operatorname{TC}(F)$.

- **Première partie (Q1 à Q4).** Les plus petits et plus grands exposants permettent d’analyser la multiplication. Le changement $X\mapsto X^{-1}$ fournit l’involution qui intervient ensuite dans le produit scalaire.
- **Deuxième partie (Q5 à Q8).** Le produit scalaire s’obtient en appliquant un produit scalaire de coefficients aux expressions $f(X-1)^k$. On caractérise les multiplications qui préservent ce produit et celles qui sont auto-adjointes.
- **Troisième partie (Q9 à Q10).** Le binôme de Newton donne les produits scalaires des monômes. On transforme ensuite des conditions d’orthogonalité en annulations de coefficients pour construire des familles dans $F_1$ et $F_2$.

Les Q1 à Q3 et Q9b sont abordables rapidement. Gardez du temps pour la récurrence de Q8 et pour Q10c, qui impose plusieurs contraintes sur les coefficients. Le calcul de Q9a sert dans les deux dernières questions.

## Première partie

**Rappels de cours.** Une partie d’une algèbre qui contient l’unité et qui est stable par combinaisons linéaires et par produit est une sous-algèbre unitaire. Pour calculer un coefficient dans un produit, on additionne les produits des coefficients dont les exposants ont la somme voulue.

### Q1

> [!INDICATION]
> Pour **a)**, vérifiez que la somme et le produit restent des combinaisons finies de monômes et repérez l’unité. Pour **b)**, utilisez le nombre de racines d’un polynôme non nul.

#### Solution

**a)** Pour $f,g\in E$, toute combinaison linéaire utilise des exposants pris dans la réunion de leurs ensembles finis d’exposants. Dans le produit, chaque paire fournit un monôme par la règle $X^pX^q=X^{p+q}$. Comme il y a un nombre fini de paires et que $1=X^0$ appartient à $E$, **$E$ est une sous-algèbre unitaire de $\mathcal A$.**

**b)** Si $\alpha(P)=0$, alors $P$ s’annule sur $\mathbb R^*$. Le nombre de racines distinctes d’un polynôme non nul est au plus son degré. Comme l’ensemble des racines est ici infini, le noyau se réduit à $\{0\}$. **L’application $\alpha$ est injective.**

### Q2

> [!INDICATION]
> Pour un produit de deux éléments non nuls, examinez l’exposant maximal que peuvent atteindre les produits de monômes. Combien de paires d’exposants réalisent ce maximum ?

#### Solution

Si $f=0$, tout $g\in E$ est annulé par $M_f$. Pour des facteurs non nuls, soient $p,q$ les exposants maximaux, de coefficients $a_p,b_q$.

Une paire $(i,j)$ intervenant dans le produit satisfait $i\le p$ et $j\le q$. Pour obtenir $i+j=p+q$, il faut atteindre les deux bornes. Donc

$$
[X^{p+q}](fg)=a_p b_q.
$$

Ce coefficient est non nul, donc $M_fg\ne0$. **Le noyau est $E$ pour $f=0$ et $\{0\}$ pour $f\ne0$.**

> [!METHODE]
> Dans un produit fini, un coefficient quelconque peut être une somme de contributions susceptibles de s’annuler. À une extrémité, une seule contribution subsiste. Le raisonnement fonctionne aussi lorsque tous les exposants sont négatifs.

### Q3

> [!INDICATION]
> Appliquez la substitution $X\mapsto X^{-1}$ à un monôme. Dans **b)**, repérez les couples d’exposants dont la somme est nulle après cette substitution.

#### Solution

**a)** Soit $f=\sum_n a_n X^n$. Par définition,

$$
\widetilde f=\sum_{n\in\mathbb Z}a_n X^{-n}.
$$

Appliquer de nouveau la substitution ramène chaque puissance à son exposant initial, d’où $\widetilde{\widetilde f}=f$. Comme seul l’exposant nul devient nul, on a $\operatorname{TC}(\widetilde f)=\operatorname{TC}(f)$.

**b)** Dans $f\widetilde f$, un terme issu de $a_n X^n$ et $a_m X^{-m}$ a pour exposant $n-m$. Il contribue au terme constant exactement pour $n=m$, auquel cas son coefficient est $a_n^2$. Ainsi

$$
\boxed{\operatorname{TC}(f\widetilde f)=\sum_{n\in\mathbb Z}a_n^2}.
$$

**c)** En évaluant au réel $x^{-1}$, on obtient

$$
\widetilde{fg}(x)=f(x^{-1})g(x^{-1}).
$$

On reconnaît le produit $\widetilde f(x)\widetilde g(x)$, d’où **$\widetilde{fg}=\widetilde f\,\widetilde g$**. La substitution est linéaire puisqu’elle agit terme à terme.

### Q4

> [!INDICATION]
> Reprenez Q2 pour le plus petit exposant. Cherchez une quantité positive ou nulle, construite avec les deux exposants extrêmes, qui s’additionne dans un produit.

#### Solution

Pour $f\ne0$, notons $m(f)$ son plus petit exposant de coefficient non nul et $d(f)$ son plus grand. Dans un produit de deux éléments non nuls, l’argument de Q2 donne

$$
d(fg)=d(f)+d(g).
$$

De même, seuls les deux plus petits exposants produisent le coefficient extrême inférieur, qui est donc non nul. On en déduit

$$
m(fg)=m(f)+m(g).
$$

Pour un inverse $g$ de $f$, le produit vaut $1$, dont les deux exposants extrêmes valent $0$. La différence des deux égalités donne

$$
\bigl(d(f)-m(f)\bigr)+\bigl(d(g)-m(g)\bigr)=0.
$$

Les deux écarts étant positifs ou nuls, ils valent chacun zéro. Ainsi $f=aX^n$ avec $a\in\mathbb R^*$ et $n\in\mathbb Z$.

Réciproquement, $aX^n$ a pour inverse $a^{-1}X^{-n}$ dans $E$. **Ces monômes sont exactement les inversibles.**

## Deuxième partie

**Rappels de cours.** Un produit scalaire réel est une forme bilinéaire symétrique définie positive. Si $(g\mid v)=0$ pour tout $g$ d’un espace muni d’un produit scalaire, prendre $g=v$ donne $v=0$. Ce test s’applique en dimension quelconque.

### Q5

> [!INDICATION]
> Généralisez le calcul de Q3b avec deux listes de coefficients. Pour la positivité définie, retrouvez quelle multiplication de $E$ intervient dans la définition.

#### Solution

Pour $k\in\mathbb N$, on pose $f_{[k]}=f(X-1)^k$. Notons $a_n,b_n$ les coefficients de $X^n$ dans $f_{[k]},g_{[k]}$.

L’involution change $b_nX^n$ en $b_nX^{-n}$, donc le terme constant appaire les coefficients de même indice.

$$
(f\mid g)_k=\operatorname{TC}\bigl(f_{[k]}\widetilde{g_{[k]}}\bigr)
$$

$$
(f\mid g)_k=\sum_{n\in\mathbb Z}a_nb_n.
$$

Les coefficients de $f_{[k]}$ dépendent linéairement de $f$ et de même pour $g_{[k]}$. La somme donne donc la bilinéarité et la symétrie.

Pour $g=f$, on obtient une somme de carrés. Si elle est nulle, chaque coefficient est nul et $f_{[k]}=0$. Comme $(X-1)^k$ est non nul, Q2 donne $f=0$. **C’est un produit scalaire.**

> [!PIEGE]
> L’annulation des coefficients porte sur $f(X-1)^k$. L’injectivité de la multiplication par $(X-1)^k$ dans $E$ permet de remonter à $f$, même si le multiplicateur s’annule au point $1$ pour $k>0$.

### Q6

> [!INDICATION]
> Écrivez séparément les deux termes constants. Déplacez le facteur provenant de $M_f$ en utilisant Q3a et Q3c.

#### Solution

La multiplication par $(X-1)^k$ commute avec la multiplication par $f$. On a

$$
(M_fg)_{[k]}=f g_{[k]}.
$$

Ainsi $(M_fg\mid h)_k$ est le terme constant de $f g_{[k]}\widetilde{h_{[k]}}$. Pour le second membre, la commutation et la Q3 donnent

$$
\widetilde{(M_{\widetilde f}h)_{[k]}}=f\widetilde{h_{[k]}}.
$$

Les deux termes constants coïncident. On conclut que

$$
\boxed{(M_fg\mid h)_k=(g\mid M_{\widetilde f}h)_k}.
$$

Autrement dit, la multiplication par $\widetilde f$ est l’adjoint de la multiplication par $f$ pour ce produit scalaire.

### Q7

> [!INDICATION]
> Utilisez Q6 sur le premier argument du produit scalaire de $M_fg$ et $M_fh$. Identifiez le multiplicateur qui apparaît.

> [!INDICATION]
> Pour passer d’une égalité de produits scalaires à une égalité dans $E$, prenez $h=1$ puis choisissez $g$ de façon à obtenir une norme carrée. Pour déterminer $f$, réutilisez Q4.

#### Solution

D’après Q6, avec $M_fh$ comme deuxième argument,

$$
(M_fg\mid M_fh)_k=(g\mid f\widetilde f h)_k.
$$

**De (i) à (ii).** Si $M_f$ est orthogonal, soustraire $(g\mid h)_k$ donne

$$
(g\mid(f\widetilde f-1)h)_k=0.
$$

L’égalité vaut pour tous les couples. En prenant $h=1$ puis $g=f\widetilde f-1$, on obtient une norme carrée nulle. Par Q5, $f\widetilde f=1$.

**De (ii) à (i).** Si $f\widetilde f=1$, la première égalité donne l’orthogonalité.

**De (ii) à (iii).** Comme $\widetilde f$ est l’inverse de $f$, la Q4 donne un monôme $aX^n$ de coefficient non nul. Le produit par son transformé vaut $a^2$. On en déduit $a=\pm1$.

**De (iii) à (ii).** Si $f=\varepsilon X^n$ avec $\varepsilon\in\{-1,1\}$, les exposants s’annulent dans le produit, qui vaut $\varepsilon^2=1$. **Les trois assertions sont équivalentes.**

### Q8

> [!INDICATION]
> Pour comparer **(i)** et **(ii)**, reprenez le test par une norme carrée de Q7. Pour **(iii)**, traduisez l’invariance par $X\mapsto X^{-1}$ sur les coefficients.

> [!INDICATION]
> Regroupez les puissances d’exposants opposés. Multipliez un tel regroupement par $X+X^{-1}$ et regardez quels rangs apparaissent.

#### Solution

**Équivalence de (i) et (ii).** D’après Q6, l’auto-adjonction de $M_f$ équivaut à

$$
(g\mid(\widetilde f-f)h)_k=0
$$

pour tous $g,h\in E$. Si elle a lieu, prendre $h=1$ et $g=\widetilde f-f$ donne une norme carrée nulle. Donc $f=\widetilde f$. Réciproquement, si $f=\widetilde f$, Q6 donne la condition d’auto-adjonction.

**De (ii) à (iii).** Si $f=\widetilde f$, l’unicité des coefficients donne $a_{-n}=a_n$ pour tout $n$. On écrit

$$
f=a_0+\sum_{n\ge1}a_n(X^n+X^{-n}).
$$

Posons $S=X+X^{-1}$ et $C_n=X^n+X^{-n}$ pour $n\ge0$. Les cas de départ sont $C_0=2$ et $C_1=S$.

En développant $SC_n$, les quatre monômes se regroupent en $C_{n+1}$ et $C_{n-1}$. Pour $n\ge1$,

$$
C_{n+1}=S C_n-C_{n-1}.
$$

On définit alors dans $\mathbb R[T]$ les polynômes $U_0(T)=2$ et $U_1(T)=T$, puis

$$
U_{n+1}(T)=T U_n(T)-U_{n-1}(T).
$$

La récurrence prouve $C_n=U_n(S)$ à tous les rangs. Ainsi, en prenant le polynôme $P(T)=a_0+\sum_{n\ge1}a_nU_n(T)$, on a $f=P(S)$, comme demandé.

**De (iii) à (ii).** La somme $S$ est fixée par l’involution, qui échange ses deux termes. Comme l’involution est linéaire, multiplicative et fixe les constantes, elle fixe $P(S)$ pour tout polynôme réel $P$. **Les trois assertions sont équivalentes.**

> [!METHODE]
> Pour exprimer une famille de Laurent en fonction d’un seul élément $S$, cherchez une récurrence où les valeurs de départ et les multiplicateurs sont déjà des polynômes en $S$. Ici, les deux premiers rangs suffisent.

## Troisième partie

**Rappels de cours.** Le binôme de Newton permet de lire les coefficients d’une puissance de $X-1$. Un polynôme divisible par $(X-1)^s$ s’annule avec ses dérivées d’ordre $1$ à $s-1$ au point $1$. La réciproque se lit sur les coefficients dans la base des puissances de $X-1$, ou sur la formule de Taylor polynomiale.

### Q9

> [!INDICATION]
> Pour **a)**, simplifiez $X^{-1}-1$ avant de chercher quel exposant de $(X-1)^{2k}$ fournit le terme constant.

> [!INDICATION]
> Pour **b)**, classez les résultats selon la distance entre les exposants. Pour **c)**, calculez le même produit scalaire en revenant à la définition initiale et en appariant des coefficients de même degré.

#### Solution

**a)** Notons $W_k=(X-1)^k(X^{-1}-1)^k$. L’identité $X^{-1}-1=-X^{-1}(X-1)$ donne

$$
W_k=(-1)^kX^{-k}(X-1)^{2k}.
$$

Par définition, $(X^i\mid X^j)_k$ est le terme constant de $X^{i-j}W_k$. Dans

$$
X^{i-j}W_k=(-1)^kX^{i-j-k}(X-1)^{2k},
$$

la contribution recherchée provient du coefficient de degré $q=k+j-i$ du polynôme $(X-1)^{2k}$. Si $0\le q\le 2k$, ce coefficient vaut $(-1)^{2k-q}\binom{2k}{q}$. Après multiplication par $(-1)^k$, le signe est $(-1)^{j-i}$.

Posons $d=|i-j|$. Les entiers $j-i$ et $d$ ont la même parité. Par symétrie des coefficients binomiaux, $\binom{2k}{k+j-i}=\binom{2k}{k+d}$. On obtient

$$
\boxed{(X^i\mid X^j)_k=(-1)^d\binom{2k}{k+d}}.
$$

Le coefficient binomial est pris nul lorsque son indice inférieur est hors de $\{0,\ldots,2k\}$, ce qui couvre le cas $d>k$.

**b)** Pour $k=0$, le poids est $1$, donc seul l’écart nul contribue. À $k=1$, le poids est

$$
W_1=2-X-X^{-1}.
$$

À $k=2$, on élève $W_1$ au carré et on regroupe les monômes opposés. On obtient

$$
W_2=6-4(X+X^{-1})+X^2+X^{-2}.
$$

Le produit scalaire est le coefficient de $X^{j-i}$ dans $W_k$. Par symétrie, on le lit selon l’écart $d$.

| Écart $d=\lvert i-j\rvert$ | $(X^i\mid X^j)_0$ | $(X^i\mid X^j)_1$ | $(X^i\mid X^j)_2$ |
| --- | ---: | ---: | ---: |
| $0$ | $1$ | $2$ | $6$ |
| $1$ | $0$ | $-1$ | $-4$ |
| $2$ | $0$ | $0$ | $1$ |
| $d\ge3$ | $0$ | $0$ | $0$ |

**c)** Pour calculer $(X^\ell\mid 1)_k$ par Q5, on apparie les coefficients de même degré de $X^\ell(X-1)^k$ et de $(X-1)^k$. Le coefficient de degré $p$ avant décalage s’apparie avec celui de degré $p+\ell$ dans le second facteur.

Ainsi $0\le p\le k-\ell$. Le signe de leur produit est $(-1)^\ell$, puisque $2k-2p-\ell$ a la parité de $\ell$. Donc

$$
(X^\ell\mid 1)_k=(-1)^\ell\sum_{p=0}^{k-\ell}\binom{k}{p}\binom{k}{p+\ell}.
$$

Q9a donne pour le même produit scalaire $(-1)^\ell\binom{2k}{k+\ell}$. On simplifie le facteur commun et on obtient

$$
\boxed{\binom{2k}{k+\ell}=\sum_{p=0}^{k-\ell}\binom{k}{p}\binom{k}{p+\ell}}.
$$

> [!METHODE]
> Dans un double calcul de coefficient, regrouper d’abord les facteurs peut donner un terme unique. Ici, le développement séparé des deux facteurs fait apparaître une convolution.

### Q10

> [!INDICATION]
> Pour **a)**, utilisez Q9 sur deux monômes bien choisis. Pour **b)**, vérifiez la multiplicité de la racine $1$ du polynôme donné, puis utilisez le poids de Q9 pour lire un coefficient de $B_n$.

> [!INDICATION]
> Pour **c)**, repérez quels coefficients de $B_n^{(k)}$ correspondent aux produits scalaires avec les monômes de degré strictement inférieur à $n$. Pour $k=2$, écrivez les seuls monômes permis par le trou de coefficients.

> [!INDICATION]
> Pour trouver $B_n^{(2)}$, dérivez deux fois afin d’éliminer ses deux termes de plus bas degré. Factorisez le quotient restant en tenant compte des annulations en $1$, puis fixez les deux constantes d’intégration.

#### Solution

On travaille dans $F_k=\mathbb R[X]$ muni de la restriction du produit scalaire $(\,\cdot\mid\cdot\,)_k$.

**a) Orthonormalité des monômes.** À $k=0$, Q9b donne $1$ pour deux monômes identiques et $0$ pour deux monômes distincts. À $k\ge1$, Q9a donne

$$
(1\mid X)_k=-\binom{2k}{k+1}.
$$

Puisque $k+1\le 2k$, ce nombre est non nul. **La famille des monômes est orthonormale exactement pour $k=0$.**

Pour **b)** et **c)**, soit $A\in\mathbb R[X]$. En multipliant le poids de Q9a par $AX^{-m}$, on obtient

$$
(A\mid X^m)_k=\operatorname{TC}\bigl((-1)^kX^{-(k+m)}A(X-1)^{2k}\bigr).
$$

Lorsque $B=A(X-1)^{2k}$, extraire ce terme constant revient à lire

$$
\boxed{(A\mid X^m)_k=(-1)^k[X^{k+m}]B}.
$$

**b) Cas $k=1$.** Le polynôme donné est

$$
B_n=X^{n+2}-\frac{n+2}{n+1}X^{n+1}+\frac{1}{n+1}.
$$

La valeur en $1$ est nulle. Sa dérivée se simplifie en

$$
B_n'(X)=(n+2)X^n(X-1).
$$

Ainsi $B_n'(1)=0$. Par le critère de multiplicité, $B_n$ admet un facteur $(X-1)^2$. Le quotient $A_n=B_n/(X-1)^2$ est de degré $n$ et son coefficient dominant vaut $1$.

Puisque $m\ge0$, le degré $m+1$ est strictement positif. Il suffit donc de lire les coefficients des termes de degrés $n+1$ et $n+2$ dans $B_n$, puis de changer leur signe.

| Valeur de $m$ | $(A_n\mid X^m)_1$ |
| --- | ---: |
| $m=n$ | $\dfrac{n+2}{n+1}$ |
| $m=n+1$ | $-1$ |
| Autres $m\ge0$ | $0$ |

Si $m<n$, tous les monômes de $A_m$ sont orthogonaux à $A_n$. La symétrie traite $m>n$.

Pour $m=n$, on décompose $A_n$ en $X^n$ et un polynôme de degré inférieur à $n$, éventuellement nul. Seul $X^n$ contribue. On obtient

$$
\boxed{(A_n\mid A_m)_1=\frac{n+2}{n+1}\delta_{nm}}
$$

où $\delta_{nm}$ est le symbole de Kronecker, égal à $1$ si $n=m$ et à $0$ sinon. En divisant chaque $A_n$ par la racine carrée de son produit scalaire avec lui-même, on obtient la famille orthonormale

$$
\boxed{P_n^{(1)}=\sqrt{\frac{n+1}{n+2}}\frac{B_n}{(X-1)^2}}.
$$

> [!PIEGE]
> Le degré lu dans $B_n$ est $m+1$. Le terme dominant de $B_n$ fournit donc une valeur non nulle pour $m=n+1$, même si $A_n$ est de degré $n$.

**c) Orthogonalité pour $k\ge2$.** Supposons que les polynômes $B_n^{(k)}$ vérifient les trois conditions de l’énoncé. Le quotient $A_n^{(k)}$ par $(X-1)^{2k}$ est unitaire de degré $n$.

Pour $0\le m<n$, l’indice $k+m$ appartient exactement à la plage $k\le i\le k+n-1$ de coefficients nuls. Par la formule établie plus haut,

$$
(A_n^{(k)}\mid X^m)_k=0.
$$

Par linéarité, $A_n^{(k)}$ est orthogonal à tout polynôme de degré inférieur à $n$, dont $A_m^{(k)}$ pour $m<n$. La symétrie traite $m>n$. Dans la norme carrée, seul le terme dominant $X^n$ contribue dans le deuxième argument. On trouve

$$
\lVert A_n^{(k)}\rVert_k^2=(-1)^k[X^{k+n}]B_n^{(k)}.
$$

**Construction pour $k=2$.** Posons $r=n+2$, de sorte que $r\ge2$. Entre les degrés $2$ et $r-1$, les coefficients doivent être nuls. Cela laisse

$$
B_n^{(2)}=X^{r+2}+aX^{r+1}+bX^r+cX+d.
$$

La plage est vide pour $n=0$, ce qui est compatible avec cette forme. Pour imposer une racine d’ordre au moins quatre en $1$, annulons la valeur et les trois premières dérivées.

La dérivée seconde élimine $cX+d$ et se factorise par $X^{r-2}$. Comme ce facteur vaut $1$ au point considéré, le trinôme restant doit avoir une racine double en ce point. Son coefficient dominant fixe alors la dérivée seconde.

$$
\frac{\mathrm d^2 B_n^{(2)}}{\mathrm dX^2}=(r+2)(r+1)X^{r-2}(X-1)^2.
$$

En développant le membre de droite puis en identifiant les coefficients de $X^{r-1}$ et de $X^{r-2}$, on obtient

$$
a=-\frac{2(r+2)}{r}
$$

$$
b=\frac{(r+2)(r+1)}{r(r-1)}.
$$

La dérivée première en $1$ vaut $(r+2)+a(r+1)+br+c$. On fixe $c$ en imposant que cette somme soit nulle. Enfin, la valeur en $1$ est $1+a+b+c+d$, ce qui fixe $d$. On trouve

$$
c=-\frac{2(r+2)}{r(r-1)}
$$

$$
d=\frac{2}{r}.
$$

Ainsi une famille qui remplit les trois conditions est donnée par

$$
\boxed{B_n^{(2)}=X^{r+2}-\frac{2(r+2)}{r}X^{r+1}+\frac{(r+2)(r+1)}{r(r-1)}X^r-\frac{2(r+2)}{r(r-1)}X+\frac{2}{r}}.
$$

Les quatre annulations donnent un quotient polynomial $A_n^{(2)}=B_n^{(2)}/(X-1)^4$. Puisque $k=2$ et $r=n+2$, le coefficient $b$ donne sa norme carrée. Finalement,

$$
\boxed{P_n^{(2)}=\sqrt{\frac{(n+2)(n+1)}{(n+4)(n+3)}}\frac{B_n^{(2)}}{(X-1)^4}}.
$$

Au premier rang, $r=2$ donne $B_0^{(2)}=(X-1)^4$, donc $A_0^{(2)}=1$.

Le coefficient de degré deux de $B_0^{(2)}$ vaut $6$, comme $(1\mid 1)_2$ en Q9b.

> [!METHODE]
> Pour vérifier la normalisation d’un polynôme unitaire déjà orthogonal aux degrés inférieurs, prenez son produit scalaire avec $X^n$. Il coïncide avec sa norme carrée, ce qui évite de développer le quotient et de calculer tous ses produits scalaires.

## Bilan

- **Calcul dans une algèbre.** Utiliser les exposants extrêmes pour montrer que le produit de deux éléments non nuls est non nul, puis caractériser les inversibles en additionnant les écarts entre extrêmes.
- **Géométrie préhilbertienne.** Confirmer la positivité définie du produit scalaire par une injection. Pour ramener une identité de produits scalaires à une égalité de vecteurs, choisir l’argument libre de façon à obtenir une norme carrée.
- **Construction de polynômes orthogonaux.** Chercher l’orthogonalité à tous les monômes de degré inférieur. Dans ce sujet, la lecture des coefficients de $A(X-1)^{2k}$ transforme cette condition en une plage de coefficients nuls. Les dérivées en $1$ assurent ensuite la divisibilité voulue.
- **À refaire pour s’entraîner.** La Q8 montre comment construire des polynômes par récurrence à partir d’expressions invariantes. La Q9c illustre le double calcul d’un coefficient. La Q10c apprend à exploiter le degré pour obtenir une norme à partir d’un seul produit scalaire.
