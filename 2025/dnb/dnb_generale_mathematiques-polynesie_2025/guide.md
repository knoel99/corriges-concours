# DNB Générale — Mathématiques — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34cbba534bcd91cfbfc07af0f574c439af3d8008#diff-18d37449d643f68430a277d7b97b64d1ba42b3ca76ec682acab223ba9044fc5b) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de Polynésie (code 25GENMATPO1, durée 2 h 00, 100 points, 6 pages). Calculatrice autorisée avec mode examen activé (ou sans mémoire, de « type collège »), dictionnaire interdit. Toutes les réponses doivent être justifiées (sauf pour le QCM de l'exercice 3 et la question 2a de l'exercice 4), et il faut laisser une trace de recherche même si le travail n'est pas terminé.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — statistiques et tableur : lecture d'une feuille de calcul, somme d'une plage (`=SOMME(...)`), proportion, moyenne pondérée, coefficient multiplicateur d'une augmentation en pourcentage ;
- **Exercice 2 (22 points)** — géométrie dans le plan : somme de longueurs, théorème de Pythagore, sinus dans le triangle rectangle, parallélisme, théorème de Thalès, périmètre, relation distance = vitesse × temps ;
- **Exercice 3 (20 points)** — QCM (une seule réponse exacte, aucune justification) : puissance, décomposition en produit de facteurs premiers, aire du rectangle, lecture de figure (expression littérale), translation ;
- **Exercice 4 (20 points)** — programme de calcul et fonction affine : vérification, expression littérale, double distributivité, représentation graphique d'une fonction affine, image, équation du premier degré ;
- **Exercice 5 (18 points)** — partie A : probabilités avec un dé équilibré à 12 faces (équiprobabilité) ; partie B : algorithmique par blocs (type Scratch), variables, nombre aléatoire, affichage.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 24 minutes par exercice en moyenne. L'exercice 3 (QCM) se traite rapidement (environ 10 minutes). L'exercice 4 est entièrement calculable sans figure (sauf la nature des courbes de la Q3a, que l'on caractérise par des points). Dans l'exercice 2, DB sert à calculer AD et le parallélisme permet ensuite d'appliquer le théorème de Thalès. **Questions abordables à ne pas laisser passer** : le QCM de l'exercice 3, tout l'exercice 4, tout l'exercice 5, les Q1 à Q3 de l'exercice 2, les questions de méthode de l'exercice 1 (formule de la cellule H2).

## Exercice 1 (20 points) — statistiques et tableur

Cette partie travaille sur une feuille de calcul donnant la répartition par âge des inscrits à l'escalade. **Rappel de cours** : dans un tableur, `=SOMME(plage)` additionne toutes les cellules de la plage ; une proportion s'obtient en divisant l'effectif favorable par l'effectif total ; pour calculer une moyenne pondérée, on additionne les produits de chaque valeur par son effectif et on divise par l'effectif total ; augmenter une quantité de $t\,\%$ revient à la multiplier par $1 + \frac{t}{100}$.

### Q1
> [!INDICATION]
> Dans le tableau de la feuille de calcul, quelle ligne ou quelle colonne correspond à l'âge 12 ans ?

> [!INDICATION]
> Lis la ligne « Effectif » dans la colonne qui porte l'âge de 12 ans.

#### Solution

L'âge de 12 ans figure en D1. On lit en D2 que **8 élèves** de 12 ans sont inscrits à l'escalade.

### Q2
> [!INDICATION]
> Le nombre total d'inscrits s'obtient à partir de quels nombres du tableau ?

> [!INDICATION]
> C'est la somme de tous les effectifs par âge.

#### Solution

Le nombre total d'inscrits est la somme de tous les effectifs du tableau :

$$
\begin{aligned}
N &= 1 + 3 + 8 + 12 + 4 + 2\\
&= \boxed{30}.
\end{aligned}
$$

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

Il y a 4 élèves de 14 ans et 2 de 15 ans, soit $4 + 2 = 6$ élèves de 14 ans ou plus. Leur proportion est $\frac{6}{30} = \frac{1}{5}$.

**Oui, le professeur a raison.**

### Q5
> [!INDICATION]
> Pour la somme des âges, combien de fois faut-il compter chaque âge ? Utilise les effectifs de la ligne 2.

> [!INDICATION]
> Calculer la moyenne des âges de cette année, puis la comparer à 13 (moyenne de l'an dernier) : a-t-elle augmenté ?

#### Solution

On multiplie chaque âge par l'effectif correspondant, puis on divise la somme de ces produits par le nombre total d'inscrits.

$$
\begin{aligned}
\bar{a} &= \frac{10 \times 1 + 11 \times 3 + 12 \times 8 + 13 \times 12 + 14 \times 4 + 15 \times 2}{30}\\
&= \frac{381}{30}\\
&= \boxed{12{,}7 \text{ ans}}.
\end{aligned}
$$

**Non, la moyenne a diminué**, puisqu'elle était de 13 ans l'an dernier.

### Q6
> [!INDICATION]
> Une hausse de 10 % : par quel coefficient multiplicateur multiplie-t-on le nombre d'inscrits ?

> [!INDICATION]
> Le nombre cherché est ce coefficient fois le total $N$ de la question 2.

#### Solution

Une hausse de 10 % revient à multiplier par $1 + \frac{10}{100} = 1{,}10$ :

$$
\begin{aligned}
N' &= 1{,}10 \times N\\
&= 1{,}10 \times 30\\
&= \boxed{33}.
\end{aligned}
$$

L'association prévoit donc **33 inscrits** l'année prochaine.

> [!METHODE]
> Coefficient multiplicateur d'une évolution de $t\,\%$ : augmentation → $1 + \frac{t}{100}$, réduction → $1 - \frac{t}{100}$.

## Exercice 2 (22 points) — le jardin botanique

Le jardin botanique est représenté par le quadrilatère ABCD, avec $AB = 500$ m, $BE = 250$ m, $DE = 750$ m, et les segments [AC] et [BD] qui se coupent en E.

**Rappel de cours** — Dans un triangle rectangle, le carré de la longueur de l'hypoténuse est la somme des carrés des longueurs des deux autres côtés. Le sinus d'un angle aigu est le quotient de la longueur du côté opposé par celle de l'hypoténuse. Pour la question 4, on utilisera les angles droits codés, puis le théorème de Thalès. La distance parcourue est $d = v \times t$, où $v$ est la vitesse moyenne.

### Q1
> [!INDICATION]
> Le point E appartient au segment [BD] : comment exprimer DB à partir de DE et EB ?

#### Solution

Comme E appartient au segment [BD], on peut additionner les longueurs DE et EB.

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

$$
\begin{aligned}
AD &= \sqrt{750\,000}\\
&\approx 866{,}03 \text{ m}.
\end{aligned}
$$

**La longueur AD, arrondie au mètre, est $\boxed{866 \text{ m}}$.**

> [!METHODE]
> Pour calculer la longueur d'un côté de l'angle droit, on soustrait du carré de l'hypoténuse le carré du côté connu, puis on prend la racine carrée.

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
> Pour le sinus d'un angle aigu, on divise la longueur du côté opposé par celle de l'hypoténuse. Pour le cosinus, on utilise le côté adjacent à la place du côté opposé.

### Q3b
> [!INDICATION]
> Quel angle usuel a pour sinus $\frac{1}{2}$ ? (On peut aussi utiliser la touche $\sin^{-1}$ de la calculatrice.)

#### Solution

Dans le triangle ABE rectangle en E, l'angle $\widehat{EAB}$ est aigu. Son sinus vaut $0{,}5$ d'après la question 3a. Avec la calculatrice en mode degrés, on obtient

$$
\begin{aligned}
\widehat{EAB} &= \sin^{-1}(0{,}5)\\
&= \boxed{30^\circ}.
\end{aligned}
$$

### Q4a
> [!INDICATION]
> Quels angles droits sont codés aux sommets A et D ?

> [!INDICATION]
> Quelle propriété s'applique à deux droites perpendiculaires à une même droite ?

#### Solution

Les angles droits codés en A et en D indiquent que $(AB) \perp (AD)$ et $(DC) \perp (AD)$. Deux droites perpendiculaires à une même droite sont parallèles. On en déduit que

$$
\boxed{(AB) \parallel (DC)}.
$$

> [!METHODE]
> Sur une figure qui n'est pas à l'échelle, on utilise les codages et les données de l'énoncé. Mesurer des segments sur le dessin ne permet pas de prouver une égalité de rapports.

### Q4b
> [!INDICATION]
> (AB) et (DC) étant parallèles, appliquer le théorème de Thalès dans la configuration de sommet E : quel rapport fait intervenir CD et AB ?

#### Solution

Les points A, E, C sont alignés, de même que B, E, D. D'après la question 4a, $(AB) \parallel (DC)$. On applique donc le **théorème de Thalès** aux triangles EAB et ECD.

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
> La durée obtenue est en secondes. À combien de secondes correspond une heure ?

#### Solution

Le piéton parcourt le périmètre du quadrilatère ABCD :

$$
\begin{aligned}
P &= AB + BC + CD + DA\\
&\approx 500 + 1\,323 + 1\,500 + 866\\
&\approx 4\,189 \text{ m}.
\end{aligned}
$$

La durée vaut la distance divisée par la vitesse moyenne :

$$
\begin{aligned}
t &= \frac{P}{v}\\
&\approx \frac{4\,189}{1{,}1}\\
&\approx 3\,808 \text{ s}.
\end{aligned}
$$

Une heure vaut $3\,600$ s. Comme $3\,808 > 3\,600$, **le tour du jardin prend plus d'une heure**, environ 1 h 3 min 28 s.

> [!PIEGE]
> La vitesse est en mètres par seconde. Pour comparer la durée du tour à une heure, exprime les deux durées dans la même unité.

## Exercice 3 (20 points) — questionnaire à choix multiple

Une seule réponse est exacte par question ; aucune justification n'est demandée. **Rappel de cours** : le carré d'un nombre négatif est positif ; décomposition en produit de facteurs premiers (on divise par les premiers nombres premiers) ; aire d'un rectangle = longueur × largeur ; une translation déplace tous les points dans la même direction, dans le même sens et sur la même distance.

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
> Diviser successivement par 2, puis par 3 et par 5, en répétant chaque division tant qu'elle donne un quotient entier.

> [!INDICATION]
> Écrire le résultat avec des puissances, puis comparer aux quatre propositions.

#### Solution

$$
\begin{aligned}
360 &= 36 \times 10\\
&= (2^2 \times 3^2) \times (2 \times 5)\\
&= \boxed{2^3 \times 3^2 \times 5}.
\end{aligned}
$$

**Réponse D.** Les produits A et B valent aussi 360, mais 9 dans A et 8 dans B ne sont pas premiers. Le produit C vaut 504.

### Q3
> [!INDICATION]
> Aire d'un rectangle = longueur × largeur : isoler la longueur.

#### Solution

$$
\begin{aligned}
L &= \frac{\mathcal{A}}{l}\\
&= \frac{135}{3}\\
&= 45 \text{ cm}.
\end{aligned}
$$

$$
\boxed{\text{Réponse B : 45 cm.}}
$$

### Q4
> [!INDICATION]
> Qu'indiquent les mêmes marques sur les segments [BD] et [DE] ?

> [!INDICATION]
> Les points B, D, E et G sont alignés dans cet ordre. Additionne les longueurs des trois segments successifs.

#### Solution

Les marques indiquent que $DE = BD = x$. On lit aussi $EG = 3$. Ainsi,

$$
\begin{aligned}
BG &= BD + DE + EG\\
&= x + x + 3\\
&= \boxed{2x + 3}.
\end{aligned}
$$

**Réponse D.**

### Q5
> [!INDICATION]
> Pour aller de D à M, combien de colonnes et de lignes faut-il parcourir, et dans quel sens ?

> [!INDICATION]
> Applique le même déplacement à chacun des sommets G, F, H et I.

#### Solution

Pour aller de D à M, on se déplace d'une colonne vers la gauche et de deux lignes vers le bas. Par ce même déplacement, G devient K, F devient B, H devient O et I devient L.

**Réponse C.** L'image de GFHI est le rectangle **KBOL**.

## Exercice 4 (20 points) — programme de calcul et fonction affine

À partir du même nombre de départ, on ajoute 4 d'un côté et on soustrait 2 de l'autre. On multiplie les deux résultats, puis on soustrait le carré du nombre de départ.

**Rappel de cours** : double distributivité $(a+b)(c+d) = ac + ad + bc + bd$ ; une fonction affine $f(x) = ax + b$ a pour courbe représentative une droite de coefficient directeur $a$ et d'ordonnée à l'origine $b$ ; pour résoudre une équation, on isole l'inconnue par des opérations identiques des deux côtés.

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
> Quelles parenthèses faut-il écrire pour multiplier les deux résultats ? Comment note-t-on le carré du nombre de départ ?

#### Solution

Le programme calcule $(x + 4) \times (x - 2)$, puis soustrait $x^2$ :

$$
\boxed{\text{Expression C : } (x + 4) \times (x - 2) - x^2.}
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
> Par quels points remarquables passe cette droite ? Calculer $f(0)$ et $f(4)$.

#### Solution

$f$ est affine : sa représentation graphique est une **droite**, de coefficient directeur $2$ et d'ordonnée à l'origine $-8$.

Elle passe par $(0 ; -8)$ (car $f(0) = -8$) et $(4 ; 0)$ (car $f(4) = 0$).

- La représentation n°1 n'est pas une droite (c'est une courbe) : ce ne peut pas être la courbe de $f$.
- La droite n°2 coupe l'axe des abscisses en $(-4\,; 0)$, alors que la droite représentant $f$ le coupe en $(4\,; 0)$.

C'est donc bien la représentation n°3.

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

**Partie A (questions 1 à 3)** : Tom lance un dé équilibré à 12 faces numérotées de 1 à 12. **Rappel de cours** : si toutes les issues sont équiprobables, $P(\text{événement}) = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$.

### Q1 — Partie A
> [!INDICATION]
> Le dé est équilibré et a 12 faces : combien d'issues, et sont-elles équiprobables ?

#### Solution

Les 12 issues sont **équiprobables** (dé équilibré) et une seule face porte le numéro 4. On obtient donc

$$
\boxed{P(\text{obtenir 4}) = \frac{1}{12}.}
$$

### Q2 — Partie A
> [!INDICATION]
> Quels numéros, entre 1 et 12, sont pairs ? Combien d'issues favorables ?

#### Solution

Les résultats pairs sont 2, 4, 6, 8, 10 et 12 : 6 issues sur 12.

$$
\begin{aligned}
P(\text{nombre pair}) &= \frac{6}{12}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

### Q3 — Partie A
> [!INDICATION]
> Quels numéros entre 1 et 12 sont des multiples de 3 ? Combien d'issues favorables ?

> [!INDICATION]
> Écris $0{,}3$ sous forme de fraction, puis ramène les deux fractions au même dénominateur pour les comparer.

#### Solution

Les multiples de 3 entre 1 et 12 sont 3, 6, 9 et 12 : 4 issues sur 12.

$$
\begin{aligned}
P(\text{multiple de 3}) &= \frac{4}{12}\\
&= \frac{1}{3}\\
&\approx 0{,}333.
\end{aligned}
$$

Comme $\frac{1}{3} = \frac{10}{30}$ et $0{,}3 = \frac{9}{30}$, la probabilité d'obtenir un multiple de 3 est strictement supérieure à $0{,}3$. **Oui, Tom a raison.**

> [!PIEGE]
> Si deux fractions ont des dénominateurs différents, la comparaison des seuls numérateurs ne suffit pas.

### Q1 — Partie B (compléter le bloc « Lancer »)
> [!INDICATION]
> À la ligne 1, on définit le bloc « Lancer ». Quelles sont les valeurs minimale et maximale que peut prendre chacun des deux dés ?

> [!INDICATION]
> Quelles variables faut-il additionner pour que « Résultat » contienne la somme des deux dés ?

#### Solution

Les lignes 2 et 3 simulent chacune le lancer d'un dé à 12 faces. La ligne 4 enregistre la somme des deux valeurs obtenues.

```text
2  mettre Dé 1 à (nombre aléatoire entre 1 et 12)
3  mettre Dé 2 à (nombre aléatoire entre 1 et 12)
4  mettre Résultat à (Dé 1 + Dé 2)
```

### Q2 — Partie B (lecture du programme)
> [!INDICATION]
> Que vaut la variable « Résultat » à la fin du bloc « Lancer » ? Quel message le programme choisit-il après avoir testé si cette valeur est supérieure à 6 ?

#### Solution

Le programme calcule la somme :

$$
8 + 3 = \boxed{11}
$$

La variable « Résultat » vaut 11. Comme $11 > 6$, la condition est vraie. Le programme affiche **« Gagné ! » pendant 2 secondes**.

## Bilan

**Méthodes à retenir** :

- **Statistiques et tableur (exercice 1)** : somme d'une plage avec `=SOMME(...)` ; proportion = $\frac{\text{favorable}}{\text{total}}$ ; moyenne pondérée = $\frac{\text{somme des produits (valeur} \times \text{effectif)}}{\text{effectif total}}$ ; coefficient multiplicateur d'une évolution de $t\,\%$ : $1 \pm \frac{t}{100}$.
- **Géométrie (exercice 2)** : $DB = DE + EB$ (E sur [BD]) ; Pythagore dans le triangle rectangle en A ; sinus = $\frac{\text{opposé}}{\text{hypoténuse}}$ ; parallélisme de deux droites perpendiculaires à une même droite puis théorème de Thalès ($CD = AB \times \frac{DE}{BE}$) ; durée = $\frac{\text{distance}}{\text{vitesse}}$, avec 1 h = 3 600 s.
- **QCM (exercice 3)** : $(-a)^2 = a^2$ ; décomposition en facteurs premiers ; aire du rectangle ; lecture de figure ; translation (même déplacement pour chaque sommet).
- **Programme de calcul et fonction affine (exercice 4)** : traduire un programme en expression littérale ; double distributivité ; $(x+4)(x-2) - x^2 = 2x - 8$ ; une fonction affine a une droite pour courbe (points $(0 ; -8)$ et $(4 ; 0)$ ici) ; résoudre $2x - 8 = 100$.
- **Probabilités et Scratch (exercice 5)** : équiprobabilité → $P = \frac{\text{favorables}}{\text{total}}$ (dé à 12 faces : $\frac{1}{12}$, $\frac{6}{12}$, $\frac{4}{12}$). Le bloc « Lancer » mémorise la somme des deux tirages dans « Résultat ». Le programme principal compare cette somme à 6 pour choisir le message à afficher.

**Prérequis à revoir** : théorème de Pythagore et trigonométrie dans le triangle rectangle ; perpendicularité, parallélisme et théorème de Thalès ; double distributivité et équations du premier degré ; probabilités sur une expérience équiprobable ; lecture et complétion d'un programme par blocs.

**Questions classiques transposables à d'autres sujets** : Q2 et Q3 de l'exercice 2 (Pythagore, puis sinus), Q4 de l'exercice 2 (parallélisme et théorème de Thalès), Q5 de l'exercice 2 (périmètre et conversion d'unités de durée), Q2b et Q4 de l'exercice 4 (développement et équation), partie A de l'exercice 5 (probabilités sur un dé équilibré).
