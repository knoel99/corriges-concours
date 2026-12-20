# X-ENS M prime — Deuxième composition de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/767d99d88f269b0e9b1fc7fd8dbc5b2c9181fe32#diff-16ce541dcca14968acc800a3a9348cc6c349dc42b70229d9230ef9c4e77a8dbe) |

## Présentation du sujet

Comment deux matrices qui anticommutent agissent-elles sur leurs espaces propres respectifs ? Cette première question de géométrie linéaire conduit à un problème de changement de base. Étant donnés deux quadruplets d’involutions qui anticommutent deux à deux, on cherche **un seul changement de base qui transforme le premier quadruplet en le second**. La dernière partie montre pourquoi cette simultanéité est utile pour un système d’équations aux dérivées partielles.

On travaille dans $\mathcal A=\mathcal M_4(\mathbb C)$. On note $I$ l’identité d’ordre 4 et $\mathrm{Tr}$ la trace des matrices. Les 33 repères suivent le parcours M′ du sujet de quatre heures. Pour II.3, utiliser les blocs du feuillet 3. À partir de III.2.b, suivre les questions sur $\rho,\sigma,\tau$ jusqu’à la fin de III. La partie IV est commune aux deux options.

| Partie | Questions | Travail à mener | Temps indicatif |
|---|---|---|---|
| I | Q1 à Q9 | Trace, diagonalisation et symétries | 30 min |
| II | Q10 à Q16 | Produits de générateurs et base de matrices | 45 min |
| III | Q17 à Q29 | Endomorphismes de l’algèbre, similitude et adjonction | 1 h 50 |
| IV | Q30 à Q33 | Orthogonalité, dérivées mixtes et composition | 40 min |

Ce découpage laisse quinze minutes de relecture. La partie III est la plus longue. En cas de blocage sur la trace de l’endomorphisme en Q24, admettre provisoirement son rang pour avancer. Les calculs de Q30 et Q32 se traitent directement avec les hypothèses de II.1.

## Partie I — Deux involutions qui anticommutent

La trace permet d’abord d’étudier séparément les deux matrices. L’anticommutation permet ensuite de comprendre la position relative de leurs espaces propres.

**Rappel de cours.** Une involution $u$ vérifie $u^2=\mathrm{Id}$. Un endomorphisme annulé par un polynôme scindé à racines simples est diagonalisable. Les valeurs propres figurent parmi les racines de ce polynôme. La trace est la somme des valeurs propres comptées avec leurs multiplicités.

### Q1

**I.1.a — Trace d’un produit**

> [!INDICATION]
> Écrire le coefficient diagonal d’indice $r$ d’un produit. Que devient la somme en permutant les deux indices de sommation ?

#### Solution

Soient $A=(a_{rs})$ et $B=(b_{rs})$. Pour calculer le coefficient diagonal d’indice $r$ du produit, on multiplie la ligne correspondante de $A$ par la colonne de même indice de $B$. En sommant sur les quatre lignes, on obtient

$$
\begin{aligned}
\mathrm{Tr}(AB)&=\sum_{r,s}a_{rs}b_{sr}\\
&=\sum_{s,r}b_{sr}a_{rs}\\
&=\mathrm{Tr}(BA).
\end{aligned}
$$

La deuxième ligne utilise la commutativité du produit des nombres complexes et la possibilité d’intervertir deux sommes finies.

> [!METHODE]
> En groupant plusieurs facteurs en deux blocs, on peut déplacer le dernier facteur en tête sous la trace. Une permutation circulaire conserve l’ordre des autres facteurs. Une permutation arbitraire peut changer la trace.

### Q2

**I.1.b — Choix d’une matrice test**

> [!INDICATION]
> Dans la somme de Q1, isoler un seul terme non nul en choisissant judicieusement la position d’un 1 dans $B$.

#### Solution

Soit $a_{rs}\ne0$. Notons $E_{uv}$ la matrice dont tous les coefficients sont nuls sauf celui de ligne $u$ et de colonne $v$, qui vaut 1. Le coefficient qui multiplie $a_{rs}$ dans la trace de $AB$ est $b_{sr}$. Le choix **$B=E_{sr}$** convient donc, car

$$
\mathrm{Tr}(AE_{sr})=a_{rs}.
$$

On a prouvé que si $\mathrm{Tr}(AB)$ s’annule pour tout $B$, alors $A$ est nulle. On réutilisera ce résultat en Q23.

> [!PIEGE]
> Sur $\mathbb C$, prendre systématiquement $B=A$ peut échouer. Par exemple, $E_{12}$ est non nulle et son carré est nul.

### Q3

**I.2.a — Deux calculs de la même trace**

On suppose désormais $A^2=I$, $B^2=I$ et $AB=-BA$.

> [!INDICATION]
> Pour rapprocher les deux $B$ dans $\mathrm{Tr}(BAB)$, déplacer d’abord un facteur sous la trace, puis recommencer en utilisant une relation matricielle.

#### Solution

La cyclicité établie en Q1 permet d’amener le premier facteur à la fin. Il vient

$$
\begin{aligned}
\mathrm{Tr}(BAB)&=\mathrm{Tr}(AB^2)\\
&=\mathrm{Tr}(A).
\end{aligned}
$$

Or remplacer $BA$ par $-AB$ dans le produit lui-même donne

$$
\begin{aligned}
\mathrm{Tr}(BAB)&=-\mathrm{Tr}(AB^2)\\
&=-\mathrm{Tr}(A).
\end{aligned}
$$

La trace de $A$ est donc égale à son opposé. Les hypothèses restent vraies quand on échange $A$ et $B$. On conclut

$$
\begin{aligned}
\mathrm{Tr}(A)&=0,\\
\mathrm{Tr}(B)&=0.
\end{aligned}
$$

### Q4

**I.2.b — Diagonalisation et multiplicités**

> [!INDICATION]
> Chercher un polynôme annulateur de degré deux. Quelles informations la dimension et la trace donnent-elles ensuite sur les multiplicités ?

#### Solution

Le polynôme $X^2-1$ annule chacune des matrices. Ses racines $1$ et $-1$ sont distinctes, donc les deux matrices sont diagonalisables. Pour l’une ou l’autre, notons $n_+$ et $n_-$ les dimensions des espaces propres associés aux deux racines, en autorisant d’abord la valeur zéro.

La dimension de l’espace et le résultat de Q3 donnent

$$
\begin{aligned}
n_++n_-&=4,\\
n_+-n_-&=0.
\end{aligned}
$$

Ainsi **les deux valeurs propres $1$ et $-1$ sont présentes et ont chacune la multiplicité 2**. En particulier, le déterminant de chaque matrice vaut 1.

> [!PIEGE]
> Le seul polynôme annulateur laisse ouverte la possibilité d’une valeur propre unique. La matrice $I$ est elle aussi annulée par $X^2-1$. C’est la trace qui écarte ce cas ici.

### Q5

**I.2.c — Le produit $iAB$**

> [!INDICATION]
> Dans $ABAB$, rapprocher les deux $A$. Pour l’anticommutation, former les sommes des produits dans les deux ordres.

#### Solution

Posons $D=iAB$. Le facteur $i^2$ compense le signe introduit par l’échange des facteurs du milieu. On obtient

$$
\begin{aligned}
D^2&=-ABAB\\
&=A^2B^2\\
&=I.
\end{aligned}
$$

Pour les produits faisant intervenir $A$, on trouve $AD=iB$ et $DA=-iB$. De même, $BD=-iA$ et $DB=iA$. Donc **$D$ anticommute avec $A$ et avec $B$**.

Par Q1 puis par anticommutation,

$$
\begin{aligned}
\mathrm{Tr}(AB)&=\mathrm{Tr}(BA)\\
&=-\mathrm{Tr}(AB).
\end{aligned}
$$

On a donc **$\mathrm{Tr}(AB)=0$**. Le couple $(A,D)$ vérifie les hypothèses de Q4. Ainsi **$iAB$ est diagonalisable, de valeurs propres $1$ et $-1$ doubles**.

### Q6

**I.3.a — Dimensions des sous-espaces propres**

> [!INDICATION]
> Traduire « point invariant » par une équation vectorielle, puis utiliser les multiplicités de Q4.

#### Solution

Soit $u$ l’un des endomorphismes $\alpha,\beta$ représentés par $A,B$. Les vecteurs fixes forment $P_u$. L’autre espace propre maximal est celui des vecteurs changés en leurs opposés. Ainsi

$$
\begin{aligned}
P_u&=\ker(u-\mathrm{Id}),\\
\Pi_u&=\ker(u+\mathrm{Id}).
\end{aligned}
$$

La diagonalisation de Q4 montre que **les quatre sous-espaces sont des plans de dimension complexe 2**.

### Q7

**I.3.b — Interprétation géométrique**

> [!INDICATION]
> Décomposer un vecteur suivant les deux espaces propres d’un même endomorphisme et examiner l’effet de celui-ci sur chaque composante.

#### Solution

Pour chacun des deux endomorphismes, on a $\mathbb C^4=P_u\oplus\Pi_u$, car $1\neq-1$ donne $P_u\cap\Pi_u=\{0\}$ et $2+2=4$. Écrivons $z=x+y$ selon cette décomposition. Comme $u(x)=x$ et $u(y)=-y$, il vient

$$
u(z)=x-y.
$$

Le milieu de $z$ et $u(z)$ est le vecteur $x$ du plan fixe. La différence $z-u(z)$ appartient à $\Pi_u$. Ainsi **$\alpha$ est la symétrie par rapport à $P_\alpha$ parallèlement à $\Pi_\alpha$**. De même, **$\beta$ est la symétrie par rapport à $P_\beta$ parallèlement à $\Pi_\beta$**.

> [!METHODE]
> Pour toute involution, les deux composantes de $z$ s’obtiennent par la demi-somme et la demi-différence de $z$ et $u(z)$. La décomposition est algébrique. Aucune hypothèse d’orthogonalité n’est nécessaire.

### Q8

**I.3.c — Intersections deux à deux**

> [!INDICATION]
> Distinguer les intersections concernant un seul endomorphisme des intersections mixtes. Pour ces dernières, appliquer les deux compositions à un même vecteur.

#### Solution

Les deux espaces propres de $\alpha$ sont supplémentaires, de même que ceux de $\beta$. Cela règle deux des six intersections.

Pour traiter les quatre autres d’un coup, prenons $x$ vérifiant $\alpha x=\varepsilon x$ et $\beta x=\eta x$. Les deux signes $\varepsilon$ et $\eta$ appartiennent à $\{-1,1\}$. On obtient

$$
\begin{aligned}
(\alpha\beta+\beta\alpha)x&=\eta\alpha x+\varepsilon\beta x\\
&=2\varepsilon\eta x.
\end{aligned}
$$

Le membre de gauche est nul par anticommutation et le scalaire de droite est non nul. Par conséquent $x=0$. **Les six intersections sont réduites au vecteur nul.**

### Q9

**I.3.d — Images des plans de points fixes**

> [!INDICATION]
> Si $\beta x=x$, calculer $\beta(\alpha x)$ pour situer $\alpha x$. Comment transformer l’inclusion en égalité ?

#### Solution

Pour $x\in P_\beta$, on a

$$
\begin{aligned}
\beta(\alpha x)&=-\alpha(\beta x)\\
&=-\alpha x.
\end{aligned}
$$

On en déduit $\alpha(P_\beta)\subset\Pi_\beta$. L’endomorphisme $\alpha$ est inversible puisqu’il est sa propre réciproque. L’image du plan $P_\beta$ est donc de dimension 2, comme $\Pi_\beta$. L’inclusion est une égalité. En échangeant les rôles des deux endomorphismes, on obtient la seconde image.

$$
\begin{aligned}
\boxed{\alpha(P_\beta)=\Pi_\beta}\\
\boxed{\beta(P_\alpha)=\Pi_\alpha}
\end{aligned}
$$

## Partie II — Une base de l’algèbre des matrices

On part à présent de quatre matrices $A_1,\ldots,A_4$ de carré $I$ qui anticommutent deux à deux. Chaque produit ordonné de générateurs distincts sera repéré par la partie de $\{1,2,3,4\}$ qui donne ses indices.

**Rappel de cours.** Les matrices élémentaires $E_{rs}$ forment une base de $\mathcal M_4(\mathbb C)$, de dimension 16. Pour établir qu’une autre famille de même taille en est une base, il suffit de montrer qu’elle est libre.

### Q10

**II.1.a — Les quatre générateurs et les six produits de deux facteurs**

> [!INDICATION]
> Repérer quels résultats de la partie I concernent directement un générateur et lequel concerne un produit de deux générateurs.

#### Solution

Pour chaque $p$, choisissons un autre indice $p'$. On peut appliquer Q3 et Q4 à $A_p$ grâce au couple $(A_p,A_{p'})$. Quant aux $A_5,\ldots,A_{10}$, ils sont de la forme $iA_pA_{p'}$ pour les couples $12,13,14,23,24,34$, dans cet ordre. Ils relèvent de Q5.

Ainsi, pour tout $j$ de 1 à 10,

$$
\begin{aligned}
A_j^2&=I,\\
\mathrm{Tr}(A_j)&=0,\\
\operatorname{Sp}(A_j)&=\{-1,1\}.
\end{aligned}
$$

**Chaque valeur propre est double.** Dans chaque cas, la matrice considérée est diagonalisable.

### Q11

**II.1.b — Produits de trois facteurs**

> [!INDICATION]
> Pour le carré, compter les échanges qui permettent de rassembler deux à deux les facteurs identiques.

> [!INDICATION]
> Pour trouver un générateur qui anticommute avec le produit, distinguer les indices du triplet et celui qui manque.

#### Solution

Les matrices d’indices 11 à 14 sont $iA_pA_{p'}A_{p''}$ pour les triplets $234,134,124,123$. Posons $F=A_pA_{p'}A_{p''}$. Dans $F^2$, le second $A_p$ traverse deux facteurs pour rejoindre le premier. Une fois ces deux facteurs éliminés, le second $A_{p'}$ traverse encore un facteur. Il en résulte

$$
\begin{aligned}
F^2&=(-1)^{2+1}I\\
&=-I,\\
A_s^2&=i^2F^2\\
&=I.
\end{aligned}
$$

L’indice $q$ absent du triplet vaut successivement $1,2,3,4$. Le facteur $A_q$ change trois fois le signe en traversant le produit, d’où $A_qA_s=-A_sA_q$. Q3 et Q4 s’appliquent au couple $(A_q,A_s)$.

**Les matrices $A_{11},\ldots,A_{14}$ ont une trace nulle et deux valeurs propres doubles, $1$ et $-1$.**

### Q12

**II.1.c — Produit des quatre générateurs**

> [!INDICATION]
> Dans le carré, compter les échanges comme en Q11. Pour la trace, comparer le produit d’un générateur avec $A_{15}$ dans les deux ordres.

#### Solution

Dans le carré de $A_{15}=A_1A_2A_3A_4$, les regroupements successifs demandent trois, deux, puis un échange. Le nombre d’échanges est pair, donc $A_{15}^2=I$.

Pour déplacer $A_p$ de gauche à droite à travers $A_{15}$, le facteur identique n’introduit aucun signe et les trois autres en introduisent chacun un. Ainsi

$$
A_pA_{15}=-A_{15}A_p.
$$

N’importe lequel des quatre générateurs fournit donc avec $A_{15}$ un couple de la partie I. **La trace de $A_{15}$ est nulle et ses valeurs propres sont $1$ et $-1$, de multiplicité 2.**

> [!METHODE]
> Dans le carré d’un produit ordonné de $d$ générateurs distincts, il faut $(d-1)+(d-2)+\cdots+1$ échanges. Le signe obtenu explique le facteur $i$ pour les produits de longueur 2 ou 3 du sujet.

### Q13

**II.2.a — Trace des produits $A_jA_k$**

> [!INDICATION]
> Faire d’abord un essai avec deux produits qui ont un facteur en commun. Quels indices subsistent une fois les facteurs identiques rapprochés ?

> [!INDICATION]
> Pour une trace, est-il nécessaire de calculer le coefficient complexe qui apparaît devant un produit non vide ?

#### Solution

Posons dès à présent $A_0=I$ et notons $S_j$ l’ensemble des indices des générateurs qui composent $A_j$. Le facteur éventuel $i$ n’intervient pas dans $S_j$. En particulier, $S_0$ est vide. La liste de II.1 contient chaque partie non vide de $\{1,2,3,4\}$ exactement une fois.

Calculons par exemple le produit de deux matrices dont les ensembles d’indices ont un élément commun.

$$
\begin{aligned}
A_5A_8&=(iA_1A_2)(iA_2A_3)\\
&=-A_1A_3\\
&=iA_6.
\end{aligned}
$$

En général, les indices communs disparaissent par paires puisque chaque générateur est de carré $I$. On range les autres indices dans l’ordre croissant en ne modifiant que le signe. Les indices qui restent forment la différence symétrique

$$
S_j\mathbin{\triangle}S_k=(S_j\setminus S_k)\cup(S_k\setminus S_j).
$$

Si $j\ne k$, cette partie est non vide. Le produit est donc proportionnel à l’une des quinze matrices de trace nulle étudiées en Q10 à Q12. Si $j=k$, on a déjà établi que $A_j^2=I$, de trace 4. Y compris pour l’indice 0, la réponse est

$$
\boxed{\mathrm{Tr}(A_jA_k)=4\delta_{jk}.}
$$

Le symbole de Kronecker $\delta_{jk}$ vaut 1 pour des indices égaux et 0 sinon.

### Q14

**II.2.b — Liberté et dimension**

> [!INDICATION]
> Dans une relation linéaire entre les seize matrices, utiliser Q13 pour isoler le coefficient de la matrice de son choix.

#### Solution

Supposons $\sum_j x_jA_j=0$, où $j$ parcourt les entiers de 0 à 15. Fixons $k$, multiplions à gauche par $A_k$ et appliquons la trace. Sa linéarité donne

$$
\begin{aligned}
0&=\sum_j x_j\mathrm{Tr}(A_kA_j)\\
&=4x_k.
\end{aligned}
$$

Chaque coefficient est donc nul. Comme les seize matrices sont libres dans un espace de dimension 16, **$(A_0,\ldots,A_{15})$ est une base de $\mathcal A$.**

> [!METHODE]
> La forme linéaire $Z\mapsto\mathrm{Tr}(A_kZ)/4$ lit le coefficient d’indice $k$ dans cette base. Cette observation permettra de calculer une trace d’endomorphisme en Q24.

### Q15

**II.2.c — Matrices qui commutent avec les quatre générateurs**

> [!INDICATION]
> Si une matrice commute avec deux facteurs, que peut-on dire de leur produit ? Exploiter ensuite le résultat de Q14.

> [!INDICATION]
> Tester la commutation avec les matrices élémentaires, en commençant par les matrices diagonales $E_{rr}$.

#### Solution

Soit $Z$ une matrice qui commute avec $A_1,\ldots,A_4$. En passant $Z$ à travers chaque facteur, on voit qu’elle commute avec tous les $A_j$. Par linéarité et d’après Q14, elle commute avec toute matrice.

La matrice $ZE_{rr}$ ne conserve de $Z$ que la colonne $r$. Le produit $E_{rr}Z$ ne conserve que la ligne de même indice. Leur égalité pour chaque $r$ annule tous les coefficients hors diagonale de $Z$. Écrivons alors $z_r$ pour son coefficient diagonal de rang $r$. Il vient

$$
\begin{aligned}
ZE_{rs}&=z_r E_{rs},\\
E_{rs}Z&=z_s E_{rs}.
\end{aligned}
$$

Les $z_r$ sont donc tous égaux. Réciproquement, une matrice scalaire commute avec chaque générateur. **L’ensemble cherché est $\mathbb C I$.**

### Q16

**II.3 — Option M′, vérification du modèle par blocs**

> [!INDICATION]
> Commencer par les matrices d’ordre 2. Pour les produits dans l’ordre inverse, comment exploiter le fait que les blocs sont hermitiens ?

> [!INDICATION]
> Distinguer le produit par la matrice diagonale par blocs $H_1$ du produit de deux matrices dont la diagonale par blocs est nulle.

#### Solution

Les quatre blocs sont

$$
\begin{aligned}
m_1&=I_2,\\
m_2&=\begin{pmatrix}0&1\\1&0\end{pmatrix},\\
m_3&=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\\
m_4&=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\end{aligned}
$$

Leur carré vaut $I_2$. Pour $m_4$, les deux termes diagonaux du carré valent $i(-i)$, donc 1. Le calcul des produits donne

$$
\begin{aligned}
m_2m_3&=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\\
&=i m_4,\\
m_3m_4&=i m_2,\\
m_4m_2&=i m_3.
\end{aligned}
$$

**Rappel de cours.** L’adjointe $M^*$ est la transposée de la conjuguée de $M$. Elle vérifie $(MN)^*=N^*M^*$. Une matrice égale à son adjointe est dite hermitienne.

Les quatre $m_p$ sont hermitiennes. Prendre l’adjoint des trois égalités de produits renverse l’ordre des facteurs et remplace $i$ par $-i$. Ainsi $m_2,m_3,m_4$ anticommutent deux à deux.

Revenons aux matrices d’ordre 4. Pour $p$ parmi $2,3,4$, on dispose de

$$
\begin{aligned}
H_1&=\begin{pmatrix}I_2&0\\0&-I_2\end{pmatrix},\\
H_p&=\begin{pmatrix}0&m_p\\m_p&0\end{pmatrix}.
\end{aligned}
$$

Le carré de $H_1$ vaut $I$. Pour les trois autres matrices, les deux blocs diagonaux du carré valent $m_p^2$ et les blocs hors diagonale sont nuls. Elles sont donc aussi de carré $I$.

Enfin, pour $p,q$ pris dans $\{2,3,4\}$,

$$
\begin{aligned}
H_1H_p&=\begin{pmatrix}0&m_p\\-m_p&0\end{pmatrix}\\
&=-H_pH_1,\\
H_pH_q&=\begin{pmatrix}m_pm_q&0\\0&m_pm_q\end{pmatrix}.
\end{aligned}
$$

Pour $p\ne q$, le dernier produit change de signe quand on échange les indices. **Les quatre $H_p$ satisfont aux conditions de II.1.** Elles sont de plus hermitiennes, ce qui servira en Q29.

## Partie III — Similitude simultanée

Il s’agit de trouver une matrice inversible $P$ vérifiant quatre égalités de la forme $B_p=P^{-1}A_pP$. En écrivant ces égalités sous la forme $A_pP=PB_p$, on obtient des équations **linéaires en $P$**. Il restera à prouver que leur espace de solutions contient une matrice inversible.

Dans toute cette partie, $h,j,k$ varient de 0 à 15. Les indices $p,q$ des générateurs varient de 1 à 4.

### Q17

**III.1.a — Changement de base**

> [!INDICATION]
> Développer le produit de deux conjuguées par une même matrice $L$ et regarder les facteurs qui se simplifient au milieu.

#### Solution

Soit $L$ inversible. Posons $A'_p=L^{-1}A_pL$. Pour tous les indices,

$$
\begin{aligned}
A'_pA'_q&=L^{-1}A_pLL^{-1}A_qL\\
&=L^{-1}A_pA_qL.
\end{aligned}
$$

Pour $p=q$, le dernier produit vaut $I$. Pour $p\ne q$, l’échange des deux indices le transforme en son opposé. **La famille $(A'_p)$ satisfait donc à toutes les hypothèses de II.1.**

### Q18

**III.1.b — Changement simultané des quatre signes**

> [!INDICATION]
> Éliminer $L^{-1}$ dans la relation souhaitée. Rechercher dans la partie II une matrice ayant le même comportement vis-à-vis des quatre générateurs.

#### Solution

L’équation $L^{-1}A_pL=-A_p$ se réécrit $A_pL=-LA_p$. On cherche donc une matrice inversible qui anticommute avec les quatre générateurs. Q12 permet de prendre **$L=A_{15}$**, puisque cette matrice est de carré $I$ et possède précisément les quatre anticommutations voulues.

On peut même décrire tous les choix. Si $L$ convient,

$$
\begin{aligned}
A_pLA_{15}&=-LA_pA_{15}\\
&=LA_{15}A_p.
\end{aligned}
$$

Par Q15, le produit $LA_{15}$ est scalaire et, étant inversible, non nul. En multipliant à droite par $A_{15}$, on voit que **les solutions sont les multiples non nuls de $A_{15}$**. Chacun convient puisque le facteur scalaire disparaît dans la conjugaison.

### Q19

**III.2.a — Coefficients des produits dans les deux bases**

On se donne quatre autres matrices $B_1,\ldots,B_4$ de carré $I$ qui anticommutent deux à deux. On pose $B_0=I$. On forme les autres $B_k$ par les mêmes produits ordonnés, avec les mêmes facteurs $i$, que les $A_k$.

> [!INDICATION]
> Reprendre le rangement des facteurs de Q13. Quelles opérations dépendent des coefficients de la matrice elle-même ?

> [!INDICATION]
> Pour comparer les coefficients associés aux deux ordres, multiplier $A_hA_k$ par $A_kA_h$ et simplifier de deux façons.

#### Solution

Notons $h\star k$ l’indice de l’ensemble $S_h\mathbin{\triangle}S_k$. La réduction d’un produit de matrices de la base fournit

$$
\begin{aligned}
A_hA_k&=\lambda_{h,k}A_{h\star k},\\
B_hB_k&=\lambda'_{h,k}B_{h\star k}.
\end{aligned}
$$

Le coefficient se calcule à partir des facteurs $i$ initiaux, des signes des échanges et du facteur qui figure déjà dans la définition de la matrice d’arrivée. Les suppressions de carrés donnent toujours $I$. Tout ce calcul est identique pour les deux bases. Par conséquent,

$$
\boxed{\lambda'_{h,k}=\lambda_{h,k}.}
$$

La différence symétrique est commutative, si bien que les deux ordres conduisent au même indice. On a

$$
\begin{aligned}
I&=A_hA_kA_kA_h\\
&=\lambda_{h,k}\lambda_{k,h}A_{h\star k}^{\,2}\\
&=\lambda_{h,k}\lambda_{k,h}I.
\end{aligned}
$$

On conclut que **$\lambda_{h,k}\lambda_{k,h}=1$**.

> [!PIEGE]
> En Q13, on a trouvé $A_5A_8=iA_6$. Dans l’ordre inverse, $A_8A_5=-iA_6$. Le produit des deux coefficients vaut bien 1, alors que le carré du premier vaut $-1$.

### Q20

**III.2.b — Option M′, trois endomorphismes de l’algèbre**

On étudie les applications linéaires de $\mathcal A$ dans elle-même définies par

$$
\begin{aligned}
\rho(X)&=\sum_k A_kXA_k,\\
\sigma(X)&=\sum_k A_kXB_k,\\
\tau(X)&=\sum_k B_kXA_k.
\end{aligned}
$$

> [!INDICATION]
> Dans le développement de $A_h\sigma(X)B_h$, faire attention à l’ordre des indices de part et d’autre de $X$.

> [!INDICATION]
> Pour un ensemble fixé, que se passe-t-il si l’on prend deux fois de suite la différence symétrique avec cet ensemble ? Après le changement d’indice, sommer les identités obtenues sur $h$.

#### Solution

Fixons $h$. Prendre la différence symétrique avec $S_h$ change l’appartenance de chaque élément de $S_h$ et conserve celle des autres. Deux applications successives rétablissent l’ensemble initial. Ainsi $h\star(h\star k)=k$, et $k\mapsto h\star k$ permute les seize indices.

Le facteur de gauche est $A_hA_k$, celui de droite $B_kB_h$. D’après Q19,

$$
\begin{aligned}
A_h\sigma(X)B_h&=\sum_k (A_hA_k)X(B_kB_h)\\
&=\sum_k\lambda_{h,k}\lambda_{k,h}A_{h\star k}XB_{h\star k}\\
&=\sum_k A_{h\star k}XB_{h\star k}\\
&=\sigma(X).
\end{aligned}
$$

Le même calcul avec deux fois la famille $A$ donne l’identité pour $\rho$. L’échange des familles dans le calcul de $\sigma$ fournit celle de $\tau$. Au total,

$$
\begin{aligned}
A_h\rho(X)A_h&=\rho(X),\\
A_h\sigma(X)B_h&=\sigma(X),\\
B_h\tau(X)A_h&=\tau(X).
\end{aligned}
$$

Dans la deuxième ligne, la somme sur $h$ du premier membre est $\sigma(\sigma(X))$. Le second membre est indépendant de $h$, donc sa somme est $16\sigma(X)$. Les deux autres lignes s’utilisent de la même manière. Chaque endomorphisme $F$ parmi les trois vérifie $F^2=16F$. Un polynôme réel du second degré qui les annule tous est

$$
\boxed{P(X)=X(X-16).}
$$

> [!METHODE]
> **Rappel de cours.** Si $F^2=aF$ avec $a\ne0$, alors $F/a$ est un projecteur. Dans une base formée d’une base de son image puis d’une base de son noyau, ce projecteur agit par l’identité puis par zéro. Sa trace est donc son rang.

### Q21

**III.2.c — Commutation et produits de matrices images**

> [!INDICATION]
> Transformer les trois égalités de Q20 en déplaçant le dernier facteur. Suivre ensuite le passage de $A_h$ de gauche à droite à travers $\sigma(X)\tau(Y)$.

#### Solution

Chaque $A_h$ et chaque $B_h$ est son propre inverse. En multipliant à droite par le facteur approprié, on déduit de Q20

$$
\begin{aligned}
A_h\rho(X)&=\rho(X)A_h,\\
A_h\sigma(X)&=\sigma(X)B_h,\\
B_h\tau(Y)&=\tau(Y)A_h.
\end{aligned}
$$

Ainsi $\rho(X)$ commute déjà avec les quatre générateurs. Pour le produit, les deux dernières lignes donnent successivement

$$
\begin{aligned}
A_h\sigma(X)\tau(Y)&=\sigma(X)B_h\tau(Y)\\
&=\sigma(X)\tau(Y)A_h.
\end{aligned}
$$

D’après Q15, **$\rho(X)$ et $\sigma(X)\tau(Y)$ sont proportionnelles à $I$**. Elles commutent donc avec **toutes les matrices de $\mathcal A$**.

### Q22

**III.2.d — Description complète de $\rho$**

> [!INDICATION]
> Calculer la trace terme à terme par cyclicité. Pour retrouver la matrice à partir de sa trace, utiliser Q21 et la taille des matrices.

> [!INDICATION]
> Pour la matrice de l’endomorphisme, séparer la première colonne des quinze autres.

#### Solution

On calcule d’abord une trace dans $\mathcal M_4(\mathbb C)$. Pour chaque $k$, les deux $A_k$ se rejoignent sous la trace et leur produit vaut $I$. Ainsi

$$
\begin{aligned}
\mathrm{Tr}(\rho(X))&=\sum_k\mathrm{Tr}(XA_k^2)\\
&=16\,\mathrm{Tr}(X).
\end{aligned}
$$

Or $\rho(X)$ est une matrice scalaire par Q21. La trace de $cI$ est $4c$, d’où

$$
\boxed{\rho(X)=4\,\mathrm{Tr}(X)I.}
$$

Les matrices de trace nulle sont exactement celles que $\rho$ annule. L’image contient $I$ puisque $\rho(I)=16I$. Par ailleurs, les quinze autres matrices de la base ont une trace nulle. Par conséquent,

$$
\begin{aligned}
\operatorname{Im}\rho&=\mathbb C I,\\
\ker\rho&=\ker\mathrm{Tr}\\
&=\operatorname{Vect}(A_1,\ldots,A_{15}).
\end{aligned}
$$

Notons $0_{15}$ le bloc nul d’ordre 15. Dans la base ordonnée $(A_0,\ldots,A_{15})$, on lit directement la matrice de $\rho$.

$$
\boxed{\operatorname{Mat}_{(A_j)}(\rho)=\begin{pmatrix}16&0\\0&0_{15}\end{pmatrix}.}
$$

**Les valeurs propres sont 16, simple, et 0, de multiplicité 15.**

> [!PIEGE]
> Il y a seize termes dans la somme qui définit $\rho$, et seulement quatre coefficients diagonaux dans $I$. Le premier nombre sert à calculer la trace, le second à en déduire le coefficient de $I$.

### Q23

**III.2.e — Inversibilité dans l’image de $\sigma$**

> [!INDICATION]
> Poser $S=\sigma(X)$ et développer uniquement $\tau(Y)$ dans le produit $S\tau(Y)$. Utiliser le passage de $B_k$ à travers $S$ établi en Q21.

> [!INDICATION]
> Une fois le produit identifié, revenir à la matrice test de Q2 pour choisir $Y$.

#### Solution

Posons $S=\sigma(X)$. Il résulte de Q21 que $SB_k=A_kS$. On reconnaît donc dans le calcul suivant l’endomorphisme de Q22 appliqué au produit $SY$.

$$
\begin{aligned}
S\tau(Y)&=\sum_k SB_kYA_k\\
&=\sum_k A_k(SY)A_k\\
&=\rho(SY)\\
&=4\,\mathrm{Tr}(SY)I.
\end{aligned}
$$

Comme $I$ a pour trace 4,

$$
\boxed{\mathrm{Tr}(\sigma(X)\tau(Y))=16\,\mathrm{Tr}(\sigma(X)Y).}
$$

Supposons $S\ne0$. Choisissons un coefficient $s_{rs}\ne0$ et prenons $Y=E_{sr}$ comme en Q2. Alors $\mathrm{Tr}(SY)=s_{rs}$ est non nul. La matrice $S$ admet donc pour inverse à droite

$$
N=\frac{1}{4\,\mathrm{Tr}(SY)}\tau(Y).
$$

La relation $SN=I$ prouve que l’endomorphisme associé à $S$ est surjectif, donc bijectif en dimension finie. **Tout élément non nul de l’image de $\sigma$ est inversible.**

Il reste à vérifier que cette image contient effectivement une matrice non nulle. C’est l’enjeu du calcul suivant.

### Q24

**III.2.f — Coordonnées, trace et rang de $\sigma$**

> [!INDICATION]
> Rappeler comment on lit la coordonnée d’indice $j$ d’une matrice dans la base $(A_j)$. Quel argument faut-il donner à $\sigma$ pour obtenir le coefficient diagonal d’indice $j$ de la matrice de $\sigma$ dans cette base ?

> [!INDICATION]
> Après développement, effectuer la somme sur $j$ en premier. Reconnaître une expression où deux facteurs $A_j$ entourent la même matrice.

> [!INDICATION]
> Pour obtenir le rang à partir de la trace, revenir au polynôme de Q20 et normaliser l’endomorphisme.

#### Solution

**Lecture d’une coordonnée.** Si $Z=\sum_k x_k(Z)A_k$, la formule de Q13 donne $\mathrm{Tr}(A_jZ)=4x_j(Z)$. En particulier,

$$
\boxed{x_j(\sigma(X))=\frac14\mathrm{Tr}(A_j\sigma(X)).}
$$

**Trace de l’endomorphisme.** La colonne d’indice $j$ de la matrice de $\sigma$ est faite des coordonnées de $\sigma(A_j)$. Le coefficient diagonal correspondant est donc $x_j(\sigma(A_j))$. Notons $\operatorname{tr}_{\mathcal A}$ la trace d’un endomorphisme de l’espace de dimension 16. On obtient

$$
\begin{aligned}
\operatorname{tr}_{\mathcal A}(\sigma)&=\sum_j x_j(\sigma(A_j))\\
&=\frac14\sum_j\mathrm{Tr}(A_j\sigma(A_j))\\
&=\frac14\sum_{j,k}\mathrm{Tr}(A_jA_kA_jB_k)\\
&=\frac14\sum_k\mathrm{Tr}\Bigl(\Bigl(\sum_j A_jA_kA_j\Bigr)B_k\Bigr)\\
&=\frac14\sum_k\mathrm{Tr}(\rho(A_k)B_k).
\end{aligned}
$$

Pour tout indice $k$ non nul, $\rho(A_k)$ est nulle. Pour $k=0$, on a $\rho(A_0)=16I$ et $B_0=I$. Il reste donc

$$
\begin{aligned}
\operatorname{tr}_{\mathcal A}(\sigma)&=\frac14\mathrm{Tr}(16I)\\
&=16.
\end{aligned}
$$

**Rang et valeurs propres.** Par Q20, $\sigma/16$ est un projecteur. Sa trace vaut 1, son image a donc dimension 1. Sur cette image, $\sigma$ agit par multiplication par 16. Sur le noyau, de dimension 15, elle agit par zéro. Ainsi

$$
\boxed{\operatorname{rg}(\sigma)=1.}
$$

**Les valeurs propres de $\sigma$ sont 16, simple, et 0, de multiplicité 15.**

> [!PIEGE]
> Le calcul emploie deux tailles de matrices. La trace de $\sigma(X)$ porte sur quatre coefficients diagonaux. Celle de l’endomorphisme $\sigma$ porte sur seize coefficients diagonaux, chacun obtenu en évaluant une coordonnée différente.

### Q25

**III.3.a — Toutes les matrices de similitude simultanée**

> [!INDICATION]
> Pour le premier sens, réunir les résultats de Q21, Q23 et Q24. Pour la réciproque, prolonger les relations entre les quatre générateurs aux produits qui définissent la base.

> [!INDICATION]
> Si $M$ réalise la similitude, calculer séparément chaque terme de la somme qui définit $\sigma(M)$.

#### Solution

**De l’image à la similitude.** Q24 assure que l’image contient un élément non nul $M$. Par Q23, cet élément est inversible. Pour chaque générateur, Q21 donne $A_pM=MB_p$, donc

$$
B_p=M^{-1}A_pM.
$$

**De la similitude à l’image.** Soit maintenant $M$ une matrice inversible satisfaisant ces quatre relations. Les facteurs $M$ et $M^{-1}$ intermédiaires se simplifient dans les produits de générateurs. Les facteurs scalaires $i$ sont identiques pour les deux familles. On obtient ainsi $B_k=M^{-1}A_kM$ pour chacun des seize indices, y compris 0.

Il s’ensuit que $A_kMB_k=MB_k^2$, soit $A_kMB_k=M$. En sommant, on trouve $\sigma(M)=16M$. Par linéarité, $M$ est l’image de $M/16$.

Les solutions cherchées sont donc précisément les éléments non nuls de l’image. Or celle-ci est une droite. Si $P$ est l’une des solutions, **l’ensemble des solutions est $\mathbb C^*P$**.

> [!METHODE]
> Pour établir une similitude simultanée, on peut d’abord résoudre les équations linéaires $A_pM=MB_p$. La question de l’inversibilité doit alors être traitée explicitement. Ici, c’est le rôle de Q23.

### Q26

**III.3.b — Noyau de $\sigma$ en fonction de $P$**

> [!INDICATION]
> Remplacer chaque $B_k$ dans la somme par son expression à l’aide de $P$. Repérer à quel endroit la somme définissant $\rho$ apparaît.

#### Solution

Pour $P$ fixé comme en Q25, on a

$$
\begin{aligned}
\sigma(X)&=\sum_k A_kXP^{-1}A_kP\\
&=\Bigl(\sum_k A_k(XP^{-1})A_k\Bigr)P\\
&=\rho(XP^{-1})P\\
&=4\,\mathrm{Tr}(XP^{-1})P.
\end{aligned}
$$

Le dernier facteur est inversible. Ainsi **$X$ appartient au noyau de $\sigma$ si et seulement si $\mathrm{Tr}(XP^{-1})=0$**.

La forme linéaire ainsi obtenue prend la valeur 4 en $P$. Son noyau est donc un hyperplan, comme le prévoyait le rang trouvé en Q24. Remplacer $P$ par un multiple non nul multiplie la forme par le scalaire inverse et conserve son noyau.

### Q27

**III.4.a — Conjugaison complexe du modèle de II.3**

On note $\overline Z$ la matrice obtenue en conjuguant chaque coefficient de $Z$.

> [!INDICATION]
> Examiner les effets de la conjugaison complexe sur les quatre matrices de Q16. Rechercher un produit de générateurs en comptant les échanges selon qu’un générateur appartient ou non au produit.

#### Solution

Les matrices $H_1,H_2,H_3$ sont réelles. Tous les coefficients de $H_4$ sont imaginaires purs, donc $\overline{H_4}=-H_4$. Il faut conserver les trois premières matrices et changer le signe de la quatrième. Posons

$$
\boxed{U=H_1H_2H_3.}
$$

Lorsqu’on fait passer l’un des trois premiers générateurs à travers $U$, on franchit deux facteurs distincts du générateur déplacé. Le signe ne change pas. Pour $H_4$, il y a trois échanges de signe. Ainsi $U$ commute avec les trois premières matrices et anticommute avec la quatrième.

Chacun des $H_p$ a deux valeurs propres égales à $-1$ et deux égales à 1, en les comptant avec multiplicité. Leurs déterminants valent 1, donc $\det U=1$. Les commutations donnent finalement, pour chaque $p$,

$$
\boxed{U^{-1}H_pU=\overline{H_p}.}
$$

Deux propriétés du choix de $U$ seront utiles à la question suivante. Les trois facteurs étant réels, $\overline U=U$. Le carré du produit s’obtient par trois échanges, comme en Q11 avant multiplication par $i$. Ainsi $U^2=-I$.

### Q28

**III.4.b — Retour à la famille $(A_p)$**

> [!INDICATION]
> Écrire $A_p$ en fonction de $H_p$, puis conjuguer tous les coefficients de cette égalité. Insérer la relation obtenue en Q27.

> [!INDICATION]
> Regrouper les facteurs à gauche et à droite de $A_p$. Pour le produit demandé, conserver l’ordre des facteurs quand on prend la conjugaison complexe.

#### Solution

Q25 appliquée au modèle de Q16 assure l’existence de $Q$ inversible telle que $H_p=Q^{-1}A_pQ$. On part de $A_p=QH_pQ^{-1}$. La conjugaison complexe, puis Q27, donnent

$$
\begin{aligned}
\overline{A_p}&=\overline Q\,\overline{H_p}(\overline Q)^{-1}\\
&=\overline Q\,U^{-1}H_pU(\overline Q)^{-1}\\
&=\overline Q\,U^{-1}Q^{-1}A_pQU(\overline Q)^{-1}.
\end{aligned}
$$

Les facteurs à gauche de $A_p$ forment l’inverse du produit à droite. Le choix

$$
\boxed{V=QU(\overline Q)^{-1}}
$$

assure donc $\overline{A_p}=V^{-1}A_pV$. Le déterminant commute avec la conjugaison complexe, car il s’exprime par des sommes et des produits de coefficients avec des signes réels. Avec $\det U=1$, on obtient

$$
\det V=\frac{\det Q}{\overline{\det Q}}.
$$

Ce quotient a pour module 1. Enfin,

$$
\begin{aligned}
V\overline V&=QU(\overline Q)^{-1}\overline Q\,\overline U Q^{-1}\\
&=QU^2Q^{-1}\\
&=-I.
\end{aligned}
$$

> [!PIEGE]
> La conjugaison complexe conserve l’ordre d’un produit. L’adjonction le renverse. Cette différence intervient dès que l’on compare $V\overline V$ à $VV^*$.

### Q29

**III.4.c — Cas hermitien, transposée de $V$ et choix de $Q$**

> [!INDICATION]
> Prendre l’adjointe d’une relation $A_pS=SD_p$ entre matrices hermitiennes $A_p,D_p$. Former un produit qui commute avec tous les $A_p$.

> [!INDICATION]
> Appliquer Q15. Pour $S=V$, exploiter la valeur du module du déterminant. Pour $S=Q$, se demander si multiplier $Q$ par une constante change la similitude.

#### Solution

**Argument commun.** Supposons les $A_p$ hermitiennes. Soit $S$ inversible telle que $A_pS=SD_p$ avec des matrices $D_p$ hermitiennes. Le passage à l’adjoint donne $S^*A_p=D_pS^*$. En utilisant les deux relations,

$$
\begin{aligned}
A_pSS^*&=SD_pS^*\\
&=SS^*A_p.
\end{aligned}
$$

Ainsi $SS^*$ est scalaire par Q15. Écrivons $SS^*=cI$. Pour tout vecteur colonne $z$ non nul,

$$
\begin{aligned}
c\|z\|^2&=z^*SS^*z\\
&=\|S^*z\|^2.
\end{aligned}
$$

Le dernier terme est strictement positif puisque $S^*$ est inversible. Le scalaire $c$ est donc réel strictement positif.

**Application à $V$.** La conjuguée d’une matrice hermitienne est hermitienne, puisque l’adjonction et la conjugaison complexe commutent. On peut donc prendre $S=V$ et $D_p=\overline{A_p}$. En prenant les déterminants,

$$
\begin{aligned}
c^4&=\det(VV^*)\\
&=|\det V|^2\\
&=1.
\end{aligned}
$$

La positivité impose $c=1$. Ainsi $V$ est unitaire et $V^*=V^{-1}$. D’après Q28, on a aussi $\overline V=-V^{-1}$. En conjuguant l’égalité $V^*=-\overline V$, on obtient l’antisymétrie de $V$. Les deux relations demandées sont donc

$$
\begin{aligned}
\boxed{V^{\mathsf T}=-V}\\
\boxed{V=(V^*)^{-1}}
\end{aligned}
$$

**Application à $Q$.** Les quatre $H_p$ de Q16 sont hermitiennes. L’argument commun appliqué à $A_pQ=QH_p$ donne $QQ^*=dI$ avec $d>0$. Posons $Q_0=Q/\sqrt d$. Alors

$$
\begin{aligned}
Q_0Q_0^*&=I,\\
Q_0^{-1}A_pQ_0&=H_p.
\end{aligned}
$$

**On peut donc choisir $Q$ unitaire.**

## Partie IV — Un système différentiel et l’équation des ondes

On fait agir une matrice orthogonale réelle $T=(t_{p,q})$ sur les quatre variables spatiales. Il faut comprendre son effet sur les coefficients du système, puis utiliser la similitude simultanée de Q25. Les indices spatiaux $p,q,r,s$ vont de 1 à 4. L’indice 0 désigne la variable laissée fixe.

**Rappel de cours.** Pour une matrice orthogonale réelle, l’inverse est la transposée. Les colonnes comme les lignes forment donc une base orthonormale de l’espace euclidien.

### Q30

**IV.1.a — Effet des combinaisons linéaires sur les produits**

> [!INDICATION]
> Réunir la relation de carré et la relation d’anticommutation des $A_r$ en une formule utilisant le symbole de Kronecker. Développer ensuite les deux produits en harmonisant les indices.

#### Solution

On pose $C_p=\sum_r t_{p,r}A_r$. Pour deux indices distincts, la somme des deux produits de générateurs est nulle. Pour deux indices égaux, elle vaut $2I$. On a donc toujours

$$
A_rA_s+A_sA_r=2\delta_{rs}I.
$$

Dans $C_qC_p$, utilisons $s$ pour l’indice du premier facteur et $r$ pour celui du second. Les coefficients scalaires sont alors les mêmes que dans $C_pC_q$. Il vient

$$
\begin{aligned}
C_pC_q+C_qC_p&=\sum_{r,s}t_{p,r}t_{q,s}(A_rA_s+A_sA_r)\\
&=2\Bigl(\sum_r t_{p,r}t_{q,r}\Bigr)I\\
&=2\delta_{pq}I.
\end{aligned}
$$

La dernière somme est le produit scalaire des lignes $p$ et $q$ de $T$. Pour $q=p$, on divise par 2 et on trouve **$C_p^2=I$**. Pour $q\ne p$, on a **$C_pC_q+C_qC_p=0$**.

### Q31

**IV.1.b — Une même matrice pour les quatre similitudes**

> [!INDICATION]
> Identifier les deux familles auxquelles appliquer le résultat de III.3.a. Vérifier le sens de la formule de changement de base.

#### Solution

Les matrices $A_p$ satisfont aux hypothèses de II.1 par définition, et les matrices $C_p$ par Q30. Prenons $B_p=C_p$ dans Q25. Il existe une matrice inversible $R\in\mathcal A$ telle que, pour chaque $p$,

$$
\boxed{C_p=R^{-1}A_pR.}
$$

**Le même $R$ convient pour les quatre indices.** On pourra donc le mettre en facteur dans une somme de quatre dérivées.

### Q32

**IV.2 — Du système du premier ordre à l’équation des ondes**

> [!INDICATION]
> Considérer le membre spatial de $E_2$ comme un opérateur de dérivation. L’appliquer une seconde fois à $\Phi$ et utiliser aussi $E_2$ pour traiter la dérivée en $x_0$.

> [!INDICATION]
> Associer à chaque couple d’indices distincts le couple obtenu en inversant les indices. Quel théorème autorise à regrouper les deux dérivées ?

#### Solution

Soit $\Omega$ un ouvert de $\mathbb R^5$. Considérons une solution $\Phi:\Omega\to\mathcal A$ de $E_2$, de classe $\mathcal C^\infty$. Notons $\partial_j$ la dérivée par rapport à $x_j$ et introduisons l’opérateur spatial

$$
D=\sum_p A_p\partial_p.
$$

Le système $E_2$ s’écrit $D\Phi=\partial_0\Phi$. Les matrices sont constantes et agissent par multiplication à gauche. La deuxième application de $D$ donne donc

$$
D^2\Phi=\sum_{p,q} A_pA_q\partial_p\partial_q\Phi.
$$

**Rappel de cours.** Le théorème de Schwarz permet de permuter deux dérivées partielles d’une fonction de classe $\mathcal C^2$. Il s’applique ici à chaque coefficient de $\Phi$.

En séparant les termes diagonaux et en regroupant les termes mixtes, on trouve

$$
\begin{aligned}
D^2\Phi&=\sum_p A_p^2\partial_p^2\Phi+\sum_{p<q}(A_pA_q+A_qA_p)\partial_p\partial_q\Phi\\
&=\sum_p\partial_p^2\Phi.
\end{aligned}
$$

D’autre part, $D$ commute avec $\partial_0$ pour les mêmes raisons de régularité et de constance des coefficients. On utilise deux fois le système initial.

$$
\begin{aligned}
D^2\Phi&=D(\partial_0\Phi)\\
&=\partial_0(D\Phi)\\
&=\partial_0^2\Phi.
\end{aligned}
$$

La comparaison donne précisément l’équation $E_1$ sur $\Omega$.

$$
\boxed{\sum_p\partial_p^2\Phi=\partial_0^2\Phi.}
$$

> [!PIEGE]
> Les deux termes d’indices $(p,q)$ et $(q,p)$ se compensent grâce à deux propriétés distinctes. Les dérivées mixtes sont égales par le théorème de Schwarz et les produits matriciels sont opposés par anticommutation.

### Q33

**IV.3 — Transport des solutions par un changement orthogonal de variables**

> [!INDICATION]
> Écrire chaque coordonnée $y_q$ de $y=\Theta(x)$ avant de dériver $\Phi\circ\Theta$. Repérer la ligne et la colonne de $T$ qui interviennent dans la dérivée par rapport à $x_p$.

> [!INDICATION]
> Regrouper les termes de $D\Psi$ par dérivée de $\Phi$. Faire apparaître les matrices de Q30 et utiliser la relation de Q31 en conservant l’ordre des facteurs.

#### Solution

Écrivons $x=(x_0,x')$, où $x'$ est le vecteur des quatre coordonnées spatiales. Pour $y=\Theta(x)$, on a

$$
\begin{aligned}
y_0&=x_0,\\
y_q&=\sum_p t_{q,p}x_p.
\end{aligned}
$$

La fonction $\Psi=R^{-1}(\Phi\circ\Theta)$ est définie sur $\Theta^{-1}(\Omega)$, ouvert par continuité de $\Theta$. Elle est de classe $\mathcal C^\infty$ par composition et multiplication par une matrice constante.

**Calcul des dérivées.** La coordonnée $y_0$ est indépendante des variables spatiales et les $y_q$ sont indépendantes de $x_0$. La règle de la chaîne appliquée aux coefficients de $\Phi$ donne

$$
\begin{aligned}
\partial_0\Psi(x)&=R^{-1}(\partial_0\Phi)(y),\\
\partial_p\Psi(x)&=R^{-1}\sum_q t_{q,p}(\partial_q\Phi)(y).
\end{aligned}
$$

**Regroupement.** Le coefficient de $(\partial_q\Phi)(y)$ dans la somme spatiale se calcule en faisant varier $p$ à $q$ fixé. On retrouve alors la ligne $q$ de $T$. D’après Q31,

$$
\begin{aligned}
\sum_p t_{q,p}A_pR^{-1}&=C_qR^{-1}\\
&=R^{-1}A_q.
\end{aligned}
$$

En reportant dans le système et en appliquant $E_2$ à $\Phi$ au point $y\in\Omega$, on obtient

$$
\begin{aligned}
D\Psi(x)&=\sum_q \Bigl(\sum_p t_{q,p}A_pR^{-1}\Bigr)(\partial_q\Phi)(y)\\
&=R^{-1}\sum_q A_q(\partial_q\Phi)(y)\\
&=R^{-1}(\partial_0\Phi)(y)\\
&=\partial_0\Psi(x).
\end{aligned}
$$

Ainsi **$\Psi$ est solution de $E_2$ sur $\Theta^{-1}(\Omega)$**.

> [!METHODE]
> Pour contrôler l’ordre des indices, isoler une coordonnée. Par exemple, $y_2$ se lit sur la deuxième ligne de $T$. Sa dérivée par rapport à $x_3$ est donc $t_{2,3}$. Cette vérification évite de remplacer $T$ par sa transposée.

## Bilan

- **Lire une coordonnée par une trace.** En Q2, les matrices élémentaires extraient les coefficients usuels. En Q13 et Q14, la même idée fonctionne dans la base des produits de générateurs. Elle conduit au calcul de la trace de $\sigma$ en Q24.
- **Réduire un produit à ses indices.** La différence symétrique donne les facteurs qui subsistent. Pour les signes, compter les échanges suffit. En Q20, la permutation des indices et la compensation des coefficients sont deux étapes distinctes.
- **Construire une similitude.** Le polynôme annulateur fournit un projecteur après division par 16. Sa trace donne la dimension de l’espace des solutions linéaires. L’identité de Q23 permet ensuite de choisir une solution inversible.
- **Passer de l’algèbre à l’analyse.** Aux Q30 et Q32, le même regroupement des produits dans les deux ordres fait disparaître les termes mixtes. En Q33, le changement de base simultané compense l’effet de la règle de la chaîne.

Pour refaire les passages décisifs, on peut reprendre Q24 en distinguant les deux traces, Q29 en justifiant la positivité du scalaire et Q33 en écrivant les coordonnées du changement de variables avant toute dérivation.
