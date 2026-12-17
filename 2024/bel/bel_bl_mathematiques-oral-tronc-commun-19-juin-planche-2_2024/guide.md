# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80ba3e1ad1032f7ad64a66c67497e1fe41851bc5#diff-d45028e4e97fd0e6521df88a3ce59548e25c98863d3e0a69b06d410dd8351704) |

## Présentation du sujet

Les deux exercices doivent être présentés, dans l’ordre de son choix. La préparation dure 90 minutes et l’interrogation environ 30 minutes. Le sujet recommande un exposé initial de 10 à 15 minutes. Le jury approfondit ensuite les questions qu’il choisit.

Le premier exercice calcule des moments de produits, puis étudie le cours par une moyenne de logarithmes. Le second mobilise le calcul algébrique, le gradient et la géométrie plane. Le choix du seuil probabiliste et la classification du point critique demandent une attention particulière.

Pendant la préparation, commencer par les moments de $R_1$ et l’encadrement, puis réserver du temps au seuil et aux tracés. À l’oral, justifier chaque factorisation et la construction des niveaux à partir de leurs intersections avec les axes.

## Exercice 1

Le cours à une date donnée dépend de tous les multiplicateurs depuis le début. Ce sont ces multiplicateurs qui sont indépendants.

**Rappel de cours** — L’espérance d’un produit de variables indépendantes intégrables se factorise. La variance d’une somme de variables indépendantes de carré intégrable est la somme de leurs variances. La variance d’une moyenne de $n$ variables indépendantes de même loi est donc la variance commune divisée par $n$.

### Q1

> [!INDICATION]
> Dérouler la récurrence pour faire apparaître les multiplicateurs de chaque jour. Quelle hypothèse permet alors de factoriser l’espérance ?

#### Solution

En partant de $X_0=1$, on obtient pour $n\ge 1$

$$X_n=R_1\cdots R_n$$

Chaque facteur prend deux valeurs équiprobables. On calcule

$$\mathbb E[R_1]=\frac{(1-a)+(1+a)}2$$

Les deux écarts à $1$ s’annulent, si bien que tous les facteurs ont une espérance égale à $1$. Comme ils sont indépendants,

$$\mathbb E[X_n]=\mathbb E[R_1]\cdots\mathbb E[R_n]$$

Pour $n=0$, $X_0$ vaut $1$ avec certitude. Ainsi, pour tout $n\ge 0$,

$$\boxed{\mathbb E[X_n]=1}$$

### Q2

> [!INDICATION]
> Partir de la formule de la variance qui fait intervenir le moment d’ordre deux.

> [!INDICATION]
> Mettre le produit de Q1 au carré. L’indépendance se conserve en appliquant séparément à chaque facteur la fonction carré.

#### Solution

Le carré de $X_n$ est le produit des $R_k^2$. Les carrés des facteurs sont indépendants et ont tous la même espérance, donnée par

$$\mathbb E[R_1^2]=\frac{(1-a)^2+(1+a)^2}2$$

Les termes linéaires en $a$ se compensent et le résultat est $1+a^2$. Pour $n\ge 1$, la factorisation de l’espérance donne

$$\mathbb E[X_n^2]=(1+a^2)^n$$

Cette expression vaut aussi pour $n=0$. On utilise alors l’identité

$$\operatorname{Var}(X_n)=\mathbb E[X_n^2]-\bigl(\mathbb E[X_n]\bigr)^2$$

En reportant l’espérance trouvée en Q1, on obtient pour tout $n\ge 0$

$$\boxed{\operatorname{Var}(X_n)=(1+a^2)^n-1}$$

On retrouve bien une variance nulle au jour initial. Comme $a>0$, la variance croît avec $n$.

> [!METHODE]
> Pour étudier la variance d’un produit indépendant, calculer séparément l’espérance et le moment d’ordre deux. Chacun de ces deux calculs utilise une factorisation.

### Q3

> [!INDICATION]
> Dans la formule de covariance, exprimer le produit $X_1X_2$ à l’aide des deux multiplicateurs. Lequel apparaît deux fois ?

#### Solution

Par définition,

$$\operatorname{Cov}(X_1,X_2)=\mathbb E[X_1X_2]-\mathbb E[X_1]\,\mathbb E[X_2]$$

Le premier cours vaut $R_1$ et le deuxième vaut $R_1R_2$. On regroupe les deux occurrences de $R_1$.

$$X_1X_2=R_1^2R_2$$

Puisque $R_1^2$ et $R_2$ sont indépendants, l’espérance de ce produit vaut $\mathbb E[R_1^2]\,\mathbb E[R_2]$. Les questions précédentes donnent $1+a^2$ pour le premier terme de la covariance et $1$ pour le second.

$$\boxed{\operatorname{Cov}(X_1,X_2)=a^2}$$

La covariance est strictement positive. Les deux cours sont donc dépendants.

> [!PIEGE]
> Pour décider si l’on peut factoriser une espérance, remonter aux variables de départ. Ici, les deux cours dépendent du multiplicateur $R_1$.

### Q4

> [!INDICATION]
> Appliquer le logarithme aux deux valeurs possibles, puis en prendre la moyenne. Regrouper les logarithmes pour lire le signe.

#### Solution

Les deux valeurs de $R_1$ sont strictement positives. Leurs logarithmes sont donc définis et équiprobables. En notant $m$ l’espérance de $\ln R_1$, on obtient

$$m=\frac{\ln(1-a)+\ln(1+a)}{2}$$

La somme des logarithmes est le logarithme du produit $(1-a)(1+a)$.

$$\boxed{m=\frac12\ln(1-a^2)}$$

Le produit $1-a^2$ est strictement compris entre zéro et un. Le logarithme est croissant et s’annule en un, donc **$m<0$**.

### Q5

> [!INDICATION]
> Transformer le produit en somme, puis diviser par $n$ pour travailler avec une moyenne. Quelle est l’espérance de cette moyenne ?

> [!INDICATION]
> Placer le seuil logarithmique entre l’espérance de la moyenne et zéro. Utiliser l’écart au seuil pour appliquer l’inégalité de Bienaymé–Tchebychev.

#### Solution

Pour $n\ge 1$, posons $Y_n=(\ln X_n)/n$. En prenant le logarithme du produit de facteurs positifs obtenu en Q1,

$$Y_n=\frac{\ln R_1+\cdots+\ln R_n}{n}$$

Les logarithmes sont indépendants et de même loi, d’espérance $m$. Leur variance commune $\sigma^2$ est finie, puisque la loi comporte deux valeurs. On a donc

$$\mathbb E[Y_n]=m$$

$$\operatorname{Var}(Y_n)=\frac{\sigma^2}{n}$$

Puisque $m<0$, on place le seuil $-\delta$ à mi-distance entre $m$ et zéro. Ainsi, $\delta=-m/2$ et, par Q4,

$$\boxed{\delta=-\frac14\ln(1-a^2)}$$

Soit $A_n$ l’événement $\{X_n\ge \mathrm e^{-\delta n}\}$. En prenant le logarithme puis en divisant par $n>0$, on voit que cet événement équivaut à $Y_n\ge-\delta$.

Par construction, $-\delta=m+\delta$. Ainsi, sur $A_n$, la distance de $Y_n$ à $m$ est au moins $\delta$. L’inégalité de Bienaymé–Tchebychev donne alors

$$\mathbb P(A_n)\le\frac{\sigma^2}{n\delta^2}$$

La borne tend vers zéro, donc **le cours se trouve sous le seuil exponentiel avec une probabilité qui tend vers un**. Pour tout $\varepsilon>0$, le seuil $\mathrm e^{-\delta n}$ finit par être inférieur à $\varepsilon$. L’événement $\{X_n\ge\varepsilon\}$ est alors inclus dans $A_n$, ce qui donne la convergence en probabilité de $X_n$ vers zéro.

Le cours conserve une espérance égale à $1$. Sur le complémentaire de $A_n$, sa contribution à l’espérance vérifie

$$\mathbb E[X_n\mathbf 1_{A_n^c}]\le\mathrm e^{-\delta n}$$

Cette contribution est positive ou nulle et tend donc vers zéro. Les deux contributions se somment à $1$, d’où

$$\mathbb E[X_n\mathbf 1_{A_n}]\longrightarrow 1$$

Les valeurs prises sur $A_n$, dont la probabilité tend vers zéro, fournissent ainsi presque toute l’espérance du cours.

> [!METHODE]
> Dans un produit de facteurs positifs, le logarithme fait apparaître le taux moyen par étape. Pour majorer la probabilité de franchir un seuil supérieur à sa moyenne, appliquer Bienaymé–Tchebychev avec l’écart entre les deux. Ici, tout $\delta$ strictement compris entre zéro et $-m$ donne un écart positif.

## Exercice 2

Les signes des coordonnées aident à tracer les niveaux. Leurs rapports permettent de tester la dernière majoration.

**Rappel de cours** — En un extremum local d’une fonction différentiable sur $\mathbb R^2$, les deux dérivées partielles s’annulent. Pour classer un point critique, on peut étudier la différence entre la valeur de la fonction et sa valeur au point le long de courbes qui y passent. Une ligne de niveau de valeur $c$ rassemble les points où la fonction vaut $c$.

### Q1

> [!INDICATION]
> Dans la première inégalité, passer tous les termes du même côté et chercher un carré.

> [!INDICATION]
> Développer le carré qui définit $h$. On peut alors réutiliser la première inégalité pour la dernière.

#### Solution

Puisque $|xy|=|x|\,|y|$, la première différence se factorise en un carré.

$$g(x,y)-2|f(x,y)|=(|x|-|y|)^2$$

Cette différence est positive ou nulle pour tout $(x,y)$. On obtient

$$\boxed{2|f(x,y)|\le g(x,y)}$$

En développant $h$, on trouve

$$h(x,y)=g(x,y)+2|f(x,y)|$$

Comme le terme ajouté est positif ou nul,

$$\boxed{g(x,y)\le h(x,y)}$$

La première inégalité majore ce terme ajouté par $g(x,y)$. Il s’ensuit

$$\boxed{h(x,y)\le 2g(x,y)}$$

Le carré s’annule sur les deux diagonales du plan. C’est là que la première et la dernière inégalité deviennent des égalités. L’égalité du milieu exige $xy=0$ et a donc lieu sur les axes.

### Q2

> [!INDICATION]
> Calculer les deux dérivées partielles. Pour le point où elles s’annulent, comparer les signes du produit au voisinage du point dans deux directions.

#### Solution

$f$ est différentiable sur $\mathbb R^2$. En dérivant le produit $xy$ par rapport à une coordonnée, on maintient l’autre constante.

$$\nabla f(x,y)=(y,x)$$

**L’origine est l’unique point critique**, car le gradient s’annule exactement lorsque les deux coordonnées sont nulles. On a $f(0,0)=0$. Pour tout $t>0$, on peut comparer les valeurs prises sur les deux diagonales.

$$f(t,t)=t^2$$

$$f(t,-t)=-t^2$$

Ces points tendent vers l’origine lorsque $t$ tend vers zéro. Dans tout voisinage de l’origine, $f$ prend donc des valeurs strictement supérieures et strictement inférieures à sa valeur au point. **L’origine est un point selle, sans maximum ni minimum local.**

> [!METHODE]
> Chercher deux directions où la fonction prend, arbitrairement près du point critique, des valeurs de part et d’autre de sa valeur au point.

### Q3

> [!INDICATION]
> Considérer séparément un niveau négatif, le niveau zéro et un niveau strictement positif.

> [!INDICATION]
> Pour le niveau positif de $h$, retirer le carré puis traiter le quadrant où les deux coordonnées sont positives. Utiliser les symétries pour compléter le dessin.

#### Solution

Les fonctions $g$ et $h$ sont positives ou nulles partout et s’annulent seulement à l’origine $O$. Leurs niveaux strictement négatifs sont donc vides et leurs niveaux zéro se réduisent à $O$.

Pour un niveau $c>0$, posons $r=\sqrt c$. Le niveau $c$ de $g$ est le **cercle de centre $O$ et de rayon $r$**, d’équation

$$x^2+y^2=r^2$$

```text
              y
              ↑
          ╭───●───╮
        ╭─╯   │   ╰─╮
       ╱      │      ╲
       │      │      │
   ───●───────O───────●───→ x
       │      │      │
       ╲      │      ╱
        ╰─╮   │   ╭─╯
          ╰───●───╯
              │
```

Pour le niveau $c$ de $h$, on peut prendre la racine carrée puisque $|x|+|y|$ est positif ou nul. L’équation devient

$$|x|+|y|=r$$

Dans le premier quadrant fermé, l’équation est $x+y=r$ avec deux coordonnées positives ou nulles. On trace donc le segment entre $(r,0)$ et $(0,r)$.

Les réflexions par rapport aux axes conservent les valeurs absolues et donnent les trois autres côtés. On obtient le **contour du carré** de sommets $(\pm r,0)$ et $(0,\pm r)$.

```text
              y
              ↑
              ●
            ╱ │ ╲
          ╱   │   ╲
        ╱     │     ╲
   ───●───────O───────●───→ x
        ╲     │     ╱
          ╲   │   ╱
            ╲ │ ╱
              ●
              │
```

Dans les deux tracés, les points marqués sont à distance $r$ de l’origine. Quand le niveau positif varie, les tracés se déduisent de ceux du niveau $1$ par une homothétie de centre $O$ et de rapport $r$.

### Q4

> [!INDICATION]
> Diviser par $|xy|$ sur le domaine donné. Pour tester si le quotient est borné, garder une coordonnée fixe et faire varier l’autre de façon à approcher un axe.

#### Solution

Avec deux coordonnées non nulles, la majoration demandée revient à borner le quotient suivant sur tout le domaine.

$$\frac{g(x,y)}{|f(x,y)|}=\frac{|x|}{|y|}+\frac{|y|}{|x|}$$

Choisissons $x=1$ et $y=t$ avec $t>0$. Chaque couple ainsi obtenu est admissible et donne

$$\frac{g(1,t)}{|f(1,t)|}=t+\frac1t$$

Le second terme tend vers $+\infty$ lorsque $t$ tend vers zéro. Plus précisément, pour chaque $C>0$, le choix $t=1/(C+1)$ donne déjà un quotient supérieur à $C$. **Aucune constante $C>0$ ne peut donc convenir.**

> [!METHODE]
> Pour réfuter une majoration uniforme d’un quotient, chercher une famille admissible où le dénominateur devient arbitrairement petit alors que le numérateur reste éloigné de zéro.

## Bilan

- Pour un modèle multiplicatif, décider si la question porte sur les moments du produit ou sur son comportement en probabilité. Le passage au logarithme dans le second cas permet d’exploiter la variance d’une moyenne.
- Pour un extremum local en deux variables, revoir la distinction entre la recherche des points critiques par le gradient et leur classification par l’étude des valeurs voisines.
- Pour tracer un niveau avec des valeurs absolues, traiter d’abord une région où les signes sont fixés. Les symétries complètent le tracé dès lors qu’elles conservent l’équation du niveau.
