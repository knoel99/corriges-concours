# Centrale-Supélec TSI — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve comporte **48 questions en 4 heures**, calculatrices autorisées. La question finale a une traduction physique, mais elle se résout entièrement par l'algèbre linéaire : il faut décider si une matrice peut être un mélange de produits de deux états. Le signe d'une seule valeur propre permettra d'exclure une telle écriture.

- **I — Matrices compagnons (Q1–Q12).** Deux exemples distinguent diagonalisation et trigonalisation. Un développement de déterminant explique ensuite comment prescrire le polynôme caractéristique d'une matrice.
- **II — Matrices symétriques positives (Q13–Q23).** On passe de la définition par une inégalité à deux critères : l'un par les valeurs propres, l'autre par une factorisation.
- **III — Produits de Kronecker (Q24–Q38).** La lecture d'une matrice par blocs permet de calculer traces, images de vecteurs et transposées. Une application indépendante des questions de positivité porte sur les entiers algébriques.
- **IV — États quantiques de Werner (Q39–Q48).** On réunit les outils de II et III. La difficulté est de distinguer la transposition d'une matrice de la transposition de chacun de ses blocs.

**Gestion du temps.** Un découpage possible est de consacrer 55 minutes à I, 35 à II, 75 à III et 60 à IV, en gardant 15 minutes de relecture. Les questions Q13–Q18 et Q35–Q37 demandent peu de calculs et peuvent être abordées même si la récurrence de Q8 résiste. Pour préparer la dernière partie, il est particulièrement utile de noter les résultats de Q22–Q23, Q29, Q31 et Q34.

## Partie I — Matrices compagnons

On utilise $\chi_M(X)=\det(XI-M)$. Une valeur propre est une racine de ce polynôme ; le nombre de vecteurs propres indépendants qu'elle fournit est la dimension du noyau de $M-\lambda I$.

**I.A — Étude d’un premier exemple**

### Q1
> [!INDICATION]
> Écrire $XI_3-A$. Choisir une ligne de développement qui ne laisse qu'un seul mineur dépendant de $X$.

#### Solution

La première ligne comporte un zéro. Le cofacteur de son dernier coefficient est de signe positif, et le mineur associé a pour déterminant $1$. On a donc
$$
\begin{aligned}
\chi_A(X)&=\det\begin{pmatrix}X&0&2\\-1&X&-1\\0&-1&X-2\end{pmatrix}\\
&=X\bigl(X(X-2)-1\bigr)+2\\
&=X^3-2X^2-X+2.
\end{aligned}
$$
En regroupant les deux termes de plus haut degré puis les deux autres, on fait apparaître le facteur $X-2$ :
$$\boxed{\chi_A(X)=(X-2)(X-1)(X+1)}$$

> [!METHODE]
> Deux contrôles rapides d'un polynôme caractéristique d'ordre $3$ : le terme dominant doit être $X^3$, et le coefficient de $X^2$ doit être l'opposé de la trace. Ici la trace vaut $2$.

### Q2
> [!INDICATION]
> Compter les racines réelles distinctes avant d'entreprendre le calcul des espaces propres.

> [!INDICATION]
> Pour construire une colonne de $P$, partir de la dernière coordonnée et remonter les deux dernières lignes de $Av=\lambda v$.

#### Solution

D'après Q1, les trois valeurs propres dans l'ordre demandé sont $-1,1,2$. Elles sont distinctes en dimension $3$, donc $A$ est diagonalisable.

Écrivons $v=(x,y,z)^\top$. La troisième ligne donne $y=(\lambda-2)z$ ; la deuxième donne $x=\lambda y-z$. Si $z=0$, ces équations imposent $v=0$. Pour un vecteur propre, on peut donc choisir $z=1$. Pour $\lambda=-1,1,2$, on obtient successivement les colonnes $(2,-3,1)^\top$, $(-2,-1,1)^\top$ et $(-1,0,1)^\top$. Chacune vérifie la première ligne $-2z=\lambda x$.

Prenons
$$D=\operatorname{diag}(-1,1,2),$$
$$P=\begin{pmatrix}2&-2&-1\\-3&-1&0\\1&1&1\end{pmatrix}.$$
Les colonnes sont indépendantes car associées à des valeurs propres distinctes. La relation $AP=PD$, vérifiée colonne par colonne, donne **$A=PDP^{-1}$**.

> [!PIEGE]
> Ordonner les valeurs propres dans $D$ impose d'ordonner de la même façon les colonnes de $P$. Il n'est pas demandé de calculer $P^{-1}$.

**I.B — Étude d’un second exemple**

### Q3
> [!INDICATION]
> Reprendre le même développement de déterminant, puis résoudre un système homogène pour chaque racine distincte.

#### Solution

Le polynôme caractéristique se calcule par
$$
\begin{aligned}
\chi_B(X)&=\det\begin{pmatrix}X&0&-1\\-1&X&3\\0&-1&X-3\end{pmatrix}\\
&=X\bigl(X(X-3)+3\bigr)-1\\
&=(X-1)^3.
\end{aligned}
$$
Il n'y a qu'un espace propre à étudier. La première ligne de $(B-I_3)v=0$ donne $x=z$ et la dernière donne $y=-2z$. La ligne restante est alors satisfaite puisque $x-y-3z=0$. Il reste un seul paramètre libre :
$$\ker(B-I_3)=\{z(1,-2,1)^\top:z\in\mathbb R\}.$$
Ainsi **la famille réduite à $v_1=(1,-2,1)^\top$ est une base de cet espace**.

### Q4
> [!INDICATION]
> Distinguer deux critères : celui qui demande une base de vecteurs propres et celui qui demande seulement que le polynôme caractéristique soit scindé.

#### Solution

Pour diagonaliser $B$, il faudrait trois vecteurs propres indépendants. Or tous ses vecteurs propres appartiennent à la droite $\ker(B-I_3)$. **La diagonalisation est impossible.**

Pour trigonaliser une matrice réelle sur $\mathbb R$, il suffit que son polynôme caractéristique y soit scindé. C'est le cas de $(X-1)^3$ : **$B$ est trigonalisable sur $\mathbb R$**.

> [!PIEGE]
> Une racine triple ne donne pas nécessairement trois vecteurs propres indépendants. C'est la dimension de l'espace propre, calculée en Q3, qui tranche ici.

### Q5
> [!INDICATION]
> Reporter $v_2$ dans le membre de gauche et utiliser la dernière coordonnée imposée pour simplifier le système.

#### Solution

Il faut résoudre $(B-I_3)v_2=v_1$, et non une équation de vecteur propre. Pour une colonne de la forme prescrite,
$$
(B-I_3)\begin{pmatrix}x\\y\\0\end{pmatrix}
=\begin{pmatrix}-x\\x-y\\y\end{pmatrix}.
$$
La première composante doit valoir $1$, et la troisième aussi. On trouve $x=-1$ et $y=1$. La composante centrale vaut alors $-2$, comme demandé. On retient
$$\boxed{v_2=(-1,1,0)^\top}$$

### Q6
> [!INDICATION]
> Réutiliser l'action de $B-I_3$ sur une colonne de dernière coordonnée nulle ; seul le second membre change.

#### Solution

Cette fois, l'image cherchée est $v_2$ :
$$(-z,z-t,t)^\top=(-1,1,0)^\top.$$
Les composantes extrêmes donnent $z=1$ et $t=0$. La composante centrale vérifie bien $z-t=1$. Ainsi
$$\boxed{v_3=(1,0,0)^\top}$$

### Q7
> [!INDICATION]
> Lire les coefficients des trois relations obtenues pour $Bv_1,Bv_2,Bv_3$ comme des coordonnées. Que reste-t-il à vérifier pour parler de changement de base ?

#### Solution

Plaçons les vecteurs dans l'ordre de la chaîne :
$$R=\begin{pmatrix}1&-1&1\\-2&1&0\\1&0&0\end{pmatrix}.$$
En développant son déterminant suivant la dernière ligne, on trouve $-1$, donc ces vecteurs forment une base. Les images des vecteurs de cette base sont successivement $v_1$, $v_1+v_2$ et $v_2+v_3$. Leurs coordonnées dans la base sont les colonnes de
$$T=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}.$$
Ainsi $BR=RT$, d'où **$B=RTR^{-1}$**.

> [!METHODE]
> Pour vérifier une similitude, l'identité sans inverse est souvent la plus simple : la colonne $j$ de $BR$ est l'image du $j$-ième vecteur choisi, celle de $RT$ est sa décomposition annoncée.

**I.C — Cas général**

### Q8
> [!INDICATION]
> Formuler une hypothèse de récurrence valable pour tout choix des coefficients à la taille précédente.

> [!INDICATION]
> Développer suivant la première ligne. Dans le dernier cofacteur, distinguer le signe du développement du signe du déterminant triangulaire.

#### Solution

Notons $F(a_1,\ldots,a_p)=\det(XI_p-C(a_1,\ldots,a_p))$. À l'ordre $1$, la matrice compagnon n'a qu'un coefficient, $a_1$, donc $F(a_1)=X-a_1$.

Supposons la formule établie pour tous les $(p-1)$-uplets, où $p\ge2$. Deux termes interviennent dans le développement suivant la première ligne :

- Sous le coefficient $X$, en supprimant la première ligne et la première colonne, on retrouve $XI_{p-1}-C(a_2,\ldots,a_p)$.
- Pour le coefficient $-a_1$, il reste les lignes $2$ à $p$ et les $p-1$ premières colonnes. Le mineur est triangulaire supérieur, avec $-1$ sur la diagonale. Son déterminant est $(-1)^{p-1}$ ; le cofacteur est donc égal à $1$ après multiplication par $(-1)^{1+p}$.

Cela donne la récurrence, puis son évaluation :
$$
\begin{aligned}
F(a_1,\ldots,a_p)&=X F(a_2,\ldots,a_p)-a_1\\
&=X\left(X^{p-1}-\sum_{j=2}^p a_j X^{j-2}\right)-a_1\\
&=X^p-\sum_{j=1}^p a_j X^{j-1}.
\end{aligned}
$$
L'initialisation et l'hérédité établissent bien **la formule pour toute taille $p\ge1$**.

### Q9
> [!INDICATION]
> Chercher un mineur qui conserve tous les $1$ de la sous-diagonale de $C$, mais qui évite sa dernière colonne.

#### Solution

Si $p\ge2$, extrayons de $C-\lambda I_p$ les lignes $2,\ldots,p$ et les colonnes $1,\ldots,p-1$. Les $1$ de la sous-diagonale deviennent la diagonale de la matrice extraite ; les termes $-\lambda$ encore présents se trouvent au-dessus. Le déterminant de cette matrice triangulaire vaut $1$, indépendamment de $\lambda$. Un mineur non nul d'ordre $p-1$ assure que
$$\boxed{\operatorname{rg}(C-\lambda I_p)\ge p-1}$$
Pour $p=1$, la borne est simplement $0$. Maintenant, si $\lambda$ est une valeur propre, le rang est aussi strictement inférieur à $p$. Il est donc égal à $p-1$, et le théorème du rang donne $\dim\ker(C-\lambda I_p)=1$.

### Q10
> [!INDICATION]
> Dans une base propre, combien de vecteurs indépendants peuvent provenir d'un même espace propre de cette matrice ?

#### Solution

Si $C$ est diagonalisable sur $\mathbb R$, elle possède une base propre de $p$ vecteurs. Q9 montre qu'on ne peut prendre deux de ces vecteurs dans le même espace propre : celui-ci est de dimension $1$. Il faut donc $p$ valeurs propres réelles distinctes. Comme $\chi_C$ est de degré $p$, il est scindé à racines simples.

Réciproquement, si $\chi_C$ est scindé à racines simples sur $\mathbb R$, on choisit un vecteur propre pour chacune des $p$ racines. Des vecteurs propres associés à des valeurs propres distinctes sont indépendants : on a une base de $\mathbb R^p$. **Les deux conditions sont donc équivalentes.**

> [!PIEGE]
> La nécessité des racines simples est particulière aux matrices dont les espaces propres sont tous des droites. Par exemple, une matrice identité d'ordre supérieur à $1$ est diagonale malgré sa valeur propre multiple.

**I.D — Réalisation d’un polynôme caractéristique**

### Q11
> [!INDICATION]
> Écrire les coefficients par puissances croissantes pour les comparer à ceux de Q8.

#### Solution

Pour un polynôme unitaire de degré $p$, écrivons
$$P(X)=X^p+\sum_{j=1}^p c_j X^{j-1}.$$
Q8 impose $-a_j=c_j$ en comparant le coefficient de $X^{j-1}$. Cela impose tous les coefficients de la dernière colonne : on a l'unicité. En prenant effectivement **$a_j=-c_j$ pour chaque $j$**, on obtient $P=\chi_C$, ce qui prouve l'existence.

### Q12
> [!INDICATION]
> Pour la nécessité, examiner le terme de plus haut degré du déterminant. Pour la suffisance, choisir une forme de matrice où les autres coefficients sont libres.

#### Solution

Pour une matrice d'ordre $p$, le produit des $p$ termes $X$ de la diagonale de $XI_p-A$ donne $X^p$ ; aucun autre terme du déterminant n'a ce degré. Le polynôme caractéristique est donc unitaire et son degré est l'ordre de la matrice. Cet ordre est non nul dans le sujet.

Réciproquement, si $Q$ est unitaire de degré $p\ge1$, Q11 construit une matrice réelle d'ordre $p$ ayant exactement ce polynôme caractéristique. La condition est donc **« unitaire de degré strictement positif »**. Aucune condition sur la réalité de ses racines n'est requise.

## Partie II — Matrices symétriques positives

La symétrie est l'égalité $A^\top=A$. La positivité se teste sur des **scalaires** $X^\top A X$, pour toutes les colonnes $X$, et non sur les coefficients pris séparément. Le théorème spectral va relier ce test au signe des valeurs propres.

**II.A — Combinaisons positives et transposition**

### Q13
> [!INDICATION]
> Tester la définition sur une colonne arbitraire ; il n'est pas nécessaire de diagonaliser $A$ et $B$.

#### Solution

La transposition est linéaire, donc $\lambda A+\mu B$ est symétrique. Fixons une colonne $X$. La distributivité du produit donne
$$X^\top(\lambda A+\mu B)X=\lambda(X^\top A X)+\mu(X^\top B X).$$
Les deux formes quadratiques entre parenthèses sont positives ou nulles ; les facteurs $\lambda$ et $\mu$ ne changent pas leur signe. La somme est donc positive ou nulle pour toute colonne. **La combinaison est symétrique positive.**

### Q14
> [!INDICATION]
> Utiliser d'abord l'hypothèse de symétrie, avant tout calcul de forme quadratique.

#### Solution

La transposée de $A$ est $A$ elle-même. Il s'agit donc de la même matrice, avec la même forme quadratique. **$A^\top$ est symétrique positive.**

**II.B — Valeurs propres d’une matrice symétrique positive**

### Q15
> [!INDICATION]
> Quel théorème fournit une base de vecteurs propres qui soit de plus orthonormée ?

#### Solution

Le **théorème spectral réel** s'applique puisque $A$ est réelle symétrique. Il fournit une base orthonormée de vecteurs propres et des valeurs propres réelles $\lambda_1,\ldots,\lambda_n$. Notons $P$ la matrice dont les colonnes sont les vecteurs de cette base. Alors $P^\top P=I_n$, donc $P^{-1}=P^\top$. La diagonalisation s'écrit
$$\boxed{A=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^\top}$$
La positivité n'a pas encore été utilisée : elle servira à déterminer le signe des $\lambda_i$.

### Q16
> [!INDICATION]
> Partir de l'équation propre et la multiplier par une ligne pour obtenir un scalaire.

#### Solution

L'équation $AX_i=\lambda_iX_i$ est une égalité de colonnes. Multiplions-la à gauche par la ligne $X_i^\top$ :
$$
\begin{aligned}
X_i^\top A X_i&=X_i^\top(\lambda_i X_i)\\
&=\lambda_i\lVert X_i\rVert^2.
\end{aligned}
$$
Cette formule ne suppose pas que le vecteur propre choisi est de norme $1$.

### Q17
> [!INDICATION]
> Dans Q16, quel facteur est strictement positif par la seule définition d'un vecteur propre ?

#### Solution

Par positivité de $A$, on a $X_i^\top A X_i\ge0$. Comme $X_i$ n'est pas nul, on peut diviser l'égalité de Q16 par $\lVert X_i\rVert^2>0$. Il vient
$$\boxed{\lambda_i\ge0\quad(1\le i\le n)}$$

> [!PIEGE]
> « Positive » n'est pas « définie positive ». Une valeur propre nulle est permise ; la preuve ne donne pas une inégalité stricte.

### Q18
> [!INDICATION]
> Reconnaître dans les deux expressions demandées des invariants par similitude.

#### Solution

Soient $\lambda_1,\lambda_2$ les valeurs propres, comptées avec multiplicité. La trace se lit aussi bien sur la matrice de l'énoncé que sur sa forme diagonale. Il en est de même du déterminant. On obtient ainsi
$$
\begin{aligned}
a+c&=\lambda_1+\lambda_2,\\
ac-b^2&=\lambda_1\lambda_2.
\end{aligned}
$$
Q17 assure que les deux $\lambda_i$ sont positifs ou nuls. Leur somme et leur produit le sont aussi : **$a+c\ge0$ et $ac-b^2\ge0$**.

**II.C — Réciproque**

### Q19
> [!INDICATION]
> Dans la décomposition de $A$ en Q15, regrouper les facteurs qui décrivent les coordonnées de $X$ dans la base propre.

#### Solution

Posons $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$. La colonne $X'=P^\top X$ donne les coordonnées dans la base orthonormée propre ; sa transposée est $X^\top P$. On peut donc écrire
$$
\begin{aligned}
X^\top A X&=X^\top P D P^\top X\\
&=(X')^\top D X'\\
&=\sum_{i=1}^n\lambda_i(x'_i)^2.
\end{aligned}
$$
Dans la dernière ligne, la diagonalité de $D$ explique l'absence de termes croisés $x'_i x'_j$ pour $i\ne j$.

### Q20
> [!INDICATION]
> Examiner chaque terme de la somme précédente, sans faire d'hypothèse sur le signe des coordonnées.

#### Solution

Les coordonnées $x'_i$ sont réelles, donc leurs carrés sont positifs ou nuls. Puisque cette fois les $\lambda_i$ sont supposés positifs ou nuls, la formule de Q19 donne $X^\top A X\ge0$ pour toute colonne $X$. Avec la symétrie supposée, cela établit que **$A$ est symétrique positive**.

### Q21
> [!INDICATION]
> Identifier, entre II.B et II.C, la partie qui teste la forme sur les vecteurs propres et celle qui la teste sur tous les vecteurs.

#### Solution

Si la forme quadratique est positive, Q16–Q17 montrent que les valeurs propres sont positives ou nulles. Inversement, pour une matrice réelle symétrique, on dispose de la base orthonormée de Q15 ; si les valeurs propres sont positives ou nulles, Q19–Q20 donnent la positivité sur toutes les colonnes. D'où, **pour $A$ symétrique réelle**,
$$\boxed{A\text{ est positive}\ \Longleftrightarrow\ \operatorname{Sp}(A)\subseteq[0,+\infty[}$$

**II.D — Factorisation**

### Q22
> [!INDICATION]
> Faire apparaître une norme dans la forme quadratique, en veillant à l'ordre des facteurs lors de la transposition.

#### Solution

Pour $B$ à $p$ lignes et $n$ colonnes, le produit $B^\top B$ est bien carré d'ordre $n$. Sa transposée est encore $B^\top B$. Pour chaque colonne $X$ de taille $n$,
$$
\begin{aligned}
X^\top B^\top B X&=(BX)^\top(BX)\\
&=\lVert BX\rVert^2.
\end{aligned}
$$
Il s'agit d'une norme au carré dans $\mathbb R^p$ ; elle ne peut être négative. Ainsi **$B^\top B$ est symétrique positive**.

> [!METHODE]
> Pour établir la positivité, une écriture $B^\top B$ dispense de tout calcul de valeurs propres. Elle explique même les cas d'égalité : la forme s'annule exactement lorsque $BX=0$.

### Q23
> [!INDICATION]
> Factoriser d'abord la matrice diagonale des valeurs propres. Où placer ensuite le changement de base pour obtenir deux facteurs transposés ?

#### Solution

Par Q15 et Q17, écrivons $A=PDP^\top$ avec $D$ diagonale à coefficients positifs ou nuls. On peut en extraire les racines carrées réelles, y compris lorsque certains coefficients sont nuls :
$$S=\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n}).$$
Alors $S^\top S=D$. Posons $B=SP^\top$ ; sa transposée vaut $PS^\top$. On vérifie
$$
\begin{aligned}
B^\top B&=P(S^\top S)P^\top\\
&=PDP^\top\\
&=A.
\end{aligned}
$$
Le facteur $B$ est bien d'ordre $n$. Il n'est pas exigé qu'il soit symétrique ni inversible.

## Partie III — Produits de Kronecker

Le produit $A\otimes B$ remplace **chaque coefficient** $a_{ij}$ par le **bloc** $a_{ij}B$. Il faut donc distinguer les indices qui désignent un bloc et ceux qui désignent un coefficient à l'intérieur de ce bloc.

**III.A — Un exemple**

### Q24
> [!INDICATION]
> Écrire les multiples de $B$ avant de détailler leurs coefficients. Pour les colonnes, les blocs s'empilent verticalement.

#### Solution

Les deux lignes de blocs sont $(B,2B)$ et $(2B,4B)$. En respectant les signes dans chaque copie de $B$, on trouve
$$A\otimes B=\begin{pmatrix}1&-1&2&-2\\-1&1&-2&2\\2&-2&4&-4\\-2&2&-4&4\end{pmatrix}.$$
Pour $X\otimes Y$, la première coordonnée de $X$ donne le bloc $Y$, puis la deuxième donne le bloc $2Y$. D'où
$$X\otimes Y=\begin{pmatrix}1\\-1\\2\\-2\end{pmatrix}.$$

### Q25
> [!INDICATION]
> Chercher une propriété de la matrice réelle qui assure la diagonalisation sans calculer le polynôme caractéristique.

#### Solution

Chacun des blocs est un multiple de la matrice symétrique $B$. De plus, les deux blocs situés de part et d'autre de la diagonale sont identiques car $a_{12}=a_{21}$. La transposition de la matrice entière laisse donc tous les coefficients inchangés. Le théorème spectral s'applique : **$A\otimes B$ est diagonalisable sur $\mathbb R$**.

### Q26
> [!INDICATION]
> Pour chaque image, chercher un même rapport de proportionnalité sur toutes les composantes.

#### Solution

La multiplication par $A$ envoie $X$ sur $(5,10)^\top$, soit $5X$. De même, $B$ envoie $Y$ sur $(2,-2)^\top$, soit $2Y$.

Prenons à présent $Z=X\otimes Y$ calculé en Q24. Le produit de la première ligne de $A\otimes B$ par $Z$ vaut $1+1+4+4=10$. Les trois autres lignes sont respectivement $-1$, $2$ et $-2$ fois la première. L'image est donc $(10,-10,20,-20)^\top$, soit $10Z$. Les trois vecteurs étant non nuls, **les valeurs propres correspondantes sont $5$ pour $X$, $2$ pour $Y$ et $10$ pour $Z$**.

**III.B — Propriétés du produit de Kronecker**

Les preuves demandées dans cette sous-partie peuvent être faites en taille $2$. La lecture par blocs permet ensuite de comprendre pourquoi les mêmes identités sont valables dans les dimensions générales indiquées par l'énoncé.

### Q27
> [!INDICATION]
> Comparer le bloc de même position des deux membres, plutôt que de détailler seize coefficients.

#### Solution

Pour $1\le i,j\le2$, le coefficient $(i,j)$ de $\alpha A+A'$ vaut $\alpha a_{ij}+a'_{ij}$. C'est ce scalaire qui multiplie tout le bloc $B$ dans le produit de Kronecker. Or
$$(\alpha a_{ij}+a'_{ij})B=\alpha(a_{ij}B)+a'_{ij}B.$$
À droite, on reconnaît la combinaison des blocs $(i,j)$ de $A\otimes B$ et $A'\otimes B$. Comme c'est vrai pour les quatre positions,
$$\boxed{(\alpha A+A')\otimes B=\alpha(A\otimes B)+A'\otimes B}$$

### Q28
> [!INDICATION]
> La transposition complète déplace les blocs et agit aussi sur leur contenu. De quel bloc part-on pour arriver à la position $(i,j)$ ?

#### Solution

Le bloc qui arrive en $(i,j)$ était en $(j,i)$ et valait $a_{ji}B$. Il est lui-même transposé : son nouveau contenu est $a_{ji}B^\top$. Or le coefficient $(i,j)$ de $A^\top$ est $a_{ji}$. Tous les blocs concordent, d'où
$$\boxed{(A\otimes B)^\top=A^\top\otimes B^\top}$$
Si $A^\top=A$ et $B^\top=B$, le membre de droite est $A\otimes B$. C'est exactement la **symétrie** du produit.

### Q29
> [!INDICATION]
> Suivre la diagonale principale de la grande matrice : quelles diagonales de petits blocs parcourt-elle ?

#### Solution

En taille $2$, les blocs hors diagonale ne contribuent pas à la trace. Dans le premier bloc diagonal on lit la trace de $a_{11}B$, dans le second celle de $a_{22}B$. Par conséquent,
$$
\begin{aligned}
\operatorname{tr}(A\otimes B)&=a_{11}\operatorname{tr}(B)+a_{22}\operatorname{tr}(B)\\
&=\operatorname{tr}(A)\operatorname{tr}(B).
\end{aligned}
$$
Pour un nombre quelconque de blocs, les termes deviennent $a_{ii}\operatorname{tr}(B)$ et leur somme donne la même formule.

> [!PIEGE]
> C'est le **produit de Kronecker** qui multiplie les traces. Cette formule n'est pas une propriété du produit matriciel ordinaire.

**III.C — Vecteurs propres et positivité**

### Q30
> [!INDICATION]
> Dans (III.3), une colonne peut jouer le rôle d'une matrice à un seul indice de colonne.

> [!INDICATION]
> Une relation de proportionnalité ne suffit pas à elle seule pour avoir un vecteur propre. Examiner une composante bien choisie.

#### Solution

L'identité (III.3) s'applique aux facteurs de droite $X$ et $Y$. En utilisant ensuite leurs équations propres,
$$
\begin{aligned}
(A\otimes B)(X\otimes Y)&=(AX)\otimes(BY)\\
&=(\lambda X)\otimes(\mu Y)\\
&=(\lambda\mu)(X\otimes Y).
\end{aligned}
$$
Il existe un $i$ pour lequel $x_i\ne0$ et un $k$ pour lequel $y_k\ne0$. Dans le bloc $x_iY$ de la colonne produit, la coordonnée $k$ vaut $x_i y_k\ne0$. Ainsi **$X\otimes Y$ est un vecteur propre et $\lambda\mu$ une valeur propre**, même si ce produit de valeurs propres est nul.

### Q31
> [!INDICATION]
> Chercher une factorisation comme en II.D plutôt que toutes les racines d'un polynôme de degré $n^2$.

> [!INDICATION]
> Introduire un facteur pour $A$ et un pour $B$, puis regrouper les deux facteurs transposés grâce à (III.3).

#### Solution

La positivité symétrique de $A$ et $B$ donne, par Q23, des matrices $U,V$ d'ordre $n$ telles que $A=U^\top U$ et $B=V^\top V$. On a
$$
\begin{aligned}
A\otimes B&=(U^\top U)\otimes(V^\top V)\\
&=(U^\top\otimes V^\top)(U\otimes V)\\
&=(U\otimes V)^\top(U\otimes V).
\end{aligned}
$$
Q22 donne alors la propriété voulue en une fois : **$A\otimes B$ est une matrice symétrique positive d'ordre $n^2$**.

> [!METHODE]
> Q30 exhibe des valeurs propres, mais ne dit pas à elle seule qu'on les a toutes trouvées. La factorisation évite d'avoir à construire une base propre de la grande matrice.

**III.D — Base canonique et transposition partielle**

### Q32
> [!INDICATION]
> Sur une grille de quatre blocs, placer le seul bloc non nul. À l'intérieur de ce bloc, placer ensuite le seul coefficient non nul.

#### Solution

Pour $E_{1,2}^{(2)}\otimes E_{2,1}^{(2)}$, le bloc non nul est en haut à droite. Son $1$ est en deuxième ligne et première colonne **dans le bloc**. Dans la matrice entière, il est donc en deuxième ligne et troisième colonne. On a obtenu $E_{2,3}^{(4)}$.

Pour les seize calculs, on procède toujours en deux temps. La ligne du tableau fixe le bloc $(i,j)$, sa colonne fixe la place $(k,l)$ dans ce bloc. La case $(r,s)$ signifie que le résultat est **$E_{r,s}^{(4)}$** :

| Bloc $(i,j)$ / place $(k,l)$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ |
|---|---|---|---|---|
| $(1,1)$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ |
| $(1,2)$ | $(1,3)$ | $(1,4)$ | $(2,3)$ | $(2,4)$ |
| $(2,1)$ | $(3,1)$ | $(3,2)$ | $(4,1)$ | $(4,2)$ |
| $(2,2)$ | $(3,3)$ | $(3,4)$ | $(4,3)$ | $(4,4)$ |

### Q33
> [!INDICATION]
> Compter les lignes entières franchies avant la première ligne du bloc $(i,j)$, puis ajouter le numéro de ligne à l'intérieur du bloc. Faire de même pour les colonnes.

#### Solution

Chaque ligne de blocs représente $n$ lignes ordinaires. Avant le bloc de ligne $i$, on a donc franchi $n(i-1)$ lignes. Le $1$ du second facteur se trouve sur la ligne locale $k$, d'où la ligne globale $n(i-1)+k$. De même, sa colonne globale est $n(j-1)+l$. Comme il n'y a qu'un seul $1$ dans le produit, on obtient, pour les quatre indices compris entre $1$ et $n$,
$$\boxed{E_{i,j}^{(n)}\otimes E_{k,l}^{(n)}=E_{n(i-1)+k,\,n(j-1)+l}^{(n^2)}}$$
On retrouve ainsi toutes les matrices élémentaires d'ordre $n^2$ : le numéro global d'une ligne détermine à la fois sa ligne de blocs et sa ligne locale, et de même pour une colonne.

### Q34
> [!INDICATION]
> $\tau_2$ est donnée sur une base. Développer les deux facteurs de manière que le produit fasse apparaître cette base.

#### Solution

Pour alléger, posons $E_{ij}=E_{i,j}^{(n)}$. Écrivons $A=\sum_{i,j}a_{ij}E_{ij}$ et $B=\sum_{k,l}b_{kl}E_{kl}$. Par bilinéarité, les coefficients du développement de $A\otimes B$ dans la base de l'énoncé sont $a_{ij}b_{kl}$. La linéarité de $\tau_2$ permet de traiter les termes un à un :
$$
\begin{aligned}
\tau_2(A\otimes B)
&=\sum_{i,j,k,l}a_{ij}b_{kl}\,\tau_2(E_{ij}\otimes E_{kl})\\
&=\sum_{i,j,k,l}a_{ij}b_{kl}\,E_{ij}\otimes E_{lk}\\
&=\left(\sum_{i,j}a_{ij}E_{ij}\right)\otimes\left(\sum_{k,l}b_{kl}E_{lk}\right)\\
&=A\otimes B^\top.
\end{aligned}
$$

> [!METHODE]
> Plus généralement, une matrice de blocs $M_{ij}$ s'écrit $\sum_{i,j} E_{ij}\otimes M_{ij}$. Ainsi $\tau_2$ transpose chaque bloc **sans l'échanger** avec un autre. C'est la différence avec la transposition complète de Q28.

**III.E — Application aux entiers algébriques**

### Q35
> [!INDICATION]
> Chercher un polynôme de degré minimal ayant la racine prescrite et vérifier la nature de ses coefficients.

#### Solution

Soit $\alpha$ un entier relatif. Le polynôme $P(X)=X-\alpha$ a pour coefficients $1$ et $-\alpha$, deux entiers ; son coefficient dominant vaut $1$ et $P(\alpha)=0$. C'est un témoin de la définition : **tout entier relatif est un entier algébrique**.

### Q36
> [!INDICATION]
> Quelle petite puissance de chacun des deux nombres est un entier relatif ?

#### Solution

On a $\mathrm i^2=-1$. Le polynôme unitaire $X^2+1$ à coefficients dans $\mathbb Z$ s'annule donc en $\mathrm i$. De même, $(\sqrt2)^2=2$, donc $X^2-2$ convient pour $\sqrt2$. **Les deux nombres sont des entiers algébriques.**

### Q37
> [!INDICATION]
> Isoler le radical avant d'élever au carré ; ramener ensuite l'équation à un polynôme unitaire.

#### Solution

La définition donne $2\varphi-1=\sqrt5$. En élevant au carré et en simplifiant,
$$
\begin{aligned}
4\varphi^2-4\varphi+1&=5,\\
\varphi^2-\varphi-1&=0.
\end{aligned}
$$
Le polynôme **$X^2-X-1$** est bien unitaire à coefficients entiers. Cela suffit : il n'y a pas à montrer que ce polynôme est irréductible.

### Q38
> [!INDICATION]
> Transformer chaque racine d'un polynôme unitaire en valeur propre. Vérifier quels coefficients sont utilisés pour construire la matrice correspondante.

> [!INDICATION]
> Quelle opération sur ces deux matrices conserve des coefficients entiers et fait intervenir le produit des valeurs propres ?

#### Solution

Choisissons des polynômes unitaires $P,Q\in\mathbb Z[X]$ dont $\alpha,\beta$ sont respectivement racines. Q11 donne deux matrices compagnons $U,V$ de polynômes caractéristiques $P,Q$. Leurs dernières colonnes contiennent les opposés des coefficients non dominants, et les autres coefficients sont des $0$ ou des $1$ : **les deux matrices sont à coefficients entiers**.

Les racines peuvent être complexes. Comme $\det(\alpha I-U)=0$, il existe une colonne complexe non nulle $x$ telle que $Ux=\alpha x$ ; de même, choisissons $y\ne0$ pour $Vy=\beta y$. La preuve de Q30 s'applique sans changement : les composantes de $(U\otimes V)(x\otimes y)$ sont les produits des composantes correspondantes de $Ux$ et de $Vy$. On obtient
$$(U\otimes V)(x\otimes y)=\alpha\beta(x\otimes y),$$
avec $x\otimes y\ne0$. Enfin, les coefficients de $U\otimes V$ sont des produits d'entiers. Son polynôme caractéristique, unitaire, est à coefficients entiers d'après le résultat admis. Il s'annule en $\alpha\beta$, qui est donc **un entier algébrique**.

> [!PIEGE]
> Prendre simplement $PQ$ ne résout pas le problème : ses racines sont celles de $P$ ou de $Q$. C'est le passage par le produit de Kronecker qui fournit un polynôme s'annulant au produit des deux nombres.

## Partie IV — États quantiques de Werner

Un élément de $\mathcal Q_N$ est ici une matrice **réelle**, symétrique positive, d'ordre $N$ et de trace $1$. Pour montrer qu'une matrice est un état, deux vérifications distinctes sont donc nécessaires : la positivité symétrique et la normalisation de la trace.

### Q39
> [!INDICATION]
> Examiner séparément l'effet des deux poids sur la forme quadratique et sur la trace.

#### Solution

Fixons $A,B\in\mathcal Q_N$ et $t\in[0,1]$. Comme $t\ge0$ et $1-t\ge0$, Q13 assure que la combinaison $tA+(1-t)B$ est symétrique positive. Par ailleurs,
$$
\begin{aligned}
\operatorname{tr}(tA+(1-t)B)&=t\operatorname{tr}(A)+(1-t)\operatorname{tr}(B)\\
&=1.
\end{aligned}
$$
La combinaison appartient à $\mathcal Q_N$ pour tout $t$ du segment : **$\mathcal Q_N$ est convexe**.

### Q40
> [!INDICATION]
> Étudier d'abord chaque produit sans son poids. Repérer ensuite où intervient le signe des $p_i$ et où intervient leur somme.

#### Solution

Pour chaque $i$, Q31 donne la positivité symétrique de $A_i\otimes B_i$, d'ordre $n^2$. Sa trace vaut $1$ par Q29 puisque les deux facteurs ont trace $1$. Les poids étant positifs ou nuls, Q13, répétée pour la somme finie, conserve la positivité symétrique. Pour la trace, on obtient
$$
\begin{aligned}
\operatorname{tr}\left(\sum_{i=1}^m p_i A_i\otimes B_i\right)
&=\sum_{i=1}^m p_i\operatorname{tr}(A_i\otimes B_i)\\
&=\sum_{i=1}^m p_i\\
&=1.
\end{aligned}
$$
La somme est donc bien **un état de $\mathcal Q_{n^2}$**.

### Q41
> [!INDICATION]
> Partir de la décomposition qui définit la séparabilité et appliquer $\tau_2$ terme à terme. Se rappeler la symétrie du second facteur.

#### Solution

Si l'état est séparable, il s'écrit $C=\sum_i p_i A_i\otimes B_i$ avec $A_i,B_i\in\mathcal Q_n$. Par linéarité et par Q34,
$$\tau_2(C)=\sum_i p_i A_i\otimes B_i^\top.$$
Dans le cadre réel du problème, chaque $B_i$ est symétrique, donc chaque produit de cette somme est resté inchangé. On a même **$\tau_2(C)=C$**. En particulier, puisque $C$ est un état, $\tau_2(C)$ est symétrique positive.

> [!METHODE]
> Cette propriété donne un test dans un sens précis : une seule valeur propre négative de la transposée partielle suffit à exclure toute décomposition séparable, sans chercher les facteurs ni les poids.

### Q42
> [!INDICATION]
> Abréger la ligne élémentaire par $r_i$. Dans le développement du produit des deux sommes, employer deux indices indépendants.

> [!INDICATION]
> Vérifier la taille de $r_i^\top r_j$ et repérer la position de son unique coefficient non nul.

#### Solution

Posons $r_i=E_{1,i}^{(1,n)}$. Comme $\Psi$ est une ligne, $\Psi^\top\Psi$ est une matrice d'ordre $n^2$. La transposition de chaque terme puis la formule (III.3) donnent
$$
\begin{aligned}
\Psi^\top\Psi
&=\frac1n\sum_{i,j=1}^n (r_i^\top\otimes r_i^\top)(r_j\otimes r_j)\\
&=\frac1n\sum_{i,j=1}^n (r_i^\top r_j)\otimes(r_i^\top r_j).
\end{aligned}
$$
Le produit de la colonne $r_i^\top$ par la ligne $r_j$ ne possède qu'un $1$, à la place $(i,j)$. Par conséquent,
$$\boxed{\Psi^\top\Psi=\frac1n\sum_{i,j=1}^n E_{i,j}^{(n)}\otimes E_{i,j}^{(n)}}$$
En particulier, son bloc $(i,j)$ est $E_{i,j}^{(n)}/n$.

> [!PIEGE]
> Dans l'ordre inverse, $r_j r_i^\top$ serait un scalaire. Intervertir ligne et colonne ferait disparaître à tort tous les termes où $i\ne j$.

### Q43
> [!INDICATION]
> Pour la positivité, reconnaître une forme déjà étudiée avec un facteur rectangulaire. Pour la trace, identifier les termes de Q42 qui y contribuent.

#### Solution

Q22 s'applique avec $B=\Psi$, même si $B$ n'a qu'une ligne. La matrice $\Psi^\top\Psi$ est donc symétrique positive. Pour sa trace, écrivons $E_{ij}=E_{i,j}^{(n)}$ et utilisons Q29 :
$$\operatorname{tr}(\Psi^\top\Psi)=\frac1n\sum_{i,j=1}^n(\operatorname{tr}E_{ij})^2.$$
Si $i\ne j$, le $1$ de $E_{ij}$ est hors de la diagonale, donc la trace est nulle. Si $i=j$, elle vaut $1$. Il y a exactement $n$ termes de ce second type ; la trace totale vaut donc $1$. On a bien **$\Psi^\top\Psi\in\mathcal Q_{n^2}$**.

### Q44
> [!INDICATION]
> Ranger les coordonnées dans l'ordre des couples $(1,1),(1,2),(2,1),(2,2)$ et repérer ceux que sélectionne la somme définissant $\Psi$.

#### Solution

La ligne $r_1\otimes r_1$ a son $1$ en première position ; $r_2\otimes r_2$ a le sien en quatrième position. On trouve
$$\Psi=\frac1{\sqrt2}\begin{pmatrix}1&0&0&1\end{pmatrix}.$$
Le produit extérieur $\Psi^\top\Psi$ a donc des coefficients non nuls aux intersections des lignes $1,4$ et des colonnes $1,4$ :
$$\Psi^\top\Psi=\frac12\begin{pmatrix}1&0&0&1\\0&0&0&0\\0&0&0&0\\1&0&0&1\end{pmatrix}.$$

### Q45
> [!INDICATION]
> Avant de développer $W_p$, comparer son écriture à celle d'une combinaison convexe. Vérifier la normalisation du terme contenant l'identité.

#### Solution

Q43 a déjà montré que $\Psi^\top\Psi$ est un état. L'identité $I_4$ est symétrique positive mais sa trace vaut $4$ ; c'est donc **$I_4/4$** qui est un état. Les poids $p$ et $1-p$ sont positifs ou nuls et de somme $1$. Par convexité de $\mathcal Q_4$ établie en Q39,
$$\boxed{W_p\in\mathcal Q_4}$$

### Q46
> [!INDICATION]
> Distinguer les coefficients qui reçoivent une contribution de l'identité et ceux qui proviennent uniquement de $\Psi^\top\Psi$.

#### Solution

Sur les positions diagonales $1$ et $4$, le coefficient vaut $p/2+(1-p)/4$, soit $(1+p)/4$. Sur les deux positions diagonales centrales, seul le terme $(1-p)/4$ subsiste. Enfin, les positions $(1,4)$ et $(4,1)$ reçoivent chacune $p/2$. En mettant $1/4$ en facteur,
$$W_p=\frac14\begin{pmatrix}1+p&0&0&2p\\0&1-p&0&0\\0&0&1-p&0\\2p&0&0&1+p\end{pmatrix}.$$
On vérifie les deux extrêmes : $W_0=I_4/4$ et $W_1=\Psi^\top\Psi$.

### Q47
> [!INDICATION]
> Découper $W_p$ en quatre blocs de taille $2$. L'indice de $\tau_2$ indique ce qu'il faut transposer.

> [!INDICATION]
> Repérer les axes qui restent stables. Dans le plan restant, essayer les directions somme et différence des deux vecteurs de la base.

#### Solution

Par Q34 et la décomposition en blocs, les blocs restent en place et sont transposés **à l'intérieur**. Ainsi le coefficient en $(1,4)$ passe en $(2,3)$, dans le même bloc supérieur droit. Celui en $(4,1)$ passe en $(3,2)$. La diagonale ne change pas :
$$\tau_2(W_p)=\frac14\begin{pmatrix}1+p&0&0&0\\0&1-p&2p&0\\0&2p&1-p&0\\0&0&0&1+p\end{pmatrix}.$$

Notons $e_1,\ldots,e_4$ les colonnes canoniques. Les axes dirigés par $e_1$ et $e_4$ donnent la valeur propre $(1+p)/4$. Sur le plan engendré par $e_2,e_3$, le bloc central de $4\tau_2(W_p)$ a pour diagonale $1-p$ et pour coefficients hors diagonale $2p$. La somme $e_2+e_3$ est donc multipliée par $1-p+2p$, et la différence $e_2-e_3$ par $1-p-2p$, pour cette matrice multipliée par $4$.

Après division par $4$, les valeurs propres, **comptées avec répétition**, sont
$$\boxed{\frac{1+p}{4},\quad\frac{1+p}{4},\quad\frac{1+p}{4},\quad\frac{1-3p}{4}}$$
Les quatre vecteurs utilisés forment une base, donc la liste est complète. Pour $p=0$, les deux expressions coïncident : la valeur propre $1/4$ est quadruple.

> [!METHODE]
> La somme des quatre valeurs trouvées doit être égale à la trace. Ici la transposition des blocs n'a changé aucun coefficient diagonal, et la somme vaut bien $1$.

### Q48
> [!INDICATION]
> Formuler la contraposée de Q41. Chercher ensuite une inégalité **stricte** sur l'une des valeurs propres de Q47.

#### Solution

Si $\tau_2(W_p)$ n'est pas positive, $W_p$ ne peut pas être séparable. La valeur propre $(1+p)/4$ est toujours positive sur $[0,1]$. En revanche,
$$\frac{1-3p}{4}<0\quad\Longleftrightarrow\quad p>\frac13.$$
Pour ces paramètres, Q21 exclut la positivité et Q41 exclut alors la séparabilité. L'intervalle demandé peut donc être choisi égal à
$$\boxed{I=\left]\frac13,1\right]}$$

À $p=1/3$, la dernière valeur propre est nulle, pas négative : **le seul test du signe ne permet pas de conclure à cette borne**, ni de déduire la séparabilité en dessous du seuil.

**Complément propre au cadre réel du sujet.** On peut distinguer ce test de l'égalité plus forte obtenue en Q41 : tout état séparable au sens de l'énoncé est fixé par $\tau_2$. Or le coefficient $(1,4)$ de $W_p$ vaut $p/2$, tandis que celui de $\tau_2(W_p)$ vaut $0$. Cette autre observation exclut aussi la séparabilité réelle pour $0<p\le1/3$. Elle ne repose pas sur une réciproque du test de positivité. Pour $p=0$, on a explicitement $W_0=(I_2/2)\otimes(I_2/2)$.

## Bilan

- **Réduction.** Un polynôme scindé suffit pour trigonaliser ; pour diagonaliser, il faut assez de directions propres. Le mineur de Q9 explique précisément pourquoi, pour une matrice compagnon, racines simples et diagonalisation sont équivalentes.
- **Positivité.** Choisir le test adapté au but : le théorème spectral pour détecter une valeur propre négative, une factorisation $B^\top B$ pour prouver directement la positivité, la linéarité de la forme quadratique pour les combinaisons à poids positifs.
- **Calcul par blocs.** Conserver les deux niveaux d'indices. Le premier place le bloc, le second place un coefficient dans ce bloc. Cette distinction suffit pour retrouver les matrices élémentaires de Q33 et calculer une transposée partielle sans formule à mémoriser.
- **Raisonnement final.** Pour réfuter l'existence d'une décomposition, chercher une propriété nécessaire commune à tous ses termes. Ici la positivité après transposition partielle fournit cette propriété, et la direction $e_2-e_3$ en révèle la défaillance pour $p>1/3$.
