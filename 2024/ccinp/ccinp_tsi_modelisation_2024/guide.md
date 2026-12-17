# CCINP TSI — Modélisation 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b8b35e8034382d8c4325e58f4d7a3caaac56e94#diff-ee8c521eabc8bd9124c0800ad38165e5ae1888a0d15fd453865305977c354385) |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI, durée 3 heures, calculatrice interdite. Le sujet comporte **trois parties indépendantes** (elles peuvent être traitées dans l'ordre de votre choix), pour **34 questions** au total, autour du thème du stockage électromécanique de l'électricité.

- **Partie I (Q1 à Q20)** : modélisation de la consommation journalière d'électricité en France. On teste d'abord un polynôme cubique (Q1-Q3), puis on construit l'interpolation de Lagrange : polynômes de base, base de $\mathbb{R}_n[X]$, unicité du polynôme interpolateur, et une fonction Python (Q4-Q9). On aborde ensuite l'approximation au sens des moindres carrés : produit scalaire sur les fonctions continues, caractérisation par orthogonalité, unicité, puis le système linéaire de matrice de Hilbert (Q10-Q20).
- **Partie II (Q21 à Q29)** : stockage inertiel par volant d'inertie. Énergie cinétique de rotation (Q21), moment d'inertie nécessaire pour stocker 3,0 kWh entre 30 000 et 40 000 tr/min (Q22), masse et rayon du volant (Q23-Q24), puis auto-décharge avec frottements sec et visqueux : équation différentielle, résolution, durée d'auto-décharge (Q25-Q29).
- **Partie III (Q30 à Q34)** : contrôle de la position axiale du volant par un palier magnétique. Principe fondamental de la dynamique (Q30), courant d'équilibre (Q31), fonction de transfert en boucle ouverte (Q32), instabilité intrinsèque (Q33), principe de la correction par asservissement (Q34).

Notions du programme mobilisées : étude de fonctions polynômiales (signe d'un trinôme), interpolation de Lagrange, bases de $\mathbb{R}_n[X]$, produit scalaire sur un espace de fonctions continues, projection orthogonale et moindres carrés, matrices de Hilbert et théorème spectral, énergie cinétique d'un solide en rotation autour d'un axe fixe, théorème du moment cinétique, équations différentielles linéaires du premier ordre, transformée de Laplace, fonctions de transfert et stabilité, asservissement en boucle fermée.

Questions abordables à ne pas laisser passer : Q1, Q2, Q4, Q6, Q9, Q10, Q11, Q21, Q23, Q25, Q30, Q31. Questions plus techniques : Q3 (valeurs approchées), Q7-Q8 (liberté et unicité), Q12-Q16 (passage à la limite sur $t$), Q18-Q20 (matrice de Hilbert), Q22 (conversion tr/min → rad/s), Q27-Q28 (équation différentielle), Q32 (Laplace), Q33 (signe des pôles). Gestion du temps : la partie I regroupe 20 des 34 questions ; compter environ 1 h 30 pour elle, 50 minutes pour la partie II, 30 minutes pour la partie III et une dizaine de minutes de relecture, en commençant par la partie où vous êtes le plus à l'aise.

## Partie I — Demande d'électricité en France

Rappel de cours : le signe d'un trinôme $ax^2 + bx + c$ ($a \neq 0$) se lit sur son discriminant $\Delta = b^2 - 4ac$ — deux racines distinctes si $\Delta > 0$, le trinôme a le signe de $a$ à l'extérieur des racines et $-a$ entre les racines. Pour l'interpolation de Lagrange, retenir que les polynômes $L_i$ sont construits pour valoir 1 en $a_i$ et 0 en chaque autre $a_k$ : c'est ce qui fait d'eux une « base évaluatrice ».

### Q1

> [!INDICATION]
> Il suffit d'évaluer l'expression de $g$ en $x = 0$ : tous les termes contenant une puissance de $x$ s'annulent.

#### Solution

Par substitution directe de $x = 0$ dans l'expression de $g$ :

$$g(0) = -0{,}02 \times 0^{3} + 0{,}72 \times 0^{2} - 5{,}27 \times 0 + 45 = 45.$$

$$\boxed{g(0) = 45.}$$

### Q2

> [!INDICATION]
> Reconnaître la nature de la fonction $g$ : une fonction polynomiale est dérivable (même $C^{\infty}$) sur $\mathbb{R}$, donc a fortiori sur $]0;24[$. Dériver ensuite terme à terme.

> [!INDICATION]
> Rappel : la dérivée de $x \mapsto a x^{n}$ est $x \mapsto n a x^{n-1}$ ; la dérivée d'une constante est nulle.

#### Solution

$g$ est une fonction polynomiale, donc de classe $C^{\infty}$ sur $\mathbb{R}$ ; en particulier elle est dérivable sur $]0;24[$. Par dérivation terme à terme :

$$g'(x) = -3 \times 0{,}02\,x^{2} + 2 \times 0{,}72\,x - 5{,}27 = -0{,}06\,x^{2} + 1{,}44\,x - 5{,}27.$$

$$\boxed{g'(x) = -0{,}06\,x^{2} + 1{,}44\,x - 5{,}27.}$$

> [!METHODE]
> Pour justifier la dérivabilité d'une fonction usuelle (polynôme, trigo, exp…), citer sa classe de régularité sur $\mathbb{R}$ plutôt que de re-démontrer la dérivabilité.

### Q3

> [!INDICATION]
> Étudier le signe de $g'$ : c'est un trinôme ; calculer son discriminant (l'énoncé fournit la valeur $1{,}44^2 - 4 \times 5{,}27 \times 0{,}06 = 0{,}8088$) et en déduire les deux racines.

> [!INDICATION]
> Conclure sur les variations par le signe de $g'$ (attention : le coefficient dominant est négatif), puis calculer les valeurs de $g$ aux bornes et aux racines de $g'$ pour chiffrer le tableau de variation.

> [!INDICATION]
> Pour la comparaison avec la figure 1 : relever sur la courbe réelle l'heure et la hauteur du creux et du maximum, puis les confronter à celles de $g$ (exprimée en milliers de MW, puisque $g(0) = 45$).

#### Solution

$g'$ est un trinôme de coefficient dominant $-0{,}06 < 0$ et de discriminant

$$\Delta = 1{,}44^{2} - 4 \times (-0{,}06) \times (-5{,}27) = 2{,}0736 - 1{,}2648 = 0{,}8088 > 0.$$

Comme $0{,}9^{2} = 0{,}81$, on a $\sqrt{0{,}8088} \approx 0{,}9$. Les racines de $g'$ sont donc

$$x_{1} = \frac{-1{,}44 + \sqrt{0{,}8088}}{-0{,}12} \approx 4{,}5, \qquad x_{2} = \frac{-1{,}44 - \sqrt{0{,}8088}}{-0{,}12} \approx 19{,}5.$$

Le trinôme a le signe de $-0{,}06$ (négatif) à l'extérieur des racines et le signe de $+0{,}06$ (positif) entre les racines : $g$ est décroissante sur $[0;4{,}5]$, croissante sur $[4{,}5;19{,}5]$, décroissante sur $[19{,}5;24]$.

Valeurs remarquables :

$$g(0) = 45, \qquad g(4{,}5) \approx 34{,}0, \qquad g(19{,}5) \approx 67{,}7, \qquad g(24) \approx 56{,}8.$$

```text
x        0         4,5         19,5        24
         −    0    +    0     −
g        45  ↘  34,0  ↗  67,7  ↘  56,8
```

Comparaison avec la figure 1 ($g$ est exprimée en milliers de MW : $g(0) = 45$ pour une consommation réelle voisine de 45 000 MW à 0 h) :

- le creux nocturne est correctement placé : la courbe réelle passe par un minimum d'environ 37 000 MW vers 4 h, et $g$ par un minimum de 34 (soit 34 000 MW) vers 4 h 30 ;
- le reste de la journée est mal rendu : le maximum réel, d'environ 53 500 MW, est atteint en milieu de journée (vers 12-13 h), alors que celui de $g$ est atteint vers 19 h 30 et vaut près de 68 (soit 68 000 MW), bien au-dessus de la consommation réelle du soir (de l'ordre de 50 000 MW au plus) ;
- $g$ ignore les variations de la soirée (creux vers 21 h, puis rebond) et donne $g(24) \approx 56{,}8$, alors que la courbe réelle revient en fin de journée vers 47 000 MW, près de sa valeur de départ.

Le polynôme $g$ ne reproduit donc que l'allure du début de journée : ce modèle n'est pas satisfaisant, comme l'annonce la suite de l'énoncé.

> [!PIEGE]
> Ne pas inverser les signes : avec un coefficient dominant négatif, le trinôme est positif entre les racines, pas à l'extérieur.

### Q4

> [!INDICATION]
> Appliquer la définition du i-ème polynôme interpolateur de Lagrange avec $n = 1$ : un seul facteur dans chaque produit, avec $a_0 = 3$ et $a_1 = 13$.

#### Solution

Avec $n = 1$, $a_{0} = 3$ et $a_{1} = 13$, la définition donne directement :

$$L_{0}(X) = \frac{X - a_{1}}{a_{0} - a_{1}} = \frac{X - 13}{3 - 13} = \frac{13 - X}{10},$$

$$L_{1}(X) = \frac{X - a_{0}}{a_{1} - a_{0}} = \frac{X - 3}{13 - 3} = \frac{X - 3}{10}.$$

> [!METHODE]
> Vérification rapide : $L_0(3) = 1$, $L_0(13) = 0$, $L_1(3) = 0$, $L_1(13) = 1$ — chaque polynôme vaut 1 en « son » point et 0 en l'autre.

### Q5

> [!INDICATION]
> Compter les facteurs du produit définissant $L_i$ : combien de facteurs $j \neq i$ dans $\llbracket 0;n \rrbracket$ ?

> [!INDICATION]
> Chaque facteur $\frac{X - a_j}{a_i - a_j}$ est de degré 1 (son dénominateur est une constante non nulle car les $a_j$ sont deux à deux distincts). Conclure sur le degré du produit.

#### Solution

$L_{i}$ est le produit des $n$ facteurs $\dfrac{X - a_{j}}{a_{i} - a_{j}}$ pour $j \neq i$. Chaque facteur est un polynôme de degré 1, de coefficient dominant $\dfrac{1}{a_{i} - a_{j}} \neq 0$ puisque les $a_{j}$ sont deux à deux distincts. Le produit de $n$ polynômes de degré 1 est donc de degré $n$, de coefficient dominant $\prod_{j \neq i} \frac{1}{a_{i} - a_{j}} \neq 0$ (produit pris sur les $j \in \llbracket 0;n \rrbracket$, $j \neq i$).

Ainsi $\deg L_{i} = n$.

### Q6

> [!INDICATION]
> Évaluer le produit en $X = a_i$ : chaque facteur vaut-il 1 ?

> [!INDICATION]
> Pour $X = a_k$ avec $k \neq i$ : repérer dans le produit le facteur d'indice $j = k$ et le calculer.

#### Solution

En évaluant la définition en $X = a_{i}$ :

$$L_{i}(a_{i}) = \prod_{j \neq i} \frac{a_{i} - a_{j}}{a_{i} - a_{j}} = \prod_{j \neq i} 1 = 1.$$

Si $k \neq i$, le produit définissant $L_{i}$ contient le facteur d'indice $j = k$, qui vaut $\dfrac{a_{k} - a_{k}}{a_{i} - a_{k}} = 0$ en $X = a_{k}$ ; le produit entier est donc nul :

$$L_{i}(a_{k}) = 0.$$

### Q7

> [!INDICATION]
> La famille comporte $n+1$ polynômes et $\dim \mathbb{R}_n[X] = n+1$ : il suffit de montrer qu'elle est libre. Partir d'une combinaison linéaire nulle $\sum \lambda_i L_i = 0$ et l'évaluer en un point bien choisi.

> [!INDICATION]
> Le point bien choisi est $a_k$ : utiliser Q6 pour faire apparaître $\lambda_k$ seul.

#### Solution

La famille $(L_{i})_{0 \leqslant i \leqslant n}$ comporte $n+1$ polynômes de $\mathbb{R}_{n}[X]$ (Q5). Montrons qu'elle est libre : si

$$\sum_{i=0}^{n} \lambda_{i} L_{i} = 0$$

est le polynôme nul, l'évaluation en $a_{k}$ (Q6) donne $\lambda_{k} L_{k}(a_{k}) = \lambda_{k} = 0$, et ceci pour tout $k \in \llbracket 0;n \rrbracket$. La famille est libre. Comme $\dim \mathbb{R}_{n}[X] = n+1$, c'est une **base** de $\mathbb{R}_{n}[X]$.

> [!METHODE]
> Schéma général : pour montrer qu'une famille de $p$ vecteurs est une base d'un espace de dimension $p$, il suffit de montrer qu'elle est libre (ou qu'elle est génératrice).

### Q8

> [!INDICATION]
> Existence : poser $Q = \sum f(a_i) L_i$ et évaluer en $a_k$ avec Q6. Unicité : si deux polynômes de $\mathbb{R}_n[X]$ coïncident en les $n+1$ points $a_k$, que peut-on dire de leur différence ?

#### Solution

**Existence.** Posons $Q = \sum_{i=0}^{n} f(a_{i}) L_{i}$. Chaque $L_{i}$ est dans $\mathbb{R}_{n}[X]$ (Q5), donc $Q \in \mathbb{R}_{n}[X]$. Pour tout $k$, d'après Q6 :

$$Q(a_{k}) = \sum_{i=0}^{n} f(a_{i}) L_{i}(a_{k}) = f(a_{k}).$$

**Unicité.** Si $Q_{1}$ et $Q_{2}$ dans $\mathbb{R}_{n}[X]$ vérifient $Q_{1}(a_{k}) = Q_{2}(a_{k}) = f(a_{k})$ pour tout $k$, alors $Q_{1} - Q_{2}$ est un polynôme de degré $\leqslant n$ qui admet les $n+1$ racines deux à deux distinctes $a_{0}, \dots, a_{n}$ ; il est donc nul.

$$\boxed{Q = \sum_{i=0}^{n} f(a_{i}) L_{i} \text{ est l'unique polynôme de } \mathbb{R}_{n}[X] \text{ tel que } \forall k,\ Q(a_{k}) = f(a_{k}).}$$

> [!METHODE]
> Un polynôme de degré $\leqslant n$ qui s'annule en $n+1$ points distincts est nul : c'est le lemme fondamental de l'unicité en interpolation.

### Q9

> [!INDICATION]
> Traduire le produit $\prod_{j \neq i} \frac{x - a_j}{a_i - a_j}$ en boucle Python : parcourir les indices $j$ de la liste `A`, ignorer $j = i$, et multiplier les facteurs.

> [!INDICATION]
> Initialiser le résultat à 1.0 (élément neutre du produit) et renvoyer le résultat.

#### Solution

```python
def lagrange(i, A, x):
    """Renvoie L_i(x) pour la liste de points A = [a_0, a_1, ..., a_n]."""
    L = 1.0
    for j in range(len(A)):
        if j != i:
            L = L * (x - A[j]) / (A[i] - A[j])
    return L
```

> [!PIEGE]
> Ne pas oublier la condition `j != i` : le produit ne contient pas de facteur d'indice $j = i$, et le calculer quand même ferait diviser par `A[i] - A[i]`, c'est-à-dire par zéro.

### Q10

> [!INDICATION]
> Vérifier les quatre axiomes d'un produit scalaire : bilinéarité, symétrie, positivité, caractère défini. La linéarité de l'intégrale fait presque tout.

> [!INDICATION]
> Pour le caractère défini : si l'intégrale d'une fonction continue et positive est nulle sur un segment, la fonction est nulle sur ce segment.

#### Solution

Soit $E = \mathcal{C}^{0}([0;1], \mathbb{R})$. Pour $f, g \in E$, le produit $fg$ est continu sur le segment $[0;1]$ : l'intégrale $\langle f, g\rangle$ existe et est réelle. Vérifions les quatre axiomes d'un produit scalaire.

- **Bilinéarité** : par linéarité de l'intégrale, pour tous $f, g, h \in E$ et $\lambda \in \mathbb{R}$, $\langle f + \lambda g, h\rangle = \int_{0}^{1} (f + \lambda g)h = \langle f, h\rangle + \lambda \langle g, h\rangle$ ; de même à droite.
- **Symétrie** : $\langle f, g\rangle = \int_{0}^{1} f(x)g(x)\,dx = \int_{0}^{1} g(x)f(x)\,dx = \langle g, f\rangle$.
- **Positivité** : $\langle f, f\rangle = \int_{0}^{1} f(x)^{2}\,dx \geqslant 0$ car $f(x)^{2} \geqslant 0$.
- **Caractère défini** : si $\langle f, f\rangle = 0$, la fonction continue et positive $x \mapsto f(x)^{2}$ a une intégrale nulle sur $[0;1]$, donc $f^{2} = 0$ sur $[0;1]$, soit $f = 0$.

$$\boxed{\langle \cdot, \cdot \rangle \text{ est un produit scalaire sur } E.}$$

> [!METHODE]
> Sur un espace de fonctions continues, le produit scalaire « intégrale du produit » est défini dès que l'on travaille sur un segment : retenir ce résultat classique.

### Q11

> [!INDICATION]
> Réécrire $d(f,P)^2 = \int |P - f|^2$ à l'aide du produit scalaire : que vaut $\langle P - f, P - f\rangle$ en fonction de $\langle f - P, f - P\rangle$ ?

> [!INDICATION]
> L'inéquation (1) est vraie pour tout $Q \in \mathbb{R}_n[X]$ ; le choix $Q = P + tR$ est autorisé. Exprimer $d(f, Q)^2$ avec ce $Q$.

#### Solution

Par définition de la distance,

$$d(f,P)^{2} = \int_{0}^{1} |P(x) - f(x)|^{2}\,dx = \langle P - f, P - f\rangle = \langle f - P, f - P\rangle.$$

Avec $Q = P + tR$ :

$$d(f,Q)^{2} = \langle f - P - tR, f - P - tR\rangle.$$

Comme $P + tR \in \mathbb{R}_{n}[X]$, l'inéquation (1) écrite pour $Q = P + tR$ est exactement :

$$\langle f-P, f-P\rangle \leqslant \langle f-P-tR, f-P-tR\rangle. \quad (2)$$

Réciproquement, tout $Q \in \mathbb{R}_{n}[X]$ s'écrit $Q = P + tR$ avec $t = 1$ et $R = Q - P \in \mathbb{R}_{n}[X]$. Dire que (1) est vraie pour tout $Q$ équivaut donc à dire que (2) est vraie pour tout réel $t$ et tout $R \in \mathbb{R}_{n}[X]$.

### Q12

> [!INDICATION]
> Développer $\langle f-P-tR, f-P-tR\rangle$ par bilinéarité et symétrie (attention au double produit croisé et au signe de $t$) ; simplifier avec (2).

#### Solution

En développant le membre de droite de (2) par bilinéarité et symétrie :

$$\langle f-P-tR, f-P-tR\rangle = \langle f-P, f-P\rangle - 2t\langle f-P, R\rangle + t^{2}\langle R, R\rangle.$$

L'inéquation (2) se simplifie alors en :

$$\boxed{t^{2}\langle R, R\rangle - 2t\langle f-P, R\rangle \geqslant 0.}$$

### Q13

> [!INDICATION]
> Dans l'inégalité de Q12, diviser par $t > 0$ (le sens est conservé), puis faire tendre $t$ vers $0^{+}$ : quel terme disparaît ?

#### Solution

Soit $t > 0$. En divisant l'inégalité de Q12 par $t > 0$ (le sens est conservé) :

$$t\langle R, R\rangle - 2\langle f-P, R\rangle \geqslant 0.$$

Quand $t \to 0^{+}$, le terme $t\langle R, R\rangle$ tend vers $0$, donc à la limite :

$$-2\langle f-P, R\rangle \geqslant 0,$$

soit

$$\boxed{\langle f-P, R\rangle \leqslant 0.}$$

> [!PIEGE]
> C'est le signe de $t$ qui décide du sens de l'inégalité après division : c'est pourquoi on traite $t \to 0^{+}$ et $t \to 0^{-}$ séparément (Q13 et Q14).

### Q14

> [!INDICATION]
> Reprendre Q13 avec $t < 0$ : la division par $t$ change le sens de l'inégalité. Faire tendre $t$ vers $0^{-}$.

#### Solution

Soit $t < 0$. La division par $t$ change cette fois le sens de l'inégalité :

$$t\langle R, R\rangle - 2\langle f-P, R\rangle \leqslant 0.$$

Quand $t \to 0^{-}$, on obtient à la limite :

$$-2\langle f-P, R\rangle \leqslant 0,$$

soit

$$\boxed{\langle f-P, R\rangle \geqslant 0.}$$

### Q15

> [!INDICATION]
> Encadrer $\langle f-P, R\rangle$ entre les deux inégalités de Q13 et Q14.

#### Solution

D'après Q13 et Q14, pour tout $R \in \mathbb{R}_{n}[X]$ :

$$0 \leqslant \langle f-P, R\rangle \leqslant 0,$$

donc

$$\boxed{\forall R \in \mathbb{R}_{n}[X],\quad \langle f-P, R\rangle = 0.}$$

> [!METHODE]
> C'est la caractérisation fondamentale des moindres carrés : le meilleur approximant $P$ est celui pour lequel l'erreur $f - P$ est orthogonale à tout l'espace d'approximation.

### Q16

> [!INDICATION]
> Supposer deux solutions $P_1$ et $P_2$, appliquer Q15 à chacune, soustraire, puis choisir un $R$ bien choisi pour conclure grâce au caractère défini du produit scalaire.

#### Solution

Supposons que $P_{1}$ et $P_{2}$ dans $\mathbb{R}_{n}[X]$ vérifient tous deux (1). D'après Q15, pour tout $R \in \mathbb{R}_{n}[X]$ :

$$\langle f - P_{1}, R\rangle = 0 \quad \text{et} \quad \langle f - P_{2}, R\rangle = 0.$$

Par différence, $\langle P_{2} - P_{1}, R\rangle = 0$ pour tout $R$. En prenant $R = P_{2} - P_{1}$ :

$$\|P_{2} - P_{1}\|^{2} = \langle P_{2} - P_{1}, P_{2} - P_{1}\rangle = 0.$$

Le produit scalaire étant défini, la fonction $P_{2} - P_{1}$ est nulle sur $[0;1]$ ; ce polynôme a une infinité de racines, il est donc nul. Ainsi $P_{1} = P_{2}$ : le polynôme $P$ est **unique**.

### Q17

> [!INDICATION]
> Quels polynômes $R$ engendrent $\mathbb{R}_n[X]$ ? Appliquer Q15 à ces $R$ particuliers, avec $P(X) = \sum a_j X^j$, et développer par linéarité.

#### Solution

Les polynômes $X^{k}$, $0 \leqslant k \leqslant n$, engendrent $\mathbb{R}_{n}[X]$ ; la condition de Q15 équivaut donc à

$$\langle f - P, X^{k}\rangle = 0 \quad \text{pour tout } k \in \llbracket 0;n \rrbracket.$$

Avec $P(X) = \sum_{j=0}^{n} a_{j} X^{j}$, par linéarité :

$$\left\langle f - \sum_{j=0}^{n} a_{j} X^{j}, X^{k}\right\rangle = 0,$$

soit

$$\boxed{\sum_{j=0}^{n} a_{j} \int_{0}^{1} x^{j+k}\,dx = \int_{0}^{1} x^{k} f(x)\,dx, \qquad 0 \leqslant k \leqslant n.}$$

### Q18

> [!INDICATION]
> Calculer $\int_0^1 x^{j+k}\,dx$ ; reconnaître la matrice des coefficients du système (elle ne dépend pas de $f$).

#### Solution

Pour tous $j, k \in \llbracket 0;n \rrbracket$ :

$$\int_{0}^{1} x^{j+k}\,dx = \frac{1}{j+k+1}.$$

Le système de Q17 s'écrit $H_{n+1} A = B$, avec $A = (a_{0}, \dots, a_{n})^{\mathsf{T}}$, $B = \left(\int_{0}^{1} x^{k} f(x)\,dx\right)_{0 \leqslant k \leqslant n}$ et la matrice des coefficients $M_{kj} = \dfrac{1}{k+j+1}$ :

$$H_{n+1} = \begin{pmatrix}
1 & \frac{1}{2} & \frac{1}{3} & \cdots & \frac{1}{n+1} \\
\frac{1}{2} & \frac{1}{3} & \frac{1}{4} & \cdots & \frac{1}{n+2} \\
\frac{1}{3} & \frac{1}{4} & \frac{1}{5} & \cdots & \frac{1}{n+3} \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
\frac{1}{n+1} & \frac{1}{n+2} & \frac{1}{n+3} & \cdots & \frac{1}{2n+1}
\end{pmatrix}.$$

C'est la matrice de Hilbert d'ordre $n+1$.

> [!METHODE]
> La matrice de Hilbert $H_{n+1} = \left(\frac{1}{i+j+1}\right)$ est le grand classique des systèmes de moindres carrés polynomiaux : à reconnaître au premier coup d'œil.

### Q19

> [!INDICATION]
> Quelle propriété évidente ont les coefficients de $H_{n+1}$ ? Quel théorème de réduction s'applique aux matrices réelles symétriques ?

#### Solution

$H_{n+1}$ est à coefficients réels et symétrique ($M_{kj} = M_{jk} = \frac{1}{k+j+1}$). D'après le théorème spectral, toute matrice réelle symétrique est diagonalisable dans une base orthonormée. Donc $H_{n+1}$ est diagonalisable.

(Remarque, hors attendu : $0$ n'est pas valeur propre de $H_{n+1}$, résultat admis en Q20, car pour toute colonne $A \neq 0$, $A^{\mathsf{T}} H_{n+1} A = \int_{0}^{1} \left(\sum_{j=0}^{n} a_{j} x^{j}\right)^{2} dx > 0$.)

> [!METHODE]
> Une matrice réelle symétrique est toujours diagonalisable : c'est le théorème spectral, à citer tel quel.

### Q20

> [!INDICATION]
> « 0 n'est pas valeur propre » signifie que la matrice est inversible : que peut-on alors dire du système $H_{n+1}A = B$ ?

#### Solution

Si $0$ n'est pas valeur propre de $H_{n+1}$, alors $\det H_{n+1} \neq 0$ : la matrice est inversible, et le système $H_{n+1} A = B$ admet une unique solution $(a_{0}, \dots, a_{n})$. Le polynôme $P(X) = \sum_{j=0}^{n} a_{j} X^{j}$, de degré $k \leqslant n$, existe donc et vérifie les égalités de Q17.

## Partie II — Stockage électromécanique

Rappel de cours : l'énergie cinétique d'un solide en rotation autour d'un axe fixe $\Delta$ passant par son centre d'inertie est $E_c = \frac{1}{2} J_{\Delta} \omega^{2}$, où $J_{\Delta}$ est le moment d'inertie par rapport à $\Delta$. La fréquence de rotation $N$ en tr/min est reliée à la vitesse angulaire par $\omega = \frac{2\pi N}{60}$.

**II.1 — Moment d'inertie**

### Q21

> [!INDICATION]
> Reconnaître la situation : solide en rotation autour d'un axe fixe passant par $G$. Appliquer la formule du cours avec le moment d'inertie $J_1$ et la vitesse angulaire $\omega$.

#### Solution

Le solide 1 est en rotation autour de l'axe fixe $(O, \vec z_{0})$, qui passe par son centre d'inertie $G$. Son énergie cinétique de rotation est :

$$\boxed{E_{c} = \frac{1}{2} J_{1} \omega^{2}.}$$

### Q22

> [!INDICATION]
> L'énergie utilisable est la différence d'énergie cinétique entre la vitesse maximale et la vitesse minimale. Exprimer $E = \frac{1}{2}J_1(\omega_{\max}^2 - \omega_{\min}^2)$ puis isoler $J_1$.

> [!INDICATION]
> Convertir les vitesses de rotation en rad/s : $\omega = 2\pi N/60$. Calculer $\omega_{\min}$ et $\omega_{\max}$, puis $\omega_{\max}^2 - \omega_{\min}^2$ ; sans calculatrice, penser à l'approximation $\frac{\pi}{30} \simeq \frac{1}{10}$ donnée en tête du sujet.

#### Solution

L'énergie cinétique utilisable est la différence entre les situations de vitesse maximale et de vitesse minimale :

$$E = \frac{1}{2} J_{1} \omega_{\max}^{2} - \frac{1}{2} J_{1} \omega_{\min}^{2} = \frac{1}{2} J_{1}\left(\omega_{\max}^{2} - \omega_{\min}^{2}\right).$$

La vitesse angulaire liée à la fréquence de rotation $N$ (en tr/min) est $\omega = \dfrac{2\pi N}{60} = \dfrac{\pi N}{30}$, donc :

$$\omega_{\min} = \frac{30000\pi}{30} = 1000\pi\ \mathrm{rad/s}, \qquad \omega_{\max} = \frac{40000\pi}{30} = \frac{4000\pi}{3}\ \mathrm{rad/s}.$$

On en tire

$$J_{1} = \frac{2E}{\omega_{\max}^{2} - \omega_{\min}^{2}} = \frac{2E}{\pi^{2}\left(\frac{16 \times 10^{6}}{9} - 10^{6}\right)} = \frac{18E}{7\pi^{2} \times 10^{6}}.$$

Application numérique avec $E = 1{,}0 \times 10^{7}$ J :

$$\boxed{J_{1} = \frac{180}{7\pi^{2}} \approx 2{,}6\ \mathrm{kg \cdot m^{2}}.}$$

Sans calculatrice, on utilise l'approximation $\frac{\pi}{30} \simeq \frac{1}{10}$ donnée par l'énoncé : $\omega_{\min} \simeq 3000\ \mathrm{rad/s}$ et $\omega_{\max} \simeq 4000\ \mathrm{rad/s}$. C'est la valeur attendue sur la copie :

$$J_{1} \simeq \frac{2 \times 1{,}0 \times 10^{7}}{(16 - 9) \times 10^{6}} = \frac{20}{7} \approx 2{,}9\ \mathrm{kg \cdot m^{2}}.$$

Avec la marge de sécurité indiquée par l'énoncé, on retiendra $J_{1} = 3{,}0\ \mathrm{kg \cdot m^{2}}$.

> [!PIEGE]
> Ne pas confondre fréquence de rotation $N$ (tr/min) et vitesse angulaire $\omega$ (rad/s) : toujours convertir par $\omega = 2\pi N/60$. Ne pas non plus oublier le facteur $\frac{1}{2}$ de l'énergie cinétique $\frac{1}{2}J_1\omega^2$.

### Q23

> [!INDICATION]
> La masse d'un solide homogène est le produit de sa masse volumique par son volume. Quel est le volume d'un cylindre de hauteur $H$ et de rayon $R$ ?

#### Solution

Le cylindre est homogène, de masse volumique $\rho$, de hauteur $H$ et de rayon $R$ ; son volume est $V = \pi R^{2} H$, donc sa masse est :

$$\boxed{m = \rho \pi R^{2} H.}$$

### Q24

> [!INDICATION]
> Faire apparaître $m = \rho\pi R^2 H$ (Q23) dans l'expression de $J_1 = \frac{\pi\rho H R^4}{2}$ pour obtenir $J_1$ en fonction de $m$ et $R$.

> [!INDICATION]
> Isoler $R$ avec les valeurs $J_1 = 3{,}0\ \mathrm{kg\cdot m^2}$ (marge de sécurité de l'énoncé) et $m = 300$ kg.

#### Solution

En rapprochant le moment d'inertie donné de la masse de Q23 :

$$J_{1} = \frac{\pi \rho H R^{4}}{2} = \frac{R^{2}}{2} \times \rho \pi R^{2} H = \frac{m R^{2}}{2}.$$

$$\boxed{J_{1} = \frac{m R^{2}}{2}.}$$

Application numérique avec $J_{1} = 3{,}0\ \mathrm{kg \cdot m^{2}}$ et $m = 300$ kg :

$$R^{2} = \frac{2J_{1}}{m} = \frac{2 \times 3{,}0}{300} = 0{,}02\ \mathrm{m^{2}},$$

d'où

$$\boxed{R = \sqrt{0{,}02} \approx 0{,}141\ \mathrm{m} \approx 14\ \mathrm{cm}.}$$

**II.2 — Auto-décharge**

Rappel de cours : pour un solide en rotation autour d'un axe fixe, le théorème du moment cinétique projeté sur cet axe s'écrit $\frac{d}{dt}(J\omega) = \mathcal{M}_{\text{ext}}$ (axe), où $\mathcal{M}_{\text{ext}}$ est le moment des actions extérieures par rapport à l'axe. Rappel aussi : une équation différentielle linéaire du premier ordre $y' + a y = b$ (avec $a, b$ constants) a pour solution générale $y(t) = K e^{-at} + y_p$, où $y_p$ est une solution particulière constante.

### Q25

> [!INDICATION]
> Un couple résistant constant (frottement « sec ») vient des contacts solides ; un couple proportionnel à la vitesse (frottement « visqueux ») vient des fluides cisaillés. Lister les organes du dispositif concernés.

#### Solution

- Le **frottement sec** (couple résistant constant $C_{s}$) provient des contacts entre solides : contacts entre éléments roulants, cages et bagues des roulements qui réalisent la liaison pivot (résistance au roulement, glissements), joints d'étanchéité frottant sur l'arbre.
- Le **frottement visqueux** (couple $C_{v} = \mu \omega$, proportionnel à la vitesse) provient des fluides cisaillés au voisinage des parties tournantes : lubrifiant (huile) des roulements et air de l'enceinte (pertes aérodynamiques). On peut aussi y rattacher les pertes par courants de Foucault dans les parties conductrices en mouvement dans un champ magnétique.

### Q26

> [!INDICATION]
> Isoler le cylindre 1 et faire le bilan des actions extérieures. Quelle démarche de mécanique du solide s'applique à un solide en rotation autour d'un axe fixe ?

> [!INDICATION]
> Appliquer le théorème du moment cinétique au point fixe $O$, projeté sur $(O, \vec z_0)$ : le moment cinétique vaut $J_1\omega$ ; seuls les couples axiaux contribuent au moment. Remplacer $C_v = \mu\omega$.

#### Solution

On isole le **cylindre 1**. Bilan des actions extérieures qui lui sont appliquées : son poids $m\vec g$ (appliqué en $G$, sur l'axe de rotation), les actions de la liaison pivot avec le bâti 0 (supposée parfaite : ses frottements sont modélisés à part ; le moteur/générateur n'agit pas pendant le stockage), et le couple résistant $\vec C_{res} = -(C_{s} + C_{v})\,\vec z_{0} = -(C_{s} + \mu\omega)\,\vec z_{0}$.

Démarche : on applique le **théorème du moment cinétique** au solide 1 dans le référentiel galiléen $\mathcal{R}_{0}$, au point fixe $O$, en projetant sur l'axe $(O, \vec z_{0})$ :

$$\frac{d}{dt}\left(\vec \sigma_{O}(1/\mathcal{R}_{0}) \cdot \vec z_{0}\right) = \vec{\mathcal{M}}_{O}(\text{actions extérieures}) \cdot \vec z_{0}.$$

Le moment cinétique scalaire vaut $J_{1}\omega$ et le moment des actions extérieures vaut $-(C_{s} + \mu\omega)$ (le poids et les actions de la liaison pivot ont un moment nul suivant $\vec z_{0}$), d'où :

$$J_{1}\frac{d\omega}{dt} = -C_{s} - \mu\omega,$$

soit

$$\boxed{J_{1}\frac{d\omega}{dt} + \mu\omega = -C_{s}. \quad (3)}$$

> [!METHODE]
> Pour un solide en rotation autour d'un axe fixe, le réflexe est le théorème du moment cinétique projeté sur l'axe : $J \frac{d\omega}{dt} = \sum \mathcal{M}_{\text{ext, axe}}$.

### Q27

> [!INDICATION]
> (3) est linéaire du premier ordre à coefficients constants : chercher une solution particulière constante, puis écrire la solution générale avec l'exponentielle.

> [!INDICATION]
> Déterminer la constante avec $\omega(0) = \omega_{\max}$.

#### Solution

L'équation (3) est une équation différentielle linéaire du premier ordre, à coefficients constants. Une solution particulière constante est $\omega_{p} = -\dfrac{C_{s}}{\mu}$. La solution générale est :

$$\omega(t) = K e^{-\mu t / J_{1}} - \frac{C_{s}}{\mu}.$$

La condition initiale $\omega(0) = \omega_{\max}$ donne $K = \omega_{\max} + \dfrac{C_{s}}{\mu}$, d'où :

$$\boxed{\omega(t) = \left(\omega_{\max} + \frac{C_{s}}{\mu}\right) e^{-\mu t / J_{1}} - \frac{C_{s}}{\mu}.}$$

### Q28

> [!INDICATION]
> Écrire la condition $\omega(\Delta t) = \omega_{\min}$ dans la solution de Q27, isoler l'exponentielle, puis passer au logarithme.

#### Solution

On écrit $\omega(\Delta t) = \omega_{\min}$ dans la solution de Q27 :

$$\omega_{\min} + \frac{C_{s}}{\mu} = \left(\omega_{\max} + \frac{C_{s}}{\mu}\right) e^{-\mu \Delta t / J_{1}},$$

d'où

$$e^{-\mu \Delta t / J_{1}} = \frac{\omega_{\min} + C_{s}/\mu}{\omega_{\max} + C_{s}/\mu},$$

et, en passant au logarithme :

$$\boxed{\Delta t = \frac{J_{1}}{\mu}\ \ln\left(\frac{\omega_{\max} + C_{s}/\mu}{\omega_{\min} + C_{s}/\mu}\right).}$$

Le logarithme est bien positif puisque $\omega_{\max} > \omega_{\min}$.

### Q29

> [!INDICATION]
> Convertir $10^4$ secondes en heures (diviser par 3600). Conclure en comparant à la durée de stockage visée sur une journée.

#### Solution

$$\Delta t \simeq 1 \times 10^{4}\ \mathrm{s} = \frac{10^{4}}{3600}\ \mathrm{h} \approx 2{,}8\ \mathrm{h} \approx 2\ \mathrm{h}\ 47\ \mathrm{min}.$$

**Conclusion** : avec un guidage par roulements, le volant s'autodécharge en environ 2,8 heures, durée très inférieure à la durée de stockage visée sur une journée. Il faut donc réduire les frottements, par exemple en remplaçant les roulements par des paliers magnétiques fonctionnant dans une enceinte sous vide — c'est l'objet de la partie III.

## Partie III — Contrôle des paliers magnétiques

Rappel de cours : le principe fondamental de la dynamique dans un référentiel galiléen s'écrit $m\vec a = \sum \vec F_{\text{ext}}$. En Laplace, avec des conditions initiales nulles, $\mathcal{L}(\ddot z) = p^2 Z(p)$. Un système linéaire est stable si tous les pôles de sa fonction de transfert sont à partie réelle strictement négative.

### Q30

> [!INDICATION]
> Isoler le volant 1, lister les actions extérieures (les paliers radiaux n'agissent pas suivant $\vec z_0$), puis appliquer le PFD dans le référentiel galiléen en projetant sur $\vec z_0$.

> [!INDICATION]
> L'accélération de 1 est $\ddot z(t)\,\vec z_0$ ; identifier $z(t)$ à la position de $G$ suivant $\vec z_0$. Diviser par $m$.

#### Solution

On isole le **volant 1**. Bilan des actions extérieures : son poids $\vec F_{pes \to 1} = -mg\,\vec z_{0}$ (appliqué en $G$) et l'action du palier magnétique axial $\vec F_{a \to 1} = (k_{i}\,i(t) + k_{a}\,z(t))\,\vec z_{0}$. Les paliers radiaux assurent le centrage du volant : leurs actions sont radiales et n'interviennent pas dans le mouvement axial (les frottements sont négligés ici).

Démarche : on applique le **principe fondamental de la dynamique** au solide 1 dans le référentiel $\mathcal{R}_{0}$ supposé galiléen :

$$m\,\vec a_{1/\mathcal{R}_{0}} = \vec F_{pes \to 1} + \vec F_{a \to 1}.$$

En projetant sur $\vec z_{0}$, avec $\vec a_{1/\mathcal{R}_{0}} = \ddot z(t)\,\vec z_{0}$ :

$$m\,\ddot z(t) = -mg + k_{i}\,i(t) + k_{a}\,z(t),$$

soit

$$\boxed{\ddot z(t) = -g + \frac{k_{i}}{m}\,i(t) + \frac{k_{a}}{m}\,z(t). \quad (4)}$$

> [!METHODE]
> En mécanique, toujours commencer par « isoler le solide, faire le bilan des actions extérieures, choisir le référentiel (galiléen), appliquer le PFD ou le TMC » — et détailler ces étapes à la copie.

### Q31

> [!INDICATION]
> À l'équilibre, $z = z_{eq}$ et $i = i_{eq}$ sont constants : que vaut $\ddot z$ ? Écrire (4) dans ce cas et isoler $i_{eq}$.

#### Solution

À la position d'équilibre $z = z_{eq}$ avec le courant $i = i_{eq}$, on a $\ddot z = 0$. L'équation (4) donne alors :

$$0 = -g + \frac{k_{i}}{m}\,i_{eq} + \frac{k_{a}}{m}\,z_{eq},$$

d'où

$$\boxed{i_{eq} = \frac{mg - k_{a}\,z_{eq}}{k_{i}}.}$$

### Q32

> [!INDICATION]
> Poser $z = z_{eq} + \Delta z$ et $i = i_{eq} + \Delta i$, retrancher l'équation d'équilibre à (4) : obtenir une équation sur $\Delta z$ et $\Delta i$ seuls.

> [!INDICATION]
> Passer en Laplace avec CI nulles ($\mathcal{L}(\Delta\ddot z) = p^2 \Delta Z(p)$), factoriser, et mettre sous la forme $-\frac{k_i}{k_a}\cdot\frac{1}{1 - (m/k_a)p^2}$.

#### Solution

Posons $z = z_{eq} + \Delta z$ et $i = i_{eq} + \Delta i$. En retranchant l'équation d'équilibre (Q31) à l'équation (4), et comme $\ddot z = \Delta\ddot z$ :

$$\Delta\ddot z(t) = \frac{k_{i}}{m}\,\Delta i(t) + \frac{k_{a}}{m}\,\Delta z(t).$$

Passage dans le domaine de Laplace avec des conditions initiales nulles :

$$p^{2}\,\Delta Z(p) = \frac{k_{i}}{m}\,\Delta I(p) + \frac{k_{a}}{m}\,\Delta Z(p),$$

soit

$$\left(p^{2} - \frac{k_{a}}{m}\right)\Delta Z(p) = \frac{k_{i}}{m}\,\Delta I(p),$$

donc

$$\frac{\Delta Z(p)}{\Delta I(p)} = \frac{k_{i}/m}{p^{2} - k_{a}/m} = \frac{k_{i}}{m p^{2} - k_{a}},$$

et finalement, en factorisant $-k_{a}$ au dénominateur :

$$\boxed{\frac{\Delta Z(p)}{\Delta I(p)} = -\frac{k_{i}}{k_{a}} \cdot \frac{1}{1 - \frac{m}{k_{a}}p^{2}}. \quad (5)}$$

> [!PIEGE]
> Le signe moins vient du réarrangement $p^2 - k_a/m = -(k_a/m)(1 - (m/k_a)p^2)$ : ne pas l'oublier. Ce n'est pas lui qui signale l'instabilité, mais le signe « − » devant $p^2$ au dénominateur (coefficients de signes contraires, voir Q33).

### Q33

> [!INDICATION]
> Calculer les pôles de (5) (racines du dénominateur) : que vaut le pôle positif ? Rappeler le critère de stabilité d'un système linéaire.

> [!INDICATION]
> Interprétation physique : si $\Delta z > 0$, que fait la force magnétique $k_a \Delta z$ ?

#### Solution

La fonction de transfert (5) admet deux pôles, racines de $1 - \dfrac{m}{k_{a}}p^{2} = 0$, soit $p = \pm \sqrt{k_{a}/m}$. Le pôle $p = +\sqrt{k_{a}/m}$ est réel strictement positif : la réponse du système diverge exponentiellement. Le comportement du palier magnétique est donc **intrinsèquement instable** en boucle ouverte.

Interprétation physique : si le volant monte ($\Delta z > 0$), la force magnétique $k_{a}\,\Delta z$ augmente et pousse le volant encore plus vers le haut — c'est une rétroaction positive.

> [!METHODE]
> Critère de stabilité : un système linéaire autonome est stable si et seulement si tous les pôles de sa fonction de transfert sont à partie réelle strictement négative. Ici, un pôle réel positif suffit à conclure.

### Q34

> [!INDICATION]
> Le système étant instable en boucle ouverte, le stabiliser en boucle fermée : mesurer la sortie, comparer à la consigne, corriger, agir sur l'entrée. Quels composants (capteur, comparateur, correcteur, amplificateur) placer dans la boucle ?

> [!INDICATION]
> Dessiner le schéma-bloc : consigne $z_{eq}$ → écart → correcteur $C(p)$ → courant $i$ → palier (fonction de transfert (5)) → $z$ → capteur → retour.

#### Solution

Il faut **asservir la position axiale** : mesurer $z(t)$ à l'aide d'un capteur de position, comparer la mesure à la consigne $z_{eq}$, faire traiter l'écart par un **correcteur** (par exemple un correcteur PID) qui élabore la commande, puis piloter le courant $i(t)$ du bobinage par un amplificateur de puissance. En boucle fermée, le correcteur peut stabiliser le système malgré le pôle positif de la boucle ouverte.

Schéma-bloc de l'asservissement :

```text
                    ┌─────────────────┐        ┌───────────────┐           ┌───────────────────────┐
 z_eq ──►(+)── ε ──►│ Correcteur C(p) ├── u ──►│ Amplificateur ├── i(t) ──►│ Palier + volant : (5) ├──┬──► z(t)
          ▲ −       └─────────────────┘        └───────────────┘           └───────────────────────┘  │
          │                                 ┌─────────────────────┐                                   │
          └─────────── z mesurée ───────────┤ Capteur de position │◄──────────────────────────────────┘
                                            └─────────────────────┘
```

Lecture du schéma : $\varepsilon$ est l'écart entre la consigne $z_{eq}$ et la position mesurée, $u$ la commande élaborée par le correcteur. Le bloc « Palier + volant » est décrit, en variations autour de l'équilibre, par la fonction de transfert (5).

> [!METHODE]
> Dès qu'un système est instable en boucle ouverte (pôle à partie réelle positive), la démarche standard est l'asservissement : capteur + comparateur + correcteur + actionneur, avec un retour de la sortie sur l'entrée.

## Bilan

- **Partie I** : le polynôme $g$ a un minimum vers 4 h 30 ($g \approx 34$) et un maximum vers 19 h 30 ($g \approx 68$), alors que la courbe réelle de la figure 1 a son creux vers 4 h (environ 37 000 MW) et son maximum en milieu de journée (environ 53 500 MW) : $g$ ne rend compte que du creux nocturne, ce modèle n'est pas satisfaisant. L'interpolation de Lagrange fournit l'unique polynôme $Q = \sum f(a_i)L_i$ de $\mathbb{R}_n[X]$ passant par les $n+1$ points $(a_i, f(a_i))$ ; les $L_i$ forment une base de $\mathbb{R}_n[X]$. L'approximation au sens des moindres carrés est caractérisée par l'orthogonalité $\langle f-P, R\rangle = 0$ pour tout $R \in \mathbb{R}_n[X]$, obtenue en faisant tendre $t \to 0^{\pm}$ ; elle existe (matrice de Hilbert inversible) et est unique ; ses coefficients vérifient le système de Hilbert $H_{n+1}A = B$ avec $(H_{n+1})_{kj} = \frac{1}{k+j+1}$.
- **Partie II** : $E_c = \frac{1}{2}J_1\omega^2$ ; stocker $1{,}0\times10^7$ J entre $1000\pi$ et $\frac{4000\pi}{3}$ rad/s demande $J_1 = \frac{180}{7\pi^2} \approx 2{,}6\ \mathrm{kg\cdot m^2}$ (on retient 3,0 avec la marge), d'où un volant de 300 kg et de rayon $R = \sqrt{2J_1/m} \approx 14$ cm. Avec des frottements sec et visqueux, le théorème du moment cinétique donne $J_1\dot\omega + \mu\omega = -C_s$, de solution $\omega(t) = (\omega_{\max} + C_s/\mu)e^{-\mu t/J_1} - C_s/\mu$, et une auto-décharge en $\Delta t = \frac{J_1}{\mu}\ln\frac{\omega_{\max}+C_s/\mu}{\omega_{\min}+C_s/\mu} \approx 10^4$ s $\approx 2{,}8$ h, insuffisante pour un stockage journalier.
- **Partie III** : le PFD donne $\ddot z = -g + \frac{k_i}{m}i + \frac{k_a}{m}z$ ; à l'équilibre $i_{eq} = \frac{mg - k_a z_{eq}}{k_i}$ ; la fonction de transfert en boucle ouverte $\frac{\Delta Z}{\Delta I} = -\frac{k_i}{k_a}\cdot\frac{1}{1 - (m/k_a)p^2}$ a un pôle réel positif $p = \sqrt{k_a/m}$ : le palier est intrinsèquement instable, d'où la nécessité d'un asservissement de position en boucle fermée (capteur, comparateur, correcteur, amplificateur).

Méthodes à retenir : étudier le signe d'un trinôme par son discriminant ; interpolation de Lagrange = base évaluatrice (liberté par évaluation aux $a_k$, unicité par le lemme des racines) ; moindres carrés = orthogonalité de l'erreur, obtenue en développant $\|f - P - tR\|^2$ et en faisant tendre $t \to 0^{\pm}$ ; matrice de Hilbert symétrique donc diagonalisable ; conversion tr/min → rad/s ; théorème du moment cinétique projeté sur l'axe pour un solide en rotation ; équation différentielle linéaire d'ordre 1 (solution particulière + exponentielle) ; Laplace avec CI nulles pour la fonction de transfert ; stabilité = signe de la partie réelle des pôles ; asservissement en boucle fermée pour stabiliser un système instable.

Prérequis à revoir si besoin : signe d'un trinôme et tableau de variation ; bases et dimension de $\mathbb{R}_n[X]$ ; axiomes d'un produit scalaire ; théorème spectral ; énergie cinétique de rotation et moment d'inertie ; théorème du moment cinétique ; équations différentielles linéaires du premier ordre ; transformée de Laplace et fonctions de transfert ; critères de stabilité.
