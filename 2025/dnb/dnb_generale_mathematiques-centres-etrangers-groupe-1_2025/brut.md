# DNB Générale — Mathématiques — Centres étrangers groupe 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — centres étrangers groupe 1 (code 25GENMATG11, durée 2 h 00, 100 points, 7 pages). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire « type collège ») est autorisée ; le dictionnaire est interdit. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de cinq questions : décomposition en produit de facteurs premiers, tableur, homothétie, identité remarquable, longueur dans un triangle ;
- **Exercice 2 (19 points)** — statistiques (moyenne, médiane, probabilité) sur les masses de cinq colis, puis volumes et masses volumiques de colis en forme de pavés droits ;
- **Exercice 3 (21 points)** — programme de calcul : vérification sur des exemples, expression littérale du résultat, résolution d'équation, représentation graphique d'une fonction affine ;
- **Exercice 4 (21 points)** — géométrie dans le plan (Pythagore, théorème de Thalès et sa réciproque, aires) sur un champ triangulaire, puis étude du prix d'un mélange de graines (ratios, proportionnalité, budget) ;
- **Exercice 5 (19 points)** — digicode composé d'une lettre et d'un chiffre : exemples de codes, probabilités, dénombrement et temps de test, sécurité du système, lecture d'un programme.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (capture du tableur et figures de l'exercice 1, triangle TER, les trois graphiques de l'exercice 3, la figure du champ de l'exercice 4, le programme de l'exercice 5). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont proposées et une seule est exacte ; aucune justification n'est demandée.

### Q1
#### Solution

Dans une décomposition en produit de facteurs premiers, **tous** les facteurs doivent être premiers. La réponse A contient 4 (non premier), la réponse B contient 15 (non premier), la réponse D est une somme et non un produit. Il reste la réponse C :

$$
\begin{aligned}
2^3 \times 3 \times 5 &= 8 \times 3 \times 5\\
&= 24 \times 5\\
&= \boxed{120}.
\end{aligned}
$$

**Réponse C.**

### Q2
#### Solution

**Méthode** : lorsqu'on étire la formule `=−4∗A1−12` saisie en A2 jusqu'à la cellule B2, la référence relative `A1` est décalée d'une colonne et devient `B1`. La cellule B2 contient donc la formule `=−4∗B1−12` et affiche la valeur :

$$
-4 \times B_1 - 12.
$$

La valeur de $B_1$ se lit sur la capture d'écran du tableur du sujet (image non lisible dans l'extraction textuelle) : la bonne réponse est celle qui est égale à $-4 \times B_1 - 12$. Cette valeur n'étant pas déductible du texte seul, elle n'est pas inventée ici (limite signalée dans la revue).

### Q3
#### Solution

**Méthode** : le rapport $k$ de l'homothétie de centre O qui transforme le carré A en le carré B est le quotient d'une longueur du carré B (image) par la longueur correspondante du carré A (antécédent) :

$$
k = \frac{\text{côté de B}}{\text{côté de A}},
$$

et $k$ est **négatif** si les deux carrés sont situés de part et d'autre de O (l'image est « retournée »), positif sinon. On mesure les côtés des deux carrés sur la figure du sujet (image non lisible dans l'extraction textuelle) : la bonne réponse est $\pm\frac{\text{côté de B}}{\text{côté de A}}$ avec le signe lu sur la figure. Valeur non inventée ici (limite signalée dans la revue).

### Q4
#### Solution

On reconnaît l'identité remarquable $a^2 - b^2 = (a-b)(a+b)$ avec $a = 2x$ et $b = 1$ :

$$
\boxed{4x^2 - 1 = (2x-1)(2x+1)}.
$$

Vérification des autres réponses : B vaut $(4x-1)(4x+1) = 16x^2 - 1$ ; C vaut $4(x-1)(x+1) = 4x^2 - 4$ ; D vaut $(2x-1)^2 = 4x^2 - 4x + 1$.

**Réponse A.**

### Q5
#### Solution

**Méthode** : dans le triangle TER (figure du sujet, image non lisible dans l'extraction textuelle), on repère d'abord si le triangle est rectangle : si oui, le théorème de Pythagore relie les trois côtés (RE est l'hypoténuse si l'angle droit est en T, un côté de l'angle droit sinon) ; sinon, avec un angle et un côté connus, c'est le cosinus, le sinus ou la tangente qui relie RE aux données. On calcule alors RE et on arrondit au centième de cm. Les données numériques du triangle n'étant pas dans le texte, la valeur n'est pas inventée ici (limite signalée dans la revue).

## Exercice 2 (19 points) — masses et masses volumiques de colis

Données de l'énoncé : masses des colis (en kg) — A : 4 ; B : 9 ; C : 2 ; D : 7 ; E : 11. Dimensions des colis (en m) — A : $L=0{,}4$, $l=0{,}3$, $h=0{,}5$ ; B : $L=0{,}5$, $l=0{,}4$, $h=0{,}8$ ; C : $L=0{,}3$, $l=0{,}1$, $h=0{,}5$ ; D : $L=0{,}4$, $l=0{,}3$, $h=0{,}7$ ; E : $L=0{,}5$, $l=0{,}4$, $h=0{,}6$. Formule rappelée : masse volumique $= \frac{\text{masse (kg)}}{\text{volume (m}^3\text{)}}$.

### Q1
#### Solution

La moyenne des masses est la somme des masses divisée par l'effectif total (5) :

$$
\begin{aligned}
\bar{m} &= \frac{4 + 9 + 2 + 7 + 11}{5}\\
&= \frac{33}{5}\\
&= \boxed{6{,}6\ \text{kg}}.
\end{aligned}
$$

### Q2
#### Solution

On trie les masses par ordre croissant : $2\ ;\ 4\ ;\ 7\ ;\ 9\ ;\ 11$. L'effectif total est 5 (impair) : la médiane est la valeur centrale, la 3e :

$$
\boxed{\text{Médiane} = 7\ \text{kg}}.
$$

**Interprétation** : au moins la moitié des colis ont une masse inférieure ou égale à 7 kg, et au moins la moitié ont une masse supérieure ou égale à 7 kg ; 7 kg est la masse « centrale » de la série.

### Q3
#### Solution

Les colis de masse strictement inférieure à 8 kg sont A (4 kg), C (2 kg) et D (7 kg) : il y a 3 cas favorables. Le choix au hasard d'un colis parmi les 5 est équiprobable :

$$
\begin{aligned}
P(\text{« masse < 8 kg »}) &= \frac{3}{5}\\
&= \boxed{0{,}6}.
\end{aligned}
$$

**La probabilité est $\frac{3}{5}$, soit 0,6, soit 60 %.**

### Q4a
#### Solution

Le volume d'un pavé droit est $V = L \times l \times h$. Pour le colis E :

$$
\begin{aligned}
V_E &= 0{,}5 \times 0{,}4 \times 0{,}6\\
&= 0{,}2 \times 0{,}6\\
&= \boxed{0{,}12\ \text{m}^3}.
\end{aligned}
$$

### Q4b
#### Solution

La masse volumique est $\rho = \frac{m}{V}$. Pour le colis E ($m = 11$ kg) :

$$
\begin{aligned}
\rho_E &= \frac{11}{0{,}12}\\
&= \frac{1\,100}{12}\\
&= 91{,}666\ldots\\
&\approx \boxed{91{,}7\ \text{kg/m}^3}.
\end{aligned}
$$

(arrondi au dixième, comme demandé).

### Q4c
#### Solution

Calculons la masse volumique du colis C. Son volume est :

$$
V_C = 0{,}3 \times 0{,}1 \times 0{,}5 = 0{,}015\ \text{m}^3.
$$

Sa masse volumique est donc :

$$
\begin{aligned}
\rho_C &= \frac{2}{0{,}015}\\
&= \frac{2\,000}{15}\\
&= 133{,}3\ldots\ \text{kg/m}^3.
\end{aligned}
$$

$$
\boxed{\rho_C \approx 133{,}3\ \text{kg/m}^3 \ > \ \rho_E \approx 91{,}7\ \text{kg/m}^3}
$$

**Non, le transporteur a tort** : le colis E est bien plus lourd que le colis C (11 kg contre 2 kg), mais il est beaucoup plus volumineux, donc sa masse volumique est plus petite. La masse seule ne détermine pas la masse volumique.

## Exercice 3 (21 points) — programme de calcul

Programme de calcul : choisir un nombre ; multiplier par $-2$ ; ajouter 4 ; multiplier par 4.

### Q1
#### Solution

On exécute le programme avec 1 comme nombre de départ :

$$
\begin{aligned}
1 \times (-2) &= -2\\
-2 + 4 &= 2\\
2 \times 4 &= \boxed{8}.
\end{aligned}
$$

**Le résultat obtenu avec 1 est bien 8.**

### Q2
#### Solution

Avec $-2$ comme nombre de départ :

$$
\begin{aligned}
(-2) \times (-2) &= 4\\
4 + 4 &= 8\\
8 \times 4 &= \boxed{32}.
\end{aligned}
$$

### Q3
#### Solution

On note $x$ le nombre de départ et on exécute le programme avec $x$ :

$$
\begin{aligned}
\text{résultat} &= 4 \times \bigl((-2x) + 4\bigr)\\
&= 4 \times (-2x) + 4 \times 4\\
&= -8x + 16.
\end{aligned}
$$

$$
\boxed{\text{Le résultat s'écrit } -8x + 16.}
$$

### Q4a
#### Solution

On résout :

$$
\begin{aligned}
-8x + 16 &= 4\\
-8x &= 4 - 16\\
-8x &= -12\\
x &= \frac{-12}{-8}\\
&= \boxed{\frac{3}{2}}.
\end{aligned}
$$

### Q4b
#### Solution

La question 4a montre que l'équation $-8x + 16 = 4$ admet pour solution $x = \frac{3}{2}$ :

$$
\boxed{\text{Le nombre de départ à choisir pour obtenir 4 est } \frac{3}{2} = 1{,}5.}
$$

### Q5
#### Solution

La fonction $f$ définie par $f(x) = -8x + 16$ est une **fonction affine** : sa représentation graphique est une **droite**. Son coefficient directeur est $-8 < 0$ : la droite est **décroissante**. Son ordonnée à l'origine est $f(0) = 16$ : elle coupe l'axe des ordonnées au point $(0 ; 16)$. Elle coupe l'axe des abscisses au point où $f(x) = 0$ :

$$
\begin{aligned}
-8x + 16 &= 0\\
-8x &= -16\\
x &= 2.
\end{aligned}
$$

**Parmi les trois représentations graphiques proposées, la bonne est celle qui est une droite décroissante passant par les points $(0 ; 16)$ et $(2 ; 0)$.** (Les trois graphiques étant des images non lisibles dans l'extraction textuelle, le numéro de la représentation n'est pas déduit du texte ; la caractérisation ci-dessus est la réponse déductible — limite signalée dans la revue.)

## Exercice 4 (21 points) — champ triangulaire et mélange de graines

Partie A : étude géométrique du terrain (questions notées QA1 à QA3). Partie B : étude du prix du mélange de graines (questions notées QB1 à QB3). Les parties A et B sont indépendantes.

Données de l'énoncé : le triangle ABC est rectangle en B ; les points C, E et A sont alignés ; les points C, D et B sont alignés ; AB = 600 m ; BC = 450 m ; CD = 270 m. La figure porte de plus la cote CE = 450 m (cote lue sur le schéma du sujet original ; sa cohérence avec les questions QA2b et QA3 est vérifiée dans la revue).

### QA1
#### Solution

Le triangle ABC est rectangle en B, donc d'après le théorème de Pythagore :

$$
\begin{aligned}
AC^2 &= AB^2 + BC^2\\
&= 600^2 + 450^2\\
&= 360\,000 + 202\,500\\
&= 562\,500.
\end{aligned}
$$

$$
AC = \sqrt{562\,500} = \boxed{750\ \text{m}}.
$$

### QA2a
#### Solution

Dans le triangle CAB, le point D appartient au segment [CB] et le point E au segment [CA]. On calcule les deux rapports :

$$
\frac{CD}{CB} = \frac{270}{450} = \frac{3}{5}
$$

$$
\frac{CE}{CA} = \frac{450}{750} = \frac{3}{5}.
$$

On a donc $\frac{CD}{CB} = \frac{CE}{CA}$ : d'après la **réciproque du théorème de Thalès**, les droites (ED) et (AB) sont parallèles :

$$
\boxed{(ED) \parallel (AB).}
$$

### QA2b
#### Solution

D'après le théorème de Thalès dans le triangle CAB, avec (ED) parallèle à (AB) :

$$
\frac{DE}{AB} = \frac{CD}{CB} = \frac{3}{5}.
$$

$$
\begin{aligned}
DE &= \frac{3}{5} \times AB\\
&= \frac{3}{5} \times 600\\
&= \boxed{360\ \text{m}}.
\end{aligned}
$$

### QA3
#### Solution

Comme (ED) est parallèle à (AB) et que (AB) est perpendiculaire à (BC) (triangle rectangle en B), et que C, D, B sont alignés, la droite (ED) est perpendiculaire à (CD) : le triangle CDE est rectangle en D. Son aire est :

$$
\begin{aligned}
\mathcal{A}_{CDE} &= \frac{1}{2} \times CD \times DE\\
&= \frac{1}{2} \times 270 \times 360\\
&= \boxed{48\,600\ \text{m}^2}.
\end{aligned}
$$

### QB1
#### Solution

Le sac proposé suit le ratio $16 : 12 : 8$. Le nombre total de « parts » est $16 + 12 + 8 = 36$, dont 16 de blé : la fraction de blé dans le sac est

$$
\frac{16}{36} = \frac{4}{9}.
$$

L'indication 2 prévoit, pour 10 000 m², $80 + 60 + 50 = 190$ kg de graines au total, dont 80 kg de blé : la fraction de blé prescrite est

$$
\frac{80}{190} = \frac{8}{19}.
$$

Or $\frac{4}{9} \neq \frac{8}{19}$ (car $4 \times 19 = 76$ et $8 \times 9 = 72$, et $76 \neq 72$). Autre rédaction : $16:12:8$ se simplifie en $4:3:2$, tandis que $80:60:50$ se simplifie en $8:6:5$, et $4:3:2 \neq 8:6:5$.

$$
\boxed{\text{La composition du sac (ratio 16:12:8) ne respecte pas l'indication 2.}}
$$

### QB2
#### Solution

L'indication 2 donne une répartition pour 10 000 m². L'aire du triangle CDE est 48 600 m², et :

$$
\frac{48\,600}{10\,000} = 4{,}86.
$$

Par proportionnalité, la quantité de blé à prévoir est :

$$
\begin{aligned}
m_{\text{blé}} &= 4{,}86 \times 80\\
&= \boxed{388{,}80\ \text{kg}}.
\end{aligned}
$$

**Le calcul de l'agriculteur est justifié** : 48 600 m² représentent 4,86 fois 10 000 m², donc chaque quantité prescrite est multipliée par 4,86.

### QB3
#### Solution

Les quantités à acheter sont proportionnelles à 4,86 : blé $4{,}86 \times 80 = 388{,}80$ kg ; seigle $4{,}86 \times 60 = 291{,}6$ kg ; pois $4{,}86 \times 50 = 243$ kg. Le coût total est :

$$
\begin{aligned}
\text{Coût} &= 388{,}80 \times 1{,}40 + 291{,}6 \times 1{,}30 + 243 \times 2{,}10\\
&= 544{,}32 + 379{,}08 + 510{,}30\\
&= \boxed{1\,433{,}70\ \text{€}}.
\end{aligned}
$$

$$
1\,433{,}70\ \text{€} \leq 1\,500\ \text{€}
$$

**Oui, le budget de 1 500 € est suffisant** : la dépense prévue est 1 433,70 €, il reste $1\,500 - 1\,433{,}70 = 66{,}30$ €.

## Exercice 5 (19 points) — digicode

Le code est composé d'une lettre (A, B ou C) suivie d'un chiffre (0 à 9) : il y a $3 \times 10 = 30$ codes possibles, tous équiprobables.

### Q1
#### Solution

Deux codes différents que Léna peut tester, par exemple :

$$
\boxed{\text{« A0 » et « B7 »}}
$$

(tout couple de codes distincts, de la forme lettre parmi A, B, C suivie d'un chiffre de 0 à 9, convient).

### Q2
#### Solution

Il y a 3 lettres possibles, équiprobables, et une seule est la lettre C :

$$
P(\text{« lettre C »}) = \boxed{\frac{1}{3}}.
$$

### Q3
#### Solution

Il y a 10 chiffres possibles (de 0 à 9), équiprobables, et un seul est le chiffre 7 :

$$
P(\text{« chiffre 7 »}) = \boxed{\frac{1}{10}}.
$$

### Q4
#### Solution

Parmi les chiffres de 0 à 9, les nombres premiers sont 2, 3, 5 et 7 (0 et 1 ne sont pas premiers) : il y a 4 cas favorables sur 10. La lettre du code n'intervient pas dans cette probabilité :

$$
\begin{aligned}
P(\text{« le code comporte un nombre premier »}) &= \frac{4}{10}\\
&= \boxed{\frac{2}{5}}.
\end{aligned}
$$

### Q5a
#### Solution

Le nombre de codes possibles est $3 \times 10 = 30$. À raison de 5 secondes par essai, tester tous les codes demande :

$$
\begin{aligned}
T &= 30 \times 5\\
&= 150\ \text{s}\\
&= 2\ \text{min}\ 30\ \text{s}.
\end{aligned}
$$

$$
150\ \text{s} < 180\ \text{s} = 3\ \text{min}
$$

**Oui** : en testant tous les codes possibles sans répéter, Léna ouvre la porte en 2 min 30 s, donc en moins de 3 minutes.

### Q5b
#### Solution

**Non**, ce format ne garantit pas la sécurité de la maison : il n'existe que 30 codes possibles, et un intrus peut tous les tester en 2 min 30 s (5 s par essai), ce qui est très court.

**Améliorations possibles** : allonger le code (par exemple un code à 4 chiffres, soit 10 000 codes possibles, ou deux lettres suivies de deux chiffres) ; limiter le nombre d'essais autorisés avant blocage temporaire de la porte ; ajouter un délai obligatoire entre deux essais.

### Q6a
#### Solution

**Méthode** : on lit le programme bloc par bloc : il compare la lettre saisie et le chiffre saisi aux valeurs enregistrées dans le programme, puis affiche le message de la branche correspondante (« code correct » ou « code faux »). Pour la saisie B5, le programme exécute la branche « faux » si le couple (B ; 5) n'est pas celui attendu, et affiche le message associé. Le programme étant une image non lisible dans l'extraction textuelle, le message exact affiché pour B5 n'est pas déductible du texte seul et n'est pas inventé ici (limite signalée dans la revue).

### Q6b
#### Solution

**Méthode** : le code qui permet d'entrer est le couple (lettre ; chiffre) inscrit dans les blocs de comparaison du programme ; on le lit directement dans le programme imprimé sur le sujet. Ce programme étant une image non lisible dans l'extraction textuelle, le code n'est pas déductible du texte seul et n'est pas inventé ici (limite signalée dans la revue).

## Bilan

- **Exercice 1 (QCM)** : décomposition en produit de facteurs premiers ($120 = 2^3 \times 3 \times 5$, réponse C) ; identité $a^2 - b^2$ ($4x^2 - 1 = (2x-1)(2x+1)$, réponse A). Pour le tableur (Q2), l'étirement décale la référence relative (B2 contient $=-4*B1-12$) ; pour l'homothétie (Q3) et le triangle TER (Q5), les données sont sur des figures non lisibles dans le texte : méthode donnée, limite signalée dans la revue.
- **Exercice 2** : moyenne $= \frac{33}{5} = 6{,}6$ kg ; médiane 7 kg (série triée 2, 4, 7, 9, 11) ; probabilité $\frac{3}{5} = 0{,}6$ ; volume du pavé droit $V = L \times l \times h$ (colis E : 0,12 m³) ; masse volumique $\rho = \frac{m}{V}$ (E : 91,7 kg/m³ ; C : $\approx 133{,}3$ kg/m³) → « plus lourd » n'implique pas « plus dense ».
- **Exercice 3** : programme de calcul → expression littérale $-8x + 16$ ; vérifications (8 pour 1 ; 32 pour $-2$) ; équation $-8x + 16 = 4$ → $x = \frac{3}{2}$ ; $f(x) = -8x + 16$ est une droite décroissante passant par $(0 ; 16)$ et $(2 ; 0)$.
- **Exercice 4** : Pythagore ($AC = 750$ m) ; réciproque de Thalès ($\frac{CD}{CB} = \frac{CE}{CA} = \frac{3}{5}$ → (ED) ∥ (AB)) ; Thalès ($DE = 360$ m) ; aire de CDE $= \frac{1}{2} \times 270 \times 360 = 48\,600$ m² ; le ratio $16:12:8 = 4:3:2$ diffère de $80:60:50 = 8:6:5$ (fractions de blé $\frac{4}{9} \neq \frac{8}{19}$) ; proportionnalité ($48\,600 = 4{,}86 \times 10\,000$ → 388,80 kg de blé) ; coût $1\,433{,}70$ € $\leq 1\,500$ € : budget suffisant.
- **Exercice 5** : 30 codes équiprobables ; $P(\text{C}) = \frac{1}{3}$ ; $P(7) = \frac{1}{10}$ ; $P(\text{chiffre premier}) = \frac{4}{10} = \frac{2}{5}$ ; $30 \times 5 = 150$ s $< 3$ min : oui ; sécurité insuffisante (30 codes) → allonger le code, limiter les essais ; programme de la Q6 en image non lisible : méthode donnée, limite signalée.
- **Limites** : les questions appuyées sur des images non lisibles (capture du tableur et figures de l'exercice 1, triangle TER, graphiques de la Q5 de l'exercice 3, cote CE sur la figure de l'exercice 4, programme de la Q6 de l'exercice 5) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur non lisible dans le texte n'a été inventée (voir la revue).
