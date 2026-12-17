# X MP — Deuxième composition de mathématiques 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie les sous-corps de $\mathbb C$ engendrés par un élément algébrique. Elle fait travailler la division euclidienne, les bases d'espaces vectoriels, le polynôme caractéristique, la trace et les déterminants.

- **Première partie, Q1–Q2.** Une relation polynomiale permet de ramener toutes les puissances d'un élément à une famille finie. Le polynôme minimal donne exactement la taille de cette famille et se calcule dans deux exemples.
- **Deuxième partie, Q3–Q6.** Les racines du polynôme minimal servent à construire les morphismes. Leurs valeurs sur un élément permettent de décider si cet élément engendre le corps.
- **Troisième partie, Q7–Q13.** Une base adaptée à deux corps emboîtés donne le polynôme caractéristique d'une multiplication. On passe de la trace au discriminant, puis on l'utilise pour reconnaître les bases et traiter un exemple cubique.

Q1 et Q4 fournissent les résultats à réutiliser le plus souvent. Q2 est indépendante de la suite. En cas de blocage sur le radical imbriqué, il est possible de poursuivre dès Q3. En troisième partie, consacrer le temps de brouillon à Q7 et Q8 permet ensuite d'enchaîner Q9 à Q12 avec des calculs courts. À chaque changement de partie, relever le corps des scalaires dans les notations.

## Première partie

La division euclidienne d'un polynôme $F$ par un polynôme non nul $H$ donne un quotient et un reste de degré strictement inférieur à celui de $H$. Quand $H(\alpha)$ est nul, l'évaluation en $\alpha$ ne conserve que le reste. Ce principe sert d'abord à établir la finitude de la dimension, puis à en obtenir la valeur exacte.

### Q1

> [!INDICATION]
> a) Traduire une relation de dépendance entre puissances en une égalité polynomiale. Pour l'autre sens, diviser un polynôme quelconque par un annulateur non nul.

> [!INDICATION]
> b) Choisir un annulateur unitaire de plus petit degré, examiner les restes de division et évaluer une éventuelle factorisation en $\alpha$.

> [!INDICATION]
> c) Chercher une base formée de puissances successives. d) Pour construire l'inverse d'un élément $u$, étudier la multiplication par $u$ sur l'espace obtenu en c).

#### Solution

**a)** L'espace $K[\alpha]$ coïncide avec l'ensemble des valeurs $F(\alpha)$ pour $F\in K[X]$. S'il est de dimension finie $n$, les $n+1$ vecteurs $1,\alpha,\ldots,\alpha^n$ sont liés. Les coefficients d'une relation non triviale donnent un polynôme non nul de $I_K(\alpha)$.

Réciproquement, prenons un polynôme non nul $H$ de $I_K(\alpha)$, de degré $h\geq 1$. Pour tout $F\in K[X]$, écrivons sa division euclidienne sous la forme

$$
F=QH+R.
$$

En $\alpha$, le terme $QH$ disparaît. Ainsi $F(\alpha)=R(\alpha)$. Comme $\deg R<h$, cette valeur est une combinaison linéaire des $h$ premières puissances, en commençant par $1$. Celles-ci engendrent donc $K[\alpha]$.

**Ainsi $K[\alpha]$ est de dimension finie si et seulement si $I_K(\alpha)$ contient un polynôme non nul.**

**b)** Choisissons un annulateur non nul de degré minimal et normalisons son coefficient dominant pour obtenir $P$ unitaire. Si $F\in I_K(\alpha)$, le reste de sa division par $P$ s'annule en $\alpha$. Un reste non nul aurait un degré strictement inférieur à celui de $P$, en contradiction avec le choix de $P$. Tout annulateur est donc un multiple de $P$, et tout multiple de $P$ s'annule en $\alpha$.

$$
\boxed{I_K(\alpha)=P K[X]}.
$$

Si $P=AB$ avec deux facteurs de degré strictement positif, alors $A(\alpha)B(\alpha)=0$ dans $\mathbb C$. L'un des facteurs serait un annulateur non nul de degré inférieur à celui de $P$. Donc $P$ est irréductible. Un autre polynôme unitaire irréductible divisant tous les annulateurs diviserait en particulier $P$. Il doit donc lui être égal. **Le polynôme obtenu est $P_K(\alpha)$.**

**c)** Posons $m=\deg P_K(\alpha)$. La division par $P_K(\alpha)$ donne la famille génératrice $(1,\alpha,\ldots,\alpha^{m-1})$. Une relation de dépendance sur cette famille fournirait un annulateur non nul de degré au plus $m-1$. La famille est donc libre, ce qui donne

$$
\boxed{\dim_K(K[\alpha])=\deg P_K(\alpha)}.
$$

**d)** Les valeurs des polynômes en $\alpha$ forment un sous-anneau de $\mathbb C$ et contiennent $K$. Soit $u$ un élément non nul de $K[\alpha]$. La multiplication par $u$ est un endomorphisme $K$-linéaire. Il est injectif puisque $uv=0$ entraîne $v=0$ dans $\mathbb C$. En dimension finie, un endomorphisme injectif est surjectif. Il existe donc $v\in K[\alpha]$ tel que $uv=1$. Chaque élément non nul a ainsi un inverse dans $K[\alpha]$, qui est **un corps**.

> [!PIEGE]
> En b), le polynôme $1$ divise tous les annulateurs. Pour l'unicité parmi les diviseurs unitaires communs, utiliser aussi l'irréductibilité demandée. L'égalité entre $I_K(\alpha)$ et l'ensemble des multiples de $P_K(\alpha)$ caractérise directement le générateur unitaire.

### Q2

> [!INDICATION]
> a) Écrire un annulateur quadratique et examiner ce que signifierait l'existence d'un annulateur de degré un.

> [!INDICATION]
> b) Poser $t=\alpha^2$. Étudier le corps réel qui contient $t$ et y changer le signe de $\sqrt 5$. Pour la minimalité, regrouper les puissances paires et impaires dans une relation de degré inférieur à quatre.

#### Solution

**a)** Le polynôme $X^2-2$ annule $\sqrt{2}$. Supposons que $\sqrt{2}=p/q$ avec $p,q$ entiers premiers entre eux et $q>0$. Alors $p^2=2q^2$, donc $p$ est pair. En remplaçant $p$ par $2p_1$, on obtient $q^2=2p_1^2$. Ainsi $q$ est pair aussi, ce qui contredit l'hypothèse. Comme une racine d'un polynôme de degré un à coefficients rationnels serait rationnelle, le degré minimal est deux.

$$
\boxed{P_{\mathbb Q}(\sqrt{2})=X^2-2}.
$$

**b)** Posons $\alpha=\sqrt{(1+\sqrt{5})/2}$ et $t=\alpha^2$. En partant de $2t-1=\sqrt{5}$ et en élevant au carré, on trouve

$$
t^2-t-1=0.
$$

Ainsi $X^4-X^2-1$ annule $\alpha$. Pour justifier le degré, travaillons d'abord dans $F=\mathbb Q[\sqrt{5}]$. Comme $5$ est premier, la preuve de a) appliquée à $p^2=5q^2$ donne l'irrationalité de $\sqrt{5}$. Par Q1, $(1,\sqrt{5})$ est une $\mathbb Q$-base de $F$. Le nombre $t$ est lui aussi irrationnel, puisque $\sqrt{5}=2t-1$.

L'application $\tau$ définie ci-dessous est bien définie par l'unicité des coordonnées dans cette base.

$$
\tau(a+b\sqrt{5})=a-b\sqrt{5}.
$$

Elle conserve les sommes et les produits, car dans le produit de deux éléments la partie rationnelle reste inchangée quand on change deux fois le signe de $\sqrt{5}$, tandis que le terme en $\sqrt{5}$ change de signe. Elle fixe $1$ et elle est sa propre réciproque. En particulier,

$$
\tau(t)=\frac{1-\sqrt{5}}{2}.
$$

Si $\alpha$ appartenait à $F$, la multiplicativité imposerait $\tau(t)=\tau(\alpha)^2$. Or $\tau(t)$ est strictement négatif et $\tau(\alpha)$ serait un réel. On a donc $\alpha\notin F$.

Tout polynôme rationnel de degré inférieur à quatre s'écrit $U(X^2)+XV(X^2)$ avec $U,V$ de degré au plus un. L'annulation en $\alpha$ donne

$$
U(t)+\alpha V(t)=0.
$$

Si $V(t)$ était non nul, cette égalité donnerait $\alpha=-U(t)/V(t)\in F$. Donc $V(t)=0$, puis $U(t)=0$. L'irrationalité de $t$ oblige $U$ et $V$ à être les polynômes nuls. Aucun annulateur non nul de degré inférieur à quatre n'existe, d'où

$$
\boxed{P_{\mathbb Q}\!\left(\sqrt{\frac{1+\sqrt{5}}{2}}\right)=X^4-X^2-1}.
$$

> [!METHODE]
> L'élimination d'un radical produit un annulateur. Pour établir sa minimalité, on peut montrer que les puissances jusqu'au degré précédent sont libres. Ici, regrouper les puissances par parité revient à étudier séparément les relations sur $\mathbb Q$ et sur $F$.

## Deuxième partie

Un morphisme de $K$-algèbres fixe chaque élément de $K$. Il conserve donc toute relation polynomiale à coefficients dans $K$. Pour en construire un à partir de l'image de $\alpha$, il faut examiner comment cette image respecte les relations entre les écritures polynomiales de $K[\alpha]$.

### Q3

> [!INDICATION]
> Relier la multiplicité d'une racine à la dérivée. Dans quel anneau peut-on obtenir une relation de Bézout pour $P$ et $P'$ ?

#### Solution

Soit $P\in K[X]$ irréductible, de degré $r\geq 1$. Comme le corps de base est inclus dans $\mathbb C$, l'entier $r$ y est non nul. La dérivée a donc pour degré $r-1$. Un diviseur non constant de $P$ serait associé à $P$ et ne pourrait diviser $P'$, plus petit en degré. Ainsi $P$ et $P'$ sont premiers entre eux dans $K[X]$.

Par Bézout, il existe $U,V\in K[X]$ tels que

$$
UP+VP'=1.
$$

Si une racine complexe $\lambda$ était multiple, le polynôme serait divisible par $(X-\lambda)^2$ dans $\mathbb C[X]$. En dérivant cette factorisation, on obtiendrait aussi $P'(\lambda)=0$. L'évaluation de l'identité de Bézout en $\lambda$ donnerait alors une contradiction. **Toutes les racines complexes de $P$ sont simples.**

> [!PIEGE]
> L'irréductibilité est donnée dans $K[X]$. C'est l'identité polynomiale de Bézout, que l'on évalue dans $\mathbb C$, qui permet de conclure sur les racines complexes.

### Q4

> [!INDICATION]
> a) Si l'image de $\alpha$ est fixée, écrire l'image qu'un morphisme doit donner à $F(\alpha)$. Comparer ensuite deux polynômes $F,G$ ayant la même valeur en $\alpha$.

> [!INDICATION]
> b) Appliquer un morphisme quelconque à la relation satisfaite par $\alpha$ et utiliser le fait qu'il fixe les coefficients.

#### Solution

**a)** Posons $P=P_K(\alpha)$. Par Q1c, $P$ est de degré $n$. D'après le théorème de d'Alembert–Gauss et Q3, il a $n$ racines distinctes $\lambda_1,\ldots,\lambda_n$ dans $\mathbb C$. On veut définir, pour chaque $i$,

$$
\boxed{\sigma_i(F(\alpha))=F(\lambda_i)}.
$$

Si $F(\alpha)=G(\alpha)$, alors $F-G$ appartient à $I_K(\alpha)$. Par Q1b, $F-G$ est un multiple de $P$. Comme $\lambda_i$ annule $P$, on a $F(\lambda_i)=G(\lambda_i)$. L'image est donc indépendante de l'écriture choisie.

L'évaluation en $\lambda_i$ préserve les sommes, les produits et l'unité. Elle laisse fixe la valeur de chaque polynôme constant de $K[X]$. Ainsi $\sigma_i$ est un morphisme de $K$-algèbres. En prenant $F=X$, on obtient $\sigma_i(\alpha)=\lambda_i$.

Enfin, pour tout morphisme de $K$-algèbres qui envoie $\alpha$ sur $\lambda_i$, la règle d'évaluation encadrée est imposée par la conservation des opérations. Elle s'applique à tous les éléments de $K[\alpha]$, ce qui prouve l'unicité.

**b)** Soit $\sigma$ un morphisme de $K$-algèbres du corps engendré dans $\mathbb C$. En appliquant ce morphisme à la relation $P(\alpha)=0$, on obtient

$$
P(\sigma(\alpha))=0.
$$

La valeur $\sigma(\alpha)$ est donc l'une des racines $\lambda_i$. Par l'unicité de a), $\sigma=\sigma_i$. **Les $\sigma_i$ forment la liste de tous les morphismes demandés.**

### Q5

> [!INDICATION]
> Chercher un même polynôme qui annule toutes les images de $\beta$. Comparer son degré à la dimension de l'espace dans lequel vivent les puissances de $\beta$.

#### Solution

Toutes les puissances de $\beta$ appartiennent au corps $K[\alpha]$, qui est de dimension $n$ sur le corps de base. Par conséquent, $K[\beta]$ est un sous-espace de dimension finie et $\beta$ est algébrique sur $K$. Si $\beta=0$, le polynôme minimal est $X$ et la base des puissances se réduit à $(1)$, comme en Q1.

Posons $R=P_K(\beta)$. Comme les morphismes fixent les coefficients de $R$, on obtient $R(\sigma_i(\beta))=0$ à partir de $R(\beta)=0$. Les $n$ images étant deux à deux distinctes, le nombre de racines du polynôme impose $\deg R\geq n$. Par Q1c,

$$
\dim_K K[\beta]=\deg R.
$$

L'inclusion $K[\beta]\subseteq K[\alpha]$ donne la borne supérieure $n$ pour cette dimension. Les deux espaces ont donc la même dimension, d'où

$$
\boxed{K[\beta]=K[\alpha]}.
$$

> [!METHODE]
> Les images distinctes fournissent une borne inférieure sur le degré minimal. La dimension du corps ambiant fournit la borne supérieure. L'égalité force ici l'élément à engendrer tout le corps.

### Q6

> [!INDICATION]
> Pour chaque paire de morphismes, écrire l'équation de collision de leurs valeurs sur $\alpha+x\beta$. Examiner séparément le cas où le coefficient de $x$ est nul.

> [!INDICATION]
> Écrire $\beta$ comme différence de deux éléments de la forme $\alpha+x\beta$ dont les paramètres diffèrent de $1$. Chercher un choix qui évite les collisions pour les deux paramètres.

#### Solution

Pour une paire d'indices $i<j$, notons $E_{i,j}$ l'ensemble de paramètres défini dans l'énoncé. Comme les morphismes fixent $x$, l'égalité $\sigma_i(\alpha+x\beta)=\sigma_j(\alpha+x\beta)$ équivaut à

$$
(\lambda_i-\lambda_j)+x\bigl(\sigma_i(\beta)-\sigma_j(\beta)\bigr)=0.
$$

Si le coefficient de $x$ est nul, l'équation est impossible puisque $\lambda_i\ne\lambda_j$. Sinon elle a au plus une solution dans $\mathbb C$, donc au plus une dans $K$. La réunion $E$ des $E_{i,j}$ est finie. Le corps $K$ contient $\mathbb Q$ et est donc infini. On peut choisir $x\in K$ en dehors de $E\cup(1+E)$.

Les paramètres $x$ et $x-1$ évitent tous deux $E$. Les images de $\alpha+x\beta$ sont donc distinctes, et les images de $\alpha+(x-1)\beta$ le sont aussi. Par Q5, ces deux éléments engendrent chacun $K[\alpha]$ sur $K$. De plus, changer le signe d'un élément conserve le corps qu'il engendre, puisque $K$ contient $-1$. Posons

$$
\beta_1=\alpha+x\beta.
$$

$$
\beta_2=-\bigl(\alpha+(x-1)\beta\bigr).
$$

On a donc $K[\beta_1]=K[\alpha]$ et $K[\beta_2]=K[\alpha]$. En additionnant les deux expressions, les termes en $\alpha$ s'éliminent et il reste

$$
\boxed{\beta_1+\beta_2=\beta}.
$$

## Troisième partie

Le corps $K=\mathbb Q[\theta]$ est maintenant fixé. Les $\sigma_i$ désignent ses morphismes de $\mathbb Q$-algèbres dans $\mathbb C$. Pour $\alpha\in K$, la multiplication par $\alpha$ définit l'endomorphisme $M_\alpha$. Son polynôme caractéristique est noté $\Delta_\alpha$.

**Rappels de cours.** Le polynôme caractéristique d'un endomorphisme en dimension $n$ est unitaire de degré $n$, et son coefficient de degré $n-1$ vaut l'opposé de la trace. Le théorème de Cayley–Hamilton affirme que ce polynôme annule l'endomorphisme. Enfin, pour une matrice par blocs diagonale, le polynôme caractéristique est le produit de ceux des blocs.

### Q7

> [!INDICATION]
> Décomposer un vecteur sur la base sur $\mathbb Q[\alpha]$, puis développer chacun des coefficients dans la base des puissances de $\alpha$.

#### Solution

Notons $E=\mathbb Q[\alpha]$. Puisque $E\subseteq K$, il est de dimension finie sur $\mathbb Q$. Par Q1, si $\alpha\ne 0$, c'est un corps de $\mathbb Q$-base $(1,\alpha,\ldots,\alpha^{m-1})$. Si $\alpha=0$, le corps intermédiaire est $\mathbb Q$. Sa base se réduit à $(1)$ et le polynôme minimal est $X$.

Toute base rationnelle de $K$ engendre aussi cet espace sur $E$. Ainsi $K$ est de dimension finie sur $E$.

Soit $(e_1,\ldots,e_d)$ une $E$-base de $K$. Pour $z\in K$, il existe des coefficients uniques $u_r\in E$ tels que

$$
z=\sum_{r=1}^d u_r e_r.
$$

Dans $E$, chaque coefficient $u_r$ se décompose lui-même de façon unique, avec des $c_{p,r}\in\mathbb Q$, sous la forme

$$
u_r=\sum_{p=0}^{m-1}c_{p,r}\alpha^p.
$$

En substituant, on obtient une décomposition de $z$ à coefficients rationnels dans la famille des $\alpha^p e_r$. L'unicité à chacun des deux étages garantit celle de tous les $c_{p,r}$. **La famille des $\alpha^p e_r$ est une $\mathbb Q$-base de $K$.** Elle a $md$ éléments, donc

$$
\boxed{n=md}.
$$

### Q8

> [!INDICATION]
> a) Étudier d'abord la multiplication sur $\mathbb Q[\alpha]$. Appliquer Cayley–Hamilton au vecteur $1$, puis reprendre la base construite en Q7 pour passer à $K$.

> [!INDICATION]
> b) Lorsque $\alpha$ engendre $K$, comparer les coefficients de degré $n-1$ en utilisant a) et Q4. Regarder comment Q6 et l'additivité permettent de passer au cas général.

#### Solution

**a)** Soit $T$ l'endomorphisme de $E=\mathbb Q[\alpha]$ qui multiplie par $\alpha$. La puissance $T^j$ multiplie par $\alpha^j$. Pour tout polynôme $F$ à coefficients rationnels et tout $u\in E$, on en déduit

$$
F(T)(u)=F(\alpha)u.
$$

Soit $\chi_T$ le polynôme caractéristique de $T$. Le théorème de Cayley–Hamilton donne $\chi_T(T)=0$. En évaluant cet endomorphisme sur $1$, on obtient $\chi_T(\alpha)=0$. Q1b impose alors que $P_{\mathbb Q}(\alpha)$ divise $\chi_T$. Les deux polynômes sont unitaires de même degré $m$. Ainsi

$$
\chi_T=P_{\mathbb Q}(\alpha).
$$

Chaque sous-espace $E e_r$ est stable par $M_\alpha$ puisque $M_\alpha(u e_r)=(\alpha u)e_r$. En regroupant la base de Q7 par indice $r$, on obtient une matrice diagonale par blocs. Chaque bloc représente la même multiplication $T$ sur $E$ dans la base des puissances de $\alpha$. On prend le déterminant bloc par bloc dans la définition du polynôme caractéristique et on obtient

$$
\boxed{\Delta_\alpha=\bigl(P_{\mathbb Q}(\alpha)\bigr)^d}.
$$

**b)** Si $n=1$, le corps $K$ vaut $\mathbb Q$. L'endomorphisme $M_\alpha$ possède la matrice de taille un dont l'unique coefficient est $\alpha$. L'unique morphisme est l'inclusion de $\mathbb Q$ dans $\mathbb C$. L'égalité demandée est donc immédiate.

Supposons $n>1$ et prenons un générateur $\gamma$ de $K$ sur les rationnels. Il est non nul et $d=1$ pour cet élément. Par a), $\Delta_\gamma=P_{\mathbb Q}(\gamma)$. Par Q4, les images de $\gamma$ sous les morphismes $\sigma_i$ sont les $n$ racines distinctes de ce polynôme. Il s'ensuit que

$$
\Delta_\gamma(X)=\prod_{i=1}^n \bigl(X-\sigma_i(\gamma)\bigr).
$$

Le coefficient de $X^{n-1}$ est l'opposé de la somme des $\sigma_i(\gamma)$ dans cette écriture. C'est aussi l'opposé de $\operatorname{Tr}(M_\gamma)$ par la formule du polynôme caractéristique. On dispose donc de l'égalité pour chaque générateur.

Pour $\alpha\in K$ quelconque, appliquons Q6 à $K=\mathbb Q[\theta]$. On obtient des générateurs $\gamma_1$ et $\gamma_2$ tels que $\alpha=\gamma_1+\gamma_2$. Comme $M_\alpha=M_{\gamma_1}+M_{\gamma_2}$, on additionne les deux égalités de trace. Chaque $\sigma_i$ étant additif, il vient

$$
\boxed{\operatorname{Tr}(M_\alpha)=\sum_{i=1}^n \sigma_i(\alpha)}.
$$

> [!METHODE]
> En b), la formule recherchée compare deux applications additives sur $K$. Q6 ramène leur comparaison à une classe d'éléments sur laquelle le polynôme minimal donne directement le polynôme caractéristique.

### Q9

> [!INDICATION]
> Remplacer chaque trace par la somme donnée en Q8b, puis reconnaître l'expression d'une entrée dans un produit de matrices.

#### Solution

Pour un $n$-uplet $(\alpha_1,\ldots,\alpha_n)$, posons $S=(\sigma_i(\alpha_j))_{1\leq i,j\leq n}$. Chaque colonne est constituée des images d'un même $\alpha_j$. Par définition,

$$
D(\alpha_1,\ldots,\alpha_n)=\det\Bigl(\bigl(\operatorname{Tr}(M_{\alpha_i\alpha_j})\bigr)_{i,j\in\{1,\ldots,n\}}\Bigr).
$$

Par la formule de la trace et la multiplicativité des morphismes,

$$
\operatorname{Tr}(M_{\alpha_i\alpha_j})=\sum_{k=1}^n \sigma_k(\alpha_i)\sigma_k(\alpha_j).
$$

Au membre de droite, on multiplie les deux colonnes d'indices $i$ et $j$ terme à terme et on somme sur la ligne $k$. C'est l'entrée $(i,j)$ de $S^{\mathsf T}S$. En prenant le déterminant de ce produit et en utilisant l'invariance du déterminant par transposition, on obtient

$$
\boxed{D(\alpha_1,\ldots,\alpha_n)=(\det S)^2}.
$$

> [!PIEGE]
> La formule fait intervenir la transposée simple. Les mots « carré du déterminant » désignent son carré dans $\mathbb C$. Le discriminant est rationnel par sa définition en termes de traces et peut être négatif.

### Q10

> [!INDICATION]
> Fixer une colonne du tableau des images des $\beta_j$. Examiner quels coefficients de $A$ combinent les colonnes de $S$.

#### Solution

Notons $S_\beta=(\sigma_i(\beta_j))_{1\leq i,j\leq n}$ et reprenons $S$ de Q9. Chaque $\sigma_i$ est $\mathbb Q$-linéaire. On a donc

$$
\sigma_i(\beta_j)=\sum_{p=1}^n A_{j,p}\sigma_i(\alpha_p).
$$

Chaque colonne de $S_\beta$ se construit à partir des coefficients de la ligne correspondante de $A$. La $j$-ième colonne de $A^{\mathsf T}$ porte précisément ces coefficients, d'où

$$
S_\beta=S A^{\mathsf T}.
$$

L'identité des déterminants vaut pour toute matrice rationnelle $A$, même singulière. En utilisant le carré du déterminant de Q9, on déduit

$$
\boxed{D(\beta_1,\ldots,\beta_n)=(\det A)^2D(\alpha_1,\ldots,\alpha_n)}.
$$

### Q11

> [!INDICATION]
> Reconnaître le déterminant obtenu avec la famille des puissances de $\theta$. Pour relier son carré au produit ordonné, regrouper les facteurs d'indices $(i,j)$ et $(j,i)$.

#### Solution

Posons $\lambda_i=\sigma_i(\theta)$. Prenons la matrice $S$ associée à $(1,\theta,\ldots,\theta^{n-1})$. Son entrée $(i,j)$ est $\lambda_i^{\,j-1}$. Le déterminant de Vandermonde, avec les puissances rangées par ordre croissant, vaut

$$
\det S=\prod_{i<j}(\lambda_j-\lambda_i).
$$

En élevant au carré d'après Q9, chaque paire $i<j$ contribue par $(\lambda_j-\lambda_i)^2$. Dans le produit de la question sur les couples ordonnés, cette paire fournit deux facteurs de signes opposés.

$$
(\lambda_i-\lambda_j)(\lambda_j-\lambda_i)=-(\lambda_j-\lambda_i)^2.
$$

Il y a $n(n-1)/2$ paires non ordonnées. Le passage au produit ordonné introduit donc un signe par paire et donne

$$
\boxed{D(1,\theta,\ldots,\theta^{n-1})=(-1)^{n(n-1)/2}\prod_{i\ne j}\bigl(\sigma_i(\theta)-\sigma_j(\theta)\bigr)}.
$$

Pour $n=1$, le produit vide vaut $1$, en accord avec le déterminant de la matrice de taille un dont l'entrée est $\sigma_1(1)=1$.

### Q12

> [!INDICATION]
> Prendre comme famille de référence la base des puissances de $\theta$. Écrire la matrice des coordonnées du $n$-uplet dans cette base et utiliser Q10.

#### Solution

D'après Q1, la famille $(1,\theta,\ldots,\theta^{n-1})$ est une $\mathbb Q$-base de $K$. Notons $A$ la matrice qui porte sur sa $i$-ième ligne les coordonnées de $\alpha_i$ dans cette base. Le $n$-uplet est une base exactement lorsque ses $n$ lignes de coordonnées sont libres, donc lorsque $\det A$ est non nul.

Par Q10,

$$
D(\alpha_1,\ldots,\alpha_n)=(\det A)^2 D(1,\theta,\ldots,\theta^{n-1}).
$$

Les $\sigma_i(\theta)$ sont distincts par Q3 et Q4, de sorte que chaque différence dans le produit de Q11 est non nulle. Ainsi $D(1,\theta,\ldots,\theta^{n-1})\ne 0$, et la loi précédente donne **le critère nécessaire et suffisant $D(\alpha_1,\ldots,\alpha_n)\ne 0$**.

### Q13

> [!INDICATION]
> a) Étudier le signe de la dérivée et la valeur du maximum local. Puis examiner la dernière branche croissante.

> [!INDICATION]
> b) En degré trois, une factorisation non triviale impose un facteur de degré un. Encadrer les possibilités pour le numérateur et le dénominateur d'une racine rationnelle réduite.

> [!INDICATION]
> c) Dans la matrice de Q9 pour $(1,\theta,\theta^2)$, relever les exposants qui interviennent. Utiliser Viète pour les premiers et la relation cubique pour les suivants.

#### Solution

**a)** Soit $f(x)=x^3-x-1$. On a $f'(x)=3x^2-1$. La fonction croît sur $]-\infty,-1/\sqrt 3]$, décroît sur $[-1/\sqrt 3,1/\sqrt 3]$, puis croît sur $[1/\sqrt 3,+\infty[$. Sur la réunion des deux premiers intervalles, son maximum vaut

$$
f(-1/\sqrt 3)=\frac{2}{3\sqrt 3}-1.
$$

Ce nombre est strictement négatif. En particulier, $f(1/\sqrt 3)$ est négatif. Puisque $f$ tend vers $+\infty$ sur le dernier intervalle et y est strictement croissante, le théorème des valeurs intermédiaires donne **un unique zéro réel $\theta$**.

**b)** Supposons que $p/q$ est une racine rationnelle en écriture réduite, avec $q>0$. Multiplier l'équation $f(p/q)=0$ par $q^3$ donne

$$
p^3-pq^2-q^3=0.
$$

Comme $p/q$ est réduit et que $q$ divise $p^3$, le dénominateur vaut un. Puisque $p$ divise l'unité, il vaut $1$ ou $-1$. Or $f$ vaut $-1$ en chacun de ces deux points. Il n'a donc aucune racine rationnelle. Un polynôme réductible de degré trois sur $\mathbb Q$ aurait un facteur de degré un et donc une racine rationnelle. Ainsi $f$ est irréductible et

$$
\boxed{P_{\mathbb Q}(\theta)=X^3-X-1}.
$$

**c)** Ici $n=3$. Écrivons $\lambda_i=\sigma_i(\theta)$ pour $1\leq i\leq 3$ et posons $s_k=\operatorname{Tr}(M_{\theta^k})$. Les $\lambda_i$ sont les trois racines du polynôme de b), et Q8b donne

$$
s_k=\sum_{i=1}^3\lambda_i^k.
$$

Le terme d'exposant zéro donne $s_0=3$. Par Viète, la somme des racines est $0$ et la somme de leurs produits par paires est $-1$. En particulier $s_1=0$, et en développant le carré de la somme on trouve

$$
s_2=s_1^2-2\sum_{i<j}\lambda_i\lambda_j.
$$

Ainsi $s_2=2$. Chaque racine vérifiant $\lambda_i^3=\lambda_i+1$, on peut multiplier par $\lambda_i^k$ et sommer, ce qui donne la récurrence

$$
s_{k+3}=s_{k+1}+s_k.
$$

En prenant $k=0$, on trouve $s_3=3$. En prenant $k=1$, on trouve $s_4=2$. Le coefficient $(i,j)$ dans la matrice des traces est $s_{i+j-2}$, car son indice est la somme des exposants des deux puissances. Ainsi

$$
D(1,\theta,\theta^2)=\det\begin{pmatrix}
3 & 0 & 2\\
0 & 2 & 3\\
2 & 3 & 2
\end{pmatrix}.
$$

Le développement par la première ligne donne

$$
D(1,\theta,\theta^2)=3(4-9)+2(0-4).
$$

$$
\boxed{D(1,\theta,\theta^2)=-23}.
$$

> [!METHODE]
> Pour calculer les traces de puissances d'un élément algébrique, sa relation minimale fournit une récurrence. Dans cet exemple, Viète donne les premiers termes et la récurrence termine le calcul sans résoudre le polynôme cubique.

## Bilan

- Pour construire une base de $K[\alpha]$, utiliser la division euclidienne pour la génération, puis le degré minimal pour la liberté. La dimension finie permet ensuite de déduire la surjectivité de la multiplication par un élément non nul.
- Pour construire un morphisme à partir de l'image d'un générateur, démontrer que l'évaluation respecte toutes les relations polynomiales. Pour choisir un paramètre satisfaisant plusieurs conditions de distinction, exploiter le fait que chaque collision élimine au plus une valeur.
- Pour la trace d'une multiplication, repérer les sous-espaces stables fournis par une base sur le corps intermédiaire, puis lire le coefficient voulu dans le polynôme caractéristique. Dans le calcul du discriminant, la disposition des indices explique la transposée et le produit de Vandermonde explique le signe.
