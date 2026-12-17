# École polytechnique — Composition de mathématiques (Lyon) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le sujet de Lyon comprend un tracé et une question de théorie. Les deux demandent de contrôler ce qui est conservé quand on transforme une expression. Dans la courbe, une simplification efface une valeur interdite. Dans une équation, une substitution ou une multiplication peut changer l'ensemble des solutions.

## Construction de la courbe

> [!INDICATION]
> Choisir un paramètre qui rende entières les deux puissances fractionnaires de l'abscisse.

> [!INDICATION]
> Examiner la valeur pour laquelle le dénominateur initial s'annule avant de supprimer un facteur.

#### Solution

L'équation imprimée est $y=(\sqrt[3]{x}-1)/(\sqrt{x}-1)$. Dans le plan réel, $x\geq0$ et $x\ne1$. Posons $t=\sqrt[6]{x}\geq0$. Pour $t\ne1$,
$$x=t^6,\qquad y=\frac{t^2-1}{t^3-1}=\frac{t+1}{t^2+t+1}.$$
Le dénominateur est positif et $\mathrm dy/\mathrm dt=-t(t+2)/(t^2+t+1)^2$. Comme $x=t^6$ croît, la courbe décroît strictement sur chacune de ses deux portions. Elle part de $(0,1)$, approche $(1,2/3)$ par la gauche, repart du voisinage du même point par la droite, et tend vers l'axe des abscisses par valeurs positives. **Le point $(1,2/3)$ est exclu.**

Au départ, $(y-1)/x=-1/[t^4(t^2+t+1)]$ tend vers $-\infty$. La demi-tangente est verticale, dirigée vers le bas. À l'infini $y\sim1/t=x^{-1/6}$, donc $y=0$ est asymptote horizontale. Sur $t>0$, l'expression
$$\frac{\mathrm dy}{\mathrm dx}=-\frac{t+2}{6t^4(t^2+t+1)^2}$$
est négative et croît. En effet, la dérivée logarithmique de sa valeur absolue vaut $1/(t+2)-4/t-2(2t+1)/(t^2+t+1)<0$. Les deux arcs sont convexes. La pente de la courbe prolongée au trou vaut $-1/18$.

![Courbe décroissante et convexe issue du point d'abscisse zéro, avec un trou pour x égal à un.](figures/courbe.svg)

> [!PIEGE]
> Une fraction simplifiée possède éventuellement une valeur là où la fraction de départ valait zéro sur zéro. Un point creux sur le dessin conserve cette distinction.

## Principes de la transformation des équations

> [!INDICATION]
> Distinguer une nouvelle écriture portant sur la même inconnue d'une nouvelle équation portant sur une fonction des racines.

> [!INDICATION]
> Avant de remonter d'une solution de l'équation transformée à une solution de l'équation initiale, examiner les conditions de réversibilité.

#### Solution

Sur un domaine fixé, ajouter aux deux membres une même expression définie, ou les multiplier par un même facteur partout non nul, conserve les solutions. Développer, factoriser, réunir les termes dans un membre repose sur des identités. Si l'on divise par une expression, il faut d'abord examiner ses zéros. Si l'on chasse les dénominateurs, les valeurs qui les annulaient restent interdites. Une fonction injective sur les valeurs considérées conserve une équivalence lorsqu'on l'applique aux deux membres. L'élévation au carré conserve toute solution directe mais peut en introduire. Par exemple, $\sqrt{x}=x-2$ impose $x\geq2$. L'équation élevée au carré donne $x=1$ ou $x=4$, dont seul $4$ convient.

Pour transformer une équation algébrique $P(x)=0$ par changement d'inconnue, on exprime $x$ en fonction d'une nouvelle variable puis on substitue. Les racines de $P(y+h)$ sont les anciennes racines diminuées de $h$. Pour $P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots$, prendre $h=-a_{n-1}/(na_n)$ fait disparaître le terme en $y^{n-1}$. Pour obtenir les inverses des racines non nulles, poser $x=1/y$, multiplier par $y^n$ et garder la condition $y\ne0$. Les racines nulles de l'équation de départ doivent être traitées séparément.

Plus généralement, si $y=f(x)$, éliminer $x$ entre $P(x)=0$ et $y=f(x)$ produit une relation portant sur $y$. Lorsque l'inverse est multivoque, remonter par toutes les valeurs admissibles et vérifier l'équation primitive. **Une transformation résout le problème lorsqu'on sait aller des racines initiales aux racines transformées, puis restituer exactement les racines demandées.**

> [!METHODE]
> Indiquer le domaine initial, la correspondance entre inconnues et les valeurs exceptionnelles avant de comparer les racines.

## Bilan

La substitution $x=t^6$ ramène deux radicaux à une seule variable positive. La croissance de $t^6$ conserve l'ordre des points de la courbe. En algèbre, cette même vigilance porte sur la correspondance entre racines et sur les valeurs que des opérations autorisées localement peuvent faire perdre.
