# CCINP MP — Mathématiques 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème. **Exercice 1** : formule du déterminant de Vandermonde et applications. **Exercice 2** : exponentielle matricielle, continuité et différentiabilité en 0. **Problème** : matrices symétriques positives $S_n^+$, exponentielle, produit de Hadamard (théorème de Schur). Questions abordables : Q1–Q4, Q5–Q7, Q8, Q12. Le cœur est la Partie II (Q15 est le calcul clé).

---

# EXERCICE 1

### Q1

> [!INDICATION]
> Calcul direct ; densité des n-uplets distincts pour se restreindre à ce cas.

#### Solution

$V(x_1,x_2)=x_2-x_1$. Par densité, il suffit du cas deux à deux distincts.

### Q2

> [!INDICATION]
> $P(t)$ polynomiale de degré $\le n-1$ ; $P(x_i)=0$ pour $i<n$ ; évaluer en $x_n$.

#### Solution

$V(x_1,\dots,x_n)=\prod_{1\le i<j\le n}(x_j-x_i)$ par récurrence.

### Q3

> [!INDICATION]
> Factoriser $i$ en ligne : $a_{ij}=i\times j$.

#### Solution

$\det A=n!\,V(1,\dots,n)=n!\prod_{i<j}(j-i)$.

### Q4

> [!INDICATION]
> Racines n-ièmes de l’unité ; sinon relations de Newton.

#### Solution

$a_k=e^{2i\pi k/n}$. Si toutes les sommes de puissances 1..n étaient nulles, les $e_m$ seraient nulles et $\prod(X-x_k)=X^n$ : contradiction.

---

# EXERCICE 2

### Q5

> [!INDICATION]
> Norme d’algèbre : $\|A^k/k!\|\le\|A\|^k/k!$, série exponentielle.

#### Solution

Convergence normale de $\sum A^k/k!$.

### Q6

> [!INDICATION]
> Convergence normale sur les boules + continuité des monômes.

#### Solution

$e^A$ est continue.

### Q7

> [!INDICATION]
> Montrer que $\frac{1}{\|H\|}\sum_{k\ge2}H^k/k!\to0$.

#### Solution

$e^H=I+H+o(\|H\|)$ : différentiable en 0, différentielle l’identité.

---

# PROBLÈME

## Partie I

### Q8

> [!INDICATION]
> $A=(a-b)I+bJ$ ; valeurs propres de $J$ : 3 et 0 (double).

#### Solution

$A\in S_3^+\iff a-b\ge0$ et $a+2b\ge0$.

### Q9

> [!INDICATION]
> $J^k=3^{k-1}J$ ($k\ge1$) ; $e^{A}=e^{a-b}e^{bJ}$.

#### Solution

$e^A=e^{a-b}(I_3+\frac{e^{3b}-1}{3}J)$, valeurs propres $e^{a-b}$, $e^{a+2b}$ : $e^A\in S_3^+$.

### Q10

> [!INDICATION]
> Linéaire donc continue ; $e^{PDP^{-1}}=Pe^DP^{-1}$.

#### Solution

$e^A\in S_n^+$.

## Partie II

### Q11

> [!INDICATION]
> $E(A)=(e^a-e^b)I+e^bJ$ ; conclure avec Q8.

#### Solution

$E(A)\in S_3^+$.

### Q12

> [!INDICATION]
> ${}^tYDY=\sum d_iy_i^2\ge0$ ; diagonalisation orthonormée de $A$.

#### Solution

$A\in S_n^+\iff\forall X,\ {}^tXAX\ge0$.

### Q13

> [!INDICATION]
> Combinaison positive de formes positives. Pour AB : prendre un contre-exemple non symétrique.

#### Solution

$\alpha A+\beta B\in S_n^+$ ; $AB$ pas forcément (ni même symétrique).

### Q14

> [!INDICATION]
> $A=PDP^{-1}$, $P$ orthogonale, $D\ge0$ ; prendre $R=P\sqrt D P^{-1}$.

#### Solution

$R\in S_n^+$, $R^2=A$.

### Q15

> [!INDICATION]
> Écrire $a_{ij}=\sum_k u_{ki}u_{kj}$ et développer le produit ; reconnaître $W^TW$.

#### Solution

$A*B=W^TW$ donc ${}^tX(A*B)X=\|WX\|^2\ge0$ : $A*B\in S_n^+$.

### Q16

> [!INDICATION]
> Convergence terme à terme des séries numériques.

#### Solution

$T_N\to E(A)=(e^{a_{ij}})$.

### Q17

> [!INDICATION]
> $S_n^+=\bigcap_X\{M:{}^tXMX\ge0\}$ intersection de fermés ; utiliser Q15+Q13 pour $T_N\in S_n^+$.

#### Solution

$S_n^+$ fermée ; $E(A)\in S_n^+$.

---

## Bilan

- **Vandermonde** : $V=\prod_{i<j}(x_j-x_i)$, preuve par récurrence via $P(t)$.
- **Exponentielle** : convergence normale, continuité, $e^H=I+H+o(H)$ (différentielle en 0 = id).
- **$S_n^+$** : caractérisation ${}^tXAX\ge0$, stabilité par combinaison positive et par produit de Hadamard ($A*B=W^TW$ via les racines carrées), fermeture, $e^{S_n^+}\subset S_n^+$.
