# ENS Rennes D1 — Mathématiques appliquées 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’option « Mathématiques appliquées et statistiques » du concours Droit, économie et gestion de l’ENS de Cachan dure quatre heures. Aucun document n’est autorisé. Une calculatrice de poche autonome et non imprimante est autorisée.

Les trois exercices portent sur les probabilités, les statistiques, puis l’algèbre et l’analyse. Les numéros reprennent ceux de chaque partie. Dans les parties 2 et 3 de l’exercice 1, la question unique reçoit le repère Q1.

## Exercice 1 — Probabilités · Partie 1

### Q1

#### Solution

Chaque réponse est choisie uniformément parmi les trois proposées. En modélisant les cinq choix par des tirages indépendants, le nombre $X$ de réponses exactes compte les succès de cinq épreuves de Bernoulli de paramètre $1/3$.

$$
\boxed{X\sim\mathcal B(5,1/3)}
$$

Pour tout entier $k$ de $0$ à $5$, les $\binom{5}{k}$ placements des $k$ succès donnent

$$
\mathbb P(X=k)=\binom{5}{k}\left(\frac13\right)^k\left(\frac23\right)^{5-k}
$$

### Q2

#### Solution

Les cas de trois, quatre et cinq réponses exactes sont disjoints. On applique la loi précédente aux trois valeurs correspondantes.

$$
\mathbb P(X\ge 3)=\frac{40+10+1}{243}
$$

$$
\boxed{\mathbb P(X\ge 3)=\frac{17}{81}}
$$

### Q3

#### Solution

L’espérance de la loi binomiale donne le nombre moyen de réponses exactes.

$$
\boxed{\mathbb E(X)=\frac53}
$$

### Q4

#### Solution

La variance vaut $5\times(1/3)\times(2/3)$, soit $10/9$. En prenant sa racine carrée, on obtient

$$
\boxed{\sigma(X)=\frac{\sqrt{10}}{3}}
$$

## Exercice 1 — Probabilités · Partie 2

### Q1

#### Solution

Soient $V$ l’événement « être vacciné » et $M$ l’événement « tomber malade ». La proportion de malades parmi les vaccinés donne

$$
\mathbb P(V\cap M)=\frac14\cdot\frac1{12}
$$

Parmi les malades, il y a quatre fois plus de non-vaccinés que de vaccinés. On en déduit

$$
\mathbb P(\overline V\cap M)=\frac1{12}
$$

On rapporte cette proportion à celle des non-vaccinés, qui vaut $3/4$.

$$
\boxed{\mathbb P(M\mid\overline V)=\frac19}
$$

## Exercice 1 — Probabilités · Partie 3

### Q1

#### Solution

Supposons les sexes des deux enfants indépendants et la rencontre avec un seul enfant aussi probable dans chaque configuration familiale. Avant d’identifier l’enfant présent, les configurations ordonnées $\mathrm{FF},\mathrm{FG},\mathrm{GF},\mathrm{GG}$ ont donc chacune la probabilité $1/4$.

Si chacun des deux enfants a la même chance d’accompagner le couple dans chaque configuration, l’événement $A$ est certain dans le premier cas, de probabilité $1/2$ dans chacun des deux cas mixtes et impossible dans le dernier. Ainsi,

$$
\mathbb P(A)=\frac14+\frac18+\frac18
$$

Se tromper après avoir vu une fille revient à être dans la configuration $FF$, qui entraîne $A$. On divise la probabilité de cette configuration par celle de $A$.

$$
\boxed{\mathbb P(\mathrm{FF}\mid A)=\frac12}
$$

Si l’information reçue est seulement « le couple a au moins une fille », les configurations $FF$, $FG$ et $GF$ restent équiprobables après conditionnement et la probabilité vaut $1/3$. La valeur pour la rencontre dépend du protocole d’observation, que l’énoncé laisse implicite.

## Exercice 2 — Statistiques · Partie 1

### Q1

#### Solution

Lorsque $x$ tend vers $+\infty$, l’exposant $-0{,}225x$ tend vers $-\infty$. D’où

$$
\boxed{\lim_{x\to+\infty} f(x)=0}
$$

**La droite d’équation $y=0$ est une asymptote horizontale en $+\infty$.**

### Q2

#### Solution

$$
f'(x)=-2{,}925\,e^{-0{,}225x}
$$

L’exponentielle est strictement positive. Ainsi, **$f$ décroît strictement de $13$ vers $0$** sur $[0,+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---:|:---:|---:|
| Signe de $f'(x)$ | | $-$ | |
| $f(x)$ | $13$ | $\searrow$ | $0$ (limite) |

### Q3

#### Solution

Sur papier, prendre **2 cm pour une unité sur chacun des axes**. Placer les points du tableau, puis tracer une courbe lisse et décroissante qui s’aplatit au-dessus de l’axe des abscisses. En effet, la dérivée seconde vaut $(0{,}225)^2f(x)$ et est positive.

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $12$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $f(x)$ arrondi | $13{,}000$ | $10{,}381$ | $8{,}289$ | $6{,}619$ | $5{,}285$ | $4{,}220$ | $3{,}370$ | $2{,}691$ | $2{,}149$ | $1{,}716$ | $1{,}370$ | $0{,}874$ |

Le schéma représente la courbe $\mathcal C$ par des étoiles et l’horizontale $y=2$ par des tirets.

```text
 y
13 *
   **
12 |**
   | **
11 |  *
   |  **
10 |   **
   |    **
 9 |     **
   |      **
 8 |       **
   |        **
 7 |         ***
   |           **
 6 |            **
   |              **
 5 |               ***
   |                 ***
 4 |                   ***
   |                     ****
 3 |                        ****
   |                           ****
 2 | - - - - - - - - - - - - - - -****** - - - - - -
   |                                   *******
 1 |                                         *******
   |
 0 +---+---+---+---+---+---+---+---+---+---+---+---+-> x
   0       2       4       6       8       10      12
```

### Q4

#### Solution

La droite d’équation $y=2$ coupe $\mathcal C$ une seule fois, entre les abscisses $8$ et $9$, vers $8{,}3$. Notons $x_\star$ l’abscisse de l’intersection. La courbe est strictement en dessous de la droite à droite de ce point.

Le calcul à partir de $13e^{-0{,}225x_\star}=2$ confirme la lecture.

$$
x_\star=\frac{\ln(13/2)}{0{,}225}
$$

$$
x_\star\approx 8{,}319
$$

**L’ensemble des solutions est $]x_\star,+\infty[$.**

## Exercice 2 — Statistiques · Partie 2

### Q1

#### Solution

Dans le même repère, on place les six points sans les relier.

| $x_i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|
| $y_i$ | $10{,}400$ | $8{,}400$ | $5{,}820$ | $6{,}650$ | $3{,}870$ | $3{,}360$ |

Le schéma superpose le nuage, indiqué par des ronds, et la courbe $\mathcal C$, indiquée par des étoiles. Une arobase signale qu’un point et la courbe occupent la même case du schéma.

```text
 y
13 *
   **
12 |**
   | **
11 |  *
   |  *@
10 |   **
   |    **
 9 |     **
   |      *@
 8 |       **
   |        **
 7 |         ***
   |           **  o
 6 |           o**
   |              **
 5 |               ***
   |                 ***
 4 |                   @**
   |                     **@*
 3 |                        ****
   |                           ****
 2 |                              ******
   |                                   *******
 1 |                                         *******
   |
 0 +---+---+---+---+---+---+---+---+---+---+---+---+-> x
   0       2       4       6       8       10      12
```

### Q2

#### Solution

**a. Série transformée.** On applique le logarithme népérien à chaque taux positif.

| $x_i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|
| $Y_i=\ln y_i$ | $2{,}342$ | $2{,}128$ | $1{,}761$ | $1{,}895$ | $1{,}353$ | $1{,}212$ |

**b. Moyennes, variances et covariance.** On donne le même poids $1/6$ aux six observations. On conserve les valeurs des logarithmes sans arrondi intermédiaire.

$$
\overline x=\frac16\sum_{i=1}^6 x_i
$$

$$
\overline Y=\frac16\sum_{i=1}^6 Y_i
$$

$$
V_x=\frac16\sum_{i=1}^6(x_i-\overline x)^2
$$

$$
V_Y=\frac16\sum_{i=1}^6(Y_i-\overline Y)^2
$$

$$
C_{xY}=\frac16\sum_{i=1}^6(x_i-\overline x)(Y_i-\overline Y)
$$

| Moyenne de $x$ | Moyenne de $Y$ | Variance de $x$ | Variance de $Y$ | Covariance |
|---:|---:|---:|---:|---:|
| **3,500** | **1,782** | **2,917** | **0,159** | **−0,653** |

**c. Corrélation.** Les deux variances sont strictement positives. Le coefficient de corrélation vaut

$$
r=\frac{C_{xY}}{\sqrt{V_xV_Y}}
$$

$$
\boxed{r\approx -0{,}959}
$$

**d. Régression de $Y$ en $x$.** Pour la droite $\widehat Y=ax+b$, la pente est le quotient de la covariance par la variance de $x$ et la droite passe par $(\overline x,\overline Y)$.

$$
a=\frac{C_{xY}}{V_x}
$$

$$
b=\overline Y-a\overline x
$$

$$
\boxed{\widehat Y\approx -0{,}224x+2{,}566}
$$

La valeur de $r$ est proche de $-1$. **L’ajustement affine de la série logarithmique est bon et la liaison est décroissante.**

**d. Retour à l’échelle des taux.** En prenant l’exponentielle de $ax+b$, on obtient

$$
\widehat y=e^b e^{ax}
$$

$$
\boxed{\widehat y\approx 13{,}013\,e^{-0{,}224x}}
$$

### Q3

#### Solution

La condition $\widehat y<2$ équivaut à $ax+b<\ln 2$. En divisant par $a<0$, elle équivaut à

$$
x>\frac{\ln 2-b}{a}
$$

$$
\frac{\ln 2-b}{a}\approx 8{,}360
$$

Le premier rang entier admissible est $9$. Le rang $x$ correspond à l’année $2002+x$. Selon le modèle, le taux est donc **inférieur à $2$ à partir de 2011**.

## Exercice 3 — Algèbre et analyse · Partie 1

### Q1

#### Solution

La fonction $f$ est définie pour $x\ne -2$. En factorisant $x^2-4$, on obtient sur ce domaine

$$
f(x)=\frac{x-2}{2}
$$

Résoudre $f(x)=x$ impose $x=-2$, qui est exclu. **La fonction $f$ n’a aucun point fixe.**

Pour $g$, le domaine est $[-1/2,+\infty[$. On y a $x+1>0$. L’équation $\sqrt{2x+1}=x+1$ équivaut donc, en élevant au carré, à $x^2=0$. **Le seul point fixe de $g$ est $0$.**

### Q2

#### Solution

**a. Prolongement.** Pour $x\ne 0$, on regroupe les termes de $h$ et on multiplie le numérateur et le dénominateur par $\sqrt{1+x^2}+1$. Il vient

$$
h(x)=\frac{x}{1+\sqrt{1+x^2}}
$$

Le quotient tend vers $0$ en $0$. Le prolongement continu est donc donné sur $\mathbb R$ par

$$
\boxed{k(x)=\frac{x}{1+\sqrt{1+x^2}}}
$$

**b. Dérivée.** Posons $s(x)=\sqrt{1+x^2}$. Les fonctions du quotient sont dérivables sur $\mathbb R$ et le dénominateur est strictement positif partout. La règle du quotient donne

$$
k'(x)=\frac{1+s(x)-x^2/s(x)}{(1+s(x))^2}
$$

Comme $s(x)^2-x^2=1$, on obtient

$$
\boxed{k'(x)=\frac{1}{\sqrt{1+x^2}\bigl(1+\sqrt{1+x^2}\bigr)}}
$$

En particulier, $k'(0)=1/2$.

**c. Régularité.** La formule de $k'$ est un quotient de fonctions continues dont le dénominateur est strictement positif. **La fonction $k$ est de classe $\mathcal C^1$ sur $\mathbb R$.**

### Q3

#### Solution

Pour $w(x)=x^3+x^4$, on trouve

$$
w'(x)=x^2(3+4x)
$$

$$
w''(x)=6x+12x^2
$$

Les points critiques sont $-3/4$ et $0$. La dérivée seconde y vaut respectivement $9/4$ et $0$.

Au voisinage de $-3/4$, le signe de $w'$ passe de négatif à positif. Le signe reste positif de part et d’autre de $0$ au voisinage de ce point. **Le seul extremum local est le minimum strict en $-3/4$, de valeur $-27/256$.**

## Exercice 3 — Algèbre et analyse · Partie 2

### Q1

#### Solution

**a. Identité d’Euler.** Supposons $f$ différentiable au point $(x,y)$ et homogène de degré $\alpha$. On dérive en $\lambda=1$ la fonction $\lambda\mapsto f(\lambda x,\lambda y)$. Par la règle de la chaîne, sa dérivée en $1$ vaut $x f_x(x,y)+y f_y(x,y)$. Par homogénéité, la fonction est $\lambda\mapsto\lambda^\alpha f(x,y)$, dont la dérivée en $1$ vaut $\alpha f(x,y)$. D’où

$$
\boxed{x f_x(x,y)+y f_y(x,y)=\alpha f(x,y)}
$$

**b. Application.** Le domaine réel est $xy\ge 0$. Pour $\lambda>0$, chacun des termes de $f(\lambda x,\lambda y)$ acquiert un facteur $\lambda^3$. Ainsi,

$$
f(\lambda x,\lambda y)=\lambda^3\bigl(x^2y+(xy)^{3/2}\bigr)
$$

**La fonction est homogène de degré $3$.** Sur $xy>0$, on calcule

$$
f_x(x,y)=2xy+\frac32 y\sqrt{xy}
$$

$$
f_y(x,y)=x^2+\frac32 x\sqrt{xy}
$$

En substituant, les termes en $x^2y$ se regroupent avec le coefficient $3$ et ceux en $(xy)^{3/2}$ aussi. Par conséquent,

$$
\boxed{x f_x(x,y)+y f_y(x,y)=3f(x,y)}
$$

Sur les axes, la même identité s’obtient avec le prolongement $\mathcal C^1$ défini par $x^2y+|xy|^{3/2}$. La dérivée de $u\mapsto |u|^{3/2}$ vaut $0$ en $0$, ce qui prolonge les formules des dérivées au bord.

### Q2

#### Solution

La fonction $y(x,z)=xz/(x+z)$ est de classe $\mathcal C^2$ sur le domaine ouvert $x+z\ne 0$. En dérivant le quotient par rapport à chaque variable, on obtient

$$
\frac{\partial y}{\partial x}=\frac{z^2}{(x+z)^2}
$$

$$
\frac{\partial y}{\partial z}=\frac{x^2}{(x+z)^2}
$$

Une seconde dérivation donne

$$
\frac{\partial^2 y}{\partial x^2}=-\frac{2z^2}{(x+z)^3}
$$

$$
\frac{\partial^2 y}{\partial z^2}=-\frac{2x^2}{(x+z)^3}
$$

$$
\frac{\partial^2 y}{\partial x\,\partial z}=\frac{2xz}{(x+z)^3}
$$

Les deux dérivées mixtes sont égales. La différentielle totale d’ordre deux s’écrit

$$
\mathrm d^2y=\frac{-2z^2(\mathrm dx)^2+4xz\,\mathrm dx\,\mathrm dz-2x^2(\mathrm dz)^2}{(x+z)^3}
$$

$$
\boxed{\mathrm d^2y=-\frac{2(z\,\mathrm dx-x\,\mathrm dz)^2}{(x+z)^3}}
$$

### Q3

#### Solution

**a. Dérivées en coordonnées polaires.** Dans les formules suivantes, $f_x$ et $f_y$ sont évaluées au point $(r\cos\theta,r\sin\theta)$. La règle de la chaîne donne

$$
\boxed{\frac{\partial z}{\partial r}=f_x\cos\theta+f_y\sin\theta}
$$

$$
\boxed{\frac{\partial z}{\partial\theta}=r(-f_x\sin\theta+f_y\cos\theta)}
$$

**b. Identité.** Pour $r\ne 0$, on élève au carré la première expression et la seconde divisée par $r$. En additionnant, les termes croisés s’annulent et $\cos^2\theta+\sin^2\theta=1$. On obtient

$$
\boxed{f_x^2+f_y^2=\left(\frac{\partial z}{\partial r}\right)^2+\frac1{r^2}\left(\frac{\partial z}{\partial\theta}\right)^2}
$$

### Q4

#### Solution

Tout extremum local est un point critique puisque $f$ est différentiable sur $\mathbb R^2$. L’annulation des dérivées partielles impose $y=x^3$ et $x=y^3$. On obtient $x^9=x$, donc $x$ vaut $-1$, $0$ ou $1$. Les points critiques sont $(-1,-1)$, $(0,0)$ et $(1,1)$.

L’identité suivante se vérifie par développement.

$$
f(x,y)+1=(x^2-y^2)^2+2(xy-1)^2
$$

L’expression de droite s’annule exactement lorsque $x^2=y^2$ et $xy=1$. **Le minimum global vaut $-1$ et est atteint exactement en $(1,1)$ et $(-1,-1)$.**

Au voisinage de l’origine, $f(t,0)-f(0,0)$ vaut $t^4$ et est positif pour $t\ne 0$. Sur la diagonale, $f(t,t)-f(0,0)$ vaut $2t^4-4t^2$ et est négatif pour $0<|t|<1$. L’origine est donc un point selle. **La fonction n’a aucun maximum local.** En outre, $f(t,0)$ tend vers $+\infty$ quand $t$ tend vers $+\infty$.

## Exercice 3 — Algèbre et analyse · Partie 3

### Q1

#### Solution

**a. Décomposition.** Pour $t\notin\{-1,0\}$, le membre de gauche mis au même dénominateur donne

$$
\frac{1}{(1+t)^2}+\frac{2}{1+t}-\frac1t=\frac{t+2t(1+t)-(1+t)^2}{t(1+t)^2}
$$

Le numérateur se réduit à $t^2+t-1$. On retrouve l’intégrande demandé.

**b. Intégration.** Sur $[1,2]$, les arguments des logarithmes sont positifs. On intègre la décomposition terme à terme.

$$
I_1=\left[-\frac1{1+t}+2\ln(1+t)-\ln t\right]_1^2
$$

$$
\boxed{I_1=\frac16+\ln\left(\frac98\right)}
$$

### Q2

#### Solution

On pose $u=e^z$, d’où $\mathrm du=e^z\,\mathrm dz$. Les bornes $-\ln 3$ et $-\ln 2$ deviennent $1/3$ et $1/2$. Ainsi,

$$
I_2=\int_{1/3}^{1/2}\frac{\mathrm du}{1-u^2}
$$

Sur cet intervalle,

$$
\frac1{1-u^2}=\frac12\left(\frac1{1-u}+\frac1{1+u}\right)
$$

$$
I_2=\frac12\left[\ln\left(\frac{1+u}{1-u}\right)\right]_{1/3}^{1/2}
$$

$$
\boxed{I_2=\frac12\ln\left(\frac32\right)}
$$

### Q3

#### Solution

On intègre par parties en dérivant $\ln t$ et en prenant $t$ pour primitive de la fonction constante $1$. On obtient

$$
I_3=\left[t\ln t-t\right]_{e^2}^{e^3}
$$

La primitive vaut $2e^3$ en $e^3$ et $e^2$ en $e^2$. On en déduit

$$
\boxed{I_3=e^2(2e-1)}
$$

## Exercice 3 — Algèbre et analyse · Partie 4

### Q1

#### Solution

Les formats de $A$, $B$ et $C$ sont respectivement $3\times 3$, $3\times 2$ et $2\times 2$. Un produit est défini si le nombre de colonnes du facteur de gauche égale le nombre de lignes de celui de droite. Les seuls produits possibles sont donc $A^2$, $AB$, $BC$ et $C^2$.

On calcule chaque coefficient par produit de la ligne du premier facteur et de la colonne du second. Par exemple, le coefficient de la deuxième ligne et de la première colonne de $AB$ vaut $-2\cdot3+4\cdot0+1\cdot(-1)$, soit $-7$.

$$
\boxed{A^2=\begin{pmatrix}3&6&0\\-9&19&-1\\-6&9&6\end{pmatrix}}
$$

$$
\boxed{AB=\begin{pmatrix}1&5\\-7&0\\4&-1\end{pmatrix}}
$$

$$
\boxed{BC=\begin{pmatrix}-3&9\\0&0\\1&4\end{pmatrix}}
$$

$$
\boxed{C^2=\begin{pmatrix}1&4\\0&9\end{pmatrix}}
$$

### Q2

#### Solution

Notons $M$ la matrice à inverser. Prenons un second membre arbitraire $(a,b,c)$ et notons $(u,v,w)$ les coordonnées de l’inconnue du système de matrice $M$. Les première et troisième équations, $4u+2v=a$ et $2u+4v=c$, déterminent $u$ et $v$.

$$
u=\frac{2a-c}{6}
$$

$$
v=\frac{-a+2c}{6}
$$

La deuxième équation, $3u+5v+w=b$, donne alors

$$
w=b-\frac{a+7c}{6}
$$

Ces expressions donnent une unique solution pour tout second membre, donc $M$ est inversible. Les coefficients de $a$, $b$ et $c$ dans les trois expressions donnent

$$
\boxed{M^{-1}=\frac16\begin{pmatrix}2&0&-1\\-1&0&2\\-1&6&-7\end{pmatrix}}
$$

## Bilan

Le conditionnement fixe la population sur laquelle calculer chaque risque. Le passage au logarithme ramène l’ajustement exponentiel à une régression affine. En analyse et en algèbre, la détermination des domaines, des points critiques et des dimensions précède respectivement les simplifications, la classification des extrema et les produits matriciels.
