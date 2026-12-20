# DNB Générale — Mathématiques — Amérique du Nord 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d1a97140d6d9e7d583a6d7e4c8a8b80ea42c046#diff-68f18e064ada77ecc237bf1df5fbcf16b25055dafd5c344809e25bd3d674531a) |

## Présentation du sujet

L’épreuve dure 2 h et porte sur 100 points. La calculatrice est autorisée. Les huit exercices abordent le tableur et les pourcentages, la géométrie plane, les probabilités, la programmation, les transformations, les volumes, le calcul littéral et la proportionnalité.

Les repères Q1 à Q24 suivent l’ordre du sujet. Chaque solution reprend le numéro de la question dans son exercice. Les justifications sont demandées sauf à la question 2 a) de l’exercice 3 et dans l’exercice 4.

## Exercice 1 (14 points)

### Q1

#### Solution

**1)** À l’intersection de la ligne « très haut débit » et de la colonne 2016, la cellule D3 indique **5,446 millions d’abonnements**.

### Q2

#### Solution

**2)** La différence entre les totaux de 2016 et de 2015, en millions, vaut

$$
27{,}684-26{,}867=0{,}817
$$

Comme $0{,}817\times 1\,000\,000=817\,000$, il y a bien eu **817 000 abonnements de plus** en 2016.

### Q3

#### Solution

**3)** On peut saisir **`=B2+B3`** en B4 pour additionner les deux catégories. La recopie vers la droite donne `=C2+C3` en C4 puis `=D2+D3` en D4.

### Q4

#### Solution

**4)** Pour 2015, on lit en C3 un effectif de 4,237 millions, soit 4 237 000 abonnements à très haut débit. Les 5,3 % qui utilisaient la fibre optique représentent donc

$$
4\,237\,000\times\frac{5{,}3}{100}=\boxed{224\,561}
$$

## Exercice 2 (14 points)

### Q5

#### Solution

**1)** Construction en vraie grandeur, à la règle et au compas, avec l’équerre pour la parallèle.

1. Tracer $[AD]$ de longueur 7 cm. Tracer deux arcs de cercle, l’un de centre $A$ et de rayon 4,2 cm, l’autre de centre $D$ et de rayon 5,6 cm. Nommer $E$ l’un de leurs points d’intersection.
2. Tracer $[AE]$ et $[DE]$. Sur $[AD]$, placer $F$ à 2,5 cm de $A$. Tracer $[FE]$.
3. Prolonger les côtés sur les demi-droites $[AD)$ et $[AE)$. Le cercle de centre $A$ et de rayon 9 cm coupe la première en $B$ et la seconde en $C$.
4. Tracer par $F$ la parallèle à $(DE)$. Son intersection avec $[AE]$ est **le point $G$**. Conserver le segment $[FG]$.

Voici les positions à reporter sur papier millimétré (valeurs calculées à partir des longueurs), avec $[AC)$ horizontale vers la droite et $B$ en dessous. Les déplacements se lisent en millimètres à partir de $A$.

```text
Point            A   G   E   C   F   D   B
Vers la droite   0  15  42  90  15  42  54
Vers le bas      0   0   0   0  20  56  72
```

### Q6

#### Solution

**2)** Dans le triangle $ADE$, le plus long côté est $[AD]$. Avec les longueurs exprimées en centimètres, on obtient

$$
\begin{aligned}
AD^2 &= 7^2 \\
     &= 49 \\
AE^2+DE^2 &= 4{,}2^2+5{,}6^2 \\
           &= 17{,}64+31{,}36 \\
           &= 49
\end{aligned}
$$

Ainsi $AD^2=AE^2+DE^2$. D’après la réciproque du théorème de Pythagore, **le triangle $ADE$ est rectangle en $E$**.

### Q7

#### Solution

**3)** Dans le triangle $ADE$, on a $F\in[AD]$ et $G\in[AE]$. Les droites $(FG)$ et $(DE)$ sont parallèles.

Le théorème de Thalès donne

$$
\frac{FG}{DE}=\frac{AF}{AD}
$$

On en déduit

$$
\begin{aligned}
FG &= \frac{DE\times AF}{AD} \\
   &= \frac{5{,}6\times 2{,}5}{7} \\
   &= \frac{14}{7}
\end{aligned}
$$

$$
\boxed{FG=2\ \text{cm}}
$$

## Exercice 3 (15 points)

### Q8

#### Solution

**1)** Seul le chiffre des unités détermine la parité. Dans l’urne U, les boules 2 et 6 donnent un nombre pair et les boules 3 et 5 donnent un nombre impair. Chaque boule a la même chance d’être tirée.

**Non, les deux événements sont équiprobables.** Leur probabilité commune vaut $\frac{2}{4}=\frac{1}{2}$.

### Q9

#### Solution

**2 a)** Les nombres premiers possibles sont **13 et 23**.

### Q10

#### Solution

**2 b)** Les trois chiffres des dizaines sont équiprobables et, pour chacun d’eux, les quatre chiffres des unités le sont aussi. On obtient $3\times 4=12$ issues équiprobables.

```text
Dizaines      Unités
          2    3    5    6
    1    12   13   15   16
    2    22   23   25   26
    3    32   33   35   36
```

Seules deux cases, celles de 13 et de 23, donnent un nombre premier. La probabilité cherchée est

$$
\frac{2}{12}=\boxed{\frac{1}{6}}
$$

### Q11

#### Solution

**3)** L’événement **« obtenir 2 comme chiffre des dizaines »** se réalise si l’on tire la boule 2 de l’urne D, quelle que soit l’unité. Une seule des trois boules de D porte ce numéro. La probabilité vaut donc $\frac{1}{3}$.

## Exercice 4 (14 points)

### Q12

#### Solution

**1 a)** Le plus petit carré a un côté de **40 pas**.

### Q13

#### Solution

**1 b)** Le plus grand carré a un côté de **100 pas**.

### Q14

#### Solution

**2)** Dans le script principal, placer `ajouter 2 à la taille du stylo` **à l’intérieur de la boucle `répéter 4 fois`**, juste après `ajouter à côté 20`.

### Q15

#### Solution

**3)** On obtient le **dessin 3**.

## Exercice 5 (6 points)

### Q16

#### Solution

**1)** On complète le triangle $ABC$ par son image dans la **symétrie axiale d’axe $(AB)$**. Les points $A$ et $B$ restent fixes. Le point $C$ a pour image $D$.

La symétrie conserve les longueurs et $AC=BC$, donc les quatre côtés de $ACBD$ ont la même longueur.

### Q17

#### Solution

**2)** Le sommet supérieur $A$ du premier losange devient le sommet supérieur $D$ du suivant. La pointe gauche $C$ vient en $B$. Il s’agit de **la translation qui envoie $A$ sur $D$**.

## Exercice 6 (16 points)

### Q18

#### Solution

**1)** Les bases du prisme sont superposables, donc $BC=FG$, soit 0,15 m. Dans le rectangle $BCDP$, les côtés opposés ont la même longueur. Ainsi $PD=BC$ et $BP=CD$, soit respectivement 0,15 m et 5 m.

Comme $P$ appartient au segment $[AD]$, le dénivelé, en mètres, vaut

$$
\begin{aligned}
AP &= AD-PD \\
   &= 0{,}27-0{,}15 \\
   &= 0{,}12
\end{aligned}
$$

La droite $(BP)$ est perpendiculaire à $(AD)$. Dans le triangle $ABP$ rectangle en $P$, on a

$$
\begin{aligned}
\tan\widehat{ABP} &= \frac{AP}{BP} \\
                  &= \frac{0{,}12}{5} \\
                  &= 0{,}024
\end{aligned}
$$

En mode degrés, la calculatrice donne

$$
\begin{aligned}
\widehat{ABP} &= \arctan(0{,}024) \\
              &\approx 1{,}37^\circ
\end{aligned}
$$

Cet angle est compris entre $1^\circ$ et $1{,}5^\circ$. **Le projet respecte la condition.**

### Q19

#### Solution

**2)** La base $ABCD$ se décompose en un rectangle $BCDP$ et un triangle rectangle $ABP$. Son aire, en mètres carrés, est

$$
\begin{aligned}
\mathcal A_{ABCD} &= BP\times PD+\frac{BP\times AP}{2} \\
                   &= 5\times 0{,}15+\frac{5\times 0{,}12}{2} \\
                   &= 1{,}05
\end{aligned}
$$

Le prisme a pour hauteur $CG$, soit 8 m. Son volume est

$$
\begin{aligned}
V &= \mathcal A_{ABCD}\times CG \\
  &= 1{,}05\times 8 \\
  &= 8{,}4\ \text{m}^3
\end{aligned}
$$

La capacité du camion est de 6 m³. Après un premier chargement complet, il reste 2,4 m³ à livrer. Il faut donc deux allers-retours de 46 km chacun, soit $2\times 2\times 23=92$ km.

- À 95 € le mètre cube, le béton coûte $8{,}4\times 95=798$ €.
- À 5 € le kilomètre, la livraison coûte $92\times 5=460$ €.

Le montant de la facture est donc de **1 258 €**, car $798+460=1\,258$.

## Exercice 7 (15 points)

### Q20

#### Solution

**1)** On développe les deux produits, puis on réduit.

$$
\begin{aligned}
A &= 2x(x-1)-4(x-1) \\
  &= 2x^2-2x-4x+4
\end{aligned}
$$

$$
\boxed{A=2x^2-6x+4}
$$

### Q21

#### Solution

**2)** Pour $x=-5$, le membre de gauche de l’équation vaut

$$
\begin{aligned}
(2x+1)(x-2) &= (2\times(-5)+1)(-5-2) \\
            &= (-9)\times(-7) \\
            &= 63
\end{aligned}
$$

On retrouve le membre de droite. **Le nombre $-5$ est donc une solution.**

### Q22

#### Solution

**3 a)** La fonction $f$ est représentée par **le graphique B**, droite $(d_2)$.

### Q23

#### Solution

**3 b)** La fonction $f$ définie par $f(x)=-3x+1{,}5$ est affine. Son coefficient directeur vaut $-3$, donc sa droite descend de gauche à droite. Seule la droite $(d_2)$ descend.

On vérifie en outre que $f(0)=1{,}5$ et que $f(0{,}5)=-3\times 0{,}5+1{,}5=0$. La droite du graphique B coupe bien l’axe des ordonnées à 1,5 et celui des abscisses à 0,5.

## Exercice 8 (6 points)

### Q24

#### Solution

**Question unique.** Sur les 115,2 Mo, 9,7 Mo sont déjà téléchargés. Il reste donc $115{,}2-9{,}7=105{,}5$ Mo. On divise cette quantité par la vitesse constante de 1,3 Mo/s pour obtenir la durée restante.

$$
\begin{aligned}
t &= \frac{105{,}5}{1{,}3}\ \text{s} \\
  &\approx 81{,}15\ \text{s}
\end{aligned}
$$

Une minute et vingt-cinq secondes correspondent à 85 s. **Non, le téléchargement se terminera dans environ 1 min 21 s**, avant les 85 s annoncées.

## Bilan

- **Exercices 1 à 3.** Les deux catégories réunies gagnent 817 000 abonnements. Le segment $[FG]$ mesure 2 cm. Deux tirages sur douze donnent un nombre premier.
- **Exercices 4 et 5.** Les côtés des carrés vont de 40 à 100 pas. La frise se construit par symétrie d’axe $(AB)$ puis par répétition de la translation qui envoie $A$ sur $D$.
- **Exercice 6.** L’inclinaison de 1,37° environ convient. Le béton et les deux livraisons coûtent 1 258 € au total.
- **Exercices 7 et 8.** La droite du graphique B représente la fonction donnée. Il reste environ 81 s de téléchargement.
