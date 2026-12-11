# DNB Générale — Mathématiques — Amérique du Nord 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — sujet d'Amérique du Nord (code 23GENMATAN1, durée 2 h 00, 100 points, 7 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix : 20 + 22 + 20 + 20 + 18 points.

**Découpage et notions mobilisées** :

- **Exercice 1 (20 points)** — cinq situations indépendantes : arithmétique (décomposition en produit de facteurs premiers), probabilité dans un univers équiprobable (jeu de 32 cartes, union de deux événements), calcul littéral (double distributivité), géométrie dans l'espace (volume d'un prisme droit, conversion d'unités de volume) et agrandissement (effet du coefficient sur les aires) ;
- **Exercice 2 (22 points)** — géométrie plane sur une figure : théorème de Pythagore et sa réciproque, théorème de Thalès, cosinus d'un angle aigu, triangles semblables, aires (triangle rectangle, différence d'aires, trapèze) ;
- **Exercice 3 (20 points)** — partie A : lecture d'un diagramme en barres et taux d'évolution d'une quantité entre 2020 et 2021 ; partie B : série statistique (étendue, moyenne pondérée, médiane et effectifs cumulés) ;
- **Exercice 4 (20 points)** — programmation par blocs (type Scratch) : tracer un parallélogramme avec une échelle donnée, compléter un bloc « Pétale », puis un bloc « Fleur » à cinq pétales (boucle et angle 360°/5) ;
- **Exercice 5 (18 points)** — grandeurs et mesures sur une piste d'hippodrome : périmètre (segments + cercle), vitesse moyenne et conversion m/s → km/h, achat au coût minimum (arrondi supérieur, comparaison de coûts totaux).

**Difficulté et gestion du temps** : 2 h pour cinq exercices indépendants, soit environ 20 à 25 minutes par exercice. Beaucoup de questions sont très rapides et rapportent des points sûrs : ne pas rester bloqué. **Questions abordables à ne pas laisser passer** : les cinq situations de l'exercice 1 (sauf la 4 si la figure manque), les questions 1, 2, 4 et 5 de l'exercice 2 (la 3 demande la calculatrice), les questions 2, 3, 4, 5 de l'exercice 3, la question 2 de l'exercice 4, et les trois questions de l'exercice 5 (formules directes).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (prisme de l'exercice 1 situation 4, figure de l'exercice 2, diagramme en barres de l'exercice 3 partie A, blocs de programme de l'exercice 4, schéma de la piste de l'exercice 5). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — cinq situations indépendantes

**Rappel de cours** : un nombre premier est un entier naturel qui admet exactement deux diviseurs (1 et lui-même) ; tout entier se décompose de façon unique en produit de facteurs premiers, obtenue par divisions successives. Dans une expérience équiprobable, $P(\text{événement}) = \frac{\text{effectif favorable}}{\text{effectif total}}$, et pour deux événements $A$ et $B$ : $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Le volume d'un prisme droit vaut $V = B \times h$ ($B$ = aire de la base, $h$ = hauteur), et $1\ \text{L} = 1\ \text{dm}^3 = 1\,000\ \text{cm}^3$. Un agrandissement de coefficient $k$ multiplie les longueurs par $\lvert k \rvert$ et les aires par $k^2$.

### Q1 — Situation 1 : décomposer 780 en produit de facteurs premiers
> [!INDICATION]
> Diviser 780 par le plus petit nombre premier possible, recommencer avec le quotient, et ainsi de suite jusqu'à obtenir 1.

> [!INDICATION]
> Vérifier le résultat en développant le produit obtenu (il doit redonner 780).

#### Solution

On divise 780 par les nombres premiers croissants autant de fois que possible :

$$
780 = 2 \times 390
$$

$$
780 = 2 \times 2 \times 195
$$

$$
780 = 2^2 \times 3 \times 65
$$

$$
780 = 2^2 \times 3 \times 5 \times 13
$$

$$\boxed{780 = 2^2 \times 3 \times 5 \times 13}$$

> [!METHODE]
> Pour décomposer en facteurs premiers : divisions successives par 2, 3, 5, 7, 11… (les premiers croissants) ; on s'arrête quand le quotient vaut 1. Vérification rapide : $4 \times 3 \times 5 \times 13 = 780$.

### Q2a — Situation 2.a : probabilité d'obtenir le 8 de pique
> [!INDICATION]
> Combien de cartes du jeu de 32 cartes correspondent exactement à l'événement « obtenir le 8 de pique » ?

#### Solution

Le jeu de 32 cartes contient une seule carte « 8 de pique », et le tirage est équiprobable :

$$\boxed{P(\text{« 8 de pique »}) = \frac{1}{32}}$$

> [!PIEGE]
> Ne pas confondre avec « obtenir un 8 » (qui aurait 4 issues favorables, une par famille) : ici la famille est imposée (pique).

### Q2b — Situation 2.b : probabilité d'obtenir un roi ou un cœur
> [!INDICATION]
> Compter les rois, compter les cœurs, puis se demander si ces deux ensembles ont une carte en commun.

> [!INDICATION]
> Appliquer la formule des « deux ensembles » : effectifs de A, de B, moins effectif de l'intersection.

#### Solution

Il y a 4 rois et 8 cœurs dans le jeu, et le roi de cœur appartient aux deux : le nombre de cartes « roi ou cœur » est $4 + 8 - 1 = 11$.

$$
P(\text{« roi ou cœur »}) = \frac{11}{32}
$$

$$\boxed{P(\text{« roi ou cœur »}) = \frac{11}{32}}$$

> [!METHODE]
> « A ou B » en probabilité = union des deux événements : $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. L'intersection (le roi de cœur) a été comptée deux fois, on la retranche une fois.

### Q3 — Situation 3 : développer et réduire $A = (2x + 5)(3x - 4)$
> [!INDICATION]
> Distribuer chaque terme de la première parenthèse sur chaque terme de la seconde (double distributivité).

> [!INDICATION]
> Réduire en regroupant les termes de même degré.

#### Solution

Par double distributivité :

$$
A = (2x + 5)(3x - 4)
$$

$$
A = 6x^2 - 8x + 15x - 20
$$

$$\boxed{A = 6x^2 + 7x - 20}$$

> [!PIEGE]
> L'erreur classique est d'oublier un des quatre produits (par exemple $-8x$) ou de se tromper de signe sur $-4 \times 5 = -20$.

### Q4a — Situation 4.a : volume du prisme droit, en cm³
> [!INDICATION]
> Reconnaître la formule du volume d'un prisme droit : produit de l'aire de la base par la hauteur.

> [!INDICATION]
> Lire sur la figure les cotes du triangle de base et de l'arête latérale, calculer l'aire de la base, puis multiplier par la hauteur.

#### Solution

Le volume d'un prisme droit est le produit de l'aire de sa base par sa hauteur :

$$
V = B \times h
$$

Ici la base est le triangle de la figure et $h$ la longueur d'une arête latérale. La figure du prisme est une image non transcrite dans le texte extrait (seules les cotes « 60 cm » et « 80 cm » y figurent en texte) : on calcule $B$ à partir des cotes du triangle et $h$ à partir de la cote de l'arête latérale lus sur la figure, puis $V = B \times h$. La valeur numérique exacte n'étant pas déductible du texte seul, elle n'est pas certifiée ici (limite signalée dans la revue).

> [!METHODE]
> Volume d'un solide « droit » (prisme, cylindre) = aire de la base × hauteur. Toujours se demander d'abord : quelle est la base, quelle est la hauteur ?

### Q4b — Situation 4.b : convertir ce volume en litres
> [!INDICATION]
> Utiliser le rappel de l'énoncé et la correspondance entre dm³ et cm³.

#### Solution

D'après le rappel de l'énoncé, $1\ \text{L} = 1\ \text{dm}^3$, et $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; la conversion s'écrit donc :

$$
V(\text{L}) = \frac{V(\text{cm}^3)}{1\,000}
$$

**Méthode** : diviser le volume exprimé en cm³ par 1 000 pour l'exprimer en litres.

> [!PIEGE]
> $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ (car $1\ \text{dm} = 10\ \text{cm}$, donc $1\ \text{dm}^3 = 10^3\ \text{cm}^3$) : la conversion cm³ → L divise par 1 000, pas par 10 ni 100.

### Q5 — Situation 5 : aire du polygone 2
> [!INDICATION]
> Le polygone 2 est un agrandissement du polygone 1 : quel est l'effet d'un agrandissement de coefficient $k$ sur les aires ?

#### Solution

Le polygone 2 est un agrandissement du polygone 1 de coefficient 3 : les longueurs sont multipliées par 3 et les **aires** par $3^2 = 9$.

$$
\mathcal{A}_2 = 3^2 \times \mathcal{A}_1 = 9 \times 11
$$

$$\boxed{\mathcal{A}_2 = 99\ \text{cm}^2}$$

> [!METHODE]
> Agrandissement/réduction de rapport $k$ : longueurs × $\lvert k \rvert$, aires × $k^2$, volumes × $\lvert k \rvert^3$. Ne jamais appliquer $k$ directement aux aires.

## Exercice 2 (22 points) — figure (triangle LNA, points O et H)

On donne : $AN = 13$ cm, $LN = 5$ cm, $AL = 12$ cm, $ON = 3$ cm, avec $O \in [LN]$ et $H \in [NA]$ ; d'après la figure, les droites $(OH)$ et $(LA)$ sont parallèles.

**Rappel de cours** : réciproque de Pythagore — si $AB^2 + AC^2 = BC^2$, alors le triangle ABC est rectangle en A. Théorème de Thalès — si $O \in [LN]$, $H \in [NA]$ et $(OH) \parallel (LA)$, alors $\frac{ON}{LN} = \frac{OH}{LA} = \frac{NH}{NA}$. Dans un triangle rectangle, $\cos(\widehat{A}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$. Deux triangles sont semblables s'ils ont deux angles deux à deux égaux ; si le rapport de similitude est $k$, les aires sont multipliées par $k^2$. Aire d'un triangle rectangle : $\frac{\text{produit des deux côtés de l'angle droit}}{2}$.

### Q1 — Montrer que le triangle LNA est rectangle en L
> [!INDICATION]
> Comparer le carré du plus grand côté à la somme des carrés des deux autres.

> [!INDICATION]
> Conclure avec la réciproque du théorème de Pythagore (préciser en quel sommet est l'angle droit).

#### Solution

Calculons les carrés des trois longueurs :

$$
LN^2 = 5^2 = 25
$$

$$
LA^2 = 12^2 = 144
$$

$$
AN^2 = 13^2 = 169
$$

On constate que :

$$
LN^2 + LA^2 = 25 + 144 = 169 = AN^2
$$

D'après la **réciproque du théorème de Pythagore**, le triangle LNA est rectangle en L (le plus grand côté AN est l'hypoténuse).

> [!METHODE]
> Pour « montrer qu'un triangle est rectangle » quand on connaît les trois longueurs : vérifier $a^2 + b^2 = c^2$ avec $c$ le plus grand côté, puis conclure avec la réciproque de Pythagore.

### Q2 — Montrer que la longueur OH est égale à 7,2 cm
> [!INDICATION]
> Les points O et H sont sur les côtés [LN] et [NA], et (OH) est parallèle à (LA) d'après la figure : quel théorème relie les rapports de longueurs ?

> [!INDICATION]
> Exprimer OH à partir de LA et du rapport ON/LN.

#### Solution

Les points $O$ et $H$ appartiennent respectivement à $[LN]$ et $[NA]$, et $(OH) \parallel (LA)$ d'après la figure : d'après le **théorème de Thalès**,

$$
\frac{ON}{LN} = \frac{OH}{LA}
$$

$$
\frac{ON}{LN} = \frac{3}{5}
$$

Donc :

$$
OH = \frac{3}{5} \times LA = \frac{3}{5} \times 12 = \frac{36}{5}
$$

$$\boxed{OH = 7{,}2\ \text{cm}}$$

> [!PIEGE]
> Ne pas écrire $\frac{ON}{LN} = \frac{OH}{AN}$ : dans la configuration de Thalès, on rapporte chaque « petit » côté au « grand » côté du même triangle : $\frac{ON}{LN} = \frac{OH}{LA} = \frac{NH}{NA}$.

### Q3 — Mesure de l'angle LNA (valeur approchée à l'unité près)
> [!INDICATION]
> Le triangle est rectangle en L (Q1) : dans ce triangle, quel rapport trigonométrique fait intervenir LN et AN ?

> [!INDICATION]
> Écrire ce rapport, puis utiliser la touche arccos (ou cos⁻¹) de la calculatrice ; ne pas oublier le degré comme unité.

#### Solution

Le triangle LNA est rectangle en L (Q1) ; dans ce triangle, le cosinus de l'angle $\widehat{LNA}$ est le quotient du côté adjacent par l'hypoténuse :

$$
\cos(\widehat{LNA}) = \frac{LN}{AN} = \frac{5}{13}
$$

$$
\widehat{LNA} = \arccos\left(\frac{5}{13}\right) \approx 67{,}38°
$$

$$\boxed{\widehat{LNA} \text{ vaut environ } 67° \text{ à l'unité près}}$$

> [!METHODE]
> Dans un triangle rectangle : cosinus = adjacent/hypoténuse, sinus = opposé/hypoténuse, tangente = opposé/adjacent (SOH-CAH-TOA). Ici on pouvait aussi utiliser $\tan(\widehat{LNA}) = \frac{LA}{LN} = \frac{12}{5}$.

### Q4 — Pourquoi les triangles LNA et ONH sont-ils semblables ?
> [!INDICATION]
> Chercher deux angles communs ou égaux : l'angle en N est partagé, et (OH) ∥ (LA) donne un autre angle égal (angles correspondants).

#### Solution

- $O \in [LN]$ et $H \in [NA]$, donc $\widehat{LNA}$ et $\widehat{ONH}$ sont le **même angle** ;
- $(OH) \parallel (LA)$ d'après la figure, donc $\widehat{OHN} = \widehat{ALN}$ (angles correspondants), et $\widehat{ALN} = 90°$ d'après Q1.

Les triangles LNA et ONH ont deux angles deux à deux égaux : ils sont **semblables** (le rapport de similitude est $\frac{ON}{LN} = \frac{3}{5}$).

> [!METHODE]
> Pour montrer que deux triangles sont semblables : chercher deux angles deux à deux égaux (angle partagé, angles correspondants avec des parallèles, angles alternes-internes…).

### Q5a — Aire du quadrilatère LOHA
> [!INDICATION]
> LOHA s'obtient en retirant le petit triangle ONH du grand triangle LNA : calculer d'abord l'aire de LNA.

> [!INDICATION]
> L'aire de ONH s'obtient à partir de celle de LNA : par quel facteur sont multipliées les aires de deux triangles semblables de rapport $k$ ?

#### Solution

Aire du triangle LNA (rectangle en L) :

$$
\mathcal{A}_{LNA} = \frac{LN \times LA}{2} = \frac{5 \times 12}{2} = 30\ \text{cm}^2
$$

Les triangles LNA et ONH sont semblables (Q4), de rapport $\frac{ON}{LN} = \frac{3}{5}$ ; les aires sont multipliées par le carré du rapport :

$$
\mathcal{A}_{ONH} = \left(\frac{3}{5}\right)^2 \times \mathcal{A}_{LNA} = \frac{9}{25} \times 30 = 10{,}8\ \text{cm}^2
$$

$$
\mathcal{A}_{LOHA} = \mathcal{A}_{LNA} - \mathcal{A}_{ONH} = 30 - 10{,}8
$$

$$\boxed{\mathcal{A}_{LOHA} = 19{,}2\ \text{cm}^2}$$

> [!METHODE]
> Autre méthode (vérification) : LOHA est un trapèze de bases parallèles $OH = 7{,}2$ cm et $LA = 12$ cm, de hauteur $LO = LN - ON = 2$ cm, d'aire $\frac{(7{,}2 + 12)}{2} \times 2 = 19{,}2\ \text{cm}^2$. Aire d'un trapèze = $\frac{(B + b)}{2} \times h$.

### Q5b — Proportion de l'aire du triangle LNA représentée par LOHA
> [!INDICATION]
> Faire le quotient de l'aire de LOHA par celle de LNA, et convertir en pourcentage.

#### Solution

$$
\frac{\mathcal{A}_{LOHA}}{\mathcal{A}_{LNA}} = \frac{19{,}2}{30} = 0{,}64
$$

$$\boxed{\text{LOHA représente } 64\ \% \text{ de l'aire du triangle LNA } \left(\text{soit } \frac{16}{25}\right)}$$

> [!PIEGE]
> Ne pas confondre proportion (0,64) et pourcentage (64 %) ; et ne pas diviser par l'aire de ONH au lieu de celle de LNA.

## Exercice 3 (20 points) — statistiques

**Partie A — Évolution du nombre de visiteurs sur le site touristique**

**Rappel de cours** : dans un diagramme en barres, la hauteur de chaque barre se lit sur l'axe vertical gradué. Le taux d'évolution entre une valeur de départ $V_D$ et une valeur d'arrivée $V_A$ vaut $\frac{V_A - V_D}{V_D} \times 100$ (en %) ; il atteint l'objectif « au moins 15 % » si $V_A \geq V_D \times 1{,}15$.

### Q1a — Nombre de visiteurs en 2010
> [!INDICATION]
> Repérer la barre de l'année 2010 sur le diagramme et lire l'ordonnée de son sommet sur l'axe vertical (gradué par paliers de 50 000).

#### Solution

Le diagramme en barres est une image non transcrite dans le texte extrait (l'axe vertical est gradué de 50 000 en 50 000 visiteurs, de 0 à 450 000). **Méthode** : repérer la barre de l'année 2010 et lire l'ordonnée de son sommet sur l'axe vertical. La valeur exacte n'étant pas déductible du texte seul, elle n'est pas certifiée ici (limite signalée dans la revue).

> [!METHODE]
> Lecture d'un diagramme en barres : toujours lire la valeur sur l'axe gradué, jamais « à l'œil » ; si le sommet tombe entre deux graduations, interpoler.

### Q1b — Année où le nombre de visiteurs a été le plus élevé
> [!INDICATION]
> Chercher la barre la plus haute du diagramme, puis lire l'année correspondante sur l'axe horizontal.

#### Solution

**Méthode** : repérer la barre la plus haute du diagramme et lire l'année correspondante sur l'axe horizontal. Même limite : la figure étant une image non transcrite, l'année du maximum n'est pas certifiée depuis le texte seul (limite signalée dans la revue).

### Q2 — L'objectif de +15 % entre 2020 et 2021 est-il atteint ?
> [!INDICATION]
> Calculer le taux d'évolution entre 187 216 (2020) et 219 042 (2021), en pourcentage, et le comparer à 15 %.

> [!INDICATION]
> On peut aussi calculer le seuil 187 216 × 1,15 et comparer 219 042 à ce seuil.

#### Solution

Taux d'évolution entre 2020 (187 216 visiteurs) et 2021 (219 042 visiteurs) :

$$
\frac{219\,042 - 187\,216}{187\,216} \times 100 = \frac{31\,826}{187\,216} \times 100 \approx 17{,}0\ \%
$$

Seuil de l'objectif de 15 % :

$$
187\,216 \times 1{,}15 = 215\,298{,}4
$$

Comme $219\,042 > 215\,298{,}4$ (soit un taux d'environ $17{,}0\ \% \geq 15\ \%$) :

$$\boxed{\text{L'objectif est atteint : la progression entre 2020 et 2021 est d'environ } 17{,}0\ \%.}$$

> [!METHODE]
> Deux façons équivalentes de vérifier « au moins +15 % » : taux d'évolution ≥ 15 %, ou valeur d'arrivée ≥ valeur de départ × 1,15. Toujours conclure par une phrase.

**Partie B — Étude des prix des hôtels de la ville**

**Rappel de cours** : l'étendue d'une série est max − min. La moyenne pondérée vaut $\bar{x} = \frac{\sum \text{valeur} \times \text{effectif}}{\text{effectif total}}$. La médiane est la valeur qui partage la série triée en deux effectifs égaux ; « au moins la moitié des valeurs sont < 100 » se vérifie en comparant l'effectif cumulé des prix < 100 à la moitié de l'effectif total.

### Q3 — Étendue des prix facturés
> [!INDICATION]
> L'étendue est la différence entre la plus grande et la plus petite valeur de la série.

#### Solution

$$
e = 500 - 60
$$

$$\boxed{e = 440\ \text{€}}$$

### Q4 — Moyenne des prix facturés pour une nuit (arrondie à l'euro près)
> [!INDICATION]
> Calculer la somme des produits prix × effectif pour les huit classes, et l'effectif total (somme des effectifs).

> [!INDICATION]
> Diviser la première somme par la seconde, puis arrondir à l'euro près.

#### Solution

La moyenne est la somme des prix pondérés par leurs effectifs, divisée par l'effectif total :

$$
\bar{x} = \frac{60 \times 1\,200 + 80 \times 1\,350 + 85 \times 1\,000 + 90 \times 1\,100 + 110 \times 1\,200 + 120 \times 1\,300 + 350 \times 900 + 500 \times 300}{1\,200 + 1\,350 + 1\,000 + 1\,100 + 1\,200 + 1\,300 + 900 + 300}
$$

$$
\bar{x} = \frac{1\,117\,000}{8\,350} \approx 133{,}77
$$

$$\boxed{\bar{x} \approx 134\ \text{€} \text{ (arrondie à l'euro près)}}$$

> [!PIEGE]
> Ne pas faire la moyenne des huit prix sans pondérer par les effectifs (cela donnerait environ 153 €) : la moyenne d'une série statistique se calcule avec les effectifs.

### Q5 — « Au moins la moitié des nuits est facturée à moins de 100 € » : vrai ou faux ?
> [!INDICATION]
> Calculer l'effectif total, puis la moitié de cet effectif ; calculer l'effectif cumulé des prix strictement inférieurs à 100 € (60, 80, 85, 90).

> [!INDICATION]
> Comparer cet effectif cumulé à la moitié de l'effectif total ; on peut aussi chercher la médiane.

#### Solution

L'effectif total est $N = 8\,350$, donc la moitié vaut $4\,175$. L'effectif des nuits facturées à moins de 100 € (prix 60, 80, 85 et 90 €) est :

$$
1\,200 + 1\,350 + 1\,000 + 1\,100 = 4\,650
$$

Or $4\,650 \geq 4\,175$ : plus de la moitié des nuits est facturée à moins de 100 €. (La médiane vaut d'ailleurs 90 €, puisque les 4 175e et 4 176e valeurs de la série triée sont dans la classe à 90 €.) Proportion :

$$
\frac{4\,650}{8\,350} \approx 0{,}557
$$

$$\boxed{\text{L'affirmation est vraie : environ } 55{,}7\ \% \text{ des nuits sont facturées à moins de } 100\ \text{€.}}$$

> [!METHODE]
> « Au moins la moitié des valeurs sont inférieures à m » ⇔ la médiane est ≤ m ⇔ l'effectif cumulé des valeurs < m dépasse N/2. Ici la médiane (90 €) est < 100 €.

## Exercice 4 (20 points) — programmation par blocs et motif « Fleur »

**Rappel de cours** : dans un logiciel de programmation par blocs (type Scratch), « avancer de n pas » trace un segment de n pas dans la direction courante, et « tourner de α degrés » change la direction courante de α degrés (à gauche ou à droite selon le bloc). Un polygone fermé à p côtés égaux tracés avec des « répéter » se referme si la somme des angles de rotation vaut un multiple de 360°. Le parallélogramme KLMN a pour côtés $KL = 35$ pas et $LM = 20$ pas, avec un angle de 120° en K (et 60° en M en lecture extérieure sur la figure).

### Q1a — Construire le parallélogramme KLMN (1 cm pour 5 pas)
> [!INDICATION]
> Convertir les longueurs en pas en centimètres grâce à l'échelle « 1 cm pour 5 pas ».

> [!INDICATION]
> Tracer un premier côté, puis utiliser le rapporteur pour l'angle de 120° en K, et compléter le parallélogramme (côtés opposés parallèles et de même longueur).

#### Solution

Échelle : 1 cm représente 5 pas, donc $KL = 35$ pas correspond à $35 \div 5 = 7$ cm et $LM = 20$ pas à $20 \div 5 = 4$ cm.

**Construction** : tracer le segment $[KL]$ de longueur 7 cm ; en K, tracer la demi-droite faisant un angle de 120° avec $[KL]$ et y placer N tel que $KN = 4$ cm ; construire M tel que KLMN soit un parallélogramme (alors $MN = 7$ cm, $LM = 4$ cm et l'angle en L vaut 60°).

> [!METHODE]
> Pour construire un parallélogramme connaissant deux côtés consécutifs et un angle : tracer le premier côté, l'angle au sommet, le deuxième côté, puis le quatrième sommet par parallélisme (ou avec le compas : reporter les longueurs).

### Q1b — Valeurs des lignes 4, 5, 6 et 7 du bloc « Pétale »
> [!INDICATION]
> Exécuter le tracé pas à pas en partant de K orienté vers la droite : quelles longueurs avance-t-on, et de quels angles tourne-t-on à chaque sommet ?

> [!INDICATION]
> Les côtés du parallélogramme sont 35 pas et 20 pas ; les angles intérieurs sont 120° en K et M, donc 60° en L et N. Un « tourner » correspond à l'angle extérieur, soit 180° − angle intérieur.

#### Solution

En partant du point K en s'orientant vers la droite, le parallélogramme se trace côté par côté : avancer de 35 pas (K → L), tourner à gauche de 120°, avancer de 20 pas (L → M), tourner à gauche de 60°, avancer de 35 pas (M → N), tourner à gauche de 120°, avancer de 20 pas (N → K). Les lignes 4 à 7 se complètent donc, dans l'ordre :

- ligne 4 : **avancer de 35 pas** ;
- ligne 5 : **tourner à gauche de 120°** ;
- ligne 6 : **avancer de 20 pas** ;
- ligne 7 : **tourner à gauche de 60°**.

(Les lignes 1 à 3 du bloc, sur l'image, assurent le départ en K orienté vers la droite ; si elles contiennent une boucle « répéter 2 fois », ces quatre lignes referment exactement le parallélogramme, puisque $120° + 60° = 180°$ à chaque demi-tour. Limite sur l'image des lignes 1–3 signalée dans la revue.)

> [!PIEGE]
> L'angle à reporter dans un bloc « tourner » est l'angle **extérieur** (le changement de direction), pas l'angle intérieur du polygone : ici 180° − 60° = 120° en L, et 180° − 120° = 60° en M.

### Q2a — Valeur de la ligne 2 du bloc « Fleur »
> [!INDICATION]
> Combien de pétales comporte le motif « Fleur » ? La ligne 4 tourne de 72° : quel lien avec 360° ?

#### Solution

Le motif « Fleur » comporte 5 pétales, et la ligne 4 tourne de 72° avec $360 \div 72 = 5$ :

$$
\boxed{\text{Ligne 2 : répéter } 5 \text{ fois}}$$

### Q2b — Expliquer le choix de la valeur « 72 » dans la ligne 4
> [!INDICATION]
> Un tour complet autour du centre vaut 360° ; répartir 5 pétales régulièrement autour du centre, c'est partager 360° en combien de parts égales ?

#### Solution

Un tour complet autour du centre vaut 360°. Pour répartir 5 pétales régulièrement autour du centre, chaque pétale doit être décalé du précédent d'un angle de :

$$
\frac{360°}{5} = 72°
$$

Après 5 répétitions, le lutin a tourné de $5 \times 72° = 360°$ : il retrouve sa direction de départ et le motif se referme exactement.

> [!METHODE]
> Motif « en fleur » à n pétales : répéter n fois [bloc pétale ; tourner de 360°/n]. La somme des angles de rotation vaut alors 360°, le tracé se referme.

### Q2c — Modifications des lignes 2 et 4 pour le nouveau motif
> [!INDICATION]
> Compter les pétales du nouveau motif proposé par la figure.

> [!INDICATION]
> Ligne 2 = nombre de pétales ; ligne 4 = 360° divisé par ce nombre.

#### Solution

En comptant les pétales du nouveau motif (figure), soit $n$ ce nombre : la ligne 2 devient « répéter $n$ fois » et la ligne 4 « tourner de $\frac{360°}{n}$ » (degrés). **Règle** : ligne 2 = nombre de pétales du motif, ligne 4 = 360° divisé par ce nombre. Le nombre de pétales étant lisible uniquement sur l'image du nouveau motif, $n$ n'est pas certifié depuis le texte extrait (limite signalée dans la revue).

## Exercice 5 (18 points) — piste d'hippodrome

**Rappel de cours** : le périmètre d'un cercle de rayon $R$ vaut $2\pi R$ (deux demi-cercles de même rayon forment un cercle complet). La vitesse moyenne vaut $v = \frac{d}{t}$. Conversions : $1\ \text{m/s} = 3{,}6\ \text{km/h}$ (car 1 m en 1 s = 3 600 m en 3 600 s = 3,6 km en 1 h) ; pour une durée en minutes/secondes, convertir en secondes. Pour un achat couvrant toute une surface : nombre d'articles = arrondi **supérieur** de la surface divisée par la surface couverte par un article, puis coût total = nombre × prix unitaire.

### Q1 — Montrer que la longueur d'un tour de piste est d'environ 1 951 m
> [!INDICATION]
> La piste = deux segments de 850 m + deux demi-cercles de rayon 40 m. Combien vaut le périmètre des deux demi-cercles réunis ?

> [!INDICATION]
> Calculer 2 × 850 + 2π × 40, avec π ≈ 3,14159, et conclure.

#### Solution

Longueur d'un tour :

$$
L = 2 \times 850 + 2\pi \times 40
$$

$$
L = 1\,700 + 80\pi \approx 1\,700 + 251{,}33
$$

$$\boxed{L \text{ est d'environ } 1\,951\ \text{m}}$$

> [!METHODE]
> Deux demi-cercles de même rayon = un cercle complet : périmètre $2\pi R$. Ici $2\pi \times 40 = 80\pi \approx 251{,}33$ m.

### Q2a — Vitesse moyenne du cheval en m/s (valeur approchée à l'unité près)
> [!INDICATION]
> Convertir la durée 2 min 9 s en secondes, puis appliquer v = d/t.

> [!INDICATION]
> Arrondir le quotient à l'unité près (vers le bas ou le haut selon la valeur : 15,13 → 15).

#### Solution

Durée du tour : $t = 2\ \text{min}\ 9\ \text{s} = 129\ \text{s}$. Vitesse moyenne :

$$
v = \frac{L}{t} = \frac{1\,700 + 80\pi}{129} \approx \frac{1\,951{,}33}{129} \approx 15{,}13
$$

$$\boxed{v \approx 15\ \text{m/s} \text{ (valeur approchée à l'unité près)}}$$

> [!PIEGE]
> Ne pas oublier de convertir les minutes en secondes (2 min 9 s = 129 s, pas 2,9 s) ; ne pas diviser la durée par la distance.

### Q2b — Conversion de cette vitesse en km/h
> [!INDICATION]
> Quelle relation relie 1 m/s et les km/h ?

#### Solution

Comme $1\ \text{m/s} = 3{,}6\ \text{km/h}$ :

$$
v \approx 15{,}13 \times 3{,}6 \approx 54{,}5
$$

$$\boxed{v \approx 54{,}5\ \text{km/h} \text{ (soit environ } 54\ \text{km/h à l'unité près)}}$$

> [!METHODE]
> Conversion m/s → km/h : multiplier par 3,6. Conversion inverse : diviser par 3,6. À retenir par cœur.

### Q3 — Marque de gazon à choisir pour coûter le moins cher possible
> [!INDICATION]
> Pour chaque marque, calculer le nombre de sacs nécessaires (attention : il faut couvrir toute la surface, donc arrondir au nombre entier supérieur), puis le coût total.

> [!INDICATION]
> Comparer les trois coûts totaux et conclure par la marque la moins chère.

#### Solution

Il faut couvrir toute la surface de $73\,027\ \text{m}^2$ : le nombre de sacs est l'arrondi **supérieur** de $\frac{73\,027}{\text{surface couverte par sac}}$.

Marque A (500 m², 141,95 €) :

$$
\left\lceil \frac{73\,027}{500} \right\rceil = \lceil 146{,}054 \rceil = 147\ \text{sacs}
$$

$$
147 \times 141{,}95 = 20\,866{,}65\ \text{€}
$$

Marque B (400 m², 87,90 €) :

$$
\left\lceil \frac{73\,027}{400} \right\rceil = \lceil 182{,}5675 \rceil = 183\ \text{sacs}
$$

$$
183 \times 87{,}90 = 16\,085{,}70\ \text{€}
$$

Marque C (300 m², 66,50 €) :

$$
\left\lceil \frac{73\,027}{300} \right\rceil = \lceil 243{,}4233 \rceil = 244\ \text{sacs}
$$

$$
244 \times 66{,}50 = 16\,226{,}00\ \text{€}
$$

Comparaison : $16\,085{,}70\ \text{€} < 16\,226{,}00\ \text{€} < 20\,866{,}65\ \text{€}$.

$$\boxed{\text{Il faut choisir la marque B, pour un coût total de } 16\,085{,}70\ \text{€.}}$$

> [!PIEGE]
> Deux pièges : arrondir le nombre de sacs **au supérieur** (146 sacs de A ne couvriraient que 73 000 m² < 73 027 m²), et comparer les **coûts totaux**, pas seulement les prix au sac (le sac C est le moins cher à l'unité, mais la marque B revient moins cher au total).

## Bilan

**Méthodes à retenir** :

- **Arithmétique et calcul littéral** (exercice 1) : décomposition en facteurs premiers par divisions successives ; probabilité d'une union avec inclusion-exclusion ; double distributivité ; volume d'un prisme droit $V = B \times h$ et conversion $1\ \text{L} = 1\,000\ \text{cm}^3$ ; agrandissement de rapport $k$ : aires × $k^2$ (Q5 : $9 \times 11 = 99\ \text{cm}^2$).
- **Géométrie plane** (exercice 2) : réciproque de Pythagore ($5^2 + 12^2 = 13^2$) ; théorème de Thalès ($\frac{ON}{LN} = \frac{OH}{LA}$, donc $OH = 7{,}2$ cm) ; cosinus dans le triangle rectangle ($\cos = \frac{5}{13}$ → angle ≈ 67°) ; similitude (deux angles égaux) et aires × $k^2$ : LOHA = 30 − 10,8 = 19,2 cm², soit 64 % de LNA.
- **Statistiques** (exercice 3) : lecture d'un diagramme en barres sur l'axe gradué ; taux d'évolution $\frac{V_A - V_D}{V_D} \times 100 \approx 17{,}0\ \% \geq 15\ \%$ ; étendue = max − min ; moyenne pondérée par les effectifs (≈ 134 €) ; médiane/effectifs cumulés (4 650 ≥ 4 175, affirmation vraie).
- **Programmation par blocs** (exercice 4) : échelle 1 cm pour 5 pas → 7 cm et 4 cm ; bloc « Pétale » : avancer 35, tourner 120°, avancer 20, tourner 60° (boucle de 2) ; bloc « Fleur » : répéter 5 fois, tourner de $\frac{360°}{5} = 72°$ ; pour $n$ pétales : répéter $n$ fois et tourner de $\frac{360°}{n}$.
- **Grandeurs et mesures** (exercice 5) : périmètre de la piste = 2 × 850 + 2π × 40 ≈ 1 951 m ; vitesse moyenne $v = \frac{d}{t}$ avec $t = 129$ s → ≈ 15 m/s, puis × 3,6 → ≈ 54 km/h ; achat optimal : arrondi supérieur du nombre de sacs, comparaison des coûts totaux → marque B (16 085,70 €).

**Pré-requis à revoir** : divisions par les nombres premiers, double distributivité, théorème de Pythagore et sa réciproque, théorème de Thalès, trigonométrie dans le triangle rectangle (cosinus), triangles semblables, lecture de diagrammes et taux d'évolution, moyenne/étendue/médiane d'une série statistique, périmètre du cercle, vitesse moyenne et conversions d'unités, arrondis supérieurs dans les problèmes de pavage/achat.

**Questions classiques transposables à d'autres sujets** : Q2b (probabilité d'une union), Q5 (effet de $k^2$ sur les aires), Q1–Q2 de l'exercice 2 (Pythagore réciproque + Thalès), Q5a de l'exercice 2 (aire par différence et triangles semblables), Q2 et Q5 de l'exercice 3 (taux d'évolution, médiane), Q2a–Q2c de l'exercice 4 (boucle et angle 360°/n), Q1–Q3 de l'exercice 5 (périmètre cercle, vitesse moyenne, conversion, coût minimum avec arrondi supérieur).

**Limites** : les questions appuyées sur des images non transcrites (prisme ex. 1 situation 4, diagramme en barres ex. 3 Q1a/Q1b, blocs de programme ex. 4 lignes 1–3 et motif modifié, codage du parallélisme sur la figure ex. 2) ont été traitées par la méthode et les réponses déductibles du texte ; la revue détaille ces limites.
