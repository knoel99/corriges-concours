# ENS MP — Mathématiques-informatique 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Autour des carrés latins** est une épreuve de quatre heures, sans calculatrice, commune aux ENS de Paris et de Lyon pour les filières MP et PC (groupe I). Elle compte 27 questions. Un même problème revient sous trois formes. Comment obtenir chaque symbole exactement une fois, puis, quand il y a plus de cases que de symboles, exactement le même nombre de fois ?

- **Partie 1, Q1.1 à Q1.8.** L'algorithme d'Euclide appliqué aux colonnes d'une matrice donne une forme triangulaire. Ses pivots permettent de choisir un domaine de bijectivité pour un calcul de restes.
- **Partie 2, Q2.1 à Q2.9.** On classe les petits carrés latins et on cherche à superposer deux carrés sans répéter un couple de symboles. Les groupes et le calcul modulo $n$ fournissent à la fois des constructions et des obstacles.
- **Partie 3, Q3.1 à Q3.10.** On énumère des tailles minimales, puis on construit un tableau pour toute taille compatible. Les quatre dernières questions relient les pgcd, les opérations par blocs et la récurrence sur la dimension.

**Gestion du temps.** On peut consacrer environ une heure à chacune des deux premières parties, puis une heure cinquante à la troisième et dix minutes à la relecture. Q1.1, Q1.2, Q2.1, Q2.2 et Q2.6 s'abordent directement. En cas de blocage sur l'isomorphisme de Q2.3, reprendre en Q2.5. Pour garder du temps pour Q3.10, il est utile de noter en marge ce que garantit chacune des propriétés numérotées de Q3.7.

**Notations.** Les indices commencent à $0$. On écrit les vecteurs sans flèche et on note $\mathcal N_n$ l'ensemble des entiers de $0$ à $n-1$. Pour un vecteur $c$ de longueurs strictement positives, la boîte $\mathcal N_c$ est le produit des $\mathcal N_{c_i}$. Le symbole $\wedge$ désigne le pgcd. Pour calculer $A_a(x)$, on forme le produit $Ax$. On réduit ensuite sa coordonnée $i$ modulo $a_i$.

## Partie 1 — Quelques propriétés des matrices carrées entières

**Forme d'Hermite d'une matrice carrée entière**

**Rappel de cours.** Une matrice carrée entière est unimodulaire si son déterminant vaut $1$ ou $-1$. Les matrices élémentaires du sujet permettent d'exécuter des opérations réversibles sur les colonnes. On suit à la fois leurs effets sur la matrice et sur les coefficients entiers des combinaisons de colonnes.

### Q1.1

> [!INDICATION]
> Écrire la colonne d'indice $k$ du produit $AE_{i,j}$ en regardant la colonne $k$ du second facteur.

> [!INDICATION]
> Pour inverser une soustraction de colonnes, calculer le carré de $E_{i,j}$ lorsque les indices sont distincts.

#### Solution

Le produit $E_{i,j}e_k$ est nul si $k\ne j$. Dans le cas contraire, on obtient le vecteur de base $e_i$. En multipliant par $A$ à gauche, on lit directement l'image de chaque vecteur de base.

Notons $C_j$ la colonne d'indice $j$ de $A$. La seule colonne éventuellement non nulle de $AE_{i,j}$ est celle d'indice $j$, égale à $C_i$. On en déduit les opérations suivantes pour $i\ne j$.

- **Échange.** Le facteur $P_{i,j}$ échange $C_i$ et $C_j$. Son déterminant vaut $-1$ et il est son propre inverse.
- **Changement de signe.** Le facteur $S_i$ remplace $C_i$ par $-C_i$. Son déterminant vaut $-1$ et il est son propre inverse.
- **Soustraction.** Le facteur $R_{i,j}$ remplace $C_j$ par $C_j-C_i$. Son déterminant vaut $1$ et son inverse est $I+E_{i,j}$.

Les déterminants résultent de l'alternance et de la multilinéarité appliquées à $I$. Répéter un échange ou un changement de signe rétablit les colonnes initiales. Pour vérifier le dernier inverse, on utilise $E_{i,j}^2=0$ pour $i\ne j$. Enfin $P_{i,i}=I$. **Tous ces inverses sont entiers.**

> [!PIEGE]
> Dans $AR_{i,j}$, c'est la colonne $j$ qui change. À gauche de $A$, le même facteur agirait sur la ligne $i$. Le cas $P_{i,i}$ intervient lorsque le minimum de la figure 1 est déjà dans la première colonne.

### Q1.2

> [!INDICATION]
> Isoler l'effet d'un tour de boucle sur les coefficients de la première ligne. Distinguer le premier calcul de l'ensemble $C$ de ceux de fin de tour.

> [!INDICATION]
> Chercher un entier strictement décroissant d'un tour au suivant. Pour l'invariance des pgcd, raisonner sur un diviseur commun quelconque.

#### Solution

Comme $E_{0,j}^2=0$ pour $j>0$, la formule du binôme donne pour tout entier naturel $q$

$$
R_{0,j}^q=I-qE_{0,j}.
$$

Une puissance exécute donc en une opération la soustraction d'un multiple entier de la colonne de tête.

La figure 1 rend d'abord positifs ou nuls les coefficients de la ligne $0$. Si elle est nulle, la boucle ne s'exécute pas. Sinon, chaque tour place un plus petit coefficient strictement positif $m$ en tête. Pour chaque $j>0$, on calcule le quotient euclidien $q$ de l'entrée $A(0,j)$ par ce minimum. On soustrait alors $qC_0$ à $C_j$. La nouvelle entrée est le reste euclidien.

Dès le deuxième test, seuls les indices non nuls sont retenus dans $C$. Si un tour supplémentaire est nécessaire, son minimum est donc strictement compris entre $0$ et le minimum précédent. **La boucle se termine** par décroissance stricte dans les entiers positifs.

Sur chaque ligne, tout diviseur commun des anciennes entrées divise les nouvelles. Les opérations inverses étant entières, la réciproque vaut aussi. **Tous les pgcd de lignes sont conservés**, y compris pour une ligne nulle. À la sortie, seule la première entrée de la ligne $0$ peut être non nulle. Si $g$ est le pgcd initial de cette ligne, on obtient donc

$$
\boxed{(g,0,\ldots,0)}
$$

**Exemple.** Sur la ligne $(6,-4)$, le changement de signe donne $(6,4)$. Après échange, on divise $6$ par $4$ et l'on obtient $(4,2)$. Au tour suivant, $2$ passe en tête et le dernier reste est nul. La ligne finale est $(2,0)$.

> [!METHODE]
> Dans une preuve de correction de boucle, distinguer ce qui reste vrai pendant le calcul, ici la conservation des diviseurs communs, de ce qui garantit l'arrêt, ici le minimum positif. Le nombre de coefficients non nuls peut rester constant pendant un tour.

### Q1.3

> [!INDICATION]
> Après la première ligne, chercher les colonnes sur lesquelles il est encore possible d'agir sans modifier les zéros obtenus.

> [!INDICATION]
> Pour la seconde réduction, regarder quelles lignes sont inchangées lorsqu'on ajoute un multiple de la colonne $i$ à une colonne plus à gauche.

#### Solution

Le but intermédiaire est de fabriquer $H$ en multipliant $A$ à droite. Si l'on enregistre les changements dans une matrice $U$, il faudra donc inverser cette matrice pour revenir à l'égalité demandée.

Initialiser $H$ par copie de $A$. Prendre $U=I$. À chaque opération sur les colonnes de $H$, effectuer la même sur $U$.

1. Parcourir les lignes dans l'ordre croissant. Sur la ligne $i$, appliquer l'algorithme de Q1.2 aux colonnes d'indices $i$ à $n-1$. La première colonne de ce groupe reçoit le pivot. Les opérations portent sur les colonnes entières. Dans ces colonnes, les lignes précédentes sont déjà nulles. Si la portion de ligne traitée est nulle, ne rien faire.
2. On obtient ainsi une matrice triangulaire inférieure à diagonale positive ou nulle. Si $\det A\ne0$, tous les pivots sont strictement positifs. Parcourir à nouveau les lignes dans l'ordre croissant à partir de l'indice $1$. Pour chaque $j<i$, effectuer la division euclidienne de $H(i,j)$ par $H(i,i)$. Pour son quotient $q$, appliquer

$$
C_j\gets C_j-qC_i.
$$

Cette opération laisse intactes les lignes précédentes et toute la diagonale. Elle impose pour $j<i$ les deux bornes

$$
\boxed{H(i,j)\in\{0,\ldots,H(i,i)-1\}}.
$$

Le produit $U$ est unimodulaire et $H=AU$ tout au long du calcul. En prenant $Q=U^{-1}$, on a bien

$$
\boxed{A=HQ}.
$$

**Exemple de réduction complète.** Prenons la première ligne de Q1.2 et ajoutons une seconde ligne,

$$
A=\begin{pmatrix}6&-4\\-5&4\end{pmatrix}.
$$

Les combinaisons $C_0+C_1$ et $2C_0+3C_1$ placent le pgcd en tête et annulent la seconde entrée. Leur matrice de passage a pour déterminant $1$. On obtient

$$
\begin{pmatrix}2&0\\-1&2\end{pmatrix}.
$$

Le reste euclidien de $-1$ modulo $2$ vaut $1$. On ajoute donc la seconde colonne à la première, d'où

$$
H=\begin{pmatrix}2&0\\1&2\end{pmatrix}.
$$

> [!PIEGE]
> Si la matrice est singulière, la triangularisation reste possible. La seconde étape demande de diviser par les pivots. C'est à cet endroit que sert l'hypothèse sur le déterminant.

### Q1.4

> [!INDICATION]
> Appliquer Q1.3 et regarder ce que vaut le produit des termes diagonaux dans le cas unimodulaire.

> [!INDICATION]
> Pour exprimer une addition de colonnes avec les opérations autorisées, changer provisoirement le signe de la colonne ajoutée.

#### Solution

Les changements de colonnes de Q1.3 ont des déterminants de valeur absolue $1$. La valeur absolue du déterminant est donc la même pour $A$ et pour $H$.

Si $A$ est unimodulaire, le produit des pivots positifs de $H$ vaut $1$. Tous valent donc $1$, et la réduction des coefficients sous la diagonale donne $H=I$. Ainsi $A=U^{-1}$. Les soustractions de multiples entiers de colonnes sont des puissances de matrices $R_{i,j}$, et

$$
R_{i,j}^{-1}=S_iR_{i,j}S_i.
$$

En renversant l'ordre des opérations et en utilisant Q1.1, **toute matrice unimodulaire est produit de matrices élémentaires**, donc inversible sur $\mathbb Z$.

Réciproquement, si $AB=I$ avec $B$ entière, le produit des deux déterminants entiers vaut $1$. Il s'ensuit que $|\det A|=1$. **Les inversibles de $\mathcal M_n(\mathbb Z)$ sont exactement les matrices unimodulaires.**

> [!METHODE]
> Construire l'inverse à coefficients entiers est plus exigeant que prouver l'inversibilité sur les rationnels. Par exemple, la matrice $2I$ est inversible sur $\mathbb Q$ mais son inverse a des coefficients diagonaux non entiers.

### Q1.5

> [!INDICATION]
> Pour comparer deux décompositions, isoler une matrice qui s'exprime à la fois avec les facteurs triangulaires et avec les facteurs unimodulaires.

> [!INDICATION]
> Une fois sa diagonale connue, comparer les entrées sous la diagonale ligne par ligne. Utiliser l'unicité du reste euclidien.

#### Solution

**Rappel de cours.** L'inverse d'une matrice triangulaire inférieure inversible est triangulaire inférieur. Sa diagonale est formée des inverses des termes diagonaux initiaux, comme on le voit en résolvant successivement les systèmes triangulaires de seconds membres $e_j$.

L'existence résulte de Q1.3. Supposons $\det A\ne0$ et considérons deux décompositions réduites $A=HQ$ et $A=H'Q'$. La matrice $U=Q(Q')^{-1}$ est unimodulaire et $H'=HU$. Comme $U=H^{-1}H'$, elle est triangulaire inférieure à diagonale strictement positive. Ses termes diagonaux entiers ont pour produit $1$, donc valent tous $1$. En particulier $H$ et $H'$ ont même diagonale.

La ligne $0$ de $U$ est celle de $I$. Supposons les lignes d'indices inférieurs à $i$ identiques à celles de $I$. Pour $j<i$, le produit donne

$$
H'(i,j)-H(i,j)=H(i,i)U(i,j).
$$

Le membre de gauche a une valeur absolue strictement inférieure à $H(i,i)$. Il est donc nul et $U(i,j)=0$. Par récurrence $U=I$, d'où $H'=H$ puis $Q'=Q$. **La décomposition réduite est unique.**

> [!PIEGE]
> Deux matrices triangulaires à même diagonale peuvent être différentes. Par exemple, dans le calcul de Q1.3, les matrices intermédiaire et finale ont les mêmes pivots. C'est la condition sur les restes qui sélectionne une seule d'entre elles.

## Partie 1 (suite) — Équations en nombres entiers et opérations « modulo »

**Rappel de cours.** Deux entiers ont même reste modulo $b$ lorsque leur différence est un multiple de $b$. Regroupons les modules sur la diagonale de $D=\operatorname{diag}(a)$. Pour que tous les restes de $Ax$ soient nuls, il faut et il suffit d'avoir $Ax=Dy$ pour un vecteur entier $y$. C'est ce qui permet de revenir au calcul matriciel de la première moitié de la partie.

### Q1.6

> [!INDICATION]
> Partir de deux points de même image et borner leur différence coordonnée par coordonnée.

> [!INDICATION]
> Pour la réciproque, décomposer chaque coordonnée signée en différence de deux entiers positifs ou nuls.

#### Solution

Même si les coordonnées initiales sont positives ou nulles, la différence de deux points peut avoir des signes quelconques. Il faut déterminer précisément quels vecteurs différences sont réalisables.

Deux points $u,v$ de $\mathcal N_c$ ont même image si et seulement si $A_a(u-v)=0$. Leur différence $x$ vérifie $|x_i|<c_i$ pour tout $i$. Inversement, pour tout vecteur entier satisfaisant ces bornes, posons

$$
u_i=\max(x_i,0),
$$

$$
v_i=\max(-x_i,0).
$$

Ces deux points de $\mathcal N_c$ ont pour différence $x$. Il existe donc une collision exactement lorsqu'il existe une solution non nulle de la congruence dans cette boîte de différences. **L'injectivité équivaut à l'unicité de la solution nulle sous les bornes indiquées.**

> [!PIEGE]
> Pour $c_i=1$, la seule différence possible sur cette coordonnée vaut $0$. Plus généralement, les extrémités $\pm c_i$ sont exclues. En dimension un, l'application identité modulo $c_i$ est injective sur les représentants, bien que $c_i$ ait la même image que $0$.

### Q1.7

> [!INDICATION]
> Transformer la congruence en une égalité de vecteurs entiers avec la matrice diagonale des modules.

> [!INDICATION]
> Dans une combinaison entière non nulle des colonnes de la forme d'Hermite, examiner le premier coefficient de combinaison non nul.

#### Solution

On cherche à appliquer le critère de Q1.6. Pour cela, on va décrire exactement l'ensemble des solutions de la congruence avant de lui imposer les bornes sur les coordonnées.

Posons $D=\operatorname{diag}(a)$. La matrice $A^{-1}$ est entière par Q1.4. Écrivons $A^{-1}D=HQ$ avec $H$ de diagonale $c$. La congruence nulle équivaut à l'existence d'un vecteur entier $y$ tel que $Ax=Dy$. Ses solutions s'écrivent donc $x=HQy$. Comme $Q$ permute les vecteurs entiers, l'ensemble des solutions est exactement $H\mathbb Z^n$.

Soit $x=Ht$ avec $t\ne0$. Appelons $i$ le premier indice tel que $t_i\ne0$. La triangularité donne $x_i=c_it_i$, donc $|x_i|\ge c_i$. La Q1.6 établit l'injectivité. Par les déterminants et l'unimodularité de $A$ et $Q$,

$$
\prod_i c_i=\prod_i a_i.
$$

Les ensembles finis ont même cardinal. **La restriction de $A_a$ à $\mathcal N_c$ est bijective sur $\mathcal N_a$.**

**Exemple avec deux modules distincts.** Pour $a=(2,3)$, choisissons

$$
A=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

La matrice à réduire et sa forme d'Hermite sont

$$
A^{-1}D=\begin{pmatrix}2&-3\\0&3\end{pmatrix},
$$

$$
H=\begin{pmatrix}1&0\\3&6\end{pmatrix}.
$$

On obtient ses colonnes par les combinaisons $2C_0+C_1$ et $3C_0+2C_1$. La matrice de ce changement de colonnes a pour déterminant $1$. La boîte de départ a pour longueurs $(1,6)$. L'image de $(0,t)$ est le couple des restes de sa seconde coordonnée modulo $2$ et $3$. Les six valeurs possibles de $t$ fournissent tous les couples.

> [!METHODE]
> Pour exploiter une matrice triangulaire inférieure, balayer les indices dans l'ordre croissant. Au premier indice actif, les colonnes suivantes sont nulles sur la ligne examinée.

### Q1.8

> [!INDICATION]
> Dans le sens direct, factoriser $A$ et utiliser la coprimalité des pivots avec le module commun.

> [!INDICATION]
> Dans le sens inverse, choisir des antécédents des vecteurs de base réduits modulo $a$, puis regrouper ces antécédents dans une seule matrice.

#### Solution

**Rappel de cours.** Quand $b$ est premier avec $a$, une identité de Bézout donne son inverse modulo $a$. On peut alors simplifier une congruence par $b$, même si le module n'est pas premier.

Notons ici $a$ le module commun. La boîte de départ et celle d'arrivée sont toutes deux $\mathcal N_a^n$. Pour $a=1$, la boîte est un singleton et la condition de coprimalité est toujours vérifiée.

Soit $a>1$. Si $\det A\wedge a=1$, alors $\det A\ne0$. Écrivons $A=HQ$ comme en Q1.5. Chaque pivot de $H$ est premier avec $a$ puisque leur produit vaut $|\det A|$. Pour une solution de $Ax\equiv0\pmod a$, posons $t=Qx$. La première ligne de $Ht\equiv0\pmod a$ donne $t_0\equiv0\pmod a$ par coprimalité du premier pivot. Si les coordonnées précédentes sont nulles modulo $a$, la ligne $i$ donne

$$
H(i,i)t_i\equiv0\pmod a.
$$

Par Bézout, $t_i$ est nul modulo $a$. On en déduit successivement que $t$, puis $x=Q^{-1}t$, sont nuls modulo $a$. La Q1.6 donne l'injectivité.

Inversement, en cas de surjectivité, choisir pour chaque $j$ un antécédent entier $b_j$ de $e_j\bmod a$. En juxtaposant ces colonnes on obtient des matrices entières $B,C$ telles que

$$
\boxed{AB=I+aC}.
$$

Le déterminant étant un polynôme à coefficients entiers, on a $\det(A)\det(B)\equiv1\pmod a$, donc $\det A\wedge a=1$. Cette construction vaut aussi pour $a=1$.

Tout entier possède un représentant modulo $a$ dans $\mathcal N_a$. La surjectivité sur le domaine entier équivaut donc à celle sur la boîte, où départ et arrivée ont même cardinal. **Injectivité, surjectivité et bijectivité sur la boîte sont équivalentes à**

$$
\boxed{\gcd(\det A,a)=1}.
$$

**Test.** Modulo $6$, la matrice

$$
\begin{pmatrix}2&3\\3&2\end{pmatrix}
$$

a pour déterminant $-5$, premier avec $6$. Elle induit une bijection, bien qu'aucune de ses quatre entrées ne soit inversible modulo $6$. Un pivot choisi directement dans la matrice de départ pourrait donc empêcher une élimination naïve.

> [!PIEGE]
> La réduction des entrées du vecteur de départ modulo un même entier conserve toutes les congruences du produit. Avec plusieurs modules différents, ce raisonnement exige une justification supplémentaire. C'est pourquoi Q1.7 part des solutions de $Ax=Dy$.

## Partie 2 — Quelques propriétés des carrés latins

**Carrés latins et groupes**

Dans un carré latin d'ordre $n$, chaque ligne et chaque colonne est une permutation de $\mathcal N_n$. On peut lire la case $(i,j)$ comme le produit de $i$ par $j$. Un neutre bilatère se reconnaît à une ligne et à une colonne de même indice qui reproduisent les en-têtes.

**Rappel de cours.** La table d'un groupe fini est latine. Multiplier à gauche ou à droite par un élément fixé est une bijection, dont l'inverse s'obtient en multipliant du même côté par l'élément inverse. L'équivalence du sujet autorise trois permutations indépendantes, sur les lignes, les colonnes et les symboles.

### Q2.1

> [!INDICATION]
> Essayer une loi modulaire qui ne traite pas les deux variables de la même façon. Pour obtenir un neutre, regarder les en-têtes que devraient reproduire la ligne et la colonne d'indice zéro.

> [!INDICATION]
> Une fois le bord normalisé, compléter les petites tables. Pour les dénombrer, compter d'abord les bords possibles.

#### Solution

On appelle ici **réduit** un carré dont la ligne $0$ et la colonne $0$ sont toutes deux dans l'ordre naturel. La loi associée vérifie alors les deux égalités exigées d'un neutre.

La loi $i\star j=(i-j)\bmod 3$ donne un carré latin, car à indice fixé l'autre variable parcourt tous les résidus par une bijection. Un neutre à gauche $e$ imposerait $e\equiv 2j\pmod3$ pour tout $j$, ce qui est impossible.

Pour réduire un carré latin, renommer les symboles de sa première ligne afin d'y lire $0,1,\ldots,n-1$. Permuter ensuite les lignes d'indices non nuls pour obtenir le même ordre dans la première colonne. **Le carré équivalent obtenu admet $0$ comme neutre bilatère.**

Pour $n$ de $1$ à $3$, les carrés ainsi réduits sont respectivement

$$
A_1=\begin{pmatrix}0\end{pmatrix},
$$

$$
A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix},
$$

$$
A_3=\begin{pmatrix}0&1&2\\1&2&0\\2&0&1\end{pmatrix}.
$$

Les deux premiers sont forcés. À l'ordre $3$, supposons qu'on place $0$ en $(1,1)$. Il faudrait alors inscrire $2$ en $(1,2)$ sous le même symbole. Le choix de $2$ en $(1,1)$ impose le reste. Ces trois tables sont celles de l'addition modulo $n$.

Il y a $n!$ choix de première ligne, puis $(n-1)!$ choix de première colonne. Pour chaque bord, la réduction précédente est déterminée et réversible une fois ce bord fixé. Il y a donc une unique complétion par bord.

**Il y a une seule classe pour chacune des trois tailles.** Le nombre de carrés latins est respectivement **1, 2 et 12**.

> [!PIEGE]
> Les trois permutations d'une équivalence ne donnent pas nécessairement trois choix indépendants de carré final. Compter les bords puis les complétions évite de compter deux fois le même carré. Pour $n=3$, une première ligne fixée laisse seulement deux ordres possibles pour achever la première colonne.

### Q2.2

> [!INDICATION]
> Chercher une loi définie sur tous les ensembles de résidus modulo $n$ et pour laquelle on sait résoudre une équation à une inconnue.

#### Solution

Pour vérifier qu'une ligne contient chaque symbole une fois, on peut fixer la ligne $i$ et le symbole $s$, puis chercher s'il y a une unique colonne $j$ qui convient.

**Oui, pour tout $n\ge1$.** Le carré défini par

$$
\boxed{A(i,j)=(i+j)\bmod n}
$$

est latin, car ses lignes et ses colonnes sont des translations de l'ensemble des résidus modulo $n$.

Ici la colonne cherchée est le reste de $s-i$ modulo $n$. La même soustraction donne la ligne quand la colonne est fixée. La construction fonctionne même lorsque $n$ est composé.

### Q2.3

> [!INDICATION]
> Écrire l'associativité dans $H$ sans changer aucune parenthèse dans $G$, puis simplifier la bijection extérieure.

> [!INDICATION]
> Choisir les variables extrêmes grâce à la surjectivité de $g$ et de $h$. Faire apparaître le neutre des deux côtés, puis d'un seul côté à la fois.

#### Solution

**Sens des applications.** Les lettres $x,y,z$ appartiennent à $H$. Les deux bijections $g,h$ envoient $H$ dans $G$. La bijection $f$ va en sens inverse. Pour commencer, les deux développements sont

$$
(x\star y)\star z=f\big(g(f(g(x)\bullet h(y)))\bullet h(z)\big),
$$

$$
x\star(y\star z)=f\big(g(x)\bullet h(f(g(y)\bullet h(z)))\big).
$$

Notons $e$ le neutre de $G$. Posons $U=gf$ et $V=hf$, les compositions se lisant de droite à gauche. Par associativité dans $H$, les deux parenthésages de $x\star y\star z$ sont égaux. En les développant puis en simplifiant par l'injectivité de $f$, on obtient

$$
U(g(x)\bullet h(y))\bullet h(z)=g(x)\bullet V(g(y)\bullet h(z)).
$$

Par surjectivité, on peut imposer simultanément $g(x)=e$ et $h(z)=e$. Il vient $Uh=Vg$, soit

$$
\boxed{hfg=gfh}.
$$

Notons $k$ cette bijection de $H$ sur $G$. Imposons seulement $h(z)=e$, puis seulement $g(x)=e$. Grâce à la surjectivité, la même identité donne pour tous $u,v$ de $G$

$$
U(u\bullet h(y))=u\bullet k(y),
$$

$$
V(g(x)\bullet v)=k(x)\bullet v.
$$

Or $g(x\star y)=U(g(x)\bullet h(y))$, donc $g(x\star y)=g(x)\bullet k(y)$. En appliquant $V$ et la seconde identité,

$$
\boxed{k(x\star y)=k(x)\bullet k(y)}.
$$

Ainsi **$hfg$ est un isomorphisme**, sans avoir supposé l'associativité de $\bullet$.

> [!METHODE]
> Quand plusieurs bijections interviennent, écrire d'abord leurs domaines et leurs ensembles d'arrivée. Ici $gf$ et $hf$ agissent sur $G$. Les deux compositions vont de $H$ vers $G$. Le choix des deux variables extrêmes permet d'identifier ces compositions sans permuter de facteurs.

### Q2.4

> [!INDICATION]
> Travailler avec un carré réduit. Séparer les cas selon que tous les éléments autres que le neutre ont ou non le même carré égal au neutre.

> [!INDICATION]
> S'il existe un élément $a$ dont le carré est différent du neutre, renommer les éléments en commençant par $0,a,a\bullet a$. Compléter une ligne puis une colonne.

> [!INDICATION]
> Pour exclure une équivalence à toute table de groupe, chercher un défaut d'associativité dans une table ayant déjà un neutre.

#### Solution

Dans une table réduite, renommer simultanément les éléments des en-têtes et des cases préserve le neutre si le renommage fixe $0$. On peut donc choisir les lettres après avoir observé la diagonale.

Réduisons le carré d'ordre $4$ comme en Q2.1 et appelons $a,b,c$ les trois éléments autres que le neutre $0$.

Si chaque élément non nul a pour carré $0$, le produit de deux éléments non nuls distincts est le troisième élément non nul. En effet, la ligne et la colonne interdisent les deux facteurs et $0$. C'est la table du groupe de Klein, somme composante par composante sur deux bits.

Sinon, choisissons $a$ de carré non nul et appelons $b$ ce carré. On a $b\ne a$ par unicité dans la ligne de $a$. Prenons l'ordre $0,a,b,c$. La ligne de $a$ est $(a,b,c,0)$ puisque la dernière colonne contient déjà $c$ en tête. Dans la colonne de $a$, il reste $0$ et $c$. Ce dernier symbole figure déjà au début de sa propre ligne. La ligne de $b$ commence donc par $b,c$. Elle se termine par $0,a$ car $0$ occupe déjà la dernière colonne dans la ligne de $a$. La dernière ligne est forcée. On reconnaît l'addition modulo $4$.

Les représentants, dans cet ordre, sont

$$
K=\begin{pmatrix}
0&1&2&3\\
1&0&3&2\\
2&3&0&1\\
3&2&1&0
\end{pmatrix},
$$

$$
L=\begin{pmatrix}
0&1&2&3\\
1&2&3&0\\
2&3&0&1\\
3&0&1&2
\end{pmatrix}.
$$

S'ils étaient équivalents, Q2.3 donnerait un isomorphisme. Seul le second groupe possède un élément d'ordre $4$. Il y a donc **exactement deux classes**.

Considérons maintenant

$$
F=\begin{pmatrix}
0&1&2&3&4\\
1&0&3&4&2\\
2&3&4&0&1\\
3&4&1&2&0\\
4&2&0&1&3
\end{pmatrix}.
$$

Chaque ligne et chaque colonne est une permutation, et $0$ est neutre. Or $(1\bullet1)\bullet2=2$ tandis que $1\bullet(1\bullet2)=4$. Une équivalence à une table de groupe donnerait par Q2.3 un isomorphisme et imposerait l'associativité. Les tailles inférieures ont toutes été classées. **La taille minimale cherchée est donc $5$.**

**Comment chercher l'exemple d'ordre 5.** Partir du bord réduit. Pour forcer un défaut d'associativité, choisir $1\bullet1=0$. Si la loi était associative, appliquer deux fois à gauche la multiplication par $1$ rendrait chaque élément à lui-même. Choisissons pour cette ligne la permutation qui échange $0$ et $1$ et fait tourner $2,3,4$. C'est la deuxième ligne de $F$. On remplit ensuite chaque ligne avec les symboles encore disponibles dans ses colonnes. La table affichée prouve que cette tentative aboutit.

> [!PIEGE]
> L'absence de neutre dans un carré particulier n'exclut aucune classe d'équivalence, comme le montre Q2.1. Pour appliquer Q2.3, utiliser le carré réduit du côté de $G$ et la table du groupe du côté de $H$.

## Partie 2 (suite) — Carrés eulériens et carrés magiques

Un couple de carrés latins est eulérien quand chaque couple de symboles apparaît une fois. Pour un carré latin diagonal, chaque grande diagonale doit elle aussi être une permutation. Le carré magique demande pour sa part des sommes égales et des entrées distinctes choisies dans $\mathcal N_{n^2}$. Garder ces trois définitions séparées aide particulièrement en Q2.7.

### Q2.5

> [!INDICATION]
> Regrouper les cases par seconde composante du couple de symboles. Vérifier qu'un groupe de cases rencontre chaque colonne une seule fois.

> [!INDICATION]
> Dans la table d'addition modulo $2p$, sommer les symboles de la première composante sur un tel groupe de cases et calculer cette somme de deux façons.

#### Solution

On appelle transversale d'un carré latin un choix de cases qui rencontre une fois chaque ligne et chaque colonne et porte chaque symbole une fois. Le critère demandé revient à tester cette propriété dans $A$ sur les ensembles définis par $B$.

Les cases où $B$ vaut $j$ sont les $(i,\sigma_j(i))$. Il y en a une par ligne et une par colonne, donc $\sigma_j$ est une permutation. Deux couples de symboles ne peuvent coïncider que dans un même ensemble de ce type. Ainsi **l'orthogonalité équivaut, pour chaque $j$, à la distinction deux à deux des $A(i,\sigma_j(i))$**.

Pour un groupe cyclique d'ordre $2p$, numérotons les éléments par leurs exposants modulo $2p$ et réordonnons les cases de $B$ de la même manière. Cela préserve l'orthogonalité. On peut donc supposer $A(i,k)=(i+k)\bmod 2p$. La somme des représentants vaut

$$
S=p(2p-1).
$$

Si un orthogonal existait, les entrées de $A$ sur les positions de $j$ dans $B$ formeraient une permutation. Leur somme serait congrue à $S$. Or $i$ et $\sigma_j(i)$ parcourent chacun tous les résidus, ce qui donne une somme congrue à $2S$. Cela imposerait $S\equiv0\pmod{2p}$ alors que $S\equiv p\pmod{2p}$. **Une table cyclique d'ordre pair n'a aucun orthogonal.**

> [!METHODE]
> Pour réfuter l'existence d'une permutation satisfaisant une condition additive, additionner toutes les équations. La somme d'une liste est inchangée lorsqu'on la permute. Ici l'obstruction exclut même une seule transversale dans la table cyclique d'ordre pair.

### Q2.6

> [!INDICATION]
> Un entier entre $0$ et $n^2-1$ est déterminé par le quotient et le reste de sa division par $n$. Quel rôle peuvent jouer les deux symboles du couple ?

#### Solution

La condition sur les entrées et la condition sur les sommes se vérifient séparément. La première mobilise toutes les cases à la fois. La seconde demande seulement de connaître la liste des chiffres portée par chacune des lignes, colonnes et diagonales.

L'écriture à deux chiffres en base $n$ donne, pour $n\ge2$,

$$
\boxed{M(i,j)=nA(i,j)+B(i,j)}.
$$

L'orthogonalité assure que les $n^2$ entiers de $0$ à $n^2-1$ apparaissent chacun une fois. Sur chaque ligne, colonne et sur chacune des deux diagonales, les chiffres de chaque rang forment une permutation de $\mathcal N_n$. La somme commune est donc $(n+1)$ fois la somme des chiffres, soit

$$
\boxed{k=\frac{n(n^2-1)}2}.
$$

Pour $n=1$, la même formule donne le carré nul d'ordre $1$.

> [!METHODE]
> La somme de tous les entiers de $0$ à $n^2-1$ vaut $n^2(n^2-1)/2$. En la divisant par le nombre de lignes, on retrouve la constante magique. Ce contrôle permet de détecter un décalage d'une unité dans les symboles de départ.

### Q2.7

> [!INDICATION]
> Pour les impossibilités, comparer les deux sommes qui partent d'un même coin à l'ordre $2$, et suivre le symbole central à l'ordre $3$.

> [!INDICATION]
> Pour l'ordre $4$, coder les symboles par deux bits. Dans la table de Klein, essayer deux permutations différentes des colonnes qui fixent $0$ et font tourner les trois autres symboles.

#### Solution

Il faut répondre séparément aux trois questions d'existence. L'implication de Q2.6 ne fournit aucune réciproque. On examine donc les quatre tailles dans l'ordre.

**Les trois constructions existent aux ordres 1 et 4.** Il n'en existe aucune à l'ordre 2. **À l'ordre 3, seuls les carrés eulériens diagonaux sont impossibles** parmi les trois types demandés.

**Taille 1.** Le couple $(A_1,A_1)$ de Q2.1 est eulérien diagonal, et $A_1$ est magique.

**Taille 2.** Les deux carrés latins de Q2.1 s'obtiennent l'un de l'autre par échange des symboles. Leur superposition ne peut fournir quatre couples différents. Dans un carré magique, l'égalité des sommes de la première ligne et de la première colonne imposerait l'égalité des deux cases hors diagonale.

**Taille 3.** Prenons $A(i,j)=(i+j)\bmod3$ et $B(i,j)=(i-j)\bmod3$. Ces carrés sont latins. Leur somme et leur différence donnent $2i$ et $2j$ modulo $3$. Comme $2$ est inversible, on retrouve $i$ et $j$. Le couple est eulérien. Dans un carré latin diagonal, le symbole central serait exclu des huit autres cases par sa ligne, sa colonne et les deux diagonales, alors qu'il doit apparaître trois fois. Un carré magique de somme $12$ est

$$
M_3=\begin{pmatrix}7&0&5\\2&4&6\\3&8&1\end{pmatrix}.
$$

**Taille 4.** Prenons les deux carrés

$$
A=\begin{pmatrix}0&2&3&1\\1&3&2&0\\2&0&1&3\\3&1&0&2\end{pmatrix},
$$

$$
B=\begin{pmatrix}0&3&1&2\\1&2&0&3\\2&1&3&0\\3&0&2&1\end{pmatrix}.
$$

Dans les deux matrices, chaque ligne, chaque colonne et chacune des deux diagonales contiennent une fois chaque symbole. Le codage $4A+B$ contient une fois chaque entier de $0$ à $15$, ce qui prouve l'orthogonalité. Par Q2.6, c'est aussi un carré magique de somme $30$,

$$
M_4=\begin{pmatrix}0&11&13&6\\5&14&8&3\\10&1&7&12\\15&4&2&9\end{pmatrix}.
$$

**Retrouver les deux matrices de taille 4.** Écrivons les nombres de $0$ à $3$ sur deux bits. Notons $\oplus$ l'addition bit par bit modulo $2$, sans retenue. Soit $\tau$ le cycle $(1\ 2\ 3)$, qui fixe $0$. Les matrices précédentes ont été construites par

$$
A(i,j)=i\oplus\tau(j),
$$

$$
B(i,j)=i\oplus\tau^2(j).
$$

Leur caractère latin vient de la bijectivité des permutations et des translations. La somme sans retenue de deux symboles non nuls distincts est le troisième. Cela montre que $\tau$ préserve cette addition, les cas avec $0$ ou deux symboles identiques étant immédiats. Cela donne aussi

$$
A(i,j)\oplus B(i,j)=j.
$$

Le couple détermine donc $j$, puis $i$. Sur la diagonale principale, les deux matrices prennent respectivement les valeurs $\tau^2(i)$ et $\tau(i)$. Sur l'autre diagonale, l'indice de colonne est $3\oplus i$. On obtient les mêmes permutations translatées respectivement de $\tau(3)$ et de $\tau^2(3)$. Les deux diagonales conviennent.

> [!PIEGE]
> La table cyclique d'ordre $4$ est exclue par Q2.5. La table de Klein, utilisée ici, appartient à l'autre classe de Q2.4.

### Q2.8

> [!INDICATION]
> Fixer d'abord une variable, puis paramétrer chaque diagonale par l'indice de ligne. Relever les coefficients de la variable libre.

> [!INDICATION]
> Pour l'orthogonalité, écrire les deux symboles comme les coordonnées d'une même image et reprendre Q1.8 en dimension deux.

#### Solution

**Rappel de cours.** L'application $t\mapsto ut+v$ sur les résidus modulo $n$ est bijective si $u$ y admet un inverse. Inversement, posons $g=\gcd(u,n)$. Si $g>1$, les représentants $0$ et $n/g$ ont la même image. La constante $v$ n'a donc pas d'incidence sur le test.

À $i$ fixé, le coefficient de la variable est $b$. À $j$ fixé, il est $a$. Une translation est bijective et la multiplication par un entier permute les résidus si et seulement si cet entier est premier avec $n$. La condition nécessaire et suffisante pour que $A$ soit **latin** est donc

$$
\boxed{\gcd(ab,n)=1}.
$$

Les deux diagonales ont pour expressions modulo $n$ respectivement $(a+b)i$ et $(a-b)i+b(n-1)$. Il faut et il suffit d'ajouter la coprimalité des deux pentes avec $n$. Le critère pour être **latin diagonal** est

$$
\boxed{\gcd\big(ab(a+b)(a-b),n\big)=1}.
$$

Pour deux carrés déjà latins, l'application qui associe à une case le couple de ses symboles est donnée modulo $n$ par la matrice

$$
\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$

L'orthogonalité signifie que cette application est bijective. D'après Q1.8, son **critère nécessaire et suffisant** est

$$
\boxed{\gcd(ad-bc,n)=1}.
$$

> [!PIEGE]
> Pour un module composé, un déterminant non nul modulo $n$ ne suffit pas. Par exemple, modulo $6$, les formes $i+j$ et $i-j$ sont latines. Leur déterminant $-2$ est non nul modulo $6$. Pourtant les cases $(0,0)$ et $(3,3)$ donnent toutes deux le couple $(0,0)$.

### Q2.9

> [!INDICATION]
> Chercher des petits coefficients dont les sommes, les différences et le déterminant n'introduisent aucun facteur premier en dehors de $2$ et $3$.

> [!INDICATION]
> Pour obtenir la seconde forme, essayer de permuter les deux coefficients de la première. Utiliser ensuite le codage de Q2.6.

#### Solution

Pour $n>1$, les hypothèses garantissent l'inversibilité des résidus de $1,2,3$ et de leurs opposés. On peut donc choisir une forme dont les pentes diagonales sont la somme et la différence de deux de ces entiers. Le cas $n=1$ est déjà connu.

Lorsque $n$ est premier avec $6$, prenons

$$
A(i,j)=(i+2j)\bmod n,
$$

$$
B(i,j)=(2i+j)\bmod n.
$$

Les coefficients $1,2$ et les pentes $3,1,-1$ sont premiers avec $n$. Le déterminant vaut $-3$, lui aussi premier avec $n$. Les Q2.8 et Q2.6 montrent que **$nA+B$ est magique dès que $n$ est premier avec $6$**. Pour $n=5$, on obtient la somme $60$ et le carré

$$
\boxed{M_5=\begin{pmatrix}
0&11&22&8&19\\
7&18&4&10&21\\
14&20&6&17&3\\
16&2&13&24&5\\
23&9&15&1&12
\end{pmatrix}}.
$$

**Calcul d'une case.** À l'ordre $5$, prenons la case $(1,3)$. Les deux expressions avant réduction valent $7$ et $5$. Les chiffres sont donc $2$ et $0$, ce qui donne $10$. Les réductions portent sur les chiffres avant le calcul de la valeur magique.

> [!PIEGE]
> La condition sur $n$ est suffisante pour cette construction. Les exemples de Q2.7 montrent que certaines tailles exclues par cette condition possèdent bien des carrés magiques.

## Partie 3 — Hyper-rectangles latins

**Étude des tailles compatibles élémentaires**

Fixer l'indice $i$ laisse $\prod_{j\ne i}c_j$ cases. Si les $p$ symboles doivent y apparaître en même nombre, $p$ doit diviser ce produit pour chaque $i$. C'est la compatibilité. Une taille compatible est élémentaire si on ne peut la remplacer par une taille compatible différente dont chaque composante divise la composante correspondante.

**Rappel de cours.** Fixons un nombre premier $\alpha$ et un entier strictement positif $u$. La valuation de cet entier en ce premier est le plus grand exposant $r$ tel que $\alpha^r$ divise $u$. Elle transforme les produits en sommes. La divisibilité des entiers positifs se teste en comparant ces exposants premier par premier. La procédure de Q3.1 servira à répartir les exposants entre les composantes.

### Q3.1

> [!INDICATION]
> Commencer par réserver les boîtes qui doivent être pleines. Pour analyser la procédure, raisonner sur la dernière boîte du tableau encore disponible.

> [!INDICATION]
> Lorsque cette boîte n'est pas pleine, traduire la faisabilité du sous-problème en deux bornes sur son contenu. Examiner séparément le cas où elle est pleine.

#### Solution

Les boules sont identiques, mais les boîtes sont numérotées. Deux répartitions sont donc différentes dès qu'une boîte n'a pas le même contenu. On peut ainsi classer les solutions selon une coordonnée sans quotienter par des permutations.

On suppose les données entières naturelles et $d\ge1$. Le nombre de boîtes exigées pleines vérifie $c\le d$. Il faut au moins $cm$ boules et la capacité totale vaut $dm$. Réciproquement, remplissons $c$ boîtes. Les $n-cm$ boules restantes peuvent être placées successivement dans les autres boîtes, leur capacité totale étant $(d-c)m$. La condition exacte est donc **$0\le c\le d$ et $cm\le n\le dm$**.

La procédure $P$ de la figure 2 affecte d'abord la dernière des $d$ boîtes encore à remplir. Montrons par récurrence sur $d$ qu'elle parcourt toutes les répartitions admissibles une fois chacune.

- Si $d=1$, la seule affectation est de placer les $n$ boules dans la boîte $0$. Les hypothèses la rendent admissible.
- Si la dernière boîte reçoit $i<m$ boules, il reste à remplir au moins $c$ boîtes parmi les $d-1$ premières. Il faut et il suffit que $i$ appartienne à l'intervalle entier

$$
\left[\max(0,n-m(d-1)),\ \min(m-1,n-cm)\right].
$$

En effet, ce sont les contraintes $0\le i<m$ et $cm\le n-i\le (d-1)m$. Si $c=d$, l'intervalle est vide. La boucle effectue ainsi tous les appels admissibles pour une boîte non pleine.

- Si la dernière boîte est pleine, il faut $n\ge m$. Cette condition suffit, car $n-m$ ne dépasse pas $(d-1)m$ et permet encore de remplir au moins $\max(0,c-1)$ boîtes. C'est le dernier appel.

Les branches sont disjointes et $d$ décroît à chaque appel. **Chaque répartition apparaît exactement une fois dans le tableau au cas de base.** Le code imprimé ne prévoit ni affichage ni sauvegarde.

**Trace de la procédure.** Pour $P(3,2,1,3)$, la dernière boîte peut contenir zéro, une ou deux boules. Le parcours, regroupé par dernière boîte, est le suivant.

- Avec la dernière boîte vide, on obtient $(2,1,0)$ puis $(1,2,0)$.
- Avec une boule dans la dernière boîte, on obtient $(2,0,1)$ puis $(0,2,1)$.
- Avec la dernière boîte pleine, on obtient $(1,0,2)$ puis $(0,1,2)$.

La répartition $(1,1,1)$ ne remplit aucune boîte. Elle est bien absente du parcours.

> [!METHODE]
> Pour justifier une énumération récursive, prouver que les branches couvrent tous les cas et qu'elles sont disjointes. Il reste à vérifier que chaque appel satisfait les conditions d'entrée et que la taille du problème décroît.

### Q3.2

> [!INDICATION]
> Pour un premier fixé, remplacer les produits privés d'une composante par des sommes privées d'un exposant. Quelle suppression fait perdre le plus ?

> [!INDICATION]
> Si la taille est minimale, essayer de diviser une seule composante par ce premier. Séparer le cas d'un excès de valuation et celui d'un maximum isolé.

#### Solution

Diminuer une seule valuation d'une unité revient à diviser une composante par $\alpha$, opération autorisée dès que cette valuation est positive. Puisque $r>0$, la compatibilité garantit qu'il existe au moins une telle composante.

Fixons un facteur premier $\alpha$ d'exposant $r$ dans $p$. Notons $e_i$ son exposant dans $c_i$. Soient $S$ la somme des exposants et $m$ leur maximum. Le produit privé du facteur $c_i$ a pour exposant $S-e_i$. La compatibilité pour ce premier équivaut donc à

$$
\boxed{S\ge r+m}.
$$

Si l'inégalité est stricte, on peut diviser une composante d'exposant positif par $\alpha$. La somme diminue de $1$, le maximum n'augmente pas et les autres premiers ne sont pas affectés. On contredit l'élémentarité.

Si le maximum est atteint une seule fois, divisons la composante correspondante par $\alpha$. La somme $S$ et le maximum $m$ diminuent tous deux d'une unité. La compatibilité subsiste encore. Par conséquent, **pour une taille élémentaire, $S=r+m$ et au moins deux exposants valent $m$.**

**Exemple.** Pour $p=8$, considérons la taille $(8,4,2)$. Les exposants de $2$ sont $(3,2,1)$. Leur somme vaut $6$ et le maximum $3$. La somme minimale requise est atteinte, mais ce maximum est unique. Remplaçons la première longueur par $4$. Les produits hors d'une composante sont alors $8$, $8$ et $16$. Ils sont toujours divisibles par $8$.

> [!PIEGE]
> L'égalité sur la somme ne suffit donc pas pour la minimalité. Il faut regarder combien de fois le maximum est atteint.

### Q3.3

> [!INDICATION]
> Interpréter chaque exposant comme le contenu d'une boîte. Déterminer le nombre de boules, la capacité et le nombre minimal de boîtes pleines en fonction du maximum.

> [!INDICATION]
> Pour prouver la réciproque de Q3.2, quand une coordonnée est diminuée, chercher un maximum sur une autre coordonnée.

#### Solution

La procédure de Q3.1 autorise une borne supérieure sur les exposants. Pour que cette borne représente réellement le maximum, on doit garantir qu'elle est atteinte. La condition du sujet sur le nombre de boîtes pleines permet précisément de le faire.

Une taille élémentaire ne contient aucun facteur premier étranger à $p$, car on pourrait le supprimer. Les conditions de Q3.2, imposées pour chaque premier de $p$, sont alors suffisantes. En effet, diminuer strictement une composante par divisibilité abaisse l'un de ses exposants, disons $e_i$ pour $\alpha$. Choisissons un indice $j\ne i$ où cet exposant atteignait son maximum. Le produit hors $j$ avait pour exposant exactement $r$ et passe en dessous de $r$, même si d'autres composantes diminuent.

Pour $p=\alpha^r$, les $d$ exposants sont les contenus de boîtes de capacité $m$, dont deux au moins sont pleines. Leur somme vaut $r+m$. Les contraintes de Q3.1 donnent $2m\le r+m\le dm$. On utilise la procédure $P$ en ajoutant à sa feuille, juste après l'affectation de la boîte $0$, le traitement suivant.

```text
À la feuille de P
    émettre le tuple (α^boîte[0], …, α^boîte[d−1])

TaillesPuissance(α, r, d)
    pour m de plafond(r / (d−1)) à r
        P(r+m, m, 2, d)
    fin pour
```

Dans la ligne d'émission, $d$ désigne la dimension initiale, conservée pendant les appels. Le tuple est copié à chaque émission. **Il n'y a ni omission ni doublon**, car le maximum est déterminé par le tuple et Q3.1 assure l'unicité à maximum fixé.

Pour $p$ quelconque, factoriser $p$, lancer ce programme pour chaque puissance première exacte et parcourir le produit cartésien des listes. Pour chaque choix, multiplier les tuples composante par composante. L'unicité de la factorisation et le critère précédent justifient ce procédé. Pour $p=1$, seule la taille $(1,\ldots,1)$ est élémentaire.

**Deux exemples d'énumération.** Pour $p=8$ en dimension trois, les maxima possibles sont $2$ et $3$. Le premier conduit aux permutations de $(2,2,1)$, le second aux permutations de $(3,3,0)$. Les tailles cherchées sont donc les permutations de $(4,4,2)$ ou de $(8,8,1)$.

Toujours en dimension trois, prenons $p=30$. Les facteurs premiers $2,3,5$ ont tous pour exposant $1$. Chacun doit donc être placé dans exactement deux composantes. Omettons le facteur $2$ dans la première, le facteur $3$ dans la deuxième et le facteur $5$ dans la dernière. On trouve la taille $(15,10,6)$ de l'énoncé.

> [!PIEGE]
> Un même tableau de travail est réutilisé par les appels successifs. Une liste de références vers ce tableau ne conserve pas les répartitions. Il faut construire un nouveau tuple à chaque feuille ou traiter immédiatement la répartition.

## Partie 3 (suite) — Une construction particulière d'hyper-rectangles latins de la forme $A_a$

Une multi-bijection a le même nombre d'antécédents pour chaque valeur de son ensemble d'arrivée. Pour un hyper-rectangle latin, cette propriété est requise sur chaque tranche obtenue en fixant une seule coordonnée.

Sur une tranche d'indice fixé $i$, la multiplicité attendue est imposée par les cardinaux,

$$
\mu_i=\frac{\prod_{j\ne i}c_j}{p}.
$$

Elle peut changer avec $i$. Dans un hyper-cube latin au sens du sujet, elle vaut toujours $1$. On commence par ramener toutes les tranches aux tranches de coordonnée nulle. La construction de Q3.6 réduit ensuite le travail à une seule de ces tranches, à condition de connaître une construction en dimension inférieure.

### Q3.4

> [!INDICATION]
> Comparer les images de deux points qui diffèrent seulement par leur coordonnée $i$. Que devient cette différence après multiplication par $A$ ?

> [!INDICATION]
> Dans la tranche en zéro, écrire le produit comme une somme de colonnes pondérées et supprimer le terme nul.

#### Solution

On peut identifier deux tranches de même direction en gardant toutes les coordonnées libres. Il reste alors à décrire l'effet du changement d'indice fixé sur les images.

**De (i) à (ii).** Il suffit de choisir la valeur fixée $0$ pour chaque coordonnée.

**Équivalence de (ii) et (iii).** En supprimant la coordonnée fixée à zéro, on identifie la tranche à la boîte $\mathcal N_b$ où $b$ est obtenu en supprimant $c_i$. Dans le produit $Ax$, la colonne correspondante ne contribue pas. L'application devient exactement $B_a$, où $B$ est obtenue en supprimant cette colonne de $A$.

**De (ii) à (i).** Notons $A_i$ la colonne d'indice $i$. Remplacer la coordonnée nulle par $k$ translate toutes les images de $kA_i$ modulo $a$. Cette translation est une permutation de la cible, d'inverse la translation opposée. Les nombres d'antécédents restent uniformes. **Les trois propriétés sont équivalentes.**

**Exemple de traduction matricielle.** En dimension $3$, fixons $x_1=k$. Si $A_0,A_1,A_2$ sont les colonnes, on a avant réduction

$$
Ax=x_0A_0+x_2A_2+kA_1.
$$

Les deux premiers termes correspondent à la matrice privée de la colonne $1$. Le dernier terme est constant dans toute la tranche. Il change les noms des symboles par une permutation.

### Q3.5

> [!INDICATION]
> Compter les cases d'une tranche dans chacune des directions.

> [!INDICATION]
> Pour la construction, lier chaque coordonnée à sa voisine. Une fois une coordonnée fixée, essayer de reconstruire les autres de proche en proche.

#### Solution

La multiplicité vaut ici $1$. Les produits de longueurs hors d'une coordonnée doivent donc être égaux à un même nombre, ce qui est plus contraignant que la seule compatibilité.

Dans un hyper-cube latin, chaque tranche est en bijection avec l'ensemble de $p$ symboles. Si $N$ est le nombre total de cases, on a $N/c_i=p$ pour tout $i$. Toutes les longueurs sont donc égales à un même entier $q$, et

$$
\boxed{p=q^{d-1}}.
$$

Réciproquement, identifions les symboles à $\mathcal N_q^{d-1}$ et prenons pour $0\le j\le d-2$

$$
\boxed{T(x)_j=(x_j+x_{j+1})\bmod q}.
$$

La matrice est bidiagonale. Sur la ligne $j$, les colonnes $j$ et $j+1$ portent des uns et toutes les autres entrées sont nulles. Supprimer la colonne $i$ donne deux blocs diagonaux, l'un triangulaire supérieur de taille $i$, l'autre triangulaire inférieur de taille $d-1-i$, tous deux à diagonale unité. Le déterminant vaut $1$, y compris quand un bloc est vide. Par Q1.8, chaque matrice ainsi obtenue agit bijectivement modulo $q$. La translation de Q3.4 étend cette bijectivité à toutes les tranches. **On obtient l'hyper-cube latin voulu.**

**Autre vérification.** Supposons l'image $y$ et la valeur $x_i$ connues. La relation entre voisins permet de calculer $x_{i+1}$ à droite et $x_{i-1}$ à gauche, lorsque ces indices existent. On itère les formules

$$
x_{j+1}\equiv y_j-x_j\pmod q,
$$

$$
x_{j-1}\equiv y_{j-1}-x_j\pmod q.
$$

Chaque étape détermine un seul représentant dans $\mathcal N_q$. On retrouve ainsi l'unique antécédent de $y$ dans la tranche, même si $q$ n'est pas premier.

### Q3.6

> [!INDICATION]
> Distinguer la tranche qui fixe la dernière variable de celles qui la laissent libre. Dans ces dernières, découper une cible en ses premières composantes et sa dernière.

> [!INDICATION]
> Pour chaque antécédent partiel, compter combien de valeurs de la variable encore libre produisent le dernier reste demandé.

#### Solution

La colonne finale de la matrice a un seul coefficient non nul, égal à $1$ sur la dernière ligne. La dernière variable peut donc être choisie après toutes les autres, sans modifier les premières composantes de l'image.

On note par un soulignement la suppression de la dernière composante d'un vecteur. Le bloc supérieur gauche de la matrice est noté $\underline A$. Posons $x=(x',t)$, $b=a_{d-2}$ et $l=c_{d-1}$. La matrice de l'énoncé donne

$$
A_a(x)=\left(\underline A_{\underline a}(x'),(zx'+t)\bmod b\right),
$$

où $z$ désigne la partie initiale de la dernière ligne. D'après Q3.4, il suffit de traiter les tranches en zéro. Pour $t=0$, la propriété est supposée.

Fixons maintenant $x_i=0$ avec $i<d-1$ et une cible $(y',s)$. Par hypothèse sur le bloc supérieur gauche, le nombre $\mu_i$ de choix de $x'$ est indépendant de $y'$. Pour chacun, il reste à résoudre

$$
t\equiv s-zx'\pmod b.
$$

Par hypothèse, $b$ divise $l$. Chaque classe apparaît donc exactement $l/b$ fois dans $\mathcal N_l$. Le nombre d'antécédents de la cible est donc **$\mu_i l/b$, indépendant de $(y',s)$**. Cela prouve que $A_a$ définit un hyper-rectangle latin.

> [!METHODE]
> Compter en deux temps fonctionne parce que le nombre de prolongements ne dépend pas de l'antécédent partiel. La valeur du reste à atteindre peut dépendre de celui-ci. Chaque classe possède le même nombre de représentants grâce à la divisibilité de la longueur par le module.

### Q3.7

> [!INDICATION]
> Pour l'identité de pgcd, retirer d'abord le facteur commun à $u$ et $v$. Regrouper ensuite les produits de la formule (1) en produits terminaux.

> [!INDICATION]
> Pour obtenir la divisibilité d'un produit initial, choisir dans la définition de la compatibilité la composante située juste après ce produit.

> [!INDICATION]
> Pour le passage à la dimension inférieure, extraire systématiquement le pgcd de $p$ avec la dernière longueur.

#### Solution

**Rappel de cours.** Si $p$ divise $XY$, on cherche quelle part du diviseur doit déjà diviser $X$. Précisément, en posant $b=\gcd(p,Y)$, les entiers $p/b$ et $Y/b$ sont premiers entre eux. Le lemme de Gauss donne alors $p/b\mid X$. Nous utiliserons cette simplification même lorsque $p$ et $Y$ ont plusieurs facteurs premiers communs.

Écrivons $g=u\wedge v$, $u=gu'$ et $v=gv'$. Les entiers $u'$ et $v'$ sont premiers entre eux. Tout diviseur commun à $u'$ et $v'w$ divise $w$ par le lemme de Gauss. Réciproquement, tout diviseur commun à $u'$ et $w$ divise aussi $v'w$. Après extraction de $g$, on obtient

$$
\boxed{u\wedge(vw)=(u\wedge v)\left(\frac{u}{u\wedge v}\wedge w\right)}.
$$

Pour $1\le k\le d$, posons, avec la convention du produit vide égal à $1$,

$$
L_k=c_k\cdots c_{d-1},
$$

$$
g_k=p\wedge L_k.
$$

En particulier $L_d=1$ et $g_d=1$. La compatibilité en omettant $c_0$ donne $g_1=p$. La formule (1) est $a_i=g_{i+1}/g_{i+2}$.

**(1) et (3).** Appliquons l'identité précédente en extrayant d'abord le pgcd avec $L_{i+2}$. Il vient

$$
\boxed{a_i=\frac{p}{g_{i+2}}\wedge c_{i+1}}.
$$

Chaque $a_i$ est donc un entier strictement positif qui divise $c_{i+1}$.

**(2).** Par télescopage, en notant $P_i$ le produit de $a_0$ à $a_i$, on trouve

$$
P_i=\frac{p}{g_{i+2}}.
$$

En particulier $\boxed{P_{d-2}=p}$.

**(4).** Posons $g=p\wedge c_{d-1}$ et $p'=p/g$. Pour $1\le k\le d-1$, extrayons maintenant le facteur correspondant à $c_{d-1}$. On obtient

$$
g_k=g\big(p'\wedge(c_k\cdots c_{d-2})\big).
$$

Le facteur $g$ se simplifie dans les quotients consécutifs qui définissent les composantes de $\underline a$. **On retrouve $\underline a$ en appliquant (1) à $\underline c$ et $p'$.**

**(5).** Fixons $i<d-1$. Appelons $X$ le produit des composantes de $\underline c$ autres que celle d'indice $i$. La compatibilité donne $p\mid Xc_{d-1}$. Après simplification par $g$, le lemme de Gauss donne $p'\mid X$. Ainsi $\underline c$ est compatible avec $p'$.

Notons $D_i$ le produit de $c_0$ à $c_i$. En omettant $c_{i+1}$, la compatibilité donne $p\mid D_iL_{i+2}$. En simplifiant cette fois par $g_{i+2}$, le même argument donne, pour tout $i$ de $\mathcal N_{d-1}$,

$$
\boxed{P_i\mid D_i}.
$$

**Application à la taille $(15,10,6)$ pour $p=30$.** Les trois produits terminaux forment le triplet $(60,6,1)$. Les pgcd correspondants sont $30$, $6$ et $1$, d'où

$$
a=(5,6).
$$

La taille tronquée $(15,10)$ est compatible avec $p'=5$. Le premier module divise $10$, le second divise $6$. Pour les produits initiaux, on vérifie $5\mid 15$ et $30\mid 150$.

> [!PIEGE]
> Les deux divisibilités de Q3.7 ne portent pas sur les mêmes indices. Le module $a_i$ divise la longueur suivante $c_{i+1}$. Le produit des modules jusqu'à $i$ divise le produit des longueurs jusqu'au même indice $i$.

### Q3.8

> [!INDICATION]
> En taille $2$, déterminer le premier pivot par un pgcd, puis prévoir le second avec la valeur absolue du déterminant.

> [!INDICATION]
> En taille supérieure, commencer par les deux dernières colonnes. Conserver celle qui porte le pgcd en tête pour l'associer à la colonne précédente.

> [!INDICATION]
> À chaque étape, repérer les lignes qu'il faut garder nulles dans cette colonne et celles où les valeurs peuvent être quelconques.

#### Solution

Les coefficients $s_i$ sont placés sur des lignes différentes. Le but est de traiter les colonnes de droite à gauche pour que les nouveaux termes non nuls se trouvent sous les futurs pivots. Les opérations devront avoir un déterminant de valeur absolue $1$ pour préserver la forme d'Hermite.

Posons $m=d-2$. Le développement suivant la dernière colonne donne

$$
|\det C|=|v_m|\prod_i|s_i|.
$$

La forme d'Hermite de Q1.5 suppose donc $v_m$ et les $s_i$ non nuls. Elle possède $m+1$ pivots. Traitons d'abord le cas où ces entiers sont positifs, celui de la suite du sujet.

**Taille 2.** Les colonnes sont $X=(v_0,s_0)^{\mathsf T}$ et $Y=(v_1,0)^{\mathsf T}$. Posons $r_1=v_1$ et $r_0=v_0\wedge r_1$. Bézout fournit $\lambda,\mu$ tels que $\lambda v_0+\mu r_1=r_0$. Le couple de colonnes

$$
\left(\lambda X+\mu Y,\ \frac{r_1}{r_0}X-\frac{v_0}{r_0}Y\right)
$$

provient d'un changement entier de déterminant $-1$. Il donne la matrice

$$
\begin{pmatrix}r_0&0\\\lambda s_0&r_1s_0/r_0\end{pmatrix}.
$$

Réduire l'entrée sous le premier pivot ne change aucun pivot.

**Taille générale.** Partons de la dernière colonne $Y$, de tête $r_m=v_m$. Faisons décroître $i$ de $m-1$ à $0$. À l'entrée de chaque tour, la tête de $Y$ vaut $r_{i+1}$. Cette colonne est nulle des lignes $1$ à $i+1$. La colonne $X$ d'indice $i$ est encore intacte. Elle porte $v_i$ en tête et $s_i$ en ligne $i+1$. Posons

$$
r_i=v_i\wedge r_{i+1}.
$$

Choisissons des coefficients de Bézout tels que $\lambda v_i+\mu r_{i+1}=r_i$. Comme en taille $2$, conservons $\lambda X+\mu Y$ comme nouvelle colonne $Y$. Sa tête vaut $r_i$ et ses entrées des lignes $1$ à $i$ restent nulles, ce qui prépare le tour suivant. Simultanément, remplaçons $X$ par

$$
X'=\frac{r_{i+1}}{r_i}X-\frac{v_i}{r_i}Y.
$$

Cette combinaison des anciennes colonnes est nulle jusqu'à la ligne $i$ incluse. Son terme en ligne $i+1$ vaut

$$
\boxed{h_{i+1}=\frac{r_{i+1}s_i}{r_i}}.
$$

Cette colonne ne sera plus modifiée. Après le dernier tour, plaçons $Y$ en première position en conservant l'ordre des autres colonnes. La matrice est triangulaire inférieure à diagonale positive avec $\boxed{h_0=r_0}$. La réduction de Q1.3 préserve ces valeurs, qui sont donc les pivots cherchés.

**Portée de la formule.** Pour des signes quelconques, changer si nécessaire le signe des colonnes donne la même forme d'Hermite. Il faut initialiser $r_m=|v_m|$ et employer $|s_i|$ dans les pivots. Si l'un de ces facteurs est nul, la diagonale strictement positive demandée n'existe pas.

**Contrôle par le déterminant.** En multipliant les pivots dans le cas positif, on obtient

$$
\prod_j h_j=r_0\prod_i\frac{r_{i+1}s_i}{r_i}.
$$

Tous les $r_i$ se simplifient sauf le dernier. Il reste bien $v_m\prod_{i=0}^{m-1}s_i$, la valeur absolue du déterminant.

> [!PIEGE]
> Par exemple, prenons $v_0=0$, $v_1=-1$ et $s_0=1$. Le déterminant vaut $1$. La forme d'Hermite est l'identité. Conserver le signe de $v_1$ dans la récurrence imprimée donnerait un second pivot négatif.

### Q3.9

> [!INDICATION]
> Écrire $r_{i+1}$ comme le produit du poids $w_i$ et d'un pgcd. Extraire le facteur commun dans le calcul de $r_i$.

> [!INDICATION]
> Comparer le pivot $h_{i+1}$ au ppcm de deux diviseurs de la même longueur.

> [!INDICATION]
> Pour descendre d'un rang, écrire le quotient des deux produits initiaux de Q3.7 (5), puis traduire l'hypothèse de récurrence en une divisibilité portant sur ce quotient.

#### Solution

La question précédente donne la forme des pivots. Il faut maintenant choisir la première ligne pour que ces pivots divisent les longueurs des côtés. Les poids prescrits sont calculés par ordre décroissant, à partir du dernier module.

Initialisons $r_{d-2}=a_{d-2}$. Faisons décroître $i$ de $d-3$ à $0$. À chaque tour, notons $r$ la valeur de $r_{i+1}$. Posons $g=r\wedge c_{i+1}$ et $b=r\wedge a_i$. La Q3.7 (3) donne $a_i\mid c_{i+1}$, donc $a_i\wedge g=b$. La récurrence du sujet s'écrit

$$
w_i=\frac{r}{g},
$$

$$
r_i=(a_iw_i)\wedge r,
$$

$$
h_{i+1}=\frac{ra_i}{r_i}.
$$

En remplaçant $r$ par $w_i g$ dans le second argument du pgcd et en extrayant le facteur $w_i$, on trouve

$$
r_i=w_i(a_i\wedge g),
$$

$$
\boxed{r_i=r_{i+1}\frac{r_{i+1}\wedge a_i}{r_{i+1}\wedge c_{i+1}}}.
$$

Il s'ensuit que $h_{i+1}=ga_i/b$. C'est le ppcm de $g$ et $a_i$, deux diviseurs de $c_{i+1}$. Ainsi

$$
\boxed{h_{i+1}\mid c_{i+1}}.
$$

Reprenons les produits $P_i,D_i$ de Q3.7, avec $P_{-1}=1$. Montrons par récurrence descendante la propriété

$$
r_iP_{i-1}\mid D_i.
$$

Pour $i=d-2$, le produit de gauche est $P_{d-2}$, et Q3.7 (5) s'applique. Supposons maintenant $r_{i+1}P_i\mid D_{i+1}$. D'après la même propriété (5), $t=D_i/P_i$ est entier. L'hypothèse donne $r_{i+1}\mid t c_{i+1}$. En divisant par $g$ puis en appliquant le lemme de Gauss, on trouve $w_i\mid t$. Enfin $r_i$ divise $w_i a_i$. En multipliant par $P_{i-1}$, on voit que $r_iP_{i-1}$ divise $w_iP_i$. Ce dernier produit divise $D_i$. La récurrence est établie et, pour $i=0$, elle donne

$$
\boxed{r_0\mid c_0}.
$$

**Suite du calcul pour $(15,10,6)$.** On part de $r_1=6$. Le pgcd avec $c_1=10$ vaut $2$, donc

$$
w_0=\frac{6}{2}.
$$

Le pgcd de $5\times3$ et $6$ vaut $3$. Ainsi $r_0=3$ et le second pivot vaut $6\times5/3$. On obtient

$$
h=(3,10).
$$

Le premier pivot divise $15$ et le second divise $10$. Les deux pivots ont pour produit $30$, le nombre de symboles.

> [!METHODE]
> La récurrence descendante laisse le premier pivot pour la fin. Le ppcm règle directement tous les autres pivots. C'est précisément pour obtenir la divisibilité de $r_0$ qu'il faut transporter une propriété sur les produits initiaux.

### Q3.10

> [!INDICATION]
> Écrire la matrice construite en dimension inférieure sous la forme d'une première colonne suivie d'un bloc triangulaire. Chercher la dernière ligne par combinaison des lignes déjà connues.

> [!INDICATION]
> Supprimer la dernière colonne et utiliser la factorisation de l'énoncé pour calculer la diagonale d'Hermite pertinente en Q1.7.

> [!INDICATION]
> Comparer les longueurs de la boîte de bijectivité et celles de la tranche entière. Examiner l'effet d'une translation de la petite boîte sur ses images.

#### Solution

**Plan de construction.** La Q3.6 demande deux ingrédients en plus de l'hypothèse de récurrence. La divisibilité du dernier côté est déjà fournie par Q3.7. Il reste à obtenir l'uniformité sur la tranche où la dernière variable vaut zéro. On va d'abord construire une bijection sur une boîte plus petite à l'intérieur de cette tranche.

On calcule $a$ par (1). On impose à chaque étape que $A_a$ soit latin et que **la suppression de la première colonne de $A$ donne une matrice triangulaire inférieure à diagonale unité**.

**Initialisation.** En dimension $2$, on a $a_0=p$. La compatibilité assure que $p$ divise $c_0$ et $c_1$. Prendre $A=\begin{pmatrix}1&1\end{pmatrix}$. En fixant un indice, chaque classe modulo $p$ est obtenue autant de fois que les autres. La colonne restante après suppression de la première vaut $1$.

**Étape récursive.** En dimension $d\ge3$, posons $m=d-2$ et $p'=p/(p\wedge c_{d-1})$. Par Q3.7 (4) et (5), l'appel pour $(\underline c,p')$ est légitime et fournit les modules $\underline a$. Écrivons la matrice obtenue $\underline A=\begin{pmatrix}u&T\end{pmatrix}$, où $T$ est triangulaire inférieure à diagonale unité de taille $m$.

Calculons la ligne $w=(w_0,\ldots,w_{m-1})$ selon Q3.9, en partant de $r_m=a_m$. En notant $e_0^{\mathsf T}$ la première ligne de la matrice identité de taille $m+1$, posons

$$
z=e_0^{\mathsf T}-w\underline A,
$$

$$
\boxed{A=\begin{pmatrix}\underline A&0\\z&1\end{pmatrix}}.
$$

La suppression de la première colonne prolonge $T$ par une colonne nulle en haut et une dernière ligne terminée par $1$. La propriété triangulaire est préservée.

**Tranche de dernière coordonnée nulle.** Appelons $B$ la matrice obtenue en supprimant la dernière colonne de $A$, et posons

$$
U=\begin{pmatrix}1&0\\u&T\end{pmatrix},
$$

$$
V=\begin{pmatrix}w&1\\I_m&0\end{pmatrix}.
$$

La définition de $z$ donne $VB=U$. La matrice $U$ est triangulaire inférieure à diagonale unité. La matrice $V$ est unimodulaire, par développement suivant sa dernière colonne. Ainsi $B$ est unimodulaire. Avec $D=\operatorname{diag}(a)$, on a

$$
B^{-1}D=U^{-1}(VD).
$$

La matrice $VD$ est celle de Q3.8 avec $v_m=a_m$. Pour $i<m$, les autres paramètres sont $s_i=a_i$ et $v_i=w_i a_i$. Sa diagonale d'Hermite $h$ est donc exactement celle de Q3.9, avec $h_0=r_0$.

Si $VD=HQ$, alors $U^{-1}H$ est triangulaire inférieure de même diagonale que $H$. Les réductions sous les pivots de Q1.3 ne modifient pas cette diagonale. Ainsi $h$ est aussi la diagonale d'Hermite de $B^{-1}D$.

Par Q1.7, $B_a$ est bijective de $\mathcal N_h$ sur $\mathcal N_a$. D'après Q3.9, chaque $h_i$ divise $c_i$ pour $0\le i\le m$. On partage donc $\mathcal N_{\underline c}$ en translatées disjointes de $\mathcal N_h$. Sur la boîte translatée de $v$, les images sont translatées de $Bv$ modulo $a$, donc chaque symbole apparaît encore une fois. Le nombre de ces boîtes est le quotient du nombre de cases de la tranche par $p$. **La tranche de dernière coordonnée nulle est une multi-bijection.**

**Conclusion.** La Q3.7 (3) donne $a_m\mid c_{d-1}$. La Q3.6 et l'hypothèse de récurrence établissent la propriété sur toutes les tranches. La dimension décroît jusqu'à $2$ et le nombre de symboles vaut $p$ par Q3.7 (2). **Toute taille compatible admet donc une telle construction.**

Le programme final déroule cette récursion en dimension croissante. À l'étape $i$, il part d'une ligne portant des uns en colonnes $0$ et $i+1$. Il parcourt les indices $j$ de $i-1$ à $0$. Pour chaque indice, il calcule le poids $w_j$ de Q3.9 et retranche à la ligne en cours la ligne $j$ multipliée par ce poids. Celle-ci est nulle au-delà de la colonne $i$. Le dernier $1$ reste donc en place et les coefficients précédents forment exactement $z$.

**Exécution complète pour les 30 symboles du sujet.** Reprenons les longueurs $(15,10,6)$ et les modules $(5,6)$. La dimension inférieure fournit la ligne $\begin{pmatrix}1&1\end{pmatrix}$ modulo $5$. Le poids de Q3.9 vaut $3$. En retranchant trois fois cette ligne à $\begin{pmatrix}1&0\end{pmatrix}$, on trouve la ligne $\begin{pmatrix}-2&-3\end{pmatrix}$. La matrice est donc

$$
A=\begin{pmatrix}1&1&0\\-2&-3&1\end{pmatrix}.
$$

Autrement dit, un symbole est un couple de restes,

$$
A_a(x)=\big((x_0+x_1)\bmod5,\ (-2x_0-3x_1+x_2)\bmod6\big).
$$

En supprimant la dernière colonne, on obtient une matrice $B$ de déterminant $-1$. On peut contrôler le calcul d'Hermite à la main,

$$
B^{-1}D=\begin{pmatrix}15&6\\-10&-6\end{pmatrix},
$$

$$
H=\begin{pmatrix}3&0\\2&10\end{pmatrix}.
$$

En effet, les colonnes de $H$ s'obtiennent par $C_0-2C_1$ et $2C_0-5C_1$. Le changement de colonnes a pour déterminant $-1$. Les pivots sont ceux de Q3.9. On partage la tranche de dernière coordonnée nulle en cinq boîtes de longueurs $(3,10)$. Les décalages de la première coordonnée sont les multiples de $3$ de $0$ à $12$. Chaque boîte apporte une occurrence de chacun des $30$ symboles.

On peut contrôler les trois multiplicités en divisant les nombres de cases par le nombre de symboles.

- À $x_0$ fixé, les $10\times6$ cases donnent **2 occurrences** de chaque symbole.
- À $x_1$ fixé, les $15\times6$ cases donnent **3 occurrences** de chaque symbole.
- À $x_2$ fixé, les $15\times10$ cases donnent **5 occurrences** de chaque symbole.

> [!PIEGE]
> Une multiplication unimodulaire à droite conserve l'ensemble des combinaisons entières de colonnes. À gauche, il faut ici utiliser la structure triangulaire de $U^{-1}$ pour conserver les pivots. Les coefficients sous la diagonale peuvent encore nécessiter une réduction.

## Bilan

**Trois raisonnements à savoir refaire.**

- **Passer des collisions aux différences.** En Q1.6, une collision devient une solution entière d'une congruence dans une boîte symétrique. En Q1.7, le premier pivot actif exclut les solutions non nulles. L'égalité des cardinaux termine alors la preuve.
- **Séparer les propriétés d'un tableau.** Pour les formes linéaires de Q2.8, les coefficients contrôlent les lignes et colonnes, leurs sommes et différences les diagonales, et le déterminant l'orthogonalité. La Q2.6 associe ensuite les couples de chiffres aux entiers attendus.
- **Compter les antécédents.** En Q3.6, chaque antécédent partiel a le même nombre de prolongements. En Q3.10, chaque petite boîte donne un antécédent par symbole. Ces deux décompositions prouvent l'uniformité à des échelles différentes.

**Pour réviser**, reprendre l'algorithme d'Euclide, les identités de Bézout, le lemme de Gauss, les déterminants par blocs et les preuves de correction par récurrence. Pour tester sa compréhension de la dernière partie, refaire le calcul pour $(15,10,6)$ en distinguant les modules $(5,6)$, qui décrivent les symboles, et les pivots $(3,10)$, qui décrivent la boîte de bijectivité.
