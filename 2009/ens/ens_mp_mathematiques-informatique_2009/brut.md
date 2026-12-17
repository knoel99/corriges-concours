# ENS MP — Mathématiques-informatique 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Épreuve de quatre heures du groupe I, commune aux ENS de Paris, Lyon et Cachan. Les calculatrices sont interdites. Les 31 questions passent des matrices d’un graphe à une représentation de son groupe critique par les tas de sable, puis à une bijection avec les arbres couvrants.

À partir de la partie 3, un sommet hors du puits est stable quand sa hauteur est strictement inférieure à son degré. Pour un graphe ayant au moins deux sommets, le témoin de retour dans la définition de la récurrence doit apporter des grains dans chaque composante du graphe privé du puits. Dans les énoncés de bijection, on fixe la masse totale, choisie nulle pour le groupe. Ces conventions et les contre-exemples aux formulations imprimées sont détaillés dans la revue.

## Partie 1 — Matrice d’incidence et matrice Laplacienne d’un graphe

### Q1.1

#### Solution

La colonne de $L_G$ associée à une arête $\{a,b\}$ avec $a<b$ a pour seules entrées non nulles $1$ en ligne $a$ et $-1$ en ligne $b$. Dans $L_GL_G^{\mathsf T}$, l’entrée diagonale d’indice $i$ est donc le nombre d’arêtes incidentes à $i$, soit $d_i$. Pour $i\ne j$, seule l’éventuelle arête $\{i,j\}$ contribue à l’entrée $(i,j)$, avec un produit de signes égal à $-1$. On retrouve ainsi toutes les entrées du Laplacien.

$$\boxed{\Delta_G=L_GL_G^{\mathsf T}}$$

### Q1.2

#### Solution

Le théorème spectral s’applique à la matrice réelle symétrique $\Delta_G$. On peut donc considérer un vecteur propre réel $v\ne 0$ associé à la valeur propre réelle $\lambda$. D’après Q1.1, le produit scalaire de $\Delta_G v$ avec $v$ vaut $\lVert L_G^{\mathsf T}v\rVert^2$. L’équation propre donne alors

$$\lambda=\frac{\lVert L_G^{\mathsf T}v\rVert^2}{\lVert v\rVert^2}.$$

La coordonnée de $L_G^{\mathsf T}v$ associée à l’arête $\{i,j\}$, orientée avec $i<j$, est $v_i-v_j$. Par conséquent,

$$\boxed{\lambda=\frac{\sum_{\{i,j\}\in E}(v_i-v_j)^2}{\sum_{i=1}^n v_i^2}}.$$

Les valeurs propres sont donc **réelles et positives au sens large**. En particulier, le vecteur $e$ dont toutes les coordonnées valent $1$ donne la valeur propre nulle puisque $L_G^{\mathsf T}e=0$.

### Q1.3

#### Solution

D’après Q1.2, si $\Delta_Gv=0$, alors $v_i=v_j$ le long de chaque arête $\{i,j\}$. Par propagation le long d’un chemin, $v$ est constant sur chaque composante connexe. Réciproquement, un vecteur constant sur les composantes est annulé par $L_G^{\mathsf T}$, donc par $\Delta_G$. Dans le cas connexe,

$$\boxed{\ker\Delta_G=\mathbb{R}e}.$$

Si $G$ a $c$ composantes connexes, leurs vecteurs indicateurs forment une base de $\ker\Delta_G$. Le théorème du rang donne alors

$$\boxed{\operatorname{rg}\Delta_G=n-c}.$$

En particulier, le rang vaut $n-1$ lorsque $G$ est connexe.

### Q1.4

#### Solution

Le produit scalaire de deux lignes d’indices différents de $k$ est inchangé par rapport à $L_G$. La ligne $k$ de $L_{G,k}$ est unitaire et orthogonale aux autres lignes. Il en résulte

$$\boxed{\Delta_{G,k}=L_{G,k}L_{G,k}^{\mathsf T}}.$$

Pour un vecteur propre réel $v\ne 0$ de $\Delta_{G,k}$, l’argument de Q1.2 donne

$$\boxed{\lambda=\frac{\lVert L_{G,k}^{\mathsf T}v\rVert^2}{\lVert v\rVert^2}}.$$

Soit $w$ le vecteur obtenu en annulant la $k$-ième coordonnée de $v$. Les $m$ premières composantes de $L_{G,k}^{\mathsf T}v$ sont celles de $L_G^{\mathsf T}w$, et la dernière vaut $v_k$. La formule s’écrit donc aussi

$$\lambda=\frac{v_k^2+\sum_{\{i,j\}\in E}(w_i-w_j)^2}{\sum_{i=1}^n v_i^2}.$$

Si $G$ est connexe, un vecteur $v$ dans le noyau vérifierait $v_k=0$ et $w_i=w_j$ sur toutes les arêtes. Ainsi $w$ serait constant sur le graphe. Comme $w_k=0$, on aurait $w=0$, puis $v=0$. **Le noyau est trivial et le rang de $\Delta_{G,k}$ vaut $n$.**

### Q1.5

#### Solution

Les lignes de $\Delta_{G,k}$ sont $x_k$ en position $k$ et $\Delta_i-e_{i,k}x_k$ aux positions $i\ne k$, où $e_{i,k}$ désigne une entrée de $\Delta_G$. Elles forment une base d’après Q1.4. En ajoutant $e_{i,k}$ fois la ligne $k$ à chaque ligne $i\ne k$, on retrouve $\Delta_i$. Ces opérations réversibles conservent l’indépendance. **La famille $\{\Delta_i:i\ne k\}\cup\{x_k\}$ est libre.**

### Q1.6

#### Solution

Par les formules de Cramer, $\delta v$ est à coordonnées entières pour $\delta=|\det A|$, car chaque numérateur est le déterminant d’une matrice entière. Pour chaque $i$, divisons $\delta v_i$ par l’entier strictement positif $\delta$.

$$\delta v_i=\delta v_i''+v_i'$$

Le reste $v_i'$ est compris entre $0$ et $\delta-1$. En divisant par $\delta$, on obtient la décomposition demandée.

$$\boxed{v_i=\frac{v_i'}{\delta}+v_i''}$$

## Partie 2 — Le groupe critique d’un graphe

### Q2.1

#### Solution

L’ensemble des sommes $\sum_{i=1}^k a_ig_i$ avec $a_i\in\mathbb{Z}$ contient le neutre et tous les $g_i$. Il est stable par addition et par passage à l’opposé, donc c’est un sous-groupe. Tout sous-groupe contenant les $g_i$ contient aussi leurs multiples entiers et toutes les sommes de ces multiples. Ainsi,

$$\boxed{\langle g_1,\dots,g_k\rangle=\left\{\sum_{i=1}^k a_i g_i\ \middle|\ (a_1,\dots,a_k)\in\mathbb{Z}^k\right\}}.$$

### Q2.2

#### Solution

Chaque colonne du Laplacien a pour somme zéro, puisque le terme diagonal $d_j$ est compensé par les $d_j$ termes $-1$ de la colonne $j$. Par conséquent, pour tout $r$,

$$\Delta_r=-\sum_{i\ne r}\Delta_i.$$

La ligne omise appartient donc au sous-groupe engendré par celles qui restent. **Pour tout $r$, le vecteur $x_k$ et les $\Delta_i$ d’indices $i\ne r$ engendrent $\Delta(G,k)$.**

### Q2.3

#### Solution

La relation est réflexive puisque $x-x=0\in H$. Elle est symétrique car, si $x-y\in H$, son opposé $y-x$ appartient à $H$. Enfin, si $x-y\in H$ et $y-z\in H$, leur somme $x-z$ appartient à $H$. La relation est donc transitive. **C’est une relation d’équivalence.**

### Q2.4

#### Solution

Si $x-x'\in H$ et $y-y'\in H$, on a

$$(x+y)-(x'+y')=(x-x')+(y-y').$$

Cette différence appartient à $H$, si bien que $\overline{x+y}$ est indépendant des représentants choisis. L’associativité et la commutativité passent aux classes par celles de l’addition dans $K$. Le neutre est $\overline{0}$ et l’opposé de $\overline{x}$ est $\overline{-x}$. **L’addition ainsi définie fait de $K/H$ un groupe abélien.**

### Q2.5

#### Solution

Soit $(b_1,\dots,b_n)$ la base de Q1.5, constituée de $x_k$ et des $\Delta_i$ pour $i\ne k$. Par Q2.2, ces vecteurs engendrent $\Delta(G,k)$ sur $\mathbb{Z}$. La matrice $B$ de colonnes $b_j$ est entière et inversible. Avec $\delta=|\det B|$, la preuve de Q1.6 montre que pour tout $z\in\mathbb{Z}^n$, ses coordonnées $c_j$ dans cette base vérifient

$$c_j=q_j+\frac{r_j}{\delta}$$

avec $q_j\in\mathbb{Z}$ et $r_j\in\{0,\dots,\delta-1\}$. En retranchant $\sum_jq_jb_j$ à $z$, on obtient dans la même classe

$$z'=\sum_{j=1}^n\frac{r_j}{\delta}b_j.$$

Le vecteur $z'$ est entier comme différence de deux vecteurs entiers. Le dénominateur dépend seulement de $B$, donc il y a au plus $\delta^n$ représentants possibles. **Le groupe $C(G,k)$ est fini.**

### Q2.6

#### Solution

L’image $\phi(H)$ est un sous-groupe de $K'$ par stabilité de $H$ et additivité de $\phi$. Définissons $\overline{\phi}:K/H\to K'/\phi(H)$ par

$$\overline{\phi}(x_H)=\phi(x)_{\phi(H)}.$$

Si $x_H=y_H$, alors $\phi(x)-\phi(y)=\phi(x-y)$ appartient à $\phi(H)$, donc l’application est bien définie. La réciproque suit de l’injectivité de $\phi$, ce qui montre l’injectivité de $\overline{\phi}$. La surjectivité suit de celle de $\phi$, et l’application respecte l’addition par l’additivité de $\phi$. **On a donc $K/H\simeq K'/\phi(H)$.**

### Q2.7

#### Solution

Posons $y_i=x_i-x_k$ pour $i\ne k$ et $y_k=-x_\ell$, puis définissons $\phi$ sur $\mathbb{Z}^n$ par $\phi(x_i)=y_i$, en l’étendant par additivité. Les $y_i$ d’indices $i\ne k$ donnent une écriture unique de tout vecteur entier de somme nulle, car les coefficients dans cette écriture sont ses coordonnées d’indices $i\ne k$. Pour tout vecteur $z$ de somme $s$, le vecteur $z-sx_\ell$ a une somme nulle et $z$ s’écrit

$$z=(z-sx_\ell)-s y_k.$$

Le coefficient de $y_k$ est imposé par la somme des coordonnées. On a donc une écriture unique dans les $y_i$ pour tout vecteur de $\mathbb{Z}^n$, ce qui prouve que $\phi$ est un automorphisme.

La somme des entrées de la ligne $i$ de $\Delta_G$ vaut zéro. En utilisant $\sum_{j\ne k}e_{i,j}=-e_{i,k}$, le calcul de $\sum_j e_{i,j}y_j$ donne

$$\phi(\Delta_i)=\Delta_i-e_{i,k}x_\ell.$$

Comme $\phi(x_k)=-x_\ell$, le sous-groupe image contient $x_\ell$ et tous les $\Delta_i$, et tous ses générateurs sont dans $\Delta(G,\ell)$. Ainsi $\phi(\Delta(G,k))=\Delta(G,\ell)$. L’isomorphisme sur les quotients donné par Q2.6 conclut.

$$\boxed{C(G,k)\simeq C(G,\ell)}$$

## Partie 3 — Tas de sable sur un graphe et configurations récurrentes

### Q3.1

#### Solution

Un éboulement retranche l'un des générateurs de $\Delta(G,n)$, donc conserve la classe dans $C(G,n)$. Par composition, **$u$ et $v$ ont même classe dans $C(G,n)$** dès que $u\overset{*}{\to}v$. De plus, chaque $\Delta_i$ est de somme nulle. La masse totale $\sigma(u)=\sum_{i=1}^n u_i$, coordonnée du puits comprise, est donc conservée.

### Q3.2

#### Solution

**(a)** Un sommet de $S_k$ a au moins un voisin dans $S_{k-1}$ et aucun voisin à distance inférieure à $k-1$. Lors de son éboulement, les composantes du potentiel avant l'indice $k-1$ restent inchangées et celle d'indice $k-1$ augmente strictement. Le potentiel $\mu$ croît donc strictement pour l'ordre lexicographique qui commence au puits.

Si la configuration initiale a $p$ grains hors puits, leur nombre reste compris entre $0$ et $p$. La coordonnée du puits reste comprise entre sa valeur initiale et cette valeur augmentée de $p$, par conservation de $\sigma$. Le potentiel ne prend donc qu'un nombre fini de valeurs. **Toute suite poursuivie tant qu'un sommet peut s'ébouler se termine sur une configuration stable.**

**(b)** Soit $a_i$ le nombre d'éboulements du sommet $i<n$ dans une première avalanche complète de $u$ vers $v$. Avant un éventuel premier dépassement dans une seconde suite légale, ses compteurs $b_j$ satisfont $b_j\le a_j$ pour tout $j<n$, avec $b_i=a_i$ au sommet $i$ qui devrait s'ébouler. Notons $N(i)$ l'ensemble des voisins de $i$ et $h_i$ la hauteur de ce sommet à cet instant.

$$h_i=u_i-d_i a_i+\sum_{j\in N(i)\setminus\{n\}}b_j$$

Comme $b_j\le a_j$, on a $h_i\le v_i$. Or $v_i<d_i$ par stabilité. Le dépassement est donc impossible. Si la seconde suite se termine elle aussi sur une configuration stable, l'échange des deux suites donne l'inégalité inverse pour tous les compteurs. Elles ont les mêmes compteurs et **la même configuration finale**.

### Q3.3

#### Solution

**(a)** Ajouter une configuration positive $z$ à tous les termes d'une suite légale conserve la positivité de chaque terme et les différences successives. On peut donc appliquer à $u+v$ la suite $u\overset{*}{\to}u'$ avec décalage $v$, puis la suite $v\overset{*}{\to}v'$ avec décalage $u'$. On obtient bien

$$\boxed{u+v\overset{*}{\to}u'+v'.}$$

**(b)** La propriété vaut exactement quand $v$ charge chaque composante connexe du graphe privé du puits. En effet, une composante hors puits initialement vide reste vide, car aucun éboulement ne peut lui apporter de grains de l'extérieur. Cela exclut en particulier un $v$ non nul porté par le puits seul.

Pour la suffisance, partons d'une configuration $z$ atteinte depuis $kv$, avec initialement $z=v$ et $k=1$. Si $z_s>0$ et si un voisin $t$ de $s$, distinct du puits, est vide, multiplions $z$ par $d_s+1$. Par (a), la configuration $(d_s+1)z$ est atteinte depuis $(d_s+1)kv$. Ébouler $s$ laisse au moins un grain en $s$, donne un grain à $t$ et conserve la positivité des coordonnées hors puits déjà strictement positives. Répétons cette construction le long des arêtes de chaque composante. **On obtient une configuration $w$ strictement positive en tout sommet hors puits, atteinte depuis un multiple de $v$.**

**(c)** Supposons que $u$ soit stable et qu'il existe un témoin $v$ admissible tel que $u+v\overset{*}{\to}u$. Pour tout entier $j\ge 1$, des applications successives de (a) donnent

$$u+jv\overset{*}{\to}u.$$

Choisissons $k,w$ comme en (b), puis $t$ assez grand pour que $u+tw$ domine $\delta$ hors puits. Par (a), $u+tkv$ atteint $u+tw$. La stabilisation de $u+tkv$ est $u$, donc $u+tw\overset{*}{\to}u$ d'après Q3.2. On prend $u'=u+tw-\delta$, qui est positive au sens du sujet.

Réciproquement, si $u'+\delta\overset{*}{\to}u$ avec $u'$ positive, posons $v=u'+\delta-u$. Pour $i<n$, la stabilité donne $u_i<d_i$, donc $v_i\ge 1$. L'ajout de $v$ est admissible et ramène $u$ à lui-même. On a donc l'équivalence demandée avec la définition corrigée.

Avec la définition littérale, prendre les arêtes $\{1,4\}$, $\{2,3\}$ et $\{3,4\}$, avec puits $4$. L'ajout $x_1-x_4$ à la configuration nulle peut être intégralement envoyé au puits par un éboulement de $1$. Pourtant aucune configuration dominant $\delta$ hors puits ne peut atteindre $0$. Il faudrait ébouler les sommets de la branche $\{2,3\}$, et le dernier éboulement sur cette branche laisserait au moins un grain à l'autre sommet. L'implication de la récurrence littérale vers (c) est donc fausse.

Pour le graphe réduit au puits, il n'y a aucun éboulement et on a $\delta=0$. Le témoin nul est alors admissible. Toute configuration est stable et vérifie (c), tandis que la définition littérale avec témoin non nul ne donne aucune configuration récurrente.

### Q3.4

#### Solution

Notons $L=\langle\Delta_1,\ldots,\Delta_n\rangle$. La relation $\sum_{i=1}^n\Delta_i=0$ permet d'écrire $u-v=\sum_{i<n} c_i\Delta_i$ avec $c_i$ entiers. Posons $c_i^+=\max(c_i,0)$ et $c_i^-=\max(-c_i,0)$. On définit $w$ par

$$w=u+\sum_{i<n}c_i^-\Delta_i.$$

Alors

$$w=v+\sum_{i<n}c_i^+\Delta_i.$$

En retranchant les vecteurs $\Delta_i$ avec les multiplicités $c_i^-$ ou $c_i^+$ respectivement, on obtient **$w\overset{*}{\Rightarrow}u$ et $w\overset{*}{\Rightarrow}v$**. La relation $\Rightarrow$ autorise ces soustractions indépendamment des signes des coordonnées.

### Q3.5

#### Solution

Soit $r=\delta\oplus\delta$. Pour $i<n$, la définition de $\varepsilon$ donne

$$\varepsilon_i=2d_i-r_i.$$

Par stabilité de $r$,

$$\varepsilon_i\ge d_i+1.$$

Ainsi $\varepsilon$ est positive. La différence $\delta-r$ est également positive. En l'ajoutant à la suite $2\delta\overset{*}{\to}r$, on obtient **$\delta+\varepsilon\overset{*}{\to}\delta$** par Q3.3(a). Enfin $\varepsilon=2\delta-r$ est dans $L$, car elle est la somme des vecteurs retranchés lors de cette avalanche.

### Q3.6

#### Solution

Supposons $u$ récurrente et choisissons $u'$ telle que $u'+\delta\overset{*}{\to}u$. La configuration $u'+\delta+\varepsilon$ atteint $u+ \varepsilon$ en ajoutant $\varepsilon$ à cette suite. Elle atteint également $u$ en passant d'abord par $u'+\delta$, grâce à Q3.5. Comme $u$ est stable, l'unicité de la stabilisation donne $u+\varepsilon\overset{*}{\to}u$.

Réciproquement, **si $u$ est stable** et si $u+\varepsilon\overset{*}{\to}u$, le témoin $\varepsilon$ rend $u$ récurrente, car il charge toutes les composantes hors puits. Dans le cas du puits seul, le témoin nul convient.

La restriction aux configurations stables est nécessaire. Dès que le graphe comporte un sommet autre que le puits, $\delta$ est instable, mais vérifie la relation de retour par Q3.5.

### Q3.7

#### Solution

Pour une configuration $u$ quelconque, choisissons $k\ge 0$ tel que $u+k\varepsilon$ domine $\delta$ hors puits. C'est possible car $\varepsilon_i>0$ pour $i<n$. Stabilisons $u+k\varepsilon$ en $v$. Q3.3(c) s'applique avec $u'=u+k\varepsilon-\delta$, donc $v$ est récurrente. On a $u-v\in L$ puisque $\varepsilon$ et les vecteurs des éboulements sont dans $L$.

Si $v_1,v_2$ sont deux configurations récurrentes dont la différence est dans $L$, prenons le départ commun et les deux suites de Q3.4. Choisissons $k$ tel que l'ajout de $k\varepsilon$ rende positives toutes les configurations de ces deux suites finies. Les suites décalées deviennent légales et partent de la même configuration. Elles mènent à $v_1+k\varepsilon$ et $v_2+k\varepsilon$. Pour $a\in\{1,2\}$, Q3.6 et des translations positives successives donnent

$$v_a+k\varepsilon\overset{*}{\to}v_a.$$

Par unicité de la stabilisation, $v_1=v_2$. **Chaque classe modulo $L$ contient donc une unique configuration récurrente**, de la même masse que les autres éléments de sa classe.

Avec la récurrence littérale, l'unicité échoue sur le graphe de Q3.3. La configuration $v=(0,0,1,-1)$ revient à elle-même après l'ajout de $(1,0,1,-2)$ et les éboulements successifs de $1$, $3$ et $2$. Elle est stable et distincte de $0$, également récurrente au sens littéral. Or

$$v=\Delta_2+\Delta_3.$$

### Q3.8

#### Solution

Fixons la masse totale à zéro, et désignons par $R_0(G)$ l'ensemble des configurations récurrentes de cette masse. Si $u,v\in R_0(G)$, la conservation de la masse donne $\sigma(u\oplus v)=0$. On peut écrire $u'+\delta\overset{*}{\to}u$ avec $u'$ positive par Q3.3(c). En ajoutant $v$ à cette suite puis en stabilisant, on obtient

$$(u'+v)+\delta\overset{*}{\to}u\oplus v.$$

Ainsi $u\oplus v$ est récurrente. L'opération est donc interne à $R_0(G)$.

Considérons l'application $\Phi$ qui envoie $u\in R_0(G)$ sur sa classe dans $C(G,n)$. Un représentant quelconque $a\in\mathbb Z^n$ d'une classe peut être remplacé par $a-\sigma(a)x_n$, de masse nulle et de même classe. Q3.7 donne un représentant récurrent de masse nulle congru à ce vecteur modulo $L$. Donc $\Phi$ est surjective. Si deux configurations $u,v\in R_0(G)$ ont même image, on peut écrire

$$u-v=\ell+q x_n$$

avec $\ell\in L$ et $q\in\mathbb Z$. La masse de $\ell$ vaut zéro. La masse de $u-v$ impose donc $q=0$. Q3.7 donne $u=v$, d'où l'injectivité.

Les éboulements préservent la classe par Q3.1, ce qui donne

$$\Phi(u\oplus v)=\Phi(u)+\Phi(v).$$

La bijection $\Phi$ transporte ainsi la loi du groupe critique sur $R_0(G)$. **$(R_0(G),\oplus)$ est un groupe abélien isomorphe à $C(G,n)$.**

Si l'on conserve toutes les masses, il faut tenir compte de l'entier $\sigma(u)$. La même preuve donne une bijection compatible avec l'addition entre l'ensemble des configurations récurrentes de masse quelconque et $C(G,n)\times\mathbb Z$, en associant à chaque configuration sa classe dans $C(G,n)$ et sa masse. Modulo les translations de la coordonnée du puits, on retrouve $R_0(G)$ et l'isomorphisme demandé. Pour le graphe réduit au puits, l'unique configuration de masse nulle est $0$ et le groupe critique est trivial.

Si l'on garde la récurrence au sens imprimé, même à masse nulle, le graphe de Q3.3 possède deux configurations récurrentes distinctes, $0$ et $v=x_3-x_4$, qui sont chacune idempotentes pour $\oplus$. Pour $v$, il suffit d'ébouler $3$ puis $2$ depuis $2v$ pour retrouver $v$. **Ces deux idempotents excluent une structure de groupe.**

## Partie 4 — Configurations récurrentes et arbres couvrants

### Q4.1

#### Solution

Dans une configuration stable, $u_i<d_i$ pour tout $i<n$. Chaque arête apporte une unité au degré de chacune de ses deux extrémités, donc $\sum_{i=1}^{n}d_i=2m$. On obtient

$$\boxed{\sum_{i=1}^{n-1}u_i\leq 2m}$$

### Q4.2

#### Solution

Notons $a_i$ et $b_i$ les nombres d’éboulements du sommet $i<n$ dans les deux séquences. Les deux déplacements valent $u-v$, donc

$$\sum_{i=1}^{n-1}(a_i-b_i)\Delta_i=0$$

D’après Q1.5, la famille $(\Delta_i)_{i<n}$ est libre. **Les nombres d’éboulements coïncident à chaque sommet.**

### Q4.3

#### Solution

La borne imprimée échoue sur un graphe réduit à une arête joignant le puits à un sommet portant un grain. L’étape $1$ effectue un éboulement et $S_{>1}$ est vide. On établit la borne corrigée suivante, où $N_i$ est le nombre d’éboulements à l’étape $i$ et $\mu_{\geq i}$ est évalué sur la configuration initiale $u$.

$$\boxed{N_i\leq \mu_{\geq i}(u)(1+|S_{>i}|)}$$

Les distances au puits de deux sommets voisins diffèrent d’au plus un. On note $S_{\geq i}=S_i\cup S_{>i}$. Les étapes d’indice strictement supérieur à $i$ ne font donc sortir aucun grain de $S_{\geq i}$. Pendant l’étape $i$, les couches plus proches du puits restent inactives. Chaque éboulement en $S_i$ envoie au moins un grain vers $S_{i-1}$, par une arête d’un plus court chemin vers le puits. Le nombre d’éboulements en $S_i$ est ainsi au plus $\mu_{\geq i}(u)$, de même que le nombre d’exécutions non vides de (a).

Au début de chaque exécution de (a), $S_{>i}$ est stable grâce à la fin de l’étape précédente ou à la dernière exécution de (b). En (a), chaque sommet de $S_i$ s’éboule au plus une fois. Si un sommet $s$ de $S_{>i}$ allait s’ébouler une deuxième fois en (b) avant tout autre deuxième éboulement dans $S_{>i}$, chacun de ses voisins lui aurait envoyé au plus un grain depuis le début de (a). Comme $s$ a déjà perdu $d_s$ grains à son premier éboulement, sa hauteur serait au plus égale à sa hauteur initiale, strictement inférieure à $d_s$. Cela interdit le deuxième éboulement. Ainsi (b) compte au plus $|S_{>i}|$ éboulements par exécution de (a), ce qui prouve la borne.

L’ordre proposé aboutit à une configuration stable puisque chaque étape stabilise toutes les couches d’indice au moins $i$ et qu’il y a terminaison d’après Q3.2. Comme $\mu_{\geq i}(u)\leq p$ et $1+|S_{>i}|\leq n$, le nombre total d’éboulements est majoré par

$$\boxed{\sum_{i=1}^{\ell}N_i\leq \ell np}$$

La borne vaut pour toute avalanche issue de $u$ d’après Q4.2.

### Q4.4

#### Solution

Hors du puits, $(\delta\oplus\delta)_i\geq 0$. Il suit de la définition de $\varepsilon$ que

$$\varepsilon_i\leq 2d_i$$

Le test de récurrence stabilise $u+\varepsilon$, qui porte au plus $6m$ grains hors du puits par Q4.1 et la somme des degrés. Le calcul de $\varepsilon$ lui-même stabilise $2\delta$, qui en porte au plus $4m$. Pour le calcul de $u\oplus v$, les deux récurrentes sont stables et $u+v$ porte aussi au plus $4m$ grains hors du puits. Les trois stabilisations sont donc **en $O(\ell nm)$ éboulements**, la borne étant $6\ell nm$ pour le test avec $\varepsilon$ disponible et $4\ell nm$ pour le calcul de $u\oplus v$ ou celui de $\varepsilon$.

La minoration mentionnée après cette question concerne aussi les grains hors du puits. En effet, Q3.5 donne

$$\sum_{i=1}^{n-1}\varepsilon_i\ge 2m-d_n+n-1$$

Cette quantité est au moins $2m$ puisque $d_n\le n-1$. Le contenu du puits ramène la masse totale de $\varepsilon$ à zéro.

### Q4.5

#### Solution

Le critère s’énonce pour une configuration stable $u$. Sans cette hypothèse, sur une seule arête, la hauteur $1$ hors du puits peut être retrouvée après l’ajout de $\beta$ et un éboulement, alors qu’elle est instable.

Supposons $u$ récurrente. D’après Q3.3(c), partant de $\delta+u'$ avec $u'$ positive, on atteint $u$. En ajoutant $\beta$ à chaque configuration de la suite (Q3.3(a)), on atteint donc $u+\beta$ depuis $\delta+u'+\beta$. Sa stabilisée $w$ est récurrente par le même critère. De plus,

$$\beta=\sum_{i=1}^{n-1}\Delta_i$$

Donc $w-u$ est une combinaison entière des $\Delta_i$. Par l’unicité de Q3.7, $w=u$.

Réciproquement, si $u$ est stable et que $u+\beta\xrightarrow{*}u$, alors $\beta$ est un témoin de récurrence. Chaque composante du graphe privé du puits comporte un voisin du puits, par connexité de $G$, et reçoit donc un grain de $\beta$. Celui-ci a une masse totale nulle et est non nul pour $n\geq 2$. **Une configuration stable $u$ est récurrente si et seulement si $u+\beta\xrightarrow{*}u$.**

Si un retour à $u$ est possible, ses nombres d’éboulements $a_i$ satisfont

$$\sum_{i=1}^{n-1}a_i\Delta_i=\beta$$

La liberté des $\Delta_i$ hors du puits donne $a_i=1$ pour tout $i<n$. Plus généralement, dans toute stabilisation de $u+\beta$, même lorsque $u$ est stable et non récurrente, un premier deuxième éboulement est impossible. Avant ce deuxième éboulement, chaque voisin a fourni au plus un grain, y compris le puits dont l’apport est $\beta$. Le sommet concerné a déjà perdu $d_i$ grains, donc sa hauteur est au plus $u_i<d_i$.

**Le test effectue au plus $n-1$ éboulements.** On stabilise $u+\beta$, puis on vérifie que tous les sommets hors du puits ont été éboulés. Avec les listes d’adjacence et une file où un sommet entre dès que sa hauteur atteint son degré, l’implantation prend $O(n+m)$ opérations. L’initialisation et les mises à jour parcourent au plus un nombre constant de fois chaque liste.

### Q4.6

#### Solution

Lors d’un éboulement simultané, l’éboulement d’un sommet augmente ou préserve la hauteur des autres sommets. Les sommets instables d’un même tour peuvent donc être traités dans un ordre quelconque en donnant la même configuration finale du tour. Chaque tour non terminal effectue au moins un éboulement et Q3.2 assure la terminaison. Cette preuve vaut pour toute entrée stable, même si une valeur $+\infty$ de la fonction de sélection empêche de former une arête.

Si $u$ est récurrente, Q4.5 garantit que chaque sommet hors du puits s’éboule une fois. Les $R_i$, avec $R_{-1}=\{n\}$, forment donc une partition. Considérons $k\in R_i$. Si $i\geq 1$, le sommet $k$ était stable au tour précédent et reçoit exactement un grain de chaque voisin appartenant à $R_{i-1}$. Pour $i=0$, la stabilité dans $u$ et l’ajout de $\beta$ donnent le même raisonnement avec le puits pour seul élément de $R_{-1}$. Dans les deux cas, la hauteur au moment de l’éboulement satisfait

$$0\leq u_k^{(i)}-d_k$$

$$u_k^{(i)}-d_k<|V_k\cap R_{i-1}|$$

Ainsi **`select` renvoie bien un voisin de $k$ dans $R_{i-1}$**. Toutes les arêtes de $A_i$ sont bien formées.

### Q4.7

#### Solution

Chaque sommet de $R_i$ choisit une arête vers un sommet de $R_{i-1}$. En suivant ces arêtes depuis un sommet, l’indice décroît jusqu’à $-1$ et on atteint le puits. Le sous-graphe $(X,A)$ est donc connexe.

Dans un éventuel cycle simple, un sommet d’indice de tour maximal serait lié à deux voisins distincts dont l’indice est inférieur, puisque chaque arête relie des tours consécutifs. Cela lui donnerait deux arêtes vers le tour précédent, alors qu’il en a choisi une seule. **Le sous-graphe est acyclique, donc c’est un arbre couvrant.** Ici un cycle simple du graphe simple non orienté a au moins trois arêtes, avec des sommets distincts avant le retour au départ. Un aller-retour sur l’unique arête d’un graphe à deux sommets donnerait un contre-exemple avec la définition imprimée.

### Q4.8

#### Solution

On fixe la masse totale, par exemple à zéro. Sans cette convention, deux récurrentes différant seulement au puits ont les mêmes éboulements et le même arbre. Sur une seule arête dont le sommet $2$ est le puits, toutes les configurations $(0,t)$ sont récurrentes et conduisent au même arbre.

Dans l’arbre $T=(X,A)$ de Q4.7, le sommet du tour $i$ a pour distance au puits $i+1$ puisque le chemin vers le puits suit les parents en remontant d’un tour à chaque arête. L’arbre détermine donc tous les $R_i$. Pour $k\in R_i$, notons $a_k$ le nombre de voisins de $k$ dans les tours strictement antérieurs à $i$, et $r_k$ le rang à partir de zéro du parent de $k$ parmi les voisins de $k$ dans $R_{i-1}$, ordonnés par étiquette. Avant son éboulement, $k$ a reçu $a_k$ grains, puits compris. La règle de `select` donne

$$\boxed{u_k=d_k-a_k+r_k}$$

L’arbre détermine ainsi toutes les hauteurs hors du puits. La masse fixée impose la hauteur restante. **L’application est injective à masse fixée.**

### Q4.9

#### Solution

Soit $T$ un arbre couvrant enraciné en $n$. Pour chaque sommet $k<n$, notons $h_k$ sa distance au puits dans $T$ et $p(k)$ son parent sur l’unique chemin vers le puits. On prend $h_n=0$. Parmi les voisins de $k$ **dans $G$**, soient $a_k$ le nombre de voisins de profondeur strictement inférieure à $h_k$ et $b_k$ celui des voisins de profondeur $h_k-1$. Soit $r_k$ le rang à partir de zéro de $p(k)$ parmi ces $b_k$ voisins, classés par étiquette. On définit

$$u_k=d_k-a_k+r_k$$

Les relations $a_k\leq d_k$, $0\leq r_k$, $r_k<b_k$ et $b_k\leq a_k$ entraînent $u_k\geq 0$ et $u_k<d_k$. On complète $u$ au puits par l’unique valeur donnant une masse totale nulle.

Montrons qu’au tour $i$, les sommets qui s’éboulent sont exactement ceux de profondeur $i+1$. Initialement, l’ajout de $\beta$ représente l’apport du puits, de profondeur zéro. Supposons qu’au début du tour $i$ les sommets des profondeurs $1$ à $i$ se soient déjà éboulés une fois. Un sommet $k$ de profondeur $i+1$ a alors reçu ses $a_k$ grains provenant des profondeurs antérieures. Sa hauteur vaut $d_k+r_k$, il est donc instable. Pour un sommet de profondeur au moins $i+2$, l’apport des $b_k$ voisins de profondeur $h_k-1$ n’a pas encore eu lieu. Sa hauteur est au plus $d_k+r_k-b_k$, strictement inférieure à $d_k$. Enfin, les sommets déjà éboulés ne peuvent s’ébouler à nouveau par l’argument du premier deuxième éboulement de Q4.5. Cela établit la récurrence sur les tours.

Chaque sommet hors du puits s’éboule donc une fois et la somme des déplacements ramène $u+\beta$ à $u$. Par Q4.5, $u$ est récurrente. Lors du tour de $k$, l’excédent vaut $r_k$ et `select` choisit exactement le parent $p(k)$. **L’arbre produit est $T$.**

### Q4.10

#### Solution

Q4.7 donne une application des configurations récurrentes vers les arbres couvrants. À masse totale fixée, Q4.8 et Q4.9 établissent son injectivité et sa surjectivité. Pour l’ensemble $R_0(G)$ des configurations récurrentes normalisées à masse nulle, on obtient donc

$$\boxed{|R_0(G)|=\#\{\text{arbres couvrants de }G\}}$$

Pour une autre masse fixée, on change seulement la coordonnée du puits, ce qui laisse l’arbre inchangé. Si le graphe est réduit au puits, l’unique configuration de la masse prescrite correspond à l’arbre couvrant sans arête.

## Bilan

Le produit de la matrice d’incidence par sa transposée relie le noyau du Laplacien aux composantes connexes. Les éboulements conservent la masse totale et la classe critique. À masse fixée, la stabilisation fournit un représentant récurrent unique de chaque classe d’éboulements. L’algorithme thermique met ces configurations en bijection avec les arbres couvrants.
