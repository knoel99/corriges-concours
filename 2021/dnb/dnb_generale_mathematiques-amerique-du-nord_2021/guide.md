# DNB Générale — Mathématiques — Amérique du Nord 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7cfe03c9d1e300bd431c30083d4bb58229bf6034#diff-d38bcdcff72e9a7b0ab0b4341042e8709e797d25b589ea5da2e9dfe2191dc42a) |

## Présentation du sujet

Épreuve de mathématiques du **Diplôme national du brevet, série générale**, session 2021 (Amérique du Nord), durée 2 h, notée sur 100 points, calculatrice autorisée (mode examen ou « type collège »), dictionnaire interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre qui convient ; toutes les réponses doivent être justifiées, sauf dans les exercices 3 et 4 où « aucune justification n'est demandée ». Si une réponse est inachevée, le sujet demande de laisser une trace de la recherche.

**Découpage et notions mobilisées** :

- **Exercice 1 (26 points)** — six affirmations vrai/faux : image d'une fonction affine, développement réduit d'un produit, nombre premier, fréquences d'une série statistique, tangente dans le triangle rectangle, théorème de Pythagore et diagonale d'un rectangle. C'est l'exercice le plus lourd en points. Chaque réponse doit être justifiée ;
- **Exercice 2 (21 points)** — lecture d'un graphique distance-temps d'un triathlon : repérage des arrêts, longueur d'un tronçon, durée d'une épreuve, comparaison de vitesses, vitesse moyenne sur l'ensemble. Notions : proportionnalité, conversions (m/km, minutes/heures), vitesse = distance/durée ;
- **Exercice 3 (16 points)** — transformations : symétrie axiale d'axe (DB), symétrie centrale de centre O, rotations de centre O et d'angle 45°, image d'un carré et d'un segment ;
- **Exercice 4 (16 points)** — exécution et combinaison d'instructions sur un motif de neuf cases : pensée algorithmique (suite d'instructions, inversion, effet d'une instruction répétée sur une case déjà noire) ;
- **Exercice 5 (21 points)** — géométrie dans l'espace et pourcentages : surface des murs moins les ouvertures, prix au m², vente au rouleau entier avec conseil du vendeur, remise de 8 %.

**Difficulté et gestion du temps** : 2 h pour cinq exercices, soit environ 20 à 25 minutes par exercice en gardant du temps pour la relecture. L'épreuve est d'un niveau standard de brevet ; les questions de calcul pur (exercice 1, exercice 5) rapportent des points de façon fiable. **Questions abordables à ne pas manquer** : toutes les affirmations de l'exercice 1, la question 2 de l'exercice 2 (calcul direct), les questions 2 et 3 de l'exercice 3, l'exercice 5 en entier. Les questions de lecture graphique (exercice 2) demandent de la précision : lire les valeurs à la règle sur les axes.

## Exercice 1 — Six affirmations (26 points)

Chaque affirmation se traite de la même façon : on **calcule** ou on **démontre**, puis on conclut par « vraie » ou « fausse ». **Rappel de cours** : l'image de $a$ par $f$ est $f(a)$ ; un nombre premier a exactement deux diviseurs (1 et lui-même) ; la somme des fréquences de toutes les valeurs d'une série vaut 1 ; dans un triangle rectangle, $\tan(\text{angle}) = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$ ; le théorème de Pythagore donne la diagonale d'un rectangle : $d^2 = L^2 + \ell^2$.

### Q1
> [!INDICATION]
> L'image d'un nombre par une fonction s'obtient en remplaçant la variable par ce nombre dans l'expression de la fonction. Calculer $f(-1)$ et comparer à 2.

#### Solution
Avec $f(x) = 3x - 7$ :

$$
\begin{aligned}
f(-1) &= 3 \times (-1) - 7 \\
      &= -3 - 7 \\
      &= -10
\end{aligned}
$$

L'image de $-1$ par $f$ vaut $-10$. Elle diffère de 2 : **l'affirmation est fausse**.

> [!PIEGE]
> Le produit $3 \times (-1)$ est négatif. Garder les parenthèses autour de $-1$ aide à conserver le signe moins.

### Q2
> [!INDICATION]
> Développer $(x-5)(x+1)$ avec la double distributivité : quatre produits à faire, puis réduire les termes en $x$.

#### Solution
$$
\begin{aligned}
E &= (x-5)(x+1) \\
  &= x^2 + x - 5x - 5 \\
  &= x^2 - 4x - 5
\end{aligned}
$$

L'expression développée et réduite est bien $x^2 - 4x - 5$ : **l'affirmation est vraie**.

> [!METHODE]
> Contrôle rapide du développement de $(x+a)(x+b)$ : le coefficient de $x$ vaut $a+b$ et le terme constant vaut $ab$.
> Ici $a = -5$, $b = 1$ : $-5 + 1 = -4$ et $-5 \times 1 = -5$.

### Q3
> [!INDICATION]
> Dans $2^n + 1$, $n$ est un exposant. Calculer la puissance avant d'ajouter 1, puis chercher les diviseurs du résultat.

#### Solution
Pour $n = 5$, on calcule d'abord $2^5 = 32$. En ajoutant 1, on obtient 33. Comme $33 = 3 \times 11$, ce nombre a d'autres diviseurs que 1 et lui-même. **L'affirmation est fausse.**

> [!METHODE]
> Pour montrer qu'un entier n'est pas premier, il suffit de trouver un diviseur strictement compris entre 1 et cet entier. Ici, la somme des chiffres de 33 vaut 6, donc 33 est divisible par 3.

### Q4
> [!INDICATION]
> Les fréquences de toutes les faces additionnées valent toujours 1 : en déduire la fréquence manquante du 6.

#### Solution
La somme des fréquences des faces 1 à 5 vaut :

$$
\begin{aligned}
\frac{3}{15} + \frac{4}{15} + \frac{5}{15} + \frac{2}{15} + \frac{1}{15}
  &= \frac{15}{15} \\
  &= 1
\end{aligned}
$$

La somme de toutes les fréquences valant 1, la fréquence d'apparition du 6 vaut $1 - 1 = 0$. **L'affirmation est vraie** (sur 15 lancers, la face 6 n'est jamais apparue).

> [!PIEGE]
> Ne pas conclure « le dé est truqué » ou « la fréquence du 6 sera toujours 0 » : la question porte sur ces 15 lancers seulement. Une fréquence de 0 sur 15 lancers reste parfaitement compatible avec un dé équilibré.

### Q5
> [!INDICATION]
> Dans le triangle RAS rectangle en S, repérer pour l'angle de 26° quel côté est opposé et quel côté est adjacent. Le côté qui porte l'angle droit et l'angle de 26° est l'adjacent. Quelle formule relie opposé et adjacent sans faire intervenir l'hypoténuse ?

#### Solution
Dans le triangle RAS rectangle en S, l'hypoténuse est $[AR]$. Pour l'angle $\widehat{ARS} = 26^\circ$, le côté $[AS]$ (longueur 80 cm) est le côté **opposé** et le côté $[RS]$ est le côté **adjacent**. La formule qui relie opposé et adjacent est la tangente :

$$\tan(\widehat{ARS}) = \frac{AS}{RS}$$

En isolant $RS$ :

$$
\begin{aligned}
RS &= \frac{AS}{\tan(26^\circ)} \\
   &= \frac{80}{\tan(26^\circ)} \\
   &\approx 164\ \text{cm}
\end{aligned}
$$

Le segment $[RS]$ mesure bien environ 164 cm : **l'affirmation est vraie**.

> [!PIEGE]
> Confondre cosinus et tangente : le cosinus relie adjacent et hypoténuse. Ici l'hypoténuse est inconnue et n'est pas demandée — c'est justement l'indice qu'il faut la tangente.

> [!METHODE]
> Dans un triangle rectangle, classer les trois côtés par rapport à l'angle choisi (opposé, adjacent, hypoténuse) **avant** d'écrire la formule : c'est la moitié du travail.

### Q6
> [!INDICATION]
> Le théorème de Pythagore donne la valeur **exacte** de la diagonale. La comparer à 186 : la question dit « exactement », pas « environ ».

#### Solution
La diagonale $d$ du rectangle (longueur 160 cm, largeur 95 cm) vérifie, par le théorème de Pythagore :

$$
\begin{aligned}
d^2 &= 160^2 + 95^2 \\
    &= 25\,600 + 9\,025 \\
    &= 34\,625
\end{aligned}
$$

$$
\begin{aligned}
d &= \sqrt{34\,625} \\
  &\approx 186{,}1\ \text{cm}
\end{aligned}
$$

Les diagonales mesurent environ 186 cm, mais pas exactement : si la diagonale mesurait exactement 186 cm, on aurait $d^2 = 186^2 = 34\,596$, alors que $d^2 = 34\,625$. **L'affirmation est fausse.**

> [!METHODE]
> Pour comparer « exactement », comparer sans approximation : élever 186 au carré plutôt qu'arrondir la racine. Deux nombres positifs différents ont des carrés différents.

## Exercice 2 — Le triathlon (21 points)

Le graphique donne la **distance parcourue en fonction du temps**. **Rappel de cours** : sur un tel graphique, un arrêt apparaît comme un **segment horizontal** (la distance n'augmente plus), et la **vitesse** d'un tronçon est sa pente, c'est-à-dire distance parcourue divisée par durée. Penser aux conversions : 400 m = 0,4 km ; pour des km/h, diviser des kilomètres par des heures (1 h = 60 min).

### Q1
> [!INDICATION]
> Chercher sur la courbe le premier passage où la distance cesse d'augmenter pendant que le temps continue de courir. L'abscisse de ce point est la réponse.

#### Solution
Pendant un changement d'équipement, l'athlète ne progresse plus : le graphique présente un **segment horizontal**. À 0,4 km, la natation s'achève. Le premier segment horizontal commence à l'abscisse 14 et se termine à l'abscisse 15. L'athlète s'est donc arrêtée au bout de **14 minutes**.

### Q2
> [!INDICATION]
> L'énoncé donne la distance totale et le tableau donne les distances des deux autres épreuves. Une soustraction suffit, sans même lire le graphique.

#### Solution
Le triathlon fait 12,9 km au total, dont 0,4 km de natation (400 m) et 2,5 km de course à pied. Le parcours de cyclisme mesure donc :

$$d_{\text{cyclisme}} = 12{,}9 - 0{,}4 - 2{,}5$$

$$\boxed{d_{\text{cyclisme}} = 10\ \text{km}}$$

> [!METHODE]
> Quand un total et toutes les parties sauf une sont connus, la partie manquante s'obtient par différence — souvent plus rapide et plus précis qu'une lecture graphique.

### Q3
> [!INDICATION]
> La course à pied est le dernier tronçon de la courbe : sa durée est l'écart entre deux abscisses — la fin du graphique et la reprise après le deuxième arrêt.

#### Solution
La course à pied est la dernière épreuve (dernier tronçon montant, entre 10,4 km et 12,9 km). Le point M, d'abscisse 42, marque la fin du cyclisme. Le deuxième segment horizontal se termine à 44 min, au départ de la course. L'arrivée se lit à 56 min. La course dure **$56 - 44 = 12$ minutes**.

### Q4
> [!INDICATION]
> Trois vitesses à comparer : distance de chaque épreuve divisée par sa durée (durées lues sur le graphique, converties en heures). Sur le graphique même, comparer les pentes des trois tronçons.

#### Solution
Le cyclisme commence à 15 min, à la fin du premier arrêt, et se termine à 42 min, au point M. Il dure donc $42 - 15 = 27$ min. Pour la natation et la course, on reprend les durées des questions 1 et 3. On calcule chaque vitesse avec $v = \dfrac{d}{\Delta t}$ en divisant d'abord les durées en minutes par 60 pour les convertir en heures.

- En natation, $0{,}4 \div (14/60) \approx 1{,}71$ km/h.
- En cyclisme, $10 \div (27/60) \approx 22{,}22$ km/h.
- En course à pied, $2{,}5 \div (12/60) = 12{,}5$ km/h.

L'athlète a donc été la moins rapide **en natation**.

> [!PIEGE]
> Comparer des vitesses et non des durées : l'épreuve la plus longue n'est pas forcément la plus lente (ici le cyclisme, le plus long en distance, est le plus rapide). Tout passer en km/h avant de comparer.

### Q5
> [!INDICATION]
> Diviser la distance totale par la durée totale, changements d'équipement inclus. Dans quelle unité faut-il exprimer la durée pour obtenir des km/h ?

#### Solution
L'arrivée se lit à 56 min sur le graphique. Cette durée comprend les deux changements d'équipement. Comme une heure compte 60 minutes, l'athlète a parcouru 12,9 km en $\frac{56}{60}$ h. Sa vitesse moyenne vaut donc

$$
\begin{aligned}
v &= \frac{12{,}9}{56/60} \\
  &\approx 13{,}82\ \text{km/h}
\end{aligned}
$$

**Non, la vitesse moyenne est inférieure à 14 km/h.**

> [!METHODE]
> On peut aussi comparer les durées. À 14 km/h, il faudrait $\frac{12{,}9}{14}$ h, soit environ $55{,}29$ min, pour parcourir 12,9 km. L'athlète a mis plus de temps pour la même distance.

## Exercice 3 — Symétries et rotations (16 points)

**Rappel de cours** : la **symétrie centrale de centre O** est exactement la **rotation d'angle 180° de centre O** ; une rotation de centre O et d'angle $\theta$ préserve les longueurs et transforme un segment en le segment joignant les images de ses extrémités. Ici la figure est obtenue en appliquant **plusieurs fois la même rotation de centre O et d'angle 45°** : on lit sur la figure que les numéros se suivent **dans le sens des aiguilles d'une montre**, à raison de 45° par étape. Aucune justification n'est demandée, mais la méthode reste la même.

### Q1
> [!INDICATION]
> L'axe (DB) est vertical. Chercher deux carrés à la même hauteur, de part et d'autre de cet axe, qui se superposeraient si on pliait la figure le long de (DB).

#### Solution
Les **carrés ② et ⑧** se superposent lorsqu'on plie la figure le long de (DB). Ils sont donc images l'un de l'autre par cette symétrie. Les paires ③ et ⑦ ou ④ et ⑥ conviennent aussi.

### Q2
> [!INDICATION]
> Traduire la symétrie centrale de centre O en rotation : quel angle ? Combien de « crans » de 45° cela fait-il dans l'ordre des carrés numérotés ?

#### Solution
La symétrie centrale de centre O est la **rotation d'angle 180° de centre O**. Or $180 = 4 \times 45$ : cette rotation fait avancer de **4 crans** dans l'ordre des rotations successives. En comptant à partir du carré ⑧ :

⑧ → ① → ② → ③ → ④

L'image du carré ⑧ par la symétrie centrale de centre O est le carré **④**, et non le carré ③ : **le carré ③ n'est pas l'image du carré ⑧ par la symétrie centrale de centre O.**

> [!PIEGE]
> La symétrie centrale n'est pas une symétrie axiale : c'est un demi-tour. Pour éviter de s'arrêter à ③, compter les déplacements. Le carré ⑧ est le point de départ et le premier déplacement mène à ①.

### Q3
> [!INDICATION]
> La rotation qui transforme ① en ② est d'angle 45°, c'est-à-dire « un cran » dans la numérotation. Où se situe ⑧ par rapport à ① dans cet ordre ?

#### Solution
Cette rotation est d'angle 45° (elle envoie chaque carré sur le suivant dans l'ordre des rotations). Le carré ⑧ est celui qui précède immédiatement le carré ① : en avançant d'un cran depuis ⑧, on retombe sur le carré ① (après ⑧, la rotation boucle sur ①).

**L'image du carré ⑧ est le carré ①.**

### Q4
> [!INDICATION]
> Combien de crans séparent ② de ⑤ dans le sens des aiguilles d'une montre ? Faire avancer chacune des extrémités de [EF] du même nombre de crans dans ce sens.

#### Solution
Pour passer de ② à ⑤, on avance de trois crans dans le sens des aiguilles d'une montre. La rotation de centre O a donc pour angle $3 \times 45^\circ = 135^\circ$. On suit les sommets extérieurs dans ce même sens.

- E → F → G → H
- F → G → H → I

L'image du segment [EF] joint les images de ses extrémités. C'est donc **le segment [HI]**.

> [!METHODE]
> Pour déterminer l'image d'un segment par une rotation, repérer le centre, l'angle et le sens de rotation. Transformer ensuite les deux extrémités et joindre les points obtenus.

## Exercice 4 — Instructions sur un motif (16 points)

**Rappel de cours** : une suite d'instructions s'exécute **dans l'ordre**, chaque instruction s'appliquant au résultat de la précédente. Ici, « noircir » une case déjà noire ne change rien, et l'instruction E **inverse** toutes les couleurs. Aucune justification n'est demandée : seul le motif final compte, mais il faut le vérifier instruction par instruction. On repère les cases en trois lignes (haut, milieu, bas) et trois colonnes (gauche, centre, droite).

### Q1
> [!INDICATION]
> Partir du motif tout blanc : A touche une seule case, B en touche deux. Y a-t-il un risque de chevauchement entre les deux ?

#### Solution
A noircit la case **centrale** ; B noircit ensuite les cases **bas-gauche** et **haut-droite** (encore blanches, elles passent en noir). Trois cases sont noires, aucune n'ayant été touchée deux fois :

```text
haut     :  blanc    blanc    noir
milieu   :  blanc    noir     blanc
bas      :  noir     blanc    blanc
```

### Q2
> [!INDICATION]
> Exécuter les quatre propositions jusqu'au bout, chacune sur un motif tout blanc. Une piste : l'énoncé annonce que **deux** propositions donnent le motif cible — deux des quatre résultats doivent donc coïncider entre eux.

#### Solution
On exécute les quatre propositions à partir d'un motif tout blanc :

- **Proposition n°1 (A B C)** : A → centre ; B → bas-gauche, haut-droite ; C → médianes gauche et droite. Résultat : cinq cases noires formant **la ligne du milieu et la diagonale allant du bas à gauche au haut à droite** ;
- **Proposition n°2 (C E)** : C → médianes ; E inverse tout : les médianes redeviennent blanches et les **sept autres cases** deviennent noires ;
- **Proposition n°3 (B C E C)** : B et C → bas-gauche, haut-droite, médianes ; E inverse : seules les cinq cases non touchées deviennent noires ; C rajoute les deux médianes. Résultat : toutes les cases noires **sauf bas-gauche et haut-droite** ;
- **Proposition n°4 (C A E A)** : C et A → médianes et centre ; E inverse : les six autres cases deviennent noires ; A rajoute le centre. Résultat : toutes les cases noires **sauf les deux médianes**.

Les propositions n°2 et n°4 donnent **exactement le même motif** (tout noir sauf les deux cases médianes gauche et droite). Comme l'énoncé garantit que **deux** propositions exactement permettent d'obtenir le motif cible, ce sont nécessairement celles-là :

$$\boxed{\text{les propositions n°2 et n°4 permettent d'obtenir le motif cible}}$$

et le motif cible est celui dont toutes les cases sont noires sauf les deux cases médianes.

> [!METHODE]
> Après avoir repéré les résultats identiques, les comparer au motif demandé. Ici, les seules cases blanches sont à gauche et à droite de la case centrale.

> [!PIEGE]
> L'instruction E s'applique à **tout** le motif, y compris aux cases noircies par les instructions précédentes. Oublier que les cases noircies par C puis inversées par E redeviennent blanches est l'erreur type de cet exercice.

### Q3
> [!INDICATION]
> Commencer par décrire le motif cible case par case. Ensuite : quelles instructions placent plusieurs cases d'un coup ? Dans quel ordre les enchaîner, et à quel moment E peut-il simplifier la suite ?

#### Solution
Les trois cases blanches du motif demandé sont en haut à droite, au centre et en bas à gauche. Ce sont exactement les trois cases noires obtenues à la question 1 avec A B. Il suffit donc d'inverser les couleurs avec E.

La suite **A B E** donne bien le motif demandé.

```text
haut     :  noir     noir     blanc
milieu   :  noir     blanc    noir
bas      :  blanc    noir     noir
```

## Exercice 5 — Rénovation d'une salle de bain (21 points)

**Rappel de cours** : la surface latérale d'un parallélépipède rectangle se calcule par **périmètre de la base $\times$ hauteur** ; les ouvertures (porte, fenêtre) se retranchent une à une. Pour les pourcentages : augmenter de $t\ \%$ revient à multiplier par $\left(1 + \dfrac{t}{100}\right)$, **diminuer** de $t\ \%$ revient à multiplier par $\left(1 - \dfrac{t}{100}\right)$.

D'après le schéma coté, la salle mesure **3,50 m de long, 2,50 m de large, 2,50 m de haut** ; la **porte** fait 0,80 m $\times$ 2,10 m, la **fenêtre** mesure 1,60 m de large et 1,20 m de haut.

### Q1
> [!INDICATION]
> Les quatre murs ont la même hauteur. Multiplier le périmètre de la salle par cette hauteur. Quelles sont les deux surfaces à retrancher ?

#### Solution
Les quatre murs ont pour hauteur 2,50 m et le périmètre de la salle vaut $2 \times (3{,}50 + 2{,}50) = 12$ m. La surface à recouvrir est le total moins la porte moins la fenêtre :

$$
\begin{aligned}
S &= 2 \times (3{,}50 + 2{,}50) \times 2{,}50 - 0{,}80 \times 2{,}10 - 1{,}60 \times 1{,}20 \\
  &= 30 - 1{,}68 - 1{,}92
\end{aligned}
$$

$$\boxed{S = 26{,}4\ \text{m}^2}$$

> [!PIEGE]
> Ne pas oublier qu'il y a **quatre** murs (facteur 2 dans le périmètre), ni retrancher le plafond ou le sol : on ne tapisse que les murs, sans compter la porte et la fenêtre.

### Q2
> [!INDICATION]
> Un rouleau coûte 16,95 € pour 5,3 m² : quel calcul donne le prix d'**un** mètre carré ?

#### Solution
Le prix d'un mètre carré est le prix du rouleau divisé par la surface couverte :

$$
\begin{aligned}
p &= \frac{16{,}95}{5{,}3} \\
  &\approx 3{,}198\ \text{euros par m}^2
\end{aligned}
$$

$$\boxed{p \approx 3{,}20\ \text{euros par m}^2}$$

> [!METHODE]
> Un prix « au m² » se garde en valeur approchée avec deux décimales (au centime), comme le demande l'énoncé — ne pas arrondir plus tôt dans les calculs suivants : conserver la valeur exacte $\frac{16{,}95}{5{,}3}$ pour la suite si besoin.

### Q3
> [!INDICATION]
> Trois étapes : combien de rouleaux couvrent 26,4 m² (vente au rouleau **entier**) ? Que change le conseil du vendeur ? Combien de pots de colle pour ce nombre de rouleaux (1 pot pour 4 rouleaux) ?

#### Solution
Nombre de rouleaux nécessaires pour couvrir 26,4 m² :

$$\frac{26{,}4}{5{,}3} \approx 4{,}98$$

Le papier peint se vend au rouleau entier : il faut **5 rouleaux**. Le vendeur conseille d'ajouter **1 rouleau** pour les pertes de découpe, soit **6 rouleaux** :

$$6 \times 16{,}95 = 101{,}70\ \text{euros}$$

Pour la colle, on compte **1 pot pour 4 rouleaux** : pour 6 rouleaux, un seul pot ne suffit pas, il en faut **2** :

$$2 \times 5{,}70 = 11{,}40\ \text{euros}$$

Coût total de la rénovation :

$$101{,}70 + 11{,}40 = 113{,}10\ \text{euros}$$

$$\boxed{\text{la rénovation coûtera } 113{,}10\ \text{euros}}$$

> [!PIEGE]
> Deux arrondis à ne pas manquer : le nombre de rouleaux s'arrondit **à l'entier supérieur** (on ne peut pas acheter 4,98 rouleaux et 4 rouleaux ne suffisent pas), et le nombre de pots aussi (6 rouleaux demandent 1,5 pot de colle, il faut donc acheter 2 pots).

> [!METHODE]
> Justifier le nombre de rouleaux et de pots avant de calculer le coût total. Conclure par une phrase avec le montant en euros.

### Q4
> [!INDICATION]
> Une remise de 8 % : le prix payé représente quel pourcentage du prix initial ? Traduire en un coefficient multiplicatif.

#### Solution
Après une remise de 8 %, il reste à payer 92 % du prix, c'est-à-dire le prix initial multiplié par $\dfrac{92}{100} = 0{,}92$ :

$$113{,}10 \times 0{,}92 = 104{,}052$$

$$\boxed{\text{prix à payer après remise} \approx 104{,}05\ \text{euros}}$$

> [!PIEGE]
> Multiplier par 0,08 donne le **montant de la remise** (9,05 €), pas le prix à payer. Le prix après remise est $113{,}10 - 113{,}10 \times 0{,}08$, soit directement $113{,}10 \times 0{,}92$.

## Bilan

**Méthodes à retenir** :

- **Vrai/faux justifié** (exercice 1) : calculer ou démontrer, puis conclure par « vraie » ou « fausse » en une phrase. Sur les affirmations géométriques, classer les côtés (opposé, adjacent, hypoténuse) avant d'écrire la formule trigonométrique ; sur les « exactement », comparer les carrés plutôt que d'arrondir une racine ($186^2 = 34\,596 \ne 34\,625$).
- **Lecture d'un graphique distance-temps** (exercice 2) : arrêt = segment horizontal ; vitesse = pente ; longueur d'un tronçon = différence des distances quand le total et les autres parties sont connus (cyclisme : $10$ km) ; vitesse moyenne globale = distance totale / durée totale, arrêts inclus (environ 13,82 km/h sur 56 minutes).
- **Transformations** (exercice 3) : la symétrie centrale de centre O est la rotation de 180° ($4 \times 45^\circ$) ; avec des carrés numérotés dans l'ordre des rotations de 45°, l'image de ⑧ par le demi-tour est ④, son image par la rotation ①→② est ① ; l'image d'un segment joint les images de ses extrémités et conserve sa longueur.
- **Suites d'instructions** (exercice 4) : exécuter dans l'ordre, vérifier instruction par instruction, se souvenir que « noircir » une case noire ne change rien et que E inverse tout ; quand plusieurs propositions doivent coïncider, chercher d'abord les résultats identiques entre eux (n°2 et n°4).
- **Géométrie dans l'espace et pourcentages** (exercice 5) : surface des murs = périmètre $\times$ hauteur moins les ouvertures ($26{,}4\ \text{m}^2$) ; prix au m² = prix du rouleau / surface du rouleau ($\approx 3{,}20$ €) ; vente à l'unité entière avec arrondi **supérieur** (6 rouleaux, 2 pots, total 113,10 €) ; remise de 8 % = multiplier par 0,92 (104,05 €).

**Prérequis à revoir** si l'exercice 1 a résisté : image d'une fonction, double distributivité, définition d'un nombre premier, fréquences, formules de trigonométrie dans le triangle rectangle (cos, sin, tan) et théorème de Pythagore.

**Questions classiques transposables** : le triathlon (graphique distance-temps, vitesse moyenne) revient sous des habits variés (randonnée, course, remplissage de cuve) ; le calcul de surface avec ouvertures et pourcentage de remise (exercice 5) est un grand classique du brevet ; sur une figure formée par des rotations successives de même angle (exercice 3), on peut compter les pas dans le sens de la rotation.
