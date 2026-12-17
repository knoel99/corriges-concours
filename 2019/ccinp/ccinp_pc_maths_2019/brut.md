# CCINP PC — Mathématiques 2019 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures. Trois exercices indépendants : polynômes de Laguerre et quadrature de Gauss (Q1–Q17), équation différentielle $x^2(1-x)y''-x(1+x)y'+y=2x^3$ (Q18–Q27), marche aléatoire sur un triangle (Q28–Q39). Les 39 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE 1 — Polynômes de Laguerre et quadrature de Gauss

$(P|Q)=\int_0^{+\infty}P(t)Q(t)e^{-t}dt$ sur $\mathbb R_n[X]$ ; $\alpha(P)=XP''+(1-X)P'$.

## Partie I — Produit scalaire

### Q1

$P(t)Q(t)e^{-t}$ est continue sur $[0,+\infty[$ ; en $+\infty$, c'est $O(e^{-t/2})$ (le polynôme est dominé par l'exponentielle) : l'intégrale converge.

### Q2

Symétrie et bilinéarité sont évidentes. Positivité : $(P|P)=\int_0^{+\infty}P(t)^2e^{-t}dt\ge0$, et si $(P|P)=0$, alors $P^2e^{-t}=0$ presque partout par continuité, donc $P=0$. C'est un **produit scalaire**.

### Q3

IPP avec $u=t^k$, $dv=e^{-t}dt$ : $\int_0^{+\infty}t^ke^{-t}dt=[-t^ke^{-t}]_0^{+\infty}+k\int_0^{+\infty}t^{k-1}e^{-t}dt=k\int_0^{+\infty}t^{k-1}e^{-t}dt$.

### Q4

Par récurrence avec Q3 et $(1|1)=\int_0^{+\infty}e^{-t}dt=1=0!$ : $(X^k|1)=k!$.

## Partie II — Base orthogonale

### Q5

$\alpha$ est linéaire ; si $\deg P\le n$, alors $\deg(XP'')\le n-1$ et $\deg((1-X)P')\le n$, donc $\deg\alpha(P)\le n$ : **$\alpha$ est un endomorphisme** de $\mathbb R_n[X]$.

### Q6

$\alpha(X^k)=k(k-1)X^{k-1}+kX^{k-1}-kX^k=k^2X^{k-1}-kX^k$ (et $\alpha(1)=0$). Matrice dans $(1,X,\dots,X^n)$ : triangulaire, avec $-k$ en position $(k,k)$ et $k^2$ en position $(k-1,k)$.

### Q7

Matrice triangulaire : $\operatorname{Sp}(\alpha)=\{-k\mid k\in\llbracket0,n\rrbracket\}$, $n+1$ valeurs propres distinctes en dimension $n+1$ : **$\alpha$ est diagonalisable**.

### Q8

$\dim\ker(\alpha+k\mathrm{Id})=1$ (valeur propre simple, $\alpha$ diagonalisable).

### Q9

Il existe un unique vecteur propre unitaire (coefficient dominant 1) pour $-k$ : unicité à scalaire près (dim 1), normalisation par le coefficient dominant.

### Q10

Si $\deg P_k=d$, le coefficient de $X^d$ dans $\alpha(P_k)$ est $-d\,a_d$ (terme de $XP''$ est de degré $d-1$) ; l'égalité $\alpha(P_k)=-kP_k$ donne $-d\,a_d=-k\,a_d$, donc $d=k$.

### Q11

$P_0=1$. Pour $P_1=X+b$ : $\alpha(P_1)=1-X$, et $-P_1=-X-b$ ; d'où $b=-1$ : $P_1=X-1$. Vérification pour $P_2=X^2-4X+2$ : $\alpha(P_2)=2X+(1-X)(2X-4)=-2X^2+8X-4=-2P_2$ ✓.

### Q12

IPP dans $(tP'(t)Q(t)e^{-t})'$ : $(tP'Qe^{-t})'=P'Qe^{-t}+tP''Qe^{-t}+tP'Q'e^{-t}-tP'Qe^{-t}=tP''Qe^{-t}+tP'Q'e^{-t}$. Donc $\int_0^{+\infty}tP''Qe^{-t}dt=-\int_0^{+\infty}tP'Q'e^{-t}dt$ (bords nuls). Alors :
$$(\alpha(P)|Q)=\int_0^{+\infty}tP''Qe^{-t}dt+\int_0^{+\infty}(1-t)P'Qe^{-t}dt=-\int_0^{+\infty}tP'(t)Q'(t)e^{-t}dt.$$

### Q13

Le membre de droite est symétrique en $P,Q$ : $(\alpha(P)|Q)=(P|\alpha(Q))$.

### Q14

Pour $k\neq j$ : $(P_k|P_j)=\frac1{-k}(\alpha(P_k)|P_j)=\frac1{-k}(P_k|\alpha(P_j))=\frac{j}{k}(P_k|P_j)$, d'où $(P_k|P_j)=0$. Les $P_k$ sont de degrés échelonnés $0,\dots,n$ : **$(P_0,\dots,P_n)$ est une base orthogonale**.

## Partie III — Quadrature de Gauss

### Q15

$(*)$ pour tout $P\in\mathbb R_{n-1}[X]$ équivaut à $(*)$ pour $P=X^k$, $k=0..n-1$ (linéarité), i.e. $\int_0^{+\infty}t^ke^{-t}dt=\sum_i\lambda_ix_i^k$, soit $k!=\sum_i\lambda_ix_i^k$ (Q4) : c'est le système $V\lambda=(0!,\dots,(n-1)!)^T$ avec $V$ la matrice de Vandermonde des $x_i$.

### Q16

Les $x_i$ sont distincts : $V$ est inversible, donc **il existe un unique** $(\lambda_1,\dots,\lambda_n)$.

### Q17

$P=P_n^2\in\mathbb R_{2n}[X]$. Alors $\int_0^{+\infty}P_ne^{-t}... $ : $\int_0^{+\infty}P(t)e^{-t}dt=(P_n|P_n)>0$ (Q2), mais $\sum_i\lambda_iP(x_i)^2=\sum_i\lambda_iP_n(x_i)^2=0$ car $P_n(x_i)=0$. Donc $P$ ne vérifie pas $(*)$ : la formule n'est pas exacte au-delà du degré $2n-1$.

---

# EXERCICE 2 — Équation différentielle $x^2(1-x)y''-x(1+x)y'+y=2x^3$

## Partie I — Solutions DSE de l'homogène (H)

### Q18

$f$ est $C^\infty$ sur $]-r,r[$ (série entière), et $f'(x)=\sum\limits_{n\ge1}na_nx^{n-1}$, $f''(x)=\sum\limits_{n\ge2}n(n-1)a_nx^{n-2}$, de même rayon $r$.

### Q19

Par le calcul des coefficients (voir Q20) : le membre de gauche de (H) vaut $a_0+\sum\limits_{n\ge2}(n-1)^2(a_n-a_{n-1})x^n$. Donc avec $b_n=(n-1)^2\neq0$ :
$$x^2(1-x)f''-x(1+x)f'+f=a_0+\sum_{n=2}^{+\infty}b_n(a_n-a_{n-1})x^n.$$

### Q20

$f$ solution de (H) ssi tous les coefficients sont nuls : $a_0=0$ et $a_n=a_{n-1}$ pour $n\ge2$, i.e. $a_n=a_1$ pour tout $n\ge1$.

### Q21

$f(x)=a_1\sum\limits_{n\ge1}x^n=\frac{a_1x}{1-x}$, de rayon $1$ : donc $r\ge1$, et avec $\lambda=a_1$ : $f(x)=\frac{\lambda x}{1-x}$ sur $]-1,1[$.

### Q22

$g(x)=\frac{\lambda x}{1-x}=\lambda\sum_{n\ge1}x^n$ est DSE sur $]-1,1[$ (rayon 1) et ses coefficients vérifient Q20 : c'est une solution de (H).

## Partie II — Solutions de (E) sur $I=\,]0,1[$ ou $]1,+\infty[$

$z(x)=(\frac1x-1)y(x)$.

### Q23

$z$ est $C^2$ sur $I$ (produit de fonctions $C^2$, $x\neq0$). $z'=-\frac{y}{x^2}+(\frac1x-1)y'$, $z''=\frac{2y}{x^3}-\frac{2y'}{x^2}+(\frac1x-1)y''$.

### Q24

$xz''+z'=\frac1{x^2}\bigl(x^2(1-x)y''-x(1+x)y'+y\bigr)$ (vérification directe avec Q23). Donc $y$ solution de (E) $\Leftrightarrow$ $xz''+z'=\frac{2x^3}{x^2}=2x$, soit $xz''+z'=2x$.

### Q25

$(xz')'=xz''+z'=2x$, donc $xz'=x^2+\lambda$ et $z'(x)=x+\frac{\lambda}{x}$.

### Q26

$z(x)=\frac{x^2}{2}+\lambda\ln x+\mu$, puis $y=\frac{xz}{1-x}$ : les solutions de (E) sur $I$ sont $\boxed{y(x)=\dfrac{x\left(\frac{x^2}{2}+\lambda\ln x+\mu\right)}{1-x},\quad \lambda,\mu\in\mathbb R}$.

## Partie III — Solutions sur $]0,+\infty[$

### Q27

Il faut que $y$ se prolonge en $C^2$ en $1$ : le dénominateur $1-x$ s'annule, donc il faut $z(1)=0$, i.e. $\frac12+\mu=0$, soit $\mu=-\frac12$. Réciproquement, si $\mu=-\frac12$, $z(1)=0$ et $y=\frac{xz}{1-x}$ se prolonge en $C^\infty$ en $1$. Solutions sur $]0,+\infty[$ :
$$\boxed{y(x)=\frac{x\left(\frac{x^2-1}{2}+\lambda\ln x\right)}{1-x}=-\frac{x(x+1)}{2}+\frac{\lambda x\ln x}{1-x},\quad \lambda\in\mathbb R}.$$

---

# EXERCICE 3 — Marche aléatoire sur A, B, C

Règle : avec proba $\frac12$ on reste, sinon $\frac14$ vers chacun des deux autres. $M=\frac14\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$.

## Partie I — Probabilités

### Q28

$V_0=(1,0,0)^T$ (pion en A). $V_1=MV_0=(\frac12,\frac14,\frac14)^T$ : $p_0=1$, $q_0=r_0=0$ ; $p_1=\frac12$, $q_1=r_1=\frac14$.

### Q29

$V_{n+1}=MV_n$ : depuis A, proba $\frac12$ de rester en A, $\frac14$ d'aller en B, $\frac14$ en C (idem par symétrie).

### Q30

$V_n=M^nV_0$ (récurrence). Avec la formule admise de $M^n$ et $V_0=e_1$ (première colonne) :
$$p_n=\frac{4^n+2(-1)^n}{3\cdot4^n}=\frac13+\frac{2(-1)^n}{3\cdot4^n},\qquad q_n=r_n=\frac{4^n-(-1)^n}{3\cdot4^n}=\frac13-\frac{(-1)^n}{3\cdot4^n}.$$

### Q31

$p_n,q_n,r_n\to\frac13$ : à long terme, le pion est uniformément réparti sur les trois points (loi stationnaire uniforme).

## Partie II — Nombre moyen de passages en A

### Q32

$\sum_{k=1}^nX_k$ = nombre de passages en A entre les étapes 1 et $n$ ; son espérance est $a_n$.

### Q33

$E(X_n)=P(A_n)=p_n$.

### Q34

$a_n=\sum\limits_{k=1}^n p_k=\frac n3+\frac23\sum\limits_{k=1}^n\left(-\frac14\right)^k=\frac n3-\frac{2}{15}\left(1-\left(-\frac14\right)^n\right)$.

## Partie III — Temps d'attente $T_B$ du premier passage en B

### Q35

$P(T_B=1)=P(B_1)=\frac14$. $P(T_B=2)=P(B_2\cap\overline{B_1})=P(A_1)\cdot\frac14+P(C_1)\cdot\frac14=\frac12\cdot\frac14+\frac14\cdot\frac14=\frac3{16}$.

### Q36

$\{A_n,B_n,C_n\}$ partitionne $\Omega$ : $B_n=\Omega\setminus(A_n\cup C_n)$.

### Q37

Si le pion n'est pas en B aux étapes 1 et 2, il est en A ou C à l'étape 2, et depuis A ou C la proba d'aller en B vaut $\frac14$ : $P(B_3\cap\overline{B_2}\cap\overline{B_1})=\frac14P(\overline{B_2}\cap\overline{B_1})$, d'où $P(B_3\,|\,\overline{B_2}\cap\overline{B_1})=\frac14$.

### Q38

Par récurrence avec la relation admise : $P(T_B=k)=P(B_k\cap\overline{B_{k-1}}\cap\dots\cap\overline{B_1})=\frac14\left(\frac34\right)^{k-1}$ pour $k\ge1$. $P(T_B=0)=\lim(3/4)^n=0$ : **$T_B\sim\mathcal G(\frac14)$** (géométrique sur $\mathbb N^*$).

### Q39

La série $\sum kP(T_B=k)$ converge (loi géométrique) : $E(T_B)=\dfrac1{1/4}=\boxed{4}$.
