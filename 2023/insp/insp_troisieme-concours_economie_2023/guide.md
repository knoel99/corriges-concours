# INSP Troisième concours — Économie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Le dossier permet de construire une **note d’analyse économique sur les prêts garantis par l’État**. Les pièces lisibles suivent le même crédit du point de vue de trois acteurs : l’entreprise reçoit des liquidités mais contracte une dette ; la banque prête et conserve une fraction du risque ; l’État perçoit une prime et pourra être appelé en garantie. Le plan proposé est un plan possible. La commande exacte, le destinataire, la durée et une éventuelle limite de longueur ne sont pas lisibles.

La difficulté tient aux changements de champ et de date. Un bilan d’entreprise en 2020, une cotation à fin 2021, une projection budgétaire de janvier 2022 et une défaillance recensée en mars 2023 ne décrivent pas le même événement. Au brouillon, réserver le premier quart du temps disponible à un relevé en quatre colonnes : **source, date, population, grandeur mesurée**. Deux vérifications sont particulièrement rentables avant de rédiger : refaire la comparaison des défaillances avec 2019 et retrouver le signe du solde pour l’État.

## Analyse du dossier

### Direction générale du Trésor — *Trésor-Éco*, n° 303, mars 2022, p. 1 du dossier

> [!INDICATION]
> Placez-vous au bilan de l’entreprise le jour où la banque crédite son compte. Quelles lignes changent ? Qu’advient-il de chacune lorsque l’entreprise règle une facture ?

> [!INDICATION]
> Sur le graphique des variations, comparez les deux coordonnées d’un même point. Demandez-vous ensuite ce que les enquêtes d’utilisation du prêt ajoutent à cette lecture comptable.

#### Solution

Le Trésor documente d’abord la **rapidité de distribution** : à fin 2021, 145 Md€ de prêts ont été octroyés à plus de 700 000 entreprises, avec une forte concentration au début de la crise. Les petites entreprises et les secteurs les plus affectés ont particulièrement bénéficié du dispositif. Cela ne signifie pas que les emprunteurs les plus fragiles *avant* le choc aient été les principaux utilisateurs : une fermeture interrompt aussi les encaissements d’une entreprise jusque-là saine.

Si $D$ désigne la dette financière et $L$ les liquidités, la lecture à périmètre comparable repose sur la relation :

$$
\Delta(D-L)=\Delta D-\Delta L
$$

Le graphique porte sur 433 000 bénéficiaires dont les bilans sont disponibles en 2018, 2019 et 2020. Les variations sont exprimées en points de bilan sur un an. Sur la diagonale, la variation des liquidités compense celle des dettes ; au-dessus, l’endettement net diminue ; en dessous, il augmente. Le commentaire fait état d’une dette nette assez stable dans l’ensemble, non d’une absence de hausse de la dette brute. Les enquêtes donnent un sens à cette observation : nombre de bénéficiaires ont peu utilisé le crédit et l’ont conservé par précaution.

> [!METHODE]
> Distinguer l’écriture initiale de l’usage ultérieur des fonds. Une encaisse non dépensée peut avoir une valeur d’assurance. À l’inverse, une encaisse consommée pour couvrir des pertes laisse une dette à servir sans avoir, par elle-même, reconstitué la rentabilité.

### Extrait sur les cotations et le compte général de l’État — p. 12 à 14

> [!INDICATION]
> Pour chaque pourcentage, écrivez le dénominateur : compte-t-on des entreprises ou additionne-t-on les montants de leurs prêts ?

> [!INDICATION]
> Cherchez les deux corrections à apporter au principal initial pour passer au montant encore garanti à une date donnée.

#### Solution

Les « autres cotations » concernent **plus des trois quarts des bénéficiaires, mais 25 % des montants** : le prêt moyen de ce groupe est donc inférieur à la moyenne de l’ensemble. La cotation à dire d’expert décrite dans le dossier apprécie la trajectoire à un horizon de un à trois ans pour les entreprises dont le chiffre d’affaires atteint au moins 750 000 €. La cote 0 peut notamment correspondre à une absence de documentation comptable analysée sans information défavorable. On ne peut pas assimiler tout le groupe des « autres cotations » à des entreprises en difficulté.

En montant, 40 % des prêts relèvent des cotes de 3++ à 4 et plus de 30 % de la plage de 5+ à P. L’information est utile pour repérer les risques à examiner en priorité, pas pour convertir les montants mal cotés en pertes certaines.

Pour chaque prêt, l’exposition du garant dépend du **capital restant dû**, non du capital d’origine, et de la **quotité garantie**, non d’une couverture uniforme de 100 %. En notant $E_{i,t}$ l’encours restant du prêt $i$ à la date $t$ et $q_i$ sa quotité, le principe du calcul est :

$$
G_t=\sum_i q_i E_{i,t}
$$

À fin 2021, le dossier donne 97 Md€ de garantie, répartis entre 93 Md€ d’engagement hors bilan et 4,0 Md€ de provision. La provision traduit la prise en compte comptable d’un risque de perte ; il ne faut ni l’ajouter aux 97 Md€, ni la présenter comme une indemnité déjà versée. Quant aux graphiques sur l’endettement en France, en zone euro et par secteur, une comparaison demanderait de vérifier les dénominateurs des ratios, les dates et la place de la trésorerie. Leurs tracés ne permettent pas ici de chiffrer ces écarts.

### Banque de France — *Les défaillances d’entreprises*, Stat Info, mars 2023, p. 15 et 16

> [!INDICATION]
> Lire la note sous le tableau A avant la ligne « Ensemble ». À quelle période correspond chacune des trois colonnes de niveaux ?

> [!INDICATION]
> Chercher un secteur où le jugement change avec la base de comparaison, puis une classe de taille pour laquelle un fort pourcentage porte sur peu d’unités.

#### Solution

Il s’agit de **nombres d’unités légales en défaillance**, en données brutes. La référence de 2019 est l’année civile. Les deux colonnes de mars sont des cumuls sur douze mois s’achevant respectivement en mars 2022 et en mars 2023 ; le dernier est provisoire. Pour un niveau final $N$ et une base $B$, l’écart en pourcentage vaut $100(N-B)/B$.

| Champ | 2019 | À mars 2022 | À mars 2023 | Écart sur un an | Écart à 2019 |
|---|---:|---:|---:|---:|---:|
| Ensemble | 51 145 | 30 285 | 45 120 | +49,0 % | −11,8 % |
| Hébergement et restauration | 6 840 | 3 231 | 6 104 | +88,9 % | −10,8 % |
| Information et communication | 1 277 | 925 | 1 323 | +43,0 % | +3,6 % |
| Microentreprises et taille indéterminée | 48 747 | 28 473 | 41 736 | +46,6 % | −14,4 % |
| Petites entreprises | 650 | 509 | 952 | +87,0 % | +46,5 % |
| ETI et grandes entreprises | 26 | 22 | 39 | +77,3 % | +50,0 % |

La variation nationale correspond à **14 835 défaillances de plus** que sur les douze mois achevés en mars 2022, mais à **6 025 de moins** qu’en 2019. Le rebond est donc net sans que le total ait dépassé son niveau d’avant-crise. Cette conclusion nationale ne vaut pas pour chaque secteur. Elle dépend aussi du poids de la première classe de taille : les microentreprises et unités de taille indéterminée comptent à elles seules pour 41 736 des 45 120 défaillances. À l’autre extrême, la hausse de 50 % des ETI et grandes entreprises par rapport à 2019 correspond au passage de 26 à 39 unités.

> [!METHODE]
> Pour apprécier le risque des PGE, il faudrait isoler les bénéficiaires, connaître les encours concernés et distinguer incident de remboursement et défaillance de l’entreprise. Pour évaluer l’effet *causal* du dispositif, il faudrait en outre comparer les trajectoires à celles d’entreprises comparables par l’activité, la taille et la situation avant la crise. Le tableau agrégé ne fournit ni ce croisement ni ce contrefactuel.

### Cour des comptes — *Les prêts garantis par l’État*, juillet 2022, p. 17 à 19 du dossier

> [!INDICATION]
> Une hausse des prêts garantis est-elle nécessairement une hausse de même ampleur du crédit total ? Rechercher dans le commentaire ce qui arrive aux prêts ordinaires après le premier afflux de PGE.

> [!INDICATION]
> Pour lire le tableau budgétaire, adopter le point de vue de l’État. Attribuer un signe à la prime, à l’avance sur indemnisation et à la régularisation finale avant de faire la somme.

#### Solution

La Cour retient **137 Md€ distribués** à fin 2021 et rappelle l’enveloppe initiale de **300 Md€**. Son observation porte notamment sur le **crédit additionnel**, celui qui n’aurait pas été obtenu autrement. Au deuxième trimestre 2020, une partie des PGE semble avoir remplacé des concours ordinaires ; ces derniers se redressent ensuite et contribuent eux aussi au soutien de la trésorerie. Il n’y a pas contradiction avec le Trésor : un remplacement partiel sur un trimestre peut rester limité sur une année. Les 137 Md€ de la Cour et les 145 Md€ du Trésor doivent rester attribués à leurs sources ; l’extrait ne fournit pas le rapprochement des séries.

En Espagne, selon la Cour, les subventions auraient mieux préservé l’excédent brut d’exploitation et les crédits ordinaires diminuent pendant plusieurs trimestres : le remplacement de ces crédits par des prêts garantis y apparaît plus marqué. En Italie, la distribution plus étalée s’accompagne d’un effet de substitution plus progressif et d’un soutien au financement des pertes d’exploitation sur les deux vagues. La comparaison porte donc sur **la nature et le calendrier du financement**, pas sur un classement chiffré de l’efficacité des pays.

Pour le budget, les banques avancent la prime à l’État ; les emprunteurs la leur remboursent au fil de l’amortissement. Les indemnisations suivent un autre calendrier. Cela explique que, dans le tableau, l’effet sur le solde soit positif en 2020 et en 2021 sans que le dispositif soit bénéficiaire sur toute sa durée. La relation à employer est :

$$
\text{Effet sur le solde}=\text{primes}+\text{solde sur pertes finales}-\text{avances sur indemnisation}
$$

Avec 3 225 M€ de primes, 372 M€ de solde sur pertes finales et 5 021 M€ d’avances, on trouve **−1 424 M€ pour le solde**, donc **+1 424 M€ de coût net**. Rapporté aux 150 Md€ d’encours retenus dans le scénario, le coût projeté est voisin de 0,95 %. Ce rapport n’est ni une probabilité de défaut ni le taux de pertes brutes dont la valeur manque p. 1. La projection de janvier 2022, revue à la baisse par rapport aux 2,5 Md€ du projet de loi de finances pour 2022, précède le choc de la guerre en Ukraine.

## Problématique

> [!INDICATION]
> Distinguer ce qui justifiait de prêter rapidement en 2020 de ce qui justifierait d’accorder du temps supplémentaire à un emprunteur au moment du remboursement.

#### Solution

**Comment passer d’une garantie de crise, destinée à préserver la liquidité des entreprises, à une gestion des remboursements qui protège les entreprises viables et maîtrise le risque pour l’État ?** Cette formulation oblige à examiner le résultat du prêt pour l’entreprise avant d’aborder le coût pour le garant. Elle évite de juger le dispositif soit sur le seul volume distribué, soit sur les seuls appels en garantie. Une variante consiste à demander : **dans quels cas un délai de paiement protège-t-il la valeur de l’entreprise et dans quels cas ne fait-il que différer la constatation d’une perte ?**

## Plan détaillé

Le plan suit les décisions à prendre : ouvrir le crédit pendant le choc, apprécier la capacité de remboursement à la reprise, puis gérer les dossiers et l’exposition publique. Chaque étape demande de confronter deux pièces plutôt que de résumer les documents successivement.

| Point à établir | Premier éclairage | Vérification ou réserve |
|---|---|---|
| Utilité du financement d’urgence | Trésor : diffusion rapide et constitution de liquidités | Cour : une partie des crédits ordinaires aurait existé sans garantie |
| Risque à la sortie | Enquête et cotations : situations hétérogènes des emprunteurs | Banque de France : rebond des défaillances, mais sur un champ plus large |
| Coût et décision | Compte général de l’État : exposition résiduelle et provision | Tableau budgétaire : calendrier des primes, des appels et des régularisations |

### Partie I — La garantie a soutenu la trésorerie sans créer autant de crédit supplémentaire que de prêts octroyés

> [!INDICATION]
> Expliquer pourquoi la banque pourrait refuser un prêt à une entreprise habituellement rentable. Puis préciser qui avance l’argent, qui doit le rendre et qui supporte la perte éventuelle.

#### Solution

- **I.1 — Justifier l’intervention par le décalage des paiements.** La fermeture ou la chute des commandes interrompt les encaissements avant de faire disparaître les charges. Si les prêteurs se retirent simultanément, une difficulté temporaire peut entraîner des impayés chez les fournisseurs et la disparition d’activités viables. La garantie partielle réduit le risque qui freine le crédit sans décharger la banque de tout risque. Les chiffres du Trésor documentent la rapidité et l’étendue de la réponse.
- **I.2 — Qualifier le bénéfice obtenu.** Le PGE a pu financer une dépense, constituer une réserve ou se substituer à un crédit ordinaire. Une réserve peut sécuriser la poursuite de l’activité même si elle reste inutilisée. Une substitution, en revanche, interdit de prendre tout le principal du PGE pour un apport supplémentaire de financement. La lecture conjointe des bilans du Trésor et des flux étudiés par la Cour permet de défendre ces deux propositions.
- *Transition* : la liquidité obtenue est observable à l’octroi ; la capacité à rembourser ne se révélera que lorsque l’entreprise devra mobiliser sa réserve ou ses recettes futures.

### Partie II — Le redressement des défaillances appelle un diagnostic par entreprise

> [!INDICATION]
> Comparer deux emprunteurs dont le PGE restant dû serait identique, mais dont l’un aurait conservé les fonds et l’autre les aurait employés pour absorber des pertes.

> [!INDICATION]
> Avant d’interpréter le chiffre de mars 2023, demander si la statistique comporte une variable indiquant la souscription d’un PGE.

#### Solution

- **II.1 — Passer de la dette inscrite au bilan à la capacité de paiement.** Le diagnostic doit rapprocher l’encaisse disponible, les fonds que l’exploitation peut dégager et les échéances de *toutes* les dettes. Une entreprise peut avoir un carnet de commandes et manquer d’argent à la prochaine échéance ; à l’inverse, une encaisse encore confortable peut masquer des pertes récurrentes. L’enquête sur les difficultés attendues et les cotations sont des signaux complémentaires, pas des verdicts.
- **II.2 — Expliquer le rebond sans lui attribuer une cause non mesurée.** La double comparaison de mars 2023 avec mars 2022 et avec 2019 écarte deux erreurs : nier la hausse parce que le niveau national reste inférieur à 2019, ou diagnostiquer une vague générale de défauts sur PGE parce que le glissement annuel est élevé. L’hébergement-restauration illustre l’effet de base ; les petites entreprises au sens de la statistique par taille illustrent un dépassement effectif du niveau de 2019.
- *Transition* : ces statistiques indiquent où renforcer l’examen des dossiers. Elles ne suffisent pas pour choisir lesquels rééchelonner, ni pour évaluer les sommes que l’État devra verser.

### Partie III — Adapter les échéanciers au cas par cas et actualiser le coût de la garantie

> [!INDICATION]
> Tester l’effet d’un délai sur le plan de trésorerie : l’entreprise peut-elle payer au terme du nouvel échéancier, ou le problème subsiste-t-il quel que soit le calendrier ?

> [!INDICATION]
> Du côté de l’État, chercher ce qui fait varier la perte pour un nombre de défauts donné. Quels éléments observer en plus du nombre d’entreprises en difficulté ?

#### Solution

- **III.1 — Subordonner l’aménagement à un diagnostic de viabilité.** Si la trésorerie permet de payer sans compromettre l’exploitation, maintenir le remboursement. Si les fonds futurs suffisent mais arrivent trop tard, examiner avec la banque un rééchelonnement avant l’incident. La Cour rappelle que la durée totale peut atteindre dix ans en redressement judiciaire ou après accord du médiateur du crédit : il ne s’agit pas de dix années *supplémentaires*, ni d’un droit général au report. Si l’exploitation ne permet pas de faire face au passif même réaménagé, examiner la restructuration ou la procédure adaptée. Accorder seulement un nouveau prêt alourdirait alors la dette.
- **III.2 — Organiser un suivi utilisable pour la décision budgétaire.** Distinguer, par secteur, taille et année d’octroi, le capital amorti, le capital encore garanti, les retards, les rééchelonnements et les appels effectifs. Rapprocher ensuite les indemnités des récupérations et des primes. Une dégradation des marges peut à la fois multiplier les incidents et réduire les sommes récupérables ; le scénario de coût doit pouvoir être révisé dans ce cas. Ce suivi est une proposition de gestion, non une nouvelle prévision chiffrée.

## Pièges à éviter

> [!PIEGE]
> **Donner à une garantie la nature d’une subvention.** La quotité de 90 % au maximum concerne la couverture du prêteur, non une remise de 90 % au débiteur. Symétriquement, l’enveloppe de 300 Md€ ne correspond pas à une dépense de 300 Md€.

> [!PIEGE]
> **Changer de dénominateur en cours de phrase.** Une part des bénéficiaires, une part des montants prêtés, une hausse du nombre de procédures et une perte nette rapportée à un encours peuvent toutes s’écrire en pourcentage. Aucune ne se substitue aux trois autres.

## Bilan

Pour traiter un dispositif de garantie, suivre l’argent dans l’ordre : **octroi, utilisation, remboursement, indemnisation éventuelle**. À l’octroi, comparer dette et liquidités ; au remboursement, comparer fonds disponibles et échéances ; pour le garant, comparer indemnités nettes de régularisations et primes. Cette méthode conduit ici à une décision précise : conserver l’échéancier lorsqu’il est soutenable, l’aménager lorsqu’un délai rend le remboursement crédible, et traiter comme une question de solvabilité ce qu’un délai ne peut résoudre.
