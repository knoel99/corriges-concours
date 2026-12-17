# X MP — Deuxième composition de mathématiques 1998 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures, sans calculatrice, étudie les sous-corps de $\mathbb C$ engendrés par un élément algébrique. La première partie construit le polynôme minimal. La deuxième détermine les morphismes de ces corps dans $\mathbb C$ et étudie leurs générateurs. La troisième relie les morphismes à la trace des endomorphismes de multiplication, puis utilise cette trace pour calculer un discriminant.

## Première partie

### Q1

#### Solution

**a)** Si $K[\alpha]$ est de dimension finie $n$, la famille $(1,\alpha,\ldots,\alpha^n)$ est liée. Une relation non triviale entre ces puissances fournit un polynôme non nul dans $I_K(\alpha)$.

Réciproquement, soit $H$ un polynôme non nul de $I_K(\alpha)$, de degré $h$. Comme aucune constante non nulle ne s'annule en $\alpha$, on a $h\geq 1$. Pour tout $F\in K[X]$, la division euclidienne par $H$ donne un reste $R$. En évaluant, on obtient $F(\alpha)=R(\alpha)$, avec $\deg R<h$. Or $K[\alpha]$ est l'ensemble des $F(\alpha)$ pour $F\in K[X]$. Il est donc engendré sur $K$ par $(1,\alpha,\ldots,\alpha^{h-1})$.

**Ainsi $K[\alpha]$ est de dimension finie si et seulement si $I_K(\alpha)$ contient un polynôme non nul.**

**b)** Prenons un polynôme $P$ unitaire de degré minimal parmi les éléments non nuls de $I_K(\alpha)$. Pour $F\in I_K(\alpha)$, le reste de sa division par $P$ appartient à $I_K(\alpha)$. S'il était non nul, son degré serait inférieur à celui de $P$, ce qui contredirait la minimalité. Réciproquement, tout multiple de $P$ s'annule en $\alpha$. Ainsi

$$
\boxed{I_K(\alpha)=P K[X]}.
$$

Si $P$ était le produit de deux polynômes de degrés strictement positifs, l'un des facteurs s'annulerait en $\alpha$. Son degré serait strictement inférieur à celui de $P$, ce qui est impossible. Ainsi $P$ est irréductible. Tout autre polynôme unitaire irréductible divisant tous les éléments de $I_K(\alpha)$ divise $P$ et lui est donc égal. **Ce polynôme est $P_K(\alpha)$.**

**c)** Posons $m=\deg P_K(\alpha)$. La division euclidienne par $P_K(\alpha)$ montre que $(1,\alpha,\ldots,\alpha^{m-1})$ engendre $K[\alpha]$. Cette famille est libre, car une relation non triviale donnerait un élément non nul de $I_K(\alpha)$ de degré inférieur à $m$. Par conséquent

$$
\boxed{\dim_K(K[\alpha])=\deg P_K(\alpha)}.
$$

**d)** L'ensemble $K[\alpha]$ est un sous-anneau de $\mathbb C$, car les sommes, les opposés et les produits de valeurs de polynômes en $\alpha$ sont encore de telles valeurs.

Pour $u\in K[\alpha]$ non nul, la multiplication par $u$ est un endomorphisme linéaire injectif de cet espace. Elle est surjective par finitude de la dimension. En particulier, $1$ a un antécédent, qui est l'inverse de $u$. **Ainsi $K[\alpha]$ est un corps.**

### Q2

#### Solution

**a)** Pour $\alpha=\sqrt{2}$, le polynôme $X^2-2$ annule $\alpha$. Supposons $\sqrt{2}=p/q$ avec des entiers premiers entre eux. L'égalité $p^2=2q^2$ entraîne que $p$ est pair, puis que $q$ l'est aussi. Ainsi $\alpha$ est irrationnel et son polynôme minimal ne peut être de degré un. On obtient

$$
\boxed{P_{\mathbb Q}(\sqrt{2})=X^2-2}.
$$

**b)** Posons $\alpha=\sqrt{(1+\sqrt{5})/2}$ et $t=\alpha^2$. On a $t^2-t-1=0$, de sorte que $X^4-X^2-1$ annule $\alpha$. L'irrationalité de $\sqrt{5}$ se prouve comme en a), avec le nombre premier $5$ à la place de $2$. Ainsi $t$ est irrationnel.

Par Q1, $(1,\sqrt{5})$ est une base du corps réel $F=\mathbb Q[\sqrt{5}]$. La conjugaison qui envoie $a+b\sqrt{5}$ sur $a-b\sqrt{5}$ est un automorphisme d'après la règle de multiplication dans cette base. Elle envoie $t$ sur le réel négatif $(1-\sqrt{5})/2$. Si $\alpha$ appartenait à $F$, ce réel serait le carré de son conjugué, qui serait lui-même réel. Ainsi $\alpha\notin F$.

Tout polynôme rationnel de degré inférieur à quatre s'écrit $U(X^2)+XV(X^2)$, avec $U$ et $V$ de degré au plus un. S'il annule $\alpha$, alors $U(t)+\alpha V(t)=0$. Si $V(t)$ était non nul, on pourrait exprimer $\alpha$ comme quotient d'éléments de $F$. Donc $V(t)=0$, puis $U(t)=0$. Comme $t$ est irrationnel, $U$ et $V$ sont nuls. Le polynôme annulateur unitaire de degré quatre est donc le polynôme minimal.

$$
\boxed{P_{\mathbb Q}\!\left(\sqrt{\frac{1+\sqrt{5}}{2}}\right)=X^4-X^2-1}.
$$

## Deuxième partie

### Q3

#### Solution

Comme $K\subset\mathbb C$, la dérivée $P'$ d'un polynôme irréductible $P$ de degré positif est non nulle et de degré strictement inférieur. Par irréductibilité, $P$ et $P'$ sont premiers entre eux dans $K[X]$. L'identité de Bézout donne $U,V\in K[X]$ tels que

$$
UP+VP'=1.
$$

Un zéro multiple de $P$ dans $\mathbb C$ annulerait aussi $P'$ et contredirait cette identité. **Tous les zéros de $P$ sont simples.**

### Q4

#### Solution

**a)** Par Q1 et Q3, les $n$ racines complexes $\lambda_1,\ldots,\lambda_n$ de $P_K(\alpha)$ sont distinctes. Pour chaque $i$, posons

$$
\boxed{\sigma_i(F(\alpha))=F(\lambda_i)}.
$$

Si $F(\alpha)=G(\alpha)$, alors $F-G$ est un multiple du polynôme minimal et s'annule en $\lambda_i$. L'application est donc bien définie. Les propriétés de l'évaluation montrent qu'elle préserve les sommes, les produits et l'unité, et fixe $K$. Elle envoie $\alpha$ sur $\lambda_i$.

Réciproquement, l'image du générateur détermine celle de tout élément, car le morphisme fixe $K$. Ainsi la règle d'évaluation ci-dessus est imposée et **le morphisme $\sigma_i$ est unique**.

**b)** Soit $\sigma$ un morphisme de $K$-algèbres du corps engendré dans $\mathbb C$. Il conserve les relations polynomiales à coefficients dans $K$. Ainsi $\sigma(\alpha)$ est une racine de $P_K(\alpha)$. Il existe donc un $i$ tel que $\sigma(\alpha)=\lambda_i$, et l'unicité dans a) donne $\sigma=\sigma_i$. **La liste est exhaustive.**

### Q5

#### Solution

L'inclusion $K[\beta]\subseteq K[\alpha]$ implique que $\beta$ est $K$-algébrique. Pour $\beta=0$, les conclusions de Q1 valent avec le polynôme minimal $X$ et le corps engendré $K$.

Chaque image $\sigma_i(\beta)$ est une racine de $P_K(\beta)$, car le morphisme fixe les coefficients. Les $n$ images étant distinctes, on a $\deg P_K(\beta)\geq n$. Par Q1c, $\dim_K K[\beta]\geq n$. Comme $K[\beta]$ est un sous-espace de $K[\alpha]$ et que ce dernier est de dimension $n$, on conclut

$$
\boxed{K[\beta]=K[\alpha]}.
$$

### Q6

#### Solution

Pour $i<j$, définissons $E_{i,j}$ comme dans l'indication de l'énoncé. Une collision des deux images de $\alpha+x\beta$ équivaut à

$$
(\lambda_i-\lambda_j)+x\bigl(\sigma_i(\beta)-\sigma_j(\beta)\bigr)=0.
$$

Le terme constant est non nul. Ainsi $E_{i,j}$ est vide ou réduit à un élément, et leur réunion $E$ est finie. Le translaté $1+E$ est aussi fini. Comme $K$ contient $\mathbb Q$, il est infini. Prenons $x\in K$ hors de $E\cup(1+E)$. Posons

$$
\beta_1=\alpha+x\beta.
$$

$$
\beta_2=-\bigl(\alpha+(x-1)\beta\bigr).
$$

Les images de $\beta_1$ sont deux à deux distinctes puisque $x\notin E$. Celles de $\beta_2$ le sont également puisque $x-1\notin E$ et que la multiplication par $-1$ conserve la distinction des images. Par Q5, **chacun des deux éléments engendre $K[\alpha]$ sur $K$**. Leur somme est bien $\beta$.

## Troisième partie

### Q7

#### Solution

Posons $E=\mathbb Q[\alpha]$. Comme $E$ est un sous-espace de $K$, il est de dimension finie sur $\mathbb Q$. Si $\alpha\ne 0$, Q1 donne l'algébricité et montre que $(1,\alpha,\ldots,\alpha^{m-1})$ est une base de $E$ sur les rationnels. Pour $\alpha=0$, la base se réduit à $(1)$ et le polynôme minimal est $X$. Dans les deux cas, $E$ est un corps. Enfin, une famille de $K$ génératrice sur $\mathbb Q$ est aussi génératrice sur $E$, ce qui donne la dimension finie sur le corps intermédiaire.

Tout élément de $K$ s'écrit de façon unique $\sum_{r=1}^d u_r e_r$ avec $u_r\in E$. Chaque $u_r$ se décompose de façon unique sur la base des puissances de $\alpha$. On obtient donc une décomposition unique à coefficients rationnels dans la famille des $\alpha^p e_r$ demandée. **Cette famille est une $\mathbb Q$-base de $K$.** En particulier,

$$
\boxed{n=md}.
$$

### Q8

#### Solution

**a)** Soit $T$ la multiplication par $\alpha$ sur $E=\mathbb Q[\alpha]$. Notons $\chi_T$ son polynôme caractéristique. Pour tout $F\in\mathbb Q[X]$, $F(T)$ agit par multiplication par $F(\alpha)$. Ainsi le théorème de Cayley–Hamilton, appliqué au vecteur $1$, donne $\chi_T(\alpha)=0$. Le polynôme $P_{\mathbb Q}(\alpha)$ divise $\chi_T$ et les deux sont unitaires de degré $m$ d'après Q1c. Ils sont donc égaux.

Dans la base construite en Q7, la matrice de $M_\alpha$ est diagonale par blocs. En effet, chaque sous-espace $E e_r$ est stable par $M_\alpha$. L'identification $u\mapsto u e_r$ transporte $T$ sur cette restriction. Les $d$ blocs représentent donc tous $T$ dans la base des puissances. Par produit des déterminants des blocs,

$$
\boxed{\Delta_\alpha=\bigl(P_{\mathbb Q}(\alpha)\bigr)^d}.
$$

**b)** Si $n=1$, on a $K=\mathbb Q$. La trace de $M_\alpha$ vaut $\alpha$ et l'unique morphisme est l'inclusion dans $\mathbb C$.

Supposons $n>1$ et prenons un générateur $\gamma$ de $K$ sur les rationnels. Il est non nul et Q8a donne $\Delta_\gamma=P_{\mathbb Q}(\gamma)$. Ses $n$ racines sont les $\sigma_i(\gamma)$ d'après Q4. En comparant le coefficient de $X^{n-1}$ dans le polynôme caractéristique et dans le produit des facteurs linéaires, on obtient $\operatorname{Tr}(M_\gamma)=\sum_{i=1}^n\sigma_i(\gamma)$.

Pour $\alpha$ quelconque, appliquons Q6 à l'extension $\mathbb Q[\theta]$ de $\mathbb Q$. On peut écrire $\alpha=\gamma_1+\gamma_2$ avec $\gamma_1$ et $\gamma_2$ générateurs. Comme $\alpha\mapsto M_\alpha$, la trace et les $\sigma_i$ sont additives, l'égalité s'étend à tout $\alpha\in K$.

$$
\boxed{\operatorname{Tr}(M_\alpha)=\sum_{i=1}^n \sigma_i(\alpha)}.
$$

### Q9

#### Solution

Écrivons la définition du discriminant du $n$-uplet et posons $S=(\sigma_i(\alpha_j))_{1\leq i,j\leq n}$, où l'indice de ligne est celui du morphisme.

$$
D(\alpha_1,\ldots,\alpha_n)=\det\Bigl(\bigl(\operatorname{Tr}(M_{\alpha_i\alpha_j})\bigr)_{i,j\in\{1,\ldots,n\}}\Bigr).
$$

Par Q8b et la multiplicativité des $\sigma_i$, on a

$$
\operatorname{Tr}(M_{\alpha_i\alpha_j})=\sum_{k=1}^n \sigma_k(\alpha_i)\sigma_k(\alpha_j).
$$

La matrice dont le déterminant définit $D(\alpha_1,\ldots,\alpha_n)$ est donc $S^{\mathsf T}S$. Comme la transposition conserve le déterminant,

$$
\boxed{D(\alpha_1,\ldots,\alpha_n)=(\det S)^2}.
$$

### Q10

#### Solution

Avec $S$ comme en Q9, notons $S_\beta=(\sigma_i(\beta_j))_{1\leq i,j\leq n}$. Les coefficients de $A$ étant rationnels, on a

$$
\sigma_i(\beta_j)=\sum_{p=1}^n A_{j,p}\sigma_i(\alpha_p).
$$

Autrement dit, $S_\beta=S A^{\mathsf T}$. En prenant les déterminants et en appliquant Q9 aux deux familles, on obtient

$$
\boxed{D(\beta_1,\ldots,\beta_n)=(\det A)^2D(\alpha_1,\ldots,\alpha_n)}.
$$

### Q11

#### Solution

Posons $\lambda_i=\sigma_i(\theta)$ pour $1\leq i\leq n$. Pour la famille des puissances de $\theta$, la matrice $S$ de Q9 est $(\lambda_i^{\,j-1})_{1\leq i,j\leq n}$. Le déterminant de Vandermonde vaut

$$
\det S=\prod_{i<j}(\lambda_j-\lambda_i).
$$

Pour chaque paire $i<j$, le produit ordonné sur les indices distincts contient les deux facteurs $\lambda_i-\lambda_j$ et $\lambda_j-\lambda_i$. Leur produit vaut $-(\lambda_j-\lambda_i)^2$. Il y a $n(n-1)/2$ paires, donc Q9 donne

$$
\boxed{D(1,\theta,\ldots,\theta^{n-1})=(-1)^{n(n-1)/2}\prod_{i\ne j}\bigl(\sigma_i(\theta)-\sigma_j(\theta)\bigr)}.
$$

### Q12

#### Solution

Écrivons les coordonnées de chaque $\alpha_i$ sur la base $(1,\theta,\ldots,\theta^{n-1})$. Notons $A$ la matrice dont ce sont les lignes. Le $n$-uplet est une $\mathbb Q$-base si et seulement si $\det A\ne 0$. Or, par Q10,

$$
D(\alpha_1,\ldots,\alpha_n)=(\det A)^2D(1,\theta,\ldots,\theta^{n-1}).
$$

Le second facteur est non nul par Q11, puisque les $\sigma_i(\theta)$ sont distincts. **Le $n$-uplet forme une $\mathbb Q$-base si et seulement si $D(\alpha_1,\ldots,\alpha_n)\ne 0$.**

### Q13

#### Solution

**a)** Soit $f(x)=x^3-x-1$. Sa dérivée $3x^2-1$ est positive pour $|x|>1/\sqrt 3$ et négative pour $|x|<1/\sqrt 3$. Sur $]-\infty,1/\sqrt 3]$, la fonction est donc majorée par son maximum en $-1/\sqrt 3$.

$$
f(-1/\sqrt 3)=\frac{2}{3\sqrt 3}-1.
$$

Ce maximum est strictement négatif. Sur $[1/\sqrt 3,+\infty[$, la fonction est strictement croissante et tend vers $+\infty$. Par continuité, **$f$ admet un unique zéro réel $\theta$**.

**b)** Supposons que $p/q$ est une racine rationnelle de $f$, écrite sous forme irréductible avec un dénominateur positif. On obtient $p^3-pq^2-q^3=0$. Donc $q$ divise $p^3$ et vaut $1$. Alors $p$ divise $1$. Or ni $1$ ni $-1$ n'annule $f$. Un polynôme de degré trois réductible sur $\mathbb Q$ aurait un facteur de degré un, donc une racine rationnelle. Ainsi $f$ est irréductible, et

$$
\boxed{P_{\mathbb Q}(\theta)=X^3-X-1}.
$$

**c)** Ici $K=\mathbb Q[\theta]$ et $n=3$. Notons $\lambda_i=\sigma_i(\theta)$ les trois racines et $s_k=\operatorname{Tr}(M_{\theta^k})$ pour $k\geq 0$. Par Q8b, $s_k$ est la somme des $\lambda_i^k$. Les relations de Viète donnent une somme des racines nulle et une somme des produits par paires égale à $-1$. On obtient

$$
s_0=3.
$$

$$
s_1=0.
$$

$$
s_2=s_1^2-2\sum_{i<j}\lambda_i\lambda_j.
$$

Ainsi $s_2=2$. Comme chaque $\lambda_i$ vérifie $\lambda_i^3=\lambda_i+1$, on a

$$
s_{k+3}=s_{k+1}+s_k.
$$

On en déduit $s_3=3$ et $s_4=2$. La matrice des traces qui définit le discriminant est donc

$$
\begin{pmatrix}
3 & 0 & 2\\
0 & 2 & 3\\
2 & 3 & 2
\end{pmatrix}.
$$

En développant par la première ligne, on obtient

$$
D(1,\theta,\theta^2)=3(4-9)+2(0-4).
$$

$$
\boxed{D(1,\theta,\theta^2)=-23}.
$$

## Bilan

La division euclidienne fournit à la fois le polynôme minimal et une base de l'extension. La simplicité des racines permet de décrire les morphismes par évaluation. Le déterminant de Vandermonde et la loi de transformation de $D$ donnent enfin le critère de base, illustré par le discriminant $-23$ de la base $(1,\theta,\theta^2)$ dans le dernier exemple.
