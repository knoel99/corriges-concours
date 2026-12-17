# CCINP MPI — Mathématiques 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème. **Exercice 1** : produit scalaire $\int PQe^{-x}$ sur $\mathbb R_2[X]$, projection orthogonale. **Exercice 2** : loi du max de deux variables géométriques indépendantes. **Problème** : lemme des noyaux, projecteurs associés à un endomorphisme, décomposition spectrale dans le cas diagonalisable (matrice de Hadamard en exemple). Questions abordables : Q1, Q4–Q5, Q6, Q13, Q16. Durée conseillée : 40 min par exercice, le reste pour le problème.

---

# EXERCICE 1

### Q1

> [!INDICATION]
> Bilinéarité évidente ; positivité via $P^2e^{-x}$ continue positive non nulle.

#### Solution

C’est un produit scalaire sur $E$.

### Q2

> [!INDICATION]
> Base orthonormée de $F$ : $1$ et $X-1$ (utiliser $\int x^ne^{-x}=n!$).

#### Solution

$\langle X^2,1\rangle=2$, $\langle X^2,X-1\rangle=4$ : $P_F(X^2)=4X-2$.

### Q3

> [!INDICATION]
> Pythagore : distance au carré = $\|X^2\|^2-\|P_F(X^2)\|^2$.

#### Solution

$24-(4+16)=4$, atteint en $(4,-2)$.

---

# EXERCICE 2

### Q4

> [!INDICATION]
> $m>n$ : deux cas disjoints $(X=m,Y=n)$ et $(X=n,Y=m)$ ; $m=n$ : un seul cas.

#### Solution

$P(Z=m,T=n)=2p^2q^{m+n}$ si $m>n$, $p^2q^{2m}$ si $m=n$, $0$ si $m<n$.

### Q5

> [!INDICATION]
> Sommer sur $n\le m$ (série géométrique).

#### Solution

$P(Z=m)=2pq^m-p(1+q)q^{2m}$.

---

# PROBLÈME

## Partie I

### Q6

> [!INDICATION]
> Symétrique réelle = diagonalisable ; $\Pi_i^2=\Pi_i$, trace 1.

#### Solution

$\Pi_1+5\Pi_2=A$, $\Pi_1+\Pi_2=I_2$, $\Pi_1\Pi_2=0$.

### Q7

> [!INDICATION]
> $P(u)x=0\Rightarrow(PQ)(u)x=0$ ; Bézout pour la somme directe et l’inclusion réciproque.

#### Solution

$\ker(PQ)(u)=\ker P(u)\oplus\ker Q(u)$.

### Q8

> [!INDICATION]
> $Q_1=P_2^{k_2}$ et $Q_2=P_1^{k_1}$ sont premiers entre eux.

#### Solution

Bézout : $R_1Q_1+R_2Q_2=1$.

### Q9

> [!INDICATION]
> $Q_iQ_j$ divisible par $\pi$ pour $i\neq j$ ; $\sum R_iQ_i=1$.

#### Solution

$p_i\circ p_j=0$, $\sum p_i=\mathrm{id}$, $p_i^2=p_i$ : projecteurs.

### Q10

> [!INDICATION]
> Lemme des noyaux sur les $(X-\lambda_i)^{\alpha_i}$.

#### Solution

$E=\bigoplus N_i$.

### Q11

> [!INDICATION]
> $P_i^{k_i}(u)p_i=0$ donne $\mathrm{Im}\,p_i\subset N_i$ ; utiliser $\mathrm{id}=\sum p_i$.

#### Solution

$E=\bigoplus\mathrm{Im}\,p_i$.

### Q12

> [!INDICATION]
> Comparer les sommes directes et les dimensions.

#### Solution

$\mathrm{Im}\,p_i=N_i$.

## Partie II

### Q13

> [!INDICATION]
> Diagonalisable = polynôme minimal scindé simple.

#### Solution

$\pi_u=\prod(X-\lambda_i)$.

### Q14

> [!INDICATION]
> Décomposition en éléments simples de $1/\pi_u$.

#### Solution

$p_i=Q_i(u)/Q_i(\lambda_i)$.

### Q15

> [!INDICATION]
> Formule de Lagrange en les $\lambda_i$.

#### Solution

$u=\sum\lambda_i p_i$.

### Q16

> [!INDICATION]
> Matrice de Hadamard : $A^2=4I$ ; projecteurs $(A\pm2I)/4$.

#### Solution

a) $A^2=4I_4$, diagonalisable. b) $\pi_A=X^2-4$, $A=2\Pi_1-2\Pi_2$ avec $\Pi_1=(A+2I)/4$, $\Pi_2=(2I-A)/4$. c) $A^q=2^q\Pi_1+(-2)^q\Pi_2$.

### Q17

> [!INDICATION]
> $C[v]\simeq C[X]/(\pi_v)$.

#### Solution

$\dim C[v]=\deg\pi_v$.

### Q18

> [!INDICATION]
> Liberté via $p_i\circ p_j=0$ ; cardinal = $\dim C[u]$.

#### Solution

$(p_1,\dots,p_m)$ est une base de $C[u]$.

### Q19

> [!INDICATION]
> Contre-exemple : endomorphisme nilpotent d’indice $>1$.

#### Solution

Non : pour $u$ nilpotent d’indice $k>1$, $(p_1)=(\mathrm{id})$ n’engendre pas $C[u]$.

### Q20

> [!INDICATION]
> Système de Vandermonde sur $q=0,\dots,m-1$ pour exprimer les $f_i$ comme polynômes en $u$.

#### Solution

$u\circ f_i=\lambda_i f_i$ et $\mathrm{id}=\sum f_i$ : $E=\bigoplus E_{\lambda_i}(u)$, donc $u$ diagonalisable.

---

## Bilan

- **Projection orthogonale** avec les moments $\int x^ne^{-x}=n!$ ; Pythagore pour la distance.
- **Max de deux géométriques** : loi $P(Z=m)=2pq^m-p(1+q)q^{2m}$.
- **Lemme des noyaux** et **projecteurs associés** $p_i=R_i(u)Q_i(u)$ : $p_i\circ p_j=0$, $\sum p_i=\mathrm{id}$, $\mathrm{Im}\,p_i=N_i$.
- **Cas diagonalisable** : $p_i=Q_i(u)/Q_i(\lambda_i)$ (Lagrange), décomposition spectrale $u=\sum\lambda_i p_i$, base de $C[u]$.
