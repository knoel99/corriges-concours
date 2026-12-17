# DNB Générale — Mathématiques — Centres étrangers 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/be2933b9bebef4402edf3ed06baa892ae829053b#diff-1ecf816f971da431b46f538e423928e097f9855e47dcb33a5fe103fc0403dca9) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centres étrangers (code 24GENMATG11, durée 2 h 00, 100 points, 8 pages, annexe page 8 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de cinq questions : écriture scientifique, vitesse moyenne, probabilité sur une roue à secteurs, statistiques (médiane, moyenne, étendue), fraction d'un paiement échelonné ;
- **Exercice 2 (20 points)** — deux circuits d'entraînement : durée d'un tour, décompositions en produit de facteurs premiers, multiples communs et PPCM ;
- **Exercice 3 (20 points)** — un programme de calcul (partie A, script à compléter en annexe) et la fonction $g(x) = x^2 - x - 2$ (partie B : factorisation, équation produit nul, antécédents, représentation graphique) ;
- **Exercice 4 (16 points)** — géométrie dans le plan : réciproque de Pythagore, trigonométrie, théorème de Thalès, homothétie ;
- **Exercice 5 (24 points)** — un cône (chapeau de sorcier) : théorème de Pythagore, circonférence de la base, proportionnalité arc/angle pour le patron, volume du cône, réduction au milieu de la hauteur.

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont proposées, une seule est exacte ; aucune justification n'est demandée.

### Q1
#### Solution

$$
0{,}193 \times 10^{-100} = 1{,}93 \times 10^{-1} \times 10^{-100}
$$

$$\boxed{0{,}193 \times 10^{-100} = 1{,}93 \times 10^{-101}}$$

**Réponse : $1{,}93 \times 10^{-101}$** (deuxième proposition).

### Q2
#### Solution

$5$ h $42$ min $= 5 + \frac{42}{60}$ h $= 5{,}7$ h. La vitesse moyenne est :

$$
\begin{aligned}
v &= \frac{d}{t}\\
&= \frac{480}{5{,}7}\\
&\approx 84{,}21\ \text{km/h}
\end{aligned}
$$

arrondie au dixième :

$$\boxed{v \approx 84{,}2\ \text{km/h}}$$

**Réponse : 84,2.**

### Q3
#### Solution

La roue compte 15 secteurs équiprobables, dont 8 portent déjà le nombre 2. En écrivant 2 dans le secteur effacé, on obtient 9 secteurs favorables. La probabilité cherchée vaut alors

$$
\frac{9}{15} = \frac{3}{5}.
$$

**Oui, en écrivant le nombre 2** (deuxième proposition).

### Q4
#### Solution

Liste triée par ordre croissant : $1\ ;\ 3\ ;\ 5\ ;\ 10\ ;\ 10\ ;\ 11\ ;\ 17$ (7 valeurs).

$$
\begin{aligned}
\text{moyenne} &= \frac{5+1+3+10+17+11+10}{7}\\
&= \frac{57}{7}\\
&\approx 8{,}14
\end{aligned}
$$

La médiane est la 4e valeur : $10$. L'étendue est $17 - 1 = 16$.

Le nombre 5 n'est ni la médiane (10), ni la moyenne ($\frac{57}{7}$), ni l'étendue (16) :

$$\boxed{\text{Le nombre 5 ne représente rien de particulier.}}$$

**Réponse : « Rien de particulier ».**

### Q5
#### Solution

Léa paie $\frac{1}{5}$ du prix à la réservation. Le reste vaut :

$$
1 - \frac{1}{5} = \frac{4}{5}
$$

Ce reste est payé en trois paiements d'un même montant, donc chacun vaut :

$$
\frac{1}{3} \times \frac{4}{5} = \boxed{\frac{4}{15}}
$$

**Réponse : $\frac{4}{15}$ du prix du vélo.**

## Exercice 2 (20 points) — deux circuits d'entraînement

Un circuit commence à l'exercice 1 et se termine en revenant à l'exercice 1 : chaque exercice est suivi d'un repos, y compris le dernier.

### Q1
#### Solution

Circuit 1 (5 exercices de 40 s, suivis chacun de 16 s de repos) :

$$
\begin{aligned}
5 \times 40 + 5 \times 16 &= 200 + 80\\
&= 280
\end{aligned}
$$

$$\boxed{\text{Le circuit 1 s'effectue en } 280 \text{ secondes.}}$$

Circuit 2 (10 exercices de 30 s, suivis chacun de 5 s de repos) :

$$
\begin{aligned}
10 \times 30 + 10 \times 5 &= 300 + 50\\
&= 350
\end{aligned}
$$

$$\boxed{\text{Le circuit 2 s'effectue en } 350 \text{ secondes.}}$$

### Q2
#### Solution

$$
\begin{aligned}
280 &= 2 \times 140\\
&= 2^2 \times 70\\
&= 2^3 \times 35\\
&= 2^3 \times 5 \times 7
\end{aligned}
$$

$$
\boxed{280 = 2^3 \times 5 \times 7}
$$

$$
\begin{aligned}
350 &= 2 \times 175\\
&= 2 \times 5 \times 35\\
&= 2 \times 5^2 \times 7
\end{aligned}
$$

$$
\boxed{350 = 2 \times 5^2 \times 7}
$$

### Q3a
#### Solution

Un tour du circuit 1 dure 280 s : aux instants multiples de 280 s, Camille est au départ du circuit 1. Or :

$$
2800 = 10 \times 280
$$

donc après 2 800 s, Camille a terminé 10 tours et se trouve **au départ du circuit 1**.

De même, un tour du circuit 2 dure 350 s et :

$$
2800 = 8 \times 350
$$

donc après 2 800 s, Dominique a terminé 8 tours et se trouve **au départ du circuit 2**.

### Q3b
#### Solution

Le premier retour simultané de Camille et Dominique au départ correspond au plus petit multiple commun strictement positif (PPCM) de 280 et de 350. D'après la Q2, la décomposition de tout multiple positif de 280 contient déjà les facteurs $2^3$, $5$ et $7$. Pour obtenir aussi un multiple de 350, il faut et il suffit d'avoir au moins deux facteurs $5$ au total. On obtient donc

$$
\begin{aligned}
\text{PPCM}(280, 350) &= 2^3 \times 5^2 \times 7\\
&= 1400
\end{aligned}
$$

$$
1400 \text{ s} = 23 \text{ min } 20 \text{ s}
$$

$$\boxed{\text{Il faut } 1\,400 \text{ secondes, soit } 23 \text{ min } 20 \text{ s.}}$$

## Exercice 3 (20 points) — programme de calcul et fonction $g$

**Partie A — Le programme de calcul.** On soustrait 2 au nombre de départ dans la branche de gauche et on ajoute 1 à ce même nombre dans la branche de droite. On multiplie ensuite les deux résultats.

### Q1
#### Solution

En choisissant 5 comme nombre de départ :

$$
\begin{aligned}
5 - 2 &= 3\\
5 + 1 &= 6\\
3 \times 6 &= 18
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } 18.}$$

### Q2
#### Solution

En choisissant $-\frac{3}{2}$ comme nombre de départ :

$$
\begin{aligned}
-\frac{3}{2} - 2 &= -\frac{7}{2}\\
-\frac{3}{2} + 1 &= -\frac{1}{2}\\
\left(-\frac{7}{2}\right) \times \left(-\frac{1}{2}\right) &= \frac{7}{4}
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } \frac{7}{4}.}$$

### Q3
#### Solution

Les lignes 3 à 5 du script Scratch se complètent ainsi.

- Ligne 3 — mettre `a` à `réponse - 2`.
- Ligne 4 — mettre `b` à `réponse + 1`.
- Ligne 5 — dire `a * b` pendant 2 secondes.

**Partie B — La fonction $g$.** Soit $g$ la fonction définie par $g(x) = x^2 - x - 2$.

### Q1
#### Solution

En développant par double distributivité :

$$
\begin{aligned}
(x-2)(x+1) &= x^2 + x - 2x - 2\\
&= x^2 - x - 2
\end{aligned}
$$

$$\boxed{(x-2)(x+1) = x^2 - x - 2}$$

### Q2a
#### Solution

Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul, donc $x - 2 = 0$ ou $x + 1 = 0$ :

$$\boxed{x = 2 \text{ ou } x = -1}$$

### Q2b
#### Solution

Les antécédents de 0 par $g$ sont les solutions de $g(x) = 0$, c'est-à-dire d'après la Q2a :

$$\boxed{\text{Les antécédents de 0 par } g \text{ sont } -1 \text{ et } 2.}$$

### Q3
#### Solution

Le **graphique 3** est le seul dont la courbe coupe l'axe des abscisses en $-1$ et en $2$, les deux antécédents de 0 trouvés à la Q2b.

### Q4
#### Solution

Pour un nombre de départ $x$, le programme multiplie $x-2$ par $x+1$. D'après la Q1, ce produit est égal à $g(x)$. Il est nul exactement pour les deux solutions trouvées à la Q2a.

$$\boxed{x = -1 \text{ ou } x = 2}$$

**Il faut choisir $-1$ ou $2$ comme nombre de départ.**

## Exercice 4 (16 points) — géométrie

Données : E, A et F sont alignés ; E, B et D sont alignés ; (FD) ∥ (AB) ; AE = 4,4 cm ; EB = 3,3 cm ; AB = 5,5 cm ; BD = 6,6 cm.

### Q1
#### Solution

$$
\begin{aligned}
AE^2 + EB^2 &= 4{,}4^2 + 3{,}3^2\\
&= 19{,}36 + 10{,}89\\
&= 30{,}25
\end{aligned}
$$

et

$$
\begin{aligned}
AB^2 &= 5{,}5^2\\
&= 30{,}25
\end{aligned}
$$

On a donc $AE^2 + EB^2 = AB^2$ : d'après la **réciproque du théorème de Pythagore**, le triangle ABE est rectangle en E.

### Q2
#### Solution

Le triangle ABE est rectangle en E (Q1), donc :

$$
\begin{aligned}
\cos\left(\widehat{ABE}\right) &= \frac{\text{côté adjacent}}{\text{hypoténuse}}\\
&= \frac{EB}{AB}\\
&= \frac{3{,}3}{5{,}5}\\
&= 0{,}6
\end{aligned}
$$

$$
\widehat{ABE} = \arccos(0{,}6) \approx 53{,}13^\circ
$$

$$\boxed{\widehat{ABE} \approx 53^\circ}$$

### Q3
#### Solution

D'après la figure, $A \in [EF]$ et $B \in [ED]$. Comme $(AB) \parallel (FD)$, le **théorème de Thalès** appliqué aux triangles EAB et EFD donne

$$
\frac{FD}{AB} = \frac{ED}{EB}
$$

Or $ED = EB + BD = 3{,}3 + 6{,}6 = 9{,}9$ cm, donc :

$$
\begin{aligned}
\frac{ED}{EB} &= \frac{9{,}9}{3{,}3}\\
&= 3
\end{aligned}
$$

$$
\begin{aligned}
FD &= 3 \times AB\\
&= 3 \times 5{,}5\\
&= \boxed{16{,}5\ \text{cm}}
\end{aligned}
$$

### Q4
#### Solution

L'homothétie de centre E transforme le triangle EAB en le triangle EFD : son rapport est

$$
\begin{aligned}
k &= \frac{ED}{EB}\\
&= \frac{9{,}9}{3{,}3}\\
&= 3
\end{aligned}
$$

Les points B et D étant situés du même côté de E, le rapport est positif :

$$\boxed{k = 3}$$

## Exercice 5 (24 points) — le chapeau de sorcier

**Partie A — Dimensions du chapeau.** Cône de rayon OM = 9 cm et de hauteur OS = 30 cm.

### Q1
#### Solution

Le triangle SOM est rectangle en O (la hauteur OS est perpendiculaire à la base), donc d'après le théorème de Pythagore :

$$
\begin{aligned}
MS^2 &= OM^2 + OS^2\\
&= 9^2 + 30^2\\
&= 81 + 900\\
&= 981
\end{aligned}
$$

$$
MS = \sqrt{981} \approx 31{,}32
$$

$$\boxed{MS \approx 31{,}3\ \text{cm}}$$

### Q2
#### Solution

La base du chapeau est un disque de rayon 9 cm : sa circonférence est

$$
\begin{aligned}
C &= 2\pi R\\
&= 2 \times \pi \times 9\\
&= 18\pi\\
&\approx 56{,}55\ \text{cm}
\end{aligned}
$$

Comme $56{,}55 > 56$, la circonférence de la base du chapeau convient au tour de tête de Léo :

$$\boxed{\text{Oui, les dimensions choisies sont adaptées au tour de tête de } 56 \text{ cm.}}$$

### Q3a
#### Solution

Avec le rayon $SM$ arrondi à $31{,}3$ cm comme sur le patron, on obtient pour la longueur $L$ du cercle de centre S

$$
\begin{aligned}
L &= 2 \times \pi \times 31{,}3\\
&\approx 196{,}66\ \text{cm}
\end{aligned}
$$

$$\boxed{L \approx 196{,}7\ \text{cm}}$$

L'arrondi demandé dépend du rayon indiqué sur le patron. Avec le rayon exact $\sqrt{981}$ cm, on obtiendrait $2\pi\sqrt{981} \approx 196{,}8$ cm au dixième.

### Q3b
#### Solution

Le cercle complet (angle au centre de 360°) a pour longueur d'arc le périmètre calculé en Q3a : on place **196,7** dans la colonne « 360 » du tableau de l'annexe :

$$
\begin{array}{l|c|c}
\text{Mesure de l'angle } \widehat{M'SM}\ \text{(en degrés)} & 360 & \ldots\\
\hline
\text{Longueur de l'arc } M'M\ \text{(en cm)} & \boxed{196{,}7} & 56{,}5
\end{array}
$$

### Q3c
#### Solution

La longueur d'un arc est proportionnelle à l'angle au centre : d'après le tableau de proportionnalité,

$$
\begin{aligned}
\widehat{M'SM} &\approx 360^\circ \times \frac{56{,}5}{196{,}7}\\
&\approx 103{,}4^\circ
\end{aligned}
$$

$$\boxed{\widehat{M'SM} \approx 103^\circ}$$

**Partie B — Volume du chapeau.** On rappelle que la hauteur du chapeau mesure 30 cm.

### Q1
#### Solution

$$
\begin{aligned}
V &= \frac{1}{3} \times \pi \times R^2 \times h\\
&= \frac{1}{3} \times \pi \times 9^2 \times 30\\
&= 810\pi\\
&\approx 2544{,}69
\end{aligned}
$$

$$\boxed{V \approx 2545\ \text{cm}^3}$$

### Q2
#### Solution

Les bonbons atteignent le milieu de la hauteur : le cône occupé a une hauteur de 15 cm, soit la moitié de celle du chapeau. La surface des bonbons étant parallèle à la base du chapeau, le petit cône est une **réduction** du cône initial. Le rapport de réduction vaut

$$
\begin{aligned}
k &= \frac{15}{30}\\
&= \frac{1}{2}
\end{aligned}
$$

Sur les volumes, le rapport vaut $k^3$ :

$$
\begin{aligned}
\frac{V_{\text{bonbons}}}{V_{\text{total}}} &= \left(\frac{1}{2}\right)^3\\
&= \frac{1}{8}\\
&= 0{,}125\\
&= 12{,}5\%
\end{aligned}
$$

Comme $12{,}5\% < 15\%$ :

$$\boxed{\text{L'estimation de Léo est correcte : les bonbons occupent } 12{,}5\% \text{ du volume total, soit moins de } 15\%.}$$

## Bilan

- **Exercice 1 (QCM)** : écriture scientifique $a \times 10^n$ (ici $1 \le a < 10$) avec $0{,}193 \times 10^{-100} = 1{,}93 \times 10^{-101}$.
  La vitesse moyenne vaut $v = d/t$ après conversion en heures décimales (5 h 42 min = 5,7 h) : $480/5{,}7 \approx 84{,}2$ km/h.
  Sur la roue, écrire 2 donne une probabilité de $9/15 = 3/5$.
  Médiane (10), moyenne ($\frac{57}{7}$), étendue (16) de la liste — le nombre 5 ne représente « rien de particulier » ; fraction d'un reste : $\frac{1}{3} \times \frac{4}{5} = \frac{4}{15}$.
- **Exercice 2** : durée d'un tour = exercices + repos (280 s et 350 s) ; décompositions $280 = 2^3 \times 5 \times 7$ et $350 = 2 \times 5^2 \times 7$ ; $2800 = 10 \times 280 = 8 \times 350$ (les deux sont au départ) ; premier rendez-vous au départ = PPCM$(280, 350) = 1400$ s $= 23$ min $20$ s.
- **Exercice 3** : le programme de calcul correspond à $g(x) = x^2 - x - 2$ ; $g(5) = 18$ ; $g\left(-\frac{3}{2}\right) = \frac{7}{4}$.
  Le script multiplie les deux résultats $x-2$ et $x+1$. Les antécédents de 0 sont $-1$ et $2$ (graphique 3).
- **Exercice 4** : réciproque de Pythagore ($4{,}4^2 + 3{,}3^2 = 5{,}5^2$) → triangle rectangle en E ; $\cos\left(\widehat{ABE}\right) = \frac{3{,}3}{5{,}5} = 0{,}6$ → $\widehat{ABE} \approx 53^\circ$ ; Thalès : $\frac{FD}{AB} = \frac{ED}{EB} = 3$ → $FD = 16{,}5$ cm ; homothétie de centre E, rapport $k = 3$.
- **Exercice 5** : Pythagore dans le cône : $MS = \sqrt{981} \approx 31{,}3$ cm ; circonférence de la base $18\pi \approx 56{,}5$ cm $> 56$ cm (chapeau adapté).
  Avec le rayon arrondi du patron, $2\pi \times 31{,}3 \approx 196{,}7$ cm ; angle du patron : $360 \times \frac{56{,}5}{196{,}7} \approx 103^\circ$.
  Le volume du cône vaut $\frac{1}{3}\pi R^2 h = 810\pi \approx 2545$ cm³ ; bonbons au milieu de la hauteur : volume multiplié par $\left(\frac{1}{2}\right)^3 = \frac{1}{8} = 12{,}5\% < 15\%$ (estimation de Léo correcte).
