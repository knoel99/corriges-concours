# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 2, jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/83ea9645b0acddac4c03a0c664f45b7d6a86c27e#diff-24f50faa6c7c29323321e4be515a17c0f6bcb08450d4a55f354f59783d6220ea) |

## Présentation du sujet

L'épreuve (sujet 23MATJ2NC1, Nouvelle-Calédonie, jour 2) dure quatre heures. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Le sujet comporte quatre exercices indépendants notés chacun sur cinq points, que l'on peut traiter dans n'importe quel ordre.

- **Exercice 1 — géométrie dans l'espace.** Dans un cube d'arête 1, K est le milieu de [HG]. On calcule d'abord le volume du tétraèdre FGCK avec une base simple, le triangle rectangle FGC. On détermine ensuite le plan (CFK) par un vecteur normal, la droite orthogonale à ce plan passant par G et le projeté orthogonal L de G. La dernière question exprime le même volume avec la base CFK et la hauteur LG, ce qui donne l'aire du triangle CFK.
- **Exercice 2 — analyse.** Étude de $f:x\mapsto x\mathrm{e}^{-x}$ sur $[0\,;+\infty[$ : asymptote, dérivée, variations, nombre de solutions d'une équation, convexité. La question 6 étudie l'ordonnée à l'origine $g(a)$ de la tangente au point d'abscisse $a$, et relie son maximum au point d'inflexion de la courbe.
- **Exercice 3 — suites.** La suite est définie par $u_0=0$ et $u_{n+1}=f(u_n)$, où $f$ est strictement croissante. On calcule des termes, on complète une fonction Python, on démontre par récurrence que la suite est décroissante et minorée, puis une suite auxiliaire arithmétique donne une formule explicite et la limite.
- **Exercice 4 — probabilités, QCM.** Cinq questions sans justification demandée : probabilité conditionnelle et probabilité d'une réunion lues dans un tableau croisé, événements indépendants, événement contraire, répétition d'épreuves indépendantes.

**Notions du programme mobilisées.** Produit scalaire dans un repère orthonormé, vecteur normal, équation cartésienne d'un plan, représentation paramétrique d'une droite, projeté orthogonal. Croissances comparées, dérivation d'un produit et d'un quotient, corollaire du théorème des valeurs intermédiaires, convexité, point d'inflexion, équation de tangente. Raisonnement par récurrence, théorème de convergence monotone, suites arithmétiques. Probabilités conditionnelles, indépendance, événement contraire.

**Difficulté.** Le sujet est classique et progressif : il récompense la rigueur plus que l'astuce. Trois passages demandent plus d'attention :

- la question 4 de l'exercice 2, où $\frac{367}{1000}$ est très proche du maximum $\mathrm{e}^{-1}\approx 0{,}3679$ : un simple tracé ne suffit pas, il faut raisonner sur les variations ;
- la question 6.c de l'exercice 2, qui relie deux études : les variations de $g$ et la convexité de $f$ ;
- la question 6 de l'exercice 1, où il faut reconnaître que LG est une hauteur du tétraèdre déjà étudié.

**Questions à ne pas laisser passer.** Exercice 1 : questions 1 à 5. Exercice 2 : questions 1, 2, 3, 5, 6.a et 6.b. Exercice 3 : questions 1, 2, 3, 5 et 6.a. Exercice 4 : les cinq questions, qui se règlent chacune en une ou deux lignes de brouillon.

**Gestion du temps.** Prévoir environ 55 minutes pour chacun des trois premiers exercices et 25 minutes pour le QCM. Il reste environ 50 minutes pour revenir sur une question délicate et relire. L'énoncé précise que les traces de recherche, même incomplètes ou infructueuses, sont valorisées : une démarche bien engagée en 6.c de l'exercice 2 rapporte des points même inachevée.

## Exercice 1 — Géométrie dans l'espace : un tétraèdre dans le cube

L'exercice calcule de deux façons le volume d'un même tétraèdre, FGCK. Avec la base FGC, la hauteur KG se lit sur le cube (question 2). Avec la base CFK, la hauteur est LG, où L est le projeté orthogonal de G sur le plan (CFK) (questions 3 à 5). En égalant les deux expressions du volume, on obtient l'aire de CFK (question 6).

**Rappels de cours.**

Dans un repère orthonormé, le produit scalaire de $\vec{u}(x\,;y\,;z)$ et de $\vec{v}(x'\,;y'\,;z')$ vaut $xx'+yy'+zz'$. La norme de $\vec{u}$ vaut $\sqrt{x^2+y^2+z^2}$.

Trois points définissent un plan si, et seulement si, ils ne sont pas alignés, c'est-à-dire si deux des vecteurs qu'ils déterminent ne sont pas colinéaires.

Un vecteur non nul est normal à un plan s'il est orthogonal à deux vecteurs non colinéaires de ce plan. Si $\vec{n}(a\,;b\,;c)$ est normal à un plan, ce plan admet une équation de la forme $ax+by+cz+d=0$, où $d$ est un réel.

Une droite orthogonale à un plan est dirigée par tout vecteur normal à ce plan. La droite passant par $M_0(x_0\,;y_0\,;z_0)$ et dirigée par $\vec{u}(\alpha\,;\beta\,;\gamma)$ admet la représentation paramétrique suivante, où $t$ décrit $\mathbb{R}$ :

$$
\begin{cases}
x=x_0+\alpha t \\
y=y_0+\beta t \\
z=z_0+\gamma t
\end{cases}
$$

Le projeté orthogonal d'un point M sur un plan est l'intersection de ce plan avec la droite passant par M qui lui est orthogonale. La distance de M au plan est la distance de M à ce projeté.

Le volume d'un tétraèdre vaut $\frac{1}{3}\mathcal{B}\times h$, où $\mathcal{B}$ est l'aire d'une face prise comme base et $h$ la hauteur relative à cette face. N'importe quelle face peut servir de base.

### Q1

> [!INDICATION]
> Trois points définissent un plan dès qu'ils ne sont pas alignés. Comment traduire cette condition avec deux vecteurs ?

> [!INDICATION]
> Lire les coordonnées en respectant l'ordre des vecteurs du repère : la première coordonnée se mesure le long de $\overrightarrow{AD}$, la deuxième le long de $\overrightarrow{AB}$.

#### Solution

Dans le repère $(A\,;\overrightarrow{AD},\overrightarrow{AB},\overrightarrow{AE})$, un point M a pour coordonnées $(x\,;y\,;z)$ lorsque $\overrightarrow{AM}=x\,\overrightarrow{AD}+y\,\overrightarrow{AB}+z\,\overrightarrow{AE}$. Par exemple, $\overrightarrow{AC}=\overrightarrow{AD}+\overrightarrow{AB}$ et $\overrightarrow{AF}=\overrightarrow{AB}+\overrightarrow{AE}$. Le point K, milieu de [HG], a pour coordonnées les moyennes de celles de H et de G. On obtient :

$$
\begin{array}{c|ccccccccc}
\text{Point} & A & B & C & D & E & F & G & H & K \\
\hline
\text{Abscisse} & 0 & 0 & 1 & 1 & 0 & 0 & 1 & 1 & 1 \\
\text{Ordonnée} & 0 & 1 & 1 & 0 & 0 & 1 & 1 & 0 & \frac{1}{2} \\
\text{Cote} & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 1 & 1
\end{array}
$$

On en déduit les coordonnées de deux vecteurs d'origine C :

$$
\overrightarrow{CF}\begin{pmatrix}-1\\0\\1\end{pmatrix}
$$

$$
\overrightarrow{CK}\begin{pmatrix}0\\-\frac{1}{2}\\1\end{pmatrix}
$$

Supposons qu'il existe un réel $k$ tel que $\overrightarrow{CK}=k\,\overrightarrow{CF}$. Les premières coordonnées donnent $0=k\times(-1)$, donc $k=0$. Les troisièmes coordonnées donnent alors $1=k\times 1$, soit $1=0$ : c'est absurde.

Les vecteurs $\overrightarrow{CF}$ et $\overrightarrow{CK}$ ne sont donc pas colinéaires. Les points C, F et K ne sont pas alignés : **ils définissent un plan.**

> [!METHODE]
> Pour établir que deux vecteurs non nuls ne sont pas colinéaires, chercher une coordonnée nulle pour l'un et non nulle pour l'autre. Le coefficient de colinéarité serait alors nul, ce qui est impossible pour un vecteur non nul.

> [!PIEGE]
> L'ordre des vecteurs du repère n'est pas l'ordre alphabétique : l'abscisse se lit selon $\overrightarrow{AD}$ et l'ordonnée selon $\overrightarrow{AB}$, comme sur la figure où l'axe des abscisses porte (AD). En intervertissant les deux premières coordonnées, on trouverait F(1 ; 0 ; 1) au lieu de F(0 ; 1 ; 1), et le vecteur $\vec{n}$ de la question 3 ne serait plus normal au plan obtenu.

### Q2

> [!INDICATION]
> **a.** Repérer sur la figure la position de K sur l'arête [HG].

> [!INDICATION]
> **b.** Dans quelle face du cube se trouve le triangle FGC ? Quel est son angle en G ?

> [!INDICATION]
> **c.** Prendre FGC comme base. Chercher la droite passant par K qui est perpendiculaire au plan de cette base, et justifier cette perpendicularité.

#### Solution

**a.** Le point K est le milieu de l'arête [HG], de longueur 1, et [GF] et [GC] sont des arêtes du cube. Sans justification demandée : $KG=\dfrac{1}{2}$, $GF=1$ et $GC=1$.

**b.** Le triangle FGC est contenu dans la face BCGF, qui est un carré. Ses côtés [GF] et [GC] sont perpendiculaires : le triangle est rectangle en G. Son aire est le demi-produit des côtés de l'angle droit :

$$
\begin{aligned}
\mathcal{A}_{FGC} &= \frac{GF\times GC}{2} \\
&= \boxed{\frac{1}{2}}
\end{aligned}
$$

**c.** Trois arêtes du cube partent de G : [GH], [GF] et [GC]. Elles sont deux à deux orthogonales. La droite (KG), qui est la droite (HG) puisque K appartient à [HG], est donc orthogonale aux deux droites sécantes (GF) et (GC) du plan (FGC). Elle est par conséquent orthogonale à ce plan.

Le point G est ainsi le projeté orthogonal de K sur le plan (FGC). En prenant le triangle FGC pour base, la hauteur correspondante du tétraèdre FGCK est KG :

$$
\begin{aligned}
V &= \frac{1}{3}\,\mathcal{A}_{FGC}\times KG \\
&= \frac{1}{3}\times\frac{1}{2}\times\frac{1}{2} \\
&= \boxed{\frac{1}{12}}
\end{aligned}
$$

Le volume du tétraèdre FGCK vaut $\dfrac{1}{12}$ unité de volume. En coordonnées, on retrouve cette hauteur : F, G et C ont pour ordonnée 1, donc le plan (FGC) a pour équation $y=1$, et K, d'ordonnée $\frac{1}{2}$, est à la distance $\frac{1}{2}$ de ce plan.

> [!METHODE]
> Quand trois arêtes d'un tétraèdre issues d'un même sommet sont deux à deux orthogonales, comme ici [GF], [GC] et [GK], on prend pour base le triangle rectangle formé par deux d'entre elles et pour hauteur la troisième. Le volume vaut alors le produit des trois longueurs divisé par 6.

> [!PIEGE]
> Deux oublis fréquents : le facteur $\frac{1}{3}$ du volume d'un tétraèdre, et la justification de la hauteur. Il faut dire pourquoi (KG) est orthogonale au plan de la base, en citant deux droites sécantes de ce plan.

### Q3

> [!INDICATION]
> **a.** Deux vecteurs non colinéaires du plan (CFK) sont déjà connus. Quels produits scalaires faut-il calculer ?

> [!INDICATION]
> **b.** Les coordonnées d'un vecteur normal fournissent les coefficients de $x$, $y$ et $z$. La constante se détermine avec un point du plan.

#### Solution

**a.** Le repère étant orthonormé, les produits scalaires se calculent avec les coordonnées :

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{CF} &= 1\times(-1)+2\times 0+1\times 1 \\
&= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{CK} &= 1\times 0+2\times\left(-\frac{1}{2}\right)+1\times 1 \\
&= 0
\end{aligned}
$$

Le vecteur $\vec{n}$ est non nul. Il est orthogonal à $\overrightarrow{CF}$ et à $\overrightarrow{CK}$, deux vecteurs non colinéaires du plan (CFK) d'après la question 1. **Le vecteur $\vec{n}$ est donc normal au plan (CFK).**

**b.** Comme $\vec{n}(1\,;2\,;1)$ est normal au plan (CFK), ce plan admet une équation de la forme $x+2y+z+d=0$, où $d$ est un réel. Le point C(1 ; 1 ; 0) appartient au plan, donc :

$$
1+2\times 1+0+d=0
$$

d'où $d=-3$. Une équation cartésienne du plan (CFK) est :

$$
\boxed{x+2y+z-3=0}
$$

Les points F(0 ; 1 ; 1) et K(1 ; 1/2 ; 1) vérifient aussi cette équation : $0+2+1-3=0$ et $1+1+1-3=0$.

> [!PIEGE]
> Un seul produit scalaire nul ne suffit pas : un vecteur orthogonal à une seule direction du plan n'est pas forcément normal au plan. Il faut deux vecteurs non colinéaires du plan, ce que la question 1 a établi.

> [!METHODE]
> Après avoir obtenu une équation de plan, vérifier qu'elle est satisfaite par les trois points qui le définissent. Ce contrôle prend quelques secondes et détecte la plupart des erreurs de coordonnées.

### Q4

> [!INDICATION]
> Quel vecteur dirige une droite orthogonale à un plan ?

> [!INDICATION]
> Écrire qu'un point M appartient à Δ si, et seulement si, le vecteur $\overrightarrow{GM}$ est colinéaire à ce vecteur directeur.

#### Solution

La droite Δ est orthogonale au plan (CFK) : elle est dirigée par tout vecteur normal à ce plan, en particulier par $\vec{n}(1\,;2\,;1)$. Elle passe par G(1 ; 1 ; 1).

Soit $M(x\,;y\,;z)$ un point de l'espace. Il appartient à Δ si, et seulement si, il existe un réel $t$ tel que $\overrightarrow{GM}=t\,\vec{n}$. En coordonnées, cette égalité s'écrit :

$$
\begin{cases}
x-1=t \\
y-1=2t \\
z-1=t
\end{cases}
$$

Une représentation paramétrique de la droite Δ est donc, avec $t\in\mathbb{R}$ :

$$
\boxed{\begin{cases}
x=1+t \\
y=1+2t \\
z=1+t
\end{cases}}
$$

Pour $t=0$, on retrouve le point G ; les coefficients de $t$ sont les coordonnées de $\vec{n}$.

> [!PIEGE]
> Une droite admet une infinité de représentations paramétriques. Pour démontrer que le système proposé en est une, il suffit d'établir qu'il décrit la droite passant par G et dirigée par un vecteur normal au plan, comme ci-dessus.

### Q5

> [!INDICATION]
> **a.** Un point de Δ a des coordonnées qui dépendent d'un paramètre $t$. Quelle équation ce paramètre doit-il vérifier pour que le point soit aussi dans le plan ?

> [!INDICATION]
> **b.** Calculer les coordonnées de $\overrightarrow{GL}$, puis sa norme dans le repère orthonormé.

#### Solution

**a.** Le point L appartient à Δ : il existe un réel $t$ tel que L ait pour coordonnées $(1+t\,;1+2t\,;1+t)$. Le point L appartient aussi au plan (CFK) : ses coordonnées vérifient l'équation du plan.

$$
(1+t)+2(1+2t)+(1+t)-3=0
$$

En développant, $1+t+2+4t+1+t-3=0$, soit $1+6t=0$, d'où $t=-\dfrac{1}{6}$. On remplace $t$ par cette valeur dans la représentation paramétrique :

$$
\boxed{L\left(\frac{5}{6}\,;\frac{2}{3}\,;\frac{5}{6}\right)}
$$

On vérifie que $\frac{5}{6}+2\times\frac{2}{3}+\frac{5}{6}-3=0$.

**b.** Le vecteur $\overrightarrow{GL}$ a pour coordonnées $\left(\frac{5}{6}-1\,;\frac{2}{3}-1\,;\frac{5}{6}-1\right)$, soit $\left(-\frac{1}{6}\,;-\frac{1}{3}\,;-\frac{1}{6}\right)$. Dans le repère orthonormé :

$$
\begin{aligned}
LG^2 &= \left(-\frac{1}{6}\right)^2+\left(-\frac{1}{3}\right)^2+\left(-\frac{1}{6}\right)^2 \\
&= \frac{1}{36}+\frac{4}{36}+\frac{1}{36} \\
&= \frac{1}{6}
\end{aligned}
$$

Une distance étant positive :

$$
\begin{aligned}
LG &= \frac{1}{\sqrt{6}} \\
&= \boxed{\frac{\sqrt{6}}{6}}
\end{aligned}
$$

> [!METHODE]
> Le point L est le projeté orthogonal de G sur le plan (CFK), et LG est la distance de G à ce plan. Contrôle rapide : $\overrightarrow{GL}=t\,\vec{n}$ avec $t=-\frac{1}{6}$. Comme $\|\vec{n}\|=\sqrt{6}$, on retrouve $LG=\frac{1}{6}\sqrt{6}$.

### Q6

> [!INDICATION]
> Le volume du tétraèdre FGCK est connu (question 2.c). Quelle autre face peut servir de base ?

> [!INDICATION]
> Pour la base CFK, la hauteur est la distance du sommet opposé G au plan (CFK) : les questions 4 et 5 l'ont calculée.

#### Solution

La droite Δ passe par G et est orthogonale au plan (CFK), et L est son point d'intersection avec ce plan : L est le projeté orthogonal de G sur le plan (CFK). Dans le tétraèdre FGCK, la face CFK est opposée au sommet G : la hauteur relative à cette face est donc LG.

Le volume d'un tétraèdre ne dépend pas de la face choisie comme base. Avec la base CFK :

$$
V=\frac{1}{3}\,\mathcal{A}_{CFK}\times LG
$$

Avec $V=\dfrac{1}{12}$ (question 2.c) et $LG=\dfrac{\sqrt{6}}{6}$ (question 5.b), on isole l'aire :

$$
\begin{aligned}
\mathcal{A}_{CFK} &= \frac{3V}{LG} \\
&= \frac{3}{12}\times\frac{6}{\sqrt{6}} \\
&= \frac{1}{4}\times\sqrt{6} \\
&= \boxed{\frac{\sqrt{6}}{4}}
\end{aligned}
$$

L'aire du triangle CFK vaut $\dfrac{\sqrt{6}}{4}$ unité d'aire, soit environ 0,61.

**Vérification indépendante.** On peut aussi calculer cette aire sans le volume. On trouve $CF=\sqrt{2}$ et $KC=KF=\frac{\sqrt{5}}{2}$ : le triangle CFK est isocèle en K. Le milieu M de [CF] a pour coordonnées $\left(\frac{1}{2}\,;1\,;\frac{1}{2}\right)$, et la médiane issue de K est aussi la hauteur. On calcule $KM=\frac{\sqrt{3}}{2}$, puis l'aire $\frac{1}{2}\times\sqrt{2}\times\frac{\sqrt{3}}{2}$, qui vaut bien $\frac{\sqrt{6}}{4}$.

> [!METHODE]
> Calculer un même volume de deux façons est une technique classique. Elle donne une aire, comme ici, ou la distance d'un point à un plan lorsque c'est l'aire qui est connue.

> [!PIEGE]
> L'énoncé demande d'utiliser la question 2 : c'est la méthode attendue. Le calcul direct par le triangle isocèle sert de contrôle au brouillon.

## Exercice 2 — Analyse : variations, convexité et tangentes

Les questions 1 à 5 forment une étude de fonction classique. La question 6 change de point de vue : on suit la tangente quand le point de contact A se déplace sur la courbe, et l'on regarde où elle coupe l'axe des ordonnées. Le résultat final relie cette famille de tangentes à la convexité étudiée en question 5.

**Rappels de cours.**

Croissances comparées : $\lim_{x\to+\infty}\frac{\mathrm{e}^{x}}{x}=+\infty$, et plus généralement $\lim_{x\to+\infty}\frac{\mathrm{e}^{x}}{x^n}=+\infty$ pour tout entier naturel $n$.

Lorsqu'une fonction admet une limite finie $\ell$ en $+\infty$, la droite d'équation $y=\ell$ est asymptote horizontale à sa courbe.

Dérivées : $(uv)'=u'v+uv'$ et $(\mathrm{e}^{u})'=u'\mathrm{e}^{u}$. En particulier, la dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$.

Corollaire du théorème des valeurs intermédiaires : soit $f$ une fonction continue et strictement monotone sur un intervalle $I$. Si un réel $k$ est strictement compris entre les valeurs (ou les limites) de la fonction aux bornes de l'intervalle, l'équation $f(x)=k$ admet une unique solution dans cet intervalle.

Convexité : si $f''\geqslant 0$ sur un intervalle, $f$ est convexe sur cet intervalle. Si $f''\leqslant 0$, elle y est concave. Un point d'inflexion est un point où la courbe traverse sa tangente ; il correspond à un changement de signe de $f''$.

Tangente : la tangente à la courbe de $f$ au point d'abscisse $a$ a pour équation $y=f'(a)(x-a)+f(a)$.

### Q1

> [!INDICATION]
> En $+\infty$, le produit $x\mathrm{e}^{-x}$ conduit à une forme indéterminée. L'écriture suggérée par l'énoncé fait apparaître une limite de référence du cours.

> [!INDICATION]
> Une limite finie en $+\infty$ se traduit graphiquement par une asymptote horizontale.

#### Solution

Pour tout réel $x\geqslant 0$, on a $f(x)=\dfrac{x}{\mathrm{e}^{x}}$, car $\mathrm{e}^{-x}=\dfrac{1}{\mathrm{e}^{x}}$. Par croissances comparées :

$$
\lim_{x\to+\infty}\frac{\mathrm{e}^{x}}{x}=+\infty
$$

Pour $x>0$, le quotient $\dfrac{x}{\mathrm{e}^{x}}$ est l'inverse de $\dfrac{\mathrm{e}^{x}}{x}$. L'inverse d'une quantité qui tend vers $+\infty$ tend vers 0, donc :

$$
\lim_{x\to+\infty}f(x)=0
$$

**La courbe $\mathcal{C}_f$ admet en $+\infty$ une asymptote horizontale, la droite d'équation $y=0$**, c'est-à-dire l'axe des abscisses. Comme $f(x)>0$ pour $x>0$, la courbe est au-dessus de cette asymptote.

> [!PIEGE]
> Le produit d'un facteur qui tend vers $+\infty$ par un facteur qui tend vers 0 est une forme indéterminée. Conclure directement que $f$ tend vers 0 n'est pas justifié : il faut citer les croissances comparées.

### Q2

> [!INDICATION]
> Reconnaître un produit de deux fonctions dérivables et dériver chaque facteur. Attention au signe dans la dérivée de $x\mapsto\mathrm{e}^{-x}$.

#### Solution

On écrit $f=uv$, avec $u(x)=x$ et $v(x)=\mathrm{e}^{-x}$. Ces fonctions sont dérivables sur $[0\,;+\infty[$.

On a $u'(x)=1$. D'après la formule $(\mathrm{e}^{w})'=w'\mathrm{e}^{w}$ appliquée à $w(x)=-x$, on a $v'(x)=-\mathrm{e}^{-x}$. La dérivée d'un produit donne, pour tout $x\geqslant 0$ :

$$
\begin{aligned}
f'(x) &= 1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right) \\
&= \boxed{(1-x)\,\mathrm{e}^{-x}}
\end{aligned}
$$

> [!METHODE]
> Après une dérivation, factoriser par l'exponentielle : comme elle est strictement positive, le signe de la dérivée se ramène au signe d'un facteur simple, ici affine.

### Q3

> [!INDICATION]
> Une exponentielle est strictement positive : le signe de $f'(x)$ est celui d'une expression affine.

> [!INDICATION]
> Le tableau doit faire figurer la valeur en 0, la valeur exacte du maximum et la limite en $+\infty$ obtenue à la question 1.

#### Solution

Pour tout réel $x$, $\mathrm{e}^{-x}>0$. Le signe de $f'(x)$ est donc celui de $1-x$. Il est strictement positif sur $[0\,;1[$, nul en 1 et strictement négatif sur $]1\,;+\infty[$.

On calcule $f(0)=0$ et $f(1)=\mathrm{e}^{-1}$. La limite en $+\infty$ vaut 0 (question 1).

$$
\begin{array}{|c|ccccc|}
\hline
x & 0 & & 1 & & +\infty \\
\hline
\text{signe de } f'(x) & & + & 0 & - & \\
\hline
& & & \mathrm{e}^{-1} & & \\
\text{variations de } f & & \nearrow & & \searrow & \\
& 0 & & & & 0 \\
\hline
\end{array}
$$

**La fonction $f$ est croissante sur $[0\,;1]$ et décroissante sur $[1\,;+\infty[$. Son maximum, atteint en 1, vaut $\mathrm{e}^{-1}$, c'est-à-dire $\dfrac{1}{\mathrm{e}}$.**

> [!PIEGE]
> La valeur exacte de l'extremum est demandée : écrire $\mathrm{e}^{-1}$ ou $\frac{1}{\mathrm{e}}$, et non une valeur approchée comme 0,37.

### Q4

> [!INDICATION]
> Comparer $\frac{367}{1000}$ avec les valeurs du tableau de variations, en particulier avec le maximum.

> [!INDICATION]
> Découper $[0\,;+\infty[$ en intervalles sur lesquels $f$ est strictement monotone, et appliquer sur chacun le corollaire du théorème des valeurs intermédiaires.

#### Solution

À la calculatrice, $\mathrm{e}^{-1}\approx 0{,}3679$. Ainsi $0<\dfrac{367}{1000}<\mathrm{e}^{-1}$. Le nombre visé est strictement compris entre 0 et le maximum de $f$, mais très proche de ce maximum.

- **Sur $[0\,;1]$**, la fonction $f$ est continue (car dérivable) et strictement croissante. De plus $f(0)=0$ et $f(1)=\mathrm{e}^{-1}$, et $\frac{367}{1000}$ est strictement compris entre ces deux valeurs.

  D'après le corollaire du théorème des valeurs intermédiaires, l'équation admet une unique solution $\alpha$ dans $[0\,;1]$.

- **Sur $[1\,;+\infty[$**, la fonction $f$ est continue et strictement décroissante. De plus $f(1)=\mathrm{e}^{-1}$ et $\lim_{x\to+\infty}f(x)=0$, et $\frac{367}{1000}$ est strictement compris entre ces deux valeurs.

  Le même corollaire donne une unique solution $\beta$ dans $[1\,;+\infty[$.

Le réel 1 n'est pas solution, car $f(1)\neq\frac{367}{1000}$. Les solutions $\alpha$ et $\beta$ sont donc distinctes.

**L'équation $f(x)=\dfrac{367}{1000}$ admet exactement deux solutions sur $[0\,;+\infty[$.**

Un tableau de valeurs à la calculatrice permet de les situer. Les valeurs de $f$ sont arrondies à cinq décimales.

$$
\begin{array}{c|ccc|ccc}
x & 0{,}93 & 0{,}935 & 0{,}94 & 1{,}07 & 1{,}075 & 1{,}08 \\
\hline
f(x) & 0{,}36693 & 0{,}36707 & 0{,}36719 & 0{,}36702 & 0{,}36690 & 0{,}36676
\end{array}
$$

D'après ce tableau et les variations de $f$, on a $0{,}93<\alpha<0{,}935$ et $1{,}07<\beta<1{,}075$. Au centième, $\alpha\approx 0{,}93$ et $\beta\approx 1{,}07$.

> [!PIEGE]
> Le nombre $\frac{367}{1000}$ est juste en dessous du maximum $\mathrm{e}^{-1}\approx 0{,}3679$. Sur un écran de calculatrice, la droite d'équation $y=0{,}367$ paraît presque tangente à la courbe : un tracé ne permet pas de décider s'il y a zéro, une ou deux solutions. Le tableau de variations et le corollaire permettent de conclure.

> [!METHODE]
> Pour compter les solutions de $f(x)=k$, découper l'intervalle d'étude selon le tableau de variations. Sur chaque intervalle de stricte monotonie, vérifier la continuité et la position de $k$ par rapport aux valeurs ou limites aux bornes, puis appliquer le corollaire. Contrôler enfin que les solutions trouvées sont distinctes.

### Q5

> [!INDICATION]
> Le signe de $f''(x)$ s'étudie comme celui de $f'(x)$ à la question 3 : l'exponentielle est strictement positive.

> [!INDICATION]
> Relier le signe de $f''$ à la convexité de $f$ ; un changement de signe de $f''$ signale un point d'inflexion.

#### Solution

Comme l'exponentielle est strictement positive, $f''(x)$ a le signe de $x-2$. Il est strictement négatif sur $[0\,;2[$, nul en 2 et strictement positif sur $]2\,;+\infty[$.

$$
\begin{array}{|c|ccccc|}
\hline
x & 0 & & 2 & & +\infty \\
\hline
\text{signe de } f''(x) & & - & 0 & + & \\
\hline
\text{convexité de } f & & \text{concave} & & \text{convexe} & \\
\hline
\end{array}
$$

Une fonction deux fois dérivable est concave sur un intervalle où sa dérivée seconde est négative, et convexe sur un intervalle où elle est positive. **La fonction $f$ est concave sur $[0\,;2]$ et convexe sur $[2\,;+\infty[$.**

La dérivée seconde s'annule en 2 en changeant de signe. Le point de $\mathcal{C}_f$ d'abscisse 2, de coordonnées $(2\,;2\mathrm{e}^{-2})$, est donc le point d'inflexion de la courbe : la courbe y traverse sa tangente.

> [!METHODE]
> Un point d'inflexion demande un changement de signe de $f''$, pas seulement une annulation. Ici $f''$ est négative avant 2 et positive après : la condition est remplie.

### Q6

> [!INDICATION]
> **a.** Écrire l'équation de la tangente au point d'abscisse $a$ avec la formule du cours, puis développer et regrouper les termes constants en facteur de $\mathrm{e}^{-a}$.

> [!INDICATION]
> **b.** Quelle est l'abscisse d'un point de l'axe des ordonnées ?

> [!INDICATION]
> **c.** Étudier les variations de $g$ sur $[0\,;+\infty[$ par le signe de sa dérivée, puis comparer l'abscisse du maximum avec le résultat de la question 5.

#### Solution

**a.** Le point A a pour coordonnées $(a\,;f(a))$, avec $f(a)=a\mathrm{e}^{-a}$ et $f'(a)=(1-a)\mathrm{e}^{-a}$. La tangente $T_a$ a pour équation $y=f'(a)(x-a)+f(a)$, soit :

$$
\begin{aligned}
y &= (1-a)\mathrm{e}^{-a}(x-a)+a\mathrm{e}^{-a} \\
&= (1-a)\mathrm{e}^{-a}\,x-a(1-a)\mathrm{e}^{-a}+a\mathrm{e}^{-a} \\
&= (1-a)\mathrm{e}^{-a}\,x+\left(-a+a^2+a\right)\mathrm{e}^{-a} \\
&= \left((1-a)\mathrm{e}^{-a}\right)\cdot x+a^2\mathrm{e}^{-a}
\end{aligned}
$$

On a développé, puis regroupé les termes constants en facteur de $\mathrm{e}^{-a}$ : c'est l'équation réduite annoncée.

**b.** Le point $H_a$ appartient à l'axe des ordonnées : son abscisse est 0. Il appartient aussi à $T_a$, donc son ordonnée s'obtient en remplaçant $x$ par 0 dans l'équation de la tangente :

$$
\boxed{g(a)=a^2\mathrm{e}^{-a}}
$$

Autrement dit, $g(a)$ est l'ordonnée à l'origine de la tangente $T_a$.

**c.** La fonction $g:a\mapsto a^2\mathrm{e}^{-a}$ est dérivable sur $[0\,;+\infty[$ comme produit de fonctions dérivables. Pour tout $a\geqslant 0$ :

$$
\begin{aligned}
g'(a) &= 2a\,\mathrm{e}^{-a}+a^2\times\left(-\mathrm{e}^{-a}\right) \\
&= a(2-a)\,\mathrm{e}^{-a}
\end{aligned}
$$

Pour tout réel $a>0$, le produit $a\,\mathrm{e}^{-a}$ est strictement positif. Le signe de $g'(a)$ est donc celui de $2-a$. La dérivée est strictement positive sur $]0\,;2[$ et strictement négative sur $]2\,;+\infty[$ ; elle s'annule en 0 et en 2.

On calcule $g(0)=0$ et $g(2)=4\mathrm{e}^{-2}$. Par croissances comparées, $g(a)=\dfrac{a^2}{\mathrm{e}^{a}}$ tend vers 0 en $+\infty$.

$$
\begin{array}{|c|ccccc|}
\hline
a & 0 & & 2 & & +\infty \\
\hline
\text{signe de } g'(a) & 0 & + & 0 & - & \\
\hline
& & & 4\mathrm{e}^{-2} & & \\
\text{variations de } g & & \nearrow & & \searrow & \\
& 0 & & & & 0 \\
\hline
\end{array}
$$

La fonction $g$ est strictement croissante sur $[0\,;2]$ et strictement décroissante sur $[2\,;+\infty[$. Elle atteint donc son maximum, $4\mathrm{e}^{-2}\approx 0{,}54$, pour $a=2$ et pour cette seule valeur.

D'après la question 5, le point d'inflexion de $\mathcal{C}_f$ est son point d'abscisse 2. **La quantité $g(a)$ est donc maximum lorsque A est le point d'inflexion de $\mathcal{C}_f$.**

> [!METHODE]
> Le résultat n'est pas une coïncidence. Pour une fonction $f$ deux fois dérivable, l'ordonnée à l'origine de la tangente au point d'abscisse $a$ vaut $g(a)=f(a)-af'(a)$. En dérivant, on obtient $g'(a)=-af''(a)$. Pour $a>0$, la fonction $g$ croît donc là où la courbe est concave et décroît là où elle est convexe.
>
> Ici, la courbe est concave jusqu'en 2 puis convexe au-delà. L'ordonnée à l'origine atteint donc son maximum en 2. Le passage inverse donnerait un minimum local.

> [!PIEGE]
> Trouver que $g'$ s'annule en 2 ne suffit pas : $g'$ s'annule aussi en 0, où $g$ est minimale. Il faut le signe de $g'$, ou un tableau de variations, pour affirmer que 2 donne un maximum, puis citer la question 5 pour identifier le point d'inflexion.

## Exercice 3 — Suite récurrente et suite auxiliaire

La suite vérifie $u_{n+1}=f(u_n)$ avec $f$ strictement croissante : c'est le cadre classique où une récurrence établit à la fois le sens de variation et un minorant (questions 3 à 5). Le théorème de convergence monotone donne alors l'existence de la limite, mais pas sa valeur. La suite auxiliaire de la question 6 fournit une formule explicite de $u_n$, donc la limite.

**Rappels de cours.**

Raisonnement par récurrence : on démontre d'abord que la propriété est vraie au premier rang (initialisation). On démontre ensuite que, si elle est vraie à un rang $n$ quelconque, elle est vraie au rang $n+1$ (hérédité). On conclut qu'elle est vraie à tout rang.

Une fonction strictement croissante sur un intervalle conserve l'ordre entre deux réels de cet intervalle : elle transforme une inégalité stricte en inégalité stricte, et une inégalité large en inégalité large.

Théorème de convergence monotone : toute suite décroissante et minorée converge, et toute suite croissante et majorée converge. Le théorème assure l'existence de la limite, sans en donner la valeur.

Une suite est arithmétique de raison $r$ lorsque, pour tout entier naturel $n$, $v_{n+1}=v_n+r$. On a alors $v_n=v_0+nr$.

Dérivée d'un quotient : là où $v$ ne s'annule pas, $\left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2}$.

### Q1

> [!INDICATION]
> Appliquer la relation de récurrence avec $n=0$, puis avec $n=1$. Travailler avec des fractions pour obtenir des valeurs exactes.

#### Solution

Pour $n=0$ :

$$
\begin{aligned}
u_1 &= \frac{-u_0-4}{u_0+3} \\
&= -\frac{4}{3}
\end{aligned}
$$

Pour $n=1$ :

$$
\begin{aligned}
u_2 &= \frac{-u_1-4}{u_1+3} \\
&= \frac{\frac{4}{3}-4}{-\frac{4}{3}+3} \\
&= \frac{-\frac{8}{3}}{\frac{5}{3}} \\
&= -\frac{8}{5}
\end{aligned}
$$

**On obtient $u_1=-\dfrac{4}{3}$ et $u_2=-\dfrac{8}{5}$.**

> [!METHODE]
> La formule de la question 6.c permettra de contrôler ces valeurs : elle donne $\frac{1}{1{,}5}-2=-\frac{4}{3}$ au rang 1 et $\frac{1}{2{,}5}-2=-\frac{8}{5}$ au rang 2.

### Q2

> [!INDICATION]
> Il y a deux pointillés : la valeur initiale de la variable, puis l'instruction qui fait passer d'un terme au suivant.

> [!INDICATION]
> Traduire la relation de récurrence en Python avec la seule variable `u`, sans oublier les parenthèses autour du numérateur et du dénominateur.

#### Solution

```python
def terme(n):
    u=0
    for i in range(n):
        u=(-u-4)/(u+3)
    return(u)
```

La variable `u` contient le terme courant. Elle est initialisée à $u_0=0$. À chaque passage dans la boucle, l'instruction `u=(-u-4)/(u+3)` remplace $u_k$ par $u_{k+1}$. La boucle `for i in range(n)` effectue exactement $n$ passages, pour `i` allant de 0 à `n-1`. À la sortie, `u` contient $u_n$ aux erreurs d'arrondi près.

Le tableau donne les valeurs théoriques de `u` pour l'appel `terme(2)` en arithmétique exacte.

$$
\begin{array}{c|c|c|c}
\text{Passage} & \text{Valeur de }\texttt{i} & \texttt{u}\ \text{avant} & \texttt{u}\ \text{après} \\
\hline
1 & 0 & 0 & -\frac{4}{3} \\
2 & 1 & -\frac{4}{3} & -\frac{8}{5}
\end{array}
$$

En Python, `/` effectue une division en virgule flottante. Pour `terme(2)`, l'interpréteur affiche `-1.6`.

> [!PIEGE]
> L'instruction `u=-u-4/(u+3)` est fausse : la division étant prioritaire, elle calcule $-u-\frac{4}{u+3}$. Il faut des parenthèses autour du numérateur et du dénominateur. De même, initialiser `u` à $u_1$ décalerait tous les termes d'un rang.

### Q3

> [!INDICATION]
> Dériver le quotient sur $]-3\,;+\infty[$, où le dénominateur ne s'annule pas, puis étudier le signe du résultat.

> [!INDICATION]
> Autre voie : décomposer $f(x)$ en une constante plus un terme simple en $x+3$, puis utiliser les variations de la fonction inverse.

#### Solution

La fonction $f$ est un quotient de fonctions affines. Son dénominateur ne s'annule pas sur $]-3\,;+\infty[$, donc $f$ y est dérivable. Pour tout $x>-3$ :

$$
\begin{aligned}
f'(x) &= \frac{(-1)\times(x+3)-(-x-4)\times 1}{(x+3)^2} \\
&= \frac{-x-3+x+4}{(x+3)^2} \\
&= \frac{1}{(x+3)^2}
\end{aligned}
$$

Un carré non nul étant strictement positif, $f'(x)>0$ pour tout $x>-3$. **La fonction $f$ est strictement croissante sur $]-3\,;+\infty[$.**

**Autre méthode.** Pour tout $x>-3$, on a $-x-4=-(x+3)-1$, donc $f(x)=-1-\frac{1}{x+3}$.

La fonction $x\mapsto x+3$ est strictement croissante et à valeurs strictement positives sur $]-3\,;+\infty[$. La fonction $x\mapsto\frac{1}{x+3}$ y est donc strictement décroissante, son opposée est strictement croissante, et $f$ aussi.

> [!PIEGE]
> Dans la dérivée d'un quotient, l'ordre compte au numérateur : $u'v-uv'$ et non $uv'-u'v$. Une inversion changerait le signe de la dérivée, donc la conclusion.

### Q4

> [!INDICATION]
> Écrire précisément la propriété $P(n)$ à démontrer. L'initialisation utilise les valeurs de la question 1.

> [!INDICATION]
> Pour l'hérédité, partir de l'encadrement au rang $n$ et lui appliquer la fonction $f$ de la question 3. Calculer l'image de $-2$ par $f$.

#### Solution

Pour tout entier naturel $n$, on note $P(n)$ la propriété : $-2<u_{n+1}\leqslant u_n$.

**Initialisation.** On a $u_0=0$ et $u_1=-\dfrac{4}{3}$. Comme $-2<-\dfrac{4}{3}\leqslant 0$, la propriété $P(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $P(n)$ soit vraie, c'est-à-dire $-2<u_{n+1}\leqslant u_n$. Les réels de cet encadrement sont tous strictement supérieurs à $-3$ : ils appartiennent à l'intervalle sur lequel $f$ est strictement croissante (question 3). La fonction $f$ conserve donc l'ordre entre eux :

$$
\begin{aligned}
f(-2) &< f(u_{n+1}) \\
f(u_{n+1}) &\leqslant f(u_n)
\end{aligned}
$$

Par définition de la suite, $f(u_{n+1})=u_{n+2}$ et $f(u_n)=u_{n+1}$. De plus :

$$
\begin{aligned}
f(-2) &= \frac{2-4}{-2+3} \\
&= -2
\end{aligned}
$$

On obtient $-2<u_{n+2}\leqslant u_{n+1}$ : la propriété $P(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang 0 et héréditaire. **Pour tout entier naturel $n$, $-2<u_{n+1}\leqslant u_n$.**

> [!METHODE]
> Quand une suite vérifie $u_{n+1}=f(u_n)$ avec $f$ croissante, on démontre sa monotonie par récurrence : on compare deux termes consécutifs, puis on applique $f$ à l'inégalité. Un point fixe de $f$, ici $-2$, fournit souvent le minorant ou le majorant.

> [!PIEGE]
> Avant d'appliquer $f$, vérifier que tous les réels de l'encadrement sont dans l'intervalle où $f$ est croissante. La croissance sur cet intervalle ne garantit rien pour les valeurs extérieures.

### Q5

> [!INDICATION]
> Quelles sont les deux informations sur la suite contenues dans l'encadrement de la question 4 ?

> [!INDICATION]
> Quel théorème permet de conclure à la convergence d'une suite monotone ?

#### Solution

D'après la question 4, $u_{n+1}\leqslant u_n$ pour tout entier naturel $n$ : la suite $(u_n)$ est décroissante.

De plus $u_0=0>-2$. Pour $n\geqslant 1$, la question 4 au rang $n-1$ donne $u_n>-2$. La suite est donc minorée par $-2$.

**Décroissante et minorée, la suite $(u_n)$ est convergente** (théorème de convergence monotone).

> [!PIEGE]
> Le théorème de convergence monotone donne l'existence de la limite $\ell$, pas sa valeur. La décroissance à partir de $u_0=0$ et la minoration donnent $-2\leqslant\ell\leqslant 0$. Le seul fait que $-2$ soit un minorant ne suffit pas à prouver que $\ell=-2$.
>
> Comme $\ell>-3$, on peut utiliser la continuité de $f$ en $\ell$ et passer à la limite dans la relation de récurrence pour obtenir $f(\ell)=\ell$. La question 6 propose de passer par une suite auxiliaire.

### Q6

> [!INDICATION]
> **a.** Remplacer $u_0$ par sa valeur.

> [!INDICATION]
> **b.** Exprimer d'abord $u_{n+1}+2$ en fonction de $u_n$ en réduisant au même dénominateur, puis prendre l'inverse pour obtenir $v_{n+1}$.

> [!INDICATION]
> **c.** et **d.** Écrire la forme explicite d'une suite arithmétique, puis isoler $u_n$ dans la relation qui définit $v_n$.

#### Solution

D'après la question 5, $u_n>-2$ pour tout entier naturel $n$. Ainsi $u_n+2>0$ et $v_n$ est bien défini.

**a.** Par définition :

$$
\begin{aligned}
v_0 &= \frac{1}{u_0+2} \\
&= \boxed{\frac{1}{2}}
\end{aligned}
$$

**b.** Pour tout entier naturel $n$ :

$$
\begin{aligned}
u_{n+1}+2 &= \frac{-u_n-4}{u_n+3}+2 \\
&= \frac{-u_n-4+2(u_n+3)}{u_n+3} \\
&= \frac{u_n+2}{u_n+3}
\end{aligned}
$$

Comme $u_n+2>0$ et $u_n+3>0$, ce quotient est non nul et l'on peut passer à l'inverse :

$$
\begin{aligned}
v_{n+1} &= \frac{u_n+3}{u_n+2} \\
&= \frac{(u_n+2)+1}{u_n+2} \\
&= 1+\frac{1}{u_n+2} \\
&= v_n+1
\end{aligned}
$$

Ainsi $v_{n+1}-v_n=1$ pour tout entier naturel $n$. **La suite $(v_n)$ est arithmétique de raison 1**, de premier terme $v_0=\dfrac{1}{2}$.

**c.** Pour tout entier naturel $n$ :

$$
\begin{aligned}
v_n &= v_0+n\times 1 \\
&= n+0{,}5
\end{aligned}
$$

En particulier $v_n>0$, et la relation $v_n=\dfrac{1}{u_n+2}$ donne $u_n+2=\dfrac{1}{v_n}$. Donc :

$$
\begin{aligned}
u_n &= \frac{1}{v_n}-2 \\
&= \boxed{\frac{1}{n+0{,}5}-2}
\end{aligned}
$$

**d.** Comme $\lim_{n\to+\infty}(n+0{,}5)=+\infty$, on a $\lim_{n\to+\infty}\dfrac{1}{n+0{,}5}=0$. Par somme :

$$
\boxed{\lim_{n\to+\infty}u_n=-2}
$$

**Remarque.** Le réel $-2$ est l'unique point fixe de $f$. Pour $\ell>-3$, l'équation $f(\ell)=\ell$ s'écrit $-\ell-4=\ell(\ell+3)$. Elle équivaut à $(\ell+2)^2=0$.

La convergence est lente : l'écart à la limite vaut $\frac{1}{n+0{,}5}$, et il faut atteindre le rang 1000 pour qu'il passe sous $10^{-3}$.

> [!METHODE]
> Pour montrer qu'une suite auxiliaire est arithmétique ou géométrique, calculer $v_{n+1}$ en fonction de $u_n$, puis faire apparaître $v_n$. Ici, l'écriture $\frac{u_n+3}{u_n+2}=1+\frac{1}{u_n+2}$ est l'étape clé.

## Exercice 4 — Probabilités : questionnaire à choix multiples

Aucune justification n'est demandée et une réponse fausse ne retire pas de point : il faut répondre à toutes les questions. Un calcul rapide au brouillon évite les propositions-pièges, construites sur des erreurs classiques. Les justifications ci-dessous servent à l'apprentissage.

**Rappels de cours.**

Si $P(A)\neq 0$, la probabilité de $F$ sachant $A$ vaut $\frac{P(A\cap F)}{P(A)}$. En situation d'équiprobabilité, c'est la proportion d'éléments de $F$ parmi ceux de $A$.

Pour deux événements quelconques, $P(A\cup F)=P(A)+P(F)-P(A\cap F)$.

Deux événements $A$ et $B$ sont indépendants lorsque $P(A\cap B)=P(A)\times P(B)$.

L'événement contraire de $A$ vérifie $P(\overline{A})=1-P(A)$. « Au moins un » est le contraire de « aucun ».

Lors de la répétition d'épreuves indépendantes, la probabilité d'une suite d'issues est le produit des probabilités de chaque issue.

### Q1

> [!INDICATION]
> Dans $P_A(F)$, l'événement $A$ est celui qui est réalisé : à quelle population se restreint-on ?

#### Solution

**Réponse b.** L'adhérent est choisi au hasard : on est en situation d'équiprobabilité. On se restreint aux 75 adhérents qui pratiquent l'aviron ; parmi eux, 25 sont des filles :

$$
\begin{aligned}
P_A(F) &= \frac{P(A\cap F)}{P(A)} \\
&= \frac{25}{75}
\end{aligned}
$$

> [!PIEGE]
> La proposition c, $\frac{25}{105}$, est $P_F(A)$ : la proportion de rameuses parmi les filles. Dans $P_A(F)$, c'est l'effectif de $A$ qui figure au dénominateur.

### Q2

> [!INDICATION]
> Utiliser la formule de la probabilité d'une réunion, ou passer par l'événement contraire : quels adhérents ne sont ni des filles ni des pratiquants d'aviron ?

#### Solution

**Réponse c.**

$$
\begin{aligned}
P(A\cup F) &= P(A)+P(F)-P(A\cap F) \\
&= \frac{75+105-25}{200} \\
&= \frac{155}{200} \\
&= \frac{31}{40}
\end{aligned}
$$

**Autre méthode.** L'événement contraire de $A\cup F$ est $\overline{A}\cap\overline{F}$ : l'adhérent est un garçon qui pratique le basket. Il y en a 45, donc la probabilité cherchée vaut $1-\frac{45}{200}$, c'est-à-dire $\frac{155}{200}$.

> [!PIEGE]
> Additionner $P(A)$ et $P(F)$ sans retirer l'intersection donne $\frac{9}{10}$, la proposition a : les 25 filles qui pratiquent l'aviron seraient comptées deux fois. La proposition b, $\frac{1}{8}$, est la probabilité de l'intersection.

### Q3

> [!INDICATION]
> Nommer les deux événements « panne », écrire « le bus ou le train est en panne » comme une réunion, puis utiliser l'indépendance pour calculer l'intersection.

#### Solution

**Réponse d.** On note $B$ l'événement « le bus est en panne » et $T$ l'événement « le train est en panne ». Ces événements sont indépendants, donc $P(B\cap T)=bt$.

$$
\begin{aligned}
p_1 &= P(B\cup T) \\
&= P(B)+P(T)-P(B\cap T) \\
&= b+t-bt
\end{aligned}
$$

On peut aussi passer par le contraire. Les événements $\overline{B}$ et $\overline{T}$ sont indépendants, donc aucun des deux n'est en panne avec la probabilité $(1-b)(1-t)$. Le développement de $1-(1-b)(1-t)$ redonne $b+t-bt$.

> [!PIEGE]
> La proposition c, $b+t$, oublie de retirer $P(B\cap T)$. Si $b$ et $t$ sont strictement positifs, les deux pannes peuvent survenir ensemble. La somme peut d'ailleurs dépasser 1, par exemple pour $b=t=0{,}6$.

### Q4

> [!INDICATION]
> Albert a besoin d'un seul moyen de transport en état de marche. Dans quel cas ne peut-il pas aller travailler ?

#### Solution

**Réponse b.** Albert peut se rendre à son travail si au moins l'un des deux moyens de transport n'est pas en panne. Il ne le peut pas exactement lorsque les deux sont en panne, c'est-à-dire lorsque l'événement $B\cap T$ est réalisé :

$$
\begin{aligned}
p_2 &= 1-P(B\cap T) \\
&= 1-bt
\end{aligned}
$$

> [!PIEGE]
> Ne pas répondre $1-p_1$ par réflexe : $1-p_1$ est la probabilité qu'aucun des deux ne soit en panne, ce qui est plus exigeant que nécessaire. Cette valeur ne figure d'ailleurs pas parmi les propositions.

### Q5

> [!INDICATION]
> « Au moins une fois » : penser à l'événement contraire.

> [!INDICATION]
> Les lancers étant indépendants, la probabilité de n'obtenir aucune fois FACE est un produit de $n$ facteurs égaux.

#### Solution

**Réponse d.** Les $n$ lancers sont indépendants et, à chacun, la probabilité de ne pas obtenir FACE vaut $1-x$. La probabilité de n'obtenir FACE à aucun lancer vaut donc $(1-x)^n$. L'événement « obtenir au moins une fois FACE » est son contraire :

$$
p=1-(1-x)^n
$$

> [!PIEGE]
> La proposition c, $1-x^n$, est la probabilité de ne pas obtenir FACE à tous les lancers, c'est-à-dire d'obtenir au moins un PILE. La proposition b, $(1-x)^n$, est la probabilité de n'obtenir aucune FACE.

> [!METHODE]
> Dès qu'apparaît « au moins un », calculer la probabilité de l'événement contraire « aucun », plus simple, puis la retrancher de 1.

## Bilan

**Réponses du QCM.** 1 b ; 2 c ; 3 d ; 4 b ; 5 d.

**Méthodes à retenir.**

- Trois points non alignés : montrer que deux vecteurs ne sont pas colinéaires, une coordonnée nulle donnant souvent la contradiction.
- Vecteur normal : deux produits scalaires nuls avec deux vecteurs non colinéaires du plan. L'équation cartésienne s'en déduit avec un point, puis se vérifie avec les autres.
- Projeté orthogonal d'un point sur un plan : on injecte la représentation paramétrique de la droite orthogonale issue du point dans l'équation du plan.
- Calculer un volume de deux façons pour obtenir une aire ou une distance.
- Forme indéterminée avec l'exponentielle : croissances comparées.
- Nombre de solutions de $f(x)=k$ : tableau de variations, puis corollaire du théorème des valeurs intermédiaires sur chaque intervalle de stricte monotonie.
- Convexité par le signe de $f''$ ; point d'inflexion quand $f''$ change de signe.
- Ordonnée à l'origine de la tangente : $g(a)=f(a)-af'(a)$, de dérivée $-af''(a)$.
- Suite $u_{n+1}=f(u_n)$ avec $f$ croissante : récurrence, puis convergence monotone.
- Suite auxiliaire : exprimer $v_{n+1}$ en fonction de $v_n$, puis revenir à $u_n$.
- Probabilités : « au moins un » par l'événement contraire, réunion par la formule qui retranche l'intersection.

**Prérequis à revoir.** Produit scalaire et équations de plans ; dérivées usuelles ; corollaire du théorème des valeurs intermédiaires ; rédaction d'une récurrence ; théorème de convergence monotone ; probabilités conditionnelles et indépendance.

**Questions classiques transposables.** La question 6 de l'exercice 1 (aire par le volume) revient dans de nombreux sujets de géométrie dans l'espace. La question 4 de l'exercice 2 est le modèle du dénombrement de solutions d'une équation. La question 6.c de l'exercice 2 illustre un lien général entre tangentes et convexité. La question 6 de l'exercice 3 est le schéma type d'une suite définie par un quotient de fonctions affines, ramenée à une suite arithmétique ou géométrique.
