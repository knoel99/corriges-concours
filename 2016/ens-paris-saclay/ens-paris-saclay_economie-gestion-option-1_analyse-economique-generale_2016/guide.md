# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

La composition de la banque ENS Cachan–ENSAI D2 dure quatre heures, sans document ni calculatrice. Un même problème rassemble 29 sous-questions. Les trois premières parties utilisent la demande inverse linéaire. La quatrième repart des préférences d'un consommateur représentatif.

- **Première partie.** Les meilleures réponses et le surplus permettent de comparer concurrence, Cournot et conjectures de leader. Les coûts fixes déterminent ensuite l'effectif de long terme.
- **Deuxième partie.** La subvention modifie le choix marginal de la firme. Le prélèvement forfaitaire règle son profit et le budget de l'État.
- **Troisième partie.** Un coût marginal constant et un coût fixe conduisent à comparer monopole privé, tarification marginale et équilibre budgétaire.
- **Quatrième partie.** La demande marshallienne peut admettre une solution en coin. Le contrat du monopole change l'ensemble des choix du consommateur.

Les calculs de concurrence, le taux de subvention et l'optimum du monopole privé donnent des points d'appui pour les questions suivantes. La difficulté se concentre sur Q1.5, Q1.9, Q3.2 et Q4.4.4, où une hypothèse sur le comportement ou l'ensemble des choix change la réponse. Une répartition possible est de consacrer 60 minutes à la première partie, 30 à la deuxième, 45 à la troisième et 85 à la dernière, en gardant 20 minutes de relecture. Reprenez le calcul après chaque indication avant d'ouvrir la solution.

## 1ère partie

Le même marché sert de référence aux trois régimes. **Rappel de cours.** Pour une firme preneuse de prix, la recette marginale est le prix. Pour une firme qui influe sur le prix, la recette marginale tient aussi compte de la baisse de la recette sur les unités déjà vendues.

On suppose le coût fixe $C$ non négatif. On raisonne d'abord à trois entreprises actives, puis on tient compte de la possibilité de sortir ou de ne pas entrer lorsque la question porte sur la viabilité. La demande inverse est $p(Q)=\alpha-Q$. On note $SC$ le surplus des consommateurs, $SP$ le surplus des producteurs avant déduction des coûts fixes et $W$ le surplus total net de ces coûts. Pour trois entreprises actives,

$$W=SC+SP-3C$$

### Q1.1

> [!INDICATION]
> Diviser le coût total par la quantité, puis étudier comment chaque terme du coût moyen varie avec la production.

> [!INDICATION]
> Chercher la quantité à laquelle la dérivée du coût moyen change de signe. Examiner aussi ce que devient le calcul si le coût fixe s'annule.

#### Solution

Le coût variable moyen vaut $q_i/2$ et le coût marginal vaut $q_i$. Leur croissance indique des **rendements décroissants pour la partie variable du coût**, dans l'interprétation usuelle à prix des facteurs constants. Les économies d'échelle en coût total s'apprécient sur le coût moyen.

$$CM(q_i)=\frac{q_i}{2}+\frac{C}{q_i}$$

Pour $C>0$, la dérivée de ce coût moyen est négative en deçà de $\sqrt{2C}$, nulle à cette quantité et positive au-delà. **Il y a donc économies d'échelle jusqu'à $\sqrt{2C}$ et déséconomies d'échelle ensuite.** Pour $C=0$, le coût moyen croît pour toute production positive.

Le signe utilisé vient de la dérivée suivante.

$$CM'(q_i)=\frac{1}{2}-\frac{C}{q_i^2}$$

> [!METHODE]
> Le coût moyen répond à la question « combien coûte en moyenne une unité si l'on agrandit la production ? ». Le coût marginal répond à la question « combien coûte l'unité supplémentaire ? ». Le coût fixe peut faire baisser le premier alors que le second augmente. Pour décrire précisément les rendements physiques, il faudrait connaître la technologie en facteurs de production.

### Q1.2

> [!INDICATION]
> Maximiser le profit individuel à prix donné, puis additionner les offres et égaliser le résultat à la demande.

> [!INDICATION]
> Pour les surplus, repérer les aires sous la demande et au-dessus du coût marginal. Traiter les coûts fixes dans le passage du surplus du producteur au profit.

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

Côté offre, le coût variable est l'aire sous le coût marginal individuel. Chaque firme obtient une marge égale à l'aire d'un triangle de base et de hauteur $q_{\mathrm c}$.

> [!METHODE]
> Dans un calcul de surplus global, les paiements au prix du marché se compensent entre acheteurs et vendeurs. Les coûts fixes consomment des ressources. Les compter une seule fois, en déduction du surplus des producteurs ou directement dans le coût total de production.

### Q1.3

> [!INDICATION]
> Écrire le prix en fonction de la quantité de la firme et de la quantité cumulée de ses rivales. Garder cette dernière constante pendant la dérivation.

> [!INDICATION]
> Écrire la condition du premier ordre en faisant apparaître le prix commun, puis vérifier si une firme pourrait rester à production nulle.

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

La condition peut aussi s'écrire à partir du prix affiché sur le marché.

$$\frac{\partial\pi_i}{\partial q_i}=p-2q_i$$

Un terme $q_i$ traduit la baisse du prix sur toutes les unités que la firme vend. L'autre est le coût marginal de la dernière unité. Une firme preneuse de prix tient compte du seul coût marginal.

### Q1.4

> [!INDICATION]
> Exprimer la différence de surplus entre les deux régimes. Identifier quels coûts se compensent.

> [!INDICATION]
> Écrire le surplus total en fonction de la quantité totale lorsque les trois firmes produisent à parts égales.

#### Solution

À production totale donnée, la répartition égale minimise le coût variable. Avec les trois firmes actives et cette répartition, le bénéfice brut de la consommation est $\alpha Q-Q^2/2$ et le coût variable est $Q^2/6$. Il en résulte

$$W(Q)=\alpha Q-\frac{2}{3}Q^2-3C$$

$$W_{\mathrm c}-W(Q)=\frac{2}{3}(Q-Q_{\mathrm c})^2$$

$$\boxed{W_{\mathrm c}-W_{\mathrm K}=\frac{3\alpha^2}{200}}$$

**La perte vient de la réduction de la quantité totale.** Les coûts fixes sont les mêmes dans les deux régimes.

Pour justifier la répartition égale, on peut décomposer la somme des carrés entre la quantité moyenne et les écarts à cette moyenne.

$$\sum_iq_i^2=\frac{Q^2}{3}+\sum_i\left(q_i-\frac{Q}{3}\right)^2$$

L'aire entre la demande et le coût marginal de la branche sur les unités non produites forme un triangle. Sa largeur est $Q_{\mathrm c}-Q_{\mathrm K}$, soit $3\alpha/20$. Sa hauteur est $p_{\mathrm K}-q_{\mathrm K}$, soit $\alpha/5$.

### Q1.5

> [!INDICATION]
> Se placer du point de vue d'une seule firme qui annonce sa quantité. Écrire ce que chacune des deux rivales ferait en tenant cette annonce et l'autre quantité pour données.

> [!INDICATION]
> Résoudre les deux équations des suiveuses, puis insérer leurs productions dans le profit anticipé. Pour le prix réalisé, faire ensuite la somme des trois quantités de leader.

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

Augmenter $q_i$ d'une unité fait baisser le prix anticipé d'une demi-unité puisque les suiveuses réduisent ensemble leur production d'une demi-unité. La dérivée du profit anticipé est $\alpha/2-2q_i$.

> [!PIEGE]
> Utiliser le prix anticipé pour calculer les surplus reviendrait à vendre moins que le total effectivement offert. Pour calculer les recettes et le surplus réalisés, reporter le total des quantités de leader dans la demande inverse.

Une autre formalisation consiste à faire porter la conjecture uniquement sur la pente de la réaction agrégée, égale à $-1/2$, autour des quantités effectivement offertes. La réaction prédite passe alors par le profil réalisé. Avec cette convention locale, la recette marginale perçue vaut $p-q_i/2$ et la condition d'optimalité devient $p=3q_i/2$. On obtiendrait $q_i=2\alpha/9$, donc $Q=2\alpha/3$ et $p=\alpha/3$. Les surplus seraient $SC=2\alpha^2/9$ et $SP=4\alpha^2/27$. Le surplus net des coûts fixes vaudrait alors $10\alpha^2/27-3C$.

### Q1.6

> [!INDICATION]
> Comparer le profil de production réalisé au profil concurrentiel. Vérifier ensuite la conjecture de chaque firme en comparant les quantités qu'elle prévoyait avec celles qui sont effectivement offertes.

#### Solution

$$\boxed{W_{\mathrm c}-W_{\mathrm S}=0}$$

**La perte sèche réalisée est nulle**, puisque le prix et la répartition de la production coïncident avec ceux de la concurrence. Les conjectures des firmes sont incompatibles entre elles. Au profil réalisé, avec les quantités des rivales maintenues, la meilleure réponse de Cournot d'une firme serait $\alpha/6$, en deçà de $\alpha/4$. Le résultat de ces choix simultanés de leader ne constitue donc pas un équilibre de Nash du jeu de Cournot.

Sous la convention locale de la fin de Q1.5, le total de $2\alpha/3$ produit un écart de $\alpha/12$ à la quantité concurrentielle. La formule de Q1.4 donne alors une perte de $\alpha^2/216$.

### Q1.7

> [!INDICATION]
> Écrire le profit concurrentiel comme la marge sur coûts variables diminuée du coût fixe. Distinguer bénéfice strict, équilibre des comptes et déficit.

#### Solution

En concurrence, la marge de chaque firme sur coût variable vaut $\alpha^2/32$. Le seuil de couverture du coût fixe est donc

$$\boxed{\widehat C=\frac{\alpha^2}{32}}$$

**Avec trois firmes, la tarification concurrentielle est viable pour $C\le\widehat C$.** À l'égalité, les firmes couvrent exactement leurs coûts. L'inviabilité commence strictement au-dessus de $\widehat C$, qui est la borne inférieure des coûts fixes rendant ce tarif déficitaire.

À prix donné, la marge sur coûts variables vaut $p^2/2$. Le prix de couverture $\sqrt{2C}$ est aussi le minimum du coût moyen. L'équilibre de l'offre et de la demande avec trois firmes peut donner un prix inférieur à ce minimum.

### Q1.8

> [!INDICATION]
> Évaluer le transfert nécessaire pour remettre une firme concurrentielle à l'équilibre financier. Inscrire ensuite ce montant du côté de la firme et du côté de l'État.

> [!INDICATION]
> Reprendre la comparaison de surplus de Q1.4 et vérifier séparément la viabilité du Cournot sans aide.

#### Solution

Avec trois firmes et $C>\widehat C$, un transfert forfaitaire de $C-\widehat C$ par entreprise couvre le déficit au prix concurrentiel. En comptant ce transfert à la fois dans le profit des firmes et en dépense publique, il s'annule dans le calcul social. À coût de financement nul, le gain social de concurrence compensée sur Cournot est

$$\boxed{W_{\mathrm c}-W_{\mathrm K}=\frac{3\alpha^2}{200}}$$

**À trois firmes et avec financement forfaitaire sans distorsion, la concurrence compensée est préférable.** Le choix entre deux régimes viables suppose que le Cournot sans aide couvre aussi les coûts, soit $C\le 3\alpha^2/50$. Au-delà, le Cournot à trois firmes ne se maintient pas avec des coûts fixes évitables. La concurrence compensée à trois firmes donne elle-même un surplus négatif pour $C>\alpha^2/8$. Dans ce cas, une fermeture ou un effectif différent doit entrer dans la comparaison. Si les fonds publics ont un coût de financement supplémentaire, il faut le retrancher du gain calculé.

Si chaque euro de compensation engendre $\lambda$ euros de distorsion fiscale, le coût supplémentaire total est $3\lambda(C-\widehat C)$. La concurrence compensée reste préférable au Cournot à trois firmes si ce coût supplémentaire est inférieur à $3\alpha^2/200$.

### Q1.9

> [!INDICATION]
> Remplacer le nombre de producteurs par un paramètre. Retrouver l'équilibre de marché et le profit individuel en fonction de ce paramètre.

> [!INDICATION]
> Pour la libre entrée, comparer les profits avec et sans un entrant de plus. Pour l'optimum social entier, comparer le surplus de deux effectifs consécutifs.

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

La coïncidence entre libre entrée et optimum social pour $n$ réel tient à l'égalité entre le profit individuel à cet effectif et la dérivée du surplus.

$$\frac{\mathrm d W_n}{\mathrm d n}=\frac{\alpha^2}{2(n+1)^2}-C$$

Pour $C$ strictement compris entre $\alpha^2/8$ et $\alpha^2/4$, une firme seule au prix égal au coût marginal ferait un déficit. L'exploitation donnerait pourtant un surplus positif après déduction du coût fixe. Un gestionnaire qui peut financer ce déficit peut retenir une firme alors que la libre entrée en laisse zéro.

> [!METHODE]
> Quand l'objectif porte sur un nombre entier d'établissements, calculer le gain de passer d'un effectif au suivant. Les deux derniers niveaux sont à retenir si ce gain s'annule.

## 2ème Partie

Cette partie met en rapport l'incitation de chaque entreprise et les comptes de l'État. **Rappel de cours.** Un terme proportionnel à une quantité apparaît dans la dérivée du profit. Un prélèvement fixé à l'avance modifie son niveau et donc la décision de rester en activité.

### Q2.1

> [!INDICATION]
> À production positive, dériver le versement total par rapport à la quantité. Examiner séparément ce qui se passe lorsque la firme décide de participer.

#### Solution

Le terme $s q_i$ est une subvention proportionnelle à la production. Il relève la recette marginale privée de $s$ et abaisse de la même façon le coût marginal net perçu par la firme. Le prélèvement forfaitaire $\widetilde T_i$, supposé indépendant de la quantité choisie, réduit le profit sans modifier la meilleure réponse d'une firme active. **Le premier terme règle l'incitation à produire, le second permet de reprendre une partie de la rente ou de financer la mesure.**

Un $\widetilde T_i$ négatif serait une aide forfaitaire. Si ce terme s'applique seulement aux firmes actives, il intervient dans leur comparaison entre activité et fermeture.

### Q2.2

> [!INDICATION]
> Reprendre la condition du premier ordre de Cournot avec le versement supplémentaire, puis imposer la quantité individuelle de Q1.2.

> [!INDICATION]
> On peut aussi partir de l'écart entre le prix et la recette marginale au point que l'État veut atteindre.

#### Solution

Le profit est désormais $(\alpha+s-Q_{-i})q_i-\tfrac32q_i^2-C-\widetilde T_i$. La maximisation à $Q_{-i}$ donné, puis la symétrie, donnent

$$q_i(s)=\frac{\alpha+s}{5}$$

Il faut atteindre $q_i(s)=\alpha/4$. On en déduit

$$\boxed{s=\frac{\alpha}{4}}$$

Au point visé, cette subvention compense exactement l'écart $q_i$ entre le prix du produit et la recette marginale de Cournot.

La condition du premier ordre développe la relation de Cournot de Q1.3 en y ajoutant la subvention.

$$p-q_i+s=q_i$$

La correspondance entre $s$ et la quantité individuelle visée tient à la pente de la demande inverse. Avec une pente $-d$, l'écart entre prix et recette marginale serait $dq_i$.

### Q2.3

> [!INDICATION]
> Calculer le versement de l'État à la quantité visée. Ajouter les profits subventionnés au surplus des consommateurs, puis tenir compte du budget public.

#### Solution

Avec le taux de Q2.2 et $\widetilde T_i=0$, la production est efficace à trois firmes. La dépense publique est

$$G=3s q_{\mathrm c}$$

$$G=\frac{3\alpha^2}{16}$$

Le producteur reçoit ce que l'État verse. En ajoutant au surplus des consommateurs les profits subventionnés puis en retranchant $G$, on retrouve $W_{\mathrm c}$. **La perte sèche est nulle avec un financement sans distorsion.** Par rapport au Cournot initial, le gain social vaut $3\alpha^2/200$. La subvention a un coût budgétaire et, si son financement est distorsif, ce financement engendre une perte supplémentaire.

La somme des profits subventionnés et du surplus des consommateurs vaut $9\alpha^2/16-3C$. Déduire la dépense publique ramène cette somme au surplus concurrentiel.

> [!PIEGE]
> Le montant versé fait partie du profit subventionné. Pour calculer la perte sèche, l'enlever de la somme qui inclut ce profit. Si l'on est déjà parti de la disposition totale à payer diminuée des coûts réels, la subvention a disparu du calcul.

### Q2.4

> [!INDICATION]
> Calculer à la quantité concurrentielle le profit d'une firme qui reçoit la subvention et n'a encore versé aucun forfait. Comparer ce profit à celui de Q1.3.

> [!INDICATION]
> Après avoir fixé le forfait, évaluer ce qui reste à financer et ce que les consommateurs gagnent.

#### Solution

Le profit par firme avant prélèvement forfaitaire est $(p_{\mathrm c}+s)q_{\mathrm c}-q_{\mathrm c}^2/2-C$. Il vaut $3\alpha^2/32-C$. Pour maintenir exactement $\pi_{i,\mathrm K}$, l'État prélève la différence.

$$\boxed{\widetilde T_i=\frac{27\alpha^2}{800}}$$

Le versement net par firme est $23\alpha^2/800$. L'État dépense donc $69\alpha^2/800$ au total. Les consommateurs gagnent $81\alpha^2/800$. **Les firmes conservent leur profit, le surplus commun croît de $3\alpha^2/200$ et le dispositif laisse un besoin de financement.** Sous l'hypothèse d'un prélèvement forfaitaire sur les consommateurs, une partie de leur gain permettrait de couvrir ce besoin en conservant un gain net.

Le forfait se déduit en égalisant le profit subventionné après prélèvement et le profit initial.

$$\frac{3\alpha^2}{32}-C-\widetilde T_i=\frac{3\alpha^2}{50}-C$$

Les consommateurs peuvent verser $69\alpha^2/800$ en gardant $3\alpha^2/200$ de gain si ce financement laisse la demande inchangée. La participation volontaire des firmes suppose que le profit garanti soit au moins égal au profit de fermeture.

## 3ème partie

On change de technologie tout en gardant la demande des premières parties. **Rappel de cours.** Pour un monopole, le prix, la recette marginale et le coût moyen sont trois grandeurs distinctes. Le coût marginal guide le choix de production et le coût moyen sert à vérifier la couverture de l'ensemble des coûts.

### Q3.1

> [!INDICATION]
> Comparer coût marginal et coût moyen. Pour mesurer l'intérêt de réunir la production dans une seule entreprise, comparer les coûts de produire un même total en une ou en deux unités.

#### Solution

Le coût marginal de la firme de type 2 est constant et vaut $\beta$. Son coût moyen est

$$CM_2(Q)=\beta+\frac{\gamma C}{Q}$$

Pour $C>0$, ce coût moyen décroît et tend vers $\beta$. À cette technologie, pour servir une quantité totale donnée, une firme unique supporte un seul coût fixe. Plusieurs firmes de type 2 supporteraient plusieurs coûts fixes pour le même coût variable total. **La technologie est donc celle d'un monopole naturel parmi les firmes de type 2 lorsque $C>0$.** Pour $C=0$, le coût moyen est constant.

Pour deux productions positives, le gain du regroupement dans une seule installation vaut $\gamma C$. On appelle **sous-additivité du coût** cette propriété. Pour comparer avec le type 1, il faut aussi tenir compte des coûts variables des deux technologies.

### Q3.2

> [!INDICATION]
> Calculer d'abord le prix et la quantité si la firme de type 2 est seule. Examiner ensuite la meilleure déviation d'une firme installée qui envisagerait de servir une partie de la demande.

> [!INDICATION]
> Préciser si la décision de produire oblige la firme installée à supporter un coût fixe qu'elle peut éviter en sortant.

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

Le revenu de déviation vaut $(p_{\mathrm M}-z)z$, car produire une quantité $z$ fait baisser le prix. Le seuil obtenu concerne le profil où la firme de type 2 est déjà seule. Si les firmes de type 1 couvraient initialement leurs coûts en Cournot, il faut aussi $C\le 3\alpha^2/50$. La compatibilité de cette dernière inégalité avec le seuil de non-retour impose notamment $\beta\le\alpha/5$.

On peut aussi tester une entrée face aux trois productions initiales maintenues. Le prix résiduel avant l'entrée est alors $p_{\mathrm K}$. Si $\beta<p_{\mathrm K}$, la quantité de déviation qui maximise la marge du type 2 vaut $(p_{\mathrm K}-\beta)/2$. L'entrée est strictement rentable face à ces quantités figées si

$$\gamma C<\frac{(p_{\mathrm K}-\beta)^2}{4}$$

Ces tests portent sur des profils différents. La trajectoire de sortie des entreprises déjà installées dépendrait de l'ordre des décisions, des engagements et des coûts évitables. La condition de maintien du monopole ne détermine pas cette trajectoire.

### Q3.3

> [!INDICATION]
> Évaluer la disposition totale à payer aux quantités de monopole et en soustraire les coûts de type 2. Comparer le résultat au surplus de Q1.3.

> [!INDICATION]
> Isoler l'effet des coûts fixes avant de vouloir exprimer la condition comme un seuil pour un paramètre.

#### Solution

Lorsque le monopole de type 2 produit et que les coûts fixes des firmes écartées sont évités, le surplus de la branche est $AQ-Q^2/2-\gamma C$. À $Q_{\mathrm M}$,

$$SC_{\mathrm M}=\frac{A^2}{8}$$

$$W_{\mathrm M}=\frac{3A^2}{8}-\gamma C$$

**Le monopole est socialement préférable au Cournot à trois firmes si et seulement si**

$$\boxed{(3-\gamma)C>\frac{9\alpha^2}{25}-\frac{3(\alpha-\beta)^2}{8}}$$

À l'égalité, les surplus sont identiques. Le terme en $C$ mesure l'économie de coûts fixes si $\gamma<3$, et le surcoût si $\gamma>3$. La comparaison des autres termes combine le coût variable de la nouvelle technologie et l'effet des quantités vendues sur le surplus. Si les $3C$ sont déjà irrécupérables dans les deux régimes, ils se compensent dans la comparaison et la fermeture des trois firmes ne permet plus de les économiser.

Le passage à un seul producteur peut augmenter le surplus même avec un prix plus élevé, si l'économie de coûts est suffisante.

> [!METHODE]
> Pour isoler un seuil de $C$, regarder le signe de $3-\gamma$ avant de diviser l'inégalité. Si $\gamma=3$, les dépenses fixes sont identiques et disparaissent entièrement de la comparaison.

### Q3.4

> [!INDICATION]
> Égaliser la disposition marginale à payer au coût marginal. Vérifier ensuite la rentabilité à ce prix et le surplus de l'activité par rapport à la fermeture.

#### Solution

Pour $A>0$, la tarification au coût marginal donne $p=\beta$ et $Q=A$. Elle maximise le surplus conditionnellement à la production et donne

$$W_{\mathrm{cm}}=\frac{A^2}{2}-\gamma C$$

Le coût fixe conduit au déficit $\gamma C$ au prix $\beta$. **La tarification concurrentielle est efficace si l'activité est socialement souhaitable et le déficit peut être financé.** Avec fermeture possible, il faut $\gamma C\le A^2/2$ pour retenir la production, avec indifférence à l'égalité. Pour $A\le 0$, l'optimum consiste à ne pas produire. Lorsque les deux régimes produisent, le passage du monopole privé au tarif marginal élimine une perte sèche de $A^2/8$.

Le gain marginal collectif d'une unité supplémentaire est $A-Q$. Intégrer ce gain de zéro à $A$ donne l'avantage brut de faire fonctionner l'installation, à comparer au coût fixe évitable.

### Q3.5

> [!INDICATION]
> Écrire l'objectif collectif du gestionnaire. Commencer par le cas où un transfert forfaitaire peut financer les coûts fixes.

> [!INDICATION]
> Si le tarif doit financer les coûts, exprimer la marge totale en fonction de la quantité. Lorsque deux quantités équilibrent le budget, comparer leurs surplus.

#### Solution

Un gestionnaire public qui maximise le surplus fixe le prix au coût marginal et finance le déficit par une dotation forfaitaire si les fonds peuvent être levés sans distorsion. Pour $A>0$ et $\gamma C\le A^2/2$, le prix est $\beta$, la quantité est $A$ et la dotation est $\gamma C$. L'entreprise équilibre ses comptes après dotation et le surplus est $W_{\mathrm{cm}}$. À surplus nul, la fermeture donne le même résultat. Elle est préférable si $A\le 0$ ou si, avec $A>0$, le coût fixe dépasse $A^2/2$.

Si le prix doit à lui seul couvrir les coûts, l'organisme public maximise le surplus sous une contrainte d'équilibre budgétaire. La recette nette du coût variable vaut $(A-Q)Q$. Pour $A>0$, sa valeur maximale est $A^2/4$. Une production autofinancée est donc possible si $\gamma C\le A^2/4$. Sur les quantités compatibles avec la couverture des coûts, le surplus est maximal à la plus grande, car il croît jusqu'à $A$.

$$\boxed{Q_{\mathrm B}=\frac{A+\sqrt{A^2-4\gamma C}}{2}}$$

$$\boxed{p_{\mathrm B}=\frac{\alpha+\beta-\sqrt{A^2-4\gamma C}}{2}}$$

Le profit est nul et le surplus vaut $Q_{\mathrm B}^2/2$. Pour $\gamma C>0$, ce prix est supérieur à $\beta$ et la perte par rapport au premier rang vaut $(A-Q_{\mathrm B})^2/2$. **L'autofinancement donne un optimum de second rang lorsqu'il est réalisable.** Si $A^2/4<\gamma C\le A^2/2$ avec $A>0$, la production au coût marginal peut se justifier socialement mais exige un financement extérieur.

Les quantités autofinancées sont comprises entre les deux racines de l'équation d'équilibre budgétaire. Le volume privé est le milieu de cet intervalle. Si le discriminant s'annule, le volume privé est le seul volume autofinancé.

> [!METHODE]
> Le gestionnaire autofinancé cherche le prix le plus bas compatible avec la couverture des coûts sur la demande. Un monopole privé choisit le prix qui maximise son profit. Les deux problèmes coïncident ici seulement à la limite où le profit maximal est nul.

## 4ème partie

La demande linéaire est remplacée par une utilité quasi linéaire. **Rappel de cours.** Lorsque le bien composite est consommé, une unité de revenu supplémentaire donne une unité d'utilité. La maximisation libre du consommateur et l'acceptation d'une offre indivisible reposent sur des ensembles de choix différents.

### Q4.1

> [!INDICATION]
> Comparer la disposition à payer pour une quantité donnée, puis calculer la valeur d'une unité supplémentaire de $Q$ en unités du numéraire.

#### Solution

Le paramètre $\theta$ augmente l'utilité de toute quantité positive du bien $Q$ à consommation de $X$ donnée. Il augmente aussi la disposition marginale à payer en unités du bien composite.

$$v'(q)=\frac{\theta}{2\sqrt q}$$

**Une valeur élevée de $\theta$ caractérise un goût plus marqué pour $Q$.**

Le taux marginal de substitution de $Q$ au bien composite vaut $v'(q)$ puisque l'utilité marginale de $X$ vaut un. L'aire sous ce taux entre zéro et $q$ donne la disposition totale à payer $\theta\sqrt q$.

### Q4.2

> [!INDICATION]
> Utiliser la saturation du budget pour éliminer $x$. Garder la borne sur $q$ induite par la condition $x\ge 0$.

> [!INDICATION]
> Comparer le point stationnaire du problème en une variable à la quantité maximale accessible.

#### Solution

Pour $p>0$, le consommateur maximise $\theta\sqrt q+x$ avec $q,x\ge 0$ sous la contrainte $pq+x\le R$. Comme l'utilité croît strictement en $x$, le budget est saturé. Le problème se ramène à

$$\max_{q\in[0,R/p]}\bigl(R+\theta\sqrt q-pq\bigr)$$

Le terme à maximiser est strictement concave pour $q>0$ et son point stationnaire est $\theta^2/(4p^2)$. Si ce point est au-delà de la quantité abordable, toute la dépense va à $Q$.

$$\boxed{q(p,R)=\min\left\{\frac{\theta^2}{4p^2},\frac{R}{p}\right\}}$$

$$\boxed{x(p,R)=\max\left\{0,R-\frac{\theta^2}{4p}\right\}}$$

Le bien composite est consommé en quantité positive si $R>\theta^2/(4p)$. À $p=0$, la consommation de $Q$ est sans borne et le problème n'a pas de maximum fini.

La dérivée de l'objectif réduit pour $q>0$ s'écrit

$$\frac{\theta}{2\sqrt q}-p$$

Elle est positive près de zéro et décroît strictement. Si la dérivée est positive jusqu'à la borne, atteindre cette borne maximise l'utilité. À la frontière des deux régimes, la borne et le point stationnaire coïncident.

> [!PIEGE]
> La quasi-linéarité élimine l'effet du revenu sur $q$ dans le régime intérieur. Lorsque $x=0$, la demande de $Q$ redevient sensible au revenu.

### Q4.3

> [!INDICATION]
> Reporter les demandes dans l'utilité dans chacun des deux régimes de revenu. Vérifier le raccord à la frontière.

#### Solution

Si $R\ge\theta^2/(4p)$, la substitution du point stationnaire et de la dépense résiduelle dans l'utilité donne

$$\boxed{V(p,R)=R+\frac{\theta^2}{4p}}$$

Si $R<\theta^2/(4p)$, on substitue $q=R/p$ et $x=0$.

$$\boxed{V(p,R)=\theta\sqrt{\frac{R}{p}}}$$

Les deux expressions coïncident au seuil.

Pour la branche intérieure, l'écart entre la valeur $\theta^2/(2p)$ et la dépense $\theta^2/(4p)$ s'ajoute à $R$. À la frontière de revenu, les deux branches donnent $\theta^2/(2p)$.

### Q4.4.1

> [!INDICATION]
> Pour une quantité fixée par le contrat, chercher le paiement total maximal compatible à la fois avec l'acceptation et le budget.

> [!INDICATION]
> Repérer la quantité à partir de laquelle le paiement cesse d'augmenter. Comparer ce point à celui qui égalise la valeur marginale du consommateur et le coût marginal.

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

**Rappel de cours.** La firme qui peut facturer la disposition totale à payer choisit la quantité de surplus maximal si le revenu le permet. Son prix unitaire moyen est ici le double de la valeur marginale à la quantité livrée.

En plafonnant le paiement au revenu, la firme atteint la participation saturée en ramenant la quantité à la plus petite qui justifie ce paiement. Elle doit connaître $\theta$ et pouvoir imposer ce lot.

### Q4.4.2

> [!INDICATION]
> Faire varier $\theta$ à revenu fixé. Dans chaque régime, regarder séparément ce que l'entreprise encaisse et ce qu'elle dépense pour produire.

#### Solution

À revenu donné, si le plafond ne lie pas, $\theta$ accroît la production et le prix du contrat. La marge sur coût variable est proportionnelle à $\theta^{4/3}$. Lorsque le plafond lie, le monopole reçoit $R$. La production $b$ baisse lorsque $\theta$ augmente et le coût variable baisse avec elle. **Le profit augmente dans les deux régimes.** Dans le premier, la hausse vient de la disposition à payer. Dans le second, elle vient de l'économie de coût procurée par une quantité moindre pour un même paiement.

Au passage d'un régime à l'autre, $\bar t_1$ atteint $R$ et les quantités candidates coïncident. Le profit se raccorde donc sans saut, bien que l'effet de $\theta$ sur la quantité change de signe.

### Q4.4.3

> [!INDICATION]
> Comparer le profit d'activité à celui de la fermeture. Utiliser la marge maximale calculée en Q4.4.1 et examiner sa borne quand le revenu plafonne le paiement.

#### Solution

Notons $M_1=t_1-q_1^2/2$ la marge du contrat sur coût variable. Avec un coût fixe évitable, **le monopole est viable si et seulement si $C\le M_1$**, au sens où il obtient au moins le profit de fermeture nul. Si le revenu suffit à payer le contrat non plafonné, cela équivaut à

$$\boxed{\theta\ge 2\left(\frac{2C}{3}\right)^{3/4}}$$

Si le plafond lie, la condition devient $C\le R-R^4/(2\theta^4)$. La marge croît avec $\theta$ et reste strictement inférieure à $R$. Un coût fixe $C\ge R$ ne peut donc pas être couvert. Si $C<R$, la marge tend vers $R$ et dépasse donc ce coût pour $\theta$ assez élevé.

Pour préciser le seuil en $\theta$ à revenu fixé, la marge au passage d'un régime à l'autre vaut $3R/4$. Si $0\le C\le 3R/4$, le seuil est donc celui de la branche non plafonnée donné ci-dessus. Si $3R/4<C<R$, le seuil se situe dans la branche plafonnée.

$$\theta_{\min}=\frac{R}{\bigl(2(R-C)\bigr)^{1/4}}$$

La marge est strictement croissante, ce qui écarte un second seuil. À son seuil, la firme est indifférente entre produire et fermer si elle peut éviter le coût fixe.

### Q4.4.4

> [!INDICATION]
> Écrire l'utilité dans les deux situations entre lesquelles le consommateur peut effectivement choisir.

> [!INDICATION]
> Appliquer aussi la fonction indirecte de Q4.3 au prix obtenu. Vérifier si la quantité qu'elle suppose est permise par le contrat.

#### Solution

Avec un contrat imposant $q$, les choix du consommateur sont l'acceptation, qui donne $R+\theta\sqrt q-pq$, et le refus, qui donne $R$. L'utilité indirecte correspondant à cet ensemble de choix est

$$V_{\mathrm{contrat}}(p,q,R)=R+\max\{0,\theta\sqrt q-pq\}$$

Le contrat optimal sature la participation, si bien que **l'utilité réalisée est $R$ pour tout $\theta$**, y compris lorsque le paiement utilise tout le revenu.

La fonction de Q4.3 correspond au libre choix de la quantité. Au prix $p_1$, ce choix donnerait $q(p_1,R)=q_1/4$, qui est abordable puisque son paiement est $t_1/4$. Il donne

$$V(p_1,R)=R+\frac{t_1}{4}$$

Ce bien-être hypothétique augmente avec $\theta$ avant l'atteinte du plafond et reste constant ensuite. La quantité $q_1/4$ ne fait pas partie des choix autorisés par le contrat.

> [!PIEGE]
> Substituer le prix du contrat dans l'utilité indirecte marshallienne sans vérifier l'ensemble des choix attribue au consommateur un panier qu'il ne peut pas acheter. L'utilité indirecte du contrat maximise sur le refus et sur l'offre complète.

### Q4.5.1

> [!INDICATION]
> Refaire le calcul sur le paiement total avec le nouveau coût variable. Repérer la nouvelle quantité intérieure, puis vérifier qu'elle est payable.

#### Solution

Avec $\beta=1$ et $\gamma=2$, le coût de type 2 est $q+2C$. Pour une quantité donnée, le paiement maximal reste $\min\{\theta\sqrt q,R\}$. Au-delà de $b$, le coût croît alors que le paiement plafonne. Sur $[0,b]$, la dérivée de $\theta\sqrt q-q$ s'annule en $\bar q_2=(\theta/2)^2$. Le contrat optimal conditionnel à l'activité donne

$$\boxed{q_2=\min\left\{\left(\frac{\theta}{2}\right)^2,b\right\}}$$

$$\boxed{p_2=\frac{\theta}{\sqrt{q_2}}}$$

$$t_2=\theta\sqrt{q_2}$$

$$\boxed{\pi_2=t_2-q_2-2C}$$

Le paiement du contrat sans plafond est $\bar t_2=\theta^2/2$. Pour $R\ge\bar t_2$, le prix est $2$ et le profit vaut $\theta^2/4-2C$. Pour $R<\bar t_2$, le prix est $\theta^2/R$ et le profit vaut $R-R^2/\theta^2-2C$.

La valeur marginale intérieure vaut $1$. Son double donne le prix unitaire, indépendant de $\theta$ tant que le plafond ne lie pas. Quand les deux contrats sont plafonnés, ils ont le même prix et la même quantité.

### Q4.5.2

> [!INDICATION]
> Évaluer l'utilité du contrat de type 2 avec les mêmes options que pour le type 1. Pour le libre choix, exprimer la différence d'utilité à l'aide des deux paiements.

#### Solution

Le contrat de type 2 sature également la participation. En reportant ses termes dans $V_{\mathrm{contrat}}$, **le consommateur obtient la même utilité $R$ qu'avec le type 1**. Au prix $p_2$ sous libre choix de quantité, le panier de Q4.3 donnerait $q_2/4$ et un gain d'utilité $t_2/4$.

$$V(p_2,R)-V(p_1,R)=\frac{t_2-t_1}{4}$$

Sans plafond de revenu, cette différence est positive si $\theta>2$, négative si $\theta<2$ et nulle à $\theta=2$. Avec le plafond, $t_j$ vaut $\min\{\bar t_j,R\}$ pour chaque type $j$. L'ordre faible est conservé et la différence s'annule si les deux paiements atteignent $R$. Cette comparaison au libre choix ne modifie pas l'indifférence entre les deux contrats imposés.

Le signe avant plafonnement se lit sur le rapport $\bar t_2/\bar t_1$, qui vaut $(\theta/2)^{2/3}$. Pour $\theta\ne 2$, l'écart de bien-être en libre choix est strict dès que $R$ dépasse le plus petit paiement non plafonné.

### Q4.6.1

> [!INDICATION]
> Isoler la marge sur coût variable dans chaque profit. Soustraire les deux expressions et identifier le surcoût fixe du type 2.

#### Solution

Notons $M_2=t_2-q_2$ la marge du type 2. En comparant les profits optimaux conditionnels à l'activité,

$$\pi_2-\pi_1=M_2-M_1-C$$

**Le type 2 gagne davantage si $C<M_2-M_1$**, les deux profits sont égaux au seuil et le type 1 gagne davantage au-dessus. Les marges se calculent avec les quantités plafonnées de Q4.4.1 et Q4.5.1 si le revenu lie. Lorsque les deux contrats non plafonnés sont abordables,

$$\boxed{M_2-M_1=\left(\frac{\theta}{2}\right)^2-\frac32\left(\frac{\theta}{2}\right)^{4/3}}$$

Cette différence n'est positive que pour $\theta>2(3/2)^{3/2}$. Si la fermeture est possible, chacun compare son profit d'activité à zéro. Deux firmes non rentables choisissent toutes deux de rester hors du marché.

Lorsque les deux contrats sont plafonnés, le paiement commun est $R$. L'écart des marges est la différence de coût variable à la quantité commune.

$$M_2-M_1=\frac{b^2}{2}-b$$

Lorsque seul l'un des contrats est plafonné, on applique la formule plafonnée à sa marge et la formule intérieure à l'autre.

### Q4.6.2

> [!INDICATION]
> Écrire les deux conditions de profit nul et noter combien de fois $C$ entre dans chaque coût total. Déterminer de quel côté des seuils le profit est positif.

#### Solution

Le coût fixe abaisse les profits. Par conséquent, **les seuils sont des valeurs maximales de $C$ compatibles avec la viabilité**. Ils valent

$$\boxed{C_1^{\max}=M_1}$$

$$\boxed{C_2^{\max}=\frac{M_2}{2}}$$

Le profit est strictement positif sous chaque seuil et nul au seuil. Sans plafond de revenu actif, les seuils sont

$$C_1^{\max}=\frac32\left(\frac{\theta}{2}\right)^{4/3}$$

$$C_2^{\max}=\frac{\theta^2}{8}$$

Si le revenu limite le paiement du type 1, son seuil est $R-R^4/(2\theta^4)$. S'il limite celui du type 2, le seuil de ce dernier est $(R-R^2/\theta^2)/2$.

Sans plafond de revenu actif, le rapport des seuils s'écrit

$$\frac{C_2^{\max}}{C_1^{\max}}=\frac{1}{3}\left(\frac{\theta}{2}\right)^{2/3}$$

Le seuil du type 2 est alors supérieur à celui du type 1 si $\theta>2\,3^{3/2}$. Entre les deux seuils, seule la technologie qui a le seuil le plus élevé est viable.

## Bilan

Reprendre les équilibres de concurrence et de Cournot en écrivant la dérivée du profit de la firme avant de tracer ou de calculer un surplus. Le surplus doit être calculé aux prix et quantités réalisés. Dans le cas des conjectures de chef de file, contrôler aussi si les quantités anticipées coïncident avec celles du marché.

Pour une politique publique, tenir ensemble trois calculs. Déterminer la quantité efficace, vérifier le profit qui en résulte pour les firmes et inscrire tous les transferts au budget public. En présence d'un coût fixe évitable, comparer aussi le surplus de l'activité à celui de la fermeture. La libre entrée et le meilleur effectif entier demandent deux tests distincts.

Pour traiter un contrat, partir de l'option de refus et formuler le paiement total avant le prix unitaire. Vérifier son accessibilité au revenu, puis utiliser la fonction indirecte définie sur les choix réellement permis. Ces étapes se transposent à un tarif binôme et à d'autres préférences quasi linéaires.
