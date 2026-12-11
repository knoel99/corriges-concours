# DNB Générale — Mathématiques — Polynésie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de Polynésie (code 24GENMATPO1, durée 2 h 00, 100 points, 7 pages dont une annexe page 7 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiples (5 questions, une seule affirmation exacte, aucune justification attendue) : réciproque du théorème de Pythagore, lecture graphique d'une droite, transformation du plan (symétrie centrale, translation, homothétie), partage selon un ratio, plus grand nombre de sacs (PGCD) ;
- **Exercice 2 (17 points)** — statistiques : lecture d'un graphique en barres comparant le coût prévisionnel et le coût réel des JO d'été de 1992 à 2021 (en milliards d'euros), pourcentage d'augmentation, moyenne, limite moyenne/médiane, calcul d'une valeur manquante à partir d'une moyenne ;
- **Exercice 3 (22 points)** — géométrie et grandeurs autour du Centre Aquatique Olympique de Saint-Denis : théorème de Pythagore, théorème de Thalès, trigonométrie (tangente), proportionnalité (panneaux photovoltaïques), volume d'un pavé droit et énergie de chauffe ;
- **Exercice 4 (18 points)** — probabilités : deux tirages dans deux boîtes, tableau à double entrée (annexe), probabilité d'un produit, multiples de 3, dénombrement avec une troisième boîte ;
- **Exercice 5 (23 points)** — fonctions : $f(x) = (x+2)^2 - x$ et $g(x) = 7x + 4$ ; partie A : image et antécédent ; partie B : trois méthodes (tableur, programme, calcul) pour résoudre l'équation $f(x) = g(x)$ — l'annexe page 7 porte le tableau de l'exercice 4 et le programme de la question 2a.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (le graphique de la question 2 et la figure de la question 3 de l'exercice 1, la figure de géométrie de l'exercice 3, le tableau et le programme de l'annexe page 7). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — QCM

Pour chaque question, quatre affirmations sont proposées et une seule est exacte.

### Q1
#### Solution

La plus grande des trois longueurs est $AC = 29$ cm. On compare :

$$
\begin{aligned}
AB^2 + BC^2 &= 20^2 + 21^2\\
&= 400 + 441\\
&= 841
\end{aligned}
$$

$$
AC^2 = 29^2 = 841
$$

Comme $AB^2 + BC^2 = AC^2$, d'après la **réciproque du théorème de Pythagore**, le triangle ABC est rectangle en B (l'hypoténuse est [AC]).

$$\boxed{\text{ABC est un triangle rectangle en B.}}$$

### Q2
#### Solution

**Limite de la source** : la représentation graphique de $f$ est une image non lisible dans l'extraction textuelle. **Méthode** : la courbe d'une fonction affine $f(x) = ax + b$ est une droite, entièrement caractérisée par deux nombres : l'ordonnée à l'origine $b = f(0)$ (valeur lue en $x = 0$) et le coefficient directeur $a$ (la pente : de combien monte la droite quand $x$ augmente de 1). On retient la proposition $f(x) = ax + b$ dont le couple $(a\,;\,b)$ correspond à la droite tracée. La lettre exacte ne se déduit pas du texte seul et n'est pas inventée ici.

### Q3
#### Solution

**Limite de la source** : la figure des deux carrés est une image non lisible dans l'extraction textuelle. **Méthode** : comparer la taille et l'orientation du carré n°2 par rapport au carré n°1 —

- une **translation** conserve les dimensions et l'orientation (l'image est « décalée », le carré n'est pas retourné) ;
- une **homothétie de rapport 2** conserve l'orientation et double les côtés ;
- une **homothétie de rapport −2** double les côtés et inverse l'orientation (l'image est « retournée » par rapport au centre O) ;
- une **symétrie centrale de centre O** conserve les dimensions et inverse l'orientation.

La transformation exacte se lit sur la figure du sujet original ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q4
#### Solution

Le ratio 10 : 6 : 2 partage le cocktail en $10 + 6 + 2 = 18$ parts. Pour 90 cL, une part vaut :

$$
\frac{90}{18} = 5 \text{ cL}
$$

Le jus de fruit de la passion représente 6 parts :

$$
6 \times 5 = 30 \text{ cL}
$$

$$\boxed{\text{Il faut prévoir exactement 30 cL de jus de fruit de la passion.}}$$

### Q5
#### Solution

Chaque sac contient le même nombre de pommes et le même nombre de poires, et tous les fruits sont utilisés : le nombre de sacs divise à la fois 408 et 168, et c'est le plus grand nombre qui convient, c'est-à-dire PGCD(408 ; 168).

$$
408 = 2^3 \times 3 \times 17
$$

$$
168 = 2^3 \times 3 \times 7
$$

$$
\text{PGCD}(408\,;\,168) = 2^3 \times 3 = 24
$$

$$\boxed{\text{Le plus grand nombre de sacs est 24 sacs.}}$$

(chacun contiendrait $408/24 = 17$ pommes et $168/24 = 7$ poires).

## Exercice 2 (17 points) — coûts des JO d'été

Données lues sur le graphique (en milliards d'euros) :

| Édition | Coût prévisionnel | Coût réel |
|---|---|---|
| Barcelone 1992 | 3,5 | 9,3 |
| Atlanta 1996 | 1,8 | 2,3 |
| Sydney 2000 | 3 | 5,5 |
| Athènes 2004 | 5,3 | 10 |
| Pékin 2008 | 2,6 | 31 |
| Londres 2012 | 4,8 | 11 |
| Rio de Janeiro 2016 | 9 | 12,1 |
| Tokyo 2021 | 13 | 16,5 |

### Q1
#### Solution

Les coûts réels supérieurs ou égaux à 10 milliards d'euros sont ceux d'Athènes (10), de Pékin (31), de Londres (11), de Rio de Janeiro (12,1) et de Tokyo (16,5) :

$$\boxed{5 \text{ éditions}}$$

### Q2
#### Solution

Pour Rio de Janeiro 2016 : coût prévisionnel 9 et coût réel 12,1 milliards d'euros. Le pourcentage d'augmentation entre le coût prévisionnel et le coût réel vaut :

$$
\begin{aligned}
\frac{12{,}1 - 9}{9} \times 100 &= \frac{3{,}1}{9} \times 100\\
&\approx 34{,}44
\end{aligned}
$$

$$\boxed{\text{Le coût réel a augmenté d'environ 34 \% (arrondi à l'unité) par rapport au coût prévisionnel.}}$$

### Q3
#### Solution

Somme des huit coûts réels :

$$
9{,}3 + 2{,}3 + 5{,}5 + 10 + 31 + 11 + 12{,}1 + 16{,}5 = 97{,}7
$$

Moyenne des coûts réels :

$$
\frac{97{,}7}{8} = 12{,}2125
$$

$$\boxed{\text{Le coût réel moyen entre 1992 et 2021 vaut environ 12,2 milliards d'euros (arrondi au dixième).}}$$

### Q4a
#### Solution

**Non**, l'affirmation du journaliste est fausse : la moyenne ne dit pas que la moitié des éditions dépassent cette valeur. Rangés dans l'ordre croissant, les coûts réels sont 2,3 ; 5,5 ; 9,3 ; 10 ; 11 ; 12,1 ; 16,5 ; 31. La médiane vaut $\frac{10 + 11}{2} = 10{,}5$. Seules **2 éditions sur 8** ont un coût réel supérieur à 12,2 milliards d'euros (Tokyo : 16,5 et Pékin : 31) : la moyenne est tirée vers le haut par ces valeurs très grandes.

### Q4b
#### Solution

Il y a 9 éditions entre 1992 et 2024 (les 8 éditions du graphique, plus Paris 2024). Si la moyenne des coûts prévisionnels sur ces 9 éditions vaut 5,5 milliards d'euros, la somme des 9 coûts prévisionnels vaut :

$$
9 \times 5{,}5 = 49{,}5
$$

Somme des coûts prévisionnels des 8 éditions du graphique :

$$
3{,}5 + 1{,}8 + 3 + 5{,}3 + 2{,}6 + 4{,}8 + 9 + 13 = 43
$$

Coût prévisionnel de Paris 2024 :

$$
49{,}5 - 43 = 6{,}5
$$

$$\boxed{\text{La journaliste devrait annoncer un coût prévisionnel de 6,5 milliards d'euros pour Paris 2024.}}$$

## Exercice 3 (22 points) — Centre Aquatique Olympique

Données de l'énoncé : $AC = FJ = 15$ m ; $BC = 27$ m ; $FH = 7$ m ; $EF = 18$ m. Les points F, J et D sont alignés ; les points F, H et E sont alignés ; les points C, B, D et E sont alignés. Sur la figure, le triangle ABC est rectangle en C, et les droites (JH) et (DE) sont parallèles (configuration de Thalès).

### Q1a
#### Solution

Le triangle ABC est rectangle en C : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [AB] égale la somme des carrés des deux autres côtés :

$$
\begin{aligned}
AB^2 &= AC^2 + BC^2\\
&= 15^2 + 27^2\\
&= 225 + 729\\
&= 954
\end{aligned}
$$

$$
AB = \sqrt{954} \approx 30{,}89
$$

$$\boxed{AB \approx 31 \text{ m (arrondi au mètre près)}}$$

### Q1b
#### Solution

Les droites (JD) et (FE) sont sécantes en F, et (JH) ∥ (DE) : d'après le **théorème de Thalès** dans le triangle FDE :

$$
\frac{FJ}{FD} = \frac{FH}{FE}
$$

$$
\begin{aligned}
FD &= FJ \times \frac{FE}{FH}\\
&= 15 \times \frac{18}{7}\\
&= \frac{270}{7} \approx 38{,}57 \text{ m}
\end{aligned}
$$

J est situé entre F et D, donc :

$$
\begin{aligned}
JD &= FD - FJ\\
&= \frac{270}{7} - 15\\
&= \frac{165}{7} \approx 23{,}57
\end{aligned}
$$

$$\boxed{JD \approx 24 \text{ m (arrondi au mètre près)}}$$

### Q1c
#### Solution

$AB \approx 31$ m et $JD \approx 24$ m : comme $24 < 31$, **Jules est le plus proche d'un bord de la piscine**.

### Q2
#### Solution

Dans le triangle ABC rectangle en C, par rapport à l'angle $\widehat{ABC}$, le côté [AC] est le côté opposé et [BC] est le côté adjacent :

$$
\tan\left(\widehat{ABC}\right) = \frac{AC}{BC} = \frac{15}{27} = \frac{5}{9}
$$

$$
\widehat{ABC} = \arctan\left(\frac{5}{9}\right) \approx 29{,}05°
$$

Comme $29° \le 35°$ : **les gradins Nord respectent la norme de sécurité** (l'angle d'inclinaison ne dépasse pas 35°).

### Q3
#### Solution

Un panneau a une surface de $1 \times 1{,}7 = 1{,}7$ m². Le nombre de panneaux posés sur le toit vaut :

$$
\begin{aligned}
N &= \frac{4\,678{,}4}{1{,}7}\\
&= 2\,752
\end{aligned}
$$

Chaque panneau produit environ 350 kWh par an, donc l'énergie annuelle produite par l'ensemble des panneaux vaut :

$$
\begin{aligned}
E &= 2\,752 \times 350\\
&= 963\,200
\end{aligned}
$$

$$\boxed{\text{L'énergie annuelle produite est de 963 200 kWh.}}$$

### Q4
#### Solution

La piscine olympique est un pavé droit de longueur 50 m, largeur 25 m et profondeur 3 m, donc le volume d'eau vaut :

$$
V = 50 \times 25 \times 3 = 3\,750 \text{ m}^3
$$

Il faut environ 9,3 kWh pour chauffer 1 m³ d'eau de 18° jusqu'à 26°, donc l'énergie nécessaire vaut :

$$
\begin{aligned}
E &= 3\,750 \times 9{,}3\\
&= 34\,875
\end{aligned}
$$

$$\boxed{\text{Il faudra 34 875 kWh pour chauffer toute l'eau de la piscine jusqu'à 26°.}}$$

## Exercice 4 (18 points) — produits de deux tirages

Première boîte : boules 2, 3, 5. Deuxième boîte : boules 3, 5. On tire une boule dans chaque boîte et on s'intéresse au produit des deux nombres. Les $3 \times 2 = 6$ issues sont équiprobables.

### Q1
#### Solution

Tableau à double entrée complété (chaque case = numéro de la ligne × numéro de la colonne) :

| Boîte 1 \ Boîte 2 | 3 | 5 |
|---|---|---|
| **2** | 6 | 10 |
| **3** | 9 | 15 |
| **5** | 15 | 25 |

### Q2
#### Solution

Deux cases sur six contiennent 15 : (3 ; 5) et (5 ; 3). Les 6 issues étant équiprobables :

$$
P(\text{obtenir 15}) = \frac{2}{6} = \boxed{\frac{1}{3}}
$$

### Q3
#### Solution

Les six résultats possibles sont 6, 10, 9, 15, 15 et 25. Les multiples de 3 parmi eux sont 6, 9, 15 et 15 : il y en a 4 sur 6.

$$
\frac{4}{6} = \frac{2}{3}
$$

$$\boxed{\text{L'affirmation est vraie : il y a bien 2 chances sur 3 d'obtenir un multiple de 3.}}$$

### Q4
#### Solution

Les produits réalisables avec les deux premières boîtes sont 6, 9, 10, 15 et 25.

- Anissa a obtenu 165 : or $165 = 15 \times 11$, et 15 est un produit possible (3 × 5 ou 5 × 3) ; 165 n'est divisible par aucun des autres produits possibles (6, 9, 10, 25). La boule tirée dans la troisième boîte portait donc **11**.
- Bilel a obtenu 78 : or $78 = 6 \times 13$, et 6 est un produit possible (2 × 3) ; 78 n'est divisible par aucun autre produit possible. La boule tirée dans la troisième boîte portait donc **13**.

$$\boxed{\text{Les nombres inscrits sur les boules de la troisième boîte sont 11 et 13.}}$$

## Exercice 5 (23 points) — fonctions f et g

On considère les fonctions définies par $f(x) = (x+2)^2 - x$ et $g(x) = 7x + 4$.

### Q1 — partie A
#### Solution

$$
\begin{aligned}
f(-4) &= (-4+2)^2 - (-4)\\
&= (-2)^2 + 4\\
&= 4 + 4\\
&= 8
\end{aligned}
$$

$$\boxed{f(-4) = 8}$$

### Q2 — partie A
#### Solution

Un antécédent de 3 par $g$ est un nombre $x$ tel que $g(x) = 3$ :

$$
\begin{aligned}
7x + 4 &= 3\\
7x &= -1\\
x &= -\frac{1}{7}
\end{aligned}
$$

$$\boxed{\text{Un antécédent de 3 par } g \text{ est } -\frac{1}{7}.}$$

### Q1a — partie B
#### Solution

La ligne 2 du tableur contient les valeurs de $x$ (l'entier de la colonne B est en cellule B2). Pour calculer l'image par $f$, on traduit $f(x) = (x+2)^2 - x$ en une formule de tableur, saisie en B3 puis étirée vers la droite pour compléter la ligne 3 :

```text
=(B2+2)^2-B2
```

### Q1b — partie B
#### Solution

On calcule $f(x)$ et $g(x)$ pour chaque entier de $-3$ à $3$ ; la seule valeur de cette plage pour laquelle $f(x) = g(x)$ est $x = 0$ (car $f(0) = 4 = g(0)$). Avec cette méthode, Paul trouve une seule solution :

$$\boxed{x = 0}$$

### Q2a — partie B
#### Solution

La ligne 4 du programme doit affecter à la variable g l'image du nombre choisi par la fonction $g$ :

```text
g ← 7*x + 4
```

### Q2b — partie B
#### Solution

Pour $x = 0$ :

$$
f(0) = (0+2)^2 - 0 = 4
$$

$$
g(0) = 7 \times 0 + 4 = 4
$$

Le test d'égalité $f(0) = g(0)$ est vrai : **le programme affiche que 0 est une solution de l'équation $f(x) = g(x)$** (message exact lu sur l'annexe).

### Q2c — partie B
#### Solution

D'après la question 2b :

$$\boxed{0 \text{ est une solution de l'équation } f(x) = g(x).}$$

### Q3a — partie B
#### Solution

$$
\begin{aligned}
f(x) = g(x) &\Longleftrightarrow (x+2)^2 - x = 7x + 4\\
&\Longleftrightarrow x^2 + 4x + 4 - x = 7x + 4\\
&\Longleftrightarrow x^2 + 3x + 4 = 7x + 4\\
&\Longleftrightarrow x^2 - 4x = 0
\end{aligned}
$$

### Q3b — partie B
#### Solution

$$
x^2 - 4x = \boxed{x(x - 4)}
$$

### Q3c — partie B
#### Solution

D'après l'équation produit nul $x(x - 4) = 0$, un produit est nul si et seulement si l'un de ses facteurs est nul, donc :

$$\boxed{\text{Les solutions de } f(x) = g(x) \text{ sont } x = 0 \text{ et } x = 4.}$$

### Q4 — partie B
#### Solution

- **Paul** : non, il n'a pas résolu complètement l'équation — son tableur ne teste que les entiers de $-3$ à $3$ ; il trouve $x = 0$ mais manque $x = 4$.
- **Jane** : non — son programme teste les entiers de $-5$ à $3$ ; elle trouve $x = 0$ mais manque $x = 4$, qui est hors de la plage testée.
- **Morgane** : oui — la résolution par le calcul donne les deux solutions $x = 0$ et $x = 4$.

Les méthodes numériques (tableur, programme) ne fournissent que les solutions entières appartenant à la plage testée ; seule la résolution par le calcul est complète.

## Bilan

- **Exercice 1 (QCM)** : réciproque de Pythagore ($20^2 + 21^2 = 29^2$ → triangle rectangle en B) ; lecture d'une droite affine (ordonnée à l'origine, coefficient directeur) — figure illisible, méthode seule ; transformation du plan (effet sur les longueurs et l'orientation) — figure illisible, méthode seule ; ratio 10:6:2 → 18 parts de 5 cL pour 90 cL, jus de la passion = 30 cL ; PGCD(408 ; 168) = 24 sacs.
- **Exercice 2** : 5 éditions avec un coût réel supérieur ou égal à 10 Md€ ; Rio 2016 : $\frac{12{,}1-9}{9} \times 100 \approx 34\,\%$ ; somme des coûts réels 97,7 → moyenne 12,2 Md€ ; médiane 10,5 et seulement 2 éditions sur 8 dépassent 12,2 (l'affirmation du journaliste est fausse : la moyenne n'est pas la médiane) ; somme des coûts prévisionnels 43, donc Paris 2024 = $9 \times 5{,}5 - 43 = 6{,}5$ Md€.
- **Exercice 3** : $AB = \sqrt{15^2 + 27^2} = \sqrt{954} \approx 31$ m ; théorème de Thalès : $FD = \frac{270}{7}$ m et $JD = \frac{165}{7} \approx 24$ m → Jules est le plus proche du bord de la piscine ; $\tan(\widehat{ABC}) = \frac{15}{27}$ → $\widehat{ABC} \approx 29° \le 35°$ (norme respectée) ; $4\,678{,}4 / 1{,}7 = 2\,752$ panneaux, énergie $2\,752 \times 350 = 963\,200$ kWh ; volume de la piscine $3\,750$ m³, énergie de chauffe $3\,750 \times 9{,}3 = 34\,875$ kWh.
- **Exercice 4** : tableau des produits {6, 10, 9, 15, 15, 25} ; $P(15) = \frac{2}{6} = \frac{1}{3}$ ; multiples de 3 : $\frac{4}{6} = \frac{2}{3}$ (affirmation vraie) ; troisième boîte : 11 et 13 ($165 = 15 \times 11$, $78 = 6 \times 13$, et aucune autre décomposition ne convient).
- **Exercice 5** : $f(-4) = 8$ ; antécédent de 3 par $g$ : $-\frac{1}{7}$ ; formule de tableur `=(B2+2)^2-B2` ; ligne du programme `g ← 7*x + 4` ; $f(x) = g(x) \Longleftrightarrow x^2 - 4x = 0 \Longleftrightarrow x(x-4) = 0$, solutions $x = 0$ et $x = 4$ ; Paul et Jane ne trouvent que 0 (plage d'entiers limitée), Morgane résout complètement l'équation.
- **Limites** : figures en images non lisibles (exercice 1 Q2 et Q3, figure de l'exercice 3, annexe page 7) → méthode donnée et réponses déductibles du texte ; aucune valeur d'image inventée (voir la revue).
