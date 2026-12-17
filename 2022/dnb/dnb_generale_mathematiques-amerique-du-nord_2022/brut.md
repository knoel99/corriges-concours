# DNB Générale — Mathématiques — Amérique du Nord 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d7ae70d5cc0fc1e46fbae82bbcc4c534e5a5857e#diff-c5f65ab81d4aae18240098e2212001a198dbc1970b0229eb8d6536663e38baaf) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022, Amérique du Nord (sujet 22GENMATAN1, durée 2 h, 100 points, calculatrice autorisée avec mode examen, dictionnaire interdit). Le sujet comporte cinq exercices indépendants, que le candidat peut traiter dans l'ordre qu'il souhaite :

- **Exercice 1 (22 points)** — géométrie : théorème de Pythagore, théorème de Thalès en configuration « papillon », trigonométrie, transformations et effet d'une homothétie sur les aires ;
- **Exercice 2 (15 points)** — questionnaire à choix multiple sans justification : probabilité, proportionnalité, fonction linéaire, décomposition en facteurs premiers, volume d'un prisme droit ;
- **Exercice 3 (20 points)** — statistiques descriptives (étendue, médiane, moyenne) sur un calendrier de quatorze durées, puis calcul d'un objectif ;
- **Exercice 4 (21 points)** — probabilités et lecture d'un programme Scratch (boucle, instruction conditionnelle, nombre aléatoire), sans justification ;
- **Exercice 5 (22 points)** — calcul littéral : programme de calcul, formule de tableur, factorisation, parité.

Sauf indication contraire, toutes les réponses sont justifiées.

## Exercice 1 — Géométrie (22 points)

Les questions 1) à 5) du sujet sont numérotées ici Q1 à Q5.

### Q1

#### Solution
Le triangle MHS est rectangle en H : le codage de la figure place l'angle droit en H, entre les côtés [HM] et [HS]. Le théorème de Pythagore donne :

$$MS^2 = MH^2 + HS^2$$

soit $13^2 = 5^2 + HS^2$, donc $HS^2 = 169 - 25 = 144$. Une longueur est positive :

$$\boxed{HS = 12\ \text{cm}}$$

### Q2

#### Solution
Les droites (HS) et (AT) sont toutes deux perpendiculaires à la droite (HT) (angles droits codés en H et en T), donc elles sont parallèles : **(HS) // (AT)**.

Les droites (SA) et (HT) se coupent en M, avec M entre S et A et M entre H et T. Le théorème de Thalès, dans la configuration « papillon » formée par les triangles MHS et MAT, donne :

$$\frac{MA}{MS} = \frac{MT}{MH} = \frac{AT}{HS}$$

En particulier :

$$\frac{AT}{12} = \frac{7}{5}$$

$$\boxed{AT = 12 \times \frac{7}{5} = 16{,}8\ \text{cm}}$$

### Q3

#### Solution
Dans le triangle MHS rectangle en H, l'angle $\widehat{HMS}$ a pour côté adjacent [MH] et pour hypoténuse [MS] :

$$\cos\left(\widehat{HMS}\right) = \frac{MH}{MS} = \frac{5}{13}$$

La calculatrice donne $\widehat{HMS} \approx 67{,}38°$, soit, au degré près :

$$\boxed{\widehat{HMS} \approx 67°}$$

On retrouve le même résultat avec $\sin\left(\widehat{HMS}\right) = \dfrac{HS}{MS} = \dfrac{12}{13}$.

### Q4

#### Solution
**Une homothétie** (de centre M, de rapport $-1{,}4$ avec l'orientation de la figure) : les points S, M, A sont alignés dans cet ordre, les points H, M, T également, et $MT = 1{,}4 \times MH$ comme $MA = 1{,}4 \times MS$.

### Q5

#### Solution
L'affirmation est **fausse**.

Le triangle MAT est l'image du triangle MHS par l'homothétie de centre M et de rapport $k = -1{,}4$. Les longueurs sont multipliées par $|k| = 1{,}4$ et les aires par $k^2$.

$$k^2 = (-1{,}4)^2 = 1{,}96$$

Vérification numérique. L'aire du triangle MHS vaut

$$
\begin{aligned}
\mathcal{A}_{MHS} &= \frac{MH \times HS}{2} \\
&= \frac{5 \times 12}{2} \\
&= 30\ \text{cm}^2
\end{aligned}
$$

et celle du triangle MAT vaut

$$
\begin{aligned}
\mathcal{A}_{MAT} &= \frac{MT \times AT}{2} \\
&= \frac{7 \times 16{,}8}{2} \\
&= 58{,}8\ \text{cm}^2
\end{aligned}
$$

Or $58{,}8 = 1{,}96 \times 30$ : l'aire du triangle MAT est **1,96 fois** plus grande que celle du triangle MHS, et non 1,4 fois.

## Exercice 2 — Questionnaire à choix multiple (15 points)

Les questions 1 à 5 du sujet sont numérotées ici Q6 à Q10. Aucune justification n'est attendue ; chaque réponse est accompagnée d'une vérification courte.

### Q6

#### Solution
Les numéros inférieurs ou égaux à 5 sont 1, 2, 3, 4, 5, soit 5 issues favorables sur 20 issues équiprobables :

$$P = \frac{5}{20} = \frac{1}{4}$$

**Réponse B.**

### Q7

#### Solution
La boisson compte $1 + 7 = 8$ volumes, dont 7 volumes d'eau. Pour 560 mL de boisson :

$$\text{eau} = 560 \times \frac{7}{8} = 490\ \text{mL}$$

**Réponse D.**

### Q8

#### Solution
$f$ est une fonction linéaire : $f(x) = ax$. La condition $f\left(\frac{4}{5}\right) = 1$ donne $a \times \frac{4}{5} = 1$, soit $a = \frac{5}{4}$ :

$$f(x) = \frac{5}{4}x$$

**Réponse C.**

### Q9

#### Solution
$195 = 3 \times 65 = 3 \times 5 \times 13$, et 3, 5, 13 sont des nombres premiers. Les produits $5 \times 39$ et $3 \times 65$ ne sont pas des décompositions en facteurs premiers (39 et 65 ne sont pas premiers), et $1 \times 100 + 9 \times 10 + 5$ n'est pas un produit.

**Réponse B.**

### Q10

#### Solution
La base du prisme droit est un triangle rectangle dont les côtés de l'angle droit mesurent 3 cm et 5 cm ; la hauteur du prisme (longueur dans la profondeur) mesure 8 cm. Le volume vaut :

$$
\begin{aligned}
V &= \frac{3 \times 5}{2} \times 8 \\
&= 7{,}5 \times 8 \\
&= 60\ \text{cm}^3
\end{aligned}
$$

**Réponse B.**

## Exercice 3 — Statistiques (20 points)

Les questions 1), 2.a, 2.b, 3.a et 3.b du sujet sont numérotées ici Q11 à Q15. Les durées du calendrier sont converties en minutes : jour 1 : 50 ; jour 2 : 15 ; jour 3 : 60 ; jour 4 : 100 ; jour 5 : 30 ; jour 6 : 90 ; jour 7 : 40 ; jour 8 : 15 ; jour 9 : 60 ; jour 10 : 90 ; jour 11 : 30 ; jour 12 : 60 ; jour 13 : 60 ; jour 14 : 0.

### Q11

#### Solution
$$1\,600\,000 \times \frac{81}{100} = 1\,296\,000$$

**1 296 000 adolescents** ne respectent pas cette recommandation.

### Q12

#### Solution
La plus grande durée est 100 min (1 h 40) et la plus petite est 0 min. L'étendue est la différence entre ces deux valeurs :

$$\text{étendue} = 100 - 0 = 100\ \text{min}$$

$$\boxed{\text{étendue} = 1\ \text{h}\ 40\ \text{min}}$$

### Q13

#### Solution
On range les 14 durées dans l'ordre croissant :

0 ; 15 ; 15 ; 30 ; 30 ; 40 ; 50 ; 60 ; 60 ; 60 ; 60 ; 90 ; 90 ; 100.

L'effectif 14 est pair. Les 7e et 8e valeurs sont 50 et 60 min. On choisit leur moyenne comme médiane.

$$\boxed{\text{médiane} = \frac{50 + 60}{2} = 55\ \text{min}}$$

### Q14

#### Solution
La durée totale des 14 premiers jours est :

$$50 + 15 + 60 + 100 + 30 + 90 + 40 + 15 + 60 + 90 + 30 + 60 + 60 + 0 = 700\ \text{min}$$

L'objectif est d'au moins une heure de pratique par jour en moyenne, soit $14 \times 60 = 840$ min sur ces 14 jours. Or $700 < 840$ : **il n'a pas atteint son objectif** (700 min au lieu de 840 min, soit 50 min par jour en moyenne).

### Q15

#### Solution
Sur l'ensemble des 21 jours, l'objectif impose au moins :

$$21 \times 60 = 1\,260\ \text{min}$$

Il a déjà pratiqué 700 min sur les 14 premiers jours. Il doit donc prévoir au minimum :

$$1\,260 - 700 = 560\ \text{min}$$

$$\boxed{560\ \text{min} = 9\ \text{h}\ 20\ \text{min sur les 7 derniers jours}}$$

## Exercice 4 — Programme Scratch et probabilités (21 points)

Les questions 1 à 6 du sujet sont numérotées ici Q16 à Q21. Aucune justification n'est attendue ; chaque réponse est accompagnée d'une vérification courte.

### Q16

#### Solution
Le bloc « rectangle » fait avancer de 60 pas, tourner de 90°, avancer de 80 pas, tourner de 90°, puis répète ces deux déplacements une seconde fois. Il trace un rectangle de **60 pas sur 80 pas**.

À l'échelle de 1 cm pour 20 pas, la largeur vaut $60 \div 20 = 3$ cm et la hauteur vaut $80 \div 20 = 4$ cm. On trace donc un rectangle de **3 cm de large sur 4 cm de haut**.

```text
┌────────┐
│        │
│        │
│        │ 4 cm
│        │
│        │
└────────┘
   3 cm
```

### Q17

#### Solution
Après chaque motif, le lutin avance de 100 pas. Chaque rectangle mesure 60 pas de large. Entre le bord droit d'un rectangle et le bord gauche du suivant, il reste donc :

$$d = 100 - 60 = 40\ \text{pas}$$

$$\boxed{d = 40\ \text{pas}}$$

### Q18

#### Solution
L'instruction de la ligne 5 est « si nombre aléatoire entre 1 et 2 = 1 alors croix ». Les nombres 1 et 2 sont équiprobables, et un seul des deux donne la croix :

$$\boxed{P(\text{croix}) = \frac{1}{2}}$$

### Q19

#### Solution
Chaque motif a 2 possibilités (croix ou rectangle) et il y a 3 motifs, soit $2^3 = 8$ affichages. En notant C une croix et R un rectangle :

```text
C-C-C    ×  ×  ×
C-C-R    ×  ×  ▯
C-R-C    ×  ▯  ×
C-R-R    ×  ▯  ▯
R-C-C    ▯  ×  ×
R-C-R    ▯  ×  ▯
R-R-C    ▯  ▯  ×
R-R-R    ▯  ▯  ▯
```

### Q20

#### Solution
Le joueur gagne lorsque les trois motifs sont identiques : C-C-C ou R-R-R, soit 2 affichages favorables sur 8 équiprobables :

$$\boxed{P(\text{gagner}) = \frac{2}{8} = \frac{1}{4}}$$

### Q21

#### Solution
Pour que le rectangle ait deux fois plus de chances que la croix, il faut que la croix corresponde à 1 issue sur 3 et le rectangle à 2 issues sur 3. L'instruction complétée est :

**« nombre aléatoire entre 1 et 3 = 1 »**

(cases complétées : 1, 3, 1). Le nombre 1 donne la croix, de probabilité $\frac{1}{3}$ ; les nombres 2 et 3 donnent le rectangle, de probabilité $\frac{2}{3}$.

## Exercice 5 — Programme de calcul (22 points)

Les questions 1 à 3 de la partie A et 4 à 6 de la partie B sont numérotées ici Q22 à Q27.

### Q22

#### Solution
Pour 15, le carré vaut $15^2 = 225$, puis on ajoute le nombre de départ :

$$225 + 15 = 240$$

Le nombre obtenu à l'arrivée est bien 240.

### Q23

#### Solution
La colonne A contient le nombre choisi au départ et la colonne B le nombre obtenu. La formule saisie en B2, étirée vers le bas avec des références relatives, est :

**=A2^2+A2**

Elle s'écrit aussi `=A2*A2+A2` ou `=A2*(A2+1)`. La première formule `=A2^2+A2` devient `=A3^2+A3` en B3.

### Q24

#### Solution
Le carré du nombre de départ est $x^2$ ; on ajoute le nombre de départ :

$$\boxed{x^2 + x}$$

### Q25

#### Solution
Pour 9, le programme donne $9^2 + 9 = 81 + 9 = 90$. L'entier qui suit 9 est 10, et $9 \times 10 = 90$. L'affirmation est donc vraie pour 9.

### Q26

#### Solution
Pour tout nombre entier $x$, le résultat du programme est $x^2 + x$. On factorise par $x$ :

$$x^2 + x = x(x + 1)$$

Or $x + 1$ est l'entier qui suit $x$. Le résultat est donc le produit du nombre de départ par l'entier qui le suit : **l'affirmation est vraie quel que soit l'entier choisi au départ**.

### Q27

#### Solution
D'après la question précédente, le résultat s'écrit $x(x + 1)$ : c'est le produit de deux entiers consécutifs, qui ont des parités contraires. L'un des deux facteurs est donc pair.

- Si $x$ est pair, le produit d'un nombre pair par un entier est pair.
- Si $x$ est impair, alors $x + 1$ est pair, et le produit est encore pair.

Dans tous les cas, **le nombre obtenu à l'arrivée est pair**.

## Bilan

- **Géométrie** : Pythagore dans le triangle rectangle en H donne $HS = 12$ cm ; deux perpendiculaires à une même droite sont parallèles, ce qui ouvre Thalès en configuration papillon et donne $AT = 16{,}8$ cm ; $\cos\widehat{HMS} = \frac{5}{13}$ donne $67°$ au degré près.
- **Transformations** — La transformation est une **homothétie** de centre M, et une homothétie de rapport $k$ multiplie les aires par $k^2$ : l'aire est multipliée par $1{,}96$, l'affirmation de l'élève est fausse.
- **QCM** : $P(\text{numéro} \leq 5) = \frac{1}{4}$ ; 490 mL d'eau ; $f(x) = \frac{5}{4}x$ ; $195 = 3 \times 5 \times 13$ ; volume du prisme $= \frac{3 \times 5}{2} \times 8 = 60$ cm³.
- **Statistiques** : 1 296 000 adolescents ; étendue 100 min (1 h 40) ; médiane 55 min ; total des 14 jours 700 min < 840 min, objectif non atteint ; il faut au moins 560 min (9 h 20) sur les 7 derniers jours.
- **Scratch et probabilités** : rectangle 3 cm sur 4 cm ; $d = 40$ pas ; $P(\text{croix}) = \frac{1}{2}$ ; 8 affichages ; $P(\text{gagner}) = \frac{1}{4}$ ; instruction « nombre aléatoire entre 1 et 3 = 1 ».
- **Calcul littéral** : $15^2 + 15 = 240$ ; formule =A2^2+A2 ; expression $x^2 + x$ ; $x^2 + x = x(x+1)$, produit de deux entiers consécutifs, donc pair.
