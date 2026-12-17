# Centrale-Supélec PC — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve propose d'étudier les matrices qui préservent la forme bilinéaire de matrice $J_n$. Pour une matrice orthogonale, on sait construire une base à partir de vecteurs unitaires perpendiculaires. Que faut-il imposer de plus à ces vecteurs pour que la matrice de la base soit symplectique ? La réponse sert deux fois : pour diagonaliser une matrice symétrique, puis pour réduire une matrice antisymétrique sans chercher à la diagonaliser sur $\mathbb R$.

- **Partie I, Q1 à Q6** : la dimension deux permet de traduire la condition symplectique en un calcul de déterminant.
- **Partie II, Q7 à Q15** : on passe de la forme bilinéaire à des relations entre colonnes. La convention de signe de $J_n$ joue ici un rôle essentiel.
- **Partie III, Q16 à Q18** : trois manipulations de l'identité de définition établissent les propriétés algébriques nécessaires à la suite.
- **Partie IV, Q19 à Q26** : le théorème spectral fournit des espaces propres orthogonaux ; il reste à choisir, à l'intérieur de ces espaces, des bases compatibles avec $J_n$.
- **Partie V, Q27 à Q36** : on applique la partie IV au carré de la matrice. La principale difficulté est la construction de sous-espaces stables lorsque deux valeurs propres réciproques coïncident.

**Organisation possible des 4 heures** : consacrer environ une heure aux trois premières parties, une heure et quart à la partie IV, une heure et demie à la partie V et garder un quart d'heure pour les vérifications. Les calculs Q2, Q9 à Q11, Q16 à Q18 et Q35 sont courts. En cas de blocage sur la construction abstraite de Q34, l'exemple final reste accessible. La calculatrice est autorisée, mais les deux exemples numériques se traitent par des produits sur des vecteurs bien choisis.

On note $V=\mathbb R^{2n}$, avec des vecteurs écrits en colonnes, et $J=J_n$. Sauf mention contraire, un orthogonal se rapporte toujours au produit scalaire euclidien.

## Partie I — Cas des matrices de taille 2 × 2

La première question vaut en toute dimension. Dans les cinq suivantes seulement, $n=1$ : la condition sur le déterminant va permettre de contrôler le choix du second vecteur d'une base orthonormée.

### Q1
> [!INDICATION]
> Faire agir $J$ sur une colonne composée de deux blocs de taille $n$. Que se passe-t-il lorsqu'on applique $J$ une seconde fois ?

#### Solution

Sur une colonne de blocs $u,v$, l'image par $J$ a pour blocs $v,-u$. À la seconde application on obtient $-u,-v$. Ainsi
$$\boxed{J^2=-I_{2n}.}$$
La transposition échange le bloc $I_n$ et le bloc $-I_n$, donc $J^\top=-J$. On en déduit
$$\begin{aligned}
J^\top J&=-J^2\\
&=I_{2n}.
\end{aligned}$$
Pour tester si $J$ est symplectique, il faut remplacer $M$ par $J$ dans $M^\top JM$. On obtient $(J^\top J)J$, qui vaut $J$. **La matrice $J$ est donc symplectique et antisymétrique.** Le calcul a également établi qu'elle conserve normes et produits scalaires.

### Q2
> [!INDICATION]
> Écrire une matrice à quatre coefficients et calculer le produit avec $J_1$, en conservant le facteur commun aux deux coefficients non nuls du résultat.

#### Solution

Écrivons $M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. La multiplication par $J_1$ à gauche échange les deux lignes et change le signe de la nouvelle deuxième ligne. On trouve
$$\begin{aligned}
M^\top J_1 M
&=\begin{pmatrix}a&c\\b&d\end{pmatrix}
  \begin{pmatrix}c&d\\-a&-b\end{pmatrix}\\
&=\begin{pmatrix}0&ad-bc\\-(ad-bc)&0\end{pmatrix}\\
&=(\det M)J_1.
\end{aligned}$$
Comme $J_1\ne0$, ce produit vaut $J_1$ exactement lorsque **$\det M=1$**.

> [!PIEGE]
> Cette équivalence est démontrée pour les matrices de taille deux. Elle ne donne pas un critère suffisant en taille $2n$ quelconque.

### Q3
> [!INDICATION]
> Une fois choisie la première colonne unitaire, combien y a-t-il de choix possibles pour une deuxième colonne unitaire et orthogonale à la première ?

> [!INDICATION]
> Calculer le déterminant pour l'un de ces choix, en tenant compte du signe dans la définition de $J_1$.

#### Solution

Si $M_1=(x_1,x_2)^\top$, le vecteur $U=(-x_2,x_1)^\top$ lui est perpendiculaire et a même norme, égale à $1$. Comme $M_1^\perp$ est une droite, les seules possibilités pour $M_2$ sont $U$ et $-U$. Or $U=-J_1M_1$ et
$$\det(M_1,U)=x_1^2+x_2^2=1.$$
Le choix opposé donne le déterminant $-1$. D'après Q2, **$M$ est symplectique si et seulement si $M_2=-J_1M_1$.**

### Q4
> [!INDICATION]
> Vérifier d'abord l'hypothèse d'orthogonalité qui permettrait d'appliquer Q3.

#### Solution

Écrivons $X_1=(u,v)^\top$. Le vecteur $-J_1X_1=(-v,u)^\top$ a pour norme celle de $X_1$ et son produit scalaire avec $X_1$ vaut $-uv+vu$, donc zéro. Les colonnes proposées sont ainsi orthonormées : la matrice $P$ qu'elles forment est orthogonale. Sa seconde colonne est précisément celle que prescrit Q3. **La matrice $P$ est donc aussi symplectique.**

### Q5
> [!INDICATION]
> Distinguer deux problèmes : trouver une base orthonormée de vecteurs propres, puis en ajuster l'orientation sans perdre la propriété de vecteur propre.

#### Solution

Le théorème spectral assure l'existence d'une base orthonormée de vecteurs propres réels de $M$ car $M$ est symétrique réelle. Notons $\lambda,\mu$ ses valeurs propres avec multiplicité. Le déterminant est le produit des coefficients de toute diagonale semblable à $M$. Par Q2, cela donne $\lambda\mu=1$. Ainsi $\lambda$ n'est pas nulle et **$\mu=1/\lambda$**, y compris si les deux valeurs propres sont égales.

Soit $Q$ la matrice de la base orthonormée propre choisie. Si $\det Q=1$, elle convient. Sinon, son déterminant est $-1$ ; on remplace la seconde colonne par son opposée. Ce changement conserve la norme, l'orthogonalité et l'équation de vecteur propre. La nouvelle matrice $P$ vérifie $\det P=1$, donc est symplectique, et
$$\boxed{P^{-1}MP=\operatorname{diag}(\lambda,\lambda^{-1}).}$$

> [!METHODE]
> Le signe d'un vecteur propre unitaire est libre. En dimension deux, cette liberté suffit pour satisfaire la condition supplémentaire sur la matrice de passage.

### Q6
> [!INDICATION]
> Paramétrer toutes les matrices antisymétriques de taille deux. Pour discuter la diagonalisation réelle, regarder le carré de celles qui restent après Q2.

#### Solution

Les coefficients diagonaux d'une matrice antisymétrique sont nuls et les deux autres coefficients sont opposés. La matrice s'écrit donc $tJ_1$. Son déterminant est $t^2$ : elle est symplectique si et seulement si $t=1$ ou $t=-1$. Pour ces deux choix, le carré est $-I_2$ par Q1.

Si un vecteur non nul était propre pour une valeur réelle $\lambda$, appliquer deux fois la matrice donnerait $\lambda^2=-1$. C'est impossible. **Les deux solutions $J_1$ et $-J_1$ n'ont aucun vecteur propre réel et ne sont pas diagonalisables sur $\mathbb R$.**

## Partie II — Cas des matrices symplectiques et orthogonales

La forme $\varphi$ et le produit scalaire sont deux formes bilinéaires distinctes. La première est représentée par $J$ à partir de Q9, le second par l'identité. Lire leurs valeurs sur les colonnes d'une même matrice va faire apparaître l'appariement recherché.

### Q7
> [!INDICATION]
> Fixer l'un des deux vecteurs et tester l'effet d'une combinaison linéaire à la place de l'autre.

#### Solution

À $Y$ fixé, pour deux vecteurs $X,U$ et deux réels $a,b$,
$$\begin{aligned}
\varphi(aX+bU,Y)
&=(aX^\top+bU^\top)KY\\
&=a\varphi(X,Y)+b\varphi(U,Y).
\end{aligned}$$
À $X$ fixé, la linéarité des produits par $K$ puis par la ligne $X^\top$ donne de même
$$\varphi(X,aY+bW)=a\varphi(X,Y)+b\varphi(X,W).$$
Les valeurs étant des scalaires, c'est bien **une forme bilinéaire**. L'antisymétrie de $K$ n'est pas encore intervenue.

### Q8
> [!INDICATION]
> La transposée d'un scalaire ne change pas sa valeur. En revanche, transposer un produit matriciel inverse l'ordre des facteurs.

#### Solution

Soit $s=\varphi(X,X)$. Comme matrice de taille un, $s$ est égal à sa transposée. Mais le calcul matriciel donne aussi
$$\begin{aligned}
s^\top&=X^\top K^\top X\\
&=-X^\top KX\\
&=-s.
\end{aligned}$$
Sur $\mathbb R$, cela impose $s=0$. C'est la propriété d'alternance. Pour deux vecteurs différents, le même calcul donne
$$\begin{aligned}
\varphi(X,Y)&=Y^\top K^\top X\\
&=-Y^\top KX\\
&=-\varphi(Y,X).
\end{aligned}$$
**La forme est alternée et antisymétrique.** Dans la suite, on prend $K=J$.

### Q9
> [!INDICATION]
> Séparer les $n$ premières coordonnées des $n$ dernières avant de développer en somme.

#### Solution

Écrivons les deux vecteurs sous la forme $X=\begin{pmatrix}u\\v\end{pmatrix}$ et $Y=\begin{pmatrix}s\\t\end{pmatrix}$. La colonne $JY$ est composée de $t$ puis de $-s$. Le produit $X^\top JY$ s'écrit donc $u^\top t-v^\top s$. Dans le premier terme, la coordonnée $k$ de $X$ est multipliée par la coordonnée $k+n$ de $Y$ ; les rôles des deux moitiés sont échangés dans le second. Ainsi
$$\boxed{\varphi(X,Y)=\sum_{k=1}^n(x_ky_{k+n}-x_{k+n}y_k).}$$

### Q10
> [!INDICATION]
> Pour une matrice $C$, quel coefficient est sélectionné par le produit $e_i^\top Ce_j$ ?

#### Solution

Le produit $Je_j$ est la colonne numéro $j$ de $J$, et le produit par $e_i^\top$ en extrait la ligne $i$. Il faut donc lire les deux blocs non nuls de $J$ :

- dans le bloc supérieur droit, le coefficient est $1$ lorsque $j=i+n$ ;
- dans le bloc inférieur gauche, il est $-1$ lorsque $i=j+n$ ;
- dans tous les autres cas, il est nul.

Ces deux conditions ne peuvent se réaliser simultanément puisque $n\ge1$. La notation de Kronecker donne
$$\boxed{\varphi(e_i,e_j)=\delta_{i+n,j}-\delta_{i,j+n}.}$$

### Q11
> [!INDICATION]
> Reconnaître un produit scalaire dans chacune des deux expressions. Pour la première, utiliser l'alternance ; pour la seconde, revenir à Q1.

#### Solution

Le produit scalaire de $X$ avec $JX$ est $\varphi(X,X)$, nul par Q8. D'où **$JX\perp X$**, y compris pour $X=0$. Pour le second calcul, l'ordre des arguments a son importance :
$$\begin{aligned}
\varphi(JX,X)&=(JX)^\top JX\\
&=\|JX\|^2\\
&=\|X\|^2.
\end{aligned}$$
La dernière égalité vient de l'orthogonalité de $J$.

> [!PIEGE]
> On a calculé $\varphi(JX,X)$, non $\varphi(X,JX)$. Ces deux quantités sont opposées, et non égales en général.

### Q12
> [!INDICATION]
> Le vecteur $Z$ est la variable qui définit les deux ensembles. Déplacer $J$ de $Z$ vers $X$ dans le produit scalaire.

#### Solution

Par définition, $Z\in X^{J_n}$ signifie $X^\top JZ=0$. Or
$$\begin{aligned}
\langle JX,Z\rangle&=X^\top J^\top Z\\
&=-\varphi(X,Z).
\end{aligned}$$
Le signe ne change pas l'ensemble des zéros. Ainsi $Z\in X^{J_n}$ équivaut à $Z\perp JX$, ce qui prouve
$$\boxed{X^{J_n}=(JX)^\perp.}$$

### Q13
> [!INDICATION]
> Dans les produits $P^\top P$ et $P^\top JP$, calculer le coefficient de ligne $i$ et de colonne $j$ en fonction des colonnes de $P$.

#### Solution

La ligne $i$ de $P^\top$ est $X_i^\top$. Le coefficient $(i,j)$ de $P^\top P$ est donc $\langle X_i,X_j\rangle$. Comme $P$ est orthogonale, on lit $1$ sur la diagonale et $0$ en dehors : **chaque colonne a norme $1$ et deux colonnes distinctes sont perpendiculaires**.

Le coefficient correspondant de $P^\top JP$ est $\varphi(X_i,X_j)$. Puisque $P$ est symplectique, il est égal au coefficient $(i,j)$ de $J$, déjà lu en Q10. Donc
$$\boxed{\varphi(X_i,X_j)=\delta_{i+n,j}-\delta_{i,j+n}.}$$

### Q14
> [!INDICATION]
> Développer un vecteur quelconque dans la base des colonnes. Pour $i$ dans la première moitié, regarder quelle coordonnée subsiste lorsqu'on applique $\varphi(X_i,\cdot)$.

#### Solution

Écrivons $Z=\sum_{j=1}^{2n}a_jX_j$. Lorsque $1\le i\le n$, la formule de Q13 ne comporte qu'un terme non nul dans la ligne $i$, celui de la colonne $i+n$. Par bilinéarité,
$$\varphi(X_i,Z)=a_{i+n}.$$
D'autre part, l'orthonormalité des colonnes permet de lire cette même coordonnée comme $\langle X_{i+n},Z\rangle$. Ainsi les conditions $\varphi(X_i,Z)=0$ et $Z\perp X_{i+n}$ sont équivalentes. On en déduit
$$\boxed{X_i^{J_n}=X_{i+n}^\perp.}$$

### Q15
> [!INDICATION]
> L'égalité d'orthogonaux donne une direction mais pas un signe. Comparer plutôt les deux formes linéaires de Q14 sur un vecteur quelconque.

#### Solution

D'après le calcul de Q14, pour tout $Z$ on a $\varphi(X_i,Z)=\langle X_{i+n},Z\rangle$. Le calcul de Q12 identifie aussi le premier membre à $\langle -JX_i,Z\rangle$. La différence des deux vecteurs $X_{i+n}$ et $-JX_i$ est donc orthogonale à tout $V$, et notamment à elle-même. D'où
$$\boxed{X_{i+n}=-JX_i\qquad(1\le i\le n).}$$

> [!METHODE]
> Voici le critère qui servira pour construire des matrices de passage. Pour $P$ orthogonale, multiplier $P^\top JP=J$ à gauche par $P$ montre que la condition symplectique équivaut à $JP=PJ$. Si les $n$ dernières colonnes sont les images des $n$ premières par $-J$, la commutation se vérifie sur les $e_i$ car $Je_i=-e_{i+n}$, puis sur les $e_{i+n}$ car $Je_{i+n}=e_i$ et $J^2=-I_{2n}$. L'appariement est donc aussi une condition suffisante.

## Partie III — Quelques généralités sur les matrices symplectiques

Il n'y a plus d'hypothèse d'orthogonalité. Chaque propriété doit être obtenue de la seule identité $M^\top JM=J$.

### Q16
> [!INDICATION]
> Prendre les déterminants. Justifier la simplification du facteur qui ne dépend pas de $M$.

#### Solution

Le déterminant d'un produit est le produit des déterminants ; celui d'une transposée est inchangé. Ainsi
$$(\det M)^2\det J=\det J.$$
Par Q1, $J$ a pour inverse $-J$ et son déterminant n'est pas nul. Il vient $(\det M)^2=1$, soit
$$\boxed{\det M\in\{-1,1\}.}$$
En particulier, une matrice symplectique est inversible.

> [!PIEGE]
> Montrer qu'un nombre appartient à un ensemble de deux valeurs ne signifie pas que les deux valeurs sont effectivement atteintes. L'argument par le carré ne départage pas les signes.

### Q17
> [!INDICATION]
> Partir de l'égalité de définition et faire disparaître les deux facteurs extérieurs, chacun du bon côté.

#### Solution

L'inverse existe par Q16. Multiplions $M^\top JM=J$ à gauche par $(M^{-1})^\top$ et à droite par $M^{-1}$. Dans le premier membre, les deux simplifications laissent $J$. Dans le second, on a donc
$$(M^{-1})^\top JM^{-1}=J.$$
C'est précisément **la condition symplectique pour $M^{-1}$**.

### Q18
> [!INDICATION]
> Dans le test appliqué à un produit, associer les facteurs pour utiliser successivement les hypothèses sur les deux matrices. Pour la structure vectorielle, tester son élément neutre additif.

#### Solution

Si $M$ et $N$ sont symplectiques, l'ordre inversé des facteurs de la transposée donne
$$\begin{aligned}
(MN)^\top J(MN)
&=N^\top(M^\top JM)N\\
&=N^\top JN\\
&=J.
\end{aligned}$$
**Le produit est donc symplectique.** L'identité étant symplectique, Q16 à Q18 donnent en particulier un groupe multiplicatif. Mais la matrice nulle ne peut vérifier l'identité de définition, puisque $J\ne0$. **Il ne s'agit pas d'un sous-espace vectoriel.**

## Partie IV — Réduction des matrices symétriques et symplectiques

Le théorème spectral assure déjà la diagonalisation orthogonale. L'enjeu est de produire les vecteurs propres par couples, de façon que la matrice de passage soit aussi symplectique.

### IV.A – Propriété

### Q19
> [!INDICATION]
> Utiliser la symétrie pour éliminer la transposée dans l'identité symplectique, puis appliquer l'identité à un vecteur propre.

#### Solution

Soit $X\ne0$ vérifiant $MX=\lambda X$. La valeur $\lambda$ est non nulle car $M$ est inversible. Comme $M^\top=M$, la condition symplectique donne $MJM=J$. En l'appliquant à $X$, on obtient
$$\lambda M(JX)=JX.$$
Or $J$ est inversible, donc $JX\ne0$. En divisant par $\lambda$, on a l'équation cherchée : **$JX$ est vecteur propre de $M$ pour $1/\lambda$.**

### Q20
> [!INDICATION]
> Q19 donne une application entre espaces propres. Pour obtenir une base entière de l'espace d'arrivée, et pas seulement une famille libre, chercher l'application réciproque.

#### Solution

L'application $X\mapsto JX$ envoie $E_\lambda$ dans $E_{1/\lambda}$. Elle y est injective puisque $J$ est inversible. Pour établir la surjectivité, prenons $Y\in E_{1/\lambda}$. Par Q19 dans l'autre sens, $-JY$ appartient à $E_\lambda$. Son image par $J$ vaut $Y$, car $J^2=-I_{2n}$.

On a donc un isomorphisme. **L'image $(JX_1,\ldots,JX_p)$ est une base de $E_{1/\lambda}$**, et
$$\boxed{\dim E_{1/\lambda}=\dim E_\lambda.}$$

> [!METHODE]
> L'isomorphisme est même une isométrie : si la base de départ est orthonormée, sa base image l'est déjà. On n'aura pas à orthonormaliser séparément les partenaires.

### Q21
> [!INDICATION]
> Tester l'orthogonalité de $JY$ séparément contre les $Y_i$, contre les $JY_i$, puis contre le seul vecteur nouveau $Y$.

#### Solution

L'hypothèse signifie que $Y$ est orthogonal à chacun des $Y_i$ et des $JY_i$. L'antisymétrie de $J$ donne $\langle JY,Y_i\rangle=-\langle Y,JY_i\rangle$, qui est nul. Son orthogonalité donne aussi $\langle JY,JY_i\rangle=\langle Y,Y_i\rangle$, qui est nul. Enfin Q11 donne $JY\perp Y$ sans hypothèse supplémentaire sur $Y$.

Par linéarité du produit scalaire, **$JY$ est orthogonal à l'espace engendré par les $Y_i$, par $Y$ et par les $JY_i$**.

### Q22
> [!INDICATION]
> La valeur propre considérée est sa propre inverse. Examiner ce que devient un vecteur de son espace propre sous l'action de $J$.

> [!INDICATION]
> Construire la base par étapes. Que faut-il choisir dans l'orthogonal des vecteurs déjà retenus pour pouvoir utiliser Q21 ?

#### Solution

Par Q19, $J$ laisse stable $E_1$. Si cet espace est non nul, prenons-y un vecteur unitaire $X_1$. Le vecteur $JX_1$ est unitaire, appartient à $E_1$ et est orthogonal à $X_1$. On dispose donc d'un premier couple.

Supposons construits plusieurs couples qui forment ensemble une famille orthonormée. Notons $W$ leur espace engendré. Si $W\ne E_1$, l'orthogonal de $W$ dans $E_1$ est non nul : choisissons-y un vecteur unitaire $Y$. Par Q21, $JY$ est orthogonal à $W$ et à $Y$. Comme il reste dans $E_1$ et a norme $1$, le couple $(Y,JY)$ agrandit la famille orthonormée de deux unités.

La dimension de $E_1$ est finie, et tant que $W$ ne remplit pas $E_1$, l'étape d'agrandissement est possible. Elle termine donc avec une base. Si $p$ couples ont été ajoutés, **$\dim E_1=2p$**, et on peut ordonner la base sous la forme
$$(X_1,\ldots,X_p,JX_1,\ldots,JX_p).$$
La construction vide convient aussi pour le sous-espace nul.

### Q23
> [!INDICATION]
> Repérer la seule propriété de la valeur propre $1$ qui a servi à obtenir la stabilité par $J$ dans Q22.

#### Solution

La stabilité découlait de l'égalité entre la valeur propre et son inverse. Cette égalité vaut également pour $-1$. Q19 montre donc que $E_{-1}$ est stable par $J$. À l'intérieur de cet espace, chaque fois que la famille de couples est incomplète, on peut prendre un vecteur unitaire orthogonal aux couples déjà choisis et lui adjoindre son image par $J$, exactement comme en Q22.

Ainsi **$\dim E_{-1}$ est paire et $E_{-1}$ admet une base orthonormée de couples**, que l'on peut écrire $(X_1,\ldots,X_p,JX_1,\ldots,JX_p)$. Si $-1$ n'est pas valeur propre, le noyau de $M+I_{2n}$ est de dimension zéro.

### Q24
> [!INDICATION]
> Distinguer les paires de valeurs propres distinctes et les valeurs propres qui coïncident avec leur inverse.

> [!INDICATION]
> Après avoir construit des couples de vecteurs, vérifier le signe du partenaire et la place que doit occuper chaque colonne pour appliquer Q15.

#### Solution

Le théorème spectral fournit la décomposition orthogonale de $V$ en espaces propres de $M$. Construisons des bases dans ces espaces sans compter deux fois un même espace.

**Valeurs propres distinctes de leur inverse.** Parmi $\lambda$ et $1/\lambda$, une seule a un module supérieur à $1$. Retenons celle-là et choisissons une base orthonormée de son espace propre. Par Q20, les images de cette base par $-J$ constituent une base orthonormée de l'espace propre réciproque. Les deux bases sont orthogonales entre elles, leurs valeurs propres étant distinctes.

**Valeurs propres $1$ et $-1$.** Pour chacun de ces espaces qui existe, Q22 et Q23 donnent des couples $(U,JU)$ qui forment ensemble une base orthonormée. Remplaçons $JU$ par $-JU$ : cela ne change ni les propriétés euclidiennes ni la valeur propre.

En réunissant les bases, on couvre tout $V$ par des couples $(U,-JU)$ de vecteurs propres. Il y a exactement $n$ couples. Formons $P$ en mettant **d'abord les $n$ premiers vecteurs des couples, puis leurs $n$ partenaires dans le même ordre**. Les colonnes constituent une base orthonormée, et le critère de Q15 donne le caractère symplectique. Si $d_i$ est la valeur propre du premier vecteur du couple $i$, celle de son partenaire est $d_i^{-1}$. Comme $P^{-1}=P^\top$, cela donne
$$\boxed{P^\top MP=\operatorname{diag}(d_1,\ldots,d_n,d_1^{-1},\ldots,d_n^{-1}).}$$

> [!PIEGE]
> Ranger les vecteurs couple après couple donnerait encore une diagonale, mais ce n'est pas en général l'ordre adapté à la matrice $J_n$ du sujet : l'associé de la colonne $i$ doit être en colonne $i+n$.

### IV.B – Mise en application sur un exemple

### Q25
> [!INDICATION]
> Découper $8A$ en quatre blocs de taille deux. Écrire les blocs à l'aide de $I_2$ et de la matrice dont tous les coefficients valent $1$.

#### Solution

Notons $L=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Dans la matrice donnée, les blocs diagonaux de $8A$ sont $C=8I_2+L$ et les deux autres blocs sont $D=3L$. D'une part, cela rend manifeste la symétrie de $A$. D'autre part, $C$ et $D$ commutent et $L^2=2L$, donc
$$\begin{aligned}
C^2-D^2&=64I_2+16L-8L^2\\
&=64I_2.
\end{aligned}$$
Pour calculer $A^\top J_2 A$, il suffit alors de faire un produit de matrices par blocs :
$$\begin{aligned}
A^\top J_2 A
&=\frac1{64}\begin{pmatrix}C&D\\D&C\end{pmatrix}
                  \begin{pmatrix}D&C\\-C&-D\end{pmatrix}\\
&=\frac1{64}\begin{pmatrix}0&C^2-D^2\\-(C^2-D^2)&0\end{pmatrix}\\
&=J_2.
\end{aligned}$$
**La matrice $A$ satisfait les deux conditions.**

### Q26
> [!INDICATION]
> Les sommes des coefficients des lignes sont égales. Comparer aussi les deux premières colonnes. Ces observations suggèrent deux directions propres simples.

> [!INDICATION]
> Une fois deux vecteurs unitaires choisis, essayer de produire les deux autres colonnes avec $J_2$, plutôt que de résoudre deux nouveaux systèmes.

#### Solution

Le vecteur $u=(1,1,1,1)^\top/2$ est unitaire et propre : la somme d'une ligne de $8A$ vaut $16$, donc $Au=2u$. Par différence des deux premières colonnes de $8A$, on voit que $v=(1,-1,0,0)^\top/\sqrt2$ vérifie $Av=v$.

Les partenaires imposés par Q15 sont
$$\begin{aligned}
-J_2u&=(-1,-1,1,1)^\top/2,\\
-J_2v&=(0,0,1,-1)^\top/\sqrt2 .
\end{aligned}$$
Ils sont propres par Q19, respectivement pour $1/2$ et $1$. Les vecteurs $v$ et $-J_2v$, qui ont même valeur propre, sont perpendiculaires puisque leurs supports sont disjoints. Toutes les autres orthogonalités résultent des valeurs propres distinctes. Les quatre normes valent $1$.

En prenant les colonnes dans l'ordre $u,v,-J_2u,-J_2v$, on trouve donc la matrice orthogonale et symplectique
$$P=\frac12\begin{pmatrix}
1&\sqrt2&-1&0\\
1&-\sqrt2&-1&0\\
1&0&1&\sqrt2\\
1&0&1&-\sqrt2
\end{pmatrix}.$$
Les quatre équations propres donnent directement
$$\boxed{P^\top AP=\operatorname{diag}(2,1,1/2,1).}$$

> [!METHODE]
> Vérifier une diagonalisation en contrôlant les images des colonnes est souvent plus court que de développer $P^\top AP$. Cela permet aussi de lire l'ordre exact des valeurs propres.

## Partie V — Étude du cas des matrices antisymétriques

L'antisymétrie interdit ici de chercher une base réelle de vecteurs propres de $M$. Le carré $M^2$ fournit néanmoins des directions de départ. On suivra leurs images par $M$ et par $J$ pour construire des sous-espaces sur lesquels on sait écrire la matrice de $M$.

### V.A – Un peu de théorie

### Q27
> [!INDICATION]
> Pour un éventuel vecteur propre réel $X$, exprimer $\langle X,MX\rangle$ de deux manières. Ne pas oublier que $M$ est aussi symplectique.

#### Solution

Supposons $MX=\lambda X$ avec $\lambda$ réel et $X$ réel non nul. Par l'équation propre, on a $X^\top MX=\lambda\|X\|^2$. Par antisymétrie de $M$, la forme bilinéaire de matrice $M$ est alternée (Q8) : le membre de gauche vaut zéro. Comme $\|X\|^2>0$, la seule possibilité serait $\lambda=0$.

Or Q16 exclut un noyau non trivial pour une matrice symplectique. Il ne reste donc aucune possibilité :
$$\boxed{\operatorname{sp}_{\mathbb R}(M)=\varnothing.}$$

### Q28
> [!INDICATION]
> Vérifier une par une, pour $M^2$, les deux hypothèses du théorème établi à la fin de IV.A.

#### Solution

La transposition du carré donne
$$\begin{aligned}
(M^2)^\top&=(M^\top)^2\\
&=(-M)^2\\
&=M^2.
\end{aligned}$$
En outre, $M^2$ est le produit de deux matrices symplectiques, donc est symplectique par Q18. Ainsi, même si $M$ ne possède pas de valeur propre réelle, **son carré relève exactement de Q24**. Il existe une matrice $P$ orthogonale et symplectique et des réels non nuls $d_i$ tels que
$$\boxed{P^\top M^2P=\operatorname{diag}(d_1,\ldots,d_n,d_1^{-1},\ldots,d_n^{-1}).}$$

### Q29
> [!INDICATION]
> Pour traiter l'image par $M$, utiliser une commutation. Pour traiter une image par $J$, rechercher à quelle matrice de cette partie on peut appliquer Q19.

#### Solution

Partons de $M^2X=\lambda X$. En appliquant $M$ et en utilisant $MM^2=M^2M$, on obtient
$$M^2(MX)=\lambda MX.$$
C'est une équation de vecteur propre, puisque $M$ est inversible. Nous disposons maintenant de deux vecteurs propres de $M^2$ pour $\lambda$ : $X$ et $MX$.

Comme $M^2$ est symétrique symplectique, Q19 associe à chacun d'eux son image par $J$ avec la valeur propre réciproque. Les images ne sont pas nulles car $J$ est inversible. **Pour $MX$ la valeur est donc $\lambda$ ; pour $JX$ et $JMX$ c'est $1/\lambda$.**

### Q30
> [!INDICATION]
> Il suffit de connaître les images des quatre générateurs. Pour déplacer $M$ au-delà de $J$, réécrire la condition symplectique en tenant compte de l'antisymétrie.

> [!INDICATION]
> L'équation propre de $X$ pour $M^2$ permet d'exprimer $M^{-1}X$ sans sortir de l'espace étudié.

#### Solution

La condition $M^\top JM=J$ s'écrit maintenant $MJM=-J$. Elle donne donc $MJ=-JM^{-1}$. Par ailleurs, multiplier l'équation $M^2X=\lambda X$ par $M^{-1}$ montre que $M^{-1}X=\lambda^{-1}MX$. On peut dès lors remplir tout le tableau des images :

| Générateur $Z$ | $MZ$ | $JZ$ |
|---|---|---|
| $X$ | $MX$ | $JX$ |
| $MX$ | $\lambda X$ | $JMX$ |
| $JX$ | $-\lambda^{-1}JMX$ | $-X$ |
| $JMX$ | $-JX$ | $-MX$ |

Chaque colonne d'images ne contient que des multiples de générateurs de $F$. Par linéarité, **$F$ est stable par les deux matrices**.

> [!PIEGE]
> L'identité utilisée en partie IV était $MJ=JM^{-1}$. Ici, c'est $MJ=-JM^{-1}$. Omettre le signe modifie le second bloc de la réduction.

### Q31
> [!INDICATION]
> Introduire $M^\top M$ dans le produit scalaire de $X$ avec $M^2X$ et repérer ce qui rend l'inégalité stricte.

#### Solution

La symétrie de $M^2$ assure que tout son spectre est réel. Prenons un vecteur propre $U\ne0$ de $M^2$ pour une valeur propre quelconque $\mu$. Puisque $M^\top=-M$, il vient
$$\begin{aligned}
\mu\|U\|^2&=\langle U,M^2U\rangle\\
&=-U^\top M^\top MU\\
&=-\|MU\|^2.
\end{aligned}$$
L'inversibilité de $M$ assure que le numérateur de $\|MU\|^2/\|U\|^2$ est non nul. Ainsi **$\mu<0$**. En particulier, pour le vecteur unitaire $X$ de l'énoncé, cette identité fixe la norme qui servira dans la base :
$$\boxed{\|MX\|=\sqrt{-\lambda}.}$$

### Q32
> [!INDICATION]
> Classer les quatre générateurs selon leur valeur propre pour $M^2$. Pour comparer deux vecteurs du même groupe, utiliser plutôt l'antisymétrie de $M$ ou l'isométrie $J$.

> [!INDICATION]
> Après normalisation, écrire l'image de chaque vecteur de la base à l'aide du tableau de Q30. Les coordonnées obtenues se rangent en colonnes.

#### Solution

Puisque $\lambda$ est négative, l'égalité $\lambda=1/\lambda$ ne pourrait se produire que pour $\lambda=-1$. Dans le cas présent, les deux espaces propres sont donc orthogonaux par le théorème spectral appliqué à $M^2$. D'après Q29, cela rend chacun des vecteurs $X,MX$ orthogonal à chacun des vecteurs $JX,JMX$.

Il reste deux produits scalaires à contrôler. On a $X^\top MX=0$ par antisymétrie. Comme $J$ conserve les produits scalaires, $\langle JX,JMX\rangle$ est nul lui aussi. Les quatre générateurs sont non nuls, donc **$\dim F=4$**.

Posons $s=\sqrt{-\lambda}$. Les normes de $X$ et $JX$ valent $1$, et celles de $MX$ et $JMX$ valent $s$ par Q31. La base orthonormée demandée est donc bien
$$\mathcal B=(b_1,b_2,b_3,b_4)=(X,-MX/s,-JX,JMX/s).$$
Pour le premier couple, $Mb_1=-s b_2$ par définition, et $Mb_2=s b_1$ car $\lambda=-s^2$. Pour le second, Q30 donne
$$\begin{aligned}
Mb_3&=\lambda^{-1}JMX\\
&=-s^{-1}b_4,\\
Mb_4&=-JX/s\\
&=s^{-1}b_3.
\end{aligned}$$
On lit donc la matrice
$$\operatorname{Mat}_{\mathcal B}(m_F)=
\begin{pmatrix}sJ_1&0\\0&s^{-1}J_1\end{pmatrix}.$$

> [!METHODE]
> Le signe moins dans $b_2$ a un effet précis : la première colonne du premier bloc est $(0,-s)^\top$, comme dans $sJ_1$. De plus, $b_3=-Jb_1$ et $b_4=-Jb_2$ ; la base obtenue a déjà l'appariement de Q15.

### Q33
> [!INDICATION]
> Pour prouver que l'image d'un vecteur reste dans un orthogonal, la tester contre un vecteur de l'espace initial et déplacer l'opérateur par transposition.

#### Solution

Considérons $Y\in F^\perp$ et $Z\in F$. Pour $T=M$ ou $T=J$, on sait que $TZ\in F$ par Q30. Alors
$$\begin{aligned}
\langle TY,Z\rangle&=\langle Y,T^\top Z\rangle\\
&=-\langle Y,TZ\rangle\\
&=0.
\end{aligned}$$
Ceci vaut pour tout $Z\in F$, donc **$TY\in F^\perp$**. La preuve vaut en fait pour tout sous-espace stable par une matrice antisymétrique : son orthogonal est stable par la même matrice.

### Q34
> [!INDICATION]
> Chercher un premier sous-espace de la décomposition. Si Q32 s'applique, réfléchir à l'espace dans lequel poursuivre la construction après avoir retiré ce premier sous-espace.

> [!INDICATION]
> Pour la valeur propre exceptionnelle du carré, étudier le produit $MJ$ sur l'espace propre correspondant. Y calculer son carré avant de choisir le vecteur qui engendrera le bloc.

> [!INDICATION]
> À la fin, l'orthogonalité pour $\varphi$ peut se déduire de l'orthogonalité euclidienne et de la stabilité des sous-espaces, sans nouveau choix de base.

#### Solution

**Construction d'un bloc dans l'espace restant.** Notons $H$ le sous-espace qu'il reste à décomposer. Au départ $H=V$ ; on maintiendra la stabilité de $H$ par $M$ et $J$. Si $H$ est non nul, la restriction de $M^2$ à $H$ est un endomorphisme symétrique de cet espace euclidien. Il existe donc dans $H$ un vecteur propre unitaire pour une valeur propre $\lambda$, nécessairement négative par Q31.

Si $\lambda\ne-1$, on prend ce vecteur comme $X$ dans Q30 et Q32. Les quatre générateurs appartiennent à $H$ par stabilité. Ils engendrent un sous-espace stable de dimension quatre, sur lequel la matrice de $m$ dans la base de Q32 a les blocs $\sqrt{-\lambda}J_1$ et $(1/\sqrt{-\lambda})J_1$.

**Choix d'un plan si $\lambda=-1$.** Posons $E=H\cap\ker(M^2+I_{2n})$. Ce sous-espace est non nul. Il est stable par $M$, qui commute avec $M^2$, et par $J$, car la valeur propre réciproque de $-1$ est encore $-1$ (Q29). Sur $E$, l'égalité $M^2=-I$ donne $M^{-1}=-M$. La relation de Q30 devient alors $MJ=JM$ **sur cet espace**.

Posons $S=MJ$ sur $E$. La commutation permet d'y calculer
$$\begin{aligned}
S^2&=M^2J^2\\
&=I.
\end{aligned}$$
On peut choisir un vecteur propre réel unitaire de $S$ : en effet, partant de $U\ne0$ dans $E$, les vecteurs $U+SU$ et $U-SU$ ne sont pas tous deux nuls ; le premier est fixé par $S$ et le second changé en son opposé. Notons $Z$ le vecteur unitaire choisi et $\varepsilon$ sa valeur propre, égale à $1$ ou $-1$. En appliquant $M$ à $MJZ=\varepsilon Z$ et en utilisant $JZ\in E$, on obtient
$$MZ=-\varepsilon JZ.$$
Dès lors, le plan engendré par $Z,MZ$ est aussi engendré par $Z,JZ$. Il est stable par $M$ car $M^2Z=-Z$, et stable par $J$ car $J^2Z=-Z$. Les vecteurs $Z$ et $MZ$ sont unitaires et orthogonaux par Q31 et l'antisymétrie de $M$. Dans la base $(Z,-MZ)$, l'image du premier vecteur est l'opposé du second, celle du second est le premier. La matrice est **$J_1$**.

**Itération et vérification de (a) à (f).** Dans les deux cas, appelons $F_i$ le bloc extrait. Il est stable, et son orthogonal dans $V$ est stable par Q33 et sa preuve : on a (b) et (c). Puisque $F_i\subset H$, l'espace $H$ est somme directe orthogonale de $F_i$ et de $H\cap F_i^\perp$. Ce dernier espace est stable et peut être pris pour nouvel $H$. Sa dimension a diminué de deux ou quatre ; tant qu'il n'est pas nul, le raisonnement s'applique. On termine donc avec une somme orthogonale égale à $V$ et un nombre $q\ge1$ de blocs. Cela donne (a), et les dimensions et les matrices déjà obtenues donnent (e) et (f).

Enfin, si $i\ne j$, tout $Y\in F_i$ est orthogonal à tout $Z\in F_j$ par construction. Comme $JZ\in F_j$, il est aussi orthogonal à $JZ$. C'est exactement **la double orthogonalité de (d)**, puisque $\varphi(Y,Z)=\langle Y,JZ\rangle$.

> [!PIEGE]
> Lorsque $\lambda=-1$, Q32 ne s'applique pas : aucune distinction de valeurs propres ne sépare $X,MX$ de $JX,JMX$. On ne peut pas affirmer que quatre vecteurs pris ainsi au hasard forment une base, ni qu'ils engendrent forcément un plan. Le choix d'un vecteur propre de $MJ$ est ce qui garantit le plan.

### V.B – Mise en application

### Q35
> [!INDICATION]
> Il n'est pas nécessaire de calculer tous les coefficients de $B^2$ : faire agir deux fois $B$ sur la colonne donnée.

#### Solution

Notons $w=(1,1,1,1)^\top$. Dans $4Bw$, on lit les sommes des lignes de $4B$, soit $-8,8,-8,8$. Donc $Bw=(-2,2,-2,2)^\top$. En appliquant encore $B$, chaque coordonnée obtenue vaut $-16/4$. Ainsi
$$\boxed{B^2w=-4w.}$$
On dispose déjà d'une direction propre du carré pour la dernière question.

### Q36
> [!INDICATION]
> Normaliser le vecteur de Q35, puis s'inspirer du choix des quatre colonnes de la base de Q32.

> [!INDICATION]
> Pour contrôler les signes des deux blocs, distinguer les vecteurs dont les deux moitiés sont identiques et ceux dont les deux moitiés sont opposées.

#### Solution

Prenons $X=w/2$, qui est unitaire. La valeur propre de $B^2$ trouvée en Q35 conduit au facteur de normalisation $\sqrt{-(-4)}=2$. Essayons les colonnes
$$\begin{aligned}
c_1&=X,\\
c_2&=-BX/2,\\
c_3&=-J_2X,\\
c_4&=J_2BX/2.
\end{aligned}$$
Comme $BX=(-1,1,-1,1)^\top$, leur matrice est
$$P=\frac12\begin{pmatrix}
1&1&-1&-1\\
1&-1&-1&1\\
1&1&1&1\\
1&-1&1&-1
\end{pmatrix}.$$
Chacune a norme $1$. Deux colonnes distinctes coïncident en signe sur deux lignes et sont opposées sur les deux autres : leur produit scalaire est nul. La matrice est donc orthogonale. Comme $c_3=-J_2c_1$ et $c_4=-J_2c_2$, le critère de Q15 donne aussi $P\in\operatorname{Sp}_4(\mathbb R)$.

Vérifions directement l'action de $B$. Avec la convention du sujet sur $J_1$, on peut écrire
$$B=-\frac14\begin{pmatrix}5J_1&3J_1\\3J_1&5J_1\end{pmatrix}.$$
Sur une colonne composée de deux blocs égaux $z,z$, l'action sur chaque bloc est celle de $-2J_1$. Sur une colonne composée de $z,-z$, les blocs restent opposés et l'action sur le premier est celle de $-\tfrac12J_1$. Les colonnes $c_1,c_2$ sont du premier type ; les colonnes $c_3,c_4$ sont du second. On trouve ainsi
$$\begin{aligned}
Bc_1&=-2c_2,\\
Bc_2&=2c_1,\\
Bc_3&=-\tfrac12c_4,\\
Bc_4&=\tfrac12c_3.
\end{aligned}$$
Ce sont bien les colonnes des blocs voulus :
$$\boxed{P^\top BP=\operatorname{diag}(2J_1,\tfrac12J_1).}$$
**Un choix est donc $a=2$, avec la matrice $P$ ci-dessus.**

## Bilan

Trois méthodes permettent de refaire les constructions du sujet :

1. **Lire une identité sur les colonnes.** Les coefficients de $P^\top P$ testent l'orthonormalité et ceux de $P^\top JP$ testent la conservation de $\varphi$. Pour une matrice déjà orthogonale, la vérification la plus courte est souvent celle des couples $U_i,-JU_i$.
2. **Transporter les bases propres.** Pour une matrice symétrique symplectique, $J$ envoie une base de $E_\lambda$ sur une base de $E_{1/\lambda}$. Il faut traiter à part les espaces qui se correspondent à eux-mêmes : on y construit les couples à l'intérieur d'un seul espace propre.
3. **Réduire sur un espace stable, puis sur son orthogonal.** Pour une matrice antisymétrique, le carré donne accès au théorème spectral. Les images d'un vecteur par $M$ et $J$ fournissent ensuite les générateurs d'un bloc. La stabilité de l'orthogonal est ce qui permet de passer de la construction d'un bloc à la décomposition de tout l'espace.

Pour contrôler une solution numérique, trois vérifications suffisent ici : les colonnes de $P$ sont-elles orthonormées ? Les partenaires sont-ils à la bonne place avec le bon signe ? Les images des colonnes par la matrice à réduire donnent-elles la diagonale ou les blocs annoncés ?
