# X P prime — Deuxième composition de mathématiques 1995 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La partie I construit une base de l’espace des matrices symétriques complexes. La partie II étudie les valeurs propres de l’endomorphisme $\widehat M$ de cet espace. La partie III caractérise les matrices réelles dont le spectre est dans le demi-plan de partie réelle strictement négative, à l’aide de formes quadratiques le long des solutions de $X'=MX$.

On écrit $A^{\mathsf T}$ pour la transposée et $\overline A$ pour la conjugaison coefficient par coefficient. Comme dans l’énoncé, $E$ désigne l’espace des matrices symétriques complexes et $E_0$ celui des matrices symétriques réelles.

## Partie I

### Q1

#### Solution

Une matrice symétrique est déterminée par ses $N$ coefficients diagonaux et ses $N(N-1)/2$ coefficients strictement au-dessus de la diagonale. Ces coefficients peuvent être choisis librement dans $\mathbb C$. Ainsi,

$$\boxed{\dim_{\mathbb C}E=\frac{N(N+1)}2}$$

### Q2

#### Solution

**a)** Par orthonormalité, le produit scalaire $(v_k\mid v_j)$ vaut $\delta_{jk}$. En appliquant $B_{ij}=v_iv_j^{\mathsf T}+v_jv_i^{\mathsf T}$ à $\overline{v_k}$, on trouve

$$\boxed{B_{ij}\overline{v_k}=\delta_{jk}v_i+\delta_{ik}v_j}$$

**b)** Les $B_{ij}$ sont symétriques. Supposons que $\sum_{i\le j}c_{ij}B_{ij}=0$. On applique cette relation à $\overline{v_j}$. Pour $i<j$, la composante suivant $v_i$ donne $c_{ij}=0$.

La composante suivant $v_j$ donne $2c_{jj}=0$. La famille est donc libre. Elle compte $N(N+1)/2$ matrices et **forme une base de $E$**.

**c)** Pour des vecteurs colonnes $u,w$, on a $\operatorname{tr}(uw^{\mathsf T})=w^{\mathsf T}u$. Par orthonormalité, le produit du premier terme de $\overline{B_{ij}}$ par le premier terme de $B_{kl}$ a pour trace $\delta_{jk}\delta_{il}$.

En échangeant $k$ et $l$, on trouve la deuxième contribution $\delta_{jl}\delta_{ik}$. Les deux autres contributions s’obtiennent par échange de $i$ et $j$. Ainsi,

$$\boxed{\operatorname{tr}(\overline{B_{ij}}B_{kl})=2(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})}$$

Pour $i\le j$ et $k\le l$, cette trace vaut $4$ si les quatre indices coïncident. Elle vaut $2$ si les couples coïncident avec $i<j$. Elle est nulle dans les autres cas.

## Partie II

### Q3

#### Solution

Comme $M$ et $M^{\mathsf T}$ ont le même polynôme caractéristique, il existe des vecteurs non nuls $x,y$ tels que $M^{\mathsf T}x=\lambda x$ et $M^{\mathsf T}y=\lambda' y$. Posons

$$D=xy^{\mathsf T}+yx^{\mathsf T}$$

La matrice $D$ est symétrique. Si $D$ était nulle, un indice $r$ tel que $x_r\ne 0$ donnerait $2x_ry_r=0$ sur la diagonale. On aurait $y_r=0$.

La nullité de la ligne $r$ donnerait alors $x_ry_s=0$ pour tout $s$. Cela contredit $y\ne 0$.

En transposant les équations propres, on obtient $x^{\mathsf T}M=\lambda x^{\mathsf T}$ et $y^{\mathsf T}M=\lambda' y^{\mathsf T}$.

La multiplication de $xy^{\mathsf T}$ par $M^{\mathsf T}$ à gauche donne le facteur $\lambda$. La multiplication par $M$ à droite donne le facteur $\lambda'$. Le produit $yx^{\mathsf T}$ donne les mêmes facteurs dans l’ordre inverse. Ainsi,

$$\widehat M(D)=(\lambda+\lambda')D$$

Ainsi, **$\lambda+\lambda'$ est une valeur propre de $\widehat M$**.

### Q4

#### Solution

En dimension deux, la définition dans la base canonique donne

$$\boxed{B_{11}=\begin{pmatrix}2&0\\0&0\end{pmatrix}}$$

$$\boxed{B_{12}=\begin{pmatrix}0&1\\1&0\end{pmatrix}}$$

$$\boxed{B_{22}=\begin{pmatrix}0&0\\0&2\end{pmatrix}}$$

### Q5

#### Solution

**a)** Notons $\mathcal B=(B_{11},B_{12},B_{22})$ et écrivons

$$M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$

Les produits matriciels donnent

$$\widehat M(B_{11})=2aB_{11}+2bB_{12}$$

$$\widehat M(B_{12})=cB_{11}+(a+d)B_{12}+bB_{22}$$

$$\widehat M(B_{22})=2cB_{12}+2dB_{22}$$

On lit donc les colonnes de la matrice cherchée.

$$\boxed{\operatorname{Mat}_{\mathcal B}(\widehat M)=\begin{pmatrix}2a&c&0\\2b&a+d&2c\\0&b&2d\end{pmatrix}}$$

**b)** Avec la convention $\chi_A(T)=\det(TI-A)$, le développement suivant la première ligne donne

$$\chi_{\widehat M}(T)=(T-2a)(T-a-d)(T-2d)-2bc(T-2a)-2bc(T-2d)$$

Les deux derniers termes se regroupent en $-4bc(T-a-d)$. Le facteur restant se reconnaît à partir de $\chi_M(s)=(s-a)(s-d)-bc$.

$$\chi_{\widehat M}(T)=4(T-a-d)\chi_M(T/2)$$

Comme $a+d=\lambda_1+\lambda_2$, on en déduit

$$\boxed{\chi_{\widehat M}(T)=(T-2\lambda_1)(T-\lambda_1-\lambda_2)(T-2\lambda_2)}$$

Les valeurs propres sont donc les sommes $\lambda_i+\lambda_j$ pour $1\le i\le j\le 2$, avec les multiplicités données par cette factorisation.

## Partie III

### Q6

#### Solution

Pour $B\in E_0$, on a $Q_B(x)=x^{\mathsf T}Bx$. En notant $X(t)=X(M,a,t)$, la règle du produit donne

$$\frac{\mathrm d}{\mathrm dt}Q_B(X(t))=X'(t)^{\mathsf T}BX(t)+X(t)^{\mathsf T}BX'(t)$$

Puisque $X'=MX$, le membre de droite vaut $X(t)^{\mathsf T}(M^{\mathsf T}B+BM)X(t)$. Ainsi,

$$\boxed{\frac{\mathrm d}{\mathrm dt}Q_B(X(M,a,t))=Q_{\widehat M(B)}(X(M,a,t))}$$

### Q7

#### Solution

**a)** Supposons $\widehat M(B)$ définie négative et fixons $a\ne 0$. D’après Q6, la fonction $f(t)=Q_B(X(M,a,t))$ est décroissante au sens large. Sa dérivée en $0$ est $Q_{\widehat M(B)}(a)$, strictement négative.

Par la convergence admise dans l’énoncé, $f(t)$ tend vers zéro. La décroissance donne $f(t)\ge 0$ pour tout $t\ge 0$.

Pour un $t>0$ assez petit, $f(0)>f(t)$, d’où $Q_B(a)>0$. Ainsi, **$B$ est définie positive**.

**b)** Pour $N\ge 2$, d’après Q5b et son extension admise pour $N>2$, toutes les valeurs propres de $\widehat M$ sont des sommes de deux valeurs propres de $M$. Leur partie réelle est strictement négative.

Pour $N=1$, si $M=(m)$, l’endomorphisme $\widehat M$ est la multiplication par le scalaire non nul $2m$. Ainsi, $\widehat M$ est injectif sur $E$ dans tous les cas.

Puisque $M$ est réelle, $\widehat M$ envoie $E_0$ dans $E_0$. Sa restriction à $E_0$ est injective, donc bijective en dimension finie. Il existe un unique $B\in E_0$ tel que

$$\boxed{\widehat M(B)=-I_N}$$

Comme $-I_N$ est définie négative, Q7a montre que cette matrice $B$ est définie positive.

### Q8

#### Solution

**a)** Sur la sphère unité réelle $S$, la fonction $x\mapsto -Q_{\widehat M(B)}(x)/Q_B(x)$ est continue et strictement positive. Par compacité, elle atteint un minimum $k>0$. Par homogénéité de degré deux, l’inégalité obtenue sur $S$ s’étend à tout vecteur non nul, et elle vaut aussi en $0$. On a donc, pour tout $x\in\mathbb R^N$,

$$\boxed{kQ_B(x)\le -Q_{\widehat M(B)}(x)}$$

**b)** Pour $f(t)=Q_B(X(M,a,t))$, Q6 et Q8a donnent $f'(t)+kf(t)\le 0$. La dérivée de $e^{kt}f(t)$ est donc négative ou nulle et, pour $t\ge 0$,

$$f(t)\le e^{-kt}Q_B(a)$$

Le minimum $m$ de $Q_B$ sur $S$ est strictement positif. Par homogénéité, $Q_B(x)\ge m\|x\|^2$ pour tout $x$ réel. Il vient

$$\|X(M,a,t)\|^2\le \frac{Q_B(a)}{m}e^{-kt}$$

Ainsi, **$X(M,a,t)$ tend vers $0$ quand $t$ tend vers $+\infty$**, pour tout $a$ réel.

**c)** Soit $\lambda$ une valeur propre de $M$ dans $\mathbb C$, et soit $z\ne 0$ un vecteur propre associé. La fonction $Z(t)=e^{\lambda t}z$ vérifie $Z'=MZ$.

Puisque $M$ est réelle, les parties réelle et imaginaire de $Z$ sont, par unicité, les solutions réelles d’états initiaux respectifs $\operatorname{Re}z$ et $\operatorname{Im}z$. Elles tendent vers $0$ d’après Q8b, donc $Z(t)$ aussi. Or

$$\|Z(t)\|=e^{t\operatorname{Re}\lambda}\|z\|$$

Comme $\|z\|>0$, cette limite impose **$\operatorname{Re}\lambda<0$** pour toute valeur propre de $M$.

### Q9

#### Solution

Prenons

$$M=\begin{pmatrix}-1&3\\0&-1\end{pmatrix}$$

$$B=I_2$$

La matrice $M$ est triangulaire et a pour seule valeur propre $-1$. La matrice $B$ est définie positive. Ici,

$$\widehat M(B)=\begin{pmatrix}-2&3\\3&-2\end{pmatrix}$$

Le vecteur $u=(1,1)^{\mathsf T}$ donne $Q_{\widehat M(B)}(u)=2$. Cette valeur positive montre que **$\widehat M(B)$ n’est pas définie négative**.

## Bilan

Pour une matrice réelle $M$, les valeurs propres sont toutes de partie réelle strictement négative si et seulement s’il existe une matrice symétrique réelle $B$ définie positive telle que $\widehat M(B)$ soit définie négative.

La Q7 fournit un tel $B$ en résolvant $\widehat M(B)=-I_N$. La Q8 établit la réciproque par décroissance exponentielle de $Q_B(X(t))$. La Q9 montre que le choix de $B$ compte.
