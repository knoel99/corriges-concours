# DNB Générale — Mathématiques — Métropole — La Réunion — Antilles — Guyane 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ac2388a7da90dc18b9cff4905955b580a331b38c#diff-d98b634f825fa4b2355cec55aae2cbd7f2b40faed1ec988ac1a0b33d6f176c29) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022 (centres Métropole, La Réunion, Antilles, Guyane ; code 22GENMATMEAG1). Durée 2 h, 100 points répartis en cinq exercices de 20 points ; calculatrice autorisée, justifications exigées sauf indication contraire (les traces de recherche sont prises en compte). Les thèmes mobilisés sont : théorème de Thalès et mouvement (exercice 1), transformations, fonctions, statistiques (exercice 2, QCM), arithmétique et probabilités (exercice 3), calcul littéral et programmation Scratch (exercice 4), volumes et pourcentages (exercice 5).

## Exercice 1 — La largeur de la rivière

### Q1
#### Solution

Le schéma comporte les angles droits entre (AC) et (AB) en A, et entre (BD) et (AB) en B : les droites (AC) et (BD) sont donc toutes deux perpendiculaires à la droite (AB). Or deux droites perpendiculaires à une même troisième sont parallèles entre elles, donc :

$$\boxed{(AC) \parallel (BD)}$$

### Q2
#### Solution

Les points A, E, B d'une part et C, E, D d'autre part sont alignés, E est commun, et les droites (AC) et (BD) sont parallèles : le théorème de Thalès s'applique aux triangles AEC et EBD et donne :

$$\frac{AE}{BE} = \frac{AC}{BD} = \frac{CE}{DE}$$

Avec AE = 20 pas, BE = 5 pas et BD = 1 pas :

$$\frac{20}{5} = \frac{AC}{1}$$

$$\boxed{AC = 4 \text{ pas}}$$

### Q3
#### Solution

Dans le triangle EBD, l'angle en B est droit (la droite (BD) est perpendiculaire à (AB) qui porte (EB)), donc, d'après le théorème de Pythagore :

$$
\begin{aligned}
DE^2 &= EB^2 + BD^2 \\
&= 5^2 + 1^2 \\
&= 26
\end{aligned}
$$

$$DE = \sqrt{26} \approx 5{,}099 \text{ pas}$$

D'après Thalès (Q2), $\dfrac{CE}{DE} = \dfrac{AE}{BE} = 4$, donc :

$$CE = 4 \times \sqrt{26} \approx 20{,}396 \text{ pas}$$

Un pas valant 65 cm = 0,65 m :

$$CE = 4\sqrt{26} \times 0{,}65 \text{ m} \approx 13{,}26 \text{ m}$$

$$\boxed{CE \approx 13{,}3 \text{ m (arrondi au décimètre)}}$$

### Q4
#### Solution

**a.** Le bâton parcourt la distance CE en 5 s. Avec la longueur non arrondie de la Q3, sa vitesse moyenne vaut

$$
\begin{aligned}
v &= \frac{CE}{t} \\
&= \frac{4\sqrt{26} \times 0{,}65}{5}\ \text{m/s}
\end{aligned}
$$

$$\boxed{v = 0{,}52\sqrt{26}\ \text{m/s} \approx 2{,}65\ \text{m/s}}$$

En reprenant la distance arrondie à 13,3 m, on obtient $\dfrac{13{,}3}{5} = 2{,}66$ m/s.

**b.** On convertit en km/h (1 h = 3 600 s, 1 km = 1 000 m) en gardant la valeur non arrondie de la vitesse.

$$v = 0{,}52\sqrt{26} \times \frac{3\,600}{1\,000}\ \text{km/h} \approx 9{,}55\ \text{km/h}$$

**L'affirmation est vraie.** La vitesse moyenne est inférieure à 10 km/h. Avec la distance arrondie, on arrive à la même conclusion puisque $2{,}66 \times 3{,}6 = 9{,}576 < 10$.

## Exercice 2 — QCM

### Q1
#### Solution

Pour passer de A à A′, de B à B′ et de E à E′, on se déplace chaque fois de trois carreaux vers la droite et d'un carreau vers le bas. Ce même déplacement superpose la figure 1 à la figure 2.

$$\boxed{\text{Réponse A : une translation}}$$

### Q2
#### Solution

L'**antécédent** de 2 est l'abscisse du point de la courbe dont l'ordonnée vaut 2 : on lit graphiquement l'abscisse $x$ telle que $g(x) = 2$ (ne pas confondre avec l'image de 2, qui est l'ordonnée du point d'abscisse 2).

La droite horizontale d'ordonnée 2 coupe la courbe au point $(1\,; 2)$. On lit donc $g(1) = 2$.

$$\boxed{\text{Réponse B : } 1}$$

### Q3
#### Solution

Avec $f(x) = 3x^2 - 7$ :

$$
\begin{aligned}
f(3) &= 3 \times 3^2 - 7 \\
&= 3 \times 9 - 7 \\
&= 27 - 7 \\
&= 20
\end{aligned}
$$

L'affirmation B est donc correcte. L'affirmation A est fausse car $f(2) = 3 \times 4 - 7 = 5 \neq 29$.

Enfin, $f(0) = -7$, $f(1) = -4$ et $f(2) = 5$. Quand $x$ augmente de 1, l'image augmente d'abord de 3, puis de 9. Pour une fonction affine $x \mapsto ax+b$, elle varierait chaque fois de $a$. L'affirmation C est donc fausse.

$$\boxed{\text{Réponse B : } f(3) = 20}$$

### Q4
#### Solution

On range les 13 valeurs dans l'ordre croissant :

3,41 ; 3,7 ; 4,01 ; 4,28 ; 4,3 ; 4,62 ; **4,91** ; 5,15 ; 5,25 ; 5,42 ; 5,82 ; 6,07 ; 6,11

La série compte 13 valeurs, nombre impair : la médiane est la 7ᵉ valeur de la liste ordonnée, c'est-à-dire 4,91 (la proposition A, 7, est le **rang** de la médiane, pas sa valeur).

$$\boxed{\text{Réponse B : la médiane vaut } 4{,}91 \text{ m}}$$

### Q5
#### Solution

Les triangles LAC et BUT sont semblables. Les côtés correspondants LA et BU mesurent respectivement 2,1 cm et 6,3 cm. Le coefficient d'agrandissement de LAC à BUT vaut

$$
\begin{aligned}
k &= \frac{BU}{LA} \\
&= \frac{6{,}3}{2{,}1} \\
&= 3
\end{aligned}
$$

Les aires sont donc multipliées par $k^2 = 3^2 = 9$.

$$\boxed{\text{Réponse C : l'aire de LAC est multipliée par } 9}$$

## Exercice 3 — Cartes Pokémon

### Q1.a
#### Solution

Vérifions les trois propositions :

- Proposition 1 : $2^2 \times 9 \times 7 = 4 \times 9 \times 7 = 252$, mais 9 = 3 × 3 n'est **pas premier** ;
- Proposition 2 : $2 \times 2 \times 3 \times 21 = 252$, mais 21 = 3 × 7 n'est **pas premier** ;
- Proposition 3 : $2^2 \times 3^2 \times 7 = 4 \times 9 \times 7 = 252$, avec 2, 3 et 7 premiers.

$$\boxed{\text{Proposition 3 : } 252 = 2^2 \times 3^2 \times 7}$$

### Q1.b
#### Solution

$$
\begin{aligned}
156 &= 2 \times 78 \\
&= 2 \times 2 \times 39 \\
&= 2 \times 2 \times 3 \times 13
\end{aligned}
$$

$$\boxed{156 = 2^2 \times 3 \times 13}$$

### Q2.a
#### Solution

Des paquets identiques utilisant toutes les cartes exigent que le nombre de paquets divise à la fois 252 et 156. Or :

$$
\begin{aligned}
252 &= 36 \times 7 \\
156 &= 36 \times 4 + 12
\end{aligned}
$$

36 ne divise pas 156 (la division laisse un reste de 12). **Elle ne peut donc pas faire 36 paquets** : il resterait 12 cartes « terre » sans paquet complet.

### Q2.b
#### Solution

Le nombre maximum de paquets est le plus grand diviseur commun de 252 et 156. D'après les décompositions de la Q1, seuls les facteurs premiers 2 et 3 sont communs. On peut prendre au plus deux facteurs 2 et un facteur 3.

$$2^2 \times 3 = 12$$

Comme 12 divise bien 252 et 156, c'est le plus grand nombre de paquets possible.

$$\boxed{\text{Nombre maximum de paquets : } 12}$$

### Q2.c
#### Solution

Avec 12 paquets :

$$
\begin{aligned}
\frac{252}{12} &= 21 \\
\frac{156}{12} &= 13
\end{aligned}
$$

**Chaque paquet contient 21 cartes « feu » et 13 cartes « terre ».**

### Q3
#### Solution

Il y a 156 cartes « terre » parmi $252 + 156 = 408$ cartes au total, toutes indiscernables au toucher (équiprobabilité) :

$$P(\text{terre}) = \frac{156}{408}$$

En simplifiant par 12, le diviseur commun trouvé en Q2.b, on obtient

$$\boxed{P(\text{terre}) = \frac{13}{34} \approx 0{,}38}$$

## Exercice 4 — Rectangle, carré et Scratch

### Q1
#### Solution

L'aire d'un carré de côté $x$ est le carré du côté :

$$\boxed{\text{Aire du carré} = x^2 \quad \text{(troisième proposition)}}$$

### Q2
#### Solution

L'aire du rectangle vaut le produit de ses dimensions, développé par double distributivité :

$$\mathcal{A}_{\text{rect}} = (x - 3)(x + 7) = x^2 + 7x - 3x - 21$$

$$\boxed{\mathcal{A}_{\text{rect}} = x^2 + 4x - 21}$$

### Q3
#### Solution

La ligne 4 met $x \times x$ dans la variable $R$. Pour obtenir $x^2 + 4x - 21$, il reste à ajouter $4x$, puis à soustraire 21.

- **Ligne 5** — inscrire $4$ dans la case qui précède la multiplication par $x$.
- **Ligne 6** — inscrire $-21$ dans le bloc « ajouter ».
- **Ligne 7** — insérer la variable $R$ dans le bloc « regrouper » pour afficher le résultat.

### Q4
#### Solution

Pour $x = 8$ :

$$
\begin{aligned}
\mathcal{A}_{\text{rect}} &= (8 - 3)(8 + 7) \\
&= 5 \times 15 \\
&= 75
\end{aligned}
$$

Dans le script, $R$ vaut successivement 64 à la ligne 4, 96 à la ligne 5 et 75 à la ligne 6.

Le programme affiche pendant deux secondes **« L'aire du rectangle est 75 »**.

### Q5
#### Solution

On cherche $x > 3$ tel que l'aire du rectangle égale l'aire du carré :

$$x^2 + 4x - 21 = x^2$$

Les $x^2$ se simplifient :

$$
\begin{aligned}
4x - 21 &= 0 \\
4x &= 21 \\
x &= \frac{21}{4}
\end{aligned}
$$

$$\boxed{x = \frac{21}{4} = 5{,}25}$$

Ce nombre est bien strictement supérieur à 3 : pour $x = 5{,}25$, le rectangle a pour dimensions 2,25 et 12,25, d'aire $27{,}5625 = 5{,}25^2$, celle du carré.

## Exercice 5 — La fuite d'eau

### Q1
#### Solution

Une journée complète compte :

$$24 \times 60 \times 60 = 86\,400 \text{ s}$$

À raison d'une goutte par seconde, il tombe donc une goutte à chaque seconde de la journée :

$$\boxed{86\,400 \text{ gouttes en une journée}}$$

### Q2
#### Solution

Volume quotidien : 20 gouttes correspondent à 1 mL, donc :

$$\frac{86\,400}{20} = 4\,320 \text{ mL par jour}$$

Sur une semaine (7 jours) :

$$4\,320 \times 7 = 30\,240 \text{ mL} = 30{,}24 \text{ L}$$

$$\boxed{30{,}24 \text{ litres en une semaine}}$$

### Q3
#### Solution

Le diamètre intérieur est 40 cm, donc le rayon vaut $r = 20$ cm $= 2$ dm ; la hauteur intérieure vaut $h = 15$ cm $= 1{,}5$ dm. Le volume du cylindre est :

$$
\begin{aligned}
V &= \pi \times r^2 \times h \\
&= \pi \times 2^2 \times 1{,}5 \\
&= 6\pi \text{ dm}^3
\end{aligned}
$$

Comme $1\ \text{dm}^3 = 1$ litre :

$$V = 6\pi \text{ L} \approx 18{,}8496 \text{ L}$$

$$\boxed{V \approx 18{,}85 \text{ litres (arrondi au centilitre)}}$$

### Q4
#### Solution

En une semaine, la fuite déverse 30,24 L dans la vasque (Q2), dont la capacité est d'environ 18,85 L (Q3).

$$30{,}24 > 18{,}85$$

L'évacuation étant fermée, **l'eau débordera de la vasque**. Même si la vasque est vide au départ, elle sera pleine au bout de $\dfrac{18{,}85}{4{,}32} \approx 4{,}4$ jours.

### Q5
#### Solution

La consommation passe de 165 L/jour (2004) à 148 L/jour (2018), soit une diminution de $165 - 148 = 17$ L/jour. Le pourcentage de diminution se calcule par rapport à la valeur de départ :

$$\frac{17}{165} \times 100 \approx 10{,}3$$

$$\boxed{\text{Diminution d'environ } 10 \% \text{ entre 2004 et 2018}}$$

## Bilan

- **Exercice 1** — Dans la configuration de Thalès en papillon de sommet E, on obtient $AC = 4$ pas. À partir de $BD = 1$ pas et de $EB = 5$ pas, Pythagore donne $DE = \sqrt{26}$ pas. Donc $CE = 4\sqrt{26}$ pas, soit environ 13,3 m. La vitesse moyenne est d'environ 2,65 m/s, soit 9,55 km/h, en utilisant la distance non arrondie.
- **Exercice 2 (QCM)** — 1. A (translation), 2. B (antécédent de 2 égal à 1), 3. B ($f(3) = 20$), 4. B (médiane de 4,91 m), 5. C (rapport d'aires $3^2 = 9$).
- **Exercice 3** : décompositions $252 = 2^2 \times 3^2 \times 7$ et $156 = 2^2 \times 3 \times 13$ ; le plus grand diviseur commun est 12, soit 12 paquets de 21 cartes « feu » et 13 « terre » ; probabilité $= \dfrac{156}{408} = \dfrac{13}{34}$.
- **Exercice 4** — L'aire du carré vaut $x^2$ et celle du rectangle vaut $(x-3)(x+7) = x^2 + 4x - 21$. Dans Scratch, les cases des lignes 5, 6 et 7 contiennent respectivement $4$, $-21$ et $R$. Pour une saisie de 8, le programme affiche une aire de 75. Les aires sont égales pour $x = 5{,}25$.
- **Exercice 5** : $24 \times 3\,600 = 86\,400$ gouttes/jour, soit 4,32 L/jour et 30,24 L/semaine ; vasque $V = \pi \times 2^2 \times 1{,}5 = 6\pi$ L $\approx 18{,}85$ L < 30,24 L → débordement ; diminution $\dfrac{17}{165} \approx 10\ \%$.
