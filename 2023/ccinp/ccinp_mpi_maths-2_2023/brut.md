# CCINP MPI — Mathématiques 2 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (produit scalaire intégral, loi du max de deux géométriques) et un problème (projecteurs associés, décomposition spectrale).

---

# EXERCICE 1

$E=\mathbb R_2[X]$, $\langle P,Q\rangle=\int_0^{+\infty}P(x)Q(x)e^{-x}\,\mathrm dx$, avec $\int_0^{+\infty}x^ne^{-x}\mathrm dx=n!$.

### Q1

L’application $(P,Q)\mapsto\int_0^{+\infty}PQe^{-x}\mathrm dx$ est bilinéaire et symétrique. Si $P\neq0$, $P^2e^{-x}$ est continue, positive et non identiquement nulle sur $[0;+\infty[$, donc $\langle P,P\rangle>0$ : elle est définie positive. C’est donc un **produit scalaire** sur $E$.

### Q2

$F=\mathbb R_1[X]=\mathrm{Vect}(1,X)$. Une base orthonormée : $e_0=1$ ($\|1\|^2=0!=1$) et $e_1=X-1$ car $\langle X,1\rangle=1!=1$ et $\|X-1\|^2=2!-2\times1!+0!=1$.

$\langle X^2,1\rangle=2!=2$ et $\langle X^2,X-1\rangle=3!-2!=4$, donc
$$\boxed{P_F(X^2)=2\times1+4(X-1)=4X-2.}$$

### Q3

Par le théorème de Pythagore, $\|X^2-P_F(X^2)\|^2=\|X^2\|^2-\|P_F(X^2)\|^2$. Or $\|X^2\|^2=4!=24$ et $\|P_F(X^2)\|^2=2^2+4^2=20$. Le minimum cherché est la distance au carré de $X^2$ à $F$ :
$$\boxed{\inf_{(a,b)\in\mathbb R^2}\int_0^{+\infty}(x^2-ax-b)^2e^{-x}\mathrm dx=24-20=4,}$$
atteint en $(a,b)=(4,-2)$.

---

# EXERCICE 2

$X,Y$ indépendantes, $P(X=k)=P(Y=k)=pq^k$ ($k\in\mathbb N$), $Z=\sup(X,Y)$, $T=\inf(X,Y)$.

### Q4

- Si $m>n$ : $(Z=m)\cap(T=n)$ réalise les deux cas $(X=m,Y=n)$ et $(X=n,Y=m)$, disjoints :
$$P(Z=m,T=n)=2p^2q^{m+n}.$$
- Si $m=n$ : $X=Y=m$ : $P(Z=m,T=m)=p^2q^{2m}$.
- Si $m<n$ : événement impossible : $\boxed{0}$.

### Q5

$$P(Z=m)=p^2q^{2m}+\sum_{n=0}^{m-1}2p^2q^{m+n}=p^2q^{2m}+2p^2q^m\frac{1-q^m}{1-q}.$$
Avec $1-q=p$ :
$$\boxed{P(Z=m)=2pq^m-p(1+q)q^{2m}\quad(m\in\mathbb N).}$$

---

# PROBLÈME — Projecteurs associés à un endomorphisme

## Partie I

### Q6

$A=\begin{pmatrix}3&2\\2&3\end{pmatrix}$ est symétrique réelle, donc **diagonalisable** (théorème spectral). $\Pi_1=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ et $\Pi_2=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ vérifient $\Pi_i^2=\Pi_i$ et $\mathrm{tr}(\Pi_i)=1$ : ce sont des **projecteurs**.
$$\Pi_1+5\Pi_2=\begin{pmatrix}3&2\\2&3\end{pmatrix}=A,\qquad \Pi_1+\Pi_2=I_2,\qquad \Pi_1\Pi_2=0.$$

### Q7

Si $P(u)x=0$, alors $(PQ)(u)x=Q(u)P(u)x=0$ : $\ker P(u)\subset\ker(PQ)(u)$ (idem pour $Q$). Bézout : $aP+bQ=1$, donc $x=aP(u)x+bQ(u)x$ ; si $x\in\ker P(u)\cap\ker Q(u)$, alors $x=0$ : la somme est directe. Enfin tout $x\in\ker(PQ)(u)$ s’écrit $x=aP(u)x+bQ(u)x$ avec $bQ(u)x\in\ker P(u)$ et $aP(u)x\in\ker Q(u)$. Donc
$$\ker(PQ)(u)=\ker P(u)\oplus\ker Q(u).$$

### Q8

$Q_1=\pi/P_1^{k_1}=P_2^{k_2}$ et $Q_2=P_1^{k_1}$ sont premiers entre eux, donc par Bézout il existe $R_1,R_2$ avec $\boxed{R_1Q_1+R_2Q_2=1}$.

### Q9

$p_i=R_i(u)\circ Q_i(u)$.

- Pour $i\neq j$ : $Q_iQ_j$ est divisible par $\pi$ (il contient chaque $P_k^{k_k}$), donc $p_i\circ p_j=R_iR_j(Q_iQ_j)(u)=0$.
- $\sum_i p_i=(\sum_i R_iQ_i)(u)=\mathrm{id}_E$.
- $p_i^2=p_i\bigl(\mathrm{id}-\sum_{j\neq i}p_j\bigr)=p_i$ car $p_i\circ p_j=0$ : chaque $p_i$ est un **projecteur**.

### Q10

$\chi_u$ est scindé : par le lemme des noyaux appliqué aux $(X-\lambda_i)^{\alpha_i}$, deux à deux premiers entre eux :
$$\boxed{E=N_1\oplus N_2\oplus\dots\oplus N_m.}$$

### Q11

$P_i^{k_i}(u)\circ p_i=R_i(u)\circ\pi(u)=0$, donc $\mathrm{Im}\,p_i\subset N_i$. Comme $\mathrm{id}=\sum p_i$, on a $E=\sum\mathrm{Im}\,p_i$, somme directe car les $p_i$ sont des projecteurs deux à deux orthogonaux. D’où $E=\bigoplus\mathrm{Im}\,p_i$.

### Q12

On a $\mathrm{Im}\,p_i\subset N_i$ et $E=\bigoplus\mathrm{Im}\,p_i=\bigoplus N_i$ (Q10) : les dimensions sommées coïncident, donc $\boxed{\mathrm{Im}\,p_i=N_i}$.

## Partie II — Cas diagonalisable

### Q13

$u$ diagonalisable $\iff$ $\pi_u$ scindé à racines simples :
$$\boxed{\pi_u=\prod_{i=1}^m(X-\lambda_i).}$$

### Q14

$\dfrac{1}{\pi_u}=\sum_{i=1}^m\dfrac{1}{Q_i(\lambda_i)(X-\lambda_i)}$ (décomposition en éléments simples ; $Q_i(\lambda_i)\neq0$ car $Q_i$ premier avec $X-\lambda_i$). Les projecteurs associés sont
$$\boxed{p_i=\frac{Q_i(u)}{Q_i(\lambda_i)}.}$$

### Q15

Les polynômes $X$ et $\sum_i\lambda_i\dfrac{Q_i(X)}{Q_i(\lambda_i)}$ coïncident en chaque $\lambda_i$ (formule de Lagrange) et sont de degré $<m$, donc égaux :
$$X=\sum_{i=1}^m\lambda_i\frac{Q_i(X)}{Q_i(\lambda_i)},$$
d’où en évaluant en $u$ : $\boxed{u=\sum_{i=1}^m\lambda_i p_i}$ (décomposition spectrale).

### Q16

$A=\begin{pmatrix}1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{pmatrix}$ (matrice de Hadamard d’ordre 4).

a) $A^2=4I_4$ (matrice de Hadamard : $AA^T=4I$), donc $X^2-4$ est annulateur scindé à racines simples $\pm2$ : **$A$ est diagonalisable** et $A^2=4I_4$.

b) $\pi_A=X^2-4=(X-2)(X+2)$. Projecteurs : $\Pi_1=\dfrac{A+2I}{4}$ (sur $E_2$) et $\Pi_2=\dfrac{2I-A}{4}$ (sur $E_{-2}$). Décomposition spectrale : $A=2\Pi_1-2\Pi_2$.

c) Par récurrence, $\boxed{A^q=2^q\Pi_1+(-2)^q\Pi_2}$ pour tout $q\in\mathbb N$.

### Q17

L’application $C[X]\to C[v]$, $P\mapsto P(v)$ a pour noyau l’idéal $(\pi_v)$ : $C[v]\simeq C[X]/(\pi_v)$, donc
$$\boxed{\dim C[v]=\deg\pi_v.}$$

### Q18

La famille $(p_1,\dots,p_m)$ est libre : si $\sum a_ip_i=0$, en composant à droite avec $p_j$ on obtient $a_jp_j=0$, donc $a_j=0$ (car $p_j\neq0$). Elle est de cardinal $m=\deg\pi_u=\dim C[u]$ (Q17) : c’est une **base** de $C[u]$.

### Q19

**Non** en général : si $u$ est nilpotent non nul d’indice $k>1$, alors $\pi_u=X^k$, $m=1$, et la seule famille est $(p_1)=(\mathrm{id})$, qui n’engendre pas $C[u]$ (de dimension $k>1$).

### Q20

Des relations $u^q=\sum_i\lambda_i^q f_i$ pour $q=0,\dots,m-1$ forment un système de Vandermonde (inversible car les $\lambda_i$ sont distincts) en les $f_i$ :
$$f_i=\frac{1}{\prod_{j\neq i}(\lambda_i-\lambda_j)}\prod_{j\neq i}(u-\lambda_j\mathrm{id}).$$
Chaque $f_i$ est un polynôme en $u$, et $(X-\lambda_i)f_i(X)$ est divisible par $\prod_j(X-\lambda_j)$... plus précisément $u\circ f_i=\lambda_i f_i$, donc $\mathrm{Im}\,f_i\subset E_{\lambda_i}(u)$. Avec $q=0$ : $\mathrm{id}=\sum f_i$, donc $E=\bigoplus\mathrm{Im}\,f_i\subset\bigoplus E_{\lambda_i}(u)$. Ainsi $E$ admet une base de vecteurs propres de $u$ : **$u$ est diagonalisable**.
