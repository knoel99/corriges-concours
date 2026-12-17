# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2025, jour 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/089b92ac31af304949982f62d8d3361edc53ca3c#diff-77d82da831fc289c405017850b96d5364fae20180027db55d4355cf5f109e164) |

## Présentation du sujet

L’épreuve 25-MATJ2PO1 dure quatre heures. Elle comporte quatre exercices indépendants qui valent chacun cinq points. La calculatrice est autorisée en mode examen ou, pour un modèle de type collège, sans mémoire.

- **Exercice 1.** Un arbre décrit la transmission d’un bit pendant deux étapes. La formule des probabilités totales permet ensuite de passer d’une machine à la suivante. L’exercice se termine par la lecture d’une simulation Python.
- **Exercice 2.** Le graphique de $f(x)=x\ln(x-2)$ suggère ses variations et ses limites. L’essentiel de l’analyse consiste ensuite à étudier la dérivée $g$ pour conclure sur la croissance, la convexité et le nombre d’abscisses où la tangente a une pente donnée.
- **Exercice 3.** Dans l’espace, deux produits scalaires permettent de vérifier qu’un vecteur est normal au plan. Le projeté orthogonal permet de calculer la hauteur et le volume d’un tétraèdre.
- **Exercice 4.** Les cinq affirmations testent des méthodes indépendantes de dénombrement, d’intégration, de vérification d’une équation différentielle et de calcul de limite.

Un budget d’environ 55 minutes par exercice laisse 20 minutes de relecture. L’arbre de l’exercice 1, la résolution de $f(x)=0$ et l’équation différentielle sont des points d’entrée courts. Le tableau de variations de $g$ et la construction du projeté $H$ servent à plusieurs questions.

## Exercice 1 — Partie A

**Rappel de cours.** Dans un arbre, supposons que le chemin jusqu’à un nœud représente un événement $A$ de probabilité non nulle. La branche qui part de ce nœud vers $B$ porte la probabilité conditionnelle $P_A(B)$. Pour obtenir la probabilité d’un chemin, on multiplie les probabilités de ses branches. Pour obtenir la probabilité d’un événement que réalisent plusieurs chemins incompatibles, on additionne les probabilités de ces chemins.

### Q1.a

> [!INDICATION]
> Comparez, pour chaque branche, la valeur détenue au départ avec la valeur à l’arrivée. Vérifiez que les deux probabilités qui partent du même nœud ont pour somme 1.

#### Solution

La racine est $V_1$ puisque la première machine détient toujours 1. Une branche de poids $0{,}9$ correspond à une transmission fidèle et une branche de poids $0{,}1$ à une transmission contraire.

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

> [!INDICATION]
> Repérez tous les chemins dont l’extrémité est $V_3$.

> [!INDICATION]
> Calculez la probabilité de chaque chemin avec un produit, puis utilisez la formule des probabilités totales.

#### Solution

La formule des probabilités totales appliquée à $V_2$ et $\overline{V_2}$ donne

$$P(V_3)=P(V_2)P_{V_2}(V_3)+P(\overline{V_2})P_{\overline{V_2}}(V_3)$$

$$P(V_3)=0{,}9\times0{,}9+0{,}1\times0{,}1$$

$$\boxed{P(V_3)=0{,}82}$$

La troisième machine reçoit la valeur initiale 1 avec une probabilité de **82 %**.

> [!METHODE]
> Deux inversions successives rétablissent la valeur initiale. Sur une chaîne plus longue, pour calculer la probabilité de retrouver le bit de départ, additionnez les probabilités des chemins ayant un nombre pair d’inversions.

### Q1.c

> [!INDICATION]
> Identifiez l’événement introduit par « sachant que ». Il doit figurer au dénominateur de la probabilité conditionnelle. Pour le numérateur, repérez le chemin qui réalise les deux événements à la fois.

#### Solution

L’événement $V_2\cap V_3$ correspond à deux transmissions fidèles.

$$P(V_2\cap V_3)=0{,}9\times0{,}9$$

On rapporte cette probabilité à celle de $V_3$.

$$P_{V_3}(V_2)=\frac{P(V_2\cap V_3)}{P(V_3)}$$

$$P_{V_3}(V_2)=\frac{0{,}81}{0{,}82}$$

$$P_{V_3}(V_2)=\frac{81}{82}$$

$$\boxed{P_{V_3}(V_2)\approx0{,}988}$$

### Q2.a

> [!INDICATION]
> Reprenez la partition de Q1.b à l’étape $n$. Pour chaque valeur possible à la machine $n$, déterminez le type de transmission qui produit 1 à l’étape suivante.

> [!INDICATION]
> Au rang 1, une seule valeur de départ est possible. Vérifiez la relation directement à ce rang.

#### Solution

La première transmission est fidèle avec la probabilité $0{,}9$, donc $p_2=0{,}9$. Comme $p_1=1$,

$$0{,}8p_1+0{,}1=0{,}9$$

La relation est vérifiée au rang 1.

Pour $n\ge2$, les événements $V_n$ et $\overline{V_n}$ ont tous deux une probabilité positive. En effet, la machine $n$ peut détenir 1 après des transmissions toutes fidèles ou 0 après une première inversion suivie de transmissions fidèles. On applique les probabilités totales à ces deux événements.

$$P(V_{n+1})=P(V_n)P_{V_n}(V_{n+1})+P(\overline{V_n})P_{\overline{V_n}}(V_{n+1})$$

Les deux probabilités conditionnelles valent respectivement $0{,}9$ et $0{,}1$.

$$p_{n+1}=0{,}9p_n+0{,}1(1-p_n)$$

$$\boxed{p_{n+1}=0{,}8p_n+0{,}1}$$

### Q2.b

> [!INDICATION]
> Vérifiez d’abord la formule pour le premier indice de la suite. Pour l’hérédité, partez de la relation de Q2.a et insérez l’expression de $p_n$ supposée au rang $n$.

> [!INDICATION]
> Regroupez les termes constants et vérifiez que le passage à l’indice $n+1$ augmente l’exposant de 1.

#### Solution

**Initialisation.** Pour $n=1$, l’exposant vaut 0. L’expression proposée se réduit à $0{,}5+0{,}5$, qui vaut bien $p_1$.

**Hérédité.** Soit $n\ge1$. Supposons que la formule soit vraie au rang $n$. En l’injectant dans la relation de récurrence, on trouve

$$p_{n+1}=0{,}8\bigl(0{,}5\times0{,}8^{n-1}+0{,}5\bigr)+0{,}1$$

$$p_{n+1}=0{,}5\times0{,}8^n+0{,}4+0{,}1$$

$$p_{n+1}=0{,}5\times0{,}8^n+0{,}5$$

C’est l’expression demandée au rang $n+1$ puisque $(n+1)-1=n$.

L’initialisation et l’hérédité établissent, pour tout entier $n\ge1$,

$$\boxed{p_n=0{,}5\times0{,}8^{n-1}+0{,}5}$$

> [!METHODE]
> Pour une relation de la forme $p_{n+1}=a p_n+b$ avec $a\ne1$, résolvez $L=aL+b$. En soustrayant $L$ des deux côtés de la récurrence, on obtient une relation géométrique pour l’écart à $L$.

### Q2.c

> [!INDICATION]
> Isolez le terme qui dépend de $n$. Utilisez la limite d’une suite géométrique de raison strictement comprise entre 0 et 1.

#### Solution

Comme $0{,}8$ est strictement compris entre 0 et 1,

$$\lim_{n\to+\infty}0{,}8^{n-1}=0$$

La formule obtenue par récurrence donne donc

$$\boxed{\lim_{n\to+\infty}p_n=0{,}5}$$

La probabilité de recevoir 0, qui vaut $1-p_n$, tend elle aussi vers $0{,}5$. Au bout d’une longue chaîne, les deux valeurs sont donc presque équiprobables. Chaque machine transmet la valeur qu’elle détient avec une probabilité de fidélité de $90\,\%$.

## Exercice 1 — Partie B

Pour lire la simulation, la variable `donnee` représente le bit détenu à l’instant courant. La liste conserve le bit de départ puis une valeur par passage entre deux machines.

### Q1

> [!INDICATION]
> Reliez la longueur de l’intervalle de tirage qui valide le test à sa probabilité. Calculez ensuite la valeur de `1 - donnee` dans les deux cas possibles.

#### Solution

La ligne 5 compare le tirage uniforme de `rand()` à $0{,}1$. Le test réussit lorsque le tirage appartient à $[0\,;0{,}1[$, de longueur $0{,}1$. Il déclenche ainsi une transmission contraire avec une probabilité de $10\,\%$.

La ligne 6, exécutée lorsque ce test est vrai, remplace 0 par 1 et 1 par 0. Lorsque le test est faux, la donnée garde sa valeur, ce qui représente une transmission fidèle. La ligne 7 enregistre la valeur obtenue après chaque transmission.

### Q2

> [!INDICATION]
> Lisez les listes par paires de valeurs consécutives. Une répétition correspond à un type de transmission et un changement à l’autre.

> [!INDICATION]
> Les listes imposent l’ordre de tous les passages. Calculez la probabilité de chaque chemin en multipliant les probabilités de ses étapes.

#### Solution

La première liste, `[1, 1, 1, 1, 1]`, impose quatre transmissions fidèles.

$$0{,}9^4=0{,}6561$$

On obtient **$0{,}656$ au millième**.

La deuxième liste, `[1, 0, 1, 0, 0, 1, 1]`, impose la succession suivante.

$$
\begin{array}{c|c|l}
\text{Transmission} & \text{Valeurs successives} & \text{Type} \\ \hline
1 & 1\to0 & \text{Contraire} \\
2 & 0\to1 & \text{Contraire} \\
3 & 1\to0 & \text{Contraire} \\
4 & 0\to0 & \text{Fidèle} \\
5 & 0\to1 & \text{Contraire} \\
6 & 1\to1 & \text{Fidèle}
\end{array}
$$

Les quatre inversions apportent chacune un facteur $0{,}1$ et les deux passages fidèles un facteur $0{,}9$.

$$0{,}1^4\times0{,}9^2=0{,}000081$$

La probabilité exacte est positive et s’arrondit à **$0{,}000$ au millième**.

> [!PIEGE]
> La liste donne un ordre précis de transmissions. Un coefficient binomial servirait à compter toutes les positions possibles des inversions si seul leur nombre était fixé.

## Exercice 2

**Rappel de cours.** Le signe de $f'$ renseigne sur les variations de $f$. Le signe de $f''$ renseigne sur sa convexité. La tangente à la courbe au point d’abscisse $x$ a pour coefficient directeur $f'(x)$.

### Q1

> [!INDICATION]
> Suivez la courbe de gauche à droite. Regardez près de quelle abscisse elle descend fortement et dans quelle direction elle sort de la fenêtre à droite.

> [!INDICATION]
> Pour étudier une éventuelle asymptote d’équation $y=ax+b$ en $+\infty$, examinez ce que cette équation imposerait à la limite de $f(x)/x$.

#### Solution

La courbe monte sur toute la fenêtre représentée. Près de $2$ par la droite, elle plonge en se rapprochant de la verticale d’abscisse $2$. Elle s’élève à l’autre extrémité de la fenêtre. On conjecture donc que **$f$ est strictement croissante sur $]2\,;+\infty[$**, que ses limites sont

$$\lim_{x\to2^+}f(x)=-\infty$$

$$\lim_{x\to+\infty}f(x)=+\infty$$

et que **la droite $x=2$ est une asymptote verticale**.

À droite, le tracé paraît presque rectiligne sur une partie de la fenêtre. La formule de $f$ permet de trancher puisque

$$\frac{f(x)}{x}=\ln(x-2)$$

Puisque $x$ et ce quotient tendent vers $+\infty$, leur produit $f(x)$ tend vers $+\infty$.

Si la droite $y=ax+b$ était asymptote en $+\infty$, la différence $f(x)-ax-b$ tendrait vers zéro. En la divisant par $x$, on en déduirait que $f(x)/x$ tend vers $a$.

La divergence de ce quotient vers $+\infty$ exclut donc **toute asymptote horizontale ou oblique en $+\infty$**.

### Q2

> [!INDICATION]
> Sur l’intervalle donné, repérez quel facteur de $x\ln(x-2)$ peut s’annuler. Rappelez-vous à quelle valeur de son argument le logarithme s’annule.

#### Solution

Tout réel $x$ de l’intervalle est strictement positif. On peut donc diviser $f(x)=0$ par $x$ et obtenir

$$\ln(x-2)=0$$

Comme $\ln 1=0$ et que le logarithme est strictement croissant,

$$x-2=1$$

La seule solution, qui appartient au domaine, est

$$\boxed{x=3}$$

### Q3

> [!INDICATION]
> Déterminez de quel côté $x-2$ tend vers 0. Identifiez ensuite séparément les limites des deux facteurs de $f(x)$.

#### Solution

Lorsque $x$ s’approche de $2$ par valeurs supérieures, $x-2$ s’approche de $0$ par valeurs positives. D’après la limite usuelle du logarithme,

$$\lim_{x\to2^+}\ln(x-2)=-\infty$$

Le facteur $x$ tend vers $2$, un nombre strictement positif, donc le produit diverge vers $-\infty$.

$$\boxed{\lim_{x\to2^+}f(x)=-\infty}$$

Cette limite confirme le comportement conjecturé au bord gauche du domaine et donne l’asymptote verticale d’équation $x=2$.

### Q4

> [!INDICATION]
> Appliquez la formule $(uv)'=u'v+uv'$. Pour dériver le logarithme, repérez la fonction à l’intérieur de $\ln$.

#### Solution

La règle de dérivation de $\ln(u)$ donne $u'/u$ avec $u(x)=x-2$.

$$\bigl(\ln(x-2)\bigr)'=\frac{1}{x-2}$$

En utilisant la règle du produit, on obtient

$$\boxed{f'(x)=\ln(x-2)+\frac{x}{x-2}}$$

### Q5.a

> [!INDICATION]
> Dérivez les deux termes de $g$ séparément. Pour le quotient, écrivez le numérateur de la dérivée avant de simplifier.

#### Solution

Sur $]2\,;+\infty[$, le logarithme de $x-2$ a pour dérivée $1/(x-2)$. La règle du quotient donne

$$\left(\frac{x}{x-2}\right)'=\frac{(x-2)\times1-x\times1}{(x-2)^2}$$

On additionne les deux dérivées et on réduit au dénominateur $(x-2)^2$.

$$g'(x)=\frac{x-2-2}{(x-2)^2}$$

$$\boxed{g'(x)=\frac{x-4}{(x-2)^2}}$$

### Q5.b

> [!INDICATION]
> Sur le domaine, quel facteur décide du signe de $g'$ ? Placez son zéro dans le tableau puis calculez l’image de cette abscisse par $g$.

#### Solution

Le dénominateur $(x-2)^2$ est strictement positif. Le numérateur $x-4$ est négatif avant $4$, nul en $4$ et positif après $4$.

La fonction $g$ est donc strictement décroissante sur $]2\,;4]$ puis strictement croissante sur $[4\,;+\infty[$. Son minimum global est atteint en $4$.

$$g(4)=\ln(4-2)+\frac{4}{4-2}$$

$$\boxed{g(4)=2+\ln 2}$$

Les limites données par l’énoncé complètent le tableau.

$$
\begin{array}{c|ccccc}
x & 2^+ & & 4 & & +\infty \\ \hline
g'(x) & & - & 0 & + & \\ \hline
g(x) & +\infty & \searrow & 2+\ln 2 & \nearrow & +\infty
\end{array}
$$

> [!PIEGE]
> Les limites aux extrémités et l’ordonnée du minimum sont des valeurs de $g$. La ligne de signes est celle de sa dérivée $g'$.

### Q5.c

> [!INDICATION]
> Le tableau donne une borne inférieure de toutes les valeurs de $g$. Comparez cette borne à zéro en utilisant la croissance du logarithme.

#### Solution

Pour chaque $x>2$, on a

$$g(x)\ge g(4)$$

Le logarithme est strictement croissant et $\ln 1=0$. Donc $\ln 2>0$ et le minimum $2+\ln 2$ est strictement positif. Par conséquent, pour tout $x>2$,

$$\boxed{g(x)>0}$$

### Q5.d

> [!INDICATION]
> Revenez à la définition de $g$. Utilisez le lien entre le signe de la dérivée et le sens de variation.

#### Solution

La dérivée $f'=g$ est strictement positive. Donc **$f$ est strictement croissante sur $]2\,;+\infty[$**, comme le suggérait le graphique.

### Q6

> [!INDICATION]
> Exprimez $f''$ à l’aide de $g'$ et relevez son signe de chaque côté de son zéro.

> [!INDICATION]
> Pour obtenir les coordonnées du point d’inflexion, calculez l’image par $f$ de l’abscisse où le signe change.

#### Solution

Comme $g=f'$, on a $f''=g'$. Le signe trouvé en Q5.b donne une dérivée seconde négative sur $]2\,;4[$ et positive sur $]4\,;+\infty[$.

La fonction $f$ est donc **concave sur $]2\,;4]$ et convexe sur $[4\,;+\infty[$**.

Le changement de signe de $f''$ en $4$ donne l’abscisse du point d’inflexion. Comme

$$f(4)=4\ln 2$$

ce point a pour coordonnées **$I(4\,;4\ln 2)$**.

### Q7

> [!INDICATION]
> Traduisez la condition sur le coefficient directeur en une équation portant sur $g$.

> [!INDICATION]
> Comparez le niveau recherché au minimum de $g$. Étudiez séparément chacune des branches monotones en utilisant les limites du tableau.

#### Solution

Le coefficient directeur de la tangente à la courbe de $f$ en l’abscisse $x$ est $g(x)$. Il s’agit de compter les solutions de

$$g(x)=3$$

Le minimum $g(4)$ vaut $2+\ln 2$. Pour comparer exactement ce nombre à $3$, on peut écrire

$$\ln 2=\int_1^2\frac{1}{t}\,\mathrm dt$$

Sur $]1\,;2]$, l’intégrande est strictement inférieur à $1$, et l’intervalle d’intégration a pour longueur $1$. Donc $\ln 2<1$ et $g(4)<3$.

La limite en $2$ permet de choisir $a\in]2\,;4[$ tel que $g(a)>3$. Celle en $+\infty$ permet de choisir $b>4$ tel que $g(b)>3$.

D’après Q5.a, $g$ est dérivable sur $]2\,;+\infty[$, donc continue sur cet intervalle. Le théorème des valeurs intermédiaires donne une solution dans $]a\,;4[$ et une dans $]4\,;b[$.

La stricte décroissance de $g$ sur $]2\,;4]$ et sa stricte croissance sur $[4\,;+\infty[$ donnent l’unicité de chaque côté de $4$.

Il existe donc **exactement deux abscisses** où la tangente à la courbe de $f$ a pour coefficient directeur $3$. On peut repérer l’une d’elles directement puisque $g(3)=3$.

> [!METHODE]
> Compter les abscisses où la tangente a pour pente $3$ revient à compter les intersections de la courbe de $g$ avec la droite d’équation $y=3$.

## Exercice 3

**Rappel de cours.** Deux vecteurs non colinéaires du plan en donnent deux directions indépendantes. Un vecteur non nul orthogonal à chacun est normal au plan. Le projeté orthogonal d’un point sur le plan est l’intersection de ce plan avec la droite normale qui passe par le point.

### Q1

> [!INDICATION]
> Calculez deux vecteurs issus de $A$. Une coordonnée nulle pour l’un et non nulle pour l’autre peut suffire pour établir leur non-colinéarité.

#### Solution

En soustrayant les coordonnées de $A$ à celles de $B$, puis à celles de $C$, on obtient

$$\overrightarrow{AB}=\begin{pmatrix}-2\\1\\5\end{pmatrix}$$

$$\overrightarrow{AC}=\begin{pmatrix}-1\\-2\\0\end{pmatrix}$$

Tout multiple de $\overrightarrow{AC}$ a une troisième coordonnée nulle. Celle de $\overrightarrow{AB}$ vaut $5$. Comme $\overrightarrow{AC}$ est non nul, les deux vecteurs sont non colinéaires. Les trois points sont donc non alignés et **déterminent un unique plan**.

### Q2

> [!INDICATION]
> Écrivez le produit scalaire associé aux deux côtés de l’angle qui a pour sommet $A$.

#### Solution

Dans le repère orthonormé, on calcule le produit scalaire des deux vecteurs issus de $A$.

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=(-2)(-1)+1(-2)+5\times0$$

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$$

Les deux vecteurs non nuls sont orthogonaux. **Le triangle $ABC$ est rectangle en $A$.**

### Q3.a

> [!INDICATION]
> Comparez le vecteur directeur de $\Delta$ aux deux directions du plan établies en Q1. Utilisez un produit scalaire pour chacune.

#### Solution

La droite $\Delta$ est dirigée par $\vec u(2\,;-1\,;1)$. On calcule

$$\vec u\cdot\overrightarrow{AB}=2\times(-2)+(-1)\times1+1\times5$$

$$\vec u\cdot\overrightarrow{AB}=0$$

$$\vec u\cdot\overrightarrow{AC}=2\times(-1)+(-1)\times(-2)+1\times0$$

$$\vec u\cdot\overrightarrow{AC}=0$$

Les deux vecteurs du plan étant non colinéaires, $\vec u$ est normal au plan. **La droite $\Delta$ est orthogonale à $(ABC)$.**

### Q3.b

> [!INDICATION]
> Les coordonnées d’un vecteur normal donnent les coefficients devant $x$, $y$ et $z$. Utilisez un point connu du plan pour obtenir le terme constant.

#### Solution

Une équation de plan de vecteur normal $\vec u(2\,;-1\,;1)$ a la forme

$$2x-y+z+c=0$$

Comme $A(1\,;3\,;0)$ appartient au plan,

$$2\times1-3+0+c=0$$

On en déduit $c=1$. Ainsi, une équation du plan $(ABC)$ est

$$\boxed{2x-y+z+1=0}$$

### Q3.c

> [!INDICATION]
> Un point de la droite s’obtient en partant de $D$ et en ajoutant un multiple réel du vecteur directeur.

#### Solution

Un point $M$ de coordonnées $(x\,;y\,;z)$ appartient à $\Delta$ s’il existe un réel $t$ tel que

$$\overrightarrow{DM}=t\vec u$$

Avec les coordonnées de $D$ et de $\vec u$, on obtient, pour $t\in\mathbb R$,

$$
\begin{cases}
x=-2+2t \\
y=2-t \\
z=1+t
\end{cases}
$$

### Q4

> [!INDICATION]
> Repérez la droite qui passe par $D$ et qui est orthogonale au plan. Il faut vérifier l’appartenance de $H$ à cette droite et au plan.

> [!INDICATION]
> Dans les équations de la droite, partez de la cote donnée de $H$ pour retrouver le paramètre. Contrôlez ensuite les deux autres coordonnées avec ce même paramètre.

#### Solution

Les coordonnées de $H$ vérifient l’équation du plan.

$$2\left(-\frac23\right)-\frac43+\frac53+1=0$$

Dans la représentation de $\Delta$, atteindre la cote $5/3$ impose $t=2/3$. Pour cette valeur du paramètre,

$$-2+2\times\frac23=-\frac23$$

$$2-\frac23=\frac43$$

Les trois coordonnées sont celles de $H$. Le point appartient ainsi à $\Delta$ et au plan $(ABC)$.

Puisque $\Delta$ passe par $D$ et est orthogonale au plan, **$H$ est le projeté orthogonal de $D$ sur $(ABC)$**.

### Q5.a

> [!INDICATION]
> Utilisez la valeur du paramètre au point $H$ pour écrire $\overrightarrow{DH}$ comme multiple du vecteur directeur. Passez ensuite à la norme.

#### Solution

Le point $H$ est obtenu pour le paramètre $2/3$ dans la représentation de $\Delta$ qui part de $D$. On a donc

$$\overrightarrow{DH}=\frac23\vec u$$

Le facteur $2/3$ est positif. La norme de ce vecteur est donc

$$DH=\frac23\lVert\vec u\rVert$$

$$DH=\frac23\sqrt{2^2+(-1)^2+1^2}$$

$$\boxed{DH=\frac{2\sqrt6}{3}}$$

### Q5.b

> [!INDICATION]
> Prenez $ABC$ pour base. Ses côtés perpendiculaires donnent son aire, puis la distance de $D$ au plan de la base donne la hauteur.

#### Solution

Les normes des vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ donnent

$$AB=\sqrt{(-2)^2+1^2+5^2}$$

$$AC=\sqrt{(-1)^2+(-2)^2+0^2}$$

Les longueurs sont donc $\sqrt{30}$ et $\sqrt5$. Puisque $ABC$ est rectangle en $A$, l’aire de la base est la moitié du produit de ces longueurs.

$$\mathcal A_{ABC}=\frac{\sqrt{30}\,\sqrt5}{2}$$

$$\mathcal A_{ABC}=\frac{5\sqrt6}{2}$$

La hauteur relative à $ABC$ est $DH$, car $H$ est le projeté orthogonal du sommet $D$ sur le plan de cette base. La formule du volume donne

$$V_{ABCD}=\frac13\mathcal A_{ABC}\times DH$$

$$V_{ABCD}=\frac13\times\frac{5\sqrt6}{2}\times\frac{2\sqrt6}{3}$$

$$\boxed{V_{ABCD}=\frac{10}{3}}$$

Le résultat est exprimé en unités de volume.

### Q6

> [!INDICATION]
> Insérez les expressions paramétriques dans le membre de gauche de l’équation du plan. Cherchez si une valeur de $k$ peut annuler l’expression obtenue.

#### Solution

Pour qu’un point de $d$ appartienne au plan $(ABC)$, il faut que son paramètre $k$ vérifie

$$2(1-2k)-(-3k)+(1+k)+1=0$$

En réduisant le membre de gauche, les termes en $k$ s’annulent.

$$2(1-2k)-(-3k)+(1+k)+1=4$$

L’équation en $k$ est donc impossible. **La droite $d$ est strictement parallèle au plan $(ABC)$.**

> [!METHODE]
> Si la substitution donne une constante, comparez-la à zéro. Lorsqu’elle est nulle, tous les points de la droite sont dans le plan. Lorsqu’elle est non nulle, la droite est strictement parallèle au plan.

## Exercice 4

Chaque affirmation demande un verdict et une justification. **Rappel de cours.** Une aire entre deux courbes se calcule en intégrant la hauteur des tranches verticales, donnée par l’ordonnée du bord supérieur diminuée de celle du bord inférieur.

### Q1

> [!INDICATION]
> Demandez-vous pour quel dénombrement l’ordre compte. Pour les choix ordonnés, comptez les possibilités à chaque position sans réutiliser un élément.

#### Solution

Dans un 3-uplet, l’ordre compte. Après un premier choix parmi 7, il reste 6 possibilités pour la deuxième place, puis 5 pour la troisième. On obtient

$$7\times6\times5=210$$

Chaque combinaison de quatre éléments est comptée $4!$ fois dans le dénombrement ordonné. On obtient

$$\binom{10}{4}=\frac{10\times9\times8\times7}{4!}$$

$$\binom{10}{4}=210$$

Les effectifs coïncident. **L’affirmation est fausse.**

### Q2

> [!INDICATION]
> Repérez sur le dessin les abscisses extrêmes des hachures. Pour une abscisse entre ces deux bornes, identifiez les bords inférieur et supérieur d’une tranche verticale.

> [!INDICATION]
> Une fois l’intégrale écrite, utilisez une primitive de la fonction carré et calculez séparément l’aire du carré $ABCD$.

#### Solution

Sur la figure de la page 6, la zone hachurée commence à l’origine et s’arrête à la verticale d’abscisse $3$, qui porte le côté $[BC]$. Pour chaque $x$ entre $0$ et $3$, une tranche hachurée part de l’axe des abscisses et monte jusqu’à l’ordonnée $x^2$.

Les hachures se prolongent au-dessus du carré là où la parabole passe au-dessus de son côté $[CD]$.

En unités d’aire, on obtient

$$\mathcal A_{\text{hachurée}}=\int_0^3 x^2\,\mathrm dx$$

$$\mathcal A_{\text{hachurée}}=\left[\frac{x^3}{3}\right]_0^3$$

$$\mathcal A_{\text{hachurée}}=9$$

L’aire du carré de côté $3$ est

$$\mathcal A_{ABCD}=3^2$$

Elle vaut également $9$ unités d’aire. **L’affirmation est vraie.**

### Q3

> [!INDICATION]
> Dans l’intégration par parties, choisissez de dériver le facteur dont la dérivée contient $1/x$. Une partie des puissances de $x$ se simplifiera.

> [!INDICATION]
> Gardez l’expression exacte de l’intégrale jusqu’au bout. Si vous utilisez la calculatrice pour la comparaison, affichez assez de décimales pour distinguer les valeurs.

#### Solution

Sur $[1\,;2]$, on pose $u(x)=\ln x$ et $v'(x)=x$. On a $u'(x)=1/x$ et on prend pour primitive $v(x)=x^2/2$. La formule d’intégration par parties s’écrit

$$\int_1^2 u(x)v'(x)\,\mathrm dx=[u(x)v(x)]_1^2-\int_1^2 u'(x)v(x)\,\mathrm dx$$

Le produit $u'(x)v(x)$ vaut $x/2$. On obtient

$$J=\left[\frac{x^2}{2}\ln x\right]_1^2-\int_1^2\frac{x}{2}\,\mathrm dx$$

$$J=2\ln 2-\left[\frac{x^2}{4}\right]_1^2$$

$$\boxed{J=2\ln 2-\frac34}$$

À la calculatrice, les deux nombres arrondis au millionième donnent

$$J\approx0{,}636294$$

$$\frac{7}{11}\approx0{,}636364$$

Les arrondis distincts montrent que **l’affirmation est fausse**.

> [!PIEGE]
> Au millième, les deux valeurs s’arrondissent à $0{,}636$. L’égalité de deux arrondis grossiers laisse la comparaison ouverte.

### Q4

> [!INDICATION]
> Calculez le membre de gauche et le membre de droite de l’équation après avoir substitué $f$. Pensez au facteur apporté par la dérivation de l’exposant $2x$.

#### Solution

La fonction est dérivable sur $\mathbb R$. En dérivant chacun des deux termes, pour tout réel $x$, on trouve

$$f'(x)=\mathrm e^x+2\mathrm e^{2x}$$

Dans le membre de droite, on remplace $y$ par $f(x)$.

$$2f(x)-\mathrm e^x=2\bigl(\mathrm e^x+\mathrm e^{2x}\bigr)-\mathrm e^x$$

$$2f(x)-\mathrm e^x=\mathrm e^x+2\mathrm e^{2x}$$

Les deux expressions coïncident pour tout réel $x$. La fonction $f$ est donc solution de l’équation différentielle et **l’affirmation est vraie**.

### Q5

> [!INDICATION]
> Fixez $x$ puis examinez le signe de $x-1$. Cherchez une borne supérieure valable pour tous les termes $\cos(n)$.

> [!INDICATION]
> Pour conclure à une divergence vers $-\infty$, utilisez un majorant qui tend lui-même vers $-\infty$.

#### Solution

Puisque $x\in[0\,;1[$ est fixé, le coefficient $x-1$ est une constante strictement négative. Pour tout entier naturel $n$, $\cos(n)\le1$. On en déduit

$$u_n\le(x-1)\mathrm e^n+1$$

Le membre de droite tend vers $-\infty$ car $\mathrm e^n$ tend vers $+\infty$ et est multipliée par une constante négative.

Pour tout réel $M$, le majorant passe donc sous $M$ à partir d’un certain rang, et $u_n$ est alors lui aussi inférieur à $M$. Ainsi,

$$\boxed{\lim_{n\to+\infty}u_n=-\infty}$$

**L’affirmation est vraie.**

## Bilan

- **Probabilités et suites.** Refaire les chemins de l’exercice 1 en identifiant d’abord l’événement de départ et l’événement d’arrivée. Les questions A.2.a et A.2.b relient un arbre de transition à une récurrence affine.
- **Analyse.** Reprendre le tableau de $g$ de l’exercice 2. Le signe de $g$ contrôle les variations de $f$. Le signe de $g'$ contrôle la convexité de $f$. Les valeurs et les variations de $g$ permettent de compter les abscisses où la tangente a une pente donnée.
- **Géométrie.** Revoir le produit scalaire, les équations de plan et les représentations paramétriques. Les questions 3 à 5 de l’exercice 3 enchaînent la construction d’une normale, le projeté puis le calcul de la hauteur.
- **Intégration et limites.** Pour une aire, lire précisément les deux bords de la région sur la figure. Pour l’intégration par parties, choisir quel facteur dériver. Pour une divergence vers $-\infty$ en présence d’un terme borné, chercher un majorant dont la limite est $-\infty$.
