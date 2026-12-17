# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/75abd6941f9d5db218f354efee95c795f461f5c0#diff-ad36d9cfd4a797f28423e39875dd7fdcf8db16dbebc357dfe0e77c6803d06298) |

## Présentation du sujet

L’épreuve du 19 avril 2022 dure **quatre heures sans calculatrice**. Elle comprend deux parties indépendantes. La numérotation imprimée reprend à 1.1 en seconde partie.

- **Théorie du producteur, 15 questions.** Quand un prix varie, l’entreprise peut-elle adapter sa production ou doit-elle la maintenir ? Les dernières questions ajoutent deux plafonds aux demandes de facteurs.
- **Économie des contrats, 19 questions.** La firme propose le contrat et le salarié choisit l’effort. La difficulté consiste à distinguer le gain qui motive cet effort de celui qui détermine l’acceptation du contrat.

On peut réserver 10 minutes à la lecture, 1 h 50 à la première partie, 1 h 45 à la seconde et 15 minutes à la vérification. En cas de difficulté avec les graphiques, garder du temps pour l’optimisation des contrats. Elle repart de données nouvelles.

## 1ère Partie

L’entreprise produit $y(\ell,k)=\sqrt{\ell}+\sqrt{k}$ avec du travail et du capital en quantités non négatives. Les prix $p$, $w$ et $r$ sont supposés strictement positifs, de même que la cible de production, sauf mention contraire.

**Rappel de cours.** Pour maximiser le profit, la firme peut calculer le coût minimal de chaque production, puis choisir laquelle vendre. Les demandes de facteurs sont dites *conditionnelles* quand la quantité à produire est imposée.

### Q1.1
> [!INDICATION]
> Que doit-on multiplier par un même nombre pour mesurer un effet d’échelle ?

> [!INDICATION]
> Comparer la production obtenue à celle que donnerait une simple multiplication de la production initiale par ce nombre.

#### Solution

**Rappel de cours.** Les rendements d’échelle mesurent la réponse de la production à une variation simultanée et proportionnelle de tous les facteurs. Pour une fonction homogène, on compare son degré d’homogénéité à 1.

Pour tout multiplicateur $t>1$, la technologie vérifie

$$y(t\ell,tk)=\sqrt{t}\,(\sqrt{\ell}+\sqrt{k}).$$

Comme $\sqrt{t}<t$, la production augmente moins que proportionnellement dès que la production initiale est positive. La fonction est homogène de degré $1/2$. Les **rendements d’échelle sont décroissants**.

Ainsi, quadrupler les deux facteurs double la production.

> [!PIEGE]
> La décroissance de la productivité marginale du travail se mesure à capital fixé. Elle ne suffit pas à conclure sur les rendements d’échelle.

### Q1.2
> [!INDICATION]
> Écrire la recette au prix $p$ et retrancher les deux dépenses. Repérer les termes qui dépendent du travail et ceux qui dépendent du capital.

> [!INDICATION]
> Pour chaque facteur, comparer son prix à la valeur de sa productivité marginale. Examiner aussi le bord où le facteur est nul.

#### Solution

La firme choisit directement ses deux quantités. Son profit avant optimisation est

$$\Pi(\ell,k)=p\sqrt{\ell}-w\ell+p\sqrt{k}-rk.$$

La recette marginale du travail $p/(2\sqrt{\ell})$ décroît de l’infini vers zéro. Acheter davantage de travail est rentable jusqu’à ce que cette recette marginale atteigne le salaire. Le choix du capital est indépendant et suit le même raisonnement. On obtient ainsi un unique maximum global.

Les deux conditions d’optimalité s’écrivent séparément.

$$\frac{p}{2\sqrt{\ell}}=w$$

$$\frac{p}{2\sqrt{k}}=r$$

On isole les racines, puis on élève au carré.

$$\boxed{\ell(p,w,r)=\frac{p^2}{4w^2}}$$

$$\boxed{k(p,w,r)=\frac{p^2}{4r^2}}$$

Si le prix du bien est nul, la recette est nulle pour tout panier. Seule l’origine évite toute dépense et les deux formules restent valables.

> [!METHODE]
> Si le salaire double seul, la productivité marginale du travail doit doubler. Comme elle est inversement proportionnelle à la racine du travail, la quantité de travail est divisée par quatre.

### Q1.3
> [!INDICATION]
> Fixer une quantité produite et chercher si un retrait de capital peut être compensé par un apport de travail.

> [!INDICATION]
> Exprimer le capital sur l’isoquante. Sur quel intervalle cette expression représente-t-elle bien la technologie ?

#### Solution

**Rappel de cours.** Une isoquante réunit les paniers qui produisent exactement la même quantité. Pour des substituts parfaits, elle serait une droite de pente constante. Pour des compléments parfaits, il faudrait respecter une proportion fixe pour éviter tout gaspillage.

La condition $\sqrt{k}=\bar y-\sqrt{\ell}$ exige un membre de droite non négatif. C’est pourquoi la branche utile s’arrête à $\ell=\bar y^2$. Sur cette branche, on a

$$k=(\bar y-\sqrt{\ell})^2.$$

La dérivée aux points intérieurs vaut

$$\frac{\mathrm dk}{\mathrm d\ell}=-\frac{\bar y-\sqrt{\ell}}{\sqrt{\ell}}.$$

La pente est négative. Quand le travail est déjà abondant, une unité supplémentaire économise peu de capital. Les facteurs sont **imparfaitement substituables**. Même si chacun peut remplacer entièrement l’autre, le taux d’échange varie.

> [!PIEGE]
> En Q1.2, une hausse du prix du capital laisse la demande de travail inchangée. La firme peut alors modifier sa production. La substitution technique s’apprécie à production constante, ce que permettra de vérifier la Q1.11.

### Q1.4
> [!INDICATION]
> Choisir le taux marginal de substitution technique en valeur absolue. Dans quelles unités s’exprime-t-il ?

> [!INDICATION]
> Exprimer le rapport capital-travail comme une puissance de ce taux et prendre les logarithmes.

#### Solution

Le taux marginal de substitution technique (TMST) donne la quantité de capital que l’on peut économiser à la marge en employant une unité de travail de plus. C’est l’opposé de la pente de l’isoquante. La Q1.3 donne

$$T=\sqrt{\frac{k}{\ell}}.$$

On le retrouve en divisant la productivité marginale du travail $1/(2\sqrt{\ell})$ par celle du capital $1/(2\sqrt{k})$. L’élasticité de substitution de Hicks rapporte la variation relative de la proportion des facteurs à celle du TMST, le long d’une isoquante.

$$\sigma=\frac{\mathrm d\ln(k/\ell)}{\mathrm d\ln T}.$$

Pour des quantités strictement positives, la relation entre les logarithmes est linéaire.

$$\ln(k/\ell)=2\ln T.$$

On obtient donc

$$\boxed{\sigma=2}.$$

Au voisinage d’une tangence, une hausse de 1 % du salaire relatif au prix du capital accroît ainsi d’environ 2 % le rapport capital-travail à production inchangée.

> [!METHODE]
> Si l’on raisonne en travail économisé par unité de capital, inverser à la fois le taux et la proportion de facteurs. Les deux logarithmes changent de signe et le résultat est inchangé.

### Q1.5
> [!INDICATION]
> Réinjecter les deux quantités de Q1.2 dans la technologie. Quel est le signe des prix ?

#### Solution

Les racines des demandes de Q1.2 sont $p/(2w)$ pour le travail et $p/(2r)$ pour le capital. Leur somme donne

$$\boxed{y(p,w,r)=\frac p2\left(\frac1w+\frac1r\right)}.$$

Un renchérissement du capital réduit ainsi l’offre même si la demande de travail reste inchangée.

### Q1.6
> [!INDICATION]
> Multiplier chaque condition marginale de Q1.2 par la quantité du facteur considéré. Que représente économiquement le produit obtenu ?

#### Solution

Le travail coûte $p\sqrt{\ell}/2$ et le capital $p\sqrt{k}/2$ à l’optimum. En ajoutant ces deux égalités, on obtient

$$w\ell+rk=\frac p2(\sqrt{\ell}+\sqrt{k}).$$

Le coût absorbe la moitié de la recette. L’autre moitié constitue le profit. Avec l’offre de Q1.5, il vient

$$\boxed{\pi(p,w,r)=\frac{p^2}{4}\left(\frac1w+\frac1r\right)}.$$

Si les trois prix doublent simultanément, les rapports de prix restent les mêmes. Les quantités ne changent pas et cette expression du profit double bien.

### Q1.7
> [!INDICATION]
> Distinguer dans le profit les prix qui multiplient une vente et ceux qui multiplient un achat.

> [!INDICATION]
> Dériver la valeur maximale obtenue en Q1.6 par rapport à chaque prix. Pourquoi la variation des quantités optimales n’ajoute-t-elle aucun terme au résultat ?

#### Solution

**Rappel de cours.** Le théorème de l’enveloppe permet de calculer la variation de la valeur optimisée à partir de l’effet direct du paramètre. Pour le vérifier ici, notons $\ell^*$ et $k^*$ les choix optimaux. En dérivant le profit par rapport au salaire, on trouve

$$\frac{\partial\pi}{\partial w}=-\ell^*+\frac{\partial\Pi}{\partial\ell}\frac{\partial\ell^*}{\partial w}+\frac{\partial\Pi}{\partial k}\frac{\partial k^*}{\partial w}.$$

Les deux dérivées de $\Pi$ par rapport aux quantités s’annulent à l’optimum. Il reste l’effet direct du salaire, soit l’opposé de l’emploi. De même, un facteur acheté entre avec un signe négatif, le bien vendu avec un signe positif.

Cette application de l’enveloppe est le **lemme de Hotelling**. La dérivation de la formule de Q1.6 redonne, dans l’ordre, les demandes de travail et de capital puis l’offre du bien.

$$\boxed{-\frac{\partial\pi}{\partial w}=\frac{p^2}{4w^2}}$$

$$\boxed{-\frac{\partial\pi}{\partial r}=\frac{p^2}{4r^2}}$$

$$\boxed{\frac{\partial\pi}{\partial p}=\frac p2\left(\frac1w+\frac1r\right)}$$

### Q1.8
> [!INDICATION]
> Partir de la contrainte « produire au moins la cible ». Quel ajustement permettrait de réduire la dépense si la firme produisait un excédent ?

> [!INDICATION]
> Prendre pour variables les racines des quantités de facteurs. Éliminer l’une d’elles grâce à la contrainte de production.

#### Solution

**Rappel de cours.** À production imposée, la recette est donnée. Une économie de coût augmente d’autant le profit, que la production soit rentable ou déficitaire.

On minimise $w\ell+rk$ sous la contrainte $\sqrt{\ell}+\sqrt{k}\geq\bar y$. Les prix étant positifs, une production excédentaire permettrait une réduction de coût. La contrainte est donc saturée.

Posons $x=\sqrt{\ell}$ et $z=\sqrt{k}$. Avec $z=\bar y-x$, le coût à minimiser sur $[0,\bar y]$ est

$$F(x)=wx^2+r(\bar y-x)^2.$$

Cette fonction strictement convexe admet pour dérivée

$$F'(x)=2(w+r)x-2r\bar y.$$

Son unique minimum est intérieur, en $x_0=r\bar y/(w+r)$. Il reste $z_0=w\bar y/(w+r)$. En revenant aux quantités physiques, on obtient les demandes conditionnelles

$$\boxed{\ell(w,r,\bar y)=\left(\frac{r\bar y}{w+r}\right)^2},$$

$$\boxed{k(w,r,\bar y)=\left(\frac{w\bar y}{w+r}\right)^2}.$$

Aux bornes, la dérivée passe de $-2r\bar y$ à $2w\bar y$. Ce changement de signe confirme que l’optimum est intérieur.

> [!PIEGE]
> Revenir aux quantités en élevant les racines au carré. Le prix du capital figure au numérateur de la demande de travail. Quand le capital renchérit, le travail s’y substitue.

### Q1.9
> [!INDICATION]
> Valoriser chaque quantité à son propre prix. Quel facteur commun apparaît au numérateur après addition ?

#### Solution

La dépense de travail et la dépense de capital se calculent à partir de Q1.8.

$$w\ell=\frac{wr^2\bar y^2}{(w+r)^2}$$

$$rk=\frac{rw^2\bar y^2}{(w+r)^2}$$

La somme des numérateurs se factorise par $wr\bar y^2$, puis on simplifie par $w+r$. D’où

$$\boxed{C(w,r,\bar y)=\frac{wr}{w+r}\,\bar y^2}.$$

Si le capital coûte deux fois plus cher que le travail, la firme emploie quatre fois plus de travail que de capital. Elle dépense alors deux fois plus en travail qu’en capital.

> [!METHODE]
> Pour vérifier le lien avec la Q1.5, maximiser $py-C(w,r,y)$ en choisissant la production. L’égalité du prix et du coût marginal donne $p=2wry/(w+r)$. En isolant la quantité, on retrouve bien l’offre calculée à partir des facteurs.

### Q1.10
> [!INDICATION]
> Placer le travail horizontalement et le capital verticalement. Retrouver les deux points où l’isoquante rencontre les axes.

> [!INDICATION]
> Tracer plusieurs droites de même pente correspondant à des dépenses différentes. À partir de l’origine, laquelle atteint la première la zone qui produit au moins la cible ?

#### Solution

**Rappel de cours.** La pente d’une isoquante mesure un arbitrage technique. Celle d’une droite d’isocoût mesure l’arbitrage offert par les prix. Si ces pentes diffèrent en un point intérieur, on peut se déplacer un peu sur l’isoquante dans le sens qui réduit la dépense.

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

Pour refaire le tracé, placer les extrémités $(0,36)$ et $(36,0)$ de l’isoquante. Entre elles, placer $(4,16)$, $(9,9)$ et $(16,4)$.

L’isocoût relie $(0,12)$ à $(24,0)$. En A, sa pente et celle de la courbe valent $-1/2$. Tout décalage parallèle vers l’origine rend la production visée inaccessible.

### Q1.11
> [!INDICATION]
> Avant de chercher la nouvelle dépense minimale, conserver provisoirement le même budget. Quelle intersection de l’isocoût avec les axes est alors fixe ?

> [!INDICATION]
> Comparer les pentes aux deux tangences. Vérifier le déplacement avec les demandes conditionnelles et le nouveau coût minimal.

#### Solution

À dépense inchangée, la baisse de $r$ fait pivoter l’isocoût autour de son intersection avec l’axe du travail. Sa pente devient plus négative. La nouvelle tangence se trouve **plus haut et plus à gauche sur la même isoquante**.

En effet, la part $r/(w+r)$ diminue et la part $w/(w+r)$ augmente dans les racines des demandes de Q1.8. Le producteur utilise **moins de travail et plus de capital**. Le coût minimal diminue puisque l’ancien panier, qui contient du capital, coûte déjà moins cher.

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

À budget inchangé, la droite passerait par $(24,0)$ et $(0,48)$. La ramener parallèlement vers l’origine jusqu’au contact en B. Elle coupe alors les axes en $(12,0)$ et $(0,24)$.

Au nouveau prix, l’ancien panier A coûterait 18. À panier inchangé, on économise déjà 6. Le remplacement d’une partie du travail par du capital économise 6 de plus.

> [!METHODE]
> Si la production était libre, la baisse du prix du capital augmenterait l’offre. Dans ce modèle, la hausse de production compense exactement l’économie de travail à production constante. On retrouve l’indépendance observée en Q1.2.

### Q1.12
> [!INDICATION]
> Reprendre l’idée d’enveloppe de Q1.7. Dans la dépense à minimiser, avec quel signe les prix des deux facteurs apparaissent-ils ?

#### Solution

**Rappel de cours.** Le lemme de Shephard s’applique ici car la solution de coût minimal est unique et le coût est différentiable pour des prix positifs. La dérivée par rapport au prix d’un facteur est la quantité de ce facteur utilisée pour atteindre la cible.

On peut le voir sur $F$ en Q1.8. La variation de $x_0$ induite par une hausse du salaire serait multipliée par $F'(x_0)$, qui est nul. La dérivée directe par rapport au salaire est $x_0^2$, celle par rapport au prix du capital est $(\bar y-x_0)^2$.

Par calcul direct sur la fraction de Q1.9, la dérivée en $w$ est

$$\frac{\partial C}{\partial w}=\frac{r(w+r)-wr}{(w+r)^2}\,\bar y^2.$$

On simplifie le numérateur, puis on échange les rôles des deux prix pour le capital. On retrouve les deux demandes conditionnelles.

$$\boxed{\frac{\partial C}{\partial w}=\frac{r^2\bar y^2}{(w+r)^2}}$$

$$\boxed{\frac{\partial C}{\partial r}=\frac{w^2\bar y^2}{(w+r)^2}}$$

> [!PIEGE]
> Dans le profit, une hausse de salaire réduit la valeur maximale. Dans le coût, elle augmente la dépense minimale. Les deux dérivées ont donc des signes opposés.

### Q1.13
> [!INDICATION]
> Chercher de combien il faut multiplier chaque facteur pour doubler la quantité produite, puis généraliser.

> [!INDICATION]
> Justifier pourquoi le panier obtenu par changement d’échelle reste optimal. Que donnerait la transformation inverse sur un panier prétendument moins cher ?

#### Solution

Pour multiplier la production par $\lambda>0$, l’homogénéité de degré $1/2$ permet de multiplier les deux facteurs par $\lambda^2$. Si un autre panier produisait cette nouvelle quantité à moindre coût, diviser ses deux composantes par $\lambda^2$ contredirait l’optimalité du panier initial. Ainsi,

$$\boxed{C(w,r,\lambda\bar y)=\lambda^2 C(w,r,\bar y)}.$$

Les rendements décroissants se traduisent ici par un **coût strictement convexe en production**. Pour une production positive, le coût moyen et le coût marginal valent respectivement

$$CM(\bar y)=\frac{wr}{w+r}\,\bar y,$$

$$Cm(\bar y)=2\frac{wr}{w+r}\,\bar y.$$

L’élasticité du coût par rapport à la production est le rapport du coût marginal au coût moyen. Elle vaut 2, inverse du degré d’homogénéité de la technologie. Le doublement de la production quadruple bien le coût minimal.

> [!METHODE]
> Vérifier quelle variable change. Si les deux prix doublent à production constante, la dépense double simplement. C’est la dépendance du coût à la quantité produite, à prix constants, qui renseigne ici sur les rendements d’échelle.

### Q1.14.1
> [!INDICATION]
> Reporter les deux plafonds dans le plan des quantités. Quelle partie de la courbe peut encore être utilisée ?

> [!INDICATION]
> Faire varier la pente de l’isocoût pour placer la tangence libre successivement sur l’arc autorisé et de part et d’autre de cet arc.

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

**Lecture des pentes.** En B, la pente de l’isocoût vaut $-4$ et celle de l’isoquante $-2$. Pour réduire encore la dépense il faudrait se déplacer vers la gauche, donc dépasser le stock de capital. En A, les pentes respectives de $-1/4$ et $-1/2$ incitent à aller vers la droite, au-delà du stock de travail. En T, les deux pentes valent $-1$.

> [!PIEGE]
> Rien n’impose que les deux frontières coupent toujours l’isoquante à l’intérieur du quadrant. Si un seul facteur suffit à produire la cible dans la limite de son stock, l’arc peut atteindre un axe.

### Q1.14.2
> [!INDICATION]
> Réutiliser la variable de Q1.8 qui représente la racine du travail. Quelle borne sur cette variable résulte du plafond de capital ?

> [!INDICATION]
> Repérer le minimum libre du coût sur la droite réelle. Étudier la variation du coût sur l’intervalle autorisé lorsque ce point tombe en dehors de l’intervalle.

#### Solution

Le plafond de travail borne $x$ par le haut. Le plafond de capital impose $z\leq b$ avec $b=\sqrt{\bar k}$. Comme $z=\bar y-x$, cette seconde condition borne $x$ par le bas.

Avec $a=\sqrt{\bar\ell}$, le programme revient à minimiser $F$ entre les bornes

$$L=\max(0,\bar y-b),$$

$$H=\min(a,\bar y).$$

La condition stricte de l’énoncé assure que cet intervalle est non vide. Les racines du panier libre sont

$$x_0=\frac{r\bar y}{w+r},$$

$$z_0=\frac{w\bar y}{w+r}.$$

En complétant le carré, on obtient

$$F(x)=F(x_0)+(w+r)(x-x_0)^2.$$

Le choix optimal est donc le point de l’intervalle le plus proche de $x_0$. Une écriture unique, y compris aux bornes, est

$$x^*=\min\big(H,\max(L,x_0)\big).$$

Le travail demandé vaut $(x^*)^2$ et le capital demandé $(\bar y-x^*)^2$. On peut aussi lire directement les trois cas en comparant les racines libres aux racines des plafonds.

**Tangence accessible.** Si $x_0\leq a$ et $z_0\leq b$, les plafonds autorisent le choix libre.

$$\boxed{(\ell^c,k^c)=(x_0^2,z_0^2)}$$

**Travail limité.** Si $x_0>a$, le minimum est à la borne supérieure $a$. Le complément en racine de capital est strictement inférieur à $b$.

$$\boxed{(\ell^c,k^c)=\big(\bar\ell,(\bar y-a)^2\big)}$$

**Capital limité.** Si $z_0>b$, le minimum est à la borne inférieure $\bar y-b$. La racine du travail reste strictement inférieure à $a$.

$$\boxed{(\ell^c,k^c)=\big((\bar y-b)^2,\bar k\big)}$$

Les deux dépassements stricts sont incompatibles puisque $x_0+z_0=\bar y$ et $\bar y<a+b$. À égalité avec un plafond, la tangence libre se trouve sur le bord et le panier reste inchangé. Pour une cible nulle, le minimum est l’origine.

**Vérification dans l’exemple graphique.** Ici les racines des deux stocks valent 4. Le plafond de capital modifie le choix si $6/(1+r)>4$, soit $r<1/2$. Le plafond de travail le modifie si $6r/(1+r)>4$, soit $r>2$. Entre les deux seuils inclus, la tangence reste accessible. Les points B et A sont ainsi les tangences limites des deux graphiques précédents.

> [!METHODE]
> Quand un plafond oblige à réduire un facteur, recalculer l’autre avec l’égalité de production. Écrêter séparément les deux demandes libres ferait manquer la cible.

## 2ème Partie

La firme propose le salaire $w$, puis l’employé qui accepte choisit son effort $e$. Les deux variables sont positives ou nulles. Avant tout intéressement, le salarié gagne $G(w,e)=w-e^2$ et la firme reçoit $\pi(w,e)=100e-w$. Comme en Q1.2.1, on admet que le salarié accepte à gain nul.

**Rappel de cours.** La participation exige que le salarié gagne au moins autant qu’en refusant l’offre, ici zéro. L’incitation exige qu’il ait intérêt à fournir l’effort prévu. La récurrence à rebours consiste à calculer sa réaction pour chaque contrat, puis à choisir l’offre qui convient le mieux à la firme.

### Q1.1.1
> [!INDICATION]
> Se placer au moment où le salarié décide. Quelle composante de son gain peut-il encore modifier ?

#### Solution

Une fois le salaire accepté, l’écart de gain entre un effort positif et l’effort nul est

$$G(w,e)-G(w,0)=-e^2.$$

Cet écart est strictement négatif pour tout effort positif. L’unique meilleure réponse à n’importe quel salaire fixe est donc

$$\boxed{e^*(w)=0}.$$

Le salarié obtient alors le salaire intégral, qui est au moins égal à son gain en cas de refus.

### Q1.1.2
> [!INDICATION]
> Insérer dans le profit la réponse à chaque salaire possible avant de comparer les offres de la firme.

#### Solution

La production anticipée est nulle pour tous les salaires. La firme obtient donc

$$\pi(w,e^*(w))=-w.$$

Le maximum sur les salaires positifs ou nuls est atteint à la borne inférieure.

$$\boxed{w^*=0}$$

Si le salarié indifférent refusait l’offre nulle, il n’y aurait pas d’embauche. Les deux gains et la production resteraient nuls.

### Q1.1.3
> [!INDICATION]
> Additionner les gains des deux parties. Que devient le salaire dans cette somme ?

> [!INDICATION]
> Peut-on proposer un couple salaire-effort qui améliore les deux gains ? Le salarié suivrait-il la recommandation d’effort après avoir accepté le salaire ?

#### Solution

Les deux gains sont nuls. Pourtant, le surplus total associé à l’effort est

$$S(e)=100e-e^2.$$

Il est positif pour tout effort strictement compris entre 0 et 100. Par exemple, avec un effort de 50 et un salaire de 3 000, le salarié gagnerait 500 et la firme 2 000.

L’équilibre est **inefficace**. La firme ne peut imposer cet effort pourtant mutuellement avantageux.

**Rappel de cours.** L’aléa moral vient ici de l’action laissée au choix du salarié après signature. La firme reçoit seule le produit de l’effort, dont le salarié supporte tout le coût.

> [!PIEGE]
> La somme des gains sert à mesurer le surplus disponible. Elle ne décrit le choix individuel d’aucun des deux participants dans ce premier contrat.

### Q1.2.1
> [!INDICATION]
> Cette fois, quelles variables apparaissent sous le signe de maximisation ? Pour chaque effort envisagé, déterminer le salaire minimal acceptable.

> [!INDICATION]
> Après élimination du salaire, mettre le polynôme en effort sous forme canonique.

#### Solution

Dans ce problème de référence, la firme choisit le couple, sous la seule condition de participation $w\geq e^2$. À effort fixé, réduire le salaire d’une unité lui rapporte une unité de profit. Tant que la participation est stricte, elle peut donc améliorer son sort.

À la limite, $w=e^2$. En reportant ce salaire dans le profit, il reste à maximiser

$$\pi(e^2,e)=100e-e^2.$$

Le gain marginal de la production vaut 100 et le coût marginal de l’effort vaut $2e$. Ils coïncident à l’effort 50. Le coefficient négatif du carré garantit le maximum global.

$$\boxed{(\hat w,\hat e)=(2\,500,50)}$$

Ce salarié produit 5 000 et son effort lui coûte 2 500. Le salaire compense exactement ce coût.

$$\boxed{(G,\pi)=(0,2\,500)}$$

> [!METHODE]
> Conserver l’identité $S(e)=2\,500-(e-50)^2$ pour toute la suite. À effort donné, le carré de l’écart à 50 mesure la perte de surplus par rapport au premier rang.

### Q1.2.2
> [!INDICATION]
> Conserver le salaire qui vient d’être calculé. Comparer le gain de l’employé s’il respecte l’effort prévu et s’il s’en écarte unilatéralement.

#### Solution

Le premier rang suppose que la firme puisse imposer l’effort. Au salaire convenu de 2 500, comparons l’effort prévu à une déviation possible.

- S’il fournit un effort de 50, son gain est nul et la firme gagne 2 500.
- S’il choisit zéro, il gagne 2 500 et la firme perd 2 500.

Le salarié gagne à s’écarter de l’effort prévu. La participation est assurée, mais la contrainte d’incitation est violée. **Le salaire fixe seul ne permet pas de réaliser cet optimum.**

### Q1.3.1
> [!INDICATION]
> Développer la part de profit versée au salarié. Quel montant supplémentaire reçoit-il pour une unité d’effort de plus ?

#### Solution

Le salarié reçoit son salaire et 40 % de ce qui reste de la production après paiement de ce salaire.

$$G(w,e)=w+0{,}4(100e-w)-e^2.$$

On regroupe la partie fixe, puis les termes en effort.

$$G(w,e)=0{,}6w+40e-e^2.$$

Le rendement marginal privé de l’effort vaut 40. Le coût marginal vaut toujours $2e$. La dérivée du gain est strictement décroissante et s’annule pour

$$\boxed{e^{**}=20}.$$

La partie fixe n’intervient pas dans cet arbitrage marginal.

### Q1.3.2
> [!INDICATION]
> À l’effort retenu, déterminer le salaire minimal compatible avec la participation et avec le domaine imposé pour le salaire. Étudier ensuite le sens de variation du profit.

#### Solution

À cet effort, le salarié gagne $0{,}6w+400$, montant strictement positif pour tout salaire admissible. Le profit de la firme est

$$\pi(w,20)=1\,200-0{,}6w.$$

Il décroît avec le salaire, d’où

$$\boxed{w^{**}=0}.$$

Seule l’interdiction d’un salaire négatif empêche de diminuer encore le salaire. Le salarié conserve une rente de 400 au-delà de ce qui suffit à le faire participer.

> [!PIEGE]
> En Q1.2.1 la participation était saturée. Ici, c’est la borne inférieure du salaire qui est atteinte. Vérifier à chaque contrat ce qui empêche de diminuer le salaire.

### Q1.3.3
> [!INDICATION]
> Séparer la rémunération perçue du gain après coût de l’effort. Comparer le total des gains aux deux situations déjà étudiées.

#### Solution

La production vaut 2 000. Le salarié perçoit 800 d’intéressement et supporte un coût de 400. Les gains nets sont

$$\boxed{(G,\pi)=(400,1\,200)}.$$

**Les deux parties gagnent à l’intéressement** par rapport au salaire fixe seul. Le surplus atteint 1 600. Il reste inférieur à 2 500 car le salarié ne reçoit que 40 des 100 unités produites par une unité d’effort supplémentaire.

L’écart de surplus vaut 900, soit le carré de l’écart entre 50 et 20. Une hausse du salaire fixe à taux inchangé laisserait cet écart intact, car elle ne modifierait pas le rendement marginal privé de l’effort.

### Q1.3.4
> [!INDICATION]
> Remplacer le taux dans les deux gains. Comparer d’abord les efforts, puis les sommes à partager et enfin les parts qui reviennent à chacun.

#### Solution

À 20 %, le gain du salarié devient

$$G(w,e)=0{,}8w+100-(e-10)^2.$$

Le salarié choisit donc un effort de 10. La firme maximise $800-0{,}8w$ et conserve un salaire fixe nul. La participation est stricte. On obtient

$$\boxed{(G,\pi)=(100,800)}.$$

La firme conserve 80 % au lieu de 60 %, mais la production est réduite de moitié. **Les deux gains diminuent par rapport au taux de 40 %**. La variation de l’effort modifie la somme à partager.

À 20 %, le salarié touche 200 sur 1 000 produits. À 40 %, il touche 800 sur 2 000. Quand le taux double, la production double aussi. L’intéressement versé et le coût de l’effort sont alors tous deux multipliés par quatre.

> [!METHODE]
> Deux observations ne suffisent pas à établir que le profit augmente toujours avec le taux. Examiner aussi ce que conserverait la firme si tout le profit était reversé.

### Q1.3.5.1
> [!INDICATION]
> Repérer la quantité sur laquelle porte le pourcentage dans la formule à 40 %. Remplacer ce pourcentage et vérifier que chaque unité reversée par la firme est reçue par le salarié.

#### Solution

Pour un taux $\gamma$ compris entre 0 et 1, la prime s’applique au profit après salaire. Le salarié reçoit $w+\gamma(100e-w)$ avant déduction du coût de son effort.

$$\boxed{G(w,e)=(1-\gamma)w+100\gamma e-e^2}$$

$$\boxed{\pi(w,e)=(1-\gamma)(100e-w)}$$

Les deux gains s’additionnent en $100e-e^2$. À taux nul, on retrouve le salaire fixe. À taux unitaire, le salarié récupère tout le produit et la firme ne reçoit rien, quel que soit le salaire.

### Q1.3.5.2
> [!INDICATION]
> Traiter provisoirement le taux et le salaire comme des données. Quelle est la dérivée du gain du salarié par rapport à l’effort ?

#### Solution

Le gain de l’employé est strictement concave en effort. Sa dérivée $100\gamma-2e$ s’annule en un point admissible, y compris au taux nul.

$$\boxed{e(\gamma)=50\gamma}$$

Son gain maximal vaut $(1-\gamma)w+2\,500\gamma^2$. La participation est assurée pour tout salaire admissible.

Cette formule redonne 10 pour 20 % et 20 pour 40 %. Au taux unitaire, le salarié reçoit tout le profit et choisit l’effort efficace de 50.

### Q1.3.5.3
> [!INDICATION]
> Substituer la réponse de l’employé avant de maximiser le profit. Pour chaque taux, la firme a-t-elle intérêt à relever le salaire ?

> [!INDICATION]
> Étudier le polynôme en taux qui reste après ce premier choix. Ne pas oublier les deux extrémités de l’intervalle.

#### Solution

Après substitution de l’effort, la firme obtient

$$\pi(w,e(\gamma))=(1-\gamma)(5\,000\gamma-w).$$

Pour $\gamma<1$, elle choisit le salaire nul. Pour $\gamma=1$, son profit est nul quel que soit le salaire. Le meilleur profit à chaque taux s’écrit donc

$$\pi(0,e(\gamma))=1\,250-5\,000\left(\gamma-\frac12\right)^2.$$

L’optimum de la firme est unique.

$$\boxed{(\gamma^*,w^*,e^*)=(1/2,0,25)}$$

Sur les 2 500 unités produites, le salarié en reçoit 1 250 avant déduction du coût de l’effort de 625.

$$\boxed{(G,\pi)=(625,1\,250)}$$

**Interprétation économique.** Relever le taux accroît la production, ce qui rapporte à la marge $5\,000(1-\gamma)$ à la firme. Mais celle-ci cède aussi davantage sur la production existante, ce qui lui coûte à la marge $5\,000\gamma$. Les deux effets se compensent à mi-partage.

> [!PIEGE]
> Partager le profit par moitié ne donne pas les mêmes gains nets aux deux parties. Seul le salarié supporte le coût de l’effort.

### Q1.3.5.4
> [!INDICATION]
> Un autre accord pourrait-il améliorer le sort de l’un sans dégrader celui de l’autre ? Chercher d’abord un effort qui dégage davantage de surplus.

> [!INDICATION]
> Quel intervalle de salaires préserverait chacun des deux gains actuels à cet effort ? Distinguer ensuite ce qui peut être obtenu avec les contrats proposés.

#### Solution

**Rappel de cours.** Une allocation est optimale au sens de Pareto dans un ensemble donné s’il n’en existe aucune autre dans cet ensemble qui améliore strictement le sort d’au moins un agent en préservant celui de tous les autres.

Le meilleur contrat pour la firme crée un surplus de 1 875. L’effort de 50 permettrait d’en dégager 2 500. Avec cet effort et un transfert salarial $w$, le gain du salarié est $w-2\,500$ et celui de la firme $5\,000-w$.

- Préserver le gain de 625 du salarié exige au moins 3 125 de salaire.
- Préserver le profit de 1 250 impose de verser au plus 3 750.

Un salaire de 3 500 se situe entre ces bornes. On obtiendrait $(G,\pi)=(1\,000,1\,500)$, ce qui améliorerait strictement les deux gains. **L’équilibre n’est donc pas un optimum de Pareto parmi tous les couples salaire-effort.**

Avec le contrat proposé, induire un effort de 50 exige de laisser tout le profit au salarié. Plus généralement, seul le contrat de Q1.3.5.3 permet à la firme d’atteindre 1 250. Aucun autre ne peut donc accroître le gain du salarié en préservant celui de la firme. **Il y a efficacité de Pareto dans cette classe restreinte de contrats.**

### Q1.3.5.5
> [!INDICATION]
> Distinguer l’effet du salaire à taux inchangé de son effet sur le choix du taux par la firme.

> [!INDICATION]
> Remplacer le salaire dans la base du partage, puis développer le profit en fonction du taux. Comparer son maximum aux valeurs aux bornes.

#### Solution

À taux donné, le salaire imposé ajoute au gain de l’employé un montant indépendant de l’effort. Sa réponse reste $e(\gamma)=50\gamma$. Le profit de la firme devient

$$\pi(3\,000,e(\gamma))=(1-\gamma)(5\,000\gamma-3\,000).$$

Par développement,

$$\pi(3\,000,e(\gamma))=-5\,000\gamma^2+8\,000\gamma-3\,000.$$

La dérivée $8\,000-10\,000\gamma$ s’annule en $4/5$. Le profit croît de −3 000 à 200 puis décroît jusqu’à zéro au taux unitaire. La participation reste assurée. **Le taux optimal monte de 50 % à 80 % et l’effort de 25 à 40.**

La production est de 4 000. Après le salaire, la base du partage est de 1 000. La prime vaut 800, le coût d’effort 1 600. Les gains nets sont donc

$$\boxed{(G,\pi)=(2\,200,200)}.$$

Comme le salaire est déduit avant partage, une hausse du taux réduit la fraction du salaire supportée par la firme. Cet effet relève le taux optimal. Si 3 000 était un plancher, la firme s’y tiendrait aussi.

> [!METHODE]
> Contrôler les deux gains avec le surplus. À l’effort 40, l’écart au premier rang coûte 100. La somme des gains doit donc valoir 2 400.

### Q1.4.1.1
> [!INDICATION]
> Revenir aux deux gains de la Q1.1. Le salarié tient désormais compte de la conséquence de son effort sur le profit. Quel poids lui donne-t-il ?

#### Solution

**Rappel de cours.** Une préférence altruiste fait intervenir le gain de l’autre partie dans la satisfaction de celui qui décide. Les sommes versées continuent d’être déterminées par le contrat. On revient ici au salaire fixe, sans prime.

Le salarié accorde un poids de moitié au profit. Son objectif est

$$U(w,e)=w-e^2+\frac12(100e-w).$$

En regroupant les termes,

$$U(w,e)=\frac12w+50e-e^2.$$

La dérivée en effort vaut $50-2e$. Le maximum est unique et atteint pour **un effort de 25**. Cette réponse décrit ce que fera le salarié une fois qu’il aura accepté le contrat.

### Q1.4.1.2
> [!INDICATION]
> Quelle grandeur la parenthèse de l’énoncé oblige-t-elle à rendre non négative ? Écrire cette condition pour l’effort prévu avant de choisir le salaire.

#### Solution

Le gain matériel $G(w,25)=w-625$ doit être positif ou nul. Comme le profit $2\,500-w$ diminue avec le salaire, la firme offre le plus petit salaire assurant la participation.

$$\boxed{(w,e)=(625,25)}$$

$$\boxed{(G,\pi)=(0,1\,875)}$$

La firme capte tout le surplus créé. La satisfaction altruiste du salarié vaut $937{,}5$ malgré son gain matériel nul.

À effort identique, le salarié recevait 1 250 avant déduction du coût de l’effort avec un intéressement de 50 %. Ici, il suffit de lui verser 625. La firme conserve la différence.

> [!PIEGE]
> Si l’on proposait un salaire nul pour un effort de 25, la satisfaction altruiste serait positive mais le gain matériel vaudrait −625. L’énoncé maintient explicitement la condition de participation sur ce dernier gain.

### Q1.4.1.3
> [!INDICATION]
> Remplacer le poids de moitié par un paramètre. Suivre successivement son effet sur l’effort voulu, le salaire nécessaire et la production nette du coût de cet effort.

> [!INDICATION]
> À quelle valeur du paramètre l’effort choisi rejoindrait-il celui du premier rang ?

#### Solution

Notons $\alpha$ le poids attribué au profit de la firme par l’employé. À salaire donné, celui-ci maximise

$$U_\alpha(w,e)=(1-\alpha)w+100\alpha e-e^2.$$

Pour $\alpha\geq0$, sa réponse est $e_\alpha=50\alpha$. La firme couvre exactement le coût de cet effort et le gain matériel de l’employé reste nul.

$$\boxed{w_\alpha=2\,500\alpha^2}$$

$$\boxed{\pi_\alpha=2\,500\big[1-(1-\alpha)^2\big]}$$

Quand le coefficient passe de $1/2$ à 1, **l’effort, le salaire et le profit augmentent**. Au poids unitaire, le premier rang est atteint. Si le coefficient dépasse 1, l’effort souhaité dépasse 50 et le surplus décroît. Si la firme peut renoncer à l’embauche pour obtenir zéro, elle y renonce au-delà d’un poids de 2, où le profit deviendrait négatif.

Le salarié attribue à l’unité d’effort une valeur de $100\alpha$. Au-delà du poids unitaire, il est donc prêt à supporter un coût marginal supérieur aux 100 unités produites.

### Q1.4.2
> [!INDICATION]
> Identifier la variable contrôlée par chacun. L’autre agent modifie-t-il le rendement marginal de cette variable en devenant lui-même altruiste ?

> [!INDICATION]
> Développer l’objectif de la firme à effort anticipé fixé. Examiner le coefficient du salaire tout en respectant la participation matérielle.

#### Solution

À chaque salaire accepté, l’effort reste de 25 d’après la Q1.4.1.1. Pour un effort anticipé $e$, la firme accorde désormais un poids de moitié au gain du salarié. Elle maximise

$$V(w,e)=100e-w+\frac12(w-e^2).$$

Une unité de salaire supplémentaire coûte une unité à la firme et ne lui rend qu’une demi-unité par le gain supplémentaire du salarié. Elle préfère donc le plus petit salaire permettant la participation. Sa réponse à l’effort anticipé est $w=e^2$.

Les anticipations sont compatibles quand le salaire couvre exactement le coût de l’effort que le salarié choisit effectivement.

$$\boxed{(w,e)=(625,25)}$$

Les gains matériels sont $G=0$ et $\pi=1\,875$. Les satisfactions altruistes sont $U=937{,}5$ et $V=1\,875$. La firme valorise le bien-être du salarié mais n’a toujours aucun intérêt à verser un supplément de salaire.

> [!METHODE]
> On évalue la participation à partir de l’effort que le salarié fournira après avoir accepté. Lui interdire certains efforts une fois le contrat signé changerait le jeu.

### Q1.4.3
> [!INDICATION]
> Comparer l’effort obtenu à celui qui maximise le surplus. Le partage de ce surplus modifierait-il le choix du salarié sous salaire fixe ?

> [!INDICATION]
> Chercher un poids commun pour lequel chaque décideur tiendrait compte de toutes les conséquences d’une variation de l’effort.

#### Solution

**Avec deux poids de moitié, l’effort reste insuffisant.** Le couple de premier rang $(w,e)=(2\,500,50)$ laisserait le gain matériel du salarié à zéro et porterait le profit à 2 500. Les deux objectifs altruistes augmenteraient strictement. Or le salarié ne choisit pas spontanément cet effort avec un poids de moitié.

**Un altruisme partagé de poids unitaire permet de réaliser le premier rang.** Les deux objectifs se confondent alors avec $G+\pi$. Le salarié choisit l’effort 50 et la firme est indifférente au partage du surplus. Un salaire de 2 500 respecte la participation et réalise le profit de premier rang. Tout salaire entre 2 500 et 5 000 assure le même effort et deux gains matériels non négatifs.

Si le salarié donne un poids unitaire au profit et si la firme garde un poids de moitié, l’effort reste de 50 et le salaire minimal de 2 500 est l’unique offre optimale de la firme.

## Bilan

**Pour le producteur**, choisir la fonction à dériver. À prix de vente fixé, le profit maximal donne l’offre et les demandes. À production donnée, le coût minimal donne les demandes conditionnelles. Le passage aux racines permet de traiter les deux plafonds sur un seul intervalle.

**Pour le contrat**, déterminer l’effort, vérifier la participation, puis optimiser l’offre de la firme. Le tableau donne la partie fixe du salaire et les gains matériels nets. La dernière ligne vaut pour l’altruisme du salarié seul comme pour l’altruisme réciproque.

```text
Contrat             Fixe  Effort  Salarié  Firme  Surplus
Fixe seul              0       0        0      0        0
Premier rang       2 500      50        0  2 500    2 500
Part de 40 %           0      20      400  1 200    1 600
Part de 20 %           0      10      100    800      900
Part de 50 %           0      25      625  1 250    1 875
Fixe imposé, 80 %  3 000      40    2 200    200    2 400
Altruisme à 0,5      625      25        0  1 875    1 875
```

Pour s’entraîner, masquer les trois dernières colonnes. Reconstituer le surplus à partir du seul effort, puis expliquer qui le reçoit. Comparer en particulier les deux contrats qui induisent un effort de 25.
