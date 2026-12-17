# ENS Paris-Saclay Économie-gestion option 1 — Épreuve à option — dominante gestion 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/752133519c6ed22aed2eb2bea00b210c94a8e36e#diff-3c52b07b4a748c177a57196ab0673afc96eea225279e4460b4a54d7ea4da3944) |

## Présentation du sujet

Cette étude de cas de quatre heures autorise le plan comptable général et la calculatrice. Elle porte sur la Confiturerie du Ventoux, créée en 2018 par Julie Augier. L’atelier emploie trois salariés à temps plein et vend surtout à des hôtels, chambres d’hôtes et épiceries fines. Le titre remporté en 2023 grâce à la gamme prestige stimule la croissance. Le cas demande de vérifier ce que rapporte chaque gamme, puis de montrer comment l’entreprise peut utiliser ces informations pour accompagner son développement.

- **Dossier 1, gestion financière et comptable (10 points).** Les documents 1 à 3 servent à calculer les coûts complets par centres d’analyse, à valoriser les stocks et à établir le résultat. Les documents 2 à 5 permettent de reprendre l’étude par activités. La répartition réciproque en Q1 et la distinction entre production et ventes en Q3 et Q7 demandent le plus d’attention. Les Q2 et Q6 se prêtent à des tableaux courts. Les Q5, Q9 et Q10 évaluent l’interprétation des méthodes.
- **Dossier 2, management (10 points).** Les trois réponses articulent définitions, faits du cas, références et limites. Les documents 6 et 7 donnent des retours d’expérience d’un concurrent. Il faut en tirer des idées dont la pertinence est à discuter à l’échelle de Julie et de son équipe.

Une répartition possible est de consacrer dix minutes à la lecture et au repérage des données, cent dix minutes au dossier 1, cent dix minutes au dossier 2 et dix minutes à la relecture. Les montants calculés sont présentés à trois décimales. Les quotients exacts restent disponibles dans les calculs de valorisation et de répartition.

## Dossier 1 — Gestion financière et comptable (10 points)

## Partie 1 — Détermination du coût de revient (4,5 points)

**Rappel de cours.** Une charge directe s’affecte à un produit grâce à une mesure propre à ce produit. Une charge indirecte est d’abord regroupée dans un centre d’analyse. La répartition primaire ventile les charges entre tous les centres. La répartition secondaire transfère le coût des centres auxiliaires vers les centres principaux, qui imputent leurs charges aux produits à l’aide d’unités d’œuvre. Le coût de production sert ensuite à valoriser les stocks et les sorties de produits finis.

### Q1

> [!INDICATION]
> Tracez les flux entre les trois centres auxiliaires. Lesquels doivent être calculés ensemble avant de compléter le tableau ?

> [!INDICATION]
> Pour chaque centre qui reçoit une prestation, écrivez son total avant reversement à partir de sa charge primaire et de la fraction du coût de l’autre centre qu’il reçoit.

#### Solution

La logistique impute 10 % de son coût complet à l’administration, qui lui affecte 20 % de son propre coût complet. On note $L$ et $A$ les totaux de ces centres juste avant reversement.

$$
L = 18\,000 + 0{,}20A
$$

$$
A = 8\,000 + 0{,}10L
$$

La substitution de la seconde expression dans la première ajoute à 18 000 € le cinquième de 8 000 € et le cinquième du dixième de $L$. Après regroupement, on obtient l’équation suivante.

$$
0{,}98L = 19\,600
$$

La logistique répartit 20 000,000 € et l’administration 10 000,000 €. L’entretien reçoit zéro des autres centres et répartit ses 14 000,000 € de charges primaires. Dans chaque ligne du tableau, le signe négatif solde le centre qui fournit la prestation. Les montants positifs indiquent les bénéficiaires.

| Répartition en € | Logistique | Entretien | Administration | Production | Distribution | Total |
|---|---:|---:|---:|---:|---:|---:|
| Répartition primaire | 18 000,000 | 14 000,000 | 8 000,000 | 36 000,000 | 22 000,000 | 98 000,000 |
| Reversement de la logistique | −20 000,000 | 0,000 | 2 000,000 | 6 000,000 | 12 000,000 | 0,000 |
| Reversement de l’entretien | 0,000 | −14 000,000 | 0,000 | 11 200,000 | 2 800,000 | 0,000 |
| Reversement de l’administration | 2 000,000 | 0,000 | −10 000,000 | 4 000,000 | 4 000,000 | 0,000 |
| **Répartition secondaire** | **0,000** | **0,000** | **0,000** | **57 200,000** | **40 800,000** | **98 000,000** |
| Nature de l’unité d’œuvre | — | — | — | Pot produit | Pot vendu | — |
| Nombre d’unités d’œuvre (doc. 3) | — | — | — | 50 000 | 51 500 | — |
| **Coût de l’unité d’œuvre en €** | — | — | — | **1,144** | **0,792** | — |

On divise 57 200 € par 50 000 pots produits et 40 800 € par 51 500 pots vendus. L’écart entre les volumes s’explique par la vente de pots provenant du stock initial.

> [!METHODE]
> Contrôlez que chaque ligne de reversement somme à zéro, que les trois auxiliaires sont soldés et que les deux centres principaux totalisent le montant de départ.

### Q2

> [!INDICATION]
> Établissez la fiche de consommation d’un pot en kilogrammes de fruits et de sucre, en fraction d’heure et en nombre de bocaux. Repérez ensuite l’unité d’œuvre du centre à utiliser.

#### Solution

Un pot contient 0,200 kg de confiture. La teneur en fruits s’applique à cette masse et le sucre est le seul autre ingrédient. D’après le document 2, un pot classique mobilise un cinquantième d’heure et un pot prestige un vingt-cinquième d’heure. Une unité d’œuvre de production correspond à un pot, ce qui ajoute 1,144 € dans les deux cas.

| Poste par pot | Consommation classique | Coût classique en € | Consommation prestige | Coût prestige en € |
|---|---:|---:|---:|---:|
| Fruits à 12 €/kg | 0,130 kg | 1,560 | 0,170 kg | 2,040 |
| Sucre à 1,50 €/kg | 0,070 kg | 0,105 | 0,030 kg | 0,045 |
| Main-d’œuvre directe à 25 €/h | 0,020 h | 0,500 | 0,040 h | 1,000 |
| Bocal et étiquette | 1 ensemble | 0,450 | 1 ensemble | 0,450 |
| Coût direct de production | | 2,615 | | 3,535 |
| Charges indirectes de production | 1 unité d’œuvre | 1,144 | 1 unité d’œuvre | 1,144 |
| **Coût de production unitaire** | | **3,759** | | **4,679** |
| Coût de la production annuelle | 42 000 pots | 157 878,000 | 8 000 pots | 37 432,000 |

Le surcoût de production du prestige atteint 0,920 €/pot. Le fruit supplémentaire coûte 0,480 €, le sucre économisé baisse le coût de 0,060 € et le temps de travail supplémentaire ajoute 0,500 €. Le tableau révèle déjà l’importance du temps d’atelier dans l’écart entre les deux gammes.

> [!PIEGE]
> Le stock de produits finis se valorise au coût de production. Imputez le centre de distribution à l’étape du coût de revient des ventes.

### Q3

> [!INDICATION]
> Reconstituez par gamme le nombre de pots disponibles et le coût total correspondant avant toute sortie de stock.

> [!INDICATION]
> Utilisez le même coût unitaire pour valoriser les sorties et le stock restant. Ensuite, cherchez le volume qui sert de base aux frais du centre distribution.

#### Solution

Les unités disponibles en classique sont les 2 000 pots de début d’exercice et les 42 000 pots fabriqués. En prestige, il s’agit de 500 pots de début d’exercice et de 8 000 pots fabriqués. Le document 3 impose le CUMP. Les quantités servent de pondérations, ce qui donne plus de poids à la production de l’exercice qui constitue l’essentiel du disponible.

$$
\text{CUMP} = \frac{\text{valeur du stock initial}+\text{coût de la production}}{\text{quantité du stock initial}+\text{quantité produite}}
$$

$$
\text{CUMP classique} = \frac{2\,000\times 3{,}25+42\,000\times 3{,}759}{44\,000}
$$

$$
\text{CUMP prestige} = \frac{500\times 4{,}15+8\,000\times 4{,}679}{8\,500}
$$

Le coût de production des sorties est le produit des ventes en volume par le CUMP de la gamme. Le stock final est le solde des quantités et se valorise au même CUMP. La distribution suit les 51 500 pots vendus grâce à l’unité d’œuvre du document 1.

$$
\text{Distribution imputée à la gamme} = 40\,800\times\frac{\text{nombre de pots vendus de la gamme}}{51\,500}
$$

$$
\text{Coût de revient des ventes} = \text{coût de production des sorties} + \text{distribution imputée}
$$

Le chiffre d’affaires multiplie le nombre de pots vendus par le prix. Le résultat analytique retranche le coût de revient du chiffre d’affaires.

| Indicateur | Classique | Prestige | Total |
|---|---:|---:|---:|
| Stock initial en pots | 2 000 | 500 | 2 500 |
| Valeur du stock initial en € | 6 500,000 | 2 075,000 | 8 575,000 |
| Production annuelle en pots | 42 000 | 8 000 | 50 000 |
| Coût de la production annuelle en € | 157 878,000 | 37 432,000 | 195 310,000 |
| Disponible en pots | 44 000 | 8 500 | 52 500 |
| Valeur du disponible en € | 164 378,000 | 39 507,000 | 203 885,000 |
| CUMP en €/pot | 3,736 | 4,648 | — |
| Ventes en pots | 43 300 | 8 200 | 51 500 |
| Coût de production des ventes en € | 161 762,895 | 38 112,635 | 199 875,531 |
| Charges de distribution en € | 34 303,689 | 6 496,311 | 40 800,000 |
| Coût de revient des ventes en € | 196 066,585 | 44 608,946 | 240 675,531 |
| Coût de revient en €/pot vendu | 4,528 | 5,440 | — |
| Prix de vente en €/pot | 5,500 | 7,000 | — |
| Chiffre d’affaires en € | 238 150,000 | 57 400,000 | 295 550,000 |
| **Résultat analytique en €** | **42 083,415** | **12 791,054** | **54 874,469** |
| Résultat analytique en €/pot vendu | 0,972 | 1,560 | — |
| Stock final en pots | 700 | 300 | 1 000 |
| Valeur du stock final en € | 2 615,105 | 1 394,365 | 4 009,469 |

Le classique fournit le résultat total le plus élevé grâce à son volume. Sur chaque pot vendu et en proportion du chiffre d’affaires, le prestige paraît meilleur selon les centres d’analyse. Le résultat représente environ 17,7 % du chiffre d’affaires du classique et 22,3 % de celui du prestige.

> [!PIEGE]
> Réutiliser les coûts unitaires affichés à trois décimales peut créer des écarts significatifs à l’échelle du volume. En appliquant 0,792 € aux 51 500 pots vendus, on impute 40 788,000 € de distribution sur les 40 800,000 € à répartir. Si l’on arrondit aussi les deux CUMP avant de valoriser les sorties, on obtient 42 087,600 € et 12 792,000 € de résultats analytiques avant régularisation des écarts. Les tableaux conservent les quotients exacts et arrondissent chaque montant affiché, d’où un écart possible de 0,001 € sur la somme d’une ligne.

### Q4

> [!INDICATION]
> Retrouvez d’abord les charges de l’exercice à partir de la production et des charges indirectes du document 1. Puis déterminez la correction qui permet de rapprocher ces charges de l’activité vendue.

#### Solution

Le compte de résultat porte sur les charges de l’exercice. On retient les matières et emballages consommés, la MOD de l’année et les charges indirectes engagées. Les fruits consommés représentent 65 520,000 € dans le classique et 16 320,000 € dans le prestige. Pour le sucre, les montants sont 4 410,000 € et 360,000 €. Le bocal et son étiquette coûtent 0,450 € par pot pour 50 000 pots produits. Les heures de MOD totalisent 1 160 heures, rémunérées à 25 €/h, charges comprises.

La production stockée est la valeur du stock final diminuée de la valeur du stock initial. Le montant de −4 565,531 € traduit un déstockage. Une partie des ventes a donc absorbé des coûts de production engagés avant l’exercice.

$$
\text{Production stockée} = \text{valeur du stock final} - \text{valeur du stock initial}
$$

| Compte de résultat simplifié | Montant en € |
|---|---:|
| Ventes de produits finis | 295 550,000 |
| Production stockée | −4 565,531 |
| **Total des produits d’exploitation** | **290 984,469** |
| Fruits consommés | 81 840,000 |
| Sucre consommé | 4 770,000 |
| Bocaux et étiquettes consommés | 22 500,000 |
| Main-d’œuvre directe | 29 000,000 |
| Charges indirectes de l’exercice | 98 000,000 |
| **Total des charges d’exploitation** | **236 110,000** |
| **Résultat d’exploitation** | **54 874,469** |

Le rapprochement avec Q3 se lit dans l’identité suivante.

$$
\text{Coût de production des ventes} = \text{coût de production de l’exercice} - \text{production stockée}
$$

Les 195 310,000 € de coûts de production de la période, augmentés de 4 565,531 € de déstockage, donnent les 199 875,531 € de coûts de production des ventes. En retranchant ce montant et les 40 800,000 € de distribution du chiffre d’affaires, on retrouve **54 874,469 €** sur les opérations renseignées.

> [!METHODE]
> Deux contrôles se complètent. Le coût du disponible se répartit entre sorties et stock final. Le résultat d’ensemble se retrouve en additionnant les résultats de gamme lorsque toutes les charges sont réparties et les stocks valorisés de façon cohérente.

### Q5

> [!INDICATION]
> Choisissez une opération de production ou de distribution et cherchez ce qui déclenche sa réalisation. Vérifiez si l’unité d’œuvre du centre suit cette cause.

#### Solution

**Homogénéité.** Héritée des sections homogènes de l’industrie française de l’entre-deux-guerres, la méthode suppose qu’une même unité d’œuvre représente bien les ressources consommées par les différentes productions du centre. La cuisson, la préparation et le contrôle peuvent mobiliser des ressources différentes. Le pot produit est une clé simple, mais il efface ces écarts. Le prestige demande deux fois plus d’heures de main-d’œuvre directe par pot que le classique (doc. 2), alors que chaque pot reçoit 1,144 € de charges indirectes de production. L’égalité de la charge indirecte par pot peut ainsi entraîner un transfert de coûts vers le classique.

**Approximations et niveau d’activité.** La fiabilité du calcul repose sur la qualité des clés de répartition, en particulier pour les prestations auxiliaires. Un coût par pot vendu représente mal un traitement de commande qui mobilise du temps, quelle que soit la quantité livrée. En présence de charges fixes, une baisse d’activité fait aussi monter le coût unitaire moyen sans modifier le procédé. À procédé constant, cet écart reflète un changement de volume.

**Portée des décisions.** Le coût complet décrit les ressources imputées à un produit au niveau d’activité observé. Pour une commande ponctuelle, il faut examiner ce qui peut être produit avec la capacité disponible et quelles charges augmenteraient avec la commande. Pour un abandon de gamme, il faut également étudier la capacité réutilisable et les effets sur les autres ventes.

## Partie 2 — Choix d’une méthode de calcul des coûts (5,5 points)

**Rappel de cours.** Dans la méthode ABC (*Activity-Based Costing*), les activités consomment des ressources et les objets de coût, comme les produits ou les clients, consomment des activités. Un inducteur mesure cette consommation. Une activité peut être déclenchée par un pot, un lot, une commande ou une heure de travail. Le niveau d’observation importe lorsque les gammes diffèrent par leur taille de lot, leur cadence ou leur clientèle.

### Q6

> [!INDICATION]
> Parcourez le document 4 par inducteur. Repérez les activités qui partagent le même compteur et associez-leur le volume donné au document 5.

#### Solution

L’entretien, le contrôle qualité et le conditionnement sont imputés selon le nombre de lots fabriqués. L’administration des ventes et l’expédition sont imputées selon le nombre de commandes clients. L’approvisionnement correspond aux commandes fournisseurs et la préparation-cuisson aux heures de MOD. Les charges reprises sont celles du document 4, où elles sont déjà affectées aux activités.

$$
\text{Coût unitaire d’un inducteur} = \frac{\text{coût total des activités qui utilisent cet inducteur}}{\text{volume total de l’inducteur}}
$$

| Inducteur | Coûts des activités à réunir en € | Coût regroupé en € | Volume | **Coût par occurrence en €** |
|---|---|---:|---:|---:|
| Commande fournisseur | Approvisionnement (18 000) | 18 000,000 | 600 | **30,000** |
| Lot fabriqué | Entretien (14 000), contrôle qualité (8 000), conditionnement (7 000) | 29 000,000 | 290 | **100,000** |
| Commande client | Administration des ventes (8 000), expédition (15 000) | 23 000,000 | 1 150 | **20,000** |
| Heure de MOD | Préparation et cuisson (28 000) | 28 000,000 | 1 160 | **24,138** |
| **Total** | | **98 000,000** | | |

> [!PIEGE]
> Le taux ABC de la préparation-cuisson mesure ici une imputation de charges indirectes par heure de MOD. Le salaire chargé de 25 €/h du document 2 entre dans les charges directes. Les deux coûts ont des rôles distincts.

### Q7

> [!INDICATION]
> Reconstituez le nombre de commandes, de lots et d’heures imputables à chaque gamme. Deux ventilations viennent directement des pourcentages du document 5.

> [!INDICATION]
> Situez le coût demandé dans la chaîne des coûts. Pour approcher celui des ventes de l’exercice, repérez quelles activités doivent entrer dans la valorisation du stock et lesquelles sont rattachées à la commercialisation.

#### Solution

Le document 5 impute 75 % des commandes fournisseurs au classique et 25 % au prestige. Pour les commandes clients, les proportions sont de 65 % et 35 %. On applique la clé sans arrondir le nombre de commandes imputées. Une quote-part de 747,5 commandes peut figurer dans le calcul même si chaque commande réelle est entière.

Les 42 000 pots classiques nécessitent 210 lots de 200 pots et 840 heures à la cadence de 50 pots par heure. Les 8 000 pots prestige nécessitent 80 lots de 100 pots et 320 heures à 25 pots par heure. Les quantités de lots et d’heures des deux gammes retrouvent les totaux fournis par le document 5.

$$
\text{Imputation d’un groupe d’activités à une gamme} = \text{volume consommé par la gamme}\times\text{coût de l’inducteur}
$$

| Inducteur | Volume classique | Imputation classique en € | Volume prestige | Imputation prestige en € |
|---|---:|---:|---:|---:|
| Commande fournisseur | 450 | 13 500,000 | 150 | 4 500,000 |
| Lot fabriqué | 210 | 21 000,000 | 80 | 8 000,000 |
| Commande client | 747,5 | 14 950,000 | 402,5 | 8 050,000 |
| Heure de MOD | 840 | 20 275,862 | 320 | 7 724,138 |
| **Charges indirectes imputées** | | **69 725,862** | | **28 274,138** |

Pour comparer le coût complet moyen des gammes, on rapporte toutes les activités imputées à une gamme à son volume de production. Les coûts directs unitaires de 2,600 € et 3,550 € sont imposés par cette question.

$$
\text{Coût complet moyen par pot produit} = \text{coût direct unitaire donné} + \frac{\text{charges indirectes imputées à la gamme}}{\text{nombre de pots produits}}
$$

| En €/pot produit | Classique | Prestige |
|---|---:|---:|
| Coût direct de production retenu en Q7 | 2,600 | 3,550 |
| Charges indirectes de la gamme rapportées à la production | 1,660 | 3,534 |
| **Coût complet moyen ABC** | **4,260** | **7,084** |

Cette convention donne un coût moyen de gamme au volume de production de l’année. Pour étudier les ventes réalisées au cours de l’exercice, on calcule également un coût de revient ABC par pot vendu. Il faut distinguer, parmi les activités imputées à la gamme, celles qui valorisent le stock et celles qui sont affectées aux ventes.

- Les charges liées à la production regroupent l’approvisionnement, la préparation-cuisson, l’entretien et le contrôle qualité. Pour un lot, la part productive de l’inducteur est de 22 000 €/290 lots. Les charges de ces activités totalisent 68 000,000 € dans l’entreprise.
- Les charges hors production regroupent l’administration des ventes, l’expédition et le conditionnement, ce dernier étant rangé dans la distribution par le document 4. Le conditionnement représente 7 000 €/290 lots. Les charges de ces trois activités totalisent 30 000,000 €.

On calcule les coûts de production courants à partir des coûts directs donnés et des activités de production, puis on réintègre au CUMP les stocks initiaux aux valeurs fournies au document 3. Enfin, on répartit sur les pots vendus de chaque gamme les charges hors production que cette gamme a consommées.

| Sur la base des pots vendus | Classique | Prestige |
|---|---:|---:|
| Coût direct de la production annuelle en € | 109 200,000 | 28 400,000 |
| Charges indirectes de production en € | 49 706,897 | 18 293,103 |
| Coût de la production annuelle en € | 158 906,897 | 46 693,103 |
| Coût de production en €/pot produit | 3,783 | 5,837 |
| Valeur du stock initial en € | 6 500,000 | 2 075,000 |
| CUMP en €/pot | 3,759 | 5,737 |
| Charges hors production en € | 20 018,966 | 9 981,034 |
| Charges hors production en €/pot vendu | 0,462 | 1,217 |
| **Coût de revient ABC en €/pot vendu** | **4,222** | **6,955** |

> [!METHODE]
> Contrôlez d’abord les imputations totales par inducteur puis indiquez le dénominateur de chaque coût unitaire. Pour un coût des ventes au CUMP, rapportez les charges de production au stock disponible après reprise du stock initial et les charges commerciales aux ventes de la gamme.

### Q8

> [!INDICATION]
> Comparez la part du prestige dans la production à sa part dans chacun des inducteurs. Reliez les écarts au travail réellement effectué.

> [!INDICATION]
> Comparez les coûts calculés au prix et repérez ce que Julie peut modifier à court terme. Examinez aussi l’impact d’un ajustement sur le positionnement qui a fait connaître l’entreprise.

#### Solution

Le prestige représente 16 % des pots produits et environ 15,9 % des pots vendus. Il mobilise environ 27,6 % des lots et autant des heures de MOD. Il reçoit 25 % des commandes fournisseurs et 35 % des commandes clients. Dans les centres d’analyse, la quantité de pots détermine l’imputation dans chacun des deux centres principaux. En ABC, le prestige se voit attribuer environ 28,9 % des charges indirectes. La taille des lots, la fréquence des commandes par pot et la cadence de l’atelier rendent compte de cette différence.

| Prix diminué du coût calculé, en €/pot | Classique | Prestige |
|---|---:|---:|
| Centres d’analyse, sur les pots vendus | 0,972 | 1,560 |
| ABC, d’après le coût complet moyen rapporté à la production | 1,240 | −0,084 |
| ABC, sur les pots vendus avec CUMP | 1,278 | 0,045 |

Les deux lectures ABC conduisent au même classement des gammes et invitent à surveiller le prestige. Au volume actuel et avec les mêmes conditions d’activité, son prix de 7,000 € est inférieur de 0,084 € à son coût complet moyen rapporté aux pots produits. Sur les ventes de l’exercice, le stock initial, moins cher que la fabrication de l’année, contribue à laisser une marge de 0,045 €/pot. La comparaison des deux méthodes tient aussi compte des coûts directs donnés en Q7, qui diffèrent de ceux obtenus en Q2.

**Actions de Julie.** Un premier levier est le prix net. Julie peut tester la disposition à payer de ses clients premium en s’appuyant sur la teneur en fruits, le savoir-faire local et la distinction obtenue, puis suivre les réachats. Un deuxième porte sur le nombre d’inducteurs. Des commandes regroupées, un calendrier de livraisons ou des conditions adaptées aux petites expéditions peuvent réduire le coût par pot servi. Côté fabrication, une meilleure planification des séries peut limiter les changements et regrouper certains contrôles, sous réserve du niveau de qualité attendu et de l’approvisionnement en fruits mûrs.

Au prix de 7,000 € et au coût direct courant de 3,550 € retenu en Q7, chaque pot prestige laisse 3,450 € pour couvrir les charges indirectes. Cette somme ne mesure pas l’économie qu’entraînerait un arrêt, car une charge directe n’est pas nécessairement variable et une charge indirecte peut être évitable. Le prestige apporte une réputation dont peut bénéficier la gamme classique. En cas d’arrêt, il faut comparer le chiffre d’affaires perdu aux charges réellement évitées et au gain net d’une autre utilisation de la capacité libérée. Il faut aussi évaluer l’effet sur les ventes du classique. Si les heures de travail disponibles limitent la production, on compare les contributions des deux gammes par heure de MOD. **Le diagnostic ABC justifie de tester des conditions de prix, de commande et de fabrication avant une révision de l’offre.**

### Q9

> [!INDICATION]
> Reconstituez le trajet d’une même charge indirecte vers un pot avec les deux méthodes. Le traitement de l’expédition ou du contrôle qualité offre un point de départ.

#### Solution

| Critère | Centres d’analyse | Méthode à base d’activités |
|---|---|---|
| Premier regroupement des charges indirectes | Centres auxiliaires et principaux, avec transferts entre centres | Activités qui consomment les ressources |
| Mesure d’imputation | Unité d’œuvre du centre principal, ici essentiellement un volume de pots | Inducteur choisi pour chaque groupe d’activités, à l’échelle de l’unité, du lot ou de la commande |
| Objet de l’analyse | Coût du produit, avec lecture par centre | Coût du produit, avec lecture par processus et possibilité d’analyser une commande, un client ou un canal |
| Données nécessaires | Clés de ventilation et volumes d’unités d’œuvre | Cartographie des activités, mesure des inducteurs et de leur consommation par objet de coût |
| Limite pratique | Qualité de l’unité d’œuvre et homogénéité du centre | Validité des inducteurs, stabilité des consommations et effort de relevé |

Pour les centres, l’expédition est comprise dans le coût de distribution, imputé par pot vendu. En ABC, elle est réunie avec l’administration des ventes et imputée à la commande client. Une petite commande et une grande peuvent ainsi supporter le même coût moyen de traitement, si elles mobilisent des opérations comparables. Un inducteur par type de commande pourrait être justifié si l’entreprise observait des traitements très différents et disposait de relevés suffisants.

Les deux modèles conservent ici 98 000,000 € de coûts indirects. La modification de l’imputation change leur répartition entre coûts de gamme. **La pertinence de l’ABC dépend de la relation entre inducteur et activité.** Dans le cas présent, certaines consommations viennent de clés estimées, comme les pourcentages d’affectation des commandes au document 5. Il est donc utile de tester ces clés sur des commandes effectivement observées.

### Q10

> [!INDICATION]
> Comment utiliser les inducteurs pour améliorer les opérations actuelles ? Pour une nouvelle offre, partez du prix accepté par le client et de la marge souhaitée. Quelle contrainte en déduire sur les activités à prévoir ?

#### Solution

**Piloter les activités avec l’ABM (*Activity-Based Management*).** Le coût par activité sert à repérer les causes d’un coût et à choisir des actions d’amélioration. À l’échelle opérationnelle, Julie peut revoir les enchaînements de lots, suivre les temps de préparation et rechercher les doubles manipulations. Elle peut mesurer le temps gagné tout en suivant les écarts de qualité et de délai. À l’échelle stratégique, elle peut examiner la rentabilité des canaux et des profils de clients à partir de leur consommation de commandes et d’expéditions. Elle peut ainsi revoir les conditions pour les clients qui demandent beaucoup de petites livraisons.

**Concevoir une offre sous contrainte de coût avec la méthode des coûts cibles.** Dès la conception d’une offre, Julie déduit du prix de vente net accepté par le marché la marge unitaire qu’elle souhaite obtenir. La différence donne le coût maximal admissible. Si le coût estimé dépasse cette cible, l’ABC aide à repérer les activités sur lesquelles agir pour réduire l’écart. Par exemple, pour une offre destinée aux hôtels, Julie peut chiffrer l’effet d’un regroupement des commandes sur les frais de traitement et d’expédition. Elle vérifie alors que les ressources économisées suffisent à combler l’écart et que les clients acceptent le calendrier, tout en conservant la recette.

**Application complémentaire.** La budgétisation par les activités (ABB, *Activity-Based Budgeting*) traduit les choix retenus en besoins de ressources. La démarche part des volumes et du mix prévus. Après avoir tenu compte du stock initial et du stock final souhaité, on traduit la prévision de production en lots et en heures. On prévoit aussi les commandes et les expéditions selon le canal. On déduit enfin les besoins en capacité, en effectifs et en prestations. Si la part du prestige augmente, le budget doit anticiper des lots plus petits et davantage d’heures par pot. Le rapprochement avec la capacité disponible indique quand une ressource supplémentaire devient nécessaire.

> [!PIEGE]
> Utilisez le coût d’inducteur observé comme point de repère. Si la capacité s’ajuste par paliers, retirer quelques lots ne supprime pas automatiquement la part correspondante des charges fixes. Le budget doit chiffrer les ressources à engager au niveau d’activité prévu.

## Dossier 2 — Management (10 points)

Chaque question appelle une réponse argumentée propre au cas. Appuyez une proposition sur un fait précis, puis exposez ses effets attendus et une condition susceptible de les modifier. Le document 6 renseigne le rôle d’un contrôleur chez un concurrent. Le document 7 éclaire les choix de développement à l’export.

### Q11

> [!INDICATION]
> Repérez les informations que seuls les salariés peuvent fournir aujourd’hui et les décisions que Julie pourrait prendre avec ces informations.

> [!INDICATION]
> Pour les conséquences externes, suivez les relations de l’atelier avec ses fournisseurs et ses clients. Pour la motivation, demandez-vous quelles actions les salariés peuvent réellement maîtriser.

#### Solution

**Culture d’entreprise.** Selon Edgar Schein, la culture d’entreprise rassemble les convictions et les façons d’agir qu’un groupe a acquises en résolvant ses problèmes et qu’il transmet aux nouveaux venus. À la confiturerie, l’exigence de fruits mûrs et le soin apporté à la gamme primée illustrent la valeur accordée à la qualité artisanale. Le changement consiste à intégrer le coût et la marge aux critères partagés de décision tout en préservant cette exigence. En Q2, le travail manuel supplémentaire du prestige coûte 0,500 € par pot. L’équipe peut chercher à réduire les temps d’attente tout en conservant les gestes dont dépend la qualité.

**Définition et rôle.** Le contrôle de gestion aide les responsables à orienter l’emploi des ressources et à suivre la réalisation des objectifs. Robert N. Anthony distingue la planification stratégique, le contrôle de gestion et le contrôle opérationnel dans *Planning and Control Systems: A Framework for Analysis* (1965). Dans l’entreprise, Julie fixe l’objectif de croissance compatible avec la qualité artisanale. Le contrôleur traduit cet objectif en prévisions, indicateurs et analyses d’écarts. L’équipe de l’atelier signale les causes concrètes des variations de temps, de quantité ou de qualité. Le témoignage de Denis (doc. 6) montre cette transversalité. Il mentionne le budget, les tableaux de bord, l’analyse des coûts, un reporting mensuel et une mission de formation.

**Conséquences internes.** Mettre en commun les données par lot peut faire remonter plus tôt un problème de cadence, une perte de matière ou un décalage dans les livraisons. Les salariés peuvent acquérir des compétences, mieux situer leur contribution et proposer des améliorations. Le passage d’échanges informels à des relevés réguliers ajoute une charge de travail et modifie la répartition de l’information. Si le contrôleur fixe seul les chiffres ou les utilise comme une sanction, l’équipe peut percevoir une perte d’autonomie. Un objectif d’heures trop serré pourrait, par exemple, décourager l’enregistrement d’un contrôle utile ou favoriser un compromis sur la qualité.

**Conséquences externes.** Les personnes en contact avec les producteurs, le fournisseur de bocaux et les clients auront des arguments mieux documentés pour négocier prix, délais, volumes et conditions de livraison. Des engagements plus fiables renforcent la confiance des clients professionnels. Des exigences de lots ou de délais inflexibles peuvent aussi déstabiliser des partenaires. Par exemple, l’approvisionnement en fruits à pleine maturité peut dicter un calendrier particulier. Le dialogue avec les fournisseurs doit intégrer cette contrainte au calcul du coût.

**Incitations et apprentissage.** Julie présente d’abord les décisions que les nouvelles données aideront à prendre. L’équipe participe à la définition d’un relevé simple par lot et peut vérifier comment les données sont utilisées. La formation part d’un cas concret. Si le temps de préparation augmente, les salariés et le contrôleur vérifient ensemble la taille du lot et les difficultés techniques avant de convenir d’une action. Un retour régulier rend visibles les propositions retenues et leurs effets. La reconnaissance peut porter sur des résultats collectifs maîtrisables, en associant la maîtrise des coûts à la conformité des pots et à la fiabilité des livraisons.

Dans *Levers of Control* (1995), Robert Simons distingue notamment un usage diagnostique du suivi des objectifs et un usage interactif des informations pour discuter des incertitudes. Le premier aide Julie à repérer un écart. Dans le second, Julie et l’équipe réexaminent régulièrement une hypothèse stratégique. La croissance du prestige peut-elle préserver à la fois la qualité et la marge ? Pour en débattre, elles rapprochent les temps par lot, le taux de conformité et les prix que les clients acceptent de payer.

> [!METHODE]
> Reliez chaque conséquence à un acteur et à son comportement. Une réduction attendue des coûts reste une hypothèse tant que le mode de travail et les incitations qui pourraient la produire sont à préciser.

### Q12

> [!INDICATION]
> Distinguez les décisions à prendre, les données nécessaires et la façon dont elles remontent depuis l’atelier ou les ventes jusqu’à Julie.

> [!INDICATION]
> Choisissez des indicateurs capables de déclencher une décision sur la marge, la production, le service ou les compétences de l’équipe.

#### Solution

**Systèmes de gestion.** Un système de gestion organise les décisions par des règles, des échéances et des outils de prévision et de contrôle. Le budget des ventes estime les quantités et les prix nets par gamme, client ou canal. Le programme de fabrication tient compte du stock et de la capacité. Il détermine les besoins d’achats après prise en compte des matières en stock. Le budget de trésorerie part du solde initial, ajoute les encaissements prévus sur les ventes et retranche les décaissements, notamment les règlements aux fournisseurs et les salaires, à leurs dates prévues. Julie peut reprendre le rythme mensuel de suivi décrit par Denis (doc. 6) et réviser les prévisions lors d’un changement de commandes ou d’approvisionnement. L’analyse ABC complète le budget en reliant un coût élevé à la taille des lots, aux heures ou au nombre de commandes.

**Système d’information.** Le SI réunit les personnes, données, procédures et moyens techniques qui permettent de recueillir, traiter, conserver et diffuser l’information. Une référence commune de produit et un identifiant de lot permettent de suivre les matières reçues, leur consommation, les pots produits et les expéditions. Chaque facture est reliée à une commande et à un client. Le rapprochement des quantités saisies avec l’inventaire physique et des factures avec les règlements rend les chiffres de coûts, de stock et de marge plus fiables.

Un outil partagé de gestion commerciale et de production, relié à la comptabilité, peut suffire au démarrage. Un progiciel de gestion intégré (PGI) devient pertinent si le volume de commandes ou les flux entre outils justifient son coût et son temps de mise en place. Des règles de saisie, des droits d’accès par fonction et des sauvegardes sécurisent l’information. Julie peut désigner la personne qui valide chaque mesure, à une fréquence adaptée au rythme réel des décisions.

**Indicateurs et décisions.** La performance s’apprécie au regard des objectifs et des moyens engagés. L’efficacité mesure le degré d’atteinte des objectifs et l’efficience rapporte les résultats aux ressources mobilisées. Livrer toutes les commandes à temps répond à un objectif d’efficacité. Assurer le même service avec moins d’heures de préparation par commande améliore l’efficience. Le tableau de bord prospectif de Robert S. Kaplan et David P. Norton (*The Balanced Scorecard: Translating Strategy into Action*, 1996) offre quatre angles complémentaires. Dans la petite équipe, certains rôles peuvent être assumés par la même personne.

| Axe | Indicateur possible | Fréquence et responsable | Décision associée |
|---|---|---|---|
| Financier | Marge par gamme et par canal à partir des prix nets et des coûts suivis | Mensuelle, contrôleur | Étudier une remise élevée ou une hausse du coût d’une expédition |
| Financier | Encaissements à venir et factures échues | Hebdomadaire, Julie avec le contrôleur | Relancer un client ou revoir la date d’un engagement de dépenses |
| Client | Part des commandes livrées complètes et à la date convenue | Hebdomadaire, responsable du suivi des commandes | Ajuster la promesse de délai ou le planning de livraison |
| Processus internes | Taux de lots conformes et heures par lot | Relevé par lot et bilan mensuel, équipe de production | Rechercher une dérive de fabrication ou organiser autrement les séries |
| Apprentissage | Part de l’équipe formée aux relevés par lot | Au déploiement puis à échéance régulière, Julie | Accompagner une personne et simplifier une étape de saisie |

Le volume d’indicateurs doit rester compatible avec le temps d’une petite équipe. Par exemple, une baisse de marge associée à un taux de service stable ne s’interprète pas de la même façon si les remises augmentent ou si les expéditions sont de plus en plus fragmentées.

**Usage possible de l’IA générative.** En 2023, Shakked Noy et Whitney Zhang ont observé, pour certaines tâches de rédaction professionnelle, que l’assistance d’une IA générative réduisait le temps de travail et améliorait en moyenne la qualité des textes. Ce résultat ne garantit pas l’exactitude d’un commentaire financier. Le contrôleur peut tester la rédaction d’une première synthèse mensuelle à partir d’indicateurs agrégés et anonymisés. Il vérifie les chiffres dans le système d’information et les causes proposées auprès de l’atelier. Pour juger du gain réel, il compare le temps total, vérifications comprises, et le nombre d’erreurs avec et sans assistance.

**Un tableau de bord est exploitable lorsqu’on peut remonter du chiffre à une cause et attribuer l’action qui suit.**

### Q13

> [!INDICATION]
> Relevez les ressources distinctives de la confiturerie et les contraintes qui risquent de s’aggraver lorsque les volumes ou les distances augmentent.

> [!INDICATION]
> Décomposez la décision en trois questions. Quels marchés comparer ? Quel partenaire ou canal choisir ? Comment rendre l’offre attractive tout en vérifiant la marge sur les commandes ?

#### Solution

**Diagnostic et sélection du marché.** Julie s’appuie sur sa formation de cuisinière, son ancrage dans le Vaucluse, ses liens avec les producteurs de fruits, la teneur en fruits de ses gammes et son titre de meilleur confiturier de France remporté en 2023. Ce sont des preuves à valoriser auprès de l’acheteur professionnel. Les contraintes tiennent à la taille de l’équipe, au temps de fabrication du prestige, aux fruits récoltés à maturité et aux coûts d’envoi de pots en verre. La clientèle actuelle est professionnelle et achète en quantité. Un marché étranger peut prolonger cette logique si les importateurs desservent des hôtels, des épiceries fines ou des distributeurs de cadeaux gastronomiques. Julie peut comparer les pays d’après l’accès à ces canaux, les prix pratiqués, la concurrence, le coût et la fiabilité des livraisons, les exigences d’étiquetage et de traçabilité, ainsi que le risque de change ou de paiement. Un marché de proximité peut convenir à un pilote si le diagnostic y confirme une demande et une marge suffisantes.

**Positionnement.** Une différenciation ciblée, au sens de Michael Porter (*Competitive Strategy*, 1980), valorise la recette, le terroir et la qualité auprès d’une clientèle haut de gamme. Au sens d’Igor Ansoff (*Strategies for Diversification*, 1957), proposer les gammes actuelles sur un nouveau marché correspond au développement de marché. Le prestige peut ouvrir des portes si le prix et les volumes de commande couvrent les ressources mobilisées. La gamme classique permet d’élargir l’offre auprès des mêmes acheteurs. Le document 7 illustre le rôle de l’origine, du conditionnement et de la pédagogie commerciale pour Coconfiture. Les points d’appui de Julie sont le Ventoux et ses propres recettes. Les 40 % d’export annoncés par Coconfiture concernent le périmètre de ses ventes B2B mentionné dans le témoignage.

**Usages culturels.** L’idée du pot à offrir, évoquée par Coconfiture (doc. 7), constitue une hypothèse à tester sur le marché visé. Lors de dégustations avec des acheteurs locaux, Julie peut comparer l’accueil des deux teneurs en fruits, vérifier ce qu’évoque le Ventoux et identifier les occasions de consommation. Selon les réponses, elle pourra proposer un coffret aux épiceries fines ou privilégier une offre de réassort régulier pour les petits déjeuners des hôtels.

**Choix du mode d’entrée.** Un intermédiaire export en France qui achète et revend simplifie les premières opérations et donne à Julie moins de visibilité sur le marché final. En vendant directement à un importateur-distributeur étranger, Julie peut négocier le positionnement, les retours sur les ventes et la présentation de la marque. Elle doit organiser la relation commerciale et les responsabilités logistiques. Une implantation à l’étranger exige un engagement plus lourd, qui se discute après validation des débouchés. Le document 7 souligne le rôle d’un partenaire logistique et d’un cahier des charges distributeur. Celui-ci peut préciser les points de vente visés, les territoires, les conditions commerciales, les minimums de commande, les responsabilités de transport et le partage des données de vente.

**Politique commerciale.** Julie peut conserver les recettes et adapter certains éléments du conditionnement, notamment l’étiquette et la protection des pots. Le prix de vente net pour l’atelier intègre les remises et doit être comparé au coût de fabrication, à la préparation des commandes et aux coûts de transport, d’assurance ou de formalités supportés selon la vente. Les marges des intermédiaires influent sur le prix final accepté sur le marché. La distribution peut s’appuyer sur un réseau spécialisé et sur l’hôtellerie haut de gamme. Des salons, dégustations et échantillons aident les acheteurs à comprendre l’écart de prix avec une confiture ordinaire. Coconfiture cite le Fancy Food Show et Maison & Objet comme lieux de rencontre (doc. 7). Le choix d’un salon doit correspondre à la cible et permettre un suivi des contacts.

**Financement des premières commandes.** Julie peut chiffrer, dans le budget de trésorerie de la Q12, les achats, les salaires et le transport à régler avant l’encaissement des ventes. Un délai de paiement accordé à l’importateur augmente le besoin en fonds de roulement. Julie peut négocier un acompte ou limiter la taille de la première livraison si la trésorerie disponible ne permet pas de financer ce délai. Elle doit aussi vérifier que la taille retenue maintient un coût de transport par pot compatible avec la marge visée.

**Décision après le pilote.** Julie peut comparer la marge par commande export après coûts spécifiques, le taux de réachat, les délais d’encaissement, les défauts de livraison et la consommation d’heures de l’atelier. Une hausse du chiffre d’affaires qui multiplie les petites commandes peut mobiliser beaucoup de ressources. Le suivi du marché français donne en parallèle un point de contrôle sur les délais et la qualité de service dus aux clients actuels. **L’export par étapes préserve une capacité d’ajustement pendant que Julie vérifie la rentabilité et l’adéquation du distributeur au positionnement.**

> [!PIEGE]
> Le témoignage d’un concurrent confirme qu’une voie est possible dans son cas. Pour choisir un pays, ramenez les exemples de destinations ou de salons aux capacités, aux coûts et à l’histoire de la Confiturerie du Ventoux.

## Bilan

- **Reprendre une étude de coûts.** Repérer les prestations réciproques, solder les centres auxiliaires puis vérifier les volumes de chaque unité d’œuvre. Calculer le coût de production sur les pots fabriqués, valoriser les sorties et le stock final par le CUMP, et répartir la distribution sur les pots vendus.
- **Comparer les méthodes à périmètre explicite.** Un volume de lots, de commandes ou d’heures apporte une information que le nombre de pots peut masquer. Préciser le volume de référence et les coûts directs retenus avant de comparer les marges. Revoir la distinction entre coût complet, charges évitables et capacité disponible.
- **Argumenter en management.** Formuler une décision applicable, indiquer qui agit avec quelles informations et relier la proposition à un fait du dossier. Examiner ensuite une condition de réussite ou un effet indésirable. Le raisonnement vaut pour l’adoption d’une culture financière, pour le choix des outils de pilotage et pour une première opération à l’export.
