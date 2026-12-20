# DNB Générale — Mathématiques (septembre) — Amérique du Nord 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1f02f55a5d4010a4875bdf1112de7d514dad923e#diff-3290f30c3bf61ff3e1bf02064fee173874d44e1fcf69ff5f0f3491098d7c3bfd) |

## Présentation du sujet

L’épreuve 20GENMATAN1 dure **deux heures**, compte **100 points** et autorise la calculatrice dans les conditions précisées sur le sujet. Les cinq exercices indépendants portent, dans l’ordre, sur la géométrie du triangle, les techniques de calcul en QCM, les transformations et le pavage, les statistiques et le tableur, puis les probabilités et Scratch.

Les premières questions du QCM, du pavage et des statistiques peuvent être traitées rapidement. Gardez du temps pour tracer la figure de l’exercice 1 et relire la structure de la boucle Scratch. Si une question bloque, laissez une trace de la recherche et avancez sur un autre exercice.

## Exercice 1 (20 points)

La réciproque de Pythagore permet d’établir l’angle droit, puis la trigonométrie donne la mesure d’un angle aigu. Pour calculer $CL$, on exploite les alignements et le parallélisme.

### Q1

> [!INDICATION]
> Tracez un côté, puis utilisez le compas pour reporter les deux autres distances.

> [!INDICATION]
> Une fois K placé entre C et B, utilisez le parallélisme et l’alignement de C, L et A.

#### Solution

1. À la règle graduée, tracer $[CB]$ de longueur 9,6 cm, avec $C$ à gauche de $B$.
2. Au compas, tracer un arc de centre C de rayon 10,4 cm et un arc de centre B de rayon 4 cm. Placer A à leur intersection au-dessus de $[CB]$, puis tracer $[CA]$ et $[BA]$.
3. Sur le segment $[CB]$, marquer $K$ à 3 cm de $C$ à l’aide de la règle graduée ou du compas.
4. Avec la règle et l’équerre, tracer **la parallèle à $(AB)$ qui passe par $K$**. Marquer $L$ au point où cette droite rencontre $[CA]$. Conserver les arcs de compas et les traits de construction.

### Q2

> [!INDICATION]
> Repérez le plus grand côté du triangle. Comparez le carré de sa longueur à la somme des carrés des deux autres longueurs.

#### Solution

Le plus grand côté est $[AC]$. Pour les longueurs en centimètres, on calcule

$$
AB^2+BC^2=4^2+9{,}6^2
$$

La somme de 16 et 92,16 vaut 108,16. De son côté, le carré de la plus grande longueur donne

$$
10{,}4^2=108{,}16
$$

On a donc $AB^2+BC^2=AC^2$. D’après la réciproque du théorème de Pythagore, **le triangle $ABC$ est rectangle en $B$**, le sommet opposé au côté $[AC]$.

> [!METHODE]
> Quand les longueurs sont données et que l’angle droit est à prouver, on utilise la réciproque du théorème. Le théorème direct sert à calculer une longueur lorsque l’angle droit est déjà établi.

### Q3

> [!INDICATION]
> Repérez les deux triangles qui ont le sommet $C$ en commun et dont les côtés opposés à $C$ sont parallèles.

> [!INDICATION]
> Dans les rapports de Thalès, mettez au numérateur les longueurs du petit triangle et au dénominateur les longueurs correspondantes du grand triangle.

#### Solution

Les points C, L et A sont alignés dans cet ordre, tout comme C, K et B. Puisque $(KL)$ est parallèle à $(AB)$, le théorème de Thalès appliqué aux triangles $CLK$ et $CAB$ donne

$$
\frac{CL}{CA}=\frac{CK}{CB}
$$

On multiplie les deux membres par $CA$ pour isoler $CL$.

$$
CL=CA\times\frac{CK}{CB}
$$

$$
CL=10{,}4\times\frac{3}{9{,}6}\ \mathrm{cm}
$$

$$
\boxed{CL=3{,}25\ \mathrm{cm}}
$$

> [!METHODE]
> Ici, $CK$ est plus court que $CB$. Le rapport $\frac{CK}{CB}$ est inférieur à 1, donc on doit aussi trouver une longueur $CL$ plus courte que $CA$.

### Q4

> [!INDICATION]
> Placez-vous au sommet $A$. Quelle fonction trigonométrique relie le côté adjacent à l’angle et l’hypoténuse ?

#### Solution

Le triangle $ABC$ est rectangle en $B$. Pour l’angle $\widehat{CAB}$, le côté adjacent est $[AB]$ et l’hypoténuse est $[AC]$. Le cosinus donne

$$
\cos(\widehat{CAB})=\frac{AB}{AC}
$$

En mode degrés, le cosinus inverse donne $\arccos\!\left(\frac{4}{10{,}4}\right)\approx 67{,}38^\circ$. **Au degré près, l’angle mesure 67°.**

> [!PIEGE]
> Saisissez le quotient complet dans le cosinus inverse et arrondissez l’angle à la fin du calcul.

## Exercice 2 (15 points)

Justifiez chaque choix du QCM par le calcul ou par la définition utilisée.

### Q1

> [!INDICATION]
> Écrivez la formule du volume d’un cube d’arête $a$, puis remplacez $a$ par la nouvelle longueur.

#### Solution

Le volume du cube d’arête $a$ vaut $a^3$. Après agrandissement, le volume vaut

$$
(3a)^3=3^3a^3
$$

**Réponse D. Le volume est multiplié par 27**, la valeur de $3^3$.

> [!METHODE]
> Si toutes les longueurs d’un solide sont multipliées par $k$, les aires sont multipliées par $k^2$ et les volumes par $k^3$.

### Q2

> [!INDICATION]
> Remplacez chaque $x$ par le nombre proposé entre parenthèses. Calculez séparément le carré et le produit par 3.

#### Solution

On évalue $x^2+3x+4$ pour $x=-4$. Le carré $(-4)^2$ vaut 16 et $3\times(-4)$ vaut $-12$. On obtient

$$
16-12+4=8
$$

**La bonne réponse est A, soit 8.**

> [!PIEGE]
> Dans $(-4)^2$, le carré porte sur le nombre négatif entier. Les parenthèses dans la substitution permettent de conserver ce sens.

### Q3

> [!INDICATION]
> Cherchez un multiple commun de 3 et de 4. Transformez les deux fractions pour obtenir ce même dénominateur avant de les additionner.

#### Solution

Pour obtenir le dénominateur commun 12, on multiplie les deux termes de $\frac{1}{3}$ par 4 et ceux de $\frac{1}{4}$ par 3. On additionne alors les numérateurs.

$$
\frac{1}{3}+\frac{1}{4}=\frac{4+3}{12}
$$

**La bonne réponse est C, soit $\frac{7}{12}$.** La valeur 0,583 de la proposition B est un arrondi au millième.

### Q4

> [!INDICATION]
> Cherchez un coefficient au moins égal à 1 et strictement inférieur à 10. Déterminez ensuite la puissance de 10 qui redonne le nombre de départ.

#### Solution

Pour retrouver l’entier à partir de 1,5, on déplace la virgule de neuf rangs vers la droite.

$$
1\,500\,000\,000=1{,}5\times 10^9
$$

Le coefficient 1,5 appartient à l’intervalle $[1\,;\,10[$. **Réponse D.** La proposition B redonne aussi le nombre de départ, avec un coefficient de 15 qui dépasse la borne.

### Q5

> [!INDICATION]
> Reconnaissez un produit d’une différence par une somme des mêmes termes, ou développez puis simplifiez les termes en $x$.

#### Solution

La double distributivité donne

$$
(x-2)(x+2)=x^2+2x-2x-4
$$

Les termes $2x$ et $-2x$ s’annulent. **La bonne réponse est A, soit $x^2-4$.**

> [!METHODE]
> Le même calcul donne l’identité $(a-b)(a+b)=a^2-b^2$. On peut l’appliquer en reconnaissant les deux facteurs, avec $a=x$ et $b=2$.

## Exercice 3 (18 points)

Une symétrie centrale est un demi-tour autour de son centre. Une rotation se décrit par son centre, son angle et son sens. Une translation applique le même déplacement à tous les points.

### Q1

> [!INDICATION]
> Pour a), cherchez l’image du sommet du carré qui appartient au polygone 1.

> [!INDICATION]
> Pour b), identifiez le sens et l’angle de la rotation de 1 vers 2, puis appliquez-la au polygone 4.

#### Solution

**a)** Le demi-tour de centre $O$ envoie le sommet $A$ sur $C$ et le polygone 1 sur **le polygone 3**.

**b)** La rotation qui envoie le polygone 1 sur le polygone 2 est un quart de tour dans le sens des aiguilles d’une montre autour de $O$. Elle envoie $D$ sur $A$, donc le polygone 4 sur **le polygone 1**.

### Q2

> [!INDICATION]
> Comparez l’orientation des deux pièces et repérez le déplacement entre deux sommets correspondants des carrés voisins.

#### Solution

Le polygone 5 occupe, dans le carré de droite, la même position que le polygone 1 dans le carré de gauche. Le sommet supérieur gauche passe de $A$ à $B$. La transformation est **la translation de vecteur $\overrightarrow{AB}$**, qui décale le motif d’une largeur de carré vers la droite.

### Q3

> [!INDICATION]
> Pour recouvrir le tissu sans découpe, examinez le reste de la division de chacune de ses dimensions par la longueur d’un côté de carré.

> [!INDICATION]
> Comptez le nombre de carrés dans une rangée, puis le nombre de rangées.

#### Solution

**a)** On vérifie que les deux dimensions sont des multiples de 9.

$$
315=35\times9
$$

$$
270=30\times9
$$

On peut juxtaposer 35 carrés dans la longueur et 30 dans la largeur. **Le rectangle est entièrement couvert sans découpe.**

**b)** On compte 30 rangées de 35 carrés.

$$
30\times35=1\,050
$$

**On imprimera 1 050 carrés sur le tissu.**

## Exercice 4 (24 points)

Le classement et la médiane se lisent dans la série ordonnée. La moyenne se calcule en divisant le total par l’effectif.

### Q1

> [!INDICATION]
> Rangez les temps dans l’ordre qui correspond au classement de la course.

#### Solution

En classant les temps par ordre croissant, on obtient

| Rang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Temps (s) | 52,93 | 53,23 | 53,35 | 53,61 | 54,04 | 54,07 | 54,52 | 54,56 |

Le temps de rang 3 est **53,35 s**, celui de Charlotte Bonnet.

### Q2

> [!INDICATION]
> Utilisez la relation entre distance, durée et vitesse moyenne. Vérifiez les unités avant de calculer.

#### Solution

La vitesse moyenne $v$ est le quotient de la distance $d$ par la durée $t$.

$$
v=\frac{d}{t}
$$

La distance est en mètres et la durée en secondes, ce qui donne directement une vitesse en mètres par seconde.

$$
v=\frac{100}{52{,}93}\ \mathrm{m/s}
$$

La calculatrice affiche environ 1,8893 m/s. Le chiffre des centièmes est 8. **La vitesse arrondie au dixième est 1,9 m/s.**

### Q3

> [!INDICATION]
> Pour la moyenne, utilisez les huit temps. Pour la médiane, comptez les rangs de part et d’autre du milieu de la série ordonnée.

#### Solution

La somme des huit temps est de 430,31 s. On la divise par 8 pour calculer la moyenne.

$$
\overline{t}=\frac{430{,}31}{8}\ \mathrm{s}
$$

La moyenne est de 53,78875 s.

L’effectif est pair. La médiane est la demi-somme des temps de rang 4 et de rang 5.

$$
m=\frac{53{,}61+54{,}04}{2}\ \mathrm{s}
$$

La médiane est de 53,825 s. Il y a quatre temps de part et d’autre. **La moyenne est inférieure à la médiane**, avec un écart de 0,03625 s.

> [!PIEGE]
> Un arrondi au dixième donnerait 53,8 s pour les deux résultats. Conservez les valeurs exactes jusqu’à la comparaison.

### Q4

> [!INDICATION]
> Sélectionnez la colonne qui correspond à la couleur de médaille demandée. Comparez la somme pour les deux pays au nombre lu sur la ligne de la Russie.

#### Solution

On lit 13 médailles d’or pour la Grande-Bretagne et 8 pour l’Italie. Ensemble, ces deux pays en ont obtenu

$$
13+8=21
$$

La Russie en a obtenu 23, soit deux de plus. **L’affirmation est fausse.**

### Q5

> [!INDICATION]
> Repérez, sur la ligne de la France, l’effectif qui représente la partie et celui qui représente le total. Calculez la part en pourcentage.

#### Solution

La France a obtenu 4 médailles d’or sur 12. On divise le nombre de médailles d’or par le nombre total de médailles françaises.

$$
\frac{4}{12}=\frac{1}{3}
$$

En l’exprimant en pourcentage, on obtient environ 33,3 %, ce qui est inférieur à 35 %. **L’affirmation est fausse.**

### Q6

> [!INDICATION]
> Repérez les trois cellules dont dépend le total de la ligne 2. Choisissez des références qui suivront le numéro de ligne pendant la recopie.

#### Solution

F2 affiche 47, la somme des médailles d’or, d’argent et de bronze saisies en C2, D2 et E2. On peut entrer **`=SOMME(C2:E2)`** ou **`=C2+D2+E2`**.

Les références sont relatives. En recopiant la première formule jusqu’à F11, elle devient `=SOMME(C11:E11)` sur la dernière ligne.

## Exercice 5 (23 points)

Le couple d’un tirage note le numéro bleu en premier. Lorsque les issues sont équiprobables, on divise l’effectif des issues favorables par le nombre total d’issues.

### Q1

> [!INDICATION]
> Pour a), cherchez un exemple de couple qui convient au premier événement. Pour le second, calculez la plus grande somme réalisable avec les deux urnes.

> [!INDICATION]
> Pour b), vous pouvez faire un tableau avec un numéro bleu par ligne et un numéro rouge par colonne. Comptez les cases où les deux numéros sont premiers.

#### Solution

**a)** Les nombres 2 et 3 sont premiers, et le tirage $(2\,;\,3)$ est réalisable. **Obtenir deux nombres premiers est possible.** La plus grande somme s’obtient avec le tirage $(4\,;\,5)$.

$$
4+5=9
$$

**Obtenir une somme de 12 est impossible.**

**b)** Pour chacun des trois numéros bleus, les quatre numéros rouges sont également probables. Le tableau donne les 12 couples équiprobables. Les cases en gras contiennent deux nombres premiers.

| Numéro bleu / numéro rouge | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- |
| 2 | **$(2\,;\,2)$** | **$(2\,;\,3)$** | $(2\,;\,4)$ | **$(2\,;\,5)$** |
| 3 | **$(3\,;\,2)$** | **$(3\,;\,3)$** | $(3\,;\,4)$ | **$(3\,;\,5)$** |
| 4 | $(4\,;\,2)$ | $(4\,;\,3)$ | $(4\,;\,4)$ | $(4\,;\,5)$ |

Il y a deux numéros premiers bleus et trois numéros premiers rouges, soit six cases favorables.

$$
P(\text{deux nombres premiers})=\frac{6}{12}
$$

**La probabilité cherchée est $\frac{1}{2}$.**

### Q2

> [!INDICATION]
> Dans le tableau des couples, cherchez les cases où le numéro de la ligne et celui de la colonne coïncident.

#### Solution

Les couples $(2\,;\,2)$, $(3\,;\,3)$ et $(4\,;\,4)$ donnent un double. Chaque numéro bleu a exactement un numéro rouge qui lui correspond. Sur les 12 couples équiprobables, 3 sont donc favorables.

$$
P(\text{double})=\frac{3}{12}
$$

**La probabilité d’obtenir un double est $\frac{1}{4}$.**

### Q3

> [!INDICATION]
> Pour a), relevez le nombre de répétitions et le plus grand numéro présent dans chaque urne.

> [!INDICATION]
> Pour b) et c), suivez l’ordre des opérations dans un essai. Repérez l’action à effectuer une seule fois au démarrage.

> [!INDICATION]
> Pour d), identifiez ce que compte la variable et la grandeur par laquelle il faut diviser ce compteur pour former une fréquence.

#### Solution

**a)** Il faut saisir **1 000 pour $A$, 4 pour $B$ et 5 pour $C$**. Les tirages bleus vont de 2 à 4 et les tirages rouges de 2 à 5, bornes incluses.

**b)** Le bloc **`Tirer deux boules` entre dans la boucle, juste avant le `si`**. Chaque test porte ainsi sur un nouveau couple de numéros.

**c)** Le bloc **`mettre Nombre de doubles à 0` se place juste après le drapeau vert, avant la boucle**.

**d)** **La proposition ②** affiche la fréquence en divisant `Nombre de doubles` par le nombre d’essais, 1 000.

L’indentation de ce script Scratch indique les blocs à imbriquer.

```text
quand le drapeau vert est cliqué
mettre [Nombre de doubles] à (0)
répéter (1000) fois
    Tirer deux boules
    si <(Boule bleue) = (Boule rouge)> alors
        ajouter à [Nombre de doubles] (1)
dire ((Nombre de doubles) / (1000))

définir Tirer deux boules
mettre [Boule bleue] à (nombre aléatoire entre (2) et (4))
mettre [Boule rouge] à (nombre aléatoire entre (2) et (5))
```

> [!METHODE]
> Une nouvelle exécution du script démarre avec un compteur à zéro. Chaque tour de boucle conserve le nombre de doubles accumulés et ajoute 1 uniquement si les deux numéros coïncident.

## Bilan

- En géométrie, justifiez d’abord les conditions du théorème. Vérifiez ensuite qu’une longueur calculée est cohérente avec sa place sur la figure.
- Pour un classement ou une médiane, rangez les données par ordre croissant. Dans le calcul d’un pourcentage, précisez l’ensemble auquel se rapporte le dénominateur.
- Dans une simulation, repérez les trois moments du script. On initialise le compteur, on tire et on compte dans la boucle, puis on calcule la fréquence à partir du compteur final.
