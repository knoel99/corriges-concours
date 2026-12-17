# DNB Générale — Mathématiques (septembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e8033ca4edebf8f1f7aa6c4c03e53061d0bba8ce#diff-d8bb1905304c3765a2460aa356adde13b7252bdd8aa821ed9b6ae6c321468c99) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2025 (code 25GENMATMEAG3, durée 2 h 00, 100 points, 8 pages). L'utilisation de la calculatrice avec mode examen actif est autorisée (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — la playlist d'Aurélie : effectifs, durée moyenne, probabilités (équiprobabilité, événement contraire, événement « numéro premier ») ;
- **Exercice 2 (18 points)** — questionnaire à choix multiple en six questions : étendue d'une série, volume de 1 L, écriture scientifique, ratio 3:2, pourcentage de réduction, forme factorisée ;
- **Exercice 3 (22 points)** — géométrie dans le plan : théorème de Thalès, réciproque du théorème de Pythagore, trigonométrie dans le triangle rectangle, triangles semblables ;
- **Exercice 4 (20 points)** — temps de filtration d'une piscine : fonction affine, proportionnalité, image, équation, consommation électrique et coût ;
- **Exercice 5 (20 points)** — dessus de table carré : aires et pourcentage, transformation géométrique, programmation par blocs (type Scratch).

## Exercice 1 (20 points) — La playlist d'Aurélie

Aurélie a sélectionné 22 chansons : 9 chants de Noël, 6 comptines et des berceuses. Le temps d'écoute total est de 55 minutes.

### Q1
#### Solution
La liste contient 22 chansons au total, dont 9 chants de Noël et 6 comptines. Le nombre de berceuses est :

$$
\begin{aligned}
22 - 9 - 6 &= \boxed{7}.
\end{aligned}
$$

**Il y a 7 berceuses dans la liste.**

### Q2
#### Solution
La durée moyenne d'une chanson est le quotient de la durée totale par l'effectif total :

$$
\begin{aligned}
\frac{55}{22} &= \boxed{2{,}5 \text{ min}}.
\end{aligned}
$$

Comme $0{,}5$ min $= 30$ s :

**La durée moyenne d'une chanson est 2 min 30 s.**

### Q3a
#### Solution
Chaque chanson a la même probabilité d'être choisie. Il y a 6 comptines parmi 22 chansons, donc :

$$
\begin{aligned}
P(\text{comptine}) &= \frac{6}{22} \\
&= \boxed{\frac{3}{11}}.
\end{aligned}
$$

### Q3b
#### Solution
L'événement « ne pas écouter une berceuse » est l'événement contraire de « écouter une berceuse » :

$$
\begin{aligned}
P(\text{non berceuse}) &= 1 - \frac{7}{22} \\
&= \frac{22 - 7}{22} \\
&= \boxed{\frac{15}{22}}.
\end{aligned}
$$

### Q3c
#### Solution
Les nombres premiers compris entre 1 et 22 sont 2, 3, 5, 7, 11, 13, 17 et 19 : il y en a 8. Donc :

$$
\begin{aligned}
P(\text{numéro premier}) &= \frac{8}{22} \\
&= \frac{4}{11}.
\end{aligned}
$$

Comparons $\frac{4}{11}$ et $\frac{1}{3}$ en réduisant au même dénominateur :

$$
\begin{aligned}
\frac{4}{11} - \frac{1}{3} &= \frac{12}{33} - \frac{11}{33} \\
&= \frac{1}{33} \\
&> 0.
\end{aligned}
$$

**Oui : la probabilité $\frac{4}{11}$ est strictement supérieure à $\frac{1}{3}$.**

## Exercice 2 (18 points) — Questionnaire à choix multiple

Pour chaque question, une seule réponse est exacte.

### Q1
#### Solution
L'étendue de la série 4 ; 8 ; 11 ; 7 ; 2 ; 3 ; 14 est :

$$
14 - 2 = \boxed{12}.
$$

**Réponse C.**

### Q2
#### Solution
$$
1 \text{ L} = \boxed{1 \text{ dm}^3}.
$$

**Réponse C.**

### Q3
#### Solution
$$
8{,}6 \times 10^{-4} = \boxed{0{,}000\,86}.
$$

**Réponse B.**

### Q4
#### Solution
Le ratio 3:2 donne largeur $= 90 \times \frac{2}{3}$ :

$$
90 \times \frac{2}{3} = \boxed{60 \text{ cm}}.
$$

**Réponse D.**

### Q5
#### Solution
Le pourcentage de réduction est :

$$
\begin{aligned}
\frac{75 - 60}{75} &= \frac{15}{75} \\
&= 0{,}20 \\
&= \boxed{20\,\%}.
\end{aligned}
$$

**Réponse D.**

### Q6
#### Solution
$4x^2 - 25$ est de la forme $a^2 - b^2$ avec $a = 2x$ et $b = 5$ :

$$
4x^2 - 25 = \boxed{(2x - 5)(2x + 5)}.
$$

**Réponse B.**

## Exercice 3 (22 points) — Géométrie

Données : ABC est un triangle rectangle en B ; les points B, E et C sont alignés ainsi que les points A, D, F et C ; les droites (BD) et (EF) sont parallèles ; AB = 10 cm, BC = 7,5 cm, BE = 3 cm, BD = 6 cm et CF = 2,7 cm.

### Q1a
#### Solution
Sur la figure, E appartient au segment $[BC]$. On peut donc soustraire BE de BC pour obtenir CE.

$$
\begin{aligned}
CE &= BC - BE \\
&= 7{,}5 - 3 \\
&= \boxed{4{,}5 \text{ cm}}.
\end{aligned}
$$

### Q1b
#### Solution
Dans le triangle CBD, le point E appartient à [CB], le point F appartient à [CD] (car A, D, F, C sont alignés dans cet ordre) et (EF) ∥ (BD). D'après le **théorème de Thalès** :

$$
\frac{EF}{BD} = \frac{CE}{CB}.
$$

On en déduit :

$$
\begin{aligned}
EF &= BD \times \frac{CE}{CB} \\
&= 6 \times \frac{4{,}5}{7{,}5} \\
&= 6 \times 0{,}6 \\
&= \boxed{3{,}6 \text{ cm}}.
\end{aligned}
$$

### Q2
#### Solution
Dans le triangle CEF, les trois côtés mesurent CE = 4,5 cm, CF = 2,7 cm et EF = 3,6 cm. Calculons :

$$
\begin{aligned}
CF^2 + EF^2 &= 2{,}7^2 + 3{,}6^2 \\
&= 7{,}29 + 12{,}96 \\
&= 20{,}25
\end{aligned}
$$

et d'autre part :

$$
CE^2 = 4{,}5^2 = 20{,}25.
$$

On constate que $CF^2 + EF^2 = CE^2$ : d'après la **réciproque du théorème de Pythagore**, le triangle CEF est rectangle en F (le plus grand côté est [CE], donc l'angle droit est en F).

### Q3a
#### Solution
Le triangle ABC est rectangle en B, donc :

$$
\begin{aligned}
\tan(\widehat{BCA}) &= \frac{\text{côté opposé}}{\text{côté adjacent}} \\
&= \frac{AB}{BC} \\
&= \frac{10}{7{,}5} \\
&= \frac{4}{3}.
\end{aligned}
$$

À la calculatrice :

$$
\widehat{BCA} = \arctan\left(\frac{4}{3}\right) \approx 53{,}13°.
$$

**Arrondi au degré : $\widehat{BCA} \approx \boxed{53°}$.**

### Q3b
#### Solution
**Oui, les triangles ABC et CEF sont semblables.** Comme $E \in [CB]$ et $F \in [CA]$, les deux triangles ont le même angle en C, soit $\widehat{BCA} = \widehat{ECF}$. De plus, le triangle ABC est rectangle en B et le triangle CEF est rectangle en F (Q2). Deux angles égaux suffisent à conclure (correspondance C ↔ C, B ↔ F, A ↔ E).

Vérification par les côtés : d'après le théorème de Pythagore dans ABC,

$$
\begin{aligned}
CA &= \sqrt{AB^2 + BC^2} \\
&= \sqrt{10^2 + 7{,}5^2} \\
&= \sqrt{156{,}25} \\
&= 12{,}5 \text{ cm}.
\end{aligned}
$$

On a bien les rapports suivants entre les côtés correspondants.

$$
\begin{aligned}
\frac{CB}{CF} &= \frac{25}{9} \\
\frac{CA}{CE} &= \frac{25}{9} \\
\frac{AB}{FE} &= \frac{25}{9}
\end{aligned}
$$

(avec $\frac{7{,}5}{2{,}7} = \frac{12{,}5}{4{,}5} = \frac{10}{3{,}6} = \frac{25}{9}$).

Les trois rapports sont égaux : les triangles sont semblables, de rapport $\frac{25}{9}$.

## Exercice 4 (20 points) — Filtration de la piscine

Le temps quotidien de filtration (en h) se calcule à partir de la température de l'eau $x$ (en °C) : on ajoute 4 à la température, puis on multiplie le résultat par 0,5.

### Q1
#### Solution
Pour une température de 26 °C :

$$
(26 + 4) \times 0{,}5 = 30 \times 0{,}5 = \boxed{15 \text{ h}}.
$$

**Pour 26 °C, le temps de filtration est bien de 15 h.**

### Q2
#### Solution
En notant $x$ la température de l'eau, le temps de filtration vaut $(x + 4) \times 0{,}5$, que l'on développe :

$$
\begin{aligned}
(x + 4) \times 0{,}5 &= 0{,}5x + 4 \times 0{,}5 \\
&= \boxed{0{,}5x + 2}.
\end{aligned}
$$

### Q3a
#### Solution
La fonction $f : x \mapsto 0{,}5x + 2$ est affine, mais $f(0) = 2 \neq 0$ : sa courbe représentative est une droite qui ne passe pas par l'origine. **Le temps de filtration n'est pas proportionnel à la température de l'eau** (la proportionnalité exigerait une droite passant par l'origine).

### Q3b
#### Solution
$$
f(10) = 0{,}5 \times 10 + 2 = \boxed{7}.
$$

**L'image de 10 par $f$ est 7** (soit un temps de filtration de 7 h pour une eau à 10 °C).

### Q4
#### Solution
$$
\begin{aligned}
0{,}5x + 2 &= 17 \\
0{,}5x &= 15 \\
x &= \boxed{30}.
\end{aligned}
$$

**Interprétation** : lorsque la température de l'eau de la piscine atteint 30 °C, le temps de filtration conseillé est de 17 h.

### Q5
#### Solution
Du 1er juillet au 31 août inclus, il y a $31 + 31 = 62$ jours de filtration. D'après le document 3, la consommation électrique de la pompe est :

$$
\begin{aligned}
E &= 0{,}8 \times 16 \times 62 \\
&= \boxed{793{,}6 \text{ kWh}}.
\end{aligned}
$$

D'après le document 2 (prix d'un kWh : 0,23 €), la dépense est :

$$
\begin{aligned}
793{,}6 \times 0{,}23 &= \boxed{182{,}528\,\text{euros}}.
\end{aligned}
$$

**La dépense liée au fonctionnement de la filtration sur cette période est d'environ 182,53 €.**

## Exercice 5 (20 points) — Le dessus de la table et Scratch

Le dessus d'une table carrée de côté 80 cm est composé de quatre plaques rectangulaires en bois identiques (longueur 60 cm, largeur 20 cm) et d'une plaque carrée en verre au centre.

### Q1
#### Solution
Le dessus de la table est un carré de côté 80 cm, donc son aire est :

$$
\begin{aligned}
\mathcal{A}_{\text{table}} &= 80^2 \\
&= \boxed{6\,400 \text{ cm}^2}.
\end{aligned}
$$

### Q2
#### Solution
L'aire d'une plaque en bois est $60 \times 20 = 1\,200$ cm² ; l'aire totale des quatre plaques en bois est :

$$
4 \times 1\,200 = 4\,800 \text{ cm}^2.
$$

L'aire de la plaque en verre est donc :

$$
\begin{aligned}
\mathcal{A}_{\text{verre}} &= 6\,400 - 4\,800 \\
&= 1\,600 \text{ cm}^2.
\end{aligned}
$$

Sa proportion dans l'aire totale est :

$$
\begin{aligned}
\frac{1\,600}{6\,400} &= \frac{1}{4} \\
&= \boxed{0{,}25 = 25\,\%}.
\end{aligned}
$$

**L'aire de la plaque en verre représente bien 25 % de l'aire totale du dessus de la table.**

### Q3
#### Solution
Les quatre plaques en bois sont identiques et disposées symétriquement autour de la plaque centrale carrée : pour passer du rectangle n°1 au rectangle n°2, deux plaques voisines, on tourne d'un quart de tour autour du centre de la table.

**La transformation est une rotation d'un quart de tour (90°) autour du centre de la table, dans le sens inverse des aiguilles d'une montre.**

### Q4a
#### Solution
- Ligne 3 — répéter **2 fois**.
- Ligne 5 — tourner **de 90° vers la gauche**.
- Ligne 6 — avancer **de 20 pas**.

Chaque passage dans la boucle trace deux côtés consécutifs, de 60 puis de 20 pas. Après deux passages et quatre quarts de tour, le lutin retrouve son point de départ et son orientation initiale.

### Q4b
#### Solution
**Le programme C** trace la vue du dessus de la table. À la fin du bloc « Rectangle », le lutin revient à son point de départ et relève le stylo. Il avance alors de **80 pas**, soit la longueur d'un côté de la table, puis tourne de **90° vers la gauche**.

Les quatre répétitions placent ainsi un rectangle à chaque coin. Leurs bords intérieurs délimitent le carré central de $80 - 2 \times 20 = 40$ pas de côté.

## Bilan

- **Exercice 1** : effectifs (22 = 9 + 6 + 7) ; moyenne $\frac{55}{22} = 2{,}5$ min = 2 min 30 s ; en situation d'équiprobabilité, on obtient $\frac{6}{22} = \frac{3}{11}$, $\frac{15}{22}$ (contraire), $\frac{8}{22} = \frac{4}{11}$ pour les numéros premiers (2, 3, 5, 7, 11, 13, 17, 19), et $\frac{4}{11} > \frac{1}{3}$ car $\frac{4}{11} - \frac{1}{3} = \frac{1}{33} > 0$.
- **Exercice 2 (QCM)** : étendue 12 (C) ; 1 L = 1 dm³ (C) ; $8{,}6 \times 10^{-4} = 0{,}000\,86$ (B) ; largeur 60 cm (D) ; réduction 20 % (D) ; $4x^2 - 25 = (2x-5)(2x+5)$ (B).
- **Exercice 3** : CE = 7,5 − 3 = 4,5 cm ; Thalès dans le triangle CBD avec (EF) ∥ (BD) : $EF = 6 \times \frac{4{,}5}{7{,}5} = 3{,}6$ cm ; réciproque de Pythagore ($2{,}7^2 + 3{,}6^2 = 4{,}5^2$) : CEF rectangle en F ; $\tan(\widehat{BCA}) = \frac{10}{7{,}5} = \frac{4}{3}$ donc $\widehat{BCA} \approx 53°$ ; ABC et CEF semblables (angle C commun, angles droits en B et F, rapport $\frac{25}{9}$).
- **Exercice 4** : $f(x) = (x+4) \times 0{,}5 = 0{,}5x + 2$ ; $f(26) = 15$ h ; $f$ affine non proportionnelle ($f(0) = 2 \neq 0$) ; $f(10) = 7$ ; $0{,}5x + 2 = 17 \Rightarrow x = 30$ °C.
  - En 62 jours, la pompe consomme $0{,}8 \times 16 \times 62 = 793{,}6$ kWh, pour un coût de $793{,}6 \times 0{,}23 \approx 182{,}53$ €.
- **Exercice 5** : aire du carré $80^2 = 6\,400$ cm² ; aire du verre $6\,400 - 4 \times 1\,200 = 1\,600$ cm², soit 25 % ; rotation d'un quart de tour autour du centre. Dans Scratch, les lignes 3, 5 et 6 reçoivent respectivement 2, 90 et 20. Le programme C déplace le lutin de 80 pas entre deux rectangles et laisse un carré central de 40 pas de côté.
