# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80ba3e1ad1032f7ad64a66c67497e1fe41851bc5#diff-33c554b49a91126b3b4b7f0712c2ec97da72f9d7059dd9d07b7669140e2b92c1) |

## Présentation du sujet

La planche comporte deux exercices à présenter dans l’ordre de son choix. La préparation dure 90 minutes et l’interrogation environ 30 minutes. Le sujet recommande 10 à 15 minutes pour l’exposé initial.

Le premier exercice étudie les moments et le comportement en probabilité d’un cours soumis chaque jour à un facteur aléatoire. Le second compare trois fonctions de deux variables, étudie un point critique et demande de tracer deux familles de lignes de niveau.

## Exercice 1

### Q1

#### Solution

En itérant la récurrence à partir de $X_0=1$, on obtient pour $n\ge 1$

$$X_n=R_1\cdots R_n$$

La moyenne des deux valeurs équiprobables $1-a$ et $1+a$ vaut $1$. Par indépendance, l’espérance du produit est le produit des espérances. Comme $X_0$ est la constante $1$, on a pour tout $n\ge 0$

$$\boxed{\mathbb E[X_n]=1}$$

### Q2

#### Solution

Le moment d’ordre deux du facteur journalier est

$$\mathbb E[R_1^2]=\frac{(1-a)^2+(1+a)^2}{2}$$

Il vaut donc $1+a^2$. Les carrés des facteurs sont indépendants. En prenant l’espérance du produit des carrés, on obtient pour $n\ge 1$

$$\mathbb E[X_n^2]=(1+a^2)^n$$

Cette formule vaut aussi pour $n=0$, puisque $X_0=1$. On soustrait le carré de l’espérance calculée en Q1. Pour tout $n\ge 0$,

$$\boxed{\operatorname{Var}(X_n)=(1+a^2)^n-1}$$

### Q3

#### Solution

On a $X_1X_2=R_1^2R_2$. Par indépendance de $R_1$ et $R_2$,

$$\mathbb E[X_1X_2]=\mathbb E[R_1^2]\,\mathbb E[R_2]$$

Ce produit vaut $1+a^2$. Pour obtenir la covariance, on soustrait $\mathbb E[X_1]\mathbb E[X_2]$, qui vaut $1$ d’après Q1.

$$\boxed{\operatorname{Cov}(X_1,X_2)=a^2}$$

### Q4

#### Solution

Notons $m$ l’espérance de $\ln R_1$. Par équiprobabilité,

$$m=\frac{\ln(1-a)+\ln(1+a)}{2}$$

Les deux arguments des logarithmes sont positifs. En réunissant les logarithmes, on obtient

$$\boxed{m=\frac12\ln(1-a^2)}$$

Comme $1-a^2$ est strictement compris entre $0$ et $1$, **$m$ est strictement négatif**.

### Q5

#### Solution

Pour $n\ge 1$, notons $Y_n$ la moyenne de $\ln R_1,\ldots,\ln R_n$. La positivité des facteurs et la formule du produit donnent

$$Y_n=\frac{\ln X_n}{n}$$

Les logarithmes sont indépendants et de même loi, d’espérance $m$ et de variance finie $\sigma^2$. On a donc $\mathbb E[Y_n]=m$ et $\operatorname{Var}(Y_n)=\sigma^2/n$. Choisissons $\delta=-m/2$, strictement positif d’après Q4.

$$\boxed{\delta=-\frac14\ln(1-a^2)}$$

Soit $A_n$ l’événement $\{X_n\ge\mathrm e^{-\delta n}\}$. Par croissance du logarithme, il équivaut à $Y_n\ge -\delta$. Comme $-\delta=m+\delta$, l’événement $A_n$ entraîne $|Y_n-m|\ge\delta$. L’inégalité de Bienaymé–Tchebychev donne

$$\mathbb P(A_n)\le \frac{\sigma^2}{n\delta^2}$$

**La probabilité demandée tend vers zéro.** Avec une probabilité qui tend vers un, le cours se trouve sous un seuil qui décroît exponentiellement. Pour tout $\varepsilon>0$, le seuil finit par être inférieur à $\varepsilon$ et $\{X_n\ge\varepsilon\}$ est alors inclus dans $A_n$. Le cours converge donc en probabilité vers zéro, avec une espérance constante égale à $1$.

## Exercice 2

### Q1

#### Solution

Pour tout couple $(x,y)$, on a

$$g(x,y)-2|f(x,y)|=(|x|-|y|)^2$$

Le carré est positif ou nul, d’où **$2|f(x,y)|\le g(x,y)$**. Le développement de $h$ donne

$$h(x,y)=g(x,y)+2|f(x,y)|$$

Le terme ajouté à $g(x,y)$ est compris entre zéro et $g(x,y)$. Il vient **$g(x,y)\le h(x,y)$**, puis **$h(x,y)\le 2g(x,y)$**.

### Q2

#### Solution

La fonction $f$ est polynomiale et son gradient vaut

$$\nabla f(x,y)=(y,x)$$

Le gradient s’annule uniquement en $(0,0)$, où $f$ vaut zéro. Pour tout $t>0$,

$$f(t,t)=t^2$$

$$f(t,-t)=-t^2$$

Quand $t$ tend vers zéro, ces deux points s’approchent de l’origine. Tout voisinage de l’origine contient ainsi des points où $f$ est strictement positive et d’autres où elle est strictement négative. **L’origine est l’unique point critique. C’est un point selle, sans maximum ni minimum local.**

### Q3

#### Solution

Pour les deux fonctions, le niveau $c<0$ est vide. Le niveau $c=0$ est réduit à l’origine $O$.

Pour $c>0$, posons $r=\sqrt c$. Le niveau $c$ de $g$ est le **cercle de centre $O$ et de rayon $r$**, donné par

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

Le niveau $c$ de $h$ est donné par

$$|x|+|y|=r$$

Dans le quadrant où $x$ et $y$ sont positifs ou nuls, c’est le segment qui relie $(r,0)$ à $(0,r)$. Les symétries par rapport aux axes donnent le **contour du carré** de sommets $(\pm r,0)$ et $(0,\pm r)$.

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

Dans les deux tracés, les points marqués sont à distance $r$ de l’origine.

### Q4

#### Solution

Les couples $(1,t)$ avec $t>0$ sont admissibles. Sur cette famille,

$$\frac{g(1,t)}{|f(1,t)|}=t+\frac1t$$

Ce quotient tend vers $+\infty$ lorsque $t$ tend vers zéro par valeurs positives. **Il n’existe donc aucune constante $C>0$ vérifiant la majoration demandée.**

## Bilan

L’indépendance permet de factoriser les moments des produits. Le logarithme donne ensuite accès à la concentration d’une moyenne. Dans le plan, l’étude par quadrant permet de tracer les niveaux avec valeurs absolues. Le choix d’une famille de points suffit à tester une majoration uniforme.
