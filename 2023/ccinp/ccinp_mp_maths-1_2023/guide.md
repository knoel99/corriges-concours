# CCINP MP — Mathématiques 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème. **Exercice I** : Python sur les matrices d’adjacence (produit, graphe orienté, distance) et deux requêtes SQL. **Exercice II** : étude d’un point critique de $f(x,y)=x^2-2xy+2y^2+e^{-x}$. **Problème** : calcul de $I(\alpha)=\int_0^1\frac{x^{\alpha-1}}{1+x}dx$ par série, lien avec la fonction Gamma via $f_\alpha$, formule des compléments et intégrale de Gauss. Questions abordables : Q1–Q5, Q6–Q8, Q9, Q15, Q24. Durée : 45 min par exercice, le reste pour le problème.

---

# EXERCICE I

### Q1

> [!INDICATION]
> Triple boucle sur les coefficients ; initialiser C à zéro.

#### Solution

```python
def produit(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            C[i][j] = sum(A[i][k] * B[k][j] for k in range(n))
    return C
```

### Q2

> [!INDICATION]
> Un graphe est orienté si sa matrice d’adjacence n’est pas symétrique.

#### Solution

```python
def oriente(A):
    n = len(A)
    return any(A[i][j] != A[j][i] for i in range(n) for j in range(n))
```

### Q3

> [!INDICATION]
> Tester les puissances successives de A : le premier p avec (A^p)[i][j] > 0.

#### Solution

```python
def distance(A, i, j):
    P, p = A, 1
    while P[i][j] == 0:
        P = produit(P, A)
        p += 1
    return p
```

### Q4

> [!INDICATION]
> Filtrer sur la ville.

#### Solution

```sql
SELECT id FROM CLIENTS WHERE ville = 'Toulouse';
```

### Q5

> [!INDICATION]
> Jointure CLIENTS/PARTENAIRES sur id_client, filtre sur le partenaire.

#### Solution

```sql
SELECT c.email FROM CLIENTS c JOIN PARTENAIRES p ON c.id = p.id_client
WHERE p.partenaire = 'SCEI';
```

---

# EXERCICE II

### Q6

> [!INDICATION]
> Étudier les variations de $g(x)=e^{-x}-x$ ; TVI.

#### Solution

$g$ strictement décroissante, $g(0)>0>g(1)$ : unique solution $x_0\in\,]0;1[$.

### Q7

> [!INDICATION]
> Annuler les deux dérivées partielles ; éliminer $y$.

#### Solution

$y=x/2$ et $x=e^{-x}$ : unique point critique $(x_0,x_0/2)$.

### Q8

> [!INDICATION]
> Hessienne constante en $y$ ; signe de det et trace.

#### Solution

$H=\begin{pmatrix}2+e^{-x}&-2\\-2&4\end{pmatrix}$, $\det H=4+4e^{-x}>0$ : minimum local strict.

---

# PROBLÈME

## Partie I

### Q9

> [!INDICATION]
> Équivalents en 0 ($x^{\alpha-1}$) et en $+\infty$ ($x^{\alpha-2}$).

#### Solution

Intégrable des deux côtés car $0<\alpha<1$.

### Q10

> [!INDICATION]
> Changement de variable $x=1/t$.

#### Solution

$J(\alpha)=I(1-\alpha)$.

### Q11

> [!INDICATION]
> Série géométrique alternée ; le reste ne tend pas uniformément vers 0 sur $]0;1[$.

#### Solution

$\frac{x^{\alpha-1}}{1+x}=\sum(-1)^n x^{n+\alpha-1}$ ; pas de convergence uniforme sur $]0;1[$.

### Q12

> [!INDICATION]
> $S_n$ dominée par $2x^{\alpha-1}$ intégrable ; convergence dominée.

#### Solution

$I(\alpha)=\sum_{n\ge0}\frac{(-1)^n}{n+\alpha}$.

### Q13

> [!INDICATION]
> $I(\alpha)+J(\alpha)=I(\alpha)+I(1-\alpha)$ ; regrouper les termes.

#### Solution

$I(\alpha)+J(\alpha)=\frac1\alpha+2\alpha\sum_{n\ge1}\frac{(-1)^n}{\alpha^2-n^2}$.

### Q14

> [!INDICATION]
> Évaluer la formule admise de $\cos(\pi\alpha x)$ en $x=0$.

#### Solution

$\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}dx=\frac{\pi}{\sin(\pi\alpha)}$.

## Partie II — Gamma

### Q15

> [!INDICATION]
> Équivalents en 0 et en $+\infty$.

#### Solution

$\Gamma$ bien définie sur $]0;+\infty[$.

### Q16

> [!INDICATION]
> Domination par $t^{\alpha-1}/(t+1)$ intégrable ; convergence dominée.

#### Solution

$f_\alpha$ bien définie et continue sur $[0;+\infty[$.

### Q17

> [!INDICATION]
> Dérivation sous l’intégrale, dominée localement.

#### Solution

$f_\alpha$ est $C^1$, $f_\alpha'(x)=-\int_0^{+\infty}\frac{t^\alpha e^{-xt}}{t+1}dt$.

### Q18

> [!INDICATION]
> Convergence dominée quand $x\to+\infty$.

#### Solution

$\lim_{x\to+\infty}f_\alpha(x)=0$.

### Q19

> [!INDICATION]
> $e^{-t}/t^\alpha$ intégrable (équivalents en 0 et $+\infty$) ; reste d’intégrale convergente.

#### Solution

$\lim_{x\to+\infty}\int_x^{+\infty}\frac{e^{-t}}{t^\alpha}dt=0$.

### Q20

> [!INDICATION]
> $f_\alpha-f_\alpha'=\int t^{\alpha-1}e^{-xt}dt$ ; changement $u=xt$.

#### Solution

$f_\alpha(x)-f_\alpha'(x)=\Gamma(\alpha)/x^\alpha$.

### Q21

> [!INDICATION]
> Dériver $g_\alpha$ ; $f_\alpha-g_\alpha=Ce^x$ ; passer à la limite en $+\infty$.

#### Solution

$f_\alpha=g_\alpha$.

### Q22

> [!INDICATION]
> Prolonger par continuité en 0 : $f_\alpha(0)=g_\alpha(0)$.

#### Solution

$\int_0^{+\infty}\frac{t^{\alpha-1}}{t+1}dt=\Gamma(\alpha)\Gamma(1-\alpha)$.

### Q23

> [!INDICATION]
> Combiner Q14 et Q22.

#### Solution

$\Gamma(\alpha)\Gamma(1-\alpha)=\frac{\pi}{\sin(\pi\alpha)}$.

### Q24

> [!INDICATION]
> $\alpha=1/2$ dans la formule des compléments ; changement $t=u^2$.

#### Solution

$\int_0^{+\infty}e^{-u^2}du=\frac{\sqrt\pi}{2}$.

---

## Bilan

- **Graphes** : produit matriciel en triple boucle, matrice d’adjacence non symétrique = orienté, distance = premier $p$ avec $(A^p)_{ij}>0$.
- **Série** : $I(\alpha)=\sum(-1)^n/(n+\alpha)$ par convergence dominée ; $I(\alpha)+J(\alpha)=\pi/\sin(\pi\alpha)$ via la série de Fourier admise de $\cos$.
- **Gamma** : équation différentielle $y-y'=\Gamma(\alpha)/x^\alpha$ satisfaite par $f_\alpha$ et $g_\alpha$, égalité par limite en $+\infty$ ; formule des compléments $\Gamma(\alpha)\Gamma(1-\alpha)=\pi/\sin(\pi\alpha)$ ; Gauss $=\sqrt\pi/2$.
