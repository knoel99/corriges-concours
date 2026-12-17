# HEC Option générale — Mathématiques I 1982 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Un angle continu, réparti selon une densité exponentielle décalée, détermine un numéro de secteur discret. La première partie calcule sa loi en regroupant les angles qui correspondent au même secteur après un nombre entier de tours. La deuxième, indépendante, étudie les transitions entre les secteurs choisis d'un tour au suivant. Distinguer l'indice de secteur, le nombre de tours et le numéro de l'expérience facilite la rédaction.

## Partie I

On écrit $h=2\pi/n$ et $x_0=Nh$. Les angles exactement sur une frontière de secteur ont une probabilité nulle.

### Question 1.a

> [!INDICATION]
> Introduire le déplacement au-delà de l'angle minimal.

> [!INDICATION]
> Quel est l'effet d'une translation sur la moyenne et l'écart-type ?

#### Solution

Posons $Z=X-x_0$. Sa densité est $e^{-u}$ pour $u\geq0$, nulle ailleurs. Par intégration, **$F(x)=0$ pour $x\leq x_0$ et $F(x)=1-e^{x_0-x}$ pour $x>x_0$**. Sa courbe part de $(x_0,0)$ après un segment horizontal, croît avec concavité tournée vers le bas et tend vers l'asymptote $y=1$.

![Graphe de la répartition de X, qui est nulle jusqu’à x₀ puis croît vers 1](figures/repartition-angle.svg)

Par intégrations par parties sur $[0,+\infty[$, $\int_0^\infty u e^{-u}\,du=1$ et $\int_0^\infty u^2e^{-u}\,du=2$. Ainsi $E(Z)=1$, $V(Z)=1$ et **$E(X)=x_0+1$, $\sigma(X)=1$**.

### Question 1.b

> [!INDICATION]
> Déterminer si la tranche considérée se situe avant ou après le début du support.

#### Solution

Comme $x_0=Nh$ et $q$ est entier, si $q\leq N$ la tranche est sous le support et sa probabilité est nulle. Si $q>N$, la différence des valeurs de la répartition donne

$$\boxed{P((q-1)h\leq X<qh)=(e^h-1)e^{(N-q)h}.}$$

### Question 1.c

> [!INDICATION]
> Diviser la masse de la tranche par la probabilité d'atteindre sa borne inférieure.

#### Solution

Pour $q\leq N$, la condition est certaine et la probabilité cherchée est nulle. Pour $q>N$, $P(X\geq(q-1)h)=e^{(N-q+1)h}$, donc le rapport vaut **$1-e^{-h}$**.

### Question 2.a

> [!INDICATION]
> Traduire une inégalité stricte portant sur un entier en borne entière.

#### Solution

Comme $n>0$, $nq+k>N$ équivaut à $q>(N-k)/n$. Le premier entier strictement supérieur à ce quotient est $1+\lfloor(N-k)/n\rfloor$. Ainsi **$q\geq1+\lfloor(N-k)/n\rfloor$**.

### Question 2.b

> [!INDICATION]
> Recenser toutes les tranches angulaires qui conduisent au même secteur.

> [!INDICATION]
> Leur premier indice vient de 2.a ; leurs probabilités forment une suite géométrique.

#### Solution

Le secteur $k$ correspond, hors frontières, aux angles entre $(nq+k-1)h$ et $(nq+k)h$, $q\in\mathbb Z$. Posons $u=(N-k)/n$ et $q_0=1+\lfloor u\rfloor$. Seuls les $q\geq q_0$ ont une probabilité positive. I.1.b donne

$$P_n(k)=(e^h-1)\sum_{q=q_0}^\infty e^{(N-k-nq)h}
=\frac{e^h-1}{e^{nh}-1}\,e^{nh(u-\lfloor u\rfloor)}.$$

En notant $\{u\}=u-\lfloor u\rfloor=\overline E(u)$ comme dans le sujet, on trouve

$$\boxed{P_n(k)=\beta\alpha^{\{(N-k)/n\}},\quad \alpha=e^{2\pi},\quad \beta=\frac{e^{2\pi/n}-1}{e^{2\pi}-1}.}$$

> [!PIEGE]
> Si le premier angle possible tombe exactement sur une frontière, la tranche qui se termine à cet angle a une probabilité nulle. La somme commence au premier indice strictement admissible.

### Question 3.a

> [!INDICATION]
> Remplacer $N$ par son quotient entier multiplié par $n$, plus son reste.

#### Solution

Écrire $N=nd+r$, avec $d\in\mathbb N$, donne $(N-k)/n=d+(r-k)/n$. La partie fractionnaire est inchangée par addition d'un entier. Par conséquent

$$\boxed{P_n(k)=\beta\alpha^{(r-k)/n-\lfloor(r-k)/n\rfloor}.}$$

### Question 3.b

> [!INDICATION]
> Situer le quotient entre deux entiers consécutifs pour chacun des signes de $r-k$.

#### Solution

Puisque $1\leq k\leq n$ et $0\leq r\leq n-1$, on a $-1\leq(r-k)/n<1$. Sa partie entière est **0 lorsque $k\leq r$**, **$-1$ lorsque $k>r$**.

### Question 3.c

> [!INDICATION]
> Dans le cas $r=0$, quel est le signe de $r-k$ à tous les indices ?

> [!INDICATION]
> Prolonger l'expression à un argument réel pour tracer la courbe support.

#### Solution

Pour $r=0$ et $1\leq k\leq n$, on a **$P_n(k)=\beta\alpha^{1-k/n}$**. Le rapport $P_n(k+1)/P_n(k)=\alpha^{-1/n}<1$ donne le tableau de variation

$$k:1\longrightarrow n,\qquad P_n(k):\ \beta\alpha^{1-1/n}\ \searrow\ \beta.$$

Les points $(k,P_n(k))$ appartiennent au graphe de $x\mapsto\beta\alpha^{1-x/n}$, décroissant et convexe. Le dessin superpose points et courbe pour $n=8$.

![Secteurs pour r nul : les huit probabilités sont portées par une exponentielle décroissante](figures/secteurs-r0.svg)

### Question 3.d

> [!INDICATION]
> Étudier séparément les indices de part et d'autre du reste.

> [!INDICATION]
> Comparer les valeurs prises au dernier indice du premier intervalle et au premier du second.

#### Solution

Si $1\leq r<n$, les deux ensembles $1\leq k\leq r$ et $r+1\leq k\leq n$ sont tous deux non vides. Ils donnent respectivement $\lfloor(r-k)/n\rfloor=0$ et $-1$. Ainsi

$$P_n(k)=\begin{cases}\beta\alpha^{(r-k)/n},&1\leq k\leq r,\\ \beta\alpha^{1+(r-k)/n},&r<k\leq n.\end{cases}$$

Le tableau se lit en deux segments. De $k=1$ à $r$, la suite décroît de $\beta\alpha^{(r-1)/n}$ à $\beta$. De $r$ à $r+1$, elle monte à $\beta\alpha^{1-1/n}$. De $r+1$ à $n$, elle décroît jusqu'à $\beta\alpha^{r/n}$. Une des deux portions décroissantes se réduit à un point si $r=1$ ou $r=n-1$.

![Probabilités par secteur pour n = 8, r = 3 ; saut entre les secteurs 3 et 4](figures/secteurs-r3.svg)

### Question 3.e

> [!INDICATION]
> Quelles classes modulo $n$ parcourt $r-k$ quand $k$ parcourt tous les secteurs ?

#### Solution

Les restes de $r-k$ modulo $n$ parcourent exactement $0,1,\ldots,n-1$. L'ensemble des probabilités est donc **$\{\beta\alpha^{j/n}:0\leq j<n\}$** pour tout $r$. Son minimum est **$\beta$**, son maximum **$\beta\alpha^{1-1/n}$**.

### Question 4

> [!INDICATION]
> Normaliser une somme géométrique finie.

> [!INDICATION]
> Pour la moyenne, différencier le polynôme qui engendre la somme géométrique.

#### Solution

Pour $r=0$, posons $s=\alpha^{-1/n}$. Alors $P_n(k)=\beta\alpha s^k$. La somme vaut $\beta\alpha s(1-s^n)/(1-s)=1$. Comme $s^n=1/\alpha$, on en déduit

$$\boxed{\beta=\frac{\alpha^{1/n}-1}{\alpha-1}.}$$

La loi normalisée s'écrit $(1-s)s^{k-1}/(1-s^n)$. Dériver $\sum_{k=1}^n s^k=s(1-s^n)/(1-s)$ donne la somme des $ks^{k-1}$. On obtient

$$\boxed{E(Y)=\frac1{1-s}-\frac{ns^n}{1-s^n}=\frac1{1-\alpha^{-1/n}}-\frac{n}{\alpha-1}.}$$

### Question 5.a

> [!INDICATION]
> Revenir à la contrainte $x_0=Nh$ ; elle impose un rapport constant.

> [!INDICATION]
> Interpréter $r/n$ comme une partie fractionnaire.

#### Solution

On a **$N/n=x_0/(2\pi)$**. La division euclidienne donne **$r/n=\{x_0/(2\pi)\}=:\rho$**. La non-congruence de $x_0$ à 0 modulo $2\pi$ garantit $0<\rho<1$. Ainsi $r=n\rho\geq k$ pour $n$ assez grand. On considère ici les entiers $n$ pour lesquels $N=nx_0/(2\pi)$ est entier, comme l'impose le modèle. Dès qu'un tel couple existe, ses multiples fournissent une suite d'indices admissibles non bornée.

### Question 5.b

> [!INDICATION]
> Utiliser la première branche de 3.d, puis développer l'exponentielle en $1/n$.

#### Solution

Pour $r\geq k$, $P_n(k)=\beta\alpha^{r/n}\alpha^{-k/n}$. À $k$ fixé, $\alpha^{-k/n}\to1$, et $\alpha^{1/n}-1\sim(\ln\alpha)/n$. Avec l'expression de $\beta$ en 4,

$$\boxed{P_n(k)\sim\alpha^{r/n}\frac{\ln\alpha}{n(\alpha-1)}.}$$

## Partie II

Le secteur choisi à chaque expérience dépend de l'issue de l'expérience précédente. On conserve les notations $p_k=P_n(k)$ et $a_k=p_{k-1}+p_k+p_{k+1}$, avec indices circulaires.

### Question 1

> [!INDICATION]
> Conditionner le premier résultat par le secteur choisi.

> [!INDICATION]
> Combien de fois chaque $p_i$ apparaît-il dans la somme des $a_k$ ?

#### Solution

Le premier choix est uniforme, **$C_k(1)=1/n$**. Le succès au sens de l'énoncé correspond aux trois secteurs $k-1,k,k+1$, distincts puisque $n\geq4$. Ainsi **$G_k(1)=a_k$**. Comme $\sum_k a_k=3\sum_i p_i=3$, la formule des probabilités totales donne **$G(1)=3/n$**.

### Question 2

> [!INDICATION]
> Distinguer le maintien en $k$ et l'arrivée en $k$ depuis un autre secteur.

#### Solution

Les résultats successifs étant indépendants, **$G_k(m)=a_k$** pour tout $m$. Depuis $k$, on conserve ce choix en cas de succès, de probabilité $a_k$. Depuis $i\ne k$, on arrive en $k$ en cas d'échec, de probabilité $1-a_i$, suivi d'un choix uniforme parmi $n-1$ secteurs. En conditionnant sur le secteur de rang $m$,

$$\boxed{C_k(m+1)=a_k C_k(m)+\frac1{n-1}\sum_{i\ne k}(1-a_i)C_i(m).}$$

### Question 3.a

> [!INDICATION]
> Dans un produit matrice-vecteur colonne, quel indice désigne l'état de départ ?

#### Solution

La récurrence s'écrit $C_{m+1}=MC_m$ avec

$$\boxed{M_{ki}=\begin{cases}a_i,&k=i,\\(1-a_i)/(n-1),&k\ne i.\end{cases}}$$

Par récurrence, $C_m=M^{m-1}C_1$ pour $m\geq1$, avec $C_1=(1/n,\ldots,1/n)^{\mathsf T}$.

> [!METHODE]
> Chaque colonne décrit la distribution du secteur suivant à partir d'un secteur donné. Sa somme égale 1.

### Question 3.b

> [!INDICATION]
> Exprimer la probabilité totale de succès comme produit scalaire.

#### Solution

Avec $A=(a_1,\ldots,a_n)^{\mathsf T}$, on a $G(m)=\sum_k a_k C_k(m)$. Ainsi

$$\boxed{G(m)=A^{\mathsf T} M^{m-1}C_1.}$$

### Question 4.a

> [!INDICATION]
> La somme des $a_k$ a déjà été obtenue au premier coup.

#### Solution

Sous l'hypothèse simplificatrice de valeurs égales, leur somme vaut 3, donc **$a_k=3/n$ pour tout $k$**.

### Question 4.b

> [!INDICATION]
> Identifier séparément la valeur hors diagonale et la valeur diagonale.

#### Solution

La valeur hors diagonale de $M$ est $\mu=(1-3/n)/(n-1)=(n-3)/(n(n-1))$. Si $J$ est la matrice dont tous les coefficients valent 1, la diagonale de $\lambda I+\mu J$ vaut $\lambda+\mu$. D'où

$$\boxed{M=\lambda I+\mu J,\qquad \lambda=3/n-\mu=2/(n-1).}$$

### Question 4.c

> [!INDICATION]
> Calculer le carré de $J$, puis reconnaître une projection.

> [!INDICATION]
> Étudier $M$ sur cette projection et sa complémentaire.

#### Solution

Chaque coefficient de $J^2$ vaut $n$, donc **$J^q=n^{q-1}J$** pour $q\geq1$. La matrice $P=J/n$ vérifie $P^2=P$ et $P(I-P)=(I-P)P=0$. Comme $\lambda+n\mu=1$, on a $M=P+\lambda(I-P)$. En prenant la puissance $m-1$, y compris pour $m=1$,

$$\boxed{M^{m-1}=P+\lambda^{m-1}(I-P)=\lambda^{m-1}I+\frac{1-\lambda^{m-1}}n J.}$$

### Question 4.d

> [!INDICATION]
> Utiliser la valeur commune des probabilités conditionnelles dans la formule des probabilités totales.

#### Solution

Comme $\sum_k C_k(m)=1$ et tous les $a_k$ valent $3/n$, **$G(m)=3/n$ pour tout $m$** sous l'hypothèse de II.4. Ce résultat était prévisible : la probabilité conditionnelle de succès est la même pour chaque secteur, donc sa moyenne a encore cette valeur, quelle que soit la distribution du choix. La formule matricielle confirme aussi $M^{m-1}C_1=C_1$.

## Bilan

Le passage d'un angle à un secteur regroupe une infinité de tranches régulièrement espacées ; la décroissance exponentielle transforme ce regroupement en somme géométrique. L'angle minimal change l'ordre des probabilités par permutation circulaire. Dans la deuxième partie, le vecteur colonne des probabilités évolue par une matrice dont les colonnes somment à 1. L'égalité des probabilités conditionnelles de succès dans la dernière question dispense du calcul de puissances pour trouver la probabilité totale.
