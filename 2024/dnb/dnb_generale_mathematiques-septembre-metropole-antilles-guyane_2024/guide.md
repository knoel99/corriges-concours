# DNB Générale — Mathématiques (septembre) — Métropole — Antilles-Guyane 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a80b17cad1172f2ea0648cfaf6a54784c1e6fe4#diff-082265980b4769f9edd7bdcdab31543dc9c0c6af3bccabfda12176d91be0feb0) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet commun Métropole — Antilles-Guyane (24GENMATMEAG3) : 7 pages, durée 2 h 00, barème sur 100 points, **cinq exercices indépendants de 20 points** que le candidat peut traiter dans l'ordre de son choix. L'usage de la calculatrice avec mode examen actif est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; le dictionnaire est interdit. Toutes les réponses doivent être justifiées, et toute trace de recherche est prise en compte dans la notation.

**Thèmes et notions du programme mobilisées** :

- **Exercice 1** — cinq affirmations vraies ou fausses : arithmétique (décomposition en produit de facteurs premiers), probabilités à une épreuve (effectif favorable sur effectif total), équation du premier degré, volume du cylindre, conversion d'unités de vitesse (m/s ↔ km/h) ;
- **Exercice 2** — géométrie plane dans un triangle rectangle : bandes parallèles et théorème de Thalès, aires (triangle rectangle, quadrilatère), proportionnalité du temps à la surface, théorème de Pythagore pour le périmètre ;
- **Exercice 3** — statistiques d'une série de 7 valeurs (maximum, minimum, étendue, moyenne), pourcentage d'une quantité, tarif en centimes d'euro, trigonométrie de la pente d'un toit (angle avec l'horizontale) ;
- **Exercice 4** — fonction $f$ définie par $f(x) = x^2 + 10x + 16$ : image par substitution, formule de tableur (références relatives, étirement), lecture d'un tableau d'images, factorisation (double distributivité), antécédents de 0 (produit nul) ;
- **Exercice 5** — géométrie (deux triangles équilatéraux, losange, angle de 120°) puis algorithmique visuelle type Scratch (bloc « répéter », « avancer de … pas », « tourner de … degrés », échelle pas/cm).

**Difficulté et gestion du temps** : 2 h pour 5 exercices, soit environ 20 à 24 minutes par exercice. Aucun exercice n'est bloquant. Commencer par l'exercice 1 (affirmations rapides) et par les premières questions de chaque exercice. **Questions abordables à ne pas laisser passer** : l'exercice 1 en entier, l'exercice 2 Q1 à Q3, l'exercice 3 Q1 et Q2, l'exercice 4 Q1 à Q3, l'exercice 5 Q1b et Q1c. Les questions appuyées sur des figures (exercice 3 Q3, exercice 5 Q2 et Q3) demandent de lire attentivement le schéma ou le listing avant de calculer.

## Exercice 1 (20 points) — Cinq affirmations

**Rappel de cours.** Un nombre premier est un entier naturel qui admet exactement deux diviseurs distincts, 1 et lui-même (2 est le seul nombre premier pair ; 1 n'est pas premier). La probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$ dans une situation d'équiprobabilité. Pour résoudre une équation du premier degré, on regroupe les termes en $x$ d'un côté et les constantes de l'autre.

Le volume d'un cylindre de rayon $R$ et de hauteur $h$ est $V = \pi R^2 h$ (attention : $R$ est le rayon, la moitié du diamètre). Enfin, $1\ \text{m/s} = 3{,}6\ \text{km/h}$.

### Q1 — Affirmation 1 : la décomposition de 260 en produit de facteurs premiers est 4 × 5 × 13
> [!INDICATION]
> Un « produit de facteurs premiers » n'utilise que des nombres premiers : 4 est-il un nombre premier ?

> [!INDICATION]
> Si l'un des facteurs proposés n'est pas premier, décomposez-le à son tour.

#### Solution
4 n'est pas un nombre premier (4 = 2 × 2). Décomposons 260 en divisant par les nombres premiers successifs :

$$260 = 2 \times 130$$

$$260 = 2 \times 2 \times 65$$

$$\boxed{260 = 2^2 \times 5 \times 13}$$

**L'affirmation est fausse** : 4 × 5 × 13 vaut bien 260, mais 4 n'est pas un facteur premier.

> [!METHODE]
> Pour décomposer un entier supérieur ou égal à 2, essayez les nombres premiers dans l'ordre (2, 3, 5, 7, 11…). Divisez par chacun autant de fois que possible, jusqu'à obtenir 1. Le produit des diviseurs utilisés donne la décomposition.

### Q2 — Affirmation 2 : probabilité d'une boule rouge contre lettre C
> [!INDICATION]
> Dénombrez les boules de chaque urne (effectif total) et écrivez la probabilité de chaque événement.

> [!INDICATION]
> Pour comparer $\frac{8}{15}$ et $\frac{3}{5}$, ramenez les deux fractions au même dénominateur.

#### Solution
Urne des couleurs : 3 + 4 + 8 = 15 boules au total, donc

$$P(\text{rouge}) = \frac{8}{15}$$

Urne des lettres : 1 + 1 + 3 = 5 boules au total, donc

$$P(\text{C}) = \frac{3}{5}$$

$$P(\text{C}) = \frac{9}{15}$$

Or $\frac{8}{15} < \frac{9}{15}$, donc

$$\boxed{P(\text{rouge}) < P(\text{C})}$$

**L'affirmation est fausse** : la probabilité d'obtenir une boule rouge est inférieure à celle d'obtenir la lettre C.

> [!PIEGE]
> Les deux urnes n'ont pas le même nombre de boules : on ne compare jamais les numérateurs 8 et 3 directement, il faut passer par les probabilités (fractions de dénominateurs différents).

### Q3 — Affirmation 3 : la solution de 7x + 5 = 2x − 2 est −1,4
> [!INDICATION]
> Isolez $x$ : regroupez les termes en $x$ à gauche et les constantes à droite, puis divisez par le coefficient de $x$.

> [!INDICATION]
> Convertissez la fraction obtenue en nombre décimal pour la comparer à −1,4.

#### Solution

$$7x + 5 = 2x - 2$$

On soustrait $2x$ puis 5 aux deux membres de l'équation.

$$5x = -7$$

$$x = -\frac{7}{5}$$

$$\boxed{x = -1{,}4}$$

**L'affirmation est vraie** : −1,4 est bien l'unique solution de l'équation. (Vérification : $7 \times (-1{,}4) + 5 = -4{,}8$ et $2 \times (-1{,}4) - 2 = -4{,}8$.)

### Q4 — Affirmation 4 : volume arrondi à l'unité de la pile de 10 pièces
> [!INDICATION]
> La pile des 10 pièces forme un seul cylindre : quel est son rayon (attention au diamètre donné) et sa hauteur totale ?

> [!INDICATION]
> Appliquez $V = \pi R^2 h$, puis arrondissez le résultat à l'unité.

#### Solution
L'empilement des 10 pièces forme un cylindre de rayon $R = \frac{1{,}9}{2} = 0{,}95$ cm et de hauteur $h = 10 \times 0{,}2 = 2$ cm. Avec la formule rappelée $V = \pi R^2 h$ :

$$V = \pi \times 0{,}95^2 \times 2$$

$$V = 1{,}805\pi$$

$$V \approx 5{,}67\ \text{cm}^3$$

Arrondi à l'unité :

$$\boxed{V \approx 6\ \text{cm}^3}$$

**L'affirmation est vraie**.

> [!PIEGE]
> Le sujet donne le diamètre (1,9 cm) : le rayon vaut 0,95 cm, pas 1,9 cm. Avec 1,9 comme rayon, on trouverait un volume quatre fois trop grand.

### Q5 — Affirmation 5 : l'éléphant de 5 m/s contre le cochon de 17 km/h
> [!INDICATION]
> Les deux vitesses ne sont pas dans la même unité : convertissez-les toutes les deux en km/h (ou toutes les deux en m/s).

> [!INDICATION]
> Rappelez-vous que $1\ \text{m/s} = 3{,}6\ \text{km/h}$ ; multipliez la vitesse en m/s par 3,6.

#### Solution
$1\ \text{m/s} = 3{,}6\ \text{km/h}$ (car $1\ \text{m} = 10^{-3}\ \text{km}$ et $1\ \text{s} = \frac{1}{3600}\ \text{h}$), donc

$$5\ \text{m/s} = 5 \times 3{,}6\ \text{km/h}$$

$$5\ \text{m/s} = 18\ \text{km/h}$$

$$\boxed{18\ \text{km/h} > 17\ \text{km/h}}$$

**L'affirmation est vraie** : l'éléphant (18 km/h) est plus rapide que le cochon (17 km/h).

> [!METHODE]
> Pour comparer des vitesses (ou des durées, des prix au kilo…) exprimées dans des unités différentes, on convertit d'abord dans une unité commune. Pour passer des m/s aux km/h, on multiplie la valeur numérique par 3,6. Dans l'autre sens, on la divise par 3,6.

## Exercice 2 (20 points) — Moisson d'un champ triangulaire

**Rappel de cours.** Théorème de Thalès : dans un triangle ABC, si M ∈ [AB] et N ∈ [AC] avec (MN) ∥ (BC), alors $\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$. Ici, les bandes étant parallèles à (AB), on applique Thalès avec les points sur [CB] et [CA]. Aire d'un triangle rectangle : la moitié du produit des longueurs des deux côtés de l'angle droit. Théorème de Pythagore : dans un triangle rectangle en B, $AC^2 = AB^2 + BC^2$. Proportionnalité : si une quantité $y$ est proportionnelle à une quantité $x$ (rapport constant), on écrit $\frac{y_1}{x_1} = \frac{y_2}{x_2}$ et l'on fait un produit en croix.

Données : ABC rectangle en B, AB = 200 m, BC = 150 m ; bandes de 12 m parallèles à (AB), donc perpendiculaires à (BC) puisque l'angle B est droit ; après 5 passages, quadrilatère moissonné ABGF avec G sur [BC] et (GF) ∥ (AB).

### Q1a — Montrer que BG = 60 m
> [!INDICATION]
> Les 5 passages sont jointifs : quelle largeur chacun, mesurée le long de [BC] ? Multipliez.

#### Solution
Chaque passage coupe une bande de 12 m de large, mesurée perpendiculairement à (AB), donc le long de [BC]. Après 5 passages :

$$BG = 5 \times 12$$

$$\boxed{BG = 60\ \text{m}}$$

### Q1b — En déduire que CG = 90 m
> [!INDICATION]
> G est sur le segment [BC] : exprimez CG à l'aide de CB et BG.

#### Solution

$$CG = CB - BG$$

$$CG = 150 - 60$$

$$\boxed{CG = 90\ \text{m}}$$

### Q2 — Démontrer que GF = 120 m
> [!INDICATION]
> Les droites (GF) et (AB) sont parallèles : appliquez le théorème de Thalès dans le triangle ABC (points C, G, B alignés et C, F, A alignés).

> [!INDICATION]
> Écrivez $\frac{CG}{CB} = \frac{GF}{AB}$, puis isolez GF.

#### Solution
Dans le triangle ABC, G ∈ [CB], F ∈ [CA] et (GF) ∥ (AB) : d'après le théorème de Thalès,

$$\frac{CG}{CB} = \frac{GF}{BA}$$

donc

$$GF = AB \times \frac{CG}{CB}$$

$$GF = 200 \times \frac{90}{150}$$

$$GF = 200 \times \frac{3}{5}$$

$$\boxed{GF = 120\ \text{m}}$$

> [!METHODE]
> Dès qu'une droite est parallèle à un côté d'un triangle et coupe les deux autres côtés, penser « Thalès » : les rapports de longueurs le long des deux côtés sont égaux, ce qui donne la longueur inconnue.

### Q3a — Aire du triangle rectangle CGF
> [!INDICATION]
> Quel est l'angle en G dans le triangle CGF ? (pensez au parallélisme et à l'angle droit en B). L'aire d'un triangle rectangle est $\frac{\text{produit des deux côtés de l'angle droit}}{2}$.

#### Solution
(GF) ∥ (AB) et (AB) ⊥ (BC), donc (GF) ⊥ (BC) : le triangle CGF est rectangle en G. Son aire vaut

$$\mathcal{A}_{CGF} = \frac{CG \times GF}{2}$$

$$\mathcal{A}_{CGF} = \frac{90 \times 120}{2}$$

$$\boxed{\mathcal{A}_{CGF} = 5\,400\ \text{m}^2}$$

### Q3b — Temps de travail pour moissonner la partie restante CGF
> [!INDICATION]
> Le temps est proportionnel à la surface : écrivez l'égalité des rapports « temps / surface » pour ABGF et pour CGF, puis produit en croix.

#### Solution
9 600 m² demandent 80 min ; la partie CGF mesure 5 400 m². Par proportionnalité :

$$t = 80 \times \frac{5\,400}{9\,600}$$

$$t = 80 \times \frac{9}{16}$$

$$\boxed{t = 45\ \text{min}}$$

Il faut **45 minutes** pour moissonner la partie restante CGF.

> [!PIEGE]
> Ne pas inverser le rapport : c'est $\frac{t}{80} = \frac{5\,400}{9\,600}$ (la surface la plus petite prend moins de temps), pas $\frac{t}{80} = \frac{9\,600}{5\,400}$.

### Q4 — Longueur de clôture à acheter pour le champ ABC
> [!INDICATION]
> La clôture longe le pourtour du triangle : il faut AB + BC + AC. Calculez AC avec le théorème de Pythagore (ABC est rectangle en B).

> [!INDICATION]
> $200^2 + 150^2$ : reconnaissez-vous un multiple du triplet (3 ; 4 ; 5) ?

#### Solution
ABC est rectangle en B, donc d'après le théorème de Pythagore :

$$AC^2 = AB^2 + BC^2$$

$$AC^2 = 200^2 + 150^2$$

$$AC^2 = 40\,000 + 22\,500$$

$$AC^2 = 62\,500$$

$$AC = \sqrt{62\,500}$$

$$\boxed{AC = 250\ \text{m}}$$

La longueur de clôture est le périmètre du triangle :

$$P = AB + BC + AC$$

$$P = 200 + 150 + 250$$

$$\boxed{P = 600\ \text{m}}$$

Il faut acheter **600 m de clôture**.

## Exercice 3 (20 points) — Productions des panneaux solaires

**Rappel de cours.** Dans une série statistique : le maximum (resp. minimum) est la plus grande (resp. petite) valeur ; l'étendue est max − min ; la moyenne est $\frac{\text{somme des valeurs}}{\text{effectif}}$. Un pourcentage se traduit par une multiplication : 15 % de $E$ vaut $0{,}15 \times E$. Un tarif en centimes d'euro se convertit en euros en divisant par 100 (8 centimes = 0,08 €).

Dans un triangle rectangle, le sinus d'un angle aigu est le rapport de la longueur du côté opposé à cet angle à celle de l'hypoténuse. La touche $\sin^{-1}$ de la calculatrice en mode degré permet de retrouver l'angle à partir de son sinus.

Série des productions journalières (en kWh) : 381 ; 363 ; 322 ; 329 ; 393 ; 405 ; 376.

### Q1a — Jour de la production la plus grande
> [!INDICATION]
> Parcourez la série valeur par valeur et repérez le maximum.

#### Solution
La plus grande valeur de la série est 405 kWh, atteinte le samedi :

$$\boxed{\text{La production est la plus grande le samedi (405 kWh)}}$$

### Q1b — Étendue des productions
> [!INDICATION]
> L'étendue vaut « maximum − minimum » : repérez d'abord la plus petite valeur de la série.

#### Solution
La plus petite valeur est 322 kWh (mercredi). L'étendue est :

$$\text{étendue} = 405 - 322$$

$$\boxed{\text{étendue} = 83\ \text{kWh}}$$

### Q1c — Production moyenne par jour
> [!INDICATION]
> La moyenne vaut « somme des 7 valeurs ÷ 7 » : additionnez d'abord les 7 productions.

> [!INDICATION]
> La somme vaut 2 569 : divisez par 7.

#### Solution
La somme des 7 productions est :

$$381 + 363 + 322 + 329 + 393 + 405 + 376 = 2\,569\ \text{kWh}$$

La moyenne est la somme divisée par l'effectif 7 :

$$\bar{x} = \frac{2\,569}{7}$$

$$\boxed{\bar{x} = 367\ \text{kWh}}$$

### Q2 — Gain de la revente de 15 % de la production à 8 centimes le kWh
> [!INDICATION]
> Enchaînez trois calculs : production totale de la semaine (Q1c), puis 15 % de cette production, puis gain en multipliant par le tarif en euros.

> [!INDICATION]
> Attention aux unités : 8 centimes = 0,08 € ; le gain s'exprime en euros.

#### Solution
Production totale de la semaine : 2 569 kWh. Part revendue (15 %) :

$$E_{\text{revendue}} = 0{,}15 \times 2\,569$$

$$E_{\text{revendue}} = 385{,}35\ \text{kWh}$$

Tarif : 8 centimes par kWh, soit 0,08 €/kWh. Le gain est :

$$\text{gain} = 385{,}35 \times 0{,}08$$

$$\text{gain} = 30{,}828\ \text{euros}$$

$$\boxed{\text{gain} \approx 30{,}83\ \text{euros}}$$

L'entreprise a gagné environ **30,83 €** pendant ces 7 jours.

> [!PIEGE]
> Ne pas appliquer les 15 % au gain ni oublier de convertir les centimes en euros : 8 centimes = 0,08 €, donc le gain en euros vaut $E_{\text{revendue}} \times 0{,}08$, pas $\times 8$.

### Q3 — Les panneaux ont-ils une production maximale ?
> [!INDICATION]
> La pente du toit est l'angle $\widehat{OLV}$. Repérez l'hypoténuse du triangle OLV et le côté opposé à cet angle. Quelles longueurs donne le schéma ?

> [!INDICATION]
> Utilisez le sinus pour calculer l'angle en degrés, puis comparez-le aux deux bornes de l'intervalle indiqué.

#### Solution
La pente du toit avec l'horizontale est l'angle $\widehat{OLV}$. Dans le triangle OLV rectangle en V, le côté opposé à cet angle est [OV] et l'hypoténuse est [OL]. Le schéma donne $OV = 7$ m et $OL = 13{,}5$ m.

$$\sin(\widehat{OLV}) = \frac{OV}{OL}$$

$$\sin(\widehat{OLV}) = \frac{7}{13{,}5}$$

Avec la touche $\sin^{-1}$ de la calculatrice en mode degré, on obtient

$$\boxed{\widehat{OLV} \approx 31{,}2^\circ}$$

**Oui, les panneaux ont une production maximale** d'après le critère de l'énoncé, car cet angle est compris entre 30° et 35°.

> [!METHODE]
> Pour choisir entre sinus, cosinus et tangente, repérez les deux côtés dont vous connaissez les longueurs par rapport à l'angle cherché. Ici, la distance horizontale LV est inconnue.

## Exercice 4 (20 points) — La fonction f définie par f(x) = x² + 10x + 16

**Rappel de cours.** L'image d'un nombre $x$ par $f$ s'obtient en remplaçant $x$ par ce nombre dans l'expression de $f(x)$. Dans un tableur, une référence relative (`B1`) se décale lorsqu'on étire la formule (B1 → C1 → D1…), tandis qu'une valeur écrite en dur ne change pas. Un antécédent de 0 est un nombre $x$ tel que $f(x) = 0$. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul.

### Q1 — Vérifier que l'image de 6 est 112
> [!INDICATION]
> Remplacez $x$ par 6 dans $x^2 + 10x + 16$ et calculez étape par étape.

#### Solution

$$f(6) = 6^2 + 10 \times 6 + 16$$

$$f(6) = 36 + 60 + 16$$

$$\boxed{f(6) = 112}$$

L'image de 6 par $f$ est bien 112.

### Q2a — Formule saisie dans la cellule B2 puis étirée vers la droite
> [!INDICATION]
> La formule doit être « relative » (références de cellules, pas de valeurs figées) et calculer l'image du nombre situé dans la même colonne, en ligne 1.

> [!INDICATION]
> Écartez la formule écrite avec des nombres en dur et celle qui contient x ; entre les deux formules avec références de cellules, choisissez celle qui pointe sur la cellule juste au-dessus de B2, pour rester valide quand on étire vers la droite.

#### Solution
Le tableau donne les entiers de −4 à 4 en ligne 1 et leurs images en ligne 2. La formule saisie en B2 doit calculer l'image du nombre situé dans la même colonne (cellule B1), avec des références relatives qui se décalent d'une colonne lorsque l'on étire vers la droite (B1 devient C1, D1…) :

$$\boxed{\texttt{=B1*B1+10*B1+16}}$$

Les trois autres formules sont à écarter : `=A1*A1+10*A1+16` pointerait une colonne trop à gauche ; `=(-4)*(-4)+10*(-4)+16` est figée, elle ne changerait pas en étirant ; `=x*x+10*x+16` n'est pas valide car x n'est pas une référence de cellule.

> [!PIEGE]
> En B2, la formule `=A1*A1+10*A1+16` provoquerait une erreur, car A1 contient le texte « x ». En C2, elle deviendrait `=B1*B1+10*B1+16`. De C2 à J2, on obtiendrait donc l'image du nombre de la colonne précédente.

### Q2b — Un antécédent de 0 lu dans le tableau
> [!INDICATION]
> Dans la ligne des images du tableau fourni, repérez 0. Quel nombre lit-on juste au-dessus dans la même colonne ?

#### Solution
Le tableau du sujet donne les images des entiers de −4 à 4 par $f$.

| $x$ | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | −8 | −5 | 0 | 7 | 16 | 27 | 40 | 55 | 72 |

Dans la colonne D, on lit −2 en D1 et 0 en D2, donc $f(-2) = 0$.

$$\boxed{-2 \text{ est un antécédent de } 0 \text{ par } f}$$

### Q3a — Démontrer que f(x) = (x + 2)(x + 8)
> [!INDICATION]
> Développez le produit (x + 2)(x + 8) par double distributivité et comparez avec f(x).

#### Solution
En développant par double distributivité :

$$(x+2)(x+8) = x^2 + 8x + 2x + 16$$

$$(x+2)(x+8) = x^2 + 10x + 16$$

$$\boxed{(x+2)(x+8) = f(x)}$$

### Q3b — Un autre antécédent de 0 par f
> [!INDICATION]
> Utilisez la forme factorisée de Q3a et la règle du produit nul.

> [!INDICATION]
> Le facteur $x + 2$ s'annule pour l'antécédent déjà trouvé dans le tableau. Pour quelle valeur de $x$ le second facteur s'annule-t-il ?

#### Solution
D'après Q3a, $f(x) = (x+2)(x+8)$. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul.

On a donc $f(x) = 0$ si et seulement si $x + 2 = 0$ ou $x + 8 = 0$.

$$\boxed{x = -8 \text{ est l'autre antécédent de } 0}$$

Les deux antécédents de 0 par $f$ sont −2 et −8.

> [!METHODE]
> Règle du produit nul : $A \times B = 0 \iff A = 0$ ou $B = 0$. C'est la méthode standard pour trouver tous les antécédents de 0 d'une fonction donnée sous forme factorisée.

## Exercice 5 (20 points) — Deux triangles équilatéraux et programmes de tracé

**Rappel de cours.** Un triangle équilatéral a ses trois côtés de même longueur et ses trois angles égaux à 60°. Un losange est un quadrilatère dont les quatre côtés ont même longueur. Pour tracer le losange, le lutin tourne à chaque sommet de l'angle extérieur, égal à 180° moins l'angle intérieur. À l'échelle du programme, on multiplie la longueur en centimètres par 10 pour obtenir le nombre de pas.

Le quadrilatère ABCD est constitué de deux triangles équilatéraux de côté 5 cm, ABC et ACD, situés de part et d'autre de leur côté commun [AC]. Échelle des programmes : 10 pas représentent 1 cm dans la réalité.

### Q1a — Reproduire le quadrilatère ABCD en vraie grandeur
> [!INDICATION]
> Deux triangles équilatéraux de côté 5 cm partageant un côté : tracez d'abord le côté commun [AC] de 5 cm, puis les deux triangles de part et d'autre.

> [!INDICATION]
> Au compas : arcs de rayon 5 cm centrés en A et en C ; leurs intersections de part et d'autre de (AC) sont B et D.

#### Solution
**Programme de construction** : tracer un segment [AC] de 5 cm ; construire d'un côté de (AC) le triangle équilatéral ABC (au compas : arcs de rayon 5 cm centrés en A et en C, dont l'intersection est B) ; construire de l'autre côté de (AC) le triangle équilatéral ACD (mêmes arcs, seconde intersection D) ; relier A, B, C, D dans cet ordre. On obtient un quadrilatère dont les quatre côtés mesurent 5 cm.

### Q1b — Nature du quadrilatère ABCD
> [!INDICATION]
> Quelles sont les longueurs des quatre côtés AB, BC, CD, DA ? Un quadrilatère dont les quatre côtés sont égaux s'appelle… ?

#### Solution
Les deux triangles équilatéraux donnent $AB = BC = AC = 5$ cm et $AC = CD = DA = 5$ cm.

Les quatre côtés du quadrilatère mesurent donc 5 cm :

$$\boxed{\text{les quatre côtés mesurent } 5\ \text{cm}}$$

**ABCD est un losange** ; ses angles valent 60° en B et D, et 120° en A et C.

> [!METHODE]
> « Quatre côtés égaux » est la définition du losange : dès que les quatre côtés d'un quadrilatère sont égaux, c'est un losange (ses diagonales sont en outre perpendiculaires).

### Q1c — Démontrer que l'angle BCD mesure 120°
> [!INDICATION]
> Quels sont les deux angles formés en C par la diagonale [AC] et les côtés du losange ? Repérez le triangle équilatéral auquel appartient chacun d'eux.

> [!INDICATION]
> Chaque triangle équilatéral a des angles de 60° : $\widehat{BCD} = \widehat{BCA} + \widehat{ACD}$.

#### Solution
Le triangle ABC est équilatéral, donc $\widehat{BCA} = 60°$ ; le triangle ACD est équilatéral, donc $\widehat{ACD} = 60°$. La diagonale [AC] est intérieure au quadrilatère, donc la demi-droite [CA) partage l'angle $\widehat{BCD}$ en deux :

$$\widehat{BCD} = \widehat{BCA} + \widehat{ACD}$$

$$\widehat{BCD} = 60° + 60°$$

$$\boxed{\widehat{BCD} = 120°}$$

### Q2 — Compléter les lignes 5 et 6 du bloc « Motif »
> [!INDICATION]
> L'échelle est « 10 pas = 1 cm » : convertissez le côté de 5 cm en pas.

> [!INDICATION]
> Suivez le trajet de B vers C puis vers D. La rotation en C est déjà écrite à la ligne 4. Quel angle extérieur faut-il utiliser en D ?

#### Solution
**Échelle** : 10 pas du programme représentent 1 cm, donc un côté de 5 cm représente

$$5\ \text{cm} \times 10\ \text{pas/cm} = 50\ \text{pas}$$

**Règle de tracé** : pour tracer le quadrilatère, chaque côté se trace par « avancer de 50 pas » ; à chaque sommet, on tourne de l'angle extérieur, soit $180° - \text{(angle intérieur)}$ : 120° aux sommets B et D (angle intérieur 60°), et 60° aux sommets A et C (angle intérieur 120°).

En partant de B vers C, le lutin tourne déjà de 60° à gauche en C à la ligne 4. Il trace ensuite [CD] et tourne de 120° à gauche en D. Au second passage dans la boucle, il effectue les mêmes rotations en A puis en B.

- **Ligne 5** — avancer de **50 pas**.
- **Ligne 6** — tourner à gauche de **120 degrés**.

> [!PIEGE]
> Le piège classique est d'écrire « avancer de 5 pas » (confusion cm/pas) : avec 10 pas = 1 cm, 5 cm = 50 pas. De même, on tourne de l'angle extérieur (60° ou 120°), pas de l'angle intérieur.

### Q3 — Associer chaque programme A, B, C à la figure tracée
> [!INDICATION]
> Après avoir tracé un losange, où se trouve le lutin et dans quelle direction regarde-t-il ?

> [!INDICATION]
> Comparez les instructions placées après « Motif » dans chaque boucle. Les losanges ont-ils le même point de départ ? Gardent-ils la même orientation ?

#### Solution
Le bloc « Motif » trace un losange fermé. Le lutin revient au point de départ et retrouve sa direction initiale, car il a tourné de $2 \times (60^\circ + 120^\circ) = 360^\circ$. Chaque programme répète ce bloc cinq fois.

- **Le programme A permet de tracer la figure 2.** Le lutin tourne de 72° après chaque losange sans avancer. Les cinq losanges ont donc un sommet commun.
- **Le programme B permet de tracer la figure 3.** Le lutin tourne de 72° puis avance de 25 pas. Les cinq losanges ont des orientations différentes et leurs points de départ sont décalés autour du centre de la figure.
- **Le programme C permet de tracer la figure 1.** Le lutin avance de 25 pas vers la droite sans tourner. Les losanges, tous de même orientation, se décalent horizontalement d'un demi-côté.

> [!METHODE]
> Distinguez les instructions du bloc « Motif », qui tracent un seul losange, des instructions qui suivent l'appel à ce bloc et placent le lutin pour le tracé suivant.

## Bilan

**Méthodes à retenir** :

- **Exercice 1** : un facteur premier est un nombre premier (4 = 2 × 2 n'en est pas un) ; probabilité = rapport d'effectifs, à comparer sur le même dénominateur ; isoler $x$ dans une équation ; volume du cylindre $V = \pi R^2 h$ avec $R$ = rayon (moitié du diamètre) ; conversion $1\ \text{m/s} = 3{,}6\ \text{km/h}$.
- **Exercice 2** : bandes parallèles à un côté d'un triangle → théorème de Thalès ($\frac{CG}{CB} = \frac{GF}{AB}$) ; aire d'un triangle rectangle = produit des deux petits côtés divisé par 2 ; proportionnalité par produit en croix ; périmètre d'un triangle rectangle = somme des trois côtés, l'hypoténuse se calcule par Pythagore.
- **Exercice 3** : statistiques de base (max, min, étendue, moyenne = somme/effectif) ; pourcentage et tarif (centimes → euros). Le rapport $OV/OL$ donne le sinus de l'angle du toit avec l'horizontale. On compare l'angle obtenu aux bornes de 30° et 35°.
- **Exercice 4** : image par substitution ; tableur : formule relative pointant sur la cellule au-dessus, étirée vers la droite ; lecture de tableau ; factorisation par double distributivité ; antécédents de 0 par la règle du produit nul.
- **Exercice 5** : deux triangles équilatéraux accolés forment un losange (4 côtés égaux), d'angles 60° et 120° ; en Scratch, 10 pas = 1 cm, et l'angle de rotation à chaque sommet est l'angle extérieur ($180°$ − angle intérieur). Après chaque losange, le déplacement du lutin détermine le point de départ du suivant et la rotation détermine son orientation.

**Pré-requis à revoir si besoin** : décomposition en facteurs premiers, calcul littéral et équations du 1er degré, probabilités simples, Thalès et Pythagore, aires, proportionnalité, statistiques (moyenne, étendue), trigonométrie du triangle rectangle, fonctions (image, antécédent, produit nul), bases du tableur et de Scratch.

**Questions classiques transposables à d'autres sujets** : vrai/faux sur les nombres premiers et les probabilités (exercice 1), Thalès dans un triangle avec bandes parallèles (exercice 2 Q2), proportionnalité surface/temps (exercice 2 Q3b), moyenne et pourcentage d'une série (exercice 3), tableur et vérification d'une factorisation (exercice 4), losange de deux triangles équilatéraux et tracé Scratch (exercice 5).
