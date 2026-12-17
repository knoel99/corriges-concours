# ENS PC — Mathématiques-informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment comparer deux répartitions d’une même somme ? Si l’on transfère une partie de la plus grande valeur vers une plus petite, la somme reste fixe et la répartition peut devenir plus uniforme. L’épreuve ULC 523 (PC, groupe I, ENS de Paris et Lyon) donne un sens précis à cette idée et demande de construire effectivement les transformations.

Les **26 questions** se répartissent en quatre parties. Voici une répartition possible des quatre heures, qui réserve quinze minutes à la relecture.

| Partie | Objectif | Temps indicatif |
| --- | --- | --- |
| 1 | Passer des grandes coordonnées aux petites | 15 min |
| 2 | Construire les mélanges, programmer `Transf` et démontrer le théorème de Birkhoff | 90 min |
| 3 | Modifier des colorations et justifier l’algorithme `Tournoi` | 60 min |
| 4 | Utiliser la convexité pour comparer des aires et des moments | 60 min |

Les questions Q2.5, Q2.8 et Q3.6 demandent le plus de soin. En cas de difficulté en Q2.8, on peut admettre son critère pour chercher Q2.9. La partie sur les graphes reprend surtout Q2.5 et Q2.6. Les constructions de Q2.4 et Q3.4 ainsi que le calcul d’aire de Q4.3 sont de bons points de reprise.

**Conventions.** Les vecteurs sont des lignes. On écrit $e_i$ pour le $i$-ième vecteur canonique et $e$ pour le vecteur dont toutes les composantes valent un. On note $x^\downarrow$ le vecteur obtenu en triant les composantes par ordre décroissant et $\mathbb D^n$ l’ensemble des vecteurs déjà triés dans cet ordre.

La somme des $k$ plus grandes composantes est

$$S_k(x)=\sum_{i=1}^k x_i^\downarrow.$$

On convient que $S_0(x)=0$. Pour lire $y\preceq x$, on vérifie d’abord $S_n(y)=S_n(x)$. Puis à chaque rang strictement inférieur à $n$, il faut que $S_k(y)\le S_k(x)$.

**Exemple de la page 1.** Après tri des deux vecteurs de l’énoncé, on obtient les sommes suivantes.

| Rang | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $x^\downarrow=(3,1,1,-8)$, sommes cumulées | 3 | 4 | 5 | −3 |
| $y^\downarrow=(2,2,-2,-5)$, sommes cumulées | 2 | 4 | 2 | −3 |

On lit bien $y\preceq x$, même si la deuxième composante triée de $y$ dépasse celle de $x$.

## 1 — Préliminaires

**Rappel de cours.** Une relation d’ordre est réflexive, transitive et antisymétrique. L’antisymétrie exige que deux éléments comparables dans les deux sens soient égaux. Ici, le tri efface la position d’origine des composantes.

### Q1.1

> [!INDICATION]
> Chercher deux vecteurs différents que le tri ne permet plus de distinguer.

> [!INDICATION]
> Dans le cas déjà trié, comment retrouver une composante lorsqu’on connaît toutes les sommes partielles ?

#### Solution

Tout vecteur a les mêmes sommes partielles que lui-même, d’où la réflexivité. Si $z\preceq y$ et $y\preceq x$, les trois totaux sont égaux. À chaque rang, la transitivité de l’ordre sur les réels donne $S_k(z)\le S_k(x)$. La relation est donc transitive.

Reste l’antisymétrie. Les vecteurs distincts $e_1$ et $e_2$ ont le même réarrangement décroissant et se majorent mutuellement. **L’antisymétrie échoue sur $\mathbb R^n$.**

Si deux vecteurs se majorent mutuellement, toutes leurs sommes partielles triées coïncident. Or

$$x_k^\downarrow=S_k(x)-S_{k-1}(x).$$

Les réarrangements sont donc égaux, ce qui impose l’égalité des vecteurs dans $\mathbb D^n$. **La restriction à $\mathbb D^n$ est une relation d’ordre.**

> [!PIEGE]
> La majoration autorise des vecteurs incomparables même une fois le tri effectué. Par exemple, $(4,1,1)$ et $(3,3,0)$ ont même total, mais le premier est en tête au rang 1 et le second au rang 2. Un ordre n’a pas besoin d’être total.

### Q1.2

> [!INDICATION]
> Compter les termes d’une somme qui commence avec l’indice $i=0$. La compléter jusqu’à la somme totale.

#### Solution

Pour $0\le k\le n-2$, la somme des $k+1$ plus petites composantes vaut

$$\sum_{i=0}^{k}x_{n-i}^\downarrow=S_n(x)-S_{n-k-1}(x).$$

En effet, les indices utilisés vont de $n-k$ à $n$. Le dernier indice du groupe complémentaire est bien $n-k-1$. Retrancher une quantité plus grande d’un même total donne un reste plus petit. À sommes totales égales, la comparaison des préfixes est donc équivalente aux inégalités

$$\boxed{\sum_{i=0}^{k}y_{n-i}^\downarrow\ge\sum_{i=0}^{k}x_{n-i}^\downarrow}.$$

Le rang $n-k-1$ parcourt tous les entiers de $n-1$ à $1$, ce qui donne aussi la réciproque. Pour $k=n-1$, on retrouve l’égalité des totaux.

> [!METHODE]
> À total fixé, la première inégalité borne le maximum par le haut. Celle d’avant le total borne le minimum par le bas. Ces deux lectures suffisent en dimension trois et seront utilisées pour la figure 1.

### Q1.3

> [!INDICATION]
> Comparer la moyenne du premier groupe de coordonnées triées à celle du groupe restant. Où se trouve la moyenne générale ?

#### Solution

Fixons $k$ entre $1$ et $n-1$. Appelons $A$ la moyenne des $k$ plus grandes composantes et $B$ celle des autres. La plus petite valeur du premier groupe vaut au moins la plus grande du second, donc $A\ge B$. La moyenne générale est une moyenne pondérée des deux.

$$\frac{S_n(x)}n=\frac{k}{n}A+\frac{n-k}{n}B.$$

La moyenne générale vaut $1$ et est au plus égale à $A$, donc $S_k(x)\ge k$. Comme $S_k(e)=k$ et que les totaux valent $n$, il vient

$$\boxed{e\preceq x}.$$

Plus généralement, le vecteur constant de même moyenne qu’un vecteur donné est majoré par celui-ci.

## 2 — Matrices doublement stochastiques

Une matrice doublement stochastique a des coefficients positifs ou nuls et des sommes de lignes et de colonnes toutes égales à un. Chaque composante de $xP$ est une moyenne pondérée. On va déterminer tous les vecteurs que ces moyennes permettent d’atteindre simultanément.

**Rappel de cours.** Une combinaison convexe est une combinaison linéaire dont les coefficients sont positifs ou nuls et de somme un.

Avec la convention du sujet, la colonne $j$ de $Q(\sigma)$ porte son unique coefficient non nul à la ligne $\sigma(j)$. On en déduit

$$(xQ(\sigma))_j=x_{\sigma(j)}.$$

L’inverse d’une matrice de permutation est sa transposée, car ses colonnes forment une base orthonormée.

### Q2.1

> [!INDICATION]
> Multiplier la matrice par un vecteur dont toutes les composantes valent un. Selon le côté de la multiplication, quelles sommes obtient-on ?

#### Solution

Les sommes des lignes et des colonnes donnent respectivement

$$Pe^{\mathsf T}=e^{\mathsf T},$$

$$eP=e.$$

La colonne $e^{\mathsf T}$ étant non nulle, **$1$ est valeur propre de $P$**. Pour le produit, la première identité appliquée successivement aux deux facteurs donne

$$(P_1P_2)e^{\mathsf T}=P_1(P_2e^{\mathsf T}).$$

Le membre de droite vaut $P_1 e^{\mathsf T}$, soit $e^{\mathsf T}$. Du côté des colonnes, on calcule de même $e(P_1P_2)$ en commençant par $eP_1$, ce qui redonne $e$. Les coefficients de $P_1P_2$ sont des sommes de produits de réels positifs ou nuls. **Le produit est doublement stochastique.**

> [!PIEGE]
> L’énoncé manipule surtout des lignes. Pour exhiber un vecteur propre de la matrice au sens usuel, écrire le produit par une colonne à droite.

### Q2.2

> [!INDICATION]
> Commencer par l’image de $e$. Exploiter à la fois la plus grande composante et la somme totale.

> [!INDICATION]
> Pour chaque vecteur de la base, identifier $e_iP$ puis appliquer Q1.2 au rang correspondant à une seule composante.

#### Solution

Supposons $xP\preceq x$ pour toute ligne $x$. La relation $eP\preceq e$ impose à chaque composante de $eP$ d’être au plus $1$. Leur somme vaut $n$, donc $eP=e$. En effet, toute coordonnée strictement inférieure à $1$ contraindrait le total à être strictement inférieur à $n$. Chaque composante de $eP$ étant une somme de colonne, les colonnes ont toutes pour somme $1$.

La ligne $e_iP$ a pour somme celle de $e_i$, soit $1$. Par Q1.2, son minimum est au moins celui de $e_i$, soit $0$ puisque $n\ge2$. Toutes les lignes conviennent, donc **$P$ est doublement stochastique**.

### Q2.3

> [!INDICATION]
> Introduire deux permutations de tri, une à l’entrée et une à la sortie.

> [!INDICATION]
> Additionner les $k$ premières colonnes de la matrice obtenue. Relever les bornes et la somme des poids ainsi formés.

> [!INDICATION]
> Pour comparer les contributions de part et d’autre de la coupure au rang $k$, choisir comme valeur de référence $x_k^\downarrow$.

#### Solution

Soit $y=xP$ avec $P$ doublement stochastique. Choisissons des matrices de permutation $U,V$ telles que $xU=x^\downarrow$ et $yV=y^\downarrow$. On veut partir de $xU$. On doit donc commencer par défaire $U$, appliquer $P$, puis trier la sortie avec $V$. Par Q2.1, $P'=U^{-1}PV$ est doublement stochastique et

$$\boxed{y^\downarrow=x^\downarrow P'}.$$

Pour un rang $k<n$, posons $a_i=\sum_{j=1}^k P'_{ij}$. Les sommes de lignes donnent $a_i\in[0,1]$ et celles des colonnes donnent $\sum_i a_i=k$. Par conséquent,

$$\sum_{i=1}^{k}(1-a_i)=\sum_{i=k+1}^{n}a_i.$$

En additionnant les $k$ composantes de la sortie triée et en intervertissant les deux sommes finies, on trouve

$$S_k(y)=\sum_{i=1}^n a_i x_i^\downarrow.$$

On isole alors les deux groupes d’indices dans la différence.

$$S_k(x)-S_k(y)=\sum_{i=1}^{k}(1-a_i)x_i^\downarrow-\sum_{i=k+1}^{n}a_i x_i^\downarrow.$$

Dans la première somme, chaque $x_i^\downarrow$ est au moins égal à $x_k^\downarrow$. Dans la seconde, il est au plus égal à cette valeur et la somme est précédée d’un signe moins. En remplaçant toutes ces coordonnées par $x_k^\downarrow$, on obtient donc un minorant. Grâce à l’égalité des poids établie plus haut, ce minorant est nul.

Les totaux coïncident car $Pe^{\mathsf T}=e^{\mathsf T}$. Ainsi **$y\preceq x$**.

> [!PIEGE]
> Les coordonnées de $x$ peuvent être négatives. Majorer séparément chaque $a_i x_i^\downarrow$ par $x_i^\downarrow$ serait alors faux. C’est la conservation de la somme des poids qui rend la comparaison possible.

### Q2.4

> [!INDICATION]
> Écrire séparément $xI$ et $xQ$. Repérer les positions où ils diffèrent.

#### Solution

Prenons pour $Q$ la matrice qui échange $p$ et $q$. Posons $T=\lambda I+(1-\lambda)Q$ avec $\lambda\in[0,1]$. Les composantes de $xT$ hors de ces indices sont inchangées. Les deux autres sont

$$\boxed{(xT)_p=\lambda x_p+(1-\lambda)x_q},$$

$$\boxed{(xT)_q=(1-\lambda)x_p+\lambda x_q}.$$

Leur somme est conservée. En revanche, leur différence devient

$$(xT)_p-(xT)_q=(2\lambda-1)(x_p-x_q).$$

Ainsi l’écart en valeur absolue ne peut pas augmenter. La matrice $T$ est doublement stochastique par combinaison convexe de $I$ et de $Q$.

> [!METHODE]
> À $\lambda=0$, les deux valeurs sont échangées. À $\lambda=1/2$, elles prennent toutes deux leur moyenne. À $\lambda=1$, rien ne change. Ces trois tests permettent de vérifier le placement des coefficients.

### Q2.5

> [!INDICATION]
> Repérer, de gauche à droite, la première position où la valeur actuelle est trop petite. Que dit l’inégalité de préfixe à cet endroit ?

> [!INDICATION]
> Parmi les positions antérieures ayant un excédent, choisir la plus proche. Examiner alors toutes les valeurs intermédiaires.

> [!INDICATION]
> Augmenter la quantité transférée jusqu’à la première rencontre d’une valeur cible. Regarder quels préfixes sont modifiés.

#### Solution

Soient $x,y$ décroissants et distincts, avec $y\preceq x$. Soit $q$ le premier indice tel que $x_q<y_q$. Il existe puisque les totaux coïncident et que $x\ne y$. L’inégalité au rang $q$ impose un indice antérieur où $x_i>y_i$. Soit $p$ le dernier de ces indices avant $q$. Pour tout indice strictement compris entre $p$ et $q$, on a $x_i=y_i$.

Transférons de $p$ vers $q$ la quantité

$$\delta=\min(x_p-y_p,\,y_q-x_q).$$

Elle est strictement positive. Pour réaliser ce choix par un mélange, décomposons l’écart initial.

$$x_p-x_q=(x_p-y_p)+(y_p-y_q)+(y_q-x_q).$$

Le terme central est positif ou nul et les deux autres valent au moins $\delta$. Le dénominateur à utiliser est donc strictement positif et $\delta/(x_p-x_q)\le 1/2$. La transposition $(p,q)$ et le paramètre

$$\boxed{\lambda=1-\frac{\delta}{x_p-x_q}}$$

définissent donc une transformation admissible. Par Q2.4, $x'_p=x_p-\delta$ et $x'_q=x_q+\delta$.

On garde $x'_p\ge y_p$ et $x'_q\le y_q$. Les coordonnées intermédiaires coïncident avec celles de $y$, qui est décroissant. Même si les deux indices sont voisins, **$x'$ reste décroissant**. Aux deux extrémités du segment modifié, l’ordre est préservé puisque la première valeur diminue et la seconde augmente.

Seuls les préfixes de rang $p$ à $q-1$ perdent $\delta$. Pour chacun de ces rangs, les coordonnées intermédiaires s’annulent dans la différence. On obtient

$$S_k(x')-S_k(y)=S_{p-1}(x)-S_{p-1}(y)+(x_p-y_p)-\delta.$$

La différence des deux sommes au rang $p-1$ est positive ou nulle et la quantité transférée ne dépasse pas l’excédent en $p$. À partir du rang $q$, la quantité retirée est intégralement rendue. Donc $y\preceq x'$. Les égalités acquises sont conservées et le minimum choisi en crée au moins une nouvelle. **Le nombre de coïncidences augmente strictement.**

> [!PIEGE]
> Un nouveau tri peut déplacer des égalités déjà acquises. Choisir l’excédent le plus proche à gauche du premier déficit permet de justifier directement que le vecteur transformé est encore décroissant.

### Q2.6

> [!INDICATION]
> Commencer par deux vecteurs triés. Trouver un entier borné qui progresse strictement à chaque transformation.

> [!INDICATION]
> Replacer les deux permutations de tri dans la bonne succession de produits pour des vecteurs lignes.

#### Solution

Si $y=xP$ avec $P$ doublement stochastique, Q2.3 donne $y\preceq x$. Inversement, supposons $y\preceq x$ et reprenons $U,V$ de Q2.3. En partant de $x^\downarrow$, appliquons Q2.5 avec pour cible $y^\downarrow$. Les vecteurs restent décroissants et le nombre de coïncidences croît strictement. Dès que $n-1$ coordonnées coïncident, l’égalité des totaux impose la dernière.

Pour un produit $D$ d’au plus $n-1$ transformations, éventuellement vide, on obtient $yV=xUD$. La matrice $D$ est doublement stochastique puisque tous les facteurs le sont. Pour retrouver l’ordre initial de la cible, on multiplie à droite par $V^{-1}$. La matrice $P=UDV^{-1}$ est doublement stochastique par Q2.1 et vérifie $y=xP$.

**$y\preceq x$ équivaut à l’existence d’une matrice doublement stochastique $P$ telle que $y=xP$.**

### Q2.7

> [!INDICATION]
> Traduire les deux recherches de Q2.5 en deux parcours orientés en sens contraires.

> [!INDICATION]
> Partir d’une matrice identité et repérer les seules cases que le changement de deux coordonnées peut affecter.

#### Solution

Les entrées satisfont les hypothèses de Q2.5. Les indices en Python commencent à zéro. Pour des données rationnelles, on peut fournir les composantes sous forme de `fractions.Fraction` pour effectuer la division exactement.

```python
def Transf(x, y):
    n = len(x)
    q = next(i for i in range(n) if x[i] < y[i])
    p = next(i for i in range(q - 1, -1, -1) if x[i] > y[i])
    delta = min(x[p] - y[p], y[q] - x[q])
    t = delta / (x[p] - x[q])
    T = [[int(i == j) for j in range(n)] for i in range(n)]
    T[p][p] = T[q][q] = 1 - t
    T[p][q] = T[q][p] = t
    return T
```

Les deux recherches aboutissent par Q2.5. Le bloc modifié est celui de Q2.4 avec $t=1-\lambda$. **La matrice renvoyée est $T_1$**. Son écriture dense demande un temps et un espace en $\Theta(n^2)$ à coût arithmétique constant.

**Essai à la main.** Prenons $x=(7,4,3,0)$ et $y=(5,4,4,1)$. Les trois premiers préfixes ont pour avances respectives $2,2,1$ et les totaux valent $14$. Le premier déficit est en troisième position. En remontant, on saute la deuxième position, déjà exacte, et on s’arrête à la première. Le transfert vaut une unité sur un écart initial de quatre. Le programme renvoie

$$T_1=\begin{pmatrix}3/4&0&1/4&0\\0&1&0&0\\1/4&0&3/4&0\\0&0&0&1\end{pmatrix}.$$

Le produit $xT_1=(6,4,4,0)$ conserve l’égalité en deuxième position et en crée une en troisième. Il faudrait encore déplacer une unité de la première position vers la dernière pour atteindre $y$. L’énoncé demande seulement la première matrice.

> [!PIEGE]
> En Python, `[[0] * n] * n` répète une référence vers la même ligne. Une affectation sur l’une d’elles modifierait toutes les autres. La compréhension extérieure du programme crée bien une liste distincte à chaque passage.

### Q2.8

> [!INDICATION]
> Interpréter un produit non nul comme le choix d’une case autorisée dans chaque colonne, sans réutiliser une ligne.

> [!INDICATION]
> Pour une famille de colonnes, compter les lignes où elle peut choisir ses cases. Quelle obstruction donne un nombre insuffisant de lignes ?

> [!INDICATION]
> Pour la récurrence, séparer le cas où une famille propre non vide dispose du nombre exact de lignes nécessaires et celui où toute famille de ce type a une ligne de réserve.

#### Solution

Le facteur $M_{\sigma(i),i}$ se trouve dans la colonne $i$. Une permutation visite chaque ligne une fois. Un produit est donc non nul exactement quand on sait associer à chaque colonne une ligne distincte où son coefficient est non nul.

Pour un ensemble $J$ de colonnes, notons $N(J)$ les lignes qui ont au moins un coefficient non nul dans ces colonnes. Une sélection de coefficients non nuls, un par colonne et un par ligne, impose

$$|N(J)|\ge |J| \tag{1}$$

pour tout $J$. Montrons que cette condition suffit par récurrence sur $n$. C’est immédiat en taille $1$.

**Premier cas.** Il existe un ensemble non vide et propre $J$ tel que $|N(J)|=|J|$. Toutes les lignes de $N(J)$ sont nécessaires aux colonnes de $J$. On forme deux problèmes plus petits en leur réservant ces lignes.

Le carré sur les lignes $N(J)$ et les colonnes $J$ vérifie (1) pour chacune de ses familles de colonnes. Dans le carré complémentaire, les lignes disponibles pour une famille $K$ de colonnes restantes sont au nombre de

$$|N(K)\setminus N(J)|=|N(K\cup J)|-|N(J)|.$$

Comme $K$ et $J$ sont disjoints, (1) donne

$$|N(K\cup J)|\ge |K|+|J|.$$

Il reste donc bien au moins $|K|$ lignes utilisables pour $K$ en dehors des lignes réservées. La récurrence fournit deux sélections qui se réunissent en une sélection complète.

**Second cas.** Tout ensemble non vide et propre de colonnes dispose d’au moins une ligne de plus que son cardinal. Choisissons un coefficient non nul dans la première colonne et supprimons sa ligne et sa colonne. Chaque famille non vide de colonnes restantes était propre avant la suppression, puisqu’elle omet la première colonne. Elle avait donc une ligne de réserve et en a perdu au plus une. La récurrence s’applique au carré restant et on ajoute le coefficient réservé à la sélection obtenue.

Ainsi tous les produits de l’énoncé sont nuls exactement quand (1) échoue. Pour une famille fautive de $t$ colonnes, au moins $n-t+1$ lignes sont nulles sur ces colonnes. Réciproquement, supposons qu’un bloc nul ait $s$ lignes et $t$ colonnes avec $s+t=n+1$. Il laisse à ces colonnes au plus $t-1$ lignes utilisables. **C’est l’équivalence demandée.**

> [!PIEGE]
> Un déterminant nul ne suffit pas. Dans une matrice de taille deux dont toutes les entrées valent un, les deux produits sont non nuls et se compensent dans le déterminant. Ici, il faut exclure chaque produit séparément.

### Q2.9

> [!INDICATION]
> Comparer la masse totale des colonnes d’un éventuel rectangle nul à la capacité des lignes restantes.

> [!INDICATION]
> Après soustraction, vérifier séparément le signe des coefficients et les nouvelles sommes de lignes et de colonnes.

#### Solution

Supposons que $P$ contienne un bloc nul du type décrit en Q2.8. Les $t$ colonnes concernées, de somme totale $t$, devraient placer toute cette masse dans $t-1$ lignes de somme unitaire. La positivité des coefficients l’interdit. Q2.8 fournit donc une permutation $\sigma$ telle que

$$\boxed{\prod_{i=1}^{n}P_{\sigma(i),i}>0}.$$

Soit $c$ le plus petit coefficient sélectionné. Chaque coefficient vaut au plus $1$. Si $c<1$, la matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. On peut donc prendre

$$\boxed{\mu=1-c},$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}.$$

Si $c=1$, les coefficients sélectionnés épuisent chaque ligne et $P=Q(\sigma)$.

Par exemple, dans la matrice

$$P=\begin{pmatrix}2/3&1/3\\1/3&2/3\end{pmatrix},$$

on peut sélectionner la diagonale. On retranche $(2/3)I$. En divisant le reste par $1/3$, on obtient la matrice échangeant les deux coordonnées.

### Q2.10

> [!INDICATION]
> À chaque soustraction de Q2.9, quel ensemble de positions rétrécit strictement ?

> [!INDICATION]
> Déterminer sa taille minimale et identifier les matrices qui atteignent cette taille. Compter aussi le terme final.

#### Solution

Notons $m$ le nombre de coefficients strictement positifs de $P$. Chaque ligne en possède au moins un. Si $m=n$, chaque ligne et chaque colonne en possède exactement un, de valeur $1$. C’est une matrice de permutation.

Sinon, Q2.9 donne

$$P=cQ(\sigma)+(1-c)R.$$

Comme $0<c<1$, les deux poids sont strictement positifs. Les anciens zéros subsistent dans $R$ et au moins un coefficient égal à $c$ sur la sélection devient nul. Par récurrence sur $m$, on aboutit à une combinaison convexe de matrices de permutation. À chaque étape, les poids de la décomposition de $R$ sont multipliés par $1-c$ et on ajoute le poids $c$. Ils restent positifs et leur somme vaut $1$, car le total antérieur est multiplié par $1-c$ avant l’ajout de $c$. Dans l’exemple de Q2.9, l’unique extraction a donc donné à l’identité le poids $2/3$ et à la transposition le poids $1/3$.

Il y a au plus $m-n$ extractions suivies d’une dernière permutation. Puisque $m\le n^2$, on obtient le théorème de Birkhoff avec

$$\boxed{P=\sum_{\ell=1}^{k}\alpha_\ell Q_\ell},$$

$$\boxed{k\le n^2-n+1}.$$

> [!PIEGE]
> Une extraction produit un terme et laisse une matrice à décomposer. Lorsque celle-ci est déjà une matrice de permutation, elle fournit encore un terme. C’est l’origine du dernier $+1$ de la borne.

### Q2.11

> [!INDICATION]
> Appliquer les deux sens de Q2.6 et le théorème de Birkhoff. Que deviennent les combinaisons convexes après multiplication à gauche par $x$ ?

> [!INDICATION]
> Traduire les deux inégalités non triviales en contraintes sur la plus grande et la plus petite coordonnée. Repérer les sommets qui partagent une même contrainte saturée.

#### Solution

Par Q2.6 et Q2.10, les vecteurs cherchés sont exactement les combinaisons convexes des permutations de $x$. En effet, toute combinaison convexe des matrices de permutation est aussi doublement stochastique.

Ici $x^\downarrow=(3,1,0)$. Dans le plan de somme $4$, le premier rang impose un maximum au plus égal à $3$. Par Q1.2, le deuxième rang impose un minimum au moins égal à $0$. Ces conditions suffisent. La région est donc la section du cube $[0,3]^3$ par ce plan.

Un sommet de la section doit saturer au moins deux des six bornes sur les coordonnées. Sinon, on pourrait encore ajouter et retrancher une même petite quantité à deux coordonnées libres tout en restant dans la section. Les deux valeurs saturées ne peuvent être ni toutes deux nulles ni toutes deux égales à $3$, puisque la somme est $4$. Ce sont donc $0$ et $3$, la troisième valant $1$.

Sur la figure 1, l’axe projeté de $e_3$ monte, celui de $e_1$ descend vers la gauche et celui de $e_2$ descend vers la droite. Pour repérer les points à l’échelle exacte, on choisit les directions orthogonales $(-1,1,0)$ et $(-1,-1,2)$, toutes deux perpendiculaires à $(1,1,1)$. En les normalisant, on obtient les coordonnées du projeté par deux produits scalaires.

$$\pi(u,v,w)=\left(\frac{v-u}{\sqrt2},\,\frac{2w-u-v}{\sqrt6}\right).$$

Par exemple, $x$ se place en haut à gauche, et son symétrique par échange des deux premières coordonnées en haut à droite. L’ordre du contour est donné par les lettres du tableau.

| Sommet | Coordonnées avant projection | Sommet | Coordonnées avant projection |
| --- | --- | --- | --- |
| A | $(1,0,3)$ | D | $(1,3,0)$ |
| B | $(0,1,3)$ | E | $(3,1,0)$ |
| C | $(0,3,1)$ | F | $(3,0,1)$ |

```text
          A-------B
         /         \
        /           \
       /             \
      /               \
     /                 \
    /         O         \
   /                     \
  F                       C
   \                     /
    \                   /
     \                 /
      E---------------D
```

Deux sommets consécutifs ont une coordonnée commune égale à $0$ ou $3$, ce qui donne les six côtés de la section. Il faut **remplir l’hexagone ABCDEF, bord compris**. Le barycentre de ses six sommets, $(4/3,4/3,4/3)$, se projette en $O$.

> [!METHODE]
> Les arêtes successives ont alternativement pour longueur $\sqrt2$ et $2\sqrt2$ dans le plan de somme constante. La projection est une translation sur ce plan parallèle au plan de dessin, donc elle conserve ces longueurs. Un hexagone régulier donnerait un tracé erroné.

## 3 — Applications aux graphes

Les transferts portent désormais sur des entiers. Pour les couleurs, il faut réaliser une variation du profil en recoloriant des arêtes. Pour les tournois, il faut orienter toutes les paires de sommets et prouver qu’on peut terminer la construction.

### Colorations des arêtes d’un graphe

**Rappel de cours.** Le degré d’un sommet est le nombre d’arêtes qui lui sont incidentes. Dans une coloration propre des arêtes, chaque couleur apparaît au plus une fois à chaque sommet. Le profil enregistre le nombre total d’arêtes de chaque couleur.

### Q3.1

> [!INDICATION]
> Quelles composantes connexes peuvent apparaître lorsque seules deux couleurs sont disponibles ?

> [!INDICATION]
> Étudier la différence des effectifs sur chaque composante et chercher où échanger les couleurs sans créer de conflit.

#### Solution

Deux arêtes incidentes ont des couleurs distinctes. Le degré est donc au plus deux et chaque composante non réduite à un sommet est un chemin ou un cycle à couleurs alternées. Un cycle est de longueur paire et compte autant d’arêtes de chaque couleur. Sur un chemin, les effectifs diffèrent d’au plus une unité. En effet, les arêtes se regroupent par paires de couleurs différentes, à une dernière arête près si la longueur est impaire.

Puisque $p_1>p_2$, au moins un chemin a une arête de plus de couleur 1. Échanger les deux couleurs sur ce chemin entier conserve la validité de la coloration et donne **les effectifs $(p_1-1,p_2+1)$**.

On peut voir cet échange sur la figure 2 en ne gardant que les couleurs 1 et 3. Le chemin $x_5,x_4,x_1,x_6,x_3,x_2$ porte successivement les couleurs $1,3,1,3,1$. Les échanger transforme le profil complet $(3,3,2)$ en $(2,3,3)$ et laisse intactes les arêtes de couleur 2.

> [!PIEGE]
> Recolorier une arête isolément peut créer deux arêtes de même couleur à un sommet. Prendre toute une composante du sous-graphe bicolore protège aussi les deux extrémités du chemin.

### Q3.2

> [!INDICATION]
> Relire les formules de Q2.4. Quelle fraction de la différence initiale faut-il transférer ?

#### Solution

L’entier $d=q_j-q_i$ est au moins $1$. D’après Q2.4, le mélange de paramètre $\lambda$ associé à la transposition des indices $j$ et $i$ retire à la première valeur la quantité

$$q_j-(qT)_j=(1-\lambda)d.$$

Pour obtenir l’unité, on prend $\lambda=1-1/d$. La condition $d\ge1$ garantit que ce paramètre appartient à $[0,1]$. Par conservation de la somme, le receveur gagne une unité et le vecteur obtenu est $q'=q-e_j+e_i$. Par Q2.3,

$$\boxed{q'\preceq q}.$$

Pour $d=1$, les deux valeurs sont simplement échangées.

### Q3.3

> [!INDICATION]
> Isoler les arêtes de deux couleurs et reprendre le choix des indices de Q2.5.

> [!INDICATION]
> Vérifier ce que deviennent les préfixes si l’on transfère une seule unité. Pour la terminaison, mesurer la distance entre les effectifs actuels et la cible.

#### Solution

Soit $p$ le profil d’une coloration. On vise un profil $q\in\mathbb N^n$ tel que $q\preceq p$. Renommons les couleurs pour ranger $p$ dans l’ordre décroissant et visons d’abord $q^\downarrow$, désormais noté $q$. Tant que $p\ne q$, prenons comme en Q2.5 le premier déficit $i$ et le dernier excédent $j$ avant lui. Par intégralité, $p_j-1\ge q_j$ et $p_i+1\le q_i$. Comme $q_j\ge q_i$, la couleur $j$ est plus fréquente que la couleur $i$.

Appliquons Q3.1 au sous-graphe des deux couleurs, sans modifier les autres. Le nouveau profil est $p'=p-e_j+e_i$. Q3.2 donne $p'\preceq p$. Deux vérifications permettent de recommencer.

- Les positions strictement comprises entre $j$ et $i$ coïncident avec la cible. Les deux nouvelles valeurs restent de part et d’autre des valeurs cibles respectives. L’ordre décroissant est donc conservé.
- Les seules sommes partielles qui diminuent sont celles des rangs $j$ à $i-1$. Avant le transfert, chacune avait sur la cible une avance au moins égale à $p_j-q_j$, soit au moins une unité. Ainsi $q\preceq p'$.

À la différence du choix maximal en Q2.5, une unité peut ne créer aucune coïncidence nouvelle. Utilisons donc une autre quantité pour prouver l’arrêt.

À chaque étape, $\sum_\ell|p_\ell-q_\ell|$ diminue de deux. On atteint donc la cible en un nombre fini d’étapes. On lui rend l’ordre initial par renommage des couleurs. **Le graphe est $(q_1,\ldots,q_n)$-coloriable.**

> [!PIEGE]
> La seule relation $p'\preceq p$ ne garantit pas que la cible reste accessible. Le choix du donneur et du receveur sert à préserver aussi $q\preceq p'$.

### Tournois

**Rappel de cours.** Chaque paire de sommets distincts porte exactement un arc. Avec la convention de l’énoncé, la ligne $i$ de $M$ code les victoires de $x_i$ et sa colonne code ses défaites. La diagonale est nulle. Sur la figure 3, $x_1$ bat ses trois adversaires et les trois autres forment un cycle, d’où le score $(3,1,1,1)$.

### Q3.4

> [!INDICATION]
> Classer les équipes de la plus forte à la plus faible et choisir les résultats en accord avec ce classement.

#### Solution

Orientons chaque paire de $x_i$ vers $x_j$ lorsque $i<j$. Le sommet $x_i$ bat exactement les $n-i$ sommets suivants. **Le score est $(n-1,n-2,\ldots,1,0)$.** Pour quatre sommets, la matrice obtenue est

$$M=\begin{pmatrix}0&1&1&1\\0&0&1&1\\0&0&0&1\\0&0&0&0\end{pmatrix}.$$

Les sommes de lignes donnent bien $(3,2,1,0)$.

### Q3.5

> [!INDICATION]
> Utiliser Q1.2. Combien de victoires sont nécessairement acquises à l’intérieur d’un groupe de $k$ équipes, quels que soient les résultats des autres matchs ?

#### Solution

Tout ensemble de $k$ sommets totalise au moins $\binom{k}{2}$ victoires, car chaque paire interne apporte une victoire. C’est donc vrai pour les $k$ plus petits scores. Les résultats contre les équipes extérieures au groupe ne peuvent qu’ajouter des victoires. Or les $k$ plus petites composantes de $(n-1,\ldots,0)$ sont les entiers de zéro à $k-1$, de somme

$$\sum_{j=0}^{k-1}j=\binom{k}{2}.$$

Pour $k=n$, il y a exactement une victoire par paire. Q1.2 conclut que

$$\boxed{s\preceq(n-1,n-2,\ldots,0)}.$$

### Q3.6

> [!INDICATION]
> Avant le tri, distinguer les préfixes entièrement battus par $x_n$ et ceux qui contiennent aussi des vainqueurs de $x_n$. Pour ces derniers, ajouter $s_n$ à la somme initiale.

> [!INDICATION]
> Après le tri, étudier l’écart entre la somme des $k$ plus petits scores résiduels et la borne de Q3.5. En cas d’échec, considérer le premier rang du minimum de cet écart.

> [!INDICATION]
> Que peut valoir le saut entre deux scores triés de part et d’autre de ce rang ? Le comparer à l’amplitude possible d’une inversion avant le tri.

#### Solution

Les scores sont maintenant **croissants**. Posons $a=s_n$ et $m=n-1$. La majoration donne $a\le m$. Par Q1.2, si $L_k$ est la somme des $k$ premiers scores, on a

$$L_k\ge\binom{k}{2}$$

avec égalité pour $k=n$. Au premier passage, $x_n$ bat les $a$ premiers sommets. Chacun des $m-a$ autres remporte une victoire contre lui. Notons $u$ le vecteur des scores restant à réaliser avant le tri. Pour $j\le a$, la défaite ne change rien et $u_j=s_j$. Pour $a<j\le m$, la victoire déjà acquise donne $u_j=s_j-1$.

**Pourquoi examiner le tri ?** Prenons le score $(2,2,2,2,2)$, admissible par Q1.3 appliquée à la moyenne des scores. Suivons le premier passage de la boucle sur les cinq équipes.

| Étape | Scores actifs | Somme des deux premières valeurs |
| --- | --- | --- |
| Avant les matchs du sommet 5 | $(2,2,2,2,2)$ | 4 |
| Après les lignes 2 et 3 | $(2,2,1,1)$ | 4 |
| Après le tri des quatre premiers | $(1,1,2,2)$ | 2 |

Le préfixe de longueur deux a changé. Il faut donc démontrer les bornes en deux temps.

**Avant le tri.** Notons $U_k$ la somme des $k$ premiers termes de $u$. Pour $k\le a$, elle vaut $L_k$. Pour $k>a$, elle vaut $L_k+a-k$. Or $L_k+a$ est la somme des scores des $k$ premiers sommets et du dernier. Elle est au moins égale à la somme des $k+1$ plus petits scores, elle-même au moins égale à $\binom{k+1}{2}$. On utilise ici la propriété numérique du vecteur de départ. On n’a pas encore construit de tournoi. Comme $\binom{k+1}{2}-k=\binom{k}{2}$, on obtient dans les deux cas

$$U_k\ge\binom{k}{2}.$$

On a retranché du total $a$ puis $m-a$ unités, d’où $U_m=\binom{m}{2}$.

**Après le tri.** Notons $v=(s'_1,\ldots,s'_m)$ le tri croissant de $u$ et posons

$$D_k=\sum_{j=1}^k v_j-\binom{k}{2}.$$

Aux deux bornes, $D_0$ et $D_m$ sont nuls. Si le minimum est négatif, le premier rang $k$ où il est atteint est strictement intérieur. Alors $D_k<D_{k-1}$ et $D_{k+1}\ge D_k$. Pour chaque indice $j$ à partir de $1$, on calcule

$$D_j-D_{j-1}=v_j-(j-1).$$

Au rang $k$, cette différence est strictement négative, donc au plus $-1$ puisqu’elle est entière. Au rang suivant, elle est positive ou nulle. Ainsi

$$v_k\le k-2,$$

$$v_{k+1}\ge k.$$

Or pour $i<j$, on a toujours $u_i\le u_j+1$, puisque les scores étaient croissants et que chacun perd au plus une unité. Si les $k$ plus petites valeurs n’occupaient pas déjà les $k$ premières positions de $u$, l’une des plus grandes précéderait l’une des plus petites. La première vaudrait au moins $k$ et la seconde au plus $k-2$. Cela exigerait une inversion d’amplitude au moins deux, ce qui est impossible. Les $k$ premiers termes de $v$ ont donc pour somme $U_k$. Cela contredit $D_k<0$.

Tous les $D_k$ sont donc positifs ou nuls. Q1.2 donne

$$\boxed{(s'_{n-1},\ldots,s'_1)\preceq(n-2,n-3,\ldots,0)}.$$

**Récurrence.** Au début du passage d’indice $i$, seules les paires entre les $i$ premiers sommets restent à orienter. Leurs scores actifs sont les nombres de victoires restant à leur attribuer. La propriété démontrée assure qu’ils sont entiers, croissants, non négatifs et au plus égaux à $i-1$. Les lignes 2 et 3 orientent exactement une fois chaque paire active contenant $x_i$ et décomptent les victoires obtenues par ses adversaires.

Le passage de $M$ à $Q^{-1}MQ$ renumérote simultanément les deux extrémités des arcs suivant le tri $sQ$. En effet, si $Q=Q(\sigma)$, alors

$$(Q^{-1}MQ)_{j\ell}=M_{\sigma(j),\sigma(\ell)}.$$

Le même ancien sommet $\sigma(j)$ fournit le nouveau score d’indice $j$ et la nouvelle ligne $j$. La colonne correspondante est déplacée avec lui. Le tri préserve donc les résultats déjà attribués, même quand le départage des ex æquo est arbitraire. La propriété se transmet aux $i-1$ sommets restants, jusqu’au dernier sommet, dont le score résiduel est nécessairement nul par égalité des totaux. **La matrice finale représente un tournoi de score initial à permutation des indices près.**

> [!PIEGE]
> Un score stocké en fin de tableau est celui du sommet au moment où l’algorithme l’a traité. Pour retrouver les scores complets, sommer les lignes de la matrice finale.

## 4 — Schur-croissance et polygones

Une fonction Schur-croissante respecte la majoration. Cela signifie que $y\preceq x$ entraîne $f(y)\le f(x)$. Une fonction croissante au sens usuel respecte la comparaison coordonnée par coordonnée. La question Q4.2 combine précisément ces deux propriétés.

**Rappel de cours.** Si $g$ est convexe sur un intervalle, pour des points $z_i$ de cet intervalle et des poids positifs ou nuls de somme un, l’inégalité de convexité donne

$$g\left(\sum_i a_i z_i\right)\le \sum_i a_i g(z_i).$$

On l’obtient par récurrence à partir du cas à deux points en regroupant les premiers termes selon leur poids total. Si $g$ est strictement convexe, l’égalité impose que les points de poids non nul soient tous confondus. Les inégalités changent de sens pour une fonction concave.

### Q4.1

> [!INDICATION]
> Comparer un vecteur à chacun de ses réarrangements. Pour le sens nécessaire, prolonger un mélange de deux composantes aux autres coordonnées.

> [!INDICATION]
> Pour la réciproque, retrouver dans la preuve de Q2.6 les opérations élémentaires entre deux vecteurs comparables.

#### Solution

Un vecteur et chacune de ses permutations se majorent mutuellement. Toute fonction Schur-croissante prend donc la même valeur sur ces vecteurs. **Elle est symétrique.**

Si un couple est majoré par un autre, Q2.6 en dimension deux fournit une matrice doublement stochastique transformant le second en premier. Complétons-la par l’identité sur les autres coordonnées. La matrice obtenue reste doublement stochastique, donc Q2.3 étend la majoration aux vecteurs complétés par les mêmes coordonnées. On peut appliquer la Schur-croissance de $f$ à ces deux vecteurs. Toute section $f_x$ est ainsi Schur-croissante.

Réciproquement, la symétrie permet de placer toute paire de coordonnées en tête. Après un mélange de Q2.4, le nouveau couple est majoré par l’ancien d’après Q2.3 en dimension deux. Par hypothèse sur les sections, ce mélange ne peut donc augmenter $f$. D’après la construction de Q2.6, toute majoration s’obtient par de tels mélanges et des permutations. **Les deux conditions suffisent.** Pour $n=2$, la condition sur les deux arguments porte sur $f$ elle-même.

### Q4.2

> [!INDICATION]
> Représenter $y$ comme un produit $xP$ puis exploiter la convexité dans chaque colonne.

> [!INDICATION]
> Chercher un vecteur intermédiaire auquel comparer $(g(y_1),\ldots,g(y_n))$ au sens usuel avant d’utiliser la Schur-croissance.

#### Solution

Écrivons $G(x)=(g(x_1),\ldots,g(x_n))$. Si $y\preceq x$, Q2.6 fournit $y=xP$ avec $P$ doublement stochastique. La composante d’indice $j$ s’écrit

$$y_j=\sum_{i=1}^n P_{ij}x_i.$$

Les poids sont positifs ou nuls et de somme un, car ils proviennent d’une même colonne. La convexité de $g$ donne

$$g(y_j)\le\sum_{i=1}^n P_{ij}g(x_i).$$

Ainsi $G(y)$ est inférieur ou égal à $G(x)P$ coordonnée par coordonnée. La croissance usuelle de $\phi$ entraîne

$$\phi(G(y))\le\phi(G(x)P).$$

Par Q2.3, $G(x)P\preceq G(x)$. La Schur-croissance de $\phi$ donne alors $\phi(G(x)P)\le\phi(G(x))$. On obtient **$\psi(y)\le\psi(x)$**, comme voulu.

> [!PIEGE]
> La somme des $g(y_j)$ peut être plus petite que celle des $g(x_j)$. On ne peut alors pas affirmer que $G(y)\preceq G(x)$. Le vecteur intermédiaire $G(x)P$ conserve exactement la somme nécessaire.

### Q4.3

> [!INDICATION]
> Décomposer le polygone en triangles de sommet commun. Sur quel intervalle varient les angles si le centre est intérieur ?

> [!INDICATION]
> Étudier le signe de la dérivée seconde de la fonction qui intervient dans chaque aire et choisir son signe pour appliquer Q4.2.

#### Solution

Les écarts angulaires successifs, pris dans le sens trigonométrique, ont pour somme $2\pi$. Si $O$ est intérieur, chaque écart est inférieur à $\pi$, sinon tous les sommets seraient dans un même demi-plan fermé de frontière passant par $O$. Sur la figure 4, le segment qui relie deux sommets successifs forme avec leurs rayons un triangle de côtés adjacents de longueur un. En prenant l’un des rayons pour base, la hauteur associée est $\sin\theta_i$. Les triangles $OA_iA_{i+1}$, avec $A_{n+1}=A_1$, recouvrent exactement le polygone sans superposition de leurs intérieurs. Ils donnent l’aire

$$\boxed{\mathcal A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i}.$$

Sur $[0,\pi]$, la fonction $-\sin$ est convexe car sa dérivée seconde est le sinus. La somme des coordonnées est croissante au sens usuel et Schur-croissante, car deux vecteurs comparables ont même somme. Q4.2, dont la preuve vaut sur un intervalle stable par moyennes, montre que $-\mathcal A$ est Schur-croissante. **L’aire est Schur-décroissante.**

### Q4.4

> [!INDICATION]
> Comparer chaque famille d’angles au vecteur de même moyenne à coordonnées toutes égales. Relire la condition géométrique de Q4.3.

> [!INDICATION]
> Si un écart dépasse $\pi$, raisonner en aires orientées. Comparer sa contribution et celle d’un autre écart à ce qu’on obtiendrait en partageant leur somme en deux parts égales.

#### Solution

Par le raisonnement de Q1.3, le vecteur constant $\bar\theta=(2\pi/n)e$ est majoré par tout vecteur d’écarts admissible. Si un écart vaut $\pi$, le côté correspondant est un diamètre et le triangle associé est d’aire nulle. La formule de Q4.3 s’étend donc à ce cas. Pour des écarts dans $[0,\pi]$, la Schur-décroissance donne le maximum en $\bar\theta$, avec égalité seulement pour des écarts égaux par stricte concavité du sinus.

**Centre extérieur.** Choisissons un point intérieur $B$ et notons $a_i=\overrightarrow{OA_i}$ et $b_0=\overrightarrow{OB}$. Les triangles ayant pour sommet $B$ donnent l’aire par la somme de leurs déterminants divisée par deux. Par bilinéarité et antisymétrie,

$$\det(a_i-b_0,a_{i+1}-b_0)=\det(a_i,a_{i+1})+\det(b_0,a_i-a_{i+1}).$$

La somme des vecteurs $a_i-a_{i+1}$ sur un tour est nulle. La somme des déterminants ne dépend donc pas du choix de l’origine. En revenant à $O$, on retrouve la même formule d’aire avec les sinus des écarts orientés, même si l’un de ces sinus est négatif.

Si un écart $\alpha$ dépasse $\pi$, choisissons un autre écart $\beta$. La somme des deux est strictement inférieure à $2\pi$ car $n\ge3$. Remplaçons-les par leur moyenne $b=(\alpha+\beta)/2$. Ces nouveaux écarts sont positifs et leur somme sur un tour reste $2\pi$. Ils définissent bien un nouveau polygone inscrit en reportant les angles à partir du premier sommet. L’identité de somme des sinus donne

$$\sin\alpha+\sin\beta=2\sin b\cos\frac{\alpha-\beta}{2}.$$

Le gain d’aire est

$$\mathcal A_{\mathrm{nouvelle}}-\mathcal A_{\mathrm{ancienne}}=\sin b\left(1-\cos\frac{\alpha-\beta}{2}\right).$$

Comme $0<b<\pi$ et $0<\alpha-\beta<2\pi$, ce gain est strictement positif. Tous les écarts sont désormais inférieurs à $\pi$. Ainsi **seul le polygone régulier, à rotation près, maximise l’aire**, et

$$\boxed{\mathcal A_{\max}=\frac n2\sin\frac{2\pi}{n}}.$$

> [!PIEGE]
> Si les sommets sont regroupés sur un petit arc, l’écart qui referme le tour dépasse $\pi$. Sa contribution est négative. Prendre les valeurs absolues des aires des triangles ferait compter une région extérieure au polygone.

### Q4.5

> [!INDICATION]
> Traduire l’appartenance au demi-plan délimité par une tangente à l’aide du produit scalaire avec sa normale unitaire.

> [!INDICATION]
> Dans l’intervalle séparant deux normales successives, chercher lesquelles donnent la contrainte la plus forte. Pour $r>1$, calculer l’angle exclu à chaque extrémité.

> [!INDICATION]
> Tenir compte du cas où les deux zones exclues se recouvrent. Quelle opération sur une fonction affine permet de garder une longueur positive ou nulle ?

#### Solution

**Passage aux tangentes.** Dans la figure 5, $A_i$ désigne un point de tangence. On identifie un point à son vecteur depuis $O$. La tangente en $A_i$ est perpendiculaire au rayon unité, donc elle a pour équation $X\cdot A_i=1$. Le produit scalaire est nul au centre. Le polygone est l’intersection des demi-plans $X\cdot A_i\le1$. Les écarts entre normales successives sont inférieurs à $\pi$. Sinon, la direction médiane d’un tel écart ferait avec chaque normale un angle d’au moins $\pi/2$. Toute la demi-droite issue de $O$ dans cette direction satisferait les contraintes, ce qui contredirait le caractère borné du polygone.

Pour $0\le r\le1$, tout le cercle est conservé et $h_r=2\pi r$. Pour $r>1$, posons

$$\alpha_r=\arccos(1/r).$$

**Calcul dans un secteur.** Prenons un point $X$ du cercle de rayon $r$. Notons $d$ sa distance angulaire à une normale $OA_j$, prise dans $[0,\pi]$. Alors

$$X\cdot A_j=r\cos d.$$

Le cosinus décroît sur cet intervalle. La contrainte de la tangente est donc satisfaite exactement quand $d\ge\alpha_r$.

Considérons le secteur entre $OA_i$ et $OA_{i+1}$. Pour un point à l’angle $u$ depuis $OA_i$, la normale la plus proche est l’une de ces deux directions. En effet, sur le cercle des directions, pour rejoindre une autre normale, on doit d’abord franchir l’une de ces deux extrémités. La distance angulaire minimale est $\min(u,\theta_i-u)$. C’est elle qui donne le plus grand produit scalaire avec le point du cercle. Ce point est donc dans le polygone si et seulement si chacune des deux distances est au moins $\alpha_r$.

On retire donc un angle $\alpha_r$ de chaque côté de l’intervalle initial. S’il est trop court, aucun arc de longueur positive ne subsiste. Notons $z_+=\max(z,0)$. L’arc conservé a pour longueur $r(\theta_i-2\alpha_r)_+$. Ainsi, pour $r>1$,

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\alpha_r)_+}.$$

**Prolongement.** Les angles géométriques ont une somme et un domaine imposés. La formule obtenue garde un sens pour n’importe quel vecteur réel. La partie positive d’une fonction affine est convexe, comme maximum de cette fonction et de la fonction nulle. Par Q4.2 appliquée à la somme, cette expression définit un **prolongement Schur-croissant sur $\mathbb R^n$**. Pour les rayons inférieurs ou égaux à un, le prolongement constant convient.

> [!METHODE]
> Pour vérifier la formule, prendre un carré circonscrit. Les écarts valent $\pi/2$. À $r=\sqrt2$, les quatre sommets sont encore sur le cercle, mais la longueur totale conservée vaut déjà zéro.

### Q4.6

> [!INDICATION]
> Écrire les intégrales en coordonnées polaires. Pour un rayon fixé, distinguer mesure angulaire et longueur de l’arc conservé.

> [!INDICATION]
> Comparer les longueurs rayon par rayon. Pour l’unicité, chercher les rayons proches de la distance du sommet le plus éloigné de chaque polygone.

#### Solution

À $n$ fixé, Q1.3 et Q4.5 donnent $h_r(\bar\theta)\le h_r(\theta)$ pour tout rayon. Pour chaque rayon strictement positif, soit $\omega(r)$ la mesure totale des angles dont le point correspondant est dans le polygone. La longueur des arcs vaut $h_r=r\omega(r)$. Or en coordonnées polaires,

$$\mathrm dx\,\mathrm dy=r\,\mathrm dr\,\mathrm d\varphi.$$

Après intégration par rapport à l’angle, la longueur $h_r$ inclut donc déjà le facteur $r$ de l’élément d’aire. Le bord du polygone ne modifie pas les intégrales. Ainsi

$$J(\theta)=\int_0^{+\infty}r^2 h_r(\theta)\,\mathrm dr,$$

$$\mathcal A(\theta)=\int_0^{+\infty}h_r(\theta)\,\mathrm dr.$$

Les poids $r^2$ et $1$ étant positifs ou nuls, les deux intégrales respectent la comparaison des longueurs. **Le polygone régulier circonscrit minimise à la fois le moment et l’aire.** Si les écarts ne sont pas tous égaux, le plus grand, noté $\theta_*$, dépasse $2\pi/n$. Pour tout rayon de l’intervalle

$$I=\left]\frac1{\cos(\pi/n)},\,\frac1{\cos(\theta_*/2)}\right[,$$

l’angle exclu $\alpha_r$ de Q4.5 dépasse $\pi/n$ et reste inférieur à $\theta_*/2$. Le régulier ne conserve donc aucun arc tandis que l’écart maximal en conserve un de longueur strictement positive. Les deux minima sont donc stricts à rotation près.

Pour les calculer, découpons le régulier en $2n$ triangles rectangles de hauteur $1$ et de base $t=\tan(\pi/n)$. Dans chacun, la distance radiale maximale à l’angle $u$ depuis la normale vaut $1/\cos u$. L’aire de chaque triangle vaut $t/2$. Pour le moment, l’intégration radiale en la variable $\rho$ donne

$$\int_0^{1/\cos u}\rho^3\,\mathrm d\rho=\frac{1}{4\cos^4 u}.$$

En sommant sur les $2n$ triangles, on obtient

$$\boxed{\mathcal A_{\min}=nt},$$

$$J_{\min}=\frac n2\int_0^{\pi/n}\frac{\mathrm du}{\cos^4 u}.$$

Avec le changement de variable $v=\tan u$, l’intégrande devient $(1+v^2)\,\mathrm dv$, d’où

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}.$$

> [!PIEGE]
> Une différence sur un seul rayon ne suffit pas à distinguer deux intégrales. L’intervalle de rayons où les longueurs diffèrent strictement établit l’unicité des deux minima.

## Bilan

**Pour identifier une majoration**, trier, vérifier le total puis choisir le sens de lecture le plus simple. En Q3.5, les petites sommes sont directement liées au nombre de rencontres d’un groupe. En Q2.3, la lecture par les grandes sommes permet de comparer deux groupes de poids de même masse.

**Pour construire**, suivre une quantité qui garantit l’arrêt. Le nombre de positions déjà correctes augmente en Q2.5. Le nombre de coefficients strictement positifs diminue en Q2.10. La distance à la cible décroît en Q3.3. Dans `Tournoi`, le nombre de sommets actifs diminue et il faut encore prouver que le problème restant satisfait les mêmes hypothèses, même après le tri.

**Pour chercher un extremum**, tester le vecteur constant de même somme puis déterminer le sens de variation par mélange. La concavité du sinus permet de maximiser l’aire inscrite sur le domaine approprié. La convexité de la partie positive permet de minimiser chaque longueur d’arc conservée pour le polygone circonscrit. L’intégration contre un poids positif préserve cette dernière comparaison.

**Pour s’entraîner**, refaire Q2.7 sur le couple proposé, puis retrouver sans calculatrice les valeurs de Q4.6 pour un carré. Le carré circonscrit au cercle unité a pour côté $2$, pour aire $4$ et pour moment de rotation $8/3$.
