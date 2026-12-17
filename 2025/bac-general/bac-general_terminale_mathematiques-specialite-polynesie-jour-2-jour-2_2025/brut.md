# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2025, jour 2 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/089b92ac31af304949982f62d8d3361edc53ca3c#diff-72db97f0b415a6157aa57af55bd790ce909054430c30750c28b2be0404a92eb7) |

## Présentation du sujet

L’épreuve 25-MATJ2PO1 dure quatre heures et comporte quatre exercices indépendants de cinq points. La calculatrice est autorisée en mode examen ou, pour un modèle de type collège, sans mémoire.

Le premier exercice modélise la transmission d’une donnée binaire avec des probabilités conditionnelles, une suite et une simulation Python. Le deuxième étudie les variations, la convexité et les tangentes d’une fonction logarithmique. Le troisième porte sur des droites et un plan de l’espace, puis sur le volume d’un tétraèdre. Le dernier demande de statuer sur cinq affirmations en mobilisant le dénombrement, le calcul intégral, les équations différentielles et les limites de suites.

## Exercice 1 — Partie A

### Q1.a

#### Solution

L’arbre a pour racine $V_1$, événement certain. Une transmission fidèle conserve la valeur reçue avec la probabilité $0{,}9$. Une transmission contraire la change avec la probabilité $0{,}1$.

$$
V_1
\begin{cases}
  \xrightarrow{0{,}9} V_2
  \begin{cases}
    \xrightarrow{0{,}9} V_3 \\[3pt]
    \xrightarrow{0{,}1} \overline{V_3}
  \end{cases} \\[6pt]
  \xrightarrow{0{,}1} \overline{V_2}
  \begin{cases}
    \xrightarrow{0{,}1} V_3 \\[3pt]
    \xrightarrow{0{,}9} \overline{V_3}
  \end{cases}
\end{cases}
$$

### Q1.b

#### Solution

Les événements $V_2$ et $\overline{V_2}$ forment une partition. D’après l’arbre et la formule des probabilités totales,

$$P(V_3)=0{,}9\times0{,}9+0{,}1\times0{,}1$$

$$\boxed{P(V_3)=0{,}82}$$

La troisième machine reçoit donc la valeur initiale 1 avec une probabilité de **82 %**.

### Q1.c

#### Solution

La branche $V_2$ suivie de $V_3$ donne

$$P(V_2\cap V_3)=0{,}9\times0{,}9$$

Par définition de la probabilité conditionnelle,

$$P_{V_3}(V_2)=\frac{P(V_2\cap V_3)}{P(V_3)}$$

$$P_{V_3}(V_2)=\frac{81}{82}$$

$$\boxed{P_{V_3}(V_2)\approx0{,}988}$$

### Q2.a

#### Solution

On a $p_1=1$ et $p_2=0{,}9$. La relation demandée est donc vérifiée au rang 1 puisque $0{,}8\times1+0{,}1=0{,}9$.

Pour $n\ge2$, les deux valeurs sont possibles à la machine $n$. On peut, par exemple, atteindre la machine $n$ par des transmissions toutes fidèles ou par une inversion suivie de transmissions fidèles. La formule des probabilités totales donne

$$p_{n+1}=0{,}9p_n+0{,}1(1-p_n)$$

$$\boxed{p_{n+1}=0{,}8p_n+0{,}1}$$

La relation est ainsi valable pour tout $n\ge1$.

### Q2.b

#### Solution

**Initialisation.** Pour $n=1$, l’expression proposée vaut $0{,}5\times0{,}8^0+0{,}5$, soit $1$. Elle donne bien $p_1$.

**Hérédité.** Supposons que $p_n=0{,}5\times0{,}8^{n-1}+0{,}5$ pour un entier $n\ge1$. D’après Q2.a,

$$p_{n+1}=0{,}8\bigl(0{,}5\times0{,}8^{n-1}+0{,}5\bigr)+0{,}1$$

$$p_{n+1}=0{,}5\times0{,}8^n+0{,}5$$

L’égalité est donc vérifiée au rang $n+1$. Par récurrence, pour tout entier $n\ge1$,

$$\boxed{p_n=0{,}5\times0{,}8^{n-1}+0{,}5}$$

### Q2.c

#### Solution

Comme la raison $0{,}8$ est strictement comprise entre $0$ et $1$, la suite des puissances $0{,}8^{n-1}$ tend vers $0$. Par conséquent,

$$\boxed{\lim_{n\to+\infty}p_n=0{,}5}$$

Lorsque le nombre de transmissions augmente indéfiniment, les probabilités que la machine atteinte détienne la valeur 1 ou la valeur 0 tendent chacune vers $50\,\%$.

## Exercice 1 — Partie B

### Q1

#### Solution

La ligne 5 teste si le tirage uniforme dans $[0\,;1[$ est inférieur à $0{,}1$. Le test est satisfait avec la probabilité $0{,}1$ et représente une transmission contraire. Dans ce cas, la ligne 6 remplace la donnée $b$ par $1-b$, ce qui transforme 0 en 1 et 1 en 0. Dans les autres cas, la donnée est conservée.

### Q2

#### Solution

La liste `[1, 1, 1, 1, 1]` correspond à quatre transmissions fidèles. En multipliant les probabilités du chemin correspondant, on obtient

$$P\bigl(\text{quatre transmissions fidèles}\bigr)=0{,}9^4$$

La valeur exacte est $0{,}6561$, soit **$0{,}656$ au millième**.

Dans la liste `[1, 0, 1, 0, 0, 1, 1]`, les transmissions 1, 2, 3 et 5 sont contraires. Les transmissions 4 et 6 sont fidèles. La probabilité d’obtenir ce chemin précis vaut

$$0{,}1^4\times0{,}9^2=0{,}000081$$

Cette valeur exacte s’arrondit à **$0{,}000$ au millième**.

## Exercice 2

### Q1

#### Solution

Dans la fenêtre du graphique, la courbe monte de gauche à droite. Elle plonge au voisinage de l’abscisse $2$ et monte vers la droite. On conjecture que **$f$ est strictement croissante sur $]2\,;+\infty[$** et que ses limites sont

$$\lim_{x\to2^+}f(x)=-\infty$$

$$\lim_{x\to+\infty}f(x)=+\infty$$

La limite conjecturée en $2$ suggère **une asymptote verticale d’équation $x=2$**.

Pour décider si la courbe admet une asymptote à droite, on peut utiliser l’expression de $f$. Le quotient $f(x)/x$ vaut $\ln(x-2)$, qui tend vers $+\infty$.

Si la droite $y=ax+b$ était asymptote à droite, la différence $f(x)-ax-b$ tendrait vers zéro. En la divisant par $x$, on en déduirait que $f(x)/x$ tend vers $a$. **Il n’y a donc aucune asymptote en $+\infty$.**

### Q2

#### Solution

Sur $]2\,;+\infty[$, le facteur $x$ est strictement positif. L’équation $f(x)=0$ équivaut donc à $\ln(x-2)=0$. Le logarithme s’annule uniquement en 1, ce qui donne $x-2=1$.

$$\boxed{x=3}$$

### Q3

#### Solution

Lorsque $x$ tend vers $2$ par valeurs supérieures, $x-2$ tend vers $0$ par valeurs positives. On a

$$\lim_{x\to2^+}\ln(x-2)=-\infty$$

Le facteur $x$ tend vers $2$, qui est strictement positif. Par produit,

$$\boxed{\lim_{x\to2^+}f(x)=-\infty}$$

Ce résultat confirme la conjecture de limite en $2$ et l’asymptote verticale d’équation $x=2$.

### Q4

#### Solution

Sur $]2\,;+\infty[$, la dérivée de $x\mapsto\ln(x-2)$ est $x\mapsto1/(x-2)$. La formule de dérivation d’un produit donne

$$\boxed{f'(x)=\ln(x-2)+\frac{x}{x-2}}$$

### Q5.a

#### Solution

La dérivée de $\ln(x-2)$ vaut $1/(x-2)$. Par la formule de dérivation d’un quotient,

$$g'(x)=\frac{1}{x-2}+\frac{(x-2)-x}{(x-2)^2}$$

En réduisant au même dénominateur, on obtient, pour tout $x>2$,

$$\boxed{g'(x)=\frac{x-4}{(x-2)^2}}$$

### Q5.b

#### Solution

Le dénominateur est strictement positif. Le signe de $g'(x)$ est donc celui de $x-4$. La fonction $g$ décroît jusqu’à $4$, puis croît. Elle atteint son minimum en $4$.

$$\boxed{g(4)=2+\ln 2}$$

En utilisant les limites admises, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 2^+ & & 4 & & +\infty \\ \hline
g'(x) & & - & 0 & + & \\ \hline
g(x) & +\infty & \searrow & 2+\ln 2 & \nearrow & +\infty
\end{array}
$$

### Q5.c

#### Solution

Le minimum de $g$ vaut $2+\ln 2$, qui est strictement positif puisque $\ln 2>0$. Ainsi, pour tout $x>2$,

$$\boxed{g(x)>0}$$

### Q5.d

#### Solution

Comme $f'=g$ et que $g$ est strictement positive, **$f$ est strictement croissante sur $]2\,;+\infty[$**.

### Q6

#### Solution

La dérivée seconde de $f$ est $g'$. Elle est négative sur $]2\,;4[$ et positive sur $]4\,;+\infty[$.

Ainsi, **$f$ est concave sur $]2\,;4]$ et convexe sur $[4\,;+\infty[$**.

La convexité change en $4$. Puisque $f(4)=4\ln 2$, la courbe admet le **point d’inflexion $I(4\,;4\ln 2)$**.

### Q7

#### Solution

La pente de la tangente en un point d’abscisse $x$ vaut $g(x)$. On cherche donc le nombre de solutions de $g(x)=3$.

Pour comparer le minimum de $g$ à $3$, on utilise

$$\ln 2=\int_1^2\frac{1}{t}\,\mathrm dt$$

Comme $1/t<1$ sur $]1\,;2]$, cette intégrale est strictement inférieure à $1$. Le minimum $2+\ln 2$ est ainsi inférieur à $3$.

La fonction $g$ est continue et strictement décroissante de $+\infty$ jusqu’à ce minimum sur $]2\,;4]$. Elle est ensuite continue et strictement croissante jusqu’à $+\infty$ sur $[4\,;+\infty[$.

Le théorème des valeurs intermédiaires et la stricte monotonie donnent une solution dans chacun des intervalles $]2\,;4[$ et $]4\,;+\infty[$. **Il existe exactement deux abscisses où la tangente a pour pente $3$.**

## Exercice 3

### Q1

#### Solution

Les coordonnées des vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont respectivement $(-2\,;1\,;5)$ et $(-1\,;-2\,;0)$. Le premier a une troisième coordonnée non nulle, tandis que celle du second est nulle.

Comme les deux vecteurs sont non nuls, ils sont non colinéaires. **Les trois points $A$, $B$ et $C$ déterminent donc un plan.**

### Q2

#### Solution

Dans le repère orthonormé,

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=(-2)(-1)+1(-2)+5\times0$$

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$$

Les deux côtés issus de $A$ sont perpendiculaires. **Le triangle $ABC$ est rectangle en $A$.**

### Q3.a

#### Solution

Le vecteur directeur de $\Delta$ est $\vec u(2\,;-1\,;1)$. On calcule

$$\vec u\cdot\overrightarrow{AB}=2(-2)-1+5$$

$$\vec u\cdot\overrightarrow{AB}=0$$

$$\vec u\cdot\overrightarrow{AC}=2(-1)+(-1)(-2)+1\times0$$

$$\vec u\cdot\overrightarrow{AC}=0$$

Le vecteur $\vec u$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. Il est donc normal au plan et **la droite $\Delta$ est orthogonale au plan $(ABC)$**.

### Q3.b

#### Solution

Puisque $\vec u$ est normal au plan $(ABC)$, celui-ci admet une équation de la forme $2x-y+z+c=0$. Les coordonnées de $A$ vérifient cette équation, d’où

$$2\times1-3+c=0$$

On en déduit $c=1$. Une équation cartésienne de $(ABC)$ est donc

$$\boxed{2x-y+z+1=0}$$

### Q3.c

#### Solution

La droite passe par $D(-2\,;2\,;1)$ et a pour vecteur directeur $\vec u$. Une représentation paramétrique, de paramètre $t\in\mathbb R$, est

$$
\begin{cases}
x=-2+2t \\
y=2-t \\
z=1+t
\end{cases}
$$

### Q4

#### Solution

Les coordonnées de $H$ vérifient l’équation du plan puisque

$$2\left(-\frac23\right)-\frac43+\frac53+1=0$$

Dans la représentation paramétrique de $\Delta$, la valeur $t=2/3$ donne les trois coordonnées de $H$. Ce point appartient donc à la fois au plan $(ABC)$ et à la droite qui passe par $D$ et lui est orthogonale.

**$H$ est le projeté orthogonal de $D$ sur $(ABC)$.**

### Q5.a

#### Solution

La représentation paramétrique donne $\overrightarrow{DH}=\frac23\vec u$. On obtient

$$DH=\frac23\sqrt{2^2+(-1)^2+1^2}$$

$$\boxed{DH=\frac{2\sqrt6}{3}}$$

### Q5.b

#### Solution

Le triangle $ABC$ est rectangle en $A$. Les longueurs $AB$ et $AC$ valent $\sqrt{30}$ et $\sqrt{5}$. L’aire de la base est donc

$$\mathcal A_{ABC}=\frac{\sqrt{30}\,\sqrt5}{2}$$

$$\mathcal A_{ABC}=\frac{5\sqrt6}{2}$$

La hauteur relative à cette base est $DH$. Le volume vaut

$$V_{ABCD}=\frac13\times\frac{5\sqrt6}{2}\times\frac{2\sqrt6}{3}$$

$$\boxed{V_{ABCD}=\frac{10}{3}}$$

Le résultat est exprimé en unités de volume.

### Q6

#### Solution

En remplaçant $x$, $y$ et $z$ par leurs expressions pour un point de $d$, on obtient, pour tout réel $k$,

$$2(1-2k)-(-3k)+(1+k)+1=4$$

Aucun point de $d$ ne vérifie donc l’équation du plan. **La droite $d$ est strictement parallèle au plan $(ABC)$.**

## Exercice 4

### Q1

#### Solution

Pour un 3-uplet d’éléments distincts de $E$, il y a $7$ choix à la première place, $6$ à la deuxième et $5$ à la troisième. Le nombre de 3-uplets vaut

$$7\times6\times5=210$$

Le nombre de combinaisons de quatre éléments de $F$ vaut

$$\binom{10}{4}=\frac{10\times9\times8\times7}{4\times3\times2\times1}$$

$$\binom{10}{4}=210$$

**L’affirmation est fausse.** Les deux nombres sont égaux.

### Q2

#### Solution

Sur la figure de la page 6, la zone hachurée est comprise entre l’axe des abscisses et la parabole d’équation $y=x^2$, de l’origine à la droite d’équation $x=3$. La fonction carré est positive ou nulle sur $[0\,;3]$. L’aire hachurée vaut donc

$$\mathcal A_{\text{hachurée}}=\int_0^3 x^2\,\mathrm dx$$

$$\mathcal A_{\text{hachurée}}=\left[\frac{x^3}{3}\right]_0^3$$

$$\mathcal A_{\text{hachurée}}=9$$

Le carré, de côté $3$, a une aire de $3^2$, soit $9$ unités d’aire. **L’affirmation est vraie.**

### Q3

#### Solution

Sur $[1\,;2]$, on applique l’intégration par parties à $u(x)=\ln x$ et à $v'(x)=x$. On a $u'(x)=1/x$ et on choisit $v(x)=x^2/2$. On obtient

$$J=\left[\frac{x^2}{2}\ln x\right]_1^2-\int_1^2\frac{x}{2}\,\mathrm dx$$

Le terme de bord vaut $2\ln 2$. L’intégrale restante vaut $[x^2/4]_1^2$, soit $3/4$. Par conséquent,

$$\boxed{J=2\ln 2-\frac34}$$

Au millionième, $J$ s’arrondit à $0{,}636294$ et $7/11$ à $0{,}636364$. **L’affirmation est fausse.**

### Q4

#### Solution

Pour tout réel $x$,

$$f'(x)=\mathrm e^x+2\mathrm e^{2x}$$

En substituant $f(x)$ dans le second membre de l’équation, on trouve

$$2f(x)-\mathrm e^x=\mathrm e^x+2\mathrm e^{2x}$$

Les deux membres coïncident en tout réel $x$. **L’affirmation est vraie.**

### Q5

#### Solution

Fixons $x\in[0\,;1[$. Le coefficient $x-1$ est strictement négatif et $\cos(n)\le1$. Ainsi, pour tout $n$,

$$u_n\le(x-1)\mathrm e^n+1$$

Le majorant tend vers $-\infty$ puisque $\mathrm e^n$ tend vers $+\infty$ et que $x-1$ est une constante négative. Par comparaison,

$$\boxed{\lim_{n\to+\infty}u_n=-\infty}$$

**L’affirmation est vraie.**

## Bilan

Les calculs de probabilités reposent sur les produits le long des branches et la somme des chemins qui mènent au même événement. Le signe de $f''$ sert à étudier à la fois la convexité de $f$ et les variations de la pente de ses tangentes. En géométrie, le même vecteur normal permet de trouver une équation du plan et de repérer le pied de la hauteur du tétraèdre. Les cinq affirmations de l’exercice 4 sont, dans l’ordre, **fausse, vraie, fausse, vraie, vraie**.
