# DNB Générale — Mathématiques (décembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d769b973f0bbc8b05f32d6a9474e4f66fe213e2#diff-81a17202573212e26e7a5ff456cae40759ddc72c4c28c203c6862e42654637ac) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session de décembre 2021 (sujet 21GENMATNC3), durée 2 h, notée sur 100 points, calculatrice en mode examen actif ou sans mémoire de type collège autorisée, annexe (pages 9/10 et 10/10 : graphique de l'exercice 6, scripts Scratch de l'exercice 8) à rendre avec la copie. Le contexte est calédonien : météo de Nouméa, protection des vitres d'un immeuble lors d'une préalerte cyclonique, pâtisserie qui vend en francs, phare Amédée.

**Découpage et notions mobilisées** — huit exercices indépendants :

- **Exercice 1 (18 pts)** : six affirmations vrai/faux à justifier — pourcentages, fractions et PGCD, équations du premier degré, volume de la boule, trigonométrie et angles, dénombrement ;
- **Exercice 2 (10 pts)** : statistiques descriptives — moyenne, étendue, médiane, pourcentage ;
- **Exercice 3 (10 pts)** : théorème de Pythagore et problème concret (conversions d'unités, comparaison besoin/disponible) ;
- **Exercice 4 (14 pts)** : arithmétique — nombres premiers, décomposition en facteurs premiers, divisibilité, division euclidienne, partage, pourcentage de réduction ;
- **Exercice 5 (12 pts)** : probabilités — équiprobabilité, événement contraire ;
- **Exercice 6 (14 pts)** : lecture graphique et proportionnalité, tableur, calculs de distances de conduite ;
- **Exercice 7 (9 pts)** : problème de mensuration ouvert — aires du rectangle et du parallélépipède, arrondi par excès, budget ;
- **Exercice 8 (13 pts)** : théorème de Thalès, angles, programmation Scratch.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit 1,2 minute par point. Les exercices 1, 2, 3 et 4 sont très rentables (calculs directs) : les traiter d'abord en environ 45 minutes. À l'exercice 7 (9 points), l'énoncé précise que toute trace de recherche, même inaboutie, sera prise en compte. Les questions 3 à 5 de l'exercice 8 (Scratch) se préparent au brouillon en décomposant le tracé. Justifier chaque réponse de l'exercice 1 et faire apparaître les différentes étapes des calculs aux exercices 3 et 8.

## Exercice 1 — Vrai ou faux justifié (18 points)

**Rappel de cours.** Un pourcentage est une proportion sur 100 : prendre $p\ \%$ d'une quantité, c'est la multiplier par $\frac{p}{100}$ ; en particulier 50 % = la moitié, 25 % = le quart. Une fraction est **irréductible** quand numérateur et dénominateur sont premiers entre eux ; on l'obtient en divisant les deux termes par leur plus grand diviseur commun (PGCD). Une **équation** du premier degré se résout en isolant l'inconnue (on regroupe les $x$ d'un côté, les nombres de l'autre) ; vérifier en remplaçant $x$ par la valeur trouvée est un bon réflexe. Le **volume d'une boule** de rayon $R$ est $V = \frac{4}{3}\pi R^{3}$ — attention, la donnée est souvent un diamètre. Dans un triangle rectangle, la **trigonométrie** relie un angle aigu aux rapports de longueurs ; la somme des angles d'un triangle vaut toujours 180°. Enfin, pour compter des **codes** (ou tirages successifs), on multiplie les nombres de possibilités à chaque étape si ces nombres restent les mêmes quels que soient les choix précédents.

### Q1
> [!INDICATION]
> Traduire « 50 % de » : c'est une fraction simple de la quantité. Calculer, puis comparer au nombre annoncé.

#### Solution
**Affirmation 1.** 50 % de 10 350, c'est la moitié de 10 350 :

$$
\begin{aligned}
50\ \% \times 10\,350 &= \frac{10\,350}{2} \\
&= 5\,175
\end{aligned}
$$

Or $5\,175 \neq 10\,300$ : l'affirmation est **fausse**.

> [!PIEGE]
> On obtient 10 300 en retirant 50 unités à 10 350. Prendre 50 % d'un nombre revient à le diviser par deux.

### Q2
> [!INDICATION]
> Simplifier la fraction par le PGCD de 42 et 18, puis se demander si le résultat peut encore être simplifié.

#### Solution
**Affirmation 2.** On décompose : $42 = 2 \times 3 \times 7$ et $18 = 2 \times 3^{2}$, donc $\text{PGCD}(42\,;\,18) = 6$ :

$$
\begin{aligned}
\frac{42}{18} &= \frac{42 \div 6}{18 \div 6} \\
&= \frac{7}{3}
\end{aligned}
$$

7 et 3 sont premiers entre eux : aucun diviseur commun (autre que 1) ne reste. $\dfrac{7}{3}$ est bien la forme irréductible : l'affirmation est **vraie**.

> [!METHODE]
> Pour rendre une fraction irréductible, on peut décomposer le numérateur et le dénominateur en facteurs premiers puis simplifier par tous les facteurs communs. Les deux termes restants sont alors premiers entre eux.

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
> Deux moyens indépendants de trancher un « la solution est 3 » : résoudre l'équation, ou substituer 3 et comparer les deux membres. Dans les deux cas, écrire le calcul, car l'énoncé demande de justifier chaque réponse.

### Q4
> [!INDICATION]
> Attention au piège classique : la formule du volume utilise le rayon, or l'énoncé donne le diamètre. Calculer d'abord $R$.

> [!INDICATION]
> Comparer la valeur obtenue à 42 213 cm³. Par quel facteur le volume serait-il multiplié si l'on doublait le rayon ?

#### Solution
**Affirmation 4.** Diamètre 21,6 cm, donc rayon $R = 21{,}6 \div 2 = 10{,}8$ cm :

$$
\begin{aligned}
V &= \frac{4}{3}\pi R^{3} \\
&= \frac{4}{3}\pi \times 10{,}8^{3} \\
&\approx 5\,277\ \text{cm}^3
\end{aligned}
$$

L'arrondi à l'unité est 5 277 cm³, et non 42 213 cm³ : l'affirmation est **fausse**.

On reconnaît l'erreur commise : avec le diamètre à la place du rayon,

$$\frac{4}{3}\pi \times 21{,}6^{3} \approx 42\,213\ \text{cm}^3$$

on retrouve la valeur annoncée après arrondi à l'unité. Doubler le rayon multiplie le volume par $2^{3} = 8$.

> [!PIEGE]
> Utiliser le diamètre comme rayon donne un volume huit fois trop grand. Il faut aussi arrondir à la fin du calcul, car $5\,277 \times 8 = 42\,216$.

### Q5
> [!INDICATION]
> Repérer l'angle droit. Par rapport à l'angle de sommet $N$, quels sont le côté opposé et le côté adjacent ?

> [!INDICATION]
> Quel rapport trigonométrique utilise ces deux côtés sans faire intervenir l'hypoténuse ?

#### Solution
**Affirmation 5.** Le triangle $DNB$ est rectangle en $B$. Par rapport à l'angle $\widehat{DNB}$, le côté opposé est $[DB]$ de longueur 4 cm et le côté adjacent est $[BN]$ de longueur 12 cm. On utilise la tangente.

$$
\begin{aligned}
\tan(\widehat{DNB}) &= \frac{DB}{BN} \\
&= \frac{4}{12} \\
&= \frac{1}{3}
\end{aligned}
$$

En mode degrés, la touche $\tan^{-1}$ de la calculatrice donne $\widehat{DNB} \approx 18{,}43^\circ$. L'arrondi à l'unité est donc **18°**. L'affirmation est **vraie**.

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
> Pour chaque premier chiffre, on a ici le même nombre de choix pour le deuxième. On peut donc multiplier ces nombres de choix. L'énumération exhaustive (quand elle est courte, comme ici) sert de vérification.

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
> L'erreur classique est de prendre la médiane dans l'ordre du tableau (la 5e valeur du tableau est 47 mm, en août). Toujours trier avant de lire la médiane.

### Q10
> [!INDICATION]
> Compter les mois où il est tombé plus de 100 mm de pluie. Diviser cet effectif par le nombre total de mois, puis convertir la proportion en pourcentage.

#### Solution
**4.** Mois au-dessus de 100 mm : avril (147), mai (199), octobre (104) — soit 3 mois sur 9 (les valeurs 40, 45, 47, 54, 63, 67 sont en dessous de 100) :

$$\frac{3}{9} \times 100 \approx 33{,}3$$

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

$$
\begin{aligned}
BI^{2} &= 210^{2} + 155^{2} \\
&= 44\,100 + 24\,025 \\
&= 68\,125
\end{aligned}
$$

$$
\begin{aligned}
BI &= \sqrt{68\,125} \\
&\approx 261{,}0\ \text{cm}
\end{aligned}
$$

Conclusion : $BI \approx 261$ cm au cm près.

> [!METHODE]
> Rédaction type d'un calcul de Pythagore : (1) nommer le triangle rectangle et l'angle droit ; (2) citer le théorème ; (3) écrire l'égalité avec les valeurs ; (4) calculer le carré ; (5) prendre la racine ; (6) conclure avec l'unité. L'énoncé demande explicitement de faire apparaître les différentes étapes.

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
**3.** Besoin total estimé pour les 15 vitres :

$$15 \times 5{,}22 = 78{,}3\ \text{m}$$

Disponible :

$$7 \times 10 = 70\ \text{m}$$

Comme $78{,}3 > 70$, **Joanne n'a pas assez d'adhésif**. Il lui manque environ $78{,}3 - 70 = 8{,}3$ m au total.

> [!PIEGE]
> Vérifier les unités avant de comparer les longueurs. Les dimensions des vitres sont données en centimètres et la longueur d'un rouleau en mètres.

## Exercice 4 — Arithmétique et pourcentages (14 points)

**Rappel de cours.** Un **nombre premier** a exactement deux diviseurs : 1 et lui-même. Un nombre est divisible par 2 s'il est pair, par 3 si la somme de ses chiffres l'est, par 5 s'il se termine par 0 ou 5, par 10 s'il se termine par 0. La **décomposition en produit de facteurs premiers** s'obtient par divisions successives par les nombres premiers 2, 3, 5, 7, 11…

Pour deux entiers strictement positifs, $b$ **divise** $a$ quand la division euclidienne de $a$ par $b$ a un reste nul. Cela revient à vérifier que chaque facteur premier de $b$ apparaît dans la décomposition de $a$ avec un exposant au moins aussi grand.

Après une réduction de $t\ \%$, le prix payé vaut $\text{prix} \times \left(1 - \frac{t}{100}\right)$.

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

$$p(A) = \frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$$

La probabilité de l'**événement contraire** $\bar{A}$ (« non $A$ ») vaut :

$$p(\bar{A}) = 1 - p(A)$$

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

$$
\begin{aligned}
p(P) &= \frac{14}{56} \\
&= \frac{1}{4} \\
&= 0{,}25
\end{aligned}
$$

### Q24
> [!INDICATION]
> Formuler en une phrase ce qui se passe quand l'événement P n'est pas réalisé.

#### Solution
**3. a)** L'événement contraire de $P$ est : **« Jack obtient une carte qui n'est pas de la famille prune »** (une carte banane, citron ou fraise).

### Q25
> [!INDICATION]
> Utiliser $p(\bar{P}) = 1 - p(P)$ avec la probabilité trouvée à la question 2.

#### Solution
**3. b)**

$$
\begin{aligned}
p(\bar{P}) &= 1 - \frac{1}{4} \\
&= \frac{3}{4} \\
&= 0{,}75
\end{aligned}
$$

(Vérification : les trois autres familles totalisent $3 \times 14 = 42$ cartes, et $\frac{42}{56} = \frac{3}{4}$.)

### Q26
> [!INDICATION]
> Dans le tableau de répartition, repérer l'effectif des cartes portant quatre fruits pour une famille, puis multiplier par le nombre de familles ; cas possibles : 56.

#### Solution
**4.** D'après le tableau, une famille compte 2 cartes portant quatre fruits ; les quatre familles en comptent donc :

$$4 \times 2 = 8$$

Avec 56 cartes au total :

$$
\begin{aligned}
p(\text{quatre fruits}) &= \frac{8}{56} \\
&= \frac{1}{7} \\
&\approx 0{,}14
\end{aligned}
$$

> [!METHODE]
> Probabilités sur un jeu composé : décrire les cas possibles (total des cartes), compter les favorables (effectif de la catégorie × nombre de catégories identiques), simplifier la fraction. Donner la valeur décimale arrondie en complément.

## Exercice 6 — Distances de réaction, de freinage, d'arrêt (14 points)

**Rappel de cours.** Une représentation graphique traduit une situation de **proportionnalité** quand c'est une droite passant par l'origine du repère (et seulement dans ce cas). En tableur, une formule commence par `=` ; recopiée vers la droite, elle décale ses références relatives (`B1` devient `C1`, etc.) — c'est pourquoi on écrit la formule une seule fois dans B2 puis on « étire ». La distance d'arrêt est la somme de la distance de réaction et de la distance de freinage.

### Q27
> [!INDICATION]
> Les points sont-ils alignés ? Si oui, la droite passe-t-elle par l'origine du repère ?

#### Solution
**Partie 1, question 1.** Le graphique de l'annexe est une **droite passant par l'origine** du repère (à 0 km/h, le véhicule n'a parcouru aucune distance avant de freiner) : quand la vitesse double, la distance double. **Oui, la représentation traduit une situation de proportionnalité.**

> [!PIEGE]
> L'alignement des points ne suffit pas. Pour que la distance soit proportionnelle à la vitesse, les points doivent être alignés avec l'origine du repère.

### Q28
> [!INDICATION]
> Lire sur le graphique la distance pour 90 km/h ; pour la case « 15 m », lire la vitesse correspondante ; pour 0 km/h, la réponse est immédiate. Le coefficient de proportionnalité se conserve.

#### Solution
**Partie 1, question 2.** Sur le graphique de l'annexe, un petit carreau représente 2 km/h sur l'axe horizontal et 1 m sur l'axe vertical.

$$
\begin{array}{l|c|c|c}
\text{Vitesse (km/h)} & 0 & 54 & 90 \\
\hline
\text{Distance de réaction (m)} & 0 & 15 & 25
\end{array}
$$

- à 0 km/h : **0 m** (origine du repère) ;
- 15 m de distance de réaction correspondent à **54 km/h** ;
- à 90 km/h : **25 m**.

Cohérence des lectures : la distance est proportionnelle à la vitesse, et $\frac{15}{54} = \frac{25}{90}$ (même coefficient).

### Q29
> [!INDICATION]
> Traduire la formule $d = \frac{v^{2}}{203{,}2}$ en langage tableur : la vitesse est dans B1 ; quelle opération élève au carré ? Éliminer les deux formules qui ne calculent pas $v^{2}$.

#### Solution
**Partie 2, question 1.** La bonne formule est :

```text
=B1*B1/203.2
```

car `B1*B1` calcule $v^{2}$, puis le tableur divise ce résultat par 203,2. Les deux autres formules donnent des expressions différentes.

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

$$
\begin{aligned}
d &= \frac{v^{2}}{203{,}2} \\
&= \frac{90^{2}}{203{,}2} \\
&= \frac{8\,100}{203{,}2} \\
&\approx 39{,}9\ \text{m}
\end{aligned}
$$

**La distance de freinage à 90 km/h est bien d'environ 40 m.**

### Q31
> [!INDICATION]
> Relire le schéma de l'énoncé : la distance d'arrêt se compose de deux morceaux mis bout à bout, tous deux déjà calculés à 90 km/h.

#### Solution
**Partie 3.** Distance d'arrêt = distance de réaction + distance de freinage. À 90 km/h :

$$25 + \frac{8\,100}{203{,}2} \approx 64{,}86$$

La distance d'arrêt d'un véhicule roulant à 90 km/h est d'environ **65 m**.

> [!PIEGE]
> Ne pas additionner les vitesses ni confondre les distances : les 25 m viennent de la lecture graphique (partie 1), les 40 m sont une valeur arrondie obtenue par la formule (partie 2) ; les parties étant indépendantes dans les calculs, c'est ici qu'on les réunit.

## Exercice 7 — Budget de peinture d'une piscine (9 points)

**Rappel de cours.** Aire d'un rectangle : longueur × largeur. Les parois verticales d'une piscine rectangulaire forment, mises bout à bout, un rectangle dont la longueur est le périmètre du fond et la hauteur est la profondeur de la piscine. Leur aire totale vaut donc périmètre × profondeur. Le nombre d'objets à acheter (pots, packs…) s'arrondit **par excès** : on achète des pots entiers. Budget = nombre d'objets × prix unitaire.

### Q32
> [!INDICATION]
> Décomposer en quatre étapes : (1) aire du sol ; (2) aire des quatre parois (périmètre × profondeur) ; (3) surface réelle avec les deux couches ; (4) nombre de pots (arrondi par excès) puis budget.

> [!INDICATION]
> Si le quotient n'est pas entier, comment vérifier que le nombre de pots choisi couvre toute la surface à peindre ?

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

$$\frac{145{,}6}{35} = 4{,}16$$

Il faut **5 pots** : 4 pots ne couvriraient que $4 \times 35 = 140$ m², insuffisant pour 145,6 m².

**6. Budget :**

$$5 \times 12\,000 = 60\,000\ \text{F}$$

**Il faut prévoir 60 000 F pour les travaux de peinture.**

> [!METHODE]
> Problème « budget » : remonter la chaîne surface → nombre d'unités (arrondi par excès) → coût. Justifier l'arrondi en comparant la surface que couvrent les pots à la surface à peindre.

> [!PIEGE]
> Compter une seule couche divise par deux la surface à couvrir. Le budget ne diminue pas dans la même proportion, puisqu'il faut acheter des pots entiers. Seuls le fond et les quatre parois sont à peindre.

## Exercice 8 — Phare Amédée : Thalès et Scratch (13 points)

**Rappel de cours.** Théorème de Thalès : si deux droites parallèles $(AB)$ et $(HP)$ coupent deux droites sécantes en O, aux points A, H d'une part et B, P d'autre part, alors

$$
\begin{aligned}
\frac{OA}{OH} &= \frac{OB}{OP} \\
&= \frac{AB}{HP}
\end{aligned}
$$

Pour l'utiliser, on vérifie d'abord les trois conditions : alignement des points, appartenance aux bons segments, parallélisme. En programmation Scratch, le lutin avance tout droit (« avancer de … ») et change de direction (« tourner de … degrés »). Pour déterminer le virage à un sommet, prolonger le segment que vient de tracer le lutin et repérer dans quel sens il doit tourner pour suivre le segment suivant.

### Q33
> [!INDICATION]
> Situer les points sur le schéma : O (bouée), A (pied de la balise) et H (pied du phare) sont sur la surface de l'eau. OH se décompose en deux distances données, à additionner.

#### Solution
**1.** La bouée O, le pied de la balise A et le pied du phare H sont alignés à la surface de l'eau, la balise entre la bouée et le phare. La balise est à 151 m de la bouée ($OA = 151$ m) et à 260 m du phare ($AH = 260$ m) :

$$
\begin{aligned}
OH &= OA + AH \\
&= 151 + 260 \\
&= 411
\end{aligned}
$$

$$OH = 411\ \text{m}$$

### Q34
> [!INDICATION]
> Vérifier la configuration de Thalès : que B est sur [OP], que A est sur [OH], que (AB) et (HP) sont parallèles ; puis écrire les rapports et isoler AB.

> [!INDICATION]
> Parmi les trois rapports du rappel de cours, repérer celui qui contient $AB$. L'égaler à $\frac{OA}{OH}$, dont les deux longueurs sont connues.

#### Solution
**2.** Dans les triangles $OAB$ et $OHP$ :

- D'après le schéma, $A$ appartient à $[OH]$ et $B$ appartient à $[OP]$.
- Les droites $(AB)$ et $(HP)$ sont parallèles d'après l'énoncé.

Le théorème de Thalès donne :

$$\frac{AB}{HP} = \frac{OA}{OH}$$

On remplace : $HP = 56$ m (hauteur du phare), $OA = 151$ m, $OH = 411$ m :

$$\frac{AB}{56} = \frac{151}{411}$$

$$
\begin{aligned}
AB &= \frac{56 \times 151}{411} \\
&= \frac{8\,456}{411} \\
&\approx 20{,}57
\end{aligned}
$$

$$AB \approx 20{,}6\ \text{m}$$

La balise mesure environ **20,6 m** de haut (arrondi au dixième de mètre).

> [!PIEGE]
> Écrire tous les rapports dans le même sens. On peut aussi diviser les longueurs du grand triangle par celles du petit, ce qui donne $\frac{HP}{AB} = \frac{OH}{OA}$. Inverser un seul des deux rapports fausserait le calcul.

### Q35
> [!INDICATION]
> Observer les deux angles adjacents sous la droite en pointillé. Quel angle forment-ils ensemble ?

#### Solution
**3.** Les deux côtés non communs de l'angle $\hat{a}$ et de l'angle de $72^\circ$ sont dans le prolongement l'un de l'autre. Ces deux angles sont donc supplémentaires.

$$
\begin{aligned}
\hat{a} + 72^\circ &= 180^\circ \\
\hat{a} &= 180^\circ - 72^\circ \\
&= \boxed{108^\circ}
\end{aligned}
$$

C'est le virage à gauche déjà inscrit dans le script 1 au sommet marqué $72^\circ$.

### Q36
> [!INDICATION]
> Décrire le motif en pointillé : combien de segments ? quelles longueurs ? quels angles aux sommets ? Le script doit reproduire exactement cette suite « avancer / tourner ».

#### Solution
**4.** En partant de $A$, le lutin avance de 38 pas, puis tourne à droite d'un angle droit, soit **90°**.

Les deux segments qui portent un seul trait ont la même longueur. Après le virage de $108^\circ$ à gauche, le lutin avance donc encore de **28 pas**. Les deux segments marqués d'un double trait sont aussi de même longueur. Le dernier déplacement jusqu'à $B$ est donc de **38 pas**.

```text
définir motif
avancer de 38 pas
tourner à droite de 90 degrés
avancer de 28 pas
tourner à gauche de 108 degrés
avancer de 28 pas
tourner à droite de 90 degrés
avancer de 38 pas
```

### Q37
> [!INDICATION]
> Sur le contour de la page 7, compter les grandes pointes. Le trajet de $A$ à $B$ relie deux grandes pointes successives.

> [!INDICATION]
> Prolonger le dernier segment du motif au-delà de $B$. Quel angle faut-il ajouter aux $36^\circ$ indiqués pour former un angle plat ?

#### Solution
**5.** Le contour compte cinq grandes pointes séparées chacune de la suivante par une petite pointe. Le bloc `motif` trace le chemin d'une grande pointe à la suivante. Il faut donc le répéter **5 fois**.

En $B$, les $36^\circ$ sont mesurés entre le segment qui revient vers le motif déjà tracé et le segment à tracer. Le lutin regarde dans le prolongement du segment qu'il vient de parcourir. Il tourne donc **à gauche** de

$$180^\circ - 36^\circ = 144^\circ$$

```text
quand le drapeau vert est cliqué
effacer tout
stylo en position d'écriture
répéter 5 fois
    motif
    tourner à gauche de 144 degrés
```

On peut vérifier le changement de direction sur une répétition en comptant les virages à gauche positivement et ceux à droite négativement.

$$-90^\circ + 108^\circ - 90^\circ + 144^\circ = 72^\circ$$

Les cinq répétitions font bien un tour complet puisque $5 \times 72^\circ = 360^\circ$.

> [!METHODE]
> Pour trouver le virage entre deux motifs, tenir compte des changements de direction déjà effectués à l'intérieur du bloc.

## Bilan

**Méthodes à retenir** :

- Vrai/faux justifié (ex. 1) : toujours poser le calcul (pourcentage, simplification par le PGCD, résolution ou vérification d'équation) ; pour un volume de boule, partir du **rayon** ; pour les codes, vérifier que chaque premier chiffre donne le même nombre de choix pour le deuxième avant de multiplier.
- Statistiques (ex. 2) : moyenne = somme ÷ effectif ; étendue = max − min ; pour un effectif impair, médiane = valeur centrale de la série **triée** ; pourcentage = part ÷ total × 100.
- Pythagore (ex. 3) : identifier l'angle droit, écrire l'égalité des carrés, prendre la racine ; la diagonale d'un rectangle est l'hypoténuse du triangle associé ; comparer besoin et disponible dans une même unité avant de conclure.
- Arithmétique (ex. 4) : nombre premier = exactement deux diviseurs ; décomposer par divisions successives ; la divisibilité se lit sur les décompositions (chaque facteur premier du diviseur doit figurer au moins autant de fois dans le dividende) ; prix après réduction de $t\ \%$ = total × $(1 - \frac{t}{100})$.
- Probabilités (ex. 5) : équiprobabilité → favorable ÷ possible ; événement contraire → $1 - p(A)$.
- Graphique et tableur (ex. 6) : proportionnalité ⇔ droite par l'origine ; une formule tableur se traduit en mathématiques avant d'être choisie ; distance d'arrêt = réaction + freinage.
- Problème ouvert (ex. 7) : décomposer surface → nombre d'unités (arrondi **par excès**) → budget, et justifier chaque arrondi.
- Thalès et Scratch (ex. 8) : vérifier les alignements et le parallélisme, puis écrire les rapports dans le même ordre. Dans une boucle Scratch, tenir compte des virages à l'intérieur du motif et de celui qui relie deux motifs.

**Prérequis à revoir** : pourcentages et fractions (PGCD), équations du premier degré, volume d'une boule et aire d'un rectangle, trigonométrie et somme des angles, théorèmes de Pythagore et de Thalès (rédaction complète), indicateurs statistiques, probabilités uniformes, tableur (références et recopie), angles de rotation en Scratch.

**Questions classiques transposables** : les affirmations 4 (rayon/diamètre) et 6 (dénombrement) de l'exercice 1, la médiane après tri (ex. 2), le problème d'adhésif (ex. 3), la répartition en boîtes avec reste (ex. 4), les probabilités sur un jeu de cartes (ex. 5), la lecture graphique de proportionnalité et la formule tableur (ex. 6), le budget avec arrondi par excès (ex. 7) et la hauteur par Thalès suivie d'un script Scratch (ex. 8) permettent de s'entraîner à réutiliser ces méthodes dans d'autres situations.
