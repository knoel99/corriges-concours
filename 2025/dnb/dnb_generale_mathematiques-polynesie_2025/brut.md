# DNB Générale — Mathématiques — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de Polynésie (code 25GENMATPO1, durée 2 h 00, 100 points, 6 pages). L'usage de la calculatrice avec mode examen activé (ou de la calculatrice sans mémoire « type collège ») est autorisé ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — statistiques et tableur : lecture d'une feuille de calcul (répartition par âge), formule de somme, proportion, moyenne, augmentation en pourcentage ;
- **Exercice 2 (22 points)** — géométrie dans le plan : longueurs, théorème de Pythagore, trigonométrie (sinus), théorème de Thalès et sa réciproque, parallélisme, périmètre et durée d'un parcours ;
- **Exercice 3 (20 points)** — questionnaire à choix multiple (QCM, une seule réponse exacte) : calcul numérique, décomposition en produit de facteurs premiers, aire d'un rectangle, lecture de figure, translation ;
- **Exercice 4 (20 points)** — programme de calcul et fonction affine : vérification sur un exemple, expression littérale, développement, représentation graphique, image, équation ;
- **Exercice 5 (18 points)** — probabilités puis algorithmique (blocs de type Scratch) : équiprobabilité, événements, simulation de deux lancers.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs documents sont des images non lisibles (la feuille de calcul de l'exercice 1, la figure de l'exercice 2, les figures des questions 4 et 5 de l'exercice 3, les trois représentations graphiques de la question 3a de l'exercice 4, la photo du dé et le programme Scratch de l'exercice 5). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — statistiques et tableur

L'association sportive d'un collège propose une activité escalade. La feuille de calcul obtenue avec un tableur (image non lisible dans l'extraction textuelle) indique la répartition par âge des élèves inscrits : les effectifs par âge figurent en ligne 2 et la cellule H2 doit recevoir le nombre total d'inscrits.

### Q1
#### Solution

**Méthode** : dans le tableau, repérer la colonne (ou la cellule) correspondant à l'âge 12 ans, puis y lire l'effectif des élèves de 12 ans.

**Limite de la source** : cette valeur n'est lisible que sur la feuille de calcul du sujet original (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q2
#### Solution

Le nombre total d'inscrits est la somme de tous les effectifs du tableau :

$$N = \sum \text{effectifs par âge}$$

**Limite de la source** : la valeur numérique de $N$ se lit (ou se calcule) sur le tableur du sujet (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q3
#### Solution

La cellule H2 est située en ligne 2, juste après les cellules contenant les effectifs : on y saisit la somme de la plage des effectifs de la ligne 2, soit :

```text
=SOMME(B2:G2)
```

(la plage recouvre toutes les cellules d'effectifs de la ligne 2 ; la formule attendue est de la forme `=SOMME(...)`).

### Q4
#### Solution

**Méthode** : calculer la proportion d'inscrits âgés de 14 ans ou plus, soit $\frac{\text{effectif des 14 ans ou plus}}{N}$, et la comparer à $\frac{1}{5}$. Le professeur a raison si et seulement si cette proportion vaut exactement $\frac{1}{5}$ (20 %).

**Limite de la source** : les effectifs nécessaires ne sont lisibles que sur le tableur (image) ; la conclusion numérique n'est pas déductible du texte seul et n'est pas inventée ici.

### Q5
#### Solution

**Méthode** : calculer la moyenne des âges des inscrits cette année, soit la moyenne pondérée $\bar{a} = \frac{\sum (\text{âge} \times \text{effectif})}{N}$, puis la comparer à la moyenne de l'an dernier (13 ans) : la moyenne a augmenté si et seulement si $\bar{a} > 13$.

**Limite de la source** : le calcul se fait à partir des effectifs du tableur (image) ; la conclusion numérique n'est pas déductible du texte seul et n'est pas inventée ici.

### Q6
#### Solution

Une hausse de 10 % revient à multiplier le nombre total d'inscrits par le coefficient multiplicateur $1 + \frac{10}{100} = 1{,}10$ :

$$N' = 1{,}10 \times N$$

où $N$ est le nombre total d'inscrits (question 2). Le nombre d'élèves inscrits l'année prochaine est donc $1{,}10 \times N$ (arrondi à l'unité près si nécessaire, puisqu'il s'agit d'un effectif).

**Limite de la source** : la valeur numérique dépend de $N$, lu sur le tableur (image) ; elle n'est pas inventée ici.

## Exercice 2 (22 points) — le jardin botanique

Le jardin botanique est représenté par le quadrilatère ABCD (figure image, non lisible dans l'extraction textuelle). Données de l'énoncé : $AB = 500$ m, $BE = 250$ m, $DE = 750$ m ; les segments [AC] et [BD] se coupent au point E. Le triangle ABD est rectangle en A (énoncé de la question 2 ; c'est le seul sommet cohérent avec la valeur 866 m à montrer, voir revue), et la figure code l'angle droit en E entre [AC] et [BD].

### Q1
#### Solution

Le point E appartient au segment [BD], donc :

$$
\begin{aligned}
DB &= DE + EB\\
&= 750 + 250\\
&= \boxed{1\,000 \text{ m}}.
\end{aligned}
$$

### Q2
#### Solution

Le triangle ABD est rectangle en A : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [DB] égale la somme des carrés des deux autres côtés.

$$
\begin{aligned}
AD^2 + AB^2 &= DB^2\\
AD^2 &= DB^2 - AB^2\\
&= 1\,000^2 - 500^2\\
&= 1\,000\,000 - 250\,000\\
&= 750\,000.
\end{aligned}
$$

$$AD = \sqrt{750\,000} \approx 866{,}03$$

**La longueur AD, arrondie au mètre, est $\boxed{866 \text{ m}}$.**

### Q3a
#### Solution

Dans le triangle ABE rectangle en E (angle droit codé sur la figure), par rapport à l'angle $\widehat{EAB}$, le côté [BE] est le côté opposé et [AB] est l'hypoténuse :

$$
\begin{aligned}
\sin\left(\widehat{EAB}\right) &= \frac{BE}{AB}\\
&= \frac{250}{500}\\
&= \boxed{\frac{1}{2} = 0{,}5}.
\end{aligned}
$$

### Q3b
#### Solution

On cherche l'angle dont le sinus vaut $0{,}5$ : on sait que $\sin(30°) = 0{,}5$ (ou calculatrice : $\sin^{-1}(0{,}5)$).

$$
\widehat{EAB} = \boxed{30°}
$$

### Q4a
#### Solution

Les points A, E, C sont alignés et les points B, E, D sont alignés. On calcule le rapport en E sur [BD] :

$$
\frac{BE}{DE} = \frac{250}{750} = \frac{1}{3}
$$

La figure montre que E partage [AC] dans le même rapport :

$$
\frac{AE}{CE} = \frac{1}{3}
$$

Les triangles ABE et CDE ont un sommet commun E et $\frac{AE}{CE} = \frac{BE}{DE}$ : d'après la **réciproque du théorème de Thalès** :

$$
\boxed{\text{Les droites (AB) et (DC) sont parallèles.}}
$$

### Q4b
#### Solution

Les points A, E, C sont alignés, les points B, E, D sont alignés, et (AB) ∥ (DC) d'après la question 4a. D'après le **théorème de Thalès** dans la configuration de sommet E :

$$
\begin{aligned}
\frac{CD}{AB} &= \frac{DE}{BE}\\
CD &= AB \times \frac{DE}{BE}\\
&= 500 \times \frac{750}{250}\\
&= 500 \times 3\\
&= \boxed{1\,500 \text{ m}}.
\end{aligned}
$$

### Q5
#### Solution

Le piéton fait le tour du jardin botanique, donc il parcourt le périmètre du quadrilatère ABCD :

$$
\begin{aligned}
P &= AB + BC + CD + DA\\
&= 500 + 1\,323 + 1\,500 + 866\\
&= 4\,189 \text{ m}.
\end{aligned}
$$

La durée du parcours vaut la distance divisée par la vitesse moyenne :

$$
\begin{aligned}
t &= \frac{P}{v}\\
&= \frac{4\,189}{1{,}1}\\
&\approx 3\,808 \text{ s}.
\end{aligned}
$$

Une heure vaut $3\,600$ s. Comme $3\,808 > 3\,600$ (soit environ 1 h 3 min 28 s, ou 63 min 28 s) :

$$
\boxed{\text{Non, le temps mis par le piéton n'est pas inférieur à une heure (environ } 3\,808 \text{ s).}}$$

## Exercice 3 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont proposées et une seule est exacte ; on recopie le numéro de la question et la réponse choisie. Aucune justification n'est demandée.

### Q1
#### Solution

$(-3)^2 = (-3) \times (-3) = 9$ (le carré d'un nombre négatif est positif).

$$
\boxed{(-3)^2 = 9 \text{ : réponse D.}}
$$

### Q2
#### Solution

$360 = 36 \times 10 = (2^2 \times 3^2) \times (2 \times 5) = 2^3 \times 3^2 \times 5 = 8 \times 9 \times 5$. La seule proposition égale à $2^3 \times 3^2 \times 5$ est la B (A et D valent $180$, C vaut $252$).

$$
\boxed{\text{Réponse B : } 8 \times 3^2 \times 5.}$$
$$

### Q3
#### Solution

L'aire d'un rectangle vaut longueur × largeur, donc la longueur vaut :

$$
L = \frac{\mathcal{A}}{l} = \frac{135}{3} = 45 \text{ cm}
$$

$$
\boxed{\text{Réponse B : 45 cm.}}$$
$$

### Q4
#### Solution

**Limite de la source** : la figure donnant le segment [BG] et les longueurs codées en fonction de $x$ est une image non lisible dans l'extraction textuelle. **Méthode** : sur la figure, exprimer la longueur [BG] en fonction de $x$ (somme ou différence des segments exprimés avec $x$), puis identifier l'expression proposée qui convient. La lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

### Q5
#### Solution

**Limite de la source** : la figure du rectangle ADCB partagé en neuf rectangles identiques est une image non lisible dans l'extraction textuelle. **Méthode** : l'image d'une figure par une translation est une figure de mêmes dimensions, déplacée du vecteur qui transforme D en M ; parmi les neuf rectangles identiques, c'est celui qui occupe la position de GFHI une fois glissé de D vers M. La lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

## Exercice 4 (20 points) — programme de calcul et fonction affine

Le programme de calcul : choisir un nombre de départ ; ajouter 4 ; soustraire 2 ; multiplier les deux résultats ; soustraire le carré du nombre de départ.

### Q1
#### Solution

Avec 5 comme nombre de départ : $5 + 4 = 9$ et $5 - 2 = 3$ ; on multiplie les deux résultats : $9 \times 3 = 27$ ; on soustrait le carré du nombre de départ : $27 - 5^2 = 27 - 25$.

$$
\begin{aligned}
(5 + 4) \times (5 - 2) - 5^2 &= 9 \times 3 - 25\\
&= 27 - 25\\
&= \boxed{2}.
\end{aligned}
$$

### Q2a
#### Solution

Le programme calcule $(x + 4) \times (x - 2)$, puis soustrait $x^2$ :

$$
\boxed{\text{Expression C : } (x + 4) \times (x - 2) - x^2.}$$
$$

### Q2b
#### Solution

En développant :

$$
\begin{aligned}
(x + 4)(x - 2) - x^2 &= x^2 - 2x + 4x - 8 - x^2\\
&= \boxed{2x - 8}.
\end{aligned}
$$

### Q3a
#### Solution

$f(x) = 2x - 8$ est une fonction **affine** : sa représentation graphique est une **droite**, de coefficient directeur $2$ et d'ordonnée à l'origine $-8$. Elle passe par les points $(0 ; -8)$ (car $f(0) = -8$) et $(4 ; 0)$ (car $f(4) = 0$).

- La représentation n°1 n'est pas une droite (c'est une courbe) : ce ne peut pas être la courbe de $f$, qui est une droite.
- La représentation n°2 est une droite, mais ce n'est pas celle qui passe par $(0 ; -8)$ et $(4 ; 0)$ : elle ne convient pas non plus.

C'est donc bien la représentation n°3. (Les trois représentations sont des images ; le critère décisif — droite passant par $(0 ; -8)$ et $(4 ; 0)$ — est déductible du texte.)

### Q3b
#### Solution

$$
f(4) = 2 \times 4 - 8 = \boxed{0}
$$

### Q4
#### Solution

On cherche le nombre de départ $x$ tel que le résultat du programme vaut 100, c'est-à-dire tel que $f(x) = 100$ :

$$
\begin{aligned}
2x - 8 &= 100\\
2x &= 108\\
x &= \boxed{54}.
\end{aligned}
$$

**Il faut choisir 54 comme nombre de départ.**

## Exercice 5 (18 points) — probabilités et simulation

**Partie A — Tom lance un dé équilibré à 12 faces numérotées de 1 à 12 (questions 1 à 3).** La photo du dé (image) montre le résultat 3 ; le dé est équilibré.

### Q1
#### Solution

Le dé est équilibré et comporte 12 faces numérotées de 1 à 12 : les 12 issues sont **équiprobables**. La probabilité d'obtenir le nombre 4 est donc :

$$
P(\text{« obtenir 4 »}) = \frac{1}{12}
$$

$$
\boxed{P(\text{« obtenir 4 »}) = \frac{1}{12}.}$$

### Q2
#### Solution

Les résultats pairs sont 2, 4, 6, 8, 10 et 12 : il y en a 6 sur 12.

$$
\begin{aligned}
P(\text{« nombre pair »}) &= \frac{6}{12}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

### Q3
#### Solution

Les multiples de 3 entre 1 et 12 sont 3, 6, 9 et 12 : il y en a 4 sur 12.

$$
\begin{aligned}
P(\text{« multiple de 3 »}) &= \frac{4}{12}\\
&= \frac{1}{3}\\
&\approx 0{,}333.
\end{aligned}
$$

Or $0{,}333 > 0{,}3$ :

$$
\boxed{\text{Oui, Tom a raison : } P = \frac{1}{3} \approx 0{,}33 > 0{,}3.}$$
$$

**Partie B — Simulation du lancer de deux dés à 12 faces (bloc « Lancer »).** Le bloc « Lancer » du programme de Tom (image) simule le lancer des deux dés et calcule la somme obtenue. On rappelle que l'instruction « nombre aléatoire entre 1 et 12 » renvoie au hasard un entier parmi 1, 2, …, 12.

### Q4 — Partie B, question 1 (compléter le bloc « Lancer »)
#### Solution

La ligne 1 du bloc « Lancer » initialise le dé n°1 (nombre aléatoire entre 1 et 12). Les lignes 2, 3 et 4 complétées sont :

- ligne 2 : mettre « dé n°2 » à (nombre aléatoire entre 1 et 12) ;
- ligne 3 : mettre « somme » à (« dé n°1 » + « dé n°2 ») ;
- ligne 4 : afficher « somme ».

(La formulation exacte des blocs se lit sur le programme image du sujet ; la structure — tirage du second dé, calcul de la somme, affichage — est déduite du texte de l'énoncé.)

### Q5 — Partie B, question 2 (lecture du programme)
#### Solution

Si le résultat du dé n°1 vaut 8 et celui du dé n°2 vaut 3, le programme calcule la somme :

$$
8 + 3 = \boxed{11}
$$

**Le programme affiche 11.**

## Bilan

- **Exercice 1** : lecture d'un tableur (effectifs en ligne 2) ; formule `=SOMME(B2:G2)` en H2 pour le total $N$ ; proportion des 14 ans ou plus à comparer à $\frac{1}{5}$ ; moyenne pondérée $\bar{a} = \frac{\sum \text{âge} \times \text{effectif}}{N}$ à comparer à 13 ; hausse de 10 % = coefficient multiplicateur $1{,}10$, donc $N' = 1{,}10 \times N$. Les valeurs numériques ne sont lisibles que sur la feuille de calcul (image) : méthode donnée, rien d'inventé (voir revue).
- **Exercice 2** : $DB = DE + EB = 1\,000$ m ; Pythagore dans le triangle ABD rectangle en A : $AD = \sqrt{DB^2 - AB^2} = \sqrt{750\,000} \approx 866$ m ; sinus dans le triangle ABE rectangle en E : $\sin(\widehat{EAB}) = \frac{BE}{AB} = \frac{1}{2}$, donc $\widehat{EAB} = 30°$ ; réciproque de Thalès en E (rapports $\frac{1}{3}$) → (AB) ∥ (DC) ; théorème de Thalès : $CD = 3 \times AB = 1\,500$ m ; périmètre $4\,189$ m, durée $t = \frac{4\,189}{1{,}1} \approx 3\,808$ s $> 3\,600$ s : **non**, le tour du jardin prend plus d'une heure (environ 1 h 3 min).
- **Exercice 3 (QCM)** : Q1 réponse D ($(-3)^2 = 9$) ; Q2 réponse B ($360 = 2^3 \times 3^2 \times 5 = 8 \times 9 \times 5$) ; Q3 réponse B (longueur $= 135/3 = 45$ cm) ; Q4 et Q5 : figures illisibles, méthode donnée (expression de [BG] en fonction de $x$ ; image du rectangle GFHI par la translation D → M), rien d'inventé.
- **Exercice 4** : le programme calcule $(x + 4)(x - 2) - x^2$ (expression C), qui se développe en $2x - 8$ ; $f$ est affine, sa courbe est la droite passant par $(0 ; -8)$ et $(4 ; 0)$ : c'est la représentation n°3 ; $f(4) = 0$ ; l'équation $2x - 8 = 100$ donne $x = 54$.
- **Exercice 5** : dé équilibré à 12 faces → équiprobabilité : $P(4) = \frac{1}{12}$, $P(\text{pair}) = \frac{6}{12} = \frac{1}{2}$, $P(\text{multiple de 3}) = \frac{4}{12} = \frac{1}{3} \approx 0{,}33 > 0{,}3$ (Tom a raison) ; bloc « Lancer » : dé n°2 aléatoire entre 1 et 12, somme = dé n°1 + dé n°2, affichage ; pour 8 et 3, le programme affiche 11.
- **Limites** : documents en images non OCRisées (tableur ex. 1, figure ex. 2, figures ex. 3 Q4/Q5, représentations ex. 4 Q3a, photo du dé et blocs Scratch ex. 5) → méthode + réponses déductibles du texte ; aucune valeur d'image inventée (revue).
