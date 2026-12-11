# DNB Générale — Mathématiques — Asie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — centre Asie (code 25GENMATAA1, durée 2 h 00, 100 points, 7 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (16 points)** — questionnaire à choix multiple (4 questions, une seule proposition exacte, aucune justification demandée) : probabilité dans une urne, pourcentage, statistiques (étendue, médiane, moyenne), expression d'une fonction affine (lecture graphique) ;
- **Exercice 2 (24 points)** — géométrie dans le plan : théorème de Pythagore, triangles semblables et théorème de Thalès, aire d'un triangle rectangle, rapport des aires de triangles semblables ;
- **Exercice 3 (20 points)** — rectangle et carré : périmètres, lecture d'un tableur et formule de cellule, résolution d'une équation (partie A avec $x = 1{,}5$ cm, partie B en littéral) ;
- **Exercice 4 (17 points)** — programmation par blocs avec un lutin : script du motif « triangle équilatéral » de côté 50 pas, choix d'un programme pour un hexagone formé de 6 triangles équilatéraux, bloc « répéter » pour un hexagone régulier (aucune justification attendue) ;
- **Exercice 5 (23 points)** — arithmétique (décompositions en produit de facteurs premiers, PGCD, répartition en lots) puis grandeurs et prix (volumes d'un cylindre et d'un pavé droit, réduction de 15 %).

**23 questions** sont traitées ci-dessous, dans la numérotation de chaque exercice.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (la courbe $C_f$ de la question 4 de l'exercice 1 ; la figure de l'exercice 2 — mais toutes les données utiles de cet exercice figurent en texte ; les scripts, blocs, instructions, programmes et dessins de l'exercice 4). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (16 points) — questionnaire à choix multiple

Pour chaque question, une seule des propositions A, B, C, D est exacte.

### Q1
#### Solution

L'urne contient $4 + 6 + 7 + 3 = 20$ boules, toutes indiscernables au toucher : le tirage d'une boule est équiprobable. La probabilité d'obtenir une boule violette est le quotient de l'effectif des boules violettes par l'effectif total :

$$P(\text{« violette »}) = \frac{\text{effectif des boules violettes}}{\text{effectif total}}$$

$$P(\text{« violette »}) = \frac{6}{20}$$

$$P(\text{« violette »}) = \boxed{\frac{3}{10}}$$

**Réponse C.**

### Q2
#### Solution

Prendre 70 % d'une quantité, c'est en prendre les $\frac{70}{100}$, donc multiplier cette quantité par :

$$\boxed{0{,}70}$$

**Réponse B.**

### Q3
#### Solution

Série ordonnée par ordre croissant : 7 ; 12 ; 13 ; 15 ; 18.

L'étendue vaut $18 - 7 = 11$ (la proposition A, qui annonce 8, est fausse). La médiane d'une série de 5 valeurs est la 3e valeur ordonnée : 13 (la proposition B, qui annonce 12, est fausse). La moyenne vaut :

$$\bar{x} = \frac{7 + 18 + 12 + 13 + 15}{5}$$

$$\bar{x} = \frac{65}{5}$$

$$\bar{x} = \boxed{13}$$

La proposition C (moyenne 53) est fausse. **La réponse D est exacte** : la moyenne de cette série est 13.

### Q4
#### Solution

**Limite de la source** : la courbe $C_f$ est une image non lisible dans l'extraction textuelle ; la lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

**Méthode** : $f$ étant affine, $f(x) = ax + b$ et sa courbe représentative est une droite. On lit sur le graphique $b$, ordonnée à l'origine (intersection de la droite avec l'axe des ordonnées), puis on lit un deuxième point $B(x_B ; y_B)$ de la droite pour calculer le coefficient directeur :

$$a = \frac{y_B - y_A}{x_B - x_A}$$

On confronte ensuite chaque proposition aux valeurs lues (par exemple $f(0) = b$ et $f(1) = a + b$) : seule la proposition dont la droite est $C_f$ convient. La réponse se lit sur le graphique du sujet original (limite signalée dans la revue).

## Exercice 2 (24 points) — géométrie

Données de l'énoncé (la figure est une image non lisible, mais toutes les données figurent en texte) : les points G, C et E sont alignés ; les points F, C et D sont alignés ; les droites (GF) et (DE) sont parallèles ; le triangle CDE est rectangle en D ; $CD = 21{,}6$ cm, $CE = 29{,}1$ cm et $FC = 17{,}2$ cm.

### Q1
#### Solution

Le triangle CDE est rectangle en D, donc [CE] est l'hypoténuse. D'après le théorème de Pythagore, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés :

$$CD^2 + DE^2 = CE^2$$

$$DE^2 = CE^2 - CD^2$$

$$DE^2 = 29{,}1^2 - 21{,}6^2$$

$$DE^2 = 846{,}81 - 466{,}56$$

$$DE^2 = 380{,}25$$

$$DE = \sqrt{380{,}25}$$

$$DE = \boxed{19{,}5\ \text{cm}}$$

### Q2
#### Solution

Le triangle CDE est rectangle en D, donc son aire est la moitié du produit des deux côtés de l'angle droit :

$$\mathcal{A}_{CDE} = \frac{CD \times DE}{2}$$

$$\mathcal{A}_{CDE} = \frac{21{,}6 \times 19{,}5}{2}$$

$$\mathcal{A}_{CDE} = \frac{421{,}2}{2}$$

$$\mathcal{A}_{CDE} = \boxed{210{,}6\ \text{cm}^2}$$

### Q3
#### Solution

Les points G, C, E sont alignés et les points F, C, D sont alignés : les angles $\widehat{GCF}$ et $\widehat{ECD}$ sont opposés par le sommet, donc égaux. Comme (GF) ∥ (DE), les triangles CGF et CED ont leurs angles deux à deux égaux : ils sont semblables (correspondance C ↔ C, G ↔ E, F ↔ D). On en déduit l'égalité des rapports :

$$\frac{GF}{DE} = \frac{CF}{CD}$$

$$GF = DE \times \frac{CF}{CD}$$

$$GF = 19{,}5 \times \frac{17{,}2}{21{,}6}$$

$$GF = \frac{335{,}4}{21{,}6}$$

$$GF \approx \boxed{15{,}5\ \text{cm}}$$

(arrondi au millimètre près : 155 mm, la valeur exacte étant $\frac{335{,}4}{21{,}6} \approx 15{,}5278$ cm).

### Q4
#### Solution

**a.** D'après la Q2, $\mathcal{A}_{CDE} = 210{,}6$ cm². Le logiciel affiche $\mathcal{A}_{ABC} = 23{,}4$ cm², et :

$$\frac{1}{9} \times 210{,}6 = 23{,}4$$

$$\mathcal{A}_{ABC} = 23{,}4\ \text{cm}^2$$

$$\mathcal{A}_{ABC} = \boxed{\frac{1}{9} \times \mathcal{A}_{CDE}}$$

**b.** Les triangles ABC et EDC sont semblables (admis). Le rapport des aires de deux triangles semblables est le carré du rapport de similitude $k$ :

$$k^2 = \frac{\mathcal{A}_{ABC}}{\mathcal{A}_{EDC}}$$

$$k^2 = \frac{1}{9}$$

$$k = \frac{1}{3}$$

La droite (d) est perpendiculaire à (FC) et coupe [FC] en B : le triangle ABC est rectangle en B. Le triangle EDC est rectangle en D. L'angle en C est commun (A appartient à [GC], aligné avec C et E ; B appartient à [FC], aligné avec F, C et D) : dans la similitude, B correspond à D et A correspond à E, donc le côté [AB] correspond au côté [ED]. Ainsi :

$$AB = k \times ED$$

$$AB = \frac{1}{3} \times 19{,}5$$

$$AB = \boxed{6{,}5\ \text{cm}}$$

## Exercice 3 (20 points) — rectangle et carré

Toutes les longueurs sont exprimées en cm. On considère le rectangle ABCD tel que $AD = x$ et $AB = 16 - 2x$, et le carré EFGH tel que $EF = 2x$.

**Partie A — dans cette partie, $x = 1{,}5$ cm.**

### Q1
#### Solution

Le côté du carré EFGH vaut $EF = 2x$, donc son périmètre vaut :

$$P_{EFGH} = 4 \times EF$$

$$P_{EFGH} = 4 \times 2x$$

$$P_{EFGH} = 8x$$

$$P_{EFGH} = 8 \times 1{,}5$$

$$P_{EFGH} = \boxed{12\ \text{cm}}$$

### Q2
#### Solution

$$AB = 16 - 2x$$

$$AB = 16 - 2 \times 1{,}5$$

$$AB = 16 - 3$$

$$AB = \boxed{13\ \text{cm}}$$

### Q3
#### Solution

Construction en vraie grandeur du rectangle ABCD : AB = 13 cm et AD = 1,5 cm. On trace un segment [AB] de 13 cm ; en A et en B, on trace les perpendiculaires à (AB) et on y porte respectivement AD = 1,5 cm et BC = 1,5 cm ; on joint C et D. Le patron obtenu est un rectangle de longueur 13 cm et de largeur 1,5 cm.

### Q4
#### Solution

Le périmètre du rectangle ABCD vaut :

$$P_{ABCD} = 2 \times (AB + AD)$$

$$P_{ABCD} = 2 \times (13 + 1{,}5)$$

$$P_{ABCD} = 2 \times 14{,}5$$

$$P_{ABCD} = 29\ \text{cm}$$

D'après la Q1, le périmètre du carré EFGH vaut 12 cm. Comme $29 \neq 12$ :

$$\boxed{\text{Non, les périmètres de ABCD et de EFGH ne sont pas égaux (29 cm contre 12 cm).}}$$

**Partie B — on cherche pour quelle(s) valeur(s) de $x$ le périmètre du rectangle est égal au périmètre du carré.**

### Q5 — Partie B, question 1 (feuille de calcul)
#### Solution

**a.** En B2, on a $x = 1$ (cellule B1) et le périmètre du carré vaut 8 = 8 × 1 : la formule saisie dans la cellule B2 est :

```text
=8*B1
```

Étendue jusqu'à G2, elle devient successivement `=8*C1`, `=8*D1`, `=8*E1`, `=8*F1`, `=8*G1`.

**b.** Relevons les deux périmètres du tableau :

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Périmètre du carré | 8 | 16 | 24 | 32 | 40 | 48 |
| Périmètre du rectangle | 30 | 28 | 26 | 24 | 22 | 20 |

Pour chaque valeur proposée, les deux périmètres sont différents. À $x = 3$, le périmètre du carré (24) est inférieur à celui du rectangle (26) ; à $x = 4$, c'est l'inverse (32 > 24) :

$$\boxed{\text{Non : le tableau ne donne aucune valeur exacte ; il permet seulement de situer la solution entre 3 et 4.}}$$

### Q6 — Partie B, question 2 (équation)
#### Solution

**a.** Le périmètre du rectangle ABCD vaut :

$$P_{ABCD} = 2 \times (AD + AB)$$

$$P_{ABCD} = 2 \times (x + 16 - 2x)$$

$$P_{ABCD} = 2 \times (16 - x)$$

$$P_{ABCD} = 32 - 2x$$

$$P_{ABCD} = \boxed{-2x + 32}$$

**b.** Les périmètres sont égaux lorsque :

$$8x = -2x + 32$$

$$10x = 32$$

$$x = \frac{32}{10}$$

$$x = \boxed{3{,}2\ \text{cm}}$$

Vérification : périmètre du carré = $8 \times 3{,}2 = 25{,}6$ cm ; périmètre du rectangle = $-2 \times 3{,}2 + 32 = 25{,}6$ cm.

## Exercice 4 (17 points) — programmation par blocs (lutin)

Aucune justification n'est attendue. Rappel de l'énoncé : le bloc d'orientation (image) fait se diriger le lutin vers la droite.

**Limite de la source** : les scripts, blocs, instructions, programmes et dessins de cet exercice sont des images non lisibles dans l'extraction textuelle. Le contenu géométrique (côtés et angles) est déduit de l'énoncé ; la disposition exacte des blocs ne l'est pas (limite signalée dans la revue).

**Partie A — hexagone formé de 6 triangles équilatéraux.**

### Q1 — Partie A, question 1 (script du motif « triangle équilatéral »)
#### Solution

Pour dessiner un triangle équilatéral de côté 50 pas, le lutin doit avancer de 50 pas trois fois en tournant à chaque sommet de l'angle extérieur du triangle équilatéral, soit $180° - 60° = 120°$. Les lignes 2, 3 et 4 à compléter (la ligne 1 est donnée) sont donc :

```text
répéter 3 fois
    avancer de 50 pas
    tourner de 120 degrés
fin
```

### Q2 — Partie A, question 2 (choix du programme)
#### Solution

**Méthode** : exécuter chaque programme pas à pas et comparer le dessin obtenu à la figure visée. La figure visée est formée de 6 triangles équilatéraux assemblés autour d'un centre : il faut donc répéter **6 fois** le motif « triangle équilatéral » de la Q1, en tournant de **60°** entre deux motifs (car $360° \div 6 = 60°$). Un programme qui se contenterait de répéter « avancer de 50 pas ; tourner de 60° » ne tracerait que le contour de l'hexagone, sans les 6 triangles intérieurs.

**Limite** : les blocs des programmes A et B et les deux dessins obtenus sont des images non lisibles dans l'extraction textuelle ; la lettre (A ou B) du programme qui convient se lit sur le sujet original et n'est pas inventée ici (limite signalée dans la revue).

**Partie B — hexagone régulier de 50 pas de côté.**

### Q3 — Partie B (bloc « répéter » à compléter)
#### Solution

Pour tracer un hexagone régulier de côté 50 pas, le lutin avance de 50 pas et tourne de l'angle extérieur de l'hexagone régulier, soit $\frac{360°}{6} = 60°$, puis recommence ; il faut 6 côtés. Le bloc « répéter » complété s'écrit donc :

```text
répéter 6 fois
    avancer de 50 pas
    tourner de 60 degrés
fin
```

- **A = 6** ;
- les deux instructions choisies parmi les six proposées sont **« avancer de 50 pas »** et **« tourner de 60 degrés »** (toujours dans le même sens).

## Exercice 5 (23 points) — lots de poissons et aquariums

**Partie A — 650 poissons reçus (350 de type A et 300 de type B), à répartir en lots identiques.**

### Q1
#### Solution

Testons chaque proposition (une décomposition en produit de facteurs premiers ne doit contenir que des nombres premiers) :

- Proposition 1 : $2^2 \times 5 \times 15$ — 15 n'est pas premier : non.
- Proposition 2 : $2 \times 2 \times 3 \times 25$ — 25 n'est pas premier : non.
- Proposition 3 : $2^2 \times 3 \times 5^2 = 300$ — tous les facteurs sont premiers : oui.

$$\boxed{\text{Proposition 3 : } 300 = 2^2 \times 3 \times 5^2}$$

### Q2
#### Solution

$$350 = 2 \times 175$$

$$350 = 2 \times 5 \times 35$$

$$350 = 2 \times 5 \times 5 \times 7$$

$$\boxed{350 = 2 \times 5^2 \times 7}$$

### Q3
#### Solution

Le nombre de lots doit diviser à la fois 350 et 300 (autant de poissons de chaque type dans chaque lot, et tous les poissons répartis). Le nombre maximal de lots est donc le PGCD de 350 et 300. D'après les décompositions des Q1 et Q2 :

$$350 = 2 \times 5^2 \times 7$$

$$300 = 2^2 \times 3 \times 5^2$$

Les facteurs premiers communs sont 2 et 5, avec les plus petits exposants :

$$\text{PGCD}(350, 300) = 2 \times 5^2$$

$$\text{PGCD}(350, 300) = \boxed{50}$$

**Le nombre maximal de lots est 50.**

### Q4
#### Solution

Avec 50 lots, chaque lot contient :

$$\frac{350}{50} = 7\ \text{poissons de type A}$$

$$\frac{300}{50} = 6\ \text{poissons de type B}$$

**Chaque lot contient $\boxed{7}$ poissons de type A et $\boxed{6}$ poissons de type B.**

**Partie B — poissons combattants.**

### Q5 — Partie B, question 1 (choix de l'aquarium)
#### Solution

Il faut au moins 15 L d'eau ; l'aquarium est rempli aux $\frac{4}{5}$ de sa hauteur. Rappel : 1 dm³ = 1 L.

**Aquarium 1 (cylindre)** : diamètre de la base 30 cm, donc rayon $r = 15$ cm ; hauteur 25 cm.

$$V_{\text{total}} = \pi \times r^2 \times h$$

$$V_{\text{total}} = \pi \times 15^2 \times 25$$

$$V_{\text{total}} = 5\,625\pi\ \text{cm}^3$$

$$V_{\text{eau}} = \frac{4}{5} \times V_{\text{total}}$$

$$V_{\text{eau}} = 4\,500\pi\ \text{cm}^3$$

$$V_{\text{eau}} \approx 14\,137\ \text{cm}^3$$

$$V_{\text{eau}} \approx 14{,}1\ \text{L}$$

Comme $14{,}1 < 15$ : l'aquarium 1 ne convient pas.

**Aquarium 2 (pavé droit)** : 28 cm × 28 cm × 30 cm.

$$V_{\text{total}} = 28 \times 28 \times 30$$

$$V_{\text{total}} = 23\,520\ \text{cm}^3$$

$$V_{\text{eau}} = \frac{4}{5} \times 23\,520$$

$$V_{\text{eau}} = 18\,816\ \text{cm}^3$$

$$V_{\text{eau}} = 18{,}816\ \text{L}$$

Comme $18{,}8 \geq 15$ : **c'est l'aquarium 2 qu'il faut choisir**.

$$\boxed{\text{Aquarium 2 (environ 18,8 L d'eau ; l'aquarium 1 ne donne que } 4\,500\pi\ \text{cm}^3 \approx 14{,}1\ \text{L} < 15\ \text{L)}}$$

### Q6 — Partie B, question 2 (prix payé)
#### Solution

Le prix total avant réduction vaut $15 + 40 = 55$ €. Une réduction de 15 % signifie que l'on paie 85 % du prix total, c'est-à-dire que l'on multiplie par le coefficient $1 - \frac{15}{100} = 0{,}85$ :

$$\text{Prix payé} = 55 \times 0{,}85$$

$$\text{Prix payé} = \boxed{46{,}75\ \text{€}}$$

**La famille va payer 46,75 €.**

## Bilan

- **Exercice 1 (QCM)** : probabilité = effectif favorable / effectif total (ici $\frac{6}{20} = \frac{3}{10}$, réponse C) ; 70 % = × 0,70 (réponse B) ; série 7 ; 18 ; 12 ; 13 ; 15 : étendue 11, médiane 13, moyenne 13 (réponse D) ; fonction affine : $b$ se lit à l'origine, $a$ entre deux points de la droite (courbe en image non lisible — méthode donnée, lettre non inventée).
- **Exercice 2** : Pythagore dans CDE rectangle en D : $DE = 19{,}5$ cm ; aire de CDE : $210{,}6$ cm² ; triangles CGF et CED semblables ((GF) ∥ (DE), angle en C opposé par le sommet), d'où $GF \approx 15{,}5$ cm au mm près ; $\mathcal{A}_{ABC} = 23{,}4$ cm², soit le neuvième de l'aire de CDE ; similitude ABC ~ EDC de rapport $k = \frac{1}{3}$, d'où $AB = 6{,}5$ cm.
- **Exercice 3** : périmètre du carré = $8x$ ; périmètre du rectangle = $-2x + 32$ ; pour $x = 1{,}5$ : 12 cm, AB = 13 cm, périmètres 12 cm et 29 cm (non égaux) ; formule de cellule `=8*B1` ; le tableau ne fournit pas de valeur exacte (solution entre 3 et 4) ; équation $8x = -2x + 32$, solution **$x = 3{,}2$ cm**.
- **Exercice 4** : triangle équilatéral de côté 50 pas = répéter 3 fois { avancer de 50 pas ; tourner de 120° } ; hexagone de 6 triangles = motif répété 6 fois avec 60° entre deux motifs (lettre A/B du programme en image non lisible — critère structural donné) ; hexagone régulier de côté 50 pas = répéter 6 fois { avancer de 50 pas ; tourner de 60° } (A = 6).
- **Exercice 5** : 300 = $2^2 \times 3 \times 5^2$ (proposition 3) ; 350 = $2 \times 5^2 \times 7$ ; PGCD(350, 300) = 50 lots de 7 poissons de type A et 6 de type B ; aquarium 2 (pavé 28 × 28 × 30 cm rempli aux 4/5 : 18,816 L ≥ 15 L) contre aquarium 1 (cylindre de rayon 15 cm et hauteur 25 cm rempli aux 4/5 : $4\,500\pi$ cm³ ≈ 14,1 L < 15 L) ; prix après 15 % de réduction sur 55 € : **46,75 €**.
- **Limites** : les questions appuyées sur des images non lisibles (courbe $C_f$ de l'exercice 1 Q4 ; scripts, programmes et dessins de l'exercice 4, y compris la lettre A/B de la partie A question 2) ont été traitées par la méthode, avec les réponses déductibles du texte (exercice 4 partie B : A = 6, « avancer de 50 pas », « tourner de 60 degrés ») ; aucune valeur non lisible dans le texte n'a été inventée (voir la revue).
