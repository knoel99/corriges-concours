# Bac général Terminale — Mathématiques (spécialité) — Antilles, Guyane jour 1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a90439b3d2ec08aa71aba60830c9b3eef87ef06#diff-bcfd1d7d123d924bbec8e4cba188851a9bc88e8cc883b00eb56a746a5e39a42d) |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatre exercices obligatoires. Une calculatrice en mode examen actif ou une calculatrice sans mémoire de type collège est autorisée. Le sujet invite à laisser sur la copie les traces de recherche et à justifier les réponses.

- **Exercice 1 (4 points).** On utilise un arbre pondéré pour calculer des probabilités de contrôle, puis la variance d’une somme de variables indépendantes pour borner une probabilité de production.
- **Exercice 2 (6 points).** Une équation différentielle et une suite récurrente modélisent deux protocoles indépendants. Dans les deux cas, la résolution d’une inéquation permet de situer le franchissement d’un seuil.
- **Exercice 3 (4 points).** Quatre affirmations mettent en jeu les vecteurs normaux, les équations paramétriques de droites, le parallélisme et la projection orthogonale.
- **Exercice 4 (6 points).** La lecture d’une tangente précède l’étude d’une fonction logarithmique. La seconde dérivée sert à caractériser l’inflexion, puis une intégration par parties donne une aire. La dernière partie étend l’étude de la convexité à une famille de fonctions.

L’arbre, la loi de $X$, le coefficient directeur de la tangente et les tests de géométrie fournissent des points d’entrée courts. Garder du temps pour rédiger l’hérédité de la récurrence et pour vérifier les deux bornes de l’intégration par parties. Après un blocage, passer à une autre partie indépendante permet de reprendre ensuite la recherche.

## Exercice 1 (4 points)

## Partie A

Au premier niveau de l’arbre figurent les probabilités des états possibles du réacteur. Au second niveau figurent des probabilités conditionnelles. Les probabilités issues d’un même nœud s’additionnent à $1$, tandis que les probabilités successives d’un même chemin se multiplient.

### Q1

> [!INDICATION]
> Compléter d’abord les probabilités des trois états. Pour chaque état, utiliser la somme des deux probabilités conditionnelles issues de ce nœud.

#### Solution

Les trois états forment une partition, donc la probabilité de fonctionnement normal vaut

$$
P(N)=1-0{,}20-0{,}05
$$

$$
P(N)=0{,}75
$$

Pour tout état $E$ de l’arbre, la probabilité conditionnelle de l’événement contraire est $P_E(\overline C)=1-P_E(C)$. Dans l’arbre complété ci-dessous, « non-C » désigne $\overline C$.

```text
Départ
|-- 0,20 --> A
|   |-- 0,85 --> C
|   \-- 0,15 --> non-C
|-- 0,05 --> R
|   |-- 0,60 --> C
|   \-- 0,40 --> non-C
\-- 0,75 --> N
    |-- x --> C
    \-- 1 - x --> non-C
```

### Q2

> [!INDICATION]
> Suivre le seul chemin qui réalise l’arrêt et le contrôle. Repérer les deux probabilités qui le pondèrent.

#### Solution

L’événement demandé est $A\cap C$. La probabilité d’une intersection s’obtient ici en multipliant la probabilité d’être à l’arrêt par la probabilité d’être contrôlé parmi les réacteurs à l’arrêt.

$$
P(A\cap C)=P(A)P_A(C)
$$

$$
P(A\cap C)=0{,}20\times 0{,}85
$$

$$
\boxed{P(A\cap C)=0{,}17}
$$

### Q3

> [!INDICATION]
> Repérer tous les chemins qui aboutissent à un contrôle. Utiliser la valeur de $P(C)$ donnée dans l’énoncé pour relier leurs probabilités à $x$.

#### Solution

Un réacteur contrôlé se trouve dans exactement l’un des trois états. On additionne donc les probabilités des chemins qui se terminent en $C$, d’après la formule des probabilités totales.

$$
P(C)=P(A)P_A(C)+P(R)P_R(C)+P(N)P_N(C)
$$

Le premier produit vaut $0{,}17$ d’après la question 2. Le deuxième vaut $0{,}03$ et le troisième vaut $0{,}75x$.

$$
0{,}35=0{,}17+0{,}03+0{,}75x
$$

$$
0{,}75x=0{,}15
$$

La division par $0{,}75$ donne

$$
\boxed{x=0{,}2}
$$

### Q4

> [!INDICATION]
> Le réacteur est déjà connu comme contrôlé. Identifier l’événement qui figure au dénominateur de la probabilité conditionnelle demandée.

#### Solution

Parmi les réacteurs contrôlés, on cherche la proportion de ceux qui fonctionnent normalement. L’événement conditionnant est donc $C$. On utilise $P(C)>0$ pour écrire

$$
P_C(N)=\frac{P(N\cap C)}{P(C)}
$$

Sur l’arbre, le chemin qui passe par $N$ et se termine en $C$ a pour probabilité $0{,}75\times 0{,}2$. Ainsi

$$
P_C(N)=\frac{0{,}75\times 0{,}2}{0{,}35}
$$

$$
\boxed{P_C(N)=\frac{3}{7}}
$$

> [!PIEGE]
> Pour lire $P_C(N)$, partir de la population des réacteurs contrôlés. Dans $P_N(C)$, la population de départ est celle des réacteurs en fonctionnement normal.

## Partie B

On passe de la production d’un seul réacteur à la somme des productions. L’espérance est additive pour toutes les variables étudiées. Les variances s’additionnent ici grâce à l’indépendance supposée dans l’énoncé.

### Q1a

> [!INDICATION]
> Pour chaque production possible, retrouver l’état du réacteur correspondant et reporter la probabilité de cet état.

#### Solution

La production nulle correspond à l’arrêt, la production de $10$ GWh au fonctionnement au ralenti et celle de $16$ GWh au fonctionnement normal. Chaque valeur est associée à un seul état.

$$
\begin{array}{c|ccc}
k\ \text{(en GWh)} & 0 & 10 & 16 \\
\hline
p_k & 0{,}20 & 0{,}05 & 0{,}75
\end{array}
$$

Les trois probabilités s’additionnent à $1$, comme les probabilités des états correspondants.

### Q1b

> [!INDICATION]
> Pour l’espérance, faire une somme pondérée des productions possibles. Pour la variance, calculer aussi la somme pondérée de leurs carrés.

#### Solution

La formule de l’espérance est $E(X)=\sum_k k p_k$, avec la somme prise sur les trois valeurs possibles.

$$
E(X)=0\times 0{,}20+10\times 0{,}05+16\times 0{,}75
$$

$$
\boxed{E(X)=12{,}5}
$$

La variable $X^2$ prend pour valeurs les carrés des productions, avec les mêmes probabilités associées.

$$
E(X^2)=0^2\times 0{,}20+10^2\times 0{,}05+16^2\times 0{,}75
$$

$$
E(X^2)=197
$$

Avec la formule $V(X)=E(X^2)-[E(X)]^2$, on obtient

$$
V(X)=197-12{,}5^2
$$

$$
\boxed{V(X)=40{,}75}
$$

L’espérance est en GWh et la variance en $\mathrm{GWh}^2$.

> [!METHODE]
> Dans $E(X^2)$, élever les valeurs de $X$ au carré avant de faire la moyenne pondérée. Dans $[E(X)]^2$, calculer d’abord la moyenne pondérée.

### Q2a

> [!INDICATION]
> Appliquer les formules d’espérance et de variance d’une somme. Repérer l’hypothèse qui permet d’appliquer la seconde.

#### Solution

Comme les douze $X_i$ ont la même loi que $X$, ils ont tous la même espérance et la même variance. La linéarité de l’espérance donne

$$
E(S)=E(X_1)+\cdots+E(X_{12})
$$

$$
E(S)=12\times 12{,}5
$$

$$
\boxed{E(S)=150}
$$

L’indépendance des $X_i$ permet d’écrire

$$
V(S)=V(X_1)+\cdots+V(X_{12})
$$

$$
V(S)=12\times 40{,}75
$$

$$
\boxed{V(S)=489}
$$

### Q2b

> [!INDICATION]
> Situer les deux bornes par rapport à la moyenne. Reformuler la production souhaitée à l’aide d’une distance à cette moyenne.

> [!INDICATION]
> Appliquer l’inégalité de Bienaymé-Tchebychev à l’événement qui contient les deux cas défavorables.

#### Solution

Les bornes 100 et 200 sont à égale distance de la moyenne $E(S)=150$. On note $D$ l’événement $100<S<200$. Il équivaut à $\lvert S-150\rvert<50$. Le complémentaire $\overline D$ est l’événement $\lvert S-150\rvert\geq 50$. Il contient les cas où $S$ est égal à l’une des deux bornes.

L’inégalité de Bienaymé-Tchebychev majore la probabilité d’un écart à l’espérance d’au moins $d$ par $V(S)/d^2$, pour $d>0$. On l’applique avec $d=50$.

$$
P(\overline D)\leq \frac{V(S)}{50^2}
$$

$$
P(\overline D)\leq \frac{489}{2500}
$$

Comme $P(D)=1-P(\overline D)$, cette majoration donne une minoration de la probabilité recherchée.

$$
P(D)\geq 1-\frac{489}{2500}
$$

$$
\boxed{P(D)\geq 0{,}8044}
$$

**Oui, car la borne inférieure $0{,}8044$ est strictement supérieure à $0{,}80$.**

> [!METHODE]
> Lorsque la question demande de dépasser un niveau de probabilité, une minoration supérieure à ce niveau suffit. Ici, la moyenne fournit le centre et la demi-largeur de l’intervalle fournit la distance à utiliser.

## Exercice 2 (6 points)

## Partie A — Étude du premier protocole

Pour résoudre une équation différentielle de la forme $y'=ay+b$ avec $a\ne 0$, on peut chercher la solution constante, puis lui ajouter les solutions de l’équation homogène associée. La valeur initiale fixe ensuite la constante qui multiplie l’exponentielle.

### Q1

> [!INDICATION]
> Chercher une solution constante en posant sa dérivée égale à zéro. Soustraire cette constante à une solution pour reconnaître une équation du type $z'=az$.

#### Solution

Si $y$ prend la valeur constante $c$, sa dérivée est nulle. Il faut donc résoudre

$$
-\frac{3}{10}c+1=0
$$

On trouve $c=\frac{10}{3}$. Pour une fonction $y$ solution de $(E)$, posons $z=y-\frac{10}{3}$. Alors $z'=y'$ et la substitution dans $(E)$ donne

$$
z'=-\frac{3}{10}z
$$

Les solutions de cette équation homogène sont les fonctions $z(t)=K\mathrm e^{-3t/10}$, pour $K\in\mathbb R$. Réciproquement, ajouter la solution constante $\frac{10}{3}$ à chacune de ces fonctions donne bien une solution de $(E)$. Ainsi, sur $[0\,;+\infty[$,

$$
\boxed{y(t)=\frac{10}{3}+K\mathrm e^{-3t/10}}
$$

Le réel $K$ est arbitraire.

### Q2

> [!INDICATION]
> Évaluer la famille de solutions en $t=0$, puis utiliser la quantité injectée au départ.

#### Solution

En $t=0$, le facteur exponentiel vaut $1$. La dose initiale de $1$ mg impose donc

$$
q(0)=\frac{10}{3}+K
$$

$$
\frac{10}{3}+K=1
$$

Il en résulte $K=-\frac{7}{3}$. La solution correspondant au protocole est

$$
\boxed{q(t)=\frac{10}{3}-\frac{7}{3}\mathrm e^{-3t/10}}
$$

Cette formule vaut pour tout $t\in[0\,;+\infty[$.

### Q3

> [!INDICATION]
> Étudier ce que devient l’exposant lorsque $t$ grandit, puis traduire la limite de $q$ en quantité de médicament.

#### Solution

L’exposant $-\frac{3t}{10}$ tend vers $-\infty$. Or la fonction exponentielle tend vers $0$ en $-\infty$. Le terme variable de $q(t)$ tend donc vers $0$.

$$
\boxed{\lim_{t\to+\infty}q(t)=\frac{10}{3}}
$$

**Si la perfusion est maintenue, la quantité de médicament dans le sang se rapproche de $\frac{10}{3}$ mg.** Cette valeur est supérieure au seuil de $3$ mg.

### Q4

> [!INDICATION]
> Appliquer la règle de dérivation de $\mathrm e^{w(t)}$. Utiliser le signe de l’exponentielle sur tout l’intervalle.

#### Solution

Pour une fonction dérivable $w$, la dérivée de $\mathrm e^w$ est $w'\mathrm e^w$. Ici, le facteur $w'=-\frac{3}{10}$ se multiplie par $-\frac{7}{3}$.

$$
q'(t)=-\frac73\left(-\frac3{10}\right)\mathrm e^{-3t/10}
$$

$$
q'(t)=\frac7{10}\mathrm e^{-3t/10}
$$

Cette dérivée est strictement positive pour tout $t\geq 0$. **La quantité est donc strictement croissante, de $1$ mg vers sa limite $\frac{10}{3}$ mg.**

### Q5

> [!INDICATION]
> Traduire la toxicité par une inéquation. Isoler l’exponentielle avant de prendre le logarithme.

> [!INDICATION]
> Distinguer l’application du logarithme, qui est croissant, de la division par le coefficient négatif de $t$.

#### Solution

La quantité à partir de laquelle le risque apparaît est $3$ mg. L’inéquation $q(t)\geq 3$ équivaut à

$$
\frac{10}{3}-\frac73\mathrm e^{-3t/10}\geq 3
$$

En regroupant les constantes et en isolant le terme exponentiel, on obtient

$$
\frac73\mathrm e^{-3t/10}\leq\frac13
$$

$$
\mathrm e^{-3t/10}\leq\frac17
$$

Les deux membres sont positifs. Le logarithme étant strictement croissant, on obtient une inéquation équivalente.

$$
-\frac{3t}{10}\leq-\ln(7)
$$

La division par $-\frac3{10}$ renverse le sens de l’inégalité.

$$
t\geq \frac{10}{3}\ln(7)
$$

Le seuil est inclus dans les solutions. **Le risque commence à $\frac{10}{3}\ln(7)$ heures après la première injection, soit environ $6{,}5$ h au dixième.**

### Q6

> [!INDICATION]
> Comparer le premier instant où le seuil est atteint avec la plus petite durée de traitement admise.

#### Solution

Le seuil est atteint vers $6{,}49$ h, avant la durée minimale de $7$ h. Tout traitement respectant cette durée comprend donc l’instant de franchissement du seuil. Comme $q$ est croissante, au terme des sept premières heures le modèle donne déjà une quantité supérieure à $3$ mg. **Le premier protocole présente un risque de toxicité d’après le modèle.**

## Partie B — Étude du second protocole

On décrit un cycle d’une heure par la fonction affine qui donne la quantité après l’injection suivante. Son coefficient directeur positif transmet l’ordre des quantités d’une heure à l’autre. Le point fixe de cette fonction aide ensuite à obtenir la formule explicite de la suite.

### Q1

> [!INDICATION]
> Appliquer à $u_n$ le coefficient correspondant à la perte horaire, puis tenir compte de la nouvelle dose.

#### Solution

La quantité $u_n$ est celle qui suit l’injection à l’instant $n$, avec $u_0$ pour la première dose. Pendant l’heure qui suit, la perte de $30\,\%$ laisse une proportion de $0{,}7$ de cette quantité. L’injection qui suit ajoute $0{,}75$ mg à cette quantité restante. Pour tout $n\in\mathbb N$,

$$
\boxed{u_{n+1}=0{,}7u_n+0{,}75}
$$

### Q2a

> [!INDICATION]
> Pour l’initialisation, calculer $u_1$. Pour l’hérédité, repérer la fonction qui fait passer d’un terme au suivant.

> [!INDICATION]
> Appliquer cette fonction croissante à l’inégalité supposée et calculer l’image de la borne $4$.

#### Solution

Pour $n=0$, la récurrence donne $u_1=1{,}45$. Comme $u_0=1$, les deux inégalités $u_0\leq u_1$ et $u_1\leq 4$ sont vérifiées.

Supposons, pour un entier naturel $n$, que $u_n\leq u_{n+1}\leq 4$. La fonction $g(s)=0{,}7s+0{,}75$ est strictement croissante. Appliquée à la première inégalité, elle donne $g(u_n)\leq g(u_{n+1})$, c’est-à-dire

$$
u_{n+1}\leq u_{n+2}
$$

Appliquée à la seconde inégalité, elle donne

$$
u_{n+2}\leq g(4)
$$

Or $g(4)=3{,}55$ et $3{,}55\leq 4$. On en déduit $u_{n+2}\leq 4$. Les deux inégalités demandées sont donc vérifiées au rang $n+1$.

**Par récurrence, pour tout entier naturel $n$, on a $u_n\leq u_{n+1}\leq 4$.**

### Q2b

> [!INDICATION]
> Lire dans la chaîne d’inégalités la monotonie de la suite et une borne commune à tous ses termes.

#### Solution

Pour tout $n$, l’inégalité $u_n\leq u_{n+1}$ donne la croissance et $u_n\leq 4$ donne une majoration. **Le théorème de convergence des suites croissantes majorées assure que $(u_n)$ converge.**

### Q2c

> [!INDICATION]
> Une suite et sa suite décalée d’un rang ont la même limite. Traduire cette propriété dans la relation de récurrence.

#### Solution

Notons $\ell$ la limite de la suite. Le passage à la limite dans le membre de droite est permis par la continuité de la fonction affine. À gauche, $u_{n+1}$ tend aussi vers $\ell$.

$$
\ell=0{,}7\ell+0{,}75
$$

$$
0{,}3\ell=0{,}75
$$

$$
\boxed{\ell=2{,}5}
$$

> [!METHODE]
> La preuve de convergence vient de la croissance et de la majoration. Une fois la convergence acquise, résoudre l’équation du point fixe donne la valeur de la limite.

### Q2d

> [!INDICATION]
> Dans une suite croissante qui converge, quelle borne les termes respectent-ils tous ? Comparer cette borne avec le seuil donné.

#### Solution

Pour chaque rang $n$, tous les termes d’indice au moins $n$ sont supérieurs ou égaux à $u_n$. En passant à la limite dans cette comparaison, on obtient $u_n\leq 2{,}5$. Comme $2{,}5$ mg est strictement inférieur à $3$ mg, **la quantité modélisée après chaque injection demeure sous le seuil de toxicité dans le second protocole.**

### Q3a

> [!INDICATION]
> Écrire $v_{n+1}$ avec la relation de récurrence de $u_{n+1}$. Chercher à faire apparaître le facteur $u_n-2{,}5$.

#### Solution

La constante $2{,}5$ vérifie l’équation du point fixe obtenue à la question 2c. En soustrayant cette équation de la relation de récurrence, on obtient

$$
u_{n+1}-2{,}5=(0{,}7u_n+0{,}75)-(0{,}7\times 2{,}5+0{,}75)
$$

$$
u_{n+1}-2{,}5=0{,}7(u_n-2{,}5)
$$

Par définition, cela s’écrit

$$
v_{n+1}=0{,}7v_n
$$

Au rang zéro, $v_0=1-2{,}5$. **La suite $(v_n)$ est géométrique de raison $0{,}7$ et de terme initial $v_0=-1{,}5$.**

### Q3b

> [!INDICATION]
> Utiliser la formule du terme général d’une suite géométrique indexée à partir de zéro, puis retrouver $u_n$ à partir de $v_n$.

#### Solution

Le terme général est donné par le produit du terme initial par la raison à la puissance $n$.

$$
v_n=v_0\times 0{,}7^n
$$

$$
v_n=-1{,}5\times 0{,}7^n
$$

Avec $u_n=v_n+2{,}5$, on obtient pour tout entier naturel $n$

$$
\boxed{u_n=2{,}5-1{,}5\times 0{,}7^n}
$$

### Q4

> [!INDICATION]
> Traduire « dépasse » par une inégalité stricte et isoler la puissance de $0{,}7$.

> [!INDICATION]
> Prendre les logarithmes, puis tenir compte du signe de $\ln(0{,}7)$. Choisir le premier rang entier qui convient.

#### Solution

Il faut déterminer le premier $n$ tel que $u_n>2{,}4$. Avec la formule précédente, cela équivaut à

$$
1{,}5\times 0{,}7^n<0{,}1
$$

$$
0{,}7^n<\frac{1}{15}
$$

Le logarithme est strictement croissant, d’où l’inégalité équivalente

$$
n\ln(0{,}7)<\ln(1/15)
$$

Le réel $\ln(0{,}7)$ est négatif. En divisant, on obtient

$$
n>\frac{\ln(1/15)}{\ln(0{,}7)}
$$

Le quotient vaut environ $7{,}59$. Le plus petit entier qui convient est $8$. On peut vérifier directement que $u_7\approx 2{,}3765$ et $u_8\approx 2{,}4135$, en mg.

**Le dépassement a lieu à la huitième injection supplémentaire.**

## Exercice 3 (4 points)

Pour chacune des quatre affirmations, la justification se ramène à un test précis. Dans un repère orthonormé, le calcul d’un produit scalaire permet de tester l’orthogonalité. Pour décider si deux droites se coupent, on cherche des coordonnées qui satisfont simultanément leurs deux représentations.

### Q1

> [!INDICATION]
> Former deux vecteurs non colinéaires du plan $(ABC)$ et calculer leurs produits scalaires avec $\overrightarrow{SA}$.

#### Solution

Les coordonnées d’un vecteur s’obtiennent en soustrayant celles de son origine à celles de son extrémité.

$$
\overrightarrow{SA}=(3\,;0\,;3)
$$

$$
\overrightarrow{AB}=(-1\,;0\,;1)
$$

$$
\overrightarrow{AC}=(0\,;-\sqrt2\,;0)
$$

On calcule les produits scalaires dans le repère orthonormé.

$$
\overrightarrow{SA}\cdot\overrightarrow{AB}=3\times(-1)+0\times 0+3\times 1
$$

$$
\overrightarrow{SA}\cdot\overrightarrow{AB}=0
$$

$$
\overrightarrow{SA}\cdot\overrightarrow{AC}=3\times 0+0\times(-\sqrt2)+3\times 0
$$

$$
\overrightarrow{SA}\cdot\overrightarrow{AC}=0
$$

Les points $A$, $B$ et $C$ sont non alignés. Ainsi les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires et dirigent le plan. Le vecteur $\overrightarrow{SA}$ est non nul et orthogonal à chacun. **L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Paramétrer $(SB)$ en partant de $S$ avec la direction $\overrightarrow{SB}$. Donner un paramètre distinct à chaque droite.

> [!INDICATION]
> Utiliser d’abord l’ordonnée, qui est constante sur $(SB)$. Vérifier ensuite si les deux autres coordonnées peuvent coïncider.

#### Solution

On calcule $\overrightarrow{SB}=(2\,;0\,;4)$. Pour $t\in\mathbb R$, un point de $(SB)$ a pour coordonnées $(-1+2t\,;\sqrt2\,;-4+4t)$.

Sur $d$, l’ordonnée vaut $\sqrt2 k$. L’égalité à $\sqrt2$ force $k=1$. Cela fixe l’unique point de $d$ susceptible d’être commun aux deux droites. Ses coordonnées sont $(1\,;\sqrt2\,;-2)$.

Sur $(SB)$, pour obtenir l’abscisse $1$, il faut $t=1$. La cote de ce point est $0$. Les cotes étant différentes, aucun point ne vérifie les deux représentations. **L’affirmation 2 est fausse.**

> [!PIEGE]
> Chaque droite possède son propre paramètre. Deux points paramétrés coïncident lorsque leurs trois coordonnées coïncident.

### Q3

> [!INDICATION]
> Relever un vecteur directeur de $d$ dans son paramétrage, puis un vecteur normal à $P$ dans son équation. Quel test relie ces deux vecteurs ?

#### Solution

Les coefficients de $k$ donnent un vecteur directeur $\vec u=(-1\,;\sqrt2\,;-1)$ de $d$. Les coefficients des trois coordonnées dans l’équation de $P$ donnent un vecteur normal $\vec n=(1\,;0\,;-1)$. Leur produit scalaire vaut

$$
\vec u\cdot\vec n=(-1)\times1+\sqrt2\times0+(-1)\times(-1)
$$

$$
\vec u\cdot\vec n=0
$$

La direction de $d$ est donc parallèle au plan. Pour préciser la position de la droite, prenons son point de paramètre $k=0$, de coordonnées $(2\,;0\,;-1)$. En ce point, le membre $x-z+1$ vaut $4$. La droite est ainsi extérieure au plan. **L’affirmation 3 est vraie. La droite $d$ est strictement parallèle à $P$.**

### Q4

> [!INDICATION]
> Contrôler l’appartenance du point proposé au plan, puis comparer la direction de $(SH)$ avec celle d’un vecteur normal au plan.

#### Solution

On vérifie d’abord que $H$ satisfait l’équation de $P$.

$$
-3-(-2)+1=0
$$

Ensuite, le vecteur joignant $S$ à $H$ a pour coordonnées

$$
\overrightarrow{SH}=(-2\,;0\,;2)
$$

On a

$$
\overrightarrow{SH}=-2\vec n
$$

avec $\vec n=(1\,;0\,;-1)$, normal à $P$. La droite $(SH)$ est donc la perpendiculaire à $P$ menée par $S$. Elle coupe $P$ en $H$. **L’affirmation 4 est vraie.**

> [!METHODE]
> Pour trouver un projeté lorsque ses coordonnées sont inconnues, paramétrer la droite passant par le point de départ et dirigée par un normal. L’équation du plan détermine le paramètre de l’intersection.

## Exercice 4 (6 points)

## Partie A — Lecture graphique

Le nombre dérivé se lit sur la tangente en utilisant les unités des deux axes. Pour étudier la concavité, on examine la position de la courbe par rapport à la tangente. Le calcul de la partie B permet de retrouver les résultats tirés du tracé.

### Q1

> [!INDICATION]
> Choisir les deux points donnés sur la tangente et calculer le rapport entre variation d’ordonnée et variation d’abscisse.

#### Solution

La tangente $T$ passe par $A(1\,;0)$ et $B(0\,;-2)$. Le nombre dérivé en $1$ est son coefficient directeur.

$$
f'(1)=\frac{y_A-y_B}{x_A-x_B}
$$

$$
f'(1)=\frac{0-(-2)}{1-0}
$$

$$
\boxed{f'(1)=2}
$$

### Q2

> [!INDICATION]
> Pour une fonction concave, où la courbe se situe-t-elle par rapport à une tangente ? Examiner le tracé à droite de $A$.

#### Solution

La courbe d’une fonction dérivable concave sur un intervalle se trouve au-dessous de toute tangente prise dans cet intervalle. Or le tracé de $\mathcal C$ passe au-dessus de $T$ à droite de $A$. Cette portion au-dessus de la tangente **exclut que $f$ soit concave sur l’ensemble de $]\frac12\,;+\infty[$.**

Le calcul de la partie B retrouve cette conclusion en donnant $f''(x)>0$ pour tout $x>1$.

### Q3

> [!INDICATION]
> Observer la position de la courbe de chaque côté du point de tangence $A$. Relier un changement de concavité aux variations de $f'$ au voisinage de l’abscisse de $A$.

#### Solution

Le tracé est en dessous de $T$ à gauche de $A$ et au-dessus à droite. La fonction présente une partie concave à gauche de $1$ et convexe à droite. Ainsi $f'$ décroît près de $1$ à gauche et croît près de $1$ à droite. Elle atteint un minimum en $1$. Puisque $f'$ est dérivable en ce point intérieur, sa dérivée s’y annule.

$$
\boxed{f''(1)=0}
$$

La lecture graphique repère le changement de concavité. La formule de $f''$ établie dans la partie B confirme exactement que $f''(1)=0$.

## Partie B — Étude de fonction

Le logarithme népérien est défini pour un argument strictement positif et s’annule lorsque cet argument vaut $1$. La croissance de $\ln$ permet ensuite de déterminer le signe de $f$. Pour la courbure, le signe de $f''$ détermine les intervalles de convexité et de concavité.

### Q1

> [!INDICATION]
> Faire tendre $x$ vers $\frac12$ en restant dans le domaine. Calculer séparément la limite de $x$ et celle de l’argument du logarithme.

#### Solution

Pour $x>\frac12$, l’argument $2x-1$ est strictement positif. Lorsque $x$ tend vers $\frac12$ par la droite, cet argument tend vers $0$ par valeurs positives.

$$
\lim_{x\to(1/2)^+}\ln(2x-1)=-\infty
$$

Le facteur $x$ tend vers $\frac12$, qui est strictement positif. Le produit a donc pour limite

$$
\boxed{\lim_{x\to(1/2)^+}f(x)=-\infty}
$$

**La droite d’équation $x=\frac12$ est une asymptote verticale à $\mathcal C$.**

### Q2

> [!INDICATION]
> Appliquer la règle du produit nul en tenant compte du domaine. Retrouver l’argument auquel correspond un logarithme nul.

#### Solution

Sur $]\frac12\,;+\infty[$, le facteur $x$ est strictement positif. L’équation $x\ln(2x-1)=0$ équivaut donc à $\ln(2x-1)=0$. Comme $\ln$ est strictement croissante et que $\ln(1)=0$, cela donne

$$
2x-1=1
$$

$$
\boxed{x=1}
$$

Cette valeur appartient au domaine. Le point $A(1\,;0)$ est donc l’unique point où $\mathcal C$ rencontre l’axe des abscisses.

### Q3a

> [!INDICATION]
> Dériver séparément le logarithme et le quotient présents dans $f'$. Mettre ensuite les deux dérivées au même dénominateur.

#### Solution

Par la formule de dérivation de $\ln(w)$, le premier terme de $f'$ a pour dérivée

$$
\bigl(\ln(2x-1)\bigr)'=\frac{2}{2x-1}
$$

Pour la dérivée du quotient, on utilise $(u/v)'=(u'v-uv')/v^2$.

$$
\left(\frac{2x}{2x-1}\right)'=\frac{2(2x-1)-4x}{(2x-1)^2}
$$

Le numérateur de cette dernière fraction se réduit à $-2$. Par addition des dérivées,

$$
f''(x)=\frac{2}{2x-1}-\frac{2}{(2x-1)^2}
$$

$$
f''(x)=\frac{2(2x-1)-2}{(2x-1)^2}
$$

$$
\boxed{f''(x)=\frac{4(x-1)}{(2x-1)^2}}
$$

### Q3b

> [!INDICATION]
> Repérer de quel facteur dépend le signe de $f''$. Chercher un changement de signe et utiliser le résultat de la question 2 pour l’ordonnée.

#### Solution

Le dénominateur $(2x-1)^2$ est strictement positif sur tout le domaine. Ainsi $f''$ est strictement négative sur $]\frac12\,;1[$ et strictement positive sur $]1\,;+\infty[$. Elle s’annule en $1$. La fonction est donc concave sur le premier intervalle et convexe sur le second. Elle change de convexité une seule fois, en $x=1$.

**L’unique point d’inflexion est $A(1\,;0)$.** C’est le point d’intersection avec l’axe des abscisses trouvé à la question 2.

> [!PIEGE]
> Pour conclure à une inflexion avec la dérivée seconde, établir le changement de signe de part et d’autre du zéro.

### Q4a

> [!INDICATION]
> Pour $x\in[1\,;2]$, comparer l’argument du logarithme à $1$. Examiner aussi le signe du facteur $x$.

#### Solution

Pour tout $x$ dans $[1\,;2]$, on a $2x-1\geq 1$. La croissance du logarithme donne $\ln(2x-1)\geq\ln(1)$, et $\ln(1)=0$. En multipliant par $x>0$, on obtient

$$
\boxed{f(x)\geq 0}
$$

La courbe est donc au-dessus de l’axe des abscisses ou sur celui-ci sur tout l’intervalle d’intégration.

### Q4b

> [!INDICATION]
> Intégrer séparément les trois termes de la décomposition donnée. Dans le dernier terme, reconnaître l’expression de la dérivée d’un logarithme composé.

#### Solution

La décomposition de l’énoncé contient $\frac{x}{2}$, $\frac{1}{4}$ et $\frac18\frac{2}{2x-1}$. Comme $\frac{2}{2x-1}$ est la dérivée de $\ln(2x-1)$, une primitive sur $[1\,;2]$ est

$$
F(x)=\frac{x^2}{4}+\frac{x}{4}+\frac18\ln(2x-1)
$$

Le logarithme s’annule à la borne inférieure puisque son argument y vaut $1$. À la borne supérieure, son argument vaut $3$.

$$
F(2)=\frac32+\frac18\ln(3)
$$

$$
F(1)=\frac12
$$

La différence $F(2)-F(1)$ donne

$$
\boxed{\int_1^2\frac{x^2}{2x-1}\,\mathrm dx=1+\frac18\ln(3)}
$$

### Q4c

> [!INDICATION]
> Utiliser le signe de $f$ pour écrire l’aire comme une intégrale. Dans l’intégration par parties, dériver le logarithme et prendre une primitive du facteur polynomial.

> [!INDICATION]
> Comparer l’intégrale restante à celle de la question 4b. Calculer le terme entre crochets aux deux bornes.

#### Solution

Puisque $f$ est positive sur $[1\,;2]$, l’aire en unités d’aire est

$$
\mathcal A=\int_1^2 x\ln(2x-1)\,\mathrm dx
$$

On choisit $u(x)=\ln(2x-1)$ et $v(x)=\frac{x^2}{2}$. Ces deux fonctions sont dérivables sur $[1\,;2]$. Leurs dérivées, continues sur cet intervalle, sont

$$
u'(x)=\frac{2}{2x-1}
$$

$$
v'(x)=x
$$

La formule d’intégration par parties donne

$$
\mathcal A=\left[\frac{x^2}{2}\ln(2x-1)\right]_1^2-\int_1^2\frac{x^2}{2x-1}\,\mathrm dx
$$

Le crochet vaut $2\ln(3)$ à la borne supérieure. À la borne inférieure, le produit s’annule puisque $\ln(1)=0$. Le résultat de la question 4b fournit l’intégrale restante.

$$
\mathcal A=2\ln(3)-\left(1+\frac18\ln(3)\right)
$$

$$
\boxed{\mathcal A=\frac{15}{8}\ln(3)-1}
$$

> [!METHODE]
> Pour intégrer un produit d’un polynôme et d’un logarithme, dériver le logarithme conduit ici à une fraction rationnelle. L’intégrale de cette fraction avait été préparée à la question précédente.

## Partie C — Généralisation

Le paramètre $a$ est fixé et strictement positif lors de chaque étude. Il déplace le bord du domaine et l’abscisse du changement de convexité. Pour obtenir l’ensemble des points d’inflexion, on calcule ensuite leur ordonnée en fonction de $a$.

### Q1

> [!INDICATION]
> Étudier le signe des facteurs de $f_a''$. Vérifier que l’abscisse où le numérateur s’annule appartient au domaine, puis préciser les signes de part et d’autre.

#### Solution

Pour tout $x>\frac1a$, le carré $(ax-1)^2$ est strictement positif. Comme $a>0$, le signe de $f_a''(x)$ est celui de $ax-2$. Ce terme s’annule uniquement en $x=\frac2a$, qui est strictement supérieur à $\frac1a$.

Sur $]\frac1a\,;\frac2a[$, la dérivée seconde est strictement négative et la courbe est concave. Sur $]\frac2a\,;+\infty[$, elle est strictement positive et la courbe est convexe. **Il y a un unique changement de convexité, au point $A_a$ d’abscisse $\frac2a$.**

### Q2

> [!INDICATION]
> Remplacer $x$ par l’abscisse trouvée dans l’expression de $f_a$. Chercher une équation de droite commune à tous les points ainsi obtenus.

#### Solution

L’ordonnée de $A_a$ est la valeur de $f_a$ en son abscisse $\frac2a$.

$$
f_a\left(\frac2a\right)=\frac2a\ln\left(a\frac2a-1\right)
$$

$$
f_a\left(\frac2a\right)=\frac2a\ln(1)
$$

$$
f_a\left(\frac2a\right)=0
$$

Tous les points $A_a(\frac2a\,;0)$ ont donc une ordonnée nulle pour $a>0$. **Ils sont alignés sur l’axe des abscisses, d’équation $y=0$.**

## Bilan

- Dans un arbre, identifier la population de référence de chaque probabilité conditionnelle. Pour une somme de variables, isoler l’hypothèse d’indépendance avant d’additionner les variances. Recentrer l’intervalle demandé sur l’espérance pour reconnaître quand appliquer Bienaymé-Tchebychev.
- Pour une équation différentielle affine ou une suite récurrente affine, repérer la quantité d’équilibre. Dans une inéquation de seuil, vérifier à la fois le sens de la comparaison après division et l’inclusion du seuil. Pour la suite, revenir ensuite à un rang entier.
- En géométrie de l’espace, déterminer d’abord les vecteurs directeurs et normaux. Une intersection de droites demande l’égalité des trois coordonnées. Un projeté orthogonal combine l’appartenance au plan et la perpendicularité de la droite de projection.
- Pour une fonction logarithmique, vérifier le signe de l’argument au bord du domaine. Un changement de signe de la dérivée seconde caractérise l’inflexion dans les fonctions étudiées ici. Pour une aire, contrôler le signe de la fonction avant d’intégrer et évaluer le terme de bord aux deux extrémités.
