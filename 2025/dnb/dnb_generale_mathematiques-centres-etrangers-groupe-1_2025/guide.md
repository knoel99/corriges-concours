# DNB Générale — Mathématiques — Centres étrangers groupe 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/075bd180499cbfd90bea65dcaa5f611eab3db49a#diff-fc2b4cff68cf887da5cf91f050f496757a18fd5ca910684b6ebdda97fae8bf4d) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — centres étrangers groupe 1 (code 25GENMATG11, durée 2 h 00, 100 points, 7 pages). Calculatrice avec mode examen actif (ou « type collège ») autorisée, dictionnaire interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix : exercice 1 (20 points), exercice 2 (19 points), exercice 3 (21 points), exercice 4 (21 points), exercice 5 (19 points).

**Découpage et notions mobilisées** :

- **Exercice 1** (QCM, 5 questions) : décomposition en produit de facteurs premiers, lecture d'une formule de tableur après étirement, rapport d'une homothétie, identité remarquable $a^2 - b^2$, cosinus dans un triangle rectangle ;
- **Exercice 2** (statistiques et grandeurs composées) : moyenne et médiane d'une série, probabilité sur un tirage équiprobable, volume d'un pavé droit, masse volumique $\rho = \frac{m}{V}$ et comparaison ;
- **Exercice 3** (programme de calcul et fonction affine) : exécution pas à pas, expression littérale en fonction du nombre de départ $x$, résolution d'équation du premier degré, représentation graphique d'une fonction affine ;
- **Exercice 4** (géométrie puis proportionnalité) : théorème de Pythagore, parallélisme, théorème de Thalès, aire d'un triangle rectangle, comparaison de ratios, proportionnalité d'une répartition surfacique, calcul d'un coût total ;
- **Exercice 5** (probabilités, dénombrement et algorithmique) : univers équiprobable d'un digicode lettre-chiffre, probabilités d'un événement, nombres premiers parmi les chiffres, dénombrement et durée, sécurité d'un code, lecture d'un programme par blocs.

**Difficulté et gestion du temps** : 2 h pour 100 points répartis en cinq exercices inégaux (20/19/21/21/19), soit environ 20 à 25 minutes par exercice. L'exercice 1 est un QCM rapide (environ 2 minutes par question) : on enchaîne sans justification. L'exercice 2 enchaîne des calculs directs. L'exercice 3 est très court si l'on pose directement $x$. L'exercice 4 concentre la difficulté géométrique en partie A (Pythagore, puis preuve du parallélisme pour appliquer Thalès et calculer l'aire) et du calcul proportionnel en partie B. L'exercice 5 est rapide hormis la lecture du programme de la Q6. **Questions abordables à ne pas laisser passer** : tout l'exercice 1 (QCM), les Q1 à Q4a de l'exercice 2, les Q1 à Q4b de l'exercice 3, la partie B de l'exercice 4, les Q1 à Q5b de l'exercice 5.

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, une seule réponse est exacte ; aucune justification n'est demandée sur la copie. **Rappel de cours** : un nombre premier n'a que deux diviseurs (1 et lui-même) ; dans un tableur, étirer une formule décale les références relatives d'autant de colonnes (ou de lignes) que l'étirement ; l'identité $a^2 - b^2 = (a-b)(a+b)$ sert à factoriser.

Dans une homothétie de centre O, on obtient le rapport au signe près en divisant une longueur de l'image par la longueur correspondante de la figure de départ. Le rapport est positif si un sommet et son image sont sur la même demi-droite d'origine O, négatif s'ils sont de part et d'autre de O.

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
> Quelle valeur faut-il lire dans la cellule `B1` pour effectuer le calcul ?

#### Solution

L'étirement décale la référence relative d'une colonne vers la droite. La formule `=-4*A1-12` devient `=-4*B1-12`.

On lit 5 dans la cellule `B1`. La valeur affichée en `B2` est donc

$$
-4 \times 5 - 12 = \boxed{-32}.
$$

**Réponse A.**

> [!METHODE]
> Dans un tableur, une référence relative comme `A1` se décale quand on recopie la formule. Une référence absolue comme `$A$1` reste fixe.

### Q3
> [!INDICATION]
> Comment calcule-t-on le rapport d'une homothétie de centre O ? Quel est le rôle de la position de O par rapport aux deux carrés ?

> [!INDICATION]
> Comparer les diagonales horizontales en comptant les grands carreaux. Repérer ensuite les sommets gauches des deux carrés par rapport à O.

#### Solution

Le sommet gauche du carré A et son image, le sommet gauche du carré B, sont sur la même demi-droite d'origine O. Le rapport est donc positif. Sur le quadrillage, la diagonale horizontale mesure 2 grands carreaux pour A et 4 pour B.

$$
k = \frac{4}{2} = \boxed{2}.
$$

**Réponse D.**

> [!PIEGE]
> Diviser la longueur sur l'image B par celle sur le carré de départ A. En inversant le quotient, on obtient le rapport qui transforme B en A.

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
> Où est l'angle droit du triangle TER ? Quel côté est l'hypoténuse ?

> [!INDICATION]
> Par rapport à l'angle en E, quel rôle joue [RE] ? Quel rapport trigonométrique relie RE à TE ?

#### Solution

Le triangle TER est rectangle en R. Pour l'angle $\widehat{TER} = 39^\circ$, le côté adjacent est [RE] et l'hypoténuse est [TE], de longueur 7,4 cm.

$$
\begin{aligned}
\cos(39^\circ) &= \frac{RE}{TE}\\
RE &= 7{,}4 \times \cos(39^\circ)\\
&\approx \boxed{5{,}75\ \text{cm}}.
\end{aligned}
$$

**Réponse B.**

> [!PIEGE]
> Le sinus de l'angle en E ferait intervenir le côté opposé [TR]. Régler la calculatrice en degrés avant de faire le calcul.

## Exercice 2 (19 points) — masses et masses volumiques de colis

Données de l'énoncé : masses (kg) — A : 4 ; B : 9 ; C : 2 ; D : 7 ; E : 11.

Dimensions (m)

- A : $0{,}4 \times 0{,}3 \times 0{,}5$ ;
- B : $0{,}5 \times 0{,}4 \times 0{,}8$ ;
- C : $0{,}3 \times 0{,}1 \times 0{,}5$ ;
- D : $0{,}4 \times 0{,}3 \times 0{,}7$ ;
- E : $0{,}5 \times 0{,}4 \times 0{,}6$.

**Rappel de cours** : la moyenne d'une série est $\frac{\text{somme des valeurs}}{\text{effectif total}}$ ; la médiane d'une série triée de $n$ valeurs est la valeur de rang $\frac{n+1}{2}$ si $n$ est impair (moyenne des deux valeurs centrales si $n$ est pair).

Dans une situation d'équiprobabilité, $P(\text{événement}) = \frac{\text{effectif favorable}}{\text{effectif total}}$.

Le volume d'un pavé droit est $V = L \times l \times h$ ; la masse volumique est $\rho = \frac{m}{V}$.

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
> Pour vérifier une médiane, compter les valeurs inférieures ou égales à cette médiane, puis les valeurs supérieures ou égales. Chaque groupe doit contenir au moins la moitié de l'effectif. Ici, la masse de 7 kg compte dans les deux groupes.

### Q3
> [!INDICATION]
> Quels colis ont une masse strictement inférieure à 8 kg ?

> [!INDICATION]
> Le tirage d'un colis parmi 5 est équiprobable : probabilité = favorable / total.

#### Solution

Les colis A (4 kg), C (2 kg) et D (7 kg) ont une masse inférieure à 8 kg : 3 cas favorables sur 5.

$$
\begin{aligned}
P(\text{masse} < 8\ \text{kg}) &= \frac{3}{5}\\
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

Programme : choisir un nombre ; multiplier par $-2$ ; ajouter 4 ; multiplier par 4. **Rappel de cours** : pour exécuter un programme de calcul avec une lettre $x$, on remplace le nombre par $x$ à chaque étape et on simplifie.

Une fonction de la forme $f(x) = ax + b$ est affine, sa représentation graphique est une droite de coefficient directeur $a$ et d'ordonnée à l'origine $b$. L'équation $f(x) = 0$ donne les abscisses des points où la droite rencontre l'axe des abscisses.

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

D'après la question 3, obtenir 4 revient à résoudre l'équation de la question 4a.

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

**Seule la représentation graphique 3** passe par les deux points $(0\,;16)$ et $(2\,;0)$. La droite 1 monte de gauche à droite et la droite 2 coupe l'axe des ordonnées en 8.

> [!METHODE]
> Pour reconnaître la droite représentant $f(x)=ax+b$, on peut repérer deux de ses points. Le premier est $(0\,;b)$. Si $a$ est non nul, on trouve le point d'intersection avec l'axe des abscisses en résolvant $f(x)=0$.

## Exercice 4 (21 points) — champ triangulaire et mélange de graines

Partie A : étude géométrique du terrain (questions QA1 à QA3). Partie B : étude du prix du mélange de graines (questions QB1 à QB3). Les parties sont indépendantes. Données : triangle ABC rectangle en B ; C, E, A alignés ; C, D, B alignés ; AB = 600 m ; BC = 450 m ; CD = 270 m. La figure marque un angle droit en D entre [DC] et [DE].

**Rappel de cours** : théorème de Pythagore ($AC^2 = AB^2 + BC^2$ dans un triangle rectangle en B).

Deux droites perpendiculaires à une même droite sont parallèles. Dans le triangle CAB, si D appartient à [CB], E à [CA] et (ED) est parallèle à (AB), le théorème de Thalès donne $\frac{DE}{AB} = \frac{CD}{CB} = \frac{CE}{CA}$.

L'aire d'un triangle rectangle est la moitié du produit des longueurs des deux côtés de l'angle droit. Dans un agrandissement ou une réduction de rapport $k$, les aires sont multipliées par $k^2$ ; un ratio $a:b:c$ se simplifie en divisant par le PGCD ; deux répartitions sont proportionnelles si les fractions correspondantes sont égales.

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
> Repérer les angles droits en B et en D. À quelle droite (AB) et (ED) sont-elles toutes deux perpendiculaires ?

> [!INDICATION]
> Quelle propriété relie deux droites perpendiculaires à une même droite ?

#### Solution

Comme ABC est rectangle en B, $(AB) \perp (BC)$. Le codage en D donne $(ED) \perp (CD)$. Or C, D et B sont alignés, donc (CD) et (BC) désignent la même droite.

Les droites (ED) et (AB) sont perpendiculaires à une même droite. Elles sont donc parallèles.

$$
\boxed{(ED) \parallel (AB).}
$$

### QA2b
> [!INDICATION]
> Appliquer le théorème de Thalès dans le triangle CAB : quel rapport fait intervenir DE et AB ?

#### Solution

Dans le triangle CAB, D appartient à [CB] et E à [CA]. D'après la question A2a, les droites (ED) et (AB) sont parallèles. Le théorème de Thalès donne donc

$$
\begin{aligned}
\frac{DE}{AB} &= \frac{CD}{CB}\\
&= \frac{270}{450}\\
&= \frac{3}{5}.
\end{aligned}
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
&= \boxed{1\,433{,}70\ \text{euros}}.
\end{aligned}
$$

$$
1\,433{,}70\ \text{euros} \leq 1\,500\ \text{euros}
$$

**Oui, le budget est suffisant** (il reste $66{,}30$ €).

> [!PIEGE]
> Ne pas oublier les trois graines dans le coût total, et ne pas confondre masse et prix : chaque ligne est masse (kg) × prix au kg (€/kg).

## Exercice 5 (19 points) — digicode

Le code est une lettre (A, B ou C) suivie d'un chiffre (0 à 9). Pour les questions 2 à 4, on suppose que tous les codes possibles sont équiprobables.

**Rappel de cours** : dans une expérience équiprobable, chaque issue a pour probabilité $\frac{1}{\text{nombre d'issues}}$ ; le nombre de codes possibles se compte par le principe multiplicatif (nombre de lettres × nombre de chiffres) ; un nombre premier est un entier naturel supérieur ou égal à 2 qui n'a que deux diviseurs (1 et lui-même) : parmi les chiffres 0-9, seuls 2, 3, 5 et 7 sont premiers.

### Q1
> [!INDICATION]
> Quelles sont les contraintes sur le code ? Proposer deux couples (lettre ; chiffre) distincts.

#### Solution

Deux codes différents possibles, par exemple :

$$
\boxed{\text{A0 et B7}}
$$

(tout couple de codes distincts convient).

### Q2
> [!INDICATION]
> Combien de lettres possibles ? Quelle probabilité pour chacune, le choix étant équiprobable ?

#### Solution

3 lettres équiprobables, une seule est C :

$$
P(\text{lettre C}) = \boxed{\frac{1}{3}}.
$$

### Q3
> [!INDICATION]
> Même raisonnement avec les chiffres de 0 à 9 : combien d'issues, combien favorables au chiffre 7 ?

#### Solution

10 chiffres équiprobables, un seul est 7 :

$$
P(\text{chiffre 7}) = \boxed{\frac{1}{10}}.
$$

### Q4
> [!INDICATION]
> Quels chiffres de 0 à 9 sont des nombres premiers ? (0 et 1 ne le sont pas.)

#### Solution

On garde l'hypothèse d'équiprobabilité, car l'énoncé ne précise pas comment la grand-mère tient compte de sa préférence. Les chiffres premiers sont 2, 3, 5 et 7 : 4 cas favorables sur 10. La lettre n'intervient pas.

$$
\begin{aligned}
P(\text{chiffre premier}) &= \frac{4}{10}\\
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

**Oui** : en testant tous les codes sans répéter, Léna ouvre la porte en 2 min 30 s au maximum, donc en moins de 3 minutes.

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

Pour B5, la lettre est bien B, mais le chiffre 5 est différent de 7. Les deux conditions reliées par « et » ne sont donc pas toutes les deux vérifiées. Le programme exécute la branche « sinon » et affiche **« Code faux » pendant 2 secondes**.

### Q6b
> [!INDICATION]
> Où le code valide est-il inscrit dans le programme ? Le lire dans les blocs de comparaison.

#### Solution

Le programme affiche « Code correct » lorsque la lettre saisie est B **et** que le chiffre saisi est 7. Le code est donc **B7**.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : décomposition en facteurs premiers (facteurs tous premiers, produit vérifié) ; tableur (étirement → références relatives décalées) ; homothétie (quotient des longueurs, puis signe selon la position du sommet et de son image par rapport à O) ; factorisation par $a^2 - b^2$ ; cosinus dans un triangle rectangle (côté adjacent divisé par l'hypoténuse).
- **Statistiques et grandeurs (exercice 2)** : moyenne = somme/effectif ; médiane = valeur centrale de la série triée ; probabilité = favorable/total en équiprobabilité ; volume du pavé $L \times l \times h$ ; masse volumique $\rho = m/V$, et comparaison de deux masses volumiques (et non de deux masses).
- **Programme de calcul et affine (exercice 3)** : exécution pas à pas avec un nombre puis avec $x$ ; expression littérale ; équation du premier degré (isoler $x$) ; courbe d'une affine = droite, sens donné par le signe de $a$, intersection avec l'axe des ordonnées en $(0\,;16)$ et avec l'axe des abscisses en $(2\,;0)$ pour la fonction de l'exercice.
- **Géométrie (exercice 4, partie A)** : Pythagore dans le triangle rectangle ; parallélisme de deux droites perpendiculaires à une même droite ; Thalès pour calculer une longueur ; aire = $\frac{1}{2} \times$ base $\times$ hauteur (ou aires × $k^2$).
- **Proportionnalité et ratios (exercice 4, partie B)** : comparer des ratios par les fractions ou après simplification ; répartition prescrite pour une surface de référence → coefficient $\frac{S}{S_{\text{réf}}}$ ; coût total obtenu en additionnant les produits des masses par les prix au kg.
- **Probabilités et digicode (exercice 5)** : univers équiprobable de 30 codes ; principe multiplicatif ($3 \times 10$) ; probabilité d'un chiffre premier ($\frac{4}{10} = \frac{2}{5}$) ; temps de test systématique ($30 \times 5 = 150$ s) ; sécurité d'un code = taille de l'espace des clés et essais autorisés ; lecture d'un programme par blocs de comparaison.

**Pré-requis à revoir** : calcul fractionnaire et décimal (arrondis), décomposition en facteurs premiers, tableur (références relatives), identités remarquables, statistiques (moyenne, médiane), probabilités sur univers fini, volumes, cosinus, Pythagore, parallélisme, Thalès, fonctions affines et leur représentation graphique, proportionnalité, lecture de programmes par blocs.

**Questions classiques transposables à d'autres sujets** : QCM de l'exercice 1 (notamment $a^2-b^2$ et le tableur) ; moyenne/médiane/probabilité de l'exercice 2 ; programme de calcul avec $x$ et équation de l'exercice 3 ; calcul d'une aire à l'aide du théorème de Thalès (exercice 4, partie A) ; répartition proportionnelle et budget de la partie B ; digicode et nombres premiers de l'exercice 5.
