# X MP — Première composition de mathématiques 1998 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et se déroule sans calculatrice. Elle comporte quinze questions réparties en quatre parties. Les deux premières étudient des séries entières, leur convergence au bord du disque et le développement de Taylor d’une série de fonctions. La troisième porte sur des familles à indices strictement croissants. La dernière exprime des intégrales itérées par les séries obtenues dans la troisième partie.

## Première partie

### Q1

#### Solution

Le rapport des coefficients successifs vaut

$$\frac{(n+1)^{-p}}{n^{-p}}=\left(\frac{n}{n+1}\right)^p$$

Il tend vers $1$. Par la règle de d’Alembert, la série converge absolument pour $|z|<1$ et diverge pour $|z|>1$. Son rayon est donc

$$\boxed{R_p=1}$$

### Q2

#### Solution

La série géométrique donne, pour $|x|<1$,

$$\boxed{L_0(x)=\frac{x}{1-x}}$$

La dérivation terme à terme de $L_1$ dans son intervalle de convergence donne

$$L_1'(x)=\sum_{n=1}^\infty x^{n-1}$$

Cette somme vaut $1/(1-x)$. Comme $L_1(0)=0$, on obtient

$$\boxed{L_1(x)=-\ln(1-x)}$$

### Q3

#### Solution

Pour $p\ge 1$, on dérive la série entière sur $]-1,1[$.

$$L_p'(x)=\sum_{n=1}^\infty \frac{x^{n-1}}{n^{p-1}}$$

Il en résulte

$$\boxed{xL_p'(x)=L_{p-1}(x)}$$

Pour $x\ne0$, on en déduit $L_p'(x)=L_{p-1}(x)/x$. En $0$, le coefficient de degré $1$ donne $\boxed{L_p'(0)=1}$.

### Q4

#### Solution

D’après le critère des séries de Riemann, la somme $\sum_{n=1}^\infty n^{-p}$ est finie si et seulement si $p>1$. Pour les entiers considérés, **la condition est $p\ge2$**.

### Q5

#### Solution

**a)** Par définition, $z^n=A_n(z)-A_{n-1}(z)$. Notons $R_{q,r}(z)=\sum_{n=q}^r z^n/n$. En substituant la différence dans cette somme et en décalant l’indice de la seconde contribution, on trouve

$$R_{q,r}(z)=-\frac{A_{q-1}(z)}q+\sum_{n=q}^{r-1}\left(\frac1n-\frac1{n+1}\right)A_n(z)+\frac{A_r(z)}r$$

On peut donc choisir $u_{q-1}=-1/q$ et $u_r=1/r$. Pour $q\le n<r$, on prend $u_n=1/n-1/(n+1)$. Ce choix convient aussi pour $q=r$, où la somme intermédiaire est vide.

**b)** Pour $|z|\le1$ et $z\ne1$, la somme géométrique donne

$$A_n(z)=\frac{z(1-z^n)}{1-z}$$

En particulier $|A_n(z)|\le2/|1-z|$. L’identité du a) reste valable sur le disque fermé. Les différences $1/n-1/(n+1)$ sont positives. Leur somme de $q$ à $r-1$ vaut $1/q-1/r$. Ainsi

$$|R_{q,r}(z)|\le\frac{4}{q|1-z|}$$

Le critère de Cauchy donne **la convergence pour tout $z$ du disque fermé privé de $1$ et la convergence uniforme sur toute partie de ce disque à distance strictement positive de $1$**. Cela inclut tout disque fermé de centre $0$ et de rayon inférieur à $1$, ainsi que tout arc fermé du cercle unité évitant $1$.

## Deuxième partie

### Q6

#### Solution

Par définition, $n^{-z}=\exp(-z\ln n)$, avec le logarithme réel de l’entier positif $n$. On a

$$|n^{-z}|=n^{-\operatorname{Re}z}$$

D’après le critère de Riemann, **la série converge absolument si et seulement si $\operatorname{Re}z>1$**.

### Q7

#### Solution

Posons $g_n(x)=n^{-x}$. Pour tout entier $k\ge0$,

$$g_n^{(k)}(x)=\frac{(-\ln n)^k}{n^x}$$

Au rang $k=0$, la puissance de degré zéro vaut $1$, y compris pour $n=1$.

Fixons $a>1$ et posons $\eta=(a-1)/2$. Pour $x\ge a$, l’inégalité $u^k/k!\le e^u$ appliquée à $u=\eta\ln n$ donne

$$|g_n^{(k)}(x)|\le \frac{k!}{\eta^k\,n^{(a+1)/2}}$$

L’exposant $(a+1)/2$ est strictement supérieur à $1$. Les séries de fonctions et de toutes leurs dérivées convergent donc normalement sur $[a,+\infty[$. Le théorème de dérivation terme à terme, appliqué sur les segments de $]1,+\infty[$, montre que $f$ est de classe $C^\infty$ avec

$$\boxed{f^{(k)}(x)=\sum_{n=1}^\infty \frac{(-\ln n)^k}{n^x}}$$

### Q8

#### Solution

**a)** On a $u_{n,k}=(-h\ln n)^k/(k!n^x)$. Pour $n$ fixé, la série exponentielle donne

$$\sum_{k=0}^\infty |u_{n,k}|=n^{-(x-|h|)}$$

La famille des valeurs absolues est positive. Sa somme est finie exactement quand la somme de ces lignes est finie. Le critère de Riemann donne donc **la sommabilité si et seulement si $|h|<x-1$**.

**b)** Supposons $|h|<x-1$. Par Q7, la somme en $n$ de la colonne d’indice $k$ est $f^{(k)}(x)h^k/k!$. La sommabilité du a) garantit la convergence absolue de la série de ces sommes. Le rayon de Taylor est donc au moins $x-1$. En sommant d’abord en $k$, on obtient

$$\sum_{k=0}^\infty u_{n,k}=\frac{e^{-h\ln n}}{n^x}$$

Comme $x+h>1$, la somme en $n$ de cette expression est $f(x+h)$. Ainsi

$$\boxed{\sum_{k=0}^\infty\frac{f^{(k)}(x)}{k!}\,h^k=f(x+h)}$$

## Troisième partie

### Q9

#### Solution

On note $I$ l’ensemble des tuples d’entiers strictement positifs $n_1<\cdots<n_k$.

À dernier indice $n_k=n$ fixé, il y a $\binom{n-1}{k-1}$ choix des indices précédents. Chaque dénominateur $n_1^{p_1}\cdots n_k^{p_k}$ est au moins égal à $1$. Par conséquent

$$\sum_{(n_1,\ldots,n_k)\in I}\left|\frac{z^{n_k}}{n_1^{p_1}\cdots n_k^{p_k}}\right|\le\sum_{n=k}^\infty n^{k-1}|z|^n$$

La majorante converge pour $|z|<1$. La famille est donc sommable et le regroupement selon $n_k$ donne

$$\boxed{L_{p_1,\ldots,p_k}(z)=\sum_{n=k}^\infty a_n z^n}$$

Pour $n\ge k$, le coefficient vaut

$$\boxed{a_n=\frac1{n^{p_k}}\sum_{0<n_1<\cdots<n_{k-1}<n}\prod_{j=1}^{k-1}\frac1{n_j^{p_j}}}$$

Pour $n<k$, le coefficient est nul. Si $k=1$, la somme intérieure comporte le seul tuple vide, de produit $1$.

### Q10

#### Solution

Pour chaque $n\ge k$, le tuple $(1,2,\ldots,k-1,n)$ est admissible. Sa contribution donne

$$a_n\ge \frac1{n^{p_k}}\prod_{j=1}^{k-1}\frac1{j^{p_j}}$$

Pour $|z|>1$, cette borne multipliée par $|z|^n$ tend vers $+\infty$. Le terme général $a_nz^n$ ne tend donc pas vers $0$. Avec Q9, cela donne **un rayon de convergence égal à $1$**.

### Q11

#### Solution

**a)** La fonction $t\mapsto t^{-p}$ est décroissante. Son intégrale sur $[n,n+1]$ vaut au plus $n^{-p}$. Sur $[n-1,n]$, elle vaut au moins $n^{-p}$.

Pour $p\ge2$ et $m\ge1$, la sommation puis le calcul des intégrales donnent les deux bornes demandées.

$$\frac1{(p-1)(m+1)^{p-1}}\le\sum_{n=m+1}^\infty\frac1{n^p}$$

$$\sum_{n=m+1}^\infty\frac1{n^p}\le\frac1{(p-1)m^{p-1}}$$

**b)** La condition de convergence est que, pour chaque $j$ de $1$ à $k$,

$$\boxed{\sum_{i=k-j+1}^{k} p_i>j}$$

Pour $k=1$, c’est Q4. Supposons $k\ge2$ et le critère établi au rang $k-1$.

Si $p_k\le1$, on fixe un tuple admissible des $k-1$ premiers indices. La somme en $n_k>n_{k-1}$ diverge, ce qui entraîne la divergence de la somme totale de termes positifs. La condition échoue alors pour $j=1$.

Supposons $p_k\ge2$. Le a) encadre le reste $\sum_{n>m}n^{-p_k}$. Comme $m+1\le2m$, on obtient deux bornes qui sont des multiples strictement positifs de $m^{1-p_k}$, avec des constantes indépendantes de $m$.

En sommant d’abord en $n_k$, on ramène donc la convergence à celle de la somme au rang $k-1$ pour les exposants $(p_1,\ldots,p_{k-2},p_{k-1}+p_k-1)$. Pour $1\le j\le k-1$, notons $S_j'$ la somme des $j$ derniers exposants de cette liste.

$$S_j'=\sum_{i=k-j}^{k}p_i-1$$

L’hypothèse de récurrence demande que cette expression dépasse $j$. Ce sont exactement les conditions de longueurs $2$ à $k$ pour la liste initiale. Celle de longueur $1$ est satisfaite par $p_k\ge2$. Cela achève la récurrence.

### Q12

#### Solution

**Oui.** Notons $H_m=\sum_{j=1}^m1/j$ avec $H_0=0$. Par Q9, le coefficient de $z^n$ dans $L_{1,1}(z)$ est

$$a_n=\frac{H_{n-1}}n$$

L’inégalité $H_m\le1+\ln m$ pour $m\ge1$, obtenue par comparaison intégrale, donne $a_n\to0$. Pour $n\ge2$, on a

$$a_n-a_{n+1}=\frac{H_{n-1}-1}{n(n+1)}$$

La différence est positive ou nulle. Pour $r\ge q\ge2$, posons $R_{q,r}(z)=\sum_{n=q}^{r}a_nz^n$. On applique la transformation de Q5 avec ces coefficients.

$$R_{q,r}(z)=-a_qA_{q-1}(z)+\sum_{n=q}^{r-1}(a_n-a_{n+1})A_n(z)+a_r A_r(z)$$

La somme des différences vaut $a_q-a_r$, d’où, pour $|z|\le1$ et $z\ne1$,

$$|R_{q,r}(z)|\le\frac{4a_q}{|1-z|}$$

**La série entière regroupée converge sur le disque fermé privé de $1$ et uniformément sur toute partie à distance strictement positive de $1$.**

À partir du rang $2$, on a $a_n\ge1/n$. La série diverge donc en $1$ et converge conditionnellement aux autres points du cercle unité. Sur tout le cercle, la somme des valeurs absolues de la famille à deux indices vaut $\sum_{n=2}^\infty a_n$ et diverge.

## Quatrième partie

### Q13

#### Solution

Pour une fonction $g$ continue sur $[0,1]$, introduisons, sur $0<x<1$,

$$K_g(x)=\frac1x\int_0^x\frac{g(y)}{y-1}\,dy$$

En $0$, la moyenne intégrale tend vers $-g(0)$, qui définit le prolongement continu. En posant $M=\sup_{[0,1]}|g|$, on a

$$|K_g(x)|\le M\frac{-\ln(1-x)}x$$

Pour $x\ge1/2$, le membre de droite est majoré par $2M[-\ln(1-x)]$, intégrable au voisinage de $1$. Ainsi, la fonction

$$T(g)(t)=\int_0^t K_g(x)\,dx$$

est définie et continue sur $[0,1]$, avec une intégrale extérieure absolument convergente en $t=1$. L’intégrale intérieure est évaluée seulement pour $x<1$.

Pour Q13, on prend $g=1$. Le calcul de l’intégrale intérieure et Q2 donnent

$$K_1(x)=\frac{\ln(1-x)}x$$

Par Q3, cette expression vaut $-L_2'(x)$ sur $]0,1[$. Comme $L_2(0)=0$, l’intégration donne $\Phi_1(t)=-L_2(t)$ pour $0\le t<1$.

La série de $L_2$ converge normalement sur $[0,1]$ par Q4. Par continuité, on obtient sur tout $[0,1]$

$$\boxed{\Phi_1(t)=-L_2(t)}$$

### Q14

#### Solution

La fonction $\Phi_1$ est continue sur $[0,1]$. D’après Q13, $K_{\Phi_1}$ est intégrable sur $[0,t]$ pour chaque $t\in[0,1]$. On a donc $\Phi_2=T(\Phi_1)$.

Pour le calcul, considérons une fonction $g$ continue sur $[0,1]$. On suppose qu’elle admet sur $[0,1[$ un développement $g(y)=\sum_{j=0}^\infty c_j y^j$ de rayon au moins $1$. Pour $n\ge1$, posons

$$C_n=\sum_{j=0}^{n-1}c_j$$

En multipliant par la série géométrique, on obtient

$$\frac{g(y)}{y-1}=-\sum_{n=1}^\infty C_n y^{n-1}$$

Pour tout $0<t<1$, le produit des séries et les deux intégrations terme à terme se justifient par convergence normale sur $[0,t]$. Après la première intégration, la division par $x$ redonne une série entière de rayon au moins $1$, avec le prolongement en $0$ de Q13. On a donc, pour $0\le t<1$,

$$T(g)(t)=-\sum_{n=1}^\infty C_n\frac{t^n}{n^2}$$

Pour $g=\Phi_1$, le terme constant est nul. On a $c_j=-1/j^2$ pour $j\ge1$. Il vient

$$\Phi_2(t)=\sum_{0<j<n}\frac{t^n}{j^2n^2}$$

C’est la série $L_{2,2}(t)$. La convergence en $1$ de la somme de ses coefficients découle de Q11. La série converge donc normalement sur $[0,1]$. Par continuité de $\Phi_2$ et de cette somme, on a sur $[0,1]$

$$\boxed{\Phi_2(t)=L_{2,2}(t)}$$

### Q15

#### Solution

La récurrence s’écrit $\Phi_{k+1}=T(\Phi_k)$. D’après Q13 et la continuité de $\Phi_1$, elle définit des fonctions continues sur $[0,1]$ à tous les rangs.

Montrons par récurrence que, pour chaque $k\ge1$,

$$\boxed{\Phi_k(t)=(-1)^k L_{\underbrace{2,\ldots,2}_{k\text{ indices}}}(t)}$$

Le rang $1$ est Q13. Supposons la formule vraie au rang $k$. D’après Q9, le coefficient $c_j$ de $\Phi_k$ se calcule à partir des tuples dont le dernier indice vaut $j$. Il est égal à la somme de leurs poids multipliée par $(-1)^k$. Par conséquent

$$C_n=(-1)^k\sum_{0<n_1<\cdots<n_k<n}\prod_{i=1}^{k}\frac1{n_i^2}$$

La formule de Q14 ajoute le facteur $-t^n/n^2$. On retrouve donc $(-1)^{k+1}L_{2,\ldots,2}(t)$ avec $k+1$ indices, pour $0\le t<1$.

Comme tous les exposants valent $2$, Q11 donne la convergence normale sur $[0,1]$ par sommabilité des coefficients. La continuité prolonge l’identité à $t=1$.

## Bilan

La transformation d’Abel contrôle les restes au voisinage du cercle unité lorsque les sommes géométriques partielles sont bornées uniformément. Pour les sommes à indices croissants, le dernier indice organise les coefficients et la comparaison intégrale transforme la convergence en conditions sur les sommes des derniers exposants. Dans les intégrales itérées, le développement géométrique introduit un nouvel indice et les deux intégrations lui donnent l’exposant $2$.
