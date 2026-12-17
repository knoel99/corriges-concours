# BCE ECG — Maths 2 approfondies (ESCP-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f4c8a142ce9cbb59d4b94142d06cc680978e9135#diff-0d2d0ec84e4ac939fe1d691155b532691441484249b7e5568c6b84aad7d60df7) |

## Présentation du sujet

Épreuve du jeudi 25 avril 2024 (14 h – 18 h, 4 heures, calculatrice interdite), conception ESCP BS – HEC Paris. Un seul problème de probabilités, vingt questions en trois parties, sur les **statistiques d'ordre** $X_{(n,k)}$ d'un échantillon $(X_i)_{i\in\mathbb{N}^*}$ de densité $f$ et de fonction de répartition $F$.

- **Première partie** (questions 1 à 7) : loi de $X_{(n,k)}$, convergence de $X_{(n,\lfloor\alpha n\rfloor)}$ vers $F^{-1}(\alpha)$, tri par insertion et simulation en Python.
- **Deuxième partie** (questions 8 à 14) : cas de la loi exponentielle $\mathcal{E}(\lambda)$ ; espérance, variance, convergence, puis un estimateur convergent de $\lambda$.
- **Troisième partie** (questions 15 à 20) : pour $n=2$, le minimum et l'écart entre maximum et minimum sont indépendants, de lois $\mathcal{E}(2\lambda)$ et $\mathcal{E}(\lambda)$.

**Notions mobilisées.** Variables à densité (fonction de répartition, régularité, densité), loi binomiale, loi faible des grands nombres et inégalités de Markov et de Bienaymé-Tchebychev, convergence en loi et en probabilité, produit de convolution, lois exponentielle et géométrique, estimation, Python (tri, simulation).

**Difficulté et gestion du temps.** Le sujet est long mais très guidé : presque tous les résultats sont donnés, on peut donc admettre une question et poursuivre. Les questions 1, 2, 6, 7a, 9, 10a, 12a, 16 et 17 sont rapides et rapportent vite. Les passages délicats sont 4 et 5 (manipulation de la partie entière, points de continuité de la limite), 8a (convolution), 14b et 14c (convergence en probabilité à la main) et 20c (indépendance). La troisième partie est indépendante des calculs de la deuxième : ne pas la négliger en fin d'épreuve.

Rappel utilisé dans tout le corrigé : $F$ est continue sur $\mathbb{R}$, de classe $C^1$ sauf peut-être en un nombre fini de points, et $F'=f$ sauf peut-être en un nombre fini de points. Une variable dont la fonction de répartition $G$ a ces propriétés de régularité est à densité, et toute fonction positive qui ne diffère de $G'$ qu'en un nombre fini de points en est une densité.

## Première partie

### Q1

> [!INDICATION]
> **a)** Le maximum est inférieur ou égal à $x$ exactement quand tous les $X_i$ le sont : utiliser l'indépendance. **b)** Pour le minimum, passer par l'événement $[X_{(n,1)}>x]$.

> [!INDICATION]
> Pour obtenir une densité, vérifier d'abord la régularité de la fonction de répartition (continue sur $\mathbb{R}$, de classe $C^1$ sauf en un nombre fini de points), puis dériver là où $F'=f$.

#### Solution

**a)** Pour tout réel $x$, $[X_{(n,n)}\le x]=\bigcap_{i=1}^n[X_i\le x]$. Les $X_i$ sont indépendantes et de même loi, donc

$$
F_{(n,n)}(x)=\prod_{i=1}^n\mathbb{P}(X_i\le x)=F(x)^n
$$

La fonction $F^n$ est continue sur $\mathbb{R}$ et de classe $C^1$ sauf peut-être en un nombre fini de points : $X_{(n,n)}$ est à densité. En tout point où $F$ est dérivable de dérivée $f$, on a $(F^n)'(x)=nf(x)F(x)^{n-1}$. La fonction $x\mapsto nf(x)F(x)^{n-1}$ est positive et ne diffère de $(F^n)'$ qu'en un nombre fini de points : c'est une densité de $X_{(n,n)}$.

$$
\boxed{F_{(n,n)}=F^n\qquad f_{(n,n)}(x)=nf(x)F(x)^{n-1}}
$$

**b)** Pour tout réel $x$, $[X_{(n,1)}>x]=\bigcap_{i=1}^n[X_i>x]$, donc par indépendance

$$
F_{(n,1)}(x)=1-\big(1-F(x)\big)^n
$$

Cette fonction a la même régularité que $F$, et sa dérivée vaut $nf(x)(1-F(x))^{n-1}$ là où $F'=f$. Par le même argument, $X_{(n,1)}$ admet pour densité $f_{(n,1)}:x\mapsto nf(x)(1-F(x))^{n-1}$.

> [!PIEGE]
> Dériver $F^n$ ne suffit pas : sans l'argument de régularité, on n'a pas montré que $X_{(n,n)}$ est à densité. Et $F'=f$ n'est vrai que hors d'un nombre fini de points, ce qui ne gêne pas puisqu'une densité peut être modifiée en un nombre fini de points.

### Q2

> [!INDICATION]
> **a)** Une indicatrice ne prend que les valeurs $0$ et $1$. **b)** La somme $\sum Y_{i,x}$ compte les $X_i$ inférieurs ou égaux à $x$ : fixer $\omega$ et raisonner sur la liste ordonnée, dans un sens puis par contraposée.

> [!INDICATION]
> **c)** Une somme de $n$ variables de Bernoulli indépendantes de même paramètre suit une loi binomiale ; traduire ensuite $[X_{(n,k)}\le x]$ avec 2b.

#### Solution

**a)** $Y_{i,x}$ ne prend que les valeurs $0$ et $1$, et $\mathbb{P}(Y_{i,x}=1)=\mathbb{P}(X_i\le x)=F(x)$. Donc **$Y_{i,x}$ suit la loi de Bernoulli de paramètre $F(x)$** (variable certaine si $F(x)$ vaut $0$ ou $1$).

**b)** Soit $\omega\in\Omega$. Le nombre $N(\omega)=\sum_{i=1}^nY_{i,x}(\omega)$ compte les indices $i\in[\![1,n]\!]$ tels que $X_i(\omega)\le x$.

- Si $X_{(n,k)}(\omega)\le x$, alors $X_{(n,1)}(\omega)\le\dots\le X_{(n,k)}(\omega)\le x$ : au moins $k$ des valeurs $X_1(\omega),\dots,X_n(\omega)$ sont inférieures ou égales à $x$, donc $N(\omega)\ge k$.
- Si $X_{(n,k)}(\omega)>x$, alors $X_{(n,k)}(\omega),\dots,X_{(n,n)}(\omega)$ sont strictement supérieures à $x$ : au moins $n-k+1$ valeurs dépassent $x$, donc $N(\omega)\le k-1<k$.

D'où l'égalité $[X_{(n,k)}\le x]=\big[\sum_{i=1}^nY_{i,x}\ge k\big]$.

**c)** Les $X_i$ étant indépendantes, les variables $Y_{1,x},\dots,Y_{n,x}$ le sont aussi (lemme des coalitions), et elles suivent la même loi de Bernoulli de paramètre $F(x)$. Leur somme suit donc la loi binomiale $\mathcal{B}(n,F(x))$, et la question 2b donne

$$
F_{(n,k)}(x)=\mathbb{P}\Big(\sum_{i=1}^nY_{i,x}\ge k\Big)=\sum_{\ell=k}^n\binom{n}{\ell}F(x)^\ell\big(1-F(x)\big)^{n-\ell}
$$

### Q3

> [!INDICATION]
> **a)** Dériver le produit $z^\ell(1-z)^{n-\ell}$, puis utiliser $\ell\binom{n}{\ell}=n\binom{n-1}{\ell-1}$ et $(n-\ell)\binom{n}{\ell}=n\binom{n-1}{\ell}$. Traiter $\ell=n$ à part.

> [!INDICATION]
> **b)** La somme des différences $b_{n-1,\ell-1}-b_{n-1,\ell}$ est télescopique. **c)** Écrire $F_{(n,k)}=a_{n,k}\circ F$ grâce à 2c et dériver la composée.

#### Solution

**a)** Si $1\le\ell\le n-1$, on dérive le produit :

$$
b_{n,\ell}'(z)=\ell\binom{n}{\ell}z^{\ell-1}(1-z)^{n-\ell}-(n-\ell)\binom{n}{\ell}z^{\ell}(1-z)^{n-\ell-1}
$$

Or $\ell\binom{n}{\ell}=n\binom{n-1}{\ell-1}$ et $(n-\ell)\binom{n}{\ell}=\dfrac{n!}{\ell!\,(n-\ell-1)!}=n\binom{n-1}{\ell}$. Comme $n-\ell=(n-1)-(\ell-1)$, on obtient

$$
b_{n,\ell}'(z)=n\big(b_{n-1,\ell-1}(z)-b_{n-1,\ell}(z)\big)
$$

Si $\ell=n$, $b_{n,n}(z)=z^n$ et $b_{n,n}'(z)=nz^{n-1}=n\,b_{n-1,n-1}(z)$ ; la formule reste vraie puisque $b_{n-1,n}=0$ par convention.

**b)** On somme la relation précédente pour $\ell$ allant de $k$ à $n$ (avec $k\ge1$) ; la somme est télescopique :

$$
\begin{aligned}
a_{n,k}'(z)&=n\sum_{\ell=k}^n\big(b_{n-1,\ell-1}(z)-b_{n-1,\ell}(z)\big)\\
&=n\big(b_{n-1,k-1}(z)-b_{n-1,n}(z)\big)\\
&=n\,b_{n-1,k-1}(z)
\end{aligned}
$$

Donc $m=n-1$ et $\ell=k-1$ :

$$
\boxed{a_{n,k}'(z)=n\,b_{n-1,k-1}(z)=n\binom{n-1}{k-1}z^{k-1}(1-z)^{n-k}}
$$

**c)** D'après 2c, $F_{(n,k)}=a_{n,k}\circ F$. Comme $a_{n,k}$ est polynomiale, $F_{(n,k)}$ est continue sur $\mathbb{R}$ et de classe $C^1$ sauf peut-être en un nombre fini de points : $X_{(n,k)}$ est à densité. En tout point $x$ où $F$ est dérivable de dérivée $f(x)$,

$$
F_{(n,k)}'(x)=f(x)\,a_{n,k}'\big(F(x)\big)=n\binom{n-1}{k-1}f(x)F(x)^{k-1}\big(1-F(x)\big)^{n-k}
$$

La fonction $f_{(n,k)}$ de l'énoncé est positive et ne diffère de $F_{(n,k)}'$ qu'en un nombre fini de points : c'est une densité de $X_{(n,k)}$. On retrouve 1a pour $k=n$ et 1b pour $k=1$.

> [!METHODE]
> Pour dériver une somme de termes binomiaux, chercher une écriture télescopique : c'est elle qui fait passer d'une fonction de répartition donnée par une somme à une densité donnée par un seul terme.

### Q4

> [!INDICATION]
> $\frac1n\sum Y_{i,x}$ est la moyenne de variables de Bernoulli indépendantes de paramètre $F(x)$ : la loi faible des grands nombres (ou Bienaymé-Tchebychev) contrôle son écart à $F(x)$.

> [!INDICATION]
> **a)** Utiliser $\lfloor\alpha n\rfloor>\alpha n-1$ et choisir $n$ assez grand pour que $\frac1n\le\alpha-F(x)-\varepsilon$. **b)** Si la moyenne est à moins de $\varepsilon$ de $F(x)$, elle dépasse $\alpha$. Dans les deux cas, 2b traduit l'événement en valeur de $F_{(n,\lfloor\alpha n\rfloor)}(x)$.

#### Solution

On note $p=F(x)\in\,]0,1[$ et $\overline{Y}_n=\dfrac1n\sum_{i=1}^nY_{i,x}$. Les $Y_{i,x}$ sont indépendantes de loi $\mathcal{B}(p)$, donc $\mathbb{E}(\overline{Y}_n)=p$ et $\mathbb{V}(\overline{Y}_n)=\dfrac{p(1-p)}{n}$. L'inégalité de Bienaymé-Tchebychev donne, pour tout $\varepsilon>0$,

$$
\mathbb{P}\big(\lvert\overline{Y}_n-p\rvert\ge\varepsilon\big)\le\frac{p(1-p)}{n\varepsilon^2}\xrightarrow[n\to+\infty]{}0\qquad(\star)
$$

(c'est la loi faible des grands nombres).

**a)** Posons $\delta=\alpha-p-\varepsilon>0$ et prenons $n\ge1/\delta$. Si $\sum_{i=1}^nY_{i,x}\ge\lfloor\alpha n\rfloor$, alors, puisque $\lfloor\alpha n\rfloor>\alpha n-1$,

$$
\overline{Y}_n-p>\alpha-\frac1n-p\ge\alpha-\delta-p=\varepsilon
$$

donc $\lvert\overline{Y}_n-p\rvert\ge\varepsilon$. L'inclusion demandée est vraie dès que $n\ge1/\delta$.

Pour $n\ge\max(1/\alpha,1/\delta)$, on a $1\le\lfloor\alpha n\rfloor\le n$, et la question 2b puis l'inclusion donnent

$$
0\le F_{(n,\lfloor\alpha n\rfloor)}(x)=\mathbb{P}\Big(\sum_{i=1}^nY_{i,x}\ge\lfloor\alpha n\rfloor\Big)\le\mathbb{P}\big(\lvert\overline{Y}_n-p\rvert\ge\varepsilon\big)
$$

Par $(\star)$ et encadrement, $\lim\limits_{n\to+\infty}F_{(n,\lfloor\alpha n\rfloor)}(x)=0$.

**b)** Soit $n\in\mathbb{N}^*$. Si $\lvert\overline{Y}_n-p\rvert<\varepsilon$, alors $\overline{Y}_n>p-\varepsilon>\alpha$, donc $\sum_{i=1}^nY_{i,x}>\alpha n\ge\lfloor\alpha n\rfloor$. L'inclusion est établie. Pour $n\ge1/\alpha$, on en déduit

$$
1\ge F_{(n,\lfloor\alpha n\rfloor)}(x)\ge\mathbb{P}\big(\lvert\overline{Y}_n-p\rvert<\varepsilon\big)=1-\mathbb{P}\big(\lvert\overline{Y}_n-p\rvert\ge\varepsilon\big)
$$

Par $(\star)$ et encadrement, $\lim\limits_{n\to+\infty}F_{(n,\lfloor\alpha n\rfloor)}(x)=1$.

### Q5

> [!INDICATION]
> **a)** Sur $I$, $F'=f>0$ ; chercher les limites de $F$ aux bornes de $I$ et appliquer le théorème de la bijection.

> [!INDICATION]
> **b)** La fonction de répartition d'une variable certaine égale à $c$ n'est discontinue qu'en $c$ : il suffit d'étudier $F_{(n,\lfloor\alpha n\rfloor)}(x)$ pour $x\ne c$. Comparer $F(x)$ à $\alpha$ pour choisir entre 4a et 4b, sans oublier les $x$ hors de $I$.

> [!INDICATION]
> **c)** Majorer $\mathbb{P}(\lvert X_{(n,\lfloor\alpha n\rfloor)}-c\rvert\ge\varepsilon)$ à l'aide de la fonction de répartition aux points $c\pm\frac{\varepsilon}{2}$.

#### Solution

**a)** Comme $f$ est nulle hors de $I$, $F$ est nulle sur $]-\infty,a]$ (si $a$ est fini) et vaut $1$ sur $[b,+\infty[$ (si $b$ est fini). Fixons $c_0\in I$ : pour $x\in I$, $F(x)=F(c_0)+\int_{c_0}^xf(t)\,\mathrm{d}t$ avec $f$ continue sur $I$, donc $F$ est de classe $C^1$ sur $I$ et $F'=f>0$. Ainsi $F$ est continue et strictement croissante sur $I$. De plus $\lim\limits_{x\to a}F(x)=0$ et $\lim\limits_{x\to b}F(x)=1$ : ce sont les limites d'une fonction de répartition si $a=-\infty$ ou $b=+\infty$, et cela résulte de la continuité de $F$ avec $F(a)=0$, $F(b)=1$ sinon. Par le théorème de la bijection, **$F$ réalise une bijection de $I$ sur $]0,1[$**.

**b)** Posons $c=F^{-1}(\alpha)\in I$ et $k_n=\lfloor\alpha n\rfloor$ (avec $n\ge1/\alpha$, pour que $1\le k_n\le n$). La variable certaine égale à $c$ a pour fonction de répartition $G$, nulle sur $]-\infty,c[$ et égale à $1$ sur $[c,+\infty[$ ; elle est continue en tout point $x\ne c$. Il s'agit de montrer que $F_{(n,k_n)}(x)\to G(x)$ pour tout $x\ne c$.

- Si $x<c$ et $x\in I$ : $0<F(x)<F(c)=\alpha$ par stricte croissance. La question 4a s'applique avec $\varepsilon=\dfrac{\alpha-F(x)}{2}$ : $F_{(n,k_n)}(x)\to0=G(x)$.
- Si $x\le a$ ($a$ fini) : $F(x)=0$, et la formule de 2c donne $F_{(n,k_n)}(x)=0$ car $k_n\ge1$.
- Si $x>c$ et $x\in I$ : $\alpha<F(x)<1$. La question 4b s'applique avec $\varepsilon=\dfrac{F(x)-\alpha}{2}$ : $F_{(n,k_n)}(x)\to1=G(x)$.
- Si $x\ge b$ ($b$ fini) : $F(x)=1$, et la formule de 2c donne $F_{(n,k_n)}(x)=1$.

Donc **$\big(X_{(n,\lfloor\alpha n\rfloor)}\big)$ converge en loi vers la variable certaine égale à $F^{-1}(\alpha)$**.

**c)** Soit $\varepsilon>0$. Avec les notations de 5b,

$$
\begin{aligned}
\mathbb{P}\big(\lvert X_{(n,k_n)}-c\rvert\ge\varepsilon\big)&\le\mathbb{P}\Big(X_{(n,k_n)}\le c-\frac{\varepsilon}{2}\Big)+\mathbb{P}\Big(X_{(n,k_n)}>c+\frac{\varepsilon}{2}\Big)\\
&=F_{(n,k_n)}\Big(c-\frac{\varepsilon}{2}\Big)+1-F_{(n,k_n)}\Big(c+\frac{\varepsilon}{2}\Big)
\end{aligned}
$$

Les points $c-\frac{\varepsilon}{2}$ et $c+\frac{\varepsilon}{2}$ sont différents de $c$ : d'après 5b, le majorant tend vers $0+1-1=0$. Donc $\big(X_{(n,\lfloor\alpha n\rfloor)}\big)$ converge en probabilité vers la variable certaine égale à $F^{-1}(\alpha)$.

> [!METHODE]
> La convergence en loi vers une constante $c$ entraîne la convergence en probabilité vers $c$ : on encadre la probabilité de s'écarter de $c$ par des valeurs de la fonction de répartition en deux points autres que $c$. Le réflexe est à connaître, la preuve est à refaire ici.

### Q6

> [!INDICATION]
> Deux boucles : une boucle `for` sur $k$ de $1$ à $s-1$, et à l'intérieur une boucle `while` qui décale d'un cran vers la droite les coefficients plus grands que $x$.

> [!INDICATION]
> Mémoriser `x = T[k]` avant tout décalage, et arrêter la boucle `while` quand on atteint l'indice $0$ ou un coefficient inférieur ou égal à $x$.

#### Solution

```python
def tri(T):
    s = len(T)
    for k in range(1, s):
        x = T[k]
        j = k
        # on décale d'un cran vers la droite les coefficients plus grands que x
        while j > 0 and T[j-1] > x:
            T[j] = T[j-1]
            j = j - 1
        T[j] = x
```

À l'étape $k$, les coefficients d'indices $0$ à $k-1$ sont déjà triés ; on décale vers la droite ceux qui dépassent $x$, puis on place $x$ dans la case libérée. Le tableau `T` est modifié en place, la fonction ne renvoie rien. Sur l'exemple de l'énoncé, on retrouve les étapes indiquées.

### Q7

> [!INDICATION]
> **a)** Trier l'échantillon puis lire le bon coefficient (les indices Python commencent à $0$). **b)** Relire la question 5 : que vaut à peu près $X_{(n,\lfloor\alpha n\rfloor)}$ quand $n$ est grand ?

> [!INDICATION]
> **c)** Les points sont alignés : lire l'équation de la droite, qui donne $F^{-1}$, puis inverser. **d)** Transformer `rd.random(n)` par une fonction affine.

#### Solution

**a)** Après le tri, la $k$-ième plus petite valeur est le coefficient d'indice $k-1$ :

```python
def X(n,k):
    res = ech(n)
    tri(res)
    return res[k-1]
```

**b)** Le tableau `A` contient $20$ valeurs de $\alpha$ régulièrement espacées de $0{,}01$ à $0{,}99$. Pour chacune, le point affiché a pour abscisse $\alpha$ et pour ordonnée une réalisation de $X_{(n,\lfloor\alpha n\rfloor)}$ avec $n=2000$, calculée sur un nouvel échantillon. D'après la question 5, cette ordonnée est proche de $F^{-1}(\alpha)$ : **les points approchent la courbe de $F^{-1}$ sur $]0,1[$**.

**c)** Les points sont presque alignés sur la droite passant par $(0\,;2)$ et $(1\,;6)$, donc $F^{-1}(\alpha)\approx2+4\alpha$. En inversant, $F(x)=\dfrac{x-2}{4}$ pour $x\in[2,6]$ : **les $X_i$ suivent la loi uniforme sur $[2,6]$**.

**d)** Si $U$ suit la loi uniforme sur $[0,1[$, alors $2+4U$ suit la loi uniforme sur $[2,6[$ :

```python
def ech(n):
    return 2 + 4*rd.random(n)
```

> [!PIEGE]
> La fonction `tri` trie en place et ne renvoie rien : écrire `res = tri(res)` remplacerait `res` par `None`. Autre erreur fréquente : renvoyer `res[k]` au lieu de `res[k-1]`.

## Deuxième partie

Ici $f(x)=\lambda e^{-\lambda x}$ et $F(x)=1-e^{-\lambda x}$ pour $x\ge0$, $f(x)=F(x)=0$ pour $x<0$.

### Q8

> [!INDICATION]
> **a)** Écrire $S_{k+1}=S_k+T_{k+1}$ : les deux variables sont indépendantes et à densité, donc la densité de la somme est un produit de convolution. Repérer où l'intégrande est non nul : l'intégrale porte sur $[0,x]$.

> [!INDICATION]
> Après simplification des exponentielles, il reste $\int_0^x\lambda e^{-\lambda t}(1-e^{-\lambda t})^{k-1}\,\mathrm{d}t$, de la forme $u'u^{k-1}$.

> [!INDICATION]
> **b)** Remplacer $f$ et $F$ par leurs expressions dans la densité de la question 3c.

#### Solution

**a)** *Initialisation.* $S_1=T_1$ suit la loi $\mathcal{E}(n\lambda)$, de densité $x\mapsto n\lambda e^{-n\lambda x}$ sur $]0,+\infty[$ et nulle ailleurs : c'est $g_{n,1}$.

*Hérédité.* Soit $k\in[\![1,n-1]\!]$ tel que $S_k$ admette la densité $g_{n,k}$. On a $S_{k+1}=S_k+T_{k+1}$, où $S_k$ et $T_{k+1}$ sont indépendantes (lemme des coalitions) et où $T_{k+1}$ a pour densité $h:t\mapsto(n-k)\lambda e^{-(n-k)\lambda t}$ sur $[0,+\infty[$, nulle ailleurs. Le produit de convolution est

$$
g(x)=\int_{-\infty}^{+\infty}g_{n,k}(t)\,h(x-t)\,\mathrm{d}t
$$

L'intégrande est nul sauf si $0<t\le x$. Donc $g(x)=0$ si $x\le0$, et pour $x>0$ :

$$
\begin{aligned}
g(x)&=n\binom{n-1}{k-1}(n-k)\lambda\int_0^x\lambda e^{-\lambda(n-k+1)t}\big(1-e^{-\lambda t}\big)^{k-1}e^{-(n-k)\lambda(x-t)}\,\mathrm{d}t\\
&=n\binom{n-1}{k-1}(n-k)\lambda e^{-(n-k)\lambda x}\int_0^x\lambda e^{-\lambda t}\big(1-e^{-\lambda t}\big)^{k-1}\,\mathrm{d}t\\
&=n\binom{n-1}{k-1}\frac{n-k}{k}\,\lambda e^{-(n-k)\lambda x}\big(1-e^{-\lambda x}\big)^{k}
\end{aligned}
$$

car $t\mapsto\dfrac{(1-e^{-\lambda t})^k}{k}$ est une primitive de $t\mapsto\lambda e^{-\lambda t}(1-e^{-\lambda t})^{k-1}$, nulle en $0$. Enfin

$$
\binom{n-1}{k-1}\frac{n-k}{k}=\frac{(n-1)!}{k!\,(n-k-1)!}=\binom{n-1}{k}
$$

et $n-k=n-(k+1)+1$ : on a $g=g_{n,k+1}$. Cette fonction est définie sur $\mathbb{R}$ et continue sauf peut-être en $0$ : c'est une densité de $S_{k+1}$. Par récurrence, **$S_k$ admet la densité $g_{n,k}$ pour tout $k\in[\![1,n]\!]$**.

**b)** D'après 3c, pour $x>0$,

$$
\begin{aligned}
f_{(n,k)}(x)&=n\binom{n-1}{k-1}\lambda e^{-\lambda x}\big(1-e^{-\lambda x}\big)^{k-1}\big(e^{-\lambda x}\big)^{n-k}\\
&=n\binom{n-1}{k-1}\lambda e^{-\lambda(n-k+1)x}\big(1-e^{-\lambda x}\big)^{k-1}
\end{aligned}
$$

et $f_{(n,k)}(x)=0$ pour $x<0$. Ainsi $f_{(n,k)}$ et $g_{n,k}$ coïncident sauf peut-être en $0$ : **$S_k$ et $X_{(n,k)}$ ont la même loi**.

> [!PIEGE]
> La question 8b ne dit pas que $X_{(n,k)}=S_k$ : les deux variables ont seulement la même loi. C'est exactement la nuance que demande la question 15.

### Q9

> [!INDICATION]
> Deux variables de même loi ont la même espérance et la même variance : calculer celles de $S_k$.

> [!INDICATION]
> Linéarité pour l'espérance ; pour la variance, les $T_i$ sont indépendantes, donc la variance de la somme est la somme des variances.

#### Solution

Chaque $T_i$ suit la loi $\mathcal{E}((n-i+1)\lambda)$, donc admet une espérance $\dfrac{1}{(n-i+1)\lambda}$ et une variance $\dfrac{1}{(n-i+1)^2\lambda^2}$. Par linéarité de l'espérance, puis par indépendance des $T_i$ pour la variance, $S_k$ admet une espérance et une variance :

$$
\mathbb{E}(S_k)=\frac1\lambda\sum_{i=1}^k\frac{1}{n-i+1}\qquad\mathbb{V}(S_k)=\frac{1}{\lambda^2}\sum_{i=1}^k\frac{1}{(n-i+1)^2}
$$

Espérance et variance ne dépendent que de la loi, et $X_{(n,k)}$ a la même loi que $S_k$ (question 8b) : $X_{(n,k)}$ admet la même espérance et la même variance.

### Q10

> [!INDICATION]
> **a)** Réduire au même dénominateur, puis utiliser $x-j\le1$ et $x\le j+1\le2j$.

> [!INDICATION]
> **b)** Intégrer l'encadrement sur $[j,j+1]$, puis sommer pour $j$ de $n-k+1$ à $n$ (changement d'indice $j=n-i+1$ dans l'espérance) : les sommes se télescopent.

> [!INDICATION]
> **c)** L'encadrement $\alpha n-1<\lfloor\alpha n\rfloor\le\alpha n$ donne $\frac{\lfloor\alpha n\rfloor}{n}\to\alpha$.

#### Solution

**a)** Pour $x\in[j,j+1]$, $\dfrac1j-\dfrac1x=\dfrac{x-j}{jx}$. Comme $0\le x-j\le1$, on a $0\le\dfrac1j-\dfrac1x\le\dfrac{1}{jx}$. Enfin $x\le j+1\le2j$ (car $j\ge1$), donc $\dfrac{1}{jx}\le\dfrac{2}{x^2}$.

**b)** On intègre l'encadrement de 10a sur $[j,j+1]$ :

$$
0\le\frac1j-\ln\Big(\frac{j+1}{j}\Big)\le2\Big(\frac1j-\frac{1}{j+1}\Big)
$$

Le changement d'indice $j=n-i+1$ donne $\mathbb{E}(X_{(n,k)})=\dfrac1\lambda\sum_{j=n-k+1}^{n}\dfrac1j$. On somme pour $j$ allant de $n-k+1$ à $n$ ; les deux sommes sont télescopiques :

$$
\ln\Big(\frac{n+1}{n-k+1}\Big)\le\sum_{j=n-k+1}^{n}\frac1j\le\ln\Big(\frac{n+1}{n-k+1}\Big)+2\Big(\frac{1}{n-k+1}-\frac{1}{n+1}\Big)
$$

On conclut en divisant par $\lambda>0$.

**c)** Posons $k_n=\lfloor\alpha n\rfloor$ (pour $n\ge1/\alpha$). De $\alpha n-1<k_n\le\alpha n$ on tire $\dfrac{k_n}{n}\to\alpha$, donc

$$
\frac{n+1}{n-k_n+1}=\frac{1+\frac1n}{1-\frac{k_n}{n}+\frac1n}\xrightarrow[n\to+\infty]{}\frac{1}{1-\alpha}
$$

et $n-k_n+1\ge(1-\alpha)n\to+\infty$, donc $\dfrac{1}{n-k_n+1}-\dfrac{1}{n+1}\to0$. Par continuité de $\ln$ et encadrement (question 10b),

$$
\lim_{n\to+\infty}\mathbb{E}\big(X_{(n,\lfloor\alpha n\rfloor)}\big)=\frac1\lambda\ln\Big(\frac{1}{1-\alpha}\Big)=-\frac1\lambda\ln(1-\alpha)
$$

### Q11

> [!INDICATION]
> Majorer chaque terme de la somme par le plus grand, et compter les termes.

> [!INDICATION]
> Avec $k_n=\lfloor\alpha n\rfloor$ : il y a $k_n\le\alpha n$ termes et $n-k_n+1\ge(1-\alpha)n$.

#### Solution

Avec $k_n=\lfloor\alpha n\rfloor$ et le changement d'indice $j=n-i+1$, la question 9 donne

$$
\mathbb{V}\big(X_{(n,k_n)}\big)=\frac{1}{\lambda^2}\sum_{j=n-k_n+1}^{n}\frac{1}{j^2}
$$

La somme compte $k_n\le\alpha n$ termes, tous majorés par $\dfrac{1}{(n-k_n+1)^2}\le\dfrac{1}{(1-\alpha)^2n^2}$. Donc

$$
0\le\mathbb{V}\big(X_{(n,k_n)}\big)\le\frac{\alpha}{\lambda^2(1-\alpha)^2\,n}
$$

et, par encadrement, $\lim\limits_{n\to+\infty}\mathbb{V}\big(X_{(n,\lfloor\alpha n\rfloor)}\big)=0$.

### Q12

> [!INDICATION]
> **a)** Appliquer l'inégalité de Markov à la variable positive $\big(X_{(n,\lfloor\alpha n\rfloor)}+\frac1\lambda\ln(1-\alpha)\big)^2$.

> [!INDICATION]
> **b)** Pour une constante $c$, $\mathbb{E}\big((X-c)^2\big)=\mathbb{V}(X)+(\mathbb{E}(X)-c)^2$ ; conclure avec 10c et 11.

#### Solution

On pose $c=-\dfrac1\lambda\ln(1-\alpha)$ et $Z_n=X_{(n,\lfloor\alpha n\rfloor)}-c$.

**a)** $Z_n^2$ est une variable positive, qui admet une espérance car $X_{(n,\lfloor\alpha n\rfloor)}$ admet une variance (question 9). Comme $[\lvert Z_n\rvert\ge\varepsilon]=[Z_n^2\ge\varepsilon^2]$, l'inégalité de Markov donne

$$
\mathbb{P}\big(\lvert Z_n\rvert\ge\varepsilon\big)\le\frac{\mathbb{E}(Z_n^2)}{\varepsilon^2}
$$

**b)** En notant $X=X_{(n,\lfloor\alpha n\rfloor)}$ et en développant $(X-c)^2=\big((X-\mathbb{E}(X))+(\mathbb{E}(X)-c)\big)^2$, la linéarité de l'espérance donne

$$
\mathbb{E}(Z_n^2)=\mathbb{V}(X)+\big(\mathbb{E}(X)-c\big)^2
$$

D'après les questions 11 et 10c, $\mathbb{V}(X)\to0$ et $\mathbb{E}(X)\to c$, donc $\mathbb{E}(Z_n^2)\to0$. Par 12a, pour tout $\varepsilon>0$, $\mathbb{P}\big(\lvert X_{(n,\lfloor\alpha n\rfloor)}-c\rvert\ge\varepsilon\big)\to0$ : **$\big(X_{(n,\lfloor\alpha n\rfloor)}\big)$ converge en probabilité vers la variable certaine égale à $-\dfrac1\lambda\ln(1-\alpha)$**.

> [!METHODE]
> Pour montrer qu'une suite $(X_n)$ converge en probabilité vers une constante $c$, il suffit que $\mathbb{E}(X_n)\to c$ et $\mathbb{V}(X_n)\to0$ : on écrit $\mathbb{E}((X_n-c)^2)=\mathbb{V}(X_n)+(\mathbb{E}(X_n)-c)^2$ puis on applique l'inégalité de Markov. La même méthode sert en 14a.

### Q13

> [!INDICATION]
> Chercher dans la première partie une convergence en probabilité de $X_{(n,\lfloor\alpha n\rfloor)}$ valable pour une loi générale, vérifier ses hypothèses pour $\mathcal{E}(\lambda)$ et calculer $F^{-1}(\alpha)$.

#### Solution

C'est la **question 5c**. La loi $\mathcal{E}(\lambda)$ a une densité continue et strictement positive sur $I=\,]0,+\infty[$, nulle en dehors. Sur $I$, $F(x)=1-e^{-\lambda x}$, et pour $\alpha\in\,]0,1[$ :

$$
F(x)=\alpha\iff e^{-\lambda x}=1-\alpha\iff x=-\frac1\lambda\ln(1-\alpha)
$$

Donc $F^{-1}(\alpha)=-\dfrac1\lambda\ln(1-\alpha)$, et 5c redonne le résultat de 12b.

### Q14

> [!INDICATION]
> **a)** Le cardinal est une somme d'indicatrices indépendantes : il suit une loi binomiale de paramètres $m$ et $e^{-\lambda t}$. Calculer $\mathbb{E}\big((V_{m,t}-e^{-\lambda t})^2\big)$ et conclure comme en 12.

> [!INDICATION]
> **b)** Partir de l'événement de droite : il encadre $V_{m,t}$ entre $e^{-\lambda t}e^{-\varepsilon}$ et $e^{-\lambda t}(2-e^{-\varepsilon})$. Vérifier que $2-e^{-\varepsilon}\le e^{\varepsilon}$ et prendre le logarithme.

> [!INDICATION]
> **c)** Exprimer $W_m$ avec $\ln(V_{m,t_1})$ et $\ln(V_{m,t_2})$, puis majorer $\mathbb{P}(\lvert W_m-\lambda\rvert\ge\varepsilon)$ par la somme de deux probabilités qui tendent vers $0$ d'après 14b.

#### Solution

On note $p_t=\mathbb{P}(X_1>t)=e^{-\lambda t}\in\,]0,1[$ et $N_{m,t}=\mathrm{Card}\big(\{i\in[\![1,m]\!],\ X_i>t\}\big)$. $N_{m,t}$ est la somme des $m$ indicatrices des événements indépendants $[X_i>t]$ : elle suit la loi $\mathcal{B}(m,p_t)$, et $V_{m,t}=\dfrac{N_{m,t}+1}{m}$.

**a)** On a $\mathbb{E}(V_{m,t})=p_t+\dfrac1m$ et $\mathbb{V}(V_{m,t})=\dfrac{p_t(1-p_t)}{m}$, donc (même décomposition qu'en 12b)

$$
\mathbb{E}\big((V_{m,t}-p_t)^2\big)=\frac{p_t(1-p_t)}{m}+\frac{1}{m^2}
$$

L'inégalité de Markov appliquée à $(V_{m,t}-p_t)^2$ donne, pour tout $\varepsilon>0$,

$$
\mathbb{P}\big(\lvert V_{m,t}-p_t\rvert\ge\varepsilon\big)\le\frac{1}{\varepsilon^2}\Big(\frac{p_t(1-p_t)}{m}+\frac{1}{m^2}\Big)\xrightarrow[m\to+\infty]{}0
$$

Donc **$(V_{m,t})_{m\in\mathbb{N}^*}$ converge en probabilité vers la constante $e^{-\lambda t}$**.

**b)** Remarquons que $V_{m,t}\ge\dfrac1m>0$ : $\ln(V_{m,t})$ est bien défini. Supposons $\lvert V_{m,t}-e^{-\lambda t}\rvert\le e^{-\lambda t}(1-e^{-\varepsilon})$. Alors

$$
e^{-\lambda t}e^{-\varepsilon}\le V_{m,t}\le e^{-\lambda t}\big(2-e^{-\varepsilon}\big)\le e^{-\lambda t}e^{\varepsilon}
$$

la dernière inégalité venant de $e^{\varepsilon}+e^{-\varepsilon}-2=\big(e^{\varepsilon/2}-e^{-\varepsilon/2}\big)^2\ge0$. En prenant le logarithme (croissant), $-\lambda t-\varepsilon\le\ln(V_{m,t})\le-\lambda t+\varepsilon$, c'est-à-dire $\lvert-\ln(V_{m,t})-\lambda t\rvert\le\varepsilon$. Cette inclusion d'événements donne l'inégalité demandée.

Posons $\eta=e^{-\lambda t}(1-e^{-\varepsilon})>0$. Il vient

$$
\mathbb{P}\big(\lvert-\ln(V_{m,t})-\lambda t\rvert>\varepsilon\big)\le1-\mathbb{P}\big(\lvert V_{m,t}-e^{-\lambda t}\rvert\le\eta\big)\le\mathbb{P}\big(\lvert V_{m,t}-e^{-\lambda t}\rvert\ge\eta\big)
$$

et le majorant tend vers $0$ d'après 14a. C'est vrai pour tout $\varepsilon>0$ ; comme $[\lvert\cdot\rvert\ge\varepsilon]\subset[\lvert\cdot\rvert>\varepsilon/2]$, on conclut que **$\big(-\ln(V_{m,t})\big)_{m\in\mathbb{N}^*}$ converge en probabilité vers la constante $\lambda t$**.

**c)** Le facteur $\dfrac1m$ se simplifie dans le quotient :

$$
W_m=\frac{1}{t_2-t_1}\Big(\ln(V_{m,t_1})-\ln(V_{m,t_2})\Big)
$$

Posons $A_m=-\ln(V_{m,t_2})-\lambda t_2$ et $B_m=-\ln(V_{m,t_1})-\lambda t_1$, de sorte que $W_m-\lambda=\dfrac{A_m-B_m}{t_2-t_1}$. Soient $\varepsilon>0$ et $\varepsilon'=\dfrac{\varepsilon(t_2-t_1)}{2}$. Si $\lvert W_m-\lambda\rvert\ge\varepsilon$, alors $\lvert A_m\rvert+\lvert B_m\rvert\ge2\varepsilon'$, donc $\lvert A_m\rvert\ge\varepsilon'$ ou $\lvert B_m\rvert\ge\varepsilon'$. Ainsi

$$
\mathbb{P}\big(\lvert W_m-\lambda\rvert\ge\varepsilon\big)\le\mathbb{P}\big(\lvert A_m\rvert\ge\varepsilon'\big)+\mathbb{P}\big(\lvert B_m\rvert\ge\varepsilon'\big)\xrightarrow[m\to+\infty]{}0
$$

d'après 14b. Comme $W_m$ est une fonction de $X_1,\dots,X_m$ qui ne dépend pas de $\lambda$, **$W_m$ est un estimateur convergent de $\lambda$**.

> [!PIEGE]
> Le « $+1$ » au numérateur de $V_{m,t}$ sert à garantir $V_{m,t}>0$, donc l'existence du logarithme : à signaler. En 14c, la convergence en probabilité d'une différence de deux suites n'est pas un résultat du cours : on la démontre en majorant la probabilité d'une réunion.

## Troisième partie

### Q15

> [!INDICATION]
> Comparer « avoir la même loi » et « être égales », puis « pour chaque $k$ » et « pour tous les $k$ à la fois ». Que valent nécessairement les $T_{n,i}$ en fonction des $X_{(n,k)}$ ?

#### Solution

La question 8b ne donne qu'une **égalité en loi**, pour chaque $k$ séparément : $X_{(n,k)}$ a la même loi qu'une somme $S_k$ construite avec des variables $T_i$ sans lien avec l'échantillon. Le théorème affirme une **égalité entre variables aléatoires**, valable pour tous les $k$ à la fois : nécessairement $T_{n,1}=X_{(n,1)}$ et $T_{n,k}=X_{(n,k)}-X_{(n,k-1)}$ pour $k\ge2$. Il dit donc que les écarts successifs entre les valeurs ordonnées de l'échantillon sont mutuellement indépendants, de lois $\mathcal{E}(n\lambda),\mathcal{E}((n-1)\lambda),\dots,\mathcal{E}(\lambda)$. Il renseigne sur la loi du $n$-uplet $(X_{(n,1)},\dots,X_{(n,n)})$, pas seulement sur la loi de chacune de ses composantes.

### Q16

> [!INDICATION]
> Reconnaître la loi de $Z+1$ : c'est une loi usuelle, dont l'espérance et la variance sont connues.

> [!INDICATION]
> $\mathbb{P}(Z\ge\ell)$ est le reste d'une série géométrique de raison $q$.

#### Solution

Pour tout $j\in\mathbb{N}^*$, $\mathbb{P}(Z+1=j)=pq^{j-1}$ : $Z+1$ suit la loi géométrique de paramètre $p$, d'espérance $\dfrac1p$ et de variance $\dfrac{q}{p^2}$. Donc

$$
\boxed{\mathbb{E}(Z)=\frac1p-1=\frac{q}{p}\qquad\mathbb{V}(Z)=\frac{q}{p^2}}
$$

Pour tout $\ell\in\mathbb{N}$,

$$
\mathbb{P}(Z\ge\ell)=\sum_{k=\ell}^{+\infty}pq^k=\frac{pq^\ell}{1-q}=q^\ell
$$

### Q17

> [!INDICATION]
> **a)** Le minimum est supérieur ou égal à $\ell$ exactement quand toutes les variables le sont. **b)** Pour une variable à valeurs entières, $\mathbb{P}(U_n=\ell)=\mathbb{P}(U_n\ge\ell)-\mathbb{P}(U_n\ge\ell+1)$.

#### Solution

**a)** $[U_n\ge\ell]=\bigcap_{i=1}^n[Z_i\ge\ell]$, donc par indépendance et d'après la question 16,

$$
\mathbb{P}(U_n\ge\ell)=\big(q^\ell\big)^n=q^{n\ell}
$$

**b)** $U_n$ est à valeurs dans $\mathbb{N}$ et, pour tout $\ell\in\mathbb{N}$,

$$
\mathbb{P}(U_n=\ell)=\mathbb{P}(U_n\ge\ell)-\mathbb{P}(U_n\ge\ell+1)=\big(1-q^n\big)\big(q^n\big)^\ell
$$

Donc **$U_n$ suit la loi $\mathcal{L}(r)$ avec $r=q^n\in\,]0,1[$**.

### Q18

> [!INDICATION]
> Formule des probabilités totales avec le système complet $([Z_1=j])_{j\in\mathbb{N}}$ : sur $[Z_1=j]$, la seconde condition devient $[Z_2\ge j+k_2]$, et la question 16 s'applique.

> [!INDICATION]
> Il reste une série géométrique de raison $q^2$ ; simplifier avec $1-q^2=(1-q)(1+q)$.

#### Solution

On applique la formule des probabilités totales avec le système complet d'événements $([Z_1=j])_{j\in\mathbb{N}}$. Pour $j<k_1$ le terme est nul ; pour $j\ge k_1$, l'indépendance de $Z_1$ et $Z_2$ et la question 16 (avec $j+k_2\in\mathbb{N}$) donnent

$$
\mathbb{P}\big([Z_1=j]\cap[Z_2\ge j+k_2]\big)=pq^j\,q^{j+k_2}
$$

D'où

$$
\begin{aligned}
\mathbb{P}\big([Z_1\ge k_1]\cap[Z_2-Z_1\ge k_2]\big)&=pq^{k_2}\sum_{j=k_1}^{+\infty}q^{2j}\\
&=\frac{(1-q)\,q^{k_2}q^{2k_1}}{1-q^2}\\
&=\frac{1}{1+q}\,q^{2k_1}q^{k_2}
\end{aligned}
$$

### Q19

> [!INDICATION]
> **a)** $[Z_1=k]=\big[\frac{k}{m}\le X_1<\frac{k+1}{m}\big]$. **b)** Tout repose sur $\lfloor u\rfloor\le u<\lfloor u\rfloor+1$, appliqué à $mX_1$, $mX_2$, $mx$ et $my$.

> [!INDICATION]
> **c)** Prendre l'intersection des inclusions de 19b et appliquer la question 18 avec $q=e^{-\lambda/m}$. **d)** La probabilité cherchée ne dépend pas de $m$ : faire tendre $m$ vers $+\infty$ dans l'encadrement.

#### Solution

**a)** $X_1$ est presque sûrement positive, donc $Z_1=\lfloor mX_1\rfloor$ est presque sûrement à valeurs dans $\mathbb{N}$. Pour tout $k\in\mathbb{N}$,

$$
\begin{aligned}
\mathbb{P}(Z_1=k)&=\mathbb{P}\Big(\frac{k}{m}\le X_1<\frac{k+1}{m}\Big)\\
&=e^{-\lambda k/m}-e^{-\lambda(k+1)/m}\\
&=\big(1-e^{-\lambda/m}\big)\big(e^{-\lambda/m}\big)^k
\end{aligned}
$$

Donc **$Z_1$ suit la loi $\mathcal{L}(q)$ avec $q=e^{-\lambda/m}\in\,]0,1[$**, et de même $Z_2$. De plus $Z_1$ et $Z_2$ sont indépendantes (lemme des coalitions).

**b)** On utilise $\lfloor u\rfloor\le u<\lfloor u\rfloor+1$ et la croissance de la partie entière.

- Si $Z_1\ge k_1+1$ : $mX_1\ge Z_1\ge\lfloor mx\rfloor+1>mx$, donc $X_1>x$.
- Si $X_1>x$ : $mX_1>mx$, donc $Z_1=\lfloor mX_1\rfloor\ge\lfloor mx\rfloor=k_1$.
- Si $Z_2-Z_1\ge k_2+2$ : $mX_2-mX_1>Z_2-(Z_1+1)\ge k_2+1>my$, donc $X_2-X_1>y$.
- Si $X_2-X_1>y$ : $mX_2>mX_1+my\ge Z_1+k_2$, qui est un entier, donc $Z_2=\lfloor mX_2\rfloor\ge Z_1+k_2$.

**c)** D'après 19b,

$$
[Z_1\ge k_1+1]\cap[Z_2-Z_1\ge k_2+2]\subset[X_1>x]\cap[X_2-X_1>y]\subset[Z_1\ge k_1]\cap[Z_2-Z_1\ge k_2]
$$

On passe aux probabilités et on applique la question 18 aux deux événements extrêmes, avec $q=e^{-\lambda/m}$ : $q^{2(k_1+1)}=e^{-2\lambda\frac{\lfloor mx\rfloor+1}{m}}$, $q^{k_2+2}=e^{-\lambda\frac{\lfloor my\rfloor+2}{m}}$, $q^{2k_1}=e^{-2\lambda\frac{\lfloor mx\rfloor}{m}}$ et $q^{k_2}=e^{-\lambda\frac{\lfloor my\rfloor}{m}}$. C'est l'encadrement demandé.

**d)** La probabilité encadrée ne dépend pas de $m$. Quand $m\to+\infty$ : $mx-1<\lfloor mx\rfloor\le mx$ donne $\dfrac{\lfloor mx\rfloor}{m}\to x$ et $\dfrac{\lfloor mx\rfloor+1}{m}\to x$ ; de même $\dfrac{\lfloor my\rfloor}{m}\to y$ et $\dfrac{\lfloor my\rfloor+2}{m}\to y$ ; enfin $e^{-\lambda/m}\to1$. Les deux bornes de 19c tendent vers $\dfrac12e^{-2\lambda x}e^{-\lambda y}$, donc

$$
\boxed{\mathbb{P}\big([X_1>x]\cap[X_2-X_1>y]\big)=\frac12\,e^{-2\lambda x}e^{-\lambda y}}
$$

> [!METHODE]
> Discrétiser pour calculer : on encadre un événement portant sur des variables à densité par deux événements portant sur des variables entières, dont la loi se calcule par des sommes, puis on fait tendre le pas $\frac1m$ vers $0$. La probabilité encadrée ne dépend pas de $m$, les deux bornes ont la même limite.

### Q20

> [!INDICATION]
> **a)** La question 19d avec $x=y=0$ donne $\mathbb{P}(X_2>X_1)$ ; par symétrie on a aussi $\mathbb{P}(X_1>X_2)$.

> [!INDICATION]
> **b)** Découper selon $[X_1<X_2]$, $[X_1>X_2]$ et $[X_1=X_2]$ : sur chacun, $X_{(1)}$ et $X_{(2)}$ s'expriment simplement.

> [!INDICATION]
> **c)** Dans la formule obtenue, prendre $y=0$ puis $x=0$ pour avoir les lois de $T_1$ et $T_2$ ; l'indépendance se lit sur le produit.

#### Solution

**a)** Comme $\mathbb{P}(X_1\le0)=0$, la question 19d avec $x=y=0$ donne

$$
\mathbb{P}(X_2>X_1)=\mathbb{P}\big([X_1>0]\cap[X_2-X_1>0]\big)=\frac12
$$

Le couple $(X_2,X_1)$ vérifie les mêmes hypothèses que $(X_1,X_2)$, donc $\mathbb{P}(X_1>X_2)=\dfrac12$ aussi. Les événements $[X_1<X_2]$, $[X_1>X_2]$ et $[X_1=X_2]$ forment un système complet, d'où

$$
\mathbb{P}(X_1=X_2)=1-\frac12-\frac12=0
$$

Ensuite $[X_{(1)}>0]=[X_1>0]\cap[X_2>0]$ est de probabilité $1$ (intersection de deux événements presque sûrs), et $[X_{(2)}-X_{(1)}>0]=[X_1\ne X_2]$ est de probabilité $1-0=1$. Donc **$X_{(1)}$ et $X_{(2)}-X_{(1)}$ sont presque sûrement à valeurs strictement positives**.

**b)** Notons $E=[X_{(1)}>x]\cap[X_{(2)}-X_{(1)}>y]$, avec $x\ge0$ et $y\ge0$.

- Sur $[X_1<X_2]$ : $X_{(1)}=X_1$ et $X_{(2)}-X_{(1)}=X_2-X_1$. Comme $y\ge0$, l'événement $[X_2-X_1>y]$ est inclus dans $[X_1<X_2]$, donc $E\cap[X_1<X_2]=[X_1>x]\cap[X_2-X_1>y]$.
- Sur $[X_1>X_2]$ : de même, $E\cap[X_1>X_2]=[X_2>x]\cap[X_1-X_2>y]$, qui a la même probabilité que le précédent (on échange les rôles de $X_1$ et $X_2$).
- Sur $[X_1=X_2]$ : $X_{(2)}-X_{(1)}=0\le y$, donc $E\cap[X_1=X_2]=\varnothing$.

En additionnant,

$$
\mathbb{P}\big([X_{(1)}>x]\cap[X_{(2)}-X_{(1)}>y]\big)=2\,\mathbb{P}\big([X_1>x]\cap[X_2-X_1>y]\big)
$$

**c)** D'après 20b et 19d, pour tous réels $x\ge0$ et $y\ge0$,

$$
\mathbb{P}\big([T_1>x]\cap[T_2>y]\big)=e^{-2\lambda x}e^{-\lambda y}\qquad(\star\star)
$$

*Lois.* Comme $T_2>0$ presque sûrement, $(\star\star)$ avec $y=0$ donne $\mathbb{P}(T_1>x)=e^{-2\lambda x}$ pour $x\ge0$ ; et $\mathbb{P}(T_1>x)=1$ pour $x<0$ puisque $T_1>0$ presque sûrement. La fonction de répartition de $T_1$ est donc nulle sur $]-\infty,0[$ et vaut $1-e^{-2\lambda x}$ sur $[0,+\infty[$ : **$T_1$ suit la loi $\mathcal{E}(2\lambda)$**. De même, $(\star\star)$ avec $x=0$ donne $\mathbb{P}(T_2>y)=e^{-\lambda y}$ pour $y\ge0$ : **$T_2$ suit la loi $\mathcal{E}(\lambda)$**.

*Indépendance.* Pour tous réels $x$ et $y$, $\mathbb{P}([T_1>x]\cap[T_2>y])=\mathbb{P}(T_1>x)\,\mathbb{P}(T_2>y)$ : c'est $(\star\star)$ si $x\ge0$ et $y\ge0$, et si par exemple $x<0$, l'événement $[T_1>x]$ est presque sûr et les deux membres valent $\mathbb{P}(T_2>y)$. Les événements $[T_1>x]$ et $[T_2>y]$ sont donc indépendants, ainsi que leurs contraires :

$$
\mathbb{P}\big([T_1\le x]\cap[T_2\le y]\big)=\mathbb{P}(T_1\le x)\,\mathbb{P}(T_2\le y)
$$

pour tous réels $x$ et $y$. Par différences et passages à la limite, cette relation s'étend aux événements $[T_1\in J_1]\cap[T_2\in J_2]$ pour tous intervalles $J_1$ et $J_2$ : **$T_1$ et $T_2$ sont indépendantes**.

*Conclusion.* Pour $n=2$, les variables $T_{2,1}=X_{(2,1)}$ et $T_{2,2}=X_{(2,2)}-X_{(2,1)}$ sont indépendantes, de lois $\mathcal{E}(2\lambda)$ et $\mathcal{E}(\lambda)$, c'est-à-dire $\mathcal{E}((2-i+1)\lambda)$ pour $i=1,2$, et $X_{(2,1)}=T_{2,1}$, $X_{(2,2)}=T_{2,1}+T_{2,2}$ : **le théorème de la question 15 est démontré pour $n=2$**.

> [!PIEGE]
> En 20b, l'hypothèse $y\ge0$ est indispensable : c'est elle qui donne $[X_2-X_1>y]\subset[X_1<X_2]$. En 20c, ne pas oublier que $T_1$ et $T_2$ sont presque sûrement strictement positives : sans cela, on ne passe pas de la probabilité de l'intersection aux lois de $T_1$ et de $T_2$.

## Bilan

- **Méthodes à retenir** : traduire un événement sur une statistique d'ordre en événement sur un nombre de succès (question 2) ; obtenir une densité à partir d'une fonction de répartition en justifiant la régularité avant de dériver ; prouver une convergence en probabilité par espérance et variance (questions 12 et 14a) ou par la fonction de répartition (question 5c) ; discrétiser une variable à densité par une partie entière puis passer à la limite (question 19).
- **Prérequis à revoir** : loi binomiale et loi géométrique, produit de convolution, inégalités de Markov et de Bienaymé-Tchebychev, loi faible des grands nombres, définitions des convergences en loi et en probabilité, estimateur convergent, parcours et modification d'un tableau en Python.
- **Résultats classiques transposables** : la $k$-ième statistique d'ordre a pour fonction de répartition une queue de loi binomiale ; le quantile empirique $X_{(n,\lfloor\alpha n\rfloor)}$ converge vers le quantile $F^{-1}(\alpha)$ ; pour la loi exponentielle, les écarts entre valeurs ordonnées successives sont indépendants et de lois exponentielles (absence de mémoire).

Résultats établis :

- **Première partie** : $F_{(n,k)}(x)=\sum_{\ell=k}^n\binom{n}{\ell}F(x)^\ell(1-F(x))^{n-\ell}$ et $f_{(n,k)}(x)=n\binom{n-1}{k-1}f(x)F(x)^{k-1}(1-F(x))^{n-k}$ ; la suite $\big(X_{(n,\lfloor\alpha n\rfloor)}\big)$ converge en loi et en probabilité vers $F^{-1}(\alpha)$ ; la simulation correspond à la loi uniforme sur $[2,6]$.
- **Deuxième partie** : dans le cas $\mathcal{E}(\lambda)$, $X_{(n,k)}$ a la loi de $T_1+\dots+T_k$ avec $T_i$ indépendantes de lois $\mathcal{E}((n-i+1)\lambda)$ ; $\mathbb{E}(X_{(n,\lfloor\alpha n\rfloor)})\to-\frac1\lambda\ln(1-\alpha)$, la variance tend vers $0$ ; $W_m$ est un estimateur convergent de $\lambda$.
- **Troisième partie** : $\mathbb{P}([X_1>x]\cap[X_2-X_1>y])=\frac12e^{-2\lambda x}e^{-\lambda y}$ ; pour $n=2$, $X_{(1)}$ et $X_{(2)}-X_{(1)}$ sont indépendantes, de lois $\mathcal{E}(2\lambda)$ et $\mathcal{E}(\lambda)$.
