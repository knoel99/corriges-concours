# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord jour 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b55d4dcd3e887818609a7ecfd17a9234f8ebba13#diff-1be7fbfe1e269720d9126aca91ff3c2442cd681e667c193918e98139d435c20a) |

## Présentation du sujet

L’épreuve dure quatre heures. Ses quatre exercices indépendants et obligatoires valent chacun cinq points. La calculatrice en mode examen ou sans mémoire est autorisée.

- **Exercice 1** · Étude d’une fonction construite avec l’exponentielle. Les dérivées permettent d’établir la convexité, puis les variations et l’unicité d’un zéro. L’intégration par parties donne l’aire cherchée.
- **Exercice 2** · Cinq affirmations de géométrie dans l’espace. Les représentations paramétriques fournissent points et directions. Les questions d’orthogonalité mobilisent les vecteurs normaux.
- **Exercice 3** · Probabilités conditionnelles et arbre pondéré, puis loi binomiale. Le groupe de référence change au fil des questions.
- **Exercice 4** · Suite définie par une récurrence à deux termes. Une suite auxiliaire géométrique conduit à une formule explicite pour étudier la monotonie et la convergence.

Les premiers calculs de dérivées, le parallélisme de deux droites et les probabilités données par le texte constituent des entrées directes. L’étude du signe de $f'$ et le changement d’événement conditionnant demandent davantage d’attention. Une répartition de 50 à 55 minutes par exercice laisse au moins vingt minutes pour relire les justifications et les arrondis. À chaque question, chercher d’abord seul, puis reprendre le calcul après avoir lu l’indication.

## Exercice 1 — Partie A · Étude de la fonction $f$

La dérivée seconde sert à la fois à étudier la convexité de $f$ et à dresser le tableau de variations de $f'$. Pour justifier le sens de variation de $f$, on revient ensuite au signe de $f'$.

### Q1

*1. Limites de $f$.*

> [!INDICATION]
> Vers $-\infty$, déterminer le signe de $x\mathrm{e}^{-x}$ pour comparer $f(x)$ à sa partie affine.

> [!INDICATION]
> Vers $+\infty$, placer l’exponentielle au dénominateur du terme $x\mathrm{e}^{-x}$ et appliquer la croissance comparée.

#### Solution

Pour $x\leq 0$, le produit $x\mathrm{e}^{-x}$ est négatif ou nul puisque le facteur exponentiel est positif. On a donc $f(x)\leq 2x-1$. Ce majorant tend vers $-\infty$. Par comparaison,

$$\boxed{\lim_{x\to-\infty} f(x)=-\infty}$$

Lorsque $x$ tend vers $+\infty$, la croissance comparée donne

$$\lim_{x\to+\infty}\frac{x}{\mathrm{e}^x}=0$$

Le quotient est précisément $x\mathrm{e}^{-x}$. La limite de $f$ est donc celle de $2x-1$ par somme de limites.

$$\boxed{\lim_{x\to+\infty} f(x)=+\infty}$$

### Q2

*2. Calcul de $f'$.*

> [!INDICATION]
> Appliquer la règle du produit à $x\mathrm{e}^{-x}$. Dans la dérivée de l’exponentielle composée, faire intervenir la dérivée de $-x$.

#### Solution

La règle du produit est $(uv)'=u'v+uv'$. Ici, la dérivée de $x\mapsto x$ vaut $1$. Par la règle de composition, la dérivée de $x\mapsto\mathrm{e}^{-x}$ vaut $-\mathrm{e}^{-x}$. On ajoute la dérivée de la partie affine.

$$f'(x)=\mathrm{e}^{-x}-x\mathrm{e}^{-x}+2$$

$$\boxed{f'(x)=2+(1-x)\mathrm{e}^{-x}}$$

### Q3

*3. Calcul de $f''$.*

> [!INDICATION]
> Dériver la forme factorisée de $f'$, puis regrouper les termes en $\mathrm{e}^{-x}$.

#### Solution

Dans $f'$, le terme constant a une dérivée nulle. La dérivée de $1-x$ vaut $-1$ et la dérivée de l’exponentielle composée vaut $-\mathrm{e}^{-x}$. La règle du produit donne

$$
\begin{aligned}
f''(x)&=(-1)\mathrm{e}^{-x}+(1-x)(-\mathrm{e}^{-x})\\
      &=(-1-1+x)\mathrm{e}^{-x}
\end{aligned}
$$

$$\boxed{f''(x)=(x-2)\mathrm{e}^{-x}}$$

### Q4

*4. Convexité de $f$.*

> [!INDICATION]
> Repérer le seul facteur qui peut changer de signe dans $f''$. Utiliser le critère de convexité pour une fonction deux fois dérivable.

#### Solution

Une fonction deux fois dérivable est convexe sur un intervalle où sa dérivée seconde est positive ou nulle. Elle est concave sur un intervalle où sa dérivée seconde est négative ou nulle.

Comme $\mathrm{e}^{-x}>0$, le signe de $f''(x)$ est celui de $x-2$. La dérivée seconde est strictement négative avant $2$, nulle en ce point et strictement positive au-delà.

**La fonction $f$ est concave sur $]-\infty,2]$ et convexe sur $[2,+\infty[$.** Le changement de convexité en $2$ donne un point d’inflexion. Son ordonnée est $f(2)=3+2\mathrm{e}^{-2}$.

### Q5

*5. Variations de $f'$ et extremum.*

> [!INDICATION]
> Quelle fonction faut-il regarder pour connaître les variations de $f'$ ? Placer les flèches du tableau à l’aide de son signe, puis calculer la valeur de $f'$ au changement de sens.

#### Solution

La dérivée de $f'$ est $f''$. Son signe montre que $f'$ décroît strictement sur $]-\infty,2]$ et croît strictement sur $[2,+\infty[$. En évaluant la dérivée première au point de jonction,

$$
\begin{aligned}
f'(2)&=2+(1-2)\mathrm{e}^{-2}\\
     &=2-\mathrm{e}^{-2}
\end{aligned}
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & 2 & & +\infty \\
\hline
f''(x) & & - & 0 & + & \\
\hline
f'(x) & & \searrow & 2-\mathrm{e}^{-2} & \nearrow & {}
\end{array}
$$

**Le minimum de $f'$ vaut $2-\mathrm{e}^{-2}$.** Les cases aux extrémités restent vides, conformément à la consigne sur les limites de $f'$.

### Q6

*6. Signe de $f'$ et variations de $f$.*

> [!INDICATION]
> Comparer toutes les valeurs de $f'$ au minimum du tableau. Pour en étudier le signe, comparer l’exponentielle qui y figure à $\mathrm{e}^0$.

#### Solution

La valeur minimale trouvée donne, pour tout réel $x$,

$$f'(x)\geq 2-\mathrm{e}^{-2}$$

L’exponentielle étant strictement croissante, $\mathrm{e}^{-2}<1$. Ainsi, $2-\mathrm{e}^{-2}>1$, ce qui rend $f'$ strictement positive sur $\mathbb{R}$. **La fonction $f$ est strictement croissante sur $\mathbb{R}$.**

> [!METHODE]
> Lorsqu’une dérivée mêle plusieurs termes dont le signe varie, chercher son minimum peut donner directement une minoration valable sur tout le domaine.

### Q7

*7. Existence et encadrement du zéro de $f$.*

> [!INDICATION]
> Trouver deux valeurs simples de $x$ pour lesquelles $f(x)$ est de signe opposé. Identifier séparément ce qui permet de prouver l’existence puis l’unicité.

> [!INDICATION]
> Chercher à la calculatrice deux centièmes consécutifs où la fonction change de signe.

#### Solution

La fonction $f$ est continue sur $\mathbb{R}$, car elle y est dérivable. On a

$$f(0)=-1$$

$$f(1)=1+\mathrm{e}^{-1}$$

Le théorème des valeurs intermédiaires s’applique sur $[0,1]$. Les valeurs aux extrémités sont de signes opposés, donc $f$ s’annule en un réel $\alpha$ de $]0,1[$. La stricte croissance sur $\mathbb{R}$ assure que $\alpha$ est le seul zéro.

On affine l’encadrement en évaluant $f$ au centième autour du changement de signe.

$$f(0{,}37)\approx -0{,}00443$$

$$f(0{,}38)\approx 0{,}01987$$

Par croissance, le zéro est situé entre ces deux abscisses.

$$\boxed{\alpha\in]0{,}37\,;0{,}38[}$$

### Q8

*8. Position de $C_f$ par rapport à $\Delta$.*

> [!INDICATION]
> Calculer l’écart d’ordonnées entre la courbe et la droite à une même abscisse. Étudier successivement ses signes et ses zéros.

#### Solution

L’ordonnée de $C_f$ à l’abscisse $x$ est $f(x)$, tandis que celle de $\Delta$ est $2x-1$. Leur différence est

$$f(x)-(2x-1)=x\mathrm{e}^{-x}$$

Le facteur exponentiel est positif. L’écart est donc strictement négatif pour $x<0$, strictement positif pour $x>0$ et nul en $0$. À cette dernière abscisse, l’ordonnée commune vaut $-1$.

**$C_f$ est en dessous de $\Delta$ pour $x<0$, la coupe en $(0\,;-1)$ et se trouve au-dessus pour $x>0$.**

## Exercice 1 — Partie B · Calcul d’aire

L’écart vertical étudié en partie A donne l’intégrande. L’aire se calcule en unités d’aire du repère.

### Q9

*1. Calcul de $I_n$ par intégration par parties.*

> [!INDICATION]
> Dans le produit sous l’intégrale, choisir de dériver le facteur dont la dérivée est constante. Chercher une primitive de l’autre facteur en faisant attention au signe.

#### Solution

Pour les fonctions utilisées ici, la formule d’intégration par parties est

$$\int_1^n u(x)v'(x)\,\mathrm{d}x=[u(x)v(x)]_1^n-\int_1^n u'(x)v(x)\,\mathrm{d}x$$

On choisit $u(x)=x$ et $v(x)=-\mathrm{e}^{-x}$, dont la dérivée est bien $\mathrm{e}^{-x}$. Comme $u'(x)=1$, l’intégrale restante contient une exponentielle seule.

$$
\begin{aligned}
I_n&=\bigl[-x\mathrm{e}^{-x}\bigr]_1^n+\int_1^n\mathrm{e}^{-x}\,\mathrm{d}x\\
   &=\bigl[-(x+1)\mathrm{e}^{-x}\bigr]_1^n
\end{aligned}
$$

En évaluant à la borne supérieure, puis en retranchant la valeur à la borne inférieure,

$$\boxed{I_n=2\mathrm{e}^{-1}-(n+1)\mathrm{e}^{-n}}$$

### Q10

*2. a. Aire de $D_n$.*

> [!INDICATION]
> Utiliser la position relative sur l’intervalle situé entre les deux droites verticales. Examiner aussi le cas où ces droites coïncident.

#### Solution

Pour $n>1$, sur tout $[1,n]$, on a $f(x)>2x-1$. L’aire entre deux courbes est l’intégrale de l’ordonnée supérieure moins l’ordonnée inférieure, entre les abscisses qui bornent le domaine.

$$
\begin{aligned}
\operatorname{Aire}(D_n)&=\int_1^n\bigl(f(x)-(2x-1)\bigr)\,\mathrm{d}x\\
                        &=\int_1^n x\mathrm{e}^{-x}\,\mathrm{d}x
\end{aligned}
$$

Pour $n=1$, l’aire est nulle et l’intégrale de $1$ à $1$ vaut zéro. En unités d’aire, on a donc dans les deux cas

$$\boxed{\operatorname{Aire}(D_n)=I_n}$$

### Q11

*2. b. Limite de l’aire.*

> [!INDICATION]
> Repérer, dans l’expression de $I_n$, le terme qui dépend de $n$. Le scinder pour reconnaître le quotient déjà rencontré lors de l’étude des limites.

#### Solution

La partie constante de $I_n$ vaut $2\mathrm{e}^{-1}$. Pour la partie variable,

$$(n+1)\mathrm{e}^{-n}=\frac{n}{\mathrm{e}^{n}}+\frac{1}{\mathrm{e}^{n}}$$

Le premier quotient tend vers zéro par croissance comparée. Le second tend vers zéro puisque $\mathrm{e}^n$ tend vers $+\infty$. On en déduit, en unités d’aire,

$$\boxed{\lim_{n\to+\infty}\operatorname{Aire}(D_n)=\frac{2}{\mathrm{e}}}$$

## Exercice 2

Dans une représentation paramétrique, les coefficients du paramètre donnent un vecteur directeur. Les termes constants donnent les coordonnées d’un point de la droite. L’énoncé laisse ouverte la nature du repère. Pour les affirmations 2 et 4, on suppose le repère orthonormé afin d’interpréter les coefficients d’une équation cartésienne comme les coordonnées d’un vecteur normal.

### Q12

*1. Parallélisme de $D$ et $D'$.*

> [!INDICATION]
> Relever les vecteurs directeurs, puis chercher un même facteur de proportionnalité pour leurs trois coordonnées. Tester l’appartenance d’un point pour savoir si les droites sont distinctes.

#### Solution

On lit les coefficients du paramètre dans chaque représentation.

$$\vec d=\begin{pmatrix}-1\\3\\4\end{pmatrix}$$

$$\vec d'=\begin{pmatrix}2\\-6\\-8\end{pmatrix}$$

La multiplication de $\vec d$ par $-2$ donne $\vec d'$, donc les directions sont parallèles.

Dans $D'$, le paramètre nul donne le point $(2\,;4\,;9)$. Pour atteindre l’abscisse $2$ sur $D$, il faut prendre $t=1$. L’ordonnée correspondante vaut $1$. Les deux droites sont donc distinctes. **L’affirmation est vraie.**

### Q13

*2. Orthogonalité de $D$ et du plan $(ABC)$.*

> [!INDICATION]
> Observer la coordonnée commune aux trois points. Utiliser le fait que les trois points déterminent un plan.

> [!INDICATION]
> Dans le repère orthonormé, lire un vecteur normal à ce plan. Comparer sa direction à celle de $D$.

#### Solution

Les points $A$, $B$ et $C$ appartiennent tous au plan d’équation $y=3$. Comme ils sont non alignés, ce plan est exactement $(ABC)$. Dans le repère supposé orthonormé, un vecteur normal à ce plan est

$$\vec{\jmath}=\begin{pmatrix}0\\1\\0\end{pmatrix}$$

Pour que $D$ soit orthogonale à $(ABC)$, il faudrait que son vecteur directeur soit colinéaire à $\vec{\jmath}$. La première coordonnée de $\vec d$ vaut $-1$, ce qui exclut cette colinéarité. **Sous l’hypothèse du repère orthonormé, l’affirmation est fausse.**

### Q14

*3. Intersection de $D$ et de $\Delta$.*

> [!INDICATION]
> Utiliser un paramètre par droite. Résoudre d’abord les égalités d’ordonnées et d’abscisses, puis vérifier les cotes avec les valeurs trouvées.

#### Solution

Un point commun devrait avoir les mêmes trois coordonnées dans les deux représentations. En commençant par l’ordonnée, on obtient

$$-2+3t=1-3t'$$

Donc $t'=1-t$. En remplaçant $t'$ dans l’égalité d’abscisses,

$$3-t=-4+2(1-t)$$

On trouve $t=-5$, puis $t'=6$. À ces paramètres, les cotes valent

$$z_D(-5)=-19$$

$$z_{\Delta}(6)=8$$

Les cotes diffèrent. L’unique couple de paramètres qui donne les mêmes abscisses et ordonnées échoue pour la troisième coordonnée. **L’affirmation est fausse.**

> [!PIEGE]
> Deux droites de l’espace peuvent donner le même point quand on projette sur le plan des deux premières coordonnées. La cote permet de vérifier l’intersection dans l’espace.

### Q15

*4. Projection orthogonale de $E$ sur $P$.*

> [!INDICATION]
> Vérifier séparément l’appartenance de $F$ au plan et la perpendicularité de $(EF)$ à ce plan. Lire une normale dans l’équation cartésienne de $P$.

#### Solution

On remplace d’abord $x$, $y$ et $z$ par les coordonnées de $F$ dans le membre de gauche de l’équation de $P$.

$$2(-3)-3(-3)+3-6=0$$

Le point $F$ appartient à $P$. On calcule ensuite le vecteur dirigé de $E$ vers $F$.

$$\overrightarrow{EF}=\begin{pmatrix}-3-(-5)\\-3-0\\3-2\end{pmatrix}$$

$$\overrightarrow{EF}=\begin{pmatrix}2\\-3\\1\end{pmatrix}$$

Dans le repère supposé orthonormé, les coefficients des variables dans l’équation de $P$ donnent précisément les coordonnées de cette normale. La droite $(EF)$ est donc perpendiculaire au plan et le rencontre en $F$. **Sous cette hypothèse, l’affirmation est vraie.**

### Q16

*5. Parallélisme de $P'$ et de $D$ selon $a$.*

> [!INDICATION]
> Substituer les coordonnées d’un point de $D$ dans l’équation de $P'$. Pour quelle condition sur le coefficient du paramètre peut-on éviter une intersection en un unique point ?

> [!INDICATION]
> Une fois la condition trouvée, contrôler le terme constant et compter les solutions réelles de l’équation en $a$.

#### Solution

Notons $L_a(t)$ le membre de gauche de l’équation de $P'$ évalué au point de $D$ de paramètre $t$.

$$
\begin{aligned}
L_a(t)&=-3(3-t)+(-2+3t)-a^2(1+4t)+3\\
      &=(6-4a^2)t-8-a^2
\end{aligned}
$$

Si le coefficient de $t$ est non nul, il y a un unique paramètre pour lequel $L_a(t)$ s’annule. La droite traverse alors le plan. S’il est nul, $L_a(t)$ vaut constamment $-8-a^2$, une quantité strictement négative. La droite et le plan sont alors strictement parallèles.

$$6-4a^2=0$$

Cette condition équivaut à $a^2=\frac32$. Comme le second membre est positif, il y a deux racines réelles opposées.

$$\boxed{a\in\left\{-\sqrt{\frac32},\,\sqrt{\frac32}\right\}}$$

**L’affirmation est fausse.**

## Exercice 3

Dans la notation $P_A(B)$, le groupe de référence est $A$. Le calcul porte sur la part de ce groupe qui vérifie aussi $B$. On conserve les valeurs exactes en cours de calcul et on arrondit les probabilités demandées au dix-millième.

### Q17

*1. Probabilités données par l’énoncé.*

> [!INDICATION]
> Identifier les pourcentages qui concernent la population entière et celui qui décrit un groupe déjà défini par une condition.

#### Solution

La population entière est le groupe de référence pour les deux premières données. On lit

$$\boxed{P(C)=0{,}0200}$$

$$\boxed{P(V)=0{,}9000}$$

Le troisième pourcentage se rapporte aux personnes contaminées. Le passage à l’écriture décimale donne directement

$$\boxed{P_C(V)=0{,}6200}$$

### Q18

*2. a. Probabilité de $C\cap V$.*

> [!INDICATION]
> Dans un arbre, suivre le chemin qui passe d’abord par $C$, puis par $V$. Quelle opération donne la probabilité associée au chemin complet ?

#### Solution

La part des personnes contaminées et vaccinées s’obtient en multipliant la part des personnes contaminées dans la population par la part des vaccinés dans ce groupe.

$$
\begin{aligned}
P(C\cap V)&=P(C)P_C(V)\\
          &=0{,}0200\times 0{,}6200
\end{aligned}
$$

$$\boxed{P(C\cap V)=0{,}0124}$$

### Q19

*2. b. Probabilité de $\overline{C}\cap V$.*

> [!INDICATION]
> Partager les personnes vaccinées en deux groupes selon leur statut de contamination. Utiliser la probabilité déjà calculée pour l’un des groupes.

#### Solution

Toute personne vaccinée appartient à l’un des deux groupes $C\cap V$ ou $\overline{C}\cap V$. Comme ils sont disjoints, leurs probabilités s’ajoutent.

$$P(V)=P(C\cap V)+P(\overline{C}\cap V)$$

On isole le terme cherché.

$$
\begin{aligned}
P(\overline{C}\cap V)&=P(V)-P(C\cap V)\\
                    &=0{,}9000-0{,}0124
\end{aligned}
$$

$$\boxed{P(\overline{C}\cap V)=0{,}8876}$$

### Q20

*3. Arbre des probabilités.*

> [!INDICATION]
> Attribuer une probabilité à chaque branche du premier niveau. À chaque nœud, les deux probabilités sortantes ont pour somme $1$.

> [!INDICATION]
> Dans le groupe des personnes non contaminées, exprimer la part de celles qui sont vaccinées sous forme d’un quotient de probabilités.

#### Solution

Les deux branches du premier niveau portent $P(C)$ et $P(\overline{C})$. Sous $C$, la branche de $V$ porte la probabilité conditionnelle donnée par l’énoncé. La branche de $\overline{V}$ reçoit son complément à $1$.

Sous $\overline{C}$, on utilise la définition de la probabilité conditionnelle.

$$
\begin{aligned}
P_{\overline{C}}(V)&=\frac{P(\overline{C}\cap V)}{P(\overline{C})}\\
                   &=\frac{0{,}8876}{0{,}9800}
\end{aligned}
$$

La dernière branche se calcule par complément à $1$. On obtient l’arbre pondéré ci-dessous, avec les probabilités au dix-millième.

```text
Tirage
|-- 0,0200 --> C
|   |-- 0,6200 --> V
|   `-- 0,3800 --> non V
`-- 0,9800 --> non C
    |-- 0,9057 --> V
    `-- 0,0943 --> non V
```

> [!METHODE]
> Pour contrôler la probabilité totale de $V$, multiplier les poids le long de chacun des deux chemins qui aboutissent à $V$, puis additionner les probabilités obtenues. Employer les quotients exacts si des poids ont été arrondis.

### Q21

*4. Calcul et interprétation de $P_V(C)$.*

> [!INDICATION]
> Dans le quotient définissant la probabilité conditionnelle, placer au dénominateur la probabilité du groupe de référence de la question.

#### Solution

Le groupe de référence est maintenant celui des personnes vaccinées. Dans ce groupe, on cherche la proportion de personnes contaminées.

$$
\begin{aligned}
P_V(C)&=\frac{P(V\cap C)}{P(V)}\\
      &=\frac{0{,}0124}{0{,}9000}
\end{aligned}
$$

$$\boxed{P_V(C)\approx 0{,}0138}$$

**Parmi les personnes vaccinées, environ $1{,}38\,\%$ ont été contaminées.**

> [!PIEGE]
> L’ordre des événements est décisif dans une probabilité conditionnelle. Dans $P_V(C)$, on rapporte l’intersection à $V$. Dans $P_C(V)$, on la rapporte à $C$.

### Q22

*5. a. Comparaison des effectifs parmi les personnes non contaminées.*

> [!INDICATION]
> Revenir aux deux branches qui partent de $\overline{C}$. Pour vérifier le facteur demandé, comparer la part des vaccinés au décuple de la part des non-vaccinés.

#### Solution

Dans la population, les personnes non contaminées se répartissent entre les vaccinés et les non-vaccinés. La part de celles qui sont non vaccinées vaut

$$
\begin{aligned}
P(\overline{C}\cap\overline{V})&=P(\overline{C})-P(\overline{C}\cap V)\\
                             &=0{,}9800-0{,}8876\\
                             &=0{,}0924
\end{aligned}
$$

Pour comparer les deux effectifs, on peut diviser leurs parts dans la population entière, car elles se rapportent au même effectif total. Le rapport des vaccinés aux non-vaccinés est donc

$$\frac{P(\overline{C}\cap V)}{P(\overline{C}\cap\overline{V})}=\frac{0{,}8876}{0{,}0924}$$

Ce rapport s’arrondit à $9{,}6061$. Pour un rapport de $10$, la part de la population à la fois vaccinée et non contaminée devrait atteindre $0{,}9240$. Cette part vaut $0{,}8876$. **L’affirmation est fausse.**

### Q23

*5. b. Part de personnes non contaminées parmi les vaccinés.*

> [!INDICATION]
> Utiliser les événements contraires à l’intérieur du groupe des vaccinés. Comparer la proportion obtenue au seuil écrit en décimal.

#### Solution

Parmi les personnes vaccinées, être non contaminé est l’événement contraire d’être contaminé. En gardant la valeur exacte calculée pour $P_V(C)$,

$$
\begin{aligned}
P_V(\overline{C})&=1-P_V(C)\\
                 &=1-\frac{0{,}0124}{0{,}9000}
\end{aligned}
$$

$$P_V(\overline{C})\approx 0{,}9862$$

Cela représente environ $98{,}62\,\%$ des personnes vaccinées. Le seuil est strictement dépassé, puisque la proportion exacte de contaminés parmi les vaccinés est inférieure à $0{,}0200$. **L’affirmation est vraie.**

### Q24

*6. a. Loi de $X$.*

> [!INDICATION]
> Vérifier combien d’épreuves sont répétées, ce qui constitue un succès et ce que permet l’hypothèse du tirage avec remise.

#### Solution

Un tirage a deux issues. Le succès est « la personne est contaminée », avec la probabilité $p=0{,}02$. Les vingt épreuves ont toutes ce même paramètre et sont indépendantes dans le modèle avec remise.

Le nombre de succès de $n$ épreuves de Bernoulli indépendantes de même paramètre $p$ suit la loi binomiale de paramètres $n$ et $p$. Ici, $X$ compte les contaminations dans le groupe de vingt personnes.

$$\boxed{X\sim\mathcal{B}(20\,;0{,}02)}$$

### Q25

*6. b. Probabilité d’avoir exactement quatre personnes contaminées.*

> [!INDICATION]
> Compter les choix de quatre positions de succès parmi vingt. Multiplier par la probabilité d’une configuration fixée, où chaque autre position est un échec.

#### Solution

Pour une loi binomiale de paramètres $n$ et $p$, la formule est

$$P(X=k)=\binom nk p^k(1-p)^{n-k}$$

Le coefficient binomial compte ici les choix des quatre personnes contaminées parmi les vingt positions de tirage. Pour un choix fixé, l’indépendance donne quatre facteurs $0{,}02$ et seize facteurs $0{,}98$.

$$P(X=4)=\binom{20}{4}(0{,}02)^4(0{,}98)^{16}$$

La valeur décimale commence par $0{,}000561\ldots$. Au dix-millième,

$$\boxed{P(X=4)\approx 0{,}0006}$$

## Exercice 4 — Partie A · Conjecture

La récurrence utilise deux termes successifs pour obtenir le suivant. Le tableau permet d’observer le début de la suite.

### Q26

*1. Tableau des premières valeurs de $u_n$.*

> [!INDICATION]
> Pour chaque case vide, prendre le terme situé juste avant, puis lui retrancher le quart du terme situé deux cases avant. Garder les fractions exactes.

#### Solution

Avec $n=1$ dans la récurrence, on trouve

$$u_3=\frac12-\frac14\times\frac12$$

Pour la case suivante, les termes à utiliser sont $u_3$ et $u_2$. En poursuivant de la même façon, on obtient le tableau demandé.

$$
\begin{array}{c|cccccc}
n & 0 & 1 & 2 & 3 & 4 & 5 \\
\hline
u_n & 0 & \frac12 & \frac12 & \frac38 & \frac14 & \frac{5}{32}
\end{array}
$$

### Q27

*2. Limite conjecturée.*

> [!INDICATION]
> Observer le sens d’évolution après le palier des premiers rangs et repérer vers quelle valeur les derniers termes semblent se rapprocher.

#### Solution

Les derniers termes calculés diminuent et restent positifs. Ils suggèrent une diminution vers zéro. **On conjecture que $(u_n)$ tend vers $0$.** Les parties suivantes serviront à établir cette limite à partir de propriétés valables à tout rang.

## Exercice 4 — Partie B · Étude d’une suite auxiliaire

Pour reconnaître une suite géométrique, on cherche une constante $q$ telle que chaque terme s’obtienne en multipliant le précédent par $q$. On développera donc $w_{n+1}$ à partir de la récurrence de $(u_n)$.

### Q28

*1. Calcul de $w_0$.*

> [!INDICATION]
> Remplacer $n$ par $0$ dans la définition de $w_n$ et lire les deux termes de $(u_n)$ utilisés.

#### Solution

Le terme $w_0$ fait intervenir les valeurs initiales $u_1=\frac12$ et $u_0=0$.

$$
\begin{aligned}
w_0&=u_1-\frac12u_0\\
   &=\frac12-\frac12\times 0
\end{aligned}
$$

$$\boxed{w_0=\frac12}$$

### Q29

*2. Caractère géométrique de $(w_n)$.*

> [!INDICATION]
> Écrire $w_{n+1}$ avec la définition de la suite auxiliaire. Remplacer le terme de plus grand indice à l’aide de la récurrence.

> [!INDICATION]
> Mettre en facteur le coefficient qui reste devant $u_{n+1}$ et reconnaître l’expression dans la parenthèse.

#### Solution

Pour tout $n\in\mathbb{N}$, le premier terme de l’expression de $w_{n+1}$ est $u_{n+2}$. La récurrence donne

$$
\begin{aligned}
w_{n+1}&=u_{n+2}-\tfrac12 u_{n+1}\\
       &=u_{n+1}-\tfrac14u_n-\tfrac12u_{n+1}\\
       &=\tfrac12u_{n+1}-\tfrac14u_n\\
       &=\tfrac12\bigl(u_{n+1}-\tfrac12u_n\bigr)\\
       &=\tfrac12w_n
\end{aligned}
$$

On a fait apparaître la même relation multiplicative à tout rang. **La suite $(w_n)$ est géométrique de raison $\frac12$.**

### Q30

*3. Expression de $w_n$ en fonction de $n$.*

> [!INDICATION]
> Utiliser la formule explicite d’une suite géométrique en prenant comme terme initial celui de rang $0$.

#### Solution

Entre le rang $0$ et le rang $n$, on multiplie $n$ fois par la raison. On utilise donc la formule du cours avec la raison et la valeur initiale trouvées.

$$
\begin{aligned}
w_n&=w_0\left(\frac12\right)^n\\
   &=\frac12\left(\frac12\right)^n
\end{aligned}
$$

En regroupant les puissances de même base, pour tout entier naturel $n$,

$$\boxed{w_n=\left(\frac12\right)^{n+1}}$$

### Q31

*4. Relation entre $u_{n+1}$ et $u_n$.*

> [!INDICATION]
> Isoler $u_{n+1}$ dans la définition de $w_n$. Remplacer ensuite la suite auxiliaire par l’expression obtenue.

#### Solution

À partir de la définition de $w_n$, on ajoute $\frac12u_n$ aux deux membres.

$$u_{n+1}=w_n+\frac12u_n$$

Comme $w_n$ est explicite, on obtient pour tout entier naturel $n$

$$\boxed{u_{n+1}=\left(\frac12\right)^{n+1}+\frac12u_n}$$

Cette relation donne $u_{n+1}$ en fonction d’un seul terme précédent de la suite et d’une puissance connue.

### Q32

*5. Expression de $u_n$ par récurrence.*

> [!INDICATION]
> Vérifier la formule au rang $0$. Pour passer de $n$ à $n+1$, utiliser la relation qui vient d’être obtenue et faire apparaître une puissance commune.

#### Solution

**Initialisation.** La formule attendue au rang $0$ donne $0\left(\frac12\right)^0$, qui vaut $0$. L’égalité est vérifiée puisque $u_0=0$.

**Hérédité.** On fixe un entier naturel $n$ et on suppose que $u_n=n\left(\frac12\right)^n$. La relation précédente donne

$$
\begin{aligned}
u_{n+1}&=\left(\frac12\right)^{n+1}+\frac12n\left(\frac12\right)^n\\
       &=\left(\frac12\right)^{n+1}+n\left(\frac12\right)^{n+1}\\
       &=(n+1)\left(\frac12\right)^{n+1}
\end{aligned}
$$

La formule est donc vraie au rang $n+1$.

**Conclusion.** Par le principe de récurrence, pour tout $n\in\mathbb{N}$,

$$\boxed{u_n=n\left(\frac12\right)^n}$$

## Exercice 4 — Partie C · Étude de la suite $(u_n)$

On exploite la formule explicite pour établir une décroissance et une minoration. Le théorème de convergence s’applique alors à la suite à partir du rang $1$.

### Q33

*1. Décroissance à partir du rang $1$.*

> [!INDICATION]
> Calculer la différence $u_{n+1}-u_n$ à partir de la formule explicite. Mettre en facteur la puissance de $\frac12$ qui figure dans $u_{n+1}$.

#### Solution

Pour tout $n\geq 1$,

$$
\begin{aligned}
u_{n+1}-u_n&=(n+1)\left(\frac12\right)^{n+1}-n\left(\frac12\right)^n\\
           &=(n+1)\left(\frac12\right)^{n+1}-2n\left(\frac12\right)^{n+1}\\
           &=(1-n)\left(\frac12\right)^{n+1}
\end{aligned}
$$

La puissance est strictement positive, tandis que $1-n$ est négatif ou nul pour $n\geq 1$. On en déduit $u_{n+1}\leq u_n$. **La suite est décroissante à partir du rang $1$.**

Le passage de $u_1$ à $u_2$ est un cas d’égalité. À partir de $n=2$, la différence est strictement négative.

### Q34

*2. Convergence de $(u_n)$.*

> [!INDICATION]
> Une suite décroissante converge si elle est minorée. Lire un minorant valable pour tous les indices dans la formule de $u_n$.

#### Solution

Pour tout entier naturel $n$, le facteur $n$ est positif ou nul et la puissance de $\frac12$ est positive. Donc $u_n\geq 0$. La suite à partir du rang $1$ est à la fois décroissante et minorée par zéro. Le théorème de convergence des suites monotones lui assure une limite réelle. Le premier terme est sans effet sur cette convergence. **La suite $(u_n)$ converge.**

### Q35

*3. Calcul de la limite.*

> [!INDICATION]
> Regrouper les termes en $\ell$ dans l’équation fournie, puis résoudre l’équation obtenue.

#### Solution

La convergence étant établie, on note $\ell$ la limite réelle. L’équation admise dans l’énoncé est

$$\ell=\ell-\frac14\ell$$

En retranchant $\ell$ aux deux membres et en multipliant par $-4$, on obtient $\ell=0$.

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

> [!METHODE]
> L’équation se retrouve en passant à la limite dans la récurrence, car une suite convergente et ses décalées ont la même limite. La convergence démontrée à la question précédente autorise ce passage.

## Bilan

- **Analyse.** Pour obtenir la croissance de $f$, remonter du signe de la dérivée seconde aux variations de $f'$, puis vérifier le signe du minimum de $f'$. La comparaison de deux ordonnées sert ensuite à choisir l’intégrande d’une aire.
- **Géométrie.** Lire les directions dans les représentations paramétriques. Pour une intersection, vérifier toutes les coordonnées. Pour une projection, vérifier l’appartenance et l’orthogonalité.
- **Probabilités.** Identifier le groupe de référence avant chaque quotient. Dans un arbre, multiplier le long d’un chemin et additionner les chemins disjoints. Pour la loi binomiale, vérifier l’indépendance et la probabilité commune des succès.
- **Suites.** Une suite auxiliaire géométrique peut simplifier une récurrence à deux termes. La formule explicite donne ensuite la monotonie et la minoration, qui justifient le calcul de limite.
