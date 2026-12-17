# DNB Générale — Mathématiques — Polynésie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/700aba5c0f4a85c91692187a0f84139ddd1bab7f#diff-07ff8bbe1dc42e58410173d2bb2a2c935cb60a3682468960304c7a671193251b) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de Polynésie (code 24GENMATPO1, durée 2 h 00, 100 points, 7 pages dont une annexe page 7 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiples (5 questions, une seule affirmation exacte, aucune justification attendue) : réciproque du théorème de Pythagore, lecture graphique d'une droite, transformation du plan (symétrie centrale, translation, homothétie), partage selon un ratio, plus grand nombre de sacs (PGCD) ;
- **Exercice 2 (17 points)** — statistiques : lecture d'un graphique en barres comparant le coût prévisionnel et le coût réel des JO d'été de 1992 à 2021 (en milliards d'euros), pourcentage d'augmentation, moyenne, distinction entre moyenne et médiane, calcul d'une valeur manquante à partir d'une moyenne ;
- **Exercice 3 (22 points)** — géométrie et grandeurs autour du Centre Aquatique Olympique de Saint-Denis : théorème de Pythagore, théorème de Thalès, trigonométrie (tangente), proportionnalité (panneaux photovoltaïques), volume d'un pavé droit et énergie de chauffe ;
- **Exercice 4 (18 points)** — probabilités : deux tirages dans deux boîtes, tableau à double entrée (annexe), probabilité d'un produit, multiples de 3, dénombrement avec une troisième boîte ;
- **Exercice 5 (23 points)** — fonctions : $f(x) = (x+2)^2 - x$ et $g(x) = 7x + 4$ ; partie A : image et antécédent ; partie B : trois méthodes (tableur, programme, calcul) pour résoudre l'équation $f(x) = g(x)$ — l'annexe page 7 porte le tableau de l'exercice 4 et le programme de la question 2a.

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

La droite passe par $(0\,;\,1)$ et $(2\,;\,2)$. Son ordonnée à l'origine vaut donc $1$ et son coefficient directeur vaut $\frac{2-1}{2-0} = \frac{1}{2}$.

$$\boxed{f(x) = \frac{x}{2} + 1}$$

### Q3
#### Solution

Le côté du carré n°2 est le double de celui du carré n°1. Le codage donne $OE = 2 \times OC$ et O est entre C et E. Le rapport de l'homothétie qui envoie C sur E est donc négatif.

**Le carré n°2 est l'image du carré n°1 par l'homothétie de centre O et de rapport $-2$.**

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

$$
\begin{array}{l|r|r}
\text{Édition} & \text{Coût prévisionnel} & \text{Coût réel}\\ \hline
\text{Barcelone 1992} & 3{,}5 & 9{,}3\\
\text{Atlanta 1996} & 1{,}8 & 2{,}3\\
\text{Sydney 2000} & 3 & 5{,}5\\
\text{Athènes 2004} & 5{,}3 & 10\\
\text{Pékin 2008} & 2{,}6 & 31\\
\text{Londres 2012} & 4{,}8 & 11\\
\text{Rio de Janeiro 2016} & 9 & 16{,}5\\
\text{Tokyo 2021} & 13 & 12{,}1
\end{array}
$$

### Q1
#### Solution

Les coûts réels supérieurs ou égaux à 10 milliards d'euros sont ceux d'Athènes (10), de Pékin (31), de Londres (11), de Rio de Janeiro (16,5) et de Tokyo (12,1) :

$$\boxed{5 \text{ éditions}}$$

### Q2
#### Solution

Pour Rio de Janeiro 2016 : coût prévisionnel 9 et coût réel 16,5 milliards d'euros. Le pourcentage d'augmentation entre le coût prévisionnel et le coût réel vaut :

$$
\begin{aligned}
\frac{16{,}5 - 9}{9} \times 100 &= \frac{7{,}5}{9} \times 100\\
&\approx 83{,}33
\end{aligned}
$$

$$\boxed{\text{Le coût réel a augmenté d'environ 83 \% (arrondi à l'unité) par rapport au coût prévisionnel.}}$$

### Q3
#### Solution

Somme des huit coûts réels :

$$
9{,}3 + 2{,}3 + 5{,}5 + 10 + 31 + 11 + 16{,}5 + 12{,}1 = 97{,}7
$$

Moyenne des coûts réels :

$$
\frac{97{,}7}{8} = 12{,}2125
$$

$$\boxed{\text{Le coût réel moyen entre 1992 et 2021 vaut environ 12,2 milliards d'euros (arrondi au dixième).}}$$

### Q4a
#### Solution

**Non**, l'affirmation du journaliste est fausse : la moyenne ne dit pas que la moitié des éditions dépassent cette valeur. Rangés dans l'ordre croissant, les coûts réels sont 2,3 ; 5,5 ; 9,3 ; 10 ; 11 ; 12,1 ; 16,5 ; 31. La médiane vaut $\frac{10 + 11}{2} = 10{,}5$. Seules **2 éditions sur 8** ont un coût réel supérieur à 12,2 milliards d'euros (Rio de Janeiro avec 16,5 et Pékin avec 31) : la moyenne est tirée vers le haut par ces valeurs très grandes.

### Q4b
#### Solution

Il y a 9 éditions entre 1992 et 2024 (les 8 éditions du graphique, plus Paris 2024). À partir de la moyenne approximative de 5,5 milliards d'euros, on obtient la somme estimée des 9 coûts prévisionnels, en milliards d'euros.

$$
9 \times 5{,}5 = 49{,}5
$$

Somme des coûts prévisionnels des 8 éditions du graphique :

$$
3{,}5 + 1{,}8 + 3 + 5{,}3 + 2{,}6 + 4{,}8 + 9 + 13 = 43
$$

Coût prévisionnel estimé de Paris 2024 :

$$
49{,}5 - 43 = 6{,}5
$$

$$\boxed{\text{La journaliste devrait annoncer un coût prévisionnel d'environ 6,5 milliards d'euros pour Paris 2024.}}$$

## Exercice 3 (22 points) — Centre Aquatique Olympique

Données de l'énoncé : $AC = FJ = 15$ m ; $BC = 27$ m ; $FH = 7$ m ; $EF = 18$ m. Les points F, J et D sont alignés ; les points F, H et E sont alignés ; les points C, B, D et E sont alignés. La figure indique un angle droit en C dans le triangle ABC et des angles droits en H et en E.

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

Les droites $(JH)$ et $(DE)$ sont toutes deux perpendiculaires à $(FE)$, donc elles sont parallèles. Comme J appartient à $[FD]$ et H à $[FE]$, le théorème de Thalès dans le triangle FDE donne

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
\begin{aligned}
\tan\left(\widehat{ABC}\right) &= \frac{AC}{BC}\\
&= \frac{15}{27}\\
&= \frac{5}{9}
\end{aligned}
$$

$$
\widehat{ABC} = \arctan\left(\frac{5}{9}\right) \approx 29{,}05^\circ
$$

L'angle est inférieur à $35^\circ$. **Les gradins Nord respectent la norme de sécurité** (l'angle d'inclinaison ne dépasse pas 35°).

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
E &\approx 2\,752 \times 350\\
&= 963\,200
\end{aligned}
$$

$$\boxed{\text{L'énergie annuelle produite est d'environ 963 200 kWh.}}$$

### Q4
#### Solution

La piscine olympique est un pavé droit de longueur 50 m, largeur 25 m et profondeur 3 m, donc le volume d'eau vaut :

$$
V = 50 \times 25 \times 3 = 3\,750 \text{ m}^3
$$

Il faut environ 9,3 kWh pour chauffer 1 m³ d'eau de 18° jusqu'à 26°, donc l'énergie nécessaire vaut :

$$
\begin{aligned}
E &\approx 3\,750 \times 9{,}3\\
&= 34\,875
\end{aligned}
$$

$$\boxed{\text{Il faudra environ 34 875 kWh pour chauffer toute l'eau de la piscine jusqu'à 26°.}}$$

## Exercice 4 (18 points) — produits de deux tirages

Première boîte : boules 2, 3, 5. Deuxième boîte : boules 3, 5. On tire une boule dans chaque boîte et on s'intéresse au produit des deux nombres. Dans chaque boîte, les boules ont la même chance d'être tirées et le premier tirage ne change rien au second. Les $3 \times 2 = 6$ couples sont donc équiprobables.

### Q1
#### Solution

Tableau à double entrée complété (chaque case = numéro de la ligne × numéro de la colonne) :

$$
\begin{array}{c|c|c}
1^{\mathrm{er}}\text{ tirage}\,\backslash\,2^{\mathrm{e}}\text{ tirage} & 3 & 5\\ \hline
5 & 15 & 25\\ \hline
2 & 6 & 10\\ \hline
3 & 9 & 15
\end{array}
$$

### Q2
#### Solution

Deux cases sur six contiennent 15 : (3 ; 5) et (5 ; 3). Les 6 issues étant équiprobables :

$$
P(\text{obtenir 15}) = \frac{2}{6} = \boxed{\frac{1}{3}}
$$

### Q3
#### Solution

Les six cases du tableau contiennent, ligne par ligne, 15, 25, 6, 10, 9 et 15. Quatre cases sur six contiennent un multiple de 3 (6, 9, 15 et 15).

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

La ligne 1 du tableur contient les valeurs de $x$ et la ligne 3 les images par $g$. Pour calculer $g(x) = 7x + 4$, Paul saisit en B3 la formule suivante et l'étire vers la droite.

```text
=7*B1+4
```

### Q1b — partie B
#### Solution

Seule la colonne E contient deux images égales sur les lignes 2 et 3. On y lit $f(0) = g(0) = 4$. Avec cette méthode, Paul trouve une seule solution :

$$\boxed{x = 0}$$

### Q2a — partie B
#### Solution

À la ligne 4, on inscrit **7** dans la première case vide et **4** dans la seconde pour calculer l'image par $g$ du nombre choisi.

```text
mettre [image par g] à ((7 * réponse) + 4)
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

Le test $f(0) = g(0)$ est vrai. Pendant 2 secondes, le programme affiche **« Le nombre choisi est une solution de l'équation $f(x)=g(x)$ »**.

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

D'après la propriété du produit nul, $x(x - 4) = 0$ équivaut à $x = 0$ ou $x - 4 = 0$. Les solutions de $f(x) = g(x)$ sont donc

$$\boxed{x = 0 \text{ ou } x = 4}$$

### Q4 — partie B
#### Solution

- **Paul** : non, il n'a pas résolu complètement l'équation — son tableur ne teste que les entiers de $-3$ à $3$ ; il trouve $x = 0$ mais manque $x = 4$.
- **Jane** : non — elle teste avec son programme les entiers de $-5$ à $3$ ; elle trouve $x = 0$ mais manque $x = 4$, qui est hors de la plage testée.
- **Morgane** : oui — la résolution par le calcul donne les deux solutions $x = 0$ et $x = 4$.

Les essais de Paul et de Jane ne portent que sur les entiers des plages choisies. Seule Morgane démontre qu'il n'y a pas d'autre solution.

## Bilan

- **Exercice 1 (QCM)** : réciproque de Pythagore ($20^2 + 21^2 = 29^2$ → triangle rectangle en B) ; droite d'équation $y = \frac{x}{2} + 1$ ; homothétie de centre O et de rapport $-2$ ; ratio 10:6:2 → 18 parts de 5 cL pour 90 cL, jus de la passion = 30 cL ; PGCD(408 ; 168) = 24 sacs.
- **Exercice 2** : 5 éditions avec un coût réel supérieur ou égal à 10 Md€ ; Rio 2016 : $\frac{16{,}5-9}{9} \approx 83\,\%$ ; somme des coûts réels 97,7 → moyenne 12,2 Md€ ; médiane 10,5 et seulement 2 éditions sur 8 dépassent 12,2 (l'affirmation du journaliste est fausse : la moyenne n'est pas la médiane) ; somme des coûts prévisionnels 43, donc estimation pour Paris 2024 de $9 \times 5{,}5 - 43 = 6{,}5$ Md€.
- **Exercice 3** : $AB = \sqrt{15^2 + 27^2} = \sqrt{954} \approx 31$ m ; théorème de Thalès : $FD = \frac{270}{7}$ m et $JD = \frac{165}{7} \approx 24$ m → Jules est le plus proche du bord de la piscine.

  $\tan(\widehat{ABC}) = \frac{15}{27}$ → $\widehat{ABC} \approx 29^\circ < 35^\circ$ (norme respectée).

  $4\,678{,}4 / 1{,}7 = 2\,752$ panneaux, énergie annuelle estimée à $2\,752 \times 350 = 963\,200$ kWh ; volume de la piscine $3\,750$ m³, énergie de chauffe estimée à $3\,750 \times 9{,}3 = 34\,875$ kWh.
- **Exercice 4** : tableau des produits 15, 25, 6, 10, 9, 15 ; $P(15) = \frac{2}{6} = \frac{1}{3}$ ; multiples de 3 : $\frac{4}{6} = \frac{2}{3}$ (affirmation vraie) ; troisième boîte : 11 et 13 ($165 = 15 \times 11$, $78 = 6 \times 13$, et aucune autre décomposition ne convient).
- **Exercice 5** : $f(-4) = 8$ ; antécédent de 3 par $g$ : $-\frac{1}{7}$ ; formule en B3 `=7*B1+4` ; ligne du programme `mettre [image par g] à ((7 * réponse) + 4)`.

  $f(x) = g(x) \Longleftrightarrow x^2 - 4x = 0 \Longleftrightarrow x(x-4) = 0$, solutions $x = 0$ et $x = 4$ ; Paul et Jane ne trouvent que 0 (plage d'entiers limitée), Morgane résout complètement l'équation.
