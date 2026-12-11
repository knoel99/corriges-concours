# DNB Générale — Mathématiques — Amérique du Nord 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — sujet d'Amérique du Nord (code 23GENMATAN1, durée 2 h 00, 100 points, 7 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — cinq situations indépendantes : décomposition en produit de facteurs premiers, probabilités dans un jeu de 32 cartes, développement et réduction, volume d'un prisme droit et conversion, agrandissement et aires ;
- **Exercice 2 (22 points)** — géométrie sur une figure : théorème de Pythagore et sa réciproque, théorème de Thalès, mesure d'un angle (cosinus), triangles semblables, aires d'un triangle et d'un quadrilatère ;
- **Exercice 3 (20 points)** — partie A : lecture d'un diagramme en barres et taux d'évolution entre 2020 et 2021 ; partie B : série statistique des prix d'hôtels (étendue, moyenne, médiane) ;
- **Exercice 4 (20 points)** — programmation par blocs (type Scratch) : construction d'un parallélogramme « pétale », puis d'un motif « Fleur » ;
- **Exercice 5 (18 points)** — piste d'hippodrome (deux segments et deux demi-cercles) : longueur d'un tour, vitesse moyenne et conversion m/s → km/h, choix d'une marque de gazon au coût minimum.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (prisme de l'exercice 1 situation 4, figure de l'exercice 2, diagramme en barres de l'exercice 3 partie A, blocs de programme de l'exercice 4, schéma de la piste de l'exercice 5). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — cinq situations indépendantes

### Q1 — Situation 1 : décomposer 780 en produit de facteurs premiers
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

### Q2a — Situation 2.a : probabilité d'obtenir le 8 de pique
#### Solution

Le jeu de 32 cartes contient une seule carte « 8 de pique », et le tirage est équiprobable :

$$\boxed{P(\text{« 8 de pique »}) = \frac{1}{32}}$$

### Q2b — Situation 2.b : probabilité d'obtenir un roi ou un cœur
#### Solution

Il y a 4 rois et 8 cœurs dans le jeu, et le roi de cœur appartient aux deux : par le principe d'inclusion-exclusion, le nombre de cartes « roi ou cœur » est $4 + 8 - 1 = 11$.

$$
P(\text{« roi ou cœur »}) = \frac{11}{32}
$$

$$\boxed{P(\text{« roi ou cœur »}) = \frac{11}{32}}$$

### Q3 — Situation 3 : développer et réduire $A = (2x + 5)(3x - 4)$
#### Solution

Par double distributivité :

$$
A = (2x + 5)(3x - 4)
$$

$$
A = 6x^2 - 8x + 15x - 20
$$

$$\boxed{A = 6x^2 + 7x - 20}$$

### Q4a — Situation 4.a : volume du prisme droit, en cm³
#### Solution

Le volume d'un prisme droit est le produit de l'aire de sa base par sa hauteur :

$$
V = B \times h
$$

Ici la base est le triangle de la figure et $h$ la longueur d'une arête latérale. La figure du prisme est une image non transcrite dans le texte extrait (seules les cotes « 60 cm » et « 80 cm » y figurent en texte) : on calcule $B$ à partir des cotes du triangle et $h$ à partir de la cote de l'arête latérale lus sur la figure, puis $V = B \times h$. La valeur numérique exacte n'étant pas déductible du texte seul, elle n'est pas certifiée ici (limite signalée dans la revue).

### Q4b — Situation 4.b : convertir ce volume en litres
#### Solution

D'après le rappel de l'énoncé, $1\ \text{L} = 1\ \text{dm}^3$, et $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; la conversion s'écrit donc :

$$
V(\text{L}) = \frac{V(\text{cm}^3)}{1\,000}
$$

**Méthode** : diviser le volume exprimé en cm³ par 1 000 pour l'exprimer en litres.

### Q5 — Situation 5 : aire du polygone 2
#### Solution

Le polygone 2 est un agrandissement du polygone 1 de coefficient 3 : les longueurs sont multipliées par 3 et les **aires** par $3^2 = 9$.

$$
\mathcal{A}_2 = 3^2 \times \mathcal{A}_1 = 9 \times 11
$$

$$\boxed{\mathcal{A}_2 = 99\ \text{cm}^2}$$

## Exercice 2 (22 points) — figure (triangle LNA, points O et H)

On donne : $AN = 13$ cm, $LN = 5$ cm, $AL = 12$ cm, $ON = 3$ cm, avec $O \in [LN]$ et $H \in [NA]$ ; d'après la figure, les droites $(OH)$ et $(LA)$ sont parallèles.

### Q1 — Montrer que le triangle LNA est rectangle en L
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

D'après la **réciproque du théorème de Pythagore**, le triangle LNA est rectangle en L.

### Q2 — Montrer que la longueur OH est égale à 7,2 cm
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

### Q3 — Mesure de l'angle LNA (valeur approchée à l'unité près)
#### Solution

Le triangle LNA est rectangle en L (Q1) ; dans ce triangle, le cosinus de l'angle $\widehat{LNA}$ est le quotient du côté adjacent par l'hypoténuse :

$$
\cos(\widehat{LNA}) = \frac{LN}{AN} = \frac{5}{13}
$$

$$
\widehat{LNA} = \arccos\left(\frac{5}{13}\right) \approx 67{,}38°
$$

$$\boxed{\widehat{LNA} \text{ vaut environ } 67° \text{ à l'unité près}}$$

### Q4 — Pourquoi les triangles LNA et ONH sont-ils semblables ?
#### Solution

- $O \in [LN]$ et $H \in [NA]$, donc $\widehat{LNA}$ et $\widehat{ONH}$ sont le **même angle** ;
- $(OH) \parallel (LA)$ d'après la figure, donc $\widehat{OHN} = \widehat{ALN}$ (angles correspondants), et $\widehat{ALN} = 90°$ d'après Q1.

Les triangles LNA et ONH ont deux angles deux à deux égaux : ils sont **semblables**.

### Q5a — Aire du quadrilatère LOHA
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

(Vérification : LOHA est un trapèze de bases $OH = 7{,}2$ cm et $LA = 12$ cm et de hauteur $LO = LN - ON = 2$ cm, d'aire $\frac{7{,}2 + 12}{2} \times 2 = 19{,}2\ \text{cm}^2$.)

### Q5b — Proportion de l'aire du triangle LNA représentée par LOHA
#### Solution

$$
\frac{\mathcal{A}_{LOHA}}{\mathcal{A}_{LNA}} = \frac{19{,}2}{30} = 0{,}64
$$

$$\boxed{\text{LOHA représente } 64\ \% \text{ de l'aire du triangle LNA } \left(\text{soit } \frac{16}{25}\right)}$$

## Exercice 3 (20 points) — statistiques

**Partie A — Évolution du nombre de visiteurs sur le site touristique**

### Q1a — Nombre de visiteurs en 2010
#### Solution

Le diagramme en barres est une image non transcrite dans le texte extrait (l'axe vertical est gradué de 50 000 en 50 000 visiteurs, de 0 à 450 000). **Méthode** : repérer la barre de l'année 2010 et lire l'ordonnée de son sommet sur l'axe vertical. La valeur exacte n'étant pas déductible du texte seul, elle n'est pas certifiée ici (limite signalée dans la revue).

### Q1b — Année où le nombre de visiteurs a été le plus élevé
#### Solution

**Méthode** : repérer la barre la plus haute du diagramme et lire l'année correspondante sur l'axe horizontal. Même limite : la figure étant une image non transcrite, l'année du maximum n'est pas certifiée depuis le texte seul (limite signalée dans la revue).

### Q2 — L'objectif de +15 % entre 2020 et 2021 est-il atteint ?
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

**Partie B — Étude des prix des hôtels de la ville**

### Q3 — Étendue des prix facturés
#### Solution

L'étendue est l'écart entre la valeur maximale et la valeur minimale :

$$
e = 500 - 60
$$

$$\boxed{e = 440\ \text{€}}$$

### Q4 — Moyenne des prix facturés pour une nuit (arrondie à l'euro près)
#### Solution

La moyenne est la somme des prix pondérés par leurs effectifs, divisée par l'effectif total :

$$
\bar{x} = \frac{60 \times 1\,200 + 80 \times 1\,350 + 85 \times 1\,000 + 90 \times 1\,100 + 110 \times 1\,200 + 120 \times 1\,300 + 350 \times 900 + 500 \times 300}{1\,200 + 1\,350 + 1\,000 + 1\,100 + 1\,200 + 1\,300 + 900 + 300}
$$

$$
\bar{x} = \frac{1\,117\,000}{8\,350} \approx 133{,}77
$$

$$\boxed{\bar{x} \approx 134\ \text{€} \text{ (arrondie à l'euro près)}}$$

### Q5 — « Au moins la moitié des nuits est facturée à moins de 100 € » : vrai ou faux ?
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

## Exercice 4 (20 points) — programmation par blocs et motif « Fleur »

Le parallélogramme KLMN d'un pétale a pour côtés $KL = 35$ pas et $LM = 20$ pas, avec un angle de 120° en K (et 60° en M en lecture extérieure sur la figure).

### Q1a — Construire le parallélogramme KLMN (1 cm pour 5 pas)
#### Solution

Échelle : 1 cm représente 5 pas, donc $KL = 35$ pas correspond à $35 \div 5 = 7$ cm et $LM = 20$ pas à $20 \div 5 = 4$ cm.

**Construction** : tracer le segment $[KL]$ de longueur 7 cm ; en K, tracer la demi-droite faisant un angle de 120° avec $[KL]$ et y placer N tel que $KN = 4$ cm ; construire M tel que KLMN soit un parallélogramme (alors $MN = 7$ cm, $LM = 4$ cm et l'angle en L vaut 60°).

### Q1b — Valeurs des lignes 4, 5, 6 et 7 du bloc « Pétale »
#### Solution

En partant du point K en s'orientant vers la droite, le parallélogramme se trace côté par côté : avancer de 35 pas (K → L), tourner à gauche de 120°, avancer de 20 pas (L → M), tourner à gauche de 60°, avancer de 35 pas (M → N), tourner à gauche de 120°, avancer de 20 pas (N → K). Les lignes 4 à 7 se complètent donc, dans l'ordre :

- ligne 4 : **avancer de 35 pas** ;
- ligne 5 : **tourner à gauche de 120°** ;
- ligne 6 : **avancer de 20 pas** ;
- ligne 7 : **tourner à gauche de 60°**.

(Les lignes 1 à 3 du bloc, sur l'image, assurent le départ en K orienté vers la droite ; si elles contiennent une boucle « répéter 2 fois », ces quatre lignes referment exactement le parallélogramme, puisque $120° + 60° = 180°$ à chaque demi-tour. Limite sur l'image des lignes 1–3 signalée dans la revue.)

### Q2a — Valeur de la ligne 2 du bloc « Fleur »
#### Solution

Le motif « Fleur » comporte 5 pétales, et la ligne 4 tourne de 72° avec $360 \div 72 = 5$ :

$$
\boxed{\text{Ligne 2 : répéter } 5 \text{ fois}}$$

### Q2b — Expliquer le choix de la valeur « 72 » dans la ligne 4
#### Solution

Un tour complet autour du centre vaut 360°. Pour répartir 5 pétales régulièrement autour du centre, chaque pétale doit être décalé du précédent d'un angle de :

$$
\frac{360°}{5} = 72°
$$

Après 5 répétitions, le lutin a tourné de $5 \times 72° = 360°$ : il retrouve sa direction de départ et le motif se referme exactement.

### Q2c — Modifications des lignes 2 et 4 pour le nouveau motif
#### Solution

En comptant les pétales du nouveau motif (figure), soit $n$ ce nombre : la ligne 2 devient « répéter $n$ fois » et la ligne 4 « tourner de $\frac{360°}{n}$ » (degrés). **Règle** : ligne 2 = nombre de pétales du motif, ligne 4 = 360° divisé par ce nombre. Le nombre de pétales étant lisible uniquement sur l'image du nouveau motif, $n$ n'est pas certifié depuis le texte extrait (limite signalée dans la revue).

## Exercice 5 (18 points) — piste d'hippodrome

La piste est composée de deux segments de 850 m et de deux demi-cercles de rayon 40 m ; les deux demi-cercles forment un cercle complet de rayon 40 m.

### Q1 — Montrer que la longueur d'un tour de piste est d'environ 1 951 m
#### Solution

Longueur d'un tour :

$$
L = 2 \times 850 + 2\pi \times 40
$$

$$
L = 1\,700 + 80\pi \approx 1\,700 + 251{,}33
$$

$$\boxed{L \text{ est d'environ } 1\,951\ \text{m}}$$

### Q2a — Vitesse moyenne du cheval en m/s (valeur approchée à l'unité près)
#### Solution

Durée du tour : $t = 2\ \text{min}\ 9\ \text{s} = 129\ \text{s}$. Vitesse moyenne :

$$
v = \frac{L}{t} = \frac{1\,700 + 80\pi}{129} \approx \frac{1\,951{,}33}{129} \approx 15{,}13
$$

$$\boxed{v \approx 15\ \text{m/s} \text{ (valeur approchée à l'unité près)}}$$

### Q2b — Conversion de cette vitesse en km/h
#### Solution

Comme $1\ \text{m/s} = 3{,}6\ \text{km/h}$ :

$$
v \approx 15{,}13 \times 3{,}6 \approx 54{,}5
$$

$$\boxed{v \approx 54{,}5\ \text{km/h} \text{ (soit environ } 54\ \text{km/h à l'unité près)}}$$

### Q3 — Marque de gazon à choisir pour coûter le moins cher possible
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

## Bilan

- **Exercice 1** : décomposition en facteurs premiers par divisions successives ; probabilité d'un événement élémentaire ($\frac{1}{32}$) et d'une union (inclusion-exclusion : $4 + 8 - 1 = 11$ sur 32) ; double distributivité ($6x^2 + 7x - 20$) ; volume d'un prisme droit $V = B \times h$ et conversion $1\ \text{L} = 1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; agrandissement de coefficient $k$ : aires multipliées par $k^2$ (ici $9 \times 11 = 99\ \text{cm}^2$).
- **Exercice 2** : réciproque de Pythagore ($5^2 + 12^2 = 13^2$) ; théorème de Thalès ($\frac{ON}{LN} = \frac{OH}{LA} = \frac{3}{5}$ donc $OH = 7{,}2$ cm) ; cosinus dans le triangle rectangle ($\cos = \frac{5}{13}$, angle ≈ 67°) ; similitude de triangles (deux angles égaux) et effet du rapport $k$ sur les aires ($k^2$) : LOHA = 30 − 10,8 = 19,2 cm², soit 64 % de l'aire de LNA.
- **Exercice 3** : lecture d'un diagramme en barres ; taux d'évolution $\frac{V_{arrivée} - V_{départ}}{V_{départ}} \times 100 \approx 17{,}0\ \% \geq 15\ \%$ (objectif atteint) ; étendue = max − min = 440 € ; moyenne pondérée ≈ 134 € ; médiane/effectif cumulé : 4 650 nuits sur 8 350 à moins de 100 € → affirmation vraie.
- **Exercice 4** : construction à l'échelle (1 cm pour 5 pas → 7 cm et 4 cm) ; bloc « Pétale » : avancer 35, tourner 120°, avancer 20, tourner 60° (boucle de 2) ; bloc « Fleur » : répéter 5 fois, tourner de $\frac{360°}{5} = 72°$ ; pour un motif à $n$ pétales : répéter $n$ fois et tourner de $\frac{360°}{n}$.
- **Exercice 5** : périmètre = 2 × 850 + 2π × 40 = 1 700 + 80π ≈ 1 951 m ; vitesse moyenne $v = \frac{d}{t}$ avec $t = 129$ s → ≈ 15 m/s, et $1\ \text{m/s} = 3{,}6\ \text{km/h}$ → ≈ 54 km/h ; achat optimal : arrondi supérieur du nombre de sacs puis coût total — marque B (16 085,70 €).
- **Limites** : questions appuyées sur des images non transcrites (prisme ex. 1 situation 4, diagramme en barres ex. 3 partie A questions 1a/1b, blocs de programme ex. 4 lignes 1–3 et motif modifié, parallélisme sur la figure ex. 2) → méthode donnée, réponses déductibles du texte indiquées, aucune valeur inventée (détail dans la revue).
