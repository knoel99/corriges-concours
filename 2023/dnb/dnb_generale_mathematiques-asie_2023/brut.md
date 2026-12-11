# DNB Générale — Mathématiques — Asie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centre Asie (code 23GENMATAA1) : durée 2 h 00, 100 points, sujet de 7 pages constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Toutes les réponses doivent être justifiées, sauf indication contraire.

- **Exercice 1 (22 points)** — géométrie dans le plan : théorème de Pythagore, théorème de Thalès, aires d'un triangle et d'un trapèze, proportionnalité et budget (un centre de loisirs partage son espace extérieur triangulaire entre un potager et une zone de jeux) ;
- **Exercice 2 (18 points)** — questionnaire à choix multiple de 6 questions : probabilité, coefficient multiplicateur d'une augmentation de 25 %, transformation du plan, nature d'une fonction, conversion d'une année-lumière en mètres, trigonométrie dans un triangle rectangle ;
- **Exercice 3 (20 points)** — programme de calcul et fonction associée $f(x) = 10x^2$ (calcul littéral, antécédents lus sur un graphique, feuille de calcul, valeur exacte) ;
- **Exercice 4 (16 points)** — programmation par blocs avec un lutin (coordonnées après un script, construction d'un carré, tracé d'une figure à l'échelle 1 cm pour 20 pas, frises) ;
- **Exercice 5 (24 points)** — problème concret sur la vente de pots de glace (moyenne statistique, pourcentage et recette, volume d'une boule de glace, nombre de boules dans un bac de 10 L).

**24 questions** sont traitées ci-dessous, dans la numérotation de chaque exercice.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (schéma de l'exercice 1, figures de l'exercice 2, courbe et tableau de l'exercice 3, blocs, frises et script de l'exercice 4) sont des images non lisibles. Toutes les données chiffrées utiles figurent en texte ; pour l'exercice 4, seule la méthode est donnée et aucune valeur lue seulement sur une image n'est inventée (limites détaillées dans la revue).

## Exercice 1 (22 points) — potager et zone de jeux

D'après les données du texte : les points C, E et D sont alignés (dans cet ordre) et les points C, F et G sont alignés ; les droites (EF) et (DG) sont parallèles ; les droites (DG) et (CD) sont perpendiculaires ; $CE = 30$ m, $ED = 10$ m et $DG = 24$ m. Le triangle CDG est donc rectangle en D, E appartient au segment [CD], F appartient au segment [CG], et (EF) est parallèle à (DG).

### Q1
#### Solution
Les points C, E et D sont alignés avec E entre C et D, donc :

$$CD = CE + ED$$

$$CD = 30 + 10$$

$$\boxed{CD = 40\ \text{m}}$$

### Q2
#### Solution
Le triangle CDG est rectangle en D (car (DG) ⊥ (CD)). D'après le théorème de Pythagore :

$$CG^2 = CD^2 + DG^2$$

$$CG^2 = 40^2 + 24^2$$

$$CG^2 = 1600 + 576$$

$$CG^2 = 2176$$

$$CG = \sqrt{2176} = 8\sqrt{34}$$

$$CG \approx 46{,}6$$

$$\boxed{CG \approx 46{,}6\ \text{m}}$$

(arrondi au dixième de mètre près, comme demandé).

### Q3
#### Solution
Dans le triangle CDG, E ∈ [CD], F ∈ [CG] et (EF) ∥ (DG) : d'après le théorème de Thalès,

$$\frac{CE}{CD} = \frac{EF}{DG}$$

Or $CE = 30$ m et $CD = 40$ m (question 1), donc :

$$\frac{CE}{CD} = \frac{30}{40}$$

$$\frac{CE}{CD} = \frac{3}{4}$$

$$EF = DG \times \frac{CE}{CD}$$

$$EF = 24 \times \frac{3}{4}$$

$$\boxed{EF = 18\ \text{m}}$$

La clôture doit donc mesurer **18 m**.

### Q4
#### Solution
La zone de jeux est le triangle EFC. Comme (EF) ∥ (DG) et (DG) ⊥ (CD), la droite (EF) est perpendiculaire à (CD) ; le triangle EFC est donc rectangle en E. Son aire vaut :

$$\mathcal{A} = \frac{EC \times EF}{2}$$

$$\mathcal{A} = \frac{30 \times 18}{2}$$

$$\boxed{\mathcal{A} = 270\ \text{m}^2}$$

Chaque sac de 5 kg couvre environ 140 m² :

$$\frac{270}{140} \approx 1{,}93$$

Un seul sac ne suffit pas (140 m² < 270 m²) : il faut acheter **2 sacs**. Le budget à prévoir est :

$$2 \times 22{,}90 = 45{,}80$$

$$\boxed{\text{Budget} = 45{,}80\ \text{€}}$$

### Q5
#### Solution
Le potager est le quadrilatère DEFG. Ses côtés (EF) et (DG) sont parallèles, et ED est perpendiculaire à ces deux droites (E et D appartiennent à (CD), perpendiculaire à (DG), et (EF) ∥ (DG)) : DEFG est un trapèze de bases EF et DG et de hauteur ED. Son aire vaut :

$$\mathcal{A}_{\text{potager}} = \frac{EF + DG}{2} \times ED$$

$$\mathcal{A}_{\text{potager}} = \frac{18 + 24}{2} \times 10$$

$$\mathcal{A}_{\text{potager}} = 21 \times 10$$

$$\mathcal{A}_{\text{potager}} = 210\ \text{m}^2$$

L'aire de la zone de jeux vaut 270 m² (question 4). Comme

$$210 < 270$$

**la directrice a tort** : la surface du potager (210 m²) est inférieure à celle de la zone de jeux (270 m²).

(Vérification : l'aire totale du triangle CDG vaut $\frac{CD \times DG}{2} = \frac{40 \times 24}{2} = 480$ m², et $210 + 270 = 480$ m².)

## Exercice 2 (18 points) — questionnaire à choix multiple

Aucune justification n'est demandée ; on indique néanmoins la raison de chaque réponse. Une seule réponse est exacte par question.

### Q1
#### Solution
Le sac contient $2 + 3 + 3 = 8$ billes, indiscernables au toucher donc équiprobables. La probabilité de tirer une bille rouge vaut :

$$P = \frac{2}{8}$$

$$P = \frac{1}{4}$$

**Réponse B.**

$$\boxed{P(\text{rouge}) = \frac{1}{4}}$$

### Q2
#### Solution
Augmenter un prix de 25 %, c'est le multiplier par :

$$1 + \frac{25}{100}$$

$$1 + \frac{25}{100} = 1{,}25$$

**Réponse A.**

$$\boxed{\text{Coefficient multiplicateur} = 1{,}25}$$

### Q3
#### Solution
Le triangle ② est l'image du triangle ① par une homothétie de centre D : D, un sommet de ① et le sommet image de ② sont alignés, le triangle ② est situé de l'autre côté de D et est agrandi, ce qui correspond à un rapport négatif. C'est l'homothétie de centre D et de rapport −3.

**Réponse B.**

### Q4
#### Solution
$f(x) = -9 - 7x = -7x - 9$ s'écrit sous la forme $f(x) = ax + b$ avec $a = -7$ et $b = -9$ : c'est une **fonction affine**. Elle n'est pas linéaire car $f(0) = -9 \neq 0$.

**Réponse A.**

### Q5
#### Solution
Une année-lumière vaut environ 9 461 milliards de kilomètres, soit :

$$9\,461 \times 10^9\ \text{km} = 9{,}461 \times 10^{12}\ \text{km}$$

Comme $1$ km $= 10^3$ m :

$$9{,}461 \times 10^{12} \times 10^3 = 9{,}461 \times 10^{15}\ \text{m}$$

**Réponse A.**

$$\boxed{9{,}461 \times 10^{15}\ \text{m}}$$

### Q6
#### Solution
Dans le triangle ABC rectangle en B (figure), le côté [AC], de longueur 5 cm, est l'hypoténuse et l'angle $\widehat{A}$ vaut 30°. Le côté [AB] est adjacent à l'angle A, donc :

$$\cos 30° = \frac{AB}{AC}$$

$$AB = AC \times \cos 30°$$

$$AB = 5 \times \cos 30°$$

**Réponse B.**

## Exercice 3 (20 points) — programme de calcul

Le programme de calcul : partir d'un nombre $x$ ; calculer son carré ; multiplier par 5 ; ajouter 4 ; multiplier par 2 ; enlever 8.

**Partie A**

### Q1
#### Solution
Pour $x = 3$, on déroule le programme étape par étape :

$$3^2 = 9$$

$$9 \times 5 = 45$$

$$45 + 4 = 49$$

$$49 \times 2 = 98$$

$$98 - 8 = 90$$

$$\boxed{\text{Résultat} = 90}$$

### Q2
#### Solution
Pour $x = 2$ : $2^2 = 4$, puis $4 \times 5 = 20$, $20 + 4 = 24$, $24 \times 2 = 48$, $48 - 8 = 40$.

Pour $x = -2$ : $(-2)^2 = 4$, et la suite des calculs est alors identique à la précédente, donc le résultat vaut aussi 40.

$$\boxed{\text{Les deux élèves obtiennent le même résultat : } 40}$$

Ils obtiennent le même résultat car le programme ne fait intervenir le nombre de départ que par son carré, et $(-2)^2 = 2^2$.

### Q3
#### Solution
Notons $R(x)$ le résultat du programme pour le nombre de départ $x$. En suivant les étapes :

$$R(x) = 2 \times (5x^2 + 4) - 8$$

$$R(x) = 10x^2 + 8 - 8$$

$$\boxed{R(x) = 10x^2}$$

**Partie B**

### Q4
#### Solution
Les antécédents de 30 par $f$ sont les abscisses des points de la courbe $\mathcal{C}_f$ dont l'ordonnée vaut 30. Lecture graphique sur la courbe de $f(x) = 10x^2$ :

$$x_1 \approx -1{,}7$$

$$x_2 \approx 1{,}7$$

$$\boxed{\text{Antécédents approchés de 30 : } -1{,}7 \text{ et } 1{,}7}$$

(Cohérent avec la valeur exacte $\pm\sqrt{3} \approx \pm 1{,}73$, question 6.)

### Q5
#### Solution
a. La cellule B2 doit calculer le résultat du programme pour le nombre de départ situé dans la cellule A2 de la même ligne. Comme le résultat vaut $10x^2$ (question 3), la formule entrée dans B2 puis étirée vers le bas est :

`=10*A2^2`

b. D'après la feuille de calcul (nombres de départ proposés au dixième), on compare les résultats obtenus autour de 30 :

$$10 \times 1{,}7^2 = 28{,}9$$

$$10 \times 1{,}8^2 = 32{,}4$$

Les écarts à 30 valent respectivement $1{,}1$ et $2{,}4$ : c'est le nombre de départ **1,7** qui donne le résultat le plus proche de 30.

$$\boxed{x = 1{,}7}$$

### Q6
#### Solution
Le nombre positif cherché vérifie :

$$10x^2 = 30$$

$$x^2 = 3$$

Comme $x$ est positif :

$$\boxed{x = \sqrt{3}}$$

## Exercice 4 (16 points) — programmation par blocs

**Limite de la source** : les blocs 1, 2 et 3, les deux frises et le script de la question 4 sont des images non lisibles dans l'extraction textuelle ; seuls figurent en texte le rappel « s'orienter à 90 » signifie que le lutin est tourné vers la droite » et l'échelle « 1 cm pour 20 pas » (question 3). Aucune valeur lue seulement sur une image n'est inventée ; la méthode de chaque question est donnée ci-dessous (limites détaillées dans la revue).

### Q1
#### Solution
**Méthode** : au clic sur le drapeau vert, le lutin exécute le bloc 1 de haut en bas. Ses coordonnées finales sont celles du bloc de positionnement initial (« aller à x: a y: b », ou « mettre x à a » puis « mettre y à b »), éventuellement suivies des déplacements écrits dans le bloc 1 (« avancer de n pas », « tourner de a° »), à dérouler pas à pas.

**Limite** : les valeurs de $a$ et $b$ (et les éventuels déplacements) sont écrites sur l'image du bloc 1, non lisible dans le texte extrait ; les coordonnées ne sont pas inventées ici.

### Q2
#### Solution
**Méthode** : pour tracer un carré, le lutin doit parcourir 4 segments de même longueur en tournant de 90° à chaque sommet (vers la droite, puisque « s'orienter à 90 » signifie tourné vers la droite). Les lignes 3 et 5 du bloc 2 complètent donc le motif « avancer de la longueur d'un côté » et « tourner de 90° », avec la même longueur de côté que les autres lignes du bloc.

**Limite** : les valeurs exactes à écrire (nombre de pas, angle) figurent sur l'image du bloc 2, non lisible dans le texte extrait.

### Q3
#### Solution
**Méthode** : exécuter le bloc 3 instruction par instruction, en notant à chaque étape la position $(x\,;\,y)$ et la direction du lutin (au départ, vers la droite), puis convertir avec l'échelle de l'énoncé (20 pas = 1 cm) et tracer la figure obtenue en vraie grandeur.

**Limite** : le bloc 3 étant une image non lisible, la figure tracée n'est pas décrite ici (à reproduire sur le sujet original).

### Q4
#### Solution
a. **Méthode** : exécuter le script pas à pas (position, direction, boucles « répéter », appels de blocs) ou y reconnaître le motif répété, prévoir la frise dessinée, puis indiquer le numéro (1 ou 2) de la frise obtenue.

**Limite** : le script et les deux frises sont des images non lisibles dans le texte extrait ; le numéro de la frise n'est pas inventé ici.

b. **Méthode** : pour réaliser la frise qui n'a pas été obtenue, écrire un script qui répète le motif correspondant, par exemple :

```text
quand le drapeau vert est cliqué
aller à x: … y: …
s'orienter à 90
répéter k fois
    [motif de la frise : bloc 2 complété ou bloc 3]
```

en adaptant la position initiale et le nombre $k$ de répétitions à la frise visée.

**Limite** : les frises étant des images non lisibles, les valeurs de $k$ et de la position initiale ne sont pas inventées ici.

## Exercice 5 (24 points) — vente de glaces

### Q1
#### Solution
Nombre total de pots vendus sur les 8 semaines de juillet-août 2022 :

$$453 + 649 + 786 + 854 = 2742$$

$$860 + 1003 + 957 + 838 = 3658$$

$$2742 + 3658 = 6400$$

La période comporte 8 semaines, donc le nombre moyen de pots vendus par semaine vaut :

$$\frac{6400}{8} = 800$$

$$\boxed{\text{Moyenne} = 800\ \text{pots par semaine}}$$

### Q2
#### Solution
Parmi les 6400 pots vendus, 67 % sont des pots à une boule :

$$0{,}67 \times 6400 = 4288$$

Il reste donc :

$$6400 - 4288 = 2112$$

pots à deux boules. La recette totale vaut :

$$4288 \times 2{,}80 = 12\,006{,}40$$

$$2112 \times 3{,}50 = 7392$$

$$12\,006{,}40 + 7392 = 19\,398{,}40$$

$$\boxed{\text{Recette totale} = 19\,398{,}40\ \text{€}}$$

### Q3
#### Solution
a. La cuillère a un diamètre de 4,2 cm, donc chaque boule de glace a un rayon de :

$$r = \frac{4{,}2}{2} = 2{,}1\ \text{cm}$$

Son volume vaut :

$$V = \frac{4}{3} \pi r^3$$

$$V = \frac{4}{3} \pi \times 2{,}1^3$$

$$V = \frac{4}{3} \pi \times 9{,}261$$

$$V = 12{,}348\,\pi$$

$$V \approx 38{,}8$$

$$\boxed{V \approx 39\ \text{cm}^3}$$

b. Un bac contient 10 L de glace, soit :

$$10\ \text{L} = 10\ \text{dm}^3 = 10\,000\ \text{cm}^3$$

Le nombre maximal de boules est la partie entière de :

$$\frac{10\,000}{38{,}8} \approx 257{,}7$$

$$\boxed{257\ \text{boules au maximum}}$$

(258 boules demanderaient environ $258 \times 38{,}8 \approx 10\,008$ cm³, plus que les 10 000 cm³ du bac.)

## Bilan

- **Exercice 1** : alignement → $CD = CE + ED = 40$ m ; Pythagore dans le triangle CDG rectangle en D → $CG = \sqrt{2176} = 8\sqrt{34} \approx 46{,}6$ m ; théorème de Thalès ($(EF) \parallel (DG)$ dans le triangle CDG) → $EF = 24 \times \frac{30}{40} = 18$ m ; zone de jeux = triangle rectangle en E, aire 270 m² → $\frac{270}{140} \approx 1{,}93$ donc 2 sacs de graines → 45,80 € ; potager = trapèze de bases 18 m et 24 m, de hauteur 10 m → 210 m² < 270 m², la directrice a tort (cohérence : $210 + 270 = 480$ m² = aire du triangle CDG).
- **Exercice 2 (QCM)** : probabilité $\frac{2}{8} = \frac{1}{4}$ (réponse B) ; augmenter de 25 % → multiplier par 1,25 (A) ; image de l'autre côté de D et agrandie → homothétie de centre D, rapport −3 (B) ; $f(x) = -7x - 9$ est affine non linéaire (A) ; une année-lumière = $9{,}461 \times 10^{15}$ m (A) ; $AB = 5 \cos 30°$ (B).
- **Exercice 3** : le programme donne $R(x) = 2(5x^2 + 4) - 8 = 10x^2$ ; pour 3 → 90 ; pour 2 et −2 → 40 (même carré) ; antécédents de 30 : lecture graphique $\approx \pm 1{,}7$, valeur exacte $x = \sqrt{3}$ ; feuille de calcul `=10*A2^2`, résultat le plus proche de 30 pour $x = 1{,}7$ (28,9 contre 32,4 pour 1,8).
- **Exercice 4** : exécution pas à pas d'un script de lutin (position, direction, « s'orienter à 90 » = vers la droite, boucles « répéter », échelle 1 cm pour 20 pas) ; un carré s'obtient par 4 côtés égaux et 4 angles de 90°. Limite : blocs, frises et script en images non lisibles → méthode donnée, aucune valeur inventée.
- **Exercice 5** : moyenne = $\frac{6400}{8} = 800$ pots/semaine ; 67 % de 6400 = 4288 pots à 1 boule (2,80 €) et 2112 pots à 2 boules (3,50 €) → recette 19 398,40 € ; volume d'une boule de rayon 2,1 cm : $V = \frac{4}{3}\pi r^3 = 12{,}348\pi \approx 38{,}8 \approx 39$ cm³ ; un bac de 10 L = 10 000 cm³ contient au maximum $\lfloor 10\,000 / 38{,}8 \rfloor = 257$ boules.
- **Limites** : les questions appuyées sur des images non lisibles (figures des exercices 1 et 2, courbe et tableau de l'exercice 3, exercice 4 en entier) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur lue seulement sur une image n'a été inventée (voir la revue).
