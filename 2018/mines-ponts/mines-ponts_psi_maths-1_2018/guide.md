# Mines-Ponts PSI — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On tire une matrice carrée en choisissant indépendamment chaque coefficient égal à $1$ ou à $-1$, avec probabilités égales. En dimension deux, une telle matrice est singulière une fois sur deux. Pourquoi devient-elle presque sûrement inversible, au sens où sa probabilité d’inversibilité tend vers $1$, quand la dimension augmente ? Le sujet propose de ne pas développer le déterminant : il fait entrer les lignes l’une après l’autre et cherche à savoir si chacune augmente le rang.

| Partie | Questions | Rôle dans la démonstration |
|---|---|---|
| A — Coefficients binomiaux | Q1 à Q4 | Estimer la taille de la couche centrale du cube des signes. |
| B — Dimension 2 | Q5 à Q7 | Calculer directement les caractéristiques du déterminant dans le premier cas non trivial. |
| C — Quelques bornes | Q8 à Q13 | Traduire la singularité en dépendance entre lignes et compter les sommets du cube contenus dans un sous-espace. |
| D — Théorème de Erdös-Littlewood-Offord | Q14 à Q20 | Borner la probabilité qu’une somme signée appartienne à un petit intervalle. |
| E — Universalité | Q21 à Q26 | Montrer que la borne de D s’applique, avec grande probabilité, à une équation vérifiée par les lignes déjà tirées. |
| F — Théorème de Komlós | Q27 | Choisir où passer de l’estimation de C à celle de E. |

**Notions mobilisées.** Formule de Stirling, dénombrement de permutations, indépendance, probabilités conditionnelles, rang, orthogonalité et pivot de Gauss. Les résultats sur les anti-chaînes sont construits dans le sujet ; il n’est pas nécessaire de les connaître.

**Gestion des trois heures, sans calculatrice.** On peut consacrer 30 minutes à A et B, 40 minutes à C, 40 minutes à D, 55 minutes à E, puis 15 minutes à la conclusion et à la relecture. Q4 à Q8 et Q14 à Q16 sont courtes. Les passages qui demandent le plus de soin sont le changement de dimension en Q25 et le conditionnement en Q26. Même si une estimation intermédiaire résiste, la Q27 reste accessible en utilisant les bornes numérotées du sujet.

**Notation.** On écrit $I_n=\{1,\ldots,n\}$ et $C_n=\{-1,1\}^n$. Chaque ligne $L_i=L_i^{(n)}$ est uniforme sur les $2^n$ éléments de $C_n$. Les différentes lignes sont indépendantes.

## Partie A — Coefficients binomiaux

Le coefficient central interviendra deux fois : d’abord comme taille de la plus grande famille de parties de même cardinal, puis comme majorant pour toutes les anti-chaînes. Il importe de conserver la constante de l’équivalent en Q2.

### Q1
> [!INDICATION]
> Pour comparer deux coefficients successifs, former leur quotient plutôt que leur différence.

> [!INDICATION]
> Une fois la moitié gauche de la ligne du triangle de Pascal étudiée, utiliser le passage au complémentaire.

#### Solution

Pour $0\le k<n$, la simplification des factorielles donne
$$\frac{\binom{n}{k+1}}{\binom{n}{k}}=\frac{n-k}{k+1}.$$
Le quotient est au moins $1$ si et seulement si $k\le(n-1)/2$. En particulier, chaque pas qui conduit de $0$ à $\lfloor n/2\rfloor$ augmente le coefficient.

Pour $k>\lfloor n/2\rfloor$, le coefficient est celui d’indice $n-k$, car choisir une partie de taille $k$ revient à choisir son complément. En posant $b_n=\binom{n}{\lfloor n/2\rfloor}$, on a donc
$$\boxed{\binom{n}{k}\le b_n\qquad(0\le k\le n).}$$
Si $n$ est impair, les deux coefficients du centre sont égaux ; cela ne change pas la valeur du maximum.

### Q2
> [!INDICATION]
> Commencer par une taille paire, où les deux factorielles du dénominateur sont identiques.

> [!INDICATION]
> Pour une taille impaire, exprimer le coefficient à partir de celui de la taille paire précédente. Pour l’inégalité, examiner le rapport au majorant demandé.

#### Solution

Pour $n=2m$, Stirling donne
$$\begin{aligned}
b_{2m}
&=\frac{(2m)!}{(m!)^2}\\
&\sim \frac{\sqrt{4\pi m}}{2\pi m}\,\frac{(2m/e)^{2m}}{(m/e)^{2m}}\\
&=\frac{4^m}{\sqrt{\pi m}}.
\end{aligned}$$
Pour $n=2m+1$, la partie entière de $n/2$ est encore $m$. On utilise l’identité exacte
$$b_{2m+1}=\frac{2m+1}{m+1}\,b_{2m}.$$
Le facteur tend vers $2$. Comme $2\cdot4^m=2^{2m+1}$ et $m\sim(2m+1)/2$, l’équivalent impair s’écrit sous la même forme que l’équivalent pair :
$$\boxed{b_n\sim 2^n\sqrt{\frac{2}{\pi n}}.}$$

Ainsi $b_n\sqrt n/2^n$ tend vers $\sqrt{2/\pi}$. Cette limite est **strictement inférieure à $1$** : à partir d’un certain rang $n_0$, le rapport est inférieur à $1$, d’où
$$\boxed{b_n\le 2^n/\sqrt n\qquad(n\ge n_0).}\tag{1}$$

> [!PIEGE]
> Savoir seulement que $b_n$ est de l’ordre de $2^n/\sqrt n$ ne donne pas l’inégalité avec constante $1$. C’est la valeur de la constante limite qui la justifie.

### Q3
> [!INDICATION]
> Dans la formule par les factorielles, majorer chaque facteur du numérateur. Chercher ensuite combien de facteurs du dénominateur valent au moins $2$.

#### Solution

Pour $k\ge1$, le produit $n(n-1)\cdots(n-k+1)$ est au plus $n^k$. Au dénominateur, $k!=1\cdot2\cdots k$ comporte $k-1$ facteurs au moins égaux à $2$. Par suite,
$$\binom{n}{k}\le\frac{n^k}{2^{k-1}}.$$
Pour $k=0$, le membre de gauche de l’inégalité demandée vaut $2^{-1}$ et celui de droite vaut $1$. Finalement,
$$\boxed{2^{k-1}\binom{n}{k}\le n^k\qquad(0\le k\le n).}$$

### Q4
> [!INDICATION]
> Comparer deux sommets du cube qui ne diffèrent que sur une seule coordonnée.

#### Solution

Le vecteur $v$ a toutes ses coordonnées égales à $1$. Dans $v-2e_i$, la coordonnée $i$ vaut $-1$ et toutes les autres restent égales à $1$. Ce sont donc deux éléments de $C_n$, dont la différence vaut $2e_i$. On en déduit
$$e_i=\frac12\bigl(v-(v-2e_i)\bigr).$$
Chaque vecteur de la base canonique est dans l’espace engendré. Ainsi
$$\boxed{\operatorname{Vect}(C_n)=\mathbb R^n.}$$
Cela montre que le cube fournit assez de vecteurs pour construire une base ; cela ne dit pas encore qu’un tirage de $n$ sommets en fournit une avec grande probabilité.

## Partie B — Dimension 2

Un produit de deux signes indépendants et uniformes est encore un signe uniforme. Le déterminant d’ordre deux est une différence de deux tels produits.

### Q5
> [!INDICATION]
> Développer le déterminant. Pour prendre l’espérance d’un produit, repérer les coefficients indépendants.

#### Solution

Écrivons
$$M^{(2)}=\begin{pmatrix}a&b\\c&d\end{pmatrix}.$$
Les quatre coefficients sont indépendants et centrés. En posant $X=ad$ et $Y=bc$, on a $\det M^{(2)}=X-Y$. Par indépendance de $a$ et $d$, l’espérance de $X$ est le produit de leurs espérances, donc vaut zéro. Il en est de même pour $Y$. Par linéarité,
$$\boxed{\mathbb E[\det M^{(2)}]=0.}$$

### Q6
> [!INDICATION]
> Les deux produits du déterminant utilisent-ils un coefficient commun ? Quelle est la valeur du carré de chacun ?

#### Solution

$X$ dépend de $(a,d)$ et $Y$ de $(b,c)$. Ces couples sont indépendants, donc $X$ et $Y$ le sont. De plus, $X^2=Y^2=1$. Chaque variable étant centrée, sa variance vaut $1$.

La variance d’une différence de variables indépendantes est la **somme** de leurs variances :
$$\boxed{\operatorname{Var}(\det M^{(2)})=2.}$$
En effet, dans le carré de $X-Y$, le terme croisé a une espérance nulle, et le signe devant $Y^2$ est positif.

### Q7
> [!INDICATION]
> Traduire la nullité du déterminant en une condition sur le couple des deux produits.

#### Solution

$X$ et $Y$ sont des signes : comme chacun a une espérance nulle, chacun prend les deux valeurs avec probabilité $1/2$. Par indépendance, les quatre couples de signes sont équiprobables. Les couples $(1,1)$ et $(-1,-1)$, et eux seuls, annulent $X-Y$. D’où
$$\boxed{\mathbb P(\det M^{(2)}=0)=\frac12.}$$

Les deux autres couples donnent les valeurs $2$ et $-2$, chacune avec probabilité $1/4$. Cette loi permet aussi de vérifier Q6 : le carré vaut $4$ avec probabilité $1/2$ et $0$ sinon.

## Partie C — Quelques bornes

Pour qu’une nouvelle ligne augmente le rang, il faut et il suffit qu’elle soit hors de l’espace engendré par les précédentes. La difficulté est que cet espace est aléatoire. On commencera donc par traiter un espace fixé.

### Q8
> [!INDICATION]
> Une fois la première ligne connue, compter directement les valeurs favorables de la seconde.

#### Solution

Fixons $L_1=x$. Par indépendance, $L_2$ a toujours $2^n$ valeurs équiprobables. On lui demande de valoir $x$ ou $-x$. Ces possibilités sont distinctes car aucune ligne du cube n’est nulle. On trouve $2/2^n$, quelle que soit $x$, donc aussi après moyenne sur la première ligne :
$$\boxed{\mathbb P(L_2=L_1\ \text{ou}\ L_2=-L_1)=2^{1-n}.}$$

Dans chacun des deux cas, les deux premières lignes sont proportionnelles. Cela suffit à annuler le déterminant, même si les autres lignes sont quelconques. Par inclusion d’événements,
$$\boxed{\mathbb P(\det M^{(n)}=0)\ge 2^{1-n}.}$$

> [!PIEGE]
> Il s’agit d’une minoration. En dimension supérieure à deux, les lignes peuvent être liées sans que les deux premières soient proportionnelles.

### Q9
> [!INDICATION]
> Si une famille est liée, regarder la première fois, dans l’ordre des vecteurs, où la famille cesse d’être libre.

> [!INDICATION]
> Pour passer aux probabilités, distinguer l’égalité entre événements de la majoration entre probabilités.

#### Solution

Le premier vecteur est non nul, donc la famille à un élément est libre. Si la famille complète est liée, il existe un premier rang $j+1$ tel que $(l_1,\ldots,l_{j+1})$ soit liée. Dans toute relation non triviale pour cette famille, le coefficient de $l_{j+1}$ est non nul, faute de quoi les $j$ premiers vecteurs seraient déjà liés. En divisant par ce coefficient, on exprime $l_{j+1}$ en fonction des précédents.

Inversement, si $l_{j+1}$ appartient à l’espace des précédents, l’expression de $l_{j+1}$ donne une relation non triviale qui reste valable dans la famille complète. Cela prouve l’équivalence.

Notons $H_j=\operatorname{Vect}(L_1,\ldots,L_j)$ et $D_j=\{L_{j+1}\in H_j\}$. Le déterminant est nul exactement quand l’un au moins des $D_j$ se réalise. Ces événements ne sont pas nécessairement disjoints ; on obtient
$$\boxed{\mathbb P(\det M^{(n)}=0)\le\sum_{j=1}^{n-1}\mathbb P(D_j).}\tag{2}$$

### Q10
> [!INDICATION]
> Une équation linéaire homogène peut s’écrire comme la nullité d’un produit scalaire. Dans quel espace choisir les vecteurs qui définissent les équations ?

#### Solution

L’espace $H^\perp$ a dimension $n-d$. Choisissons-en une base $(a_1,\ldots,a_{n-d})$. Être orthogonal à tous les vecteurs de cette base équivaut à être orthogonal à leurs combinaisons linéaires, donc à tout $H^\perp$. Or $(H^\perp)^\perp=H$.

Notons $\alpha_{ij}$ la coordonnée $j$ de $a_i$ et $A=(\alpha_{ij})$. La composante $i$ du produit $Ax^{\mathsf T}$ est précisément $\langle a_i,x\rangle$. Ainsi
$$\boxed{x\in H\ \Longleftrightarrow\ Ax^{\mathsf T}=0.}$$
Les $n-d$ lignes de $A$ sont indépendantes. Ce point garantit le nombre de pivots à la question suivante.

### Q11
> [!INDICATION]
> Après échelonnement, distinguer les inconnues sur lesquelles porte un pivot et celles que l’on peut prescrire.

#### Solution

Le pivot de Gauss donne $n-d$ colonnes pivots, puisque le rang de $A$ vaut $n-d$. Les $d$ colonnes restantes sont celles des inconnues libres. Notons leurs indices dans l’ordre : $i_1<\cdots<i_d$.

Fixons les coordonnées libres aux valeurs $y_1,\ldots,y_d$. Dans la dernière équation échelonnée, le pivot non nul détermine l’inconnue correspondante. En remontant, toutes les autres inconnues pivots sont déterminées à leur tour. On obtient une solution, elle est unique, et elle appartient à $H$ puisque les opérations de Gauss ont préservé l’ensemble des solutions.

On dispose donc de la bijection linéaire
$$\boxed{H\longrightarrow\mathbb R^d,\qquad x\longmapsto(x_{i_1},\ldots,x_{i_d}).}$$
Pour $H=\{0\}$, aucune coordonnée n’a besoin d’être prescrite ; pour $H=\mathbb R^n$, on les prescrit toutes.

### Q12
> [!INDICATION]
> Restreindre la projection de Q11 aux sommets du cube contenus dans $H$. L’injectivité suffit pour compter.

> [!INDICATION]
> Pour la seconde borne, fixer la valeur de toutes les lignes déjà tirées avant d’appliquer le résultat sur un sous-espace.

#### Solution

Un sommet de $H\cap C_n$ est entièrement déterminé par ses $d$ coordonnées libres. Sur ces coordonnées, il n’y a que $2^d$ motifs possibles. Certains peuvent ne pas convenir, si les coordonnées pivots reconstruites ne sont pas des signes. On a donc $|H\cap C_n|\le2^d$. Chaque sommet du cube ayant probabilité $2^{-n}$,
$$\boxed{\mathbb P(L_1\in H)\le2^{d-n}.}$$

Fixons maintenant les valeurs $l_1,\ldots,l_j$ des premières lignes. L’espace $H_j$ devient l’espace déterminé $H=\operatorname{Vect}(l_1,\ldots,l_j)$, de dimension au plus $j$. La ligne suivante reste uniforme par indépendance. Ainsi
$$\begin{aligned}
\mathbb P(D_j\mid L_1=l_1,\ldots,L_j=l_j)
&=\frac{|H\cap C_n|}{2^n}\\
&\le 2^{j-n}.
\end{aligned}$$
La même constante majore chaque probabilité conditionnelle. La formule des probabilités totales donne donc
$$\boxed{\mathbb P(D_j)\le2^{j-n}.}\tag{3}$$

> [!METHODE]
> Fixer le passé transforme un espace aléatoire en espace déterminé. Si le majorant obtenu ne dépend pas des valeurs fixées, il subsiste après la moyenne.

Cette estimation est utile lorsque $n-j$ est grand. Pour $j=n-1$, elle vaut seulement $1/2$. La dimension seule ne permet pas de l’améliorer en général : l’hyperplan d’équation $x_1=x_2$ contient exactement la moitié des sommets du cube.

### Q13
> [!INDICATION]
> Le théorème du rang sur $\mathbb R$ ne suffit pas à garantir des coordonnées entières. Sur quel corps peut-on effectuer la remontée du système dans ce problème ?

#### Solution

Appelons $B$ la matrice à $q$ lignes de l’énoncé. Chercher un vecteur orthogonal à toutes ses lignes revient à résoudre $Bz^{\mathsf T}=0$. Les coefficients de $B$ sont des signes, donc des rationnels. On effectue l’élimination de Gauss avec des opérations dans $\mathbb Q$.

Il y a au plus $q$ pivots, alors qu’il y a $n>q$ inconnues : l’une au moins est libre. En lui donnant la valeur $1$ et aux autres inconnues libres la valeur $0$, on obtient par remontée un vecteur rationnel non nul. Multiplions-le par un entier positif commun à tous ses dénominateurs. Le système étant homogène, le nouveau vecteur reste solution. C’est **un vecteur entier non nul orthogonal à l’espace des lignes**.

## Partie D — Théorème de Erdös-Littlewood-Offord

Le lien entre les deux moitiés de cette partie est une bijection : un vecteur de signes est codé par la partie formée des indices où il vaut $1$. Avant d’attribuer des poids aux signes, il faut savoir compter certaines familles de parties.

### Q14
> [!INDICATION]
> Que devient une inclusion entre deux ensembles finis lorsqu’ils ont même cardinal ?

#### Solution

Si $A\subset B$ et que les deux ensembles finis ont même cardinal, ils sont égaux. Dans $\mathcal A_k$, deux parties distinctes sont donc incomparables : c’est une anti-chaîne.

Il y a exactement $\binom{n}{k}$ parties à $k$ éléments. Le maximum des coefficients binomiaux trouvé en Q1 donne $|\mathcal A_k|\le b_n$ sans restriction de taille. Par (1), on a de plus
$$\boxed{|\mathcal A_k|\le b_n\le 2^n/\sqrt n\qquad(n\ge n_0).}$$

### Q15
> [!INDICATION]
> Écrire la permutation comme la liste de ses images. Quels éléments doivent occuper le premier bloc ? Que reste-t-il pour le second ?

#### Solution

Posons $k=|A|$. Les $k$ premières places doivent contenir tous les éléments de $A$, dans un ordre quelconque : cela fait $k!$ choix. Une fois ces images choisies, les $n-k$ places restantes doivent contenir les éléments de $I_n\setminus A$ ; il y a $(n-k)!$ ordres possibles. Chaque liste ainsi formée définit une unique permutation, donc
$$\boxed{|S_A|=k!(n-k)!.}$$
La formule inclut les blocs vides grâce à $0!=1$.

### Q16
> [!INDICATION]
> Pour une permutation fixée, comparer l’ensemble de ses premières images avec l’ensemble obtenu en lisant quelques images supplémentaires.

#### Solution

Supposons $\sigma\in S_A\cap S_B$ et, quitte à échanger $A$ et $B$, $|A|\le|B|$. Toutes les $|A|$ premières images de $\sigma$ figurent parmi ses $|B|$ premières images. L’ensemble des premières est $A$, celui des secondes est $B$, donc $A\subseteq B$. C’est impossible pour deux membres distincts d’une anti-chaîne. Ainsi
$$\boxed{A\ne B\ \Longrightarrow\ S_A\cap S_B=\varnothing.}$$

### Q17
> [!INDICATION]
> Compter les permutations utilisées par toute l’anti-chaîne et regrouper les contributions des parties de même taille.

#### Solution

Par Q16, chaque permutation intervient pour au plus un membre $A$ de l’anti-chaîne. La somme des $|S_A|$ est donc au plus le nombre total $n!$ de permutations. Les $a_k$ membres de taille $k$ ont chacun la contribution calculée en Q15 :
$$\sum_{k=0}^n a_k\,k!(n-k)!\le n!.$$
Comme $k!(n-k)!/n!=1/\binom{n}{k}$, on en déduit
$$\boxed{\sum_{k=0}^n\frac{a_k}{\binom{n}{k}}\le1.}$$

> [!METHODE]
> Une permutation définit une suite emboîtée de parties, obtenue en lisant ses images une à une. Une anti-chaîne ne peut être rencontrée qu’une fois dans cette suite : c’est la raison du comptage par permutations.

### Q18
> [!INDICATION]
> Dans la somme pondérée de Q17, chercher le plus petit poids possible pour une partie.

#### Solution

Le poids d’un membre de taille $k$ est $1/\binom{n}{k}$. Puisque le dénominateur est au plus $b_n$, ce poids vaut au moins $1/b_n$. Il vient
$$\frac{|\mathcal A|}{b_n}\le\sum_{k=0}^n\frac{a_k}{\binom{n}{k}}.$$
Q17 majore le membre de droite par $1$. Ainsi
$$\boxed{|\mathcal A|\le b_n.}$$
Cette borne est atteinte : la famille de toutes les parties de taille $\lfloor n/2\rfloor$ est une anti-chaîne de cardinal $b_n$.

### Q19
> [!INDICATION]
> Suivre le signe du coefficient de $v_j$ lorsqu’un indice passe du complémentaire de $A$ à la partie $B$.

#### Solution

Un indice déjà dans $A$ contribue de la même façon aux deux sommes. Un indice hors de $B$ également. En revanche, pour chaque $j$ de $B\setminus A$, la contribution passe de $-v_j$ à $+v_j$. Ainsi
$$s_B-s_A=2\sum_{j\in B\setminus A}v_j.$$
L’inclusion étant stricte, il y a au moins un terme dans la somme, et chacun vaut au moins $1$. D’où
$$\boxed{s_B-s_A\ge2.}$$

### Q20
> [!INDICATION]
> Encoder une ligne de signes par les indices portant le signe positif. Que dit Q19 de la famille des codages qui donnent une somme dans $J$ ?

> [!INDICATION]
> Pour traiter des poids de signes quelconques, chercher une transformation du cube qui conserve sa loi uniforme.

#### Solution

Pour $\varepsilon\in C_n$, notons $A(\varepsilon)=\{j:\varepsilon_j=1\}$. Inversement, une partie $A$ prescrit $+1$ sur $A$ et $-1$ sur son complémentaire. Il s’agit donc d’une bijection ; appliquée à $L_1$, elle rend toutes les parties équiprobables. Par définition de $s_A$,
$$\langle\varepsilon,v\rangle=s_{A(\varepsilon)}.$$

Supposons d’abord $v_j\ge1$ pour tout $j$. Deux nombres de $J$ sont à distance strictement inférieure à $2$. Q19 interdit donc que deux parties strictement emboîtées appartiennent à la famille $\mathcal F_J=\{A:s_A\in J\}$. Cette famille est une anti-chaîne et son cardinal est au plus $b_n$. En divisant par le nombre de lignes possibles, on obtient
$$\begin{aligned}
\mathbb P(\langle L_1,v\rangle\in J)
&=\frac{|\mathcal F_J|}{2^n}\\
&\le\frac{b_n}{2^n}.
\end{aligned}$$
Par (1), cette dernière quantité est au plus $1/\sqrt n$ dès que $n\ge n_0$.

Supposons maintenant $|v_j|\ge1$. Multiplions la coordonnée $j$ de la ligne par le signe fixé de $v_j$. Cette opération est une bijection du cube sur lui-même, donc la ligne transformée est encore uniforme. Son produit scalaire avec le vecteur des $|v_j|$ est exactement le produit scalaire initial. Le cas positif donne donc, dans toute la généralité demandée,
$$\boxed{\mathbb P(\langle L_1,v\rangle\in J)\le\frac1{\sqrt n}\qquad(n\ge n_0).}$$

> [!PIEGE]
> L’ouverture de $J$ intervient lorsque la différence de Q19 vaut exactement $2$. Un intervalle fermé de longueur $2$ pourrait contenir simultanément les deux valeurs à ses extrémités.

## Partie E — Universalité

Un ensemble est $k$-universel si, sur **chaque** choix de $k$ colonnes, sa projection contient **tous** les motifs de signes. La ligne qui réalise un motif peut dépendre des colonnes et du motif. On utilise d’abord cette définition pour estimer une probabilité, puis pour contraindre les équations linéaires vérifiées par les lignes.

### Q21
> [!INDICATION]
> Nier successivement les quantificateurs de la définition. Pour qu’une ligne ne réalise pas un motif, doit-elle échouer sur toutes les colonnes ou sur une seule au moins ?

#### Solution

Soient $V_d=\{L_1,\ldots,L_d\}$ et $U_d$ l’événement « $V_d$ est $k$-universel ». Un choix de colonnes s’écrit $J=(j_1,\ldots,j_k)$ avec $j_1<\cdots<j_k$. Un motif sur ces colonnes peut s’écrire directement $\eta=(\eta_1,\ldots,\eta_k)\in C_k$ : il s’étend en une ligne de $C_n$ en complétant les autres coordonnées arbitrairement.

Ne pas être universel signifie qu’il **existe** un choix $J$ et un motif $\eta$ tels que, pour **chaque** ligne $i\le d$, **au moins une** des coordonnées testées diffère. Pour ce couple fixé, l’événement est donc
$$F_{J,\eta}=\bigcap_{i=1}^d\bigcup_{m=1}^k\{M_{i,j_m}\ne\eta_m\}.$$
Il suffit qu’un tel couple existe ; inversement, un tel couple témoigne du défaut d’universalité. On a prouvé l’inclusion demandée, et même
$$\boxed{U_d^c=\bigcup_{J}\bigcup_{\eta\in C_k}F_{J,\eta}.}$$

Le motif a seulement $k$ coordonnées : sa coordonnée de rang $m$ est à comparer à la colonne de rang $j_m$ de la matrice. Cela précise l’indexation dans la formule du sujet.

### Q22
> [!INDICATION]
> Commencer par un seul couple formé d’un choix de colonnes et d’un motif. Séparer l’indépendance au sein d’une ligne de l’indépendance entre lignes.

#### Solution

Pour des colonnes $J$ et un motif $\eta$ fixés, réaliser ce motif sur une ligne impose $k$ signes indépendants. La probabilité de réussite est $2^{-k}$ ; la probabilité d’échec est $1-2^{-k}$. Comme le tirage est indépendant d’une ligne à l’autre,
$$\mathbb P(F_{J,\eta})=(1-2^{-k})^d.$$

Le choix d’un uplet strictement croissant équivaut au choix d’une partie de taille $k$, soit $\binom{n}{k}$ possibilités. Pour chaque choix, il faut tester $2^k$ motifs. La probabilité de la réunion de Q21 est au plus la somme des probabilités, soit
$$\boxed{\mathbb P(U_d^c)\le\binom{n}{k}2^k(1-2^{-k})^d.}$$

> [!PIEGE]
> Les échecs relatifs à plusieurs choix de colonnes peuvent être dépendants. L’indépendance justifie la puissance $d$ pour un couple fixé, pas un produit sur tous les couples.

### Q23
> [!INDICATION]
> Remplacer la puissance du facteur inférieur à $1$ par une exponentielle. Il reste à comparer, dans l’exposant, un terme positif et un terme négatif.

> [!INDICATION]
> Écrire $2^k$ en utilisant le logarithme naturel avant d’exploiter $k\le\ln n$.

#### Solution

Q3 fournit le contrôle $\binom{n}{k}2^k\le2n^k$. Pour le dernier facteur de Q22, l’inégalité $1-x\le e^{-x}$ donne
$$(1-2^{-k})^d\le \exp(-d\,2^{-k}).$$
Or $2^k=e^{k\ln 2}\le n^{\ln 2}$. Avec $d\ge n/2$, il en résulte
$$d\,2^{-k}\ge\tfrac12 n^{1-\ln 2}.$$
D’autre part $k\ln n\le(\ln n)^2$. En combinant les contrôles,
$$\mathbb P(U_d^c)\le 2\exp\left((\ln n)^2-\tfrac12 n^{1-\ln 2}\right).$$

Pour prouver que ce majorant est au plus $1/n$, on le multiplie par $n$. Le logarithme du produit est
$$\ln 2+\ln n+(\ln n)^2-\tfrac12 n^{1-\ln 2}.$$
Comme $\ln 2<1$, la puissance de $n$ domine toutes les puissances de $\ln n$ figurant ici. Ce logarithme tend vers $-\infty$. Le produit est ainsi inférieur à $1$ pour $n$ assez grand, ce qui prouve
$$\boxed{\mathbb P(U_d^c)\le\frac1n.}\tag{4}$$
Le seuil ne dépend ni de $d$ ni de $k$ dans les plages précisées : on pourra utiliser cette même estimation pour plusieurs nombres de lignes.

### Q24
> [!INDICATION]
> Supposer que le support du vecteur orthogonal est petit. Peut-on imposer des signes qui empêchent toute compensation dans le produit scalaire ?

#### Solution

Soit $S$ le support de $v$, c’est-à-dire l’ensemble des indices où $v_j\ne0$. Il est non vide. Supposons $|S|\le k$. Si nécessaire, ajoutons des indices pour obtenir un ensemble $J$ de taille exactement $k$.

Sur les indices de $S$, prescrivons le signe de $v_j$. Sur $J\setminus S$, prescrivons par exemple le signe $+1$. Puisque $V$ est $k$-universel, un même vecteur $x\in V$ respecte toutes ces prescriptions. Les coordonnées extérieures à $S$ ne contribuent pas au produit scalaire, d’où
$$\langle x,v\rangle=\sum_{j\in S}|v_j|>0.$$
C’est incompatible avec $v\in V^\perp$. Finalement,
$$\boxed{|\{j:v_j\ne0\}|\ge k+1.}$$

### Q25
> [!INDICATION]
> Pour majorer la probabilité d’appartenir à un espace, ne garder qu’une équation nécessaire d’appartenance.

> [!INDICATION]
> Enlever les poids nuls avant d’appliquer Q20. Quelle est la dimension pertinente de la ligne aléatoire restante ?

#### Solution

Fixons $V$ et un vecteur non nul $v\in V^\perp$. Toute combinaison linéaire d’éléments de $V$ est encore orthogonale à $v$. On a donc l’inclusion
$$\{L_1\in\operatorname{Vect}(V)\}\subseteq\{\langle L_1,v\rangle=0\}.$$

Notons $S$ le support de $v$ et $m=|S|$. Pour un vecteur normal à coordonnées entières, les coefficients conservés sur $S$ ont automatiquement un module au moins égal à $1$. On peut choisir un tel vecteur par Q13, en extrayant de $V$ une base de son espace engendré, de dimension strictement inférieure à $n$.

Le raisonnement vaut même si $v$ est un vecteur réel déjà fixé : divisons simplement tous les coefficients par $\delta=\min_{j\in S}|v_j|$. Ils ont alors le module requis sur $S$ et la condition de nullité ne change pas. La restriction de la ligne à $S$ est uniforme sur $C_m$, puisque ses $m$ signes sont indépendants. Si la somme normalisée est nulle, elle appartient à l’intervalle ouvert $(-1,1)$.

D’après Q24, $m\ge k+1$. Pour $k$ assez grand, on a donc $m\ge n_0$ et Q20 en dimension $m$ donne
$$\mathbb P(\langle L_1,v\rangle=0)\le\frac1{\sqrt m}.$$
C’est même au plus $1/\sqrt{k+1}$. En particulier,
$$\boxed{\mathbb P(L_1\in\operatorname{Vect}(V))\le\mathbb P(\langle L_1,v\rangle=0)\le k^{-1/2}.}\tag{5}$$

> [!PIEGE]
> Appliquer Q20 en dimension $n$ donnerait à tort $1/\sqrt n$ si certains poids étaient nuls. Le nombre qui gouverne l’estimation est celui des coordonnées effectivement présentes dans l’équation.

### Q26
> [!INDICATION]
> Pour chaque rang de la somme, fixer les premières lignes. Distinguer les réalisations selon l’universalité de leur ensemble.

> [!INDICATION]
> Sur les réalisations non universelles, il n’est pas nécessaire de contrôler finement la prochaine ligne : contrôler la probabilité de ces réalisations suffit.

#### Solution

L’hypothèse $t_n/n\to0$ donne $t_n\le n/2$ pour $n$ assez grand, donc $n-t_n\ge n/2$. Posons $k=\lfloor\ln n\rfloor$. Cet entier tend vers l’infini, ce qui permettra d’appliquer Q25. Pour $n-t_n+1\le j\le n-1$, le nombre $j$ de lignes est au moins $n/2$ : c’est la condition nécessaire pour appliquer Q23.

Rappelons que $U_j$ concerne **l’ensemble des lignes** $V_j=\{L_1,\ldots,L_j\}$, et que $D_j$ signifie que la ligne suivante appartient à leur **espace engendré** $H_j$. Fixons une réalisation des $j$ premières lignes.

- **Si $U_j$ est réalisé**, $V_j$ est $k$-universel et $H_j$ est un sous-espace propre car $j<n$. Son orthogonal contient donc un vecteur non nul. La ligne suivante a, conditionnellement aux valeurs fixées, exactement la loi uniforme utilisée en Q25. La probabilité conditionnelle de $D_j$ est au plus $1/\sqrt{k+1}$, d’après la borne obtenue dans cette question.
- **Si $U_j$ n’est pas réalisé**, on majore la probabilité conditionnelle de $D_j$ par $1$. Ces réalisations ont une probabilité totale d’au plus $1/n$, d’après (4).

En moyennant les deux contributions, on trouve
$$\begin{aligned}
\mathbb P(D_j)
&\le \frac{\mathbb P(U_j)}{\sqrt{k+1}}+\mathbb P(U_j^c)\\
&\le\frac1{\sqrt{k+1}}+\frac1n.
\end{aligned}$$
Or $k+1>\ln n$, et $1/n\le1/\sqrt{\ln n}$ pour $n$ assez grand. Chaque terme est donc au plus $2/\sqrt{\ln n}$. Pour $t_n\ge1$, il y a $t_n-1$ indices, et la somme est vide si $t_n=0$. La majoration par $t_n$ termes suffit :
$$\boxed{\sum_{j=n-t_n+1}^{n-1}\mathbb P(D_j)\le\frac{2t_n}{\sqrt{\ln n}}.}\tag{6}$$

> [!METHODE]
> C’est à la ligne **suivante** qu’on applique Q25. Les lignes déjà utilisées pour construire $V_j$ appartiennent, elles, à $H_j$ avec certitude. Fixer les premières lignes évite de traiter le vecteur normal comme s’il avait été choisi indépendamment d’elles.

## Partie F — Théorème de Komlós

L’estimation (3) décroît vite lorsqu’on s’éloigne du dernier rang ; (6) est adaptée aux derniers rangs, à condition de ne pas en prendre trop. Il reste à satisfaire ces deux exigences avec une même coupure.

### Q27
> [!INDICATION]
> Couper la somme de (2) juste avant le premier indice traité par (6). Calculer la somme géométrique sur le premier morceau.

> [!INDICATION]
> Chercher ensuite une suite qui tende vers l’infini, mais assez lentement pour que le second morceau tende lui aussi vers zéro.

#### Solution

Accordons-nous provisoirement un entier naturel $t_n$ avec $1\le t_n<n$. Pour les indices jusqu’à $n-t_n$ inclus, la majoration dimensionnelle (3) donne
$$\begin{aligned}
\sum_{j=1}^{n-t_n}\mathbb P(D_j)
&\le 2^{-n}\sum_{j=1}^{n-t_n}2^j\\
&=2^{1-t_n}-2^{1-n}\\
&\le 2^{1-t_n}.
\end{aligned}$$
Pour que ce premier majorant tende vers zéro, il suffit de faire tendre $t_n$ vers l’infini.

La somme restante commence exactement à $n-t_n+1$. Pour une suite croissante d’entiers naturels telle que $t_n=o(n)$, (6) la majore par $2t_n/\sqrt{\ln n}$ à partir d’un certain rang. La seconde exigence est donc $t_n=o(\sqrt{\ln n})$. Les deux exigences sont compatibles : prenons
$$t_n=\left\lfloor(\ln n)^{1/4}\right\rfloor\qquad(n\ge1).$$
Cette suite croissante tend vers l’infini et son rapport à $\sqrt{\ln n}$ tend vers zéro. Elle vérifie en particulier l’hypothèse $t_n=o(n)$.

Par (2) et les deux estimations,
$$\mathbb P(\det M^{(n)}=0)\le 2^{1-t_n}+\frac{2t_n}{\sqrt{\ln n}}$$
pour $n$ assez grand. Le membre de droite tend vers zéro. Puisqu’une probabilité est positive ou nulle,
$$\boxed{\lim_{n\to\infty}\mathbb P(\det M^{(n)}=0)=0.}$$
C’est bien la probabilité d’**inversibilité** qui tend vers $1$, et non l’affirmation que toutes les matrices de signes de taille assez grande seraient inversibles.

## Bilan

- **Compter par projection.** Après le pivot de Gauss, $d$ coordonnées suffisent à identifier un point d’un sous-espace de dimension $d$. Sur le cube, cela donne un majorant de cardinal sans avoir à décrire tous les sommets admissibles.
- **Traduire une probabilité en dénombrement.** Une ligne de signes correspond à une partie de $I_n$. La séparation de deux sommes associées à des parties emboîtées transforme une condition sur un intervalle en condition d’anti-chaîne.
- **Choisir une équation utile.** L’universalité interdit les vecteurs normaux à petit support. Une seule équation de l’espace engendré fait alors intervenir assez de signes indépendants pour que la prochaine ligne ait peu de chances de la satisfaire.
- **Vérifier la sommabilité des estimations.** Sommer (3) jusqu’à $n-1$ donne un majorant qui tend vers $1$, non vers $0$. Même une borne qui tend vers zéro pour chaque terme, telle que celle de Q26, ne suffit pas si on l’additionne trop de fois. Le choix de $t_n$ résout précisément cette difficulté.
