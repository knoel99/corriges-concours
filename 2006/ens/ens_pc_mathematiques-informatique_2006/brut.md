# ENS PC — Mathématiques-informatique 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS de Paris et Lyon en PC (groupe I, quatre heures) cherche à calculer deux polynômes $a,b$ tels que

$$
\int_{x_0}^{x}\frac{h(u)}{\sqrt{D(u)}}\,du
=\log\bigl(a(x)+b(x)\sqrt{D(x)}\bigr).
$$

Les vingt questions construisent le corps des séries de Laurent formelles, étudient les fractions continues, puis appliquent ces deux outils à l’approximation d’une racine carrée et à la recherche de l’intégrale.

## Partie 1 — Séries de Laurent formelles

On note $v$ la valuation, avec $v(0)=+\infty$. Le corps commutatif $K$ est de caractéristique différente de $2$.

### Q1.1

#### Solution

**1. Somme.** Soient $n_a=v(a)$ et $n_b=v(b)$. Tous les coefficients de la somme $d$ d’indice strictement inférieur au plus petit des deux sont nuls. Cela définit bien une série de Laurent et donne

$$
\boxed{v(a+b)\geq\min(n_a,n_b)}.
$$

Si $n_a<n_b$, le coefficient d’indice $n_a$ est $a_{n_a}$, non nul. Par symétrie, **il y a égalité dès que les valuations diffèrent**. Si les deux séries sont nulles, la somme l’est aussi.

**2. Produit.** Pour deux séries non nulles, les indices $j$ susceptibles de contribuer à $c_i$ sont les entiers de l’intervalle $[n_a,i-n_b]$. Le nombre maximal de termes non nuls est donc fini et vaut

$$
\boxed{N_i=\max(0,i-n_a-n_b+1)}.
$$

Il est atteint en prenant tous les coefficients égaux à $1$ à partir de chaque indice initial. Avant $n_a+n_b$, aucun terme ne contribue. À cet indice, l’unique terme $a_{n_a}b_{n_b}$ est non nul. On obtient une série de Laurent avec

$$
\boxed{v(ab)=n_a+n_b}.
$$

Un facteur nul donne zéro terme non nul à tout rang et un produit de valuation infinie, en accord avec la formule.

**3. Factorisation.** Si $a$ est non nulle, posons $d=v(a)$. On a

$$
\boxed{a=z^d\sum_{r\geq0}a_{d+r}z^r}.
$$

La série qui multiplie $z^d$ a pour coefficient constant $a_d\ne0$ et pour valuation zéro.

### Q1.2

#### Solution

L’addition coefficient par coefficient fait des séries un groupe abélien, de neutre la suite nulle et d’opposé $(-a_i)_{i\in\mathbb Z}$. L’échange des indices dans le produit prouve sa commutativité. La distributivité dans $K$ s’applique terme à terme dans les sommes finies qui définissent les coefficients du produit.

Soient $a,b,c$ trois séries non nulles. Le coefficient d’indice $i$ dans chacun des produits $(ab)c$ et $a(bc)$ est

$$
\sum_{j+\ell+r=i}a_jb_\ell c_r.
$$

Dans toute contribution non nulle, chaque indice est minoré par la valuation correspondante, donc majoré par $i$ diminué des deux autres bornes inférieures. La somme est finie et les deux regroupements sont licites. L’associativité subsiste lorsqu’un facteur est nul. La multiplication par la série réduite au terme constant $1$ laisse chaque coefficient inchangé. On a bien **un anneau commutatif unitaire**.

### Q1.3

#### Solution

Écrivons $a=z^d u$ avec $v(u)=0$. Cherchons une série $w$ sans puissances négatives telle que $uw=1$. Au rang zéro, il faut $w_0=u_0^{-1}$. Au rang $n\geq1$, on isole le terme $u_0w_n$ dans le coefficient du produit et on pose

$$
w_n=-u_0^{-1}\sum_{j=1}^n u_jw_{n-j}.
$$

Cette récurrence définit tous les coefficients et assure l’égalité voulue à tout rang. Ainsi $a^{-1}=z^{-d}w$. Le coefficient $w_0$ étant non nul,

$$
\boxed{v(a^{-1})=-v(a)}.
$$

**Les séries de Laurent formelles constituent un corps**, noté $K((z))$.

### Q1.4

#### Solution

```text
fonction inverse_tronque(a, k)
    si k = 0 alors retourner []
    b ← tableau de longueur k
    b[0] ← inverse(a[0])
    pour n de 1 à k − 1
        somme ← 0
        pour j de 1 à n
            somme ← somme + a[j] * b[n − j]
        b[n] ← −b[0] * somme
    retourner b
```

Une fois le coefficient d’indice $n$ calculé, le produit de l’entrée par le polynôme obtenu coïncide avec $1$ jusqu’à l’indice $n$ inclus, par Q1.3. **Les $k$ coefficients retournés sont donc ceux de l’inverse.** Le coût est quadratique en $k$, avec une seule inversion si $k$ est positif.

### Q1.5

#### Solution

Posons $U=z^{-2k}a$. Avec $B_0=1$, les relations à étudier sont

$$
E_j=B_j^2-U,
$$

$$
B_{j+1}=B_j-\frac{E_j}{2B_j}.
$$

Les séries $B_0$ et $U$ sont de valuation nulle et de coefficient constant $1$. Ainsi $v(E_0)\geq1$.

Supposons $B_j$ de valuation nulle, de coefficient constant $1$, et $v(E_j)\geq2^j$. La série $2B_j$ est inversible et de valuation nulle. La correction $E_j/(2B_j)$ est donc définie, de valuation au moins $2^j$. Elle préserve le terme constant et n’introduit aucun exposant négatif. En développant le carré,

$$
E_{j+1}=B_j^2-U-E_j+\frac{E_j^2}{4B_j^2}.
$$

Les trois premiers termes s’annulent, d’où

$$
\boxed{E_{j+1}=\frac{E_j^2}{4B_j^2}}.
$$

La valuation de l’erreur double si elle est finie, et une erreur nulle reste nulle. Par récurrence, **les deux suites sont définies à tout rang** et vérifient

$$
\boxed{v(B_j)=0}
$$

$$
\boxed{v(E_j)\geq 2^j}.
$$

### Q1.6

#### Solution

Pour $n\geq1$, prenons $J$ tel que $2^J\geq n$. Pour tout $j\geq J$, la correction de Q1.5 vérifie

$$
v(B_{j+1}-B_j)\geq n.
$$

**Les coefficients d’indices $0$ à $n-1$ sont fixes dès le rang $J$.** Ils définissent, quand $n$ varie, une série $B$ de valuation nulle et de coefficient constant $1$.

Le coefficient de $B^2$ d’indice $i\geq0$ ne dépend que des $i+1$ premiers coefficients de la série. Pour $2^j>i$, il coïncide donc avec celui de $B_j^2$. Ce dernier est aussi celui de $U$ car $v(E_j)>i$. Ainsi $B^2=U$. La racine cherchée est

$$
\boxed{b=z^k B}.
$$

Elle vérifie $b^2=a$ et son premier coefficient non nul vaut $1$. La factorisation d’une différence de carrés dans le corps montre que l’autre racine est $-b$, de premier coefficient $-1$.

## Partie 2 — Fractions continues

### Q2.1

#### Solution

Pour $t\in L$, introduisons la matrice

$$
M(t)=\begin{pmatrix}t&1\\1&0\end{pmatrix}.
$$

La matrice $M(t)$ envoie la colonne $(u,w)$ sur $(tu+w,u)$. Si les deux composantes de départ sont non nulles, le nouveau quotient vaut $t+1/(u/w)$. Partant de $(1,0)$, on obtient d’abord $(a_k,1)$ par $M(a_k)$. Les matrices suivantes font remonter la fraction jusqu’à $a_0$.

Posons $p_{-1}=1$ et $q_{-1}=0$. Une récurrence par multiplication à droite donne

$$
M(a_0)\cdots M(a_k)=\begin{pmatrix}p_k&p_{k-1}\\q_k&q_{k-1}\end{pmatrix}.
$$

En effet, au rang zéro, $p_0=a_0$ et $q_0=1$. Pour $k\geq1$, la première colonne s’obtient par

$$
p_k=a_kp_{k-1}+p_{k-2},
$$

$$
q_k=a_kq_{k-1}+q_{k-2}.
$$

On retrouve en particulier $p_1=a_0a_1+1$ et $q_1=a_1$. La première colonne représente donc, **quand les inversions sont définies**,

$$
\boxed{[a_0,\ldots,a_k]=\frac{p_k}{q_k}}.
$$

Sur un corps quelconque, l’hypothèse faite sur les seuls $a_i$ ne suffit pas. Dans $\mathbb Q$, le suffixe $[1,-1]$ vaut zéro. Ainsi $[a_0,1,-1]$ est indéfini et $q_2=0$. Même si le quotient matriciel est fini, une étape intermédiaire peut échouer, comme pour $[a_0,1,1,-1]$ où $q_3=-1$.

### Q2.2

#### Solution

On conserve le numérateur et le dénominateur du suffixe courant. L’affectation du couple est simultanée.

```text
fonction convergent(a, k)
    (u, w) ← (a[k], 1)
    pour i de k − 1 à 0 par pas de −1
        si u = 0 alors arrêter avec l’erreur « inversion de zéro »
        (u, w) ← (a[i] * u + w, u)
    retourner u * inverse(w)
```

Avant l’étape $i$, le quotient $u/w$ représente $[a_{i+1},\ldots,a_k]$ avec un dénominateur non nul. Le test garantit la validité de l’étape de Q2.1. Après les $k$ étapes, le quotient représente $C_k$. Avec la multiplication finale, le coût sur une entrée valide est exactement **$k$ additions, $k+1$ multiplications et une inversion** dans $L$. Pour $k=0$, l’inversion porte sur $1$.

### Q2.3

#### Solution

Le produit de Q2.1 comporte $k+1$ facteurs de déterminant $-1$. Ainsi, dès $k=0$,

$$
p_kq_{k-1}-p_{k-1}q_k=(-1)^{k+1}.
$$

Pour $k\geq1$, les exposants $k+1$ et $k-1$ ont même parité. En réduisant la différence des deux convergents au même dénominateur, lorsqu’ils sont définis, il vient

$$
\boxed{C_k-C_{k-1}=\frac{(-1)^{k-1}}{q_kq_{k-1}}}.
$$

### Q2.4

#### Solution

Dans $\mathbb Q$, lorsque les $a_i$ sont des entiers strictement positifs, tous les suffixes sont strictement positifs. Les $q_k$ sont des entiers strictement positifs et, dès $k=2$, la récurrence donne $q_k\geq q_{k-1}+1$. Puisque $q_1\geq1$, on a $q_k\geq k$ pour $k\geq1$. D’après Q2.3, dès que $k\geq2$,

$$
|C_k-C_{k-1}|\leq\frac{1}{k(k-1)}.
$$

Le majorant est le terme général d’une série convergente par télescopage. La série des différences converge donc absolument dans $\mathbb R$. Ses sommes partielles sont $C_k-C_0$, donc **la suite des convergents admet une limite réelle**.

## Partie 3 — Fractions continues de polynômes

Pour $U\in K(x)$, on note $\widehat U=\varphi(U)$ la série obtenue par la substitution $x=1/z$. L’opérateur $\psi$ lit les termes d’exposants négatifs ou nuls en remplaçant $z^{-1}$ par $x$.

### Q3.1

#### Solution

**1.** Soit $U$ de degré $d$. Son coefficient dominant est celui de $z^{-d}$ dans $\widehat U$, de valuation $-d$. D’après Q1.3,

$$
\boxed{v\bigl(\varphi(1/U)\bigr)=d}.
$$

**2.** Dans $\psi(a+b)$, le coefficient d’indice $j\geq0$ vaut $a_{-j}+b_{-j}$. Ainsi $\psi(a+b)=\psi(a)+\psi(b)$. Prenons $a=z$ et $b=z^{-1}$. On a $\psi(ab)=1$, alors que $\psi(a)\psi(b)=0$. **L’opérateur est additif et non multiplicatif.**

**3.** La série $\varphi(\psi(f))$ est la troncature de $f$ aux exposants négatifs ou nuls. **Elle est égale à $f$ si et seulement si tous les coefficients d’indices strictement positifs sont nuls.**

### Q3.2

#### Solution

On suppose désormais que les $a_i$ sont polynomiaux, de degré au moins un pour $i\geq1$. Tout suffixe commençant à un indice strictement positif a une image de valuation négative. C’est vrai pour $a_k$ si $k\geq1$. En remontant, l’inverse d’un tel suffixe a une valuation positive, donc son addition à $\widehat a_i$ préserve le terme initial de cette série. Toutes les inversions sont licites.

Posons $d_k=\deg q_k$. On a $d_0=0$, tandis que $d_1$ est le degré strictement positif de $a_1$. Dès que $d_{k-1}>d_{k-2}$, le terme $a_kq_{k-1}$ domine en degré $q_{k-2}$. Par récurrence, les dénominateurs sont non nuls et

$$
d_k=\sum_{i=1}^k\deg a_i.
$$

Les $d_k$ croissent strictement vers l’infini. Pour $k\geq1$, posons $\Delta_k=\widehat C_k-\widehat C_{k-1}$. Les questions 2.3 et 3.1 donnent

$$
v(\Delta_k)=d_k+d_{k-1}.
$$

Tous les $\Delta_k$ sont donc de valuation positive et, à chaque exposant fixé, seul un nombre fini d’entre eux intervient. La somme suivante définit une série de Laurent formelle

$$
F=\widehat C_0+\sum_{k\geq1}\Delta_k.
$$

Dans le reste après le rang $k$, le premier terme est seul de valuation minimale. Ainsi

$$
\boxed{v(F-\widehat C_k)=d_{k+1}+d_k}.
$$

Cette quantité tend vers $+\infty$, ce qui prouve la convergence formelle.

### Q3.3

#### Solution

On part de $\alpha_0=F$ hors de $\varphi(K(x))$ et on pose $a_k=\psi(\alpha_k)$. Si $\alpha_k$ est hors de ce sous-corps, son reste après soustraction de $\widehat a_k$ est non nul et de valuation strictement positive. Son inverse $\alpha_{k+1}$ a donc une valuation négative. Il reste hors du sous-corps, sinon la relation

$$
\alpha_k=\widehat a_k+\frac{1}{\alpha_{k+1}}
$$

y ramènerait $\alpha_k$. Ainsi la construction se poursuit indéfiniment et, pour $i\geq1$, le terme initial de $\alpha_i$ est conservé par la troncature. On a **$\deg a_i=-v(\alpha_i)$, donc $\deg a_i\geq1$**.

En composant les relations précédentes, avec les matrices de Q2.1 appliquées à la colonne $(\alpha_{k+1},1)$, on obtient pour $k\geq0$

$$
\boxed{F=\frac{\alpha_{k+1}\widehat p_k+\widehat p_{k-1}}
{\alpha_{k+1}\widehat q_k+\widehat q_{k-1}}}.
$$

Dans le dénominateur $H_k$, le premier terme a pour valuation $-d_k-\deg a_{k+1}$, soit $-d_{k+1}$. Le second est nul si $k=0$, et de valuation $-d_{k-1}$ sinon. Par Q1.1, $v(H_k)=-d_{k+1}$. En réduisant au même dénominateur et en utilisant Q2.3,

$$
\widehat p_k-F\widehat q_k=\frac{(-1)^{k+1}}{H_k}.
$$

En divisant par $\widehat q_k$, il vient

$$
v(F-\widehat C_k)=d_{k+1}+d_k.
$$

Les degrés croissant vers l’infini, **les images des convergents tendent vers la série initiale $F$**.

### Q3.4

#### Solution

**1. Erreur d’un convergent.** Posons $\varepsilon_j=\widehat p_j-F\widehat q_j$. Le numérateur de la fraction obtenue en Q3.3 pour cette erreur est une constante non nulle, donc

$$
\boxed{v(\varepsilon_j)=d_{j+1}}.
$$

On a bien $d_{j+1}>d_j$, y compris pour $j=0$.

**2. Décomposition.** À partir du rang un, la matrice de colonnes $(q_{k-1},p_{k-1})$ et $(q_k,p_k)$ a pour déterminant $(-1)^{k-1}$. Son inverse a des coefficients polynomiaux, par la formule d’inversion en taille deux. Il existe donc un unique couple de polynômes $a,b$ tel que

$$
\begin{pmatrix}q\\p\end{pmatrix}
=\begin{pmatrix}q_{k-1}&q_k\\p_{k-1}&p_k\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
$$

**3. Dénominateur non proportionnel.** On suppose $p,q$ premiers entre eux, avec $\deg q$ dans $[d_{k-1},d_k[$. On exclut ici que $q$ soit proportionnel à $q_{k-1}$. Si $a=0$, alors $q=bq_k$ contredit $\deg q<d_k$. Si $b=0$, alors $a$ est un diviseur commun des deux polynômes. Leur coprimalité impose que $a$ soit une constante, ce qui rendrait $q$ proportionnel à $q_{k-1}$. Ainsi **$a$ et $b$ sont non nuls**.

Comme le degré de $q$ est strictement inférieur à celui de $bq_k$, les deux termes dominants se compensent. On obtient

$$
\deg a+d_{k-1}=\deg b+d_k.
$$

Or

$$
\widehat p-F\widehat q=\widehat a\,\varepsilon_{k-1}+\widehat b\,\varepsilon_k.
$$

Les valuations respectives sont $d_k-\deg a$ et $d_{k+1}-\deg b$. La seconde excède la première de $d_{k+1}-d_{k-1}$. Par Q1.1,

$$
\boxed{v(\widehat p-F\widehat q)=d_k-\deg a}.
$$

**4. Meilleure approximation.** Soient $p,q$ premiers entre eux avec $q\ne0$. Supposons $v(\widehat p-F\widehat q)>\deg q$. Choisissons $k\geq1$ tel que $\deg q$ appartienne à $[d_{k-1},d_k[$. Si $q$ n’est pas proportionnel à $q_{k-1}$, le point 3 donne

$$
v(\widehat p-F\widehat q)=d_{k-1}-\deg b.
$$

Cette valeur est au plus $\deg q$, ce qui contredit l’hypothèse. Écrivons donc $q=\lambda q_{k-1}$ avec $\lambda\in K^\times$. Alors

$$
\varphi(p-\lambda p_{k-1})=(\widehat p-F\widehat q)-\lambda\varepsilon_{k-1}.
$$

Les deux termes à droite ont une valuation strictement supérieure à $\deg q$. L’image d’un polynôme non nul ayant une valuation négative ou nulle, on a $p=\lambda p_{k-1}$. Finalement,

$$
\boxed{\frac pq=C_{k-1}}.
$$

### Q3.5

#### Solution

Soit $D$ unitaire, non carré, de degré pair $2m$ avec $m\geq1$. Notons $D_j$ le coefficient de $x^j$ dans $D$. Soit $S$ la racine formelle normalisée de $\widehat D$. La série $B=z^mS$ a pour terme constant $b_0=1$ et vérifie

$$
B^2=z^{2m}D(1/z).
$$

Au rang $i\geq1$ du carré, les deux termes faisant intervenir $b_i$ donnent $2b_i$. D’où

$$
b_i=\frac12\left(D_{2m-i}-\sum_{j=1}^{i-1}b_jb_{i-j}\right)
$$

pour les indices utiles, de $1$ à $m$. En effet, $b_i$ contribue au terme en $z^{i-m}$ de $S$. On note $A=\psi(S)$ la partie polynomiale ainsi obtenue.

$$
\boxed{A=\sum_{i=0}^{m}b_i x^{m-i}}.
$$

```text
fonction partie_racine(D)
    m ← degre(D) / 2
    b ← tableau de longueur m + 1
    b[0] ← 1
    A ← 1
    pour i de 1 à m
        somme ← 0
        pour j de 1 à i − 1
            somme ← somme + b[j] * b[i − j]
        b[i] ← (coefficient(D, 2*m − i) − somme) / 2
        A ← x * A + b[i]
    retourner A
```

La construction de Horner ne crée que des polynômes de degré au plus $m$. **Le degré maximal est $2m$ en incluant l’entrée, et $m$ pour les polynômes construits.**

### Q3.6

#### Solution

La racine $S$ est irrationnelle au sens formel. Supposons en effet $S=\varphi(U/V)$ avec $U,V$ premiers entre eux. L’injectivité de $\varphi$ donne $U^2=DV^2$. Tout facteur irréductible de $V$ diviserait $U$. Le dénominateur serait donc constant et $D$ serait un carré. On peut ainsi appliquer Q3.3 à $S$.

**1. Divisibilité.** On maintient la propriété $Q_k\mid D-P_k^2$ avec $P_k,Q_k$ polynomiaux et $Q_k$ non nul. Elle est vraie pour $P_0=0$ et $Q_0=1$. Le quotient euclidien $a'_k$ de $P_k+A$ par $Q_k$ est alors défini et

$$
P_{k+1}=a'_kQ_k-P_k.
$$

Ainsi $P_{k+1}$ est congru à $-P_k$ modulo $Q_k$. Le polynôme $D-P_{k+1}^2$ est divisible par $Q_k$ et non nul car $D$ n’est pas un carré. Le quotient exact

$$
Q_{k+1}=\frac{D-P_{k+1}^2}{Q_k}
$$

est donc un polynôme non nul qui divise $D-P_{k+1}^2$. **La propriété est héréditaire.**

**2. Quotient euclidien.** Décomposons $F=\varphi(\psi(F))+E$ avec $v(E)>0$. Écrivons la division $\psi(F)=UQ+R$ avec reste nul ou de degré strictement inférieur à celui de $Q$. Alors

$$
\frac F{\widehat Q}=\widehat U+\varphi(R/Q)+\frac E{\widehat Q}.
$$

Si $R\ne0$, le deuxième terme a pour valuation $\deg Q-\deg R$, strictement positive. Le dernier a pour valuation $v(E)+\deg Q$, strictement positive aussi. Par troncature, **$\psi(F/\widehat Q)$ est le quotient $U$**. Pour $F=\widehat P_k+S$, le dividende polynomial est $P_k+A$, d’où

$$
\boxed{a'_k=\psi\left(\frac{\widehat P_k+S}{\widehat Q_k}\right)}.
$$

**3. Identification.** Au rang zéro, $\alpha_0=S$. Supposons que $\alpha_k$ soit le quotient à l’intérieur de $\psi$ au point 2. On a $a_k=a'_k$, puis

$$
\alpha_k-\widehat a_k=\frac{S-\widehat P_{k+1}}{\widehat Q_k}.
$$

En inversant et en multipliant le numérateur et le dénominateur par $S+\widehat P_{k+1}$, on utilise $D-P_{k+1}^2=Q_kQ_{k+1}$ pour passer au rang suivant. Par récurrence, à tout rang,

$$
\boxed{\alpha_k=\frac{\widehat P_k+S}{\widehat Q_k}},
$$

$$
\boxed{a_k=a'_k}.
$$

## Partie 4 — Application aux intégrales pseudo-hyperelliptiques

On travaille sur $\mathbb R$ avec $h$ non nul. Le polynôme $D$ est unitaire, non carré, de degré $2m\geq4$. On distingue la racine réelle positive $s(x)=\sqrt{D(x)}$ sur l’intervalle d’intégration et la série formelle $S$ de Q3.5.

### Q4.1

#### Solution

Comme l’argument du logarithme est positif, on peut dériver l’identité et multiplier par $s(a+bs)$. En utilisant $2ss'=D'$, on obtient

$$
(a'-hb)s+Db'+\frac12D'b-ha=0.
$$

Si le coefficient de $s$ n’était pas identiquement nul, $s$ coïnciderait avec une fraction rationnelle sur un sous-intervalle de longueur positive. En élevant au carré et en chassant les dénominateurs, on obtiendrait une identité polynomiale, impossible par l’argument de Q3.6. On obtient donc les deux identités polynomiales suivantes.

$$
a'=hb,
$$

$$
Db'+\frac12D'b=ha.
$$

Or

$$
(a^2-Db^2)'=2aa'-2b\left(Db'+\frac12D'b\right).
$$

Après substitution, cette dérivée est nulle. Une constante nulle donnerait $D=(a/b)^2$ si $b$ était non nul, et sinon les deux polynômes seraient nuls, ce qui exclurait le logarithme. Ainsi, pour une constante réelle $\mu$ non nulle,

$$
\boxed{a^2-Db^2=\mu}.
$$

### Q4.2

#### Solution

Les deux identités différentielles et $h\ne0$ excluent que l’un des polynômes $a,b$ soit nul, car l’autre le serait alors aussi. Tout diviseur commun divise $\mu$, donc $a$ et $b$ sont premiers entre eux. Les termes dominants de $a^2$ et $Db^2$ se compensent. Par suite,

$$
\deg a=m+\deg b.
$$

Puisque $D$ est unitaire, les coefficients dominants coïncident au signe près. On choisit $\sigma\in\{-1,1\}$ pour que $u=\sigma a$ et $b$ aient le même coefficient dominant. Alors $\widehat u+S\widehat b$ a pour valuation $-\deg a$, les deux coefficients initiaux s’ajoutant sans s’annuler. Or

$$
(\widehat u-S\widehat b)(\widehat u+S\widehat b)=\mu.
$$

La valuation du premier facteur vaut donc $\deg a$ et dépasse strictement $\deg b$. Par Q3.4, **$\sigma a/b$ est un convergent de la fraction continue de $S$**.

### Q4.3

#### Solution

Dans ce calcul, on identifie les polynômes à leurs images par $\varphi$. Pour $k\geq1$, notons $(p,q)=(p_{k-1},q_{k-1})$ et $(r,t)=(p_{k-2},q_{k-2})$. Les formules de Q3.3 au rang $k-1$ et de Q3.6 donnent

$$
(P_k+S)(p-Sq)=Q_k(St-r).
$$

Comme $S$ est irrationnelle sur $K(x)$, l’identification des coefficients de $S$ puis des termes rationnels donne

$$
p-P_kq=Q_kt,
$$

$$
P_kp-Dq=-Q_kr.
$$

Multiplions la première égalité par $p$ et la seconde par $q$, puis additionnons. Il vient $p^2-Dq^2=Q_k(pt-qr)$. Le déterminant de Q2.3 vaut ici $(-1)^k$, y compris pour $k=1$ grâce à l’indice $-1$. Ainsi

$$
\boxed{p_{k-1}^2-Dq_{k-1}^2=(-1)^kQ_k}.
$$

**Supposons maintenant l’intégrale pseudo-hyperelliptique**, comme en Q4.1 et Q4.2. Il existe un indice $j$ tel que $\sigma a/b=p_j/q_j$. Les deux fractions sont irréductibles, l’une par Q4.2, l’autre par le déterminant de Q2.3. Leurs couples sont donc proportionnels par une constante non nulle. Par Q4.1, $p_j^2-Dq_j^2$ est constant non nul. On en déduit que **$Q_{j+1}$ est constant non nul**.

Soit $k\geq1$ tel que $Q_k$ soit une constante $c$. Le quotient euclidien de $P_k+A$ par $c$ vaut $(P_k+A)/c$. La récurrence de Q3.6 donne

$$
P_{k+1}=A,
$$

$$
Q_{k+1}=\frac{Q_1}{c},
$$

car $P_1=A$ et $Q_1=D-A^2$. Il s’ensuit que $\alpha_{k+1}=c\alpha_1$. Si $\alpha_{k+i}=\lambda\alpha_i$ pour un scalaire non nul, la linéarité de $\psi$ donne $a_{k+i}=\lambda a_i$. L’inversion du reste donne ensuite $\alpha_{k+i+1}=\lambda^{-1}\alpha_{i+1}$. Pour tout $i\geq1$,

$$
\boxed{a_{k+i}=c^{(-1)^{i-1}}a_i}.
$$

La fraction continue est donc **quasi-périodique dès l’indice $1$**.

### Q4.4

#### Solution

Les entrées sont $D$ et $h$. On calcule $A$ par Q3.5 puis on énumère les convergents à partir de $j=0$ par Q3.6 et Q2.1. Le point $x_0$ de l’intégrale est fixé. On procède comme suit.

```text
pour j de 0 à l’infini
    calculer a_j, P_{j+1}, Q_{j+1} puis p_j, q_j
    si degre(Q_{j+1}) = 0
        pour signe dans [1, −1]
            u ← signe * p_j
            w ← q_j
            si derivee(u) = h * w
                c ← u(x₀) + w(x₀) * racine(D(x₀))
                retourner (u / c, w / c)
```

En effet, le test sur $Q_{j+1}$ garantit que la norme $u^2-Dw^2$ est constante non nulle. En dérivant cette identité et en utilisant $u'=hw$, on obtient, après simplification par le polynôme non nul $w$,

$$
Dw'+\frac12D'w=hu.
$$

Ainsi $u+ws$ a pour dérivée $(h/s)(u+ws)$. La norme non nulle empêche $u+ws$ de s’annuler sur l’intervalle. Son signe est constant, donc sa division par sa valeur $c$ en $x_0$ fournit un argument positif valant $1$ à l’origine de l’intégrale. La dérivée et la valeur initiale établissent

$$
\boxed{\int_{x_0}^x\frac{h(t)}{s(t)}\,dt=\log\left(\frac{u(x)+w(x)s(x)}{c}\right)}.
$$

Si une solution existe, Q4.2 et l’irréductibilité des convergents assurent qu’un des couples essayés lui est proportionnel par un scalaire non nul. Il satisfait les deux tests. **L’algorithme renvoie alors les polynômes normalisés.** Si aucune solution n’existe, aucun test complet ne peut réussir et Q3.6 permet de poursuivre **indéfiniment**, conformément à la consigne.

## Bilan

Le déterminant de deux convergents consécutifs donne l’ordre exact de l’erreur formelle. Le lemme de meilleure approximation ramène ainsi la recherche de la primitive à une suite de couples polynomiaux. Le degré de $Q_{j+1}$ sélectionne les couples de norme constante, la dérivation vérifie le numérateur $h$ et la normalisation en $x_0$ fixe la constante d’intégration.
