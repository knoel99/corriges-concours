# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures, sans document ni calculatrice, comprend un problème en trois parties. La première étudie le choix du consommateur avec des préférences Cobb-Douglas, la deuxième avec des compléments parfaits. La troisième compare un équilibre concurrentiel avec bien privé, un équilibre de contributions volontaires avec bien collectif et l’optimum social. Les repères de l’énoncé figurent sous chaque numéro de question. Les prix sont supposés strictement positifs et les graphiques sont schématiques.

## Première Partie

### Q1

**I.1 — Transformation logarithmique**

#### Solution

$W$ n’est définie que pour les paniers tels que $U(x,y)>0$. Par exemple, le panier $(1,1)$ appartient au domaine de $U$ et donne une utilité nulle. Le logarithme conserve le classement sur le sous-domaine où $U$ est strictement positive. **Sur l’ensemble des paniers admissibles, $W$ ne représente donc pas le même ordre de préférence.**

### Q2

**I.2 — Transformation exponentielle**

#### Solution

$$V(x,y)=\exp\bigl(3U(x,y)\bigr)$$

La transformation $t\mapsto\exp(3t)$ est strictement croissante sur $\mathbb R$. Elle conserve les préférences strictes et les indifférences pour tous les paniers admissibles. **$V$ représente les mêmes préférences que $U$.**

### Q3

**I.3 — Équilibre graphique du consommateur**

#### Solution

La droite de budget $D$ coupe les axes en $P=(0,R/p_y)$ et $Q=(R/p_x,0)$. L’ensemble budgétaire se trouve du côté de l’origine. Une courbe d’indifférence de niveau $u$ est décroissante et strictement convexe dans le plan $(x,y)$.

$$y=e^{u/5}x^{-2/5}$$

L’utilité est croissante en chaque bien. Sur la droite de budget, elle tend vers $-\infty$ quand l’une des quantités tend vers zéro. **L’optimum est le point intérieur $A=(x^*,y^*)$ où la courbe d’indifférence la plus élevée accessible est tangente à $D$.**

$$\frac{2y^*}{5x^*}=\frac{p_x}{p_y}$$

Dans le schéma, les points représentent la courbe d’indifférence et les traits obliques la droite de budget.

```text
y
│
│    ·
│     ·
P ╲    ·
│   ╲ ╲  ·
│       ╲ ╲·╲
│            ·A·╲
│                ·╲·╲· ·
│                     ╲ ╲· · · · · ·
│                         ╲ ╲        · · · · · · ·
│                             ╲ ╲
│                                 ╲ ╲ ╲
│                                       ╲ ╲
│                                           ╲ ╲
└────────────────────────────────────────────────Q──→ x
```

### Q4

**I.4 — Demandes marshalliennes**

#### Solution

La contrainte budgétaire est saturée. L’utilité est strictement concave et l’optimum est intérieur. Les conditions du premier ordre, avec $\lambda$ comme multiplicateur du budget, sont

$$\frac{2}{x}=\lambda p_x$$

$$\frac{5}{y}=\lambda p_y$$

En multipliant respectivement par $x$ et $y$, puis en additionnant, on obtient $\lambda R=7$. Le panier déterminé satisfait le budget et donne l’unique maximum.

$$\boxed{x(p_x,p_y,R)=\frac{2R}{7p_x}}$$

$$\boxed{y(p_x,p_y,R)=\frac{5R}{7p_y}}$$

### Q5

**I.5 — Utilité indirecte**

#### Solution

On évalue $U$ au panier marshallien. On note $V_{\mathrm{ind}}$ l’utilité indirecte, notée $V(p_x,p_y,R)$ dans la question.

$$\boxed{V_{\mathrm{ind}}(p_x,p_y,R)=2\ln\!\left(\frac{2R}{7p_x}\right)+5\ln\!\left(\frac{5R}{7p_y}\right)}$$

### Q6

**I.6 — Demandes hicksiennes**

#### Solution

La minimisation de $p_x x+p_y y$ sous $U(x,y)\ge u$ impose d’atteindre exactement $u$. Toute utilité strictement supérieure permettrait de réduire $y$ et la dépense. Pour tout $u\in\mathbb R$, on minimise donc la fonction suivante sur $x>0$.

$$C(x)=p_x x+p_y e^{u/5}x^{-2/5}$$

Cette fonction est strictement convexe et tend vers $+\infty$ aux deux extrémités du domaine. La tangence entre la courbe d’indifférence et la droite d’isodépense donne

$$\frac{2h_y}{5h_x}=\frac{p_x}{p_y}$$

En remplaçant $h_y$ par $\frac{5p_x}{2p_y}h_x$ dans la contrainte d’utilité, on trouve

$$\boxed{h_x(p_x,p_y,u)=e^{u/7}\left(\frac{2p_y}{5p_x}\right)^{5/7}}$$

$$\boxed{h_y(p_x,p_y,u)=e^{u/7}\left(\frac{5p_x}{2p_y}\right)^{2/7}}$$

### Q7

**I.7 — Fonction de dépense**

#### Solution

La tangence implique $p_y h_y=(5/2)p_x h_x$. La dépense minimale s’obtient en évaluant $p_xh_x+p_yh_y$.

$$E(p_x,p_y,u)=\frac{7}{2}p_x h_x$$

$$\boxed{E(p_x,p_y,u)=7e^{u/7}\left(\frac{p_x}{2}\right)^{2/7}\left(\frac{p_y}{5}\right)^{5/7}}$$

### Q8

**I.8.1 — Hausse de prix et décomposition graphique**

#### Solution

Notons $A=(x_A,y_A)$ l’équilibre initial et $u_A=U(x_A,y_A)$. Le prix de $x$ passe à $kp_x$, avec $k>1$.

La droite $D_1$ pivote vers l’origine autour de $P=(0,R/p_y)$ et devient plus pentue que $D_0$. Les demandes marshalliennes donnent le nouvel équilibre $B$.

$$B=\left(\frac{x_A}{k},y_A\right)$$

La droite compensée $D_c$ est parallèle à $D_1$ et tangente à la courbe d’indifférence initiale en $C$. On la trace avec le revenu compensé $E(kp_x,p_y,u_A)$.

$$E(kp_x,p_y,u_A)=R k^{2/7}$$

$$C=\bigl(x_A k^{-5/7},y_A k^{2/7}\bigr)$$

Ainsi, $C$ est entre $B$ et $A$ en abscisse et au-dessus d’eux.

Le schéma repère les trois droites par `0`, `1` et `c`, avec $T$ l’ordonnée à l’origine de $D_c$. Les points figurent la courbe d’indifférence de $A$ et les deux-points celle de $B$.

```text
y
│
T
│ : ·
│  c
P0
│ 1 0 c·
│      0 C
│    1    0  ·
│      B1   c0A 0
│          :   c   0  ·
│          1  :       0  ·  ·  ·
│                :c :  : 0        ·  ·  ·  ·  ·
│             1      c    : 0: 0:  :  :
│                1                0      :  :  :
│                       c            0
│                   1                   0  0
│                      1   c                  0
└───────────────────────1─────c──────────────────0──→ x
```

| Passage | Effet | Quantité de $x$ | Quantité de $y$ |
|---|---|---|---|
| $A\to C$ | Substitution à utilité constante | Diminue | Augmente |
| $C\to B$ | Revenu aux nouveaux prix | Diminue | Diminue |
| $A\to B$ | Effet total à revenu nominal constant | Diminue | Reste constante |

**Pour $y$, les deux effets se compensent exactement.** À quantité de $y$ inchangée, la baisse de $x$ réduit l’utilité. Le panier $B$ se trouve donc sur une courbe d’indifférence située en dessous de celle de $A$.

### Q9

**I.8.2 — Équations de Slutsky et calcul des effets**

#### Solution

La dérivée marshallienne mesure l’effet total à revenu nominal constant. La dérivée hicksienne mesure l’effet de substitution à utilité constante.

La perte de pouvoir d’achat due à une hausse infinitésimale de $p_x$ est mesurée par la dépense supplémentaire nécessaire pour continuer à acheter la quantité initiale de $x$. Le terme de revenu est $-x\,\partial x/\partial R$ pour le premier bien et $-x\,\partial y/\partial R$ pour le second.

On dérive les demandes hicksiennes à $u$ fixé, puis on les évalue à $u_0=V_{\mathrm{ind}}(p_x,p_y,R)$. À ce niveau d’utilité, $h_x=x$ et $h_y=y$.

$$\frac{\partial h_x}{\partial p_x}(p_x,p_y,u_0)=-\frac{5x}{7p_x}$$

$$\frac{\partial h_y}{\partial p_x}(p_x,p_y,u_0)=\frac{2y}{7p_x}$$

Les dérivées marshalliennes par rapport à $R$ sont respectivement $2/(7p_x)$ et $5/(7p_y)$. On obtient les effets suivants par unité de variation de $p_x$.

| Bien | Substitution | Revenu | Total |
|---|---:|---:|---:|
| $x$ | $-\dfrac{10R}{49p_x^2}$ | $-\dfrac{4R}{49p_x^2}$ | $-\dfrac{2R}{7p_x^2}$ |
| $y$ | $\dfrac{10R}{49p_xp_y}$ | $-\dfrac{10R}{49p_xp_y}$ | $0$ |

Les deux biens sont normaux. La perte de pouvoir d’achat réduit les deux demandes et renforce, pour $x$, la baisse due à la substitution.

### Q10

**I.8.3 — Substituabilité et complémentarité**

#### Solution

À utilité constante, la demande de $y$ augmente avec $p_x$, comme le montre la dérivée hicksienne calculée à la question précédente. Dans l’autre sens, la demande $h_x$ augmente avec $p_y$.

$$\frac{\partial h_x}{\partial p_y}=\frac{5h_x}{7p_y}$$

**Les deux biens sont des substituts nets au sens de Hicks.** À revenu nominal fixé, chaque demande marshallienne est indépendante du prix de l’autre bien.

$$\frac{\partial y}{\partial p_x}=0$$

$$\frac{\partial x}{\partial p_y}=0$$

**Les biens sont indépendants au sens des effets-prix croisés marshalliens.** Pour une variation du prix de l’autre bien, l’effet de revenu annule l’effet de substitution.

## Deuxième Partie

### Q11

**II.1 — Équilibre avec des compléments parfaits**

#### Solution

Pour atteindre le niveau $u>0$, les quantités minimales des deux biens sont respectivement $u/2$ et $u/5$. Leur coût est $u(p_x/2+p_y/5)$, au sommet de la courbe d’indifférence en L.

Le niveau le plus élevé compatible avec $R$ est celui pour lequel cette dépense minimale épuise le budget. **L’équilibre $A=(x^*,y^*)$ est l’intersection de la droite de budget et de la droite des sommets.**

$$2x^*=5y^*$$

$$p_x x^*+p_y y^*=R$$

La droite des sommets $y=2x/5$ est figurée en points et la courbe d’indifférence en tirets. La droite de budget coupe l’axe des ordonnées en $P$, à la hauteur $R/p_y$. Elle coupe l’axe des abscisses en $Q$, à la distance $R/p_x$ de l’origine.

```text
y
│                    ┆
P                    ┆                    ·
│ ╲ ╲                ┆                 ·
│     ╲ ╲            ┆              ·
│         ╲ ╲        ┆        ·  ·
│             ╲ ╲    ┆     ·
│                 ╲ ╲A┄┄·┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄
│                 ·  ·╲ ╲
│              ·          ╲ ╲
│           ·                 ╲ ╲
│     ·  ·                        ╲ ╲
│  ·                                  ╲ ╲
└──────────────────────────────────────────Q───→ x
```

### Q12

**II.2 — Demandes marshalliennes et hicksiennes**

#### Solution

On peut obtenir les deux types de demandes par les contraintes. Au sommet du L, la fonction d’utilité n’est pas différentiable. Pour les demandes marshalliennes, on résout les deux équations de la question II.1. Notons $D=5p_x+2p_y$.

$$\boxed{x(p_x,p_y,R)=\frac{5R}{D}}$$

$$\boxed{y(p_x,p_y,R)=\frac{2R}{D}}$$

À utilité fixée $u>0$, les contraintes sont $x\ge u/2$ et $y\ge u/5$. Comme les prix sont positifs, la dépense est minimale lorsque les deux bornes sont atteintes.

$$\boxed{h_x(p_x,p_y,u)=\frac{u}{2}}$$

$$\boxed{h_y(p_x,p_y,u)=\frac{u}{5}}$$

Pour $u\le 0$, avec le domaine strictement positif de l’énoncé, l’infimum de la dépense est nul et n’est pas atteint.

### Q13

**II.3 — Effet d’une hausse du prix de $x$**

#### Solution

La droite de budget pivote autour de $P=(0,R/p_y)$ et sa pente devient plus forte en valeur absolue. Elle coupe la droite des sommets plus près de l’origine. **Le panier $B$ contient moins de chacun des biens et respecte les mêmes proportions que le panier initial $A$.**

La droite compensée $D_c$ est parallèle à la nouvelle droite de budget et passe par $A$, qui est toujours le panier de dépense minimale pour l’utilité initiale.

Le schéma repère le budget initial par `0`, le nouveau budget par `1` et le budget compensé par `c`. $T$ est l’intersection de $D_c$ avec l’axe des ordonnées. Les courbes d’indifférence en L ont leurs sommets en $A$ et $B$, sur la droite des sommets figurée en points.

```text
y
│             ¦       ┆
T             ¦       ┆
│  c          ¦       ┆
│             ¦       ┆
│     c       ¦       ┆
│        c    ¦       ┆
P             ¦       ┆                    ·
│01 0       c ¦       ┆                 ·
│      0      ¦       ┆              ·
│    1    0   ¦c      ┆           ·
│            0¦   c   ┆     ·  ·
│       1     ¦ 0  0  ┆  ·
│          1  ¦      cA┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄
│             ¦    ·    c0
│             B-·-----------0------------------
│         ·  ·             c   0
│      ·         1                0  0
│   ·               1         c         0
└─────────────────────1─────────c──────────0───→ x
```

Les dérivées des demandes marshalliennes à revenu et prix de $y$ fixés sont

$$\boxed{\frac{\partial x}{\partial p_x}=-\frac{25R}{D^2}}$$

$$\boxed{\frac{\partial y}{\partial p_x}=-\frac{10R}{D^2}}$$

Les demandes hicksiennes sont indépendantes des prix. **L’effet de substitution est nul et toute la baisse des deux quantités provient de l’effet de revenu.**

## Troisième Partie

### Q14

**III.1.1 — Équilibre général avec bien privé**

#### Solution

Le partage du revenu entre les deux biens reprend le résultat de I.4. Pour le consommateur $i$,

$$x_i(p_x,p_y,R_i)=\frac{2R_i}{7p_x}$$

$$y_i(p_x,p_y,R_i)=\frac{5R_i}{7p_y}$$

Avec $X=Y^2$, la firme maximise $p_yY-p_xY^2$ pour $Y\ge 0$. L’objectif est strictement concave. L’optimum vérifie $p_y=2p_xY$. L’offre, la demande de facteur et le profit maximal sont donc

$$Y(p_x,p_y)=\frac{p_y}{2p_x}$$

$$X(p_x,p_y)=\frac{p_y^2}{4p_x^2}$$

$$\pi(p_x,p_y)=\frac{p_y^2}{4p_x}$$

La dotation de chacun vaut $14p_x$ et la part de profit vaut $\pi/N$.

$$R_i=14p_x+\frac{\pi}{N}$$

Avec $p_x=1$, l’égalité entre demande totale et offre sur le marché du bien $y$ s’écrit

$$\frac{5N}{7p_y}\left(14+\frac{p_y^2}{4N}\right)=\frac{p_y}{2}$$

D’où $70N=9p_y^2/4$. Le prix positif et les quantités d’équilibre sont

$$\boxed{p_y^*=\frac{2\sqrt{70N}}{3}}$$

$$\boxed{Y^*=\frac{\sqrt{70N}}{3}}$$

$$\boxed{X^*=\frac{70N}{9}}$$

$$\boxed{x_i^*=\frac{56}{9}}$$

$$\boxed{y_i^*=\frac{\sqrt{70}}{3\sqrt N}}$$

En numéraire $x$, le profit vaut $\pi^*=70N/9$ et le revenu individuel vaut $R_i^*=196/9$. Le marché du bien $x$ est également en équilibre.

$$Nx_i^*+X^*=14N$$

### Q15

**III.1.2 — Variation de l’équilibre privé avec $N$**

#### Solution

Le prix relatif du bien $y$ et sa production totale augmentent comme $\sqrt N$. La quantité de facteur utilisée, la consommation totale de $x$ par les ménages et le profit total augmentent proportionnellement à $N$. Le prix de $x$ est fixé par le choix du numéraire.

Le revenu de chaque ménage, sa part de profit et sa consommation de $x$ sont constants. **Sa consommation de bien $y$ diminue comme $1/\sqrt N$.** Son utilité diminue donc avec $N$.

### Q16

**III.1.3 — Explication économique**

#### Solution

À l’équilibre, la firme utilise une quantité de bien $x$ constante par habitant. La hausse de la population multiplie donc l’input total dans la même proportion, tandis que le rendement marginal de cet input décroît avec la technologie $Y=\sqrt X$. **La production de $y$ croît moins vite que le nombre de consommateurs entre lesquels elle est répartie.**

La hausse du coût marginal $2Y$ en unités de $x$ se traduit par une hausse de $p_y$ à l’équilibre. Chaque ménage consacre une dépense constante à $y$, ce qui réduit la quantité qu’il achète.

### Q17

**III.2.1 — Équilibre de contributions volontaires**

#### Solution

Notons $c_i=\bar x_i$ la contribution individuelle, $S_i=\sum_{j\ne i}c_j$ les contributions des autres et $X=\sum_i c_i$ la contribution totale. À $S_i$ fixé, chaque consommateur choisit sa contribution dans $[0,14[$ pour maximiser

$$F_i(c_i)=2\ln(14-c_i)+\frac{5}{2}\ln(c_i+S_i)$$

L’objectif est strictement concave lorsque la production est positive. À l’équilibre, au moins un individu contribue, car une contribution positive donne une utilité finie quand les autres ne contribuent pas. Pour un contributeur, la condition du premier ordre est

$$\frac{2}{14-c_i}=\frac{5}{2X}$$

Elle implique $X<35/2$. Pour un individu de contribution nulle, le gain marginal d’une contribution serait alors $5/(2X)-2/14>0$. Tous les individus contribuent et, d’après la condition du premier ordre, leurs contributions sont égales.

En posant $X=Nc$ avec $c$ la contribution commune, on obtient $(4N+5)c=70$. La contribution ainsi obtenue est intérieure et maximise l’utilité de chacun à contributions des autres données.

$$\boxed{c^{\mathrm{vol}}=\frac{70}{4N+5}}$$

$$\boxed{x_i^{\mathrm{vol}}=\frac{56N}{4N+5}}$$

$$\boxed{\bar y^{\mathrm{vol}}=\sqrt{\frac{70N}{4N+5}}}$$

### Q18

**III.2.2 — Efficacité de l’équilibre volontaire**

#### Solution

Partons de la contribution commune $c=c^{\mathrm{vol}}$ et augmentons simultanément toutes les contributions d’un même petit montant $\varepsilon>0$. Ce changement est réalisable pour $\varepsilon<14-c$. Pour chacun, l’utilité le long de ce changement vaut

$$G(\varepsilon)=2\ln(14-c-\varepsilon)+\frac{5}{2}\ln\bigl(N(c+\varepsilon)\bigr)$$

La condition individuelle de III.2.1 permet de remplacer $2/(14-c)$ par $5/(2Nc)$. On obtient

$$G'(0)=\frac{5(N-1)}{2Nc}$$

**Pour $N\ge 2$, cette dérivée est positive. Une hausse commune suffisamment faible améliore strictement l’utilité de chacun et établit l’inefficacité de l’équilibre volontaire au sens de Pareto.** Chaque contributeur tient compte de son propre gain lié à la production collective, alors que sa contribution bénéficie à tous.

### Q19

**III.2.3 — Variation de l’équilibre volontaire avec $N$**

#### Solution

La contribution individuelle diminue vers zéro et la consommation individuelle de $x$ augmente vers 14. La contribution totale vérifie

$$X^{\mathrm{vol}}=\frac{70}{4+5/N}$$

Elle augmente et tend vers $35/2$. **La quantité de bien collectif dont bénéficie chaque consommateur augmente vers $\sqrt{35/2}$.** Il s’agit de la production totale, accessible à chacun. L’utilité individuelle augmente avec $N$, puisque les deux quantités consommées augmentent.

### Q20

**III.3.1 — Optimum social avec bien collectif**

#### Solution

En utilisant $\bar y=\sqrt X$, le gouvernement maximise la fonction suivante sous $\sum_i x_i+X=14N$.

$$W_{\mathrm{soc}}=2\sum_i\ln x_i+\frac{5N}{2}\ln X$$

Pour $X$ donné, la stricte concavité du logarithme implique que le maximum est atteint lorsque tous les $x_i$ sont égaux à $14-X/N$. Le problème se ramène donc à maximiser

$$F(X)=2N\ln(14-X/N)+\frac{5N}{2}\ln X$$

sur $0<X<14N$. La fonction est strictement concave et tend vers $-\infty$ aux deux bornes. La condition du premier ordre s’écrit

$$\frac{5N}{2X}=\frac{2}{14-X/N}$$

On en déduit $9X=70N$, d’où

$$\boxed{X^*=\frac{70N}{9}}$$

$$\boxed{x_i^*=\frac{56}{9}}$$

$$\boxed{\bar y^*=\frac{\sqrt{70N}}{3}}$$

### Q21

**III.3.2 — Écart entre production volontaire et optimale**

#### Solution

$$\boxed{\bar y^*-\bar y^{\mathrm{vol}}=\sqrt{70N}\left(\frac{1}{3}-\frac{1}{\sqrt{4N+5}}\right)}$$

Pour $N\ge 2$, les deux facteurs du membre de droite sont positifs et strictement croissants avec $N$. Le second tend vers $1/3$. **L’écart augmente strictement et diverge.** Le rapport des productions vaut

$$\frac{\bar y^{\mathrm{vol}}}{\bar y^*}=\frac{3}{\sqrt{4N+5}}$$

Ce rapport tend vers zéro. La sous-production du bien collectif s’accentue donc à la fois en quantité et en proportion de l’optimum.

## Bilan

Les préférences Cobb-Douglas donnent des parts budgétaires fixes et une substitution compensée que l’effet de revenu annule pour la demande croisée. Avec des compléments parfaits, les proportions sont fixes et l’effet de substitution est nul. Dans l’économie avec bien collectif, chaque contributeur bénéficie d’une production commune et ignore le bénéfice de sa contribution pour les autres. L’écart avec la production socialement optimale croît avec le nombre de consommateurs.
