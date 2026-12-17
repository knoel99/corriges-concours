# Centrale-Supélec TSI — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve comporte **42 questions en quatre heures**, calculatrices autorisées. Son objet est mécanique, mais les raisonnements relèvent de l’algèbre linéaire et de la géométrie euclidienne. Le lien à garder en tête est la distance à un axe : elle se calcule par une projection, entre dans la définition du moment d’inertie, puis dans le calcul de l’énergie.

- **I, Q1–Q18.** Étudier le produit vectoriel par un vecteur fixé, puis son carré. La fin de la partie applique la projection orthogonale à un problème de minimum sur un cylindre.
- **II, Q19–Q27.** Passer d’une condition géométrique de stabilité à une condition algébrique sur les vecteurs propres. Distinguer ce qui vaut pour tout endomorphisme de ce qui exige une isométrie.
- **III, Q28–Q33.** Calculer un exemple de solide discret, puis reconnaître dans un moment d’inertie une expression faisant intervenir une matrice symétrique.
- **IV, Q34–Q39.** Utiliser les symétries de répartition des masses pour trouver des directions propres sans résoudre d’équation caractéristique.
- **V, Q40–Q42.** Traduire la rotation en vitesse instantanée ; chercher ensuite un maximum dans une base orthonormée adaptée.

**Gestion du temps.** Un découpage possible est de consacrer 70 minutes à I, 40 à II, 45 à III, 45 à IV et 25 à V, en gardant 15 minutes de relecture. Les questions de paramétrisation Q15–Q18, l’argument du degré impair Q19–Q21 et le barycentre Q29 sont abordables indépendamment des passages plus techniques. Pour Q41–Q42, la formule demandée en Q40 suffit pour reprendre le raisonnement.

On note les vecteurs libres sans flèche et on travaille sur le corps des réels.

## Partie I — Préliminaires

On fixe $u\ne0$ et on pose $r=\|u\|$. La droite $\Delta_0$ est dirigée par $u$, le plan $\mathcal P_0$ lui est orthogonal. Dans les premières questions, distinguer la **direction** de $u$, qui détermine le plan, de sa **norme**, qui intervient dans les matrices.

### I.A — Endomorphisme associé à un produit vectoriel

### Q1
> [!INDICATION]
> Quelle propriété du produit vectoriel reste-t-il lorsqu’on fixe son premier argument ? Pour montrer que l’application n’est pas nulle, une seule image bien choisie suffit.

#### Solution

Pour $x,y\in\mathbb R^3$ et $a,b\in\mathbb R$, la bilinéarité donne

$$u\wedge(ax+by)=a(u\wedge x)+b(u\wedge y).$$

L’application est donc linéaire ; ses valeurs sont des vecteurs du même espace, c’est un endomorphisme. Choisissons $x$ unitaire et perpendiculaire à $u$. Alors $\|u\wedge x\|=r>0$. **L’endomorphisme n’est pas nul**, même s’il annule certains vecteurs.

### Q2
> [!INDICATION]
> Commencer par le critère d’annulation d’un produit vectoriel. Pour l’image, chercher d’abord une inclusion.

> [!INDICATION]
> Une fois le noyau connu, comment vérifier qu’il ne manque aucune dimension dans l’image ?

#### Solution

Puisque $u\ne0$, le produit $u\wedge x$ s’annule exactement pour les multiples de $u$, vecteur nul compris. D’où $\ker g_u=\Delta_0$.

Quel que soit $x$, son image est orthogonale au premier facteur $u$ ; elle appartient donc à $\mathcal P_0$. Le théorème du rang donne

$$\dim(\operatorname{Im}g_u)=3-\dim(\ker g_u)=2.$$

L’image est incluse dans un plan et a la dimension d’un plan : **$\operatorname{Im}g_u=\mathcal P_0$**.

> [!METHODE]
> Pour déterminer une image, une inclusion géométrique et un calcul de rang évitent souvent de construire un antécédent pour chaque vecteur.

### Q3
> [!INDICATION]
> Prendre un produit scalaire qui annule automatiquement le membre contenant le produit vectoriel.

#### Solution

Multiplions scalairement l’équation par $x$. Le vecteur $u\wedge x$ est orthogonal à $x$, alors que le produit scalaire de $\lambda x$ avec $x$ vaut $\lambda\|x\|^2$. L’égalité impose $\lambda\|x\|^2=0$. Comme $\lambda$ est non nul, $x=0$. Ce vecteur vérifie bien l’équation. **L’ensemble des solutions est $\{0\}$.**

### Q4
> [!INDICATION]
> Pour passer d’une solution d’équation à un vecteur propre, quelle condition faut-il ajouter ? Comparer ensuite la dimension disponible à celle de l’espace.

#### Solution

Un vecteur propre doit être non nul. Q3 exclut donc tous les réels non nuls comme valeurs propres. En revanche, $g_u(u)=0$ avec $u\ne0$ : **$0$ est valeur propre**, et Q2 donne $E_0(g_u)=\mathbb Ru$.

Pour diagonaliser $g_u$, il faudrait trois vecteurs propres indépendants. Tous ceux dont on dispose sont sur une même droite. **La diagonalisation réelle est impossible.**

### Q5
> [!INDICATION]
> Former les colonnes en appliquant $g_u$ successivement aux trois vecteurs de la base canonique directe.

#### Solution

En écrivant $u=(\alpha,\beta,\gamma)$ et en utilisant $\mathbf i\wedge\mathbf j=\mathbf k$ et ses permutations circulaires, on trouve

$$\begin{aligned}
g_u(\mathbf i)&=(0,\gamma,-\beta),\\
g_u(\mathbf j)&=(-\gamma,0,\alpha),\\
g_u(\mathbf k)&=(\beta,-\alpha,0).
\end{aligned}$$

En plaçant ces triplets **en colonnes**, on obtient

$$G_u=\begin{pmatrix}
0&-\gamma&\beta\\
\gamma&0&-\alpha\\
-\beta&\alpha&0
\end{pmatrix}.$$

Un contrôle de signe consiste à prendre $u=\mathbf k$ : la première colonne doit alors représenter $\mathbf j$.

### Q6
> [!INDICATION]
> La définition de la stabilité porte sur les images des vecteurs du plan. Comparer avec le renseignement plus général déjà obtenu en Q2.

#### Solution

Pour $x\in\mathcal P_0$, on a $g_u(x)\in\operatorname{Im}g_u$. Or cette image est $\mathcal P_0$ par Q2. On a bien **$g_u(\mathcal P_0)\subset\mathcal P_0$**. La stabilité autorise ainsi à considérer la restriction comme un endomorphisme du plan.

### Q7
> [!INDICATION]
> Orienter le plan à l’aide d’une normale **unitaire** de même sens que $u$.

> [!INDICATION]
> Partir d’un vecteur unitaire du plan, compléter en une base directe, puis regarder où l’application normalisée envoie chacun des deux vecteurs.

#### Solution

Posons $w=u/r$ et choisissons $e_1$ unitaire dans $\mathcal P_0$. Le vecteur $e_2=w\wedge e_1$ est unitaire, perpendiculaire à $e_1$ et à $w$. Ainsi $(e_1,e_2,w)$ est orthonormée directe. Cette normalisation permet de traiter tout $u\ne0$, et pas seulement le cas $r=1$.

L’application étudiée est $T:x\mapsto w\wedge x$ sur le plan. Dans la base choisie,

$$\begin{aligned}
T(e_1)&=e_2,\\
T(e_2)&=-e_1.
\end{aligned}$$

Les images forment encore une base orthonormée, donc $T$ est une isométrie. Elle envoie le premier vecteur sur le second dans le sens positif et le second sur l’opposé du premier. **C’est la rotation d’angle $+\pi/2$ autour de l’origine du plan orienté par $w$.**

> [!PIEGE]
> Dans l’espace entier, l’application annule $u$ : elle n’y est pas une isométrie. C’est sur le plan stable, et après division par $r$, que l’on obtient une rotation.

### Q8
> [!INDICATION]
> Décomposer l’espace suivant la normale et son orthogonal. Pour la matrice, revenir de l’application normalisée à $g_u$.

#### Solution

Si un vecteur appartient à $\Delta_0$ et à $\Delta_0^\perp$, il est orthogonal à lui-même et donc nul. La somme des dimensions vaut $1+2=3$. On a ainsi la **somme directe orthogonale** $\mathbb R^3=\mathcal P_0\oplus\Delta_0$.

Sur le plan, Q7 donne $g_u(e_1)=r e_2$ et $g_u(e_2)=-r e_1$. Sur la droite, l’image de $u$ est nulle. Dans la base demandée,

$$\operatorname{Mat}_{(e_1,e_2,u)}(g_u)=
\begin{pmatrix}
0&-r&0\\
r&0&0\\
0&0&0
\end{pmatrix}.$$

La troisième colonne est nulle que l’on choisisse $u$ ou $w$ comme troisième vecteur ; la base demandée a donc un sens même si $u$ n’est pas unitaire.

### I.B — Cas particulier d’opérateur d’inertie pour un solide ponctuel

### Q9
> [!INDICATION]
> Relire Q5 en comparant $G_u$ à sa transposée. Quel théorème s’applique à une matrice réelle symétrique ?

#### Solution

On lit $G_u^{\mathsf T}=-G_u$. Il en résulte que

$$F_u=G_u^{\mathsf T}G_u.$$

Une matrice de la forme $A^{\mathsf T}A$ est symétrique, et ici ses coefficients sont réels. D’après le **théorème spectral**, elle est diagonalisable en base orthonormée. Comme la base canonique est orthonormée, cela fournit une **base orthonormée de vecteurs propres de $f_u$** pour le produit scalaire de l’énoncé. Il n’est pas nécessaire de calculer les neuf coefficients de $F_u$.

### Q10
> [!INDICATION]
> On peut appliquer la formule du double produit vectoriel. Autre voie : déterminer l’effet de deux applications successives de $g_u$ sur chaque composante de Q8.

#### Solution

Écrivons $x=p+d$ avec $p\in\mathcal P_0$ et $d\in\Delta_0$. Sur le plan, $g_u$ multiplie par $r$ et fait un quart de tour : deux applications donnent $g_u^2(p)=-r^2p$. Sur la droite, $g_u(d)=0$. Puisque $f_u=-g_u^2$, il vient $f_u(x)=r^2p$.

Pour expliciter $p$, écrivons $d=t u$. L’orthogonalité de $x-tu$ à $u$ impose $t=\langle u,x\rangle/r^2$. En substituant dans $p=x-tu$, on obtient

$$\boxed{f_u(x)=\|u\|^2x-\langle u,x\rangle u}$$

On retrouve directement cette expression en développant $u\wedge(x\wedge u)$ ; l’ordre des trois facteurs explique le signe.

### Q11
> [!INDICATION]
> Dans la formule de Q10, mettre $\|u\|^2$ en facteur. Identifier la composante retranchée à $x$.

#### Solution

La projection de $x$ sur la droite dirigée par $u$ est $\langle u,x\rangle u/r^2$. La différence entre $x$ et cette projection est orthogonale à la droite ; c’est sa projection sur le plan complémentaire :

$$P_{\mathcal P_0}(x)=x-\frac{\langle u,x\rangle}{r^2}u.$$

Q10 se traduit donc par **$f_u=r^2P_{\mathcal P_0}$**.

### Q12
> [!INDICATION]
> Que fait un projecteur sur son image ? Sur le sous-espace suivant lequel on projette ?

#### Solution

Pour $x=p+d$ comme en Q10, l’image par $f_u$ est $r^2p$. L’équation propre devient $r^2p=\lambda p+\lambda d$. L’unicité de la décomposition donne séparément $(r^2-\lambda)p=0$ et $\lambda d=0$.

Comme $r^2>0$, les seules possibilités avec $x\ne0$ sont :

- **$\lambda=0$ : $p=0$**, et l’espace propre est $\Delta_0$ ;
- **$\lambda=r^2$ : $d=0$**, et l’espace propre est $\mathcal P_0$.

### I.C — Distance d’un point à un axe

### Q13
> [!INDICATION]
> L’hypothèse de norme unitaire simplifie Q11. Décomposer le deuxième facteur du produit scalaire suivant le plan et la droite.

#### Solution

Ici $f_u=P_{\mathcal P_0}$. Posons $p=P_{\mathcal P_0}x$. Le vecteur $x-p$ est orthogonal à $p$. On a alors

$$\begin{aligned}
q_u(x)&=\langle p,p+(x-p)\rangle\\
&=\|p\|^2.
\end{aligned}$$

Cette expression est **positive ou nulle**. Elle est nulle si et seulement si la composante dans le plan est nulle, c’est-à-dire **si et seulement si $x\in\Delta_0$**. On retrouve le cas d’égalité de Cauchy-Schwarz en écrivant $q_u(x)=\|x\|^2-\langle u,x\rangle^2$.

### Q14
> [!INDICATION]
> Introduire le pied de la perpendiculaire issue de $M$ à la droite, puis décomposer $\overrightarrow{OM}$ en passant par ce point.

#### Solution

Soit $H$ le projeté orthogonal de $M$ sur $\Delta_0$. Dans la relation de Chasles

$$\overrightarrow{OM}=\overrightarrow{OH}+\overrightarrow{HM},$$

le premier vecteur est sur la droite et le second dans $\mathcal P_0$. Ainsi le vecteur $p$ de Q13, appliqué à $x=\overrightarrow{OM}$, est précisément $\overrightarrow{HM}$. Sa norme est la distance cherchée :

$$\boxed{q_u(\overrightarrow{OM})=d(M,\Delta_0)^2}$$

> [!METHODE]
> Pour une droite affine ne passant pas par l’origine, partir d’un point de la droite au lieu de $O$. Cette translation du raisonnement servira en Q31.

### I.D — Distance d’une surface à une droite

### Q15
> [!INDICATION]
> Pour la réciproque, ramener l’équation de la section dans le plan des coordonnées $y,z$ à celle du cercle trigonométrique.

#### Solution

Dans le sens direct, substituer les coordonnées proposées donne $4\cos^2\theta+4\sin^2\theta=4$, indépendamment de $x$. Tous les points paramétrés sont donc sur $\mathcal S$.

Inversement, pour un point de $\mathcal S$, le couple $(y-2,z/2)$ est de norme $1$. Tout point du cercle unité s’écrit $(\cos\theta,\sin\theta)$ pour un même angle $\theta$. On retrouve $y=2+\cos\theta$ et $z=2\sin\theta$, sans condition sur $x$. C’est donc **une paramétrisation de toute la surface**, qui est un cylindre à section elliptique.

### Q16
> [!INDICATION]
> De quelles coordonnées dépend la distance à l’axe dirigé par $\mathbf k$ ? Utiliser ensuite l’encadrement du cosinus.

#### Solution

L’axe est celui des $z$. La projection orthogonale de $(x,y,z)$ sur le plan normal à cet axe est $(x,y,0)$. Il en résulte

$$h(x,\theta)=x^2+(2+\cos\theta)^2.$$

Le premier terme est positif ou nul ; dans le second, $2+\cos\theta$ est au moins $1$ et donc positif. Ainsi **$h$ est minorée par $1$ sur $\mathbb R^2$**. La simple positivité de Q13 suffirait à prouver la minoration, mais le minorant $1$ va permettre de traiter le minimum.

### Q17
> [!INDICATION]
> Examiner les cas d’égalité dans chacune des deux minorations de Q16. La question porte-t-elle sur l’unicité du paramètre ou sur celle du point ?

#### Solution

La somme vaut $1$ si et seulement si $x^2=0$ et $(2+\cos\theta)^2=1$. Le facteur que l’on a élevé au carré étant positif, la seconde condition équivaut à $\cos\theta=-1$. Elle est réalisée pour $\theta=\pi+2k\pi$, avec $k\in\mathbb Z$.

Tous ces angles ont un sinus nul et donnent les mêmes coordonnées. Le point **$M_0=(0,1,0)$** est effectivement sur la surface et donne $h=1$. Comme Q15 atteint tout point de $\mathcal S$ et que l’on a décrit tous les cas d’égalité, **le minimum est global et le point est unique**.

> [!PIEGE]
> La continuité sur $\mathbb R^2$ ne garantit pas qu’un minimum existe. Ici, on ne se contente pas de trouver un minorant : on montre qu’il est atteint.

### Q18
> [!INDICATION]
> Pour une surface donnée comme niveau d’une fonction, chercher un vecteur normal à l’aide des dérivées partielles.

> [!INDICATION]
> Pour l’encadrement global, repartir de l’équation de la surface et du signe de $z^2$.

#### Solution

Prenons $F(x,y,z)=4(y-2)^2+z^2-4$. Son gradient vaut

$$\nabla F(x,y,z)=(0,8(y-2),2z).$$

En $M_0$, ce gradient est $(0,-8,0)$. Il est non nul, ce qui établit la régularité. Le plan tangent est le plan passant par $M_0$ et normal à ce vecteur ; il a pour équation **$y=1$**.

Enfin, sur $\mathcal S$, le terme $4(y-2)^2$ est au plus $4$ puisque $z^2\ge0$. On en tire $|y-2|\le1$, donc **$1\le y\le3$**. Le plan tangent trouvé est ainsi l’un des deux plans qui encadrent le cylindre.

## Partie II — Droites et plans stables par un endomorphisme de $\mathbb R^3$

Une droite stable fournit un vecteur propre, mais la stabilité d’un plan ne signifie pas que tous ses vecteurs sont propres. Cette distinction sera décisive dans l’exploitation des symétries mécaniques.

### II.A — Une remarque sur le polynôme caractéristique

### Q19
> [!INDICATION]
> Comparer les signes du terme dominant aux deux extrémités de la droite réelle ; appliquer le théorème demandé sur un segment fini.

#### Solution

Écrivons $p(t)=at^3+bt^2+ct+d$, avec $a\ne0$. Aux deux infinis, $p(t)/(at^3)$ tend vers $1$. Il s’ensuit que, pour $A>0$ suffisamment grand, $p(-A)$ et $p(A)$ sont non nuls et de signes contraires, quel que soit le signe de $a$.

Le polynôme est continu sur $[-A,A]$. Par le théorème des valeurs intermédiaires, il existe $c_0$ dans cet intervalle tel que **$p(c_0)=0$**. L’argument utilise le caractère impair du degré, pas la valeur particulière $3$.

### II.B — Cas d’un endomorphisme de $\mathbb R^3$

### Q20
> [!INDICATION]
> Associer à $f$ un polynôme dont les racines sont les valeurs propres.

#### Solution

Le polynôme $\chi_f(t)=\det(t\operatorname{Id}-f)$ est réel de degré $3$. Il admet donc une racine réelle $\lambda$ par Q19. Le déterminant de $\lambda\operatorname{Id}-f$ est nul, si bien qu’il existe $v\ne0$ dans son noyau. Ce vecteur vérifie $f(v)=\lambda v$ : **$f$ a au moins une valeur propre réelle**.

### Q21
> [!INDICATION]
> Tester la stabilité d’une droite sur un seul vecteur qui l’engendre.

#### Solution

Soit $D=\mathbb Rv$ avec $v\ne0$. Si $D$ est stable, $f(v)\in D$ et il existe donc un réel $\lambda$ tel que $f(v)=\lambda v$ : $v$ est propre. Réciproquement, si $v$ est propre, pour tout $t\in\mathbb R$ on a $f(tv)=t\lambda v\in D$, donc $D$ est stable.

Cela prouve **l’équivalence**. Un vecteur propre existe par Q20, donc **au moins une droite stable existe**.

> [!PIEGE]
> La stabilité est une inclusion $f(D)\subset D$, pas nécessairement une égalité. Une droite du noyau est bien stable.

### Q22
> [!INDICATION]
> Séparer la question en deux : la dimension de l’intersection, puis le comportement de l’intersection par $f$.

#### Solution

Comme les deux plans $P_1,P_2$ sont distincts, l’un contient un vecteur qui n’appartient pas à l’autre. Leur somme a donc dimension $3$. La formule de Grassmann donne

$$\dim(P_1\cap P_2)=2+2-3=1.$$

D’autre part, pour $x\in P_1\cap P_2$, la stabilité de $P_1$ impose $f(x)\in P_1$ et celle de $P_2$ impose $f(x)\in P_2$. L’intersection est ainsi **une droite stable**, et chacun de ses vecteurs non nuls est propre par Q21.

### II.C — Cas d’une isométrie vectorielle de $\mathbb R^3$

### Q23
> [!INDICATION]
> Pour utiliser la conservation du produit scalaire, il serait utile d’écrire tout vecteur de $F$ comme une image d’un vecteur de $F$.

> [!INDICATION]
> Comparer les dimensions de $F$ et de $f(F)$ en utilisant l’injectivité de l’isométrie.

#### Solution

Supposons $F$ stable. On a $f(F)\subset F$. Or une isométrie conserve les normes, donc est injective ; sa restriction à $F$ est elle aussi injective. Ainsi $\dim f(F)=\dim F$ et **$f(F)=F$**.

Prenons $x\in F^\perp$. Pour tester l’orthogonalité de $f(x)$ à un vecteur quelconque $y\in F$, choisissons $z\in F$ tel que $y=f(z)$. Il vient

$$\begin{aligned}
\langle f(x),y\rangle&=\langle f(x),f(z)\rangle\\
&=\langle x,z\rangle\\
&=0.
\end{aligned}$$

Ainsi $f(x)\in F^\perp$, ce qui démontre **la stabilité de $F^\perp$**.

> [!METHODE]
> La conservation des produits scalaires donne d’abord l’orthogonalité à $f(F)$. L’étape $f(F)=F$ explique pourquoi cela suffit.

### Q24
> [!INDICATION]
> Enchaîner le résultat propre aux isométries et la caractérisation générale des droites stables.

#### Solution

L’orthogonal d’un plan de $\mathbb R^3$ est une droite. Si $\mathcal P$ est stable par l’isométrie $f$, Q23 assure la stabilité de $\mathcal P^\perp$. Q21 permet alors de conclure : **un vecteur normal non nul au plan engendre cette droite et est propre pour $f$**.

### Q25
> [!INDICATION]
> Décomposer chaque vecteur en sa composante sur la droite normale ou axiale et sa composante dans le plan perpendiculaire.

> [!INDICATION]
> Une isométrie conserve la norme d’un vecteur propre. Dans le plan normal à l’axe d’une rotation, pour quels angles un vecteur non nul peut-il être colinéaire à son image ?

#### Solution

D’abord, si $f(v)=\lambda v$ avec $v\ne0$, la conservation de la norme impose $|\lambda|=1$. Il suffit donc de rechercher, sur $\mathbb R$, les vecteurs fixés et ceux qui sont changés en leurs opposés.

**i. Réflexion de plan $\mathcal P_0$.** Écrivons $x=p+d$ suivant le plan et sa normale. Alors $f(x)=p-d$. L’équation $f(x)=x$ impose $d=0$ ; l’équation $f(x)=-x$ impose $p=0$. Les espaces propres sont **$E_1=\mathcal P_0$ et $E_{-1}=\mathcal P_0^\perp$**.

**ii. Rotation d’axe $\Delta_0$.** Sur l’axe, la rotation est l’identité. Dans une base orthonormée orientée de $\Delta_0^\perp$, sa matrice est

$$A_\theta=\begin{pmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{pmatrix}.$$

Si $\theta\notin\pi\mathbb Z$, un vecteur plan non nul et son image font un angle qui n’est pas un multiple de $\pi$ ; ils ne sont pas colinéaires. La composante plane de tout vecteur propre est donc nulle, et **le seul espace propre réel est $E_1=\Delta_0$**.

Pour $\theta\in\pi\mathbb Z$, il faut distinguer la parité :

- **Tour entier**, $\theta\in2\pi\mathbb Z$ : tous les vecteurs sont fixés, et **$E_1=\mathbb R^3$** est le seul espace propre.
- **Demi-tour**, $\theta\in\pi+2\pi\mathbb Z$ : le plan normal subit $-\operatorname{Id}$, donc **$E_1=\Delta_0$ et $E_{-1}=\Delta_0^\perp$**.

### II.D — Endomorphismes qui commutent et stabilisation de sous-espaces

### Q26
> [!INDICATION]
> Partir de l’équation propre de $x$ pour $f_1$ et chercher celle que vérifie $f_2(x)$ pour le même endomorphisme.

#### Solution

Soit $\lambda$ une valeur propre de $f_1$ et $x\in E_\lambda(f_1)$. Calculons

$$\begin{aligned}
(f_1-\lambda\operatorname{Id})(f_2(x))
&=f_2(f_1(x))-\lambda f_2(x)\\
&=f_2(f_1(x)-\lambda x)\\
&=0.
\end{aligned}$$

Cela place $f_2(x)$ dans le noyau de $f_1-\lambda\operatorname{Id}$, qui est précisément $E_\lambda(f_1)$. **L’espace propre est stable par $f_2$.** Il n’est pas nécessaire que $f_2(x)$ soit non nul.

### Q27
> [!INDICATION]
> Pour une rotation autre que l’identité, caractériser son axe à l’aide de Q25, puis faire intervenir la commutation.

> [!INDICATION]
> Une fois le premier axe stable par la seconde rotation, distinguer les valeurs propres réelles possibles sur cette droite.

#### Solution

Notons $D_j$ l’axe de la rotation $R_j$. Comme $R_1$ n’est pas l’identité, son espace de vecteurs fixés est exactement $D_1$. La commutation et Q26 montrent que $D_1$ est stable par $R_2$. Pour un directeur unitaire $a$ de $D_1$, on a ainsi $R_2(a)=\lambda a$ avec $\lambda=1$ ou $\lambda=-1$.

Si $\lambda=1$, le vecteur $a$ dirige aussi l’axe de $R_2$ puisque celle-ci n’est pas l’identité. **Les axes sont confondus.** Si $\lambda=-1$, la liste de Q25 montre que $R_2$ est un demi-tour et que $a\in D_2^\perp$. **Les axes sont orthogonaux.**

> [!PIEGE]
> C’est une condition nécessaire : on n’a pas prouvé que deux rotations quelconques d’axes orthogonaux commutent. En fait, dans le cas orthogonal avec commutation, échanger les rôles des rotations montre que toutes deux doivent être des demi-tours.

## Partie III — Matrice d’inertie d’un solide indéformable

Le solide est une collection de masses ponctuelles. Pour raisonner sur une somme d’inerties, on calcule d’abord la contribution d’un point, puis on utilise la linéarité.

### III.A — Définitions

On notera $G=G_{\mathcal S}$. Le **point de calcul** $Q$ de l’opérateur peut être quelconque. En revanche, le mot **principal** désigne dans ce sujet les valeurs propres et les droites propres de l’opérateur pris en $G$.

### III.B — Un exemple de système mécanique

### Q28
> [!INDICATION]
> Tracer les trois axes en perspective et faire apparaître deux informations distinctes pour chaque point : sa position et sa masse.

#### Solution

$M_1$ est à l’origine ; $M_2$, $M_3$, $M_4$ sont les points de coordonnée $+1$ sur les axes des $x$, des $y$, des $z$, respectivement. On obtient les quatre sommets d’un tétraèdre. Voici un schéma de position ; les nombres entre crochets sont les masses.

```text
                 z
                 ^
                 |
                 * M4 [2]
                 |
                 |
                 *-------------*----> y
                / O = M1 [1]   M3 [1]
               /
              * M2 [1]
             /
            x
```

Le point distingué par sa masse est $M_4$, et non un point situé deux fois plus loin de l’origine.

### Q29
> [!INDICATION]
> Utiliser le barycentre pondéré pour la première demande. Pour la seconde, projeter sur le vecteur unitaire de la droite.

> [!INDICATION]
> Comparer les projections des trois vecteurs de la base canonique sur $v$ avant de faire la somme pondérée.

#### Solution

La masse totale vaut $1+1+1+2=5$. Comme $\overrightarrow{OM_1}=0$, le barycentre est donné par

$$\overrightarrow{OG}=\frac{\mathbf i+\mathbf j+2\mathbf k}{5}.$$

Ainsi **$G=(1/5,1/5,2/5)$**.

L’axe $\Delta$ passe par $O$ et son directeur $v=(\mathbf i+\mathbf j+\mathbf k)/\sqrt3$ est unitaire. Pour chacun des trois vecteurs $a$ de la base, $\|a\|=1$ et $\langle a,v\rangle=1/\sqrt3$. Par le théorème de Pythagore, le carré de la composante orthogonale à l’axe vaut

$$\|a-\langle a,v\rangle v\|^2=1-\frac13=\frac23.$$

$M_1$ est sur l’axe, donc sa distance est nulle. En tenant compte des masses des trois autres points,

$$\boxed{I_\Delta(\mathcal S)=1\times\frac23+1\times\frac23+2\times\frac23=\frac83}$$

> [!PIEGE]
> Le barycentre est une moyenne pondérée, mais le moment d’inertie est une somme pondérée : on ne divise pas le moment par la masse totale.

### III.C — Cas général : matrice d’inertie d’un système mécanique

### Q30
> [!INDICATION]
> Isoler un terme de la définition de $J_{\mathcal S,Q}$ et comparer l’ordre des facteurs au carré de l’application de Q1.

#### Solution

Posons $r_i=\overrightarrow{QM_i}$. Le terme relatif à $M_i$, hors coefficient de masse, est

$$\begin{aligned}
r_i\wedge(x\wedge r_i)&=-r_i\wedge(r_i\wedge x)\\
&=-g_{r_i}^2(x)\\
&=f_{r_i}(x).
\end{aligned}$$

Si $M_i=Q$, le terme est nul pour tout $x$ : on prolonge naturellement la notation par $f_0=0$, ce qui est aussi conforme à Q10. La définition devient

$$\boxed{J_{\mathcal S,Q}(x)=\sum_{i=1}^n m_i f_{\overrightarrow{QM_i}}(x)}$$

### Q31
> [!INDICATION]
> Écrire la distance d’un point à l’axe passant par $Q$ en séparant, dans $\overrightarrow{QM_i}$, la composante parallèle à $v$ et la composante orthogonale.

> [!INDICATION]
> Comparer avec le produit scalaire de la formule de Q10 par $v$. Ne pas supposer que $v$ est unitaire.

#### Solution

Posons $w=v/\|v\|$. Le carré de la distance du point à la droite $\Delta=Q+\mathbb Rw$ vaut

$$d(M_i,\Delta)^2=\|r_i\|^2-\langle r_i,w\rangle^2.$$

De son côté, l’opérateur ponctuel de Q10 donne

$$\begin{aligned}
\langle f_{r_i}(v),v\rangle
&=\|r_i\|^2\|v\|^2-\langle r_i,v\rangle^2\\
&=\|v\|^2d(M_i,\Delta)^2.
\end{aligned}$$

On multiplie par $m_i$ et on somme. À gauche on reconnaît $\langle J_{\mathcal S,Q}(v),v\rangle$ ; à droite, $\|v\|^2 I_\Delta(\mathcal S)$. D’où

$$\boxed{I_\Delta(\mathcal S)=\frac{\langle J_{\mathcal S,Q}(v),v\rangle}{\|v\|^2}}$$

> [!METHODE]
> Un changement de longueur du directeur $v$ ne change pas la droite. Le quotient trouvé est bien inchangé lorsque $v$ est remplacé par $cv$, avec $c\ne0$.

### Q32
> [!INDICATION]
> Pour la symétrie, revenir à la nature des matrices sommées. Pour un coefficient diagonal, calculer le produit scalaire de l’image d’un vecteur de base avec ce même vecteur.

#### Solution

On peut déjà conclure à la symétrie par Q30 : chaque $f_{r_i}$ a une matrice réelle symétrique et ces matrices sont combinées linéairement. Plus explicitement, si $r_i$ a pour coordonnées $(a_i,b_i,c_i)$, la formule de Q10 donne pour la matrice d’inertie

$$A=\sum_{i=1}^n m_i
\begin{pmatrix}
b_i^2+c_i^2&-a_i b_i&-a_i c_i\\
-a_i b_i&a_i^2+c_i^2&-b_i c_i\\
-a_i c_i&-b_i c_i&a_i^2+b_i^2
\end{pmatrix}.$$

Par exemple, $b_i^2+c_i^2$ est le carré de la distance de $M_i$ à l’axe passant par $Q$ et parallèle à $\mathbf i$. De manière générale, la base étant orthonormée, un terme diagonal est $\langle J_{\mathcal S,Q}(e),e\rangle$ pour le vecteur de base $e$ correspondant ; Q31 l’identifie au moment d’axe $Q+\mathbb Re$. Ainsi

$$\begin{aligned}
A_{11}&=I_{Q+\mathbb R\mathbf i}(\mathcal S),\\
A_{22}&=I_{Q+\mathbb R\mathbf j}(\mathcal S),\\
A_{33}&=I_{Q+\mathbb R\mathbf k}(\mathcal S).
\end{aligned}$$

> [!PIEGE]
> Ces axes passent par **$Q$**, pas nécessairement par l’origine du repère. Ces termes diagonaux ne sont pas non plus nécessairement des valeurs propres : il faudrait que la base diagonalise l’opérateur.

### Q33
> [!INDICATION]
> À l’aide de Q21, compter les droites contenues dans les espaces propres. Quel est le rôle de la symétrie de la matrice si une valeur propre est multiple ?

#### Solution

Une droite est stable si et seulement si elle est engendrée par un vecteur propre. Avec trois valeurs propres distinctes, chaque espace propre est une droite, et la réunion de ces trois droites contient tous les vecteurs propres. Il y a donc **exactement trois droites stables**.

Réciproquement, la matrice étant réelle symétrique, le théorème spectral fournit une base propre : la dimension de chaque espace propre est égale à la multiplicité de sa valeur propre. Si une valeur propre est répétée, il existe donc deux vecteurs propres indépendants $a,b$ pour cette même valeur. Toutes les droites $\mathbb R(a+tb)$, pour $t\in\mathbb R$, sont alors distinctes et stables. Il ne peut pas y en avoir exactement trois. Cela établit **l’équivalence demandée**.

## Partie IV — Symétries mécaniques et directions principales d’inertie

L’enjeu est de trouver des directions propres à partir de la géométrie des masses. L’outil de la partie II est la commutation : une fois celle-ci prouvée, on peut travailler sur les espaces propres d’une isométrie connue.

### IV.A — Définitions

Dans cette partie, l’origine est le centre d’inertie $G$. On note $s_i=\overrightarrow{GM_i}$ et $J=J_{\mathcal S,G}$. Être une symétrie de l’ensemble des positions ne suffit pas : la permutation des positions doit aussi respecter les masses.

### IV.B — Mise en évidence d’une symétrie mécanique sur le système du III.B

### Q34
> [!INDICATION]
> Les colonnes de la matrice sont décalées dans l’extrait. Pour une réflexion, où se trouve la différence entre un vecteur et son image ? Exploiter la première colonne.

> [!INDICATION]
> Tester ensuite la transformation sur les vecteurs de position **centrés en $G$**, en gardant les masses associées.

#### Solution

La première colonne indique que $\mathbf i$ a pour image $\mathbf j$. Or une réflexion laisse inchangée la composante parallèle à son plan et change le signe de la composante normale. Le vecteur $\mathbf i-\mathbf j$ est donc normal au plan de la **réflexion annoncée**. Ce plan a pour équation $x=y$ dans le repère centré, et sa réflexion a pour matrice

$$\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&1
\end{pmatrix}.$$

Vérifions l’action de cette réflexion, qui échange les deux premières coordonnées. À partir de Q29, les vecteurs centrés, multipliés par $5$ pour éviter les fractions, sont les suivants :

| Indice $i$ | $5s_i$ | Masse | Indice de l’image |
|---|---|---|---|
| 1 | $(-1,-1,-2)$ | $1$ | 1 |
| 2 | $(4,-1,-2)$ | $1$ | 3 |
| 3 | $(-1,4,-2)$ | $1$ | 2 |
| 4 | $(-1,-1,3)$ | $2$ | 4 |

L’échange des points 2 et 3 conserve la masse ; les deux autres sont fixes. La permutation $\sigma=(2\ 3)$ vérifie donc les deux exigences : **cette réflexion est une symétrie mécanique**.

**Limite de lecture.** Si l’on lit au contraire les coefficients ligne à ligne tels qu’ils apparaissent dans le texte extrait, on obtient le cycle $(x,y,z)\mapsto(z,x,y)$. Il envoie $5s_4$ sur $(3,-1,-1)$, alors qu’il devrait fixer l’unique point de masse $2$. Il ne s’agit ni d’une réflexion ni d’une symétrie du système. La preuve précédente utilise la lecture compatible avec le mot « réflexion » et la première colonne, non cette lecture cyclique.

### IV.C — Cas général : recherche des moments principaux et des directions principales en utilisant les symétries mécaniques du système

### Q35
> [!INDICATION]
> Au lieu de transformer un double produit vectoriel, utiliser l’expression de $f_s$ qui ne contient que des normes et des produits scalaires.

> [!INDICATION]
> Comparer la contribution du point $i$ avant transformation à celle du point $\sigma(i)$ après transformation.

#### Solution

Pour une isométrie vectorielle $\phi$, on a $\|\phi(s)\|=\|s\|$ et $\langle\phi(s),\phi(x)\rangle=\langle s,x\rangle$. En appliquant $\phi$ à Q10 et en utilisant sa linéarité, on en déduit

$$\begin{aligned}
\phi(f_s(x))
&=\|s\|^2\phi(x)-\langle s,x\rangle\phi(s)\\
&=\|\phi(s)\|^2\phi(x)-\langle\phi(s),\phi(x)\rangle\phi(s)\\
&=f_{\phi(s)}(\phi(x)).
\end{aligned}$$

Cette identité traite un seul point. Si maintenant $\phi$ est une symétrie mécanique, $\phi(s_i)=s_{\sigma(i)}$ et $m_i=m_{\sigma(i)}$. Ainsi,

$$\begin{aligned}
\phi(J(x))&=\sum_{i=1}^n m_i f_{\phi(s_i)}(\phi(x))\\
&=\sum_{i=1}^n m_{\sigma(i)} f_{s_{\sigma(i)}}(\phi(x))\\
&=\sum_{j=1}^n m_j f_{s_j}(\phi(x)).
\end{aligned}$$

La dernière somme est $J(\phi(x))$ car $\sigma$ est bijective. **La symétrie mécanique commute avec l’opérateur d’inertie au centre.**

> [!PIEGE]
> Une réflexion ne transforme pas un produit vectoriel comme le fait une rotation : elle renverse l’orientation. L’expression en produits scalaires évite d’introduire un signe erroné.

### Q36
> [!INDICATION]
> Reprendre le lemme de Q26 en choisissant l’ordre des deux applications d’après l’espace propre que l’on souhaite stabiliser.

#### Solution

Ici ce sont les espaces propres de $\phi$ que l’on considère. Pour $x$ dans l’un d’eux, de valeur propre $\mu$, Q35 donne

$$\phi(J(x))=J(\phi(x))=\mu J(x).$$

Le vecteur $J(x)$ appartient donc encore à $E_\mu(\phi)$. C’est exactement Q26 avec $f_1=\phi$ et $f_2=J$ : **tout espace propre de $\phi$ est stable par $J$**.

### Q37
> [!INDICATION]
> Associer au plan sa réflexion et reprendre les deux espaces propres décrits en Q25. Lequel donne immédiatement une direction ?

#### Solution

Si $P$ est un plan de symétrie mécanique, la réflexion $\phi$ par rapport à $P$ est une symétrie mécanique. Son espace propre pour $1$ est $P$, et celui pour $-1$ est $P^\perp$. Q36 démontre donc **la stabilité de $P$ et de $P^\perp$ par $J$**.

Comme $P^\perp$ est de dimension un, un vecteur normal non nul est propre pour $J$. L’opérateur est bien pris en $G$ : **la normale dirige une droite principale d’inertie**.

> [!PIEGE]
> Pour le plan $P$, on a obtenu la stabilité et non l’action par un même scalaire sur tout le plan. Une droite stable est automatiquement propre ; un plan stable n’est pas automatiquement un espace propre.

### Q38
> [!INDICATION]
> Partir des deux normales. Pour la troisième direction, rechercher une droite commune aux deux plans dont la stabilité est déjà connue.

#### Solution

Soient $n_1$ et $n_2$ des normales unitaires à $P_1$ et $P_2$. La perpendicularité des plans signifie en particulier que $n_2$ est dans $P_1$, donc orthogonal à $n_1$. Par Q37, les deux normales sont propres pour $J$.

Posons $n_3=n_1\wedge n_2$. Ce vecteur est unitaire et, étant orthogonal aux deux normales, appartient aux deux plans. Il dirige leur intersection. Or $P_1$ et $P_2$ sont stables par Q37, et Q22 rend leur intersection propre. On obtient le repère

$$\boxed{(G,n_1,n_2,n_3)}$$

Il est orthonormé direct et ses trois axes, passant par le centre d’inertie, ont des directions principales.

### Q39
> [!INDICATION]
> Comparer les deux normales : sont-elles colinéaires ? orthogonales ? Rappeler la propriété d’orthogonalité des espaces propres d’une matrice symétrique réelle.

#### Solution

Les plans sont distincts, ce qui rend leurs normales $n_1,n_2$ indépendantes. Ils ne sont pas perpendiculaires, donc $\langle n_1,n_2\rangle\ne0$. Or les deux normales sont propres pour $J$ d’après Q37. Notons $\lambda_1,\lambda_2$ les valeurs correspondantes.

La matrice de $J$ est symétrique dans une base orthonormée. On peut donc transférer $J$ d’un facteur du produit scalaire à l’autre :

$$\begin{aligned}
\lambda_1\langle n_1,n_2\rangle
&=\langle J(n_1),n_2\rangle\\
&=\langle n_1,J(n_2)\rangle\\
&=\lambda_2\langle n_1,n_2\rangle.
\end{aligned}$$

Le produit scalaire étant non nul, les valeurs propres sont égales. Les normales indépendantes engendrent un plan dans le même espace propre. La valeur propre a donc multiplicité au moins deux : **au moins deux moments principaux sont égaux**, sans qu’il soit nécessaire de les calculer.

## Partie V — Recherche du maximum d’énergie cinétique d’un solide en rotation autour d’un axe fixe

Deux opérations différentes interviennent : on dérive d’abord le mouvement pour un **axe fixé**, puis on compare l’énergie obtenue pour **différentes directions d’axe**, à même vitesse angulaire.

### Q40
> [!INDICATION]
> Lire l’identité sur les colonnes comme une multiplication matricielle à gauche. L’appliquer à un vecteur de position initial constant.

> [!INDICATION]
> Pour éliminer $t$, identifier la longueur géométrique qui reste inchangée dans une rotation autour de $\mathcal D$.

#### Solution

Notons $R(t)=R_{\omega t}$ et $s_i(t)=R(t)s_i$, où $s_i$ est la position initiale centrée. Multiplier une matrice à gauche par $G_n$ revient à remplacer chaque colonne $C$ par $n\wedge C$. La formule admise est donc $R'(t)=\omega G_n R(t)$. Comme $s_i$ est constant,

$$\begin{aligned}
s_i'(t)&=R'(t)s_i\\
&=\omega n\wedge s_i(t).
\end{aligned}$$

En prenant les normes au carré et en additionnant les contributions cinétiques des points, on obtient la première égalité :

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\sum_i m_i\|n\wedge s_i(t)\|^2}$$

Puisque $n$ est unitaire, la longueur de $n\wedge s_i(t)$ est la distance de $M_i(t)$ à $\mathcal D$. Cette distance est constante : la rotation conserve la norme de $s_i$ et, puisqu’elle fixe $n$, conserve aussi $\langle s_i,n\rangle$. En effet,

$$\|n\wedge s_i(t)\|^2=\|s_i\|^2-\langle s_i,n\rangle^2.$$

On peut donc utiliser le moment d’inertie du système **initial** autour de $\mathcal D$. Pour le directeur unitaire $n$, Q31 donne la seconde égalité :

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\langle J_{\mathcal S,G}(n),n\rangle}$$

> [!METHODE]
> Pour revenir de la configuration à l’instant $t$ à la configuration initiale, il suffit de conserver la distance à l’axe. Il n’est pas nécessaire de supposer que toute la matrice d’inertie reste constante dans la base fixe.

### Q41
> [!INDICATION]
> Identifier d’abord le moment autour de chaque axe propre à l’aide de Q31. Développer ensuite le produit scalaire dans la base fournie.

#### Solution

Soit $\lambda_i$ la valeur propre de $J$ associée à $e_i$. Pour l’axe $\Delta_i$ passant par $G$ et de directeur unitaire $e_i$, on a

$$\begin{aligned}
I_{\Delta_i}(\mathcal S)&=\langle J(e_i),e_i\rangle\\
&=\lambda_i .
\end{aligned}$$

Posons $(c_1,c_2,c_3)=(\alpha,\beta,\gamma)$. Par linéarité, $J(n)=\sum_i c_i\lambda_i e_i$. En faisant le produit scalaire avec $n$, le terme d’indices $i,j$ contient $\langle e_i,e_j\rangle$ : il disparaît si $i\ne j$ et vaut $c_i^2\lambda_i$ si $i=j$. La formule de Q40 devient

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\left(\alpha^2 I_{\Delta_1}(\mathcal S)+\beta^2 I_{\Delta_2}(\mathcal S)+\gamma^2 I_{\Delta_3}(\mathcal S)\right)}$$

### Q42
> [!INDICATION]
> Quelle contrainte la norme de $n$ impose-t-elle sur les trois coefficients au carré ? Interpréter alors l’expression de Q41.

> [!INDICATION]
> Pour trouver tous les cas d’égalité, écrire l’écart à la borne comme une somme de termes positifs ou nuls.

#### Solution

Comme $n$ est unitaire dans une base orthonormée, $\sum_i c_i^2=1$. Les nombres $c_i^2$ sont donc les poids d’une moyenne des trois moments principaux. Notons $\lambda_*$ le plus grand de ces moments. On a

$$\lambda_*-\sum_{i=1}^3 c_i^2\lambda_i
=\sum_{i=1}^3 c_i^2(\lambda_*-\lambda_i)\ge0.$$

Pour $\omega\ne0$, l’énergie est maximale exactement lorsque l’écart est nul. Chaque terme étant positif ou nul, il faut et il suffit que $c_i=0$ pour chaque indice tel que $\lambda_i<\lambda_*$. Cela revient à demander que **$n$ appartienne à l’espace propre de $J$ associé au plus grand moment principal**. Un tel directeur unitaire existe toujours, et

$$\boxed{E_{\max}=\frac12\omega^2\lambda_*}$$

Les situations géométriques sont les suivantes :

- **Maximum simple :** l’axe est l’unique droite principale correspondante passant par $G$ ; les deux sens d’orientation donnent la même énergie.
- **Maximum double :** toute droite passant par $G$ et dirigée dans le plan propre correspondant convient, pas seulement les deux axes choisis pour écrire la matrice diagonale.
- **Trois moments égaux :** toutes les directions conviennent.
- **Vitesse angulaire nulle :** quelle que soit la multiplicité des moments, tous les axes donnent la même énergie nulle.

## Bilan

Trois raisonnements se réutilisent au-delà de cette épreuve :

1. **Décomposer avant de calculer.** Pour $g_u$, choisir la droite dirigée par $u$ et le plan normal rend visibles le noyau, le quart de tour et l’action du carré. Pour une distance à un axe, c’est la composante normale qu’il faut mesurer.
2. **Distinguer stabilité et propriété spectrale.** Une droite stable est une direction propre. Une symétrie qui commute avec l’inertie fournit d’abord des espaces stables ; leur dimension, leurs intersections et la symétrie de la matrice permettent ensuite de conclure.
3. **Lire une forme quadratique en base propre.** Sur les vecteurs unitaires, elle devient une moyenne pondérée des valeurs propres. Pour obtenir toutes les directions de maximum, analyser le cas d’égalité, surtout si la plus grande valeur propre est multiple.

Pour vérifier la maîtrise du sujet, on peut reprendre Q31 avec un directeur non unitaire, Q39 sans calcul de matrice et Q42 avec deux moments maximaux égaux : chacune teste une hypothèse dont l’oubli change la réponse.
