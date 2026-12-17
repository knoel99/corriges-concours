# DNB Générale — Mathématiques — Amérique du Nord 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf52c05b92eb2cd44a13fe545f30e0230839db1a#diff-86f807e65309aea6e6580851e65c1272e6ef57bfac62e22a750d9754fb3d9f40) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — sujet d'Amérique du Nord (code 23GENMATAN1, durée 2 h 00, 100 points, 7 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — cinq situations indépendantes : décomposition en produit de facteurs premiers, probabilités dans un jeu de 32 cartes, développement et réduction, volume d'un prisme droit et conversion, agrandissement et aires ;
- **Exercice 2 (22 points)** — géométrie sur une figure : théorème de Pythagore et sa réciproque, théorème de Thalès, mesure d'un angle (cosinus), triangles semblables, aires d'un triangle et d'un quadrilatère ;
- **Exercice 3 (20 points)** — partie A : lecture d'un diagramme en barres et taux d'évolution entre 2020 et 2021 ; partie B : série statistique des prix d'hôtels (étendue, moyenne, médiane) ;
- **Exercice 4 (20 points)** — programmation par blocs (type Scratch) : construction d'un parallélogramme « pétale », puis d'un motif « Fleur » ;
- **Exercice 5 (18 points)** — piste d'hippodrome (deux segments et deux demi-cercles) : longueur d'un tour, vitesse moyenne et conversion m/s → km/h, choix d'une marque de gazon au coût minimum.

## Exercice 1 (20 points) — cinq situations indépendantes

### Q1 — Situation 1 : décomposer 780 en produit de facteurs premiers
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

### Q2a — Situation 2.a : probabilité d'obtenir le 8 de pique
#### Solution

Le jeu de 32 cartes contient une seule carte « 8 de pique », et le tirage est équiprobable :

$$\boxed{P(\text{8 de pique}) = \frac{1}{32}}$$

### Q2b — Situation 2.b : probabilité d'obtenir un roi ou un cœur
#### Solution

Il y a 4 rois et 8 cœurs dans le jeu, et le roi de cœur appartient aux deux : le nombre de cartes « roi ou cœur » est $4 + 8 - 1 = 11$.

$$
P(\text{roi ou cœur}) = \frac{11}{32}
$$

$$\boxed{P(\text{roi ou cœur}) = \frac{11}{32}}$$

### Q3 — Situation 3 : développer et réduire $A = (2x + 5)(3x - 4)$
#### Solution

Par double distributivité :

$$
A = (2x + 5)(3x - 4)
$$

$$
A = 6x^2 - 8x + 15x - 20
$$

$$\boxed{A = 6x^2 + 7x - 20}$$

### Q4a — Situation 4.a : volume du prisme droit, en cm³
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

### Q4b — Situation 4.b : convertir ce volume en litres
#### Solution

D'après le rappel de l'énoncé, $1\ \text{L} = 1\ \text{dm}^3$, et $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; la conversion s'écrit donc :

$$
V(\text{L}) = \frac{V(\text{cm}^3)}{1\,000}
$$

$$
\boxed{V = \frac{288\,000}{1\,000}\ \text{L} = 288\ \text{L}}
$$

### Q5 — Situation 5 : aire du polygone 2
#### Solution

Le polygone 2 est un agrandissement du polygone 1 de coefficient 3 : les longueurs sont multipliées par 3 et les **aires** par $3^2 = 9$.

$$
\mathcal{A}_2 = 3^2 \times \mathcal{A}_1 = 9 \times 11
$$

$$\boxed{\mathcal{A}_2 = 99\ \text{cm}^2}$$

## Exercice 2 (22 points) — figure (triangle LNA, points O et H)

On donne $AN = 13$ cm, $LN = 5$ cm et $AL = 12$ cm.

Le point O appartient à $[LN]$ et le point H à $[NA]$. On sait que $ON = 3$ cm. La figure code un angle droit en O, donc $(OH) \perp (LN)$.

### Q1 — Montrer que le triangle LNA est rectangle en L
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

D'après la **réciproque du théorème de Pythagore**, le triangle LNA est rectangle en L.

### Q2 — Montrer que la longueur OH est égale à 7,2 cm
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

### Q3 — Mesure de l'angle LNA (valeur approchée à l'unité près)
#### Solution

Le triangle LNA est rectangle en L (Q1) ; dans ce triangle, le cosinus de l'angle $\widehat{LNA}$ est le quotient du côté adjacent par l'hypoténuse :

$$
\cos(\widehat{LNA}) = \frac{LN}{AN} = \frac{5}{13}
$$

$$
\widehat{LNA} = \arccos\left(\frac{5}{13}\right) \approx 67{,}38°
$$

$$\boxed{\widehat{LNA} \text{ vaut environ } 67° \text{ à l'unité près}}$$

### Q4 — Pourquoi les triangles LNA et ONH sont-ils semblables ?
#### Solution

- $O \in [LN]$ et $H \in [NA]$, donc $\widehat{LNA}$ et $\widehat{ONH}$ sont le **même angle** ;
- $\widehat{HON} = \widehat{ALN} = 90^\circ$ d'après le codage en O et la question 1.

Les triangles LNA et ONH ont deux angles deux à deux égaux : ils sont **semblables**.

### Q5a — Aire du quadrilatère LOHA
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

(Vérification : LOHA est un trapèze de bases $OH = 7{,}2$ cm et $LA = 12$ cm et de hauteur $LO = LN - ON = 2$ cm, d'aire $\frac{7{,}2 + 12}{2} \times 2 = 19{,}2\ \text{cm}^2$.)

### Q5b — Proportion de l'aire du triangle LNA représentée par LOHA
#### Solution

$$
\frac{\mathcal{A}_{LOHA}}{\mathcal{A}_{LNA}} = \frac{19{,}2}{30} = 0{,}64
$$

$$\boxed{\text{LOHA représente } 64\ \% \text{ de l'aire du triangle LNA } \left(\text{soit } \frac{16}{25}\right)}$$

## Exercice 3 (20 points) — statistiques

**Partie A — Évolution du nombre de visiteurs sur le site touristique**

### Q1a — Nombre de visiteurs en 2010
#### Solution

La barre de 2010 atteint la graduation **300 000 visiteurs**.

### Q1b — Année où le nombre de visiteurs a été le plus élevé
#### Solution

La barre la plus haute correspond à l'année **2019**.

### Q2 — L'objectif de +15 % entre 2020 et 2021 est-il atteint ?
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

**Partie B — Étude des prix des hôtels de la ville**

### Q3 — Étendue des prix facturés
#### Solution

L'étendue est l'écart entre la valeur maximale et la valeur minimale :

$$
e = 500 - 60
$$

$$\boxed{e = 440\ \text{euros}}$$

### Q4 — Moyenne des prix facturés pour une nuit (arrondie à l'euro près)
#### Solution

La moyenne est la somme des prix pondérés par leurs effectifs, divisée par l'effectif total :

$$
\bar{x} = \frac{60 \times 1\,200 + 80 \times 1\,350 + 85 \times 1\,000 + 90 \times 1\,100 + 110 \times 1\,200 + 120 \times 1\,300 + 350 \times 900 + 500 \times 300}{1\,200 + 1\,350 + 1\,000 + 1\,100 + 1\,200 + 1\,300 + 900 + 300}
$$

$$
\bar{x} = \frac{1\,117\,000}{8\,350} \approx 133{,}77
$$

$$\boxed{\bar{x} \approx 134\ \text{euros} \text{ (arrondie à l'euro près)}}$$

### Q5 — « Au moins la moitié des nuits est facturée à moins de 100 € » : vrai ou faux ?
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

## Exercice 4 (20 points) — programmation par blocs et motif « Fleur »

Le parallélogramme KLMN a pour côtés $KL = 35$ pas et $LM = 20$ pas. Les angles intérieurs indiqués sur la figure mesurent 120° en L et 60° en M.

### Q1a — Construire le parallélogramme KLMN (1 cm pour 5 pas)
#### Solution

Échelle : 1 cm représente 5 pas, donc $KL = 35$ pas correspond à $35 \div 5 = 7$ cm et $LM = 20$ pas à $20 \div 5 = 4$ cm.

**Construction** — Tracer le segment horizontal $[KL]$ de longueur 7 cm, avec L à droite de K. En L, tracer au-dessus de $(KL)$ la demi-droite $[LM)$ telle que $\widehat{KLM} = 120^\circ$. Placer M à 4 cm de L sur cette demi-droite.

Tracer par M la parallèle à $(KL)$ et par K la parallèle à $(LM)$. Leur intersection est N. On obtient ainsi le parallélogramme **KLMN**.

### Q1b — Valeurs des lignes 4, 5, 6 et 7 du bloc « Pétale »
#### Solution

Le départ en K vers la droite est donné par l'énoncé. La ligne 2 place le stylo en position d'écriture et la ligne 3 répète deux fois les instructions suivantes.

- ligne 4 : **avancer de 35 pas** ;
- ligne 5 : **tourner à gauche de 60°** ;
- ligne 6 : **avancer de 20 pas** ;
- ligne 7 : **tourner à gauche de 120°**.

Au premier passage, le lutin trace $[KL]$ et $[LM]$. Au second, il trace $[MN]$ et $[NK]$. La dernière rotation en K le réoriente vers la droite.

### Q2a — Valeur de la ligne 2 du bloc « Fleur »
#### Solution

Le motif « Fleur » comporte 5 pétales, et la ligne 4 tourne de 72° avec $360 \div 72 = 5$ :

$$
\boxed{\text{Ligne 2 : répéter } 5 \text{ fois}}
$$

### Q2b — Expliquer le choix de la valeur « 72 » dans la ligne 4
#### Solution

Un tour complet autour du centre vaut 360°. Pour répartir 5 pétales régulièrement autour du centre, chaque pétale doit être décalé du précédent d'un angle de :

$$
\frac{360°}{5} = 72°
$$

Après chaque pétale, le lutin revient au centre. Les cinq rotations de la ligne 4 totalisent $5 \times 72^\circ = 360^\circ$ et lui font retrouver sa direction de départ.

### Q2c — Modifications des lignes 2 et 4 pour le nouveau motif
#### Solution

On compte **12 pétales** sur le nouveau motif. Comme $360^\circ \div 12 = 30^\circ$, on modifie les deux lignes du bloc « Fleur ».

- **Ligne 2** — répéter **12 fois**.
- **Ligne 4** — tourner **à droite de 30°**.

## Exercice 5 (18 points) — piste d'hippodrome

La piste est composée de deux segments de 850 m et de deux demi-cercles de rayon 40 m ; les deux demi-cercles forment un cercle complet de rayon 40 m.

### Q1 — Montrer que la longueur d'un tour de piste est d'environ 1 951 m
#### Solution

Longueur d'un tour :

$$
L = 2 \times 850 + 2\pi \times 40
$$

$$
L = 1\,700 + 80\pi \approx 1\,700 + 251{,}33
$$

$$\boxed{L \text{ est d'environ } 1\,951\ \text{m}}$$

### Q2a — Vitesse moyenne du cheval en m/s (valeur approchée à l'unité près)
#### Solution

Durée du tour : $t = 2\ \text{min}\ 9\ \text{s} = 129\ \text{s}$. Vitesse moyenne :

$$
v = \frac{L}{t} = \frac{1\,700 + 80\pi}{129} \approx \frac{1\,951{,}33}{129} \approx 15{,}13
$$

$$\boxed{v \approx 15\ \text{m/s} \text{ (valeur approchée à l'unité près)}}$$

### Q2b — Conversion de cette vitesse en km/h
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

### Q3 — Marque de gazon à choisir pour coûter le moins cher possible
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

## Bilan

- **Exercice 1** : décomposition en facteurs premiers par divisions successives ; probabilité d'un événement élémentaire ($\frac{1}{32}$) et décompte sans doublon ($4 + 8 - 1 = 11$ sur 32) ; double distributivité ($6x^2 + 7x - 20$).
  Volume d'un prisme droit $V = B \times h$ et conversion $1\ \text{L} = 1\ \text{dm}^3 = 1\,000\ \text{cm}^3$ ; agrandissement de coefficient $k$ : aires multipliées par $k^2$ (ici $9 \times 11 = 99\ \text{cm}^2$).
- **Exercice 2** : réciproque de Pythagore ($5^2 + 12^2 = 13^2$) ; théorème de Thalès ($\frac{ON}{LN} = \frac{OH}{LA} = \frac{3}{5}$ donc $OH = 7{,}2$ cm) ; cosinus dans le triangle rectangle ($\cos(\widehat{LNA}) = \frac{5}{13}$, angle ≈ 67°) ; similitude de triangles (deux angles égaux) et effet du rapport $k$ sur les aires ($k^2$) : LOHA = 30 − 10,8 = 19,2 cm², soit 64 % de l'aire de LNA.
- **Exercice 3** : lecture d'un diagramme en barres ; taux d'évolution $\frac{31\,826}{187\,216} \approx 17{,}0\ \% \geq 15\ \%$ (objectif atteint) ; étendue = max − min = 440 € ; moyenne pondérée ≈ 134 € ; médiane/effectif cumulé : 4 650 nuits sur 8 350 à moins de 100 € → affirmation vraie.
- **Exercice 4** : construction à l'échelle (1 cm pour 5 pas → 7 cm et 4 cm) ; bloc « Pétale » : avancer 35, tourner à gauche de 60°, avancer 20, tourner à gauche de 120° (boucle de 2) ; bloc « Fleur » : répéter 5 fois, tourner de $\frac{360°}{5} = 72°$ ; pour un motif à $n$ pétales : répéter $n$ fois et tourner de $\frac{360°}{n}$.
- **Exercice 5** : périmètre = 2 × 850 + 2π × 40 = 1 700 + 80π ≈ 1 951 m ; vitesse moyenne $v = \frac{d}{t}$ avec $t = 129$ s → ≈ 15 m/s, et $1\ \text{m/s} = 3{,}6\ \text{km/h}$ → ≈ 54 km/h ; achat optimal : arrondi supérieur du nombre de sacs puis coût total — marque B (16 085,70 €).
