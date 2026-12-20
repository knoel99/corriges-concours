# X P prime — Première composition de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d907f8c02010bca350aba77a66e2bca69db67e3#diff-6bcaf3ca18535183e6e0e8b6829997eae7b6e530a2f1632bd80b754472fa13d8) |

## Présentation du sujet

La première composition de l’École polytechnique, option P prime, dure quatre heures. Elle porte sur les applications linéaires définies sur l’espace des matrices complexes. On cherche comment une propriété conservée pour toute matrice contraint la forme de l’application.

- **Partie I.** Une décomposition en deux sous-espaces permet de diagonaliser un endomorphisme de l’espace des matrices. La suite compare son action sur le rang en dimension générale et en dimension deux.
- **Partie II.** Les matrices de rang un servent à analyser les images des produits colonne-ligne. Le calcul du rang d’une somme de deux tels produits permet de passer des restrictions à la formule valable sur tout l’espace. Le point le plus délicat est l’uniformisation du facteur gauche en II.5.c.
- **Partie III.** La conservation du déterminant fournit une information sur le rang via le degré d’un polynôme. La conservation du spectre permet ensuite de préciser le lien entre les deux facteurs de la formule.

Commencez par I et II.1, qui mobilisent des techniques courtes. En II.2 à II.5, notez explicitement quel vecteur est fixé et quel vecteur varie. Si le raccord final de II.5 vous retient, vous pouvez aborder III.1.a et III.1.b, dont les démonstrations utilisent directement le déterminant.

On note $E=\mathbb C^n$, avec $n\geq 2$, et $I$ la matrice identité. La notation $X^{\mathsf T}$ désigne la transposée ordinaire, sans conjugaison. Le spectre $\operatorname{sp}(X)$ compte les valeurs propres avec leurs multiplicités algébriques. Si $(e_i)$ est la base canonique de $E$, on pose $E_{ij}=e_i e_j^{\mathsf T}$. La matrice $E_{ij}$ a pour seul coefficient non nul un $1$ en position $(i,j)$.

## Partie I

**Rappel de cours.** Quand une forme linéaire est non nulle sur un vecteur, son noyau et la droite portée par ce vecteur sont supplémentaires. Si un endomorphisme agit par un scalaire sur chacun de deux sous-espaces supplémentaires, des bases de ces sous-espaces fournissent ensemble une base propre.

Ici, les valeurs propres de $\Gamma$ concernent un endomorphisme sur un espace de dimension $n^2$. En I.4, on compare au contraire les spectres de deux matrices d’ordre $2$.

### Q1
> [!INDICATION]
> Repérez deux classes de matrices sur lesquelles la formule de $\Gamma$ se simplifie.

> [!INDICATION]
> Pour décomposer une matrice quelconque, retranchez-lui une matrice scalaire ayant la même trace.

#### Solution

Pour $X\in\mathcal M_n(\mathbb C)$, la matrice $X-\frac{\operatorname{tr}(X)}{n}I$ est de trace nulle. Comme $\operatorname{tr}(I)=n\ne 0$, on obtient la somme directe

$$\mathcal M_n(\mathbb C)=\ker\operatorname{tr}\oplus\mathbb C I.$$

La restriction de $\Gamma$ au premier sous-espace est l’opposé de l’identité. Sur le second, $\Gamma(I)=(n-1)I$. Ces deux valeurs propres sont distinctes et les sous-espaces occupent toute la dimension. Les sous-espaces propres et les multiplicités algébriques sont donc donnés par

$$\boxed{E_{-1}(\Gamma)=\ker\operatorname{tr}}.$$

$$\boxed{m_{-1}=n^2-1}.$$

$$\boxed{E_{n-1}(\Gamma)=\mathbb C I}.$$

$$\boxed{m_{n-1}=1}.$$

> [!METHODE]
> Si une application fait intervenir à la fois $X$ et $\operatorname{tr}(X)I$, la trace permet de construire les composantes de $X$ explicitement. La restriction à chaque composante se calcule alors sans écrire la matrice de $\Gamma$ dans une base de $\mathcal M_n(\mathbb C)$, de taille $n^2\times n^2$.

### Q2
> [!INDICATION]
> Réutilisez la décomposition de I.1. Déterminez ce qu’un polynôme en $\Gamma$ fait sur chacun des deux sous-espaces.

> [!INDICATION]
> Pour calculer l’inverse, appliquez les facteurs réciproques aux deux composantes de $X$.

#### Solution

La somme des sous-espaces propres étant directe et égale à l’espace entier, **$\Gamma$ est diagonalisable**. Le polynôme suivant s’annule sur ses deux valeurs propres, donc annule $\Gamma$.

$$\boxed{P(t)=(t+1)(t-(n-1))}.$$

Les deux valeurs propres sont non nulles. L’inverse agit par multiplication par $-1$ sur les matrices de trace nulle et par $1/(n-1)$ sur les matrices scalaires. En appliquant ces deux facteurs à la décomposition de I.1, on trouve

$$\boxed{\Gamma^{-1}(X)=-X+\frac{\operatorname{tr}(X)}{n-1}I}.$$

### Q3
> [!INDICATION]
> Une matrice de trace nulle fournit le premier cas. Pour le deuxième, essayez une matrice diagonale avec un seul coefficient non nul.

> [!INDICATION]
> Pour faire baisser le rang, partez d’une image de petit rang et remontez à son antécédent grâce à I.2.

#### Solution

Pour $n\geq 3$, prenons d’abord $E_{12}$, de rang un et de trace nulle. Son image est $-E_{12}$ et **le rang reste égal à un**.

La matrice $E_{11}$ est de rang un et de trace un. Son image $I-E_{11}$ est diagonale, avec un zéro et $n-1$ coefficients égaux à un. **Le rang passe de $1$ à $n-1$.**

Enfin, pour obtenir une baisse, on prend $X=\Gamma^{-1}(E_{11})$, soit

$$X=\frac{1}{n-1}I-E_{11}.$$

Ses coefficients diagonaux sont $-(n-2)/(n-1)$ en première position et $1/(n-1)$ ailleurs. Elle est inversible et son image $E_{11}$ est de rang un. **Le rang passe de $n$ à $1$.**

> [!PIEGE]
> L’inversibilité de $\Gamma$ comme endomorphisme assure qu’une matrice non nulle a une image non nulle. Elle permet aussi de choisir une image et de calculer son antécédent. Le rang de cet antécédent se vérifie ici sur sa diagonale.

### Q4
> [!INDICATION]
> Sur une matrice générale d’ordre deux, calculez l’effet de la transposition et celui de $\Gamma$ sur chaque coefficient.

> [!INDICATION]
> Cherchez un changement de base qui permute les deux directions canoniques avec un signe. Vérifiez le spectre via le polynôme caractéristique.

#### Solution

Soit $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. Posons

$$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

Un calcul donne $JX^{\mathsf T}J^{-1}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, qui est aussi $\operatorname{tr}(X)I-X$. Ainsi,

$$\boxed{\Gamma(X)=JX^{\mathsf T}J^{-1}}.$$

Les matrices $A=J$ et $B=J^{-1}$ ont chacune pour déterminant $1$. La transposition conserve le rang et le déterminant. La conjugaison par $J$ les conserve également. Enfin, le polynôme caractéristique est invariant par ces deux opérations, puisque $\lambda I-X^{\mathsf T}$ est la transposée de $\lambda I-X$. Il s’ensuit

$$\boxed{\operatorname{rg}\Gamma(X)=\operatorname{rg}X}.$$

$$\boxed{\det\Gamma(X)=\det X}.$$

$$\boxed{\operatorname{sp}(\Gamma(X))=\operatorname{sp}(X)}.$$

> [!METHODE]
> Pour comparer les spectres avec leurs multiplicités, on peut travailler sur le polynôme caractéristique. Cette preuve s’applique aussi à une matrice ayant une valeur propre double et une seule direction propre.

## Partie II

**Rappel de cours.** La matrice $xy^{\mathsf T}$ envoie $v$ sur $x(y^{\mathsf T}v)$. Elle applique d’abord une forme linéaire à $v$, puis multiplie le résultat par un vecteur fixe. Toute ligne est la transposée d’une colonne unique. Pour récupérer la colonne $x$ à partir du produit, on peut appliquer la matrice à un vecteur sur lequel la forme $y^{\mathsf T}$ vaut $1$.

Pour un $y_0$ fixé, les matrices $xy_0^{\mathsf T}$ forment un sous-espace dont tous les éléments ont rang au plus un. Leur image par $\Phi$ a la même propriété. C’est en étudiant les sommes dans ce sous-espace qu’on détermine la forme des images.

### Q1.a
> [!INDICATION]
> Dans un sens, examinez l’image de $v$ par $xy^{\mathsf T}$. Dans l’autre, choisissez un vecteur directeur de l’espace des colonnes.

#### Solution

Si $x$ et $y$ sont non nuls, l’application $v\mapsto x(y^{\mathsf T}v)$ a pour image la droite $\mathbb Cx$, car la forme linéaire $y^{\mathsf T}$ prend toutes les valeurs complexes.

Réciproquement, si $X$ est de rang un, choisissons un vecteur non nul $x$ de son image. Chaque colonne de $X$ est un multiple de $x$. En rangeant les coefficients de ces multiples dans une ligne $y^{\mathsf T}$, on obtient

$$\boxed{X=xy^{\mathsf T}}.$$

La ligne est non nulle puisque $X\ne 0$.

### Q1.b
> [!INDICATION]
> Décomposez l’action de la somme en une application vers $\mathbb C^2$ et une application de $\mathbb C^2$ vers $E$.

> [!INDICATION]
> Pour la réciproque, prenez une base de l’image et regardez les formes linéaires qui fournissent les deux coordonnées.

#### Solution

Supposons les couples $(x,z)$ et $(y,w)$ libres. L’application $v\mapsto (y^{\mathsf T}v,w^{\mathsf T}v)$ est surjective sur $\mathbb C^2$, puisque ses formes coordonnées sont indépendantes. L’application $(a,b)\mapsto ax+bz$ est injective et son image est $\operatorname{Vect}(x,z)$. Leur composée est $xy^{\mathsf T}+zw^{\mathsf T}$, donc cette matrice a le rang deux.

Réciproquement, soit $X$ de rang deux. Dans une base $(x,z)$ de son image, les coordonnées de $Xv$ sont deux formes linéaires $y^{\mathsf T}v$ et $w^{\mathsf T}v$. Leur application à valeurs dans $\mathbb C^2$ est surjective, car $X$ atteint toute son image. Les formes sont indépendantes, donc $(y,w)$ est libre et l’on a **la décomposition $X=xy^{\mathsf T}+zw^{\mathsf T}$ avec les deux couples libres**.

> [!METHODE]
> Dans une somme de deux produits, le rang deux exige que les deux couples de facteurs soient libres. Si l’un des deux couples est lié, on peut factoriser un vecteur commun, et le rang est au plus un. On utilisera souvent ce test dans les questions suivantes.

### Q2.a
> [!INDICATION]
> Appliquez II.1.a à l’image. Pour comparer deux factorisations, commencez par comparer les droites images des deux matrices produits.

#### Solution

La matrice $xy^{\mathsf T}$ est de rang un et $\Phi$ conserve le rang. D’après II.1.a, il existe donc des vecteurs non nuls $p,q$ tels que $\Phi(xy^{\mathsf T})=pq^{\mathsf T}$.

Si $p'q'^{\mathsf T}=pq^{\mathsf T}$, l’égalité des images donne $p'=\lambda p$ pour un $\lambda\in\mathbb C^*$. En simplifiant par le facteur colonne non nul, on obtient $q'=\lambda^{-1}q$. Chaque choix de $\lambda\ne 0$ convient. **Le couple est déterminé à un changement d’échelle réciproque près.**

> [!PIEGE]
> Les deux droites de facteurs sont fixées par une matrice de rang un. Le choix d’un représentant de la droite colonne impose alors le représentant de la droite ligne. Deux normalisations indépendantes modifieraient en général la matrice.

### Q2.b
> [!INDICATION]
> Avant d’utiliser la linéarité de $\Phi$, majorez le rang de $(x_1+x_2)y_0^{\mathsf T}$, y compris si $x_1+x_2=0$.

> [!INDICATION]
> Pour étendre l’argument à un troisième facteur colonne $p\ne 0$, choisissez parmi $p_1$ et $p_2$ celui qui est indépendant de $p$.

#### Solution

Par linéarité,

$$\Phi((x_1+x_2)y_0^{\mathsf T})=p_1q_1^{\mathsf T}+p_2q_2^{\mathsf T}.$$

Le premier membre est de rang au plus un. Comme $(p_1,p_2)$ est libre, II.1.b impose que $q_1$ et $q_2$ soient colinéaires. Ils sont non nuls. Posons $q_0=q_1$.

Pour $x\ne 0$, écrivons $\Phi(xy_0^{\mathsf T})=pq^{\mathsf T}$. Le vecteur $p$ est indépendant d’au moins l’un des $p_i$, sinon les deux $p_i$ appartiendraient à la droite $\mathbb Cp$. Pour cet indice $i$, la matrice $pq^{\mathsf T}+p_iq_i^{\mathsf T}$ est l’image de $(x+x_i)y_0^{\mathsf T}$, de rang au plus un. II.1.b impose $q\in\mathbb Cq_i$, donc $q\in\mathbb Cq_0$. En absorbant le scalaire dans $p$, on obtient **un facteur ligne commun $q_0^{\mathsf T}$**. Pour $x=0$, on prend le facteur colonne nul.

> [!METHODE]
> Deux images dont les colonnes ne sont pas colinéaires servent de références. Pour chaque nouvelle image non nulle, une seule comparaison avec une référence convenable suffit. C’est ce qui permet de fixer la même ligne pour tous les $x$.

### Q2.c
> [!INDICATION]
> Évaluez la matrice $\Phi(xy_0^{\mathsf T})$ sur un vecteur approprié pour isoler le facteur colonne.

> [!INDICATION]
> Testez le noyau de l’application ainsi obtenue avec la conservation du rang de $xy_0^{\mathsf T}$.

#### Solution

Choisissons $v\in E$ tel que $q_0^{\mathsf T}v=1$. Le facteur colonne de II.2.b est alors $Ax$, où $A$ est la matrice de l’application linéaire

$$x\longmapsto\Phi(xy_0^{\mathsf T})v.$$

Si $Ax=0$, la matrice $\Phi(xy_0^{\mathsf T})$ est nulle. La conservation du rang donne $xy_0^{\mathsf T}=0$, puis $x=0$ puisque $y_0\ne 0$. Ainsi $A$ est inversible et

$$\boxed{\Phi(xy_0^{\mathsf T})=Axq_0^{\mathsf T}}.$$

> [!PIEGE]
> La relation $q_0^{\mathsf T}v=1$ demande un vecteur sur lequel une forme linéaire est non nulle, que l’on remet ensuite à l’échelle. Sur $\mathbb C$, un vecteur non nul peut vérifier $q_0^{\mathsf T}q_0=0$.

### Q3
> [!INDICATION]
> Fixez une image non nulle et utilisez son facteur colonne comme référence.

> [!INDICATION]
> Extrayez la ligne par une multiplication à gauche. Déterminez quelle multiplication matricielle représente une application linéaire sur les lignes.

#### Solution

Fixons un $x_0\ne 0$ et un facteur colonne $p_0$ de $\Phi(x_0y_0^{\mathsf T})$. Par l’hypothèse appliquée au couple $(x_0,x)$, tout facteur colonne d’une image $\Phi(xy_0^{\mathsf T})$ non nulle est colinéaire à $p_0$. En reportant le coefficient dans le facteur ligne, on écrit chaque image sous la forme $p_0q^{\mathsf T}$, avec $q=0$ pour $x=0$.

Choisissons une ligne $\ell$ telle que $\ell p_0=1$. La ligne $q^{\mathsf T}=\ell\Phi(xy_0^{\mathsf T})$ dépend linéairement de $x^{\mathsf T}$. Toute application linéaire sur les lignes est une multiplication à droite par une matrice $B$, donc $q^{\mathsf T}=x^{\mathsf T}B$. Si cette ligne s’annule, la conservation du rang donne $x=0$. Il s’ensuit que $B^{\mathsf T}$, puis $B$, est inversible. Ainsi

$$\boxed{\Phi(xy_0^{\mathsf T})=p_0x^{\mathsf T}B}.$$

### Q4.a
> [!INDICATION]
> Supposez les deux vecteurs proportionnels. Comparez les images des matrices obtenues lorsque $x$ varie et exploitez l’inversibilité de $A$.

#### Solution

Sous l’hypothèse H, $p_0$ et $q_0$ sont non nuls par conservation du rang. Si $y'_0=\lambda y_0$, alors $\lambda\ne 0$ et, pour tout $x$,

$$\lambda Axq_0^{\mathsf T}=p_0x^{\mathsf T}B.$$

En évaluant les deux membres sur un $v$ tel que $q_0^{\mathsf T}v=1$, on verrait que tout $Ax$ appartient à la droite $\mathbb Cp_0$. Cela contredit la surjectivité de $A$ puisque $n\geq 2$. **Les vecteurs $y_0$ et $y'_0$ sont linéairement indépendants.**

### Q4.b
> [!INDICATION]
> Calculez d’abord le rang avant d’appliquer $\Phi$, en utilisant II.4.a et le choix de $x$ et de $x'$ fait dans l’énoncé.

> [!INDICATION]
> Dans le calcul de l’image, relevez le facteur colonne commun aux deux termes.

#### Solution

Prenons $x=A^{-1}p_0$ et $x'$ indépendant de $x$, ce qui est possible puisque $p_0\ne 0$ et $n\geq 2$. Par II.1.b et II.4.a, la matrice $xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T}$ est de rang deux. Or

$$\Phi(xy_0^{\mathsf T}+x'(y'_0)^{\mathsf T})=p_0(q_0^{\mathsf T}+x'^{\mathsf T}B).$$

Son rang est au plus un, ce qui contredit la conservation du rang. **L’hypothèse H est impossible.**

> [!METHODE]
> En choisissant $x$ par antécédent de $p_0$, on impose un facteur commun à la sortie tout en gardant deux couples indépendants à l’entrée. Cette construction suffit avec une majoration du rang à la sortie.

### Q5.a
> [!INDICATION]
> Sortez le coefficient de proportionnalité du produit $xy^{\mathsf T}$, puis de son image par $\Phi$.

#### Solution

Si $y=\lambda y_0$ avec $\lambda\in\mathbb C$, la linéarité donne, y compris pour $\lambda=0$,

$$\boxed{\Phi(xy^{\mathsf T})=\lambda Axq_0^{\mathsf T}}.$$

### Q5.b
> [!INDICATION]
> Pour $y$ fixé, reprenez l’alternative de II.2 et II.3. Appliquez II.4 à $y_0$ et à $y$.

> [!INDICATION]
> Testez l’hypothèse que les deux facteurs lignes sont proportionnels sur une somme bien choisie de deux matrices de rang un. Pour l’unicité, revenez à II.2.a.

#### Solution

Pour $y$ indépendant de $y_0$, deux cas seulement. Ou bien il existe $x_1,x_2$ non nuls dont les facteurs colonnes $p_1,p_2$ sont libres (II.2.b : un facteur ligne $q$ fixe) ; ou bien $p_1,p_2$ sont liés quels que soient $x_1,x_2$ (II.3 : un facteur colonne $p$ fixe). Le second cas est exclu par II.4, car $y_0$ réalise déjà le premier (II.2.c). Le premier cas donne donc, comme en II.2.c, une matrice inversible $A_y$ et un vecteur $q\ne 0$ tels que

$$\boxed{\Phi(xy^{\mathsf T})=A_yxq^{\mathsf T}}.$$

Si $q$ était colinéaire à $q_0$, pour $x,z$ indépendants l’image de $xy_0^{\mathsf T}+zy^{\mathsf T}$ aurait un facteur ligne commun et serait de rang au plus un. Les deux couples de facteurs de la matrice de départ sont libres, donc II.1.b lui donne le rang deux. Ainsi **$q$ et $q_0$ sont indépendants**.

Si $(A'_y,q')$ est un autre choix, la factorisation pour un $x\ne 0$ donne $q'=cq$ avec $c\ne 0$, d’après II.2.a. En évaluant les factorisations sur un vecteur $v$ tel que $q^{\mathsf T}v=1$, on obtient $A'_y=c^{-1}A_y$. Réciproquement, ce changement laisse toutes les images inchangées. **Le choix de $A_y$ est unique à un facteur scalaire non nul près.**

### Q5.c
> [!INDICATION]
> Conservez le même $x$ de part et d’autre et appliquez $\Phi$ à $x(y_0+y)^{\mathsf T}$.

> [!INDICATION]
> Utilisez II.1.b, puis examinez l’action de $A^{-1}A_y$ sur les vecteurs d’une base et sur leurs sommes deux à deux.

> [!INDICATION]
> Une fois le facteur gauche fixé, évaluez l’image sur un choix fixe de $x$ et isolez le facteur ligne pour étudier sa dépendance en $y$.

#### Solution

Pour $y$ indépendant de $y_0$ et pour tout $x\ne 0$, la matrice $x(y_0+y)^{\mathsf T}$ est de rang un. Son image est

$$\Phi(x(y_0+y)^{\mathsf T})=Axq_0^{\mathsf T}+A_yxq^{\mathsf T}.$$

Comme $(q_0,q)$ est libre, II.1.b impose que $Ax$ et $A_yx$ soient liés. Tout vecteur non nul est donc propre pour $A^{-1}A_y$. En appliquant cet endomorphisme à chaque vecteur d’une base, puis à chaque somme de deux vecteurs distincts de la base, on voit que les valeurs propres obtenues sur les vecteurs de base sont toutes égales. Ainsi $A_y=cA$ pour un $c\ne 0$. On choisit donc $A_y=A$ en remplaçant $q$ par $cq$.

Avec II.5.a, on dispose pour tout $y$ d’une ligne $q(y)^{\mathsf T}$ telle que $\Phi(xy^{\mathsf T})=Axq(y)^{\mathsf T}$ pour tout $x$. Fixons $x_*\ne 0$ et une ligne $\ell$ telle que $\ell Ax_*=1$. Alors

$$q(y)^{\mathsf T}=\ell\Phi(x_*y^{\mathsf T}).$$

Cette expression dépend linéairement de $y^{\mathsf T}$, donc il existe une matrice $B$ telle que $q(y)^{\mathsf T}=y^{\mathsf T}B$. Si $y^{\mathsf T}B=0$, alors $\Phi(x_*y^{\mathsf T})=0$, d’où $y=0$ par conservation du rang. Ainsi $B$ est inversible et

$$\boxed{\Phi(xy^{\mathsf T})=Axy^{\mathsf T}B}.$$

> [!METHODE]
> Pour montrer qu’un endomorphisme est scalaire lorsqu’il laisse chaque droite stable, testez les vecteurs d’une base, puis les sommes de deux vecteurs de cette base. Sur ces dernières, l’unicité des coordonnées force l’égalité des deux facteurs.
>
> La normalisation $\ell Ax_*=1$ donne ensuite une expression linéaire pour le facteur de droite. Elle évite de dépendre des choix individuels de factorisation faits en II.5.b.

### Q5.d
> [!INDICATION]
> Cherchez une base de l’espace des matrices dont chaque élément est un produit colonne-ligne.

#### Solution

Les matrices $E_{ij}$ forment une base de $\mathcal M_n(\mathbb C)$. Sur chacune, II.5.c donne $\Phi(E_{ij})=AE_{ij}B$. Les deux applications étant linéaires, on obtient pour tout $X$

$$\boxed{\Phi(X)=AXB}.$$

### Q6.a
> [!INDICATION]
> Transposez la formule donnée pour $y_0$ et identifiez, dans la nouvelle écriture, le facteur qui dépend de $x$.

> [!INDICATION]
> Appliquez à $\Phi'$ le résultat obtenu dans le cas d’un facteur ligne fixe. Passez ensuite des produits colonne-ligne à la base canonique.

#### Solution

L’application $\Phi'$ définie par $\Phi'(X)=\Phi(X)^{\mathsf T}$ est linéaire et conserve le rang, comme la composée de deux applications ayant ces propriétés. Pour $y=y_0$, l’hypothèse donne

$$\boxed{\Phi'(xy_0^{\mathsf T})=B^{\mathsf T}xp_0^{\mathsf T}}.$$

La matrice $B^{\mathsf T}$ est inversible, donc II.5 s’applique à $\Phi'$ avec ce facteur gauche. Il existe une matrice inversible $C$ telle que, pour tout $x,y\in E$,

$$\boxed{\Phi'(xy^{\mathsf T})=B^{\mathsf T}xy^{\mathsf T}C}.$$

En particulier, $y_0^{\mathsf T}C=p_0^{\mathsf T}$. Par linéarité sur la base des $E_{ij}$, on a pour tout $X$

$$\boxed{\Phi'(X)=B^{\mathsf T}XC}.$$

> [!PIEGE]
> Dans la définition retenue par le sujet, $\Phi'$ transpose la sortie. Cette opération transforme une colonne fixe en ligne fixe et inverse l’ordre des facteurs d’un produit.

### Q6.b
> [!INDICATION]
> Transposez la formule finale de II.6.a en respectant l’ordre des facteurs.

#### Solution

En transposant la formule précédente, on obtient

$$\boxed{\Phi(X)=C^{\mathsf T}X^{\mathsf T}B}.$$

**Les deux formes possibles pour un endomorphisme qui conserve le rang sont donc $X\mapsto AXB$ et $X\mapsto AX^{\mathsf T}B$, avec $A$ et $B$ inversibles.** Réciproquement, ces deux formes conservent le rang par invariance sous changement de bases et par transposition.

## Partie III

**Rappel de cours.** Une matrice de rang $s$ est équivalente à une matrice diagonale ayant $s$ uns et des zéros ailleurs. Cette équivalence utilise deux matrices inversibles, une de chaque côté. La similitude utilise un même changement de base à l’entrée et à la sortie, et conserve le polynôme caractéristique.

Le déterminant est linéaire en chaque colonne lorsque les autres restent fixées. Si $s$ colonnes dépendent de façon affine d’un paramètre et si les autres sont constantes, chaque terme du développement a au plus $s$ facteurs de degré un.

### Q1.a
> [!INDICATION]
> Qu’imposent ensemble les rangs de $J_r$ et $K$ et l’égalité de leur somme avec $I$ sur leurs diagonales ?

> [!INDICATION]
> Utilisez les mêmes facteurs de changement de bases pour sortir $X$ et $Y$ du déterminant paramétré. Comptez les facteurs dépendant de $p$ sur la diagonale restante.

#### Solution

Soit $r=\operatorname{rg}X$. Les diagonales de $J_r$ et $K$ ont ensemble $n$ coefficients non nuls. Leur somme étant $I$, chaque position est couverte. Il y a donc à chaque position exactement un coefficient non nul, égal à $1$.

Écrivons $X=PJ_rQ$ et $Y=PKQ$ avec $P,Q$ inversibles, conformément à l’équivalence donnée. La diagonale de $pJ_r+K$ contient $r$ fois $p$ et $n-r$ fois $1$, d’où

$$\boxed{\det(pX+Y)=(\det P)(\det Q)p^r}.$$

**Ce monôme est de degré $r$**, avec la convention $p^0=1$ si $r=0$.

### Q1.b
> [!INDICATION]
> Ramenez la matrice coefficient de $p$ à sa forme canonique pour le rang, puis comptez les colonnes qui peuvent apporter une puissance de $p$.

> [!INDICATION]
> Identifiez ce polynôme à celui de III.1.a. Utilisez ensuite la comparaison obtenue lorsque $X$ appartient au noyau de $\Psi$.

#### Solution

Posons $s=\operatorname{rg}\Psi(X)$. Choisissons des matrices inversibles $P_1,Q_1$ telles que $\Psi(X)=P_1D_sQ_1$, où $D_s$ est diagonale avec $s$ uns suivis de zéros. Avec $Z=P_1^{-1}\Psi(Y)Q_1^{-1}$, on a

$$\det(p\Psi(X)+\Psi(Y))=(\det P_1)(\det Q_1)\det(pD_s+Z).$$

Dans le dernier déterminant, seules les $s$ premières colonnes dépendent de $p$, chacune de manière affine. Sa multilinéarité donne un polynôme de degré au plus $s$. La linéarité de $\Psi$ et la conservation du déterminant donnent, pour tout $p$,

$$\det(p\Psi(X)+\Psi(Y))=\det(pX+Y).$$

Le polynôme est donc de degré $r$ d’après III.1.a. Ainsi **$r\leq s$**. En particulier, si $\Psi(X)=0$, alors $\operatorname{rg}X=0$, donc $X=0$. La dimension étant finie, **$\Psi$ est inversible**.

> [!METHODE]
> Pour $\Psi(X)$ de rang $s$, la multilinéarité borne le degré par $s$. L’égalité des deux polynômes ne vient pas de $Y$ mais de la linéarité de $\Psi$ et de la conservation du déterminant. Le choix de $Y$, construit à partir de $K=I-J_r$, fixe ensuite le degré exactement à $r$ (III.1.a).

### Q1.c
> [!INDICATION]
> Vérifiez quelle propriété de $\Psi$ est aussi satisfaite par $\Psi^{-1}$ et reprenez l’inégalité de III.1.b.

> [!INDICATION]
> Après avoir utilisé la classification de II, évaluez le déterminant sur la matrice identité.

#### Solution

Pour toute matrice $Z$, la conservation du déterminant appliquée à $\Psi^{-1}(Z)$ donne $\det\Psi^{-1}(Z)=\det Z$. On peut donc appliquer l’inégalité de III.1.b à $\Psi^{-1}$ en $Z=\Psi(X)$. On obtient $\operatorname{rg}\Psi(X)\leq\operatorname{rg}X$. Avec l’inégalité directe, **$\Psi$ conserve le rang**.

D’après la partie II, pour des matrices inversibles $A,B$, on a l’une des deux expressions

$$\boxed{\Psi(X)=AXB}$$

ou

$$\boxed{\Psi(X)=AX^{\mathsf T}B}.$$

Dans les deux cas, la conservation du déterminant en $I$ impose

$$\boxed{(\det A)(\det B)=1}.$$

Réciproquement, cette condition suffit dans chacune des deux formes, par multiplicativité du déterminant et invariance par transposition.

> [!PIEGE]
> Pour utiliser l’argument sur l’inverse, établissez d’abord la bijectivité à partir de l’inégalité de rang, puis vérifiez la conservation du déterminant par substitution. Ces deux justifications garantissent que l’inégalité s’applique dans les deux sens.

### Q2.a
> [!INDICATION]
> Faites entrer $pI$ dans $G\Psi(\cdot)$ en exploitant la définition de $G$. Calculez séparément $\det G$.

> [!INDICATION]
> Pour passer du spectre d’une matrice écrite avec $\Psi(X)$ à celui d’une matrice arbitraire, utilisez la bijectivité et la propriété spectrale de $\Psi$.

#### Solution

La conservation du spectre entraîne celle du déterminant, donc $\Psi$ est bijective par III.1. Comme $\det\Psi(I)=1$, la matrice $G=\Psi(I)^{-1}$ existe et $\det G=1$. La linéarité donne, pour tout $p\in\mathbb C$,

$$pI-G\Psi(X)=G\Psi(pI-X).$$

En prenant les déterminants et en utilisant la conservation du déterminant, il vient

$$\boxed{\det(pI-G\Psi(X))=\det(pI-X)}.$$

Le polynôme caractéristique de $G\Psi(X)$ est donc celui de $X$, qui est aussi celui de $\Psi(X)$ par hypothèse. Comme $\Psi$ est surjective, on peut écrire toute matrice $Z$ sous la forme $\Psi(X)$. Ainsi

$$\boxed{\operatorname{sp}(GZ)=\operatorname{sp}(Z)}.$$

### Q2.b
> [!INDICATION]
> Déduisez une relation linéaire en $Z$ de l’égalité des spectres de $GZ$ et de $Z$.

> [!INDICATION]
> Testez cette relation sur les matrices élémentaires $E_{ij}$, puis injectez l’information obtenue dans les formules de III.1.c.

#### Solution

L’égalité des spectres de III.2.a entraîne l’égalité des traces. On obtient pour tout $Z$

$$\operatorname{tr}((G-I)Z)=0.$$

En prenant $Z=E_{ij}$, la trace du produit vaut le coefficient d’indices $(j,i)$ de $G-I$. Tous ces coefficients sont donc nuls, soit **$G=I$**.

Ainsi $\Psi(I)=I$. Les deux formes de III.1.c donnent alors $AB=I$, donc $B=A^{-1}$. Les deux expressions possibles sont

$$\boxed{\Psi(X)=AXA^{-1}}$$

ou

$$\boxed{\Psi(X)=AX^{\mathsf T}A^{-1}}$$

avec $A$ inversible. Réciproquement, la similitude et la transposition conservent le polynôme caractéristique, donc le spectre avec multiplicités.

> [!METHODE]
> Si $M$ est une matrice, $ME_{ij}$ n’a qu’une colonne éventuellement non nulle, la colonne $j$, égale à la colonne $i$ de $M$. Sa trace lit donc le coefficient $M_{ji}$. Connaître $\operatorname{tr}(MZ)$ pour tout $Z$ suffit à retrouver $M$.

## Bilan

- **Décomposer avant de calculer.** En I.1 et I.2, la trace fournit les projections sur les deux sous-espaces propres. Cette démarche se transpose à d’autres endomorphismes définis par une forme linéaire et un vecteur fixé.
- **Choisir des facteurs qui contrôlent le rang.** En II.1.b, écrire une somme de deux produits comme une composée permet de justifier le rang deux. En II.4.b, forcer un facteur commun rend visible la contradiction. En II.5.c, fixer le même vecteur $x$ des deux côtés isole la question des droites stables.
- **Extraire des informations par des tests.** En III.1, la perturbation $pX+Y$ rend le rang accessible par le degré du déterminant. En III.2, les tests contre les matrices élémentaires rendent chaque coefficient accessible par la trace.
- **Prérequis à revoir.** Les sommes directes, la représentation d’une application linéaire sur l’espace des lignes, l’équivalence par changements de bases, la multilinéarité du déterminant et le lien entre trace et spectre fournissent les outils du problème.

La classification se lit dans l’ordre des contraintes. Le rang autorise deux facteurs inversibles et une transposition éventuelle. Le déterminant fixe le produit des déterminants des facteurs. Le spectre force ces facteurs à être inverses.
