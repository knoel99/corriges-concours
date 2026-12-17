# DNB Générale — Mathématiques — Asie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aba416ffe5fdab7acf77b028bd2e1f0442d1db33#diff-eb2b648e189ad49ee2af6d7fdbfce9198f13e58bae61c7fab6333979fe196430) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centre Asie (code 23GENMATAA1) : durée 2 h 00, 100 points, sujet de 7 pages constitué de **cinq exercices indépendants**, à traiter dans l'ordre de son choix. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Toutes les réponses doivent être justifiées, sauf indication contraire (c'est le cas du QCM de l'exercice 2, des questions 4 et 5 de l'exercice 3 et de tout l'exercice 4).

**Découpage et notions mobilisées** — 24 questions au total :

- **Exercice 1 (22 points, Q1 à Q5)** — géométrie dans le plan : théorème de Pythagore, théorème de Thalès, aires (triangle rectangle, trapèze), division et arrondi à l'entier supérieur (achat de sacs de graines) ;
- **Exercice 2 (18 points, Q1 à Q6)** — QCM sans justification : probabilité en situation d'équiprobabilité, coefficient multiplicateur d'une augmentation, homothétie, fonction affine ou linéaire, écriture scientifique et conversion km → m, cosinus dans un triangle rectangle ;
- **Exercice 3 (20 points, Q1 à Q6, parties A et B)** — programme de calcul, calcul littéral menant à $f(x) = 10x^2$, lecture graphique d'antécédents, formule de tableur, résolution de $x^2 = 3$ ;
- **Exercice 4 (16 points, Q1 à Q4)** — algorithmique par blocs avec un lutin : coordonnées après un script, compléments pour tracer un carré, tracé à l'échelle 1 cm pour 20 pas, frises ;
- **Exercice 5 (24 points, Q1 à Q3)** — statistiques et grandeurs composées : moyenne, pourcentage et recette, volume d'une boule $V = \frac{4}{3}\pi r^3$, conversion L/cm³ et partie entière.

**Difficulté et gestion du temps** : 2 h pour 24 questions, soit environ 5 minutes par question en moyenne. Questions rapides à ne pas manquer : le QCM de l'exercice 2 (aucune justification demandée), l'exercice 4 (énoncé sans justification), l'exercice 1 Q1–Q3 (calculs directs) et l'exercice 5 Q1–Q2 (moyenne et pourcentage). Garder du temps pour l'exercice 3 (calcul littéral puis équation) et l'exercice 5 Q3 (volume d'une boule, conversions).

## Exercice 1 (22 points) — potager et zone de jeux

Cette partie enchaîne une configuration de Thalès dans un triangle rectangle : Pythagore (Q2), Thalès (Q3), puis aires (Q4–Q5) et un petit problème de budget (Q4). D'après l'énoncé et la figure : C, E, D alignés (dans cet ordre) ; C, F, G alignés ; (EF) ∥ (DG) ; (DG) ⊥ (CD) ; $CE = 30$ m, $ED = 10$ m, $DG = 24$ m.

**Rappel de cours.** Dans le triangle CDG rectangle en D, le théorème de Pythagore s'écrit $CG^2 = CD^2 + DG^2$. Théorème de Thalès : si E ∈ [CD], F ∈ [CG] et (EF) ∥ (DG), alors $\frac{CE}{CD} = \frac{CF}{CG} = \frac{EF}{DG}$. L'aire d'un triangle rectangle est la moitié du produit des longueurs des deux côtés de l'angle droit. Aire d'un trapèze : $\frac{\text{petite base} + \text{grande base}}{2} \times \text{hauteur}$.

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
> En quel sommet le triangle CDG est-il rectangle ? Quelles longueurs connaît-on déjà ?

> [!INDICATION]
> Appliquer le théorème de Pythagore pour calculer $CG^2$, puis prendre la racine carrée et arrondir au dixième de mètre.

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
> On peut vérifier la forme exacte en calculant $(8\sqrt{34})^2 = 64 \times 34 = 2176$. Pour l'arrondi, lire les deux premières décimales de $\sqrt{2176}$ à la calculatrice.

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
> Chaque sac permet de couvrir environ 140 m². Combien de sacs entiers faut-il acheter pour couvrir toute la zone de jeux ? Quel budget prévoir ?

#### Solution
La zone de jeux est le triangle EFC. Comme (EF) ∥ (DG) et (DG) ⊥ (CD), la droite (EF) est perpendiculaire à (CD) ; le triangle EFC est donc rectangle en E. Son aire vaut :

$$\mathcal{A} = \frac{EC \times EF}{2}$$

$$\mathcal{A} = \frac{30 \times 18}{2}$$

$$\boxed{\mathcal{A} = 270\ \text{m}^2}$$

Chaque sac de 5 kg couvre environ 140 m² :

$$\frac{270}{140} \approx 1{,}93$$

Un seul sac ne suffit pas (140 m² < 270 m²) : il faut acheter **2 sacs**. Le budget à prévoir est :

$$2 \times 22{,}90 = 45{,}80$$

$$\boxed{\text{Budget} = 45{,}80\ \text{euros}}$$

> [!PIEGE]
> Le quotient $270/140 \approx 1{,}93$ indique la quantité de graines nécessaire en sacs. Comme les sacs sont vendus entiers, il faut arrondir à l'entier supérieur et acheter 2 sacs.

### Q5
> [!INDICATION]
> Quelle est la forme du potager DEFG ? Quelles sont ses deux bases parallèles et sa hauteur ?

> [!INDICATION]
> Calculer l'aire du potager, comparer avec l'aire de la zone de jeux (question 4), conclure.

#### Solution
Le potager est le quadrilatère DEFG. Les droites (EF) et (DG) sont parallèles, et (ED) est perpendiculaire à ces deux droites (E et D appartiennent à (CD), perpendiculaire à (DG), et (EF) ∥ (DG)) : DEFG est un trapèze de bases EF et DG et de hauteur ED. Son aire vaut :

$$\mathcal{A}_{\text{potager}} = \frac{EF + DG}{2} \times ED$$

$$\mathcal{A}_{\text{potager}} = \frac{18 + 24}{2} \times 10$$

$$\mathcal{A}_{\text{potager}} = 21 \times 10$$

$$\mathcal{A}_{\text{potager}} = 210\ \text{m}^2$$

L'aire de la zone de jeux vaut 270 m² (question 4). Comme

$$210 < 270$$

**la directrice a tort** : la surface du potager (210 m²) est inférieure à celle de la zone de jeux (270 m²).

(Vérification : l'aire totale du triangle CDG vaut $\frac{CD \times DG}{2} = \frac{40 \times 24}{2} = 480$ m², et $210 + 270 = 480$ m².)

> [!METHODE]
> On peut aussi retrancher l'aire de la zone de jeux de l'aire du triangle CDG. L'aire du potager vaut alors $480 - 270 = 210$ m².

## Exercice 2 (18 points) — questionnaire à choix multiple

Aucune justification n'est demandée. Recopier le numéro de la question et la réponse choisie.

**Rappel de cours**

- En situation d'équiprobabilité, la probabilité d'un événement vaut $\frac{\text{nombre de cas favorables}}{\text{nombre total de cas}}$.
- Augmenter de $t\%$ revient à multiplier par $1 + \frac{t}{100}$.
- Une homothétie de centre D et de rapport $k$ multiplie les longueurs par $|k|$. Un point distinct de D et son image sont du même côté de D si $k > 0$ et de part et d'autre de D si $k < 0$.
- La fonction définie par $f(x) = ax + b$ est affine, et linéaire seulement si $b = 0$.
- Un milliard vaut $10^9$ et un kilomètre vaut $10^3$ m.
- Dans un triangle rectangle, le cosinus d'un angle aigu vaut $\frac{\text{longueur du côté adjacent}}{\text{longueur de l'hypoténuse}}$.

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
Chaque sommet du triangle ② est sur la même demi-droite d'origine D que le sommet correspondant du triangle ①. Le côté vertical passe de 2 à 6 carreaux. Le rapport est donc positif et vaut $6/2 = 3$.

**Réponse C. Homothétie de centre D et de rapport 3.**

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
> Dans le triangle rectangle en A, quel côté est l'hypoténuse ? Le côté [AB] est-il adjacent à l'angle de 30° ou opposé ?

#### Solution
Dans le triangle ABC rectangle en A, l'hypoténuse [BC] mesure 5 cm. Le côté [AB] est adjacent à l'angle $\widehat{ABC}$ de 30°. On a donc

$$\cos 30^\circ = \frac{AB}{BC}$$

$$AB = BC \times \cos 30^\circ$$

$$AB = 5 \times \cos 30^\circ$$

**Réponse B.**

> [!PIEGE]
> Le produit $5 \times \sin 30^\circ$ donne la longueur du côté [AC], opposé à l'angle de 30°. Le quotient $\frac{5}{\cos 30^\circ}$ dépasserait la longueur de l'hypoténuse.

## Exercice 3 (20 points) — programme de calcul

**Rappel de cours.** Un programme de calcul se traduit par une expression littérale : on remplace le nombre de départ par $x$ et on déroule les étapes. Les antécédents d'un nombre $y$ par une fonction $f$ se lisent sur sa courbe : ce sont les abscisses des points d'ordonnée $y$. Dans un tableur, quand on étire une formule d'une ligne vers le bas, chaque référence relative se décale d'une ligne vers le bas dans sa propre colonne.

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
$$\boxed{\text{Antécédents approchés de 30 : } -1{,}7 \text{ et } 1{,}7}$$

> [!PIEGE]
> La courbe de $f(x) = 10x^2$ est une parabole symétrique par rapport à l'axe des ordonnées : il y a deux antécédents, opposés l'un de l'autre ; n'en oublier aucun.

### Q5
> [!INDICATION]
> a. La cellule B2 doit calculer le résultat du programme pour le nombre de départ de la ligne 2 : dans quelle cellule se trouve ce nombre de départ, et quelle formule de la question 3 faut-il écrire ?

> [!INDICATION]
> b. Repérer les deux résultats qui encadrent 30 dans la colonne B. Comparer leurs écarts à 30, puis lire le nombre de départ correspondant dans la colonne A.

#### Solution
a. `=10*A2^2`

b. Le nombre de départ est **1,73** (cellule A15).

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

### Q1
> [!INDICATION]
> Quelle instruction du bloc 1 fixe les coordonnées du lutin ? La commande qui règle son orientation change-t-elle sa position ?

#### Solution
Les coordonnées du lutin après l'initialisation sont $\boxed{(-220\,;\,0)}$.

### Q2
> [!INDICATION]
> Quelles propriétés définissent un carré (côtés, angles) ? Quelles commandes du lutin réalisent un côté puis un angle droit ?

#### Solution
À la ligne 3, répéter **4** fois. À la ligne 5, tourner de **90°** dans le sens des aiguilles d'une montre.

### Q3
> [!INDICATION]
> Exécuter le bloc 3 instruction par instruction en notant position et direction du lutin. Quelle conversion donne l'échelle 1 cm pour 20 pas ?

#### Solution
Tracer **5 cm vers la droite** (100 pas), puis **2,5 cm vers le bas** (50 pas). Fermer le rectangle en traçant 5 cm vers la gauche puis 2,5 cm vers le haut.

```text
          5 cm
┌──────────────────────┐
│                      │
│                      │
│                      │ 2,5 cm
│                      │
└──────────────────────┘
```

> [!METHODE]
> Après chaque déplacement ou rotation, noter la nouvelle position ou la nouvelle direction du lutin. Dérouler les boucles « répéter » une à une.

### Q4
> [!INDICATION]
> a. Exécuter le script pas à pas (ou y reconnaître le motif répété) : quelle frise est dessinée, la n°1 ou la n°2 ?

> [!INDICATION]
> b. Pour l'autre frise, quels blocs faut-il empiler après le drapeau vert, et combien de fois répéter le motif ?

#### Solution
a. Le script dessine la **frise 1**. Il répète trois fois le motif formé d'un carré suivi d'un rectangle.

b. Pour la **frise 2**, on trace d'abord les trois carrés, puis les trois rectangles.

```text
quand le drapeau vert est cliqué
initialisation
répéter 3 fois
    carré
    avancer de 50 pas
répéter 3 fois
    rectangle
    avancer de 100 pas
```

> [!METHODE]
> Chaque bloc de dessin ramène le lutin à son point de départ, tourné vers la droite. Pour juxtaposer les figures, avancer de la largeur de celle qu'il vient de tracer.

## Exercice 5 (24 points) — vente de glaces

**Rappel de cours.** Moyenne d'une série : $\frac{\text{somme des valeurs}}{\text{effectif total}}$. Pourcentage : $t\%$ de $N$ vaut $\frac{t}{100} \times N$. Volume d'une boule de rayon $r$ : $V = \frac{4}{3}\pi r^3$.

Conversions : $1$ dm³ = 1 L et $1$ dm³ = 1 000 cm³, donc 10 L = 10 000 cm³. Pour connaître le nombre maximal de boules entières, on divise le volume de glace disponible par le volume d'une boule et on garde la partie entière du quotient.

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

$$\boxed{\text{Recette totale} = 19\,398{,}40\ \text{euros}}$$

> [!PIEGE]
> Les pots à deux boules représentent 33 % du total, soit $6\,400 - 4\,288 = 2\,112$ pots. Pour calculer leur recette, appliquer le tarif de 3,50 € par pot.

### Q3
> [!INDICATION]
> a. Le diamètre vaut 4,2 cm : quel est le rayon ? Appliquer la formule du volume d'une boule.

> [!INDICATION]
> b. Convertir 10 L en cm³ et diviser par le volume exact d'une boule. Quelle partie du quotient faut-il conserver pour compter les boules entières ?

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

En gardant le volume exact d'une boule, on obtient

$$\frac{10\,000}{12{,}348\,\pi} \approx 257{,}78$$

On ne compte que les boules entières, soit

$$\boxed{257\ \text{boules au maximum}}$$

En effet, 257 boules occupent environ $9\,969{,}64$ cm³ et 258 boules environ $10\,008{,}44$ cm³, ce qui dépasse les $10\,000$ cm³ du bac.

> [!METHODE]
> Volume d'une boule : toujours commencer par le rayon (moitié du diamètre), et garder la valeur exacte $12{,}348\pi$ le plus longtemps possible avant d'arrondir.

## Bilan

**Méthodes à retenir** :

- **Géométrie (exercice 1)** : repérer le triangle rectangle (ici CDG, rectangle en D) pour Pythagore ($CG = \sqrt{40^2 + 24^2} = 8\sqrt{34} \approx 46{,}6$ m) ; reconnaître la configuration de Thalès ($(EF) \parallel (DG)$ → $\frac{EF}{DG} = \frac{CE}{CD} = \frac{3}{4}$, donc EF = 18 m) ; aire d'un triangle rectangle (270 m²) ; aire d'un trapèze (potager : 210 m²) ; comparaison (210 < 270, la directrice a tort) ; arrondi à l'entier supérieur pour le nombre de sacs (2 sacs, 45,80 €).
- **QCM (exercice 2)** : probabilité $\frac{2}{8} = \frac{1}{4}$ (B) ; coefficient d'une augmentation de 25 % : 1,25 (A) ; homothétie de centre D et de rapport 3 (C) ; $f(x) = -7x - 9$ affine non linéaire (A) ; conversion $9{,}461 \times 10^{15}$ m (A) ; $AB = 5 \cos 30^\circ$ (B).
- **Programme de calcul et fonction (exercice 3)** : dérouler étape par étape (3 → 90 ; 2 et −2 → 40 car seul le carré intervient) ; expression littérale $R(x) = 2(5x^2 + 4) - 8 = 10x^2$ ; antécédents de 30 lus au graphique ($\approx \pm 1{,}7$) puis exacts ($-\sqrt{3}$ et $\sqrt{3}$) ; tableur `=10*A2^2`, résultat le plus proche de 30 pour $x = 1{,}73$ (29,929).
- **Programmation par blocs (exercice 4)** : exécution pas à pas d'un script (position, direction, « s'orienter à 90 » = droite, « répéter », échelle 1 cm pour 20 pas) ; un carré = 4 côtés égaux et 4 angles de 90° ; pour alterner les deux figures (frise 1), les placer dans la même boucle. Pour les regrouper par forme (frise 2), utiliser deux boucles successives.
- **Statistiques et volumes (exercice 5)** : moyenne $\frac{6400}{8} = 800$ ; 67 % de 6400 = 4288 pots à 1 boule et 2112 à 2 boules → recette 19 398,40 € ; volume d'une boule de rayon 2,1 cm : $V = \frac{4}{3}\pi r^3 \approx 38{,}8 \approx 39$ cm³ ; 10 L = 10 000 cm³ → 257 boules au maximum (partie entière).

**Pré-requis à revoir** : théorèmes de Pythagore et de Thalès, aires usuelles, calcul littéral et développement, équations $x^2 = a$, probabilités, fonctions affine/linéaire, écritures scientifiques et conversions, trigonométrie du triangle rectangle, lecture de courbe, tableur, exécution de scripts par blocs, moyenne et pourcentages, volume de la boule.

**Questions classiques transposables à d'autres sujets** : configuration de Thalès dans un triangle rectangle avec aires (exercice 1) ; QCM varié probabilité/coefficient/homothétie/fonction/conversion/trigonométrie (exercice 2) ; programme de calcul menant à $10x^2$ et antécédents (exercice 3) ; script de lutin avec boucle et échelle (exercice 4) ; moyenne, pourcentage et volume de boule (exercice 5).
