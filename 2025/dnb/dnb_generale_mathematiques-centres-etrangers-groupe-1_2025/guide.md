# DNB Générale — Mathématiques — Centres étrangers groupe 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — centres étrangers groupe 1 (code 25GENMATG11, durée 2 h 00, 100 points, 7 pages). Calculatrice avec mode examen actif (ou « type collège ») autorisée, dictionnaire interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix : exercice 1 (20 points), exercice 2 (19 points), exercice 3 (21 points), exercice 4 (21 points), exercice 5 (19 points).

**Découpage et notions mobilisées** :

- **Exercice 1** (QCM, 5 questions) : décomposition en produit de facteurs premiers, lecture d'une formule de tableur après étirement, rapport d'une homothétie, identité remarquable $a^2 - b^2$, longueur dans un triangle (Pythagore ou trigonométrie) ;
- **Exercice 2** (statistiques et grandeurs composées) : moyenne et médiane d'une série, probabilité sur un tirage équiprobable, volume d'un pavé droit, masse volumique $\rho = \frac{m}{V}$ et comparaison ;
- **Exercice 3** (programme de calcul et fonction affine) : exécution pas à pas, expression littérale en fonction du nombre de départ $x$, résolution d'équation du premier degré, représentation graphique d'une droite ;
- **Exercice 4** (géométrie puis proportionnalité) : théorème de Pythagore, réciproque du théorème de Thalès et théorème de Thalès, aire d'un triangle rectangle, comparaison de ratios, proportionnalité d'une répartition surfacique, calcul d'un coût total ;
- **Exercice 5** (probabilités, dénombrement et algorithmique) : univers équiprobable d'un digicode lettre-chiffre, probabilités d'un événement, nombres premiers parmi les chiffres, dénombrement et durée, sécurité d'un code, lecture d'un programme par blocs.

**Difficulté et gestion du temps** : 2 h pour 100 points répartis en cinq exercices inégaux (20/19/21/21/19), soit environ 20 à 25 minutes par exercice. L'exercice 1 est un QCM rapide (environ 2 minutes par question) : on enchaîne sans justification. L'exercice 2 enchaîne des calculs directs. L'exercice 3 est très court si l'on pose directement $x$. L'exercice 4 concentre la difficulté géométrique en partie A (Pythagore → Thalès → aire, chaîne classique où chaque résultat sert au suivant) et du calcul proportionnel en partie B. L'exercice 5 est rapide hormis la lecture du programme de la Q6. **Questions abordables à ne pas laisser passer** : tout l'exercice 1 (QCM), les Q1 à Q4a de l'exercice 2, les Q1 à Q4b de l'exercice 3, la partie B de l'exercice 4, les Q1 à Q5b de l'exercice 5.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (capture du tableur et figures de l'exercice 1, triangle TER, les trois graphiques de la Q5 de l'exercice 3, la figure de l'exercice 4, le programme de la Q6 de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; rien n'est inventé (limite détaillée dans la revue).

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, une seule réponse est exacte ; aucune justification n'est demandée sur la copie. **Rappel de cours** : un nombre premier n'a que deux diviseurs (1 et lui-même) ; dans un tableur, étirer une formule décale les références relatives d'autant de colonnes (ou de lignes) que l'étirement ; le rapport d'une homothétie de centre O est $k = \frac{\text{longueur image}}{\text{longueur antécédent}}$, négatif si l'image et l'antécédent sont de part et d'autre de O ; l'identité $a^2 - b^2 = (a-b)(a+b)$ sert à factoriser.

### Q1
> [!INDICATION]
> Dans une décomposition en produit de facteurs premiers, quels facteurs sont autorisés ?

> [!INDICATION]
> Tester chaque proposition : développer celles qui sont des produits, et vérifier que chaque facteur est premier.

#### Solution

Seuls des nombres premiers peuvent figurer dans la décomposition. La réponse A contient 4, la réponse B contient 15 : ni l'un ni l'autre n'est premier. La réponse D, $53 + 67$, est une somme, pas un produit. Il reste la réponse C :

$$
\begin{aligned}
2^3 \times 3 \times 5 &= 8 \times 3 \times 5\\
&= 24 \times 5\\
&= \boxed{120}.
\end{aligned}
$$

**Réponse C.**

> [!PIEGE]
> Ne pas choisir une décomposition « qui fait 120 » sans vérifier que chaque facteur est premier : A et B font 120 mais contiennent des facteurs composés.

### Q2
> [!INDICATION]
> Que devient la référence `A1` lorsqu'on étire la formule de A2 d'une colonne vers la droite ?

> [!INDICATION]
> La cellule B2 calcule alors $-4 \times B_1 - 12$ : quelle valeur de $B_1$ est affichée sur la capture du tableur ?

#### Solution

**Méthode** : l'étirement décale la référence relative d'une colonne : B2 contient `=−4∗B1−12` et affiche

$$
-4 \times B_1 - 12.
$$

La valeur de $B_1$ se lit sur la capture d'écran du tableur (image non lisible dans l'extraction textuelle) : la bonne réponse est celle qui vaut $-4 \times B_1 - 12$. Cette valeur n'étant pas déductible du texte seul, elle n'est pas inventée ici (limite signalée dans la revue).

> [!METHODE]
> Dans un tableur, une référence relative (A1) suit la cellule recopiée ; une référence absolue ($A$1) ne bouge pas. Ici, pas de $, donc la référence devient B1 en B2.

### Q3
> [!INDICATION]
> Comment calcule-t-on le rapport d'une homothétie de centre O ? Quel est le rôle de la position de O par rapport aux deux carrés ?

> [!INDICATION]
> Mesurer le côté du carré B et celui du carré A sur la figure, faire le quotient, et donner le signe négatif si O est entre les deux carrés.

#### Solution

**Méthode** : le rapport $k$ vaut

$$
k = \frac{\text{côté de B}}{\text{côté de A}},
$$

négatif si A et B sont de part et d'autre de O, positif sinon. La mesure des côtés se fait sur la figure (image non lisible dans l'extraction textuelle) : la bonne réponse est $\pm\frac{\text{côté de B}}{\text{côté de A}}$ avec le signe lu sur la figure. Valeur non inventée ici (limite signalée dans la revue).

> [!PIEGE]
> Le signe compte autant que la valeur absolue : une homothétie de rapport $-2$ agrandit (×2) et retourne par rapport à O ; ne pas confondre $-2$ et $-\frac{1}{2}$, qui inverse le rôle des carrés.

### Q4
> [!INDICATION]
> $4x^2 - 1$ est-il de la forme $a^2 - b^2$ ? Quels sont $a$ et $b$ ?

#### Solution

Avec $a = 2x$ et $b = 1$, l'identité $a^2 - b^2 = (a-b)(a+b)$ donne :

$$
\boxed{4x^2 - 1 = (2x-1)(2x+1)}.
$$

Vérification des autres réponses : B vaut $16x^2 - 1$ ; C vaut $4x^2 - 4$ ; D vaut $4x^2 - 4x + 1$.

**Réponse A.**

### Q5
> [!INDICATION]
> Le triangle TER est-il rectangle ? Si oui, quel théorème relie ses trois côtés ?

> [!INDICATION]
> Sinon, avec un angle et un côté connus, quelle formule de trigonométrie (cosinus, sinus, tangente) fait intervenir RE ?

#### Solution

**Méthode** : on repère d'abord l'angle droit sur la figure (image non lisible dans l'extraction textuelle). Si le triangle TER est rectangle, le théorème de Pythagore relie les trois côtés ; sinon, le cosinus, le sinus ou la tangente de l'angle connu relie RE aux deux autres côtés. On calcule RE et on arrondit au centième de cm. Les données numériques du triangle n'étant pas dans le texte, la valeur n'est pas inventée ici (limite signalée dans la revue).

> [!PIEGE]
> Avant d'appliquer Pythagore, vérifier que RE est bien l'hypoténuse (ou un côté de l'angle droit) : l'angle droit peut être en T, en E ou en R, et la formule change.

## Exercice 2 (19 points) — masses et masses volumiques de colis

Données de l'énoncé : masses (kg) — A : 4 ; B : 9 ; C : 2 ; D : 7 ; E : 11. Dimensions (m) — A : $0{,}4 \times 0{,}3 \times 0{,}5$ ; B : $0{,}5 \times 0{,}4 \times 0{,}8$ ; C : $0{,}3 \times 0{,}1 \times 0{,}5$ ; D : $0{,}4 \times 0{,}3 \times 0{,}7$ ; E : $0{,}5 \times 0{,}4 \times 0{,}6$. **Rappel de cours** : la moyenne d'une série est $\frac{\text{somme des valeurs}}{\text{effectif total}}$ ; la médiane d'une série triée de $n$ valeurs est la valeur de rang $\frac{n+1}{2}$ si $n$ est impair (moyenne des deux valeurs centrales si $n$ est pair) ; dans une situation d'équiprobabilité, $P(\text{événement}) = \frac{\text{effectif favorable}}{\text{effectif total}}$ ; le volume d'un pavé droit est $V = L \times l \times h$ ; la masse volumique est $\rho = \frac{m}{V}$.

### Q1
> [!INDICATION]
> Quelle est la formule de la moyenne d'une série de 5 valeurs ?

#### Solution

$$
\begin{aligned}
\bar{m} &= \frac{4 + 9 + 2 + 7 + 11}{5}\\
&= \frac{33}{5}\\
&= \boxed{6{,}6\ \text{kg}}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> Comment lit-on la médiane d'une série de 5 valeurs ?

> [!INDICATION]
> Trier d'abord les masses par ordre croissant, puis repérer la valeur centrale.

#### Solution

Série triée : $2\ ;\ 4\ ;\ 7\ ;\ 9\ ;\ 11$. L'effectif 5 est impair : la médiane est la 3e valeur.

$$
\boxed{\text{Médiane} = 7\ \text{kg}}.
$$

**Interprétation** : au moins la moitié des colis ont une masse inférieure ou égale à 7 kg, et au moins la moitié une masse supérieure ou égale à 7 kg.

> [!METHODE]
> Médiane = valeur qui partage la série ordonnée en deux effectifs égaux (au moins la moitié des valeurs en dessous, au moins la moitié au-dessus) ; ne pas confondre avec la moyenne.

### Q3
> [!INDICATION]
> Quels colis ont une masse strictement inférieure à 8 kg ?

> [!INDICATION]
> Le tirage d'un colis parmi 5 est équiprobable : probabilité = favorable / total.

#### Solution

Les colis A (4 kg), C (2 kg) et D (7 kg) ont une masse inférieure à 8 kg : 3 cas favorables sur 5.

$$
\begin{aligned}
P(\text{« masse < 8 kg »}) &= \frac{3}{5}\\
&= \boxed{0{,}6}.
\end{aligned}
$$

**La probabilité est $\frac{3}{5}$, soit 60 %.**

> [!PIEGE]
> « Inférieure à 8 kg » est strict : un colis de 8 kg exactement ne serait pas compté (ici, aucun colis ne vaut 8 kg ; B vaut 9 et E vaut 11).

### Q4a
> [!INDICATION]
> Quelle est la formule du volume d'un pavé droit de dimensions $L$, $l$, $h$ ?

#### Solution

$$
\begin{aligned}
V_E &= L \times l \times h\\
&= 0{,}5 \times 0{,}4 \times 0{,}6\\
&= \boxed{0{,}12\ \text{m}^3}.
\end{aligned}
$$

### Q4b
> [!INDICATION]
> La formule de la masse volumique est rappelée dans l'énoncé : appliquer $\rho = \frac{m}{V}$ avec $m = 11$ kg et $V = 0{,}12$ m³, puis arrondir au dixième.

#### Solution

$$
\begin{aligned}
\rho_E &= \frac{11}{0{,}12}\\
&= \frac{1\,100}{12}\\
&= 91{,}666\ldots\\
&\approx \boxed{91{,}7\ \text{kg/m}^3}.
\end{aligned}
$$

> [!PIEGE]
> $91{,}666\ldots$ arrondi au dixième vaut $91{,}7$ (on augmente le chiffre des dixièmes), ce n'est pas une troncature à $91{,}6$.

### Q4c
> [!INDICATION]
> L'affirmation porte sur les masses volumiques, pas sur les masses : calculer aussi la masse volumique du colis C.

> [!INDICATION]
> Volume de C = $0{,}3 \times 0{,}1 \times 0{,}5$ ; masse volumique de C = $\frac{2}{V_C}$ ; comparer avec celle de E.

#### Solution

Volume du colis C :

$$
V_C = 0{,}3 \times 0{,}1 \times 0{,}5 = 0{,}015\ \text{m}^3.
$$

Masse volumique du colis C :

$$
\begin{aligned}
\rho_C &= \frac{2}{0{,}015}\\
&= \frac{2\,000}{15}\\
&= 133{,}3\ldots\ \text{kg/m}^3.
\end{aligned}
$$

$$
\boxed{\rho_C \approx 133{,}3\ \text{kg/m}^3 \ > \ \rho_E \approx 91{,}7\ \text{kg/m}^3}
$$

**Non, le transporteur a tort** : E est plus lourd que C (11 kg contre 2 kg) mais beaucoup plus volumineux, donc moins dense.

> [!METHODE]
> Masse volumique = masse / volume : comparer deux masses volumiques exige de comparer les deux rapports $\frac{m}{V}$, pas seulement les masses.

## Exercice 3 (21 points) — programme de calcul

Programme : choisir un nombre ; multiplier par $-2$ ; ajouter 4 ; multiplier par 4. **Rappel de cours** : pour exécuter un programme de calcul avec une lettre $x$, on remplace le nombre par $x$ à chaque étape et on simplifie ; une fonction de la forme $f(x) = ax + b$ est affine, sa représentation graphique est une droite de coefficient directeur $a$ et d'ordonnée à l'origine $b$ ; l'abscisse à l'origine se lit où $f(x) = 0$.

### Q1
> [!INDICATION]
> Exécuter le programme pas à pas avec 1 comme nombre de départ, dans l'ordre des trois opérations.

#### Solution

$$
\begin{aligned}
1 \times (-2) &= -2\\
-2 + 4 &= 2\\
2 \times 4 &= \boxed{8}.
\end{aligned}
$$

**Le résultat obtenu avec 1 est bien 8.**

### Q2
> [!INDICATION]
> Même exécution avec $-2$ : attention au produit de deux nombres négatifs.

#### Solution

$$
\begin{aligned}
(-2) \times (-2) &= 4\\
4 + 4 &= 8\\
8 \times 4 &= \boxed{32}.
\end{aligned}
$$

> [!PIEGE]
> $(-2) \times (-2) = +4$ : le produit de deux négatifs est positif. On ne trouve pas $-4$.

### Q3
> [!INDICATION]
> Refaire le programme en remplaçant le nombre de départ par $x$, étape par étape.

> [!INDICATION]
> Le résultat final est $4 \times ((-2x) + 4)$ : distribuer le 4.

#### Solution

$$
\begin{aligned}
\text{résultat} &= 4 \times \bigl((-2x) + 4\bigr)\\
&= 4 \times (-2x) + 4 \times 4\\
&= -8x + 16.
\end{aligned}
$$

$$
\boxed{\text{Le résultat s'écrit } -8x + 16.}
$$

### Q4a
> [!INDICATION]
> On veut le nombre de départ $x$ tel que le résultat vaille 4 : écrire l'équation.

> [!INDICATION]
> Isoler $x$ : soustraire 16 des deux côtés, puis diviser par $-8$.

#### Solution

$$
\begin{aligned}
-8x + 16 &= 4\\
-8x &= 4 - 16\\
-8x &= -12\\
x &= \frac{-12}{-8}\\
&= \boxed{\frac{3}{2}}.
\end{aligned}
$$

### Q4b
> [!INDICATION]
> Relire la question 4a : quelle valeur de $x$ donne un résultat de 4 ?

#### Solution

$$
\boxed{\text{Le nombre de départ à choisir est } \frac{3}{2} = 1{,}5.}
$$

### Q5
> [!INDICATION]
> $f(x) = -8x + 16$ est-elle affine ? Sa représentation est-elle une droite, croissante ou décroissante ?

> [!INDICATION]
> Calculer $f(0)$ (ordonnée à l'origine) et résoudre $f(x) = 0$ (abscisse à l'origine) ; reconnaître la bonne représentation parmi les trois.

#### Solution

$f$ est affine ($a = -8$, $b = 16$) : sa représentation est une **droite**. Le coefficient directeur $-8$ est négatif : la droite est **décroissante**. De plus :

$$
f(0) = 16
$$

et l'abscisse à l'origine vérifie :

$$
\begin{aligned}
-8x + 16 &= 0\\
-8x &= -16\\
x &= 2.
\end{aligned}
$$

**Parmi les trois représentations proposées, la bonne est la droite décroissante passant par $(0 ; 16)$ et $(2 ; 0)$.** (Les trois graphiques étant des images non lisibles dans l'extraction textuelle, le numéro de la représentation n'est pas déduit du texte — limite signalée dans la revue.)

> [!METHODE]
> Pour reconnaître la courbe d'une fonction affine : c'est toujours une droite ; le signe de $a$ donne le sens de variation, $b = f(0)$ donne le point d'ordonnée à l'origine, et $f(x)=0$ donne le point d'abscisse à l'origine.

## Exercice 4 (21 points) — champ triangulaire et mélange de graines

Partie A : étude géométrique du terrain (questions QA1 à QA3). Partie B : étude du prix du mélange de graines (questions QB1 à QB3). Les parties sont indépendantes. Données : triangle ABC rectangle en B ; C, E, A alignés ; C, D, B alignés ; AB = 600 m ; BC = 450 m ; CD = 270 m ; la figure porte CE = 450 m. **Rappel de cours** : théorème de Pythagore ($AC^2 = AB^2 + BC^2$ dans un triangle rectangle en B) ; théorème de Thalès (si (ED) ∥ (AB), alors $\frac{DE}{AB} = \frac{CD}{CB} = \frac{CE}{CA}$) et sa réciproque (si $\frac{CD}{CB} = \frac{CE}{CA}$, alors (ED) ∥ (AB)) ; aire d'un triangle rectangle $= \frac{1}{2} \times \text{côté} \times \text{côté}$ ; dans un agrandissement/réduction de rapport $k$, les aires sont multipliées par $k^2$ ; un ratio $a:b:c$ se simplifie en divisant par le PGCD ; deux répartitions sont proportionnelles si les fractions correspondantes sont égales.

### QA1
> [!INDICATION]
> Le triangle ABC est rectangle en B : quel théorème donne AC à partir de AB et BC ?

#### Solution

D'après le théorème de Pythagore dans le triangle ABC rectangle en B :

$$
\begin{aligned}
AC^2 &= AB^2 + BC^2\\
&= 600^2 + 450^2\\
&= 360\,000 + 202\,500\\
&= 562\,500.
\end{aligned}
$$

$$
AC = \sqrt{562\,500} = \boxed{750\ \text{m}}.
$$

### QA2a
> [!INDICATION]
> Dans le triangle CAB, D est sur [CB] et E sur [CA] : calculer $\frac{CD}{CB}$ et $\frac{CE}{CA}$.

> [!INDICATION]
> Si les deux rapports sont égaux, quelle réciproque conclut au parallélisme de (ED) et (AB) ?

#### Solution

$$
\frac{CD}{CB} = \frac{270}{450} = \frac{3}{5}
$$

$$
\frac{CE}{CA} = \frac{450}{750} = \frac{3}{5}.
$$

Les deux rapports sont égaux : d'après la **réciproque du théorème de Thalès**, les droites (ED) et (AB) sont parallèles.

$$
\boxed{(ED) \parallel (AB).}
$$

### QA2b
> [!INDICATION]
> Appliquer le théorème de Thalès dans le triangle CAB : quel rapport fait intervenir DE et AB ?

#### Solution

$$
\frac{DE}{AB} = \frac{CD}{CB} = \frac{3}{5}
$$

$$
\begin{aligned}
DE &= \frac{3}{5} \times 600\\
&= \boxed{360\ \text{m}}.
\end{aligned}
$$

### QA3
> [!INDICATION]
> Le triangle CDE est-il rectangle ? (penser à (ED) ∥ (AB) et à l'angle droit en B)

> [!INDICATION]
> Calculer alors son aire avec la formule $\frac{1}{2} \times \text{base} \times \text{hauteur}$ ; variante : le rapport de réduction est $\frac{3}{5}$, donc les aires sont multipliées par $(\frac{3}{5})^2$.

#### Solution

(ED) ∥ (AB) et (AB) ⊥ (BC), avec C, D, B alignés : (ED) ⊥ (CD), donc CDE est rectangle en D.

$$
\begin{aligned}
\mathcal{A}_{CDE} &= \frac{1}{2} \times CD \times DE\\
&= \frac{1}{2} \times 270 \times 360\\
&= \boxed{48\,600\ \text{m}^2}.
\end{aligned}
$$

> [!METHODE]
> Variante : $\mathcal{A}_{CDE} = (\frac{3}{5})^2 \times \mathcal{A}_{CAB} = \frac{9}{25} \times \frac{1}{2} \times 450 \times 600 = 48\,600$ m². Les deux méthodes doivent donner le même résultat.

### QB1
> [!INDICATION]
> Comparer la fraction de blé du sac (ratio 16:12:8) et la fraction de blé prescrite par l'indication 2 (80 kg sur 190 kg au total).

> [!INDICATION]
> Ou bien simplifier les deux ratios (par le PGCD) et les comparer.

#### Solution

Fraction de blé dans le sac : $\frac{16}{16+12+8} = \frac{16}{36} = \frac{4}{9}$. Fraction prescrite : $\frac{80}{80+60+50} = \frac{80}{190} = \frac{8}{19}$. Or $\frac{4}{9} \neq \frac{8}{19}$ (car $4 \times 19 = 76 \neq 72 = 8 \times 9$).

$$
\boxed{\text{Le sac au ratio 16:12:8 ne respecte pas l'indication 2.}}
$$

(Autre rédaction : $16:12:8 = 4:3:2$ et $80:60:50 = 8:6:5$, deux ratios différents.)

> [!PIEGE]
> Ne pas comparer 16 et 80 directement : il faut comparer les fractions (16/36 contre 80/190), ou simplifier chaque ratio avant de comparer.

### QB2
> [!INDICATION]
> L'indication 2 est donnée pour 10 000 m² : combien de fois 10 000 m² y a-t-il dans 48 600 m² ?

> [!INDICATION]
> Par proportionnalité, multiplier la quantité prescrite de blé (80 kg) par ce coefficient.

#### Solution

$$
\frac{48\,600}{10\,000} = 4{,}86.
$$

$$
\begin{aligned}
m_{\text{blé}} &= 4{,}86 \times 80\\
&= \boxed{388{,}80\ \text{kg}}.
\end{aligned}
$$

**Le calcul de l'agriculteur est justifié** : la répartition prescrite est proportionnelle à la surface.

### QB3
> [!INDICATION]
> Calculer le coût de chaque graine (masse × prix au kg) avec les quantités données, puis faire la somme.

> [!INDICATION]
> Comparer le coût total au budget de 1 500 € et conclure.

#### Solution

$$
\begin{aligned}
\text{Coût} &= 388{,}80 \times 1{,}40 + 291{,}6 \times 1{,}30 + 243 \times 2{,}10\\
&= 544{,}32 + 379{,}08 + 510{,}30\\
&= \boxed{1\,433{,}70\ \text{€}}.
\end{aligned}
$$

$$
1\,433{,}70\ \text{€} \leq 1\,500\ \text{€}
$$

**Oui, le budget est suffisant** (il reste $66{,}30$ €).

> [!PIEGE]
> Ne pas oublier les trois graines dans le coût total, et ne pas confondre masse et prix : chaque ligne est masse (kg) × prix au kg (€/kg).

## Exercice 5 (19 points) — digicode

Le code est une lettre (A, B ou C) suivie d'un chiffre (0 à 9). **Rappel de cours** : dans une expérience équiprobable, chaque issue a pour probabilité $\frac{1}{\text{nombre d'issues}}$ ; le nombre de codes possibles se compte par le principe multiplicatif (nombre de lettres × nombre de chiffres) ; un nombre premier est un entier naturel supérieur ou égal à 2 qui n'a que deux diviseurs (1 et lui-même) : parmi les chiffres 0-9, seuls 2, 3, 5 et 7 sont premiers.

### Q1
> [!INDICATION]
> Quelles sont les contraintes sur le code ? Proposer deux couples (lettre ; chiffre) distincts.

#### Solution

Deux codes différents possibles, par exemple :

$$
\boxed{\text{« A0 » et « B7 »}}
$$

(tout couple de codes distincts convient).

### Q2
> [!INDICATION]
> Combien de lettres possibles ? Quelle probabilité pour chacune, le choix étant équiprobable ?

#### Solution

3 lettres équiprobables, une seule est C :

$$
P(\text{« lettre C »}) = \boxed{\frac{1}{3}}.
$$

### Q3
> [!INDICATION]
> Même raisonnement avec les chiffres de 0 à 9 : combien d'issues, combien favorables au chiffre 7 ?

#### Solution

10 chiffres équiprobables, un seul est 7 :

$$
P(\text{« chiffre 7 »}) = \boxed{\frac{1}{10}}.
$$

### Q4
> [!INDICATION]
> Quels chiffres de 0 à 9 sont des nombres premiers ? (0 et 1 ne le sont pas.)

#### Solution

Les chiffres premiers sont 2, 3, 5 et 7 : 4 cas favorables sur 10. La lettre n'intervient pas.

$$
\begin{aligned}
P(\text{« chiffre premier »}) &= \frac{4}{10}\\
&= \boxed{\frac{2}{5}}.
\end{aligned}
$$

> [!PIEGE]
> 1 n'est pas premier (il n'a qu'un seul diviseur), et 0 non plus ; 2 est le seul nombre premier pair. Ne compter que 3, 5, 7 ferait tomber la réponse à $\frac{3}{10}$.

### Q5a
> [!INDICATION]
> Combien de codes possibles au total (principe multiplicatif) ? Quel temps total pour tous les tester à 5 s par essai ?

> [!INDICATION]
> Comparer ce temps à 3 minutes (180 s) et conclure.

#### Solution

Nombre de codes : $3 \times 10 = 30$. Temps total :

$$
\begin{aligned}
T &= 30 \times 5\\
&= 150\ \text{s}\\
&= 2\ \text{min}\ 30\ \text{s}.
\end{aligned}
$$

$$
150\ \text{s} < 180\ \text{s} = 3\ \text{min}
$$

**Oui** : en testant tous les codes sans répéter, Léna ouvre la porte en 2 min 30 s, donc en moins de 3 minutes.

### Q5b
> [!INDICATION]
> Le format à 30 codes est-il robuste face à 150 s de test systématique ? Quelles améliorations proposer (longueur du code, nombre d'essais, délai) ?

#### Solution

**Non** : 30 codes possibles, testables en 2 min 30 s, le format ne garantit pas la sécurité. **Améliorations** : allonger le code (4 chiffres → 10 000 codes ; deux lettres + deux chiffres → $3^2 \times 10^2 = 900$ codes) ; limiter le nombre d'essais avant blocage ; ajouter un délai entre deux essais.

> [!METHODE]
> La sécurité d'un code se mesure au nombre de codes possibles (espace des clés) et au nombre d'essais autorisés : augmenter l'espace des clés ou limiter les essais.

### Q6a
> [!INDICATION]
> Lire le programme bloc par bloc : quelles valeurs sont comparées à la saisie ? Quelle branche s'exécute pour B5 ?

#### Solution

**Méthode** : le programme compare la lettre et le chiffre saisis aux valeurs enregistrées, puis affiche le message de la branche correspondante (« code correct » ou « code faux »). Pour B5, c'est la branche « faux » qui s'exécute si (B ; 5) n'est pas le couple attendu. Le programme étant une image non lisible dans l'extraction textuelle, le message exact n'est pas déductible du texte seul et n'est pas inventé ici (limite signalée dans la revue).

### Q6b
> [!INDICATION]
> Où le code valide est-il inscrit dans le programme ? Le lire dans les blocs de comparaison.

#### Solution

**Méthode** : le code qui permet d'entrer est le couple (lettre ; chiffre) inscrit dans les blocs de comparaison du programme, lisible sur le sujet original. Ce programme étant une image non lisible dans l'extraction textuelle, le code n'est pas déductible du texte seul et n'est pas inventé ici (limite signalée dans la revue).

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : décomposition en facteurs premiers (facteurs tous premiers, produit vérifié) ; tableur (étirement → références relatives décalées) ; homothétie (rapport = quotient des longueurs, signe selon la position de O) ; factorisation par $a^2 - b^2$ ; longueur dans un triangle (Pythagore si rectangle, sinon trigo).
- **Statistiques et grandeurs (exercice 2)** : moyenne = somme/effectif ; médiane = valeur centrale de la série triée ; probabilité = favorable/total en équiprobabilité ; volume du pavé $L \times l \times h$ ; masse volumique $\rho = m/V$, et comparaison de deux masses volumiques (et non de deux masses).
- **Programme de calcul et affine (exercice 3)** : exécution pas à pas avec un nombre puis avec $x$ ; expression littérale ; équation du premier degré (isoler $x$) ; courbe d'une affine = droite, sens donné par le signe de $a$, points remarquables $f(0)$ et $f(x)=0$.
- **Géométrie (exercice 4, partie A)** : Pythagore dans le triangle rectangle ; réciproque de Thalès pour prouver un parallélisme ; Thalès pour calculer une longueur ; aire = $\frac{1}{2} \times$ base $\times$ hauteur (ou aires × $k^2$).
- **Proportionnalité et ratios (exercice 4, partie B)** : comparer des ratios par les fractions ou après simplification ; répartition prescrite pour une surface de référence → coefficient $\frac{S}{S_{\text{réf}}}$ ; coût = $\sum \text{masse} \times \text{prix au kg}$.
- **Probabilités et digicode (exercice 5)** : univers équiprobable de 30 codes ; principe multiplicatif ($3 \times 10$) ; probabilité d'un chiffre premier ($\frac{4}{10} = \frac{2}{5}$) ; temps de test systématique ($30 \times 5 = 150$ s) ; sécurité d'un code = taille de l'espace des clés et essais autorisés ; lecture d'un programme par blocs de comparaison.

**Pré-requis à revoir** : calcul fractionnaire et décimal (arrondis), décomposition en facteurs premiers, tableur (références relatives), identités remarquables, statistiques (moyenne, médiane), probabilités sur univers fini, volumes, Pythagore, Thalès et réciproque, fonctions affines et leur représentation graphique, proportionnalité, lecture de programmes par blocs.

**Questions classiques transposables à d'autres sujets** : QCM de l'exercice 1 (notamment $a^2-b^2$ et le tableur) ; moyenne/médiane/probabilité de l'exercice 2 ; programme de calcul avec $x$ et équation de l'exercice 3 ; chaîne Pythagore → Thalès → aire de l'exercice 4 partie A ; répartition proportionnelle et budget de la partie B ; digicode et nombres premiers de l'exercice 5.

**Limites** : les questions appuyées sur des images non lisibles dans le texte (capture du tableur et figures de l'exercice 1 Q2, Q3, Q5 ; graphiques de la Q5 de l'exercice 3 ; cote CE sur la figure de l'exercice 4 ; programme de la Q6 de l'exercice 5) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur non lisible n'a été inventée. La revue détaille ces limites.
