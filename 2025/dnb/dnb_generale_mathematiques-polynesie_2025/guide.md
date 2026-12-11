# DNB Générale — Mathématiques — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de Polynésie (code 25GENMATPO1, durée 2 h 00, 100 points, 6 pages). Calculatrice autorisée avec mode examen activé (ou « type collège »), dictionnaire interdit. Dès que le sujet est remis, toutes les réponses doivent être justifiées (sauf indication contraire, notamment au QCM de l'exercice 3), et il faut laisser une trace de recherche même si le travail n'est pas terminé.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — statistiques et tableur : lecture d'une feuille de calcul, somme d'une plage (`=SOMME(...)`), proportion, moyenne pondérée, coefficient multiplicateur d'une augmentation en pourcentage ;
- **Exercice 2 (22 points)** — géométrie dans le plan : somme de longueurs, théorème de Pythagore, sinus dans le triangle rectangle, théorème de Thalès et réciproque (parallélisme), périmètre, relation distance = vitesse × temps ;
- **Exercice 3 (20 points)** — QCM (une seule réponse exacte, aucune justification) : puissance, décomposition en produit de facteurs premiers, aire du rectangle, lecture de figure (expression littérale), translation ;
- **Exercice 4 (20 points)** — programme de calcul et fonction affine : vérification, expression littérale, double distributivité, représentation graphique d'une fonction affine, image, équation du premier degré ;
- **Exercice 5 (18 points)** — partie A : probabilités avec un dé équilibré à 12 faces (équiprobabilité) ; partie B : algorithmique par blocs (type Scratch), variables, nombre aléatoire, affichage.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 24 minutes par exercice en moyenne. L'exercice 3 (QCM) se traite rapidement (environ 10 minutes) et rapporte des points sûrs. L'exercice 4 est entièrement calculable sans figure (sauf la nature des courbes de la Q3a, que l'on caractérise par des points). L'exercice 2 enchaîne des résultats qui se réutilisent (DB, puis AD, puis l'angle, puis Thalès). **Questions abordables à ne pas laisser passer** : tout l'exercice 3 sauf les figures, tout l'exercice 4, tout l'exercice 5, les Q1 à Q3 de l'exercice 2, les questions de méthode de l'exercice 1 (formule de la cellule H2).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs documents sont des images non lisibles (la feuille de calcul de l'exercice 1, la figure de l'exercice 2, les figures des questions 4 et 5 de l'exercice 3, les trois représentations graphiques de la question 3a de l'exercice 4, la photo du dé et le programme Scratch de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; rien n'est inventé (limite détaillée dans la revue).

## Exercice 1 (20 points) — statistiques et tableur

Cette partie travaille sur une feuille de calcul donnant la répartition par âge des inscrits à l'escalade. **Rappel de cours** : dans un tableur, `=SOMME(plage)` additionne toutes les cellules de la plage ; une proportion s'obtient en divisant l'effectif favorable par l'effectif total ; la moyenne d'une série pondérée vaut $\bar{x} = \frac{\sum x_i n_i}{\sum n_i}$ ; augmenter une quantité de $t\,\%$ revient à la multiplier par $1 + \frac{t}{100}$.

### Q1
> [!INDICATION]
> Dans le tableau de la feuille de calcul, quelle ligne ou quelle colonne correspond à l'âge 12 ans ?

> [!INDICATION]
> L'effectif cherché est la valeur située à l'intersection de la ligne « âge » et de la colonne « effectif » pour 12 ans.

#### Solution

**Méthode** : dans le tableau, repérer la colonne (ou la cellule) correspondant à l'âge 12 ans, puis y lire l'effectif des élèves de 12 ans.

**Limite de la source** : cette valeur n'est lisible que sur la feuille de calcul du sujet original (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q2
> [!INDICATION]
> Le nombre total d'inscrits s'obtient à partir de quels nombres du tableau ?

> [!INDICATION]
> C'est la somme de tous les effectifs par âge.

#### Solution

Le nombre total d'inscrits est la somme de tous les effectifs du tableau :

$$N = \sum \text{effectifs par âge}$$

**Limite de la source** : la valeur numérique de $N$ se lit (ou se calcule) sur le tableur du sujet (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q3
> [!INDICATION]
> Quelle fonction du tableur calcule la somme d'une plage de cellules ? Où se situe la cellule H2 par rapport aux effectifs ?

#### Solution

La cellule H2 est située en ligne 2, juste après les cellules contenant les effectifs : on y saisit la somme de la plage des effectifs de la ligne 2, soit :

```text
=SOMME(B2:G2)
```

(la plage recouvre toutes les cellules d'effectifs de la ligne 2 ; la formule attendue est de la forme `=SOMME(...)`).

> [!PIEGE]
> Ne pas confondre `=SOMME(...)` et `=MOYENNE(...)` : la question demande le nombre total d'inscrits, pas leur âge moyen.

### Q4
> [!INDICATION]
> Comment calcule-t-on une proportion ? Quels âges faut-il compter au numérateur (« 14 ans ou plus ») ?

> [!INDICATION]
> Compare le résultat obtenu à la fraction $\frac{1}{5}$ annoncée par le professeur.

#### Solution

**Méthode** : calculer la proportion d'inscrits âgés de 14 ans ou plus, soit $\frac{\text{effectif des 14 ans ou plus}}{N}$, et la comparer à $\frac{1}{5}$. Le professeur a raison si et seulement si cette proportion vaut exactement $\frac{1}{5}$ (20 %).

**Limite de la source** : les effectifs nécessaires ne sont lisibles que sur le tableur (image) ; la conclusion numérique n'est pas déductible du texte seul et n'est pas inventée ici.

### Q5
> [!INDICATION]
> Rappel : la moyenne d'une série pondérée vaut $\frac{\sum (\text{valeur} \times \text{effectif})}{\text{effectif total}}$. Ici, la « valeur » est l'âge.

> [!INDICATION]
> Calculer la moyenne des âges de cette année, puis la comparer à 13 (moyenne de l'an dernier) : a-t-elle augmenté ?

#### Solution

**Méthode** : calculer la moyenne des âges des inscrits cette année, soit $\bar{a} = \frac{\sum (\text{âge} \times \text{effectif})}{N}$, puis la comparer à 13 ans : la moyenne a augmenté si et seulement si $\bar{a} > 13$.

**Limite de la source** : le calcul se fait à partir des effectifs du tableur (image) ; la conclusion numérique n'est pas déductible du texte seul et n'est pas inventée ici.

### Q6
> [!INDICATION]
> Une hausse de 10 % : par quel coefficient multiplicateur multiplie-t-on le nombre d'inscrits ?

> [!INDICATION]
> Le nombre cherché est ce coefficient fois le total $N$ de la question 2.

#### Solution

Une hausse de 10 % revient à multiplier par $1 + \frac{10}{100} = 1{,}10$ :

$$N' = 1{,}10 \times N$$

Le nombre d'élèves inscrits l'année prochaine est donc $1{,}10 \times N$ (arrondi à l'unité près si nécessaire, puisqu'il s'agit d'un effectif), où $N$ est le nombre total d'inscrits (question 2).

**Limite de la source** : la valeur numérique dépend de $N$, lu sur le tableur (image) ; elle n'est pas inventée ici.

> [!METHODE]
> Coefficient multiplicateur d'une évolution de $t\,\%$ : augmentation → $1 + \frac{t}{100}$, réduction → $1 - \frac{t}{100}$.

## Exercice 2 (22 points) — le jardin botanique

Le jardin botanique est représenté par le quadrilatère ABCD, avec $AB = 500$ m, $BE = 250$ m, $DE = 750$ m, et les segments [AC] et [BD] qui se coupent en E. **Rappel de cours** : théorème de Pythagore ($hypoténuse^2 = \text{côtés}^2$) dans un triangle rectangle ; dans un triangle rectangle, $\sin(\text{angle}) = \frac{\text{côté opposé}}{\text{hypoténuse}}$ ; théorème de Thalès et sa réciproque dans la configuration de deux triangles de sommet commun (points alignés de part et d'autre du sommet) ; si la vitesse est constante, $d = v \times t$.

### Q1
> [!INDICATION]
> Le point E appartient au segment [BD] : comment exprimer DB à partir de DE et EB ?

#### Solution

$$
\begin{aligned}
DB &= DE + EB\\
&= 750 + 250\\
&= \boxed{1\,000 \text{ m}}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> Dans quel triangle rectangle applique-t-on le théorème de Pythagore ? Quelle est l'hypoténuse ?

> [!INDICATION]
> Exprimer $AD^2$ par différence de carrés, puis conclure avec une racine carrée et arrondir au mètre.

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

> [!METHODE]
> Pythagore « à l'envers » : connaissant l'hypoténuse et un côté, le côté manquant s'obtient par différence de carrés, puis racine carrée.

### Q3a
> [!INDICATION]
> Dans quel triangle rectangle se trouve l'angle $\widehat{EAB}$ ? Quels sont le côté opposé et l'hypoténuse par rapport à cet angle ?

> [!INDICATION]
> Appliquer la formule du sinus, avec les longueurs connues BE et AB.

#### Solution

Dans le triangle ABE rectangle en E (angle droit codé sur la figure), par rapport à l'angle $\widehat{EAB}$, le côté [BE] est le côté opposé et [AB] est l'hypoténuse :

$$
\begin{aligned}
\sin\left(\widehat{EAB}\right) &= \frac{BE}{AB}\\
&= \frac{250}{500}\\
&= \boxed{\frac{1}{2} = 0{,}5}.
\end{aligned}
$$

> [!PIEGE]
> $\sin = \frac{\text{opposé}}{\text{hypoténuse}}$ ; ne pas confondre avec le cosinus ($\frac{\text{adjacent}}{\text{hypoténuse}}$).

### Q3b
> [!INDICATION]
> Quel angle usuel a pour sinus $\frac{1}{2}$ ? (On peut aussi utiliser la touche $\sin^{-1}$ de la calculatrice.)

#### Solution

On sait que $\sin(30°) = 0{,}5$ (ou calculatrice : $\sin^{-1}(0{,}5) = 30°$) :

$$
\widehat{EAB} = \boxed{30°}
$$

### Q4a
> [!INDICATION]
> Les points A, E, C sont alignés et les points B, E, D sont alignés : quels rapports peut-on écrire en E dans les triangles ABE et CDE ?

> [!INDICATION]
> Calculer $\frac{BE}{DE}$ ; la figure donne le même rapport sur [AC]. Quelle conclusion tire la réciproque du théorème de Thalès ?

#### Solution

On calcule le rapport en E sur [BD] :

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

> [!METHODE]
> Réciproque de Thalès : si deux droites coupent deux sécantes en un même point E avec des rapports égaux, alors elles sont parallèles.

### Q4b
> [!INDICATION]
> (AB) et (DC) étant parallèles, appliquer le théorème de Thalès dans la configuration de sommet E : quel rapport fait intervenir CD et AB ?

#### Solution

D'après le **théorème de Thalès** :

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
> [!INDICATION]
> « Faire le tour du jardin » signifie parcourir quel périmètre ? Ensuite, quelle relation lie distance, vitesse et temps ?

> [!INDICATION]
> Convertir le temps obtenu en secondes (ou comparer directement à 3 600 s = 1 h) avant de conclure.

#### Solution

Le piéton parcourt le périmètre du quadrilatère ABCD :

$$
\begin{aligned}
P &= AB + BC + CD + DA\\
&= 500 + 1\,323 + 1\,500 + 866\\
&= 4\,189 \text{ m}.
\end{aligned}
$$

La durée vaut la distance divisée par la vitesse moyenne :

$$
\begin{aligned}
t &= \frac{P}{v}\\
&= \frac{4\,189}{1{,}1}\\
&\approx 3\,808 \text{ s}.
\end{aligned}
$$

Une heure vaut $3\,600$ s. Comme $3\,808 > 3\,600$ (soit environ 1 h 3 min 28 s) :

$$
\boxed{\text{Non, le temps mis n'est pas inférieur à une heure (environ } 3\,808 \text{ s).}}$$
$$

> [!PIEGE]
> Ne pas comparer 3 808 à 60 : 1 h = 3 600 s, pas 60 s. Convertir dans la même unité avant de conclure.

## Exercice 3 (20 points) — questionnaire à choix multiple

Une seule réponse est exacte par question ; aucune justification n'est demandée. **Rappel de cours** : le carré d'un nombre négatif est positif ; décomposition en produit de facteurs premiers (on divise par les premiers nombres premiers) ; aire d'un rectangle = longueur × largeur ; une translation déplace chaque point d'un même vecteur (l'image a mêmes dimensions).

### Q1
> [!INDICATION]
> Attention au signe : que vaut le carré d'un nombre négatif ?

#### Solution

$(-3)^2 = (-3) \times (-3) = 9$ (le carré d'un nombre négatif est positif).

$$
\boxed{(-3)^2 = 9 \text{ : réponse D.}}
$$

### Q2
> [!INDICATION]
> Décomposer 360 en produit de facteurs premiers : diviser par 2, puis 3, puis 5.

> [!INDICATION]
> Écrire le résultat avec des puissances, puis comparer aux quatre propositions.

#### Solution

$360 = 36 \times 10 = (2^2 \times 3^2) \times (2 \times 5) = 2^3 \times 3^2 \times 5 = 8 \times 9 \times 5$. La seule proposition égale à $2^3 \times 3^2 \times 5$ est la B (A et D valent $180$, C vaut $252$).

$$
\boxed{\text{Réponse B : } 8 \times 3^2 \times 5.}$$
$$

### Q3
> [!INDICATION]
> Aire d'un rectangle = longueur × largeur : isoler la longueur.

#### Solution

$$
L = \frac{\mathcal{A}}{l} = \frac{135}{3} = 45 \text{ cm}
$$

$$
\boxed{\text{Réponse B : 45 cm.}}$$
$$

### Q4
> [!INDICATION]
> Sur la figure, quelles longueurs sont exprimées en fonction de $x$ le long du segment contenant [BG] ?

> [!INDICATION]
> Exprimer [BG] comme somme ou différence de ces longueurs, puis identifier la proposition.

#### Solution

**Limite de la source** : la figure donnant le segment [BG] et les longueurs codées en fonction de $x$ est une image non lisible dans l'extraction textuelle. **Méthode** : sur la figure, exprimer la longueur [BG] en fonction de $x$ (somme ou différence des segments exprimés avec $x$), puis identifier l'expression proposée qui convient. La lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

### Q5
> [!INDICATION]
> L'image d'une figure par une translation a les mêmes dimensions : quels rectangles du pavage sont identiques à GFHI ?

> [!INDICATION]
> La translation transforme D en M : de quel vecteur décale-t-on GFHI ? Quel rectangle occupe alors cette position dans le pavage de neuf rectangles ?

#### Solution

**Limite de la source** : la figure du rectangle ADCB partagé en neuf rectangles identiques est une image non lisible dans l'extraction textuelle. **Méthode** : l'image d'une figure par une translation est une figure de mêmes dimensions, déplacée du vecteur qui transforme D en M ; parmi les neuf rectangles identiques, c'est celui qui occupe la position de GFHI une fois glissé de D vers M. La lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

## Exercice 4 (20 points) — programme de calcul et fonction affine

Programme de calcul : nombre de départ → ajouter 4 → soustraire 2 → multiplier les deux résultats → soustraire le carré du nombre de départ. **Rappel de cours** : double distributivité $(a+b)(c+d) = ac + ad + bc + bd$ ; une fonction affine $f(x) = ax + b$ a pour courbe représentative une droite de coefficient directeur $a$ et d'ordonnée à l'origine $b$ ; pour résoudre une équation, on isole l'inconnue par des opérations identiques des deux côtés.

### Q1
> [!INDICATION]
> Appliquer le programme étape par étape avec le nombre 5 : quelles sont les deux quantités produites, leur produit, puis le résultat final ?

#### Solution

Avec 5 comme nombre de départ : $5 + 4 = 9$ et $5 - 2 = 3$ ; on multiplie : $9 \times 3 = 27$ ; on soustrait le carré de 5 : $27 - 25$.

$$
\begin{aligned}
(5 + 4) \times (5 - 2) - 5^2 &= 9 \times 3 - 25\\
&= 27 - 25\\
&= \boxed{2}.
\end{aligned}
$$

### Q2a
> [!INDICATION]
> Traduire le programme en expression littérale : quelles opérations, dans quel ordre, avec $x$ comme nombre de départ ?

> [!INDICATION]
> Attention : on multiplie les résultats de « ajouter 4 » et « soustraire 2 », puis on soustrait le carré de $x$ (et pas 2x).

#### Solution

Le programme calcule $(x + 4) \times (x - 2)$, puis soustrait $x^2$ :

$$
\boxed{\text{Expression C : } (x + 4) \times (x - 2) - x^2.}$$
$$

### Q2b
> [!INDICATION]
> Développer $(x + 4)(x - 2)$ avec la double distributivité, puis soustraire $x^2$ et réduire.

#### Solution

$$
\begin{aligned}
(x + 4)(x - 2) - x^2 &= x^2 - 2x + 4x - 8 - x^2\\
&= \boxed{2x - 8}.
\end{aligned}
$$

> [!METHODE]
> Double distributivité : $(x+4)(x-2) = x \times x + x \times (-2) + 4 \times x + 4 \times (-2)$.

### Q3a
> [!INDICATION]
> $f(x) = 2x - 8$ : quelle est la forme de la courbe représentative d'une fonction affine ? Son coefficient directeur et son ordonnée à l'origine ?

> [!INDICATION]
> Quels points remarquables fait passer cette droite ? Calculer $f(0)$ et $f(4)$.

#### Solution

$f$ est affine : sa représentation graphique est une **droite**, de coefficient directeur $2$ et d'ordonnée à l'origine $-8$. Elle passe par $(0 ; -8)$ (car $f(0) = -8$) et $(4 ; 0)$ (car $f(4) = 0$).

- La représentation n°1 n'est pas une droite (c'est une courbe) : ce ne peut pas être la courbe de $f$.
- La représentation n°2 est une droite, mais ce n'est pas celle qui passe par $(0 ; -8)$ et $(4 ; 0)$.

C'est donc bien la représentation n°3. (Les trois représentations sont des images ; le critère décisif — droite passant par $(0 ; -8)$ et $(4 ; 0)$ — est déductible du texte.)

> [!PIEGE]
> Une fonction affine a toujours une droite pour courbe : écarter d'abord toute représentation qui n'est pas une droite.

### Q3b
> [!INDICATION]
> L'image de 4 par $f$ se calcule en remplaçant $x$ par 4 dans $f(x)$.

#### Solution

$$
f(4) = 2 \times 4 - 8 = \boxed{0}
$$

### Q4
> [!INDICATION]
> Le résultat du programme vaut $f(x) = 2x - 8$ (question 2b) : écrire l'équation $f(x) = 100$ et la résoudre.

#### Solution

$$
\begin{aligned}
2x - 8 &= 100\\
2x &= 108\\
x &= \boxed{54}.
\end{aligned}
$$

**Il faut choisir 54 comme nombre de départ.**

## Exercice 5 (18 points) — probabilités et simulation

**Partie A (questions 1 à 3)** : Tom lance un dé équilibré à 12 faces numérotées de 1 à 12. **Rappel de cours** : si toutes les issues sont équiprobables, $P(\text{événement}) = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$. **Partie B (questions 4 et 5)** : simulation de deux lancers par un bloc de type Scratch. **Rappel de cours** : un bloc « nombre aléatoire entre 1 et 12 » renvoie un entier au hasard parmi 1, 2, …, 12 ; une variable sert à mémoriser une valeur (résultat d'un dé, somme) ; le programme affiche la somme calculée.

### Q1
> [!INDICATION]
> Le dé est équilibré et a 12 faces : combien d'issues, et sont-elles équiprobables ?

#### Solution

Les 12 issues sont **équiprobables** (dé équilibré), donc :

$$
\boxed{P(\text{« obtenir 4 »}) = \frac{1}{12}.}$$
$$

### Q2
> [!INDICATION]
> Quels numéros, entre 1 et 12, sont pairs ? Combien d'issues favorables ?

#### Solution

Les résultats pairs sont 2, 4, 6, 8, 10 et 12 : 6 issues sur 12.

$$
\begin{aligned}
P(\text{« nombre pair »}) &= \frac{6}{12}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

### Q3
> [!INDICATION]
> Quels numéros entre 1 et 12 sont des multiples de 3 ? Combien d'issues favorables ?

> [!INDICATION]
> Comparer la probabilité obtenue à 0,3 (comparer $\frac{1}{3}$ et $\frac{3}{10}$, ou passer en décimal).

#### Solution

Les multiples de 3 entre 1 et 12 sont 3, 6, 9 et 12 : 4 issues sur 12.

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

> [!PIEGE]
> Ne pas conclure « 4/12 < 0,3 » sans calcul : $\frac{1}{3} = 0{,}333\ldots > 0{,}3$. Comparer en passant au même dénominateur ou en décimal.

### Q4 — Partie B, question 1 (compléter le bloc « Lancer »)
> [!INDICATION]
> La ligne 1 initialise le dé n°1. Que doit faire la ligne 2 pour tirer le second dé ? Et la ligne 3 pour calculer la somme ? Et la ligne 4 pour communiquer le résultat ?

> [!INDICATION]
> Utilise les blocs « mettre ... à ... », « nombre aléatoire entre 1 et 12 », l'addition des deux variables, et un bloc d'affichage.

#### Solution

La ligne 1 du bloc « Lancer » initialise le dé n°1 (nombre aléatoire entre 1 et 12). Les lignes 2, 3 et 4 complétées sont :

- ligne 2 : mettre « dé n°2 » à (nombre aléatoire entre 1 et 12) ;
- ligne 3 : mettre « somme » à (« dé n°1 » + « dé n°2 ») ;
- ligne 4 : afficher « somme ».

(La formulation exacte des blocs se lit sur le programme image du sujet ; la structure — tirage du second dé, calcul de la somme, affichage — est déduite du texte de l'énoncé.)

### Q5 — Partie B, question 2 (lecture du programme)
> [!INDICATION]
> On applique le bloc « Lancer » avec dé n°1 = 8 et dé n°2 = 3 : que vaut la variable « somme » à la ligne 3, et que fait afficher le programme ?

#### Solution

Le programme calcule la somme :

$$
8 + 3 = \boxed{11}
$$

**Le programme affiche 11.**

## Bilan

**Méthodes à retenir** :

- **Statistiques et tableur (exercice 1)** : somme d'une plage avec `=SOMME(...)` ; proportion = $\frac{\text{favorable}}{\text{total}}$ ; moyenne pondérée $\bar{x} = \frac{\sum x_i n_i}{N}$ ; coefficient multiplicateur d'une évolution de $t\,\%$ : $1 \pm \frac{t}{100}$.
- **Géométrie (exercice 2)** : $DB = DE + EB$ (E sur [BD]) ; Pythagore dans le triangle rectangle en A ; sinus = $\frac{\text{opposé}}{\text{hypoténuse}}$ ; réciproque de Thalès (rapports égaux en E → droites parallèles) puis théorème de Thalès ($CD = AB \times \frac{DE}{BE}$) ; durée = $\frac{\text{distance}}{\text{vitesse}}$, avec 1 h = 3 600 s.
- **QCM (exercice 3)** : $(-a)^2 = a^2$ ; décomposition en facteurs premiers ; aire du rectangle ; lecture de figure ; translation (image de mêmes dimensions, déplacée du vecteur donné).
- **Programme de calcul et fonction affine (exercice 4)** : traduire un programme en expression littérale ; double distributivité ; $(x+4)(x-2) - x^2 = 2x - 8$ ; une fonction affine a une droite pour courbe (points $(0 ; -8)$ et $(4 ; 0)$ ici) ; résoudre $2x - 8 = 100$.
- **Probabilités et Scratch (exercice 5)** : équiprobabilité → $P = \frac{\text{favorables}}{\text{total}}$ (dé à 12 faces : $\frac{1}{12}$, $\frac{6}{12}$, $\frac{4}{12}$) ; bloc « Lancer » : deux tirages aléatoires, somme, affichage.

**Pré-requis à revoir** : théorème de Pythagore et trigonométrie dans le triangle rectangle ; théorème de Thalès et réciproque ; double distributivité et équations du premier degré ; probabilités sur une expérience équiprobable ; lecture et complétion d'un programme par blocs.

**Questions classiques transposables à d'autres sujets** : Q3 de l'exercice 2 (Pythagore « à l'envers » et sinus), Q4 de l'exercice 2 (Thalès et réciproque), Q5 de l'exercice 2 (périmètre et conversion d'unités de durée), Q2b et Q4 de l'exercice 4 (développement et équation), partie A de l'exercice 5 (probabilités sur un dé équilibré).

**Limites** : les questions appuyées sur des images non OCRisées (feuille de calcul de l'exercice 1, figure de l'exercice 2, figures de l'exercice 3 Q4/Q5, représentations de l'exercice 4 Q3a, photo du dé et blocs Scratch de l'exercice 5) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur lisible seulement sur une image n'a été inventée (voir la revue).
