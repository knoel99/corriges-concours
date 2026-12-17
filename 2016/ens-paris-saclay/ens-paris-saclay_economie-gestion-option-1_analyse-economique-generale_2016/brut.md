# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

La composition de quatre heures, sans document ni calculatrice, forme un problème de microéconomie en quatre parties. Elle compare les équilibres d'un oligopole en quantités, étudie une subvention à la production puis l'entrée et la régulation d'un monopole à coût fixe. La dernière partie change de demande et étudie un contrat imposant à un consommateur à la fois un prix et une quantité.

## 1ère partie

On suppose le coût fixe $C$ non négatif. On raisonne d'abord à trois entreprises actives, puis on tient compte de la possibilité de sortir ou de ne pas entrer lorsque la question porte sur la viabilité. La demande inverse est $p(Q)=\alpha-Q$. On note $SC$ le surplus des consommateurs, $SP$ le surplus des producteurs avant déduction des coûts fixes et $W$ le surplus total net de ces coûts. Pour trois entreprises actives,

$$W=SC+SP-3C$$

### Q1.1

#### Solution

Le coût variable moyen vaut $q_i/2$ et le coût marginal vaut $q_i$. Leur croissance indique des **rendements décroissants pour la partie variable du coût**, dans l'interprétation usuelle à prix des facteurs constants. Les économies d'échelle en coût total s'apprécient sur le coût moyen.

$$CM(q_i)=\frac{q_i}{2}+\frac{C}{q_i}$$

Pour $C>0$, la dérivée de ce coût moyen est négative en deçà de $\sqrt{2C}$, nulle à cette quantité et positive au-delà. **Il y a donc économies d'échelle jusqu'à $\sqrt{2C}$ et déséconomies d'échelle ensuite.** Pour $C=0$, le coût moyen croît pour toute production positive.

### Q1.2

#### Solution

Chaque firme prend le prix comme donné. La condition $p=q_i$ égalise prix et coût marginal. L'équilibre du marché impose $3p=\alpha-p$. L'indice $\mathrm c$ désigne la concurrence.

$$\boxed{p_{\mathrm c}=\frac{\alpha}{4}}$$

$$\boxed{q_{\mathrm c}=\frac{\alpha}{4}}$$

$$\boxed{Q_{\mathrm c}=\frac{3\alpha}{4}}$$

Le surplus des consommateurs est le triangle de base $Q_{\mathrm c}$ et de hauteur $\alpha-p_{\mathrm c}$. Le surplus d'un producteur vaut $p_{\mathrm c}q_{\mathrm c}-q_{\mathrm c}^2/2$.

$$SC_{\mathrm c}=\frac{9\alpha^2}{32}$$

$$SP_{\mathrm c}=\frac{3\alpha^2}{32}$$

$$\pi_{i,\mathrm c}=\frac{\alpha^2}{32}-C$$

$$\boxed{W_{\mathrm c}=\frac{3\alpha^2}{8}-3C}$$

### Q1.3

#### Solution

La firme $i$ prend pour donnée la production cumulée $Q_{-i}$ de ses rivales. Son profit vaut $(\alpha-Q_{-i})q_i-\tfrac32q_i^2-C$. Il est strictement concave en $q_i$. Sa meilleure réponse est

$$q_i=\max\left\{0,\frac{\alpha-Q_{-i}}{3}\right\}$$

À l'équilibre, toute firme qui produit vérifie $p=2q_i$. Le prix est donc positif dès qu'il y a production, et il vaut $\alpha>0$ si toutes les productions sont nulles. À ce prix positif, une augmentation infinitésimale est profitable pour toute firme qui produit zéro et dont le coût fixe est déjà engagé. L'équilibre de quantités est intérieur et symétrique. L'indice $\mathrm K$ désigne Cournot.

$$\boxed{q_{\mathrm K}=\frac{\alpha}{5}}$$

$$\boxed{Q_{\mathrm K}=\frac{3\alpha}{5}}$$

$$\boxed{p_{\mathrm K}=\frac{2\alpha}{5}}$$

En évaluant $Q_{\mathrm K}^2/2$ et en additionnant les trois marges sur coûts variables, on obtient

$$SC_{\mathrm K}=\frac{9\alpha^2}{50}$$

$$SP_{\mathrm K}=\frac{9\alpha^2}{50}$$

$$\pi_{i,\mathrm K}=\frac{3\alpha^2}{50}-C$$

$$\boxed{W_{\mathrm K}=\frac{9\alpha^2}{25}-3C}$$

### Q1.4

#### Solution

À production totale donnée, la répartition égale minimise le coût variable. Avec les trois firmes actives et cette répartition, le bénéfice brut de la consommation est $\alpha Q-Q^2/2$ et le coût variable est $Q^2/6$. Il en résulte

$$W(Q)=\alpha Q-\frac{2}{3}Q^2-3C$$

$$W_{\mathrm c}-W(Q)=\frac{2}{3}(Q-Q_{\mathrm c})^2$$

$$\boxed{W_{\mathrm c}-W_{\mathrm K}=\frac{3\alpha^2}{200}}$$

**La perte vient de la réduction de la quantité totale.** Les coûts fixes sont les mêmes dans les deux régimes.

### Q1.5

#### Solution

Chaque firme se croit leader et traite les deux autres comme des suiveurs qui jouent à la Cournot une fois sa propre quantité choisie. Pour $q_i$ entre $0$ et $\alpha$, chacune des deux meilleures réponses anticipées vaut $(\alpha-q_i)/4$. Cela résulte de la condition $3q_j+q_k=\alpha-q_i$ pour le premier suiveur et de la condition symétrique pour le second. Le prix anticipé et le profit anticipé de $i$ s'écrivent

$$p_i^{\mathrm a}(q_i)=\frac{\alpha-q_i}{2}$$

$$\pi_i^{\mathrm a}(q_i)=\frac{\alpha q_i}{2}-q_i^2-C$$

Ce profit est maximal en $q_i=\alpha/4$. Au-delà de $q_i=\alpha$, la demande résiduelle ne permet aucune recette positive. Chaque firme effectue le même calcul de leader, d'où les quantités effectivement offertes et le prix de marché.

$$\boxed{q_{\mathrm S}=\frac{\alpha}{4}}$$

$$\boxed{Q_{\mathrm S}=\frac{3\alpha}{4}}$$

$$\boxed{p_{\mathrm S}=\frac{\alpha}{4}}$$

Chacune anticipait un prix de $3\alpha/8$ et des rivales produisant $3\alpha/16$ chacune. Le prix réalisé donne les mêmes surplus qu'en concurrence.

$$SC_{\mathrm S}=\frac{9\alpha^2}{32}$$

$$SP_{\mathrm S}=\frac{3\alpha^2}{32}$$

$$\boxed{W_{\mathrm S}=\frac{3\alpha^2}{8}-3C}$$

### Q1.6

#### Solution

$$\boxed{W_{\mathrm c}-W_{\mathrm S}=0}$$

**La perte sèche réalisée est nulle**, puisque le prix et la répartition de la production coïncident avec ceux de la concurrence. Les conjectures des firmes sont incompatibles entre elles. Au profil réalisé, avec les quantités des rivales maintenues, la meilleure réponse de Cournot d'une firme serait $\alpha/6$, en deçà de $\alpha/4$. Le résultat de ces choix simultanés de leader ne constitue donc pas un équilibre de Nash du jeu de Cournot.

### Q1.7

#### Solution

En concurrence, la marge de chaque firme sur coût variable vaut $\alpha^2/32$. Le seuil de couverture du coût fixe est donc

$$\boxed{\widehat C=\frac{\alpha^2}{32}}$$

**Avec trois firmes, la tarification concurrentielle est viable pour $C\le\widehat C$.** À l'égalité, les firmes couvrent exactement leurs coûts. L'inviabilité commence strictement au-dessus de $\widehat C$, qui est la borne inférieure des coûts fixes rendant ce tarif déficitaire.

### Q1.8

#### Solution

Avec trois firmes et $C>\widehat C$, un transfert forfaitaire de $C-\widehat C$ par entreprise couvre le déficit au prix concurrentiel. En comptant ce transfert à la fois dans le profit des firmes et en dépense publique, il s'annule dans le calcul social. À coût de financement nul, le gain social de concurrence compensée sur Cournot est

$$\boxed{W_{\mathrm c}-W_{\mathrm K}=\frac{3\alpha^2}{200}}$$

**À trois firmes et avec financement forfaitaire sans distorsion, la concurrence compensée est préférable.** Le choix entre deux régimes viables suppose que le Cournot sans aide couvre aussi les coûts, soit $C\le 3\alpha^2/50$. Au-delà, le Cournot à trois firmes ne se maintient pas avec des coûts fixes évitables. La concurrence compensée à trois firmes donne elle-même un surplus négatif pour $C>\alpha^2/8$. Dans ce cas, une fermeture ou un effectif différent doit entrer dans la comparaison. Si les fonds publics ont un coût de financement supplémentaire, il faut le retrancher du gain calculé.

### Q1.9

#### Solution

Avec $n\ge 1$ firmes en concurrence, chaque firme produit au prix de marché. La production individuelle, le profit individuel et le surplus valent

$$q_n=\frac{\alpha}{n+1}$$

$$\pi_n=\frac{\alpha^2}{2(n+1)^2}-C$$

$$W_n=\frac{\alpha^2n}{2(n+1)}-nC$$

On pose $W_0=0$. Si l'on traite $n$ comme une variable continue, la condition de profit nul de la libre entrée revient à produire au minimum de coût moyen, avec $q_n=\sqrt{2C}$. Elle donne aussi le maximum de $W_n$ lorsque la solution est positive. Pour $C>0$, avec la borne de non-négativité,

$$\boxed{n_{\mathrm{continu}}=\max\left\{0,\frac{\alpha}{\sqrt{2C}}-1\right\}}$$

Pour un nombre entier, la libre entrée exige que les firmes présentes couvrent leur coût et qu'une firme de plus ne puisse obtenir un profit positif à l'équilibre après entrée. Si l'entrée à profit nul a lieu, le plus grand effectif admissible est

$$\boxed{n_{\text{entrée}}=\max\left\{0,\left\lfloor\frac{\alpha}{\sqrt{2C}}-1\right\rfloor\right\}}$$

À profit nul de la dernière firme, l'effectif inférieur d'une unité est aussi compatible avec l'absence d'entrée strictement rentable. Si l'optimalité désigne le maximum du surplus avec un nombre entier de firmes, la contribution de la $n$-ième firme est

$$W_n-W_{n-1}=\frac{\alpha^2}{2n(n+1)}-C$$

Les contributions étant décroissantes, le plus grand effectif optimal est

$$\boxed{n_{\mathrm{social}}=\left\lfloor\frac{\sqrt{1+2\alpha^2/C}-1}{2}\right\rfloor}$$

Une contribution nulle rend les deux effectifs adjacents équivalents en surplus. Pour $C=0$, le profit est positif pour tout effectif fini et $W_n$ croît vers $\alpha^2/2$. **Il n'y a alors ni arrêt de l'entrée ni maximum social à effectif fini.**

## 2ème Partie

### Q2.1

#### Solution

Le terme $s q_i$ est une subvention proportionnelle à la production. Il relève la recette marginale privée de $s$ et abaisse de la même façon le coût marginal net perçu par la firme. Le prélèvement forfaitaire $\widetilde T_i$, supposé indépendant de la quantité choisie, réduit le profit sans modifier la meilleure réponse d'une firme active. **Le premier terme règle l'incitation à produire, le second permet de reprendre une partie de la rente ou de financer la mesure.**

### Q2.2

#### Solution

Le profit est désormais $(\alpha+s-Q_{-i})q_i-\tfrac32q_i^2-C-\widetilde T_i$. La maximisation à $Q_{-i}$ donné, puis la symétrie, donnent

$$q_i(s)=\frac{\alpha+s}{5}$$

Il faut atteindre $q_i(s)=\alpha/4$. On en déduit

$$\boxed{s=\frac{\alpha}{4}}$$

Au point visé, cette subvention compense exactement l'écart $q_i$ entre le prix du produit et la recette marginale de Cournot.

### Q2.3

#### Solution

Avec le taux de Q2.2 et $\widetilde T_i=0$, la production est efficace à trois firmes. La dépense publique est

$$G=3s q_{\mathrm c}$$

$$G=\frac{3\alpha^2}{16}$$

Le producteur reçoit ce que l'État verse. En ajoutant au surplus des consommateurs les profits subventionnés puis en retranchant $G$, on retrouve $W_{\mathrm c}$. **La perte sèche est nulle avec un financement sans distorsion.** Par rapport au Cournot initial, le gain social vaut $3\alpha^2/200$. La subvention a un coût budgétaire et, si son financement est distorsif, ce financement engendre une perte supplémentaire.

### Q2.4

#### Solution

Le profit par firme avant prélèvement forfaitaire est $(p_{\mathrm c}+s)q_{\mathrm c}-q_{\mathrm c}^2/2-C$. Il vaut $3\alpha^2/32-C$. Pour maintenir exactement $\pi_{i,\mathrm K}$, l'État prélève la différence.

$$\boxed{\widetilde T_i=\frac{27\alpha^2}{800}}$$

Le versement net par firme est $23\alpha^2/800$. L'État dépense donc $69\alpha^2/800$ au total. Les consommateurs gagnent $81\alpha^2/800$. **Les firmes conservent leur profit, le surplus commun croît de $3\alpha^2/200$ et le dispositif laisse un besoin de financement.** Sous l'hypothèse d'un prélèvement forfaitaire sur les consommateurs, une partie de leur gain permettrait de couvrir ce besoin en conservant un gain net.

## 3ème partie

### Q3.1

#### Solution

Le coût marginal de la firme de type 2 est constant et vaut $\beta$. Son coût moyen est

$$CM_2(Q)=\beta+\frac{\gamma C}{Q}$$

Pour $C>0$, ce coût moyen décroît et tend vers $\beta$. À cette technologie, pour servir une quantité totale donnée, une firme unique supporte un seul coût fixe. Plusieurs firmes de type 2 supporteraient plusieurs coûts fixes pour le même coût variable total. **La technologie est donc celle d'un monopole naturel parmi les firmes de type 2 lorsque $C>0$.** Pour $C=0$, le coût moyen est constant.

### Q3.2

#### Solution

Posons $A=\alpha-\beta$. Pour $A>0$, un monopole de type 2 maximise $AQ-Q^2-\gamma C$. Le prix résulte de la demande inverse.

$$\boxed{Q_{\mathrm M}=\frac{A}{2}}$$

$$\boxed{p_{\mathrm M}=\frac{\alpha+\beta}{2}}$$

$$\pi_{\mathrm M}=\frac{A^2}{4}-\gamma C$$

La couverture de ses coûts exige $\gamma C\le A^2/4$. Si $A\le 0$, aucune quantité positive ne couvre même le coût variable.

Le sujet ne fixe pas de jeu d'entrée et de sortie. Dans le prolongement du jeu de Cournot avec coûts fixes évitables, on peut tester si le profil de monopole est un équilibre. À quantité du monopole donnée, une firme de type 1 qui dévie vers une production $z>0$ obtiendrait $p_{\mathrm M}z-\tfrac32 z^2-C$. La meilleure déviation produit $p_{\mathrm M}/3$ et rapporte $p_{\mathrm M}^2/6-C$. **Pour que le monopole puisse se maintenir seul dans ce cadre**, les deux conditions sont donc

$$\boxed{\gamma C\le\frac{(\alpha-\beta)^2}{4}}$$

$$\boxed{C\ge\frac{(\alpha+\beta)^2}{24}}$$

Aux égalités, le producteur concerné est indifférent entre produire et rester hors du marché. Si les coûts fixes des firmes installées sont irrécupérables, une petite production reste profitable à la marge au prix résiduel $p_{\mathrm M}>0$. L'éviction demande alors un autre mécanisme.

### Q3.3

#### Solution

Lorsque le monopole de type 2 produit et que les coûts fixes des firmes écartées sont évités, le surplus de la branche est $AQ-Q^2/2-\gamma C$. À $Q_{\mathrm M}$,

$$SC_{\mathrm M}=\frac{A^2}{8}$$

$$W_{\mathrm M}=\frac{3A^2}{8}-\gamma C$$

**Le monopole est socialement préférable au Cournot à trois firmes si et seulement si**

$$\boxed{(3-\gamma)C>\frac{9\alpha^2}{25}-\frac{3(\alpha-\beta)^2}{8}}$$

À l'égalité, les surplus sont identiques. Le terme en $C$ mesure l'économie de coûts fixes si $\gamma<3$, et le surcoût si $\gamma>3$. La comparaison des autres termes combine le coût variable de la nouvelle technologie et l'effet des quantités vendues sur le surplus. Si les $3C$ sont déjà irrécupérables dans les deux régimes, ils se compensent dans la comparaison et la fermeture des trois firmes ne permet plus de les économiser.

### Q3.4

#### Solution

Pour $A>0$, la tarification au coût marginal donne $p=\beta$ et $Q=A$. Elle maximise le surplus conditionnellement à la production et donne

$$W_{\mathrm{cm}}=\frac{A^2}{2}-\gamma C$$

Le coût fixe conduit au déficit $\gamma C$ au prix $\beta$. **La tarification concurrentielle est efficace si l'activité est socialement souhaitable et le déficit peut être financé.** Avec fermeture possible, il faut $\gamma C\le A^2/2$ pour retenir la production, avec indifférence à l'égalité. Pour $A\le 0$, l'optimum consiste à ne pas produire. Lorsque les deux régimes produisent, le passage du monopole privé au tarif marginal élimine une perte sèche de $A^2/8$.

### Q3.5

#### Solution

Un gestionnaire public qui maximise le surplus fixe le prix au coût marginal et finance le déficit par une dotation forfaitaire si les fonds peuvent être levés sans distorsion. Pour $A>0$ et $\gamma C\le A^2/2$, le prix est $\beta$, la quantité est $A$ et la dotation est $\gamma C$. L'entreprise équilibre ses comptes après dotation et le surplus est $W_{\mathrm{cm}}$. À surplus nul, la fermeture donne le même résultat. Elle est préférable si $A\le 0$ ou si, avec $A>0$, le coût fixe dépasse $A^2/2$.

Si le prix doit à lui seul couvrir les coûts, l'organisme public maximise le surplus sous une contrainte d'équilibre budgétaire. La recette nette du coût variable vaut $(A-Q)Q$. Pour $A>0$, sa valeur maximale est $A^2/4$. Une production autofinancée est donc possible si $\gamma C\le A^2/4$. Sur les quantités compatibles avec la couverture des coûts, le surplus est maximal à la plus grande, car il croît jusqu'à $A$.

$$\boxed{Q_{\mathrm B}=\frac{A+\sqrt{A^2-4\gamma C}}{2}}$$

$$\boxed{p_{\mathrm B}=\frac{\alpha+\beta-\sqrt{A^2-4\gamma C}}{2}}$$

Le profit est nul et le surplus vaut $Q_{\mathrm B}^2/2$. Pour $\gamma C>0$, ce prix est supérieur à $\beta$ et la perte par rapport au premier rang vaut $(A-Q_{\mathrm B})^2/2$. **L'autofinancement donne un optimum de second rang lorsqu'il est réalisable.** Si $A^2/4<\gamma C\le A^2/2$ avec $A>0$, la production au coût marginal peut se justifier socialement mais exige un financement extérieur.

## 4ème partie

### Q4.1

#### Solution

Le paramètre $\theta$ augmente l'utilité de toute quantité positive du bien $Q$ à consommation de $X$ donnée. Il augmente aussi la disposition marginale à payer en unités du bien composite.

$$v'(q)=\frac{\theta}{2\sqrt q}$$

**Une valeur élevée de $\theta$ caractérise un goût plus marqué pour $Q$.**

### Q4.2

#### Solution

Pour $p>0$, le consommateur maximise $\theta\sqrt q+x$ avec $q,x\ge 0$ sous la contrainte $pq+x\le R$. Comme l'utilité croît strictement en $x$, le budget est saturé. Le problème se ramène à

$$\max_{q\in[0,R/p]}\bigl(R+\theta\sqrt q-pq\bigr)$$

Le terme à maximiser est strictement concave pour $q>0$ et son point stationnaire est $\theta^2/(4p^2)$. Si ce point est au-delà de la quantité abordable, toute la dépense va à $Q$.

$$\boxed{q(p,R)=\min\left\{\frac{\theta^2}{4p^2},\frac{R}{p}\right\}}$$

$$\boxed{x(p,R)=\max\left\{0,R-\frac{\theta^2}{4p}\right\}}$$

Le bien composite est consommé en quantité positive si $R>\theta^2/(4p)$. À $p=0$, la consommation de $Q$ est sans borne et le problème n'a pas de maximum fini.

### Q4.3

#### Solution

Si $R\ge\theta^2/(4p)$, la substitution du point stationnaire et de la dépense résiduelle dans l'utilité donne

$$\boxed{V(p,R)=R+\frac{\theta^2}{4p}}$$

Si $R<\theta^2/(4p)$, on substitue $q=R/p$ et $x=0$.

$$\boxed{V(p,R)=\theta\sqrt{\frac{R}{p}}}$$

Les deux expressions coïncident au seuil.

### Q4.4.1

#### Solution

Le monopole de type 1 choisit $p\ge 0$ et $q\ge 0$ pour maximiser $pq-q^2/2-C$. Le consommateur doit pouvoir payer l'offre et y trouver au moins l'utilité que lui procure la conservation de tout son revenu en bien composite. Le contrat est supposé accepté à l'égalité, comme dans l'énoncé.

$$pq\le\theta\sqrt q$$

$$pq\le R$$

Pour une quantité positive donnée, le paiement optimal est $\min\{\theta\sqrt q,R\}$. Posons $b=(R/\theta)^2$. Au-delà de $b$, le paiement plafonne à $R$ tandis que le coût augmente. Sur $[0,b]$, la marge $\theta\sqrt q-q^2/2$ est strictement concave et sa dérivée s'annule en $\bar q_1=(\theta/2)^{2/3}$. À l'optimum conditionnel à l'activité, le paiement $t_1$ égale la disposition totale à payer.

$$\boxed{q_1=\min\left\{\left(\frac{\theta}{2}\right)^{2/3},b\right\}}$$

$$\boxed{p_1=\frac{\theta}{\sqrt{q_1}}}$$

$$t_1=\theta\sqrt{q_1}$$

$$\boxed{\pi_1=t_1-\frac{q_1^2}{2}-C}$$

Le paiement du contrat sans plafond de revenu est $\bar t_1=2(\theta/2)^{4/3}$. Pour $R\ge\bar t_1$, le prix est $2(\theta/2)^{2/3}$ et le profit vaut $\tfrac32(\theta/2)^{4/3}-C$. Pour $R<\bar t_1$, le prix est $\theta^2/R$ et le profit vaut $R-R^4/(2\theta^4)-C$.

### Q4.4.2

#### Solution

À revenu donné, si le plafond ne lie pas, $\theta$ accroît la production et le prix du contrat. La marge sur coût variable est proportionnelle à $\theta^{4/3}$. Lorsque le plafond lie, le monopole reçoit $R$. La production $b$ baisse lorsque $\theta$ augmente et le coût variable baisse avec elle. **Le profit augmente dans les deux régimes.** Dans le premier, la hausse vient de la disposition à payer. Dans le second, elle vient de l'économie de coût procurée par une quantité moindre pour un même paiement.

### Q4.4.3

#### Solution

Notons $M_1=t_1-q_1^2/2$ la marge du contrat sur coût variable. Avec un coût fixe évitable, **le monopole est viable si et seulement si $C\le M_1$**, au sens où il obtient au moins le profit de fermeture nul. Si le revenu suffit à payer le contrat non plafonné, cela équivaut à

$$\boxed{\theta\ge 2\left(\frac{2C}{3}\right)^{3/4}}$$

Si le plafond lie, la condition devient $C\le R-R^4/(2\theta^4)$. La marge croît avec $\theta$ et reste strictement inférieure à $R$. Un coût fixe $C\ge R$ ne peut donc pas être couvert. Si $C<R$, la marge tend vers $R$ et dépasse donc ce coût pour $\theta$ assez élevé.

### Q4.4.4

#### Solution

Avec un contrat imposant $q$, les choix du consommateur sont l'acceptation, qui donne $R+\theta\sqrt q-pq$, et le refus, qui donne $R$. L'utilité indirecte correspondant à cet ensemble de choix est

$$V_{\mathrm{contrat}}(p,q,R)=R+\max\{0,\theta\sqrt q-pq\}$$

Le contrat optimal sature la participation, si bien que **l'utilité réalisée est $R$ pour tout $\theta$**, y compris lorsque le paiement utilise tout le revenu.

La fonction de Q4.3 correspond au libre choix de la quantité. Au prix $p_1$, ce choix donnerait $q(p_1,R)=q_1/4$, qui est abordable puisque son paiement est $t_1/4$. Il donne

$$V(p_1,R)=R+\frac{t_1}{4}$$

Ce bien-être hypothétique augmente avec $\theta$ avant l'atteinte du plafond et reste constant ensuite. La quantité $q_1/4$ ne fait pas partie des choix autorisés par le contrat.

### Q4.5.1

#### Solution

Avec $\beta=1$ et $\gamma=2$, le coût de type 2 est $q+2C$. Pour une quantité donnée, le paiement maximal reste $\min\{\theta\sqrt q,R\}$. Au-delà de $b$, le coût croît alors que le paiement plafonne. Sur $[0,b]$, la dérivée de $\theta\sqrt q-q$ s'annule en $\bar q_2=(\theta/2)^2$. Le contrat optimal conditionnel à l'activité donne

$$\boxed{q_2=\min\left\{\left(\frac{\theta}{2}\right)^2,b\right\}}$$

$$\boxed{p_2=\frac{\theta}{\sqrt{q_2}}}$$

$$t_2=\theta\sqrt{q_2}$$

$$\boxed{\pi_2=t_2-q_2-2C}$$

Le paiement du contrat sans plafond est $\bar t_2=\theta^2/2$. Pour $R\ge\bar t_2$, le prix est $2$ et le profit vaut $\theta^2/4-2C$. Pour $R<\bar t_2$, le prix est $\theta^2/R$ et le profit vaut $R-R^2/\theta^2-2C$.

### Q4.5.2

#### Solution

Le contrat de type 2 sature également la participation. En reportant ses termes dans $V_{\mathrm{contrat}}$, **le consommateur obtient la même utilité $R$ qu'avec le type 1**. Au prix $p_2$ sous libre choix de quantité, le panier de Q4.3 donnerait $q_2/4$ et un gain d'utilité $t_2/4$.

$$V(p_2,R)-V(p_1,R)=\frac{t_2-t_1}{4}$$

Sans plafond de revenu, cette différence est positive si $\theta>2$, négative si $\theta<2$ et nulle à $\theta=2$. Avec le plafond, $t_j$ vaut $\min\{\bar t_j,R\}$ pour chaque type $j$. L'ordre faible est conservé et la différence s'annule si les deux paiements atteignent $R$. Cette comparaison au libre choix ne modifie pas l'indifférence entre les deux contrats imposés.

### Q4.6.1

#### Solution

Notons $M_2=t_2-q_2$ la marge du type 2. En comparant les profits optimaux conditionnels à l'activité,

$$\pi_2-\pi_1=M_2-M_1-C$$

**Le type 2 gagne davantage si $C<M_2-M_1$**, les deux profits sont égaux au seuil et le type 1 gagne davantage au-dessus. Les marges se calculent avec les quantités plafonnées de Q4.4.1 et Q4.5.1 si le revenu lie. Lorsque les deux contrats non plafonnés sont abordables,

$$\boxed{M_2-M_1=\left(\frac{\theta}{2}\right)^2-\frac32\left(\frac{\theta}{2}\right)^{4/3}}$$

Cette différence n'est positive que pour $\theta>2(3/2)^{3/2}$. Si la fermeture est possible, chacun compare son profit d'activité à zéro. Deux firmes non rentables choisissent toutes deux de rester hors du marché.

### Q4.6.2

#### Solution

Le coût fixe abaisse les profits. Par conséquent, **les seuils sont des valeurs maximales de $C$ compatibles avec la viabilité**. Ils valent

$$\boxed{C_1^{\max}=M_1}$$

$$\boxed{C_2^{\max}=\frac{M_2}{2}}$$

Le profit est strictement positif sous chaque seuil et nul au seuil. Sans plafond de revenu actif, les seuils sont

$$C_1^{\max}=\frac32\left(\frac{\theta}{2}\right)^{4/3}$$

$$C_2^{\max}=\frac{\theta^2}{8}$$

Si le revenu limite le paiement du type 1, son seuil est $R-R^4/(2\theta^4)$. S'il limite celui du type 2, le seuil de ce dernier est $(R-R^2/\theta^2)/2$.

## Bilan

À trois firmes, Cournot réduit la production et engendre une perte sèche de $3\alpha^2/200$. Une subvention au bon taux rétablit la quantité efficace, et un prélèvement forfaitaire règle la répartition du gain. Les coûts fixes déterminent la viabilité de la tarification marginale, l'effectif de long terme et les besoins de financement d'un monopole régulé. Dans un contrat fixant le prix et la quantité, la saturation de la participation maintient l'utilité du consommateur à son niveau de réserve.
