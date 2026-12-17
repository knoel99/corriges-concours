# HEC Option générale — Mathématiques II 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de quatre heures, compare le nombre de coïncidences entre le rang d'un tirage et le numéro de la boule obtenue, avec puis sans remise. La partie I établit deux expressions de $e^{-1}$. La partie II traite les tirages avec remise. Les parties III et IV relient les tirages sans remise aux points fixes d'une permutation. La partie V donne un algorithme de calcul de la loi exacte.

## Partie I

### Q1
#### Solution

**1. a)** La fonction $f:x\mapsto\ln(1-x)$ est dérivable en zéro, avec $f(0)=0$ et $f'(0)=-1$. Par définition de la dérivée,

$$\boxed{\lim_{x\to0^+}\frac{\ln(1-x)}{x}=-1}$$

### Q2
#### Solution

**1. b)** Pour $n\ge2$, le logarithme de $(1-1/n)^n$ est $\ln(1-1/n)/(1/n)$. D'après la question précédente, il tend vers $-1$. Par continuité de l'exponentielle,

$$\boxed{\lim_{n\to\infty}\left(1-\frac1n\right)^n=e^{-1}}$$

### Q3
#### Solution

**2. a)** Pour $n\ge0$, posons

$$R_n=\int_0^1\frac{(1-u)^n}{n!}e^{-u}\,du.$$

On a $R_0=1-e^{-1}$. Pour $n\ge1$, une intégration par parties donne

$$
\begin{aligned}
R_n
&=\left[-\frac{(1-u)^n}{n!}e^{-u}\right]_0^1-R_{n-1}\\
&=\frac1{n!}-R_{n-1}.
\end{aligned}
$$

Partant de $e^{-1}=1-R_0$ et remplaçant à chaque rang $R_{n-1}$ par $1/n!-R_n$, on obtient par récurrence

$$\boxed{e^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}+(-1)^{n+1}\int_0^1\frac{(1-u)^n}{n!}e^{-u}\,du}$$

### Q4
#### Solution

**2. b)** Sur $]0,1[$, l'intégrande est strictement positif et strictement inférieur à $(1-u)^n/n!$. L'intégrale de ce majorant sur $[0,1]$ vaut $1/(n+1)!$. Ainsi,

$$\boxed{0<R_n<\frac1{(n+1)!}\le\frac1{n!}}$$

### Q5
#### Solution

**2. c)** La valeur absolue de la différence entre $e^{-1}$ et la somme de la question 2. a) est $R_n$, qui tend vers zéro par l'encadrement précédent. Donc

$$\boxed{e^{-1}=\lim_{n\to\infty}\sum_{k=0}^n\frac{(-1)^k}{k!}}$$

## Partie II

### Q6
#### Solution

**1.** Au rang $i$, une seule des $N$ boules équiprobables est $B_i$. L'indicatrice $X_i$ a donc pour espérance $\boxed{\mathbb E(X_i)=1/N}$. Par linéarité,

$$\boxed{\mathbb E(S_N)=1}$$

### Q7
#### Solution

**2. a)** Si $k>N$, l'événement est impossible : **$p(N,k)=0$**. Les $X_i$ dépendent de tirages indépendants et suivent toutes la loi de Bernoulli de paramètre $1/N$. Pour obtenir exactement $k$ succès, on choisit leurs $k$ rangs, puis on impose un échec à chacun des autres rangs. Il vient

$$\boxed{p(N,k)=\binom Nk\left(\frac1N\right)^k\left(1-\frac1N\right)^{N-k}\qquad(0\le k\le N)}$$

Pour $N=1$, le tirage réussit certainement : $p(1,1)=1$ et $p(1,0)=0$, conformément à la convention du produit vide.

### Q8
#### Solution

**2. b)** Fixons $k\ge0$. Pour $N>\max(k,1)$,

$$p(N,k)=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac jN\right)\left(1-\frac1N\right)^N\left(1-\frac1N\right)^{-k}.$$

Le produit, vide si $k=0$, tend vers $1$ car il contient un nombre fixe de facteurs. Le dernier facteur tend aussi vers $1$. La partie I donne alors

$$\boxed{\lim_{N\to\infty}p(N,k)=\frac{e^{-1}}{k!}}$$

## Partie III

### Q9
#### Solution

**1. a)** Seule l'identité fixe tous les éléments. Si $N-1$ éléments sont fixes, leurs images sont déjà occupées ; par bijectivité, le dernier élément est lui aussi fixe. Ainsi,

$$\boxed{\bigl(F(N,N),F(N,N-1)\bigr)=(1,0)}$$

### Q10
#### Solution

**1. b)** Les classes de permutations ayant exactement $k$ points fixes, pour $0\le k\le N$, forment une partition de l'ensemble des permutations de $E_N$. Cet ensemble a $N!$ éléments, donc

$$\boxed{\sum_{k=0}^N F(N,k)=N!}$$

### Q11
#### Solution

**2. a)** Notons $\alpha_m=F(m,0)$, avec $\alpha_0=1$. On choisit d'abord l'ensemble des $k$ points fixes, de $\binom Nk$ façons. La permutation doit induire sur son complément une permutation sans point fixe ; il y a $\alpha_{N-k}$ choix. Réciproquement, chaque paire de choix définit une seule permutation convenable. Ainsi,

$$\boxed{F(N,k)=\binom Nk\alpha_{N-k}\qquad(0\le k\le N)}$$

### Q12
#### Solution

**2. b)** En sommant cette égalité sur $k$ puis en divisant par $N!$, on obtient

$$\boxed{\sum_{k=0}^N\frac1{k!}\frac{\alpha_{N-k}}{(N-k)!}=1}$$

### Q13
#### Solution

**2. c)** Posons $u_m=\alpha_m/m!$ et $b_m=\sum_{j=0}^m(-1)^j/j!$. En regroupant les termes d'indice total $\ell=j+k$, on a

$$
\begin{aligned}
\sum_{k=0}^m\frac{b_{m-k}}{k!}
&=\sum_{k=0}^m\sum_{j=0}^{m-k}\frac{(-1)^j}{j!\,k!}\\
&=\sum_{\ell=0}^m\frac1{\ell!}\sum_{j=0}^{\ell}\binom{\ell}{j}(-1)^j\\
&=1.
\end{aligned}
$$

En effet, la somme intérieure vaut $1$ si $\ell=0$ et $0$ sinon, par le binôme de Newton.

On a $u_0=b_0=1$. Supposons $u_j=b_j$ pour tout $j<N$. Dans l'identité de la question 2. b) et celle que l'on vient de démontrer au rang $m=N$, tous les termes d'indice $k\ge1$ coïncident. Les termes d'indice $k=0$ sont donc égaux : $u_N=b_N$. La récurrence établit

$$\boxed{\frac{\alpha_N}{N!}=\sum_{k=0}^N\frac{(-1)^k}{k!}}$$

### Q14
#### Solution

**2. d)** Le membre de droite est la somme partielle étudiée en I.2. c). Par conséquent,

$$\boxed{\lim_{N\to\infty}\frac{\alpha_N}{N!}=e^{-1}}$$

## Partie IV

### Q15
#### Solution

**1. a)** Un ordre de sortie est une permutation uniforme des $N$ boules. Parmi les $N!$ ordres, $(N-1)!$ placent $B_i$ au rang $i$. Comme $Y_i$ est l'indicatrice de cet événement,

$$\boxed{\mathbb E(Y_i)=\frac1N}$$

Pour $i<j$, le produit $Y_iY_j$ indique la réalisation des deux placements prescrits. Il reste $(N-2)!$ ordres possibles, d'où

$$\boxed{\mathbb E(Y_iY_j)=\frac1{N(N-1)}}$$

### Q16
#### Solution

**1. b)** Par définition de la covariance, on soustrait de cette dernière espérance le produit des espérances marginales, soit $1/N^2$. Il vient

$$\boxed{\operatorname{Cov}(Y_i,Y_j)=\frac1{N^2(N-1)}}$$

### Q17
#### Solution

**1. c)** Cette covariance est strictement positive. Or deux variables indépendantes admettant des moments d'ordre deux ont une covariance nulle. **Les variables $Y_i$ et $Y_j$ ne sont donc pas indépendantes.**

### Q18
#### Solution

**2.** Par linéarité, $\boxed{\mathbb E(T_N)=1}$. Chaque $Y_i$ est une variable de Bernoulli de paramètre $1/N$. En tenant compte des $\binom N2$ paires d'indices distincts,

$$
\begin{aligned}
\operatorname{Var}(T_N)
&=\sum_{i=1}^N\operatorname{Var}(Y_i)+2\sum_{i<j}\operatorname{Cov}(Y_i,Y_j)\\
&=N\frac1N\left(1-\frac1N\right)+N(N-1)\frac1{N^2(N-1)}\\
&=1.
\end{aligned}
$$

Ainsi, **$\operatorname{Var}(T_N)=1$** dès $N\ge2$.

### Q19
#### Solution

**3. a)** Si $k>N$, **$q(N,k)=0$**. Sinon, $T_N$ compte les points fixes de la permutation des numéros de sortie. Il y a $F(N,k)$ permutations favorables sur $N!$, d'où, par III.2. a),

$$\boxed{q(N,k)=\frac{\alpha_{N-k}}{k!(N-k)!}\qquad(0\le k\le N)}$$

### Q20
#### Solution

**3. b)** Pour $k$ fixé, $N-k$ tend vers l'infini. D'après III.2. d), le quotient $\alpha_{N-k}/(N-k)!$ tend vers $e^{-1}$. Ainsi,

$$\boxed{\lim_{N\to\infty}q(N,k)=\frac{e^{-1}}{k!}}$$

C'est la même limite qu'en II.2. b) : les deux modèles ont pour loi limite la loi de Poisson de paramètre $1$.

## Partie V

### Q21
#### Solution

**1.** En retranchant les sommes partielles de III.2. c) aux rangs $n$ et $n-1$ puis en multipliant par $n!$, on trouve

$$\alpha_n-n\alpha_{n-1}=(-1)^n.$$

Pour $n\ge2$, on additionne cette égalité à celle de rang $n-1$. Les seconds membres s'annulent, d'où

$$\boxed{\alpha_n=(n-1)(\alpha_{n-1}+\alpha_{n-2})}$$

### Q22
#### Solution

**2. a)** Notons $Q(N,k)=q(N,N-k)$. D'après IV.3. a),

$$Q(N,k)=\frac{\alpha_k}{k!(N-k)!}.$$

Comme $\alpha_0=1$ et $\alpha_1=0$, les valeurs initiales sont

$$\boxed{\bigl(Q(N,0),Q(N,1)\bigr)=\left(\frac1{N!},0\right)}$$

### Q23
#### Solution

**2. b)** Pour $N$ fixé, abrégeons $Q(N,k)$ en $Q_k$. Divisons la relation de V.1 au rang $k$ par $k!(N-k)!$. En remplaçant $\alpha_j$ par $j!(N-j)!Q_j$ pour $j=k-1$ et $j=k-2$, puis en simplifiant les factorielles, on obtient

$$\boxed{Q_k=\frac{N-k+1}{k}\bigl((k-1)Q_{k-1}+(N-k+2)Q_{k-2}\bigr)\qquad(2\le k\le N)}$$

### Q24
#### Solution

**3.** Les entiers $A_k=N!Q_k$ vérifient la même récurrence homogène que $Q_k$, avec $A_0=1$ et $A_1=0$. Ce sont les effectifs $F(N,N-k)$ : la division par $k$ dans la récurrence est donc exacte et la somme des effectifs vaut $N!$. On peut normaliser à la fin.

```python
from fractions import Fraction

def liste(N, fixes=False):
    A = [1] + [0] * N
    for k in range(2, N + 1):
        m = N - k + 1
        A[k] = m * ((k - 1) * A[k - 1] + (m + 1) * A[k - 2]) // k
    total = sum(A)
    ordre = reversed(A) if fixes else A
    return [Fraction(a, total) for a in ordre]
```

`liste(N)` fournit les $Q(N,k)$ pour $k$ croissant de $0$ à $N$. `liste(N, fixes=True)` fournit les $q(N,k)$ dans l'ordre croissant de $k$, sans recalcul des effectifs. **Le remplissage prend un nombre linéaire d'opérations arithmétiques, suivi d'une normalisation par valeur**, sans calcul répété de factorielles.

## Bilan

Avec remise, $S_N$ suit une loi binomiale de paramètres $N$ et $1/N$. Sans remise, $T_N$ compte les points fixes d'une permutation uniforme ; ses indicatrices ont des covariances positives. Les lois exactes diffèrent, mais les deux probabilités d'obtenir exactement $k$ coïncidences tendent vers $e^{-1}/k!$ pour chaque entier $k$ fixé.
