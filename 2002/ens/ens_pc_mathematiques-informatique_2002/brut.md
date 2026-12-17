# ENS PC — Mathématiques-informatique 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Autour des carrés latins** est une épreuve de quatre heures, sans calculatrice, commune aux ENS de Paris et de Lyon pour le groupe I des filières MP et PC. Les 27 questions conduisent de la réduction des matrices entières à la construction de tableaux où chaque symbole apparaît le même nombre de fois que les autres dans toute tranche fixée.

On numérote les composantes à partir de $0$. On écrit $\mathcal N_n=\{0,\ldots,n-1\}$ et $\mathcal N_{\vec c}=\prod_i\mathcal N_{c_i}$. Le signe $\wedge$ désigne le pgcd. Le reste modulo un entier strictement positif est toujours choisi positif ou nul.

## Partie 1 — Quelques propriétés des matrices carrées entières

**Forme d’Hermite d’une matrice carrée entière**

### Q1.1

#### Solution

Notons $C_j$ la colonne d’indice $j$ de la matrice. Dans $AE_{i,j}$, toutes les colonnes sont nulles sauf éventuellement celle d’indice $j$, égale à $C_i$. On suppose les deux indices distincts pour l’échange et la soustraction.

- **Échange.** La multiplication à droite par $P_{i,j}$ échange les colonnes $C_i$ et $C_j$. La matrice est de déterminant $-1$ et elle est son propre inverse.
- **Changement de signe.** La matrice $S_i$ remplace $C_i$ par son opposée. La matrice est de déterminant $-1$ et elle est son propre inverse.
- **Soustraction.** Le facteur $R_{i,j}$ remplace $C_j$ par $C_j-C_i$. Son déterminant vaut $1$ et son inverse est $I+E_{i,j}$.

Les déterminants résultent de l’alternance et de la multilinéarité appliquées aux colonnes de l’identité. Les deux premières opérations sont involutives et $E_{i,j}^2=0$ pour $i\ne j$. Enfin $P_{i,i}=I$, de déterminant $1$.

**Tous les inverses sont entiers.** En particulier, changer deux fois le signe de la colonne source, avant et après la soustraction, donne

$$R_{i,j}^{-1}=S_iR_{i,j}S_i.$$

### Q1.2

#### Solution

Les changements de signe initiaux rendent tous les termes de la première ligne positifs ou nuls. L’ensemble $C$ contient d’abord les indices des termes non nuls. S’il est vide, la boucle est ignorée. Sinon, on choisit le minimum $m$ des termes d’indices dans $C$ et on amène par échange l’un d’eux en colonne $0$.

Comme $R_{0,j}^q=I-qE_{0,j}$, le coefficient de la première ligne en colonne $j>0$ devient

$$A(0,j)-m\left\lfloor\frac{A(0,j)}m\right\rfloor=A(0,j)\bmod m.$$

Tous ces restes sont compris entre $0$ et $m-1$. Après cette étape, $C$ rassemble les indices $j>0$ pour lesquels le reste est non nul. Si la boucle reprend, son nouveau pivot est un entier strictement positif plus petit que $m$. **L’algorithme termine.**

Chaque opération remplace les coefficients de toute ligne par des combinaisons entières des anciens. L’opération inverse est également entière. Les diviseurs communs sont donc conservés dans les deux sens, pour chaque ligne.

À la sortie de la boucle, tous les coefficients de la première ligne après le premier sont nuls. Si $g$ est son pgcd initial, elle vaut, y compris lorsque $g=0$,

$$\boxed{\begin{pmatrix}g&0&\cdots&0\end{pmatrix}}.$$

### Q1.3

#### Solution

**Triangularisation.** Parcourir les indices $i$ de $0$ à $n-1$. Appliquer la figure 1 au bloc des lignes et colonnes d’indices au moins $i$, en effectuant les opérations sur les colonnes entières de la matrice. Ces colonnes sont nulles sur les lignes d’indices inférieurs à $i$. On place ainsi un pivot positif ou nul en position $(i,i)$ et des zéros à sa droite. Si la première ligne du bloc est nulle, le pivot vaut zéro.

**Réduction.** Si le déterminant est non nul, les pivots sont tous strictement positifs. Dans la matrice courante $H$, parcourir les lignes par indices croissants. Pour chaque $j<i$, effectuer

$$C_j\longleftarrow C_j-\left\lfloor\frac{H(i,j)}{H(i,i)}\right\rfloor C_i.$$

La colonne $C_i$ est nulle au-dessus de la ligne $i$. Les lignes précédentes et les pivots restent donc inchangés. L’entrée traitée devient le reste euclidien voulu.

Si $U$ est le produit à droite de toutes les opérations, on obtient $AU=H$. Par 1.1, $U$ est unimodulaire et son inverse est entier. En prenant $Q=U^{-1}$, on a

$$\boxed{A=HQ}.$$

Dans le cas non singulier, chaque $H(i,j)$ pour $j<i$ appartient à $\mathcal N_{H(i,i)}$.

### Q1.4

#### Solution

Pour $A$ unimodulaire, le produit des pivots positifs de $H$ vaut $|\det A|$, donc $1$. Ils valent tous $1$. Sous chacun d’eux, les restes sont nuls, d’où $H=I$.
On a donc $A=U^{-1}$. D’après 1.1, l’inverse de chaque facteur élémentaire est produit de matrices élémentaires. En inversant l’ordre des facteurs, on obtient **une écriture de $A$ comme produit de matrices élémentaires**.

En particulier, $A$ possède un inverse entier. Réciproquement, si $AB=I$ avec $A,B$ entières, leurs déterminants sont deux entiers de produit $1$. Chacun vaut donc $1$ ou $-1$.

**Les inversibles de $\mathcal M_n(\mathbb Z)$ sont exactement les matrices unimodulaires.**

### Q1.5

#### Solution

L’existence vient de 1.3. Supposons que $A=HQ$ et $A=H'Q'$ répondent aux conditions. Posons $V=Q(Q')^{-1}$. Cette matrice unimodulaire vérifie $H'=HV$. L’expression $V=H^{-1}H'$ montre qu’elle est triangulaire inférieure à diagonale strictement positive. Ses termes diagonaux sont des entiers de produit $1$.
Ils valent tous $1$, et les diagonales de $H$ et $H'$ coïncident.

Fixons $j$. À l’étape $i>j$, supposons nuls tous les $V(k,j)$ pour $j<k<i$. L’entrée $(i,j)$ du produit donne

$$H'(i,j)-H(i,j)=H(i,i)V(i,j).$$

Le membre de gauche est la différence de deux restes modulo $H(i,i)$. Sa valeur absolue est strictement inférieure à ce module. Il est donc nul, ainsi que $V(i,j)$. Cette récurrence commence en $i=j+1$. On obtient $V=I$, puis $H'=H$ et $Q'=Q$.

**La décomposition normalisée est unique.**

## Partie 1 (suite) — Équations en nombres entiers et opérations « modulo »

### Q1.6

#### Solution

On pose $A_{\vec a}(x)=(Ax)\bmod\vec a$. Deux points $u,v$ de $\mathcal N_{\vec c}$ ont même image exactement quand $A_{\vec a}(u-v)=0$.
Toute différence $x=u-v$ vérifie $|x_i|<c_i$ pour chaque $i$.

Réciproquement, pour un vecteur entier $x$ vérifiant ces inégalités, posons

$$
\begin{aligned}
u_i&=\max(x_i,0),\\
v_i&=\max(-x_i,0).
\end{aligned}
$$

Ces deux points appartiennent à $\mathcal N_{\vec c}$ et $x=u-v$. Une solution non nulle dans les bornes prescrites fournit donc deux points distincts de même image.

**La restriction est injective si et seulement si la seule solution de $A_{\vec a}(x)=0$ dans ces bornes est $0$.**

### Q1.7

#### Solution

Posons $D=\operatorname{diag}(\vec a)$. Comme $A$ est unimodulaire, la matrice $A^{-1}D$ est entière et non singulière. Écrivons $A^{-1}D=HQ$ avec $H(i,i)=c_i$.
L’image de $x$ est nulle si et seulement s’il existe un vecteur entier $y$ tel que $Ax=Dy$. Dans ce cas,

$$
\begin{aligned}
x&=A^{-1}Dy\\
&=H(Qy).
\end{aligned}
$$

Comme $Q$ permute $\mathbb Z^n$, les solutions sont exactement les $x=Hz$ lorsque $z$ parcourt les vecteurs entiers.

Si $z$ est non nul, soit $i$ son premier indice non nul. La triangularité donne $x_i=c_i z_i$, donc $|x_i|\ge c_i$. La question 1.6 assure l’injectivité. En outre,

$$
\begin{aligned}
\#\mathcal N_{\vec c}&=\det H\\
&=|\det(A^{-1}D)|\\
&=\prod_i a_i\\
&=\#\mathcal N_{\vec a}.
\end{aligned}
$$

**La restriction de $A_{\vec a}$ à $\mathcal N_{\vec c}$ est donc bijective sur $\mathcal N_{\vec a}$.**

### Q1.8

#### Solution

Ici tous les modules et tous les côtés valent $a$. Si $a=1$, les deux boîtes sont des singletons et le pgcd demandé vaut $1$ pour toute matrice. Supposons désormais $a>1$ pour le sens direct.

Si $\det A\wedge a=1$, le déterminant est non nul. Dans $A=HQ$, tous les pivots de $H$ sont premiers à $a$, puisque leur produit vaut $|\det A|$.
Soit $Ax\equiv0\pmod a$ et posons $z=Qx$. L’équation de la ligne $i$ de $Hz\equiv0\pmod a$, une fois les composantes précédentes nulles modulo $a$, se réduit à

$$H(i,i)z_i\equiv0\pmod a.$$

Bézout permet de simplifier par le pivot. De proche en proche, $z\equiv0\pmod a$, puis $x\equiv0\pmod a$ car $Q^{-1}$ est entière. Sous les bornes de 1.6, on obtient $x=0$. L’injectivité entraîne ici la bijectivité.

Réciproquement, si $A_{\vec a}$ est surjective, pour chaque vecteur de base $e_j$, il existe des vecteurs entiers $b_j,y_j$ tels que $Ab_j=e_j+a y_j$. En assemblant ces colonnes, on obtient, même pour $a=1$,

$$\boxed{AB=I+aC}.$$

Le déterminant étant un polynôme entier des coefficients, il vient

$$\det A\,\det B\equiv1\pmod a.$$

Ainsi $\det A$ est premier à $a$. Enfin, chaque entrée peut être réduite modulo $a$ sans modifier l’image. La surjectivité sur les entiers équivaut donc à celle de la restriction. **La restriction à la boîte commune est bijective si et seulement si**

$$\boxed{\det A\wedge a=1}.$$

## Partie 2 — Quelques propriétés des carrés latins

**Carrés latins et groupes**

### Q2.1

#### Solution

Sur $\mathcal N_3$, la loi $x\star y=(x-y)\bmod 3$ donne un carré latin car chacune de ses translations est une permutation. Son seul neutre à droite possible est $0$, mais $0\star1=2$. **Il n’existe donc pas de neutre bilatère pour cette loi.**

Pour réduire un carré quelconque, permutons les colonnes afin que la ligne $0$ devienne $(0,1,\ldots,n-1)$. La case $(0,0)$ vaut alors $0$. Permutons les lignes autres que la première pour ordonner aussi la colonne $0$. Ces opérations donnent un carré équivalent dont **le neutre est $0$**.

Jusqu’à l’ordre $3$, il n’existe à chaque ordre qu’un carré réduit. Ce sont les matrices

$$L_1=\begin{pmatrix}0\end{pmatrix}$$

$$L_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$

$$L_3=\begin{pmatrix}0&1&2\\1&2&0\\2&0&1\end{pmatrix}.$$

À l’ordre trois, placer $0$ au centre forcerait $2$ à sa droite, déjà présent dans cette colonne. Le $2$ est donc imposé au centre, et tout le reste suit.

Les deux permutations de réduction sont uniques. Réciproquement, on peut librement défaire la permutation des dernières lignes puis celle des colonnes. Chaque carré réduit donne donc $n!(n-1)!$ carrés distincts.

**Il y a une seule classe d’équivalence à chacun des ordres 1, 2 et 3.** Les nombres de carrés latins sont respectivement **1, 2 et 12**.

### Q2.2

#### Solution

Pour tout $n\ge1$, posons

$$\boxed{A(i,j)=(i+j)\bmod n}.$$

Dans chaque ligne et chaque colonne, on effectue une translation modulo $n$, inversible par la translation opposée. **Il existe donc un carré latin de toute taille strictement positive.**

### Q2.3

#### Solution

Notons $e$ le neutre de $G$ et écrivons les compositions de droite à gauche. L’associativité de $\star$ et l’injectivité de $f$ donnent, après développement,

$$
g\big(f(g(x)\bullet h(y))\big)\bullet h(z)
=g(x)\bullet h\big(f(g(y)\bullet h(z))\big).
$$

Prenons $g(x)=e$ et $h(z)=e$, ce qui est possible par surjectivité. Il reste

$$\boxed{hfg=gfh}.$$

Notons $F$ cette bijection de $H$ sur $G$. En imposant seulement $h(z)=e$, puis seulement $g(x)=e$, on trouve successivement

$$
\begin{aligned}
g(x\star y)&=g(x)\bullet F(y),\\
hf(g(y)\bullet b)&=F(y)\bullet b
\end{aligned}
$$

pour tout $b\in G$, puisque $h$ est surjective. D’où

$$
\begin{aligned}
F(x\star y)&=hf\big(g(x\star y)\big)\\
&=hf\big(g(x)\bullet F(y)\big)\\
&=F(x)\bullet F(y).
\end{aligned}
$$

**La bijection $hfg$ est un isomorphisme.**

### Q2.4

#### Solution

Réduisons la table et notons $0$ son neutre. Pour $a\ne0$, la translation à gauche par $a$ n’a pas de point fixe. En effet, $a\bullet x=x$ répéterait dans la colonne $x$ la valeur de la ligne $0$. De même pour la translation à droite.

Si tous les carrés valent $0$, le produit de deux non-nuls distincts est le troisième non-nul. En effet, $0$ est déjà pris sur la diagonale et les deux facteurs sont exclus par les translations. On obtient la première table ci-dessous.

Sinon, choisissons $a$ de carré $b\ne0$. On a $b\ne a$. Notons $c$ le dernier élément. Les deux translations par $a$ commencent par $0\mapsto a\mapsto b$.
Comme elles n’ont pas de point fixe, elles doivent continuer par $b\mapsto c\mapsto0$. Dans la ligne $b$, il reste $0$ et $a$ à placer.
La colonne $c$ contient déjà $0$. On a donc $b\bullet c=a$ et $b\bullet b=0$. La dernière ligne est forcée. En numérotant dans l’ordre $0,a,b,c$, on obtient la seconde table.

$$K=\begin{pmatrix}0&1&2&3\\1&0&3&2\\2&3&0&1\\3&2&1&0\end{pmatrix}$$

$$Z=\begin{pmatrix}0&1&2&3\\1&2&3&0\\2&3&0&1\\3&0&1&2\end{pmatrix}$$

Ce sont les tables de l’addition sur $(\mathbb Z/2\mathbb Z)^2$ et sur $\mathbb Z/4\mathbb Z$. Elles ne sont pas isomorphes puisque seule la première vérifie que tout carré est neutre. Par 2.3, elles ne peuvent être équivalentes. **Il existe exactement deux classes à l’ordre $4$.**

À l’ordre $5$, considérons

$$L=\begin{pmatrix}0&1&2&3&4\\1&0&3&4&2\\2&3&4&0&1\\3&4&1&2&0\\4&2&0&1&3\end{pmatrix}.$$

Chaque ligne et chaque colonne de $L$ contient une fois chacun des symboles de $0$ à $4$. Le carré est donc latin. La première ligne et la première colonne donnent le neutre $0$. Or

$$
\begin{aligned}
(1\bullet1)\bullet2&=2,\\
1\bullet(1\bullet2)&=4.
\end{aligned}
$$

D’après 2.3, si ce carré était équivalent à une table de groupe, sa loi serait isomorphe à celle du groupe, donc associative. C’est impossible. Les ordres inférieurs sont couverts par 2.1 et la classification précédente. **Le minimum est $5$.**

## Partie 2 (suite) — Carrés eulériens et carrés magiques

### Q2.5

#### Solution

Pour chaque symbole $j$, sa position dans la ligne $i$ de $B$ est unique. Deux lignes distinctes le placent dans des colonnes différentes, donc $\sigma_j$ est une permutation. Pour chaque ligne $i$, l’unique couple dont la seconde composante vaut $j$ est

$$\big(A(i,\sigma_j(i)),j\big).$$

Deux groupes de cases correspondant à des valeurs différentes de $j$ ne produisent aucun couple commun. **Les deux carrés sont donc orthogonaux si et seulement si, pour tout $j$, les valeurs $A(i,\sigma_j(i))$ sont deux à deux distinctes.**

Pour une table cyclique d’ordre $2p$, numérotons les éléments par les exposants d’un générateur. Cela revient à réordonner simultanément les cases des deux carrés et à renommer les valeurs du premier, ce qui préserve l’orthogonalité. On a alors $A(i,k)=(i+k)\bmod 2p$. En sommant sur les indices de $\mathcal N_{2p}$, posons

$$S=\sum_i i.$$

S’il existait un orthogonal, la somme des $A(i,\sigma_j(i))$ vaudrait $S$. Or la permutation des colonnes donne

$$
\begin{aligned}
S&\equiv\sum_i\big(i+\sigma_j(i)\big)\pmod{2p}\\
&\equiv 2S\pmod{2p}.
\end{aligned}
$$

Il faudrait $S\equiv0\pmod{2p}$, alors que $S=p(2p-1)$ est congru à $p$ modulo $2p$. **Une table cyclique d’ordre pair n’a aucun orthogonal.**

### Q2.6

#### Solution

Soit $(A,B)$ un carré eulérien diagonal. Construisons

$$\boxed{M(i,j)=nA(i,j)+B(i,j)}.$$

Par unicité du quotient et du reste, les $n^2$ couples distincts donnent les $n^2$ entiers de $\mathcal N_{n^2}$, chacun une fois. Sur chaque ligne, colonne ou diagonale, les valeurs de $A$ et celles de $B$ parcourent séparément $\mathcal N_n$. La somme commune est donc

$$
\begin{aligned}
k&=(n+1)\frac{n(n-1)}2\\
&=\frac{n(n^2-1)}2.
\end{aligned}
$$

**Le carré $M$ est magique.**

### Q2.7

#### Solution

$$
\begin{array}{c|ccc}
\text{Ordre}&\text{Eulérien}&\text{Eulérien diagonal}&\text{Magique}\\
\hline
1&\text{Oui}&\text{Oui}&\text{Oui}\\
2&\text{Non}&\text{Non}&\text{Non}\\
3&\text{Oui}&\text{Non}&\text{Oui}\\
4&\text{Oui}&\text{Oui}&\text{Oui}
\end{array}
$$

**Ordre 1.** Le couple de deux matrices $(0)$ est eulérien diagonal, et $(0)$ est magique.

**Ordre 2.** L’unique classe est celle de la table cyclique. Toute équivalence appliquée au premier carré préserve l’existence d’un orthogonal en appliquant au second les mêmes permutations de lignes et de colonnes. La question 2.5 exclut donc les deux types eulériens. Dans un carré magique, l’égalité des sommes de la première ligne et de la première colonne imposerait $M(0,1)=M(1,0)$, ce qui est exclu.

**Ordre 3.** Prenons $A(i,j)=(i+j)\bmod3$ et $B(i,j)=(i-j)\bmod3$. Ce sont deux carrés latins. La somme et la différence des deux valeurs déterminent $2i$ et $2j$ modulo $3$.
Comme $2$ est inversible modulo $3$, le couple détermine la case.

Dans un carré latin diagonal de cet ordre, la ligne, la colonne et les deux diagonales du centre couvriraient toutes les cases. Le symbole central ne pourrait réapparaître nulle part, alors qu’il doit figurer trois fois. Il n’existe donc aucun carré eulérien diagonal. Un carré magique, de somme $12$, est

$$M_3=\begin{pmatrix}7&0&5\\2&4&6\\3&8&1\end{pmatrix}.$$

**Ordre 4.** Prenons

$$A=\begin{pmatrix}0&2&3&1\\1&3&2&0\\2&0&1&3\\3&1&0&2\end{pmatrix}$$

$$B=\begin{pmatrix}0&3&1&2\\1&2&0&3\\2&1&3&0\\3&0&2&1\end{pmatrix}.$$

On les obtient en permutant les colonnes de la table $K$ de 2.4. Les diagonales de $A$ sont $(0,3,1,2)$ et $(1,2,0,3)$.
Celles de $B$ sont $(0,2,3,1)$ et $(2,0,1,3)$. Le codage $M_4=4A+B$ donne

$$
M_4=\begin{pmatrix}
0&11&13&6\\
5&14&8&3\\
10&1&7&12\\
15&4&2&9
\end{pmatrix}.
$$

On y lit une fois chacun des entiers de $0$ à $15$, ce qui prouve l’orthogonalité. **Le couple est eulérien diagonal et $M_4$ est magique de somme $30$** par 2.6.

### Q2.8

#### Solution

Sur $\mathcal N_n$, l’application $t\mapsto (ut+v)\bmod n$ est bijective exactement quand $u\wedge n=1$, par translation et par 1.8 en dimension un. Dans $A$, les pas des lignes et des colonnes valent respectivement $b$ et $a$.

**Le carré est latin si et seulement si**

$$\boxed{(ab)\wedge n=1}.$$

Sur les deux diagonales, les expressions avant réduction sont $(a+b)i$ et $(a-b)i+b(n-1)$. Il faut donc en outre que $a+b$ et $a-b$ soient premiers à $n$. **La condition nécessaire et suffisante pour être latin diagonal** réunit les quatre contraintes en une seule.

$$\boxed{\big(ab(a+b)(a-b)\big)\wedge n=1}.$$

Si $A$ et $B$ sont latins, la matrice de l’application envoyant les indices sur les deux valeurs modulo $n$ est

$$F=\begin{pmatrix}a&b\\c&d\end{pmatrix}.$$

Les $n^2$ couples sont distincts exactement quand cette application est bijective sur $\mathcal N_n^2$. Par 1.8, **les deux carrés latins sont orthogonaux si et seulement si**

$$\boxed{(ad-bc)\wedge n=1}.$$

### Q2.9

#### Solution

Prenons $A(i,j)=(i+2j)\bmod n$ et $B(i,j)=(2i+j)\bmod n$. Les pas des lignes et des colonnes valent $1$ ou $2$. Ceux des diagonales sont $3$ et $\pm1$.
Le déterminant vaut $-3$. Si $n$ n’est multiple ni de $2$ ni de $3$, tous ces entiers sont premiers à $n$. D’après 2.8 puis 2.6, **$nA+B$ est magique**.

À l’ordre $5$, on obtient

$$
\boxed{M_5=\begin{pmatrix}
0&11&22&8&19\\
7&18&4&10&21\\
14&20&6&17&3\\
16&2&13&24&5\\
23&9&15&1&12
\end{pmatrix}}.
$$

La somme commune vaut $60$.

## Partie 3 — Hyper-rectangles latins

**Étude des tailles compatibles élémentaires**

### Q3.1

#### Solution

Il faut pouvoir choisir $c$ boîtes parmi $d$. Leur remplissage exige au moins $cm$ boules et la capacité totale vaut $dm$.
Réciproquement, remplissons $c$ boîtes puis distribuons les $n-cm$ boules restantes dans les autres, de capacité totale $(d-c)m$. On peut les remplir successivement jusqu’à épuisement. La condition exacte est donc

$$
\boxed{\begin{aligned}
c&\in\{0,\ldots,d\},\\
n&\in\{cm,\ldots,dm\}.
\end{aligned}}
$$

**La procédure $P$ de la figure 2 parcourt une fois chaque répartition admissible en boîtes numérotées.** On le prouve par récurrence sur $d$. Pour $d=1$, l’unique contenu possible est $n$, admissible par hypothèse.

Si $d>1$, soit $i$ le contenu de la dernière boîte.

- **Boîte incomplète.** Il faut encore $c$ boîtes pleines. Il doit rester entre $cm$ et $(d-1)m$ boules. Comme la dernière boîte peut contenir de zéro à $m-1$ boules, on trouve exactement les bornes $\max(0,n-m(d-1))$ et $\min(m-1,n-cm)$ de la boucle. Si toutes les boîtes doivent être pleines, la boucle est vide.
- **Boîte pleine.** Il faut et il suffit que $n\ge m$ sous les hypothèses initiales. Il reste $n-m$ boules pour $d-1$ boîtes dont au moins $\max(0,c-1)$ pleines. La capacité restante suffit par $n\le dm$. Le minimum exigé est garanti par $n\ge cm$ et le test de cette branche.

Chaque appel porte sur une boîte de moins et satisfait les contraintes. Les branches sont disjointes par la valeur de $i$. L’hypothèse de récurrence prouve donc la terminaison, l’exhaustivité et l’absence de doublons. Le tableau est complet à chaque passage au cas de base. **Pour conserver les résultats, il faut alors en émettre une copie.**

### Q3.2

#### Solution

Fixons un premier $\alpha$ divisant $p$. Notons $r$ son exposant dans le nombre de symboles et $e_i$ son exposant dans $c_i$.
Posons $E=\sum_i e_i$ et $m=\max_i e_i$. En supprimant le facteur $c_i$, il reste l’exposant $E-e_i$. La compatibilité impose donc

$$\boxed{E\ge r+m}.$$

Supposons la taille élémentaire. Si l’inégalité était stricte, on pourrait diviser par $\alpha$ une composante d’exposant positif. Toute somme après suppression perdrait au plus une unité et resterait au moins égale à $r$. Les autres premiers ne seraient pas affectés. Il faut donc $E=r+m$.

Si le maximum était atteint au seul indice $k$, divisons $c_k$ par $\alpha$. Le produit omettant $k$ ne change pas. Pour toute autre omission, l’exposant initial était au moins $r+1$, donc reste suffisant. Nouvelle contradiction.

**L’exposant total vaut $r+m$ et au moins deux composantes ont l’exposant $m$.**

### Q3.3

#### Solution

Soit $p=\alpha^r$ avec $\alpha$ premier et $r\ge1$. Aucun autre facteur premier ne peut intervenir dans une taille élémentaire, car on pourrait l’enlever sans modifier les contraintes.
Fixons le maximum $m$ des exposants. Il faut répartir $r+m$ unités dans $d$ boîtes de capacité $m$, dont au moins deux pleines. Les bornes de 3.1 donnent

$$
\begin{aligned}
m&\ge\left\lceil\frac r{d-1}\right\rceil,\\
m&\le r.
\end{aligned}
$$

Ces conditions de répartition suffisent. Chaque suppression laisse au moins $r$ unités. Si l’on diminue un exposant positif d’indice $i$, on peut omettre un autre indice de maximum $m$. Les $r$ unités qui restaient deviennent insuffisantes. La taille est donc élémentaire.

Voici la procédure de la figure 2 sous forme de générateur Python. La liste `boites` est partagée par les appels et chaque feuille en renvoie une copie immuable.

```python
def P(n, m, c, d):
    boites = [0] * d

    def repartir(reste, pleines, nombre):
        if nombre == 1:
            boites[0] = reste
            yield tuple(boites)
            return
        debut = max(0, reste - m * (nombre - 1))
        fin = min(m - 1, reste - pleines * m)
        for i in range(debut, fin + 1):
            boites[nombre - 1] = i
            yield from repartir(reste - i, pleines, nombre - 1)
        if reste >= m:
            boites[nombre - 1] = m
            yield from repartir(reste - m, max(0, pleines - 1), nombre - 1)

    yield from repartir(n, c, d)

def puissances(alpha, r, d):
    minimum = (r + d - 2) // (d - 1)
    for m in range(minimum, r + 1):
        for exposants in P(r + m, m, 2, d):
            yield tuple(alpha ** e for e in exposants)
```

Pour $p$ quelconque, on le décompose en puissances de premiers distincts. La compatibilité se teste séparément pour chaque premier. De même, toute réduction stricte d’une taille compatible diminue au moins un exposant, et une réduction possible pour un seul premier suffit à contredire l’élémentarité. **On prend donc tous les produits composante par composante d’un choix de taille élémentaire par puissance première.**

```python
def tailles(facteurs, d):
    # facteurs contient les couples (premier, exposant) de p.
    def combiner(indice, taille):
        if indice == len(facteurs):
            yield taille
            return
        alpha, r = facteurs[indice]
        for choix in puissances(alpha, r, d):
            produit = tuple(x * y for x, y in zip(taille, choix))
            yield from combiner(indice + 1, produit)

    yield from combiner(0, (1,) * d)
```

Le maximum se lit sur chaque vecteur produit par $P$ et la factorisation de chaque coordonnée est unique. Il n’y a donc aucun doublon. Pour $p=1$, la liste des facteurs est vide et seule la taille $(1,\ldots,1)$ est produite.

## Partie 3 (suite) — Une construction particulière d’hyper-rectangles latins de la forme $A_{\vec a}$

### Q3.4

#### Solution

Une multi-bijection donne le même nombre d’antécédents à chaque valeur de l’ensemble d’arrivée. La propriété (i) implique (ii) en prenant la tranche $x_i=0$.

Pour un indice fixé $i$, notons $A_i$ la colonne correspondante et $B$ la matrice privée de cette colonne. La suppression de cette même position dans $x$ donne le vecteur $y$.
Appliquée à $\vec c$, elle donne la taille $\vec b$. L’insertion de $k$ à la position supprimée identifie bijectivement $\mathcal N_{\vec b}$ à la tranche $x_i=k$. Sur celle-ci,

$$A_{\vec a}(x)=(By+kA_i)\bmod\vec a.$$

Pour $k=0$, cette identification donne exactement $B_{\vec a}$, d’où l’équivalence de (ii) et (iii). Pour tout autre $k$ admissible, la translation de vecteur $kA_i$ modulo $\vec a$ permute les valeurs de sortie. Elle préserve donc l’égalité des effectifs. Ainsi (ii) entraîne (i).

**Les trois conditions sont équivalentes.**

### Q3.5

#### Solution

Chaque tranche d’un hyper-cube latin contient chacun des $p$ symboles exactement une fois. Pour tout $i$,

$$\frac{\prod_j c_j}{c_i}=p.$$

En multipliant par $c_i$, on voit que tous les $c_i$ valent le même entier $q$. On obtient

$$\boxed{p=q^{d-1}}.$$

Réciproquement, identifions les symboles à $\mathcal N_q^{d-1}$. Prenons la matrice bi-diagonale dont la ligne $j$ porte deux $1$ aux positions $j$ et $j+1$ et des zéros ailleurs. La composante de sortie d’indice $j$ est

$$y_j=(x_j+x_{j+1})\bmod q.$$

Dès que $x_i$ est fixé, les valeurs $y_j$ imposent successivement les coordonnées à sa droite par soustraction, puis celles à sa gauche de la même manière. À chaque pas il existe un unique reste admissible. Toute sortie possède donc un unique antécédent sur chaque tranche, même pour $q=1$. **La construction fournit l’hyper-cube demandé.**

### Q3.6

#### Solution

Notons $\underline x$ le vecteur privé de sa dernière composante, et de même pour les tailles et les modules. Posons $t=d-2$ et écrivons

$$A=\begin{pmatrix}\underline A&0\\z&1\end{pmatrix}.$$

D’après 3.4, il suffit de traiter les tranches où la coordonnée fixée vaut $0$. La tranche $x_{d-1}=0$ est couverte par l’hypothèse de multi-bijectivité.

Fixons donc $x_i=0$ avec $i<d-1$ et une sortie $(\underline y,y_t)$.
L’hyper-rectangle de dimension $d-1$ fournit un nombre $\nu_i$ de choix de $\underline x$ donnant $\underline y$, indépendant de cette valeur. Pour chacun de ces choix, il reste à résoudre

$$x_{d-1}\equiv y_t-z\underline x\pmod{a_t}.$$

Puisque $a_t$ divise $c_{d-1}$, chaque classe a exactement $c_{d-1}/a_t$ représentants admissibles. Le nombre d’antécédents sur cette tranche vaut donc

$$\boxed{\mu_i=\nu_i\frac{c_{d-1}}{a_t}}.$$

Il est indépendant de la sortie. **On obtient un hyper-rectangle latin de dimension $d$.**

### Q3.7

#### Solution

Posons $g=u\wedge v$ et écrivons $u=gu'$ et $v=gv'$. Les entiers $u'$ et $v'$ sont premiers entre eux.
Par Bézout, tout diviseur commun de $u'$ et $v'w$ divise $w$. La réciproque pour un diviseur commun de $u'$ et $w$ est immédiate. En extrayant $g$, on obtient

$$\boxed{u\wedge(vw)=(u\wedge v)\left(\frac{u}{u\wedge v}\wedge w\right)}.$$

Notons $t=d-2$. Pour $k$ de $1$ à $d$, introduisons les produits et pgcd suivants. Un produit vide vaut $1$.

$$
\begin{aligned}
F_k&=c_k\cdots c_{d-1},\\
G_k&=p\wedge F_k.
\end{aligned}
$$

**(1) et (3).** Pour $0\le i\le t$, la formule (1) du sujet et l’identité précédente donnent

$$
\begin{aligned}
a_i&=\frac{G_{i+1}}{G_{i+2}}\\
&=\frac{p}{G_{i+2}}\wedge c_{i+1}.
\end{aligned}
$$

Ainsi chaque $a_i$ est un entier strictement positif qui divise $c_{i+1}$.

**(2).** L’omission de $c_0$ donne $p\mid F_1$, donc $G_1=p$. De plus $G_d=1$. Par télescopage,

$$\boxed{a_0\cdots a_t=p}.$$

**(4).** Posons $b=p\wedge c_{d-1}$ et $p'=p/b$. En particulier $a_t=b$. Pour $1\le k\le d-1$, l’identité initiale appliquée au dernier facteur de $F_k$ donne

$$G_k=b\left(p'\wedge (c_k\cdots c_{d-2})\right).$$

Le facteur $b$ se simplifie dans tous les quotients donnant $a_0,\ldots,a_{t-1}$. On retrouve bien $\underline{\vec a}$ par la formule (1) avec $\underline{\vec c}$ et $p'$.

**(5).** Pour un entier $M$, on a $p\mid c_{d-1}M$ si et seulement si $p'\mid M$. Cela résulte de la simplification par $b$ puis de Bézout.
En omettant successivement chacune des composantes d’indice inférieur à $d-1$ dans la condition initiale, on en déduit la compatibilité de $\underline{\vec c}$ avec $p'$.

Posons maintenant

$$
\begin{aligned}
X_i&=c_0\cdots c_i,\\
Y_i&=a_0\cdots a_i.
\end{aligned}
$$

L’omission de $c_{i+1}$ donne $p\mid X_iF_{i+2}$. En simplifiant par $G_{i+2}$ comme précédemment, on voit que $p/G_{i+2}$ divise $X_i$. Or ce quotient vaut $Y_i$ par télescopage.
Ainsi, pour tout $i$ de $0$ à $t$,

$$\boxed{Y_i\mid X_i}.$$

### Q3.8

#### Solution

Posons $t=d-2$. La matrice $C$ est de taille $t+1$, avec première ligne $(v_0,\ldots,v_t)$ et bloc inférieur $\begin{pmatrix}S&0\end{pmatrix}$.
On commence par le cas $v_t>0$ et $s_i>0$ pour tout $i$, qui est celui de la construction.

**Taille deux.** Posons $r_1=v_1$ et $r_0=v_0\wedge r_1$. Prenons des entiers $x,y$ tels que $xv_0+yr_1=r_0$. Alors

$$
\begin{pmatrix}v_0&r_1\\s_0&0\end{pmatrix}
\begin{pmatrix}x&r_1/r_0\\y&-v_0/r_0\end{pmatrix}
=\begin{pmatrix}r_0&0\\xs_0&r_1s_0/r_0\end{pmatrix}.
$$

La matrice du changement de colonnes est entière et de déterminant $-1$ par le choix de $x,y$. Réduire $xs_0$ modulo le second pivot ne change aucun des deux pivots.

**Taille générale.** Initialisons $r_t=v_t$ et procédons pour $i$ de $t-1$ à $0$. Au début de l’étape $i$, la colonne $i$ est intacte.
La colonne $i+1$ porte $r_{i+1}$ sur la première ligne et des zéros des lignes $1$ à $i+1$ incluses. C’est vrai initialement pour la dernière colonne. Sur les lignes $0$ et $i+1$, ces deux colonnes forment donc le bloc

$$\begin{pmatrix}v_i&r_{i+1}\\s_i&0\end{pmatrix}.$$

Appliquons aux deux colonnes entières la transformation précédente, avec $r_i=v_i\wedge r_{i+1}$. La colonne $i+1$ est désormais nulle au-dessus de son pivot. La colonne $i$ porte $r_i$ en tête et des zéros aux lignes $1$ à $i$. L’invariant est rétabli pour l’étape suivante.

La matrice obtenue est triangulaire inférieure à diagonale positive. La réduction des coefficients sous les pivots de 1.3 ne change pas la diagonale. Par 1.5, on a donc bien

$$
\boxed{\begin{aligned}
r_t&=v_t,\\
r_i&=v_i\wedge r_{i+1},\\
h_{i+1}&=\frac{r_{i+1}s_i}{r_i},\\
h_0&=r_0.
\end{aligned}}
$$

**Portée de la formule.** L’énoncé autorise des coefficients entiers quelconques. Or

$$|\det C|=|v_t|\,|s_0\cdots s_{t-1}|.$$

Si ce produit est nul, il ne peut y avoir de diagonale strictement positive. Sinon, des changements de signe de colonnes permettent de prendre $r_t=|v_t|$ et d’employer $|s_i|$ dans la formule de $h_{i+1}$. Les changements de signe éventuels des $v_i$ ne modifient pas les pgcd.

### Q3.9

#### Solution

On reprend $t=d-2$ et les produits $X_i$ et $Y_i$ de 3.7. On convient que $Y_{-1}=1$. La descente commence en $r_t=a_t$. Fixons un indice $i$ de la descente et posons

$$
\begin{aligned}
R&=r_{i+1},\\
g&=R\wedge c_{i+1},\\
e&=R\wedge a_i.
\end{aligned}
$$

D’après 3.7 (3), $a_i$ divise $c_{i+1}$, donc $a_i\wedge g=e$.

Comme $w_i=R/g$, on peut extraire $w_i$ des deux arguments du pgcd. On obtient

$$
\begin{aligned}
r_i&=(a_iw_i)\wedge R\\
&=w_i(a_i\wedge g)\\
&=R\frac{R\wedge a_i}{R\wedge c_{i+1}}.
\end{aligned}
$$

Il en résulte

$$
\begin{aligned}
h_{i+1}&=\frac{R a_i}{r_i}\\
&=\frac{g a_i}{e}\\
&=\operatorname{ppcm}(g,a_i).
\end{aligned}
$$

Les deux arguments de ce ppcm divisent $c_{i+1}$. Ainsi **$h_{i+1}$ divise $c_{i+1}$**.

Montrons maintenant par récurrence descendante que

$$\boxed{r_iY_{i-1}\mid X_i}.$$

Au rang $t$, le membre de gauche vaut $Y_t$, qui divise $X_t$ par 3.7 (5). Supposons le résultat au rang $i+1$. Par 3.7 (5), écrivons $X_i=Y_i M$ avec $M$ entier.
L’hypothèse de récurrence donne $R Y_i\mid X_i c_{i+1}$. Après simplification, $R$ divise $M c_{i+1}$, donc $R/g$ divise $M$ par Bézout.

Ainsi $w_i\mid M$. Comme $r_i$ divise $a_iw_i$, il divise $a_i M$. En multipliant par $Y_{i-1}$, on obtient le résultat au rang $i$. Au rang zéro, on conclut

$$\boxed{r_0\mid c_0}.$$

### Q3.10

#### Solution

Construisons par récurrence sur $d$ la suite des modules de 3.7 et une matrice $A$ réalisant l’hyper-rectangle. On impose en outre que **la suppression de la première colonne de $A$ laisse une matrice triangulaire inférieure à diagonale unité**.

**Initialisation.** En dimension $2$, la compatibilité impose que $p$ divise chacun des deux côtés. On prend $\vec a=(p)$ et

$$A=\begin{pmatrix}1&1\end{pmatrix}.$$

Sur chaque tranche, la coordonnée libre parcourt un nombre entier de systèmes complets de restes modulo $p$. La propriété supplémentaire est satisfaite.

**Construction de la dernière ligne.** Pour $d\ge3$, posons $t=d-2$. D’après 3.7, le dernier module est $a_t=p\wedge c_{d-1}$. La taille tronquée est compatible avec $p'=p/a_t$, et ses modules sont ceux de $\underline{\vec a}$. L’appel récursif fournit

$$\underline A=\begin{pmatrix}u&T\end{pmatrix},$$

où $u$ est une colonne et $T$ est triangulaire inférieure à diagonale unité, de taille $t$. Calculons la ligne $w=(w_0,\ldots,w_{t-1})$ par la descente de 3.9. Posons

$$\boxed{A=\begin{pmatrix}u&T&0\\1-wu&-wT&1\end{pmatrix}}.$$

Après suppression de la première colonne, le bloc $T$ est prolongé en bas par une dernière ligne et à droite par une colonne nulle sauf pour le dernier coefficient, égal à $1$. L’invariant est donc conservé. De plus $a_t$ divise $c_{d-1}$. Par 3.6, il reste à traiter la tranche $x_{d-1}=0$.

**Matrice de la tranche.** Notons $B$ la matrice privée de la dernière colonne de $A$ et $D=\operatorname{diag}(\vec a)$. Introduisons

$$L=\begin{pmatrix}1&0\\u&T\end{pmatrix}$$

et

$$U=\begin{pmatrix}w&1\\I_t&0\end{pmatrix}.$$

Pour former la première ligne de $UB$, on ajoute à la dernière ligne de $B$ la combinaison des lignes précédentes de coefficients $w$. Les termes en $wu$ et $wT$ se simplifient. Les autres lignes reproduisent le bloc supérieur de $B$. Il vient

$$UB=L.$$
Les deux matrices sont unimodulaires, par développement selon la dernière colonne pour $U$ et par triangularité pour $L$. Il en va donc de même de $B$, et

$$B^{-1}D=L^{-1}(UD).$$

Dans $UD$, la dernière entrée de la première ligne vaut $v_t=a_t$. Pour $i<t$, les paramètres de 3.8 sont $s_i=a_i$ et $v_i=w_i a_i$. La multiplication à gauche par $L^{-1}$ conserve la diagonale d’Hermite.
En effet, si $UD=HQ$, le facteur $L^{-1}H$ est encore triangulaire inférieur avec la même diagonale positive. Les réductions de 1.3 le normalisent sans changer ses pivots, et 1.5 donne la conclusion.

**Du pavé à la tranche.** Par 3.8 et 3.9, la diagonale d’Hermite $\vec h$ de $B^{-1}D$ vérifie $h_i\mid c_i$ à chaque indice. Cela inclut le premier pivot $h_0=r_0$.
Par 1.7, $B_{\vec a}$ est une bijection de $\mathcal N_{\vec h}$ sur $\mathcal N_{\vec a}$.

Découpons chaque intervalle d’indices de longueur $c_i$ en intervalles consécutifs de longueur $h_i$. La boîte $\mathcal N_{\underline{\vec c}}$ est ainsi réunion disjointe de translatés de $\mathcal N_{\vec h}$.
Sur le translaté de vecteur $b$, les images sont décalées de $Bb$ modulo $\vec a$. Chaque symbole y apparaît donc une fois. Sa multiplicité totale sur la tranche est

$$\prod_{i=0}^{t}\frac{c_i}{h_i}.$$

La tranche est une multi-bijection. Par 3.6, **toute taille compatible admet un hyper-rectangle latin de la forme $A_{\vec a}$.**

Le programme suivant renvoie les modules et la matrice. La dernière ligne s’obtient en retranchant à $(1,0,\ldots,0,1)$ les lignes précédentes prolongées par un zéro, pondérées par les $w_j$.

```python
from math import gcd

def construire(cotes, p):
    d = len(cotes)
    if d == 2:
        return (p,), [[1, 1]]

    dernier = gcd(p, cotes[-1])
    modules, haut = construire(cotes[:-1], p // dernier)
    ligne = [1] + [0] * (d - 2) + [1]
    r = dernier
    for j in range(d - 3, -1, -1):
        w = r // gcd(r, cotes[j + 1])
        r = gcd(w * modules[j], r)
        for k in range(d - 1):
            ligne[k] -= w * haut[j][k]
    matrice = [ancienne + [0] for ancienne in haut]
    matrice.append(ligne)
    return modules + (dernier,), matrice
```

## Bilan

La réduction par colonnes donne la forme d’Hermite et deux critères de bijectivité. Pour un module commun, le déterminant doit être premier au module. Pour les modules éventuellement différents de la construction finale, les pivots d’Hermite déterminent les côtés d’une boîte sur laquelle chaque symbole est atteint une fois.

Les carrés latins ont une seule classe par ordre jusqu’à $3$, puis deux à l’ordre $4$. L’ordre $5$ est le premier où une table peut échapper à toutes les classes de groupes. Le codage des couples orthogonaux diagonaux fournit notamment des carrés magiques dès que $n$ est premier à $6$.

Enfin, une tranche d’indice $i$ contient $\prod_{j\ne i}c_j$ cases. La dernière construction prouve que **la divisibilité par $p$ de chacun de ces produits est nécessaire et suffisante** pour l’existence d’un hyper-rectangle latin sur $p$ symboles.
