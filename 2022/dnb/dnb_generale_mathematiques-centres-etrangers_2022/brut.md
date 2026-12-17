# DNB Générale — Mathématiques — Centres étrangers 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/13d950694d96efcae15773b31f806ab4cfcb6e3f#diff-f1acfa1745676ae4048a36486b85f869aec7ef45b70c685783d9c1be169c9b18) |

## Présentation du sujet

L’épreuve dure 2 heures et comporte cinq exercices indépendants, notés sur 100 points. Elle porte sur les fonctions affines et le calcul littéral, les statistiques et la vitesse moyenne, la géométrie, la programmation avec Scratch, puis la divisibilité et les volumes. Les 24 réponses suivent l’ordre de l’épreuve et les repères en italique reprennent la numérotation de l’énoncé.

## Exercice 1 (19 points)

### Q1

*Partie A, question 1*

#### Solution

**Réponse A.**

### Q2

*Partie A, question 2*

#### Solution

**Réponse B, $-1$.**

### Q3

*Partie A, question 3*

#### Solution

**Réponse B, `=2*B1+3`.**

### Q4

*Partie B, question 1*

#### Solution

Par double distributivité,

$$
(2x-1)(3x+4)-2x = 6x^2+8x-3x-4-2x
$$

En réduisant les termes en $x$, on obtient l’identité demandée.

$$
\boxed{(2x-1)(3x+4)-2x = 6x^2+3x-4}
$$

### Q5

*Partie B, question 2*

#### Solution

Le plus long côté est $[DE]$. Les longueurs étant exprimées en centimètres, le carré de $DE$ vaut

$$
DE^2 = 5{,}5^2
$$

$$
DE^2 = 30{,}25
$$

La somme des carrés des deux autres longueurs vaut

$$
CD^2+CE^2 = 3{,}6^2+4{,}2^2
$$

$$
CD^2+CE^2 = 30{,}60
$$

Les deux résultats diffèrent. Par contraposée du théorème de Pythagore, **le triangle $CDE$ n’est pas rectangle**.

## Exercice 2 (20 points)

### Q6

*Question 1 a)*

#### Solution

La distance totale $D$ est la somme des distances des sept étapes.

$$
D = (166+188+187{,}5+200+202{,}5+119{,}5+93)\,\mathrm{km}
$$

$$
D = 1\,156{,}5\,\mathrm{km}
$$

La distance moyenne $\overline d$ est donnée par

$$
\overline d = \frac{D}{7}
$$

$$
\overline d = \frac{1\,156{,}5}{7}\,\mathrm{km}
$$

$$
\boxed{\overline d \approx 165{,}2\,\mathrm{km}}
$$

### Q7

*Question 1 b)*

#### Solution

Les distances classées dans l’ordre croissant, en kilomètres, sont $(93\,;\,119{,}5\,;\,166\,;\,187{,}5\,;\,188\,;\,200\,;\,202{,}5)$. La série a sept valeurs, donc la médiane est la quatrième. **Elle vaut 187,5 km.**

### Q8

*Question 1 c)*

#### Solution

L’étendue $e$ est la différence entre la plus grande et la plus petite distance.

$$
e = (202{,}5-93)\,\mathrm{km}
$$

$$
\boxed{e = 109{,}5\,\mathrm{km}}
$$

### Q9

*Question 2*

#### Solution

Les étapes 1, 3, 5 et 7 ont un profil accidenté, soit quatre étapes sur sept.

$$
\frac{4}{7} \approx 57{,}14\,\%
$$

**Le journaliste a raison.**

### Q10

*Question 3*

#### Solution

Les temps du dernier et du vainqueur, convertis en minutes, valent respectivement

$$
t_{\mathrm{dernier}} = (30\times60+12)\,\mathrm{min}
$$

$$
t_{\mathrm{vainqueur}} = (28\times60+50)\,\mathrm{min}
$$

Le retard $r$ est leur différence.

$$
r = (1\,812-1\,730)\,\mathrm{min}
$$

$$
r = 82\,\mathrm{min}
$$

**Le dernier a accumulé 1 h 22 min de retard.**

### Q11

*Question 4*

#### Solution

La durée $t$ de la première étape pour Sam Bennett s’exprime en heures.

$$
t = \left(3+\frac{51}{60}\right)\,\mathrm{h}
$$

$$
t = 3{,}85\,\mathrm{h}
$$

En divisant la distance $d$ par la durée, on obtient la vitesse moyenne $v$.

$$
v = \frac{d}{t}
$$

$$
v = \frac{166}{3{,}85}\,\mathrm{km/h}
$$

$$
\boxed{v \approx 43\,\mathrm{km/h}}
$$

## Exercice 3 (21 points)

### Q12

*Question 1*

#### Solution

Le triangle ABC est rectangle en B. L’angle $\widehat{CAB}$ mesure $60^\circ$. Son côté adjacent est $[AB]$ et l’hypoténuse est $[AC]$.

$$
\cos(\widehat{CAB}) = \frac{AB}{AC}
$$

$$
AB = AC\cos(\widehat{CAB})
$$

$$
AB = 8\cos(60^\circ)\,\mathrm{cm}
$$

Comme le cosinus de $60^\circ$ vaut $\frac12$,

$$
\boxed{AB = 4\,\mathrm{cm}}
$$

### Q13

*Question 2*

#### Solution

Les points B, A et D sont alignés dans le même ordre que les points C, A et E.

$$
\frac{AD}{AB} = \frac{9{,}6}{4}
$$

$$
\frac{AE}{AC} = \frac{19{,}2}{8}
$$

Les deux rapports valent $2{,}4$. D’après la réciproque du théorème de Thalès, **les droites $(BC)$ et $(DE)$ sont parallèles**.

### Q14

*Question 3*

#### Solution

L’angle droit en B indique que $(DB)$ est perpendiculaire à $(BC)$, puisque A est sur $(DB)$.

Les droites $(DE)$ et $(BC)$ sont parallèles. Ainsi, **$(DB)$ est perpendiculaire à $(DE)$**.

### Q15

*Question 4*

#### Solution

Le triangle ADE est rectangle en D puisque $(AD)$ est la droite $(DB)$. Le théorème de Pythagore donne

$$
DE = \sqrt{AE^2-AD^2}
$$

$$
DE = \sqrt{19{,}2^2-9{,}6^2}\,\mathrm{cm}
$$

Les côtés $[AD]$ et $[DE]$ forment une base et sa hauteur. L’aire du triangle vaut

$$
\mathcal A_{ADE} = \frac{AD\times DE}{2}
$$

$$
\mathcal A_{ADE} = \frac{9{,}6\sqrt{276{,}48}}{2}\,\mathrm{cm}^2
$$

$$
\boxed{\mathcal A_{ADE} \approx 80\,\mathrm{cm}^2}
$$

## Exercice 4 (15 points)

### Q16

*Partie A*

#### Solution

Après « avancer de 40 », il faut insérer les trois blocs suivants dans la boucle.

1. **Tourner à gauche de 40 degrés.**
2. **Avancer de 30.**
3. **Tourner à gauche de 140 degrés.**

Les deux virages successifs sont les suppléments des angles intérieurs de $140^\circ$ et de $40^\circ$ rencontrés par le lutin.

### Q17

*Partie B, question 1*

#### Solution

Le programme de l’élève B commence par le bloc « quand espace est pressé ». **Il faut appuyer sur la touche Espace.**

### Q18

*Partie B, question 2 a)*

#### Solution

**Figure 1.**

### Q19

*Partie B, question 2 b)*

#### Solution

**Figure 4.**

## Exercice 5 (25 points)

### Q20

*Question 1 a)*

#### Solution

Les décompositions en facteurs premiers sont

$$
\boxed{125 = 5^3}
$$

$$
\boxed{175 = 5^2\times7}
$$

### Q21

*Question 1 b)*

#### Solution

Le seul facteur premier commun est $5$, avec un exposant d’au plus $2$ dans un diviseur commun. **Les diviseurs communs sont 1, 5 et 25.**

### Q22

*Question 1 c)*

#### Solution

Le nombre de boîtes doit diviser 125 et 175, car chaque sorte de truffes est répartie équitablement et entièrement. Tout diviseur commun permet cette répartition. Le plus grand est 25, donc **le chocolatier peut réaliser au maximum 25 boîtes**.

### Q23

*Question 1 d)*

#### Solution

On divise le nombre de truffes de chaque sorte par 25.

$$
\frac{125}{25} = 5
$$

$$
\frac{175}{25} = 7
$$

**Chaque boîte contient 5 truffes au café et 7 truffes à la noix de coco.**

### Q24

*Question 2*

#### Solution

Le rayon $r$ d’une truffe est la moitié du diamètre.

$$
r = \frac{1{,}5}{2}\,\mathrm{cm}
$$

$$
r = 0{,}75\,\mathrm{cm}
$$

Le volume des douze truffes vaut

$$
V_{\mathrm{truffes}} = 12\times\frac{4}{3}\pi r^3
$$

$$
V_{\mathrm{truffes}} = 6{,}75\pi\,\mathrm{cm}^3
$$

$$
V_{\mathrm{truffes}} \approx 21{,}21\,\mathrm{cm}^3
$$

La pyramide de côté de base $c$ et de hauteur $h$ a pour volume

$$
V_A = \frac{c^2h}{3}
$$

$$
V_A = \frac{4{,}8^2\times 5}{3}\,\mathrm{cm}^3
$$

$$
V_A = 38{,}4\,\mathrm{cm}^3
$$

Le pavé droit de longueur $L$, de largeur $\ell$ et de hauteur $h$ a pour volume

$$
V_B = L\ell h
$$

$$
V_B = 5\times3{,}5\times3{,}5\,\mathrm{cm}^3
$$

$$
V_B = 61{,}25\,\mathrm{cm}^3
$$

Le volume libre vaut $V_{\text{boîte}}-V_{\mathrm{truffes}}$. Le volume occupé lui est supérieur exactement quand

$$
V_{\mathrm{truffes}} > \frac{V_{\text{boîte}}}{2}
$$

$$
\frac{V_A}{2} = 19{,}2\,\mathrm{cm}^3
$$

$$
\frac{V_B}{2} = 30{,}625\,\mathrm{cm}^3
$$

Les $21{,}21\,\mathrm{cm}^3$ de truffes environ dépassent la moitié du volume de la boîte A et restent en dessous de la moitié du volume de la boîte B.

**Le chocolatier doit choisir uniquement la boîte de type A.**

## Bilan

Les cinq exercices mobilisent la lecture d’une fonction et d’un tableau, les théorèmes de géométrie plane, le suivi d’une boucle Scratch et le calcul exact avant conversion ou arrondi.
