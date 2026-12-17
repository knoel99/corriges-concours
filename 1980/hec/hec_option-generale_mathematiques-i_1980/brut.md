# HEC Option générale — Mathématiques I 1980 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Partie I

### Question 1

Avec $x=\cos t$, les formules trigonométriques donnent **$T_1=x$, $T_2=x^2-1/2$, $T_3=x^3-3x/4$**. Pour $k\geq2$, la relation $\cos((k+1)t)=2\cos t\cos(kt)-\cos((k-1)t)$, divisée par $2^k$, donne $T_{k+1}=xT_k-T_{k-1}/4$. Si $T_k$ est unitaire de degré $k$ et $T_{k-1}$ de degré $k-1$, le terme dominant de la différence est $x^{k+1}$. Par récurrence, **$T_n$ est un polynôme de degré $n$ dont le coefficient dominant vaut 1**.

### Question 2

Les zéros de $\cos(nt)$ pour $0\leq t\leq\pi$ sont $t_j=(2j-1)\pi/(2n)$, $1\leq j\leq n$. Ils sont intérieurs et strictement croissants. Le cosinus décroît strictement sur cet intervalle, donc

$$\boxed{x_j=\cos\left(\frac{(2j-1)\pi}{2n}\right),\quad 1>x_1>\cdots>x_n>-1.}$$

Ces $n$ racines distinctes épuisent les racines d'un polynôme de degré $n$.

### Question 3.a

Une fonction continue $f$ sur le segment est bornée en valeur absolue par un nombre $M$. Or la primitive $\arcsin x$ donne $\int_{-1}^1(1-x^2)^{-1/2}\,dx=\pi$ en prenant les limites aux deux extrémités. Par comparaison, **$J(f)$ converge absolument**.

### Question 3.b

Avec $x=\cos t$, le sinus est positif sur $]0,\pi[$ et l'inversion des bornes compense le signe de $dx$. Ainsi $J(f)=\int_0^\pi f(\cos t)\,dt$, donc $J(1)=\pi$. Pour $n\geq1$, $\cos^2(nt)=(1+\cos(2nt))/2$, d'où

$$\boxed{J(T_n^2)=\frac{\pi}{2^{2n-1}}.}$$

Pour $m\geq1$ distinct de $n$, $2\cos(nt)\cos(mt)=\cos((n-m)t)+\cos((n+m)t)$, dont les deux intégrales sont nulles sur $[0,\pi]$. Pour $m=0$, il reste un seul cosinus de fréquence $n$. Dans les deux cas, **$J(T_nT_m)=0$**.

### Question 3.c

Les polynômes $T_0,\ldots,T_n$, de degrés distincts, sont indépendants. Leur nombre égale la dimension $n+1$ de $\mathbb R_n[X]$, donc ils en constituent une base. Si $P$ est de degré inférieur à $n$, sa décomposition ne contient pas $T_n$, si bien que $J(T_nP)=0$. Si $P$ est de degré $n$ de coefficient dominant $p_n$, alors $P-p_nT_n$ est de degré inférieur à $n$ et

$$\boxed{J(T_nP)=p_n\,\pi/2^{2n-1}.}$$

## Partie II

### Question 1

Si $i=j$, tous les facteurs valent 1. Si $i\ne j$, le facteur de numérateur $x_i-x_i$ est nul, alors que tous les dénominateurs sont non nuls. Ainsi **$L_j(x_i)=\delta_{ij}$**.

### Question 2.a

Évaluation et dérivation sont linéaires. Pour deux polynômes $P,Q$ et deux réels $u,v$, chaque coordonnée de $F(uP+vQ)$ est la même combinaison des coordonnées correspondantes de $F(P)$ et $F(Q)$. Donc **$F$ est linéaire**.

### Question 2.b

Si $F(P)=0$, chaque $x_i$ est racine au moins double de $P$ lorsque $P\ne0$. Les nœuds étant distincts, $\prod_{i=1}^n(X-x_i)^2$ divise $P$. Ce produit a degré $2n$, tandis que $\deg P\leq2n-1$. Par conséquent **$\ker F=\{0\}$**.

### Question 2.c

L'application $F$ est injective par la question précédente. Les dimensions valent toutes deux $2n$, donc **$F$ est bijective et constitue un isomorphisme**.

### Question 3

Le vecteur $(f(x_1),\ldots,f(x_n),f'(x_1),\ldots,f'(x_n))$ possède un unique antécédent par $F$. C'est **l'unique polynôme $\widetilde f$ de degré au plus $2n-1$** ayant les valeurs et les dérivées prescrites.

### Question 4

Posons $Q(x)=\sum_j [f(x_j)+(f'(x_j)-2f(x_j)L_j'(x_j))(x-x_j)]L_j(x)^2$. Chaque terme est de degré au plus $2n-1$. En $x_i$, les termes d'indice $j\ne i$ et leurs dérivées s'annulent par le facteur carré. Le terme d'indice $i$ vaut $f(x_i)$ et sa dérivée vaut $f'(x_i)-2f(x_i)L_i'(x_i)+2f(x_i)L_i'(x_i)=f'(x_i)$. L'unicité de II.3 donne

$$\boxed{\widetilde f(x)=\sum_{j=1}^n f(x_j)L_j(x)^2+\sum_{j=1}^n\bigl(f'(x_j)-2f(x_j)L_j'(x_j)\bigr)(x-x_j)L_j(x)^2.}$$

## Partie III

### Question 1.a

Posons $W(t)=\prod_{j=1}^n(t-x_j)^2$. Pour $x$ distinct des nœuds, $A=f(x)/W(x)$ garantit que $\varphi=f-AW$ s'annule aux $n+1$ points $x,x_1,\ldots,x_n$. En les ordonnant, Rolle fournit un zéro de $\varphi'$ strictement intérieur à chacun des $n$ intervalles successifs. Les $n$ nœuds eux-mêmes sont aussi zéros de $\varphi'$ puisque $f'$ et $W'$ y sont nuls. Les deux ensembles sont disjoints. **On obtient au moins $2n$ zéros distincts de $\varphi'$.**

### Question 1.b

Si $\varphi^{(p)}$ possède au moins $k$ zéros distincts, Rolle sur les $k-1$ intervalles intermédiaires fournit au moins $k-1$ zéros distincts de $\varphi^{(p+1)}$ pour $p<2n$. Partant des $2n$ zéros obtenus en 1.a, on a **au moins $2n-p+1$ zéros pour $1\leq p\leq2n$**.

### Question 1.c

Il existe $c\in I$ tel que $\varphi^{(2n)}(c)=0$. Comme $W$ est unitaire de degré $2n$, $W^{(2n)}=(2n)!$. On a donc $A=f^{(2n)}(c)/(2n)!$, et

$$\boxed{f(x)=W(x)\,\frac{f^{(2n)}(c)}{(2n)!}.}$$

### Question 1.d

Si $x=x_i$, $f(x_i)=W(x_i)=0$. **L'identité vaut pour tout choix de $c\in I$.**

### Question 2

La fonction $f-\widetilde f$ et sa dérivée s'annulent à tous les nœuds. En outre, $\widetilde f^{(2n)}=0$ par son degré. En appliquant III.1, y compris aux nœuds, on obtient **pour chaque $x\in I$ un $c\in I$** tel que

$$f(x)=\widetilde f(x)+\prod_{i=1}^n(x-x_i)^2\,\frac{f^{(2n)}(c)}{(2n)!}.$$

## Partie IV

### Question 1

Puisque $T_n$ est unitaire à racines simples $x_i$, $(x-x_j)L_j(x)=T_n(x)/T_n'(x_j)$. Par suite

$$J((X-x_j)L_j^2)=\frac{J(T_n L_j)}{T_n'(x_j)}=\boxed{0},$$

car $L_j$ est de degré $n-1$.

### Question 2

En intégrant la formule de II.4 et en appliquant IV.1, on trouve $J(\widetilde f)=\sum_j a_j f(x_j)$ avec $a_j=J(L_j^2)$. Soient $m$ et $M$ le minimum et le maximum de $f^{(2n)}$ sur le segment. Ici $W=T_n^2\geq0$. La formule de III.2 donne

$$m\,T_n(x)^2\leq (2n)!\bigl(f(x)-\widetilde f(x)\bigr)\leq M\,T_n(x)^2.$$

Après intégration et division par $J(T_n^2)>0$, le quotient $(2n)!J(f-\widetilde f)/J(T_n^2)$ appartient à $[m,M]$. Par continuité de $f^{(2n)}$, il vaut $f^{(2n)}(d)$ pour un $d\in I$. D'après I.3.b,

$$\boxed{J(f)=\sum_{j=1}^n a_j f(x_j)+\frac{\pi}{2^{2n-1}}\frac{f^{(2n)}(d)}{(2n)!}.}$$

### Question 3

Si $\deg f\leq2n-1$, alors $f^{(2n)}$ est identiquement nulle. IV.2 devient

$$\boxed{J(f)=\sum_{j=1}^n a_j f(x_j)=\widetilde J(f).}$$
