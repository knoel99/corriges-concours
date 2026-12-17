# ENS MP — Mathématiques-informatique 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures est commune aux ENS de Paris, Lyon et Cachan pour la filière MP (groupe I). Les calculatrices sont interdites. Les algorithmes doivent être décrits en français. Les variables passent des entiers relatifs aux entiers naturels, puis le problème de Frobenius fait intervenir des points entiers et réels.

- **Partie 1**. L'algorithme d'Euclide mène à l'identité de Bézout et à une procédure de résolution dans $\mathbb Z$.
- **Partie 2**. L'ordre sur $\mathbb N^k$ permet de définir une base de solutions. L'algorithme $\operatorname{Transf}$ donne une méthode pour la calculer et cette partie se travaille indépendamment des autres.
- **Partie 3**. On cherche le plus grand entier qui échappe à la représentation par des coefficients naturels. Les congruences donnent une réponse pour deux générateurs et relient le cas général à un rayon couvrant.
- **Partie 4**. Une série entière dénombre les représentations. Un encadrement par des volumes fournit une borne inférieure pour le nombre de Frobenius.

Les questions 1.1, 1.4, 2.1, 2.8, 3.1 et 4.1 à 4.3 fournissent des points d'entrée directs. Les preuves de terminaison en Q2.5 et de minoration en Q3.8 méritent davantage de temps. Les deux premières questions de la partie 4 se traitent sans avoir fini la partie 3.

## Partie 1 — Résolution d’une équation linéaire dans $\mathbb Z$

**Rappel de cours.** Dans une division euclidienne, le reste est positif ou nul et strictement inférieur au diviseur positif. Remplacer un couple par le diviseur et le reste préserve ses diviseurs communs. Pour l'algorithme étendu, on suit en plus l'écriture de chaque terme dans la famille des coefficients initiaux.

Les questions 1.1 et 1.2 distinguent deux invariants liés. Le PGCD décide de la solvabilité et les coefficients de Bézout permettent de construire une solution. Q1.3 demande de conserver les deux informations au fil d'un même parcours.

### Q1.1

> [!INDICATION]
> Pour (a), suivez les diviseurs communs lors d'une seule division euclidienne.

> [!INDICATION]
> Pour (b), vérifiez que les deux mises à jour restent dans l'ensemble des combinaisons entières de $a$ et $b$.

#### Solution

**(a)** Pour chaque étape précédant l'arrêt, soit $q_n$ le quotient de la division euclidienne utilisée. Alors $u_{n+1}=v_n$ et

$$v_{n+1}=u_n-q_nv_n.$$

Les diviseurs communs de $u_n$ et $v_n$ sont exactement ceux de $u_{n+1}$ et $v_{n+1}$, car $u_n=v_{n+1}+q_nu_{n+1}$.

Les seconds termes diminuent strictement tant qu'ils sont non nuls. Au rang d'arrêt $N$, les diviseurs communs sont donc ceux de $u_N>0$ et de $0$. Leur plus grand élément positif est $u_N$.

$$\boxed{u_N=\operatorname{pgcd}(a,b)}$$

**(b)** Les termes initiaux $a$ et $b$ sont des combinaisons linéaires entières de $a$ et $b$. Les deux relations de récurrence préservent cette propriété. Ainsi, pour certains $p,q\in\mathbb Z$,

$$\boxed{u_N=ap+bq}$$

> [!METHODE]
> Un invariant se démontre en deux temps. Vérifiez-le à l'initialisation, puis justifiez les deux sens de l'équivalence après une mise à jour. Vous pourrez alors l'appliquer au couple final, qui contient une coordonnée nulle.

### Q1.2

> [!INDICATION]
> Comparez les valeurs que peuvent prendre les deux premiers termes à celles que peut prendre le terme de l'équation réduite.

> [!INDICATION]
> Dans un sens, utilisez la divisibilité par $a'$. Dans l'autre, utilisez une identité de Bézout.

#### Solution

Si $a_1,a_2$ ne sont pas tous deux nuls, on note $a'=\operatorname{pgcd}(a_1,a_2)$. Le résultat de Q1.1 fournit des entiers $p,q$ tels que

$$a'=pa_1+qa_2.$$

On applique Q1.1 aux valeurs absolues en rétablissant les signes. Lorsqu'un seul des deux coefficients est nul, l'identité s'obtient en prenant le signe du coefficient non nul. Toute solution de l'équation initiale donne une solution de l'équation réduite en gardant $x_3,\ldots,x_n$ et en posant

$$x'=\frac{a_1x_1+a_2x_2}{a'}.$$

Réciproquement, à partir d'une solution de l'équation réduite, prendre $x_1=px'$ et $x_2=qx'$ restitue le terme $a'x'$. Si les deux coefficients sont nuls, la réduction consiste à effacer les deux termes, ce qui revient à prendre $a'=0$.

Les diviseurs communs sont préservés par chaque réduction. En répétant la réduction, on aboutit à $dx=b$, où $d$ est le PGCD des coefficients si l'un d'eux est non nul. Dans ce cas, **l'équation est soluble dans $\mathbb Z$ si et seulement si $d$ divise $b$**. Si tous les coefficients sont nuls, elle est soluble exactement pour $b=0$.

### Q1.3

> [!INDICATION]
> Décidez quelles données garder après avoir traité un préfixe de la liste des coefficients.

> [!INDICATION]
> À chaque appel à $\operatorname{pgcd}_{\mathrm{et}}$, substituez au PGCD précédent la combinaison entière déjà calculée.

#### Solution

On prépare une liste de $n$ coefficients de Bézout, initialement nuls. Si tous les $a_i$ sont nuls, on renvoie le vecteur nul pour $b=0$ et « pas de solution » sinon. Dans les autres cas, on initialise $d$ à la valeur absolue du premier coefficient non nul et on place son signe à la position correspondante de la liste.

On parcourt les coefficients suivants en passant les zéros. Pour un coefficient non nul $a_i$, on appelle $\operatorname{pgcd}_{\mathrm{et}}$ sur $d$ et $|a_i|$. Si le résultat est $(d',p,q)$, alors

$$d'=pd+q|a_i|.$$

On multiplie les coefficients de Bézout déjà calculés par $p$, on place $q\operatorname{sgn}(a_i)$ à la position $i$ et on remplace $d$ par $d'$.

Ainsi $d$ reste le PGCD des coefficients parcourus et la liste fournit une combinaison de ces coefficients de valeur $d$.

En fin de parcours, si $d$ ne divise pas $b$, on renvoie « pas de solution ». Sinon on multiplie toute la liste par $b/d$ et on renvoie le vecteur obtenu. Cette multiplication donne une combinaison de valeur $b$, comme demandé.

> [!METHODE]
> Pour vérifier une description d'algorithme, identifiez le sens de chaque donnée après une itération. Ici, le produit scalaire de la liste et des coefficients déjà parcourus doit valoir le PGCD courant. Le remplacement de cette liste explique comment reconstituer la solution sans mémoriser tous les quotients euclidiens.

### Q1.4

> [!INDICATION]
> Essayez d'annuler une variable. Cherchez ensuite une petite combinaison des deux coefficients restants.

#### Solution

Le triplet demandé est donné par

$$\boxed{(x_1,x_2,x_3)=(1,0,-1)}$$

En effet, $10\cdot 1-15\cdot 0+7\cdot(-1)=3$.

## Partie 2 — Base des solutions dans $\mathbb N$ d’un système d’équations linéaires

**Rappel de cours.** L'ordre produit compare les vecteurs coordonnée par coordonnée. Un élément minimal d'une partie n'y domine strictement aucun autre élément. Dans $\mathbb N^k$, deux vecteurs sont parfois incomparables, par exemple $(1,0)$ et $(0,1)$.

L'inclusion $U\le V$ assure que $V-U$ reste dans $\mathbb N^k$. Si de plus $U$ et $V$ résolvent le système homogène, leur différence en est encore une solution. Cette propriété donne une décomposition par récurrence. L'algorithme qui suit utilise une autre idée, le découpage de l'espace des paramètres en deux régions selon la comparaison de deux coordonnées.

### Q2.1

> [!INDICATION]
> Vérifiez les trois propriétés d'un ordre en fixant une coordonnée quelconque.

#### Solution

L'ordre usuel sur $\mathbb N$ est réflexif, antisymétrique et transitif. Par réflexivité, chaque coordonnée de $U$ est inférieure ou égale à elle-même. Si $U\le V$ et $V\le U$, chaque paire de coordonnées correspondantes est égale, donc $U=V$.

Si $U\le V$ et $V\le W$, la transitivité s'applique à chaque coordonnée et donne $U\le W$. C'est donc **un ordre sur $\mathbb N^k$**.

### Q2.2

> [!INDICATION]
> Des éléments minimaux distincts peuvent-ils être comparables pour l'ordre produit ?

> [!INDICATION]
> Commencez en dimension $1$. Dans une suite infinie d'entiers naturels, distinguez le cas où une valeur revient infiniment du cas où chaque valeur n'apparaît qu'un nombre fini de fois.

#### Solution

Toute suite d'entiers naturels possède une sous-suite infinie croissante au sens large. Si une valeur apparaît une infinité de fois, on prend une sous-suite constante. Sinon, toute queue de la suite est non bornée et on choisit successivement des termes strictement croissants.

Si $H(A)$ était infini, on pourrait en extraire une suite de vecteurs distincts. En appliquant cette extraction à chacune des $k$ coordonnées, on obtiendrait une sous-suite infinie croissante pour l'ordre produit. Ses deux premiers vecteurs seraient comparables et distincts, en contradiction avec la minimalité du plus grand dans $S(A)\setminus\{0\}$. **L'ensemble $H(A)$ est fini.**

> [!METHODE]
> Une sous-suite d'une suite déjà croissante dans une coordonnée conserve cette propriété. L'extraction peut donc être répétée un nombre fini de fois, même si l'on perd à chaque passage des termes de la suite précédente.

### Q2.3

> [!INDICATION]
> Si une solution n'est pas minimale, cherchez un découpage en deux solutions non nulles.

> [!INDICATION]
> Utilisez pour la récurrence une quantité strictement plus petite pour chacun des deux morceaux.

#### Solution

On fait une récurrence forte sur la somme des coordonnées de $X\in S(A)$. Le vecteur nul est la somme vide et tout élément de $H(A)$ se représente par lui-même.

Sinon il existe $Y\in S(A)\setminus\{0\}$ tel que $Y\le X$ et $Y\ne X$. Le vecteur $X-Y$ est une solution non nulle dans $\mathbb N^k$, par linéarité et par la comparaison coordonnée par coordonnée.

Les deux vecteurs $Y$ et $X-Y$ ont des sommes de coordonnées strictement inférieures à celle de $X$. Ils sont donc sommes d'éléments de $H(A)$ par récurrence, et leur somme vaut $X$.

**L'ensemble $H(A)$ engendre $S(A)$ à coefficients entiers positifs ou nuls.**

> [!PIEGE]
> Une base est ici une famille génératrice à coefficients naturels. La question ne demande ni liberté linéaire ni unicité de l'écriture. La condition d'homogénéité est essentielle pour soustraire deux solutions.

### Q2.4

> [!INDICATION]
> Écrivez une solution minimale comme une somme de générateurs. Comparez chaque terme non nul à la somme.

> [!INDICATION]
> Repérez où intervient l'appartenance des générateurs à l'ensemble des solutions.

#### Solution

Soit $B$ une base formée de solutions. Si $X\in H(A)$, écrivons $X$ comme somme de vecteurs de $B$, avec répétitions selon les coefficients.

Puisque $X\ne 0$, un terme $Y$ au moins est non nul. Tous les termes ont des coordonnées positives ou nulles, donc $Y\le X$.

Comme $Y\in S(A)$, la minimalité de $X$ impose $Y=X$. **Toute base formée de solutions contient $H(A)$.**

Cette conclusion requiert $B\subseteq S(A)$. Avec la seule condition de génération écrite dans l'énoncé, elle est fausse. Pour $A=\begin{pmatrix}1&-1\end{pmatrix}$, la famille $\{(1,0),(0,1)\}$ engendre chaque vecteur de $S(A)$ et ne contient pas $(1,1)$, l'unique élément de $H(A)$.

### Q2.5

> [!INDICATION]
> Étudiez d'abord une branche pendant que la première ligne reste en place. Regardez quels coefficients l'algorithme combine.

> [!INDICATION]
> Suivez les deux valeurs extrêmes et leur multiplicité. Trouvez ensuite un ordre qui autorise le passage à la ligne suivante.

#### Solution

On appelle libres les indices hors de $I$. La bifurcation s'applique quand deux coefficients libres sont de signes stricts opposés. Dans ce cas, le minimum se prend sur les indices libres. Si le minimum portait sur tous les indices, la règle pourrait être inapplicable. Pour une première ligne $(2,1,-1)$ et $I=\{1\}$, le minimum global vaut $-2$ et le seul produit strictement négatif entre coefficients libres vaut $-1$.

Pour une contrainte non résolue, soit $P$ le plus grand coefficient strictement positif de la première ligne parmi les indices libres et soit $N$ l'opposé du plus petit coefficient strictement négatif. On note $n_P,n_N$ leurs nombres d'occurrences respectifs. Pour un signe absent, son amplitude et sa multiplicité valent zéro. On associe à la première ligne l'entier

$$\alpha=(k+1)(P+N)+n_P+n_N.$$

Si des signes stricts opposés coexistent, le produit minimum est $-PN$. La multiplication à droite par $L_{i,j}$ ajoute la colonne $i$ à la colonne $j$.

Dans chaque branche, un unique coefficient extrême de première ligne, $P$ ou $-N$, est ainsi remplacé par $P-N$. Ce nouveau coefficient est strictement compris entre $-N$ et $P$.

Les amplitudes ne peuvent augmenter. Si l'une diminue, le terme $(k+1)(P+N)$ décroît d'au moins $k+1$ et domine toute hausse éventuelle des multiplicités, dont la somme est au plus $k$. Si les amplitudes restent fixes, la multiplicité de l'extrême remplacé diminue d'une unité et l'autre est inchangée. Dans tous les cas, $\alpha$ décroît strictement.

Une suppression de ligne fait décroître le nombre $m$ de lignes. En munissant chaque contrainte du couple $(m,\alpha)$, avec $\alpha=0$ pour une contrainte résolue, chaque remplacement produit donc des contraintes de rang strictement inférieur pour l'ordre lexicographique sur $\mathbb N^2$. Ce dernier ne permet aucune descente infinie. Dans l'arbre de tous les remplacements possibles d'une contrainte, chaque nœud a un nombre fini d'enfants. Par récurrence sur le couple, chaque sous-arbre est fini. L'ensemble initial est fini et une fusion de contraintes identiques ne crée aucun remplacement supplémentaire. **L'algorithme termine avec des contraintes en forme résolue.**

> [!PIEGE]
> La somme des valeurs absolues n'offre pas à elle seule une preuve de terminaison. Pour des coefficients libres $5$ et $-1$, remplacer $-1$ par $4$ augmente cette somme. Le suivi des extrêmes enregistre quand même la disparition du seul coefficient négatif. Lors du changement de ligne, le nombre de lignes prend le relais de la mesure de première ligne.

### Q2.6

> [!INDICATION]
> Interprétez la multiplication par $L_{i,j}$ comme un changement de paramètres.

> [!INDICATION]
> Inversez ce changement en comparant les deux coordonnées concernées. Pour le cas sans bifurcation, examinez le signe de chaque terme de la première équation.

#### Solution

Il suffit de vérifier que chaque remplacement conserve l'union des ensembles de solutions. Pour une bifurcation sur $i,j$, l'application $u=L_{i,j}v$ exprime

$$u_i=v_i+v_j.$$

Elle laisse les autres coordonnées inchangées. Elle envoie les paramètres admissibles de $C(ML_{i,j},AL_{i,j},I)$ sur les paramètres admissibles de la contrainte initiale tels que $u_i\ge u_j$.

Réciproquement, pour un tel $u$, il suffit de prendre $v_i=u_i-u_j$ et $v_h=u_h$ pour $h\ne i$. Les coordonnées de $I$ restent nulles puisque $i,j\notin I$.

Dans les deux écritures, le vecteur solution est $Mu=ML_{i,j}v$.

En échangeant $i$ et $j$, l'autre branche couvre les paramètres tels que $u_j\ge u_i$. Les deux branches couvrent donc tous les cas.

Dans l'autre type de remplacement, les coefficients libres de la première ligne sont tous positifs ou nuls, ou tous négatifs ou nuls. Comme $u\ge 0$, cette ligne est satisfaite exactement quand tout $u_j$ associé à un coefficient libre non nul s'annule. Ces annulations sont intégrées à $I'$ et les autres lignes sont conservées. La contrainte résolue ou réduite a donc le même ensemble de solutions que la contrainte remplacée. Par itération,

$$\boxed{\operatorname{Sol}(E)=\operatorname{Sol}(E')}$$

> [!METHODE]
> Pour montrer une égalité d'ensembles de solutions après un changement de paramètres, écrivez la substitution directe puis la reconstruction des paramètres. Les deux branches peuvent partager les points où $u_i=u_j$. Leur union reste correcte.

### Q2.7

> [!INDICATION]
> Dans une contrainte résolue, regardez quelles colonnes de $M$ sont accessibles en prenant un seul paramètre égal à $1$.

> [!INDICATION]
> Reliez la minimalité d'une solution à celle d'une colonne qui intervient dans sa représentation.

#### Solution

On applique $\operatorname{Transf}$ à l'ensemble réduit à la contrainte $C(I_k,A,\varnothing)$. Pour chaque contrainte résolue $C(M,\epsilon,I)$, on collecte les colonnes non nulles de $M$ dont l'indice n'appartient pas à $I$.

On réunit ces colonnes en un ensemble fini $D$, puis on renvoie les éléments de $D$ minimaux pour l'ordre produit.

En effet, chaque colonne collectée est dans $S(A)$ par Q2.6, en prenant pour paramètre le vecteur unité correspondant. Chaque solution non nulle est une combinaison à coefficients entiers positifs ou nuls de colonnes d'une des contraintes résolues. Elle domine donc une colonne de $D$. Un élément de $H(A)$ doit coïncider avec une telle colonne et y être minimal. Inversement, si un vecteur minimal de $D$ dominait strictement une solution non nulle, il dominerait strictement une colonne non nulle de $D$, ce qui est impossible. **L'ensemble renvoyé est $H(A)$.**

> [!PIEGE]
> Seules les colonnes d'indice libre sont directement accessibles. Retirez aussi la colonne nulle. Elle est inférieure à toutes les autres colonnes et les empêcherait d'être minimales.

### Q2.8

> [!INDICATION]
> Utilisez la première équation pour éliminer une variable. Commencez avec la plus petite valeur strictement positive du paramètre commun.

#### Solution

Écrivons $t=x_2=x_4$ d'après la première ligne. La seconde donne

$$x_1+x_3=3t.$$

Pour $t=0$, seul le vecteur nul convient. Pour $t=1$, les quatre solutions sont minimales parmi les solutions non nulles, puisque toute solution non nulle qui leur est inférieure a aussi $t=1$ et la même somme $x_1+x_3$.

Pour $t\ge 2$, posons $r=\min(x_1,3)$. Alors $r\le x_1$ et $3-r\le x_3$. La solution $(r,1,3-r,1)$ est donc strictement inférieure à $X$. Ainsi,

$$\boxed{H(A)=\{(0,1,3,1),(1,1,2,1),(2,1,1,1),(3,1,0,1)\}}$$

## Partie 3 — Problème de Frobenius

**Rappel de cours.** Deux entiers sont congrus modulo $a_n$ si leur différence est un multiple de $a_n$. Dans une classe donnée, ajouter $a_n$ conserve la représentabilité. Si une classe possède un plus petit représentant admissible, tous les entiers de cette classe au-dessus de lui sont donc accessibles.

Pour les questions de géométrie, le poids du vecteur $x$ est $\theta(x)=\sum_{i<n} a_ix_i$. Pour $t>0$, appartenir à $tS$ signifie avoir toutes ses coordonnées positives ou nulles et un poids au plus égal à $t$.

Deux points entiers dont les poids sont congrus modulo $a_n$ diffèrent d'un élément de $L$.

### Q3.1

> [!INDICATION]
> Examinez l'effet du signe des coefficients de la combinaison. Pour tester une réciproque, essayez un petit entier positif.

#### Solution

**Les deux propositions ne sont pas équivalentes.** Le PGCD des $a_i$ divise toute combinaison entière des $a_i$, donc (i) implique (ii).

Pour les générateurs $2$ et $3$, le PGCD vaut $1$ et divise $1$. Or une combinaison à coefficients dans $\mathbb N$ est soit nulle, soit au moins égale à $2$. Ainsi (ii) n'implique pas (i).

### Q3.2

> [!INDICATION]
> Travaillez dans chaque classe modulo l'un des générateurs. Il suffit d'y construire un représentant admissible.

> [!INDICATION]
> Partez d'une identité de Bézout. Demandez-vous comment modifier les coefficients négatifs sans changer la classe modulo $a_n$.

#### Solution

D'après Bézout, il existe des entiers $u_i$ tels que

$$a_1u_1+\cdots+a_nu_n=1.$$

Pour chaque représentant $\ell\in\{0,\ldots,a_n-1\}$, on réduit $\ell u_i$ modulo $a_n$ pour $i<n$. On note $r_i(\ell)$ le reste.

Alors le nombre représentable $c_\ell=\sum_{i<n}a_i r_i(\ell)$ vérifie

$$c_\ell\equiv\ell\pmod{a_n}.$$

Le seuil $N$ est le plus grand des nombres $c_\ell$. Pour un entier $b\ge N$, notons $\ell$ le reste de sa division par $a_n$.

La différence $b-c_\ell$ est un multiple positif ou nul de $a_n$. On obtient une représentation de $b$ en ajoutant ce multiple à la représentation de $c_\ell$. **Tous les entiers à partir de $N$ sont représentables.**

> [!METHODE]
> Dans une équation de congruence modulo $a_n$, chaque coefficient peut être remplacé par son reste. Ce geste rend la combinaison admissible, tout en préservant la classe. L'ajout du terme en $a_n$ ajuste ensuite la valeur exacte.

### Q3.3

> [!INDICATION]
> Pour (a), supposez qu'une représentation existe et réduisez-la modulo $a$. Étudiez la divisibilité imposée à l'un des coefficients.

> [!INDICATION]
> Pour (b), choisissez le coefficient de $b$ dans un intervalle de longueur $a$. Pour (c), majorez le poids lorsque le coefficient de $a$ est strictement négatif.

#### Solution

**(a)** Supposons $ab-a-b=au+bv$ pour $u,v\in\mathbb N$. En réduisant modulo $a$, on trouve que $a$ divise $b(v+1)$, donc $v+1$ par le lemme de Gauss.

Il s'ensuit $v\ge a-1$ et ainsi $au+bv\ge b(a-1)>ab-a-b$. Cette contradiction établit que $ab-a-b\notin T$.

**(b)** Bézout donne des entiers $p,q$ tels que $ap+bq=1$. Pour $k\in\mathbb Z$, on prend pour $v_2$ le reste de $kq$ modulo $a$.

Alors $k-bv_2$ est divisible par $a$. Avec $v_1=(k-bv_2)/a$, on obtient

$$k=av_1+bv_2.$$

Par construction, $v_1\in\mathbb Z$ et $v_2\in\{0,\ldots,a-1\}$.

**(c)** Appliquons (b) à $k=ab-a-b+i$ pour $i\ge 1$. Si $v_1\le -1$, alors

$$k\le -a+b(a-1).$$

Ce majorant vaut $ab-a-b$ et contredit $i\ge 1$. Ainsi $v_1\in\mathbb N$ et $k\in T$.

**(d)** D'après (a) et (c), le plus grand entier hors de $T$ est

$$\boxed{g(a,b)=ab-a-b}$$

### Q3.4

> [!INDICATION]
> Dans une classe, partez du plus petit coût sans $a_n$ et ajoutez des multiples de $a_n$.

> [!INDICATION]
> Pour contrôler les représentations qui utilisent $a_n$, retirez leur dernière contribution et comparez le reste au minimum de la classe.

#### Solution

Pour chaque classe $\ell$ modulo $a_n$, la construction de Q3.2 fournit un représentant exprimable avec les générateurs $a_1,\ldots,a_{n-1}$. On peut donc choisir le plus petit représentant de cette forme, $t_\ell$, en autorisant $0$ pour la classe nulle.

Dans la classe $\ell$, tout entier au moins égal à $t_\ell$ s'obtient en ajoutant à $t_\ell$ un multiple positif ou nul de $a_n$.

Réciproquement, si un entier de la classe est représentable avec tous les générateurs, retirer son terme en $a_n$ donne un entier de la même classe qui est représentable sans $a_n$.

Celui-ci vaut au moins $t_\ell$. Le plus grand entier non représentable de la classe est donc $t_\ell-a_n$. En prenant le maximum sur les classes,

$$\boxed{g(a_1,\ldots,a_n)+a_n=\max(t_0,\ldots,t_{a_n-1})}$$

> [!PIEGE]
> La classe nulle inclut la représentation de poids $0$. Dans une classe quelconque, le dernier manque est à un pas de taille $a_n$ sous le premier entier admissible. On l'observe avec les générateurs $3$ et $5$. Les minima par classe forment la liste $(0,6,12,3,9)$ et son maximum donne $g(3,5)=7$.

### Q3.5

> [!INDICATION]
> À un vecteur entier, associez la classe de son poids. Cherchez dans cette même classe un vecteur positif ou nul de petit poids.

#### Solution

Posons $T=\max(t_0,\ldots,t_{a_n-1})$ et $\theta(x)=\sum_{i=1}^{n-1}a_ix_i$. Le nombre $T$ est strictement positif, car une classe non nulle a un représentant minimal strictement positif.

Soit $w\in\mathbb Z^{n-1}$ et soit $\ell$ le reste de $\theta(w)$ modulo $a_n$.

Par définition de $t_\ell$, il existe $u\in\mathbb N^{n-1}$ tel que $\theta(u)=t_\ell$.

Puisque $\theta(u)\le T$, on a $u\in TS$. D'autre part, $\theta(w-u)$ est divisible par $a_n$, donc $w-u\in L$. Ainsi, par Q3.4,

$$\boxed{\mathbb Z^{n-1}\subseteq\bigl(g(a_1,\ldots,a_n)+a_n\bigr)S+L}$$

### Q3.6

> [!INDICATION]
> Écrivez chaque coordonnée du point réel comme somme de sa partie entière et de sa partie fractionnaire.

> [!INDICATION]
> Appliquez Q3.5 au vecteur entier et estimez le poids de la correction fractionnaire.

#### Solution

On reprend $T$ et $\theta$ de Q3.5 et on note $B=\sum_{i=1}^{n-1}a_i$. Pour $x\in\mathbb R^{n-1}$, on pose $w_i=\lfloor x_i\rfloor$ et $e_i=x_i-w_i$.

Les $e_i$ sont dans $[0,1[$. Par Q3.5, on peut écrire $w=u+l$ avec $u\in TS$ et $l\in L$. Le vecteur $u+e$ est positif ou nul coordonnée par coordonnée et satisfait

$$\theta(u+e)<T+B.$$

Ainsi $x=(u+e)+l$ appartient à $(T+B)S+L$. L'inclusion réciproque dans $\mathbb R^{n-1}$ est immédiate. L'ensemble des rayons admissibles est donc non vide et minoré par zéro. Son infimum existe et vérifie

$$\boxed{\mu(S,L)\le g(a_1,\ldots,a_n)+a_1+\cdots+a_n}$$

> [!METHODE]
> L'arrondi par défaut est valable aussi pour des coordonnées négatives. Il assure une erreur dans $[0,1[$, donc un vecteur d'erreur à coordonnées positives ou nulles. Ce signe est nécessaire pour que la somme reste dans une dilatation de $S$.

### Q3.7

> [!INDICATION]
> Pour minorer un rayon valable sur les points entiers, prenez un point dont la classe exige un poids élevé.

> [!INDICATION]
> Examinez ce qui reste invariant quand on retire à ce point un élément de $L$.

#### Solution

Choisissons une classe $\ell_*$ telle que $t_{\ell_*}=T$ et un vecteur $w\in\mathbb N^{n-1}$ tel que $\theta(w)=T$.

Si $\mathbb Z^{n-1}\subseteq tS+L$ pour un réel $t>0$, il existe $l\in L$ tel que $w-l\in tS$.

Le vecteur $w-l$ est entier, à coordonnées positives ou nulles, et son poids est congru à $\ell_*$ modulo $a_n$. Par minimalité du représentant $t_{\ell_*}$,

$$T\le\theta(w-l).$$

D'autre part, $\theta(w-l)\le t$ puisque $w-l\in tS$. Donc $t\ge T$ et Q3.5 montre que $t=T$ convient. **Le plus petit réel demandé est $g(a_1,\ldots,a_n)+a_n$.**

### Q3.8

> [!INDICATION]
> Reprenez un point entier de la classe la plus coûteuse. Choisissez une perturbation fractionnaire qui pèse presque autant que le bord de la boîte unité.

> [!INDICATION]
> Si un entier auquel on ajoute un nombre de $]0,1[$ devient positif ou nul, que peut-on dire de cet entier ?

#### Solution

Gardons le vecteur $w$ de Q3.7. Supposons que $tS+L=\mathbb R^{n-1}$ et fixons $\varepsilon\in]0,1[$. Avec $\mathbf 1$ le vecteur dont toutes les coordonnées valent $1$, posons $x=w+(1-\varepsilon)\mathbf 1$.

Il existe $l\in L$ tel que $x-l\in tS$. Comme chaque coordonnée de $w-l$ est entière et que l'ajout de $1-\varepsilon$ la rend positive ou nulle, elle est elle-même positive ou nulle.

Son poids est dans la classe $\ell_*$, d'où $\theta(w-l)\ge T$. Par linéarité de $\theta$,

$$\theta(x-l)\ge T+(1-\varepsilon)B.$$

L'appartenance de $x-l$ à $tS$ donne $t\ge T+(1-\varepsilon)B$. En laissant $\varepsilon$ tendre vers zéro, on obtient $t\ge T+B$ pour tout rayon admissible. Avec Q3.6,

$$\boxed{\mu(S,L)=g(a_1,\ldots,a_n)+a_1+\cdots+a_n}$$

> [!PIEGE]
> Une translation d'une unité entière dans chaque coordonnée ferait perdre l'argument qui force $w-l$ à rester positif ou nul. La perturbation doit rester strictement inférieure à $1$ dans chaque coordonnée. Le passage à la limite récupère toute la contribution désirée.

## Partie 4 — Dénumérants et borne inférieure sur le nombre de Frobenius

**Rappel de cours.** Le produit de séries entières absolument convergentes se calcule par le produit de Cauchy. Les puissances s'additionnent lors de la multiplication, ce qui traduit ici la somme pondérée des variables. Le dénumérant $d$ compte les solutions de poids exactement égal à $m$, tandis que $d'$ cumule les solutions jusqu'à $m$.

Pour comparer $d'$ à un volume, chaque vecteur entier admissible est associé à un pavé de même volume. Les deux inégalités de Q4.4 viennent de deux inclusions distinctes. La minoration finale utilise ensuite le majorant de $d'$.

### Q4.1

> [!INDICATION]
> Développez séparément les facteurs. Traduisez le choix d'un monôme dans chacun d'eux en un vecteur de solutions.

#### Solution

Pour $|x|<1$, chaque facteur possède le développement absolument convergent suivant, où $k$ parcourt les entiers naturels

$$\frac{1}{1-x^{a_j}}=\sum_k x^{ka_j}.$$

Le produit de ces $n$ séries entières est absolument convergent sur $]-1,1[$. Pour un degré $m$, ses contributions proviennent exactement des choix $(k_1,\ldots,k_n)\in\mathbb N^n$ tels que $\sum_j a_jk_j=m$. Chacun contribue avec un coefficient $1$.

Le coefficient constant vaut aussi $1$, car la solution de poids nul est unique. En faisant parcourir à $m$ les entiers naturels, on obtient

$$\boxed{f(x)=\sum_m d(m,a_1,\ldots,a_n)x^m}$$

> [!METHODE]
> Fixez d'abord le degré que vous cherchez. Chaque exposant choisi est borné par ce degré et les coefficients sont donc des sommes finies. La convergence absolue justifie ensuite l'identification de la somme ainsi regroupée à la fonction sur tout $]-1,1[$.

### Q4.2

> [!INDICATION]
> Choisissez d'abord la variable dont le coefficient est $2$. Déterminez quelles valeurs respectent la positivité de l'autre coordonnée.

#### Solution

Dans l'équation $x_1+2x_2=m$, chaque choix de $x_2\in\{0,\ldots,\lfloor m/2\rfloor\}$ impose un unique $x_1$ positif ou nul et fournit une solution. Ainsi,

$$\boxed{d(m,1,2)=\lfloor m/2\rfloor+1}$$

### Q4.3

> [!INDICATION]
> Pour connaître le pavé qui contient un point, divisez chacune de ses coordonnées par la largeur correspondante et prenez une partie entière.

#### Solution

Pour $x\in P(m)$, posons $b_i=\lfloor x_i/a_i\rfloor$ pour tout $i$. On a $b_i\in\mathbb N$ et $b_i a_i\le x_i<(b_i+1)a_i$. Ainsi $x\in B(b_1,\ldots,b_n)$ et

$$\sum_i b_i a_i\le \sum_i x_i.$$

La somme de droite vaut au plus $m$. Notons $\mathcal U_m$ l'union des pavés $B(b_1,\ldots,b_n)$ indexés par les vecteurs de poids au plus $m$. On a bien l'inclusion

$$\boxed{P(m)\subseteq \mathcal U_m}$$

### Q4.4

> [!INDICATION]
> Après l'inclusion de Q4.3, trouvez une pyramide qui contient cette fois toute l'union de pavés.

> [!INDICATION]
> Pour calculer le volume d'une pyramide, coupez-la à dernière coordonnée fixée et raisonnez par récurrence sur la dimension.

#### Solution

Les pavés de l'union de Q4.3 sont deux à deux disjoints, par unicité de la partie entière de chaque $x_i/a_i$. Il y en a $d'(m,a_1,\ldots,a_n)$, chacun de volume $p_n$. Si $x$ est dans l'un de ces pavés, alors

$$\sum_i x_i<\sum_i (b_i+1)a_i.$$

La somme de droite vaut au plus $m+s_n$. L'union des pavés est donc contenue dans $P(m+s_n)$.

Pour le volume de la pyramide, notons $V_j(r)$ le volume de son analogue en dimension $j$. En partant de $V_1(r)=r$, la section à dernière coordonnée $t$ est une pyramide de taille $r-t$, ce qui donne

$$V_j(r)=\int_0^r V_{j-1}(r-t)\,\mathrm dt.$$

On en déduit par récurrence $V_j(r)=r^j/j!$. Les deux inclusions donnent alors, en comparant les volumes,

$$\boxed{\frac{m^n}{n!p_n}\le d'(m,a_1,\ldots,a_n)}$$

$$\boxed{d'(m,a_1,\ldots,a_n)\le \frac{(m+s_n)^n}{n!p_n}}$$

> [!PIEGE]
> Les pavés sont demi-ouverts. Un point exactement sur une frontière appartient au pavé d'indice supérieur dans la coordonnée concernée. Le poids supplémentaire d'un point du pavé se contrôle avec la somme des largeurs $s_n$, tandis que le volume du pavé est le produit $p_n$.

### Q4.5

> [!INDICATION]
> Choisissez un seuil entier de comptage à partir de $y$. Au-dessus de $g_n$, chaque entier apporte au moins une solution.

> [!INDICATION]
> Regardez aussi le poids zéro et expliquez l'inégalité stricte. Si un générateur vaut $1$, calculez d'abord $g_n$ dans ce cas.

#### Solution

À partir d'ici, on suppose les $a_i$ globalement premiers entre eux et $n\ge 2$, cadre dans lequel on utilise $g_n$ et le résultat de Q4.6.

Si tous les $a_i$ sont au moins égaux à $2$, alors $1$ est non représentable, donc $g_n\ge 1$. Pour $y>0$, posons $m=g_n+\lfloor y\rfloor$.

Chacun des $\lfloor y\rfloor$ entiers de $g_n+1$ à $m$ est représentable et $0$ apporte une solution supplémentaire. Ainsi,

$$d'(m,a_1,\ldots,a_n)\ge 1+\lfloor y\rfloor.$$

Le majorant de Q4.4 et le fait que $m\le y+g_n$ donnent

$$(y+g_n+s_n)^n\ge n!p_n d'(m,a_1,\ldots,a_n).$$

Puisque $1+\lfloor y\rfloor>y$, on obtient l'inégalité stricte.

Si un coefficient $a_j$ vaut $1$, tous les entiers naturels sont représentables et $g_n=-1$. On applique l'inégalité arithmético-géométrique à $y$ et aux autres coefficients, ce qui donne

$$(y+g_n+s_n)^n\ge n^n y p_n.$$

Comme $n^n>n!$ pour $n\ge 2$, on obtient dans les deux cas

$$\boxed{f(y)>n!p_n}$$

> [!METHODE]
> Le paramètre $y$ est réel et le seuil de comptage $m$ est entier. Prendre une partie entière garantit simultanément $m\le g_n+y$ et $y<1+\lfloor y\rfloor$. Lorsque tous les générateurs sont au moins égaux à $2$, le comptage utilise les valeurs de poids au-delà de $g_n$ et la solution de poids zéro.

### Q4.6

> [!INDICATION]
> L'inégalité de Q4.5 est vraie pour tout $y>0$. Cherchez à quel point la fonction de gauche prend sa plus petite valeur.

#### Solution

Posons $C=g_n+s_n$. Ce nombre est strictement positif car $g_n\ge -1$ et $s_n\ge n\ge 2$. Pour $y>0$, la dérivée de la fonction de Q4.5 est

$$f'(y)=\frac{(y+C)^{n-1}}{y^2}\bigl((n-1)y-C\bigr).$$

Le minimum est atteint en $y_*=C/(n-1)$. À ce point,

$$f(y_*)=n^n\left(\frac{C}{n-1}\right)^{n-1}.$$

D'après Q4.5, cette valeur dépasse $n!p_n$. En divisant par $n^n$, en prenant la racine d'ordre $n-1$ et en retranchant $s_n$, on obtient une version stricte de la borne demandée,

$$\boxed{g(a_1,\ldots,a_n)>\frac{n-1}{n}\bigl((n-1)!\,a_1\cdots a_n\bigr)^{1/(n-1)}-(a_1+\cdots+a_n)}$$

## Bilan

- **Invariants et construction.** Dans Euclide, suivez l'ensemble des diviseurs communs pour justifier le PGCD, puis les coefficients de combinaison pour construire la solution. Q1.1 à Q1.3 se transposent à toute équation linéaire à coefficients entiers.
- **Ordre produit et terminaison.** Q2.2 et Q2.3 combinent l'extraction de sous-suites et une récurrence sur la somme des coordonnées. En Q2.5, le nombre de lignes décroît lors des suppressions et une mesure de la première ligne décroît lors des bifurcations. Ce raisonnement s'applique à d'autres algorithmes où un compteur secondaire peut repartir d'une valeur plus grande après un changement d'étape.
- **Congruences et rayon couvrant.** Les minima de Q3.4 contrôlent exactement les seuils dans chaque classe. Q3.5 et Q3.7 traitent les points entiers. Pour les points réels, la partie fractionnaire ajoute un poids majoré en Q3.6 et approché en Q3.8.
- **Dénombrement.** Q4.1 traduit une somme pondérée en exposant. Q4.3 et Q4.4 comparent un entier de comptage à des volumes. En Q4.5 et Q4.6, une comparaison valable à tout seuil se renforce en choisissant le seuil optimal.

À revoir avant de reprendre l'épreuve, la division euclidienne et Bézout, le lemme de Gauss, la récurrence forte, les parties entières, les produits de séries entières et le calcul de volumes par sections.
