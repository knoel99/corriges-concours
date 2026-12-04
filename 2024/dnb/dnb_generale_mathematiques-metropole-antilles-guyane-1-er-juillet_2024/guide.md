# DNB Série générale — Mathématiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

## Présentation du sujet

Sujet 24GENMATMEAG1 du diplôme national du brevet, série générale, session 2024 : 2 heures, 100 points, calculatrice autorisée (mode examen ou « type collège »). Cinq exercices ; toutes les réponses doivent être justifiées, sauf au QCM.

| Exercice | Points | Thème | Notions du cycle 4 |
|---|---|---|---|
| 1 | 20 | Roulette de casino | probabilités, équiprobabilité, événement contraire, comparaison de fractions |
| 2 | 20 | Deux programmes de calcul (dont un Scratch) | calcul littéral, développement, double distributivité, preuve « pour tout $x$ » |
| 3 | 22 | Triangle inscrit dans un cercle | réciproque de Pythagore, théorème de Thalès, aires, pourcentage |
| 4 | 18 | QCM de six questions | fonctions (image, antécédent), puissances, translation, médiane, cosinus |
| 5 | 20 | Club de natation | décomposition en facteurs premiers, diviseurs communs ; volume d'un pavé, proportion |

**Difficulté.** Sujet très classique, sans question piège de haut niveau. Les points se perdent surtout sur la lecture des documents (la roue de l'exercice 1, le programme Scratch, le graphique du QCM), sur l'oubli du 0 à la roulette et sur la rédaction des théorèmes de géométrie (hypothèses à citer).

**Questions à ne pas laisser passer.** Tout l'exercice 4 (18 points, réponses rapides), les questions 1 de chaque exercice, le calcul du volume de la piscine.

**Gestion du temps.** Environ 20 minutes par exercice, en gardant 10 minutes de relecture. Le QCM se traite en 10 minutes s'il est fait au brouillon avec soin.

**Limite de ce corrigé.** Aucun rapport de jury ni corrigé officiel n'a été trouvé pour ce sujet : les conseils de rédaction ci-dessous sont des exigences générales de rigueur, pas des attentes de jury.

## Exercice 1 — Roulette (20 points)

On reconnaît une expérience aléatoire à issues équiprobables : toutes les probabilités se calculent en comptant des cases. Il faut lire la roue avec soin.

### Question 1

> [!INDICATION]
> Combien la roue porte-t-elle de numéros en tout ? Attention au premier.

> [!INDICATION]
> Que signifie « la même probabilité de s'arrêter sur chaque numéro » pour le calcul ?

#### Solution

La roue porte les entiers de 0 à 36, soit 37 numéros. La bille a la même probabilité de s'arrêter sur chacun : il y a équiprobabilité entre 37 issues. Le numéro 7 correspond à une seule issue, donc

$$
P(\text{« 7 »}) = \frac{1}{37}.
$$

> [!PIEGE]
> De 0 à 36, il y a 37 nombres et non 36 : on compte le 0.

### Question 2

> [!INDICATION]
> Relevez sur la figure tous les numéros portés par une case noire.

> [!INDICATION]
> Gardez ensuite uniquement les numéros pairs, puis divisez par le nombre total d'issues.

#### Solution

Sur la figure, les cases noires portent les numéros 2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33 et 35 (18 cases ; la case 0 n'est pas noire). Les numéros pairs parmi eux sont 2, 4, 6, 8, 10, 20, 22, 24, 26 et 28 : 10 cases. Par équiprobabilité :

$$
\boxed{P(\text{« noire et paire »}) = \frac{10}{37}}
$$

> [!METHODE]
> Pour un événement « A et B », on liste les issues qui vérifient les deux conditions à la fois. Lister par écrit évite d'en oublier ou d'en compter deux fois.

> [!PIEGE]
> Les noirs et les pairs ne se correspondent pas toujours : 11, 13, 29… sont noirs mais impairs. On ne peut pas répondre « la moitié des noirs » sans vérifier.

### Question 3

> [!INDICATION]
> a. Écrivez la liste des numéros concernés, en commençant par le plus petit numéro de la roue.

> [!INDICATION]
> b. Les deux événements des questions a et b peuvent-ils se produire en même temps ? Couvrent-ils tous les cas ?

> [!INDICATION]
> c. Pour comparer deux fractions, on peut comparer leurs valeurs décimales.

#### Solution

**a.** Les numéros inférieurs ou égaux à 6 sont 0, 1, 2, 3, 4, 5 et 6 : 7 numéros.

$$
\boxed{P(\text{« inférieur ou égal à 6 »}) = \frac{7}{37}}
$$

**b.** Tout numéro est soit inférieur ou égal à 6, soit supérieur ou égal à 7, et jamais les deux : ce sont des événements contraires.

$$
\begin{aligned}
P(\text{« supérieur ou égal à 7 »}) &= 1 - \frac{7}{37} \\
&= \frac{30}{37}
\end{aligned}
$$

**c.** On compare :

$$
\frac{30}{37} \approx 0{,}811
$$

$$
\frac{3}{4} = 0{,}75
$$

Comme $0{,}811 > 0{,}75$, la probabilité d'obtenir un numéro supérieur ou égal à 7 dépasse $\dfrac{3}{4}$ : **le joueur a raison.**

> [!METHODE]
> « En déduire » invite à utiliser la question précédente : ici, la probabilité de l'événement contraire, $P(\bar{A}) = 1 - P(A)$.

> [!PIEGE]
> Oublier le 0 donne $\dfrac{6}{37}$ puis $\dfrac{31}{37}$ : la conclusion du c reste la même, mais les réponses a et b sont fausses.

## Exercice 2 — Programmes de calcul (20 points)

On exécute d'abord les programmes sur des nombres, puis on les traduit en expressions littérales pour démontrer une propriété valable pour tous les nombres.

### Question 1

> [!INDICATION]
> a. Appliquez les étapes du programme A une par une, en notant chaque résultat intermédiaire.

> [!INDICATION]
> b. Lisez le programme Scratch ligne par ligne : que contiennent les variables Résultat 1 et Résultat 2 ? Quelle opération fait la dernière ligne ?

#### Solution

**a.** Avec 5 :

$$
\begin{aligned}
5^2 &= 25 \\
25 \times 2 &= 50 \\
50 + 2 \times 5 &= 60 \\
60 - 4 &= 56
\end{aligned}
$$

On obtient bien 56.

**b.** Le programme B met nombre choisi $+ 2$ dans Résultat 1, nombre choisi $- 1$ dans Résultat 2, puis dit le produit Résultat 1 $\times$ Résultat 2. Avec $-9$ :

$$
\begin{aligned}
\text{Résultat 1} &= -9 + 2 = -7 \\
\text{Résultat 2} &= -9 - 1 = -10 \\
(-7) \times (-10) &= 70
\end{aligned}
$$

Le programme B affiche « Le résultat est 70 ».

> [!PIEGE]
> Dans Scratch, le bloc « * » est une multiplication. Et le produit de deux nombres négatifs est positif : $(-7) \times (-10) = 70$, pas $-70$.

### Question 2

> [!INDICATION]
> a. Remplacez « Nombre choisi » par $x$ dans les lignes 4, 5 et 6 du programme B.

> [!INDICATION]
> b. Suivez le programme A en écrivant à chaque étape l'expression obtenue.

#### Solution

**a.** Résultat 1 $= x + 2$, Résultat 2 $= x - 1$, le programme affiche leur produit :

$$
\boxed{E_2 = (x + 2) \times (x - 1)}
$$

($E_1$ retire 1 au lieu de multiplier, $E_3$ ne contient pas de parenthèses : pour $x = -9$, ils donnent $-8$ et $-28$, pas 70.)

**b.** Étapes : $x$, puis $x^2$, puis $2x^2$, puis $2x^2 + 2x$, puis $2x^2 + 2x - 4$.

$$
\boxed{A(x) = 2x^2 + 2x - 4}
$$

> [!METHODE]
> Tester une expression candidate sur une valeur déjà calculée (ici $-9$, qui doit donner 70) permet d'éliminer rapidement les mauvaises propositions.

### Question 3

> [!INDICATION]
> Une démonstration « quel que soit le nombre » ne peut pas se faire avec des exemples : il faut travailler avec $x$.

> [!INDICATION]
> Développez $2 \times (x + 2)(x - 1)$ avec la double distributivité et comparez avec la question 2. b.

#### Solution

$$
\begin{aligned}
2 \times (x + 2)(x - 1) &= 2 \times (x^2 - x + 2x - 2) \\
&= 2 \times (x^2 + x - 2) \\
&= 2x^2 + 2x - 4
\end{aligned}
$$

C'est exactement l'expression du programme A. Donc, quel que soit le nombre choisi au départ, le résultat du programme A est le double du résultat du programme B.

> [!METHODE]
> Pour montrer que deux programmes sont liés « pour tout nombre », on écrit les deux expressions en fonction de $x$, on développe et on réduit, puis on compare.

> [!PIEGE]
> Vérifier sur 5 (56 et 28) illustre le résultat mais ne le démontre pas.

## Exercice 3 — Triangle inscrit dans un cercle (22 points)

Configuration de Thalès dans un demi-disque : on démontre d'abord que le triangle est rectangle, puis on calcule une longueur et des aires.

### Question 1

> [!INDICATION]
> Quel lien y a-t-il entre le rayon et le diamètre d'un cercle ?

#### Solution

[AB] est un diamètre du cercle de rayon 4,5 cm :

$$
AB = 2 \times 4{,}5 = 9 \text{ cm}.
$$

### Question 2

> [!INDICATION]
> Vous connaissez les trois longueurs du triangle ABD : quel théorème permet de prouver qu'un triangle est rectangle à partir de ses longueurs ?

> [!INDICATION]
> Calculez séparément le carré du plus grand côté et la somme des carrés des deux autres.

#### Solution

Dans le triangle ABD, le plus grand côté est [AB].

$$
AB^2 = 9^2 = 81
$$

$$
\begin{aligned}
BD^2 + DA^2 &= 5{,}4^2 + 7{,}2^2 \\
&= 29{,}16 + 51{,}84 \\
&= 81
\end{aligned}
$$

Ainsi $AB^2 = BD^2 + DA^2$ : d'après la réciproque du théorème de Pythagore, le triangle ABD est rectangle en D.

> [!METHODE]
> Réciproque de Pythagore : on calcule les deux membres **séparément**, on constate l'égalité, puis on conclut en nommant le sommet de l'angle droit (opposé au plus grand côté).

> [!PIEGE]
> Écrire d'emblée « $AB^2 = BD^2 + DA^2$ » comme une hypothèse revient à supposer ce qu'on veut démontrer.

### Question 3

> [!INDICATION]
> Repérez deux droites parallèles et deux droites sécantes en A : c'est une configuration connue.

> [!INDICATION]
> Écrivez l'égalité des trois rapports, puis gardez celle qui contient AF et deux longueurs connues.

#### Solution

Les points A, E, B sont alignés, les points A, F, D sont alignés, et les droites (EF) et (BD) sont parallèles. D'après le théorème de Thalès :

$$
\frac{AE}{AB} = \frac{AF}{AD} = \frac{EF}{BD}
$$

D'où

$$
\begin{aligned}
AF &= \frac{AE \times AD}{AB} \\
&= \frac{2{,}7 \times 7{,}2}{9} \\
&= 2{,}16
\end{aligned}
$$

$$
\boxed{AF = 2{,}16 \text{ cm}}
$$

> [!PIEGE]
> Les rapports se forment à partir du sommet commun A : on compare AE à AB (et non à EB), AF à AD (et non à FD).

### Question 4

> [!INDICATION]
> a. Dans un triangle rectangle, les deux côtés de l'angle droit sont une base et la hauteur associée.

> [!INDICATION]
> b. Appliquez la formule rappelée avec le rayon, pas le diamètre.

#### Solution

**a.** Le triangle ABD est rectangle en D (question 2) :

$$
\begin{aligned}
\mathcal{A}_{ABD} &= \frac{BD \times DA}{2} \\
&= \frac{5{,}4 \times 7{,}2}{2} \\
&= 19{,}44 \text{ cm}^2
\end{aligned}
$$

**b.**

$$
\begin{aligned}
\mathcal{A}_{\text{disque}} &= \pi \times 4{,}5^2 \\
&= 20{,}25\pi \\
&\approx 63{,}62 \text{ cm}^2
\end{aligned}
$$

> [!PIEGE]
> Prendre $R = 9$ (le diamètre) donne une aire quatre fois trop grande.

### Question 5

> [!INDICATION]
> Quelle fraction de l'aire du disque l'aire du triangle représente-t-elle ? Comment passe-t-on d'une fraction à un pourcentage ?

#### Solution

$$
\begin{aligned}
\frac{\mathcal{A}_{ABD}}{\mathcal{A}_{\text{disque}}} &= \frac{19{,}44}{20{,}25\pi} \\
&\approx 0{,}3056
\end{aligned}
$$

L'aire du triangle ABD représente environ **30,6 %** de l'aire du disque (environ 31 % à l'unité). Avec l'arrondi 63,62 cm², on trouve aussi environ 30,6 %.

> [!METHODE]
> Un pourcentage d'une quantité, c'est la part divisée par le tout, multipliée par 100. Utiliser la valeur exacte ($20{,}25\pi$) plutôt qu'un arrondi évite d'accumuler les erreurs.

## Exercice 4 — QCM (18 points)

Six questions indépendantes : aucune justification n'est demandée, mais il faut faire les calculs au brouillon.

### Question 1

> [!INDICATION]
> L'image de $-4$ s'obtient en remplaçant $x$ par $-4$.

#### Solution

$f(-4) = 3 \times (-4) - 2 = -12 - 2 = -14$. **Réponse A.**

### Question 2

> [!INDICATION]
> $(-5)^3$ est le produit de trois facteurs égaux à $-5$ ; pensez à la règle des signes.

#### Solution

$(-5)^3 = (-5) \times (-5) \times (-5) = 25 \times (-5) = -125$. **Réponse A.**

> [!PIEGE]
> $(-5)^3$ n'est pas $-5 \times 3 = -15$ : la puissance n'est pas une multiplication par l'exposant.

### Question 3

> [!INDICATION]
> Décrivez le déplacement qui envoie C sur A (combien de carreaux, dans quelles directions), puis appliquez-le à J.

#### Solution

Pour aller de C à A, on se déplace d'une case vers la gauche et d'une case vers le bas. En appliquant le même déplacement à J, on arrive en E. **Réponse B.**

> [!METHODE]
> Une translation déplace tous les points de la même façon (même direction, même sens, même longueur) : on lit le déplacement sur un couple de points et on le reproduit.

### Question 4

> [!INDICATION]
> Un antécédent de 3 est une abscisse : cherchez le point de la courbe dont l'ordonnée vaut 3.

#### Solution

La droite $\mathcal{C}_f$ coupe l'axe des ordonnées au point de coordonnées $(0\,;3)$ : $f(0) = 3$. L'antécédent de 3 est 0. **Réponse C.**

> [!PIEGE]
> Image et antécédent ne se lisent pas sur le même axe : l'antécédent est sur l'axe des abscisses, l'image sur l'axe des ordonnées.

### Question 5

> [!INDICATION]
> Avant tout, rangez les sept tailles dans l'ordre croissant.

#### Solution

Valeurs rangées : 1,46 ; 1,6 ; 1,65 ; 1,67 ; 1,7 ; 1,72 ; 1,75. Avec 7 valeurs, la médiane est la 4ᵉ : **1,67 m. Réponse B.**

> [!PIEGE]
> La valeur du milieu de la liste non rangée (1,72) n'est pas la médiane.

### Question 6

> [!INDICATION]
> Dans un triangle rectangle, $\cos \alpha = \dfrac{\text{côté adjacent}}{\text{hypoténuse}}$. Quel côté est adjacent à l'angle en B ?

#### Solution

L'hypoténuse est [BC] $= 5$ et le côté adjacent à $\alpha$ est [AB] $= 4$ :

$$
\cos \alpha = \frac{4}{5} = 0{,}8
$$

**Réponse A.** (0,6 serait $\sin \alpha$, 0,75 serait $\tan \alpha$.)

## Exercice 5 — Club de natation (20 points)

La partie A est une question de diviseurs communs ; la partie B, un calcul de volume suivi d'une proportion et d'un prix.

### Partie A — Question 1

> [!INDICATION]
> Si l'on fait 15 sachets identiques en utilisant tout, que doit vérifier 15 par rapport à 330 et à 132 ?

#### Solution

Il faudrait que 15 divise 330 et 132. Or $330 = 15 \times 22$, mais $132 = 15 \times 8 + 12$ : 15 ne divise pas 132. On ne peut pas répartir les 132 drapeaux équitablement dans 15 sachets : faire 15 sachets est impossible.

### Partie A — Question 2

> [!INDICATION]
> a. Divisez successivement par les nombres premiers 2, 3, 5, 7, 11…

> [!INDICATION]
> b. Le nombre de sachets doit être un diviseur commun : construisez le plus grand avec les facteurs premiers communs aux deux décompositions.

> [!INDICATION]
> c. Divisez chaque quantité par le nombre de sachets.

#### Solution

**a.**

$$
330 = 2 \times 3 \times 5 \times 11
$$

$$
132 = 2^2 \times 3 \times 11
$$

**b.** Les facteurs premiers communs sont 2, 3 et 11, chacun avec l'exposant 1 au plus dans les deux décompositions :

$$
2 \times 3 \times 11 = 66
$$

La présidente pourra réaliser au plus **66 sachets**.

**c.**

$$
330 \div 66 = 5
$$

$$
132 \div 66 = 2
$$

Chaque sachet contiendra **5 autocollants et 2 drapeaux**.

> [!METHODE]
> Partage équitable de deux stocks sans reste : le nombre de parts est un diviseur commun des deux quantités ; le plus grand nombre de parts est leur plus grand diviseur commun, lu sur les décompositions en facteurs premiers.

> [!PIEGE]
> $2^2$ n'apparaît pas dans 330 : on ne garde que $2^1$. Prendre $2^2 \times 3 \times 11 = 132$ donnerait un nombre qui ne divise pas 330.

### Partie B

> [!INDICATION]
> Commencez par le volume du pavé droit (longueur × largeur × hauteur).

> [!INDICATION]
> Prenez ensuite les $\dfrac{9}{10}$ de ce volume, puis utilisez le prix d'un mètre cube.

#### Solution

$$
\begin{aligned}
V &= 25 \times 15 \times 2 \\
&= 750 \text{ m}^3
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{eau}} &= \frac{9}{10} \times 750 \\
&= 675 \text{ m}^3
\end{aligned}
$$

$$
675 \times 4{,}14 = 2\,794{,}5
$$

Le remplissage de la piscine coûte **2 794,50 €**.

> [!PIEGE]
> Oublier le coefficient $\dfrac{9}{10}$ conduit à 3 105 € : la piscine n'est pas remplie entièrement.

## Bilan

**Méthodes à retenir.**

- Probabilités en situation d'équiprobabilité : nombre d'issues favorables sur nombre total d'issues ; événement contraire $P(\bar{A}) = 1 - P(A)$.
- Programme de calcul : traduire en expression de $x$, développer avec la double distributivité, comparer.
- Géométrie : réciproque de Pythagore pour prouver un angle droit, théorème de Thalès pour calculer une longueur, en citant les alignements et le parallélisme.
- Arithmétique : décomposition en facteurs premiers et plus grand diviseur commun pour un partage sans reste.

**Prérequis à revoir.** Règle des signes et puissances de nombres négatifs ; lecture graphique image/antécédent ; médiane d'une série ; trigonométrie (cosinus, sinus, tangente) dans le triangle rectangle ; aire du disque et volume du pavé droit.

**Questions transposables.** Le partage de deux stocks en lots identiques, la comparaison de deux programmes de calcul et la configuration de Thalès avec calcul d'aire sont des exercices très fréquents au brevet.
