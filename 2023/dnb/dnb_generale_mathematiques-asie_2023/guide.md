# DNB Générale — Mathématiques — Asie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centre Asie (code 23GENMATAA1) : durée 2 h 00, 100 points, sujet de 7 pages constitué de **cinq exercices indépendants**, à traiter dans l'ordre de son choix. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Toutes les réponses doivent être justifiées, sauf indication contraire (c'est le cas du QCM de l'exercice 2 et de tout l'exercice 4).

**Découpage et notions mobilisées** — 24 questions au total :

- **Exercice 1 (22 points, Q1 à Q5)** — géométrie dans le plan : théorème de Pythagore, théorème de Thalès, aires (triangle rectangle, trapèze), division et partie entière (achat de sacs de graines) ;
- **Exercice 2 (18 points, Q1 à Q6)** — QCM sans justification : probabilité en situation d'équiprobabilité, coefficient multiplicateur d'une augmentation, homothétie (rapport négatif), fonction affine ou linéaire, écriture scientifique et conversion km → m, cosinus dans un triangle rectangle ;
- **Exercice 3 (20 points, Q1 à Q6, parties A et B)** — programme de calcul, calcul littéral menant à $f(x) = 10x^2$, lecture graphique d'antécédents, formule de tableur, résolution de $x^2 = 3$ ;
- **Exercice 4 (16 points, Q1 à Q4)** — algorithmique par blocs avec un lutin : coordonnées après un script, compléments pour tracer un carré, tracé à l'échelle 1 cm pour 20 pas, frises ;
- **Exercice 5 (24 points, Q1 à Q3)** — statistiques et grandeurs composées : moyenne, pourcentage et recette, volume d'une boule $V = \frac{4}{3}\pi r^3$, conversion L/cm³ et partie entière.

**Difficulté et gestion du temps** : 2 h pour 24 questions, soit environ 5 minutes par question en moyenne. Questions rapides à ne pas manquer : le QCM de l'exercice 2 (aucune justification demandée), l'exercice 4 (énoncé sans justification), l'exercice 1 Q1–Q3 (calculs directs) et l'exercice 5 Q1–Q2 (moyenne et pourcentage). Garder du temps pour l'exercice 3 (calcul littéral puis équation) et l'exercice 5 Q3 (volume d'une boule, conversions).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (schéma de l'exercice 1, figures de l'exercice 2, courbe et tableau de l'exercice 3, blocs, frises et script de l'exercice 4) sont des images non lisibles. Toutes les données chiffrées utiles figurent en texte ; pour l'exercice 4, seule la méthode est donnée et aucune valeur lue seulement sur une image n'est inventée (limites détaillées dans la revue).

## Exercice 1 (22 points) — potager et zone de jeux

Cette partie enchaîne une configuration de Thalès dans un triangle rectangle : Pythagore (Q2), Thalès (Q3), puis aires (Q4–Q5) et un petit problème de budget (Q4). D'après les données du texte : C, E, D alignés (dans cet ordre) ; C, F, G alignés ; (EF) ∥ (DG) ; (DG) ⊥ (CD) ; $CE = 30$ m, $ED = 10$ m, $DG = 24$ m.

**Rappel de cours.** Dans un triangle rectangle en D, le théorème de Pythagore s'écrit $CG^2 = CD^2 + DG^2$. Théorème de Thalès : si E ∈ [CD], F ∈ [CG] et (EF) ∥ (DG), alors $\frac{CE}{CD} = \frac{CF}{CG} = \frac{EF}{DG}$. Aire d'un triangle rectangle : $\frac{\text{côté} \times \text{côté de l'angle droit}}{2}$. Aire d'un trapèze : $\frac{\text{petite base} + \text{grande base}}{2} \times \text{hauteur}$.

### Q1
> [!INDICATION]
> Quels points sont alignés, et dans quel ordre ? Comment obtient-on la longueur CD à partir de CE et ED ?

#### Solution
Les points C, E et D sont alignés avec E entre C et D, donc :

$$CD = CE + ED$$

$$CD = 30 + 10$$

$$\boxed{CD = 40\ \text{m}}$$

### Q2
> [!INDICATION]
> Dans quel triangle le triangle CDG est-il rectangle ? Quelles longueurs connaît-on déjà ?

> [!INDICATION]
> Appliquer le théorème de Pythagore, simplifier $\sqrt{2176}$, puis arrondir au dixième de mètre.

#### Solution
Le triangle CDG est rectangle en D (car (DG) ⊥ (CD)). D'après le théorème de Pythagore :

$$CG^2 = CD^2 + DG^2$$

$$CG^2 = 40^2 + 24^2$$

$$CG^2 = 1600 + 576$$

$$CG^2 = 2176$$

$$CG = \sqrt{2176} = 8\sqrt{34}$$

$$CG \approx 46{,}6$$

$$\boxed{CG \approx 46{,}6\ \text{m}}$$

> [!METHODE]
> $2176 = 64 \times 34$, donc $\sqrt{2176} = 8\sqrt{34}$ : chercher un carré parfait diviseur évite la calculatrice.

### Q3
> [!INDICATION]
> Quelle configuration reconnaît-on (deux droites parallèles dans un triangle) ? Quel théorème donne un rapport entre EF et DG ?

> [!INDICATION]
> Calculer d'abord la fraction $\frac{CE}{CD}$, puis en déduire EF.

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

> [!PIEGE]
> Le rapport de Thalès utilise CE (distance du sommet C au point E), pas ED : $\frac{EF}{DG} = \frac{CE}{CD}$, pas $\frac{ED}{CD}$.

### Q4
> [!INDICATION]
> Quelle est la forme de la zone de jeux ? Est-ce un triangle rectangle ? Quelle est son aire ?

> [!INDICATION]
> Combien de sacs de 140 m² faut-il pour couvrir 270 m² ? Que vaut le budget total ?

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

> [!PIEGE]
> $270/140 \approx 1{,}93$ ne signifie pas « 1,93 sac » : on ne peut pas acheter une fraction de sac, il faut prendre la partie entière supérieure, soit 2 sacs.

### Q5
> [!INDICATION]
> Quelle est la forme du potager DEFG ? Quelles sont ses deux bases parallèles et sa hauteur ?

> [!INDICATION]
> Calculer l'aire du potager, comparer avec l'aire de la zone de jeux (question 4), conclure.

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

> [!METHODE]
> Pour comparer deux aires disjointes qui pavent une figure, on peut aussi calculer l'aire de la figure totale et la retrancher : ici, potager = triangle CDG − zone de jeux = 480 − 270 = 210 m².

## Exercice 2 (18 points) — questionnaire à choix multiple

Aucune justification n'est demandée : recopier le numéro de la question et la lettre de la réponse. **Rappel de cours** : probabilité = $\frac{\text{effectif favorable}}{\text{effectif total}}$ en équiprobabilité ; augmenter de $t\%$ revient à multiplier par $1 + \frac{t}{100}$ ; une homothétie de centre D et de rapport $k$ négatif place l'image de l'autre côté de D et multiplie les longueurs par $|k|$ ; $f(x) = ax + b$ est affine, et linéaire seulement si $b = 0$ ; $1$ milliard $= 10^9$ et $1$ km $= 10^3$ m ; dans un triangle rectangle, $\cos \widehat{A} = \frac{\text{côté adjacent}}{\text{hypoténuse}}$.

### Q1
> [!INDICATION]
> Dénombrer les billes du sac, puis appliquer la définition de la probabilité.

#### Solution
Le sac contient $2 + 3 + 3 = 8$ billes, indiscernables au toucher donc équiprobables. La probabilité de tirer une bille rouge vaut :

$$P = \frac{2}{8}$$

$$P = \frac{1}{4}$$

**Réponse B.**

$$\boxed{P(\text{rouge}) = \frac{1}{4}}$$

### Q2
> [!INDICATION]
> Quel coefficient multiplicateur correspond à une augmentation de 25 % ?

#### Solution
Augmenter un prix de 25 %, c'est le multiplier par :

$$1 + \frac{25}{100}$$

$$1 + \frac{25}{100} = 1{,}25$$

**Réponse A.**

$$\boxed{\text{Coefficient multiplicateur} = 1{,}25}$$

> [!PIEGE]
> 0,25 est le taux (la part ajoutée), pas le coefficient : le prix final vaut 125 % du prix initial, soit 1,25 fois le prix initial.

### Q3
> [!INDICATION]
> Une translation conserve la taille et l'orientation ; une homothétie de centre D aligne D, un point et son image. De quel côté de D se trouve le triangle ②, et quelle est sa taille relativement à ① ?

#### Solution
Le triangle ② est l'image du triangle ① par une homothétie de centre D : D, un sommet de ① et le sommet image de ② sont alignés, le triangle ② est situé de l'autre côté de D et est agrandi, ce qui correspond à un rapport négatif. C'est l'homothétie de centre D et de rapport −3.

**Réponse B.**

### Q4
> [!INDICATION]
> Mettre $f(x) = -9 - 7x$ sous la forme $ax + b$. Que vaut $f(0)$ ? Une fonction linéaire passe-t-elle par l'origine ?

#### Solution
$f(x) = -9 - 7x = -7x - 9$ s'écrit sous la forme $f(x) = ax + b$ avec $a = -7$ et $b = -9$ : c'est une **fonction affine**. Elle n'est pas linéaire car $f(0) = -9 \neq 0$.

**Réponse A.**

### Q5
> [!INDICATION]
> Convertir d'abord les milliards de kilomètres en kilomètres, puis les kilomètres en mètres (1 km = 10³ m). Quelle puissance de 10 obtient-on ?

#### Solution
Une année-lumière vaut environ 9 461 milliards de kilomètres, soit :

$$9\,461 \times 10^9\ \text{km} = 9{,}461 \times 10^{12}\ \text{km}$$

Comme $1$ km $= 10^3$ m :

$$9{,}461 \times 10^{12} \times 10^3 = 9{,}461 \times 10^{15}\ \text{m}$$

**Réponse A.**

$$\boxed{9{,}461 \times 10^{15}\ \text{m}}$$

### Q6
> [!INDICATION]
> Dans le triangle rectangle en B, quel côté est l'hypoténuse ? Le côté [AB] est-il adjacent à l'angle de 30° ou opposé ?

#### Solution
Dans le triangle ABC rectangle en B (figure), le côté [AC], de longueur 5 cm, est l'hypoténuse et l'angle $\widehat{A}$ vaut 30°. Le côté [AB] est adjacent à l'angle A, donc :

$$\cos 30° = \frac{AB}{AC}$$

$$AB = AC \times \cos 30°$$

$$AB = 5 \times \cos 30°$$

**Réponse B.**

> [!PIEGE]
> $\sin 30° = \frac{\text{opposé}}{\text{hypoténuse}}$ donnerait le côté [BC], pas [AB] ; et $\frac{5}{\cos 30°}$ agrandirait au lieu de réduire.

## Exercice 3 (20 points) — programme de calcul

**Rappel de cours.** Un programme de calcul se traduit par une expression littérale : on remplace le nombre de départ par $x$ et on déroule les étapes. Les antécédents d'un nombre $y$ par une fonction $f$ se lisent sur sa courbe : ce sont les abscisses des points d'ordonnée $y$. Dans un tableur, une formule entrée dans une cellule et étirée vers le bas s'applique aux cellules de la colonne précédente, ligne par ligne (références relatives).

**Partie A** — on vérifie le programme sur des exemples puis on l'exprime en fonction de $x$.

### Q1
> [!INDICATION]
> Dérouler le programme étape par étape en partant de 3.

#### Solution
Pour $x = 3$ :

$$3^2 = 9$$

$$9 \times 5 = 45$$

$$45 + 4 = 49$$

$$49 \times 2 = 98$$

$$98 - 8 = 90$$

$$\boxed{\text{Résultat} = 90}$$

### Q2
> [!INDICATION]
> Dérouler le programme pour 2, puis pour −2. Que vaut $(-2)^2$ ?

#### Solution
Pour $x = 2$ : $2^2 = 4$, puis $4 \times 5 = 20$, $20 + 4 = 24$, $24 \times 2 = 48$, $48 - 8 = 40$.

Pour $x = -2$ : $(-2)^2 = 4$, et la suite des calculs est alors identique à la précédente, donc le résultat vaut aussi 40.

$$\boxed{\text{Les deux élèves obtiennent le même résultat : } 40}$$

Ils obtiennent le même résultat car le programme ne fait intervenir le nombre de départ que par son carré, et $(-2)^2 = 2^2$.

### Q3
> [!INDICATION]
> Exprimer chaque étape du programme en fonction de $x$, puis développer et réduire l'expression obtenue.

#### Solution
Notons $R(x)$ le résultat du programme pour le nombre de départ $x$. En suivant les étapes :

$$R(x) = 2 \times (5x^2 + 4) - 8$$

$$R(x) = 10x^2 + 8 - 8$$

$$\boxed{R(x) = 10x^2}$$

> [!METHODE]
> Pour « montrer que » le résultat d'un programme s'écrit sous une forme donnée : poser $x$ le nombre de départ, écrire l'expression étape par étape entre parenthèses, puis développer et réduire.

**Partie B** — on cherche les antécédents de 30 par $f(x) = 10x^2$, d'abord au graphique puis à la feuille de calcul, enfin exactement.

### Q4
> [!INDICATION]
> Les antécédents de 30 sont les abscisses des points de la courbe $\mathcal{C}_f$ situés à la hauteur 30 : les lire sur le graphique.

#### Solution
Lecture graphique sur la courbe de $f(x) = 10x^2$ :

$$x_1 \approx -1{,}7$$

$$x_2 \approx 1{,}7$$

$$\boxed{\text{Antécédents approchés de 30 : } -1{,}7 \text{ et } 1{,}7}$$

(Cohérent avec la valeur exacte $\pm\sqrt{3} \approx \pm 1{,}73$, question 6.)

> [!PIEGE]
> La courbe de $f(x) = 10x^2$ est une parabole symétrique par rapport à l'axe des ordonnées : il y a deux antécédents, opposés l'un de l'autre ; n'en oublier aucun.

### Q5
> [!INDICATION]
> a. La cellule B2 doit calculer le résultat du programme pour le nombre de départ de la ligne 2 : dans quelle cellule se trouve ce nombre de départ, et quelle formule de la question 3 faut-il écrire ?

> [!INDICATION]
> b. Dans le tableau, chercher la valeur du résultat la plus proche de 30 : quels nombres de départ encadrent 30 ?

#### Solution
a. La cellule B2 doit calculer le résultat du programme pour le nombre de départ situé dans la cellule A2 de la même ligne. Comme le résultat vaut $10x^2$ (question 3), la formule entrée dans B2 puis étirée vers le bas est :

`=10*A2^2`

b. D'après la feuille de calcul (nombres de départ proposés au dixième), on compare les résultats obtenus autour de 30 :

$$10 \times 1{,}7^2 = 28{,}9$$

$$10 \times 1{,}8^2 = 32{,}4$$

Les écarts à 30 valent respectivement $1{,}1$ et $2{,}4$ : c'est le nombre de départ **1,7** qui donne le résultat le plus proche de 30.

$$\boxed{x = 1{,}7}$$

### Q6
> [!INDICATION]
> Résoudre l'équation $f(x) = 30$ ; ne garder que la solution positive demandée.

#### Solution
Le nombre positif cherché vérifie :

$$10x^2 = 30$$

$$x^2 = 3$$

Comme $x$ est positif :

$$\boxed{x = \sqrt{3}}$$

> [!METHODE]
> $x^2 = a$ avec $a > 0$ admet deux solutions $\sqrt{a}$ et $-\sqrt{a}$ : ne garder que celle que demande l'énoncé.

## Exercice 4 (16 points) — programmation par blocs

Aucune justification n'est demandée dans cet exercice. **Rappel de cours.** Au clic sur le drapeau vert, le script s'exécute de haut en bas. « aller à x: a y: b » place le lutin au point $(a\,;\,b)$ ; « s'orienter à 90 » oriente le lutin vers la droite ; « avancer de n pas » le déplace de n pas dans sa direction courante ; « tourner de a° » change sa direction ; « répéter k fois {…} » exécute k fois les blocs contenus. Échelle de la question 3 : 1 cm pour 20 pas.

**Limite de la source** : les blocs 1, 2 et 3, les deux frises et le script de la question 4 sont des images non lisibles dans l'extraction textuelle ; seuls figurent en texte le rappel « s'orienter à 90 » et l'échelle « 1 cm pour 20 pas ». Aucune valeur lue seulement sur une image n'est inventée ; la méthode de chaque question est donnée ci-dessous (limites détaillées dans la revue).

### Q1
> [!INDICATION]
> Quel est le premier bloc exécuté au clic sur le drapeau vert, et quelles coordonnées donne-t-il au lutin ? Y a-t-il ensuite des déplacements à dérouler ?

#### Solution
**Méthode** : au clic sur le drapeau vert, le lutin exécute le bloc 1 de haut en bas. Ses coordonnées finales sont celles du bloc de positionnement initial (« aller à x: a y: b », ou « mettre x à a » puis « mettre y à b »), éventuellement suivies des déplacements écrits dans le bloc 1 (« avancer de n pas », « tourner de a° »), à dérouler pas à pas.

**Limite** : les valeurs de $a$ et $b$ (et les éventuels déplacements) sont écrites sur l'image du bloc 1, non lisible dans le texte extrait ; les coordonnées ne sont pas inventées ici.

### Q2
> [!INDICATION]
> Quelles propriétés définissent un carré (côtés, angles) ? Quelles commandes du lutin réalisent un côté puis un angle droit ?

#### Solution
**Méthode** : pour tracer un carré, le lutin doit parcourir 4 segments de même longueur en tournant de 90° à chaque sommet (vers la droite, puisque « s'orienter à 90 » signifie tourné vers la droite). Les lignes 3 et 5 du bloc 2 complètent donc le motif « avancer de la longueur d'un côté » et « tourner de 90° », avec la même longueur de côté que les autres lignes du bloc.

**Limite** : les valeurs exactes à écrire (nombre de pas, angle) figurent sur l'image du bloc 2, non lisible dans le texte extrait.

### Q3
> [!INDICATION]
> Exécuter le bloc 3 instruction par instruction en notant position et direction du lutin. Quelle conversion donne l'échelle 1 cm pour 20 pas ?

#### Solution
**Méthode** : exécuter le bloc 3 instruction par instruction, en notant à chaque étape la position $(x\,;\,y)$ et la direction du lutin (au départ, vers la droite), puis convertir avec l'échelle de l'énoncé (20 pas = 1 cm) et tracer la figure obtenue en vraie grandeur.

**Limite** : le bloc 3 étant une image non lisible, la figure tracée n'est pas décrite ici (à reproduire sur le sujet original).

> [!METHODE]
> Pour exécuter un script sans erreur : maintenir à chaque bloc la position (x ; y) et la direction du lutin, et dérouler les boucles « répéter » une à une.

### Q4
> [!INDICATION]
> a. Exécuter le script pas à pas (ou y reconnaître le motif répété) : quelle frise est dessinée, la n°1 ou la n°2 ?

> [!INDICATION]
> b. Pour l'autre frise, quels blocs faut-il empiler après le drapeau vert, et combien de fois répéter le motif ?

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

**Rappel de cours.** Moyenne d'une série : $\frac{\text{somme des valeurs}}{\text{effectif total}}$. Pourcentage : $t\%$ de $N$ vaut $\frac{t}{100} \times N$. Volume d'une boule de rayon $r$ : $V = \frac{4}{3}\pi r^3$. Conversions : $1$ dm³ = 1 L et $1$ dm³ = 1 000 cm³, donc 10 L = 10 000 cm³. Pour un nombre maximal d'objets entiers dans un volume donné, on prend la partie entière du quotient.

### Q1
> [!INDICATION]
> Additionner les 8 valeurs du tableau (juillet puis août), puis diviser par le nombre de semaines.

#### Solution
Nombre total de pots vendus sur les 8 semaines de juillet-août 2022 :

$$453 + 649 + 786 + 854 = 2742$$

$$860 + 1003 + 957 + 838 = 3658$$

$$2742 + 3658 = 6400$$

La période comporte 8 semaines, donc le nombre moyen de pots vendus par semaine vaut :

$$\frac{6400}{8} = 800$$

$$\boxed{\text{Moyenne} = 800\ \text{pots par semaine}}$$

### Q2
> [!INDICATION]
> Calculer 67 % du nombre total de pots (les pots à une boule), puis le nombre de pots à deux boules. La recette est la somme des deux montants.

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

> [!PIEGE]
> Les pots à deux boules ne sont pas 67 % mais 33 % du total (ou 6400 − 4288) ; ne pas leur appliquer le prix de 2,80 € ni oublier leur recette.

### Q3
> [!INDICATION]
> a. Le diamètre vaut 4,2 cm : quel est le rayon ? Appliquer la formule du volume d'une boule.

> [!INDICATION]
> b. Convertir 10 L en cm³, diviser par le volume d'une boule, et prendre la partie entière (on ne peut pas faire une fraction de boule).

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

> [!METHODE]
> Volume d'une boule : toujours commencer par le rayon (moitié du diamètre), et garder la valeur exacte $12{,}348\pi$ le plus longtemps possible avant d'arrondir.

## Bilan

**Méthodes à retenir** :

- **Géométrie (exercice 1)** : repérer le triangle rectangle (ici CDG, rectangle en D) pour Pythagore ($CG = \sqrt{40^2 + 24^2} = 8\sqrt{34} \approx 46{,}6$ m) ; reconnaître la configuration de Thalès ($(EF) \parallel (DG)$ → $\frac{EF}{DG} = \frac{CE}{CD} = \frac{3}{4}$, donc EF = 18 m) ; aire d'un triangle rectangle (270 m²) ; aire d'un trapèze (potager : 210 m²) ; comparaison (210 < 270, la directrice a tort) ; partie entière supérieure pour le nombre de sacs (2 sacs, 45,80 €).
- **QCM (exercice 2)** : probabilité $\frac{2}{8} = \frac{1}{4}$ (B) ; coefficient d'une augmentation de 25 % : 1,25 (A) ; homothétie de centre D et de rapport −3 (B) ; $f(x) = -7x - 9$ affine non linéaire (A) ; conversion $9{,}461 \times 10^{15}$ m (A) ; $AB = 5 \cos 30°$ (B).
- **Programme de calcul et fonction (exercice 3)** : dérouler étape par étape (3 → 90 ; 2 et −2 → 40 car seul le carré intervient) ; expression littérale $R(x) = 2(5x^2 + 4) - 8 = 10x^2$ ; antécédents de 30 lus au graphique ($\approx \pm 1{,}7$) puis exacts ($x = \sqrt{3}$) ; tableur `=10*A2^2`, valeur la plus proche de 30 pour $x = 1{,}7$.
- **Programmation par blocs (exercice 4)** : exécution pas à pas d'un script (position, direction, « s'orienter à 90 » = droite, « répéter », échelle 1 cm pour 20 pas) ; un carré = 4 côtés égaux et 4 angles de 90° ; limite : blocs et frises en images non lisibles, méthode donnée sans inventer de valeurs.
- **Statistiques et volumes (exercice 5)** : moyenne $\frac{6400}{8} = 800$ ; 67 % de 6400 = 4288 pots à 1 boule et 2112 à 2 boules → recette 19 398,40 € ; volume d'une boule de rayon 2,1 cm : $V = \frac{4}{3}\pi r^3 \approx 38{,}8 \approx 39$ cm³ ; 10 L = 10 000 cm³ → 257 boules au maximum (partie entière).

**Pré-requis à revoir** : théorèmes de Pythagore et de Thalès, aires usuelles, calcul littéral et développement, équations $x^2 = a$, probabilités, fonctions affine/linéaire, écritures scientifiques et conversions, trigonométrie du triangle rectangle, lecture de courbe, tableur, exécution de scripts par blocs, moyenne et pourcentages, volume de la boule.

**Questions classiques transposables à d'autres sujets** : configuration de Thalès dans un triangle rectangle avec aires (exercice 1) ; QCM varié probabilité/coefficient/homothétie/fonction/conversion/trigonométrie (exercice 2) ; programme de calcul menant à $10x^2$ et antécédents (exercice 3) ; script de lutin avec boucle et échelle (exercice 4) ; moyenne, pourcentage et volume de boule (exercice 5).

**Limites** : les questions appuyées sur des images non lisibles (figures des exercices 1 et 2, courbe et tableau de l'exercice 3, exercice 4 en entier) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur lue seulement sur une image n'a été inventée. La revue détaille ces limites.
