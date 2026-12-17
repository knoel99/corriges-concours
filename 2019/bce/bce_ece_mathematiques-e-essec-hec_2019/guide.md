# BCE ECE — Mathématiques E (ESSEC-HEC) 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve du 30 avril 2019 dure **quatre heures, sans calculatrice**. L’exercice d’algèbre et le problème de probabilités peuvent être abordés séparément. La numérotation de chacun est conservée.

- **Exercice, Q1 à Q3.** Un exemple de rang un conduit à distinguer deux questions : peut-on diagonaliser une matrice ? Peut-on la simplifier en agissant séparément sur ses lignes et ses colonnes ? Les outils sont le produit matriciel, le théorème du rang, les bases et les opérations élémentaires en Scilab.
- **Problème, partie I, Q1 à Q4.** Une fonction construite à partir de la loi permet, sur un support entier fini, de retrouver cette loi. Le sujet fait tester une égalité en loi sur deux simulations qui ne réutilisent pas les tirages de la même façon.
- **Partie II, Q5 à Q11.** Les transformations affines et les sommes indépendantes fournissent les règles de calcul des cumulants. On les applique aux lois uniforme, de Poisson et normale, puis à une suite qui relève du théorème central limite.
- **Partie III, Q12 à Q14.** Le calcul du quatrième cumulant combine centrage, indépendance et dérivation. La difficulté est de calculer le même moment de deux façons, sans confondre dérivée de $M$ et dérivée de $\ln M$.

**Gestion du temps possible :** 40 minutes pour l’exercice, 55 pour la partie I, 85 pour la partie II, 45 pour la partie III et 15 pour relire. Les fonctions Scilab de l’exercice, la somme finie de la partie I et les règles des Q5 et Q6 du problème constituent des points d’entrée accessibles. Si la simulation de la Q3 du problème bloque, on peut passer à Q4 : elle ne dépend pas du calcul des fréquences.

## Exercice

On note $e_i$ la $i$-ème colonne de la base canonique. **Rappel de cours :** le rang d’une matrice est la dimension de l’espace engendré par ses colonnes. Dans le produit d’une colonne par une ligne, cet espace se lit directement.

### Q1

> [!INDICATION]
> Pour calculer le carré, conserver l’écriture $CL$ et regarder la taille du produit des deux facteurs du milieu. Pour le rang, comparer les colonnes de $M$.

> [!INDICATION]
> Pour tester la diagonalisation, appliquer $M^2$ à un éventuel vecteur propre. Pour construire $Q$, transposer la condition demandée et raisonner colonne par colonne.

#### Solution

**a) (i)** La colonne $C$ a pour coordonnées $0,1,2$. Les lignes du produit $CL$ sont donc dans l’ordre la ligne nulle, $L$ et $2L$ :
$$M=\begin{pmatrix}0&0&0\\1&2&-1\\2&4&-2\end{pmatrix}.$$
Dans le produit $CLCL$, il est inutile de multiplier deux matrices carrées. Le facteur $LC$ est une matrice à un seul coefficient, que l’on identifie au scalaire $1\times0+2\times1-1\times2=0$. Ainsi
$$\boxed{M^2=C(LC)L=0_{3,3}}.$$

**(ii)** La première colonne est $C\ne0$. Les deux suivantes sont $2C$ et $-C$ : elles n’agrandissent pas l’espace engendré. L’image de $M$ est donc la droite engendrée par $C$, et **le rang de $M$ vaut $1$**.

**(iii)** Si $Mv=\lambda v$ avec $v\ne0$, alors $M^2v=\lambda^2v$. Le membre de gauche étant nul, $\lambda=0$. Une matrice diagonalisable dont la seule valeur propre est zéro agit comme zéro sur toute une base : c’est la matrice nulle. Ce n’est pas le cas de $M$. **Elle n’est pas diagonalisable.**

**b) (i)** La matrice $P$ envoie la colonne de coordonnées $(x,y,z)$ sur celle de coordonnées $(y,x,z-2y)$. On retrouve le vecteur initial à partir de son image : la première coordonnée de l’image donne $y$, la deuxième $x$, puis la troisième donne $z$ en lui ajoutant $2y$. Ainsi **$P$ est inversible**. Appliquée aux coordonnées $(0,1,2)$, cette transformation donne
$$PC=e_1.$$

**(ii)** Après transposition, la contrainte est $LQ=e_1^\top$. Il faut donc une première colonne à laquelle $L$ associe $1$, puis deux colonnes auxquelles $L$ associe $0$. Le choix
$$Q=\begin{pmatrix}1&-2&1\\0&1&0\\0&0&1\end{pmatrix}$$
convient : les produits de $L$ par les trois colonnes valent $1$, $-2+2$ et $1-1$. La diagonale de cette matrice triangulaire ne contient aucun zéro : **$Q$ est inversible**.

**(iii)** Les deux conditions se combinent sans autre calcul :
$$\begin{aligned}
PMQ&=(PC)(LQ)\\
&=e_1e_1^\top\\
&=E_{1,1}.
\end{aligned}$$

> [!PIEGE]
> Le résultat $PMQ$ est diagonal, mais il ne diagonalise pas $M$. Une diagonalisation utilise une seule base et impose que les facteurs de gauche et de droite soient inverses l’un de l’autre. Ici, $P$ et $Q$ ont été choisis séparément.

### Q2

> [!INDICATION]
> En Scilab, `A(i,:)` désigne toute la ligne $i$. Lors d’un échange, se demander où lire la ligne initiale après avoir écrit la première ligne du résultat.

> [!INDICATION]
> Pour comprendre `D*A`, écrire la ligne $k$ du produit comme une combinaison des lignes de `A`. Quels coefficients de la ligne $k$ de `D` peuvent être non nuls ?

#### Solution

**a)** On initialise le résultat à `A` pour conserver toutes les lignes non concernées. Pour l’échange, on lit les deux lignes dans la matrice d’origine.

```scilab
function B = addlig(b,i,j,A)
    B = A;
    B(i,:) = A(i,:) + b*A(j,:);
endfunction

function B = echlig(i,j,A)
    B = A;
    B(i,:) = A(j,:);
    B(j,:) = A(i,:);
endfunction
```

Dans `addlig`, l’ordre des indices est important : la ligne $i$ reçoit la somme et la ligne $j$ est conservée. Dans `echlig`, lire `B(i,:)` au lieu de `A(i,:)` dans la dernière affectation recopierait deux fois la même ligne.

**b)** Si $A$ a $n$ lignes et $p$ colonnes, `eye(n,n)` est l’identité qui agit à gauche sur ses $n$ lignes. L’instruction `D(i,i)=a` ne change qu’un coefficient de cette identité. Pour la colonne d’indice $\ell$,
$$\begin{aligned}
(DA)_{k\ell}&=\sum_{r=1}^n D_{kr}A_{r\ell}\\
&=D_{kk}A_{k\ell}.
\end{aligned}$$
Le facteur $D_{kk}$ vaut $a$ pour $k=i$, et $1$ sinon. C’est bien **la même opération que `multlig`**, y compris pour une matrice rectangulaire.

> [!METHODE]
> Pour représenter une opération élémentaire sur les lignes par une matrice, effectuer cette opération sur l’identité, puis multiplier la matrice à transformer **à gauche**. Pour agir sur les colonnes, le facteur se place à droite.

### Q3

> [!INDICATION]
> Partir d’une colonne non nulle. Que dit le rang sur chacune des autres colonnes ? Une fois la factorisation trouvée, reprendre le produit dans l’ordre ligne-colonne.

> [!INDICATION]
> Pour former une base propre, comparer la dimension du noyau à la place occupée par la colonne choisie lorsque sa valeur propre n’est pas nulle.

> [!INDICATION]
> Pour construire les facteurs inversibles, adapter d’abord une base à $C$. À droite, chercher un vecteur sur lequel $L$ vaut $1$, puis utiliser le noyau de $L$. Il ne restera qu’à déplacer un coefficient par des permutations.

#### Solution

**a) (i)** Le rang vaut un, non zéro : une colonne non nulle existe. Choisissons-en une et appelons-la $C$. Elle engendre l’espace des colonnes, donc la colonne $j$ de $M$ s’écrit $\ell_j C$. Rassemblons les coefficients dans $L=\begin{pmatrix}\ell_1&\cdots&\ell_n\end{pmatrix}$. Le coefficient correspondant à la colonne choisie vaut $1$ : $L$ n’est pas nulle. Le produit $CL$ a, colonne par colonne, les mêmes coefficients que $M$. Ainsi **$M=CL$**.

**(ii)** Le produit dans l’ordre opposé vaut le scalaire
$$s=LC=\sum_{i=1}^n c_i\ell_i.$$
On a alors $MC=C(LC)=sC$. Puisque $C\ne0$, **$s$ est valeur propre de $M$**, même si $s=0$.

**(iii)** Le théorème du rang fournit $n-1$ vecteurs indépendants dans une base de $\ker M$. Ces vecteurs sont propres pour la valeur propre $0$. Lorsque $s\ne0$, on a $MC\ne0$ : le vecteur propre $C$ est en dehors du noyau. Il complète donc cette famille en une base de $n$ vecteurs propres, ce qui prouve la **diagonalisabilité**.

**b) (i)** Il s’agit maintenant de construire deux bases, et non plus une base propre.

- **À gauche.** Complétons $C$ en une base et notons $A$ la matrice dont les colonnes sont les vecteurs de cette base, dans cet ordre. Comme $Ae_1=C$, le choix $P=A^{-1}$ donne $PC=e_1$.
- **À droite.** La ligne $L$ définit une forme linéaire non nulle. Choisissons un vecteur $u$ tel que $Lu=1$ : il suffit de diviser un vecteur de la base canonique par le coefficient non nul de $L$ qui lui correspond. Prenons ensuite une base de $\ker L$. Ce noyau est de dimension $n-1$ et $u$ n’y appartient pas. La matrice $Q$ formée de $u$, puis des vecteurs de cette base, est donc inversible. Par construction, $LQ=e_1^\top$.

On obtient bien
$$\boxed{PMQ=(PC)(LQ)=E_{1,1}}.$$

**(ii)** Notons $T_k$ la permutation matricielle qui échange les indices $1$ et $k$, ou l’identité si $k=1$. Multiplier $E_{1,1}$ à gauche par $T_i$ place son unique $1$ sur la ligne $i$. Multiplier ensuite à droite par $T_j$ le place sur la colonne $j$. Les matrices $P_i=T_iP$ et $Q_j=QT_j$ sont inversibles et vérifient **$P_iMQ_j=E_{i,j}$**.

> [!METHODE]
> Dans un produit de rang un, $CL$ peut être grand, mais $LC$ est un scalaire. L’identité $M^2=(LC)M$ donne aussi le cas complémentaire de a) : si $LC=0$, alors $M^2=0$ et $M\ne0$, situation de la Q1.

## Problème

La fonction $M_X(t)=E(e^{tX})$ est strictement positive partout où elle est finie. Le logarithme $K_X(t)=\ln M_X(t)$ est donc défini sur ce même domaine. Un cumulant $Q_p(X)$ est une **dérivée de $K_X$ en zéro**, non de $M_X$.

## Partie I. Fonction génératrice des moments de variables aléatoires discrètes

Pour une variable entière à support fini, $M_X$ est une somme finie d’exponentielles. La première question apprend à y lire soit des moments, par dérivation, soit des probabilités, par identification de polynômes.

### Q1

> [!INDICATION]
> Appliquer le théorème de transfert à la fonction $x\mapsto e^{tx}$. Lorsqu’on dérive par rapport à $t$, quelles quantités sont constantes ?

> [!INDICATION]
> Dans le polynôme, distinguer l’indice de la puissance et la valeur prise par la variable. Pour conclure, chercher les racines du polynôme différence.

#### Solution

**a)** Notons $p_k=P(X=k)$ pour $-n\le k\le n$. Avec $t$ fixé, le transfert transforme l’espérance en somme sur les valeurs possibles :
$$M_X(t)=\sum_{k=-n}^n p_k e^{kt}.$$
Il n’y a que $2n+1$ termes, certains éventuellement nuls. Chaque fonction $t\mapsto p_ke^{kt}$ est de classe $C^\infty$ sur $\mathbb R$. **Leur somme l’est aussi** : aucune justification d’échange avec une série infinie n’est nécessaire.

**b)** À chaque dérivation de $e^{kt}$ apparaît un facteur $k$. Ainsi
$$M_X^{(p)}(t)=\sum_{k=-n}^n p_k k^p e^{kt}.$$
En $t=0$, les facteurs exponentiels valent tous $1$. La somme obtenue est celle de la formule de transfert pour $x\mapsto x^p$, d’où **$M_X^{(p)}(0)=E(X^p)$**.

**c) (i)** Dans $G_X$, si la variable prend la valeur $j$, la puissance de l’indéterminée est $j+n$. Le décalage évite les puissances négatives. En substituant $e^t$ à l’indéterminée, on obtient
$$\begin{aligned}
G_X(e^t)&=\sum_{j=-n}^n P(X=j)e^{(j+n)t}\\
&=e^{nt}\sum_{j=-n}^n P(X=j)e^{jt}\\
&=e^{nt}M_X(t).
\end{aligned}$$

**(ii)** Le support de $Y$ est contenu dans le même ensemble. Le calcul donne donc $G_Y(e^t)=e^{nt}M_Y(t)$ avec le **même** facteur $e^{nt}$. L’hypothèse sur les deux fonctions génératrices entraîne $G_X(e^t)=G_Y(e^t)$ pour tout $t$.

**(iii)** Quand $t$ décrit $\mathbb R$, $e^t$ décrit $]0,+\infty[$. Or un polynôme non nul n’a qu’un nombre fini de racines. Le polynôme différence est donc identiquement nul. Pour chaque $j$ de $-n$ à $n$, son coefficient de degré $j+n$ vaut zéro, soit $P(X=j)=P(Y=j)$. Cela établit **l’égalité en loi**, sans supposer $X=Y$ sur l’espace probabilisé.

> [!METHODE]
> Pour comparer deux lois entières à support fini, une identité de fonctions peut remplacer une vérification probabilité par probabilité. Il faut alors expliquer pourquoi les coefficients de ces fonctions déterminent bien les masses cherchées.

### Q2

> [!INDICATION]
> Avant d’introduire le signe, écrire les trois masses de la loi binomiale. Distinguer le cas où changer le signe ne change pas la valeur obtenue.

> [!INDICATION]
> Pour la différence, conditionner sur les deux valeurs de $S$. Comparer ensuite le nombre de succès et le nombre d’échecs dans deux épreuves équilibrées.

#### Solution

**a) (i)** Une variable $\mathcal B(2,1/2)$ peut prendre les valeurs $0,1,2$. Comme les deux signes sont possibles indépendamment de ces valeurs, les produits possibles forment **l’ensemble $\{-2,-1,0,1,2\}$**.

**(ii)** La formule binomiale donne $P(X_2=k)=\binom{2}{k}/4$ pour $k=0,1,2$. Lorsque $k>0$, l’événement $Y_2=k$ impose à la fois $X_2=k$ et $S=1$ : sa probabilité est $P(X_2=k)/2$. Le même calcul s’applique à $-k$ avec $S=-1$. En revanche, $Y_2=0$ équivaut à $X_2=0$, sans contrainte sur $S$.

| Valeur de $y$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $P(Y_2=y)$ | $1/8$ | $1/4$ | $1/4$ | $1/4$ | $1/8$ |

**b)** Les deux expressions ne réagissent pas de la même façon à un même tirage de $S$ :

| Signe tiré | $SX_2$ | $X_2-(S+1)$ |
|---|---|---|
| $S=-1$ | $-X_2$ | $X_2$ |
| $S=1$ | $X_2$ | $X_2-2$ |

Par indépendance, conditionner par le signe ne change pas la loi de $X_2$. De plus, les probabilités en $0$ et $2$ sont égales, et $1$ est inchangé par $k\mapsto2-k$. Donc $2-X_2$ a même loi que $X_2$. En prenant les opposés, $X_2-2$ a même loi que $-X_2$. Les colonnes du tableau réalisent ainsi le même mélange, à parts égales, de deux lois. **Les deux variables ont même loi.**

> [!PIEGE]
> Une égalité en loi n’affirme pas l’égalité des résultats tirage par tirage. Par exemple, lorsque $S=1$, les deux résultats du tableau diffèrent toujours de deux unités. Cette distinction explique la question de simulation.

### Q3

> [!INDICATION]
> Dans `grand`, séparer les dimensions de la matrice des paramètres de la loi. Puis suivre une seule ligne du script, en gardant l’indice de colonne de chaque tirage.

> [!INDICATION]
> Dans `Z1`, résoudre l’équation d’égalité des deux résultats en discutant le signe. Dans `Z2`, décomposer l’événement d’égalité suivant la valeur commune possible.

#### Solution

**a)** Ici $n=10$ représente le nombre de lignes. L’instruction qui construit `X` simule une matrice $10\times2$ : chacun des vingt coefficients est un tirage de $\mathcal B(2,1/2)$. Les coefficients sont indépendants. L’appel qui construit `B` fournit, indépendamment, vingt tirages de Bernoulli de paramètre $1/2$. L’opération $b\mapsto 2b-1$ transforme $0$ en $-1$ et $1$ en $1$. Ainsi **`S` contient vingt signes indépendants et équiprobables**, et les matrices `X` et `S` sont indépendantes.

**b)** Dans une ligne fixée, notons $(x_1,s_1)$ et $(x_2,s_2)$ les résultats des deux couples de tirages. Le symbole `.*` effectue un produit coefficient par coefficient. Les deux lignes de construction peuvent donc se lire ainsi :

| Matrice | Premier coefficient de la ligne | Second coefficient de la ligne |
|---|---|---|
| `Z1` | $s_1x_1$ | $x_1-s_1-1$ |
| `Z2` | $s_1x_1$ | $x_2-s_2-1$ |

Le produit simule $Y_2$ par définition. Chacune des différences le simule d’après Q2 b), car le signe et la binomiale employés dans cette différence sont indépendants. **Tous les coefficients ont la loi voulue.** En revanche, les coefficients d’une ligne de `Z1` utilisent le même couple, ce qui n’est pas le cas pour `Z2`.

**c)** `find` repère les lignes où les colonnes sont égales ; `length` les compte. La division par $n$ donne leur fréquence.

- Pour `Z1`, si le signe est positif, la comparaison est $x=x-2$, impossible. S’il est négatif, elle devient $-x=x$, donc $x=0$. La probabilité d’égalité est le produit de la probabilité du signe négatif et de la masse binomiale en zéro, soit **$1/8$**.
- Pour `Z2`, les deux résultats sont indépendants puisqu’ils utilisent des colonnes de tirages indépendantes. Pour chaque valeur $y$, la probabilité qu’ils valent tous deux $y$ est $P(Y_2=y)^2$. Ces événements sont disjoints quand $y$ varie. On additionne deux carrés de $1/8$ et trois carrés de $1/4$, ce qui donne **$7/32$**.

Dans chacune des deux expériences, les indicatrices d’égalité sont des variables de Bernoulli indépendantes et de même paramètre **d’une ligne à l’autre**. La loi faible des grands nombres donne les approximations, pour $n$ grand : **`p1` proche de $0{,}125$, `p2` proche de $0{,}21875$**. Il ne s’agit pas de valeurs exactes d’exécution.

> [!METHODE]
> Pour analyser une fréquence de coïncidence, identifier d’abord le couple de variables sur **un** essai. L’indépendance à l’intérieur de ce couple sert éventuellement à calculer la probabilité ; l’indépendance **entre essais** sert ensuite à appliquer la loi des grands nombres.

### Q4

> [!INDICATION]
> Dans la somme de transfert pour $X_n$, reconnaître une puissance grâce aux coefficients binomiaux. Pour $Y_n$, distinguer les deux signes avant d’utiliser la formule obtenue.

> [!INDICATION]
> Après factorisation, interpréter le facteur restant comme la moyenne de deux exponentielles. Chercher une variable construite à partir du signe seul pour assurer son indépendance avec $X_n$.

#### Solution

**a)** Ici $n$ est le nombre d’épreuves de la loi binomiale. La variable $X_n$ prend ses valeurs entre $0$ et $n$, donc son exponentielle admet une espérance pour tout réel $t$. Par la formule du binôme,
$$\begin{aligned}
M_{X_n}(t)&=\sum_{k=0}^n \binom nk 2^{-n}e^{kt}\\
&=\left(\frac{1+e^t}{2}\right)^n.
\end{aligned}$$

**b)** Lorsque $S=1$, la variable $Y_n$ est égale à $X_n$, et lorsque $S=-1$, elle est égale à $-X_n$. Comme $X_n$ est indépendante du signe, ses probabilités ne sont pas modifiées par ce conditionnement. Les deux contributions donnent
$$\begin{aligned}
M_{Y_n}(t)&=\frac12M_{X_n}(t)+\frac12M_{X_n}(-t)\\
&=\frac{(1+e^t)^n+(1+e^{-t})^n}{2^{n+1}}.
\end{aligned}$$

**c)** En écrivant $1+e^{-t}=e^{-t}(1+e^t)$ et en élevant à la puissance $n$, on retrouve un facteur commun :
$$M_{Y_n}(t)=M_{X_n}(t)\frac{1+e^{-nt}}2.$$
Le dernier facteur est la moyenne de $e^{0t}$ et $e^{-nt}$. Pour l’obtenir sous la forme $E(e^{-tH_n})$, prenons une variable valant $0$ ou $n$ à parts égales. Un choix sur l’espace du problème est
$$H_n=\frac n2(S+1).$$
C’est une fonction de $S$ seul : elle est **indépendante de $X_n$**. L’espérance de $e^{tX_n}e^{-tH_n}$ se factorise donc, et vaut exactement l’expression trouvée pour $M_{Y_n}(t)$. Enfin, la différence $X_n-H_n$ comme le produit $SX_n$ sont à valeurs entières entre $-n$ et $n$. Le critère de Q1 c) s’applique :
$$\boxed{Y_n\ \overset{\mathcal L}{=}\ X_n-H_n}.$$
Pour $n=2$, le choix de $H_n$ redonne la différence de Q2 b).

## Partie II. Propriétés générales des fonctions génératrices des cumulants et quelques exemples

Le logarithme sert ici à transformer en sommes les produits de fonctions génératrices. Les règles obtenues se réutilisent pour passer d’une loi de référence à sa transformée affine. Pour chaque loi, il faut d’abord préciser pour quels $t$ l’espérance existe.

### Q5

> [!INDICATION]
> Commencer au point $t=0$. Pour une transformation affine, séparer dans l’exponentielle le facteur déterministe et le facteur aléatoire.

> [!INDICATION]
> Si l’opposé a même loi que la variable initiale, comparer les valeurs de $K_X$ en deux points opposés. Suivre le signe produit par chaque dérivation.

#### Solution

**a)** Quelle que soit la valeur de $X$, $e^{0X}=1$. Ainsi $0$ appartient toujours au domaine, $M_X(0)=1$ et **$K_X(0)=0$**.

**b)** À $t$ fixé, $e^{bt}$ est une constante finie. Si $at$ appartient à $\mathcal D_X$, on peut donc écrire
$$\begin{aligned}
M_{aX+b}(t)&=E\bigl(e^{bt}e^{atX}\bigr)\\
&=e^{bt}M_X(at).
\end{aligned}$$
Le produit est strictement positif. En passant au logarithme,
$$\boxed{K_{aX+b}(t)=bt+K_X(at)}.$$
La translation ajoute un terme linéaire, tandis que la multiplication de la variable par $a$ porte sur **l’argument** de $K_X$.

**c)** La loi de $X$ détermine l’espérance de $e^{tX}$. Si $-X$ a cette même loi, $M_X(t)$ est finie exactement lorsque $M_X(-t)$ l’est, et leurs valeurs sont alors égales. Il en va de même pour $K_X$. Si le cumulant d’ordre $p$ existe, on dérive $K_X(t)=K_X(-t)$ au voisinage de zéro. La dérivation du membre de droite fait apparaître le facteur $(-1)^p$. En zéro, pour $p$ impair, on trouve $Q_p(X)=-Q_p(X)$, donc **$Q_p(X)=0$**.

> [!PIEGE]
> La symétrie donne la valeur des cumulants impairs **qui existent**. Elle ne prouve pas à elle seule que l’espérance exponentielle est finie sur un intervalle ouvert autour de zéro.

### Q6

> [!INDICATION]
> Transformer d’abord l’exponentielle d’une somme. À quelle étape l’indépendance des variables est-elle nécessaire ? Passer ensuite au logarithme, puis aux dérivées.

#### Solution

**a)** Prenons $t$ dans les deux domaines. Les variables positives $e^{tX}$ et $e^{tY}$ sont intégrables ; elles sont aussi indépendantes car elles sont obtenues par des fonctions de deux variables indépendantes. On a donc
$$\begin{aligned}
M_{X+Y}(t)&=E\bigl(e^{tX}e^{tY}\bigr)\\
&=M_X(t)M_Y(t).
\end{aligned}$$
Le produit est fini et strictement positif : $K_{X+Y}(t)$ est défini. Le logarithme fournit l’identité
$$\boxed{K_{X+Y}(t)=K_X(t)+K_Y(t)}.$$

**b)** Si les cumulants d’ordre $p$ des deux variables sont définis, on dispose d’un voisinage commun de zéro sur lequel les deux fonctions sont de classe $C^p$. Leur somme y est de classe $C^p$. Par linéarité de la dérivation,
$$\boxed{Q_p(X+Y)=Q_p(X)+Q_p(Y)}.$$
Cette propriété ne demande pas que $X$ et $Y$ aient même loi. C’est l’indépendance qui justifie la factorisation de départ.

### Q7

> [!INDICATION]
> Utiliser la densité de la loi uniforme et distinguer le cas où la primitive usuelle de l’exponentielle ferait diviser par zéro.

> [!INDICATION]
> Au voisinage de zéro, deux limites sont à calculer : celle d’un taux d’accroissement, puis celle de la dérivée obtenue hors de zéro. Développer l’exponentielle à un ordre adapté aux dénominateurs.

#### Solution

**a)** La densité vaut $1$ sur $[0,1]$ et $0$ en dehors. Pour tout réel $t$, l’intégrande est continue sur le segment, donc
$$M_U(t)=\int_0^1 e^{tu}\,du$$
est bien définie. Si $t\ne0$, une primitive est $e^{tu}/t$, ce qui donne **$M_U(t)=(e^t-1)/t$**. Si $t=0$, on intègre la constante $1$ sur un intervalle de longueur $1$ : **$M_U(0)=1$**.

**b)** Pour $t\ne0$, le quotient est dérivable et
$$\begin{aligned}
M_U'(t)&=\frac{t e^t-(e^t-1)}{t^2}\\
&=\frac{(t-1)e^t+1}{t^2}.
\end{aligned}$$

**c)** Le quotient demandé est le taux d’accroissement en zéro. Pour $t\ne0$,
$$\frac{M_U(t)-1}{t}=\frac{e^t-1-t}{t^2}.$$
Puisque $e^t=1+t+t^2/2+o(t^2)$, les termes constant et linéaire disparaissent du numérateur. **La limite vaut $1/2$** et c’est aussi la valeur de $M_U'(0)$.

**d)** L’existence de cette dérivée en zéro ne suffit pas encore pour conclure à la classe $C^1$. Utilisons en b) les développements $te^t=t+t^2+o(t^2)$ et $e^t-1=t+t^2/2+o(t^2)$. La différence est $t^2/2+o(t^2)$, d’où
$$M_U'(t)=\frac12+o(1)\qquad(t\to0,\ t\ne0).$$
La limite coïncide avec $M_U'(0)$. La dérivée étant continue en tout point non nul par sa formule, **$M_U$ est de classe $C^1$ sur $\mathbb R$**.

> [!METHODE]
> Pour une fonction donnée par un quotient hors de zéro, la valeur prolongée, la dérivée au point de prolongement et la continuité de cette dérivée sont trois vérifications distinctes. Ici, c) traite la deuxième et d) la troisième.

### Q8

> [!INDICATION]
> Chercher l’application affine croissante qui envoie les extrémités de $[0,1]$ sur celles de $[\alpha,\beta]$. Combiner les Q5 et Q7 en gardant le facteur donné par la dérivation d’une composée.

#### Solution

**a)** Posons $h=\beta-\alpha>0$. Pour $\alpha\le x\le\beta$, on a
$$P(\alpha+hU\le x)=P\left(U\le\frac{x-\alpha}{h}\right)=\frac{x-\alpha}{h}.$$
C’est la fonction de répartition de la loi uniforme sur $[\alpha,\beta]$ dans cet intervalle, et les valeurs hors de l’intervalle coïncident également. On peut donc remplacer $X$ en loi par $\alpha+hU$. La règle de la transformation affine donne sur $\mathbb R$
$$\boxed{K_X(t)=\alpha t+\ln M_U(ht)}.$$

**b)** Il n’y a pas de singularité du logarithme : $M_U$ est l’espérance d’une variable strictement positive. Par Q7, $M_U$ est de classe $C^1$ y compris en zéro. La formule de a) prouve donc la classe $C^1$ de $K_X$ sur toute la droite. En dérivant,
$$K_X'(t)=\alpha+h\,\frac{M_U'(ht)}{M_U(ht)}.$$
En zéro, le dénominateur vaut $1$ et le numérateur de la fraction vaut $1/2$. Ainsi $Q_1(X)=\alpha+h/2$. D’autre part, $E(X)=\alpha+hE(U)$ et l’intégrale de $u$ entre $0$ et $1$ vaut $1/2$. Les deux valeurs coïncident :
$$\boxed{Q_1(X)=E(X)=\frac{\alpha+\beta}{2}}.$$

### Q9

> [!INDICATION]
> Insérer les masses de la loi de Poisson dans la formule de transfert. Regrouper les facteurs élevés à la puissance $k$ avant de reconnaître la série.

#### Solution

**a)** Pour $k\ge0$, la masse en $k$ est $e^{-\lambda}\lambda^k/k!$. Le transfert pour une variable positive telle que $e^{tT}$ conduit à la série
$$e^{-\lambda}\sum_{k=0}^\infty\frac{\lambda^ke^{tk}}{k!}.$$
C’est, au facteur constant près, la série exponentielle prise en $\lambda e^t$. Elle converge pour chaque réel $t$, ce qui justifie l’existence de l’espérance. D’où
$$\begin{aligned}
M_T(t)&=\exp\bigl(\lambda(e^t-1)\bigr),\\
K_T(t)&=\lambda(e^t-1).
\end{aligned}$$

**b)** Le terme constant de $K_T$ disparaît dès la première dérivation. Pour tout $p\ge1$, la dérivée d’ordre $p$ est donc $t\mapsto\lambda e^t$. En zéro,
$$\boxed{Q_p(T)=\lambda\qquad(p\ge1)}.$$
On retrouve notamment que les deux premiers cumulants de cette loi sont égaux, comme le sont son espérance et sa variance.

### Q10

> [!INDICATION]
> Dans l’exposant, compléter le carré en $x$. Repérer le facteur indépendant de $x$ avant d’utiliser un changement de variable dans l’intégrale.

> [!INDICATION]
> Pour la normale quelconque, partir de la normale centrée réduite plutôt que de recommencer l’intégration. Les cumulants se lisent après le passage au logarithme.

#### Solution

**a)** Pour $t$ fixé, on veut reconnaître une densité gaussienne translatée. L’identité utile est
$$tx-\frac{x^2}{2}=-\frac{(x-t)^2}{2}+\frac{t^2}{2}.$$
Avec $u=x-t$, les bornes restent $-\infty$ et $+\infty$. Il vient
$$\begin{aligned}
\int_{-\infty}^{+\infty}e^{tx-x^2/2}\,dx
&=e^{t^2/2}\int_{-\infty}^{+\infty}e^{-u^2/2}\,du\\
&=e^{t^2/2}\sqrt{2\pi}.
\end{aligned}$$
La convergence utilisée dans ce calcul est celle de l’intégrale de la densité normale, à son facteur de normalisation près. Elle vaut pour **chaque réel $t$**.

**b)** Pour l’espérance $E(e^{tZ})$, le transfert fait précisément apparaître le facteur $1/\sqrt{2\pi}$ qui manquait à l’intégrale de a). On trouve
$$\boxed{M_Z(t)=e^{t^2/2}\quad(t\in\mathbb R)}.$$

**c)** Si $X$ est normale d’espérance $\mu$ et d’écart-type $\sigma>0$, elle a même loi que $\mu+\sigma Z$. Comme $K_Z(t)=t^2/2$, on obtient
$$K_X(t)=\mu t+\frac{\sigma^2t^2}{2}.$$
La dérivée première en zéro est $\mu$. La dérivation seconde fait apparaître le facteur $2$ du monôme quadratique. Toutes les dérivées suivantes sont identiquement nulles. Ainsi **$Q_1(X)=\mu$, $Q_2(X)=\sigma^2$ et tous les cumulants à partir de l’ordre trois sont nuls**.

> [!PIEGE]
> Ce sont les dérivées de **$K_X$** qui s’annulent à partir de l’ordre trois. On ne peut pas en déduire que le moment d’ordre quatre d’une normale centrée réduite est nul.

### Q11

> [!INDICATION]
> Le paramètre de Poisson est ici un entier. Chercher une somme de variables de même loi dont la loi de Poisson aurait ce paramètre, puis identifier son centrage et sa réduction.

> [!INDICATION]
> Pour la limite des fonctions $K$, utiliser la formule explicite issue des Q5 et Q9. Dans le développement limité, garder le premier terme qui subsiste après le centrage.

#### Solution

**a)** Le théorème central limite porte sur des sommes, alors que le sujet donne seulement la loi de chaque $T_n$. Prenons une suite auxiliaire $(A_i)$ de variables indépendantes de loi de Poisson de paramètre $1$. La somme des $n$ premières suit une loi de Poisson de paramètre $n$, donc a même loi que $T_n$. Chacune des variables $A_i$ a espérance $1$ et variance $1$. Il s’ensuit que $W_n$ a même loi que
$$\frac{\sum_{i=1}^n(A_i-1)}{\sqrt n}.$$
Par le théorème central limite, cette somme normalisée converge en loi vers la loi normale centrée réduite. Ainsi **$W_n$ converge en loi vers $W$ de loi $\mathcal N(0,1)$**. Aucune hypothèse d’indépendance des $T_n$ entre eux n’est nécessaire.

**b)** Le coefficient de $T_n$ dans $W_n$ vaut $1/\sqrt n$ et le terme de translation vaut $-\sqrt n$. En utilisant le paramètre $n$ dans la formule de Poisson, on trouve
$$\begin{aligned}
K_{W_n}(t)&=-t\sqrt n+K_{T_n}(t/\sqrt n)\\
&=-t\sqrt n+n(e^{t/\sqrt n}-1)\\
&=n\left(e^{t/\sqrt n}-1-\frac{t}{\sqrt n}\right).
\end{aligned}$$

**c)** Fixons $t$. L’argument $t/\sqrt n$ tend vers zéro. L’expansion de l’exponentielle à l’ordre deux donne
$$e^{t/\sqrt n}=1+\frac{t}{\sqrt n}+\frac{t^2}{2n}+o(1/n).$$
Les deux premiers termes sont soustraits dans b) ; le facteur $n$ laisse $t^2/2+o(1)$. Cette limite est précisément **$K_W(t)=t^2/2$**, calculée en Q10.

> [!PIEGE]
> La convergence en loi établie en a) ne justifie pas à elle seule la convergence des espérances de $e^{tW_n}$ : pour $t\ne0$, l’exponentielle n’est pas bornée sur $\mathbb R$. Le développement limité de c) est une justification distincte.

## Partie III. Cumulant d’ordre 4

L’énoncé admet que les dérivées en zéro de $M_X$ donnent les moments jusqu’à l’ordre quatre sous l’hypothèse de classe $C^4$. On va appliquer cette propriété à une différence de deux copies indépendantes. Le symbole $S$ désigne désormais cette différence, et non le signe de la partie I.

### Q12

> [!INDICATION]
> Partir du logarithme, dériver avant de remplacer $t$ par zéro, puis utiliser la valeur de $M_X$ en ce point. Pour la seconde dérivée, reconnaître la formule de la variance.

#### Solution

La fonction $M_X$ est strictement positive sur $I$, donc le logarithme $K_X$ possède également les quatre dérivées requises. Pour la première,
$$K_X'(t)=\frac{M_X'(t)}{M_X(t)}.$$
À l’origine, le dénominateur vaut $1$ et le numérateur vaut $E(X)$. Ainsi **$Q_1(X)=E(X)$**.

Pour la seconde, la règle du quotient donne
$$K_X''(t)=\frac{M_X''(t)}{M_X(t)}-\left(\frac{M_X'(t)}{M_X(t)}\right)^2.$$
À l’origine, le premier terme vaut $E(X^2)$, mais il faut lui soustraire $E(X)^2$. On reconnaît **$Q_2(X)=V(X)$**. C’est donc dès l’ordre deux que la distinction entre dériver $M_X$ et dériver $K_X$ importe.

### Q13

> [!INDICATION]
> Centrer chacune des deux variables avant de développer la puissance quatre. Pour chaque terme mixte, identifier les facteurs dont l’espérance se sépare et celui, éventuel, qui est centré.

> [!INDICATION]
> Pour $M_S$, vérifier que les deux arguments nécessaires appartiennent au domaine où l’on connaît $M_X$. Partir ensuite d’une relation de dérivation première entre $K_S$ et $M_S$ et lui appliquer la règle du produit.

> [!INDICATION]
> Avant d’évaluer la relation finale en zéro, calculer l’espérance de la différence. Repérer les termes qui disparaissent sans qu’il soit nécessaire de calculer une dérivée troisième.

#### Solution

**a)** Écrivons $m=E(X)$ et $v=V(X)$. Les variables $A=X_1-m$ et $B=X_2-m$ sont indépendantes et de même loi. Elles ont une espérance nulle, un moment d’ordre deux égal à $v$ et un moment d’ordre quatre égal à $\mu_4(X)$. La soustraction du même $m$ ne modifie pas la différence : $S=A-B$.

L’existence du moment demandé précède son calcul. L’inégalité
$$|A-B|^4\le (|A|+|B|)^4\le8(|A|^4+|B|^4)$$
donne une majoration par une variable intégrable. Développons maintenant la puissance :
$$(A-B)^4=A^4-4A^3B+6A^2B^2-4AB^3+B^4.$$
Le terme $E(A^3B)$ est nul car il est égal à $E(A^3)E(B)$ ; le terme $E(AB^3)$ est nul par le même raisonnement avec $A$ centré. Il n’est pas nécessaire que $E(A^3)$ soit nul. Enfin, $E(A^2B^2)=E(A^2)E(B^2)=v^2$. On obtient
$$\boxed{E(S^4)=2\mu_4(X)+6v^2}.$$

**b)** L’indépendance donne un produit, mais les arguments ne sont pas les mêmes :
$$M_S(t)=M_X(t)M_X(-t).$$
Pour assurer la régularité des deux facteurs à partir de l’hypothèse, il faut à la fois $t\in I$ et $-t\in I$. Sur **$J=I\cap(-I)$**, qui est encore un intervalle ouvert contenant zéro, les deux facteurs sont de classe $C^4$ et strictement positifs. $M_S$ et son logarithme $K_S$ y sont donc de classe $C^4$.

Si l’on veut garder la lettre $I$ dans l’énoncé, on peut dès le départ choisir ce voisinage symétrique. En revanche, l’affirmation n’est pas vraie sur tout $I$ fixé arbitrairement. Par exemple, pour $X$ exponentielle de paramètre $1$, l’intégrale de $e^{(t-1)x}$ sur $[0,+\infty[$ est finie exactement pour $t<1$. On peut donc prendre $I=]-\infty,1[$ pour $M_X$, mais le produit qui définit $M_S$ n’est fini que pour $-1<t<1$.

Sur le voisinage commun, la dérivée du logarithme donne $M_S'=K_S'M_S$. Dérivons cette dernière identité **trois** fois. La dérivée troisième d’un produit $fg$ est $f^{(3)}g+3f''g'+3f'g''+fg^{(3)}$. Ici, le premier facteur est déjà une dérivée, $f=K_S'$. Il vient
$$M_S^{(4)}=K_S^{(4)}M_S+3K_S^{(3)}M_S'+3K_S''M_S''+K_S'M_S^{(3)}.$$

**c)** La différence de deux variables de même espérance est centrée. Ainsi $M_S'(0)$ et $K_S'(0)$ sont nuls. Deux des quatre termes du membre de droite disparaissent. Pour les deux autres, on utilise :

- $M_S(0)=1$, si bien que le premier terme en zéro est $Q_4(S)$ ;
- $M_S''(0)=E(S^2)=V(S)$ puisque $S$ est centrée, et $K_S''(0)=V(S)$ par Q12.

Le membre de gauche en zéro vaut $E(S^4)$, d’après l’identité moments-dérivées applicable à $M_S$. On a donc
$$\boxed{E(S^4)=Q_4(S)+3V(S)^2}.$$

### Q14

> [!INDICATION]
> Calculer la variance de la différence et dériver quatre fois sa fonction génératrice des cumulants. Les deux expressions du moment d’ordre quatre de Q13 peuvent alors être comparées.

#### Solution

La formule du produit de Q13 b), après passage au logarithme, donne au voisinage de zéro
$$K_S(t)=K_X(t)+K_X(-t).$$
Le signe de la dérivée quatrième du second terme est positif, car quatre facteurs $-1$ apparaissent. En zéro, on a donc **$Q_4(S)=2Q_4(X)$**. Par ailleurs, l’indépendance donne $V(X_1-X_2)=V(X_1)+V(X_2)$, soit **$V(S)=2v$** avec $v=V(X)$.

On peut maintenant lire les deux calculs de Q13 en parallèle :

| Calcul de $E(S^4)$ | Résultat en fonction de $X$ |
|---|---|
| Développement de la différence centrée, Q13 a) | $2\mu_4(X)+6v^2$ |
| Dérivation, Q13 c) | $2Q_4(X)+3(2v)^2$ |

Dans la seconde ligne, c’est la variance **entière** $2v$ qui est élevée au carré. En égalant les lignes et en divisant par $2$, on obtient $\mu_4(X)+3v^2=Q_4(X)+6v^2$. Finalement,
$$\boxed{Q_4(X)=\mu_4(X)-3V(X)^2}.$$

> [!METHODE]
> On peut contrôler le signe de la correction avec la normale : son quatrième cumulant est nul d’après Q10. La formule donne alors un quatrième moment centré égal à trois fois le carré de la variance, donc bien positif si la variance ne l’est pas nulle.

## Bilan

- **Algèbre.** Face à une matrice de rang un, chercher l’écriture colonne-ligne. Le produit dans l’ordre inverse est un scalaire ; le noyau fournit les autres directions propres. Pour la réduction par opérations sur les lignes et les colonnes, on dispose au contraire de deux bases indépendantes.
- **Lois et simulations.** Un même histogramme théorique pour deux colonnes ne dit pas si elles coïncident souvent ligne par ligne. Il faut reconstruire les couples de tirages avant d’appliquer la loi des grands nombres.
- **Fonctions génératrices.** Utiliser $M$ pour calculer une espérance exponentielle ou identifier une loi à support fini. Passer à $K$ pour additionner les contributions indépendantes. Vérifier le domaine avant de substituer $-t$ à $t$.
- **Dérivées en zéro.** Les moments se lisent sur $M$, les cumulants sur $K$. À l’ordre quatre, centrer les variables et exploiter l’indépendance évite une dérivation directe quatre fois de suite du logarithme.
