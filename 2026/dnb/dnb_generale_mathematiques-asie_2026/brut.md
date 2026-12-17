# DNB Générale — Mathématiques — Asie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bd7cca1a78060e74acacb1231670e8f6f228d4ce#diff-71511ce69ecca363de06f0efa1a5d10ef10813528705acbf33afd0ccb7369d97) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2026, centre Asie (code 26GENMATAA1) : durée 2 h 00, coefficient 2, sujet de 9 pages. L’épreuve comporte deux parties :

- **Partie 1 — Automatismes** (6 points, 20 minutes, calculatrice interdite) : neuf questions (Q1 à Q9), sans justification demandée, dont des QCM — écriture scientifique, identité remarquable, volume d’un pavé droit, divisibilité par 9, vitesse moyenne, probabilité, pourcentage, mesure d’angle et lecture d’un diagramme en barres ;
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée, rédaction évaluée sur 2 points) : quatre exercices — comparaison de deux offres tarifaires et fonctions affines (exercice 1), théorèmes de Pythagore et de Thalès puis volumes d’un cône et d’un tronc de cône (exercice 2), programmes de calcul, calcul littéral et équation produit nul (exercice 3), angles d’un carré et d’un triangle équilatéral et construction par blocs (exercice 4).

Au total, **26 questions** sont traitées ci-dessous (Q1 à Q26), dans l’ordre du sujet.

## Partie 1 — Automatismes (6 points, 20 minutes, calculatrice interdite)

### Q1
#### Solution
L’écriture scientifique d’un nombre strictement positif est de la forme $a \times 10^{n}$ avec $1 \leq a < 10$ et $n$ entier relatif. On déplace ici la virgule de 45 310 de 4 rangs vers la gauche.

$$\boxed{45\,310 = 4{,}531 \times 10^{4}}$$

**Réponse B** : $4{,}531 \times 10^{4}$.

### Q2
#### Solution
On reconnaît l’identité remarquable $(a-b)(a+b) = a^{2} - b^{2}$ avec $a = 4x$ et $b = 3$ :

$$(4x-3)(4x+3) = (4x)^{2} - 3^{2}$$

$$(4x-3)(4x+3) = 16x^{2} - 9$$

**Réponse C** : $\boxed{16x^{2} - 9}$.

### Q3
#### Solution
Le volume d’un pavé droit est $V = L \times l \times h$ (longueur × largeur × hauteur) :

$$V = 4{,}5 \times 4 \times 10$$

$$V = 180\ \text{cm}^{3}$$

**Réponse A** : $\boxed{180\ \text{cm}^{3}}$.

### Q4
#### Solution
Un nombre est divisible par 9 si et seulement si la somme de ses chiffres est divisible par 9. Pour $N = 2025$ :

$$2 + 0 + 2 + 5 = 9$$

Donc $N = 2025$ est divisible par 9 ($2025 = 9 \times 225$). Pour $P = 2026$ :

$$2 + 0 + 2 + 6 = 10$$

Donc $P = 2026$ n’est pas divisible par 9.

**Réponse B** : N est divisible par 9 mais P ne l’est pas.

### Q5
#### Solution
La vitesse moyenne est $v = \dfrac{d}{t}$. La durée est $t = 45$ min $= \dfrac{45}{60}$ h $= 0{,}75$ h, et la distance est $d = 9$ km :

$$v = \frac{9}{0{,}75}$$

$$v = 12\ \text{km/h}$$

**La vitesse moyenne est $\boxed{12\ \text{km/h}}$.**

### Q6
#### Solution
Les 10 secteurs de la roue ont des tailles égales, donc ils sont équiprobables. Deux secteurs portent un casque audio.

$$P = \frac{2}{10}$$

**La probabilité de gagner un casque audio est $\boxed{\dfrac{1}{5}}$, soit $20\,\%$.**

### Q7
#### Solution
Une baisse de 10 % revient à multiplier le prix par le coefficient multiplicateur $1 - \dfrac{10}{100} = 0{,}90$ :

$$\text{Nouveau prix} = 60 \times 0{,}90$$

$$\text{Nouveau prix} = 54\ \text{euros}$$

**Le nouveau prix est $\boxed{54\ \text{euros}}$.**

### Q8
#### Solution
Le triangle ABC est rectangle en C et $\widehat{ABC} = 40^\circ$. La somme des angles d’un triangle vaut $180^\circ$.

$$\widehat{BAC} = 180^\circ - 90^\circ - 40^\circ$$

$$\boxed{\widehat{BAC} = 50^\circ}$$

### Q9
#### Solution
a. Le nombre d’élèves ayant participé au contrôle est la **somme des effectifs** de toutes les barres du diagramme.

$$3 + 4 + 4 + 5 + 5 + 3 + 2 + 1 = 27$$

**27 élèves** ont participé au contrôle.

b. Dans la série ordonnée, la médiane est la note de rang $\dfrac{27+1}{2} = 14$. Il y a 11 notes strictement inférieures à 11. Les cinq notes égales à 11 occupent donc les rangs 12 à 16.

**La note médiane est $\boxed{11}$.**

## Partie 2 — Raisonnement et résolution de problèmes (14 points, 1 h 40, calculatrice autorisée)

**Exercice 1 (2,5 points)** · Questions 1 et 2 (Q10 et Q11)

Lola achète un smartphone : offre A (175 € à l’achat puis 16 € par mois) ou offre B (rien à l’achat puis 23 € par mois), engagement de 24 mois minimum dans les deux cas.

### Q10
#### Solution
Au bout de 24 mois, le prix payé vaut, pour l’offre A, le prix d’achat plus 24 mensualités :

$$\text{Prix A} = 175 + 16 \times 24$$

$$\text{Prix A} = 175 + 384$$

$$\text{Prix A} = 559\ \text{euros}$$

Pour l’offre B :

$$\text{Prix B} = 23 \times 24$$

$$\text{Prix B} = 552\ \text{euros}$$

Comme $552 < 559$, **l’offre B est la plus intéressante au bout de 24 mois** (552 € contre 559 €).

### Q11
#### Solution
a. La fonction $f(x) = 175 + 16x$ contient le terme constant 175 : elle correspond à l’**offre A**. La fonction $g(x) = 23x$ n’a pas de terme constant : elle correspond à l’**offre B**.

b. On paie le même prix lorsque $f(x) = g(x)$ :

$$175 + 16x = 23x$$

$$175 = 23x - 16x$$

$$175 = 7x$$

$$x = 25$$

**On paie le même prix avec les deux offres au bout de $\boxed{25\ \text{mois}}$.**

c. **Non, la durée minimale d’engagement est dépassée** dans les deux offres puisque $25 > 24$.

**Exercice 2 (3 points)** · Questions 1 à 4 (Q12 à Q15)

O, A et B sont alignés ; O, D et C sont alignés ; OD = 8,2 cm, AD = 1,8 cm, BC = 4,5 cm. D’après la figure, les segments [AD] et [BC] sont perpendiculaires à la droite (AB).

### Q12
#### Solution
D’après la figure, le triangle OAD est rectangle en A. D’après le théorème de Pythagore, dans un triangle rectangle, le carré de l’hypoténuse égale la somme des carrés des deux autres côtés. Ici, [OD] est l’hypoténuse :

$$OA^{2} + AD^{2} = OD^{2}$$

$$OA^{2} = OD^{2} - AD^{2}$$

$$OA^{2} = 8{,}2^{2} - 1{,}8^{2}$$

$$OA^{2} = 67{,}24 - 3{,}24$$

$$OA^{2} = 64$$

$$OA = 8\ \text{cm}$$

**On a bien $\boxed{OA = 8\ \text{cm}}$.**

### Q13
#### Solution
D’après la figure, la droite (AD) est perpendiculaire à (AB), et la droite (BC) est perpendiculaire à (AB). Deux droites perpendiculaires à une même droite sont parallèles : **les droites (AD) et (BC) sont parallèles**.

### Q14
#### Solution
Les points O, A, B sont alignés, les points O, D, C sont alignés, et les droites (AD) et (BC) sont parallèles (Q13). D’après le théorème de Thalès :

$$\frac{OA}{OB} = \frac{AD}{BC}$$

$$\frac{8}{OB} = \frac{1{,}8}{4{,}5}$$

$$OB = 8 \times \frac{4{,}5}{1{,}8}$$

$$OB = 8 \times 2{,}5$$

$$OB = 20\ \text{cm}$$

**$\boxed{OB = 20\ \text{cm}}$**

### Q15
#### Solution
a. Le grand cône a pour hauteur $H = OB = 20$ cm et pour rayon de base $R = BC = 4{,}5$ cm. Son volume est $V = \dfrac{\pi \times R^{2} \times H}{3}$ :

$$\mathcal{V}_{\text{grand cône}} = \frac{\pi \times 4{,}5^{2} \times 20}{3}$$

$$\mathcal{V}_{\text{grand cône}} = \frac{\pi \times 20{,}25 \times 20}{3}$$

$$\mathcal{V}_{\text{grand cône}} = \frac{405\pi}{3}$$

$$\mathcal{V}_{\text{grand cône}} = 135\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{grand cône}} \approx 424\ \text{cm}^{3}$$

**Volume du grand cône, arrondi à l’unité : $\boxed{424\ \text{cm}^{3}}$.**

b. Le gobelet (grisé sur le schéma) est le tronc de cône obtenu en retirant au grand cône le petit cône de sommet O, de hauteur $OA = 8$ cm et de rayon de base $AD = 1{,}8$ cm :

$$\mathcal{V}_{\text{petit cône}} = \frac{\pi \times 1{,}8^{2} \times 8}{3}$$

$$\mathcal{V}_{\text{petit cône}} = \frac{\pi \times 3{,}24 \times 8}{3}$$

$$\mathcal{V}_{\text{petit cône}} = 8{,}64\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{gobelet}} = \mathcal{V}_{\text{grand cône}} - \mathcal{V}_{\text{petit cône}}$$

$$\mathcal{V}_{\text{gobelet}} = 135\pi - 8{,}64\pi$$

$$\mathcal{V}_{\text{gobelet}} = 126{,}36\pi\ \text{cm}^{3}$$

$$\mathcal{V}_{\text{gobelet}} \approx 397\ \text{cm}^{3}$$

**Volume du gobelet, arrondi à l’unité : $\boxed{397\ \text{cm}^{3}}$.**

**Exercice 3 (4 points)** · Questions 1 à 8 (Q16 à Q23)

Programmes de calcul A et B, tableur et équations.

### Q16
#### Solution
Programme A appliqué à 5 : on calcule le carré de 5 et on multiplie par 3 ; en parallèle on multiplie 5 par 7 ; on additionne les deux résultats ; on soustrait 6.

$$5^{2} = 25$$

$$3 \times 25 = 75$$

$$7 \times 5 = 35$$

$$75 + 35 - 6 = 104$$

**Le programme A donne $\boxed{104}$ pour le nombre 5.**

### Q17
#### Solution
La cellule A2 contient le nombre de départ. Le programme A calcule $3 \times (\text{carré de } A2) + 7 \times A2 - 6$. La formule saisie dans B2, puis étirée vers le bas, est donc :

`=3*A2*A2+7*A2-6`

Le produit `A2*A2` donne le carré du nombre de départ. Le produit `A2*2` en donne le double.

### Q18
#### Solution
La cellule `B3` affiche 0 et la cellule `A3` contient $-3$. **Le programme A donne donc 0 pour $\boxed{x = -3}$.**

### Q19
#### Solution
Si $x$ est le nombre de départ, le programme A calcule son carré, multiplié par 3, auquel on ajoute 7 fois le nombre, puis on soustrait 6 :

$$\boxed{A(x) = 3x^{2} + 7x - 6}$$

### Q20
#### Solution
Programme B appliqué à 5 : la branche de gauche calcule $3 \times 5 - 2$ ; la branche de droite calcule $5 + 3$ ; on multiplie les deux résultats :

$$(3 \times 5 - 2)(5 + 3) = 13 \times 8$$

$$13 \times 8 = 104$$

**Le programme B donne $\boxed{104}$ pour le nombre 5.**

### Q21
#### Solution
Si $x$ est le nombre de départ, le programme B multiplie $(3x - 2)$ par $(x + 3)$ :

$$\boxed{B(x) = (3x - 2)(x + 3)}$$

### Q22
#### Solution
Développons $B(x)$ avec la double distributivité :

$$(3x-2)(x+3) = 3x^{2} + 9x - 2x - 6$$

$$(3x-2)(x+3) = 3x^{2} + 7x - 6$$

Or $A(x) = 3x^{2} + 7x - 6$ (Q19). **Mathis a raison** : pour tout nombre $x$, $A(x) = B(x)$.

### Q23
#### Solution
L’équation $(3x-2)(x+3) = 0$ est une équation produit nul : un produit de facteurs est nul si et seulement si au moins l’un de ses facteurs est nul.

$$3x - 2 = 0$$

$$x = \frac{2}{3}$$

ou

$$x + 3 = 0$$

$$x = -3$$

Comme $A(x) = B(x) = (3x-2)(x+3)$ (Q19 et Q22), **les programmes A et B donnent 0 exactement pour $x = \dfrac{2}{3}$ et $x = -3$**.

**Exercice 4 (2,5 points)** · Questions 1 à 3 (Q24 à Q26)

ABCD est un carré, ABF est un triangle équilatéral, AF = 4 cm, les points F, A et E sont alignés. Échelle du programme : 10 pas représentent 1 cm dans la réalité.

### Q24
#### Solution
ABCD est un carré, donc l’angle $\widehat{DAB}$ est droit :

$$\widehat{DAB} = 90^\circ$$

ABF est un triangle équilatéral, donc :

$$\widehat{BAF} = 60^\circ$$

D’après la figure, A est entre F et E. Les demi-droites $[AE)$ et $[AF)$ sont donc opposées et l’angle $\widehat{EAF}$ est plat.

$$\widehat{EAF} = 180^\circ$$

Les angles $\widehat{EAD}$, $\widehat{DAB}$ et $\widehat{BAF}$ se succèdent dans cet ordre et forment ensemble cet angle plat.

$$\widehat{EAD} = 180^\circ - (\widehat{DAB} + \widehat{BAF})$$

$$\widehat{EAD} = 180^\circ - (90^\circ + 60^\circ)$$

$$\widehat{EAD} = 180^\circ - 150^\circ$$

$$\widehat{EAD} = 30^\circ$$

**$\boxed{\widehat{EAD} = 30^\circ}$**

### Q25
#### Solution
L’échelle est 10 pas pour 1 cm : un côté de 4 cm mesure :

$$4 \times 10 = 40\ \text{pas}$$

Le bloc « triangle » trace un triangle équilatéral en avançant de $J$ pas et en tournant de $K$ degrés à chaque sommet (3 fois). Il faut $J = 40$ pas et tourner de l’angle extérieur $180^\circ - 60^\circ = 120^\circ$, soit $K = 120^\circ$.

Le bloc « carré » trace un carré en avançant de $M$ pas et en tournant de $N$ degrés à chaque sommet (4 fois). Il faut $M = 40$ pas et $N = 90^\circ$.

$$
J = 40\ \text{pas}
$$

$$
K = 120^\circ
$$

$$
M = 40\ \text{pas}
$$

$$
N = 90^\circ
$$

**J = 40 ; K = 120° ; M = 40 ; N = 90°.**

### Q26
#### Solution
Après chaque bloc de dessin, le lutin retrouve son point de départ et son orientation initiale. En avançant de 50 pas, il repasse sur le premier côté de 40 pas puis le prolonge de 10 pas.

À chaque répétition, les deux rotations de $30^\circ$ vers la gauche changent la direction du lutin de $60^\circ$. Il effectue donc un tour complet en six répétitions. Les triangles et les carrés alternent sur le contour et sont reliés par les segments de 10 pas.

**Le programme trace la figure 3.**

## Bilan

- **Partie 1 (automatismes)** : écriture scientifique d’un nombre strictement positif $a \times 10^{n}$ avec $1 \leq a < 10$ ; identité $(a-b)(a+b) = a^{2} - b^{2}$ ; volume du pavé droit $V = L \times l \times h$ ; critère de divisibilité par 9 (somme des chiffres) ; vitesse moyenne $v = d/t$ après conversion de la durée en heures ; probabilité = effectif favorable / effectif total quand les cas sont équiprobables ; coefficient multiplicateur d’une baisse de 10 % : $0{,}90$.
- **Partie 2** : comparaison de tarifs = fonctions affines, égalité des prix lorsque $f(x) = g(x)$ (Q10–Q11) ; Pythagore dans le triangle rectangle puis Thalès dans la configuration de deux droites sécantes (Q12–Q14) ; volume du cône $V = \dfrac{\pi R^{2} H}{3}$ et tronc de cône = différence de deux cônes (Q15) ; programme de calcul = expression littérale, lecture du tableur, équation produit nul (Q16–Q23) ; angles du carré et du triangle équilatéral, angle plat formé par deux demi-droites opposées (Q24) ; construction par blocs : convertir les longueurs avec l’échelle et tourner des angles extérieurs (Q25–Q26).
