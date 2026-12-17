# Centrale-Supélec MP — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Fonctions arithmétiques multiplicatives et applications** — épreuve de 4 heures, calculatrice autorisée. La partie I établit les propriétés de la convolution sur les diviseurs. Les deux applications sont indépendantes : la partie II caractérise les endomorphismes de permutation ; la partie III calcule le déterminant de la matrice de Redheffer et étudie la multiplicité de sa valeur propre $1$.

## Partie I — Quelques résultats utiles

### I.A — Propriétés générales de la loi $*$

### Q1
#### Solution

Dans $(\delta*f)(n)$, seul le diviseur $d=1$ peut contribuer ; dans $(f*\delta)(n)$, seul $d=n$ peut contribuer. La contribution vaut $f(n)$ dans les deux cas. **$\delta$ est neutre à gauche et à droite.**

### Q2
#### Solution

L'application $d\mapsto(d,n/d)$ est une bijection de $\mathcal D_n$ sur $\mathcal C_n$, d'inverse la projection sur la première coordonnée. Ainsi
$$\boxed{(f*g)(n)=\sum_{(d_1,d_2)\in\mathcal C_n}f(d_1)g(d_2).}$$

### Q3
#### Solution

L'échange des deux coordonnées permute $\mathcal C_n$. En l'appliquant à la somme de Q2 et en utilisant la commutativité du produit complexe, on obtient **$f*g=g*f$**.

### Q4
#### Solution

En développant $((f*g)*h)(n)$, on somme sur les couples $(a,d_3)$ de produit $n$, puis sur les couples $(d_1,d_2)$ de produit $a$. Chaque triplet de $\mathcal C'_n$ intervient exactement une fois. En développant $(f*(g*h))(n)$, on obtient les mêmes triplets en regroupant d'abord $d_2,d_3$. La somme commune est
$$\sum_{(d_1,d_2,d_3)\in\mathcal C'_n}f(d_1)g(d_2)h(d_3).$$
**La loi $*$ est associative.**

### Q5
#### Solution

Pour l'addition point par point, $\mathbb A$ est un espace vectoriel complexe. La somme finie qui définit $*$ est bilinéaire, donc distributive par rapport à l'addition. Par Q1–Q4, **$(\mathbb A,+,*)$ est un anneau commutatif unitaire, et même une algèbre commutative unitaire sur $\mathbb C$**, d'unité $\delta$.

Cet anneau est intègre : si $a,b$ sont les premiers indices non nuls de $f,g$ respectivement, le seul couple de produit $ab$ susceptible de contribuer à $(f*g)(ab)$ est $(a,b)$. La valeur obtenue est non nulle.

### I.B — Groupe des fonctions multiplicatives

### Q6
#### Solution

Pour $f$ multiplicative, $f(1)=f(1)^2$ et $f(1)\ne0$, donc $f(1)=1$. Si $n=\prod_{j=1}^r p_j^{\alpha_j}$ avec les $p_j$ distincts, les puissances en jeu sont premières entre elles deux à deux. Ainsi
$$f(n)=\prod_{j=1}^r f(p_j^{\alpha_j}).$$
La même formule vaut pour $g$. L'égalité supposée sur les puissances premières donne donc **$f=g$**, y compris en $1$.

### Q7
#### Solution

Si $d_1\mid n$ et $d_2\mid m$, alors $d_1d_2\mid mn$. Réciproquement, les facteurs premiers de $m$ et ceux de $n$ étant disjoints, tout diviseur $d$ de $mn$ se décompose de façon unique : ses puissances premières issues de $n$ forment $d_1$, celles issues de $m$ forment $d_2$. **$\pi$ est bijective**, d'inverse
$$\boxed{d\longmapsto(d\wedge n,d\wedge m).}$$

### Q8
#### Solution

On a $(f*g)(1)=1$. Pour $m\wedge n=1$, écrivons un diviseur de $mn$ sous la forme $uv$ avec $u\mid n$ et $v\mid m$, selon Q7. Les entiers $u,v$ sont premiers entre eux, de même que $n/u,m/v$. Par multiplicativité,
$$\begin{aligned}
(f*g)(mn)
&=\sum_{u\mid n}\sum_{v\mid m}f(u)f(v)g(n/u)g(m/v)\\
&=(f*g)(n)(f*g)(m).
\end{aligned}$$
**$f*g$ est multiplicative.**

### Q9
#### Solution

Posons $g(1)=1$. Pour chaque premier $p$, définissons successivement les $g(p^k)$ par
$$g(p^k)=-\sum_{i=1}^k f(p^i)g(p^{k-i}).$$
Le membre de droite n'utilise que des exposants strictement inférieurs à $k$. Prolongeons $g$ à chaque entier en prenant le produit des valeurs sur les puissances premières de sa décomposition. Ce prolongement est multiplicatif puisque deux entiers premiers entre eux n'ont aucun premier en commun.

Comme $f(1)=1$, la récurrence donne $(f*g)(p^k)=0$ pour tout $k\ge1$. De plus $(f*g)(1)=1$. Par Q8 puis Q6, **$f*g=\delta$**.

### Q10
#### Solution

La loi est interne à $\mathbb M$ par Q8, associative et commutative. Son neutre $\delta$ appartient à $\mathbb M$ et Q9 donne à tout élément un inverse dans $\mathbb M$. **$(\mathbb M,*)$ est un groupe abélien.**

### I.C — La fonction de Möbius

### Q11
#### Solution

Soient $m,n$ premiers entre eux. Si l'un est divisible par un carré de premier, $mn$ l'est aussi et $\mu(mn)$ comme $\mu(m)\mu(n)$ valent zéro. Sinon, leurs ensembles de premiers sont disjoints et la réunion contient la somme de leurs nombres de premiers. Les signes se multiplient donc. Avec $\mu(1)=1$, **$\mu$ est multiplicative**.

### Q12
#### Solution

Par Q8, $\mu*\mathbf 1$ est multiplicative. Sur $p^k$ avec $k\ge1$, sa valeur est la somme des $\mu(p^i)$ pour $0\le i\le k$ : les deux premiers termes sont $1$ et $-1$, tous les suivants sont nuls. Par Q6,
$$\boxed{\mu*\mathbf 1=\delta.}$$

### Q13
#### Solution

L'hypothèse s'écrit $F=\mathbf 1*f$. En convolant par $\mu$, Q12 et l'associativité donnent $\mu*F=f$. Ainsi
$$\boxed{f(n)=\sum_{d\mid n}\mu(d)F(n/d).}$$

### Q14
#### Solution

Classons les entiers $k$ de $1$ à $n$ suivant $d=k\wedge n$. Pour chaque $d\mid n$, les entiers de cette classe sont les $dr$ avec $1\le r\le n/d$ et $r$ premier à $n/d$. Il y en a $\varphi(n/d)$. Par conséquent
$$n=\sum_{d\mid n}\varphi(n/d).$$
Cela signifie $\mathbf I=\mathbf 1*\varphi$. Par Q13,
$$\boxed{\varphi=\mu*\mathbf I.}$$

### I.D — Déterminant de Smith

### Q15
#### Solution

Comme $g=f*\mu$, on a $g*\mathbf 1=f$. Par définition des deux matrices,
$$\begin{aligned}
(M'D^\top)_{ij}
&=\sum_{k=1}^n m'_{ik}d_{jk}\\
&=\sum_{k\mid i\wedge j}g(k)\\
&=f(i\wedge j).
\end{aligned}$$
C'est le coefficient $m_{ij}$, donc **$M=M'D^\top$**.

### Q16
#### Solution

La condition $j\mid i$ impose $j\le i$. Les matrices $M'$ et $D$ sont donc triangulaires inférieures, de diagonales respectives $(g(1),\ldots,g(n))$ et $(1,\ldots,1)$. Par Q15 et multiplicativité du déterminant,
$$\boxed{\det M=\prod_{k=1}^n g(k).}$$

### I.E — Séries de Dirichlet

### Q17
#### Solution

Si $s>A_c(f)$, il existe un réel $t<s$ où la série converge absolument, par définition de l'infimum. Pour $k\ge1$, $|f(k)|k^{-s}\le |f(k)|k^{-t}$. La comparaison prouve **la convergence absolue en $s$**. Si l'ensemble de convergence absolue est vide, aucun $s$ ne satisfait l'hypothèse.

### Q18
#### Solution

Posons $h=f-g$ et supposons que $h$ ait un premier coefficient non nul $h(m)$. Fixons $s_0$ strictement supérieur aux deux abscisses. Pour $s\ge s_0$, en multipliant l'égalité des séries par $m^s$, on obtient
$$0=h(m)+\sum_{k>m}h(k)(m/k)^s.$$
Posons $C=\sum_{k>m}|h(k)|(m/k)^{s_0}$, fini par Q17. La somme restante a un module majoré par $C(m/(m+1))^{s-s_0}$, qui tend vers zéro. Il viendrait $h(m)=0$, contradiction. Donc **$f=g$**.

### Q19
#### Solution

Pour $s$ strictement supérieur aux deux abscisses, la famille de termes $f(i)g(j)/(ij)^s$ est absolument sommable : la somme des modules est le produit des deux sommes de modules, finies par Q17. On peut donc regrouper selon $k=ij$. La série regroupée converge absolument et Q2 donne
$$\begin{aligned}
L_f(s)L_g(s)
&=\sum_{k\ge1}k^{-s}\sum_{ij=k}f(i)g(j)\\
&=L_{f*g}(s).
\end{aligned}$$

## Partie II — Matrices et endomorphismes de permutation

### II.A — Similitude de deux matrices de permutation

### Q20
#### Solution

Dans la base canonique, $P_\rho e_j=e_{\rho(j)}$. Le produit $P_\rho P_{\rho'}$ envoie donc $e_j$ sur $e_{\rho(\rho'(j))}$, d'où **$P_{\rho\rho'}=P_\rho P_{\rho'}$**. Comme $P_{\mathrm{id}}=I_n$, l'inverse de $P_\rho$ est $P_{\rho^{-1}}$. Si $\tau=\rho\sigma\rho^{-1}$, alors
$$\boxed{P_\tau=P_\rho P_\sigma P_\rho^{-1}.}$$
Les deux matrices sont semblables.

### Q21
#### Solution

Le conjugué agit sur les images par $\rho$ selon le parcours $2\mapsto6\mapsto4\mapsto2$. Hors de ces trois points, l'antécédent par $\rho$ est fixé par $\gamma_1$, donc le point est fixé par le conjugué. Ainsi **$\rho\gamma_1\rho^{-1}=\gamma_2$**.

### Q22
#### Solution

Pour les cycles $(a_1\,\ldots\,a_\ell)$ et $(b_1\,\ldots\,b_\ell)$, imposons $\rho(a_i)=b_i$ et complétons $\rho$ par une bijection entre les complémentaires des supports, de même cardinal. Le conjugué du premier cycle envoie chaque $b_i$ sur son successeur cyclique et fixe le complémentaire. **Il est égal au second cycle.**

### Q23
#### Solution

La conjugaison par $\rho$ transporte chaque cycle sur le cycle des images de ses éléments, dans le même ordre ; elle transporte aussi les points fixes sur les points fixes. Les nombres $c_\ell$ sont donc invariants.

Réciproquement, si ces nombres coïncident, apparions les cycles de même longueur, ainsi que les points fixes. Sur chaque paire de cycles, définissons $\rho$ en associant les éléments dans l'ordre cyclique. Ces bijections, complétées par l'appariement des points fixes, forment une permutation globale qui vérifie $\rho\sigma=\tau\rho$. **L'égalité des types cycliques équivaut à la conjugaison.**

### Q24
#### Solution

Pour $\gamma=(a_1\,\ldots\,a_\ell)$, les vecteurs $P_\gamma^j e_{a_1}$, pour $0\le j<\ell$, forment une base. Aucun polynôme non nul de degré strictement inférieur à $\ell$ ne peut donc annuler $P_\gamma$. Or $X^\ell-1$ l'annule, ainsi que $\chi_\gamma$ par Cayley-Hamilton. Ces deux polynômes unitaires de degré $\ell$ ont une différence de degré inférieur à $\ell$ qui annule encore $P_\gamma$. Ainsi
$$\boxed{\chi_\gamma(X)=X^\ell-1.}$$

### Q25
#### Solution

En rangeant les vecteurs de la base canonique cycle par cycle, dans l'ordre de parcours, on obtient une matrice diagonale par blocs. À un cycle de longueur $\ell$ correspond le bloc de décalage $\Gamma_\ell$ ; à un point fixe correspond le bloc unité de taille $1$. Le polynôme caractéristique est le produit de ceux des blocs. Par Q24,
$$\boxed{\chi_\sigma(X)=\prod_{\ell=1}^n(X^\ell-1)^{c_\ell(\sigma)}.}$$

### Q26
#### Solution

Fixons $1\le q\le n$. La racine $\zeta_q=e^{2\pi i/q}$ est d'ordre $q$. Elle est racine de $X^\ell-1$ exactement si $q\mid\ell$, et elle y est alors simple car la dérivée n'y est pas nulle. Q25 donne sa multiplicité dans $\chi_\sigma$. Les matrices semblables ayant même polynôme caractéristique, on obtient
$$\boxed{\sum_{1\le\ell\le n,\,q\mid\ell}c_\ell(\sigma)=\sum_{1\le\ell\le n,\,q\mid\ell}c_\ell(\tau).}$$

### Q27
#### Solution

La composante d'indice $q$ de $T_\sigma D$ est la somme des $c_\ell(\sigma)$ pour $q\mid\ell$. Sous l'hypothèse de similitude, Q26 donne donc $T_\sigma D=T_\tau D$. Or $\det D=1$ par Q16, d'où $T_\sigma=T_\tau$. Q23 donne la conjugaison, et Q20 la réciproque. **La propriété (S) est établie.**

### II.B — Endomorphismes de permutation

### Q28
#### Solution

La colonne $j$ de la matrice de $u$ dans une base est la colonne des coordonnées de $u(e_j)$. C'est la colonne $j$ de $P_\sigma$ si et seulement si $u(e_j)=e_{\sigma(j)}$. En imposant cela pour tout $j$, on obtient **l'équivalence demandée**.

### Q29
#### Solution

Toute permutation $\sigma$ vérifie $\sigma^{n!}=\mathrm{id}$, puisque ses longueurs de cycles divisent $n!$. Donc $X^{n!}-1$ annule $u$. Ce polynôme est scindé à racines simples sur $\mathbb C$, donc **$u$ est diagonalisable**. Dans une base permutée, les coefficients diagonaux égaux à $1$ correspondent aux points fixes, les autres sont nuls. Ainsi
$$\boxed{\operatorname{Tr}(u)=c_1(\sigma)\in\{0,\ldots,n\}.}$$

### Q30
#### Solution

La similitude conserve le polynôme caractéristique. Inversement, pour deux matrices diagonalisables de même polynôme caractéristique, les diagonales obtenues dans des bases propres contiennent les mêmes valeurs propres avec les mêmes multiplicités. En ordonnant ces bases, on obtient la même matrice diagonale. **Les matrices sont donc semblables.**

### Q31
#### Solution

La nécessité résulte de Q29. Réciproquement, $X^2-1$ annule $u$ et est scindé à racines simples. Notons $a,b$ les multiplicités respectives de $1,-1$. La trace est $a-b$. Si elle est naturelle, $a\ge b$ : prenons une permutation à $b$ transpositions disjointes et $a-b$ points fixes. Elle agit sur $a+b=n$ points. Son polynôme caractéristique est
$$(X^2-1)^b(X-1)^{a-b}=(X-1)^a(X+1)^b.$$
C'est celui de $u$. Par Q29–Q30, $u$ admet une matrice de permutation dans une base. **La condition de trace est suffisante.**

### Q32
#### Solution

La condition de trace reste nécessaire par Q29.

**Pour $k=3$, elle est suffisante.** L'endomorphisme est diagonalisable, car annulé par $X^3-1$. Notons $a,b,c$ les multiplicités de $1,\omega,\omega^2$, où $\omega=e^{2\pi i/3}$. Si la trace est naturelle, sa partie imaginaire est nulle, donc $b=c$. Comme $\omega+\omega^2=-1$, la trace vaut $a-b\ge0$. Une permutation à $b$ cycles de longueur $3$ et $a-b$ points fixes a exactement ces multiplicités. On conclut par Q30.

**Pour $k=4$, elle n'est pas suffisante.** La matrice $\operatorname{diag}(i,-i)$ est de puissance quatrième $I_2$ et de trace nulle. Elle n'a pas de valeur propre $1$, alors que tout endomorphisme de permutation fixe la somme, non nulle, des vecteurs d'une base permutée.

### Q33
#### Solution

Si $u$ est un endomorphisme de permutation, Q25 donne (a) et Q29 donne (b), avec $N=n!$.

Réciproquement, dans (b), $N$ est un entier strictement positif. Le polynôme annulateur $X^N-1$ assure la diagonalisabilité de $u$. En prenant les degrés dans (a), on trouve $\sum_{\ell=1}^n\ell c_\ell=n$. On peut donc construire une permutation de $n$ points avec les nombres de cycles prescrits, $c_1$ comptant les points fixes. Sa matrice est diagonalisable et, par Q25, a le même polynôme caractéristique que $u$. Par Q30 et Q28, **$u$ est un endomorphisme de permutation**.

### Q34
#### Solution

Par linéarité de la trace, on a $\operatorname{Tr}(P(u))=\operatorname{Tr}(P(v))$ pour tout polynôme $P$. Soit $\Lambda$ la réunion des deux spectres. Pour chaque $\alpha\in\Lambda$, prenons le polynôme d'interpolation qui vaut $1$ en $\alpha$ et $0$ en tout autre point de $\Lambda$.

Dans une base de trigonalisation de $u$, la diagonale de $P(u)$ se déduit de celle de $u$ par application de $P$. Pour le polynôme choisi, sa trace est donc la multiplicité algébrique de $\alpha$ chez $u$, éventuellement nulle. Il en va de même pour $v$. L'égalité des traces donne toutes les multiplicités, donc **$\chi_u=\chi_v$**.

### Q35
#### Solution

Si $u$ est représenté par $P_\sigma$, la trace de $u^k$ compte les points fixes de $\sigma^k$. Une orbite de longueur $\ell$ fournit $\ell$ points fixes si $\ell\mid k$, aucun sinon. On obtient la formule demandée avec $c_\ell=c_\ell(\sigma)$.

Réciproquement, à $k=0$ tout $\ell$ divise $k$, et la trace de l'identité vaut $n$. Ainsi $\sum_{\ell=1}^n\ell c_\ell=n$. Construisons sur $E$ un endomorphisme de permutation $v$ avec ces nombres de cycles. D'après le sens direct, toutes ses traces de puissances coïncident avec celles de $u$. Par Q34, les polynômes caractéristiques sont égaux. Comme $u$ est diagonalisable par hypothèse et $v$ par Q29, Q30 permet de conclure : **$u$ est un endomorphisme de permutation**.

## Partie III — Valeurs propres de la matrice de Redheffer

### Q36
#### Solution

La première colonne de $H_n$ est pleine de $1$, donc $(C_n)_{11}=\sum_{k=1}^n\mu(k)=M(n)$. Pour $j>1$, le coefficient $(C_n)_{1j}$ est $\sum_{k\mid j}\mu(k)$, nul par Q12. Pour $i>1$, la ligne $i$ reste celle de $H_n$ : le premier terme vaut $1$ et, pour $j>1$, le terme vaut $1$ si $i\mid j$, zéro sinon.

Le bloc d'indices $i,j>1$ est triangulaire supérieur à diagonale unité. En développant selon la première ligne, on obtient $\det C_n=M(n)$. Comme $A_n$ est triangulaire supérieure à diagonale unité,
$$\boxed{\det H_n=M(n).}$$

### Q37
#### Solution

Posons $t=\lambda-1$. Dans le produit $B_n(\lambda)(\lambda I_n-H_n)$, le coefficient $(1,1)$ vaut $t-\sum_{j=2}^n\mathbf b(j)$. Pour $j>1$, le terme $(1,j)$ vaut
$$t\mathbf b(j)-\sum_{d\mid j,\,d<j}\mathbf b(d)=0.$$
Les autres lignes sont celles de $\lambda I_n-H_n$, donc le bloc d'indices $i,j>1$ est triangulaire supérieur de diagonale constante $t$. Comme $\det B_n(\lambda)=1$, le développement selon la première ligne donne
$$\boxed{\chi_n(\lambda)=t^n-t^{n-1}\sum_{j=2}^n\mathbf b(j).}$$

### Q38
#### Solution

On a $\mathbf f(1)=1$ et $\mathbf f(j)=-w$ pour $j>1$. Ainsi
$$(\mathbf f*\mathbf b)(j)=\mathbf b(j)-w\sum_{d\mid j,\,d<j}\mathbf b(d).$$
La valeur est $1$ pour $j=1$, et zéro pour $j>1$ par la récurrence. **$\mathbf f*\mathbf b=\delta$.**

### Q39
#### Solution

Comme $w\ne0$, la série pour $\mathbf f$ converge exactement pour $s>1$, par comparaison de sa partie d'indice $j\ge2$ avec la série de Riemann. Dans ce domaine,
$$\boxed{L_{\mathbf f}(s)=1+w-wL_{\mathbf 1}(s).}$$

### Q40
#### Solution

Posons $R(s)=\sum_{a\ge2}a^{-s}$. Pour $s>1$, la comparaison avec l'intégrale sur $[1,+\infty[$ de $x^{-s}$ donne $R(s)\le1/(s-1)$. Pour $s>1+|w|$, on a donc $|w|R(s)<1$. Par Q39 et développement géométrique,
$$\frac{1}{L_{\mathbf f}(s)}=\sum_{k\ge0}w^kR(s)^k.$$
Pour $k\ge1$, le développement de la puissance porte sur les $k$-uplets ordonnés de facteurs $a_i\ge2$. Les termes de produit $m$ donnent $m^{-s}D_k(m)$. Le regroupement est licite car la somme des modules avant regroupement est $\sum_{k\ge0}|w|^kR(s)^k<\infty$. Comme $m\ge2^k$ pour chaque décomposition,
$$\boxed{\frac{1}{L_{\mathbf f}(s)}=1+\sum_{m\ge2}m^{-s}\sum_{k=1}^{\lfloor\log_2 m\rfloor}w^kD_k(m).}$$

### Q41
#### Solution

Notons $a(m)$ la somme intérieure de Q40 et $a(1)=1$, poids du produit vide. Toute décomposition ordonnée de $m>1$ s'obtient en ajoutant un dernier facteur $m/d\ge2$ à une décomposition de $d$. Ce dernier facteur multiplie le poids par $w$. Ainsi
$$a(m)=w\sum_{d\mid m,\,d<m}a(d).$$
C'est la récurrence de $\mathbf b$, avec la même initialisation. Donc $a=\mathbf b$. Dans la somme de Q37, regroupons les termes selon $k$. Avec $r=\lfloor\log_2 n\rfloor$, il vient
$$\sum_{j=2}^n\mathbf b(j)=\sum_{k=1}^r w^k S_k(n).$$
En substituant $w=1/(\lambda-1)$, on obtient
$$\boxed{\chi_n(\lambda)=(\lambda-1)^n-\sum_{k=1}^r(\lambda-1)^{n-k-1}S_k(n).}$$
Comme $r+1\le 2^r\le n$, les exposants sont naturels. L'égalité, établie pour tout réel $\lambda\ne1$, est une identité polynomiale.

### Q42
#### Solution

Pour $n\ge2$, on a $r=\lfloor\log_2 n\rfloor\ge1$. En posant $t=\lambda-1$, la formule de Q41 donne
$$\chi_n(1+t)=t^{n-r-1}\left(t^{r+1}-\sum_{k=1}^r t^{r-k}S_k(n)\right).$$
Le terme constant de la parenthèse est $-S_r(n)\ne0$, car le produit de $r$ facteurs égaux à $2$ donne $2^r\le n$. L'ordre en $t=0$ est exactement $n-r-1$. Il est strictement positif pour $n\ge3$, puisque $2^{n-1}>n$ pour ces entiers. Ainsi, **pour $n\ge3$, $1$ est valeur propre de multiplicité algébrique**
$$\boxed{n-\lfloor\log_2 n\rfloor-1.}$$

**Petites tailles :** pour $n=2$, cet ordre est zéro et $1$ n'est pas valeur propre. Pour $n=1$, la somme de Q41 est vide et $\chi_1(\lambda)=\lambda-1$ : la multiplicité est $1$, non $0$. L'affirmation complète de la question nécessite donc $n\ge3$.

## Bilan

La convolution donne deux outils d'inversion : $\mu$ inverse la sommation sur les diviseurs, et la matrice $D$ permet de retrouver le type cyclique à partir des multiplicités des racines de l'unité. Pour $H_n$, le déterminant est la somme de Mertens ; les coefficients du polynôme caractéristique en puissances de $\lambda-1$ comptent des factorisations ordonnées. C'est la longueur maximale de ces factorisations qui détermine la multiplicité en $1$.
