# DNB Générale — Mathématiques — Métropole 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/085d12e06261b6ddef7d49b0fea72ea3f6e0ba63#diff-030d58ab1d52f96491d7f9b416a4f2dd71d15ae37c79c60c62330e8d887d1ec7) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2026 — sujet de Métropole (code 26GENMATME1, durée 2 h 00, coefficient 2, 6 pages). Le sujet comporte deux parties :

- **Partie 1 — Automatismes** (6 points, 20 minutes, calculatrice interdite) : 9 questions sans justification demandée. Thèmes : écriture fractionnaire d'un décimal, calcul avec des décimaux relatifs, tableau de proportionnalité, probabilité d'un événement simple, équation du premier degré, écriture scientifique, lecture d'un diagramme circulaire, périmètre d'une figure, cosinus dans un triangle rectangle ;
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée, toutes les réponses justifiées) : quatre exercices — exercice 1 (3 points, statistiques : lecture de tableau, pourcentage, médiane, taux d'augmentation sur les médailles des Jeux Paralympiques de Paris 2024) ; exercice 2 (4 points, géométrie : réciproque de Pythagore, théorème de Thalès, angles alternes-internes, triangles semblables, aire d'un quadrilatère) ; exercice 3 (3 points, deux parties indépendantes : lecture graphique sur la courbe du volume d'une boule, puis calcul de volume, nombre maximal de boules et masse) ; exercice 4 (2 points, arithmétique : diviseurs, décomposition en facteurs premiers, PGCD et sachets de bonbons). Les 2 points restants évaluent la clarté et la précision des raisonnements ainsi que la rédaction.

**Difficulté et gestion du temps** : la partie 1 offre environ 2 minutes par question — il faut enchaîner sans s'arrêter, les questions 1 à 6 sont des calculs immédiats qui rapportent des points sûrs. En partie 2, commencer par l'exercice 1 (statistiques, mécanique) et l'exercice 4 (arithmétique, rapide), garder l'exercice 2 (géométrie, 5 questions enchaînées) pour le milieu de l'épreuve, et finir par l'exercice 3 (calculs de volumes avec la calculatrice). **Questions abordables à ne pas laisser passer** : Q1–Q6 de la partie 1, l'exercice 1 en entier, Q1–Q3 de l'exercice 2, Q1–Q2 de la partie B de l'exercice 3, l'exercice 4 en entier.

## Partie 1 — Automatismes (6 points)

**Rappel de cours** : un nombre décimal s'écrit toujours comme une fraction dont le dénominateur est une puissance de 10. On peut ensuite simplifier cette fraction. Deux nombres opposés ont pour somme zéro. Pour deux nombres de signes contraires et de distances à zéro différentes, on soustrait la plus petite distance de la plus grande et on garde le signe du nombre le plus éloigné de zéro. Dans un tableau de proportionnalité, les produits en croix de deux colonnes sont égaux.

Quand toutes les issues sont équiprobables, la probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$. L'écriture scientifique d'un nombre strictement positif est $a \times 10^n$ avec $1 \le a < 10$ et $n$ entier.

Le périmètre d'une figure est une longueur (unité mm), à ne pas confondre avec l'aire (mm²). Enfin, dans un triangle rectangle, $\cos(\text{angle aigu}) = \frac{\text{adjacent}}{\text{hypoténuse}} < 1$.

### Q1
> [!INDICATION]
> Un décimal s'écrit comme une fraction dont le dénominateur est une puissance de 10 : compter les chiffres après la virgule.

> [!INDICATION]
> Simplifier la fraction obtenue par le plus grand diviseur commun.

#### Solution

$$\begin{aligned}
0{,}75 &= \frac{75}{100}\\
&= \boxed{\frac{3}{4}}
\end{aligned}$$

### Q2
> [!INDICATION]
> Comparer les distances à zéro de $-4{,}7$ et de $3{,}5$. Quel nombre donne son signe à la somme ?

#### Solution

$$\begin{aligned}
-4{,}7 + 3{,}5 &= -(4{,}7 - 3{,}5)\\
&= \boxed{-1{,}2}
\end{aligned}$$

### Q3
> [!INDICATION]
> Dans un tableau de proportionnalité, les produits en croix de deux colonnes sont égaux. Ici, $6 \times a = 12 \times 18$.

> [!INDICATION]
> On peut aussi calculer le coefficient multiplicateur de la première colonne vers la seconde, puis l'appliquer à l'autre ligne.

#### Solution

Le coefficient est $k = \frac{18}{6}$, soit 3. Ainsi :

$$a = 12 \times 3$$

$$\boxed{a = 36}$$

### Q4
> [!INDICATION]
> Probabilité = $\frac{\text{effectif favorable}}{\text{effectif total}}$ : compter d'abord toutes les boules du sac, puis les boules bleues.

> [!INDICATION]
> Simplifier la fraction obtenue, puis chercher parmi les propositions celle qui lui est égale.

#### Solution

Le sac contient $10 + 4 + 6$ boules, soit 20 boules au total, toutes équiprobables. La probabilité d'obtenir une boule bleue est :

$$\frac{4}{20} = \frac{1}{5}$$

$$\boxed{\text{Réponse B}}$$

> [!PIEGE]
> Seules les boules rouges et vertes sont comptées dans le total de 16. Écrire $\frac{4}{16}$, soit $\frac{1}{4}$, revient à oublier les boules bleues dans le total. Le dénominateur doit compter les 20 boules.

### Q5
> [!INDICATION]
> Isoler $x$ : soustraire 16 des deux côtés de l'équation, puis diviser les deux côtés par 10.

> [!INDICATION]
> Vérifier la solution trouvée en la remplaçant dans le membre de gauche.

#### Solution

$$\begin{aligned}
10x + 16 &= -64\\
10x &= -64 - 16\\
10x &= -80\\
x &= \boxed{-8}
\end{aligned}$$

Vérification : $10 \times (-8) + 16 = -64$. **Réponse C.**

> [!PIEGE]
> Si l'on commence par diviser par 10, il faut diviser tous les termes de l'équation, y compris 16. On obtient alors $x + 1{,}6 = -6{,}4$.

### Q6
> [!INDICATION]
> L'écriture scientifique est $a \times 10^n$ avec $1 \le a < 10$ : déplacer la virgule de 0,00458 pour obtenir un nombre entre 1 et 10, et compter les déplacements.

#### Solution

$$0{,}00458 = 4{,}58 \times 10^{-3}$$

**Réponse C.**

> [!PIEGE]
> $458 \times 10^{-3}$ et $458 \times 10^{-5}$ ne sont pas des écritures scientifiques : le coefficient doit être entre 1 et 10.

### Q7
> [!INDICATION]
> Dans un diagramme circulaire, le disque entier représente l'effectif total et correspond à un angle de $360^\circ$.

> [!INDICATION]
> Repérer le petit carré au centre du secteur B. Quelle fraction d'un tour représente l'angle ainsi marqué ? Appliquer cette fraction aux 24 élèves.

#### Solution

Le petit carré indique que l'angle au centre du secteur B mesure $90^\circ$. Ce secteur représente donc un quart du disque.

$$\begin{aligned}
24 \times \frac{90^\circ}{360^\circ} &= 24 \div 4\\
&= \boxed{6 \text{ élèves}}
\end{aligned}$$

### Q8
> [!INDICATION]
> Le périmètre est une longueur : son unité est le mm, pas le mm² (qui est l'unité d'une aire). Quelles propositions reste-t-il ?

> [!INDICATION]
> Additionner les longueurs de tous les côtés de la figure pour obtenir le périmètre.

#### Solution

Le périmètre est une longueur : son unité est le millimètre (mm), ce qui exclut les réponses B et D. Le rectangle mesure 10 mm sur 5 mm. On additionne les longueurs de ses quatre côtés.

$$\begin{aligned}
\mathcal{P} &= 2 \times (10 + 5)\\
&= \boxed{30 \text{ mm}}
\end{aligned}$$

**Réponse A.**

### Q9
> [!INDICATION]
> Dans un triangle rectangle, $\cos(\widehat{EDF}) = \frac{\text{côté adjacent à } \widehat{EDF}}{\text{hypoténuse}}$.

> [!INDICATION]
> Le cosinus d'un angle aigu est strictement inférieur à 1. Quelles propositions sont impossibles ? Quelles longueurs faut-il ensuite lire sur la figure ?

#### Solution

Le triangle DEF est rectangle en E. Pour l'angle $\widehat{EDF}$, le côté adjacent est [DE] et l'hypoténuse est [DF].

$$\begin{aligned}
\cos(\widehat{EDF}) &= \frac{DE}{DF}\\
&= \frac{6}{10}\\
&= \boxed{\frac{3}{5}}
\end{aligned}$$

**Réponse B.**

## Partie 2 — Exercice 1 (3 points) : médailles des Jeux Paralympiques de Paris 2024

**Rappel de cours** : pour trouver le total d'un pays, on additionne ses médailles d'or, d'argent et de bronze. Un pourcentage se calcule par $\frac{\text{partie}}{\text{total}} \times 100$. Pour « plus de 20 % », on peut comparer la partie à $20\%$ du total ou calculer le pourcentage de la partie.

La médiane d'une série de $n$ valeurs triées par ordre croissant est la valeur de rang $\frac{n+1}{2}$ quand $n$ est impair. Le taux d'augmentation en pourcentage entre une valeur initiale $v_i$ et une valeur finale $v_f$ vaut $\frac{v_f - v_i}{v_i} \times 100$.

### Q1
> [!INDICATION]
> Lire directement la valeur à l'intersection de la ligne du pays et de la colonne « Or ».

#### Solution

On lit le nombre de médailles à l'intersection de la ligne « Pays-Bas » et de la colonne « Or ».

$$\boxed{27 \text{ médailles d'or}}$$

### Q2
> [!INDICATION]
> Le total de l'Australie (63) est la somme de ses médailles d'or, d'argent (17) et de bronze (28) : isoler l'or.

#### Solution

$$\begin{aligned}
63 - 17 - 28 &= 63 - 45\\
&= \boxed{18}
\end{aligned}$$

**L'Australie a obtenu 18 médailles d'or.**

### Q3
> [!INDICATION]
> Traduire « plus de 20 % des médailles » : comparer les 31 médailles de bronze de la Grande-Bretagne à 20 % de son total (124).

> [!INDICATION]
> On peut aussi calculer directement le pourcentage de bronze : $\frac{31}{124} \times 100$.

#### Solution

$$\begin{aligned}
20\% \times 124 &= \frac{20}{100} \times 124\\
&= 24{,}8
\end{aligned}$$

Or $31 > 24{,}8$. De manière équivalente :

$$\begin{aligned}
\frac{31}{124} &= \frac{1}{4}\\
&= 25\%
\end{aligned}$$

et $25\% > 20\%$.

**L'affirmation est vraie : plus de 20 % des médailles de la Grande-Bretagne sont en bronze.**

### Q4a
> [!INDICATION]
> Trier les 9 valeurs de la colonne « Total » par ordre croissant, puis prendre la valeur du milieu.

> [!INDICATION]
> L'effectif est 9 (impair) : la médiane est la valeur de rang $\frac{9+1}{2} = 5$.

#### Solution

Valeurs triées par ordre croissant :

$$56 \ ; \ 63 \ ; \ 71 \ ; \ 75 \ ; \ 82 \ ; \ 89 \ ; \ 105 \ ; \ 124 \ ; \ 220$$

La médiane est la valeur de rang 5 :

$$\boxed{\text{médiane} = 82 \text{ médailles}}$$

> [!METHODE]
> Médiane d'une série d'effectif impair $n$ : trier, puis prendre la valeur de rang $\frac{n+1}{2}$. Pour un effectif pair, la médiane est la demi-somme des deux valeurs centrales.

### Q4b
> [!INDICATION]
> Dans la liste ordonnée, combien de pays se trouvent de chaque côté du pays qui a obtenu 82 médailles ?

#### Solution

Parmi les neuf pays du tableau, **quatre ont obtenu moins de 82 médailles, quatre en ont obtenu plus de 82 et l'Ukraine en a obtenu exactement 82**. Ainsi, au moins la moitié de ces pays ont obtenu 82 médailles ou moins, et au moins la moitié en ont obtenu 82 ou plus.

### Q5
> [!INDICATION]
> Taux d'augmentation en pourcentage = $\frac{\text{valeur finale} - \text{valeur initiale}}{\text{valeur initiale}} \times 100$.

> [!INDICATION]
> Ici : valeur initiale 20 (Tokyo 2021), valeur finale 26 (Paris 2024).

#### Solution

$$\begin{aligned}
\frac{26 - 20}{20} &= \frac{6}{20}\\
&= 0{,}30\\
&= \boxed{30\%}
\end{aligned}$$

**Le nombre de médailles d'argent du Brésil a augmenté de 30 % entre 2021 et 2024.**

> [!PIEGE]
> Ne pas diviser par la valeur finale (26) : le taux d'augmentation se rapporte toujours à la valeur de départ.

## Partie 2 — Exercice 2 (4 points) : géométrie

**Rappel de cours** : réciproque du théorème de Pythagore — si dans un triangle le carré du plus grand côté égale la somme des carrés des deux autres côtés, alors le triangle est rectangle. Théorème de Thalès — si (BD) et (CE) sont sécantes en A et que (BC) et (DE) sont parallèles, alors $\frac{AB}{AD} = \frac{AC}{AE} = \frac{BC}{DE}$.

Deux parallèles coupées par une sécante forment des angles alternes-internes égaux. Deux triangles ayant deux angles respectivement égaux sont semblables. L'aire d'un quadrilatère peut se calculer en le découpant en triangles.

### Q1
> [!INDICATION]
> Tester la réciproque de Pythagore : calculer séparément $AB^2 + AC^2$ et $BC^2$, puis comparer.

> [!INDICATION]
> Le plus grand côté du triangle ABC est BC (8 cm) : comparer son carré à la somme des carrés des deux autres côtés.

#### Solution

D'une part :

$$\begin{aligned}
AB^2 + AC^2 &= 6{,}4^2 + 4{,}8^2\\
&= 40{,}96 + 23{,}04\\
&= 64
\end{aligned}$$

D'autre part, $BC = 8$ cm, donc :

$$BC^2 = 64$$

On constate que $AB^2 + AC^2 = BC^2$ : d'après la réciproque du théorème de Pythagore, **le triangle ABC est rectangle en A**.

> [!METHODE]
> Réciproque de Pythagore : dans un triangle, si $c^2 = a^2 + b^2$ (c plus grand côté), alors le triangle est rectangle, l'angle droit étant en face de $c$. Ici, les longueurs 4,8 cm, 6,4 cm et 8 cm s'obtiennent en multipliant respectivement 3 cm, 4 cm et 5 cm par 1,6.

### Q2
> [!INDICATION]
> Les droites (BD) et (CE) sont sécantes en A et (BC) ∥ (DE) : appliquer le théorème de Thalès.

> [!INDICATION]
> Calculer d'abord le rapport $\frac{AB}{AD}$, puis diviser BC et AC par ce rapport pour obtenir respectivement DE et AE.

#### Solution

Les droites (BD) et (CE) sont sécantes en A et les droites (BC) et (DE) sont parallèles. D'après le théorème de Thalès, les rapports $\frac{AB}{AD}$, $\frac{AC}{AE}$ et $\frac{BC}{DE}$ sont égaux. Or :

$$\begin{aligned}
\frac{AB}{AD} &= \frac{6{,}4}{4{,}8}\\
&= \frac{4}{3}
\end{aligned}$$

Donc :

$$\begin{aligned}
DE &= BC \times \frac{AD}{AB}\\
&= 8 \times \frac{3}{4}\\
&= \boxed{6 \text{ cm}}
\end{aligned}$$

$$\begin{aligned}
AE &= AC \times \frac{AD}{AB}\\
&= 4{,}8 \times \frac{3}{4}\\
&= \boxed{3{,}6 \text{ cm}}
\end{aligned}$$

> [!PIEGE]
> Pour passer du grand triangle ABC au petit triangle ADE, on multiplie les longueurs par $\frac{AD}{AB}$, soit $\frac{3}{4}$. Le rapport $\frac{AB}{AD}$ sert à passer du petit triangle au grand.

### Q3
> [!INDICATION]
> Repérer les deux parallèles (BC) et (DE). De quel côté de la sécante (BD) se trouve chacun des deux angles ?

#### Solution

Les angles $\widehat{ABC}$ et $\widehat{ADE}$ sont situés entre les droites (BC) et (DE), de part et d'autre de la sécante (BD). Ce sont des **angles alternes-internes**. Comme (BC) et (DE) sont parallèles, ces angles ont la même mesure.

$$\boxed{\widehat{ABC} = \widehat{ADE}}$$

### Q4
> [!INDICATION]
> Pour montrer que deux triangles sont semblables, il suffit de trouver deux angles respectivement égaux.

> [!INDICATION]
> Penser aux angles opposés par le sommet en A, et réutiliser la question 3.

#### Solution

- Les angles $\widehat{BAC}$ et $\widehat{DAE}$ sont opposés par le sommet, donc égaux.
- D'après la question 3, $\widehat{ABC} = \widehat{ADE}$.

Les triangles ABC et ADE ont deux angles respectivement égaux : ils sont **semblables**.

### Q5
> [!INDICATION]
> Découper le quadrilatère BCDE selon ses diagonales [BD] et [CE], qui sont sécantes en A : quelles sont les quatre aires à calculer ?

> [!INDICATION]
> Chaque triangle du découpage est rectangle en A : pourquoi ? Son aire vaut alors $\frac{\text{produit des deux côtés de l'angle droit}}{2}$.

#### Solution

Les diagonales [BD] et [CE] du quadrilatère BCDE se coupent en A. D'après la question 1, les droites (AB) et (AC), donc (BD) et (CE), sont perpendiculaires. Les quatre triangles ABC, ACD, ADE et AEB sont ainsi rectangles en A. Leurs aires s'ajoutent.

$$\begin{aligned}
\mathcal{A}_{BCDE} &= \frac{6{,}4 \times 4{,}8}{2} + \frac{4{,}8 \times 4{,}8}{2} + \frac{4{,}8 \times 3{,}6}{2} + \frac{3{,}6 \times 6{,}4}{2}\\
&= 15{,}36 + 11{,}52 + 8{,}64 + 11{,}52\\
&= \boxed{47{,}04 \text{ cm}^2}
\end{aligned}$$

> [!METHODE]
> Aire d'un quadrilatère = somme des aires des triangles d'un découpage par une diagonale (ou les deux). Ici, les quatre triangles sont rectangles en A, ce qui rend le calcul immédiat.

## Partie 2 — Exercice 3 (3 points) : volume d'une boule

**Rappel de cours** : le volume d'une boule de rayon $R$ est $V = \frac{4}{3}\pi R^3$. Sur une courbe représentative, l'image d'un nombre se lit sur l'axe des ordonnées au point d'abscisse ce nombre ; un antécédent se lit sur l'axe des abscisses au point d'ordonnée donnée. La masse vaut masse volumique × volume : $m = \rho \times V$. Pour un nombre maximal d'objets fabriqués dans un volume total, on prend la partie entière du quotient $\frac{\text{volume total}}{\text{volume d'un objet}}$.

### Q1 (partie A)
> [!INDICATION]
> Repérer 3,6 sur l'axe des abscisses. Quelle est l'ordonnée du point de la courbe situé à la verticale de cette graduation ?

> [!INDICATION]
> La courbe est celle de la fonction $V(R) = \frac{4}{3}\pi R^3$ (formule rappelée en partie B) : on peut donc aussi calculer $V(3{,}6)$ pour contrôler la lecture graphique.

#### Solution

Sur l'axe des abscisses, chaque petit carreau vaut 0,2 cm. On part de 3,6, trois petits carreaux à droite de 3. On monte verticalement jusqu'à la courbe, puis on rejoint horizontalement l'axe des ordonnées. On lit un volume légèrement inférieur à 200 cm³, soit **environ 195 cm³**.

On peut contrôler cette lecture avec la formule de la partie B.

$$\begin{aligned}
V(3{,}6) &= \frac{4}{3} \times \pi \times 3{,}6^3\\
&= \frac{4}{3}\pi \times 46{,}656\\
&\approx 195{,}4 \text{ cm}^3
\end{aligned}$$

### Q2 (partie A)
> [!INDICATION]
> On cherche l'antécédent de 660 par la fonction volume : lire sur la courbe l'abscisse du point d'ordonnée 660.

> [!INDICATION]
> Compter les petits carreaux entre 600 et 700 sur l'axe des ordonnées pour situer 660. Suivre ensuite une horizontale jusqu'à la courbe.

#### Solution

Sur l'axe des ordonnées, chaque petit carreau vaut 20 cm³. On part de 660, trois petits carreaux au-dessus de 600. On va horizontalement jusqu'à la courbe, puis on descend verticalement sur l'axe des abscisses. On lit un rayon d'environ **5,4 cm**.

Pour vérifier cette lecture, on calcule le volume correspondant au rayon lu.

$$\begin{aligned}
V(5{,}4) &= \frac{4}{3} \times \pi \times 5{,}4^3\\
&\approx 659{,}6 \text{ cm}^3
\end{aligned}$$

Ce volume est bien proche de 660 cm³.

### Q1 (partie B)
> [!INDICATION]
> Appliquer la formule $V = \frac{4}{3}\pi R^3$ avec $R = 2{,}5$ cm, puis arrondir le résultat à l'unité.

#### Solution

$$\begin{aligned}
V &= \frac{4}{3} \times \pi \times 2{,}5^3\\
&= \frac{4}{3}\pi \times 15{,}625\\
&= \frac{62{,}5\pi}{3}\\
&\approx 65{,}45 \text{ cm}^3
\end{aligned}$$

$$\boxed{V \approx 65 \text{ cm}^3 \text{ (arrondi à l'unité)}}$$

### Q2 (partie B)
> [!INDICATION]
> Nombre maximal de boules = partie entière de $\frac{\text{volume de la bobine}}{\text{volume d'une boule}}$.

> [!INDICATION]
> Attention : on ne peut pas fabriquer une fraction de boule, on prend donc la partie entière, pas l'arrondi.

#### Solution

$$\frac{1\,000}{65{,}45} \approx 15{,}3$$

$$\boxed{15 \text{ boules}}$$

(Avec le volume arrondi à 65 cm³ : $\frac{1\,000}{65} \approx 15{,}4$, même conclusion : 15 boules.)

> [!PIEGE]
> $15{,}3$ ne donne pas 16 boules : on prend la partie entière (15), car la seizième boule n'est pas complète.

### Q3 (partie B)
> [!INDICATION]
> Masse d'une boule = masse volumique du plastique × volume de la boule : $m = \rho \times V$.

#### Solution

$$m = 0{,}9 \times \frac{62{,}5\pi}{3}$$

$$m \approx 0{,}9 \times 65{,}45$$

$$\boxed{m \approx 58{,}9 \text{ g}}$$

(soit environ 59 g ; avec le volume arrondi à 65 cm³, on trouve $0{,}9 \times 65 = 58{,}5$ g.)

## Partie 2 — Exercice 4 (2 points) : sachets de bonbons

**Rappel de cours** : un entier strictement positif $d$ divise un entier $n$ si le quotient $\frac{n}{d}$ est entier. Tout entier naturel supérieur ou égal à 2 se décompose en produit de facteurs premiers (divisions successives par 2, 3, 5, 7…). Le plus grand diviseur commun (PGCD) de deux entiers strictement positifs s'obtient en prenant chaque facteur premier commun avec le plus petit exposant.

Si l'on fabrique $n$ sachets identiques qui épuisent les stocks, alors $n$ divise chaque effectif, et le nombre maximal de sachets est le PGCD des effectifs ; chaque sachet contient alors $\frac{\text{effectif}}{n}$ bonbons de chaque sorte.

### Q1
> [!INDICATION]
> 16 sachets sont possibles si et seulement si 16 divise à la fois 112 et 140 : faire les deux divisions.

#### Solution

On a $112 = 16 \times 7$ mais $\frac{140}{16} = 8{,}75$ n'est pas entier.

**On ne peut pas constituer 16 sachets.**

> [!PIEGE]
> Il ne suffit pas que 16 divise 112 : il faut qu'il divise aussi 140, sinon les bonbons au caramel ne tombent pas juste.

### Q2
> [!INDICATION]
> Diviser 140 par son plus petit diviseur premier, puis recommencer avec chaque quotient tant qu'il est supérieur à 1.

#### Solution

$$\begin{aligned}
140 &= 2 \times 70\\
&= 2 \times 2 \times 35\\
&= 2^2 \times 5 \times 7
\end{aligned}$$

$$\boxed{140 = 2^2 \times 5 \times 7}$$

### Q3
> [!INDICATION]
> Le nombre maximal de sachets est le PGCD de 112 et 140 : utiliser les décompositions en facteurs premiers (facteurs communs, plus petit exposant).

> [!INDICATION]
> La composition d'un sachet s'obtient en divisant chaque effectif (112 et 140) par ce PGCD.

#### Solution

Pour utiliser tous les bonbons et répartir chaque sorte à parts égales, le nombre de sachets doit diviser à la fois 112 et 140. On cherche donc le plus grand diviseur commun (PGCD) de ces deux nombres.

$$112 = 2^4 \times 7$$

$$140 = 2^2 \times 5 \times 7$$

Le facteur 5 est absent de la décomposition de 112. D'après celle de 140, un diviseur commun peut donc contenir au plus deux facteurs 2 et un facteur 7. On peut les garder tous les trois puisqu'ils figurent aussi dans la décomposition de 112.

$$\text{PGCD}(112, 140) = 2^2 \times 7$$

$$\boxed{\text{PGCD}(112, 140) = 28}$$

Il y a donc **28 sachets** au maximum. Chaque sachet contient :

$$\frac{112}{28} = \boxed{4 \text{ bonbons à la fraise}}$$

$$\frac{140}{28} = \boxed{5 \text{ bonbons au caramel}}$$

**Chaque sachet contient 4 bonbons à la fraise et 5 bonbons au caramel.**

> [!METHODE]
> Pour répartir deux stocks en sachets identiques et épuiser les deux stocks, le nombre de sachets divise les deux effectifs : le maximum est le PGCD, et la composition d'un sachet est le quotient de chaque effectif par ce PGCD.

## Bilan

**Méthodes à retenir** :

- **Automatismes** : décimal → fraction puis simplification (Q1) ; somme de relatifs de signes contraires (Q2) ; produit en croix dans un tableau de proportionnalité (Q3) ; probabilité en situation d’équiprobabilité = nombre de cas favorables / nombre de cas possibles (Q4) ; équation du premier degré, isoler $x$ (Q5) ; écriture scientifique $a \times 10^n$ avec $1 \le a < 10$ (Q6) ; diagramme circulaire : effectif = total $\times \frac{\text{angle}}{360^\circ}$ (Q7) ; périmètre = somme des côtés, en mm et non mm² (Q8) ; cosinus d'un angle aigu = adjacent/hypoténuse $< 1$ (Q9).
- **Statistiques (exercice 1)** : total des médailles d'or, d'argent et de bronze (Q2), pourcentage $\frac{\text{partie}}{\text{total}} \times 100$ (Q3), médiane = valeur centrale d'une série triée, de rang $\frac{n+1}{2}$ pour $n$ impair (Q4a) et son interprétation (Q4b), taux d'augmentation en pourcentage $\frac{v_f - v_i}{v_i} \times 100$ (Q5).
- **Géométrie (exercice 2)** : réciproque de Pythagore pour montrer qu'un triangle est rectangle (Q1), théorème de Thalès pour les longueurs (Q2), angles alternes-internes de deux parallèles et d'une sécante (Q3), deux angles égaux suffisent pour la similitude (Q4), aire d'un quadrilatère par découpage en triangles (Q5).
- **Volumes (exercice 3)** : lecture graphique image/antécédent sur une courbe (partie A), formule $V = \frac{4}{3}\pi R^3$ (partie B), partie entière d'un quotient pour un nombre maximal d'objets, $m = \rho V$ pour une masse.
- **Arithmétique (exercice 4)** : critère de divisibilité, décomposition en facteurs premiers, PGCD des effectifs pour le nombre maximal de sachets identiques.

**Pré-requis à revoir** : fractions et décimaux, proportionnalité, probabilités, équations du premier degré, écritures scientifiques, statistiques (médiane, pourcentages), théorèmes de Pythagore et de Thalès, triangles semblables, aires, volume de la boule, masse volumique, diviseurs et PGCD.

**Questions classiques transposables** : Q3 (proportionnalité), Q4 (probabilité), Q6 (écriture scientifique), Q4a de l'exercice 1 (médiane), Q5 de l'exercice 1 (taux d'augmentation), l'exercice 2 en entier (configuration de Thalès avec triangles semblables), Q2 de la partie B de l'exercice 3 (partie entière d'un quotient), l'exercice 4 (PGCD et sachets).
