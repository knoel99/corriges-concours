# DNB Générale — Mathématiques — Amérique du Nord 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d1a97140d6d9e7d583a6d7e4c8a8b80ea42c046#diff-335d048dbd12c6f34470d79cd33362d512181f6f2ce6bb401e72a1c31010e95b) |

## Présentation du sujet

L’épreuve dure **2 h** et compte **100 points**. La calculatrice est autorisée. Les repères Q1 à Q24 suivent les huit exercices et conservent les numéros du sujet dans les intitulés.

Les trois premiers exercices portent sur le tableur, la géométrie et les probabilités. Viennent ensuite les dessins avec Scratch et les transformations d’une frise. Après un problème de terrasse qui combine trigonométrie, volume et coût de livraison, le sujet se termine par du calcul littéral, une lecture graphique et un calcul de durée.

Les lectures du tableur et les premiers carrés de Scratch sont accessibles d’emblée. Prévoir environ vingt minutes pour la terrasse et dix minutes de relecture. Justifier les réponses sauf en 2 a) de l’exercice 3 et dans tout l’exercice 4.

## Exercice 1 (14 points)

Le tableur donne les nombres d’abonnements **en millions**. Chaque cellule se repère par sa colonne et sa ligne.

```text
          A             B       C       D
1  Année             2014    2015    2016
2  Haut débit      22,855   22,63  22,238
3  Très haut débit  3,113   4,237   5,446
4  Total           25,968  26,867  27,684
```

### Q1

**1) Lire le nombre d’abonnements à très haut débit en 2016.**

> [!INDICATION]
> Suivre la colonne de l’année jusqu’à la ligne de la catégorie demandée. Vérifier dans quelle unité donner la réponse.

#### Solution

L’année 2016 est en colonne D et le très haut débit en ligne 3. On lit en D3 **5,446 millions d’abonnements**. L’unité du tableau est déjà celle demandée.

### Q2

**2) Vérifier la hausse annoncée de 817 000 abonnements entre 2015 et 2016.**

> [!INDICATION]
> Les deux catégories sont réunies sur une même ligne. Soustraire l’ancien total du nouveau.

> [!INDICATION]
> Pour comparer le résultat au nombre annoncé dans le sujet, convertir les millions en unités.

#### Solution

Les cellules D4 et C4 donnent les totaux de 2016 et de 2015. On calcule leur différence, en millions.

$$
27{,}684-26{,}867=0{,}817
$$

Pour passer des millions aux abonnements, on décale la virgule de six rangs vers la droite.

$$
0{,}817\times 1\,000\,000=817\,000
$$

Il y a donc bien **817 000 abonnements supplémentaires**.

> [!METHODE]
> Pour vérifier, suivre chaque catégorie. Le haut débit perd 392 000 abonnements et le très haut débit en gagne 1 209 000. En retranchant la perte du gain, on retrouve la hausse totale.

### Q3

**3) Trouver la formule à saisir en B4 et à recopier vers la droite.**

> [!INDICATION]
> Repérer les deux nombres qui composent le total de 2014. Utiliser leurs adresses pour que la formule s’adapte à chaque année.

#### Solution

La cellule B4 additionne B2 et B3. On saisit **`=B2+B3`**. On retrouve bien le total de la colonne B puisque $22{,}855+3{,}113=25{,}968$.

À la recopie, les références se décalent d’une colonne à chaque fois. La formule devient `=C2+C3` en C4 puis `=D2+D3` en D4.

> [!PIEGE]
> La formule `=22,855+3,113` donnerait le bon total pour 2014, mais les deux nombres resteraient les mêmes à la recopie.

### Q4

**4) Calculer combien d’abonnements à très haut débit utilisaient la fibre en 2015.**

> [!INDICATION]
> Les 5,3 % concernent-ils toutes les lignes du tableau ? Relire les mots qui suivent le pourcentage pour identifier l’effectif à utiliser.

#### Solution

La cellule C3 donne 4,237 millions d’abonnements, soit 4 237 000. Pour prendre $p\,\%$ d’un effectif, on multiplie cet effectif par $\frac{p}{100}$.

$$
\begin{aligned}
N_{\text{fibre}} &= 4\,237\,000\times\frac{5{,}3}{100} \\
                 &= 4\,237\,000\times 0{,}053 \\
                 &= 224\,561
\end{aligned}
$$

Cela représente **224 561 abonnements**.

## Exercice 2 (14 points)

Le croquis indique l’ordre des points. Les longueurs données permettent de tracer la figure, de prouver qu’un angle est droit et de calculer la longueur manquante.

### Q5

**1) Construire la figure en vraie grandeur.**

> [!INDICATION]
> Commencer par le triangle dont les trois côtés sont connus. Quand la distance à un point est imposée, quel instrument permet de placer tous les points possibles ?

> [!INDICATION]
> Une fois le triangle tracé, distinguer le segment $[AD]$ de la demi-droite $[AD)$. Garder assez de place pour prolonger les deux côtés issus de $A$.

#### Solution

1. Tracer le segment $[AD]$ de longueur **7 cm**.
2. Ouvrir le compas à 4,2 cm et tracer un arc de centre $A$. Avec une ouverture de 5,6 cm, tracer un second arc de centre $D$ qui coupe le premier. Choisir un point d’intersection et le nommer $E$.
3. Tracer $[AE]$ et $[DE]$. Sur $[AD]$, placer $F$ à 2,5 cm de $A$. Tracer $[FE]$.
4. Prolonger les côtés sur les demi-droites $[AD)$ et $[AE)$. Avec une ouverture de 9 cm et le centre $A$, marquer $B$ sur la première et $C$ sur la seconde.
5. À la règle et à l’équerre, tracer par $F$ la parallèle à $(DE)$. Elle coupe $[AE]$ en $G$. Garder le segment $[FG]$.

Sur le premier côté, **l’ordre est A, F, D, B**. Sur le second, **l’ordre est A, G, E, C**. Le segment $[DB]$ doit mesurer 2 cm et $[EC]$ doit mesurer 4,8 cm.

> [!METHODE]
> L’intersection des arcs impose les deux distances voulues sans supposer qu’un angle du triangle est droit.

### Q6

**2) Prouver que le triangle $ADE$ est rectangle en $E$.**

> [!INDICATION]
> Repérer le côté opposé au sommet où l’on veut prouver l’existence d’un angle droit. Comparer son carré à la somme des carrés des deux autres côtés.

#### Solution

**Rappel de cours.** D’après la réciproque du théorème de Pythagore, si le carré du plus long côté est égal à la somme des carrés des deux autres, alors le triangle est rectangle. L’angle droit est opposé au plus long côté.

Ici, $[AD]$ est le plus long côté. Avec les longueurs en centimètres, on calcule les deux quantités.

$$
\begin{aligned}
AD^2 &= 7^2 \\
     &= 49 \\
AE^2+DE^2 &= 4{,}2^2+5{,}6^2 \\
           &= 17{,}64+31{,}36 \\
           &= 49
\end{aligned}
$$

L’égalité $AD^2=AE^2+DE^2$ est vérifiée. D’après cette réciproque, **le triangle $ADE$ est rectangle en $E$**.

### Q7

**3) Calculer la longueur $FG$.**

> [!INDICATION]
> Repérer deux triangles qui ont le sommet $A$ en commun et dont deux côtés sont parallèles.

> [!INDICATION]
> Écrire d’abord le rapport du petit côté au grand côté sur la droite $(AD)$. Conserver cet ordre pour le rapport des longueurs parallèles.

#### Solution

Dans le triangle $ADE$, on a $F\in[AD]$ et $G\in[AE]$. Comme $(FG)$ est parallèle à $(DE)$, le théorème de Thalès donne

$$
\frac{FG}{DE}=\frac{AF}{AD}
$$

Le triangle $AFG$ est une réduction de $ADE$ de rapport $\frac{2{,}5}{7}$. On applique ce rapport à la longueur du côté correspondant.

$$
\begin{aligned}
FG &= DE\times\frac{AF}{AD} \\
   &= 5{,}6\times\frac{2{,}5}{7} \\
   &= \frac{14}{7}
\end{aligned}
$$

$$
\boxed{FG=2\ \text{cm}}
$$

**Contrôle du tracé en vraie grandeur.** Le même rapport appliqué à $AE$ donne $AG=1{,}5$ cm. On vient de prouver que $(DE)$ est perpendiculaire à $(AE)$. Sa parallèle $(FG)$ l’est donc aussi.

Sur papier millimétré, on peut tourner la figure pour que $[AC)$ soit horizontale vers la droite et que $B$ se trouve en dessous. Voici la position de chaque point, en millimètres, en repartant chaque fois de $A$.

```text
Point            A   G   E   C   F   D   B
Vers la droite   0  15  42  90  15  42  54
Vers le bas      0   0   0   0  20  56  72
```

Pour passer de la colonne de $D$ à celle de $B$, on multiplie les deux déplacements par le rapport $AB/AD$, soit neuf septièmes.

## Exercice 3 (15 points)

On tire une boule dans chaque urne. L’urne D fournit le chiffre des dizaines parmi 1, 2 et 3. L’urne U fournit celui des unités parmi 2, 3, 5 et 6. Suivant la question, il suffit parfois de connaître un seul des deux chiffres.

### Q8

**1) A-t-on plus de chances de former un nombre pair qu’un nombre impair ?**

> [!INDICATION]
> Écrire trois nombres en gardant la même unité et en changeant la dizaine. Leur parité change-t-elle ?

#### Solution

Le chiffre des unités suffit pour décider de la parité. Dans l’urne U, les boules 2 et 6 donnent un nombre pair, tandis que les boules 3 et 5 donnent un nombre impair.

Les quatre boules sont équiprobables. Deux sur quatre donnent chaque parité. **Non, on a une chance sur deux dans chaque cas.**

### Q9

**2 a) Indiquer les nombres premiers possibles, sans justification.**

> [!INDICATION]
> Un nombre premier a exactement deux diviseurs positifs, 1 et lui-même. Écarter les nombres à deux chiffres divisibles par 2 ou par 5, puis tester la divisibilité par 3.

#### Solution

Les nombres premiers que l’on peut former sont **13 et 23**.

### Q10

**2 b) Calculer la probabilité de former un nombre premier.**

> [!INDICATION]
> Préparer un tableau avec une ligne par dizaine et une colonne par unité. Combien de cases représentent des tirages possibles ?

> [!INDICATION]
> Les tirages dans les deux urnes sont indépendants. Repérer dans le tableau les cases retenues à la question précédente.

#### Solution

Chaque dizaine a la même probabilité de sortir. Pour chacune, les quatre unités sont équiprobables. Les $3\times 4$ cases du tableau ont donc la même probabilité.

```text
Dizaines      Unités
          2    3    5    6
    1    12   13   15   16
    2    22   23   25   26
    3    32   33   35   36
```

Les nombres qui se terminent par 2 ou 6 sont pairs. Ceux qui finissent par 5 sont des multiples de 5. Dans la colonne restante, 33 est divisible par 3. Il reste 13 et 23.

**Rappel de cours.** Lorsque toutes les issues ont la même probabilité, on divise le nombre d’issues favorables par le nombre total d’issues. Ici, deux cases sur douze conviennent.

$$
\frac{2}{12}=\boxed{\frac{1}{6}}
$$

### Q11

**3) Proposer un événement de probabilité $\frac{1}{3}$.**

> [!INDICATION]
> Chercher comment partager le tableau en trois groupes de même taille. Donner une propriété commune aux nombres d’un de ces groupes.

#### Solution

On peut choisir l’événement **« le chiffre des dizaines est 2 »**. Il correspond à la deuxième ligne du tableau, donc aux quatre nombres 22, 23, 25 et 26. Sa probabilité est

$$
\frac{4}{12}=\boxed{\frac{1}{3}}
$$

On le vérifie directement dans l’urne D. Une boule sur les trois porte le numéro 2, et l’unité tirée peut être quelconque.

## Exercice 4 (14 points)

Le bloc `carré` dessine un carré puis relève le stylo. Le script principal fixe la longueur du côté et la position du prochain tracé. Les réponses seules suffisent sur la copie.

### Q12

**1 a) Trouver le côté du plus petit carré.**

> [!INDICATION]
> Lire la valeur de la variable `côté` juste avant le premier appel au bloc `carré`. Dans quel sens cette valeur évolue-t-elle ?

#### Solution

Le script initialise `côté` à 40 et trace le premier carré avant toute augmentation. Les autres seront plus grands. Le plus petit côté mesure **40 pas**.

### Q13

**1 b) Trouver le côté du plus grand carré.**

> [!INDICATION]
> Relever à chaque tour la valeur utilisée au moment du tracé et celle obtenue à la fin du tour. Laquelle des deux faut-il retenir ?

#### Solution

Le script exécute quatre fois la boucle. À chaque tour, il trace un carré, avance de la longueur de son côté, puis augmente cette longueur de 20 pas.

```text
Tour de boucle      1    2    3    4
Côté tracé (pas)   40   60   80  100
Après l’ajout      60   80  100  120
```

Le dernier carré est le plus grand. Son côté mesure **100 pas**.

> [!PIEGE]
> La variable vaut 120 à la sortie de la boucle. Il faudrait un cinquième appel au bloc `carré` pour que cette longueur soit dessinée.

### Q14

**2) Placer l’instruction qui augmente l’épaisseur du trait.**

> [!INDICATION]
> Le premier carré doit garder le trait initial. Repérer le moment où le stylo ne trace rien entre deux carrés.

#### Solution

On place `ajouter 2 à la taille du stylo` **dans la boucle `répéter 4 fois`, juste après `ajouter à côté 20`**. La taille du stylo vaut alors 1 pour le premier carré, puis 3, 5 et 7 pour les suivants.

Toute position entre la fin du bloc `carré` et la fin du tour de boucle convient, puisque le stylo est relevé pendant le déplacement.

### Q15

**3) Choisir le dessin obtenu avec le déplacement modifié.**

> [!INDICATION]
> Après le bloc `carré`, le stylo écrit-il encore ? Repérer aussi la direction des 30 pas supplémentaires.

#### Solution

Le lutin revient au coin inférieur gauche du carré, orienté vers la droite. En avançant de `côté + 30`, il rejoint d’abord le coin inférieur droit, puis parcourt encore 30 pas. Le stylo est relevé pendant tout ce trajet.

Les bases des carrés restent à la même hauteur et les espaces de 30 pas restent blancs. C’est le **dessin 3**. Sur le dessin 1, les bases sont décalées en hauteur. Sur le dessin 2, un trait relie les carrés.

## Exercice 5 (6 points)

Pour compléter le motif, on cherche les points qui restent fixes. Pour reproduire le losange, on suit le déplacement d’un même sommet d’un motif au suivant.

### Q16

**1) Passer du triangle $ABC$ au losange $ACBD$.**

> [!INDICATION]
> Imaginer que l’on plie le losange pour superposer les deux triangles. Sur quelle droite se fait le pli ?

#### Solution

On conserve le triangle initial et on trace son image par **la symétrie axiale d’axe $(AB)$**. Les points $A$ et $B$ restent sur place. Le point $C$ a pour image $D$.

La symétrie conserve les longueurs. Ainsi $AD=AC$ et $BD=BC$. Comme le triangle est isocèle en $C$, ses deux côtés issus de ce sommet sont égaux. Les quatre côtés du quadrilatère ont donc la même longueur.

### Q17

**2) Préciser la translation qui produit la frise.**

> [!INDICATION]
> Sur les deux premiers losanges, repérer le haut de chaque segment vertical. Vérifier le déplacement obtenu en suivant aussi la pointe gauche.

#### Solution

Le haut du premier segment vertical est $A$, celui du suivant est $D$. Gaspard répète donc **la translation qui transforme $A$ en $D$**. Elle envoie aussi la pointe gauche $C$ sur $B$.

> [!METHODE]
> Un point et son image suffisent pour préciser la direction, le sens et la longueur d’une translation. Dire seulement « vers la droite et vers le bas » laisse la distance inconnue.

## Exercice 6 (16 points)

Dans la vue de côté de la terrasse, le segment $[BP]$ donne l’horizontale pour mesurer la pente. Il partage aussi la base $ABCD$ en deux figures simples.

### Q18

**1) L’angle $\widehat{ABP}$ est-il compris entre 1° et 1,5° ?**

> [!INDICATION]
> Sur la face $ABCD$, chercher de combien le bord situé contre la maison dépasse le bord extérieur. Pour cela, reporter sur cette face la mesure indiquée sur $[FG]$.

> [!INDICATION]
> Dans le triangle $ABP$, identifier le côté opposé à l’angle en $B$ et le côté adjacent à cet angle. Quel rapport trigonométrique utilise ces deux longueurs ?

#### Solution

Les arêtes $[BC]$ et $[FG]$ se correspondent sur les deux bases du prisme. Elles mesurent donc toutes les deux 0,15 m. Les côtés opposés du rectangle $BCDP$ ont la même longueur. Ainsi $PD$ mesure 0,15 m et $BP$ mesure 5 m.

Le point $P$ est sur le segment $[AD]$. Le dénivelé, en mètres, vaut

$$
\begin{aligned}
AP &= AD-PD \\
   &= 0{,}27-0{,}15 \\
   &= 0{,}12
\end{aligned}
$$

**Rappel de cours.** Dans un triangle rectangle, la tangente d’un angle aigu est le quotient de la longueur du côté opposé par celle du côté adjacent à l’angle, hors hypoténuse.

L’angle droit du rectangle en $P$ donne aussi l’angle droit du triangle $ABP$. Pour l’angle en $B$, le côté opposé est $[AP]$ et le côté adjacent est $[BP]$.

$$
\begin{aligned}
\tan\widehat{ABP} &= \frac{AP}{BP} \\
                  &= \frac{0{,}12}{5} \\
                  &= 0{,}024
\end{aligned}
$$

En mode degrés, la touche de tangente inverse donne

$$
\begin{aligned}
\widehat{ABP} &= \arctan(0{,}024) \\
              &\approx 1{,}37^\circ
\end{aligned}
$$

La mesure se situe entre $1^\circ$ et $1{,}5^\circ$. **Oui, la pente respecte la condition.**

> [!PIEGE]
> Le rapport $0{,}024$ correspond à une pente de 2,4 %. Pour obtenir une mesure en degrés, il faut encore calculer l’angle.

### Q19

**2) Déterminer le montant de la facture de béton, livraison comprise.**

> [!INDICATION]
> Décomposer la base du prisme le long de $[BP]$. Additionner les aires, puis chercher la distance qui sépare les deux bases du prisme.

> [!INDICATION]
> Distinguer ce qui dépend de la quantité de béton livrée et ce qui dépend de la distance parcourue. Combien de chargements sont nécessaires ? Quels trajets sont facturés ?

#### Solution

**Aire de la base.** Le rectangle a pour dimensions 5 m et 0,15 m. Le triangle rectangle a la même base de 5 m et une hauteur de 0,12 m. En mètres carrés, on obtient

$$
\begin{aligned}
\mathcal A_{BCDP} &= 5\times 0{,}15 \\
                   &= 0{,}75 \\
\mathcal A_{ABP} &= \frac{5\times 0{,}12}{2} \\
                 &= 0{,}30 \\
\mathcal A_{ABCD} &= 0{,}75+0{,}30 \\
                   &= 1{,}05
\end{aligned}
$$

**Volume à livrer.** La hauteur du prisme est la longueur $CG$, soit 8 m. En multipliant l’aire de la base par cette longueur, on trouve

$$
\begin{aligned}
V &= \mathcal A_{ABCD}\times CG \\
  &= 1{,}05\times 8 \\
  &= 8{,}4\ \text{m}^3
\end{aligned}
$$

**Distance facturée.** Le camion transporte au maximum 6 m³. Après un premier chargement complet, il reste 2,4 m³. Il faut donc **deux livraisons**. Chaque aller-retour fait $2\times 23=46$ km. Le camion parcourt au total $2\times 46=92$ km.

**Calcul de la facture.** On applique à chaque quantité son tarif.

- Le béton coûte 95 € par mètre cube, soit $8{,}4\times 95=798$ €.
- La livraison coûte 5 € par kilomètre, soit $92\times 5=460$ €.

On additionne les deux postes, soit $798+460$. **La facture s’élève à 1 258 €.**

> [!PIEGE]
> Au deuxième voyage, le camion est partiellement chargé. On paie uniquement le volume de béton qu’il transporte, mais le trajet aller-retour est facturé en entier.

## Exercice 7 (15 points)

Les trois questions sont indépendantes. On peut tester la solution de l’équation même si le développement précédent pose problème.

### Q20

**1) Développer et réduire $A=2x(x-1)-4(x-1)$.**

> [!INDICATION]
> Distribuer chaque facteur sur les deux termes de sa parenthèse. Quel signe faut-il conserver avec le facteur 4 ?

#### Solution

La distributivité donne $2x(x-1)=2x^2-2x$. Dans le second produit, le terme constant est positif car $(-4)\times(-1)=4$.

$$
\begin{aligned}
A &= 2x(x-1)-4(x-1) \\
  &= 2x^2-2x-4x+4
\end{aligned}
$$

Les termes en $x$ se regroupent, d’où

$$
\boxed{A=2x^2-6x+4}
$$

> [!METHODE]
> Pour contrôler le signe du terme constant, essayer $x=0$ dans l’expression initiale. Tous les termes contenant $x$ disparaissent dans la forme développée.

### Q21

**2) Vérifier que $-5$ est solution de l’équation $(2x+1)(x-2)=63$.**

> [!INDICATION]
> Remplacer chaque $x$ par le nombre proposé entre parenthèses. Calculer les deux facteurs séparément avant de les multiplier.

#### Solution

Pour $x=-5$, le premier facteur vaut $2\times(-5)+1=-9$. Le second vaut $-5-2=-7$. Le produit de ces deux nombres négatifs est positif.

$$
(-9)\times(-7)=63
$$

On retrouve exactement le membre de droite de l’équation. **Le nombre $-5$ est bien une solution.**

### Q22

**3 a) Choisir le graphique de $f$ définie par $f(x)=-3x+1{,}5$.**

> [!INDICATION]
> Quand on avance d’une unité vers la droite, de combien l’image varie-t-elle ? Observer le sens de variation de chaque droite.

#### Solution

Il s’agit du **graphique B**, qui porte la droite $(d_2)$.

### Q23

**3 b) Justifier le choix du graphique.**

> [!INDICATION]
> Calculer l’image de zéro et repérer le point correspondant sur l’axe vertical. Contrôler la valeur d’une graduation avant de lire l’ordonnée.

#### Solution

**Rappel de cours.** La représentation d’une fonction affine $x\mapsto ax+b$ est une droite. Quand $x$ augmente de 1, l’ordonnée varie de $a$. La droite coupe l’axe des ordonnées à la hauteur $b$.

Ici, le coefficient directeur vaut $-3$. La droite descend donc de trois unités quand on avance d’une unité vers la droite. Le graphique A présente une droite qui monte.

On vérifie deux points sur le graphique B, où un petit carreau correspond à une demi-unité.

$$
\begin{aligned}
f(0) &= 1{,}5 \\
f(0{,}5) &= -3\times 0{,}5+1{,}5 \\
         &= 0
\end{aligned}
$$

La droite $(d_2)$ coupe bien l’axe vertical à 1,5 et l’axe horizontal à 0,5. **Ces deux points confirment le choix du graphique B.**

## Exercice 8 (6 points)

La fenêtre affiche 9,7 Mo téléchargés sur un total de 115,2 Mo, à une vitesse de 1,3 Mo/s. À vitesse constante, la quantité transférée est proportionnelle à la durée.

### Q24

**Le téléchargement prendra-t-il encore plus de 1 min 25 s ?**

> [!INDICATION]
> Que mesure la partie déjà remplie de la barre de progression ? Calculer la quantité de données qui reste à transférer.

> [!INDICATION]
> La vitesse est donnée en mégaoctets par seconde. Convertir la durée proposée en secondes pour comparer les deux durées dans la même unité.

#### Solution

Il reste à télécharger, en mégaoctets,

$$
115{,}2-9{,}7=105{,}5
$$

Chaque seconde, 1,3 Mo sont transférés. On divise la quantité restante par la vitesse pour obtenir la durée en secondes.

$$
\begin{aligned}
t &= \frac{105{,}5}{1{,}3} \\
  &\approx 81{,}15
\end{aligned}
$$

La durée proposée représente $60+25=85$ secondes. **Non, il reste environ 81 s, soit 1 min 21 s.**

> [!METHODE]
> On peut comparer des quantités de données sans arrondir le temps. En 85 s, la connexion permet de transférer $85\times 1{,}3=110{,}5$ Mo. Cette capacité dépasse les 105,5 Mo restants.

## Bilan

- **Choisir la bonne quantité.** Le pourcentage de fibre s’applique aux abonnements à très haut débit de 2015. Le temps d’attente dépend des données qui restent à télécharger.
- **Nommer la propriété utilisée.** La réciproque de Pythagore établit un angle droit. Les parallèles permettent ensuite de calculer une longueur avec le théorème de Thalès.
- **Organiser les possibilités.** Un tableau à double entrée permet de compter les tirages équiprobables. Un tableau des tours de boucle permet de distinguer les carrés tracés des valeurs stockées.
- **Vérifier les unités.** Sur la terrasse, l’aire se mesure en m² et le volume en m³. Les deux postes de la facture se calculent séparément, en multipliant chacun par le tarif correspondant.
