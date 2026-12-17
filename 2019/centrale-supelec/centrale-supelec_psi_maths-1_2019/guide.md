# Centrale-Supélec PSI — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème pose une question de probabilité : après plusieurs tirages qui modifient le contenu de l'urne, comment trouver la loi du nombre de boules blanches ? La difficulté tient au fait que les tirages ne sont pas indépendants. Le sujet propose de compter les suites de **boules numérotées**, plutôt que les seules suites de couleurs. L'équilibre de l'urne rend alors possible le passage du comptage aux probabilités.

| Partie | Questions | Travail principal |
|---|---|---|
| I — Résultats préliminaires | Q1–Q6 | Construire une série entière par une équation différentielle ; transformer une série géométrique par dérivations. |
| II — Modèle particulier de Pólya | Q7–Q11 | Conditionner par la composition avant le dernier tirage et reconnaître une loi à partir de son polynôme générateur. |
| III — Urne équilibrée | Q12–Q21 | Passer des historiques aux polynômes, puis justifier la dérivation de leur série génératrice. |
| IV — Modèle général de Pólya | Q22–Q28 | Développer une solution donnée d'une équation aux dérivées partielles et identifier ses coefficients. |
| V — Urne de Friedman | Q29–Q39 | Extraire une probabilité par développement limité et la convertir en un effectif de permutations. |

**Organisation des quatre heures.** Une répartition possible est de consacrer 35 minutes à I, 30 à II, 60 à III, 50 à IV et 55 à V, en gardant 10 minutes de relecture. Les justifications analytiques de Q20 et Q24 demandent plus de soin que les calculs d'exemples. En cas de blocage, Q12–Q17 et Q33–Q38 restent accessibles par dénombrement. Les résultats de III peuvent être admis en V : il n'est pas nécessaire d'avoir résolu l'équation de IV pour aborder les permutations.

## Partie I — Résultats préliminaires

La partie construit les deux outils analytiques du problème. Pour le premier, c'est l'unicité d'une solution d'équation différentielle qui identifiera la somme ; pour le second, c'est la dérivation de la série géométrique qui fera apparaître les puissances de l'indice.

**I.A — Développement de la puissance réelle**

### Q1
> [!INDICATION]
> Revenir à la définition d'une puissance d'exposant réel par l'exponentielle et le logarithme. Après dérivation, chercher une relation ne faisant intervenir que la fonction et sa dérivée.

#### Solution

Pour une base positive $y$, on définit $y^{-\alpha}$ comme $\exp(-\alpha\ln y)$. Il faut donc ici $1-x>0$ : le domaine de cette définition est **$D=]-\infty,1[$**. La fonction y est même de classe $C^\infty$ par composition.

En dérivant, le signe de l'exposant et celui de la dérivée de $1-x$ se compensent :
$$f_\alpha'(x)=\alpha(1-x)^{-\alpha-1}.$$
On reconnaît l'équation linéaire
$$\boxed{(1-x)y'=\alpha y.}$$
Pour la solution $f_\alpha$, la valeur initiale en zéro est $1$.

> [!PIEGE]
> On cherche ici le domaine commun pour un exposant réel quelconque. Les prolongements propres à certains exposants, comme le polynôme obtenu pour $\alpha=-2$, ne permettent pas d'utiliser une base négative pour tout $\alpha$.

### Q2
> [!INDICATION]
> Construire d'abord la série du membre de droite, sans supposer que $f_\alpha$ est développable en série entière.

> [!INDICATION]
> Comparer deux coefficients consécutifs. Utiliser une première fois la relation pour la convergence, une seconde fois pour calculer la dérivée de la somme.

#### Solution

**Théorème de Cauchy linéaire.** Sur un intervalle $I$, soient $A,B$ deux fonctions continues. Pour toute condition $y(x_0)=y_0$ avec $x_0\in I$, il existe une unique solution de classe $C^1$ sur tout $I$ de l'équation $y'=A(x)y+B(x)$.

Notons $c_n=L_n(\alpha)/n!$. Dans le produit définissant $L_{n+1}(\alpha)$, le facteur supplémentaire est $\alpha+n$. Ainsi,
$$(n+1)c_{n+1}=(\alpha+n)c_n.$$
Si $\alpha=-q$ avec $q\in\mathbb N$, ce facteur s'annule au rang $q$ et les coefficients suivants sont tous nuls. Sinon le quotient $|c_{n+1}/c_n|$ tend vers $1$, de sorte que le rayon de la série est $1$. Dans tous les cas sa somme $S$ est définie sur $]-1,1[$ et on peut y dériver terme à terme. On calcule
$$
\begin{aligned}
S'(x)&=\sum_{n\ge0}(n+1)c_{n+1}x^n\\
&=\sum_{n\ge0}n c_nx^n+\alpha S(x)\\
&=xS'(x)+\alpha S(x).
\end{aligned}
$$
On a donc deux solutions $S$ et $f_\alpha$ de $y'=\alpha y/(1-x)$, avec la même valeur $1$ en zéro. Le coefficient de $y$ est continu sur l'intervalle considéré. L'unicité donne
$$\boxed{(1-x)^{-\alpha}=\sum_{n=0}^\infty L_n(\alpha)\frac{x^n}{n!}\qquad(-1<x<1).}$$

> [!METHODE]
> Calculer des coefficients de Taylor ne suffit pas à prouver que leur série représente une fonction. Une fois la convergence établie, vérifier un même problème de Cauchy pour la somme et la fonction évite d'avoir à estimer un reste de Taylor.

### Q3
> [!INDICATION]
> Dans le produit de deux monômes, quelles paires d'indices donnent le degré $n$ ? Distinguer ensuite le rayon garanti du rayon exact.

#### Solution

Si $A(x)=\sum_{n\ge0}a_nx^n$ et $B(x)=\sum_{n\ge0}b_nx^n$, leur produit de Cauchy est la série $\sum_{n\ge0}c_nx^n$ obtenue en regroupant les produits $a_kx^k b_jx^j$ selon $k+j=n$ :
$$\boxed{c_n=\sum_{k=0}^n a_kb_{n-k}.}$$
Soient $R_A,R_B$ les rayons respectifs. La série produit a pour rayon au moins $\min(R_A,R_B)$. Pour $|x|$ strictement inférieur à ce minimum, les séries convergent absolument et le théorème du produit de Cauchy donne $\sum_{n\ge0}c_nx^n=A(x)B(x)$.

> [!PIEGE]
> Le rayon du produit peut être plus grand que le minimum : multiplier la série géométrique par $1-x$ donne un polynôme.

### Q4
> [!INDICATION]
> Chercher une opération sur les fonctions de Q2 qui corresponde à l'addition des exposants. Identifier les coefficients de $x^n$, avant de revenir aux $L_n$.

#### Solution

Quand $|x|<1$, la base $1-x$ est positive et $f_{\alpha+\beta}(x)=f_\alpha(x)f_\beta(x)$. La Q2 développe le membre de gauche en puissances de $x$. Pour celui de droite, la Q3 s'applique sur le même intervalle. L'unicité du développement donne
$$\frac{L_n(\alpha+\beta)}{n!}=\sum_{k=0}^n\frac{L_k(\alpha)L_{n-k}(\beta)}{k!(n-k)!}.$$
Le coefficient binomial vient donc des factorielles, et non d'un facteur supplémentaire dans le produit de Cauchy. Après multiplication par $n!$,
$$\boxed{L_n(\alpha+\beta)=\sum_{k=0}^n\binom nk L_k(\alpha)L_{n-k}(\beta).}$$

**I.B — Séries des puissances d'entiers**

### Q5
> [!INDICATION]
> Vérifier l'indice de départ de la série géométrique, puis dériver son expression rationnelle.

#### Solution

La série géométrique de raison $x$ et de premier terme $1$ a pour somme $1/(1-x)$ lorsque $|x|<1$. Ici il manque le terme d'indice zéro :
$$\boxed{\sum_{p=1}^\infty x^p=\frac{x}{1-x}.}$$
La somme est dérivable terme à terme à l'intérieur de l'intervalle de convergence. La dérivée du quotient donne
$$\boxed{\sum_{p=1}^\infty p x^{p-1}=\frac1{(1-x)^2}.}$$

### Q6
> [!INDICATION]
> Chercher une opération sur $x^p$ qui multiplie ce monôme par $p$ sans changer son exposant.

> [!INDICATION]
> Appliquer cette opération à la forme rationnelle au rang $n$. Vérifier le degré du nouveau numérateur ; traiter l'unicité séparément.

#### Solution

Posons $S_n(x)=\sum_{p\ge1}p^nx^p$. Pour $n$ fixé, le quotient $(p+1)^n/p^n$ tend vers $1$, donc le rayon vaut $1$. L'opération $h\mapsto xh'$ transforme $x^p$ en $p x^p$. En particulier, la Q5 donne $S_1(x)=x/(1-x)^2$ : le premier numérateur est $R_1=X$.

Supposons maintenant la représentation acquise au rang $n\ge1$. La dérivation terme à terme donne
$$
\begin{aligned}
S_{n+1}(x)&=xS_n'(x)\\
&=\frac{x\big((1-x)R_n'(x)+(n+1)R_n(x)\big)}{(1-x)^{n+2}}.
\end{aligned}
$$
On construit donc
$$\boxed{R_{n+1}(X)=X\big((1-X)R_n'(X)+(n+1)R_n(X)\big).}$$
Le contenu de la parenthèse est de degré au plus $n$, donc $R_{n+1}$ est bien de degré au plus $n+1$. Cela achève la récurrence d'existence. Pour l'unicité, si deux polynômes conviennent, leur différence s'annule pour tout $x\in]-1,1[$ : c'est le polynôme nul.

> [!METHODE]
> L'opérateur $x\,\mathrm d/\mathrm dx$ est utile quand une série contient les deux facteurs $p^n$ et $x^p$. Il fait monter l'exposant de $p$ d'une unité à chaque application, sans décaler les puissances de $x$.

## Partie II — Un modèle particulier d'urne de Pólya

À chaque tirage, le nombre de boules augmente d'une unité, mais le nombre de blanches n'augmente que si la boule tirée est blanche. On passe d'abord d'une loi à la suivante par conditionnement ; l'écriture avec $g_n$ rassemble ensuite toutes les probabilités en une seule identité.

### Q7
> [!INDICATION]
> Dessiner les deux branches issues de chaque composition : sur une branche, noter la probabilité du tirage ; à son extrémité, noter le nombre de blanches après l'ajout.

#### Solution

Au départ, il y a une boule de chaque couleur. Le premier tirage laisse une blanche ou en donne deux, avec la même probabilité $1/2$.

Avant le deuxième tirage, il y a trois boules. À partir d'une blanche, on reste à une avec probabilité $2/3$ ; à partir de deux blanches, on passe à trois avec probabilité $2/3$. Les deux extrêmes ont donc chacun la masse $1/3$, et la valeur médiane aussi. Avant le troisième tirage, chacun des états $j=1,2,3$ a la masse $1/3$. Il contribue à l'état $j$ avec le facteur $(4-j)/4$ et à l'état $j+1$ avec le facteur $j/4$. Les quatre masses sont ainsi les composantes du vecteur $(3,1+2,2+1,3)/12$.

| Variable | Probabilités non nulles | Polynôme générateur |
|---|---|---|
| $X_1$ | $1/2$ pour $k=1,2$ | $g_1(t)=(t+t^2)/2$ |
| $X_2$ | $1/3$ pour $k=1,2,3$ | $g_2(t)=(t+t^2+t^3)/3$ |
| $X_3$ | $1/4$ pour $k=1,2,3,4$ | $g_3(t)=(t+t^2+t^3+t^4)/4$ |

> [!PIEGE]
> $X_n$ compte les blanches dans l'urne, pas les tirages blancs. Le terme de plus bas degré est ici en $t$, et non un terme constant.

### Q8
> [!INDICATION]
> Fixer la valeur finale $k$ et chercher tous ses prédécesseurs possibles. Le dénominateur des probabilités de transition se compte avant le tirage.

#### Solution

Après $n-1$ tirages, l'urne a $2+(n-1)=n+1$ boules. Deux événements disjoints peuvent aboutir à $k$ blanches :

- il y en avait $k-1$ et l'on tire une des $k-1$ blanches ;
- il y en avait $k$ et l'on tire une des $n+1-k$ noires.

En multipliant dans chaque cas la probabilité de l'état antérieur par la probabilité de transition puis en additionnant, on obtient, avec $p_{n,k}=\mathbb P(X_n=k)$,
$$\boxed{p_{n,k}=\frac{k-1}{n+1}p_{n-1,k-1}+\frac{n+1-k}{n+1}p_{n-1,k}.}$$
La convention $p_{n-1,j}=0$ pour un état impossible permet la même écriture aux extrémités. Elle évite de conditionner effectivement par un événement de probabilité nulle.

### Q9
> [!INDICATION]
> Multiplier l'égalité de Q8 par $t^k$ et sommer. Pour reconnaître une dérivée, comparer les puissances de $t$ avec celles de $g_{n-1}'$.

#### Solution

Les fonctions génératrices sont des polynômes, donc les manipulations de sommes ne posent pas de problème de convergence. Dans la contribution d'un tirage blanc, le décalage $j=k-1$ donne
$$
\begin{aligned}
\sum_{k\ge1}(k-1)p_{n-1,k-1}t^k
&=\sum_{j\ge0}j p_{n-1,j}t^{j+1}\\
&=t^2g_{n-1}'(t).
\end{aligned}
$$
Dans la contribution d'un tirage noir, il n'y a pas de décalage : la somme de $(n+1-k)p_{n-1,k}t^k$ vaut $(n+1)g_{n-1}(t)-tg_{n-1}'(t)$. Après division par $n+1$, il vient
$$\boxed{g_n(t)=g_{n-1}(t)+\frac{t^2-t}{n+1}g_{n-1}'(t).}$$

> [!METHODE]
> Un facteur $k$ dans une récurrence de probabilités conduit à $t\,\mathrm d/\mathrm dt$ dans la fonction génératrice. Un décalage supplémentaire du degré apporte un autre facteur $t$.

### Q10
> [!INDICATION]
> Utiliser Q9 par récurrence. Dans le polynôme obtenu, isoler le terme de plus haut degré : il n'a pas les mêmes contributions que les termes intérieurs.

#### Solution

La formule proposée au rang zéro donne bien $g_0(t)=t$. Admettons au rang précédent que $g_{n-1}$ est la somme des monômes $t$ à $t^n$, chacun de coefficient $1/n$. En remplaçant dans Q9 et en chassant les dénominateurs, on obtient
$$n(n+1)g_n(t)=(n+1)\sum_{j=1}^nt^j-\sum_{j=1}^njt^j+\sum_{j=1}^njt^{j+1}.$$
Pour $1\le k\le n$, les contributions en $t^k$ sont $n+1$, $-k$ et $k-1$ ; la dernière est bien nulle pour $k=1$. Leur somme vaut $n$. Pour $k=n+1$, il ne reste que le terme $j=n$ de la dernière somme, de coefficient $n$. Il n'y a aucun autre monôme. On a donc prouvé l'hérédité :
$$\boxed{g_n(t)=\frac{1}{n+1}\sum_{k=1}^{n+1}t^k.}$$
Il s'agit d'une identité polynomiale, valable aussi en $t=1$, où le membre de droite vaut bien $1$.

### Q11
> [!INDICATION]
> Lire la probabilité de chaque valeur dans le coefficient correspondant. Pour la moyenne, repérer les deux extrémités du support.

#### Solution

Par définition de la fonction génératrice, les $n+1$ valeurs de $1$ à $n+1$ ont toutes probabilité $1/(n+1)$ et les autres ont probabilité nulle. **$X_n$ est uniforme sur $\{1,\ldots,n+1\}$.** Son espérance est la moyenne d'une progression arithmétique :
$$\boxed{\mathbb E(X_n)=\frac{n+2}{2}.}$$
On retrouve aussi cette valeur par symétrie entre les couleurs, puisque le total final de $n+2$ boules est déterministe.

## Partie III — Modèle général d'urne équilibrée

Une issue retient désormais le numéro de la boule à chaque tirage. Deux issues peuvent ainsi avoir la même suite de couleurs et la même composition finale. Le polynôme $P_n$ compte les issues avec leur multiplicité ; il ne donne des probabilités qu'après division par leur nombre total.

### Q12
> [!INDICATION]
> Le premier tirage est forcé. Pour chacune des possibilités du deuxième tirage, écrire le contenu numéroté de l'urne avant de lister les troisièmes tirages.

#### Solution

Le tirage $B_0$ ajoute $N_0$. Si l'on tire ensuite $B_0$, l'urne devient $\{B_0,N_0,N_1\}$. Si l'on tire $N_0$, elle devient $\{B_0,B_1,N_0\}$. Il reste à appliquer une dernière fois la règle « ajouter une boule de la couleur opposée ».

| Issue | Blanches après le troisième tirage |
|---|---|
| $(B_0,B_0,B_0)$ | $1$ |
| $(B_0,B_0,N_0)$ | $2$ |
| $(B_0,B_0,N_1)$ | $2$ |
| $(B_0,N_0,B_0)$ | $2$ |
| $(B_0,N_0,B_1)$ | $2$ |
| $(B_0,N_0,N_0)$ | $3$ |

Chaque chemin a la probabilité $1\cdot(1/2)\cdot(1/3)$ car il y a successivement une, deux, puis trois boules avant les tirages. Les trois probabilités demandées sont donc
$$\boxed{\bigl(\mathbb P(X_3=1),\mathbb P(X_3=2),\mathbb P(X_3=3)\bigr)=\tfrac16(1,4,1).}$$

> [!PIEGE]
> Les issues $(B_0,B_0,N_0)$ et $(B_0,B_0,N_1)$ ne comptent pas pour une seule issue. À l'inverse, traiter toutes les suites de couleurs comme équiprobables donnerait une loi fausse.

### Q13
> [!INDICATION]
> Pour chaque ligne du tableau, former le monôme dont les deux exposants sont les effectifs finaux. Regrouper les monômes identiques.

#### Solution

Il reste quatre boules à la fin de chaque historique. Si l'exposant de $u$ est $j$, celui de $v$ est donc $4-j$. La ligne qui aboutit à une blanche apporte $uv^3$ ; les quatre lignes qui aboutissent à deux blanches apportent chacune $u^2v^2$ ; la dernière apporte $u^3v$. On trouve
$$\boxed{P_3(u,v)=uv^3+4u^2v^2+u^3v.}$$
Deux contrôles sont immédiats : chaque monôme a degré total $4$ et $P_3(1,1)=6$, nombre d'issues listées.

### Q14
> [!INDICATION]
> À un niveau fixé de l'arbre des tirages, demander combien de choix numérotés partent de chaque sommet. Utiliser l'hypothèse d'équilibre précisément à cette étape.

#### Solution

Écrivons $T=a_0+b_0$. Il faut $T>0$, sinon l'expérience ne peut pas commencer. Quel que soit le tirage, la boule tirée est remise et l'on ajoute exactement $s$ boules. Juste avant le tirage numéro $j+1$, le nombre de choix est donc $T_j=T+sj$, même si les couleurs présentes dépendent du passé.

Notons $M_n$ le nombre d'historiques de longueur $n$, avec $M_0=1$ pour l'historique vide. Chaque historique de longueur $j$ a $T_j$ prolongements distincts. Par multiplication,
$$M_n=\prod_{j=0}^{n-1}(T+sj).$$
Pour $s>0$, sortir $s$ de chaque facteur fait apparaître les $n$ facteurs consécutifs de $L_n(T/s)$ :
$$\boxed{\operatorname{card}(\Omega_n)=s^n L_n(T/s).}$$
Pour $s=0$, ce dernier écrit n'a pas de sens, mais le produit reste valide : il vaut $T^n$.

### Q15
> [!INDICATION]
> Compter les issues ne suffit pas pour calculer une probabilité par quotient. Vérifier d'abord la probabilité d'un historique donné en suivant ses tirages successifs.

#### Solution

Fixons une issue $\omega$. Sachant que ses $j$ premières boules ont été tirées, la prochaine boule spécifiée est bien présente et elle est choisie parmi $T_j$ boules. La formule des probabilités composées donne
$$
\begin{aligned}
\mathbb P(\{\omega\})&=\prod_{j=0}^{n-1}\frac1{T_j}\\
&=\frac1{M_n}.
\end{aligned}
$$
Le produit ne dépend pas de $\omega$. L'événement $X_n=k$ réunit exactement les issues dont le nombre final $b(\omega)$ de blanches vaut $k$. Par équiprobabilité,
$$\boxed{\mathbb P(X_n=k)=\frac{\operatorname{card}\{\omega\in\Omega_n:b(\omega)=k\}}{\operatorname{card}(\Omega_n)}.}$$

> [!PIEGE]
> L'équiprobabilité des historiques n'est pas l'indépendance des tirages. Pour calculer la probabilité du chemin, on multiplie ici des probabilités **conditionnelles**.

### Q16
> [!INDICATION]
> Pour ne compter que les blanches, que faut-il substituer à la variable des noires ? Pour l'espérance, chercher une évaluation de la dérivée de la fonction génératrice.

#### Solution

Dans $P_n(t,1)$, le facteur qui comptait les noires devient $1$. Chaque issue donne $t^{b(\omega)}$ ; ainsi le coefficient de $t^k$ est le nombre d'issues où $X_n=k$. La Q15 permet de le normaliser :
$$\boxed{g_n(t)=\frac{P_n(t,1)}{M_n}.}$$
En dérivant $\sum_k\mathbb P(X_n=k)t^k$ et en prenant $t=1$, on obtient $\sum_k k\mathbb P(X_n=k)$, exactement l'espérance. Le dénominateur étant constant,
$$\boxed{\mathbb E(X_n)=g_n'(1)=\frac{\partial_uP_n(1,1)}{M_n}.}$$

> [!METHODE]
> Pour un polynôme de dénombrement à plusieurs variables, remplacer un marqueur par $1$ revient à ne plus distinguer la quantité correspondante. Dériver par rapport à un marqueur avant de l'évaluer en $1$ pondère au contraire chaque issue par cette quantité.

### Q17
> [!INDICATION]
> Partir d'un seul monôme $u^iv^j$. Combien de prolongements blancs représente un historique de cette composition, et quel est leur nouveau monôme ?

> [!INDICATION]
> Une dérivation fait apparaître $i$ ou $j$, mais diminue aussi un exposant. Compenser cette diminution lors de la multiplication qui traduit les ajouts de boules.

#### Solution

Fixons un historique dont le poids est $u^iv^j$. Il y a $i$ choix de la prochaine boule si elle est blanche. Dans chacun, la composition devient $(i+a,j+b)$ : leur poids total est $i u^{i+a}v^{j+b}$. C'est précisément
$$u^{a+1}v^b\,\partial_u(u^iv^j).$$
De même, il y a $j$ choix noirs de composition finale $(i+c,j+d)$. Leur poids total est $u^cv^{d+1}\partial_v(u^iv^j)$. Ces formules incluent les cas où l'une des couleurs manque, puisque la dérivée correspondante est alors nulle.

Chaque historique à $n+1$ tirages a un unique préfixe de longueur $n$. En sommant une fois et une seule tous les prolongements, on obtient
$$\boxed{P_{n+1}=u^{a+1}v^b\,\partial_uP_n+u^cv^{d+1}\,\partial_vP_n.}$$

### Q18
> [!INDICATION]
> Trouver une borne indépendante de $u,v$ pour un monôme, puis multiplier par le nombre d'issues. Ne pas oublier le $n!$ de la série définissant $H$.

#### Solution

Sur le domaine proposé, $u$ et $v$ sont tous deux inférieurs à $2$. Le poids $u^iv^j$ est donc majoré par $2^{i+j}$. Or $i+j=T_n=T+sn$ : connaître le degré **total** du monôme suffit, sans connaître la loi des couleurs. La somme contient $M_n$ poids, si bien que
$$\frac{|P_n(u,v)|}{n!}\le C_n,\qquad C_n=\frac{2^{T_n}M_n}{n!}.$$
La relation $M_{n+1}=T_nM_n$ de Q14 donne le quotient
$$\frac{C_{n+1}}{C_n}=2^s\frac{T+sn}{n+1}.$$
Sa limite vaut $2^s s$. Pour $s>0$, prenons **$\rho=1/(2^s s)$**. Si $|x|\le r<\rho$, la série numérique $\sum C_n r^n$ converge par d'Alembert. Elle assure la convergence absolue de la série définissant $H$ en tout point de $D_\rho$, et même une convergence normale sur ces sous-domaines. Pour $s=0$, la limite du quotient est nulle : on peut choisir n'importe quel $\rho>0$.

### Q19
> [!INDICATION]
> Quelle variable joue le rôle de variable de série entière ? Fixer les deux autres et appliquer le théorème correspondant à l'intérieur du rayon.

#### Solution

Une fois $u$ et $v$ fixés, les nombres $P_n(u,v)/n!$ sont les coefficients d'une série entière ordinaire en $x$. La Q18 garantit un rayon au moins égal à $\rho$. Le théorème de dérivation des séries entières s'applique donc pour $|x|<\rho$ :
$$
\begin{aligned}
\partial_xH(x,u,v)&=\sum_{j=1}^\infty P_j(u,v)\frac{x^{j-1}}{(j-1)!}\\
&=\sum_{n=0}^\infty P_{n+1}(u,v)\frac{x^n}{n!}.
\end{aligned}
$$
**La dérivation en $x$ décale l'indice des polynômes d'une unité.** C'est l'intérêt de la normalisation par les factorielles.

### Q20
> [!INDICATION]
> Cette fois, la variable de dérivation est dans les coefficients de la série en $x$. Utiliser le théorème de dérivation d'une série de fonctions, plutôt que celui de Q19.

> [!INDICATION]
> Pour majorer la dérivée d'un monôme, séparer le cas où son exposant de $u$ est nul. Dans l'autre cas, tenir compte du nouveau degré total et du facteur apporté par la dérivation.

#### Solution

Fixons $x,v$ et considérons les termes de la série comme fonctions de $u$. Ils sont de classe $C^1$. Pour un monôme $u^iv^j$ de $P_n$, la dérivée est nulle si $i=0$. Si $i\ge1$, elle vaut $i u^{i-1}v^j$. Le facteur $i$ ne dépasse pas $T_n$ et le nouveau degré est $T_n-1$, donc cette dérivée est majorée par $T_n2^{T_n-1}$ sur tout $]0,2[^2$.

Choisissons $r$ tel que $|x|\le r<\rho$. En sommant sur les $M_n$ issues, on obtient, avec $C_n$ défini en Q18,
$$\left|\frac{x^n}{n!}\partial_u P_n(u,v)\right|\le \frac{T_n}{2} C_n r^n.$$
La série des majorants converge : le facteur supplémentaire $T_n$ a deux termes consécutifs de quotient tendant vers $1$, ce qui ne modifie pas la limite strictement inférieure à $1$ dans le critère de d'Alembert. La série des dérivées converge donc uniformément en $u$. La série initiale converge en particulier en $u=1$, par Q18. Les hypothèses du théorème de dérivation terme à terme sont réunies et
$$\boxed{\partial_uH(x,u,v)=\sum_{n=0}^\infty\partial_uP_n(u,v)\frac{x^n}{n!}.}$$

> [!PIEGE]
> La convergence simple de la série initiale ne permet pas à elle seule d'échanger somme et dérivée en $u$. C'est la majoration de la série **des dérivées** qui fournit ici la justification manquante.

### Q21
> [!INDICATION]
> Évaluer la série initiale à $x=0$. Pour l'équation, comparer la série décalée de Q19 avec la récurrence de Q17.

#### Solution

À $x=0$, tous les termes d'indice strictement positif s'annulent. Le terme d'indice zéro décrit bien l'urne initiale :
$$\boxed{H(0,u,v)=u^{a_0}v^{b_0}.}$$
Pour $|x|<\rho$, la dérivée en $x$ est la somme des $P_{n+1}x^n/n!$. Remplaçons $P_{n+1}$ dans chaque terme par la combinaison de dérivées de Q17. Les facteurs $u^{a+1}v^b$ et $u^cv^{d+1}$ ne dépendent pas de $n$. Par Q20 et par le résultat admis pour $v$, les deux séries restantes sont les dérivées partielles de $H$. On trouve
$$\boxed{\partial_xH=u^{a+1}v^b\partial_uH+u^cv^{d+1}\partial_vH.}$$

## Partie IV — Modèle général d'une urne de Pólya

Dans cette partie, une boule ne renforce que sa propre couleur. La fonction $G$ solution de l'équation est donnée : il n'est pas demandé de trouver une méthode générale de résolution des équations aux dérivées partielles. L'objectif est de prouver que ses coefficients sont les dénombrements cherchés.

On note $T=a_0+b_0>0$. Les expressions de l'énoncé qui divisent par $a$ concernent $a>0$. Si $a=0$, aucune composition ne change et $X_n=a_0$ à tout rang.

### Q22
> [!INDICATION]
> Pour appliquer Q2 aux deux facteurs, il faut contrôler la valeur absolue de leurs arguments, et pas seulement vérifier les inégalités définissant $U$.

> [!INDICATION]
> Attribuer un indice à chacun des deux développements. Pour le coefficient de rang $n$, la somme des deux indices doit valoir $n$.

#### Solution

Écrivons $\alpha=a_0/a$, $\beta=b_0/a$ et $\gamma=\alpha+\beta$. On peut choisir $\rho=1/(a2^a)$ : sur $D_\rho$, on a $|axu^a|<1$ et $|axv^a|<1$. Ces deux bornes impliquent aussi l'inclusion $D_\rho\subset U$.

Le premier facteur de puissance négative a pour développement
$$(1-axu^a)^{-\alpha}=\sum_{k\ge0}L_k(\alpha)a^k u^{ak}\frac{x^k}{k!}.$$
Le second s'écrit de même avec $\beta,v$ à la place de $\alpha,u$. Les séries étant absolument convergentes, leur produit se calcule par Q3. Le terme d'indice $k$ du premier facteur doit être multiplié par le terme d'indice $n-k$ du second pour contribuer au coefficient de $x^n$. Il reste à remettre le facteur initial $u^{a_0}v^{b_0}$ et à passer du coefficient de $x^n$ à celui de $x^n/n!$. Cela donne
$$\boxed{Q_n(u,v)=a^n\sum_{k=0}^n\binom nk L_k(\alpha)L_{n-k}(\beta)u^{a_0+ak}v^{b_0+a(n-k)}.}$$
Les exposants de $u$ et de $v$ sont entiers naturels, même si $\alpha$ et $\beta$ ne le sont pas. On a bien le développement en polynômes demandé :
$$G(x,u,v)=\sum_{n\ge0}Q_n(u,v)\frac{x^n}{n!}.$$

> [!METHODE]
> Le degré total fournit un contrôle du calcul : après $n$ tirages, il doit y avoir $T+an$ boules. C'est exactement la somme des deux exposants de chaque monôme obtenu.

### Q23
> [!INDICATION]
> Reprendre la distinction de Q19 entre la variable de développement et les variables qui figurent dans les coefficients.

#### Solution

Pour $u,v$ fixés dans $]0,2[$, la Q22 fournit une série entière en $x$ convergente sur $]-\rho,\rho[$. Sa somme $G$ y est dérivable terme à terme. En décalant les indices de la série dérivée comme en Q19, on obtient
$$\boxed{\partial_xG(x,u,v)=\sum_{n=0}^\infty Q_{n+1}(u,v)\frac{x^n}{n!}.}$$
Le libellé mentionne « l'expression de $H$ ». À ce stade, la série dont on connaît la somme $G$ a pour coefficients les $Q_n$, et non encore les $P_n$. La Q25 permettra de les remplacer sans changer la dérivée.

### Q24
> [!INDICATION]
> Pour reprendre la preuve de Q20 sans supposer déjà $Q_n=P_n$, il faut connaître la somme des coefficients des monômes de $Q_n$. Évaluer $Q_n$ en $(1,1)$ et reconnaître une formule de la partie I.

#### Solution

Dans Q22, $\alpha$ et $\beta$ sont positifs ou nuls ; tous les coefficients de $Q_n$ sont donc positifs ou nuls. Leur somme s'obtient en posant $u=v=1$. La Q4 puis la Q14, appliquée avec $s=a$, donnent
$$
\begin{aligned}
Q_n(1,1)&=a^n\sum_{k=0}^n\binom nk L_k(\alpha)L_{n-k}(\beta)\\
&=a^n L_n(\gamma)\\
&=M_n.
\end{aligned}
$$
Comme le degré total est $T_n=T+an$, la dérivée de chaque monôme de coefficient $1$ est majorée en valeur absolue par $T_n2^{T_n-1}$. En rétablissant les coefficients et en les additionnant,
$$|\partial_uQ_n(u,v)|\le M_nT_n2^{T_n-1}.$$
Multipliée par $r^n/n!$, cette borne forme le terme d'une série convergente pour $0<r<1/(a2^a)$, exactement comme en Q20. Sur $|x|\le r$, la série des dérivées en $u$ converge donc normalement, et la série initiale converge par Q22. Il s'ensuit que
$$\boxed{\partial_uG(x,u,v)=\sum_{n=0}^\infty \partial_uQ_n(u,v)\frac{x^n}{n!}.}$$
Là aussi, il s'agit d'abord de la série de $G$. La comparaison avec la série de $H$ ne doit pas intervenir dans la preuve de la majoration.

### Q25
> [!INDICATION]
> Deux fonctions solutions d'une même équation aux dérivées partielles ne sont pas automatiquement égales. Chercher plutôt une relation qui détermine chacun de leurs coefficients à partir du précédent.

#### Solution

L'équation satisfaite par $G$ est admise. Remplaçons-y les trois dérivées par leurs séries, en utilisant Q23, Q24 et l'hypothèse analogue en $v$. Pour chaque $u,v$ fixés dans $]0,2[$, il s'agit alors d'une égalité de séries entières en $x$. L'identification des coefficients de $x^n/n!$ donne
$$Q_{n+1}(u,v)=u^{a+1}\partial_u Q_n(u,v)+v^{a+1}\partial_v Q_n(u,v).$$
Cette relation entre polynômes est valable partout : une différence polynomiale nulle sur $]0,2[^2$ est nulle identiquement, en appliquant deux fois le résultat sur les racines d'un polynôme en une variable.

Le terme initial de la série de $G$ est $Q_0(u,v)=u^{a_0}v^{b_0}$. Ainsi $Q_0=P_0$, et la récurrence précédente est précisément celle des $P_n$ lorsque $b=c=0$ et $a=d$. L'égalité à un rang entraîne celle au rang suivant :
$$\boxed{Q_n=P_n\qquad(n\ge0).}$$
Les séries étant convergentes sur le domaine choisi, **leurs sommes $G$ et $H$ y coïncident**. Les séries dérivées en Q23 et Q24 sont donc aussi celles obtenues à partir de $H$.

### Q26
> [!INDICATION]
> Passer du polynôme de dénombrement au polynôme de probabilités comme en Q16. Examiner le monôme dont le degré correspond à $k$ renforcements blancs.

#### Solution

Si $k$ tirages blancs ont eu lieu, ils ont ajouté $ak$ blanches aux $a_0$ initiales. C'est ce que traduit l'exposant $a_0+ak$ dans $Q_n(t,1)$. Les différents $k$ donnent des puissances distinctes car $a>0$. Dans le polynôme $P_n(t,1)=Q_n(t,1)$, le coefficient de cette puissance est
$$a^n\binom nk L_k(\alpha)L_{n-k}(\beta).$$
Pour obtenir la probabilité, on divise par le nombre total d'issues $M_n=a^nL_n(\alpha+\beta)$ :
$$\boxed{\mathbb P(X_n=a_0+ak)=\binom nk\frac{L_k(\alpha)L_{n-k}(\beta)}{L_n(\alpha+\beta)}\qquad(0\le k\le n).}$$
Toutes les autres valeurs ont probabilité nulle. La Q4 permet de vérifier directement que la somme des masses vaut $1$. La formule accepte aussi une couleur initialement absente : $L_j(0)=0$ pour tout $j\ge1$.

### Q27
> [!INDICATION]
> Identifier les trois paramètres du modèle particulier. Écrire les produits $L_j$ obtenus comme des factorielles avant de simplifier le coefficient binomial.

#### Solution

La partie II commence avec une blanche et une noire et ajoute une boule de la couleur tirée. Ainsi $a_0=b_0=a=1$, de sorte que $\alpha=\beta=1$. Au numérateur de Q26 apparaissent $L_k(1)=k!$ et $L_{n-k}(1)=(n-k)!$, et au dénominateur $L_n(2)=(n+1)!$. On a donc
$$
\begin{aligned}
\mathbb P(X_n=1+k)&=\binom nk\frac{k!(n-k)!}{(n+1)!}\\
&=\frac1{n+1}.
\end{aligned}
$$
Le degré est $1+k$, où $k$ parcourt les entiers de $0$ à $n$. En sommant les monômes pondérés de ces probabilités, on retrouve
$$\boxed{g_n(t)=\frac1{n+1}\sum_{j=1}^{n+1}t^j.}$$

### Q28
> [!INDICATION]
> D'après Q16, quels coefficients faut-il extraire pour calculer les espérances ? Former la série qui les contient en dérivant $H$ par rapport au bon marqueur.

> [!INDICATION]
> Comparer la dérivée ainsi obtenue en $(u,v)=(1,1)$ à la dérivée en $x$ au même point. Q19 permet d'interpréter le décalage d'indice.

#### Solution

On cherche $\partial_uP_n(1,1)$ pour le diviser par $M_n$. Ces quantités sont les coefficients de $x^n/n!$ dans $\partial_uH(x,1,1)$ par Q20. Pour calculer cette dernière fonction, on utilise $H=G$. Dans le produit de Q22, la dérivée du facteur dépendant de $u$ se simplifie en
$$\partial_u\big[u^{a_0}(1-axu^a)^{-\alpha}\big]=a_0u^{a_0-1}(1-axu^a)^{-\alpha-1}.$$
En effet, en factorisant $a_0u^{a_0-1}(1-axu^a)^{-\alpha-1}$ dans les deux termes de la dérivée du produit, il reste $(1-axu^a)+axu^a$. Après multiplication par le facteur dépendant de $v$ et évaluation en $(1,1)$, il vient
$$\partial_uH(x,1,1)=a_0(1-ax)^{-\gamma-1}.$$
D'autre part $H(x,1,1)=(1-ax)^{-\gamma}$, donc $\partial_xH(x,1,1)=T(1-ax)^{-\gamma-1}$. La première dérivée est $a_0/T$ fois la seconde. La Q19 identifie dans cette seconde série le coefficient $P_{n+1}(1,1)=M_{n+1}$. Par conséquent,
$$\partial_uP_n(1,1)=\frac{a_0}{T}M_{n+1}.$$
Pour finir, $M_{n+1}/M_n=T+an$. La Q16 donne
$$\boxed{\mathbb E(X_n)=\frac{a_0}{T}(T+an).}$$

> [!METHODE]
> Interpréter le résultat en divisant par le total déterministe $T+an$ : la proportion de blanches varie au hasard, mais son espérance reste la proportion initiale. Pour une seule couleur présente au départ, la formule redonne bien la composition certaine.

## Partie V — Urne de Friedman et montées de permutations

La règle change : on ajoute maintenant la couleur **opposée**. La série admise donne accès aux probabilités par un calcul de coefficients. Un algorithme d'insertion reliera ensuite une composition finale à une statistique de permutation ; il faudra garder les deux zéros du bord jusqu'à la dernière étape.

**V.A — Loi du nombre de boules blanches**

### Q29
> [!INDICATION]
> Appliquer Q6 au quotient des deux variables. Une fois le dénominateur simplifié, vérifier qu'il ne reste pas de puissances négatives dans les monômes. Penser au rang qui n'était pas couvert par Q6.

#### Solution

Pour $0<u<v$, le réel $z=u/v$ est strictement compris entre zéro et un. Au rang $n\ge1$, on peut donc remplacer $\sum_{p\ge1}p^nz^p$ par $R_n(z)/(1-z)^{n+1}$. Or $1-z=(v-u)/v$, de sorte que
$$(v-u)^{n+1}\sum_{p\ge1}p^n z^p=v^{n+1}R_n(u/v).$$
Il ne suffit pas de dire que $R_n$ est un polynôme car son argument est un quotient. Écrivons $R_n(X)=\sum_{j=0}^n r_{n,j}X^j$ grâce à la borne de degré de Q6. La dernière expression devient
$$\boxed{\sum_{j=0}^n r_{n,j}u^jv^{n+1-j}.}$$
Tous les exposants sont entiers naturels, d'où le caractère polynomial. Si $n=0$, on utilise directement la somme géométrique de Q5 : le résultat est $(v-u)z/(1-z)=u$.

Par identification dans la série admise pour $H$, on obtient ainsi les polynômes $P_n$. En particulier, pour $n\ge1$ et $0<t<1$, on a $P_n(t,1)=R_n(t)$ ; le passage à $g_n$ demande encore la division par $n!$, nombre d'issues.

### Q30
> [!INDICATION]
> Factoriser la première puissance de $t$ qui peut apparaître dans la queue. Pour utiliser la notation $O$, il reste à trouver une borne indépendante de $t$ pour le facteur restant.

#### Solution

Posons $j=p-(n+1)$. La somme à estimer est exactement
$$t^{n+1}(1-t)^{n+1}\sum_{j=0}^\infty(n+1+j)^nt^j.$$
L'entier $n$ est fixé. Pour $0<t\le1/2$, la dernière série est majorée par $\sum_{j\ge0}(n+1+j)^n2^{-j}$, qui converge par d'Alembert. Le facteur $(1-t)^{n+1}$ est lui aussi borné. Il existe donc une constante indépendante de $t$ qui majore la valeur absolue de la somme divisée par $t^{n+1}$. C'est précisément
$$\boxed{\sum_{p=n+1}^\infty p^nt^p(1-t)^{n+1}=O(t^{n+1})\qquad(t\to0^+).}$$

> [!PIEGE]
> Chacun des termes est d'ordre au moins $n+1$, mais il y en a une infinité. L'extraction de $t^{n+1}$ doit être suivie d'un contrôle de la somme restante.

### Q31
> [!INDICATION]
> Grâce à Q30, travailler avec un produit de deux polynômes à la précision demandée. Pour retrouver le coefficient de $t^m$, écrire l'équation liant les deux indices du produit.

#### Solution

La Q30 donne, quand $t$ tend vers zéro par valeurs positives,
$$n!\,g_n(t)=\left(\sum_{p=1}^np^nt^p\right)(1-t)^{n+1}+O(t^{n+1}).$$
Développons le deuxième facteur par la formule du binôme. Pour obtenir $t^m$, on prend $t^p$ dans le premier et $t^k$ dans le second avec $p=m-k$. Pour $1\le m\le n$, la contrainte $1\le p\le n$ revient à $0\le k\le m-1$. Le coefficient correspondant est donc la somme des produits $(m-k)^n(-1)^k\binom{n+1}{k}$ sur cet intervalle. Les termes de degré supérieur à $n$ peuvent être inclus dans le reste. On obtient
$$\boxed{g_n(t)=\frac1{n!}\sum_{m=1}^n\left(\sum_{k=0}^{m-1}(-1)^k\binom{n+1}{k}(m-k)^n\right)t^m+O(t^{n+1}).}$$
Il n'y a pas de terme constant. Comme $g_n$ est un polynôme, le développement obtenu à droite détermine ses coefficients jusqu'au degré $n$ et vaut aussi à gauche de zéro.

### Q32
> [!INDICATION]
> Revenir à la définition probabiliste du coefficient de $t^m$. Vérifier jusqu'à quelle valeur le nombre de blanches peut monter, compte tenu du premier tirage.

#### Solution

Par définition, $g_n(t)=\sum_j\mathbb P(X_n=j)t^j$. Le premier tirage ajoute une noire et laisse donc une seule blanche. Chacun des $n-1$ tirages suivants en ajoute zéro ou une. On a ainsi $1\le X_n\le n$ : le développement précédent contient tous les coefficients utiles. En y lisant celui de $t^m$, pour $1\le m\le n$, il vient
$$\boxed{\mathbb P(X_n=m)=\frac1{n!}\sum_{k=0}^{m-1}(-1)^k\binom{n+1}{k}(m-k)^n.}$$
Pour vérifier le décalage d'indice, prenons $n=3$ et $m=2$ : le numérateur vaut $2^3-4\cdot1^3=4$, en accord avec les quatre issues de Q12.

**V.B — Montées d'une permutation**

### Q33
> [!INDICATION]
> L'insertion ne change pas toutes les comparaisons. Isoler le seul couple qui disparaît et examiner les deux couples qui le remplacent.

#### Solution

Avant l'insertion, on comparait $u_i$ à $u_{i+1}$. Après l'insertion, $u_i<a$ est une montée et $a>u_{i+1}$ une descente, puisque $a$ est plus grand que tous les termes en place. Les comparaisons ailleurs dans la suite sont inchangées. Il faut donc ajouter une montée et une descente, **puis retrancher le type du couple disparu**.

| Couple initial | Variation du nombre de montées | Variation du nombre de descentes |
|---|---|---|
| $u_i<u_{i+1}$ | $0$ | $+1$ |
| $u_i>u_{i+1}$ | $+1$ | $0$ |

Il suffit ici que les deux termes voisins soient distincts. Cela restera vrai dans l'algorithme avec deux zéros : les zéros sont aux deux extrémités, jamais voisins.

### Q34
> [!INDICATION]
> Classer les permutations de trois éléments selon les deux comparaisons successives. Dans le polynôme, distinguer la liste des coefficients de la liste des degrés qui les portent.

#### Solution

Il y a $3!=6$ permutations. Seule la suite totalement décroissante n'a aucune montée, et seule la suite totalement croissante en a deux. En listant les six suites, on obtient :

| $m$ | Suites | $A_{3,m}$ |
|---|---|---|
| $0$ | $(3,2,1)$ | $1$ |
| $1$ | $(1,3,2)$, $(2,1,3)$, $(2,3,1)$, $(3,1,2)$ | $4$ |
| $2$ | $(1,2,3)$ | $1$ |

Pour tout autre entier $m$, $A_{3,m}=0$. Par Q13, $P_3(X,1)=X+4X^2+X^3$. On retrouve les effectifs $1,4,1$, mais avec un **décalage de un** : $A_{3,m}$ est le coefficient de $X^{m+1}$, et non de $X^m$. La Q38 expliquera ce décalage.

### Q35
> [!INDICATION]
> Que devient l'ordre de la suite si chaque comparaison a le même sens ? Combien y a-t-il de comparaisons entre voisins dans un mot de longueur $n$ ?

#### Solution

Une permutation sans montée est nécessairement strictement décroissante. Comme elle contient tous les entiers de $1$ à $n$, elle est imposée : $(n,n-1,\ldots,1)$. Avec $n-1$ montées, toutes les comparaisons vont au contraire en croissant, imposant $(1,2,\ldots,n)$. Enfin, une suite de $n$ termes a $n-1$ couples voisins, donc ne peut pas avoir $n$ montées ou davantage.

Ainsi, **les deux valeurs extrêmes $A_{n,0}$ et $A_{n,n-1}$ valent $1$ ; tous les $A_{n,m}$ pour $m\ge n$ valent $0$**. Les indices négatifs ont également un effectif nul.

### Q36
> [!INDICATION]
> Avant chaque insertion, reparcourir la suite actuelle de gauche à droite en ne numérotant que les couples du sens demandé. Les couples avec un zéro du bord participent au comptage.

#### Solution

Le premier tirage initialise la construction. Ensuite le numéro $p$ d'une boule désigne le couple de rang $p+1$ parmi les montées pour une blanche, ou parmi les descentes pour une noire. Voici les couples retenus avant leur remplacement :

| Étape | Tirage | Couple choisi | Suite obtenue |
|---|---|---|---|
| $1$ | $B_0$ | Initialisation | $(0,1,0)$ |
| $2$ | $B_0$ | $0<1$ | $(0,2,1,0)$ |
| $3$ | $N_1$ | $1>0$ | $(0,2,1,3,0)$ |
| $4$ | $N_0$ | $2>1$ | $(0,2,4,1,3,0)$ |
| $5$ | $B_2$ | $1<3$ | $(0,2,4,1,5,3,0)$ |

Par exemple, à l'étape $3$ il faut passer la descente $2>1$ pour choisir la deuxième descente $1>0$. À la fin seulement, on retire les deux zéros :
$$\boxed{\sigma(\omega)=(2,4,1,5,3).}$$

### Q37
> [!INDICATION]
> Quel terme a nécessairement été inséré en dernier ? L'enlever permet de voir dans quel couple il avait été inséré.

> [!INDICATION]
> Lire le rang du couple dans la suite **après suppression**, en conservant ses deux zéros. Les tirages ainsi découverts sont dans l'ordre chronologique inverse.

#### Solution

Partons de $(0,7,1,3,6,5,4,2,0)$. L'entier $7$ a séparé ses voisins $0$ et $1$. Une fois $7$ retiré, le couple $0<1$ est la première montée : le dernier tirage est donc $B_0$. Répétons l'opération en supprimant le maximum du mot courant.

| Entier supprimé | Mot restant, zéros compris | Couple restauré et rang | Tirage retrouvé |
|---|---|---|---|
| $7$ | $(0,1,3,6,5,4,2,0)$ | $0<1$, montée 1 | $B_0$ |
| $6$ | $(0,1,3,5,4,2,0)$ | $3<5$, montée 3 | $B_2$ |
| $5$ | $(0,1,3,4,2,0)$ | $3<4$, montée 3 | $B_2$ |
| $4$ | $(0,1,3,2,0)$ | $3>2$, descente 1 | $N_0$ |
| $3$ | $(0,1,2,0)$ | $1<2$, montée 2 | $B_1$ |
| $2$ | $(0,1,0)$ | $1>0$, descente 1 | $N_0$ |

Le mot restant correspond au premier tirage obligatoire $B_0$. On part de ce tirage et on lit la dernière colonne du bas vers le haut :
$$\boxed{\omega=(B_0,N_0,B_1,N_0,B_2,B_2,B_0).}$$

> [!METHODE]
> Pour inverser un algorithme d'insertion, identifier une trace certaine de sa dernière opération. Ici, ce n'est pas la place du dernier terme de la liste qui renseigne, mais la place du plus grand entier.

### Q38
> [!INDICATION]
> Chercher d'abord un invariant pour la suite **avec** les zéros. Comparer l'effet d'un tirage sur les deux couleurs avec l'effet de l'insertion sur les deux types de comparaisons.

#### Solution

Juste après le premier tirage, l'urne contient une blanche et une noire ; $(0,1,0)$ contient une montée et une descente. Montrons que, dans la suite avec ses bords, le nombre de montées reste égal au nombre de blanches et celui de descentes au nombre de noires.

- Tirer blanc fait insérer le maximum dans une montée. D'après Q33, le nombre de montées ne change pas et celui de descentes augmente de un. Dans l'urne, on garde le nombre de blanches et on ajoute une noire.
- Tirer noir fait insérer le maximum dans une descente. Le nombre de descentes reste inchangé, le nombre de montées augmente de un ; c'est cette fois une blanche qui entre dans l'urne.

Les deux égalités sont ainsi conservées à chaque tirage. Le passage à la permutation supprime le couple initial $0<\sigma(1)$, toujours une montée, et le couple final $\sigma(n)>0$, toujours une descente. Les comparaisons intérieures ne changent pas. On conclut que
$$\boxed{\text{nombre de montées de }\sigma(\omega)=X_n(\omega)-1.}$$

> [!PIEGE]
> Le sens choisi pour l'insertion est celui de la couleur tirée, mais le nouveau couple **supplémentaire** est du sens opposé. C'est compatible avec un ajout dans l'urne de la couleur opposée.

### Q39
> [!INDICATION]
> Nommer séparément le nombre de montées visé et le nombre de blanches correspondant. Utiliser ensuite l'équiprobabilité pour passer de la probabilité à un nombre de permutations.

#### Solution

Fixons $m$ entre $0$ et $n-1$, où $m$ désigne le nombre de montées. Par Q38, le nombre correspondant de blanches est $m+1$, qui varie bien de $1$ à $n$. La bijection admise identifie l'ensemble de ces permutations et l'événement $\{X_n=m+1\}$. Comme chaque issue a probabilité $1/n!$,
$$A_{n,m}=n!\,\mathbb P(X_n=m+1).$$
Dans Q32, il faut donc remplacer l'indice de la loi par $m+1$. La borne supérieure de la somme devient $m$, et la factorielle disparaît :
$$\boxed{A_{n,m}=\sum_{k=0}^{m}(-1)^k\binom{n+1}{k}(m+1-k)^n\qquad(0\le m\le n-1).}$$
Ces effectifs sont les **nombres eulériens**. Pour $m=0$, le seul terme est $1$. Pour $n=3$ et $m=1$, la formule redonne $4$, cette fois comme effectif et non comme probabilité.

## Bilan

Trois passages résument la méthode du sujet :

1. **De l'urne au dénombrement.** Avant de calculer un quotient de cardinaux, préciser l'issue élémentaire et vérifier son poids. Le total déterministe à chaque rang rend les suites de boules numérotées équiprobables ; il ne rend pas les tirages indépendants.
2. **Du dénombrement à l'analyse.** Le marqueur $u$ compte les blanches et $v$ les noires ; la variable $x$ compte les tirages avec le poids $1/n!$. Dériver en $u$ extrait une multiplicité, tandis que dériver en $x$ fait passer au rang suivant. Ces deux dérivations n'ont pas la même justification analytique.
3. **De la loi aux permutations.** L'invariant le plus simple concerne la suite encadrée par les zéros. Les enlever explique ensuite le décalage de un, et la multiplication par $n!$ transforme la probabilité en effectif.

Pour contrôler un calcul, vérifier le degré total de $P_n$, sa valeur $M_n$ en $(1,1)$ et la normalisation $g_n(1)=1$. Du côté des permutations, un contrôle supplémentaire consiste à renverser l'ordre d'une suite : ses montées deviennent des descentes, d'où la symétrie $A_{n,m}=A_{n,n-1-m}$.
