# HEC Option générale — Mathématiques I 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Que reste-t-il d'un vecteur après de nombreuses applications d'une matrice stochastique ? Le vecteur $v_1$, dont toutes les coordonnées valent $1$, reste fixe. La question est de savoir ce que deviennent les autres directions. Les trois parties, indépendantes, donnent trois façons d'aborder cette question.

- **Partie I, Q1 à Q9.** Une matrice triangulaire d'ordre $3$ invite à chercher une base propre. Il faut savoir poursuivre le calcul des puissances même quand cette recherche n'aboutit pas.
- **Partie II, Q10 à Q16.** En dimension $n$, la somme des coordonnées permet de remplacer un calcul matriciel par une décomposition en deux sous-espaces. C'est la partie où les propriétés des projecteurs font gagner le plus de temps.
- **Partie III, Q17 à Q28.** Une inégalité pour la norme du maximum donne des informations à la fois sur les valeurs propres et sur l'image de $f-\mathrm{Id}$. Ce n'est que dans la dernière question du sujet, III.5, que la diagonalisabilité est supposée.

**Organisation du travail.** Les calculs de noyaux, la caractérisation des sommes de lignes et la majoration d'une coordonnée de $f(x)$ sont des entrées abordables. Garder du temps pour la récurrence de I.3 et l'argument de III.4 : ces deux questions expliquent pourquoi les puissances se comportent comme annoncé. Aucun calcul numérique n'est nécessaire.

On utilisera $T=f-\mathrm{Id}$, $F=\ker T$ et $G=\operatorname{Im}T$ pour l'endomorphisme de la partie en cours. Le sous-espace propre pour $\lambda$ sera noté $E_\lambda$.

## Partie I : un premier exemple

Un projecteur sur $F$ de direction $G$ conserve le terme situé dans $F$ et supprime celui situé dans $G$. On commence donc par déterminer ces deux espaces, avant de chercher un changement de base utile pour les puissances.

### Q1
> [!INDICATION]
> Écrire l'équation $f(v)=v$ coordonnée par coordonnée. Utiliser $a+b=1$ dans les deux dernières équations.

#### Solution

**I.1 (a).** Pour $v=(x,y,z)$, la première coordonnée de $f(v)$ est déjà $x$. Les deux autres sont $bx+ay$ et $by+az$. En retranchant $v$ et en remplaçant $a-1$ par $-b$, on trouve
$$T(v)=\bigl(0,b(x-y),b(y-z)\bigr).$$
Comme $b>0$, il faut et il suffit que les deux différences s'annulent. Un vecteur fixe a donc trois coordonnées égales et, réciproquement, tout vecteur de cette forme est fixe. **Le noyau est la droite $\mathbb R v_1$, de base $(v_1)$**, où $v_1=(1,1,1)$.

### Q2
> [!INDICATION]
> Quelle contrainte satisfait la première coordonnée d'un vecteur de l'image ?

> [!INDICATION]
> Pour établir l'inclusion réciproque, chercher deux colonnes de $M-I_3$ proportionnelles aux vecteurs proposés.

#### Solution

**I.1 (b).** La formule de I.1 (a) montre que toute image appartient au plan de première coordonnée nulle. Pour savoir si l'image remplit ce plan, calculons
$$\begin{aligned}
T(e_1)&=b e_2,\\
T(e_3)&=-b e_3.
\end{aligned}$$
Le scalaire $b$ n'étant pas nul, $e_2$ et $e_3$ appartiennent à l'image. Ils engendrent tout le plan et sont indépendants. **Ils forment donc une base de $G$.**

> [!METHODE]
> Décrire une contrainte sur les coordonnées des images ne prouve qu'une inclusion. Ici, exhiber deux images bien choisies donne l'autre inclusion sans aucun calcul de rang.

### Q3
> [!INDICATION]
> Chercher le multiple de $v_1$ qu'il faut retrancher à un vecteur donné pour que le reste soit dans le plan trouvé en I.1 (b).

#### Solution

**I.1 (c).** Dans une décomposition de $(x,y,z)$ en un multiple de $v_1$ et un vecteur de $G$, la première coordonnée est apportée entièrement par le multiple de $v_1$. Son coefficient est donc nécessairement $x$. Or ce choix convient :
$$(x,y,z)=xv_1+(0,y-x,z-x).$$
Le reste a bien sa première coordonnée nulle. Cette construction prouve simultanément l'existence et l'unicité, donc
$$\boxed{\mathbb R^3=F\oplus G}.$$

### Q4
> [!INDICATION]
> Utiliser d'abord la définition du projecteur sur les vecteurs qui sont déjà dans $F$ ou dans $G$. Pour le vecteur restant, exploiter la relation entre $v_1$ et les vecteurs canoniques.

#### Solution

**I.1 (d).** Puisque $v_1\in F$, on a $p(v_1)=v_1$. Les vecteurs $e_3$ et $e_2$ sont dans la direction de projection : leurs images sont nulles. Il reste à utiliser $e_1=v_1-e_2-e_3$, qui donne $p(e_1)=v_1$.

Les colonnes de la matrice cherchée sont les coordonnées de $p(e_1),p(e_2),p(e_3)$, **dans cet ordre** :
$$P=\begin{pmatrix}1&0&0\\1&0&0\\1&0&0\end{pmatrix}.$$
On retrouve bien $p(x,y,z)=xv_1$, conformément à la décomposition de I.1 (c).

> [!PIEGE]
> Projeter sur la droite des vecteurs constants ne signifie pas forcément prendre la moyenne des coordonnées. Il faut aussi tenir compte de la direction de projection.

### Q5
> [!INDICATION]
> Lire les valeurs propres sur la diagonale, puis résoudre le système propre pour celle qui apparaît deux fois. Sa répétition ne donne pas à elle seule la dimension de son sous-espace propre.

#### Solution

**I.2.** La matrice est triangulaire de diagonale $(1,a,a)$. Comme $0<a<1$, il y a exactement deux valeurs propres distinctes. Pour $1$, on connaît déjà $E_1=\mathbb R v_1$.

Pour $a$, la première coordonnée de $(f-a\mathrm{Id})(x,y,z)$ est $(1-a)x$ : il faut donc $x=0$. La deuxième coordonnée est alors nulle, mais la troisième, $by$, impose encore $y=0$. Aucune condition ne porte sur $z$. Ainsi,
$$\boxed{E_a=\mathbb R e_3}.$$
Une base propre de $\mathbb R^3$ devrait contenir trois vecteurs indépendants. Or les deux droites propres n'en fournissent que deux : **$f$ n'est pas diagonalisable.**

### Q6
> [!INDICATION]
> Calculer les images des trois vecteurs de la nouvelle base et les exprimer dans cette base, non dans la base canonique.

#### Solution

**I.3 (a).** Dans $\mathcal B'$, le vecteur $f(v_1)=v_1$ a pour coordonnées $(1,0,0)$. Pour les deux autres vecteurs, la lecture de la matrice initiale donne
$$\begin{aligned}
f(e_2)&=a e_2+b e_3,\\
f(e_3)&=a e_3.
\end{aligned}$$
On place ces trois listes de coordonnées en colonnes :
$$M'=\begin{pmatrix}1&0&0\\0&a&0\\0&b&a\end{pmatrix}.$$
La base n'est pas propre, mais elle sépare la droite fixe du plan $G$. Il ne reste qu'un bloc d'ordre $2$ à élever à la puissance $k$.

### Q7
> [!INDICATION]
> Dans le bloc inférieur droit, calculer le carré et repérer le seul coefficient dont l'évolution ne se lit pas sur la diagonale.

> [!INDICATION]
> Donner un nom à ce coefficient au rang $k$, puis le calculer au rang $k+1$ par une multiplication à droite.

#### Solution

**I.3 (b).** La première colonne reste celle d'un vecteur fixe. Considérons le bloc d'ordre $2$. S'il a au rang $k$ pour termes diagonaux $a^k$ et pour terme sous-diagonal $h_k$, le passage au rang suivant est
$$\begin{pmatrix}a^k&0\\h_k&a^k\end{pmatrix}
\begin{pmatrix}a&0\\b&a\end{pmatrix}
=\begin{pmatrix}a^{k+1}&0\\a h_k+b a^k&a^{k+1}\end{pmatrix}.$$
Au rang $1$, $h_1=b$. La formule $h_k=kb a^{k-1}$ est donc vraie au rang initial. Si elle est vraie au rang $k$, on trouve
$$\begin{aligned}
h_{k+1}&=a(kb a^{k-1})+b a^k\\
&=(k+1)b a^k,
\end{aligned}$$
ce qui établit l'hérédité. Finalement, pour tout $k\ge1$,
$$(M')^k=\begin{pmatrix}1&0&0\\0&a^k&0\\0&kb a^{k-1}&a^k\end{pmatrix}.$$

### Q8
> [!INDICATION]
> Partir d'un triplet de coordonnées dans $\mathcal B'$ : quel vecteur représente-t-il dans la base canonique ? Résoudre ensuite la transformation en sens inverse.

#### Solution

**I.3 (c).** Le vecteur de coordonnées $(r,s,t)$ dans $\mathcal B'$ est $rv_1+s e_2+t e_3$. Ses coordonnées canoniques sont $(r,r+s,r+t)$. La matrice qui effectue cette opération est la matrice de passage dont les colonnes représentent la nouvelle base dans l'ancienne :
$$C=\begin{pmatrix}1&0&0\\1&1&0\\1&0&1\end{pmatrix}.$$
Pour la transformation inverse, le triplet canonique $(x,y,z)$ donne $r=x$, puis $s=y-x$ et $t=z-x$. Par conséquent,
$$C^{-1}=\begin{pmatrix}1&0&0\\-1&1&0\\-1&0&1\end{pmatrix}.$$

> [!METHODE]
> Écrire $[v]_{\mathcal B}=C[v]_{\mathcal B'}$ fixe la convention de passage sans ambiguïté. Elle indique aussi lequel de $C$ ou $C^{-1}$ doit agir en premier dans un produit.

### Q9
> [!INDICATION]
> Décomposer un vecteur dans $\mathcal B'$, appliquer la puissance calculée, puis revenir aux coordonnées canoniques.

> [!INDICATION]
> Pour le terme qui contient un facteur $k$, comparer deux termes consécutifs à partir d'un rang suffisamment grand.

#### Solution

**I.3 (d).** Avec $h_k=kb a^{k-1}$, l'image de $(x,y,z)$ par $f^k$ est, sous forme de combinaison des vecteurs de $\mathcal B'$,
$$xv_1+a^k(y-x)e_2+\bigl(h_k(y-x)+a^k(z-x)\bigr)e_3.$$
En particulier, sa troisième coordonnée **canonique** comprend aussi la contribution $x$ de $xv_1$. En regroupant les coefficients de $x,y,z$, on obtient le produit $C(M')^k C^{-1}$ :
$$M^k=\begin{pmatrix}
1&0&0\\
1-a^k&a^k&0\\
1-h_k-a^k&h_k&a^k
\end{pmatrix}.$$

Il est immédiat que $a^k\to0$, mais il faut aussi traiter $h_k$. Le quotient $h_{k+1}/h_k$ tend vers $a$. Choisissons $\rho$ tel que $a<\rho<1$. À partir d'un rang $N$, chaque terme est au plus $\rho$ fois le précédent ; ainsi $0<h_k\le h_N\rho^{k-N}$ pour $k\ge N$. Donc $h_k\to0$. La limite des matrices est
$$\lim_{k\to\infty}M^k=\begin{pmatrix}1&0&0\\1&0&0\\1&0&0\end{pmatrix}.$$
**C'est bien $P$** : la composante fixe du vecteur persiste, les deux composantes dans $G$ disparaissent.

## Partie II : un second exemple

La matrice a une diagonale nulle et tous ses autres coefficients valent $1/(n-1)$. Pour éviter de travailler avec $n$ équations séparées, on cherchera une expression commune aux $n$ coordonnées de $f(x)$.

### Q10
> [!INDICATION]
> Introduire la somme de toutes les coordonnées de $x$. Comment en déduire la somme de toutes les coordonnées sauf la $i$-ième ?

#### Solution

**II.1 (a).** Notons $s(x)=\sum_{j=1}^n x_j$. Puisque la diagonale est nulle, la ligne $i$ prend en compte toutes les coordonnées sauf $x_i$ :
$$(f(x))_i=\frac{s(x)-x_i}{n-1}.$$
Pour que cette quantité soit égale à $x_i$, il faut et il suffit que $n x_i=s(x)$. Le membre de droite ne dépend pas de $i$, donc toutes les coordonnées doivent être égales. Réciproquement, si toutes valent $c$, chaque ligne calcule à nouveau $c$. On obtient **$F=\mathbb R v_1$, de base $(v_1)$.**

Pour la suite, retenons la forme vectorielle de ce calcul :
$$T(x)=\frac{s(x)v_1-nx}{n-1}.$$

### Q11
> [!INDICATION]
> Calculer la somme des coordonnées d'une image par $T$, puis examiner l'action de $T$ sur une différence de deux vecteurs canoniques.

> [!INDICATION]
> Dans une combinaison des différences proposées, quelle coordonnée permet de lire directement le coefficient de $e_1-e_j$ ?

#### Solution

**II.1 (b).** Comme $s(v_1)=n$, la somme des coordonnées de $s(x)v_1-nx$ vaut zéro. Ainsi, $G$ est contenu dans l'hyperplan $H$ des vecteurs de somme nulle.

Posons $u_j=e_1-e_j$ pour $j$ allant de $2$ à $n$. Sa somme de coordonnées est nulle, donc
$$T(u_j)=-\frac{n}{n-1}u_j.$$
Cela donne bien une preuve d'appartenance à **l'image** : un antécédent de $u_j$ est $-(n-1)u_j/n$.

Si $\sum_{j=2}^n c_j u_j=0$, sa coordonnée d'indice $j\ge2$ vaut $-c_j$. Tous les coefficients sont donc nuls. Enfin, si $x\in H$, la combinaison $-\sum_{j=2}^n x_j u_j$ a les mêmes coordonnées que $x$ des indices $2$ à $n$, et sa première coordonnée est $-\sum_{j=2}^n x_j=x_1$. La famille engendre donc $H$. On a bien
$$\boxed{G=H=\operatorname{Vect}(e_1-e_2,\ldots,e_1-e_n)}$$
et la famille indiquée est libre, donc c'est une base.

### Q12
> [!INDICATION]
> Chercher un scalaire $c$ tel que le reste $x-cv_1$ ait une somme de coordonnées nulle.

#### Solution

**II.1 (c).** La somme des coordonnées du reste est $s(x)-nc$. Elle s'annule pour une seule valeur, $c=s(x)/n$. Notons $\bar x$ cette moyenne. La décomposition cherchée est
$$x=\bar x v_1+(x-\bar x v_1).$$
Le premier terme est dans $F$, le second dans $G$ d'après la question précédente. L'unicité de $c$ entraîne celle du reste. **Les deux espaces sont donc supplémentaires dans $\mathbb R^n$.**

> [!METHODE]
> Une équation caractérisant la direction de projection donne souvent le coefficient projeté : imposer que le reste satisfasse cette équation. Ici, c'est la somme nulle ; dans la partie I, c'était la première coordonnée nulle.

### Q13
> [!INDICATION]
> La décomposition de II.1 (c) donne le projecteur sur tout vecteur. On peut aussi comparer ses valeurs sur les vecteurs canoniques à l'aide de leurs différences.

#### Solution

**II.1 (d).** Un projecteur conserve le premier terme de la décomposition correspondante, donc
$$p(x)=\frac{s(x)}n v_1.$$
Pour $v_1$ lui-même, la moyenne vaut $1$, d'où $p(v_1)=v_1$. Pour chaque $e_j$, la somme vaut $1$ : chaque colonne de $P$ représente donc le même vecteur $v_1/n$. En notant $J$ la matrice entièrement constituée de $1$,
$$\boxed{P=\frac1n J}.$$

On peut contrôler cette réponse sans utiliser la moyenne : les différences $e_1-e_j$ sont annulées, donc les $p(e_j)$ sont égaux. Leur somme étant $p(v_1)=v_1$, chacun doit valoir $v_1/n$.

### Q14
> [!INDICATION]
> Sur une décomposition $x=u+w$ adaptée aux deux espaces, repérer le terme que conserve chacun des deux projecteurs. Appliquer ensuite le second projecteur au résultat du premier.

#### Solution

**II.1 (e).** Écrivons $u\in F$ et $w\in G$. Pour $x=u+w$, on a $p(x)=u$ et $q(x)=w$, de sorte que $(p+q)(x)=x$. Ensuite $p(w)=0$, puisque $w$ est dans sa direction de projection. De même, $q(u)=0$. On a donc
$$\begin{aligned}
p+q&=\mathrm{Id},\\
p\circ q&=0,\\
q\circ p&=0.
\end{aligned}$$
Au niveau des matrices, $Q=I_n-P$. En particulier, l'expression complète de ses coefficients est
$$Q_{ij}=\begin{cases}
(n-1)/n&\text{si }i=j,\\
-1/n&\text{si }i\ne j.
\end{cases}$$

### Q15
> [!INDICATION]
> Revenir à la formule de $f(x)$ plutôt qu'à celle de $T(x)$. La simplifier successivement pour un vecteur constant et pour un vecteur de somme nulle.

#### Solution

**II.2.** Les vecteurs de $F$ sont fixes. Sur $G=H$, la somme $s(x)$ est nulle et la formule de II.1 (a) se réduit à
$$f(x)=-\frac1{n-1}x.$$
La droite $F$ et l'hyperplan $G$ portent donc deux actions scalaires distinctes. En réunissant leurs bases, on obtient la base propre
$$(v_1,e_1-e_2,\ldots,e_1-e_n).$$
Elle remplit l'espace entier ; dans cette base, la diagonale ne prend que les valeurs $1$ et $-1/(n-1)$. Les sous-espaces propres correspondants sont exactement $F$ et $G$. **L'endomorphisme est diagonalisable.**

> [!PIEGE]
> La valeur propre lue sur l'hyperplan pour $T$ en II.1 (b) n'est pas celle de $f$. Passer de $T$ à $f=T+\mathrm{Id}$ ajoute $1$ à la valeur propre.

### Q16
> [!INDICATION]
> Sur chacun des deux sous-espaces, un seul des projecteurs agit comme l'identité. Chercher les coefficients de la combinaison linéaire en testant séparément ces deux actions.

> [!INDICATION]
> Dans le produit de deux telles combinaisons, utiliser l'idempotence et la nullité des produits croisés. Pour l'inverse, chercher quel scalaire rétablit chaque composante.

#### Solution

**II.3.** Écrivons $\alpha=-1/(n-1)$. Dans $x=p(x)+q(x)$, la première composante est fixée par $f$ et la seconde est multipliée par $\alpha$. Donc
$$M=P+\alpha Q.$$
Comme $P^2=P$, $Q^2=Q$ et que les deux produits croisés sont nuls, la multiplication par $M$ transforme $P+\alpha^k Q$ en $P+\alpha^{k+1}Q$. Le rang initial étant établi, on en déduit
$$\boxed{M^k=P+\alpha^k Q}.$$
Le nombre $|\alpha|$ est strictement inférieur à $1$ sous l'hypothèse sur $n$. La limite est donc $P$. Plus précisément, $f^k(x)-\bar x v_1$ vaut $\alpha^k(x-\bar x v_1)$ : l'écart à la moyenne change de signe et décroît en module à chaque étape s'il n'est pas nul.

Pour inverser $M$, il suffit de laisser la composante dans $F$ inchangée et de multiplier celle dans $G$ par $\alpha^{-1}$. Le produit avec $M$ redonne en effet $P+Q$, soit $I_n$. Ainsi,
$$\boxed{M^{-1}=P-(n-1)Q}.$$

## Partie III : étude du cas général

On travaille désormais avec des vecteurs complexes ; les coefficients stochastiques, eux, restent réels positifs ou nuls. La norme du maximum est adaptée à une action par lignes : elle permet de majorer toutes les coordonnées avec la même borne.

### Q17
> [!INDICATION]
> Dans un produit matrice-colonne, quel calcul effectue chaque ligne lorsque la colonne ne contient que des $1$ ?

#### Solution

**III.1 (a).** La coordonnée $i$ de $MV_1$ est le produit de la ligne $i$ par la colonne de $1$, soit
$$(MV_1)_i=\sum_{j=1}^n m_{ij}.$$
La colonne obtenue est donc $V_1$ si et seulement si toutes les lignes ont pour somme $1$. La condition de signe étant acquise par hypothèse, cela prouve **l'équivalence entre stochasticité et $MV_1=V_1$.**

> [!PIEGE]
> L'équation portant sur $V_1$ ne contrôle pas les signes. Elle contrôle les sommes des **lignes**, non celles des colonnes.

### Q18
> [!INDICATION]
> Vérifier séparément les deux conditions : le signe d'un coefficient du produit et l'action du produit sur $V_1$.

#### Solution

**III.1 (b).** Le coefficient d'indice $(i,j)$ de $AB$ est une somme de produits de coefficients réels positifs ou nuls ; il est donc lui-même réel positif ou nul. Par associativité,
$$\begin{aligned}
(AB)V_1&=A(BV_1)\\
&=AV_1\\
&=V_1.
\end{aligned}$$
On peut maintenant appliquer III.1 (a) : $AB$ est stochastique. Pour les puissances de $A$, le rang $1$ est donné et le produit de $A^k$ par $A$ assure l'hérédité. Le même raisonnement s'applique à $B$. **Toutes leurs puissances d'exposant entier strictement positif sont dans $S_n$.**

### Q19
> [!INDICATION]
> Distinguer la base du noyau des vecteurs utilisés pour la compléter. Quels vecteurs peuvent être écartés lorsqu'on calcule l'image d'une combinaison linéaire ?

> [!INDICATION]
> Pour prouver la liberté d'une famille d'images, traduire une relation nulle entre ces images par une appartenance au noyau.

#### Solution

**III.2.** Posons $d=\dim\ker u$. On prend $(e_1,\ldots,e_d)$ pour base du noyau et on ajoute $e_{d+1},\ldots,e_n$ pour obtenir une base de $E$. Cette distinction des indices est indispensable : la famille de **toutes** les images ne saurait être libre, puisque $u(e_1)=0$.

- **Génération.** Pour $x=\sum_{j=1}^n x_j e_j$, les $d$ premiers termes sont envoyés sur zéro. Ainsi $u(x)=\sum_{j=d+1}^n x_j u(e_j)$. Toute image est engendrée par les images des vecteurs ajoutés.
- **Liberté.** Supposons $\sum_{j=d+1}^n c_j u(e_j)=0$. Alors $w=\sum_{j=d+1}^n c_j e_j$ est dans le noyau, donc s'exprime avec les $d$ premiers vecteurs. L'unicité des coordonnées de $w$ dans la base entière force tous les $c_j$ à être nuls.

La base de l'image est donc $(u(e_{d+1}),\ldots,u(e_n))$. Si $u=0$, aucun vecteur n'a été ajouté et c'est la base vide de l'espace nul. Dans tous les cas, on compte $n-d$ vecteurs, ce qui donne le **théorème du rang** :
$$\boxed{\dim\ker u+\dim\operatorname{Im}u=n}.$$

### Q20
> [!INDICATION]
> Commencer par une seule coordonnée de $f(x)$. Appliquer l'inégalité triangulaire avant de majorer chaque $|x_j|$ par la même quantité.

#### Solution

**III.3 (a).** La notation $|x|$ désigne ici le nombre $\max_j |x_j|$. Pour une ligne fixée, on peut sortir $m_{ij}$ du module sans changer son signe, car il est réel positif ou nul. D'où
$$\begin{aligned}
|(f(x))_i|&=\left|\sum_{j=1}^n m_{ij}x_j\right|\\
&\le\sum_{j=1}^n m_{ij}|x_j|\\
&\le\left(\sum_{j=1}^n m_{ij}\right)|x|\\
&=|x|.
\end{aligned}$$
La borne ne dépend pas de $i$ ; le maximum des membres de gauche la vérifie donc aussi :
$$\boxed{|f(x)|\le |x|}.$$

### Q21
> [!INDICATION]
> Appliquer la majoration à un vecteur propre non nul. Pour la deuxième demande, reprendre la caractérisation obtenue avec la colonne $V_1$.

#### Solution

**III.3 (b).** Si $f(v)=\lambda v$ avec $v\ne0$, alors $|f(v)|=|\lambda|\,|v|$. Par III.3 (a), cette quantité est au plus $|v|$. Or $|v|>0$, ce qui permet de diviser :
$$\boxed{|\lambda|\le1}.$$
D'autre part, $MV_1=V_1$ exprime exactement $f(v_1)=v_1$. Le vecteur $v_1$ n'est pas nul, si bien que **$1$ est valeur propre**. L'inégalité de III.3 (a) n'est donc pas une inégalité stricte sur tous les vecteurs non nuls.

### Q22
> [!INDICATION]
> L'appartenance à l'image fournit un antécédent ; l'appartenance au noyau donne une propriété du vecteur $y$ lui-même. Utiliser ces deux informations pour itérer $f$.

> [!INDICATION]
> Comparer le déplacement de $x$ après $k$ applications de $f$ à la borne obtenue en itérant III.3 (a).

#### Solution

**III.4 (a).** Prenons $y$ dans l'intersection $G\cap F$. Comme $y\in G$, il existe $x$ tel que $f(x)=x+y$. Comme $y\in F$, on sait aussi que $f(y)=y$. À la première itération, on ajoute donc $y$ ; aux itérations suivantes, ce terme n'est pas modifié. Précisément, si $f^k(x)=x+ky$, alors
$$\begin{aligned}
f^{k+1}(x)&=f(x)+k f(y)\\
&=x+(k+1)y.
\end{aligned}$$
L'initialisation étant l'égalité $f(x)=x+y$, on a bien $f^k(x)=x+ky$ pour tout $k\ge1$.

D'autre part, III.3 (a) empêche la norme des itérés d'augmenter. On en tire
$$\begin{aligned}
k|y|&=|f^k(x)-x|\\
&\le |f^k(x)|+|x|\\
&\le 2|x|.
\end{aligned}$$
Le vecteur $x$ a été choisi une fois pour toutes et ne dépend pas de $k$. En divisant par $k$ et en faisant tendre $k$ vers l'infini, on obtient $|y|=0$, donc **$y=0$.**

> [!METHODE]
> Une translation répétée d'un même vecteur non nul produit un déplacement non borné. C'est la contradiction entre ce déplacement et la borne sur les itérés qui élimine l'intersection, sans faire appel à une base propre.

### Q23
> [!INDICATION]
> Le calcul des dimensions et la nullité de l'intersection jouent deux rôles distincts. Lesquels faut-il combiner pour obtenir des supplémentaires ?

#### Solution

**III.4 (b).** La question précédente donne $F\cap G=\{0\}$ : la somme est directe. Le théorème du rang, appliqué cette fois à $u=f-\mathrm{Id}$, donne la somme des dimensions :
$$\dim F+\dim G=n.$$
La somme directe est donc un sous-espace de $\mathbb C^n$ de dimension $n$, nécessairement égal à l'espace entier :
$$\boxed{\mathbb C^n=\ker(f-\mathrm{Id})\oplus\operatorname{Im}(f-\mathrm{Id})}.$$

> [!PIEGE]
> Le théorème du rang seul ne dit pas que le noyau et l'image sont supplémentaires. Il n'exclut pas qu'une partie de leurs dimensions soit comptée deux fois dans la somme des dimensions.

### Q24
> [!INDICATION]
> Pour la stabilité, partir d'un vecteur écrit comme une image par $T$ et chercher un antécédent de son image par $f$.

> [!INDICATION]
> Pour un vecteur propre, calculer l'effet de $T$, puis se demander si le facteur obtenu est inversible.

#### Solution

**III.4 (c).** Si $x=T(z)$, sa nouvelle image vaut
$$\begin{aligned}
f(x)&=f^2(z)-f(z)\\
&=T(f(z)).
\end{aligned}$$
On a exhibé un antécédent par $T$, donc $f(x)\in G$. Cela prouve **la stabilité de $G$**.

Pour $v\in E_\lambda$, l'égalité $T(v)=(\lambda-1)v$ permet, lorsque $\lambda\ne1$, d'écrire
$$v=T\left(\frac{1}{\lambda-1}v\right).$$
Ainsi **$E_\lambda\subset G$**. Jusqu'ici aucune décomposition en base propre n'a été nécessaire.

### Q25
> [!INDICATION]
> Introduire maintenant l'hypothèse de diagonalisabilité : décomposer un antécédent en composantes propres et regarder lesquelles contribuent à son image par $T$.

#### Solution

**III.5 (a).** Désormais $f$ est diagonalisable : tout $z$ admet une décomposition unique $z=\sum_\lambda z_\lambda$ suivant les sous-espaces propres. Appliquons $T$ :
$$T(z)=\sum_{\lambda\ne1}(\lambda-1)z_\lambda.$$
Le terme pour $1$ a disparu, et chaque terme restant est toujours dans son sous-espace propre. Cela montre que $G$ est contenu dans la somme des sous-espaces propres pour $\lambda\ne1$.

L'inclusion opposée vient de III.4 (c), puisque $G$ contient chacun de ces espaces. La somme est directe, les valeurs propres étant distinctes dans l'indexation de la somme. Ainsi,
$$\boxed{\operatorname{Im}(f-\mathrm{Id})=\bigoplus_{\lambda\ne1}E_\lambda}.$$

### Q26
> [!INDICATION]
> Écrire la relation de changement de base pour les puissances, dans les deux sens. En revenant aux coefficients, quelle opération sur des suites convergentes faut-il justifier ?

#### Solution

**III.5 (b).** Soit $S$ la matrice formée des vecteurs de la base propre écrits dans $\mathcal B$. Dans la base propre, la matrice $D$ est diagonale, de coefficients $\lambda_1,\ldots,\lambda_n$ ; les $p$ premiers valent $1$ car les $p$ premiers vecteurs forment une base de $F$.

De $M=SDS^{-1}$ on tire $M^k=SD^kS^{-1}$, les facteurs intermédiaires $S^{-1}S$ se simplifiant. Si $D^k$ converge, alors $M^k$ converge : chaque coefficient de $M^k$ est une somme finie de termes de la forme
$$S_{i\ell}\lambda_\ell^k(S^{-1})_{\ell j},$$
où seuls les facteurs $\lambda_\ell^k$ dépendent de $k$. Réciproquement, si $M^k$ converge, la formule $D^k=S^{-1}M^kS$ montre que chaque coefficient de $D^k$ est une combinaison linéaire fixe de suites convergentes. **Les deux convergences sont équivalentes.**

### Q27
> [!INDICATION]
> La question est devenue scalaire. Séparer les valeurs propres selon qu'elles sont à l'intérieur du disque unité ou sur son bord.

> [!INDICATION]
> Sur le bord, supposer que la suite des puissances possède une limite. Comparer son module et la limite de la suite décalée d'un rang.

#### Solution

**III.5 (c).** Comme $D^k$ est diagonale, il suffit de tester les suites $(\lambda_j^k)$. D'après III.3 (b), aucun module ne dépasse $1$.

- Si $|\lambda_j|<1$, les modules $|\lambda_j|^k$ tendent vers $0$, donc $\lambda_j^k\to0$.
- Si $\lambda_j=1$, toutes ses puissances valent $1$.
- Si $|\lambda_j|=1$ et que $\lambda_j^k$ converge vers $L$, alors $|L|=1$. D'une part, enlever le premier terme de la suite ne change pas sa limite. D'autre part, $\lambda_j^{k+1}=\lambda_j\lambda_j^k$ tend vers $\lambda_j L$. Il en résulte $(\lambda_j-1)L=0$. Le facteur $L$ ne pouvant être nul, $\lambda_j=1$.

Ainsi, toute valeur propre du cercle unité autre que $1$ empêche la convergence. S'il n'y en a aucune, toutes les suites diagonales convergent et III.5 (b) donne la convergence de $M^k$. D'où le critère, **pour $f$ diagonalisable** :
$$\boxed{(M^k)\text{ converge }\ \Longleftrightarrow\
1\text{ est la seule valeur propre de module }1}.$$

> [!PIEGE]
> « Seule valeur propre de module $1$ » ne veut pas dire « valeur propre simple ». La valeur $1$ peut apparaître plusieurs fois sur la diagonale de $D$ : chacune des puissances correspondantes est constante.

### Q28
> [!INDICATION]
> Décrire l'effet de la limite sur chaque vecteur propre, puis regrouper ces vecteurs en deux sous-espaces à l'aide de III.5 (a).

> [!INDICATION]
> Reprendre le diagnostic de I.2 et la limite obtenue en I.3 (d). Quelle hypothèse utilisée dans la partie III faisait défaut dans cet exemple ?

#### Solution

**III.5 (d).** Supposons le critère satisfait. Sur les $p$ premiers vecteurs de la base propre, toutes les puissances agissent comme l'identité. Sur les autres, le facteur $\lambda_j^k$ tend vers $0$. La limite dans cette base est donc
$$\Delta=\operatorname{diag}(\underbrace{1,\ldots,1}_{p},\underbrace{0,\ldots,0}_{n-p}).$$
Le retour à la base canonique donne $\lim_{k\to\infty}M^k=S\Delta S^{-1}$. L'endomorphisme correspondant est l'identité sur $F$ et il est nul sur la somme des autres sous-espaces propres. Or cette somme est précisément $G$. Ces deux actions caractérisent **le projecteur sur $\ker(f-\mathrm{Id})$ de direction $\operatorname{Im}(f-\mathrm{Id})$.**

Dans la partie I, le calcul explicite aboutissait déjà à ce projecteur alors que la matrice n'était pas diagonalisable. **La diagonalisabilité est donc un moyen de démonstration ici, et non une condition nécessaire pour que les puissances convergent.**

**Complément.** On peut même identifier la limite sans base propre, *si l'on sait déjà qu'elle existe*. Sur $F$, chaque $f^k$ est l'identité. Sur un vecteur $z=T(w)$ de $G$, on a
$$f^k(z)=f^{k+1}(w)-f^k(w).$$
Si $M^k$ converge, les deux termes de droite ont la même limite, donc $f^k(z)\to0$. La somme directe de III.4 (b) impose alors le même projecteur. Cet argument identifie une limite ; il ne prouve pas son existence.

## Bilan

Trois raisonnements sont à savoir reprendre sans aide :

1. **Déterminer un projecteur par son noyau et son image.** Retrancher à $x$ un vecteur de l'espace fixe de façon que le reste soit dans la direction imposée. C'est ce qui distingue la conservation de la première coordonnée, en partie I, de la conservation de la moyenne, en partie II.
2. **Calculer des puissances sans multiplier de grandes matrices.** Chercher une base adaptée, même non propre. Si l'action est scalaire sur deux supplémentaires, passer directement aux projecteurs complémentaires : seules les puissances des deux scalaires interviennent.
3. **Distinguer borne, convergence et identification de la limite.** La borne en norme du maximum exclut un déplacement $ky$ non borné ; elle ne fait pas converger une suite de puissances. Dans le cas diagonalisable, le test des $\lambda^k$ donne la convergence. La décomposition en espace fixe et image de $f-\mathrm{Id}$ donne ensuite le sens de la limite.
