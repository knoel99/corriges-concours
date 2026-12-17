# DNB Générale — Mathématiques — Métropole — La Réunion Antilles — Guyane 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/732fb6b68425dd854bf636e6b7471bd6d6ed9dea#diff-17ca576dd6b77d93451b61fadf6cc1af706df98875c2cce86df31682c100a2e8) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2021, centres Métropole, La Réunion, Antilles et Guyane (code 21GENMATMEAG1). Durée 2 h, 100 points répartis en cinq exercices de 20 points. Les calculatrices avec mode examen actif ou sans mémoire de type collège sont autorisées. Les réponses doivent être justifiées, sauf pour le QCM de l'exercice 3. Les traces de recherche sont prises en compte.

**Découpage et notions mobilisées :**

- **Exercice 1 — températures à Tours** : statistiques descriptives (moyenne, étendue), usage d'un tableur, pourcentage d'évolution ;
- **Exercice 2 — le Futuroscope** : proportionnalité et division euclidienne, décomposition en facteurs premiers, diviseurs communs et PGCD, théorème de Thalès dans une configuration d'ombres ;
- **Exercice 3 — QCM** : probabilités dans une urne, symétrie axiale, rotation et homothétie sur une figure à vingt motifs ;
- **Exercice 4 — programme de calcul et Scratch** : traduction d'un algorithme en expression littérale, développement, équation produit nul ;
- **Exercice 5 — déchets et composteur** : pourcentage de diminution, trapèze rectangle et théorème de Pythagore, volumes d'un prisme droit et d'un pavé droit, conversion d'unités.

**Difficulté et gestion du temps** : les exercices sont indépendants et de difficulté croissante à l'intérieur de chacun. Les questions de lecture et de calcul direct (exercice 1, Q1 à Q3 ; exercice 2, Q1 et Q3 ; exercice 3 en entier ; exercice 4, Q1 et Q2) rapportent vite des points et ne doivent pas être laissées de côté. Les questions rédigées (Thalès de l'exercice 2, justification de l'exercice 5) demandent une rédaction soignée : citer le théorème, nommer les triangles, conclure avec l'unité. Le QCM de l'exercice 3 ne demande aucune justification au candidat, mais il faut tout de même vérifier sa réponse sur la figure.

## Exercice 1 — Températures mensuelles à Tours en 2019

**Rappel de cours.** La **moyenne** d'une série est la somme des valeurs divisée par leur nombre. L'**étendue** est la différence entre la plus grande et la plus petite valeur. Un tableur calcule une moyenne avec la fonction `MOYENNE`, appliquée à une plage de cellules. Le **pourcentage d'évolution** d'une valeur initiale $V_i$ vers une valeur finale $V_f$ vaut $\dfrac{V_f - V_i}{V_i} \times 100$.

Les températures (en °C) occupent les cellules B2 à M2 :

| Mois | J | F | M | A | M | J | J | A | S | O | N | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Température | 4,4 | 7,8 | 9,6 | 11,2 | 13,4 | 19,4 | 22,6 | 20,5 | 17,9 | 14,4 | 8,2 | 7,8 |

### Q1
> [!INDICATION]
> Repérer la colonne du mois de novembre : c'est le onzième mois de l'année, donc la onzième valeur de la ligne des températures. Lire directement la cellule correspondante.

#### Solution

Novembre est le onzième mois : sa température est lue dans la cellule L2.

$$\boxed{8{,}2\ ^\circ\text{C}}$$

> [!PIEGE]
> Ne pas confondre la colonne du mois avec la cellule N2, réservée à la moyenne annuelle : N2 ne contient aucune température.

### Q2
> [!INDICATION]
> L'étendue mesure l'écart entre les deux valeurs extrêmes de la série. Commencer par repérer la température la plus haute et la température la plus basse dans le tableau, puis les soustraire.

#### Solution

L'étendue d'une série statistique est la différence entre sa plus grande et sa plus petite valeur. Ici, la plus grande température est celle de juillet, 22,6 °C, et la plus petite celle de janvier, 4,4 °C.

$$\text{étendue} = 22{,}6 - 4{,}4 = 18{,}2$$

$$\boxed{18{,}2\ ^\circ\text{C}}$$

> [!METHODE]
> Étendue = maximum − minimum. C'est un indicateur de dispersion : il ne dit rien de la position des valeurs, seulement de leur écart total.

> [!PIEGE]
> L'étendue n'est pas l'écart à la moyenne : ne pas soustraire la moyenne à une valeur.

### Q3
> [!INDICATION]
> Chercher une fonction du tableur qui calcule directement la moyenne d'une plage de cellules. Identifier les deux bornes de la plage : la première température et la dernière.

#### Solution

La plage des douze températures est B2:M2. La formule à saisir en N2 est donc :

$$\boxed{\texttt{=MOYENNE(B2:M2)}}$$

La formule équivalente `=SOMME(B2:M2)/12` convient aussi.

> [!METHODE]
> En tableur, toute formule commence par le signe `=` et une plage s'écrit `PremièreCellule:DernièreCellule`. La fonction `MOYENNE` évite d'écrire la division par le nombre de valeurs.

### Q4
> [!INDICATION]
> Additionner les douze températures du tableau, puis diviser le total par 12. Comparer le quotient à la valeur annoncée dans l'énoncé.

#### Solution

On additionne les douze valeurs du tableau :

$$4{,}4+7{,}8+9{,}6+11{,}2+13{,}4+19{,}4+22{,}6+20{,}5+17{,}9+14{,}4+8{,}2+7{,}8 = 157{,}2$$

La moyenne annuelle est ce total divisé par 12 :

$$\frac{157{,}2}{12} = 13{,}1$$

$$\boxed{13{,}1\ ^\circ\text{C}}$$

La valeur annoncée dans l'énoncé est bien retrouvée.

> [!PIEGE]
> Compter les douze mois, même lorsque deux températures sont identiques. Février et décembre comptent chacun pour une valeur. Le total doit être proche de $12 \times 13 = 156$.

### Q5
> [!INDICATION]
> Calculer d'abord l'augmentation absolue entre 2009 et 2019, puis la rapporter à la valeur de départ, celle de 2009. Comparer le pourcentage obtenu aux trois propositions (7 %, 10 %, 13 %).

#### Solution

L'augmentation absolue entre 2009 et 2019 vaut :

$$13{,}1 - 11{,}9 = 1{,}2$$

Le pourcentage d'augmentation, rapporté à la valeur de 2009, est :

$$\frac{1{,}2}{11{,}9} \times 100 \approx 10{,}08$$

Arrondi à l'unité, il vaut 10 %. La bonne proposition est donc **10 %** (ni 7 % ni 13 %).

$$\boxed{10\ \%}$$

> [!METHODE]
> Pourcentage d'évolution = $\dfrac{\text{valeur finale} - \text{valeur initiale}}{\text{valeur initiale}} \times 100$. Le dénominateur est toujours la valeur de départ, jamais la valeur d'arrivée.

> [!PIEGE]
> Calculer $1{,}2/13{,}1$ donnerait environ 9,2 % : c'est une erreur de référence. La hausse se rapporte à la valeur initiale, 11,9 °C.

## Exercice 2 — Le Futuroscope

**Rappel de cours.** Un **diviseur commun** à deux entiers divise chacun d'eux. Le plus grand de leurs diviseurs communs s'appelle leur **PGCD**. Le **théorème de Thalès** s'applique quand deux droites parallèles coupent deux droites sécantes : les rapports de longueurs correspondants sont égaux.

### Q1
> [!INDICATION]
> 1,9 million de visiteurs ont été enregistrés ; l'objectif est de 2 millions. Calculer la différence entre ces deux nombres, en écrivant les millions avec les mêmes unités.

#### Solution

Il faut compléter 1,9 million par la différence avec 2 millions :

$$2\,000\,000 - 1\,900\,000 = 100\,000$$

$$\boxed{100\,000 \text{ visiteurs de plus}}$$

> [!PIEGE]
> Écrire 1,9 million = 1 900 000 (et non 190 000) : un million vaut $10^6$.

### Q2
> [!INDICATION]
> Répartir 1,9 million de visiteurs sur les jours de l'année 2019. Vérifier d'abord si 2019 est une année bissextile, puis effectuer la division et comparer l'ordre de grandeur au nombre annoncé.

#### Solution

L'année 2019 compte 365 jours (elle n'est pas bissextile). Le nombre moyen de visiteurs par jour est :

$$\frac{1\,900\,000}{365} \approx 5\,205{,}5$$

Ce quotient est proche de 5 200 : l'affirmation est vraie.

$$\boxed{\text{environ } 5\,200 \text{ visiteurs par jour : affirmation vraie}}$$

> [!METHODE]
> « Environ » autorise un arrondi : on calcule la valeur exacte, puis on vérifie qu'elle est proche du nombre annoncé. Une année non bissextile compte 365 jours, une année bissextile 366.

### Q3.a
> [!INDICATION]
> Décomposer chaque nombre en divisant successivement par les plus petits nombres premiers (2, 3, 5, 7…). Écrire le résultat sous forme de produit de puissances.

#### Solution

On décompose chaque nombre en produit de facteurs premiers :

$$126 = 2 \times 3^2 \times 7$$

$$90 = 2 \times 3^2 \times 5$$

> [!METHODE]
> Tester les divisibilités dans l'ordre croissant des nombres premiers et regrouper les facteurs identiques en puissances : $3 \times 3 = 3^2$.

### Q3.b
> [!INDICATION]
> Un diviseur commun ne peut utiliser que les facteurs premiers présents dans les deux décompositions, avec des exposants au plus égaux au plus petit des deux exposants. Énumérer toutes les combinaisons possibles.

#### Solution

Un diviseur commun à 126 et à 90 est un produit de puissances de 2 et de 3, avec l'exposant de 2 entre 0 et 1 et l'exposant de 3 entre 0 et 2 (les facteurs 7 et 5 n'apparaissent que dans l'un des deux nombres). Les diviseurs communs sont donc :

$$\boxed{1\,;\ 2\,;\ 3\,;\ 6\,;\ 9\,;\ 18}$$

> [!PIEGE]
> 7 et 5 ne sont pas des diviseurs communs : ils n'apparaissent que dans une seule des deux décompositions.

### Q3.c
> [!INDICATION]
> Le plus grand nombre de groupes cherché est le plus grand diviseur commun aux deux effectifs, c'est-à-dire leur PGCD. Le déterminer à partir de la liste précédente, puis diviser chaque effectif par ce nombre de groupes.

#### Solution

Pour répartir tous les élèves avec le même nombre de garçons et le même nombre de filles dans chaque groupe, le nombre de groupes doit diviser à la fois 126 et 90. Le plus grand nombre de groupes possible est donc le plus grand diviseur commun (PGCD) trouvé à la question précédente.

$$\mathrm{PGCD}(126\,;\,90) = 18$$

Le professeur peut donc constituer 18 groupes. Dans chaque groupe :

$$126 \div 18 = 7 \text{ garçons}$$

$$90 \div 18 = 5 \text{ filles}$$

$$\boxed{18 \text{ groupes, avec } 7 \text{ garçons et } 5 \text{ filles par groupe}}$$

> [!METHODE]
> Chaque diviseur commun des deux effectifs donne un nombre possible de groupes de même composition. Le PGCD donne le nombre maximal de groupes. On divise ensuite chaque effectif par le nombre de groupes choisi.

### Q4
> [!INDICATION]
> Deux droites perpendiculaires à une même troisième sont parallèles : c'est le cas de Marie et de la tour, toutes deux verticales. Repérer ensuite les deux triangles de la configuration de Thalès et écrire les rapports ; attention, la distance AC est la somme des deux longueurs portées par le sol.

#### Solution

Marie est debout, perpendiculaire au sol, et la Gyrotour est verticale : les droites (ED) et (BC) sont toutes deux perpendiculaires à (AC), donc parallèles. Les points A, E, B sont alignés et les points A, D, C sont alignés. Le théorème de Thalès dans le triangle ABC, avec la droite (ED) parallèle à (BC), donne :

$$\frac{ED}{BC} = \frac{AD}{AC}$$

Or AC = AD + DC = 2 + 54,25 = 56,25 m, ED = 1,60 m et AD = 2 m. Donc :

$$BC = \frac{ED \times AC}{AD} = \frac{1{,}60 \times 56{,}25}{2}$$

$$BC = 1{,}60 \times 28{,}125 = 45$$

$$\boxed{BC = 45\ \text{m}}$$

La Gyrotour mesure 45 m de hauteur.

> [!METHODE]
> Configuration « ombres » : les deux objets sont verticaux donc parallèles, et le rayon de soleil matérialise la sécante. Le rapport des hauteurs est égal au rapport des ombres mesurées depuis le même point.

> [!PIEGE]
> Utiliser 54,25 m comme longueur AC est l'erreur classique : 54,25 m est la distance DC entre Marie et la tour, tandis que l'ombre de la tour va de A à C, soit 2 + 54,25 = 56,25 m.

## Exercice 3 — QCM : probabilités et transformations

**Rappel de cours.** Dans une situation d'équiprobabilité, la probabilité d'un événement est le quotient du nombre de cas favorables par le nombre de cas possibles. La probabilité de l'événement contraire est $1 - p$. Une symétrie axiale conserve les distances ; une rotation de centre O transforme un motif en un motif situé à la même distance de O ; une homothétie de rapport positif $k$ multiplie les longueurs par $k$ et les aires par $k^2$.

### Partie A

### Q1
> [!INDICATION]
> Compter le nombre total de jetons de l'urne, puis comparer le numérateur 7 de la probabilité proposée au nombre de jetons de chaque couleur.

#### Solution

L'urne contient 7 + 4 + 3 + 2 = 16 jetons. La probabilité d'obtenir un jeton vert est le nombre de jetons verts divisé par le nombre total de jetons :

$$\frac{7}{16}$$

La probabilité 7/16 correspond donc à l'événement « obtenir un jeton vert ».

$$\boxed{\text{Réponse C}}$$

> [!PIEGE]
> « Rouge ou jaune » donnerait $6/16$ et « pas vert » donnerait $9/16$ : aucun des deux ne vaut $7/16$.

### Q2
> [!INDICATION]
> Passer par l'événement contraire : tirer un jeton bleu est facile à calculer, et « ne pas tirer un bleu » est son contraire.

#### Solution

Il y a 3 jetons bleus sur 16. La probabilité de ne pas tirer un jeton bleu est le complément :

$$1 - \frac{3}{16} = \frac{13}{16}$$

$$\boxed{\text{Réponse A}}$$

> [!METHODE]
> Pour « au moins un » ou « ne pas », penser à l'événement contraire : $P(\overline{A}) = 1 - P(A)$.

### Partie B

### Q3
> [!INDICATION]
> Repérer l'axe horizontal (d) qui passe par O. Chercher le motif situé à la verticale du motif 20, de l'autre côté de l'axe et à la même distance de celui-ci.

#### Solution

La droite (d) est l'axe horizontal passant par le centre O de la figure. La symétrie d'axe (d) échange la partie haute et la partie basse de la figure : le motif 20, situé en haut à gauche, a pour image le motif situé en bas à gauche, c'est-à-dire le motif 17.

$$\boxed{\text{Réponse A : le motif 17}}$$

> [!PIEGE]
> Le motif 15, en bas à droite, est le symétrique du motif 12 par rapport à (d). Le motif 13 a pour symétrique le motif 14.

### Q4
> [!INDICATION]
> Mesurer l'angle au centre entre deux motifs voisins d'une même couronne : la figure compte vingt motifs, dont dix par couronne. Compter ensuite combien de secteurs séparent le motif 1 du motif 3 dans le sens de la rotation.

#### Solution

La figure comporte vingt motifs répartis en deux couronnes de dix motifs ; deux motifs voisins d'une même couronne sont séparés par un angle de 36° au centre O. Le motif 3 est le deuxième motif après le motif 1 dans le sens des aiguilles d'une montre, soit un décalage angulaire de :

$$2 \times 36° = 72°$$

$$\boxed{\text{Réponse B : rotation de centre O et d'angle } 72°}$$

> [!METHODE]
> Sur une figure régulière à $n$ motifs autour d'un centre, l'angle entre deux motifs voisins vaut $360°/n$. Ici $n = 10$ par couronne, ce que confirme l'angle $\widehat{AOB} = 36°$ donné par l'énoncé.

### Q5
> [!INDICATION]
> Relier le rapport de l'homothétie au facteur par lequel sont multipliées les aires. Le rapport est ici celui qui transforme le motif 1 en le motif 11.

#### Solution

Le motif 11 est l'image du motif 1 par l'homothétie de centre O et de rapport 2. Une homothétie de rapport $k$ multiplie les aires par $k^2$ :

$$2^2 = 4$$

L'aire du motif 11 est donc égale à 4 fois l'aire du motif 1.

$$\boxed{\text{Réponse B : à 4 fois l'aire du motif 1}}$$

> [!PIEGE]
> Une homothétie de rapport 2 double les longueurs mais quadruple les aires : répondre « au double » est l'erreur attendue.

## Exercice 4 — Programme de calcul et script Scratch

**Rappel de cours.** Un programme de calcul se traduit en une expression littérale en remplaçant le nombre de départ par une lettre et en suivant les opérations dans l'ordre. Développer un produit de deux binômes utilise la double distributivité. Un produit est nul si et seulement si l'un de ses facteurs est nul : c'est la propriété qui permet de résoudre une équation produit nul.

### Q1
> [!INDICATION]
> Appliquer les quatre étapes du programme au nombre 4, dans l'ordre : carré, puis ajout du triple, puis soustraction de 10. Attention à l'ordre des opérations.

#### Solution

Pour un nombre de départ égal à 4 : le carré vaut $4^2 = 16$, on ajoute le triple de 4, soit 12, puis on soustrait 10 :

$$16 + 12 - 10 = 18$$

$$\boxed{18}$$

La vérification demandée est faite.

### Q2
> [!INDICATION]
> Reprendre les quatre étapes avec le nombre −3. Surveiller les signes : le carré d'un négatif est positif, le triple d'un négatif est négatif.

#### Solution

Pour un nombre de départ égal à −3 : le carré vaut $(-3)^2 = 9$, le triple vaut $3 \times (-3) = -9$, puis on soustrait 10 :

$$9 + (-9) - 10 = -10$$

$$\boxed{-10}$$

> [!PIEGE]
> Les parenthèses autour de −3 sont indispensables. On a $(-3)^2 = 9$, tandis que $-3^2 = -9$.

### Q3
> [!INDICATION]
> Faire correspondre chaque étape du programme à une variable du script : `x` est le nombre choisi, `y` son carré (déjà calculé en ligne 4), `z` doit recevoir le carré augmenté du triple, `Résultat` la valeur finale. Compléter les deux opérations manquantes avec les variables et les nombres du programme.

#### Solution

Le programme se lit : choisir un nombre, prendre son carré, ajouter son triple, soustraire 10. Dans le script, la variable `x` reçoit le nombre choisi, `y` reçoit son carré, `z` reçoit le carré augmenté du triple, et `Résultat` reçoit la valeur finale. Les lignes 5 et 6 se complètent ainsi :

```text
1  quand le drapeau vert est cliqué
2  demander « Choisis un nombre » et attendre
3  mettre x à Réponse
4  mettre y à x * x
5  mettre z à y + (x * 3)
6  mettre Résultat à (z - 10)
7  dire (regroupe « Le nombre final est » et Résultat) pendant 2 secondes
```

En ligne 5, les deux cases vides reçoivent `x` et `3` (dans un ordre quelconque) ; en ligne 6, elles reçoivent `z` et `10`.

> [!METHODE]
> Dans Scratch, `mettre … à …` affecte une valeur à une variable ; les opérations s'imbriquent dans les ovales. Traduire d'abord le programme en français, puis remplacer chaque étape par l'opérateur correspondant.

### Q4.a
> [!INDICATION]
> Remplacer « le nombre de départ » par $x$ et écrire chaque étape du programme comme une opération sur $x$. Regrouper les termes pour obtenir l'expression finale.

#### Solution

On applique le programme au nombre $x$ : le carré est $x^2$, on ajoute le triple $3x$, puis on retranche 10. Le résultat final est :

$$\boxed{x^2 + 3x - 10}$$

### Q4.b
> [!INDICATION]
> Développer le produit de deux binômes par double distributivité, puis réduire les termes en $x$.

#### Solution

On développe le produit proposé :

$$(x + 5)(x - 2) = x^2 - 2x + 5x - 10$$

$$(x + 5)(x - 2) = x^2 + 3x - 10$$

On retrouve bien l'expression de la question précédente : le résultat peut s'écrire sous la forme $(x + 5)(x - 2)$.

> [!METHODE]
> Double distributivité : chaque terme du premier facteur multiplie chaque terme du second. Ici $x \times x$, $x \times (-2)$, $5 \times x$ et $5 \times (-2)$.

### Q4.c
> [!INDICATION]
> Écrire que le résultat vaut 0, puis utiliser la forme factorisée de la question précédente. Chercher pour quelle valeur de $x$ chacun des facteurs s'annule.

#### Solution

On cherche les nombres $x$ tels que le résultat soit nul :

$$(x + 5)(x - 2) = 0$$

Un produit est nul si et seulement si au moins un de ses facteurs est nul. On distingue donc deux cas.

- Si $x + 5 = 0$, alors $x = -5$.
- Si $x - 2 = 0$, alors $x = 2$.

$$\boxed{\text{Il faut choisir } -5 \text{ ou } 2}$$

> [!PIEGE]
> N'écrire que la solution positive 2 est une erreur : l'équation produit nul fournit deux solutions, dont une négative.

## Exercice 5 — Déchets et composteur

**Rappel de cours.** Prendre $t$ % d'une quantité revient à la multiplier par $t/100$. Le trapèze rectangle se décompose en un rectangle et un triangle rectangle, ce qui permet d'appliquer le théorème de Pythagore. Le volume d'un prisme droit vaut aire de la base × hauteur, celui d'un pavé droit longueur × largeur × hauteur. Enfin, $1\ \text{m}^3 = 1\,000\ \text{dm}^3 = 1\,000\,000\ \text{cm}^3$.

### Q1
> [!INDICATION]
> La baisse de 6,5 % s'applique à la production de 2007, c'est-à-dire à 5,2 tonnes. Calculer 6,5 % de 5,2 t, puis convertir éventuellement en kilogrammes.

#### Solution

La diminution entre 2007 et 2017 est de 6,5 % de la production de 2007, soit :

$$5{,}2 \times \frac{6{,}5}{100} = 0{,}338$$

$$\boxed{0{,}338\ \text{t} = 338\ \text{kg par habitant}}$$

> [!METHODE]
> Pourcentage de diminution : diminution = valeur initiale × taux. La valeur initiale est celle de 2007, pas celle de 2017.

### Q2.a
> [!INDICATION]
> Repérer le quadrilatère ADHB et utiliser les angles droits codés sur la figure pour établir que c'est un rectangle. Quelle longueur peut-on alors retrancher à CB pour obtenir CH ?

#### Solution

Le trapèze ABCD a pour petit côté AD = 39 cm et pour grand côté CB = 67 cm. Le quadrilatère ADHB a trois angles droits, en A, en B et en H. C'est donc un rectangle et HB = AD = 39 cm. Le point H appartient au segment [CB], donc :

$$
\begin{aligned}
CH &= CB - HB \\
   &= 67 - 39 \\
   &= 28
\end{aligned}
$$

$$\boxed{CH = 28\ \text{cm}}$$

> [!PIEGE]
> Le sommet A est à la verticale de B. Toute la différence de longueur entre les deux bases se retrouve donc du côté de C. Il serait faux de la diviser par deux.

### Q2.b
> [!INDICATION]
> Identifier le triangle rectangle de la figure et son hypoténuse : c'est le côté oblique du trapèze, dont la longueur est donnée. Appliquer le théorème de Pythagore pour isoler la hauteur DH.

#### Solution

Le triangle DCH est rectangle en H. Son hypoténuse est DC = 53 cm et l'un de ses côtés de l'angle droit est CH = 28 cm. Le théorème de Pythagore donne :

$$DH^2 = DC^2 - CH^2 = 53^2 - 28^2$$

$$DH^2 = 2\,809 - 784 = 2\,025$$

$$DH = \sqrt{2\,025} = 45$$

$$\boxed{DH = 45\ \text{cm}}$$

> [!METHODE]
> Pythagore : dans un triangle rectangle, le carré de l'hypoténuse est la somme des carrés des deux autres côtés. Pour trouver un côté de l'angle droit, soustraire le carré de l'autre côté de celui de l'hypoténuse.

### Q2.c
> [!INDICATION]
> Appliquer la formule de l'aire du trapèze rappelée par le sujet, avec le petit côté, le grand côté et la hauteur trouvée à la question précédente.

#### Solution

L'aire du trapèze ABCD est donnée par le rappel du sujet :

$$\mathcal{A} = \frac{(\text{petit côté} + \text{grand côté}) \times \text{hauteur}}{2}$$

La hauteur du trapèze est DH = 45 cm. Donc :

$$\mathcal{A} = \frac{(39 + 67) \times 45}{2} = \frac{106 \times 45}{2}$$

$$\mathcal{A} = 53 \times 45 = 2\,385$$

$$\boxed{\mathcal{A} = 2\,385\ \text{cm}^2}$$

### Q2.d
> [!INDICATION]
> Décomposer le composteur en deux solides, le prisme droit de base ABCD et le pavé droit placé dessous. Pour trouver la hauteur du pavé, retrancher de la hauteur totale celle du trapèze. Calculer chaque volume, les additionner, puis convertir le total en mètres cubes.

#### Solution

Le composteur est composé de deux solides.

**Le prisme droit** a pour base le trapèze ABCD, d'aire 2 385 cm², et pour hauteur la largeur du composteur, 70 cm :

$$V_{\text{prisme}} = 2\,385 \times 70 = 166\,950\ \text{cm}^3$$

**Le pavé droit** mesure 70 cm de largeur et 67 cm de profondeur. Pour obtenir sa hauteur, on retranche la hauteur du trapèze (45 cm) de la hauteur totale du composteur (1,1 m, soit 110 cm).

$$110 - 45 = 65\ \text{cm}$$

Son volume vaut donc :

$$V_{\text{pavé}} = 70 \times 67 \times 65 = 304\,850\ \text{cm}^3$$

Le volume total du composteur est la somme :

$$V = 166\,950 + 304\,850 = 471\,800\ \text{cm}^3$$

Or $471\,800\ \text{cm}^3 = 471{,}8\ \text{dm}^3 = 0{,}471\,8\ \text{m}^3$.

$$\boxed{V \approx 0{,}47\ \text{m}^3}$$

Cette contenance est proche de 0,5 m³ : l'affirmation « il a une contenance d'environ 0,5 m³ » est **vraie**.

> [!METHODE]
> Solide composé : le découper en solides usuels, calculer chaque volume séparément, puis additionner. Toujours repérer la hauteur propre à chaque partie avant de multiplier.

> [!PIEGE]
> Deux erreurs classiques : prendre 110 cm comme hauteur du pavé (oublier de retirer les 45 cm de hauteur du trapèze) et se tromper dans la conversion (1 m³ = 1 000 000 cm³, donc 471 800 cm³ = 0,4718 m³ et non 47,18 m³).

## Bilan

**Méthodes à retenir :**

- **Statistiques et tableur** (exercice 1) : moyenne = somme divisée par l'effectif ; étendue = maximum − minimum ; fonction `MOYENNE` sur une plage ; pourcentage d'évolution rapporté à la valeur initiale.
- **Arithmétique** (exercice 2) : décomposition en facteurs premiers, diviseurs communs obtenus en combinant les facteurs communs sans dépasser leurs exposants dans chaque nombre, PGCD pour former le plus grand nombre de groupes de même composition.
- **Thalès** (exercice 2) : identifier deux droites parallèles (deux perpendiculaires à une même troisième), écrire les rapports dans le bon ordre, et prendre la longueur totale de l'ombre depuis le point de départ.
- **Transformations et probabilités** (exercice 3) : événement contraire, symétrie axiale, angle entre motifs voisins ($360°$/nombre de motifs par couronne), homothétie et effet sur les aires (rapport au carré).
- **Calcul littéral et algorithmique** (exercice 4) : traduire un programme en expression, double distributivité, équation produit nul avec ses deux solutions.
- **Volumes** (exercice 5) : pourcentage de baisse, trapèze rectangle décomposé en rectangle et triangle rectangle, Pythagore dans ce triangle, volume d'un prisme droit et d'un pavé droit, conversion des cm³ en m³.

**Pré-requis à revoir** : opérations sur les nombres relatifs et les fractions, priorités opératoires, formules d'aire du trapèze et de volume des solides usuels, théorème de Pythagore et sa réciproque, théorème de Thalès, propriétés des transformations du plan, résolution d'une équation produit nul.

**Questions classiques transposables** : lecture d'un tableau et moyenne (exercice 1) ; partage équitable par le PGCD et hauteur inaccessible par les ombres (exercice 2) ; QCM de probabilités et de transformations (exercice 3) ; programme de calcul, Scratch et équation produit (exercice 4) ; solide composé d'un prisme et d'un pavé avec vérification d'une contenance annoncée (exercice 5).

**Points de vigilance transversaux** : justifier les réponses sauf au QCM de l'exercice 3, arrondir comme demandé, écrire les unités, et vérifier l'ordre de grandeur des résultats (une hauteur de tour de 45 m, un composteur de 0,47 m³, un pourcentage de 10 % sont plausibles).
