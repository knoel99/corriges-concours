# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers sujet 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9131f3b372115af38e85a6565e1fb616ab9a520#diff-6bf8b8ce1da848e56097ad6b8025ff501666325ea70517e77717118668d54085) |

## Présentation du sujet

L’épreuve dure quatre heures et tient sur six pages. Il faut choisir trois exercices sur quatre. Chaque exercice vaut 7 points et le total des trois est ramené sur 20. Les calculatrices avec mode examen actif ou sans mémoire sont autorisées. Le guide traite les quatre exercices.

- **Exercice 1.** Le QCM combine lecture graphique, dérivation, primitives et limite d’un quotient. La copie indique une seule lettre par réponse. Une réponse incorrecte, une réponse multiple et une réponse laissée vide valent chacune zéro point.
- **Exercice 2.** L’étude d’une fonction logarithmique fournit deux résultats pour la suite récurrente, l’intervalle dans lequel elle évolue et une comparaison entre deux termes consécutifs.
- **Exercice 3.** Les produits scalaires donnent les orthogonalités utiles. On calcule le volume du tétraèdre avec une première base, puis l’aire d’une autre face à partir du même volume.
- **Exercice 4.** Les tirages avec remise conduisent à une loi de probabilité. L’étude de l’espérance demande ensuite un tableau de signes et la recherche d’un maximum.

Pour une simulation en quatre heures, environ 70 minutes par exercice laissent une demi-heure pour le choix initial et la relecture. Les dérivations directes du QCM, le calcul de la tangente de l’exercice 2 et l’arbre de l’exercice 4 offrent des points de départ rapides. Cherchez d’abord chaque question, puis ouvrez une indication avant de reprendre votre calcul.

## Exercice 1 — Fonction exponentielle

Les formules de dérivation servent autant à calculer une dérivée qu’à vérifier une primitive. Pour les deux lectures graphiques, repérez d’abord si la courbe dessinée représente $f$ ou $f''$.

### Q1

> [!INDICATION]
> Réécrivez l’inverse de l’exponentielle pour obtenir un produit. Dérivez les deux facteurs.

#### Solution

On écrit

$$
f(x)=x\mathrm{e}^{-x}
$$

Pour un produit $uv$, la dérivée est $u'v+uv'$. Ici, le premier facteur a pour dérivée $1$ et la composée $\mathrm{e}^{-x}$ a pour dérivée $-\mathrm{e}^{-x}$. On obtient

$$
f'(x)=\mathrm{e}^{-x}-x\mathrm{e}^{-x}
$$

$$
\boxed{f'(x)=(1-x)\mathrm{e}^{-x}}
$$

**Réponse c.**

### Q2

> [!INDICATION]
> Localisez les portions de la courbe de $f''$ situées au-dessus et au-dessous de l’axe des abscisses.

> [!INDICATION]
> Étudiez les variations de $f'$ à l’aide du signe de sa dérivée.

#### Solution

Sur le graphique de la page 2, $f''$ est positive sur $]-3\,;-1[$ puis négative sur $]-1\,;1[$. Comme $f''$ est la dérivée de $f'$, ce changement de signe donne une phase de croissance suivie d’une phase de décroissance pour $f'$.

**Réponse d. Le maximum de $f'$ est atteint en $-1$.**

> [!METHODE]
> Le signe de $f''$ donne les variations de $f'$ et la convexité de $f$. Pour déterminer les variations de $f$, il faut étudier le signe de $f'$.

### Q3

> [!INDICATION]
> Pour déterminer si une expression proposée est une primitive de $f$, dérivez-la. Pour rechercher la dérivée de $f$, appliquez la règle du produit à $f$ elle-même.

#### Solution

L’énoncé passe de la définition de $f$ aux quatre expressions proposées pour $F$. La notation $F$ suggère la recherche d’une primitive. Dans cette lecture, il faut que sa dérivée coïncide avec $f$ sur $\mathbb{R}$. On vérifie la proposition c.

$$
F(x)=-\frac12(x^2+1)\mathrm{e}^{-x^2}
$$

La dérivée de $x^2+1$ vaut $2x$ et celle de $\mathrm{e}^{-x^2}$ vaut $-2x\mathrm{e}^{-x^2}$. La règle du produit donne

$$
F'(x)=-\frac12\bigl(2x\mathrm{e}^{-x^2}-2x(x^2+1)\mathrm{e}^{-x^2}\bigr)
$$

$$
F'(x)=-x\mathrm{e}^{-x^2}+x(x^2+1)\mathrm{e}^{-x^2}
$$

$$
F'(x)=x^3\mathrm{e}^{-x^2}
$$

**Pour une primitive, réponse c.** Si on lit la question comme une recherche de la dérivée, la règle du produit appliquée à $x^3\mathrm{e}^{-x^2}$ donne

$$
f'(x)=3x^2\mathrm{e}^{-x^2}-2x^4\mathrm{e}^{-x^2}
$$

$$
f'(x)=x^2(3-2x^2)\mathrm{e}^{-x^2}
$$

**Pour la dérivée, réponse d.**

### Q4

> [!INDICATION]
> Factorisez le terme dominant au numérateur et au dénominateur.

#### Solution

Pour $x>0$, $\mathrm{e}^x$ est strictement supérieur à $1$. On divise le numérateur et le dénominateur par $\mathrm{e}^x$.

$$
\frac{\mathrm{e}^x+1}{\mathrm{e}^x-1}=\frac{1+\mathrm{e}^{-x}}{1-\mathrm{e}^{-x}}
$$

Lorsque $x$ tend vers $+\infty$, $\mathrm{e}^{-x}$ tend vers $0$. Le numérateur et le dénominateur du quotient simplifié tendent chacun vers $1$. On peut donc appliquer la règle de la limite d’un quotient dont le dénominateur a une limite non nulle.

$$
\boxed{\lim_{x\to+\infty}\frac{\mathrm{e}^x+1}{\mathrm{e}^x-1}=1}
$$

**Réponse b.**

### Q5

> [!INDICATION]
> Cherchez d’abord le coefficient qui compense la dérivée de $2x+1$, puis déterminez la constante à l’aide de $F(0)$.

#### Solution

La dérivation de $\mathrm{e}^{2x+1}$ produit un facteur $2$. On compense ce facteur par $\frac12$. Comme deux primitives sur un intervalle diffèrent d’une constante, on obtient sur $\mathbb{R}$

$$
F(x)=\frac12\mathrm{e}^{2x+1}+C
$$

La condition initiale impose

$$
\frac12\mathrm{e}+C=1
$$

D’où l’unique primitive cherchée.

$$
\boxed{F(x)=\frac12\mathrm{e}^{2x+1}-\frac12\mathrm{e}+1}
$$

**Réponse c.**

### Q6

> [!INDICATION]
> Sur la courbe de $f$, repérez une zone où les pentes des tangentes diminuent à mesure que l’abscisse augmente.

> [!INDICATION]
> Traduisez la concavité en une condition sur le signe de $f''$. Comparez les quatre tracés sur cette zone.

#### Solution

Sur le graphique de la page 3, la courbe de $f$ monte en s’aplatissant sur $]-1\,;0[$. Les pentes diminuent, donc $f$ est concave et $f''$ y est négative ou nulle. Seule la droite a est sous l’axe des abscisses sur cet intervalle.

Sur $]2\,;3[$, les pentes augmentent et $f$ est convexe. La droite a y est au-dessus de l’axe.

**Réponse a.**

> [!PIEGE]
> Une courbe peut monter tout en étant concave. Sur une portion croissante, des pentes positives et de plus en plus faibles correspondent à une dérivée qui diminue.

## Exercice 2 — Fonction logarithme et suite

On établit d’abord les variations de $f$, puis sa position par rapport à la tangente en $1$. Ces deux résultats alimentent des étapes différentes de l’étude de la suite.

### Q1

> [!INDICATION]
> Pour la limite en $0$, isolez le produit $x\ln x$ et identifiez la forme indéterminée.

> [!INDICATION]
> Faites apparaître $\ln t/t$ avec un $t$ qui tend vers $+\infty$.

#### Solution

En $0^+$, le produit $x\ln x$ présente une forme indéterminée de type $0\times(-\infty)$. On pose $t=1/x$ et on utilise l’identité suivante, valable pour $x>0$.

$$
x\ln x=-\frac{\ln(1/x)}{1/x}
$$

Le nombre $t$ tend alors vers $+\infty$. La croissance comparée donne

$$
\lim_{t\to+\infty}\frac{\ln t}{t}=0
$$

On en déduit

$$
\boxed{\lim_{x\to0^+}f(x)=1}
$$

Pour la limite en $+\infty$, on peut observer que $\ln x\ge 1$ dès que $x\ge\mathrm{e}$. En multipliant par $x>0$ et en ajoutant $1$, on obtient

$$
f(x)\ge x+1
$$

Le membre de droite tend vers $+\infty$. Par comparaison,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q2.a

> [!INDICATION]
> Appliquez la règle du produit à $x\ln x$, puis simplifiez le terme qui contient la dérivée du logarithme.

#### Solution

Sur $]0\,;+\infty[$, la dérivée de $x$ vaut $1$ et la dérivée de $\ln x$ vaut $1/x$. Le terme constant disparaît à la dérivation. Il reste

$$
f'(x)=1\times\ln x+x\times\frac1x
$$

Comme $x$ est strictement positif, on peut simplifier le second terme.

$$
\boxed{f'(x)=1+\ln x}
$$

### Q2.b

> [!INDICATION]
> Résolvez $f'(x)=0$, puis utilisez la croissance du logarithme pour déterminer le signe de $f'$ de part et d’autre de sa racine.

#### Solution

L’équation $f'(x)=0$ revient à $\ln x=-1$. En appliquant l’exponentielle, on obtient $x=\mathrm{e}^{-1}$. Comme le logarithme est strictement croissant, $f'$ est négative avant cette abscisse et positive après.

On évalue $f$ au point où la dérivée s’annule.

$$
f(\mathrm{e}^{-1})=1+\mathrm{e}^{-1}\ln(\mathrm{e}^{-1})
$$

$$
\boxed{f(\mathrm{e}^{-1})=1-\mathrm{e}^{-1}}
$$

Le passage de la décroissance à la croissance établit le minimum. Les valeurs aux extrémités du tableau sont les limites de la question 1.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \mathrm{e}^{-1} & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & 1 & \searrow & 1-\mathrm{e}^{-1} & \nearrow & +\infty
\end{array}
$$

### Q2.c

> [!INDICATION]
> Utilisez le minimum pour la borne inférieure. Pour la borne supérieure, regardez le signe de $\ln x$ lorsque $x$ est entre $0$ et $1$.

#### Solution

Sur son domaine, la fonction $f$ est minorée par $1-\mathrm{e}^{-1}$. Ce minimum est strictement positif puisque $\mathrm{e}^{-1}<1$. On a donc $f(x)>0$.

Si $x$ est dans $]0\,;1[$, le logarithme est strictement négatif. Comme $x$ est positif, $x\ln x$ est strictement négatif, donc $1+x\ln x$ est strictement inférieur à $1$.

On obtient ainsi, pour tout $x$ de $]0\,;1[$,

$$
\boxed{f(x)\in]0\,;1[}
$$

### Q3.a

> [!INDICATION]
> Calculez l’ordonnée du point de tangence et le coefficient directeur de la tangente à l’aide de $f$ et $f'$.

#### Solution

La tangente à la courbe d’une fonction dérivable en un point d’abscisse $a$ a pour équation

$$
y=f(a)+f'(a)(x-a)
$$

Comme $\ln 1=0$, on obtient $f(1)=1$ et $f'(1)=1$. En remplaçant dans l’équation de la tangente,

$$
y=1+(x-1)
$$

$$
\boxed{y=x}
$$

### Q3.b

> [!INDICATION]
> Dérivez l’expression de $f'$ obtenue à la question 2.a et étudiez le signe du résultat sur le domaine entier.

#### Solution

La dérivée de $1+\ln x$ est

$$
f''(x)=\frac1x
$$

Sur $]0\,;+\infty[$, cette expression est strictement positive. La pente des tangentes, donnée par $f'$, est donc strictement croissante. **La fonction $f$ est strictement convexe sur $]0\,;+\infty[$.**

### Q3.c

> [!INDICATION]
> Rappelez la position d’une courbe convexe par rapport à une tangente. Utilisez la tangente calculée en 3.a.

#### Solution

La courbe d’une fonction convexe dérivable se situe au-dessus de chacune de ses tangentes. En comparant les ordonnées à la même abscisse $x$ sur la courbe et sur la tangente en $1$, on obtient

$$
f(x)\ge f(1)+f'(1)(x-1)
$$

Le membre de droite est l’ordonnée $x$ sur la tangente. Pour tout $x>0$,

$$
\boxed{f(x)\ge x}
$$

### Q4.a

> [!INDICATION]
> Posez la propriété « $u_n$ appartient à $]0\,;1[$ » et identifiez la donnée qui permet l’initialisation.

> [!INDICATION]
> Pour l’hérédité, réutilisez la question qui détermine où se trouve l’image d’un élément de cet intervalle.

#### Solution

L’hypothèse $u_0\in]0\,;1[$ initialise la récurrence.

Supposons que $u_n\in]0\,;1[$ à un rang $n$. D’après la question 2.c, le terme suivant $f(u_n)$ appartient lui aussi à $]0\,;1[$.

**Par récurrence, on a $0<u_n<1$ pour tout entier naturel $n$.**

> [!METHODE]
> Pour une suite définie par itération, un intervalle qui contient le terme initial et que la fonction envoie dans lui-même contient tous les termes de la suite.

### Q4.b

> [!INDICATION]
> Comparez deux termes consécutifs en appliquant l’inégalité de la question 3.c à une valeur bien choisie de $x$.

#### Solution

D’après la question 4.a, $u_n>0$ pour tout entier naturel $n$. L’inégalité de la question 3.c s’applique donc à $u_n$.

$$
f(u_n)\ge u_n
$$

Par définition de la suite, cette inégalité se lit

$$
u_{n+1}\ge u_n
$$

**La suite $(u_n)$ est croissante.**

### Q4.c

> [!INDICATION]
> Assemblez une information sur les variations de la suite et une information sur ses bornes. Quel théorème les utilise ensemble ?

#### Solution

Les questions 4.a et 4.b établissent que la suite est majorée par $1$ et croissante. D’après le théorème de convergence des suites monotones, **la suite $(u_n)$ converge.** Sa limite est comprise entre $u_0$ et $1$, bornes incluses.

## Exercice 3 — Géométrie dans l’espace

Le repère orthonormé permet de calculer les produits scalaires et les longueurs à partir des coordonnées. On utilise aussi le critère d’appartenance à un plan passant par un point et engendré par deux directions non colinéaires.

### Q1

> [!INDICATION]
> Exprimez à l’aide de trois vecteurs de même origine ce que signifierait l’appartenance de $D$ au plan $(ABC)$.

> [!INDICATION]
> Examinez d’abord la deuxième coordonnée, puis additionnez la première et la troisième pour éliminer l’autre coefficient.

#### Solution

En soustrayant les coordonnées de $A$ à celles de chaque extrémité, on trouve

$$
\overrightarrow{AB}=\begin{pmatrix}3\\3\\3\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}3\\0\\-3\end{pmatrix}
$$

$$
\overrightarrow{AD}=\begin{pmatrix}-3\\6\\-3\end{pmatrix}
$$

Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires. Un multiple du second a une deuxième coordonnée nulle, alors que celle du premier vaut $3$.

Si $D$ était dans le plan $(ABC)$, on pourrait écrire la relation suivante avec deux coefficients réels.

$$
\overrightarrow{AD}=s\overrightarrow{AB}+t\overrightarrow{AC}
$$

La deuxième coordonnée imposerait

$$
6=3s
$$

La somme de la première et de la troisième imposerait

$$
-6=6s
$$

Ces deux conditions donnent respectivement $s=2$ et $s=-1$. Elles sont incompatibles. **Les points $A$, $B$, $C$ et $D$ ne sont donc pas coplanaires.**

### Q2.a

> [!INDICATION]
> Vérifiez par un produit scalaire si les deux côtés issus de $A$ sont perpendiculaires.

#### Solution

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. Ici,

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=3\times3+3\times0+3\times(-3)
$$

Le produit scalaire est nul, donc les deux côtés sont perpendiculaires. **Le triangle $ABC$ est rectangle en $A$.**

### Q2.b

> [!INDICATION]
> Testez l’orthogonalité du vecteur directeur de $(AD)$ avec deux directions non colinéaires du plan $(ABC)$.

#### Solution

On choisit $\overrightarrow{AB}$ et $\overrightarrow{AC}$, dont la question 1 a établi la non-colinéarité. Avec les coordonnées de $\overrightarrow{AD}$, on obtient

$$
\overrightarrow{AD}\cdot\overrightarrow{AB}=(-3)\times3+6\times3+(-3)\times3
$$

$$
\overrightarrow{AD}\cdot\overrightarrow{AC}=(-3)\times3+6\times0+(-3)\times(-3)
$$

Chacun des deux produits est nul. Ainsi, $\overrightarrow{AD}$ est un vecteur normal au plan $(ABC)$. **La droite $(AD)$ est perpendiculaire au plan $(ABC)$ et le coupe en $A$.**

### Q2.c

> [!INDICATION]
> Prenez le triangle rectangle comme base et identifiez le segment perpendiculaire qui porte la hauteur.

#### Solution

La base $ABC$ est rectangle en $A$. Son aire est le demi-produit des longueurs des côtés de l’angle droit.

$$
\mathcal{A}_{ABC}=\frac{AB\times AC}{2}
$$

La hauteur associée vaut $AD$ puisque $(AD)$ est perpendiculaire à $(ABC)$.

En calculant les normes des trois vecteurs de la question 1, on trouve $AB=3\sqrt{3}$, $AC=3\sqrt{2}$ et $AD=3\sqrt{6}$.

$$
V=\frac{AB\times AC\times AD}{6}
$$

$$
V=\frac{27\sqrt{3\times2\times6}}{6}
$$

**Le volume du tétraèdre est de $27$ unités de volume.**

### Q3.a

> [!INDICATION]
> Écrivez les coordonnées de $\overrightarrow{BH}$, $\overrightarrow{BC}$ et $\overrightarrow{BD}$ en prenant $B$ comme origine commune.

> [!INDICATION]
> Utilisez la coordonnée où un seul des coefficients intervient et gardez la dernière coordonnée comme vérification.

#### Solution

À partir des coordonnées des quatre points, on trouve

$$
\overrightarrow{BH}=\begin{pmatrix}-1\\-1\\-4\end{pmatrix}
$$

$$
\overrightarrow{BC}=\begin{pmatrix}0\\-3\\-6\end{pmatrix}
$$

$$
\overrightarrow{BD}=\begin{pmatrix}-6\\3\\-6\end{pmatrix}
$$

La première coordonnée de la combinaison linéaire impose

$$
-6\beta=-1
$$

On obtient $\beta=\frac16$. La deuxième coordonnée impose

$$
-3\alpha+3\beta=-1
$$

On trouve alors $\alpha=\frac12$. Ces deux coefficients satisfont aussi la troisième coordonnée puisque

$$
-6\left(\frac12+\frac16\right)=-4
$$

On a donc

$$
\boxed{\overrightarrow{BH}=\frac12\overrightarrow{BC}+\frac16\overrightarrow{BD}}
$$

### Q3.b

> [!INDICATION]
> Pour caractériser le projeté, contrôlez l’appartenance de $H$ au plan et la direction de la droite $(AH)$.

> [!INDICATION]
> Réutilisez la combinaison linéaire de la question 3.a et faites deux produits scalaires avec $\overrightarrow{AH}$.

#### Solution

La question 3.a montre que $\overrightarrow{BH}$ est une combinaison des deux vecteurs qui dirigent le plan $(BCD)$. Ainsi, $H$ est dans ce plan. Le vecteur $\overrightarrow{AH}$ a pour coordonnées

$$
\overrightarrow{AH}=\begin{pmatrix}2\\2\\-1\end{pmatrix}
$$

Les produits scalaires sont

$$
\overrightarrow{AH}\cdot\overrightarrow{BC}=0-6+6
$$

$$
\overrightarrow{AH}\cdot\overrightarrow{BD}=-12+6+6
$$

Ils sont nuls. Les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{BD}$ sont non colinéaires, puisque le premier a une première coordonnée nulle et le second une première coordonnée non nulle.

La droite $(AH)$ est donc perpendiculaire au plan $(BCD)$ et le rencontre en $H$.

**Le point $H$ est le projeté orthogonal de $A$ sur $(BCD)$.**

### Q3.c

> [!INDICATION]
> Exprimez la distance à un plan à l’aide du projeté orthogonal, puis calculez une norme.

#### Solution

La distance d’un point à un plan est la longueur du segment qui relie le point à son projeté orthogonal. Ici, pour tout point $M$ du plan différent de $H$, le triangle $AHM$ est rectangle en $H$.

$$
AM^2=AH^2+HM^2
$$

La plus petite distance est donc atteinte pour $M=H$. Avec les coordonnées de $\overrightarrow{AH}$ trouvées en 3.b,

$$
AH=\sqrt{2^2+2^2+(-1)^2}
$$

**La distance de $A$ au plan $(BCD)$ vaut $3$ unités de longueur.**

### Q4

> [!INDICATION]
> Réutilisez le volume connu en prenant le triangle $BCD$ comme base. La question 3.c donne la hauteur correspondante.

#### Solution

En prenant $BCD$ pour base du tétraèdre, le sommet opposé est $A$ et la hauteur est $AH$. Le volume de la question 2.c s’écrit alors

$$
V=\frac13\mathcal{A}_{BCD}\times AH
$$

Comme la hauteur est strictement positive, on isole l’aire.

$$
\mathcal{A}_{BCD}=\frac{3V}{AH}
$$

$$
\mathcal{A}_{BCD}=\frac{3\times27}{3}
$$

**L’aire de $BCD$ est de $27$ unités d’aire.**

## Exercice 4 — Probabilités

Un chemin de l’arbre décrit deux tirages successifs. Le gain regroupe certains chemins, puis l’espérance pondère les montants par leurs probabilités.

### Q1.a

> [!INDICATION]
> Calculez les proportions de blanc et de noir au premier tirage. Déterminez le contenu de l’urne juste avant le second.

#### Solution

On appelle B le tirage d’un jeton blanc et N celui d’un jeton noir. La remise rétablit la composition initiale de l’urne, trois blancs et deux noirs. Les deux branches de second tirage ont donc les mêmes poids après B et après N.

```text
Départ
├─ B (3/5)
│  ├─ B (3/5) → BB
│  └─ N (2/5) → BN
└─ N (2/5)
   ├─ B (3/5) → NB
   └─ N (2/5) → NN
```

### Q1.b

> [!INDICATION]
> Repérez le chemin qui entraîne une perte de 9 euros et appliquez la règle de calcul le long d’un chemin.

#### Solution

La perte de 9 euros correspond au chemin BB. On multiplie la probabilité du premier blanc par celle du second blanc sachant le premier.

$$
\mathbb{P}(\mathrm{BB})=\frac35\times\frac35
$$

$$
\boxed{\mathbb{P}(\mathrm{BB})=\frac9{25}}
$$

La probabilité de perdre 9 euros est de $36\,\%$.

### Q2.a

> [!INDICATION]
> Adaptez les probabilités de l’arbre à une urne contenant $N+3$ jetons, puis associez chaque chemin à un gain.

#### Solution

À chaque tirage, la probabilité d’obtenir un blanc vaut

$$
p_{\mathrm{B}}=\frac3{N+3}
$$

La probabilité d’obtenir un noir vaut

$$
p_{\mathrm{N}}=\frac{N}{N+3}
$$

La remise rend les deux tirages indépendants. Les issues BB et NN ont pour probabilités respectives $p_{\mathrm{B}}^2$ et $p_{\mathrm{N}}^2$. Le gain de 5 euros correspond à deux chemins distincts, BN et NB. On additionne leurs probabilités, chacune égale à $p_{\mathrm{B}}p_{\mathrm{N}}$.

$$
\begin{array}{c|ccc}
x\ \text{(en euros)} & -9 & -1 & 5 \\
\hline
\text{Issues} & \mathrm{BB} & \mathrm{NN} & \mathrm{BN}\ \text{ou}\ \mathrm{NB} \\
\hline
\mathbb{P}(X=x) & \dfrac{9}{(N+3)^2} & \dfrac{N^2}{(N+3)^2} & \dfrac{6N}{(N+3)^2}
\end{array}
$$

On retrouve un total de probabilité égal à $1$ puisque

$$
9+N^2+6N=(N+3)^2
$$

### Q2.b

> [!INDICATION]
> Trouvez les deux racines du trinôme. Le coefficient de $x^2$ détermine son signe à l’extérieur des racines.

#### Solution

Le discriminant du trinôme vaut

$$
\Delta=30^2-4(-1)(-81)
$$

$$
\Delta=576
$$

Sa racine carrée vaut $24$. Les formules du second degré donnent les racines $3$ et $27$. Comme le coefficient de $x^2$ vaut $-1$, on a la factorisation

$$
-x^2+30x-81=-(x-3)(x-27)
$$

Pour que ce produit précédé d’un signe moins soit strictement positif, ses deux facteurs doivent être de signes opposés. **L’ensemble des solutions est $]3\,;27[$.**

### Q2.c

> [!INDICATION]
> Calculez le gain moyen à partir de la loi de $X$ et traduisez « favorable au joueur » par une condition sur son signe.

> [!INDICATION]
> Après mise au même dénominateur, réutilisez l’inéquation de la question 2.b en tenant compte des valeurs autorisées pour $N$.

#### Solution

Le jeu est favorable lorsque l’espérance du gain est strictement positive. On multiplie chaque gain par sa probabilité et on somme ces contributions.

$$
\mathbb{E}(X)=(-9)\frac{9}{(N+3)^2}+(-1)\frac{N^2}{(N+3)^2}+5\frac{6N}{(N+3)^2}
$$

$$
\mathbb{E}(X)=\frac{-N^2+30N-81}{(N+3)^2}
$$

Le dénominateur est strictement positif puisque $N$ est au moins égal à $2$. L’espérance a donc le signe de son numérateur. La question 2.b donne l’intervalle $]3\,;27[$. Les extrémités correspondent à une espérance nulle. Le nombre $N$ de jetons doit être entier.

**Le jeu est favorable pour 4 à 26 jetons noirs, bornes comprises.**

### Q2.d

> [!INDICATION]
> Prolongez le gain moyen en une fonction d’une variable réelle, puis cherchez son maximum par dérivation.

> [!INDICATION]
> Dans le calcul de la dérivée, simplifiez un facteur $x+3$ avant d’étudier le signe du numérateur.

#### Solution

Pour étudier le gain moyen sur les entiers, on considère la fonction définie pour les réels $x\ge 2$.

$$
g(x)=\frac{-x^2+30x-81}{(x+3)^2}
$$

La règle de dérivation d’un quotient donne, après simplification d’un facteur $x+3$,

$$
g'(x)=\frac{(-2x+30)(x+3)-2(-x^2+30x-81)}{(x+3)^3}
$$

En développant, les termes en $x^2$ s’annulent. On obtient

$$
g'(x)=\frac{36(7-x)}{(x+3)^3}
$$

Le dénominateur est positif sur le domaine. La dérivée est positive avant $7$, puis négative après $7$. Le maximum est atteint en $7$, qui est un entier admissible.

$$
g(7)=\frac{-49+210-81}{100}
$$

**Avec 7 jetons noirs, le joueur obtient le gain moyen maximal, de $0{,}80$ euro par partie.**

> [!PIEGE]
> Le dénominateur dépend lui aussi du nombre de jetons. Pour l’optimisation, il faut étudier les variations du quotient entier.

### Q3

> [!INDICATION]
> Calculez la probabilité du gain de 5 euros pour un joueur en utilisant la loi de la question 2.a avec le nombre de jetons indiqué.

> [!INDICATION]
> Reformulez l’événement contraire d’« au moins un joueur gagne 5 euros », puis utilisez l’indépendance des dix parties.

#### Solution

Pour une partie, on appelle succès le fait de gagner exactement 5 euros. La loi de $X$ donne, avec 7 jetons noirs,

$$
p=\frac{6\times 7}{(7+3)^2}
$$

$$
p=\frac{21}{50}
$$

Les dix parties forment dix épreuves de Bernoulli indépendantes de même probabilité de succès. Le nombre de joueurs gagnant 5 euros suit donc une loi binomiale de paramètres $10$ et $p$.

Soit $A$ l’événement « au moins un joueur gagne 5 euros ». L’événement contraire impose que les dix parties se terminent sans ce gain. Chacune a une probabilité $1-p$, soit $29/50$, de se terminer ainsi. Par indépendance,

$$
\mathbb{P}(\overline{A})=\left(\frac{29}{50}\right)^{10}
$$

Par complément,

$$
\boxed{\mathbb{P}(A)=1-\left(\frac{29}{50}\right)^{10}}
$$

**La probabilité est d’environ $99{,}57\,\%$.**

## Bilan

- Pour exploiter un graphique de dérivée, identifiez la fonction représentée avant d’interpréter le signe. Pour contrôler une primitive, dérivez-la sur tout l’intervalle.
- Dans une récurrence de la forme $u_{n+1}=f(u_n)$, repérez une partie stable du domaine contenant $u_0$. Étudiez la position de la courbe de $f$ par rapport à la droite d’équation $y=x$ sur cette partie. Si $f(x)-x$ y garde un signe constant, ce signe donne le sens de variation de la suite. Une borne adaptée permet ensuite de conclure à la convergence.
- En géométrie dans l’espace, entraînez-vous à combiner un test d’appartenance au plan et un test d’orthogonalité. Les deux servent à identifier le pied d’une hauteur.
- Pour les probabilités, revoyez les règles de produit le long d’un chemin et de somme entre chemins distincts. Elles mènent à la loi du gain. Pour « au moins un » dans une série d’essais indépendants, l’événement contraire se calcule directement.
