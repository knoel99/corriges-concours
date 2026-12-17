# Bac général Terminale — Mathématiques (spécialité) — Asie sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d6b7f3bd3a378539a922e130c419f50b2dcef6a#diff-d1a4fb62a5264f38481626a422276af1df2add2780dd61c46548cf9117e29e71) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat traite trois des quatre exercices proposés. Chaque exercice vaut 7 points et le total est ramené sur 20. La calculatrice en mode examen actif ou sans mémoire est autorisée.

Le corrigé couvre les quatre exercices. Ils portent sur la géométrie de l’espace, l’étude d’une fonction logarithme, les probabilités conditionnelles et la loi binomiale, puis une suite récurrente et sa programmation.

## Exercice 1

### Q1

#### Solution

**a.** On soustrait les coordonnées de l’origine à celles de l’extrémité de chaque vecteur.

$$\boxed{\overrightarrow{AB}=(5\,;\,1\,;\,0)}$$

$$\boxed{\overrightarrow{DC}=(5\,;\,1\,;\,0)}$$

$$\boxed{\overrightarrow{AD}=(-1\,;\,5\,;\,-4)}$$

**b.** Le produit scalaire $\overrightarrow{AB}\cdot\overrightarrow{AD}$ vaut $-5+5$, donc zéro. Ces deux vecteurs sont non nuls et déterminent un angle droit. De plus, $\overrightarrow{AB}=\overrightarrow{DC}$, donc $ABCD$ est un parallélogramme. Puisqu’il possède un angle droit, **c’est un rectangle**.

**c.** Dans le repère orthonormé, on obtient $AB=\sqrt{26}$ et $AD=\sqrt{42}$. L’aire est le produit de ces longueurs.

$$\mathcal A(ABCD)=\sqrt{26}\,\sqrt{42}$$

$$\boxed{\mathcal A(ABCD)=2\sqrt{273}\ \text{unités d’aire}}$$

### Q2

#### Solution

**a.** Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AD}$ sont non nuls et orthogonaux. Ils sont donc non colinéaires. **Les points $A$, $B$ et $D$ définissent un plan.**

**b.** Pour $\vec n=(-2\,;\,10\,;\,13)$, on calcule les produits scalaires suivants.

$$\vec n\cdot\overrightarrow{AB}=-10+10$$

$$\vec n\cdot\overrightarrow{AD}=2+50-52$$

Ils sont tous deux nuls. Comme $\vec n$ est non nul, **il est normal au plan $(ABD)$**.

**c.** Une équation du plan est de la forme $-2x+10y+13z=d$. En utilisant le point $A$, on trouve $d=6+10+39$. On obtient donc l’équation

$$\boxed{-2x+10y+13z=55}$$

### Q3

#### Solution

**a.** La droite $\Delta$ passe par $K$ et admet $\vec n$ pour vecteur directeur. Une représentation paramétrique, avec $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=-3-2t\\
y=14+10t\\
z=14+13t
\end{cases}}
$$

**b.** Le projeté $I$ est l’intersection de $\Delta$ et de $(ABD)$. En substituant les coordonnées de la droite dans l’équation du plan, on obtient

$$328+273t=55$$

D’où $t=-1$ et **$I(-1\,;\,4\,;\,1)$**.

**c.** Le rectangle $ABCD$ est dans le plan $(ABD)$, donc la hauteur est $KI$. On a $\overrightarrow{KI}=(2\,;\,-10\,;\,-13)$, d’où

$$KI=\sqrt{2^2+(-10)^2+(-13)^2}$$

$$\boxed{KI=\sqrt{273}\ \text{unités de longueur}}$$

### Q4

#### Solution

En utilisant l’aire du rectangle et la distance de $K$ au plan de base, on obtient

$$V=\frac{\mathcal A(ABCD)\,KI}{3}$$

$$V=\frac{2\sqrt{273}\,\sqrt{273}}{3}$$

$$\boxed{V=182\ \text{unités de volume}}$$

## Exercice 2 — Partie A

### Q1

#### Solution

Au voisinage de l’abscisse 5, la courbe $\mathcal C_2$ décroît. Si elle représentait $f$, on aurait $f'(5)\le 0$. L’ordonnée de $\mathcal C_1$ en 5 est positive.

**La courbe $\mathcal C_1$ représente donc $f$. La courbe $\mathcal C_2$ représente $f'$.**

### Q2

#### Solution

La droite horizontale d’équation $y=3$ coupe $\mathcal C_1$ en un seul point sur le graphique. **La solution lue est d’environ $5{,}6$.** La partie B justifie l’unicité sur tout le domaine.

### Q3

#### Solution

La courbe de $f'$ est décroissante sur le graphique. La lecture indique que **$f$ est concave sur $]3\,;\,+\infty[$**, ce que confirme la partie B.

## Exercice 2 — Partie B

### Q1

#### Solution

$$x^2-x-6=(x-3)(x+2)$$

Si $x$ appartient à $I=]3\,;\,+\infty[$, les deux facteurs sont strictement positifs. **Le logarithme est donc bien défini sur $I$.**

### Q2

#### Solution

Lorsque $x$ tend vers 3 par valeurs supérieures, le trinôme tend vers zéro par valeurs positives. Par composition avec le logarithme,

$$\boxed{\lim_{x\to 3^+}f(x)=-\infty}$$

Lorsque $x$ tend vers $+\infty$, chacun des deux facteurs tend vers $+\infty$, donc leur produit aussi. Par composition,

$$\boxed{\lim_{x\to +\infty}f(x)=+\infty}$$

**La droite d’équation $x=3$ est une asymptote verticale à la courbe de $f$.**

### Q3

#### Solution

**a.** Le trinôme $u(x)=x^2-x-6$ est dérivable et strictement positif sur $I$. En utilisant $(\ln u)'=u'/u$ avec $u'(x)=2x-1$, on obtient pour tout $x\in I$

$$\boxed{f'(x)=\frac{2x-1}{x^2-x-6}}$$

**b.** Le numérateur $2x-1$ et le dénominateur $x^2-x-6$ sont strictement positifs sur $I$. Par conséquent, **$f$ est strictement croissante sur $I$**.

$$
\begin{array}{c|cccc}
x & 3 & & & +\infty \\
\hline
f'(x) & \Vert & & + & \\
\hline
f(x) & \Vert & -\infty & \nearrow & +\infty
\end{array}
$$

### Q4

#### Solution

**a.** La fonction $f$ est continue sur $[5\,;\,6]$ et strictement croissante sur $I$. On a $f(5)=\ln 14$, soit environ 2,6391. On a aussi $f(6)=\ln 24$, soit environ 3,1781.

Comme les images aux deux bornes encadrent strictement 3, le théorème des valeurs intermédiaires donne une solution dans $]5\,;\,6[$. La stricte croissance donne l’unicité. **La solution $\alpha$ est unique sur $I$.**

**b.** À la calculatrice, $f(5{,}63)$ vaut environ 2,99907, donc est inférieur à 3. De même, $f(5{,}64)$ vaut environ 3,00418, donc est supérieur à 3. Par stricte croissance de $f$, on obtient l’encadrement d’amplitude $10^{-2}$

$$\boxed{\alpha\in ]5{,}63\,;\,5{,}64[}$$

### Q5

#### Solution

**a.** La dérivation du quotient de Q3(a) donne, sur $I$,

$$f''(x)=\frac{2(x^2-x-6)-(2x-1)^2}{(x^2-x-6)^2}$$

Après développement du numérateur,

$$\boxed{f''(x)=\frac{-2x^2+2x-13}{(x^2-x-6)^2}}$$

**b.** Sur $I$, le numérateur s’écrit $-2x(x-1)-13$. Il est strictement négatif puisque $x$ et $x-1$ sont positifs.

Le dénominateur est strictement positif. Ainsi $f''$ est strictement négative sur $I$ et **$f$ est concave sur cet intervalle**.

## Exercice 3 — Partie 1

### Q1

#### Solution

Si Julien prend son bus de 8 h, il arrive à temps pour son vol. Ainsi

$$\boxed{P_B(V)=1}$$

### Q2

#### Solution

Le bus est manqué avec la probabilité $0{,}8$, donc pris avec la probabilité $0{,}2$. L’arbre pondéré est le suivant.

```text
Départ
├── 0,2 ── B
│   ├── 1   ── V
│   └── 0   ── non V
└── 0,8 ── non B
    ├── 0,5 ── V
    └── 0,5 ── non V
```

### Q3

#### Solution

Les événements $B$ et $\overline B$ forment une partition. La formule des probabilités totales donne

$$P(V)=P(B)P_B(V)+P(\overline B)P_{\overline B}(V)$$

$$P(V)=0{,}2\times 1+0{,}8\times 0{,}5$$

$$\boxed{P(V)=0{,}6}$$

### Q4

#### Solution

On cherche $P_V(B)$. Comme $B$ entraîne $V$, on a $P(B\cap V)=P(B)$. Ainsi

$$P_V(B)=\frac{P(B\cap V)}{P(V)}$$

$$P_V(B)=\frac{0{,}2}{0{,}6}$$

$$\boxed{P_V(B)=\frac13}$$

## Exercice 3 — Partie 2

### Q1

#### Solution

Pour chacun des 206 billets, la présence à l’embarquement constitue un succès de probabilité $1-0{,}05$, soit $0{,}95$. Les 206 épreuves de Bernoulli sont indépendantes et $X$ compte les succès.

$$\boxed{X\sim\mathcal B(206\,;\,0{,}95)}$$

### Q2

#### Solution

Le nombre moyen de passagers présents est l’espérance de $X$. Pour une loi binomiale de paramètres $n$ et $p$, elle vaut $np$.

$$E(X)=206\times0{,}95$$

$$\boxed{E(X)=195{,}7\ \text{passagers}}$$

### Q3

#### Solution

Pour exactement 201 présences, il y a 5 absences. Par la formule de la loi binomiale,

$$P(X=201)=\binom{206}{201}(0{,}95)^{201}(0{,}05)^5$$

On obtient environ $0{,}03063$, d’où l’arrondi demandé

$$\boxed{P(X=201)\approx 0{,}031}$$

### Q4

#### Solution

Pour obtenir $P(X\le 200)$, on additionne les probabilités des valeurs de $X$ de 0 à 200 inclus.

$$\sum_{k=0}^{200}\binom{206}{k}(0{,}95)^k(0{,}05)^{206-k}$$

La calculatrice donne environ $0{,}94775$, d’où

$$\boxed{P(X\le 200)\approx 0{,}948}$$

**Il y a environ $94{,}8\,\%$ de chances que tous les passagers qui se présentent puissent embarquer.**

### Q5

#### Solution

**a.** Les six probabilités fournies totalisent $0{,}99997$. En complétant à $1$ à la précision du tableau, on obtient

$$\boxed{P(Y=6)=0{,}00003}$$

**b.** La vente de 206 billets à 250 euros fournit une recette initiale de $51\,500$ euros. Pour chaque passager lésé, le remboursement et la pénalité réduisent cette recette de $250+600$ euros, soit $850$ euros. Par conséquent,

$$\boxed{C=51\,500-850Y}$$

**c.** À chaque valeur $y_i$ de $Y$ correspond le montant $51\,500-850y_i$, avec la même probabilité.

$$
\begin{array}{r|c}
\text{Valeur de }C\text{ (euros)} & \text{Probabilité} \\
\hline
51\,500 & 0{,}94775 \\
50\,650 & 0{,}03063 \\
49\,800 & 0{,}01441 \\
48\,950 & 0{,}00539 \\
48\,100 & 0{,}00151 \\
47\,250 & 0{,}00028 \\
46\,400 & 0{,}00003
\end{array}
$$

En additionnant les produits $iP(Y=i)$ pour $i$ de 0 à 6, on trouve

$$E(Y)=0{,}08324$$

Par linéarité de l’espérance,

$$E(C)=51\,500-850E(Y)$$

$$E(C)=51\,429{,}246\ \text{euros}$$

**L’espérance du chiffre d’affaires vaut $51\,429$ euros à l’euro près.**

**d.** En vendant 200 billets, tous les passagers présents peuvent embarquer. Le chiffre d’affaires vaut alors $200\times 250$, soit $50\,000$ euros. **Avec le surbooking, le chiffre d’affaires moyen est supérieur d’environ $1\,429$ euros par vol.**

## Exercice 4

### Q1

#### Solution

**a.** On applique deux fois la relation de récurrence.

$$p_1=0{,}3+0{,}7\times(0{,}3)^2$$

$$\boxed{p_1=0{,}363}$$

$$p_2=0{,}3+0{,}7\times(0{,}363)^2$$

$$\boxed{p_2=0{,}3922383}$$

La probabilité d’obtenir au plus une génération de descendants est de **$36{,}3\,\%$**. Celle d’en obtenir au plus deux est de **$39{,}22383\,\%$**.

**b.** L’événement « obtenir au moins 11 générations de descendants » est le contraire de « en obtenir au plus 10 ». Sa probabilité est donc $1-p_{10}$. La récurrence donne $p_{10}\approx 0{,}42802018$, en accord avec le tableur. **La probabilité cherchée vaut $0{,}572$ à $10^{-3}$ près.**

**c.** Les valeurs du tableur augmentent et se rapprochent de $0{,}429$ environ. **On conjecture que la suite $(p_n)$ est croissante et convergente.**

### Q2

#### Solution

**a.** À chaque rang, on veut établir $p_n\ge 0$, $p_n\le p_{n+1}$ et $p_{n+1}\le 0{,}5$.

Au rang $0$, $p_0=0{,}3$ et $p_1=0{,}363$ vérifient ces trois inégalités.

Supposons-les vraies au rang $n$. La fonction $g:x\mapsto 0{,}3+0{,}7x^2$ est croissante sur $[0\,;\,0{,}5]$, car la fonction carré y est croissante. En appliquant $g$ à l’inégalité entre $p_n$ et $p_{n+1}$, on obtient

$$p_{n+1}\le p_{n+2}$$

De même, $p_{n+2}$ est au plus $g(0{,}5)$, qui vaut 0,475 et est inférieur à 0,5. Enfin, $p_{n+1}$ est positif ou nul par hypothèse. **La propriété est donc vraie pour tout entier naturel $n$, par récurrence.**

**b.** La suite $(p_n)$ est croissante et majorée par $0{,}5$. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q3

#### Solution

**a.** Les suites $(p_n)$ et $(p_{n+1})$ ont la même limite $L$. Par continuité de la fonction $g$, le passage à la limite dans la récurrence donne

$$L=0{,}3+0{,}7L^2$$

Donc

$$\boxed{0{,}7L^2-L+0{,}3=0}$$

**b.** Après multiplication par 10, l’équation est $7x^2-10x+3=0$. On utilise la factorisation suivante.

$$7x^2-10x+3=(7x-3)(x-1)$$

Les racines sont $\frac37$ et $1$. Comme $L$ appartient à $[0\,;\,0{,}5]$, on retient

$$\boxed{L=\frac37}$$

### Q4

#### Solution

Pour $n\ge 1$, la liste contient d’abord $p_0$. Chacune des $n-1$ itérations calcule et ajoute le terme suivant. La liste renvoyée contient donc $p_0$ jusqu’à $p_{n-1}$.

```python
def suite(n):
    p = 0.3
    s = [p]
    for i in range(n - 1):
        p = 0.3 + 0.7 * p**2
        s.append(p)
    return (s)
```

## Bilan

Le projeté orthogonal relie l’équation du plan au calcul du volume. Les signes des dérivées justifient les lectures graphiques. Dans l’étude du surbooking, la loi binomiale décrit les présences et l’espérance compare les recettes. La récurrence établit la convergence de la suite et son encadrement permet de choisir la bonne racine de l’équation limite.
