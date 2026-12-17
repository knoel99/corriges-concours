# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

La composition C1991 de la filière D2, option I, est commune à la banque ENS Paris-Saclay et ENSAI. Elle dure quatre heures, sans document ni calculatrice. Les 21 questions et sous-questions sont traitées dans l’ordre, avec leur repère d’origine sous le numéro de corrigé. Les prix sont supposés strictement positifs.

- La première partie étudie les préférences Cobb-Douglas. Les demandes ordinaires et compensées préparent l’analyse d’une hausse de prix.
- La deuxième reprend la même démarche avec des compléments parfaits. La difficulté est de trouver l’optimum au coude de la courbe d’indifférence.
- La troisième passe d’un marché de bien privé à un jeu de contributions volontaires pour un bien collectif, puis au calcul de l’optimum social. Le rôle de $N$ change d’un modèle à l’autre.

On peut prévoir 1 h 25 pour la première partie, 40 min pour la deuxième, 1 h 35 pour la troisième et 20 min pour la relecture. Les demandes de la question I.4 servent à plusieurs reprises. Pour les quatre graphiques, placez d’abord les intersections avec les axes et les paniers remarquables. Les schémas du guide sont qualitatifs.

## Première Partie

**Rappel de cours.** Un indice d’utilité sert à classer les paniers. Toute transformation strictement croissante définie sur l’ensemble de ses valeurs conserve ce classement. Au choix optimal intérieur, le taux marginal de substitution est le nombre d’unités de $y$ auxquelles le consommateur renonce pour obtenir une unité supplémentaire de $x$ au même niveau de satisfaction. Il est égal au rapport des prix.

La demande marshallienne fixe le revenu et les prix. La demande hicksienne fixe les prix et une utilité cible. Pour étudier un effet de prix, il faut préciser laquelle de ces grandeurs est maintenue constante.

### Q1

**I.1 — Transformation logarithmique**

> [!INDICATION]
> Vérifiez le domaine de définition du logarithme extérieur. Testez un panier admissible facile à évaluer.

#### Solution

$W$ n’est définie que pour les paniers tels que $U(x,y)>0$. Par exemple, le panier $(1,1)$ appartient au domaine de $U$ et donne une utilité nulle. Le logarithme conserve le classement sur le sous-domaine où $U$ est strictement positive. **Sur l’ensemble des paniers admissibles, $W$ ne représente donc pas le même ordre de préférence.**

> [!PIEGE]
> Pour appliquer le résultat sur les transformations ordinales, vérifiez à la fois la croissance de la transformation et son domaine. Ici, chaque logarithme qui entre dans $U$ est défini pour les quantités autorisées. Le logarithme de leur somme pondérée peut poser un problème supplémentaire.

### Q2

**I.2 — Transformation exponentielle**

> [!INDICATION]
> Prenez le logarithme du produit et comparez les coefficients de $\ln x$ et de $\ln y$ à ceux de $U$.

#### Solution

$$V(x,y)=\exp\bigl(3U(x,y)\bigr)$$

La transformation $t\mapsto\exp(3t)$ est strictement croissante sur $\mathbb R$. Elle conserve les préférences strictes et les indifférences pour tous les paniers admissibles. **$V$ représente les mêmes préférences que $U$.**

Pour retrouver la transformation, on peut partir de l’égalité suivante, valable puisque $V$ est strictement positive.

$$\ln V(x,y)=6\ln x+15\ln y$$

Diviser cette expression par 3 donne le même indice numérique que $U$. Une transformation ordinale peut changer le niveau d’utilité et les utilités marginales tout en conservant tous les paniers optimaux.

### Q3

**I.3 — Équilibre graphique du consommateur**

> [!INDICATION]
> Trouvez les deux intersections de la droite de budget avec les axes. Dans quel sens faut-il déplacer une courbe d’indifférence pour augmenter l’utilité ?

> [!INDICATION]
> Dérivez l’expression de $y$ en fonction de $x$ à utilité constante, puis comparez la pente obtenue à celle du budget.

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

Pour vérifier la pente du tracé, une variation tangentielle à la courbe d’indifférence satisfait

$$U_x\,dx+U_y\,dy=0$$

La pente de la courbe est donc l’opposé du rapport $U_x/U_y$. Les intersections $P$ et $Q$ restent des repères de construction alors que les paniers du domaine sont strictement à l’intérieur du quadrant. Pour hiérarchiser les courbes, fixez une abscisse et comparez leurs ordonnées. La courbe la plus haute à cette abscisse correspond à l’utilité la plus élevée.

### Q4

**I.4 — Demandes marshalliennes**

> [!INDICATION]
> Écrivez les deux conditions du premier ordre avec un seul multiplicateur.

> [!INDICATION]
> Multipliez chaque condition par la quantité correspondante avant d’utiliser le budget.

#### Solution

La contrainte budgétaire est saturée. L’utilité est strictement concave et l’optimum est intérieur. Les conditions du premier ordre, avec $\lambda$ comme multiplicateur du budget, sont

$$\frac{2}{x}=\lambda p_x$$

$$\frac{5}{y}=\lambda p_y$$

En multipliant respectivement par $x$ et $y$, puis en additionnant, on obtient $\lambda R=7$. Le panier déterminé satisfait le budget et donne l’unique maximum.

$$\boxed{x(p_x,p_y,R)=\frac{2R}{7p_x}}$$

$$\boxed{y(p_x,p_y,R)=\frac{5R}{7p_y}}$$

> [!METHODE]
> Avec une somme de logarithmes pondérés, multiplier chaque condition du premier ordre par la quantité correspondante fait apparaître la dépense sur ce bien. Diviser la condition ainsi obtenue par l’équation du budget donne la part de dépense. Elle reste fixe lorsque le prix ou le revenu varie.

### Q5

**I.5 — Utilité indirecte**

> [!INDICATION]
> Le résultat demandé est une valeur maximale. Réutilisez les choix optimaux de I.4 dans l’indice $U$ donné par l’énoncé.

#### Solution

On évalue $U$ au panier marshallien. On note $V_{\mathrm{ind}}$ l’utilité indirecte, notée $V(p_x,p_y,R)$ dans la question.

$$\boxed{V_{\mathrm{ind}}(p_x,p_y,R)=2\ln\!\left(\frac{2R}{7p_x}\right)+5\ln\!\left(\frac{5R}{7p_y}\right)}$$

**Rappel sur l’homogénéité.** Si les prix et le revenu sont tous multipliés par un facteur $t>0$, la contrainte définit le même ensemble budgétaire. L’utilité indirecte est homogène de degré zéro par rapport à l’ensemble de ces variables.

$$V_{\mathrm{ind}}(tp_x,tp_y,tR)=V_{\mathrm{ind}}(p_x,p_y,R)$$

### Q6

**I.6 — Demandes hicksiennes**

> [!INDICATION]
> Si le panier atteint une utilité supérieure à la cible, peut-on encore diminuer son coût ?

> [!INDICATION]
> Exprimez $y$ en fonction de $x$ sur la courbe d’indifférence cible, puis cherchez le minimum du coût le long de cette courbe.

#### Solution

La minimisation de $p_x x+p_y y$ sous $U(x,y)\ge u$ impose d’atteindre exactement $u$. Toute utilité strictement supérieure permettrait de réduire $y$ et la dépense. Pour tout $u\in\mathbb R$, on minimise donc la fonction suivante sur $x>0$.

$$C(x)=p_x x+p_y e^{u/5}x^{-2/5}$$

Cette fonction est strictement convexe et tend vers $+\infty$ aux deux extrémités du domaine. La tangence entre la courbe d’indifférence et la droite d’isodépense donne

$$\frac{2h_y}{5h_x}=\frac{p_x}{p_y}$$

En remplaçant $h_y$ par $\frac{5p_x}{2p_y}h_x$ dans la contrainte d’utilité, on trouve

$$\boxed{h_x(p_x,p_y,u)=e^{u/7}\left(\frac{2p_y}{5p_x}\right)^{5/7}}$$

$$\boxed{h_y(p_x,p_y,u)=e^{u/7}\left(\frac{5p_x}{2p_y}\right)^{2/7}}$$

On peut faire l’élimination en prenant les logarithmes. Le rapport des quantités vient de la condition de tangence et la contrainte d’utilité fournit l’échelle du panier. Pour la quantité de $x$, la substitution donne

$$u=7\ln h_x+5\ln\!\left(\frac{5p_x}{2p_y}\right)$$

C’est la raison pour laquelle les deux demandes ont le même facteur $e^{u/7}$. Vérifiez que chacune est inchangée si l’on multiplie les deux prix par le même facteur. Le prix relatif, qui fixe la pente de la droite d’isodépense, reste alors inchangé.

### Q7

**I.7 — Fonction de dépense**

> [!INDICATION]
> Exprimez le coût du panier compensé et utilisez le rapport des dépenses sur les deux biens, donné par la tangence.

#### Solution

La tangence implique $p_y h_y=(5/2)p_x h_x$. La dépense minimale s’obtient en évaluant $p_xh_x+p_yh_y$.

$$E(p_x,p_y,u)=\frac{7}{2}p_x h_x$$

$$\boxed{E(p_x,p_y,u)=7e^{u/7}\left(\frac{p_x}{2}\right)^{2/7}\left(\frac{p_y}{5}\right)^{5/7}}$$

La dépense est homogène de degré un par rapport aux prix. À utilité donnée, multiplier les deux prix par un même facteur laisse le panier compensé inchangé et multiplie son coût par ce facteur. On peut aussi vérifier la relation de dualité suivante en remplaçant $u$ par l’utilité indirecte de I.5.

$$E\bigl(p_x,p_y,V_{\mathrm{ind}}(p_x,p_y,R)\bigr)=R$$

Cette identité traduit le fait que le budget initial est précisément la dépense minimale nécessaire pour atteindre le niveau qu’il permet de maximiser.

### Q8

**I.8.1 — Hausse de prix et décomposition graphique**

> [!INDICATION]
> Commencez par le changement de pente du budget. Utilisez ensuite les parts de dépense pour placer le nouvel équilibre par rapport au premier.

> [!INDICATION]
> Pour isoler l’effet de substitution, fixez la courbe d’indifférence à atteindre et utilisez le nouveau rapport de prix.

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

> [!PIEGE]
> Pour une variation finie, la compensation de Hicks fixe l’utilité initiale. On déplace la droite parallèle au nouveau budget jusqu’au premier contact avec la courbe initiale. La parallèle qui rend exactement accessible l’ancien panier donnerait la compensation de Slutsky au sens du panier initial. Les deux compensations coïncident au premier ordre, ce qui permet le passage aux dérivées de I.8.2.

### Q9

**I.8.2 — Équations de Slutsky et calcul des effets**

> [!INDICATION]
> Repérez la variable fixée dans chaque dérivée. Laissez $u$ constant jusqu’à la fin du calcul des dérivées hicksiennes.

> [!INDICATION]
> Pour le terme de revenu, calculez les dérivées en $R$, puis valorisez la hausse de prix en utilisant la quantité initiale du bien qui se renchérit.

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

On peut retrouver les termes par la dualité. Notons $d$ la demande marshallienne de l’un des deux biens et $h$ sa demande compensée. Au revenu $E(p_x,p_y,u)$, les deux paniers coïncident.

$$h(p_x,p_y,u)=d\bigl(p_x,p_y,E(p_x,p_y,u)\bigr)$$

La formule de I.7 donne $\partial E/\partial p_x=2E/(7p_x)$, ce qui correspond à $h_x$. En dérivant la composition, on obtient

$$\frac{\partial h}{\partial p_x}=\frac{\partial d}{\partial p_x}+\frac{\partial d}{\partial R}h_x$$

Les dérivées de $d$ sont prises au revenu compensé. Au point initial, ce revenu vaut $R$, ce qui redonne les équations demandées.

### Q10

**I.8.3 — Substituabilité et complémentarité**

> [!INDICATION]
> Pour classer les biens, comparez les deux signes de l’effet sur $y$ d’une hausse de $p_x$, selon que l’utilité ou le revenu est fixé. Faites aussi le test en inversant les rôles des deux biens.

#### Solution

À utilité constante, la demande de $y$ augmente avec $p_x$, comme le montre la dérivée hicksienne calculée à la question précédente. Dans l’autre sens, la demande $h_x$ augmente avec $p_y$.

$$\frac{\partial h_x}{\partial p_y}=\frac{5h_x}{7p_y}$$

**Les deux biens sont des substituts nets au sens de Hicks.** À revenu nominal fixé, chaque demande marshallienne est indépendante du prix de l’autre bien.

$$\frac{\partial y}{\partial p_x}=0$$

$$\frac{\partial x}{\partial p_y}=0$$

**Les biens sont indépendants au sens des effets-prix croisés marshalliens.** Pour une variation du prix de l’autre bien, l’effet de revenu annule l’effet de substitution.

> [!PIEGE]
> Le classement par effet-prix doit être invariant quand on change de représentation des préférences. La dérivée croisée de l’indice $U$ est nulle, alors que celle de l’indice équivalent de I.2 est positive. Les demandes calculées à partir des deux représentations conduisent au même classement lorsque le niveau d’utilité cible est traduit d’une échelle à l’autre.

## Deuxième Partie

**Rappel de cours.** Deux biens sont des compléments parfaits quand ils sont utilisés en proportions fixes. La courbe d’indifférence comporte deux branches perpendiculaires, car un excès de l’un des biens laisse inchangé ce que permet le bien limitant. Avec des prix positifs, le panier le moins coûteux pour atteindre un niveau d’utilité se trouve au sommet de cette courbe. Cette propriété fournit une méthode de résolution même lorsque l’utilité présente un point anguleux.

### Q11

**II.1 — Équilibre avec des compléments parfaits**

> [!INDICATION]
> Placez d’abord le point où les deux arguments du minimum se rencontrent pour une utilité donnée. Prolongez le tracé en cherchant quelles augmentations de consommation laissent cette utilité inchangée.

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

La branche verticale part de $(u/2,u/5)$ en augmentant $y$ seul. La branche horizontale prolonge le même panier en augmentant $x$ seul. Sur chaque branche, un mouvement vers le sommet économise un bien tout en gardant le même niveau d’utilité, ce qui justifie graphiquement le choix du sommet aux prix positifs.

### Q12

**II.2 — Demandes marshalliennes et hicksiennes**

> [!INDICATION]
> Pour le choix ordinaire, combinez la relation qui caractérise le sommet avec le budget. Pour le choix compensé, traduisez la contrainte $Z\ge u$ en deux inégalités.

#### Solution

On peut obtenir les deux types de demandes par les contraintes. Au sommet du L, la fonction d’utilité n’est pas différentiable. Pour les demandes marshalliennes, on résout les deux équations de la question II.1. Notons $D=5p_x+2p_y$.

$$\boxed{x(p_x,p_y,R)=\frac{5R}{D}}$$

$$\boxed{y(p_x,p_y,R)=\frac{2R}{D}}$$

À utilité fixée $u>0$, les contraintes sont $x\ge u/2$ et $y\ge u/5$. Comme les prix sont positifs, la dépense est minimale lorsque les deux bornes sont atteintes.

$$\boxed{h_x(p_x,p_y,u)=\frac{u}{2}}$$

$$\boxed{h_y(p_x,p_y,u)=\frac{u}{5}}$$

Pour $u\le 0$, avec le domaine strictement positif de l’énoncé, l’infimum de la dépense est nul et n’est pas atteint.

La dépense compensée est directement proportionnelle au niveau d’utilité demandé.

$$E_Z(p_x,p_y,u)=u\left(\frac{p_x}{2}+\frac{p_y}{5}\right)$$

L’expression entre parenthèses est le coût d’une unité supplémentaire de $Z$. Diviser $R$ par ce coût redonne le niveau d’utilité indirecte. Les demandes hicksiennes s’expriment dans l’échelle de $Z$, qui prend ici des valeurs strictement positives.

### Q13

**II.3 — Effet d’une hausse du prix de $x$**

> [!INDICATION]
> Regardez comment la droite de budget pivote et où elle recoupe la droite des sommets.

> [!INDICATION]
> Au nouveau rapport de prix, cherchez le panier le moins coûteux sur la courbe d’indifférence de départ.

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

Le supplément de revenu nécessaire pour maintenir l’utilité initiale vaut exactement $(p'_x-p_x)x_A$, avec $p'_x$ le nouveau prix. On paie le surcoût sur la quantité choisie au départ. La droite compensée passe donc par le coude de l’ancienne courbe. On retrouve l’effet de revenu sur $y$ par le produit du terme de compensation marginale et de la dérivée en revenu.

$$-x\,\frac{\partial y}{\partial R}=-\frac{5R}{D}\frac{2}{D}$$

Le même calcul pour $x$ utilise $\partial x/\partial R=5/D$.

## Troisième Partie

**Rappel de cours.** Le numéraire fixe l’unité de compte. La valeur d’une dotation est calculée aux prix du marché et le profit revient aux ménages selon leurs parts dans l’entreprise. L’équilibre exige que l’offre égale la demande sur chaque marché.

Un bien collectif est ici non rival. Chaque ménage bénéficie de la production totale. Dans un équilibre de Nash, chaque ménage maximise son utilité aux choix des autres donnés. Une allocation est efficace au sens de Pareto quand aucune réallocation réalisable ne peut améliorer l’utilité d’au moins une personne tout en laissant les autres au moins aussi bien loties. La maximisation d’une somme d’utilités à poids strictement positifs permet d’obtenir une allocation efficace.

### Q14

**III.1.1 — Équilibre général avec bien privé**

> [!INDICATION]
> Exprimez le bénéfice de la firme en fonction de sa production seule. Ajoutez ensuite au revenu de chaque ménage la valeur de sa part du profit.

> [!INDICATION]
> Avec le numéraire choisi, équilibrez le marché de $y$. Pour vérifier celui de $x$, comptez aussi l’input acheté par la firme.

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

Pour isoler le prix, multipliez l’équation du marché de $y$ par $7p_y$. Le terme provenant de la dotation totale est $70N$. Le terme provenant du profit doit encore figurer au membre de gauche.

$$70N+\frac{5}{4}p_y^2=\frac{7}{2}p_y^2$$

> [!METHODE]
> En sommant les budgets des ménages, on obtient comme revenu agrégé la valeur de la dotation totale augmentée du profit de la firme. Une fois $y$ écoulé, sa valeur se retrouve des deux côtés de cette égalité. Il reste la contrainte physique du marché de $x$, qui additionne les consommations finales et la quantité utilisée par la firme.

### Q15

**III.1.2 — Variation de l’équilibre privé avec $N$**

> [!INDICATION]
> Séparez les grandeurs totales et les grandeurs par consommateur. Quelle puissance de $N$ porte chacune ?

#### Solution

Le prix relatif du bien $y$ et sa production totale augmentent comme $\sqrt N$. La quantité de facteur utilisée, la consommation totale de $x$ par les ménages et le profit total augmentent proportionnellement à $N$. Le prix de $x$ est fixé par le choix du numéraire.

Le revenu de chaque ménage, sa part de profit et sa consommation de $x$ sont constants. **Sa consommation de bien $y$ diminue comme $1/\sqrt N$.** Son utilité diminue donc avec $N$.

On peut mesurer la perte de satisfaction entre deux tailles de population $N'$ et $N$. La consommation de $x$ est identique, donc seule la variation du logarithme de la consommation de $y$ intervient.

$$U_i(N')-U_i(N)=-\frac{5}{2}\ln\!\left(\frac{N'}{N}\right)$$

### Q16

**III.1.3 — Explication économique**

> [!INDICATION]
> Comparez les variations de la population et de la production si l’input par personne reste constant. Reliez ensuite le prix relatif à la productivité marginale.

#### Solution

À l’équilibre, la firme utilise une quantité de bien $x$ constante par habitant. La hausse de la population multiplie donc l’input total dans la même proportion, tandis que le rendement marginal de cet input décroît avec la technologie $Y=\sqrt X$. **La production de $y$ croît moins vite que le nombre de consommateurs entre lesquels elle est répartie.**

La hausse du coût marginal $2Y$ en unités de $x$ se traduit par une hausse de $p_y$ à l’équilibre. Chaque ménage consacre une dépense constante à $y$, ce qui réduit la quantité qu’il achète.

On peut lire le même mécanisme du côté du facteur. La valeur de la production supplémentaire d’une unité de $x$ égale le prix de cet input.

$$p_y\frac{dY}{dX}=p_x$$

La dérivée de la racine carrée décroît quand la firme utilise plus de $x$. Le prix relatif $p_y/p_x$ doit donc augmenter pour que l’utilisation supplémentaire de l’input soit rentable à la marge.

### Q17

**III.2.1 — Équilibre de contributions volontaires**

> [!INDICATION]
> Isolez la contribution d’un citoyen et écrivez son utilité en traitant la somme des contributions des autres comme une constante.

> [!INDICATION]
> Déterminez d’abord la condition individuelle de choix. Utilisez ensuite la symétrie pour obtenir la contribution commune.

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

La condition du premier ordre donne la meilleure réponse intérieure. Si celle-ci est négative, le maximum sous la contrainte de non-négativité se trouve en zéro. La meilleure réponse à $S_i$ s’écrit ainsi

$$b_i(S_i)=\max\!\left\{0,\frac{70-4S_i}{9}\right\}$$

> [!PIEGE]
> Pour la dérivée individuelle, une unité de contribution supplémentaire augmente $X$ d’une seule unité. Si l’on impose la symétrie avant de dériver, on fait varier en même temps les contributions des $N$ ménages. On obtient alors la condition d’un choix coordonné.

### Q18

**III.2.2 — Efficacité de l’équilibre volontaire**

> [!INDICATION]
> Testez une faible hausse commune des contributions. Utilisez la condition marginale individuelle pour évaluer le changement d’utilité de chaque ménage.

#### Solution

Partons de la contribution commune $c=c^{\mathrm{vol}}$ et augmentons simultanément toutes les contributions d’un même petit montant $\varepsilon>0$. Ce changement est réalisable pour $\varepsilon<14-c$. Pour chacun, l’utilité le long de ce changement vaut

$$G(\varepsilon)=2\ln(14-c-\varepsilon)+\frac{5}{2}\ln\bigl(N(c+\varepsilon)\bigr)$$

La condition individuelle de III.2.1 permet de remplacer $2/(14-c)$ par $5/(2Nc)$. On obtient

$$G'(0)=\frac{5(N-1)}{2Nc}$$

**Pour $N\ge 2$, cette dérivée est positive. Une hausse commune suffisamment faible améliore strictement l’utilité de chacun et établit l’inefficacité de l’équilibre volontaire au sens de Pareto.** Chaque contributeur tient compte de son propre gain lié à la production collective, alors que sa contribution bénéficie à tous.

La dérivée de $U_i$ par rapport à la contribution de $j\ne i$ vaut $5/(2X)$. En effet, cette contribution augmente le bien collectif sans entamer la consommation privée de $i$. Lors du déplacement commun, la condition de Nash annule le terme propre à $i$. Les $N-1$ termes qui restent sont les gains dus aux contributions supplémentaires des autres. Le déplacement bénéficie ainsi à chacun des ménages.

### Q19

**III.2.3 — Variation de l’équilibre volontaire avec $N$**

> [!INDICATION]
> Comparez séparément la contribution individuelle et la somme des contributions. Quelle quantité de bien collectif entre dans l’utilité d’un seul ménage ?

#### Solution

La contribution individuelle diminue vers zéro et la consommation individuelle de $x$ augmente vers 14. La contribution totale vérifie

$$X^{\mathrm{vol}}=\frac{70}{4+5/N}$$

Elle augmente et tend vers $35/2$. **La quantité de bien collectif dont bénéficie chaque consommateur augmente vers $\sqrt{35/2}$.** Il s’agit de la production totale, accessible à chacun. L’utilité individuelle augmente avec $N$, puisque les deux quantités consommées augmentent.

Pour vérifier le sens de la convergence de la contribution totale, calculez l’écart à sa limite.

$$\frac{35}{2}-X^{\mathrm{vol}}=\frac{175}{2(4N+5)}$$

Cet écart est positif et décroît avec $N$. Le nombre de contributeurs compense la baisse des contributions individuelles, avec un gain de contribution totale de plus en plus faible pour chaque consommateur supplémentaire.

### Q20

**III.3.1 — Optimum social avec bien collectif**

> [!INDICATION]
> À investissement total fixé, comment répartir la consommation de $x$ pour maximiser la somme des logarithmes ?

> [!INDICATION]
> Ramenez le problème à une variable. Combien de fois le terme de bien collectif entre-t-il dans la somme des utilités ?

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

**Rappel de cours.** Le coût marginal d’une unité de bien collectif est $2\bar y$ unités de $x$, puisque sa production mobilise $X=\bar y^2$. À l’optimum, la somme des taux marginaux de substitution pour le bien collectif égale ce coût. Chaque taux mesure le nombre d’unités de $x$ que le ménage est disposé à céder pour une unité supplémentaire de $\bar y$.

$$\sum_i\frac{5x_i^*}{2\bar y^*}=2\bar y^*$$

On retrouve ainsi l’équation du planificateur. Le fait que l’investissement optimal coïncide ici avec celui du marché du bien privé tient à la forme logarithmique et à l’égalité des consommations. À $N$ fixé, remplacer $Y$ par $Y/N$ dans chaque logarithme de la somme des utilités ajoute une constante à cette somme.

### Q21

**III.3.2 — Écart entre production volontaire et optimale**

> [!INDICATION]
> Factorisez l’écart par le terme qui contient $\sqrt N$. Étudiez la monotonie de chacun des facteurs.

> [!INDICATION]
> Pour apprécier l’écart relatif, comparez directement le niveau volontaire au niveau optimal par un quotient.

#### Solution

$$\boxed{\bar y^*-\bar y^{\mathrm{vol}}=\sqrt{70N}\left(\frac{1}{3}-\frac{1}{\sqrt{4N+5}}\right)}$$

Pour $N\ge 2$, les deux facteurs du membre de droite sont positifs et strictement croissants avec $N$. Le second tend vers $1/3$. **L’écart augmente strictement et diverge.** Le rapport des productions vaut

$$\frac{\bar y^{\mathrm{vol}}}{\bar y^*}=\frac{3}{\sqrt{4N+5}}$$

Ce rapport tend vers zéro. La sous-production du bien collectif s’accentue donc à la fois en quantité et en proportion de l’optimum.

L’écart est asymptotiquement équivalent à la production optimale. On peut le retrouver sans développer la différence, puisque le niveau volontaire est borné et que le niveau optimal diverge. Pour exprimer la comparaison en unités d’input, il suffit de mettre au carré le rapport des productions.

$$\frac{X^{\mathrm{vol}}}{X^*}=\frac{9}{4N+5}$$

## Bilan

- **Choix du consommateur.** Vérifiez le domaine d’une transformation ordinale, puis identifiez si le choix se fait à une tangence ou à un coude. Les questions I.4, I.6 et II.2 entraînent à résoudre les deux problèmes du consommateur.
- **Effets d’une hausse de prix.** Placez les choix marshalliens avant de tracer le budget compensé. Précisez la variable maintenue constante avant de donner un signe ou de parler de substituts. Les questions I.8.1 et II.3 font apparaître deux cas où les mouvements des choix sont particulièrement simples.
- **Équilibre concurrentiel.** Faites figurer les dotations et les parts de profit dans les revenus. La question III.1.1 donne un exemple d’équilibre où le même bien entre à la fois dans la consommation finale et dans la production.
- **Bien collectif.** Dans la question III.2.1, prenez d’abord la dérivée individuelle. Dans la question III.3.1, comptez chaque bénéficiaire dans la somme des utilités. Pour comparer les allocations quand $N$ change, distinguez les grandeurs par personne, les totaux et la quantité de bien collectif commune à tous.
