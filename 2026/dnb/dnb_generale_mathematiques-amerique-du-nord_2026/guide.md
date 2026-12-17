# DNB Générale — Mathématiques — Amérique du Nord 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/338ccf24526cec7d94a8630583a9c8289bff27c6#diff-df6f1f6adbcf6b4a1447e69277ef5bbe4e5332729432fdd63fc00a8c3882b846) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2026 — sujet d'Amérique du Nord (code 26GENMATAN1, durée 2 h, coefficient 2, 8 pages). Le sujet comporte deux parties de nature très différente :

- **Partie 1 — Automatismes** (6 points, 20 minutes, **calculatrice interdite**) : 8 questions sans justification demandée — calcul fractionnaire, pourcentage de réduction, QCM sur la nature d'un quadrilatère, équation du premier degré, lecture de repère, médiane d'une série, trigonométrie dans le triangle rectangle, diviseur d'un entier ;
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée) : quatre exercices indépendants — exercice 1 (2,5 points) : réciproque de Pythagore, aires, parallélisme et théorème de Thalès ; exercice 2 (3,5 points) : fonctions $f(x)=(x-1)(x+3)$ et $g(x)=2x+1$, tableur, lecture graphique et équation ; exercice 3 (4 points, deux parties indépendantes) : pourcentages et probabilité sur une base de 50 000 images, puis écriture scientifique et conversions d'énergie (Wh, kWh, GWh) ; exercice 4 (2 points) : programmation par blocs de type Scratch (carrés et triangles équilatéraux).

**Notions du programme mobilisées** : calcul fractionnaire et pourcentages ; équations du premier degré ; médiane ; cosinus dans le triangle rectangle ; divisibilité ; réciproque de Pythagore ; théorème de Thalès et angles alternes-internes ; image et antécédent, lecture graphique et fonctions affines, références de cellules dans un tableur ; pourcentage, probabilité sur un effectif, proportionnalité ; écriture scientifique et conversions d'unités d'énergie ; lecture de blocs de programmation.

**Difficulté et gestion du temps** : 20 minutes pour 8 questions en partie 1 (moins de 3 minutes par question, aucune justification : on enchaîne) ; environ 25 minutes par exercice en partie 2, la rédaction comptant pour 2 points. **Questions abordables à ne pas laisser passer** : Q1, Q2, Q4, Q6, Q7, Q8 de la partie 1, les questions 1 et 2 de l'exercice 1, les questions 1, 2, 3 et 5 de l'exercice 2, les questions 5, 6 et 7 de l'exercice 3.

## Partie 1 — Automatismes (6 points)

Partie « mécanismes » : aucune justification demandée, calculatrice interdite, une seule réponse exacte par QCM. Il faut enchaîner vite et juste.

**Rappel de cours**

Pour réduire un prix de $t\,\%$, on multiplie par le coefficient multiplicateur $1-\frac{t}{100}$. Une équation $ax+b=c$ avec $a\ne 0$ se résout en isolant $x$.

La médiane d'une série de $n$ valeurs ($n$ impair) est, après tri croissant, la valeur de rang $\frac{n+1}{2}$.

Dans un triangle rectangle, pour un angle aigu, $\cos(\text{angle}) = \frac{\text{côté adjacent à l'angle}}{\text{hypoténuse}}$.

Les diviseurs d'un entier s'obtiennent à partir de sa décomposition en produit de facteurs premiers.

### Q1
> [!INDICATION]
> Réduire les deux fractions au même dénominateur avant d'additionner.

> [!INDICATION]
> Le dénominateur commun de 3 et 4 est 12 : convertir chaque fraction, puis additionner les numérateurs.

#### Solution

$$
\begin{aligned}
A &= \frac{2}{3}+\frac{3}{4}\\
&= \frac{8}{12}+\frac{9}{12}\\
&= \boxed{\frac{17}{12}}.
\end{aligned}
$$

> [!METHODE]
> Addition de fractions : même dénominateur d'abord ($\frac{a}{b}+\frac{c}{d}=\frac{ad+bc}{bd}$), puis on simplifie si possible. Ici $\frac{17}{12}$ est irréductible.

### Q2
> [!INDICATION]
> Une réduction de 10 % signifie que le client paie 90 % du prix initial.

#### Solution

On multiplie le prix initial par $1-\frac{10}{100}$, soit $0{,}90$.

$$
\begin{aligned}
45 \times 0{,}90 &= \boxed{40{,}50}.
\end{aligned}
$$

**Le prix après réduction est 40,50 €.**

> [!PIEGE]
> Ne pas confondre « réduire de 10 % » et « payer 10 % du prix » : on multiplie par 0,90, pas par 0,10. (Variante correcte : calculer la remise $45\times0{,}10=4{,}50$ €, puis soustraire : $45-4{,}50=40{,}50$ € — le résultat est le même.)

### Q3
> [!INDICATION]
> Sur une figure tracée à main levée, seules les propriétés codées comptent. Examiner les deux diagonales. Se coupent-elles en leur milieu ? Sont-elles perpendiculaires ? Ont-elles même longueur ?

> [!INDICATION]
> Comparer les marques sur les quatre demi-diagonales. Qu'indiquent-elles sur le milieu et la longueur de chaque diagonale ?

#### Solution

Les quatre demi-diagonales portent les mêmes doubles traits. Les diagonales se coupent donc en leur milieu, ce qui prouve que le quadrilatère est un parallélogramme. Comme elles ont aussi la même longueur, c'est un **rectangle (réponse B)**.

Aucun angle droit n'est codé entre les diagonales. On ne peut donc pas affirmer que ce rectangle est un carré.

> [!METHODE]
> Pour la nature d'un quadrilatère, on attaque toujours par les diagonales (milieu, perpendicularité, longueurs égales) ou par les côtés, jamais par l'allure du dessin à main levée.

### Q4
> [!INDICATION]
> Isoler $x$ : ajouter 15 aux deux membres, puis diviser par 5.

#### Solution

$$
\begin{aligned}
5x-15 &= 20\\
5x &= 35\\
x &= \boxed{7}.
\end{aligned}
$$

> [!METHODE]
> Équation du premier degré : on « isole » l'inconnue en appliquant la même opération aux deux membres (inverse de chaque opération : +15 puis ÷5).

### Q5
> [!INDICATION]
> L'abscisse se lit sur l'axe horizontal : projeter le point verticalement sur l'axe (Ox).

> [!INDICATION]
> Les coordonnées d'un point s'écrivent (abscisse ; ordonnée) : deux lectures, une sur chaque axe.

#### Solution

a. La verticale passant par A coupe l'axe des abscisses à la graduation $\boxed{-4}$.

b. B se trouve deux unités à gauche de l'origine et une unité en dessous. Ses coordonnées sont donc $\boxed{(-2\,;\,-1)}$.

> [!PIEGE]
> Ne pas inverser abscisse et ordonnée : l'abscisse est toujours la coordonnée « horizontale » (lue en premier), l'ordonnée la coordonnée « verticale ».

### Q6
> [!INDICATION]
> Trier d'abord la série par ordre croissant, puis repérer la valeur centrale.

#### Solution

La série comporte 9 valeurs. Triées par ordre croissant :

$$1\ ;\ 3\ ;\ 3\ ;\ 8\ ;\ 11\ ;\ 12\ ;\ 12\ ;\ 19\ ;\ 25$$

La médiane est la valeur de rang $\frac{9+1}{2}=5$ :

$$\boxed{\text{médiane} = 11}$$

> [!PIEGE]
> Ici, l'effectif est impair. Pour déterminer la médiane, il suffit de trier les valeurs et de prendre celle du milieu. Calculer la moyenne des neuf nombres répondrait à une autre question.

### Q7
> [!INDICATION]
> Le triangle est rectangle en A : [BC] est l'hypoténuse. Repérer, par rapport à l'angle en B, le côté adjacent ([AB]) et l'hypoténuse ([BC]).

> [!INDICATION]
> Le cosinus d'un angle aigu vaut adjacent sur hypoténuse : écrire cos(60°) = AB/BC et en déduire AB.

#### Solution

Dans le triangle ABC rectangle en A, par rapport à l'angle $\widehat{ABC}=60°$ :

$$\cos(60°) = \frac{AB}{BC}$$

donc, avec $BC = 5$ cm :

$$AB = 5 \times \cos(60°)$$

**Réponse : « 5 × cos(60) »** (deuxième proposition).

> [!METHODE]
> Dans un triangle rectangle : cosinus = adjacent/hypoténuse, sinus = opposé/hypoténuse, tangente = opposé/adjacent (SOH-CAH-TOA). Ici l'angle est en B et l'on cherche le côté adjacent [AB].

### Q8
> [!INDICATION]
> Décomposer 387 en produit de facteurs premiers, puis en déduire un diviseur autre que 1 et 387.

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

> [!METHODE]
> Diviseurs d'un entier : décomposer en facteurs premiers ($387 = 3^2 \times 43$), les diviseurs sont tous les produits de ces facteurs : 1, 3, 9, 43, 129, 387. Un seul diviseur autre que 1 et lui-même était demandé.

## Partie 2 — Exercice 1 (2,5 points) : triangles et théorème de Thalès

Exercice de géométrie classique en chaîne : on établit d'abord que AED est rectangle (Q1), on en déduit son aire (Q2), puis le parallélisme de (BC) et (ED) (Q3), qui sert au théorème de Thalès (Q4) et à l'angle (Q5). **Rappel de cours** : réciproque de Pythagore — si $AD^2 = AE^2 + DE^2$, alors le triangle AED est rectangle en E ; aire d'un triangle rectangle = moitié du produit des côtés de l'angle droit ; deux droites sont parallèles si des angles alternes-internes formés avec une sécante sont égaux ; théorème de Thalès — si B ∈ (AE), C ∈ (AD) et (BC) ∥ (ED), alors $\frac{AB}{AE}=\frac{BC}{ED}$ (et de même $\frac{AC}{AD}=\frac{BC}{ED}$).

### Q1
> [!INDICATION]
> Calculer séparément $AE^2+DE^2$ et $AD^2$ et comparer.

> [!INDICATION]
> Si l'égalité $AD^2 = AE^2+DE^2$ est vérifiée, conclure par la réciproque du théorème de Pythagore (préciser en quel sommet est l'angle droit).

#### Solution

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

> [!METHODE]
> Pour « montrer qu'un triangle est rectangle », la réciproque de Pythagore est l'outil : vérifier que le carré du plus grand côté égale la somme des carrés des deux autres.

### Q2
> [!INDICATION]
> Le triangle AED est rectangle en E (Q1) : son aire vaut la moitié du produit des côtés de l'angle droit, AE et DE.

#### Solution

$$
\begin{aligned}
\mathcal{A}_{AED} &= \frac{AE \times DE}{2}\\
&= \frac{5{,}5 \times 4{,}8}{2}\\
&= \boxed{13{,}2\ \text{cm}^2}.
\end{aligned}
$$

### Q3
> [!INDICATION]
> Les droites (BE) et (CD) se coupent en A : quels angles sont opposés par le sommet ? Quels angles valent 90° ?

> [!INDICATION]
> En déduire l'égalité de deux angles alternes-internes formés par (BC) et (ED) avec la sécante (CD).

#### Solution

Les angles $\widehat{BAC}$ et $\widehat{EAD}$ sont **opposés par le sommet**, donc égaux. De plus $\widehat{ABC}=\widehat{AED}=90°$ (ABC rectangle en B, AED rectangle en E d'après la Q1). La somme des angles d'un triangle valant 180° :

$$
\begin{aligned}
\widehat{ACB} &= 180° - \widehat{BAC} - 90°\\
&= 180° - \widehat{EAD} - 90°\\
&= \widehat{ADE}.
\end{aligned}
$$

Les angles $\widehat{ACB}$ et $\widehat{ADE}$ sont des **angles alternes-internes** formés par les droites (BC) et (ED) avec la sécante (CD) (les points C, A, D sont alignés). Comme ils sont égaux :

$$\boxed{\text{les droites (BC) et (ED) sont parallèles.}}$$

> [!METHODE]
> Deux angles égaux « en papillon » (sommet commun) + un second couple d'angles égaux → le troisième couple est égal aussi (somme 180°) → les droites portées par les côtés correspondants sont parallèles (critère des alternes-internes).

### Q4
> [!INDICATION]
> On a B ∈ (AE), C ∈ (AD) et (BC) ∥ (ED) : appliquer le théorème de Thalès dans le triangle AED.

> [!INDICATION]
> Isoler AB dans $\frac{AB}{AE}=\frac{BC}{ED}$ et donner sa valeur exacte.

#### Solution

D'après le **théorème de Thalès** appliqué au triangle AED, avec B sur (AE), C sur (AD) et (BC) ∥ (ED) :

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

> [!PIEGE]
> Dans les deux rapports, on divise une longueur du triangle ABC par la longueur correspondante du triangle AED. Ici, $AB>AE$ et $BC>ED$.
>
> Les écritures $\frac{33}{4}$ cm et $8{,}25$ cm sont toutes deux exactes.

### Q5
> [!INDICATION]
> Réutiliser l'égalité d'angles établie en Q3.

#### Solution

D'après la Q3, $\widehat{ADE}=\widehat{ACB}$. Or on admet que $\widehat{ACB} \approx 49°$, donc :

$$\boxed{\widehat{ADE} \approx 49°}$$

## Partie 2 — Exercice 2 (3,5 points) : fonctions $f$ et $g$

Exercice sur deux fonctions simples, $f(x)=(x-1)(x+3)$ (forme factorisée) et $g(x)=2x+1$ (affine).

**Rappel de cours**

L'image de $x$ par $f$ s'obtient en remplaçant $x$ dans l'expression. L'antécédent de $y$ par $g$ est la solution de $g(x)=y$.

Dans un tableur, une référence relative se décale quand on étire une formule vers la droite. Par exemple, B1 devient C1, puis D1.

Une fonction affine a pour représentation graphique une droite. Les solutions de $f(x)=g(x)$ sont les abscisses des points d'intersection des deux courbes.

### Q1
> [!INDICATION]
> Remplacer $x$ par $-4$ dans la forme factorisée de $f$ et calculer le produit de deux nombres négatifs.

#### Solution

$$
\begin{aligned}
f(-4) &= (-4-1)(-4+3)\\
&= (-5)\times(-1)\\
&= \boxed{5}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> L'antécédent de 2 par $g$ est la solution de l'équation $g(x)=2$.

#### Solution

$$
\begin{aligned}
2x+1 &= 2\\
2x &= 1\\
x &= \boxed{\frac{1}{2}}.
\end{aligned}
$$

> [!METHODE]
> Antécédent de $y$ par une fonction = solution de « image = y ». Ne pas confondre avec l'image de $y$ (question inverse).

### Q3a
> [!INDICATION]
> Repérer la fonction indiquée en A3 et la cellule de la colonne B qui contient la valeur de $x$.

#### Solution

La ligne 3 donne les images par $g$ des nombres de la ligne 1. Dans la formule à saisir en B3, on remplace $x$ par B1 dans l'expression $2x+1$.

```text
=2*B1+1
```

On étire ensuite la formule vers la droite. La référence relative B1 devient C1, D1, etc.

> [!METHODE]
> Pour que la formule utilise la valeur de $x$ de chaque colonne, laisser la lettre de colonne libre. Ainsi, `B1` devient `C1` lors de la recopie de B3 vers C3.

### Q3b
> [!INDICATION]
> Chercher une colonne où les lignes 2 et 3 donnent la même image, puis lire la valeur de $x$ sur la ligne 1.

#### Solution

Dans la colonne D, les cellules D2 et D3 contiennent toutes les deux 5. La valeur lue en D1 est donc une solution de $f(x)=g(x)$.

$$\boxed{x=2}$$

### Q4a
> [!INDICATION]
> Lire dans le tableau les images de 0, puis repérer où chaque courbe coupe l'axe des ordonnées.

#### Solution

On lit $f(0)=-3$ et $g(0)=1$ dans la colonne B. La courbe $\mathcal{C}_1$ coupe l'axe des ordonnées en $-3$ et la droite $\mathcal{C}_2$ le coupe en $1$.

**La courbe $\mathcal{C}_1$ représente $f$ et la droite $\mathcal{C}_2$ représente $g$.**

### Q4b
> [!INDICATION]
> Les solutions de $f(x)=g(x)$ sont les abscisses des points d'intersection des deux courbes. Repérer ces deux points, puis les projeter sur l'axe horizontal.

#### Solution

On lit sur le graphique les points d'intersection $(-2\,;\,-3)$ et $(2\,;\,5)$. Leurs abscisses donnent les deux solutions de $f(x)=g(x)$.

$$\boxed{x = -2}$$

$$\boxed{x = 2}$$

> [!METHODE]
> À une intersection, les deux fonctions donnent la même image. L'ordonnée indique cette image commune et l'abscisse donne la valeur cherchée de $x$.

### Q5
> [!INDICATION]
> Développer $f(x)$, puis écrire l'équation $f(x)=g(x)$ et la réduire.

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

> [!METHODE]
> Pour montrer que les équations ont les mêmes solutions, transformer l'une en l'autre par des opérations réversibles. Ici, on soustrait $2x+1$ aux deux membres. On peut revenir à l'équation précédente en ajoutant $2x+1$ de chaque côté.

## Partie 2 — Exercice 3 (4 points) : intelligence artificielle

Deux parties indépendantes. La partie A est un exercice de pourcentages et de probabilité sur une base de 50 000 images. La partie B est un exercice de conversions d'unités d'énergie et de proportionnalité.

**Rappel de cours**

- Le pourcentage d'un effectif se calcule par $\frac{\text{partie}}{\text{total}}\times 100$. Pour un tirage équiprobable, la probabilité d'un événement vaut $\frac{\text{effectif favorable}}{\text{effectif total}}$.
- L'écriture scientifique d'un nombre positif est $a\times10^n$ avec $1 \le a < 10$ et $n$ entier.
- On utilise $1\ \text{kWh}=10^3\ \text{Wh}$ et $1\ \text{GWh}=10^9\ \text{Wh}$. Pour obtenir le nombre de collèges, on divise l'énergie totale par la consommation annuelle d'un collège.

**Partie A** — base de données de 50 000 images réparties en 4 catégories.

### Q1
> [!INDICATION]
> La somme des quatre effectifs doit être égale à 50 000 : exprimer « Autres » avec les trois autres catégories.

#### Solution

Le tableau donne 28 000 images d'objets du quotidien, 12 000 d'animaux et 8 000 de véhicules.

$$
\begin{aligned}
N_{\text{Autres}} &= 50\,000 - (28\,000 + 12\,000 + 8\,000)\\
&= 50\,000 - 48\,000\\
&= \boxed{2\,000\ \text{images}}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> 90 % de l'effectif de la catégorie « Objets du quotidien » : multiplier l'effectif lu dans le tableau par 0,90.

#### Solution

L'IA reconnaît correctement 90 % des 28 000 images de la catégorie « Objets du quotidien ».

$$
\begin{aligned}
N &= 0{,}90 \times 28\,000\\
&= \boxed{25\,200\ \text{images}}.
\end{aligned}
$$

### Q3
> [!INDICATION]
> Pourcentage de réussite = $\frac{\text{nombre de réussites}}{\text{effectif de la catégorie}}\times 100$.

#### Solution

Sur les 8 000 images de véhicules, l'IA en reconnaît correctement 5 600. La proportion de réussites vaut

$$
\begin{aligned}
\frac{5\,600}{8\,000} &= 0{,}70\\
&= \boxed{70\,\%}.
\end{aligned}
$$

> [!PIEGE]
> Le pourcentage se rapporte à l'effectif de la catégorie « Véhicules », pas au total des 50 000 images : ne pas diviser 5 600 par 50 000.

### Q4
> [!INDICATION]
> Tirage au hasard parmi 50 000 images équiprobables : probabilité = effectif de la catégorie sur 50 000. Résultat en décimal (pas en pourcentage).

#### Solution

Les 50 000 images sont équiprobables et 28 000 représentent des objets du quotidien. La probabilité demandée est donc

$$
\begin{aligned}
P &= \frac{28\,000}{50\,000}\\
&= \boxed{0{,}56}.
\end{aligned}
$$

**Partie B** — consommation électrique.

### Q5
> [!INDICATION]
> Convertir avec les rappels de l'énoncé : $1\ \text{GWh}=10^9\ \text{Wh}$ et $1\ \text{kWh}=10^3\ \text{Wh}$, puis mettre en écriture scientifique $a\times10^n$ avec $1\le a<10$.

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
> [!INDICATION]
> Chaque collège consomme $2\times10^8$ Wh par an : diviser l'énergie totale de l'IA par cette consommation unitaire.

#### Solution

$$
\begin{aligned}
N_{\text{collèges}} &= \frac{8{,}2 \times 10^{13}}{2 \times 10^{8}}\\
&= 4{,}1 \times 10^{5}\\
&= \boxed{410\,000\ \text{collèges}}.
\end{aligned}
$$

### Q7
> [!INDICATION]
> Énergie annuelle de 7 100 collèges = $7\,100 \times 2\times10^8$ Wh ; nombre d'années = énergie de l'IA divisée par cette consommation annuelle totale.

#### Solution

Consommation annuelle des 7 100 collèges français :

$$
\begin{aligned}
E_{\text{collèges}} &= 7\,100 \times 2 \times 10^{8}\ \text{Wh}\\
&= 1{,}42 \times 10^{12}\ \text{Wh}.
\end{aligned}
$$

Nombre d'années d'alimentation :

$$
\begin{aligned}
n &= \frac{8{,}2 \times 10^{13}}{1{,}42 \times 10^{12}}\\
&\approx 57{,}7.
\end{aligned}
$$

$$\boxed{n \approx 58\ \text{ans}}$$

> [!METHODE]
> Pour convertir en Wh, on multiplie par $10^3$ les valeurs en kWh et par $10^9$ les valeurs en GWh. Le passage de GWh à kWh correspond donc à un facteur $10^6$. Pour les calculs, on utilise $10^n \times 10^m = 10^{n+m}$.

## Partie 2 — Exercice 4 (2 points) : programmation par blocs

Dans cet exercice de programmation par blocs, aucune justification n'est demandée. Le bloc « Initialisation » fixe la position et l'orientation du lutin. L'instruction « s'orienter à 90 » le dirige vers la droite. « Avancer de $n$ pas » le déplace de $n$ unités dans la direction courante et « tourner de … degrés » change cette direction.

### Q1
> [!INDICATION]
> Repérer l'instruction qui fixe les coordonnées du lutin. Les instructions suivantes du bloc 1 le déplacent-elles ?

#### Solution

Le bloc 1 place le lutin à l'origine. Les instructions suivantes modifient son orientation, effacent les tracés et mettent le stylo en position d'écriture. Le lutin reste donc en $\boxed{(0\,;\,0)}$.

### Q2
> [!INDICATION]
> A et C indiquent combien de fois on répète le tracé d'un côté. Pour trouver les angles de rotation B et D, répartir un tour complet entre les sommets de chaque figure.

#### Solution

Dans chaque boucle, le lutin avance de 50 pas pour tracer un côté. Il effectue un tour complet en traçant le polygone.

- **Bloc 2**. Le carré a quatre côtés, donc $\boxed{A=4}$. À chaque sommet, le lutin tourne de $360^\circ\div 4=90^\circ$, d'où $\boxed{B=90}$.
- **Bloc 3**. Le triangle équilatéral a trois côtés, donc $\boxed{C=3}$. Chaque angle intérieur vaut $60^\circ$. Le lutin tourne de $180^\circ-60^\circ=120^\circ$ à chaque sommet, d'où $\boxed{D=120}$.

### Q3
> [!INDICATION]
> Pour chaque programme, dérouler la boucle (répéter, avancer, tourner) et reconstituer la figure tracée : nombre de côtés, longueurs, angles. La figure obtenue identifie le programme.

#### Solution

Le bloc « carré » et le bloc « triangle équilatéral » ramènent chacun le lutin à son point de départ avec son orientation initiale. On peut donc suivre les déplacements de 50 pas et les rotations de la boucle principale.

- **Figure A — programme 3**. Un premier triangle est tracé. À chaque répétition, le lutin avance d'un côté, tourne de $60^\circ$ à droite, trace un triangle extérieur et tourne encore de $60^\circ$ à droite. Les trois répétitions ajoutent trois triangles autour du premier.
- **Figure B — programme 1**. Après le triangle initial, le lutin trace un carré sur chacun des trois côtés. Les rotations de $120^\circ$ à droite lui font suivre le contour du triangle.
- **Figure C — programme 2**. Après le carré initial, le lutin trace un triangle sur chacun des quatre côtés. Les rotations de $90^\circ$ à gauche lui font suivre le contour du carré.

> [!METHODE]
> Pour associer un programme à sa figure : compter les répétitions, les longueurs d'« avancer » et les angles de « tourner » ; un polygone régulier à $n$ côtés se trace avec des rotations de $\frac{360°}{n}$ (90° pour un carré, 120° pour un triangle équilatéral).

## Bilan

**Méthodes à retenir** :

- **Automatismes** : addition de fractions (même dénominateur), coefficient multiplicateur d'une réduction ($1-\frac{t}{100}$), isolation de $x$ dans une équation, médiane d'une série d'effectif impair = valeur centrale après tri, cosinus = adjacent/hypoténuse dans le triangle rectangle, diviseurs via la décomposition en facteurs premiers (Q1–Q8).
- **Géométrie (exercice 1)** : réciproque de Pythagore pour établir le caractère rectangle ($5{,}5^2+4{,}8^2=7{,}3^2$), aire du triangle rectangle, parallélisme par angles alternes-internes égaux (angles opposés par le sommet + deux angles droits), théorème de Thalès $\frac{AB}{AE}=\frac{BC}{ED}$ pour $AB=\frac{33}{4}$ cm (Q1–Q5).
- **Fonctions (exercice 2)**. Image par substitution, antécédent par résolution de $g(x)=y$, formule de tableur avec référence relative `=2*B1+1`. Les abscisses des intersections donnent les solutions de $f(x)=g(x)$, soit $-2$ et $2$ (Q1–Q5).
- **Pourcentages, probabilité, énergie (exercice 3)** : pourcentage = partie/total × 100, probabilité = effectif/50 000, écriture scientifique et conversions ($8{,}2\times10^{13}$ Wh ; $2\times10^8$ Wh), quotient pour le nombre de collèges (410 000) puis pour la durée (≈ 58 ans) (Q1–Q7).
- **Programmation (exercice 4)** : exécution pas à pas d'un lutin depuis (0 ; 0), rotations de 90° (carré) et 120° (triangle équilatéral) (Q1–Q3).

**Pré-requis à revoir** : calcul fractionnaire et pourcentages, équations du premier degré, médiane, trigonométrie du triangle rectangle, divisibilité ; réciproque de Pythagore, théorème de Thalès, angles alternes-internes ; image/antécédent, lecture graphique et fonctions affines, tableur ; écriture scientifique et conversions d'unités ; lecture de blocs de type Scratch.

**Questions classiques transposables à d'autres sujets** : Q2 (réduction de 10 %), Q6 (médiane d'une série impaire), Q7 (choix sin/cos/tan), exercice 1 tout entier (configuration de Thalès « papillon » avec deux triangles rectangles), exercice 2 Q5 (montrer que deux équations ont les mêmes solutions), exercice 3 partie B (conversions Wh/kWh/GWh et proportionnalité).
