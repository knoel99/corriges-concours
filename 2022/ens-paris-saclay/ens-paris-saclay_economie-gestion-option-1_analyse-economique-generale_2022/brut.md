# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/75abd6941f9d5db218f354efee95c795f461f5c0#diff-711b5ee3683d4f693bdfde3806c4bab7fd421537ea4cc9821786166d6005e87a) |

## Présentation du sujet

L’épreuve du 19 avril 2022 dure quatre heures, sans calculatrice. La première partie étudie une entreprise dont la technologie est $y(\ell,k)=\sqrt{\ell}+\sqrt{k}$. Elle choisit d’abord sa production, puis cherche à atteindre une quantité donnée au moindre coût. La seconde porte sur le salaire, l’effort et le partage du surplus quand la firme ne peut pas imposer l’effort. Les deux parties reprennent la numérotation de l’énoncé.

## 1ère Partie

On note $\ell$ le travail et $k$ le capital, tous deux positifs ou nuls. Les prix des facteurs $w$ et $r$ sont strictement positifs. On prend un prix du bien $p>0$ et une cible $\bar y>0$, sauf indication contraire.

### Q1.1
#### Solution

Pour tout multiplicateur $t>1$, la technologie vérifie

$$y(t\ell,tk)=\sqrt{t}\,(\sqrt{\ell}+\sqrt{k}).$$

Comme $\sqrt{t}<t$, la production augmente moins que proportionnellement dès que la production initiale est positive. La fonction est homogène de degré $1/2$. Les **rendements d’échelle sont décroissants**.

### Q1.2
#### Solution

La firme maximise sur le quadrant positif le profit

$$\Pi(\ell,k)=p\sqrt{\ell}-w\ell+p\sqrt{k}-rk.$$

Les deux termes en racine ont une dérivée infinie à droite en zéro. L’optimum est intérieur et la stricte concavité assure l’unicité du maximum. Les conditions du premier ordre sont

$$\frac{p}{2\sqrt{\ell}}=w,$$

$$\frac{p}{2\sqrt{k}}=r.$$

Les demandes de facteurs sont donc

$$\boxed{\ell(p,w,r)=\frac{p^2}{4w^2}},$$

$$\boxed{k(p,w,r)=\frac{p^2}{4r^2}}.$$

Pour un prix du bien nul, la firme choisit l’origine, ce que donnent aussi ces formules.

### Q1.3
#### Solution

Sur l’isoquante de niveau $\bar y$, le capital nécessaire vérifie

$$k=(\bar y-\sqrt{\ell})^2$$

pour $\ell$ compris entre zéro et $\bar y^2$. À l’intérieur de cet intervalle,

$$\frac{\mathrm dk}{\mathrm d\ell}=-\sqrt{\frac{k}{\ell}}.$$

Une hausse du travail permet d’économiser du capital à production constante. La pente varie le long de l’isoquante. Les facteurs sont donc **techniquement substituables, de façon imparfaite**. À prix du produit fixé, en revanche, les demandes de Q1.2 sont indépendantes du prix de l’autre facteur. La substitution à production constante se trouve alors exactement compensée par la variation de la production.

### Q1.4
#### Solution

Le taux marginal de substitution technique (TMST) $T$, en unités de capital économisées par unité de travail supplémentaire, est le rapport de la productivité marginale du travail à celle du capital.

$$T=\sqrt{\frac{k}{\ell}}.$$

En prenant le logarithme du rapport capital-travail, on obtient

$$\ln(k/\ell)=2\ln T.$$

L’élasticité de substitution le long d’une isoquante est la dérivée de ce logarithme par rapport à celui du taux marginal de substitution technique. Elle est constante.

$$\sigma=\frac{\mathrm d\ln(k/\ell)}{\mathrm d\ln T}$$

$$\boxed{\sigma=2}.$$

### Q1.5
#### Solution

En additionnant les racines des demandes de Q1.2, on obtient l’offre

$$\boxed{y(p,w,r)=\frac p2\left(\frac1w+\frac1r\right)}.$$

### Q1.6
#### Solution

Les conditions du premier ordre donnent $w\ell=p\sqrt{\ell}/2$ et $rk=p\sqrt{k}/2$. Le coût total absorbe donc la moitié de la recette. Le profit maximal vaut

$$\boxed{\pi(p,w,r)=\frac{p^2}{4}\left(\frac1w+\frac1r\right)}.$$

### Q1.7
#### Solution

Au maximum, les dérivées de $\Pi$ par rapport aux quantités sont nulles. Les effets des prix qui passent par l’ajustement des quantités disparaissent donc au premier ordre. D’après le lemme de Hotelling, la dérivée du profit maximal par rapport à chaque prix donne la quantité nette offerte correspondante. On retrouve l’offre du bien par

$$\boxed{\frac{\partial\pi}{\partial p}=\frac p2\left(\frac1w+\frac1r\right)}$$

et les demandes de facteurs en changeant le signe des deux autres dérivées.

$$\boxed{-\frac{\partial\pi}{\partial w}=\frac{p^2}{4w^2}}$$

$$\boxed{-\frac{\partial\pi}{\partial r}=\frac{p^2}{4r^2}}$$

### Q1.8
#### Solution

On minimise $w\ell+rk$ sous la contrainte $\sqrt{\ell}+\sqrt{k}\geq\bar y$. Les prix étant positifs, une production excédentaire permettrait une réduction de coût. La contrainte est donc saturée.

Posons $x=\sqrt{\ell}$ et $z=\sqrt{k}$. Avec $z=\bar y-x$, le coût à minimiser sur $[0,\bar y]$ est

$$F(x)=wx^2+r(\bar y-x)^2.$$

Cette fonction strictement convexe admet pour dérivée

$$F'(x)=2(w+r)x-2r\bar y.$$

Son unique minimum est intérieur, en $x_0=r\bar y/(w+r)$. Il reste $z_0=w\bar y/(w+r)$. En revenant aux quantités physiques, on obtient les demandes conditionnelles

$$\boxed{\ell(w,r,\bar y)=\left(\frac{r\bar y}{w+r}\right)^2},$$

$$\boxed{k(w,r,\bar y)=\left(\frac{w\bar y}{w+r}\right)^2}.$$

### Q1.9
#### Solution

La dépense minimale se déduit des deux demandes.

$$C(w,r,\bar y)=\frac{wr^2+rw^2}{(w+r)^2}\,\bar y^2.$$

En factorisant $wr(w+r)$ au numérateur, il vient

$$\boxed{C(w,r,\bar y)=\frac{wr}{w+r}\,\bar y^2}.$$

### Q1.10
#### Solution

Dans le plan du travail en abscisse et du capital en ordonnée, l’isoquante décroissante et strictement convexe relie $(0,\bar y^2)$ à $(\bar y^2,0)$. Les droites d’isocoût de dépense $D$ ont pour équation

$$k=\frac{D}{r}-\frac{w}{r}\ell.$$

La droite de dépense minimale touche l’isoquante en un point unique. Les pentes y coïncident, ce qui donne

$$\boxed{\sqrt{\frac{k}{\ell}}=\frac{w}{r}}.$$

Pour les dessins, on choisit à titre d’illustration $\bar y=6$ et $w=1$. Avec $r=2$, l’isocoût minimal (`o`) de dépense 24 touche l’isoquante (`*`) en **A de coordonnées $(16,4)$**. Le tracé schématique est limité aux 24 premières unités sur chaque axe.

```text
   k ^
 24  | *
     |  *
 22  |  *
     |   *
 20  |    *
     |    *
 18  |     *
     |      *
 16  |       *
     |        *
 14  |         *
     |          *
 12  o            *
     |   o         *
 10  |       o       *
     |           o     *
  8  |               o   *
     |                   o  *
  6  |                       o*
     |                           *
  4  |                               A
     |                                   *
  2  |                                       o *
     |                                           o   *
  0  +-----------------------------------------------o> l
     0       4       8       12      16      20      24
```

### Q1.11
#### Solution

À dépense inchangée, la baisse de $r$ fait pivoter l’isocoût autour de son intersection avec l’axe du travail. Sa pente devient plus négative. La nouvelle tangence se trouve **plus haut et plus à gauche sur la même isoquante**.

En effet, la part $r/(w+r)$ diminue et la part $w/(w+r)$ augmente dans les racines des demandes de Q1.8. Le producteur utilise **moins de travail et plus de capital** à production constante. Le coût minimal diminue puisque l’ancien panier, qui contient du capital, coûte déjà moins cher.

Dans le même exemple, si $r$ passe de 2 à $1/2$, la firme passe de A à **B de coordonnées $(4,16)$**. Le nouvel isocoût (`+`) de dépense 12 et l’ancien (`o`) sont tangents à l’isoquante (`*`) en deux points différents. Les deux isocoûts se croisent en $(8,8)$, repéré par `x`.

```text
   k ^
 24  + *
     |+ *
 22  | +*
     |  +*
 20  |   +*
     |    *
 18  |     *
     |      *
 16  |       B
     |        *
 14  |         *
     |          *
 12  o           +*
     |   o        +*
 10  |       o     + *
     |           o  +  *
  8  |               x   *
     |                +  o  *
  6  |                 +     o*
     |                  +        *
  4  |                   +           A
     |                    +              *
  2  |                     +                 o *
     |                      +                    o   *
  0  +-----------------------+-----------------------o> l
     0       4       8       12      16      20      24
```

### Q1.12
#### Solution

À production fixée, le lemme de Shephard donne les demandes conditionnelles en dérivant le coût minimal par rapport aux prix des facteurs. Ici, on retrouve directement

$$\boxed{\frac{\partial C}{\partial w}=\frac{r^2\bar y^2}{(w+r)^2}},$$

$$\boxed{\frac{\partial C}{\partial r}=\frac{w^2\bar y^2}{(w+r)^2}}.$$

Le premier résultat donne la quantité de travail et le second la quantité de capital. En effet, dans l’expression de Q1.8, la variation de la racine optimale du travail est multipliée par $F'(x_0)$, qui s’annule. Il reste les dérivées directes de la dépense par rapport aux prix.

### Q1.13
#### Solution

Pour multiplier la production par $\lambda>0$, l’homogénéité de degré $1/2$ permet de multiplier les deux facteurs par $\lambda^2$. Si un autre panier produisait cette nouvelle quantité à moindre coût, diviser ses deux composantes par $\lambda^2$ contredirait l’optimalité du panier initial. Ainsi,

$$\boxed{C(w,r,\lambda\bar y)=\lambda^2 C(w,r,\bar y)}.$$

Les rendements décroissants se traduisent ici par un **coût strictement convexe en production**. Le coût moyen $wr\bar y/(w+r)$ est croissant et le coût marginal vaut le double du coût moyen.

### Q1.14.1
#### Solution

Les plafonds délimitent un rectangle de sommet supérieur droit $(\bar\ell,\bar k)$. Seul l’arc de l’isoquante situé dans ce rectangle est admissible pour produire exactement $\bar y$. Le sommet supérieur droit produit strictement plus que la cible. Au minimum, la firme ne peut donc pas épuiser simultanément les deux stocks.

Chaque stock est ici limité à 16 unités. Les étoiles marquent l’arc admissible et les points fins ses prolongements exclus. Les lettres a, b et t repèrent les isocoûts qui passent respectivement par A, B et T. Le symbole `x` marque le croisement de deux isocoûts.

```text
   k ^
 20  |    .b
     |    . b
 18  t     .b
     | t    .b
 16  |---t---B-----------------------+
     |     t  *                      |
 14  |       tb*                     |
     |         x*                    |
 12  |         b t*                  |
     |          b  *                 |
 10  |          b    *               |
     |           b     T             |
  8  a           b       *           |
     |       a    b        t*        |
  6  |            b  a       t*      |
     |             b         a t *   |
  4  |             b             t   A
     |              b              t |   .   a
  2  |              b                t       .
     |               b               | t
  0  +---------------b---------------+---t----> l
     0       4       8       12      16      20
```

Pour un salaire unitaire et une production de 6, chaque prix du capital donne un seul minimum.

- **B, plafond de capital.** Pour $r=1/4$, l’isocoût minimal $\ell+k/4=8$ rencontre l’arc à son extrémité $(4,16)$.
- **T, tangence intérieure.** Pour $r=1$, l’isocoût $\ell+k=18$ est tangent à la courbe en $(9,9)$.
- **A, plafond de travail.** Pour $r=4$, l’isocoût minimal $\ell+4k=32$ rencontre l’arc à son extrémité $(16,4)$.

**Si la tangence libre est exclue, le minimum se déplace à l’extrémité de l’arc du côté de cette tangence.** Un plafond qui dépasse l’intersection de l’isoquante avec son axe ne retranche aucune portion de l’arc.

### Q1.14.2
#### Solution

Notons $a=\sqrt{\bar\ell}$ et $b=\sqrt{\bar k}$. Avec les variables de Q1.8, le travail impose $x\leq a$. Comme $z=\bar y-x$, le capital impose $x\geq\bar y-b$. L’intervalle admissible est

$$I=[\max(0,\bar y-b),\min(a,\bar y)].$$

Il est non vide puisque $\bar y<a+b$. Comme $F$ décroît jusqu’à $x_0$ puis croît, son minimum sur $I$ est le point de cet intervalle le plus proche de $x_0$. Rappelons les deux racines du choix libre.

$$x_0=\frac{r\bar y}{w+r}$$

$$z_0=\frac{w\bar y}{w+r}$$

Les **demandes conditionnelles sous plafonds** sont les suivantes.

**Tangence accessible.** Si $x_0\leq a$ et $z_0\leq b$, les plafonds autorisent le choix libre.

$$\boxed{(\ell^c,k^c)=(x_0^2,z_0^2)}$$

**Travail limité.** Si $x_0>a$, le minimum est à la borne supérieure $a$. Le complément en racine de capital est strictement inférieur à $b$.

$$\boxed{(\ell^c,k^c)=\big(\bar\ell,(\bar y-a)^2\big)}$$

**Capital limité.** Si $z_0>b$, le minimum est à la borne inférieure $\bar y-b$. La racine du travail reste strictement inférieure à $a$.

$$\boxed{(\ell^c,k^c)=\big((\bar y-b)^2,\bar k\big)}$$

Les deux dépassements stricts sont incompatibles puisque $x_0+z_0=\bar y$ et $\bar y<a+b$. À égalité avec un plafond, la tangence libre se trouve sur le bord et le panier reste inchangé. Pour une cible nulle, le minimum est l’origine.

## 2ème Partie

La firme fixe le salaire $w$, puis le salarié qui accepte choisit son effort $e$. Ces deux variables sont positives ou nulles. On retient la participation lorsque le gain net du salarié est nul. Sans intéressement, le salarié supporte le coût de l’effort et la firme reçoit la production $100e$. Leurs gains respectifs sont

$$G(w,e)=w-e^2,$$

$$\pi(w,e)=100e-w.$$

### Q1.1.1
#### Solution

Une fois le salaire fixé, le salarié maximise $w-e^2$. Tout effort strictement positif réduit son gain, donc

$$\boxed{e^*(w)=0}.$$

### Q1.1.2
#### Solution

La firme anticipe une production nulle pour tout salaire. Elle maximise donc $-w$ sur les salaires admissibles et propose

$$\boxed{w^*=0}.$$

### Q1.1.3
#### Solution

Les deux gains sont nuls. Pourtant, le surplus total associé à l’effort est

$$S(e)=100e-e^2.$$

Il est positif pour tout effort strictement compris entre 0 et 100. Par exemple, avec un effort de 50 et un salaire de 3 000, le salarié gagnerait 500 et la firme 2 000.

L’équilibre est **inefficace**. Le salarié supporte tout le coût de l’effort sans recevoir de rémunération supplémentaire pour la production qu’il engendre. La firme ne peut lui imposer l’effort mutuellement avantageux.

### Q1.2.1
#### Solution

Pour un effort donné, tout salaire supérieur à $e^2$ pourrait être réduit sans perdre la participation du salarié. La firme choisit donc $w=e^2$. Son profit se réécrit

$$100e-e^2=2\,500-(e-50)^2.$$

Le maximum unique donne

$$\boxed{(\hat w,\hat e)=(2\,500,50)}.$$

Le salarié obtient **un gain nul** et la firme reçoit **2 500**. Cette dernière capte l’intégralité du surplus maximal.

### Q1.2.2
#### Solution

Ce couple est l’**optimum de premier rang** si la firme peut fixer l’effort. Après acceptation du salaire de 2 500, le salarié gagnerait zéro en fournissant l’effort de 50. Il gagnerait 2 500 en choisissant l’effort nul. La participation est assurée, mais l’effort visé ne satisfait pas la contrainte d’incitation. Le salaire fixe seul ne permet donc pas de réaliser ce couple.

### Q1.3.1
#### Solution

Avec un intéressement de 40 % au profit après salaire, le gain de l’employé vaut

$$G(w,e)=0{,}6w+400-(e-20)^2.$$

L’effort optimal est indépendant de la partie fixe.

$$\boxed{e^{**}=20}$$

### Q1.3.2
#### Solution

À cet effort, le salarié gagne $0{,}6w+400$, montant strictement positif pour tout salaire admissible. Le profit de la firme est

$$\pi(w,20)=1\,200-0{,}6w.$$

Il décroît avec le salaire, d’où

$$\boxed{w^{**}=0}.$$

### Q1.3.3
#### Solution

La production vaut 2 000. Le salarié perçoit 800 d’intéressement et supporte un coût de 400. Les gains nets sont

$$\boxed{(G,\pi)=(400,1\,200)}.$$

**Les deux parties gagnent à l’intéressement** par rapport au salaire fixe seul. Le surplus atteint 1 600. Il reste inférieur à 2 500 car le salarié ne reçoit que 40 des 100 unités produites par une unité d’effort supplémentaire.

### Q1.3.4
#### Solution

À 20 %, le gain du salarié devient

$$G(w,e)=0{,}8w+100-(e-10)^2.$$

Le salarié choisit donc un effort de 10. La firme maximise $800-0{,}8w$ et conserve un salaire fixe nul. La production vaut 1 000. Sur les 200 versés au salarié, 100 couvrent le coût d’effort. La participation est stricte et les gains sont

$$\boxed{(G,\pi)=(100,800)}.$$

La firme conserve 80 % au lieu de 60 %, mais la production est réduite de moitié. **Les deux gains diminuent par rapport au taux de 40 %**. La variation de l’effort modifie la somme à partager.

### Q1.3.5.1
#### Solution

Pour un taux $\gamma$ compris entre 0 et 1, le montant partagé est $100e-w$. D’où les gains

$$\boxed{G(w,e)=(1-\gamma)w+100\gamma e-e^2},$$

$$\boxed{\pi(w,e)=(1-\gamma)(100e-w)}.$$

Leur somme est toujours le surplus $S(e)$. Au taux nul on retrouve le salaire fixe seul. Au taux unitaire, le salarié reçoit tout le produit et assume tout le coût de l’effort.

### Q1.3.5.2
#### Solution

Le gain de l’employé est strictement concave en effort. Sa dérivée $100\gamma-2e$ s’annule en un point admissible, y compris au taux nul.

$$\boxed{e(\gamma)=50\gamma}$$

Son gain maximal vaut $(1-\gamma)w+2\,500\gamma^2$. La participation est assurée pour tout salaire admissible.

### Q1.3.5.3
#### Solution

Après substitution de l’effort, la firme obtient

$$\pi(w,e(\gamma))=(1-\gamma)(5\,000\gamma-w).$$

Pour $\gamma<1$, elle choisit le salaire nul. Pour $\gamma=1$, son profit est nul quel que soit le salaire. Le meilleur profit à chaque taux s’écrit donc

$$\pi(0,e(\gamma))=1\,250-5\,000\left(\gamma-\frac12\right)^2.$$

L’optimum de la firme est unique.

$$\boxed{(\gamma^*,w^*,e^*)=(1/2,0,25)}$$

Sur les 2 500 unités produites, le salarié en reçoit 1 250 avant déduction du coût de l’effort de 625.

$$\boxed{(G,\pi)=(625,1\,250)}$$

### Q1.3.5.4
#### Solution

Le surplus atteint 1 875. **L’équilibre n’est pas un optimum de Pareto parmi tous les couples salaire-effort techniquement possibles.** Ainsi, un effort de 50 rémunéré par un salaire fixe de 3 500 procurerait 1 000 au salarié et 1 500 à la firme. Chacun gagnerait strictement plus.

Ce couple exige cependant de pouvoir faire exécuter l’effort. **Parmi les seuls contrats d’intéressement étudiés, avec salaire non négatif et effort libre**, l’équilibre est efficace sous ces contraintes. Le profit maximal n’est atteint que par le contrat de Q1.3.5.3. Aucun autre ne peut donc améliorer le gain du salarié en préservant celui de la firme.

### Q1.3.5.5
#### Solution

Pour chaque taux, la meilleure réponse du salarié reste $e(\gamma)=50\gamma$. Avec un salaire de 3 000, le profit anticipé est

$$\pi(3\,000,e(\gamma))=(1-\gamma)(5\,000\gamma-3\,000).$$

Sa forme canonique est

$$\pi(3\,000,e(\gamma))=200-5\,000\left(\gamma-\frac45\right)^2.$$

**Le taux passe de 50 % à 80 % et l’effort de 25 à 40.** La production atteint 4 000. Sur les 1 000 restants après paiement du salaire, 800 reviennent au salarié. Son gain net est de 2 200, la firme conserve 200.

L’intéressement porte sur le profit après salaire. Quand le taux augmente, la firme supporte une fraction moindre du salaire imposé. Cet effet relève le taux optimal. Si 3 000 est un minimum, la firme choisit exactement ce minimum au taux optimal.

### Q1.4.1.1
#### Solution

On revient au salaire fixe, sans intéressement. Le salarié altruiste maximise $U=G+0{,}5\pi$. Après substitution des deux gains matériels et mise sous forme canonique, son objectif vaut

$$U(w,e)=\frac12w+625-(e-25)^2.$$

Il choisit donc **un effort de 25** s’il accepte le contrat.

### Q1.4.1.2
#### Solution

Le gain matériel $G(w,25)=w-625$ doit être positif ou nul. Comme le profit $2\,500-w$ diminue avec le salaire, la firme offre le plus petit salaire assurant la participation.

$$\boxed{(w,e)=(625,25)}$$

$$\boxed{(G,\pi)=(0,1\,875)}$$

La firme capte tout le surplus créé. La satisfaction altruiste du salarié vaut $937{,}5$ malgré son gain matériel nul.

### Q1.4.1.3
#### Solution

Notons $\alpha$ le poids attribué au profit de la firme par l’employé. À salaire donné, celui-ci maximise

$$U_\alpha(w,e)=(1-\alpha)w+100\alpha e-e^2.$$

Pour $\alpha\geq0$, sa réponse est $e_\alpha=50\alpha$. La firme couvre exactement le coût de cet effort et le gain matériel de l’employé reste nul.

$$\boxed{w_\alpha=2\,500\alpha^2}$$

$$\boxed{\pi_\alpha=2\,500\big[1-(1-\alpha)^2\big]}$$

Quand le coefficient passe de $1/2$ à 1, **l’effort, le salaire et le profit augmentent**. Au poids unitaire, le premier rang est atteint. Si le coefficient dépasse 1, l’effort souhaité dépasse 50 et le surplus décroît. Si la firme peut renoncer à l’embauche pour obtenir zéro, elle y renonce au-delà d’un poids de 2, où le profit deviendrait négatif.

### Q1.4.2
#### Solution

On conserve la condition de participation matérielle du salarié. Sa réponse après acceptation reste un effort de 25. Pour un effort anticipé $e$, la firme maximise désormais $V=\pi+0{,}5G$, soit

$$V(w,e)=100e-\frac12e^2-\frac12w.$$

Le coefficient du salaire reste négatif. La meilleure offre compatible avec la participation est donc $w=e^2$. Les deux réponses se réalisent simultanément pour

$$\boxed{(w,e)=(625,25)}.$$

Les gains matériels restent $(G,\pi)=(0,1\,875)$. Les objectifs altruistes valent respectivement $1\,875/2$ pour le salarié et $1\,875$ pour la firme. Le poids de moitié donné au gain du salarié ne suffit pas à rendre avantageuse une hausse du salaire.

### Q1.4.3
#### Solution

**Avec deux poids de moitié, l’effort reste insuffisant.** Le couple de premier rang $(w,e)=(2\,500,50)$ laisserait le gain matériel du salarié à zéro et porterait le profit à 2 500. Les deux objectifs altruistes augmenteraient strictement. Or le salarié ne choisit pas spontanément cet effort avec un poids de moitié.

**Un altruisme partagé de poids unitaire permet de réaliser le premier rang.** Les deux objectifs se confondent alors avec $G+\pi$. Le salarié choisit l’effort 50 et la firme est indifférente au partage du surplus. Un salaire de 2 500 respecte la participation et réalise le profit de premier rang. Tout salaire entre 2 500 et 5 000 assure le même effort et deux gains matériels non négatifs.

## Bilan

Le degré d’homogénéité $1/2$ explique le coût quadratique en production. La pente des isoquantes donne une élasticité de substitution de 2. À production imposée, un plafond qui exclut la tangence libre conduit la firme au bord de l’arc admissible.

Dans la relation de travail, le surplus maximal de **2 500** exige un effort de **50**. L’intéressement optimal pour la firme et l’altruisme de poids $1/2$ induisent tous deux un effort de 25. Ils partagent différemment les 1 875 unités de surplus produites.
