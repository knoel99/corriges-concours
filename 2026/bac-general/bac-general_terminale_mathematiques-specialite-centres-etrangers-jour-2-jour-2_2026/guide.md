# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba9e9fcd32d9e8edd427541a93d6153ad5128ab6#diff-a9e9bce8d93dca638625148565c97030dacff2d1a65a34fb7863e5f71b5df626) |

## Présentation du sujet

L’épreuve de quatre heures comporte quatre exercices indépendants. Le sujet autorise la calculatrice avec le mode examen actif ou une calculatrice sans mémoire de type collège.

- **Exercice 1 (4 points)** — Définir un plan dans l’espace, calculer un angle puis déterminer un point à une distance donnée de ce plan.
- **Exercice 2 (4 points)** — Construire un arbre, utiliser une loi binomiale puis encadrer la probabilité portant sur une moyenne.
- **Exercice 3 (6 points)** — Étudier un point fixe, établir la convergence d’une suite récurrente et interpréter une sortie Python.
- **Exercice 4 (6 points)** — Associer des courbes, résoudre une équation différentielle, calculer une aire et compter des tangentes.

Les premiers calculs de géométrie et de probabilités sont courts. Réserver du temps à la récurrence, aux deux intégrations par parties et au dénombrement des tangentes. En cas de blocage, reprendre la recherche avec une indication avant de consulter la solution.

## Exercice 1

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. La norme d’un vecteur est la racine carrée de son produit scalaire avec lui-même.

### Q1

> [!INDICATION]
> Former deux vecteurs de même origine. Comparer leurs premières coordonnées pour tester la colinéarité.

#### Solution

En retranchant les coordonnées de $A$ à celles de $B$, puis à celles de $C$, on trouve

$$
\overrightarrow{AB}=\begin{pmatrix}1\\1\\-4\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}0\\1\\-2\end{pmatrix}
$$

Les multiples du vecteur non nul $\overrightarrow{AC}$ ont une première coordonnée nulle. Celle de $\overrightarrow{AB}$ vaut $1$. Le point $A$ et ces deux vecteurs non colinéaires déterminent donc **le plan $(ABC)$**.

### Q2

> [!INDICATION]
> Tester l’orthogonalité de $\vec n$ avec les deux directions mises en évidence à la question précédente.

#### Solution

On calcule les produits scalaires de $\vec n$ avec les deux directions du plan.

$$
\vec n\cdot\overrightarrow{AB}=4\times1+4\times1+2\times(-4)
$$

$$
\vec n\cdot\overrightarrow{AC}=4\times0+4\times1+2\times(-2)
$$

Les deux produits valent $0$. **Le vecteur non nul $\vec n$ est donc normal au plan $(ABC)$.**

### Q3

> [!INDICATION]
> Prendre $M(x;y;z)$ et traduire l’appartenance au plan par l’orthogonalité entre $\overrightarrow{AM}$ et le vecteur normal.

#### Solution

L’appartenance au plan équivaut à $\vec n\cdot\overrightarrow{AM}=0$. En utilisant les coordonnées de $\overrightarrow{AM}$, on trouve

$$
\vec n\cdot\overrightarrow{AM}=4(x-1)+4y+2(z-3)
$$

En annulant cette expression, on obtient

$$
4x+4y+2z-10=0
$$

Une division par $2$ donne l’équation équivalente

$$
\boxed{2x+2y+z-5=0}
$$

### Q4

> [!INDICATION]
> Substituer les trois coordonnées de $H$ dans le membre de gauche de l’équation du plan.

#### Solution

Avec les coordonnées $(0;2;1)$ de $H$, le membre de gauche vaut

$$
2\times0+2\times2+1-5=0
$$

**Le point $H$ appartient donc à $(ABC)$.**

### Q5

> [!INDICATION]
> Le sommet de l’angle est $A$. Exprimer le cosinus par le produit scalaire des vecteurs dirigés de $A$ vers $B$ et de $A$ vers $H$.

#### Solution

Le vecteur $\overrightarrow{AH}$ a pour coordonnées $(-1;2;-2)$. On calcule

$$
\overrightarrow{AB}\cdot\overrightarrow{AH}=1\times(-1)+1\times2+(-4)\times(-2)
$$

Ce produit scalaire vaut $9$. Les normes s’obtiennent à partir des carrés des coordonnées.

$$
\lVert\overrightarrow{AB}\rVert=\sqrt{1+1+16}
$$

$$
\lVert\overrightarrow{AH}\rVert=\sqrt{1+4+4}
$$

On obtient $3\sqrt2$ pour la première norme et $3$ pour la seconde. D’où

$$
\cos(\widehat{BAH})=\frac{\overrightarrow{AB}\cdot\overrightarrow{AH}}{\lVert\overrightarrow{AB}\rVert\,\lVert\overrightarrow{AH}\rVert}
$$

$$
\cos(\widehat{BAH})=\frac{9}{3\sqrt2\times3}
$$

Ce cosinus vaut $\sqrt2/2$. Sur l’intervalle des angles géométriques, de $0^\circ$ à $180^\circ$, **l’angle $\widehat{BAH}$ mesure donc $45^\circ$**.

### Q6

> [!INDICATION]
> Une droite orthogonale à un plan est dirigée par un vecteur normal à ce plan. Écrire ensuite la relation vectorielle entre $H$ et un point courant de la droite.

#### Solution

Pour un point $M(x;y;z)$ de la droite, $\overrightarrow{HM}=t\vec n$ avec $t\in\mathbb R$. En ajoutant les coordonnées de $t\vec n$ à celles de $H$, on obtient

$$
\begin{cases}
x=4t\\
y=2+4t\\
z=1+2t
\end{cases}
$$

### Q7

> [!INDICATION]
> Repérer le pied de la perpendiculaire menée de $S$ au plan. Exprimer la distance à ce pied à l’aide de $t$, puis utiliser le signe de l’abscisse.

#### Solution

La droite qui porte $S$ est perpendiculaire à $(ABC)$ et passe par $H$, qui appartient au plan. Ainsi $H$ est le projeté orthogonal de $S$ et la distance cherchée est $HS$.

Comme $\overrightarrow{HS}=t\vec n$, l’homogénéité de la norme donne

$$
HS=|t|\sqrt{4^2+4^2+2^2}
$$

$$
HS=6|t|
$$

La distance imposée donne $|t|=1$. Les paramètres $t=-1$ et $t=1$ produisent des abscisses de signes opposés puisque $x_S=4t$. Seul $t=1$ convient. **On obtient $S(4;6;3)$.**

## Exercice 2 — Partie A

Dans un arbre pondéré, la probabilité d’un chemin complet est le produit de ses poids. Quand plusieurs chemins incompatibles réalisent le même événement, on additionne les probabilités de ces chemins.

### Q1

> [!INDICATION]
> Placer les classes d’âge au premier niveau et les réponses relatives à la publication au second. À chaque nœud, les probabilités des branches sortantes ont pour somme $1$.

#### Solution

On place les proportions de chaque classe d’âge au premier niveau, puis les probabilités conditionnelles au second. Pour une classe $T$, le poids complémentaire vaut $P_T(\overline R)=1-P_T(R)$.

```text
Départ
├─ 0,21 → J
│  ├─ 0,70 → R
│  └─ 0,30 → R̄
├─ 0,46 → M
│  ├─ 0,46 → R
│  └─ 0,54 → R̄
└─ 0,33 → S
   ├─ 0,15 → R
   └─ 0,85 → R̄
```

### Q2

> [!INDICATION]
> Suivre le chemin qui réalise les deux conditions simultanément. Dans l’interprétation, préciser à quelle population se rapporte la proportion.

#### Solution

On multiplie les poids du chemin qui passe par $M$ puis par $R$.

$$
P(M\cap R)=0{,}46\times0{,}46
$$

$$
\boxed{P(M\cap R)=0{,}2116}
$$

Il s’agit de $0{,}212$ au millième. **D’après les données, $21{,}16\,\%$ des habitants de France âgés d’au moins 15 ans ont entre 30 et 59 ans et ont déjà publié sur ce réseau social.**

### Q3.a

> [!INDICATION]
> Repérer tous les chemins qui aboutissent à $R$, puis appliquer la formule des probabilités totales.

#### Solution

Toute personne interrogée appartient à exactement une des trois classes d’âge $J$, $M$ et $S$. Les événements $J\cap R$, $M\cap R$ et $S\cap R$ sont donc disjoints.

Leur réunion est $R$. La formule des probabilités totales donne

$$
P(R)=P(J)P_J(R)+P(M)P_M(R)+P(S)P_S(R)
$$

$$
P(R)=0{,}21\times0{,}70+0{,}46\times0{,}46+0{,}33\times0{,}15
$$

$$
P(R)=0{,}4081
$$

**La probabilité d’avoir déjà publié est $0{,}408$ au millième.**

### Q3.b

> [!INDICATION]
> Identifier l’événement déjà réalisé. Dans la formule de probabilité conditionnelle, placer sa probabilité au dénominateur.

#### Solution

La personne a déjà publié. On cherche donc, parmi les personnes de $R$, la proportion de celles qui appartiennent aussi à $S$. La formule de probabilité conditionnelle donne

$$
P_R(S)=\frac{P(S\cap R)}{P(R)}
$$

$$
P_R(S)=\frac{0{,}33\times0{,}15}{0{,}4081}
$$

$$
\boxed{P_R(S)\approx0{,}121}
$$

> [!PIEGE]
> La donnée $0{,}15$ correspond à $P_S(R)$. Ici, on sait que la personne a déjà publié, donc on cherche $P_R(S)$. Garder $0{,}4081$ au dénominateur jusqu’à l’arrondi final.

## Exercice 2 — Partie B

Une loi binomiale compte les succès dans une répétition d’épreuves de Bernoulli indépendantes et de même probabilité de succès. Les deux paramètres sont le nombre d’épreuves et cette probabilité.

### Q1

> [!INDICATION]
> Décrire ce qui compte comme un succès, puis relever les deux paramètres dans le texte de la partie B.

#### Solution

Les 100 interrogations sont indépendantes. La probabilité de succès, avoir déjà publié, vaut $0{,}41$. Donc

$$
\boxed{X\sim\mathcal B(100\,;0{,}41)}
$$

### Q2

> [!INDICATION]
> Traduire « au moins la moitié » par une inégalité sur $X$, puis écrire l’événement complémentaire en tenant compte du fait que $X$ est entier.

#### Solution

Soit $A$ l’événement $\{X\geq50\}$. La valeur $50$ est incluse. D’après la loi binomiale,

$$
P(A)=\sum_{k=50}^{100}\binom{100}{k}(0{,}41)^k(0{,}59)^{100-k}
$$

Pour utiliser la fonction de cumul de la calculatrice, on peut passer par $\overline A$, qui correspond à $X\leq49$. On calcule alors

$$
P(A)=1-P(\overline A)
$$

$$
\boxed{P(A)\approx0{,}043}
$$

### Q3

> [!INDICATION]
> Appliquer la formule de l’espérance d’une loi binomiale. Pour l’interpréter, imaginer un grand nombre de répétitions du même sondage.

#### Solution

Si $X$ suit une loi $\mathcal B(n\,;p)$, son espérance vaut $np$.

$$
\mathbb E(X)=100\times0{,}41
$$

$$
\boxed{\mathbb E(X)=41}
$$

Sur un grand nombre de sondages réalisés de la même manière, **le nombre moyen par groupe de 100 de personnes ayant déjà publié est de 41**.

## Exercice 2 — Partie C

### Q1

> [!INDICATION]
> Calculer l’espérance et la variance de la moyenne $Y$ à partir de la loi commune des $X_i$.

> [!INDICATION]
> Centrer l’intervalle demandé sur l’espérance de $Y$. Appliquer l’inégalité de Bienaymé-Tchebychev à l’événement situé hors de cet intervalle.

#### Solution

Pour chacune des 150 villes, $X_i$ suit la loi $\mathcal B(100\,;0{,}41)$, d’espérance $41$. Pour une loi binomiale, la variance vaut $np(1-p)$. Ici,

$$
\operatorname{Var}(X_i)=100\times0{,}41\times0{,}59
$$

$$
\operatorname{Var}(X_i)=24{,}19
$$

Puisque $Y$ est la moyenne des $X_i$, la linéarité de l’espérance donne

$$
\mathbb E(Y)=\frac{150\times41}{150}
$$

On calcule la variance avec le carré du facteur $1/150$. En appliquant les conditions de tirages indépendants à l’ensemble des 150 sondages, on a l’indépendance des $X_i$ et les variances s’additionnent.

$$
\operatorname{Var}(Y)=\frac{\operatorname{Var}(X_1+\cdots+X_{150})}{150^2}
$$

$$
\operatorname{Var}(Y)=\frac{150\times24{,}19}{150^2}
$$

Soit $D$ l’événement $\{37<Y<45\}$. L’intervalle ouvert a pour centre $41$ et pour demi-largeur $4$. L’événement $\overline D$ correspond donc à un écart à l’espérance d’au moins $4$, bornes incluses.

L’inégalité de Bienaymé-Tchebychev majore la probabilité d’un écart à l’espérance d’au moins $r>0$ par $\operatorname{Var}(Y)/r^2$. Ici

$$
P(\overline D)\leq\frac{24{,}19}{150\times4^2}
$$

Le membre de droite est strictement inférieur à $0{,}02$. La probabilité de l’événement contraire vérifie donc

$$
\boxed{P(D)>0{,}98}
$$

## Exercice 3 — Partie A

Le signe de $g(x)=f(x)-x$ servira à comparer deux termes successifs de la suite.

### Q1

> [!INDICATION]
> Écrire $f$ comme le logarithme d’une fonction strictement positive sur l’intervalle. Dériver puis examiner le signe des deux termes du quotient.

#### Solution

Pour $x\geq2$, le polynôme $u(x)=3x^2+2x$ est strictement positif. La règle $(\ln u)'=u'/u$ donne

$$
f'(x)=\frac{6x+2}{3x^2+2x}
$$

Les deux termes du quotient sont strictement positifs. Donc **$f$ est strictement croissante sur $[2;+\infty[$**.

### Q2.a

> [!INDICATION]
> Pour appliquer le théorème des valeurs intermédiaires, trouver deux valeurs de signe opposé à l’aide de $g(2)$ et de la limite donnée.

> [!INDICATION]
> Utiliser la stricte décroissance pour l’unicité sur tout l’intervalle.

#### Solution

La fonction $g(x)=f(x)-x$ est continue sur $[2;+\infty[$. À la borne de gauche,

$$
g(2)=\ln(16)-2
$$

Cette valeur est positive, environ $0{,}773$. La limite en $+\infty$ vaut $-\infty$. On peut donc choisir $b>2$ tel que $g(b)<0$.

Le théorème des valeurs intermédiaires sur $[2;b]$ assure l’existence d’un zéro dans $]2;b[$. La stricte décroissance assure l’unicité sur $[2;+\infty[$. **L’équation $g(x)=0$ admet une unique solution $\alpha$.**

### Q2.b

> [!INDICATION]
> Utiliser une table de valeurs de $g$ pour trouver deux abscisses de même arrondi au centième qui encadrent le changement de signe.

#### Solution

La calculatrice donne

$$
g(4{,}047)\approx5{,}42\times10^{-5}
$$

$$
g(4{,}048)\approx-4{,}87\times10^{-4}
$$

La première valeur est positive et la seconde négative. Le zéro de $g$ est donc dans $]4{,}047;4{,}048[$. Toutes les valeurs de cet intervalle s’arrondissent au même centième, d’où

$$
\boxed{\alpha\approx4{,}05}
$$

### Q2.c

> [!INDICATION]
> Comparer $g(x)$ à $g(\alpha)$ de part et d’autre de $\alpha$ en exploitant la décroissance de $g$.

#### Solution

Si $x<\alpha$, la stricte décroissance donne $g(x)>g(\alpha)$, donc $g(x)>0$. Si $x>\alpha$, elle donne $g(x)<g(\alpha)$, donc $g(x)<0$.

$$
\begin{array}{c|ccc}
x & [2;\alpha[ & \alpha & ]\alpha;+\infty[\\ \hline
g(x) & + & 0 & -
\end{array}
$$

## Exercice 3 — Partie B

L’encadrement des termes permet d’appliquer à chacun les résultats établis sur $[2;\alpha]$.

### Q1

> [!INDICATION]
> Vérifier l’encadrement au rang initial, puis supposer qu’il est vrai au rang $n$ et appliquer la croissance de $f$.

> [!INDICATION]
> Comparer $f(2)$ à $2$ et exprimer $f(\alpha)$ à l’aide des valeurs de $g$ étudiées en partie A.

#### Solution

Pour $n=0$, la condition $a_0\in[2;\alpha]$ est donnée. Supposons maintenant $a_n\in[2;\alpha]$ à un rang $n$ fixé. Comme $f$ est croissante sur cet intervalle, on a

$$
f(2)\leq f(a_n)
$$

$$
f(a_n)\leq f(\alpha)
$$

La valeur $g(2)$ est positive, donc $f(2)>2$. L’égalité $g(\alpha)=0$ signifie que $f(\alpha)=\alpha$.

Les deux comparaisons placent $a_{n+1}=f(a_n)$ dans $[2;\alpha]$. La propriété est héréditaire. Par récurrence, pour tout $n\in\mathbb N$,

$$
\boxed{a_n\in[2;\alpha]}
$$

> [!METHODE]
> Pour établir la stabilité d’un intervalle par une fonction croissante, comparer les images de ses deux bornes aux bornes elles-mêmes.

### Q2

> [!INDICATION]
> Écrire $a_{n+1}-a_n$ sous la forme d’une valeur de $g$, puis consulter le tableau de signes.

#### Solution

Pour chaque $n$, la relation de récurrence donne

$$
a_{n+1}-a_n=f(a_n)-a_n
$$

$$
a_{n+1}-a_n=g(a_n)
$$

Grâce à la récurrence précédente, $a_n$ appartient à $[2;\alpha]$, où $g$ est positive ou nulle. Ainsi $a_{n+1}\geq a_n$ pour tout $n$. **La suite $(a_n)$ est croissante.**

Si $a_0=\alpha$, la suite est constante, ce qui est compatible avec cette conclusion.

### Q3

> [!INDICATION]
> Associer le sens de variation établi à la borne adaptée de l’encadrement.

#### Solution

Une suite croissante et majorée converge. Ici $(a_n)$ est croissante d’après la question précédente et l’encadrement donne $\alpha$ comme majorant. **La suite converge vers une limite $\ell\in[2;\alpha]$**, car les deux bornes sont conservées par passage à la limite.

### Q4

> [!INDICATION]
> Passer à la limite dans la relation de récurrence en justifiant le passage à la limite sous $f$. Réutiliser ensuite l’unicité établie en partie A.

#### Solution

Les suites $(a_n)$ et $(a_{n+1})$ ont la même limite $\ell$. Par continuité, la suite $(f(a_n))$ converge vers $f(\ell)$.

On peut donc passer à la limite dans la relation $a_{n+1}=f(a_n)$ et obtenir

$$
\ell=f(\ell)
$$

Cette équation équivaut à $g(\ell)=0$. Avec $\ell\in[2;\alpha]$, l’unicité du zéro donne

$$
\boxed{\lim_{n\to+\infty}a_n=\alpha}
$$

## Exercice 3 — Partie C

Les deux suites donnent des bornes de $\alpha$. La boucle compare leur écart à la précision demandée.

### Q1

> [!INDICATION]
> Placer chaque suite par rapport à $\alpha$. Pour $(b_n)$, fixer un rang et comparer les termes suivants au terme de ce rang avant de passer à la limite.

#### Solution

Comme $a_0=2$, la partie B s’applique et donne $a_n\leq\alpha$ pour tout $n$.

Fixons $n$. Pour tout $k\geq n$, la décroissance de la suite donne $b_k\leq b_n$. En passant à la limite sur $k$, on obtient $\alpha\leq b_n$.

Ainsi **$[a_n;b_n]$ contient $\alpha$**, et en particulier

$$
\boxed{a_n\leq b_n}
$$

### Q2.a

> [!INDICATION]
> Interpréter les variables `a` et `b` après $n$ passages dans la boucle. Observer leur écart avant et après le premier franchissement du seuil.

#### Solution

Avant la boucle, `a` et `b` contiennent $a_0$ et $b_0$ et le compteur vaut $0$. Chaque tour remplace `a` et `b` par leur image par $f$ puis augmente le compteur.

Au rang indiqué par le compteur, les valeurs sont donc $a_n$ et $b_n$.

Pour `p = 2`, le seuil est $10^{-2}$. Voici les valeurs au départ et aux deux derniers rangs examinés, avec des arrondis à six décimales lorsque nécessaire.

$$
\begin{array}{c|rrr}
n & a_n & b_n & b_n-a_n\\ \hline
0 & 2 & 10 & 8\\
8 & 4{,}039450 & 4{,}052585 & 0{,}013135\\
9 & 4{,}043584 & 4{,}049617 & 0{,}006033
\end{array}
$$

L’écart décroît puisque $a_n$ augmente et que $b_n$ diminue. Il dépasse encore le seuil au rang $8$, puis passe en dessous au rang $9$.

**`algo(2)` renvoie le rang $9$ et la valeur de $a_9$, soit $4{,}044$ au millième.**

### Q2.b

> [!INDICATION]
> Traduire la condition de sortie de la boucle en une majoration de la largeur de l’intervalle qui contient $\alpha$.

#### Solution

Le rang $9$ est le premier où $b_n-a_n\leq0{,}01$. La valeur renvoyée $a_9$, avant arrondi, est la borne inférieure de l’intervalle $[a_9;b_9]$ qui contient $\alpha$. La distance entre $\alpha$ et cette borne est donc au plus la largeur de l’intervalle.

$$
|\alpha-a_9|\leq b_9-a_9
$$

$$
\boxed{|\alpha-a_9|\leq10^{-2}}
$$

Ainsi **$a_9$ approche $\alpha$ par défaut à $10^{-2}$ près**. L’arrondi au millième sert à présenter la valeur renvoyée.

## Exercice 4 — Partie A

### Q1

> [!INDICATION]
> Repérer les extremums d’une courbe. La dérivée s’annule aux points où la tangente est horizontale. Comparer ensuite le sens de variation de la courbe au signe de la dérivée proposée.

#### Solution

- La courbe de $f$ est **$C_1$**.
- La courbe de $f'$ est **$C_3$**.
- La courbe de $f''$ est **$C_2$**.

Sur le graphique de la page 7, les extremums de $C_1$ sont vers $1{,}4$ et $3{,}6$. La courbe $C_3$ coupe l’axe des abscisses à ces valeurs. Ses signes successifs, négatif, positif puis négatif, correspondent aux variations de $C_1$.

De même, $C_2$ coupe l’axe aux abscisses $2$ et $5$. Ce sont les abscisses où le sens de variation de $C_3$ change.

## Exercice 4 — Partie B

À partir de la solution particulière proposée, on ramène la recherche des autres solutions à l’équation homogène.

### Q1

> [!INDICATION]
> Dériver le produit qui définit $g$, puis calculer $g'+g$ pour retrouver le second membre de $(E)$.

#### Solution

La dérivée de $\mathrm e^{-x}$ vaut $-\mathrm e^{-x}$. Par la règle de dérivation d’un produit,

$$
g'(x)=(2x-3)\mathrm e^{-x}-(x^2-3x)\mathrm e^{-x}
$$

Le second terme de $g'(x)$ est l’opposé de $g(x)$. On obtient donc

$$
g'(x)+g(x)=(2x-3)\mathrm e^{-x}
$$

**La fonction $g$ est une solution particulière de $(E)$.**

### Q2

> [!INDICATION]
> Mettre l’équation sous la forme $y'=ay$ et identifier la constante $a$.

#### Solution

On applique la formule des solutions de $y'=ay$ avec $a=-1$. On trouve sur $\mathbb R$

$$
\boxed{y(x)=\lambda\mathrm e^{-x}}
$$

où $\lambda$ parcourt $\mathbb R$.

### Q3

> [!INDICATION]
> Soustraire l’égalité vérifiée par $g$ de celle que vérifie une solution quelconque $y$. Penser aussi à vérifier la réciproque.

#### Solution

Si $y$ résout $(E)$, alors $y'+y$ et $g'+g$ ont le même second membre, d’où

$$
(y-g)'(x)+(y-g)(x)=0
$$

Ainsi $y-g$ est une solution de l’équation homogène et $y(x)=g(x)+\lambda\mathrm e^{-x}$ pour un réel $\lambda$. Réciproquement, en ajoutant à $g$ une solution homogène, le second membre $(2x-3)\mathrm e^{-x}$ est conservé. L’ensemble des solutions est donc donné par

$$
\boxed{y(x)=(x^2-3x+\lambda)\mathrm e^{-x}}
$$

avec $\lambda\in\mathbb R$.

### Q4

> [!INDICATION]
> Évaluer en $0$ les solutions de la famille précédente et utiliser la condition initiale.

#### Solution

En $0$, le facteur exponentiel vaut $1$ et les termes contenant $x$ s’annulent. Il reste $y(0)=\lambda$. Ainsi $f(0)=2$ sélectionne $\lambda=2$, d’où **l’unique solution demandée**

$$
\boxed{f(x)=(x^2-3x+2)\mathrm e^{-x}}
$$

## Exercice 4 — Partie C

Le facteur exponentiel est strictement positif. Le trinôme gouverne donc le signe de $f$. Pour les limites, on compare le comportement de l’exponentielle à celui des puissances de $x$.

### Q1

> [!INDICATION]
> Chercher deux racines simples du trinôme, puis étudier le signe du produit des facteurs.

#### Solution

Le trinôme a pour racines $1$ et $2$, d’où

$$
x^2-3x+2=(x-1)(x-2)
$$

Le produit est positif quand les deux facteurs ont le même signe et négatif entre les racines, où ils sont de signes opposés. Le facteur $\mathrm e^{-x}>0$ conserve ces signes.

$$
\begin{array}{c|ccccc}
x & ]-\infty;1[ & 1 & ]1;2[ & 2 & ]2;+\infty[\\ \hline
f(x) & + & 0 & - & 0 & +
\end{array}
$$

### Q2.a

> [!INDICATION]
> Quand $x$ tend vers $-\infty$, déterminer séparément la limite de l’exponentielle et celle du trinôme.

#### Solution

Quand $x$ tend vers $-\infty$, son opposé tend vers $+\infty$. Il en va de même pour $\mathrm e^{-x}$.

Le trinôme est le produit de $x-1$ et $x-2$, tous deux de limite $-\infty$. Il tend donc lui aussi vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}
$$

### Q2.b

> [!INDICATION]
> Écrire $\mathrm e^{-x}$ sous forme d’inverse et utiliser la croissance comparée pour chaque puissance de $x$.

#### Solution

$$
f(x)=\frac{x^2}{\mathrm e^x}-3\frac{x}{\mathrm e^x}+\frac{2}{\mathrm e^x}
$$

Le quotient $x/\mathrm e^x$ tend vers $0$ par croissance comparée. Pour le terme en $x^2$, on peut appliquer le même résultat à $x/2$ en écrivant

$$
\frac{x^2}{\mathrm e^x}=\left(\frac{x}{\mathrm e^{x/2}}\right)^2
$$

Ce terme tend vers $0$, car $x/\mathrm e^{x/2}$ vaut deux fois $(x/2)/\mathrm e^{x/2}$. Le dernier terme $2/\mathrm e^x$ tend aussi vers $0$. Par somme,

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

### Q3.a

> [!INDICATION]
> Dans la première intégration par parties, dériver le polynôme et prendre une primitive du facteur exponentiel.

> [!INDICATION]
> Appliquer le même choix à l’intégrale restante. Évaluer les crochets aux deux bornes avant de simplifier.

#### Solution

On pose $P(x)=x^2-3x+2$. La formule d’intégration par parties donne

$$
\int_0^1 u(x)v'(x)\,\mathrm dx
=\big[u(x)v(x)\big]_0^1-\int_0^1 u'(x)v(x)\,\mathrm dx
$$

On prend $u=P$ et $v(x)=-\mathrm e^{-x}$, dont la dérivée vaut $\mathrm e^{-x}$.

$$
I=\big[-P(x)\mathrm e^{-x}\big]_0^1+\int_0^1(2x-3)\mathrm e^{-x}\,\mathrm dx
$$

Comme $P(1)=0$ et $P(0)=2$, le crochet vaut $2$. Dans l’intégrale restante, on reprend $v(x)=-\mathrm e^{-x}$ et on prend $u(x)=2x-3$.

$$
\int_0^1(2x-3)\mathrm e^{-x}\,\mathrm dx
=\big[-(2x-3)\mathrm e^{-x}\big]_0^1+2\int_0^1\mathrm e^{-x}\,\mathrm dx
$$

Le second crochet s’évalue ainsi

$$
\big[-(2x-3)\mathrm e^{-x}\big]_0^1=\mathrm e^{-1}-3
$$

Et la dernière intégrale vaut

$$
\int_0^1\mathrm e^{-x}\,\mathrm dx=1-\mathrm e^{-1}
$$

On rassemble les trois contributions.

$$
I=2+\mathrm e^{-1}-3+2(1-\mathrm e^{-1})
$$

$$
\boxed{I=1-\frac{1}{\mathrm e}}
$$

> [!METHODE]
> Dériver le polynôme à chaque intégration par parties fait baisser son degré. Ici, deux passages ramènent l’intégrale à celle d’une exponentielle multipliée par une constante.

### Q3.b

> [!INDICATION]
> Utiliser le signe de $f$ entre les bornes de l’intégrale, puis repérer les quatre frontières du domaine.

#### Solution

Comme $f\geq0$ sur $[0;1]$, la courbe borde le domaine par le haut. **$I$ représente l’aire, en unités d’aire, comprise entre $\mathcal C_f$ et l’axe des abscisses** sur cet intervalle.

Les droites $x=0$ et $x=1$ délimitent ce domaine. La valeur $f(1)=0$ signifie que le bord vertical en $x=1$ se réduit à un point.

## Exercice 4 — Partie D

Pour compter les tangentes passant par l’origine, on étudie leur ordonnée à l’origine en fonction de l’abscisse de tangence $a$.

### Q1

> [!INDICATION]
> Écrire l’équation de la tangente puis poser $x=0$, qui est l’abscisse de tout point de l’axe des ordonnées.

#### Solution

La tangente passe par $(a;f(a))$ et a pour coefficient directeur $f'(a)$. Son équation réduite est

$$
y=f'(a)(x-a)+f(a)
$$

Le point d’intersection avec l’axe des ordonnées a donc pour ordonnée $h(a)=f(a)-af'(a)$. La dérivation du produit qui définit $f$ donne

$$
f'(x)=\big[(2x-3)-(x^2-3x+2)\big]\mathrm e^{-x}
$$

$$
f'(x)=(-x^2+5x-5)\mathrm e^{-x}
$$

On reporte ces expressions dans $h(a)$.

$$
h(a)=\big[a^2-3a+2-a(-a^2+5a-5)\big]\mathrm e^{-a}
$$

$$
\boxed{h(a)=(a^3-4a^2+2a+2)\mathrm e^{-a}}
$$

### Q2

> [!INDICATION]
> Étudier les variations de l’ordonnée $h(a)$ et utiliser des valeurs simples de $a$ pour prouver l’existence de ses zéros.

> [!INDICATION]
> Dériver $f(a)-af'(a)$ sous cette forme. Une fois les abscisses de tangence localisées, comparer les pentes des droites correspondantes.

#### Solution

Une tangente passe par l’origine lorsque $h(a)=0$. En dérivant $h(a)=f(a)-af'(a)$, les deux termes en $f'(a)$ se compensent.

$$
h'(a)=-af''(a)
$$

En dérivant $f'(a)$ par la règle du produit puis en factorisant le trinôme obtenu,

$$
f''(a)=(a^2-7a+10)\mathrm e^{-a}
$$

$$
f''(a)=(a-2)(a-5)\mathrm e^{-a}
$$

L’exponentielle est strictement positive. Le signe de $h'$ est donc celui de $-a(a-2)(a-5)$. Jusqu’à $4$, la dérivée est strictement positive sur $]-\infty;0[$ et sur $]2;4[$, et strictement négative sur $]0;2[$.

La fonction $h$ est donc strictement croissante sur $]-\infty;0]$, strictement décroissante sur $[0;2]$, puis strictement croissante sur $[2;4]$. On calcule les signes aux points suivants.

$$
\begin{array}{c|ccccc}
a & -1 & 0 & 1 & 2 & 4\\ \hline
h(a) & -5\mathrm e & 2 & \mathrm e^{-1} & -2\mathrm e^{-2} & 10\mathrm e^{-4}
\end{array}
$$

Par continuité et changement de signe, $h$ a un zéro dans chacun des intervalles $]-1;0[$, $]1;2[$ et $]2;4[$. Sur chacun des trois intervalles de monotonie, la stricte monotonie assure l’unicité du zéro.

Enfin, sur $[4;+\infty[$, le facteur polynomial de $h(a)$ s’écrit $a^2(a-4)+2a+2$, une expression strictement positive. On a donc localisé tous les zéros.

Il reste à comparer les droites. Pour tout zéro $a$ de $h$, on a $a\ne0$ et

$$
f'(a)=\frac{f(a)}{a}
$$

Pour le premier zéro, $a<0$ et $f(a)>0$, donc la pente est négative. Pour le deuxième, $a>0$ et $f(a)<0$, donc elle est aussi négative.

Ces deux pentes diffèrent car $f''>0$ sur $]-\infty;2[$, où ces deux abscisses se trouvent, et $f'$ y est strictement croissante. Au troisième zéro, $a>2$ et $f(a)>0$, donc la pente est positive. On a trois pentes distinctes et **exactement trois tangentes distinctes passant par l’origine**.

## Bilan

- En géométrie, partir d’un point du plan et de deux vecteurs directeurs non colinéaires. Le vecteur normal sert ensuite à écrire son équation et à trouver la perpendiculaire qui porte le projeté orthogonal.
- En probabilités, lire une intersection le long d’un chemin et une probabilité totale par réunion de chemins. Pour une moyenne, utiliser la linéarité de l’espérance, puis l’indépendance pour additionner les variances. Centrer l’intervalle avant d’appliquer Bienaymé-Tchebychev.
- Pour une suite définie par $a_{n+1}=f(a_n)$, établir un encadrement invariant, étudier la différence $f(a_n)-a_n$ et prouver la convergence avant de résoudre l’équation de point fixe. Deux suites qui encadrent la limite donnent, par leur écart, une précision garantie.
- Pour les courbes et tangentes, traduire variations et pentes par des dérivées. Si $f$ est continue et positive ou nulle sur tout l’intervalle d’intégration, l’intégrale donne l’aire sous la courbe. Pour compter des tangentes, vérifier la distinctivité des droites une fois trouvées les abscisses de tangence.
