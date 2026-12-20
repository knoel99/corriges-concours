# Centrale-Supélec TSI — Maths 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93988a5004e8cb70ace516ad5d0b7ab1d8d608d3#diff-9bddb3f36e3bc07c9675c1b5c04c8396a1601d75dcdaa1eabdeedb6786923790) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1fd5464524b040e5c9dd769b5d8afacdeaf4a95e#diff-9bddb3f36e3bc07c9675c1b5c04c8396a1601d75dcdaa1eabdeedb6786923790) |

## Présentation du sujet

L’épreuve, **Introduction à l’optimisation convexe**, dure 4 heures, calculatrice autorisée. Son fil conducteur est la distinction entre trois questions : **le minimum est-il atteint ? Comment reconnaître un point qui le réalise ? Comment s’en approcher sans résoudre explicitement une équation ?**

- **A, Q1 à Q19 — Généralités.** À partir du produit scalaire et du calcul différentiel, on obtient une condition nécessaire de minimum. Le théorème des bornes atteintes sur un fermé borné donne ensuite un résultat d’existence, employé pour déterminer le trajet lumineux entre deux milieux.
- **B, Q20 à Q28 — Convexités.** On compare le graphe d’une fonction à ses plans tangents. C’est la taille de l’écart entre les deux qui distingue convexité, stricte convexité et forte convexité.
- **C, Q29 à Q38 — Fonctions quadratiques.** Pour ces fonctions, l’écart au plan tangent est calculable exactement. Le théorème spectral ramène alors le problème au signe de deux nombres.
- **D, Q39 à Q44 — Descente de gradient.** On étudie l’erreur sur le point cherché, et non seulement la valeur de la fonction. La forte convexité et une majoration des variations du gradient permettent de choisir un pas fixe.

**Difficulté et organisation.** Les calculs sont courts, mais il y a 44 questions et plusieurs implications à ne pas retourner sans preuve. Q1–Q7, Q20–Q23 et Q29–Q31 sont de bons points d’entrée. Une répartition possible est de consacrer 75 minutes à A, 50 à B, 60 à C, 40 à D et 15 à la relecture. C et D étant indépendantes entre elles, un blocage sur la diagonalisation ne doit pas faire renoncer à la descente de gradient.

On note les vecteurs sans flèche. Il est utile de conserver au brouillon la définition de la forte convexité du sujet : le coefficient de $\|u-v\|^2$ y est **$\alpha$**, sans facteur $1/2$.

## Partie A – Généralités

Les inégalités de norme vont servir deux fois : pour contrôler un chemin optique loin de l’origine, puis pour contrôler une fonction fortement convexe. On travaille dans $\mathbb R^n$ pour les quatre premières questions.

### I – Préliminaires : propriétés de la norme euclidienne

### Q1
> [!INDICATION]
> Revenir au carré de la norme. Quelles propriétés du produit scalaire permettent de développer sans faire de calcul coordonnée par coordonnée ?

#### Solution

Par définition, le carré de la norme de $u$ est $\langle u\mid u\rangle$. Pour le vecteur $\lambda u$, la bilinéarité fait sortir un facteur $\lambda$ de chacun des deux arguments :
$$\|\lambda u\|^2=\lambda^2\|u\|^2.$$
En prenant la racine carrée positive, on trouve $\|\lambda u\|=|\lambda|\|u\|$, y compris pour $\lambda<0$.

Pour la somme,
$$
\begin{aligned}
\|u+v\|^2
&=\langle u\mid u\rangle+\langle u\mid v\rangle+\langle v\mid u\rangle+\langle v\mid v\rangle\\
&=\|u\|^2+2\langle u\mid v\rangle+\|v\|^2.
\end{aligned}
$$
C’est la symétrie du produit scalaire réel qui permet de regrouper les deux termes croisés.

### Q2
> [!INDICATION]
> Chercher l’inégalité qui contrôle la valeur absolue d’un produit scalaire indépendamment de l’angle entre les vecteurs.

#### Solution

Pour tous $u,v\in\mathbb R^n$, Cauchy-Schwarz donne
$$\boxed{|\langle u\mid v\rangle|\le \|u\|\,\|v\|}$$
L’égalité a lieu exactement pour des vecteurs linéairement dépendants. Si les deux vecteurs sont non nuls, le produit scalaire atteint la borne supérieure quand ils sont de même sens, et la borne inférieure quand ils sont de sens opposés.

### Q3
> [!INDICATION]
> Comparer les carrés des deux membres à l’aide de Q1. Quel terme doit-on majorer ?

#### Solution

Dans le développement de $\|u+v\|^2$, le seul terme dont le signe dépend des directions est $2\langle u\mid v\rangle$. Sa majoration par Q2 donne
$$
\begin{aligned}
\|u+v\|^2&\le\|u\|^2+2\|u\|\,\|v\|+\|v\|^2\\
&=(\|u\|+\|v\|)^2.
\end{aligned}
$$
La racine carrée est croissante sur $[0,+\infty[$ ; on obtient **l’inégalité triangulaire** $\|u+v\|\le\|u\|+\|v\|$.

### Q4
> [!INDICATION]
> Réécrire $u$ à l’aide de $u+v$ et de $v$. Recommencer en échangeant les rôles des deux vecteurs.

#### Solution

Dans l’identité $u=(u+v)+(-v)$, l’inégalité triangulaire donne $\|u\|\le\|u+v\|+\|-v\|$, et $\|-v\|=\|v\|$ d’après Q1. En isolant $\|u+v\|$, on obtient la minoration par $\|u\|-\|v\|$.

L’identité $v=(u+v)+(-u)$ fournit de même la minoration par $\|v\|-\|u\|$. Or le maximum d’un réel et de son opposé est sa valeur absolue. Donc
$$\boxed{\|u+v\|\ge\big|\,\|u\|-\|v\|\,\big|}$$

> [!METHODE]
> Avec $-v$ à la place de $v$, on obtient aussi $\big|\,\|u\|-\|v\|\,\big|\le\|u-v\|$. Cette forme compare une différence de longueurs à la longueur d’une différence de vecteurs.

### II – Tout minimum est un point critique

### Q5
> [!INDICATION]
> Examiner séparément le numérateur et le dénominateur d’un taux d’accroissement, à gauche puis à droite du point de minimum.

#### Solution

Pour tout $x$, la différence $g(x)-g(x_*)$ est positive ou nulle. Si $x_1<x_*$, le dénominateur est strictement négatif et
$$\frac{g(x_1)-g(x_*)}{x_1-x_*}\le 0.$$
Si $x_2>x_*$, il est strictement positif et
$$\frac{g(x_2)-g(x_*)}{x_2-x_*}\ge 0.$$
Par passage à la limite, la dérivée à gauche est négative ou nulle et la dérivée à droite positive ou nulle. Puisque $g$ est dérivable en $x_*$, elles coïncident : **$g'(x_*)=0$.**

> [!PIEGE]
> Les inégalités sur les taux ne sont pas nécessairement strictes : une fonction peut prendre sa valeur minimale sur tout un intervalle.

### Q6
> [!INDICATION]
> Restreindre la recherche aux deux droites parallèles aux axes qui passent par $u_*$. À quelles dérivées de $f$ a-t-on ainsi accès ?

#### Solution

Soit $u_*=(x_*,y_*)$. Pour tout $x$, on a $f(x,y_*)\ge f(x_*,y_*)$. La fonction d’une variable $x\mapsto f(x,y_*)$ est dérivable et a un minimum en $x_*$ ; sa dérivée en ce point est donc nulle par Q5. Cette dérivée est $\partial_x f(x_*,y_*)$.

De même, la restriction $y\mapsto f(x_*,y)$ a un minimum en $y_*$, d’où $\partial_y f(x_*,y_*)=0$. Les deux composantes étant nulles,
$$\boxed{\nabla f(u_*)=0}$$

### Q7
> [!INDICATION]
> Après avoir cherché où s’annule le gradient, déplacer légèrement une seule coordonnée d’un point critique.

#### Solution

Les dérivées de $(x-y)^3$ sont $3(x-y)^2$ par rapport à $x$ et $-3(x-y)^2$ par rapport à $y$.

Le gradient s’annule sur la droite $x=y$. En particulier, $(0,0)$ est critique et $f(0,0)=0$.

Or, pour tout $t>0$, le point $(-t,0)$ a pour image $-t^3<0$. On trouve ainsi des valeurs plus petites arbitrairement près de l’origine : **ce point critique n’est même pas un point de minimum local.** Q6 ne fournit donc pas, à elle seule, une réciproque.

### III – Fonctions coercives

### Q8
> [!INDICATION]
> La définition de $A$ fournit un point de référence. Pour borner $A$, à quel niveau appliquer la coercivité afin d’exclure aussi les points où $f(u)=f(0)$ ?

#### Solution

Le sous-ensemble étudié est $A=\{u\in\mathbb R^2:f(u)\le f(0)\}$. L’origine satisfait l’égalité et appartient à $A$.

Prenons le seuil $m=f(0)+1$ dans la définition de la coercivité. Il existe un rayon $a>0$ tel que, dès que $\|u\|\ge a$, on a $f(u)\ge m$.

Un tel $u$ ne peut appartenir à $A$, puisque $m>f(0)$. Tous les points de $A$ sont dans la boule $B(0,a)$. Ainsi **$A$ est non vide et borné.**

> [!PIEGE]
> Avec le seul seuil $m=f(0)$, la conclusion $f(u)\ge f(0)$ à l’extérieur de la boule ne suffirait pas à en exclure les points de $A$.

### Q9
> [!INDICATION]
> Traduire la continuité en $u$ avec la tolérance demandée. Si la définition donne une boule ouverte, comment placer une boule fermée à l’intérieur ?

#### Solution

Pour $u\notin A$, l’écart $\varepsilon=f(u)-f(0)$ est strictement positif ; on peut utiliser $\varepsilon/2$ comme tolérance. La continuité de $f$ en $u$ donne un $\delta>0$ tel que
$$\|v-u\|<\delta\ \Longrightarrow\ |f(v)-f(u)|<\varepsilon/2.$$
Fixons $r=\delta/2$. Alors $\|v-u\|\le r$ implique $\|v-u\|<\delta$, et donc a fortiori $|f(v)-f(u)|\le\varepsilon/2$. Des deux inégalités ainsi obtenues sur la boule fermée, on retient la minoration
$$\boxed{f(v)-f(u)\ge-\varepsilon/2}$$

### Q10
> [!INDICATION]
> Intercaler $f(u)$ dans la différence $f(v)-f(0)$. Distinguer l’écart initial au niveau $f(0)$ et la variation permise autour de $u$.

#### Solution

Au point $u$, on est à la hauteur $f(0)+\varepsilon$. Dans toute la boule fermée de Q9, la diminution de $f$ par rapport à cette hauteur ne dépasse pas $\varepsilon/2$. Plus précisément,
$$
\begin{aligned}
f(v)-f(0)&=(f(v)-f(u))+(f(u)-f(0))\\
&\ge -\varepsilon/2+\varepsilon\\
&=\varepsilon/2.
\end{aligned}
$$
Cette quantité est strictement positive. Tout $v$ de la boule est donc encore hors de $A$ :
$$\boxed{B_F(u,r)\subset\mathbb R^2\setminus A}$$

### Q11
> [!INDICATION]
> Rappeler la définition d’un ouvert en termes de boules centrées en chacun de ses points.

#### Solution

D’après Q10, pour chaque $u\notin A$, même la boule **fermée** $B_F(u,r)$ est contenue dans le complémentaire de $A$. En particulier, la boule ouverte $B(u,r)$, de même centre et de même rayon strictement positif, y est contenue. C’est précisément dire que $\mathbb R^2\setminus A$ est ouvert. **Par complémentarité, $A$ est fermé.**

> [!METHODE]
> Ici, $A$ est l’image réciproque du fermé $]-\infty,f(0)]$ par $f$. Le raisonnement s’étend à tout fermé $F$ de $\mathbb R$.
>
> Si $f(u)\notin F$, un intervalle ouvert centré en $f(u)$ est disjoint de $F$. Par continuité, $f$ envoie une boule ouverte centrée en $u$ dans cet intervalle. Le complémentaire de $f^{-1}(F)$ est donc ouvert.

### Q12
> [!INDICATION]
> Rassembler les propriétés de $A$ obtenues jusqu’ici et chercher le théorème qui garantit qu’une borne est atteinte.

#### Solution

D’après Q8 et Q11, $A$ est une partie non vide, fermée et bornée de $\mathbb R^2$. La restriction de $f$ à $A$ est continue, puisque $f$ l’est sur $\mathbb R^2$.

Le théorème des bornes atteintes s’applique donc : **il existe un point $u_*\in A$ tel que, pour tout $u\in A$, on ait $f(u)\ge f(u_*)$.**

### Q13
> [!INDICATION]
> Que reste-t-il à vérifier pour passer du minimum sur $A$ au minimum sur le plan ? Utiliser l’origine comme point de comparaison.

#### Solution

Sur $A$, l’inégalité de minimum est acquise. En particulier, puisque $0\in A$, on sait que $f(u_*)\le f(0)$.

Pour $u$ extérieur à $A$, la définition de $A$ donne $f(u)>f(0)$ ; un tel point ne peut améliorer la valeur $f(u_*)$. Ainsi
$$\boxed{\forall u\in\mathbb R^2,\quad f(u)\ge f(u_*)}$$

> [!METHODE]
> Pour minimiser sur un espace non borné, choisir un point témoin, puis ne conserver que les points où la fonction fait au moins aussi bien. La coercivité borne cet ensemble et la continuité le ferme.

### IV – Application : loi de réfraction de la lumière de Descartes

### Q14
> [!INDICATION]
> Comparer les distances depuis chaque $A_i$ à différents points de $P$ grâce au projeté orthogonal commun.

#### Solution

Notons $H$ le projeté orthogonal commun. Pour tout $M$ du plan $P$, la décomposition en une composante normale et une composante dans le plan donne
$$A_iM^2=A_iH^2+HM^2.$$
Pour chacun des deux indices, on a $A_iM\ge A_iH$, avec égalité exactement quand $M=H$. Puisque $n_1,n_2$ sont strictement positifs, leur somme pondérée est donc **minimale uniquement au point $H$**.

Les segments du trajet sont alors normaux à $P$. Le trajet se trouve dans un plan perpendiculaire à $P$ contenant les deux points, et les sinus des angles avec la normale sont tous deux nuls. La loi de Descartes est vérifiée à cette incidence normale.

### Q15
> [!INDICATION]
> Avant de dériver une racine carrée, vérifier que son argument ne peut s’annuler, même si $M$ est l’un des projetés.

#### Solution

Pour $M=(x,y,0)$, notons
$$d_i(x,y)=\sqrt{(x-x_i)^2+y^2+z_i^2}.$$
C’est la longueur $A_iM$. Le point $A_i$ est strictement d’un côté du plan : $z_i\ne 0$. Le radicande est donc minoré par $z_i^2>0$. La composition avec la racine carrée est de classe $C^1$ sur tout le domaine, et la somme pondérée $f=n_1d_1+n_2d_2$ également.

Pour la dérivée en $x$, la dérivée partielle $2(x-x_i)$ du radicande se divise par $2d_i$. Pour la dérivée en $y$, le numérateur correspondant est $2y$. D’où
$$
\begin{aligned}
\partial_x f(x,y)&=n_1\frac{x-x_1}{d_1}+n_2\frac{x-x_2}{d_2},\\
\partial_y f(x,y)&=y\left(\frac{n_1}{d_1}+\frac{n_2}{d_2}\right).
\end{aligned}
$$

### Q16
> [!INDICATION]
> Écrire le vecteur $\overrightarrow{A_iM}$ comme différence de deux vecteurs issus de $O$.

> [!INDICATION]
> Dans le minorant donné par Q4, séparer la longueur qui tend vers l’infini des longueurs fixes.

#### Solution

On a $\overrightarrow{A_iM}=\overrightarrow{OM}-\overrightarrow{OA_i}$. La forme de Q4 pour une différence donne $A_iM\ge |OM-OA_i|$. Les longueurs $OA_i$ sont des constantes ; en revanche, $OM$ est exactement la norme du couple variable $(x,y)$.

On peut multiplier chaque minoration par $n_i>0$ sans changer son sens. Il vient
$$
\begin{aligned}
f(x,y)&\ge n_1|OM-OA_1|+n_2|OM-OA_2|\\
&\ge n_1(OM-OA_1)+n_2(OM-OA_2)\\
&=(n_1+n_2)\|(x,y)\|-n_1OA_1-n_2OA_2.
\end{aligned}
$$
Le coefficient de la norme est strictement positif. Ce minorant tend vers $+\infty$ quand la norme tend vers $+\infty$, quelle que soit la direction prise par $M$. La continuité a été vérifiée à Q15 : **$f$ est coercive** et, par Q13, son minimum est atteint.

### Q17
> [!INDICATION]
> Les coordonnées du point de passage varient sans contrainte dans $\mathbb R^2$. Dans le système des dérivées partielles nulles, commencer par l’équation qui se factorise.

> [!INDICATION]
> Pour l’autre équation, examiner les signes de ses deux termes lorsque l’abscisse n’est pas entre celles des projetés.

#### Solution

Le point $M$ est contraint d’être sur $P$, mais ses **deux coordonnées dans $P$** sont libres. On peut donc appliquer Q6 à $f$ sur $\mathbb R^2$.

Dans l’expression de $\partial_y f$, le facteur $n_1/d_1+n_2/d_2$ est strictement positif : l’annulation impose $y=0$.

Pour étudier $\partial_x f$, supposons par exemple $x_1<x_2$ ; l’autre ordre échange les indices. Si $x\le x_1$, le premier terme de $\partial_x f$ est négatif ou nul et le second est strictement négatif. Si $x\ge x_2$, le second est positif ou nul et le premier strictement positif.

Dans les deux cas, la somme ne s’annule pas. Par conséquent $x_1<x<x_2$. Avec $y=0$, cela situe **$M$ entre $M_1$ et $M_2$ sur leur segment**.

### Q18
> [!INDICATION]
> Isoler un terme dans l’équation en $x$. Comment passer de différences d’abscisses signées aux distances demandées ?

#### Solution

Au point trouvé à Q17, l’équation $\partial_x f=0$ est
$$n_1\frac{x-x_1}{A_1M}=-n_2\frac{x-x_2}{A_2M}.$$
Les deux différences d’abscisses sont de signes opposés. Comme $M,M_1,M_2$ sont sur l’axe des abscisses, on a $M_iM=|x-x_i|$. Les indices et les dénominateurs sont positifs. Prendre la valeur absolue de chaque membre donne
$$\boxed{n_1\frac{M_1M}{A_1M}=n_2\frac{M_2M}{A_2M}}$$

### Q19
> [!INDICATION]
> Identifier d’abord le plan du trajet. Dans chacun des deux triangles rectangles qu’il contient, quel côté mesure l’écart tangentiel du point de passage au projeté ?

#### Solution

Le plan d’équation $y=0$ contient $A_1,A_2$ d’après leurs coordonnées. Il contient la direction normale à $P$, donc lui est perpendiculaire. Q17 situe aussi $M$ dans ce plan : c’est la première condition géométrique de la réfraction.

Dans le triangle $A_jM_jM$ rectangle en $M_j$, $A_jM$ est l’hypoténuse. La normale est parallèle à $A_jM_j$, si bien que le sinus de l’angle entre le rayon et la normale vaut $M_jM/A_jM$. L’égalité de Q18 devient
$$\boxed{n_1\sin(i_1)=n_2\sin(i_2)}$$
Un trajet de durée minimale existe par coercivité, puisque cette durée est $f/c$ avec $c>0$. Son point de passage satisfait bien la loi de Descartes.

**Complément : unicité entre les projetés.** Sur ce segment, l’égalité des sinus pondérés équivaut à l’annulation de la dérivée de $h(x)=f(x,0)$, car les signes des deux différences d’abscisses sont connus. Or
$$h''(x)=\sum_{j=1}^2\frac{n_j z_j^2}{d_j(x,0)^3}>0.$$
La dérivée est strictement croissante : le point de passage minimal identifié sur le segment est unique.

## Partie B – Convexités de fonctions

Le sujet prend pour définition de la convexité une propriété des plans tangents. Dans cette partie, le calcul utile consiste à former la différence entre $f(u)$ et la hauteur du plan tangent en $v$, évaluée en $u$.

### I – Fonctions convexes ; strictement convexes

### Q20
> [!INDICATION]
> Distinguer les arguments confondus des arguments distincts. Pour la réciproque, tester un graphe horizontal.

#### Solution

Si $f$ est strictement convexe et $u\ne v$, la définition donne une inégalité stricte, donc a fortiori large. Quand $u=v$, le déplacement $u-v$ est nul et les deux membres de l’inégalité de convexité valent $f(v)$. On a ainsi vérifié la **convexité pour tous les couples**.

Pour la réciproque, prenons $f$ constante : le gradient est nul et chaque inégalité de convexité est une égalité. Celle-ci ne peut être stricte, même en choisissant deux points distincts. Une fonction constante est donc un contre-exemple à la réciproque.

### Q21
> [!INDICATION]
> Quelle fonction affine prend la même valeur et possède les mêmes dérivées partielles que $f$ au point étudié ?

#### Solution

Notons $v=(x_0,y_0)$ et $u=(x,y)$.

Dans le développement limité de $f$ à l’ordre 1 en $v$, le terme linéaire en $u-v$ est $\langle\nabla f(v)\mid u-v\rangle$. En ajoutant $f(v)$, on obtient la hauteur du plan tangent
$$z=f(x_0,y_0)+\partial_x f(x_0,y_0)(x-x_0)+\partial_y f(x_0,y_0)(y-y_0).$$
À $(x,y)$ fixé, le membre de droite de l’inégalité de convexité est exactement cette hauteur. Ainsi **$f$ est convexe si et seulement si sa surface est partout au-dessus de chacun de ses plans tangents**, le contact étant permis ailleurs qu’au point de tangence. Pour la stricte convexité, l’égalité n’est permise qu’au point de tangence : partout ailleurs la surface est strictement au-dessus.

### Q22
> [!INDICATION]
> Choisir comme point de tangence le point critique. Que devient alors la comparaison entre le graphe et le plan ?

#### Solution

En $u_*$ critique, le gradient est nul : le plan tangent est horizontal et sa hauteur est $f(u_*)$. La convexité avec $v=u_*$ donne, pour tout $u$,
$$f(u)\ge f(u_*)+\langle 0\mid u-u_*\rangle.$$
Il en résulte que $u_*$ est **un point de minimum global**. Si $f$ est strictement convexe, pour tout autre point $u$ on a $f(u)>f(u_*)$ : aucun autre point ne réalise cette valeur.

> [!PIEGE]
> Ce raisonnement part d’un point critique donné. Il ne démontre pas qu’une fonction convexe, ni même strictement convexe, possède un point critique.

### Q23
> [!INDICATION]
> Dériver en gardant $a$ fixé. Pour compléter le tableau, comparer aux deux infinis l’exponentielle et la fonction affine retranchée.

#### Solution

On trouve $g_a'(x)=e^x-e^a$. La stricte croissance de l’exponentielle rend cette dérivée négative pour $x<a$ et positive pour $x>a$. Le point stationnaire est $a$ et $g_a(a)=0$.

Quand $x\to-\infty$, l’exponentielle tend vers $0$ tandis que $-e^a(1+x-a)$ tend vers $+\infty$. Quand $x\to+\infty$, l’exponentielle l’emporte sur le terme affine et la limite est encore $+\infty$. Le tableau est donc
$$
\begin{array}{c|ccccc}
x&-\infty&&a&&+\infty\\ \hline
g_a'(x)&&-&0&+&\\ \hline
g_a(x)&+\infty&\searrow&0&\nearrow&+\infty
\end{array}
$$
En particulier, $e^x\ge e^a(1+x-a)$ et **il y a égalité exactement pour $x=a$**. Géométriquement, le terme affine retranché est la tangente à l’exponentielle en $a$.

### Q24
> [!INDICATION]
> Choisir un point de tangence $(a,b)$ quelconque et ranger l’écart au plan tangent en deux groupes, un par coordonnée.

> [!INDICATION]
> Pour la question d’existence, examiner séparément la condition nécessaire obtenue dans la partie A.

#### Solution

Pour $f(x,y)=e^x+e^y$, le gradient en $v=(a,b)$ est $(e^a,e^b)$. Au point $u=(x,y)$, la différence entre la surface et le plan tangent vaut
$$
\begin{aligned}
f(u)-f(v)-\langle\nabla f(v)\mid u-v\rangle
&=e^x-e^a(1+x-a)+e^y-e^b(1+y-b)\\
&=g_a(x)+g_b(y).
\end{aligned}
$$
Les deux termes sont positifs ou nuls par Q23. Pour que leur somme soit nulle, il faut simultanément $x=a$ et $y=b$. On obtient donc l’inégalité stricte pour tous les couples de points distincts : **$f$ est strictement convexe**.

Cependant, les composantes du gradient sont partout strictement positives. Il n’y a pas de point critique, donc pas de minimum par Q6. On peut voir la valeur qui échappe à la fonction : $f(-t,-t)=2e^{-t}$ tend vers $0$ pour $t\to+\infty$, mais $f$ ne vaut jamais $0$. **La borne inférieure existe sans être atteinte.**

### II – Fonctions fortement convexes

### Q25
> [!INDICATION]
> Pour deux points distincts, regarder le signe du terme supplémentaire qui apparaît dans la forte convexité.

#### Solution

Par hypothèse, il existe $\alpha>0$ tel que
$$f(u)\ge f(v)+\langle\nabla f(v)\mid u-v\rangle+\alpha\|u-v\|^2.$$
Si $u\ne v$, le dernier terme est strictement positif. La valeur de $f(u)$ est donc strictement supérieure à la seule partie affine. C’est la définition de la **stricte convexité**.

### Q26
> [!INDICATION]
> Calculer exactement l’écart au plan tangent pour le carré de la norme, en écrivant $u=v+(u-v)$.

#### Solution

Pour $f(x,y)=x^2+y^2$, on a $\nabla f(v)=2v$. L’identité de Q1 appliquée à la somme $v+(u-v)$ donne
$$\|u\|^2=\|v\|^2+2\langle v\mid u-v\rangle+\|u-v\|^2.$$
L’écart entre $f(u)$ et la partie affine en $v$ vaut **exactement** $\|u-v\|^2$. Il majore donc $\alpha\|u-v\|^2$ pour tout couple dès que $0<\alpha\le 1$.

Réciproquement, en prenant deux points distincts, on peut diviser la condition par $\|u-v\|^2>0$, ce qui impose $\alpha\le 1$. **Les paramètres admissibles sont exactement ceux de $]0,1]$.**

### Q27
> [!INDICATION]
> Minorer séparément le produit scalaire et le terme quadratique dans la définition. Les deux minorations demandent-elles le même sens de comparaison pour $\|u-v\|$ ?

#### Solution

Cauchy-Schwarz fournit une borne inférieure pour le terme qui pourrait être négatif :
$$\langle\nabla f(v)\mid u-v\rangle\ge-\|\nabla f(v)\|\,\|u-v\|.$$
Ici le coefficient de $\|u-v\|$ est négatif ou nul. On peut donc **majorer** cette norme par $\|u\|+\|v\|$ pour obtenir une borne inférieure du produit.

Dans le terme $\alpha\|u-v\|^2$, au contraire, le coefficient est positif. On **minore** la norme à l’aide de Q4 :
$$\|u-v\|\ge \big|\,\|u\|-\|v\|\,\big|.$$
Les deux membres sont positifs ou nuls, si bien que l’on peut les élever au carré. L’inégalité de forte convexité devient alors
$$\boxed{f(u)\ge f(v)-\|\nabla f(v)\|(\|u\|+\|v\|)+\alpha(\|u\|-\|v\|)^2}$$

> [!PIEGE]
> Avant de passer au carré, il faut la **valeur absolue** de la différence des normes, ou un traitement des deux ordres possibles. Une minoration par un nombre négatif ne se met pas au carré.

### Q28
> [!INDICATION]
> Dans Q27, choisir un point de référence qui reste fixe lorsque $\|u\|$ croît.

> [!INDICATION]
> Une fois le comportement à l’infini établi, distinguer le théorème d’existence de ceux qui donnent la caractérisation et l’unicité.

#### Solution

Prenons $v=0$. Q27 fournit une fonction minorante qui ne dépend plus de $u$ que par sa norme :
$$f(u)\ge\alpha\|u\|^2-\|\nabla f(0)\|\|u\|+f(0).$$
À l’infini, le terme quadratique de coefficient strictement positif domine le terme linéaire. La fonction $f$ tend donc vers $+\infty$ lorsque $\|u\|\to+\infty$. Elle est continue puisqu’elle est de classe $C^1$, d’où sa coercivité.

On peut maintenant séparer les conclusions :

1. **Existence.** Par Q13, il existe un point $u_*$ de minimum.
2. **Nécessité.** Ce point vérifie $\nabla f(u_*)=0$ par Q6.
3. **Suffisance et unicité.** La forte convexité entraîne la stricte convexité par Q25. D’après Q22, tout point critique réalise le minimum, et aucun autre point ne peut avoir la même valeur.

Ainsi **l’unique minimiseur est l’unique solution de l’équation $\nabla f(u)=0$.**

## Partie C – Cas particulier des fonctions quadratiques

On représente maintenant les vecteurs par des colonnes. Le produit scalaire $\langle u\mid v\rangle$ s’écrit $u^{\mathsf T}v$. L’objectif est double : déterminer la convexité sans étudier séparément tous les plans tangents, puis trouver **tous** les minimiseurs, même quand la matrice n’est pas inversible.

### Q29
> [!INDICATION]
> Développer la forme associée à une matrice symétrique générale. Combien de fois y voit-on le coefficient hors diagonale avant de multiplier par $1/2$ ?

#### Solution

Pour une matrice symétrique ayant $a,c$ sur la diagonale et $b$ hors diagonale, on a
$$\tfrac12\langle Mu\mid u\rangle=\tfrac a2 x^2+bxy+\tfrac c2 y^2.$$
L’identification avec $\alpha x^2+\beta xy+\gamma y^2$ donne donc
$$M=\begin{pmatrix}2\alpha&\beta\\ \beta&2\gamma\end{pmatrix}.$$
Dans la représentation de $f$, le terme linéaire est **$-\langle n\mid u\rangle$**. Pour retrouver $+\delta x+\varepsilon y$, il faut donc prendre
$$n=\begin{pmatrix}-\delta\\-\varepsilon\end{pmatrix}.$$
Le terme constant $k$ est inchangé.

### Q30
> [!INDICATION]
> Dériver la forme polynomiale en coordonnées, puis reconnaître les deux lignes d’un produit matriciel.

#### Solution

Avec les lettres de l’énoncé, la partie linéaire de $f$ est $-dx-ey$. La partie quadratique est celle développée en Q29. Une fonction polynomiale est de classe $C^1$ ; la dérivation des monômes donne
$$
\begin{aligned}
\partial_x f(x,y)&=ax+by-d,\\
\partial_y f(x,y)&=bx+cy-e.
\end{aligned}
$$
Les termes de degré un dans ces dérivées forment la colonne $Mu$, et les termes constants la colonne $-n$. Ainsi
$$\boxed{\nabla f(u)=Mu-n}$$

### Q31
> [!INDICATION]
> Transposer le produit $Mu$ dans l’écriture matricielle du produit scalaire. À quel moment la symétrie de la matrice intervient-elle ?

#### Solution

Pour des colonnes réelles, la transposition donne
$$
\begin{aligned}
\langle Mu\mid v\rangle&=(Mu)^{\mathsf T}v\\
&=u^{\mathsf T}M^{\mathsf T}v\\
&=u^{\mathsf T}Mv.
\end{aligned}
$$
La dernière égalité utilise $M^{\mathsf T}=M$. Le dernier scalaire est $\langle u\mid Mv\rangle$, ou encore $\langle Mv\mid u\rangle$ par symétrie du produit scalaire. On peut donc **transférer la matrice d’un argument à l’autre**.

### Q32
> [!INDICATION]
> Remplacer $u$ par $v+x$, puis classer les termes selon leur degré par rapport au déplacement $x$. Penser à Q31 pour les termes croisés.

#### Solution

La bilinéarité fournit un terme en $v$ seul, deux termes croisés et un terme en $x$ seul :
$$\langle M(v+x)\mid v+x\rangle=\langle Mv\mid v\rangle+\langle Mv\mid x\rangle+\langle Mx\mid v\rangle+\langle Mx\mid x\rangle.$$
Dans $f(v+x)-f(v)$, le terme en $v$ seul disparaît. Q31 rend les deux termes croisés égaux, ce qui compense le coefficient $1/2$ devant leur somme. Il faut encore ajouter la variation du terme linéaire, à savoir $-\langle n\mid x\rangle$. On obtient
$$
\begin{aligned}
f(v+x)-f(v)&=\langle Mv-n\mid x\rangle+\tfrac12\langle Mx\mid x\rangle\\
&=\langle\nabla f(v)\mid x\rangle+\tfrac12\langle Mx\mid x\rangle.
\end{aligned}
$$

> [!METHODE]
> Cette formule est **exacte**, même pour de grands déplacements : après soustraction de la partie affine, il reste un terme quadratique qui ne dépend pas du point de départ $v$.

### Q33
> [!INDICATION]
> Poser $u=v+x$ dans les trois définitions de convexité. Quel terme subsiste de chaque côté après soustraction de la partie affine ?

#### Solution

Pour tous $v,x$, Q32 donne
$$f(v+x)-f(v)-\langle\nabla f(v)\mid x\rangle=\tfrac12\langle Mx\mid x\rangle.$$
Tester tous les couples $(u,v)$ revient à tester tous les déplacements $x$ depuis tous les points $v$. Le membre de droite ne dépend ici que de $x$.

- Pour la **convexité**, il doit être positif ou nul pour tout $x$. C’est exactement la positivité de $M$.
- Pour la **stricte convexité**, il doit être strictement positif lorsque $u\ne v$, donc pour tout $x\ne 0$. C’est exactement la stricte positivité de $M$.
- Pour la **$\alpha$-forte convexité**, la comparaison porte sur $\alpha\|x\|^2$. Elle équivaut à
$$\forall x\ne 0,\qquad \langle Mx\mid x\rangle\ge 2\alpha\|x\|^2.$$

Dans le dernier cas, $x=0$ donne automatiquement l’égalité. Les trois critères sont **nécessaires et suffisants** : tout déplacement peut notamment être testé à partir de $v=0$, et, inversement, un critère vérifié pour tout déplacement donne l’inégalité demandée en tout point de départ.

### Q34
> [!INDICATION]
> Identifier le théorème de diagonalisation qui permet de choisir des vecteurs propres non seulement indépendants mais orthonormés.

#### Solution

La matrice $M$ est **réelle et symétrique**. Le théorème spectral donne une base orthonormée $(p_1,p_2)$ de vecteurs propres de $M$, associée à des valeurs propres réelles $\lambda_1,\lambda_2$. Plaçons ces deux colonnes dans $P$ et posons
$$D=\begin{pmatrix}\lambda_1&0\\0&\lambda_2\end{pmatrix}.$$
Les équations propres donnent $MP=PD$. Les colonnes de $P$ étant orthonormées, $P$ est orthogonale et son inverse est sa transposée. Ainsi **$M=PDP^{-1}$** avec les propriétés imposées.

### Q35
> [!INDICATION]
> Calculer la forme quadratique dans la base de Q34. Pour la nécessité, choisir des vecteurs qui ne testent qu’une seule valeur propre à la fois.

#### Solution

Écrivons $x=Py$, où $y$ est la colonne des coordonnées dans la base de vecteurs propres. Puisque $P$ conserve le produit scalaire,
$$
\begin{aligned}
\langle Mx\mid x\rangle&=\langle PDy\mid Py\rangle\\
&=\langle Dy\mid y\rangle\\
&=\lambda_1y_1^2+\lambda_2y_2^2.
\end{aligned}
$$
Si les valeurs propres sont positives ou nulles, chaque terme est positif ou nul. Q33 donne alors la convexité de $f$. Inversement, si $f$ est convexe, cette somme doit être positive ou nulle pour tout $y$. Prendre successivement les deux vecteurs de la base canonique pour $y$ donne $\lambda_1\ge0$ puis $\lambda_2\ge0$.

Ici **« valeurs propres positives » se comprend au sens large** : une valeur propre nulle n’interdit pas la convexité.

### Q36
> [!INDICATION]
> Pour obtenir une borne qui ne dépende pas de la direction, comparer les deux coefficients de la somme de carrés de Q35.

> [!INDICATION]
> Pour fermer la chaîne d’équivalences, réutiliser une implication déjà démontrée pour des fonctions quelconques.

#### Solution

Si $f$ est strictement convexe, la forme quadratique est strictement positive sur tout vecteur non nul. En prenant pour $x$ le vecteur propre unitaire $p_i$, sa valeur est $\lambda_i$, d’où $\lambda_i>0$ pour chaque $i$.

Supposons maintenant les deux valeurs propres strictement positives. Leur minimum $\lambda_{\min}$ est strictement positif et
$$
\begin{aligned}
\langle Mx\mid x\rangle&\ge \lambda_{\min}(y_1^2+y_2^2)\\
&=\lambda_{\min}\|x\|^2,
\end{aligned}
$$
car le changement de base est orthogonal. Q33 donne la forte convexité avec $\alpha=\lambda_{\min}/2$. Enfin Q25 assure qu’une fonction fortement convexe est strictement convexe. Les trois propriétés sont ainsi équivalentes.

**Complément.** Pour une telle matrice, $\lambda_{\min}/2$ est le **plus grand** paramètre de forte convexité admissible : sur le vecteur propre unitaire associé à $\lambda_{\min}$, le critère de Q33 impose $2\alpha\le\lambda_{\min}$.

### Q37
> [!INDICATION]
> Utiliser la somme et le produit des deux valeurs propres réelles. Traiter explicitement le cas où leur produit est nul.

#### Solution

Posons $T=\operatorname{tr}(M)$ et $p=\det(M)$. Le polynôme caractéristique est $X^2-TX+p$ : la somme des valeurs propres vaut $T$ et leur produit vaut $p$.

- Pour $p<0$, les valeurs propres sont de signes opposés.
- Pour $p>0$, elles sont toutes deux non nulles et de même signe ; leur somme indique lequel.
- Pour $p=0$, l’une est nulle et l’autre vaut $T$, ce qui inclut le cas de deux valeurs propres nulles.

Il s’ensuit qu’elles sont toutes deux positives ou nulles exactement pour $T\ge0$ et $p\ge0$, et toutes deux strictement positives exactement pour $T>0$ et $p>0$. Par Q35 et Q36,
$$\boxed{f\text{ convexe}\ \Longleftrightarrow\ \operatorname{tr}(M)\ge0\ \text{et}\ \det(M)\ge0}$$
$$\boxed{f\text{ strictement ou fortement convexe}\ \Longleftrightarrow\ \operatorname{tr}(M)>0\ \text{et}\ \det(M)>0}$$

### Q38
> [!INDICATION]
> En un minimiseur éventuel, que deviennent le gradient et l’identité de Q32 ? Cela impose-t-il une condition sur la matrice même si la convexité n’est pas supposée ?

> [!INDICATION]
> Après le test sur la trace et le déterminant, considérer le système linéaire sans supposer d’emblée que sa matrice est inversible.

#### Solution

Si $u_*$ réalise le minimum, Q6 et Q30 imposent $Mu_*=n$. Pour tout déplacement $x$, Q32 donne alors
$$\tfrac12\langle Mx\mid x\rangle=f(u_*+x)-f(u_*)\ge0.$$
L’existence d’un minimiseur impose donc que $M$ soit positive. Si le test de Q37 échoue, il est inutile de résoudre le système : **aucun** de ses éventuels points critiques ne peut être un minimiseur.

Si le test réussit, $f$ est convexe. D’après Q22, toute solution de $Mu=n$ réalise le minimum, et Q6 assure qu’on les a ainsi toutes trouvées. Voici la méthode complète, avec $T=\operatorname{tr}(M)$ et $p=\det(M)$ :

- Si $T<0$ ou $p<0$, l’ensemble des minimiseurs est vide.
- Si $T>0$ et $p>0$, l’unique minimiseur est l’unique solution de $Mu=n$.
- Si $T>0$ et $p=0$, les minimiseurs forment une droite lorsque le système est compatible. Sinon, l’ensemble est vide.
- Si $T=0$ et $p=0$, tout point de $\mathbb R^2$ convient lorsque $n=0$. Sinon, l’ensemble est vide.

Dans l’avant-dernier cas, la matrice est de rang un. Dans le dernier, ses deux valeurs propres sont nulles et elle est diagonalisable, donc $M=0$. Le cas $T=0$ avec $p>0$ ne peut pas se présenter pour deux valeurs propres réelles.

> [!PIEGE]
> Un déterminant nul n’est pas à lui seul un motif de rejet : une fonction quadratique peut avoir toute une droite de points de minimum.

## Partie D – Recherche approchée de minimum par une méthode de descente de gradient

Ici $M>0$ désigne une **constante de Lipschitz du gradient**, et non la matrice de la partie C. On n’essaie plus de calculer $u_*$ : on compare la distance à ce point avant et après une mise à jour.

### Q39
> [!INDICATION]
> Utiliser Q21 en écriture vectorielle. Une fois la norme du déplacement fixée, quel terme reste à minimiser ?

> [!INDICATION]
> Chercher quand la borne inférieure de Cauchy-Schwarz est atteinte.

#### Solution

Notons $g_n=\nabla f(u_n)$. La hauteur du plan tangent en $u_n$ est
$$\boxed{z(u)=f(u_n)+\langle g_n\mid u-u_n\rangle}$$
Pour un déplacement $rw$ de longueur $r$, avec $r>0$ fixé et $w$ unitaire, cette hauteur devient $f(u_n)+r\langle g_n\mid w\rangle$. Or l’inégalité de Cauchy-Schwarz donne, pour ce vecteur unitaire, $\langle g_n\mid w\rangle\ge-\|g_n\|$.

Si $g_n\ne 0$, la borne inférieure est atteinte lorsque $w$ est colinéaire à $g_n$ et de sens opposé. La condition de norme impose alors
$$\boxed{w=-g_n/\|g_n\|}$$
La hauteur minimale sur le cercle considéré est $f(u_n)-r\|g_n\|$. Si le gradient est nul, le plan est horizontal et toutes les directions donnent la même hauteur.

> [!PIEGE]
> C’est la hauteur **du plan tangent** que l’on vient de minimiser. L’argument donne la direction de descente au premier ordre ; il ne dit pas que tout pas, aussi grand soit-il, fait décroître $f$.

### Q40
> [!INDICATION]
> Que ferait la mise à jour de descente si on la faisait partir de $u_*$ lui-même ?

#### Solution

Le minimiseur est critique par Q6. Par conséquent, la mise à jour laisse ce point fixe : $u_*-\rho\nabla f(u_*)=u_*$. On peut soustraire cette égalité à la relation de récurrence, sous la forme
$$
\begin{aligned}
u_{n+1}-u_*&=(u_n-\rho\nabla f(u_n))-(u_*-\rho\nabla f(u_*))\\
&=(u_n-u_*)-\rho(\nabla f(u_n)-\nabla f(u_*)).
\end{aligned}
$$
L’intérêt de garder $\nabla f(u_*)$ dans la formule, bien qu’il soit nul, est de faire apparaître une **différence de gradients**.

### Q41
> [!INDICATION]
> Appliquer la définition de la forte convexité dans les deux sens. Choisir l’opération qui élimine les valeurs de $f$ sans éliminer les gradients.

#### Solution

Notons $d=u-v$. En écrivant successivement la forte convexité avec point de tangence $v$, puis avec point de tangence $u$, on trouve
$$
\begin{aligned}
f(u)-f(v)&\ge \langle\nabla f(v)\mid d\rangle+\alpha\|d\|^2,\\
f(v)-f(u)&\ge -\langle\nabla f(u)\mid d\rangle+\alpha\|d\|^2.
\end{aligned}
$$
Les membres de gauche s’annulent par addition. Les contributions quadratiques, elles, sont toutes deux de même signe. En réarrangeant,
$$\boxed{\langle\nabla f(u)-\nabla f(v)\mid u-v\rangle\ge 2\alpha\|u-v\|^2}$$

> [!METHODE]
> Quand une hypothèse compare le graphe d’une fonction à son plan tangent et qu’on vise une propriété de son gradient, échanger le point d’évaluation et le point de tangence. Ici, cette symétrisation explique le facteur $2$.

### Q42
> [!INDICATION]
> Développer le carré de la norme dans Q40. Associer le terme croisé à Q41 et le dernier carré à l’hypothèse de Lipschitz.

#### Solution

Posons $e_n=u_n-u_*$ et $h_n=\nabla f(u_n)-\nabla f(u_*)$. Q40 s’écrit $e_{n+1}=e_n-\rho h_n$. Le développement exact est
$$\|e_{n+1}\|^2=\|e_n\|^2-2\rho\langle h_n\mid e_n\rangle+\rho^2\|h_n\|^2.$$
Pour **majorer** ce membre de droite, on doit **minorer** le produit scalaire, car son coefficient est $-2\rho<0$. Q41 donne $\langle h_n\mid e_n\rangle\ge2\alpha\|e_n\|^2$. Pour le dernier terme, le signe est positif : on majore $\|h_n\|$ par $M\|e_n\|$ en appliquant l’hypothèse de Lipschitz aux points $u_n,u_*$. Le bilan est
$$\boxed{\|e_{n+1}\|^2\le (1-4\alpha\rho+M^2\rho^2)\|e_n\|^2}$$
Le terme linéaire en $\rho$ améliore la borne, tandis que le terme quadratique l’augmente : le choix du pas doit les départager.

### Q43
> [!INDICATION]
> Mettre le trinôme sous forme canonique pour localiser son minimum.

> [!INDICATION]
> Pour connaître le signe de la valeur minimale, utiliser Q42 pour ce choix du pas. Le point initial peut être choisi librement.

#### Solution

Le coefficient dominant $M^2$ est strictement positif et
$$t(\rho)=M^2\left(\rho-\frac{2\alpha}{M^2}\right)^2+1-\frac{4\alpha^2}{M^2}.$$
Le minimum est donc atteint pour $\rho_0=2\alpha/M^2>0$, et vaut $1-4\alpha^2/M^2$.

Q42 est valable pour tout pas positif, en particulier pour $\rho_0$. Appliquons-la au rang $0$ en choisissant un point initial **différent de $u_*$**. Le membre de gauche est positif ou nul et le facteur $\|u_0-u_*\|^2$ du membre de droite est strictement positif. Cela impose $t(\rho_0)\ge0$. On en déduit $4\alpha^2\le M^2$, soit
$$\boxed{\alpha\le M/2}$$

**Autre vérification.** Pour $u\ne v$, Q41 minore $\langle\nabla f(u)-\nabla f(v)\mid u-v\rangle$ par $2\alpha\|u-v\|^2$. Cauchy-Schwarz puis l’hypothèse de Lipschitz majorent ce même produit scalaire par $M\|u-v\|^2$. Diviser par $\|u-v\|^2$ redonne la compatibilité des deux constantes.

### Q44
> [!INDICATION]
> Factoriser la différence entre $t(\rho)$ et $1$. Pour conclure sur les distances et non sur leurs carrés, choisir le facteur géométrique correspondant.

#### Solution

La valeur minimale du trinôme est positive ou nulle d’après Q43 : il en est de même de $t(\rho)$ pour tout $\rho$. D’autre part,
$$t(\rho)-1=\rho(M^2\rho-4\alpha).$$
Pour $0<\rho<4\alpha/M^2$, le premier facteur est positif et le second strictement négatif. On obtient donc **$0\le t(\rho)<1$**.

Définissons $k=\sqrt{t(\rho)}\in[0,1[$. Prendre les racines dans Q42 donne $\|e_{n+1}\|\le k\|e_n\|$. Au rang $0$ on part de la distance $\|e_0\|$ ; chaque itération multiplie son majorant par $k$. Par récurrence,
$$\boxed{\|u_n-u_*\|\le k^n\|u_0-u_*\|}$$
Si $0<k<1$, le membre de droite tend vers zéro. Si $k=0$, l’erreur est nulle dès le rang $1$ et le reste. Dans les deux cas, la convergence vers l’unique minimiseur est établie pour tout point initial.

> [!METHODE]
> L’intervalle de pas obtenu est **suffisant**. Le pas $2\alpha/M^2$ minimise le facteur garanti par cette preuve, pas nécessairement le nombre d’itérations pour une fonction particulière.

## Bilan

- **Existence et caractérisation se prouvent séparément.** La coercivité permet de travailler sur un ensemble fermé et borné. L’annulation du gradient est nécessaire à un minimum sans contrainte ; c’est l’inégalité de convexité qui la rend suffisante.
- **L’écart au plan tangent est la quantité à calculer.** Positif ou nul, il prouve la convexité ; strictement positif hors du contact, il assure l’unicité d’un minimum éventuel ; minoré par un multiple strictement positif du carré du déplacement, il donne la forte convexité et donc aussi l’existence.
- **Pour une quadratique, le calcul est exact.** La matrice détermine le signe de l’écart, tandis que le terme linéaire intervient dans l’équation $Mu=n$. Tester la première sans oublier de résoudre la seconde évite les erreurs en cas de matrice singulière.
- **Pour une itération, travailler sur l’erreur.** Soustraire l’équation du point fixe, développer un carré de norme, puis distinguer les termes à minorer de ceux à majorer. Une fois le facteur de contraction identifié, la récurrence donne le contrôle à tout rang.

Les trois preuves à savoir refaire sans indication sont le passage du minimum sur $A$ au minimum global (Q8–Q13), le critère spectral des quadratiques (Q32–Q36) et la majoration de l’erreur d’une itération (Q40–Q44).
