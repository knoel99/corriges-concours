# Centrale-Supélec TSI — Maths 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1999110fd87904bf38c14572c20fe281d7cfad95#diff-5a2b4a75251c3ac53712f56a79706f254e4994a50043a036157efd6f98a28124) |

## Présentation du sujet

L’épreuve « Fonctions génératrices et applications » dure 4 heures, calculatrice autorisée. La partie I (Q1 à Q14) utilise des polynômes pour déterminer si la somme de deux dés indépendants peut être uniforme. La partie II (Q15 à Q26) relie les dérivées d’une série entière aux moments d’une variable aléatoire, puis étudie deux lois construites à partir de la loi de Poisson.

## Partie I — Cas d’un univers fini

**I.A – Définition et propriétés**

### Q1
#### Solution
Sur l’événement $\{X=x_k\}$, la variable $t^X$ vaut $t^{x_k}$, avec la convention $t^0=1$, y compris en zéro. Ces événements forment une partition de $\Omega$. Le théorème de transfert donne donc, pour tout réel $t$,
$$\boxed{G_X(t)=\sum_{k=1}^{n}P(X=x_k)t^{x_k}}$$
Cette somme finie de monômes à exposants entiers naturels et à coefficients réels définit une **fonction polynomiale**.

### Q2
#### Solution
En $t=1$, il reste la somme des probabilités de la partition précédente. Ainsi,
$$\boxed{G_X(1)=1}$$

### Q3
#### Solution
Les probabilités de l’échec et du succès sont respectivement $1-p$ et $p$. Le polynôme est de degré un :
$$\boxed{G_X(t)=1-p+pt}$$

### Q4
#### Solution
Chaque valeur de $1$ à $n$ a pour probabilité $1/n$. Pour $t\ne1$, la somme géométrique donne
$$\begin{aligned}
G_X(t)&=\frac{1}{n}\sum_{k=1}^{n}t^k\\
&=\frac{t}{n}\frac{t^n-1}{t-1}
\end{aligned}$$
En $t=1$, on a $G_X(1)=1$.

Pour la factorisation complète sur $\mathbb R$, posons $\varepsilon_n=1$ si $n$ est pair et $\varepsilon_n=0$ sinon. Parmi les racines $n$-ièmes de l’unité autres que $1$, seule $-1$ est réelle lorsque $n$ est pair ; toutes les racines non réelles se groupent par paires conjuguées. Ainsi, pour tout réel $t$,
$$\boxed{G_X(t)=\frac{t}{n}(t+1)^{\varepsilon_n}\prod_{j=1}^{\lfloor(n-1)/2\rfloor}\left(t^2-2t\cos(2\pi j/n)+1\right)}$$
Un produit vide vaut $1$.

### Q5
#### Solution
Notons $m$ le nombre d’essais de la loi binomiale, qui n’est pas précisé par le seul paramètre $p$. Pour $X$ de loi $\mathcal B(m,p)$,
$$G_X(t)=\sum_{k=0}^{m}\binom{m}{k}(pt)^k(1-p)^{m-k}$$
Le binôme de Newton donne
$$\boxed{G_X(t)=(1-p+pt)^m}$$
Dans la notation $\mathcal B(n,p)$, l’exposant est donc $n$. Si $n$ désigne plutôt le nombre de valeurs de probabilité strictement positive, alors $m=n-1$.

### Q6
#### Solution
Pour tout réel $t$, on a $t^{X+Y}=t^Xt^Y$. Les variables $t^X$ et $t^Y$ sont indépendantes car $X$ et $Y$ le sont. L’espérance de leur produit est donc le produit de leurs espérances :
$$\boxed{G_{X+Y}(t)=G_X(t)G_Y(t)}$$

**I.B – Une application**

### Q7
#### Solution
Les dés étant distingués, une issue est le couple ordonné des faces du premier et du second dé. On prend
$$\boxed{\Omega=\{1,\ldots,6\}^2}$$
Les 36 couples ne sont pas supposés équiprobables.

### Q8
#### Solution
La somme est comprise entre $2$ et $12$. Tout entier $s$ de $2$ à $7$ est obtenu par le couple $(1,s-1)$, et tout entier $s$ de $8$ à $12$ par le couple $(6,s-6)$. Ainsi,
$$\boxed{Z(\Omega)=\{2,\ldots,12\}}$$

### Q9
#### Solution
Sous l’hypothèse d’uniformité, chacune des onze sommes a pour probabilité $1/11$. Par conséquent,
$$G_Z(t)=\frac{1}{11}\sum_{s=2}^{12}t^s$$
On a donc $G_Z(t)=t^2P(t)$ avec
$$\boxed{P(t)=\frac{1}{11}\sum_{k=0}^{10}t^k}$$
Son coefficient dominant est $1/11$, donc $P$ est de degré $10$.

### Q10
#### Solution
Posons
$$\begin{aligned}
Q(t)&=\sum_{k=1}^{6}\alpha_k t^{k-1}\\
R(t)&=\sum_{k=1}^{6}\beta_k t^{k-1}
\end{aligned}$$
Ces polynômes appartiennent à $\mathbb R_5[T]$. On a $G_X(t)=tQ(t)$ et $G_Y(t)=tR(t)$. Par indépendance et par Q6,
$$\boxed{G_Z(t)=t^2Q(t)R(t)}$$

### Q11
#### Solution
Les deux écritures de $G_Z$ donnent l’identité polynomiale $T^2P=T^2QR$. En simplifiant par le polynôme non nul $T^2$, on obtient
$$\boxed{P=QR}$$
Puisque $P$ est non nul, les degrés de $Q$ et de $R$ s’additionnent pour donner $10$. Chacun étant au plus égal à $5$, **les deux polynômes sont de degré $5$**.

### Q12
#### Solution
En $z=1$, la somme vaut $11$. Pour $z\ne1$, l’identité
$$(z-1)\sum_{k=0}^{10}z^k=z^{11}-1$$
montre que les solutions sont les racines onzièmes de l’unité autres que $1$, soit
$$\boxed{\left\{e^{2\pi i j/11}:j\in\{1,\ldots,10\}\right\}}$$
Sur $\mathbb R$, la fonction $x\mapsto x^{11}$ est strictement croissante, donc $1$ est l’unique solution réelle de $x^{11}=1$. La somme proposée n’a donc **aucune racine réelle**.

### Q13
#### Solution
Un polynôme réel de degré $5$ a des limites infinies de signes opposés en $-\infty$ et en $+\infty$, d’après son terme dominant. Par continuité et par le théorème des valeurs intermédiaires, **$Q$ et $R$ ont chacun au moins une racine réelle**.

### Q14
#### Solution
Une racine réelle de $Q$ est une racine de $P$ puisque $P=QR$. Or, d’après Q9 et Q12, $P$ n’a aucune racine réelle. Cette contradiction prouve qu’**il est impossible de piper deux dés à six faces indépendants de façon à rendre leur somme uniforme sur $\{2,\ldots,12\}$**.

## Partie II — Cas d’un univers infini

**II.A – Définition et propriétés**

### Q15
#### Solution
Posons $p_k=P(X=k)$. Pour $|t|\le1$, on a $|p_kt^k|\le p_k$. Comme $\sum_{k=0}^{\infty}p_k=1$, la série génératrice converge absolument sur $[-1,1]$. Son rayon de convergence vérifie donc
$$\boxed{R\ge1}$$

### Q16
#### Solution
Une série entière se dérive terme à terme à l’intérieur de son intervalle de convergence, et sa série dérivée a le même rayon. En itérant, pour tout entier $m\ge1$ et tout $|t|<R$, on obtient
$$G_X^{(m)}(t)=\sum_{k=m}^{\infty}\frac{k!}{(k-m)!}p_kt^{k-m}$$
Ainsi, **$G_X$ est de classe $\mathcal C^\infty$ sur $]-R,R[$**.

### Q17
#### Solution
Si $R>1$, le point $1$ est intérieur à l’intervalle de convergence ; en particulier, $G_X$ y est deux fois dérivable. Les sommes suivantes sont finies :
$$\begin{aligned}
G_X'(1)&=\sum_{k=1}^{\infty}kp_k\\
G_X''(1)&=\sum_{k=2}^{\infty}k(k-1)p_k
\end{aligned}$$
Par transfert,
$$\boxed{\mathbb E(X)=G_X'(1)}$$
$$\boxed{\mathbb E\bigl(X(X-1)\bigr)=G_X''(1)}$$
L’identité $X^2=X(X-1)+X$ assure l’existence du moment d’ordre deux. En retranchant le carré de l’espérance à ce moment, on trouve
$$\boxed{V(X)=G_X''(1)+G_X'(1)-\bigl(G_X'(1)\bigr)^2}$$

**Un exemple : loi de Poisson**

### Q18
#### Solution
Pour la loi de Poisson de paramètre $\lambda$, on a
$$G_X(t)=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda t)^k}{k!}$$
La série exponentielle converge absolument pour tout réel $t$. Ainsi, **$R=+\infty$** et
$$\boxed{G_X(t)=e^{-\lambda}e^{\lambda t}}$$

### Q19
#### Solution
Le rayon étant infini, Q17 s’applique. En dérivant $t\mapsto e^{\lambda(t-1)}$, on trouve $G_X'(1)=\lambda$ et $G_X''(1)=\lambda^2$. Ainsi,
$$\boxed{\mathbb E(X)=\lambda}$$
Le terme $\lambda^2$ du moment factoriel se simplifie avec le carré de l’espérance dans la variance, d’où
$$\boxed{V(X)=\lambda}$$

**II.B – Première application : une loi construite à partir de la loi de Poisson**

### Q20
#### Solution
L’événement $\{Y=0\}$ est la réunion disjointe de $\{X=0\}$ et des événements $\{X=2k+1\}$ pour $k\ge0$. Par additivité,
$$\begin{aligned}
P(Y=0)&=P(X=0)+\sum_{k=0}^{\infty}P(X=2k+1)\\
&=e^{-\lambda}\left(1+\sum_{k=0}^{\infty}\frac{\lambda^{2k+1}}{(2k+1)!}\right)
\end{aligned}$$
La série dans la parenthèse, après le terme $1$, est $f(\lambda)$. Ainsi,
$$\boxed{P(Y=0)=e^{-\lambda}\bigl(1+f(\lambda)\bigr)}$$

### Q21
#### Solution
En soustrayant les séries absolument convergentes de $e^\lambda$ et de $e^{-\lambda}$, les termes pairs s’annulent et les termes impairs sont doublés. On obtient
$$\boxed{f(\lambda)=\frac{e^\lambda-e^{-\lambda}}{2}}$$

### Q22
#### Solution
En zéro, Q20 et Q21 donnent
$$\boxed{P(Y=0)=e^{-\lambda}+\frac{1-e^{-2\lambda}}{2}}$$
Pour chaque entier $k\ge1$, l’événement $\{Y=k\}$ coïncide avec $\{X=2k\}$. Donc
$$\boxed{P(Y=k)=e^{-\lambda}\frac{\lambda^{2k}}{(2k)!}}$$
La variable $Y$ ne prend pas de valeur en dehors de $\mathbb N$.

### Q23
#### Solution
Comme $0\le Y\le X/2$ et que $X$ admet une espérance finie d’après Q19, la variable $Y$ admet une espérance. D’après sa loi,
$$\begin{aligned}
\mathbb E(Y)&=e^{-\lambda}\sum_{k=1}^{\infty}k\frac{\lambda^{2k}}{(2k)!}\\
&=\frac{\lambda e^{-\lambda}}{2}\sum_{k=1}^{\infty}\frac{\lambda^{2k-1}}{(2k-1)!}\\
&=\frac{\lambda e^{-\lambda}}{2}f(\lambda)
\end{aligned}$$
En utilisant Q21,
$$\boxed{\mathbb E(Y)=\frac{\lambda}{4}\bigl(1-e^{-2\lambda}\bigr)}$$

**II.C – Seconde application : une loi produit**

### Q24
#### Solution
Le produit $Z$ est nul si $Y=0$, ou si $Y=1$ et $X=0$. Ces cas sont disjoints. Avec $q=1-p$, l’indépendance donne
$$\boxed{P(Z=0)=q+pe^{-\lambda}}$$

### Q25
#### Solution
Pour tout entier $k\ge1$, avoir $Z=k$ équivaut à avoir simultanément $Y=1$ et $X=k$. Par indépendance, $P(Z=k)=pP(X=k)$. En tenant compte de Q24,
$$\begin{aligned}
G_Z(t)&=q+pe^{-\lambda}+p\sum_{k=1}^{\infty}P(X=k)t^k\\
&=q+pG_X(t)
\end{aligned}$$
La série converge absolument pour tout réel $t$ par Q18. Comme $G_Y(u)=q+pu$, on conclut que
$$\boxed{G_Z=G_Y\circ G_X}$$

### Q26
#### Solution
La série de Q25 est de rayon infini. Ses deux premières dérivées en $1$ sont $G_Z'(1)=p\lambda$ et $G_Z''(1)=p\lambda^2$. D’après Q17,
$$\boxed{\mathbb E(Z)=p\lambda}$$
En retranchant $(p\lambda)^2$ à $p\lambda^2+p\lambda$, on obtient
$$\boxed{V(Z)=p\lambda+p(1-p)\lambda^2}$$

## Bilan

Dans le problème des dés, l’indépendance impose deux facteurs de degré impair alors que le polynôme de la loi uniforme des sommes n’a aucune racine réelle. Lorsque le rayon de convergence est strictement supérieur à $1$, les dérivées en $1$ donnent l’espérance et le moment factoriel d’ordre deux. Les deux applications à la loi de Poisson reposent respectivement sur la séparation des indices pairs et impairs et sur la distinction des deux valeurs d’une variable de Bernoulli.
