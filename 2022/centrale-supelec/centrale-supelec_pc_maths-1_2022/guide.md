# Centrale-Supélec PC — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5aa17fe13053fd995ed4bd29778a58c6455b92fb#diff-cc307b54a544664f5ba7c7cc820f554d438cf3649ece84412960423b08773d0f) |

## Présentation du sujet

Comment choisir les coefficients d’une combinaison linéaire de variables aléatoires pour qu’elle conserve le plus de variance possible ? Le sujet conduit à l’analyse en composantes principales en trois étapes :

- **I — Q1 à Q15.** Passer d’une matrice symétrique à une base propre orthonormée. Cette base sert à calculer le maximum d’une forme quadratique sur la sphère unité.
- **II — Q16 à Q28.** Comprendre ce qui arrive aux covariances sous un changement de coordonnées. Deux questions distinctes se posent : quelles matrices peut-on obtenir, et que signifie une valeur propre nulle pour le vecteur aléatoire ?
- **III — Q29 à Q38.** Appliquer les deux premières parties aux projections de variance maximale, d’abord sans contrainte autre que la norme, puis en imposant une direction orthogonale à la première.

**Difficulté et temps.** Les calculs sont courts ; la difficulté tient aux liens entre les questions. En 4 heures, une répartition possible est de consacrer 1 h 15 à la première partie, 1 h 20 à la deuxième, 1 h 10 à la troisième et 15 minutes à la relecture. La calculatrice est autorisée, mais n’est pas nécessaire. Les Q5 à Q8, Q18 à Q20 et Q29 à Q30 sont abordables en appliquant directement les définitions. Si l’on bloque sur Q13 ou Q17, il est utile de noter la formule demandée pour poursuivre le sujet.

## Partie I — Généralités sur les matrices symétriques réelles

On travaille dans $\mathbb R^n$ avec le produit scalaire canonique. **Rappel de cours :** un changement de base orthonormée conserve la norme. C’est ce qui permettra de diagonaliser la matrice sans modifier la contrainte de norme imposée au vecteur.

### Q1
> [!INDICATION]
> Distinguer les deux sens. Dans un sens, transposer le produit ; dans l’autre, reconnaître à quel endomorphisme le théorème spectral s’applique.

#### Solution

Supposons d’abord que $A=PDP^\top$ avec $D$ diagonale et $P$ orthogonale. La transposée d’un produit inverse l’ordre des facteurs. Ici les deux facteurs extérieurs s’échangent et $D^\top=D$, si bien que $A^\top=A$.

Inversement, pour $A$ symétrique, on a $(AU)^\top V=U^\top AV$ pour tous les vecteurs $U,V$. L’endomorphisme de matrice $A$ est donc autoadjoint. Le théorème spectral dans un espace euclidien fournit une **base orthonormée de vecteurs propres**. Plaçons-les en colonnes d’une matrice $P$, et plaçons les valeurs propres correspondantes sur la diagonale de $D$. Les relations propres se lisent $AP=PD$. Comme $P^{-1}=P^\top$, on en déduit $A=PDP^\top$, ce qui établit l’équivalence.

## I.A — Un exemple dans $\mathcal M_3(\mathbb R)$

### Q2
> [!INDICATION]
> Quelle combinaison de la première et de la dernière colonne annule la coordonnée du milieu ? Traduire l’opération sur les colonnes en une opération sur les vecteurs de la base canonique.

#### Solution

Notons $e_1,e_2,e_3$ les vecteurs de la base canonique. La colonne $j$ de $A_1$ est $A_1e_j$. Or, en additionnant les colonnes extrêmes, on trouve

$$\begin{aligned}
A_1(e_1+e_3)
&=(3+4,-2+2,4+3)^\top\\
&=7(e_1+e_3).
\end{aligned}$$

Ainsi **$(1,0,1)^\top$ est propre pour $\lambda_1=7$**. Aucun calcul de déterminant n’est nécessaire.

### Q3
> [!INDICATION]
> Pour trouver tout le sous-espace propre, examiner les lignes de la matrice après soustraction de $\lambda_1 I_3$.

> [!INDICATION]
> Une fois connue la dimension de ce sous-espace, utiliser la diagonalisabilité, puis un invariant de similitude faisant intervenir la somme des valeurs propres.

#### Solution

On calcule

$$A_1-7I_3=\begin{pmatrix}
-4&-2&4\\
-2&-1&2\\
4&2&-4
\end{pmatrix}$$

Les trois lignes donnent la même équation, à un facteur non nul près. Le noyau est donc

$$E_7=\{(x,y,z)^\top:2x+y-2z=0\}$$

C’est un plan : $x$ et $z$ peuvent être choisis librement, puis ils déterminent $y$. La symétrie de $A_1$ assure sa diagonalisabilité, donc la dimension 2 de ce plan est aussi la multiplicité de la valeur propre 7. Il reste une valeur propre $\mu$. La trace, qui vaut $3+6+3=12$, donne $2\times 7+\mu=12$. On obtient **le spectre $\{-2,7\}$**.

> [!PIEGE]
> La trace compte les valeurs propres **avec** leurs multiplicités. Soustraire une seule fois la valeur propre déjà trouvée ne permettrait pas de conclure.

### Q4
> [!INDICATION]
> Conserver le vecteur simple de Q2. Chercher dans le plan propre un deuxième vecteur orthogonal au premier.

> [!INDICATION]
> L’équation cartésienne du plan donne directement une direction pour la troisième colonne. Il reste à normaliser.

#### Solution

Dans $E_7$, l’orthogonalité à $(1,0,1)^\top$ impose $x+z=0$. En reportant $z=-x$ dans l’équation du plan, on trouve $y=-4x$. On peut donc prendre $b=(1,-4,-1)^\top$.

Pour une matrice symétrique, les sous-espaces propres associés à des valeurs propres distinctes sont orthogonaux. Ainsi $E_{-2}$ est la droite normale au plan $E_7$, engendrée par $c=(2,1,-2)^\top$. Les normes des trois vecteurs choisis, dans l’ordre, sont $\sqrt 2$, $\sqrt{18}$ et $3$. Un couple convenable est donné par $D=\operatorname{diag}(7,7,-2)$ et

$$P=\begin{pmatrix}
1/\sqrt 2&1/\sqrt{18}&2/3\\
0&-4/\sqrt{18}&1/3\\
1/\sqrt 2&-1/\sqrt{18}&-2/3
\end{pmatrix}$$

Par construction $P^\top P=I_3$ et $A_1P=PD$, donc $\boxed{A_1=PDP^\top}$.

## I.B — Un exemple dans $\mathcal M_n(\mathbb R)$

### Q5
> [!INDICATION]
> Vérifier les axiomes d’un produit scalaire. Pour la séparation, il faut passer d’une intégrale nulle à une fonction nulle, puis à un polynôme nul.

#### Solution

L’intégrale existe, car $t\mapsto P(t)Q(t)$ est continue sur le segment. La linéarité de l’intégrale donne la linéarité par rapport à chacun des deux arguments. Comme $P(t)Q(t)=Q(t)P(t)$, la forme est symétrique.

Il reste à examiner $\phi(P,P)=\int_0^1 P(t)^2\,\mathrm dt$. Elle est positive ou nulle. Si elle est nulle, $P(t)^2$ s’annule partout sur $[0,1]$ : sinon, par continuité, cette fonction serait minorée par un réel strictement positif sur un sous-intervalle de longueur non nulle. Ainsi $P$ s’annule en une infinité de points, ce qui n’est possible que pour le polynôme nul. **La forme est donc bilinéaire, symétrique et définie positive.**

### Q6
> [!INDICATION]
> Calculer le produit scalaire de deux monômes, en conservant l’indexation à partir de zéro.

#### Solution

La base est $(1,X,\ldots,X^{n-1})$. Pour ses vecteurs d’indices $i,j$, on trouve

$$\begin{aligned}
h_{i,j}
&=\int_0^1 t^{i+j}\,\mathrm dt\\
&=\frac{1}{i+j+1}.
\end{aligned}$$

Ainsi $H=(1/(i+j+1))_{0\le i,j<n}$. Sa première ligne est $(1,1/2,\ldots,1/n)$ et son dernier coefficient diagonal est $1/(2n-1)$, ce qui permet de contrôler le décalage d’indice.

### Q7
> [!INDICATION]
> Interpréter les entrées de $U$ comme des coordonnées dans la base qui a servi à construire $H$.

#### Solution

Écrivons $U=(u_0,\ldots,u_{n-1})^\top$. Le polynôme de coordonnées $U$ est $P_U=\sum_{i=0}^{n-1}u_iX^i$. Par développement matriciel puis bilinéarité,

$$\begin{aligned}
U^\top HU
&=\sum_{i,j=0}^{n-1}u_i u_j h_{i,j}\\
&=\phi\left(\sum_{i=0}^{n-1}u_iX^i,\sum_{j=0}^{n-1}u_jX^j\right)\\
&=\int_0^1 P_U(t)^2\,\mathrm dt.
\end{aligned}$$

Le produit demandé est donc **le carré scalaire $\phi(P_U,P_U)$**.

### Q8
> [!INDICATION]
> Distinguer la symétrie des coefficients de la positivité de la forme quadratique. Pour passer de celle-ci au signe d’une valeur propre, bien choisir le vecteur $U$ de Q7.

#### Solution

Échanger $i$ et $j$ dans la formule de Q6 ne change rien : $H$ est symétrique réelle. Elle possède donc une base de vecteurs propres réels. Soit $U$ l’un de ces vecteurs, pour une valeur propre $\lambda$. Alors $U^\top HU=\lambda\|U\|^2$.

Mais $U\ne 0$, donc le polynôme $P_U$ a au moins un coefficient non nul. D’après Q5 et Q7, $U^\top HU$ est strictement positif. En divisant par $\|U\|^2$, on conclut que **chaque valeur propre de $H$ est strictement positive**.

> [!METHODE]
> Pour une matrice de produit scalaire, relier d’abord la colonne de coordonnées à l’objet qu’elle représente. La positivité vient du carré scalaire de cet objet, et non du signe des coefficients de la matrice.

## I.C — Rayon spectral

### Q9
> [!INDICATION]
> Examiner d’abord l’inversibilité de $A$, puis itérer une relation de vecteur propre jusqu’à la puissance donnée dans l’énoncé.

#### Solution

Il faut vérifier que le spectre réel n’est pas vide, puisque le rayon spectral du sujet n’est défini que dans ce cas. Si $A$ était inversible, $A^p$ le serait aussi ; cela contredit $A^p=0_n$. Le noyau est donc non trivial et 0 est valeur propre.

Pour toute valeur propre $\lambda$, soit $V$ un vecteur propre associé. L’itération de $AV=\lambda V$ donne $A^pV=\lambda^pV$. Le membre de gauche est nul, et $V$ ne l’est pas. On obtient $\lambda=0$. Le seul module à considérer est donc 0 : $\boxed{\rho(A)=0}$.

### Q10
> [!INDICATION]
> Traduire la condition définissant $C$ en une image réciproque par une fonction continue.

#### Solution

Pour $U=(u_1,\ldots,u_n)^\top$, posons $f(U)=\sum_{i=1}^n u_i^2$. La fonction $f$ est polynomiale en les coordonnées de $U$, donc continue sur $\mathbb R^n$. La sphère unité se décrit par $C=f^{-1}(\{1\})$. Le singleton est fermé dans $\mathbb R$ ; son image réciproque par $f$ est donc fermée dans $\mathbb R^n$.

### Q11
> [!INDICATION]
> Quelle propriété de la sphère faut-il ajouter à la fermeture pour appliquer le théorème des bornes atteintes en dimension finie ?

#### Solution

Tous les vecteurs de $C$ ont pour norme 1, donc $C$ est borné. Il est aussi fermé d’après Q10. Il est non vide, car il contient par exemple le premier vecteur de la base canonique.

La fonction $U\mapsto U^\top AU$ est polynomiale en les coordonnées de $U$. En prenant ensuite la valeur absolue, on conserve la continuité. Le théorème des bornes atteintes s’applique à une fonction réelle continue sur un fermé borné non vide d’un espace de dimension finie. **La fonction atteint donc un maximum sur $C$.**

### Q12
> [!INDICATION]
> Il suffit de tester le maximum sur certaines directions particulières. Quelles directions permettent de remplacer l’action de $A$ par un scalaire ?

#### Solution

Le spectre réel est supposé non vide et il est fini. Prenons une valeur propre $\lambda$ dont le module est maximal. Si $V$ est un vecteur propre correspondant, $U=V/\|V\|$ appartient à $C$. Il reste propre pour $\lambda$. On a donc

$$\begin{aligned}
|U^\top AU|
&=|\lambda|\,U^\top U\\
&=\rho(A).
\end{aligned}$$

Le maximum sur toute la sphère est au moins cette valeur. **On n’a utilisé aucune hypothèse de symétrie.**

> [!PIEGE]
> On n’a pas prouvé l’égalité. Par exemple, pour la matrice à deux lignes dont le seul coefficient non nul est $a_{1,2}=1$, le rayon spectral est nul par Q9. Pourtant, la forme quadratique vaut $1/2$ sur $(1,1)^\top/\sqrt 2$.

## I.D — Rayon spectral d’une matrice symétrique

### Q13
> [!INDICATION]
> Après Q12, quel sens d’inégalité manque-t-il ? Pour le prouver, exprimer un vecteur unitaire quelconque dans une base orthonormée propre.

> [!INDICATION]
> Repérer les poids de chacune des valeurs propres dans la forme quadratique. Que vaut la somme de ces poids ?

#### Solution

Soit $(e_i)_{1\le i\le n}$ une base orthonormée de vecteurs propres de $A$, de valeurs propres respectives $\lambda_i$. Si $U=\sum_i a_i e_i$ appartient à $C$, on a $\sum_i a_i^2=1$. Par orthogonalité, les produits croisés disparaissent :

$$U^\top AU=\sum_{i=1}^n \lambda_i a_i^2$$

Même si des valeurs propres ont des signes différents, on peut majorer le module de cette somme :

$$\begin{aligned}
|U^\top AU|
&\le \sum_i |\lambda_i|a_i^2\\
&\le \rho(A)\sum_i a_i^2\\
&=\rho(A).
\end{aligned}$$

Cette majoration vaut pour **toute** la sphère ; Q12 donne une direction qui l’atteint. Ainsi $\boxed{\max_{U\in C}|U^\top AU|=\rho(A)}$.

### Q14
> [!INDICATION]
> Reprendre l’expression avant la prise de valeur absolue et examiner le signe de chacun des termes.

#### Solution

Quand chaque $\lambda_i$ est positive ou nulle, chaque produit $\lambda_i a_i^2$ l’est aussi. La valeur absolue de la forme quadratique coïncide donc avec la forme elle-même. Par Q13,

$$\boxed{\max_{U\in C}U^\top AU=\rho(A)}$$

Dans ce cas, le rayon spectral est aussi la plus grande valeur propre, sans prise de module.

### Q15
> [!INDICATION]
> Répartir la preuve entre deux outils : la réduction diagonale pour la séparation, et l’expression comme maximum pour les opérations sur les matrices.

#### Solution

Le rayon spectral est toujours positif ou nul. S’il est nul, la seule valeur propre de la matrice symétrique $A$ est 0. Sa diagonale dans une base propre est donc nulle, ce qui donne $A=0_n$. Inversement, la matrice nulle est de rayon spectral nul.

Pour un réel $t$, on peut sortir le facteur $|t|$ du maximum de Q13, d’où $\rho(tA)=|t|\rho(A)$. Pour la somme de deux matrices symétriques, on commence **à $U$ fixé** :

$$\begin{aligned}
|U^\top(A+B)U|
&\le |U^\top AU|+|U^\top BU|\\
&\le \rho(A)+\rho(B).
\end{aligned}$$

Puisque $A+B$ est symétrique, prendre le maximum du membre de gauche donne l’inégalité triangulaire pour $\rho$. **Les axiomes d’une norme sur $\mathcal S_n(\mathbb R)$ sont vérifiés.**

> [!PIEGE]
> On ne peut pas additionner terme à terme les valeurs propres de deux matrices symétriques quelconques pour trouver celles de leur somme. Le passage par la forme quadratique évite d’avoir besoin d’une base propre commune.

## Partie II — Matrice de covariance

Notons $m=\mathbb E(Y)$ et $Y_c=Y-m$. **Rappel de cours :** la covariance de deux variables est l’espérance du produit de leurs versions centrées. Les variances étant finies, toutes les composantes de $Y$ ont des moments d’ordre deux finis.

## II.A

### Q16
> [!INDICATION]
> Lire un coefficient du produit d’une colonne par sa transposée. Pour la dernière assertion, centrer le vecteur après lui avoir ajouté la constante.

#### Solution

Le coefficient $(i,j)$ du produit $Y_cY_c^\top$ est $(Y_i-m_i)(Y_j-m_j)$. Son espérance existe par hypothèse et vaut $\operatorname{cov}(Y_i,Y_j)$. Comme l’espérance matricielle se calcule terme à terme, on a

$$\boxed{\Sigma_Y=\mathbb E(Y_cY_c^\top)}$$

Le produit des deux réels centrés ne dépend pas de leur ordre, ce qui prouve aussi la symétrie de $\Sigma_Y$.

Maintenant, pour $U$ déterministe, chaque composante $Y_i+u_i$ admet pour espérance $m_i+u_i$ par linéarité. Le vecteur centré de $Y+U$ est donc exactement $Y_c$. Les produits des composantes centrées sont les mêmes que pour $Y$ et admettent donc une espérance finie. Ainsi **$\Sigma_{Y+U}=\Sigma_Y$**.

### Q17
> [!INDICATION]
> Avant le calcul de covariance, justifier l’existence des moments : chaque ligne de $M$ fournit une combinaison linéaire finie des composantes de $Y$.

> [!INDICATION]
> Appliquer Q16 au vecteur transformé. Lors de la transposition, surveiller la place de la matrice déterministe.

#### Solution

Écrivons $Z_k=\sum_{j=1}^n m_{k,j}Y_j$. Par Cauchy-Schwarz appliquée aux deux listes de coefficients, on obtient point par point

$$|Z_k|^2\le \left(\sum_{j=1}^n m_{k,j}^2\right)\sum_{j=1}^n Y_j^2$$

Le membre de droite est intégrable. Chaque $Z_k$ a donc un moment d’ordre deux et une espérance finie. De plus, l’inégalité $2|Z_kZ_\ell|\le Z_k^2+Z_\ell^2$ justifie l’intégrabilité de chaque produit, donc l’existence de toutes les covariances.

Par linéarité, on obtient $\mathbb E(Z_k)=\sum_{j=1}^n m_{k,j}\mathbb E(Y_j)$ pour chaque $k$, d’où $\mathbb E(Z)=Mm$. Ainsi $Z-\mathbb E(Z)=MY_c$, et Q16 donne

$$\begin{aligned}
\Sigma_Z
&=\mathbb E\big((MY_c)(MY_c)^\top\big)\\
&=M\mathbb E(Y_cY_c^\top)M^\top\\
&=M\Sigma_Y M^\top.
\end{aligned}$$

> [!METHODE]
> Le vecteur transformé a $p$ composantes. Vérifier que sa matrice de covariance est bien carrée de taille $p$, même si $M$ est rectangulaire.

## II.B — Propriété des valeurs propres

### Q18
> [!INDICATION]
> Identifier la matrice qui joue le rôle de $M$ en Q17. Se rappeler dans quelle base sont exprimées les colonnes de $P$.

#### Solution

Par symétrie de $\Sigma_Y$, on dispose de la matrice orthogonale $P$ du sujet. Ses colonnes sont les vecteurs propres exprimés dans la base canonique. Si $D$ est la diagonale des valeurs propres dans le même ordre, on a $\Sigma_Y P=PD$.

Or $X=P^\top Y$. Par la loi de transformation de Q17,

$$\begin{aligned}
\Sigma_X
&=P^\top\Sigma_Y P\\
&=P^\top P D\\
&=D.
\end{aligned}$$

**La covariance est diagonale dans les nouvelles coordonnées** : les covariances entre deux coordonnées différentes de $X$ sont nulles.

### Q19
> [!INDICATION]
> Lire de deux manières le coefficient diagonal d’indice $i$ de la matrice obtenue en Q18.

#### Solution

La matrice $D$ contient les valeurs propres $\lambda_i$ de $\Sigma_Y$ dans l’ordre fixé en Q18. Comme $\Sigma_X=D$, son coefficient diagonal d’indice $i$ est la variance de $X_i$. On en déduit

$$\boxed{\lambda_i=\mathbb V(X_i)\ge 0}$$

Il n’y a pas de stricte positivité en général : un vecteur constant a par exemple une covariance nulle.

### Q20
> [!INDICATION]
> Quelle opération matricielle additionne les variances des composantes ? Quel est son comportement par changement de base ?

#### Solution

La variance totale est par définition la somme des variances individuelles, qui constituent la diagonale de la covariance. C’est donc la trace de cette matrice. Par cyclicité de la trace,

$$\begin{aligned}
\mathbb V_T(X)
&=\operatorname{tr}(P^\top\Sigma_Y P)\\
&=\operatorname{tr}(\Sigma_Y PP^\top)\\
&=\operatorname{tr}(\Sigma_Y)\\
&=\mathbb V_T(Y).
\end{aligned}$$

Les variances individuelles peuvent changer ; **c’est leur somme qui est conservée**.

## II.C — Étude de la réciproque

### Q21
> [!INDICATION]
> L’hypothèse sur l’espace probabilisé fournit des variables indépendantes. Choisir un paramètre de Bernoulli simple et fabriquer d’abord des variables centrées de variance unité.

> [!INDICATION]
> Quel est l’effet de la multiplication d’une variable par une constante sur sa variance ?

#### Solution

Sur $\Omega$, choisissons $n$ variables indépendantes $B_i$ de loi de Bernoulli de paramètre un demi. Les variables $\varepsilon_i=2B_i-1$ prennent les valeurs $-1$ et $1$ avec la même probabilité. Elles sont donc centrées et leur carré vaut 1, d’où une variance égale à 1. Elles restent indépendantes car chacune ne dépend que de $B_i$.

Posons $Z_i=\sqrt{\lambda_i}\,\varepsilon_i$. La variance est multipliée par le carré du facteur, donc $\mathbb V(Z_i)=\lambda_i$. Deux composantes distinctes sont indépendantes et ont donc une covariance nulle. Ainsi le vecteur des $Z_i$ a **exactement la covariance $D$**. Il ne prend qu’un nombre fini de valeurs. La construction fonctionne aussi pour $\lambda_i=0$ : la composante correspondante est alors nulle.

### Q22
> [!INDICATION]
> Réaliser d’abord la diagonale de la matrice dans une base propre, puis choisir la transformation qui ramène à la base canonique.

#### Solution

Par Q1, on peut écrire $A=PDP^\top$, avec $P$ orthogonale. Les coefficients diagonaux de $D$ sont les valeurs propres de $A$ ; ils sont positifs ou nuls. On construit par Q21 un vecteur aléatoire $Z$ à valeurs dans un ensemble fini et de covariance $D$.

Pour revenir à la base canonique, posons $Y=PZ$. Son ensemble de valeurs est encore fini. Par Q17,

$$\begin{aligned}
\Sigma_Y
&=P\Sigma_Z P^\top\\
&=PDP^\top\\
&=A.
\end{aligned}$$

Avec Q16 et Q19, on a prouvé une caractérisation : **symétrie et valeurs propres positives ou nulles sont nécessaires et suffisantes** pour être une matrice de covariance dans ce problème.

## II.D

### Q23
> [!INDICATION]
> Considérer une combinaison linéaire scalaire comme un cas particulier du vecteur transformé de Q17. Quelle est la taille de la matrice de transformation ?

#### Solution

$U$ étant une colonne déterministe, $U^\top$ est une matrice à une ligne et $n$ colonnes. En choisissant $M=U^\top$ et $p=1$ dans Q17, on voit que $X$ admet une covariance. Pour un scalaire, l’unique coefficient de cette matrice est la variance. D’où

$$\boxed{\mathbb V(U^\top Y)=U^\top\Sigma_Y U}$$

Cette égalité va permettre d’interpréter une direction du noyau de $\Sigma_Y$ en termes de fluctuations du vecteur $Y$.

## II.E — Image de $\Sigma_Y$

### Q24
> [!INDICATION]
> Comparer la dimension de l’image à celle de l’espace d’arrivée.

#### Solution

Le rang est la dimension de l’image. Si $r=n$, celle-ci occupe toute la dimension de $\mathbb R^n$. Elle est donc égale à l’espace d’arrivée. Quelle que soit l’issue $\omega$, le vecteur centré $Y_c(\omega)$ appartient à cet espace. L’événement considéré est donc $\Omega$ et a probabilité 1.

### Q25
> [!INDICATION]
> Pour obtenir l’orthogonalité, prendre un vecteur du noyau et écrire un vecteur de l’image comme le produit de la matrice par une colonne. Pour la supplémentarité, compter les dimensions.

#### Solution

Prenons $V\in\ker\Sigma_Y$. Pour tout $T\in\mathbb R^n$, la symétrie permet de faire agir la matrice sur le premier facteur du produit scalaire :

$$\begin{aligned}
V^\top(\Sigma_Y T)
&=(\Sigma_Y V)^\top T\\
&=0.
\end{aligned}$$

Ainsi $\operatorname{Im}\Sigma_Y\subseteq(\ker\Sigma_Y)^\perp$. Le théorème du rang donne $\dim\ker\Sigma_Y=n-r$, donc l’orthogonal du noyau est de dimension $r$. L’inclusion entre deux sous-espaces de même dimension est une égalité. **L’image est l’orthogonal du noyau**, et ces deux espaces sont supplémentaires.

### Q26
> [!INDICATION]
> Combiner le résultat sur les translations de Q16, la formule de Q23 et la définition des vecteurs $V_j$.

#### Solution

Soustraire le vecteur constant $m$ ne modifie pas la matrice de covariance. Ainsi $\Sigma_{Y_c}=\Sigma_Y$. Pour chacun des vecteurs $V_j$, la formule des variances de projections donne

$$\begin{aligned}
\mathbb V(V_j^\top Y_c)
&=V_j^\top\Sigma_Y V_j\\
&=0,
\end{aligned}$$

car $V_j$ est dans le noyau. Il n’est pas nécessaire que $Y$ lui-même soit centré pour obtenir cette variance nulle.

### Q27
> [!INDICATION]
> Une variable de variance nulle est presque sûrement constante. Comment identifier la constante ici ?

#### Solution

La variable $W_j=V_j^\top Y_c$ a pour espérance $V_j^\top\mathbb E(Y_c)$, qui vaut 0. Sa variance de Q26 est donc l’espérance de $W_j^2$. Cette espérance est nulle et s’écrit comme une somme de termes positifs ou nuls. Si $W_j$ prenait une valeur non nulle avec une probabilité strictement positive, le terme correspondant serait strictement positif. Cela prouve

$$\boxed{\mathbb P(V_j^\top Y_c=0)=1}$$

> [!PIEGE]
> Même pour une variable discrète, une égalité presque sûre n’est pas nécessairement une égalité pour toute issue de $\Omega$. On ne peut pas remplacer « presque sûrement constante » par « fonction constante » sans hypothèse supplémentaire.

### Q28
> [!INDICATION]
> Il faut que les orthogonalités obtenues séparément soient vraies simultanément. Passer à un seul événement avant d’utiliser Q25.

#### Solution

Pour chaque $j$, soit $A_j=\{V_j^\top Y_c=0\}$. Les complémentaires des $A_j$ ont tous probabilité nulle ; leur réunion finie a probabilité nulle. L’intersection des $A_j$ est donc de probabilité 1, **sans aucune hypothèse d’indépendance**.

Sur cette intersection, $Y_c$ est orthogonal à une base du noyau, donc à tout le noyau. Par Q25 il appartient à l’image de $\Sigma_Y$. En joignant le cas de rang plein de Q24, on obtient le résultat annoncé dans tous les cas :

$$\boxed{\mathbb P\big(Y_c\in\operatorname{Im}\Sigma_Y\big)=1}$$

Autrement dit, les valeurs de $Y$ se situent presque sûrement dans l’espace **affine** $m+\operatorname{Im}\Sigma_Y$, de dimension $r$.

## Partie III — Maximisation de la variance

La partie II fournit la fonction à maximiser, $q_Y(U)=U^\top\Sigma_Y U$, et la partie I explique comment la maximiser. La contrainte $\|U\|=1$ est essentielle : multiplier une projection par un réel multiplie sa variance par le carré de ce réel.

## III.A — Un exemple dans $\mathcal M_{3,1}(\mathbb R)$

### Q29
> [!INDICATION]
> Rechercher quelle étape de la réciproque de la partie II s’applique sans même effectuer de changement de base.

#### Solution

La matrice $A_2$ est diagonale et ses trois coefficients diagonaux sont positifs. Q21 s’applique directement. Par exemple, reprenons trois signes indépendants $\varepsilon_i$ équiprobables sur $\{-1,1\}$. Le vecteur

$$Y=(3\varepsilon_1,\sqrt 5\,\varepsilon_2,2\varepsilon_3)^\top$$

admet pour variances individuelles $9,5,4$ et pour covariances hors diagonale 0. C’est donc un vecteur discret de covariance $A_2$.

### Q30
> [!INDICATION]
> Dans la base canonique, écrire à la fois la variance et la contrainte d’unité. Chercher une majoration pour laquelle le cas d’égalité soit réalisable.

#### Solution

Pour tout $Y$ de covariance $A_2$ et tout $U=(u_1,u_2,u_3)^\top\in C$, Q23 donne

$$q_Y(U)=9u_1^2+5u_2^2+4u_3^2$$

Comme la somme des trois carrés est 1, on peut mesurer l’écart au plus grand coefficient :

$$9-q_Y(U)=4u_2^2+5u_3^2$$

L’écart est positif ou nul, et s’annule si et seulement si $u_2=u_3=0$. Sous la contrainte d’unité, cela laisse les deux vecteurs $\pm(1,0,0)^\top$. **Le maximum est donc 9.**

## III.B — Cas général

### Q31
> [!INDICATION]
> Relier Q23 au résultat de maximisation pour les matrices symétriques. Quelle propriété des covariances permet d’oublier les valeurs absolues ?

> [!INDICATION]
> Pour repérer les directions d’égalité, écrire la différence entre la borne obtenue et la variance comme une somme de termes positifs ou nuls.

#### Solution

La matrice $\Sigma_Y$ est symétrique et ses valeurs propres sont positives ou nulles. Par Q14, le maximum sur $C$ de sa forme quadratique existe et vaut son rayon spectral. Celui-ci est donc la plus grande valeur propre, notée $\lambda_*$. Par Q23, c’est le maximum de la variance cherchée.

Pour préciser le vecteur, prenons une base orthonormée propre $(e_i)$, de valeurs propres $\lambda_i$. En écrivant $U=\sum_i a_i e_i$ et en utilisant la contrainte $\sum_i a_i^2=1$, on trouve

$$\lambda_*-q_Y(U)=\sum_i(\lambda_*-\lambda_i)a_i^2$$

Les coefficients de droite sont positifs ou nuls. L’égalité $q_Y(U)=\lambda_*$ équivaut à $a_i=0$ pour tous les indices tels que $\lambda_i<\lambda_*$. Ainsi **tout vecteur propre unitaire $U_0$ pour $\lambda_*$ convient, et ce sont les seuls maximiseurs sur $C$**. En particulier,

$$\boxed{\max_{U\in C}\mathbb V(U^\top Y)=\mathbb V(U_0^\top Y)=\lambda_*}$$

## III.C — Étude d’un exemple

### Q32
> [!INDICATION]
> Examiner la variance de la différence de deux coordonnées distinctes. Pour la matrice, partir d’une matrice constante et ajuster uniquement sa diagonale.

#### Solution

Puisque $n\ge 2$, on peut choisir deux indices distincts $i,j$. D’après les covariances de l’énoncé,

$$\begin{aligned}
\mathbb V(Y_i-Y_j)
&=\mathbb V(Y_i)+\mathbb V(Y_j)-2\operatorname{cov}(Y_i,Y_j)\\
&=2\sigma^2(1-\gamma).
\end{aligned}$$

Cette variance ne peut être négative ; comme $\sigma^2>0$, on a $\gamma\le 1$. Le cas d’égalité n’est pas exclu.

La matrice $\sigma^2\gamma J$ fournit tous les coefficients hors diagonale demandés. Pour rétablir les coefficients diagonaux à $\sigma^2$, il faut ajouter $\sigma^2(1-\gamma)I_n$. Ainsi,

$$\boxed{\Sigma_Y=\sigma^2\big((1-\gamma)I_n+\gamma J\big)}$$

### Q33
> [!INDICATION]
> Que calcule une ligne de $J$ lorsqu’on multiplie par $U$ ? Distinguer les vecteurs dont la somme des coordonnées est nulle et la direction commune aux colonnes de $J$.

#### Solution

Posons $e=(1,\ldots,1)^\top$ et prenons $U=(u_1,\ldots,u_n)^\top$. Toutes les lignes de $J$ donnent la même somme, donc

$$JU=\left(\sum_{i=1}^n u_i\right)e$$

En appliquant la formule à $e$, on trouve $Je=ne$. Sur la droite $\mathbb R e$, la matrice agit donc par multiplication par $n$. Par ailleurs, $JU=0$ équivaut à $\sum_i u_i=0$, soit $U\in e^\perp$. Le noyau est cet hyperplan de dimension $n-1$.

Ces deux espaces sont supplémentaires et couvrent donc toute la dimension. **Les valeurs propres sont $n$ (espace propre de dimension 1) et 0 (espace propre de dimension $n-1$).** Comme $n\ge 2$, le module maximal est celui de $n$, et $e$ est un vecteur propre associé.

### Q34
> [!INDICATION]
> Utiliser l’expression de Q32 sur chacun des deux sous-espaces de Q33. Comparer les deux facteurs obtenus avant de choisir un vecteur.

#### Solution

L’identité agit de la même façon dans toutes les directions. Pour un vecteur propre de $J$ de valeur propre $\mu$, la matrice de Q32 agit donc par le scalaire $\sigma^2(1-\gamma+\gamma\mu)$. Il en résulte les deux valeurs propres suivantes pour $\Sigma_Y$ :

- sur $\mathbb R e$, la valeur $\sigma^2[1+(n-1)\gamma]$ ;
- sur $e^\perp$, la valeur $\sigma^2(1-\gamma)$.

Leur différence, dans cet ordre, est $n\sigma^2\gamma$, strictement positive par hypothèse. La direction optimale est donc la droite $\mathbb R e$. Comme $\|e\|=\sqrt n$, Q31 permet de choisir

$$\boxed{U_0=\frac{1}{\sqrt n}(1,\ldots,1)^\top}$$

La variable correspondante est la somme des $Y_i$ divisée par $\sqrt n$, et non par $n$ : on normalise la **direction**.

### Q35
> [!INDICATION]
> Au numérateur, utiliser la valeur propre associée à la direction choisie. Au dénominateur, revenir à la définition de variance totale.

#### Solution

En Q34, $U_0$ est unitaire et propre pour la plus grande valeur propre. Ainsi $\mathbb V(Z)=\sigma^2[1+(n-1)\gamma]$. La variance totale est la somme des $n$ variances diagonales, donc $\mathbb V_T(Y)=n\sigma^2$. Après simplification,

$$\boxed{\frac{\mathbb V(Z)}{\mathbb V_T(Y)}=\frac{1+(n-1)\gamma}{n}}$$

En pourcentage, cela donne $\dfrac{100[1+(n-1)\gamma]}{n}\,\%$. Quand $\gamma$ tend vers 0, la part tend vers $1/n$. Quand $\gamma=1$, elle atteint 1. La projection sur $U_0$ concentre alors toute la variance totale et les projections sur les directions orthogonales à $U_0$ ont une variance nulle.

## III.D

On revient au cas général et l’on suppose cette fois les $n$ valeurs propres distinctes. Le vecteur $U_0$ est pris unitaire, en tant que maximiseur sur $C$ de Q31. L’objectif est de trouver la meilleure projection parmi les directions encore disponibles dans $U_0^\perp$.

### Q36
> [!INDICATION]
> Reprendre l’argument d’existence de Q11. La nouvelle équation permet-elle encore d’appliquer le théorème des bornes atteintes ? Vérifier aussi qu’il reste au moins un vecteur admissible.

#### Solution

La contrainte $U_0^\top U=0$ définit le noyau d’une forme linéaire continue, donc un fermé. L’ensemble $C'=C\cap U_0^\perp$ est alors fermé dans $\mathbb R^n$ comme intersection de deux fermés. Il est borné puisqu’il est contenu dans $C$. En outre, l’orthogonal de $U_0$ est de dimension $n-1\ge 1$. En y choisissant un vecteur non nul et en le normalisant, on obtient un élément de $C'$.

Enfin, la variance $q_Y(U)$ est donnée par un polynôme de degré au plus deux en les coordonnées de $U$. La fonction $q_Y$ est donc continue sur $C'$. Le théorème des bornes atteintes sur un fermé borné non vide donne **l’existence du maximum sur $C'$**.

### Q37
> [!INDICATION]
> Avant de traiter $C'$, exploiter le cas d’égalité de Q31 pour identifier la droite de $U_0$. Où sert l’hypothèse de valeurs propres distinctes ?

> [!INDICATION]
> Décomposer ensuite un vecteur admissible dans la base propre ordonnée. Une de ses coordonnées est imposée par l’orthogonalité.

#### Solution

Prenons une base orthonormée $(e_1,\ldots,e_n)$ de vecteurs propres de valeurs propres $\lambda_1>\cdots>\lambda_n$. Puisque $U_0$ est unitaire et maximise la variance, Q31 le place dans le sous-espace propre de $\lambda_1$. Cet espace étant une droite, $U_0=e_1$ ou $U_0=-e_1$.

L’orthogonalité à $U_0$ revient donc à l’annulation de la première coordonnée dans cette base. Pour $U=\sum_{i=2}^n a_i e_i$ de norme 1,

$$\begin{aligned}
q_Y(U)
&=\sum_{i=2}^n\lambda_i a_i^2\\
&\le \lambda_2\sum_{i=2}^n a_i^2\\
&=\lambda_2.
\end{aligned}$$

Le vecteur $e_2$ est unitaire, orthogonal à $U_0$, et réalise l’égalité. Ainsi **le maximum sur $C'$ est $\lambda_2$, atteint par $U_1=e_2$**. L’autre choix de signe convient également.

> [!PIEGE]
> L’égalité de variance qui définit $U_0$ s’utilise avec la contrainte $\|U_0\|=1$. Pour un vecteur de norme arbitraire, obtenir la même valeur numérique en changeant d’échelle ne caractérise pas une direction propre.

### Q38
> [!INDICATION]
> Centrer les deux projections, puis écrire leur produit en plaçant ensemble la colonne aléatoire centrée et sa transposée. Sur quel vecteur la covariance matricielle obtenue agit-elle ?

#### Solution

Il n’est pas nécessaire de supposer $Y$ centré. Pour deux colonnes déterministes $U,V$, les projections centrées sont $U^\top Y_c$ et $V^\top Y_c$. La seconde est un scalaire, donc est aussi égale à $Y_c^\top V$. Par conséquent,

$$\begin{aligned}
\operatorname{cov}(U^\top Y,V^\top Y)
&=\mathbb E\big(U^\top Y_cY_c^\top V\big)\\
&=U^\top\Sigma_Y V.
\end{aligned}$$

Pour $U=U_0$ et $V=U_1$, la relation propre $\Sigma_Y U_1=\lambda_2 U_1$ ramène le calcul au produit scalaire de deux vecteurs orthogonaux. On obtient

$$\boxed{\operatorname{cov}(U_0^\top Y,U_1^\top Y)=0}$$

> [!PIEGE]
> Deux directions orthogonales quelconques ne donnent pas forcément des projections décorrélées : la matrice $\Sigma_Y$ intervient entre les deux vecteurs. Ici, son action préserve la direction de $U_1$. La conclusion est la décorrélation, pas l’indépendance.

## Bilan

- **Pour un maximum sur la sphère**, passer dans une base orthonormée propre : les carrés des coordonnées sont des poids positifs ou nuls de somme 1. Écrire l’écart à la plus grande valeur propre donne aussi les cas d’égalité.
- **Pour un vecteur aléatoire transformé**, centrer avant de calculer. Le produit de la colonne centrée par sa transposée explique à la fois la position de $M^\top$ dans la formule de transformation et celle de $\Sigma_Y$ dans la covariance de deux projections.
- **Pour une direction de variance nulle**, distinguer l’algèbre et la probabilité : la direction est dans le noyau ; la projection centrée est nulle presque sûrement. Pour conclure sur le vecteur entier, il faut réunir les contraintes d’une base du noyau.
- **Pour poursuivre l’analyse en composantes principales**, répéter Q37 sur l’orthogonal des directions propres déjà choisies. Les valeurs propres classent les variances obtenues, et leur somme redonne la trace, donc la variance totale : c’est un contrôle du calcul.
