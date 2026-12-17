# DNB Générale — Mathématiques — Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70a69c05ae2e65825c9da71895fa08925c69dd5e#diff-aec2f14bd875b9b3ce14c4a8809af8fee851b96698ba60911891f44020ca34a6) |

## Présentation du sujet

L’épreuve dure 2 heures et est notée sur 100 points. Les cinq exercices sont indépendants. Les repères Q1 à Q26 suivent l’ordre de l’énoncé, dont les numéros sont rappelés dans chaque exercice. La calculatrice conforme aux consignes est autorisée.

- **Exercice 1, 16 points.** Quatre choix à faire sur les fonctions, le tableur et une identité remarquable. Aucune justification n’est demandée sur la copie.
- **Exercice 2, 22 points.** Une équerre de support mobilise Pythagore, les pourcentages, la trigonométrie et Thalès. La dernière question exige de prouver le coût minimal et de proposer une découpe qui l’atteint.
- **Exercice 3, 18 points.** Les gains des jeux se calculent en comptant les issues équiprobables. La dernière question combine un tirage et un tour de roue.
- **Exercice 4, 22 points.** Un même programme se lit sous trois formes, avec des nombres, des blocs Scratch et une expression littérale.
- **Exercice 5, 22 points.** Le tracé du circuit sert à déterminer une longueur, puis une vitesse. Les durées de tour suffisent aux questions sur les retrouvailles.

Pour commencer, les réponses au QCM et les applications directes des exercices 3 et 4 sont rapides à rédiger. On peut avancer dans la dernière partie du karting pendant que le calcul de longueur reste au brouillon. Avant de rendre la copie, relire les unités, les arrondis et les conclusions qui répondent aux questions.

## Exercice 1 — Questionnaire à choix multiples (16 points)

Pour une fonction affine de la forme $f(x)=ax+b$, le signe de $a$ donne le sens de variation et $b$ donne l’ordonnée à l’origine. L’image d’une valeur se lit en ordonnée sur la courbe. Sur la copie, indique chaque numéro et la réponse correspondante.

### Q1

*Question 1.*

> [!INDICATION]
> Observe le signe du coefficient de $x$. Parmi les trois droites, lesquelles ont le bon sens de variation ?

> [!INDICATION]
> Vérifie l’ordonnée à l’origine en calculant $f(0)$.

#### Solution

**Réponse B.** La droite est décroissante et coupe l’axe des ordonnées en $3$.

> [!METHODE]
> Une représentation affine se vérifie avec deux points. Ici, le calcul de $f(0)$ donne le point d’ordonnée à l’origine et le calcul de $f(1)$ donne le point d’abscisse $1$ et d’ordonnée $1$.

### Q2

*Question 2.*

> [!INDICATION]
> Pars de $1$ sur l’axe horizontal, rejoins la courbe verticalement et lis la graduation sur l’axe vertical.

#### Solution

**Réponse A.** Le point $C$ du graphique, d’abscisse $1$, a pour ordonnée $2$. L’image de $1$ est donc **2**.

> [!PIEGE]
> Dans « l’image de 1 », le nombre 1 est lu sur l’axe des abscisses. Chercher les points d’ordonnée 1 répondrait à une question sur les antécédents.

### Q3

*Question 3.*

> [!INDICATION]
> Repère la cellule qui contient la valeur du haut dans la colonne B. La référence doit pouvoir se déplacer d’une colonne quand la formule est étirée.

#### Solution

**Réponse C.** La formule à saisir est **`=-B1+1`**.

> [!METHODE]
> B2 utilise la valeur de B1, juste au-dessus. En recopiant vers la droite, C2 utilise C1, D2 utilise D1, et la même règle s’applique dans toutes les colonnes. C’est le principe d’une référence relative.

### Q4

*Question 4.*

> [!INDICATION]
> Dans un carré de différence, repère les deux carrés et le double produit. Applique l’identité avec $a=3x$ et $b=7$.

#### Solution

**Réponse B.**

$$
\boxed{(3x-7)^2=9x^2-42x+49}
$$

> [!PIEGE]
> Le signe « moins » appartient au double produit. Le carré de $7$ est positif. Tu peux retrouver les trois termes en distribuant le produit $(3x-7)(3x-7)$.

## Exercice 2 — Support de panneaux photovoltaïques (22 points)

Le plan détaillé sert à isoler le triangle rectangle $HPS$. **Rappels de cours.** Le carré de l’hypoténuse vaut la somme des carrés des deux autres côtés. La tangente d’un angle aigu est le quotient du côté opposé par le côté adjacent. Deux droites parallèles dans une configuration de Thalès donnent des rapports de longueurs égaux.

### Q5

*Question 1.a.*

> [!INDICATION]
> Quel côté se trouve en face de l’angle droit du triangle $HPS$ ?

> [!INDICATION]
> Écris l’égalité de Pythagore, puis isole la longueur cherchée. Exprime l’arrondi au millimètre dans l’unité de l’énoncé.

#### Solution

Le triangle $HPS$ est rectangle en $P$. D’après le théorème de Pythagore,

$$
HS^2=PH^2+PS^2
$$

$$
HS=\sqrt{90^2+140^2}\ \mathrm{cm}
$$

La longueur obtenue est d’environ $166{,}433\ \mathrm{cm}$. **Au millimètre près, $HS$ mesure $166{,}4\ \mathrm{cm}$.**

> [!METHODE]
> Avec des données en centimètres, la racine carrée redonne une longueur en centimètres. Un millimètre correspond à un dixième de centimètre, ce qui explique le seul chiffre après la virgule.

### Q6

*Question 1.b.*

> [!INDICATION]
> Applique le pourcentage à la longueur du panneau. Avant de comparer, exprime la longueur obtenue et $HS$ dans la même unité.

#### Solution

La longueur minimale conseillée est

$$
\frac{95}{100}\times 1\,700\ \mathrm{mm}=1\,615\ \mathrm{mm}
$$

$HS$ mesure environ $1\,664\ \mathrm{mm}$, ce qui dépasse $1\,615\ \mathrm{mm}$. **Le support est conforme au conseil du fabricant.**

### Q7

*Question 2.*

> [!INDICATION]
> Place-toi au sommet $S$ et nomme les côtés opposé et adjacent à $\widehat{HSP}$.

> [!INDICATION]
> Utilise le rapport trigonométrique qui fait intervenir ces deux côtés, puis règle la calculatrice en degrés.

#### Solution

Dans le triangle $HPS$ rectangle en $P$, les côtés opposé et adjacent à $\widehat{HSP}$ sont respectivement $[PH]$ et $[PS]$. On a donc

$$
\tan(\widehat{HSP})=\frac{PH}{PS}
$$

À la calculatrice, en mode degrés, l’angle mesure environ **$32{,}7^\circ$**. Il est compris entre $30^\circ$ et $35^\circ$. **L’inclinaison convient au fonctionnement optimal.**

### Q8

*Question 3.*

> [!INDICATION]
> Compare les directions du montant $[PH]$ et du renfort $[UT]$ par rapport au sol $[PS]$.

> [!INDICATION]
> Dans les triangles de sommet $S$, associe les hauteurs entre elles et les distances horizontales entre elles. Écris le rapport qui contient $ST$.

#### Solution

Les points $U$ et $T$ appartiennent respectivement à $[SH]$ et $[SP]$. Les droites $(UT)$ et $(PH)$ sont toutes deux perpendiculaires à $(PS)$, donc parallèles. D’après le théorème de Thalès dans le triangle $SPH$,

$$
\frac{ST}{SP}=\frac{UT}{PH}
$$

$$
ST=\frac{50\times 140}{90}\ \mathrm{cm}
$$

**Au millimètre près, $ST$ mesure $77{,}8\ \mathrm{cm}$.**

### Q9

*Question 4.*

> [!INDICATION]
> Additionne les longueurs de tous les morceaux du support. Que fourniraient cinq tubes de stock ?

> [!INDICATION]
> Pour montrer qu’un budget permet de fabriquer le support, organise la découpe. Vérifie notamment si toutes les pièces d’une même équerre tiennent dans un seul tube.

#### Solution

Une équerre nécessite les trois côtés du triangle et une barre de renfort.

$$
L_{\text{équerre}}=PH+PS+HS+UT
$$

Les valeurs numériques sont exprimées en mètres dans les deux calculs suivants.

$$
L_{\text{équerre}}=0{,}90+1{,}40+\frac{\sqrt{27\,700}}{100}+0{,}50
$$

Elle vaut environ $4{,}464\ \mathrm{m}$. Avec les trois barres latérales, la longueur totale de tube nécessaire est

$$
L_{\text{total}}=3L_{\text{équerre}}+3\times 4
$$

Il faut donc environ $25{,}39\ \mathrm{m}$, alors que cinq tubes ne fournissent que $22{,}5\ \mathrm{m}$. Il en faut au moins six. Six suffisent en découpant chaque équerre dans un tube et chaque barre latérale de $4\ \mathrm{m}$ dans un autre tube.

$$
\boxed{6\times 37\ \text{€}=222\ \text{€}}
$$

> [!METHODE]
> Il y a deux vérifications. La longueur totale élimine les budgets trop faibles. La découpe dans les tubes de 4,5 m prouve que le budget annoncé suffit, en tenant compte de la longueur de chaque morceau.

## Exercice 3 — Probabilités de gain (18 points)

En situation d’équiprobabilité, on divise le nombre d’issues favorables par le nombre d’issues possibles. Pour un jeu en deux étapes, on peut représenter les couples d’issues avec un tableau à double entrée ou un arbre.

### Q10

*Partie A, question 1.*

> [!INDICATION]
> Compte les boules portant la lettre gagnante et rapporte ce nombre à l’effectif du sac.

#### Solution

Les cinq boules ont la même probabilité d’être tirées et deux portent la lettre G. La probabilité de gagner au jeu 1 est donc **$\dfrac{2}{5}$**.

> [!PIEGE]
> Compte les boules comme issues du tirage. La lettre N apparaît une fois, les lettres G et P deux fois chacune.

### Q11

*Partie A, question 2.*

> [!INDICATION]
> Parmi les numéros de la roue, cherche ceux qui ont exactement deux diviseurs positifs.

#### Solution

Les six secteurs sont équiprobables. Les numéros premiers sont $2$, $3$ et $5$, soit trois secteurs favorables.

$$
P(\text{gain au jeu 2})=\frac{3}{6}
$$

La probabilité de gagner au jeu 2 est **$\dfrac12$**.

> [!PIEGE]
> Le nombre 1 a un seul diviseur positif. Un nombre premier en a exactement deux.

### Q12

*Partie A, question 3.a.*

> [!INDICATION]
> Mets les deux probabilités au même dénominateur avant de comparer leurs numérateurs.

#### Solution

Les probabilités du jeu 1 et du jeu 2 valent respectivement $\frac{4}{10}$ et $\frac{5}{10}$. On a donc

$$
\frac25<\frac12
$$

**Le jeu 1 présente la plus faible probabilité de gagner.**

### Q13

*Partie A, question 3.b.*

> [!INDICATION]
> Essaie de garder le même nombre de boules G. Sur quelle partie de la fraction peux-tu alors agir ?

> [!INDICATION]
> Écris un quart avec un numérateur égal au nombre de boules G. Compare le dénominateur obtenu à l’effectif initial.

#### Solution

On peut ajouter **une boule N et deux boules P**. Le sac contiendra alors huit boules, dont deux boules G. La probabilité de gagner sera bien $\dfrac28$, soit **$\dfrac14$**.

> [!METHODE]
> Pour garder deux boules gagnantes, cherche un dénominateur quatre fois plus grand que le numérateur. La différence entre cet effectif total et l’effectif initial indique combien de boules ajouter.

### Q14

*Partie B, question unique.*

> [!INDICATION]
> Imagine un tableau avec une ligne par boule du sac décrit au début et une colonne par secteur de roue.

> [!INDICATION]
> Repère les cases où la lettre convient et où le numéro convient aussi. Compte ces cases et le nombre total de cases.

#### Solution

On reprend le sac du jeu 1 décrit au début de l’exercice, avec cinq boules. Chaque boule a la même chance d’être tirée et, quelle que soit la boule tirée, les six secteurs de la roue restent équiprobables. Les $5\times 6$ couples sont donc équiprobables. Pour gagner, il faut l’une des deux boules G et l’un des trois secteurs portant un nombre premier, soit $2\times 3$ couples favorables.

$$
P(\text{gain})=\frac{2\times 3}{5\times 6}
$$

$$
\boxed{P(\text{gain})=\frac15}
$$

> [!METHODE]
> On peut aussi multiplier la probabilité de tirer une boule G par la probabilité d’obtenir un nombre premier à la roue. Le secteur obtenu ne dépend pas de la lettre tirée.

## Exercice 4 — Programme de calcul (22 points)

Un programme de calcul donne une sortie pour chaque nombre de départ. Pour écrire une expression littérale, on remplace le nombre de départ par une lettre et on conserve l’ordre des opérations. Si le résultat est donné sous forme d’un produit, chercher ses zéros revient à chercher quand chaque facteur s’annule.

### Q15

*Question 1.a.*

> [!INDICATION]
> Remplace le nombre de départ par $4$ et applique les opérations une à une. Repère quel nombre doit être ajouté après la multiplication par deux.

#### Solution

On applique au nombre $4$ les opérations du programme dans l’ordre.

$$
\boxed{2\times 4^2+4-66=-30}
$$

Le carré de $4$ vaut $16$ et son double vaut $32$. Après ajout du nombre de départ, on obtient $36$, auquel on retire $66$.

### Q16

*Question 1.b.*

> [!INDICATION]
> Écris le nombre négatif entre parenthèses avant de le mettre au carré. Utilise ensuite sa valeur signée à l’étape de l’addition.

#### Solution

Le carré de $-3$ vaut $9$. On obtient

$$
\boxed{2\times(-3)^2+(-3)-66=-51}
$$

### Q17

*Question 2.a.*

> [!INDICATION]
> Le premier bloc contient une multiplication par le nombre choisi. Cherche le facteur qui produit le carré attendu.

> [!INDICATION]
> Dans le bloc suivant, « Résultat » contient déjà le carré. Quel coefficient doit maintenant le multiplier ?

#### Solution

- **A** contient la variable **« nombre choisi »**.
- **B** contient le nombre **2**.

Le premier bloc forme le produit du nombre choisi par lui-même. Le deuxième double la valeur stockée dans « Résultat ». Les deux dernières lignes y ajoutent le nombre de départ, puis retirent 66.

### Q18

*Question 2.b.*

> [!INDICATION]
> Regarde quelle variable apparaît dans le bloc « dire ». Repère la condition qui déclenche cet affichage.

> [!INDICATION]
> Applique le programme au nombre affiché pour vérifier l’interprétation.

#### Solution

Le script affiche la variable « nombre choisi » lorsque « Résultat » vaut $0$. **$5{,}5$ est un nombre de départ qui donne un résultat nul.**

$$
2\times(5{,}5)^2+5{,}5-66=0
$$

Scratch commence à 0 et augmente le nombre de départ de 0,5 à la fin de chaque répétition. Les vingt valeurs testées vont donc de 0 à 9,5. Le test d’égalité à 0 est placé avant l’affichage.

### Q19

*Question 3.a.*

> [!INDICATION]
> Traduis chaque consigne en opération sur $x$. Garde le nombre de départ à portée de vue pour l’étape « ajouter le nombre de départ ».

#### Solution

Le carré de $x$ est $x^2$. On le multiplie par deux, on ajoute $x$, puis on soustrait $66$. La notation $R(x)$ désigne le résultat.

$$
\boxed{R(x)=2x^2+x-66}
$$

### Q20

*Question 3.b.*

> [!INDICATION]
> Utilise la forme factorisée fournie. Quelles équations du premier degré donnent les valeurs qui annulent le produit ?

#### Solution

Il s’agit de résoudre

$$
(2x-11)(x+6)=0
$$

Un produit est nul si et seulement si l’un au moins de ses facteurs est nul. L’équation $2x-11=0$ donne $x=\frac{11}{2}$, soit $5{,}5$. L’équation $x+6=0$ donne $x=-6$.

**Les nombres de départ qui donnent $0$ sont $5{,}5$ et $-6$.**

> [!METHODE]
> La résolution algébrique trouve les deux valeurs exactes. La recherche de Lucie parcourt seulement des valeurs à partir de 0, ce qui explique pourquoi elle affiche $5{,}5$ alors que $-6$ donne aussi un résultat nul.

## Exercice 5 — Piste de karting (22 points)

**Rappels de cours.** Un cercle de rayon $r$ a une circonférence de $2\pi r$. Un demi-cercle et un quart de cercle en représentent respectivement la moitié et le quart. La vitesse moyenne est le quotient de la distance par la durée. Les instants de retour régulier sur la ligne de départ sont des multiples de la durée d’un tour.

### Q21

*Question 1.*

> [!INDICATION]
> Fais le tour de la piste en suivant le trait plein. Dans un relevé, note chaque segment droit, demi-cercle et quart de cercle.

> [!INDICATION]
> Les marques identiques signalent des longueurs égales. Pour les courbes, repère les rayons en pointillés, puis regroupe les arcs de même rayon.

#### Solution

La piste compte six segments droits. Le codage donne $120\ \mathrm{m}$ pour $[BC]$, $90\ \mathrm{m}$ chacun pour $[DE]$ et $[HI]$, et $60\ \mathrm{m}$ chacun pour $[FG]$, $[JK]$ et $[LA]$. Les longueurs sont exprimées en mètres dans les calculs suivants.

$$
L_{\text{segments}}=120+2\times 90+3\times 60
$$

$$
L_{\text{segments}}=480
$$

Les demi-cercles de diamètres $[CD]$ et $[IJ]$ ont chacun pour rayon $60\ \mathrm{m}$. Leur longueur cumulée est celle d’un cercle de rayon $60\ \mathrm{m}$. Les quatre quarts de cercle $AB$, $EF$, $GH$ et $KL$ ont chacun pour rayon $30\ \mathrm{m}$. Leur longueur cumulée est celle d’un cercle de rayon $30\ \mathrm{m}$.

$$
L_{\text{arcs}}=2\pi\times 60+2\pi\times 30
$$

$$
L_{\text{arcs}}=180\pi
$$

$$
L_{\text{piste}}=480+180\pi
$$

La longueur obtenue est d’environ $1\,045{,}487\ \mathrm{m}$. **Au mètre près, la piste mesure $1\,045\ \mathrm{m}$.**

> [!PIEGE]
> Les pointillés du schéma permettent de lire les rayons et les diamètres. Le tour de piste suit les seuls traits pleins, donc on ajoute les longueurs des arcs correspondants.

### Q22

*Question 2.*

> [!INDICATION]
> Divise la longueur d’un tour par la durée du tour du professionnel. Choisis les unités avant de calculer.

#### Solution

La vitesse moyenne est la distance parcourue divisée par la durée. Le professionnel fait un tour en $60\ \mathrm{s}$.

$$
v_{\text{pro}}=\frac{480+180\pi}{60}\ \mathrm{m/s}
$$

$$
\boxed{v_{\text{pro}}\approx 17{,}42\ \mathrm{m/s}}
$$

### Q23

*Question 3.*

> [!INDICATION]
> Calcule la distance moyenne parcourue par l’amateur en une seconde.

> [!INDICATION]
> Pour exprimer cette vitesse en kilomètres par heure, convertis les mètres en kilomètres et passe d’une seconde à une heure.

#### Solution

L’amateur fait un tour en $72\ \mathrm{s}$. On multiplie sa vitesse exprimée en mètres par seconde par $3{,}6$ pour l’exprimer en kilomètres par heure.

$$
v_{\text{amateur}}=3{,}6\times\frac{480+180\pi}{72}\ \mathrm{km/h}
$$

$$
v_{\text{amateur}}\approx 52{,}27\ \mathrm{km/h}
$$

Sa vitesse moyenne est inférieure à $60\ \mathrm{km/h}$. **Il respecte la règle de sécurité.**

On obtient le facteur $3{,}6$ en multipliant par $3\,600$ secondes par heure et en divisant par $1\,000$ mètres par kilomètre. Avec la longueur arrondie de $1\,045\ \mathrm{m}$, on trouve $52{,}25\ \mathrm{km/h}$, ce qui conduit à la même conclusion.

### Q24

*Question 4.a.*

> [!INDICATION]
> Divise chaque nombre par des nombres premiers en commençant par $2$. Répète tant que le quotient est divisible.

#### Solution

Les décompositions en produit de facteurs premiers sont

$$
\boxed{60=2^2\times 3\times 5}
$$

$$
\boxed{72=2^3\times 3^2}
$$

Pour 60, deux divisions successives par 2 donnent 15. Pour 72, trois divisions successives par 2 donnent 9. On termine en décomposant 15 et 9.

### Q25

*Question 4.b.*

> [!INDICATION]
> Écris comment reconnaître un instant où chaque pilote franchit la ligne de départ. Cherche le premier instant commun après le départ.

> [!INDICATION]
> À partir des deux décompositions, forme le plus petit produit de facteurs premiers divisible par les deux durées.

#### Solution

Les deux pilotes se retrouvent sur la ligne de départ quand il s’est écoulé un multiple de $60$ et de $72$ secondes. Le premier retour commun correspond au plus petit multiple commun strictement positif. Il faut prendre la plus grande puissance de chaque facteur premier présent dans les deux décompositions prises ensemble.

$$
\operatorname{PPCM}(60;72)=2^3\times 3^2\times 5
$$

$$
\operatorname{PPCM}(60;72)=360
$$

**Ils se retrouvent sur la ligne de départ après $360\ \mathrm{s}$, soit 6 minutes.**

> [!METHODE]
> Dans tout multiple de $72$, les facteurs $2^3$ et $3^2$ doivent être présents. Ils couvrent déjà les besoins en $2$ et en $3$ de la décomposition de $60$. Le facteur $5$ complète le produit.

### Q26

*Question 4.c.*

> [!INDICATION]
> Pour chacun, rapporte le temps écoulé à la durée d’un tour. Le quotient compte les tours complets.

#### Solution

Le professionnel boucle un tour toutes les $60\ \mathrm{s}$.

$$
360\div 60=6
$$

L’amateur boucle un tour toutes les $72\ \mathrm{s}$.

$$
360\div 72=5
$$

**Le professionnel a effectué 6 tours et l’amateur 5 tours.**

## Bilan

- **Fonctions et calcul littéral.** Lire une image en partant de l’abscisse. Identifier la pente et l’ordonnée à l’origine d’une droite. Développer le carré d’une différence avec le double produit.
- **Géométrie et longueurs.** Choisir Pythagore pour trouver l’hypoténuse, la tangente pour déduire un angle de deux côtés, Thalès pour trouver une longueur grâce au parallélisme. Pour une piste, relier chaque arc à la fraction de cercle correspondante et calculer avec le rayon.
- **Probabilités.** En cas d’équiprobabilité, compter les issues élémentaires. Pour deux expériences successives, représenter les couples et compter ceux qui satisfont les deux conditions de gain.
- **Algorithmes et équations.** Suivre séparément la valeur d’entrée et le résultat. Une liste finie d’essais explore un ensemble de valeurs, et l’équation produit nul donne toutes les solutions.
- **Grandeurs et divisibilité.** Convertir les unités avant une comparaison de vitesses. Pour deux événements qui reviennent à intervalles réguliers, chercher le plus petit multiple commun des durées.
