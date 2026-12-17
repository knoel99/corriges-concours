# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures, sans document ni calculatrice, comporte deux parties. La première étudie les préférences de Stone-Geary, les demandes marshalliennes et hicksiennes et les effets d'une variation de prix. La seconde détermine les équilibres concurrentiels de deux zones en autarcie, puis après l'ouverture aux échanges.

## Première Partie

### Q1.1

#### Solution

Les $\gamma_i$ sont les **seuils de subsistance**. Le domaine économique est $x_i\geq\gamma_i$ pour chacun des biens. L'utilité dépend des quantités discrétionnaires $z_i=x_i-\gamma_i$ et elle vaut zéro dès que l'une d'elles est nulle. Aux prix positifs $p_1$ et $p_2$, la dépense minimale pour atteindre les deux seuils est

$$y_0=p_1\gamma_1+p_2\gamma_2.$$

### Q1.2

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

### Q1.3

#### Solution

**Oui sur le domaine d'utilité strictement positive.** Le logarithme est strictement croissant et conserve les comparaisons, y compris les indifférences. Le logarithme réel est indéfini pour $U=0$. La convention $\ln 0=-\infty$ prolonge la représentation à ce bord si l'on accepte les valeurs étendues.

### Q1.4

#### Solution

**Non.** Sur le domaine où $U>0$, la fonction $t\mapsto-\ln t$ est strictement décroissante. Elle conserve les indifférences et inverse les préférences strictes. La formule réelle est indéfinie au bord où $U=0$.

### Q1.5

#### Solution

Pour conserver les indifférences, $Z$ doit être constante sur chaque courbe de niveau de $U$. Il faudrait donc que $x_1x_2$ y soit constant.

Si $\gamma_2>0$, ce produit tend vers l'infini le long d'une courbe d'utilité positive quand $x_1$ tend vers l'infini. Si $\gamma_1>0$, le même argument vaut quand $x_2$ tend vers l'infini.

Si les deux seuils sont nuls, sur la courbe de niveau $u>0$, on a

$$x_1x_2=u^{1/\alpha_2}x_1^{1-\alpha_1/\alpha_2}.$$

Le produit y est constant exactement quand $\alpha_1=\alpha_2$. Si leur valeur commune est $a$, alors $Z=U+U^{1/a}$, transformation strictement croissante.

**Les deux ordres coïncident exactement dans le cas $\gamma_1=\gamma_2=0$ et $\alpha_1=\alpha_2$.**

### Q1.6

#### Solution

**Oui, comme normalisation ordinale.** En posant $s=\alpha_1+\alpha_2$, la transformation strictement croissante $U\mapsto U^{1/s}$ donne

$$U^{1/s}=z_1^{\alpha_1/s}z_2^{\alpha_2/s}.$$

Les nouveaux exposants somment à un et l'ordre des préférences est conservé.

### Q1.7

#### Solution

Une consommation nulle du bien $i$ est admissible seulement si $\gamma_i=0$ et si les seuils sont finançables. Elle donne une utilité nulle. Lorsque $y>y_0$, un panier avec les deux quantités discrétionnaires positives est accessible et domine tout panier d'utilité nulle. **À l'optimum, $x_i=0$ est donc possible uniquement lorsque $y=y_0$ et $\gamma_i=0$.**

### Q1.8

#### Solution

Si $y>y_0$, toute solution en coin au sens de l'énoncé a une utilité nulle, alors qu'un panier intérieur procure une utilité positive. **L'optimum est intérieur par rapport aux seuils.** Si $y=y_0$, le seul panier admissible est $(\gamma_1,\gamma_2)$. Pour $y<y_0$, l'ensemble budgétaire dans le domaine économique est vide.

### Q1.9.1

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

### Q1.9.2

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

### Q1.10.1

#### Solution

Avec $\alpha_1+\alpha_2=1$, posons $R=y-y_0>0$. Le budget est saturé, et l'optimum maximise $\alpha_1\ln z_1+\alpha_2\ln z_2$ sous $p_1z_1+p_2z_2=R$ et $z_i>0$. Le critère est strictement concave. Les conditions du premier ordre, pour le multiplicateur $\lambda$, donnent

$$\alpha_1=\lambda p_1z_1.$$

$$\alpha_2=\lambda p_2z_2.$$

En sommant, on obtient $\lambda R=1$. Les demandes marshalliennes sont

$$\boxed{x_1(p_1,p_2,y)=\gamma_1+\frac{\alpha_1R}{p_1}}$$

$$\boxed{x_2(p_1,p_2,y)=\gamma_2+\frac{\alpha_2R}{p_2}}$$

### Q1.10.2

#### Solution

En substituant les demandes dans $U$, et en utilisant la somme unitaire des exposants, on obtient

$$\boxed{V(p_1,p_2,y)=\frac{R}{c(p_1,p_2)}}$$

où

$$c(p_1,p_2)=\left(\frac{p_1}{\alpha_1}\right)^{\alpha_1}\left(\frac{p_2}{\alpha_2}\right)^{\alpha_2}.$$

### Q1.10.3

#### Solution

Pour $u>0$, la minimisation de $y_0+p_1z_1+p_2z_2$ sous $z_1^{\alpha_1}z_2^{\alpha_2}\geq u$ impose $U=u$ à l'optimum. En exprimant $z_2=u^{1/\alpha_2}z_1^{-\alpha_1/\alpha_2}$, on minimise une dépense strictement convexe qui diverge aux deux extrémités de $z_1>0$. Sa condition de minimum est

$$\frac{p_1z_1}{p_2z_2}=\frac{\alpha_1}{\alpha_2}.$$

En notant $s=p_1z_1+p_2z_2$, on a $p_i z_i=\alpha_i s$ pour chacun des biens. La contrainte d'utilité donne $s=c(p_1,p_2)u$. Les demandes hicksiennes sont ainsi

$$\boxed{h_1(p_1,p_2,u)=\gamma_1+\frac{\alpha_1c(p_1,p_2)u}{p_1}}$$

$$\boxed{h_2(p_1,p_2,u)=\gamma_2+\frac{\alpha_2c(p_1,p_2)u}{p_2}}$$

Pour $u=0$, le panier le moins coûteux est $(\gamma_1,\gamma_2)$, ce que redonnent ces formules.

### Q1.10.4

#### Solution

La dépense totale aux demandes hicksiennes additionne le coût des seuils et la dépense discrétionnaire nécessaire pour atteindre $u$.

$$\boxed{E(p_1,p_2,u)=p_1\gamma_1+p_2\gamma_2+c(p_1,p_2)u}$$

### Q1.11.1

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

### Q1.11.2

#### Solution

La dérivée marshallienne est la somme de la substitution à utilité constante et de l'effet de revenu dû à la perte de pouvoir d'achat. Pour une petite hausse $dp_1$, garder le panier initial coûte $x_1\,dp_1$ de plus.

En dérivant $h_1$ à $u$ fixé, puis en évaluant à $u=V(p_1,p_2,y)$, le terme de substitution est

$$\boxed{\frac{\partial h_1}{\partial p_1}(p_1,p_2,V)=-\frac{\alpha_1\alpha_2R}{p_1^2}}$$

En effet, $c/p_1$ est proportionnel à $p_1^{-\alpha_2}$, et $cV=R$. Le terme de revenu est

$$\boxed{-x_1\frac{\partial x_1}{\partial y}=-\frac{\alpha_1x_1}{p_1}}$$

Il est négatif, puisque le bien 1 est normal. La somme donne la dérivée que l'on obtient directement à partir de la demande marshallienne.

$$\boxed{\frac{\partial x_1}{\partial p_1}=-\frac{\alpha_1(y-p_2\gamma_2)}{p_1^2}}$$

### Q1.11.3

#### Solution

À revenu nominal fixé, les effets croisés sont

$$\frac{\partial x_2}{\partial p_1}=-\frac{\alpha_2\gamma_1}{p_2}.$$

$$\frac{\partial x_1}{\partial p_2}=-\frac{\alpha_1\gamma_2}{p_1}.$$

Il y a **complémentarité brute** dans chaque sens où le seuil du bien dont le prix augmente est strictement positif. L'effet croisé est nul dans le sens correspondant à un seuil nul.

À utilité $u>0$ fixée, les deux dérivées croisées hicksiennes ont la même valeur strictement positive.

$$\frac{\partial h_2}{\partial p_1}=\frac{\alpha_1\alpha_2c(p_1,p_2)u}{p_1p_2}.$$

**Les biens sont des substituts au sens compensé.** La hausse du coût de la subsistance explique le signe de l'effet croisé marshallien.

## Deuxième Partie

### Q2.1.1

#### Solution

Le consommateur $j$ vend sa dotation de 100 unités du facteur 3 et reçoit la moitié des profits de chacune des firmes de la zone 1. Pour $j\in\{1,2\}$, son revenu est

$$m_j^1=100p_3^1+\frac{\pi_1^1+\pi_2^1}{2}.$$

Les deux consommateurs ont le même revenu. Ils consacrent chacun la moitié de leur budget à chaque bien final, d'après Q1.10.1 appliquée aux paramètres de la deuxième partie.

$$\boxed{x_{1j}^1=\frac{m_j^1}{2p_1^1}}$$

$$\boxed{x_{2j}^1=\frac{m_j^1}{2p_2^1}}$$

### Q2.1.2

#### Solution

La firme 1 maximise $p_1^1\sqrt z-p_3^1 z$ sur $z\geq 0$. Pour des prix positifs, la stricte concavité donne un optimum unique où $p_1^1/(2\sqrt z)=p_3^1$. La demande de facteur, l'offre et le profit maximal sont

$$\boxed{x_{31}^1=\left(\frac{p_1^1}{2p_3^1}\right)^2}$$

$$\boxed{Y_1^1=\frac{p_1^1}{2p_3^1}}$$

$$\boxed{\pi_1^1=\frac{(p_1^1)^2}{4p_3^1}}$$

La firme 2 maximise $(2p_2^1-p_3^1)z$. Si $2p_2^1<p_3^1$, sa demande de facteur et son offre sont nulles. Si $2p_2^1=p_3^1$, toute demande $z\geq 0$ et l'offre associée $Y_2^1=2z$ sont optimales, avec profit nul. Dans le premier cas aussi, le profit maximal est nul. Si $2p_2^1>p_3^1$, le profit est non borné et il n'existe pas de choix optimal fini.

### Q2.1.3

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

### Q2.3.1

#### Solution

En zone 2, chaque consommateur possède 200 unités du facteur et la moitié des deux firmes locales. Les revenus sont égaux entre eux. Pour $j\in\{1,2\}$,

$$m_j^2=200p_3^2+\frac{\pi_1^2+\pi_2^2}{2}.$$

Les préférences étant celles de la zone 1, les demandes restent de la forme

$$\boxed{x_{1j}^2=\frac{m_j^2}{2p_1^2}}$$

$$\boxed{x_{2j}^2=\frac{m_j^2}{2p_2^2}}$$

### Q2.3.2

#### Solution

La firme 1 maximise $(p_1^2-p_3^2)z$. Si $p_1^2<p_3^2$, l'offre, la demande de facteur et le profit sont nuls. Si $p_1^2=p_3^2$, tout $z\geq 0$ et l'offre $Y_1^2=z$ associée sont optimaux, avec profit nul. Si $p_1^2>p_3^2$, le profit est non borné.

La firme 2 maximise $2p_2^2\sqrt z-p_3^2z$. À prix positifs, la stricte concavité donne un unique optimum, avec $\sqrt z=p_2^2/p_3^2$. On en déduit

$$\boxed{x_{32}^2=\left(\frac{p_2^2}{p_3^2}\right)^2}$$

$$\boxed{Y_2^2=\frac{2p_2^2}{p_3^2}}$$

$$\boxed{\pi_2^2=\frac{(p_2^2)^2}{p_3^2}}$$

### Q2.3.3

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

### Q2.4.1

#### Solution

La question laisse ouverte la circulation du bien 3. Dans les deux cas, les prix des biens finals sont communs et on pose $p_1=1$ et $q=p_2>0$. Notons $S_i=Y_i^1+Y_i^2$ la production mondiale du bien $i$. Puisque chaque ménage dépense la moitié de son revenu sur chaque bien final, l'équilibre impose

$$S_1=qS_2.$$

Lorsque le marché du facteur est soldé, la somme des revenus des ménages vaut $S_1+qS_2$. L'égalité des valeurs de production suffit donc à solder les deux marchés des biens finals.

**Échange des trois biens.** Il existe un prix commun $r=p_3$ pour la ressource. Aux optima des firmes à rendements constants, on doit avoir $r\geq\max(1,2q)$. Notons $a=x_{31}^1$ et $b=x_{32}^2$ les emplois de la ressource par les firmes à rendements décroissants.

$$a=\frac{1}{4r^2}.$$

$$b=\frac{q^2}{r^2}.$$

Ces deux demandes sont chacune au plus égales à $1/4$. Pour employer les 600 unités offertes, au moins une firme linéaire doit produire, ce qui impose $r=\max(1,2q)$.

Si $2q>1$, seule la firme linéaire du bien 2 emploie le reste du facteur. La production du bien 1 est au plus $1/2$, tandis que celle du bien 2 atteint au moins $1\,199$ unités. Puisque $q>1/2$, on a $S_1<qS_2$.

Si $2q<1$, seule la firme linéaire du bien 1 emploie le reste du facteur. On a $S_1\geq 599{,}5$ et $qS_2\leq 1/2$, ce qui donne $S_1>qS_2$. Il faut donc

$$\boxed{q=\frac12}$$

$$\boxed{r=1}$$

Les deux firmes à rendements décroissants emploient chacune $1/4$ d'unité. Leurs productions respectives sont $1/2$ unité du bien 1 et une unité du bien 2, donc de même valeur. Comme les deux firmes linéaires obtiennent la même valeur produite par unité de facteur, elles se partagent le reste à parts égales.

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

**Échange des biens finals avec un facteur local.** Le prix du facteur est $r_k=p_3^k$ dans chaque zone. En zone 1, l'activité de la firme linéaire impose $r_1=2q$ si elle utilise un reste positif. Sinon, la firme 1 absorbe les 200 unités. En zone 2, l'activité de la firme linéaire impose $r_2=1$ si elle utilise un reste positif. Sinon, la firme 2 absorbe les 400 unités. Il en résulte

$$a=\min\left(200,\frac{1}{16q^2}\right).$$

$$b=\min(400,q^2).$$

L'offre du bien 1, $\sqrt a+400-b$, est décroissante au sens large en $q$. Celle du bien 2, $2(200-a)+2\sqrt b$, est positive et croissante au sens large. Par conséquent, $S_1-qS_2$ décroît strictement. Pour $q\in[1/2,1]$, les deux firmes linéaires sont actives et le solde en valeur prend la forme

$$S_1-qS_2=400-400q-3q^2+\frac{3}{8q}.$$

Cette expression continue vaut $200$ en $1/2$ et $-21/8$ en $1$. **Le prix $q$ est l'unique racine dans $(1/2,1)$ de**

$$\boxed{3q^3+400q^2-400q-\frac38=0.}$$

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

### Q2.4.2

#### Solution

**Les quatre consommateurs gagnent strictement à l'ouverture dans les deux hypothèses.** Pour le montrer, valorisons la production d'autarcie de la zone $k$, notée $(Y_1^{k,A},Y_2^{k,A})$, aux prix finals de l'ouverture. La somme des profits que les firmes réaliseraient en reproduisant le plan d'autarcie est cette valeur diminuée du coût de la dotation locale $\Omega^k$ en facteur. À l'ouverture, elles maximisent leurs profits. Au moins une firme dans chaque zone améliore strictement son profit, puisque sa technologie est strictement concave et son emploi optimal du facteur diffère de celui d'autarcie. Au prix d'ouverture $r_k$ du facteur, on a donc

$$\pi_1^k+\pi_2^k>Y_1^{k,A}+qY_2^{k,A}-r_k\Omega^k.$$

Le revenu agrégé de la zone vaut $r_k\Omega^k+\pi_1^k+\pi_2^k$, avec $r_k=r$ si le facteur est échangeable. Chaque ménage a la moitié de ce revenu et le coût de son panier d'autarcie est la moitié de la valeur de l'ancienne production locale. Il peut donc racheter ce panier et disposer d'un reliquat. La stricte croissance de l'utilité dans les deux biens donne le gain annoncé.

L'utilité d'autarcie vaut $(200/3)^{3/4}$ par ménage en zone 1 et $(400/3)^{3/4}$ en zone 2. À l'ouverture, elle vaut $m^k/(2\sqrt q)$ pour le revenu individuel $m^k$ calculé en Q2.4.1.

## Bilan

Les exposants normalisés allouent le revenu disponible après subsistance entre les deux biens. Une hausse du prix du bien 1 réduit sa demande et révèle une substitution compensée même lorsque les biens sont complémentaires au sens marshallien. En équilibre général, l'égalité des dépenses sur les biens finals et les conditions d'activité des firmes linéaires déterminent les prix et les quantités. L'ouverture procure un gain strict à chaque ménage sous les deux hypothèses d'échange de la ressource.
