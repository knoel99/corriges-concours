# X P prime — Deuxième composition de mathématiques 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie l’exponentielle matricielle, puis les produits de matrices réelles symétriques définies positives. Les parties I à IV traitent successivement de l’exponentielle, des propriétés de stabilité et des produits de deux facteurs, des produits de trois facteurs, puis de ceux de quatre et cinq facteurs.

Les premiers calculs se font sur $\mathbb C$, car une matrice réelle peut avoir des valeurs propres complexes. À partir de la partie II, l’outil central est le théorème spectral réel. La similitude sert à transporter la diagonalisation, tandis que la congruence transporte les propriétés de la forme quadratique.

Q1 a), Q4, Q6 et Q8 sont des points d’entrée courts. Soignez Q7 à Q11, car leurs conclusions justifient la plupart des étapes suivantes. Gardez du temps pour les calculs de Q14 et Q16 ainsi que pour le traitement des scalaires dans les deux dernières questions.

On note $I_n$ la matrice identité. Le groupe $\mathcal G$ réunit les matrices réelles à déterminant strictement positif. On note $\mathcal S$ l’ensemble des matrices réelles symétriques et $\mathcal D$ celui des matrices réelles symétriques définies positives.

Pour tout entier strictement positif $m$, on note $\mathcal D_m$ l’ensemble des produits d’au plus $m$ facteurs symétriques définis positifs.

On note $\mathcal E$ le sous-ensemble de $\mathcal G$ formé des matrices ayant une direction strictement positive. Pour une matrice $A$, cela signifie qu’il existe un vecteur réel $X$ tel que $X^{\mathsf T}AX>0$.

## Partie I

La trigonalisation donne accès au spectre de l’exponentielle, puis le théorème spectral permet de construire et d’inverser l’exponentielle sur les matrices symétriques.

### Q1

> [!INDICATION]
> Appliquez le changement de base à une somme partielle de la série.

> [!INDICATION]
> Dans une base qui triangularise $A$, suivez la diagonale des puissances. Pour le déterminant, pensez au produit des valeurs propres avec leurs multiplicités.

#### Solution

**a)** Pour tout $k\geq 0$, on a $(P^{-1}AP)^k=P^{-1}A^kP$. Le passage à la limite dans les sommes partielles donne

$$\boxed{\exp(P^{-1}AP)=P^{-1}\exp(A)P}$$

**b)** Sur $\mathbb C$, choisissons une matrice triangulaire supérieure $T$ semblable à $A$. Ses termes diagonaux $\lambda_1,\ldots,\lambda_n$ sont les valeurs propres de $A$, comptées avec multiplicité algébrique.

Pour $k\geq 1$, la matrice $T^k$ est triangulaire supérieure et sa diagonale est formée des $\lambda_i^k$. À l’ordre zéro, on prend l’identité. Ainsi $\exp(T)$ est triangulaire supérieure et ses termes diagonaux sont $e^{\lambda_1},\ldots,e^{\lambda_n}$. Par a), **ces nombres sont les valeurs propres de $\exp(A)$, comptées avec multiplicité algébrique.**

**c)** Si $A$ est réelle, toutes les sommes partielles sont réelles, donc $\exp(A)$ l’est aussi. Le produit des valeurs propres et la somme des valeurs propres de $A$ donnent

$$\det(\exp(A))=\exp(\operatorname{tr} A)$$

La trace est réelle, donc ce déterminant est strictement positif et **$\exp(A)\in\mathcal G$.**

> [!METHODE]
> Pour suivre le spectre d’une série matricielle, la trigonalisation suffit. Les occurrences sur la diagonale d’une matrice triangulaire comptent les multiplicités algébriques, même si les sous-espaces propres sont de dimension inférieure.

### Q2

> [!INDICATION]
> Fixez une valeur propre négative de l’exponentielle et rassemblez les valeurs propres de $A$ qui peuvent la produire.

> [!INDICATION]
> Exploitez la conjugaison complexe dans le polynôme caractéristique d’une matrice réelle.

#### Solution

Fixons une valeur propre négative $\mu$ de $\exp(A)$ pour $A$ réelle. Par Q1, sa multiplicité algébrique est la somme de celles des valeurs propres $\lambda$ de $A$ telles que $e^\lambda=\mu$.

L’exponentielle d’un réel étant positive, seules des valeurs propres non réelles contribuent à cette somme. Puisque $\mu$ est réel, le conjugué de $\lambda$ a lui aussi pour exponentielle $\mu$. Le polynôme caractéristique de $A$ est réel, donc les valeurs propres qui contribuent se regroupent en paires distinctes $\lambda,\overline\lambda$ de même multiplicité. **La multiplicité algébrique de chaque valeur propre réelle strictement négative de $\exp(A)$ est paire.**

Plusieurs paires conjuguées peuvent produire le même $\mu$. Par exemple, les imaginaires purs $i\pi$ et $3i\pi$ ont la même exponentielle scalaire. Pour comptabiliser la multiplicité de $\mu$, on prend toutes ces paires et on additionne leurs contributions.

> [!PIEGE]
> La parité se vérifie pour chaque valeur propre négative prise séparément. Deux valeurs propres négatives distinctes et simples violent la condition, même si leur produit est positif.

### Q3

> [!INDICATION]
> Cherchez une périodicité de l’exponentielle sur un plan. Une matrice dont le carré vaut $-I_2$ permet de reconnaître les séries trigonométriques.

> [!INDICATION]
> Pour la surjectivité, construisez une matrice diagonale dans $\mathcal G$ dont une valeur propre contredit la condition de Q2. Examinez séparément la dimension $1$.

#### Solution

En dimension $1$, l’application est l’exponentielle réelle usuelle, **bijective** de $\mathbb R$ sur $]0,+\infty[$.

Supposons $n\geq 2$. Posons

$$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

Comme $J^2=-I_2$, les termes d’ordre pair et impair de la série donnent

$$\exp(tJ)=\cos(t)I_2+\sin(t)J$$

En effet, $J^{2k}=(-1)^k I_2$. On obtient la puissance impaire suivante en multipliant cette expression par $J$. Les coefficients scalaires sommés sont ceux de $\cos t$ et de $\sin t$.

Dans une matrice diagonale par blocs, chaque puissance se calcule bloc par bloc.

La matrice diagonale par blocs de bloc $2\pi J$ et de complément nul est distincte de la matrice nulle. Leurs exponentielles valent toutes deux $I_n$. L’application **n’est pas injective**.

La matrice $\operatorname{diag}(-1,-2,1,\ldots,1)$ a pour déterminant $2$. Chacune de ses valeurs propres négatives a multiplicité $1$, ce qui l’exclut de l’image d’après Q2. L’application **n’est pas surjective**.

### Q4

> [!INDICATION]
> Développez d’abord $A^2$, puis passez à une puissance d’ordre quelconque. Distinguez le terme d’ordre zéro.

#### Solution

Écrivons $A=\sum_{i=1}^m\lambda_i P_i$. L’idempotence et l’annulation des produits croisés donnent, pour $k\geq 1$,

$$A^k=\sum_{i=1}^m\lambda_i^kP_i$$

En conservant $I_n$ comme terme d’ordre zéro de la série, on obtient

$$\boxed{\exp(A)=I_n+\sum_{i=1}^m(e^{\lambda_i}-1)P_i}$$

> [!PIEGE]
> L’orthogonalité utilisée ici est l’annulation de $P_iP_j$ pour $i\ne j$. L’énoncé autorise que $\sum_i P_i$ diffère de $I_n$. Dans le noyau commun des projecteurs, $A$ envoie les vecteurs sur zéro et $\exp(A)$ les fixe grâce au terme d’ordre zéro.

### Q5

> [!INDICATION]
> Appliquez Q4 aux projecteurs spectraux de la matrice symétrique. Pour construire un antécédent, inversez l’exponentielle sur les valeurs propres.

> [!INDICATION]
> Pour l’unicité, retrouvez les sous-espaces propres de l’antécédent à partir de ceux de la donnée.

#### Solution

Pour $A\in\mathcal S$, notons $P_\lambda$ les projecteurs orthogonaux sur ses sous-espaces propres, pour les valeurs propres distinctes $\lambda$. Le théorème spectral donne $A=\sum_\lambda\lambda P_\lambda$ et $\sum_\lambda P_\lambda=I_n$. La Q4 fournit

$$\exp(A)=\sum_\lambda e^\lambda P_\lambda$$

Cette matrice est réelle symétrique et ses valeurs propres sont strictement positives. De plus, les sous-espaces propres de $\exp(A)$ sont exactement ceux de $A$, puisque l’exponentielle réelle est injective.

Réciproquement, pour $C\in\mathcal D$, notons $Q_\mu$ ses projecteurs spectraux orthogonaux. La matrice suivante est symétrique et son exponentielle vaut $C$ d’après Q4.

$$A=\sum_{\mu}(\ln\mu)Q_\mu$$

Tout antécédent symétrique de $C$ doit agir sur le sous-espace propre associé à $\mu$ par le scalaire $\ln\mu$. Cette formule détermine donc l’antécédent de façon unique. **L’exponentielle induit une bijection de $\mathcal S$ sur $\mathcal D$.**

> [!METHODE]
> Le projecteur orthogonal est déterminé par le sous-espace propre. Sur celui associé à $\mu$, le logarithme agit par multiplication par $\ln\mu$, dans toute base. Une valeur propre multiple ne crée donc aucune liberté dans le choix de l’antécédent.

## Partie II

Toutes les matrices considérées sont désormais réelles.

La partie II combine le théorème spectral et les changements de base pour raccourcir des produits. Pour une matrice symétrique $S$ de valeurs propres $\lambda_1,\ldots,\lambda_n$, prenons une base orthonormée de vecteurs propres. Si $X$ a pour coordonnées $x_i$ dans cette base, alors

$$X^{\mathsf T}SX=\sum_{i=1}^n\lambda_i x_i^2$$

En testant les vecteurs de base, on retrouve la caractérisation de $\mathcal D$ par la positivité stricte de cette forme sur chaque vecteur non nul.

### Q6

> [!INDICATION]
> Calculez la transposée et le déterminant de $P^{\mathsf T}AP$. Pour les inégalités, traduisez la congruence en changement de variable dans la forme quadratique.

#### Solution

Soit $P$ inversible et posons $C=P^{\mathsf T}AP$. Si $A$ est symétrique, $C$ l’est par transposition. On a

$$\det C=(\det P)^2\det A$$

Ainsi le signe du déterminant est préservé. D’autre part, pour tout vecteur $X$,

$$X^{\mathsf T}CX=(PX)^{\mathsf T}A(PX)$$

Comme $X\mapsto PX$ est bijective, l’existence d’un vecteur donnant une valeur strictement positive est préservée. Il en va de même de la positivité stricte pour tout vecteur non nul, qui caractérise les éléments de $\mathcal D$ parmi les matrices symétriques par le théorème spectral. **Les quatre ensembles sont stables par congruence.**

> [!METHODE]
> La congruence remplace l’argument de la forme quadratique via la bijection $X\mapsto PX$. La similitude traduit un changement de base d’un endomorphisme et préserve le polynôme caractéristique. Lorsque $P$ est orthogonale, les deux expressions coïncident puisque $P^{\mathsf T}=P^{-1}$.

### Q7

> [!INDICATION]
> Insérez la transposée de $P$ et son inverse entre deux facteurs consécutifs. Repérez la congruence utilisée pour chaque facteur.

> [!INDICATION]
> Dans le produit impair, isolez le premier facteur et utilisez a) sur les suivants.

#### Solution

**a)** On complète tout produit d’au plus $2m$ facteurs par des identités, de sorte qu’il s’écrit $A=A_1\cdots A_{2m}$ avec $A_i\in\mathcal D$. Pour $P$ inversible,

$$P^{-1}AP=\prod_{i=1}^m \Bigl[\bigl(P^{-1}A_{2i-1}(P^{-1})^{\mathsf T}\bigr)\bigl(P^{\mathsf T}A_{2i}P\bigr)\Bigr]$$

Les deux matrices de chaque paire sont congruentes aux facteurs initiaux, par $(P^{-1})^{\mathsf T}$ et $P$ respectivement. Elles appartiennent donc à $\mathcal D$ par Q6. **$\mathcal D_{2m}$ est stable par similitude.**

**b)** On complète de même le produit à $2m+1$ facteurs. Alors

$$P^{\mathsf T}AP=(P^{\mathsf T}A_1P)(P^{-1}(A_2\cdots A_{2m+1})P)$$

Le premier facteur appartient à $\mathcal D$ par Q6 et le second à $\mathcal D_{2m}$ par a). **$\mathcal D_{2m+1}$ est stable par congruence.**

Chaque paire de a) a pour produit $P^{-1}A_{2i-1}A_{2i}P$, puisque $(P^{-1})^{\mathsf T}P^{\mathsf T}=I_n$. La multiplication des paires fait ensuite disparaître les $PP^{-1}$ intermédiaires. Dans b), le $P$ restant à droite est rattaché au produit pair sous forme de similitude. La stabilité de $\mathcal D_1=\mathcal D$ par congruence découle déjà de Q6.

### Q8

> [!INDICATION]
> Sur une diagonale strictement positive, la recherche d’un carré se fait coefficient par coefficient. Transportez la construction dans une base orthonormée de vecteurs propres.

#### Solution

Pour $A\in\mathcal D$, le théorème spectral donne une matrice orthogonale $U$ telle que

$$A=U\operatorname{diag}(\lambda_1,\ldots,\lambda_n)U^{\mathsf T}$$

Chaque $\lambda_i$ est strictement positif. En posant

$$\boxed{B=U\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})U^{\mathsf T}}$$

on obtient **$B\in\mathcal D$ et $B^2=A$.**

Les racines carrées choisies sont strictement positives. Ainsi $B$ est inversible et $B^{-1}$ est symétrique. Ces deux propriétés permettent d’employer cette racine dans les deux types de transformation de Q9.

### Q9

> [!INDICATION]
> Commencez par écrire $A_1$ comme un carré. Choisissez une transformation qui en absorbe une moitié.

> [!INDICATION]
> Comptez les facteurs restants et utilisez la stabilité correspondant à leur parité.

#### Solution

**a)** Soit $A=A_1\cdots A_{2m}$, en complétant par des identités au besoin. Écrivons $A_1=B^2$ avec $B\in\mathcal D$ par Q8. Alors

$$B^{-1}AB=B(A_2\cdots A_{2m})B$$

Comme $B$ est symétrique, le membre de droite est congruent à $A_2\cdots A_{2m}$. Ce produit appartient à $\mathcal D_{2m-1}$.

La stabilité par congruence de cet ensemble vient de Q7 b) si $m\geq 2$ et de Q6 si $m=1$. **$A$ est semblable à un élément de $\mathcal D_{2m-1}$.**

**b)** Soit $A=A_1\cdots A_{2m+1}$, avec $A_1=B^2$ comme précédemment. On a

$$B^{-1}AB^{-1}=B(A_2\cdots A_{2m+1})B^{-1}$$

Le membre de gauche est congruent à $A$ puisque $B^{-1}$ est symétrique. Le membre de droite appartient à $\mathcal D_{2m}$ par Q7 a). **$A$ est congruente à un élément de $\mathcal D_{2m}$.**

> [!METHODE]
> La première transformation laisse un $B$ de chaque côté du produit restant, ce qui donne une congruence. La seconde laisse un $B$ à gauche et son inverse à droite, ce qui donne une similitude. Après avoir retiré $A_1$, comptez les facteurs pour savoir quelle stabilité s’applique.

### Q10

> [!INDICATION]
> Utilisez la racine carrée de $A$ fournie par Q8. Cherchez une matrice semblable à $AB$ dans laquelle $B$ est encadrée par deux facteurs identiques.

#### Solution

**a)** Prenons $C\in\mathcal D$ tel que $C^2=A$. Alors

$$C^{-1}(AB)C=CBC$$

La matrice $CBC$ est symétrique. Elle est diagonalisable sur $\mathbb R$ par le théorème spectral, donc **$AB$ est diagonalisable sur $\mathbb R$.**

**b)** Par similitude, $AB$ et $CBC$ ont les mêmes valeurs propres. La condition cherchée équivaut donc à $CBC\in\mathcal D$.

Or $CBC$ et $B$ sont congruentes. Par Q6, **les valeurs propres de $AB$ sont toutes strictement positives si et seulement si $B\in\mathcal D$.**

La preuve s’appuie sur les deux propriétés de $CBC$. Son spectre est celui de $AB$ grâce à la similitude. Sa forme quadratique prend les mêmes valeurs que celle de $B$, puisque $C$ est inversible. Le théorème spectral relie ces deux informations parce que $CBC$ est symétrique.

### Q11

> [!INDICATION]
> Pour le sens réciproque, choisissez une matrice diagonale représentative et appliquez la stabilité de Q7 a).

#### Solution

Tout élément de $\mathcal D_2$ s’écrit avec deux facteurs, en prenant l’identité pour second facteur au besoin. On l’écrit donc $AB$ avec $A,B\in\mathcal D$. Par Q10, ce produit est diagonalisable et son spectre est strictement positif.

Réciproquement, toute matrice réelle diagonalisable à spectre strictement positif est semblable sur $\mathbb R$ à une matrice diagonale de $\mathcal D$. Si la diagonalisation est donnée sur $\mathbb C$, on prend une base réelle de chaque noyau de $A-\lambda I_n$. La même famille est une base du noyau complexe, car on peut séparer les parties réelle et imaginaire dans cette équation.

La stabilité par similitude de $\mathcal D_2$ donnée par Q7 a) fournit la réciproque. **$\mathcal D_2$ est exactement l’ensemble des matrices réelles diagonalisables à spectre strictement positif.**

On peut lire une factorisation dans la preuve de Q7 a). Pour une diagonale $D$ à coefficients strictement positifs et une matrice inversible $P$, on a

$$P^{-1}DP=\bigl(P^{-1}D(P^{-1})^{\mathsf T}\bigr)\bigl(P^{\mathsf T}P\bigr)$$

Le premier facteur est congruent à $D$ et le second à $I_n$. On obtient ainsi les deux facteurs à partir d’une diagonalisation.

## Partie III

La présence d’une direction positive fournit une condition nécessaire pour avoir trois facteurs. En dimension $2$, on établit la réciproque par une congruence qui conduit à une matrice triangulaire à spectre simple et positif.

### Q12

> [!INDICATION]
> Essayez un vecteur propre dans la forme quadratique pour un produit de deux facteurs. Pour trois facteurs, réduisez d’abord la longueur du produit.

#### Solution

Pour $A\in\mathcal D_2$, Q11 donne un vecteur propre réel non nul $X$ associé à une valeur propre $\lambda>0$. Alors

$$X^{\mathsf T}AX=\lambda\lVert X\rVert^2$$

Ce nombre est strictement positif, donc **$\mathcal D_2\subseteq\mathcal E$.** Par Q9 b) appliquée avec $m=1$, tout élément de $\mathcal D_3$ est congruent à un élément de $\mathcal D_2$. Comme $\mathcal E$ est stable par congruence, **$\mathcal D_3\subseteq\mathcal E$.**

Écrivons le représentant à deux facteurs sous la forme $M=P^{\mathsf T}AP$. Si $Y$ donne une valeur positive pour $M$, alors $X=PY$ fournit la même valeur pour la matrice initiale. Ce changement de variable transfère directement le signe de la forme quadratique.

### Q13

> [!INDICATION]
> Utilisez le représentant à deux facteurs de Q9 b). Suivez la symétrie et la positivité au cours des congruences.

#### Solution

L’inclusion $\mathcal D\subseteq\mathcal D_3\cap\mathcal S$ résulte des définitions. Réciproquement, soit $A\in\mathcal D_3\cap\mathcal S$. Par Q9 b), $A$ est congruente à une matrice $M\in\mathcal D_2$.

Par Q6, $M$ est symétrique. Par Q11, son spectre est strictement positif, donc $M\in\mathcal D$. Par stabilité de $\mathcal D$ par congruence, on obtient

$$\boxed{\mathcal D_3\cap\mathcal S=\mathcal D}$$

> [!PIEGE]
> Le spectre strictement positif est établi sur le représentant symétrique $M$. Pour revenir à $A$, invoquez la stabilité de $\mathcal D$ par congruence. Les valeurs propres individuelles peuvent changer lors de cette opération.

### Q14

> [!INDICATION]
> Décomposez $A$ en parties symétrique et antisymétrique. Demandez-vous laquelle intervient dans $X^{\mathsf T}AX$.

> [!INDICATION]
> Pour triangulariser la matrice de a), annulez le coefficient supérieur droit par le choix de $t$. Examinez ensuite comment $u$ et le déterminant contrôlent les deux termes diagonaux.

#### Solution

**a)** Soit $A\in\mathcal E$ en dimension $2$. Écrivons $A=S+K$, où $S=(A+A^{\mathsf T})/2$ et $K=(A-A^{\mathsf T})/2$.

Pour tout $X$, $X^{\mathsf T}KX=0$ puisque $K^{\mathsf T}=-K$. La partie symétrique $S$ a donc une direction strictement positive et au moins une valeur propre strictement positive.

Une matrice orthogonale $U$ diagonalise $S$ par congruence. Comme $U^{\mathsf T}KU$ est antisymétrique, on obtient

$$U^{\mathsf T}AU=\begin{pmatrix}x&y\\-y&z\end{pmatrix}$$

Pour un vecteur $V$ de coordonnées $\xi,\eta$ dans le plan de la matrice affichée, la forme quadratique vaut

$$V^{\mathsf T}(U^{\mathsf T}AU)V=x\xi^2+z\eta^2$$

**Au moins l’un de $x,z$ est strictement positif.**

**b)** Soit $M$ la matrice obtenue et supposons $x>0$. Avec

$$P=\begin{pmatrix}u&t\\0&1\end{pmatrix}$$

le calcul donne

$$P^{\mathsf T}MP=\begin{pmatrix}xu^2&u(xt+y)\\u(xt-y)&xt^2+z\end{pmatrix}$$

Posons $t=-y/x$ et $c=z+y^2/x$. On a $c=\det(M)/x$, donc $c>0$. Avec $u=\sqrt{2c/x}$, $P$ est inversible et

$$\boxed{P^{\mathsf T}MP=\begin{pmatrix}2c&0\\-2uy&c\end{pmatrix}}$$

Les deux termes diagonaux sont strictement positifs et distincts.

> [!METHODE]
> Choisissez d’abord $t$ en résolvant l’équation linéaire sur le terme supérieur droit. Le déterminant et $x>0$ garantissent ensuite le signe du second terme diagonal. Le paramètre $u$ permet de donner au premier une valeur positive différente.

**c)** Si nécessaire, on permute les deux axes en a) pour avoir $x>0$. La matrice obtenue en b) est triangulaire et possède deux valeurs propres réelles strictement positives et distinctes. Elle est donc diagonalisable et appartient à $\mathcal D_2$ par Q11.

Puisque $\mathcal D_3$ contient $\mathcal D_2$ et est stable par congruence, $A\in\mathcal D_3$. Avec Q12, cela donne **$\mathcal D_3=\mathcal E$ en dimension $2$.**

## Partie IV

On utilise le résultat admis par l’énoncé en dimension quelconque. Tout élément non symétrique de $\mathcal E$ appartient à $\mathcal D_3$.

La dernière partie utilise cette implication pour construire, par similitude, un représentant de la classe ayant une direction positive. L’exclusion des scalaires strictement négatifs repose sur la caractérisation spectrale à deux facteurs.

### Q15

> [!INDICATION]
> Regroupez les facteurs deux par deux. L’hypothèse impose une relation entre les deux blocs, à confronter à leurs spectres.

#### Solution

Supposons $-I_n\in\mathcal D_4$. En groupant les quatre facteurs par paires, après avoir complété par des identités au besoin, écrivons $-I_n=AB$ avec $A,B\in\mathcal D_2$. Alors $B=-A^{-1}$.

Par Q11, le spectre de $A$ est strictement positif, donc celui de $B$ est strictement négatif, en contradiction avec $B\in\mathcal D_2$. Ainsi **$-I_n\notin\mathcal D_4$.**

Prenons une base de vecteurs propres de $A$, de valeurs propres $\lambda_i>0$. Cette base diagonalise $-A^{-1}$, dont les valeurs propres sont les $-1/\lambda_i$. En dimension impaire, $-I_n$ est déjà exclue par son déterminant. L’argument spectral donne aussi l’exclusion en dimension paire, où le déterminant est positif.

### Q16

> [!INDICATION]
> Pour construire la base de a), cherchez un vecteur indépendant de son image. Que se passe-t-il si chaque droite est stable par $A$ ?

> [!INDICATION]
> Dans b), calculez d’abord le produit de droite. Dans c), utilisez les deux contraintes voulues pour choisir $t$ et prolongez le changement de base aux autres coordonnées.

> [!INDICATION]
> Pour d), utilisez le résultat admis sur $\mathcal E$ et la propriété de Q7 a). Traitez séparément les matrices scalaires.

#### Solution

**a)** Si toute droite était stable par $A$, on aurait $Ae_i=\lambda_i e_i$ dans la base canonique. La stabilité de la droite engendrée par $e_i+e_j$ force $\lambda_i=\lambda_j$ dès que les indices diffèrent. Il s’ensuivrait que $A$ est scalaire.

Si $A$ est non scalaire, il existe donc un vecteur $X$ tel que $(X,AX)$ soit libre. On complète cette famille en une base, dans laquelle **la première colonne de la matrice de $A$ est $e_2$.**

**b)** Posons $P_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}$.

Le produit de droite s’écrit

$$\begin{pmatrix}0&a\\1&b\end{pmatrix}P_t=\begin{pmatrix}0&a\\1&t+b\end{pmatrix}$$

La multiplication à gauche par $P_t^{-1}$ soustrait $t$ fois la seconde ligne à la première.

$$\boxed{P_t^{-1}\begin{pmatrix}0&a\\1&b\end{pmatrix}P_t=\begin{pmatrix}-t&a-bt-t^2\\1&b+t\end{pmatrix}}$$

**c)** Dans la base de a), le bloc supérieur gauche a la forme utilisée en b). Le changement de base de matrice $\operatorname{diag}(P_t,I_{n-2})$ le remplace par le bloc calculé en b), avec le seul bloc $P_t$ si $n=2$. On choisit $t<0$ et on écarte les au plus deux racines de $a-bt-t^2=1$. Le premier terme diagonal vaut alors $-t>0$ et les deux termes hors diagonale du bloc diffèrent. **La matrice obtenue est non symétrique et possède un terme diagonal strictement positif.**

La conclusion de c) se lit sur le seul bloc supérieur gauche. La transformation par blocs laisse ce calcul valable même si les autres coefficients de la matrice couplent les deux premières coordonnées au reste de l’espace.

**d)** Soit $A\in\mathcal G$. Si $A$ est non scalaire, la matrice semblable obtenue en c) a le même déterminant strictement positif. En évaluant sa forme quadratique sur $e_1$, on voit qu’elle appartient à $\mathcal E$.

Elle est non symétrique, donc appartient à $\mathcal D_3$ par le résultat admis. Comme $\mathcal D_3\subseteq\mathcal D_4$ et que $\mathcal D_4$ est stable par similitude, $A\in\mathcal D_4$.

Les multiples strictement positifs de $I_n$ appartiennent à $\mathcal D$.

Enfin, supposons que $-rI_n$ appartienne à $\mathcal D_4$ pour un réel $r>0$. En multipliant l’un de ses facteurs par $1/r$, on obtiendrait une factorisation de $-I_n$ interdite par Q15. Ainsi

$$\boxed{\mathcal D_4=\mathcal G\setminus(-\mathbb R_+^* I_n)}$$

En dimension impaire, les scalaires strictement négatifs sont déjà hors de $\mathcal G$.

> [!METHODE]
> L’évaluation sur $e_1$ utilise le terme diagonal rendu positif. Dans cette base, le signe du déterminant vient de la similitude. Ces deux données établissent l’appartenance à $\mathcal E$ avant d’invoquer le résultat admis.

### Q17

> [!INDICATION]
> Identifiez les matrices de $\mathcal G$ qui échappent à Q16 d). Pour chacune, cherchez à retirer un facteur de $\mathcal D$ afin que le produit restant change de nature.

#### Solution

Par Q16 d), seuls les éléments $A=-rI_n$ avec $r>0$ et $A\in\mathcal G$ restent à examiner. Dans ce cas $n$ est pair et $n\geq 2$.

Prenons $H=\operatorname{diag}(2,1,\ldots,1)$, qui appartient à $\mathcal D$. La matrice $H^{-1}A$ est dans $\mathcal G$ et elle est non scalaire, donc elle appartient à $\mathcal D_4$.

Comme $A=H(H^{-1}A)$, on a $A\in\mathcal D_5$. L’inclusion inverse vient de la multiplicativité du déterminant. Finalement,

$$\boxed{\mathcal D_5=\mathcal G}$$

Le premier terme diagonal de $H^{-1}A$ vaut $-r/2$ et les suivants valent $-r$. Cette différence rend la matrice non scalaire. En dimension paire, Q16 d) et cette construction établissent que cinq est le nombre minimal de facteurs pour les multiples strictement négatifs de l’identité.

## Bilan

L’exponentielle réalise une bijection entre matrices symétriques et matrices symétriques définies positives. Les produits d’au plus deux facteurs se caractérisent par la diagonalisation à spectre strictement positif. En dimension $2$, les produits d’au plus trois facteurs sont exactement les éléments de $\mathcal E$. En dimension quelconque, le résultat admis, Q12 et Q13 donnent

$$\mathcal D_3=(\mathcal E\setminus\mathcal S)\cup\mathcal D$$

Quatre facteurs suffisent pour les éléments de $\mathcal G$ autres que les multiples strictement négatifs de l’identité. Ces derniers, présents dans $\mathcal G$ en dimension paire, exigent cinq facteurs.

Pour retrouver les preuves à partir de leurs outils, reprenez Q4 et Q5 pour le calcul par projecteurs, Q6 à Q10 pour le passage entre similitude et congruence, puis Q14 et Q16 pour les changements de base en dimension $2$. Dans les deux calculs, repérez d’abord le coefficient à imposer et vérifiez ensuite que le paramètre choisi laisse le changement de base inversible. Le traitement des valeurs propres multiples en Q2 et Q5 repose, respectivement, sur le polynôme caractéristique et sur la décomposition en sous-espaces propres.
