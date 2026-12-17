# HEC Option générale — Mathématiques I 1980 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

L'épreuve construit une formule de quadrature adaptée au poids $1/\sqrt{1-x^2}$. La partie I sélectionne les nœuds par orthogonalité. La partie II impose en chaque nœud la valeur et la pente de la fonction. La partie III exprime le reste d'interpolation, et la dernière partie montre pourquoi seules les valeurs de la fonction figurent dans la quadrature. Les calculs trigonométriques et les questions de dimension fournissent des points d'entrée. Garder du temps pour justifier l'intégration du reste.

## Partie I

Le changement de variable $x=\cos t$ transforme le poids de l'intégrale en une mesure ordinaire sur $[0,\pi]$.

### Question 1

> [!INDICATION]
> Écrire les formules du cosinus double et du cosinus triple.

> [!INDICATION]
> Pour les degrés suivants, exprimer $\cos((k+1)t)$ à l'aide des deux multiples précédents.

#### Solution

Avec $x=\cos t$, les formules trigonométriques donnent **$T_1=x$, $T_2=x^2-1/2$, $T_3=x^3-3x/4$**. Pour $k\geq2$, la relation $\cos((k+1)t)=2\cos t\cos(kt)-\cos((k-1)t)$, divisée par $2^k$, donne $T_{k+1}=xT_k-T_{k-1}/4$. Si $T_k$ est unitaire de degré $k$ et $T_{k-1}$ de degré $k-1$, le terme dominant de la différence est $x^{k+1}$. Par récurrence, **$T_n$ est un polynôme de degré $n$ dont le coefficient dominant vaut 1**.

> [!PIEGE]
> $T_0=1$ a une normalisation particulière. Utiliser la récurrence sous cette forme à partir de $k=2$.

### Question 2

> [!INDICATION]
> Résoudre d'abord l'équation en $t=\arccos x$ sur $[0,\pi]$.

> [!INDICATION]
> Se rappeler dans quel sens varie le cosinus.

#### Solution

Les zéros de $\cos(nt)$ pour $0\leq t\leq\pi$ sont $t_j=(2j-1)\pi/(2n)$, $1\leq j\leq n$. Ils sont intérieurs et strictement croissants. Le cosinus décroît strictement sur cet intervalle, donc

$$\boxed{x_j=\cos\left(\frac{(2j-1)\pi}{2n}\right),\quad 1>x_1>\cdots>x_n>-1.}$$

Ces $n$ racines distinctes épuisent les racines d'un polynôme de degré $n$.

### Question 3.a

> [!INDICATION]
> Contrôler le poids aux deux extrémités avant de changer de variable.

#### Solution

Une fonction continue $f$ sur le segment est bornée en valeur absolue par un nombre $M$. Or la primitive $\arcsin x$ donne $\int_{-1}^1(1-x^2)^{-1/2}\,dx=\pi$ en prenant les limites aux deux extrémités. Par comparaison, **$J(f)$ converge absolument**.

### Question 3.b

> [!INDICATION]
> Effectuer la substitution d'abord entre deux bornes intérieures.

> [!INDICATION]
> Intégrer les cosinus de fréquence entière, en distinguant fréquence nulle et fréquence non nulle.

#### Solution

Avec $x=\cos t$, le sinus est positif sur $]0,\pi[$ et l'inversion des bornes compense le signe de $dx$. Ainsi $J(f)=\int_0^\pi f(\cos t)\,dt$, donc $J(1)=\pi$. Pour $n\geq1$, $\cos^2(nt)=(1+\cos(2nt))/2$, d'où

$$\boxed{J(T_n^2)=\frac{\pi}{2^{2n-1}}.}$$

Pour $m\geq1$ distinct de $n$, $2\cos(nt)\cos(mt)=\cos((n-m)t)+\cos((n+m)t)$, dont les deux intégrales sont nulles sur $[0,\pi]$. Pour $m=0$, il reste un seul cosinus de fréquence $n$. Dans les deux cas, **$J(T_nT_m)=0$**.

### Question 3.c

> [!INDICATION]
> Regarder les degrés, puis décomposer $P$ dans la base ainsi obtenue.

> [!INDICATION]
> Quel terme de cette décomposition a un produit d'intégrale non nulle avec $T_n$ ?

#### Solution

Les polynômes $T_0,\ldots,T_n$, de degrés distincts, sont indépendants. Leur nombre égale la dimension $n+1$ de $\mathbb R_n[X]$, donc ils en constituent une base. Si $P$ est de degré inférieur à $n$, sa décomposition ne contient pas $T_n$, si bien que $J(T_nP)=0$. Si $P$ est de degré $n$ de coefficient dominant $p_n$, alors $P-p_nT_n$ est de degré inférieur à $n$ et

$$\boxed{J(T_nP)=p_n\,\pi/2^{2n-1}.}$$

## Partie II

Les nœuds de cette partie sont des points distincts quelconques du segment. Fixer la valeur et la dérivée d'un polynôme en chacun pose $2n$ conditions linéaires.

### Question 1

> [!INDICATION]
> Dans le produit définissant $L_j$, que se passe-t-il en un nœud différent de $x_j$ ?

#### Solution

Si $i=j$, tous les facteurs valent 1. Si $i\ne j$, le facteur de numérateur $x_i-x_i$ est nul, alors que tous les dénominateurs sont non nuls. Ainsi **$L_j(x_i)=\delta_{ij}$**.

### Question 2.a

> [!INDICATION]
> Vérifier la linéarité d'une coordonnée de chaque type.

#### Solution

Évaluation et dérivation sont linéaires. Pour deux polynômes $P,Q$ et deux réels $u,v$, chaque coordonnée de $F(uP+vQ)$ est la même combinaison des coordonnées correspondantes de $F(P)$ et $F(Q)$. Donc **$F$ est linéaire**.

### Question 2.b

> [!INDICATION]
> Traduire l'annulation simultanée de la valeur et de la pente en multiplicité.

#### Solution

Si $F(P)=0$, chaque $x_i$ est racine au moins double de $P$ lorsque $P\ne0$. Les nœuds étant distincts, $\prod_{i=1}^n(X-x_i)^2$ divise $P$. Ce produit a degré $2n$, tandis que $\deg P\leq2n-1$. Par conséquent **$\ker F=\{0\}$**.

### Question 2.c

> [!INDICATION]
> Comparer les dimensions de l'espace de départ et de celui d'arrivée.

#### Solution

L'application $F$ est injective par la question précédente. Les dimensions valent toutes deux $2n$, donc **$F$ est bijective et constitue un isomorphisme**.

### Question 3

> [!INDICATION]
> Quel vecteur de $\mathbb R^{2n}$ doit avoir le polynôme cherché pour image ?

#### Solution

Le vecteur $(f(x_1),\ldots,f(x_n),f'(x_1),\ldots,f'(x_n))$ possède un unique antécédent par $F$. C'est **l'unique polynôme $\widetilde f$ de degré au plus $2n-1$** ayant les valeurs et les dérivées prescrites.

### Question 4

> [!INDICATION]
> Contrôler le degré, puis évaluer la formule et sa dérivée à chaque nœud.

> [!INDICATION]
> Aux autres nœuds, le carré $L_j^2$ annule aussi sa propre dérivée.

#### Solution

Posons $Q(x)=\sum_j [f(x_j)+(f'(x_j)-2f(x_j)L_j'(x_j))(x-x_j)]L_j(x)^2$. Chaque terme est de degré au plus $2n-1$. En $x_i$, les termes d'indice $j\ne i$ et leurs dérivées s'annulent par le facteur carré. Le terme d'indice $i$ vaut $f(x_i)$ et sa dérivée vaut $f'(x_i)-2f(x_i)L_i'(x_i)+2f(x_i)L_i'(x_i)=f'(x_i)$. L'unicité de II.3 donne

$$\boxed{\widetilde f(x)=\sum_{j=1}^n f(x_j)L_j(x)^2+\sum_{j=1}^n\bigl(f'(x_j)-2f(x_j)L_j'(x_j)\bigr)(x-x_j)L_j(x)^2.}$$

## Partie III

On convertit les zéros imposés à la fonction et à sa dérivée en un zéro d'une dérivée d'ordre élevé.

### Question 1.a

> [!INDICATION]
> Compter les intervalles entre les zéros distincts de $\varphi$.

> [!INDICATION]
> Quels zéros de la dérivée connaît-on déjà aux extrémités de ces intervalles ?

#### Solution

Posons $W(t)=\prod_{j=1}^n(t-x_j)^2$. Pour $x$ distinct des nœuds, $A=f(x)/W(x)$ garantit que $\varphi=f-AW$ s'annule aux $n+1$ points $x,x_1,\ldots,x_n$. En les ordonnant, Rolle fournit un zéro de $\varphi'$ strictement intérieur à chacun des $n$ intervalles successifs. Les $n$ nœuds eux-mêmes sont aussi zéros de $\varphi'$ puisque $f'$ et $W'$ y sont nuls. Les deux ensembles sont disjoints. **On obtient au moins $2n$ zéros distincts de $\varphi'$.**

### Question 1.b

> [!INDICATION]
> Entre deux zéros consécutifs d'une dérivée, quel renseignement a-t-on sur la dérivée suivante ?

#### Solution

Si $\varphi^{(p)}$ possède au moins $k$ zéros distincts, Rolle sur les $k-1$ intervalles intermédiaires fournit au moins $k-1$ zéros distincts de $\varphi^{(p+1)}$ pour $p<2n$. Partant des $2n$ zéros obtenus en 1.a, on a **au moins $2n-p+1$ zéros pour $1\leq p\leq2n$**.

### Question 1.c

> [!INDICATION]
> Dériver $W$ jusqu'à son degré : seul son terme dominant subsiste.

#### Solution

Il existe $c\in I$ tel que $\varphi^{(2n)}(c)=0$. Comme $W$ est unitaire de degré $2n$, $W^{(2n)}=(2n)!$. On a donc $A=f^{(2n)}(c)/(2n)!$, et

$$\boxed{f(x)=W(x)\,\frac{f^{(2n)}(c)}{(2n)!}.}$$

### Question 1.d

> [!INDICATION]
> Évaluer les deux membres directement en un nœud, sans diviser.

#### Solution

Si $x=x_i$, $f(x_i)=W(x_i)=0$. **L'identité vaut pour tout choix de $c\in I$.**

### Question 2

> [!INDICATION]
> Soustraire un polynôme qui reproduit les valeurs et les dérivées données.

#### Solution

La fonction $f-\widetilde f$ et sa dérivée s'annulent à tous les nœuds. En outre, $\widetilde f^{(2n)}=0$ par son degré. En appliquant III.1, y compris aux nœuds, on obtient **pour chaque $x\in I$ un $c\in I$** tel que

$$f(x)=\widetilde f(x)+\prod_{i=1}^n(x-x_i)^2\,\frac{f^{(2n)}(c)}{(2n)!}.$$

## Partie IV

Les nœuds redeviennent les racines de $T_n$. L'orthogonalité obtenue dans la partie I élimine les termes où figuraient les dérivées aux nœuds.

### Question 1

> [!INDICATION]
> Factoriser $T_n$ et reconnaître dans $L_j$ le produit auquel manque un facteur.

> [!INDICATION]
> Séparer le polynôme orthogonal du facteur de degré strictement inférieur à $n$.

#### Solution

Puisque $T_n$ est unitaire à racines simples $x_i$, $(x-x_j)L_j(x)=T_n(x)/T_n'(x_j)$. Par suite

$$J((X-x_j)L_j^2)=\frac{J(T_n L_j)}{T_n'(x_j)}=\boxed{0},$$

car $L_j$ est de degré $n-1$.

### Question 2

> [!INDICATION]
> Commencer par intégrer le polynôme interpolateur.

> [!INDICATION]
> Encadrer le reste par le minimum et le maximum de la dérivée avant d'intégrer.

#### Solution

En intégrant la formule de II.4 et en appliquant IV.1, on trouve $J(\widetilde f)=\sum_j a_j f(x_j)$ avec $a_j=J(L_j^2)$. Soient $m$ et $M$ le minimum et le maximum de $f^{(2n)}$ sur le segment. Ici $W=T_n^2\geq0$. La formule de III.2 donne

$$m\,T_n(x)^2\leq (2n)!\bigl(f(x)-\widetilde f(x)\bigr)\leq M\,T_n(x)^2.$$

Après intégration et division par $J(T_n^2)>0$, le quotient $(2n)!J(f-\widetilde f)/J(T_n^2)$ appartient à $[m,M]$. Par continuité de $f^{(2n)}$, il vaut $f^{(2n)}(d)$ pour un $d\in I$. D'après I.3.b,

$$\boxed{J(f)=\sum_{j=1}^n a_j f(x_j)+\frac{\pi}{2^{2n-1}}\frac{f^{(2n)}(d)}{(2n)!}.}$$

> [!PIEGE]
> Le point $c$ de III.2 dépend de $x$ et son choix peut être irrégulier. Les bornes constantes $m$ et $M$ permettent d'intégrer uniquement des fonctions continues contre le poids.

### Question 3

> [!INDICATION]
> Que devient la dérivée qui intervient dans le reste quand le polynôme est de degré inférieur à $2n$ ?

#### Solution

Si $\deg f\leq2n-1$, alors $f^{(2n)}$ est identiquement nulle. IV.2 devient

$$\boxed{J(f)=\sum_{j=1}^n a_j f(x_j)=\widetilde J(f).}$$

> [!METHODE]
> Pour vérifier le premier degré où l'exactitude peut échouer, tester $f=T_n^2$. Toutes les valeurs aux nœuds sont nulles, tandis que son intégrale est strictement positive.

## Bilan

Les facteurs carrés assurent la reproduction des valeurs et des pentes en chaque nœud. Les racines du polynôme orthogonal font ensuite disparaître les contributions des pentes après intégration. On obtient ainsi, avec $n$ évaluations de $f$, l'intégrale exacte de tout polynôme de degré au plus $2n-1$. Pour retrouver les étapes, traiter le cas $n=1$ : le nœud est 0, l'interpolateur est la tangente en 0 et son terme impair disparaît sous le poids.
