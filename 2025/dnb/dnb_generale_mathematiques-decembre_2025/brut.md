# DNB Générale — Mathématiques (décembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de décembre 2025 (code 25GENMATNC1, durée 2 h 00, 100 points, 8 pages, annexes des pages 7 et 8 à rendre avec la copie). L'usage de la calculatrice avec mode examen activé est autorisé (calculatrice « type collège » également autorisée) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **six exercices indépendants** :

- **Exercice 1 — QCM (15 points)** : cinq questions à choix multiples, sans justification demandée : nombre premier, aire d'une figure, fonction affine, vitesse moyenne arrondie à la centaine, pourcentage d'un effectif ;
- **Exercice 2 — Cerf-volant (20 points)** : trigonométrie dans un triangle rectangle (angle de 30°), altitude et théorème de Pythagore, conversion de vitesse (nœuds → m/s → km/h) et comparaison à un seuil ;
- **Exercice 3 — Programmes de calcul (16 points)** : vérification sur l'exemple 2, expressions littérales de deux fonctions, antécédent, équation ;
- **Exercice 4 — Jeu de hasard (13 points)** : probabilité de tirage d'une bille, comparaison de deux probabilités, dénombrement des issues d'une expérience à deux épreuves ;
- **Exercice 5 — Géométrie (20 points)** : triangles semblables et parallélisme, proportionnalité des côtés, agrandissement et aires, construction en vraie grandeur ;
- **Exercice 6 — Scratch (16 points)** : association de scripts à des figures, complétion d'un script de construction.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (figure de la question 2 du QCM, schémas de l'exercice 2, figure de l'exercice 5, scripts et figures de l'exercice 6). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 — QCM (15 points)

Pour chaque question, une seule des trois réponses proposées est exacte.

### Q1
#### Solution

- 687 : la somme de ses chiffres vaut 6 + 8 + 7 = 21, divisible par 3, donc 687 est divisible par 3 :

$$687 = 3 \times 229$$

687 n'est pas premier.
- 935 se termine par 5, donc 935 est divisible par 5 :

$$935 = 5 \times 187 = 5 \times 11 \times 17$$

935 n'est pas premier.
- 719 : on a $\sqrt{719} \approx 26{,}8$, donc il suffit de tester les nombres premiers inférieurs ou égaux à 26 : 2, 3, 5, 7, 11, 13, 17, 19, 23. 719 est impair (non divisible par 2), la somme de ses chiffres vaut 17 (non divisible par 3), il ne se termine ni par 0 ni par 5, et aucun des autres ne le divise ($7 \times 102 = 714$, $11 \times 65 = 715$, $13 \times 55 = 715$, $17 \times 42 = 714$, $19 \times 37 = 703$, $23 \times 31 = 713$).

$$\boxed{719 \text{ est premier}}$$

**Réponse A.**

### Q2
#### Solution

**Limite de la source** : la figure est une image non lisible dans l'extraction textuelle. **Méthode** : découper la figure en formes usuelles (rectangle, triangle rectangle, carré) ou compter des carreaux d'un quadrillage, calculer l'aire de chaque morceau à l'aide des longueurs indiquées sur la figure, puis faire la somme. La réponse exacte est l'une des trois valeurs proposées (24 cm², 140 cm², 25 cm²) ; elle se lit sur la figure du sujet original et n'est pas déductible du texte seul : aucune valeur n'est inventée ici (limite signalée dans la revue).

### Q3
#### Solution

Une fonction affine est une fonction de la forme $x \mapsto ax + b$.

- $f(x) = 3(x+1) = 3x + 3$ : de la forme $ax + b$ avec $a = 3$ et $b = 3$, donc $f$ est affine ;
- $g(x) = \frac{5}{x} + 1$ : fait intervenir $\frac{1}{x}$, donc $g$ n'est pas affine ;
- $h(x) = x^2 + 1$ : fait intervenir $x^2$, donc $h$ n'est pas affine (c'est une fonction polynôme du second degré).

**Réponse A** ($f$).

### Q4
#### Solution

La vitesse moyenne est le quotient de la distance parcourue par la durée du trajet :

$$v = \frac{6\,980}{9} \approx 775{,}6\ \text{km/h}$$

Arrondie à la centaine de km/h la plus proche (775,6 est plus proche de 800 que de 700) :

$$\boxed{v \approx 800\ \text{km/h}}$$

**Réponse B.**

### Q5
#### Solution

60 % des 730 élèves sont des filles :

$$N = \frac{60}{100} \times 730 = 0{,}6 \times 730 = \boxed{438}$$

**Réponse A.**

## Exercice 2 — Cerf-volant (20 points)

D'après la figure, le point E appartient au segment [CD] ; comme ED = EC, E est le milieu de [CD]. Le triangle BED est rectangle en E ($\widehat{DEB} = 90°$) et $\widehat{EBD} = 30°$.

### Q1
#### Solution

Comme CD = 40 cm et ED = EC :

$$ED = \frac{CD}{2} = \frac{40}{2} = 20\ \text{cm}$$

Dans le triangle BED rectangle en E, par rapport à l'angle $\widehat{EBD} = 30°$, le côté [ED] est le côté opposé et le côté [BE] le côté adjacent, donc :

$$\tan(30°) = \frac{ED}{BE}$$

$$BE = \frac{ED}{\tan(30°)} = \frac{20}{\frac{\sqrt{3}}{3}} = 20\sqrt{3} \approx 34{,}64\ \text{cm}$$

$$\boxed{BE \approx 346\ \text{mm}}$$

(20√3 cm ≈ 34,64 cm = 346,4 mm, soit 346 mm arrondi au millimètre.)

### Q2
#### Solution

**Limite de la source** : le schéma de la situation (corde SH, distance ST au sol) est une image non lisible dans l'extraction textuelle ; les longueurs mesurées par Thomas y figurent mais pas dans le texte. **Méthode** : le point T est à la verticale sous le cerf-volant H et le piquet S est planté dans le sol, donc le triangle SHT est rectangle en T. D'après le théorème de Pythagore :

$$HT = \sqrt{SH^2 - ST^2}$$

La valeur, arrondie au mètre, s'obtient en remplaçant SH et ST par les longueurs mesurées lues sur le schéma du sujet original ; elle n'est pas déductible du texte seul et n'est pas inventée ici (limite signalée dans la revue).

### Q3
#### Solution

Convertissons la vitesse du vent annoncée, 15 nœuds, en m/s :

$$v = 15 \times 0{,}514 = 7{,}71\ \text{m/s}$$

puis en km/h ($1\ \text{m/s} = 3{,}6\ \text{km/h}$) :

$$v = 7{,}71 \times 3{,}6 = 27{,}756 \approx 27{,}8\ \text{km/h}$$

Or il est conseillé de ne pas utiliser le cerf-volant lorsque le vent dépasse 20 km/h :

$$27{,}8 > 20$$

$$\boxed{\text{Non, Thomas ne peut pas faire voler son cerf-volant sans risque dans ces conditions.}}$$

## Exercice 3 — Programmes de calcul (16 points)

Programme A : choisir un nombre ; ajouter 4 ; multiplier par 3.
Programme B : choisir un nombre ; multiplier par 5 ; soustraire 3 ; soustraire le nombre de départ.

### Q1a
#### Solution

Avec le nombre 2, le programme A calcule successivement 2 + 4 = 6, puis 6 × 3 :

$$(2 + 4) \times 3 = 6 \times 3 = \boxed{18}$$

On obtient bien 18 avec le programme A.

### Q1b
#### Solution

Avec le nombre 2, le programme B calcule successivement :

$$2 \times 5 = 10$$

$$10 - 3 = 7$$

$$7 - 2 = \boxed{5}$$

On obtient bien 5 avec le programme B.

### Q2a
#### Solution

Soit $x$ le nombre choisi. Le programme A calcule $3(x + 4)$ :

$$f(x) = 3(x + 4) = 3x + 12$$

$$\boxed{f(x) = 3x + 12}$$

### Q2b
#### Solution

L'antécédent de 27 par $f$ est le nombre $x$ tel que $f(x) = 27$ :

$$3x + 12 = 27$$

$$3x = 15$$

$$x = \boxed{5}$$

Vérification : $f(5) = 3 \times 5 + 12 = 27$. **L'antécédent de 27 par $f$ est 5.**

### Q3a
#### Solution

Soit $x$ le nombre choisi. Le programme B calcule $5x - 3 - x$ :

$$g(x) = 5x - 3 - x = \boxed{4x - 3}$$

### Q3b
#### Solution

On cherche le nombre $x$ tel que $g(x) = 2$ :

$$4x - 3 = 2$$

$$4x = 5$$

$$x = \frac{5}{4} = \boxed{1{,}25}$$

**Il faut choisir 1,25 avec le programme B pour obtenir 2.**

### Q4
#### Solution

Hugo a trouvé le même résultat avec les deux programmes : on résout l'équation $f(x) = g(x)$ :

$$3x + 12 = 4x - 3$$

$$12 + 3 = 4x - 3x$$

$$x = \boxed{15}$$

Vérification : $f(15) = 3 \times 15 + 12 = 57$ et $g(15) = 4 \times 15 - 3 = 57$. **Hugo a choisi le nombre 15.**

## Exercice 4 — Jeu de hasard (13 points)

La boîte contient 15 billes rouges, 10 vertes et 5 bleues, soit 30 billes au total, indiscernables au toucher. Le dé rouge a 10 faces (0 à 9), le dé vert 6 faces (1 à 6), le dé bleu 4 faces (1 à 4). On gagne si le dé affiche 1.

### Q1
#### Solution

Le tirage d'une bille est équiprobable. La probabilité de tirer une bille bleue est :

$$P(\text{« bille bleue »}) = \frac{5}{30} = \boxed{\frac{1}{6}}$$

### Q2
#### Solution

- Amandine a tiré une bille verte : elle lance le dé vert à 6 faces, donc la probabilité qu'il affiche 1 est :

$$P(\text{Amandine gagne}) = \frac{1}{6}$$

- Alexis a tiré une bille rouge : il lance le dé rouge à 10 faces, donc la probabilité qu'il affiche 1 est :

$$P(\text{Alexis gagne}) = \frac{1}{10}$$

- Comparaison (deux fractions de même numérateur : plus le dénominateur est grand, plus la fraction est petite) :

$$\frac{1}{6} > \frac{1}{10}$$

$$\boxed{\text{C'est Amandine qui a le plus de chance de gagner.}}$$

### Q3
#### Solution

Une issue est un couple (couleur de la bille ; résultat du dé de cette couleur). L'univers comporte :

- 10 issues rouges : (R ; 0) à (R ; 9), car le dé rouge a 10 faces numérotées de 0 à 9 ;
- 6 issues vertes : (V ; 1) à (V ; 6), car le dé vert a 6 faces numérotées de 1 à 6 ;
- 4 issues bleues : (B ; 1) à (B ; 4), car le dé bleu a 4 faces numérotées de 1 à 4 ;

soit 20 issues au total :

$$\boxed{\mathcal{U} = \{(R;0), (R;1), (R;2), (R;3), (R;4), (R;5), (R;6), (R;7), (R;8), (R;9), (V;1), (V;2), (V;3), (V;4), (V;5), (V;6), (B;1), (B;2), (B;3), (B;4)\}}$$

## Exercice 5 — Géométrie (20 points)

Données de l'énoncé : AE = 6 cm, AD = 15 cm, BE = 4 cm, $\widehat{CDA} = \widehat{BEA} = 110°$ ; les points A, B et C sont alignés ; les points A, E et D sont alignés. La figure du sujet est une image non à l'échelle, mais toutes les données utiles figurent dans le texte.

### Q1
#### Solution

Les points A, B, C sont alignés et les points A, E, D sont alignés : les angles $\widehat{BAE}$ et $\widehat{CAD}$ sont le même angle. De plus $\widehat{BEA} = \widehat{CDA} = 110°$. Les triangles ABE et ACD ont donc deux angles deux à deux égaux : ils sont semblables. En particulier, leurs troisièmes angles sont égaux :

$$\widehat{ABE} = \widehat{ACD}$$

Les angles $\widehat{ABE}$ et $\widehat{ACD}$, formés par les droites (BE) et (CD) avec la sécante (AC), sont des **angles correspondants** ; comme ils sont égaux, les droites (BE) et (CD) sont parallèles :

$$\boxed{(BE) \parallel (CD)}$$

### Q2
#### Solution

Les triangles ABE et ACD sont semblables (Q1), donc les longueurs de leurs côtés homologues sont proportionnelles :

$$\frac{BE}{CD} = \frac{AE}{AD}$$

$$CD = BE \times \frac{AD}{AE} = 4 \times \frac{15}{6} = 4 \times 2{,}5 = \boxed{10\ \text{cm}}$$

### Q3
#### Solution

Le triangle ACD est un agrandissement du triangle ABE, de coefficient :

$$k = \frac{AD}{AE} = \frac{15}{6} = 2{,}5$$

Lors d'un agrandissement de coefficient $k$, les aires sont multipliées par $k^2$ :

$$\mathcal{A}_{ACD} = k^2 \times \mathcal{A}_{ABE} = 2{,}5^2 \times 11{,}3 = 6{,}25 \times 11{,}3 = 70{,}625$$

$$\boxed{\mathcal{A}_{ACD} \approx 70{,}6\ \text{cm}^2}$$

(arrondi au dixième.)

### Q4
#### Solution

Programme de construction en vraie grandeur sur l'annexe 1 :

1. Tracer un segment [AD] de 15 cm et placer le point E sur [AD] tel que AE = 6 cm (donc ED = 9 cm).
2. En E, construire un angle de 110° avec la demi-droite [EA) ; sur le deuxième côté de cet angle, placer le point B tel que EB = 4 cm.
3. Tracer la droite (AB).
4. Tracer la droite passant par D et parallèle à (BE) ; elle coupe la droite (AB) en C.

On obtient la figure en vraie grandeur : A, B, C alignés, A, E, D alignés, AE = 6 cm, AD = 15 cm, BE = 4 cm, $\widehat{BEA} = 110°$ ; le parallélisme (BE) ∥ (CD) entraîne $\widehat{CDA} = \widehat{BEA} = 110°$ (angles alternes-internes égaux).

## Exercice 6 — Scratch (16 points)

Les scripts 1 à 3, les figures A à C, la figure D, le script commandant la figure D et la figure E sont des images non lisibles dans l'extraction textuelle.

### Q1
#### Solution

**Limite de la source** : les scripts et les figures sont des images. **Méthode** : exécuter chaque script pas à pas en notant la position de départ du lutin, le nombre de côtés tracés, la longueur des pas, les angles de rotation et le nombre de répétitions de la boucle, puis comparer la figure obtenue aux figures A, B et C. L'association script ↔ figure se lit sur le sujet original ; elle n'est pas déductible du texte seul et n'est pas inventée ici (limite signalée dans la revue).

### Q2
#### Solution

**Limite de la source** : le script à compléter (annexe 2) et les figures D et E sont des images. **Méthode** : la figure E se construit au départ de la même façon que la figure D ; comparer le script de la figure D à la figure E pour repérer la différence (par exemple le nombre de répétitions d'une boucle, la valeur d'un angle ou la longueur d'un pas), puis reporter cette valeur dans les blocs manquants du script de l'annexe 2. Les valeurs exactes se lisent sur le sujet original ; elles ne sont pas déductibles du texte seul et ne sont pas inventées ici (limite signalée dans la revue).

## Bilan

- **Exercice 1 (QCM)** : 719 est premier (aucun diviseur premier ≤ √719 ≈ 26,8 ; 687 = 3 × 229 et 935 = 5 × 11 × 17 ne le sont pas) — réponse A. Aire d'une figure composée : découper et sommer (figure illisible dans le texte : méthode donnée). Seule $f(x) = 3(x+1) = 3x+3$ est affine — réponse A. Vitesse moyenne $v = \frac{6\,980}{9} \approx 775{,}6$ km/h, arrondie à la centaine : 800 km/h — réponse B. 60 % de 730 = 438 — réponse A.
- **Exercice 2 (cerf-volant)** : E milieu de [CD] donne ED = 20 cm ; dans le triangle BED rectangle en E, $\tan 30° = \frac{ED}{BE}$ donne BE = 20√3 ≈ 346 mm. Altitude HT : Pythagore dans le triangle rectangle SHT, $HT = \sqrt{SH^2 - ST^2}$ (SH et ST lus sur le schéma image). 15 nœuds = 7,71 m/s = 27,8 km/h > 20 km/h : voler sans risque est impossible.
- **Exercice 3 (programmes de calcul)** : programme A → $f(x) = 3x + 12$ ; programme B → $g(x) = 4x - 3$ ; vérifications A(2) = 18 et B(2) = 5 ; antécédent de 27 par $f$ : 5 ; $g(x) = 2$ pour $x = 1{,}25$ ; même résultat des deux programmes pour $x = 15$ ($f(15) = g(15) = 57$).
- **Exercice 4 (jeu de hasard)** : $P(\text{bleue}) = \frac{5}{30} = \frac{1}{6}$ ; $\frac{1}{6} > \frac{1}{10}$ donc Amandine (bille verte, dé à 6 faces) est plus susceptible de gagner qu'Alexis (bille rouge, dé à 10 faces) ; l'univers compte 20 issues : 10 rouges (0 à 9), 6 vertes (1 à 6), 4 bleues (1 à 4).
- **Exercice 5 (géométrie)** : alignements + angles de 110° → triangles ABE et ACD semblables → angles correspondants égaux → (BE) ∥ (CD) ; proportionnalité : $CD = BE \times \frac{AD}{AE} = 10$ cm ; aire de ACD = $2{,}5^2 \times 11{,}3 \approx 70{,}6$ cm² ; construction en vraie grandeur décrite étape par étape (annexe 1).
- **Exercice 6 (Scratch)** : exécution pas à pas des scripts et comparaison aux figures (scripts et figures en images non lisibles : méthode donnée, associations non inventées).
- **Limites** : les questions appuyées sur des images non lisibles (question 2 du QCM, schéma de la Q2 de l'exercice 2, figure de l'exercice 5, scripts et figures de l'exercice 6) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur non lisible dans le texte n'a été inventée (voir la revue).
