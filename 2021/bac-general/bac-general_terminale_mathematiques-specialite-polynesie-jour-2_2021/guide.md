# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/998f770af1cb366e1ba6bd53091c19ea48d29ac9#diff-596cc3f12613db4c853b5efb38dddf42558c931214c073cbd4e9ace0a11553a7) |

## Présentation du sujet

L’épreuve dure quatre heures. Les exercices 1, 2 et 3 sont obligatoires. Le candidat indique ensuite sur sa copie lequel des deux exercices A ou B il traite. Chaque exercice vaut cinq points. Les deux options sont corrigées ici.

- **Exercice 1** — Le calcul des premiers termes et une récurrence préparent l’étude à long terme d’une population. Il faut reconnaître une suite géométrique après un changement de variable.
- **Exercice 2** — Un arbre permet d’étudier les résultats d’un test. Les tirages répétés conduisent à une loi binomiale, puis à une inégalité à résoudre avec le logarithme.
- **Exercice 3** — Dans un cube, on passe des coordonnées des sommets à l’équation d’un plan. La dernière question calcule une hauteur de pyramide par intersection d’une droite et d’un plan.
- **Exercice A** — Les trois parties portent sur la lecture d’une tangente, la résolution d’une équation différentielle et l’étude des variations et de la convexité d’une fonction.
- **Exercice B** — L’étude du signe d’une fonction auxiliaire contenant un logarithme sert à déterminer le maximum d’un bénéfice.

Les premières questions de chaque exercice sont accessibles avec les définitions. Les justifications du seuil de probabilité, du calcul de la hauteur et de l’unicité du zéro demandent plusieurs étapes. On peut prévoir environ 50 minutes par exercice traité et garder 40 minutes pour la lecture du sujet et la relecture.

## Exercice 1 — Commun à tous les candidats (5 points)

On transforme une récurrence affine en une récurrence géométrique en étudiant l’écart à une valeur stable. Une suite décroissante et minorée converge, et le terme général d’une suite géométrique permet ensuite d’identifier une limite.

### Q1

> [!INDICATION]
> Appliquez la relation de récurrence au rang $0$, puis au rang $1$ avec la valeur que vous venez de trouver.

#### Solution

Pour calculer $u_1$, on remplace $u_n$ par $u_0$ dans la relation de récurrence.

$$
u_1=0{,}95\times 10\,000+200
$$

$$
\boxed{u_1=9\,700}
$$

On réutilise $u_1$ pour calculer $u_2$.

$$
u_2=0{,}95\times 9\,700+200
$$

$$
\boxed{u_2=9\,415}
$$

### Q2

> [!INDICATION]
> Pour l’hérédité, comparez $0{,}95u_n+200$ à l’expression obtenue en remplaçant $u_n$ par le seuil de $4\,000$.

> [!INDICATION]
> En b, quelle hypothèse complète la décroissance dans le théorème de convergence des suites monotones ?

#### Solution

**a.** On veut établir par récurrence la propriété $u_n>4\,000$ pour tout entier naturel $n$.

- **Initialisation.** Le terme initial $u_0$ vaut $10\,000$. Il est strictement supérieur à $4\,000$.
- **Hérédité.** Supposons $u_n>4\,000$ pour un entier naturel $n$. La multiplication par $0{,}95$, qui est positif, puis l’addition de $200$ conservent l’inégalité stricte. D’après la relation de récurrence,

$$
u_{n+1}>0{,}95\times4\,000+200
$$

Le membre de droite vaut $4\,000$. La propriété est donc vraie au rang $n+1$. Le principe de récurrence donne

$$
\boxed{u_n>4\,000\quad\text{pour tout }n\in\mathbb N}
$$

**b.** La suite est décroissante d’après l’énoncé et minorée par $4\,000$ d’après la question a. Le théorème de convergence des suites monotones s’applique. **La suite $(u_n)$ converge.**

> [!PIEGE]
> Le théorème garantit une limite supérieure ou égale au minorant. Le calcul de la limite demande un argument supplémentaire.

### Q3

> [!INDICATION]
> Appliquez la définition de $v_n$ au rang $0$, puis au rang $n+1$. Utilisez la récurrence de $(u_n)$ et cherchez à faire réapparaître l’écart $u_n-4\,000$.

> [!INDICATION]
> Écrivez le terme général d’une suite géométrique, puis revenez à $u_n$. Pour la limite, situez la raison par rapport à $0$ et à $1$.

#### Solution

**a.** Au rang $0$, on retranche $4\,000$ à la valeur initiale.

$$
v_0=10\,000-4\,000
$$

$$
\boxed{v_0=6\,000}
$$

**b.** Pour tout entier naturel $n$,

$$
v_{n+1}=0{,}95u_n+200-4\,000
$$

Le terme constant $200-4\,000$ vaut $-0{,}95\times4\,000$. On peut donc factoriser.

$$
v_{n+1}=0{,}95(u_n-4\,000)
$$

$$
v_{n+1}=0{,}95v_n
$$

**La suite $(v_n)$ est géométrique de raison $0{,}95$.**

**c.** Une suite géométrique de premier terme $v_0$ et de raison $q$ vérifie $v_n=v_0q^n$. Ici,

$$
v_n=6\,000\times0{,}95^n
$$

On ajoute $4\,000$ pour retrouver $u_n$. Pour tout entier naturel $n$,

$$
\boxed{u_n=4\,000+6\,000\times0{,}95^n}
$$

**d.** La raison $0{,}95$ appartient à $]0\,;\,1[$. Ses puissances tendent donc vers $0$. Il vient

$$
\boxed{\lim_{n\to+\infty}u_n=4\,000}
$$

> [!METHODE]
> Pour une récurrence de la forme $u_{n+1}=a u_n+b$ avec $a\ne 1$, cherchez une valeur $L$ vérifiant $L=aL+b$. En étudiant l’écart $u_n-L$, on obtient une récurrence où le terme constant s’annule.

### Q4

> [!INDICATION]
> Associez le coefficient $0{,}95$ et le terme $200$ à deux moments distincts de l’année.

> [!INDICATION]
> Examinez successivement le risque d’extinction dans le modèle et le franchissement du seuil de la moitié de l’effectif de 2020.

#### Solution

On prend $u_n$ pour effectif à la fin de l’année $2020+n$. L’année suivante, la baisse de $5\,\%$ multiplie cet effectif par $0{,}95$, puis la réintroduction ajoute $200$ individus.

En fin d’année, le modèle donne $u_n>4\,000$. Juste après la baisse, l’effectif vérifie $0{,}95u_n>3\,800$. L’effectif reste donc positif aux deux étapes.

La moitié de $10\,000$ vaut $5\,000$. Comme la limite $4\,000$ est strictement en dessous de ce seuil, l’effectif est inférieur à $5\,000$ à partir d’un certain rang. La fraction de la population initiale perdue à long terme vaut

$$
\frac{10\,000-4\,000}{10\,000}=0{,}60
$$

**L’affirmation est justifiée dans le modèle, avec une perte à long terme de $60\,\%$ de l’effectif initial.**

## Exercice 2 — Commun à tous les candidats (5 points)

L’arbre pondéré représente d’abord l’état de santé, puis le résultat du test. Le produit des probabilités le long d’un chemin donne la probabilité de l’intersection correspondante. Les probabilités de chemins incompatibles s’additionnent.

### Q1

> [!INDICATION]
> Distinguez d’abord les personnes infectées et les personnes saines. Sur chaque branche, séparez ensuite les deux résultats du test et complétez chaque paire de probabilités à $1$.

#### Solution

Les événements $\overline M$ et $\overline T$ signifient respectivement que la personne est saine et que son test est négatif. La probabilité d’être sain est $1-0{,}07$, soit $0{,}93$. Parmi les personnes infectées, la proportion de tests positifs est $1-0{,}20$, soit $0{,}80$. Parmi les personnes saines, celle de tests négatifs est $1-0{,}01$, soit $0{,}99$.

```text
Départ
├── M (0,07)
│   ├── T (0,80)
│   └── non T (0,20)
└── non M (0,93)
    ├── T (0,01)
    └── non T (0,99)
```

> [!METHODE]
> Dans un énoncé probabiliste, « parmi les personnes infectées » fixe l’événement conditionnant. La probabilité qui suit se place sur une branche issue de $M$.

### Q2

> [!INDICATION]
> En a, repérez l’unique chemin qui réalise à la fois $M$ et $T$.

> [!INDICATION]
> En b, recensez tous les chemins qui aboutissent à $T$. Leurs événements sont incompatibles.

#### Solution

**a.** On multiplie le poids de la branche $M$ par celui de la branche $T$ qui suit.

$$
P(M\cap T)=P(M)P(T\mid M)
$$

$$
P(M\cap T)=0{,}07\times0{,}80
$$

$$
\boxed{P(M\cap T)=0{,}056}
$$

**b.** Puisque $M$ et $\overline M$ forment une partition, la formule des probabilités totales donne

$$
P(T)=P(M)P(T\mid M)+P(\overline M)P(T\mid\overline M)
$$

On ajoute au résultat de a la probabilité du chemin des tests positifs chez les personnes saines.

$$
P(T)=0{,}056+0{,}93\times0{,}01
$$

$$
\boxed{P(T)=0{,}0653}
$$

### Q3

> [!INDICATION]
> Identifiez l’événement dont la réalisation est connue. Sa probabilité sert de dénominateur dans la formule de conditionnement.

#### Solution

On cherche la proportion de personnes infectées parmi celles dont le test est positif. Comme $P(T)>0$, la formule de conditionnement donne

$$
P(M\mid T)=\frac{P(M\cap T)}{P(T)}
$$

$$
P(M\mid T)=\frac{0{,}056}{0{,}0653}
$$

$$
\boxed{P(M\mid T)\approx0{,}86}
$$

> [!PIEGE]
> Dans un arbre, une branche qui part de $M$ donne une probabilité conditionnée par $M$. Pour un conditionnement par $T$, calculez le quotient avec $P(T)$ au dénominateur.

### Q4

> [!INDICATION]
> En a, définissez le succès d’un tirage. À quoi sert l’assimilation à un tirage avec remise ?

> [!INDICATION]
> En b, choisissez les deux places des succès parmi les dix. Pour un choix de places fixé, multipliez les probabilités des résultats dans cet ordre.

#### Solution

**a.** Avec remise, les dix tests sont des épreuves de Bernoulli indépendantes, chacune de probabilité de succès $p=0{,}0653$. Le succès est l’obtention d’un test positif. Le nombre $X$ de succès suit la loi

$$
\boxed{X\sim\mathcal B(10\,;\,0{,}0653)}
$$

**b.** Deux tests positifs à des places données et huit tests négatifs ont pour probabilité $p^2(1-p)^8$. Les $\binom{10}{2}$ choix de places donnent des événements incompatibles. On obtient

$$
P(X=2)=\binom{10}{2}p^2(1-p)^8
$$

$$
P(X=2)=45\times0{,}0653^2\times0{,}9347^8
$$

$$
\boxed{P(X=2)\approx0{,}11}
$$

### Q5

> [!INDICATION]
> Quel est l’événement contraire de « au moins un test positif » ? Écrivez sa probabilité pour un nombre $n$ de personnes testées.

> [!INDICATION]
> Une fois la puissance isolée, prenez le logarithme des deux membres. Vérifiez le signe du nombre par lequel vous divisez.

#### Solution

Notons $X_n$ le nombre de tests positifs. Par indépendance, la probabilité que les $n$ tests soient négatifs est le produit de $n$ facteurs égaux à $0{,}9347$.

$$
P(X_n=0)=0{,}9347^n
$$

$$
P(X_n\geq1)=1-0{,}9347^n
$$

Pour que cette dernière probabilité soit strictement supérieure à $0{,}99$, il faut et il suffit que

$$
0{,}9347^n<0{,}01
$$

La fonction $\ln$ est strictement croissante et transforme une puissance en produit. La condition équivaut à

$$
n\ln(0{,}9347)<\ln(0{,}01)
$$

Le logarithme de $0{,}9347$ est négatif, ce qui inverse le sens de l’inégalité à la division. On doit donc avoir

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}9347)}
$$

Le quotient vaut environ $68{,}195$. Le premier entier strictement au-dessus est $69$. On peut vérifier le franchissement du seuil avec les probabilités des deux rangs voisins.

$$
P(X_{68}\geq1)\approx0{,}98987
$$

$$
P(X_{69}\geq1)\approx0{,}99053
$$

**Il faut tester au moins $69$ personnes.**

## Exercice 3 — Commun à tous les candidats (5 points)

Le repère orthonormé permet de calculer des longueurs et des produits scalaires à partir des coordonnées. La hauteur issue de $M$ se construit en suivant la droite qui passe par $M$ et qui est orthogonale au plan de la base.

### Q1

> [!INDICATION]
> Repérez les axes définis par $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$. Pour les sommets du haut, partez du sommet situé juste en dessous.

#### Solution

Les coordonnées de $B$, $D$ et $E$ se lisent sur les axes. Pour $G$, on passe par $C$ et on monte d’une unité selon $\overrightarrow{AE}$. Pour $H$, on suit la même direction depuis $D$. Les déplacements depuis $A$ s’écrivent

$$
\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}
$$

$$
\overrightarrow{AH}=\overrightarrow{AD}+\overrightarrow{AE}
$$

$$
\begin{array}{c|c}
\text{Point} & \text{Coordonnées} \\ \hline
B & (1\,;\,0\,;\,0) \\
D & (0\,;\,1\,;\,0) \\
E & (0\,;\,0\,;\,1) \\
G & (1\,;\,1\,;\,1) \\
H & (0\,;\,1\,;\,1)
\end{array}
$$

### Q2

> [!INDICATION]
> Pour chacun des trois segments $[EG]$, $[GD]$ et $[DE]$, identifiez la face du cube qui le contient. Comment calculer une diagonale de face à partir de l’arête ?

> [!INDICATION]
> Dans la formule d’aire fournie, remplacez $c$ par la longueur obtenue à la question a.

#### Solution

**a.** Dans les faces EFGH, DCGH et ADHE, on repère respectivement les diagonales $[EG]$, $[GD]$ et $[DE]$. Chaque diagonale est l’hypoténuse d’un triangle rectangle dont les deux autres côtés ont une longueur de $1$. Par le théorème de Pythagore, leur longueur $d$ vérifie

$$
d^2=1^2+1^2
$$

$$
d=\sqrt2
$$

Les trois côtés ont donc la même longueur. **Le triangle $EGD$ est équilatéral de côté $\sqrt2$.**

**b.** On utilise la formule $\mathcal A=\frac{\sqrt3}{4}c^2$ pour un triangle équilatéral. Ici,

$$
\mathcal A_{EGD}=\frac{\sqrt3}{4}(\sqrt2)^2
$$

$$
\boxed{\mathcal A_{EGD}=\frac{\sqrt3}{2}}
$$

Ce résultat est exprimé en unités d’aire.

### Q3

> [!INDICATION]
> La relation donnée exprime un déplacement depuis $B$. Utilisez Chasles pour obtenir le déplacement depuis l’origine $A$.

#### Solution

Pour calculer $\overrightarrow{BH}$, on soustrait aux coordonnées de $H$ celles de $B$.

$$
\overrightarrow{BH}=
\begin{pmatrix}
0-1\\
1-0\\
1-0
\end{pmatrix}
$$

Depuis $A$, on suit le vecteur $\overrightarrow{AB}$ puis le tiers de $\overrightarrow{BH}$.

$$
\overrightarrow{AM}=\overrightarrow{AB}+\frac13\overrightarrow{BH}
$$

$$
\overrightarrow{AM}=
\begin{pmatrix}
1-\frac13\\
\frac13\\
\frac13
\end{pmatrix}
$$

On lit ainsi **$M\left(\frac23\,;\,\frac13\,;\,\frac13\right)$.**

### Q4

> [!INDICATION]
> En a, choisissez deux vecteurs non colinéaires du plan et calculez leurs produits scalaires avec $\vec n$.

> [!INDICATION]
> En b, utilisez les coordonnées du vecteur normal pour écrire la forme de l’équation du plan. Fixez le terme constant à l’aide d’un point connu.

> [!INDICATION]
> En c, déterminez quel vecteur peut diriger la droite orthogonale au plan, puis traduisez le fait qu’elle passe par $M$.

#### Solution

**a.** En soustrayant les coordonnées des sommets, on trouve $\overrightarrow{EG}(1\,;\,1\,;\,0)$ et $\overrightarrow{ED}(0\,;\,1\,;\,-1)$. Les deux vecteurs sont non colinéaires puisque $EGD$ est un triangle. Dans le repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang.

$$
\vec n\cdot\overrightarrow{EG}=(-1)\times1+1\times1+1\times0
$$

$$
\vec n\cdot\overrightarrow{ED}=(-1)\times0+1\times1+1\times(-1)
$$

Les deux résultats valent $0$. Un vecteur non nul orthogonal à deux vecteurs non colinéaires d’un plan est normal à ce plan. **Ainsi, $\vec n$ est normal à $(EGD)$.**

**b.** Les coefficients des trois coordonnées dans l’équation sont les composantes du vecteur normal. On écrit donc

$$
-x+y+z+d=0
$$

Le point $E(0\,;\,0\,;\,1)$ est dans le plan, ce qui donne $1+d=0$. Ainsi $d=-1$ et le plan $(EGD)$ a pour équation

$$
\boxed{-x+y+z-1=0}
$$

**c.** Le vecteur $\vec n$ dirige $\mathcal D$ puisque cette droite est orthogonale au plan. Elle passe par $M$. Ses points $P$ sont donc caractérisés par $\overrightarrow{MP}=t\vec n$ pour $t\in\mathbb R$. On obtient la représentation suivante.

$$
\begin{cases}
x=\dfrac23-t\\
y=\dfrac13+t\\
z=\dfrac13+t
\end{cases}
$$

### Q5

> [!INDICATION]
> Le pied de la hauteur appartient au plan de la base et à la droite qui porte la hauteur. Imposez ces deux conditions avec les équations de la Q4.

> [!INDICATION]
> Une fois le paramètre trouvé, servez-vous de la norme de $\overrightarrow{MK}$ et de l’aire déjà calculée.

#### Solution

**a.** La hauteur issue de $M$ est portée par $\mathcal D$. Son pied $K$ est le point de $\mathcal D$ qui vérifie l’équation du plan $(EGD)$.

$$
-\left(\frac23-t\right)+\left(\frac13+t\right)+\left(\frac13+t\right)-1=0
$$

Les termes en $t$ s’ajoutent et il reste $-1$ comme terme constant.

$$
3t-1=0
$$

$$
t=\frac13
$$

En reportant ce paramètre dans les trois coordonnées de la droite, on obtient **$K\left(\frac13\,;\,\frac23\,;\,\frac23\right)$.**

**b.** Dans la représentation paramétrique, le déplacement de $M$ à $K$ est $\frac13\vec n$. La hauteur est la norme de ce déplacement.

$$
MK=\frac13\sqrt{(-1)^2+1^2+1^2}
$$

$$
MK=\frac{\sqrt3}{3}
$$

On utilise l’aire de $EGD$ calculée en Q2b.

$$
V=\frac13\times\frac{\sqrt3}{2}\times\frac{\sqrt3}{3}
$$

$$
\boxed{V=\frac16}
$$

Le résultat est exprimé en unités de volume.

> [!METHODE]
> Pour calculer la distance d’un point à un plan, paramétrez la perpendiculaire au plan passant par ce point, déterminez son intersection avec le plan, puis calculez la distance entre les deux points.

## Exercice A — Partie 1

Le point de contact fournit une valeur de la fonction. Le coefficient directeur de la tangente fournit une valeur de sa dérivée. La façon dont la pente varie le long de la courbe permet de conjecturer la convexité.

### Q1

> [!INDICATION]
> Repérez l’ordonnée de $A$, puis calculez le coefficient directeur de la droite $(AB)$ à partir des coordonnées données.

#### Solution

On lit l’ordonnée du point de la courbe d’abscisse $0$, qui est $A$.

$$
\boxed{f(0)=2}
$$

La droite $(AB)$ est tangente à la courbe en $A$. Sa pente est la variation d’ordonnée divisée par la variation d’abscisse de $A$ à $B$.

$$
f'(0)=\frac{y_B-y_A}{x_B-x_A}
$$

$$
f'(0)=\frac{0-2}{2-0}
$$

$$
\boxed{f'(0)=-1}
$$

### Q2

> [!INDICATION]
> Suivez les pentes des tangentes de gauche à droite. Cherchez une portion où leur coefficient directeur augmente.

#### Solution

Une fonction dérivable est convexe sur un intervalle si sa dérivée y est croissante. Sur la portion dessinée de l’abscisse $0$ à l’abscisse $3$, la courbe descend en s’aplatissant. Les pentes, négatives, paraissent se rapprocher de $0$ et donc augmenter.

**Un intervalle sur lequel $f$ semble convexe est $[0\,;\,3]$.** Le calcul de la partie 3 permet de confirmer la convexité sur tout $[0\,;\,+\infty[$.

## Exercice A — Partie 2

Une équation homogène $y'=ay$ a pour solutions $x\mapsto C\mathrm{e}^{ax}$, avec $C$ réel. Pour l’équation proposée, la soustraction d’une solution particulière permet de se ramener à cette forme.

### Q1

> [!INDICATION]
> Identifiez le coefficient de $y$ dans l’équation homogène et appliquez la forme des solutions rappelée ci-dessus.

#### Solution

Pour une solution de $(H)$, on dérive le produit $\mathrm{e}^xy(x)$.

$$
\big(\mathrm{e}^xy(x)\big)'=\mathrm{e}^x\big(y'(x)+y(x)\big)
$$

Cette dérivée est nulle car $y'=-y$. Le produit est donc constant sur $\mathbb R$. Réciproquement, la dérivée de $C\mathrm{e}^{-x}$ est l’opposé de cette fonction. Les solutions sont exactement

$$
\boxed{y(x)=C\mathrm{e}^{-x}}
$$

où $C$ est un réel quelconque.

### Q2

> [!INDICATION]
> Écrivez l’équation vérifiée par $y$ si $y$ est solution, et celle vérifiée par la solution particulière $g$.

> [!INDICATION]
> Soustrayez membre à membre et utilisez la Q1. Vérifiez aussi que la somme obtenue est bien une solution.

#### Solution

Si $y$ vérifie $(E)$, on pose $h=y-g$. Dans la soustraction de l’équation de $y$ et de celle de $g$, les termes $\mathrm{e}^{-x}$ se compensent.

$$
h'=-h
$$

Ainsi, $h$ est de la forme $h(x)=C\mathrm{e}^{-x}$. Réciproquement, si $h'=-h$, alors

$$
(g+h)'=-g+\mathrm{e}^{-x}-h
$$

Le membre de droite vaut $-(g+h)+\mathrm{e}^{-x}$, donc $g+h$ vérifie $(E)$. En remplaçant $g$ par la solution particulière fournie, l’ensemble des solutions est donné par

$$
\boxed{y(x)=(x+C)\mathrm{e}^{-x}}
$$

avec $C\in\mathbb R$.

### Q3

> [!INDICATION]
> Évaluez la solution générale en $x=0$ et utilisez la condition imposée.

#### Solution

Pour la solution recherchée, on a

$$
f(0)=(0+C)\mathrm{e}^0
$$

La valeur $\mathrm{e}^0$ est $1$. La condition $f(0)=2$ fixe donc $C=2$. La fonction cherchée est

$$
\boxed{f(x)=(x+2)\mathrm{e}^{-x}}
$$

## Exercice A — Partie 3

Le signe de $f'$ détermine les variations de $f$. Le signe de $f''$ détermine celles de $f'$ et permet d’en déduire la convexité.

### Q1

> [!INDICATION]
> En a, appliquez la formule de dérivation d’un produit. Pensez à la dérivée de l’exposant $-x$.

> [!INDICATION]
> En b, gardez la dérivée sous forme factorisée. Cherchez le zéro du facteur qui peut changer de signe.

#### Solution

**a.** La dérivée du facteur affine vaut $1$ et celle du facteur exponentiel vaut $-\mathrm{e}^{-x}$. La règle du produit donne

$$
f'(x)=\mathrm{e}^{-x}-(x+2)\mathrm{e}^{-x}
$$

$$
\boxed{f'(x)=(-x-1)\mathrm{e}^{-x}}
$$

**b.** Le facteur exponentiel est strictement positif sur $\mathbb R$. Le facteur $-x-1$ s’annule en $-1$. Il est positif à gauche et négatif à droite de cette abscisse. Au point de changement de signe,

$$
f(-1)=(-1+2)\mathrm{e}^{-(-1)}
$$

$$
f(-1)=\mathrm{e}
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & -1 & & +\infty \\ \hline
\text{Signe de }f'(x) & & + & 0 & - & \\ \hline
\text{Variations de }f & & \nearrow & \mathrm{e} & \searrow &
\end{array}
$$

**Le maximum sur $\mathbb R$ vaut $\mathrm e$ et est atteint en $-1$.**

> [!METHODE]
> Pour obtenir la valeur de l’extremum, injectez l’abscisse où la dérivée change de signe dans la fonction $f$.

### Q2

> [!INDICATION]
> En a, dérivez à nouveau un produit en partant de la forme factorisée de $f'$.

> [!INDICATION]
> En b, étudiez le signe de la dérivée seconde sur l’intervalle demandé et appliquez le critère de convexité.

#### Solution

**a.** La dérivée de $-x-1$ vaut $-1$. En dérivant l’exponentielle, on multiplie par $-1$, ce qui fait apparaître le facteur $x+1$ dans le deuxième terme.

$$
f''(x)=-\mathrm{e}^{-x}+(x+1)\mathrm{e}^{-x}
$$

$$
\boxed{f''(x)=x\mathrm{e}^{-x}}
$$

**b.** Sur $[0\,;\,+\infty[$, le facteur $x$ est positif ou nul et le facteur exponentiel est strictement positif. On a donc $f''(x)\geq0$ sur cet intervalle. La fonction $f'$ y est croissante et **$f$ est convexe sur $[0\,;\,+\infty[$.**

## Exercice B — Partie 1 · Étude d’une fonction auxiliaire

La dérivée du logarithme népérien sur $]0\,;\,+\infty[$ est $x\mapsto 1/x$. On étudie ici les variations de $f$ pour repérer son unique zéro et en déduire son signe.

### Q1

> [!INDICATION]
> Dérivez séparément les trois termes de $f$ puis réduisez les termes obtenus au même dénominateur.

> [!INDICATION]
> Sur $[1\,;\,4]$, quel facteur fixe le signe du quotient ? Cherchez où ce facteur s’annule.

> [!INDICATION]
> Pour passer du signe de la dérivée aux variations, étudiez chaque intervalle délimité par le zéro de $f'$.

#### Solution

**a.** La dérivée de $-30x+50$ vaut $-30$. En utilisant la dérivée de $\ln$, on obtient

$$
f'(x)=-30+\frac{35}{x}
$$

$$
\boxed{f'(x)=\frac{35-30x}{x}}
$$

**b.** Sur l’intervalle étudié, $x$ est strictement positif. Le signe de $f'(x)$ est donc celui du numérateur, qui s’annule pour $x=\frac76$. Son coefficient directeur $-30$ est négatif. Ainsi, il est positif avant $\frac76$ et négatif après $\frac76$.

$$
\begin{array}{c|ccccc}
x & 1 & & \frac76 & & 4 \\ \hline
\text{Signe de }f'(x) & & + & 0 & - &
\end{array}
$$

**c.** Le signe strict de la dérivée à l’intérieur de chacun des deux intervalles donne des variations strictes. **La fonction $f$ est strictement croissante sur $\left[1\,;\,\frac76\right]$, puis strictement décroissante sur $\left[\frac76\,;\,4\right]$.**

### Q2

> [!INDICATION]
> Pour la branche croissante, comparez les valeurs de $f$ à celle en $1$. Sur la branche décroissante, comparez le signe des valeurs aux deux bornes.

> [!INDICATION]
> Associez la continuité à l’existence d’une racine, puis la stricte monotonie à son unicité sur la branche concernée.

#### Solution

La fonction $f$ est continue sur $[1\,;\,4]$ par continuité du logarithme sur les réels strictement positifs. À gauche, $\ln 1$ est nul, donc

$$
f(1)=20
$$

Comme $f$ est croissante sur $\left[1\,;\,\frac76\right]$, elle y reste au moins égale à $20$. En particulier, $f\left(\frac76\right)>0$. À droite, on a

$$
f(4)=-70+35\ln 4
$$

$$
f(4)\approx-21{,}480
$$

Sur $\left[\frac76\,;\,4\right]$, la fonction continue passe d’une valeur positive à une valeur négative. Le théorème des valeurs intermédiaires donne une solution de $f(x)=0$ dans $\left]\frac76\,;\,4\right[$. La stricte décroissance sur cet intervalle assure l’unicité. **La solution $\alpha$ est unique sur $[1\,;\,4]$.**

On peut encadrer $\alpha$ à la calculatrice en évaluant $f$ de part et d’autre de son zéro. On trouve $f(2{,}9147)>0$ et $f(2{,}9148)<0$. Donc $\alpha\in]2{,}9147\,;\,2{,}9148[$, d’où

$$
\boxed{\alpha\approx 2{,}915\ \text{à }10^{-3}\text{ près}}
$$

> [!METHODE]
> En cas de recherche par dichotomie, évaluez $f$ au milieu de l’intervalle. Si cette valeur est non nulle, gardez la moitié de l’intervalle dont les bornes ont des images de signes opposés.

### Q3

> [!INDICATION]
> Sur la branche décroissante, comparez $f(x)$ à $f(\alpha)$. Puis complétez la partie gauche du tableau avec le résultat de la Q2.

#### Solution

Sur $\left[1\,;\,\frac76\right]$, la fonction est strictement positive. Pour $x\in\left[\frac76\,;\,\alpha\right[$, la décroissance stricte donne $f(x)>f(\alpha)$. Pour $x\in]\alpha\,;\,4]$, elle donne $f(x)<f(\alpha)$. Avec $f(\alpha)=0$, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 1 & & \alpha & & 4 \\ \hline
\text{Signe de }f(x) & & + & 0 & - &
\end{array}
$$

## Exercice B — Partie 2 · Optimisation

L’entrée du modèle est en milliers de litres et la sortie en milliers d’euros. Le lien entre $B'$ et la fonction auxiliaire permettra d’utiliser directement le tableau de signe de la partie 1.

### Q1

> [!INDICATION]
> Convertissez $2\,500$ litres dans l’unité de $x$. Dans quelle unité la formule de $B$ renvoie-t-elle le résultat ?

#### Solution

$2\,500$ litres correspondent à $\frac{2\,500}{1\,000}$ milliers de litres. On doit donc évaluer $B(2{,}5)$.

$$
B(2{,}5)=-15(2{,}5)^2+15(2{,}5)+35(2{,}5)\ln(2{,}5)
$$

$$
B(2{,}5)\approx23{,}925439
$$

Cette valeur est en milliers d’euros. On multiplie par $1\,000$ pour obtenir environ $23\,925{,}439$ euros. **L’arrondi à l’euro près est $23\,925$ euros.**

> [!METHODE]
> Effectuez la conversion dans l’unité demandée avant d’arrondir. Ici, une précision à l’euro correspond à une précision au millième de millier d’euros.

### Q2

> [!INDICATION]
> Appliquez la formule de dérivation d’un produit à $x\ln x$. Regroupez ensuite les termes constants.

#### Solution

Pour $x>0$, la règle du produit donne

$$
(x\ln x)'=\ln x+x\frac1x
$$

$$
(x\ln x)'=\ln x+1
$$

Ainsi, pour tout $x\in[1\,;\,4]$,

$$
B'(x)=-30x+15+35(\ln x+1)
$$

$$
B'(x)=-30x+50+35\ln x
$$

$$
\boxed{B'(x)=f(x)}
$$

### Q3

> [!INDICATION]
> Relisez le tableau de signe de $f$ en le considérant comme un tableau de signe de $B'$.

> [!INDICATION]
> Localisez le maximum de $B$ grâce à ses variations, puis convertissez son abscisse en litres.

#### Solution

**a.** La dérivée $B'$ a le signe de $f$. Elle est strictement positive avant $\alpha$, nulle en $\alpha$, puis strictement négative. **La fonction $B$ est strictement croissante sur $[1\,;\,\alpha]$, puis strictement décroissante sur $[\alpha\,;\,4]$.**

**b.** Cette croissance suivie d’une décroissance assure que $B$ atteint son maximum en $\alpha$. L’abscisse optimale correspond à $1\,000\alpha$ litres. L’encadrement précédent situe ce volume entre $2\,914{,}7$ et $2\,914{,}8$ litres. **La quantité optimale au litre près est $2\,915$ litres.**

## Bilan

- Pour une suite vérifiant $u_{n+1}=a u_n+b$ avec $a\ne 1$, repérez une valeur stable et étudiez l’écart à cette valeur. Une fois la convergence établie, comparez la limite au seuil utile dans le problème.
- En probabilités, identifiez le groupe de référence pour chaque probabilité conditionnelle. Pour « au moins un succès », calculez la probabilité du contraire et vérifiez le sens de l’inégalité à chaque transformation.
- En géométrie de l’espace, passez des coordonnées aux produits scalaires, puis aux équations. Un pied de hauteur se calcule en faisant vérifier l’équation du plan à un point de la droite perpendiculaire.
- Pour l’exercice A, maîtrisez la décomposition d’une solution d’équation différentielle en une solution particulière et une solution de l’équation homogène. Révisez aussi le lien entre dérivées, variations et convexité.
- Pour l’exercice B, justifiez le zéro de la fonction auxiliaire par continuité et stricte monotonie. Utilisez ensuite son signe pour déterminer l’optimum, puis convertissez les unités avant l’arrondi.
