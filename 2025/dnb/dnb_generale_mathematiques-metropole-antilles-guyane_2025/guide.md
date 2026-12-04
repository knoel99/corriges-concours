# DNB Série générale — Mathématiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Présentation du sujet

Sujet 25GENMATMEAG1 du diplôme national du brevet, série générale, session de juin 2025 (code MEAG1) : 2 h, 100 points, calculatrice autorisée en mode examen. Cinq exercices indépendants, à traiter dans l'ordre que l'on veut. Toutes les réponses doivent être justifiées, sauf au QCM.

| Exercice | Thème | Notions du cycle 4 | Points |
|---|---|---|---|
| 1 | Urnes et tirages | probabilités, nombres premiers, multiples | 20 |
| 2 | Aquathlon | Pythagore, réciproque de Thalès, tangente, médiane, vitesse | 23 |
| 3 | QCM de six questions | proportionnalité, transformations, pourcentages, aire, développement, volume | 18 |
| 4 | Programmes de calcul | calcul littéral, équation, Scratch | 20 |
| 5 | Acheter ou louer une voiture | tableur, fonctions affines et linéaires, lecture graphique | 19 |

Difficulté : sujet très classique, sans piège de fond. Les points se perdent surtout sur la rédaction : citer le théorème utilisé et son hypothèse (triangle rectangle, points alignés dans le même ordre), donner l'unité, conclure par une phrase. Gestion du temps : environ 20 minutes par exercice, en commençant par ceux où l'on se sent le plus à l'aise ; le QCM se traite vite, mais chaque calcul mérite d'être posé au brouillon.

Limites de ce corrigé : aucun rapport de jury ni corrigé officiel n'a été trouvé pour cette épreuve. Les conseils de rédaction ci-dessous sont des exigences générales, pas des attentes publiées d'un jury.

## Exercice 1 — Probabilités avec deux urnes

Toutes les questions reposent sur la même idée : les boules sont indiscernables, donc chaque boule a la même chance d'être tirée, et une probabilité est le quotient du nombre d'issues favorables par le nombre d'issues possibles.

### Question 1

> [!INDICATION]
> Commencez par lister les numéros pairs de l'urne A.

> [!INDICATION]
> Combien y a-t-il de boules en tout dans l'urne A ?

#### Solution

Les numéros pairs de l'urne A sont 10, 12, 24 et 30 : 4 issues favorables sur 6 issues équiprobables.

$$P(\text{pair}) = \frac{4}{6} = \frac{2}{3}$$

**La probabilité d'obtenir un nombre pair est $\dfrac{2}{3}$.**

> [!METHODE]
> Probabilité dans une situation d'équiprobabilité : nombre d'issues favorables divisé par nombre d'issues possibles. Simplifiez la fraction à la fin.

### Question 2

> [!INDICATION]
> Rappelez la définition d'un nombre premier, puis testez chaque numéro de l'urne B.

> [!INDICATION]
> Pour 21 et 25, cherchez un diviseur autre que 1 et le nombre lui-même.

#### Solution

Un nombre premier a exactement deux diviseurs : 1 et lui-même.

- 2, 5 et 17 sont premiers ;
- 6, 8, 18 et 22 sont pairs et différents de 2 : ils sont divisibles par 2 ;
- 21 = 3 × 7 et 25 = 5 × 5 ne sont pas premiers.

Il y a donc 3 boules favorables sur 9 :

$$P(\text{premier}) = \frac{3}{9} = \frac{1}{3}$$

> [!PIEGE]
> 2 est premier (c'est le seul nombre premier pair) ; 1 ne l'est pas. Et 21 « a l'air » premier, mais 21 = 3 × 7.

### Question 3

> [!INDICATION]
> Un multiple de 6 s'écrit 6 × k avec k entier : comptez-les dans chaque urne.

#### Solution

- Urne A : 12 = 6 × 2, 24 = 6 × 4 et 30 = 6 × 5, soit 3 boules.
- Urne B : 6 = 6 × 1 et 18 = 6 × 3, soit 2 boules.

**L'urne A contient le plus de boules dont le numéro est multiple de 6.**

> [!PIEGE]
> La question porte sur le **nombre** de boules, pas sur une probabilité : inutile de diviser par le nombre de boules de chaque urne.

### Question 4

> [!INDICATION]
> Calculez la probabilité dans l'urne A, puis dans l'urne B, et comparez.

> [!INDICATION]
> Attention, « supérieur ou égal à 20 » inclut 20 ; ici aucune boule ne porte 20, mais lisez bien chaque numéro.

#### Solution

Urne A : 24 et 30 conviennent.

$$P_A = \frac{2}{6} = \frac{1}{3}$$

Urne B : 21, 22 et 25 conviennent.

$$P_B = \frac{3}{9} = \frac{1}{3}$$

**Les deux probabilités sont égales à $\dfrac{1}{3}$ : le choix de l'urne ne change rien.**

> [!METHODE]
> Pour montrer que deux probabilités sont égales, simplifiez chaque fraction jusqu'à sa forme irréductible : deux fractions égales ont la même forme irréductible.

### Question 5

> [!INDICATION]
> Après l'ajout, le nombre de boules change dans chaque urne, et le nombre de boules favorables aussi.

> [!INDICATION]
> Pour comparer deux fractions, réduisez-les au même dénominateur ou donnez leurs valeurs décimales.

#### Solution

On ajoute une boule numérotée 50 dans chaque urne ; 50 est supérieur à 20.

- Urne A : 7 boules, dont 3 favorables (24, 30, 50).
- Urne B : 10 boules, dont 4 favorables (21, 22, 25, 50).

$$P_A = \frac{3}{7} \approx 0{,}429$$

$$\begin{aligned}
P_B &= \frac{4}{10} \\
&= \frac{2}{5} = 0{,}4
\end{aligned}$$

Avec le dénominateur commun 70 :

$$\frac{3}{7} = \frac{30}{70}$$

$$\frac{2}{5} = \frac{28}{70}$$

**Les probabilités ne sont plus égales : l'urne A donne une probabilité plus grande.**

> [!PIEGE]
> Ajouter la même chose en haut et en bas d'une fraction ne conserve pas son égalité avec une autre : $\frac{2+1}{6+1}$ et $\frac{3+1}{9+1}$ ne sont pas égales, alors que $\frac{2}{6}$ et $\frac{3}{9}$ l'étaient.

## Exercice 2 — Un aquathlon

Partie A : géométrie dans une configuration de Thalès « emboîtée » (triangles ADC et AEB). On enchaîne longueur par soustraction, Pythagore, réciproque de Thalès et tangente. Partie B : statistiques et vitesse.

### Question 1

> [!INDICATION]
> Où se trouve D par rapport à A et E ?

#### Solution

A, D et E sont alignés et D est sur le segment [AE] (figure). Donc :

$$\begin{aligned}
AD &= AE - DE \\
&= 250 - 50 \\
&= 200 \text{ m}
\end{aligned}$$

### Question 2

> [!INDICATION]
> Le triangle ADC est rectangle : quel théorème relie ses trois côtés ?

> [!INDICATION]
> Repérez l'hypoténuse : c'est le côté opposé à l'angle droit en A.

#### Solution

Le triangle ADC est rectangle en A, d'hypoténuse [CD]. D'après le théorème de Pythagore :

$$\begin{aligned}
CD^2 &= AC^2 + AD^2 \\
&= 480^2 + 200^2 \\
&= 230\,400 + 40\,000 \\
&= 270\,400
\end{aligned}$$

$$CD = \sqrt{270\,400} = 520$$

**CD = 520 m.**

> [!METHODE]
> Rédaction type : « Le triangle … est rectangle en …, donc d'après le théorème de Pythagore … ». L'hypothèse (triangle rectangle) doit précéder l'égalité.

### Question 3a

> [!INDICATION]
> Pour prouver un parallélisme à partir de longueurs, pensez à la réciproque du théorème de Thalès.

> [!INDICATION]
> Il vous faut AB : B est dans le prolongement de [AC].

#### Solution

Les points A, C, B et les points A, D, E sont alignés dans le même ordre. On a AB = AC + CB = 600 m.

$$\frac{AC}{AB} = \frac{480}{600} = 0{,}8$$

$$\frac{AD}{AE} = \frac{200}{250} = 0{,}8$$

Les rapports sont égaux, donc d'après la réciproque du théorème de Thalès, **les droites (CD) et (BE) sont parallèles.**

> [!PIEGE]
> Comparer $\frac{AC}{CB}$ et $\frac{AD}{DE}$ donne aussi 4 et 4, mais la forme du cours est $\frac{AC}{AB} = \frac{AD}{AE}$ : prenez les longueurs depuis le sommet commun A. Et n'oubliez pas de citer l'alignement « dans le même ordre ».

### Question 3b

> [!INDICATION]
> Dans le triangle rectangle ADC, vous connaissez les deux côtés de l'angle droit : quel rapport trigonométrique les relie ?

#### Solution

Dans le triangle ADC rectangle en A, AD est le côté opposé à $\widehat{ACD}$ et AC le côté adjacent :

$$\begin{aligned}
\tan \widehat{ACD} &= \frac{AD}{AC} \\
&= \frac{200}{480} \\
&= \frac{5}{12}
\end{aligned}$$

À la calculatrice (touche arctan ou $\tan^{-1}$) :

$$\widehat{ACD} \approx 22{,}6°$$

**L'angle mesure environ 22,6°, il est supérieur à 20°.**

> [!METHODE]
> On peut aussi utiliser le cosinus avec l'hypoténuse calculée en 2 : $\cos \widehat{ACD} = \frac{480}{520}$, qui donne le même angle. La tangente est plus sûre : elle n'utilise que des données de l'énoncé.

> [!PIEGE]
> Vérifiez que la calculatrice est en degrés.

### Question 3c

> [!INDICATION]
> Relisez les deux conditions de validation.

#### Solution

Les droites (CD) et (BE) sont parallèles (3a) et $\widehat{ACD} > 20°$ (3b). **Le parcours est validé.**

### Question 4

> [!INDICATION]
> La série a 9 valeurs : laquelle partage la série en deux groupes de même effectif ?

#### Solution

Les 9 temps sont rangés dans l'ordre croissant ; 9 est impair, la médiane est la 5ᵉ valeur.

**Le temps médian est 6 min** : 4 élèves ont nagé plus vite, 4 plus lentement.

> [!PIEGE]
> La médiane n'est pas la moyenne, et il faut ranger les valeurs avant de chercher la valeur du milieu (ici, elles l'étaient déjà).

### Question 5

> [!INDICATION]
> Calculez la vitesse de l'élève le plus rapide, puis exprimez-la dans la même unité que celle du poisson.

> [!INDICATION]
> 5 min 30 s = 330 s ; et 1 m/s = 3,6 km/h.

#### Solution

L'élève le plus rapide parcourt 200 m en 330 s :

$$v = \frac{200}{330} \approx 0{,}61 \text{ m/s}$$

$$v \approx 0{,}606 \times 3{,}6 \approx 2{,}2 \text{ km/h}$$

Le poisson nage à 5 km/h. **Le poisson rouge nage plus vite que l'élève le plus rapide.**

> [!METHODE]
> Autre voie : à 5 km/h, soit environ 1,39 m/s, le poisson parcourrait environ 458 m en 330 s, bien plus que 200 m.

> [!PIEGE]
> 5 min 30 s n'est pas 5,30 min mais 5,5 min.

## Exercice 3 — QCM

Six questions indépendantes, sans justification demandée. Un calcul au brouillon reste indispensable pour ne pas répondre au hasard.

### Question 1 (QCM)

> [!INDICATION]
> Situation de proportionnalité : passez par le prix d'un melon.

#### Solution

Un melon coûte 8,40 ÷ 3 = 2,80 €, donc 5 melons coûtent 5 × 2,80 = 14 €. **Réponse C.**

### Question 2 (QCM)

> [!INDICATION]
> Regardez si la figure 2 a la même orientation que la figure 1, ou si elle est « retournée ».

> [!INDICATION]
> Une translation, une rotation ou une symétrie centrale ne retournent pas une figure ; seule une symétrie axiale le fait.

#### Solution

En relevant les sommets sur le quadrillage, la figure 2 est l'image de la figure 1 par la symétrie d'axe une droite oblique qui suit les diagonales des carreaux : la figure est retournée : ses sommets, parcourus dans le même ordre, tournent en sens inverse. Aucune translation, rotation ou symétrie centrale n'envoie la figure 1 sur la figure 2. **Réponse D (symétrie axiale).**

> [!METHODE]
> Suivez les sommets dans le même sens de parcours sur les deux figures : si l'un tourne dans le sens des aiguilles d'une montre et l'autre en sens inverse, la transformation est une symétrie axiale.

### Question 3 (QCM)

> [!INDICATION]
> Augmenter de 20 %, c'est multiplier par un coefficient.

#### Solution

$350 \times 1{,}20 = 420$. **Réponse A.**

### Question 4 (QCM)

> [!INDICATION]
> Où est l'angle droit ? Les deux côtés qui le forment jouent le rôle de base et de hauteur.

#### Solution

Le triangle est rectangle en B ; les côtés de l'angle droit mesurent 6 cm et 4,5 cm.

$$\mathcal{A} = \frac{6 \times 4{,}5}{2} = 13{,}5 \text{ cm}^2$$

**Réponse B.**

> [!PIEGE]
> L'hypoténuse (7,5 cm) n'intervient pas ; 27 cm² est l'oubli de la division par 2.

### Question 5 (QCM)

> [!INDICATION]
> Double distributivité : chaque terme de la première parenthèse multiplie chaque terme de la seconde.

#### Solution

$$\begin{aligned}
(2x + 3)(x - 4) &= 2x^2 - 8x + 3x - 12 \\
&= 2x^2 - 5x - 12
\end{aligned}$$

**Réponse A.**

### Question 6 (QCM)

> [!INDICATION]
> Volume d'une pyramide : un tiers de l'aire de la base multipliée par la hauteur.

#### Solution

$$V = \frac{7 \times 4 \times 12}{3} = 112 \text{ cm}^3$$

**Réponse B.**

> [!PIEGE]
> 336 cm³ est l'oubli du facteur $\frac{1}{3}$ (volume du pavé).

## Exercice 4 — Programmes de calcul

Partie A : on teste puis on prouve avec une lettre. Partie B : on traduit un programme Scratch en expression littérale, on résout une équation, puis on modifie le programme.

### Question 1

> [!INDICATION]
> Appliquez les étapes une par une.

#### Solution

10 − 4 = 6 ; 6 × 2 = 12 ; 12 + 8 = 20. **On obtient bien 20.**

### Question 2

> [!INDICATION]
> Attention aux règles de signe.

#### Solution

−7 − 4 = −11 ; −11 × 2 = −22 ; −22 + 8 = −14. **Le résultat est −14.**

### Question 3

> [!INDICATION]
> Deux exemples ne suffisent pas à prouver une propriété « quel que soit le nombre » : utilisez une lettre.

> [!INDICATION]
> Développez puis réduisez l'expression obtenue.

#### Solution

Avec $x$ au départ :

$$\begin{aligned}
(x - 4) \times 2 + 8 &= 2x - 8 + 8 \\
&= 2x
\end{aligned}$$

**Zoé a raison : le résultat est toujours le double du nombre de départ.**

> [!METHODE]
> Pour prouver « toujours », on calcule avec une lettre ; pour prouver « pas toujours », un seul contre-exemple suffit.

### Question 4

> [!INDICATION]
> La variable « résultat » est modifiée à chaque ligne : suivez sa valeur.

#### Solution

- « mettre résultat à réponse × 4 » : $4x$ ;
- « mettre résultat à résultat + 10 » : $4x + 10$ ;
- « mettre résultat à résultat × 5 » : $(4x + 10) \times 5$.

$$\begin{aligned}
(4x + 10) \times 5 &= 20x + 50
\end{aligned}$$

**Le résultat est $20x + 50$.**

> [!PIEGE]
> Les parenthèses sont indispensables : $4x + 10 \times 5$ vaudrait $4x + 50$.

### Question 5

> [!INDICATION]
> Traduisez la question par une équation, à l'aide de la question 4.

#### Solution

$$\begin{aligned}
20x + 50 &= 75 \\
20x &= 25 \\
x &= 1{,}25
\end{aligned}$$

Vérification : 1,25 × 4 = 5 ; 5 + 10 = 15 ; 15 × 5 = 75. **Il faut choisir 1,25.**

### Question 6

> [!INDICATION]
> Après la cinquième ligne, que vaut « résultat » ? Que faut-il lui retirer pour obtenir $20x$ ?

#### Solution

Après la cinquième ligne, résultat vaut $20x + 50$. La sixième ligne doit retirer 50 :

**mettre résultat à (résultat) − (50)**

On obtient $20x + 50 - 50 = 20x$, soit 20 fois le nombre de départ.

## Exercice 5 — Acheter ou louer une voiture

On compare un coût fixe plus un coût mensuel (fonction affine) et un coût seulement mensuel (fonction linéaire). Le tableur et le graphique ne sont que deux façons de lire la même comparaison.

### Question 1

> [!INDICATION]
> Une année, c'est 12 mois d'assurance en plus du prix d'achat.

#### Solution

$$\begin{aligned}
22\,400 + 75 \times 12 &= 22\,400 + 900 \\
&= 23\,300 \text{ €}
\end{aligned}$$

### Question 2

> [!INDICATION]
> Calculez la dépense de chaque option après 36 mois, puis faites la différence.

#### Solution

$$\begin{aligned}
\text{Achat} &: 22\,400 + 75 \times 36 = 25\,100 \text{ €} \\
\text{Location} &: 425 \times 36 = 15\,300 \text{ €}
\end{aligned}$$

$$25\,100 - 15\,300 = 9\,800$$

**L'économie réalisée avec la location est de 9 800 €.**

> [!PIEGE]
> L'énoncé donne déjà la valeur de l'achat à 36 mois dans le tableau (25 100 €) : c'est un moyen de contrôler son calcul.

### Question 3

> [!INDICATION]
> La dépense en location est proportionnelle au nombre de mois, écrit dans la cellule au-dessus, en ligne 1.

> [!INDICATION]
> Une formule de tableur commence par « = ».

#### Solution

**`=425*B1`**

Étendue jusqu'à F3, elle devient `=425*C1`, …, `=425*F1` et donne 5 100 ; 10 200 ; 15 300 ; 20 400 ; 25 500.

> [!PIEGE]
> Écrire `=425*12` donne le bon nombre en B3 mais pas dans les autres cellules : la formule doit faire référence à la cellule du nombre de mois.

### Question 4

> [!INDICATION]
> Séparez ce que l'on paie une seule fois de ce que l'on paie chaque mois.

#### Solution

$$f(x) = 75x + 22\,400$$

$f$ est une fonction affine : 22 400 est le prix payé une fois, 75 le coût par mois.

### Question 5

> [!INDICATION]
> L'option la plus avantageuse est celle dont la courbe est la plus basse.

> [!INDICATION]
> Repérez l'abscisse du point d'intersection des deux droites.

#### Solution

Les droites $C_f$ et $C_g$ se coupent au point d'abscisse 64 environ. Avant, $C_g$ est en dessous (la location coûte moins cher) ; après, $C_f$ est en dessous (l'achat coûte moins cher).

Contrôle par le calcul : $425x = 75x + 22\,400$ donne $350x = 22\,400$, d'où $x = 64$. À 64 mois, les deux options coûtent 27 200 €.

**L'option Achat est la plus avantageuse au-delà de 64 mois, c'est-à-dire à partir du 65ᵉ mois.**

> [!METHODE]
> « La plus avantageuse » = « la dépense la plus faible » = « la courbe la plus basse ». Une lecture graphique se rédige en citant le point lu (ici l'intersection) et son abscisse.

## Bilan

- **Probabilités** : équiprobabilité justifiée (boules indiscernables), fraction favorables / possibles, comparaison de fractions par dénominateur commun.
- **Géométrie** : enchaînement classique Pythagore → réciproque de Thalès → tangente dans une même figure. Toujours écrire l'hypothèse avant le théorème.
- **Calcul littéral** : une lettre pour prouver « toujours », un contre-exemple pour réfuter ; double distributivité ; équation du premier degré avec vérification.
- **Fonctions** : distinguer fonction linéaire (location) et affine (achat) ; une intersection de droites se lit sur le graphique et se confirme par une équation.
- **À revoir si besoin** : nombres premiers, conversion de durées (min et s) et de vitesses (m/s et km/h), formules d'aire et de volume, syntaxe d'une formule de tableur.
- Questions transposables : comparer deux tarifs (abonnement ou non), valider une figure par la réciproque de Thalès, programme de calcul « magique ».
