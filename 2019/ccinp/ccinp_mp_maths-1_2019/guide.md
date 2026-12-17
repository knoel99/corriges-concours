# CCINP MP — Mathématiques 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème. **Exercice I** : intégrale $\int_0^{+\infty}(\frac{t}{1-e^{-t}}-1)dt=\frac{\pi^2}{6}$ par série géométrique. **Exercice II** : fonction génératrice, somme de variables indépendantes, application à une loi binomiale. **Problème** : séries de fonctions $\mathcal L_a=\sum a_n\frac{x^n}{1-x^n}$ — convergence normale, classe $C^1$, développement en série entière via Fubini, exemples ($d(n)$, $\varphi(n)$, $\ln$). Questions abordables : Q2–Q4, Q6, Q9–Q11. Durée : 40 min par exercice, le reste pour le problème.

---

# EXERCICE I

### Q1

> [!INDICATION]
> $f$ se prolonge en 0 et est dominée par $te^{-t}$ en $+\infty$. Développer $\frac{1}{1-e^{-t}}$ en série géométrique et intégrer terme à terme.

#### Solution

$f$ intégrable. $\int_0^{+\infty}(\frac{t}{1-e^{-t}}-1)dt=\sum_{k\ge1}\frac1{k^2}=\frac{\pi^2}{6}$.

---

# EXERCICE II

### Q2

> [!INDICATION]
> Majorer $p_n|t|^n$ par $p_n$ pour $|t|<1$.

#### Solution

$G_X$ est définie sur $]-1;1[$.

### Q3

> [!INDICATION]
> Produit de Cauchy, ou espérance + indépendance.

#### Solution

$G_{X_1+X_2}=G_{X_1}G_{X_2}$.

### Q4

> [!INDICATION]
> $G_X(t)=\frac{1+2t+t^2}{4}$ ; généraliser à $n$ tirages indépendants.

#### Solution

$G_{S_n}(t)=(\frac{1+t}{2})^{2n}$, donc $S_n\sim\mathcal B(2n,\frac12)$.

---

# PROBLÈME

## Partie I

### Q5

> [!INDICATION]
> $1-x^n\sim n|\ln x|$ ; utiliser le rayon 1 de $\sum a_nx^n$. Contre-exemple : $a_n=(-1)^n/n^2$ en $x=-2$.

#### Solution

Convergence absolue sur $]-1;1[$ ; exemple donné.

### Q6

> [!INDICATION]
> Majoration uniforme sur $[−b,b]$ : $|x^n/(1-x^n)|\le Cb^n$.

#### Solution

Convergence normale sur les segments.

### Q7

> [!INDICATION]
> Théorème de continuité/dérivation des séries de fonctions ; $f'(0)=a_1$.

#### Solution

$f$ continue, $C^1$, $f'(0)=a_1$.

### Q8

> [!INDICATION]
> $\frac{x^n}{1-x^n}=\sum_{p\ge1}x^{np}$ ; Fubini sur la famille sommable.

#### Solution

$f(x)=\sum_{m\ge1}(\sum_{d\mid m}a_d)x^m$.

## Partie II

### Q9

> [!INDICATION]
> $b_m=d(m)$.

#### Solution

$f(x)=\sum_{m\ge1}d(m)x^m$.

### Q10

> [!INDICATION]
> $\varphi(n)\le n$ et $\varphi(p)=p-1$ ; utiliser $\sum_{d\mid m}\varphi(d)=m$.

#### Solution

Rayon 1 ; vérifié pour 12 ; $f(x)=\sum m x^m=\frac{x}{(1-x)^2}$.

### Q11

> [!INDICATION]
> Théorème de la double limite (Abel) sur $\ln(1+x)$ en $x=1$.

#### Solution

$\sum_{n\ge1}(-1)^n/n=-\ln2$.

### Q12

> [!INDICATION]
> Terme dominant en 0 ; en 1, utiliser $\frac{1}{1-x^n}=\frac{1-x^n+x^n}{1-x^n}$ et $x^n/(1-x^n)\sim\frac{1}{n(1-x)}$.

#### Solution

$f(x)\sim-x$ en 0 ($f'(0)=-1$) ; $f(x)\sim\frac{-\ln2}{1-x}$ en $1^-$.

---

## Bilan

- **Intégration terme à terme** : développer $\frac{1}{1-e^{-t}}$ en série géométrique pour retrouver $\zeta(2)$.
- **Fonctions génératrices** : $G_{X+Y}=G_XG_Y$ pour $X,Y$ indépendantes ; loi binomiale comme somme de Bernoulli.
- **Séries $\sum a_n\frac{x^n}{1-x^n}$** : convergence normale sur les segments de $]-1;1[$, $C^1$, $f'(0)=a_1$, développement $f(x)=\sum_m b_m x^m$ avec $b_m=\sum_{d\mid m}a_d$ (Fubini) ; exemples classiques $d(n)$, $\varphi(n)$, et comportement en 1.
