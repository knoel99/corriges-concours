# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans document ni calculatrice, comporte deux parties. La première traite du choix du consommateur avec des préférences Cobb-Douglas puis CES. La seconde compare trois critères d’évaluation d’une même loterie. Les prix, revenus et richesses sont exprimés en cigarettes.

## 1ère partie — Théorie du consommateur

Les quantités $x$ et $y$ désignent les bouteilles de whisky et les boîtes de caviar. Leurs prix unitaires sont respectivement de 80 et 200 cigarettes. Le budget initial est de 1 000 cigarettes.

### Q1.1.1

#### Solution

Pour $\alpha=\beta=1/2$, l’utilité est la moyenne géométrique de $x$ et de $y$. Les biens jouent un rôle symétrique dans les préférences. Une même hausse proportionnelle de l’un ou de l’autre, l’autre quantité étant fixée, produit la même hausse proportionnelle de l’indice d’utilité. À l’optimum, **chaque bien reçoit la moitié du budget**. Les quantités achetées sont donc égales si les deux prix sont égaux.

### Q1.1.2

#### Solution

**Les deux exposants peuvent valoir $3/2$.** Si $u_0(x,y)=x^{1/2}y^{1/2}$, la nouvelle fonction vaut $u_0(x,y)^3$. La fonction cube est strictement croissante et conserve le classement de tous les paniers.

La somme des exposants peut donc valoir 3. La normaliser à 1 est un choix de représentation. Les utilités marginales, décroissantes avec les exposants $1/2$, deviennent croissantes avec les exposants $3/2$.

### Q1.1.3

#### Solution

Les paniers $(4,1)$ et $(1,4)$ donnent chacun une utilité de 2 avec les exposants $1/2$.

Avec $\alpha=1/4$ et $\beta=1/3$, leurs utilités sont respectivement $4^{1/4}$ et $4^{1/3}$. Comme $4^{1/3}>4^{1/4}$, **l’indifférence disparaît et les préférences diffèrent**.

### Q1.1.4

#### Solution

Pour des prix et un revenu strictement positifs, le consommateur maximise $x^\alpha y^\beta$ parmi les paniers $x,y\ge 0$ de dépense au plus égale à $R$. Un panier abordable contenant les deux biens donne une utilité strictement positive, tandis qu’un panier sur un axe donne zéro. L’optimum est donc intérieur au quadrant et épuise le budget puisque l’utilité est croissante en chaque quantité dans ce quadrant. Le lagrangien, avec $\lambda>0$, s’écrit

$$
\boxed{\mathcal L(x,y,\lambda)=x^\alpha y^\beta+\lambda(R-p_xx-p_yy)}
$$

### Q1.1.5

#### Solution

Le théorème de l’enveloppe, appliqué à la contrainte budgétaire, donne

$$
\boxed{\frac{\partial V}{\partial R}(p_x,p_y,R)=\lambda^*}
$$

À prix fixes, $\lambda^*$ mesure **l’utilité marginale du revenu**. Un supplément de budget d’une cigarette augmente localement l’utilité maximale d’environ $\lambda^*$ unité d’utilité, dans la représentation choisie.

### Q1.1.6

#### Solution

Les conditions du premier ordre en $x$ et en $y$ donnent

$$
\alpha x^{\alpha-1}y^\beta=\lambda p_x
$$

$$
\beta x^\alpha y^{\beta-1}=\lambda p_y
$$

En multipliant les deux équations respectivement par $x$ et $y$, puis en prenant leur rapport, on obtient

$$
\frac{p_xx}{p_yy}=\frac{\alpha}{\beta}
$$

La dépense totale vaut $R$. La stricte concavité de $\alpha\ln x+\beta\ln y$ sur le quadrant positif garantit l’unicité du maximum. Les deux demandes marshalliennes sont

$$
\boxed{x^M(p_x,p_y,R)=\frac{\alpha}{\alpha+\beta}\frac{R}{p_x}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{\beta}{\alpha+\beta}\frac{R}{p_y}}
$$

### Q1.1.7

#### Solution

En divisant chaque dépense optimale par le revenu, on trouve

$$
\boxed{\frac{p_xx^M}{R}=\frac{\alpha}{\alpha+\beta}}
$$

$$
\boxed{\frac{p_yy^M}{R}=\frac{\beta}{\alpha+\beta}}
$$

**Les parts restent constantes quand $R$ augmente.** À prix fixes, les deux quantités croissent dans la même proportion que le revenu. Cette élasticité-revenu unitaire est restrictive. La part alimentaire, par exemple, tend souvent à diminuer avec le revenu, comme le décrit la loi d’Engel.

### Q1.1.8

#### Solution

En évaluant l’utilité directe au panier marshallien, on obtient

$$
\boxed{V(p_x,p_y,R)=\left(\frac{\alpha R}{(\alpha+\beta)p_x}\right)^\alpha\left(\frac{\beta R}{(\alpha+\beta)p_y}\right)^\beta}
$$

### Q1.1.9

#### Solution

**L’utilité indirecte est ordinale.** Pour une transformation strictement croissante $f$, le maximum de $f(u)$ est atteint au même panier que celui de $u$. La fonction indirecte correspondante vérifie

$$
\widetilde V(p_x,p_y,R)=f\bigl(V(p_x,p_y,R)\bigr)
$$

Le classement des situations budgétaires selon la satisfaction maximale reste donc identique. Les différences entre valeurs d’utilité dépendent de la représentation choisie.

### Q1.1.10.1

#### Solution

Les exposants $1/2$ et $1/3$ donnent les parts $3/5$ et $2/5$. Avec des biens divisibles, les demandes sont

$$
\boxed{x^M(p_x,p_y,R)=\frac{3R}{5p_x}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{2R}{5p_y}}
$$

Aux prix de l’énoncé, elles donnent

$$
x^M=\frac{3R}{400}
$$

$$
y^M=\frac{R}{500}
$$

Pour $R=1\,000$, le panier continu est $(7{,}5\,;\,2)$.

### Q1.1.10.2

#### Solution

Avec des achats entiers, pour chaque entier $y$ de $0$ à $\lfloor R/200\rfloor$, on retient le plus grand entier $x$ abordable.

$$
x_{\max}(y)=\left\lfloor\frac{R-200y}{80}\right\rfloor
$$

Pour $y>0$, l’utilité est croissante en $x$, ce qui justifie ce choix. Pour $y=0$, elle vaut zéro quel que soit $x$. On compare les paniers retenus par le score $x_{\max}(y)^3y^2$, obtenu en élevant l’utilité à la puissance six. **Le maximum de ce score donne l’optimum entier.**

### Q1.1.10.3

#### Solution

| Boîtes $y$ | Bouteilles $x_{\max}(y)$ | Score $x_{\max}(y)^3y^2$ |
|---:|---:|---:|
| 0 | 12 | 0 |
| 1 | 10 | 1 000 |
| 2 | 7 | 1 372 |
| 3 | 5 | 1 125 |
| 4 | 2 | 128 |
| 5 | 0 | 0 |

**L’optimum est de 7 bouteilles de whisky et 2 boîtes de caviar.** Il coûte 960 cigarettes. Il reste 40 cigarettes, soit moins que le prix de l’un ou l’autre bien.

### Q1.1.10.4

#### Solution

| Boîtes $y$ | Bouteilles $x_{\max}(y)$ | Score $x_{\max}(y)^3y^2$ |
|---:|---:|---:|
| 0 | 13 | 0 |
| 1 | 10 | 1 000 |
| 2 | 8 | 2 048 |
| 3 | 5 | 1 125 |
| 4 | 3 | 432 |
| 5 | 0 | 0 |

**L’optimum est de 8 bouteilles et 2 boîtes.** La dépense vaut 1 040 cigarettes et il en reste 10.

### Q1.2.1

#### Solution

Le taux marginal de substitution $\mathrm{TMS}_{x,y}=u_x/u_y$ est la quantité de $y$ que le consommateur est disposé à céder par unité supplémentaire de $x$, à utilité constante. Avec cette orientation du TMS, l’élasticité de substitution mesure la variation relative du rapport $y/x$ pour une variation relative du TMS sur une même courbe d’indifférence.

$$
\sigma=\left.\frac{\mathrm d\ln(y/x)}{\mathrm d\ln(\mathrm{TMS}_{x,y})}\right|_{u}
$$

Pour la CES, sur le quadrant strictement positif,

$$
\mathrm{TMS}_{x,y}=\left(\frac{y}{x}\right)^{1-\rho}
$$

Dans le cas usuel $\rho<1$, avec $\rho\ne 0$, **l’élasticité est constante et vaut $1/(1-\rho)$**. Pour $\rho>1$, le même quotient logarithmique est négatif et l’optimum est en coin.

### Q1.2.2

#### Solution

Pour des prix positifs et une utilité visée $\bar u>0$, le consommateur choisit un panier dans le domaine de $u$. Son problème s’écrit

$$
\min_{u(x,y)\ge\bar u}\bigl(p_xx+p_yy\bigr)
$$

Le domaine est le quadrant des quantités non négatives si $\rho>0$, et celui des quantités strictement positives si $\rho<0$. Pour $\rho=0$, l’expression donnée est indéfinie en raison de l’exposant $1/\rho$.

Si un panier procure plus que $\bar u$, on peut réduire proportionnellement ses quantités et son coût, car $u$ est homogène de degré un. **Le panier qui minimise la dépense atteint donc exactement $\bar u$.**

### Q1.2.3

#### Solution

Pour $\rho<1$ et $\rho\ne 0$, posons $\sigma=1/(1-\rho)$ et

$$
S=p_x^{1-\sigma}+p_y^{1-\sigma}
$$

La tangence $\mathrm{TMS}_{x,y}=p_x/p_y$ donne les quantités $A p_x^{-\sigma}$ et $A p_y^{-\sigma}$, avec $A>0$. La contrainte d’utilité fixe $A=\bar u S^{-1/\rho}$, car $-\sigma\rho=1-\sigma$. On obtient

$$
\boxed{h_x(p_x,p_y,\bar u)=\bar u S^{-1/\rho}p_x^{-\sigma}}
$$

$$
\boxed{h_y(p_x,p_y,\bar u)=\bar u S^{-1/\rho}p_y^{-\sigma}}
$$

Pour vérifier le minimum global, on peut représenter les mêmes préférences par $x^\rho/\rho+y^\rho/\rho$. Cette fonction est strictement concave et, au panier calculé, son gradient est un multiple positif du vecteur des prix. L’inégalité de la tangente implique qu’un panier au moins aussi satisfaisant doit coûter au moins autant. La stricte concavité assure l’unicité.

Pour $\rho>1$, notons $t=x/(x+y)$ pour un panier qui atteint l’objectif. Élever une part à la puissance $\rho$ la réduit si elle est strictement comprise entre zéro et un. La somme $t^\rho+(1-t)^\rho$ est donc au plus égale à 1. Il s’ensuit que $u(x,y)\le x+y$, avec égalité sur les axes.

Tout panier admissible coûte donc au moins $\min(p_x,p_y)\bar u$. **Le panier hicksien achète $\bar u$ unités du bien le moins cher.** À prix égaux, les deux coins minimisent la dépense.

### Q1.2.4

#### Solution

Pour $\rho<1$ et $\rho\ne0$, la somme des dépenses hicksiennes vaut $\bar u S^{1-1/\rho}$. En posant $P=S^{1/(1-\sigma)}$ et en utilisant $1-1/\rho=1/(1-\sigma)$, il vient

$$
\boxed{E(p_x,p_y,\bar u)=\bar u P}
$$

Pour $\rho>1$, le minimum au coin donne

$$
\boxed{E(p_x,p_y,\bar u)=\bar u\min(p_x,p_y)}
$$

### Q1.2.5

#### Solution

Le niveau maximal de satisfaction est celui dont le coût minimal atteint le budget. On inverse $E(p_x,p_y,V)=R$. Pour $\rho<1$ et $\rho\ne0$,

$$
\boxed{V(p_x,p_y,R)=\frac{R}{P}}
$$

Pour $\rho>1$,

$$
\boxed{V(p_x,p_y,R)=\frac{R}{\min(p_x,p_y)}}
$$

### Q1.2.6

#### Solution

On remplace $\bar u$ par $V(p_x,p_y,R)$ dans les demandes hicksiennes. Pour $\rho<1$ et $\rho\ne0$, cela donne

$$
\boxed{x^M(p_x,p_y,R)=\frac{R p_x^{-\sigma}}{S}}
$$

$$
\boxed{y^M(p_x,p_y,R)=\frac{R p_y^{-\sigma}}{S}}
$$

Pour $\rho>1$, **tout le budget est consacré au bien le moins cher**. Si $p_x<p_y$, le panier est $(R/p_x,0)$. Si $p_y<p_x$, c’est $(0,R/p_y)$. À prix égaux, chacun de ces deux paniers est optimal.

## 2ème partie — Choix dans l’incertain

On suppose le dé équilibré sauf dans la variante de la Q2.2.7.3. Le gain brut $G$ de l’acheteur vaut 60 cigarettes avec probabilité $1/6$, et zéro avec probabilité $5/6$.

### Q2.1.1

#### Solution

$$
\mathbb{E}[G]=\frac16\times 60+\frac56\times 0
$$

**L’espérance du gain brut est de 10 cigarettes.**

### Q2.1.2

#### Solution

Le vendeur reçoit le prix $p_v$ et paie le gain $G$. Son gain net espéré est

$$
\mathbb{E}[p_v-G]=p_v-10
$$

Le prix de vente minimum pour une espérance non négative est **10 cigarettes**. Pour obtenir un profit espéré strictement positif, il faut dépasser ce prix.

### Q2.1.3

#### Solution

Le critère est adapté à un agent neutre au risque. À 10 cigarettes, il juge la vente équivalente au statu quo, alors que la richesse du vendeur peut tomber de 60 à 10 cigarettes lorsque le 6 sort. Un agent averse au risque peut exiger une compensation pour cette éventualité. Pour l’acheteur, la possibilité de franchir le seuil d’achat du whisky peut également influer sur son choix. **La seule espérance laisse de côté ces deux aspects.**

### Q2.1.4

#### Solution

Pour un prix $p$ compris entre zéro et 40, la richesse du détenu est $40-p$ en cas d’échec et $100-p$ en cas de succès. Pouvoir acheter une bouteille lorsque le 6 sort exige

$$
100-p\ge 80
$$

**Le prix maximal compatible avec cet objectif est de 20 cigarettes.** À ce prix, le gain permet tout juste de payer la bouteille. Le plafond est un prix de réserve si la préférence repose exclusivement sur la possibilité d’obtenir le whisky. Si l’acheteur juge la loterie par la seule espérance de richesse, son prix de réserve est de 10 cigarettes.

### Q2.2.1

#### Solution

La richesse finale du vendeur est $p_v$ si le 6 sort et $60+p_v$ sinon. Son espérance est

$$
\mathbb{E}[\widetilde w_v]=\frac16 p_v+\frac56(60+p_v)
$$

$$
\boxed{\mathbb{E}[\widetilde w_v]=50+p_v}
$$

### Q2.2.2

#### Solution

La richesse du vendeur s’écrit $60+p_v-G$. Ajouter une constante ou changer le signe d’une variable aléatoire conserve sa variance. Pour un gain de 60 obtenu avec probabilité $q$, sa variance est $60^2 q(1-q)$. Avec $q=1/6$, on obtient

$$
\operatorname{Var}(\widetilde w_v)=60^2\frac{1}{6}\frac{5}{6}
$$

**La variance vaut 500 cigarettes au carré, quel que soit le prix.**

### Q2.2.3

#### Solution

À espérance donnée, $k<0$ pénalise la dispersion. Il traduit une **aversion au risque** dans ce modèle. Avec $k>0$, la dispersion est valorisée, ce qui traduit un **goût pour le risque**. Avec $k=0$, le critère se réduit à l’espérance.

### Q2.2.4

#### Solution

La richesse certaine de 60 donne un score de 60. La vente est acceptable si $50+p_v+500k\ge60$, d’où

$$
p_v^{\min}=10-500k
$$

Avec $k=-0{,}05$, **le prix de réserve est de 35 cigarettes**. Un détenu disposant de 40 cigarettes peut payer ce prix, mais sa richesse en cas de succès ne serait que de 65 cigarettes. À partir de 35 cigarettes, aucun tarif ne lui permet d’atteindre le seuil de 80.

### Q2.2.5

#### Solution

Pour $k=-0{,}01$, le seuil $10-500k$ donne **un prix minimal de 15 cigarettes**. À ce prix, un acheteur doté de 40 cigarettes en a 85 lorsque le 6 sort. Les prix de 15 à 20 cigarettes sont compatibles avec l’acceptation du vendeur et avec l’objectif d’accéder au whisky en cas de succès.

### Q2.2.6

#### Solution

Pour $k=0{,}01$, le seuil $10-500k$ donne **un prix minimal de 5 cigarettes**. À ce prix, le vendeur accepte une perte espérée de 5 cigarettes parce que la dispersion accroît son score d’autant. Un détenu qui achète à ce prix disposerait de 95 cigarettes en cas de succès.

### Q2.2.7.1

#### Solution

Pour l’acheteur, la richesse finale est $40-p_a+G$. L’espérance vaut $50-p_a$ et la variance vaut 500. Avec $k=-0{,}01$, on obtient

$$
U(\widetilde w_a)=45-p_a
$$

L’acheteur compare ce score à celui de sa dotation certaine, 40. Il accepte si $p_a\le 5$. **Son prix de réserve à l’achat est de 5 cigarettes.**

### Q2.2.7.2

#### Solution

**L’échange est impossible avec le dé équilibré et les préférences supposées.** Le vendeur demande au moins 15 cigarettes et l’acheteur en offre au plus 5. L’espérance du gain est de 10, mais la prime de risque de 5 cigarettes élève le seuil du vendeur et abaisse celui de l’acheteur.

### Q2.2.7.3

#### Solution

Soit $q$ la probabilité effective d’obtenir 6. Le score du vendeur incorpore le versement espéré $60q$ et la pénalité de variance $36q(1-q)$. Son seuil est donc

$$
p_v^{\min}(q)=96q-36q^2
$$

Ce seuil est strictement croissant pour $0\le q\le 1$. Réduire la probabilité de **ne pas** obtenir 6 augmente $q$ et éloigne le vendeur de l’accord. Pour étudier l’autre lecture de la phrase, on suppose que $q$ baisse et que l’acheteur continue de croire le dé équilibré. Le prix proposé peut alors atteindre 5 cigarettes, et l’accord devient possible si

$$
96q-36q^2\le 5
$$

En retenant la racine du trinôme dans $[0,1]$, on trouve

$$
\boxed{q\le\frac{8-\sqrt{59}}{6}}
$$

La probabilité du 6 doit tomber à **environ 5,31 % au plus**. Au seuil, les deux parties sont indifférentes au prix de 5 selon leurs évaluations respectives.

Si l’acheteur connaît $q$, son prix maximal est $60q-36q(1-q)$. La différence entre les deux seuils vaut $72q(1-q)$, strictement positive dès que la loterie comporte du risque. Les cas certains se réduisent à un prix nul pour $q=0$ et à un prix de 60 pour $q=1$, au-dessus du capital de 40 de l’acheteur.

### Q2.3.1

#### Solution

Le statu quo donne l’utilité $-e^{-60\delta}$. En vendant, Madoff possède $60+p_v$ sans versement et $p_v$ s’il doit payer le gain. Pour une probabilité de versement $q$, son espérance d’utilité est

$$
EU_v(p_v)=-e^{-\delta(60+p_v)}(1-q+qe^{60\delta})
$$

Comparer cette expression à $-e^{-60\delta}$ donne la condition d’acceptation

$$
e^{-\delta p_v}(1-q+qe^{60\delta})\le 1
$$

Comme $\delta>0$, le seuil vaut $\delta^{-1}\ln(1-q+qe^{60\delta})$. Pour la loterie de référence, avec le dé équilibré, il vient

$$
\boxed{p_v^{\min}=\frac{1}{\delta}\ln\!\left(\frac{5+e^{60\delta}}{6}\right)}
$$

### Q2.3.2

#### Solution

L’acheteur dispose ici de 60 cigarettes initialement. Il possède $60-p_a$ si le gain est nul et $120-p_a$ sinon. Pour une probabilité de gain $q$, son espérance d’utilité est

$$
EU_a(p_a)=-e^{-\delta(60-p_a)}(1-q+qe^{-60\delta})
$$

La condition $EU_a(p_a)\ge -e^{-60\delta}$ équivaut à

$$
e^{\delta p_a}(1-q+qe^{-60\delta})\le 1
$$

Le prix d’achat maximal vaut $-\delta^{-1}\ln(1-q+qe^{-60\delta})$. Pour le dé équilibré, on obtient

$$
\boxed{p_a^{\max}=-\frac{1}{\delta}\ln\!\left(\frac{5+e^{-60\delta}}{6}\right)}
$$

Par stricte concavité de $u$, la loterie tarifée à son espérance de 10 cigarettes donne à chaque partie une utilité espérée inférieure à celle de sa richesse certaine. Il s’ensuit que **le seuil du vendeur dépasse 10 cigarettes et celui de l’acheteur lui est inférieur**.

## Bilan

Les préférences Cobb-Douglas conduisent à des parts budgétaires constantes. Avec des quantités entières, les optima sont $(7,2)$ et $(8,2)$, avec des reliquats de 40 et 10 cigarettes. La CES donne des demandes intérieures dans le cas convexe et des choix en coin pour $\rho>1$.

Le gain espéré de 10 cigarettes donne le prix équitable au sens de l’espérance. L’aversion au risque élève le prix de réserve du vendeur et abaisse celui de l’acheteur, sous le critère espérance-variance comme sous l’espérance d’utilité exponentielle. La baisse de la probabilité du 6 peut modifier les conditions d’échange si les deux parties évaluent la loterie à partir de probabilités différentes.
