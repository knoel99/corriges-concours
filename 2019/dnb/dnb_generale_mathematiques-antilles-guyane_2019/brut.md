# DNB Générale — Mathématiques — Antilles-Guyane 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/891944a22b77e04d58632ebbf8644a3e72bbacd0#diff-4e2a3b3624ad2d7c61dcbda043236b0bbb1c4aec886b8db937e12c4c2069e03c) |

## Présentation du sujet

L’épreuve dure 2 h et totalise 100 points. La calculatrice est autorisée. Les six exercices indépendants portent sur la divisibilité, la géométrie plane, les volumes et les statistiques, la programmation et les probabilités, les transformations du plan et le calcul littéral.

## Exercice 1 (10 points)

### Q1

#### Solution

Les nombres 2, 3, 5 et 23 sont premiers. Les décompositions sont

$$\boxed{69=3\times23}$$

$$\boxed{1\,150=2\times5^2\times23}$$

$$\boxed{4\,140=2^2\times3^2\times5\times23}$$

### Q2

#### Solution

Le nombre de marins doit diviser chacune des trois quantités. Le seul facteur premier commun aux trois décompositions est 23, à la puissance 1 dans chacune. Les seuls diviseurs communs sont donc 1 et 23. Puisque le trésor est partagé entre plusieurs marins, **il y a 23 marins**. Chacun reçoit 3 diamants, 50 perles et 180 pièces d’or.

## Exercice 2 (19 points)

### Q1

#### Solution

Dans le triangle $ADM$ rectangle en $A$, la tangente de l’angle en $D$ donne

$$\tan(\widehat{ADM})=\frac{AM}{AD}$$

$$AM=2\tan(60^\circ)\,\mathrm{m}$$

$$\boxed{AM\approx3{,}46\,\mathrm{m}}$$

### Q2

#### Solution

Sur la figure 2, la partie quadrillée est le rectangle $MBCN$, qui a la même hauteur que la plaque. La proportion $p$ cherchée est donc le rapport de leurs largeurs. Comme $M$ appartient à $[AB]$, on obtient

$$MB=AB-AM$$

$$p=\frac{MB\times AD}{AB\times AD}$$

$$p=\frac{4-2\tan(60^\circ)}{4}$$

$$\boxed{p\approx0{,}13}$$

Environ **13 % de la plaque** ne sont pas utilisés.

### Q3

#### Solution

Le triangle $AMD$ est rectangle en $A$. Son angle en $D$ vaut 60°.

Sur la figure 2, $P$ appartient à $[DM]$. La droite $(PN)$ est perpendiculaire à $(DM)$, donc les deux autres triangles sont rectangles en $P$.

Les angles droits en A et en M montrent que $(AD)$ et $(MN)$ sont perpendiculaires à $(AM)$. Ces droites sont donc parallèles.

Les angles $\widehat{ADM}$ et $\widehat{PMN}$ sont alternes-internes et de même mesure.

Le triangle $PNM$ a ainsi un angle de 60° en $M$. Au sommet $D$ du rectangle, l’angle $\widehat{PDN}$ complète $\widehat{ADM}$ à 90°.

$$\widehat{PDN}=90^\circ-60^\circ$$

Chacun des trois triangles a donc des angles de $30^\circ$, $60^\circ$ et $90^\circ$. **Les trois triangles sont semblables.**

### Q4

#### Solution

Le coefficient $k$ est le rapport de l’hypoténuse du triangle d’arrivée $AMD$ à celle du triangle de départ $PDN$.

$$k=\frac{DM}{DN}$$

Dans le triangle $AMD$ rectangle en $A$, on utilise le cosinus de l’angle en $D$.

$$DM=\frac{AD}{\cos(\widehat{ADM})}$$

$$DM=\frac{2}{\cos(60^\circ)}\,\mathrm{m}$$

$$DM=4\,\mathrm{m}$$

Le quadrilatère $AMND$ est un rectangle, donc $DN=AM$. On conserve la valeur exacte trouvée en Q1.

$$k=\frac{4}{2\tan(60^\circ)}$$

$$\boxed{k\approx1{,}15}$$

**Oui**, le coefficient est inférieur à $1{,}5$.

## Exercice 3 (17 points)

### Q1a

#### Solution

Le rayon $r$ de la base du cylindre est la moitié de son diamètre, soit $0{,}75\,\mathrm{cm}$. Sa hauteur $h$ est de $4{,}2\,\mathrm{cm}$. Le sable en remplit les deux tiers.

$$V_{\text{sable}}=\frac{2}{3}\pi r^2h$$

$$V_{\text{sable}}=\frac{2}{3}\pi\times0{,}75^2\times4{,}2\,\mathrm{cm}^3$$

$$\boxed{V_{\text{sable}}\approx4{,}95\,\mathrm{cm}^3}$$

### Q1b

#### Solution

Le temps $t$ est le quotient du volume de sable par le débit $d$.

$$t=\frac{V_{\text{sable}}}{d}$$

$$t\approx\frac{4{,}95}{1{,}98}\,\mathrm{min}$$

$$t\approx2{,}50\,\mathrm{min}$$

Une demi-minute vaut 30 s. Le sable met donc environ **2 min 30 s** à s’écouler.

### Q2a

#### Solution

On additionne les effectifs.

$$N=1+1+2+6+3+7+6+3+1+2+3+2+3$$

$$\boxed{N=40}$$

### Q2b

#### Solution

L’étendue est la différence entre le temps maximal, 2 min 38 s, et le temps minimal, 2 min 22 s. Elle vaut **16 s**, une durée inférieure à 20 s.

Dans la série ordonnée de 40 mesures, la médiane est la moyenne des valeurs de rangs 20 et 21. Il y a 13 mesures jusqu’à 2 min 28 s, puis 7 mesures à 2 min 29 s. Les valeurs centrales sont donc 2 min 29 s et 2 min 30 s.

$$m=\frac{149+150}{2}\,\mathrm{s}$$

La médiane est **2 min 29,5 s**, entre 2 min 29 s et 2 min 31 s.

Chaque temps comporte 2 min. On calcule la somme pondérée des nombres de secondes supplémentaires, pour chacune des deux parties du tableau.

$$S_1=22+24+2\times26+6\times27+3\times28+7\times29+6\times30$$

$$S_2=3\times31+32+2\times33+3\times34+2\times35+3\times38$$

$$\overline t=120\,\mathrm{s}+\frac{S_1+S_2}{40}\,\mathrm{s}$$

$$\overline t=150{,}1\,\mathrm{s}$$

La moyenne est **2 min 30,1 s**, entre 2 min 28 s et 2 min 32 s. Les trois conditions sont remplies. **Le sablier sera mis en vente.**

## Exercice 4 (19 points)

### Q1

#### Solution

Le stylo est en position d’écriture au départ. Après s’être orienté vers la droite, il tourne à gauche et avance vers le haut. À chaque sommet, il tourne de $90^\circ$ à droite. Entre deux quarts de tour de la boucle, il parcourt deux fois 5 pixels. Il trace ainsi un carré de 10 pixels de côté et revient à son point de départ, au milieu du côté gauche.

À l’échelle demandée, les 10 pixels correspondent à **5 cm**. Le stylo se relève, se réoriente vers la droite, avance de 10 pixels et se retrouve au milieu du côté droit. Tracer le carré de 5 cm de côté et marquer les deux milieux indiqués.

```text
       +-----------+
       |           |
Départ *           * Arrivée
       |           |
       +-----------+
```

### Q2

#### Solution

Le script 1 trace 23 fois de suite un carré suivi d’un tiret. Le dessin B présente cette alternance. Le dessin A comporte des carrés consécutifs, ce que permet le choix aléatoire du script 2.

**Script 1 → dessin B. Script 2 → dessin A.**

### Q3a

#### Solution

Le tirage donne 1 ou 2 avec la même probabilité. Le bloc Carré est exécuté lorsque le tirage donne 1.

$$\boxed{P(\text{premier élément carré})=\frac12}$$

### Q3b

#### Solution

Le choix du deuxième élément est indépendant du premier. Il faut obtenir 1 à chacun des deux tirages.

$$P(\text{deux premiers éléments carrés})=\frac12\times\frac12$$

$$\boxed{P(\text{deux premiers éléments carrés})=\frac14}$$

### Q4

#### Solution

Insérer le choix de la couleur **dans la boucle « répéter 46 fois », avant le test de la ligne 7 qui choisit la forme**.

```text
si <(nombre aléatoire entre 1 et 2) = 1> alors
    mettre la couleur du stylo à noir
sinon
    mettre la couleur du stylo à rouge
fin
```

Ce nouveau tirage donne une chance sur deux à chaque couleur, à chaque passage dans la boucle.

## Exercice 5 (18 points)

### Q1a

#### Solution

Le rectangle **③** est l’image du rectangle **④** par la translation qui transforme $C$ en $E$.

### Q1b

#### Solution

Le rectangle ③ est l’image du rectangle **①** par la rotation de centre $F$ et d’angle $90^\circ$ dans le sens des aiguilles d’une montre.

### Q1c

#### Solution

Le rectangle $ABCD$ est l’image du rectangle **④** par l’homothétie de centre **$C$** et de rapport 3.

### Q2

#### Solution

L’homothétie de rapport $k=3$ multiplie les aires par $k^2$. Les quatre petits rectangles étant identiques, ils ont la même aire $A_{\text{petit}}$.

$$A_{\text{petit}}=\frac{A_{ABCD}}{k^2}$$

$$A_{\text{petit}}=\frac{1{,}215}{3^2}\,\mathrm{m}^2$$

$$\boxed{A_{\text{petit}}=0{,}135\,\mathrm{m}^2}$$

### Q3

#### Solution

Soit $u$ la mesure en mètres d’une part du ratio. La longueur mesure $3u$ et la largeur $2u$.

$$6u^2=1{,}215$$

$$u^2=0{,}2025$$

Comme $u$ est positif, on obtient $u=0{,}45$. La longueur est **1,35 m** et la largeur **0,90 m**.

## Exercice 6 (17 points)

### Q1

#### Solution

Le programme 1 multiplie 5 par 3 puis ajoute 1.

$$A(5)=3\times5+1$$

$$\boxed{A(5)=16}$$

Le programme 2 multiplie les résultats des deux opérations effectuées à partir de 5.

$$B(5)=(5-1)(5+2)$$

$$\boxed{B(5)=28}$$

### Q2a

#### Solution

Le programme 1 multiplie $x$ par 3 puis ajoute 1.

$$\boxed{A(x)=3x+1}$$

### Q2b

#### Solution

Pour obtenir 0, on résout l’équation

$$3x+1=0$$

$$3x=-1$$

Le nombre à choisir est

$$\boxed{x=-\frac13}$$

### Q3

#### Solution

Par double distributivité,

$$B(x)=x^2+2x-x-2$$

$$\boxed{B(x)=x^2+x-2}$$

### Q4a

#### Solution

On calcule la différence des deux résultats.

$$B(x)-A(x)=x^2+x-2-(3x+1)$$

$$B(x)-A(x)=x^2-2x-3$$

On développe ensuite le produit proposé.

$$(x+1)(x-3)=x^2-3x+x-3$$

$$(x+1)(x-3)=x^2-2x-3$$

Les deux expressions sont égales.

$$\boxed{B(x)-A(x)=(x+1)(x-3)}$$

### Q4b

#### Solution

Les résultats sont égaux lorsque leur différence est nulle. D’après Q4a, on résout

$$(x+1)(x-3)=0$$

Un produit est nul si et seulement si au moins l’un de ses facteurs est nul. L’équation $x+1=0$ donne $x=-1$. L’équation $x-3=0$ donne $x=3$.

**Les nombres à choisir sont $-1$ et $3$.**

## Bilan

Le partage se ramène à des diviseurs communs, l’agrandissement à un quotient de longueurs homologues et l’égalité des deux programmes à un produit nul. Les contrôles du sablier demandent de distinguer l’étendue, la médiane et la moyenne pondérée.
