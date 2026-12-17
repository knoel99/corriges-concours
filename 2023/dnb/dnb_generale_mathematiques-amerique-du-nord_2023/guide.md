# DNB Générale — Mathématiques — Amérique du Nord 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf52c05b92eb2cd44a13fe545f30e0230839db1a#diff-cd57fca1c999a02df9579d4a291b62a03f5dc93a458d0c9ad253d239201fb669) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — sujet d'Amérique du Nord (code 23GENMATAN1, durée 2 h 00, 100 points, 7 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix : 20 + 22 + 20 + 20 + 18 points.

**Découpage et notions mobilisées** :

- **Exercice 1 (20 points)** — cinq situations indépendantes : arithmétique (décomposition en produit de facteurs premiers), probabilité dans un univers équiprobable (jeu de 32 cartes, union de deux événements), calcul littéral (double distributivité), géométrie dans l'espace (volume d'un prisme droit, conversion d'unités de volume) et agrandissement (effet du coefficient sur les aires) ;
- **Exercice 2 (22 points)** — géométrie plane sur une figure : théorème de Pythagore et sa réciproque, théorème de Thalès, cosinus d'un angle aigu, triangles semblables, aires (triangle rectangle, différence d'aires, trapèze) ;
- **Exercice 3 (20 points)** — partie A : lecture d'un diagramme en barres et taux d'évolution d'une quantité entre 2020 et 2021 ; partie B : série statistique (étendue, moyenne pondérée, médiane et effectifs cumulés) ;
- **Exercice 4 (20 points)** — programmation par blocs (type Scratch) : tracer un parallélogramme avec une échelle donnée, compléter un bloc « Pétale », puis un bloc « Fleur » à cinq pétales (boucle et angle 360°/5) ;
- **Exercice 5 (18 points)** — grandeurs et mesures sur une piste d'hippodrome : périmètre (segments + cercle), vitesse moyenne et conversion m/s → km/h, achat au coût minimum (arrondi supérieur, comparaison de coûts totaux).

**Difficulté et gestion du temps** : 2 h pour cinq exercices indépendants, soit environ 20 à 25 minutes par exercice. Beaucoup de questions sont très rapides et rapportent des points sûrs : ne pas rester bloqué. **Questions abordables à ne pas laisser passer** : les cinq situations de l'exercice 1, les questions 1, 2, 4 et 5 de l'exercice 2 (la 3 demande la calculatrice), les questions 2, 3, 4, 5 de l'exercice 3, la question 2 de l'exercice 4, et les trois questions de l'exercice 5 (formules directes).

## Exercice 1 (20 points) — cinq situations indépendantes

**Rappel de cours** : un nombre premier est un entier naturel qui admet exactement deux diviseurs positifs (1 et lui-même). Tout entier naturel supérieur ou égal à 2 se décompose en un produit de facteurs premiers, unique à l'ordre des facteurs près.

Dans une expérience équiprobable, $P(\text{événement}) = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$. Chaque issue favorable ne doit être comptée qu'une fois.

Le volume d'un prisme droit vaut $V = B \times h$, où $B$ est l'aire de la base et $h$ la hauteur. On a $1\ \text{L} = 1\ \text{dm}^3 = 1\,000\ \text{cm}^3$.

Un agrandissement de coefficient $k$ multiplie les longueurs par $k$ et les aires par $k^2$.

### Q1 — Situation 1 : décomposer 780 en produit de facteurs premiers
> [!INDICATION]
> Diviser 780 par le plus petit nombre premier possible, recommencer avec le quotient, et ainsi de suite jusqu'à obtenir 1.

> [!INDICATION]
> Vérifier le résultat en développant le produit obtenu (il doit redonner 780).

#### Solution

On divise 780 par les nombres premiers croissants autant de fois que possible :

$$
780 = 2 \times 390
$$

$$
780 = 2 \times 2 \times 195
$$

$$
780 = 2^2 \times 3 \times 65
$$

$$
780 = 2^2 \times 3 \times 5 \times 13
$$

$$\boxed{780 = 2^2 \times 3 \times 5 \times 13}$$

> [!METHODE]
> Pour décomposer en facteurs premiers : divisions successives par 2, 3, 5, 7, 11… (les premiers croissants) ; on s'arrête quand le quotient vaut 1. Vérification rapide : $4 \times 3 \times 5 \times 13 = 780$.

### Q2a — Situation 2.a : probabilité d'obtenir le 8 de pique
> [!INDICATION]
> Combien de cartes du jeu de 32 cartes correspondent exactement à l'événement « obtenir le 8 de pique » ?

#### Solution

Le jeu de 32 cartes contient une seule carte « 8 de pique », et le tirage est équiprobable :

$$\boxed{P(\text{8 de pique}) = \frac{1}{32}}$$

> [!PIEGE]
> Ne pas confondre avec « obtenir un 8 » (qui aurait 4 issues favorables, une par famille) : ici la famille est imposée (pique).

### Q2b — Situation 2.b : probabilité d'obtenir un roi ou un cœur
> [!INDICATION]
> Compter les rois, compter les cœurs, puis se demander si ces deux ensembles ont une carte en commun.

> [!INDICATION]
> Après avoir compté tous les cœurs, combien de rois reste-t-il à ajouter ?

#### Solution

Il y a 4 rois et 8 cœurs dans le jeu, et le roi de cœur appartient aux deux : le nombre de cartes « roi ou cœur » est $4 + 8 - 1 = 11$.

$$
P(\text{roi ou cœur}) = \frac{11}{32}
$$

$$\boxed{P(\text{roi ou cœur}) = \frac{11}{32}}$$

> [!METHODE]
> Quand on additionne les nombres de rois et de cœurs, on compte le roi de cœur deux fois. Il faut donc le retrancher une fois.

### Q3 — Situation 3 : développer et réduire $A = (2x + 5)(3x - 4)$
> [!INDICATION]
> Distribuer chaque terme de la première parenthèse sur chaque terme de la seconde (double distributivité).

> [!INDICATION]
> Réduire en regroupant les termes de même degré.

#### Solution

Par double distributivité :

$$
A = (2x + 5)(3x - 4)
$$

$$
A = 6x^2 - 8x + 15x - 20
$$

$$\boxed{A = 6x^2 + 7x - 20}$$

> [!PIEGE]
> L'erreur classique est d'oublier un des quatre produits (par exemple $-8x$) ou de se tromper de signe sur $-4 \times 5 = -20$.

### Q4a — Situation 4.a : volume du prisme droit, en cm³
> [!INDICATION]
> Reconnaître la formule du volume d'un prisme droit : produit de l'aire de la base par la hauteur.

> [!INDICATION]
> Lire sur la figure les cotes du triangle de base et de l'arête latérale, calculer l'aire de la base, puis multiplier par la hauteur.

#### Solution

Le volume d'un prisme droit est le produit de l'aire de sa base par sa hauteur :

$$
V = B \times h
$$

La base est un triangle rectangle dont les côtés de l'angle droit mesurent 60 cm et 80 cm. Son aire vaut

$$
B = \frac{60 \times 80}{2} = 2\,400\ \text{cm}^2.
$$

La hauteur du prisme est la longueur de l'arête latérale, soit 120 cm. On obtient donc

$$
\boxed{V = 2\,400 \times 120 = 288\,000\ \text{cm}^3}.
$$

> [!METHODE]
> Volume d'un solide « droit » (prisme, cylindre) = aire de la base × hauteur. Toujours se demander d'abord : quelle est la base, quelle est la hauteur ?

### Q4b — Situation 4.b : convertir ce volume en litres
> [!INDICATION]
> Utiliser le rappel de l'énoncé et la correspondance entre dm³ et cm³.

#### Solution

D'après le rappel de l'énoncé, $1\ \text{L} = 1\ \text{dm}^3$, et $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; la conversion s'écrit donc :

$$
V(\text{L}) = \frac{V(\text{cm}^3)}{1\,000}
$$

$$
\boxed{V = \frac{288\,000}{1\,000}\ \text{L} = 288\ \text{L}}
$$

> [!PIEGE]
> $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ (car $1\ \text{dm} = 10\ \text{cm}$, donc $1\ \text{dm}^3 = 10^3\ \text{cm}^3$) : la conversion cm³ → L divise par 1 000, pas par 10 ni 100.

### Q5 — Situation 5 : aire du polygone 2
> [!INDICATION]
> Le polygone 2 est un agrandissement du polygone 1 : quel est l'effet d'un agrandissement de coefficient $k$ sur les aires ?

#### Solution

Le polygone 2 est un agrandissement du polygone 1 de coefficient 3 : les longueurs sont multipliées par 3 et les **aires** par $3^2 = 9$.

$$
\mathcal{A}_2 = 3^2 \times \mathcal{A}_1 = 9 \times 11
$$

$$\boxed{\mathcal{A}_2 = 99\ \text{cm}^2}$$

> [!METHODE]
> Pour un agrandissement ou une réduction de coefficient positif $k$, les longueurs sont multipliées par $k$, les aires par $k^2$ et les volumes par $k^3$. Ne jamais appliquer $k$ directement aux aires.

## Exercice 2 (22 points) — figure (triangle LNA, points O et H)

On donne $AN = 13$ cm, $LN = 5$ cm et $AL = 12$ cm.

Le point O appartient à $[LN]$ et le point H à $[NA]$. On sait que $ON = 3$ cm. La figure code un angle droit en O, donc $(OH) \perp (LN)$.

**Rappel de cours** : réciproque de Pythagore — si $AB^2 + AC^2 = BC^2$, alors le triangle ABC est rectangle en A.

Théorème de Thalès — si $O \in [LN]$, $H \in [NA]$ et $(OH) \parallel (LA)$, alors $\frac{ON}{LN} = \frac{OH}{LA} = \frac{NH}{NA}$.

Dans un triangle rectangle, pour un angle aigu $\widehat{A}$, $\cos(\widehat{A}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$.

Deux triangles sont semblables s'ils ont deux angles deux à deux égaux ; si le rapport de similitude est $k$, les aires sont multipliées par $k^2$. Aire d'un triangle rectangle : $\frac{\text{produit des deux côtés de l'angle droit}}{2}$.

### Q1 — Montrer que le triangle LNA est rectangle en L
> [!INDICATION]
> Comparer le carré du plus grand côté à la somme des carrés des deux autres.

> [!INDICATION]
> Conclure avec la réciproque du théorème de Pythagore (préciser en quel sommet est l'angle droit).

#### Solution

Calculons les carrés des trois longueurs :

$$
LN^2 = 5^2 = 25
$$

$$
LA^2 = 12^2 = 144
$$

$$
AN^2 = 13^2 = 169
$$

On constate que :

$$
\begin{aligned}
LN^2 + LA^2 &= 25 + 144 \\
             &= 169 \\
             &= AN^2
\end{aligned}
$$

D'après la **réciproque du théorème de Pythagore**, le triangle LNA est rectangle en L (le plus grand côté AN est l'hypoténuse).

> [!METHODE]
> Pour « montrer qu'un triangle est rectangle » quand on connaît les trois longueurs : vérifier $a^2 + b^2 = c^2$ avec $c$ le plus grand côté, puis conclure avec la réciproque de Pythagore.

### Q2 — Montrer que la longueur OH est égale à 7,2 cm
> [!INDICATION]
> Que permet de déduire l'angle droit codé en O, une fois la question 1 résolue ?

> [!INDICATION]
> Exprimer OH à partir de LA et du rapport ON/LN.

#### Solution

D'après la question 1, $(LA) \perp (LN)$. Comme $(OH) \perp (LN)$ également, les droites $(OH)$ et $(LA)$ sont parallèles.

Les points $O$ et $H$ appartiennent respectivement à $[LN]$ et $[NA]$. Le **théorème de Thalès** donne alors

$$
\frac{ON}{LN} = \frac{OH}{LA}
$$

$$
\frac{ON}{LN} = \frac{3}{5}
$$

Donc :

$$
\begin{aligned}
OH &= \frac{3}{5} \times LA \\
   &= \frac{3}{5} \times 12 \\
   &= \frac{36}{5}
\end{aligned}
$$

$$\boxed{OH = 7{,}2\ \text{cm}}$$

> [!PIEGE]
> Comparer chaque côté du petit triangle au côté correspondant du grand triangle. Les segments $[OH]$ et $[LA]$ sont parallèles, donc le rapport à utiliser est $\frac{OH}{LA}$ et non $\frac{OH}{AN}$.

### Q3 — Mesure de l'angle LNA (valeur approchée à l'unité près)
> [!INDICATION]
> Le triangle est rectangle en L (Q1) : dans ce triangle, quel rapport trigonométrique fait intervenir LN et AN ?

> [!INDICATION]
> Écrire ce rapport, puis utiliser la touche arccos (ou cos⁻¹) de la calculatrice ; ne pas oublier le degré comme unité.

#### Solution

Le triangle LNA est rectangle en L (Q1) ; dans ce triangle, le cosinus de l'angle $\widehat{LNA}$ est le quotient du côté adjacent par l'hypoténuse :

$$
\cos(\widehat{LNA}) = \frac{LN}{AN} = \frac{5}{13}
$$

$$
\widehat{LNA} = \arccos\left(\frac{5}{13}\right) \approx 67{,}38°
$$

$$\boxed{\widehat{LNA} \text{ vaut environ } 67° \text{ à l'unité près}}$$

> [!METHODE]
> Dans un triangle rectangle : cosinus = adjacent/hypoténuse, sinus = opposé/hypoténuse, tangente = opposé/adjacent (SOH-CAH-TOA). Ici on pouvait aussi utiliser $\tan(\widehat{LNA}) = \frac{LA}{LN} = \frac{12}{5}$.

### Q4 — Pourquoi les triangles LNA et ONH sont-ils semblables ?
> [!INDICATION]
> Chercher deux angles communs ou égaux : l'angle en N est partagé, et (OH) ∥ (LA) donne un autre angle égal (angles correspondants).

#### Solution

- $O \in [LN]$ et $H \in [NA]$, donc $\widehat{LNA}$ et $\widehat{ONH}$ sont le **même angle** ;
- $\widehat{HON} = \widehat{ALN} = 90^\circ$ d'après le codage en O et la question 1.

Les triangles LNA et ONH ont deux angles deux à deux égaux : ils sont **semblables** (le rapport de similitude est $\frac{ON}{LN} = \frac{3}{5}$).

> [!METHODE]
> Pour montrer que deux triangles sont semblables : chercher deux angles deux à deux égaux (angle partagé, angles correspondants avec des parallèles, angles alternes-internes…).

### Q5a — Aire du quadrilatère LOHA
> [!INDICATION]
> LOHA s'obtient en retirant le petit triangle ONH du grand triangle LNA : calculer d'abord l'aire de LNA.

> [!INDICATION]
> L'aire de ONH s'obtient à partir de celle de LNA : par quel facteur sont multipliées les aires de deux triangles semblables de rapport $k$ ?

#### Solution

Aire du triangle LNA (rectangle en L) :

$$
\begin{aligned}
\mathcal{A}_{LNA} &= \frac{LN \times LA}{2} \\
                  &= \frac{5 \times 12}{2} \\
                  &= 30\ \text{cm}^2
\end{aligned}
$$

Les triangles LNA et ONH sont semblables (Q4), de rapport $\frac{ON}{LN} = \frac{3}{5}$ ; les aires sont multipliées par le carré du rapport :

$$
\begin{aligned}
\mathcal{A}_{ONH} &= \left(\frac{3}{5}\right)^2 \times \mathcal{A}_{LNA} \\
                  &= \frac{9}{25} \times 30 \\
                  &= 10{,}8\ \text{cm}^2
\end{aligned}
$$

$$
\mathcal{A}_{LOHA} = \mathcal{A}_{LNA} - \mathcal{A}_{ONH} = 30 - 10{,}8
$$

$$\boxed{\mathcal{A}_{LOHA} = 19{,}2\ \text{cm}^2}$$

> [!METHODE]
> Autre méthode (vérification) : LOHA est un trapèze de bases parallèles $OH = 7{,}2$ cm et $LA = 12$ cm, de hauteur $LO = LN - ON = 2$ cm, d'aire $\frac{(7{,}2 + 12)}{2} \times 2 = 19{,}2\ \text{cm}^2$. Aire d'un trapèze = $\frac{(B + b)}{2} \times h$.

### Q5b — Proportion de l'aire du triangle LNA représentée par LOHA
> [!INDICATION]
> Faire le quotient de l'aire de LOHA par celle de LNA, et convertir en pourcentage.

#### Solution

$$
\frac{\mathcal{A}_{LOHA}}{\mathcal{A}_{LNA}} = \frac{19{,}2}{30} = 0{,}64
$$

$$\boxed{\text{LOHA représente } 64\ \% \text{ de l'aire du triangle LNA } \left(\text{soit } \frac{16}{25}\right)}$$

> [!PIEGE]
> La même proportion s'écrit $0{,}64$ ou $64\ \%$. Le dénominateur est l'aire de LNA, le triangle de référence.

## Exercice 3 (20 points) — statistiques

**Partie A — Évolution du nombre de visiteurs sur le site touristique**

**Rappel de cours** : dans un diagramme en barres, la hauteur de chaque barre se lit sur l'axe vertical gradué. Le taux d'évolution entre une valeur de départ strictement positive $V_D$ et une valeur d'arrivée $V_A$ vaut $\frac{V_A - V_D}{V_D}$. Il atteint l'objectif « au moins 15 % » si $V_A \geq V_D \times 1{,}15$.

### Q1a — Nombre de visiteurs en 2010
> [!INDICATION]
> Repérer la barre de l'année 2010 sur le diagramme et lire l'ordonnée de son sommet sur l'axe vertical (gradué par paliers de 50 000).

#### Solution

La barre de 2010 atteint la graduation **300 000 visiteurs**.

> [!METHODE]
> Lecture d'un diagramme en barres : toujours lire la valeur sur l'axe gradué, jamais « à l'œil » ; si le sommet tombe entre deux graduations, interpoler.

### Q1b — Année où le nombre de visiteurs a été le plus élevé
> [!INDICATION]
> Chercher la barre la plus haute du diagramme, puis lire l'année correspondante sur l'axe horizontal.

#### Solution

La barre la plus haute correspond à l'année **2019**.

### Q2 — L'objectif de +15 % entre 2020 et 2021 est-il atteint ?
> [!INDICATION]
> Calculer le taux d'évolution entre 187 216 (2020) et 219 042 (2021), en pourcentage, et le comparer à 15 %.

> [!INDICATION]
> On peut aussi calculer le seuil 187 216 × 1,15 et comparer 219 042 à ce seuil.

#### Solution

Taux d'évolution entre 2020 (187 216 visiteurs) et 2021 (219 042 visiteurs) :

$$
\begin{aligned}
\frac{219\,042 - 187\,216}{187\,216} &= \frac{31\,826}{187\,216} \\
&\approx 0{,}170 \\
&= 17{,}0\ \%
\end{aligned}
$$

Seuil de l'objectif de 15 % :

$$
187\,216 \times 1{,}15 = 215\,298{,}4
$$

Comme $219\,042 > 215\,298{,}4$ (soit un taux d'environ $17{,}0\ \% \geq 15\ \%$) :

$$\boxed{\text{L'objectif est atteint : la progression entre 2020 et 2021 est d'environ } 17{,}0\ \%.}$$

> [!METHODE]
> Deux façons équivalentes de vérifier « au moins +15 % » : taux d'évolution ≥ 15 %, ou valeur d'arrivée ≥ valeur de départ × 1,15. Toujours conclure par une phrase.

**Partie B — Étude des prix des hôtels de la ville**

**Rappel de cours** : l'étendue d'une série est max − min. Pour calculer la moyenne pondérée, on additionne les produits de chaque valeur par son effectif et on divise la somme par l'effectif total.

Une médiane est un nombre tel qu'au moins la moitié des valeurs lui sont inférieures ou égales et qu'au moins la moitié lui sont supérieures ou égales. Pour vérifier si au moins la moitié des prix sont strictement inférieurs à 100 €, on compare leur effectif cumulé à la moitié de l'effectif total.

### Q3 — Étendue des prix facturés
> [!INDICATION]
> L'étendue est la différence entre la plus grande et la plus petite valeur de la série.

#### Solution

$$
e = 500 - 60
$$

$$\boxed{e = 440\ \text{euros}}$$

### Q4 — Moyenne des prix facturés pour une nuit (arrondie à l'euro près)
> [!INDICATION]
> Calculer la somme des produits prix × effectif pour les huit classes, et l'effectif total (somme des effectifs).

> [!INDICATION]
> Diviser la première somme par la seconde, puis arrondir à l'euro près.

#### Solution

La moyenne est la somme des prix pondérés par leurs effectifs, divisée par l'effectif total :

$$
\bar{x} = \frac{60 \times 1\,200 + 80 \times 1\,350 + 85 \times 1\,000 + 90 \times 1\,100 + 110 \times 1\,200 + 120 \times 1\,300 + 350 \times 900 + 500 \times 300}{1\,200 + 1\,350 + 1\,000 + 1\,100 + 1\,200 + 1\,300 + 900 + 300}
$$

$$
\bar{x} = \frac{1\,117\,000}{8\,350} \approx 133{,}77
$$

$$\boxed{\bar{x} \approx 134\ \text{euros} \text{ (arrondie à l'euro près)}}$$

> [!PIEGE]
> Sans pondérer les huit prix par les effectifs, on obtiendrait $1\,395 \div 8 = 174{,}375$ €. Cela reviendrait à donner autant de poids à chaque tarif, quel que soit le nombre de nuits facturées à ce tarif.

### Q5 — « Au moins la moitié des nuits est facturée à moins de 100 € » : vrai ou faux ?
> [!INDICATION]
> Calculer l'effectif total, puis la moitié de cet effectif ; calculer l'effectif cumulé des prix strictement inférieurs à 100 € (60, 80, 85, 90).

> [!INDICATION]
> Comparer cet effectif cumulé à la moitié de l'effectif total ; on peut aussi chercher la médiane.

#### Solution

L'effectif total est $N = 8\,350$, donc la moitié vaut $4\,175$. L'effectif des nuits facturées à moins de 100 € (prix 60, 80, 85 et 90 €) est :

$$
1\,200 + 1\,350 + 1\,000 + 1\,100 = 4\,650
$$

Comme $4\,650 > 4\,175$, plus de la moitié des nuits est facturée à moins de 100 €. (La médiane vaut d'ailleurs 90 €, puisque les 4 175e et 4 176e valeurs de la série triée sont dans la classe à 90 €.) Proportion :

$$
\frac{4\,650}{8\,350} \approx 0{,}557
$$

$$\boxed{\text{L'affirmation est vraie : environ } 55{,}7\ \% \text{ des nuits sont facturées à moins de } 100\ \text{euros.}}$$

> [!METHODE]
> « Au moins la moitié » inclut le cas d'égalité. Pour un total de $N$ nuits, il suffit donc d'en compter au moins $N/2$ à un prix strictement inférieur à 100 €. Une médiane égale à 100 € ne permettrait pas à elle seule de conclure.

## Exercice 4 (20 points) — programmation par blocs et motif « Fleur »

**Rappel de cours** : quand le stylo est en position d'écriture, « avancer de n pas » trace un segment de n pas dans la direction courante. Le bloc « tourner de α degrés » change cette direction de α degrés, à gauche ou à droite selon la flèche. Après un tour complet, le lutin retrouve sa direction initiale. Pour que le tracé soit fermé, il doit aussi revenir à son point de départ.

Le parallélogramme KLMN a pour côtés $KL = 35$ pas et $LM = 20$ pas. Les angles intérieurs indiqués sur la figure mesurent 120° en L et 60° en M.

### Q1a — Construire le parallélogramme KLMN (1 cm pour 5 pas)
> [!INDICATION]
> Convertir les longueurs en pas en centimètres grâce à l'échelle « 1 cm pour 5 pas ».

> [!INDICATION]
> Tracer un premier côté, puis utiliser le rapporteur pour l'angle de 120° en L, et compléter le parallélogramme (côtés opposés parallèles et de même longueur).

#### Solution

Échelle : 1 cm représente 5 pas, donc $KL = 35$ pas correspond à $35 \div 5 = 7$ cm et $LM = 20$ pas à $20 \div 5 = 4$ cm.

**Construction** — Tracer le segment horizontal $[KL]$ de longueur 7 cm, avec L à droite de K. En L, tracer au-dessus de $(KL)$ la demi-droite $[LM)$ telle que $\widehat{KLM} = 120^\circ$. Placer M à 4 cm de L sur cette demi-droite.

Tracer par M la parallèle à $(KL)$ et par K la parallèle à $(LM)$. Leur intersection est N. On obtient ainsi le parallélogramme **KLMN**.

> [!METHODE]
> Pour construire un parallélogramme connaissant deux côtés consécutifs et un angle : tracer le premier côté, l'angle au sommet, le deuxième côté, puis le quatrième sommet par parallélisme (ou avec le compas : reporter les longueurs).

### Q1b — Valeurs des lignes 4, 5, 6 et 7 du bloc « Pétale »
> [!INDICATION]
> Exécuter le tracé pas à pas en partant de K orienté vers la droite : quelles longueurs avance-t-on, et de quels angles tourne-t-on à chaque sommet ?

> [!INDICATION]
> Repérer les angles intérieurs en L et en M. À chaque sommet, soustraire l'angle intérieur de 180° pour obtenir l'angle de rotation.

#### Solution

Le départ en K vers la droite est donné par l'énoncé. La ligne 2 place le stylo en position d'écriture et la ligne 3 répète deux fois les instructions suivantes.

- ligne 4 : **avancer de 35 pas** ;
- ligne 5 : **tourner à gauche de 60°** ;
- ligne 6 : **avancer de 20 pas** ;
- ligne 7 : **tourner à gauche de 120°**.

Au premier passage, le lutin trace $[KL]$ et $[LM]$. Au second, il trace $[MN]$ et $[NK]$. La dernière rotation en K le réoriente vers la droite.

> [!PIEGE]
> Le bloc « tourner » utilise l'angle **extérieur**. En L, le lutin tourne de $180^\circ - 120^\circ = 60^\circ$. En M, il tourne de $180^\circ - 60^\circ = 120^\circ$.

### Q2a — Valeur de la ligne 2 du bloc « Fleur »
> [!INDICATION]
> Combien de pétales comporte le motif « Fleur » ? La ligne 4 tourne de 72° : quel lien avec 360° ?

#### Solution

Le motif « Fleur » comporte 5 pétales, et la ligne 4 tourne de 72° avec $360 \div 72 = 5$ :

$$
\boxed{\text{Ligne 2 : répéter } 5 \text{ fois}}
$$

### Q2b — Expliquer le choix de la valeur « 72 » dans la ligne 4
> [!INDICATION]
> Un tour complet autour du centre vaut 360° ; répartir 5 pétales régulièrement autour du centre, c'est partager 360° en combien de parts égales ?

#### Solution

Un tour complet autour du centre vaut 360°. Pour répartir 5 pétales régulièrement autour du centre, chaque pétale doit être décalé du précédent d'un angle de :

$$
\frac{360°}{5} = 72°
$$

Après chaque pétale, le lutin revient au centre. Les cinq rotations de la ligne 4 totalisent $5 \times 72^\circ = 360^\circ$ et lui font retrouver sa direction de départ.

> [!METHODE]
> Le bloc « Pétale » ramène le lutin au centre avec son orientation initiale. Pour répartir $n$ pétales régulièrement, répéter $n$ fois le bloc « Pétale » suivi d'une rotation de $360^\circ/n$.

### Q2c — Modifications des lignes 2 et 4 pour le nouveau motif
> [!INDICATION]
> Compter les pétales du nouveau motif proposé par la figure.

> [!INDICATION]
> Ligne 2 = nombre de pétales ; ligne 4 = 360° divisé par ce nombre.

#### Solution

On compte **12 pétales** sur le nouveau motif. Comme $360^\circ \div 12 = 30^\circ$, on modifie les deux lignes du bloc « Fleur ».

- **Ligne 2** — répéter **12 fois**.
- **Ligne 4** — tourner **à droite de 30°**.

## Exercice 5 (18 points) — piste d'hippodrome

**Rappel de cours** : le périmètre d'un cercle de rayon $R$ vaut $2\pi R$ (deux demi-cercles de même rayon forment un cercle complet). La vitesse moyenne vaut $v = \frac{d}{t}$. Conversions : $1\ \text{m/s} = 3{,}6\ \text{km/h}$ (car 1 m en 1 s = 3 600 m en 3 600 s = 3,6 km en 1 h) ; pour une durée en minutes/secondes, convertir en secondes. Pour un achat couvrant toute une surface : nombre d'articles = arrondi **supérieur** de la surface divisée par la surface couverte par un article, puis coût total = nombre × prix unitaire.

### Q1 — Montrer que la longueur d'un tour de piste est d'environ 1 951 m
> [!INDICATION]
> La piste = deux segments de 850 m + deux demi-cercles de rayon 40 m. Combien vaut le périmètre des deux demi-cercles réunis ?

> [!INDICATION]
> Calculer 2 × 850 + 2π × 40, avec π ≈ 3,14159, et conclure.

#### Solution

Longueur d'un tour :

$$
L = 2 \times 850 + 2\pi \times 40
$$

$$
L = 1\,700 + 80\pi \approx 1\,700 + 251{,}33
$$

$$\boxed{L \text{ est d'environ } 1\,951\ \text{m}}$$

> [!METHODE]
> Deux demi-cercles de même rayon = un cercle complet : périmètre $2\pi R$. Ici $2\pi \times 40 = 80\pi \approx 251{,}33$ m.

### Q2a — Vitesse moyenne du cheval en m/s (valeur approchée à l'unité près)
> [!INDICATION]
> Convertir la durée 2 min 9 s en secondes, puis appliquer v = d/t.

> [!INDICATION]
> Pour arrondir la vitesse à l'unité, examiner le chiffre des dixièmes du quotient.

#### Solution

Durée du tour : $t = 2\ \text{min}\ 9\ \text{s} = 129\ \text{s}$. Vitesse moyenne :

$$
v = \frac{L}{t} = \frac{1\,700 + 80\pi}{129} \approx \frac{1\,951{,}33}{129} \approx 15{,}13
$$

$$\boxed{v \approx 15\ \text{m/s} \text{ (valeur approchée à l'unité près)}}$$

> [!PIEGE]
> Ne pas oublier de convertir les minutes en secondes (2 min 9 s = 129 s, pas 2,9 s) ; ne pas diviser la durée par la distance.

### Q2b — Conversion de cette vitesse en km/h
> [!INDICATION]
> Quelle relation relie 1 m/s et les km/h ?

#### Solution

Comme $1\ \text{m/s} = 3{,}6\ \text{km/h}$, la conversion de la valeur arrondie en 2a donne

$$
\boxed{15\ \text{m/s} = (15 \times 3{,}6)\ \text{km/h} = 54\ \text{km/h}}
$$

En conservant la longueur exacte du tour jusqu'à la conversion, on obtient

$$
\frac{1\,700 + 80\pi}{129} \times 3{,}6 \approx 54{,}46\ \text{km/h},
$$

soit également **54 km/h** à l'unité près.

> [!METHODE]
> Conversion m/s → km/h : multiplier par 3,6. Conversion inverse : diviser par 3,6. À retenir par cœur.

### Q3 — Marque de gazon à choisir pour coûter le moins cher possible
> [!INDICATION]
> Pour chaque marque, calculer le nombre de sacs nécessaires (attention : il faut couvrir toute la surface, donc arrondir au nombre entier supérieur), puis le coût total.

> [!INDICATION]
> Comparer les trois coûts totaux et conclure par la marque la moins chère.

#### Solution

Il faut couvrir toute la surface de $73\,027\ \text{m}^2$ : le nombre de sacs est l'arrondi **supérieur** de $\frac{73\,027}{\text{surface couverte par sac}}$.

Marque A (500 m², 141,95 €) :

$$
\frac{73\,027}{500} = 146{,}054 \quad\text{donc il faut } 147\ \text{sacs}.
$$

$$
147 \times 141{,}95 = 20\,866{,}65\ \text{euros}
$$

Marque B (400 m², 87,90 €) :

$$
\frac{73\,027}{400} = 182{,}5675 \quad\text{donc il faut } 183\ \text{sacs}.
$$

$$
183 \times 87{,}90 = 16\,085{,}70\ \text{euros}
$$

Marque C (300 m², 66,50 €) :

$$
\frac{73\,027}{300} \approx 243{,}4233 \quad\text{donc il faut } 244\ \text{sacs}.
$$

$$
244 \times 66{,}50 = 16\,226{,}00\ \text{euros}
$$

Comparaison : $16\,085{,}70\ \text{euros} < 16\,226{,}00\ \text{euros} < 20\,866{,}65\ \text{euros}$.

$$\boxed{\text{Il faut choisir la marque B, pour un coût total de } 16\,085{,}70\ \text{euros.}}$$

> [!PIEGE]
> Deux pièges : arrondir le nombre de sacs **au supérieur** (146 sacs de A ne couvriraient que 73 000 m² < 73 027 m²), et comparer les **coûts totaux**, pas seulement les prix au sac (le sac C est le moins cher à l'unité, mais la marque B revient moins cher au total).

## Bilan

**Méthodes à retenir** :

- **Arithmétique et calcul littéral** (exercice 1) : décomposition en facteurs premiers par divisions successives ; décompte des cartes favorables sans doublon ; double distributivité ; volume d'un prisme droit $V = B \times h$ et conversion $1\ \text{L} = 1\,000\ \text{cm}^3$ ; agrandissement de rapport $k$ : aires × $k^2$ (Q5 : $9 \times 11 = 99\ \text{cm}^2$).
- **Géométrie plane** (exercice 2) : réciproque de Pythagore ($5^2 + 12^2 = 13^2$) ; théorème de Thalès ($\frac{ON}{LN} = \frac{OH}{LA}$, donc $OH = 7{,}2$ cm) ; cosinus dans le triangle rectangle ($\cos(\widehat{LNA}) = \frac{5}{13}$ → angle ≈ 67°) ; similitude (deux angles égaux) et aires × $k^2$ : LOHA = 30 − 10,8 = 19,2 cm², soit 64 % de LNA.
- **Statistiques** (exercice 3) : lecture d'un diagramme en barres sur l'axe gradué ; taux d'évolution $\frac{V_A - V_D}{V_D} \approx 17{,}0\ \% \geq 15\ \%$ ; étendue = max − min ; moyenne pondérée par les effectifs (≈ 134 €) ; médiane/effectifs cumulés (4 650 ≥ 4 175, affirmation vraie).
- **Programmation par blocs** (exercice 4) : échelle 1 cm pour 5 pas → 7 cm et 4 cm ; bloc « Pétale » : avancer 35, tourner à gauche de 60°, avancer 20, tourner à gauche de 120° (boucle de 2) ; bloc « Fleur » : répéter 5 fois, tourner de $\frac{360°}{5} = 72°$ ; pour $n$ pétales : répéter $n$ fois et tourner de $\frac{360°}{n}$.
- **Grandeurs et mesures** (exercice 5) : périmètre de la piste = 2 × 850 + 2π × 40 ≈ 1 951 m ; vitesse moyenne $v = \frac{d}{t}$ avec $t = 129$ s → ≈ 15 m/s, puis × 3,6 → ≈ 54 km/h ; achat optimal : arrondi supérieur du nombre de sacs, comparaison des coûts totaux → marque B (16 085,70 €).

**Pré-requis à revoir** : divisions par les nombres premiers, double distributivité, théorème de Pythagore et sa réciproque, théorème de Thalès, trigonométrie dans le triangle rectangle (cosinus), triangles semblables, lecture de diagrammes et taux d'évolution, moyenne/étendue/médiane d'une série statistique, périmètre du cercle, vitesse moyenne et conversions d'unités, arrondis supérieurs dans les problèmes de pavage/achat.

**Questions classiques transposables à d'autres sujets** : Q2b (décompte des issues favorables), Q5 (effet de $k^2$ sur les aires), Q1–Q2 de l'exercice 2 (Pythagore réciproque + Thalès), Q5a de l'exercice 2 (aire par différence et triangles semblables), Q2 et Q5 de l'exercice 3 (taux d'évolution, médiane), Q2a–Q2c de l'exercice 4 (boucle et angle 360°/n), Q1–Q3 de l'exercice 5 (périmètre cercle, vitesse moyenne, conversion, coût minimum avec arrondi supérieur).
