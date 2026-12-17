# Centrale-Supélec PC — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d5e62c0344f6460ff1da9d02684ed8ab8b9d12e6#diff-69db2a90d34006f59f4881e663ff02bbee8ee0b13912cd2fae869b8fbb919ea8) |

## Présentation du sujet

L'épreuve dure quatre heures, calculatrice autorisée. Les 41 questions portent sur le calcul de sommes : séries entières et identités de coefficients en partie I, permutation de deux sommations en partie II, lois discrètes et premier retour à l'équilibre d'un jeu de pile ou face en partie III. On prend $n^0=1$ pour tout entier naturel $n$, conformément à l'évaluation du polynôme constant $X^0$.

## Partie I — Utilisation de séries entières

**I.A – Une première formule**

### Q1
#### Solution

La série géométrique a pour **rayon de convergence $1$**. Pour $|x|<1$,

$$\boxed{\sum_{n=0}^{\infty}x^n=\frac{1}{1-x}}$$

### Q2
#### Solution

On dérive terme à terme la série géométrique sur $]-1,1[$, puis on multiplie par $x$. La dérivation et ce décalage des puissances conservent le rayon de convergence. Ainsi, **le rayon vaut $1$** et, pour $|x|<1$,

$$\boxed{\sum_{n=0}^{\infty}nx^n=\frac{x}{(1-x)^2}}$$

### Q3
#### Solution

La dérivée d'ordre $k$ de la série géométrique a encore pour rayon $1$. La multiplication par $x^k/k!$ ne change pas ce rayon et transforme le terme d'indice $n\ge k$ en $\binom nk x^n$. Les coefficients pour $n<k$ étant nuls, on obtient, pour $|x|<1$,

$$\begin{aligned}
\sum_{n=0}^{\infty}\binom nk x^n
&=\frac{x^k}{k!}\frac{\mathrm d^k}{\mathrm dx^k}\left(\frac{1}{1-x}\right)\\
&=\boxed{\frac{x^k}{(1-x)^{k+1}}}.
\end{aligned}$$

C'est la formule (I.1), valable aussi pour $k=0$.

**I.B – Utilisation d'une famille de polynômes**

### Q4
#### Solution

Pour $n\ge1$, le quotient des coefficients consécutifs de la série définissant $f_k$ vaut $(1+1/n)^k$ et tend vers $1$. Le rayon est donc $1$ : **$f_k$ est définie sur $]-1,1[$ pour tout $k\in\mathbb N$.**

### Q5
#### Solution

Pour chaque $j$, le polynôme $H_j$ est de degré $j$ et de coefficient dominant $1/j!$. Les degrés étant distincts, la famille $(H_0,\ldots,H_k)$ est libre. Elle compte $k+1$ éléments dans $\mathbb R_k[X]$, de dimension $k+1$ : **c'est une base**. Le polynôme $X^k$ y admet donc une unique décomposition

$$\boxed{X^k=\sum_{j=0}^k\alpha_{k,j}H_j}.$$

### Q6
#### Solution

Pour $j\ge1$, on a $H_j(0)=0$, tandis que $H_0(0)=1$. L'évaluation en zéro donne **$\alpha_{0,0}=1$ et $\alpha_{k,0}=0$ pour $k\ge1$**. Par comparaison des coefficients de degré $k$, on obtient, pour tout $k\ge0$,

$$\boxed{\alpha_{k,k}=k!}.$$

### Q7
#### Solution

Pour tout entier $j\ge0$, on a $H_i(j)=\binom ji$, y compris pour $i>j$ puisque le produit définissant $H_i(j)$ contient alors un facteur nul. Évaluons la décomposition de Q5 en $j$, avec $1\le j\le k$. Le terme d'indice $j$ est $\alpha_{k,j}$, d'où

$$\boxed{\alpha_{k,j}=j^k-\sum_{i=0}^{j-1}\binom ji\alpha_{k,i}}.$$

### Q8
#### Solution

Pour $0\le j\le k$, on calcule successivement les coefficients de la ligne d'indice $k$ jusqu'au rang $j$.

```python
def alpha(k, j):
    if k == 0:
        a = [1]
    else:
        a = [0]
    for h in range(1, j + 1):
        somme = 0
        for i in range(0, h):
            somme = somme + binome(h, i) * a[i]
        a.append(h**k - somme)
    return a[j]
```

### Q9
#### Solution

Pour $|x|<1$, on évalue Q5 en chaque entier $n$, puis on utilise (I.1). La somme sur $j$ est finie :

$$\begin{aligned}
f_k(x)
&=\sum_{j=0}^k\alpha_{k,j}\sum_{n=0}^{\infty}\binom nj x^n\\
&=\sum_{j=0}^k\alpha_{k,j}\frac{x^j}{(1-x)^{j+1}}.
\end{aligned}$$

La réduction au dénominateur $(1-x)^{k+1}$ donne le polynôme demandé :

$$\boxed{P_k=\sum_{j=0}^k\alpha_{k,j}X^j(1-X)^{k-j}}.$$

Deux numérateurs convenant à ce même dénominateur coïncideraient sur $]-1,1[$ ; leur différence aurait une infinité de racines et serait donc nulle. Ainsi **$P_k$ est unique**.

### Q10
#### Solution

Dans le terme d'indice $j$ de Q9, le monôme de degré $j+h$ a pour coefficient $\alpha_{k,j}(-1)^h\binom{k-j}{h}$. On additionne les contributions au même degré.

```python
def P(k):
    c = [0] * (k + 1)
    for j in range(0, k + 1):
        a = alpha(k, j)
        for h in range(0, k - j + 1):
            terme = a * binome(k - j, h)
            if h % 2 == 0:
                c[j + h] = c[j + h] + terme
            else:
                c[j + h] = c[j + h] - terme
    return c
```

### Q11
#### Solution

La dérivation terme à terme sur $]-1,1[$ donne $f_{k+1}(x)=xf_k'(x)$. À l'aide de Q9, il vient

$$f_{k+1}(x)=
\frac{x(1-x)P_k'(x)+(k+1)xP_k(x)}{(1-x)^{k+2}}.$$

Par unicité du numérateur,

$$\boxed{P_{k+1}=X(1-X)P_k'+(k+1)XP_k}.$$

### Q12
#### Solution

Comme $P_0=1$, la relation de Q11 donne $P_1=X$. Aux deux rangs suivants :

$$\begin{aligned}
P_2&=X(1-X)+2X^2\\
&=\boxed{X+X^2},\\
P_3&=X(1-X)(1+2X)+3X(X+X^2)\\
&=\boxed{X+4X^2+X^3}.
\end{aligned}$$

### Q13
#### Solution

Le polynôme $P_0$ est unitaire de degré $0$. Si $P_k$ est unitaire de degré $k$, Q11 donne $\deg P_{k+1}\le k+1$. Le coefficient de degré $k+1$ est la somme de $-k$, provenant de $-X^2P_k'$, et de $k+1$, provenant de $(k+1)XP_k$. Il vaut donc $1$. Par récurrence, **$P_k$ est unitaire de degré $k$ pour tout $k\ge0$.**

### Q14
#### Solution

Posons $T_k(x)=x^{k+1}P_k(1/x)$ pour $x>0$. Alors

$$T_k'(x)=(k+1)x^kP_k(1/x)-x^{k-1}P_k'(1/x).$$

Il en résulte

$$x(1-x)T_k'(x)+(k+1)xT_k(x)
=x^k(x-1)P_k'(1/x)+(k+1)x^{k+1}P_k(1/x).$$

Par Q11 évaluée en $1/x$, le membre de droite vaut $T_{k+1}(x)$. Ainsi $T_k$ et $P_k$ suivent la même récurrence. Comme $T_1(x)$ et $P_1(x)$ valent tous deux $x$, on a en particulier

$$\boxed{x^{k+1}P_k(1/x)=P_k(x)\qquad(k\ge1,\ 0<x<1)}.$$

### Q15
#### Solution

Notons $a_{k,j}$ le coefficient de degré $j$ de $P_k$, avec $a_{k,k+1}=0$. Le coefficient de degré $j$ de $X^{k+1}P_k(1/X)$ est $a_{k,k+1-j}$. Les deux polynômes de Q14 coïncidant sur un intervalle, on obtient

$$\boxed{a_{k,j}=a_{k,k+1-j}\qquad(0\le j\le k,\ k\ge1)}.$$

**I.C – Une dernière formule**

### Q16
#### Solution

Posons $d_n=\binom{2n}{n}$. Le quotient $d_{n+1}/d_n=(4n+2)/(n+1)$ tend vers $4$ : **$R=1/4$**. Soit $D$ la somme de la série. En multipliant la relation $(n+1)d_{n+1}=(4n+2)d_n$ par $x^n$ et en sommant pour $|x|<R$, on obtient

$$(1-4x)D'(x)=2D(x).$$

La dérivée de $x\mapsto\sqrt{1-4x}\,D(x)$ est donc nulle. Sa valeur en zéro étant $1$,

$$\boxed{\sum_{n=0}^{\infty}\binom{2n}{n}x^n=\frac{1}{\sqrt{1-4x}}\qquad(|x|<1/4)}.$$

### Q17
#### Solution

Intégrons terme à terme entre $0$ et $x$ à l'intérieur de l'intervalle de convergence :

$$\sum_{n=0}^{\infty}d_n\frac{x^{n+1}}{n+1}
=\frac{1-\sqrt{1-4x}}{2}.$$

Pour $0<|x|<1/4$, la division par $x$ donne (I.2) :

$$\boxed{\sum_{n=0}^{\infty}\frac{d_n}{n+1}x^n=\frac{1-\sqrt{1-4x}}{2x}}.$$

### Q18
#### Solution

Les séries de Q16 et Q17 sont absolument convergentes pour $|x|<R$. Leur produit de Cauchy donne, pour $0<|x|<R$,

$$\begin{aligned}
\sum_{n=0}^{\infty}\left(\sum_{k=0}^n\frac{d_k d_{n-k}}{k+1}\right)x^n
&=\frac{1-\sqrt{1-4x}}{2x}\frac{1}{\sqrt{1-4x}}\\
&=\boxed{\frac{1}{2x}\left(\frac{1}{\sqrt{1-4x}}-1\right)}.
\end{aligned}$$

### Q19
#### Solution

Dans le dernier membre de Q18, on retranche à $D(x)$ son terme constant $d_0=1$, puis on divise par $2x$. La série obtenue est $\frac12\sum_{n\ge0}d_{n+1}x^n$. Les deux développements de Q18 coïncident aussi en zéro par continuité. L'unicité des coefficients donne (I.3) :

$$\boxed{\sum_{k=0}^{n}\frac{1}{k+1}\binom{2k}{k}\binom{2n-2k}{n-k}
=\frac12\binom{2n+2}{n+1}}.$$

## Partie II — Étude de sommes doubles

**II.A – Applications**

**II.A.1) Une première application**

### Q20
#### Solution

Posons $r=|x|<1$. Puisque $|1-x^n|\ge1-r$ pour tout $n\ge1$,

$$\left|\frac{nx^n}{1-x^n}\right|\le\frac{nr^n}{1-r}.$$

Le majorant est sommable par Q2. La série demandée converge absolument. Pour chaque $n\ge1$, on développe $1/(1-x^n)$ en série géométrique, d'où

$$\boxed{\sum_{n=1}^{\infty}\frac{nx^n}{1-x^n}
=\sum_{n=1}^{\infty}\sum_{k=0}^{\infty}n x^{n(1+k)}}.$$

### Q21
#### Solution

En appliquant le calcul de Q20 à $r$, on obtient la sommabilité absolue :

$$\sum_{n=1}^{\infty}\sum_{k=0}^{\infty}n r^{n(1+k)}
\le\frac{1}{1-r}\sum_{n=1}^{\infty}nr^n<\infty.$$

On peut donc permuter les sommes de Q20. Avec $p=k+1$, la nouvelle somme intérieure vaut $\sum_{n\ge1}n(x^p)^n=x^p/(1-x^p)^2$ d'après Q2. La série ainsi regroupée converge absolument et

$$\boxed{\sum_{p=1}^{\infty}\frac{x^p}{(1-x^p)^2}
=\sum_{n=1}^{\infty}\frac{nx^n}{1-x^n}}.$$

**II.A.2) Une seconde application**

### Q22
#### Solution

Pour $k\ge1$, on a $0<1/(k^3(k+1))\le1/k^4$. La série majorante converge. Ainsi, pour chaque $n\ge1$, la somme à partir de $k=n$ est finie : **$u_n$ est bien défini.**

### Q23
#### Solution

Les termes étant positifs, on peut sommer d'abord sur $1\le n\le k$ :

$$\begin{aligned}
\sum_{n=1}^{\infty}u_n
&=\sum_{k=1}^{\infty}\frac{1}{k^3(k+1)}\sum_{n=1}^k n\\
&=\frac12\sum_{k=1}^{\infty}\frac{1}{k^2}\\
&=\boxed{\frac{\pi^2}{12}}.
\end{aligned}$$

La finitude du résultat prouve la convergence.

**II.B – Contre-exemples**

**II.B.1) Un premier contre-exemple**

### Q24
#### Solution

À $i$ fixé, la somme sur $j$ converge et vaut $-1+\sum_{h=1}^{\infty}2^{-h}=0$. La série des sommes de lignes est donc convergente et

$$\boxed{\sum_{i=0}^{\infty}\sum_{j=0}^{\infty}b_{i,j}=0}.$$

### Q25
#### Solution

À $j$ fixé, la somme sur $i$ est finie puisque $b_{i,j}=0$ pour $i>j$. Elle vaut

$$-1+\sum_{h=1}^{j}2^{-h}=-2^{-j}.$$

La série des sommes de colonnes est géométrique et donne

$$\boxed{\sum_{j=0}^{\infty}\sum_{i=0}^{\infty}b_{i,j}=-2}.$$

### Q26
#### Solution

**Non : les deux sommes itérées valent respectivement $0$ et $-2$.** Il n'y a pas sommabilité absolue, puisque les seuls termes diagonaux ont tous pour valeur absolue $1$.

**II.B.2) Un second contre-exemple**

### Q27
#### Solution

À $i$ fixé, la diagonale contribue pour $i$. Avec $h=j-i$, la somme des termes suivants est $-2i\sum_{h\ge1}3^{-h}=-i$. Chaque ligne est donc de somme nulle et

$$\boxed{\sum_{i=0}^{\infty}\sum_{j=0}^{\infty}c_{i,j}=0}.$$

### Q28
#### Solution

Pour $j$ fixé, les termes d'indice $i>j$ sont nuls, d'où la convergence. Posons

$$s_j=\sum_{i=0}^{\infty}c_{i,j}=j-2\sum_{i=0}^{j-1}i3^{i-j}.$$

On a $s_0=0$. En isolant le terme $i=j$ dans la partie non diagonale de la colonne suivante, on trouve

$$\begin{aligned}
s_{j+1}&=j+1-\frac{2j}{3}+\frac{s_j-j}{3}\\
&=1+\frac{s_j}{3}.
\end{aligned}$$

Ainsi $s_j-3/2$ est géométrique de raison $1/3$ et de premier terme $-3/2$. On obtient

$$\boxed{s_j=\frac{3^j-1}{2\,3^{j-1}}}.$$

### Q29
#### Solution

Le terme général $s_j$ tend vers $3/2$. Il est donc, par exemple, supérieur à $1$ pour tout $j$ assez grand. **La série des sommes de colonnes diverge vers $+\infty$.**

## Partie III — Probabilités

**III.A – Un conditionnement**

On note $q=1-p$.

### Q30
#### Solution

Par la formule des probabilités composées, pour $n\ge1$ et $k\ge0$,

$$\boxed{\mathbb P(X=n,Y=k)=p q^{n-1}e^{-n}\frac{n^k}{k!}}.$$

La probabilité est nulle hors de $\mathbb N^*\times\mathbb N$.

### Q31
#### Solution

La formule des probabilités totales donne

$$\begin{aligned}
\mathbb P(Y=0)
&=\frac{p}{e}\sum_{n=1}^{\infty}(q/e)^{n-1}\\
&=\boxed{\frac{p}{e-1+p}}.
\end{aligned}$$

Pour $k\ge1$, le terme d'indice $n=0$ dans $f_k$ est nul. En sommant la loi conjointe sur $n\ge1$, on trouve

$$\boxed{\mathbb P(Y=k)=\frac{p}{qk!}f_k(q/e)}.$$

### Q32
#### Solution

Par positivité, on permute les deux sommations issues de la loi conjointe :

$$\begin{aligned}
\sum_{k=0}^{\infty}\mathbb P(Y=k)
&=\sum_{n=1}^{\infty}p q^{n-1}e^{-n}\sum_{k=0}^{\infty}\frac{n^k}{k!}\\
&=\sum_{n=1}^{\infty}p q^{n-1}\\
&=\boxed{1}.
\end{aligned}$$

### Q33
#### Solution

On peut de même sommer les termes positifs $k\mathbb P(X=n,Y=k)$ en commençant par $k$. La moyenne de la loi de Poisson de paramètre $n$ vaut $n$. Ainsi,

$$\begin{aligned}
\mathbb E(Y)&=\sum_{n=1}^{\infty}p q^{n-1}n\\
&=\boxed{\frac1p},
\end{aligned}$$

par Q2. La valeur obtenue est finie.

### Q34
#### Solution

Une loi de Poisson de paramètre $n$ a pour moment d'ordre deux $n^2+n$. En sommant à nouveau des termes positifs, on a donc $\mathbb E(Y^2)=\mathbb E(X^2)+\mathbb E(X)$. Pour la loi géométrique de paramètre $p$, le moment d'ordre deux vaut $(2-p)/p^2$ et la moyenne vaut $1/p$. Il vient $\mathbb E(Y^2)=2/p^2<\infty$, puis

$$\boxed{\operatorname{Var}(Y)=\frac{1}{p^2}}.$$

**III.B – Pile ou face infini**

### Q35
#### Solution

Notons $S_m=X_1+\cdots+X_m$. L'équilibre après $2n$ lancers s'écrit $A_n=\{S_{2n}=n\}$, ou encore $\{S_n+(X_{n+1}+\cdots+X_{2n})=n\}$. Une fois les $n$ premiers lancers fixés, les $n$ suivants peuvent donner un équilibre ou un déséquilibre. La variable $S_n$ seule, mentionnée dans la question, ne détermine donc pas $A_n$. Par indépendance, $S_{2n}$ suit la loi binomiale de paramètres $2n$ et $p$. D'où

$$\boxed{\mathbb P(A_n)=\binom{2n}{n}(pq)^n}.$$

### Q36
#### Solution

Pour $k<n$, l'événement $B_n$ exclut $A_k$, tandis que $B_k$ entraîne $A_k$. Ainsi $B_k\cap B_n=\varnothing$ : **les événements $B_n$ sont deux à deux incompatibles.**

### Q37
#### Solution

Un équilibre non initial ne peut se produire qu'à un instant pair. S'il s'en produit un, il existe un premier instant de cette forme. Donc $C=\bigcup_{n\ge1}B_n$ est une réunion dénombrable d'événements, et appartient à la tribu. La réunion étant disjointe,

$$\boxed{\mathbb P(C)=\sum_{n=1}^{\infty}\mathbb P(B_n)}.$$

### Q38
#### Solution

Pour $1\le k\le n$, notons $D_{k,n}$ l'événement « les lancers de rangs $2k+1$ à $2n$ comptent autant de piles que de faces », avec $D_{n,n}=\Omega$. En distinguant le premier équilibre sur $A_n$, on obtient

$$A_n=\bigsqcup_{k=1}^n(B_k\cap D_{k,n}).$$

Les événements $B_k$ et $D_{k,n}$ dépendent de blocs de lancers indépendants. Le second a pour probabilité $\mathbb P(A_{n-k})$, y compris pour $k=n$ par la convention $A_0=\Omega$. Par addition,

$$\boxed{\mathbb P(A_n)=\sum_{k=1}^n\mathbb P(B_k)\mathbb P(A_{n-k})}.$$

### Q39
#### Solution

Posons $u=pq$ et $a_n=d_nu^n$, avec $a_0=1$. D'après Q35 et Q38, la suite $b_n=\mathbb P(B_n)$ est uniquement déterminée de proche en proche : dans la convolution donnant $a_n$, le dernier terme est $b_n a_0=b_n$.

Testons $\beta_k=2d_{k-1}u^k/k$ pour $k\ge1$. Avec $j=k-1$ et (I.3) au rang $n-1$,

$$\begin{aligned}
\sum_{k=1}^n\beta_k a_{n-k}
&=2u^n\sum_{j=0}^{n-1}\frac{d_jd_{n-1-j}}{j+1}\\
&=u^n d_n.
\end{aligned}$$

C'est bien $a_n$. Par unicité,

$$\boxed{\mathbb P(B_n)=\frac{2}{n}\binom{2n-2}{n-1}\bigl(p(1-p)\bigr)^n}.$$

### Q40
#### Solution

Si $p\ne1/2$, on a $0<u<1/4$ puisque $u=1/4-(p-1/2)^2$. Par Q37, Q39 et (I.2),

$$\begin{aligned}
\mathbb P(C)
&=2u\sum_{j=0}^{\infty}\frac{d_j}{j+1}u^j\\
&=\boxed{1-\sqrt{1-4p(1-p)}}.
\end{aligned}$$

### Q41
#### Solution

Si $p=1/2$, la somme de Q37 est la somme des termes de Q39 en $u=1/4$. Pour tout $0<t<1/4$, par positivité et par (I.2),

$$1-\sqrt{1-4t}=\sum_{n=1}^{\infty}\frac{2d_{n-1}}{n}t^n
\le\mathbb P(C).$$

En faisant tendre $t$ vers $1/4$ par valeurs inférieures, on obtient $\mathbb P(C)\ge1$. Comme il s'agit d'une probabilité,

$$\boxed{\mathbb P(C)=1}.$$

## Bilan

Le produit de Cauchy de I.C fournit exactement l'identité de coefficients nécessaire au calcul du premier équilibre en III.B. La partie II distingue trois situations : permutation licite par sommabilité absolue, sommes itérées finies mais différentes, et convergence dans un seul ordre. Dans le modèle de pile ou face, la probabilité d'au moins un retour à l'équilibre vaut finalement $1-|1-2p|$ pour tout $p\in]0,1[$.
