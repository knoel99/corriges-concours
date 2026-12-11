# DNB Générale — Mathématiques (septembre) — Métropole — Antilles-Guyane 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet commun Métropole — Antilles-Guyane (code 24GENMATMEAG3, 7 pages, durée 2 h 00, barème sur 100 points). L'usage de la calculatrice avec mode examen actif est autorisé, celui de la calculatrice sans mémoire « type collège » aussi ; l'utilisation du dictionnaire est interdite. Toutes les réponses doivent être justifiées, et toute trace de recherche compte même si le travail n'est pas terminé.

Le sujet comporte **cinq exercices indépendants de 20 points** :

- **Exercice 1** — cinq affirmations à dire vraies ou fausses, chaque réponse justifiée : décomposition en produit de facteurs premiers, probabilités dans deux urnes, résolution d'une équation, volume d'un cylindre, comparaison de vitesses ;
- **Exercice 2** — moisson d'un champ triangulaire rectangle : théorème de Thalès, aires, proportionnalité du temps de travail à la surface, périmètre du champ (théorème de Pythagore) ;
- **Exercice 3** — statistiques sur les productions journalières de panneaux solaires (valeur maximale, étendue, moyenne), calcul d'un gain de revente, pente d'un toit de hangar ;
- **Exercice 4** — étude de la fonction $f$ définie par $f(x) = x^2 + 10x + 16$ : image de 6, formule de tableur, antécédent lu dans un tableau, factorisation, second antécédent de 0 ;
- **Exercice 5** — quadrilatère formé de deux triangles équilatéraux de côté 5 cm (reproduction, nature, angle de 120°), puis programmes de tracé par blocs (type Scratch).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures sont des images non lisibles (schéma du champ de l'exercice 2, schéma en coupe du hangar de l'exercice 3 question 3, listing du bloc « Motif » et programmes/figures de l'exercice 5). Toutes les données utiles de l'exercice 2 figurent dans le texte. Pour les questions qui s'appuient seulement sur une image, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limites détaillées dans la revue).

## Exercice 1 (20 points) — Cinq affirmations

### Q1 — Affirmation 1 : la décomposition de 260 est 4 × 5 × 13
#### Solution

4 n'est pas un nombre premier (4 = 2 × 2). Décomposons 260 en divisant par les nombres premiers successifs :

$$260 = 2 \times 130$$

$$260 = 2 \times 2 \times 65$$

$$\boxed{260 = 2^2 \times 5 \times 13}$$

**L'affirmation est fausse** : 4 × 5 × 13 vaut bien 260, mais 4 n'est pas un facteur premier.

### Q2 — Affirmation 2 : probabilité d'une boule rouge contre lettre C
#### Solution

Urne des couleurs : 3 + 4 + 8 = 15 boules au total, donc

$$P(\text{rouge}) = \frac{8}{15}$$

Urne des lettres : 1 + 1 + 3 = 5 boules au total, donc

$$P(\text{C}) = \frac{3}{5}$$

$$P(\text{C}) = \frac{9}{15}$$

Or $\frac{8}{15} < \frac{9}{15}$, donc

$$\boxed{P(\text{rouge}) < P(\text{C})}$$

**L'affirmation est fausse** : la probabilité d'obtenir une boule rouge est inférieure à celle d'obtenir la lettre C.

### Q3 — Affirmation 3 : la solution de 7x + 5 = 2x − 2 est −1,4
#### Solution

$$7x + 5 = 2x - 2 \iff 5x = -7$$

$$5x = -7$$

$$x = -\frac{7}{5}$$

$$\boxed{x = -1{,}4}$$

**L'affirmation est vraie** : −1,4 est bien l'unique solution de l'équation.

### Q4 — Affirmation 4 : volume arrondi à l'unité de la pile de 10 pièces
#### Solution

L'empilement des 10 pièces forme un cylindre de rayon $R = \frac{1{,}9}{2} = 0{,}95$ cm et de hauteur $h = 10 \times 0{,}2 = 2$ cm. Avec la formule rappelée $V = \pi R^2 h$ :

$$V = \pi \times 0{,}95^2 \times 2$$

$$V = 1{,}805\pi$$

$$V \approx 5{,}67\ \text{cm}^3$$

Arrondi à l'unité :

$$\boxed{V \approx 6\ \text{cm}^3}$$

**L'affirmation est vraie**.

### Q5 — Affirmation 5 : l'éléphant de 5 m/s contre le cochon de 17 km/h
#### Solution

Convertissons la vitesse de l'éléphant en km/h : $1\ \text{m/s} = 3{,}6\ \text{km/h}$ (car $1\ \text{m} = 10^{-3}\ \text{km}$ et $1\ \text{s} = \frac{1}{3600}\ \text{h}$), donc

$$5\ \text{m/s} = 5 \times 3{,}6\ \text{km/h}$$

$$5\ \text{m/s} = 18\ \text{km/h}$$

$$\boxed{18\ \text{km/h} > 17\ \text{km/h}}$$

**L'affirmation est vraie** : l'éléphant (18 km/h) est plus rapide que le cochon (17 km/h).

## Exercice 2 (20 points) — Moisson d'un champ triangulaire

Données : ABC est un triangle rectangle en B, avec AB = 200 m et BC = 150 m. La moissonneuse-batteuse coupe des bandes de 12 m de large parallèles à la droite (AB) ; comme l'angle B est droit, la largeur des bandes se mesure le long de (BC), perpendiculairement à (AB). Le premier passage a pour limite le segment [DE] avec E sur [BC] et BE = 12 m. Après 5 passages le long de [AB], la partie moissonnée est le quadrilatère ABGF, avec G sur [BC] et (GF) ∥ (AB).

### Q1a — Montrer que BG = 60 m
#### Solution

Les 5 passages sont jointifs et de largeur 12 m chacun, mesurée le long de [BC] :

$$BG = 5 \times 12$$

$$\boxed{BG = 60\ \text{m}}$$

### Q1b — En déduire que CG = 90 m
#### Solution

G appartient au segment [BC], donc

$$CG = CB - BG$$

$$CG = 150 - 60$$

$$\boxed{CG = 90\ \text{m}}$$

### Q2 — Démontrer que GF = 120 m
#### Solution

Les droites (GF) et (AB) sont parallèles. Dans le triangle ABC, avec G sur [BC] et F sur [AC], le théorème de Thalès donne :

$$\frac{CG}{CB} = \frac{GF}{BA}$$

donc

$$GF = AB \times \frac{CG}{CB}$$

$$GF = 200 \times \frac{90}{150}$$

$$GF = 200 \times \frac{3}{5}$$

$$\boxed{GF = 120\ \text{m}}$$

### Q3a — Aire du triangle rectangle CGF
#### Solution

(GF) ∥ (AB) et (AB) ⊥ (BC), donc (GF) ⊥ (BC) : le triangle CGF est rectangle en G. Son aire vaut

$$\mathcal{A}_{CGF} = \frac{CG \times GF}{2}$$

$$\mathcal{A}_{CGF} = \frac{90 \times 120}{2}$$

$$\boxed{\mathcal{A}_{CGF} = 5\,400\ \text{m}^2}$$

### Q3b — Temps de travail pour moissonner la partie restante CGF
#### Solution

Le temps de travail est proportionnel à la surface moissonnée : 9 600 m² demandent 80 minutes. Par proportionnalité :

$$t = 80 \times \frac{5\,400}{9\,600}$$

$$t = 80 \times \frac{9}{16}$$

$$\boxed{t = 45\ \text{min}}$$

Il faut **45 minutes** pour moissonner la partie restante CGF.

### Q4 — Longueur de clôture à acheter pour le champ ABC
#### Solution

ABC est rectangle en B, donc d'après le théorème de Pythagore :

$$AC^2 = AB^2 + BC^2$$

$$AC^2 = 200^2 + 150^2$$

$$AC^2 = 40\,000 + 22\,500$$

$$AC^2 = 62\,500$$

$$AC = \sqrt{62\,500}$$

$$\boxed{AC = 250\ \text{m}}$$

La longueur de clôture est le périmètre du triangle ABC :

$$P = AB + BC + AC$$

$$P = 200 + 150 + 250$$

$$\boxed{P = 600\ \text{m}}$$

Il faut acheter **600 m de clôture**.

## Exercice 3 (20 points) — Productions des panneaux solaires

Productions journalières relevées (en kWh) : lundi 381 ; mardi 363 ; mercredi 322 ; jeudi 329 ; vendredi 393 ; samedi 405 ; dimanche 376.

### Q1a — Jour de la production la plus grande
#### Solution

En parcourant la série, la plus grande valeur est 405 kWh, atteinte le samedi :

$$\boxed{\text{La production est la plus grande le samedi (405 kWh)}}$$

### Q1b — Étendue des productions
#### Solution

L'étendue est la différence entre la plus grande et la plus petite valeur (322 kWh, le mercredi) :

$$\text{étendue} = 405 - 322$$

$$\boxed{\text{étendue} = 83\ \text{kWh}}$$

### Q1c — Production moyenne par jour
#### Solution

La somme des 7 productions est :

$$381 + 363 + 322 + 329 + 393 + 405 + 376 = 2\,569\ \text{kWh}$$

La moyenne est la somme divisée par l'effectif 7 :

$$\bar{x} = \frac{2\,569}{7}$$

$$\boxed{\bar{x} = 367\ \text{kWh}}$$

### Q2 — Gain de la revente de 15 % de la production au tarif de 8 centimes le kWh
#### Solution

La production totale de la semaine est 2 569 kWh. La part revendue est 15 % de cette production :

$$E_{\text{revendue}} = 0{,}15 \times 2\,569$$

$$E_{\text{revendue}} = 385{,}35\ \text{kWh}$$

Le tarif est de 8 centimes d'euro par kWh, soit 0,08 € par kWh. Le gain est :

$$\text{gain} = 385{,}35 \times 0{,}08$$

$$\text{gain} = 30{,}828\ \text{€}$$

$$\boxed{\text{gain} \approx 30{,}83\ \text{€}}$$

L'entreprise a gagné environ **30,83 €** (30,828 € exactement) pendant ces 7 jours.

### Q3 — Les panneaux ont-ils une production maximale ?
#### Solution

La pente du toit avec l'horizontale est l'angle $\widehat{OLV}$ du schéma en coupe. **Méthode** : dans le triangle OLV du schéma (rectangle d'après la figure), on exprime le rapport trigonométrique de l'angle $\widehat{OLV}$ à l'aide des longueurs du schéma — par exemple $\tan(\widehat{OLV}) = \frac{OV}{LV}$ si le triangle est rectangle en V, ou $\cos(\widehat{OLV}) = \frac{LV}{OV}$ — puis on calcule l'angle en degrés avec la calculatrice (touche arctan ou arccos) :

$$\widehat{OLV} = \arctan\left(\frac{OV}{LV}\right) \quad \text{(résultat en degrés)}$$

**Règle de conclusion** : la production est maximale si et seulement si $30° \leq \widehat{OLV} \leq 35°$ (réponse « oui »), sinon réponse « non ».

**Limite** : le schéma en coupe est une image non lisible dans l'extraction texte du sujet ; les longueurs OL, LV et OV n'y figurent pas en texte. La méthode ci-dessus est complète, mais la valeur numérique de l'angle se lit sur le sujet original ; aucune valeur n'est inventée ici (limite signalée dans la revue).

## Exercice 4 (20 points) — La fonction f définie par f(x) = x² + 10x + 16

### Q1 — Vérifier que l'image de 6 est 112
#### Solution

$$f(6) = 6^2 + 10 \times 6 + 16$$

$$f(6) = 36 + 60 + 16$$

$$\boxed{f(6) = 112}$$

L'image de 6 par $f$ est bien 112.

### Q2a — Formule saisie dans la cellule B2 puis étirée vers la droite
#### Solution

Le tableau donne les entiers de −4 à 4 en ligne 1 et leurs images en ligne 2. La formule saisie en B2 doit calculer l'image du nombre situé dans la même colonne (cellule B1), avec des références relatives qui se décalent d'une colonne lorsque l'on étire vers la droite (B1 devient C1, D1…) :

$$\boxed{\texttt{=B1*B1+10*B1+16}}$$

Les trois autres formules sont à écarter : `=A1*A1+10*A1+16` pointerait une colonne trop à gauche ; `=(-4)*(-4)+10*(-4)+16` est figée, elle ne changerait pas en étirant ; `=x*x+10*x+16` n'est pas valide car x n'est pas une référence de cellule.

### Q2b — Un antécédent de 0 lu dans le tableau
#### Solution

On calcule les images des entiers de −4 à 4 par $f$ :

| $x$ | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | −8 | −5 | 0 | 7 | 16 | 27 | 40 | 55 | 72 |

Dans le tableau, $f(-2) = 0$ :

$$\boxed{-2 \text{ est un antécédent de } 0 \text{ par } f}$$

### Q3a — Démontrer que f(x) = (x + 2)(x + 8)
#### Solution

En développant le produit par double distributivité :

$$(x+2)(x+8) = x^2 + 8x + 2x + 16$$

$$(x+2)(x+8) = x^2 + 10x + 16$$

$$\boxed{(x+2)(x+8) = f(x)}$$

### Q3b — Un autre antécédent de 0 par f
#### Solution

D'après Q3a, $f(x) = (x+2)(x+8)$. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul :

$$f(x) = 0 \iff x + 2 = 0 \ \text{ou} \ x + 8 = 0$$

$$\boxed{x = -8 \text{ est l'autre antécédent de } 0}$$

Les deux antécédents de 0 par $f$ sont −2 et −8.

## Exercice 5 (20 points) — Deux triangles équilatéraux et programmes de tracé

Le quadrilatère ABCD est constitué de deux triangles équilatéraux de côté 5 cm, ABC et ACD, situés de part et d'autre de leur côté commun [AC]. Échelle des programmes : 10 pas représentent 1 cm dans la réalité.

### Q1a — Reproduire le quadrilatère ABCD en vraie grandeur
#### Solution

**Programme de construction** : tracer un segment [AC] de 5 cm ; construire d'un côté de (AC) le triangle équilatéral ABC (au compas : arcs de rayon 5 cm centrés en A et en C, dont l'intersection est B) ; construire de l'autre côté de (AC) le triangle équilatéral ACD (mêmes arcs, seconde intersection D) ; relier A, B, C, D dans cet ordre.

### Q1b — Nature du quadrilatère ABCD
#### Solution

Les deux triangles équilatéraux donnent $AB = BC = AC = 5$ cm et $AC = CD = DA = 5$ cm.

Les quatre côtés du quadrilatère mesurent donc 5 cm :

$$\boxed{\text{les quatre côtés mesurent } 5\ \text{cm}}$$

**ABCD est un losange** ; ses angles valent 60° en B et D, et 120° en A et C.

### Q1c — Démontrer que l'angle BCD mesure 120°
#### Solution

Le triangle ABC est équilatéral, donc $\widehat{BCA} = 60°$ ; le triangle ACD est équilatéral, donc $\widehat{ACD} = 60°$. La diagonale [AC] est intérieure au quadrilatère, donc la demi-droite [CA) partage l'angle $\widehat{BCD}$ en deux :

$$\widehat{BCD} = \widehat{BCA} + \widehat{ACD}$$

$$\widehat{BCD} = 60° + 60°$$

$$\boxed{\widehat{BCD} = 120°}$$

### Q2 — Compléter les lignes 5 et 6 du bloc « Motif »
#### Solution

**Échelle** : 10 pas du programme représentent 1 cm, donc un côté de 5 cm représente

$$5\ \text{cm} \times 10 = 50\ \text{pas}$$

**Règle de tracé** : pour tracer le quadrilatère, chaque côté se trace par « avancer de 50 pas » ; à chaque sommet, on tourne de l'angle extérieur, c'est-à-dire $180° - \text{(angle intérieur)}$ : 120° aux sommets B et D (angle intérieur 60°), et 60° aux sommets A et C (angle intérieur 120°).

Les valeurs déductibles pour compléter les lignes 5 et 6 sont donc :

$$\boxed{\text{« avancer de } 50 \text{ pas »} \quad \text{et} \quad \text{« tourner de } 60° \text{ ou } 120° \text{ selon le sommet »}}$$

**Limite** : le listing du programme est une image non lisible dans l'extraction texte ; l'affectation exacte des valeurs 50 pas, 60° et 120° aux lignes 5 et 6 dépend de la place de chaque instruction dans le bloc. Seules les valeurs déductibles du texte (échelle, côté de 5 cm, angles du losange) sont données ici (limite signalée dans la revue).

### Q3 — Associer chaque programme A, B, C à la figure tracée
#### Solution

**Méthode** : pour chaque programme, lire la structure « répéter $n$ fois : avancer de $L$ pas ; tourner de $a$ degrés ». Le tracé est un polygone de $n$ côtés de longueur $L$ pas (soit $\frac{L}{10}$ cm), parcouru en tournant à chaque sommet de l'angle extérieur $a$, avec $n \times a = 360°$. On reconnaît ainsi :

- $n = 3$ et $a = 120°$ : triangle équilatéral ;
- $n = 4$ et $a = 90°$ : carré ;
- $n = 6$ et $a = 60°$ : hexagone régulier.

Il suffit ensuite de compter les côtés et de mesurer la longueur des côtés de chaque figure 1, 2 et 3 pour conclure par « le programme … permet de tracer la figure … ».

**Limite** : les trois programmes et les trois figures sont des images non lisibles dans l'extraction texte ; la correspondance programme ↔ figure ne peut pas être lue dans le texte et n'est pas inventée ici (limite signalée dans la revue).

## Bilan

- **Exercice 1** : affirmations 1 et 2 **fausses** (260 = 2² × 5 × 13 car 4 n'est pas premier ; $\frac{8}{15} < \frac{3}{5}$), affirmations 3, 4 et 5 **vraies** (x = −1,4 ; volume de la pile ≈ 6 cm³ arrondi à l'unité ; 5 m/s = 18 km/h > 17 km/h).
- **Exercice 2** : BG = 60 m, CG = 90 m, GF = 120 m (Thalès), aire de CGF = 5 400 m², temps pour CGF = 45 min (proportionnalité), longueur de clôture = périmètre de ABC = 600 m (Pythagore : AC = 250 m).
- **Exercice 3** : production maximale le samedi (405 kWh), étendue 83 kWh, moyenne 367 kWh, gain de la revente ≈ 30,83 € ; pente du toit : méthode de l'angle $\widehat{OLV}$ (rapport trigonométrique des côtés du schéma, arctan en degrés), « oui » si l'angle est compris entre 30° et 35°.
- **Exercice 4** : f(6) = 112 ; formule du tableur `=B1*B1+10*B1+16` ; antécédent de 0 lu dans le tableau : −2 ; factorisation f(x) = (x + 2)(x + 8) ; autre antécédent de 0 : −8.
- **Exercice 5** : ABCD est un losange de côté 5 cm, $\widehat{BCD} = 120°$ (deux angles de 60°) ; échelle Scratch : 5 cm = 50 pas, rotations de 60° ou 120° selon les sommets ; appariement programmes/figures par lecture du nombre d'itérations et de l'angle de rotation.
- **Limites de la source** : extraction texte sans OCR — le schéma en coupe du hangar (exercice 3, Q3), le listing du bloc « Motif » (exercice 5, Q2) et les programmes/figures de la Q3 de l'exercice 5 sont des images ; pour ces questions, la méthode est donnée, les réponses déductibles du texte sont indiquées, et aucune valeur lisible seulement sur une image n'est inventée (détail dans la revue).
