# X M prime-P prime — Deuxième composition de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7d8b276018064aac7d5a9ee5073569584a891d62#diff-96ff1ec0873a5dfbab9242786f686589b705353a59dd5d371c2feb8286f67a28) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les familles de quatre involutions qui anticommutent dans l’algèbre $\mathcal A=M_4(\mathbb C)$. On note $I$ sa matrice identité. La partie I traite deux involutions. La partie II construit une base de $\mathcal A$ à partir de quatre générateurs. La partie III démontre que deux familles de générateurs sont conjuguées et, pour l’option M′, étudie aussi la conjugaison complexe. La partie IV applique le résultat de similitude à un système différentiel invariant par changement orthogonal des variables spatiales.

Les repères du sujet figurent sous les titres Q1 à Q37. Les deux énoncés de II.3 et les deux parcours de la partie III sont traités avec leur mention d’option.

Les premières questions de trace et de réduction se traitent indépendamment des calculs longs. En quatre heures, il est utile de consolider le calcul des produits de II.2 avant d’aborder la réindexation de III.2. Cette réindexation débloque les deux options. En partie IV, le calcul du carré de l’opérateur différentiel peut se faire dès que les relations de II.1 sont établies.

**Pour travailler le sujet.** Chercher d’abord avec les repères de l’option choisie. En cas de blocage sur un produit ou une somme, ouvrir une première indication, écrire le calcul avec ses indices, puis reprendre la recherche avant de lire la suite.

## Partie I

**Rappel de cours.** Une involution est annulée par $t^2-1$. Sa diagonalisation fournit deux espaces supplémentaires, sur lesquels elle agit par les signes $1$ et $-1$. Pour les matrices complexes, la trace d’un produit se conserve par permutation circulaire. Les deux outils suffisent pour toute cette partie.

### Q1

**I.1.a — Trace d’un produit**

> [!INDICATION]
> Développer la trace à partir des coefficients. Chaque terme porte deux indices de même étendue. Chercher l’échange d’indices qui transforme la somme pour $AB$ en celle pour $BA$.

#### Solution

Le coefficient diagonal d’indice $r$ de $AB$ est $\sum_{s=1}^4 a_{rs}b_{sr}$. En sommant puis en échangeant les indices $r$ et $s$, on obtient la somme des coefficients diagonaux de $BA$.

$$
\boxed{\operatorname{Tr}(AB)=\operatorname{Tr}(BA)}
$$

### Q2

**I.1.b — Choix de la seconde matrice**

> [!INDICATION]
> Fixer un coefficient non nul de $A$. Choisir une matrice très creuse qui déplace ce coefficient sur la diagonale du produit, puis vérifier combien de coefficients diagonaux peuvent subsister.

#### Solution

Choisissons des indices $r,s$ pour lesquels $a_{rs}\ne0$. Soit $E_{sr}$ l’unité matricielle dont l’unique coefficient non nul vaut $1$ à la ligne $s$, colonne $r$. La seule contribution possible à la trace du produit $AE_{sr}$ provient du coefficient diagonal d’indice $r$, d’où

$$
\boxed{\operatorname{Tr}(AE_{sr})=a_{rs}}.
$$

> [!METHODE]
> Les unités matricielles permettent de prélever n’importe quel coefficient via la trace. La forme bilinéaire $(X,Y)\mapsto\operatorname{Tr}(XY)$ est donc non dégénérée. Aux Q23 et Q27, la même idée permet de choisir $Y$ pour obtenir une trace non nulle.

### Q3

**I.2.a — Traces des involutions**

> [!INDICATION]
> Réduire d’abord le produit $BAB$ en faisant passer $B$ à travers $A$. Calculer ensuite seulement sa trace, en rapprochant les deux facteurs $B$ par permutation circulaire.

#### Solution

L’anticommutation et $B^2=I$ donnent $BAB=-A$. Par cyclicité, $\operatorname{Tr}(BAB)=\operatorname{Tr}(AB^2)$, soit $\operatorname{Tr}(A)$. La trace de $A$ est donc égale à son opposée. En échangeant $A$ et $B$, on obtient le même résultat pour $B$.

$$
\boxed{\operatorname{Tr}(A)=0}
$$

$$
\boxed{\operatorname{Tr}(B)=0}
$$

> [!PIEGE]
> La trace autorise les permutations circulaires d’un produit de plusieurs matrices. Pour trois facteurs, l’identité $\operatorname{Tr}(BAB)=\operatorname{Tr}(ABB)$ s’obtient par une rotation. Une permutation quelconque des facteurs demande une justification supplémentaire.

### Q4

**I.2.b — Réduction et multiplicités**

> [!INDICATION]
> Partir de l’identité satisfaite par toute involution pour obtenir un polynôme annulateur scindé à racines simples. Une somme et une différence déterminent ensuite les multiplicités.

#### Solution

Le polynôme $t^2-1$ annule $A$ et $B$. Ses deux racines étant simples, ces matrices sont diagonalisables, avec des valeurs propres dans $\{-1,1\}$. Pour chacune, les multiplicités ont pour somme $4$ et pour différence la trace, qui est nulle. **Les valeurs propres de chacune sont $1$ et $-1$, toutes deux doubles.**

> [!METHODE]
> Pour une involution $S$, tout vecteur $x$ se décompose en la demi-somme de $x$ et $Sx$ et leur demi-différence. Ces deux composantes sont propres pour les signes opposés. Cette preuve directe éclaire l’interprétation géométrique de Q7.

### Q5

**I.2.c — Étude de $iAB$**

> [!INDICATION]
> Faire apparaître les facteurs $A^2$ et $B^2$ dans le carré. Pour obtenir les deux anticommutations, comparer les produits par $A$ de chaque côté, puis les produits par $B$.

> [!INDICATION]
> Pour la trace de $AB$, examiner ensemble la permutation circulaire des deux facteurs et la relation entre $AB$ et $BA$. Réutiliser ensuite la réduction d’une involution.

#### Solution

Posons $C=iAB$. En échangeant les deux facteurs centraux dans $ABAB$, on trouve $(AB)^2=-I$, donc $C^2=I$. Les produits avec $A$ et $B$ vérifient

$$
AC+CA=i(A^2B+ABA).
$$

$$
BC+CB=i(BAB+AB^2).
$$

Les deux seconds membres sont nuls, car $ABA=-B$ et $BAB=-A$. De plus, par cyclicité, $\operatorname{Tr}(AB)=\operatorname{Tr}(BA)$, et $BA=-AB$. Ainsi **$\operatorname{Tr}(AB)=0$**. Comme $C$ est une involution de trace nulle, **ses valeurs propres sont $1$ et $-1$, toutes deux doubles**.

### Q6

**I.3.a — Dimensions des sous-espaces propres**

> [!INDICATION]
> Associer les points fixes à une valeur propre. La diagonalisabilité obtenue en I.2.b décrit alors la décomposition entière de l’espace et identifie le second sous-espace propre de chaque involution.

#### Solution

Les points fixes forment les espaces propres pour $1$. Pour chacun des deux endomorphismes, l’autre espace propre maximal est celui pour $-1$. D’après I.2.b, **les quatre sous-espaces $P_\alpha$, $P_\beta$, $\Pi_\alpha$ et $\Pi_\beta$ sont de dimension $2$**.

### Q7

**I.3.b — Description géométrique**

> [!INDICATION]
> Décomposer un vecteur suivant les deux espaces propres de $\alpha$. Examiner l’action sur ses deux composantes et donner le nom de cette transformation. Procéder de même pour $\beta$.

#### Solution

La décomposition en espaces propres donne $\mathbb C^4=P_\alpha\oplus\Pi_\alpha$. Si $x=u+v$ avec $u\in P_\alpha$ et $v\in\Pi_\alpha$, alors $\alpha(x)=u-v$. **L’endomorphisme $\alpha$ est la symétrie de plan fixe $P_\alpha$ parallèlement à $\Pi_\alpha$.** De même, **$\beta$ est la symétrie de plan fixe $P_\beta$ parallèlement à $\Pi_\beta$.**

> [!PIEGE]
> La symétrie est définie ici par deux sous-espaces supplémentaires. Pour parler de symétrie orthogonale, il faudrait en outre un produit scalaire et l’orthogonalité des deux sous-espaces.

### Q8

**I.3.c — Intersections**

> [!INDICATION]
> Traiter d’abord deux sous-espaces propres du même endomorphisme. Pour deux endomorphismes différents, comparer leurs compositions sur un vecteur supposé propre pour les deux, en conservant les signes des valeurs propres.

#### Solution

Deux espaces propres d’un même endomorphisme associés à des valeurs propres distinctes ont une intersection nulle. Pour une intersection mixte, soit $x$ tel que $\alpha(x)=\varepsilon x$ et $\beta(x)=\eta x$, avec $\varepsilon,\eta\in\{-1,1\}$. L’anticommutation appliquée à $x$ donne $\varepsilon\eta x=-\varepsilon\eta x$, donc $x=0$. **Les six intersections deux à deux sont réduites à $\{0\}$.**

### Q9

**I.3.d — Images des plans fixes**

> [!INDICATION]
> Pour $x$ fixé par $\beta$, calculer $\beta(\alpha(x))$. Une inclusion entre plans se transforme en égalité si l’on justifie que l’image conserve la dimension.

#### Solution

Pour $x\in P_\beta$, l’anticommutation donne $\beta(\alpha(x))=-\alpha(x)$. Ainsi $\alpha(P_\beta)$ est inclus dans $\Pi_\beta$. Comme $\alpha$ est inversible, ces deux sous-espaces sont de même dimension. L’argument avec $\alpha$ et $\beta$ échangés établit la seconde égalité.

$$
\boxed{\alpha(P_\beta)=\Pi_\beta}
$$

$$
\boxed{\beta(P_\alpha)=\Pi_\alpha}
$$

> [!METHODE]
> Quand $S$ anticommute avec $T$, il envoie un vecteur propre de $T$ de valeur propre $\lambda$ sur un vecteur de l’espace propre pour $-\lambda$. Si $S$ est inversible, il établit un isomorphisme entre ces espaces. Ce raisonnement donne aussi l’égalité des multiplicités en I.2.b.

## Partie II

**Rappel de cours.** Une famille de seize matrices libres de $M_4(\mathbb C)$ en est une base. On peut montrer la liberté d’une famille en construisant des formes linéaires qui détectent ses coefficients un à un. Ici on obtient ces formes en multipliant par un monôme puis en prenant la trace. Les signes de multiplication se lisent en ordonnant les générateurs.

### Q10

**II.1.a — Les générateurs et les produits de deux facteurs**

> [!INDICATION]
> Pour un générateur, le coupler à un autre. Pour un produit de deux générateurs, repérer la construction déjà étudiée à la fin de la question I.2.

#### Solution

Pour $p\in\{1,2,3,4\}$, on associe à $A_p$ l’un quelconque des trois autres générateurs. La partie I montre que $A_p$ est de trace nulle et a pour valeurs propres $1$ et $-1$, chacune double. Pour $p<p'$, I.2.c s’applique au produit $iA_pA_{p'}$. Ainsi **pour $1\le j\le10$, $A_j$ est une involution de trace nulle, de valeurs propres $1$ et $-1$ chacune double**.

### Q11

**II.1.b — Produits de trois facteurs**

> [!INDICATION]
> Pour le carré du produit, dénombrer les échanges qui rapprochent chaque générateur de son double. Pour l’anticommutation, essayer un générateur dont l’indice ne figure pas dans le triplet.

#### Solution

Soit $D=A_pA_{p'}A_{p''}$ le produit ordonné correspondant à $A_s=iD$. Le calcul de $D^2$ nécessite trois échanges de facteurs distincts pour grouper les facteurs égaux. Ainsi $D^2=-I$ et $A_s^2=I$.

Choisissons $q$ comme l’unique indice de $\{1,2,3,4\}$ absent du triplet, soit $q=s-10$ avec l’ordre du sujet. Faire passer $A_q$ à travers les trois facteurs change le signe du produit. Ainsi $A_q$ et $A_s$ anticommutent. D’après I.2.a–b, **pour $11\le s\le14$, $A_s$ est de trace nulle et ses valeurs propres $1$ et $-1$ sont chacune doubles**.

### Q12

**II.1.c — Produit des quatre générateurs**

> [!INDICATION]
> Compter les échanges de facteurs différents dans le carré. Pour faire passer l’un des générateurs à travers tout le produit, son passage devant lui-même ne change aucun signe.

#### Solution

Le carré de $A_{15}$ se réduit à $I$ après six échanges de facteurs distincts. Pour faire passer un générateur $A_p$ à travers $A_{15}$, les trois autres facteurs introduisent chacun un signe négatif. Ainsi $A_p$ et $A_{15}$ anticommutent. D’après I.2.a–b, **$A_{15}$ est de trace nulle et ses valeurs propres $1$ et $-1$ sont chacune doubles**.

> [!METHODE]
> Pour le carré d’un produit ordonné de $r$ générateurs distincts, rapprocher le premier facteur de son double demande $r-1$ échanges, rapprocher le deuxième en demande $r-2$, et ainsi de suite. Le nombre total $r(r-1)/2$ explique le signe et le choix d’un facteur $i$ pour les produits de longueur deux ou trois.

### Q13

**II.2.a — Traces des produits**

> [!INDICATION]
> Représenter chaque monôme par l’ensemble des générateurs qui apparaissent. Après multiplication, repérer les indices qui survivent quand on rassemble puis simplifie les facteurs égaux.

> [!INDICATION]
> Distinguer le cas où les ensembles d’indices coïncident de celui où ils diffèrent. Le premier permet d’utiliser un carré déjà connu.

#### Solution

Écrivons $S_j$ pour l’ensemble des indices des générateurs qui figurent dans $A_j$. Les quinze $S_j$ sont les sous-ensembles non vides de $\{1,2,3,4\}$. Pour réduire $A_jA_k$, on ordonne les facteurs par échanges successifs, puis on supprime les doublons grâce à $A_p^2=I$. Il reste un scalaire non nul fois le produit associé à la différence symétrique $S_j\mathbin{\triangle}S_k$. Si $j\ne k$, l’ensemble restant $T$ est non vide, et le produit $P_T$ des générateurs d’indices dans $T$ a une trace nulle : si $|T|$ est pair, un $A_p$ avec $p\in T$ vérifie $A_pP_TA_p=-P_T$ ; si $|T|$ est impair, $T\neq\{1,2,3,4\}$ et un $A_p$ avec $p\notin T$ vérifie la même relation. Comme $\operatorname{Tr}(A_pP_TA_p)=\operatorname{Tr}(P_T)$, on obtient $\operatorname{Tr}(P_T)=-\operatorname{Tr}(P_T)$, donc $\operatorname{Tr}(P_T)=0$. Si $j=k$, le produit est $I$.

$$
\boxed{\operatorname{Tr}(A_jA_k)=4\delta_{jk}}
$$

Cette formule vaut encore pour les indices de $0$ à $15$ lorsqu’on pose $A_0=I$ et $S_0=\varnothing$.

> [!PIEGE]
> L’orthogonalité obtenue est relative à la forme bilinéaire $\operatorname{Tr}(XY)$. La formule de coordonnées utilise $A_j$ directement. Introduire son adjointe modifierait la forme étudiée.

### Q14

**II.2.b — Base de l’algèbre**

> [!INDICATION]
> Partir d’une combinaison linéaire nulle. Utiliser II.2.a pour construire une opération linéaire qui isole un coefficient choisi, puis comparer le nombre de vecteurs à la dimension de l’algèbre.

#### Solution

Si $\sum_{j=0}^{15} x_j A_j=0$, on multiplie par $A_k$ puis on prend la trace. D’après II.2.a, $4x_k=0$ pour chaque $k$. **Les seize matrices forment donc une base de $\mathcal A$, qui est de dimension $16$.** Le même calcul pour une matrice $X$ donne sa coordonnée d’indice $j$.

$$
\boxed{x_j=\frac14\operatorname{Tr}(A_jX)}
$$

### Q15

**II.2.c — Commutant des quatre générateurs**

> [!INDICATION]
> Étendre la commutation aux produits, puis à leurs combinaisons linéaires. Choisir ensuite des unités matricielles pour examiner séparément les coefficients hors diagonale et les coefficients diagonaux.

#### Solution

Une matrice $X$ qui commute avec les quatre générateurs commute avec tous leurs produits, puis avec toute matrice par II.2.b. La commutation avec chaque unité diagonale $E_{rr}$ impose que $X$ soit diagonale. Pour $r\ne s$, les produits $XE_{rs}$ et $E_{rs}X$ sont respectivement $x_{rr}E_{rs}$ et $x_{ss}E_{rs}$. L’égalité de ces produits impose $x_{rr}=x_{ss}$. Réciproquement, toute matrice scalaire convient. **Le commutant recherché est $\mathbb C I$.**

> [!METHODE]
> Vérifier la commutation sur une famille génératrice d’une algèbre suffit pour l’étendre aux produits et aux sommes. Ici les produits occupent toute l’algèbre des matrices, ce qui ramène le calcul du commutant à celui des unités matricielles.

### Q16

**II.3 — Option P′, matrices explicites**

> [!INDICATION]
> Découper chaque matrice après sa deuxième ligne et sa deuxième colonne. Comparer l’emplacement des blocs non nuls. Les produits de deux matrices hors diagonale par blocs se calculent avec seulement deux produits de matrices d’ordre $2$.

#### Solution

Regroupons les lignes et les colonnes des matrices de l’énoncé par paires. Le bloc diagonal supérieur de $H_1$ est $I_2$ et son bloc diagonal inférieur est $-I_2$. Pour $p=2,3,4$, les blocs hors diagonale de $H_p$ coïncident et les autres sont nuls. Notons $m_p$ le bloc supérieur droit.

$$
m_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

$$
m_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

$$
m_4=\begin{pmatrix}0&i\\-i&0\end{pmatrix}
$$

Ces trois blocs sont hermitiens et de carré $I_2$. La multiplication donne

$$
m_2m_3=i m_4.
$$

$$
m_3m_4=i m_2.
$$

$$
m_4m_2=i m_3.
$$

En prenant les adjoints, on voit que les produits en ordre inverse sont les opposés. Le carré de $H_p$ est $I$ pour tout $p$. Pour $p,q\ge2$ distincts, les deux blocs diagonaux de $H_pH_q+H_qH_p$ valent $m_pm_q+m_qm_p$ et sont donc nuls. Dans $H_1H_p$ et $H_pH_1$, la place du facteur $-I_2$ change de bloc hors diagonale, ce qui donne $H_1H_p=-H_pH_1$ pour $p\ge2$. **Les quatre $H_p$ vérifient les hypothèses de II.1.**

### Q17

**II.3 — Option M′, matrices par blocs**

> [!INDICATION]
> Reconnaître dans $m_4$ une construction analogue à celle de I.2.c en comparant ses coefficients à ceux de $m_2m_3$. Réutiliser ensuite les règles de multiplication par blocs.

#### Solution

On a $m_1=I_2$. Les matrices $m_2$ et $m_3$ ont pour carré $I_2$, et leurs produits dans les deux ordres sont opposés. En lisant les coefficients, $m_4=-i m_2m_3$. Le calcul de I.2.c, valable aussi pour des matrices d’ordre $2$, montre que $m_4^2=I_2$ et que $m_4$ anticommute avec $m_2$ et $m_3$.

$$
H_1^2=\begin{pmatrix}I_2&0\\0&I_2\end{pmatrix}
$$

$$
H_p^2=\begin{pmatrix}m_p^2&0\\0&m_p^2\end{pmatrix}
$$

$$
H_1H_p=\begin{pmatrix}0&m_p\\-m_p&0\end{pmatrix}
$$

$$
H_pH_1=\begin{pmatrix}0&-m_p\\m_p&0\end{pmatrix}
$$

Ces relations valent pour $p=2,3,4$. Pour $p,q\ge2$ distincts, $H_pH_q+H_qH_p$ est diagonale par blocs, avec deux blocs égaux à $m_pm_q+m_qm_p=0$. **Les $H_p$ sont donc de carré $I$ et anticommutent deux à deux.**

> [!METHODE]
> Dans la lecture de III.4, conserver deux propriétés visibles ici. Les trois premières matrices $H_p$ sont réelles et la quatrième est imaginaire pure. Toutes les quatre sont hermitiennes. Ces propriétés se lisent directement dans les blocs du sujet.

## Partie III

**Rappel de cours.** Une similitude $B=L^{-1}AL$ équivaut à la relation $AL=LB$ si $L$ est inversible. Une somme de produits permet d’abord d’obtenir cette relation sans imposer l’inversibilité à la matrice construite. L’option P′ poursuit avec un calcul sur des unités matricielles, puis construit un produit proportionnel à l’identité. L’option M′ étudie aussi les endomorphismes définis par ces sommes, puis l’action de la conjugaison complexe.

Pour réviser cette partie, reprendre d’abord le changement d’indice de III.2.a–b, commun aux deux preuves. Les calculs de III.4 réemploient ensuite le commutant obtenu en II.2.c.

### Q18

**III.1.a — Similitude des générateurs**

> [!INDICATION]
> Écrire les carrés et les anticommutateurs des matrices transformées. Dans chaque produit, regrouper en priorité les facteurs $L$ et $L^{-1}$ adjacents.

#### Solution

Soit $L$ inversible et posons $A'_p=L^{-1}A_pL$. En simplifiant les produits $LL^{-1}$, on trouve $(A'_p)^2=L^{-1}A_p^2L$, donc $(A'_p)^2=I$. Pour $p\ne q$,

$$
A'_pA'_q+A'_qA'_p=L^{-1}(A_pA_q+A_qA_p)L.
$$

Le second membre est nul. **La famille des $A'_p$ satisfait aux hypothèses de II.1.**

### Q19

**III.1.b — Changement simultané des signes**

> [!INDICATION]
> Réexaminer le produit de quatre facteurs de II.1.c. Chercher parmi ses propriétés la relation qui change le signe d’un générateur quand on le conjugue.

#### Solution

On peut prendre **$L=A_{15}$**. En effet, $A_{15}$ est une involution et anticommute avec chacun des $A_p$ d’après II.1.c. Cela donne

$$
A_{15}^{-1}A_pA_{15}=-A_p.
$$

### Q20

**III.2.a — Constantes de multiplication, question commune**

> [!INDICATION]
> Suivre la réduction des produits avec les mêmes ensembles d’indices dans les deux bases. Pour le produit des coefficients, multiplier le monôme $A_h A_k$ par le monôme écrit dans l’ordre inverse.

> [!INDICATION]
> Les deux monômes réduits ont le même ensemble d’indices. Se servir du carré de l’élément de base correspondant pour isoler le produit des coefficients dans la matrice identité.

#### Solution

Notons $\ell$ l’indice associé à $S_h\mathbin{\triangle}S_k$. Les produits $A_hA_k$ et $B_hB_k$ sont respectivement des multiples non nuls de $A_\ell$ et $B_\ell$. Les mêmes échanges, suppressions de carrés et facteurs $i$ interviennent dans les deux réductions. Par conséquent,

$$
\boxed{\lambda'_{h,k}=\lambda_{h,k}}.
$$

Le produit inversé $A_kA_h$ est lui aussi un multiple de $A_\ell$. Comme toutes les matrices de base sont de carré $I$, la relation $(A_hA_k)(A_kA_h)=I$ devient

$$
\boxed{\lambda_{h,k}\lambda_{k,h}=1}.
$$

> [!PIEGE]
> Le signe et le facteur $i$ dépendent de la normalisation des monômes. Pour la réindexation, seule compte la relation entre les coefficients des deux ordres. Écrire les deux produits dans le même ordre ferait apparaître un carré de coefficient qui peut valoir $-1$.

### Q21

**III.2.b — Option P′, invariance de $M$**

> [!INDICATION]
> Distribuer les facteurs extérieurs dans la somme. Garder le bon ordre des indices dans chacun des deux produits aux extrémités de $X$.

> [!INDICATION]
> Utiliser III.2.a pour simplifier le coefficient du terme réordonné. Montrer ensuite que son nouvel indice parcourt tous les indices une fois quand $k$ varie, en utilisant la différence symétrique.

#### Solution

Pour $X\in\mathcal A$, posons $M=\sum_{k=0}^{15} A_kXB_k$. À $h$ fixé, si $\ell(h,k)$ désigne l’indice de $S_h\mathbin{\triangle}S_k$, la question précédente donne

$$
A_hMB_h=\sum_{k=0}^{15}\lambda_{h,k}\lambda'_{k,h}A_{\ell(h,k)}X B_{\ell(h,k)}.
$$

Chaque produit de coefficients vaut $1$. En outre, $k\mapsto\ell(h,k)$ est une permutation, car appliquer deux fois la différence symétrique avec $S_h$ rend l’ensemble initial. En réindexant, on obtient **$A_hMB_h=M$ pour tout $h$**.

### Q22

**III.2.c — Option P′, existence d’une matrice $M$ non nulle**

> [!INDICATION]
> Avec $X=E_{rs}$, traduire le produit matriciel en termes de lignes de $B_k$. Chercher une somme de matrices dont les lignes se retrouvent dans les différents choix de $s$.

> [!INDICATION]
> Exprimer cette somme dans la base $(B_k)$. Pour prouver qu’elle est non nulle, examiner la coordonnée qui fait intervenir $A_0$.

#### Solution

Fixons un indice de ligne $r$. Pour $X=E_{rs}$, la ligne $r$ de $A_kXB_k$ est $(A_k)_{rr}$ fois la ligne $s$ de $B_k$. Ainsi la ligne $r$ de la matrice $M$ correspondante est la ligne $s$ de

$$
D_r=\sum_{k=0}^{15}(A_k)_{rr}B_k.
$$

Comme la famille $(B_k)$ est une base de $\mathcal A$ (II.2.b appliqué aux $B_p$), la coordonnée d’indice $0$ de $D_r$ vaut $(A_0)_{rr}=1$. Par conséquent $D_r$ possède une ligne $s$ non nulle. **L’unité $E_{rs}$ correspondante donne une matrice $M$ non nulle.**

> [!METHODE]
> La preuve d’existence utilise la liberté des $B_k$ pour établir que la somme $D_r$ a une ligne non nulle. L’unité matricielle $E_{rs}$ sert à transporter cette ligne dans $M$. La preuve fonctionne pour tout indice de ligne $r$ fixé.

### Q23

**III.2.d — Option P′, existence d’une similitude**

> [!INDICATION]
> Appliquer à $N$ une variante du calcul fait pour $M$. Combiner les deux invariances pour faire passer un $A_h$ à travers tout le produit $MN$.

> [!INDICATION]
> Dans le calcul de la trace, déplacer le dernier facteur du terme général jusqu’au début. Utiliser I.1.b pour choisir $Y$ une fois que $M$ a été choisi non nul.

#### Solution

Pour $Y\in\mathcal A$, posons $N=\sum_{k=0}^{15}B_kYA_k$. En échangeant les deux familles dans le calcul de III.2.b, on obtient $B_hNA_h=N$. Les invariances de $M$ et de $N$ donnent $A_hM=MB_h$ et $B_hN=NA_h$. Il s’ensuit que $A_hMN=MNA_h$ pour tout $h$. D’après II.2.c, $MN$ est scalaire.

Par cyclicité, la contribution du terme d’indice $k$ de $N$ à $\operatorname{Tr}(MN)$ est

$$
\operatorname{Tr}(MB_kYA_k)=\operatorname{Tr}(A_kMB_kY).
$$

L’invariance de $M$ simplifie chaque terme. On obtient

$$
\boxed{\operatorname{Tr}(MN)=16\operatorname{Tr}(MY)}.
$$

Prenons $X$ tel que $M\ne0$ d’après III.2.c. Par I.1.b, il existe alors $Y$ tel que $\operatorname{Tr}(MY)\ne0$. Le produit $MN$ est scalaire de trace non nulle, donc inversible. Cela entraîne l’inversibilité de $M$. Finalement, **pour tout $h$ de $0$ à $15$, $B_h=M^{-1}A_hM$**.

> [!METHODE]
> Le choix de $X$ donne d’abord un entrelaceur non nul. Le choix indépendant de $Y$ garantit ensuite que le produit a une trace non nulle. La commutation avec tous les générateurs rend ce produit scalaire, ce qui suffit pour conclure à son inversibilité.

### Q24

**III.2.b — Option M′, invariances et polynôme annulateur**

> [!INDICATION]
> Pour chacun des opérateurs, développer le produit par les deux matrices d’indice $h$ et réindexer la somme. Comparer la transformation effectuée de chaque côté de $X$.

> [!INDICATION]
> Appliquer ensuite chacun des opérateurs à sa propre valeur en $X$. Identifier tous les termes de cette seconde somme avec les relations d’invariance.

#### Solution

On considère les trois endomorphismes définis dans l’énoncé.

$$
\rho(X)=\sum_{k=0}^{15}A_kXA_k
$$

$$
\sigma(X)=\sum_{k=0}^{15}A_kXB_k
$$

$$
\tau(X)=\sum_{k=0}^{15}B_kXA_k
$$

Pour $\sigma$, le terme d’indice $k$ de $A_h\sigma(X)B_h$ devient le terme d’indice $\ell(h,k)$ de $\sigma(X)$, puisque son coefficient est $\lambda_{h,k}\lambda'_{k,h}=1$. L’application $k\mapsto\ell(h,k)$ est une permutation, sa propre réciproque. Le même argument s’applique à $\rho$ en remplaçant les $B_k$ par les $A_k$, et à $\tau$ en échangeant les deux familles.

$$
A_h\rho(X)A_h=\rho(X)
$$

$$
A_h\sigma(X)B_h=\sigma(X)
$$

$$
B_h\tau(X)A_h=\tau(X)
$$

Pour chaque endomorphisme $F$ parmi $\rho,\sigma,\tau$, la définition de $F(F(X))$ est la somme de seize copies de $F(X)$, d’après l’invariance correspondante. Ainsi $F^2=16F$. **Le polynôme réel $t(t-16)$ annule les trois endomorphismes.**

> [!METHODE]
> Si $F^2=aF$ avec $a\ne0$, alors $F/a$ est un projecteur, d’image $\operatorname{Im}F$ et de noyau $\ker F$. Sur ces deux sous-espaces, $F$ agit respectivement par multiplication par $a$ et par zéro. En conséquence, sa trace vaut $a$ fois son rang.

### Q25

**III.2.c — Option M′, matrices scalaires**

> [!INDICATION]
> Multiplier les invariances à droite par une involution appropriée. Dans le cas du produit de deux images mixtes, chercher le facteur intermédiaire qui permet de chaîner les deux relations.

#### Solution

L’invariance $A_h\rho(X)A_h=\rho(X)$ et $A_h^2=I$ montrent que $\rho(X)$ commute avec tous les $A_h$. De même, les deux invariances mixtes donnent $A_h\sigma(X)=\sigma(X)B_h$ et $B_h\tau(Y)=\tau(Y)A_h$. En les combinant,

$$
A_h\sigma(X)\tau(Y)=\sigma(X)\tau(Y)A_h.
$$

Puisque les $A_h$ forment une base de $\mathcal A$, ces commutations s’étendent à toute matrice. D’après II.2.c, **$\rho(X)$ et $\sigma(X)\tau(Y)$ sont des multiples de $I$.**

### Q26

**III.2.d — Option M′, réduction de $\rho$**

> [!INDICATION]
> Calculer la trace de chaque terme par cyclicité. Une matrice scalaire est déterminée par sa trace. Évaluer ensuite l’opérateur sur l’identité et sur les autres éléments de la base.

#### Solution

Chaque terme $A_kXA_k$ de $\rho(X)$ a pour trace $\operatorname{Tr}(X)$, par cyclicité et puisque $A_k^2=I$. D’où

$$
\operatorname{Tr}(\rho(X))=16\operatorname{Tr}(X).
$$

Puisque $\rho(X)$ est scalaire et $\operatorname{Tr}(I)=4$,

$$
\boxed{\rho(X)=4\operatorname{Tr}(X)I}.
$$

Son image est $\mathbb CI$ et son noyau est l’hyperplan des matrices de trace nulle. On a $\rho(I)=16I$, tandis que $\rho(A_j)=0$ pour $1\le j\le15$. **La valeur propre $16$ est simple et $0$ est de multiplicité $15$.** Dans la base $(A_0,\ldots,A_{15})$, la matrice de $\rho$ est

$$
\operatorname{Mat}_{(A_j)}(\rho)=\begin{pmatrix}16&0\\0&0_{15}\end{pmatrix}.
$$

Ici $0_{15}$ désigne la matrice nulle d’ordre $15$.

> [!PIEGE]
> Les deux traces à distinguer dans cette partie sont la trace d’une matrice d’ordre $4$ et celle d’un endomorphisme de l’espace $\mathcal A$, de dimension $16$. Dans $\rho(X)=4\operatorname{Tr}(X)I$, la trace est celle de la matrice d’entrée.

### Q27

**III.2.e — Option M′, inversibilité des éléments non nuls de l’image**

> [!INDICATION]
> Développer seulement $\tau(Y)$ dans la trace. Déplacer son facteur final jusqu’au début pour rendre l’invariance de $\sigma(X)$ utilisable. Pour conclure, reprendre le choix d’une unité matricielle de I.1.b.

#### Solution

Dans la somme qui définit $\operatorname{Tr}(\sigma(X)\tau(Y))$, la cyclicité réécrit le terme d’indice $k$ sous la forme $\operatorname{Tr}(A_k\sigma(X)B_kY)$. Par III.2.b, ce terme vaut $\operatorname{Tr}(\sigma(X)Y)$.

$$
\boxed{\operatorname{Tr}(\sigma(X)\tau(Y))=16\operatorname{Tr}(\sigma(X)Y)}.
$$

Si $\sigma(X)\ne0$, I.1.b fournit $Y$ tel que $\operatorname{Tr}(\sigma(X)Y)\ne0$. Alors $\sigma(X)\tau(Y)$ est scalaire d’après III.2.c et de trace non nulle. Il est donc inversible, et **$\sigma(X)$ est inversible**.

### Q28

**III.2.f — Option M′, trace et rang de $\sigma$**

> [!INDICATION]
> Pour calculer le coefficient diagonal d’indice $j$ de l’endomorphisme, appliquer la formule de coordonnées de II.2.b avec $X=A_j$.

> [!INDICATION]
> Dans la double somme obtenue en prenant la trace, sommer sur $j$ en premier. Une fois la trace calculée, exploiter le polynôme annulateur pour déterminer les multiplicités.

#### Solution

D’après II.2.b, la coordonnée d’indice $j$ de $\sigma(X)$ dans la base $(A_k)$ est

$$
\bigl[\sigma(X)\bigr]_j=\frac14\operatorname{Tr}(A_j\sigma(X)).
$$

Le coefficient diagonal d’indice $j$ de la matrice de $\sigma$ s’obtient pour $X=A_j$. On note $\operatorname{Tr}_{\mathcal A}$ la trace d’un endomorphisme de l’espace vectoriel $\mathcal A$. En développant la somme des coefficients diagonaux,

$$
\operatorname{Tr}_{\mathcal A}(\sigma)=\frac14\sum_{j,k=0}^{15}\operatorname{Tr}(A_jA_kA_jB_k).
$$

$$
\operatorname{Tr}_{\mathcal A}(\sigma)=\frac14\sum_{k=0}^{15}\operatorname{Tr}\bigl(\rho(A_k)B_k\bigr).
$$

D’après III.2.d, seul $k=0$ contribue et cette contribution vaut $\frac14\operatorname{Tr}(16I)=16$. Le polynôme annulateur $t(t-16)$ a deux racines simples. Ainsi $\sigma$ est diagonalisable, avec valeurs propres dans $\{0,16\}$. Comme sa trace vaut $16$, **son rang est $1$ et ses valeurs propres sont $16$ (simple) et $0$ (de multiplicité $15$)**.

> [!METHODE]
> Le calcul de la trace de $\sigma$ évite de construire seize colonnes. On extrait uniquement leur coordonnée diagonale grâce à II.2.b, puis on reconnaît $\rho$ dans la somme. Le polynôme annulateur convertit ensuite cette trace en information sur l’image.

### Q29

**III.3.a — Option M′, matrices de similitude**

> [!INDICATION]
> Transformer l’invariance de $\sigma(X)$ en une relation avec la matrice inverse. Pour la réciproque, propager la similitude des quatre générateurs aux autres éléments de la base.

> [!INDICATION]
> Insérer dans la définition de $\sigma$ une matrice qui réalise la similitude. Relier le résultat à la dimension de l’image calculée en III.2.f.

#### Solution

Tout élément non nul $M$ de l’image de $\sigma$ est inversible d’après III.2.e. L’invariance de III.2.b entraîne $A_pM=MB_p$, donc $B_p=M^{-1}A_pM$ pour chaque générateur.

Réciproquement, si une matrice inversible $M$ vérifie ces similitudes pour les quatre générateurs, elle les vérifie pour tous leurs produits avec les mêmes facteurs scalaires. On a donc $A_hMB_h=M$ pour tout $h$. En sommant, $\sigma(M)=16M$, d’où $M\in\operatorname{Im}\sigma$.

Comme l’image est de dimension $1$ d’après III.2.f, **les matrices de similitude sont les multiples non nuls d’une matrice $P$ quelconque de $\operatorname{Im}\sigma\setminus\{0\}$**.

### Q30

**III.3.b — Option M′, noyau de $\sigma$**

> [!INDICATION]
> Remplacer chaque $B_k$ par son expression à l’aide de $P$. Déplacer le dernier facteur commun hors de la somme, puis reconnaître l’un des endomorphismes de III.2.

#### Solution

Pour tout $k$, on a $B_k=P^{-1}A_kP$. En reportant dans la somme définissant $\sigma$,

$$
\sigma(X)P^{-1}=\rho(XP^{-1}).
$$

La formule de III.2.d et l’inversibilité de $P$ donnent

$$
\boxed{\ker\sigma=\{X\in\mathcal A:\operatorname{Tr}(XP^{-1})=0\}}.
$$

> [!METHODE]
> La similitude réalisée par $P$ réduit la transformation mixte à la transformation $\rho$. On obtient même toute l’application par cette substitution.
>
> $\sigma(X)=4\operatorname{Tr}(XP^{-1})P$. Le noyau est un hyperplan parce que cette forme linéaire est non nulle, comme on le voit en l’évaluant en $P$.

### Q31

**III.4.a — Option M′, conjugaison complexe des $H_p$**

> [!INDICATION]
> Repérer les matrices $H_p$ dont les coefficients changent de signe par conjugaison complexe. Chercher un produit de générateurs pour lequel les nombres d’échanges reproduisent exactement ce comportement.

#### Solution

Les matrices $H_1,H_2,H_3$ sont réelles et $H_4$ est imaginaire pure. Prenons $U=H_1H_2H_3$. Chacun de ses trois facteurs commute avec le produit, car le traverser demande deux échanges avec d’autres facteurs. Faire passer $H_4$ à travers le produit exige trois échanges et donne donc $H_4U=-UH_4$.

Chaque $H_p$ a deux valeurs propres $-1$ et deux valeurs propres $1$, comptées avec multiplicité. Ainsi $\det H_p=1$, d’où $\det U=1$. De plus, $U$ est réelle et $U^2=-I$ par les trois échanges nécessaires pour réduire le carré. Par les relations de commutation précédentes,

$$
\boxed{\overline{H_p}=U^{-1}H_pU}.
$$

### Q32

**III.4.b — Option M′, conjugaison complexe des $A_p$**

> [!INDICATION]
> Exprimer $A_p$ en fonction de $H_p$, puis conjuguer chaque facteur. Garder l’ordre des facteurs et regrouper les matrices entourant $A_p$.

> [!INDICATION]
> Dans le produit de la matrice obtenue avec sa conjuguée, simplifier d’abord les facteurs en $Q$. Examiner la réalité et le carré du produit de générateurs utilisé en III.4.a.

#### Solution

On a $A_p=QH_pQ^{-1}$. En conjuguant les coefficients puis en utilisant III.4.a, on obtient

$$
\overline{A_p}=\overline Q\,U^{-1}Q^{-1}A_pQU(\overline Q)^{-1}.
$$

On peut donc prendre

$$
\boxed{V=QU(\overline Q)^{-1}}.
$$

Comme $\det U=1$, $\det V$ est le quotient de $\det Q$ par son conjugué. Son module vaut $1$. Enfin $\overline U=U$, donc

$$
V\overline V=QU^2Q^{-1}.
$$

$$
\boxed{V\overline V=-I}.
$$

> [!PIEGE]
> La conjugaison complexe laisse l’ordre des facteurs intact. La transposition et l’adjonction renversent cet ordre. La simplification de $V\overline V$ dépend du choix de $(\overline Q)^{-1}$ comme facteur droit de $V$.

### Q33

**III.4.c — Option M′, cas hermitien**

> [!INDICATION]
> Prendre les adjointes dans la relation de similitude et comparer les deux relations. Chercher une matrice qui commute avec tous les générateurs et utiliser la description de leur commutant.

> [!INDICATION]
> Exploiter la positivité et le déterminant du produit avec l’adjointe. Pour la transposée, combiner ensuite la relation obtenue avec $V\overline V$ de III.4.b.

#### Solution

Notons $X^*$ l’adjointe de $X$. Si $A_p$ est hermitienne, $\overline{A_p}$ l’est aussi. En prenant l’adjointe de $\overline{A_p}=V^{-1}A_pV$, on obtient

$$
\overline{A_p}=V^*A_p(V^*)^{-1}.
$$

La comparaison avec la formule initiale montre que $VV^*$ commute avec tous les $A_p$. D’après II.2.c, $VV^*=cI$. Comme $V$ est inversible, $VV^*$ est hermitienne définie positive, donc $c>0$. Par $|\det V|=1$, on a $c^4=1$, d’où $c=1$. Ainsi

$$
\boxed{V=(V^*)^{-1}}.
$$

De $V\overline V=-I$, on tire alors $\overline V=-V^*$. En conjuguant,

$$
\boxed{V^{\mathsf T}=-V}.
$$

Enfin, chaque $H_p$ est hermitienne par sa forme par blocs. En prenant l’adjointe de $H_p=Q^{-1}A_pQ$ et en comparant avec la relation initiale, on voit que $QQ^*$ commute avec les $A_p$. Ainsi $QQ^*=dI$ avec $d>0$. Remplacer $Q$ par $Q/\sqrt d$ préserve les similitudes et rend $Q$ unitaire.

> [!METHODE]
> Pour un changement de base entre deux familles hermitiennes, le produit du changement de base et de son adjointe commute avec la famille de départ. Quand son commutant est scalaire, la positivité permet de normaliser ce produit à l’identité en divisant par un scalaire réel positif.

## Partie IV

**Rappel de cours.** Les lignes d’une matrice orthogonale forment une base orthonormée. La règle de la chaîne fait intervenir les coefficients $t_{q,p}$ de $T$ (dérivée de la coordonnée d’arrivée $q$ par rapport à la coordonnée de départ $p$) ; ses lignes n’apparaissent qu’au regroupement en $C_q$. Les dérivées partielles mixtes d’une fonction lisse commutent, y compris pour une fonction à valeurs matricielles, en appliquant le théorème de Schwarz coefficient par coefficient.

### Q34

**IV.1.a — Relations vérifiées par les $C_p$**

> [!INDICATION]
> Développer l’anticommutateur des deux combinaisons linéaires. Après regroupement, reconnaître le produit scalaire de deux lignes de la matrice orthogonale.

#### Solution

Les relations des générateurs se résument en

$$
A_rA_s+A_sA_r=2\delta_{rs}I.
$$

Comme $C_p=\sum_{r=1}^4 t_{p,r}A_r$, on développe et on applique cette relation.

$$
C_pC_q+C_qC_p=2\left(\sum_{r=1}^4 t_{p,r}t_{q,r}\right)I.
$$

Les lignes de $T$ sont orthonormées, si bien que la somme vaut $\delta_{pq}$. **En prenant $p=q$, on obtient $C_p^2=I$. Pour $p\ne q$, on obtient $C_pC_q+C_qC_p=0$.**

> [!METHODE]
> Pour des vecteurs réels $u,v$, le même calcul donne l’anticommutateur de $\sum u_pA_p$ et $\sum v_pA_p$ en fonction de leur produit scalaire. Les relations algébriques des générateurs codent ainsi la géométrie euclidienne utilisée dans cette partie.

### Q35

**IV.1.b — Similitude simultanée**

> [!INDICATION]
> Vérifier quels objets jouent le rôle de la seconde famille dans le théorème démontré à la partie III. Repérer la conclusion qui fournit simultanément les quatre similitudes.

#### Solution

Les $C_p$ satisfont aux hypothèses imposées aux $B_p$ dans la partie III. On applique III.2.d pour l’option P′, ou III.3.a pour l’option M′. **Il existe une matrice inversible $R$ telle que, pour tout $p$, $C_p=R^{-1}A_pR$.**

### Q36

**IV.2 — Passage de $E_2$ à $E_1$**

> [!INDICATION]
> Introduire un opérateur qui ne prend que les dérivées spatiales. Calculer son carré en associant les termes dont les deux indices sont permutés.

> [!INDICATION]
> Appliquer le même opérateur à l’égalité $E_2$. Justifier qu’il commute avec la dérivation selon la variable $x_0$.

#### Solution

Pour une fonction matricielle lisse, notons $\partial_p$ la dérivation selon $x_p$ et posons $D=\sum_{p=1}^4 A_p\partial_p$, avec multiplication matricielle à gauche. On a $\partial_p\partial_q=\partial_q\partial_p$ par le théorème de Schwarz, d’où

$$
D^2=\sum_{p=1}^4 A_p^2\partial_p^2+\sum_{p<q}(A_pA_q+A_qA_p)\partial_p\partial_q.
$$

Par les relations des générateurs, $D^2=\sum_{p=1}^4\partial_p^2$. Si $\Phi$ vérifie $E_2$, on a $D\Phi=\partial_0\Phi$. Les coefficients étant constants, $D$ commute avec $\partial_0$. En appliquant $D$ à $E_2$, on obtient

$$
\boxed{\sum_{p=1}^4\partial_p^2\Phi=\partial_0^2\Phi}.
$$

C’est l’équation $E_1$ sur $\Omega$.

> [!PIEGE]
> Les termes mixtes de $D^2$ disparaissent par deux mécanismes. Les dérivées mixtes sont égales dans les deux ordres grâce à la régularité de $\Phi$. Les coefficients matriciels qui leur sont associés s’annulent par anticommutation.

### Q37

**IV.3 — Changement orthogonal des variables spatiales**

> [!INDICATION]
> Écrire les composantes de $\Theta(x)$ dans la base canonique. Dans la règle de la chaîne, marquer la coordonnée d’arrivée que l’on dérive à l’intérieur de $\Phi$ et la coordonnée de départ dont on prend la dérivée.

> [!INDICATION]
> Dans la double somme ainsi obtenue, sommer sur l’indice de départ pour faire apparaître les $C_q$. Utiliser la similitude de IV.1.b tout en gardant la multiplication par $R^{-1}$ du bon côté.

#### Solution

Soient $\Theta=\operatorname{diag}(1,T)$ et $\Psi=R^{-1}(\Phi\circ\Theta)$. La fonction $\Psi$ est lisse sur l’ouvert $\Theta^{-1}(\Omega)$. La règle de la chaîne donne, pour $p\ge1$,

$$
\partial_p\Psi=R^{-1}\sum_{q=1}^4 t_{q,p}(\partial_q\Phi)\circ\Theta.
$$

$$
\partial_0\Psi=R^{-1}(\partial_0\Phi)\circ\Theta.
$$

On somme la première relation après multiplication à gauche par $A_p$. Comme $\sum_p t_{q,p}A_p=C_q$, on obtient

$$
D\Psi=\sum_{q=1}^4 C_qR^{-1}\bigl((\partial_q\Phi)\circ\Theta\bigr).
$$

Or $C_qR^{-1}=R^{-1}A_q$, donc

$$
D\Psi=R^{-1}(D\Phi)\circ\Theta.
$$

Puisque $\Phi$ vérifie $E_2$, le membre de droite vaut $R^{-1}(\partial_0\Phi)\circ\Theta$, soit $\partial_0\Psi$. **La fonction $\Psi$ vérifie donc $E_2$ sur $\Theta^{-1}(\Omega)$.**

> [!METHODE]
> Dans la règle de la chaîne, $t_{q,p}$ est la dérivée de la coordonnée d’arrivée d’indice $q$ par rapport à la coordonnée de départ d’indice $p$. En sommant en $p$, on parcourt la ligne $q$ de $T$. Cela retrouve le $C_q$ de IV.1 avec la convention exacte de l’énoncé.

## Bilan

- **Réduction et symétries (I).** S’entraîner à lire les multiplicités à partir de la trace et à utiliser l’anticommutation sur un espace propre. Le passage aux symétries de Q7 réutilise la décomposition qui justifie la diagonalisation.
- **Base de monômes (II).** Compter les échanges, éliminer les indices qui apparaissent deux fois, puis prendre la trace. Le calcul de Q14 donne un procédé de détermination des coordonnées que l’on retrouve dans la trace d’endomorphisme de Q28.
- **Similitude simultanée (III).** Suivre les indices dans la somme qui construit l’entrelaceur. Refaire le passage de la trace non nulle à l’inversibilité en Q23 ou Q27. Pour l’option M′, savoir déduire le rang d’un multiple de projecteur et manier séparément conjugaison, transposition et adjonction.
- **Équations différentielles (IV).** Regrouper les termes mixtes dans le carré de l’opérateur spatial. Pour un changement de variables, écrire les dérivées du nouvel argument avant de réorganiser la somme. Les questions Q34 et Q37 utilisent les mêmes combinaisons de générateurs à deux étapes différentes.
