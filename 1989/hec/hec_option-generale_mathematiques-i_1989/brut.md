# HEC Option générale — Mathématiques I 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3d9c063f668b31822ba8801d8a97719ba0b5105#diff-945e2d1f3a75b643d2ba7b08c39f9cd3fb07f45e7af0e6613a2aeb252f8c9b50) |

## Présentation du sujet

Pour $k\ge 1$, on note $S_{2k}(n)=\sum_{p=1}^n p^{-2k}$, $S_{2k}$ la somme de la série et $R_{2k}(n)$ son reste après le terme de rang $n$. Le préliminaire établit la convergence. La partie I calcule $S_2$ à partir d'une somme trigonométrique finie ; la partie II construit les polynômes qui permettent d'étendre ce calcul à tous les $S_{2k}$.

## Préliminaire

### Q1
#### Solution

Posons $F_k(t)=1/((2k-1)t^{2k-1})$ pour $t>0$. Sur $[p,p+1]$, la fonction $-F_k':t\mapsto t^{-2k}$ décroît. L'inégalité des accroissements finis donne donc, puisque l'intervalle est de longueur $1$,

$$\boxed{\frac{1}{(p+1)^{2k}}\le \frac{1}{2k-1}\left(\frac{1}{p^{2k-1}}-\frac{1}{(p+1)^{2k-1}}\right)\le \frac{1}{p^{2k}}.}\tag{0}$$

En sommant l'inégalité de gauche de $p=1$ à $n-1$, on obtient
$$S_{2k}(n)\le 1+F_k(1)-F_k(n).$$
Les sommes partielles sont croissantes et majorées. **La série converge**, avec
$$\boxed{S_{2k}\le 1+\frac{1}{2k-1}.}$$

## Partie I

### Q2
#### Solution

**I.1 (a).** Posons $h(x)=(x^2-x)/2$, de sorte que $f_1(x)=h(x)\cot(\pi x)$, la cotangente étant prise sous la forme $\cos/\sin$. On a $h(1-x)=h(x)$, tandis que $\cot(\pi(1-x))=-\cot(\pi x)$. Ainsi
$$\boxed{f_1(1-x)=-f_1(x).}$$
La courbe admet le point $(1/2,0)$ pour centre de symétrie.

### Q3
#### Solution

**I.1 (b).** Comme $x\cot(\pi x)\to 1/\pi$ en $0$ et $f_1(x)=(x-1)x\cot(\pi x)/2$, la limite en $0$ vaut $-1/(2\pi)$. Par la symétrie précédente, la limite en $1$ est opposée. Les valeurs du prolongement sont donc
$$\boxed{f_1(0)=-\frac{1}{2\pi},\qquad f_1(1)=\frac{1}{2\pi}.}$$

### Q4
#### Solution

**I.1 (c).** Pour $0<x<1$, la dérivation du produit donne
$$\boxed{f_1'(x)=\left(x-\frac12\right)\cot(\pi x)+\frac{\pi x(1-x)}{2\sin^2(\pi x)}.}$$

Au voisinage de $0$, posons $u(x)=x\cot(\pi x)$ et $u(0)=1/\pi$. Les développements de sinus et cosinus donnent $u(x)=1/\pi+O(x^2)$, donc $u'(0)=0$. Pour $x>0$,
$$u'(x)=\frac{\sin(\pi x)\cos(\pi x)-\pi x}{\sin^2(\pi x)}.$$
Le numérateur est $O(x^3)$ et le dénominateur équivaut à $\pi^2x^2$. Ainsi $u'(x)\to 0$ et $u$ est $C^1$ en $0$. Il en est de même de $f_1(x)=(x-1)u(x)/2$. Par symétrie, le prolongement est aussi $C^1$ en $1$. Finalement,
$$\boxed{f_1\in C^1([0,1]),\qquad f_1'(0)=f_1'(1)=\frac{1}{2\pi}.}$$

### Q5
#### Solution

**I.1 (d).** Sur $]0,1/2[$, on a $u>0$ et $u'<0$ car $\sin(2\pi x)<2\pi x$. Il suit de $2f_1'=u+(x-1)u'$ que $f_1'>0$. Or $f_1'(1-x)=f_1'(x)$ et $f_1'(1/2)=\pi/8$. **La courbe est strictement croissante sur $[0,1]$.**

Tableau de tracé :

| $x$ | $0$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
|---|---:|---:|---:|---:|---:|
| $f_1(x)$ | $-1/(2\pi)$ | $-3/32$ | $0$ | $3/32$ | $1/(2\pi)$ |
| Pente de la tangente | $1/(2\pi)$ | $3\pi/16-1/4$ | $\pi/8$ | $3\pi/16-1/4$ | $1/(2\pi)$ |

On trace l'arc croissant des trois premiers points avec les tangentes indiquées, puis son image par la symétrie de centre $(1/2,0)$.

### Q6
#### Solution

**I.2.** Pour $f\in C^1([0,1])$, une intégration par parties donne
$$\int_0^1 f(x)\sin(2\pi nx)\,dx
=\frac{f(0)-f(1)}{2\pi n}+\frac{1}{2\pi n}\int_0^1 f'(x)\cos(2\pi nx)\,dx.$$
En prenant $a=(1+|f(0)-f(1)|+\int_0^1|f'(x)|\,dx)/(2\pi)>0$, on obtient
$$\boxed{\left|\int_0^1 f(x)\sin(2\pi nx)\,dx\right|\le \frac{a}{n}.}$$
**La limite de l'intégrale est nulle.**

### Q7
#### Solution

**I.3.** Soit $\lambda=2\pi p$. Deux intégrations par parties, avec $\sin(0)=\sin(\lambda)=0$, donnent
$$I_p=\frac{[h'(x)\cos(\lambda x)]_0^1}{\lambda^2}
-\frac{1}{\lambda^2}\int_0^1 h''(x)\cos(\lambda x)\,dx.$$
Or $h'(1)-h'(0)=1$, $h''=1$ et l'intégrale du cosinus sur $[0,1]$ est nulle. Ainsi
$$\boxed{I_p=\frac{1}{4\pi^2p^2}.}$$

### Q8
#### Solution

**I.4 (a).** Posons $t=\pi x$. L'identité
$$2\sin t\cos(2pt)=\sin((2p+1)t)-\sin((2p-1)t)$$
se somme de $p=1$ à $n$ : il reste $\sin((2n+1)t)-\sin t$ au second membre. En développant $\sin(2nt+t)$ et en divisant par $\sin t\ne 0$, on obtient
$$\boxed{2\sum_{p=1}^n\cos(2\pi px)=\cot(\pi x)\sin(2\pi nx)+\cos(2\pi nx)-1.}$$

### Q9
#### Solution

**I.4 (b).** On multiplie l'identité précédente par $h(x)/2$ et on intègre. La somme est finie et $h(x)\cot(\pi x)=f_1(x)$ sur $]0,1[$. Il vient
$$\sum_{p=1}^n I_p
=\frac12\int_0^1 f_1(x)\sin(2\pi nx)\,dx
+\frac12\int_0^1 h(x)\cos(2\pi nx)\,dx
-\frac12\int_0^1 h(x)\,dx.$$

### Q10
#### Solution

**I.4 (c).** À gauche, la somme tend vers $S_2/(4\pi^2)$ d'après I.3. À droite, la première intégrale tend vers $0$ par I.2, et la deuxième, égale à $I_n$, tend aussi vers $0$. Comme $\int_0^1 h(x)\,dx=-1/12$, il reste $S_2/(4\pi^2)=1/24$. Ainsi
$$\boxed{S_2=\frac{\pi^2}{6}.}$$

### Q11
#### Solution

**I.5 (a).** Pour calculer $S_2(n)=\sum_{p=1}^n 1/p^2$ :

```python
def s2(n):
    s = 0.0
    for p in range(1, n + 1):
        s += 1 / (p * p)
    return s
```

Valeurs arrondies à $10^{-6}$ :

| $n$ | $S_2(n)$ | $S_2(n)+1/n$ | $\pi^2/6$ |
|---:|---:|---:|---:|
| 10 | 1,549768 | 1,649768 | 1,644934 |
| 100 | 1,634984 | 1,644984 | 1,644934 |
| 1 000 | 1,643935 | 1,644935 | 1,644934 |

La somme partielle approche la valeur exacte par défaut ; l'ajout de $1/n$ donne une valeur par excès, plus proche dans les trois cas.

### Q12
#### Solution

**I.5 (b).** Pour $k=1$, sommons (0) de $p=n$ à $N$, puis faisons tendre $N$ vers l'infini. Le terme central se télescope et donne
$$R_2(n)\le \frac1n\le \frac{1}{n^2}+R_2(n).$$
En utilisant $R_2(n)=\pi^2/6-S_2(n)$, on en déduit
$$\boxed{0\le \frac{\pi^2}{6}-S_2(n)\le \frac1n,}$$
$$\boxed{0\le S_2(n)+\frac1n-\frac{\pi^2}{6}\le \frac1{n^2}.}$$
De plus, la même inégalité au rang $n+1$ donne $1/(n+1)\le R_2(n)$. L'erreur initiale est donc équivalente à $1/n$, alors que l'erreur corrigée est au plus $1/n^2$, soit $10^{-6}$ pour $n=1\,000$.

## Partie II — A) Étude d'une suite de polynômes

### Q13
#### Solution

**II.A.1 (a).** Le coefficient de $r_{n-1}$ dans la relation au rang $n$ est $1/1!=1$. Avec $r_0=1$, la relation équivaut à
$$r_{n-1}=-\sum_{j=0}^{n-2}\frac{r_j}{(n-j)!}\qquad(n\ge 2).$$
Elle définit par récurrence une unique suite, à valeurs rationnelles. Aux rangs $2,3,4,5$, les sommes à opposer sont respectivement $1/2$, $1/6-1/4$, $1/24-1/12+1/24$ et $1/120-1/48+1/72$. Ainsi
$$\boxed{r_1=-\frac12,\qquad r_2=\frac1{12},\qquad r_3=0,\qquad r_4=-\frac1{720}.}$$

### Q14
#### Solution

**II.A.1 (b).** Par définition, $P_0=r_0=1$. La dérivation terme à terme donne, pour $n\ge 1$,
$$P_n'(X)=\sum_{j=0}^{n-1}\frac{r_j}{(n-1-j)!}X^{n-1-j}=P_{n-1}(X).$$
On a $P_n(0)=r_n$. Pour $n\ge 2$, la différence $P_n(1)-P_n(0)$ est la somme de II.A.1 (a), donc est nulle. Les trois propriétés sont vérifiées et les premiers polynômes sont
$$\begin{aligned}
P_1(X)&=X-\frac12,\\
P_2(X)&=\frac{X^2}{2}-\frac X2+\frac1{12},\\
P_3(X)&=\frac{X^3}{6}-\frac{X^2}{4}+\frac X{12},\\
P_4(X)&=\frac{X^4}{24}-\frac{X^3}{12}+\frac{X^2}{24}-\frac1{720}.
\end{aligned}$$

### Q15
#### Solution

**II.A.2 (a).** Si $(Q_n)$ vérifie (1), (2) et (3), alors $Q_n^{(m)}=Q_{n-m}$ pour $0\le m\le n$. En particulier $Q_n^{(n)}=1$ et $Q_n^{(n+1)}=0$. La formule de Taylor exacte en $0$ pour un polynôme, avec le changement d'indice $j=n-m$, donne
$$\boxed{Q_n(X)=\sum_{j=0}^n\frac{Q_j(0)}{(n-j)!}X^{n-j}.}$$

### Q16
#### Solution

**II.A.2 (b).** On a $Q_0(0)=1$. En évaluant la formule précédente en $1$ puis en retranchant $Q_n(0)$, on supprime le terme d'indice $n$. Par (3),
$$\boxed{\sum_{j=0}^{n-1}\frac{Q_j(0)}{(n-j)!}=0\qquad(n\ge 2).}$$

### Q17
#### Solution

**II.A.2 (c).** La récurrence de II.A.1 (a) impose chaque valeur à partir des précédentes, même pour une suite a priori réelle. Ainsi $Q_j(0)=r_j$ pour tout $j$. La formule de II.A.2 (a) devient celle qui définit $P_n$, donc
$$\boxed{Q_n=P_n\qquad(n\ge 0).}$$

### Q18
#### Solution

**II.A.3 (a).** Posons $T_n(X)=(-1)^nP_n(1-X)$. On a $T_0=1$ et $T_n'(X)=(-1)^{n+1}P_{n-1}(1-X)=T_{n-1}(X)$ pour $n\ge 1$. Pour $n\ge 2$, l'égalité des valeurs de $P_n$ en $0$ et en $1$ donne celle des valeurs de $T_n$. L'unicité précédente entraîne
$$\boxed{P_n(X)=(-1)^nP_n(1-X).}$$

### Q19
#### Solution

**II.A.3 (b).** Pour $n=2k+1\ge 3$, on a simultanément $P_n(0)=-P_n(1)$ et $P_n(0)=P_n(1)$. Ainsi **$r_{2k+1}=0$ pour tout $k\ge 1$**. Aux rangs $7$ puis $9$ de la récurrence, il reste
$$\begin{aligned}
r_6&=-\left(\frac1{7!}-\frac1{2\cdot6!}+\frac1{12\cdot5!}-\frac1{720\cdot3!}\right),\\
r_8&=-\left(\frac1{9!}-\frac1{2\cdot8!}+\frac1{12\cdot7!}-\frac1{720\cdot5!}+\frac1{30240\cdot3!}\right).
\end{aligned}$$
Après réduction,
$$\boxed{r_6=\frac1{30240},\qquad r_8=-\frac1{1209600}.}$$

## Partie II — B) Expression de $S_{2k}$

### Q20
#### Solution

**II.B.1 (a).** Soit $k\ge 2$. Posons $H_k=P_{2k}-r_{2k}$. Par II.A.3 (a), $H_k(1-x)=H_k(x)$. La cotangente change de signe, d'où
$$\boxed{f_k(1-x)=-f_k(x).}$$

### Q21
#### Solution

**II.B.1 (b).** On a $H_k(0)=0$ et $H_k'(0)=r_{2k-1}=0$, car $2k-1\ge 3$ est impair. Ainsi $H_k(x)=O(x^2)$ en $0$. Comme $\cot(\pi x)\sim 1/(\pi x)$, on a $f_k(x)=O(x)$. Par symétrie, la limite est également nulle en $1$ :
$$\boxed{f_k(0)=f_k(1)=0}$$
pour le prolongement continu.

### Q22
#### Solution

**II.B.1 (c).** Écrivons $H_k(X)=X^2L_k(X)$, où $L_k$ est un polynôme. Près de $0$, on a $f_k(x)=xL_k(x)u(x)$ avec $u(x)=x\cot(\pi x)$ prolongée en I.1 (c). Ce produit est $C^1$. Le changement $x\mapsto 1-x$ établit la même propriété en $1$, d'où **$f_k\in C^1([0,1])$**. Plus précisément, comme $L_k(0)=P_{2k}''(0)/2$,
$$f_k'(0)=f_k'(1)=\frac{r_{2k-2}}{2\pi}.$$

### Q23
#### Solution

**II.B.2 (a).** Puisque $P_2=h+r_2$ et $\int_0^1\cos(2\pi px)\,dx=0$, la constante $r_2$ ne contribue pas. D'après I.3,
$$\boxed{J_p(1)=I_p=\frac1{(2\pi p)^2}.}$$

### Q24
#### Solution

**II.B.2 (b).** Avec $\lambda=2\pi p$, deux intégrations par parties comme en I.3 donnent
$$J_p(k+1)=\frac{P_{2k+1}(1)-P_{2k+1}(0)}{\lambda^2}-\frac{J_p(k)}{\lambda^2}.$$
Le numérateur du premier terme est nul pour $k\ge 1$. Donc
$$\boxed{J_p(k+1)=-\frac{J_p(k)}{(2\pi p)^2}.}$$
Par récurrence à partir de $J_p(1)$, et puisque soustraire $r_{2k}$ ne change pas l'intégrale contre le cosinus,
$$\boxed{I_p(k)=J_p(k)=\frac{(-1)^{k-1}}{(2\pi p)^{2k}}\qquad(k\ge 1).}$$

### Q25
#### Solution

**II.B.3 (a).** La formule précédente donne
$$\sum_{p=1}^n I_p(k)=\frac{(-1)^{k-1}}{(2\pi)^{2k}}S_{2k}(n).$$
D'autre part, l'identité de I.4 (a), multipliée par $H_k(x)/2$ puis intégrée, donne
$$\sum_{p=1}^n I_p(k)=\frac12\int_0^1 f_k(x)\sin(2\pi nx)\,dx
+\frac12 I_n(k)-\frac12\int_0^1 H_k(x)\,dx.$$
Cela vaut aussi pour $k=1$, avec $H_1=h$. La première intégrale tend vers $0$ par I.2 et $I_n(k)\to 0$ par II.B.2 (b). Enfin,
$$\int_0^1 P_{2k}(x)\,dx=P_{2k+1}(1)-P_{2k+1}(0)=0,$$
donc $\int_0^1 H_k(x)\,dx=-r_{2k}$. En identifiant les limites, on obtient
$$\boxed{S_{2k}=\frac{(-1)^{k-1}}{2}(2\pi)^{2k}r_{2k}.}$$

### Q26
#### Solution

**II.B.3 (b).** En substituant successivement $r_2,r_4,r_6,r_8$ :

| $2k$ | $r_{2k}$ | $S_{2k}$ |
|---:|---:|---:|
| $2$ | $1/12$ | $\pi^2/6$ |
| $4$ | $-1/720$ | $\pi^4/90$ |
| $6$ | $1/30240$ | $\pi^6/945$ |
| $8$ | $-1/1209600$ | $\pi^8/9450$ |

### Q27
#### Solution

**II.B.4.** En sommant (0) de $p=n$ à l'infini par télescopage, on trouve
$$R_{2k}(n)\le F_k(n)\le \frac{1}{n^{2k}}+R_{2k}(n).$$
Ainsi
$$\boxed{0\le S_{2k}(n)+\frac{1}{(2k-1)n^{2k-1}}-S_{2k}\le \frac{1}{n^{2k}}.}$$

Notons $A_{2k}(n)=S_{2k}(n)+F_k(n)$. Pour $n=100$, l'encadrement donne les résultats suivants :

| $2k$ | $A_{2k}(100)$ arrondi à $10^{-9}$ | Majorant de l'erreur avant arrondi | $S_{2k}$ au millionième |
|---:|---:|---:|---:|
| $4$ | 1,082323239 | $10^{-8}$ | **1,082323** |
| $6$ | 1,017343062 | $10^{-12}$ | **1,017343** |
| $8$ | 1,004077356 | $10^{-16}$ | **1,004077** |

Les expressions exactes $\pi^4/90$, $\pi^6/945$ et $\pi^8/9450$ donnent les mêmes arrondis au millionième.

## Bilan

La somme trigonométrique finie ramène $S_{2k}$ au terme constant $r_{2k}$ d'un polynôme déterminé par récurrence. Indépendamment de cette valeur exacte, l'approximation par $S_{2k}(n)+1/((2k-1)n^{2k-1})$ donne un majorant de $S_{2k}$ à $n^{-2k}$ près.
