# Centrale-Supélec TSI — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures avec calculatrice autorisée, comporte 40 questions. Les parties I et II établissent une formule explicite et deux séries génératrices des nombres de Fibonacci. La partie III étudie une série de Fourier. Les parties IV et V appliquent la récurrence de Fibonacci à la première apparition de deux Pile consécutifs, puis à la décomposition et au codage des entiers.

## Partie I — Préliminaires

### I.A

### Q1
#### Solution

À partir de $F_0=0$ et de $F_1=1$, les additions successives donnent :

$$
\begin{aligned}
(F_0,\ldots,F_7)&=(0,1,1,2,3,5,8,13),\\
(F_8,\ldots,F_{15})&=(21,34,55,89,144,233,377,610).
\end{aligned}
$$

### Q2
#### Solution

Les termes sont entiers par récurrence, car les deux premiers le sont et la somme de deux entiers est entière. Comme $F_1=F_2=1$, la récurrence donne également $F_n\geq 1$ pour $n\geq 1$. Pour $n\geq 2$,

$$F_{n+1}-F_n=F_{n-1}\geq 1.$$

**La suite est donc strictement croissante à partir du rang 2.**

### Q3
#### Solution

En sommant les accroissements de Q2 à partir de $F_2=1$, on obtient $F_n\geq n-1$ pour $n\geq 2$. La suite n’est pas convergente :

$$\boxed{\lim_{n\to+\infty}F_n=+\infty}$$

### I.B

### Q4
#### Solution

Le discriminant de $x^2-x-1$ vaut $5$. La plus grande racine est $(1+\sqrt{5})/2=\varphi$. Le produit des racines valant $-1$, l’autre est $-1/\varphi$. Ainsi,

$$\boxed{\mathcal S=\{\varphi,-1/\varphi\}}$$

### Q5
#### Solution

En divisant $\varphi^2=\varphi+1$ par $\varphi$, on obtient $\varphi-\varphi^{-1}=1$. Par conséquent, $\varphi+\varphi^{-1}=2\varphi-1=\sqrt{5}$. Enfin, $(\sqrt{5}-1)/2=\varphi^{-1}$, tandis que $(\sqrt{5}+1)/2=\varphi$. Leur quotient donne

$$\boxed{\psi=\varphi^{-2}=\frac{1}{\varphi+1}}$$

### Q6
#### Solution

Pour chacune des racines $r$ de Q4, multiplier $r^2=r+1$ par $r^n$ montre que $(r^n)$ vérifie la récurrence de Fibonacci. Il en va donc de même de la suite de terme général $(\varphi^n-(-1/\varphi)^n)/\sqrt{5}$. Ses termes de rangs 0 et 1 valent respectivement $0$ et $(\varphi+\varphi^{-1})/\sqrt{5}=1$. Les deux valeurs initiales et la récurrence déterminent toute la suite, d’où

$$\boxed{F_n=\frac{\varphi^n-(-1)^n\varphi^{-n}}{\sqrt{5}}\qquad(n\in\mathbb N)}$$

## Partie II — Séries génératrices de Fibonacci

### II.A

### Q7
#### Solution

Le quotient de $F_n$ par $\varphi^n/\sqrt{5}$ vaut $1-(-\varphi^{-2})^n$. Comme $\varphi>1$, ce quotient tend vers 1. Ainsi,

$$\boxed{F_n\underset{n\to\infty}{\sim}\frac{\varphi^n}{\sqrt{5}}}$$

### Q8
#### Solution

D’après Q7, $F_{n+1}/F_n\to\varphi$. Pour les coefficients de la seconde série, le rapport de deux coefficients successifs est $F_{n+1}/((n+1)F_n)$, qui tend vers 0. La règle de d’Alembert donne, pour la série ordinaire et la série exponentielle respectivement,

$$\boxed{(R_A,R_B)=(1/\varphi,+\infty)}$$

### II.B

### Q9
#### Solution

Pour $|x|<1/\varphi$, les séries considérées convergent absolument. En multipliant la récurrence par $x^{n+2}$ et en sommant, on obtient

$$
\begin{aligned}
A(x)-x
&=\sum_{n=0}^{\infty}(F_{n+1}+F_n)x^{n+2}\\
&=xA(x)+x^2A(x).
\end{aligned}
$$

On a utilisé $F_0=0$ et $F_1=1$. Ainsi,

$$\boxed{(1-x-x^2)A(x)=x}$$

### Q10
#### Solution

Par Q5, $(1-\varphi x)(1+x/\varphi)=1-x-x^2$. Le numérateur de la différence, après réduction au même dénominateur, est $(\varphi+\varphi^{-1})x/\sqrt{5}=x$. Donc, pour $x\notin\{-\varphi,1/\varphi\}$,

$$\boxed{\frac{1}{\sqrt{5}}\left(\frac{1}{1-\varphi x}-\frac{1}{1+x/\varphi}\right)=\frac{x}{1-x-x^2}}$$

### Q11
#### Solution

La série géométrique de raison $\varphi x$ donne

$$\frac{1}{1-\varphi x}=\sum_{n=0}^{\infty}\varphi^n x^n \qquad (|x|<1/\varphi).$$

Celle de raison $-x/\varphi$ donne

$$\frac{1}{1+x/\varphi}=\sum_{n=0}^{\infty}(-1)^n\varphi^{-n}x^n \qquad (|x|<\varphi).$$

Une série géométrique converge exactement lorsque sa raison est de module strictement inférieur à 1. Les rayons sont donc **$1/\varphi$ et $\varphi$**, dans cet ordre.

### Q12
#### Solution

Sur l’intervalle $|x|<1/\varphi$, Q9 et Q10 identifient $A$ à la différence des deux fonctions de Q11 divisée par $\sqrt{5}$. Par unicité du développement en série entière en 0, le coefficient de $x^n$ est

$$\boxed{F_n=\frac{\varphi^n-(-1)^n\varphi^{-n}}{\sqrt{5}}}$$

### II.C

### Q13
#### Solution

En substituant l’expression de Q6 à $F_n$ dans $B(x)$, on obtient la différence de deux séries exponentielles convergentes sur $\mathbb R$ :

$$\boxed{B(x)=\frac{e^{\varphi x}-e^{-x/\varphi}}{\sqrt{5}}\qquad(x\in\mathbb R)}$$

### Q14
#### Solution

On a $1+\varphi=\varphi^2$. En divisant $\varphi^2-\varphi=1$ par $\varphi^2$, on obtient aussi $1-1/\varphi=\varphi^{-2}$. Il vient, pour tout réel $x$,

$$
\begin{aligned}
e^x B(x)
&=\frac{e^{\varphi^2 x}-e^{\varphi^{-2}x}}{\sqrt{5}}\\
&=\sum_{n=0}^{\infty}\frac{\varphi^{2n}-\varphi^{-2n}}{\sqrt{5}}\frac{x^n}{n!}.
\end{aligned}
$$

Par Q6 au rang $2n$, on conclut :

$$\boxed{e^xB(x)=\sum_{n=0}^{\infty} F_{2n}\frac{x^n}{n!}}$$

### Q15
#### Solution

On a $B^{(k)}(0)=F_k$ par dérivation de sa série entière. Toutes les dérivées de l’exponentielle valent 1 en 0. La formule de Leibniz appliquée au membre de gauche de Q14, puis la dérivation du membre de droite au même ordre, donnent

$$\boxed{\sum_{k=0}^{n}\binom{n}{k}F_k=F_{2n}\qquad(n\in\mathbb N)}$$

## Partie III — Représentation intégrale de la suite de Fibonacci

### III.A

### Q16
#### Solution

Pour $k\geq 1$, la fonction $x\mapsto f(x)\sin(2kx)$ est $\pi$-périodique. Son intégrale sur une période ne dépend pas de l’origine de l’intervalle. De plus, elle est impaire puisque $f$ est paire. Par conséquent,

$$b_k=\frac{2}{\pi}\int_{-\pi/2}^{\pi/2}f(x)\sin(2kx)\,dx=0.$$

### Q17
#### Solution

La même invariance de l’intégrale sur une période s’applique à $f$ :

$$\boxed{a_0=\frac{1}{\pi}\int_{-\pi/2}^{\pi/2}f(x)\,dx}$$

### Q18
#### Solution

Sur $]-\pi/2,\pi/2[$, le changement de variable $t=\tan x$ donne $\sin^2x=t^2/(1+t^2)$ et $dx=dt/(1+t^2)$. Les bornes deviennent $-\infty$ et $+\infty$. Ainsi,

$$
\begin{aligned}
a_0&=\frac{1}{\pi}\int_{-\infty}^{+\infty}\frac{dt}{1+5t^2}\\
&=\frac{1}{\pi\sqrt{5}}\left[\arctan(\sqrt{5}\,t)\right]_{-\infty}^{+\infty}.
\end{aligned}
$$

Il vient $\boxed{a_0=1/\sqrt{5}}$.

### III.B

### Q19
#### Solution

La fonction $f$ est $\pi$-périodique et de classe $C^1$ sur $\mathbb R$, son dénominateur ne s’annulant pas. Par le théorème de Dirichlet, sa série de Fourier converge en tout point vers $f(x)$. Avec Q16, Q18 et les $a_k$ admis, on obtient

$$\boxed{f(x)=\frac{1}{\sqrt{5}}+\frac{2}{\sqrt{5}}\sum_{k=1}^{\infty}\psi^k\cos(2kx)\qquad(x\in\mathbb R)}$$

### Q20
#### Solution

Comme $0<\psi<1$, la série de Q19 converge uniformément par majoration géométrique. On peut la multiplier par $f$, qui est bornée, et l’intégrer terme à terme. Par définition des coefficients,

$$
\begin{aligned}
\int_0^\pi f(x)^2\,dx
&=\pi a_0^2+\frac{\pi}{2}\sum_{k=1}^{\infty}a_k^2\\
&=\frac{\pi}{5}\left(1+2\sum_{k=1}^{\infty}\psi^{2k}\right)\\
&=\frac{\pi}{5}\frac{1+\psi^2}{1-\psi^2}.
\end{aligned}
$$

Avec $\psi=(\sqrt{5}-1)/(\sqrt{5}+1)$, le dernier quotient se simplifie en $12/(4\sqrt{5})$. Ainsi,

$$\boxed{\int_0^\pi\frac{dx}{(1+4\sin^2x)^2}=\frac{3\pi}{5\sqrt{5}}}$$

## Partie IV — Temps d’attente de (Pile, Pile) dans un jeu de pile ou face infini

### IV.A

### Q21
#### Solution

Posons $p_n=\mathbb P(Y=n)$. Pour $n\geq 1$, chaque mot de longueur $n+1$ décrivant les premiers lancers a pour probabilité $2^{-(n+1)}$. Les mots favorables sont :

| $n$ | Premiers lancers réalisant $Y=n$ | $p_n$ |
|---|---|---|
| 1 | `11` | $1/4$ |
| 2 | `011` | $1/8$ |
| 3 | `0011`, `1011` | $1/8$ |
| 4 | `00011`, `01011`, `10011` | $3/32$ |

### IV.B

### Q22
#### Solution

Pour $n\geq 0$, la première paire commence en $n+2$ si et seulement si les $n$ premiers lancers ne comportent pas de paire, puis si les trois lancers suivants sont `011`. Le zéro est nécessaire pour exclure une paire commençant en $n+1$. Par indépendance de ces trois lancers et du préfixe,

$$\boxed{p_{n+2}=\frac18\,\mathbb P(C_n)}$$

Cette description inclut le préfixe vide lorsque $n=0$.

### Q23
#### Solution

Si $C_n$ est réalisé et $X_1=1$, alors $X_2=0$, faute de quoi les deux premiers lancers seraient deux Pile consécutifs. L’inclusion réciproque est immédiate, d’où

$$\boxed{\{X_1=1\}\cap C_n=\{X_1=1\}\cap\{X_2=0\}\cap C_n}$$

### Q24
#### Solution

Notons $c_n=\mathbb P(C_n)$. Les mots réalisant $C_n$ commencent soit par `0`, suivi d’un mot sans paire de longueur $n-1$, soit par `10`, suivi d’un tel mot de longueur $n-2$. Les deux cas sont disjoints. Chaque suffixe est indépendant du préfixe imposé et a même loi qu’une liste de premiers lancers de même longueur. Ainsi,

$$\boxed{c_n=\tfrac12c_{n-1}+\tfrac14c_{n-2}\qquad(n\geq 2)}$$

### Q25
#### Solution

Pour $n\geq 2$, il suffit de diviser la relation de Q24 par 8 et d’appliquer Q22 aux trois termes. Pour $n=1$, Q21 donne $\tfrac12p_2+\tfrac14p_1=\tfrac18=p_3$. Donc

$$\boxed{p_{n+2}=\tfrac12p_{n+1}+\tfrac14p_n\qquad(n\geq 1)}$$

### Q26
#### Solution

Posons $u_n=2^{n+1}p_n$ pour $n\geq 1$. La relation de Q25 devient $u_{n+2}=u_{n+1}+u_n$. Or $u_1=u_2=1$ d’après Q21. Ce sont les valeurs de $F_1$ et $F_2$, d’où, par récurrence,

$$\boxed{\mathbb P(Y=n)=\frac{F_n}{2^{n+1}}\qquad(n\geq 1)}$$

### IV.C

### Q27
#### Solution

Comme $\varphi<2$, le point $1/2$ est intérieur à l’intervalle de convergence de $A$. Par Q9, $A(1/2)=2$. En sommant les masses de Q26 et en utilisant $F_0=0$, on obtient

$$
\begin{aligned}
\mathbb P(Y\geq 1)&=\tfrac12 A(1/2)\\
&=1.
\end{aligned}
$$

Ainsi, $\boxed{\mathbb P(Y=0)=0}$.

### Q28
#### Solution

**Presque sûrement, deux Pile consécutifs sont obtenus au bout d’un nombre fini de lancers.** L’événement « ne jamais obtenir deux Pile consécutifs » est de probabilité nulle.

### Q29
#### Solution

La série dérivée de $A$ converge en $1/2$, car $1/2<1/\varphi$. La variable $Y$, positive ou nulle, admet donc une espérance finie donnée par

$$
\begin{aligned}
\mathbb E(Y)&=\sum_{n=1}^{\infty}\frac{nF_n}{2^{n+1}}\\
&=\tfrac14 A'(1/2).
\end{aligned}
$$

Or la dérivée de $A(x)=x/(1-x-x^2)$ est

$$A'(x)=\frac{1+x^2}{(1-x-x^2)^2}.$$

On trouve $A'(1/2)=20$, donc $\boxed{\mathbb E(Y)=5}$.

## Partie V — Décomposition d’un entier

### V.A

### Q30
#### Solution

- **Oui** pour $100=3+8+89$ : les indices sont $4,6,11$, tous au moins égaux à 2 et d’écarts au moins égaux à 2.
- **Non** pour $100=1+2+8+89$ : $1=F_2$ et $2=F_3$ sont consécutifs.
- **Non** pour $100=3+8+34+55$ : $34=F_9$ et $55=F_{10}$ sont consécutifs.

### Q31
#### Solution

En retranchant successivement le plus grand terme disponible ne dépassant pas le reste, on trouve

$$\boxed{32=3+8+21}$$

Les indices sont $4,6,8$. De même, après avoir retranché $233$ de $272$, il reste $39$, puis $5$ après soustraction de $34$. Ainsi,

$$\boxed{272=5+34+233}$$

Les indices $5,9,13$ conviennent.

### V.B

### Q32
#### Solution

Procédons par récurrence sur le nombre $r$ de termes. Pour $r=1$, l’encadrement résulte de $n=F_{k_1}$ et de la croissance stricte à partir du rang 2.

Pour $r\geq 2$, supposons la propriété établie pour $r-1$ termes. Le préfixe de somme $m=n-F_{k_r}$ est une F-décomposition ; l’hypothèse donne $m<F_{k_{r-1}+1}$. Or $k_{r-1}+1\leq k_r-1$, d’où $m<F_{k_r-1}$. En ajoutant $F_{k_r}$ et en appliquant la récurrence de Fibonacci, on obtient $n<F_{k_r+1}$. La minoration est immédiate par positivité. Ainsi,

$$\boxed{F_{k_r}\leq n<F_{k_r+1}}$$

### Q33
#### Solution

Par Q32 et la croissance stricte à partir de $F_2$, le plus grand indice d’une F-décomposition est nécessairement le plus grand $k\geq 2$ tel que $F_k\leq n$. Deux décompositions ont donc le même dernier terme. Après soustraction, soit le reste est nul et les deux décompositions sont épuisées, soit on applique le même argument au reste, strictement plus petit. Cette descente dans les entiers naturels se termine : **la F-décomposition, si elle existe, est unique.**

### Q34
#### Solution

Prouvons l’existence par récurrence forte. L’entier $1=F_2$ convient. Pour $n>1$, supposons l’existence acquise pour tout entier de 1 à $n-1$. Soit $k$ le plus grand indice tel que $F_k\leq n$ ; il existe car $F_2=1$ et $F_j\to+\infty$. Le reste $m=n-F_k$ vérifie

$$0\leq m<F_{k+1}-F_k=F_{k-1}.$$

Si $m=0$, le terme $F_k$ suffit. Sinon, $m<n$ a une F-décomposition. Chacun de ses termes est au plus égal à $m$, donc strictement inférieur à $F_{k-1}$. Ses indices sont ainsi au plus égaux à $k-2$. On peut adjoindre $F_k$ sans créer deux indices consécutifs. L’existence est établie et Q33 assure l’unicité : **tout entier naturel non nul admet une unique F-décomposition.**

### V.C

### Q35
#### Solution

```python
def fibonacci(p):
    termes = [0]
    if p >= 1:
        termes.append(1)
    for k in range(2, p + 1):
        termes.append(termes[-1] + termes[-2])
    return termes
```

Chaque ajout à l’indice $k$ calcule $F_k$ à partir des deux termes précédents ; pour $p=0$, la liste est `[0]`.

### Q36
#### Solution

```python
def recherche(n):
    p = 0
    a, b = 0, 1
    while b <= n:
        a, b = b, a + b
        p += 1
    return p
```

Le couple `(a, b)` vaut toujours $(F_p,F_{p+1})$. À l’arrêt, $F_p\leq n<F_{p+1}$ ; la boucle termine puisque $F_p\to+\infty$.

### Q37
#### Solution

```python
def Fdecomposition(n):
    p = recherche(n)
    poids = fibonacci(p)
    reste = n
    choix = []
    for k in range(p, 1, -1):
        if poids[k] <= reste:
            choix.append(poids[k])
            reste -= poids[k]
    return choix[::-1]
```

Le parcours décroissant réalise les soustractions de Q34. Il sélectionne les valeurs par ordre décroissant ; la dernière ligne les renvoie par ordre croissant.

### V.D

### Q38
#### Solution

Les poids de $F_2$ à $F_{11}$ sont $1,2,3,5,8,13,21,34,55,89$. Les seuls poids retenus pour $100$ sont $3,8,89$. En marquant ces trois positions puis en ajoutant le 1 final, on obtient **`[0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1]`**.

### Q39
#### Solution

```python
def codage(n):
    p = recherche(n)
    poids = fibonacci(p)
    bits = [0] * (p - 1)
    reste = n
    for k in range(p, 1, -1):
        if poids[k] <= reste:
            bits[k - 2] = 1
            reste -= poids[k]
    return bits + [1]
```

L’indice Python `k - 2` correspond au poids $F_k$. Le 1 ajouté après le parcours est le marqueur final.

### Q40
#### Solution

```python
def decodage(bits):
    if bits[-2:] != [1, 1]:
        raise ValueError("fin de code invalide")
    total = 0
    a, b = 1, 2
    precedent = 0
    for bit in bits[:-1]:
        if precedent == 1 and bit == 1:
            raise ValueError("deux poids voisins")
        total += bit * a
        a, b = b, a + b
        precedent = bit
    return total
```

Sur une liste binaire codant un entier, le dernier bit de données vaut 1 et aucun couple de bits de données consécutifs ne vaut `11`. La boucle ignore le marqueur final et additionne les poids $F_2,F_3,\ldots$ marqués. Sur la liste de Q38, elle renvoie **100**.

## Bilan

La formule explicite de $F_n$ et la fraction génératrice $A(x)=x/(1-x-x^2)$ donnent accès aux identités de sommation et à la loi de $Y$. Le premier couple de Pile apparaît presque sûrement et son rang de début a pour espérance 5. Enfin, l’encadrement de Q32 impose le plus grand terme de toute F-décomposition ; la borne sur le reste prouve que ce choix peut être répété et justifie l’algorithme de codage.
