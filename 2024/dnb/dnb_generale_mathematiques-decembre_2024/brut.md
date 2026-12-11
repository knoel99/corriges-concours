# DNB Générale — Mathématiques (décembre) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de décembre 2024 (code 24GENMATAS1, durée 2 h 00, 100 points, 6 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre qui lui convient :

- **Exercice 1 — QCM (20 points)** : cinq questions à choix multiples, une seule réponse exacte par question, aucune justification demandée : probabilité dans une urne, vue de droite d'un solide, théorème de Thalès, engrenages, homothétie ;
- **Exercice 2 — Fonctions f et g (24 points)** : images et antécédents (calcul direct et lecture de tableur), formule de tableur, égalité des images de deux fonctions, factorisation et équation produit nul ;
- **Exercice 3 — Les félins (22 points)** : comparaison de probabilités, conversion de vitesse et calcul de durée, pourcentage d'évolution, lecture de coordonnées géographiques sur une carte ;
- **Exercice 4 — Terrain en pente (20 points)** : théorème de Pythagore, trigonométrie dans le triangle rectangle, comparaison d'un angle à un seuil, volume d'un prisme droit ;
- **Exercice 5 — Blocs de programmation (14 points)** : paramétrage d'un bloc « Losange », exécution d'un bloc « Motif A », écriture du script d'un bloc « Motif B ».

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (le solide et les vues de la question 2 du QCM, la carte de la question 4 de l'exercice 3, les cotes du prisme de l'exercice 4, les blocs et figures de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 — QCM (20 points)

Pour chacune des cinq questions, trois réponses sont proposées et une seule convient.

### Q1
#### Solution
L'urne contient 3 jetons verts et 2 jetons blancs, soit 5 jetons au total. Les jetons sont indiscernables au toucher : chaque jeton a la même probabilité d'être tiré.

$$P(\text{« obtenir un jeton blanc »}) = \frac{\text{nombre de jetons blancs}}{\text{nombre total de jetons}}$$

$$P(\text{« obtenir un jeton blanc »}) = \frac{2}{5}$$

$$\boxed{\frac{2}{5}}$$

**Réponse C.**

### Q2
#### Solution
**Limite de la source** : le solide et les trois vues proposées (A, B, C) sont des images non lisibles dans l'extraction textuelle. **Méthode** : la vue de droite d'un solide est sa projection orthogonale sur un plan vertical situé à droite du solide ; on y reconnaît les faces visibles lorsqu'on regarde le solide depuis la droite (on lit la hauteur et la profondeur du solide, ainsi que les arêtes apparentes). La bonne réponse est la vue A, B ou C qui correspond à cette projection ; elle se lit sur la figure du sujet original et n'est pas déductible du texte seul : aucune lettre n'est inventée ici (limite signalée dans la revue).

### Q3
#### Solution
Les points B, H et A sont alignés, les points B, D et C sont alignés, et (DH) // (AC) : on se place dans le triangle BAC, avec D sur [BC], H sur [BA] et la droite (DH) parallèle à (AC).

D'après le théorème de Thalès :

$$\frac{BD}{BC} = \frac{DH}{AC}$$

Donc :

$$DH = AC \times \frac{BD}{BC} = 16 \times \frac{2}{10}$$

$$DH = \frac{32}{10} = 3{,}2\ \text{cm}$$

$$\boxed{DH = 3{,}2\ \text{cm}}$$

**Réponse A.**

### Q4
#### Solution
Lorsque deux roues dentées sont en prise, le nombre de dents qui défile au point de contact est le même pour les deux roues : le produit (nombre de dents) × (nombre de tours) est conservé.

La petite roue (9 dents) effectue 4 tours complets, donc 9 × 4 = 36 dents défilent. Si la grande roue (12 dents) effectue n tours complets :

$$12 \times n = 9 \times 4$$

$$12n = 36$$

$$n = \frac{36}{12} = 3$$

$$\boxed{n = 3\ \text{tours complets}}$$

**Réponse A.**

### Q5
#### Solution
L'homothétie de centre A qui transforme le carré ADCB en le carré AGFE conserve le centre A (A est envoyé sur A) et envoie chaque sommet sur le sommet correspondant du carré image : D sur G, C sur F et B sur E.

Le triangle EGF a pour sommets E, G et F, images respectives de B, D et C : c'est donc l'image du triangle BDC par cette homothétie.

$$\boxed{\text{triangle } BDC}$$

**Réponse C.**

## Exercice 2 — Fonctions f et g (24 points)

On considère deux fonctions $f$ et $g$ définies par $f(x) = x^2 - x - 6$ et $g(x) = -2x$.

### Q1a
#### Solution
L'image de 5 par $f$ est $f(5)$ :

$$f(5) = 5^2 - 5 - 6 = 25 - 5 - 6$$

$$f(5) = 14$$

$$\boxed{f(5) = 14}$$

L'image de 5 par la fonction $f$ est bien 14.

### Q1b
#### Solution
L'antécédent de 4 par $g$ est le nombre $x$ tel que $g(x) = 4$ :

$$-2x = 4$$

$$x = \frac{4}{-2} = -2$$

$$\boxed{x = -2}$$

Vérification : $g(-2) = -2 \times (-2) = 4$. L'antécédent de 4 par $g$ est $-2$.

### Q1c
#### Solution
D'après la ligne $f(x)$ du tableau, $f(-4) = 14$ ; d'après la question 1a, $f(5) = 14$.

$$\boxed{-4 \text{ et } 5 \text{ sont deux antécédents de } 14 \text{ par } f}$$

### Q1d
#### Solution
La cellule B2 contient l'image par $f$ de la valeur $x$ située dans la cellule B1, juste au-dessus. Pour que la formule puisse être étirée vers la droite jusqu'à H2 en s'adaptant à chaque colonne, on utilise des références relatives :

```
=B1^2-B1-6
```

### Q1e
#### Solution
On cherche un nombre $x$ qui a la même image par $f$ et par $g$, c'est-à-dire tel que $f(x) = g(x)$ :

$$x^2 - x - 6 = -2x$$

$$x^2 + x - 6 = 0$$

$$(x + 3)(x - 2) = 0$$

Un produit de facteurs est nul si et seulement si l'un des facteurs est nul :

$$\boxed{S = \{-3\,;\,2\}}$$

**Oui**, les nombres $-3$ et $2$ ont la même image par $f$ et par $g$. Vérification avec le tableau : $f(-3) = 6 = g(-3)$ et $f(2) = -4 = g(2)$.

### Q2a
#### Solution
Développons le produit (double distributivité) :

$$\begin{aligned}
(x+2)(x-3) &= x^2 - 3x + 2x - 6 \\
&= x^2 - x - 6 \\
&= f(x)
\end{aligned}$$

Pour tout nombre $x$, $f(x) = (x+2)(x-3)$.

### Q2b
#### Solution
Résoudre $f(x) = 0$, d'après la question 2a :

$$f(x) = 0 \iff (x+2)(x-3) = 0$$

$$\boxed{S = \{-2\,;\,3\}}$$

Vérification : $f(-2) = 4 + 2 - 6 = 0$ (visible dans le tableau) et $f(3) = 9 - 3 - 6 = 0$.

## Exercice 3 — Les félins (22 points)

### Q1
#### Solution
Convertissons les quatre probabilités dans la même écriture (décimale) :

- lion : $25\% = \dfrac{25}{100} = 0{,}25$ ;
- guépard : $\dfrac{1}{2} = 0{,}5$ ;
- tigre : $0{,}1$ ;
- chat à pieds noirs : $\dfrac{6}{10} = 0{,}6$.

$$0{,}6 > 0{,}5 > 0{,}25 > 0{,}1$$

$$\boxed{\text{La plus grande probabilité est } \frac{6}{10} = 0{,}6}$$

Parmi les quatre félins étudiés, c'est bien le **chat à pieds noirs** qui a la probabilité la plus élevée d'attraper sa proie quand il la poursuit.

### Q2
#### Solution
Convertissons d'abord la vitesse en m/s (1 km/h = 1000 m / 3600 s = 1/3,6 m/s) :

$$v = 115 \times \frac{1000}{3600} = \frac{115}{3{,}6} \approx 31{,}94\ \text{m/s}$$

Durée pour parcourir 100 m à cette vitesse :

$$t = \frac{d}{v} = \frac{100}{\frac{115}{3{,}6}}$$

$$t = \frac{100 \times 3{,}6}{115} = \frac{360}{115} \approx 3{,}1304\ \text{s}$$

$$\boxed{t \approx 3{,}13\ \text{s}}$$

Au centième de seconde près, le guépard parcourt 100 m en environ **3,13 s**.

### Q3
#### Solution
Le nombre de guépards est passé de 1 200 en 1999 à 170 en 2016. Le taux d'évolution de ce nombre est :

$$\frac{170 - 1200}{1200} \times 100 = \frac{-1030}{1200} \times 100$$

$$\approx -85{,}83\ \%$$

La baisse vaut environ 85,83 %, qui arrondie à l'entier le plus proche vaut 86 % :

$$\boxed{\text{Oui, le nombre de guépards a baissé d'environ } 86\ \% \text{ entre 1999 et 2016}}$$

### Q4
#### Solution
**Limite de la source** : la carte est une image non lisible dans l'extraction textuelle. **Méthode** : on repère le symbole « Parc national d'Etosha » sur la carte de Namibie et on lit sa position par rapport au quadrillage (graticule) gradué en degrés : la Namibie se trouve dans l'hémisphère Sud, donc la latitude est **sud**, et à l'est du méridien de Greenwich, donc la longitude est **est**. **Réponse déductible** : le parc national d'Etosha se situe approximativement à **19° de latitude sud et 16° de longitude est** (lecture à la précision de la carte près, sur le sujet original ; limite signalée dans la revue).

## Exercice 4 — Terrain en pente (20 points)

Le triangle ABC est rectangle en C, avec AC = 2,6 m et AB = 17 m.

### Q1
#### Solution
D'après le théorème de Pythagore dans le triangle ABC rectangle en C (l'hypoténuse est [AB]) :

$$AB^2 = AC^2 + CB^2$$

$$CB^2 = AB^2 - AC^2 = 17^2 - 2{,}6^2$$

$$CB^2 = 289 - 6{,}76 = 282{,}24$$

$$CB = \sqrt{282{,}24}$$

Or $16{,}8^2 = 282{,}24$, donc :

$$\boxed{CB = 16{,}8\ \text{m}}$$

### Q2
#### Solution
Dans le triangle ABC rectangle en C, par rapport à l'angle $\widehat{ABC}$, le côté opposé est [AC] et l'hypoténuse est [AB], donc :

$$\sin\left(\widehat{ABC}\right) = \frac{AC}{AB} = \frac{2{,}6}{17} \approx 0{,}1529$$

$$\widehat{ABC} = \arcsin\left(\frac{2{,}6}{17}\right) \approx 8{,}8°$$

Or $8{,}8° > 8{,}5°$ :

$$\boxed{\widehat{ABC} \approx 8{,}8° > 8{,}5° \text{ : oui, cela entraînera un surcoût}}$$

### Q3
#### Solution
Le volume du prisme droit CBAFED vaut : aire de la base triangulaire ACB × hauteur [CF].

Aire du triangle ACB rectangle en C :

$$A = \frac{AC \times CB}{2} = \frac{2{,}6 \times 16{,}8}{2}$$

$$A = 21{,}84\ \text{m}^2$$

Volume de terre à enlever :

$$V = A \times CF = 21{,}84 \times CF$$

**Limite de la source** : la longueur CF (égale à AD d'après l'énoncé) est indiquée sur la figure, image non lisible dans l'extraction textuelle. **Méthode** : lire CF = AD sur la figure du sujet original, puis conclure en remplaçant dans le calcul :

$$V = 21{,}84 \times AD\ \text{m}^3$$

Aucune valeur numérique de AD n'étant dans le texte, aucune valeur de volume n'est inventée ici (limite signalée dans la revue).

## Exercice 5 — Blocs de programmation (14 points)

Dans cet exercice, aucune justification n'est attendue pour les réponses aux questions 1 et 2.

### Q1
#### Solution
**Limite de la source** : le bloc « Losange » et le losange obtenu sont des images non lisibles dans l'extraction textuelle. **Méthode** : dans le bloc « Losange », a et b sont les deux paramètres des instructions de tracé (longueurs de déplacement et/ou mesures d'angles) ; pour obtenir le losange représenté, il faut remplacer a et b par les grandeurs correspondantes lues sur ce losange (en les reportant dans l'ordre des instructions du bloc). Les valeurs exactes se lisent sur la figure du sujet original ; elles ne sont pas déductibles du texte seul et ne sont pas inventées ici (limite signalée dans la revue).

### Q2
#### Solution
**Limite de la source** : le bloc « Motif A » et les figures 1, 2 et 3 sont des images non lisibles dans l'extraction textuelle. **Méthode** : exécuter le bloc « Motif A » pas à pas — partir du point et de l'orientation de départ, appliquer chaque instruction dans l'ordre, y compris à l'intérieur des boucles « répéter … fois » —, tracer la figure obtenue, puis la comparer aux figures 1, 2 et 3. La réponse est la figure identique à celle qui est tracée ; elle se lit sur le sujet original et n'est pas déductible du texte seul (limite signalée dans la revue).

### Q3
#### Solution
**Limite de la source** : la figure obtenue en exécutant le bloc « Motif B » est une image non lisible dans l'extraction textuelle. **Méthode** : écrire le script du bloc « Motif B » en décrivant, étape par étape, la construction de la figure obtenue — séquence d'instructions du type « avancer de … », « tourner à droite/gauche de …° », éventuellement regroupées dans une boucle « répéter … fois » — de façon que l'exécution du script reproduise exactement cette figure. Le script exact dépend de la figure du sujet original ; il n'est pas inventé ici (limite signalée dans la revue).

## Bilan

- **Exercice 1 (QCM)** : probabilité = effectif favorable / effectif total (Q1 : 2/5) ; théorème de Thalès dans la configuration de deux sécantes issues de B avec (DH) // (AC) (Q3 : DH = 3,2 cm) ; dans un engrenage, dents × tours est conservé (Q4 : 3 tours) ; une homothétie de centre A envoie chaque sommet sur le sommet correspondant (Q5 : triangle BDC). La Q2 dépend d'une figure (image non lisible) : méthode donnée, aucune lettre inventée.
- **Exercice 2** : l'image de x est f(x) ; l'antécédent de y se cherche en résolvant f(x) = y (Q1b : −2) ; lecture de tableur avec références relatives (Q1d : `=B1^2-B1-6`) ; l'égalité f(x) = g(x) se ramène à une équation produit nul (Q1e : −3 et 2) ; factorisation $x^2 - x - 6 = (x+2)(x-3)$, racines −2 et 3 (Q2b).
- **Exercice 3** : comparer des probabilités en les ramenant à la même écriture (Q1 : 6/10 = 0,6 est la plus grande) ; convertir km/h en m/s (diviser par 3,6) puis durée = distance / vitesse (Q2 : 3,13 s) ; taux d'évolution = (arrivée − départ) / départ (Q3 : −85,83 % ≈ −86 %, donc oui) ; coordonnées géographiques lues sur le graticule : latitude sud, longitude est (Q4 : environ 19° S et 16° E, carte en image).
- **Exercice 4** : Pythagore dans le triangle rectangle (Q1 : CB = √(17² − 2,6²) = 16,8 m) ; sinus = côté opposé / hypoténuse (Q2 : sin(ABC) = 2,6/17, angle ≈ 8,8° > 8,5° → surcoût) ; volume d'un prisme droit = aire de la base × hauteur (Q3 : aire = 21,84 m², V = 21,84 × CF, CF lu sur la figure).
- **Exercice 5** : exécution pas à pas d'un bloc de programmation, paramétrage d'un bloc par les grandeurs de la figure visée, écriture d'un script comme séquence d'instructions reproduisant la figure. Blocs et figures en images non lisibles : méthodes données, aucune valeur inventée.
