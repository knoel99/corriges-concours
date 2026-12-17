# DNB Générale — Mathématiques — Amérique du Nord 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7cfe03c9d1e300bd431c30083d4bb58229bf6034#diff-2057f332f4664bcd3c30f76a0b3ee56a21b9eee643d1cfaf994647155845437e) |

## Présentation du sujet

Épreuve de mathématiques du Diplôme national du brevet, série générale, session 2021 (Amérique du Nord), durée 2 h, notée sur 100 points. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix ; toutes les réponses doivent être justifiées, sauf indication contraire (dans les exercices 3 et 4, « aucune justification n'est demandée »).

- **Exercice 1 (26 points)** : six affirmations vrai/faux à justifier — image d'une fonction, développement réduit, nombre premier, fréquences d'une série, trigonométrie dans le triangle rectangle, diagonale d'un rectangle par le théorème de Pythagore ;
- **Exercice 2 (21 points)** : lecture et exploitation du graphique distance-temps d'un triathlon — repérage des arrêts, longueur d'un tronçon, durée, comparaison de vitesses, vitesse moyenne sur l'ensemble ;
- **Exercice 3 (16 points)** : reconnaître et composer des transformations — symétrie axiale d'axe (DB), symétrie centrale de centre O, rotations de centre O et d'angle 45° — sur une figure de carrés numérotés ① à ⑧ ;
- **Exercice 4 (16 points)** : exécuter et combiner des instructions A, B, C et E modifiant un motif de neuf cases (démarche algorithmique) ;
- **Exercice 5 (21 points)** : géométrie dans l'espace et proportionnalité — surface à tapisser, prix au m², nombre de rouleaux et de pots, calcul d'une remise de 8 %.

## Exercice 1 — Six affirmations (26 points)

### Q1 — Affirmation n°1 : « l'image par f du nombre −1 est 2 »
#### Solution
L'image de $-1$ par $f$ s'obtient en remplaçant $x$ par $-1$ dans l'expression $f(x) = 3x - 7$ :

$$
\begin{aligned}
f(-1) &= 3 \times (-1) - 7 \\
      &= -3 - 7 \\
      &= -10
\end{aligned}
$$

Comme $f(-1) = -10 \ne 2$, l'affirmation est **fausse**.

### Q2 — Affirmation n°2 : « E = (x − 5)(x + 1) a pour forme développée et réduite x² − 4x − 5 »
#### Solution
On développe avec la double distributivité :

$$
\begin{aligned}
E &= (x-5)(x+1) \\
  &= x^2 + x - 5x - 5 \\
  &= x^2 - 4x - 5
\end{aligned}
$$

On retrouve bien l'expression annoncée : l'affirmation est **vraie**.

### Q3 — Affirmation n°3 : « lorsque $n = 5$, le nombre $2^n + 1$ est un nombre premier »
#### Solution
Pour $n = 5$, on obtient

$$
\begin{aligned}
2^5 + 1 &= 32 + 1 \\
        &= 33 \\
        &= 3 \times 11.
\end{aligned}
$$

Le nombre 33 admet 3 pour diviseur, en plus de 1 et de 33. L'affirmation est **fausse**.

### Q4 — Affirmation n°4 : « la fréquence d'apparition du 6 est 0 »
#### Solution
La somme des fréquences de toutes les valeurs d'une série vaut 1. La somme des fréquences des faces 1 à 5 vaut :

$$
\begin{aligned}
\frac{3}{15} + \frac{4}{15} + \frac{5}{15} + \frac{2}{15} + \frac{1}{15}
  &= \frac{15}{15} \\
  &= 1
\end{aligned}
$$

La fréquence du 6 vaut donc $1 - 1 = 0$ : l'affirmation est **vraie**.

### Q5 — Affirmation n°5 : « le segment [RS] mesure environ 164 cm »
#### Solution
Dans le triangle RAS rectangle en S, pour l'angle $\widehat{ARS} = 26^\circ$, le côté $[AS]$ est le côté opposé et le côté $[RS]$ est le côté adjacent :

$$\tan(\widehat{ARS}) = \frac{AS}{RS}$$

d'où :

$$
\begin{aligned}
RS &= \frac{AS}{\tan(26^\circ)} \\
   &= \frac{80}{\tan(26^\circ)} \\
   &\approx 164\ \text{cm}
\end{aligned}
$$

Le segment $[RS]$ mesure bien environ 164 cm : l'affirmation est **vraie**.

### Q6 — Affirmation n°6 : « les diagonales de ce rectangle mesurent exactement 186 cm »
#### Solution
Le rectangle a pour longueur 160 cm et largeur 95 cm. Le théorème de Pythagore dans le triangle formé par deux côtés et une diagonale donne :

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

Les diagonales mesurent **environ** 186 cm, mais pas **exactement** 186 cm, car $186^2 = 34\,596 \ne 34\,625$. L'affirmation est **fausse**.

## Exercice 2 — Le triathlon (21 points)

### Q1 — Premier changement d'équipement
#### Solution
Pendant un changement d'équipement, l'athlète ne progresse plus : sur le graphique distance-temps, cela correspond à un **segment horizontal**. À 0,4 km, la natation s'achève. Le premier segment horizontal commence à l'abscisse 14. L'athlète s'est donc arrêtée au bout de **14 minutes**.

### Q2 — Longueur du parcours de cyclisme
#### Solution
La distance totale est de 12,9 km, la natation 400 m $= 0{,}4$ km et la course à pied 2,5 km. La longueur du parcours de cyclisme est donc :

$$d_{\text{cyclisme}} = 12{,}9 - 0{,}4 - 2{,}5$$

$$\boxed{d_{\text{cyclisme}} = 10\ \text{km}}$$

### Q3 — Durée de l'épreuve de course à pied
#### Solution
La course à pied est le dernier tronçon de la courbe (entre 10,4 km et 12,9 km). Sur le graphique, le deuxième segment horizontal se termine à 44 min et l'arrivée se lit à 56 min. La course dure **$56 - 44 = 12$ minutes**.

### Q4 — Épreuve pendant laquelle l'athlète a été la moins rapide
#### Solution
Sur un graphique distance-temps, la vitesse est la **pente** de chaque tronçon. Le cyclisme commence à la fin du premier arrêt, à 15 min, et se termine au point M, à 42 min. Il dure donc $42 - 15 = 27$ min. On divise chaque distance par la durée correspondante en heures.

- En natation, $0{,}4 \div (14/60) \approx 1{,}71$ km/h.
- En cyclisme, $10 \div (27/60) \approx 22{,}22$ km/h.
- En course à pied, $2{,}5 \div (12/60) = 12{,}5$ km/h.

L'athlète a donc été la moins rapide **en natation**.

### Q5 — Vitesse moyenne sur l'ensemble du triathlon
#### Solution
Le dernier point du graphique a pour abscisse 56. La durée totale, changements d'équipement inclus, est de 56 minutes, soit $\frac{56}{60}$ h. En divisant la distance totale par cette durée, on obtient

$$
\begin{aligned}
v &= \frac{12{,}9}{56/60} \\
  &\approx 13{,}82\ \text{km/h}
\end{aligned}
$$

**Non, la vitesse moyenne est inférieure à 14 km/h.**

## Exercice 3 — Symétries et rotations (16 points)

La figure est obtenue en appliquant plusieurs fois **la même rotation de centre O et d'angle 45°** : les carrés ① à ⑧ se déduisent donc l'un de l'autre par des rotations d'angle multiple de 45°. La figure montre que les numéros se suivent dans le sens des aiguilles d'une montre. En particulier, la rotation de centre O qui transforme le carré ① en le carré ② est d'angle 45°.

### Q1 — Deux carrés images l'un de l'autre par la symétrie d'axe (DB)
#### Solution
Les **carrés ② et ⑧** sont images l'un de l'autre par la symétrie d'axe (DB).

### Q2 — Le carré ③ est-il l'image du carré ⑧ par la symétrie centrale de centre O ?
#### Solution
La symétrie centrale de centre O est la **rotation d'angle 180° de centre O**. Or $180 = 4 \times 45$ : cette rotation fait avancer de 4 carrés dans l'ordre des rotations successives. En comptant à partir de ⑧ :

⑧ → ① → ② → ③ → ④

L'image du carré ⑧ par la symétrie centrale de centre O est le carré **④**, et non le carré ③.

**Le carré ③ n'est donc pas l'image du carré ⑧ par la symétrie centrale de centre O.**

### Q3 — Image du carré ⑧ par la rotation qui transforme ① en ②
#### Solution
Cette rotation est d'angle 45° (elle fait passer d'un carré au suivant dans l'ordre des rotations). Or le carré ⑧ est celui qui précède immédiatement le carré ① : en avançant d'un cran depuis ⑧, on obtient le carré ①.

**L'image du carré ⑧ est le carré ①.**

### Q4 — Image du segment [EF] par la rotation qui transforme ② en ⑤
#### Solution
La rotation qui transforme ② en ⑤ est de centre O et d'angle $3 \times 45^\circ = 135^\circ$ dans le sens des aiguilles d'une montre. Elle envoie E sur H et F sur I. L'image de [EF] est donc **le segment [HI]**.

## Exercice 4 — Instructions sur un motif (16 points)

On repère les neuf cases du motif en trois lignes (haut, milieu, bas) et trois colonnes (gauche, centre, droite). L'instruction A noircit la case **centrale**, B noircit les cases **bas-gauche** et **haut-droite**, C noircit les cases **médianes à gauche et à droite**, et E **inverse** les couleurs. On part chaque fois d'un motif tout blanc.

### Q1 — Motif obtenu avec la suite A B
#### Solution
A noircit la case centrale ; B noircit ensuite les cases bas-gauche et haut-droite (déjà blanches, elles passent en noir). Trois cases sont noires :

```text
haut     :  blanc    blanc    noir
milieu   :  blanc    noir     blanc
bas      :  noir     blanc    blanc
```

### Q2 — Les deux propositions qui donnent le motif cible
#### Solution
On exécute chacune des quatre propositions à partir d'un motif tout blanc :

- **Proposition n°1 (A B C)** : cases noires = centre, bas-gauche, haut-droite, puis médianes gauche et droite, soit **la ligne du milieu et les deux coins haut-droite et bas-gauche** (cinq cases noires) ;
- **Proposition n°2 (C E)** : C noircit les deux cases médianes ; E inverse tout : ces deux cases redeviennent blanches et les **sept autres** deviennent noires ;
- **Proposition n°3 (B C E C)** : B et C noircissent bas-gauche, haut-droite et les deux médianes ; E inverse (seules les cinq cases non touchées deviennent noires) ; C rajoute les deux médianes : toutes les cases sont noires **sauf bas-gauche et haut-droite** ;
- **Proposition n°4 (C A E A)** : C et A noircissent médianes et centre ; E inverse (les six autres cases deviennent noires) ; A rajoute le centre : toutes les cases sont noires **sauf les deux médianes**.

Les propositions n°2 et n°4 donnent **exactement le même motif** (tout noir sauf les deux cases médianes gauche et droite). Comme l'énoncé précise que **deux** propositions permettent d'obtenir le motif cible, ce sont nécessairement celles-là :

$$\boxed{\text{les propositions n°2 et n°4 permettent d'obtenir le motif cible}}$$

(le motif cible est donc celui dont toutes les cases sont noires sauf les deux cases médianes).

### Q3 — Suite d'instructions pour le motif cible
#### Solution
Une suite qui convient est **A B E**. Le motif demandé inverse les couleurs de celui de la question 1. Après A B, l'instruction E rend blanches les cases en haut à droite, au centre et en bas à gauche, et noircit les six autres.

## Exercice 5 — Rénovation d'une salle de bain (21 points)

D'après le schéma coté, la salle de bain est un parallélépipède rectangle de **3,50 m de long, 2,50 m de large et 2,50 m de haut** ; la **porte** mesure 0,80 m de large et 2,10 m de haut, la **fenêtre** 1,60 m de large et 1,20 m de haut.

### Q1 — Surface à recouvrir de papier peint
#### Solution
Les quatre murs ont pour hauteur 2,50 m ; leur surface totale vaut périmètre $\times$ hauteur, de laquelle on retranche la porte et la fenêtre :

$$
\begin{aligned}
S &= 2 \times (3{,}50 + 2{,}50) \times 2{,}50 - 0{,}80 \times 2{,}10 - 1{,}60 \times 1{,}20 \\
  &= 30 - 1{,}68 - 1{,}92
\end{aligned}
$$

$$\boxed{S = 26{,}4\ \text{m}^2}$$

### Q2 — Prix d'un mètre carré de papier peint
#### Solution
Un rouleau coûte 16,95 € et couvre 5,3 m². Le prix d'un mètre carré est :

$$
\begin{aligned}
p &= \frac{16{,}95}{5{,}3} \\
  &\approx 3{,}198\ \text{euros par m}^2
\end{aligned}
$$

$$\boxed{p \approx 3{,}20\ \text{euros par m}^2}$$

### Q3 — Coût de la rénovation en suivant les conseils du vendeur
#### Solution
Nombre de rouleaux nécessaires pour couvrir 26,4 m² :

$$\frac{26{,}4}{5{,}3} \approx 4{,}98$$

Le papier peint se vend au rouleau entier : il faut **5 rouleaux**, auxquels le vendeur conseille d'ajouter 1 rouleau pour les pertes, soit **6 rouleaux** :

$$6 \times 16{,}95 = 101{,}70\ \text{euros}$$

Pour la colle, on compte 1 pot pour 4 rouleaux : pour 6 rouleaux, il faut **2 pots** :

$$2 \times 5{,}70 = 11{,}40\ \text{euros}$$

Coût total de la rénovation :

$$101{,}70 + 11{,}40 = 113{,}10\ \text{euros}$$

$$\boxed{\text{la rénovation coûtera } 113{,}10\ \text{euros}}$$

### Q4 — Prix à payer après une remise de 8 %
#### Solution
Une remise de 8 % revient à payer 92 % du prix, c'est-à-dire à multiplier par $\dfrac{92}{100} = 0{,}92$ :

$$113{,}10 \times 0{,}92 = 104{,}052$$

$$\boxed{\text{prix à payer après remise} \approx 104{,}05\ \text{euros}}$$

## Bilan

- **Exercice 1** : calculer une image ($f(-1) = -10$), développer une expression ($x^2 - 4x - 5$), reconnaître que $33 = 3 \times 11$ n'est pas premier, utiliser la somme des fréquences égale à 1, la tangente d'un angle aigu ($RS = AS / \tan \widehat{ARS} \approx 164$ cm) et le théorème de Pythagore ($\sqrt{34\,625} \approx 186{,}1$ cm). Dans l'affirmation 6, l'arrondi au centimètre ne suffit pas pour conclure à une égalité exacte.
- **Exercice 2** : sur un graphique distance-temps, un arrêt est un segment horizontal, la vitesse est la pente ; la longueur d'un tronçon s'obtient aussi par la différence des distances connues (cyclisme : $12{,}9 - 0{,}4 - 2{,}5 = 10$ km). La vitesse moyenne sur l'ensemble des 56 minutes, arrêts inclus, est d'environ 13,82 km/h.
- **Exercice 3** : la symétrie centrale de centre O est la rotation de 180° ($4 \times 45^\circ$) ; avec des carrés numérotés dans l'ordre des rotations de 45°, l'image de ⑧ par la symétrie centrale est ④, et son image par la rotation ①→② est ①. L'image d'un segment par une rotation de 135° est le segment des images des extrémités.
- **Exercice 4** : exécuter une suite d'instructions case par case ; les propositions n°2 (C E) et n°4 (C A E A) donnent le même motif — tout noir sauf les deux cases médianes — qui est donc le motif cible. Réflexe : lorsqu'un énoncé annonce que deux propositions coïncident, chercher d'abord les suites qui donnent le même résultat.
- **Exercice 5** : surface des murs = périmètre $\times$ hauteur moins les ouvertures ($26{,}4\ \text{m}^2$) ; prix au m² $16{,}95/5{,}3 \approx 3{,}20$ € ; vente au rouleau entier avec arrondi à l'unité supérieure ($5 + 1 = 6$ rouleaux), achat de $2$ pots entiers de colle, total 113,10 € ; remise de 8 % : multiplier par 0,92, soit 104,05 €.
