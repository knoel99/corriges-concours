# HEC Option générale — Mathématiques I 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0c678872da531838438185ac0ad273f0d6f9873b#diff-a975adb067a6388bd80b3559ab6bf26a67fd6683ddd4b63b529ecddaa8bb20dd) |

## Présentation du sujet

Pour $N\ge 1$, on considère sur $E=\mathbb R_N[X]$ l’application
$$f(U)=XU-\frac{X^2-1}{N}U'.$$
La partie I détermine une base propre de $f$ et les limites des puissances paires et impaires de sa matrice. Dans la partie II, cette même matrice décrit l’évolution du nombre de boules rouges d’une urne.

## Partie I

**1. Étude de l’application $f$**

### Q1
#### Solution

**I.1(a).** On a $f(1)=X$. Pour $1\le j\le N$, la dérivation du monôme donne
$$\boxed{f(X^j)=\frac{N-j}{N}X^{j+1}+\frac jN X^{j-1}}$$
En particulier, $f(X^N)=X^{N-1}$.

### Q2
#### Solution

**I.1(b).** L’application est linéaire par linéarité de la dérivation et de la multiplication par un polynôme fixé. Pour $j<N$, l’image de $X^j$ est de degré au plus $j+1\le N$. Pour $j=N$, le terme de degré $N+1$ disparaît. Les images de tous les éléments de la base canonique appartiennent donc à $E$ : **$f$ est un endomorphisme de $E$.**

### Q3
#### Solution

**I.1(c).** En indexant lignes et colonnes de $0$ à $N$, la colonne $j$ est formée des coefficients de $f(X^j)$. Ainsi,
$$\boxed{M_{i,j}=\frac jN\mathbf 1_{\{i=j-1\}}+\frac{N-j}{N}\mathbf 1_{\{i=j+1\}}}$$
La surdiagonale de $NM$ se lit $1,2,\ldots,N$ et sa sous-diagonale $N,N-1,\ldots,1$ ; tous ses autres coefficients sont nuls.

**2. Recherche d’une base de polynômes propres pour $f$**

### Q4
#### Solution

**I.2(a).** Soit $B$ un polynôme propre, de degré $d$ et de coefficient dominant $c\ne 0$. Le coefficient de $X^{d+1}$ dans $f(B)$ vaut $c(1-d/N)$. Il est nul dans $\lambda B$. L’égalité $f(B)=\lambda B$ impose donc $\boxed{\deg B=N}$.

### Q5
#### Solution

**I.2(b).** L’équation propre s’écrit
$$(X^2-1)B'=N(X-\lambda)B.$$
En $-1$ et en $1$, elle donne respectivement $(1+\lambda)B(-1)=0$ et $(1-\lambda)B(1)=0$.

Si $-1$ est racine d’ordre $k$, écrivons $B=(X+1)^kA$ avec $A(-1)\ne 0$. Après simplification par $(X+1)^k$, il vient
$$(X-1)\bigl(kA+(X+1)A'\bigr)=N(X-\lambda)A.$$
En $-1$, on obtient $2k=N(1+\lambda)$ (car $A(-1)\ne 0$). Ainsi, **pour $\lambda=1$**, $-1$ est racine et $k=N$. Puisque $\deg B=N$, $A$ est constant non nul.

De même, pour une racine $1$ d’ordre $h$, l’écriture $B=(X-1)^h C$ conduit à
$$(X+1)\bigl(hC+(X-1)C'\bigr)=N(X-\lambda)C.$$
Comme $C(1)\ne 0$, on obtient $2h=N(1-\lambda)$. Ainsi, **pour $\lambda=-1$**, $1$ est racine de multiplicité $N$. Les formes obtenues sont donc $c(X+1)^N$ pour $\lambda=1$ et $c(X-1)^N$ pour $\lambda=-1$, avec $c\ne 0$.

### Q6
#### Solution

**I.2(c).** Si $\lambda\notin\{-1,1\}$, les deux évaluations précédentes imposent $B(1)=B(-1)=0$. Les multiplicités $h$ en $1$ et $k$ en $-1$ vérifient
$$\begin{aligned}
2h&=N(1-\lambda),\\
2k&=N(1+\lambda).
\end{aligned}$$
En additionnant, on trouve $h+k=N$. Les deux racines rendent donc compte du degré entier de $B$ ; le facteur restant est constant. Ainsi
$$\boxed{\lambda=\frac{2k}{N}-1}$$
$$\boxed{B(X)=c(X-1)^{N-k}(X+1)^k}$$
où $1\le k\le N-1$ et $c\ne 0$.

### Q7
#### Solution

**I.2(d).** Réciproquement, pour tout $k$ de $0$ à $N$, posons $B_k=(X-1)^{N-k}(X+1)^k$. La dérivation du produit donne
$$\begin{aligned}
(X^2-1)B_k'&=\bigl((N-k)(X+1)+k(X-1)\bigr)B_k\\
&=(NX+N-2k)B_k.
\end{aligned}$$
Il s’ensuit que $f(B_k)=\lambda_k B_k$, où $\lambda_k=2k/N-1$. Ces $N+1$ valeurs propres sont distinctes. Les $B_k$ sont donc linéairement indépendants et leur nombre est $\dim E$. **L’endomorphisme $f$ est diagonalisable.**

### Q8
#### Solution

**I.2(e).** D’après I.2(d), $\mathcal B'=(B_0,\ldots,B_N)$ est une base de $E$. Dans cette base ordonnée, la colonne $k$ de la matrice de $f$ a pour seul coefficient éventuellement non nul $\lambda_k$ à la ligne $k$. Ainsi
$$\boxed{M'=\operatorname{diag}(\lambda_0,\ldots,\lambda_N),\qquad \lambda_k=\frac{2k}{N}-1}$$

**3. Calcul des limites des suites $(M^{2n})$ et $(M^{2n+1})$**

### Q9
#### Solution

**I.3(a).** Le binôme de Newton appliqué à $B_0=(X-1)^N$ et à $B_N=(X+1)^N$ donne, pour $0\le i\le N$,
$$\boxed{(p_{i,0},p_{i,N})=\binom Ni\bigl((-1)^{N-i},1\bigr)}$$
Dans $X^j=\sum_{i=0}^N q_{i,j}B_i(X)$, seul $B_0$ ne s’annule pas en $-1$, où il vaut $(-2)^N$. Seul $B_N$ ne s’annule pas en $1$, où il vaut $2^N$. Les évaluations donnent donc, pour $0\le j\le N$,
$$\boxed{(q_{0,j},q_{N,j})=\frac{1}{2^N}\bigl((-1)^{N+j},1\bigr)}$$

### Q10
#### Solution

**I.3(b).** Les colonnes de $P$ sont les coordonnées des $B_j$ dans la base canonique $\mathcal B$, donc $P=(p_{i,j})$. Les colonnes de $Q=P^{-1}$ sont les coordonnées des $X^j$ dans $\mathcal B'$, donc $Q=(q_{i,j})$. On connaît ainsi **les colonnes $0$ et $N$ de $P$ et les lignes $0$ et $N$ de $Q$**, données en I.3(a).

### Q11
#### Solution

**I.3(c).** La formule de changement de base donne
$$\boxed{M=PM'Q}$$
Ainsi $M^m=P(M')^mQ$. Pour $0<k<N$, on a $|\lambda_k|<1$, tandis que $\lambda_0=-1$ et $\lambda_N=1$. Pour $\varepsilon\in\{0,1\}$, le passage à la limite donne donc
$$\lim_{n\to\infty}(M^{2n+\varepsilon})_{i,j}
=(-1)^\varepsilon p_{i,0}q_{0,j}+p_{i,N}q_{N,j}.$$
En utilisant I.3(a), on obtient les deux matrices limites par leurs coefficients :
$$\boxed{\lim_{n\to\infty}(M^{2n})_{i,j}=\frac{\binom Ni}{2^N}\bigl(1+(-1)^{i+j}\bigr)}$$
$$\boxed{\lim_{n\to\infty}(M^{2n+1})_{i,j}=\frac{\binom Ni}{2^N}\bigl(1-(-1)^{i+j}\bigr)}$$

## Partie II

On suppose $N>3$. Initialement, l’urne contient $r$ boules rouges et $N-r$ boules blanches.

**1. Relation de récurrence pour $p(n,k)$**

### Q12
#### Solution

**II.1.** Depuis l’état $j$, le nombre de boules rouges passe à $j+1$ avec probabilité $(N-j)/N$ et à $j-1$ avec probabilité $j/N$. Pour arriver en $k$, il faut donc venir de $k-1$ par un tirage blanc ou de $k+1$ par un tirage rouge. La formule des probabilités totales donne, pour $n\ge 1$,
$$\boxed{Np(n,k)=(N-k+1)p(n-1,k-1)+(k+1)p(n-1,k+1)}$$
C’est la relation (1), avec $p(n,-1)=0$ et $p(n,k)=0$ pour $k>N$. Pour $k=N+1$, le coefficient de $p(n-1,N)$ est nul ; au-delà, les deux termes sont nuls.

**2. Calcul de l’espérance et de la variance à l’aide de polynômes**

### Q13
#### Solution

**II.2(a).** Le coefficient de $X^k$ dans $\sum_{j=0}^N p(n-1,j)f(X^j)$ vient de $j=k-1$ (coefficient $\frac{N-k+1}{N}$, d’après I.1(a)) et de $j=k+1$ (coefficient $\frac{k+1}{N}$) : c’est le membre de droite de (1) divisé par $N$, donc $p(n,k)$. Par linéarité de $f$,
$$\boxed{F_n=f(F_{n-1})}$$
C’est la relation (2), avec $F_0=X^r$.

### Q14
#### Solution

**II.2(b).** On a $F_n(1)=1$ et
$$F_n'(1)=\sum_{k=0}^N k\,p(n,k)=\mathbb E(X_n).$$
Posons $m_n=\mathbb E(X_n)$ et $\alpha=1-2/N$. En dérivant (2), il vient
$$F_n'=F_{n-1}+\alpha X F_{n-1}'-\frac{X^2-1}{N}F_{n-1}''.$$
L’évaluation en $1$ donne $m_n=1+\alpha m_{n-1}$. Cette récurrence a pour point fixe $N/2$ et $m_0=r$. En posant $d=r-N/2$, on obtient
$$\boxed{\mathbb E(X_n)=\frac N2+d\alpha^n}$$
Comme $|\alpha|<1$, **l’espérance tend vers $N/2$.**

### Q15
#### Solution

**II.2(c).** Posons $s_n=F_n''(1)$. Par dérivation,
$$\begin{aligned}
s_n&=\sum_{k=0}^N k(k-1)p(n,k)\\
&=\mathbb E(X_n^2)-m_n.
\end{aligned}$$
Pour $\beta=1-4/N$, une seconde dérivation de (2) donne
$$F_n''=(2-2/N)F_{n-1}'+\beta X F_{n-1}''-\frac{X^2-1}{N}F_{n-1}'''.$$
Ainsi $s_n=(2-2/N)m_{n-1}+\beta s_{n-1}$. Or $a_n=s_n-(N-1)m_n$. En utilisant la récurrence de $m_n$ et l’identité $2-2/N=(N-1)(\alpha-\beta)$, on obtient
$$\boxed{a_n=\beta a_{n-1}-(N-1)}$$
La valeur initiale est $a_0=r^2-Nr$ et le point fixe est $-N(N-1)/4$. Il vient
$$a_n=-\frac{N(N-1)}4+\left(d^2-\frac N4\right)\beta^n.$$
Enfin, $V(X_n)=a_n+N^2/4-(m_n-N/2)^2$, d’où, pour $n\ge 1$,
$$\boxed{V(X_n)=\frac N4+\left(d^2-\frac N4\right)\beta^n-d^2\alpha^{2n}}$$
On a $V(X_0)=0$. Comme $|\alpha|<1$ et $|\beta|<1$, **la variance tend vers $N/4$.**

**3. Calcul de l’espérance et de la variance à l’aide de matrices**

### Q16
#### Solution

**II.3(a).** D’après I.1(c), la composante $k$ de $MU_{n-1}$ est
$$(MU_{n-1})_k=\frac{N-k+1}{N}p(n-1,k-1)+\frac{k+1}{N}p(n-1,k+1).$$
Elle vaut $p(n,k)$ d’après (1). Ainsi $\boxed{U_n=MU_{n-1}}$. En notant $e_r$ le vecteur unité d’indice $r$, on a $U_0=e_r$, donc $U_n=M^ne_r$.

### Q17
#### Solution

**II.3(b).** Le calcul du coefficient $j$ donne
$$\begin{aligned}
(K_1M)_j&=\frac{j(j-1)+(N-j)(j+1)}{N}\\
&=1+\alpha j.
\end{aligned}$$
Ainsi $\boxed{K_1M=\alpha K_1+J}$. Par définition de l’espérance, $K_1U_n=m_n$, tandis que $JU_n=1$. En multipliant l’identité encadrée par $U_{n-1}$ à droite, on retrouve **$m_n=1+\alpha m_{n-1}$**.

### Q18
#### Solution

**II.3(c).** De même,
$$\begin{aligned}
(K_2M)_j&=\frac{j(j-1)^2+(N-j)(j+1)^2}{N}\\
&=\beta j^2+2j+1.
\end{aligned}$$
En retranchant $N K_1M$ de $K_2M$, on en déduit
$$\boxed{(K_2-NK_1)M=\beta(K_2-NK_1)-(N-1)J}$$
Le produit $(K_2-NK_1)U_n$ vaut $\mathbb E(X_n^2)-N\mathbb E(X_n)$, soit $a_n$. La multiplication par $U_{n-1}$ donne donc **$a_n=\beta a_{n-1}-(N-1)$**, comme en II.2(c).

**4. Étude de la distribution asymptotique de $(X_n)$**

### Q19
#### Solution

**II.4.** Puisque $U_m=M^me_r$, il suffit de lire la colonne $r$ de chacune des deux limites de I.3(c). Posons $w_k=2^{1-N}\binom Nk$ pour $0\le k\le N$. On obtient :

| Parité de $r$ | Parité de $k$ | $\displaystyle\lim_{n\to\infty}p(2n,k)$ | $\displaystyle\lim_{n\to\infty}p(2n+1,k)$ |
|---|---|---:|---:|
| paire | paire | $w_k$ | $0$ |
| paire | impaire | $0$ | $w_k$ |
| impaire | paire | $0$ | $w_k$ |
| impaire | impaire | $w_k$ | $0$ |

Pour $k>N$, les deux limites sont nulles. **Aux temps pairs, seules subsistent les masses de la parité de $r$ ; aux temps impairs, celles de la parité opposée.**

## Bilan

La diagonalisation donne deux lois limites distinctes, l’alternance de parité étant traduite par la valeur propre $-1$. En revanche, les récurrences obtenues par dérivation des polynômes ou par multiplication matricielle donnent des limites uniques pour l’espérance, $N/2$, et pour la variance, $N/4$.
