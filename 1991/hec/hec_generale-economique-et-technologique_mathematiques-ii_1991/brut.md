# HEC Générale, économique et technologique — Mathématiques II 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures, étudie le gain d’un joueur de pile ou face. La partie I calcule des sommes à coefficients binomiaux. La partie II les utilise pour déterminer la loi du rang d’un succès, puis l’espérance du gain. Les deux rubriques intitulées C) dans les feuillets fournis sont traitées dans leur ordre : mise d’un franc, puis mises géométriques.

On fixe $0<x<1$ et on note $p=1-x$ la probabilité de pile. Une variable est dite admettre une espérance lorsque cette espérance est finie.

## Partie I — Résultats préliminaires d’analyse

### Q1
#### Solution

**1.** Dans $s(n,0)-x s(n,0)$, seuls subsistent le terme constant et le terme de degré $n+1$. Ainsi,

$$\boxed{s(n,0)=\frac{1-x^{n+1}}{1-x}}$$

Comme $x^{n+1}\to0$, on obtient $\displaystyle\lim_{n\to\infty}s(n,0)=\frac1{1-x}$.

### Q2
#### Solution

**2.a)** Pour $n\ge1$, on a $\ln(nx^n)=n\bigl(\ln x+\frac{\ln n}{n}\bigr)$. La parenthèse tend vers $\ln x<0$, donc le logarithme tend vers $-\infty$. Par conséquent,

$$\boxed{\lim_{n\to\infty}nx^n=0}$$

### Q3
#### Solution

**2.b)** Dans la différence entre $s(n,1)=\sum_{k=0}^n(k+1)x^k$ et son produit par $x$, le coefficient de $x^k$ vaut $1$ pour $0\le k\le n$. Il reste un terme de degré $n+1$ :

$$\boxed{(1-x)s(n,1)=s(n,0)-(n+1)x^{n+1}}$$

Le dernier terme tend vers zéro d’après 2.a). En utilisant 1 et en divisant par $1-x$, on trouve

$$\boxed{\lim_{n\to\infty}s(n,1)=\frac1{(1-x)^2}}$$

### Q4
#### Solution

**2.c)** La dérivée en $x$ du polynôme $\sum_{j=0}^{n+1}t^j$ est $s(n,1)$. La dérivation de son expression géométrique donne

$$s(n,1)=\frac{1-(n+2)x^{n+1}+(n+1)x^{n+2}}{(1-x)^2}.$$

Les deux termes du numérateur qui dépendent de $n$ tendent vers zéro. On retrouve la limite **$1/(1-x)^2$**.

### Q5
#### Solution

**3.a)** On écrit $s(n,r)=\sum_{k=0}^n\binom{r+k}{r}x^k$. Pour $r,k\ge1$, les formules factorielles donnent

$$\begin{aligned}
\binom{r+k}{r}-\binom{r+k-1}{r}
&=\left(\frac{r+k}{r}-\frac{k}{r}\right)\binom{r+k-1}{r-1}\\
&=\binom{r+k-1}{r-1}.
\end{aligned}$$

Dans $s(n,r)-xs(n,r)$, cette différence est le coefficient de $x^k$ pour $1\le k\le n$. Le terme constant vaut $1$ et le dernier terme vient de $-xs(n,r)$. D’où

$$\boxed{(1-x)s(n,r)=s(n,r-1)-\binom{n+r}{r}x^{n+1}}$$

### Q6
#### Solution

**3.b)** À $r$ fixé, $r\ln n+n\ln x\to-\infty$, donc $n^rx^n\to0$. De plus, pour $r\ge1$,

$$\binom{n+r}{r}=\frac{(n+1)\cdots(n+r)}{r!}\sim\frac{n^r}{r!}.$$

Ainsi **$\binom{n+r}{r}x^n\to0$**, également pour $r=0$ puisque $x^n\to0$.

La limite de $s(n,0)$ est connue. Si $s(n,r-1)$ tend vers $(1-x)^{-r}$, la relation de 3.a), dont le terme de bord tend vers zéro, montre que $s(n,r)$ tend vers $(1-x)^{-r-1}$. Par récurrence,

$$\boxed{s(r):=\lim_{n\to\infty}s(n,r)=\frac1{(1-x)^{r+1}}}$$

### Q7
#### Solution

**3.c)** Soit $y>0$. Si $0<y<1$, la question précédente appliquée à $y$ donne

$$\sum_{k=0}^{\infty}\binom{r+k}{r}y^k=\frac1{(1-y)^{r+1}}.$$

Si $y\ge1$, le terme général est supérieur ou égal à $1$ : la série diverge vers $+\infty$. **Il y a convergence exactement pour $0<y<1$.**

## Partie II — A) Nombre de piles et rang du succès

### Q8
#### Solution

**A.1.** $S_n$ est la somme des indicatrices de pile de $n$ jets indépendants. Sa loi est donc **binomiale de paramètres $n$ et $p$** :

$$\mathbb P(S_n=j)=\binom nj p^j x^{n-j}\qquad(0\le j\le n).$$

Par addition des espérances et, par indépendance, des variances,

$$\boxed{\mathbb E(S_n)=np}$$

$$\boxed{\operatorname{Var}(S_n)=npx}$$

### Q9
#### Solution

**A.2.** Pour que le premier pile survienne au jet $t$, il faut $t-1$ faces suivies d’un pile. Ainsi $T_1$ suit la **loi géométrique sur les entiers à partir de $1$** :

$$\mathbb P(T_1=t)=p x^{t-1}\qquad(t\ge1).$$

En posant $k=t-1$, on obtient $\mathbb E(T_1)=p\,s(1)$ et $\mathbb E[T_1(T_1+1)]=2p\,s(2)$. Cette dernière espérance vaut $2/p^2$. En retranchant $\mathbb E(T_1)$ puis $\mathbb E(T_1)^2$, on obtient la variance. Ainsi,

$$\boxed{\mathbb E(T_1)=\frac1p}$$

$$\boxed{\operatorname{Var}(T_1)=\frac{x}{p^2}}$$

### Q10
#### Solution

**A.3.a)** Pour $k\ge0$ et $r\ge1$, le $r$-ième pile survient au jet $k+r$ si et seulement si les $k+r-1$ premiers jets ont donné $r-1$ piles et que le jet suivant donne pile. On convient que $S_0=0$. Les deux conditions sont indépendantes, donc

$$\boxed{\mathbb P(T_r=k+r)=\binom{k+r-1}{r-1}p^r x^k}$$

Aucun entier inférieur à $r$ n’est possible. La somme des probabilités vaut $p^r s(r-1)=1$ d’après la partie I. En particulier, le $r$-ième pile survient presque sûrement.

### Q11
#### Solution

**A.3.b)** Comme $(k+r)\binom{k+r-1}{r-1}=r\binom{k+r}{r}$, la série de l’espérance donne

$$\begin{aligned}
\mathbb E(T_r)&=rp^r s(r)\\
&=\frac rp.
\end{aligned}$$

### Q12
#### Solution

**A.3.c)** En multipliant encore par $k+r+1$, on a

$$(k+r+1)(k+r)\binom{k+r-1}{r-1}=r(r+1)\binom{k+r+1}{r+1}.$$

Il vient $\mathbb E[T_r(T_r+1)]=r(r+1)p^r s(r+1)$, soit

$$\boxed{\mathbb E(T_r^2)+\mathbb E(T_r)=\frac{r(r+1)}{p^2}}$$

En retranchant $r/p$, puis $(r/p)^2$, on trouve

$$\boxed{\operatorname{Var}(T_r)=\frac{rx}{p^2}}$$

## Partie II — B) Arrêt au premier côté obtenu N fois

### Q13
#### Solution

**B.1.** Il faut au moins $N$ jets. Avant l’arrêt, chacun des deux côtés a été obtenu au plus $N-1$ fois, donc il ne peut y avoir plus de $2N-2$ jets sans arrêt. Pour $0\le k<N$, la suite de $k$ faces suivies de $N$ piles réalise un arrêt au jet $N+k$ et a une probabilité positive. Le support est donc

$$\boxed{\{N,N+1,\ldots,2N-1\}}$$

### Q14
#### Solution

**B.2.** Pour $0\le k<N$, il faut exactement $N-1$ piles et $k$ faces parmi les $N+k-1$ premiers jets, puis pile au dernier jet. Aucun arrêt antérieur n’est alors possible. La probabilité de cet arrêt par pile vaut

$$\boxed{\binom{N+k-1}{k}p^N x^k}$$

Pour **$k\ge N$**, elle est **nulle**.

### Q15
#### Solution

**B.3.** L’arrêt par face s’obtient en échangeant $p$ et $x$. Les deux causes d’arrêt sont incompatibles, donc pour $0\le k<N$,

$$\boxed{\mathbb P(Z=N+k)=\binom{N+k-1}{k}\bigl(p^N x^k+x^N p^k\bigr)}$$

La probabilité est nulle en dehors du support trouvé en B.1.

## Partie II — C) Mise d’un franc (feuillet 2/3)

### Q16
#### Solution

**C.1.** Au premier succès, le joueur a payé $T_1$ mises d’un franc et reçu une fois $\lambda$ francs. Ainsi,

$$\boxed{G_1=\lambda-T_1}$$

$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

### Q17
#### Solution

**C.2.** Au $r$-ième succès, il y a $r$ versements de $\lambda$ francs pour $T_r$ mises. D’après A.3.b),

$$\boxed{G_r=r\lambda-T_r}$$

$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q18
#### Solution

**C.3.** Le coefficient de $r$ a le signe de $\lambda p-1$. Par conséquent,

$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
-\infty & \text{si }\lambda p<1,\\
0 & \text{si }\lambda p=1,\\
+\infty & \text{si }\lambda p>1.
\end{cases}$$

## Partie II — C) Mises géométriques (feuillet 3/3)

La mise du jet $j$ est $a^{j-1}$ francs ; elle est débitée dans tous les cas. En cas de pile, la recette est $\lambda a^{j-1}$ francs.

### Q19
#### Solution

**C.1.a)** Lorsque $a=1$, le joueur reçoit $\lambda$ francs au seul succès et mise un franc à chacun des $T_1$ jets. D’où **$G_1=\lambda-T_1$** et **$\mathbb E(G_1)=\lambda-1/p$**.

### Q20
#### Solution

**C.1.b)** Pour $a=1$, le total des recettes au $r$-ième succès est $r\lambda$ et celui des mises est $T_r$. Ainsi **$G_r=r\lambda-T_r$**, d’où **$\mathbb E(G_r)=r(\lambda-1/p)$**.

### Q21
#### Solution

**C.2.a)** Soit $a>1$. Les mises jusqu’au jet $T_1$ forment une somme géométrique et le paiement a lieu à ce dernier jet. Ainsi,

$$\begin{aligned}
G_1&=\lambda a^{T_1-1}-\frac{a^{T_1}-1}{a-1}\\
&=c+b\,a^{T_1},
\end{aligned}$$

où $c=1/(a-1)$ et $b=\lambda/a-c$. Comme $T_1$ prend notamment les valeurs $1$ et $2$ avec probabilité positive, $G_1$ est constant exactement si $b=0$, soit

$$\boxed{a=\frac{\lambda}{\lambda-1}}$$

Dans ce cas **$G_1=c=\lambda-1$**.

Par la loi géométrique, $\mathbb E(a^{T_1})$ est donnée par la série $ap\sum_{k\ge0}(ax)^k$. Elle est finie exactement si $ax<1$. Dans ce domaine, en notant $u=ap/(1-ax)$, on trouve

$$\boxed{\mathbb E(a^{T_1})=u}$$

$$\boxed{\mathbb E(G_1)=c+bu=\frac{\lambda p-1}{1-ax}}$$

Si $ax\ge1$ et $b\ne0$, la valeur absolue de $c+b a^t$ est équivalente à $|b|a^t$ lorsque $t\to\infty$ : $G_1$ n’est pas intégrable. Si $b=0$, son espérance vaut $\lambda-1$, même lorsque $a^{T_1}$ n’est pas intégrable.

### Q22
#### Solution

**C.2.b)** Les paiements ont lieu aux jets $T_1$ et $T_2$ ; les mises sont débitées jusqu’à $T_2$ inclus. D’où

$$\boxed{G_2=c+\frac{\lambda}{a}a^{T_1}+b\,a^{T_2}}$$

Si $ax<1$, la loi de $T_2$ donne $\mathbb E(a^{T_2})=(ap)^2\sum_{k\ge0}(k+1)(ax)^k=u^2$. En prenant l’espérance et en regroupant les termes, on obtient

$$\boxed{\mathbb E(G_2)=(1+u)\frac{\lambda p-1}{1-ax}}$$

Si $ax\ge1$ et $b=0$, le terme positif en $a^{T_1}$ a une espérance infinie. Si $ax\ge1$ et $b\ne0$, conditionnons par $T_1=1$, événement de probabilité $p$. Alors $T_2=1+D$, où $D$ a la loi de $T_1$ par indépendance des jets suivants. Le gain est une constante plus $b a^{1+D}$ et sa valeur absolue a une espérance conditionnelle infinie. Ainsi **$G_2$ est intégrable exactement si $ax<1$**.

### Q23
#### Solution

**C.2.c)** Pour $r\ge1$, le bilan des recettes et mises est

$$G_r=\frac{\lambda}{a}\sum_{j=1}^r a^{T_j}-\frac{a^{T_r}-1}{a-1}.$$

Si $ax<1$, la loi de $T_j$ et la partie I donnent

$$\begin{aligned}
\mathbb E(a^{T_j})&=(ap)^j\sum_{k=0}^{\infty}\binom{k+j-1}{j-1}(ax)^k\\
&=u^j.
\end{aligned}$$

Le gain est alors intégrable. Comme $u-1=(a-1)/(1-ax)$, la sommation géométrique donne

$$\begin{aligned}
\mathbb E(G_r)&=\frac{\lambda}{a}\sum_{j=1}^r u^j-\frac{u^r-1}{a-1}\\
&=\frac{\lambda p-1}{a-1}(u^r-1).
\end{aligned}$$

C’est la formule demandée :

$$\boxed{\mathbb E(G_r)=\frac{1-\lambda(1-x)}{a-1}\left[1-\left(\frac{a(1-x)}{1-ax}\right)^r\right]}$$

Si $ax\ge1$ et $r\ge2$, le coefficient de $a^{T_r}$ dans $G_r$ est $b$. S’il est non nul, sur l’événement où les $r-1$ premiers jets sont des piles, les premiers paiements sont fixés et $T_r=r-1+D$, avec $D$ de loi géométrique de paramètre $p$. Comme en C.2.b), l’espérance de $|G_r|$ diverge déjà sur cet événement. Si $b=0$, il reste $c+(\lambda/a)\sum_{j<r}a^{T_j}$, non intégrable à cause du terme en $a^{T_1}$.

Ainsi, **pour $r\ge2$, la condition est exactement $ax<1$**. Pour $r=1$ s’ajoute le cas constant de C.2.a). Dans ce cas la formule simplifiée donne bien $\lambda-1$ si $ax\ne1$ ; si $ax=1$, la fraction affichée n’est pas définie et il faut utiliser le gain constant.

### Q24
#### Solution

**C.2.d)** Fixons $a>1$ avec $ax<1$. Alors $u-1=(a-1)/(1-ax)>0$, donc $u^r\to+\infty$. Par C.2.c),

$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
-\infty & \text{si }\lambda p<1,\\
0 & \text{si }\lambda p=1,\\
+\infty & \text{si }\lambda p>1.
\end{cases}$$

Si $ax\ge1$, il n’y a pas de suite d’espérances finies pour $r\ge2$.

À $r$ fixé, lorsque $a$ tend vers $1$ par valeurs supérieures, on a $ax<1$ au voisinage de $1$ et $u\to1$. Or

$$\frac{u^r-1}{a-1}=\frac{1+u+\cdots+u^{r-1}}{1-ax}.$$

Ainsi,

$$\boxed{\lim_{a\downarrow1}\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q25
#### Solution

**C.3.a)** Pour $0<a<1$, on a $ax<1$ et $a^{T_j}\le1$. Les espérances existent. Le calcul de C.2.c), qui n’utilise que $ax<1$ et $a\ne1$, reste valable. Cette fois, $u-1=(a-1)/(1-ax)<0$ et $u>0$. On a donc $u^r\to0$, puis

$$\boxed{\lim_{r\to\infty}\mathbb E(G_r)=\frac{\lambda p-1}{1-a}}$$

### Q26
#### Solution

**C.3.b)** Soit $I_k$ l’indicatrice de pile au jet $k$, de loi de Bernoulli de paramètre $p$. La recette est $\lambda a^{k-1}I_k$ et la mise est $a^{k-1}$. Le gain algébrique est donc

$$\boxed{g_k=a^{k-1}(\lambda I_k-1)}$$

### Q27
#### Solution

**C.3.c)** Par linéarité de l’espérance dans $H_m=\sum_{k=1}^m g_k$, chaque mise est affectée du coefficient moyen $\lambda p-1$. On obtient

$$\boxed{\mathbb E(H_m)=(\lambda p-1)\frac{1-a^m}{1-a}}$$

Comme $a^m\to0$,

$$\boxed{\lim_{m\to\infty}\mathbb E(H_m)=\frac{\lambda p-1}{1-a}}$$

## Bilan

Le rang du $r$-ième pile a pour espérance $r/p$ et pour variance $rx/p^2$. Avec des mises géométriques, c’est l’intégrabilité de $a^{T_r}$, contrôlée par $ax<1$, qui permet de sommer les recettes moyennes. Dans ce domaine, le signe du gain espéré est celui de $\lambda p-1$. Pour des mises décroissantes, l’arrêt au $r$-ième succès et l’arrêt après un nombre fixé de jets conduisent à la même limite d’espérance.
