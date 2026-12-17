# CCINP MP — Mathématiques 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème. **Exercice I** : algorithmes Python de décomposition en facteurs premiers (test de primalité, valuation p-adique itérative et récursive). **Exercice II** : adjoint d’un endomorphisme, endomorphisme normal. **Problème** : critères de similitude (invariants, polynômes caractéristique/minimal, rang), passage $\mathbb C\to\mathbb R$, contre-exemple en dimension 4. Questions abordables : Q1–Q5, Q6, Q8, Q15, Q20. Durée : 45 min par exercice, le reste pour le problème.

---

# EXERCICE I

### Q1

> [!INDICATION]
> Tester les diviseurs d au plus jusqu’à $\sqrt n$ (d*d <= n).

#### Solution

```python
def estPremier(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
```

### Q2

> [!INDICATION]
> Liste en compréhension filtrée par estPremier.

#### Solution

```python
def liste_premiers(n):
    return [p for p in range(2, n + 1) if estPremier(p)]
```

### Q3

> [!INDICATION]
> Tant que p divise n, diviser n par p et compter.

#### Solution

```python
def valuation_p_adique(n, p):
    k = 0
    while n % p == 0:
        n = n // p
        k += 1
    return k
```

### Q4

> [!INDICATION]
> Version récursive : 0 si p ne divise pas n, sinon 1 + val(n//p, p).

#### Solution

```python
def val(n, p):
    if n % p != 0:
        return 0
    return 1 + val(n // p, p)
```

### Q5

> [!INDICATION]
> Parcourir les premiers jusqu’à n, garder ceux de valuation > 0.

#### Solution

```python
def decomposition_facteurs_premiers(n):
    res = []
    for p in liste_premiers(n):
        v = val(n, p)
        if v > 0:
            res.append([p, v])
    return res
```

---

# EXERCICE II

### Q6

> [!INDICATION]
> Chercher un endomorphisme « antisymétrique » : rotation de $\pi/2$.

#### Solution

Non : la rotation d’angle $\pi/2$ de $\mathbb R^2$ convient.

### Q7

> [!INDICATION]
> $v$ = adjoint. i⇒ii par définition de l’adjoint ; ii⇔iii par polarisation ; ii⇒i en réécrivant les deux membres avec l’adjoint.

#### Solution

Équivalence des trois propriétés (u normal ⇔ il préserve les normes ⇔ u commute avec son adjoint).

---

# PROBLÈME

## Partie I

### Q8

> [!INDICATION]
> Invariance par conjugaison : trace, det, rang, χ.

#### Solution

$B=P^{-1}AP$ partage trace, déterminant, rang et polynôme caractéristique avec $A$.

### Q9

> [!INDICATION]
> Calculer les invariants ; tester la diagonalisabilité de chacune.

#### Solution

Mêmes invariants, mais $A$ diagonalisable et $B$ non : pas semblables ; $\pi_A=(X-1)(X-2)\neq\pi_B=(X-1)(X-2)^2$.

### Q10

> [!INDICATION]
> Même χ ; montrer que $X^3-3X-1$ a 3 racines réelles distinctes (discriminant $81>0$).

#### Solution

$A,B$ diagonalisables avec même χ scindé simple : semblables.

### Q11

> [!INDICATION]
> $u(x)=\langle a,x\rangle b$ ; base de $\ker u$ complétée par $b$.

#### Solution

Semblable à $U$ avec $(a_1,\dots,a_n)=(0,\dots,0,\mathrm{tr}A)$.

### Q12

> [!INDICATION]
> $U^2=\lambda U$ avec $\lambda=\mathrm{tr}(u)\neq0$ (car $u^2\neq0$).

#### Solution

$X(X-\lambda)$ annulateur scindé simple : $u$ diagonalisable.

### Q13

> [!INDICATION]
> Le théorème spectral vaut pour les matrices hermitiennes, pas symétriques complexes.

#### Solution

Contre-exemple $\begin{pmatrix}2i&1\\1&0\end{pmatrix}$.

### Q14

> [!INDICATION]
> Rang 1 (lignes proportionnelles) ; tester les vecteurs $(1,\pm1,1,\pm1)$.

#### Solution

Rang 1 ; valeurs propres $0$, $2(\alpha+\beta)$, $2(\alpha-\beta)$ ; base de vecteurs propres donnée.

### Q15

> [!INDICATION]
> Conjuguer par une matrice diagonale bien choisie.

#### Solution

$P=\mathrm{diag}(b/a,1)$ : $PAP^{-1}=B$.

## Partie II

### Q16

> [!INDICATION]
> $AP=PB$ avec $P=R+iS$ ; identifier parties réelle et imaginaire.

#### Solution

$AR=RB$, $AS=SB$.

### Q17

> [!INDICATION]
> $x\mapsto\det(R+xS)$ polynôme non nul (valeur en $i$ = det P ≠ 0).

#### Solution

Il existe $x_0\in\mathbb R$ avec $R+x_0S$ inversible.

### Q18

> [!INDICATION]
> $(R+x_0S)B=A(R+x_0S)$ d’après Q16.

#### Solution

$B=(R+x_0S)^{-1}A(R+x_0S)$ : semblables dans $M_n(\mathbb R)$.

### Q19

> [!INDICATION]
> Sur $\mathbb C$, $A$ et $B$ (compagne) ont même χ scindé simple ; conclure par Q18.

#### Solution

$A$ semblable à $B$ dans $M_3(\mathbb R)$.

## Partie III

### Q20

> [!INDICATION]
> Énumérer les couples $(\chi,\pi)$ possibles en dimension 2.

#### Solution

Chaque couple détermine une unique classe de similitude : $P_2$ vraie.

### Q21

> [!INDICATION]
> Deux matrices nilpotentes d’indice 2, même χ et π, rangs différents.

#### Solution

$J_2\oplus J_2$ et $J_2\oplus0\oplus0$ : $\chi=X^4$, $\pi=X^2$, rangs 2 et 1 : pas semblables. $P_4$ fausse.

---

## Bilan

- **Python** : primalité en $O(\sqrt n)$, valuation p-adique itérative/récursive, décomposition par balayage des premiers.
- **Adjoint** : $u$ normal ($u\circ v=v\circ u$) ⇔ $\|u(x)\|=\|v(x)\|$ ∀x.
- **Similitude** : invariants nécessaires (trace, rang, det, χ, π) ; suffisants en dim 2 (et 3) via χ+π ; similitude sur $\mathbb C$ ⇒ sur $\mathbb R$ (partie réelle d’une matrice de passage complexe) ; contre-exemple en dim 4 ($J_2\oplus J_2$ vs $J_2\oplus0_2$).
