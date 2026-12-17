# Mines-Ponts MP — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Combien de sites **distincts** une marche visite-t-elle en $n$ pas ? Il y a $n+1$ positions à compter en incluant le départ, mais certaines coïncident. Le problème remplace le comptage de ces coïncidences par l'étude d'un seul temps aléatoire : $R$, le premier retour à l'origine après l'instant $0$.

On utilisera trois notations : $u_n=\mathbb P(S_n=0_d)$ pour la présence à l'origine, $f_n=\mathbb P(R=n)$ pour le premier retour exact et $r_n=\mathbb P(R>n)$ pour l'absence de retour jusqu'à $n$ inclus. Le départ compte comme une visite mais pas comme un retour : $u_0=r_0=1$.

- **A, Q1–Q5.** Préparer les calculs de coefficients, de sommes et de restes de séries. Ces cinq questions sont indépendantes.
- **B, Q6–Q12.** Décomposer une trajectoire au premier retour, passer aux séries entières, puis interpréter la découverte d'un site en renversant l'ordre des pas.
- **C, Q13–Q15.** Sur la droite, calculer la loi du premier retour et transformer un équivalent des probabilités ponctuelles en équivalent de l'espérance.
- **D, Q16–Q18.** Encadrer une convolution de suites positives. Cette partie d'analyse peut être abordée même si la partie probabiliste n'est pas terminée.
- **E, Q19–Q21.** Décomposer cette fois au **dernier** passage, compter les chemins de retour dans le plan et appliquer D après avoir pris en compte la parité.

**Difficulté et temps.** Pour cette épreuve de quatre heures sans calculatrice, une répartition possible est de consacrer 30 minutes à A, 70 à B, 45 à C, 40 à D et 40 à E, en gardant 15 minutes de relecture. Q1, Q2, Q5 et Q13 sont des points d'entrée directs. Les questions où un brouillon est particulièrement utile sont Q11 pour l'ordre des pas, Q18 pour le choix des indices et Q21 pour le passage du temps pair au temps quelconque.

## Partie A — Préliminaires

Les coefficients binomiaux serviront à compter des chemins équiprobables. Les comparaisons intégrales serviront dans deux situations distinctes : sommer jusqu'à $n$ une suite de série divergente, ou sommer après $n$ la queue d'une série convergente.

### Q1
> [!INDICATION]
> Chercher, dans le produit des deux facteurs, les paires de monômes qui contribuent au terme de degré $n$.

#### Solution

Dans $(1+X)^{2n}$, le coefficient de degré $n$ est $\binom{2n}{n}$. Pour le retrouver en multipliant deux copies de $(1+X)^n$, on prend le terme de degré $k$ du premier facteur. Le degré imposé dans le second est alors $n-k$, de sorte que la contribution vaut $\binom{n}{k}\binom{n}{n-k}$.

Il reste à sommer pour $0\le k\le n$. Comme choisir $k$ objets revient à désigner les $n-k$ objets écartés, les deux facteurs binomiaux sont égaux :
$$\boxed{\sum_{k=0}^n\binom{n}{k}^2=\binom{2n}{n}}$$

### Q2
> [!INDICATION]
> Écrire le coefficient binomial à l'aide de factorielles. En appliquant Stirling, simplifier séparément les puissances et les facteurs en racine carrée.

#### Solution

La formule de Stirling donne, pour un entier $n$ tendant vers $+\infty$,
$$n!\sim\sqrt{2\pi n}\,(n/e)^n.$$
Il faut l'employer une fois à l'indice $2n$ au numérateur, et mettre son expression à l'indice $n$ **au carré** au dénominateur :
$$\binom{2n}{n}\sim\frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}.$$
Le quotient des puissances vaut $4^n$. Celui des facteurs restants vaut $1/\sqrt{\pi n}$. Ainsi
$$\boxed{\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}}$$
La constante demandée est donc $c=1/\sqrt{\pi}$.

### Q3
> [!INDICATION]
> Pour une fonction décroissante, encadrer son intégrale sur $[k,k+1]$ par les valeurs aux deux extrémités. Choisir ensuite les intervalles à sommer selon que l'on étudie une somme partielle ou un reste.

#### Solution

Posons $g(t)=t^{-\alpha}$, décroissante pour $\alpha>0$. Sur $[k,k+1]$, l'aire sous sa courbe est comprise entre $g(k+1)$ et $g(k)$. Pour $0<\alpha<1$, on obtient ainsi
$$\int_1^{n+1}g(t)\,dt\le\sum_{k=1}^n g(k)\le g(1)+\int_1^n g(t)\,dt.$$
La primitive utile est $t^{1-\alpha}/(1-\alpha)$. Les constantes provenant des bornes inférieures sont négligeables devant $n^{1-\alpha}$, et remplacer $n$ par $n+1$ ne modifie pas l'équivalent. Par encadrement,
$$\boxed{\sum_{k=1}^n\frac1{k^\alpha}\sim\frac{n^{1-\alpha}}{1-\alpha}}$$

Pour $\alpha>1$, c'est au contraire la borne à l'infini qui donne zéro dans le calcul de l'intégrale. On encadre le reste commençant au terme $n+1$ par l'intégrale depuis $n+1$ et celle depuis $n$ :
$$\frac{(n+1)^{1-\alpha}}{\alpha-1}\le\sum_{k=n+1}^{+\infty}g(k)\le\frac{n^{1-\alpha}}{\alpha-1}.$$
Les deux bornes sont équivalentes. Il en résulte
$$\boxed{\sum_{k=n+1}^{+\infty}\frac1{k^\alpha}\sim\frac1{(\alpha-1)n^{\alpha-1}}}$$

### Q4
> [!INDICATION]
> Dans l'intégration par parties, choisir le facteur à dériver de façon à faire apparaître une puissance supplémentaire du logarithme au dénominateur.

> [!INDICATION]
> Pour comparer les deux intégrales, couper l'intervalle en un point fixe $T$. Après $T$, l'un des facteurs $1/\ln t$ peut être rendu uniformément petit.

#### Solution

Dans $I(x)$, on primitive $1$ et on dérive $1/\ln t$, de dérivée $-1/(t(\ln t)^2)$. Le facteur $t$ apporté par la primitive se simplifie. En notant $J(x)=\int_2^x dt/(\ln t)^2$, on trouve
$$I(x)=\frac{x}{\ln x}-\frac{2}{\ln 2}+J(x).$$

Il faut comparer $J$ à $I$, et pas seulement leurs intégrandes en un point. D'abord, $I(x)$ tend vers $+\infty$ : l'intégrande est minoré par $1/\ln x$ sur tout $[2,x]$, donc $I(x)\ge (x-2)/\ln x$. Fixons maintenant $\varepsilon>0$ et choisissons $T$ tel que $1/\ln t\le\varepsilon$ pour $t\ge T$. Pour $x\ge T$,
$$J(x)\le J(T)+\varepsilon\int_T^x\frac{dt}{\ln t}.$$
Après division par $I(x)$, le terme fixe $J(T)/I(x)$ tend vers zéro et le dernier terme est majoré par $\varepsilon$. D'où $J(x)=o(I(x))$. Le terme constant $2/\ln 2$ est lui aussi négligeable devant $I(x)$. En isolant $x/\ln x$ dans l'identité,
$$\boxed{I(x)\sim\frac{x}{\ln x}}$$

> [!METHODE]
> Pour intégrer une relation de négligeabilité, distinguer la partie fixe, qui donne une constante, et la partie mobile, sur laquelle on dispose d'une majoration à $\varepsilon$ près. La divergence de l'intégrale de référence permet d'absorber la constante.

### Q5
> [!INDICATION]
> Spécialiser le binôme généralisé. Pour simplifier le produit obtenu, séparer dans $(2n)!$ les facteurs de rang pair et de rang impair.

#### Solution

Pour tout réel $\alpha$ et pour $|x|<1$, le développement à connaître est
$$(1+x)^\alpha=1+\sum_{n=1}^{+\infty}\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}x^n.$$
Prenons $\alpha=-1/2$ et remplaçons la variable par $-x$. Les $n$ signes moins du produit au numérateur compensent le signe de $(-x)^n$. Le coefficient de $x^n$ est donc
$$\frac{1\cdot3\cdots(2n-1)}{2^n n!}.$$
Or le produit des facteurs pairs de $(2n)!$ vaut $2^n n!$. Le coefficient cherché vaut ainsi $(2n)!/(4^n(n!)^2)$. Cette expression vaut aussi $1$ pour $n=0$. Finalement,
$$\boxed{(1-x)^{-1/2}=\sum_{n=0}^{+\infty}\frac{\binom{2n}{n}}{4^n}x^n\qquad(-1<x<1)}$$

## Partie B — Marches aléatoires, récurrence

$F$ compte tous les passages possibles à l'origine, départ inclus ; $G$ ne compte que le premier retour, lorsqu'il existe. L'indépendance dont on dispose est celle des **pas sur des blocs disjoints**, non celle des positions de la marche.

### Q6
> [!INDICATION]
> À l'intérieur de l'intervalle, utiliser un majorant géométrique. Aux extrémités, chercher pour $G$ un majorant sommable qui ne dépende plus de $x$.

#### Solution

Une probabilité est au plus égale à $1$. Pour $|x|<1$, les termes de $F$ et de $G$ sont donc majorés en valeur absolue par $|x|^n$. Par convergence de la série géométrique, les deux rayons de convergence sont au moins égaux à $1$. Le théorème de dérivation des séries entières assure alors que **$F$ et $G$ sont définies et de classe $C^\infty$ sur $]-1,1[$**.

Pour $G$, on dispose d'une information supplémentaire : un premier retour, s'il existe, ne se produit qu'à un seul instant. Par additivité sur les événements disjoints $\{R=n\}$,
$$\sum_{n=1}^{+\infty}f_n=\mathbb P(R<+\infty).$$
Cette somme est finie. Comme $\sup_{x\in[-1,1]}|f_nx^n|\le f_n$, la série de fonctions converge normalement sur $[-1,1]$. C'est une somme continue sur tout le segment, et l'évaluation en $1$ donne
$$\boxed{G(1)=\mathbb P(R<+\infty)}$$

> [!PIEGE]
> Les événements $\{S_n=0_d\}$, eux, ne sont pas disjoints. La même justification de convergence au bord ne s'applique pas à $F$.

### Q7
> [!INDICATION]
> Fixer la valeur $k$ du premier retour. Dans la condition portant sur $S_n$, séparer la position au temps $k$ de l'accroissement postérieur.

> [!INDICATION]
> Pour appliquer l'indépendance, préciser quels pas déterminent chacun des deux événements.

#### Solution

L'événement $\{R=k\}$ impose que les positions d'indices $1$ à $k-1$ soient non nulles et que $S_k=0_d$. Il est donc déterminé par $X_1,\ldots,X_k$. Sur cet événement, être à l'origine au temps $n$ revient à avoir un accroissement nul entre $k$ et $n$. On a l'égalité d'événements
$$\{S_n=0_d\}\cap\{R=k\}=\{R=k\}\cap\{S_n-S_k=0_d\}.$$
Or $S_n-S_k$ est la somme des $n-k$ pas suivants. Ces pas sont indépendants des précédents et de même loi qu'eux, donc cet accroissement a la loi de $S_{n-k}$. Pour $k=n$, il s'agit de la somme vide, nulle comme $S_0$. Par indépendance,
$$\boxed{\mathbb P(\{S_n=0_d\}\cap\{R=k\})=f_k u_{n-k}}$$

Si $n\ge1$ et $S_n=0_d$, le premier retour est fini et ne dépasse pas $n$. En sommant la relation précédente pour les différentes valeurs, mutuellement exclusives, de $k$, il vient
$$\boxed{u_n=\sum_{k=1}^n f_k u_{n-k}}$$

### Q8
> [!INDICATION]
> Reconnaître dans la somme de Q7 un coefficient de produit de deux séries. Vérifier séparément le degré zéro.

> [!INDICATION]
> Avant de passer à la limite dans le quotient obtenu, contrôler le signe de son dénominateur pour $0\le x<1$.

#### Solution

À l'intérieur de l'intervalle de convergence, les séries sont absolument convergentes et l'on peut effectuer leur produit de Cauchy. Dans $F(x)G(x)$, le coefficient de $x^n$ pour $n\ge1$ est $\sum_{k=1}^n f_k u_{n-k}$, soit $u_n$ par Q7. Le produit n'a pas de terme constant, tandis que dans $F$ ce terme vaut $1$. Ainsi
$$\boxed{F(x)=1+F(x)G(x)}$$
Puisque $G$ commence à l'indice $1$ et que la somme de ses coefficients est au plus $1$, on a $|G(x)|\le |x|$ pour $|x|<1$. On peut donc écrire
$$F(x)=\frac1{1-G(x)}.$$

Notons $\rho$ la probabilité de retour en temps fini. Q6 assure que $G(x)\to\rho$ lorsque $x\to1^-$. **Si $\rho<1$**, la limite de $F$ vaut $1/(1-\rho)$. **Si $\rho=1$**, le dénominateur tend vers zéro par valeurs positives : la limite de $F$ est $+\infty$.

### Q9
> [!INDICATION]
> Plutôt que de faire tendre $x$ vers $1$ dans une somme infinie, choisir une somme finie qui dépasse déjà le seuil demandé au point $1$.

#### Solution

Soit $A>0$. La série des $c_k$ est divergente à termes positifs ou nuls. Il existe donc un rang $N$ pour lequel $\sum_{k=0}^N c_k>A$. Fixons ce rang et considérons le polynôme
$$P_N(x)=\sum_{k=0}^N c_kx^k.$$
L'inégalité $P_N(1)>A$ est stricte. La continuité de $P_N$ donne alors $\alpha\in]0,1[$ tel que $P_N(x)>A$ pour tout $x\in]1-\alpha,1[$. Pour ces $x$, la série entière converge, et chacun de ses termes est positif ou nul. Par conséquent,
$$\sum_{k=0}^{+\infty}c_kx^k\ge P_N(x)>A.$$
Cela pour tout $A>0$ prouve **la limite $+\infty$ en $1^-$**.

> [!METHODE]
> L'ordre des choix est important : fixer le seuil, choisir le rang, puis seulement prendre $x$ proche de $1$. La continuité d'un polynôme suffit ; aucune permutation de deux limites n'est nécessaire.

### Q10
> [!INDICATION]
> Comparer les deux comportements possibles de la série numérique aux deux limites trouvées en Q8. Dans le cas divergent, vérifier l'hypothèse de rayon de Q9.

#### Solution

Si $\sum u_n$ converge, alors, pour $0\le x<1$, tous les termes de $F(x)$ sont majorés par les termes respectifs de cette série numérique. La fonction $F$ ne peut donc pas tendre vers $+\infty$.

Si $\sum u_n$ diverge, la série entière ne converge pas en $1$. Son rayon, au moins égal à $1$ par Q6, est donc exactement $1$. Q9 montre alors que $F(x)$ tend vers $+\infty$ en $1^-$.

Ainsi la divergence est caractérisée par cette limite infinie. Or Q8 identifie précisément le cas correspondant :
$$\boxed{\sum_{n=0}^{+\infty}u_n=+\infty\quad\Longleftrightarrow\quad\mathbb P(R<+\infty)=1}$$

Dans le cas convergent, on peut même calculer la somme : la convergence est normale sur $[-1,1]$ puisque $\sum u_n<+\infty$. La limite en $1^-$ vaut donc $\sum u_n$, soit, par Q8, l'inverse de la probabilité de ne jamais revenir.

### Q11
> [!INDICATION]
> Un site est nouveau si son écart à chacune des positions antérieures est non nul. Écrire ces écarts en commençant par la position immédiatement précédente.

> [!INDICATION]
> Dans quel ordre faut-il lire les $i$ pas pour que ces écarts en soient les sommes partielles ? Comparer la loi du vecteur de pas avant et après ce réordonnement.

#### Solution

Fixons $i\ge1$. Pour décider si $S_i$ est un site nouveau, comparons-le successivement à $S_{i-1},S_{i-2},\ldots,S_0$. Les différences obtenues sont
$$X_i,\quad X_i+X_{i-1},\quad\ldots,\quad X_i+\cdots+X_1.$$
L'événement $\{Y_i=1\}$ exige qu'aucune de ces différences ne soit nulle. Il s'exprime donc en fonction des sommes partielles du vecteur **lu à l'envers**.

Le vecteur $(X_i,\ldots,X_1)$ a la même loi que $(X_1,\ldots,X_i)$ : dans les deux cas, la loi jointe est le produit de $i$ copies de la loi de $X$. La probabilité d'éviter zéro pour toutes les sommes partielles est ainsi la même dans les deux ordres. Dans l'ordre direct, cet événement est exactement $\{R>i\}$. Donc
$$\boxed{\mathbb P(Y_i=1)=r_i}$$

Sur chaque trajectoire, on compte d'abord le site de départ, puis un site de plus à chaque instant où $Y_i=1$. Cela donne $N_n=1+\sum_{i=1}^n Y_i$. Une indicatrice a pour espérance la probabilité de son événement ; par linéarité,
$$\boxed{\mathbb E(N_n)=1+\sum_{i=1}^n r_i}$$

> [!PIEGE]
> Il s'agit d'une égalité de probabilités, pas d'une égalité d'événements. Par exemple, avec les pas successifs $+1,-1,-1$, le site au temps $3$ est nouveau bien que la marche soit revenue en $0$ au temps $2$. On ne change pas le signe des pas dans la preuve : aucune symétrie de leur loi n'est requise.

### Q12
> [!INDICATION]
> Identifier l'intersection de tous les événements $\{R>i\}$, puis reconnaître dans la formule de Q11 une moyenne arithmétique.

#### Solution

Les événements $\{R>i\}$ forment une suite décroissante. Leur intersection signifie que le premier retour ne s'est produit à aucun instant fini. La continuité décroissante d'une probabilité entraîne donc
$$r_i\longrightarrow\mathbb P(R=+\infty).$$
En divisant l'identité de Q11 par $n$, on obtient $1/n$ plus la moyenne des $n$ premiers $r_i$, pour $i$ allant de $1$ à $n$. Le premier terme tend vers zéro et, par le théorème de Cesàro, la moyenne a la même limite que $r_i$. Finalement,
$$\boxed{\frac{\mathbb E(N_n)}n\longrightarrow\mathbb P(R=+\infty)}$$

Si le retour est presque sûr, ce résultat dit seulement que $\mathbb E(N_n)=o(n)$. Pour obtenir un équivalent non nul, il faudra déterminer **à quelle vitesse** $r_i$ décroît.

## Partie C — Les marches de Bernoulli sur $\mathbb Z$

Pour les pas $+1$ et $-1$, la position est entièrement déterminée par le nombre de pas positifs. Le passage de $F$ à $G$ évite en revanche d'avoir à dénombrer directement les chemins qui reviennent **pour la première fois** à un instant prescrit.

### Q13
> [!INDICATION]
> Si $j$ des $m$ pas sont positifs, exprimer la position finale en fonction de $j$ et de $m$. Quand peut-elle être nulle ?

#### Solution

Avec $j$ pas positifs et $m-j$ pas négatifs, la position est $2j-m$. Elle a donc la parité de $m$, ce qui exclut un retour en temps impair :
$$\boxed{\mathbb P(S_{2n+1}=0)=0}$$
Pour $m=2n$, la condition de retour impose $j=n$. On choisit les $n$ instants des pas positifs parmi $2n$ ; les autres pas sont alors imposés. Par indépendance, chaque telle suite a la probabilité $p^n q^n$. En sommant,
$$\boxed{\mathbb P(S_{2n}=0)=\binom{2n}{n}(pq)^n}$$
Pour $n=0$, on retrouve bien la probabilité $1$ de partir de l'origine.

### Q14
> [!INDICATION]
> Comparer la série formée avec les coefficients de Q13 à celle de Q5. Attention à la puissance de $x$ associée au temps $2n$.

> [!INDICATION]
> Une fois $G$ obtenue, traiter séparément sa valeur limite en $1$ et ses coefficients. Pour ces derniers, dériver et chercher à réutiliser $F$.

#### Solution

En raison de la parité, seuls les termes pairs restent dans $F$ :
$$F(x)=\sum_{n=0}^{+\infty}\frac{\binom{2n}{n}}{4^n}(4pqx^2)^n.$$
L'argument $4pqx^2$ est strictement inférieur à $1$ pour $|x|<1$, car $4pq\le(p+q)^2=1$. D'après Q5, $F(x)=1/\sqrt{1-4pqx^2}$. En isolant $G$ dans la relation de Q8,
$$\boxed{G(x)=1-\sqrt{1-4pqx^2}}$$

**Masse à l'infini.** $G$ est continue en $1$, et la probabilité de ne jamais revenir est $1-G(1)$. La limite donne $\sqrt{1-4pq}$ ; or $1-4pq=(p-q)^2$. Par conséquent,
$$\boxed{\mathbb P(R=+\infty)=|p-q|}$$

**Masses aux temps finis.** Les $f_{2n+1}$ sont nuls, puisqu'un premier retour est en particulier un passage à l'origine. Pour calculer les masses paires, dérivons à l'intérieur de l'intervalle de convergence :
$$G'(x)=4pqxF(x).$$
À gauche, le coefficient de degré $2n-1$ vaut $2n f_{2n}$ ; à droite, il vaut $4pq\,u_{2n-2}$. Pour $n\ge1$, la formule de Q13 conduit donc à
$$f_{2n}=\frac{2}{n}\binom{2n-2}{n-1}(pq)^n.$$
Le rapport des coefficients $\binom{2n}{n}$ et $\binom{2n-2}{n-1}$ vaut $2(2n-1)/n$. On en déduit la forme utile pour la suite :
$$\boxed{f_{2n}=\frac{\binom{2n}{n}}{2n-1}(pq)^n\qquad(n\ge1)}$$
Ces masses, les masses impaires nulles et la masse à l'infini décrivent toute la loi de $R$. Au premier instant possible, on retrouve bien $f_2=2pq$, correspondant aux deux ordres de deux pas opposés.

### Q15
> [!INDICATION]
> Après avoir estimé la masse à un instant pair, écrire la probabilité de non-retour comme un reste de série. Vérifier d'abord s'il y a une masse à l'infini à ajouter.

> [!INDICATION]
> Distinguer l'indice du temps pair et le nombre de pas réellement effectués avant de sommer la probabilité de non-retour.

#### Solution

Ici $(pq)^n=4^{-n}$. Dans la formule de $f_{2n}$, le coefficient binomial normalisé par $4^n$ est équivalent à $1/\sqrt{\pi n}$, d'après Q2. Le facteur $1/(2n-1)$ est équivalent à $1/(2n)$. Ainsi
$$\boxed{\mathbb P(R=2n)\sim\frac1{2\sqrt{\pi}\,n^{3/2}}}$$

Q14 donne une masse nulle à l'infini. Puisqu'il n'y a pas de retour impair, dépasser $2m$ ou dépasser $2m+1$ ont la même probabilité ; on a
$$r_{2m}=\sum_{k=m+1}^{+\infty} f_{2k}.$$
On peut sommer l'équivalent sur ce reste : pour $m$ assez grand, tous les termes après $m$ sont encadrés par le terme de comparaison multiplié par $1-\varepsilon$ et par $1+\varepsilon$. Or Q3 avec $\alpha=3/2$ donne un reste de $\sum k^{-3/2}$ équivalent à $2/\sqrt m$. Par suite,
$$r_{2m}\sim\frac1{\sqrt{\pi m}}.$$

Pour un instant arbitraire $i$, prendre $m=\lfloor i/2\rfloor$ donne $r_i=r_{2m}$ et $m\sim i/2$. Il vient donc
$$r_i\sim\sqrt{\frac{2}{\pi}}\,i^{-1/2}.$$
Cette fois on somme **jusqu'à** $n$. La somme de $i^{-1/2}$ diverge et est équivalente à $2\sqrt n$ par Q3 ; les termes initiaux fixes ne contribuent pas à l'équivalent. Avec Q11, on conclut :
$$\boxed{\mathbb E(N_n)\sim\sqrt{\frac{8n}{\pi}}}$$

> [!METHODE]
> La loi ponctuelle, la queue de la loi et l'espérance des sites correspondent ici à trois opérations différentes : lire un coefficient, sommer un reste, sommer des probabilités de non-retour. Le passage du temps $2m$ au temps $i$ introduit un facteur $\sqrt{2}$ qu'une sommation directe sur les seuls indices pairs ferait perdre.

## Partie D — Un résultat asymptotique

On quitte provisoirement les probabilités. La donnée est une somme pondérée égale à $1$ à chaque rang. La décroissance des $a_k$ permet de les remplacer par une valeur commune sur une partie bien choisie des indices.

### Q16
> [!INDICATION]
> À l'indice $n$, chercher le plus petit des $a_k$ qui interviennent dans la somme.

> [!INDICATION]
> À l'indice $m$, écrire le terme sous la forme $b_j a_{m-j}$. Jusqu'à quel indice $j$ peut-on majorer le second facteur par $a_n$ ?

#### Solution

La convolution au rang $n$ s'écrit $\sum_{j=0}^n b_j a_{n-j}=1$. Pour chacun des termes, $n-j\le n$, donc $a_{n-j}\ge a_n$. La positivité des $b_j$ permet de minorer la somme par $a_n B_n$. Comme $B_n>0$,
$$\boxed{a_n\le\frac1{B_n}}$$

Pour obtenir l'autre inégalité, il faut cette fois **majorer** la convolution, au rang $m>n$. Séparons deux groupes :

- Si $0\le j\le m-n$, on a $m-j\ge n$, d'où $a_{m-j}\le a_n$. Le poids total de ces termes est $B_{m-n}$.
- Si $m-n<j\le m$, la borne $a_{m-j}\le a_0$ suffit. Le poids de ce second groupe est $B_m-B_{m-n}$.

En réunissant les deux majorations dans la convolution de somme $1$, on obtient
$$\boxed{1\le a_n B_{m-n}+a_0(B_m-B_{m-n})}$$

### Q17
> [!INDICATION]
> Viser un encadrement du produit $a_nB_n$. Pour la borne inférieure, isoler $a_n$ dans la deuxième inégalité de Q16 avant de remplacer les facteurs par leurs limites.

#### Solution

La première inégalité de Q16 donne déjà $a_nB_n\le1$. Pour $n$ assez grand, on a $m_n>n$ ; posons $h_n=m_n-n$. La seconde inégalité donne
$$a_nB_{h_n}\ge 1-a_0(B_{m_n}-B_{h_n}).$$
L'hypothèse sur la différence assure que le membre de droite tend vers $1$. Pour revenir au produit visé, multiplions par le nombre positif $B_n/B_{h_n}$. Ce facteur tend lui aussi vers $1$ par la première hypothèse. On obtient l'encadrement
$$\frac{B_n}{B_{h_n}}\bigl(1-a_0(B_{m_n}-B_{h_n})\bigr)\le a_nB_n\le1.$$
Par passage à la limite, $a_nB_n\to1$, c'est-à-dire
$$\boxed{a_n\sim\frac1{B_n}}$$

### Q18
> [!INDICATION]
> Commencer par déterminer l'ordre de $B_n$. Pour la condition portant sur la différence de deux sommes partielles, revenir en revanche aux termes $b_k$.

> [!INDICATION]
> Si $h_n=m_n-n$, la différence à contrôler contient $n$ termes après $h_n$. Chercher un $h_n$ grand devant $n$, mais dont le logarithme reste équivalent à celui de $n$.

#### Solution

La série harmonique diverge et ses sommes partielles sont équivalentes à $\ln n$, par comparaison avec l'intégrale de $1/t$. Puisque $b_n\sim C/n$ avec des termes positifs, on peut sommer les équivalents :
$$B_n\sim C\ln n.$$
En effet, les termes de rang assez grand sont encadrés entre $(1-\varepsilon)C/k$ et $(1+\varepsilon)C/k$, et la somme d'un nombre fixé de premiers termes est négligeable devant $\ln n$.

Pour construire les indices, observons que $B_{h_n}\sim B_n$ ne demande ici que $\ln h_n\sim\ln n$. On peut donc agrandir $n$ d'un facteur logarithmique. Prenons, pour $n\ge2$,
$$h_n=\lfloor n\ln n\rfloor,\qquad m_n=h_n+n.$$
On a $h_n\sim n\ln n$, et $\ln(n\ln n)=\ln n+\ln\ln n$ est équivalent à $\ln n$. La première condition de Q17 est satisfaite.

Pour la seconde condition, chacun des $n$ indices strictement compris après $h_n$ et jusqu'à $m_n$ est au moins égal à $h_n+1$. Comme $b_k\le2C/k$ pour $k$ assez grand, on a pour $n$ grand
$$0\le\sum_{k=h_n+1}^{h_n+n}b_k\le\frac{2Cn}{h_n+1}.$$
Cette borne tend vers zéro car $h_n/n\to+\infty$. Q17 donne maintenant $a_n\sim1/B_n$, soit
$$\boxed{a_n\sim\frac1{C\ln n}}$$

> [!PIEGE]
> On ne peut pas soustraire deux équivalents de sommes partielles pour obtenir le contrôle de leur différence. C'est la majoration des $n$ termes de la tranche qui prouve que sa masse tend vers zéro. À l'inverse, un choix trop grand comme $h_n=n^2$ contrôlerait la tranche mais doublerait l'ordre logarithmique au sens où $B_{h_n}/B_n\to2$.

## Partie E — La marche aléatoire simple sur $\mathbb Z^2$ : un théorème d’Erdös et Dvoretzky

La première identité de cette partie vaut pour toute marche du sujet. Ce n'est qu'après l'avoir établie qu'on spécialise les pas au réseau carré pour calculer explicitement le poids des retours.

### Q19
> [!INDICATION]
> Partitionner les trajectoires selon une visite particulière à l'origine avant ou au temps $n$. Ne pas oublier que le départ est lui-même une visite.

> [!INDICATION]
> Quel choix de visite impose, pour les pas qui suivent, une condition de non-retour plutôt qu'une condition de retour ?

#### Solution

Sur la portion de trajectoire d'indices $0$ à $n$, considérons le **dernier** indice $L$ de passage à l'origine. Il est bien défini même si la marche n'est jamais revenue : dans ce cas il vaut $0$.

Fixons un indice déterministe $k\in\{0,\ldots,n\}$. Pour que $L=k$, il faut et il suffit que $S_k=0_d$ et qu'aucune des sommes partielles du bloc $X_{k+1},\ldots,X_n$ ne soit nulle. La première condition dépend des pas jusqu'à $k$, la seconde des pas suivants. Ces conditions sont donc indépendantes. La seconde a la probabilité qu'une marche neuve ne revienne pas pendant $n-k$ pas, soit $r_{n-k}$. Par conséquent,
$$\mathbb P(L=k)=u_k r_{n-k}.$$
Pour $k=n$, la condition sur le bloc vide est certaine, conformément à $r_0=1$. En sommant les probabilités de toutes les valeurs de $L$, il vient
$$\boxed{1=\sum_{k=0}^n u_k r_{n-k}}$$
À l'indice $n=0$, cette identité est encore vraie puisque $u_0r_0=1$.

> [!METHODE]
> Au premier retour (Q7), le préfixe du chemin est contraint et la suite doit simplement aboutir à l'origine. Au dernier passage (Q19), le préfixe doit seulement aboutir à l'origine et la suite doit l'éviter. L'indépendance se justifie dans les deux cas en fixant l'indice de coupure.

### Q20
> [!INDICATION]
> Pour revenir au point de départ, quels nombres de pas doivent être égaux dans les quatre directions ? Classer les chemins selon le nombre de pas vers l'est.

> [!INDICATION]
> Pour une classe donnée, compter les ordres des pas, puis chercher dans ce nombre le carré d'un coefficient binomial auquel appliquer Q1.

#### Solution

Supposons qu'un chemin de longueur $2n$ revienne à l'origine après avoir fait $k$ pas vers l'est. L'abscisse finale étant nulle, il a fait $k$ pas vers l'ouest. Il reste $2(n-k)$ pas verticaux et, pour annuler l'ordonnée finale, il faut $n-k$ pas dans chacun des deux sens.

Pour $k$ fixé, on dispose donc de quatre types de pas avec effectifs imposés. Le nombre de suites est le nombre de permutations de $2n$ objets divisé par les factorielles des quatre effectifs :
$$\frac{(2n)!}{(k!)^2((n-k)!)^2}=\binom{2n}{n}\binom{n}{k}^2.$$
Chaque chemin de retour appartient à une seule classe. En sommant de $k=0$ à $k=n$, Q1 fournit un nouveau facteur $\binom{2n}{n}$. Le nombre total de chemins de retour est donc $\binom{2n}{n}^2$. Comme les $4^{2n}$ suites de pas sont équiprobables,
$$\boxed{u_{2n}=\left(\frac{\binom{2n}{n}}{4^n}\right)^2}$$

**Autre lecture du carré.** Les coordonnées initiales d'un pas $(U,V)$ ne sont pas indépendantes : si le pas est horizontal, sa composante verticale est nulle. En revanche, $(U+V,U-V)$ est uniforme sur $\{-1,1\}^2$. Dans ces deux nouvelles coordonnées, les composantes sont indépendantes, et les couples restent indépendants d'un pas à l'autre. Un retour correspond au retour simultané des deux marches de Bernoulli symétriques ainsi obtenues, ce qui explique le carré de la probabilité unidimensionnelle.

### Q21
> [!INDICATION]
> Avant d'appliquer D, regarder la parité de la somme des coordonnées. Peut-on prendre directement toute la suite des $u_n$ pour la suite positive de Q18 ?

> [!INDICATION]
> Écrire l'identité de Q19 à un temps pair et réindexer les termes non nuls. Vérifier la positivité, la décroissance requise et la valeur de la constante de comparaison.

> [!INDICATION]
> L'application de D ne donne pas encore l'espérance. Revenir aux probabilités de non-retour à tous les instants, puis chercher dans A l'intégrale qui estime leur somme.

#### Solution

**Réindexer.** La somme des coordonnées part de zéro et varie de $1$ ou de $-1$ à chaque pas. Au temps impair elle ne peut donc valoir zéro, et a fortiori la marche ne peut être à l'origine. Ainsi $u_{2j+1}=0$. De même, aucun premier retour ne se produit entre les conditions $R>2j$ et $R>2j+1$, si bien que $r_{2j}=r_{2j+1}$.

Au temps $2n$, l'identité de Q19 ne garde que les termes d'indice pair :
$$1=\sum_{j=0}^n u_{2j}\,r_{2(n-j)}.$$
Posons $b_j=u_{2j}$ et $a_j=r_{2j}$. On a la convolution de D à tout rang, rang zéro inclus. Les $b_j$ sont strictement positifs par Q20. Les $a_j$ sont décroissants puisque les événements de non-retour s'emboîtent ; ils sont strictement positifs puisque $2j$ pas successifs vers l'est, par exemple, évitent tout retour.

**Estimer le non-retour.** Dans Q20, le quotient $\binom{2j}{j}/4^j$ est équivalent à $1/\sqrt{\pi j}$ par Q2. Après élévation au carré,
$$b_j\sim\frac1{\pi j}.$$
La constante $C$ de Q18 est donc $1/\pi$, et Q18 fournit
$$a_j\sim\frac{\pi}{\ln j}.$$
Pour un temps quelconque $i$, la parité donne $r_i=a_{\lfloor i/2\rfloor}$. Or $\ln\lfloor i/2\rfloor\sim\ln i$ : contrairement à ce qui se produit pour une racine carrée, le passage du demi-indice à l'indice ne modifie pas la constante devant l'inverse du logarithme. Ainsi
$$r_i\sim\frac{\pi}{\ln i}.$$

**Sommer.** On ne commence la somme de comparaison qu'à $i=2$, ce qui ne change pas l'équivalent. Comme $t\mapsto1/\ln t$ est décroissante sur $[2,+\infty[$, on a
$$\int_2^{n+1}\frac{dt}{\ln t}\le\sum_{i=2}^n\frac1{\ln i}\le\frac1{\ln2}+\int_2^n\frac{dt}{\ln t}.$$
Les deux bornes sont équivalentes à $n/\ln n$ par Q4. La somme diverge, ce qui permet de sommer les équivalents positifs des $r_i$. En reportant dans Q11,
$$\boxed{\mathbb E(N_n)\sim\frac{\pi n}{\ln n}}$$

## Bilan

| Marche | Équivalent de $\mathbb P(R>n)$ | Équivalent de $\mathbb E(N_n)$ |
|---|---|---|
| Droite, $p\ne q$ | $\lvert p-q\rvert$ | $\lvert p-q\rvert n$ |
| Droite, $p=q=1/2$ | $\sqrt{2/(\pi n)}$ | $\sqrt{8n/\pi}$ |
| Plan, quatre voisins équiprobables | $\pi/\ln n$ | $\pi n/\ln n$ |

Trois méthodes sont réutilisables. **Pour compter des sites**, introduire l'indicatrice de première visite et lire les pas en sens inverse, sans supposer les positions indépendantes. **Pour décomposer un chemin**, choisir entre premier retour et dernier passage selon la contrainte souhaitée sur le bloc final. **Pour obtenir un équivalent**, distinguer la masse ponctuelle de sa queue et vérifier à quels indices s'applique le résultat d'analyse : en dimension deux, c'est la convolution aux temps pairs qui fait apparaître la bonne constante.
