# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3a51261e5ac31a04bb7336e8c374e9706cc83c62#diff-bee866e6c3274c5beed340d1c86ca46bbc7ce878ccc167da0111abcdf227cc92) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont à traiter. La calculatrice est autorisée en mode examen ou dans un modèle sans mémoire.

- **Exercice 1 (5 points)** — Un contrôle de conformité de lames d’escrime conduit d’un arbre de probabilités à un comptage binomial, puis à une estimation sur la moyenne de plusieurs échantillons. La dernière partie demande de distinguer une probabilité exacte d’une garantie obtenue par majoration.
- **Exercice 2 (5 points)** — Cinq affirmations indépendantes mobilisent la dérivation, une équation différentielle et trois raisonnements sur les suites. Pour chaque réponse, le calcul ou la preuve détermine le verdict.
- **Exercice 3 (4 points)** — Dans un cube, les coordonnées donnent un angle, un vecteur normal, un projeté orthogonal et une condition de coplanarité. Le calcul du projeté et le test d’intersection s’appuient sur la même droite.
- **Exercice 4 (6 points)** — L’étude de la fonction $x\mapsto\ln(x)/x^2$ sert à comparer sa courbe avec une tangente, puis à approcher et à calculer des aires. La partie B combine une lecture de graphique, une boucle Python et une intégration par parties.

Les premières questions de probabilités et les affirmations indépendantes se traitent avec des calculs courts. Prévoir du temps pour rédiger la projection orthogonale, l’étude de convexité et l’intégration par parties. Au moment de la relecture, contrôler les événements complémentaires, les bornes des sommes et les signes des dérivées.

## Exercice 1 (5 points)

## Partie A

Dans l’arbre, le premier niveau décrit la provenance et le second décrit la conformité conditionnellement à cette provenance. Les probabilités de branches issues d’un même nœud totalisent $1$.

### Q1

> [!INDICATION]
> Compléter d’abord les trois branches de provenance grâce au total du stock. À chaque fournisseur, retrouver la probabilité de non-conformité par complément à $1$.

#### Solution

La part du fournisseur $C$ vaut

$$P(C)=1-0{,}60-0{,}12$$

$$P(C)=0{,}28$$

L’événement $T$ désigne la conformité. Pour chaque fournisseur $D$, on complète le second niveau avec

$$P_D(\overline T)=1-P_D(T)$$

Par exemple, après la branche $A$, la probabilité de non-conformité vaut $1-0{,}90$, soit $0{,}10$. Voici l’arbre pondéré complet.

```text
Lame testée
├── 0,60 → A
│   ├── 0,90 → conforme
│   └── 0,10 → non conforme
├── 0,12 → B
│   ├── 0,95 → conforme
│   └── 0,05 → non conforme
└── 0,28 → C
    ├── 0,85 → conforme
    └── 0,15 → non conforme
```

### Q2

> [!INDICATION]
> Suivre le chemin qui impose à la fois le fournisseur et l’issue du test. Appliquer la règle du produit le long d’un chemin.

#### Solution

L’événement $A\cap\overline T$ exige deux conditions simultanées. On atteint son extrémité dans l’arbre en passant par la branche $A$ puis par la branche « non conforme ». La règle du produit donne

$$P(A\cap\overline T)=P(A)P_A(\overline T)$$

$$P(A\cap\overline T)=0{,}60\times0{,}10$$

$$\boxed{P(A\cap\overline T)=0{,}06}$$

**Parmi l’ensemble des lames, la proportion provenant de $A$ et non conformes est de 6 %** dans le modèle retenu.

### Q3

> [!INDICATION]
> Repérer tous les chemins qui se terminent par « conforme ». Calculer la probabilité de chacun, puis réunir leurs contributions.

#### Solution

Toute lame provient d’un unique fournisseur. Les événements $A$, $B$ et $C$ forment donc une partition. L’événement $T$ se décompose en trois cas disjoints, suivant le fournisseur. La formule des probabilités totales donne

$$P(T)=P(A)P_A(T)+P(B)P_B(T)+P(C)P_C(T)$$

$$P(T)=0{,}60\times0{,}90+0{,}12\times0{,}95+0{,}28\times0{,}85$$

$$P(T)=0{,}540+0{,}114+0{,}238$$

$$\boxed{P(T)=0{,}892}$$

### Q4

> [!INDICATION]
> Repérer l’information qui suit « sachant que ». Sa probabilité sera le dénominateur de la probabilité conditionnelle.

> [!INDICATION]
> Le numérateur correspond au chemin qui combine le fournisseur demandé et l’information connue. Pour le dénominateur, utiliser la question précédente.

#### Solution

La probabilité demandée est $P_{\overline T}(B)$. Le dénominateur est la probabilité de choisir une lame non conforme. Le numérateur est la probabilité que la lame choisie soit à la fois non conforme et issue de $B$.

$$P(B\cap\overline T)=0{,}12\times0{,}05$$

$$P(B\cap\overline T)=0{,}006$$

La probabilité de non-conformité est le complément de $P(T)$, soit $0{,}108$. Ainsi,

$$P_{\overline T}(B)=\frac{P(B\cap\overline T)}{P(\overline T)}$$

$$P_{\overline T}(B)=\frac{0{,}006}{0{,}108}$$

$$\boxed{P_{\overline T}(B)\approx0{,}056}$$

> [!METHODE]
> Pour traduire « parmi les lames non conformes », prendre ces lames comme population de référence. Cette lecture fixe l’événement qui conditionne la probabilité.

## Partie B

Une loi binomiale compte les succès lors de répétitions indépendantes d’une épreuve de Bernoulli de même paramètre $p$. Le mot « succès » désigne l’issue comptée par la variable.

### Q1

> [!INDICATION]
> Identifier ce qui constitue un essai, puis l’issue comptée par $X$. Les paramètres sont le nombre d’essais et la probabilité de cette issue.

#### Solution

Un essai consiste à choisir une lame. Le succès est l’événement « la lame choisie est non conforme », de probabilité $0{,}108$. Le modèle avec remise permet de garder la même probabilité à chaque choix. L’énoncé suppose les 75 essais indépendants. On obtient

$$\boxed{X\sim\mathcal B(75\,;\,0{,}108)}$$

### Q2

> [!INDICATION]
> Dans la formule de la loi binomiale, choisir le nombre de succès voulu. Compter ensuite combien d’essais donnent l’issue contraire.

#### Solution

Pour six positions fixées dans l’échantillon, la probabilité d’avoir six lames non conformes à ces positions et des lames conformes ailleurs vaut $(0{,}108)^6(0{,}892)^{69}$. L’indépendance autorise ce produit. Il y a $\binom{75}{6}$ façons de choisir ces positions et les cas correspondants sont disjoints. Donc

$$P(X=6)=\binom{75}{6}(0{,}108)^6(0{,}892)^{69}$$

$$\boxed{P(X=6)\approx0{,}120}$$

### Q3

> [!INDICATION]
> Traduire « strictement plus de huit » par une inégalité, puis placer la valeur huit dans l’événement qui la contient.

#### Solution

L’événement cherché est $X>8$. Pour obtenir la probabilité de son complément $X\le8$, on additionne les probabilités des valeurs entières de $0$ à $8$. On a

$$P(X>8)=1-P(X\le8)$$

$$P(X>8)=1-\sum_{k=0}^{8}\binom{75}{k}(0{,}108)^k(0{,}892)^{75-k}$$

$$P(X>8)\approx0{,}422$$

La valeur obtenue est inférieure à $0{,}5$. **L’équipementier a raison.**

## Partie C

On passe d’une variable de comptage à la moyenne de $n$ comptages indépendants. L’espérance est linéaire. Pour des variables indépendantes, la variance d’une somme est la somme des variances. Multiplier une variable par un nombre $a$ multiplie sa variance par $a^2$.

### Q1

> [!INDICATION]
> Retrouver l’espérance et la variance d’une binomiale. Appliquer ensuite les règles de calcul à la somme des $X_i$ et au facteur qui transforme celle-ci en moyenne.

#### Solution

Chaque $X_i$ suit la même loi que $X$ en partie B. Pour une loi binomiale de paramètres $N$ et $p$, l’espérance vaut $Np$. La variance vaut $Np(1-p)$. Ici,

$$E(X_i)=75\times0{,}108$$

$$E(X_i)=8{,}1$$

$$V(X_i)=75\times0{,}108\times0{,}892$$

$$V(X_i)=7{,}2252$$

Par linéarité, l’espérance de la somme est $n\times8{,}1$. Le facteur $1/n$ donne

$$\boxed{E(M_n)=8{,}1}$$

Grâce à l’indépendance, la variance de la somme est $n\times7{,}2252$. Le facteur $1/n$ dans la moyenne devient $1/n^2$ dans le calcul de variance. D’où

$$V(M_n)=\frac{n\times7{,}2252}{n^2}$$

$$\boxed{V(M_n)=\frac{7{,}2252}{n}}$$

### Q2

> [!INDICATION]
> Reconnaître un écart à l’espérance. Dans l’inégalité de Bienaymé–Tchebychev, remplacer l’écart et la variance par les quantités de cette question.

#### Solution

L’inégalité de Bienaymé–Tchebychev, pour une variable $Y$ et un réel $a>0$, s’écrit

$$P\bigl(|Y-E(Y)|\ge a\bigr)\le\frac{V(Y)}{a^2}$$

On l’applique à $Y=M_n$ avec $a=2$. L’espérance de $M_n$ vaut $8{,}1$. Ainsi,

$$P\bigl(|M_n-8{,}1|\ge2\bigr)\le\frac{7{,}2252}{4n}$$

$$\boxed{P\bigl(|M_n-8{,}1|\ge2\bigr)\le\frac{1{,}8063}{n}}$$

### Q3

> [!INDICATION]
> Utiliser le complément de l’événement majoré. Chercher ensuite à partir de quel entier la borne obtenue suffit pour atteindre la probabilité demandée.

#### Solution

Être à un écart strictement inférieur à $2$ de la moyenne théorique est l’événement contraire de celui étudié à la question précédente. On obtient

$$P\bigl(|M_n-8{,}1|<2\bigr)\ge1-\frac{1{,}8063}{n}$$

Pour garantir la probabilité souhaitée, on impose à cette borne inférieure d’être au moins égale à $0{,}95$. Comme $n$ est positif, cela revient à

$$0{,}05n\ge1{,}8063$$

$$n\ge36{,}126$$

Le plus petit entier qui satisfait cette condition suffisante est $37$. Dans le modèle, **à partir de 37 compétitions**, il y a au moins 95 % de chances que le nombre moyen de lames non conformes par échantillon soit strictement compris entre $6{,}1$ et $10{,}1$.

> [!METHODE]
> Une borne inférieure sur une probabilité donne une condition suffisante. Dans l’interprétation, employer « au moins » et préciser quelle moyenne est observée.

## Exercice 2 (5 points)

Chaque affirmation appelle sa propre preuve. Pour une équation différentielle, vérifier l’identité requise sur tout le domaine. Pour une suite, identifier si la question porte sur un terme, sa limite ou la somme de plusieurs termes.

### Q1

> [!INDICATION]
> Dans le membre qui contient $y$ et $y'$, remplacer ces deux expressions par la fonction proposée et par sa dérivée.

#### Solution

La fonction proposée, $f(x)=4\mathrm e^{-x}+\cos x+\sin x$, est dérivable sur $\mathbb R$. En dérivant $4\mathrm e^{-x}$, le facteur $-1$ provient de la dérivée de l’exposant. On obtient

$$f'(x)=-4\mathrm e^{-x}-\sin x+\cos x$$

Dans la somme $f'(x)+f(x)$, les termes exponentiels s’annulent et les sinus s’annulent. Il reste, pour tout réel $x$,

$$f'(x)+f(x)=2\cos x$$

La fonction vérifie bien l’équation différentielle sur son domaine. **L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Traduire l’intersection par un zéro de la différence $f-g$. Chercher une solution simple, puis un moyen de prouver son unicité.

> [!INDICATION]
> Étudier le signe de la dérivée de la différence à l’aide d’un encadrement du cosinus.

#### Solution

Les abscisses des points communs sont les zéros de la fonction $h$ définie sur $\mathbb R$ par $h(x)=2x-\sin x$. On a

$$h'(x)=2-\cos x$$

Pour tout $x$, le cosinus vaut au plus $1$. Donc $h'(x)\ge1$ et $h$ est strictement croissante sur $\mathbb R$.

Une fonction strictement croissante prend une valeur donnée au plus une fois. Comme $h(0)=0$, l’équation $h(x)=0$ admet une unique solution.

**L’affirmation 2 est vraie.** Les deux fonctions valent $0$ en $0$, donc le point d’intersection est $(0\,;\,0)$.

### Q3

> [!INDICATION]
> Diviser le terme dominant du numérateur par celui du dénominateur pour repérer une limite possible. Soustraire cette limite candidate et majorer l’écart à l’aide de $|\sin(n)|\le1$.

#### Solution

Le numérateur est la somme de $2n$ et d’un terme borné. On compare donc $v_n$ à $2$. Après mise au même dénominateur,

$$v_n-2=\frac{\sin(n)-2}{n+1}$$

Pour tout $n$, la valeur absolue de $\sin(n)-2$ est au plus $3$. Il vient

$$|v_n-2|\le\frac3{n+1}$$

Le membre de droite tend vers $0$. Par encadrement, l’écart à $2$ tend vers $0$ et la suite converge vers $2$. **L’affirmation 3 est fausse.**

### Q4

> [!INDICATION]
> Vérifier la formule au premier rang. Pour l’hérédité, remplacer $u_n$ par la valeur supposée dans la relation qui donne $u_{n+1}$, puis reconnaître une identité remarquable.

#### Solution

L’égalité est vraie au rang $1$ car $u_1=1$. Soit $n\ge1$. Si $u_n=n^2$, alors la relation de récurrence donne

$$u_{n+1}=n^2+2n+1$$

$$u_{n+1}=(n+1)^2$$

L’égalité est donc vraie au rang $n+1$ sous l’hypothèse qu’elle est vraie au rang $n$. Par récurrence, $u_n=n^2$ pour tout $n\ge1$. **L’affirmation 4 est vraie.**

### Q5

> [!INDICATION]
> Écrire $\mathrm e^{-n}$ comme une puissance d’un nombre fixe. Compter les termes de la somme du rang $0$ au rang $n$ avant d’en chercher la limite.

#### Solution

Posons $q=\mathrm e^{-1}$. Alors $u_n=q^n$ et la suite est géométrique de premier terme $1$. La somme comprend $n+1$ termes. La formule de la somme géométrique donne

$$S_n=\frac{1-q^{n+1}}{1-q}$$

Comme $0<q<1$, la puissance $q^{n+1}$ tend vers $0$. Donc

$$\lim_{n\to+\infty}S_n=\frac{1}{1-\mathrm e^{-1}}$$

En multipliant le numérateur et le dénominateur par $\mathrm e$, on obtient

$$\boxed{\lim_{n\to+\infty}S_n=\frac{\mathrm e}{\mathrm e-1}}$$

**L’affirmation 5 est vraie.**

## Exercice 3 (4 points)

Dans le repère orthonormal du cube, le produit scalaire se calcule comme la somme des produits des coordonnées de même rang. Un vecteur non nul est normal à un plan dès qu’il est orthogonal à deux vecteurs non colinéaires de ce plan.

### Q1

> [!INDICATION]
> Suivre les axes du repère pour placer les sommets qui sont des extrémités des trois segments. Pour chaque milieu, faire la moyenne coordonnée par coordonnée.

#### Solution

L’origine est $A(0\,;\,0\,;\,0)$ et les trois axes suivent les arêtes issues de $A$. Le point $E$ a pour coordonnées $(0\,;\,0\,;\,1)$, et le point $F$ s’obtient en ajoutant une unité à l’abscisse de $E$.

Le point $H$ s’obtient en ajoutant une unité à l’ordonnée de $E$. On a donc $F(1\,;\,0\,;\,1)$ et $H(0\,;\,1\,;\,1)$.

Sur $[EF]$, seule l’abscisse varie. Sur $[EH]$, seule l’ordonnée varie. Sur $[AE]$, seule la cote varie. Les milieux sont

$$\boxed{I\left(\frac12\,;\,0\,;\,1\right)}$$

$$\boxed{J\left(0\,;\,\frac12\,;\,1\right)}$$

$$\boxed{K\left(0\,;\,0\,;\,\frac12\right)}$$

### Q2a

> [!INDICATION]
> L’origine commune des deux vecteurs simplifie leurs coordonnées. Utiliser la formule du produit scalaire dans le repère orthonormal.

#### Solution

Comme $A$ est l’origine, les vecteurs $\overrightarrow{AI}$ et $\overrightarrow{AJ}$ ont les coordonnées de leurs extrémités. On calcule

$$\overrightarrow{AI}\cdot\overrightarrow{AJ}=\frac12\times0+0\times\frac12+1\times1$$

Le terme lié aux cotes est le seul qui soit non nul.

$$\boxed{\overrightarrow{AI}\cdot\overrightarrow{AJ}=1}$$

### Q2b

> [!INDICATION]
> Calculer les normes à partir des coordonnées et utiliser la formule du produit scalaire qui fait intervenir le cosinus. Vérifier le mode degrés de la calculatrice.

#### Solution

La norme de $\overrightarrow{AI}$ vaut $\sqrt{(1/2)^2+1^2}$, soit $\sqrt5/2$. La norme de $\overrightarrow{AJ}$ a la même valeur. Le produit scalaire est égal au produit des deux normes et du cosinus de l’angle. On isole ce cosinus.

$$\cos\bigl(\widehat{IAJ}\bigr)=\frac{\overrightarrow{AI}\cdot\overrightarrow{AJ}}{\lVert\overrightarrow{AI}\rVert\,\lVert\overrightarrow{AJ}\rVert}$$

$$\cos\bigl(\widehat{IAJ}\bigr)=\frac45$$

La mesure cherchée appartient à $[0^\circ\,;\,180^\circ]$. En appliquant la fonction arccosinus et en arrondissant au dixième de degré, on obtient

$$\boxed{\widehat{IAJ}\approx36{,}9^\circ}$$

### Q3a

> [!INDICATION]
> Calculer les coordonnées de $\overrightarrow{KC}$. Choisir deux vecteurs du plan qui donnent deux directions distinctes et vérifier l’orthogonalité à chacun.

#### Solution

Pour atteindre $C$, on peut suivre les arêtes de $A$ à $B$ puis de $B$ à $C$.

Les deux déplacements sont donnés par $\overrightarrow{AB}$ et $\overrightarrow{AD}$. On a $C(1\,;\,1\,;\,0)$. Le vecteur $\overrightarrow{KC}$ a donc pour coordonnées $\left(1\,;\,1\,;\,-\frac12\right)$.

La première coordonnée de $\overrightarrow{AI}$ est non nulle. Celle de $\overrightarrow{AJ}$ est nulle alors que ce dernier vecteur est non nul. Ces vecteurs sont donc non colinéaires et dirigent le plan. On vérifie les deux produits scalaires.

$$\overrightarrow{KC}\cdot\overrightarrow{AI}=\frac12+0-\frac12$$

$$\overrightarrow{KC}\cdot\overrightarrow{AJ}=0+\frac12-\frac12$$

Les deux résultats sont nuls. Le vecteur $\overrightarrow{KC}$ est non nul et orthogonal à ces deux directions. **Il est donc normal au plan $(AIJ)$.**

### Q3b

> [!INDICATION]
> Utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Pour déterminer le terme constant, prendre un point connu du plan.

#### Solution

Un plan de vecteur normal de coordonnées $(a\,;\,b\,;\,c)$ possède une équation de la forme $ax+by+cz+d=0$. Les coordonnées de $\overrightarrow{KC}$ donnent ici

$$x+y-\frac12z+d=0$$

L’origine $A$ appartient au plan, donc $d=0$. Une équation cartésienne de $(AIJ)$ est

$$\boxed{x+y-\frac12z=0}$$

### Q4a

> [!INDICATION]
> Le projeté se trouve sur la perpendiculaire au plan passant par $C$. Identifier cette droite, puis insérer ses coordonnées paramétriques dans l’équation du plan.

#### Solution

La droite $(KC)$ passe par $C$ et sa direction est donnée par un vecteur normal à $(AIJ)$. Elle coupe ce plan en $L$. En prenant $K$ comme point de départ, on obtient la représentation paramétrique suivante pour $t\in\mathbb R$.

$$
\begin{cases}
x=t\\
y=t\\
z=\dfrac{1-t}{2}
\end{cases}
$$

On remplace les coordonnées dans l’équation du plan.

$$t+t-\frac12\,\frac{1-t}{2}=0$$

$$\frac{9t-1}{4}=0$$

La solution est $t=\frac19$. En reportant cette valeur dans les trois coordonnées, on obtient

$$\boxed{L\left(\frac19\,;\,\frac19\,;\,\frac49\right)}$$

> [!METHODE]
> Pour trouver un projeté, paramétrer d’abord la droite perpendiculaire passant par le point à projeter. Puis utiliser l’équation du plan pour trouver le paramètre du point d’intersection.

### Q4b

> [!INDICATION]
> Relier la distance au plan à un segment dont les extrémités sont connues. On peut utiliser les coordonnées des extrémités ou l’écart entre les deux valeurs du paramètre sur $(KC)$.

#### Solution

La distance du point $C$ au plan est la longueur $CL$.

Dans la représentation de la question précédente, le point $C$ correspond à $t=1$ et $L$ à $t=\frac19$. Le déplacement de $C$ vers $L$ vaut donc

$$\overrightarrow{CL}=-\frac89\overrightarrow{KC}$$

La longueur est le produit de la valeur absolue du coefficient et de la norme de $\overrightarrow{KC}$. On obtient

$$CL=\frac89\sqrt{1^2+1^2+\left(-\frac12\right)^2}$$

$$CL=\frac89\times\frac32$$

$$\boxed{CL=\frac43}$$

### Q5a

> [!INDICATION]
> Soustraire les coordonnées de $I$ à celles de $M$. Pour un point courant, ajouter un multiple de ce vecteur aux coordonnées de $I$.

#### Solution

Le point $M$ a pour coordonnées $(1\,;\,m\,;\,1)$. En soustrayant les coordonnées de $I$, on trouve celles du vecteur directeur $\overrightarrow{IM}$, soit $\left(\frac12\,;\,m\,;\,0\right)$. Son abscisse est non nulle pour toute valeur de $m$. La droite est bien définie.

Un point $P$ de la droite $(IM)$ vérifie $\overrightarrow{IP}=s\overrightarrow{IM}$ pour un réel $s$. On obtient ainsi, pour $s\in\mathbb R$,

$$
\begin{cases}
x=\dfrac12s+\dfrac12\\
y=ms\\
z=1
\end{cases}
$$

### Q5b

> [!INDICATION]
> Vérifier d’abord si les droites peuvent être parallèles. Pour une intersection, commencer par la coordonnée imposée par la droite $(IM)$.

> [!INDICATION]
> Une fois le point candidat déterminé sur $(KC)$, reporter son abscisse puis son ordonnée dans la représentation de $(IM)$.

#### Solution

La troisième coordonnée de $\overrightarrow{IM}$ est nulle et celle de $\overrightarrow{KC}$ vaut $-\frac12$. Les deux vecteurs sont non nuls et ont donc des directions distinctes. Parmi les droites non parallèles, la coplanarité équivaut à l’existence d’un point commun.

La droite $(IM)$ est dans le plan horizontal de cote $1$. Sur $(KC)$, on détermine le point à cette cote en résolvant

$$\frac{1-t}{2}=1$$

On trouve $t=-1$. Le seul point d’intersection possible est donc $P(-1\,;\,-1\,;\,1)$. Pour atteindre son abscisse sur $(IM)$, il faut

$$\frac12s+\frac12=-1$$

On trouve $s=-3$. À ce paramètre, l’ordonnée de $(IM)$ vaut $-3m$. L’égalité avec l’ordonnée de $P$ donne

$$-3m=-1$$

$$m=\frac13$$

Pour cette valeur, les trois coordonnées coïncident et les droites se coupent. **Non, les deux droites sont coplanaires uniquement pour $m=\frac13$.**

## Exercice 4 (6 points)

## Partie A — Étude de la fonction

Le signe de la dérivée renseigne sur les variations. Le signe de la dérivée seconde renseigne sur la convexité et permet de situer la courbe par rapport à une tangente.

### Q1a

> [!INDICATION]
> Au voisinage de zéro, écrire la fonction comme un produit. À l’infini, isoler le quotient $\ln(x)/x$ pour utiliser une croissance comparée usuelle.

#### Solution

Au voisinage de $0$ par valeurs positives, $\ln x$ tend vers $-\infty$. Le facteur $1/x^2$ tend vers $+\infty$. Leur produit tend vers $-\infty$.

$$\boxed{\lim_{x\to0^+}f(x)=-\infty}$$

À l’infini, on décompose la fonction de la manière suivante.

$$f(x)=\frac{\ln x}{x}\,\frac1x$$

Le premier facteur tend vers $0$ par croissances comparées. Le second tend également vers $0$. D’où

$$\boxed{\lim_{x\to+\infty}f(x)=0}$$

### Q1b

> [!INDICATION]
> Relier une limite infinie en une abscisse finie et une limite finie à l’infini aux deux types d’asymptotes correspondants.

#### Solution

Les ordonnées deviennent arbitrairement négatives lorsque l’abscisse se rapproche de $0$ par la droite. La courbe $\mathcal C_f$ admet donc **l’asymptote verticale $x=0$**.

À l’autre extrémité du domaine, les ordonnées tendent vers $0$ lorsque l’abscisse augmente indéfiniment. La courbe admet **l’asymptote horizontale $y=0$ en $+\infty$**. Pour $x>1$, le logarithme est positif et la courbe approche cette asymptote par le dessus.

### Q2

> [!INDICATION]
> Écrire $f$ comme le produit de $\ln x$ et d’une puissance de $x$. Dériver les deux facteurs puis mettre les deux termes au même dénominateur.

#### Solution

Sur $]0\,;\,+\infty[$, la dérivée de $\ln x$ vaut $1/x$. La dérivée de $x^{-2}$ vaut $-2x^{-3}$. La formule de dérivation du produit donne

$$f'(x)=\frac1x\,x^{-2}-2(\ln x)x^{-3}$$

Les deux termes sont des multiples de $x^{-3}$. Après factorisation,

$$\boxed{f'(x)=\frac{1-2\ln x}{x^3}}$$

### Q3

> [!INDICATION]
> Le signe de la dérivée est celui de son numérateur. Trouver son zéro en utilisant l’exponentielle, puis employer la monotonie du logarithme pour le signe de part et d’autre.

#### Solution

Le dénominateur de $f'(x)$ est strictement positif. Le numérateur s’annule lorsque $\ln x=\frac12$, soit en $x=\sqrt{\mathrm e}$. Il est positif avant cette abscisse et négatif après, puisque $\ln$ est strictement croissante.

On évalue la fonction à l’abscisse du changement de signe.

$$f(\sqrt{\mathrm e})=\frac{1}{2\mathrm e}$$

En reportant les limites de Q1a, on obtient le tableau.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \sqrt{\mathrm e} & & +\infty \\
\hline
f'(x) & & + & 0 & - & \\
\hline
f(x) & -\infty & \nearrow & \dfrac{1}{2\mathrm e} & \searrow & 0
\end{array}
$$

Le changement de signe du positif au négatif donne **un maximum égal à $\frac{1}{2\mathrm e}$**, atteint en $\sqrt{\mathrm e}$. La limite en $0^+$ exclut l’existence d’un minimum.

### Q4

> [!INDICATION]
> Dans la formule de la tangente à l’abscisse $a$, déterminer séparément l’ordonnée du point et la pente pour $a=1$.

#### Solution

L’équation d’une tangente au point d’abscisse $a$ s’écrit

$$y=f(a)+f'(a)(x-a)$$

Ici, $\ln 1=0$, d’où $f(1)=0$. La formule de Q2 donne $f'(1)=1$. La tangente $\Delta$ passe donc par $(1\,;\,0)$ avec une pente égale à $1$.

$$\boxed{y=x-1}$$

### Q5

> [!INDICATION]
> Écrire la dérivée première sous forme d’un produit avec $x^{-3}$. Après dérivation, regrouper les termes en $x^{-4}$.

#### Solution

On dérive $f'(x)=(1-2\ln x)x^{-3}$. La dérivée du premier facteur vaut $-2/x$ et celle du second vaut $-3x^{-4}$. Donc

$$f''(x)=-\frac2x\,x^{-3}-3(1-2\ln x)x^{-4}$$

$$f''(x)=\bigl(-2-3(1-2\ln x)\bigr)x^{-4}$$

$$\boxed{f''(x)=\frac{-5+6\ln x}{x^4}}$$

### Q6a

> [!INDICATION]
> Étudier le signe de $f''$ et vérifier qu’il change de part et d’autre de son zéro. Pour les coordonnées du point d’inflexion, calculer sa hauteur avec la fonction $f$.

#### Solution

Comme $x^4>0$, le signe de $f''(x)$ est celui de $-5+6\ln x$. Ce numérateur est strictement croissant et s’annule quand $\ln x=\frac56$. Posons $c=\mathrm e^{5/6}$.

La dérivée seconde est négative sur $]0\,;\,c[$, nulle en $c$ et positive sur $]c\,;\,+\infty[$. Ainsi, **$f$ est concave sur $]0\,;\,c]$ et convexe sur $[c\,;\,+\infty[$**.

Puisque la convexité change en $c$, $\mathcal C_f$ a un unique point d’inflexion. Son ordonnée est $f(c)$. On utilise $\ln c=\frac56$ et $c^2=\mathrm e^{5/3}$.

$$f(c)=\frac{5}{6\mathrm e^{5/3}}$$

Les coordonnées du point d’inflexion sont donc

$$\boxed{\left(\mathrm e^{5/6}\,;\,\frac{5}{6\mathrm e^{5/3}}\right)}$$

### Q6b

> [!INDICATION]
> Identifier la droite représentée par le membre $x-1$. Sur l’intervalle de concavité, utiliser la position de la courbe par rapport à une tangente.

#### Solution

Sur un intervalle où une fonction dérivable est concave, sa courbe est située en dessous de ses tangentes. L’abscisse $1$ du point $A$ appartient à l’intervalle de concavité $]0\,;\,\mathrm e^{5/6}]$. La tangente en ce point a pour équation $y=x-1$ d’après Q4. On a donc, pour tout $x$ de l’intervalle,

$$\boxed{x-1\ge\frac{\ln x}{x^2}}$$

### Q7

> [!INDICATION]
> Comparer l’abscisse du point d’inflexion à celle du maximum. Au-delà du point d’inflexion, comparer le sens de variation de $f(x)$ à celui de $x-1$.

#### Solution

Posons $c=\mathrm e^{5/6}$. Comme $\frac56>\frac12$, on a $c>\sqrt{\mathrm e}$. D’après le tableau de Q3, la fonction $f$ est décroissante sur $[c\,;\,+\infty[$. Donc, pour tout $x\ge c$,

$$f(x)\le f(c)$$

Au point $c$, le résultat de Q6b donne

$$f(c)\le c-1$$

La fonction $x\mapsto x-1$ est croissante, d’où

$$c-1\le x-1$$

Ces trois comparaisons donnent, pour tout $x\in[c\,;\,+\infty[$,

$$\boxed{x-1\ge\frac{\ln x}{x^2}}$$

> [!METHODE]
> Pour montrer que $f(x)\le g(x)$ sur $[c\,;\,+\infty[$, vérifier d’abord que $f(c)\le g(c)$. Si $f$ décroît et que $g$ croît sur cet intervalle, comparer chaque fonction à sa valeur en $c$.

## Partie B — Suite d’intégrales

Sur un intervalle où $f$ est continue et positive ou nulle, son intégrale représente une aire en unités d’aire. La relation de Chasles permet de comparer deux aires qui ont la même borne de départ.

### Q1

> [!INDICATION]
> Vérifier le signe de $\ln x$ pour $x\ge1$. Relever ensuite les deux bornes verticales du domaine et les courbes qui le bordent.

#### Solution

Comme $\ln 1=0$ et que le logarithme est croissant, $\ln x\ge0$ sur $[1\,;\,+\infty[$. Le dénominateur étant positif, $f$ est positive ou nulle sur ce même intervalle.

**$I_n$ est l’aire**, en unités d’aire, de la région comprise entre $\mathcal C_f$ et l’axe des abscisses. Les droites $x=1$ et $x=n$ limitent la région.

Pour $n=1$, les deux droites coïncident et l’aire est nulle.

### Q2

> [!INDICATION]
> Écrire la différence de deux termes consécutifs. La relation de Chasles isole la nouvelle portion d’aire.

#### Solution

Pour comparer $I_{n+1}$ à $I_n$, on décompose la première intégrale en une partie de $1$ à $n$ et une autre de $n$ à $n+1$. La relation de Chasles donne

$$I_{n+1}-I_n=\int_n^{n+1} f(x)\,\mathrm dx$$

Pour tout $n\ge1$, la fonction $f$ est continue et strictement positive sur $]n\,;\,n+1[$. En effet, $x>1$ sur cet intervalle. L’intégrale est donc strictement positive. **La suite $(I_n)$ est strictement croissante.**

### Q3

> [!INDICATION]
> Repérer le rectangle déjà compté par l’initialisation de la somme. Pour chaque rectangle suivant, lire sa largeur puis l’abscisse à laquelle la courbe fournit la hauteur.

> [!INDICATION]
> Vérifier les valeurs de $i$ parcourues par la boucle. Traduire l’aire d’un rectangle en un terme à ajouter à la somme accumulée.

#### Solution

Le graphique découpe $[1\,;\,10]$ en neuf intervalles de largeur $1$. Sur $[1\,;\,2]$, le bord supérieur du premier rectangle passe par le sommet de la courbe. Sa hauteur est $f(\sqrt{\mathrm e})$, soit $1/(2\mathrm e)$, ce qui explique l’initialisation.

Sur $[2\,;\,10]$, la fonction est décroissante. Pour chaque base $[i\,;\,i+1]$, le bord supérieur du rectangle rejoint la courbe à gauche, donc sa hauteur est $f(i)$. Son aire vaut

$$f(i)\times1=\frac{\ln i}{i^2}$$

La boucle `range(2, 10)` parcourt les entiers de $2$ à $9$. La fonction Python `log` calcule le logarithme népérien. On complète le script ainsi.

```python
from math import *

S = 1 / (2 * exp(1))
for i in range(2, 10):
    S = S + log(i) / i**2
print(S)
```

Le script affiche **environ $0{,}7794$**. Sur chaque intervalle, le rectangle a pour hauteur la valeur maximale de $f$ sur cet intervalle. La somme approche donc $I_{10}$ par excès.

### Q4

> [!INDICATION]
> Pour l’intégration par parties, dériver le logarithme et chercher une primitive de $x^{-2}$. Observer la puissance de $x$ dans l’intégrale restante.

#### Solution

L’intégration par parties s’écrit

$$\int_1^n u(x)v'(x)\,\mathrm dx=\bigl[u(x)v(x)\bigr]_1^n-\int_1^n u'(x)v(x)\,\mathrm dx$$

On prend $u(x)=\ln x$ et $v'(x)=x^{-2}$. Alors $u'(x)=1/x$ et on peut prendre $v(x)=-1/x$. Ainsi,

$$I_n=\left[-\frac{\ln x}{x}\right]_1^n+\int_1^n\frac{\mathrm dx}{x^2}$$

Une primitive de $1/x^2$ est $-1/x$. En groupant les deux termes à évaluer entre les bornes, on obtient

$$I_n=\left[-\frac{\ln x+1}{x}\right]_1^n$$

On soustrait la valeur $-1$, obtenue en $x=1$, à la valeur $-(1+\ln n)/n$, obtenue à la borne supérieure.

$$I_n=1-\frac{1+\ln n}{n}$$

$$\boxed{I_n=\frac{n-1-\ln n}{n}}$$

Cette expression donne bien $I_1=0$. Pour $n=10$, elle donne $I_{10}\approx0{,}6697$, ce qui permet de situer l’approximation par rectangles.

### Q5

> [!INDICATION]
> Décomposer le quotient obtenu à la question précédente. Identifier la croissance comparée qui s’applique au terme avec le logarithme.

#### Solution

On sépare les trois termes du numérateur.

$$I_n=1-\frac1n-\frac{\ln n}{n}$$

On a $1/n\to0$ et $\ln(n)/n\to0$, ce dernier résultat venant des croissances comparées. Il en résulte

$$\boxed{\lim_{n\to+\infty}I_n=1}$$

Chaque $I_n$ est inférieur à $1$, puisque $(1+\ln n)/n$ est strictement positif. Les aires croissent donc vers une unité d’aire.

## Bilan

- **Probabilités** — Dans un arbre, multiplier les poids d’un chemin et additionner les probabilités de chemins disjoints. Pour conditionner, lire la population désignée par « sachant que ». Revoir les probabilités binomiales cumulées et la variance d’une moyenne avant de réutiliser l’inégalité de Bienaymé–Tchebychev.
- **Suites et équation différentielle** — Remplacer directement la fonction et sa dérivée dans l’équation. Pour une suite perturbée par un terme borné, encadrer son écart à la limite pressentie. Dans une somme géométrique, compter les termes à partir du premier indice.
- **Géométrie dans l’espace** — Construire un projeté comme l’intersection d’une droite normale et d’un plan. Pour tester deux droites, commencer par leurs directions, puis rechercher un point commun à partir de la coordonnée la plus simple.
- **Analyse et intégrales** — Construire le tableau de variation avec $f'$ et étudier la concavité avec $f''$. Repérer la largeur et la hauteur de chaque rectangle avant d’écrire une boucle. Dans une intégration par parties avec un logarithme, dériver celui-ci fait apparaître un facteur $1/x$.
