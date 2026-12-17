# X MP — Deuxième composition de mathématiques 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Le problème étudie comment un coefficient d'interpolation s'écrit en fonction des nœuds, puis ce qu'il devient lorsque des nœuds se rapprochent. Les treize questions se répartissent en quatre parties.

- La première part d'une factorisation polynomiale et apprend à retrouver le quotient sur les diagonales à partir de dérivées partielles.
- La deuxième construit un quotient symétrique à partir d'un déterminant à colonnes monomiales. Le développement par la première colonne le relie à des poids explicites.
- La troisième interprète ce quotient comme un coefficient de l'interpolant de Lagrange et prolonge la formule à deux nœuds confondus sous une hypothèse de régularité.
- La quatrième prescrit des valeurs et des dérivées aux nœuds. Elle construit une base d'interpolation d'Hermite, puis détermine un coefficient de l'interpolant par un déterminant.

Les Q1, Q3, Q5 et Q9 mobilisent des arguments courts. En cas de blocage à la Q6, on peut construire les polynômes de la Q9, puis revenir au développement par cofacteurs. Dans la dernière partie, traiter ensemble la multiplicité des racines et l'application linéaire des évaluations laisse du temps pour les formules cubiques et le signe du déterminant final.

On reprend l'action $T_s(P)(x_1,\ldots,x_n)=P(x_{s(1)},\ldots,x_{s(n)})$ de l'énoncé et l'on pose

$$V_n(x_1,\ldots,x_n)=\prod_{1\le i<j\le n}(x_i-x_j).$$

Pour $n=1$, le produit vide vaut $1$ et, dans la deuxième partie, le déterminant se réduit à $P_f(x_1)=f(x_1)$, d'où $Q_f(x_1)=f(x_1)$.

## Première partie

L'idée est de faire apparaître la différence des deux variables comme une coordonnée, puis d'exploiter l'ordre d'annulation de cette différence. Si $P(u)=u^mQ(u)$, les dérivées d'ordre inférieur à $m$ s'annulent en $0$ et la dérivée d'ordre $m$ vaut $m!Q(0)$. La formule de Leibniz explique ce résultat et s'applique aux dérivées partielles en maintenant fixes les autres variables.

### Q1

> [!INDICATION]
> Prenez la différence des variables pour nouvelle variable. Quel est alors le terme constant du polynôme ?

> [!INDICATION]
> Après avoir extrait le facteur, comparez deux quotients sur le domaine où ce facteur est non nul.

#### Solution

Pour $P\in F_2$, développons le polynôme $P(x_2+h,x_2)$ en puissances de $h$, à coefficients dans $\mathbb R[x_2]$. Son terme constant $P(x_2,x_2)$ est nul. Il existe donc un polynôme $B(h,x_2)$ tel que $P(x_2+h,x_2)=hB(h,x_2)$. En posant $Q_P(x_1,x_2)=B(x_1-x_2,x_2)$, on obtient

$$\boxed{P(x_1,x_2)=(x_1-x_2)Q_P(x_1,x_2)}.$$

Deux quotients éventuels coïncident lorsque $x_1\ne x_2$, puis partout par continuité. Pour $n>2$, on utilise la factorisation $P=V_nQ_P$ admise par l'énoncé.

> [!METHODE]
> Le changement $h=x_1-x_2$ ramène la divisibilité par $x_1-x_2$ à la divisibilité par la variable $h$. Ce procédé se transpose à un facteur de multiplicité supérieure quand plusieurs coefficients de bas degré s'annulent.

### Q2

> [!INDICATION]
> Appliquez la permutation à la factorisation de $P$. Vérifiez que la propriété définissant $F_n$ est préservée.

> [!INDICATION]
> Dans le produit permuté, réordonnez les indices à l'intérieur de chaque paire. Reliez le nombre de signes changés aux inversions de la permutation.

#### Solution

Soit $s\in S_n$ et soit $\varepsilon(s)$ sa signature. Dans $T_s(V_n)$, chaque paire d'indices apparaît une fois. La remise en ordre des facteurs change leur signe aux inversions de $s$.

$$T_s(V_n)=\varepsilon(s)V_n.$$

Comme $T_s(P)\in F_n$ et que $T_s$ respecte les produits, l'unicité du quotient donne

$$\boxed{Q_{T_s(P)}=\varepsilon(s)T_s(Q_P)}.$$

### Q3

> [!INDICATION]
> Dérivez le produit avant de vous placer sur la diagonale.

> [!INDICATION]
> Dans chacun des deux calculs, repérez le seul terme de la formule de Leibniz qui puisse subsister en $(x,x)$.

#### Solution

On dérive $P=(x_1-x_2)Q_P$ avant d'évaluer en $(x,x)$. Le terme où la dérivée porte sur $Q_P$ s'annule en ce point. Les dérivées du facteur $x_1-x_2$ donnent respectivement $1$ et $-1$.

$$\boxed{Q_P(x,x)=(\partial_1P)(x,x)}.$$

$$\boxed{Q_P(x,x)=-(\partial_2P)(x,x)}.$$

> [!PIEGE]
> La dérivée partielle en $x_1$ se calcule en maintenant $x_2$ fixe. Dériver l'identité $P(x,x)=0$ par rapport à la variable commune donnerait la somme des deux dérivées partielles.

### Q4

> [!INDICATION]
> Pour deux coordonnées égales, appliquez la règle du produit en $x_1$ et repérez le facteur qui s'annule.

> [!INDICATION]
> Pour la seconde formule, après avoir dérivé en $x_1$, placez-vous sur $x_1=x_3$ en laissant $x_2$ libre. Vérifiez combien de dérivations en $x_2$ il faut pour faire disparaître le facteur restant.

#### Solution

Le produit $V_3$ vaut $(x_1-x_2)(x_1-x_3)(x_2-x_3)$. En dérivant $P=V_3Q_P$ en $x_1$ et en prenant $x_1=x_2=x$ et $x_3=y$, seul subsiste le terme où l'on a dérivé $x_1-x_2$. Pour $x\ne y$, on obtient

$$\boxed{Q_P(x,x,y)=\frac{(\partial_1P)(x,x,y)}{(x-y)^2}}.$$

Pour la diagonale complète, on fixe plutôt $x_1=x_3=x$ après cette même dérivation. Seul subsiste le terme où la dérivée porte sur $x_1-x_3$, donc

$$(\partial_1P)(x,t,x)=-(t-x)^2Q_P(x,t,x).$$

On dérive deux fois en $t$, puis on évalue en $t=x$. Seule la dérivée seconde de $(t-x)^2$ contribue. Les dérivées partielles de $P$ commutent car $P$ est polynomial.

$$\boxed{Q_P(x,x,x)=-\frac12(\partial_1\partial_2^2P)(x,x,x)}.$$

La dernière dérivée est d'ordre trois, ce qui correspond aux trois facteurs de $V_3$. En effet, avec $u=x_1-x$ et $v=x_2-x$, à $x_3=x$ fixé,

$$V_3(x+u,x+v,x)=u^2v-uv^2.$$

Le terme $uv^2$ de $P(x+u,x+v,x)$ provient du terme constant $Q_P(x,x,x)$ multiplié par $-uv^2$. La dérivée demandée multiplie ce coefficient par $1!\,2!$. Cela permet de contrôler le signe et le facteur $2$.

## Deuxième partie

On utilise deux propriétés du déterminant. Échanger deux lignes multiplie le déterminant par $-1$. Ajouter à une colonne une combinaison linéaire des autres colonnes préserve le déterminant. Dans le développement suivant la colonne $j$, le mineur de position $(i,j)$ est affecté du signe $(-1)^{i+j}$. L'ordre décroissant des puissances fixe ici le signe du produit de Vandermonde.

### Q5

> [!INDICATION]
> Utilisez les lignes égales pour appliquer la factorisation de la première partie, puis comparez les degrés totaux.

> [!INDICATION]
> Comparez le coefficient du monôme dont les degrés sont successivement $n-1,n-2,\ldots,0$.

#### Solution

Pour $f(X)=X^{n-1}$, les colonnes de $P_f$ portent les puissances décroissantes de $n-1$ à $0$. Pour $n\ge 2$, deux variables égales donnent deux lignes égales, donc $V_n$ divise $P_f$. Tous les termes du déterminant ont le même degré total $n(n-1)/2$, qui est aussi celui de $V_n$. Le quotient est donc constant. Le monôme $\prod_{i=1}^n x_i^{n-i}$ a pour coefficient $1$ dans le déterminant, par la permutation identité. Son coefficient vaut également $1$ dans $V_n$ puisque le degré en $x_1$ impose de choisir $x_1$ dans chacun des facteurs $x_1-x_j$, puis le degré en $x_2$ impose les choix suivants et ainsi de suite. Ainsi, y compris pour $n=1$,

$$\boxed{P_f(x_1,\ldots,x_n)=V_n(x_1,\ldots,x_n)}.$$

> [!PIEGE]
> Pour deux nœuds, les lignes sont $(x_1,1)$ et $(x_2,1)$, et le déterminant vaut $x_1-x_2$. Ce test permet de contrôler la convention de signe avant de poursuivre avec les cofacteurs.

### Q6

> [!INDICATION]
> Développez le déterminant suivant la colonne des valeurs de $f$. Identifiez chaque mineur grâce à la Q5.

> [!INDICATION]
> Pour l'unicité, fixez un n-uplet générique et choisissez un polynôme qui s'annule en tous ses points sauf celui dont vous voulez isoler le poids.

#### Solution

Pour $n\ge 2$ et pour chaque $i$, soit $V_{\widehat i}$ le produit de Vandermonde avec le même ordre des indices et sans la variable $x_i$. Posons

$$\boxed{A_i(x_1,\ldots,x_n)=\prod_{j\ne i}(x_i-x_j)}.$$

Le développement suivant la première colonne, avec les mineurs de la Q5, donne

$$P_f=\sum_{i=1}^n(-1)^{i+1}f(x_i)V_{\widehat i}.$$

Les facteurs de $V_n$ qui font intervenir $x_i$ fournissent l'identité

$$V_n=(-1)^{i-1}A_iV_{\widehat i}.$$

La division par $V_n$ donne, sur les $n$-uplets à coordonnées deux à deux distinctes,

$$\boxed{Q_f(x_1,\ldots,x_n)=\sum_{i=1}^n\frac{f(x_i)}{A_i(x_1,\ldots,x_n)}}.$$

Pour $n=1$, le produit définissant $A_1$ est vide et la formule se réduit à $Q_f(x_1)=f(x_1)$.

Pour l'unicité, supposons qu'une famille $(B_i)$ de polynômes non nuls vérifie la même identité rationnelle. Choisissons un $n$-uplet $b$ à coordonnées distinctes où tous les $B_i$ sont non nuls. À $b$ fixé, on applique les deux identités au polynôme $f(X)=\prod_{j\ne i}(X-b_j)$. Seul le terme d'indice $i$ subsiste et $f(b_i)\ne 0$, donc $A_i(b)=B_i(b)$. L'ensemble de ces $b$ est dense, car son complément est l'ensemble des zéros du polynôme non nul $V_n\prod_{j=1}^n B_j$, qui ne peut s'annuler sur un ouvert. Les deux polynômes coïncident donc partout.

Les $i-1$ signes dans la factorisation de $V_n$ viennent des facteurs $x_j-x_i$ avec $j<i$. Ils compensent le signe du cofacteur.

Pour justifier la densité utilisée dans la preuve, si un polynôme en plusieurs variables s'annulait sur un produit d'intervalles ouverts, on pourrait le considérer comme un polynôme en la première variable à coefficients polynomiaux dans les autres. Chaque coefficient s'annulerait sur le produit d'intervalles restants, car un polynôme à une variable qui s'annule sur un intervalle est nul. En répétant l'argument, tous les coefficients seraient nuls.

> [!PIEGE]
> Le polynôme test pour l'unicité est choisi après avoir fixé le n-uplet $b$. L'hypothèse « pour tout $f$ » permet ce choix à chaque n-uplet où les dénominateurs sont définis.

### Q7

> [!INDICATION]
> Interprétez $T_s$ sur le déterminant de $P_f$ comme une permutation de lignes, puis utilisez la Q2.

#### Solution

Pour $n=1$, l'invariance est immédiate. Pour $n\ge 2$, la permutation des variables permute les lignes du déterminant de $P_f$, donc

$$T_s(P_f)=\varepsilon(s)P_f.$$

Par la Q2 et l'unicité du quotient, $\varepsilon(s)T_s(Q_f)=\varepsilon(s)Q_f$. Ainsi

$$\boxed{T_s(Q_f)=Q_f}.$$

> [!METHODE]
> Lorsqu'un numérateur et son diviseur ont la même loi de transformation par permutation, le quotient est invariant. La factorisation polynomiale permet de conclure aussi quand des variables sont égales.

### Q8

> [!INDICATION]
> Pour les premières puissances, cherchez quelles colonnes se répètent et à quel moment le déterminant de la Q5 réapparaît.

> [!INDICATION]
> Pour la dernière puissance, évaluez en chaque nœud le produit monique qui s'annule en tous les nœuds. Exploitez la relation linéaire ainsi obtenue entre les colonnes.

#### Solution

On note $\phi_k(X)=X^k$. Si $0\le k\le n-2$, deux colonnes du déterminant sont égales, donc

$$\boxed{Q_{\phi_k}=0}.$$

Pour $k=n-1$, la Q5 donne

$$\boxed{Q_{\phi_{n-1}}=1}.$$

Pour $k=n$, on pose $S=\sum_{i=1}^n x_i$ et l'on développe le produit monique $\prod_{i=1}^n(X-x_i)$. Son coefficient de degré $n-1$ vaut $-S$. On peut donc écrire

$$\prod_{i=1}^n(X-x_i)=X^n-SX^{n-1}+\sum_{k=0}^{n-2}c_kX^k.$$

En évaluant en chaque $x_i$, on exprime la colonne des $x_i^n$ comme $S$ fois celle des $x_i^{n-1}$ moins une combinaison des autres colonnes. Par linéarité, le déterminant vaut $S V_n$. Après division, il vient

$$\boxed{Q_{\phi_n}(x_1,\ldots,x_n)=\sum_{i=1}^n x_i}.$$

On retrouve cette méthode dans la division euclidienne de $X^n$ par le produit monique $\prod_i(X-x_i)$, pour un n-uplet fixé. Le reste prend les mêmes valeurs que $X^n$ aux nœuds et son coefficient de degré $n-1$ vaut $S$. Les termes de plus bas degré sont éliminés par les colonnes déjà présentes dans le déterminant.

## Troisième partie

Les polynômes cardinaux de Lagrange forment une base de l'espace des polynômes de degré au plus $n-1$ car les évaluations aux nœuds donnent leurs coordonnées dans cette base. Pour prolonger un taux d'accroissement, la formule intégrale issue du théorème fondamental de l'analyse donne une expression définie sur la diagonale. La dérivation sous l'intégrale est possible quand les dérivées de l'intégrande sont continues sur les compacts de paramètres multipliés par l'intervalle d'intégration.

### Q9

> [!INDICATION]
> Pour chaque $i$, fabriquez un polynôme avec les $n-1$ autres nœuds pour racines et ajustez sa valeur en $a_i$.

> [!INDICATION]
> Pour l'unicité, comptez les racines de la différence de deux interpolants.

#### Solution

Pour les nœuds distincts $a_1,\ldots,a_n$, on pose

$$L_i(X)=\prod_{j\ne i}\frac{X-a_j}{a_i-a_j}.$$

Le polynôme $L_i$ vaut $1$ en $a_i$ et $0$ aux autres nœuds. L'interpolant cherché est donc

$$\boxed{g_f(X)=\sum_{i=1}^n f(a_i)L_i(X)}.$$

Il a le degré requis. La différence de deux solutions aurait les $n$ racines distinctes $a_i$ et serait de degré au plus $n-1$. Elle est donc nulle.

Pour $n=1$, le produit vide vaut $1$ et l'interpolant est le polynôme constant de valeur $f(a_1)$.

### Q10

> [!INDICATION]
> Prélevez le coefficient de degré $n-1$ dans la formule de la Q9. Comparez les poids obtenus à ceux de la Q6.

#### Solution

Le coefficient de $X^{n-1}$ de $L_i$ vaut $1/\prod_{j\ne i}(a_i-a_j)$. Il en résulte

$$R_f(a_1,\ldots,a_n)=\sum_{i=1}^n\frac{f(a_i)}{\prod_{j\ne i}(a_i-a_j)}.$$

Lorsque $f$ est un polynôme, la Q6 donne la même somme.

$$\boxed{R_f(a_1,\ldots,a_n)=Q_f(a_1,\ldots,a_n)}.$$

Pour un monôme de degré inférieur à $n$, l'interpolant est le monôme lui-même. On retrouve ainsi les deux premiers cas de la Q8 en lisant son coefficient de degré $n-1$.

### Q11

> [!INDICATION]
> Écrivez le taux d'accroissement de $f$ sous forme intégrale le long du segment joignant les deux nœuds.

> [!INDICATION]
> Cherchez des conditions qui autorisent $k$ dérivations de l'intégrande par rapport aux nœuds, y compris lorsqu'ils coïncident.

#### Solution

Une condition suffisante est **$f\in C^{k+1}(\mathbb R)$**. Pour $x_1\ne x_2$, la Q10 sous sa forme de somme, valable pour toute fonction, donne

$$R_f(x_1,x_2)=\frac{f(x_1)-f(x_2)}{x_1-x_2}.$$

Appliquez le théorème fondamental de l'analyse à $F(t)=f(tx_1+(1-t)x_2)$. La dérivée de $F$ contient le facteur $x_1-x_2$, qui se simplifie dans le taux d'accroissement. On obtient ainsi le prolongement

$$\boxed{\widetilde R_f(x_1,x_2)=\int_0^1 f'\bigl(tx_1+(1-t)x_2\bigr)\,dt}.$$

Pour $p,q\ge 0$ avec $p+q\le k$, les dérivées en $(x_1,x_2)$ de l'intégrande sont continues. Sur tout compact de paramètres et pour $t\in[0,1]$, elles sont bornées par continuité. La dérivation sous l'intégrale donne

$$\partial_1^p\partial_2^q\widetilde R_f(x_1,x_2)=\int_0^1t^p(1-t)^q f^{(p+q+1)}\bigl(tx_1+(1-t)x_2\bigr)\,dt.$$

Le prolongement est donc de classe $C^k$ et sa valeur en $(x,x)$ est $f'(x)$.

> [!METHODE]
> L'intégrale traite dans la même formule les deux demi-plans et la diagonale. Pour $k=0$, la continuité de $f'$ suffit. La valeur diagonale s'obtient directement en rendant l'intégrande constant.

## Quatrième partie

Une racine de multiplicité au moins $m$ impose l'annulation de la valeur et des $m-1$ premières dérivées. La preuve vient du développement de Taylor du polynôme au nœud. Cette propriété donne l'injectivité de l'application qui enregistre les dérivées prescrites. En dimension finie, une application linéaire injective entre deux espaces de même dimension est bijective.

### Q12

> [!INDICATION]
> Pour a) à c), étudiez le noyau de l'application qui associe à un polynôme ses valeurs et dérivées prescrites. Comparez ensuite les dimensions.

> [!INDICATION]
> Pour d), transportez les deux nœuds en $0$ et $1$. Imposez d'abord le zéro double à l'autre nœud, puis fixez les deux coefficients encore libres.

> [!INDICATION]
> Pour e), évaluez les dérivées d'une combinaison de la base ainsi obtenue. Chaque évaluation sélectionne un seul coefficient.

#### Solution

On cherche dans $G=\mathbb R_r[X]$ les polynômes tels que $P_{i,j}^{(k)}(a_\ell)=\delta_{i,\ell}\delta_{j,k}$ pour tous les indices prescrits. On a $\dim G=r+1$.

**a) Unicité.** Si deux polynômes de $G$ satisfont les conditions pour un même couple $(i,j)$, leur différence $H$ vérifie $H^{(k)}(a_\ell)=0$ pour tout $\ell$ et tout $k$ de $0$ à $r_\ell$. La formule de Taylor pour les polynômes montre que $(X-a_\ell)^{r_\ell+1}$ divise $H$. Les $a_\ell$ étant distincts, le produit de ces facteurs divise $H$. Ce produit est de degré $r+1$, donc $H=0$.

**b) Base.** Dans une combinaison linéaire nulle des $P_{i,j}$, l'évaluation de la dérivée d'ordre $k$ au point $a_\ell$ isole le coefficient de $P_{\ell,k}$. La famille est libre. Elle a $\sum_i(r_i+1)$ éléments, soit $\dim G$, donc c'est une base.

**c) Existence.** On considère l'application linéaire

$$\mathcal E:G\longrightarrow\prod_{\ell=1}^n\mathbb R^{r_\ell+1}.$$

$$\mathcal E(H)=\bigl(H^{(k)}(a_\ell)\bigr)_{\ell,\,0\le k\le r_\ell}.$$

L'argument de a) donne $\ker\mathcal E=\{0\}$. Les deux espaces ont dimension $r+1$, donc $\mathcal E$ est bijective. Les antécédents de la base canonique de l'espace d'arrivée fournissent les $P_{i,j}$.

**d) Formules pour deux nœuds doubles.** Posons $h=a_2-a_1$ et $t=(X-a_1)/h$. Alors

$$\boxed{P_{1,0}(X)=(1+2t)(1-t)^2}.$$

$$\boxed{P_{1,1}(X)=h\,t(1-t)^2}.$$

$$\boxed{P_{2,0}(X)=t^2(3-2t)}.$$

$$\boxed{P_{2,1}(X)=h\,t^2(t-1)}.$$

Les deux premiers polynômes ont un zéro double en $t=1$ et les deux derniers en $t=0$. Puisque $P_{1,0}+P_{2,0}=1$, chacun de ces deux polynômes vaut $1$ avec une dérivée nulle au nœud qui lui correspond. Les deux polynômes d'indice $j=1$ s'annulent au nœud correspondant. Leur dérivée en $t$ y vaut $h$, donc leur dérivée en $X$ y vaut $1$. Ces vérifications et a) identifient la famille.

**e) Interpolant.** L'unique antécédent de $\bigl(f^{(k)}(a_\ell)\bigr)_{\ell,\,0\le k\le r_\ell}$ par $\mathcal E$ est

$$\boxed{g_f(X)=\sum_{i=1}^n\sum_{j=0}^{r_i}f^{(j)}(a_i)P_{i,j}(X)}.$$

> [!METHODE]
> Dans a), les conditions homogènes imposent au total $r+1$ zéros comptés avec multiplicité. Dans c), les mêmes conditions sont celles du noyau. Les données de dérivées d'un polynôme sont ensuite exactement ses coordonnées dans la base construite.

Pour construire les formules de d), écrivez d'abord un polynôme destiné au premier nœud sous la forme $(1-t)^2(A+Bt)$. Ce polynôme vaut $A$ au premier nœud et sa dérivée par rapport à $X$ y vaut $(B-2A)/h$. Au second nœud, utilisez la forme $t^2(A+B(t-1))$. La valeur en ce nœud est $A$ et la dérivée en $X$ est $(2A+B)/h$. Prescrivez au nœud actif une valeur de $1$ et une dérivée de $0$ pour $j=0$, puis une valeur de $0$ et une dérivée de $1$ pour $j=1$.

> [!PIEGE]
> Si $t=(X-a_1)/h$, une dérivée en $X$ apporte un facteur $1/h$. Les polynômes associés à une dérivée prescrite portent donc un facteur $h$, dont le signe dépend de l'ordre des nœuds.

### Q13

> [!INDICATION]
> Pour a), regroupez les quatre entrées en une ligne vectorielle. Dans la formule de Leibniz, suivez séparément les ordres de dérivation des deux premières lignes.

> [!INDICATION]
> Pour b), développez en puissances de $x_1-x_2$ à $x_2$ fixé et identifiez les coefficients par dérivation.

> [!INDICATION]
> Pour c), remplacez les données de $f$ par celles de son interpolant. Pour le déterminant restant, centrez les monômes en $a_1$ afin de faire apparaître deux lignes simples.

#### Solution

**a) Annulations sur la diagonale.** Pour $U(t)=(f(t),t^2,t,1)$, l'énoncé définit

$$D_f(x_1,x_2)=\det\begin{pmatrix}U(x_1)\\U'(x_1)\\U(x_2)\\U'(x_2)\end{pmatrix}.$$

Par multilinéarité et la formule de Leibniz, en dérivant seulement les deux premières lignes, on obtient

$$(\partial_1^kD_f)(x,x)=\sum_{p=0}^k\binom{k}{p}\det\begin{pmatrix}U^{(p)}(x)\\U^{(k-p+1)}(x)\\U(x)\\U'(x)\end{pmatrix}.$$

Soit $q=k-p$ le nombre de dérivations portant sur la deuxième ligne. Pour $p\le 1$ ou $q=0$, deux lignes coïncident. Quand $p\ge 2$ et $q\ge 1$, la condition $k\le 3$ impose $p=2$ et $q=1$. Les deux premières lignes sont alors égales à $U''(x)$. Ainsi, pour tout $k$ de $0$ à $3$,

$$\boxed{(\partial_1^k D_f)(x,x)=0}.$$

**b) Factorisation.** Pour un entier $M\ge 4$ majorant le degré en $x_1$ de $D_f$, la formule de Taylor exacte en $x_1$ autour de $x_2$ donne, grâce à a),

$$D_f(x_1,x_2)=\sum_{k=4}^M \frac{(\partial_1^kD_f)(x_2,x_2)}{k!}(x_1-x_2)^k.$$

Chaque coefficient est polynomial en $x_2$. On obtient donc $\Delta_f\in E_2$ tel que

$$\boxed{D_f(x_1,x_2)=(x_1-x_2)^4\Delta_f(x_1,x_2)}.$$

**c) Coefficient cubique.** Soit $c_3$ le coefficient de $X^3$ dans $g_f$. Comme $g_f$ et $f$ ont les mêmes valeurs et dérivées premières en $a_1,a_2$, on a $D_f(a_1,a_2)=D_{g_f}(a_1,a_2)$. La linéarité suivant la première colonne et les trois colonnes monomiales déjà présentes donnent

$$D_{g_f}(a_1,a_2)=c_3D_{\phi_3}(a_1,a_2).$$

Pour calculer $D_{\phi_3}$, on renverse les quatre colonnes, ce qui représente six transpositions. On remplace ensuite les monômes croissants par les puissances croissantes de $X-a_1$, via un changement triangulaire de diagonale unité. En posant $h=a_2-a_1$, les deux premières lignes isolent les deux premières colonnes. Il reste

$$D_{\phi_3}(a_1,a_2)=\det\begin{pmatrix}h^2&h^3\\2h&3h^2\end{pmatrix}.$$

$$D_{\phi_3}(a_1,a_2)=h^4.$$

En combinant avec b) et en divisant par $(a_1-a_2)^4$, on conclut

$$\boxed{\Delta_f(a_1,a_2)=c_3}.$$

> [!METHODE]
> Pour contrôler la normalisation, prenez $f=\phi_3$ et vérifiez que le quotient vaut $1$. Les données aux deux nœuds distincts permettent d'identifier le quotient avec le coefficient cubique. La factorisation de b) prolonge ce quotient sur la diagonale.

## Bilan

- Pour diviser un polynôme par une différence de variables, examinez les premiers coefficients du développement dans cette différence. Sur une diagonale, dérivez le produit avant de faire coïncider les coordonnées (Q1, Q3, Q4 et Q13).
- Dans un déterminant d'interpolation, le développement par cofacteurs fait apparaître les poids de Lagrange. La linéarité permet d'extraire le coefficient de plus haut degré et une translation de la base simplifie les calculs aux nœuds (Q5, Q6, Q8 et Q13).
- Un taux d'accroissement se prolonge sur la diagonale grâce à son expression intégrale. La régularité du prolongement se contrôle par dérivation sous l'intégrale (Q11).
- Pour construire un interpolant sous contraintes, transformez l'unicité en un calcul de noyau puis comparez les dimensions. Les polynômes cardinaux rendent les coordonnées explicites, avec des zéros simples pour Lagrange et des zéros de multiplicité prescrite pour Hermite (Q9 et Q12).

Les points de cours à réviser sont la formule de Taylor des polynômes, la multilinéarité du déterminant, la multiplicité d'une racine et le théorème du rang. La construction de bases adaptées à des évaluations et le calcul d'un quotient sur un ensemble où le dénominateur s'annule se réemploient dans les problèmes d'interpolation et de prolongement.
