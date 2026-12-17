# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2923a54b3de658d85a60ea934d9525a5d0092421#diff-c660f9c47365ce644d52e6431ef37278629bc459a8b008218cbeae4e89961fa9) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure quatre heures. Les quatre exercices sont obligatoires et l’usage d’une calculatrice en mode examen ou d’une calculatrice sans mémoire de type collège est autorisé. Les thèmes couvrent les probabilités, la géométrie dans l’espace et l’analyse, avec une étude de modèle dans le dernier exercice.

- **Exercice 1 (5 points)** — La partie A combine un arbre pondéré et un échantillonnage binomial. La partie B, indépendante de la première, applique l’inégalité de Bienaymé-Tchebychev à une somme de temps d’attente.
- **Exercice 2 (5 points)** — La partie A mène des représentations paramétriques à la distance d’un point à un plan. La partie B fait varier un point sur un segment et utilise le produit scalaire pour détecter un angle droit.
- **Exercice 3 (4 points)** — Quatre affirmations indépendantes mobilisent une limite de suite, une récurrence, la convexité et les variations d’une fonction avec un logarithme. Chaque verdict doit être justifié.
- **Exercice 4 (6 points)** — La lecture graphique fournit des ordres de grandeur. L’équation différentielle donne ensuite la vitesse du chariot, dont les variations et l’intégrale permettent d’étudier son freinage.

L’arbre, les calculs de coordonnées et les trois lectures graphiques sont abordables dès la première lecture. Prévoir davantage de temps pour le passage du produit scalaire à l’équation du second degré et pour l’intégration par parties. Garder quelques minutes pour vérifier les seuils stricts, les unités et les arrondis.

## Exercice 1 — Partie A

Les deux étages de l’arbre correspondent aux deux séances. Pour obtenir la probabilité d’un chemin, on multiplie ses poids. Quand plusieurs chemins aboutissent au même événement, on additionne les probabilités de ces chemins.

### Q1

> [!INDICATION]
> Placer les issues de la première séance au départ de l’arbre. Pour chaque nœud, compléter les deux poids des branches sortantes par complément à $1$.

#### Solution

On note $\overline A$ et $\overline B$ les événements contraires de $A$ et $B$. Le premier étage porte les probabilités de $A$ et $\overline A$. Au deuxième étage, le poids d’une branche est une probabilité conditionnée par l’issue du premier étage.

```text
Départ
├─ (0,6) ─ A
│          ├─ (0,3) ─ B
│          └─ (0,7) ─ non B
└─ (0,4) ─ non A
           ├─ (0,4) ─ B
           └─ (0,6) ─ non B
```

### Q2

> [!INDICATION]
> Repérer le chemin qui réunit les deux chutes. Appliquer la règle de calcul de la probabilité d’un chemin.

#### Solution

La chute aux deux séances correspond au chemin qui passe par $A$ puis par $B$. Le poids du deuxième tronçon est $P(B\mid A)$.

$$
P(A\cap B)=P(A)P(B\mid A)
$$

$$
P(A\cap B)=0{,}6\times 0{,}3
$$

$$
\boxed{P(A\cap B)=0{,}18}
$$

La personne choisie a donc $18\ \%$ de chances de chuter pendant chacune des deux séances.

### Q3

> [!INDICATION]
> Repérer toutes les feuilles marquées $B$ et utiliser la formule des probabilités totales.

#### Solution

Il y a deux façons de chuter à la deuxième séance. La personne peut avoir chuté à la première ou l’avoir terminée sans chute. Les événements correspondants sont disjoints.

$$
P(B)=P(A\cap B)+P(\overline A\cap B)
$$

En utilisant la Q2 et en multipliant les poids du chemin qui passe par $\overline A$ puis par $B$, on obtient

$$
P(B)=0{,}18+0{,}4\times 0{,}4
$$

$$
\boxed{P(B)=0{,}34}
$$

### Q4

> [!INDICATION]
> Le renseignement donné porte sur la deuxième séance. Nommer l’événement sur lequel on conditionne avant de former le quotient.

#### Solution

L’absence de chute à la deuxième séance est acquise. On calcule donc une probabilité parmi les issues de $\overline B$.

$$
P(\overline A\mid\overline B)=\frac{P(\overline A\cap\overline B)}{P(\overline B)}
$$

Au numérateur, on prend le seul chemin qui ne comporte aucune chute. Au dénominateur, on prend la probabilité de tous les chemins qui se terminent par $\overline B$.

$$
P(\overline A\cap\overline B)=0{,}4\times 0{,}6
$$

$$
P(\overline B)=1-0{,}34
$$

$$
P(\overline A\mid\overline B)=\frac{0{,}24}{0{,}66}
$$

$$
\boxed{P(\overline A\mid\overline B)\approx 0{,}364}
$$

> [!PIEGE]
> Les branches du deuxième étage donnent la probabilité d’une issue de la deuxième séance connaissant celle de la première. Quand l’information est fournie dans l’autre sens, reformer le quotient à partir de l’événement donné.

### Q5a

> [!INDICATION]
> Définir le succès pour un seul tirage. Identifier ce que la remise garantit d’un tirage au suivant.

#### Solution

Pour un tirage, on retient comme succès le fait que la personne ne chute à aucune des deux séances. L’énoncé donne la probabilité de ce succès, $p=0{,}24$. Comme les tirages se font avec remise, la probabilité reste la même à chacun des $100$ essais et ceux-ci sont indépendants.

Le nombre $X$ de succès dans ce schéma de Bernoulli suit donc la loi

$$
\boxed{X\sim\mathcal B(100\,;\,0{,}24)}
$$

### Q5b

> [!INDICATION]
> Écrire l’événement contraire de « au moins $20$ » en tenant compte du fait que $X$ ne prend que des valeurs entières. Utiliser ensuite la probabilité binomiale cumulée.

#### Solution

Le cas $X=20$ appartient à l’événement cherché. Son complément regroupe les effectifs de $0$ à $19$.

$$
P(X\geq 20)=1-P(X\leq 19)
$$

Avec la formule de la loi binomiale, cela donne

$$
P(X\geq 20)=1-\sum_{j=0}^{19}\binom{100}{j}(0{,}24)^j(0{,}76)^{100-j}
$$

Le calcul numérique donne $0{,}854684\ldots$. Au millième,

$$
\boxed{P(X\geq 20)\approx 0{,}855}
$$

### Q5c

> [!INDICATION]
> Identifier le nombre d’essais et la probabilité de succès dans la formule de l’espérance. Interpréter le résultat à l’échelle de plusieurs échantillons.

#### Solution

Un succès contribue pour une personne au comptage. L’espérance du nombre de succès dans une loi binomiale de paramètres $n$ et $p$ est $np$.

$$
E(X)=100\times 0{,}24
$$

$$
\boxed{E(X)=24}
$$

**Sur des échantillons répétés de $100$ personnes, il y a en moyenne $24$ personnes qui ne chutent à aucune des deux séances.**

## Exercice 1 — Partie B

L’espérance d’une somme s’obtient par addition, quelle que soit la dépendance entre les variables. L’addition des variances s’applique ici parce que les deux temps d’attente sont indépendants. L’inégalité de Bienaymé-Tchebychev permet ensuite d’utiliser les moments donnés sans connaître la loi de $T$.

### Q1

> [!INDICATION]
> Appliquer la linéarité de l’espérance à la décomposition du temps total.

#### Solution

Le temps total $T$ est la somme du temps du samedi $T_1$ et du temps du dimanche $T_2$. Par linéarité,

$$
E(T)=E(T_1)+E(T_2)
$$

On additionne $40$ et $60$ minutes. **En moyenne, une personne attend $100$ minutes au total avant d’accéder aux activités des deux jours.**

### Q2

> [!INDICATION]
> Passer de chaque écart-type à la variance. Chercher ensuite quelle hypothèse de l’énoncé permet de calculer la variance de la somme.

#### Solution

Pour une variable aléatoire, la variance est le carré de l’écart-type. Les variances de $T_1$ et de $T_2$ sont donc $10^2$ et $16^2$, exprimées en minutes carrées.

Puisque $T_1$ et $T_2$ sont indépendantes, on peut écrire

$$
V(T)=V(T_1)+V(T_2)
$$

$$
V(T)=10^2+16^2
$$

$$
\boxed{V(T)=356\ \mathrm{min}^2}
$$

### Q3

> [!INDICATION]
> Réécrire l’appartenance à l’intervalle comme une condition sur l’écart à la moyenne. Vérifier si les deux bornes en sont à la même distance.

> [!INDICATION]
> Bienaymé-Tchebychev majore la probabilité d’un écart au moins égal au seuil choisi. Passer au complémentaire pour obtenir une minoration.

#### Solution

Les bornes $60$ et $140$ sont chacune à $40$ minutes de la moyenne, $100$ minutes. Être strictement entre les bornes revient à vérifier $|T-100|<40$. Le complémentaire inclut les deux bornes.

L’inégalité de Bienaymé-Tchebychev donne

$$
P(|T-100|\geq 40)\leq \frac{V(T)}{40^2}
$$

En utilisant la variance trouvée en Q2,

$$
P(T\in]60\,;\,140[)\geq 1-\frac{356}{1600}
$$

$$
P(T\in]60\,;\,140[)\geq 0{,}7775
$$

Comme $0{,}7775>0{,}77$, **la probabilité demandée est strictement supérieure à $0{,}77$**.

> [!METHODE]
> Pour minorer la probabilité d’être dans un intervalle centré sur la moyenne, majorer d’abord la probabilité d’être à l’extérieur. La valeur calculée est une borne valable pour toute loi compatible avec la variance donnée.

## Exercice 2 — Partie A

Les coordonnées servent successivement à tester l’appartenance à une droite, à établir une équation de plan, puis à justifier une projection orthogonale. Un vecteur normal est orthogonal à deux vecteurs non colinéaires du plan.

### Q1

> [!INDICATION]
> Pour $d$, déterminer le paramètre $t$ à partir de l’ordonnée de $S$. Pour $d'$, déterminer $s$ à partir de son abscisse. Vérifier les trois coordonnées et comparer les vecteurs directeurs.

#### Solution

Dans la représentation de $d$, la condition sur l’ordonnée, $2+t=1$, impose $t=-1$. À ce paramètre, les abscisse et cote sont

$$
x=\frac32-2
$$

$$
z=3+1
$$

Ce sont bien celles de $S$. Dans la représentation de $d'$, l’abscisse impose $s=-\frac12$. L’ordonnée et la cote correspondantes sont

$$
y=\frac32-\frac12
$$

$$
z=3-2\left(-\frac12\right)
$$

On retrouve $1$ et $4$. Les deux droites passent donc par $S$. Les vecteurs directeurs ont pour coordonnées $(2\,;\,1\,;\,-1)$ et $(1\,;\,1\,;\,-2)$. Leur deuxième coordonnée commune imposerait un facteur de proportionnalité égal à $1$, incompatible avec leurs premières coordonnées. Les droites sont distinctes. **Elles sont sécantes en $S\left(-\frac12\,;\,1\,;\,4\right)$.**

### Q2a

> [!INDICATION]
> Construire deux vecteurs du plan à partir de $A$. Vérifier leur non-colinéarité, puis faire le test d’orthogonalité avec $\vec n$.

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$ et de $C$.

$$
\overrightarrow{AB}=\begin{pmatrix}2\\-3\\1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}2\\-1\\0\end{pmatrix}
$$

Le vecteur $\overrightarrow{AC}$ est non nul et tout vecteur qui lui est colinéaire a une troisième coordonnée nulle. Comme celle de $\overrightarrow{AB}$ est $1$, les deux vecteurs déterminent bien les directions du plan $(ABC)$. Dans le repère orthonormé,

$$
\vec n\cdot\overrightarrow{AB}=2-6+4
$$

$$
\vec n\cdot\overrightarrow{AC}=2-2+0
$$

Ces deux produits scalaires sont nuls. **Le vecteur $\vec n$ est donc normal à $(ABC)$.**

### Q2b

> [!INDICATION]
> Utiliser les composantes du vecteur normal comme coefficients de $x$, $y$ et $z$. Déterminer la constante en imposant le passage par un point du plan.

#### Solution

Un plan de vecteur normal $(a\,;\,b\,;\,c)$ a une équation de la forme $ax+by+cz+d=0$. Ici, la forme est $x+2y+4z+d=0$. Le point $A$ appartient au plan, donc

$$
-1+2\times 2+4+d=0
$$

On trouve $d=-7$. Une équation cartésienne de $(ABC)$ est

$$
\boxed{x+2y+4z-7=0}
$$

### Q2c

> [!INDICATION]
> Rappeler pourquoi $A$, $B$ et $C$ déterminent un unique plan. Soumettre ensuite $S$ à l’équation de ce plan.

#### Solution

Les points $A$, $B$ et $C$ ne sont pas alignés puisque $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires. Le seul plan qui les contient est donc $(ABC)$. Pour $S$, le membre de gauche de l’équation de ce plan vaut

$$
x_S+2y_S+4z_S-7=-\frac12+2+16-7
$$

$$
x_S+2y_S+4z_S-7=\frac{21}{2}
$$

La valeur est non nulle. **Le point $S$ n’appartient pas à $(ABC)$ et les quatre points ne sont pas coplanaires.**

### Q3a

> [!INDICATION]
> Vérifier que $H$ appartient au plan. Comparer la direction de $(SH)$ à celle du vecteur normal obtenu à la Q2a.

#### Solution

La substitution des coordonnées de $H$ donne

$$
-1+2\times 0+4\times 2-7=0
$$

Le point $H$ appartient donc au plan $(ABC)$. Le vecteur obtenu en soustrayant les coordonnées de $H$ à celles de $S$ est

$$
\overrightarrow{HS}=\begin{pmatrix}\frac12\\1\\2\end{pmatrix}
$$

$$
\overrightarrow{HS}=\frac12\vec n
$$

Ainsi $(SH)$ est normale au plan et le coupe en $H$. **Le projeté orthogonal de $S$ sur $(ABC)$ est $H$.**

### Q3b

> [!INDICATION]
> Pour un point $M$ du plan distinct de $H$, former le triangle $SHM$. Utiliser son angle droit pour comparer $SM$ et $SH$.

#### Solution

La droite $(SH)$ est perpendiculaire au plan et $(HM)$ est une droite de ce plan qui passe par $H$. Le triangle $SHM$ est donc rectangle en $H$. Par le théorème de Pythagore,

$$
SM^2=SH^2+HM^2
$$

Les longueurs étant positives ou nulles, on en déduit $SM\geq SH$. Cette inégalité vaut aussi pour $M=H$, qui réalise l’égalité. Or

$$
SH=\sqrt{\left(\frac12\right)^2+1^2+2^2}
$$

$$
SH=\frac{\sqrt{21}}{2}
$$

**La distance minimale de $S$ à un point du plan vaut $\frac{\sqrt{21}}{2}$.** Il est donc impossible de trouver un point du plan à une distance strictement inférieure.

## Exercice 2 — Partie B

Le paramètre $k$ décrit le segment en allant de $C$ vers $S$. Le critère du produit scalaire ramène la recherche géométrique à une équation en $k$, dont les solutions doivent appartenir à l’intervalle autorisé.

### Q1

> [!INDICATION]
> Calculer les composantes de $\overrightarrow{CS}$. Partir de $C$ et ajouter le déplacement $k\overrightarrow{CS}$ pour obtenir $M$.

#### Solution

Le passage de $C$ à $S$ s’écrit

$$
\overrightarrow{CS}=\begin{pmatrix}-\frac32\\0\\3\end{pmatrix}
$$

La relation de Chasles et la définition de $M$ donnent

$$
\overrightarrow{OM}=\overrightarrow{OC}+k\overrightarrow{CS}
$$

On lit donc les coordonnées

$$
\boxed{M\left(1-\frac32k\,;\,1\,;\,1+3k\right)}
$$

Les extrémités correspondent à $k=0$ pour $C$ et à $k=1$ pour $S$.

### Q2

> [!INDICATION]
> Choisir les deux vecteurs qui forment l’angle en $M$ et utiliser la caractérisation d’un angle droit par le produit scalaire.

> [!INDICATION]
> Développer le produit scalaire en fonction de $k$. Parmi les racines de l’équation obtenue, retenir celles qui correspondent à un point du segment.

#### Solution

L’ordonnée de $M$ reste égale à $1$. Les ordonnées de $A$ et de $B$ sont $2$ et $-1$, donc $M$ est distinct de ces deux points. Les côtés issus de $M$ sont dirigés par les vecteurs suivants.

$$
\overrightarrow{MA}=\begin{pmatrix}-2+\frac32k\\1\\-3k\end{pmatrix}
$$

$$
\overrightarrow{MB}=\begin{pmatrix}\frac32k\\-2\\1-3k\end{pmatrix}
$$

Le triangle est rectangle en $M$ exactement quand ces vecteurs sont orthogonaux.

$$
\overrightarrow{MA}\cdot\overrightarrow{MB}=\left(-2+\frac32k\right)\frac32k-2-3k(1-3k)
$$

$$
\overrightarrow{MA}\cdot\overrightarrow{MB}=\frac{45}{4}k^2-6k-2
$$

Pour annuler ce produit, on résout l’équation du second degré. Son discriminant est

$$
\Delta=(-6)^2-4\times\frac{45}{4}\times(-2)
$$

La valeur $126$ est positive. Les deux racines sont

$$
k_\pm=\frac{4\pm 2\sqrt{14}}{15}
$$

L’encadrement $3<\sqrt{14}<4$ montre que $k_-$ est négatif et que $k_+$ est entre $0$ et $1$. **Il existe un unique point $M$ convenable**, obtenu pour

$$
\boxed{k=\frac{4+2\sqrt{14}}{15}}
$$

> [!METHODE]
> Quand un point mobile est défini par un paramètre, écrire le domaine de ce paramètre avant de résoudre l’équation. C’est ce domaine qui détermine quels points trouvés appartiennent effectivement au segment.

## Exercice 3

Les quatre affirmations se traitent indépendamment. Pour une affirmation universelle, une preuve doit couvrir tout le domaine annoncé. Un seul cas qui contredit l’affirmation suffit à la réfuter.

### Q1

> [!INDICATION]
> Diviser le numérateur et le dénominateur par $3^n$. Comparer à $1$ les raisons des suites géométriques obtenues.

#### Solution

Dans $u_n=\frac{1+5^n}{2+3^n}$, la division par $3^n$ fait apparaître le quotient $\frac{5^n}{3^n}=\left(\frac53\right)^n$. On obtient

$$
u_n=\frac{\frac{1}{3^n}+\left(\frac53\right)^n}{\frac{2}{3^n}+1}
$$

Les termes $\frac{1}{3^n}$ et $\frac{2}{3^n}$ tendent vers $0$. Comme $\frac53>1$, la puissance $\left(\frac53\right)^n$ tend vers $+\infty$.

Le numérateur tend donc vers $+\infty$ et le dénominateur vers $1$. Par quotient,

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

**L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Préparer une récurrence en précisant l’inégalité à obtenir au rang $n+1$.

> [!INDICATION]
> Dans la formule de $w_{n+1}$, utiliser l’hypothèse sur $w_n$ en tenant compte du signe de son coefficient.

#### Solution

Pour $n=0$, on a $w_0=0$. L’inégalité $w_0\geq 0$ est vérifiée.

Soit $n$ un entier naturel et supposons $w_n\geq n$. Le coefficient $3$ devant $w_n$ est positif. On peut donc minorer $w_{n+1}$ en remplaçant $w_n$ par $n$ dans le membre de droite de la relation de récurrence.

$$
w_{n+1}\geq 3n-2n+3
$$

Cette borne est $n+3$, qui est supérieur à $n+1$. La propriété est héréditaire. Par récurrence, **$w_n\geq n$ pour tout entier naturel $n$**. L’affirmation 2 est vraie.

### Q3

> [!INDICATION]
> Rappeler la position de la courbe d’une fonction convexe par rapport à ses tangentes. Comparer la tangente $T$ à la courbe sur la verticale de l’autre point de tangence.

#### Solution

Pour une fonction dérivable convexe sur un intervalle, la courbe est au-dessus de chacune de ses tangentes sur cet intervalle. Une seule tangente qui passe au-dessus de la courbe suffit donc à écarter la convexité sur tout le domaine.

Sur la figure 1, la courbe touche l’axe des abscisses au point d’abscisse $1$. Sur la verticale de ce point, la tangente $T$ à la courbe au point d’abscisse $8$ est au-dessus de la courbe. **L’affirmation 3 est fausse.**

### Q4

> [!INDICATION]
> Étudier les variations de la fonction égale au membre de gauche. Chercher une écriture de sa dérivée qui en rende le signe immédiat.

#### Solution

Pour $x>0$, posons $h(x)=\ln(x)-x+1$. La fonction est dérivable sur $]0\,;\,+\infty[$.

$$
h'(x)=\frac1x-1
$$

$$
h'(x)=\frac{1-x}{x}
$$

Le dénominateur est positif sur le domaine. Le signe de $h'$ est donc le signe de $1-x$. La fonction est strictement croissante jusqu’à $1$, puis strictement décroissante. Son maximum vaut

$$
h(1)=0
$$

**L’affirmation 4 est vraie.** On a $\ln(x)-x+1\leq 0$ pour tout $x>0$, avec égalité seulement pour $x=1$.

> [!METHODE]
> Le logarithme fournit un autre lien avec la question précédente. Une fonction concave dérivable est majorée par ses tangentes. Pour exploiter cette propriété ici, étudier la concavité de $\ln$ et considérer sa tangente au point d’abscisse $1$.

## Exercice 4 — Partie A

La figure 2 représente la distance en ordonnée et le temps en abscisse. Une distance imposée, une distance limite et une vitesse instantanée se lisent respectivement à l’aide d’une intersection, d’une asymptote et d’une pente.

### Q1

> [!INDICATION]
> Partir de la distance sur l’axe des ordonnées, rejoindre la courbe horizontalement, puis reporter le point obtenu sur l’axe des temps.

#### Solution

L’horizontale d’ordonnée $15$ coupe $C_d$ à une abscisse voisine de $2$. **Le chariot met environ $2$ secondes à parcourir $15$ mètres** dans la zone de freinage.

### Q2

> [!INDICATION]
> Regarder ce que devient la distance quand le temps augmente. Relever sur le graphique la valeur dont la distance se rapproche.

#### Solution

La courbe se rapproche de l’asymptote horizontale $\Delta$ par valeurs inférieures. L’ordonnée de $\Delta$ donne la distance limite dans ce modèle. **La longueur minimale est d’environ $22{,}8$ mètres, soit $23$ mètres au mètre près.**

### Q3

> [!INDICATION]
> Utiliser la tangente au point d’abscisse $4{,}7$. Lire des écarts horizontal et vertical entre deux points de cette droite dans les unités de chaque axe.

#### Solution

Le nombre dérivé $d'(4{,}7)$ est le coefficient directeur de la tangente $T$. Sur le quadrillage, un écart horizontal de plusieurs secondes correspond à une élévation d’environ autant de mètres. Le quotient de ces deux écarts donne

$$
\boxed{d'(4{,}7)\approx 1\ \mathrm{m\,s^{-1}}}
$$

La distance étant exprimée en mètres et le temps en secondes, ce coefficient représente la vitesse instantanée. **À $4{,}7$ secondes, le chariot roule à environ $1$ mètre par seconde.**

## Exercice 4 — Partie B

La résolution commence par l’équation homogène et une solution particulière. La condition initiale fixe ensuite la constante de la solution recherchée. Une fois la vitesse connue, son sens de variation permet de repérer le premier instant auquel elle atteint un seuil donné.

### Q1a

> [!INDICATION]
> Mettre $(E')$ sous la forme $y'=ay$ et rappeler la famille de fonctions associée à cette équation.

#### Solution

Pour une constante réelle $a$, les solutions de $y'=ay$ sont les fonctions $t\mapsto Ce^{at}$, où $C$ est un réel quelconque. Dans $(E')$, le coefficient est $a=-0{,}6$. Les solutions sur $[0\,;\,+\infty[$ sont donc les fonctions

$$
\boxed{y(t)=Ce^{-0{,}6t}}
$$

### Q1b

> [!INDICATION]
> Dériver $g$ avec la règle du produit, puis former le membre de gauche de $(E)$ avec $g$.

#### Solution

La dérivée de $t\mapsto e^{-0{,}6t}$ est $t\mapsto-0{,}6e^{-0{,}6t}$. La dérivation de $g$ donne ainsi deux termes.

$$
g'(t)=e^{-0{,}6t}-0{,}6te^{-0{,}6t}
$$

Le second terme s’annule lorsqu’on ajoute $0{,}6g(t)$. Il reste

$$
g'(t)+0{,}6g(t)=e^{-0{,}6t}
$$

Le membre de droite est celui de $(E)$. **La fonction $g$ est une solution particulière de $(E)$.**

### Q1c

> [!INDICATION]
> Prendre une solution quelconque $y$ de $(E)$ et étudier l’équation vérifiée par $y-g$. Penser aussi à vérifier le sens réciproque.

#### Solution

Comme $y$ et $g$ vérifient $(E)$, on soustrait les deux équations. Leurs seconds membres sont égaux.

$$
(y-g)'(t)+0{,}6(y-g)(t)=0
$$

La fonction $y-g$ est donc solution de $(E')$. D’après la Q1a, elle est de la forme $t\mapsto Ce^{-0{,}6t}$. Réciproquement, ajouter une telle fonction à $g$ laisse le second membre de $(E)$ égal à $e^{-0{,}6t}$. Toutes les solutions s’écrivent ainsi

$$
y(t)=Ce^{-0{,}6t}+te^{-0{,}6t}
$$

$$
\boxed{y(t)=(C+t)e^{-0{,}6t}}
$$

Le paramètre $C$ parcourt $\mathbb R$.

### Q1d

> [!INDICATION]
> Évaluer la famille de solutions en $t=0$ et utiliser la vitesse d’entrée dans la zone.

#### Solution

Pour $t=0$, le terme exponentiel vaut $1$. La valeur initiale de la solution est donc $C$.

$$
v(0)=C
$$

La vitesse d’entrée donnée dans l’énoncé impose $C=12$. On obtient sur $[0\,;\,+\infty[$

$$
\boxed{v(t)=(12+t)e^{-0{,}6t}}
$$

### Q2a

> [!INDICATION]
> Écrire les deux termes de la dérivée du produit, puis mettre l’exponentielle en facteur.

#### Solution

Le facteur $12+t$ a pour dérivée $1$. En dérivant également l’exponentielle, on obtient

$$
v'(t)=e^{-0{,}6t}-0{,}6(12+t)e^{-0{,}6t}
$$

$$
v'(t)=\left(1-0{,}6(12+t)\right)e^{-0{,}6t}
$$

$$
\boxed{v'(t)=(-6{,}2-0{,}6t)e^{-0{,}6t}}
$$

### Q2b

> [!INDICATION]
> Examiner séparément les deux termes de l’expression donnée. Dans le quotient, remplacer mentalement $0{,}6t$ par une nouvelle variable qui tend vers $+\infty$.

#### Solution

L’expression proposée est

$$
v(t)=12e^{-0{,}6t}+\frac{1}{0{,}6}\frac{0{,}6t}{e^{0{,}6t}}
$$

Le premier terme tend vers $0$. Pour le second, posons $u=0{,}6t$. Comme $0{,}6$ est positif, $u$ tend vers $+\infty$ avec $t$. Par croissance comparée de l’exponentielle et de $u$,

$$
\lim_{u\to+\infty}\frac{u}{e^u}=0
$$

Les deux termes de la somme tendent vers $0$. On en déduit

$$
\boxed{\lim_{t\to+\infty}v(t)=0}
$$

### Q2c

> [!INDICATION]
> Étudier le signe des deux facteurs de $v'$. Compléter le tableau avec la donnée initiale et la limite obtenue à la Q2b.

#### Solution

Pour $t\geq 0$, $e^{-0{,}6t}$ est positif et $-6{,}2-0{,}6t$ est strictement négatif. Leur produit est strictement négatif sur le domaine. **La vitesse décroît strictement de $12\ \mathrm{m\,s^{-1}}$ vers $0$.**

$$
\begin{array}{c|ccc}
t & 0 & & +\infty \\ \hline
v'(t) & & - & \\ \hline
v(t) & 12 & \searrow & 0
\end{array}
$$

### Q2d

> [!INDICATION]
> Identifier les rôles de la continuité et de la stricte décroissance. Utiliser ensuite la calculatrice pour encadrer l’abscisse qui donne la vitesse demandée.

#### Solution

La fonction $v$ est dérivable et donc continue. Elle vaut $12$ au départ et tend vers $0$. Il existe donc un temps fini où $v$ est déjà inférieure à $1$. Le théorème des valeurs intermédiaires appliqué entre le départ et cet instant donne une solution. La stricte décroissance sur $[0\,;\,+\infty[$ garantit que cette solution est unique.

À la calculatrice,

$$
v(4{,}69)\approx 1{,}00081
$$

$$
v(4{,}70)\approx 0{,}99542
$$

Par décroissance, $4{,}69<\alpha<4{,}70$. Tout cet intervalle s’arrondit au dixième à $4{,}7$. Ainsi,

$$
\boxed{\alpha\approx 4{,}7\ \mathrm{s}}
$$

### Q3

> [!INDICATION]
> Reporter le seuil sur le tableau de variation. Chercher le premier instant qui satisfait la condition, en vérifiant si l’égalité est incluse.

#### Solution

D’après la stricte décroissance, $v(t)>1$ pour tout $t<\alpha$. À l’instant $\alpha$, la vitesse vaut exactement $1\ \mathrm{m\,s^{-1}}$ et le critère de déclenchement est satisfait. Pour les temps suivants, la vitesse du modèle est inférieure à ce seuil.

**Le système mécanique se déclenche au bout d’environ $4{,}7$ secondes.**

## Exercice 4 — Partie C

La distance est l’intégrale de la vitesse depuis l’entrée en zone de freinage. Les deux facteurs de l’intégrande se prêtent à une intégration par parties. Pour la dernière question, la borne supérieure de l’intégrale est l’instant exact de déclenchement.

### Q1

> [!INDICATION]
> Dans le produit à intégrer, dériver le facteur affine pour le simplifier. Prendre une primitive du facteur exponentiel.

> [!INDICATION]
> Évaluer les crochets en $t$ et en $0$. La condition $d(0)=0$ permet de contrôler le terme constant.

#### Solution

Pour des fonctions dérivables $u$ et $F$ dont les dérivées sont continues, la formule d’intégration par parties est

$$
\int_0^t u(x)F'(x)\,\mathrm dx=[u(x)F(x)]_0^t-\int_0^t u'(x)F(x)\,\mathrm dx
$$

On prend $u(x)=12+x$ et $F'(x)=e^{-0{,}6x}$. Il vient $u'(x)=1$ et on peut choisir

$$
F(x)=-\frac53e^{-0{,}6x}
$$

La formule donne

$$
d(t)=\left[-\frac53(12+x)e^{-0{,}6x}\right]_0^t+\frac53\int_0^t e^{-0{,}6x}\,\mathrm dx
$$

En utilisant de nouveau la primitive $F$ et en regroupant les termes,

$$
d(t)=\left[e^{-0{,}6x}\left(-\frac53x-\frac{205}{9}\right)\right]_0^t
$$

Le crochet évalué en $0$ vaut $-\frac{205}{9}$. On soustrait cette valeur pour obtenir

$$
\boxed{d(t)=e^{-0{,}6t}\left(-\frac53t-\frac{205}{9}\right)+\frac{205}{9}}
$$

### Q2

> [!INDICATION]
> Évaluer la distance à l’instant où $v$ atteint le seuil. Affiner la valeur de cet instant avant d’arrondir la distance.

#### Solution

À l’instant $\alpha$ de déclenchement, on peut lire $d(\alpha)$ dans l’expression de la Q1.

$$
d(\alpha)=\frac{205}{9}-\left(\frac53\alpha+\frac{205}{9}\right)e^{-0{,}6\alpha}
$$

Un calcul plus fin donne $v(4{,}69149)>1$ et $v(4{,}69150)<1$. La stricte décroissance de $v$ encadre donc $\alpha$ entre ces deux abscisses. Comme $v$ est positive, $d$ est croissante. L’évaluation de $d$ aux bornes donne, pour la distance exprimée en mètres,

$$
d(\alpha)\in]20{,}94468\,;\,20{,}94470[
$$

**La distance parcourue avant le déclenchement est de $20{,}94$ mètres au centième près.**

> [!PIEGE]
> L’instant de déclenchement a été annoncé au dixième en partie B. Pour obtenir la distance au centième, réutiliser l’instant mémorisé avec davantage de chiffres ou resserrer son encadrement avant de calculer la distance.

## Bilan

- **Probabilités** — Distinguer le poids d’une branche conditionnelle de la probabilité d’un chemin. Pour un seuil binomial, écrire le complément avec les bons entiers. Dans Bienaymé-Tchebychev, repérer d’abord la moyenne, l’écart au seuil et le sens de la borne.
- **Géométrie** — Un vecteur non nul orthogonal à deux vecteurs non colinéaires d’un plan est normal à ce plan. Pour établir une projection, vérifier l’appartenance au plan et la perpendicularité. Quand un paramètre décrit un segment, contrôler son intervalle après la résolution.
- **Suites et fonctions** — Dans une récurrence, écrire la propriété au rang suivant avant le calcul. Pour la convexité, contrôler la position de la courbe par rapport à une tangente. L’étude d’un maximum permet de démontrer une inégalité sur tout un domaine.
- **Étude d’un modèle** — Relier la pente de la courbe de distance à la vitesse. La continuité garantit que la vitesse atteint toute valeur intermédiaire, et la stricte monotonie qu’elle ne l’atteint qu’une fois. Conserver des chiffres supplémentaires sur les résultats intermédiaires jusqu’à l’arrondi final.
