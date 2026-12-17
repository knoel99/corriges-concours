# X M prime — Deuxième composition de mathématiques 1995 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Les trois parties du problème conduisent à un critère de Lyapunov pour le système différentiel $X'=MX$. La partie I construit une base des matrices symétriques complexes. La partie II s'en sert pour déterminer le spectre de l'endomorphisme $B\mapsto M^{\mathsf T}B+BM$. La partie III relie ce calcul à la décroissance d'une forme quadratique le long des solutions du système réel.

## Partie I

### Q1

#### Solution

Les coefficients situés sur la diagonale et au-dessus de celle-ci sont libres. Ils déterminent par symétrie tous les autres coefficients. On compte $N$ coefficients diagonaux et $\binom N2$ coefficients strictement au-dessus de la diagonale, d'où

$$
\boxed{\dim_{\mathbb C} E=\frac{N(N+1)}2}
$$

### Q2

#### Solution

**a)** Pour $i\le j$, on a $B_{ij}=v_iv_j^{\mathsf T}+v_jv_i^{\mathsf T}$. L'orthonormalité donne $v_r^{\mathsf T}\overline{v_k}=\delta_{rk}$. Il s'ensuit que

$$
\boxed{B_{ij}\overline{v_k}=\delta_{jk}v_i+\delta_{ik}v_j}
$$

En particulier, $B_{ii}\overline{v_i}=2v_i$.

**b)** Les $B_{ij}$ sont symétriques. Si $C=\sum_{i\le j}c_{ij}B_{ij}$, la composante de $C\overline{v_k}$ sur $v_\ell$, pour $k<\ell$, vaut $c_{k\ell}$ d'après **a)**. Pour $\ell=k$, elle vaut $2c_{kk}$. Ainsi, si $C=0$, tous les $c_{ij}$ sont nuls. La famille est libre et compte $\dim_{\mathbb C} E$ éléments, donc **elle forme une base de $E$**.

## Partie II

### Q3

#### Solution

Dans la base $(v_1,\ldots,v_N)$, la colonne $i$ de la matrice de $M^{\mathsf T}$ contient les coefficients $\mu_{ij}$ aux lignes $j$. Comme $\mu_{ij}=0$ pour $j<i$, la matrice est triangulaire inférieure. Enfin, le déterminant est invariant par transposition, d'où $\chi_{M^{\mathsf T}}=\chi_M$. **Les $\mu_{ii}$ sont donc les valeurs propres de $M$ comptées avec leurs multiplicités algébriques.** On les note $\lambda_i=\mu_{ii}$.

### Q4

#### Solution

Notons $\widehat M(B)=M^{\mathsf T}B+BM$. D'après la Q2a, la composante de $M^{\mathsf T}B_{ij}\overline{v_k}$ sur $v_\ell$ vaut $\delta_{jk}\mu_{i\ell}+\delta_{ik}\mu_{j\ell}$. Pour le terme $B_{ij}M\overline{v_k}$, on utilise

$$
\begin{aligned}
v_r^{\mathsf T}M\overline{v_k} &= (M^{\mathsf T}v_r)^{\mathsf T}\overline{v_k} \\
&= \mu_{rk}
\end{aligned}
$$

Ainsi, $B_{ij}M\overline{v_k}=\mu_{jk}v_i+\mu_{ik}v_j$. La composante demandée est donc

$$
\boxed{X_{ijk\ell}=\delta_{jk}\mu_{i\ell}+\delta_{ik}\mu_{j\ell}+\delta_{i\ell}\mu_{jk}+\delta_{j\ell}\mu_{ik}}
$$

### Q5

#### Solution

**a)** La matrice $\widehat M(B_{ij})$ est symétrique, car les deux termes de sa définition s'échangent par transposition. Elle a donc une décomposition unique

$$
\widehat M(B_{ij})=\sum_{k\le \ell}\alpha_{ijk\ell}B_{k\ell}
$$

En appliquant le calcul de composantes de la Q2b à cette décomposition, on obtient, pour tout $k\le\ell$,

$$
\boxed{\alpha_{ijk\ell}=\frac{X_{ijk\ell}}{1+\delta_{k\ell}}}
$$

**b)** On prolonge la notation par $B_{rs}=B_{sr}$ si $r>s$. En développant $M^{\mathsf T}v_i$ et $M^{\mathsf T}v_j$ dans les produits qui définissent $\widehat M(B_{ij})$, on obtient

$$
\widehat M(B_{ij})=\sum_{r=i}^N\mu_{ir}B_{rj}+\sum_{r=j}^N\mu_{jr}B_{ir}
$$

Dans la première somme, l'indice $i$ est remplacé par $r\ge i$. Dans la seconde, $j$ est remplacé par $r\ge j$. Remettre les indices dans l'ordre croissant conserve leur somme. Le seul terme de somme d'indices $i+j$ est donc $B_{ij}$, qui reçoit les contributions $r=i$ et $r=j$ des deux sommes, y compris si $i=j$. Ainsi, **si $\alpha_{ijk\ell}\ne0$, alors $k+\ell>i+j$ ou $(k,\ell)=(i,j)$**. Le coefficient diagonal est

$$
\boxed{\alpha_{ijij}=\mu_{ii}+\mu_{jj}}
$$

### Q6

#### Solution

**a)** Soit $\mathcal I$ l'ensemble des couples $(i,j)$ tels que $1\le i\le j\le N$. On ordonne $\mathcal I$ par ordre lexicographique des couples $(i+j,i)$. Cet ordre est total, car la somme et le premier indice déterminent le second. Si $(i,j)>(k,\ell)$, alors $k+\ell\le i+j$ et les deux couples sont distincts. D'après la Q5b, **on a $\alpha_{ijk\ell}=0$**.

**b)** Dans la base $(B_{ij})$ ainsi ordonnée, $\widehat M$ a une matrice triangulaire inférieure. Sa diagonale est donnée par la Q5b. Le polynôme caractéristique est

$$
\boxed{\chi_{\widehat M}(T)=\prod_{(i,j)\in\mathcal I}(T-\lambda_i-\lambda_j)}
$$

**Les valeurs propres de $\widehat M$ sont les $\lambda_i+\lambda_j$ pour $(i,j)\in\mathcal I$**, avec les multiplicités données par ce produit.

## Partie III

### Q7

#### Solution

On suppose désormais $M$ réelle et on écrit $X(t)=X(M,a,t)$. Pour $B\in E_0$, on a $Q_B(x)=x^{\mathsf T}Bx$. Comme $X'=MX$, la règle du produit donne

$$
\begin{aligned}
\frac{d}{dt}Q_B(X(t)) &= X'(t)^{\mathsf T}BX(t)+X(t)^{\mathsf T}BX'(t) \\
&= X(t)^{\mathsf T}(M^{\mathsf T}B+BM)X(t)
\end{aligned}
$$

Par conséquent,

$$
\boxed{\frac{d}{dt}Q_B(X(t))=Q_{\widehat M(B)}(X(t))}
$$

### Q8

#### Solution

**a)** On se place sous l'hypothèse spectrale de la question et on suppose $\widehat M(B)$ définie négative. Pour $a\ne0$, posons $f(t)=Q_B(X(M,a,t))$. Par la Q7, $f'(t)\le0$ pour tout $t\ge0$ et $f'(0)<0$. La convergence admise de $X(M,a,t)$ vers $0$ entraîne celle de $f$ vers $0$. La décroissance de $f$ donne donc $f(t)\ge0$ pour tout $t\ge0$. Comme $f'(0)<0$, il existe $s>0$ tel que

$$
f(s)<f(0)
$$

Ainsi $Q_B(a)=f(0)>0$ pour tout $a\ne0$, et **$B$ est définie positive**.

**b)** Toutes les valeurs propres de $\widehat M$ données à la Q6 ont une partie réelle strictement négative. L'endomorphisme est donc inversible sur $E$. Il existe un unique $B\in E$ tel que $\widehat M(B)=-I_N$. Comme $M$ et $-I_N$ sont réelles, $\overline B$ vérifie la même équation, et l'unicité donne $\overline B=B$. On a donc $B\in E_0$. Comme $-I_N$ est définie négative, **la solution $B$ est définie positive** par **a)**.

### Q9

#### Solution

**a)** Soit $B\in E_0$ définie positive telle que $\widehat M(B)$ soit définie négative. Sur la sphère unité réelle, le quotient $-Q_{\widehat M(B)}(x)/Q_B(x)$ est continu et strictement positif. Par compacité, il atteint un minimum $k>0$. Les deux formes quadratiques sont homogènes de degré deux. L'inégalité obtenue sur la sphère vaut donc pour tout $x\ne0$, et elle reste vraie en $0$.

$$
\boxed{kQ_B(x)\le -Q_{\widehat M(B)}(x)}
$$

**b)** Pour $a\in\mathbb R^N$, on pose $f(t)=Q_B(X(M,a,t))$. Par la Q7 et **a)**, $f'(t)\le-kf(t)$. Ainsi, $t\mapsto e^{kt}f(t)$ est décroissante sur $[0,+\infty[$. Par ailleurs, le minimum $m$ de $Q_B$ sur la sphère unité est strictement positif. Par homogénéité, $m\|x\|^2\le Q_B(x)$ pour tout $x$. Il en résulte, pour $t\ge0$,

$$
\|X(M,a,t)\|^2\le \frac{Q_B(a)}{m}e^{-kt}
$$

La borne tend vers $0$, donc **$X(M,a,t)$ tend vers $0$ lorsque $t\to+\infty$**.

**c)** Soit $\lambda$ une valeur propre complexe de $M$ et soit $z\ne0$ un vecteur propre associé. La fonction $t\mapsto e^{\lambda t}z$ vérifie le système sur $\mathbb C^N$. Comme $M$ est réelle, ses parties réelle et imaginaire vérifient le système réel, de données initiales respectives $\operatorname{Re}z$ et $\operatorname{Im}z$. Par unicité et **b)**, elles tendent toutes deux vers $0$. Or

$$
\|e^{\lambda t}z\|=e^{(\operatorname{Re}\lambda)t}\|z\|
$$

Comme $\|z\|>0$, cette norme tend vers $0$ seulement si $\operatorname{Re}\lambda<0$. **Toutes les valeurs propres de $M$ ont donc une partie réelle strictement négative.**

### Q10

#### Solution

Prenons $B=I_2$, définie positive, et

$$
M=\begin{pmatrix}-1&3\\0&-1\end{pmatrix}
$$

La matrice $M$ est triangulaire et sa seule valeur propre est $-1$. Pour $B=I_2$, on calcule

$$
\widehat M(B)=\begin{pmatrix}-2&3\\3&-2\end{pmatrix}
$$

Pour $u=(1,1)^{\mathsf T}$, on obtient $Q_{\widehat M(B)}(u)=2$. Ainsi **$\widehat M(B)$ n'est pas définie négative pour ce choix de $B$**.

## Bilan

Le spectre de $\widehat M$ se compose des sommes $\lambda_i+\lambda_j$ avec $i\le j$. Pour une matrice réelle $M$, les valeurs propres ont toutes une partie réelle strictement négative si et seulement s'il existe $B\in E_0$ définie positive telle que $\widehat M(B)$ soit définie négative. Sous cette condition spectrale, l'équation $\widehat M(B)=-I_N$ fournit un tel $B$. La Q10 montre que le choix de $B$ intervient dans le signe de $\widehat M(B)$.
