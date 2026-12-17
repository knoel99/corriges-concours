# DNB Générale — Mathématiques (décembre) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb256e2040ac2f4a73f348cff49e33c9ad65c4db#diff-eaa235412de9625d4ecd8b12c4d19d3c84cbf17af925cde3782a2d7b1ae09d75) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet de décembre 2024 (code 24GENMATAS1, durée 2 h 00, 100 points, 6 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre qui lui convient :

- **Exercice 1 — QCM (20 points)** : cinq questions à choix multiples, une seule réponse exacte par question, aucune justification demandée : probabilité dans une urne, vue de droite d'un solide, théorème de Thalès, engrenages, homothétie ;
- **Exercice 2 — Fonctions f et g (24 points)** : images et antécédents (calcul direct et lecture de tableur), formule de tableur, égalité des images de deux fonctions, factorisation et équation produit nul ;
- **Exercice 3 — Les félins (22 points)** : comparaison de probabilités, conversion de vitesse et calcul de durée, pourcentage d'évolution, lecture de coordonnées géographiques sur une carte ;
- **Exercice 4 — Terrain en pente (20 points)** : théorème de Pythagore, trigonométrie dans le triangle rectangle, comparaison d'un angle à un seuil, volume d'un prisme droit ;
- **Exercice 5 — Blocs de programmation (14 points)** : paramétrage d'un bloc « Losange », exécution d'un bloc « Motif A », écriture du script d'un bloc « Motif B ».

## Exercice 1 — QCM (20 points)

Pour chacune des cinq questions, trois réponses sont proposées et une seule convient.

### Q1
#### Solution
L'urne contient 3 jetons verts et 2 jetons blancs, soit 5 jetons au total. Le tirage se fait au hasard, donc chaque jeton a la même probabilité d'être tiré.

$$P(\text{obtenir un jeton blanc}) = \frac{\text{nombre de jetons blancs}}{\text{nombre total de jetons}}$$

$$P(\text{obtenir un jeton blanc}) = \frac{2}{5}$$

$$\boxed{\frac{2}{5}}$$

**Réponse C.**

### Q2
#### Solution
Dans le sens de la flèche, les cubes alignés dans la direction du regard se superposent sur la vue. On obtient trois carrés à gauche et deux à droite. Le carré inférieur de droite descend d'un niveau sous la colonne de gauche.

**Réponse B.**

### Q3
#### Solution
Les points B, H et A sont alignés, les points B, D et C sont alignés, et (DH) // (AC) : on se place dans le triangle BAC, avec D sur [BC], H sur [BA] et la droite (DH) parallèle à (AC).

D'après le théorème de Thalès :

$$\frac{BD}{BC} = \frac{DH}{AC}$$

Donc :

$$DH = AC \times \frac{BD}{BC} = 16 \times \frac{2}{10}$$

$$DH = \frac{32}{10} = 3{,}2\ \text{cm}$$

$$\boxed{DH = 3{,}2\ \text{cm}}$$

**Réponse A.**

### Q4
#### Solution
Lorsque deux roues dentées sont en prise, le nombre de dents qui défile au point de contact est le même pour les deux roues : le produit (nombre de dents) × (nombre de tours) est conservé.

La petite roue (9 dents) effectue 4 tours complets, donc 9 × 4 = 36 dents défilent. Si la grande roue (12 dents) effectue n tours complets :

$$12 \times n = 9 \times 4$$

$$12n = 36$$

$$n = \frac{36}{12} = 3$$

$$\boxed{n = 3\ \text{tours complets}}$$

**Réponse A.**

### Q5
#### Solution
L'homothétie de centre A qui transforme le carré ADCB en le carré AGFE conserve le centre A (A est envoyé sur A) et envoie chaque sommet sur le sommet correspondant du carré image : D sur G, C sur F et B sur E.

Le triangle EGF a pour sommets E, G et F, images respectives de B, D et C : c'est donc l'image du triangle BDC par cette homothétie.

$$\boxed{\text{triangle } BDC}$$

**Réponse C.**

## Exercice 2 — Fonctions f et g (24 points)

On considère deux fonctions $f$ et $g$ définies par $f(x) = x^2 - x - 6$ et $g(x) = -2x$.

### Q1a
#### Solution
L'image de 5 par $f$ est $f(5)$ :

$$f(5) = 5^2 - 5 - 6 = 25 - 5 - 6$$

$$f(5) = 14$$

$$\boxed{f(5) = 14}$$

L'image de 5 par la fonction $f$ est bien 14.

### Q1b
#### Solution
L'antécédent de 4 par $g$ est le nombre $x$ tel que $g(x) = 4$ :

$$-2x = 4$$

$$x = \frac{4}{-2} = -2$$

$$\boxed{x = -2}$$

Vérification : $g(-2) = -2 \times (-2) = 4$. L'antécédent de 4 par $g$ est $-2$.

### Q1c
#### Solution
D'après la ligne $f(x)$ du tableau, $f(-4) = 14$ ; d'après la question 1a, $f(5) = 14$.

$$\boxed{-4 \text{ et } 5 \text{ sont deux antécédents de } 14 \text{ par } f}$$

### Q1d
#### Solution
La cellule B2 contient l'image par $f$ de la valeur $x$ située dans la cellule B1, juste au-dessus. Pour que la formule puisse être étirée vers la droite jusqu'à H2 en s'adaptant à chaque colonne, on utilise des références relatives :

```
=B1^2-B1-6
```

### Q1e
#### Solution
On cherche un nombre $x$ tel que $f(x) = g(x)$. Dans la colonne C du tableau, on lit $f(-3) = g(-3) = 6$.

**Oui**, le nombre $-3$ convient. La colonne H fournit un autre exemple, car $f(2) = g(2) = -4$.

### Q2a
#### Solution
Développons le produit (double distributivité) :

$$
\begin{aligned}
(x+2)(x-3) &= x^2 - 3x + 2x - 6 \\
&= x^2 - x - 6 \\
&= f(x)
\end{aligned}
$$

Pour tout nombre $x$, $f(x) = (x+2)(x-3)$.

### Q2b
#### Solution
D'après la question 2a, résoudre $f(x) = 0$ revient à résoudre $(x+2)(x-3) = 0$.

Un produit est nul si et seulement si au moins un de ses facteurs est nul. On a donc $x+2 = 0$ ou $x-3 = 0$.

$$\boxed{S = \{-2\,;\,3\}}$$

Vérification : $f(-2) = 4 + 2 - 6 = 0$ (visible dans le tableau) et $f(3) = 9 - 3 - 6 = 0$.

## Exercice 3 — Les félins (22 points)

### Q1
#### Solution
Convertissons les quatre probabilités dans la même écriture (décimale) :

- lion : $25\% = \dfrac{25}{100} = 0{,}25$ ;
- guépard : $\dfrac{1}{2} = 0{,}5$ ;
- tigre : $0{,}1$ ;
- chat à pieds noirs : $\dfrac{6}{10} = 0{,}6$.

$$0{,}6 > 0{,}5 > 0{,}25 > 0{,}1$$

$$\boxed{\text{La plus grande probabilité est } \frac{6}{10} = 0{,}6}$$

Parmi les quatre félins étudiés, c'est bien le **chat à pieds noirs** qui a la probabilité la plus élevée d'attraper sa proie quand il la poursuit.

### Q2
#### Solution
Convertissons d'abord la vitesse en m/s (1 km/h = 1000 m / 3600 s = 1/3,6 m/s) :

$$v = 115 \times \frac{1000}{3600} = \frac{115}{3{,}6} \approx 31{,}94\ \text{m/s}$$

Durée pour parcourir 100 m à cette vitesse :

$$t = \frac{d}{v} = \frac{100}{\frac{115}{3{,}6}}$$

$$t = \frac{100 \times 3{,}6}{115} = \frac{360}{115} \approx 3{,}1304\ \text{s}$$

$$\boxed{t \approx 3{,}13\ \text{s}}$$

Au centième de seconde près, le guépard parcourt 100 m en environ **3,13 s**.

### Q3
#### Solution
Le nombre de guépards est passé de 1 200 en 1999 à 170 en 2016. Le taux d'évolution de ce nombre est :

$$
\begin{aligned}
\frac{170 - 1200}{1200} &= \frac{-1030}{1200} \\
&\approx -0{,}8583
\end{aligned}
$$

Cela correspond à une baisse d'environ 85,83 %, soit 86 % en arrondissant à l'unité.

$$\boxed{\text{Oui, le nombre de guépards a baissé d'environ } 86\ \% \text{ entre 1999 et 2016}}$$

### Q4
#### Solution
La croix du parc se trouve juste au nord du parallèle 20° S. Entre les méridiens 0° et 30° E, il y a deux intervalles de 15°. La croix est légèrement à l'est du méridien 15° E.

On lit donc environ **19° de latitude sud et 16° de longitude est**.

## Exercice 4 — Terrain en pente (20 points)

Le triangle ABC est rectangle en C, avec AC = 2,6 m et AB = 17 m.

### Q1
#### Solution
D'après le théorème de Pythagore dans le triangle ABC rectangle en C (l'hypoténuse est [AB]) :

$$AB^2 = AC^2 + CB^2$$

$$CB^2 = AB^2 - AC^2 = 17^2 - 2{,}6^2$$

$$CB^2 = 289 - 6{,}76 = 282{,}24$$

$$CB = \sqrt{282{,}24}$$

Or $16{,}8^2 = 282{,}24$, donc :

$$\boxed{CB = 16{,}8\ \text{m}}$$

### Q2
#### Solution
Dans le triangle ABC rectangle en C, par rapport à l'angle $\widehat{ABC}$, le côté opposé est [AC] et l'hypoténuse est [AB], donc :

$$\sin\left(\widehat{ABC}\right) = \frac{AC}{AB} = \frac{2{,}6}{17} \approx 0{,}1529$$

$$\widehat{ABC} = \arcsin\left(\frac{2{,}6}{17}\right) \approx 8{,}8^\circ$$

Or $8{,}8^\circ > 8{,}5^\circ$ :

$$\boxed{\widehat{ABC} \approx 8{,}8^\circ > 8{,}5^\circ \text{ : oui, cela entraînera un surcoût}}$$

### Q3
#### Solution
Le volume du prisme droit CBAFED vaut : aire de la base triangulaire ACB × hauteur [CF].

Aire du triangle ACB rectangle en C :

$$A = \frac{AC \times CB}{2} = \frac{2{,}6 \times 16{,}8}{2}$$

$$A = 21{,}84\ \text{m}^2$$

On lit $AD = 30\ \text{m}$ sur la figure. Comme $CF = AD$, le prisme a pour hauteur $30\ \text{m}$.

$$
\begin{aligned}
V &= A \times CF \\
  &= 21{,}84 \times 30
\end{aligned}
$$

$$\boxed{V = 655{,}2\ \text{m}^3}$$

## Exercice 5 — Blocs de programmation (14 points)

Dans cet exercice, aucune justification n'est attendue pour les réponses aux questions 1 et 2.

### Q1
#### Solution
Les quatre côtés du losange ont la même longueur. Le premier mesure 20 pas, donc **$a = 20$**.

Pour tracer le troisième côté, le lutin doit avoir fait un demi-tour depuis le départ. Il a déjà tourné de $60^\circ$ vers la droite. Il lui reste à tourner de $180^\circ - 60^\circ = 120^\circ$ dans le même sens, donc **$b = 120$**.

### Q2
#### Solution
À la fin de chaque appel de « Losange », le lutin retrouve la position et la direction qu'il avait au début de cet appel. Le bloc « Motif A » le fait alors tourner de $60^\circ$ vers la droite. Les trois losanges ont donc un sommet commun et occupent trois secteurs voisins de $60^\circ$, sous la ligne horizontale.

On obtient la **figure 3**.

### Q3
#### Solution
Un script possible est le suivant.

```text
définir Motif B
s'orienter à 90 degrés
répéter 2 fois
    Losange
    avancer de 40 pas
fin de la boucle
Losange
```

Le lutin part vers la droite. Chaque appel de « Losange » le ramène à son point de départ avec la même orientation et le stylo relevé. Sur le dessin, deux sommets de départ consécutifs sont espacés de deux longueurs de côté, soit $2 \times 20 = 40$ pas. Les deux déplacements séparent donc les trois losanges sans tracer de trait entre eux.

## Bilan

- **Exercice 1 (QCM)** : probabilité = effectif favorable / effectif total (Q1 : 2/5) ; vue de droite (Q2, réponse B) ; théorème de Thalès dans la configuration de deux sécantes issues de B avec (DH) // (AC) (Q3 : DH = 3,2 cm) ; dans un engrenage, dents × tours est conservé (Q4 : 3 tours) ; une homothétie de centre A envoie chaque sommet sur le sommet correspondant (Q5 : triangle BDC).
- **Exercice 2** : l'image de x est f(x) ; l'antécédent de y se cherche en résolvant f(x) = y (Q1b : −2) ; lecture de tableur avec références relatives (Q1d : `=B1^2-B1-6`) ; on lit f(x) = g(x) dans les colonnes C et H (Q1e, −3 et 2) ; factorisation $x^2 - x - 6 = (x+2)(x-3)$, racines −2 et 3 (Q2b).
- **Exercice 3** : comparer des probabilités en les ramenant à la même écriture (Q1 : 6/10 = 0,6 est la plus grande) ; convertir km/h en m/s (diviser par 3,6) puis durée = distance / vitesse (Q2 : 3,13 s) ; taux d'évolution = (arrivée − départ) / départ (Q3 : −85,83 % ≈ −86 %, donc oui) ; coordonnées géographiques lues sur le graticule : latitude sud, longitude est (Q4 : environ 19° S et 16° E).
- **Exercice 4** : Pythagore dans le triangle rectangle (Q1 : CB = √(17² − 2,6²) = 16,8 m) ; sinus = côté opposé / hypoténuse (Q2 : sin(ABC) = 2,6/17, angle ≈ 8,8° > 8,5° → surcoût) ; volume d'un prisme droit = aire de la base × hauteur (Q3 : aire = 21,84 m², CF = AD = 30 m, V = 655,2 m³).
- **Exercice 5** : exécution pas à pas d'un bloc de programmation, paramétrage d'un bloc par les grandeurs de la figure visée, écriture d'un script comme séquence d'instructions reproduisant la figure.
