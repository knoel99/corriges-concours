# DNB Générale — Mathématiques — Asie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bd7cca1a78060e74acacb1231670e8f6f228d4ce#diff-119e751d0476e89ed04bf42a4e120e2517b9186cba0183328e00c32b14d9f3ad) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2026, centre Asie (code 26GENMATAA1) : durée 2 h 00, coefficient 2, sujet de 9 pages, en deux parties que l’on traite séparément (les copies sont ramassées à l’issue de la partie 1).

- **Partie 1 — Automatismes** (6 points, 20 minutes, **calculatrice interdite**) : neuf questions (Q1 à Q9), dont quatre QCM (Q1 à Q4). Aucune justification n’est demandée. C’est du calcul rapide et du cours : écriture scientifique, identité remarquable, volume d’un pavé droit, critère de divisibilité par 9, vitesse moyenne, probabilité, pourcentage, mesure d’angle, lecture d’un diagramme en barres. **Questions à ne pas manquer** : Q1 à Q5 et Q7 sont immédiates.
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée) : quatre exercices indépendants — comparaison de deux offres tarifaires avec des fonctions affines (exercice 1, 2,5 points), théorèmes de Pythagore et de Thalès puis volumes d’un cône et d’un tronc de cône (exercice 2, 3 points), programmes de calcul, calcul littéral et équations (exercice 3, 4 points), angles d’un carré et d’un triangle équilatéral et construction par blocs (exercice 4, 2,5 points). La rédaction et la clarté des raisonnements sont évaluées sur 2 points : chaque réponse doit être justifiée, sauf indication contraire.

**Notions mobilisées** : écriture scientifique et puissances de 10 ; identités remarquables ; volume du pavé droit ; critères de divisibilité ; vitesse moyenne ; probabilité ; coefficient multiplicateur d’une évolution en pourcentage ; fonctions affines et résolution d’équation linéaire ; théorème de Pythagore ; théorème de Thalès ; volume du cône de révolution et du tronc de cône ; calcul littéral, double distributivité, équation produit nul, lecture d’un tableur ; angles remarquables (carré, triangle équilatéral, angle plat) ; programmation par blocs (échelle, pas, degrés).

**Gestion du temps** : 20 minutes pour 9 questions d’automatismes (un peu plus de 2 minutes par question : avancer sans s’arrêter), puis 1 h 40 pour 17 questions réparties en 4 exercices (environ 5–6 minutes par question en moyenne ; les exercices 1 et 3 vont plus vite, l’exercice 2 demande des calculs posés).

## Partie 1 — Automatismes (6 points, 20 minutes, calculatrice interdite)

**Rappels de cours.** Un nombre strictement positif s’écrit en notation scientifique $a \times 10^{n}$ avec $1 \leq a < 10$ et $n$ entier relatif.

Identité remarquable : $(a-b)(a+b) = a^{2} - b^{2}$. Volume d’un pavé droit : $V = L \times l \times h$. Critère de divisibilité par 9 : la somme des chiffres est divisible par 9.

Vitesse moyenne : $v = d/t$ (attention aux unités). Probabilité (cas équiprobables) : $P = \dfrac{\text{effectif favorable}}{\text{effectif total}}$. Baisse de $t\%$ : coefficient multiplicateur $1 - \dfrac{t}{100}$.

### Q1
> [!INDICATION]
> Quelle est la forme d’une écriture scientifique ? Un seul chiffre non nul avant la virgule, et une puissance de 10.

> [!INDICATION]
> De combien de rangs faut-il déplacer la virgule de 45 310 pour obtenir un nombre entre 1 et 10 ? Ce déplacement donne l’exposant de la puissance de 10.

#### Solution
L’écriture scientifique d’un nombre strictement positif est de la forme $a \times 10^{n}$ avec $1 \leq a < 10$ et $n$ entier relatif. On déplace ici la virgule de 45 310 de 4 rangs vers la gauche.

$$\boxed{45\,310 = 4{,}531 \times 10^{4}}$$

**Réponse B** : $4{,}531 \times 10^{4}$.

> [!METHODE]
> Pour obtenir un seul chiffre avant la virgule, différent de zéro, on déplace ici la virgule vers la gauche. L’exposant est alors positif. Un déplacement vers la droite donne un exposant négatif.

### Q2
> [!INDICATION]
> Reconnaître une identité remarquable de la forme $(a-b)(a+b)$.

> [!INDICATION]
> Quels sont $a$ et $b$ ici ? Appliquer $(a-b)(a+b) = a^{2} - b^{2}$.

#### Solution
On reconnaît l’identité remarquable $(a-b)(a+b) = a^{2} - b^{2}$ avec $a = 4x$ et $b = 3$ :

$$(4x-3)(4x+3) = (4x)^{2} - 3^{2}$$

$$(4x-3)(4x+3) = 16x^{2} - 9$$

**Réponse C** : $\boxed{16x^{2} - 9}$.

> [!PIEGE]
> Ne pas confondre avec $(a-b)^{2} = a^{2} - 2ab + b^{2}$ : ici les signes sont **opposés** dans les deux facteurs, le double produit disparaît. Ne pas non plus oublier de mettre $4x$ au carré (réponse 4x² − 9).

### Q3
> [!INDICATION]
> Quelle est la formule du volume d’un pavé droit ?

> [!INDICATION]
> Toutes les dimensions sont en cm : en quelle unité sera le volume ?

#### Solution
Le volume d’un pavé droit est $V = L \times l \times h$ (longueur × largeur × hauteur) :

$$V = 4{,}5 \times 4 \times 10$$

$$V = 180\ \text{cm}^{3}$$

**Réponse A** : $\boxed{180\ \text{cm}^{3}}$.

> [!METHODE]
> Volume d’un pavé droit = produit des trois dimensions ; vérifier l’unité du résultat (cm × cm × cm = cm³).

### Q4
> [!INDICATION]
> Quel est le critère de divisibilité par 9 ?

> [!INDICATION]
> Appliquer ce critère à 2025, puis à 2026 : calculer la somme des chiffres dans chaque cas.

#### Solution
Un nombre est divisible par 9 si et seulement si la somme de ses chiffres est divisible par 9. Pour $N = 2025$ :

$$2 + 0 + 2 + 5 = 9$$

Donc $N = 2025$ est divisible par 9 ($2025 = 9 \times 225$). Pour $P = 2026$ :

$$2 + 0 + 2 + 6 = 10$$

Donc $P = 2026$ n’est pas divisible par 9.

**Réponse B** : N est divisible par 9 mais P ne l’est pas.

> [!METHODE]
> Critères usuels : par 2 (dernier chiffre pair), par 5 (dernier chiffre 0 ou 5), par 3 et par 9 (somme des chiffres divisible par 3, resp. par 9), par 10 (dernier chiffre 0).

### Q5
> [!INDICATION]
> La vitesse demandée est en km/h : dans quelle unité faut-il convertir la durée ?

> [!INDICATION]
> Formule de la vitesse moyenne $v = d/t$ ; poser le calcul avec $d = 9$ km et la durée en heures.

#### Solution
La vitesse moyenne est $v = \dfrac{d}{t}$. La durée est $t = 45$ min $= \dfrac{45}{60}$ h $= 0{,}75$ h, et la distance est $d = 9$ km :

$$v = \frac{9}{0{,}75}$$

$$v = 12\ \text{km/h}$$

**La vitesse moyenne est $\boxed{12\ \text{km/h}}$.**

> [!PIEGE]
> L’erreur classique est de faire $9 \div 45$ et d’obtenir $0{,}2$ sans convertir : $0{,}2$ est en km/min, pas en km/h. Toujours ramener la durée en heures quand la vitesse est demandée en km/h.

### Q6
> [!INDICATION]
> Les 10 secteurs ont des tailles égales : que peut-on dire de leurs probabilités ?

> [!INDICATION]
> Probabilité d’un événement = nombre de cas favorables / nombre de cas possibles. Quels secteurs font gagner un casque audio ?

#### Solution
Les 10 secteurs de la roue ont des tailles égales, donc ils sont équiprobables. Deux secteurs portent un casque audio.

$$P = \frac{2}{10}$$

**La probabilité de gagner un casque audio est $\boxed{\dfrac{1}{5}}$, soit $20\,\%$.**

> [!METHODE]
> En probabilité, quand tous les cas sont équiprobables : $P = \dfrac{\text{effectif favorable}}{\text{effectif total}}$.

> [!PIEGE]
> Ne pas confondre le nombre de **types** de gains (4 : stylos, porte-clés, casques, smartphone) et le nombre de **secteurs** correspondants : la probabilité se compte en secteurs, pas en types de gains.

### Q7
> [!INDICATION]
> Une baisse de 10 % : quel est le coefficient multiplicateur associé ?

> [!INDICATION]
> Multiplier le prix initial 60 € par ce coefficient.

#### Solution
Une baisse de 10 % revient à multiplier le prix par le coefficient multiplicateur $1 - \dfrac{10}{100} = 0{,}90$ :

$$\text{Nouveau prix} = 60 \times 0{,}90$$

$$\text{Nouveau prix} = 54\ \text{euros}$$

**Le nouveau prix est $\boxed{54\ \text{euros}}$.**

> [!METHODE]
> Évolution en pourcentage : baisse de $t\%$ → coefficient $1 - \dfrac{t}{100}$ ; hausse de $t\%$ → coefficient $1 + \dfrac{t}{100}$. Nouveau prix = ancien prix × coefficient multiplicateur. On peut aussi calculer la remise ($60 \times 10\% = 6$ €) puis la soustraire.

### Q8
> [!INDICATION]
> Repérer l’angle droit et l’angle dont la mesure est indiquée. Quelle est la somme des trois angles d’un triangle ?

#### Solution
Le triangle ABC est rectangle en C et $\widehat{ABC} = 40^\circ$. La somme des angles d’un triangle vaut $180^\circ$.

$$\widehat{BAC} = 180^\circ - 90^\circ - 40^\circ$$

$$\boxed{\widehat{BAC} = 50^\circ}$$

> [!PIEGE]
> Dans $\widehat{BAC}$, la lettre du milieu désigne le sommet A. Les $40^\circ$ indiqués sur la figure correspondent à l’angle en B.

### Q9
> [!INDICATION]
> Dans un diagramme en barres, l’effectif total est la somme des hauteurs de toutes les barres. Comment lit-on la hauteur d’une barre ?

> [!INDICATION]
> Pour la médiane : classer les notes dans l’ordre croissant, puis prendre la valeur « du milieu » de la série (attention à la parité de l’effectif total).

#### Solution
a. Le nombre d’élèves ayant participé au contrôle est la **somme des effectifs** de toutes les barres du diagramme.

$$3 + 4 + 4 + 5 + 5 + 3 + 2 + 1 = 27$$

**27 élèves** ont participé au contrôle.

b. Dans la série ordonnée, la médiane est la note de rang $\dfrac{27+1}{2} = 14$. Il y a 11 notes strictement inférieures à 11. Les cinq notes égales à 11 occupent donc les rangs 12 à 16.

**La note médiane est $\boxed{11}$.**

> [!METHODE]
> Pour repérer la médiane dans un diagramme, cumuler les effectifs en partant de la plus petite note. Si l’effectif total $N$ est impair, on cherche la note de rang $\dfrac{N+1}{2}$. Si $N$ est pair, on prend la moyenne des deux notes centrales.

## Partie 2 — Raisonnement et résolution de problèmes (14 points, 1 h 40, calculatrice autorisée)

**Rappels de cours.** Fonction affine : $f(x) = ax + b$ ; $a$ = coefficient directeur (mensualité ici), $b$ = ordonnée à l’origine (prix fixe). Deux tarifs coûtent le même prix quand $f(x) = g(x)$.

Dans le triangle OAD rectangle en A, le théorème de Pythagore donne $OD^{2} = OA^{2} + AD^{2}$. Dans le triangle OBC, les points A et D appartiennent respectivement aux segments $[OB]$ et $[OC]$. Si $(AD) \parallel (BC)$, le théorème de Thalès donne $\dfrac{OA}{OB} = \dfrac{OD}{OC} = \dfrac{AD}{BC}$.

Volume d’un cône de révolution : $V = \dfrac{\pi R^{2} H}{3}$ ; un tronc de cône s’obtient en retranchant le petit cône au grand. Équation produit nul : $AB = 0 \Leftrightarrow A = 0$ ou $B = 0$.

**Exercice 1 (2,5 points)** · Questions 1 et 2 (Q10 et Q11)

Lola achète un smartphone : offre A (175 € à l’achat puis 16 € par mois) ou offre B (rien à l’achat puis 23 € par mois), engagement de 24 mois minimum dans les deux cas.

### Q10
> [!INDICATION]
> Calculer le prix total de chaque offre au bout de 24 mois : prix fixe éventuel + mensualité × 24.

> [!INDICATION]
> Comparer les deux totaux et conclure.

#### Solution
Au bout de 24 mois, le prix payé vaut, pour l’offre A, le prix d’achat plus 24 mensualités :

$$\text{Prix A} = 175 + 16 \times 24$$

$$\text{Prix A} = 175 + 384$$

$$\text{Prix A} = 559\ \text{euros}$$

Pour l’offre B :

$$\text{Prix B} = 23 \times 24$$

$$\text{Prix B} = 552\ \text{euros}$$

Comme $552 < 559$, **l’offre B est la plus intéressante au bout de 24 mois** (552 € contre 559 €).

> [!METHODE]
> Comparer deux offres tarifaires : poser le calcul du coût total pour la durée demandée (partie fixe + partie variable × durée), puis comparer.

### Q11
> [!INDICATION]
> Quelle fonction contient un terme constant (175) ? Laquelle n’en a pas ? Faire le lien avec « paie 175 € à l’achat » et « ne paie rien à l’achat ».

> [!INDICATION]
> Pour b : écrire l’égalité $f(x) = g(x)$ et la résoudre. Pour c : comparer la valeur trouvée à la durée d’engagement (24 mois).

#### Solution
a. La fonction $f(x) = 175 + 16x$ contient le terme constant 175 : elle correspond à l’**offre A**. La fonction $g(x) = 23x$ n’a pas de terme constant : elle correspond à l’**offre B**.

b. On paie le même prix lorsque $f(x) = g(x)$ :

$$175 + 16x = 23x$$

$$175 = 23x - 16x$$

$$175 = 7x$$

$$x = 25$$

**On paie le même prix avec les deux offres au bout de $\boxed{25\ \text{mois}}$.**

c. **Non, la durée minimale d’engagement est dépassée** dans les deux offres puisque $25 > 24$.

> [!PIEGE]
> La fin de la période d’engagement ne met pas automatiquement fin à l’abonnement. Les deux offres coûtent le même prix au bout de 25 mois. Avant cette date, l’offre B coûte moins cher. Après cette date, l’offre A coûte moins cher.

**Exercice 2 (3 points)** · Questions 1 à 4 (Q12 à Q15)

O, A et B sont alignés ; O, D et C sont alignés ; OD = 8,2 cm, AD = 1,8 cm, BC = 4,5 cm. D’après la figure, les segments [AD] et [BC] sont perpendiculaires à la droite (AB).

### Q12
> [!INDICATION]
> D’après la figure, quel triangle est rectangle, et où est l’angle droit ?

> [!INDICATION]
> Quel théorème relie les trois côtés d’un triangle rectangle ? L’appliquer en isolant $OA^{2}$.

#### Solution
D’après la figure, le triangle OAD est rectangle en A. D’après le théorème de Pythagore, dans un triangle rectangle, le carré de l’hypoténuse égale la somme des carrés des deux autres côtés. Ici, [OD] est l’hypoténuse :

$$OA^{2} + AD^{2} = OD^{2}$$

$$OA^{2} = OD^{2} - AD^{2}$$

$$OA^{2} = 8{,}2^{2} - 1{,}8^{2}$$

$$OA^{2} = 67{,}24 - 3{,}24$$

$$OA^{2} = 64$$

$$OA = 8\ \text{cm}$$

**On a bien $\boxed{OA = 8\ \text{cm}}$.**

> [!METHODE]
> Pythagore : dans un triangle rectangle, (hypoténuse)² = (côté)² + (côté)². Pour trouver un côté, on isole son carré et on prend la racine carrée (longueur positive).

> [!PIEGE]
> L’hypoténuse est le côté le plus long, situé en face de l’angle droit. Ici, c’est le segment $[OD]$ de longueur $OD = 8{,}2\ \text{cm}$.

### Q13
> [!INDICATION]
> Que dit la figure sur la position de (AD) et de (BC) par rapport à la droite (AB) ?

> [!INDICATION]
> Quelle règle du cours relie deux droites perpendiculaires à une même droite ?

#### Solution
D’après la figure, la droite (AD) est perpendiculaire à (AB), et la droite (BC) est perpendiculaire à (AB). Deux droites perpendiculaires à une même droite sont parallèles : **les droites (AD) et (BC) sont parallèles**.

> [!METHODE]
> Deux droites perpendiculaires à une même droite sont parallèles. C’est souvent comme cela qu’on justifie le parallélisme dans une figure de Thalès.

### Q14
> [!INDICATION]
> Les points O, A et B sont alignés, de même que les points O, D et C. Les droites (AD) et (BC) sont parallèles. Quel théorème s’applique ?

> [!INDICATION]
> Écrire le rapport des longueurs connues $\dfrac{OA}{OB} = \dfrac{AD}{BC}$ et isoler $OB$.

#### Solution
Les points O, A, B sont alignés, les points O, D, C sont alignés, et les droites (AD) et (BC) sont parallèles (Q13). D’après le théorème de Thalès :

$$\frac{OA}{OB} = \frac{AD}{BC}$$

$$\frac{8}{OB} = \frac{1{,}8}{4{,}5}$$

$$OB = 8 \times \frac{4{,}5}{1{,}8}$$

$$OB = 8 \times 2{,}5$$

$$OB = 20\ \text{cm}$$

**$\boxed{OB = 20\ \text{cm}}$**

> [!METHODE]
> Les triangles OAD et OBC sont emboîtés. A est sur $[OB]$ et D sur $[OC]$. Le théorème de Thalès donne $\dfrac{OA}{OB} = \dfrac{OD}{OC} = \dfrac{AD}{BC}$. On choisit les deux rapports qui font intervenir la longueur cherchée et les longueurs connues.

### Q15
> [!INDICATION]
> Rappel : volume d’un cône $V = \dfrac{\pi R^{2} H}{3}$. Pour le grand cône de hauteur [OB], quels sont le rayon $R$ et la hauteur $H$ ?

> [!INDICATION]
> Le gobelet est un tronc de cône : son volume = volume du grand cône − volume du petit cône (sommet O, hauteur [OA], rayon [AD]). Conserver les valeurs exactes avec $\pi$ pour la soustraction et arrondir le résultat à l’unité.

#### Solution
a. Le grand cône a pour hauteur $H = OB = 20$ cm et pour rayon de base $R = BC = 4{,}5$ cm. Son volume est $V = \dfrac{\pi \times R^{2} \times H}{3}$ :

$$\mathcal{V}_{\text{grand cône}} = \frac{\pi \times 4{,}5^{2} \times 20}{3}$$

$$\mathcal{V}_{\text{grand cône}} = \frac{\pi \times 20{,}25 \times 20}{3}$$

$$\mathcal{V}_{\text{grand cône}} = \frac{405\pi}{3}$$

$$\mathcal{V}_{\text{grand cône}} = 135\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{grand cône}} \approx 424\ \text{cm}^{3}$$

**Volume du grand cône, arrondi à l’unité : $\boxed{424\ \text{cm}^{3}}$.**

b. Le gobelet (grisé sur le schéma) est le tronc de cône obtenu en retirant au grand cône le petit cône de sommet O, de hauteur $OA = 8$ cm et de rayon de base $AD = 1{,}8$ cm :

$$\mathcal{V}_{\text{petit cône}} = \frac{\pi \times 1{,}8^{2} \times 8}{3}$$

$$\mathcal{V}_{\text{petit cône}} = \frac{\pi \times 3{,}24 \times 8}{3}$$

$$\mathcal{V}_{\text{petit cône}} = 8{,}64\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{gobelet}} = \mathcal{V}_{\text{grand cône}} - \mathcal{V}_{\text{petit cône}}$$

$$\mathcal{V}_{\text{gobelet}} = 135\pi - 8{,}64\pi$$

$$\mathcal{V}_{\text{gobelet}} = 126{,}36\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{gobelet}} \approx 397\ \text{cm}^{3}$$

**Volume du gobelet, arrondi à l’unité : $\boxed{397\ \text{cm}^{3}}$.**

> [!PIEGE]
> Ne pas oublier le $\div 3$ dans la formule du volume du cône ; ne pas confondre rayon et diamètre ; n’arrondir qu’à la fin, pas à chaque étape. Le gobelet est une **différence** de volumes, pas une somme.

**Exercice 3 (4 points)** · Questions 1 à 8 (Q16 à Q23)

Programmes de calcul A et B, tableur et équations.

### Q16
> [!INDICATION]
> Suivre le programme étape par étape à partir de 5 : calculer le carré, multiplier par 3 ; en parallèle multiplier 5 par 7 ; puis additionner les deux résultats et soustraire 6.

#### Solution
Programme A appliqué à 5 : on calcule le carré de 5 et on multiplie par 3 ; en parallèle on multiplie 5 par 7 ; on additionne les deux résultats ; on soustrait 6.

$$5^{2} = 25$$

$$3 \times 25 = 75$$

$$7 \times 5 = 35$$

$$75 + 35 - 6 = 104$$

**Le programme A donne $\boxed{104}$ pour le nombre 5.**

> [!METHODE]
> Pour appliquer un programme de calcul à un nombre, dérouler les opérations dans l’ordre (attention aux branches « en parallèle » : on calcule les deux, puis on combine).

### Q17
> [!INDICATION]
> La cellule A2 contient le nombre de départ. Comment écrit-on « le carré de A2 » dans une formule de tableur ?

> [!INDICATION]
> Le programme calcule $3 \times \text{carré} + 7 \times \text{nombre} - 6$ : assembler avec les bons signes. Pourquoi une formule avec des 1 à la place de A2 est-elle inutilisable vers le bas ?

#### Solution
La cellule A2 contient le nombre de départ. Le programme A calcule $3 \times (\text{carré de } A2) + 7 \times A2 - 6$. La formule saisie dans B2, puis étirée vers le bas, est donc :

`=3*A2*A2+7*A2-6`

Le produit `A2*A2` donne le carré du nombre de départ. Le produit `A2*2` en donne le double.

> [!PIEGE]
> Dans un tableur, la référence `A2` se recopie relativement vers le bas (`A3`, `A4`…) quand on étire la formule ; un nombre fixe, lui, reste identique sur chaque ligne et ne suit pas le nombre de départ.

### Q18
> [!INDICATION]
> Dans quelle colonne le tableur affiche-t-il les résultats du programme A ?

> [!INDICATION]
> Repérer un zéro dans cette colonne, puis lire le nombre de départ sur la même ligne.

#### Solution
La cellule `B3` affiche 0 et la cellule `A3` contient $-3$. **Le programme A donne donc 0 pour $\boxed{x = -3}$.**

> [!METHODE]
> Le tableur permet de trouver une valeur parmi celles qui ont été testées. D’autres valeurs peuvent aussi donner 0.

### Q19
> [!INDICATION]
> Partir de $x$ dans chacune des deux branches. Quelle opération réunit leurs résultats ? Quelle est la dernière instruction ?

#### Solution
Si $x$ est le nombre de départ, le programme A calcule son carré, multiplié par 3, auquel on ajoute 7 fois le nombre, puis on soustrait 6 :

$$\boxed{A(x) = 3x^{2} + 7x - 6}$$

### Q20
> [!INDICATION]
> Programme B appliqué à 5 : branche de gauche $3 \times 5 - 2$ ; branche de droite $5 + 3$ ; puis on multiplie les deux résultats.

#### Solution
Programme B appliqué à 5 : la branche de gauche calcule $3 \times 5 - 2$ ; la branche de droite calcule $5 + 3$ ; on multiplie les deux résultats :

$$(3 \times 5 - 2)(5 + 3) = 13 \times 8$$

$$13 \times 8 = 104$$

**Le programme B donne $\boxed{104}$ pour le nombre 5.**

### Q21
> [!INDICATION]
> Avec le nombre de départ $x$ : quelles sont les deux branches du programme B ? Le résultat est le produit des deux.

#### Solution
Si $x$ est le nombre de départ, le programme B multiplie $(3x - 2)$ par $(x + 3)$ :

$$\boxed{B(x) = (3x - 2)(x + 3)}$$

### Q22
> [!INDICATION]
> Pour comparer les deux programmes « quel que soit le nombre choisi », exprimer les deux résultats en fonction de $x$ et comparer.

> [!INDICATION]
> Développer $(3x-2)(x+3)$ avec la double distributivité : chaque terme du premier facteur multiplie chaque terme du second.

#### Solution
Développons $B(x)$ avec la double distributivité :

$$(3x-2)(x+3) = 3x^{2} + 9x - 2x - 6$$

$$(3x-2)(x+3) = 3x^{2} + 7x - 6$$

Or $A(x) = 3x^{2} + 7x - 6$ (Q19). **Mathis a raison** : pour tout nombre $x$, $A(x) = B(x)$.

> [!METHODE]
> Pour montrer que deux programmes de calcul donnent toujours le même résultat, exprimer chacun en fonction de $x$ et comparer les expressions développées : si elles sont égales pour tout $x$, les deux programmes sont équivalents.

### Q23
> [!INDICATION]
> Un produit de facteurs est nul si et seulement si… ? Appliquer à $(3x-2)(x+3) = 0$.

> [!INDICATION]
> Écrire une équation pour chacun des deux facteurs en le posant égal à zéro. Quel résultat de la question précédente permet de conclure pour les deux programmes ?

#### Solution
L’équation $(3x-2)(x+3) = 0$ est une équation produit nul : un produit de facteurs est nul si et seulement si au moins l’un de ses facteurs est nul.

$$3x - 2 = 0$$

$$x = \frac{2}{3}$$

ou

$$x + 3 = 0$$

$$x = -3$$

Comme $A(x) = B(x) = (3x-2)(x+3)$ (Q19 et Q22), **les programmes A et B donnent 0 exactement pour $x = \dfrac{2}{3}$ et $x = -3$**.

> [!METHODE]
> Équation produit nul : $A \times B = 0 \Leftrightarrow A = 0$ ou $B = 0$. C’est plus rapide que de développer, quand l’équation est déjà factorisée.

**Exercice 4 (2,5 points)** · Questions 1 à 3 (Q24 à Q26)

ABCD est un carré, ABF est un triangle équilatéral, AF = 4 cm, les points F, A et E sont alignés. Échelle du programme : 10 pas représentent 1 cm dans la réalité.

### Q24
> [!INDICATION]
> Que sait-on des angles du carré et du triangle équilatéral au sommet A ? Où se trouve A sur le segment $[FE]$ ?

> [!INDICATION]
> Décomposer l’angle plat $\widehat{EAF}$ en trois angles adjacents. Quels sont les deux angles dont on connaît déjà la mesure ?

#### Solution
ABCD est un carré, donc l’angle $\widehat{DAB}$ est droit :

$$\widehat{DAB} = 90^\circ$$

ABF est un triangle équilatéral, donc :

$$\widehat{BAF} = 60^\circ$$

D’après la figure, A est entre F et E. Les demi-droites $[AE)$ et $[AF)$ sont donc opposées et l’angle $\widehat{EAF}$ est plat.

$$\widehat{EAF} = 180^\circ$$

Les angles $\widehat{EAD}$, $\widehat{DAB}$ et $\widehat{BAF}$ se succèdent dans cet ordre et forment ensemble cet angle plat.

$$\widehat{EAD} = 180^\circ - (\widehat{DAB} + \widehat{BAF})$$

$$\widehat{EAD} = 180^\circ - (90^\circ + 60^\circ)$$

$$\widehat{EAD} = 180^\circ - 150^\circ$$

$$\widehat{EAD} = 30^\circ$$

**$\boxed{\widehat{EAD} = 30^\circ}$**

> [!METHODE]
> Pour reconnaître un angle plat, vérifier que les deux demi-droites sont opposées. Le sommet doit se trouver entre les deux autres points alignés.

### Q25
> [!INDICATION]
> L’échelle « 10 pas = 1 cm » sert à convertir le côté de 4 cm en pas du programme.

> [!INDICATION]
> À chaque sommet, le lutin tourne de l’angle **extérieur**. Combien de rotations identiques lui faut-il pour faire un tour complet dans chaque bloc ?

#### Solution
L’échelle est 10 pas pour 1 cm : un côté de 4 cm mesure :

$$4 \times 10 = 40\ \text{pas}$$

Le bloc « triangle » trace un triangle équilatéral en avançant de $J$ pas et en tournant de $K$ degrés à chaque sommet (3 fois). Il faut $J = 40$ pas et tourner de l’angle extérieur $180^\circ - 60^\circ = 120^\circ$, soit $K = 120^\circ$.

Le bloc « carré » trace un carré en avançant de $M$ pas et en tournant de $N$ degrés à chaque sommet (4 fois). Il faut $M = 40$ pas et $N = 90^\circ$.

$$
J = 40\ \text{pas}
$$

$$
K = 120^\circ
$$

$$
M = 40\ \text{pas}
$$

$$
N = 90^\circ
$$

**J = 40 ; K = 120° ; M = 40 ; N = 90°.**

> [!PIEGE]
> Ne pas confondre angle intérieur du triangle équilatéral (60°) et angle de rotation du lutin (120° = angle extérieur) ; et ne pas oublier l’échelle : 4 cm = 40 pas, pas 4 pas.

### Q26
> [!INDICATION]
> Exécuter le programme pas à pas : « s’orienter à 90° » signifie que le lutin s’oriente vers la droite ; noter sa position et son orientation après le bloc Triangle, puis après le bloc Carré.

> [!INDICATION]
> Comparer la longueur d’un côté à l’avance de 50 pas. De combien le lutin tourne-t-il au total dans une répétition, en dehors des deux blocs de dessin ?

#### Solution
Après chaque bloc de dessin, le lutin retrouve son point de départ et son orientation initiale. En avançant de 50 pas, il repasse sur le premier côté de 40 pas puis le prolonge de 10 pas.

À chaque répétition, les deux rotations de $30^\circ$ vers la gauche changent la direction du lutin de $60^\circ$. Il effectue donc un tour complet en six répétitions. Les triangles et les carrés alternent sur le contour et sont reliés par les segments de 10 pas.

**Le programme trace la figure 3.**

> [!METHODE]
> Pour prévoir la figure d’un programme de dessin : dérouler les instructions dans l’ordre, en notant à chaque étape la position et l’orientation du lutin, puis comparer avec les figures proposées.

## Bilan

**Méthodes à retenir** :

- **Automatismes** : écriture scientifique (signe de l’exposant selon le sens de déplacement de la virgule) ; identité $(a-b)(a+b)=a^{2}-b^{2}$ ; volume du pavé $L \times l \times h$ ; critère de divisibilité par 9 ; vitesse $v=d/t$ avec la durée en heures ; probabilité en cas d’équiprobabilité = nombre de cas favorables / nombre de cas possibles ; coefficient multiplicateur d’une baisse de 10 % : 0,90 (Q1–Q9).
- **Tarifs et fonctions affines** : coût total = partie fixe + mensualité × durée ; même prix quand $f(x)=g(x)$ ; comparer la solution à la durée d’engagement (Q10–Q11).
- **Géométrie** : Pythagore dans le triangle rectangle (hypoténuse = plus grand côté) ; parallélisme par perpendicularité à une même droite ; Thalès $\dfrac{OA}{OB}=\dfrac{AD}{BC}$ ; volume du cône $\dfrac{\pi R^{2}H}{3}$, tronc de cône = différence de deux cônes (Q12–Q15).
- **Calcul littéral et équations** : programme de calcul → expression littérale ; double distributivité pour comparer deux programmes ; lecture du tableur ; équation produit nul (Q16–Q23).
- **Angles et programmation** : angles du carré (90°) et du triangle équilatéral (60°), angle plat (180°) ; blocs de construction : convertir les longueurs avec l’échelle (10 pas = 1 cm) et tourner des angles extérieurs (120°, 90°) (Q24–Q26).

**Prérequis à revoir** : écriture scientifique et puissances de 10 ; identités remarquables ; critères de divisibilité ; vitesse moyenne et conversions d’unités ; probabilités ; fonctions affines ; Pythagore et Thalès ; volumes (pavé, cône, tronc de cône) ; équations (premier degré, produit nul) ; angles remarquables ; base de la programmation par blocs.

**Questions classiques transposables à d’autres sujets** : Q1 (écriture scientifique), Q2 (identité remarquable), Q4 (critère de divisibilité par 9), Q5 (vitesse en km/h), Q7 (baisse en pourcentage), Q10–Q11 (comparaison de tarifs, lecture de $f(x)=g(x)$), Q12 (calcul d’un côté de l’angle droit par le théorème de Pythagore), Q14 (Thalès), Q15 (volume de tronc de cône), Q17 (formule de tableur avec référence relative), Q18 (lecture d’un antécédent dans un tableur), Q22 (comparer deux programmes de calcul), Q23 (équation produit nul), Q24 (somme d’angles autour d’un point), Q25 (échelle et angle extérieur en programmation).
