# CCINP TSI — Maths 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI (Concours Communs Polytechniques, session 2017) : durée 4 heures (mardi 2 mai, 14 h – 18 h), calculatrices interdites. Le sujet comporte **deux problèmes indépendants**, pour **46 questions** au total ; le problème 1 nécessite le document-réponse (feuille de papier millimétré), à rendre avec la copie.

- **Problème 1 (Q1 à Q20)** — Étude d'une courbe paramétrée : $M(t) = (f(t), g(t))$ avec $f(t) = \frac{t^2}{1-t^2}$ et $g(t) = \frac{t^3}{1-t^2}$. Ensembles de définition, parité, limites et équivalents, dérivées et tableaux de variations, développements limités et vecteurs tangents, asymptotes (verticale et oblique), puis tracé de la courbe.
- **Problème 2 (Q21 à Q46)** — Marche aléatoire sur un graphe (algorithme PageRank) : matrice de transition d'un graphe à 4 pages et récurrence $U_{n+1} = T_4 U_n$ ; puis, sur un graphe à 3 pages, étude du polynôme $S(X) = 4X^3 - 3X - 1$, division euclidienne de $X^n$ par $S$, réduction de $T_3$ et calcul de $T_3^n$, limites des probabilités, classement des pages par popularité (vecteur propre de $T_3$).

Notions mobilisées : calcul différentiel (dérivation de quotients, développements limités, asymptotes, tracé de courbe) ; algèbre et matriciel (matrices de transition, produit matriciel, polynômes, division euclidienne dans $\mathbb{R}[X]$, polynôme caractéristique, valeurs et sous-espaces propres, diagonalisabilité, théorème de Cayley–Hamilton) ; suites (limites, croissance comparée) ; probabilités discrètes (probabilités conditionnelles, formule des probabilités totales).

## Problème 1 — Étude d'une courbe

On considère $f(t) = \frac{t^2}{1-t^2}$, $g(t) = \frac{t^3}{1-t^2}$, $M(t) = (f(t), g(t))$ et $\mathcal{C} = \{M(t) \mid t \in \mathbb{R} \setminus \{-1, 1\}\}$.

### Partie I — Deux fonctions

### Q1

#### Solution

$f$ et $g$ sont des fractions rationnelles, définies lorsque le dénominateur est non nul :

$$1 - t^2 \neq 0 \iff t \neq \pm 1.$$

$$\boxed{\mathcal{D}_f = \mathcal{D}_g = \mathbb{R} \setminus \{-1, 1\} = \left]-\infty, -1\right[ \cup \left]-1, 1\right[ \cup \left]1, +\infty\right[.}$$

### Q2

#### Solution

$$f(\sqrt{3}) = \frac{(\sqrt{3})^2}{1 - (\sqrt{3})^2} = \frac{3}{1 - 3} = -\frac{3}{2},$$

$$g(\sqrt{3}) = \frac{(\sqrt{3})^3}{1 - 3} = \frac{3\sqrt{3}}{-2} = -\frac{3\sqrt{3}}{2}.$$

$$\boxed{f(\sqrt{3}) = -\frac{3}{2}, \qquad g(\sqrt{3}) = -\frac{3\sqrt{3}}{2} \simeq -2{,}60.}$$

### Q3

#### Solution

Pour tout $t \in \mathcal{D}_f$ :

$$f(-t) = \frac{(-t)^2}{1 - (-t)^2} = \frac{t^2}{1 - t^2} = f(t),$$

donc $f$ est **paire**. De même :

$$g(-t) = \frac{(-t)^3}{1 - (-t)^2} = -\frac{t^3}{1 - t^2} = -g(t),$$

donc $g$ est **impaire**.

On en déduit que $M(-t) = (f(-t), g(-t)) = (f(t), -g(t))$ : **$M(-t)$ est le symétrique de $M(t)$ par rapport à l'axe des abscisses $(Ox)$**. La courbe $\mathcal{C}$ admet donc $(Ox)$ comme axe de symétrie.

### Q4

#### Solution

Quand $t \to +\infty$, en mettant en facteur les puissances dominantes :

$$f(t) = \frac{t^2}{1 - t^2} = \frac{t^2}{-t^2\left(1 - \frac{1}{t^2}\right)} = -\frac{1}{1 - \frac{1}{t^2}} \sim -1,$$

$$g(t) = \frac{t^3}{1 - t^2} = \frac{t^3}{-t^2\left(1 - \frac{1}{t^2}\right)} = -\frac{t}{1 - \frac{1}{t^2}} \sim -t.$$

Comme $\frac{1}{1 - 1/t^2} \to 1$ :

$$\boxed{f(t) \sim -1 \text{ et } g(t) \sim -t \quad (t \to +\infty), \qquad \lim_{t \to +\infty} f(t) = -1, \qquad \lim_{t \to +\infty} g(t) = -\infty.}$$

### Q5

#### Solution

Au voisinage de $t = 1$, les numérateurs $t^2$ et $t^3$ tendent vers $1 > 0$, et $1 - t^2 = (1-t)(1+t)$ change de signe en $1$ puisque $1 + t > 0$ :

- si $t \to 1^-$, alors $1 - t^2 \to 0^+$, donc $f(t) \to +\infty$ et $g(t) \to +\infty$ ;
- si $t \to 1^+$, alors $1 - t^2 \to 0^-$, donc $f(t) \to -\infty$ et $g(t) \to -\infty$.

$$\boxed{\lim_{t \to 1^-} f(t) = +\infty, \quad \lim_{t \to 1^+} f(t) = -\infty, \quad \lim_{t \to 1^-} g(t) = +\infty, \quad \lim_{t \to 1^+} g(t) = -\infty.}$$

### Q6

#### Solution

Sur $[0,1[ \cup ]1,+\infty[$, le dénominateur $1 - t^2$ ne s'annule pas : $f$ et $g$, quotients de polynômes dont le dénominateur ne s'annule pas, y sont dérivables.

Par la formule $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$, avec $u(t) = t^2$, $v(t) = 1 - t^2$, $v'(t) = -2t$ :

$$f'(t) = \frac{2t(1 - t^2) - t^2(-2t)}{(1-t^2)^2} = \frac{2t - 2t^3 + 2t^3}{(1-t^2)^2} = \frac{2t}{(1-t^2)^2}.$$

Avec $u(t) = t^3$, $u'(t) = 3t^2$ :

$$g'(t) = \frac{3t^2(1 - t^2) - t^3(-2t)}{(1-t^2)^2} = \frac{3t^2 - 3t^4 + 2t^4}{(1-t^2)^2} = \frac{t^2(3 - t^2)}{(1-t^2)^2}.$$

$$\boxed{f'(t) = \frac{2t}{(1-t^2)^2}, \qquad g'(t) = \frac{t^2(3 - t^2)}{(1-t^2)^2}.}$$

### Q7

#### Solution

Sur $[0,1[ \cup ]1,+\infty[$ :

- $f'(t) = \frac{2t}{(1-t^2)^2} \geq 0$, avec $f'(t) = 0$ seulement en $t = 0$ : **$f$ est strictement croissante** sur $[0,1[$ et sur $]1,+\infty[$ ;
- $g'(t) = \frac{t^2(3-t^2)}{(1-t^2)^2}$ a le signe de $3 - t^2$ : $g'(t) \geq 0$ sur $]1, \sqrt{3}]$ et $g'(t) \leq 0$ sur $[\sqrt{3}, +\infty[$ ; $g$ est strictement croissante sur $[0, \sqrt{3}]$ (au sens large sur les intervalles adjacents à 1) et strictement décroissante sur $[\sqrt{3}, +\infty[$.

Tableaux de variations, avec les limites des Q4–Q5 et les valeurs de Q2 :

```text
     t    0                     1                        +∞
          |                     ||                       |
 f'(t)   0        +            |           +            |
          |                     ||                       |
 f(t)    0      ↗             +∞|| −∞      ↗            −1
```

```text
     t    0                     1           √3             +∞
          |                     ||                         |
 g'(t)   0        +            |          +    0    −       |
          |                     ||                         |
 g(t)    0      ↗             +∞|| −∞    ↗ −3√3/2 ↘       −∞
```

En résumé : $f$ croît de $0$ à $+\infty$ sur $[0,1[$, puis de $-\infty$ à $-1$ (par valeurs $< -1$) sur $]1,+\infty[$ ; $g$ croît de $0$ à $+\infty$ sur $[0,1[$, puis de $-\infty$ à $-\frac{3\sqrt{3}}{2}$ (maximum atteint en $t = \sqrt{3}$, avec $g(\sqrt{3}) = -\frac{3\sqrt{3}}{2} \simeq -2{,}60$) et redescend vers $-\infty$ sur $]1,+\infty[$.

### Partie II — Tangente à l'origine et au point M(√3)

### Q8

#### Solution

Le développement limité usuel à l'ordre 1 en 0 est :

$$\boxed{\frac{1}{1-u} = 1 + u + o(u) \quad (u \to 0).}$$

### Q9

#### Solution

En posant $u = t^2$ (qui tend vers 0 quand $t \to 0$) dans le DL $\frac{1}{1-u} = 1 + u + u^2 + o(u^2)$ :

$$f(t) = t^2 \times \frac{1}{1-t^2} = t^2\left(1 + t^2 + t^4 + o(t^4)\right) = t^2 + t^4 + o(t^4),$$

$$g(t) = t^3 \times \frac{1}{1-t^2} = t^3\left(1 + t^2 + o(t^2)\right) = t^3 + t^5 + o(t^5).$$

À l'ordre 3 en 0 :

$$\boxed{f(t) = t^2 + o(t^3), \qquad g(t) = t^3 + o(t^3) \quad (t \to 0).}$$

### Q10

#### Solution

**Théorème utilisé** : unicité du développement limité (formule de Taylor–Young) — si $f$ est deux fois dérivable en 0, alors $f(t) = f(0) + f'(0)\,t + \frac{f''(0)}{2}t^2 + o(t^2)$.

D'après Q9, $f(t) = t^2 + o(t^3) = 0 + 0 \cdot t + 1 \cdot t^2 + o(t^2)$. Par unicité du DL à l'ordre 2 :

$$\frac{f''(0)}{2} = 1 \implies \boxed{f''(0) = 2.}$$

De même, $g(t) = t^3 + o(t^3) = 0 + 0 \cdot t + 0 \cdot t^2 + o(t^2)$, donc par unicité :

$$\frac{g''(0)}{2} = 0 \implies \boxed{g''(0) = 0.}$$

### Q11

#### Solution

On a $M(0) = (f(0), g(0)) = (0,0) = O$. D'après Q9 :

$$M(t) - M(0) = (t^2 + o(t^3),\, t^3 + o(t^3)) = t^2\big(1 + o(t),\, t + o(t)\big),$$

donc la direction de la sécante $(OM(t))$ tend vers celle du vecteur $(1, 0)$ quand $t \to 0$ (car $\frac{t^3 + o(t^3)}{t^2 + o(t^3)} \to 0$). C'est cohérent avec $M''(0) = (f''(0), g''(0)) = (2, 0)$ (Q10).

$$\boxed{\text{Un vecteur tangent à } \mathcal{C} \text{ en l'origine est } (1, 0) \text{ : tangente horizontale en } O.}$$

(La courbe présente en $O$ un point de rebroussement, dirigé vers la droite.)

### Q12

#### Solution

Un vecteur tangent à $\mathcal{C}$ au point $M(t_0)$ est $M'(t_0) = (f'(t_0), g'(t_0))$ lorsque ce vecteur est non nul. D'après Q6 :

$$f'(\sqrt{3}) = \frac{2\sqrt{3}}{(1-3)^2} = \frac{2\sqrt{3}}{4} = \frac{\sqrt{3}}{2}, \qquad g'(\sqrt{3}) = \frac{3(3-3)}{(1-3)^2} = 0.$$

$$\boxed{\text{Un vecteur tangent à } \mathcal{C} \text{ en } M(\sqrt{3}) = \left(-\frac{3}{2}, -\frac{3\sqrt{3}}{2}\right) \text{ est } \left(\frac{\sqrt{3}}{2}, 0\right), \text{ soit } (1, 0).}$$

La tangente en $M(\sqrt{3})$ est horizontale (ce qui correspond au maximum de $g$ vu en Q7).

### Partie III — Asymptotes

### Q13

#### Solution

Quand $t \to +\infty$, l'abscisse $f(t)$ de $M(t)$ tend vers $-1$ tandis que son ordonnée $g(t)$ tend vers $-\infty$ : les points de $\mathcal{C}$ s'éloignent indéfiniment vers le bas tout en se rapprochant de la droite verticale d'équation $x = -1$.

**La droite $x = -1$ est asymptote verticale à $\mathcal{C}$ au voisinage de $+\infty$.** Allure au voisinage de $+\infty$ (à reproduire sur la copie) :

```text
        y
        |
        |      x = -1
        |        |
        |        |   C s'enfuit vers le bas
        |        |  /
        |        | /
        |        |/   ← branche t → +∞, x → -1⁺, y → -∞
        +--------+------------
        O        |
```

### Q14

#### Solution

$N(t)$ est le point de $D : y = x - \frac{1}{2}$ d'abscisse $f(t)$, donc son ordonnée est :

$$\boxed{y_N(t) = f(t) - \frac{1}{2}.}$$

### Q15

#### Solution

$P(t) = -2t^2 + t + 1$. Le discriminant de $2t^2 - t - 1$ (même racines) vaut $\Delta = 1 + 8 = 9$, d'où les racines $t = \frac{1 \pm 3}{4}$, c'est-à-dire $1$ et $-\frac{1}{2}$. En factorisant par $-2$ :

$$\boxed{P(t) = -2(t - 1)\left(t + \frac{1}{2}\right) = (1 - t)(2t + 1).}$$

### Q16

#### Solution

Pour $t \in [0,1[ \cup ]1,+\infty[$, on réduit $g - f$ au même dénominateur :

$$g(t) - f(t) = \frac{t^3 - t^2}{1 - t^2} = \frac{t^2(t-1)}{(1-t)(1+t)} = -\frac{t^2}{1+t}.$$

Donc :

$$\delta(t) = g(t) - f(t) + \frac{1}{2} = -\frac{t^2}{1+t} + \frac{1}{2} = \frac{-2t^2 + (1+t)}{2(1+t)} = \frac{-2t^2 + t + 1}{2(t+1)}.$$

$$\boxed{\delta(t) = \frac{P(t)}{2(t+1)} \quad \text{pour tout } t \in [0,1[ \cup ]1,+\infty[.}$$

### Q17

#### Solution

Au voisinage de $t = 1$ : $2(t+1) > 0$ et $2t + 1 > 0$, donc d'après Q15 et Q16 :

$$\operatorname{signe}(\delta(t)) = \operatorname{signe}(P(t)) = \operatorname{signe}(1 - t).$$

$$\boxed{\delta(t) > 0 \text{ pour } t < 1 \text{ assez proche de } 1, \qquad \delta(t) < 0 \text{ pour } t > 1 \text{ assez proche de } 1.}$$

### Q18

#### Solution

D'après Q16, $\delta$ est continue en $1$ (le dénominateur $2(t+1)$ ne s'annule pas en 1) :

$$\lim_{t \to 1} \big(g(t) - y_N(t)\big) = \lim_{t \to 1} \delta(t) = \frac{P(1)}{2 \times 2} = \frac{0}{4} = 0.$$

$$\boxed{\lim_{t \to 1} \big(g(t) - y_N(t)\big) = 0.}$$

Interprétation : au voisinage de $t = 1$, la distance algébrique entre $M(t)$ et $N(t)$ tend vers 0 tandis que $f(t) \to \pm\infty$ : **la droite $D$ est asymptote oblique à $\mathcal{C}$ en $t = 1$**. D'après Q17, la branche $t \to 1^-$ est située au-dessus de $D$ ($\delta > 0$) et la branche $t \to 1^+$ en dessous ($\delta < 0$). Allure au voisinage de $t = 1$ (à reproduire sur la copie) :

```text
                     D : y = x - 1/2
                  /          |
   branche      /   branche  |
   t → 1⁻    ↗    t → 1⁺    |   (x → +∞, y → +∞ au-dessus de D)
   (au-dessus)              |   (x → -∞, y → -∞ en dessous de D)
```

### Partie IV — Tracé de la courbe

### Q19

#### Solution

Le tracé se fait sur le document-réponse (papier millimétré), à l'échelle 2 cm pour 1 unité sur chaque axe, avec $\sqrt{3} \simeq 1{,}73$. Les éléments à faire apparaître, tous obtenus dans les questions précédentes, sont :

- la droite $D : y = x - \frac{1}{2}$ (elle passe par $(0, -\frac{1}{2})$ et $(\frac{1}{2}, 0)$) ;
- la droite verticale $x = -1$ (asymptote verticale en $+\infty$, Q13) ;
- la tangente horizontale en $O$ (Q11) : $\mathcal{C}_1$ part de $O$ avec un point de rebroussement dirigé vers la droite ;
- la tangente horizontale en $M(\sqrt{3}) = \left(-\frac{3}{2}, -\frac{3\sqrt{3}}{2}\right) \simeq (-1{,}5\,;\,-2{,}6)$ (Q12) ;
- la branche $t \in [0,1[$ : de $O = (0,0)$, $f$ et $g$ croissent vers $+\infty$ (Q7), la branche monte vers le haut à droite, au-dessus de $D$ puisque $\delta(t) = \frac{(1-t)(2t+1)}{2(t+1)} > 0$ sur $[0,1[$, et s'en rapproche en s'enfuyant vers $(+\infty, +\infty)$ (Q18) ;
- la branche $t \in ]1,+\infty[$ : partie de $(-\infty, -\infty)$ en dessous de $D$ ($\delta < 0$), elle passe par $M(\sqrt{3})$ où la tangente est horizontale, puis s'infléchit et longe la droite $x = -1$ en plongeant vers $(-1, -\infty)$ (Q13).

Allure d'ensemble de $\mathcal{C}_1 = \{M(t) \mid t \in [0,1[ \cup ]1,+\infty[\}$ :

```text
              y
              |        branche t ∈ [0,1[ : monte vers (+∞,+∞)
              |       /   au-dessus de D
              |      /
        D    |     /        x = -1
      - - - + - -/- - - - - | - -   ← asymptote verticale
           /|   /          |
          / |  /           |
    -----O--+-M(√3)--------|----  M(√3) ≈ (-1,5 ; -2,6), tangente horizontale
        /  |   ↘           |
       /   |     branche    |
          |     t ∈ ]1,+∞[ : de (-∞,-∞) sous D, passe par M(√3),
          |     puis longe x = -1 vers (-1,-∞)
```

### Q20

#### Solution

D'après Q3, $M(-t)$ est le symétrique de $M(t)$ par rapport à $(Ox)$. Lorsque $t$ parcourt $[0,1[ \cup ]1,+\infty[$, $-t$ parcourt $]-\infty,-1[ \cup ]-1, 0]$. Donc :

$$\boxed{\mathcal{C}_2 = \{M(t) \mid t \in \left]-\infty,-1\right[ \cup \left]-1, 0\right]\} \text{ est le symétrique de } \mathcal{C}_1 \text{ par rapport à } (Ox).}$$

Pour compléter le tracé : on reporte le symétrique de chaque point de $\mathcal{C}_1$ par rapport à l'axe des abscisses (en couleur différente ou en pointillés) — la courbe complète $\mathcal{C}$ est symétrique de $(Ox)$, avec la même droite $D$ et la même asymptote verticale $x = -1$ comme asymptotes oblique (en $t = 1$) et verticale (en $t = +\infty$).

## Problème 2 — Marche aléatoire sur le net

### Partie I — Un premier exemple

Rappel de lecture : $t_{i,j}$ est la probabilité d'aller de la page $j$ (à l'instant $n$) vers la page $i$ (à l'instant $n+1$) ; ainsi **la colonne $j$ de la matrice de transition décrit les liens sortants de la page $j$**.

### Q21

#### Solution

Règle de remplissage : si la page $j$ possède $d(j)$ liens sortants, chaque lien a la probabilité $\frac{1}{d(j)}$ (équiprobabilité), et $t_{j,j} = 0$ (pas de lien d'une page vers elle-même) :

$$t_{i,j} = \begin{cases} \frac{1}{d(j)} & \text{si la page } j \text{ pointe vers la page } i, \\ 0 & \text{sinon.} \end{cases}$$

Valeurs déductibles de l'énoncé et du patron imprimé de $T_4$ :

- la page 1 pointe sur les pages 2, 3 et 4 (trois liens) : $t_{1,1} = 0$ et $t_{2,1} = t_{3,1} = t_{4,1} = \frac{1}{3}$ ;
- la page 3 ne possède qu'un seul lien, vers la page 1 : $t_{1,3} = 1$ ;
- le patron donne $t_{3,2} = \frac{1}{2}$ (la page 2 pointe vers la page 3) ;
- $t_{2,2} = t_{3,3} = t_{4,4} = 0$.

Les autres coefficients ($t_{1,2}$, $t_{1,4}$, $t_{2,3}$, $t_{2,4}$, $t_{3,4}$, $t_{4,2}$, $t_{4,3}$) se lisent sur le graphe de la figure 1, qui est une image non lisible dans la version texte du sujet : ils vérifient $t_{i,i} = 0$ et, d'après Q22, chaque colonne somme à 1. La matrice a donc la forme :

$$T_4 = \begin{pmatrix} 0 & t_{1,2} & 1 & t_{1,4} \\ \frac{1}{3} & 0 & t_{2,3} & t_{2,4} \\ \frac{1}{3} & \frac{1}{2} & 0 & t_{3,4} \\ \frac{1}{3} & t_{4,2} & t_{4,3} & 0 \end{pmatrix},$$

où chaque colonne somme à 1.

### Q22

#### Solution

Soit $j \in \{1,2,3,4\}$. Sachant que l'internaute est sur la page $j$ à l'instant $n$, il suit exactement l'un des liens sortants de cette page : les événements « aller de $j$ vers $i$ », pour $i$ parcourant les pages pointées par $j$, forment un système complet d'événements (disjoints, de probabilités $t_{i,j}$). La somme de leurs probabilités vaut donc 1 :

$$\boxed{\sum_{i=1}^{4} t_{i,j} = 1 \quad \text{pour tout } j \in \{1,2,3,4\}.}$$

(Les termes $t_{i,j}$ nuls, en particulier $t_{j,j}$, ne changent pas la somme.)

### Q23

#### Solution

**Théorème utilisé** : formule des probabilités totales. Les événements $A_n(j)$ (« être sur la page $j$ à l'instant $n$ »), $j \in \{1,2,3,4\}$, forment un système complet d'événements (l'internaute est sur exactement une page à l'instant $n$) et sont de probabilité non nulle par hypothèse. Alors :

$$p_{n+1}(1) = \mathbb{P}(A_{n+1}(1)) = \sum_{j=1}^{4} \mathbb{P}\big(A_n(j) \cap A_{n+1}(1)\big) = \sum_{j=1}^{4} \mathbb{P}(A_n(j))\, \mathbb{P}_{A_n(j)}\big(A_{n+1}(1)\big).$$

Or $\mathbb{P}(A_n(j)) = p_n(j)$ et $\mathbb{P}_{A_n(j)}(A_{n+1}(1)) = t_{1,j}$ (probabilité d'aller de $j$ vers 1), d'où :

$$\boxed{p_{n+1}(1) = t_{1,1}\,p_n(1) + t_{1,2}\,p_n(2) + t_{1,3}\,p_n(3) + t_{1,4}\,p_n(4).}$$

### Q24

#### Solution

Par le même raisonnement (formule des probabilités totales) :

$$\boxed{p_{n+1}(2) = t_{2,1}\,p_n(1) + t_{2,2}\,p_n(2) + t_{2,3}\,p_n(3) + t_{2,4}\,p_n(4),}$$

$$\boxed{p_{n+1}(3) = t_{3,1}\,p_n(1) + t_{3,2}\,p_n(2) + t_{3,3}\,p_n(3) + t_{3,4}\,p_n(4),}$$

$$\boxed{p_{n+1}(4) = t_{4,1}\,p_n(1) + t_{4,2}\,p_n(2) + t_{4,3}\,p_n(3) + t_{4,4}\,p_n(4).}$$

### Q25

#### Solution

D'après Q23–Q24, pour chaque $i \in \{1,2,3,4\}$ :

$$p_{n+1}(i) = \sum_{j=1}^{4} t_{i,j}\, p_n(j) = (T_4 U_n)_i,$$

puisque le coefficient $(i,j)$ de $T_4$ est $t_{i,j}$ et $U_n$ a pour coordonnées les $p_n(j)$. Donc :

$$\boxed{U_{n+1} = T_4\, U_n \quad \text{pour tout } n \in \mathbb{N}.}$$

### Q26

#### Solution

Par récurrence immédiate à partir de Q25 : au rang 0, $U_1 = T_4 U_0$ ; si $U_n = T_4^n U_0$, alors $U_{n+1} = T_4 U_n = T_4 \cdot T_4^n U_0 = T_4^{n+1} U_0$. Donc :

$$\boxed{U_n = T_4^{\,n} U_0 \quad \text{pour tout } n \in \mathbb{N}.}$$

### Partie II — Étude d'un polynôme et de trois suites

On note $S(X) = 4X^3 - 3X - 1 \in \mathbb{R}[X]$.

### Q27

#### Solution

$S(1) = 4 - 3 - 1 = 0$ : $\lambda = 1$ est racine. $S'(X) = 12X^2 - 3$, donc $S'(1) = 9 \neq 0$ : **$\lambda = 1$ est racine simple**.

$S\left(-\frac{1}{2}\right) = 4\left(-\frac{1}{8}\right) - 3\left(-\frac{1}{2}\right) - 1 = -\frac{1}{2} + \frac{3}{2} - 1 = 0$ : $\mu = -\frac{1}{2}$ est racine. De plus $S'\left(-\frac{1}{2}\right) = 12 \times \frac{1}{4} - 3 = 0$ et $S''(X) = 24X$ donne $S''\left(-\frac{1}{2}\right) = -12 \neq 0$ : **$\mu = -\frac{1}{2}$ est racine double**.

On peut vérifier la factorisation :

$$\boxed{S(X) = 4(X - 1)\left(X + \frac{1}{2}\right)^2.}$$

### Q28

#### Solution

**Théorème utilisé** : division euclidienne dans $\mathbb{R}[X]$. Le polynôme $S$ est non nul de degré 3, donc pour tout $n \in \mathbb{N}$ il existe un unique couple $(Q, R) \in \mathbb{R}[X]^2$ tel que $X^n = S(X)Q(X) + R(X)$ avec $\deg R < 3$. Le reste $R$ s'écrit de manière unique $R(X) = \alpha_n X^2 + \beta_n X + \gamma_n$ avec $(\alpha_n, \beta_n, \gamma_n) \in \mathbb{R}^3$ :

$$\boxed{X^n = S(X)Q(X) + \alpha_n X^2 + \beta_n X + \gamma_n.}$$

### Q29

#### Solution

En remplaçant $X$ par $\lambda = 1$ dans (1), comme $S(1) = 0$ et $1^n = 1$ :

$$\boxed{\alpha_n + \beta_n + \gamma_n = 1.}$$

En remplaçant $X$ par $\mu = -\frac{1}{2}$, comme $S(\mu) = 0$ :

$$\left(-\frac{1}{2}\right)^n = \alpha_n \cdot \frac{1}{4} - \beta_n \cdot \frac{1}{2} + \gamma_n,$$

$$\boxed{\frac{\alpha_n}{4} - \frac{\beta_n}{2} + \gamma_n = \left(-\frac{1}{2}\right)^n.}$$

### Q30

#### Solution

En dérivant l'égalité (1) (valable dans $\mathbb{R}[X]$, donc terme à terme) :

$$n X^{n-1} = S'(X)Q(X) + S(X)Q'(X) + 2\alpha_n X + \beta_n.$$

En remplaçant $X$ par $\mu = -\frac{1}{2}$, comme $S(\mu) = 0$ et $S'(\mu) = 0$ (racine double, Q27) :

$$n\left(-\frac{1}{2}\right)^{n-1} = 2\alpha_n\left(-\frac{1}{2}\right) + \beta_n,$$

$$\boxed{-\alpha_n + \beta_n = n\left(-\frac{1}{2}\right)^{n-1}.}$$

### Q31

#### Solution

Les formules admises (solution du système des Q29–Q30) s'écrivent :

$$\alpha_n = \frac{1}{9}\left(4 - 4\left(-\frac{1}{2}\right)^n - 6n\left(-\frac{1}{2}\right)^{n-1}\right),$$

$$\beta_n = \frac{1}{9}\left(4 - 4\left(-\frac{1}{2}\right)^n + 3n\left(-\frac{1}{2}\right)^{n-1}\right),$$

$$\gamma_n = \frac{1}{9}\left(1 + 8\left(-\frac{1}{2}\right)^n + 3n\left(-\frac{1}{2}\right)^{n-1}\right).$$

Comme $\left|-\frac{1}{2}\right| = \frac{1}{2} < 1$, on a $\left(-\frac{1}{2}\right)^n \to 0$ et, par croissance comparée, $n\left(-\frac{1}{2}\right)^{n-1} \to 0$. Donc $\alpha_n$ est bornée (elle converge), et :

$$\frac{n - \alpha_n}{2} = \frac{n}{2} - \frac{\alpha_n}{2} \xrightarrow[n \to +\infty]{} \boxed{+\infty.}$$

Les trois suites convergent et :

$$\boxed{\lim_{n \to +\infty} \alpha_n = \frac{4}{9}, \qquad \lim_{n \to +\infty} \beta_n = \frac{4}{9}, \qquad \lim_{n \to +\infty} \gamma_n = \frac{1}{9}.}$$

### Partie III — Un deuxième exemple

On considère la matrice de transition (les colonnes décrivent les liens sortants de chaque page) :

$$T_3 = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ 0 & 0 & \frac{1}{2} \\ 1 & \frac{1}{2} & 0 \end{pmatrix}.$$

### Q32

#### Solution

La colonne $j$ de $T_3$ donne les liens sortants de la page $j$ : la page 1 ne pointe que vers la page 3 (avec probabilité 1) ; la page 2 pointe vers les pages 1 et 3 (probabilité $\frac{1}{2}$ chacune) ; la page 3 pointe vers les pages 1 et 2 (probabilité $\frac{1}{2}$ chacune). Le graphe est donc :

```text
Arêtes :  1 ──> 3
          2 ──> 1   et   2 ──> 3
          3 ──> 1   et   3 ──> 2

   1 ────────────> 3
   ▲               │ ▲
   │               │ │
   └──── 2 ────────┼─┘
        │  └───────┘
        └──────────> (2 → 3)
```

### Q33

#### Solution

$$\chi_{T_3}(X) = \det(X I_3 - T_3) = \det\begin{pmatrix} X & -\frac{1}{2} & -\frac{1}{2} \\ 0 & X & -\frac{1}{2} \\ -1 & -\frac{1}{2} & X \end{pmatrix}.$$

En développant selon la première colonne :

$$\begin{aligned}
\chi_{T_3}(X) &= X\left(X^2 - \frac{1}{4}\right) - 0 + (-1)\left(\frac{1}{4} + \frac{X}{2}\right) \\
&= X^3 - \frac{X}{4} - \frac{1}{4} - \frac{X}{2} \\
&= X^3 - \frac{3}{4}X - \frac{1}{4}.
\end{aligned}$$

Or $\frac{S(X)}{4} = X^3 - \frac{3}{4}X - \frac{1}{4}$ :

$$\boxed{\chi_{T_3}(X) = \frac{S(X)}{4}.}$$

### Q34

#### Solution

Les valeurs propres de $T_3$ sont les racines de $\chi_{T_3} = \frac{S}{4}$, donc celles de $S$ (Q27) :

$$\boxed{\operatorname{Sp}(T_3) = \left\{1, -\frac{1}{2}\right\}, \quad 1 \text{ simple}, \quad -\frac{1}{2} \text{ double}.}$$

### Q35

#### Solution

**Pour $\lambda = 1$** : on résout $(T_3 - I_3)X = 0$, avec

$$T_3 - I_3 = \begin{pmatrix} -1 & \frac{1}{2} & \frac{1}{2} \\ 0 & -1 & \frac{1}{2} \\ 1 & \frac{1}{2} & -1 \end{pmatrix}.$$

Le système équivaut à $z = 2y$ (deuxième ligne) et $x = \frac{3}{2}y$ (troisième ligne, la première étant alors satisfaite). Ainsi :

$$\boxed{E_1 = \operatorname{Vect}\begin{pmatrix} 3 \\ 2 \\ 4 \end{pmatrix}, \qquad \dim E_1 = 1.}$$

**Pour $\mu = -\frac{1}{2}$** : on résout $\left(T_3 + \frac{1}{2}I_3\right)X = 0$, avec

$$T_3 + \frac{1}{2}I_3 = \begin{pmatrix} \frac{1}{2} & \frac{1}{2} & \frac{1}{2} \\ 0 & \frac{1}{2} & \frac{1}{2} \\ 1 & \frac{1}{2} & \frac{1}{2} \end{pmatrix}.$$

Le système équivaut à $y + z = 0$ et $x = 0$. Ainsi :

$$\boxed{E_{-1/2} = \operatorname{Vect}\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}, \qquad \dim E_{-1/2} = 1.}$$

### Q36

#### Solution

**Théorème utilisé** : une matrice $A \in \mathcal{M}_n(\mathbb{R})$ est diagonalisable si et seulement si son polynôme caractéristique est scindé sur $\mathbb{R}$ et si, pour chaque valeur propre $\lambda$, $\dim \ker(A - \lambda I_n)$ égale la multiplicité de $\lambda$ dans $\chi_A$ (équivalent : la somme des dimensions des sous-espaces propres vaut $n$).

Ici $\chi_{T_3}$ est scindé, mais $\dim E_{-1/2} = 1$ (Q35) est strictement inférieure à la multiplicité 2 de $-\frac{1}{2}$ :

$$\boxed{T_3 \text{ n'est pas diagonalisable.}}$$

### Q37

#### Solution

$$T_3^2 = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ 0 & 0 & \frac{1}{2} \\ 1 & \frac{1}{2} & 0 \end{pmatrix}\begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ 0 & 0 & \frac{1}{2} \\ 1 & \frac{1}{2} & 0 \end{pmatrix} = \begin{pmatrix} \frac{1}{2} & \frac{1}{4} & \frac{1}{4} \\ \frac{1}{2} & \frac{1}{4} & 0 \\ 0 & \frac{1}{2} & \frac{3}{4} \end{pmatrix}.$$

$$T_3^3 = T_3^2 \, T_3 = \begin{pmatrix} \frac{1}{4} & \frac{3}{8} & \frac{3}{8} \\ 0 & \frac{1}{4} & \frac{3}{8} \\ \frac{3}{4} & \frac{3}{8} & \frac{1}{4} \end{pmatrix}.$$

Alors :

$$4T_3^3 = \begin{pmatrix} 1 & \frac{3}{2} & \frac{3}{2} \\ 0 & 1 & \frac{3}{2} \\ 3 & \frac{3}{2} & 1 \end{pmatrix}, \qquad 3T_3 = \begin{pmatrix} 0 & \frac{3}{2} & \frac{3}{2} \\ 0 & 0 & \frac{3}{2} \\ 3 & \frac{3}{2} & 0 \end{pmatrix},$$

$$4T_3^3 - 3T_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} = I_3,$$

d'où :

$$\boxed{S(T_3) = 4T_3^3 - 3T_3 - I_3 = O_3.}$$

(C'est le théorème de Cayley–Hamilton appliqué à $T_3$, puisque $\chi_{T_3} = S/4$.)

### Q38

#### Solution

$U_0 = \begin{pmatrix} a \\ b \\ c \end{pmatrix}$ avec $a = p_0(1)$, $b = p_0(2)$, $c = p_0(3)$. Les événements $A_0(1)$, $A_0(2)$, $A_0(3)$ forment un système complet (à l'instant 0, l'internaute est sur exactement une des trois pages), donc :

$$\boxed{a + b + c = p_0(1) + p_0(2) + p_0(3) = 1.}$$

### Q39

#### Solution

L'application $M \mapsto M(T_3)$ (évaluation d'un polynôme en la matrice $T_3$) est un morphisme d'algèbres : en remplaçant $X$ par $T_3$ dans l'égalité (1) de Q28 (qui est une égalité de polynômes, et $T_3$ commute avec toutes les puissances de $T_3$ et avec $I_3$) :

$$T_3^{\,n} = S(T_3)Q(T_3) + \alpha_n T_3^2 + \beta_n T_3 + \gamma_n I_3.$$

Comme $S(T_3) = O_3$ (Q37) :

$$\boxed{T_3^{\,n} = \alpha_n T_3^2 + \beta_n T_3 + \gamma_n I_3 \quad \text{pour tout } n \in \mathbb{N}.}$$

### Q40

#### Solution

D'après Q39 et $U_n = T_3^{\,n} U_0$ :

$$U_n = \alpha_n T_3^2 U_0 + \beta_n T_3 U_0 + \gamma_n U_0.$$

On calcule :

$$T_3 U_0 = \begin{pmatrix} \frac{b+c}{2} \\ \frac{c}{2} \\ a + \frac{b}{2} \end{pmatrix}, \qquad T_3^2 U_0 = \begin{pmatrix} \frac{a}{2} + \frac{b}{4} + \frac{c}{4} \\ \frac{a}{2} + \frac{b}{4} \\ \frac{b}{2} + \frac{3c}{4} \end{pmatrix}.$$

D'où, pour tout $n \in \mathbb{N}$ :

$$\boxed{p_n(1) = \alpha_n\left(\frac{a}{2} + \frac{b}{4} + \frac{c}{4}\right) + \beta_n\frac{b+c}{2} + \gamma_n a,}$$

$$\boxed{p_n(2) = \alpha_n\left(\frac{a}{2} + \frac{b}{4}\right) + \beta_n\frac{c}{2} + \gamma_n b,}$$

$$\boxed{p_n(3) = \alpha_n\left(\frac{b}{2} + \frac{3c}{4}\right) + \beta_n\left(a + \frac{b}{2}\right) + \gamma_n c.}$$

### Q41

#### Solution

D'après Q31, $\alpha_n \to \frac{4}{9}$, $\beta_n \to \frac{4}{9}$, $\gamma_n \to \frac{1}{9}$. En passant à la limite dans Q40 et en utilisant $a + b + c = 1$ (Q38) :

$$p_\infty(1) = \frac{4}{9}\left(\frac{a}{2} + \frac{b}{4} + \frac{c}{4}\right) + \frac{4}{9}\cdot\frac{b+c}{2} + \frac{a}{9} = \frac{3a + 3b + 3c}{9} = \frac{1}{3},$$

$$p_\infty(2) = \frac{4}{9}\left(\frac{a}{2} + \frac{b}{4}\right) + \frac{4}{9}\cdot\frac{c}{2} + \frac{b}{9} = \frac{2a + 2b + 2c}{9} = \frac{2}{9},$$

$$p_\infty(3) = \frac{4}{9}\left(\frac{b}{2} + \frac{3c}{4}\right) + \frac{4}{9}\left(a + \frac{b}{2}\right) + \frac{c}{9} = \frac{4a + 4b + 4c}{9} = \frac{4}{9}.$$

$$\boxed{\lim_{n \to +\infty} p_n(1) = \frac{1}{3}, \qquad \lim_{n \to +\infty} p_n(2) = \frac{2}{9}, \qquad \lim_{n \to +\infty} p_n(3) = \frac{4}{9}.}$$

**Interprétation** : $p_\infty(i) = \lim p_n(i)$ est la probabilité, lorsque $n$ tend vers $+\infty$, de se trouver sur la page $i$ : c'est la **distribution stationnaire** (limite) de la marche aléatoire. Elle n'existe pas seulement mais **ne dépend pas de la distribution initiale** $(a, b, c)$ (tant que $a+b+c = 1$) : au bout d'un grand nombre de clics, la probabilité d'être sur la page $i$ ne dépend plus de la page de départ.

### Partie IV — Popularité d'une page

### Q42

#### Solution

Dans l'exemple à 3 pages (partie III), les liens entrants sont : la page 1 est pointée par les pages 2 et 3 ; la page 2 n'est pointée que par la page 3 ; la page 3 est pointée par les pages 1 et 2. **Le site 3 semble le plus populaire** : il est pointé par toutes les autres pages, dont la page 1 qui lui consacre même son unique lien (elle transmet donc toute sa popularité à la page 3), tandis que le site 2 ne reçoit de lien que de la page 3. On attend donc un classement du type $r(3) > r(1) > r(2)$, que la question Q46 confirmera par le calcul.

### Q43

#### Solution

Le système (2) s'écrit, ligne par ligne :

$$r(1) = \frac{1}{2}r(2) + \frac{1}{2}r(3), \qquad r(2) = \frac{1}{2}r(3), \qquad r(3) = r(1) + \frac{1}{2}r(2),$$

ce qui est exactement le produit matriciel $R = T_3 R$ (la ligne $i$ de $T_3$ donne $r(i)$ en fonction des $r(j)$) :

$$\boxed{R = T_3 R.}$$

Lorsque $R$ n'est pas le vecteur nul, **$R$ est un vecteur propre de $T_3$ associé à la valeur propre $1$**.

### Q44

#### Solution

Le système (2) équivaut à $r(2) = \frac{r(3)}{2}$ et $r(1) = \frac{r(2)}{2} + \frac{r(3)}{2} = \frac{3}{4}r(3)$ (la troisième équation est alors automatiquement satisfaite). En choisissant $r(3) = 4$ :

$$\boxed{R = \begin{pmatrix} 3 \\ 2 \\ 4 \end{pmatrix}, \quad \text{avec } r(1) = 3 > 0, \qquad \|R\|_1 = |3| + |2| + |4| = 9.}$$

### Q45

#### Solution

$$\boxed{R^* = \frac{R}{\|R\|_1} = \begin{pmatrix} \frac{1}{3} \\ \frac{2}{9} \\ \frac{4}{9} \end{pmatrix}.}$$

Justification sans calcul : le système (2) s'écrit $R = T_3 R$, équation **linéaire et homogène** en $R$. Si $R$ est solution, alors pour tout scalaire $\lambda$, $T_3(\lambda R) = \lambda T_3 R = \lambda R$ : $\lambda R$ est encore solution. En particulier $R^* = \frac{1}{9}R$ est solution de (2).

### Q46

#### Solution

Les coordonnées de $R^*$ sont $r(1) = \frac{1}{3} = \frac{3}{9}$, $r(2) = \frac{2}{9}$, $r(3) = \frac{4}{9}$. Comme $r(i) \geq r(i')$ signifie que le site $i$ est plus populaire que le site $i'$ :

$$\frac{4}{9} > \frac{3}{9} > \frac{2}{9} \implies \boxed{\text{Ordre de popularité : site 3 > site 1 > site 2 (du plus populaire au moins populaire).}}$$

## Bilan

- **Problème 1** : $\mathcal{D}_f = \mathcal{D}_g = \mathbb{R} \setminus \{-1,1\}$ ; $f$ paire, $g$ impaire, donc $\mathcal{C}$ symétrique de $(Ox)$ ; $f \sim -1$, $g \sim -t$ en $+\infty$ ; limites infinies de part et d'autre de $1$ ; $f'(t) = \frac{2t}{(1-t^2)^2}$, $g'(t) = \frac{t^2(3-t^2)}{(1-t^2)^2}$ (maximum de $g$ en $\sqrt{3}$, valeur $-\frac{3\sqrt{3}}{2}$) ; DL en 0 : $f(t) = t^2 + o(t^3)$, $g(t) = t^3 + o(t^3)$, d'où $f''(0) = 2$, $g''(0) = 0$ par unicité du DL ; tangentes horizontales en $O$ et en $M(\sqrt{3})$ ; asymptote verticale $x = -1$ en $+\infty$ ; $D : y = x - \frac{1}{2}$ asymptote oblique en $t = 1$ car $\delta(t) = g(t) - y_N(t) = \frac{P(t)}{2(t+1)} \to 0$, avec $\delta > 0$ à gauche de 1 et $\delta < 0$ à droite ; $\mathcal{C}_2$ est le symétrique de $\mathcal{C}_1$ par rapport à $(Ox)$.
- **Problème 2** : colonne $j$ de $T_4$ = liens sortants de la page $j$, chaque colonne somme à 1 ; formule des probabilités totales : $U_{n+1} = T_4 U_n$ puis $U_n = T_4^n U_0$ ; $S(X) = 4(X-1)(X+\frac{1}{2})^2$ ; division euclidienne de $X^n$ par $S$ et évaluation en $\lambda$, $\mu$ et $\mu$ après dérivation ; $\alpha_n \to \frac{4}{9}$, $\beta_n \to \frac{4}{9}$, $\gamma_n \to \frac{1}{9}$ ; $\chi_{T_3} = \frac{S}{4}$, valeurs propres $1$ (simple) et $-\frac{1}{2}$ (double), $E_1 = \operatorname{Vect}(3,2,4)$, $E_{-1/2} = \operatorname{Vect}(0,1,-1)$, $T_3$ non diagonalisable ; Cayley–Hamilton : $S(T_3) = O_3$, d'où $T_3^n = \alpha_n T_3^2 + \beta_n T_3 + \gamma_n I_3$ ; limites $p_\infty = (\frac{1}{3}, \frac{2}{9}, \frac{4}{9})$ indépendantes de la distribution initiale (distribution stationnaire) ; $R = T_3 R$ avec $R = (3,2,4)$, $\|R\|_1 = 9$, $R^* = (\frac{1}{3}, \frac{2}{9}, \frac{4}{9})$ ; ordre de popularité $3 > 1 > 2$.

Méthodes à retenir : mettre en facteur les termes dominants pour un équivalent en $\pm\infty$ (Q4) ; signe de $1-t^2$ de part et d'autre d'une racine du dénominateur (Q5) ; unicité du DL pour lire les dérivées (Q10) ; distance algébrique à une droite et factorisation pour trouver une asymptote oblique (Q15–Q18) ; colonne = page de départ dans une matrice de transition (Q21) ; formule des probabilités totales pour la récurrence vectorielle (Q23–Q26) ; diviser $X^n$ par le polynôme caractéristique, évaluer aux racines (et dériver pour une racine multiple) (Q28–Q30) ; croissance comparée pour les limites (Q31) ; critère de diagonalisabilité par les dimensions des sous-espaces propres (Q35–Q36) ; évaluation d'un polynôme en une matrice + Cayley–Hamilton pour calculer $T_3^n$ (Q37–Q39) ; stabilité d'un système homogène par multiplication scalaire (Q45).
