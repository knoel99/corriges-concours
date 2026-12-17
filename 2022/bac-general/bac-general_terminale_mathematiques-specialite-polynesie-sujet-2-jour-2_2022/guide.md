# Bac général Terminale — Mathématiques (spécialité) — Polynésie sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9f1427e83a48a7202d3aa521d0e0892e00191ef1#diff-d008011ac36ac3a594e25db5129ea2e7039206d502c76ac2d16a51df5b11e609) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre et traite uniquement ceux-ci sur sa copie. Chaque exercice vaut sept points et le total est ramené sur vingt. Les calculatrices avec mode examen actif et les calculatrices sans mémoire de type collège sont autorisées.

Le QCM de l’exercice 1 vérifie des réflexes courts sur les dérivées, les primitives, les limites et les puissances. L’exercice 2 part de probabilités conditionnelles, puis passe au modèle binomial et à un calcul de seuil. L’exercice 3 demande d’étudier une suite définie par récurrence, jusqu’à interpréter sa limite dans un programme Python. L’exercice 4 obtient une même distance de deux façons, par projection orthogonale et par un calcul de volume.

Pour choisir vos exercices, parcourez aussi leurs dernières questions. Le calcul de $u_1$ et les coordonnées des sommets du cube offrent des entrées rapides. La récurrence et les deux dernières questions de géométrie demandent une rédaction plus développée. En consacrant environ 70 minutes à chacun des trois exercices retenus, vous gardez une demi-heure pour le choix et la relecture.

## Exercice 1 — Fonctions, primitives, probabilités

Pour le QCM, indiquez le numéro de chaque question et une seule lettre de réponse. Aucune justification n’est demandée. Les calculs ci-dessous montrent comment vérifier chaque choix.

### Q1

> [!INDICATION]
> Repérez les deux facteurs de $x\ln x$ et appliquez la formule de dérivation d’un produit.

#### Solution

La dérivée de $\ln x$ est $\frac1x$ sur son domaine. On applique la formule $(uv)'=u'v+uv'$ au produit, puis on dérive les deux termes restants.

$$
f'(x)=1\cdot\ln x+x\frac1x-1
$$

Comme $x\frac1x=1$, les deux termes constants s’annulent.

$$
f'(x)=\ln x
$$

**Réponse a.**

### Q2

> [!INDICATION]
> Développez le produit pour isoler le terme contenant le logarithme.

> [!INDICATION]
> Faites apparaître le produit $x\ln x$, dont la limite en $0^+$ est une limite de référence.

#### Solution

Sur $]0\,;\,+\infty[$, on peut écrire

$$
g(x)=x^2-x(x\ln x)
$$

Le résultat de croissance comparée au voisinage de $0$ est

$$
\lim_{x\to 0^+}x\ln x=0
$$

Quand $x$ tend vers zéro par valeurs positives, le terme $x^2$ et le produit $x(x\ln x)$ tendent donc tous les deux vers zéro.

$$
\lim_{x\to 0^+}g(x)=0
$$

**Réponse c.**

### Q3

> [!INDICATION]
> Mettez $x$ en facteur, puis cherchez à factoriser le trinôme restant.

#### Solution

On commence par mettre en évidence le facteur commun.

$$
f(x)=x(x^2-0{,}9x-0{,}1)
$$

Le trinôme s’annule en $1$. Le produit $(x-1)(x+0{,}1)$ redonne bien ce trinôme par développement. On obtient

$$
f(x)=x(x-1)(x+0{,}1)
$$

Un produit est nul dès que l’un de ses facteurs est nul et uniquement dans ce cas. On trouve les trois racines distinctes $0$, $1$ et $-0{,}1$.

**Réponse d.**

### Q4

> [!INDICATION]
> Dérivez $H(2x)$ en tenant compte de la dérivée de $2x$, puis cherchez le coefficient qui compense le facteur obtenu.

#### Solution

Dans la dérivation d’une composée, on multiplie par la dérivée de la fonction intérieure. Pour $H(2x)$, ce facteur vaut $2$. Comme $H'=h$, la fonction $K$ définie par $K(x)=\frac12 H(2x)$ vérifie

$$
K'(x)=\tfrac12\cdot 2H'(2x)
$$

$$
K'(x)=h(2x)
$$

Cette dérivée est exactement $k(x)$. **Réponse c.**

### Q5

> [!INDICATION]
> Calculez l’ordonnée et le coefficient directeur de la tangente au point d’abscisse $1$.

#### Solution

La tangente au point d’abscisse $a$ passe par le point de la courbe d’ordonnée $f(a)$ et a pour pente $f'(a)$. Son équation s’écrit

$$
y=f'(a)(x-a)+f(a)
$$

Pour $f(x)=x\mathrm e^x$, la formule du produit donne

$$
f'(x)=(1+x)\mathrm e^x
$$

Au point d’abscisse $1$, on a $f(1)=\mathrm e$ et $f'(1)=2\mathrm e$. La tangente a donc l’équation

$$
y=2\mathrm e(x-1)+\mathrm e
$$

$$
y=2\mathrm e x-\mathrm e
$$

**Réponse b.**

### Q6

> [!INDICATION]
> Examinez le sens de variation des puissances lorsqu’on augmente l’exposant d’une unité. Comparez deux puissances successives proposées par les réponses.

#### Solution

Passer de l’exposant entier $n$ à l’exposant $n+1$ multiplie une quantité positive par $0{,}2$, donc la diminue strictement. Cherchons deux puissances consécutives de part et d’autre de $0{,}001$.

$$
(0{,}2)^4=0{,}0016
$$

$$
(0{,}2)^5=0{,}00032
$$

La puissance d’exposant $4$ dépasse le seuil et celle d’exposant $5$ est déjà inférieure au seuil. La décroissance prouve que l’ensemble des solutions est donné par $n\ge 5$.

**Réponse d.**

## Exercice 2, partie 1 — Probabilités conditionnelles

La première information porte sur l’ensemble des casques. Les deux taux de défaut portent chacun sur une catégorie, les casques contrefaits et les casques non contrefaits. Un arbre pondéré permet de garder ces populations de référence visibles.

### Q1

> [!INDICATION]
> Dans un arbre pondéré, suivez le chemin où le casque est d’abord classé comme contrefait, puis identifié comme défectueux.

#### Solution

Les deux niveaux de l’arbre sont décrits dans le tableau. Pour chaque catégorie $E$, les deux dernières colonnes donnent les probabilités conditionnelles de défaut et d’absence de défaut.

$$
\begin{array}{c|ccc}
E & P(E) & P_E(D) & P_E(\overline D)\\ \hline
C & 0{,}20 & 0{,}10 & 0{,}90\\
\overline C & 0{,}80 & 0{,}02 & 0{,}98
\end{array}
$$

On multiplie la probabilité de la première branche par la probabilité conditionnelle portée par la seconde branche.

$$
P(C\cap D)=P(C)P_C(D)
$$

$$
P(C\cap D)=0{,}20\times 0{,}10
$$

$$
\boxed{P(C\cap D)=0{,}020}
$$

### Q2

> [!INDICATION]
> Repérez les deux chemins qui aboutissent à un défaut. Appliquez la formule des probabilités totales.

#### Solution

L’événement $D$ est la réunion disjointe de $C\cap D$ et de $\overline C\cap D$. On connaît déjà la probabilité du premier chemin. Pour le chemin qui part de $\overline C$, on utilise

$$
P(\overline C\cap D)=P(\overline C)P_{\overline C}(D)
$$

$$
P(\overline C\cap D)=0{,}80\times 0{,}02
$$

$$
P(\overline C\cap D)=0{,}016
$$

On additionne les deux contributions.

$$
P(D)=P(C\cap D)+P(\overline C\cap D)
$$

$$
\boxed{P(D)=0{,}036}
$$

### Q3

> [!INDICATION]
> Traduisez « le casque a un défaut » en précisant l’événement qui conditionne la probabilité cherchée.

#### Solution

On se place parmi les casques présentant un défaut. Dans cette population, la proportion de casques contrefaits est la probabilité de $C\cap D$ ramenée à celle de $D$.

$$
P_D(C)=\frac{P(C\cap D)}{P(D)}
$$

$$
P_D(C)=\frac{0{,}020}{0{,}036}
$$

$$
P_D(C)=\frac59
$$

$$
\boxed{P_D(C)\approx 0{,}556}
$$

## Exercice 2, partie 2 — Loi binomiale

Une loi binomiale compte les succès dans un nombre fixé d’épreuves de Bernoulli indépendantes, toutes de même probabilité de succès. Le mot « succès » désigne ici l’événement que l’on choisit de compter.

### Q1a

> [!INDICATION]
> Identifiez le succès d’un tirage et expliquez l’effet de la remise sur les répétitions.

#### Solution

Pour un casque, on observe deux issues, « présence d’un défaut » et « absence d’un défaut ». Le succès est la présence d’un défaut, de probabilité $p=0{,}036$ d’après la partie 1. La remise permet de modéliser les tirages comme indépendants et de garder la même probabilité de succès à chaque tirage.

La variable $X$ compte les succès en 35 tirages. Ainsi,

$$
\boxed{X\sim\mathcal B(35\,;\,0{,}036)}
$$

### Q1b

> [!INDICATION]
> Fixez d’abord la place de l’unique casque défectueux dans la commande, puis comptez les places possibles.

#### Solution

À place fixée, l’indépendance donne un facteur $0{,}036$ pour le casque défectueux et 34 facteurs $0{,}964$ pour les autres casques. Les $\binom{35}{1}$ choix de la place du casque défectueux donnent des événements disjoints. On retrouve la formule de la loi binomiale.

$$
P(X=1)=\binom{35}{1}(0{,}036)(0{,}964)^{34}
$$

$$
\boxed{P(X=1)\approx 0{,}362}
$$

### Q1c

> [!INDICATION]
> Faites la liste des valeurs possibles de $X$ qui vérifient l’inégalité, puis utilisez la question précédente.

#### Solution

La variable $X$ est entière et positive ou nulle. L’événement $X\le 1$ est la réunion disjointe des événements $X=0$ et $X=1$. La probabilité de n’avoir aucun casque défectueux vaut

$$
P(X=0)=(0{,}964)^{35}
$$

On ajoute à cette valeur l’expression de la probabilité d’avoir un seul casque défectueux, puis on arrondit la somme.

$$
P(X\le 1)=(0{,}964)^{35}+35\times 0{,}036\times(0{,}964)^{34}
$$

$$
\boxed{P(X\le 1)\approx 0{,}639}
$$

### Q2

> [!INDICATION]
> Pour « au moins un », calculez d’abord la probabilité de l’événement contraire.

> [!INDICATION]
> Utilisez le logarithme pour isoler $n$. Quel est le signe du coefficient de $n$ après cette transformation ?

#### Solution

La probabilité d’aucun défaut en $n$ tirages indépendants est $(0{,}964)^n$. Il en résulte

$$
P(X\ge 1)=1-(0{,}964)^n
$$

Dépasser $0{,}99$ pour cette probabilité équivaut à rendre la probabilité d’aucun défaut strictement inférieure à $0{,}01$.

$$
(0{,}964)^n<0{,}01
$$

Le logarithme est strictement croissant sur les réels strictement positifs. On obtient

$$
n\ln(0{,}964)<\ln(0{,}01)
$$

Comme $\ln(0{,}964)$ est négatif, on inverse le sens de l’inégalité en divisant.

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}964)}
$$

Le quotient vaut environ $125{,}605$. Son plus petit entier strictement supérieur est $126$. **Il faut commander au minimum 126 casques.**

> [!PIEGE]
> Si vous contrôlez le seuil en testant 125 puis 126 casques, comparez les probabilités avant de les arrondir. Au millième, les deux probabilités s’affichent à $0{,}990$ et le franchissement du seuil devient invisible.

## Exercice 3 — Suites, fonctions

La fonction $f$ transforme l’effectif d’une année en celui de l’année suivante. Son sens de variation permet de comparer des termes consécutifs. Sa continuité intervient plus tard, quand la convergence de la suite est acquise.

### Q1

> [!INDICATION]
> Associez d’abord l’année 2022 au bon indice dans l’expression $2021+n$.

#### Solution

Le rang $0$ correspond au début de l’année 2021. Le début de l’année 2022 correspond donc à $u_1$.

$$
u_1=0{,}008\times 40\times(200-40)
$$

$$
u_1=51{,}2
$$

Le modèle utilise des valeurs réelles. Pour exprimer l’estimation en oiseaux, on arrondit à l’entier le plus proche. **La population est estimée à environ 51 oiseaux au début de 2022.**

### Q2

> [!INDICATION]
> Écrivez l’équation sous la forme $f(x)-x=0$ pour faire apparaître un facteur commun.

#### Solution

On calcule la différence.

$$
f(x)-x=0{,}008x(200-x)-x
$$

$$
f(x)-x=x(0{,}6-0{,}008x)
$$

La règle du produit nul donne $x=0$ ou $0{,}008x=0{,}6$. La seconde équation donne $x=75$. Chacune des deux valeurs est dans l’intervalle demandé.

$$
\boxed{\mathcal S=\{0\,;\,75\}}
$$

### Q3a

> [!INDICATION]
> Calculez $f'(x)$ dans la forme qui permet de lire directement son signe sur $[0\,;\,100]$.

#### Solution

La fonction est polynomiale, donc dérivable. On peut développer sa formule avant de la dériver.

$$
f(x)=1{,}6x-0{,}008x^2
$$

$$
f'(x)=1{,}6-0{,}016x
$$

$$
f'(x)=0{,}016(100-x)
$$

Cette expression est strictement positive pour $0\le x<100$ et nulle en $100$. **La fonction $f$ est strictement croissante sur $[0\,;\,100]$.**

$$
\begin{array}{c|ccc}
x & 0 & & 100\\ \hline
f(x) & 0 & \nearrow & 80
\end{array}
$$

### Q3b

> [!INDICATION]
> Initialisez avec $u_0$ et $u_1$. Au rang suivant, il faut comparer $u_{n+1}$ à $u_{n+2}$ et conserver le même majorant.

> [!INDICATION]
> Appliquez la fonction croissante $f$ à la comparaison des deux termes consécutifs, puis utilisez la valeur de $f(100)$.

#### Solution

Pour l’initialisation, $u_0=40$ et $u_1=51{,}2$. Ces valeurs sont dans $[0\,;\,100]$ et vérifient $u_0\le u_1$.

Supposons qu’au rang $n$, les deux termes consécutifs soient dans $[0\,;\,100]$ et vérifient $u_n\le u_{n+1}$. En appliquant la fonction croissante $f$, on obtient

$$
f(u_n)\le f(u_{n+1})
$$

En reconnaissant les deux termes suivants de la suite, on obtient

$$
u_{n+1}\le u_{n+2}
$$

Par ailleurs, la comparaison de $u_{n+1}$ à $100$ donne

$$
f(u_{n+1})\le f(100)
$$

Ainsi, $u_{n+2}\le 80$ et donc $u_{n+2}\le 100$. L’hypothèse assure que $u_{n+1}$ est positif ou nul. Les trois inégalités sont établies au rang $n+1$.

Par récurrence, on obtient pour tout entier naturel $n$

$$
\boxed{\begin{aligned}
0&\le u_n\\
u_n&\le u_{n+1}\\
u_{n+1}&\le 100
\end{aligned}}
$$

> [!METHODE]
> Pour transmettre une inégalité par $f$, vérifiez d’abord que les deux termes comparés sont dans l’intervalle sur lequel vous connaissez le sens de variation de $f$.

### Q3c

> [!INDICATION]
> Associez l’ordre des deux termes consécutifs et l’existence d’un majorant à un théorème sur les suites.

#### Solution

L’inégalité $u_n\le u_{n+1}$ à tout rang montre que la suite est croissante. Les termes sont tous inférieurs ou égaux à $100$, donc $100$ est un majorant. D’après le théorème de convergence, toute suite croissante et majorée converge. **La suite $(u_n)$ converge.**

### Q3d

> [!INDICATION]
> Passez à la limite dans la relation de récurrence. Pour choisir parmi les valeurs obtenues, utilisez la donnée initiale et la croissance de la suite.

#### Solution

Notons $\ell$ la limite. La suite décalée $(u_{n+1})$ tend aussi vers $\ell$.

Comme $f$ est continue sur l’intervalle d’étude, $f(u_n)$ tend vers $f(\ell)$. On passe donc à la limite dans $u_{n+1}=f(u_n)$.

$$
\ell=f(\ell)
$$

La question 2 donne les deux valeurs candidates, $0$ et $75$. Comme $u_n\ge 40$ pour tout $n$, on a $\ell\ge 40$. La valeur $75$ est la seule compatible avec cet encadrement.

$$
\boxed{\ell=75}
$$

**À long terme, le modèle prévoit une population proche de 75 oiseaux.**

> [!METHODE]
> Pour déterminer une limite par une équation de point fixe, établissez d’abord la convergence, puis vérifiez la continuité de la fonction au point limite. Les bornes de la suite permettent ensuite de choisir la valeur admissible.

### Q4

> [!INDICATION]
> Identifiez la valeur stockée dans la variable `u` après $n$ tours de boucle. Cherchez un majorant strictement inférieur à $100$.

#### Solution

Avant le premier tour de boucle, `n` vaut $0$ et `u` vaut $u_0$. À chaque tour, l’indice augmente de $1$ et `u` prend la valeur du terme suivant. Ainsi, après $n$ tours, `u` vaut $u_n$.

La suite est croissante et converge vers $75$. Si un terme dépassait $75$, tous les termes suivants seraient au moins aussi grands. Cela contredirait la convergence vers $75$. On a donc $u_n\le 75$ à tout rang.

La condition `u < p` reste toujours vraie pour $p=100$. **La boucle tourne indéfiniment et l’instruction `return` n’est jamais atteinte.**

> [!METHODE]
> On peut aussi majorer les termes avant de calculer la limite. D’après le tableau de variations, $f$ envoie $[0\,;\,100]$ dans $[0\,;\,80]$. Dès le rang $1$, chaque terme est ainsi au plus égal à $80$.

## Exercice 4, partie 1 — Première méthode

Pour calculer la distance d’un point à un plan, on peut déterminer le pied de la perpendiculaire issue de ce point. Il faut pour cela reconnaître un vecteur normal au plan, puis trouver le point commun au plan et à la perpendiculaire.

### Q1

> [!INDICATION]
> Lisez les coordonnées à partir du sommet origine $A$ et des trois directions d’arêtes qui définissent le repère.

#### Solution

Le point $A$ est l’origine. On atteint $B$ par un déplacement d’une unité dans la première direction. Pour atteindre $G$ depuis $A$, on avance d’une unité dans chacune des trois directions.

Les coordonnées sont **$A(0\,;\,0\,;\,0)$, $B(1\,;\,0\,;\,0)$ et $G(1\,;\,1\,;\,1)$**.

### Q2

> [!INDICATION]
> Trouvez un vecteur directeur de $(BK)$ et deux vecteurs non colinéaires du plan $(AIG)$.

> [!INDICATION]
> Calculez les deux produits scalaires avec le vecteur directeur de $(BK)$ dans le repère orthonormé.

#### Solution

Le vecteur $\overrightarrow{AI}$ a pour coordonnées $(\tfrac12\,;\,0\,;\,1)$. Celles de $\overrightarrow{AG}$ sont $(1\,;\,1\,;\,1)$. Le premier vecteur est non nul et sa deuxième coordonnée est nulle, alors que la deuxième coordonnée du second vaut $1$. Ils sont donc non colinéaires et donnent deux directions du plan $(AIG)$.

En soustrayant les coordonnées de $B$ à celles de $K$, on obtient

$$
\overrightarrow{BK}=\begin{pmatrix}-1\\ \tfrac12\\ \tfrac12\end{pmatrix}
$$

Dans le repère orthonormé, les produits scalaires se calculent coordonnée par coordonnée.

$$
\begin{aligned}
\overrightarrow{BK}\cdot\overrightarrow{AI}&=-\tfrac12+0+\tfrac12\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{BK}\cdot\overrightarrow{AG}&=-1+\tfrac12+\tfrac12\\
&=0
\end{aligned}
$$

Le vecteur $\overrightarrow{BK}$ est orthogonal à deux directions non colinéaires du plan. **La droite $(BK)$ est donc orthogonale au plan $(AIG)$.**

### Q3

> [!INDICATION]
> Reliez les coefficients de $x$, $y$ et $z$ aux coordonnées d’un vecteur normal. Utilisez ensuite un point du plan pour vérifier le terme constant.

#### Solution

Un plan de vecteur normal non nul $(a\,;\,b\,;\,c)$ a une équation de la forme $ax+by+cz+d=0$. D’après la question précédente, on peut choisir pour vecteur normal $-2\overrightarrow{BK}$.

$$
-2\overrightarrow{BK}=\begin{pmatrix}2\\-1\\-1\end{pmatrix}
$$

Le plan $(AIG)$ a donc une équation de la forme $2x-y-z+d=0$. L’origine $A$ appartient au plan. En évaluant l’équation à l’origine, on trouve $d=0$.

$$
\boxed{2x-y-z=0}
$$

### Q4

> [!INDICATION]
> Partez d’un point de la droite et ajoutez un multiple réel d’un vecteur directeur.

#### Solution

On prend $B$ comme point de départ et $2\overrightarrow{BK}$ comme vecteur directeur, pour utiliser des coordonnées entières. Un point $M$ appartient à $(BK)$ lorsque $\overrightarrow{BM}$ est un multiple de ce vecteur.

**Pour un paramètre réel $t$, on obtient la représentation suivante.**

$$
\begin{cases}
x=1-2t\\
y=t\\
z=t
\end{cases}
$$

Pour $t=\frac12$, on retrouve les coordonnées de $K$.

### Q5

> [!INDICATION]
> Écrivez la condition d’appartenance au plan pour un point donné par la représentation paramétrique de $(BK)$.

#### Solution

Le projeté orthogonal de $B$ appartient à la perpendiculaire au plan passant par $B$, qui est $(BK)$. Il appartient aussi au plan $(AIG)$. Pour trouver son paramètre, on remplace les trois coordonnées dans l’équation cartésienne.

$$
2(1-2t)-t-t=0
$$

$$
2-6t=0
$$

$$
t=\frac13
$$

En reportant cette valeur dans la représentation paramétrique, on obtient les trois coordonnées égales à $\frac13$. Le projeté orthogonal est **$L(\tfrac13\,;\,\tfrac13\,;\,\tfrac13)$**.

### Q6

> [!INDICATION]
> Identifiez le segment qui matérialise la distance cherchée, puis calculez sa longueur dans le repère orthonormé.

#### Solution

Si $P$ est un autre point du plan, le triangle $BLP$ est rectangle en $L$. Son hypoténuse $BP$ est plus longue que $BL$. La distance cherchée est donc $BL$.

$$
BL=\sqrt{\left(\tfrac13-1\right)^2+\left(\tfrac13-0\right)^2+\left(\tfrac13-0\right)^2}
$$

$$
BL=\sqrt{\frac{4+1+1}{9}}
$$

$$
\boxed{BL=\frac{\sqrt6}{3}}
$$

## Exercice 4, partie 2 — Deuxième méthode

Le volume d’un tétraèdre est le tiers du produit de l’aire d’une face par la hauteur issue du sommet opposé. On calcule d’abord ce volume à partir d’une hauteur connue, puis on change de base pour obtenir la hauteur cherchée.

### Q1a

> [!INDICATION]
> Identifiez la face du cube qui contient les trois points $A$, $I$ et $B$.

> [!INDICATION]
> Dans cette face, cherchez deux droites sécantes auxquelles la droite $(GF)$ est orthogonale.

#### Solution

Les droites $(EF)$ et $(AB)$ sont parallèles et distinctes dans la face $ABFE$. Comme $I$ est sur $[EF]$, le plan $(AIB)$ est celui de cette face.

La droite $(GF)$ est parallèle à $(AD)$. Cette direction est orthogonale aux deux droites sécantes $(AB)$ et $(AE)$ du plan $(AIB)$.

Donc $(GF)$ est orthogonale à $(AIB)$. Comme $F$ appartient à ce plan, c’est le projeté orthogonal de $G$.

**Le segment $[GF]$ est la hauteur issue de $G$ relative à la base $AIB$.**

> [!METHODE]
> Pour la hauteur d’un tétraèdre, le pied de la perpendiculaire peut se trouver dans le plan de la base en dehors du triangle qui sert de base.

### Q1b

> [!INDICATION]
> Dans la face $ABFE$, projetez $I$ sur $(AB)$ pour calculer l’aire du triangle de base, puis utilisez la hauteur trouvée.

#### Solution

La translation de vecteur $\overrightarrow{AE}$ envoie $[AB]$ sur $[EF]$. Elle envoie donc le milieu $M$ du premier segment sur le milieu $I$ du second.

Il en résulte que $IM=1$ et que $(IM)$ est orthogonale à $(AB)$.

$$
\mathcal A(AIB)=\tfrac12 AB\cdot IM
$$

$$
\mathcal A(AIB)=\tfrac12
$$

La hauteur $GF$ a pour longueur $1$, puisqu’il s’agit d’une arête du cube. Le volume est donc

$$
V_{ABIG}=\tfrac13\mathcal A(AIB)\cdot GF
$$

$$
\boxed{V_{ABIG}=\tfrac16\ \text{unité de volume}}
$$

### Q2

> [!INDICATION]
> Repérez la hauteur qui part du sommet principal du triangle isocèle $AIG$.

> [!INDICATION]
> Utilisez le milieu $O$ de $[AG]$ pour obtenir un triangle rectangle dont deux longueurs sont connues.

#### Solution

Comme $AI=IG$, le sommet principal est $I$ et la base est $[AG]$. Dans un triangle isocèle, la médiane issue du sommet principal est aussi une hauteur.

Ainsi, $(IO)$ est perpendiculaire à $(AG)$. Le triangle $AIO$ est rectangle en $O$.

On connaît l’hypoténuse $AI=\frac{\sqrt5}{2}$. Comme $O$ est le milieu de $[AG]$, on connaît aussi $AO=\frac{\sqrt3}{2}$. D’après le théorème de Pythagore,

$$
IO^2=AI^2-AO^2
$$

$$
IO^2=\tfrac54-\tfrac34
$$

$$
IO=\frac{\sqrt2}{2}
$$

On obtient alors l’aire du triangle avec la base $AG$ et la hauteur $IO$.

$$
\mathcal A(AIG)=\tfrac12 AG\cdot IO
$$

$$
\mathcal A(AIG)=\tfrac12\sqrt3\cdot \tfrac{\sqrt2}{2}
$$

$$
\boxed{\mathcal A(AIG)=\frac{\sqrt6}{4}\ \text{unité d’aire}}
$$

### Q3

> [!INDICATION]
> Écrivez de nouveau le volume du même tétraèdre en prenant $AIG$ pour base. Quelle distance joue le rôle de hauteur ?

#### Solution

La face $AIG$ a pour sommet opposé $B$. En prenant cette face pour base, la hauteur $d$ est la distance de $B$ au plan $(AIG)$. Le volume reste celui de la question 1b.

$$
V_{ABIG}=\tfrac13\mathcal A(AIG)\cdot d
$$

On isole la hauteur.

$$
d=\frac{3V_{ABIG}}{\mathcal A(AIG)}
$$

$$
d=\frac{3\times \tfrac16}{\tfrac{\sqrt6}{4}}
$$

$$
d=\frac{2}{\sqrt6}
$$

$$
\boxed{d=\frac{\sqrt6}{3}}
$$

## Bilan

- Pour une limite contenant un logarithme, cherchez une forme qui fait apparaître une limite de référence. Pour une tangente, réunissez la valeur de la fonction et celle de la dérivée au même point.
- Dans un arbre pondéré, multipliez les probabilités le long d’un chemin et additionnez celles des chemins disjoints qui réalisent l’événement. Dans un modèle binomial, traduisez « au moins un » par le complément de « aucun » avant de calculer un seuil.
- Pour une suite $u_{n+1}=f(u_n)$, étudiez les variations de $f$ sur un intervalle qui contient les termes. Démontrez la convergence avant de chercher la limite par l’équation de point fixe.
- En géométrie de l’espace, deux directions non colinéaires d’un plan suffisent pour vérifier qu’un vecteur est normal. Lorsque le point est un sommet d’un tétraèdre dont la face opposée est dans le plan, changer de base permet aussi de calculer la hauteur recherchée.
