# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

La composition dure quatre heures, sans document ni calculatrice. Elle propose un problème en deux parties et 25 sous-questions. Les tracés demandés portent sur les courbes d'indifférence et les droites de budget. On attend une construction qualitative, avec les pentes, les points de tangence et le sens des déplacements.

La première partie part de la représentation ordinale des préférences pour arriver à la décomposition de Slutsky. Les questions sur les transformations de l'utilité, les seuils et le domaine se traitent rapidement. Les calculs de demandes marshalliennes et hicksiennes demandent davantage de soin, car ils alimentent toute l'étude de la variation de prix.

La seconde partie fait passer de l'optimisation individuelle aux conditions de marché. Les deux autarcies reprennent le même raisonnement avec les technologies interverties. Il faut garder du temps pour l'ouverture, où les volumes choisis par les firmes à rendements constants se lisent dans les équations d'équilibre. Un repère est de consacrer environ deux heures à chaque partie et de réserver, dans la seconde, au moins trois quarts d'heure au libre-échange.

## Première Partie

Le modèle de Stone-Geary est un Cobb-Douglas appliqué aux quantités consommées au-dessus des seuils. À l'intérieur du domaine, le logarithme ramène le produit à une somme et simplifie les calculs de pente et d'optimum. Dans les questions de statique comparative, le revenu monétaire et l'utilité sont deux variables distinctes que l'on peut maintenir fixes tour à tour.

### Q1.1

> [!INDICATION]
> Pour quels paniers les deux bases des puissances sont-elles admissibles ? Évaluez aux prix donnés le panier qui rend les deux bases nulles.

#### Solution

Les $\gamma_i$ sont les **seuils de subsistance**. Le domaine économique est $x_i\geq\gamma_i$ pour chacun des biens. L'utilité dépend des quantités discrétionnaires $z_i=x_i-\gamma_i$ et elle vaut zéro dès que l'une d'elles est nulle. Aux prix positifs $p_1$ et $p_2$, la dépense minimale pour atteindre les deux seuils est

$$y_0=p_1\gamma_1+p_2\gamma_2.$$

Le changement de variables vers $z_1$ et $z_2$ place l'origine au panier de subsistance. Dans ces nouvelles coordonnées, le budget est $y-y_0$.

### Q1.2

> [!INDICATION]
> Fixez un niveau d'utilité positif et isolez la quantité du bien 2.

> [!INDICATION]
> Étudiez la forme et les limites de la courbe à partir de la puissance de $x_1-\gamma_1$. Augmentez ensuite le niveau d'utilité à abscisse donnée.

#### Solution

Pour un niveau $u>0$, la courbe d'indifférence est donnée par

$$x_2=\gamma_2+u^{1/\alpha_2}(x_1-\gamma_1)^{-\alpha_1/\alpha_2}.$$

Elle est **strictement décroissante et strictement convexe**, avec $x_1=\gamma_1$ comme asymptote verticale et $x_2=\gamma_2$ comme asymptote horizontale. À abscisse fixée, la courbe la plus haute donne l'utilité la plus élevée. Le niveau zéro réunit les deux demi-droites issues de $(\gamma_1,\gamma_2)$ sur le bord du domaine.

Schéma qualitatif du domaine. Les lettres repèrent deux courbes avec $u_b>u_a$.

```text
    ↑ x₂
    │  a      b
    │   a      b
    │   a       b
    │    a       bb
    │    a         bbb
    │     aa          bbbb
    │       aa            bbbbbb
    │         aaa               bbbbbbbbb
    │            aaaaaaaaa
    │                     aaaaaaaaaaaaaaa
 γ₂ └────────────────────────────────────→ x₁
    γ₁
```

Pour comprendre la convexité, posez $\beta=\alpha_1/\alpha_2>0$ et $K=u^{1/\alpha_2}$. La valeur absolue de la pente vaut $\beta K/(x_1-\gamma_1)^{\beta+1}$. Elle diminue à mesure que l'on se déplace vers la droite. Le consommateur est donc prêt à céder de moins en moins de bien 2 pour un supplément de bien 1 quand il possède déjà davantage de bien 1 sur la même courbe d'indifférence.

> [!METHODE]
> Pour construire une carte d'indifférence, placez d'abord les asymptotes, puis ordonnez deux courbes à une même abscisse. La pente négative donne le sens des compensations entre les biens.

### Q1.3

> [!INDICATION]
> Vérifiez la monotonie et le domaine du logarithme. Testez le classement d'une paire de paniers et le sort des paniers qui ont la même utilité.

#### Solution

**Oui sur le domaine d'utilité strictement positive.** Le logarithme est strictement croissant et conserve les comparaisons, y compris les indifférences. Le logarithme réel est indéfini pour $U=0$. La convention $\ln 0=-\infty$ prolonge la représentation à ce bord si l'on accepte les valeurs étendues.

Le test ordinal porte sur les paniers classés, même si l'écart numérique entre leurs utilités change. À l'intérieur, le logarithme s'écrit $\alpha_1\ln z_1+\alpha_2\ln z_2$. Cette forme additive permet de dériver chaque terme séparément.

### Q1.4

> [!INDICATION]
> Reprenez la comparaison de Q1.3 en tenant compte du signe qui précède le logarithme.

#### Solution

**Non.** Sur le domaine où $U>0$, la fonction $t\mapsto-\ln t$ est strictement décroissante. Elle conserve les indifférences et inverse les préférences strictes. La formule réelle est indéfinie au bord où $U=0$.

Sur un ensemble de paniers d'utilité positive, le panier qui minimise $U$, s'il existe, maximise donc $X$.

### Q1.5

> [!INDICATION]
> Regardez ce que $Z$ fait à deux paniers situés sur une même courbe de niveau de $U$.

> [!INDICATION]
> Utilisez la courbe de Q1.2 et suivez le produit $x_1x_2$ vers ses deux asymptotes. Étudiez aussi le cas où les seuils sont tous deux nuls.

#### Solution

Pour conserver les indifférences, $Z$ doit être constante sur chaque courbe de niveau de $U$. Il faudrait donc que $x_1x_2$ y soit constant.

Si $\gamma_2>0$, ce produit tend vers l'infini le long d'une courbe d'utilité positive quand $x_1$ tend vers l'infini. Si $\gamma_1>0$, le même argument vaut quand $x_2$ tend vers l'infini.

Si les deux seuils sont nuls, sur la courbe de niveau $u>0$, on a

$$x_1x_2=u^{1/\alpha_2}x_1^{1-\alpha_1/\alpha_2}.$$

Le produit y est constant exactement quand $\alpha_1=\alpha_2$. Si leur valeur commune est $a$, alors $Z=U+U^{1/a}$, transformation strictement croissante.

**Les deux ordres coïncident exactement dans le cas $\gamma_1=\gamma_2=0$ et $\alpha_1=\alpha_2$.**

Un test concret consiste à prendre des seuils nuls et des exposants respectifs de 2 et 1. Les paniers $(1,4)$ et $(2,1)$ donnent la même utilité, 4. Leurs produits $x_1x_2$ valent respectivement 4 et 2, de sorte que $Z$ classe le premier au-dessus du second.

> [!METHODE]
> Pour réfuter une représentation du même ordre, cherchez d'abord une indifférence rompue. Une vérification des signes des utilités marginales indique si chaque bien est désirable, mais laisse ouvertes les comparaisons entre paniers.

### Q1.6

> [!INDICATION]
> Cherchez une transformation croissante qui divise les deux exposants par une même constante.

#### Solution

**Oui, comme normalisation ordinale.** En posant $s=\alpha_1+\alpha_2$, la transformation strictement croissante $U\mapsto U^{1/s}$ donne

$$U^{1/s}=z_1^{\alpha_1/s}z_2^{\alpha_2/s}.$$

Les nouveaux exposants somment à un et l'ordre des préférences est conservé.

La division commune par $s$ préserve le rapport des exposants. C'est ce rapport qui figure dans la pente d'une courbe d'indifférence et dans le rapport entre les dépenses discrétionnaires à l'optimum. La normalisation identifie donc directement chaque exposant à une part de cette dépense.

### Q1.7

> [!INDICATION]
> Examinez d'abord si le panier avec une coordonnée nulle appartient au domaine. Comparez ensuite l'utilité de ce panier à celle d'un panier qui dépasse les deux seuils.

#### Solution

Une consommation nulle du bien $i$ est admissible seulement si $\gamma_i=0$ et si les seuils sont finançables. Elle donne une utilité nulle. Lorsque $y>y_0$, un panier avec les deux quantités discrétionnaires positives est accessible et domine tout panier d'utilité nulle. **À l'optimum, $x_i=0$ est donc possible uniquement lorsque $y=y_0$ et $\gamma_i=0$.**

### Q1.8

> [!INDICATION]
> Comparez le revenu à la dépense de subsistance. Si le budget permet de dépasser les seuils, essayez de construire un panier qui les dépasse tous les deux.

#### Solution

Si $y>y_0$, toute solution en coin au sens de l'énoncé a une utilité nulle, alors qu'un panier intérieur procure une utilité positive. **L'optimum est intérieur par rapport aux seuils.** Si $y=y_0$, le seul panier admissible est $(\gamma_1,\gamma_2)$. Pour $y<y_0$, l'ensemble budgétaire dans le domaine économique est vide.

Une construction explicite, pour $R=y-y_0>0$, consiste à consacrer $R/2$ à chaque achat au-delà du seuil. Le panier suivant fournit un témoin de l'existence d'une utilité positive.

$$(x_1,x_2)=\left(\gamma_1+\frac{R}{2p_1},\gamma_2+\frac{R}{2p_2}\right).$$

> [!METHODE]
> Avant de résoudre des conditions du premier ordre, comparez tout panier de bord à un témoin intérieur. Ici, cette comparaison justifie l'usage du logarithme à l'optimum dès que $R>0$.

### Q1.9.1

> [!INDICATION]
> Placez les frontières du domaine et les extrémités du segment budgétaire. Puis déplacez une courbe d'indifférence jusqu'au dernier contact avec ce segment.

#### Solution

Pour $y>y_0$, la droite budgétaire a pour pente $-p_1/p_2$. Dans le domaine, elle joint $(\gamma_1,(y-p_1\gamma_1)/p_2)$ à $((y-p_2\gamma_2)/p_1,\gamma_2)$. L'équilibre $A=(x_1^*,x_2^*)$ est le point de tangence de ce segment avec la courbe d'indifférence accessible la plus haute. On y a

$$\frac{\alpha_1(x_2^*-\gamma_2)}{\alpha_2(x_1^*-\gamma_1)}=\frac{p_1}{p_2}.$$

Schéma qualitatif. Les points médians figurent le budget et les lettres « o » la courbe d'indifférence.

```text
    ↑ x₂
    │·       o
    │ ···     o
    │    ···   o
    │       ··· oo
    │          ···o
    │             ·ooo
    │                ·oAo
    │                    oooo
    │                       ·ooooooo
    │                          ···  oooooooo
    │                             ···
    │                                ···
 γ₂ └───────────────────────────────────────→ x₁
    γ₁
```

En valeur absolue, la pente du budget donne la quantité de bien 2 à céder sur le marché pour obtenir une unité supplémentaire de bien 1. La pente de la courbe d'indifférence mesure ce que le consommateur accepte de céder à la marge. Ce taux marginal de substitution décroît strictement le long du budget intérieur lorsque $x_1$ augmente. Il n'y a donc qu'une tangence.

### Q1.9.2

> [!INDICATION]
> Tracez la frontière créée par la quantité imposée et localisez-la par rapport au point $A$.

> [!INDICATION]
> Suivez le budget à partir de $A$ vers la droite. Comparez la pente du budget à celle de la courbe d'indifférence au point que vous étudiez.

#### Solution

La verticale $x_1=X_1$ coupe le segment budgétaire à droite de $A$. Si $X_1$ est un minimum imposé, seule la partie à droite de cette verticale demeure accessible.

Sur le budget, à droite de $A$, une hausse de $x_1$ réduit $x_2$. Le taux marginal de substitution du bien 1 au bien 2 devient inférieur à $p_1/p_2$. L'utilité y décroît avec la quantité du bien 1.

L'optimum est donc à l'intersection $B$ de la verticale et du budget, aussi bien pour un minimum que pour une quantité exacte imposée.

$$\boxed{B=\left(X_1,\frac{y-p_1X_1}{p_2}\right)}$$

Le bien 2 reste consommé au-delà de $\gamma_2$ par l'inégalité de l'énoncé. **La consommation du bien 1 augmente, celle du bien 2 diminue et l'utilité baisse strictement.** La nouvelle courbe d'indifférence, qui passe par $B$, est plus basse que celle de $A$ et sa pente en $B$ est moins négative que celle du budget.

Schéma qualitatif. Les signes « + » figurent la courbe de $B$ et les « o » celle de $A$.

```text
    ↑ x₂
    │·    +  o                    ┆
    │ ··· +   o                   ┆
    │    ··+   o                  ┆
    │       +·· oo                ┆
    │        + ···o               ┆
    │         +   ·ooo            ┆
    │          ++    ·oAo         ┆
    │            +++     oooo     ┆
    │               ++++    ·ooooooo
    │                   ++++++++··┆ oooooooo
    │                           ++B+++++++++
    │                             ┆  ···
 γ₂ └─────────────────────────────┴─────────→ x₁
    γ₁                            X₁
```

Pour retrouver le sens de variation par le calcul, écrivons $z_2=(R-p_1z_1)/p_2$ sur la droite, avec $R=y-y_0$. La dérivée du logarithme de l'utilité le long de cette droite est

$$\frac{d\ln U}{dz_1}=\frac{\alpha_1}{z_1}-\frac{\alpha_2p_1}{R-p_1z_1}.$$

Le premier terme diminue et le second est retranché en valeur croissante. Cette dérivée s'annule en $A$ et est strictement négative à droite de $A$. Pour un minimum de consommation, tout déplacement supplémentaire vers la droite à partir de $B$ abaisse donc encore l'utilité. L'extrémité où $x_2=\gamma_2$ donne une utilité nulle.

> [!PIEGE]
> La frontière pertinente est la verticale de quantité imposée. À son intersection avec le budget, une courbe d'indifférence optimale peut couper le budget sans y être tangente.

### Q1.10.1

> [!INDICATION]
> Payez d'abord les deux seuils, puis écrivez la contrainte sur les quantités supplémentaires.

> [!INDICATION]
> Maximisez le logarithme et multipliez chacune des conditions du premier ordre par la quantité discrétionnaire correspondante. Leur somme permet d'isoler le multiplicateur.

#### Solution

Avec $\alpha_1+\alpha_2=1$, posons $R=y-y_0>0$. Le budget est saturé, et l'optimum maximise $\alpha_1\ln z_1+\alpha_2\ln z_2$ sous $p_1z_1+p_2z_2=R$ et $z_i>0$. Le critère est strictement concave. Les conditions du premier ordre, pour le multiplicateur $\lambda$, donnent

$$\alpha_1=\lambda p_1z_1.$$

$$\alpha_2=\lambda p_2z_2.$$

En sommant, on obtient $\lambda R=1$. Les demandes marshalliennes sont

$$\boxed{x_1(p_1,p_2,y)=\gamma_1+\frac{\alpha_1R}{p_1}}$$

$$\boxed{x_2(p_1,p_2,y)=\gamma_2+\frac{\alpha_2R}{p_2}}$$

Le lagrangien qui conduit aux conditions précédentes s'écrit

$$\mathcal L=\alpha_1\ln z_1+\alpha_2\ln z_2+\lambda(R-p_1z_1-p_2z_2).$$

Annuler la dérivée en chaque $z_i$ revient à égaliser l'utilité marginale logarithmique par unité monétaire dépensée. On déduit $p_i z_i=\alpha_i R$. Comme chaque $\alpha_i$ est strictement positif, ces choix dépassent bien les seuils et utilisent exactement $R$.

> [!PIEGE]
> La part $\alpha_i$ porte sur le revenu après paiement des seuils. Pour calculer la dépense totale sur le bien $i$, ajoutez la composante $p_i\gamma_i$.

### Q1.10.2

> [!INDICATION]
> Substituez les quantités discrétionnaires optimales dans $U$ et regroupez les puissances du revenu disponible.

#### Solution

En substituant les demandes dans $U$, et en utilisant la somme unitaire des exposants, on obtient

$$\boxed{V(p_1,p_2,y)=\frac{R}{c(p_1,p_2)}}$$

où

$$c(p_1,p_2)=\left(\frac{p_1}{\alpha_1}\right)^{\alpha_1}\left(\frac{p_2}{\alpha_2}\right)^{\alpha_2}.$$

La substitution donne le produit $(\alpha_1 R/p_1)^{\alpha_1}(\alpha_2 R/p_2)^{\alpha_2}$. Le facteur $R$ sort du produit parce que les exposants normalisés somment à un. La grandeur $c$ s'interprète comme le coût d'une unité d'utilité supplémentaire dans la représentation normalisée, après financement de la subsistance. Elle servira à résoudre le problème inverse.

### Q1.10.3

> [!INDICATION]
> Fixez cette fois le niveau d'utilité et cherchez le panier le moins coûteux sur la courbe d'indifférence correspondante.

> [!INDICATION]
> Tirez de la condition de tangence un rapport entre les deux dépenses au-dessus des seuils. Utilisez ensuite le niveau d'utilité pour trouver leur somme.

#### Solution

Pour $u>0$, la minimisation de $y_0+p_1z_1+p_2z_2$ sous $z_1^{\alpha_1}z_2^{\alpha_2}\geq u$ impose $U=u$ à l'optimum. En exprimant $z_2=u^{1/\alpha_2}z_1^{-\alpha_1/\alpha_2}$, on minimise une dépense strictement convexe qui diverge aux deux extrémités de $z_1>0$. Sa condition de minimum est

$$\frac{p_1z_1}{p_2z_2}=\frac{\alpha_1}{\alpha_2}.$$

En notant $s=p_1z_1+p_2z_2$, on a $p_i z_i=\alpha_i s$ pour chacun des biens. La contrainte d'utilité donne $s=c(p_1,p_2)u$. Les demandes hicksiennes sont ainsi

$$\boxed{h_1(p_1,p_2,u)=\gamma_1+\frac{\alpha_1c(p_1,p_2)u}{p_1}}$$

$$\boxed{h_2(p_1,p_2,u)=\gamma_2+\frac{\alpha_2c(p_1,p_2)u}{p_2}}$$

Pour $u=0$, le panier le moins coûteux est $(\gamma_1,\gamma_2)$, ce que redonnent ces formules.

La contrainte d'utilité est saturée, car une utilité strictement supérieure à $u$ permettrait de réduire un achat et de payer moins. La condition de tangence s'interprète comme dans le problème marshallien. On égalise le taux marginal de substitution au prix relatif. Ici, la somme des dépenses discrétionnaires est inconnue et c'est la cible $u$ qui détermine cette somme.

### Q1.10.4

> [!INDICATION]
> Calculez le coût du panier hicksien aux prix donnés. Faites apparaître la dépense de subsistance et le coût des quantités supplémentaires.

#### Solution

La dépense totale aux demandes hicksiennes additionne le coût des seuils et la dépense discrétionnaire nécessaire pour atteindre $u$.

$$\boxed{E(p_1,p_2,u)=p_1\gamma_1+p_2\gamma_2+c(p_1,p_2)u}$$

On vérifie les deux problèmes l'un par l'autre. En injectant $u=V(p_1,p_2,y)$ dans la dépense minimale, on retrouve

$$E\bigl(p_1,p_2,V(p_1,p_2,y)\bigr)=y.$$

La dérivée de $c$ par rapport à $p_i$ vaut $\alpha_i c/p_i$. On peut donc vérifier directement que $\partial E/\partial p_i=h_i$ à utilité constante. À la marge, le coût d'une petite hausse du prix est la quantité compensée achetée du bien concerné, multipliée par la hausse du prix.

### Q1.11.1

> [!INDICATION]
> Repérez le point fixe de la droite de budget quand seul le prix du bien 1 change.

> [!INDICATION]
> Déplacez une droite parallèle au nouveau budget jusqu'à ce qu'elle touche la courbe d'indifférence initiale. Décomposez le déplacement du panier en passant par cette tangence.

#### Solution

Notons $p_1'>p_1$ le nouveau prix et supposons les seuils encore strictement finançables. La droite budgétaire pivote autour de $(0,y/p_2)$ et devient plus pentue. L'équilibre passe de $A$ à $C$. Pour décomposer ce déplacement, on trace la droite compensée, parallèle au nouveau budget et tangente à la courbe initiale en $B$.

| Droite | Construction dans le plan $(x_1,x_2)$ |
| --- | --- |
| Budget initial | Pente $-p_1/p_2$, ordonnée à l'origine $y/p_2$, tangence en $A$. |
| Budget compensé | Pente $-p_1'/p_2$, ordonnée à l'origine $E(p_1',p_2,U(A))/p_2$, tangence en $B$ sur la courbe de $A$. |
| Nouveau budget | Pente $-p_1'/p_2$, ordonnée à l'origine $y/p_2$, tangence en $C$ sur une courbe plus basse. |

**Substitution de $A$ à $B$.** À utilité constante, le bien 1 devient relativement plus cher. Le panier compensé contient moins de bien 1 et davantage de bien 2, d'après les demandes hicksiennes.

**Revenu de $B$ à $C$.** Au nouveau système de prix, on retire la compensation. Les deux biens sont normaux, donc leurs consommations diminuent.

Au total, $x_1$ diminue strictement. La demande de bien 2 diminue si $\gamma_1>0$ et reste constante si $\gamma_1=0$.

Schéma qualitatif pour $\gamma_1>0$. Le point $P$ est le pivot. Les signes « · », « : » et « ' » figurent les trois droites dans l'ordre du tableau. Les « o » et les signes « + » repèrent les courbes d'indifférence initiale et finale. Si $\gamma_1=0$, $C$ est à la même hauteur que $A$.

```text
  ↑ x₂
  ::       + o
  │ :      +  o
  │  ::    +  o
  │    :   +  o
  │     :: +   o
  │       :+   o
  P        +:  o
  │''··    + :  o
  │  ' ··· +  :: o
  │   ''  ··+   :o
  │     '   +···  o
  │      '' +   ···oB
  │        ' +     ··oo
  │         '+        :ooA
  │           +         :oooo
  │            C++       :: ·oooooooo
  │              '++++     ::   ···  ooooooooo
  │                '  +++++++++++++++++
  │                 ''        ::      ·+++++++
  └───────────────────────────────────────────→ x₁
```

Si le nouveau budget permet seulement d'atteindre les seuils, $C$ est leur point d'intersection. En dessous de ce budget, il n'y a plus de panier admissible.

Pour placer correctement la droite compensée, notez que le coût d'atteindre $U(A)>0$ augmente strictement lorsque $p_1$ augmente. Dans Q1.10.4, $p_1\gamma_1$ est non décroissant tandis que $c(p_1,p_2)U(A)$ croît strictement. La droite compensée doit donc être au-dessus du nouveau budget effectif.

> [!METHODE]
> La compensation hicksienne conserve l'utilité initiale. On peut aussi tracer la compensation de Slutsky en faisant passer la parallèle au nouveau budget par $A$, de façon à rendre le panier initial juste abordable. Pour une petite variation de prix, les deux décompositions coïncident au premier ordre.

### Q1.11.2

> [!INDICATION]
> Avant de dériver, précisez les variables maintenues fixes dans chacun des deux types de demande.

> [!INDICATION]
> Dans le terme hicksien, isolez la puissance de $p_1$ puis évaluez la dérivée à l'utilité du panier initial. Dans le terme de revenu, calculez la pente de la demande par rapport à $y$.

#### Solution

La dérivée marshallienne est la somme de la substitution à utilité constante et de l'effet de revenu dû à la perte de pouvoir d'achat. Pour une petite hausse $dp_1$, garder le panier initial coûte $x_1\,dp_1$ de plus.

En dérivant $h_1$ à $u$ fixé, puis en évaluant à $u=V(p_1,p_2,y)$, le terme de substitution est

$$\boxed{\frac{\partial h_1}{\partial p_1}(p_1,p_2,V)=-\frac{\alpha_1\alpha_2R}{p_1^2}}$$

En effet, $c/p_1$ est proportionnel à $p_1^{-\alpha_2}$, et $cV=R$. Le terme de revenu est

$$\boxed{-x_1\frac{\partial x_1}{\partial y}=-\frac{\alpha_1x_1}{p_1}}$$

Il est négatif, puisque le bien 1 est normal. La somme donne la dérivée que l'on obtient directement à partir de la demande marshallienne.

$$\boxed{\frac{\partial x_1}{\partial p_1}=-\frac{\alpha_1(y-p_2\gamma_2)}{p_1^2}}$$

On peut retrouver le signe du terme de revenu en dérivant l'identité entre demandes à utilité cible.

$$h_1(p_1,p_2,u)=x_1\bigl(p_1,p_2,E(p_1,p_2,u)\bigr).$$

En maintenant $u$ fixé, la règle de dérivation d'une composée donne

$$\frac{\partial h_1}{\partial p_1}=\frac{\partial x_1}{\partial p_1}+\frac{\partial x_1}{\partial y}\frac{\partial E}{\partial p_1}.$$

À l'utilité initiale, $\partial E/\partial p_1$ vaut la quantité $x_1$ du panier initial. En isolant la dérivée marshallienne, on retrouve l'équation donnée. Cette étape explique pourquoi la perte de revenu équivalente est mesurée sur la quantité totale $x_1$ et comprend les achats de subsistance du bien 1.

### Q1.11.3

> [!INDICATION]
> Étudiez la demande du bien 2 quand le prix du bien 1 augmente, d'abord à revenu fixé puis à utilité fixée. Que donne l'autre sens de variation croisée ?

#### Solution

À revenu nominal fixé, les effets croisés sont

$$\frac{\partial x_2}{\partial p_1}=-\frac{\alpha_2\gamma_1}{p_2}.$$

$$\frac{\partial x_1}{\partial p_2}=-\frac{\alpha_1\gamma_2}{p_1}.$$

Il y a **complémentarité brute** dans chaque sens où le seuil du bien dont le prix augmente est strictement positif. L'effet croisé est nul dans le sens correspondant à un seuil nul.

À utilité $u>0$ fixée, les deux dérivées croisées hicksiennes ont la même valeur strictement positive.

$$\frac{\partial h_2}{\partial p_1}=\frac{\alpha_1\alpha_2c(p_1,p_2)u}{p_1p_2}.$$

**Les biens sont des substituts au sens compensé.** La hausse du coût de la subsistance explique le signe de l'effet croisé marshallien.

On peut décomposer aussi l'effet croisé de $p_1$ sur $x_2$. En évaluant à l'utilité de départ, la substitution ajoute $\alpha_1\alpha_2 R/(p_1p_2)$, tandis que l'effet de revenu retranche $\alpha_2 x_1/p_2$.

Avec $x_1=\gamma_1+\alpha_1 R/p_1$, les termes en $R$ se compensent. Il reste l'effet de la hausse du coût du seuil $\gamma_1$. Si les deux seuils sont nuls, la dépense sur le bien 2 est une fraction fixe du revenu nominal et le prix du bien 1 est sans effet sur cette demande à revenu fixé.

## Deuxième Partie

Trois conditions s'articulent à l'équilibre concurrentiel. Les consommateurs affectent leur revenu aux biens finals, chaque firme maximise son profit aux prix donnés et les marchés égalisent les offres et les demandes. En autarcie, ces égalités s'écrivent dans chaque zone. Quand les deux biens finals sont échangés, leurs marchés s'équilibrent à l'échelle des deux zones réunies.

Le calcul le plus court repose sur la valeur des transactions. Les préférences impliquent des dépenses égales sur les deux biens, même lorsque les quantités et les prix diffèrent fortement. La recette par unité de facteur détermine si une firme linéaire peut être active. Sa quantité se fixe ensuite par l'équilibre des marchés.

### Q2.1.1

> [!INDICATION]
> Identifiez la valeur de la dotation de chaque ménage et les profits qui lui reviennent. Réutilisez ensuite les demandes de la première partie.

#### Solution

Le consommateur $j$ vend sa dotation de 100 unités du facteur 3 et reçoit la moitié des profits de chacune des firmes de la zone 1. Pour $j\in\{1,2\}$, son revenu est

$$m_j^1=100p_3^1+\frac{\pi_1^1+\pi_2^1}{2}.$$

Les deux consommateurs ont le même revenu. Ils consacrent chacun la moitié de leur budget à chaque bien final, d'après Q1.10.1 appliquée aux paramètres de la deuxième partie.

$$\boxed{x_{1j}^1=\frac{m_j^1}{2p_1^1}}$$

$$\boxed{x_{2j}^1=\frac{m_j^1}{2p_2^1}}$$

Pour passer des demandes individuelles aux marchés, additionnez sur les ménages. Avec $m^1$ le revenu individuel commun en zone 1, la demande agrégée du bien $i$ vaut $m^1/p_i^1$ pour chaque bien final.

### Q2.1.2

> [!INDICATION]
> Écrivez le profit de chaque firme en fonction de son emploi du facteur. Étudiez la forme de chacune de ces deux fonctions.

> [!INDICATION]
> Pour la technologie linéaire, discutez le signe de la recette par unité de facteur diminuée de son prix.

#### Solution

La firme 1 maximise $p_1^1\sqrt z-p_3^1 z$ sur $z\geq 0$. Pour des prix positifs, la stricte concavité donne un optimum unique où $p_1^1/(2\sqrt z)=p_3^1$. La demande de facteur, l'offre et le profit maximal sont

$$\boxed{x_{31}^1=\left(\frac{p_1^1}{2p_3^1}\right)^2}$$

$$\boxed{Y_1^1=\frac{p_1^1}{2p_3^1}}$$

$$\boxed{\pi_1^1=\frac{(p_1^1)^2}{4p_3^1}}$$

La firme 2 maximise $(2p_2^1-p_3^1)z$. Si $2p_2^1<p_3^1$, sa demande de facteur et son offre sont nulles. Si $2p_2^1=p_3^1$, toute demande $z\geq 0$ et l'offre associée $Y_2^1=2z$ sont optimales, avec profit nul. Dans le premier cas aussi, le profit maximal est nul. Si $2p_2^1>p_3^1$, le profit est non borné et il n'existe pas de choix optimal fini.

Pour calculer rapidement le profit de la première firme, multipliez sa condition du premier ordre par $z$. On obtient $p_3^1z=p_1^1\sqrt z/2$. Le coût absorbe la moitié de la recette au point optimal. Le profit maximal est donc l'autre moitié.

> [!PIEGE]
> La dotation totale de 200 unités impose une contrainte au marché du facteur. Dans son programme individuel, la firme concurrentielle prend les prix comme donnés et choisit son emploi du facteur sur $z\geq 0$. Pour une technologie linéaire à marge nulle, la condition de marché est indispensable pour fixer un volume précis.

### Q2.1.3

> [!INDICATION]
> Partez des deux marchés des biens finals. L'activité de la firme linéaire renseigne sur le rapport entre le prix du bien 2 et celui du facteur.

> [!INDICATION]
> Exprimez les ventes en valeur à partir des emplois du facteur. Combinez leur égalité avec la dotation totale de la zone.

#### Solution

Prenons $p_1^1=1$. Le prix du facteur est strictement positif, sans quoi la firme 1 a un profit non borné. Les revenus sont alors positifs, les deux biens finals sont demandés à l'équilibre et la firme linéaire est active. Son profit unitaire est nul, donc $p_3^1=2p_2^1$. L'égalité des dépenses agrégées sur les deux biens et l'équilibre du marché du facteur donnent

$$p_1^1Y_1^1=p_2^1Y_2^1.$$

$$x_{31}^1+x_{32}^1=200.$$

La condition de la firme 1 implique $p_1^1Y_1^1=2p_3^1x_{31}^1$, et celle de la firme 2 donne $p_2^1Y_2^1=p_3^1x_{32}^1$. On obtient $x_{32}^1=2x_{31}^1$. Les marchés sont alors soldés avec les grandeurs suivantes.

| Grandeur | Valeur d'équilibre en zone 1 |
| --- | --- |
| Prix du bien 2 | $p_2^1=\dfrac{1}{4\sqrt{200/3}}$ |
| Prix du facteur | $p_3^1=\dfrac{1}{2\sqrt{200/3}}$ |
| Facteur employé par les firmes 1 et 2 | $x_{31}^1=\dfrac{200}{3}$ et $x_{32}^1=\dfrac{400}{3}$ |
| Productions | $Y_1^1=\sqrt{\dfrac{200}{3}}$ et $Y_2^1=\dfrac{800}{3}$ |
| Profits | $\pi_1^1=\dfrac12\sqrt{\dfrac{200}{3}}$ et $\pi_2^1=0$ |
| Revenu de chaque consommateur | $m_j^1=\sqrt{\dfrac{200}{3}}$ |
| Consommations de chaque consommateur | $x_{1j}^1=\dfrac12\sqrt{\dfrac{200}{3}}$ et $x_{2j}^1=\dfrac{400}{3}$ |

Pour vérifier la cohérence des revenus, additionnons la valeur des dotations et les profits. La valeur dépensée par les firmes sur le facteur est exactement la valeur des 200 unités fournies par les ménages. Elle s'annule avec les coûts dans la somme, qui laisse apparaître la valeur des deux productions.

$$2m^1=p_1^1Y_1^1+p_2^1Y_2^1.$$

Comme les deux productions ont la même valeur, les achats des deux ménages épuisent chacune d'elles. La relation entre emplois du facteur et la dotation fixent les quantités. La productivité marginale de la firme 1 et la condition d'activité de la firme 2 fixent ensuite les deux prix relatifs.

### Q2.3.1

> [!INDICATION]
> Quelles données des ménages changent dans la zone 2 ? Reprenez le problème du consommateur avec les prix et les distributions de profits propres à cette zone.

#### Solution

En zone 2, chaque consommateur possède 200 unités du facteur et la moitié des deux firmes locales. Les revenus sont égaux entre eux. Pour $j\in\{1,2\}$,

$$m_j^2=200p_3^2+\frac{\pi_1^2+\pi_2^2}{2}.$$

Les préférences étant celles de la zone 1, les demandes restent de la forme

$$\boxed{x_{1j}^2=\frac{m_j^2}{2p_1^2}}$$

$$\boxed{x_{2j}^2=\frac{m_j^2}{2p_2^2}}$$

### Q2.3.2

> [!INDICATION]
> Pour chaque technologie de Q2.2, écrivez le profit en fonction du facteur. Identifiez celle qui demande une discussion par cas.

#### Solution

La firme 1 maximise $(p_1^2-p_3^2)z$. Si $p_1^2<p_3^2$, l'offre, la demande de facteur et le profit sont nuls. Si $p_1^2=p_3^2$, tout $z\geq 0$ et l'offre $Y_1^2=z$ associée sont optimaux, avec profit nul. Si $p_1^2>p_3^2$, le profit est non borné.

La firme 2 maximise $2p_2^2\sqrt z-p_3^2z$. À prix positifs, la stricte concavité donne un unique optimum, avec $\sqrt z=p_2^2/p_3^2$. On en déduit

$$\boxed{x_{32}^2=\left(\frac{p_2^2}{p_3^2}\right)^2}$$

$$\boxed{Y_2^2=\frac{2p_2^2}{p_3^2}}$$

$$\boxed{\pi_2^2=\frac{(p_2^2)^2}{p_3^2}}$$

Multipliez la condition d'optimalité par $z$ pour obtenir $p_3^2z=p_2^2\sqrt z$. On lit que le coût absorbe la moitié de la recette $2p_2^2\sqrt z$. Ce raccourci vaut pour les deux technologies en racine carrée, quel que soit le coefficient qui multiplie la racine.

### Q2.3.3

> [!INDICATION]
> Appliquez la méthode de Q2.1.3 en repérant quelle firme est linéaire dans cette zone.

> [!INDICATION]
> Retrouvez le prix relatif en utilisant la demande de facteur de la firme à productivité marginale décroissante.

#### Solution

Prenons $p_1^2=1$. La condition de profit maximal de la firme 1 impose $p_3^2\geq 1$. À ce prix du facteur, les ménages ont un revenu strictement positif et demandent les deux biens. La firme linéaire doit donc être active, ce qui impose $p_3^2=1$. Les dépenses agrégées sont égales sur les deux biens. Avec $p_1^2Y_1^2=p_3^2x_{31}^2$ et $p_2^2Y_2^2=2p_3^2x_{32}^2$, on obtient $x_{31}^2=2x_{32}^2$.

$$x_{31}^2+x_{32}^2=400.$$

Il en résulte les grandeurs d'équilibre suivantes.

| Grandeur | Valeur d'équilibre en zone 2 |
| --- | --- |
| Prix du bien 2 | $p_2^2=\sqrt{\dfrac{400}{3}}$ |
| Prix du facteur | $p_3^2=1$ |
| Facteur employé par les firmes 1 et 2 | $x_{31}^2=\dfrac{800}{3}$ et $x_{32}^2=\dfrac{400}{3}$ |
| Productions | $Y_1^2=\dfrac{800}{3}$ et $Y_2^2=2\sqrt{\dfrac{400}{3}}$ |
| Profits | $\pi_1^2=0$ et $\pi_2^2=\dfrac{400}{3}$ |
| Revenu de chaque consommateur | $m_j^2=\dfrac{800}{3}$ |
| Consommations de chaque consommateur | $x_{1j}^2=\dfrac{400}{3}$ et $x_{2j}^2=\sqrt{\dfrac{400}{3}}$ |

Le calcul du revenu individuel peut se faire directement à partir du prix du facteur et des profits. Le ménage reçoit 200 unités de valeur en vendant son facteur au prix unitaire de 1, puis touche la moitié du profit de la firme 2, soit $200/3$. Il dépense ainsi $400/3$ en valeur sur chacun des deux biens. Le prix relatif du bien 2 en autarcie est nettement plus faible en zone 1 qu'en zone 2. Ce repère aide à interpréter la direction des échanges obtenue à la question suivante.

### Q2.4.1

> [!INDICATION]
> Quels prix deviennent communs quand deux zones échangent un bien sans frais ? Précisez quels marchés vous ouvrez.

> [!INDICATION]
> Avec une ressource échangeable, comparez les deux recettes marginales constantes par unité du facteur. Vérifiez ce que chaque régime d'activité implique pour la valeur des productions mondiales.

> [!INDICATION]
> Pour un facteur local, raisonnez séparément sur les dotations des deux zones. Exprimez les deux offres mondiales en fonction du seul prix relatif et recherchez l'annulation du solde en valeur.

#### Solution

La question laisse ouverte la circulation du bien 3. Dans les deux cas, les prix des biens finals sont communs et on pose $p_1=1$ et $q=p_2>0$. Notons $S_i=Y_i^1+Y_i^2$ la production mondiale du bien $i$. Puisque chaque ménage dépense la moitié de son revenu sur chaque bien final, l'équilibre impose

$$S_1=qS_2.$$

Lorsque le marché du facteur est soldé, la somme des revenus des ménages vaut $S_1+qS_2$. L'égalité des valeurs de production suffit donc à solder les deux marchés des biens finals.

En effet, additionner les budgets des consommateurs revient à additionner tous les profits et toutes les ventes de facteur. Par l'équilibre du facteur, ces ventes compensent exactement le coût du facteur dans la somme des profits. La recette des firmes devient donc le pouvoir d'achat agrégé. En imposant $S_1=qS_2$, on obtient que la moitié du revenu total finance exactement chaque production en valeur. La répartition des revenus sert ensuite à calculer les quatre paniers.

**Échange des trois biens.** Il existe un prix commun $r=p_3$ pour la ressource. Aux optima des firmes à rendements constants, on doit avoir $r\geq\max(1,2q)$. Notons $a=x_{31}^1$ et $b=x_{32}^2$ les emplois de la ressource par les firmes à rendements décroissants.

$$a=\frac{1}{4r^2}.$$

$$b=\frac{q^2}{r^2}.$$

Ces deux demandes sont chacune au plus égales à $1/4$. Pour employer les 600 unités offertes, au moins une firme linéaire doit produire, ce qui impose $r=\max(1,2q)$.

Si $2q>1$, seule la firme linéaire du bien 2 emploie le reste du facteur. La production du bien 1 est au plus $1/2$, tandis que celle du bien 2 atteint au moins $1\,199$ unités. Puisque $q>1/2$, on a $S_1<qS_2$.

Si $2q<1$, seule la firme linéaire du bien 1 emploie le reste du facteur. On a $S_1\geq 599{,}5$ et $qS_2\leq 1/2$, ce qui donne $S_1>qS_2$. Il faut donc

$$\boxed{q=\frac12}$$

$$\boxed{r=1}$$

Les deux firmes à rendements décroissants emploient chacune $1/4$ d'unité. Leurs productions respectives sont $1/2$ unité du bien 1 et une unité du bien 2, donc de même valeur. Comme les deux firmes linéaires obtiennent la même valeur produite par unité de facteur, elles se partagent le reste à parts égales. Pour le voir directement, la valeur mondiale du bien 1 est $1/2+x_{31}^2$ et celle du bien 2 est $1/2+x_{32}^1$. Leur égalité donne $x_{31}^2=x_{32}^1$. La somme de ces deux emplois vaut $600-1/2$.

Le revenu de chacun est obtenu au prix commun du facteur, avec la moitié du seul profit positif de sa zone. La différence de revenu entre zones vient ici de la différence de dotation.

| Grandeur | Zone 1 | Zone 2 |
| --- | --- | --- |
| Facteur employé par la firme 1 | $1/4$ | $1199/4$ |
| Facteur employé par la firme 2 | $1199/4$ | $1/4$ |
| Production du bien 1 | $1/2$ | $1199/4$ |
| Production du bien 2 | $1199/2$ | $1$ |
| Profit de la firme 1 | $1/4$ | $0$ |
| Profit de la firme 2 | $0$ | $1/4$ |
| Revenu individuel | $801/8$ | $1601/8$ |
| Consommation individuelle du bien 1 | $801/16$ | $1601/16$ |
| Consommation individuelle du bien 2 | $801/8$ | $1601/8$ |

Les emplois locaux du facteur valent 300 unités dans chaque zone. Les productions mondiales des biens 1 et 2 valent respectivement $1201/4$ et $1201/2$ unités et égalent les demandes mondiales. Les exportations nettes, définies comme l'offre locale moins la demande locale, sont les suivantes.

| Bien | Zone 1 | Zone 2 |
| --- | --- | --- |
| 1 | $-797/8$ | $797/8$ |
| 2 | $1597/4$ | $-1597/4$ |
| 3 | $-100$ | $100$ |

On peut contrôler la balance commerciale en valorisant les flux de la zone 1. En unités du numéraire, le bien 2 exporté rapporte $1597/8$. Le coût des importations est la somme de $797/8$ pour le bien 1 et de 100 pour le bien 3. Les deux montants coïncident.

**Échange des biens finals avec un facteur local.** Le prix du facteur est $r_k=p_3^k$ dans chaque zone. En zone 1, l'activité de la firme linéaire impose $r_1=2q$ si elle utilise un reste positif. Sinon, la firme 1 absorbe les 200 unités. En zone 2, l'activité de la firme linéaire impose $r_2=1$ si elle utilise un reste positif. Sinon, la firme 2 absorbe les 400 unités. Il en résulte

$$a=\min\left(200,\frac{1}{16q^2}\right).$$

$$b=\min(400,q^2).$$

Les formules en minimum évitent de supposer d'emblée que toutes les firmes produisent. Si $1/(16q^2)$ dépasse 200, le prix $2q$ donnerait une demande de facteur excessive à la firme 1 de la zone 1. Le prix local s'ajuste alors pour que cette firme emploie toute la ressource, tandis que l'autre choisit zéro. En zone 2, le même raisonnement s'applique si $q^2$ dépasse 400, avec le seuil de rentabilité de la firme linéaire fixé à 1.

L'offre du bien 1, $\sqrt a+400-b$, est décroissante au sens large en $q$. Celle du bien 2, $2(200-a)+2\sqrt b$, est positive et croissante au sens large. Par conséquent, $S_1-qS_2$ décroît strictement. Pour $q\in[1/2,1]$, les deux firmes linéaires sont actives et le solde en valeur prend la forme

$$S_1-qS_2=400-400q-3q^2+\frac{3}{8q}.$$

Cette expression continue vaut $200$ en $1/2$ et $-21/8$ en $1$. **Le prix $q$ est l'unique racine dans $(1/2,1)$ de**

$$\boxed{3q^3+400q^2-400q-\frac38=0.}$$

La racine est une caractérisation exacte du prix, adaptée au calcul sans calculatrice. L'intervalle trouvé est entièrement dans le régime d'activité des quatre firmes. On le vérifie directement, puisque $1/(16q^2)<200$ et $q^2<400$.

Les prix du facteur sont $r_1=2q$ et $r_2=1$. Posons $m^1=200q+1/(16q)$ et $m^2=200+q^2/2$ pour les revenus individuels. Les grandeurs sont alors

| Grandeur | Zone 1 | Zone 2 |
| --- | --- | --- |
| Facteur employé par la firme 1 | $1/(16q^2)$ | $400-q^2$ |
| Facteur employé par la firme 2 | $200-1/(16q^2)$ | $q^2$ |
| Production du bien 1 | $1/(4q)$ | $400-q^2$ |
| Production du bien 2 | $400-1/(8q^2)$ | $2q$ |
| Profit de la firme 1 | $1/(8q)$ | $0$ |
| Profit de la firme 2 | $0$ | $q^2$ |
| Revenu individuel | $m^1$ | $m^2$ |
| Consommation individuelle du bien 1 | $m^1/2$ | $m^2/2$ |
| Consommation individuelle du bien 2 | $m^1/(2q)$ | $m^2/(2q)$ |

La zone 1 exporte $n=200-3/(16q^2)>0$ unités du bien 2 et importe $qn$ unités du bien 1. Les flux de la zone 2 sont opposés. Le facteur est entièrement employé dans sa zone de dotation.

> [!PIEGE]
> L'égalité des prix porte sur les biens qui circulent. Avec un facteur local, l'équilibre peut avoir deux prix du facteur différents, même quand les deux prix des biens finals sont communs. Dans les deux cas, la productivité marginale des firmes concaves tend vers l'infini lorsque l'emploi de facteur tend vers zéro, ce qui entraîne leur activité à prix positifs.

### Q2.4.2

> [!INDICATION]
> Comparez le revenu de chaque ménage à l'ouverture et la valeur de son panier d'autarcie aux prix d'ouverture.

> [!INDICATION]
> Évaluez les profits que les firmes obtiendraient en gardant leur plan de production d'autarcie. Repérez dans chaque zone une raison pour laquelle on peut améliorer le profit.

#### Solution

**Les quatre consommateurs gagnent strictement à l'ouverture dans les deux hypothèses.** Pour le montrer, valorisons la production d'autarcie de la zone $k$, notée $(Y_1^{k,A},Y_2^{k,A})$, aux prix finals de l'ouverture. La somme des profits que les firmes réaliseraient en reproduisant le plan d'autarcie est cette valeur diminuée du coût de la dotation locale $\Omega^k$ en facteur. À l'ouverture, elles maximisent leurs profits. Au moins une firme dans chaque zone améliore strictement son profit, puisque sa technologie est strictement concave et son emploi optimal du facteur diffère de celui d'autarcie. Au prix d'ouverture $r_k$ du facteur, on a donc

$$\pi_1^k+\pi_2^k>Y_1^{k,A}+qY_2^{k,A}-r_k\Omega^k.$$

Le revenu agrégé de la zone vaut $r_k\Omega^k+\pi_1^k+\pi_2^k$, avec $r_k=r$ si le facteur est échangeable. Chaque ménage a la moitié de ce revenu et le coût de son panier d'autarcie est la moitié de la valeur de l'ancienne production locale. Il peut donc racheter ce panier et disposer d'un reliquat. La stricte croissance de l'utilité dans les deux biens donne le gain annoncé.

L'utilité d'autarcie vaut $(200/3)^{3/4}$ par ménage en zone 1 et $(400/3)^{3/4}$ en zone 2. À l'ouverture, elle vaut $m^k/(2\sqrt q)$ pour le revenu individuel $m^k$ calculé en Q2.4.1.

Pour vérifier la stricte inégalité, considérons les deux firmes concaves. La firme 1 de la zone 1 emploie $200/3$ unités de facteur en autarcie et au plus $1/4$ à l'ouverture dans les deux cas étudiés. La firme 2 de la zone 2 passe de $400/3$ à un emploi inférieur à une unité. La stricte concavité du profit à prix donnés rend donc l'ancien emploi strictement sous-optimal pour chacune de ces firmes. Les autres profits satisfont au moins l'inégalité faible de maximisation.

Pour traduire l'inégalité de revenu en gain d'utilité, imaginez que chaque ménage ajoute une petite quantité positive des deux biens à son panier d'autarcie. Le panier choisi à l'ouverture lui donne au moins l'utilité de ce panier amélioré.

On peut aussi lire les gains dans les valeurs de l'équilibre avec échange des trois biens, en comparant les utilités obtenues à celles d'autarcie.

$$U_{\mathrm{ouverture}}^1=\frac{801}{8\sqrt 2}.$$

$$U_{\mathrm{ouverture}}^2=\frac{1601}{8\sqrt 2}.$$

> [!METHODE]
> Pour démontrer un gain d'échange, valorisez l'ancien plan aux prix d'ouverture. La maximisation du profit fait le lien entre les nouvelles possibilités de production, la valeur que les agents en tirent et les paniers qu'ils peuvent acheter.

## Bilan

Pour refaire la première partie, commencez par traduire le problème en quantités discrétionnaires. Établissez la faisabilité et la nature de l'optimum avant les conditions du premier ordre. Le rapport des dépenses discrétionnaires est le même dans les deux problèmes du consommateur. Dans l'un, leur somme est donnée par le revenu, dans l'autre, elle est déterminée par l'utilité visée.

- **Tracés à savoir refaire.** Courbes de niveau autour des seuils de subsistance, tangence au budget, optimum sur un budget tronqué, puis pivot du budget avec déplacement parallèle pour compenser la hausse de prix.
- **Sens des dérivées.** Formulez chaque variation avec les variables maintenues fixes. Les effets croisés à revenu fixé peuvent avoir un autre signe que les effets croisés à utilité fixée.
- **Équilibre concurrentiel.** Écrivez la recette et le coût de chaque firme aux prix donnés. Pour la firme linéaire, déduisez un prix de sa condition d'activité et une quantité de l'équilibre du facteur. Contrôlez les marchés des biens finals à partir de la valeur des offres et des demandes.
- **Gains d'échange.** Revalorisez la production initiale aux nouveaux prix et comparez le coût de l'ancien panier au revenu individuel après l'ouverture. Suivez la propriété des dotations et des profits pour établir qui gagne.
