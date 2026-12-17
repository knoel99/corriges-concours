# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8da51ec92bad8371b9187fb400deb5d84644a329#diff-516c97377e4ba1afe0211cfb025d1772ff07a9bf1e34932d79bef69581d31972) |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Elle étudie l’arbitrage entre consommation et loisir, d’abord pour une offre de travail positive, puis avec la possibilité de ne pas travailler. La dernière partie spécifie les préférences et examine la réponse au salaire, puis les effets d’une subvention salariale compensée par un impôt sur le revenu exogène.

## 1ère Partie — Arbitrage entre consommation et loisir

### Q1.1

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

### Q1.2.1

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

### Q1.2.2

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

### Q1.2.3

#### Solution

Au point régulier où $\theta>0$, la division des conditions de stationnarité donne

$$
\boxed{\frac{u_t'}{u_x'}=\frac{w}{p}}
$$

La droite budgétaire est tangente à la courbe d’indifférence. Par convexité des préférences, elle soutient l’ensemble des paniers au moins aussi appréciés, les paniers strictement préférés étant du côté des dépenses plus élevées. La quantité de consommation que l’individu est prêt à céder pour une heure de loisir supplémentaire égale la consommation que cette heure lui coûte en salaire perdu. De façon équivalente, les utilités marginales par unité monétaire dépensée sont égales. En cas de gradient nul, l’optimum se caractérise directement par la plus haute courbe d’indifférence accessible.

### Q1.3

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

### Q1.4

#### Solution

Lorsque $w$ augmente, le point $B=(T,y/p)$ reste fixe. L’ordonnée à l’origine augmente et la pente devient plus forte en valeur absolue. La droite pivote autour de $B$ et se relève à gauche de ce point.

En supposant que les optima considérés existent, on trace sur le graphique une parallèle à la nouvelle droite qui soutient la courbe d’indifférence initiale. Le point compensé offre au plus autant de loisir que le panier initial. Un panier au même niveau d’utilité avec plus de loisir coûtait déjà au moins autant que le panier initial. Au nouveau salaire, il coûterait strictement plus. L’effet de substitution accroît donc faiblement l’offre de travail. La consommation compensée ne peut pas baisser, car avec moins de consommation et au plus autant de loisir, le panier compensé aurait coûté moins cher aux prix initiaux.

Le passage de la droite compensée à la nouvelle droite procure un gain de pouvoir d’achat, puisque le panier initial reste abordable avec une marge égale à la hausse du salaire multipliée par les heures initialement travaillées. Par non-satiété locale, l’individu atteint donc une courbe d’indifférence plus élevée. Si la consommation est un bien normal, l’effet de richesse accroît aussi la consommation. Si le loisir est normal, cet effet de richesse accroît le loisir et réduit le travail. Si le loisir est inférieur, il agit en sens inverse.

**L’effet total sur l’offre de travail est indéterminé.** Si le loisir est normal, l’offre augmente lorsque l’effet de substitution l’emporte sur l’effet de richesse et baisse dans le cas inverse.

### Q1.5

#### Solution

Une hausse de $y$ translate la droite budgétaire vers le haut de $\Delta y/p$, y compris au point d’abscisse $T$. Sa pente $-w/p$ reste constante.

La hausse de $y$ produit **un pur effet de richesse**, alors qu’une hausse de $w$ modifie aussi le prix relatif du loisir. Si le loisir est normal, la hausse de $y$ augmente le loisir et réduit le travail. Les axiomes posés ne fixent pas le signe de cet effet.

## 2ème Partie — Non-participation au marché du travail

### Q2.1

#### Solution

Le domaine est $x>0$ et $t>0$. On ajoute la borne $t\le T$ à la contrainte de budget, avec $\theta\ge0$ pour le budget et $\delta\ge0$ pour cette borne.

$$
\boxed{\mathcal L(x,t,\theta,\delta)=u(x,t)+\theta(Z-px-wt)+\delta(T-t)}
$$

### Q2.2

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

### Q2.3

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

### Q2.4

#### Solution

Une subvention versée par heure travaillée accroît le salaire net perçu, à $y$ et $p$ fixés. Dans le cas régulier où $u_x'(B)>0$, le salaire de réservation est inchangé puisque le panier de non-participation $B$ reste le même. Il suffit que le salaire net dépasse strictement $w_R$. La droite budgétaire pivote alors assez autour de $B$ pour qu’une petite quantité de travail procure un gain d’utilité.

Si $u_x'(B)=0$ et $u_t'(B)>0$, aucune subvention horaire finie ne suffit d’après la Q2.2. Si les deux dérivées s’annulent, il faut vérifier qu’au nouveau salaire un panier avec travail est strictement préféré à $B$.

## 3ème Partie — Préférences logarithmiques avec seuils

### Q3.1

#### Solution

$\bar x$ est un seuil de consommation incompressible et $\bar t$ un seuil de loisir incompressible. On doit avoir $x>\bar x$ et $t>\bar t$ pour que les logarithmes soient définis. À quantité excédentaire de l’autre bien fixée, l’utilité tend vers $-\infty$ lorsqu’un de ces seuils est approché. Le temps de travail est donc strictement inférieur à $T-\bar t$.

### Q3.2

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

### Q3.3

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

### Q3.4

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

### Q3.5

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

### Q3.6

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

### Q3.7

#### Solution

On substitue les consommations excédentaires marshalliennes à $a$ et $b$ dans la fonction d’utilité.

$$
\boxed{V(p,w,Z)=\frac23\ln\!\left(\frac{2M}{3p}\right)+\frac13\ln\!\left(\frac{M}{3w}\right)}
$$

### Q3.8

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

### Q3.9

#### Solution

On évalue la dépense au panier hicksien. Le surcroît de dépense au-delà des seuils correspond à trois fois la dépense de loisir excédentaire, puisque $p(h_x-\bar x)=2w(h_t-\bar t)$.

$$
\boxed{E(p,w,\bar u)=p\bar x+w\bar t+3e^{\bar u}\!\left(\frac{p^2w}{4}\right)^{1/3}}
$$

### Q3.10.1

#### Solution

À $p$, $y$ et $T$ fixés, $M$ varie avec $w$ selon $M=wA+D$. Les demandes intérieures donnent

$$
\boxed{\frac{\mathrm d x}{\mathrm d w}=\frac{2A}{3p}}
$$

$$
\boxed{\frac{\mathrm d l}{\mathrm d w}=\frac{D}{3w^2}}
$$

**La consommation augmente dans tous les cas.** L’offre de travail augmente si $y>p\bar x$, reste constante si $y=p\bar x$ et diminue si $y<p\bar x$.

### Q3.10.2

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

### Q3.10.3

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

### Q3.11.1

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

### Q3.11.2

#### Solution

À utilité constante et à $p$ fixé, la consommation excédentaire hicksienne est proportionnelle à $w^{1/3}$. Il vient

$$
\boxed{x'-x=(x-\bar x)\bigl(\lambda^{1/3}-1\bigr)}
$$

**La consommation augmente strictement.** Le panier final compense la baisse du loisir par davantage de consommation.

### Q3.11.3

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

## Bilan

Une hausse du salaire fait pivoter la droite budgétaire autour du panier de non-participation, où le taux marginal de substitution détermine le salaire de réservation. Dans le modèle logarithmique, le signe de la réponse non compensée du travail dépend du revenu exogène net du coût du seuil de consommation. À utilité constante, la hausse du salaire accroît les heures travaillées et la consommation, et son financement par la taxe compensatrice laisse un déficit.
