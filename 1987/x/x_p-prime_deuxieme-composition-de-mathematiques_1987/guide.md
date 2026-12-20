# X-ENS P prime — Deuxième composition de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70548b2c5d542b1005336be14d1d38a9f85c4d3d#diff-70b351917b23f3576727508b932a632345d58ab9d97dcd08d895be4d9afc76d9) |

## Présentation du sujet

Comment ramener quatre matrices à une forme commune par **un seul changement de base** ? Dans ce problème, les matrices sont complexes d'ordre quatre. Chacune a pour carré l'identité et le produit de deux matrices distinctes change de signe quand on inverse leur ordre. Ces deux règles suffisent pour construire la matrice de passage. Elles permettent aussi de passer d'une équation du premier ordre à l'équation des ondes.

Les 26 repères suivent les questions et sous-questions de l'option P′. Chaque repère est accompagné de celui du sujet. Voici une répartition possible des quatre heures, avec quinze minutes de relecture.

| Partie | Repères | Travail à prévoir | Temps indicatif |
|---|---|---|---|
| I | Q1 à Q9 | Trace, diagonalisation et symétries | 40 min |
| II | Q10 à Q16 | Produits de matrices, base et commutation | 60 min |
| III | Q17 à Q22 | Construction d'une matrice de passage | 75 min |
| IV | Q23 à Q26 | Orthogonalité et dérivation des fonctions composées | 50 min |

Les calculs de I se réutilisent tout au long du sujet. La difficulté principale se situe en III.2, où il faut établir successivement une identité, une existence et une inversibilité. En cas de blocage, Q23 et Q25 se traitent directement avec les hypothèses sur les quatre matrices.

On travaille dans $\mathcal A=\mathcal M_4(\mathbb C)$. La lettre $I$ désigne la matrice identité. On note $E_{rs}$ la matrice dont le seul coefficient non nul est un $1$ en position $(r,s)$.

## Partie I — Deux involutions qui anticommutent

On commence par deux propriétés de la trace. La première permet de comparer deux calculs d'un même nombre. La seconde servira en Q22 pour construire une matrice inversible.

**Rappel de cours.** La trace est la somme des coefficients diagonaux. Dans une base propre, elle se lit donc comme la somme des valeurs propres comptées avec leurs multiplicités. Une involution est un endomorphisme dont le carré est l'identité.

### Q1

**I.1.a — Comparer les traces de $AB$ et de $BA$.**

> [!INDICATION]
> Écrire le coefficient diagonal de rang $r$ de $AB$. Dans la somme obtenue, quel rôle joue l'indice de colonne de $A$ ?

#### Solution

Écrivons $A=(a_{rs})$ et $B=(b_{rs})$. Les deux indices parcourent les entiers de $1$ à $4$. Le coefficient $(AB)_{rr}$ est la somme des $a_{rs}b_{sr}$ sur $s$. En sommant d'abord sur $r$ dans la somme double, on fait apparaître les coefficients diagonaux de $BA$.

$$
\begin{aligned}
\operatorname{Tr}(AB)&=\sum_r\sum_s a_{rs}b_{sr}\\
&=\sum_s\sum_r b_{sr}a_{rs}\\
&=\operatorname{Tr}(BA).
\end{aligned}
$$

**Les produits $AB$ et $BA$ ont la même trace.**

> [!METHODE]
> En regroupant un produit de plusieurs matrices en deux blocs, on peut faire passer le premier bloc en dernière position sous la trace. Ce décalage cyclique conserve l'ordre des facteurs dans chaque bloc.

### Q2

**I.1.b — Choisir $B$ lorsque $A$ est non nulle.**

> [!INDICATION]
> Repérer une entrée non nulle de $A$. Dans la somme double de Q1, choisir les coefficients de $B$ pour ne conserver que le terme correspondant à cette entrée.

#### Solution

Fixons $r,s$ tels que $a_{rs}\ne 0$. Dans la trace du produit, le coefficient qui multiplie $a_{rs}$ est $b_{sr}$. On lui donne la valeur $1$ et l'on annule tous les autres. Ainsi **$B=E_{sr}$ convient**, puisque

$$
\operatorname{Tr}(AE_{sr})=a_{rs}.
$$

Par exemple, pour extraire le coefficient de la première ligne et de la troisième colonne de $A$, il faut multiplier à droite par $E_{31}$.

> [!PIEGE]
> Sur $\mathbb C$, prendre la transposée de $A$ donne une somme de carrés qui peut s'annuler. Les deux entrées $1$ et $i$ suffisent à produire cette annulation. Pour obtenir une somme de modules au carré, on pourrait aussi prendre la transposée de la conjuguée de $A$.

### Q3

**I.2.a — Déterminer les traces de deux involutions qui anticommutent.**

> [!INDICATION]
> Le produit $BAB$ contient deux facteurs $B$. Les rapprocher une première fois sous la trace, puis une seconde fois dans le produit matriciel lui-même.

#### Solution

Les hypothèses sont $A^2=I$, $B^2=I$ et $AB=-BA$. En décalant le premier facteur sous la trace, on trouve

$$
\begin{aligned}
\operatorname{Tr}(BAB)&=\operatorname{Tr}(AB^2)\\
&=\operatorname{Tr}(A).
\end{aligned}
$$

En échangeant cette fois deux facteurs voisins dans le produit, on fait apparaître un signe moins.

$$
\begin{aligned}
\operatorname{Tr}(BAB)&=-\operatorname{Tr}(B^2A)\\
&=-\operatorname{Tr}(A).
\end{aligned}
$$

La trace de $A$ est égale à son opposé. En appliquant les deux calculs à $ABA$, on obtient aussi le résultat pour $B$.

$$
\begin{aligned}
\boxed{\operatorname{Tr}(A)=0}\\
\boxed{\operatorname{Tr}(B)=0}
\end{aligned}
$$

### Q4

**I.2.b — Étudier la diagonalisation et les multiplicités.**

> [!INDICATION]
> Quel polynôme annule chaque matrice ? Examiner ses racines, puis utiliser à la fois la dimension de l'espace et le calcul de Q3.

#### Solution

**Rappel de cours.** Une matrice annulée par un polynôme scindé à racines simples est diagonalisable. Ses valeurs propres sont à chercher parmi les racines de ce polynôme.

Ici $X^2-1$ annule les deux matrices et a deux racines simples, $1$ et $-1$. Pour l'une ou l'autre matrice, désignons par $m_+$ et $m_-$ les dimensions des espaces propres correspondants, en autorisant provisoirement une dimension nulle. La diagonalisation et Q3 donnent

$$
\begin{aligned}
m_++m_-&=4,\\
m_+-m_-&=0.
\end{aligned}
$$

La somme de ces deux équations donne $2m_+=4$. **Les deux matrices sont donc diagonalisables et admettent chacune $1$ et $-1$ comme valeurs propres doubles.**

### Q5

**I.2.c — Étudier $iAB$ et calculer la trace de $AB$.**

> [!INDICATION]
> Dans le carré de $AB$, échanger les deux facteurs du milieu. Tenir ensuite compte du carré du scalaire $i$.

> [!INDICATION]
> Pour l'anticommutation, calculer séparément les produits à gauche et à droite par $A$, puis par $B$. Pour la trace, revenir à Q1.

#### Solution

Posons $C=iAB$. Le signe qui provient de $i^2$ et celui qui provient de l'anticommutation se compensent.

$$
\begin{aligned}
C^2&=-ABAB\\
&=A^2B^2\\
&=I.
\end{aligned}
$$

Pour les produits avec $A$ et $B$, on obtient

$$
\begin{aligned}
AC&=iB,\\
CA&=-iB,\\
BC&=-iA,\\
CB&=iA.
\end{aligned}
$$

Ainsi **$C$ anticommute avec $A$ et avec $B$**. En outre,

$$
\begin{aligned}
\operatorname{Tr}(AB)&=\operatorname{Tr}(BA)\\
&=-\operatorname{Tr}(AB).
\end{aligned}
$$

Il vient **$\operatorname{Tr}(AB)=0$**. Par linéarité, $C$ est aussi de trace nulle. Comme son carré est $I$, le raisonnement de Q4 donne **les valeurs propres $1$ et $-1$, de multiplicité deux chacune**.

> [!METHODE]
> Les calculs de produits de cette question sont valables pour des matrices de toute taille. Seul le calcul des multiplicités fait intervenir la dimension quatre. Cette distinction sera utile en Q16.

### Q6

**I.3.a — Déterminer les dimensions des quatre sous-espaces.**

> [!INDICATION]
> Traduire « être invariant » pour un vecteur sous la forme d'une équation de vecteur propre. Identifier ensuite l'autre espace propre maximal.

#### Solution

Dans $\mathbb C^4$, considérons les endomorphismes $\alpha$ et $\beta$ du sujet. Ils ont pour matrices respectives $A$ et $B$. Soit $\gamma$ l'un de ces deux endomorphismes. Ses points fixes forment l'espace propre pour $1$. L'autre valeur propre est $-1$ et la dimension maximale demandée conduit à prendre son espace propre tout entier. Ainsi

$$
\begin{aligned}
P_\gamma&=\ker(\gamma-\mathrm{Id}),\\
\Pi_\gamma&=\ker(\gamma+\mathrm{Id}).
\end{aligned}
$$

Par Q4, **les quatre sous-espaces sont des plans de dimension complexe deux**.

### Q7

**I.3.b — Donner une définition géométrique de $\alpha$ et de $\beta$.**

> [!INDICATION]
> Décomposer un vecteur suivant les deux espaces propres de $\alpha$ et suivre séparément ses deux composantes.

#### Solution

La diagonalisation donne $\mathbb C^4=P_\alpha\oplus\Pi_\alpha$. Écrivons donc un vecteur sous la forme $u+v$, avec $u\in P_\alpha$ et $v\in\Pi_\alpha$. Il vient

$$
\alpha(u+v)=u-v.
$$

Le milieu du segment joignant le vecteur à son image est $u$, et leur différence appartient à $\Pi_\alpha$. C'est la **symétrie par rapport à $P_\alpha$ parallèlement à $\Pi_\alpha$**. Le même calcul décrit $\beta$ comme la **symétrie par rapport à $P_\beta$ parallèlement à $\Pi_\beta$**.

> [!PIEGE]
> Une symétrie vectorielle se définit avec deux sous-espaces supplémentaires. L'orthogonalité de ces sous-espaces demanderait une hypothèse supplémentaire.

### Q8

**I.3.c — Déterminer les six intersections deux à deux.**

> [!INDICATION]
> Traiter à part les deux espaces propres d'un même endomorphisme. Pour les quatre autres intersections, employer deux signes indépendants.

> [!INDICATION]
> Appliquer $\alpha\beta+\beta\alpha$ à un vecteur qui appartiendrait aux deux espaces choisis.

#### Solution

Les deux espaces propres d'une même symétrie sont en somme directe. Cela règle les deux intersections $P_\alpha\cap\Pi_\alpha$ et $P_\beta\cap\Pi_\beta$.

Pour les autres, un vecteur $x$ de l'intersection vérifie $\alpha(x)=\varepsilon x$ et $\beta(x)=\eta x$. Chacun des deux signes peut prendre les valeurs $1$ ou $-1$. On obtient

$$
\begin{aligned}
0&=(\alpha\beta+\beta\alpha)(x)\\
&=\eta\alpha(x)+\varepsilon\beta(x)\\
&=2\varepsilon\eta x.
\end{aligned}
$$

Le scalaire qui multiplie $x$ est non nul. Ainsi **les six intersections sont réduites à $\{0\}$**.

### Q9

**I.3.d — Calculer les images des plans de points fixes.**

> [!INDICATION]
> Pour $x$ fixé par $\beta$, calculer $\beta(\alpha(x))$. Une fois l'inclusion obtenue, comparer les dimensions.

#### Solution

Soit $x\in P_\beta$. Alors

$$
\begin{aligned}
\beta(\alpha(x))&=-\alpha(\beta(x))\\
&=-\alpha(x).
\end{aligned}
$$

Donc $\alpha(x)\in\Pi_\beta$. Comme $\alpha$ est inversible, elle préserve la dimension du plan $P_\beta$. L'image est incluse dans un plan de même dimension, d'où l'égalité. On échange ensuite les deux symétries.

$$
\begin{aligned}
\boxed{\alpha(P_\beta)=\Pi_\beta}\\
\boxed{\beta(P_\alpha)=\Pi_\alpha}
\end{aligned}
$$

> [!METHODE]
> Plus généralement, si $uv=-vu$ et si $v(x)=\lambda x$, alors $v(u(x))=-\lambda u(x)$. Quand $u$ est une involution, elle échange les deux espaces propres associés à $\lambda$ et à $-\lambda$.

## Partie II — Une base de l'algèbre des matrices

On dispose maintenant de quatre générateurs $A_1,\ldots,A_4$ de carré $I$, qui anticommutent deux à deux. Pour éviter de calculer séparément tous les produits, on va tenir compte des indices présents dans chaque matrice.

**Rappel de cours.** Une famille libre de seize éléments de $\mathcal A$ en est une base, car les seize matrices élémentaires forment déjà une base de cet espace. Pour prouver la liberté, on peut chercher des applications linéaires qui isolent les coefficients d'une relation.

### Q10

**II.1.a — Déterminer les traces et les valeurs propres des dix premières matrices.**

> [!INDICATION]
> Pour chacun des six couples proposés, identifier les trois matrices étudiées ensemble dans la partie I.

#### Solution

Pour tout couple d'indices distincts, Q3 et Q4 s'appliquent aux deux générateurs. Chacun des quatre générateurs appartient à au moins un tel couple. Pour les six matrices suivantes, les indices sont les suivants.

| Indice de la matrice | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| Couple $(p,p')$ | $(1,2)$ | $(1,3)$ | $(1,4)$ | $(2,3)$ | $(2,4)$ | $(3,4)$ |

Chaque nouvelle matrice est de la forme $iA_pA_{p'}$, exactement celle de Q5. **Les dix matrices ont pour carré $I$ et sont de trace nulle. Leurs valeurs propres sont $1$ et $-1$, chacune de multiplicité deux.**

### Q11

**II.1.b — Traiter les quatre produits de trois générateurs.**

> [!INDICATION]
> Pour calculer le carré d'un produit de trois générateurs, faire remonter le premier facteur de la seconde copie jusqu'à son homologue. Compter les signes, puis recommencer avec le facteur suivant.

> [!INDICATION]
> Pour obtenir l'anticommutation, chercher un générateur qui change de signe au passage de chacun des trois facteurs.

#### Solution

Écrivons $A_s=iA_pA_{p'}A_{p''}$. En développant le carré, le second $A_p$ franchit deux facteurs, puis le second $A_{p'}$ en franchit un. Les facteurs identiques se simplifient par paires. On obtient

$$
\begin{aligned}
A_s^2&=i^2(-1)^{2+1}A_p^2A_{p'}^2A_{p''}^2\\
&=I.
\end{aligned}
$$

Le générateur dont l'indice manque au triplet franchit trois facteurs distincts. Le choix de $q$ se lit donc directement dans ce tableau.

| $s$ | Triplet ordonné | $q$ |
|---|---|---|
| $11$ | $(2,3,4)$ | $1$ |
| $12$ | $(1,3,4)$ | $2$ |
| $13$ | $(1,2,4)$ | $3$ |
| $14$ | $(1,2,3)$ | $4$ |

Avec **$q=s-10$**, on a $A_qA_s=-A_sA_q$. Le couple satisfait les hypothèses de I.2. D'où, pour chacun des quatre produits normalisés, **une trace nulle et deux valeurs propres doubles, $1$ et $-1$**.

### Q12

**II.1.c — Étudier le produit des quatre générateurs.**

> [!INDICATION]
> Reprendre le décompte des échanges de Q11. Cette fois, pour comparer les deux ordres du produit avec $A_p$, compter les générateurs distincts de $A_p$.

#### Solution

Le produit $A_{15}=A_1A_2A_3A_4$ ne comporte aucun facteur scalaire supplémentaire. Pour calculer son carré, on effectue successivement trois, deux, puis un échange.

$$
\begin{aligned}
A_{15}^2&=(-1)^{3+2+1}A_1^2A_2^2A_3^2A_4^2\\
&=I.
\end{aligned}
$$

Lorsqu'on déplace $A_p$ à travers le produit, la rencontre avec lui-même ne crée aucun signe. Les trois autres rencontres en créent chacune un, ce qui donne

$$
\boxed{A_pA_{15}=-A_{15}A_p}.
$$

Il suffit d'appliquer Q3 et Q4 à l'un de ces couples. **La trace de $A_{15}$ est nulle et ses valeurs propres sont $1$ et $-1$, toutes deux doubles.**

> [!METHODE]
> Pour un produit ordonné de $d$ générateurs distincts, le calcul du carré fait intervenir $d(d-1)/2$ échanges. C'est ce qui explique la présence du facteur $i$ pour les produits de deux et trois générateurs. Garder aussi en mémoire que $A_{15}$ anticommute avec les quatre générateurs à la fois.

### Q13

**II.2.a — Calculer la trace de $A_jA_k$ pour les indices de $1$ à $15$.**

> [!INDICATION]
> À chaque produit, associer l'ensemble des indices des générateurs qui y figurent. Que deviennent les indices présents dans les deux produits ?

> [!INDICATION]
> Distinguer le cas où tous les facteurs se simplifient. Dans les autres cas, a-t-on besoin de connaître le signe du produit pour en calculer la trace ?

#### Solution

Notons $S_j$ la partie de $\{1,2,3,4\}$ associée à $A_j$. Les quinze matrices correspondent chacune à une partie non vide différente. En rangeant les générateurs de $A_jA_k$ dans l'ordre croissant, on ne modifie le produit qu'à un signe près. Chaque indice commun fournit ensuite le facteur $A_p^2$, que l'on supprime.

Il reste la **différence symétrique** des deux parties, définie par

$$
S_j\mathbin{\triangle}S_k=(S_j\setminus S_k)\cup(S_k\setminus S_j).
$$

Par exemple, $S_5=\{1,2\}$ et $S_8=\{2,3\}$. Seul l'indice deux disparaît dans le produit.

$$
\begin{aligned}
A_5A_8&=(iA_1A_2)(iA_2A_3)\\
&=-A_1A_3\\
&=iA_6.
\end{aligned}
$$

Si $j\ne k$, la partie restante est non vide. Le produit est alors un multiple d'une des quinze matrices, toutes de trace nulle. Si $j=k$, le produit est exactement $I$, dont la trace vaut quatre. En notant $\delta_{jk}$ le symbole de Kronecker, qui vaut un en cas d'égalité des indices et zéro sinon, on conclut que

$$
\boxed{\operatorname{Tr}(A_jA_k)=4\delta_{jk}}.
$$

### Q14

**II.2.b — Prouver que l'adjonction de l'identité fournit une base.**

> [!INDICATION]
> Poser $A_0=I$ et vérifier que la formule de Q13 s'étend à l'indice zéro. Comment retrouver un coefficient particulier dans une combinaison linéaire des seize matrices ?

#### Solution

Associons la partie vide à $A_0=I$. Le produit de $A_0$ avec chacun des quinze autres éléments a une trace nulle, et $\operatorname{Tr}(A_0^2)=4$. Q13 s'étend donc aux seize indices.

Considérons une combinaison $X=\sum_j c_jA_j$, où la somme porte sur les seize indices. Pour un indice fixé $k$, la linéarité de la trace donne

$$
\begin{aligned}
\operatorname{Tr}(A_kX)&=\sum_j c_j\operatorname{Tr}(A_kA_j)\\
&=4c_k.
\end{aligned}
$$

Si $X$ est nulle, chaque coefficient est nul. La famille est libre et compte seize éléments. **C'est une base de $\mathcal A$**. On connaît même la formule donnant les coordonnées dans cette base,

$$
\boxed{c_k=\tfrac14\operatorname{Tr}(A_kX)}.
$$

> [!PIEGE]
> L'application $(U,V)\mapsto\operatorname{Tr}(UV)$ est bilinéaire sur $\mathbb C$. Aucune positivité n'intervient dans cette preuve. Le calcul qui isole $c_k$ suffit à établir la liberté.

### Q15

**II.2.c — Déterminer les matrices commutant avec les quatre générateurs.**

> [!INDICATION]
> Si une matrice commute avec deux matrices, elle commute aussi avec leur produit. Utiliser la base de Q14 pour étendre cette observation.

> [!INDICATION]
> Tester d'abord la commutation avec les matrices élémentaires diagonales. Pour les autres matrices élémentaires, appliquer l'égalité au vecteur de base de même indice que la colonne non nulle.

#### Solution

Soit $D$ une matrice qui commute avec les quatre générateurs. On peut la faire passer à travers n'importe quel produit de ces générateurs. Elle commute donc avec chaque $A_j$ puis, par linéarité et Q14, avec toute matrice de $\mathcal A$.

Notons $e_r$ le $r$-ième vecteur de la base canonique. Comme $D$ commute avec $E_{rr}$, on a

$$
\begin{aligned}
De_r&=DE_{rr}e_r\\
&=E_{rr}De_r.
\end{aligned}
$$

Donc $De_r$ est de la forme $d_re_r$. Pour comparer les coefficients diagonaux ainsi obtenus, appliquons les deux produits avec $E_{rs}$ au vecteur $e_s$.

$$
\begin{aligned}
DE_{rs}e_s&=d_re_r,\\
E_{rs}De_s&=d_se_r.
\end{aligned}
$$

L'égalité donne $d_r=d_s$ pour tout couple. Les matrices scalaires commutent réciproquement avec toutes les matrices. **L'ensemble cherché est $\mathbb C I$.**

### Q16

**II.3 — Option P′. Vérifier les relations pour les quatre matrices $H_p$ données.**

> [!INDICATION]
> Séparer les deux premières lignes des deux dernières, et faire de même avec les colonnes. Comparer les blocs situés de part et d'autre de la diagonale.

> [!INDICATION]
> Appeler $D_2,D_3,D_4$ les blocs supérieurs droits des trois dernières matrices. Calculer $D_3D_2$ et comparer avec $D_4$ pour réutiliser Q5.

#### Solution

Les quatre matrices du sujet s'écrivent sous deux formes, l'une pour $H_1$, l'autre pour $p$ de $2$ à $4$ :

$$
\begin{aligned}
H_1&=\begin{pmatrix}I_2&0\\0&-I_2\end{pmatrix},\\
H_p&=\begin{pmatrix}0&D_p\\D_p&0\end{pmatrix}.
\end{aligned}
$$

On lit dans les deux blocs hors diagonale de chaque $H_p$ les matrices suivantes.

$$
\begin{aligned}
D_2&=\begin{pmatrix}0&1\\1&0\end{pmatrix},\\
D_3&=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\\
D_4&=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\end{aligned}
$$

**Calcul en taille deux.** Le bloc $D_2$ échange les deux coordonnées et $D_3$ change le signe de la seconde. Leurs carrés valent donc $I_2$. En composant ces opérations dans les deux ordres,

$$
\begin{aligned}
D_3D_2&=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\\
D_2D_3&=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\end{aligned}
$$

Ces produits sont opposés et $D_4=iD_3D_2$. D'après le calcul de Q5, le carré de $D_4$ est $I_2$ et ce bloc anticommute avec chacun des deux premiers.

**Retour en taille quatre.** On lit immédiatement $H_1^2=I$. La multiplication par $H_1$ à gauche change le signe des deux dernières lignes. À droite, elle change le signe des deux dernières colonnes. Ainsi

$$
\begin{aligned}
H_1H_p&=\begin{pmatrix}0&D_p\\-D_p&0\end{pmatrix},\\
H_pH_1&=\begin{pmatrix}0&-D_p\\D_p&0\end{pmatrix}.
\end{aligned}
$$

Pour $p,q\in\{2,3,4\}$, le produit par blocs donne

$$
H_pH_q=\begin{pmatrix}D_pD_q&0\\0&D_pD_q\end{pmatrix}.
$$

Si les deux indices sont égaux, les deux blocs diagonaux sont $I_2$. S'ils sont distincts, échanger les indices change le signe des deux blocs. **Les quatre carrés valent $I$ et les six couples vérifient l'anticommutation.**

> [!METHODE]
> Une vérification par blocs peut servir à plusieurs produits à la fois. Ici, la même formule fournit les trois derniers carrés et règle les trois couples ne faisant pas intervenir $H_1$.

## Partie III — Similitude simultanée

L'objectif est de trouver une même matrice inversible $M$ pour relier deux quadruplets. **Rappel de cours.** Lorsque $M$ est inversible, écrire $B_h=M^{-1}A_hM$ revient à écrire $A_hM=MB_h$. Cette seconde équation est linéaire en $M$ et garde un sens avant même que l'inversibilité soit établie.

### Q17

**III.1.a — Étudier l'effet d'un changement de base commun.**

> [!INDICATION]
> Développer le produit de deux matrices transformées. Observer les deux facteurs du milieu.

#### Solution

Soit $L$ inversible. Pour $A'_p=L^{-1}A_pL$, on a

$$
\begin{aligned}
A'_pA'_q&=(L^{-1}A_pL)(L^{-1}A_qL)\\
&=L^{-1}A_pA_qL.
\end{aligned}
$$

En prenant $q=p$, on trouve $(A'_p)^2=I$. Pour deux indices distincts, on obtient

$$
\begin{aligned}
A'_pA'_q+A'_qA'_p&=L^{-1}(A_pA_q+A_qA_p)L\\
&=0.
\end{aligned}
$$

**Les quatre matrices transformées satisfont aux hypothèses de II.1.**

### Q18

**III.1.b — Changer simultanément le signe des quatre générateurs.**

> [!INDICATION]
> Multiplier l'égalité souhaitée à gauche par $L$. Chercher parmi les produits de II.1 une matrice qui vérifie cette relation pour chaque générateur.

#### Solution

L'égalité souhaitée équivaut à $A_pL=-LA_p$ pour chaque $p$. La matrice $A_{15}$ de Q12 a cette propriété et son carré est $I$. Donc **on peut choisir $L=A_{15}$**.

On peut préciser la réponse. Si $L$ convient, en faisant passer $A_p$ à travers les deux facteurs de $LA_{15}$, on obtient

$$
\begin{aligned}
A_pLA_{15}&=-LA_pA_{15}\\
&=LA_{15}A_p.
\end{aligned}
$$

Q15 impose que $LA_{15}$ soit scalaire. En multipliant à droite par $A_{15}$, on trouve que $L$ est un multiple non nul de $A_{15}$. Réciproquement, multiplier une matrice de passage par un scalaire non nul ne change pas la conjugaison.

### Q19

**III.2.a — Comparer les coefficients de multiplication des deux bases.**

> [!INDICATION]
> Reprendre les parties $S_j$ de Q13 et associer la partie vide à l'indice zéro. Pour ranger un produit, quelles données sont nécessaires en dehors des indices ?

> [!INDICATION]
> Pour le produit des deux coefficients dans les ordres opposés, regrouper les quatre facteurs de $(A_hA_k)(A_kA_h)$ de deux façons.

#### Solution

Soit $B_1,\ldots,B_4$ un second quadruplet de matrices de carré $I$ qui anticommutent deux à deux. On forme les $B_j$ avec les mêmes conventions que les $A_j$ et on pose $B_0=I$. Dans la suite de III, les indices $h,k$ vont de $0$ à $15$. À chacun des seize indices correspond une partie de $\{1,2,3,4\}$. Notons $\ell(h,k)$ l'indice associé à $S_h\mathbin{\triangle}S_k$.

Pour réduire un produit, on conserve les facteurs $i$ figurant dans les deux matrices de départ, on compte les échanges et on supprime les carrés. Enfin on divise par le facteur scalaire inclus dans la définition de la matrice d'arrivée. Ces opérations dépendent uniquement des indices. Pour $\ell=\ell(h,k)$, on a donc

$$
\begin{aligned}
A_hA_k&=\lambda_{h,k}A_\ell,\\
B_hB_k&=\lambda'_{h,k}B_\ell.
\end{aligned}
$$

Les coefficients vérifient

$$
\boxed{\lambda'_{h,k}=\lambda_{h,k}}.
$$

La différence symétrique est inchangée quand on échange $h$ et $k$. Les produits dans les deux ordres portent donc sur la même matrice $A_\ell$. En utilisant les carrés calculés en II,

$$
\begin{aligned}
I&=A_hA_k^2A_h\\
&=(A_hA_k)(A_kA_h)\\
&=\lambda_{h,k}\lambda_{k,h}A_\ell^2\\
&=\lambda_{h,k}\lambda_{k,h}I.
\end{aligned}
$$

On en tire

$$
\boxed{\lambda_{h,k}\lambda_{k,h}=1}.
$$

> [!PIEGE]
> L'ordre inverse est essentiel. Dans l'exemple de Q13, $A_5A_8=iA_6$, tandis que $A_8A_5=-iA_6$. Le produit des deux coefficients vaut bien un, alors que le carré du premier coefficient, $i$, vaut $-1$.

### Q20

**III.2.b — Option P′. Établir l'identité demandée pour la somme $M$.**

> [!INDICATION]
> Dans $A_hMB_h$, regrouper les deux facteurs situés à gauche de $X$, puis les deux facteurs situés à droite. Repérer l'ordre des indices de chaque côté.

> [!INDICATION]
> Pour changer l'indice de sommation, examiner l'effet de deux différences symétriques successives avec la même partie $S_h$.

#### Solution

Pour une matrice $X$ quelconque, le sujet propose de sommer sur les seize indices de la base. Posons

$$
M(X)=\sum_k A_kXB_k.
$$

Fixons $h$. À gauche de $X$, on rencontre $A_hA_k$. À droite, le produit est $B_kB_h$. Posons $\ell=\ell(h,k)$ pour le terme d'indice $k$. Par Q19,

$$
\begin{aligned}
A_h(A_kXB_k)B_h&=(A_hA_k)X(B_kB_h)\\
&=\lambda_{h,k}\lambda_{k,h}A_\ell XB_\ell\\
&=A_\ell XB_\ell.
\end{aligned}
$$

Il reste à prouver que chaque terme de la somme initiale apparaît une fois. Prendre la différence symétrique avec $S_h$ revient à changer l'appartenance de chaque élément de $S_h$ à la partie considérée. Répéter l'opération rétablit la partie de départ. On a donc $\ell(h,\ell(h,k))=k$, ce qui prouve que le changement d'indice est bijectif.

En sommant et en notant $M=M(X)$, on trouve pour tout $h$

$$
\boxed{A_hMB_h=M}.
$$

En multipliant à droite par $B_h$, on obtient aussi $A_hM=MB_h$. Il reste à choisir $X$ de façon que $M$ soit inversible.

### Q21

**III.2.c — Option P′. Obtenir une somme non nulle avec une matrice élémentaire.**

> [!INDICATION]
> Dans $M(E_{rs})$, regarder précisément l'entrée située à la ligne $r$ et à la colonne $s$. Écrire cette entrée au moyen de coefficients de $A_k$ et de $B_k$.

> [!INDICATION]
> Garder $r$ fixé et sommer les nombres ainsi obtenus sur $s$. Quelles traces déjà calculées reconnaît-on ?

#### Solution

Considérons le produit $UE_{rs}V$. Le facteur central sélectionne la colonne $r$ du premier facteur et la ligne $s$ du dernier. Plus précisément,

$$
(UE_{rs}V)_{ab}=U_{ar}V_{sb}.
$$

En prenant $a=r$ et $b=s$, les deux coefficients du membre de droite sont diagonaux. On en déduit

$$
\bigl(M(E_{rs})\bigr)_{rs}=\sum_k (A_k)_{rr}(B_k)_{ss}.
$$

Fixons la ligne $r$ et faisons varier $s$ sur les quatre colonnes. On additionne ainsi quatre nombres, chacun extrait d'une matrice différente.

$$
\begin{aligned}
\sum_s\bigl(M(E_{rs})\bigr)_{rs}&=\sum_k(A_k)_{rr}\sum_s(B_k)_{ss}\\
&=\sum_k(A_k)_{rr}\operatorname{Tr}(B_k)\\
&=(A_0)_{rr}\operatorname{Tr}(B_0)\\
&=4.
\end{aligned}
$$

En effet, Q10 à Q12 s'appliquent aussi aux $B_k$ et seul $B_0=I$ a une trace non nulle. Pour au moins un choix de $s$, le coefficient considéré est non nul. **Il existe donc une matrice élémentaire $X$ telle que $M(X)\ne 0$.**

> [!METHODE]
> Une somme non nulle suffit pour prouver que l'un de ses termes est non nul. Le choix des termes est guidé ici par la trace des $B_k$. On peut même se limiter aux quatre matrices élémentaires de la première ligne.

### Q22

**III.2.d — Option P′. Étudier $MN$ et obtenir la similitude simultanée.**

> [!INDICATION]
> Échanger les rôles des deux familles dans Q20. Suivre un facteur $A_h$ lorsqu'il passe à travers $M$ puis à travers $N$. Revenir ensuite à Q15.

> [!INDICATION]
> Développer seulement $N$ dans la trace de $MN$. Faire passer le dernier facteur de chaque terme en première position.

> [!INDICATION]
> Choisir d'abord $X$ à l'aide de Q21, puis $Y$ à l'aide de I.1.b. Quelle information la trace donne-t-elle sur l'inversibilité d'une matrice scalaire ?

#### Solution

**Commutation.** Pour $Y\in\mathcal A$, posons

$$
N=\sum_k B_kYA_k.
$$

L'échange des deux familles dans Q20 donne $B_hN=NA_h$. En utilisant aussi l'identité vérifiée par $M$,

$$
\begin{aligned}
A_hMN&=MB_hN\\
&=MNA_h.
\end{aligned}
$$

Le produit commute avec tous les $A_h$, en particulier avec les quatre générateurs. Par Q15, il existe donc un complexe $c$ tel que $MN=cI$.

**Calcul du scalaire.** La cyclicité place les trois facteurs de Q20 côte à côte dans chaque trace. On obtient

$$
\begin{aligned}
\operatorname{Tr}(MN)&=\sum_k\operatorname{Tr}(MB_kYA_k)\\
&=\sum_k\operatorname{Tr}(A_kMB_kY)\\
&=\sum_k\operatorname{Tr}(MY)\\
&=16\operatorname{Tr}(MY).
\end{aligned}
$$

Les seize termes expliquent le facteur $16$. Comme $\operatorname{Tr}(cI)=4c$, on obtient finalement

$$
\boxed{MN=4\operatorname{Tr}(MY)I}.
$$

**Choix des matrices.** Q21 fournit $X=E_{rs}$ tel que le coefficient $M_{rs}$ soit non nul. Avec $Y=E_{sr}$, le calcul de Q2 donne $\operatorname{Tr}(MY)=M_{rs}$. Ainsi $MN$ est un multiple non nul de l'identité. La multiplicativité du déterminant entraîne l'inversibilité de $M$, et l'on connaît même son inverse,

$$
M^{-1}=\frac{N}{4\operatorname{Tr}(MY)}.
$$

Il suffit alors de multiplier $A_hM=MB_h$ à gauche par $M^{-1}$. Pour chacun des indices de $0$ à $15$, avec **la même matrice $M$**, il vient

$$
\boxed{B_h=M^{-1}A_hM}.
$$

> [!PIEGE]
> Une trace non nulle ne garantit en général aucune inversibilité. Par exemple, $E_{11}$ a pour trace un et pour rang un. Ici, la preuve que $MN$ est scalaire permet de conclure à partir de sa trace.

## Partie IV — Changements orthogonaux et équations aux dérivées partielles

Dans cette partie, les indices spatiaux $p,q,r,s$ vont de $1$ à $4$. La variable $x_0$ reste à part. Il faut d'abord comprendre comment les matrices se transforment, puis suivre le même changement de variables dans les dérivées.

**Rappel de cours.** Une matrice réelle orthogonale $T$ a pour inverse sa transposée. Ses lignes, tout comme ses colonnes, forment une base orthonormée. Le produit scalaire de deux lignes d'indices $p$ et $q$ vaut donc $\delta_{pq}$.

### Q23

**IV.1.a — Calculer les carrés et les produits symétrisés des $C_p$.**

> [!INDICATION]
> Réunir les deux hypothèses sur les générateurs dans une seule formule pour $A_rA_s+A_sA_r$, valable aussi pour $r=s$.

> [!INDICATION]
> Développer $C_pC_q+C_qC_p$. Dans les deux produits, réserver l'indice $r$ au développement de $C_p$ et l'indice $s$ à l'autre facteur.

#### Solution

Si $r=s$, le produit symétrisé vaut $2I$. Pour deux indices distincts, il est nul. On peut donc écrire

$$
A_rA_s+A_sA_r=2\delta_{rs}I.
$$

La définition $C_p=\sum_r t_{p,r}A_r$ utilise la ligne $p$ de $T$. Les coefficients $t_{p,r}$ sont scalaires, on peut ainsi les regrouper dans les deux produits.

$$
\begin{aligned}
C_pC_q+C_qC_p&=\sum_{r,s}t_{p,r}t_{q,s}(A_rA_s+A_sA_r)\\
&=2\sum_{r,s}t_{p,r}t_{q,s}\delta_{rs}I\\
&=2\left(\sum_r t_{p,r}t_{q,r}\right)I\\
&=2\delta_{pq}I.
\end{aligned}
$$

Pour $p=q$, le premier membre vaut $2C_p^2$. En divisant par deux, on trouve

$$
\boxed{C_p^2=I}.
$$

Pour $p\ne q$, il vient directement

$$
\boxed{C_pC_q+C_qC_p=0}.
$$

### Q24

**IV.1.b — Obtenir une matrice de passage $R$.**

> [!INDICATION]
> Dans la conclusion de III.2.d, quelle famille peut jouer le rôle des quatre $B_p$ ?

#### Solution

Q23 établit les deux conditions de II.1 pour le quadruplet $(C_1,C_2,C_3,C_4)$. On peut donc lui appliquer Q22 avec le quadruplet initial. On en déduit l'existence d'une matrice inversible $R$ telle que, pour chaque indice spatial,

$$
\boxed{C_p=R^{-1}A_pR}.
$$

> [!PIEGE]
> La diagonalisation séparée de chaque matrice pourrait faire intervenir quatre matrices de passage différentes. Pour transformer l'équation de la dernière question, il faut pouvoir utiliser le même $R$ dans les quatre termes.

### Q25

**IV.2 — Montrer que toute solution de $E_2$ est solution de $E_1$.**

> [!INDICATION]
> Regrouper les dérivées spatiales de $E_2$ dans un opérateur $D$. Dériver l'équation par rapport à $x_0$ et réutiliser l'équation de départ.

> [!INDICATION]
> Dans le développement du carré de $D$, associer les couples $(p,q)$ et $(q,p)$. Qu'est-ce qui autorise à inverser l'ordre des dérivations ?

#### Solution

Notons $\partial_p$ la dérivation par rapport à $x_p$. Pour une fonction matricielle $F$, définissons

$$
DF=\sum_p A_p\partial_pF.
$$

Les matrices multiplient les dérivées à gauche. L'équation $E_2$ s'écrit $D\Phi=\partial_0\Phi$.

**Rappel de cours.** Le théorème de Schwarz permet de permuter les dérivées partielles secondes d'une fonction de classe $\mathcal C^2$. Il s'applique ici à chaque coefficient de $\Phi$, puisque la solution est de classe $\mathcal C^\infty$ sur l'ouvert $\Omega$.

Comme les $A_p$ sont constantes, $\partial_0$ commute avec $D$. En dérivant l'équation de départ, on obtient

$$
\begin{aligned}
\partial_0^2\Phi&=\partial_0(D\Phi)\\
&=D(\partial_0\Phi)\\
&=D^2\Phi.
\end{aligned}
$$

On peut donc regrouper les termes mixtes par paires $\{p,q\}$ d'indices distincts. Chaque paire est comptée une seule fois. On permute les dérivées en conservant l'ordre des facteurs matriciels.

$$
\begin{aligned}
D^2\Phi&=\sum_{p,q}A_pA_q\partial_p\partial_q\Phi\\
&=\sum_p A_p^2\partial_p^2\Phi+\sum_{\{p,q\}}(A_pA_q+A_qA_p)\partial_p\partial_q\Phi\\
&=\sum_p\partial_p^2\Phi.
\end{aligned}
$$

Les termes mixtes se sont annulés par anticommutation. On retrouve **l'équation $E_1$ sur $\Omega$**,

$$
\boxed{\sum_p\partial_p^2\Phi=\partial_0^2\Phi}.
$$

### Q26

**IV.3 — Vérifier que $\Psi=R^{-1}(\Phi\circ\Theta)$ satisfait encore $E_2$.**

> [!INDICATION]
> Poser $y=\Theta(x)$ et écrire chaque coordonnée $y_q$ avant de dériver. Séparer la coordonnée $0$ des quatre autres.

> [!INDICATION]
> Dans la somme des dérivées spatiales de $\Psi$, regrouper tous les termes portant sur une même dérivée $(\partial_q\Phi)(y)$. Reconnaître la définition de IV.1.

> [!INDICATION]
> Transformer l'égalité de Q24 pour exprimer le produit de $C_q$ par $R^{-1}$ à droite. Appliquer alors l'équation satisfaite par $\Phi$.

#### Solution

Le domaine naturel de la composée est $\Theta^{-1}(\Omega)$, ouvert car $\Theta$ est linéaire continue. La composition par une application linéaire puis la multiplication par une matrice constante préservent la régularité. Ainsi $\Psi$ est de classe $\mathcal C^\infty$ sur cet ouvert.

**Dériver la composée.** Pour $x$ dans cet ouvert, posons $y=\Theta(x)$. Par définition,

$$
\begin{aligned}
y_0&=x_0,\\
y_q&=\sum_p t_{q,p}x_p.
\end{aligned}
$$

Dans la seconde ligne, la dérivée de $y_q$ par rapport à $x_p$ est le coefficient $t_{q,p}$. La règle de la chaîne donne donc

$$
\begin{aligned}
\partial_p\Psi(x)&=R^{-1}\sum_q t_{q,p}(\partial_q\Phi)(y),\\
\partial_0\Psi(x)&=R^{-1}(\partial_0\Phi)(y).
\end{aligned}
$$

**Regrouper par dérivée de $\Phi$.** On peut déplacer les scalaires $t_{q,p}$ à travers les matrices. Le facteur $R^{-1}$ reste à droite de chaque $A_p$.

$$
\begin{aligned}
\sum_p A_p\partial_p\Psi(x)&=\sum_{p,q} t_{q,p}A_pR^{-1}(\partial_q\Phi)(y)\\
&=\sum_q\left(\sum_p t_{q,p}A_p\right)R^{-1}(\partial_q\Phi)(y)\\
&=\sum_q C_qR^{-1}(\partial_q\Phi)(y).
\end{aligned}
$$

**Revenir à l'équation initiale.** Multiplier à droite l'égalité de Q24 par $R^{-1}$ donne $C_qR^{-1}=R^{-1}A_q$. Tous les termes ont désormais un facteur commun à gauche. Puisque $y\in\Omega$, on peut employer $E_2$ en ce point.

$$
\begin{aligned}
\sum_p A_p\partial_p\Psi(x)&=R^{-1}\sum_q A_q(\partial_q\Phi)(y)\\
&=R^{-1}(\partial_0\Phi)(y)\\
&=\partial_0\Psi(x).
\end{aligned}
$$

**La fonction $\Psi$ est solution de $E_2$ sur $\Theta^{-1}(\Omega)$.**

> [!METHODE]
> Pour vérifier les indices, suivre un seul terme, par exemple la dérivée de $\Phi$ par rapport à sa première variable spatiale. Son coefficient avant $R^{-1}$ est la somme des $t_{1,p}A_p$ sur $p$. On retrouve bien la première ligne de $T$ et donc $C_1$.

## Bilan

**La trace a trois emplois différents.** En Q2, elle extrait un coefficient dans la base canonique des matrices. En Q14, elle fait de même dans la base des produits normalisés, avec un facteur $1/4$. En Q22, elle détermine la valeur d'une matrice dont on sait déjà qu'elle est scalaire.

**Pour refaire la construction de III**, écrire d'abord l'égalité linéaire $A_hM=MB_h$. Vérifier ensuite que la somme proposée la satisfait, choisir une entrée non nulle grâce à Q21, puis construire le produit $MN$. Ces étapes expliquent pourquoi une seule matrice de passage fonctionne pour toute la famille.

**Pour reprendre la partie IV**, comparer les deux développements de Q23 et Q25. Dans le premier, on regroupe des produits de coefficients réels. Dans le second, on regroupe des dérivées mixtes grâce au théorème de Schwarz. Dans les deux cas, les mêmes relations entre matrices éliminent les termes d'indices distincts. La dernière question demande en plus de maîtriser la règle de la chaîne et l'ordre des multiplications matricielles.
