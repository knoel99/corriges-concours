# ENS MP — Mathématiques-informatique 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Autour des carrés latins** est une épreuve de quatre heures, sans calculatrice, commune aux ENS de Paris et de Lyon pour les filières MP et PC (groupe I). Les 27 questions relient la réduction des matrices entières, la construction de carrés magiques et la répartition uniforme de symboles dans les tranches d'un tableau.

Les indices commencent à $0$. On note $\mathcal N_n$ l'ensemble des entiers de $0$ à $n-1$. Pour un vecteur $c$, la boîte $\mathcal N_c$ est le produit des $\mathcal N_{c_i}$. Les vecteurs sont écrits sans flèche. Le symbole $\wedge$ désigne le pgcd. On note $A_a(x)$ le vecteur $Ax$ réduit composante par composante modulo $a$.

## Partie 1 — Quelques propriétés des matrices carrées entières

**Forme d'Hermite d'une matrice carrée entière**

### Q1.1

#### Solution

Notons $C_j$ la colonne d'indice $j$ de $A$. La seule colonne éventuellement non nulle de $AE_{i,j}$ est celle d'indice $j$, égale à $C_i$. On en déduit les opérations suivantes pour $i\ne j$.

- **Échange.** Le facteur $P_{i,j}$ échange $C_i$ et $C_j$. Son déterminant vaut $-1$ et il est son propre inverse.
- **Changement de signe.** Le facteur $S_i$ remplace $C_i$ par $-C_i$. Son déterminant vaut $-1$ et il est son propre inverse.
- **Soustraction.** Le facteur $R_{i,j}$ remplace $C_j$ par $C_j-C_i$. Son déterminant vaut $1$ et son inverse est $I+E_{i,j}$.

Les déterminants résultent de l'alternance et de la multilinéarité appliquées à $I$. Répéter un échange ou un changement de signe rétablit les colonnes initiales. Pour vérifier le dernier inverse, on utilise $E_{i,j}^2=0$ pour $i\ne j$. Enfin $P_{i,i}=I$. **Tous ces inverses sont entiers.**

### Q1.2

#### Solution

La figure 1 rend d'abord positifs ou nuls les coefficients de la ligne $0$. Si elle est nulle, la boucle ne s'exécute pas. Sinon, chaque tour place un plus petit coefficient strictement positif $m$ en tête. Pour chaque $j>0$, on calcule le quotient euclidien $q$ de l'entrée $A(0,j)$ par ce minimum. On soustrait alors $qC_0$ à $C_j$. La nouvelle entrée est le reste euclidien.

Dès le deuxième test, seuls les indices non nuls sont retenus dans $C$. Si un tour supplémentaire est nécessaire, son minimum est donc strictement compris entre $0$ et le minimum précédent. **La boucle se termine** par décroissance stricte dans les entiers positifs.

Sur chaque ligne, tout diviseur commun des anciennes entrées divise les nouvelles. Les opérations inverses étant entières, la réciproque vaut aussi. **Tous les pgcd de lignes sont conservés**, y compris pour une ligne nulle. À la sortie, seule la première entrée de la ligne $0$ peut être non nulle. Si $g$ est le pgcd initial de cette ligne, on obtient donc

$$
\boxed{(g,0,\ldots,0)}
$$

### Q1.3

#### Solution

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

### Q1.4

#### Solution

Si $A$ est unimodulaire, le produit des pivots positifs de $H$ vaut $1$. Tous valent donc $1$, et la réduction des coefficients sous la diagonale donne $H=I$. Ainsi $A=U^{-1}$. Les soustractions de multiples entiers de colonnes sont des puissances de matrices $R_{i,j}$, et

$$
R_{i,j}^{-1}=S_iR_{i,j}S_i.
$$

En renversant l'ordre des opérations et en utilisant Q1.1, **toute matrice unimodulaire est produit de matrices élémentaires**, donc inversible sur $\mathbb Z$.

Réciproquement, si $AB=I$ avec $B$ entière, le produit des deux déterminants entiers vaut $1$. Il s'ensuit que $|\det A|=1$. **Les inversibles de $\mathcal M_n(\mathbb Z)$ sont exactement les matrices unimodulaires.**

### Q1.5

#### Solution

L'existence résulte de Q1.3. Supposons $\det A\ne0$ et considérons deux décompositions réduites $A=HQ$ et $A=H'Q'$. La matrice $U=Q(Q')^{-1}$ est unimodulaire et $H'=HU$. Comme $U=H^{-1}H'$, elle est triangulaire inférieure à diagonale strictement positive. Ses termes diagonaux entiers ont pour produit $1$, donc valent tous $1$. En particulier $H$ et $H'$ ont même diagonale.

La ligne $0$ de $U$ est celle de $I$. Supposons les lignes d'indices inférieurs à $i$ identiques à celles de $I$. Pour $j<i$, le produit donne

$$
H'(i,j)-H(i,j)=H(i,i)U(i,j).
$$

Le membre de gauche a une valeur absolue strictement inférieure à $H(i,i)$. Il est donc nul et $U(i,j)=0$. Par récurrence $U=I$, d'où $H'=H$ puis $Q'=Q$. **La décomposition réduite est unique.**

## Partie 1 (suite) — Équations en nombres entiers et opérations « modulo »

### Q1.6

#### Solution

Deux points $u,v$ de $\mathcal N_c$ ont même image si et seulement si $A_a(u-v)=0$. Leur différence $x$ vérifie $|x_i|<c_i$ pour tout $i$. Inversement, pour tout vecteur entier satisfaisant ces bornes, posons

$$
u_i=\max(x_i,0),
$$

$$
v_i=\max(-x_i,0).
$$

Ces deux points de $\mathcal N_c$ ont pour différence $x$. Il existe donc une collision exactement lorsqu'il existe une solution non nulle de la congruence dans cette boîte de différences. **L'injectivité équivaut à l'unicité de la solution nulle sous les bornes indiquées.**

### Q1.7

#### Solution

Posons $D=\operatorname{diag}(a)$. La matrice $A^{-1}$ est entière par Q1.4. Écrivons $A^{-1}D=HQ$ avec $H$ de diagonale $c$. La congruence nulle équivaut à l'existence d'un vecteur entier $y$ tel que $Ax=Dy$. Ses solutions s'écrivent donc $x=HQy$. Comme $Q$ permute les vecteurs entiers, l'ensemble des solutions est exactement $H\mathbb Z^n$.

Soit $x=Ht$ avec $t\ne0$. Appelons $i$ le premier indice tel que $t_i\ne0$. La triangularité donne $x_i=c_it_i$, donc $|x_i|\ge c_i$. La Q1.6 établit l'injectivité. Par les déterminants et l'unimodularité de $A$ et $Q$,

$$
\prod_i c_i=\prod_i a_i.
$$

Les ensembles finis ont même cardinal. **La restriction de $A_a$ à $\mathcal N_c$ est bijective sur $\mathcal N_a$.**

### Q1.8

#### Solution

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

## Partie 2 — Quelques propriétés des carrés latins

**Carrés latins et groupes**

### Q2.1

#### Solution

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

### Q2.2

#### Solution

**Oui, pour tout $n\ge1$.** Le carré défini par

$$
\boxed{A(i,j)=(i+j)\bmod n}
$$

est latin, car ses lignes et ses colonnes sont des translations de l'ensemble des résidus modulo $n$.

### Q2.3

#### Solution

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

### Q2.4

#### Solution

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

## Partie 2 (suite) — Carrés eulériens et carrés magiques

### Q2.5

#### Solution

Les cases où $B$ vaut $j$ sont les $(i,\sigma_j(i))$. Il y en a une par ligne et une par colonne, donc $\sigma_j$ est une permutation. Deux couples de symboles ne peuvent coïncider que dans un même ensemble de ce type. Ainsi **l'orthogonalité équivaut, pour chaque $j$, à la distinction deux à deux des $A(i,\sigma_j(i))$**.

Pour un groupe cyclique d'ordre $2p$, numérotons les éléments par leurs exposants modulo $2p$ et réordonnons les cases de $B$ de la même manière. Cela préserve l'orthogonalité. On peut donc supposer $A(i,k)=(i+k)\bmod 2p$. La somme des représentants vaut

$$
S=p(2p-1).
$$

Si un orthogonal existait, les entrées de $A$ sur les positions de $j$ dans $B$ formeraient une permutation. Leur somme serait congrue à $S$. Or $i$ et $\sigma_j(i)$ parcourent chacun tous les résidus, ce qui donne une somme congrue à $2S$. Cela imposerait $S\equiv0\pmod{2p}$ alors que $S\equiv p\pmod{2p}$. **Une table cyclique d'ordre pair n'a aucun orthogonal.**

### Q2.6

#### Solution

L'écriture à deux chiffres en base $n$ donne, pour $n\ge2$,

$$
\boxed{M(i,j)=nA(i,j)+B(i,j)}.
$$

L'orthogonalité assure que les $n^2$ entiers de $0$ à $n^2-1$ apparaissent chacun une fois. Sur chaque ligne, colonne et sur chacune des deux diagonales, les chiffres de chaque rang forment une permutation de $\mathcal N_n$. La somme commune est donc $(n+1)$ fois la somme des chiffres, soit

$$
\boxed{k=\frac{n(n^2-1)}2}.
$$

Pour $n=1$, la même formule donne le carré nul d'ordre $1$.

### Q2.7

#### Solution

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

### Q2.8

#### Solution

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

### Q2.9

#### Solution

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

## Partie 3 — Hyper-rectangles latins

**Étude des tailles compatibles élémentaires**

### Q3.1

#### Solution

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

### Q3.2

#### Solution

Fixons un facteur premier $\alpha$ d'exposant $r$ dans $p$. Notons $e_i$ son exposant dans $c_i$. Soient $S$ la somme des exposants et $m$ leur maximum. Le produit privé du facteur $c_i$ a pour exposant $S-e_i$. La compatibilité pour ce premier équivaut donc à

$$
\boxed{S\ge r+m}.
$$

Si l'inégalité est stricte, on peut diviser une composante d'exposant positif par $\alpha$. La somme diminue de $1$, le maximum n'augmente pas et les autres premiers ne sont pas affectés. On contredit l'élémentarité.

Si le maximum est atteint une seule fois, divisons la composante correspondante par $\alpha$. La somme $S$ et le maximum $m$ diminuent tous deux d'une unité. La compatibilité subsiste encore. Par conséquent, **pour une taille élémentaire, $S=r+m$ et au moins deux exposants valent $m$.**

### Q3.3

#### Solution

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

## Partie 3 (suite) — Une construction particulière d'hyper-rectangles latins de la forme $A_a$

Une multi-bijection a le même nombre d'antécédents pour chaque valeur de son ensemble d'arrivée. Pour un hyper-rectangle latin, cette propriété est requise sur chaque tranche obtenue en fixant une seule coordonnée.

### Q3.4

#### Solution

**De (i) à (ii).** Il suffit de choisir la valeur fixée $0$ pour chaque coordonnée.

**Équivalence de (ii) et (iii).** En supprimant la coordonnée fixée à zéro, on identifie la tranche à la boîte $\mathcal N_b$ où $b$ est obtenu en supprimant $c_i$. Dans le produit $Ax$, la colonne correspondante ne contribue pas. L'application devient exactement $B_a$, où $B$ est obtenue en supprimant cette colonne de $A$.

**De (ii) à (i).** Notons $A_i$ la colonne d'indice $i$. Remplacer la coordonnée nulle par $k$ translate toutes les images de $kA_i$ modulo $a$. Cette translation est une permutation de la cible, d'inverse la translation opposée. Les nombres d'antécédents restent uniformes. **Les trois propriétés sont équivalentes.**

### Q3.5

#### Solution

Dans un hyper-cube latin, chaque tranche est en bijection avec l'ensemble de $p$ symboles. Si $N$ est le nombre total de cases, on a $N/c_i=p$ pour tout $i$. Toutes les longueurs sont donc égales à un même entier $q$, et

$$
\boxed{p=q^{d-1}}.
$$

Réciproquement, identifions les symboles à $\mathcal N_q^{d-1}$ et prenons pour $0\le j\le d-2$

$$
\boxed{T(x)_j=(x_j+x_{j+1})\bmod q}.
$$

La matrice est bidiagonale. Sur la ligne $j$, les colonnes $j$ et $j+1$ portent des uns et toutes les autres entrées sont nulles. Supprimer la colonne $i$ donne deux blocs diagonaux, l'un triangulaire supérieur de taille $i$, l'autre triangulaire inférieur de taille $d-1-i$, tous deux à diagonale unité. Le déterminant vaut $1$, y compris quand un bloc est vide. Par Q1.8, chaque matrice ainsi obtenue agit bijectivement modulo $q$. La translation de Q3.4 étend cette bijectivité à toutes les tranches. **On obtient l'hyper-cube latin voulu.**

### Q3.6

#### Solution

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

### Q3.7

#### Solution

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

### Q3.8

#### Solution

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

### Q3.9

#### Solution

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

### Q3.10

#### Solution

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

## Bilan

La réduction d'Hermite produit une boîte sur laquelle les résidus sont parcourus une seule fois. Le critère de déterminant qui s'en déduit permet de construire des couples de carrés latins orthogonaux, puis des carrés magiques. En dimension supérieure, on choisit les modules et les lignes de la matrice pour que chaque pivot divise la longueur correspondante de la tranche. La répétition de la boîte assure alors la même multiplicité pour chaque symbole.
