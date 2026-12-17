# DNB Générale — Mathématiques — Asie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aba416ffe5fdab7acf77b028bd2e1f0442d1db33#diff-1f4498344c36a2012642b65fe0c691094617527afada9a075356bc78502d6a98) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centre Asie (code 23GENMATAA1) : durée 2 h 00, 100 points, sujet de 7 pages constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Toutes les réponses doivent être justifiées, sauf indication contraire.

- **Exercice 1 (22 points)** — géométrie dans le plan : théorème de Pythagore, théorème de Thalès, aires d'un triangle et d'un trapèze, proportionnalité et budget (un centre de loisirs partage son espace extérieur triangulaire entre un potager et une zone de jeux) ;
- **Exercice 2 (18 points)** — questionnaire à choix multiple de 6 questions : probabilité, coefficient multiplicateur d'une augmentation de 25 %, transformation du plan, nature d'une fonction, conversion d'une année-lumière en mètres, trigonométrie dans un triangle rectangle ;
- **Exercice 3 (20 points)** — programme de calcul et fonction associée $f(x) = 10x^2$ (calcul littéral, antécédents lus sur un graphique, feuille de calcul, valeur exacte) ;
- **Exercice 4 (16 points)** — programmation par blocs avec un lutin (coordonnées après un script, construction d'un carré, tracé d'une figure à l'échelle 1 cm pour 20 pas, frises) ;
- **Exercice 5 (24 points)** — problème concret sur la vente de pots de glace (moyenne statistique, pourcentage et recette, volume d'une boule de glace, nombre de boules dans un bac de 10 L).

**24 questions** sont traitées ci-dessous, dans la numérotation de chaque exercice.

## Exercice 1 (22 points) — potager et zone de jeux

D'après l'énoncé et la figure : les points C, E et D sont alignés (dans cet ordre) et les points C, F et G sont alignés ; les droites (EF) et (DG) sont parallèles ; les droites (DG) et (CD) sont perpendiculaires ; $CE = 30$ m, $ED = 10$ m et $DG = 24$ m. Le triangle CDG est donc rectangle en D, E appartient au segment [CD], F appartient au segment [CG], et (EF) est parallèle à (DG).

### Q1
#### Solution
Les points C, E et D sont alignés avec E entre C et D, donc :

$$CD = CE + ED$$

$$CD = 30 + 10$$

$$\boxed{CD = 40\ \text{m}}$$

### Q2
#### Solution
Le triangle CDG est rectangle en D (car (DG) ⊥ (CD)). D'après le théorème de Pythagore :

$$CG^2 = CD^2 + DG^2$$

$$CG^2 = 40^2 + 24^2$$

$$CG^2 = 1600 + 576$$

$$CG^2 = 2176$$

$$CG = \sqrt{2176} = 8\sqrt{34}$$

$$CG \approx 46{,}6$$

$$\boxed{CG \approx 46{,}6\ \text{m}}$$

(arrondi au dixième de mètre près, comme demandé).

### Q3
#### Solution
Dans le triangle CDG, E ∈ [CD], F ∈ [CG] et (EF) ∥ (DG) : d'après le théorème de Thalès,

$$\frac{CE}{CD} = \frac{EF}{DG}$$

Or $CE = 30$ m et $CD = 40$ m (question 1), donc :

$$\frac{CE}{CD} = \frac{30}{40}$$

$$\frac{CE}{CD} = \frac{3}{4}$$

$$EF = DG \times \frac{CE}{CD}$$

$$EF = 24 \times \frac{3}{4}$$

$$\boxed{EF = 18\ \text{m}}$$

La clôture doit donc mesurer **18 m**.

### Q4
#### Solution
La zone de jeux est le triangle EFC. Comme (EF) ∥ (DG) et (DG) ⊥ (CD), la droite (EF) est perpendiculaire à (CD) ; le triangle EFC est donc rectangle en E. Son aire vaut :

$$\mathcal{A} = \frac{EC \times EF}{2}$$

$$\mathcal{A} = \frac{30 \times 18}{2}$$

$$\boxed{\mathcal{A} = 270\ \text{m}^2}$$

Chaque sac de 5 kg couvre environ 140 m² :

$$\frac{270}{140} \approx 1{,}93$$

Un seul sac ne suffit pas (140 m² < 270 m²) : il faut acheter **2 sacs**. Le budget à prévoir est :

$$2 \times 22{,}90 = 45{,}80$$

$$\boxed{\text{Budget} = 45{,}80\ \text{euros}}$$

### Q5
#### Solution
Le potager est le quadrilatère DEFG. Les droites (EF) et (DG) sont parallèles, et (ED) est perpendiculaire à ces deux droites (E et D appartiennent à (CD), perpendiculaire à (DG), et (EF) ∥ (DG)) : DEFG est un trapèze de bases EF et DG et de hauteur ED. Son aire vaut :

$$\mathcal{A}_{\text{potager}} = \frac{EF + DG}{2} \times ED$$

$$\mathcal{A}_{\text{potager}} = \frac{18 + 24}{2} \times 10$$

$$\mathcal{A}_{\text{potager}} = 21 \times 10$$

$$\mathcal{A}_{\text{potager}} = 210\ \text{m}^2$$

L'aire de la zone de jeux vaut 270 m² (question 4). Comme

$$210 < 270$$

**la directrice a tort** : la surface du potager (210 m²) est inférieure à celle de la zone de jeux (270 m²).

(Vérification : l'aire totale du triangle CDG vaut $\frac{CD \times DG}{2} = \frac{40 \times 24}{2} = 480$ m², et $210 + 270 = 480$ m².)

## Exercice 2 (18 points) — questionnaire à choix multiple

Aucune justification n'est demandée ; on indique néanmoins la raison de chaque réponse. Une seule réponse est exacte par question.

### Q1
#### Solution
Le sac contient $2 + 3 + 3 = 8$ billes, indiscernables au toucher donc équiprobables. La probabilité de tirer une bille rouge vaut :

$$P = \frac{2}{8}$$

$$P = \frac{1}{4}$$

**Réponse B.**

$$\boxed{P(\text{rouge}) = \frac{1}{4}}$$

### Q2
#### Solution
Augmenter un prix de 25 %, c'est le multiplier par :

$$1 + \frac{25}{100}$$

$$1 + \frac{25}{100} = 1{,}25$$

**Réponse A.**

$$\boxed{\text{Coefficient multiplicateur} = 1{,}25}$$

### Q3
#### Solution
Chaque sommet du triangle ② est sur la même demi-droite d'origine D que le sommet correspondant du triangle ①. Le côté vertical passe de 2 à 6 carreaux. Le rapport est donc positif et vaut $6/2 = 3$.

**Réponse C. Homothétie de centre D et de rapport 3.**

### Q4
#### Solution
$f(x) = -9 - 7x = -7x - 9$ s'écrit sous la forme $f(x) = ax + b$ avec $a = -7$ et $b = -9$ : c'est une **fonction affine**. Elle n'est pas linéaire car $f(0) = -9 \neq 0$.

**Réponse A.**

### Q5
#### Solution
Une année-lumière vaut environ 9 461 milliards de kilomètres, soit :

$$9\,461 \times 10^9\ \text{km} = 9{,}461 \times 10^{12}\ \text{km}$$

Comme $1$ km $= 10^3$ m :

$$9{,}461 \times 10^{12} \times 10^3 = 9{,}461 \times 10^{15}\ \text{m}$$

**Réponse A.**

$$\boxed{9{,}461 \times 10^{15}\ \text{m}}$$

### Q6
#### Solution
Dans le triangle ABC rectangle en A, l'hypoténuse [BC] mesure 5 cm. Le côté [AB] est adjacent à l'angle $\widehat{ABC}$ de 30°. On a donc

$$\cos 30^\circ = \frac{AB}{BC}$$

$$AB = BC \times \cos 30^\circ$$

$$AB = 5 \times \cos 30^\circ$$

**Réponse B.**

## Exercice 3 (20 points) — programme de calcul

Le programme de calcul : partir d'un nombre $x$ ; calculer son carré ; multiplier par 5 ; ajouter 4 ; multiplier par 2 ; enlever 8.

**Partie A**

### Q1
#### Solution
Pour $x = 3$, on déroule le programme étape par étape :

$$3^2 = 9$$

$$9 \times 5 = 45$$

$$45 + 4 = 49$$

$$49 \times 2 = 98$$

$$98 - 8 = 90$$

$$\boxed{\text{Résultat} = 90}$$

### Q2
#### Solution
Pour $x = 2$ : $2^2 = 4$, puis $4 \times 5 = 20$, $20 + 4 = 24$, $24 \times 2 = 48$, $48 - 8 = 40$.

Pour $x = -2$ : $(-2)^2 = 4$, et la suite des calculs est alors identique à la précédente, donc le résultat vaut aussi 40.

$$\boxed{\text{Les deux élèves obtiennent le même résultat : } 40}$$

Ils obtiennent le même résultat car le programme ne fait intervenir le nombre de départ que par son carré, et $(-2)^2 = 2^2$.

### Q3
#### Solution
Notons $R(x)$ le résultat du programme pour le nombre de départ $x$. En suivant les étapes :

$$R(x) = 2 \times (5x^2 + 4) - 8$$

$$R(x) = 10x^2 + 8 - 8$$

$$\boxed{R(x) = 10x^2}$$

**Partie B**

### Q4
#### Solution
$$\boxed{\text{Antécédents approchés de 30 : } -1{,}7 \text{ et } 1{,}7}$$

### Q5
#### Solution
a. `=10*A2^2`

b. Le nombre de départ est **1,73** (cellule A15).

### Q6
#### Solution
Le nombre positif cherché vérifie :

$$10x^2 = 30$$

$$x^2 = 3$$

Comme $x$ est positif :

$$\boxed{x = \sqrt{3}}$$

## Exercice 4 (16 points) — programmation par blocs

### Q1
#### Solution
Les coordonnées du lutin après l'initialisation sont $\boxed{(-220\,;\,0)}$.

### Q2
#### Solution
À la ligne 3, répéter **4** fois. À la ligne 5, tourner de **90°** dans le sens des aiguilles d'une montre.

### Q3
#### Solution
Tracer **5 cm vers la droite** (100 pas), puis **2,5 cm vers le bas** (50 pas). Fermer le rectangle en traçant 5 cm vers la gauche puis 2,5 cm vers le haut.

```text
          5 cm
┌──────────────────────┐
│                      │
│                      │
│                      │ 2,5 cm
│                      │
└──────────────────────┘
```

### Q4
#### Solution
a. Le script dessine la **frise 1**. Il répète trois fois le motif formé d'un carré suivi d'un rectangle.

b. Pour la **frise 2**, on trace d'abord les trois carrés, puis les trois rectangles.

```text
quand le drapeau vert est cliqué
initialisation
répéter 3 fois
    carré
    avancer de 50 pas
répéter 3 fois
    rectangle
    avancer de 100 pas
```

## Exercice 5 (24 points) — vente de glaces

### Q1
#### Solution
Nombre total de pots vendus sur les 8 semaines de juillet-août 2022 :

$$453 + 649 + 786 + 854 = 2742$$

$$860 + 1003 + 957 + 838 = 3658$$

$$2742 + 3658 = 6400$$

La période comporte 8 semaines, donc le nombre moyen de pots vendus par semaine vaut :

$$\frac{6400}{8} = 800$$

$$\boxed{\text{Moyenne} = 800\ \text{pots par semaine}}$$

### Q2
#### Solution
Parmi les 6400 pots vendus, 67 % sont des pots à une boule :

$$0{,}67 \times 6400 = 4288$$

Il reste donc :

$$6400 - 4288 = 2112$$

pots à deux boules. La recette totale vaut :

$$4288 \times 2{,}80 = 12\,006{,}40$$

$$2112 \times 3{,}50 = 7392$$

$$12\,006{,}40 + 7392 = 19\,398{,}40$$

$$\boxed{\text{Recette totale} = 19\,398{,}40\ \text{euros}}$$

### Q3
#### Solution
a. La cuillère a un diamètre de 4,2 cm, donc chaque boule de glace a un rayon de :

$$r = \frac{4{,}2}{2} = 2{,}1\ \text{cm}$$

Son volume vaut :

$$V = \frac{4}{3} \pi r^3$$

$$V = \frac{4}{3} \pi \times 2{,}1^3$$

$$V = \frac{4}{3} \pi \times 9{,}261$$

$$V = 12{,}348\,\pi$$

$$V \approx 38{,}8$$

$$\boxed{V \approx 39\ \text{cm}^3}$$

b. Un bac contient 10 L de glace, soit :

$$10\ \text{L} = 10\ \text{dm}^3 = 10\,000\ \text{cm}^3$$

En gardant le volume exact d'une boule, on obtient

$$\frac{10\,000}{12{,}348\,\pi} \approx 257{,}78$$

On ne compte que les boules entières, soit

$$\boxed{257\ \text{boules au maximum}}$$

En effet, 257 boules occupent environ $9\,969{,}64$ cm³ et 258 boules environ $10\,008{,}44$ cm³, ce qui dépasse les $10\,000$ cm³ du bac.

## Bilan

- **Exercice 1** : alignement → $CD = CE + ED = 40$ m ; Pythagore dans le triangle CDG rectangle en D → $CG = \sqrt{2176} = 8\sqrt{34} \approx 46{,}6$ m ; théorème de Thalès ($(EF) \parallel (DG)$ dans le triangle CDG) → $EF = 24 \times \frac{30}{40} = 18$ m ; zone de jeux = triangle rectangle en E, aire 270 m² → $\frac{270}{140} \approx 1{,}93$ donc 2 sacs de graines → 45,80 € ; potager = trapèze de bases 18 m et 24 m, de hauteur 10 m → 210 m² < 270 m², la directrice a tort (cohérence : $210 + 270 = 480$ m² = aire du triangle CDG).
- **Exercice 2 (QCM)** : probabilité $\frac{2}{8} = \frac{1}{4}$ (réponse B) ; augmenter de 25 % → multiplier par 1,25 (A) ; homothétie de centre D et de rapport 3 (C) ; $f(x) = -7x - 9$ est affine non linéaire (A) ; une année-lumière ≈ $9{,}461 \times 10^{15}$ m (A) ; $AB = 5 \cos 30^\circ$ (B).
- **Exercice 3** : le programme donne $R(x) = 2(5x^2 + 4) - 8 = 10x^2$ ; pour 3 → 90 ; pour 2 et −2 → 40 (même carré) ; antécédents de 30 : lecture graphique $\approx \pm 1{,}7$, valeur exacte de l'antécédent positif $x = \sqrt{3}$ ; feuille de calcul `=10*A2^2`, résultat le plus proche de 30 pour $x = 1{,}73$ (29,929 contre 30,276 pour 1,74).
- **Exercice 4** — Après l'initialisation, le lutin est en $(-220\,;\,0)$. Le carré demande 4 répétitions en tournant de 90° à chaque fois. Le rectangle mesure 5 cm sur 2,5 cm. Le script donne la frise 1. Pour la frise 2, tracer trois carrés puis trois rectangles.
- **Exercice 5** : moyenne = $\frac{6400}{8} = 800$ pots/semaine ; 67 % de 6400 = 4288 pots à 1 boule (2,80 €) et 2112 pots à 2 boules (3,50 €) → recette 19 398,40 € ; volume d'une boule de rayon 2,1 cm : $V = \frac{4}{3}\pi r^3 = 12{,}348\pi \approx 38{,}8 \approx 39$ cm³ ; un bac de 10 L = 10 000 cm³ contient au maximum 257 boules.
