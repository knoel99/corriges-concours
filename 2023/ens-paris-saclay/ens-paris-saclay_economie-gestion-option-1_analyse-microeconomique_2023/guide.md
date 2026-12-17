# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/82041fffc6583517fce86bc630871ad1588a68c5#diff-2f0e548cedc1c24bf7ad29b8744660f085e6f4797b19cfa8127e43ead0d6b3ae) |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie le consommateur, la fiscalité et l’équilibre général. Les **questions 1.1 à 1.9.3** articulent choix optimal, dépense minimale et effets de prix. Les **questions 2.1 à 2.7.4.2** font comparer des solutions de coin, puis utilisent cette comparaison pour étudier une taxe. Les **questions 3.1 à 3.9** ajoutent une firme, la distribution des profits, les bilans de marché et l’optimalité de Pareto.

Les questions 1.1 à 1.3 et 3.1 à 3.4 mobilisent des raisonnements courts. Réserver du temps aux graphiques de la question 1.9, aux cas d’indifférence de la question 2.7 et à l’agrégation des choix en 3.9. À titre indicatif, on peut consacrer environ une heure à la première partie, une heure et quart à la deuxième, une heure et demie à la troisième et le dernier quart d’heure à la relecture.

## 1ère Partie

La fonction de départ est Cobb-Douglas. Les premières questions préparent la condition de tangence, puis la valeur de l’utilité indirecte permet de résoudre le problème de dépense. Les dernières questions font varier les prix et utilisent le panier compensé pour mesurer la substitution et le revenu réel.

### Q1.1

> [!INDICATION]
> Comparer l’utilité sur les axes avec celle d’un panier qui consacre une partie du revenu à chaque bien.

#### Solution

Sur chacun des axes, l’utilité vaut zéro. Le panier $(R/(2p_1),R/(2p_2))$ est réalisable et procure une utilité strictement positive. **Tout panier optimal comporte donc des quantités strictement positives des deux biens.**

> [!METHODE]
> Construire un panier réalisable strictement meilleur que les coins justifie le recours ultérieur à une condition intérieure de tangence.

### Q1.2

> [!INDICATION]
> Partir d’un optimum et imaginer qu’une fraction du revenu n’a pas été dépensée. Quel panier voisin serait encore accessible ?

#### Solution

Au panier optimal, $x_2>0$ d’après Q1.1. Si une portion du revenu était disponible, le consommateur pourrait augmenter $x_1$ tout en maintenant $x_2$, ce qui augmenterait strictement son utilité. **La contrainte budgétaire est saturée.**

$$p_1x_1+p_2x_2=R$$

Si la marge budgétaire est $m>0$, augmenter $x_1$ de $m/(2p_1)$ en consomme la moitié. Comme $x_2$ est positif, l’utilité augmente.

### Q1.3

> [!INDICATION]
> Représenter les mêmes préférences suppose de conserver les classements et les indifférences. Tester deux paniers situés sur une même courbe d’indifférence pour $U$.

> [!INDICATION]
> Fixer un panier de départ, puis modifier $x_1$ et résoudre l’équation qui maintient le produit $x_1^2x_2^3$.

#### Solution

Prenons $A=(1,1)$ et $B=(2,2^{-2/3})$. Ces deux paniers sont indifférents selon $U$.

$$U(A)=U(B)$$

Selon $Z$, on obtient $Z(A)=2$ et $Z(B)=17/4$. Le panier $B$ est strictement préféré à $A$. **Les deux fonctions représentent des préférences différentes.**

> [!METHODE]
> Les transformations strictement croissantes préservent les indifférences. Dans le contre-exemple, multiplier un terme par $4$ et diviser l’autre par $4$ préserve le produit mais modifie la somme.

### Q1.4

> [!INDICATION]
> Séparer la question de l’existence du maximum de celle de son unicité. Quelles bornes le budget impose-t-il à chaque quantité ?

> [!INDICATION]
> Sur les paniers strictement positifs, appliquer une transformation qui convertit le produit en somme.

#### Solution

L’ensemble budgétaire est fermé et borné puisque les prix sont strictement positifs. La fonction $U$ est continue, donc elle y atteint un maximum. Pour $x_2>0$ fixé, $U$ est strictement convexe en $x_1$. La fonction d’utilité est donc non concave. Sur l’intérieur du quadrant, on utilise la transformation strictement croissante suivante.

$$\ln U(x_1,x_2)=2\ln x_1+3\ln x_2$$

Cette somme est strictement concave, ce qui établit la stricte quasi-concavité de $U$ sur les paniers strictement positifs. L’ensemble budgétaire est convexe. Si deux paniers intérieurs maximisaient l’utilité, leur milieu procurerait une valeur de $\ln U$ strictement supérieure. Les paniers sur les axes ont déjà été exclus en Q1.1. **Le maximum existe et il est unique.**

Les bornes $x_i\in[0,R/p_i]$ donnent la compacité avec la fermeture. Les ensembles de niveau supérieur de $U$ sont convexes pour chaque niveau positif, et au niveau zéro l’ensemble est le quadrant entier.

> [!PIEGE]
> La stricte concavité du logarithme s’applique après la vérification que le panier optimal est strictement positif.

### Q1.5

> [!INDICATION]
> Écrire la condition de tangence, dont les hypothèses ont été vérifiées dans les questions précédentes.

> [!INDICATION]
> Réécrire cette condition en termes de dépenses sur les deux biens, puis utiliser le budget.

#### Solution

À l’optimum intérieur, la pente de la courbe d’indifférence est celle de la droite budgétaire. En prenant le taux marginal de substitution en valeur positive, on obtient

$$\frac{2x_2}{3x_1}=\frac{p_1}{p_2}$$

La dépense en bien 1 vaut donc les deux tiers de la dépense en bien 2. Leur somme est égale à $R$. L’unique optimum donne les demandes marshalliennes suivantes.

$$\boxed{x_1(p_1,p_2,R)=\frac{2R}{5p_1}}$$

$$\boxed{x_2(p_1,p_2,R)=\frac{3R}{5p_2}}$$

Avec le lagrangien du logarithme de l’utilité, le multiplicateur $\lambda$ du budget vérifie les deux conditions suivantes.

$$\frac{2}{x_1}=\lambda p_1$$

$$\frac{3}{x_2}=\lambda p_2$$

Chaque condition, multipliée par la quantité correspondante, exprime la dépense du bien en fonction de $\lambda$. Leur somme, avec le budget saturé, donne $\lambda=5/R$.

> [!METHODE]
> Pour une utilité Cobb-Douglas, une fois l’intérieur établi, la part de chaque dépense est l’exposant du bien divisé par la somme des exposants. Une lecture en parts budgétaires rend le système particulièrement rapide à résoudre sans calculatrice.

### Q1.6

> [!INDICATION]
> L’utilité indirecte est la valeur du problème de maximisation. Remplacer les quantités par les demandes calculées en Q1.5.

#### Solution

On substitue les deux demandes marshalliennes dans $U$.

$$V(p_1,p_2,R)=\left(\frac{2R}{5p_1}\right)^2\left(\frac{3R}{5p_2}\right)^3$$

$$\boxed{V(p_1,p_2,R)=\frac{108R^5}{3125p_1^2p_2^3}}$$

Dans le produit $R^2R^3$, les exposants de $R$ s’additionnent. Un contrôle consiste à multiplier les deux prix et le revenu par un même facteur. L’ensemble budgétaire et la valeur de $V$ sont alors identiques.

### Q1.7

> [!INDICATION]
> Se placer à prix fixés et se demander quel revenu permet tout juste d’atteindre le niveau $u$.

> [!INDICATION]
> Étudier la fonction de $R$ obtenue en Q1.6, puis isoler $R$ en prenant la puissance appropriée.

#### Solution

Aux prix donnés, le revenu $R$ permet d’atteindre l’utilité cible $u$ si et seulement si $V(p_1,p_2,R)\ge u$.

Prolongée par zéro à l’origine, $V$ est continue et strictement croissante en $R$ de zéro à l’infini. La dépense minimale pour $u\ge0$ est donc l’unique revenu qui vérifie $V(p_1,p_2,R)=u$. L’inversion donne

$$\boxed{E(p_1,p_2,u)=5\left(\frac{u\,p_1^2p_2^3}{108}\right)^{1/5}}$$

**Rappel de cours.** Le problème primal fixe un budget et cherche son meilleur niveau d’utilité. Le problème dual fixe le niveau d’utilité et cherche son moindre coût. Ici la stricte croissance de la valeur indirecte permet de passer de l’un à l’autre par inversion à prix fixés.

$$E(p_1,p_2,V(p_1,p_2,R))=R$$

$$V(p_1,p_2,E(p_1,p_2,u))=u$$

Multiplier les deux prix par un même facteur strictement positif multiplie le coût de chaque panier, donc la dépense minimale, par ce facteur.

### Q1.8

> [!INDICATION]
> Identifier la fonction de valeur dont la dérivée en prix fournit le panier compensé. Préciser quelle variable doit être fixée.

> [!INDICATION]
> Réécrire le résultat de Q1.7 comme un produit de puissances des deux prix et de l’utilité cible.

#### Solution

D’après le lemme de Shephard, la dérivée partielle de la dépense minimale par rapport au prix d’un bien, à utilité cible fixée, donne la demande hicksienne de ce bien. La fonction $E$ est différentiable par rapport aux deux prix positifs et le panier minimisant la dépense est unique. La dérivation donne

$$h_1(p_1,p_2,u)=\frac{2E(p_1,p_2,u)}{5p_1}$$

$$\boxed{h_1(p_1,p_2,u)=2\left(\frac{u}{108}\right)^{1/5}\left(\frac{p_2}{p_1}\right)^{3/5}}$$

$$h_2(p_1,p_2,u)=\frac{3E(p_1,p_2,u)}{5p_2}$$

$$\boxed{h_2(p_1,p_2,u)=3\left(\frac{u}{108}\right)^{1/5}\left(\frac{p_1}{p_2}\right)^{2/5}}$$

Pour $u=0$, le panier compensé est l’origine. Le troisième argument de la demande hicksienne est l’utilité cible. Si la cible est l’utilité obtenue avec le revenu $R$ aux prix considérés, la dualité donne, pour chaque bien $i$,

$$h_i(p_1,p_2,V(p_1,p_2,R))=x_i(p_1,p_2,R)$$

Dans la dépense minimale, l’exposant de $p_1$ vaut $2/5$ et celui du prix du bien 2 vaut $3/5$. Chaque dérivée multiplie donc $E$ par l’exposant correspondant et le divise par le prix concerné. Les demandes ainsi obtenues vérifient le contrôle de coût suivant.

$$p_1h_1(p_1,p_2,u)+p_2h_2(p_1,p_2,u)=E(p_1,p_2,u)$$

> [!PIEGE]
> Dans la dérivation de Shephard, $u$ est fixé indépendamment du prix. On peut ensuite évaluer le résultat en $u=V(p_1,p_2,R)$. L’ordre de ces deux étapes compte lorsque l’on calcule les effets de prix.

### Q1.9.1

> [!INDICATION]
> Tracer le budget à l’aide de ses deux intersections avec les axes, puis plusieurs courbes d’indifférence décroissantes et convexes.

> [!INDICATION]
> Dans la seconde approche, tenir une courbe d’indifférence fixe et déplacer des droites parallèles à la droite budgétaire.

#### Solution

Plaçons $x_1$ en abscisse et $x_2$ en ordonnée. La droite budgétaire $D_0$ joint $(0,R/p_2)$ à $(R/p_1,0)$. Sa pente vaut $-p_1/p_2$.

Sur le schéma de principe, les points pleins représentent $D_0$ et le pointillé représente la courbe d’indifférence décroissante et strictement convexe $I_0$.

```text
x₂ ↑
│    ·
│
•     ·
│••    ·
│  •••  ·
│     •••·
│        ••·
│          •••A
│             •••
│                ••···
│                  •••··········
│                     •••     ··········
│                        •••
│                           ••
│                             •••
└────────────────────────────────•──────→ x₁
```

**Maximisation de l’utilité.** La droite budgétaire est donnée. On monte vers des courbes d’indifférence de niveau croissant jusqu’à la plus haute courbe accessible, $I_0$. Elle est tangente à $D_0$ au point $A=(x_1^*,x_2^*)$.

**Minimisation de la dépense.** On fixe la courbe $I_0$, de niveau $u_0=V(p_1,p_2,R)$. On éloigne de l’origine une droite d’isodépense de pente $-p_1/p_2$ jusqu’à son premier contact avec $I_0$.

On retrouve la droite $D_0$, le point $A$ et la dépense $E(p_1,p_2,u_0)=R$.

Dans la première approche, les paniers accessibles sont du côté de l’origine par rapport à $D_0$. Dans la seconde, les paniers qui atteignent la cible remplissent la région au nord-est de $I_0$, courbe comprise.

### Q1.9.2

> [!INDICATION]
> Tracer l’ancienne et la nouvelle droite avec leurs intersections sur les axes. Identifier le point autour duquel la droite pivote.

> [!INDICATION]
> Construire un panier intermédiaire aux nouveaux prix qui procure exactement l’utilité de $A$. Utiliser la fonction de dépense pour le calculer.

> [!INDICATION]
> Pour la lecture différentielle, dériver d’abord la demande hicksienne à utilité fixe, puis évaluer au panier marshallien initial.

#### Solution

Notons $p'=(p_1,p_2/2)$ et posons $k=2^{-3/5}$. La nouvelle droite $D_1$ se redresse autour de $(R/p_1,0)$ et son ordonnée à l’origine double.

La droite compensée $D_c$ est parallèle à $D_1$ et tangente à la courbe initiale $I_0$. Le schéma situe les trois points de tangence et leurs droites.

```text
x₂ ↑
│
+
│++
│  +
│   ++
│     ++  ~
│       +
│        ++~
│          ++~
:    ·       ++
│::            +
│  :  ·         B+
│   ::            ++
••    ::            +~~
│ •••   :·           ++~~~
│    ••••::            ++ ~~~~
│        ••C:            +
│           •••·          ++
│             :•A••         ++
│               :: •••··      ++
│                 :   ••••      +
│                  ::     •••    ++
│                    ::      •••   ++
│                      ::       •••• +
│                        :          •••+
└─────────────────────────:────────────•P──────→ x₁
```

Les signes « • », « + » et « : » repèrent respectivement $D_0$, $D_1$ et $D_c$. Les deux premiers segments se rejoignent sur l’axe horizontal au point $P$.

La courbe initiale en pointillé passe par $A$ et $C$ et y est tangente aux droites correspondantes. La courbe d’indifférence passant par $B$, figurée par les tildes et tangente à $D_1$, est de niveau supérieur.

$$
\begin{array}{c|l|c}
\text{Panier} & \text{Problème résolu} & \text{Coordonnées pour }U \\
\hline
A & \text{Optimum initial} & (x_1^*,x_2^*) \\
C & \text{Dépense minimale à }p'\text{ pour atteindre }u_0 & (k x_1^*,2k x_2^*) \\
B & \text{Utilité maximale à }p'\text{ avec le revenu }R & (x_1^*,2x_2^*)
\end{array}
$$

En effet, la formule de Q1.7 donne $E(p',u_0)=kR$. L’effet de substitution de Hicks $A\to C$ réduit la demande du bien 1 et accroît celle du bien 2. Le facteur $k$ est inférieur à un, et le facteur $2k=2^{2/5}$ est supérieur à un.

L’effet de revenu $C\to B$ accroît les deux demandes, proportionnelles au revenu aux nouveaux prix. **Au total, la variation de $x_1$ est nulle et $x_2$ double.**

Sous la forme différentielle de Slutsky, évaluée au panier initial, on retrouve les signes et la compensation exacte pour le bien 1. Chaque terme hicksien est dérivé à utilité constante.

$$
\begin{array}{c|ccc}
\text{Bien} & \text{Substitution} & \text{Revenu} & \text{Total} \\
j & \partial h_j/\partial p_2 & -x_2^*\,\partial x_j/\partial R & \partial x_j/\partial p_2 \\
\hline
1 & 3x_1^*/(5p_2) & -3x_1^*/(5p_2) & 0 \\
2 & -2x_2^*/(5p_2) & -3x_2^*/(5p_2) & -x_2^*/p_2
\end{array}
$$

La compensation de Hicks ramène le revenu disponible aux nouveaux prix à la dépense strictement nécessaire pour conserver le niveau $u_0$. Dans la fonction de dépense, l’exposant de $p_2$ vaut $3/5$. On en déduit le facteur $k$ dans le revenu compensé. L’étape de substitution et l’étape de revenu donnent les variations exactes suivantes.

$$C-A=\bigl((k-1)x_1^*,(2k-1)x_2^*\bigr)$$

$$B-C=\bigl((1-k)x_1^*,2(1-k)x_2^*\bigr)$$

Le bien 2 est relativement moins coûteux. Pour le bien 1, le gain de pouvoir d’achat compense exactement la substitution vers le bien 2. Pour le bien 2, les deux effets se renforcent et le panier final procure une utilité de $8u_0$.

> [!PIEGE]
> Dans le tableau de Slutsky, les signes décrivent des dérivées par rapport à $p_2$. Pour interpréter une baisse, on tient compte du signe négatif de la variation de prix. Les variations du tableau de paniers sont des écarts exacts pour la baisse de moitié.

### Q1.9.3

> [!INDICATION]
> Comparer le rapport des prix avant et après le changement. Traduire le nouveau budget en fonction des prix initiaux.

> [!INDICATION]
> Réexaminer le choix hicksien lorsque le coût de chaque panier est multiplié par le même facteur.

#### Solution

Les deux prix sont divisés par deux, donc la droite budgétaire se translate parallèlement vers l’extérieur. Elle coupe chaque axe à une distance de l’origine deux fois plus grande. La droite compensée, de même pente et tangente à $I_0$, coïncide avec $D_0$. En effet, la formule de dépense donne

$$E(p_1/2,p_2/2,u_0)=R/2$$

Le nouvel optimum $B$ est sur le rayon joignant l’origine à $A$ pour la fonction $U$ du sujet. Les points pleins repèrent la droite initiale et compensée, les signes « + » la nouvelle droite et les deux-points le rayon. Les deux courbes d’indifférence sont en pointillé. Celle qui passe par $B$ est tangente à la nouvelle droite et de niveau supérieur à $I_0$.

```text
x₂ ↑
│
│
++      ·
│ +++
│    ++  ·
│      ++ ··
│        +++·
│           ++
│             +++
│  ·            B++
•             ::   ++··
│•• ·       ::       +++···
│  •••     :            ++ ······
│     •• ::               ++     ··
│       A•·                 +++
│     ::  •••··                ++
│   ::       ••·····             ++
│  :           ••                  +++
│::              •••                  ++
:───────────────────•───────────────────+─────→ x₁
```

**L’effet de substitution est nul.** La variation est entièrement un effet de revenu réel. Le nouvel ensemble budgétaire est celui des prix initiaux avec le revenu $2R$. D’après les demandes marshalliennes,

$$\boxed{B=(2x_1^*,2x_2^*)}$$

L’utilité est multipliée par $2^5$, soit $32$.

Multiplier tous les prix par une constante positive préserve le classement des paniers selon leur coût. L’ensemble des paniers atteignant l’utilité cible est fixé. Le même panier minimise donc le coût avant et après le changement. Pour les demandes marshalliennes du sujet, le doublement de $R$ à prix initiaux multiplie chaque quantité par deux. Sur le graphique, la proportionnalité des quantités place les deux optima sur le rayon indiqué.

## 2ème Partie

La quasi-linéarité en bien 2 permet de lire directement l’utilité le long d’un segment budgétaire. La direction de la courbure détermine le rôle d’une éventuelle tangence. Pour la taxe, écrire le prix effectivement payé par le ménage au début du calcul.

### Q2.1

> [!INDICATION]
> Étudier les utilités marginales et la courbure en chaque bien.

> [!INDICATION]
> Pour tester la convexité des préférences, choisir deux paniers sur les axes et évaluer leur milieu.

#### Solution

La fonction $W(x_1,x_2)=x_1^2+x_2$ est continue et strictement croissante en chacun des biens sur le quadrant positif ou nul. Elle est quasi linéaire en bien 2. L’utilité marginale du bien 1, $2x_1$, est croissante, et celle du bien 2 vaut $1$. La fonction $W$ est convexe, strictement en $x_1$ et affine en $x_2$.

Les paniers $(1,0)$ et $(0,1)$ donnent chacun une utilité égale à $1$. Leur milieu donne seulement $3/4$. **La fonction $W$ n’est pas quasi concave et les préférences ne sont pas convexes.**

**Rappel de cours.** Avec des préférences convexes, tout mélange de deux paniers qui atteignent un niveau d’utilité donné atteint au moins ce niveau. Le milieu calculé ici suffit à montrer que l’ensemble des paniers d’utilité au moins $1$ est non convexe.

### Q2.2

> [!INDICATION]
> Isoler $x_2$ dans l’équation d’un niveau d’utilité. Fixer le domaine de l’arc avant de tracer ses intersections avec les axes.

> [!INDICATION]
> Déterminer la pente à l’origine de l’arc et son évolution quand $x_1$ augmente.

#### Solution

Pour $u>0$, la courbe d’indifférence est l’arc

$$x_2=u-x_1^2$$

Son abscisse varie de $0$ à $\sqrt u$. Elle joint $(0,u)$ à $(\sqrt u,0)$. Sa pente $-2x_1$ est nulle à l’ordonnée à l’origine et strictement décroissante avec $x_1$. Les courbes sont donc **décroissantes et strictement concaves**.

Un niveau d’utilité plus élevé déplace l’arc vers le haut et son intersection horizontale vers la droite. Le niveau $u=0$ se réduit à l’origine.

```text
x₂ ↑
│
+
│+++++++++
│         ++++
│             +++
│                +++
│                   ++
│                     ++
·········               ++
│        ····             ++
│            ····           ++
│                ··           +
│                  ···         ++
│                     ··         +
└───────────────────────·─────────+─────→ x₁
```

Le niveau représenté par « + » est supérieur à celui représenté par « · ».

L’ensemble faiblement préféré à un panier d’utilité $u$ est constitué des points du quadrant situés sur ou au-dessus de $x_2=u-x_1^2$. Au-delà de $\sqrt u$ sur l’axe horizontal, toute quantité non négative de bien 2 suffit. Le TMS en valeur absolue vaut $2x_1$. Le consommateur accepte de renoncer à davantage de bien 2 pour une unité marginale supplémentaire de bien 1 à mesure que sa consommation du bien 1 augmente.

### Q2.3

> [!INDICATION]
> Remplacer $x_2$ par son expression sur la droite de budget et étudier la courbure de l’utilité sur ce segment.

> [!INDICATION]
> Tracer l’arc d’indifférence passant par le coin en bien 2 et comparer où l’arc et le budget coupent l’axe horizontal.

#### Solution

La croissance de $W$ impose la saturation du budget. La droite budgétaire joint $B=(0,R/p_2)$ à $A=(R/p_1,0)$. Le niveau d’utilité le long de ce segment s’écrit

$$w(x_1)=x_1^2-\frac{p_1}{p_2}x_1+\frac{R}{p_2}$$

La fonction $w$ est strictement convexe. Pour tout point intérieur au segment, sa valeur est strictement inférieure à la moyenne pondérée des valeurs aux extrémités, donc au plus grand de ces deux niveaux. **Les optima sont des coins du budget.**

Pour le voir sur le graphique, on trace la courbe d’indifférence qui passe par $B$. Elle coupe l’axe horizontal en $\sqrt{R/p_2}$.

$$
\begin{array}{l|l}
\text{Intersection du budget avec l’axe horizontal} & \text{Équilibre} \\
\hline
\text{À gauche de la coupure de la courbe} & \text{Le coin en bien 2 seul} \\
\text{À la coupure} & \text{Les deux coins} \\
\text{À droite de la coupure} & \text{Le coin en bien 1 seul}
\end{array}
$$

Sur le schéma, les points pleins représentent le budget au seuil, corde de l’arc en pointillé passant par $A$ et $B$. L’arc est au-dessus de la corde entre les coins, et les deux optima sont $A$ et $B$.

Le budget en tirets coupe l’axe horizontal en $G$, à gauche de $A$. Son optimum est $B$. Le budget figuré par les signes « + » coupe l’axe horizontal en $D$, à droite de $A$. Son optimum est $D$.

```text
x₂ ↑
│
B···
│••+······
│ -•••+   ···
│   --••++   ···
│     - ••+++   ··
│      -- •••+++  ··
│        --  •• ++  ··
│          -   •• +++ ··
│           --   ••• +++·
│             -     ••  +··
│              --     ••   ·++
│                --     ••• · +++
│                  -       ••··  +++
│                   --       ••·    +++
└─────────────────────G────────•A──────+D──────→ x₁
```

Écrivons un panier intermédiaire comme $\lambda A+(1-\lambda)B$ avec $\lambda\in(0,1)$. L’écart entre la moyenne pondérée des utilités aux extrémités et l’utilité de ce panier vaut $\lambda(1-\lambda)(R/p_1)^2$.

> [!PIEGE]
> Une éventuelle tangence intérieure vérifie $w'(x_1)=0$. Puisque $w''$ vaut $2$, ce point est un minimum.

### Q2.4

> [!INDICATION]
> Comparer les utilités aux deux coins et isoler un seuil en $R$. Examiner séparément l’égalité.

#### Solution

L’utilité au coin $A$ vaut $(R/p_1)^2$. Au coin $B$, elle vaut $R/p_2$.

Posons $R_c=p_1^2/p_2$. Puisque $R>0$, le signe de la différence entre les deux niveaux est celui de $R-R_c$.

$$
\begin{array}{c|c}
\text{Condition} & \text{Paniers demandés} \\
\hline
R<R_c & (0,R/p_2) \\
R=R_c & (0,R/p_2)\text{ ou }(R/p_1,0) \\
R>R_c & (R/p_1,0)
\end{array}
$$

Au seuil, **la demande est une correspondance à deux valeurs**. La stricte convexité de $w$ le long du budget exclut les points intermédiaires.

Pour faire apparaître le signe sans ambiguïté, on factorise

$$W(A)-W(B)=\frac{R}{p_1^2p_2}(Rp_2-p_1^2)$$

Le premier facteur est strictement positif. Le seuil peut se lire dans l’autre sens quand $R$ est fixé et que le prix du bien 1 varie. L’indifférence se produit à $p_1=\sqrt{Rp_2}$. C’est la comparaison qui gouverne l’analyse de la taxe.

> [!METHODE]
> En cas d’égalité, lister les paniers qui atteignent vraiment le maximum. Ici les deux coins sont admissibles individuellement et un ménage qui mélange les quantités des deux paniers perd de l’utilité.

### Q2.5

> [!INDICATION]
> Calculer la valeur de l’objectif à chacun des paniers candidats et examiner comment la valeur optimale passe d’une branche à l’autre.

#### Solution

Le consommateur atteint le plus élevé des deux niveaux d’utilité calculés aux coins.

$$\boxed{I(p_1,p_2,R)=\max\left\{\left(\frac{R}{p_1}\right)^2,\frac{R}{p_2}\right\}}$$

Cette fonction est continue et strictement croissante en $R$. Au seuil de revenu, les dérivées à gauche et à droite valent respectivement $1/p_2$ et $2/p_2$.

Le graphique de $I$ en fonction de $R$ suit la branche linéaire avant le seuil et la branche quadratique après. La valeur se raccorde même lorsque le panier optimal est multiple.

### Q2.6

> [!INDICATION]
> Traduire la condition « atteindre au moins $u$ » en une condition sur chaque branche de l’utilité indirecte.

> [!INDICATION]
> Sur la courbe $W=u$, comparer la dépense aux deux intersections avec les axes.

#### Solution

Le coût est minimal au plus petit revenu permettant d’atteindre la cible $u\ge0$. D’après Q2.5, la cible est accessible dès que l’un des deux revenus suivants est disponible, à savoir $p_1\sqrt u$ pour le coin en bien 1 et $p_2u$ pour le coin en bien 2.

$$\boxed{D(p_1,p_2,u)=\min\{p_1\sqrt u,p_2u\}}$$

Posons $u_c=(p_1/p_2)^2$. Pour $0<u<u_c$, le coin en bien 2 coûte moins cher. Pour $u>u_c$, le coin en bien 1 coûte moins cher. À $u=u_c$, les deux coins minimisent la dépense.

Si un panier procurait une utilité strictement supérieure à la cible, on pourrait réduire un peu une quantité positive et économiser tout en atteignant encore la cible. Sur l’arc $W=u$, la dépense $p_1x_1+p_2(u-x_1^2)$ est strictement concave en $x_1$, ce qui exclut tout panier mixte parmi les minimiseurs. Pour $u=0$, le panier de dépense minimale est l’origine.

La condition $I(p_1,p_2,R)\ge u$ équivaut à satisfaire au moins l’un des seuils $R\ge p_1\sqrt u$ et $R\ge p_2u$. L’ensemble des revenus qui conviennent commence donc au plus petit des deux seuils.

> [!METHODE]
> Au prix de bascule, $D$ est continue. Le choix hicksien compte deux paniers, chacun de même coût.

### Q2.7.1

> [!INDICATION]
> Repérer les conséquences d’une hausse du prix payé sur chaque coin du budget et sur la comparaison de leurs utilités.

> [!INDICATION]
> Pour appliquer Slutsky localement, déterminer le panier de moindre coût à utilité fixée sur chacune des branches strictes.

> [!INDICATION]
> Pour une variation finie, calculer séparément le seuil de bascule avec le revenu donné et celui avec l’utilité initiale donnée.

#### Solution

Notons $q=p_1(1+t)$ le prix payé pour le bien 1 et $\bar q=\sqrt{Rp_2}$ le prix qui égalise les utilités des deux coins. Une hausse de $q$ fait pivoter le budget autour du coin en bien 2 et réduit l’abscisse $R/q$ du coin en bien 1.

- Si $q<\bar q$, le choix est $(R/q,0)$. Localement à utilité constante, le consommateur choisit toujours le coin en bien 1 et sa demande compensée vaut $\sqrt u$. L’effet de substitution local est nul. La baisse de $x_1$ traduit la diminution du pouvoir d’achat, et $x_2$ vaut zéro sur cette branche.
- Si $q>\bar q$, le choix est $(0,R/p_2)$. Les effets locaux de substitution et de revenu sont tous deux nuls pour cette hausse de prix.
- Au seuil, la demande comporte deux paniers distincts. Le passage de part et d’autre implique une bascule d’un coin à l’autre, que l’équation différentielle de Slutsky ne décrit pas.

Pour une hausse finie, la décomposition de Hicks se construit en comparant les coûts des deux coins aux nouveaux prix pour l’utilité initiale. Si le prix initial $q_a$ est strictement inférieur à $\bar q$, la cible vaut $u_a=(R/q_a)^2$. Le prix de bascule compensé $p_2\sqrt{u_a}$ est alors supérieur à $\bar q$.

Entre ces deux seuils, la demande effective est déjà au coin en bien 2, tandis que le panier compensé reste le panier initial en bien 1. L’effet de revenu explique alors la bascule. Au-delà du seuil compensé, le panier compensé bascule aussi vers le bien 2, ce qui donne un effet de substitution non nul. Au seuil compensé, les deux coins minimisent la dépense.

Sur la branche strictement favorable au bien 1, le terme de revenu donne à lui seul la dérivée de la demande en $q$. On a $\partial x_1/\partial R=1/q$ et le produit de cette dérivée par $-x_1$ vaut $-R/q^2$.

Si le panier initial est strictement au coin en bien 1, on peut lire la hausse finie avec les deux prix de bascule. Pour le seuil compensé, notons $q_H=p_2\sqrt{u_a}$ et appelons $q_b$ le nouveau prix.

$$
\begin{array}{c|c|c}
\text{Nouveau prix} & \text{Panier de moindre coût pour }u_a & \text{Panier choisi avec }R \\
\hline
q_b<\bar q & (R/q_a,0) & (R/q_b,0) \\
\bar q<q_b<q_H & (R/q_a,0) & (0,R/p_2) \\
q_b>q_H & (0,u_a) & (0,R/p_2)
\end{array}
$$

À chacun des deux seuils, le problème correspondant admet deux paniers. Pour $q_b>q_H$, l’effet de substitution reporte la demande sur le bien 2. L’effet de revenu réduit ensuite la quantité de bien 2 entre le panier compensé et le panier effectivement choisi.

Si le panier initial est le coin en bien 2, toute hausse du prix du bien 1 sélectionne ce même coin dans les deux problèmes. Si le prix initial est exactement $\bar q$ et que le bien 1 est choisi, une hausse stricte fait passer au bien 2 pour un coût compensé égal à $R$. Dans ce dernier cas, la bascule est entièrement un effet de substitution de Hicks.

### Q2.7.2

> [!INDICATION]
> Calculer le produit de la taxe par unité et de la quantité demandée. Étudier la dérivée sur la branche où le bien taxé est consommé.

> [!INDICATION]
> Comparer l’abscisse du coin en bien 1 au seuil graphique de Q2.3, puis traiter le choix exactement au taux d’indifférence.

#### Solution

Un choix initial avec $x_1>0$ suppose $p_1\le\bar q$. Posons

$$t_c=\frac{\sqrt{Rp_2}}{p_1}-1$$

Ce taux égalise les niveaux d’utilité des coins. Pour $0\le t<t_c$, la consommation de bien 1 vaut $R/[p_1(1+t)]$ et le prélèvement par unité vaut $p_1t$. La recette $T$ s’écrit

$$\boxed{T(t)=\frac{Rt}{1+t}}$$

La dérivée vaut $R/(1+t)^2$, strictement positive. Pour $t>t_c$, le consommateur choisit le coin en bien 2 et la recette vaut zéro. À $t=t_c$, la recette vaut $Rt_c/(1+t_c)$ si le consommateur choisit le bien 1 et zéro s’il choisit le bien 2. Si $t_c=0$, les recettes sont nulles à tout taux.

La recette augmente sur la première branche même si la base taxable se contracte. Une autre lecture consiste à voir que le consommateur dépense la totalité de $R$ en bien 1 et que la taxe représente la fraction $t/(1+t)$ du prix qu’il paie. Cette fraction croît avec $t$.

Graphiquement, pour $t_c>0$, la recette part de l’origine et croît avec une pente décroissante jusqu’à la limite gauche en $t_c$. À droite de $t_c$, le graphe suit l’axe horizontal. Au seuil, l’un ou l’autre des deux points limites est réalisé selon le choix de coin.

### Q2.7.3

> [!INDICATION]
> Repérer les taux qui donnent les plus fortes recettes sur chaque branche. Quel choix du consommateur permet d’atteindre la borne ?

#### Solution

En retenant la **maximisation des recettes**, supposons d’abord $t_c>0$. La limite de la recette lorsque le taux tend vers $t_c$ par valeurs inférieures est

$$\boxed{\frac{Rt_c}{1+t_c}=R\left(1-\frac{p_1}{\sqrt{Rp_2}}\right)}$$

Si le consommateur choisit le bien 1 à l’indifférence, l’État fixe $t=t_c$ et atteint cette recette maximale. Si le consommateur choisit le bien 2 à l’indifférence, cette recette est un supremum. L’État peut s’en approcher avec un taux strictement inférieur à $t_c$. Lorsque $t_c\le0$, chaque taux admissible rapporte zéro.

> [!METHODE]
> Un taux juste inférieur au seuil positif rend le coin taxé strictement préférable et assure une recette arbitrairement proche du supremum, même si le choix à l’indifférence est incertain.

### Q2.7.4.1

> [!INDICATION]
> Fixer le taux et comparer l’effet de la hausse de $\theta$ sur la valeur des deux coins du même budget.

> [!INDICATION]
> Résoudre l’égalité entre les valeurs des deux coins en prenant $\theta$ comme inconnue.

#### Solution

La fonction $W_\theta(x_1,x_2)=x_1^2+\theta x_2$ est strictement convexe le long du budget en fonction de $x_1$. Le coin en bien 1 procure $(R/q)^2$. Le coin en bien 2 procure $\theta R/p_2$. Pour un taux fixé, posons

$$\theta_c(t)=\frac{Rp_2}{p_1^2(1+t)^2}$$

Pour $\theta<\theta_c(t)$, le bien 1 est choisi et la recette vaut $Rt/(1+t)$. Pour $\theta>\theta_c(t)$, le bien 2 est choisi et la recette vaut zéro. À l’égalité, ces deux recettes sont possibles selon le choix du consommateur. **À taux positif donné, la recette décroche lorsque $\theta$ franchit le seuil.** À $t=0$, elle vaut zéro pour tout $\theta$.

À budget fixé, $\theta$ accroît l’utilité marginale du bien 2. Sur le coin en bien 1, le terme $\theta x_2$ vaut zéro. Si $\theta_c(t)<1$, la branche à recette positive est déjà inaccessible dans le domaine du sujet.

### Q2.7.4.2

> [!INDICATION]
> Résoudre cette fois la condition d’indifférence par rapport à $t$. Repérer les valeurs de $\theta$ pour lesquelles un taux positif conserve une base taxable.

> [!INDICATION]
> Réutiliser l’analyse de la recette à gauche du seuil et le raisonnement de Q2.7.3 sur son atteinte.

#### Solution

Le nouveau taux d’indifférence est

$$t_\theta=\frac{1}{p_1}\sqrt{\frac{Rp_2}{\theta}}-1$$

Il décroît avec $\theta$. Tant que $t_\theta>0$, le taux optimal est $t_\theta$ si le consommateur choisit le bien 1 au seuil. Si le consommateur choisit le bien 2 au seuil, les taux qui s’approchent de $t_\theta$ par valeurs inférieures donnent une recette arbitrairement proche du supremum. Lorsque $\theta\ge Rp_2/p_1^2$, chaque taux admissible rapporte zéro. Le supremum des recettes sur les taux admissibles, noté $T_{\sup}(\theta)$, vaut

$$\boxed{T_{\sup}(\theta)=R\max\left\{0,1-p_1\sqrt{\frac{\theta}{Rp_2}}\right\}}$$

Lorsque $t_\theta>0$, la hausse de $\theta$ raccourcit l’intervalle des taux où le bien 1 est strictement préféré et abaisse la limite de recette à son extrémité.

## 3ème Partie

Le prix relatif gouverne les décisions de la firme et des ménages. Le revenu de chacun dépend de la valeur de sa dotation et du profit de la firme. Pour passer à l’économie entière, distinguer le bien 2 consommé par les ménages et le bien 2 utilisé pour produire.

### Q3.1

> [!INDICATION]
> Écrire le bénéfice de la firme comme la valeur de ce qu’elle produit diminuée du coût total de l’intrant utilisé.

> [!INDICATION]
> La racine carrée de la quantité de facteur peut servir de nouvelle variable et transformer l’objectif en trinôme.

#### Solution

Notons $F=X_2^F$ la quantité de bien 2 employée par la firme, et $s=p_1/p_2$ le prix relatif. Pour des prix positifs, la firme maximise $10p_1\sqrt F-p_2F$ sur $F\ge0$.

En posant $z=\sqrt F$, le profit devient le trinôme strictement concave $10p_1z-p_2z^2$. Son sommet se situe à $z=5s>0$. Ainsi,

$$\boxed{X_2^F(p_1,p_2)=25s^2}$$

La même condition se lit en termes de productivité marginale. À l’optimum intérieur, la valeur de la productivité marginale du facteur est égale à son prix.

$$p_1\frac{5}{\sqrt F}=p_2$$

Cette équation fournit $\sqrt F=5p_1/p_2$. La demande est croissante avec le prix de vente relativement au prix du facteur. Le maximum global est garanti par le calcul du sommet du trinôme sur $z\ge0$.

### Q3.2

> [!INDICATION]
> Reprendre la technologie et y remplacer la quantité de facteur par sa valeur optimale.

#### Solution

La quantité offerte est le niveau de production obtenu avec la demande optimale de facteur.

$$Y_1(p_1,p_2)=10\sqrt{25s^2}$$

$$\boxed{Y_1(p_1,p_2)=50s}$$

La racine de $25s^2$ vaut $5s$ puisque $s>0$. L’offre est homogène de degré zéro en prix. Multiplier les deux prix par le même facteur multiplie le profit de tout plan de production par ce facteur.

### Q3.3

> [!INDICATION]
> Calculer séparément la recette de la firme et son coût variable à la quantité optimale de facteur.

#### Solution

Le profit est la valeur de l’offre de bien 1 diminuée de la dépense en bien 2. On remplace l’offre et la demande de facteur par leur niveau optimal.

$$\pi(p_1,p_2)=50p_1s-25p_2s^2$$

$$\boxed{\pi(p_1,p_2)=\frac{25p_1^2}{p_2}}$$

La condition de productivité marginale de Q3.1 donne un contrôle rapide. Il suffit de la multiplier par $2F$ et d’utiliser la technologie.

$$p_1Y_1=2p_2F$$

Au point choisi, la recette vaut deux fois la facture de bien 2. Le profit correspond alors à cette facture. Il est exprimé dans les mêmes unités monétaires que les prix.

### Q3.4

> [!INDICATION]
> Recenser ce que possède chaque consommateur. Évaluer sa dotation et la part du profit correspondant à ses droits dans la firme.

> [!INDICATION]
> Insérer le revenu obtenu dans les expressions de la première partie, puis simplifier en utilisant le prix relatif.

#### Solution

Chaque consommateur possède $16$ unités du bien 2 et reçoit un centième du profit. Son revenu nominal vaut

$$R(p_1,p_2)=16p_2+\frac{\pi(p_1,p_2)}{100}$$

Ainsi, son revenu en unités du bien 2 vaut $16+s^2/4$. Les demandes individuelles s’obtiennent par substitution dans les demandes trouvées en Q1.5.

$$\boxed{x_1(p_1,p_2)=\frac{2}{5s}\left(16+\frac{s^2}{4}\right)}$$

$$\boxed{x_2(p_1,p_2)=\frac35\left(16+\frac{s^2}{4}\right)}$$

En prenant le bien 2 comme unité du budget et en incluant dotation et dividendes, on obtient

$$sx_1+x_2\le16+\frac{s^2}{4}$$

### Q3.5

> [!INDICATION]
> Écrire un bilan physique pour chaque bien. Faire figurer la firme à la place qui correspond à son rôle sur chacun des deux marchés.

> [!INDICATION]
> Exprimer toutes les quantités en fonction de $s$. Comparer les équations obtenues après simplification.

#### Solution

Le bien 1 est produit par la firme. Le bien 2, doté à raison de $16$ unités par consommateur, sert aussi d’intrant. Les deux équations d’équilibre sont

$$100x_1=Y_1$$

$$100x_2+X_2^F=1600$$

En remplaçant par les fonctions de demande et d’offre, l’équation du bien 1, multipliée par $s>0$, devient

$$40\left(16+\frac{s^2}{4}\right)=50s^2$$

L’équation du bien 2 devient

$$60\left(16+\frac{s^2}{4}\right)+25s^2=1600$$

Chacune se ramène à $40s^2=640$. Comme $s>0$ et que le prix du bien 2 est normalisé à $1$, le prix d’équilibre est

$$\boxed{p_1^*=4}$$

**Rappel de cours.** La loi de Walras relie les excès de demande en valeur. Ici, en notant $F=X_2^F$, l’identité suivante découle de la somme des budgets saturés des consommateurs et de la définition du profit.

$$p_1(100x_1-Y_1)+p_2(100x_2+F-1600)=0$$

Les dépenses des ménages totalisent $1600p_2+\pi$. La firme crée un revenu net égal à $p_1Y_1-p_2F$. Ces deux écritures expliquent pourquoi la vérification d’un marché implique l’équilibre de l’autre à prix positifs. En Q3.5, les deux équations physiques donnent directement le même contrôle.

### Q3.6

> [!INDICATION]
> Réutiliser les fonctions trouvées en Q3.1 à Q3.4. Vérifier que les quantités agrégées et les quantités individuelles sont exprimées à la bonne échelle.

#### Solution

On substitue $s=4$ et $p_2^*=1$ dans les expressions précédentes. Le revenu de chaque consommateur vaut $20$ en unités du numéraire, dont $4$ de dividendes.

$$
\begin{array}{l|c|l}
\text{Grandeur} & \text{Calcul à l’équilibre} & \text{Valeur} \\
\hline
\text{Consommation individuelle }x_1^* & 2R/(5p_1^*) & \textbf{2 unités de bien 1} \\
\text{Consommation individuelle }x_2^* & 3R/(5p_2^*) & \textbf{12 unités de bien 2} \\
\text{Offre }Y_1^* & 50s & \textbf{200 unités de bien 1} \\
\text{Demande de facteur }X_2^{F*} & 25s^2 & \textbf{400 unités de bien 2} \\
\text{Profit }\pi^* & 25(p_1^*)^2/p_2^* & \textbf{400 unités du numéraire}
\end{array}
$$

La consommation agrégée du bien 2 absorbe $1200$ unités. La production du bien 1 utilise les $400$ restantes.

Le bien 1 coûte $8$ unités du numéraire à chaque consommateur et le bien 2 en coûte $12$. La firme a une recette de $800$ et un coût de $400$. Le profit finance les $100$ dividendes de $4$.

### Q3.7

> [!INDICATION]
> Rechercher le théorème du bien-être qui s’applique à une allocation concurrentielle. Vérifier la non-satiété locale des préférences.

> [!INDICATION]
> Pour construire une preuve directe, valoriser une allocation alternative aux prix d’équilibre et encadrer les dépenses totales.

#### Solution

**L’allocation concurrentielle est un optimum de Pareto.** Aux prix d’équilibre, notés $p^*=(p_1^*,p_2^*)$, tout panier strictement préféré au panier choisi coûte plus que le revenu individuel $R^*$. Un panier au moins aussi bon coûte au moins $R^*$, car un coût strictement inférieur laisserait une marge budgétaire permettant d’améliorer le panier grâce à la non-satiété locale. Une amélioration de Pareto exigerait donc des dépenses totales strictement supérieures à $100R^*$.

Pour toute allocation réalisable, notons $\widetilde F$ l’emploi du bien 2 et $\widetilde x^{\,j}$ le panier du consommateur $j$. Les contraintes de ressources imposent

$$\sum_j p^*\cdot\widetilde x^{\,j}\le p_1^*\,10\sqrt{\widetilde F}+p_2^*(1600-\widetilde F)$$

La firme maximise son profit aux prix $p^*$, donc

$$p_1^*\,10\sqrt{\widetilde F}-p_2^*\widetilde F\le \pi^*$$

Il s’ensuit que la valeur des consommations est au plus $1600p_2^*+\pi^*$, soit précisément $100R^*$. La contradiction établit l’optimalité, conformément au premier théorème de l’économie du bien-être.

**Rappel de cours.** Une amélioration de Pareto procure au moins autant d’utilité à chacun et strictement davantage à au moins une personne. La non-satiété locale de Cobb-Douglas vaut aussi sur les axes, puisqu’on peut augmenter légèrement les deux quantités pour obtenir un panier strictement préféré.

### Q3.8.1

> [!INDICATION]
> Traduire l’égalité imposée par le planificateur en choisissant un panier individuel commun.

> [!INDICATION]
> Écrire la disponibilité du bien 1 et répartir séparément la dotation totale en bien 2 entre consommation finale et production.

#### Solution

Les $100$ consommateurs reçoivent chacun le même panier $(x_1,x_2)$. L’État choisit simultanément ce panier et la quantité $F$ de bien 2 affectée à la production. Le programme est

$$\max_{x_1,x_2,F\ge 0}\ 100x_1^2x_2^3$$

sous les deux contraintes de ressources

$$100x_1\le10\sqrt F$$

$$100x_2+F\le1600$$

Les consommations individuelles apparaissent dans les contraintes à travers les quantités agrégées $100x_1$ et $100x_2$. Le facteur $F$ est aussi une quantité totale. Au coût physique minimal, produire $100x_1$ unités de bien 1 requiert $100x_1^2$ unités du bien 2.

Diviser le bilan en bien 2 par $100$ donne la frontière de consommation commune $x_2=16-x_1^2$.

### Q3.8.2

> [!INDICATION]
> Pour une quantité de facteur donnée, déterminer les plus grandes consommations individuelles compatibles avec les contraintes.

> [!INDICATION]
> Exprimer alors la somme d’utilités en une seule variable. Étudier sa dérivée et ses valeurs aux bornes.

#### Solution

L’ensemble réalisable est compact et l’objectif est continu. Par exemple, employer $100$ unités de facteur et donner le panier $(1,15)$ à chacun procure une utilité positive à tous.

À l’optimum, $x_1$ et $x_2$ sont donc positifs, ce qui entraîne la saturation des deux contraintes par croissance de $U$ à l’intérieur du quadrant. On obtient $x_1=\sqrt F/10$ et $x_2=(1600-F)/100$. L’objectif devient

$$S(F)=F\left(\frac{1600-F}{100}\right)^3$$

Sur l’intervalle $[0,1600]$, sa dérivée s’écrit

$$S'(F)=\frac{(1600-F)^2(1600-4F)}{100^3}$$

Elle est positive avant $F=400$ et négative pour $400<F<1600$. L’objectif est nul aux bornes et maximal uniquement pour $F=400$. L’allocation planifiée consacre **400 unités de bien 2 à la production de 200 unités de bien 1** et attribue **2 unités de bien 1 et 12 unités de bien 2 à chaque consommateur**.

La puissance deux de $x_1$ transforme la racine carrée de la technologie en un facteur linéaire $F$ dans l’objectif du planificateur. Après dérivation, le facteur $(1600-F)^2$ est strictement positif à l’intérieur de l’intervalle. Le signe de la dérivée dépend donc du seul facteur affine $1600-4F$.

Le plan consacre ainsi un quart de la dotation du bien 2 à la production. Au panier commun $(2,12)$, l’utilité individuelle vaut $6912$ et la somme des utilités vaut $691\,200$.

### Q3.8.3

> [!INDICATION]
> Examiner pourquoi l’équilibre concurrentiel est égalitaire, puis relier une hausse de la somme d’utilités à une amélioration de Pareto parmi les allocations égalitaires.

#### Solution

**Les deux allocations coïncident.** Ce résultat était prévisible. À l’équilibre concurrentiel, les consommateurs ont les mêmes préférences et le même revenu, donc ils choisissent tous l’unique panier optimal. L’allocation d’équilibre est ainsi égalitaire et, d’après Q3.7, efficace au sens de Pareto.

Parmi les allocations égalitaires, une somme d’utilités supérieure impliquerait une utilité supérieure pour chacun des 100 consommateurs. Ce serait une amélioration de Pareto. L’équilibre concurrentiel maximise donc la somme des utilités sous la contrainte d’égalité. Comme le programme du planificateur a un optimum unique, on retrouve exactement la même allocation.

La restriction aux allocations égalitaires garantit que les utilités de tous évoluent ensemble. C’est cette étape qui permet de déduire le maximum de la somme d’utilités à partir de l’efficacité de Pareto.

### Q3.9

> [!INDICATION]
> Reprendre la production et le calcul du revenu, puis étudier les demandes aux coins avec la fonction $W$.

> [!INDICATION]
> Traiter les deux préférences strictes et le prix d’indifférence. À l’indifférence, introduire un nombre entier de consommateurs pour chacun des coins.

> [!INDICATION]
> Vérifier que les nombres trouvés permettent d’équilibrer à la fois l’offre du bien produit et l’emploi du bien qui sert d’intrant.

#### Solution

Avec $W$, un prix nul rendrait l’utilité du consommateur non bornée sur son ensemble budgétaire. Les deux prix doivent donc être positifs. Prenons le bien 2 comme numéraire et notons $s=p_1/p_2$. En unités du bien 2, le revenu de chacun vaut

$$r(s)=16+\frac{s^2}{4}$$

Les coins du budget sont $A=(r(s)/s,0)$ et $B=(0,r(s))$. Ils procurent respectivement $(r(s)/s)^2$ et $r(s)$.

Comme le revenu est positif, le coin $A$ est strictement préféré si $r(s)>s^2$. La différence $r(s)-s^2$ est donnée par $16-3s^2/4$, positive sous le seuil $s_c=8/\sqrt3$.

- Si $s<s_c$, tout le bien 2 doit être utilisé par la firme, car aucun consommateur n’en demande. L’équilibre exigerait $25s^2=1600$, soit $s=8$, au-dessus du seuil.
- Si $s>s_c$, tous choisissent le coin en bien 2. La firme offre $50s>0$ unités de bien 1 et la demande agrégée de ce bien est nulle.
- Si $s=s_c$, chaque consommateur est indifférent entre $(s_c,0)$ et $(0,s_c^2)$. Si $n$ consommateurs choisissent le bien 1, l’équilibre de ce marché exige

$$ns_c=50s_c$$

Il faut donc $n=50$. Sur le marché du bien 2, les $50$ autres consommateurs absorbent $50s_c^2$ et la firme utilise $25s_c^2$. On vérifie

$$50s_c^2+25s_c^2=1600$$

**Il existe un équilibre concurrentiel au prix relatif unique $8/\sqrt3$.** Cinquante consommateurs choisissent chacun le panier tout en bien 1 et les cinquante autres choisissent chacun le panier tout en bien 2. L’identité des membres de chaque groupe est libre.

Au seuil, le revenu $r(s_c)$ vaut $64/3$ en unités du bien 2, valeur égale à $s_c^2$. Pour $p_2=1$, le détail de l’allocation et de la production permet de contrôler les deux équations du marché.

$$
\begin{array}{l|c}
\text{Élément} & \text{Valeur à l’équilibre} \\
\hline
\text{Panier individuel des }50\text{ consommateurs au coin en bien 1} & (8/\sqrt 3,0) \\
\text{Panier individuel des }50\text{ consommateurs au coin en bien 2} & (0,64/3) \\
\text{Offre totale de bien 1} & 400/\sqrt 3 \\
\text{Bien 2 utilisé comme facteur} & 1600/3 \\
\text{Bien 2 consommé par les ménages} & 3200/3 \\
\text{Profit de la firme en unités du numéraire} & 1600/3
\end{array}
$$

> [!METHODE]
> À l’indifférence, le nombre de ménages qui choisissent un coin peut varier entre zéro et cent, par pas d’une unité. La quantité agrégée compatible avec l’équilibre doit correspondre à un de ces nombres entiers. Ici le calcul donne exactement cinquante. Tous les ménages maximisent individuellement leur utilité, chacun avec un panier de coin, et l’allocation des biens entre ménages est asymétrique.

## Bilan

- **Prouver l’optimum avant de calculer la demande.** Vérifier l’existence et repérer les coins admissibles. Une condition de premier ordre détermine un candidat, dont la nature dépend de la courbure de l’objectif le long de la contrainte. Dans la partie 1, le logarithme permet de mobiliser la stricte concavité. Dans la partie 2, la convexité de l’objectif le long du budget conduit à comparer les extrémités.
- **Relier les deux problèmes du consommateur.** À prix fixés, inverser la valeur indirecte en revenu pour obtenir la dépense minimale. Lorsque la dépense est différentiable en prix, la dériver à utilité cible fixée. Au seuil $p_1=p_2\sqrt u$ de Q2.6, les deux branches de $D$ ont des dérivées différentes en $p_1$. On détermine alors les deux paniers compensés en comparant directement les coûts. Sur un dessin de variation de prix, l’effet de substitution relie les deux paniers au même niveau d’utilité. L’effet de revenu relie les deux paniers aux nouveaux prix.
- **Repérer les choix multiples et leurs conséquences.** La décroissance de la quantité taxée est progressive sur la branche en bien 1, puis la base taxable s’annule à la bascule vers le bien 2. Examiner le choix exact à l’indifférence pour distinguer un maximum fiscal d’un supremum.
- **Fermer les marchés et vérifier l’allocation obtenue.** Ajouter les dividendes aux budgets, puis écrire deux bilans physiques. L’efficacité de Pareto et l’égalité du panier Cobb-Douglas expliquent la coïncidence avec le planificateur égalitaire. Avec $W$, l’indifférence entre deux coins permet d’équilibrer les marchés en répartissant les $100$ consommateurs en deux groupes de $50$.

Les exercices les plus directement transposables sont la construction du panier compensé (Q1.9.2), la recherche d’un seuil de demande (Q2.4), l’équilibre avec emploi du bien de dotation comme intrant (Q3.5) et l’agrégation d’une demande à deux valeurs (Q3.9).
