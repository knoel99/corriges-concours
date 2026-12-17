# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8da51ec92bad8371b9187fb400deb5d84644a329#diff-5c805c21ef5ecffe1bb2f56644e1f297fa4d6bdcf606871adaab704122ccaf4a) |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Les 26 sous-questions suivent un même choix, celui d’un consommateur qui répartit son temps entre travail et loisir. La première partie construit le budget et l’optimum intérieur. La deuxième introduit la possibilité de ne pas travailler et donne un sens au salaire de réservation. La troisième rend le modèle explicite grâce à une utilité logarithmique avec seuils, puis applique la dualité et la relation de Slutsky à une réforme compensée.

Les questions de mise en place et de lecture graphique sont accessibles dès la première lecture. Dans la troisième partie, sécurisez les calculs des Q3.2 et Q3.8, dont dépendent les demandes utilisées ensuite. Vous pouvez consacrer environ une heure aux deux premières parties et deux heures et demie à la troisième, avec une demi-heure de marge pour relire les graphiques, les signes et le financement de la réforme.

## 1ère Partie — Arbitrage entre consommation et loisir

Chaque heure de travail fournit un revenu monétaire. Chaque heure de loisir apporte une satisfaction et mobilise une partie du temps disponible. Le raisonnement consiste à ramener ces deux usages à une même contrainte, puis à comparer des utilités marginales.

### Q1.1

> [!INDICATION]
> Éliminez $l$ à l’aide du temps disponible. Regroupez ensuite à gauche les termes qui dépendent des variables du choix.

#### Solution

En remplaçant $l$ par $T-t$ dans le revenu du travail, on obtient le revenu complet $Z$ et la contrainte du consommateur.

$$
Z=y+wT
$$

Le consommateur maximise $u(x,t)$ sur le domaine $x>0$ et $0<t<T$, sous la seule contrainte

$$
\boxed{px+wt\le Z}
$$

La dépense de tout le revenu imposée par l’énoncé donne l’égalité. Le loisir a un coût d’opportunité de $w$ par heure.

On peut construire ce budget en partant du panier où tout le temps est travaillé. Chaque heure réaffectée au loisir retranche $w$ unités monétaires de ce revenu de référence. Le terme $wt$ valorise cette renonciation sur la même échelle que la dépense $px$.

### Q1.2.1

> [!INDICATION]
> Annulez les dérivées du lagrangien par rapport aux deux choix. Quel lien obtenez-vous entre le multiplicateur et les utilités marginales ?

> [!INDICATION]
> Pour tester un cas limite, considérez l’effet d’une transformation strictement croissante de l’utilité sur le classement des paniers et sur les dérivées.

#### Solution

Pour les calculs des deux premières parties, on suppose $u$ différentiable aux points étudiés. Les seuls axiomes de préférence ne garantissent pas cette propriété.

Le lagrangien associé au budget, avec $\theta\ge0$, est

$$
\mathcal L(x,t,\theta)=u(x,t)+\theta(Z-px-wt)
$$

À l’intérieur, la stationnarité impose

$$
u_x'=\theta p
$$

$$
u_t'=\theta w
$$

**Le multiplicateur est strictement positif dès qu’une des deux utilités marginales est strictement positive.** Il vaut zéro lorsque les deux s’annulent à l’optimum. Les axiomes de préférence permettent ce cas.

Prenons un prix, un salaire et un revenu exogène unitaires, avec $T=3$, et la fonction

$$
u(x,t)=[\ln x+\ln t-\ln 4]^3
$$

Elle représente les mêmes préférences que $\ln x+\ln t$. Le panier $(2,2)$ maximise le produit $xt$ sous $x+t\le 4$. À ce panier intérieur, le budget est saturé et le gradient de la fonction cubique est nul.

La fonction cube conserve le classement des paniers et sa dérivée s’annule en zéro. Un gradient nul peut donc coexister avec des paniers strictement préférés arbitrairement proches, conformément à la non-satiété.

> [!PIEGE]
> La complémentarité s’utilise dans le sens « multiplicateur strictement positif, contrainte saturée ». Une contrainte saturée peut aussi avoir un multiplicateur nul.

### Q1.2.2

> [!INDICATION]
> Faites varier le membre droit du budget et suivez l’utilité maximale, en laissant au consommateur la possibilité de réoptimiser.

> [!INDICATION]
> Dérivez l’utilité et la contrainte saturée par rapport au même paramètre, puis utilisez les utilités marginales données par la stationnarité.

#### Solution

Soit $V(p,w,Z)$ l’utilité maximale. À prix fixés, pour un panier optimal qui varie de façon dérivable avec $Z$, la dérivation de la contrainte saturée donne

$$
p\frac{\partial x^*}{\partial Z}+w\frac{\partial t^*}{\partial Z}=1
$$

La dérivation de l’utilité au panier choisi, en utilisant les conditions du premier ordre, donne l’égalité d’enveloppe, lorsque la valeur est dérivable.

$$
\boxed{\frac{\partial V}{\partial Z}=\theta}
$$

**$\theta$ est le prix d’ombre du budget.** Il mesure le supplément d’utilité procuré, au premier ordre, par une unité monétaire supplémentaire de revenu exogène, à prix, salaire et temps disponible fixés. Une hausse de $y$ relève $Z$ du même montant. La mesure dépend de la représentation de l’utilité.

La règle de dérivation d’une fonction composée explicite le calcul d’enveloppe.

$$
\frac{\partial V}{\partial Z}=u_x'\frac{\partial x^*}{\partial Z}+u_t'\frac{\partial t^*}{\partial Z}
$$

Les deux conditions de stationnarité mettent $\theta$ en facteur. La parenthèse restante est la variation de la dépense totale par unité de $Z$. Par exemple, multiplier la fonction d’utilité par une constante positive multiplie d’autant le gain mesuré par $\theta$, tandis que le panier choisi est le même.

### Q1.2.3

> [!INDICATION]
> Éliminez le multiplicateur des deux conditions de stationnarité, puis donnez au rapport obtenu une unité économique.

> [!INDICATION]
> Comparez le gain marginal d’utilité d’une heure de loisir au coût en utilité dû à la consommation sacrifiée.

#### Solution

Au point régulier où $\theta>0$, la division des conditions de stationnarité donne

$$
\boxed{\frac{u_t'}{u_x'}=\frac{w}{p}}
$$

La droite budgétaire est tangente à la courbe d’indifférence. Par convexité des préférences, elle soutient l’ensemble des paniers au moins aussi appréciés, les paniers strictement préférés étant du côté des dépenses plus élevées. La quantité de consommation que l’individu est prêt à céder pour une heure de loisir supplémentaire égale la consommation que cette heure lui coûte en salaire perdu. De façon équivalente, les utilités marginales par unité monétaire dépensée sont égales. En cas de gradient nul, l’optimum se caractérise directement par la plus haute courbe d’indifférence accessible.

Au voisinage d’un panier intérieur, la dérivée de l’utilité le long du budget s’écrit

$$
\frac{\mathrm du}{\mathrm dt}=u_t'-\frac{w}{p}u_x'
$$

Si cette dérivée est positive, un peu plus de loisir est désirable au panier considéré. Si elle est négative, le gain vient d’un peu plus de travail. Pour obtenir la pente d’une courbe d’indifférence, on fait le même calcul en imposant $\mathrm du=0$ et en laissant varier $x$ avec $t$.

$$
\left.\frac{\mathrm dx}{\mathrm dt}\right|_u=-\frac{u_t'}{u_x'}
$$

> [!METHODE]
> Vérifiez les unités du taux marginal de substitution à partir des axes. Avec le loisir en abscisse, la valeur absolue de la pente se mesure en unités de consommation par heure de loisir.

### Q1.3

> [!INDICATION]
> Évaluez la consommation finançable aux deux bornes de l’emploi du temps. Placez ensuite l’optimum et mesurez l’emploi du temps en lisant l’axe horizontal.

#### Solution

Dans le plan demandé, la droite budgétaire a pour équation

$$
x=\frac{y+wT}{p}-\frac{w}{p}t
$$

Elle a pour pente $-w/p$. Les extrémités du segment dans la fermeture du domaine sont $A=(0,Z/p)$, correspondant au travail pendant tout le temps disponible, et $B=(T,y/p)$, correspondant à l’absence de travail. Le prolongement de la droite coupe l’axe du loisir en $Z/w$, au-delà de $T$. Au point intérieur $E=(t^*,x^*)$, la courbe d’indifférence accessible la plus élevée est tangente à la droite dans le cas régulier. Le schéma la représente en pointillé.

```text
  x
  ↑
A ●       ·
  │   ╲    ·
  │       ╲  ·
  │           ╲·
  │               ● E
  │               ┆   ╲·
  │               ┆       ╲ ·
  │               ┆           ╲   ·
  │               ┆               ● B
  │               ┆               ┆
O └───────────────┴───────────────┴──→ t
                  t*              T
                  ←───── l* ─────→
```

$$
\boxed{l^*=T-t^*}
$$

Les deux pentes au point $E$ coïncident d’après la condition de la Q1.2.3.

Les paniers abordables sont sous le segment dans la bande du temps admissible. Dans le cas usuel où consommation et loisir sont désirables, une courbe d’indifférence décroît et l’ensemble des paniers au moins aussi appréciés est au-dessus de cette courbe. La convexité de cet ensemble explique la forme de la courbe en pointillé.

> [!PIEGE]
> Un intercept calculé par prolongement n’est représentatif d’un panier réalisable que s’il respecte aussi la dotation en temps.

### Q1.4

> [!INDICATION]
> Comparez la consommation accessible aux deux salaires lorsque l’individu ne travaille aucune heure, puis lorsqu’il travaille pendant tout son temps.

> [!INDICATION]
> Reproduisez la pente du nouveau budget en traçant une droite qui permet d’atteindre l’ancienne courbe d’indifférence au moindre coût.

#### Solution

Lorsque $w$ augmente, le point $B=(T,y/p)$ reste fixe. L’ordonnée à l’origine augmente et la pente devient plus forte en valeur absolue. La droite pivote autour de $B$ et se relève à gauche de ce point.

En supposant que les optima considérés existent, on trace sur le graphique une parallèle à la nouvelle droite qui soutient la courbe d’indifférence initiale. Le point compensé offre au plus autant de loisir que le panier initial. Un panier au même niveau d’utilité avec plus de loisir coûtait déjà au moins autant que le panier initial. Au nouveau salaire, il coûterait strictement plus. L’effet de substitution accroît donc faiblement l’offre de travail. La consommation compensée ne peut pas baisser, car avec moins de consommation et au plus autant de loisir, le panier compensé aurait coûté moins cher aux prix initiaux.

Le passage de la droite compensée à la nouvelle droite procure un gain de pouvoir d’achat, puisque le panier initial reste abordable avec une marge égale à la hausse du salaire multipliée par les heures initialement travaillées. Par non-satiété locale, l’individu atteint donc une courbe d’indifférence plus élevée. Si la consommation est un bien normal, l’effet de richesse accroît aussi la consommation. Si le loisir est normal, cet effet de richesse accroît le loisir et réduit le travail. Si le loisir est inférieur, il agit en sens inverse.

**L’effet total sur l’offre de travail est indéterminé.** Si le loisir est normal, l’offre augmente lorsque l’effet de substitution l’emporte sur l’effet de richesse et baisse dans le cas inverse.

Notons $(t_0,x_0)$ le panier initial et $(t_H,x_H)$ le panier compensé. Le premier est le moins cher aux anciens prix pour son utilité, le second est le moins cher aux nouveaux prix pour la même utilité. Ces deux comparaisons s’écrivent

$$
px_H+wt_H\ge px_0+wt_0
$$

$$
px_H+w't_H\le px_0+w't_0
$$

En les combinant, on retrouve le sens du déplacement le long de l’ancienne courbe d’indifférence.

$$
(w'-w)(t_H-t_0)\le 0
$$

### Q1.5

> [!INDICATION]
> Faites varier seulement $y$ dans l’équation de la droite. Pour un même temps de loisir, comparez les ordonnées de l’ancienne et de la nouvelle droite budgétaire.

#### Solution

Une hausse de $y$ translate la droite budgétaire vers le haut de $\Delta y/p$, y compris au point d’abscisse $T$. Sa pente $-w/p$ reste constante.

La hausse de $y$ produit **un pur effet de richesse**, alors qu’une hausse de $w$ modifie aussi le prix relatif du loisir. Si le loisir est normal, la hausse de $y$ augmente le loisir et réduit le travail. Les axiomes posés ne fixent pas le signe de cet effet.

Si le loisir est inférieur, des ressources supplémentaires peuvent au contraire déplacer l’optimum vers un temps de loisir plus faible, donc vers plus de travail. La normalité ou l’infériorité d’un bien décrit sa demande quand le revenu change à prix fixés.

## 2ème Partie — Non-participation au marché du travail

La borne de temps transforme le problème. Les conditions de complémentarité permettent de savoir quand traiter cette borne comme inactive, et le test marginal vérifie l’intérêt de quitter le panier de non-participation.

### Q2.1

> [!INDICATION]
> Pour chaque contrainte, écrivez une marge sous la forme de la ressource disponible diminuée de son utilisation. Associez à chaque marge le multiplicateur indiqué.

#### Solution

Le domaine est $x>0$ et $t>0$. On ajoute la borne $t\le T$ à la contrainte de budget, avec $\theta\ge0$ pour le budget et $\delta\ge0$ pour cette borne.

$$
\boxed{\mathcal L(x,t,\theta,\delta)=u(x,t)+\theta(Z-px-wt)+\delta(T-t)}
$$

Le premier multiplicateur est en unités d’utilité par unité monétaire de marge budgétaire. Le second est en unités d’utilité par heure de marge sur le plafond de loisir. La stationnarité en $t$ doit donc tenir compte du coût monétaire du loisir et de la contrainte de temps.

### Q2.2

> [!INDICATION]
> Appliquez la complémentarité sur la borne de temps, puis lisez le panier accessible au bord de cette borne.

> [!INDICATION]
> Au coin, examinez le gain marginal obtenu en prenant un peu de travail. Comparez le supplément de consommation avec le loisir sacrifié.

#### Solution

Les conditions de stationnarité et de complémentarité sont

$$
u_x'=\theta p
$$

$$
u_t'=\theta w+\delta
$$

$$
\theta(Z-px-wt)=0
$$

$$
\delta(T-t)=0
$$

Si $t<T$, la borne de temps est inactive, $\delta=0$, et on retrouve la solution intérieure de la première partie.

Si $t=T$, le budget saturé donne $x=y/p$. Notons $B$ ce panier. Le long du segment budgétaire, l’utilité en fonction du travail est $F(l)=u((y+wl)/p,T-l)$. La variation marginale au départ de $B$ est

$$
F'(0^+)=\frac{w}{p}u_x'(B)-u_t'(B)
$$

Avec $u_x'(B)>0$, le **salaire de réservation** est

$$
w_R=p\,\frac{u_t'(B)}{u_x'(B)}
$$

À $B$, le multiplicateur $\delta$ vaut $-F'(0^+)$. Par convexité des préférences, si $\delta\ge0$, la droite du budget reste au plus à la hauteur de la courbe d’indifférence passant par $B$ sur le domaine admissible. Ainsi,

$$
\boxed{w\le w_R}
$$

est la condition pour que la non-participation soit optimale. À l’égalité, $B$ reste optimal et l’unicité est assurée si les préférences sont strictement convexes. Si $w>w_R$, travailler un peu accroît l’utilité et tout optimum comporte du travail.

Si $u_x'(B)=0$ et $u_t'(B)>0$, le test directionnel donne $F'(0^+)<0$ à tout salaire fini et le coin est optimal. Si les deux dérivées sont nulles, le coin est optimal exactement quand $F(l)\le F(0)$ pour tout $l$ admissible, ce que le test marginal ne permet plus de décider.

Pour justifier la suffisance au point régulier, prenez un panier au moins aussi apprécié que $B$. La convexité des préférences assure que le début du segment issu de $B$ vers ce panier a une dérivée directionnelle d’utilité non négative. Or, d’après les conditions de stationnarité, cette dérivée est la somme de $\theta$ fois la variation de dépense et de $\delta$ fois la variation de loisir. Pour un panier admissible et abordable, ces deux variations sont non positives. Si un panier était strictement préféré avec une dérivée directionnelle nulle, une légère baisse de sa consommation conserverait la préférence stricte par continuité et rendrait la dérivée directionnelle négative, puisque $u_x'(B)>0$. Cela contredirait la convexité des préférences.

> [!METHODE]
> Pour étudier un coin, repérez le déplacement réalisable à partir de la borne et évaluez l’effet d’une petite variation dans ce sens. La convexité des préférences et la régularité permettent ensuite de passer du test marginal au choix global.

### Q2.3

> [!INDICATION]
> Tracez la courbe d’indifférence passant par le panier de non-participation. Comparez sa pente à la pente du budget en regardant le côté du point où le temps est admissible.

#### Solution

Le choix de non-participation est $B=(T,y/p)$. Dans le cas régulier, la pente de la courbe d’indifférence en $B$ est $-w_R/p$. Lorsque $w<w_R$, elle est plus négative que la pente de la droite budgétaire. La courbe, en pointillé, se trouve au-dessus du segment budgétaire à gauche de $B$.

```text
  x
  ↑
A ●
  │   ╲              ·
  │       ╲           ·
  │           ╲        ·
  │               ╲     ·
  │                   ╲   ·
  │                       ╲ ·
  │                           ╲·
  │                               ● B
  │                               ┆
O └───────────────────────────────┴──→ t
                                  T
```

**L’optimum se situe à l’extrémité droite et l’offre de travail est nulle.** Pour $w=w_R$, les pentes coïncident à cette extrémité.

En quittant $B$ vers la gauche, une heure de loisir sacrifiée finance $w/p$ unités de consommation. Au coin strict la compensation nécessaire pour rester sur la courbe passant par $B$ vaut marginalement $w_R/p$ unités. C’est pourquoi la droite monte moins vite que cette courbe quand on se déplace vers la gauche.

> [!PIEGE]
> La tangence intérieure repose sur la possibilité de faire varier le loisir dans les deux sens. Au point de non-participation, on ne peut tester que les déplacements vers moins de loisir.

### Q2.4

> [!INDICATION]
> Cherchez une intervention qui modifie le gain de revenu procuré par les premières heures de travail tout en préservant le panier accessible sans emploi.

#### Solution

Une subvention versée par heure travaillée accroît le salaire net perçu, à $y$ et $p$ fixés. Dans le cas régulier où $u_x'(B)>0$, le salaire de réservation est inchangé puisque le panier de non-participation $B$ reste le même. Il suffit que le salaire net dépasse strictement $w_R$. La droite budgétaire pivote alors assez autour de $B$ pour qu’une petite quantité de travail procure un gain d’utilité.

Si $u_x'(B)=0$ et $u_t'(B)>0$, aucune subvention horaire finie ne suffit d’après la Q2.2. Si les deux dérivées s’annulent, il faut vérifier qu’au nouveau salaire un panier avec travail est strictement préféré à $B$.

Pour évaluer une politique dont le financement change aussi le revenu exogène, il faut recalculer le panier de non-participation et les utilités marginales en ce point.

## 3ème Partie — Préférences logarithmiques avec seuils

Les deux logarithmes invitent à travailler sur les écarts aux seuils. Le même choix sera étudié à budget donné, puis à utilité donnée. Pour chaque variation, relevez quelle composante du revenu ou quel niveau d’utilité est maintenu fixe.

### Q3.1

> [!INDICATION]
> Regardez le signe imposé aux arguments des deux logarithmes, puis le comportement de chacun quand son argument s’approche de zéro.

#### Solution

$\bar x$ est un seuil de consommation incompressible et $\bar t$ un seuil de loisir incompressible. On doit avoir $x>\bar x$ et $t>\bar t$ pour que les logarithmes soient définis. À quantité excédentaire de l’autre bien fixée, l’utilité tend vers $-\infty$ lorsqu’un de ces seuils est approché. Le temps de travail est donc strictement inférieur à $T-\bar t$.

$\bar x$ peut correspondre à un besoin essentiel mesuré en unités du bien et $\bar t$ à un temps incompressible de repos, selon les activités que le modèle range dans le loisir. Le prix de ce temps incompressible est un coût d’opportunité. Même si aucune somme n’est versée pour ce temps, chaque heure est soustraite aux heures rémunérées possibles.

### Q3.2

> [!INDICATION]
> Écrivez le budget en prenant pour variables les deux écarts aux seuils. Identifiez ce qu’il reste à répartir une fois ces seuils financés.

> [!INDICATION]
> Formez le rapport des conditions du premier ordre, puis reportez-le dans le budget en quantités excédentaires. Vérifiez que le loisir obtenu reste sous le temps total.

#### Solution

Posons $a=x-\bar x$, $b=t-\bar t$ et $A=T-\bar t$. Le revenu disponible au-delà du coût des seuils est

$$
M=Z-p\bar x-w\bar t
$$

On maximise $\frac23\ln a+\frac13\ln b$ sous $pa+wb=M$. Il faut $M>0$ pour financer deux quantités excédentaires positives. La stricte concavité de l’objectif rend suffisantes les conditions du premier ordre. Elles donnent

$$
\frac{a}{2b}=\frac{w}{p}
$$

Ainsi $pa=2wb$, et le budget répartit $M$ à raison de deux tiers pour la consommation excédentaire et d’un tiers pour le loisir excédentaire. Les demandes marshalliennes et l’offre de travail sont

$$
\boxed{x(p,w,Z)=\bar x+\frac{2M}{3p}}
$$

$$
\boxed{t(p,w,Z)=\bar t+\frac{M}{3w}}
$$

$$
\boxed{l(p,w,Z)=A-\frac{M}{3w}}
$$

La solution est intérieure lorsque $0<M<3wA$. On utilise aussi la notation $D=y-p\bar x$, de sorte que

$$
M=wA+D
$$

Pour retrouver directement les parts, écrivez les conditions du premier ordre dans les deux écarts.

$$
\frac{2}{3a}=\theta p
$$

$$
\frac{1}{3b}=\theta w
$$

Multipliez la première par $a$ et la seconde par $b$. En additionnant, le budget en écarts donne $\theta M=1$. On divise alors les parts monétaires par les prix correspondants pour retrouver les quantités. Le panier intérieur vérifie aussi $0<b<A$, ce qui rend l’offre de travail positive et inférieure au temps disponible au-delà de $\bar t$.

> [!PIEGE]
> Les fractions données par les coefficients des logarithmes portent ici sur le budget qui reste après le financement des deux seuils.

### Q3.3

> [!INDICATION]
> Distinguez la consommation totale de son écart au seuil. Que devient le budget à répartir si une unité de consommation supplémentaire entre dans la partie incompressible ?

#### Solution

À prix, salaire, revenu exogène et temps disponible fixés, une hausse de $\bar x$ réduit $M$ de $p$ par unité supplémentaire du seuil. Les dérivées sont

$$
\boxed{\frac{\partial x}{\partial\bar x}=\frac13}
$$

$$
\boxed{\frac{\partial t}{\partial\bar x}=-\frac{p}{3w}}
$$

$$
\boxed{\frac{\partial l}{\partial\bar x}=\frac{p}{3w}}
$$

La quantité consommée augmente puisque le seuil monte, tandis que la consommation excédentaire diminue. L’individu renonce à du loisir et travaille davantage pour financer une partie du besoin supplémentaire. Une hausse du seuil est plausible à prix donné si les besoins changent, par exemple lorsque le nombre de personnes à charge dans le ménage augmente.

À la marge, une unité de plus de consommation incompressible coûte $p$. Le ménage réduit de $2p/3$ sa dépense de consommation excédentaire et de $p/3$ la valeur de son loisir excédentaire. En divisant cette seconde économie par le salaire, on retrouve le surcroît d’heures travaillées.

### Q3.4

> [!INDICATION]
> Dans les expressions de Q3.2, repérez le prix du bien à la fois dans le coût des seuils et dans la conversion du budget en quantité consommée.

> [!INDICATION]
> Pour $x$, développez l’expression et regroupez les termes qui varient avec $1/p$. Pour le loisir, regardez comment varie le budget disponible au-delà des seuils.

#### Solution

En réécrivant $x=\bar x/3+2(y+wA)/(3p)$, on obtient

$$
\boxed{\frac{\partial x}{\partial p}=-\frac{2(y+wA)}{3p^2}}
$$

Les dérivées du loisir et du travail sont

$$
\boxed{\frac{\partial t}{\partial p}=-\frac{\bar x}{3w}}
$$

$$
\boxed{\frac{\partial l}{\partial p}=\frac{\bar x}{3w}}
$$

La hausse du prix réduit la consommation et le loisir et augmente les heures travaillées. Le renchérissement de la consommation de base absorbe une partie du budget qui finançait du loisir.

On peut aussi dériver $x=\bar x+2M/(3p)$ directement. La perte de revenu excédentaire donne le premier terme négatif et la hausse du prix payé pour chaque unité donne le second.

$$
\frac{\partial x}{\partial p}=-\frac{2\bar x}{3p}-\frac{2M}{3p^2}
$$

Le signe se lit aussi sur cette forme puisque $M>0$. Pour le loisir, la conversion du budget en heures se fait au salaire, qui est fixe dans cette question.

### Q3.5

> [!INDICATION]
> Repérez quelles grandeurs changent quand seul $y$ varie. Réutilisez les parts budgétaires du revenu excédentaire.

#### Solution

Une unité de revenu exogène supplémentaire accroît $M$ d’une unité, à prix et salaire fixés.

$$
\boxed{\frac{\partial x}{\partial y}=\frac{2}{3p}}
$$

$$
\boxed{\frac{\partial t}{\partial y}=\frac{1}{3w}}
$$

$$
\boxed{\frac{\partial l}{\partial y}=-\frac{1}{3w}}
$$

**La consommation et le loisir sont des biens normaux** sur le domaine intérieur. L’individu peut consommer davantage tout en travaillant moins.

Les deux tiers de l’unité monétaire supplémentaire financent la consommation et le dernier tiers finance le loisir. Pour passer de ces montants à des quantités, on divise respectivement par $p$ et $w$.

### Q3.6

> [!INDICATION]
> Déterminez le panier où le loisir utilise tout le temps et vérifiez son appartenance au domaine des logarithmes.

> [!INDICATION]
> Calculez les utilités marginales en ce panier et appliquez la comparaison de la Q2.2. Vous pouvez vérifier le seuil avec la formule intérieure.

#### Solution

Le coin de non-participation est admissible si $D>0$, puisque $x=y/p$ doit excéder $\bar x$. Au point $B=(T,y/p)$,

$$
u_x'(B)=\frac{2p}{3D}
$$

$$
u_t'(B)=\frac{1}{3A}
$$

La condition de la Q2.2 donne un salaire de réservation $D/(2A)$. La condition de coin se réécrit

$$
\boxed{y\ge p\bar x+2w(T-\bar t)}
$$

Dans ce cas, l’optimum unique est $t=T$ avec $x=y/p$. L’égalité est le seuil où l’offre intérieure calculée en Q3.2 atteint zéro. Pour $D\le0$, le coin est hors du domaine des logarithmes. Un choix avec travail existe alors si $M>0$.

À revenu exogène donné, une subvention salariale suffisante peut faire passer le salaire net au-dessus du seuil de réservation. À salaire fixé, diminuer $y$ sous la borne de non-participation fait aussi entrer l’individu sur le marché du travail, pourvu que le choix reste réalisable. Lorsque le coin est admissible, un transfert exogène relève au contraire le salaire de réservation.

On peut contrôler le résultat en raisonnant sur une seule variable. Pour $D>0$, la fonction $F$ d’utilité en fonction des heures travaillées est strictement concave sur le segment admissible. Sa dérivée à droite de zéro est

$$
F'(0^+)=\frac{2w}{3D}-\frac{1}{3A}
$$

Le coin maximise $F$ exactement quand cette dérivée est non positive.

> [!PIEGE]
> Avant de calculer un taux marginal de substitution au coin, contrôlez le domaine de l’utilité en ce point. Avec des logarithmes, une quantité égale au seuil ne permet pas le calcul.

### Q3.7

> [!INDICATION]
> Substituez les demandes optimales dans l’utilité en gardant visibles les écarts aux seuils. Regroupez les deux termes qui contiennent le revenu excédentaire.

#### Solution

On substitue les consommations excédentaires marshalliennes à $a$ et $b$ dans la fonction d’utilité.

$$
\boxed{V(p,w,Z)=\frac23\ln\!\left(\frac{2M}{3p}\right)+\frac13\ln\!\left(\frac{M}{3w}\right)}
$$

Les poids devant les logarithmes ont pour somme un. On peut donc écrire

$$
V(p,w,Z)=\ln M-\ln\!\left[3\left(\frac{p^2w}{4}\right)^{1/3}\right]
$$

À prix fixés, la dérivée par rapport à $Z$ vaut $1/M$. Elle coïncide avec le multiplicateur calculé en Q3.2, comme le prévoit la relation d’enveloppe.

### Q3.8

> [!INDICATION]
> Convertissez la contrainte d’utilité en une relation entre les écarts aux seuils, puis isolez l’un de ces écarts.

> [!INDICATION]
> Minimisez la dépense en remplaçant la variable isolée. Vérifiez que la demande de loisir obtenue respecte le domaine intérieur du sujet.

#### Solution

Le programme dual minimise $px+wt$ pour atteindre au moins $\bar u$, au prix du loisir $w$. La cible est atteinte à l’égalité car l’utilité croît avec chaque quantité et les prix sont positifs. Dans les variables excédentaires,

$$
b=\frac{e^{3\bar u}}{a^2}
$$

Sur la branche intérieure, on minimise donc $pa+w e^{3\bar u}/a^2$ en $a>0$. Cette expression est strictement convexe et tend vers $+\infty$ aux deux extrémités du domaine positif. La condition de minimum donne $pa=2wb$. On en déduit

$$
\boxed{h_x(p,w,\bar u)=\bar x+e^{\bar u}\!\left(\frac{2w}{p}\right)^{1/3}}
$$

$$
\boxed{h_t(p,w,\bar u)=\bar t+e^{\bar u}\!\left(\frac{p}{2w}\right)^{2/3}}
$$

$$
\boxed{h_l(p,w,\bar u)=A-e^{\bar u}\!\left(\frac{p}{2w}\right)^{2/3}}
$$

Ces expressions s’appliquent lorsque $h_t<T$, comme le suppose la question.

Dans la dépense, les deux seuils entrent pour un montant fixe $p\bar x+w\bar t$. Le choix porte sur les dépenses au-delà de cette somme. Après substitution de $b$ par sa valeur sur la courbe cible, on dérive par rapport à $a$.

$$
\frac{\mathrm d}{\mathrm da}\left(pa+\frac{we^{3\bar u}}{a^2}\right)=p-\frac{2we^{3\bar u}}{a^3}
$$

En annulant cette dérivée, on obtient $a^3=2we^{3\bar u}/p$. La racine cubique positive fournit la consommation excédentaire, puis la contrainte d’utilité fournit le loisir excédentaire.

> [!METHODE]
> Le problème marshallien fixe un budget et cherche l’utilité la plus haute. Le problème hicksien fixe une utilité et cherche le budget le plus bas. Dans les deux cas, la contrainte active permet de ramener le calcul à un seul choix.

### Q3.9

> [!INDICATION]
> Valorisez le panier hicksien aux prix courants. Utilisez la relation entre les deux dépenses excédentaires avant de simplifier les puissances.

#### Solution

On évalue la dépense au panier hicksien. Le surcroît de dépense au-delà des seuils correspond à trois fois la dépense de loisir excédentaire, puisque $p(h_x-\bar x)=2w(h_t-\bar t)$.

$$
\boxed{E(p,w,\bar u)=p\bar x+w\bar t+3e^{\bar u}\!\left(\frac{p^2w}{4}\right)^{1/3}}
$$

La dérivation à niveau de satisfaction donné fait apparaître le lemme de Shephard. Ici, les deux égalités se vérifient directement sur la formule de la dépense minimale.

$$
\frac{\partial E}{\partial p}=h_x
$$

$$
\frac{\partial E}{\partial w}=h_t
$$

La dépense minimale est un budget complet, qui valorise toute heure de loisir au salaire. La valeur correspondante en revenu exogène s’obtient en retranchant $wT$. À l’utilité initiale du problème primal, la dualité donne le contrôle suivant.

$$
E\bigl(p,w,V(p,w,Z)\bigr)=Z
$$

### Q3.10.1

> [!INDICATION]
> Développez le revenu disponible au-delà des seuils pour isoler la partie qui varie avec le salaire.

> [!INDICATION]
> Écrivez l’offre de travail comme la somme d’un terme constant et d’un terme qui dépend de l’inverse du salaire. Déduisez-en le sens d’une variation de $w$.

#### Solution

À $p$, $y$ et $T$ fixés, $M$ varie avec $w$ selon $M=wA+D$. Les demandes intérieures donnent

$$
\boxed{\frac{\mathrm d x}{\mathrm d w}=\frac{2A}{3p}}
$$

$$
\boxed{\frac{\mathrm d l}{\mathrm d w}=\frac{D}{3w^2}}
$$

**La consommation augmente dans tous les cas.** L’offre de travail augmente si $y>p\bar x$, reste constante si $y=p\bar x$ et diminue si $y<p\bar x$.

Pour comparer deux salaires $w$ et $w'$ à l’intérieur, on peut également soustraire les niveaux de travail issus de la formule marshallienne. À $y$ fixé,

$$
l(w')-l(w)=\frac{D(w'-w)}{3ww'}
$$

Le signe obtenu par dérivation vaut donc aussi pour une hausse finie entre deux optima intérieurs. La réponse du loisir est opposée à celle du travail puisque le temps total est donné.

### Q3.10.2

> [!INDICATION]
> Évaluez la demande marshallienne au revenu nécessaire pour obtenir l’utilité cible. À quel objet du problème dual correspond-elle ?

> [!INDICATION]
> Calculez d’un côté le coût du loisir initial quand son prix change et de l’autre la variation de la valeur du temps disponible.

#### Solution

Soit $q$ l’une des deux fonctions marshalliennes $x$ et $l$. L’identité de dualité à utilité fixée s’écrit

$$
q\bigl(p,w,E(p,w,\bar u)\bigr)=h_q(p,w,\bar u)
$$

On la dérive en $w$ à $\bar u$ fixé. La dérivée de la dépense par rapport à $w$ égale $h_t$ d’après la fonction de dépense. En évaluant en $\bar u=V(p,w,Z)$, on a $h_t=t$. Il vient

$$
\left.\frac{\partial q}{\partial w}\right|_{Z}=\left.\frac{\partial h_q}{\partial w}\right|_{\bar u}-t\frac{\partial q}{\partial Z}
$$

Une hausse de $w$ à revenu exogène $y$ fixé accroît aussi $Z$ de $T\,\mathrm dw$. La dérivée totale ajoute donc $T\,\partial q/\partial Z$ à la dérivée à $Z$ fixé. Les relations de Slutsky pertinentes sont

$$
\boxed{\left.\frac{\mathrm dx}{\mathrm dw}\right|_y=\left.\frac{\partial h_x}{\partial w}\right|_{\bar u}+l\frac{\partial x}{\partial Z}}
$$

$$
\boxed{\left.\frac{\mathrm dl}{\mathrm dw}\right|_y=\left.\frac{\partial h_l}{\partial w}\right|_{\bar u}+l\frac{\partial l}{\partial Z}}
$$

Le gain de richesse au premier ordre est $l\,\mathrm dw$, soit la hausse du revenu complet diminuée de la hausse du coût du loisir initial.

Une façon de lire l’identité est de calculer le revenu exogène nécessaire pour maintenir exactement l’utilité initiale. Sur cette trajectoire, $y$ est la dépense minimale diminuée de $wT$. Sa dérivée est $h_t-T$. Au point de départ, on retrouve

$$
\left.\frac{\mathrm dy}{\mathrm dw}\right|_{u_0}=-l
$$

Ainsi, maintenir la satisfaction exige au premier ordre de retirer le surcroît de revenu procuré par les heures de travail initiales. Cette écriture fournit la compensation marginale utilisée par la politique de la Q3.11.

> [!PIEGE]
> Fixer $Z$ est une étape de calcul de la relation de Slutsky. Pour l’expérience demandée, c’est $y$ qui est fixé, donc la variation du salaire change aussi la valeur de la dotation en temps.

### Q3.10.3

> [!INDICATION]
> Dérivez les puissances de $w$ dans les demandes compensées. À quel panier faut-il évaluer ces dérivées ?

> [!INDICATION]
> Pour l’effet de richesse, réutilisez les dérivées par rapport au revenu exogène, puis valorisez le pouvoir d’achat supplémentaire conformément à la Q3.10.2.

#### Solution

L’effet de substitution sur la consommation est $(h_x-\bar x)/(3w)$, puisque la consommation excédentaire varie comme $w^{1/3}$. L’effet de substitution sur les heures travaillées est $2(h_t-\bar t)/(3w)$, puisque le loisir excédentaire varie comme $w^{-2/3}$. On évalue les deux dérivées au panier initial.

Pour obtenir les effets de richesse, on multiplie par $l$ les dérivées par rapport au revenu exogène calculées à la Q3.5. Par unité de salaire supplémentaire, on obtient les effets suivants.

$$
\begin{array}{lcc}
\text{Effet} & \text{Consommation } x & \text{Travail } l \\
\hline
\text{Substitution} & \dfrac{2M}{9pw} & \dfrac{2M}{9w^2} \\[6pt]
\text{Richesse} & \dfrac{2l}{3p} & -\dfrac{l}{3w} \\[6pt]
\text{Total} & \dfrac{2A}{3p} & \dfrac{D}{3w^2}
\end{array}
$$

Le loisir devient plus cher, ce qui favorise par substitution la consommation et le travail. Le gain de richesse augmente la demande de consommation et de loisir. Les effets se renforcent donc pour $x$ et s’opposent pour $l$. Les sommes se simplifient en utilisant $l=A-M/(3w)$ et $D=M-wA$.

Lorsque $y=p\bar x$, l’offre vaut deux fois le loisir excédentaire et les effets se compensent exactement. Les deux effets s’expriment par unité de variation du salaire. Un changement infinitésimal $\mathrm dw$ multiplie chaque valeur du tableau par $\mathrm dw$.

### Q3.11.1

> [!INDICATION]
> Cherchez le revenu complet qui rend tout juste accessible l’utilité initiale au nouveau salaire.

> [!INDICATION]
> Choisissez la fonction de demande qui maintient l’utilité constante et comparez le temps de loisir aux deux salaires.

#### Solution

Notons $u_0=V(p,w,Z)$ et $\lambda=1+\tau$, de sorte que $w'=\lambda w$. Pour conserver $u_0$, le nouveau revenu complet doit être $E(p,w',u_0)$, ce qui fixe $y'$.

$$
y'=E(p,w',u_0)-w'T
$$

Le loisir excédentaire hicksien est proportionnel à $w^{-2/3}$. Le passage au nouveau salaire donne

$$
\boxed{l'-l=(t-\bar t)\bigl(1-\lambda^{-2/3}\bigr)}
$$

Comme $\lambda>1$, **les heures travaillées augmentent strictement**. Le ménage travaille déjà dans la situation initiale intérieure et son loisir reste inférieur à $T$ après la réforme.

Le nouveau loisir reste aussi strictement au-dessus de $\bar t$, car le loisir excédentaire initial est multiplié par un facteur strictement positif. L’expérience porte sur la marge intensive, c’est-à-dire sur les heures travaillées d’un individu déjà en emploi. Le paramètre $\varepsilon$ de taxation est déterminé par la contrainte de compensation une fois $\tau$ choisi.

### Q3.11.2

> [!INDICATION]
> Suivez la consommation excédentaire dans la demande qui préserve l’utilité. Vous pouvez vérifier le résultat en reportant les deux nouveaux écarts dans les logarithmes.

#### Solution

À utilité constante et à $p$ fixé, la consommation excédentaire hicksienne est proportionnelle à $w^{1/3}$. Il vient

$$
\boxed{x'-x=(x-\bar x)\bigl(\lambda^{1/3}-1\bigr)}
$$

**La consommation augmente strictement.** Le panier final compense la baisse du loisir par davantage de consommation.

Un contrôle direct consiste à élever l’indice d’utilité exponentié à la puissance trois. On obtient le produit du carré de l’écart de consommation et de l’écart de loisir. Le premier facteur est multiplié par $\lambda^{2/3}$ et le second par $\lambda^{-2/3}$, si bien que le produit est invariant.

$$
(x'-\bar x)^2(t'-\bar t)=(x-\bar x)^2(t-\bar t)
$$

### Q3.11.3

> [!INDICATION]
> Écrivez séparément le prélèvement sur le revenu exogène et le versement par heure effectivement travaillée après la réforme.

> [!INDICATION]
> Exprimez les deux revenus exogènes à partir des dépenses minimales pour le même niveau d’utilité.

> [!INDICATION]
> Réévaluez le nouveau panier aux prix initiaux et comparez la dépense obtenue à la dépense minimale initiale.

#### Solution

Notons $\Delta w=w'-w$. La recette fiscale $R$ est égale à $\varepsilon y$ et le coût de la subvention $S$ porte sur les heures finales.

$$
R=y-y'
$$

$$
S=\Delta w\,l'
$$

Soient $E_0=E(p,w,u_0)$ et $E_1=E(p,w',u_0)$ les dépenses minimales aux deux salaires. En écrivant le revenu exogène comme la dépense minimale diminuée de la valeur du temps disponible, on obtient

$$
R=T\Delta w-(E_1-E_0)
$$

$$
S-R=(E_1-E_0)-\Delta w\,t'
$$

Au salaire initial, le panier final coûte $E_1-\Delta w\,t'$. Ce coût dépasse strictement $E_0$, puisque le panier final atteint $u_0$, diffère du panier initial et que le minimum de dépense est unique. Ainsi,

$$
\boxed{S-R>0}
$$

Le raisonnement symétrique montre qu’au nouveau salaire le panier initial coûte strictement plus que $E_1$. On en déduit $R>\Delta w\,l>0$, donc l’ajustement de $y$ est bien une taxe. **La réforme est déficitaire.** La taxe compensatrice par unité de subvention horaire est comprise entre les heures travaillées avant et après la réforme. La subvention est versée sur toutes les heures finales. Au premier ordre, recette et coût valent $l\,\Delta w$.

Si le revenu exogène après impôt doit rester strictement positif, la hausse de salaire doit aussi satisfaire $R<y$. Par continuité, une hausse positive assez faible respecte cette condition.

On peut aussi chiffrer le déficit à partir de la dépense minimale. Posons $\alpha=\lambda^{1/3}$. Au salaire initial, la dépense excédentaire est $M$. Elle est multipliée par $\alpha$ au nouveau salaire, et la dépense incompressible de loisir augmente de $\bar t\,\Delta w$. La recette est donc

$$
R=wA(\lambda-1)-M(\alpha-1)
$$

Dans l’expression de $S-R$, la dépense incompressible de loisir s’annule. En utilisant $t'-\bar t=M/(3w\alpha^2)$ et $\lambda=\alpha^3$, on obtient

$$
S-R=\frac{M(\alpha-1)^2(2\alpha+1)}{3\alpha^2}
$$

Le facteur $(\alpha-1)^2$ explique que l’équilibre apparent au premier ordre coexiste avec un déficit pour toute hausse finie admissible.

> [!PIEGE]
> Pour le budget public, valorisez la subvention avec les heures finales. Pour une comparaison marginale au point de départ, utilisez les heures initiales.

## Bilan

Au moment de reprendre le sujet, essayez de reconstruire trois raisonnements.

- **Trouver le coin.** Placez le panier obtenu avec zéro heure de travail, puis traduisez la pente de sa courbe d’indifférence en salaire de réservation. La même méthode s’applique à d’autres choix où une quantité se heurte à une borne.
- **Suivre une variation de prix avec une dotation.** Pour une petite variation de prix, calculez la variation de la valeur de la dotation et celle du coût du panier initial à quantités inchangées. La première diminuée de la seconde donne le gain de richesse à introduire dans Slutsky.
- **Contrôler une politique compensée.** Obtenez le nouveau panier et le nouveau revenu exogène avec la fonction de dépense. Comparez ensuite la recette au coût calculé sur le panier final. La comparaison des dépenses aux deux salaires permet de signer le déficit pour une réforme finie.

Pour refaire les calculs, revoyez les conditions de complémentarité, les demandes pour une utilité logarithmique et la dérivation d’une fonction de dépense. Les Q2.2, Q3.8 et Q3.10.2 permettent de tester séparément ces trois prérequis.
