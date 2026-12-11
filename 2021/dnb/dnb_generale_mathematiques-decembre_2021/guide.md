# DNB Générale — Mathématiques (décembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session de décembre 2021 (sujet 21GENMATNC3), durée 2 h, notée sur 100 points, calculatrice avec mode examen autorisée, annexe (pages 9/10 et 10/10 : graphique de l'exercice 6, scripts Scratch de l'exercice 8) à rendre avec la copie. Le contexte est calédonien : météo de Nouméa, préalerte cyclonique sur les vitres d'un immeuble, pâtisserie qui vend en francs, phare Amédée.

**Découpage et notions mobilisées** — huit exercices indépendants :

- **Exercice 1 (18 pts)** : six affirmations vrai/faux à justifier — pourcentages, fractions et PGCD, équations du premier degré, volume de la boule, trigonométrie et angles, dénombrement ;
- **Exercice 2 (10 pts)** : statistiques descriptive — moyenne, étendue, médiane, pourcentage ;
- **Exercice 3 (10 pts)** : théorème de Pythagore et problème concret (conversions d'unités, comparaison besoin/disponible) ;
- **Exercice 4 (14 pts)** : arithmétique — nombres premiers, décomposition en facteurs premiers, divisibilité, division euclidienne, partage, pourcentage de réduction ;
- **Exercice 5 (12 pts)** : probabilités — équiprobabilité, événement contraire ;
- **Exercice 6 (14 pts)** : lecture graphique et proportionnalité, tableur, calculs de distances de conduite ;
- **Exercice 7 (9 pts)** : problème de mensuration ouvert — aires du rectangle et du parallélépipède, arrondi par excès, budget ;
- **Exercice 8 (13 pts)** : théorème de Thalès, angles, programmation Scratch.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 1,2 point par minute. Les exercices 1, 2, 3 et 4 sont très rentables (calculs directs) : les traiter d'abord en environ 45 minutes. L'exercice 7 (9 points) est un problème ouvert dont « toute trace de recherche sera prise en compte » : ne jamais le laisser blanc, même partiel. Les questions 3 à 5 de l'exercice 8 (Scratch) se préparent au brouillon en décomposant le tracé. Les questions de rédaction (justifications de l'exercice 1, rédiger « en faisant apparaître les étapes » des exercices 3 et 8) demandent des phrases courtes : écrire le calcul puis une phrase de conclusion.

**Limites de la source** : le sujet a été extrait en texte ; la figure codée de l'exercice 1 (affirmation 5), le graphique de l'annexe (exercice 6) et la photo, le schéma et les scripts de l'exercice 8 sont des images non restituées. Pour ces questions, le corrigé donne la méthode complète et la réponse déductible du texte, et signale la limite ; rien n'est inventé. Détail dans la revue.

## Exercice 1 — Vrai ou faux justifié (18 points)

**Rappel de cours.** Un pourcentage est une proportion sur 100 : prendre $p\ \%$ d'une quantité, c'est la multiplier par $\frac{p}{100}$ ; en particulier 50 % = la moitié, 25 % = le quart. Une fraction est **irréductible** quand numérateur et dénominateur sont premiers entre eux ; on l'obtient en divisant les deux termes par leur PGCD. Une **équation** du premier degré se résout en isolant l'inconnue (on regroupe les $x$ d'un côté, les nombres de l'autre) ; vérifier en remplaçant $x$ par la valeur trouvée est un bon réflexe. Le **volume d'une boule** de rayon $R$ est $V = \frac{4}{3}\pi R^{3}$ — attention, la donnée est souvent un diamètre. Dans un triangle rectangle, la **trigonométrie** relie un angle aigu aux rapports de longueurs ; la somme des angles d'un triangle vaut toujours 180°. Enfin, pour compter des **codes** (ou tirages successifs), on multiplie le nombre de possibilités de chaque position.

### Q1
> [!INDICATION]
> Traduire « 50 % de » : c'est une fraction simple de la quantité. Calculer, puis comparer au nombre annoncé.

#### Solution
**Affirmation 1.** 50 % de 10 350, c'est la moitié de 10 350 :

$$50\ \% \times 10\,350 = \frac{10\,350}{2} = 5\,175$$

Or $5\,175 \neq 10\,300$ : l'affirmation est **fausse**.

> [!PIEGE]
> 10 300 est proche de 10 350 : c'est une valeur « plausible » à l'œil. Toujours poser le calcul : 50 % = ÷ 2, sans exception.

### Q2
> [!INDICATION]
> Simplifier la fraction par le PGCD de 42 et 18, puis se demander si le résultat peut encore être simplifié.

#### Solution
**Affirmation 2.** On décompose : $42 = 2 \times 3 \times 7$ et $18 = 2 \times 3^{2}$, donc $\text{PGCD}(42\,;\,18) = 6$ :

$$\frac{42}{18} = \frac{42 \div 6}{18 \div 6} = \frac{7}{3}$$

7 et 3 sont premiers entre eux : aucun diviseur commun (autre que 1) ne reste. $\dfrac{7}{3}$ est bien la forme irréductible : l'affirmation est **vraie**.

> [!METHODE]
> Pour rendre une fraction irréductible : diviser numérateur et dénominateur par leur PGCD (obtenu par les décompositions ou par l'algorithme d'Euclide). Irréductible ⇔ les deux termes sont premiers entre eux.

### Q3
> [!INDICATION]
> Résoudre l'équation en regroupant les termes en $x$, puis vérifier en remplaçant $x$ par la valeur annoncée par l'énoncé.

#### Solution
**Affirmation 3.** On résout :

$$2x - 4 = -x + 5$$

$$2x + x = 5 + 4$$

$$3x = 9$$

$$x = 3$$

L'équation a bien pour solution 3. Vérification immédiate : $2 \times 3 - 4 = 2$ et $-3 + 5 = 2$. L'affirmation est **vraie**.

> [!METHODE]
> Deux moyens indépendants de trancher un « la solution est 3 » : résoudre l'équation, ou substituer 3 et comparer les deux membres. Dans les deux cas, écrire le calcul : au brevet, un vrai/faux non justifié ne rapporte rien.

### Q4
> [!INDICATION]
> Attention au piège classique : la formule du volume utilise le rayon, or l'énoncé donne le diamètre. Calculer d'abord $R$.

> [!INDICATION]
> Si le résultat trouvé est très loin de 42 213, chercher quel calcul fausse donnerait 42 213 : la taille du nombre est un indice.

#### Solution
**Affirmation 4.** Diamètre 21,6 cm, donc rayon $R = 21{,}6 \div 2 = 10{,}8$ cm :

$$V = \frac{4}{3}\pi R^{3} = \frac{4}{3}\pi \times 10{,}8^{3}$$

$$V \approx 5\,277\ \text{cm}^3$$

L'arrondi à l'unité est 5 277 cm³, et non 42 213 cm³ : l'affirmation est **fausse**.

On reconnaît l'erreur commise : avec le diamètre à la place du rayon,

$$\frac{4}{3}\pi \times 21{,}6^{3} \approx 42\,213\ \text{cm}^3$$

c'est exactement la valeur annoncée — l'affirmation provient d'un oubli de division du diamètre par 2. Doubler le rayon multiplie le volume par $2^{3} = 8$ : $5\,277 \times 8 \approx 42\,213$.

> [!PIEGE]
> Diamètre ≠ rayon. Le volume varie comme le cube du rayon : une erreur sur R est multipliée par 8 dans le volume. Avant d'appliquer une formule, lister les données et vérifier leur nature (diamètre, rayon, côté, arête…).

### Q5
> [!INDICATION]
> Rechercher sur la figure les codages : un angle droit ? des longueurs égales ? des angles déjà donnés ? En fonction, choisir la trigonométrie ou la somme des angles.

#### Solution
**Affirmation 5.** La figure codée n'est pas restituée dans la source texte : sans ses codages, la valeur de $\widehat{DNB}$ ne peut pas être confirmée ni infirmée. **Limite signalée.**

Méthode complète, à appliquer sur le sujet original :

- si le triangle $DNB$ est codé rectangle (par exemple en B), l'angle $\widehat{DNB}$ se calcule par trigonométrie avec les longueurs codées :

$$\tan(\widehat{DNB}) = \frac{\text{côté opposé}}{\text{côté adjacent}}$$

(on utilise le sinus ou le cosinus si l'hypoténuse est donnée) puis on arrondit à l'unité ;

- si aucun angle droit n'est codé, on utilise la somme des angles d'un triangle :

$$\widehat{DNB} = 180° - \widehat{NDB} - \widehat{DBN}$$

avec les angles portés par la figure ;

- dans tous les cas, la conclusion est **vraie** si l'arrondi à l'unité du calcul vaut 18°, **fausse** sinon.

> [!PIEGE]
> Ne jamais mesurer un angle au rapporteur sur une figure non à l'échelle : les codages (traits, angles chiffrés) font foi, pas les proportions du dessin.

### Q6
> [!INDICATION]
> Construire un arbre de choix : une branche par possibilité pour le premier chiffre, puis pour le deuxième, puis pour le dernier. Compter les chemins.

#### Solution
**Affirmation 6.** Un code a trois positions :

- premier chiffre parmi 1 ; 2 ; 3 : 3 choix ;
- deuxième chiffre parmi 1 ; 2 ; 3, la répétition étant autorisée (« un chiffre peut apparaître deux fois ») : 3 choix ;
- dernier chiffre imposé : 6, donc 1 seul choix.

Nombre de codes :

$$3 \times 3 \times 1 = 9$$

On peut composer 9 codes différents (11-6, 12-6, 13-6, 21-6, 22-6, 23-6, 31-6, 32-6, 33-6), et non 6 : l'affirmation est **fausse**.

> [!METHODE]
> Décompte de codes ou de tirages successifs : multiplier le nombre de possibilités de chaque position. L'énumération exhaustive (quand elle est courte, comme ici) sert de vérification.

## Exercice 2 — Statistiques (10 points)

**Rappel de cours.** La **moyenne** d'une série est la somme des valeurs divisée par leur nombre. L'**étendue** est la différence entre la plus grande et la plus petite valeur (elle mesure la dispersion). La **médiane** est la valeur qui partage la série **ordonnée** en deux parties de même effectif : avec 9 valeurs, c'est la 5e valeur après tri ; avec un effectif pair, la moyenne des deux valeurs centrales. Un **pourcentage** de répartition se calcule en divisant la part par le total, puis en multipliant par 100.

### Q7
> [!INDICATION]
> Additionner soigneusement les neuf valeurs (par groupes de trois, par exemple), puis diviser par 9 et arrondir au mm.

#### Solution
**1.** Somme des précipitations :

$$147 + 199 + 40 + 67 + 47 + 54 + 104 + 45 + 63 = 766$$

Moyenne :

$$\frac{766}{9} \approx 85{,}1$$

La moyenne des précipitations est d'environ **85 mm**.

> [!PIEGE]
> Diviser par 9 (nombre de mois d'avril à décembre), pas par 12 : la série ne couvre que neuf mois.

### Q8
> [!INDICATION]
> Repérer la valeur maximale et la valeur minimale du tableau.

#### Solution
**2.** Maximum : 199 (mai) ; minimum : 40 (juin) :

$$199 - 40 = 159$$

L'étendue des précipitations est **159 mm**.

### Q9
> [!INDICATION]
> Ranger d'abord les neuf valeurs dans l'ordre croissant — la médiane se lit toujours sur la série ordonnée. Avec 9 valeurs, quelle est la position centrale ?

#### Solution
**3.** Série ordonnée : 40 ; 45 ; 47 ; 54 ; 63 ; 67 ; 104 ; 147 ; 199. Il y a 9 valeurs ; la médiane est la 5e (quatre avant, quatre après) :

$$\text{Médiane} = 63\ \text{mm}$$

> [!PIEGE]
> L'erreur classique est de prendre la médiane dans l'ordre du tableau (la 5e valeur y serait 54). Toujours trier avant de lire la médiane.

### Q10
> [!INDICATION]
> Compter les mois strictement supérieurs à 100 mm, puis faire le rapport « mois concernés / mois totaux » et convertir en pourcentage.

#### Solution
**4.** Mois au-dessus de 100 mm : avril (147), mai (199), octobre (104) — soit 3 mois sur 9 (les valeurs 40, 45, 47, 54, 63, 67 sont en dessous de 100) :

$$\frac{3}{9} \times 100 \approx 33{,}3\ \%$$

Environ **33 %** des mois ont des précipitations supérieures à 100 mm.

> [!PIEGE]
> « Supérieures à 100 » est strict : si une valeur avait été exactement 100, elle ne compterait pas.

## Exercice 3 — Pythagore et adhésif (10 points)

**Rappel de cours.** Théorème de Pythagore : si un triangle est rectangle, alors le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés. L'hypoténuse est le côté opposé à l'angle droit, c'est le plus long. Pour obtenir la longueur, on prend la racine carrée. Conversions : 1 m = 100 cm. La diagonale d'un rectangle de longueur $L$ et largeur $l$ est l'hypoténuse d'un triangle rectangle de côtés $L$ et $l$.

### Q11
> [!INDICATION]
> Identifier l'angle droit et l'hypoténuse, écrire le théorème, remplacer, prendre la racine carrée. Rédiger chaque étape, la question le demande explicitement.

#### Solution
**1.** Le triangle $BAI$ est rectangle en $A$ : l'hypoténuse est $[BI]$. Le théorème de Pythagore donne :

$$BI^{2} = BA^{2} + AI^{2}$$

$$BI^{2} = 210^{2} + 155^{2} = 44\,100 + 24\,025$$

$$BI^{2} = 68\,125$$

$$BI = \sqrt{68\,125} \approx 261{,}0\ \text{cm}$$

Conclusion : $BI \approx 261$ cm au cm près.

> [!METHODE]
> Rédaction type d'un calcul de Pythagore : (1) nommer le triangle rectangle et l'angle droit ; (2) citer le théorème ; (3) écrire l'égalité avec les valeurs ; (4) calculer le carré ; (5) prendre la racine ; (6) conclure avec l'unité. L'énoncé demande de « faire apparaître les différentes étapes » : sauter une étape coûte des points.

### Q12
> [!INDICATION]
> Une bande d'adhésif = une diagonale de la vitre. Quel lien entre la diagonale d'un rectangle 210 × 155 et le segment BI calculé à la question 1 ? Combien de diagonales par vitre ?

#### Solution
**2.** Chaque vitre est un rectangle de longueur 210 cm et de largeur 155 cm : sa diagonale est l'hypoténuse d'un triangle rectangle de côtés 210 et 155 — exactement la configuration de la question 1. Chaque diagonale mesure donc $\approx 261$ cm. Joanne pose une bande sur **chacune des deux diagonales** :

$$2 \times 261\ \text{cm} = 522\ \text{cm}$$

$$522\ \text{cm} = 5{,}22\ \text{m}$$

Joanne a besoin d'environ **5,22 m d'adhésif pour une vitre**, ce qui justifie l'annonce de l'énoncé.

### Q13
> [!INDICATION]
> Calculer séparément le besoin total (15 vitres) et l'adhésif disponible (7 rouleaux), dans la même unité, puis comparer.

#### Solution
**3.** Besoin total :

$$15 \times 5{,}22 = 78{,}3\ \text{m}$$

Disponible :

$$7 \times 10 = 70\ \text{m}$$

Comparaison : $78{,}3 > 70$. **Joanne n'a pas assez d'adhésif** : il lui manque $78{,}3 - 70 = 8{,}3$ m, soit l'équivalent d'un rouleau supplémentaire (à 8,3 m près près, un huitième rouleau de 10 m suffirait).

> [!PIEGE]
> Comparer en mètres partout : ne pas mélanger « 78,3 m » et « 70 rouleaux-mètres » mal convertis, ni compter 7 × 10 m = 70 cm ! Le résultat est une phrase de conclusion, pas seulement un calcul.

## Exercice 4 — Arithmétique et pourcentages (14 points)

**Rappel de cours.** Un **nombre premier** a exactement deux diviseurs : 1 et lui-même. Un nombre est divisible par 2 s'il est pair, par 3 si la somme de ses chiffres l'est, par 5 s'il se termine par 0 ou 5, par 10 s'il se termine par 0. La **décomposition en produit de facteurs premiers** s'obtient par divisions successives par les nombres premiers 2, 3, 5, 7, 11… Un entier $b$ **divise** un entier $a$ quand la division euclidienne de $a$ par $b$ a un reste nul ; cela se lit aussi sur les décompositions : $b$ divise $a$ si tous les facteurs premiers de $b$ (avec leurs exposants) figurent dans ceux de $a$. Après une réduction de $t\ \%$, le prix payé vaut $\text{prix} \times \left(1 - \frac{t}{100}\right)$.

### Q14
> [!INDICATION]
> Chercher un diviseur évident de 330 autre que 1 et 330 : parité, chiffre des unités, somme des chiffres…

#### Solution
**1. a)** 330 se termine par 0 : il est pair, donc divisible par 2 (et aussi par 5 et par 10) :

$$330 = 2 \times 165$$

330 possède donc au moins quatre diviseurs : 1, 2, 165 et 330. Un nombre premier n'en a que deux : **330 n'est pas un nombre premier**.

### Q15
> [!INDICATION]
> Diviser 330 par les nombres premiers dans l'ordre (2, puis 3, puis 5…), jusqu'à n'obtenir plus que des facteurs premiers.

#### Solution
**1. b)**

$$330 = 2 \times 165$$

$$165 = 3 \times 55$$

$$55 = 5 \times 11$$

et 11 est premier. D'où la décomposition :

$$330 = 2 \times 3 \times 5 \times 11$$

> [!METHODE]
> Décomposer par divisions successives : diviser par le plus petit facteur premier possible, répéter tant que possible, puis passer au suivant. Vérification : recalculer le produit ($2 \times 3 \times 5 \times 11 = 330$).

### Q16
> [!INDICATION]
> Utiliser la décomposition de la question précédente : que valent $165$ en facteurs premiers, et $330$ ?

#### Solution
**1. c)** On a trouvé $330 = 2 \times 3 \times 5 \times 11$ et $165 = 3 \times 5 \times 11$. Tous les facteurs de 165 figurent dans 330, avec au moins les mêmes exposants :

$$330 = 2 \times 165$$

La division de 330 par 165 est exacte (quotient 2, reste 0) : **165 divise 330**.

### Q17
> [!INDICATION]
> Comparer les décompositions de 165 et de 500 ($500 = 2^{2} \times 5^{3}$, donné par l'énoncé) : manque-t-il un facteur ?

#### Solution
**1. d)** $165 = 3 \times 5 \times 11$ tandis que $500 = 2^{2} \times 5^{3}$. La décomposition de 500 ne contient ni le facteur 3 ni le facteur 11 : la division ne peut pas être exacte. En effet :

$$500 = 165 \times 3 + 5$$

le reste vaut 5, pas 0 : **165 ne divise pas 500**.

> [!PIEGE]
> Le facteur 5 est bien commun aux deux nombres, mais pour qu'un entier en divise un autre, il faut **tous** les facteurs, pas un seul. De même, « 165 divise 330 » n'entraîne rien pour 500 : la divisibilité se teste nombre par nombre.

### Q18
> [!INDICATION]
> Même nombre de biscuits dans chacune des 165 boîtes : c'est le quotient de la division de 330 par 165 (question 1. c).

#### Solution
**2.** On a montré que $330 = 165 \times 2$, division exacte : chaque boîte reçoit le quotient, **2 biscuits aux noix**, et il ne reste rien.

### Q19
> [!INDICATION]
> Poser la division euclidienne de 500 par 165 (quotient et reste).

#### Solution
**3. a)**

$$500 = 165 \times 3 + 5$$

Chaque boîte reçoit le quotient : **3 biscuits au chocolat** par boîte.

### Q20
> [!INDICATION]
> Le reste de la division précédente est le nombre de biscuits non répartis.

#### Solution
**3. b)** Le reste de la division euclidienne de 500 par 165 est 5 : **il reste 5 biscuits au chocolat** (non mis en boîte).

### Q21
> [!INDICATION]
> Vérifier d'abord que la réduction s'applique (combien de boîtes ?). Calculer le montant total, puis la remise de 5 % de ce montant, puis soustraire.

#### Solution
**4.** 12 boîtes sont achetées, et $12 \geq 10$ : la réduction de 5 % s'applique sur le montant total. Montant brut :

$$12 \times 3\,650 = 43\,800\ \text{F}$$

Remise :

$$43\,800 \times \frac{5}{100} = 2\,190\ \text{F}$$

Montant payé :

$$43\,800 - 2\,190 = 41\,610\ \text{F}$$

On paiera **41 610 F** l'achat des 12 boîtes.

> [!PIEGE]
> La remise porte sur le montant **total** (12 boîtes), pas sur une seule boîte ; et $43\,800 \times 0{,}95 = 41\,610$ donne le même résultat — multiplier par $(1 - \frac{5}{100})$ est le raccourci le plus sûr.

## Exercice 5 — Probabilités (12 points)

**Rappel de cours.** En situation d'**équiprobabilité** (« chaque carte a la même chance d'être choisie »), la probabilité d'un événement est :

$$P = \frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$$

La probabilité de l'**événement contraire** $\bar{A}$ (« non $A$ ») vaut :

$$P(\bar{A}) = 1 - P(A)$$

Une probabilité est toujours comprise entre 0 et 1.

### Q22
> [!INDICATION]
> Totaliser d'abord les cartes d'une famille (le tableau donne cinq effectifs), puis utiliser le fait que les quatre familles ont la même répartition.

#### Solution
**1.** Cartes d'une famille (banane, d'après le tableau) :

$$5 + 3 + 3 + 2 + 1 = 14$$

Quatre familles de même répartition :

$$4 \times 14 = 56$$

Le jeu compte bien **56 cartes**, ce qu'il fallait montrer.

### Q23
> [!INDICATION]
> Cas possibles : le nombre total de cartes. Cas favorables : les cartes de la famille prune — combien en reste-t-il pour une famille, puisque les quatre se partagent le jeu ?

#### Solution
**2.** Il y a 56 cartes en tout et une famille, comme chacune des quatre, compte 14 cartes :

$$P(P) = \frac{14}{56} = \frac{1}{4} = 0{,}25$$

### Q24
> [!INDICATION]
> Formuler en une phrase ce qui se passe quand l'événement P n'est pas réalisé.

#### Solution
**3. a)** L'événement contraire de $P$ est : **« Jack obtient une carte qui n'est pas de la famille prune »** (une carte banane, citron ou fraise).

### Q25
> [!INDICATION]
> Utiliser $P(\bar{P}) = 1 - P(P)$ avec la probabilité trouvée à la question 2.

#### Solution
**3. b)**

$$P(\bar{P}) = 1 - \frac{1}{4} = \frac{3}{4} = 0{,}75$$

(Vérification : les trois autres familles totalisent $3 \times 14 = 42$ cartes, et $\frac{42}{56} = \frac{3}{4}$.)

### Q26
> [!INDICATION]
> Dans le tableau de répartition, repérer l'effectif des cartes portant quatre fruits pour une famille, puis multiplier par le nombre de familles ; cas possibles : 56.

#### Solution
**4.** D'après le tableau, une famille compte 2 cartes portant quatre fruits ; les quatre familles en comptent donc :

$$4 \times 2 = 8$$

Avec 56 cartes au total :

$$P(\text{quatre fruits}) = \frac{8}{56} = \frac{1}{7} \approx 0{,}14$$

> [!METHODE]
> Probabilités sur un jeu composé : décrire les cas possibles (total des cartes), compter les favorables (effectif de la catégorie × nombre de catégories identiques), simplifier la fraction. Donner la valeur décimale arrondie en complément.

## Exercice 6 — Distances de réaction, de freinage, d'arrêt (14 points)

**Rappel de cours.** Une représentation graphique traduit une situation de **proportionnalité** quand c'est une droite passant par l'origine du repère (et seulement dans ce cas). En tableur, une formule commence par `=` ; recopiée vers la droite, elle décale ses références ($B1$ devient $C1$, etc.) — c'est pourquoi on écrit la formule une seule fois dans B2 puis on « étire ». La distance d'arrêt est la somme de la distance de réaction et de la distance de freinage.

### Q27
> [!INDICATION]
> Reconnaître la forme du graphique : droite ou courbe ? Passant par l'origine ou pas ? C'est le seul critère de proportionnalité.

#### Solution
**Partie 1, question 1.** Le graphique de l'annexe est une **droite passant par l'origine** du repère (à 0 km/h, le véhicule n'a parcouru aucune distance avant de freiner) : quand la vitesse double, la distance double. **Oui, la représentation traduit une situation de proportionnalité.**

> [!PIEGE]
> Toute droite ne suffit pas : une droite qui ne passe pas par l'origine traduit une fonction affine, pas une proportionnalité. Et une courbe, même « régulière », n'est pas une situation de proportionnalité.

### Q28
> [!INDICATION]
> Lire sur le graphique la distance pour 90 km/h ; pour la case « 15 m », lire la vitesse correspondante ; pour 0 km/h, la réponse est immédiate. Le coefficient de proportionnalité se conserve.

#### Solution
**Partie 1, question 2.** Lecture graphique sur la droite passant par l'origine (environ 1 m pour 3,6 km/h) :

| Vitesse (km/h) | 0 | 54 | 90 |
|---|---|---|---|
| Distance de réaction (m) | 0 | 15 | 25 |

- à 0 km/h : **0 m** (origine du repère) ;
- 15 m de distance de réaction correspondent à **54 km/h** ;
- à 90 km/h : **25 m**.

Cohérence des lectures : la distance est proportionnelle à la vitesse, et $\frac{15}{54} = \frac{25}{90}$ (même coefficient). Le graphique étant une image non restituée dans la source texte, ces valeurs sont celles que donne la lecture de la droite ; limite signalée dans la revue.

### Q29
> [!INDICATION]
> Traduire la formule $d = \frac{v^{2}}{203{,}2}$ en langage tableur : la vitesse est dans B1 ; quelle opération élève au carré ? Éliminer les deux formules qui ne calculent pas $v^{2}$.

#### Solution
**Partie 2, question 1.** La bonne formule est :

```text
=B1*B1/203.2
```

car elle calcule $B1 \times B1 = v^{2}$, puis divise par 203,2. Les deux autres conviennent moins :

- `=2*B1/203.2` calcule $\frac{2v}{203{,}2}$ (double la vitesse au lieu de l'élever au carré) ;
- `=B1+B1/203.2` calcule $v + \frac{v}{203{,}2}$ (ajoute au lieu de multiplier).

Étirée vers la droite, la formule recopiée devient automatiquement `=C1*C1/203.2`, `=D1*D1/203.2`… et donne la distance de freinage pour chaque vitesse de la première ligne.

> [!PIEGE]
> Au tableur, `=B1*B1` et `=B1^2` élèvent au carré ; `2*B1` et `B1+B1` valent $2v$. Lire chaque formule en la traduisant en mathématiques avant de choisir.

### Q30
> [!INDICATION]
> Remplacer $v$ par 90 dans la formule, calculer $90^{2}$, diviser par 203,2, comparer à 40 m.

#### Solution
**Partie 2, question 2.**

$$d = \frac{v^{2}}{203{,}2} = \frac{90^{2}}{203{,}2}$$

$$d = \frac{8\,100}{203{,}2} \approx 39{,}9\ \text{m}$$

**La distance de freinage à 90 km/h est bien d'environ 40 m.**

### Q31
> [!INDICATION]
> Relire le schéma de l'énoncé : la distance d'arrêt se compose de deux morceaux mis bout à bout, tous deux déjà calculés à 90 km/h.

#### Solution
**Partie 3.** Distance d'arrêt = distance de réaction + distance de freinage. À 90 km/h :

$$25 + 40 = 65$$

La distance d'arrêt d'un véhicule roulant à 90 km/h est **65 m**.

> [!PIEGE]
> Ne pas additionner les vitesses ni confondre les distances : les 25 m viennent de la lecture graphique (partie 1), les 40 m de la formule (partie 2) ; les parties étant indépendantes dans les calculs, c'est ici qu'on les réunit.

## Exercice 7 — Budget de peinture d'une piscine (9 points)

**Rappel de cours.** Aire d'un rectangle : longueur × largeur. Les parois verticales d'une piscine rectangulaire forment, mises bout à bout, le périmètre du fond : leur aire totale vaut périmètre × profondeur. Le nombre d'objets à acheter (pots, packs…) s'arrondit **par excès** : on achète des pots entiers. Budget = nombre d'objets × prix unitaire.

### Q32
> [!INDICATION]
> Décomposer en quatre étapes : (1) aire du sol ; (2) aire des quatre parois (périmètre × profondeur) ; (3) surface réelle avec les deux couches ; (4) nombre de pots (arrondi par excès) puis budget.

> [!INDICATION]
> Attention au piège de l'arrondi : 4,16 pots ne veut pas dire 4 pots.

#### Solution
**Budget à prévoir.**

**1. Sol** (rectangle 8 m × 4 m) :

$$8 \times 4 = 32\ \text{m}^2$$

**2. Parois intérieures.** Périmètre du fond :

$$2 \times (8 + 4) = 24\ \text{m}$$

Aire des parois (hauteur = profondeur 1,70 m) :

$$24 \times 1{,}70 = 40{,}8\ \text{m}^2$$

**3. Surface pour une couche :**

$$32 + 40{,}8 = 72{,}8\ \text{m}^2$$

**4. Deux couches de peinture :**

$$72{,}8 \times 2 = 145{,}6\ \text{m}^2$$

**5. Nombre de pots** (un pot couvre 35 m²) :

$$\frac{145{,}6}{35} \approx 4{,}16$$

Il faut **5 pots** : 4 pots ne couvriraient que $4 \times 35 = 140$ m², insuffisant pour 145,6 m².

**6. Budget :**

$$5 \times 12\,000 = 60\,000\ \text{F}$$

**Il faut prévoir 60 000 F pour les travaux de peinture.**

> [!METHODE]
> Problème « budget » : remonter la chaîne surface → nombre d'unités (arrondi par excès) → coût. Justifier l'arrondi en une phrase (« 4 pots ne suffisent pas ») : c'est un point de rédaction.

> [!PIEGE]
> Oublier une des deux couches (le sujet en impose deux) double ou divise le résultat par deux. Ne pas non plus peindre la surface de l'eau : le sol et les parois intérieures seulement.

## Exercice 8 — Phare Amédée : Thalès et Scratch (13 points)

**Rappel de cours.** Théorème de Thalès : si deux droites parallèles $(AB)$ et $(HP)$ coupent deux droites sécantes en O, aux points A, H d'une part et B, P d'autre part, alors

$$\frac{OA}{OH} = \frac{OB}{OP} = \frac{AB}{HP}$$

Pour l'utiliser, on vérifie d'abord les trois conditions : alignement des points, appartenance aux bons segments, parallélisme. En programmation Scratch, le lutin avance tout droit (« avancer de … ») et change de direction (« tourner de … degrés ») ; l'angle de rotation est l'angle **extérieur** du tracé (supplémentaire de l'angle intérieur) ; pour refermer un polygone, la somme des rotations doit valoir 360°.

### Q33
> [!INDICATION]
> Situer les points sur le schéma : O (bouée), A (pied de la balise) et H (pied du phare) sont sur la surface de l'eau. OH se décompose en deux distances données, à additionner.

#### Solution
**1.** La bouée O, le pied de la balise A et le pied du phare H sont alignés à la surface de l'eau, la balise entre la bouée et le phare. La balise est à 151 m de la bouée ($OA = 151$ m) et à 260 m du phare ($AH = 260$ m) :

$$OH = OA + AH = 151 + 260 = 411$$

$$OH = 411\ \text{m}$$

### Q34
> [!INDICATION]
> Vérifier la configuration de Thalès : que B est sur [OP], que A est sur [OH], que (AB) et (HP) sont parallèles ; puis écrire les rapports et isoler AB.

> [!INDICATION]
> Seul le rapport $\frac{AB}{HP}$ fait intervenir la longueur cherchée : l'écrire avec $\frac{OA}{OH}$, dont toutes les valeurs sont connues.

#### Solution
**2.** Dans les triangles $OAB$ et $OHP$ :

- A appartient à $[OH]$ et B appartient à $[OP]$ (O, B, P alignés, la bouée O étant hors de l'eau) ;
- les droites $(AB)$ et $(HP)$ sont parallèles (donné).

Le théorème de Thalès donne :

$$\frac{AB}{HP} = \frac{OA}{OH}$$

On remplace : $HP = 56$ m (hauteur du phare), $OA = 151$ m, $OH = 411$ m :

$$\frac{AB}{56} = \frac{151}{411}$$

$$AB = \frac{56 \times 151}{411} = \frac{8\,456}{411} \approx 20{,}57$$

$$AB \approx 20{,}6\ \text{m}$$

La balise mesure environ **20,6 m** de haut (arrondi au dixième de mètre).

> [!PIEGE]
> Avant d'écrire les rapports, vérifier que la figure est bien une configuration de Thalès (ici les triangles sont « emboîtés », sommet commun O) et que le segment inconnu est au numérateur : une erreur de position donne l'inverse de la valeur. Rédiger en citant les hypothèses puis le théorème, la question demande les étapes.

### Q35
> [!INDICATION]
> Sur la figure du sujet, relever les angles donnés et la nature de la figure (triangle ? quadrilatère ?) ; utiliser la somme des angles (180° ou 360°) ou des angles supplémentaires.

#### Solution
**3.** La figure n'est pas restituée dans la source texte : la valeur numérique de $\hat{a}$ ne peut pas être donnée sans invention. **Limite signalée.**

Méthode complète :

- dans un triangle : $\hat{a} = 180° - (\text{somme des deux angles connus})$ ;
- dans un quadrilatère : la somme des angles vaut 360° ;
- si $\hat{a}$ et un angle codé forment un angle plat (sommet commun, côtés dans le prolongement l'un de l'autre) : $\hat{a} = 180° - \text{angle codé}$ ;
- si deux droites parallèles sont coupées par une sécante, les angles alternes-internes sont égaux.

Cette valeur sert ensuite aux scripts : l'angle de rotation du lutin est l'angle extérieur du motif, c'est-à-dire $180° - \hat{a}$ si $\hat{a}$ est l'angle intérieur au sommet.

### Q36
> [!INDICATION]
> Décrire le motif en pointillé : combien de segments ? quelles longueurs ? quels angles aux sommets ? Le script doit reproduire exactement cette suite « avancer / tourner ».

#### Solution
**4.** Les scripts de l'annexe sont des images non restituées : les valeurs à recopier ne peuvent pas être lues. **Limite signalée.**

Méthode complète : le script 1 part du point A orienté dans la direction du premier segment (« s'orienter à … degrés », ou bloc « avancer » après un réglage initial), puis enchaîne, pour chaque segment du motif en pointillé jusqu'à B :

```text
avancer de (longueur du segment)
tourner de ↻ (angle extérieur au sommet suivant) degrés
```

Les longueurs sont celles du motif (unités du sujet), et chaque angle de rotation vaut $180° - \text{angle intérieur}$ du sommet du motif — en particulier celui qui se déduit de $\hat{a}$ calculé à la question 3.

### Q37
> [!INDICATION]
> Le contour complet est le motif répété plusieurs fois avec une rotation régulière. Quelle doit être la somme de toutes les rotations pour que le lutin revienne à son point et son orientation de départ ?

#### Solution
**5.** Le script final n'est pas restitué dans la source texte. **Limite signalée.**

Méthode complète : le contour de la sculpture s'obtient en répétant le motif, chaque reprise étant suivie d'une rotation du même angle :

```text
répéter (n) fois
    [motif du script 1]
    tourner de ↻ (360 / n) degrés
```

Pour que le tracé se referme, le lutin doit, après $n$ motifs, avoir tourné d'un tour complet : la somme des rotations vaut 360°, donc chaque rotation vaut $\frac{360°}{n}$. Le nombre $n$ de motifs et l'angle se lisent sur le contour de la sculpture du sujet (par exemple, un contour à $n$ pointes symétriques se trace avec $n$ motifs et des rotations de $\frac{360°}{n}$).

> [!METHODE]
> Pour tout script Scratch qui dessine un contour fermé : total des rotations = 360°. Et pour chaque sommet du tracé : rotation = angle extérieur = 180° − angle intérieur. Ces deux règles suffisent à compléter la plupart des sujets de brevet.

## Bilan

**Méthodes à retenir** :

- Vrai/faux justifié (ex. 1) : toujours poser le calcul (pourcentage, simplification par le PGCD, résolution ou vérification d'équation) ; pour un volume de boule, partir du **rayon** ; pour un dénombrement de codes, multiplier les choix de chaque position.
- Statistiques (ex. 2) : moyenne = somme ÷ effectif ; étendue = max − min ; médiane = valeur centrale de la série **triée** ; pourcentage = part ÷ total × 100.
- Pythagore (ex. 3) : identifier l'angle droit, écrire l'égalité des carrés, prendre la racine ; la diagonale d'un rectangle est l'hypoténuse du triangle associé ; comparer besoin et disponible dans une même unité avant de conclure.
- Arithmétique (ex. 4) : nombre premier = exactement deux diviseurs ; décomposer par divisions successives ; la divisibilité se lit sur les décompositions (tous les facteurs du diviseur doivent figurer) ; prix après réduction de $t\ \%$ = total × $(1 - \frac{t}{100})$.
- Probabilités (ex. 5) : équiprobabilité → favorable ÷ possible ; événement contraire → $1 - P(A)$.
- Graphique et tableur (ex. 6) : proportionnalité ⇔ droite par l'origine ; une formule tableur se traduit en mathématiques avant d'être choisie ; distance d'arrêt = réaction + freinage.
- Problème ouvert (ex. 7) : décomposer surface → nombre d'unités (arrondi **par excès**) → budget, et justifier chaque arrondi.
- Thalès et Scratch (ex. 8) : vérifier alignement, appartenance, parallélisme, puis rapports avec le segment cherché au numérateur ; en Scratch, rotation = angle extérieur et total des rotations d'un contour fermé = 360°.

**Pré-requis à revoir** : pourcentages et fractions (PGCD), équations du premier degré, formules de volumes (boule, parallélépipède) et aires, trigonométrie et somme des angles, théorèmes de Pythagore et de Thalès (rédaction complète), indicateurs statistiques, probabilités uniformes, tableur (références et recopie), angles de rotation en Scratch.

**Questions classiques transposables** : les affirmations 4 (rayon/diamètre) et 6 (dénombrement) de l'exercice 1, la médiane après tri (ex. 2), le problème d'adhésif (ex. 3), la répartition en boîtes avec reste (ex. 4), les probabilités sur un jeu de cartes (ex. 5), la lecture graphique de proportionnalité et la formule tableur (ex. 6), le budget avec arrondi par excès (ex. 7) et la hauteur par Thalès suivie d'un script Scratch (ex. 8) sont des modèles qui reviennent presque chaque session, en métropole comme dans les académies.

**Limites** : la figure codée (ex. 1, affirmation 5), le graphique de l'annexe (ex. 6) et la figure de l'angle ainsi que les scripts Scratch (ex. 8, questions 3 à 5) sont des images absentes de la source texte. Les méthodes complètes sont fournies pour chacune ; les réponses numériques ne sont affirmées que lorsqu'elles découlent du texte. Détail et points de vigilance dans la revue.
