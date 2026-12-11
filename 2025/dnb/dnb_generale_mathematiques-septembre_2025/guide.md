# DNB Générale — Mathématiques (septembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2025 (code 25GENMATMEAG3, durée 2 h 00, 100 points, 8 pages). La calculatrice est autorisée avec mode examen actif (ou « type collège ») ; le dictionnaire est interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix.

**Découpage et notions mobilisées** :

- **Exercice 1 (20 points)** — probabilités sur un effectif : calcul d'effectif restant, moyenne d'une série, probabilité en situation d'équiprobabilité, événement contraire, probabilité d'un événement défini par une propriété arithmétique (nombres premiers) ;
- **Exercice 2 (18 points)** — QCM de six questions : étendue d'une série statistique, conversion d'unités de volume, écriture scientifique, partage selon un ratio, taux d'évolution (pourcentage de réduction), identité remarquable $a^2 - b^2$ ;
- **Exercice 3 (22 points)** — géométrie dans le plan : théorème de Thalès dans un triangle, réciproque du théorème de Pythagore, trigonométrie (tangente) dans le triangle rectangle, triangles semblables ;
- **Exercice 4 (20 points)** — fonction affine $f(x) = 0{,}5x + 2$ : vérification, proportionnalité, image, équation du premier degré, puis application au calcul d'une consommation électrique (kWh) et d'un coût ;
- **Exercice 5 (20 points)** — aires d'un carré et de rectangles, pourcentage d'aire, transformation géométrique (rotation), programmation par blocs type Scratch (déplacements, rotations, boucle).

**Difficulté et gestion du temps** : 2 h pour cinq exercices, soit environ 24 minutes par exercice. L'exercice 2 (QCM, aucune justification demandée) se traite en quelques minutes : il peut rapporter des points rapidement. L'exercice 1 enchaîne des calculs directs. **Questions abordables à ne pas laisser passer** : tout l'exercice 2, les Q1, Q2, Q3a et Q3b de l'exercice 1, les Q1a, Q1b et Q2 de l'exercice 3, la Q5 de l'exercice 4 (calcul guidé pas à pas par les documents), les Q1 et Q2 de l'exercice 5.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la figure de l'exercice 3, la courbe de l'exercice 4 (Q3), la vue du dessus de la table, le bloc Scratch et les programmes A/B/C de l'exercice 5 sont des images non lisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; rien n'est inventé (limite détaillée dans la revue).

## Exercice 1 (20 points) — La playlist d'Aurélie

Cette partie enchaîne un calcul d'effectif, une moyenne et trois questions de probabilité sur la même liste de 22 chansons. **Rappel de cours** : dans une situation d'équiprobabilité, la probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$ ; l'événement contraire d'un événement A a pour probabilité $1 - P(A)$ ; la moyenne d'une série est $\frac{\text{somme des valeurs}}{\text{effectif total}}$ ; une fraction est irréductible lorsque son numérateur et son dénominateur sont premiers entre eux.

### Q1
> [!INDICATION]
> Combien de chansons au total ? Quelles catégories ont un effectif connu dans l'énoncé ?

> [!INDICATION]
> Le nombre de berceuses s'obtient par une seule soustraction à partir des trois effectifs.

#### Solution
La liste contient 22 chansons : 9 chants de Noël, 6 comptines et des berceuses. Le nombre de berceuses est :

$$
\begin{aligned}
22 - 9 - 6 &= \boxed{7}.
\end{aligned}
$$

**Il y a 7 berceuses dans la liste.**

> [!METHODE]
> Effectif d'une catégorie « et le reste » = effectif total − somme des effectifs connus : toujours vérifier que la somme des trois effectifs redonne bien le total.

### Q2
> [!INDICATION]
> La durée moyenne se calcule à partir de la durée totale et du nombre de chansons.

> [!INDICATION]
> Le quotient trouvé est un nombre décimal de minutes ; convertir la partie décimale en secondes sachant que 1 min = 60 s.

#### Solution
La durée moyenne d'une chanson est :

$$
\begin{aligned}
\frac{55}{22} &= \boxed{2{,}5 \text{ min}}.
\end{aligned}
$$

Comme $0{,}5 \times 60 = 30$ s :

**La durée moyenne d'une chanson est 2 min 30 s.**

### Q3a
> [!INDICATION]
> Chaque chanson a la même probabilité d'être choisie : compter les comptines et le nombre total de chansons.

> [!INDICATION]
> Simplifier la fraction obtenue pour obtenir la forme demandée.

#### Solution
Il y a 6 comptines parmi 22 chansons, donc :

$$
P(\text{« comptine »}) = \frac{6}{22} = \boxed{\frac{3}{11}}.
$$

### Q3b
> [!INDICATION]
> « Ne pas écouter une berceuse » est l'événement contraire de « écouter une berceuse » : utiliser la probabilité de l'événement contraire.

#### Solution
Il y a 7 berceuses, donc :

$$
\begin{aligned}
P(\text{« non berceuse »}) &= 1 - P(\text{« berceuse »}) \\
&= 1 - \frac{7}{22} \\
&= \frac{22 - 7}{22} \\
&= \boxed{\frac{15}{22}}.
\end{aligned}
$$

### Q3c
> [!INDICATION]
> Lister les nombres premiers entre 1 et 22. Rappel : un nombre premier a exactement deux diviseurs, 1 et lui-même.

> [!INDICATION]
> Écrire la probabilité sous forme de fraction, puis la comparer à $\frac{1}{3}$ en réduisant les deux fractions au même dénominateur.

#### Solution
Les nombres premiers entre 1 et 22 sont 2, 3, 5, 7, 11, 13, 17 et 19 : il y en a 8. Donc :

$$
P(\text{« numéro premier »}) = \frac{8}{22} = \frac{4}{11}.
$$

Comparaison :

$$
\begin{aligned}
\frac{4}{11} - \frac{1}{3} &= \frac{12}{33} - \frac{11}{33} \\
&= \frac{1}{33} \\
&> 0.
\end{aligned}
$$

**Oui : $\frac{4}{11}$ est strictement supérieure à $\frac{1}{3}$.**

> [!PIEGE]
> 1 n'est pas un nombre premier (il n'a qu'un seul diviseur) ; et 2 est le seul nombre premier pair — ne pas l'oublier dans la liste.

## Exercice 2 (18 points) — Questionnaire à choix multiple

Six questions indépendantes, une seule réponse exacte par question, aucune justification demandée. **Rappel de cours** : l'étendue d'une série statistique est max − min. 1 L = 1 dm³ = 1 000 cm³ = 1 000 mL. $a \times 10^{-n}$ s'obtient en décalant la virgule de $n$ rangs vers la gauche. Un ratio 3:2 signifie que longueur et largeur s'écrivent $3k$ et $2k$. Le taux de réduction est $\frac{\text{valeur de départ} - \text{valeur d'arrivée}}{\text{valeur de départ}}$. L'identité remarquable est $a^2 - b^2 = (a - b)(a + b)$.

### Q1
> [!INDICATION]
> Quelles sont la plus grande et la plus petite valeur de la série 4 ; 8 ; 11 ; 7 ; 2 ; 3 ; 14 ?

#### Solution
L'étendue est la différence entre ces deux valeurs extrêmes :

$$
14 - 2 = \boxed{12}.
$$

**Réponse C.**

### Q2
> [!INDICATION]
> Quelle est l'unité de volume équivalente au litre ?

#### Solution
$$
1 \text{ L} = \boxed{1 \text{ dm}^3}.
$$

**Réponse C.**

### Q3
> [!INDICATION]
> Dans $8{,}6 \times 10^{-4}$, l'exposant −4 indique de combien de rangs décaler la virgule, et dans quel sens.

#### Solution
$$
8{,}6 \times 10^{-4} = \boxed{0{,}000\,86}.
$$

**Réponse D.**

### Q4
> [!INDICATION]
> Le ratio 3:2 signifie que la largeur vaut les deux tiers de la longueur.

#### Solution
$$
90 \times \frac{2}{3} = \boxed{60 \text{ cm}}.
$$

**Réponse D.**

> [!PIEGE]
> Ne pas confondre ratio 3:2 et proportion « 2 pour 3 » : largeur = longueur × 2/3, pas × 3/2.

### Q5
> [!INDICATION]
> Le pourcentage de réduction se calcule relativement au prix de départ, pas au prix d'arrivée.

#### Solution
$$
\begin{aligned}
\frac{75 - 60}{75} &= \frac{15}{75} \\
&= 0{,}20 \\
&= \boxed{20\,\%}.
\end{aligned}
$$

**Réponse D.**

### Q6
> [!INDICATION]
> Reconnaître une différence de deux carrés dans $4x^2 - 25$, puis appliquer l'identité $a^2 - b^2 = (a-b)(a+b)$.

#### Solution
$4x^2 - 25 = (2x)^2 - 5^2$, donc :

$$
4x^2 - 25 = \boxed{(2x - 5)(2x + 5)}.
$$

**Réponse B.**

> [!METHODE]
> Dans un QCM, une réponse fausse est souvent obtenue par une erreur classique (valeur relative au mauvais prix, identité mal factorisée) : les éliminer une à une évite de « reconnaître » la bonne réponse sans calcul.

## Exercice 3 (22 points) — Géométrie

Cette partie enchaîne Thalès, la réciproque de Pythagore, la trigonométrie puis les triangles semblables, dans une configuration où B, E, C sont alignés et A, D, F, C sont alignés. **Rappel de cours** : théorème de Thalès — dans le triangle CBD, si E ∈ [CB], F ∈ [CD] et (EF) ∥ (BD), alors $\frac{CE}{CB} = \frac{CF}{CD} = \frac{EF}{BD}$. Réciproque de Pythagore — si dans un triangle le carré du plus grand côté égale la somme des carrés des deux autres, le triangle est rectangle en face du plus grand côté. Dans un triangle rectangle, $\tan(\text{angle}) = \frac{\text{opposé}}{\text{adjacent}}$. Deux triangles sont semblables s'ils ont deux angles deux à deux égaux.

### Q1a
> [!INDICATION]
> Les points B, E et C sont alignés : où se situe E par rapport à B et C ?

> [!INDICATION]
> Exprimer CE à partir de BC et BE.

#### Solution
BE = 3 cm < BC = 7,5 cm, donc E est entre B et C, et :

$$
\begin{aligned}
CE &= BC - BE \\
&= 7{,}5 - 3 \\
&= \boxed{4{,}5 \text{ cm}}.
\end{aligned}
$$

### Q1b
> [!INDICATION]
> Repérer le « grand » triangle dans lequel (EF) est parallèle à un côté : le triangle CBD, avec E sur [CB] et F sur [CD].

> [!INDICATION]
> Appliquer Thalès pour exprimer EF à partir de BD, CE et CB.

#### Solution
Dans le triangle CBD, E ∈ [CB], F ∈ [CD] et (EF) ∥ (BD) : d'après le théorème de Thalès,

$$
\frac{EF}{BD} = \frac{CE}{CB},
$$

d'où :

$$
\begin{aligned}
EF &= BD \times \frac{CE}{CB} \\
&= 6 \times \frac{4{,}5}{7{,}5} \\
&= 6 \times 0{,}6 \\
&= \boxed{3{,}6 \text{ cm}}.
\end{aligned}
$$

> [!METHODE]
> Dès qu'une figure contient deux droites parallèles dans un triangle, penser Thalès : écrire les trois rapports égaux et choisir celui qui fait intervenir la longueur cherchée.

### Q2
> [!INDICATION]
> On connaît les trois côtés du triangle CEF : tester la réciproque du théorème de Pythagore.

> [!INDICATION]
> Le plus grand côté est [CE] ; comparer $CE^2$ à $CF^2 + EF^2$.

#### Solution
On calcule séparément :

$$
\begin{aligned}
CF^2 + EF^2 &= 2{,}7^2 + 3{,}6^2 \\
&= 7{,}29 + 12{,}96 \\
&= 20{,}25
\end{aligned}
$$

et :

$$
CE^2 = 4{,}5^2 = 20{,}25.
$$

Puisque $CF^2 + EF^2 = CE^2$, la réciproque du théorème de Pythagore assure que **le triangle CEF est rectangle en F**.

> [!PIEGE]
> La réciproque ne conclut que si l'égalité porte sur le carré du plus grand côté : toujours identifier ce côté avant de conclure à l'angle droit.

### Q3a
> [!INDICATION]
> Le triangle ABC est rectangle en B : utiliser la tangente de l'angle cherché.

> [!INDICATION]
> $\tan(\widehat{BCA}) = \frac{AB}{BC}$ ; conclure avec la touche arctan de la calculatrice, puis arrondir au degré.

#### Solution
Dans le triangle ABC rectangle en B :

$$
\tan(\widehat{BCA}) = \frac{AB}{BC} = \frac{10}{7{,}5} = \frac{4}{3}.
$$

Donc :

$$
\widehat{BCA} = \arctan\left(\frac{4}{3}\right) \approx 53{,}13°.
$$

**Arrondi au degré : $\widehat{BCA} \approx \boxed{53°}$.**

### Q3b
> [!INDICATION]
> Quels angles les deux triangles ABC et CEF ont-ils en commun ou de même nature ?

> [!INDICATION]
> On peut aussi comparer les rapports des côtés issus du sommet C ; calculer d'abord CA avec Pythagore.

#### Solution
Les points B, E, C d'une part et A, F, C d'autre part sont alignés : l'angle $\widehat{BCA}$ du triangle ABC et l'angle $\widehat{ECF}$ du triangle CEF sont le **même angle**. De plus ABC est rectangle en B et CEF est rectangle en F (Q2). Deux angles deux à deux égaux : **les triangles ABC et CEF sont semblables** (correspondance C ↔ C, B ↔ F, A ↔ E).

Vérification par les côtés : dans ABC rectangle en B,

$$
CA = \sqrt{AB^2 + BC^2} = \sqrt{10^2 + 7{,}5^2} = \sqrt{156{,}25} = 12{,}5 \text{ cm},
$$

et les trois rapports issus de C sont égaux :

$$
\begin{aligned}
\frac{CB}{CF} &= \frac{25}{9} \\
\frac{CA}{CE} &= \frac{25}{9} \\
\frac{AB}{FE} &= \frac{25}{9}
\end{aligned}
$$

(avec $\frac{7{,}5}{2{,}7} = \frac{12{,}5}{4{,}5} = \frac{10}{3{,}6} = \frac{25}{9}$). Les triangles sont semblables, de rapport $\frac{25}{9}$.

## Exercice 4 (20 points) — Filtration de la piscine

Cette partie traduit un programme de calcul en fonction affine, teste la proportionnalité, puis résout une équation et calcule un coût énergétique à partir de trois documents. **Rappel de cours** : une fonction $f(x) = ax + b$ est affine ; elle est proportionnelle (de la forme $f(x) = ax$) si et seulement si $f(0) = 0$, c'est-à-dire si sa courbe passe par l'origine. L'image de $x$ par $f$ est $f(x)$. Pour résoudre $ax + b = c$, on isole $x$. Énergie (kWh) = puissance (kW) × durée (h) ; coût = énergie × prix du kWh.

### Q1
> [!INDICATION]
> Appliquer le programme de calcul étape par étape à la température 26 °C.

#### Solution
$$
(26 + 4) \times 0{,}5 = 30 \times 0{,}5 = \boxed{15 \text{ h}}.
$$

**Pour 26 °C, le temps de filtration est bien de 15 h.**

### Q2
> [!INDICATION]
> Le programme de calcul se traduit par l'expression $(x+4) \times 0{,}5$ ; développer.

#### Solution
$$
\begin{aligned}
(x + 4) \times 0{,}5 &= 0{,}5x + 4 \times 0{,}5 \\
&= \boxed{0{,}5x + 2}.
\end{aligned}
$$

### Q3a
> [!INDICATION]
> La proportionnalité se lit sur l'expression de $f$ (présence d'une ordonnée à l'origine ?) ou sur la courbe (passe-t-elle par l'origine ?).

#### Solution
$f(x) = 0{,}5x + 2$ avec $f(0) = 2 \neq 0$ : la droite représentative ne passe pas par l'origine. **Le temps de filtration n'est pas proportionnel à la température de l'eau.**

### Q3b
> [!INDICATION]
> L'image de 10 par $f$ se calcule en remplaçant $x$ par 10 dans l'expression de $f$.

#### Solution
$$
f(10) = 0{,}5 \times 10 + 2 = \boxed{7}.
$$

**L'image de 10 par $f$ est 7** (7 h de filtration pour une eau à 10 °C).

### Q4
> [!INDICATION]
> Résoudre l'équation en isolant $x$ étape par étape, puis traduire la valeur trouvée dans le contexte.

#### Solution
$$
\begin{aligned}
0{,}5x + 2 &= 17 \\
0{,}5x &= 15 \\
x &= \boxed{30}.
\end{aligned}
$$

**Interprétation** : lorsque la température de l'eau atteint 30 °C, le temps de filtration conseillé est de 17 h.

> [!METHODE]
> Toujours conclure une équation de ce type par une phrase dans le contexte du problème, pas seulement par la valeur de $x$.

### Q5
> [!INDICATION]
> Compter d'abord le nombre de jours de la période (juillet + août), puis appliquer la formule du document 3.

> [!INDICATION]
> Multiplier la consommation obtenue (en kWh) par le prix d'un kWh du document 2.

#### Solution
Du 1er juillet au 31 août inclus : $31 + 31 = 62$ jours. Document 3 (puissance × heures par jour × nombre de jours) :

$$
\begin{aligned}
E &= 0{,}8 \times 16 \times 62 \\
&= \boxed{793{,}6 \text{ kWh}}.
\end{aligned}
$$

Document 2 (prix du kWh : 0,23 €) :

$$
\begin{aligned}
793{,}6 \times 0{,}23 &= \boxed{182{,}528 \text{ €}}.
\end{aligned}
$$

**La dépense liée à la filtration sur cette période est d'environ 182,53 €.**

> [!PIEGE]
> « Du 1er juillet au 31 août inclus » compte 62 jours, pas 61 : les deux mois comptent 31 jours chacun et les bornes sont incluses.

## Exercice 5 (20 points) — Le dessus de la table et Scratch

Cette partie calcule des aires et un pourcentage, nomme une transformation, puis passe à la programmation Scratch. **Rappel de cours** : l'aire d'un carré de côté $c$ est $c^2$ ; l'aire d'un rectangle est longueur × largeur ; un pourcentage s'obtient par $\frac{\text{partie}}{\text{total}} \times 100$. Une rotation conserve les longueurs et les angles ; un quart de tour vaut 90°. En Scratch, pour tracer un rectangle de côtés $L$ et $\ell$ avec 1 pas = 1 cm, on avance de $L$ pas et $\ell$ pas en tournant de 90° à chaque coin.

### Q1
> [!INDICATION]
> Le dessus de la table est un carré : quelle formule donne son aire ?

#### Solution
$$
\begin{aligned}
\mathcal{A}_{\text{table}} &= 80^2 \\
&= \boxed{6\,400 \text{ cm}^2}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> L'aire du verre s'obtient par différence entre l'aire totale et l'aire totale des quatre plaques en bois.

> [!INDICATION]
> Exprimer ensuite cette aire sous forme d'un pourcentage de l'aire totale.

#### Solution
Aire d'une plaque en bois : $60 \times 20 = 1\,200$ cm² ; aire des quatre plaques : $4 \times 1\,200 = 4\,800$ cm². Donc :

$$
\begin{aligned}
\mathcal{A}_{\text{verre}} &= 6\,400 - 4\,800 \\
&= 1\,600 \text{ cm}^2.
\end{aligned}
$$

Et :

$$
\begin{aligned}
\frac{1\,600}{6\,400} &= \frac{1}{4} \\
&= \boxed{0{,}25 = 25\,\%}.
\end{aligned}
$$

**La plaque en verre représente bien 25 % de l'aire totale.**

> [!METHODE]
> « Montrer que X représente 25 % » revient à montrer que l'aire de X est le quart de l'aire totale : chercher un rapport de 1/4 plutôt que de calculer un pourcentage à la calculatrice.

### Q3
> [!INDICATION]
> Observer la place des rectangles n°1 et n°2 sur la vue du dessus : deux plaques identiques voisines, disposées symétriquement autour du centre de la table carrée.

> [!INDICATION]
> Nommer la transformation qui conserve les longueurs et les angles et envoie une plaque sur sa voisine.

#### Solution
Les quatre plaques en bois sont identiques et disposées symétriquement autour de la plaque centrale : passer du rectangle n°1 au rectangle n°2, deux plaques voisines, se fait par un quart de tour autour du centre.

**La transformation est une rotation d'un quart de tour (90°) autour du centre du dessus de la table.**

### Q4a
> [!INDICATION]
> Le bloc dessine le rectangle n°1 et 1 pas = 1 cm : quelles sont les dimensions en pas de ce rectangle ?

> [!INDICATION]
> Un rectangle a quatre angles droits : quelles valeurs faut-il écrire pour avancer (longueurs des côtés) et pour tourner (angle au coin) ?

#### Solution
Le rectangle n°1 mesure 60 cm × 20 cm, donc 60 pas × 20 pas. Les lignes 3, 5 et 6 du bloc sont complétées par les valeurs déduites de ces dimensions et de la forme du rectangle : **60** (avancer de 60 pas), **20** (avancer de 20 pas) et **90** (tourner de 90° à chaque coin, le rectangle se fermant après deux rotations de 90°). On recopie le bloc en plaçant 60, 20 et 90 aux lignes vides. L'affectation exacte de chaque valeur à l'une des trois lignes du bloc, image non lisible dans l'extraction texte, n'est pas précisée ici (limite signalée dans la revue).

> [!PIEGE]
> Ne pas confondre longueur et largeur : avancer de 60 pas puis de 20 pas en tournant de 90° à chaque fois trace bien le rectangle ; une rotation de 60° ou 120° ne fermerait pas la figure.

### Q4b
> [!INDICATION]
> La vue du dessus comporte combien de plaques en bois et quelle plaque centrale ? Quelles dimensions en pas pour ce carré central ?

> [!INDICATION]
> Parmi A, B et C, retenir le programme qui répète le tracé du rectangle en tournant de 90° entre deux tracés, puis trace le carré central.

#### Solution
La vue du dessus comporte **quatre rectangles en bois** et **une plaque carrée centrale**. Le programme cherché est celui qui trace le rectangle n°1 **quatre fois en tournant de 90° entre deux tracés** (quatre quarts de tour autour du centre), **puis trace le carré central de côté 40 pas**, car $80 - 2 \times 20 = 40$ cm. Parmi les programmes A, B et C, c'est celui qui réalise cette séquence ; les trois programmes étant des images non lisibles dans l'extraction texte, la lettre exacte n'est pas indiquée ici (limite signalée dans la revue).

> [!METHODE]
> Pour choisir un programme de dessin, compter les figures attendues et les symétries : ici 4 rectangles identiques (boucle de 4 avec rotation de 90°) + 1 carré central de 40 pas de côté.

## Bilan

**Méthodes à retenir** :

- Probabilités sur un effectif : $P = \frac{\text{favorable}}{\text{total}}$ en équiprobabilité ; événement contraire $1 - P(A)$ ; lister soigneusement les nombres premiers (1 exclu, 2 inclus) et comparer deux fractions en les réduisant au même dénominateur (exercice 1).
- QCM : étendue = max − min ; 1 L = 1 dm³ ; $10^{-n}$ décale la virgule de $n$ rangs vers la gauche ; ratio 3:2 → largeur = $\frac{2}{3}$ × longueur ; taux de réduction relatif au départ ; $a^2 - b^2 = (a-b)(a+b)$ (exercice 2).
- Géométrie : alignements → Thalès dans le triangle CBD ($\frac{EF}{BD} = \frac{CE}{CB}$) ; réciproque de Pythagore en testant le carré du plus grand côté ; $\tan = \frac{\text{opposé}}{\text{adjacent}}$ puis arctan ; semblables = deux angles égaux, vérifiable par les rapports de côtés (exercice 3).
- Fonction affine : $f(x) = ax + b$ proportionnelle ⇔ $f(0) = 0$ ; image $f(10)$ ; équation résolue en isolant $x$, conclue dans le contexte ; énergie = puissance × durée × jours, coût = énergie × prix du kWh (exercice 4).
- Aires et Scratch : carré $c^2$, pourcentage = partie/total, rotation d'un quart de tour = 90° autour du centre ; rectangle en Scratch = avancer des côtés (60 et 20 pas) en tournant de 90°, carré central de 40 pas (exercice 5).

**Prérequis à revoir** : calcul littéral (développement, factorisation), fractions et priorités opératoires, théorèmes de Thalès et de Pythagore (énoncé et réciproque), trigonométrie du triangle rectangle, lecture et écriture de programmes par blocs (boucles, déplacements, rotations).

**Questions classiques transposables à d'autres sujets** : moyenne et probabilité dans une liste (exercice 1, style « urne »), QCM rapide sans justification (étendue, écriture scientifique, pourcentage — exercice 2), Thalès + réciproque de Pythagore enchaînés (exercice 3), programme de calcul → fonction affine → équation → coût (exercice 4), aires et pourcentage + rotation (exercice 5).

**Limites** : la figure de l'exercice 3, la courbe de l'exercice 4 (Q3), la vue du dessus de la table, le bloc Scratch et les programmes A/B/C de l'exercice 5 sont des images non OCRisées → méthodes données, réponses déductibles du texte (rotation d'un quart de tour ; valeurs 60, 20, 90 ; carré central de 40 pas), aucune valeur d'image inventée ; la revue détaille ces limites.
