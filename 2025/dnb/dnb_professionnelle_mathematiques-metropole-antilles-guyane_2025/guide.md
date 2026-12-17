# DNB Professionnelle — Mathématiques — Métropole — Antilles-Guyane 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92b9611f9feedf50b05570c2e8224d63c3c8c210#diff-8e02fcca1d5eb08b5e0d87cb6285c073d4afadbe2cbce0f459340c4bb6a79ef1) |

## Présentation du sujet

Diplôme national du brevet (DNB), série professionnelle, épreuve de mathématiques, session 2025, groupement Métropole — Antilles-Guyane (code 25PROMATMEAG1). Durée : 2 h 00 ; barème : 100 points ; sujet de 8 pages, dont les annexes 1 (page 7/8, QCM) et 2 (page 8/8, repère de l'exercice 2) sont à rendre avec la copie. Calculatrice avec mode examen actif (ou « type collège ») autorisée ; dictionnaire interdit. Les exercices sont indépendants et peuvent être traités dans l'ordre de son choix.

**Découpage et notions mobilisées** — cinq exercices, 27 questions au total (Q1 à Q27) :

- **Exercice 1 — QCM** (20 points, Q1 à Q5, réponses sur l'annexe 1) : pourcentage d'une quantité (Q1), puissance (Q2), tableau de proportionnalité (Q3), volume du cube (Q4), équation du premier degré (Q5) ;
- **Exercice 2 — Trajets en train** (22 points, questions 1.a à 2.e du sujet → Q6 à Q13) : remise de 30 % et coefficient multiplicateur, fonction linéaire $f(x) = 80x$ et fonction affine $g$, lecture du repère (annexe 2), image $g(8)$, équation $f(x) = g(x)$ et comparaison de deux tarifs ;
- **Exercice 3 — Destinations** (18 points, Q14 à Q18) : lecture d'un diagramme en barres, somme des effectifs, fréquence, probabilité sur une roue à 8 secteurs de même mesure, équiprobabilité ;
- **Exercice 4 — Valise** (18 points, Q19 à Q22) : comparaison de longueurs, nature du triangle ABC, théorème de Pythagore, arrondi à l'unité, diagonale d'un rectangle ;
- **Exercice 5 — Surpoids** (22 points, Q23 à Q27, algorithme Scratch) : lecture d'un programme (lignes 4 et 5), calcul d'un montant, adaptation d'un programme à un nouveau seuil et un nouveau prix.

**Difficulté et gestion du temps** : 2 h pour 27 questions, soit environ 4 minutes par question en moyenne. Le QCM (exercice 1) se traite rapidement, sans justification. **Questions abordables à ne pas laisser passer** : Q1, Q3, Q4, Q5 (calculs directs), Q6 à Q8, Q10 à Q12 (tarifs), Q16, Q19 à Q22 (Pythagore), Q24, Q26, Q27. **Questions plus délicates** : Q9 (nommer les droites sur l'annexe 2), Q13 (justifier la comparaison), Q14–Q15 (lecture du diagramme), Q17–Q18 (probabilité sur la roue), Q23, Q25 (lecture du programme Scratch).

**Mode d'emploi de ce corrigé** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ouvrir la solution.

## Exercice 1 — QCM (20 points)

Questions 1 à 5 du sujet (annexe 1), numérotées ici Q1 à Q5. Une seule réponse exacte par question, 4 points par bonne réponse.

**Rappel de cours.** $t\ \%$ d'une quantité $x$ se calcule par $x \times \frac{t}{100}$.

Pour un entier $n$ strictement positif, la puissance $a^n$ est un produit de $n$ facteurs égaux à $a$.

Dans un tableau de proportionnalité, le quotient d'une valeur par la valeur correspondante non nulle est constant (coefficient), ou bien on utilise le produit en croix.

Le volume d'un cube de côté $a$ vaut $a^3$. Pour résoudre une équation du premier degré, on regroupe les termes en $x$ d'un côté et les constantes de l'autre.

### Q1
> [!INDICATION]
> « 25 % de 340 » : traduire le pourcentage en multiplication par une fraction sur 100.

> [!INDICATION]
> Repérer dans les quatre propositions celle qui correspond à ce calcul, puis effectuer le calcul.

#### Solution
25 % de 340, c'est 340 multiplié par $\frac{25}{100}$ :
$$340 \times \frac{25}{100}$$
$$340 \times \frac{25}{100} = 85$$
Les autres propositions donnent $340 + \frac{25}{100}$, $340 \times \frac{100}{25} = 1\,360$ et $340 + \frac{100}{25} = 344$.
$$\boxed{340 \times \frac{25}{100} = 85}$$

> [!PIEGE]
> Ne pas confondre « prendre 25 % » (multiplier par $\frac{25}{100}$) et « augmenter de 25 % » (multiplier par $1{,}25$) ; ici il n'y a pas d'augmentation.

### Q2
> [!INDICATION]
> Dans $3^5$, quel nombre donne le facteur à répéter ? Quel nombre indique combien de fois ce facteur apparaît ?

> [!INDICATION]
> Calculer ensuite chaque proposition pour repérer l'égalité.

#### Solution
$3^5$ est un produit de cinq facteurs égaux à 3 :
$$3^5 = 3 \times 3 \times 3 \times 3 \times 3$$
$$3^5 = 243$$
Les autres propositions valent $3+3+3+3+3 = 15$, $3 \times 5 = 15$ et $3 - 5 = -2$.
$$\boxed{3 \times 3 \times 3 \times 3 \times 3 = 243}$$

> [!METHODE]
> Puissance contre somme : $3^5$ n'est ni $3 \times 5$ ni $3+3+3+3+3$ ; compter les facteurs, pas les opérations.

### Q3
> [!INDICATION]
> Dans un tableau de proportionnalité, le coefficient se lit comme le quotient de deux valeurs correspondantes.

> [!INDICATION]
> Appliquer ce coefficient à 19 pour trouver $N$ (ou utiliser le produit en croix).

#### Solution
Le coefficient de proportionnalité vaut $\frac{6}{2} = 3$ :
$$N = 19 \times 3$$
$$\boxed{N = 57}$$

> [!PIEGE]
> Ne pas écrire $N = \frac{19 \times 2}{6}$ (inversion) : c'est $N = \frac{19 \times 6}{2}$.

### Q4
> [!INDICATION]
> Le volume d'un cube de côté $a$ est $a \times a \times a = a^3$, pas $3a$ ni $a^2$.

#### Solution
$$V = 3^3$$
$$V = 3 \times 3 \times 3$$
$$\boxed{V = 27 \text{ cm}^3}$$

> [!PIEGE]
> $3^3 = 27$, pas 9 : le volume n'est pas l'aire de la face ($3^2 = 9$ cm²).

### Q5
> [!INDICATION]
> Regrouper les termes en $x$ d'un côté de l'égalité et les nombres de l'autre.

> [!INDICATION]
> Diviser ensuite les deux membres par le coefficient de $x$.

#### Solution
$$25x + 4 = 108 - x$$
$$25x + x = 108 - 4$$
$$26x = 104$$
$$x = \frac{104}{26}$$
$$\boxed{x = 4}$$

## Exercice 2 — Trajets en train (22 points)

Questions 1.a, 1.b, 1.c, 2.a, 2.b, 2.c, 2.d et 2.e du sujet, numérotées ici Q6 à Q13. Le billet coûte 80 € ; la carte annuelle coûte 49 € et procure 30 % de réduction sur les billets. $f(x) = 80x$ (sans carte) ; $g$ est le montant total payé avec la carte.

**Rappel de cours.** Une remise de $t\ \%$ multiplie le prix par $1 - \frac{t}{100}$ (coefficient multiplicateur $0{,}70$ pour 30 %).

Fonction linéaire $f(x) = ax$ : droite passant par l'origine. Fonction affine $g(x) = ax + b$ : droite d'ordonnée à l'origine $b$ (ici le coût fixe 49 €).

Comparer deux tarifs : résoudre $f(x) = g(x)$ pour trouver le seuil, puis conclure selon les valeurs de $x$.

### Q6
> [!INDICATION]
> Sans carte, chaque billet coûte 80 € : multiplier par 3.

#### Solution
$$3 \times 80$$
$$\boxed{240 \text{ euros}}$$

### Q7
> [!INDICATION]
> 30 % de remise signifie que l'on paie 70 % du prix, soit le prix multiplié par $1 - \frac{30}{100}$.

#### Solution
$$80 \times \left(1 - \frac{30}{100}\right)$$
$$80 \times 0{,}70 = 56$$
$$\boxed{\text{prix du billet après remise : } 56 \text{ euros}}$$

> [!PIEGE]
> 30 % de 80 € vaut 24 € : c'est la remise, pas le prix payé (80 − 24 = 56 €).

### Q8
> [!INDICATION]
> Avec la carte, le coût total = prix de la carte + prix des 3 billets remisés (Q7).

#### Solution
$$49 + 3 \times 56$$
$$49 + 168$$
$$\boxed{217 \text{ euros}}$$

### Q9
> [!INDICATION]
> Quelle fonction s'annule en 0 ? Une droite passant par l'origine correspond à quelle fonction, $f$ ou $g$ ?

> [!INDICATION]
> L'autre droite coupe l'axe des ordonnées en quelle valeur ? (coût fixe de la carte)

#### Solution
$f(0) = 0$ : la droite représentative de $f$ passe par l'origine. La droite de $g$ a pour ordonnée à l'origine 49 (prix de la carte).
**Sur l'annexe 2, inscrire $f$ dans la case du haut et $g$ dans celle du bas.**

> [!METHODE]
> Pour nommer des droites sur un graphique : regarder l'ordonnée à l'origine (0 → fonction linéaire ; sinon fonction affine).

### Q10
> [!INDICATION]
> Avec la carte, le coût se décompose en un coût fixe (la carte) et un coût proportionnel au nombre de billets (56 € l'unité).

#### Solution
Les $x$ billets à 56 € coûtent $56x$ euros. On ajoute une seule fois les 49 € de la carte.
$$\boxed{\text{Choix 1 : } g(x) = 56x + 49}$$

> [!PIEGE]
> Choix 2 oublie la carte ; choix 3 est le tarif sans carte ; choix 4 inverse fixe et proportionnel.

### Q11
> [!INDICATION]
> $g(8)$ est l'image de 8 par $g$ : remplacer $x$ par 8 dans l'expression de Q10.

#### Solution
$$g(8) = 56 \times 8 + 49$$
$$g(8) = 448 + 49$$
$$\boxed{g(8) = 497}$$

### Q12
> [!INDICATION]
> Que représente la valeur calculée à la question précédente ?

#### Solution
Le montant total pour 8 billets, carte comprise, est $g(8)$, calculé en Q11.
$$\boxed{497 \text{ euros}}$$

### Q13
> [!INDICATION]
> Résoudre $f(x) = g(x)$ pour trouver l'abscisse du point d'intersection des deux droites.

> [!INDICATION]
> Le seuil trouvé est-il inférieur à 8 ? Que vaut la différence $f(8) - g(8)$ ? Conclure pour $x > 8$.

#### Solution
Seuil d'égalité :
$$80x = 56x + 49$$
$$24x = 49$$
$$x = \frac{49}{24} \approx 2{,}04$$
Pour $x > \frac{49}{24}$, $g(x) < f(x)$ car $f$ croît plus vite (pente 80 > 56). Elsa achète plus de 8 billets et $8 > 2{,}04$ ; de plus $g(8) = 497 < f(8) = 640$.
$$\boxed{\text{Le tarif avec la carte de réduction est le plus avantageux.}}$$

> [!METHODE]
> Pour comparer deux tarifs affines, repérer le point d'intersection des droites. Ici, son abscisse est comprise entre 2 et 3. Pour 2 billets, le prix sans carte est de 160 € contre 161 € avec la carte. Dès 3 billets, la carte devient avantageuse et chaque billet supplémentaire augmente l'économie de 24 €.

## Exercice 3 — Destinations (18 points)

Questions 1 à 5 du sujet, numérotées ici Q14 à Q18. Roue partagée en 8 secteurs de même mesure (destinations : Ville, Montagne, Mer, Campagne) ; diagramme en barres des tirages effectués sur une semaine.

**Rappel de cours.** Dans un diagramme en barres, la hauteur de chaque barre se lit sur l'axe des ordonnées : c'est l'effectif de la catégorie. La fréquence d'une catégorie = $\frac{\text{effectif de la catégorie}}{\text{effectif total}}$. Sur une roue partagée en secteurs de même mesure, chaque secteur a la même probabilité : $P = \frac{\text{nombre de secteurs favorables}}{\text{nombre total de secteurs}}$.

### Q14
> [!INDICATION]
> Repérer le sommet de la barre « Ville » et suivre la ligne horizontale jusqu'à l'axe des effectifs.

> [!INDICATION]
> Combien y a-t-il d'intervalles entre 40 et 50 ? En déduire la valeur d'une petite graduation.

#### Solution
Entre 40 et 50, les cinq intervalles du diagramme valent chacun 2 tirages. La barre « Ville » atteint la première graduation au-dessus de 40.
$$\boxed{42 \text{ tirages}}$$

### Q15
> [!INDICATION]
> Le nombre total de tirages est la somme des effectifs des quatre barres du diagramme.

#### Solution
La barre « Mer » atteint la première graduation sous 70, soit 68 tirages. On additionne les effectifs de « Ville », « Montagne », « Mer » et « Campagne ».
$$\text{total} = 42 + 55 + 68 + 35$$
$$\boxed{\text{total} = 200 \text{ tirages}}$$

> [!METHODE]
> Effectif total d'une série statistique = somme de tous les effectifs (ici les quatre hauteurs de barres).

### Q16
> [!INDICATION]
> Fréquence de « Montagne » = effectif de la barre « Montagne » divisé par l'effectif total (Q15).

> [!INDICATION]
> Lire le nombre inscrit au-dessus de la barre « Montagne ».

#### Solution
$$\frac{55}{200}$$
$$\frac{55}{200} = 0{,}275$$
$$\boxed{\text{fréquence} = 0{,}275 \text{ soit } 27{,}5\ \%}$$

> [!PIEGE]
> Ne pas confondre fréquence observée (27,5 %, d'après les tirages) et probabilité théorique (question 4) : ce ne sont pas les mêmes nombres.

### Q17
> [!INDICATION]
> La roue a 8 secteurs de même mesure : probabilité d'un secteur = $\frac{1}{8}$. Combien de secteurs portent « Montagne » ?

#### Solution
La roue compte 8 secteurs de même mesure, donc chaque secteur a la probabilité $\frac{1}{8}$. Deux secteurs portent la mention « Montagne ».
$$P(\text{Montagne}) = \frac{2}{8}$$
$$\frac{2}{8} = \frac{1}{4}$$
$$\boxed{P(\text{Montagne}) = 0{,}25 \text{ soit } 25\ \%}$$

> [!METHODE]
> Sur une roue à secteurs de même mesure, compter les secteurs favorables et diviser par le nombre total de secteurs.

### Q18
> [!INDICATION]
> Comparer le nombre de secteurs « Montagne » et « Ville » sur la roue : sont-ils égaux ?

#### Solution
« Montagne » et « Ville » occupent chacune 2 des 8 secteurs équiprobables.
$$P(\text{Ville}) = \frac{2}{8}$$
**Elsa a tort. Les deux destinations ont la même probabilité, soit 25 % chacune.**

> [!PIEGE]
> Ne pas utiliser les fréquences du diagramme (27,5 %…) pour répondre : la question porte sur la roue, donc sur les secteurs.

## Exercice 4 — Valise (18 points)

Questions 1 à 4 du sujet, numérotées ici Q19 à Q22. Bâton de randonnée de longueur réglable, de longueur minimale 48 cm. Valise de hauteur 45 cm (figure) ; fond schématisé par le rectangle ABCD, longueur $L = 45$ cm, largeur $l = 32$ cm.

**Rappel de cours.** Dans un rectangle ABCD, le triangle formé de deux côtés et d'une diagonale (ABC) est rectangle. Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. La plus grande longueur qui tient à plat dans un rectangle est sa diagonale.

### Q19
> [!INDICATION]
> À la verticale, le bâton a besoin d'une hauteur au moins égale à sa longueur minimale (48 cm). Quelle est la hauteur de la valise (figure) ?

#### Solution
$$45 < 48$$
$$\boxed{\text{Non : le bâton ne peut pas être placé à la verticale dans la valise.}}$$

### Q20
> [!INDICATION]
> ABCD est un rectangle : que vaut l'angle ABC ? Quelle est alors la nature du triangle ABC ?

#### Solution
L'angle ABC est droit, donc :
$$\boxed{\text{Le triangle ABC est rectangle (en B).}}$$

### Q21
> [!INDICATION]
> Appliquer le théorème de Pythagore dans le triangle ABC rectangle en B. Sur le schéma, quel côté correspond à la longueur $L$ et lequel correspond à la largeur $l$ ?

> [!INDICATION]
> Arrondir le résultat à l'unité, comme demandé.

#### Solution
$$AC^2 = AB^2 + BC^2$$
Sur le schéma, $AB = 45$ cm et $BC = 32$ cm.
$$AC^2 = 45^2 + 32^2$$
$$AC^2 = 2\,025 + 1\,024$$
$$AC^2 = 3\,049$$
$$AC = \sqrt{3\,049} \approx 55{,}2$$
$$\boxed{AC \approx 55 \text{ cm (arrondi à l'unité)}}$$

> [!PIEGE]
> Ne pas écrire $AC = AB + BC$ ni $AC = \sqrt{AB} + \sqrt{BC}$ : on passe par les carrés des longueurs.

### Q22
> [!INDICATION]
> Dans le fond rectangulaire, la plus grande longueur disponible est la diagonale [AC] (Q21). La comparer à la longueur minimale du bâton.

#### Solution
$$AC \approx 55 \text{ cm} \geq 48 \text{ cm}$$
La longueur minimale du bâton (48 cm) est inférieure à la diagonale du fond (environ 55 cm) :
$$\boxed{\text{Oui : Paul peut placer son bâton dans le fond de la valise, suivant la diagonale [AC].}}$$

> [!METHODE]
> « Le bâton tient-il dans la valise à plat ? » → comparer sa longueur à la diagonale du fond, plus grande longueur disponible.

## Exercice 5 — Surpoids (22 points)

Questions 1 à 5 du sujet, numérotées ici Q23 à Q27. Programme Scratch de 7 lignes calculant la masse en trop et le surcoût d'une valise de cabine de plus de 15 kg. En soute : surcoût au-delà de 23 kg, à 10,70 € par kilogramme supplémentaire.

**Rappel de cours.** Dans ce programme Scratch, le bloc « demander … et attendre » recueille la réponse. Le bloc « mettre … à … » enregistre une valeur dans une variable et le bloc « dire … » affiche un message. Pour adapter un programme à une nouvelle situation, on repère les nombres à changer (seuil et prix unitaire).

### Q23
> [!INDICATION]
> La ligne 5 calcule le surcoût : masse en trop multipliée par un nombre. Ce nombre est le prix d'un kilogramme.

#### Solution
À la ligne 5, le programme multiplie la masse en trop $x$ par $12{,}30$ pour calculer le surcoût. **Chaque kilogramme supplémentaire coûte donc 12,30 €.**

### Q24
> [!INDICATION]
> Comparer le nombre retranché à la masse de la valise avec la limite autorisée en cabine. Que représente alors la variable $x$ ?

#### Solution
$$\text{masse en trop} = \text{masse} - 15$$
$$\boxed{\text{La ligne 4 calcule la masse en trop (en kg).}}$$

> [!METHODE]
> « Masse en trop » = masse totale − seuil (15 kg en cabine, 23 kg en soute).

### Q25
> [!INDICATION]
> Faire tourner le programme à la main pour une valise de 17,50 kg : d'abord la ligne 4 (masse en trop), puis la ligne 5 (montant).

#### Solution
Ligne 4 :
$$17{,}50 - 15$$
$$17{,}50 - 15 = 2{,}50 \text{ kg}$$
Ligne 5 :
$$2{,}50 \times 12{,}30 = 30{,}75$$
**Le montant affiché est de 30,75 €.**

> [!METHODE]
> Exécuter un programme « à la main » : suivre les lignes dans l'ordre en notant la valeur de chaque variable.

### Q26
> [!INDICATION]
> Quelles sont les deux valeurs du programme qui parlent de la cabine (seuil de 15 kg et prix du kg) ? À quelles lignes figurent-elles ?

#### Solution
À la ligne 4, le seuil passe de 15 à 23 kg. À la ligne 5, le prix du kilogramme supplémentaire passe de 12,30 € à 10,70 €.
$$\boxed{\text{Lignes 4 et 5.}}$$

### Q27
> [!INDICATION]
> Garder les noms des variables et les opérations. Quel nombre correspond au seuil de la soute ? Lequel correspond au prix par kilogramme supplémentaire ?

> [!INDICATION]
> Attention : en soute, le surcoût ne s'applique qu'au-delà de 23 kg (« plus de 23 kg »). Que vaut la masse en trop pour 23 kg exactement ?

#### Solution
Les deux lignes modifiées :
- Ligne 4 — `mettre x à (masse - 23)`
- Ligne 5 — `mettre résultat à (x * 10.70)`

Pour une valise en soute pesant 23 kg :
$$23 - 23$$
$$23 - 23 = 0$$
$$\text{surcoût} = 0 \times 10{,}70$$
**Le surcoût est de 0 €**, car la valise ne dépasse pas le seuil de 23 kg.

> [!PIEGE]
> « Plus de 23 kg » signifie strictement supérieur à 23 : une valise de 23 kg exactement ne déclenche aucun surcoût (0 €), et non 10,70 €.

## Bilan

**Méthodes à retenir** :

- **Pourcentages et QCM** : $t\ \%$ de $x$ = $x \times \frac{t}{100}$ ; puissance = produit de facteurs égaux ; proportionnalité = coefficient ou produit en croix ; volume du cube = $a^3$ ; équation du premier degré : isoler $x$ (Q1–Q5).
- **Fonctions et tarifs** : remise de 30 % → × 0,70 ; fonction linéaire (droite par l'origine) contre fonction affine (coût fixe) ; image $g(8)$ ; comparaison de deux tarifs par résolution de $f(x) = g(x)$ puis test de part et d'autre du seuil (Q6–Q13).
- **Statistiques et probabilités** — Pour calculer une fréquence, diviser l'effectif de la catégorie par l'effectif total. Pour une roue à secteurs équiprobables, diviser le nombre de secteurs favorables par le nombre total de secteurs, ici 8 (Q14–Q18).
- **Géométrie** : rectangle → triangle rectangle ; Pythagore $AC^2 = AB^2 + BC^2$ avec l'hypoténuse au carré ; arrondi à l'unité ; la diagonale est la plus grande longueur du fond (Q19–Q22).
- **Scratch** : exécuter un programme ligne par ligne en notant les variables ; ligne 4 = masse en trop (masse − seuil) ; ligne 5 = surcoût (masse en trop × prix du kg) ; adapter = changer le seuil et le prix (lignes 4 et 5) ; « plus de 23 kg » est strict (Q23–Q27).

**Pré-requis à revoir** : pourcentage et coefficient multiplicateur, puissances, tableaux de proportionnalité, volume du cube, équations du premier degré ; fonctions linéaire/affine et lecture graphique ; statistiques (effectifs, fréquences) et probabilités simples ; théorème de Pythagore ; bases de Scratch (variables, affectations et affichage).

**Questions classiques transposables à d'autres sujets** : Q1 (pourcentage), Q2 (puissance), Q3 (proportionnalité), Q5 (équation), Q7 (remise), Q10 (modéliser un tarif affine), Q13 (comparaison de tarifs), Q16 (fréquence), Q17 (probabilité sur une roue), Q21 (Pythagore et arrondi), Q25 (exécution manuelle d'un programme), Q27 (adapter un programme, vérifier le cas du seuil).
