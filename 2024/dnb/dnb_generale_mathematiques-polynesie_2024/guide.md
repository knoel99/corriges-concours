# DNB Générale — Mathématiques — Polynésie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/700aba5c0f4a85c91692187a0f84139ddd1bab7f#diff-535d20a74e9cd689c6182242c62ce8d1ad6803d26bf33785ca3b8baecbb450f1) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de Polynésie (code 24GENMATPO1, durée 2 h 00, 100 points, 7 pages dont une annexe page 7 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Toutes les réponses doivent être justifiées (sauf indication contraire, notamment au QCM de l'exercice 1), et il faut laisser une trace de recherche même si le travail n'est pas terminé.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — QCM de 5 questions (une seule affirmation exacte, aucune justification) : réciproque du théorème de Pythagore, lecture graphique d'une fonction affine, transformation du plan (translation, symétrie centrale, homothéties de rapports 2 et −2), partage selon un ratio, PGCD ;
- **Exercice 2 (17 points)** — statistiques : lecture d'un graphique en barres (coût prévisionnel et coût réel des JO d'été de 1992 à 2021, en milliards d'euros), pourcentage d'augmentation, moyenne, moyenne contre médiane, calcul d'une valeur manquante à partir d'une moyenne connue ;
- **Exercice 3 (22 points)** — géométrie et grandeurs autour du Centre Aquatique Olympique : théorème de Pythagore, théorème de Thalès, tangente dans un triangle rectangle, proportionnalité (panneaux photovoltaïques), volume d'un pavé droit et énergie de chauffe ;
- **Exercice 4 (18 points)** — probabilités : deux tirages dans deux boîtes, tableau à double entrée (annexe), probabilité d'un résultat, multiples de 3, dénombrement avec une troisième boîte ;
- **Exercice 5 (23 points)** — fonctions : $f(x) = (x+2)^2 - x$ et $g(x) = 7x + 4$ ; partie A : image et antécédent ; partie B : trois méthodes (tableur, programme, calcul) pour résoudre $f(x) = g(x)$.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 20–25 minutes par exercice en moyenne. Pour les questions 2 et 3 du QCM, lis les graduations du graphique et les longueurs codées sur la figure. Dans l'exercice 2, toutes les valeurs se lisent sur le graphique ; les questions 3 et 4b demandent des sommes soignées et la 4a piège sur la confusion moyenne/médiane. L'exercice 5 se conclut par une comparaison de méthodes : bien noter que Paul et Jane ne testent que des entiers dans une plage limitée. **Questions abordables à ne pas laisser passer** : les questions calculatoires du QCM (1, 4, 5), l'exercice 4 en entier, la partie A et la question 3 de la partie B de l'exercice 5, les questions 1, 3 et 4 de l'exercice 3.

## Exercice 1 (20 points) — QCM

**Rappel de cours** : la **réciproque du théorème de Pythagore** dit que si le carré de la plus grande longueur d'un triangle égale la somme des carrés des deux autres, alors le triangle est rectangle (l'angle droit est en face de la plus grande longueur).

La représentation d'une fonction affine $f(x) = ax + b$ est une droite ; $b$ est l'ordonnée à l'origine (lue en $x = 0$) et $a$ est le coefficient directeur (la pente).

La **translation** et la **symétrie centrale** conservent les longueurs. Une **homothétie** de rapport $k$ multiplie les longueurs par $\lvert k \rvert$. Pour $k > 0$, un point distinct du centre et son image sont du même côté du centre. Pour $k < 0$, ils sont de part et d'autre du centre. La symétrie centrale correspond au rapport $-1$.

Un ratio $a : b : c$ partage une quantité en $a + b + c$ parts. Le **PGCD** de deux entiers s'obtient par décomposition en produit de facteurs premiers : on ne garde que les facteurs communs, avec le plus petit exposant.

### Q1
> [!INDICATION]
> Quelle est la plus grande des trois longueurs ? Compare le carré de cette longueur à la somme des carrés des deux autres.

#### Solution

La plus grande longueur est $AC = 29$ cm. On compare :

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

Comme $AB^2 + BC^2 = AC^2$, d'après la réciproque du théorème de Pythagore, ABC est rectangle en B (l'hypoténuse est [AC]).

$$\boxed{\text{ABC est un triangle rectangle en B.}}$$

> [!METHODE]
> Pour savoir si un triangle est rectangle : prendre la plus grande longueur, comparer son carré à la somme des carrés des deux autres.

### Q2
> [!INDICATION]
> La représentation graphique d'une fonction affine est une droite. Quels deux nombres caractérisent entièrement cette droite ?

> [!INDICATION]
> Lis sur le graphique l'ordonnée à l'origine (valeur de $f(0)$) et la pente (de combien monte la droite quand $x$ augmente de 1), puis retiens la proposition $f(x) = ax + b$ correspondante.

#### Solution

La droite coupe l'axe des ordonnées en $(0\,;\,1)$, donc $b = 1$. Elle passe aussi par $(2\,;\,2)$. Quand $x$ augmente de 2, l'ordonnée augmente de 1. Le coefficient directeur vaut donc $a = \frac{1}{2}$.

$$\boxed{f(x) = \frac{x}{2} + 1}$$

### Q3
> [!INDICATION]
> Compare les longueurs des côtés des deux carrés. Quelles transformations peux-tu déjà éliminer ?

> [!INDICATION]
> Compare les longueurs OC et OE grâce au codage. Que t'indique la position de O entre C et E sur le signe du rapport ?

#### Solution

Le carré n°2 a des côtés deux fois plus longs que ceux du carré n°1. On écarte donc la translation et la symétrie centrale. Sur la figure, C a pour image E. Le codage donne $OE = 2 \times OC$. Comme C et E sont de part et d'autre de O, le rapport est négatif.

**Le carré n°2 est l'image du carré n°1 par l'homothétie de centre O et de rapport $-2$.**

> [!PIEGE]
> Les rapports 2 et −2 doublent tous deux les longueurs. Pour choisir le signe, regarde de quel côté du centre se trouve l'image du point.

### Q4
> [!INDICATION]
> Le ratio 10 : 6 : 2 partage le cocktail en combien de parts au total ?

> [!INDICATION]
> Pour 90 cL au total, combien vaut une part ? Le jus de fruit de la passion représente 6 parts : conclus.

#### Solution

Le ratio 10 : 6 : 2 correspond à $10 + 6 + 2 = 18$ parts. Pour 90 cL, une part vaut :

$$
\frac{90}{18} = 5 \text{ cL}
$$

Le jus de fruit de la passion représente 6 parts :

$$
6 \times 5 = 30 \text{ cL}
$$

$$\boxed{\text{Il faut prévoir exactement 30 cL de jus de fruit de la passion.}}$$

### Q5
> [!INDICATION]
> Chaque sac a le même nombre de pommes et le même nombre de poires, et tous les fruits sont utilisés : le nombre de sacs doit diviser quels nombres ?

> [!INDICATION]
> Décompose 408 et 168 en produits de facteurs premiers, puis garde les facteurs communs avec le plus petit exposant.

#### Solution

Le nombre de sacs divise à la fois 408 et 168 ; le plus grand qui convient est PGCD(408 ; 168).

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

(chacun contiendrait 17 pommes et 7 poires).

> [!METHODE]
> Utiliser tous les fruits avec la même répartition dans chaque sac impose un diviseur commun des deux quantités. On cherche le PGCD quand on veut former le plus grand nombre de sacs.

## Exercice 2 (17 points) — coûts des JO d'été

**Rappel de cours** : lecture d'un graphique en barres (une barre par coût, en milliards d'euros). **Pourcentage d'augmentation** : $\frac{\text{arrivée} - \text{départ}}{\text{départ}} \times 100$. **Moyenne** = somme des valeurs divisée par l'effectif. Au moins la moitié des valeurs sont inférieures ou égales à la **médiane**, et au moins la moitié lui sont supérieures ou égales. Moyenne et médiane peuvent être très différentes en présence de valeurs extrêmes. Si la moyenne de $n$ valeurs est connue et que $n - 1$ valeurs sont connues, la valeur manquante vaut $n \times \text{moyenne} - \text{somme des valeurs connues}$.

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
> [!INDICATION]
> Lis les nombres au-dessus des barres hachurées « coût réel ». Combien de ces nombres sont supérieurs ou égaux à 10 ?

#### Solution

Les coûts réels supérieurs ou égaux à 10 milliards d'euros sont ceux d'Athènes (10), de Pékin (31), de Londres (11), de Rio de Janeiro (16,5) et de Tokyo (12,1) :

$$\boxed{5 \text{ éditions}}$$

### Q2
> [!INDICATION]
> Quel est le coût prévisionnel et quel est le coût réel de Rio 2016 ? Applique la formule du pourcentage d'augmentation entre les deux.

#### Solution

Pour Rio de Janeiro 2016 : coût prévisionnel 9 et coût réel 16,5 milliards d'euros.

$$
\begin{aligned}
\frac{16{,}5 - 9}{9} \times 100 &= \frac{7{,}5}{9} \times 100\\
&\approx 83{,}33
\end{aligned}
$$

$$\boxed{\text{Le coût réel a augmenté d'environ 83 \% (arrondi à l'unité).}}$$

### Q3
> [!INDICATION]
> Additionne les huit coûts réels du tableau, divise par 8, puis arrondis au dixième de milliard.

#### Solution

Somme des huit coûts réels :

$$
9{,}3 + 2{,}3 + 5{,}5 + 10 + 31 + 11 + 16{,}5 + 12{,}1 = 97{,}7
$$

Moyenne :

$$
\frac{97{,}7}{8} = 12{,}2125
$$

$$\boxed{\text{Le coût réel moyen vaut environ 12,2 milliards d'euros (arrondi au dixième).}}$$

### Q4a
> [!INDICATION]
> La moyenne dit-elle combien d'éditions dépassent cette valeur ? Range les huit coûts réels dans l'ordre croissant et compte ceux qui dépassent 12,2.

> [!INDICATION]
> La série contient huit valeurs. Calcule la demi-somme des deux valeurs centrales pour comparer la médiane à la moyenne.

#### Solution

**Non**, l'affirmation du journaliste est fausse. Rangés dans l'ordre croissant, les coûts réels sont 2,3 ; 5,5 ; 9,3 ; 10 ; 11 ; 12,1 ; 16,5 ; 31. La médiane vaut $\frac{10 + 11}{2} = 10{,}5$. Seules **2 éditions sur 8** ont un coût réel supérieur à 12,2 milliards d'euros (Rio de Janeiro avec 16,5 et Pékin avec 31) : la moyenne est tirée vers le haut par ces valeurs très grandes.

> [!PIEGE]
> Ne pas confondre moyenne et médiane : « la moitié des éditions dépassent la moyenne » est faux en général, surtout avec une valeur extrême comme 31.

### Q4b
> [!INDICATION]
> Combien d'éditions y a-t-il en comptant Paris 2024 ? Comment estimer la somme des coûts prévisionnels à partir de la moyenne donnée ?

> [!INDICATION]
> Soustrais de cette somme totale la somme des 8 coûts prévisionnels lus sur le graphique : il reste le coût prévisionnel de Paris 2024.

#### Solution

Il y a 9 éditions au total. À partir de la moyenne approximative de 5,5 milliards d'euros, on obtient la somme estimée des 9 coûts prévisionnels, en milliards d'euros.

$$
9 \times 5{,}5 = 49{,}5
$$

Somme des 8 coûts prévisionnels du graphique :

$$
3{,}5 + 1{,}8 + 3 + 5{,}3 + 2{,}6 + 4{,}8 + 9 + 13 = 43
$$

Coût prévisionnel estimé de Paris 2024 :

$$
49{,}5 - 43 = 6{,}5
$$

$$\boxed{\text{La journaliste devrait annoncer un coût prévisionnel d'environ 6,5 milliards d'euros pour Paris 2024.}}$$

#### Compléments de cours — statistiques (exercice 2)

**Moyenne et médiane.** Sur une série de $n$ valeurs, la moyenne vaut $\bar{x} = \frac{x_1 + \dots + x_n}{n}$ ; la médiane est la valeur qui partage la série ordonnée en deux moitiés (la valeur du milieu si $n$ est impair, la demi-somme des deux valeurs centrales si $n$ est pair). Ici $n = 8$ : médiane $= \frac{10 + 11}{2} = 10{,}5$, alors que la moyenne arrondie au dixième vaut 12,2 à cause des grandes valeurs (31 et 16,5).

**Valeur manquante et moyenne.** Si $\bar{x}$ est la moyenne de $n$ valeurs dont $n-1$ sont connues, la valeur manquante $m$ vérifie $n\bar{x} = (x_1 + \dots + x_{n-1}) + m$, donc $m = n\bar{x} - (x_1 + \dots + x_{n-1})$.

À la question 4b, la moyenne est approximative. On obtient donc une estimation de $6{,}5$ milliards d'euros.

**Pourcentage d'augmentation.** Le taux d'évolution de $V_d$ à $V_a$ vaut $\frac{V_a - V_d}{V_d}$. Pour l'exprimer en pourcentage, on multiplie ce quotient par 100. À Rio, $\frac{16{,}5 - 9}{9} \approx 0{,}8333$, soit environ $83\,\%$.

## Exercice 3 (22 points) — Centre Aquatique Olympique

**Rappel de cours** : **théorème de Pythagore** : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés.

**Théorème de Thalès.** Dans le triangle FDE, si J appartient à $[FD]$, H à $[FE]$ et si $(JH)$ est parallèle à $(DE)$, alors $\frac{FJ}{FD} = \frac{FH}{FE}$. Les triangles FJH et FDE sont emboîtés.

Dans un triangle rectangle, $\tan(\text{angle}) = \frac{\text{côté opposé}}{\text{côté adjacent}}$. Aire d'un rectangle = longueur × largeur. Volume d'un pavé droit = longueur × largeur × hauteur.

Données de l'énoncé : $AC = FJ = 15$ m ; $BC = 27$ m ; $FH = 7$ m ; $EF = 18$ m. Les points F, J et D sont alignés ; les points F, H et E sont alignés ; les points C, B, D et E sont alignés. La figure indique un angle droit en C dans le triangle ABC et des angles droits en H et en E.

### Q1a
> [!INDICATION]
> Dans quel triangle rectangle se trouve le segment [AB] ? Quelle est l'hypoténuse ?

> [!INDICATION]
> Applique le théorème de Pythagore avec AC = 15 et BC = 27, extrais la racine carrée, puis arrondis au mètre près.

#### Solution

Le triangle ABC est rectangle en C : d'après le théorème de Pythagore :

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

> [!METHODE]
> Pythagore « direct » : connaissant les deux côtés de l'angle droit, l'hypoténuse vaut $\sqrt{a^2 + b^2}$.

### Q1b
> [!INDICATION]
> Que permettent de déduire les angles droits codés en H et en E sur les droites (JH) et (DE) ? Quels rapports de longueurs sont alors égaux ?

> [!INDICATION]
> Exprime FD en fonction de FJ, FH et FE ; puis, J étant entre F et D, écris JD = FD − FJ. Arrondis au mètre près.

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

> [!METHODE]
> Dans les triangles emboîtés FJH et FDE, place les longueurs du petit triangle au numérateur et celles des côtés correspondants du grand triangle au dénominateur. On obtient $\frac{FJ}{FD} = \frac{FH}{FE} = \frac{JH}{DE}$.

### Q1c
> [!INDICATION]
> Compare les deux distances trouvées : AB (Alyssa) et JD (Jules).

#### Solution

$AB \approx 31$ m et $JD \approx 24$ m : comme $24 < 31$, **Jules est le plus proche d'un bord de la piscine**.

### Q2
> [!INDICATION]
> Dans le triangle ABC rectangle en C, quel rapport trigonométrique fait intervenir AC (côté opposé à l'angle ABC) et BC (côté adjacent) ?

> [!INDICATION]
> Calcule l'angle $\widehat{ABC}$ (touche arctan ou tan⁻¹ de la calculatrice) et compare-le à 35°.

#### Solution

Dans le triangle ABC rectangle en C :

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

L'angle est inférieur à $35^\circ$. **Les gradins Nord respectent la norme de sécurité**.

> [!PIEGE]
> $\tan = \frac{\text{opposé}}{\text{adjacent}}$ (et non l'inverse) ; l'angle cherché est $\widehat{ABC}$, au sommet B, pas l'angle en A.

### Q3
> [!INDICATION]
> Quelle est la surface d'un panneau (1 m × 1,7 m) ? Combien de panneaux de cette surface tiennent dans les 4 678,4 m² recouverts ?

> [!INDICATION]
> Chaque panneau produit environ 350 kWh par an : multiplie le nombre de panneaux par 350.

#### Solution

Surface d'un panneau : $1 \times 1{,}7 = 1{,}7$ m². Nombre de panneaux :

$$
\begin{aligned}
N &= \frac{4\,678{,}4}{1{,}7}\\
&= 2\,752
\end{aligned}
$$

Énergie annuelle produite :

$$
\begin{aligned}
E &\approx 2\,752 \times 350\\
&= 963\,200
\end{aligned}
$$

$$\boxed{\text{L'énergie annuelle produite par l'ensemble des panneaux est d'environ 963 200 kWh.}}$$

### Q4
> [!INDICATION]
> La piscine est un pavé droit de dimensions 50 m, 25 m et 3 m : calcule son volume d'eau.

> [!INDICATION]
> Il faut environ 9,3 kWh pour chauffer 1 m³ d'eau de 18° à 26° : multiplie le volume par 9,3.

#### Solution

Volume d'eau de la piscine :

$$
V = 50 \times 25 \times 3 = 3\,750 \text{ m}^3
$$

Énergie nécessaire pour chauffer cette eau de 18° à 26° :

$$
\begin{aligned}
E &\approx 3\,750 \times 9{,}3\\
&= 34\,875
\end{aligned}
$$

$$\boxed{\text{Il faudra environ 34 875 kWh.}}$$

#### Compléments de cours — géométrie et grandeurs (exercice 3)

**Pythagore.** Triangle ABC rectangle en C : $AB^2 = AC^2 + BC^2$ (Q1a), et réciproquement pour contrôler un angle droit. **Trigonométrie** : dans un triangle rectangle, $\tan(\widehat{ABC}) = \frac{\text{opposé}}{\text{adjacent}} = \frac{AC}{BC}$ (Q2) ; on retrouve l'angle avec la touche $\tan^{-1}$ (résultat en degrés).

**Thalès dans des triangles emboîtés.** Si (JD) et (FE) sont sécantes en F et (JH) ∥ (DE), alors $\frac{FJ}{FD} = \frac{FH}{FE} = \frac{JH}{DE}$ (Q1b). Ici $FD = 15 \times \frac{18}{7} = \frac{270}{7}$ et $JD = FD - FJ = \frac{165}{7} \approx 23{,}6$ m.

**Proportionnalité et pavé droit.** Nombre de panneaux = surface couverte ÷ surface d'un panneau (Q3) ; énergie = nombre × production unitaire. Volume d'un pavé droit = L × l × h (Q4) ; énergie de chauffe = volume × énergie au m³.

## Exercice 4 (18 points) — produits de deux tirages

**Rappel de cours** : dans chaque boîte, les boules ont la même chance d'être tirées et le premier tirage ne change rien au second. Les $3 \times 2 = 6$ couples sont donc équiprobables. Le **tableau à double entrée** rassemble tous les résultats : chaque case contient le produit du numéro de la ligne par celui de la colonne. **Probabilité** d'un événement = $\frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$. Un entier est un **multiple de 3** s'il est divisible par 3.

### Q1
> [!INDICATION]
> Remplis le tableau case par case : chaque case contient le produit du nombre de la ligne (boîte 1) par le nombre de la colonne (boîte 2).

#### Solution

$$
\begin{array}{c|c|c}
1^{\mathrm{er}}\text{ tirage}\,\backslash\,2^{\mathrm{e}}\text{ tirage} & 3 & 5\\ \hline
5 & 15 & 25\\ \hline
2 & 6 & 10\\ \hline
3 & 9 & 15
\end{array}
$$

### Q2
> [!INDICATION]
> Compte les cases du tableau qui contiennent 15. Quelle est alors la probabilité d'obtenir 15 ?

#### Solution

Deux cases sur six contiennent 15 : (3 ; 5) et (5 ; 3).

$$
P(\text{obtenir 15}) = \frac{2}{6} = \boxed{\frac{1}{3}}
$$

### Q3
> [!INDICATION]
> Liste les six résultats du tableau. Lesquels sont des multiples de 3 ? Combien d'issues favorables sur 6 ?

#### Solution

Les six cases du tableau contiennent, ligne par ligne, 15, 25, 6, 10, 9 et 15. Les multiples de 3 sont 6, 9, 15 et 15 : 4 issues sur 6.

$$
\frac{4}{6} = \frac{2}{3}
$$

$$\boxed{\text{L'affirmation est vraie.}}$$

> [!PIEGE]
> 15 apparaît dans deux cases différentes du tableau : on compte les cases (les issues), pas les valeurs distinctes.

### Q4
> [!INDICATION]
> Quels produits sont réalisables avec les deux premières boîtes ? Écris 165 et 78 sous la forme « produit possible × numéro d'une boule de la troisième boîte ».

> [!INDICATION]
> Teste les divisions de 165 et de 78 par chacun des produits possibles (6, 9, 10, 15, 25) : lesquels donnent un entier ?

#### Solution

Produits possibles avec les deux premières boîtes : 6, 9, 10, 15, 25.

- $165 = 15 \times 11$ : 15 est possible (3 × 5 ou 5 × 3), et 165 n'est divisible par aucun des autres produits possibles. La boule porte **11**.
- $78 = 6 \times 13$ : 6 est possible (2 × 3), et 78 n'est divisible par aucun autre produit possible. La boule porte **13**.

$$\boxed{\text{Les boules de la troisième boîte portent les nombres 11 et 13.}}$$

> [!METHODE]
> Avec une troisième boîte, le résultat s'écrit « produit des deux premiers tirages × troisième numéro » : décomposer le résultat en deux facteurs, dont l'un figure dans le tableau.

#### Compléments de cours — probabilités (exercice 4)

**Équiprobabilité et tableau à double entrée.** Boîte 1 : {2, 3, 5} ; boîte 2 : {3, 5}. Les 6 couples sont équiprobables, de probabilité $\frac{1}{6}$ chacun ; le tableau des produits contient 15, 25, 6, 10, 9, 15.

**Événements** : « obtenir 15 » a 2 issues favorables ($P = \frac{2}{6} = \frac{1}{3}$) ; « multiple de 3 » a 4 issues favorables ($P = \frac{4}{6} = \frac{2}{3}$).

**Troisième boîte** : le produit total vaut $p \times c$ avec $p$ dans le tableau et $c$ le numéro de la boule tirée dans la troisième boîte ; pour 165 et 78, les seules décompositions compatibles sont $165 = 15 \times 11$ et $78 = 6 \times 13$.

## Exercice 5 (23 points) — fonctions f et g

**Rappel de cours** : l'**image** de $x$ par $f$ se calcule en remplaçant $x$ dans l'expression de $f(x)$.

Un **antécédent** d'un nombre $y$ par $f$ est un $x$ tel que $f(x) = y$ (on résout une équation).

Développer : $(x+2)^2 - x = x^2 + 4x + 4 - x = x^2 + 3x + 4$.

Dans un **tableur**, une formule commence par `=` et les références relatives (comme B1) se décalent d'une colonne quand on étire la formule vers la droite.

**Équation produit nul.** Un produit est nul si et seulement si au moins un de ses facteurs est nul.

On considère $f(x) = (x+2)^2 - x$ et $g(x) = 7x + 4$.

### Q1 — partie A
> [!INDICATION]
> Remplace $x$ par $-4$ dans $f(x) = (x+2)^2 - x$ et calcule étape par étape (attention au signe de $-(-4)$).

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
> [!INDICATION]
> Un antécédent de 3 par $g$ est un nombre $x$ tel que $g(x) = 3$ : résous l'équation $7x + 4 = 3$.

#### Solution

$$
\begin{aligned}
7x + 4 &= 3\\
7x &= -1\\
x &= -\frac{1}{7}
\end{aligned}
$$

$$\boxed{\text{Un antécédent de 3 par } g \text{ est } -\frac{1}{7}.}$$

### Q1a — partie B
> [!INDICATION]
> Quelle fonction correspond à la ligne 3 ? Repère la cellule qui contient la valeur de $x$ dans la colonne B, puis écris la formule en commençant par `=`.

#### Solution

La ligne 1 contient les valeurs de $x$. La ligne 3 donne les images par $g$. On remplace donc $x$ par B1 dans $g(x) = 7x + 4$ pour obtenir la formule à saisir en B3 puis à étirer vers la droite.

```text
=7*B1+4
```

> [!PIEGE]
> Quand on étire la formule vers la droite, B1 devient C1, puis D1, etc. La ligne 2 contient déjà les images par $f$.

### Q1b — partie B
> [!INDICATION]
> Pour quels entiers entre −3 et 3 a-t-on $f(x) = g(x)$ ? Calcule $f(x)$ et $g(x)$ pour chaque entier de la ligne (ou lis le tableau complété).

#### Solution

Seule la colonne E contient deux images égales sur les lignes 2 et 3. On y lit $f(0) = g(0) = 4$.

$$\boxed{\text{Paul trouve une seule solution : } x = 0.}$$

### Q2a — partie B
> [!INDICATION]
> Dans le programme, le bloc `réponse` contient le nombre choisi. Dans l'expression de $g$, par combien faut-il multiplier la réponse et que faut-il ajouter au produit ?

#### Solution

Le bloc `réponse` joue le rôle de $x$ dans $g(x) = 7x + 4$. À la ligne 4, on inscrit **7** dans la première case vide et **4** dans la seconde.

```text
mettre [image par g] à ((7 * réponse) + 4)
```

### Q2b — partie B
> [!INDICATION]
> Calcule $f(0)$ et $g(0)$. Que teste le programme ? Que répond-il dans ce cas ?

#### Solution

$$
f(0) = (0+2)^2 - 0 = 4
$$

$$
g(0) = 7 \times 0 + 4 = 4
$$

Le test $f(0) = g(0)$ est vrai. Pendant 2 secondes, le programme affiche **« Le nombre choisi est une solution de l'équation $f(x)=g(x)$ »**.

### Q2c — partie B
> [!INDICATION]
> Relis la réponse du programme pour le nombre choisi 0.

#### Solution

$$\boxed{0 \text{ est une solution de } f(x) = g(x).}$$

### Q3a — partie B
> [!INDICATION]
> Développe $(x+2)^2 - x$, écris l'égalité $f(x) = g(x)$, puis simplifie membre par membre pour arriver à $x^2 - 4x = 0$.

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
> [!INDICATION]
> Factorise $x^2 - 4x$ en mettant $x$ en facteur.

#### Solution

$$
x^2 - 4x = \boxed{x(x - 4)}
$$

### Q3c — partie B
> [!INDICATION]
> Résous l'équation produit nul obtenue en 3b (un produit est nul si et seulement si l'un de ses facteurs est nul).

#### Solution

Un produit est nul si et seulement si au moins un de ses facteurs est nul. L'équation $x(x-4) = 0$ équivaut donc à $x = 0$ ou $x - 4 = 0$. Les solutions de $f(x) = g(x)$ sont

$$\boxed{x = 0 \text{ ou } x = 4}$$

### Q4 — partie B
> [!INDICATION]
> Quelles solutions chaque élève a-t-il trouvées ? Quelles plages d'entiers Paul et Jane ont-ils testées ?

> [!INDICATION]
> Compare les valeurs testées par Paul et Jane aux solutions obtenues à la question 3c. Ont-ils pu les trouver toutes ?

#### Solution

- **Paul** : non — son tableur ne teste que les entiers de $-3$ à $3$ ; il trouve $x = 0$ mais manque $x = 4$.
- **Jane** : non — elle teste avec son programme les entiers de $-5$ à $3$ ; elle trouve $x = 0$ mais manque $x = 4$, hors de la plage testée.
- **Morgane** : oui — la résolution par le calcul donne les deux solutions $x = 0$ et $x = 4$.

> [!PIEGE]
> À chaque exécution, le programme teste un seul nombre. Même si Jane essaie tous les entiers de la plage choisie, cela ne dit rien des autres nombres.

#### Compléments de cours — fonctions et équations (exercice 5)

**Image et antécédent.** $f(-4)$ : remplacer $x$ par $-4$ → $f(-4) = (-2)^2 + 4 = 8$.

Antécédent de 3 par $g$ : résoudre $7x + 4 = 3$ → $x = -\frac{1}{7}$.

**Développement** : $f(x) = (x+2)^2 - x = x^2 + 3x + 4$. **Équation** : $f(x) = g(x) \Longleftrightarrow x^2 + 3x + 4 = 7x + 4 \Longleftrightarrow x^2 - 4x = 0 \Longleftrightarrow x(x - 4) = 0$, donc $x = 0$ ou $x = 4$.

**Tableur** : `=7*B1+4` en B3, étirée vers la droite (les références relatives avancent : C1, D1…).

**Programme** : la ligne 4 `mettre [image par g] à ((7 * réponse) + 4)` calcule l'image par $g$ ; le programme compare les deux images et annonce si le nombre choisi est solution (pour $x = 0$ : $f(0) = g(0) = 4$, donc oui).

**Comparaison des méthodes** : Paul et Jane ne testent qu'une plage finie d'entiers (−3 à 3 pour Paul, −5 à 3 pour Jane) et ne trouvent que $x = 0$ ; le calcul algébrique trouve les deux solutions $x = 0$ et $x = 4$.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : réciproque de Pythagore (comparer le carré du plus grand côté à la somme des carrés des deux autres côtés) ; lecture d'une droite affine (ordonnée à l'origine + pente) ; effet des transformations sur les longueurs et la position des points (translation, symétrie centrale, homothéties de rapports 2 et −2) ; partage selon un ratio (nombre de parts = somme des termes du ratio) ; nombre maximal de sacs de même composition utilisant tous les fruits = PGCD des deux quantités.
- **Statistiques (exercice 2)** : pourcentage d'augmentation $\frac{V_a - V_d}{V_d} \times 100$ ; moyenne = somme/effectif ; **moyenne et médiane** peuvent différer, car une valeur très élevée tire la moyenne vers le haut et une valeur très faible la tire vers le bas ; valeur manquante à partir d'une moyenne : $m = n \times \bar{x} - \text{somme connue}$.
- **Géométrie et grandeurs (exercice 3)** : Pythagore dans un triangle rectangle ; Thalès dans des triangles emboîtés ($\frac{FJ}{FD} = \frac{FH}{FE}$ quand (JH) ∥ (DE)) ; $\tan = \frac{\text{opposé}}{\text{adjacent}}$ ; aire d'un rectangle ; volume d'un pavé droit ; proportionnalité (nombre de panneaux, énergie = nombre × unité).
- **Probabilités (exercice 4)** : tableau à double entrée des 6 issues équiprobables ; probabilité = issues favorables / 6 ; compter les cases (pas les valeurs distinctes) ; avec une troisième boîte, décomposer le résultat en « produit du tableau × numéro de la troisième boule ».
- **Fonctions et équations (exercice 5)** : image (remplacer $x$), antécédent (résoudre $g(x) = y$) ; formule en B3 `=7*B1+4` ; équation $f(x) = g(x) \Longleftrightarrow x^2 - 4x = 0 \Longleftrightarrow x(x-4) = 0$ → $x = 0$ ou $x = 4$ ; les essais de Paul et de Jane ne suffisent pas à trouver toutes les solutions.

**Pré-requis à revoir** : réciproque de Pythagore et trigonométrie du triangle rectangle, théorème de Thalès (triangles emboîtés), lecture de graphique et statistiques (moyenne, médiane, pourcentage d'évolution), probabilités à deux épreuves (équiprobabilité, tableau à double entrée), calcul littéral (développement, factorisation, équation produit nul), tableur (formules relatives, étirement).

**Questions classiques transposables à d'autres sujets** : ex. 1 Q1 (triangle 20-21-29, classique) ; ex. 1 Q4 (partage selon un ratio) ; ex. 1 Q5 (PGCD et sacs) ; ex. 2 Q2 (pourcentage d'augmentation) ; ex. 2 Q4a (confusion moyenne/médiane) ; ex. 2 Q4b (valeur manquante et moyenne) ; ex. 3 Q1a–Q1b (Pythagore + Thalès enchaînés) ; ex. 3 Q2 (angle et tangente) ; ex. 4 (tableau à double entrée, produits) ; ex. 5 (équation $f(x) = g(x)$ résolue par trois méthodes, dont deux incomplètes).
