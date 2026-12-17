# DNB Générale — Mathématiques — Métropole — La Réunion Antilles — Guyane 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/732fb6b68425dd854bf636e6b7471bd6d6ed9dea#diff-882005b76c756c46f74ad60f2133aae56628a51ce0b896426c95179f3cf544e3) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2021, centres Métropole, La Réunion, Antilles et Guyane (code 21GENMATMEAG1). Durée 2 h, 100 points répartis en cinq exercices de 20 points. Les calculatrices avec mode examen actif ou sans mémoire de type collège sont autorisées. Les réponses doivent être justifiées, sauf pour le QCM de l'exercice 3. Les traces de recherche sont prises en compte.

Thèmes mobilisés : statistiques et tableur (exercice 1) ; proportionnalité, arithmétique (PGCD) et théorème de Thalès (exercice 2) ; probabilités et transformations du plan, sous forme de QCM (exercice 3) ; calcul littéral, équation produit et programmation Scratch (exercice 4) ; pourcentages, trapèze et volumes (exercice 5).

L'exercice 3 est un questionnaire à choix multiples : aucune justification n'est demandée au candidat ; chaque réponse est néanmoins justifiée brièvement ici.

## Exercice 1 — Températures mensuelles à Tours en 2019

Les températures moyennes mensuelles, en degrés Celsius, occupent les cellules B2 à M2 de la feuille de calcul :

| Mois | J | F | M | A | M | J | J | A | S | O | N | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Température | 4,4 | 7,8 | 9,6 | 11,2 | 13,4 | 19,4 | 22,6 | 20,5 | 17,9 | 14,4 | 8,2 | 7,8 |

La cellule N2 doit recevoir la moyenne annuelle.

### Q1
#### Solution

Novembre est le onzième mois : sa température est lue dans la cellule L2.

$$\boxed{8{,}2\ ^\circ\text{C}}$$

### Q2
#### Solution

L'étendue d'une série statistique est la différence entre sa plus grande et sa plus petite valeur. Ici, la plus grande température est celle de juillet, 22,6 °C, et la plus petite celle de janvier, 4,4 °C.

$$\text{étendue} = 22{,}6 - 4{,}4 = 18{,}2$$

$$\boxed{18{,}2\ ^\circ\text{C}}$$

### Q3
#### Solution

La plage des douze températures est B2:M2. La formule à saisir en N2 est donc :

$$\boxed{\texttt{=MOYENNE(B2:M2)}}$$

La formule équivalente `=SOMME(B2:M2)/12` convient aussi.

### Q4
#### Solution

On additionne les douze valeurs du tableau :

$$4{,}4+7{,}8+9{,}6+11{,}2+13{,}4+19{,}4+22{,}6+20{,}5+17{,}9+14{,}4+8{,}2+7{,}8 = 157{,}2$$

La moyenne annuelle est ce total divisé par 12 :

$$\frac{157{,}2}{12} = 13{,}1$$

$$\boxed{13{,}1\ ^\circ\text{C}}$$

La valeur annoncée dans l'énoncé est bien retrouvée.

### Q5
#### Solution

L'augmentation absolue entre 2009 et 2019 vaut :

$$13{,}1 - 11{,}9 = 1{,}2$$

Le pourcentage d'augmentation, rapporté à la valeur de 2009, est :

$$\frac{1{,}2}{11{,}9} \times 100 \approx 10{,}08$$

Arrondi à l'unité, il vaut 10 %. La bonne proposition est donc **10 %** (ni 7 % ni 13 %).

$$\boxed{10\ \%}$$

## Exercice 2 — Le Futuroscope

### Q1
#### Solution

Il faut compléter 1,9 million par la différence avec 2 millions :

$$2\,000\,000 - 1\,900\,000 = 100\,000$$

$$\boxed{100\,000 \text{ visiteurs de plus}}$$

### Q2
#### Solution

L'année 2019 compte 365 jours (elle n'est pas bissextile). Le nombre moyen de visiteurs par jour est :

$$\frac{1\,900\,000}{365} \approx 5\,205{,}5$$

Ce quotient est proche de 5 200 : l'affirmation est vraie.

$$\boxed{\text{environ } 5\,200 \text{ visiteurs par jour : affirmation vraie}}$$

### Q3.a
#### Solution

On décompose chaque nombre en produit de facteurs premiers :

$$126 = 2 \times 3^2 \times 7$$

$$90 = 2 \times 3^2 \times 5$$

### Q3.b
#### Solution

Un diviseur commun à 126 et à 90 est un produit de puissances de 2 et de 3, avec l'exposant de 2 entre 0 et 1 et l'exposant de 3 entre 0 et 2 (les facteurs 7 et 5 n'apparaissent que dans l'un des deux nombres). Les diviseurs communs sont donc :

$$\boxed{1\,;\ 2\,;\ 3\,;\ 6\,;\ 9\,;\ 18}$$

### Q3.c
#### Solution

Pour répartir tous les élèves avec le même nombre de garçons et le même nombre de filles dans chaque groupe, le nombre de groupes doit diviser à la fois 126 et 90. Le plus grand nombre de groupes possible est donc le plus grand diviseur commun (PGCD) trouvé à la question précédente.

$$\mathrm{PGCD}(126\,;\,90) = 18$$

Le professeur peut donc constituer 18 groupes. Dans chaque groupe :

$$126 \div 18 = 7 \text{ garçons}$$

$$90 \div 18 = 5 \text{ filles}$$

$$\boxed{18 \text{ groupes, avec } 7 \text{ garçons et } 5 \text{ filles par groupe}}$$

### Q4
#### Solution

Marie est debout, perpendiculaire au sol, et la Gyrotour est verticale : les droites (ED) et (BC) sont toutes deux perpendiculaires à (AC), donc parallèles. Les points A, E, B sont alignés et les points A, D, C sont alignés. Le théorème de Thalès dans le triangle ABC, avec la droite (ED) parallèle à (BC), donne :

$$\frac{ED}{BC} = \frac{AD}{AC}$$

Or AC = AD + DC = 2 + 54,25 = 56,25 m, ED = 1,60 m et AD = 2 m. Donc :

$$BC = \frac{ED \times AC}{AD} = \frac{1{,}60 \times 56{,}25}{2}$$

$$BC = 1{,}60 \times 28{,}125 = 45$$

$$\boxed{BC = 45\ \text{m}}$$

La Gyrotour mesure 45 m de hauteur.

## Exercice 3 — QCM : probabilités et transformations

### Partie A

### Q1
#### Solution

L'urne contient 7 + 4 + 3 + 2 = 16 jetons. La probabilité d'obtenir un jeton vert est le nombre de jetons verts divisé par le nombre total de jetons :

$$\frac{7}{16}$$

La probabilité 7/16 correspond donc à l'événement « obtenir un jeton vert ».

$$\boxed{\text{Réponse C}}$$

### Q2
#### Solution

Il y a 3 jetons bleus sur 16. La probabilité de ne pas tirer un jeton bleu est le complément :

$$1 - \frac{3}{16} = \frac{13}{16}$$

$$\boxed{\text{Réponse A}}$$

### Partie B

### Q3
#### Solution

La droite (d) est l'axe horizontal passant par le centre O de la figure. La symétrie d'axe (d) échange la partie haute et la partie basse de la figure : le motif 20, situé en haut à gauche, a pour image le motif situé en bas à gauche, c'est-à-dire le motif 17.

$$\boxed{\text{Réponse A : le motif 17}}$$

### Q4
#### Solution

La figure comporte vingt motifs répartis en deux couronnes de dix motifs ; deux motifs voisins d'une même couronne sont séparés par un angle de 36° au centre O. Le motif 3 est le deuxième motif après le motif 1 dans le sens des aiguilles d'une montre, soit un décalage angulaire de :

$$2 \times 36° = 72°$$

$$\boxed{\text{Réponse B : rotation de centre O et d'angle } 72°}$$

### Q5
#### Solution

Le motif 11 est l'image du motif 1 par l'homothétie de centre O et de rapport 2. Une homothétie de rapport $k$ multiplie les aires par $k^2$ :

$$2^2 = 4$$

L'aire du motif 11 est donc égale à 4 fois l'aire du motif 1.

$$\boxed{\text{Réponse B : à 4 fois l'aire du motif 1}}$$

## Exercice 4 — Programme de calcul et script Scratch

### Q1
#### Solution

Pour un nombre de départ égal à 4 : le carré vaut $4^2 = 16$, on ajoute le triple de 4, soit 12, puis on soustrait 10 :

$$16 + 12 - 10 = 18$$

$$\boxed{18}$$

La vérification demandée est faite.

### Q2
#### Solution

Pour un nombre de départ égal à −3 : le carré vaut $(-3)^2 = 9$, le triple vaut $3 \times (-3) = -9$, puis on soustrait 10 :

$$9 + (-9) - 10 = -10$$

$$\boxed{-10}$$

### Q3
#### Solution

Le programme se lit : choisir un nombre, prendre son carré, ajouter son triple, soustraire 10. Dans le script, la variable `x` reçoit le nombre choisi, `y` reçoit son carré, `z` reçoit le carré augmenté du triple, et `Résultat` reçoit la valeur finale. Les lignes 5 et 6 se complètent ainsi :

```text
1  quand le drapeau vert est cliqué
2  demander « Choisis un nombre » et attendre
3  mettre x à Réponse
4  mettre y à x * x
5  mettre z à y + (x * 3)
6  mettre Résultat à (z - 10)
7  dire (regroupe « Le nombre final est » et Résultat) pendant 2 secondes
```

En ligne 5, les deux cases vides reçoivent `x` et `3` (dans un ordre quelconque) ; en ligne 6, elles reçoivent `z` et `10`.

### Q4.a
#### Solution

On applique le programme au nombre $x$ : le carré est $x^2$, on ajoute le triple $3x$, puis on retranche 10. Le résultat final est :

$$\boxed{x^2 + 3x - 10}$$

### Q4.b
#### Solution

On développe le produit proposé :

$$(x + 5)(x - 2) = x^2 - 2x + 5x - 10$$

$$(x + 5)(x - 2) = x^2 + 3x - 10$$

On retrouve bien l'expression de la question précédente : le résultat peut s'écrire sous la forme $(x + 5)(x - 2)$.

### Q4.c
#### Solution

On cherche les nombres $x$ tels que le résultat soit nul :

$$(x + 5)(x - 2) = 0$$

Un produit est nul si et seulement si au moins un de ses facteurs est nul. On distingue donc deux cas.

- Si $x + 5 = 0$, alors $x = -5$.
- Si $x - 2 = 0$, alors $x = 2$.

$$\boxed{\text{Il faut choisir } -5 \text{ ou } 2}$$

## Exercice 5 — Déchets et composteur

### Q1
#### Solution

La diminution entre 2007 et 2017 est de 6,5 % de la production de 2007, soit :

$$5{,}2 \times \frac{6{,}5}{100} = 0{,}338$$

$$\boxed{0{,}338\ \text{t} = 338\ \text{kg par habitant}}$$

### Q2.a
#### Solution

Le trapèze ABCD a pour petit côté AD = 39 cm et pour grand côté CB = 67 cm. Le quadrilatère ADHB a trois angles droits, en A, en B et en H. C'est donc un rectangle et HB = AD = 39 cm. Le point H appartient au segment [CB], donc :

$$
\begin{aligned}
CH &= CB - HB \\
   &= 67 - 39 \\
   &= 28
\end{aligned}
$$

$$\boxed{CH = 28\ \text{cm}}$$

### Q2.b
#### Solution

Le triangle DCH est rectangle en H. Son hypoténuse est DC = 53 cm et l'un de ses côtés de l'angle droit est CH = 28 cm. Le théorème de Pythagore donne :

$$DH^2 = DC^2 - CH^2 = 53^2 - 28^2$$

$$DH^2 = 2\,809 - 784 = 2\,025$$

$$DH = \sqrt{2\,025} = 45$$

$$\boxed{DH = 45\ \text{cm}}$$

### Q2.c
#### Solution

L'aire du trapèze ABCD est donnée par le rappel du sujet :

$$\mathcal{A} = \frac{(\text{petit côté} + \text{grand côté}) \times \text{hauteur}}{2}$$

La hauteur du trapèze est DH = 45 cm. Donc :

$$\mathcal{A} = \frac{(39 + 67) \times 45}{2} = \frac{106 \times 45}{2}$$

$$\mathcal{A} = 53 \times 45 = 2\,385$$

$$\boxed{\mathcal{A} = 2\,385\ \text{cm}^2}$$

### Q2.d
#### Solution

Le composteur est composé de deux solides.

**Le prisme droit** a pour base le trapèze ABCD, d'aire 2 385 cm², et pour hauteur la largeur du composteur, 70 cm :

$$V_{\text{prisme}} = 2\,385 \times 70 = 166\,950\ \text{cm}^3$$

**Le pavé droit** mesure 70 cm de largeur et 67 cm de profondeur. Pour obtenir sa hauteur, on retranche la hauteur du trapèze (45 cm) de la hauteur totale du composteur (1,1 m, soit 110 cm).

$$110 - 45 = 65\ \text{cm}$$

Son volume vaut donc :

$$V_{\text{pavé}} = 70 \times 67 \times 65 = 304\,850\ \text{cm}^3$$

Le volume total du composteur est la somme :

$$V = 166\,950 + 304\,850 = 471\,800\ \text{cm}^3$$

Or $471\,800\ \text{cm}^3 = 471{,}8\ \text{dm}^3 = 0{,}471\,8\ \text{m}^3$.

$$\boxed{V \approx 0{,}47\ \text{m}^3}$$

Cette contenance est proche de 0,5 m³ : l'affirmation « il a une contenance d'environ 0,5 m³ » est **vraie**.

## Bilan

- **Statistiques et tableur** (exercice 1) : lire une série dans un tableau, calculer une étendue (maximum moins minimum), utiliser la fonction moyenne d'un tableur, calculer un pourcentage d'évolution.
- **Arithmétique et Thalès** (exercice 2) : décomposition en facteurs premiers, diviseurs communs et PGCD pour un partage équitable ; configuration de Thalès avec deux droites parallèles perpendiculaires à une même droite, et attention à la longueur totale du grand triangle (AD + DC).
- **QCM** (exercice 3) : probabilité d'un événement et de son contraire ; lecture d'une figure à vingt motifs pour une symétrie axiale et une rotation ; effet d'une homothétie de rapport $k$ sur les aires (facteur $k^2$).
- **Calcul littéral et Scratch** (exercice 4) : traduire un programme de calcul en expression littérale, développer un produit de deux binômes, résoudre une équation produit nul.
- **Volumes et pourcentages** (exercice 5) : calcul d'un pourcentage de diminution ; trapèze rectangle décomposé en un rectangle et un triangle rectangle pour appliquer Pythagore ; volume d'un prisme droit (aire de base × hauteur) et d'un pavé droit, avec conversion des cm³ en m³.
- **Points de vigilance** : justifier les réponses sauf au QCM de l'exercice 3, arrondir comme demandé, et ne pas oublier les unités.
