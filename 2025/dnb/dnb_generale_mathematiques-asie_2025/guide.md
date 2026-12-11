# DNB Générale — Mathématiques — Asie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — centre Asie (code 25GENMATAA1) : durée 2 h 00, 100 points, 7 pages, **cinq exercices indépendants** que le candidat peut traiter dans l'ordre de son choix (16 + 24 + 20 + 17 + 23 points). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice « type collège » également) ; le dictionnaire est interdit. Toutes les réponses doivent être justifiées, sauf indication contraire (c'est le cas du QCM de l'exercice 1 et de tout l'exercice 4).

**Thèmes et notions mobilisées**, exercice par exercice :

- **Exercice 1 (16 points, QCM)** : probabilités en situation d'équiprobabilité, pourcentage (coefficient multiplicateur), statistiques (moyenne, médiane, étendue), fonction affine (lecture graphique de $a$ et $b$) ;
- **Exercice 2 (24 points)** : géométrie dans le plan — théorème de Pythagore, triangles semblables et théorème de Thalès, aire d'un triangle rectangle, rapport des aires de deux triangles semblables ;
- **Exercice 3 (20 points)** : périmètres d'un rectangle et d'un carré en fonction de $x$, lecture de tableur et formule de cellule, équation du premier degré (partie A numérique avec $x = 1{,}5$ cm, partie B littérale) ;
- **Exercice 4 (17 points)** : programmation par blocs avec un lutin (avancer, tourner, répéter) — angle extérieur d'un polygone régulier, tracé d'un triangle équilatéral et d'un hexagone ;
- **Exercice 5 (23 points)** : arithmétique (décomposition en produit de facteurs premiers, PGCD, répartition en lots identiques), volumes (pavé droit, cylindre) et prix après réduction de 15 %.

**Difficulté et gestion du temps** : 2 h pour 5 exercices et 23 questions. Commencer par l'exercice 1 (QCM rapide, 16 points) et par l'exercice 5 (PGCD et volumes directs) ; garder l'exercice 2 (géométrie, le plus dense, 24 points) pour le milieu de l'épreuve ; finir par l'exercice 3 (équation) et l'exercice 4 (programmation, sans justification). **Questions à ne pas manquer** : tout le QCM de l'exercice 1, le PGCD et le choix d'aquarium de l'exercice 5, Pythagore et Thalès (exercice 2, questions 1 à 3), l'équation de l'exercice 3.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (la courbe $C_f$ de la question 4 de l'exercice 1 ; la figure de l'exercice 2 — mais toutes les données utiles y figurent en texte ; les scripts, blocs, programmes et dessins de l'exercice 4). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (voir la revue).

## Exercice 1 (16 points) — questionnaire à choix multiple

**Rappel de cours.** En situation d'équiprobabilité, $P(A) = \frac{\text{effectif favorable}}{\text{effectif total}}$. Prendre $t\%$ d'une quantité, c'est multiplier par $\frac{t}{100}$ (augmenter de $t\%$ : $\times (1 + \frac{t}{100})$ ; diminuer de $t\%$ : $\times (1 - \frac{t}{100})$). Statistiques : moyenne = somme des valeurs divisée par l'effectif total ; médiane = valeur centrale de la série ordonnée (moyenne des deux valeurs centrales si l'effectif est pair) ; étendue = valeur max − valeur min. Une fonction affine $f(x) = ax + b$ a pour courbe une droite : $b$ est l'ordonnée à l'origine et $a$ le coefficient directeur, lu entre deux points de la droite, $a = \frac{y_B - y_A}{x_B - x_A}$.

### Q1
> [!INDICATION]
> Quelle est la situation de probabilité ? Quel est l'effectif total de l'urne ?

> [!INDICATION]
> Appliquer la définition : probabilité de « violette » = quotient de l'effectif des boules violettes par l'effectif total ; comparer le résultat aux quatre propositions.

#### Solution
L'urne contient $4 + 6 + 7 + 3 = 20$ boules, toutes indiscernables au toucher : le tirage est équiprobable. La probabilité d'obtenir une boule violette est :

$$P(\text{« violette »}) = \frac{\text{effectif des boules violettes}}{\text{effectif total}}$$

$$P(\text{« violette »}) = \frac{6}{20}$$

$$P(\text{« violette »}) = \boxed{\frac{3}{10}}$$

**Réponse C** : $\frac{3}{10}$.

> [!PIEGE]
> Ne pas diviser 6 par le nombre de couleurs (4) ni par un sous-effectif : c'est l'effectif total (20) qui compte au dénominateur.

### Q2
> [!INDICATION]
> Écrire 70 % sous la forme d'un nombre décimal, puis conclure.

#### Solution
Prendre 70 % d'une quantité, c'est en prendre les $\frac{70}{100}$, donc multiplier cette quantité par :

$$\boxed{0{,}70}$$

**Réponse B.**

> [!METHODE]
> Retenir : prendre $t\%$ d'une quantité = multiplier par $\frac{t}{100}$. Ici $\frac{70}{100} = 0{,}70$.

### Q3
> [!INDICATION]
> Commencer par ordonner la série ; calculer ensuite l'étendue, la médiane et la moyenne, et confronter chaque résultat aux propositions.

> [!INDICATION]
> Pour une série de 5 valeurs ordonnées, la médiane est la 3e valeur ; l'étendue est max − min.

#### Solution
Série ordonnée : 7 ; 12 ; 13 ; 15 ; 18.

L'étendue vaut $18 - 7 = 11$ (la proposition A, qui annonce 8, est fausse). La médiane est la 3e valeur : 13 (la proposition B, qui annonce 12, est fausse). La moyenne vaut :

$$\bar{x} = \frac{7 + 18 + 12 + 13 + 15}{5}$$

$$\bar{x} = \frac{65}{5}$$

$$\bar{x} = \boxed{13}$$

La proposition C (moyenne 53) est fausse. **La réponse D est exacte** : la moyenne de cette série est 13.

> [!PIEGE]
> Ne pas confondre moyenne et médiane, et ne pas confondre étendue (max − min = 11) et nombre de valeurs (5).

### Q4
> [!INDICATION]
> $f$ est affine : sa courbe est une droite $y = ax + b$. Sur le graphique, que vaut $b$ (intersection de la droite avec l'axe des ordonnées) ?

> [!INDICATION]
> Lire un deuxième point de la droite pour calculer le coefficient directeur $a = \frac{y_B - y_A}{x_B - x_A}$, puis confronter chaque proposition aux valeurs lues.

#### Solution
**Limite de la source** : la courbe $C_f$ est une image non lisible dans l'extraction textuelle ; la lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

**Méthode** : on lit sur le graphique $b$, ordonnée à l'origine, puis un deuxième point $B(x_B ; y_B)$ de la droite, d'où :

$$a = \frac{y_B - y_A}{x_B - x_A}$$

On confronte chaque proposition aux valeurs lues (par exemple $f(0) = b$ et $f(1) = a + b$) : seule la proposition dont la droite est $C_f$ convient. La réponse se lit sur le graphique du sujet original (limite signalée dans la revue).

> [!METHODE]
> Pour reconnaître une fonction affine sur un graphique : droite ; $b$ à l'origine, $a$ = « ce qu'on ajoute quand $x$ augmente de 1 ».

## Exercice 2 (24 points) — géométrie

**Rappel de cours.** Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. Triangles semblables : mêmes angles ; les longueurs des côtés homologues sont proportionnelles (rapport de similitude $k$) ; le rapport des aires vaut $k^2$. Configuration de Thalès : deux droites parallèles coupant deux sécantes → égalité des rapports de longueurs. Aire d'un triangle rectangle = moitié du produit des deux côtés de l'angle droit.

Données de l'énoncé (la figure est une image non lisible, mais toutes les données figurent en texte) : G, C et E alignés ; F, C et D alignés ; (GF) ∥ (DE) ; le triangle CDE est rectangle en D ; $CD = 21{,}6$ cm, $CE = 29{,}1$ cm, $FC = 17{,}2$ cm.

### Q1
> [!INDICATION]
> Dans quel triangle appliquer le théorème de Pythagore, et quel côté est l'hypoténuse ?

> [!INDICATION]
> Isoler $DE^2$, calculer, puis extraire la racine carrée.

#### Solution
Le triangle CDE est rectangle en D, donc [CE] est l'hypoténuse. D'après le théorème de Pythagore :

$$CD^2 + DE^2 = CE^2$$

$$DE^2 = CE^2 - CD^2$$

$$DE^2 = 29{,}1^2 - 21{,}6^2$$

$$DE^2 = 846{,}81 - 466{,}56$$

$$DE^2 = 380{,}25$$

$$DE = \sqrt{380{,}25}$$

$$DE = \boxed{19{,}5\ \text{cm}}$$

> [!METHODE]
> Dans un triangle rectangle, toujours commencer par repérer l'hypoténuse (côté opposé à l'angle droit) : c'est le seul côté dont le carré est égal à une somme.

### Q2
> [!INDICATION]
> Quelle est la formule de l'aire d'un triangle rectangle ?

#### Solution
Le triangle CDE est rectangle en D, donc son aire est la moitié du produit des deux côtés de l'angle droit :

$$\mathcal{A}_{CDE} = \frac{CD \times DE}{2}$$

$$\mathcal{A}_{CDE} = \frac{21{,}6 \times 19{,}5}{2}$$

$$\mathcal{A}_{CDE} = \frac{421{,}2}{2}$$

$$\mathcal{A}_{CDE} = \boxed{210{,}6\ \text{cm}^2}$$

### Q3
> [!INDICATION]
> Montrer que les triangles CGF et CED sont semblables : quel angle ont-ils en commun (ou opposés par le sommet) ? Que donne le parallélisme de (GF) et (DE) ?

> [!INDICATION]
> Écrire l'égalité des rapports de longueurs homologues (Thalès) et isoler GF.

#### Solution
Les points G, C, E sont alignés et les points F, C, D sont alignés : les angles $\widehat{GCF}$ et $\widehat{ECD}$ sont opposés par le sommet, donc égaux. Comme (GF) ∥ (DE), les triangles CGF et CED ont leurs angles deux à deux égaux : ils sont semblables (correspondance C ↔ C, G ↔ E, F ↔ D). On en déduit :

$$\frac{GF}{DE} = \frac{CF}{CD}$$

$$GF = DE \times \frac{CF}{CD}$$

$$GF = 19{,}5 \times \frac{17{,}2}{21{,}6}$$

$$GF = \frac{335{,}4}{21{,}6}$$

$$GF \approx \boxed{15{,}5\ \text{cm}}$$

(arrondi au millimètre près : 155 mm, la valeur exacte étant $\frac{335{,}4}{21{,}6} \approx 15{,}5278$ cm).

> [!PIEGE]
> Le rapport s'écrit avec les côtés issus du même sommet C : $\frac{CF}{CD}$ (et non $\frac{CD}{CF}$) ; inverser le rapport donnerait environ 27,3 cm.

### Q4
> [!INDICATION]
> a. Comparer l'aire affichée (23,4 cm²) à l'aire du triangle CDE calculée à la Q2 : que vaut le neuvième de 210,6 ?

> [!INDICATION]
> b. Le rapport des aires de deux triangles semblables est le carré du rapport de similitude $k$ ; quels côtés se correspondent dans ABC et EDC (angles droits et angle en C) ?

#### Solution
**a.** D'après la Q2, $\mathcal{A}_{CDE} = 210{,}6$ cm². Le logiciel affiche $\mathcal{A}_{ABC} = 23{,}4$ cm², et :

$$\frac{1}{9} \times 210{,}6 = 23{,}4$$

$$\mathcal{A}_{ABC} = 23{,}4\ \text{cm}^2$$

$$\mathcal{A}_{ABC} = \boxed{\frac{1}{9} \times \mathcal{A}_{CDE}}$$

**b.** Les triangles ABC et EDC sont semblables (admis). Le rapport des aires vaut $k^2$ :

$$k^2 = \frac{\mathcal{A}_{ABC}}{\mathcal{A}_{EDC}}$$

$$k^2 = \frac{1}{9}$$

$$k = \frac{1}{3}$$

La droite (d) est perpendiculaire à (FC) et coupe [FC] en B : le triangle ABC est rectangle en B. Le triangle EDC est rectangle en D. L'angle en C est commun (A appartient à [GC], aligné avec C et E ; B appartient à [FC], aligné avec F, C et D) : dans la similitude, B correspond à D et A correspond à E, donc [AB] correspond à [ED]. Ainsi :

$$AB = k \times ED$$

$$AB = \frac{1}{3} \times 19{,}5$$

$$AB = \boxed{6{,}5\ \text{cm}}$$

> [!METHODE]
> Aire et similitude : aires en $k^2$, longueurs en $k$, volumes en $k^3$. Ici, $\sqrt{1/9} = 1/3$.

## Exercice 3 (20 points) — rectangle et carré

**Rappel de cours.** Périmètre d'un rectangle de longueur $L$ et largeur $l$ : $P = 2(L + l)$. Périmètre d'un carré de côté $c$ : $P = 4c$. Dans un tableur, une formule commençant par `=` copiée vers la droite décale les références de colonnes (B1 devient C1, etc.). Équation du premier degré : on regroupe les termes en $x$ d'un même côté.

Toutes les longueurs sont en cm. Rectangle ABCD tel que $AD = x$ et $AB = 16 - 2x$ ; carré EFGH tel que $EF = 2x$.

**Partie A — $x = 1{,}5$ cm.**

### Q1
> [!INDICATION]
> Exprimer le côté du carré EFGH en fonction de $x$, puis le périmètre du carré.

#### Solution
Le côté du carré vaut $EF = 2x$, donc :

$$P_{EFGH} = 4 \times EF$$

$$P_{EFGH} = 4 \times 2x$$

$$P_{EFGH} = 8x$$

$$P_{EFGH} = 8 \times 1{,}5$$

$$P_{EFGH} = \boxed{12\ \text{cm}}$$

### Q2
> [!INDICATION]
> Remplacer $x$ par 1,5 dans l'expression de AB.

#### Solution
$$AB = 16 - 2x$$

$$AB = 16 - 2 \times 1{,}5$$

$$AB = 16 - 3$$

$$AB = \boxed{13\ \text{cm}}$$

### Q3
> [!INDICATION]
> Quelles sont les deux dimensions du rectangle à construire en vraie grandeur ? (On décrit le tracé : deux côtés de 13 cm, deux côtés de 1,5 cm, angles droits.)

#### Solution
Construction en vraie grandeur du rectangle ABCD : AB = 13 cm et AD = 1,5 cm. On trace un segment [AB] de 13 cm ; en A et en B, on trace les perpendiculaires à (AB) et on y porte respectivement AD = 1,5 cm et BC = 1,5 cm ; on joint C et D. Le patron obtenu est un rectangle de longueur 13 cm et de largeur 1,5 cm.

> [!METHODE]
> « En vraie grandeur » = aux vraies dimensions (ici 13 cm et 1,5 cm), pas à l'échelle de la figure du sujet.

### Q4
> [!INDICATION]
> Calculer le périmètre du rectangle (formule $2(L + l)$), puis comparer à celui du carré.

#### Solution
$$P_{ABCD} = 2 \times (AB + AD)$$

$$P_{ABCD} = 2 \times (13 + 1{,}5)$$

$$P_{ABCD} = 2 \times 14{,}5$$

$$P_{ABCD} = 29\ \text{cm}$$

D'après la Q1, $P_{EFGH} = 12$ cm. Comme $29 \neq 12$ :

$$\boxed{\text{Non, les périmètres de ABCD et de EFGH ne sont pas égaux (29 cm contre 12 cm).}}$$

**Partie B — on cherche les valeurs de $x$ pour lesquelles les deux périmètres sont égaux.**

### Q5 — Partie B, question 1 (feuille de calcul)
> [!INDICATION]
> a. En B2, $x$ vaut 1 (cellule B1) et le résultat vaut 8 : quelle formule produit 8 à partir de 1 ?

> [!INDICATION]
> b. Lire le tableau : pour chaque valeur entière de $x$, les deux périmètres sont-ils égaux ? Que se passe-t-il entre $x = 3$ et $x = 4$ ?

#### Solution
**a.** La formule saisie dans B2 est :

```text
=8*B1
```

Étendue jusqu'à G2, elle devient successivement `=8*C1`, `=8*D1`, `=8*E1`, `=8*F1`, `=8*G1`.

**b.** Relevons les deux périmètres :

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Périmètre du carré | 8 | 16 | 24 | 32 | 40 | 48 |
| Périmètre du rectangle | 30 | 28 | 26 | 24 | 22 | 20 |

Pour chaque valeur proposée, les deux périmètres sont différents. À $x = 3$, le carré a le plus petit périmètre (24 < 26) ; à $x = 4$, c'est l'inverse (32 > 24) :

$$\boxed{\text{Non : le tableau ne donne aucune valeur exacte ; il permet seulement de situer la solution entre 3 et 4.}}$$

> [!PIEGE]
> Ne pas conclure « x = 4 » en voyant 24 deux fois dans le tableau : à $x = 4$ le carré vaut 32 et le rectangle 24.

### Q6 — Partie B, question 2 (équation)
> [!INDICATION]
> a. Exprimer le périmètre du rectangle en fonction de $x$ : $2(AD + AB)$ avec $AD = x$ et $AB = 16 - 2x$.

> [!INDICATION]
> b. Écrire l'égalité des deux périmètres (celui du carré est $8x$), puis résoudre l'équation.

#### Solution
**a.** Le périmètre du rectangle vaut :

$$P_{ABCD} = 2 \times (AD + AB)$$

$$P_{ABCD} = 2 \times (x + 16 - 2x)$$

$$P_{ABCD} = 2 \times (16 - x)$$

$$P_{ABCD} = 32 - 2x$$

$$P_{ABCD} = \boxed{-2x + 32}$$

**b.** Les périmètres sont égaux lorsque :

$$8x = -2x + 32$$

$$10x = 32$$

$$x = \frac{32}{10}$$

$$x = \boxed{3{,}2\ \text{cm}}$$

Vérification : périmètre du carré = $8 \times 3{,}2 = 25{,}6$ cm ; périmètre du rectangle = $-2 \times 3{,}2 + 32 = 25{,}6$ cm. C'est cohérent avec l'encadrement trouvé à la Q5 (entre 3 et 4).

## Exercice 4 (17 points) — programmation par blocs (lutin)

**Rappel de cours.** Le lutin avance (« avancer de … pas ») et tourne (« tourner de … degrés ») ; le bloc « répéter n fois » exécute n fois les instructions placées à l'intérieur. Pour tracer un polygone régulier à $n$ côtés, le lutin avance du côté et tourne de l'**angle extérieur** $\frac{360°}{n}$ à chaque sommet. Le bloc d'orientation (image dans l'énoncé) fait se diriger le lutin vers la droite.

Aucune justification n'est attendue.

**Limite de la source** : les scripts, blocs, instructions, programmes et dessins de cet exercice sont des images non lisibles dans l'extraction textuelle. Le contenu géométrique (côtés et angles) est déduit de l'énoncé ; la disposition exacte des blocs ne l'est pas (limite signalée dans la revue).

**Partie A — hexagone formé de 6 triangles équilatéraux.**

### Q1 — Partie A, question 1 (script du motif « triangle équilatéral »)
> [!INDICATION]
> Un triangle équilatéral a 3 côtés égaux et 3 angles de 60°. À chaque sommet, de combien le lutin doit-il tourner pour continuer le tracé (angle extérieur = 180° − angle intérieur) ?

> [!INDICATION]
> Structurer le script avec un « répéter » : combien de fois faut-il répéter le couple (avancer ; tourner) pour fermer le triangle ?

#### Solution
Pour dessiner un triangle équilatéral de côté 50 pas, le lutin avance de 50 pas trois fois en tournant à chaque sommet de l'angle extérieur, soit $180° - 60° = 120°$. Les lignes 2, 3 et 4 à compléter (la ligne 1 est donnée) sont donc :

```text
répéter 3 fois
    avancer de 50 pas
    tourner de 120 degrés
fin
```

> [!METHODE]
> Pour tracer un polygone régulier à $n$ côtés de longueur $c$ : répéter $n$ fois { avancer de $c$ pas ; tourner de $\frac{360°}{n}$ degrés }. Ici $n = 3$ et $c = 50$, d'où le tour de 120°.

### Q2 — Partie A, question 2 (choix du programme)
> [!INDICATION]
> Exécuter chaque programme pas à pas : quels segments chaque programme trace-t-il ?

> [!INDICATION]
> La figure visée comporte 6 triangles autour du centre : combien de fois le motif triangle faut-il le répéter, et quelle rotation entre deux motifs (360° divisé par 6) ?

#### Solution
**Méthode** : la figure visée est formée de 6 triangles équilatéraux assemblés autour d'un centre : il faut répéter **6 fois** le motif « triangle équilatéral » de la Q1, en tournant de **60°** entre deux motifs (car $360° \div 6 = 60°$). Un programme qui se contenterait de répéter « avancer de 50 pas ; tourner de 60° » ne tracerait que le contour de l'hexagone, sans les 6 triangles intérieurs.

**Limite** : les blocs des programmes A et B et les deux dessins obtenus sont des images non lisibles dans l'extraction textuelle ; la lettre (A ou B) du programme qui convient se lit sur le sujet original et n'est pas inventée ici (limite signalée dans la revue).

> [!METHODE]
> Pour choisir un programme de tracé : l'exécuter pas à pas (ou compter les côtés et les angles) et comparer la figure obtenue à la figure visée.

**Partie B — hexagone régulier de 50 pas de côté.**

### Q3 — Partie B (bloc « répéter » à compléter)
> [!INDICATION]
> Un hexagone régulier a 6 côtés égaux : combien vaut A dans « répéter A fois », et quel est l'angle extérieur ($\frac{360°}{6}$) ?

> [!INDICATION]
> Parmi les 6 instructions proposées, lesquelles faut-il choisir pour avancer du côté (50 pas) et tourner de l'angle extérieur ?

#### Solution
Pour tracer un hexagone régulier de côté 50 pas, le lutin avance de 50 pas et tourne de l'angle extérieur, soit $\frac{360°}{6} = 60°$, puis recommence ; il faut 6 côtés. Le bloc « répéter » complété s'écrit donc :

```text
répéter 6 fois
    avancer de 50 pas
    tourner de 60 degrés
fin
```

- **A = 6** ;
- les deux instructions choisies parmi les six proposées sont **« avancer de 50 pas »** et **« tourner de 60 degrés »** (toujours dans le même sens).

> [!PIEGE]
> Ne pas confondre angle intérieur (120° pour l'hexagone) et angle extérieur (60°) : c'est l'angle extérieur qui fait « tourner » le lutin d'un côté à l'autre.

## Exercice 5 (23 points) — lots de poissons et aquariums

**Rappel de cours.** Décomposition en produit de facteurs premiers : on ne garde que des facteurs premiers. Le PGCD de deux entiers se lit sur leurs décompositions : facteurs communs, plus petits exposants. Volume d'un pavé droit : $V = L \times l \times h$. Volume d'un cylindre de rayon $r$ et hauteur $h$ : $V = \pi \times r^2 \times h$. Conversion : 1 dm³ = 1 L. Réduction de $t\%$ : on paie $(1 - \frac{t}{100})$ fois le prix.

**Partie A — 650 poissons reçus (350 de type A, 300 de type B), à répartir en lots identiques : même nombre de poissons de type A dans chaque lot, même nombre de type B, et tous les poissons répartis.**

### Q1
> [!INDICATION]
> Une décomposition en produit de facteurs premiers ne contient que des nombres premiers : tester chaque proposition.

#### Solution
- Proposition 1 : $2^2 \times 5 \times 15$ — 15 n'est pas premier : non.
- Proposition 2 : $2 \times 2 \times 3 \times 25$ — 25 n'est pas premier : non.
- Proposition 3 : $2^2 \times 3 \times 5^2 = 300$ — tous les facteurs sont premiers : oui.

$$\boxed{\text{Proposition 3 : } 300 = 2^2 \times 3 \times 5^2}$$

### Q2
> [!INDICATION]
> Décomposer 350 étape par étape en ne gardant que des facteurs premiers.

#### Solution
$$350 = 2 \times 175$$

$$350 = 2 \times 5 \times 35$$

$$350 = 2 \times 5 \times 5 \times 7$$

$$\boxed{350 = 2 \times 5^2 \times 7}$$

### Q3
> [!INDICATION]
> Le nombre de lots doit diviser à la fois 350 et 300 : quelle opération donne le plus grand diviseur commun ?

#### Solution
Le nombre maximal de lots est le PGCD de 350 et 300. D'après les décompositions :

$$350 = 2 \times 5^2 \times 7$$

$$300 = 2^2 \times 3 \times 5^2$$

Les facteurs premiers communs sont 2 et 5, avec les plus petits exposants :

$$\text{PGCD}(350, 300) = 2 \times 5^2$$

$$\text{PGCD}(350, 300) = \boxed{50}$$

**Le nombre maximal de lots est 50.**

> [!METHODE]
> « Répartir en lots identiques avec tous les objets » = chercher le PGCD des effectifs.

### Q4
> [!INDICATION]
> Diviser chaque effectif total par le nombre de lots.

#### Solution
Avec 50 lots, chaque lot contient :

$$\frac{350}{50} = 7\ \text{poissons de type A}$$

$$\frac{300}{50} = 6\ \text{poissons de type B}$$

**Chaque lot contient $\boxed{7}$ poissons de type A et $\boxed{6}$ poissons de type B.**

**Partie B — poissons combattants.**

### Q5 — Partie B, question 1 (choix de l'aquarium)
> [!INDICATION]
> Calculer le volume d'eau de chaque aquarium rempli aux $\frac{4}{5}$ de sa hauteur (cylindre : $\pi r^2 h$ avec $r$ = rayon ; pavé : $L \times l \times h$), convertir en litres (1 dm³ = 1 L) et comparer à 15 L.

> [!INDICATION]
> Aquarium 1 : le diamètre de la base vaut 30 cm — quel est le rayon ?

#### Solution
Il faut au moins 15 L d'eau.

**Aquarium 1 (cylindre)** : diamètre 30 cm, donc rayon $r = 15$ cm ; hauteur 25 cm.

$$V_{\text{total}} = \pi \times r^2 \times h$$

$$V_{\text{total}} = \pi \times 15^2 \times 25$$

$$V_{\text{total}} = 5\,625\pi\ \text{cm}^3$$

$$V_{\text{eau}} = \frac{4}{5} \times V_{\text{total}}$$

$$V_{\text{eau}} = 4\,500\pi\ \text{cm}^3$$

$$V_{\text{eau}} \approx 14\,137\ \text{cm}^3$$

$$V_{\text{eau}} \approx 14{,}1\ \text{L}$$

Comme $14{,}1 < 15$ : l'aquarium 1 ne convient pas.

**Aquarium 2 (pavé droit)** : 28 cm × 28 cm × 30 cm.

$$V_{\text{total}} = 28 \times 28 \times 30$$

$$V_{\text{total}} = 23\,520\ \text{cm}^3$$

$$V_{\text{eau}} = \frac{4}{5} \times 23\,520$$

$$V_{\text{eau}} = 18\,816\ \text{cm}^3$$

$$V_{\text{eau}} = 18{,}816\ \text{L}$$

Comme $18{,}8 \geq 15$ : **c'est l'aquarium 2 qu'il faut choisir**.

$$\boxed{\text{Aquarium 2 (environ 18,8 L d'eau ; l'aquarium 1 ne donne que } 4\,500\pi\ \text{cm}^3 \approx 14{,}1\ \text{L} < 15\ \text{L)}}$$

> [!PIEGE]
> Le diamètre de la base du cylindre vaut 30 cm : le rayon vaut 15 cm (ne pas oublier de diviser par 2). Et 1 dm³ = 1 L, donc 1 000 cm³ = 1 L.

### Q6 — Partie B, question 2 (prix payé)
> [!INDICATION]
> Calculer le prix total avant réduction, puis appliquer le coefficient multiplicateur d'une réduction de 15 %.

#### Solution
Le prix total avant réduction vaut $15 + 40 = 55$ €. Une réduction de 15 % signifie que l'on paie 85 % du prix total, soit le coefficient multiplicateur $1 - \frac{15}{100} = 0{,}85$ :

$$\text{Prix payé} = 55 \times 0{,}85$$

$$\text{Prix payé} = \boxed{46{,}75\ \text{€}}$$

**La famille va payer 46,75 €.**

> [!METHODE]
> Réduction de $t\%$ = multiplier par $(1 - \frac{t}{100})$ ; augmentation de $t\%$ = multiplier par $(1 + \frac{t}{100})$.

## Bilan

**Méthodes à retenir** :

- **Probabilités et statistiques** : $P(A) = \frac{\text{favorable}}{\text{total}}$ en équiprobabilité ; moyenne, médiane (valeur centrale ordonnée), étendue = max − min ; pourcentage = coefficient multiplicateur (QCM exercice 1).
- **Géométrie** : Pythagore (repérer l'hypoténuse), triangles semblables → rapports de longueurs (Thalès) et rapport des aires = $k^2$ ; aire d'un triangle rectangle = moitié du produit des côtés de l'angle droit (exercice 2).
- **Fonctions et équations** : périmètre en fonction de $x$, mise en équation $8x = -2x + 32$ → $x = 3{,}2$ ; tableur : formule `=8*B1` étirée (exercice 3).
- **Programmation** : polygone régulier à $n$ côtés = répéter $n$ fois { avancer de $c$ pas ; tourner de $\frac{360°}{n}$ } — triangle équilatéral : 3 fois 120°, hexagone : 6 fois 60° (exercice 4).
- **Arithmétique et grandeurs** : décomposition en facteurs premiers, PGCD pour les lots identiques ; volumes (pavé $L \times l \times h$, cylindre $\pi r^2 h$), 1 dm³ = 1 L, réduction de 15 % = × 0,85 (exercice 5).

**Pré-requis à revoir** : théorèmes de Pythagore et de Thalès, critères de divisibilité et PGCD, équations du premier degré, lecture graphique d'une droite, formules de volumes, coefficients multiplicateurs.

**Questions classiques transposables à d'autres sujets** : QCM probabilité/pourcentage/statistiques (exercice 1) ; Pythagore + Thalès + aires (exercice 2) ; périmètre et équation (exercice 3, question 6) ; tracé d'un polygone régulier par blocs (exercice 4) ; PGCD et lots (exercice 5, questions 3–4) ; volume et proportionnalité (exercice 5, question 5) ; réduction (exercice 5, question 6).

**Limites** : les questions appuyées sur des images non lisibles dans l'extraction textuelle (courbe $C_f$ de l'exercice 1 Q4 ; scripts, programmes et dessins de l'exercice 4, y compris la lettre A/B de la partie A question 2) ont été traitées par la méthode, avec les réponses déductibles du texte (exercice 4 partie B : A = 6, « avancer de 50 pas », « tourner de 60 degrés ») ; aucune valeur non lisible dans le texte n'a été inventée (voir la revue).
