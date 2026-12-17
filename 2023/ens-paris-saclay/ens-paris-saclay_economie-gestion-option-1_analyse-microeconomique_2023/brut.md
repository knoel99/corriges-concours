# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/82041fffc6583517fce86bc630871ad1588a68c5#diff-515f31112c1d26c36f6b646e4692a2ec88587df22836071e07be695378e3f68d) |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. La première partie étudie un consommateur à préférences Cobb-Douglas, ses demandes et les effets d’une baisse de prix. La deuxième étudie des choix en coin, puis leurs conséquences pour les recettes d’une taxe. La troisième détermine l’équilibre concurrentiel d’une économie avec production et le compare à une allocation planifiée.

## 1ère Partie

### Q1.1

#### Solution

Sur chacun des axes, l’utilité vaut zéro. Le panier $(R/(2p_1),R/(2p_2))$ est réalisable et procure une utilité strictement positive. **Tout panier optimal comporte donc des quantités strictement positives des deux biens.**

### Q1.2

#### Solution

Au panier optimal, $x_2>0$ d’après Q1.1. Si une portion du revenu était disponible, le consommateur pourrait augmenter $x_1$ tout en maintenant $x_2$, ce qui augmenterait strictement son utilité. **La contrainte budgétaire est saturée.**

$$p_1x_1+p_2x_2=R$$

### Q1.3

#### Solution

Prenons $A=(1,1)$ et $B=(2,2^{-2/3})$. Ces deux paniers sont indifférents selon $U$.

$$U(A)=U(B)$$

Selon $Z$, on obtient $Z(A)=2$ et $Z(B)=17/4$. Le panier $B$ est strictement préféré à $A$. **Les deux fonctions représentent des préférences différentes.**

### Q1.4

#### Solution

L’ensemble budgétaire est fermé et borné puisque les prix sont strictement positifs. La fonction $U$ est continue, donc elle y atteint un maximum. Pour $x_2>0$ fixé, $U$ est strictement convexe en $x_1$. La fonction d’utilité est donc non concave. Sur l’intérieur du quadrant, on utilise la transformation strictement croissante suivante.

$$\ln U(x_1,x_2)=2\ln x_1+3\ln x_2$$

Cette somme est strictement concave, ce qui établit la stricte quasi-concavité de $U$ sur les paniers strictement positifs. L’ensemble budgétaire est convexe. Si deux paniers intérieurs maximisaient l’utilité, leur milieu procurerait une valeur de $\ln U$ strictement supérieure. Les paniers sur les axes ont déjà été exclus en Q1.1. **Le maximum existe et il est unique.**

### Q1.5

#### Solution

À l’optimum intérieur, la pente de la courbe d’indifférence est celle de la droite budgétaire. En prenant le taux marginal de substitution en valeur positive, on obtient

$$\frac{2x_2}{3x_1}=\frac{p_1}{p_2}$$

La dépense en bien 1 vaut donc les deux tiers de la dépense en bien 2. Leur somme est égale à $R$. L’unique optimum donne les demandes marshalliennes suivantes.

$$\boxed{x_1(p_1,p_2,R)=\frac{2R}{5p_1}}$$

$$\boxed{x_2(p_1,p_2,R)=\frac{3R}{5p_2}}$$

### Q1.6

#### Solution

On substitue les deux demandes marshalliennes dans $U$.

$$V(p_1,p_2,R)=\left(\frac{2R}{5p_1}\right)^2\left(\frac{3R}{5p_2}\right)^3$$

$$\boxed{V(p_1,p_2,R)=\frac{108R^5}{3125p_1^2p_2^3}}$$

### Q1.7

#### Solution

Aux prix donnés, le revenu $R$ permet d’atteindre l’utilité cible $u$ si et seulement si $V(p_1,p_2,R)\ge u$.

Prolongée par zéro à l’origine, $V$ est continue et strictement croissante en $R$ de zéro à l’infini. La dépense minimale pour $u\ge0$ est donc l’unique revenu qui vérifie $V(p_1,p_2,R)=u$. L’inversion donne

$$\boxed{E(p_1,p_2,u)=5\left(\frac{u\,p_1^2p_2^3}{108}\right)^{1/5}}$$

### Q1.8

#### Solution

D’après le lemme de Shephard, la dérivée partielle de la dépense minimale par rapport au prix d’un bien, à utilité cible fixée, donne la demande hicksienne de ce bien. La fonction $E$ est différentiable par rapport aux deux prix positifs et le panier minimisant la dépense est unique. La dérivation donne

$$h_1(p_1,p_2,u)=\frac{2E(p_1,p_2,u)}{5p_1}$$

$$\boxed{h_1(p_1,p_2,u)=2\left(\frac{u}{108}\right)^{1/5}\left(\frac{p_2}{p_1}\right)^{3/5}}$$

$$h_2(p_1,p_2,u)=\frac{3E(p_1,p_2,u)}{5p_2}$$

$$\boxed{h_2(p_1,p_2,u)=3\left(\frac{u}{108}\right)^{1/5}\left(\frac{p_1}{p_2}\right)^{2/5}}$$

Pour $u=0$, le panier compensé est l’origine. Le troisième argument de la demande hicksienne est l’utilité cible. Si la cible est l’utilité obtenue avec le revenu $R$ aux prix considérés, la dualité donne, pour chaque bien $i$,

$$h_i(p_1,p_2,V(p_1,p_2,R))=x_i(p_1,p_2,R)$$

### Q1.9.1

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

### Q1.9.2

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

### Q1.9.3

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

## 2ème Partie

### Q2.1

#### Solution

La fonction $W(x_1,x_2)=x_1^2+x_2$ est continue et strictement croissante en chacun des biens sur le quadrant positif ou nul. Elle est quasi linéaire en bien 2. L’utilité marginale du bien 1, $2x_1$, est croissante, et celle du bien 2 vaut $1$. La fonction $W$ est convexe, strictement en $x_1$ et affine en $x_2$.

Les paniers $(1,0)$ et $(0,1)$ donnent chacun une utilité égale à $1$. Leur milieu donne seulement $3/4$. **La fonction $W$ n’est pas quasi concave et les préférences ne sont pas convexes.**

### Q2.2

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

### Q2.3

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

### Q2.4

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

### Q2.5

#### Solution

Le consommateur atteint le plus élevé des deux niveaux d’utilité calculés aux coins.

$$\boxed{I(p_1,p_2,R)=\max\left\{\left(\frac{R}{p_1}\right)^2,\frac{R}{p_2}\right\}}$$

Cette fonction est continue et strictement croissante en $R$. Au seuil de revenu, les dérivées à gauche et à droite valent respectivement $1/p_2$ et $2/p_2$.

### Q2.6

#### Solution

Le coût est minimal au plus petit revenu permettant d’atteindre la cible $u\ge0$. D’après Q2.5, la cible est accessible dès que l’un des deux revenus suivants est disponible, à savoir $p_1\sqrt u$ pour le coin en bien 1 et $p_2u$ pour le coin en bien 2.

$$\boxed{D(p_1,p_2,u)=\min\{p_1\sqrt u,p_2u\}}$$

Posons $u_c=(p_1/p_2)^2$. Pour $0<u<u_c$, le coin en bien 2 coûte moins cher. Pour $u>u_c$, le coin en bien 1 coûte moins cher. À $u=u_c$, les deux coins minimisent la dépense.

Si un panier procurait une utilité strictement supérieure à la cible, on pourrait réduire un peu une quantité positive et économiser tout en atteignant encore la cible. Sur l’arc $W=u$, la dépense $p_1x_1+p_2(u-x_1^2)$ est strictement concave en $x_1$, ce qui exclut tout panier mixte parmi les minimiseurs. Pour $u=0$, le panier de dépense minimale est l’origine.

### Q2.7.1

#### Solution

Notons $q=p_1(1+t)$ le prix payé pour le bien 1 et $\bar q=\sqrt{Rp_2}$ le prix qui égalise les utilités des deux coins. Une hausse de $q$ fait pivoter le budget autour du coin en bien 2 et réduit l’abscisse $R/q$ du coin en bien 1.

- Si $q<\bar q$, le choix est $(R/q,0)$. Localement à utilité constante, le consommateur choisit toujours le coin en bien 1 et sa demande compensée vaut $\sqrt u$. L’effet de substitution local est nul. La baisse de $x_1$ traduit la diminution du pouvoir d’achat, et $x_2$ vaut zéro sur cette branche.
- Si $q>\bar q$, le choix est $(0,R/p_2)$. Les effets locaux de substitution et de revenu sont tous deux nuls pour cette hausse de prix.
- Au seuil, la demande comporte deux paniers distincts. Le passage de part et d’autre implique une bascule d’un coin à l’autre, que l’équation différentielle de Slutsky ne décrit pas.

Pour une hausse finie, la décomposition de Hicks se construit en comparant les coûts des deux coins aux nouveaux prix pour l’utilité initiale. Si le prix initial $q_a$ est strictement inférieur à $\bar q$, la cible vaut $u_a=(R/q_a)^2$. Le prix de bascule compensé $p_2\sqrt{u_a}$ est alors supérieur à $\bar q$.

Entre ces deux seuils, la demande effective est déjà au coin en bien 2, tandis que le panier compensé reste le panier initial en bien 1. L’effet de revenu explique alors la bascule. Au-delà du seuil compensé, le panier compensé bascule aussi vers le bien 2, ce qui donne un effet de substitution non nul. L’effet de revenu ramène alors la quantité de bien 2 de $u_a$ à $R/p_2$. Au seuil compensé, les deux coins minimisent la dépense.

Si le consommateur achetait initialement le seul bien 2, les deux effets sont nuls. Si $q_a=\bar q$ et qu’il avait choisi le bien 1, toute hausse stricte conduit au panier $(0,R/p_2)$, dont le coût compensé vaut $R$. La bascule tient alors entièrement à l’effet de substitution.

### Q2.7.2

#### Solution

Un choix initial avec $x_1>0$ suppose $p_1\le\bar q$. Posons

$$t_c=\frac{\sqrt{Rp_2}}{p_1}-1$$

Ce taux égalise les niveaux d’utilité des coins. Pour $0\le t<t_c$, la consommation de bien 1 vaut $R/[p_1(1+t)]$ et le prélèvement par unité vaut $p_1t$. La recette $T$ s’écrit

$$\boxed{T(t)=\frac{Rt}{1+t}}$$

La dérivée vaut $R/(1+t)^2$, strictement positive. Pour $t>t_c$, le consommateur choisit le coin en bien 2 et la recette vaut zéro. À $t=t_c$, la recette vaut $Rt_c/(1+t_c)$ si le consommateur choisit le bien 1 et zéro s’il choisit le bien 2. Si $t_c=0$, les recettes sont nulles à tout taux.

### Q2.7.3

#### Solution

En retenant la **maximisation des recettes**, supposons d’abord $t_c>0$. La limite de la recette lorsque le taux tend vers $t_c$ par valeurs inférieures est

$$\boxed{\frac{Rt_c}{1+t_c}=R\left(1-\frac{p_1}{\sqrt{Rp_2}}\right)}$$

Si le consommateur choisit le bien 1 à l’indifférence, l’État fixe $t=t_c$ et atteint cette recette maximale. Si le consommateur choisit le bien 2 à l’indifférence, cette recette est un supremum. L’État peut s’en approcher avec un taux strictement inférieur à $t_c$. Lorsque $t_c\le0$, chaque taux admissible rapporte zéro.

### Q2.7.4.1

#### Solution

La fonction $W_\theta(x_1,x_2)=x_1^2+\theta x_2$ est strictement convexe le long du budget en fonction de $x_1$. Le coin en bien 1 procure $(R/q)^2$. Le coin en bien 2 procure $\theta R/p_2$. Pour un taux fixé, posons

$$\theta_c(t)=\frac{Rp_2}{p_1^2(1+t)^2}$$

Pour $\theta<\theta_c(t)$, le bien 1 est choisi et la recette vaut $Rt/(1+t)$. Pour $\theta>\theta_c(t)$, le bien 2 est choisi et la recette vaut zéro. À l’égalité, ces deux recettes sont possibles selon le choix du consommateur. **À taux positif donné, la recette décroche lorsque $\theta$ franchit le seuil.** À $t=0$, elle vaut zéro pour tout $\theta$.

### Q2.7.4.2

#### Solution

Le nouveau taux d’indifférence est

$$t_\theta=\frac{1}{p_1}\sqrt{\frac{Rp_2}{\theta}}-1$$

Il décroît avec $\theta$. Tant que $t_\theta>0$, le taux optimal est $t_\theta$ si le consommateur choisit le bien 1 au seuil. Si le consommateur choisit le bien 2 au seuil, les taux qui s’approchent de $t_\theta$ par valeurs inférieures donnent une recette arbitrairement proche du supremum. Lorsque $\theta\ge Rp_2/p_1^2$, chaque taux admissible rapporte zéro. Le supremum des recettes sur les taux admissibles, noté $T_{\sup}(\theta)$, vaut

$$\boxed{T_{\sup}(\theta)=R\max\left\{0,1-p_1\sqrt{\frac{\theta}{Rp_2}}\right\}}$$

## 3ème Partie

### Q3.1

#### Solution

Notons $F=X_2^F$ la quantité de bien 2 employée par la firme, et $s=p_1/p_2$ le prix relatif. Pour des prix positifs, la firme maximise $10p_1\sqrt F-p_2F$ sur $F\ge0$.

En posant $z=\sqrt F$, le profit devient le trinôme strictement concave $10p_1z-p_2z^2$. Son sommet se situe à $z=5s>0$. Ainsi,

$$\boxed{X_2^F(p_1,p_2)=25s^2}$$

### Q3.2

#### Solution

La quantité offerte est le niveau de production obtenu avec la demande optimale de facteur.

$$Y_1(p_1,p_2)=10\sqrt{25s^2}$$

$$\boxed{Y_1(p_1,p_2)=50s}$$

### Q3.3

#### Solution

Le profit est la valeur de l’offre de bien 1 diminuée de la dépense en bien 2. On remplace l’offre et la demande de facteur par leur niveau optimal.

$$\pi(p_1,p_2)=50p_1s-25p_2s^2$$

$$\boxed{\pi(p_1,p_2)=\frac{25p_1^2}{p_2}}$$

### Q3.4

#### Solution

Chaque consommateur possède $16$ unités du bien 2 et reçoit un centième du profit. Son revenu nominal vaut

$$R(p_1,p_2)=16p_2+\frac{\pi(p_1,p_2)}{100}$$

Ainsi, son revenu en unités du bien 2 vaut $16+s^2/4$. Les demandes individuelles s’obtiennent par substitution dans les demandes trouvées en Q1.5.

$$\boxed{x_1(p_1,p_2)=\frac{2}{5s}\left(16+\frac{s^2}{4}\right)}$$

$$\boxed{x_2(p_1,p_2)=\frac35\left(16+\frac{s^2}{4}\right)}$$

### Q3.5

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

### Q3.6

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

### Q3.7

#### Solution

**L’allocation concurrentielle est un optimum de Pareto.** Aux prix d’équilibre, notés $p^*=(p_1^*,p_2^*)$, tout panier strictement préféré au panier choisi coûte plus que le revenu individuel $R^*$. Un panier au moins aussi bon coûte au moins $R^*$, car un coût strictement inférieur laisserait une marge budgétaire permettant d’améliorer le panier grâce à la non-satiété locale. Une amélioration de Pareto exigerait donc des dépenses totales strictement supérieures à $100R^*$.

Pour toute allocation réalisable, notons $\widetilde F$ l’emploi du bien 2 et $\widetilde x^{\,j}$ le panier du consommateur $j$. Les contraintes de ressources imposent

$$\sum_j p^*\cdot\widetilde x^{\,j}\le p_1^*\,10\sqrt{\widetilde F}+p_2^*(1600-\widetilde F)$$

La firme maximise son profit aux prix $p^*$, donc

$$p_1^*\,10\sqrt{\widetilde F}-p_2^*\widetilde F\le \pi^*$$

Il s’ensuit que la valeur des consommations est au plus $1600p_2^*+\pi^*$, soit précisément $100R^*$. La contradiction établit l’optimalité, conformément au premier théorème de l’économie du bien-être.

### Q3.8.1

#### Solution

Les $100$ consommateurs reçoivent chacun le même panier $(x_1,x_2)$. L’État choisit simultanément ce panier et la quantité $F$ de bien 2 affectée à la production. Le programme est

$$\max_{x_1,x_2,F\ge 0}\ 100x_1^2x_2^3$$

sous les deux contraintes de ressources

$$100x_1\le10\sqrt F$$

$$100x_2+F\le1600$$

### Q3.8.2

#### Solution

L’ensemble réalisable est compact et l’objectif est continu. Par exemple, employer $100$ unités de facteur et donner le panier $(1,15)$ à chacun procure une utilité positive à tous.

À l’optimum, $x_1$ et $x_2$ sont donc positifs, ce qui entraîne la saturation des deux contraintes par croissance de $U$ à l’intérieur du quadrant. On obtient $x_1=\sqrt F/10$ et $x_2=(1600-F)/100$. L’objectif devient

$$S(F)=F\left(\frac{1600-F}{100}\right)^3$$

Sur l’intervalle $[0,1600]$, sa dérivée s’écrit

$$S'(F)=\frac{(1600-F)^2(1600-4F)}{100^3}$$

Elle est positive avant $F=400$ et négative pour $400<F<1600$. L’objectif est nul aux bornes et maximal uniquement pour $F=400$. L’allocation planifiée consacre **400 unités de bien 2 à la production de 200 unités de bien 1** et attribue **2 unités de bien 1 et 12 unités de bien 2 à chaque consommateur**.

### Q3.8.3

#### Solution

**Les deux allocations coïncident.** Ce résultat était prévisible. À l’équilibre concurrentiel, les consommateurs ont les mêmes préférences et le même revenu, donc ils choisissent tous l’unique panier optimal. L’allocation d’équilibre est ainsi égalitaire et, d’après Q3.7, efficace au sens de Pareto.

Parmi les allocations égalitaires, une somme d’utilités supérieure impliquerait une utilité supérieure pour chacun des 100 consommateurs. Ce serait une amélioration de Pareto. L’équilibre concurrentiel maximise donc la somme des utilités sous la contrainte d’égalité. Comme le programme du planificateur a un optimum unique, on retrouve exactement la même allocation.

### Q3.9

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

## Bilan

Avec l’utilité Cobb-Douglas, les parts du budget consacrées aux deux biens valent $2/5$ et $3/5$. Une baisse de moitié du seul prix du bien 2 double sa demande et laisse une variation totale nulle pour le bien 1. Une baisse de moitié des deux prix double les deux demandes par effet de revenu réel.

Avec $W$, les paniers optimaux sont des coins et les deux coins sont optimaux au seuil. Cette discontinuité explique le décrochage des recettes fiscales. Dans l’économie de production, l’équilibre Cobb-Douglas coïncide avec l’allocation planifiée égalitaire. L’économie à préférences $W$ s’équilibre au prix d’indifférence, grâce au choix de coins différents par deux groupes de cinquante consommateurs.
