# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

La composition dure quatre heures, sans document ni calculatrice. Les 34 sous-questions sont réparties en deux parties. La première fait passer du classement des paniers à leur optimisation. Elle relie les demandes marshalliennes aux parts budgétaires, traite le cas de biens indivisibles, puis introduit les demandes hicksiennes et la fonction de dépense. La seconde fait comparer les décisions de deux agents placés de part et d’autre d’une même loterie. Elle fait intervenir l’espérance, la variance et l’espérance d’utilité.

Les calculs de parts budgétaires, les deux premiers moments de la loterie et les comparaisons de richesse en cas de succès sont abordables. La distinction entre tangence et minimum global dans la CES, puis les hypothèses d’information dans la dernière question sur le dé, demandent davantage de soin. Une répartition possible est de consacrer 10 minutes à la lecture, 1 h 55 à la première partie, 1 h 40 à la seconde et 15 minutes à la relecture. En cas de blocage, lire la première indication et reprendre le calcul avant de déplier la solution.

## 1ère partie — Théorie du consommateur

On note $x$ le nombre de bouteilles de whisky et $y$ le nombre de boîtes de caviar. Elles coûtent respectivement 80 et 200 cigarettes par unité, et le budget initial est de 1 000 cigarettes. Avec la Cobb-Douglas, on obtient un niveau maximal d’utilité pour un budget fixé. Dans la série CES, on résout d’abord le problème dual, qui fixe l’utilité et cherche le panier de coût minimal.

**Rappel de cours.** Avec $y$ en ordonnée, la pente de la droite budgétaire vaut $-p_x/p_y$. Le rapport $p_x/p_y$ mesure le coût d’opportunité d’une unité de $x$ en unités de $y$. La pente de la courbe d’indifférence renseigne sur ce que le consommateur est disposé à céder. À un optimum intérieur régulier, ces deux pentes sont égales.

### Q1.1.1

> [!INDICATION]
> Échangez les deux quantités dans la formule. Puis faites varier chacune dans la même proportion, en gardant l’autre fixe.

#### Solution

Avec les deux exposants égaux à $1/2$, l’indice vaut $\sqrt{xy}$. Pour tout panier, l’échange de $x$ et de $y$ laisse donc la satisfaction inchangée.

Sur le quadrant positif, l’élasticité de l’utilité par rapport à $x$ est $\partial\ln u/\partial\ln x$. Dans cette représentation, elle vaut $1/2$, tout comme l’élasticité par rapport à $y$.

La résolution du programme budgétaire à la Q1.1.6 montre que ces poids égaux donnent **un partage du budget par moitiés**. Si les deux prix sont égaux, cela donne aussi des quantités égales. Dans le cas du sujet, un même nombre de cigarettes achète davantage de bouteilles que de boîtes, puisque le whisky est moins cher par unité.

### Q1.1.2

> [!INDICATION]
> Comparez les deux indices d’utilité sur un même panier. Quelle opération simple fait passer de l’un à l’autre ?

#### Solution

Notons $u_0$ l’utilité à exposants $1/2$ et $u_1$ l’utilité à exposants $3/2$. On a

$$
u_1(x,y)=\bigl(u_0(x,y)\bigr)^3
$$

Élever au cube conserve le sens de toutes les comparaisons et préserve les égalités. **Les exposants $3/2$ sont donc admissibles et représentent le même ordre de préférences.** À quantité positive de l’autre bien fixée, les utilités marginales sont décroissantes avec les exposants $1/2$ et croissantes avec les exposants $3/2$. Leur évolution dépend de la représentation choisie.

> [!METHODE]
> Une représentation ordinale peut être remplacée par toute transformation strictement croissante. Dans une Cobb-Douglas, élever l’indice à la puissance positive $1/(\alpha+\beta)$ normalise les exposants pour que leur somme vaille un, tout en conservant le classement et les demandes.

### Q1.1.3

> [!INDICATION]
> Choisissez deux paniers entre lesquels l’indice symétrique donne une indifférence. Recalculez leur utilité avec les nouveaux exposants.

#### Solution

Les paniers $(4,1)$ et $(1,4)$ ont tous deux une utilité de 2 avec les exposants $1/2$.

Avec $\alpha=1/4$ et $\beta=1/3$, les utilités sont respectivement $4^{1/4}$ et $4^{1/3}$. La seconde est strictement supérieure à la première. **Les préférences représentées par les deux fonctions sont différentes.**

On peut aussi utiliser les pentes d’indifférence. La valeur absolue de la pente, pour une courbe tracée avec $y$ en ordonnée, est le taux marginal de substitution de $x$ à $y$. Pour la Cobb-Douglas,

$$
\mathrm{TMS}_{x,y}=\frac{\alpha}{\beta}\frac{y}{x}
$$

Le rapport $\alpha/\beta$ vaut d’abord $1$, puis $3/4$. Au panier $(1,1)$, la pente de la courbe d’indifférence change, ce qui confirme la différence de préférences.

### Q1.1.4

> [!INDICATION]
> Écrivez l’ensemble des paniers abordables. Comparez ensuite un panier sur un axe et un panier qui contient un peu de chacun des deux biens.

> [!INDICATION]
> Au panier optimal, que gagnerait le consommateur à dépenser une partie d’un éventuel reliquat ? Écrivez le lagrangien en multipliant le reliquat par $\lambda$.

#### Solution

Le problème consiste à maximiser $x^\alpha y^\beta$ sous $p_xx+p_yy\le R$, avec $x$ et $y$ non négatifs. Pour des prix et un revenu positifs, l’ensemble est fermé et borné et l’utilité est continue. Un maximum existe. Les paniers sur les axes procurent zéro, alors qu’un panier abordable aux deux coordonnées positives procure une utilité positive.

À l’optimum, les deux quantités sont donc positives. Toute hausse de l’une d’elles accroît l’utilité à quantité constante de l’autre. Un reliquat de budget permettrait une telle hausse. La contrainte est donc saturée et le lagrangien s’écrit

$$
\boxed{\mathcal L(x,y,\lambda)=x^\alpha y^\beta+\lambda(R-p_xx-p_yy)}
$$

Les utilités marginales et les prix sont positifs. La condition en $x$ donne alors un multiplicateur $\lambda$ positif avec ce choix de signe.

### Q1.1.5

> [!INDICATION]
> Faites varier le revenu à prix fixes. Appliquez la règle de l’enveloppe ou dérivez l’utilité du panier optimal par rapport à $R$.

#### Solution

Notons $\lambda^*$ le multiplicateur à l’optimum. Le théorème de l’enveloppe donne la dérivée de la valeur optimale en dérivant le lagrangien par rapport à $R$.

$$
\boxed{\frac{\partial V}{\partial R}(p_x,p_y,R)=\lambda^*}
$$

On peut retrouver cette égalité directement. La règle de dérivation en chaîne donne

$$
\frac{\partial V}{\partial R}=u_x\frac{\partial x^M}{\partial R}+u_y\frac{\partial y^M}{\partial R}
$$

Les conditions du premier ordre expriment $u_x$ par $\lambda^*p_x$ et $u_y$ par $\lambda^*p_y$. En dérivant le budget saturé à prix fixes, on trouve

$$
p_x\frac{\partial x^M}{\partial R}+p_y\frac{\partial y^M}{\partial R}=1
$$

Le multiplicateur est **l’utilité marginale du revenu**, mesurée en unités d’utilité par cigarette de revenu supplémentaire. Pour un changement fini de revenu, la dérivée donne une approximation locale. Son niveau dépend de l’indice d’utilité choisi.

### Q1.1.6

> [!INDICATION]
> Dérivez le lagrangien par rapport aux deux quantités. Cherchez à éliminer le multiplicateur en faisant apparaître les dépenses.

> [!INDICATION]
> Multipliez la première condition par $x$ et la deuxième par $y$. Complétez ensuite le rapport obtenu par l’équation du budget.

#### Solution

Les conditions intérieures s’écrivent

$$
\alpha x^{\alpha-1}y^\beta=\lambda p_x
$$

$$
\beta x^\alpha y^{\beta-1}=\lambda p_y
$$

Après multiplication par $x$ et $y$, les membres de gauche valent respectivement $\alpha u$ et $\beta u$. En divisant, on obtient

$$
\frac{p_xx}{p_yy}=\frac{\alpha}{\beta}
$$

La dépense totale vaut $R$. Le premier bien reçoit donc la fraction $\alpha/(\alpha+\beta)$ de cette somme et le second reçoit le complément. En divisant par les prix respectifs, on trouve

$$
\boxed{x^M(p_x,p_y,R)=\frac{\alpha}{\alpha+\beta}\frac{R}{p_x}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{\beta}{\alpha+\beta}\frac{R}{p_y}}
$$

Sur le quadrant positif, on peut maximiser $\ln u$. La fonction $\alpha\ln x+\beta\ln y$ est strictement concave, donc le panier obtenu est l’unique maximum. Les axes ont déjà été écartés à la Q1.1.4.

> [!PIEGE]
> Le rapport des **dépenses** est le rapport des exposants. Pour passer aux quantités, il faut aussi tenir compte du rapport des prix.

### Q1.1.7

> [!INDICATION]
> Multipliez chaque demande par son prix. Regardez ce qui subsiste quand on exprime les dépenses en fractions du revenu.

#### Solution

Les parts dans le revenu sont

$$
\boxed{\frac{p_xx^M}{R}=\frac{\alpha}{\alpha+\beta}}
$$

$$
\boxed{\frac{p_yy^M}{R}=\frac{\beta}{\alpha+\beta}}
$$

Elles totalisent un et **restent constantes quand le revenu augmente**. À prix fixes, un doublement de $R$ double les quantités des deux biens. Ce sont deux biens normaux, et leur élasticité-revenu vaut exactement un.

Le modèle suppose que la composition de la dépense reste proportionnellement la même à tous les niveaux de revenu. Il décrit mal un poste dont l’élasticité-revenu diffère de un. Par exemple, la loi d’Engel indique que la part des dépenses alimentaires tend à reculer quand le revenu augmente, même lorsque leur montant augmente.

### Q1.1.8

> [!INDICATION]
> Repérez les deux quantités optimales de la Q1.1.6 à insérer dans l’utilité directe.

#### Solution

L’utilité indirecte associe à chaque triplet prix-revenu le **niveau d’utilité du panier optimal**. On évalue la fonction directe au panier de la Q1.1.6.

$$
\boxed{V(p_x,p_y,R)=\left(\frac{\alpha R}{(\alpha+\beta)p_x}\right)^\alpha\left(\frac{\beta R}{(\alpha+\beta)p_y}\right)^\beta}
$$

Les prix et le revenu n’entrent dans cette formule que par leurs rapports. Si tous trois sont multipliés par un même facteur positif, l’ensemble des paniers abordables est inchangé. Cette propriété se lit aussi directement sur les demandes marshalliennes.

### Q1.1.9

> [!INDICATION]
> Transformez l’utilité directe par une fonction strictement croissante, puis reprenez le maximum sur l’ensemble budgétaire.

#### Solution

Une transformation $f$ strictement croissante conserve le classement des paniers. Dans un ensemble budgétaire donné, elle conserve donc les paniers optimaux. Appliquée à la valeur du maximum, elle donne

$$
\widetilde V(p_x,p_y,R)=f\bigl(V(p_x,p_y,R)\bigr)
$$

Le même raisonnement vaut pour tout ensemble budgétaire. **L’utilité indirecte est ordinale.** Elle classe des situations de prix et de revenu d’après le meilleur panier accessible. Les écarts entre valeurs de $V$ varient selon la transformation retenue.

### Q1.1.10.1

> [!INDICATION]
> Normalisez les deux exposants pour retrouver les coefficients des dépenses, puis divisez par les prix.

#### Solution

On applique la Q1.1.6 avec $\alpha=1/2$ et $\beta=1/3$. Leur somme vaut $5/6$. Les parts du whisky et du caviar valent respectivement $3/5$ et $2/5$. Tant que les achats sont divisibles, les demandes sont

$$
\boxed{x^M(p_x,p_y,R)=\frac{3R}{5p_x}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{2R}{5p_y}}
$$

Pour $p_x=80$ et $p_y=200$, on a

$$
x^M=\frac{3R}{400}
$$

$$
y^M=\frac{R}{500}
$$

À $R=1\,000$, le panier continu comporte 7,5 bouteilles et 2 boîtes. Il sert de point de comparaison au moment de chercher un panier entier.

### Q1.1.10.2

> [!INDICATION]
> Fixez un nombre de boîtes. Quel nombre de bouteilles donne la meilleure utilité sous le budget restant ?

> [!INDICATION]
> Cherchez une puissance positive de $x^{1/2}y^{1/3}$ qui soit pratique à comparer à la main.

#### Solution

Le choix porte maintenant sur des entiers non négatifs vérifiant $80x+200y\le R$. Pour $R=1\,000$, il suffit de parcourir les valeurs de $y$ de 0 à 5. À $y>0$ fixé, l’utilité croît en $x$. Le meilleur nombre de bouteilles pour ce $y$ s’obtient en divisant le budget restant par 80, puis en prenant la partie entière.

$$
x_{\max}(y)=\left\lfloor\frac{R-200y}{80}\right\rfloor
$$

À $y=0$, chaque panier a une utilité nulle, donc on peut conserver un seul représentant. Pour les autres candidats, élever l’utilité à la puissance six préserve le classement et évite les racines.

$$
\Psi(x,y)=x^3y^2
$$

**Il suffit de maximiser $\Psi(x_{\max}(y),y)$ sur la liste des nombres de boîtes possibles.** On couvre ainsi tous les paniers abordables, car chacun est dominé ou égalé par le meilleur candidat à nombre de boîtes fixé.

> [!PIEGE]
> Un arrondi à l’entier le plus proche peut rendre un panier trop cher ou écarter une meilleure combinaison. La comparaison doit porter sur les paniers entiers qui respectent l’inégalité budgétaire.

### Q1.1.10.3

> [!INDICATION]
> Construisez une ligne de tableau pour chaque valeur de $y$. Calculez les scores, puis la dépense du panier qui arrive en tête.

#### Solution

| Boîtes $y$ | Bouteilles $x_{\max}(y)$ | Dépense en cigarettes | Score $x_{\max}(y)^3y^2$ |
|---:|---:|---:|---:|
| 0 | 12 | 960 | 0 |
| 1 | 10 | 1 000 | 1 000 |
| 2 | 7 | 960 | 1 372 |
| 3 | 5 | 1 000 | 1 125 |
| 4 | 2 | 960 | 128 |
| 5 | 0 | 1 000 | 0 |

La valeur maximale du tableau est 1 372. **Le panier optimal contient 7 bouteilles de whisky et 2 boîtes de caviar.** Sa dépense est de 960 cigarettes et le reliquat vaut 40 cigarettes. Ce reliquat est trop petit pour une bouteille ou une boîte supplémentaire. Le panier $(10,1)$ épuiserait le budget, avec un score inférieur.

### Q1.1.10.4

> [!INDICATION]
> Reprenez les mêmes valeurs admissibles de $y$. Vérifiez pour chacune si les 50 cigarettes supplémentaires font franchir un seuil d’achat de bouteilles.

#### Solution

À $R=1\,050$, le nombre maximal de boîtes est toujours 5. Le nouveau tableau est

| Boîtes $y$ | Bouteilles $x_{\max}(y)$ | Dépense en cigarettes | Score $x_{\max}(y)^3y^2$ |
|---:|---:|---:|---:|
| 0 | 13 | 1 040 | 0 |
| 1 | 10 | 1 000 | 1 000 |
| 2 | 8 | 1 040 | 2 048 |
| 3 | 5 | 1 000 | 1 125 |
| 4 | 3 | 1 040 | 432 |
| 5 | 0 | 1 000 | 0 |

**Le panier optimal contient 8 bouteilles et 2 boîtes.** Il coûte 1 040 cigarettes, ce qui laisse 10 cigarettes. Les deux prix sont des multiples de 40. La dépense l’est aussi, donc 1 040 est la plus grande dépense réalisable sous le budget de 1 050. La comparaison des scores montre quel panier choisir parmi les dépenses possibles.

### Q1.2.1

> [!INDICATION]
> Sur une courbe d’indifférence, fixez le sens du taux marginal de substitution. Cherchez ensuite un rapport de quantités qui varie dans le même sens que ce taux dans le cas convexe.

> [!INDICATION]
> Pour la CES, prenez le rapport des utilités marginales et simplifiez le facteur commun avant de passer aux logarithmes.

#### Solution

Le TMS de $x$ à $y$ est la quantité marginale de $y$ à laquelle le consommateur renonce pour obtenir une unité supplémentaire de $x$ en conservant la même utilité. Nous le comptons positivement. Si $y$ figure en ordonnée, le TMS est l’opposé de la pente de la courbe d’indifférence et vaut $u_x/u_y$.

L’élasticité de substitution mesure la variation proportionnelle du rapport des quantités induite par une variation proportionnelle du TMS, sur la même courbe. Avec la convention précédente,

$$
\sigma=\left.\frac{\mathrm d\ln(y/x)}{\mathrm d\ln(\mathrm{TMS}_{x,y})}\right|_{u}
$$

Sur le quadrant positif, les deux utilités marginales de la CES contiennent un même facteur $(x^\rho+y^\rho)^{1/\rho-1}$. Le rapport des termes restants donne

$$
\mathrm{TMS}_{x,y}=\left(\frac{y}{x}\right)^{1-\rho}
$$

En passant au logarithme, le lien entre le logarithme du TMS et celui de $y/x$ est linéaire. Pour $\rho<1$ et $\rho\ne0$, il en résulte **une élasticité constante**.

$$
\boxed{\sigma=\frac{1}{1-\rho}}
$$

Plus $\sigma$ est grande, plus le rapport de quantités réagit à une même variation relative du TMS. Pour $\rho>1$, le quotient logarithmique défini ci-dessus est négatif et la tangence intérieure ne caractérise plus le choix optimal.

### Q1.2.2

> [!INDICATION]
> Dans le problème dual, précisez ce que l’agent choisit, ce qu’il minimise et quel niveau de satisfaction lui est imposé.

> [!INDICATION]
> Examinez l’effet d’une multiplication des deux quantités par le même facteur, en supposant que le panier initial dépasse l’objectif.

#### Solution

À prix positifs et pour un objectif $\bar u>0$, le consommateur choisit parmi les paniers du domaine de $u$ et résout

$$
\min_{u(x,y)\ge\bar u}\bigl(p_xx+p_yy\bigr)
$$

Pour $\rho>0$, le domaine inclut les paniers sur les axes. Pour $\rho<0$, on travaille sur le quadrant strictement positif. L’utilité tend alors vers zéro au voisinage d’un axe à quantité de l’autre bien fixée. Pour $\rho=0$, l’expression de l’énoncé est indéfinie, car elle contient $1/\rho$.

Pour tout facteur $t>0$, l’utilité est homogène de degré un.

$$
u(tx,ty)=t\,u(x,y)
$$

Si le panier procure initialement plus que $\bar u$, le facteur $\bar u/u(x,y)$ permet d’atteindre exactement l’objectif à un coût moindre. **La contrainte d’utilité est saturée à l’optimum.**

> [!METHODE]
> Le programme marshallien fixe le budget et choisit la satisfaction la plus élevée. Le programme hicksien fixe la satisfaction et choisit la dépense la plus faible. Dans les deux programmes, les prix sont donnés.

### Q1.2.3

> [!INDICATION]
> Cherchez le rapport de quantités compatible avec une tangence intérieure. Le niveau d’utilité imposé fixera l’échelle des quantités.

> [!INDICATION]
> Contrôlez la courbure de la transformation $u^\rho/\rho$. Lorsque $\rho>1$, comparez l’utilité d’un panier à la somme de ses quantités.

#### Solution

**Cas $\rho<1$ et $\rho\ne0$.** Notons $\sigma=1/(1-\rho)$. Dans un panier intérieur, égaliser le TMS au rapport des prix donne

$$
\frac{x}{y}=\left(\frac{p_x}{p_y}\right)^{-\sigma}
$$

Il existe donc un facteur commun $A>0$ tel que $x=A p_x^{-\sigma}$ et $y=A p_y^{-\sigma}$. Posons

$$
S=p_x^{1-\sigma}+p_y^{1-\sigma}
$$

Comme $-\sigma\rho=1-\sigma$, la somme des puissances $x^\rho+y^\rho$ vaut $A^\rho S$. L’utilité de ce panier vaut $A S^{1/\rho}$. On l’égale au niveau visé pour déterminer $A$.

$$
A=\bar u S^{-1/\rho}
$$

Pour justifier le minimum global, la fonction $\phi(x,y)=x^\rho/\rho+y^\rho/\rho$ représente le même ordre que $u$, puisque la transformation $t\mapsto t^\rho/\rho$ est croissante pour $t>0$. La dérivée seconde de chaque terme en sa quantité est strictement négative. Au panier calculé, qui atteint $\bar u$, on a

$$
\nabla\phi(x,y)=A^{\rho-1}(p_x,p_y)
$$

Pour un autre panier qui atteint au moins $\bar u$, la variation de $\phi$ est positive ou nulle. Par concavité, elle est majorée par le produit du gradient au panier calculé et du déplacement. Cette majoration vaut $A^{\rho-1}$ fois la variation de dépense, qui doit donc être positive ou nulle. La stricte concavité exclut un autre panier de même coût qui atteindrait l’objectif. Les demandes hicksiennes sont

$$
\boxed{h_x(p_x,p_y,\bar u)=\bar u S^{-1/\rho}p_x^{-\sigma}}
$$

$$
\boxed{h_y(p_x,p_y,\bar u)=\bar u S^{-1/\rho}p_y^{-\sigma}}
$$

**Cas $\rho>1$.** Pour $x+y>0$, les parts $x/(x+y)$ et $y/(x+y)$ sont comprises entre zéro et un. Les élever à une puissance supérieure à un ne les augmente pas. Il s’ensuit que

$$
(x^\rho+y^\rho)^{1/\rho}\le x+y
$$

L’égalité est atteinte sur les axes et l’inégalité est stricte pour un panier avec deux quantités positives. Tout panier d’utilité au moins égale à $\bar u$ coûte au moins $\bar u\min(p_x,p_y)$. Acheter $\bar u$ unités du bien le moins cher atteint cette borne.

**Si $p_x<p_y$, la demande est $(\bar u,0)$. Si $p_y<p_x$, c’est $(0,\bar u)$.** Lorsque les prix sont égaux, les deux paniers de coin sont des solutions.

### Q1.2.4

> [!INDICATION]
> Calculez la dépense au panier hicksien. Dans le cas intérieur, regroupez les deux termes à l’aide de $S$.

#### Solution

Pour $\rho<1$ et $\rho\ne0$, on multiplie les demandes hicksiennes par leurs prix et on additionne.

$$
E(p_x,p_y,\bar u)=\bar u S^{-1/\rho}\bigl(p_x^{1-\sigma}+p_y^{1-\sigma}\bigr)
$$

Le terme entre parenthèses est $S$. Par ailleurs, $1-1/\rho=1/(1-\sigma)$. L’indice de prix par unité d’utilité est donc

$$
P(p_x,p_y)=\bigl(p_x^{1-\sigma}+p_y^{1-\sigma}\bigr)^{1/(1-\sigma)}
$$

$$
\boxed{E(p_x,p_y,\bar u)=\bar u P(p_x,p_y)}
$$

Pour $\rho>1$, le panier de coin donne

$$
\boxed{E(p_x,p_y,\bar u)=\bar u\min(p_x,p_y)}
$$

Dans les deux cas, doubler l’objectif d’utilité double le coût minimal. Cette proportionnalité découle de l’homogénéité de l’utilité et du coût, tous deux de degré un en quantités.

### Q1.2.5

> [!INDICATION]
> Interprétez le budget comme la dépense minimale qui financerait exactement le niveau maximal de satisfaction.

#### Solution

Une utilité $\bar u$ est accessible si sa dépense minimale est au plus égale à $R$. Comme cette dépense est strictement croissante en $\bar u$, le plus haut niveau accessible résout

$$
E(p_x,p_y,V(p_x,p_y,R))=R
$$

Pour $\rho<1$ et $\rho\ne0$, cela donne

$$
\boxed{V(p_x,p_y,R)=\frac{R}{P(p_x,p_y)}}
$$

Pour $\rho>1$,

$$
\boxed{V(p_x,p_y,R)=\frac{R}{\min(p_x,p_y)}}
$$

L’égalité de dualité permet de retrouver directement l’utilité indirecte à partir du prix d’une unité d’utilité.

### Q1.2.6

> [!INDICATION]
> Dans le panier hicksien, remplacez l’objectif d’utilité par le plus haut niveau accessible. Vérifiez ensuite la dépense totale.

#### Solution

Le panier qui atteint l’utilité $V(p_x,p_y,R)$ au coût minimal est abordable et maximise la satisfaction sous le budget $R$. Dans les expressions obtenues à la Q1.2.3, on remplace donc $\bar u$ par $V$.

Dans le cas intérieur, $V S^{-1/\rho}$ se simplifie en $R/S$. Les demandes sont

$$
\boxed{x^M(p_x,p_y,R)=\frac{R p_x^{-\sigma}}{p_x^{1-\sigma}+p_y^{1-\sigma}}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{R p_y^{-\sigma}}{p_x^{1-\sigma}+p_y^{1-\sigma}}}
$$

La somme des dépenses est bien $R$, car on retrouve le dénominateur $S$ après multiplication de chaque quantité par son prix. À prix égaux, le panier intérieur répartit la dépense par moitiés.

Pour $\rho>1$, **le consommateur achète seulement le bien le moins cher**. Si $p_x<p_y$, il choisit $(R/p_x,0)$. Si $p_y<p_x$, il choisit $(0,R/p_y)$. À prix égaux, les deux coins sont optimaux.

> [!PIEGE]
> La formule donnée est indéfinie en $\rho=0$. Pour obtenir une limite en utilité, on peut introduire la CES normalisée $\bigl((x^\rho+y^\rho)/2\bigr)^{1/\rho}$. À $\rho\ne0$, cette normalisation préserve les préférences. Le logarithme de l’expression normalisée tend vers $(\ln x+\ln y)/2$ lorsque $\rho$ tend vers zéro, ce qui redonne la Cobb-Douglas symétrique. La normalisation change la valeur de l’indice et doit donc être précisée si l’on fixe un niveau d’utilité.

## 2ème partie — Choix dans l’incertain

Le prix du billet est un transfert certain. Le versement de 60 cigarettes intervient seulement si le 6 sort. On note $G$ le gain brut de l’acheteur et on suppose le dé équilibré dans la loterie de référence. La question sur le dé pipé introduit une variante. Pour chaque critère, le prix de réserve se calcule en comparant la richesse certaine sans échange et la situation aléatoire après échange.

**Rappel de cours.** Dans le modèle de von Neumann et Morgenstern, une transformation affine croissante de l’utilité multiplie l’espérance d’utilité par un facteur positif et ajoute une constante. Elle conserve donc le classement des loteries. Quand l’utilité elle-même est affine et croissante en richesse, l’espérance d’utilité classe les loteries comme l’espérance de richesse.

### Q2.1.1

> [!INDICATION]
> Regroupez les six faces en deux événements selon le gain obtenu. Pondérez chaque gain par la probabilité de son événement.

#### Solution

Une face sur six donne 60 cigarettes. Les cinq autres donnent zéro. L’espérance du gain brut est

$$
\mathbb E[G]=\frac16\times 60+\frac56\times 0
$$

**La loterie rapporte donc en moyenne 10 cigarettes.** La valeur moyenne pondère les gains possibles par leurs probabilités. Le prix du billet interviendra dans le gain net.

### Q2.1.2

> [!INDICATION]
> Qui reçoit le prix et qui verse le gain ? Écrivez le flux net du vendeur dans chacun des deux événements.

#### Solution

Le vendeur perçoit $p_v$ dans tous les cas et verse $G$, d’où un gain net $p_v-G$. Par linéarité de l’espérance, sa marge moyenne vaut

$$
\mathbb E[p_v-G]=p_v-10
$$

Sans vente, la marge est nulle. Au sens de l’espérance, le vendeur accepte donc si $p_v\ge10$. **Le seuil est de 10 cigarettes.** On parle alors de prix actuariellement équitable. Un prix supérieur lui donne un profit espéré strictement positif.

### Q2.1.3

> [!INDICATION]
> Comparez la richesse certaine du vendeur et ses deux richesses possibles après une vente au prix équitable. Quelles caractéristiques de ces situations le critère retient-il ?

#### Solution

Au prix de 10 cigarettes, la vente laisse au vendeur 10 cigarettes si le 6 sort et 70 sinon. L’espérance reste égale à sa richesse certaine de 60. Un décideur neutre au risque est indifférent entre ces deux situations. Un décideur averse au risque préfère les 60 certaines et peut demander une prime pour accepter cette dispersion.

Chez l’acheteur, le seuil de 80 cigarettes crée un autre motif de choix. Au prix de 10, le détenu doté de 40 peut passer à 90 cigarettes en cas de succès, ce qui lui donne accès au whisky, ou tomber à 30 en cas d’échec. **La richesse espérée seule renseigne sur la moyenne, tandis que l’attrait de la loterie dépend ici aussi de l’issue effective et des préférences.**

### Q2.1.4

> [!INDICATION]
> Retirez le prix payé de la dotation de 40 cigarettes. À quelle condition la richesse dans l’état favorable suffit-elle pour acheter une bouteille ?

#### Solution

À un prix abordable $p$, la richesse finale est $40-p$ en cas d’échec et $100-p$ si le 6 sort. En cas d’échec, elle est au plus de 40 et la bouteille reste hors de portée. En cas de succès, la condition d’achat est

$$
100-p\ge80
$$

**Le plafond compatible avec l’achat de whisky en cas de succès est donc de 20 cigarettes.** Ce prix est abordable avec la dotation initiale. Au prix de 20, le détenu possède soit 20 cigarettes, soit 80.

Si le détenu maximise exclusivement la probabilité d’acheter une bouteille, sa probabilité d’y parvenir est de $1/6$ pour tout prix abordable de 0 à 20 et de zéro au-delà. Dans ce modèle, son prix de réserve est bien de 20. Si on lui applique le critère de l’espérance de richesse, il accepte seulement lorsque le gain net espéré est au moins nul, ce qui donne un prix de réserve de 10. Un prix de réserve comportemental dépend des préférences retenues.

> [!METHODE]
> Un seuil de consommation se vérifie dans chaque état. Un prix de réserve se déduit ensuite d’un critère de préférence explicite.

### Q2.2.1

> [!INDICATION]
> Ajoutez le prix encaissé aux 60 cigarettes initiales. Appliquez ensuite le versement éventuel, puis calculez la moyenne des deux richesses.

#### Solution

| Résultat du lancer | Probabilité | Richesse du vendeur en cigarettes |
|---|---:|---:|
| Le 6 sort | $1/6$ | $p_v$ |
| Une autre face sort | $5/6$ | $60+p_v$ |

Le vendeur peut assurer le versement grâce à son capital initial. La richesse finale dans le premier état se réduit au prix reçu. La richesse aléatoire est $\widetilde w_v=60+p_v-G$. En utilisant l’espérance du gain brut calculée à la Q2.1.1, on obtient

$$
\boxed{\mathbb E[\widetilde w_v]=50+p_v}
$$

### Q2.2.2

> [!INDICATION]
> Dans $\widetilde w_v$, isolez le terme aléatoire. Rappelez-vous l’effet d’une constante additive et d’un changement de signe sur la variance.

#### Solution

Pour des constantes $a$ et $b$, la variance d’une transformation affine du gain s’écrit

$$
\operatorname{Var}(a+bG)=b^2\operatorname{Var}(G)
$$

Dans la richesse du vendeur, $60+p_v$ est constant et le coefficient de $G$ vaut $-1$. La variance cherchée est donc celle de $G$.

$$
\operatorname{Var}(G)=\mathbb E[G^2]-\bigl(\mathbb E[G]\bigr)^2
$$

Le gain au carré a pour espérance $60^2/6$, soit 600. Le carré de l’espérance de $G$ vaut 100. On trouve

$$
\boxed{\operatorname{Var}(\widetilde w_v)=500\ \text{cigarettes}^2}
$$

> [!METHODE]
> Si un gain vaut $g$ avec probabilité $q$ et zéro sinon, sa variance vaut $g^2q(1-q)$. Pour un prix certain, changer le prix déplace la richesse des deux états du même montant et laisse donc la variance inchangée.

### Q2.2.3

> [!INDICATION]
> Comparez deux loteries de même espérance qui ont des variances différentes. Comment leur classement dépend-il du signe de $k$ ?

#### Solution

Le critère est $U(\widetilde w)=\mathbb E[\widetilde w]+k\operatorname{Var}(\widetilde w)$. À espérance égale, un agent avec $k<0$ préfère la variance plus petite. Il manifeste **de l’aversion au risque** au sens de ce critère. Avec $k>0$, il préfère la variance plus grande, ce qui traduit **un goût pour le risque**. Avec $k=0$, il est neutre à l’égard du risque.

Fixer l’espérance dans la comparaison permet d’isoler la préférence pour la dispersion. Quand l’espérance et la variance changent ensemble, le choix dépend des deux termes du score.

### Q2.2.4

> [!INDICATION]
> Calculez le score des 60 cigarettes certaines. Égalisez-le au score de la vente pour déterminer le seuil du vendeur.

> [!INDICATION]
> À ce prix, réutilisez la richesse du client lorsque le 6 sort pour vérifier l’accès au whisky.

#### Solution

À l’inaction, la richesse est certaine et la variance est nulle. Le score de référence vaut 60. La vente donne le score $50+p_v+500k$. Pour que le vendeur accepte, il faut

$$
50+p_v+500k\ge60
$$

$$
p_v^{\min}=10-500k
$$

Pour $k=-0{,}05$, la pénalité de risque vaut 25 cigarettes. Elle s’ajoute aux 10 cigarettes de versement espéré. **Le vendeur demande donc au moins 35 cigarettes.** Le client dispose de 40 et peut payer ce prix. Sa richesse en cas de succès n’atteint alors que $100-35$, soit 65 cigarettes. Ce prix et les prix plus élevés sont **incompatibles avec l’objectif d’acheter le whisky**.

### Q2.2.5

> [!INDICATION]
> Reprenez le seuil trouvé à la question précédente avec la nouvelle valeur de $k$. Comparez-le de nouveau au plafond lié au whisky.

#### Solution

Avec $k=-0{,}01$, la pénalité de variance vaut 5, d’où

$$
\boxed{p_v^{\min}=15\ \text{cigarettes}}
$$

Un acheteur doté de 40 cigarettes et qui paie 15 possède 25 cigarettes si le gain est nul, et 85 si le 6 sort. Il peut donc acheter le whisky en cas de succès. **Les prix de 15 à 20 cigarettes satisfont le vendeur et rendent la bouteille accessible dans l’état favorable.** L’acceptation effective du client dépend du critère qui guide sa décision. La Q2.2.7.1 le spécifie.

### Q2.2.6

> [!INDICATION]
> Reprenez l’égalité d’indifférence avec un coefficient positif. Comparez le seuil obtenu au coût moyen du versement.

#### Solution

Pour $k=0{,}01$, le terme de variance augmente le score de 5. Le seuil déduit de $10-500k$ est

$$
\boxed{p_v^{\min}=5\ \text{cigarettes}}
$$

À ce prix, l’espérance de richesse du vendeur est de 55 cigarettes. L’effet favorable de la variance ramène son score à 60, le niveau de la richesse certaine. **Le goût pour le risque explique l’acceptation d’une perte espérée de 5 cigarettes.** L’acheteur qui dispose au départ de 40 cigarettes en aurait 95 dans l’état favorable.

### Q2.2.7.1

> [!INDICATION]
> Du point de vue de l’acheteur, le prix est payé et le gain peut être reçu. Évaluez sa richesse finale par le critère donné, puis comparez-la aux 40 cigarettes certaines.

#### Solution

On écrit $\widetilde w_a=40-p_a+G$. Son espérance est $50-p_a$ et sa variance vaut 500. Le gain est de signe opposé au coût du versement du vendeur, ce qui laisse la variance identique. Pour $k=-0{,}01$, le score de l’acheteur s’écrit

$$
U(\widetilde w_a)=45-p_a
$$

Pour rester au moins aussi bien loti que s’il conserve ses 40 cigarettes, il faut

$$
45-p_a\ge40
$$

**Son prix d’achat maximal est de 5 cigarettes.** Il correspond au gain moyen de 10 diminué d’une prime de risque de 5. La dotation de 40 permet le paiement.

### Q2.2.7.2

> [!INDICATION]
> Cherchez un prix unique qui appartiendrait à la fois à l’ensemble des prix acceptables pour le vendeur et à celui des prix acceptables pour l’acheteur.

#### Solution

Le vendeur accepte à partir de 15 cigarettes et l’acheteur jusqu’à 5. **Aucun prix ne satisfait simultanément les deux agents.** Par rapport à la valeur actuarielle de 10, le vendeur ajoute 5 pour supporter le risque du versement et l’acheteur retranche 5 pour supporter le risque de recevoir un gain nul.

On peut aussi constater que le contrat crée deux richesses risquées à partir de deux richesses certaines. À tout prix, la richesse totale reste de 100 cigarettes dans chaque état, parce que le prix et le gain changent seulement de détenteur. La somme des scores passe de 100 à 90, les deux agents subissant chacun une pénalité de variance de 5.

### Q2.2.7.3

> [!INDICATION]
> Distinguez la probabilité effective du 6 et celle que l’acheteur utilise pour évaluer le billet. Relisez le sens de la variation de probabilité suggérée par l’énoncé.

> [!INDICATION]
> Recalculez à la fois le versement espéré et sa variance en fonction de la probabilité effective. Comparez le nouveau seuil du vendeur au prix que l’acheteur accepterait.

#### Solution

Notons $q$ la probabilité effective du versement de 60 cigarettes. La richesse du vendeur a pour espérance

$$
\mathbb E[\widetilde w_v]=60+p_v-60q
$$

Sa variance est

$$
\operatorname{Var}(\widetilde w_v)=3600q(1-q)
$$

L’aversion au risque de coefficient $k=-0{,}01$ lui impose une pénalité de $36q(1-q)$. Comparer son score à 60 donne son nouveau prix de réserve.

$$
p_v^{\min}(q)=60q+36q(1-q)
$$

Cette expression vaut $96q-36q^2$ et sa dérivée $96-72q$ est positive sur $[0,1]$. **Une baisse de la probabilité de ne pas obtenir 6 ferait augmenter $q$ et le seuil du vendeur.** Pour que le vendeur accepte un prix plus bas, il faut retenir la diminution de la probabilité du 6.

Si l’acheteur croit toujours le dé équilibré, son prix maximal reste de 5 cigarettes. Un accord est alors possible lorsque

$$
96q-36q^2\le5
$$

La frontière se trouve en résolvant

$$
36q^2-96q+5=0
$$

Le discriminant vaut $144\times59$. La racine avec le signe plus est supérieure à 1. Comme le seuil de vente croît avec $q$, la condition est

$$
\boxed{q\le\frac{8-\sqrt{59}}6}
$$

La probabilité du 6 doit ainsi passer de $1/6$ à **environ 5,31 % au plus**. À la frontière, les deux agents sont indifférents au prix de 5 cigarettes compte tenu de leurs croyances respectives. En dessous, le prix de réserve du vendeur devient strictement inférieur à celui de l’acheteur.

Si l’acheteur connaît $q$, il recalcule à son tour le gain espéré et la pénalité de variance. Son seuil devient

$$
p_a^{\max}(q)=60q-36q(1-q)
$$

La différence est

$$
p_v^{\min}(q)-p_a^{\max}(q)=72q(1-q)
$$

Elle est strictement positive pour $0<q<1$. **L’accord sur une loterie risquée suppose ici des croyances différentes.** Avec une issue certaine, les deux seuils coïncident à zéro pour $q=0$ et à 60 pour $q=1$. Dans ce dernier cas, le prix dépasse la richesse initiale de 40 cigarettes de l’acheteur.

> [!PIEGE]
> La variance dépend de la probabilité du versement. La valeur 500 est propre au dé équilibré. Le seuil de 5 à l’achat reste pertinent uniquement si le client continue d’évaluer le billet avec cette probabilité.

### Q2.3.1

> [!INDICATION]
> Évaluez l’utilité de chacune des deux richesses finales du vendeur, puis moyennez ces utilités en utilisant les probabilités de la loterie initiale.

> [!INDICATION]
> Pour trouver le prix d’indifférence, factorisez l’exponentielle qui contient la richesse certaine. Prenez garde au signe de cette expression lors de la comparaison.

#### Solution

Sans vente, le vendeur conserve 60 cigarettes et son utilité certaine est $-e^{-60\delta}$. S’il vend, sa richesse finale est $60+p_v-G$. Avec $q$ pour probabilité générale du versement, l’espérance d’utilité vaut

$$
EU_v(p_v)=-e^{-\delta(60+p_v)}(1-q+qe^{60\delta})
$$

Comme $-e^{-60\delta}$ est négatif, diviser par ce facteur inverse l’inégalité d’acceptation.

$$
e^{-\delta p_v}(1-q+qe^{60\delta})\le 1
$$

Le logarithme est croissant. Après l’avoir appliqué, on isole $p_v$ en utilisant $\delta>0$. Pour le dé équilibré, $q=1/6$, et le seuil vaut

$$
\boxed{p_v^{\min}=\frac{1}{\delta}\ln\!\left(\frac{5+e^{60\delta}}6\right)}
$$

> [!METHODE]
> Avec $u(w)=-e^{-\delta w}$, l’aversion absolue au risque est constante. Le rapport $-u''(w)/u'(w)$ vaut $\delta$. Dans les deux options d’un même agent, la richesse initiale apparaît dans un facteur commun. Ce facteur disparaît de l’égalité qui détermine le prix de réserve.

### Q2.3.2

> [!INDICATION]
> Écrivez les richesses de l’acheteur avec la nouvelle dotation initiale. Identifiez le signe du prix et celui du gain dans l’exponentielle.

> [!INDICATION]
> Comparez à l’utilité des 60 certaines, puis utilisez le logarithme pour isoler le prix.

#### Solution

L’acheteur conserve 60 cigarettes s’il s’abstient. S’il achète, il en possède $60-p_a$ en cas d’échec et $120-p_a$ en cas de succès. En notant $q$ la probabilité du gain, on a

$$
EU_a(p_a)=-e^{-\delta(60-p_a)}(1-q+qe^{-60\delta})
$$

Il faut que ce score soit au moins égal à $-e^{-60\delta}$. Après division par le facteur négatif, on obtient

$$
e^{\delta p_a}(1-q+qe^{-60\delta})\le 1
$$

On applique le logarithme et on isole $p_a$. Pour $q=1/6$, il vient

$$
\boxed{p_a^{\max}=-\frac{1}{\delta}\ln\!\left(\frac{5+e^{-60\delta}}6\right)}
$$

Ce seuil est positif, puisque l’argument du logarithme est inférieur à un. La fonction $u$ est strictement concave. Au prix de 10, chaque agent subirait une variation de richesse aléatoire de moyenne nulle. Son espérance d’utilité serait donc inférieure à l’utilité de sa richesse certaine. **Le seuil du vendeur est donc supérieur à 10 cigarettes et celui de l’acheteur est inférieur à 10.** Quand $\delta$ tend vers zéro, les deux seuils tendent vers 10, comme on le vérifie en développant le logarithme au premier ordre.

> [!PIEGE]
> En espérance d’utilité, calculez l’utilité dans chaque état avant de pondérer. Appliquer $u$ à la richesse espérée donne l’utilité d’un montant certain.

## Bilan

- **Demandes et préférences.** Pour comparer deux représentations de l’utilité, chercher une transformation croissante ou exhiber un couple de paniers dont le classement change. Pour calculer des demandes, vérifier l’intérieur, saturer le budget et interpréter les conditions du premier ordre.
- **Indivisibilités et coins.** Repartir du domaine admissible. Dans la Cobb-Douglas entière, fixer une quantité et calculer la plus grande quantité abordable de l’autre bien. Dans la CES, contrôler la courbure et comparer le coût ou l’utilité aux coins lorsque la tangence peut donner un autre type d’extremum.
- **Dualité.** L’utilité indirecte résout l’égalité entre budget et dépense minimale. L’introduire dans la demande hicksienne redonne la demande marshallienne. Vérifier le budget et l’utilité cible fournit deux contrôles de calcul.
- **Prix de réserve.** Écrire les richesses finales avec le bon signe pour chaque transfert. Comparer à l’option certaine et vérifier les éventuelles contraintes d’achat. Pour qu’un prix rende l’échange possible, le prix minimal du vendeur doit être inférieur ou égal au prix maximal de l’acheteur, calculés avec leurs préférences et leurs probabilités respectives.
