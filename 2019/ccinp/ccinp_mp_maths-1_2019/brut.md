# CCINP MP — Mathématiques 1 2019 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (intégrale et série, fonction génératrice) et un problème (séries de fonctions $\sum a_n\frac{x^n}{1-x^n}$).

---

# EXERCICE I

On admet $\sum_{n\ge1}\frac1{n^2}=\frac{\pi^2}{6}$, et $f(t)=\dfrac{te^{-t}}{1-e^{-t}}$ pour $t>0$.

### Q1

En $0$ : $f(t)\to1$ (prolongeable par continuité). En $+\infty$ : $f(t)\sim te^{-t}$, intégrable. Donc **$f$ est intégrable sur $]0;+\infty[$**.

Pour $t>0$ : $\dfrac{t}{1-e^{-t}}=\sum_{k\ge0}t e^{-kt}$ (série géométrique). Par intégration terme à terme (termes positifs) :
$$\int_0^{+\infty}\frac{t\,e^{-t}}{1-e^{-t}}\,\mathrm dt=\sum_{k\ge1}\int_0^{+\infty}t e^{-kt}\mathrm dt=\sum_{k\ge1}\frac1{k^2}.$$
Donc
$$\boxed{\int_0^{+\infty}\Bigl(\frac{t}{1-e^{-t}}-1\Bigr)\mathrm dt=\sum_{k\ge1}\frac1{k^2}=\frac{\pi^2}{6}.}$$

---

# EXERCICE II

### Q2

$G_X(t)=\sum_{n\ge0}p_n t^n$ avec $p_n\ge0$, $\sum p_n=1$. Pour $|t|<1$ : $\sum p_n|t|^n\le\sum p_n=1<+\infty$ : la série converge absolument. Donc $]-1;1[\subset D_{G_X}$.

### Q3

$G_S(t)=G_{X_1}(t)G_{X_2}(t)$ pour $t\in]-1;1[$.

*Méthode 1 (produit de Cauchy)* : $G_{X_1}G_{X_2}=\sum_n\Bigl(\sum_{k=0}^n p_k q_{n-k}\Bigr)t^n$, et $P(X_1+X_2=n)=\sum_k p_k q_{n-k}$.

*Méthode 2 (espérance)* : $G_S(t)=E(t^{X_1+X_2})=E(t^{X_1}t^{X_2})=E(t^{X_1})E(t^{X_2})$ par indépendance.

### Q4

Une boule : $P(X=0)=\frac14$, $P(X=1)=\frac12$, $P(X=2)=\frac14$. Donc $G_X(t)=\dfrac{1+2t+t^2}{4}=\Bigl(\dfrac{1+t}{2}\Bigr)^2$.

Par récurrence sur l’indépendance : $G_{S_n}(t)=\Bigl(\dfrac{1+t}{2}\Bigr)^{2n}=\sum_{k=0}^{2n}\binom{2n}{k}\frac{t^k}{2^{2n}}$.

Donc $\boxed{S_n\sim\mathcal B\Bigl(2n,\dfrac12\Bigr)}$ : $P(S_n=k)=\binom{2n}{k}\dfrac1{2^{2n}}$ pour $0\le k\le2n$.

---

# PROBLÈME — Séries de fonctions $\sum a_n\dfrac{x^n}{1-x^n}$

## Partie I

### Q5

Pour $x\in]-1;1[$ : $x^n=e^{n\ln x}$ avec $\ln x<0$, donc $1-x^n\sim -n\ln x=n|\ln x|$. Ainsi $\dfrac{x^n}{1-x^n}\sim\dfrac{x^n}{n|\ln x|}$, et comme la série entière $\sum a_n x^n$ a rayon 1, $\sum |a_n||x|^n$ converge : **la série $\sum a_n\frac{x^n}{1-x^n}$ converge absolument**.

Exemple hors de $]-1;1[$ : $a_n=\dfrac{(-1)^n}{n^2}$ (rayon 1) ; en $x_0=-2$, $\dfrac{x_0^n}{1-x_0^n}\to-1$, donc la série $\sum a_n\frac{x_0^n}{1-x_0^n}$ converge (absolument).

### Q6

Pour $|x|\le b<1$ : $\left|\dfrac{x^n}{1-x^n}\right|\le\dfrac{b^n}{1-b^n}\le C b^n$, et $\sum|a_n|b^n$ converge (rayon 1) : **convergence normale sur tout segment $[−b,b]\subset]-1;1[$**.

### Q7

$f(x)=\sum_{n\ge1}a_n\dfrac{x^n}{1-x^n}$ est continue sur $]-1;1[$ (somme uniforme sur les segments). La série des dérivées $\sum a_n\dfrac{n x^{n-1}}{(1-x^n)^2}$ converge normalement sur les segments (même argument), donc $f$ est $C^1$ et
$$f'(x)=\sum_{n\ge1}a_n\frac{n x^{n-1}}{(1-x^n)^2},\qquad \boxed{f'(0)=a_1.}$$

### Q8

$\dfrac{x^n}{1-x^n}=\sum_{p\ge1}x^{np}$. La famille $(a_n x^{np})_{(n,p)}$ est sommable (car $\sum_n |a_n|\sum_p |x|^{np}<+\infty$). Par Fubini :
$$f(x)=\sum_{n\ge1}a_n\sum_{p\ge1}x^{np}=\sum_{m\ge1}\Bigl(\sum_{d\mid m}a_d\Bigr)x^m.$$

## Partie II

### Q9

$a_n=1$ : $b_m=\sum_{d\mid m}1=d(m)$ (nombre de diviseurs). Donc
$$\boxed{f(x)=\sum_{m\ge1}d(m)\,x^m.}$$

### Q10

$0\le\varphi(n)\le n$ et $\varphi(n)=n$ pour $n$ premier... le rayon de $\sum\varphi(n)x^n$ vaut 1 (car $\varphi(n)\le n$ et il existe des n avec φ(n) ~ n, ex. n premier : φ(p)=p−1). Pour $n=12$ : diviseurs $1,2,3,4,6,12$, $\varphi=1,1,2,2,2,4$, somme $=12$ ✓.

Comme $m=\sum_{d\mid m}\varphi(d)$, on a $b_m=m$, donc
$$\boxed{f(x)=\sum_{m\ge1}m\,x^m=\frac{x}{(1-x)^2}.}$$

### Q11

$\ln(1+x)=\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n}x^n$ pour $x\in]-1;1]$. Par double limite (convergence uniforme sur $[0;1]$ de la série... théorème d’Abel) : en $x=1$, $\sum_{n\ge1}\dfrac{(-1)^{n+1}}{n}=\ln2$, donc
$$\boxed{\sum_{n\ge1}\frac{(-1)^n}{n}=-\ln2.}$$

### Q12

$a_n=(-1)^n$ : $f(x)=\sum_{n\ge1}(-1)^n\dfrac{x^n}{1-x^n}$. En $x\to0$ : $f(x)\sim a_1 x=-x$ (terme dominant), donc $\boxed{\lim_{x\to0}\dfrac{f(x)}{x}=-1=f'(0)}$ (cohérent avec Q7).

Au voisinage de $1$ ($x\in]0;1[$) : $\dfrac{1}{1-x^n}=1+x+x^2+\dots+x^{n-1}+\dfrac{x^n}{1-x^n}$, et $\dfrac{x^n}{1-x^n}\sim\dfrac{1}{n(1-x)}$. Donc
$$f(x)\sim\frac{1}{1-x}\sum_{n\ge1}\frac{(-1)^n}{n},$$
soit $$\boxed{f(x)\underset{x\to1^-}{\sim}\frac{-\ln2}{1-x}.}$$
