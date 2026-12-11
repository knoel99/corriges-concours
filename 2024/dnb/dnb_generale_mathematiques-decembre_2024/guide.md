# DNB Générale — Mathématiques (décembre) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de décembre 2024 (code 24GENMATAS1, durée 2 h 00, 100 points, 6 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre qui lui convient :

- **Exercice 1 — QCM (20 points)** : cinq questions à choix multiples, une seule réponse exacte, aucune justification demandée : probabilité dans une urne, vue de droite d'un solide, théorème de Thalès, engrenages, homothétie ;
- **Exercice 2 — Fonctions f et g (24 points)** : image et antécédents par calcul direct et par lecture de tableur, formule de tableur étirée, égalité des images de deux fonctions, factorisation et équation produit nul ;
- **Exercice 3 — Les félins (22 points)** : comparaison de probabilités, conversion de vitesse (km/h → m/s) et durée, pourcentage d'évolution, lecture de coordonnées géographiques sur une carte ;
- **Exercice 4 — Terrain en pente (20 points)** : théorème de Pythagore, sinus dans le triangle rectangle, comparaison d'un angle à un seuil de surcoût, volume d'un prisme droit ;
- **Exercice 5 — Blocs de programmation (14 points)** : paramétrage d'un bloc « Losange », exécution d'un bloc « Motif A », écriture du script d'un bloc « Motif B » (aucune justification demandée en Q1 et Q2).

**Notions du programme mobilisées** : probabilités (équiprobabilité, probabilité d'un événement) ; géométrie plane (théorème de Thalès, homothétie, vues de solides) ; engrenages (conservation du produit dents × tours) ; fonctions (image, antécédent, lecture de tableur et références relatives) ; calcul littéral (factorisation, équation produit nul) ; vitesse (conversions km/h, m/s) ; pourcentage et taux d'évolution ; coordonnées géographiques (latitude, longitude, hémisphères) ; théorème de Pythagore ; trigonométrie dans le triangle rectangle (sinus) ; volume d'un prisme droit ; exécution pas à pas de scripts par blocs.

**Difficulté et gestion du temps** : 2 h pour 100 points sur 5 exercices, soit environ 24 minutes par exercice en moyenne. L'exercice 1 (QCM) se traite sans rédaction : on enchaîne les cinq questions. L'exercice 2 est le plus long mais très balisé (calculs courts, tableur donné). L'exercice 3 enchaîne quatre questions indépendantes rapides. L'exercice 4 demande du soin en rédaction (Pythagore, puis sinus, puis volume). L'exercice 5 est rapide si l'on exécute les blocs méthodiquement. **Questions abordables à ne pas laisser passer** : tout le QCM (Q1, Q3, Q4, Q5 sans la moindre rédaction), les Q1a à Q1e et Q2a de l'exercice 2 (calculs directs), les quatre questions de l'exercice 3, les Q1 et Q2 de l'exercice 4.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (solide et vues de la Q2 du QCM, carte de la Q4 de l'exercice 3, cotes du prisme de l'exercice 4, blocs et figures de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 — QCM (20 points)

**Rappel de cours** : lorsqu'une expérience aléatoire a un nombre fini d'issues équiprobables, la probabilité d'un événement est $\frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$. Théorème de Thalès : si D et H sont des points de [BC] et [BA] d'un triangle ABC avec (DH) // (AC), alors $\frac{BD}{BC} = \frac{BH}{BA} = \frac{DH}{AC}$. Dans un engrenage, le produit (nombre de dents) × (nombre de tours) est le même pour les deux roues. Une homothétie de centre A envoie chaque point M sur le point M' aligné avec A et M, et conserve les alignements et les rapports de longueurs ; elle transforme un polygone en un polygone de sommets correspondants. La vue de droite d'un solide est sa projection orthogonale sur un plan vertical placé à droite.

### Q1
> [!INDICATION]
> Quelles sont les issues de l'expérience « tirer un jeton au hasard dans l'urne » ? Combien y en a-t-il en tout, et combien sont favorables à l'obtention d'un jeton blanc ?

> [!INDICATION]
> Quelle formule donne la probabilité d'un événement lorsque toutes les issues sont équiprobables ?

#### Solution
L'urne contient 3 jetons verts et 2 jetons blancs, soit 5 jetons au total. Les jetons sont indiscernables au toucher : chaque jeton a la même probabilité d'être tiré.

$$P(\text{« obtenir un jeton blanc »}) = \frac{\text{nombre de jetons blancs}}{\text{nombre total de jetons}}$$

$$P(\text{« obtenir un jeton blanc »}) = \frac{2}{5}$$

$$\boxed{\frac{2}{5}}$$

**Réponse C.**

> [!METHODE]
> Probabilité = favorable / total, uniquement quand les issues sont équiprobables (tirage au hasard dans une urne, lancer de dé équilibré…).

### Q2
> [!INDICATION]
> Que représente la « vue de droite » d'un solide ? Depuis quel côté regarde-t-on, et quelles dimensions du solide y apparaissent ?

#### Solution
**Limite de la source** : le solide et les trois vues proposées (A, B, C) sont des images non lisibles dans l'extraction textuelle. **Méthode** : la vue de droite d'un solide est sa projection orthogonale sur un plan vertical situé à droite du solide ; on y reconnaît les faces visibles lorsqu'on regarde le solide depuis la droite (on lit la hauteur et la profondeur du solide, ainsi que les arêtes apparentes). La bonne réponse est la vue A, B ou C qui correspond à cette projection ; elle se lit sur la figure du sujet original et n'est pas déductible du texte seul : aucune lettre n'est inventée ici (limite signalée dans la revue).

> [!PIEGE]
> Ne pas confondre vue de droite, vue de dessus et vue de face : chaque vue est une projection orthogonale sur un plan différent.

### Q3
> [!INDICATION]
> Quels sont les deux triangles (ou la configuration) à considérer ? Où se trouvent D et H par rapport au triangle BAC, et que dire de (DH) et (AC) ?

> [!INDICATION]
> Quelle égalité de rapports le théorème de Thalès donne-t-il ici, et quel rapport fait intervenir DH et AC ?

#### Solution
Les points B, H et A sont alignés, les points B, D et C sont alignés, et (DH) // (AC) : on se place dans le triangle BAC, avec D sur [BC], H sur [BA] et la droite (DH) parallèle à (AC).

D'après le théorème de Thalès :

$$\frac{BD}{BC} = \frac{DH}{AC}$$

Donc :

$$DH = AC \times \frac{BD}{BC} = 16 \times \frac{2}{10}$$

$$DH = \frac{32}{10} = 3{,}2\ \text{cm}$$

$$\boxed{DH = 3{,}2\ \text{cm}}$$

**Réponse A.**

> [!METHODE]
> Dès que deux droites sont parallèles et coupent deux sécantes issues d'un même point, penser au théorème de Thalès sous la forme « petit triangle / grand triangle » : $\frac{BD}{BC} = \frac{DH}{AC}$.

### Q4
> [!INDICATION]
> Que se passe-t-il au point de contact de deux roues dentées en prise ? Quelle grandeur est la même pour les deux roues ?

> [!INDICATION]
> La petite roue a 9 dents et fait 4 tours : combien de dents défilent en tout ? La grande roue a 12 dents : combien de tours cela lui fait-il faire ?

#### Solution
Lorsque deux roues dentées sont en prise, le nombre de dents qui défile au point de contact est le même pour les deux roues : le produit (nombre de dents) × (nombre de tours) est conservé.

La petite roue (9 dents) effectue 4 tours complets, donc 9 × 4 = 36 dents défilent. Si la grande roue (12 dents) effectue n tours complets :

$$12 \times n = 9 \times 4$$

$$12n = 36$$

$$n = \frac{36}{12} = 3$$

$$\boxed{n = 3\ \text{tours complets}}$$

**Réponse A.**

> [!PIEGE]
> Plus une roue a de dents, moins elle tourne vite : le nombre de tours est inversement proportionnel au nombre de dents (ici 9 < 12, donc la grande roue tourne moins que la petite).

### Q5
> [!INDICATION]
> L'homothétie a pour centre A : quel point est fixe ? Lis la correspondance des sommets entre le carré ADCB et son image AGFE.

> [!INDICATION]
> Quels sont les antécédents des sommets E, G et F du triangle EGF ?

#### Solution
L'homothétie de centre A qui transforme le carré ADCB en le carré AGFE conserve le centre A (A est envoyé sur A) et envoie chaque sommet sur le sommet correspondant du carré image : D sur G, C sur F et B sur E.

Le triangle EGF a pour sommets E, G et F, images respectives de B, D et C : c'est donc l'image du triangle BDC par cette homothétie.

$$\boxed{\text{triangle } BDC}$$

**Réponse C.**

> [!METHODE]
> Pour trouver l'image (ou l'antécédent) d'un polygone par une homothétie, on travaille sommet par sommet : chaque sommet a pour image le sommet correspondant du polygone image.

## Exercice 2 — Fonctions f et g (24 points)

On considère deux fonctions $f$ et $g$ définies par $f(x) = x^2 - x - 6$ et $g(x) = -2x$.

**Rappel de cours** : l'image de $x$ par $f$ s'obtient en remplaçant $x$ par ce nombre dans l'expression de $f(x)$ ; un antécédent de $y$ par $f$ est un nombre $x$ tel que $f(x) = y$. Dans un tableur, une référence relative (B1) s'adapte lorsqu'on étire la formule : elle avance d'une colonne quand on étire d'une colonne vers la droite. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul.

### Q1a
> [!INDICATION]
> Que vaut f(5) ? Remplace x par 5 dans x² − x − 6 et calcule étape par étape.

#### Solution
L'image de 5 par $f$ est $f(5)$ :

$$f(5) = 5^2 - 5 - 6 = 25 - 5 - 6$$

$$f(5) = 14$$

$$\boxed{f(5) = 14}$$

L'image de 5 par la fonction $f$ est bien 14.

> [!PIEGE]
> $5^2 = 25$ mais $(-5)^2 = 25$ aussi : le piège est le signe de $-x$, ici $-5$, qu'il ne faut pas confondre avec $+5$.

### Q1b
> [!INDICATION]
> « Antécédent de 4 par g » signifie : quel nombre x vérifie g(x) = 4 ? Écris l'équation et résous-la.

#### Solution
L'antécédent de 4 par $g$ est le nombre $x$ tel que $g(x) = 4$ :

$$-2x = 4$$

$$x = \frac{4}{-2} = -2$$

$$\boxed{x = -2}$$

Vérification : $g(-2) = -2 \times (-2) = 4$. L'antécédent de 4 par $g$ est $-2$.

### Q1c
> [!INDICATION]
> On cherche deux antécédents de 14 par f : où en trouve-t-on un dans le tableau, et un autre dans les questions précédentes ?

#### Solution
D'après la ligne $f(x)$ du tableau, $f(-4) = 14$ ; d'après la question 1a, $f(5) = 14$.

$$\boxed{-4 \text{ et } 5 \text{ sont deux antécédents de } 14 \text{ par } f}$$

> [!METHODE]
> Lire un tableau de valeurs : la ligne du haut donne les x, la ligne du bas donne les f(x) correspondants. Ici, −4 et 5 ne figurent pas dans la même ligne, mais l'un est lu dans le tableau et l'autre calculé.

### Q1d
> [!INDICATION]
> La cellule B2 doit contenir f(x) pour le x de la cellule du dessus. Quelles références faut-il utiliser pour que l'étirement vers la droite fonctionne ?

#### Solution
La cellule B2 contient l'image par $f$ de la valeur $x$ située dans la cellule B1, juste au-dessus. Pour que la formule puisse être étirée vers la droite jusqu'à H2 en s'adaptant à chaque colonne, on utilise des références relatives :

```
=B1^2-B1-6
```

> [!PIEGE]
> Avec des références absolues ($B$1), l'étirement recopierait toujours la même cellule : la formule resterait « figée » sur la valeur de la colonne B.

### Q1e
> [!INDICATION]
> « Même image par f et par g » se traduit par quelle équation ? Ramène tout dans un même membre.

> [!INDICATION]
> Factorise le trinôme obtenu (produit de deux facteurs du type (x + a)(x + b)) ou résous directement, puis vérifie dans le tableau.

#### Solution
On cherche un nombre $x$ qui a la même image par $f$ et par $g$, c'est-à-dire tel que $f(x) = g(x)$ :

$$x^2 - x - 6 = -2x$$

$$x^2 + x - 6 = 0$$

$$(x + 3)(x - 2) = 0$$

Un produit de facteurs est nul si et seulement si l'un des facteurs est nul :

$$\boxed{S = \{-3\,;\,2\}}$$

**Oui**, les nombres $-3$ et $2$ ont la même image par $f$ et par $g$. Vérification avec le tableau : $f(-3) = 6 = g(-3)$ et $f(2) = -4 = g(2)$.

> [!METHODE]
> « Même image par f et g » ⇔ résoudre f(x) = g(x) : on ramène tout à gauche pour obtenir un trinôme, puis on factorise (forme canonique ou discriminant) ou on reconnaît un produit nul.

### Q2a
> [!INDICATION]
> Développe (x + 2)(x − 3) avec la double distributivité : chaque terme du premier facteur multiplie chaque terme du second.

#### Solution
Développons le produit (double distributivité) :

$$\begin{aligned}
(x+2)(x-3) &= x^2 - 3x + 2x - 6 \\
&= x^2 - x - 6 \\
&= f(x)
\end{aligned}$$

Pour tout nombre $x$, $f(x) = (x+2)(x-3)$.

### Q2b
> [!INDICATION]
> Utilise la forme factorisée de f(x) de la question 2a : quand un produit de facteurs est-il nul ?

#### Solution
Résoudre $f(x) = 0$, d'après la question 2a :

$$f(x) = 0 \iff (x+2)(x-3) = 0$$

$$\boxed{S = \{-2\,;\,3\}}$$

Vérification : $f(-2) = 4 + 2 - 6 = 0$ (visible dans le tableau) et $f(3) = 9 - 3 - 6 = 0$.

> [!METHODE]
> Pour résoudre f(x) = 0 quand f est factorisée : produit nul ⇔ un facteur nul. C'est la méthode la plus rapide (plus rapide que le discriminant).

## Exercice 3 — Les félins (22 points)

**Rappel de cours** : comparer des fractions ou des pourcentages en les ramenant à une même écriture (décimale ou sur 100). Conversions : 1 km/h = $\frac{1}{3{,}6}$ m/s (car 1 km = 1 000 m et 1 h = 3 600 s) ; durée = distance / vitesse. Taux d'évolution d'une grandeur entre une valeur de départ $V_D$ et une valeur d'arrivée $V_A$ : $\frac{V_A - V_D}{V_D} \times 100$ (en %). Coordonnées géographiques : la latitude se lit nord/sud de l'équateur, la longitude est/ouest du méridien de Greenwich.

### Q1
> [!INDICATION]
> Peut-on comparer 25 %, 1/2, 0,1 et 6/10 tels quels ? Ramène-les tous à la même écriture.

> [!INDICATION]
> Une fois en décimal (ou en pourcentage), quelle est la plus grande des quatre valeurs ?

#### Solution
Convertissons les quatre probabilités dans la même écriture (décimale) :

- lion : $25\% = \dfrac{25}{100} = 0{,}25$ ;
- guépard : $\dfrac{1}{2} = 0{,}5$ ;
- tigre : $0{,}1$ ;
- chat à pieds noirs : $\dfrac{6}{10} = 0{,}6$.

$$0{,}6 > 0{,}5 > 0{,}25 > 0{,}1$$

$$\boxed{\text{La plus grande probabilité est } \frac{6}{10} = 0{,}6}$$

Parmi les quatre félins étudiés, c'est bien le **chat à pieds noirs** qui a la probabilité la plus élevée d'attraper sa proie quand il la poursuit.

> [!METHODE]
> Pour comparer des nombres écrits différemment (%, fraction, décimal), commencer par tout convertir dans une même écriture.

### Q2
> [!INDICATION]
> 115 km/h en m/s : divise par 3,6. Puis quelle formule relie distance, vitesse et durée ?

> [!INDICATION]
> Calcule t = 100 / v, puis arrondis au centième de seconde (deux chiffres après la virgule).

#### Solution
Convertissons d'abord la vitesse en m/s (1 km/h = 1000 m / 3600 s = 1/3,6 m/s) :

$$v = 115 \times \frac{1000}{3600} = \frac{115}{3{,}6} \approx 31{,}94\ \text{m/s}$$

Durée pour parcourir 100 m à cette vitesse :

$$t = \frac{d}{v} = \frac{100}{\frac{115}{3{,}6}}$$

$$t = \frac{100 \times 3{,}6}{115} = \frac{360}{115} \approx 3{,}1304\ \text{s}$$

$$\boxed{t \approx 3{,}13\ \text{s}}$$

Au centième de seconde près, le guépard parcourt 100 m en environ **3,13 s**.

> [!PIEGE]
> 3,1304 s arrondi au centième vaut 3,13 s (et non 3,14 s) : le chiffre des millièmes est 0, inférieur à 5.

### Q3
> [!INDICATION]
> Le taux d'évolution se calcule par rapport à quelle valeur : celle de 1999 ou celle de 2016 ? Quelle est la formule ?

> [!INDICATION]
> Le résultat est-il proche de −86 % une fois arrondi à l'entier ?

#### Solution
Le nombre de guépards est passé de 1 200 en 1999 à 170 en 2016. Le taux d'évolution de ce nombre est :

$$\frac{170 - 1200}{1200} \times 100 = \frac{-1030}{1200} \times 100$$

$$\approx -85{,}83\ \%$$

La baisse vaut environ 85,83 %, qui arrondie à l'entier le plus proche vaut 86 % :

$$\boxed{\text{Oui, le nombre de guépards a baissé d'environ } 86\ \% \text{ entre 1999 et 2016}}$$

> [!METHODE]
> Taux d'évolution = $\frac{\text{valeur d'arrivée} - \text{valeur de départ}}{\text{valeur de départ}} \times 100$ : on divise toujours par la valeur de départ. Un taux négatif signifie une baisse.

### Q4
> [!INDICATION]
> Sur la carte, repère le symbole du parc par rapport au quadrillage gradué en degrés. La Namibie est-elle au nord ou au sud de l'équateur ? À l'est ou à l'ouest de Greenwich ?

#### Solution
**Limite de la source** : la carte est une image non lisible dans l'extraction textuelle. **Méthode** : on repère le symbole « Parc national d'Etosha » sur la carte de Namibie et on lit sa position par rapport au quadrillage (graticule) gradué en degrés : la Namibie se trouve dans l'hémisphère Sud, donc la latitude est **sud**, et à l'est du méridien de Greenwich, donc la longitude est **est**. **Réponse déductible** : le parc national d'Etosha se situe approximativement à **19° de latitude sud et 16° de longitude est** (lecture à la précision de la carte près, sur le sujet original ; limite signalée dans la revue).

> [!METHODE]
> Coordonnées d'un lieu sur une carte graduée : latitude = parallèle de l'équateur (nord ou sud), lu sur l'axe vertical ; longitude = méridien de Greenwich (est ou ouest), lu sur l'axe horizontal.

## Exercice 4 — Terrain en pente (20 points)

Le triangle ABC est rectangle en C, avec AC = 2,6 m et AB = 17 m.

**Rappel de cours** : théorème de Pythagore — dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. Trigonométrie dans le triangle rectangle : $\sin(\text{angle}) = \frac{\text{côté opposé}}{\text{hypoténuse}}$ (calculatrice en mode degré). Volume d'un prisme droit = aire de la base × hauteur.

### Q1
> [!INDICATION]
> Le triangle ABC est rectangle en C : quel côté est l'hypoténuse ? Écris Pythagore, puis isole CB².

> [!INDICATION]
> Calcule 17² − 2,6², puis extrais la racine carrée (pense à un nombre dont le carré vaut 282,24).

#### Solution
D'après le théorème de Pythagore dans le triangle ABC rectangle en C (l'hypoténuse est [AB]) :

$$AB^2 = AC^2 + CB^2$$

$$CB^2 = AB^2 - AC^2 = 17^2 - 2{,}6^2$$

$$CB^2 = 289 - 6{,}76 = 282{,}24$$

$$CB = \sqrt{282{,}24}$$

Or $16{,}8^2 = 282{,}24$, donc :

$$\boxed{CB = 16{,}8\ \text{m}}$$

> [!METHODE]
> Pour justifier une longueur avec Pythagore, commencer par nommer l'hypoténuse (côté opposé à l'angle droit), puis écrire AB² = AC² + CB² sous la forme adaptée au côté cherché.

### Q2
> [!INDICATION]
> Dans le triangle ABC rectangle en C, quelles sont l'hypoténuse et le côté opposé à l'angle ABC ? Quelle formule du sinus peux-tu écrire ?

> [!INDICATION]
> Calcule arcsin(2,6/17) en degrés (calculatrice en mode degré), puis compare à 8,5°.

#### Solution
Dans le triangle ABC rectangle en C, par rapport à l'angle $\widehat{ABC}$, le côté opposé est [AC] et l'hypoténuse est [AB], donc :

$$\sin\left(\widehat{ABC}\right) = \frac{AC}{AB} = \frac{2{,}6}{17} \approx 0{,}1529$$

$$\widehat{ABC} = \arcsin\left(\frac{2{,}6}{17}\right) \approx 8{,}8°$$

Or $8{,}8° > 8{,}5°$ :

$$\boxed{\widehat{ABC} \approx 8{,}8° > 8{,}5° \text{ : oui, cela entraînera un surcoût}}$$

> [!PIEGE]
> Le sinus, c'est opposé sur hypoténuse — pas adjacent sur hypoténuse (ce serait le cosinus) ni opposé sur adjacent (ce serait la tangente).

### Q3
> [!INDICATION]
> Volume d'un prisme droit = aire de la base × hauteur. Quelle est la base ici, et quelle est la hauteur ?

> [!INDICATION]
> L'aire du triangle ACB rectangle en C vaut (AC × CB)/2 avec CB calculé en Q1. La hauteur CF est égale à AD : où cette longueur se lit-elle ?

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

> [!METHODE]
> Volume d'un prisme droit = aire de la base × hauteur : d'abord calculer l'aire de la base (ici un triangle rectangle), puis multiplier par la longueur de l'arête latérale (ici CF).

## Exercice 5 — Blocs de programmation (14 points)

Dans cet exercice, aucune justification n'est attendue pour les réponses aux questions 1 et 2.

**Rappel de cours** : un bloc de programmation est une suite d'instructions (avancer, tourner, répéter…) que l'on exécute pas à pas à partir d'un point et d'une orientation de départ. Les paramètres d'un bloc (ici a et b) sont remplacés par des valeurs numériques au moment de l'appel du bloc. Pour exécuter un script, on déroule les instructions dans l'ordre, y compris à l'intérieur des boucles « répéter n fois », et l'on trace au fur et à mesure.

### Q1
> [!INDICATION]
> Dans le bloc « Losange », quelles instructions dépendent de a et de b ? Quelles grandeurs du losange à construire ces paramètres représentent-ils (côté, angle) ?

> [!INDICATION]
> Quelles valeurs lisibles sur le losange obtenu faut-il reporter à la place de a et de b, et dans quel ordre (celui des instructions du bloc) ?

#### Solution
**Limite de la source** : le bloc « Losange » et le losange obtenu sont des images non lisibles dans l'extraction textuelle. **Méthode** : dans le bloc « Losange », a et b sont les deux paramètres des instructions de tracé (longueurs de déplacement et/ou mesures d'angles) ; pour obtenir le losange représenté, il faut remplacer a et b par les grandeurs correspondantes lues sur ce losange (en les reportant dans l'ordre des instructions du bloc). Les valeurs exactes se lisent sur la figure du sujet original ; elles ne sont pas déductibles du texte seul et ne sont pas inventées ici (limite signalée dans la revue).

> [!PIEGE]
> Un losange a quatre côtés de même longueur : si le bloc fait intervenir deux longueurs a et b, vérifier sur la figure lequel des deux côtés (ou quelle autre grandeur, comme un angle) chaque paramètre représente, plutôt que d'échanger a et b.

### Q2
> [!INDICATION]
> Exécute le bloc « Motif A » pas à pas : point de départ, orientation initiale, puis chaque instruction dans l'ordre (y compris dans les boucles « répéter »).

> [!INDICATION]
> Compare la figure tracée aux figures 1, 2 et 3 : laquelle est identique ?

#### Solution
**Limite de la source** : le bloc « Motif A » et les figures 1, 2 et 3 sont des images non lisibles dans l'extraction textuelle. **Méthode** : exécuter le bloc « Motif A » pas à pas — partir du point et de l'orientation de départ, appliquer chaque instruction dans l'ordre, y compris à l'intérieur des boucles « répéter … fois » —, tracer la figure obtenue, puis la comparer aux figures 1, 2 et 3. La réponse est la figure identique à celle qui est tracée ; elle se lit sur le sujet original et n'est pas déductible du texte seul (limite signalée dans la revue).

> [!METHODE]
> Pour exécuter un script par blocs, on « joue le rôle de la machine » : on note la position et l'orientation courante après chaque instruction, ce qui évite de se perdre dans les boucles.

### Q3
> [!INDICATION]
> Décris la construction de la figure obtenue étape par étape : quels déplacements, quelles rotations, et combien de répétitions ?

> [!INDICATION]
> Écris le script du bloc « Motif B » comme une séquence d'instructions (avancer, tourner, répéter) qui reproduit exactement cette figure.

#### Solution
**Limite de la source** : la figure obtenue en exécutant le bloc « Motif B » est une image non lisible dans l'extraction textuelle. **Méthode** : écrire le script du bloc « Motif B » en décrivant, étape par étape, la construction de la figure obtenue — séquence d'instructions du type « avancer de … », « tourner à droite/gauche de …° », éventuellement regroupées dans une boucle « répéter … fois » — de façon que l'exécution du script reproduise exactement cette figure. Le script exact dépend de la figure du sujet original ; il n'est pas inventé ici (limite signalée dans la revue).

> [!METHODE]
> Pour écrire un script de construction, compter les côtés et les angles de la figure : un polygone régulier à n côtés se construit souvent avec une boucle « répéter n fois » contenant « avancer de … » et « tourner de 360/n degrés ».

## Bilan

**Méthodes à retenir** :

- **Probabilités** : probabilité = favorable / total en situation d'équiprobabilité (QCM Q1) ; pour comparer des probabilités, tout convertir dans la même écriture (exercice 3, Q1).
- **Géométrie** : théorème de Thalès dès que deux droites parallèles coupent deux sécantes (QCM Q3) ; homothétie = correspondance sommet par sommet (QCM Q5) ; vue de droite = projection orthogonale depuis la droite (QCM Q2, figure en image) ; Pythagore pour une longueur dans un triangle rectangle (exercice 4, Q1) ; sinus = opposé / hypoténuse pour un angle (exercice 4, Q2) ; volume d'un prisme droit = aire de la base × hauteur (exercice 4, Q3).
- **Fonctions et tableur** : image = f(x), antécédent = résoudre f(x) = y (Q1a, Q1b) ; références relatives pour étirer une formule (Q1d) ; f(x) = g(x) ramené à un produit nul (Q1e) ; factorisation de x² − x − 6 (Q2a) et équation f(x) = 0 (Q2b).
- **Grandeurs et évolutions** : conversion km/h ↔ m/s (÷ 3,6 ou × 3,6), durée = distance / vitesse (exercice 3, Q2) ; taux d'évolution = (arrivée − départ) / départ × 100 (exercice 3, Q3) ; coordonnées géographiques lues sur un graticule (exercice 3, Q4).
- **Programmation par blocs** : exécution pas à pas d'un script, rôle des paramètres d'un bloc, écriture d'un script comme séquence d'instructions reproduisant une figure (exercice 5).

**Pré-requis à revoir** : théorème de Thalès et homothétie ; Pythagore et trigonométrie du triangle rectangle ; images/antécédents et équations produit nul ; pourcentages et taux d'évolution ; lecture de tableaux de valeurs et de tableur ; vocabulaire des coordonnées géographiques.

**Questions classiques transposables à d'autres sujets** : QCM Q1 (urne à n jetons), QCM Q3 (Thalès avec (DH) // (AC)), QCM Q4 (engrenages ou poulies), QCM Q5 (homothétie et polygones), exercice 2 Q1e (intersection de deux courbes, f(x) = g(x)), exercice 2 Q2 (résolution d'équation produit nul), exercice 3 Q2 (conversion et durée), exercice 3 Q3 (taux d'évolution d'un effectif), exercice 4 Q1–Q2 (triangle rectangle, longueur puis angle), exercice 4 Q3 (volume de prisme droit).

**Limites** : les questions appuyées sur des images non OCRisées (QCM Q2, exercice 3 Q4, exercice 4 Q3 pour la valeur de CF = AD, exercice 5 entier) ont été traitées par la méthode, avec la réponse déductible du texte ou la position usuelle (carte) indiquée ; aucune valeur lisible seulement sur une image n'a été inventée. La revue détaille ces limites.
