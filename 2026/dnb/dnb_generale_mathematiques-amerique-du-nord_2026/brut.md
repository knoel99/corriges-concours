# DNB Générale — Mathématiques — Amérique du Nord 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/338ccf24526cec7d94a8630583a9c8289bff27c6#diff-4c3d32c3ada17d52c877a95acbac468b4b5fee022ab5e7fe5ab6fc407e0ebc08) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2026 — sujet d'Amérique du Nord (code 26GENMATAN1, durée 2 h, coefficient 2, 8 pages). Le sujet comporte deux parties :

- **Partie 1 — Automatismes** (6 points, 20 minutes, calculatrice interdite) : 8 questions sans justification demandée (fraction, pourcentage, nature d'un quadrilatère, équation, lecture de repère, médiane, trigonométrie, diviseur) ;
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée) : quatre exercices — exercice 1 (2,5 points) : réciproque de Pythagore et théorème de Thalès ; exercice 2 (3,5 points) : fonctions $f(x)=(x-1)(x+3)$ et $g(x)=2x+1$, tableur et lecture graphique ; exercice 3 (4 points, deux parties indépendantes) : pourcentages et probabilité sur une base de 50 000 images, puis conversions d'énergie (Wh, kWh, GWh) ; exercice 4 (2 points) : programmation par blocs (carrés et triangles équilatéraux).

## Partie 1 — Automatismes (6 points)

### Q1
#### Solution

$$
\begin{aligned}
A &= \frac{2}{3}+\frac{3}{4}\\
&= \frac{8}{12}+\frac{9}{12}\\
&= \boxed{\frac{17}{12}}.
\end{aligned}
$$

### Q2
#### Solution

Après une réduction de 10 %, le prix est multiplié par $1-\frac{10}{100}$, soit $0{,}90$ :

$$
\begin{aligned}
45 \times 0{,}90 &= \boxed{40{,}50}.
\end{aligned}
$$

**Le prix après réduction est 40,50 €.**

### Q3
#### Solution

Les quatre demi-diagonales portent le même codage. Les diagonales se coupent donc en leur milieu et ont la même longueur. Le quadrilatère est un **rectangle (réponse B)**.

### Q4
#### Solution

$$
\begin{aligned}
5x-15 &= 20\\
5x &= 35\\
x &= \boxed{7}.
\end{aligned}
$$

### Q5
#### Solution

a. L'abscisse de A est $\boxed{-4}$.

b. Les coordonnées de B sont $\boxed{(-2\,;\,-1)}$.

### Q6
#### Solution

La série comporte 9 valeurs. Triées par ordre croissant :

$$1\ ;\ 3\ ;\ 3\ ;\ 8\ ;\ 11\ ;\ 12\ ;\ 12\ ;\ 19\ ;\ 25$$

La médiane est la valeur de rang $\frac{9+1}{2}=5$ :

$$\boxed{\text{médiane} = 11}$$

### Q7
#### Solution

Le triangle ABC est rectangle en A, donc [BC] est l'hypoténuse. Par rapport à l'angle $\widehat{ABC}=60°$, le côté [AB] est le côté **adjacent** :

$$\cos(60°) = \frac{AB}{BC}$$

donc, avec $BC = 5$ cm :

$$AB = 5 \times \cos(60°)$$

**Réponse : « 5 × cos(60) »** (deuxième proposition).

### Q8
#### Solution

$$
\begin{aligned}
387 &= 3 \times 129\\
&= 3 \times 3 \times 43\\
&= 9 \times 43.
\end{aligned}
$$

**3 est un diviseur de 387** (9, 43 et 129 conviennent aussi).

$$\boxed{3 \mid 387}$$

## Partie 2 — Exercice 1 (2,5 points) : triangles et théorème de Thalès

### Q1
#### Solution

On calcule séparément les deux membres :

$$
\begin{aligned}
AE^2 + DE^2 &= 5{,}5^2 + 4{,}8^2\\
&= 30{,}25 + 23{,}04\\
&= 53{,}29
\end{aligned}
$$

$$
\begin{aligned}
AD^2 &= 7{,}3^2\\
&= 53{,}29.
\end{aligned}
$$

On constate que $AD^2 = AE^2 + DE^2$. D'après la **réciproque du théorème de Pythagore**, le triangle AED est rectangle en E (l'angle droit est opposé au côté [AD]).

$$\boxed{\text{Le triangle AED est rectangle en E.}}$$

### Q2
#### Solution

Le triangle AED est rectangle en E, donc son aire vaut la moitié du produit des deux côtés de l'angle droit :

$$
\begin{aligned}
\mathcal{A}_{AED} &= \frac{AE \times DE}{2}\\
&= \frac{5{,}5 \times 4{,}8}{2}\\
&= \boxed{13{,}2\ \text{cm}^2}.
\end{aligned}
$$

### Q3
#### Solution

Les droites (BE) et (CD) se coupent en A : les angles $\widehat{BAC}$ et $\widehat{EAD}$ sont **opposés par le sommet**, donc égaux.

Le triangle ABC est rectangle en B et le triangle AED est rectangle en E (Q1), donc $\widehat{ABC}=\widehat{AED}=90°$. La somme des angles d'un triangle valant 180° :

$$
\begin{aligned}
\widehat{ACB} &= 180° - \widehat{BAC} - 90°\\
&= 180° - \widehat{EAD} - 90°\\
&= \widehat{ADE}.
\end{aligned}
$$

Les angles $\widehat{ACB}$ et $\widehat{ADE}$ sont des **angles alternes-internes** formés par les droites (BC) et (ED) avec la sécante (CD), car les points C, A, D sont alignés. Comme ils sont égaux :

$$\boxed{\text{les droites (BC) et (ED) sont parallèles.}}$$

### Q4
#### Solution

Les points B, A, E sont alignés, de même que C, A, D. La droite (BC) coupe les prolongements de [AE] et [AD] au-delà de A et elle est parallèle à (ED) d'après la Q3. Le **théorème de Thalès** donne

$$\frac{AB}{AE} = \frac{BC}{ED}$$

Donc :

$$
\begin{aligned}
AB &= AE \times \frac{BC}{ED}\\
&= 5{,}5 \times \frac{7{,}2}{4{,}8}\\
&= \frac{39{,}6}{4{,}8}\\
&= \boxed{\frac{33}{4}\ \text{cm}}.
\end{aligned}
$$

**La valeur exacte de AB est $\frac{33}{4}$ cm, soit 8,25 cm.**

### Q5
#### Solution

D'après la Q3, $\widehat{ADE}=\widehat{ACB}$. Or on admet que $\widehat{ACB} \approx 49°$, donc :

$$\boxed{\widehat{ADE} \approx 49°}$$

## Partie 2 — Exercice 2 (3,5 points) : fonctions $f$ et $g$

### Q1
#### Solution

$$
\begin{aligned}
f(-4) &= (-4-1)(-4+3)\\
&= (-5)\times(-1)\\
&= \boxed{5}.
\end{aligned}
$$

### Q2
#### Solution

L'antécédent de 2 par $g$ est le nombre $x$ tel que $g(x)=2$ :

$$
\begin{aligned}
2x+1 &= 2\\
2x &= 1\\
x &= \boxed{\frac{1}{2}}.
\end{aligned}
$$

### Q3a
#### Solution

La ligne 3 donne les images par $g$ des nombres de la ligne 1. Dans la formule à saisir en B3, on remplace $x$ par B1 dans l'expression $2x+1$.

```text
=2*B1+1
```

On étire ensuite la formule vers la droite. La référence relative B1 devient C1, D1, etc.

### Q3b
#### Solution

Dans la colonne D, les cellules D2 et D3 contiennent toutes les deux 5. La valeur lue en D1 est donc une solution de $f(x)=g(x)$.

$$\boxed{x=2}$$

### Q4a
#### Solution

On lit $f(0)=-3$ et $g(0)=1$ dans la colonne B. La courbe $\mathcal{C}_1$ coupe l'axe des ordonnées en $-3$ et la droite $\mathcal{C}_2$ le coupe en $1$.

**La courbe $\mathcal{C}_1$ représente $f$ et la droite $\mathcal{C}_2$ représente $g$.**

### Q4b
#### Solution

On lit sur le graphique les points d'intersection $(-2\,;\,-3)$ et $(2\,;\,5)$. Leurs abscisses donnent les deux solutions de $f(x)=g(x)$.

$$\boxed{x = -2}$$

$$\boxed{x = 2}$$

### Q5
#### Solution

**Lola a raison.** En développant $f$ :

$$
\begin{aligned}
f(x) &= (x-1)(x+3)\\
&= x^2+2x-3.
\end{aligned}
$$

L'équation $f(x)=g(x)$ s'écrit :

$$
\begin{aligned}
x^2+2x-3 &= 2x+1\\
x^2-4 &= 0.
\end{aligned}
$$

C'est exactement l'équation $x^2-4=0$ : les deux équations ont les mêmes solutions ($-2$ et $2$).

$$\boxed{\text{Oui, Lola a raison.}}$$

## Partie 2 — Exercice 3 (4 points) : intelligence artificielle

**Partie A** — base de données de 50 000 images réparties en 4 catégories (tableau de répartition en image dans le sujet).

### Q1
#### Solution

Les quatre effectifs doivent totaliser 50 000 images, donc l'effectif de la catégorie « Autres » s'obtient par complément.

$$
\begin{aligned}
N_{\text{Autres}} &= 50\,000 - (28\,000 + 12\,000 + 8\,000)\\
&= 50\,000 - 48\,000\\
&= \boxed{2\,000\ \text{images}}.
\end{aligned}
$$

### Q2
#### Solution

L'IA reconnaît correctement 90 % des 28 000 images de la catégorie « Objets du quotidien ».

$$
\begin{aligned}
N &= 0{,}90 \times 28\,000\\
&= \boxed{25\,200\ \text{images}}.
\end{aligned}
$$

### Q3
#### Solution

Sur les 8 000 images de véhicules, l'IA en reconnaît correctement 5 600. La proportion de réussites vaut

$$
\begin{aligned}
\frac{5\,600}{8\,000} &= 0{,}70\\
&= \boxed{70\,\%}.
\end{aligned}
$$

### Q4
#### Solution

Les 50 000 images sont équiprobables et 28 000 représentent des objets du quotidien. La probabilité demandée est donc

$$
\begin{aligned}
P &= \frac{28\,000}{50\,000}\\
&= \boxed{0{,}56}.
\end{aligned}
$$

**Partie B** — consommation électrique de l'IA (rappels : $1\ \text{kWh}=10^3\ \text{Wh}$ ; $1\ \text{GWh}=10^9\ \text{Wh}$).

### Q5
#### Solution

**Consommation de l'IA** en 2024 :

$$
\begin{aligned}
82\,000\ \text{GWh} &= 82\,000 \times 10^9\ \text{Wh}\\
&= 8{,}2 \times 10^4 \times 10^9\ \text{Wh}\\
&= \boxed{8{,}2 \times 10^{13}\ \text{Wh}}.
\end{aligned}
$$

**Consommation d'un collège** :

$$
\begin{aligned}
200\,000\ \text{kWh} &= 2 \times 10^5 \times 10^3\ \text{Wh}\\
&= \boxed{2 \times 10^{8}\ \text{Wh}}.
\end{aligned}
$$

### Q6
#### Solution

Nombre de collèges alimentables pendant un an avec l'énergie de l'IA :

$$
\begin{aligned}
N_{\text{collèges}} &= \frac{8{,}2 \times 10^{13}}{2 \times 10^{8}}\\
&= 4{,}1 \times 10^{5}\\
&= \boxed{410\,000\ \text{collèges}}.
\end{aligned}
$$

### Q7
#### Solution

Consommation annuelle des 7 100 collèges français :

$$
\begin{aligned}
E_{\text{collèges}} &= 7\,100 \times 2 \times 10^{8}\ \text{Wh}\\
&= 1{,}42 \times 10^{12}\ \text{Wh}.
\end{aligned}
$$

Pour obtenir la durée en années, on divise l'énergie consommée par l'IA en un an par la consommation annuelle de ces collèges.

$$
\begin{aligned}
n &= \frac{8{,}2 \times 10^{13}}{1{,}42 \times 10^{12}}\\
&\approx 57{,}7.
\end{aligned}
$$

$$\boxed{n \approx 58\ \text{ans}}$$

## Partie 2 — Exercice 4 (2 points) : programmation par blocs

### Q1
#### Solution

Le bloc 1 place le lutin à l'origine. Les instructions suivantes modifient son orientation, effacent les tracés et mettent le stylo en position d'écriture. Le lutin reste donc en $\boxed{(0\,;\,0)}$.

### Q2
#### Solution

- Le carré a quatre côtés et le lutin tourne d'un quart de tour à chaque sommet. On obtient $\boxed{A=4}$ et $\boxed{B=90}$.
- Le triangle équilatéral a trois côtés et le lutin tourne de $180^\circ-60^\circ=120^\circ$ à chaque sommet. On obtient $\boxed{C=3}$ et $\boxed{D=120}$.

### Q3
#### Solution

- **Figure A — programme 3**. Il trace quatre triangles équilatéraux.
- **Figure B — programme 1**. Il trace un triangle équilatéral entouré de trois carrés.
- **Figure C — programme 2**. Il trace un carré entouré de quatre triangles équilatéraux.

## Bilan

- **Partie 1 (automatismes)** : calcul fractionnaire ($\frac{2}{3}+\frac{3}{4}=\frac{17}{12}$), pourcentage de réduction (multiplicateur 0,90 → 40,50 €), rectangle (réponse B), équation du premier degré ($x=7$), abscisse de A égale à $-4$ et point $B(-2\,;\,-1)$, médiane d'une série de 9 valeurs (valeur triée de rang 5 → 11), trigonométrie dans le triangle rectangle ($5\times\cos(60°)$), diviseur ($387 = 9\times 43$, diviseurs 3, 9, 43, 129).
- **Exercice 1** : réciproque de Pythagore ($5{,}5^2+4{,}8^2=7{,}3^2$ → AED rectangle en E), aire du triangle rectangle ($\frac{5{,}5\times4{,}8}{2}=13{,}2\ \text{cm}^2$), parallélisme par angles alternes-internes égaux, théorème de Thalès ($AB = \frac{AE \times BC}{ED}$), d'où $AB = \frac{33}{4}$ cm, soit 8,25 cm ; angle $\widehat{ADE}=\widehat{ACB}\approx 49°$.
- **Exercice 2**. On obtient $f(-4)=5$ et l'antécédent de 2 par $g$ est $\frac{1}{2}$. La formule `=2*B1+1` complète la ligne 3. Le tableau donne la solution $x=2$.

  Les courbes se coupent aux abscisses $-2$ et $2$. Lola a raison car $f(x)=g(x)$ est équivalente à $x^2-4=0$.
- **Exercice 3** : partie A — 2 000 images « Autres », 25 200 images d'objets du quotidien reconnues, 70 % de réussite pour les véhicules, probabilité de 0,56 pour un objet du quotidien. Partie B — écriture scientifique ($8{,}2\times10^{13}$ Wh ; $2\times10^8$ Wh), proportionnalité (410 000 collèges ; environ 58 ans pour 7 100 collèges).
- **Exercice 4** : exécution du lutin placé à l'origine (orientation 90 = droite, avancer, tourner), propriétés du carré (rotations de 90°) et du triangle équilatéral (rotations de 120°).
