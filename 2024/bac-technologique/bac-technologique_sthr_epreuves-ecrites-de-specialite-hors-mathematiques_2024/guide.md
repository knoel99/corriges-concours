# Bac technologique STHR — Épreuves écrites de spécialité hors mathématiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/026c58c30ac1988040d263708b3bb38e6da9a3ff#diff-eba613b1ffb7f248835fc45e88541a4a3c44c90a02aa2b78b17c9de4c2cd469d) |

## Présentation du sujet

Cette étude de cas d’économie et gestion hôtelière du 19 juin 2024 (24-HREGHME1) dure 4 heures et a un coefficient de 16. Le restaurant bordelais Jin Long envisage de quitter le quartier étudiant de la Victoire pour un local de 50 places au lieu de 25, à la frontière de Saint Genès et d’Ornano. Ses associés souhaitent monter en gamme pour améliorer leur rémunération.

- Le **dossier 1** (30 points) demande de passer du compte de résultat au tableau de gestion, puis d’expliquer l’évolution des ventes et de comparer les coûts à des repères sectoriels.
- Le **dossier 2** (40 points) associe la segmentation de la clientèle, les méthodes de fixation du prix, la communication et l’analyse des conséquences d’un changement d’emplacement.
- Le **dossier 3** (30 points) chiffre l’activité du futur établissement, distingue charges fixes et variables et confronte le seuil de rentabilité aux prévisions.

Les trois dossiers sont indépendants. Une répartition possible est de consacrer 65 minutes au premier, 90 au deuxième et 65 au troisième, avec 20 minutes pour vérifier les calculs et l’annexe A à rendre. Les questions 2.1 et 3.1 permettent de démarrer à partir de données directement lisibles. La question 3.2 mérite une relecture attentive, car ses totaux servent au seuil de rentabilité.

## Dossier 1 — La performance du Jin Long avant déménagement

Le tableau de bord rapproche le chiffre d’affaires des volumes servis et des coûts engagés. **Rappel de cours.** Le taux de fréquentation rapporte les couverts servis aux couverts possibles. Le ratio d’un coût le rapporte au chiffre d’affaires HT de la même période.

### Q1.1

> [!INDICATION]
> Cherchez d’abord le nombre de places offertes sur une année, puis appliquez le taux de fréquentation. Identifiez la grandeur à placer au dénominateur du ticket moyen.

> [!INDICATION]
> Dans l’annexe 1, repérez la ligne de variation des stocks, le sous-total B des produits et les renvois sous le compte de résultat. Examinez en particulier la composition du poste financier.

#### Solution

**Ticket moyen.** Le Jin Long ouvre $22 \times 11$, soit 242 jours par an. Avec 25 places et deux services par jour, cela représente $25 \times 2 \times 242$, soit 12 100 places offertes dans l’année. On applique le taux de fréquentation à cette capacité.

$$
N_{\mathrm{servis}} = 12\,100 \times 0{,}83
$$

On obtient 10 043 couverts servis. Le ticket moyen est le chiffre d’affaires HT divisé par ce nombre de couverts.

$$
T_{\mathrm{HT}} = \frac{261\,118\,\text{euros}}{10\,043}
$$

Le ticket moyen 2023 est de **26,00 € HT par couvert**.

**Coût matières.** La variation de stocks, présentée avec un signe positif dans les charges, s’ajoute aux achats. Les achats corrigés de cette variation valent $78\,147 + 1\,458$, soit 79 605 €. Le tableau de gestion retranche ensuite les 1 142 € de production immobilisée et consommée inscrits au sous-total B.

$$
C_{\text{matières}} = (78\,147 + 1\,458 - 1\,142)\,\text{euros}
$$

Le coût matières est de **78 463 €**.

**Coût du personnel.** Il additionne les salaires et traitements et les charges sociales. Le calcul $27\,612 + 6\,075$ donne **33 687 €**.

**Coût d’occupation.** Il comprend le loyer, le crédit-bail, les amortissements et les intérêts d’emprunt. Le poste d’intérêts et charges assimilées inclut 4 200 € de commissions sur les moyens de paiement, qui relèvent ici des frais généraux. Les intérêts à intégrer au coût d’occupation valent donc $6\,932 - 4\,200$, soit 2 732 €.

$$
C_{\mathrm{occupation}} = (36\,000 + 2\,500 + 15\,457 + 2\,732)\,\text{euros}
$$

Le coût d’occupation est de **56 689 €**.

> [!METHODE]
> Lors du passage au tableau de gestion, rattachez chaque composante à sa fonction économique. L’annexe 1 agrège les commissions de paiement et les intérêts dans le même poste comptable. Le tableau de gestion affecte chacun à un poste différent.

### Q1.2

> [!INDICATION]
> Comparez d’abord les chiffres d’affaires. Décomposez ensuite ce qui change dans le produit « nombre de couverts servis × ticket moyen ».

#### Solution

Le chiffre d’affaires passe de 242 000 € HT à 261 118 € HT, soit une augmentation de 19 118 €. Pour mesurer cette évolution en pourcentage, on rapporte la variation à la valeur de départ.

$$
g_{CA} = \frac{261\,118 - 242\,000}{242\,000}
$$

La progression est de **7,90 %**. Elle combine deux évolutions.

| Indicateur | 2022 | 2023 | Évolution |
|---|---:|---:|---|
| Fréquentation | 80 % | 83 % | **+3 points** |
| Couverts servis | 9 680 | 10 043 | **+363 couverts**, soit $363 / 9\,680$ ou +3,75 % |
| Ticket moyen HT | 25 € | 26 € | **+1 €**, soit $1 / 25$ ou +4,00 % |

Les 9 680 couverts de 2022 se retrouvent en appliquant 80 % à la capacité annuelle de 12 100 couverts.

Pour expliquer la hausse en euros, on peut d’abord maintenir le ticket moyen à son niveau de 2022. Dans cette hypothèse de calcul, les 363 couverts supplémentaires apportent $363 \times 25$, soit 9 075 €. Ensuite, le supplément de 1 € par couvert, appliqué aux 10 043 couverts de 2023, représente 10 043 €. La somme de ces contributions retrouve les 19 118 € de hausse.

**Le restaurant sert davantage de clients et obtient une recette moyenne plus élevée par client.** La variation du ticket peut aussi refléter une évolution des plats et des boissons choisis par les clients.

> [!PIEGE]
> Une différence entre deux taux s’exprime en points. Une évolution relative se calcule en divisant l’écart par la valeur de départ. Ici, la hausse de 3 points du taux de fréquentation correspond à une croissance de 3,75 % du nombre de couverts, à capacité constante.

### Q1.3

> [!INDICATION]
> Pour chaque ratio couvert par le courriel, calculez l’écart avec le repère bistronomique. Cherchez ensuite quels éléments de l’organisation du Jin Long rendent la comparaison moins directe.

#### Solution

Le comparatif utilise la colonne « Restauration bistronomique » de l’annexe 3. Le cabinet précise que ses repères reposent sur un petit nombre d’établissements de ce type.

Pour le Jin Long, on retient les taux affichés dans l’annexe 2. Si l’on recalcule les ratios à partir des montants et qu’on les arrondit au centième de point, on relève deux écarts de 0,01 point parmi les taux utilisés ici. Pour les frais généraux de 2022, $42\,149 / 242\,000 \approx 17{,}42\,\%$ et l’annexe affiche 17,41 %. Pour le résultat de 2023, $47\,197 / 261\,118 \approx 18{,}07\,\%$ et l’annexe affiche 18,08 %.

| Ratio | Jin Long en 2022 | Jin Long en 2023 | Repère bistronomique | Écart au repère en 2023 |
|---|---:|---:|---:|---|
| Matières | 29,15 % | 30,05 % | 32 % | 1,95 point en dessous |
| Personnel | 13,46 % | 12,90 % | 41 % | 28,10 points en dessous |
| Frais généraux | 17,41 % | 17,26 % | De 10 à 15 % | 2,26 points au-dessus de la borne haute |

- **Matières.** Le ratio gagne 0,90 point en un an. La part du CA qui reste après les matières passe ainsi de 70,85 % à 69,95 %. Le ratio reste proche du repère traditionnel de 30 % et inférieur au repère bistronomique de 32 %, ce qui traduit un coût matières contenu au regard de ce dernier.
- **Personnel.** La baisse de 0,56 point intervient alors que le coût augmente de 32 578 € à 33 687 €. Le CA progresse plus vite que ce coût. La comparaison avec 41 % doit tenir compte du travail des deux associés, en plus d’un salarié permanent et des extras. Léa et Hugo prélèvent leur rémunération sur le résultat, si bien que le ratio comptabilise le coût des salariés seulement.
- **Frais généraux.** Leur part diminue de 0,15 point en un an et reste au-dessus de la fourchette sectorielle. C’est le poste qui appelle un examen des dépenses dans le tableau de gestion.

L’occupation absorbe 21,71 % du CA contre 24,50 % en 2022. L’évolution se mesure à partir des chiffres du restaurant, les repères du cabinet portant sur les matières, le personnel et les frais généraux. Le résultat courant avant impôt atteint 47 197 € au lieu de 37 434 €, soit 9 763 € de plus. Sa part du CA gagne 2,61 points, de 15,47 % à 18,08 %. **Ce résultat constitue la base à partir de laquelle les deux associés peuvent se rémunérer.**

> [!METHODE]
> Comparez successivement le ratio à sa valeur antérieure et au repère du secteur. Expliquez ensuite un écart à partir de ce que les chiffres incluent et de l’organisation décrite dans le cas.

## Dossier 2 — Définition d’une nouvelle offre

La clientèle visée guide la construction de l’offre et le choix des canaux de communication. **Rappel de cours.** La fixation d’un prix mobilise trois points de vue complémentaires, le coût, la perception des clients et les prix des offres comparables.

### Q2.1

> [!INDICATION]
> Relevez dans l’annexe 5 des critères de lieu de résidence, d’âge, de composition du ménage et de situation professionnelle. Cherchez dans le dossier un second public présent dans le quartier pendant la journée.

#### Solution

Les deux quartiers dessinent un premier segment, **les résidents disposant d’un pouvoir d’achat compatible avec l’offre bistronomique montée en gamme**. Saint Genès compte 3 059 habitants d’un âge moyen de 37 ans et Ornano, 12 647 habitants d’un âge moyen de 35 ans. Les couples sans enfant représentent 43 % des ménages à Saint Genès et 56 % à Ornano. Les cadres et chefs d’entreprise représentent trois quarts des actifs dans le premier quartier et près de deux tiers dans le second. Le Jin Long peut donc viser des actifs et des couples du voisinage pour des repas de loisir, notamment le soir.

Un autre segment est constitué des **professionnels installés à proximité**, notamment dans les cabinets d’avocats, d’architectes et de médecins. Ils peuvent venir déjeuner entre collègues ou recevoir un client autour d’un repas. Un service soigné et adapté à la pause du midi et une cuisine singapourienne originale peuvent faire partie des critères de choix.

Les avis de l’annexe 4 illustrent le contraste des usages actuels. Certains étudiants apprécient la qualité mais surveillent le prix, même autour de 25 €. Des enseignants réservent pour des repas de travail réguliers et valorisent les produits frais et la cuisine maison. Cette appréciation du savoir-faire donne un point d’appui pour attirer des publics prêts à payer davantage. La composition des quartiers permet de décrire les publics à cibler. Leur disposition effective à payer le prix du nouveau menu reste à mesurer.

### Q2.2

> [!INDICATION]
> Pour le prix d’acceptabilité, recherchez le maximum de la dernière colonne. Vérifiez-le à partir des deux colonnes de fréquences cumulées.

> [!INDICATION]
> Ramenez le coût de la fiche technique à un convive avant d’appliquer le coefficient. Placez ensuite vos résultats sur la même base TTC et comparez les menus servis au même moment de la journée.

#### Solution

**Prix d’acceptabilité.** Pour un prix donné, le cumul croissant $A$ mesure le refus lié à un prix jugé trop élevé et le cumul décroissant $B$ le refus lié à une qualité jugée insuffisante. L’indicateur de l’annexe donne la part restante.

$$
T(p) = 100\,\% - A(p) - B(p)
$$

À 35 €, le cumul croissant des fréquences de 29 € à 35 € vaut $(0+2+4+6+8+9+11)\,\%$, soit 40 %. Le cumul décroissant des fréquences de 40 € à 35 € vaut $(0+0+0+9+11+11)\,\%$, soit 31 %. Le calcul $100\,\%-40\,\%-31\,\%$ donne 29 %.

| Prix TTC | Refus « trop cher » cumulés | Refus « qualité insuffisante » cumulés | Acceptabilité |
|---:|---:|---:|---:|
| 34 € | 29 % | 48 % | 23 % |
| **35 €** | **40 %** | **31 %** | **29 %** |
| 36 € | 52 % | 20 % | 28 % |
| 37 € | 67 % | 9 % | 24 % |

La lecture de toute la colonne confirme que **35 € TTC est le prix d’acceptabilité**, avec le maximum de 29 %.

**Prix issu du coût.** Le coût matières est celui d’un menu unitaire. La fiche à 100 € HT pour 10 personnes donne $100 / 10$, soit 10 € HT par personne. Le coefficient $k$ s’applique alors au coût matières unitaire $C_u$.

$$
P_{\mathrm{HT}} = k \times C_u
$$

Le produit $3{,}2 \times 10$ donne **32 € HT**. En retenant l’hypothèse d’une TVA de 10 % pour le menu consommé sur place hors boissons, le coefficient de passage au TTC est 1,10. Le produit $32 \times 1{,}10$ donne **35,20 € TTC**.

**Prix de la concurrence.** Les prix affichés au public sont pris TTC. Pour le soir, Fleur de Cèdres affiche 32 € pour un menu libanais, Loco by Jem’s 42 € et Le 428 52 € pour leurs menus de cuisine française. Le prix de 35,20 € issu du coût se place entre les deux premiers. À 35 €, le Jin Long se situerait 3 € au-dessus de Fleur de Cèdres, 7 € en dessous de Loco by Jem’s et 17 € en dessous du 428. La comparaison porte sur des menus bistronomiques du soir dans la même zone, avec des cuisines différentes.

**Recommandation.** Fixer le menu du soir à **35 € TTC, hors boissons**. Ce montant maximise l’acceptabilité dans le test, occupe le bas de la fourchette locale et s’écarte de seulement 0,20 € du prix issu de la fiche technique. À 35 €, le prix HT vaut environ 31,82 € d’après $35 / 1{,}10$. Le coefficient réalisé est donc d’environ 3,18, proche du 3,2 visé.

> [!PIEGE]
> Le taux d’acceptabilité dépend des personnes interrogées. Le panel se compose de 100 habitués volontaires. Le prix conseillé est un point de départ à confronter aux réactions de la clientèle de Saint Genès et d’Ornano.

### Q2.3

> [!INDICATION]
> Distinguez la personne qui connaît déjà le Jin Long et celle qui découvre le restaurant. Pour chaque action, choisissez un message et un canal adaptés au public.

#### Solution

**Auprès des clients actuels**, il s’agit de rendre le déménagement facile à suivre et de donner envie de revenir. **Auprès des prospects**, la communication doit faire découvrir la cuisine singapourienne, le nouveau cadre et les occasions de visite.

| Public et moment | Action | Contenu |
|---|---|---|
| Habitués, avant le départ | Affiche et carte à emporter dans le restaurant de la Victoire | Date d’ouverture, adresse, itinéraire entre les deux lieux et modalités de réservation. |
| Clients inscrits aux communications, avant l’ouverture | Courriel ou message de fidélisation avec accès à la réservation | Présentation du menu du soir, du travail sur les produits frais et de la cour couverte. |
| Résidents du quartier, avant et après l’ouverture | Publications sur les réseaux sociaux et mise à jour du site et des fiches de restauration en ligne | Photos de plats, menu et prix, horaires, adresse et réservation. |
| Habitants, commerçants et professionnels, à l’ouverture | Dégustation sur invitation et relais auprès de la presse locale | Découverte du savoir-faire de la maison et visite du lieu. |
| Cabinets proches, au démarrage | Prise de contact avec les cabinets et diffusion de la carte du midi | Présentation de l’offre pour les déjeuners professionnels et réservation de groupe. |

Les actions peuvent mettre en avant la même promesse, **une cuisine singapourienne maison dans un cadre bistronomique**, avec des informations différentes selon l’usage visé. Par exemple, un cabinet a besoin de connaître les horaires et les modalités de réservation du midi.

### Q2.4

> [!INDICATION]
> Relevez les caractéristiques qui changent avec le local et estimez leurs effets sur la clientèle, l’exploitation et les riverains. Justifiez chaque effet par un fait du dossier.

#### Solution

**Sur la clientèle.** Les 50 places, dont 25 dans la cour couverte par un toit amovible, offrent davantage de disponibilité que les 25 places actuelles. La nouvelle adresse facilite l’accès pour les résidents et professionnels ciblés. Les deux sites sont à environ quinze minutes à pied, ce qui aide à garder les habitués. Le prix de la nouvelle offre peut toutefois peser sur la fréquentation des étudiants, et le départ de la Victoire réduit la proximité avec leur lieu de vie.

**Sur l’exploitation.** Le coût du local change immédiatement. La différence $90\,000 - 36\,000$ correspond à **54 000 € de loyer supplémentaire chaque année**. Il faut financer et organiser l’équipement de la cuisine et l’aménagement des espaces de service. Le projet prévoit quatre salariés. Accueillir davantage de convives demande de coordonner la préparation et le service sur deux espaces tout en conservant la qualité qui fait la réputation du restaurant.

**Sur les quartiers d’accueil.** Une cuisine singapourienne bistronomique élargit l’offre du voisinage. Le projet peut soutenir des emplois et apporter du passage à d’autres commerces. Une fréquentation accrue peut aussi solliciter le stationnement et générer du bruit en soirée, notamment autour de la cour. L’usage de la cour et l’organisation des arrivées et sorties sont des facteurs concrets dans la relation avec les riverains.

> [!METHODE]
> Pour une conséquence, reliez un changement précis à son effet. Le doublement de la capacité augmente les places offertes à chaque service. Le nombre de couverts effectivement servis dépendra du taux de fréquentation.

## Dossier 3 — L’opportunité économique du déménagement

Le prévisionnel met en relation le niveau de fréquentation et la couverture des charges. **Rappel de cours.** Dans le modèle de l’énoncé, les charges variables sont proportionnelles au chiffre d’affaires et les charges fixes sont supportées quel que soit le volume prévu.

### Q3.1

> [!INDICATION]
> Transformez le calendrier d’ouverture en nombre annuel de services. Gardez des unités à chaque étape, des places offertes jusqu’aux euros de chiffre d’affaires.

#### Solution

Le restaurant compte 22 jours d’ouverture par mois pendant 11 mois, soit 242 jours. À deux services par jour, cela représente 484 services par an. Avec 50 places par service, on obtient $484 \times 50$, soit **24 200 couverts possibles**.

À 65 % de fréquentation prévue, le produit $24\,200 \times 0{,}65$ donne **15 730 couverts**. Le chiffre d’affaires est le produit de ce volume par l’addition moyenne HT fournie dans l’annexe 7, soit 43 € par couvert.

$$
CA_{\mathrm{HT}} = 15\,730 \times 43\,\text{euros}
$$

Le chiffre d’affaires prévisionnel est de **676 390 € HT**.

> [!PIEGE]
> Le calcul porte sur l’addition moyenne HT de l’ensemble des couverts. Les 35 € TTC de la question 2.2 concernent un menu du soir hors boissons.

### Q3.2

> [!INDICATION]
> Rangez dans la colonne variable ce qui est exprimé en proportion du chiffre d’affaires. Dans la colonne fixe, regroupez les montants annuels indépendants de ce chiffre d’affaires.

> [!INDICATION]
> Dans le compte de résultat par variabilité, retirez les coûts dans l’ordre qui permet de faire apparaître la marge sur coût variable. Divisez ensuite chaque montant par le CA HT pour renseigner la colonne de droite.

#### Solution

On calcule les trois montants demandés dans l’annexe A à partir des hypothèses de l’annexe 7.

- **Coût matières prévisionnel.** Il vaut 31 % du chiffre d’affaires. Le produit $676\,390 \times 0{,}31$ donne 209 680,90 €, arrondis à 209 681 €.
- **Part variable des frais généraux.** Elle vaut 10 % du chiffre d’affaires. Le produit $676\,390 \times 0{,}10$ donne 67 639 €. Les 20 000 € annuels de part fixe s’y ajoutent pour former le total de ce poste.
- **Coût d’occupation.** Le loyer, les amortissements, les redevances et les intérêts sont fixes. La somme $90\,000 + 40\,000 + 2\,500 + 18\,000$ donne 150 500 €.

Le coût des quatre salariés, 114 192 €, est entièrement fixe d’après l’énoncé. Les coûts variables totalisent 277 319,90 € avant l’arrondi. Les coûts fixes s’élèvent à $114\,192 + 20\,000 + 150\,500$, soit 284 692 €.

**Annexe A — Tableau de répartition des charges 2025, arrondies à l’euro**

| Éléments | Montant variable en € | Montant fixe en € | Montant total en € |
|---|---:|---:|---:|
| Coût matières | 209 681 | 0 | 209 681 |
| Coût du personnel | 0 | 114 192 | 114 192 |
| Frais généraux | 67 639 | 20 000 | 87 639 |
| Coût d’occupation | 0 | 150 500 | 150 500 |
| **Totaux** | **277 320** | **284 692** | **562 012** |

La marge sur coût variable (MCV) est ce qui reste du chiffre d’affaires après paiement des charges variables. Avec les valeurs arrondies de l’annexe, elle se calcule par $676\,390 - 277\,320$, soit **399 070 €**. La déduction des charges fixes par $399\,070 - 284\,692$ donne le **résultat courant avant impôt de 114 378 €**.

Le taux de coût variable se déduit des deux taux de l’énoncé, 31 % pour les matières et 10 % pour les frais généraux variables. Il atteint 41 %, d’où un taux de MCV de 59 %. Les autres pourcentages sont calculés sur le même CA de 676 390 €. Les quotients $284\,692 / 676\,390$ et $114\,378 / 676\,390$ donnent respectivement 42,09 % et 16,91 %.

**Annexe A — Compte de résultat par variabilité 2025**

| Éléments | Montant HT en € | % du CA |
|---|---:|---:|
| Chiffre d’affaires hors taxes | 676 390 | 100,00 % |
| Coût variable | 277 320 | 41,00 % |
| Marge sur coût variable | 399 070 | 59,00 % |
| Charges fixes | 284 692 | 42,09 % |
| **Résultat courant avant impôt** | **114 378** | **16,91 %** |

> [!METHODE]
> Vérifiez la cohérence de l’annexe en soustrayant le total des charges de la répartition au chiffre d’affaires. Ici, $676\,390 - 562\,012$ retrouve le résultat courant avant impôt.

### Q3.3

> [!INDICATION]
> Écrivez la condition d’un résultat nul en utilisant la marge sur coût variable et les charges fixes.

> [!INDICATION]
> Avec l’addition moyenne HT, traduisez le seuil en un nombre de couverts. Choisissez ensuite le premier nombre entier qui couvre les charges.

#### Solution

Sur chaque euro de chiffre d’affaires HT, 0,59 € contribue à la couverture des charges fixes. On utilise le taux de MCV calculé à partir des taux de coût de l’énoncé, soit 59 %. Au seuil, la marge sur coût variable est exactement égale aux charges fixes.

$$
0{,}59 \times SR_{\mathrm{CA}} = 284\,692\,\text{euros}
$$

On divise les charges fixes par le taux de marge sur coût variable.

$$
SR_{\mathrm{CA}} = \frac{284\,692\,\text{euros}}{0{,}59}
$$

Le seuil vaut environ 482 528,81 €, soit **482 529 € HT** à l’euro près.

Pour obtenir le nombre théorique de couverts au seuil, on divise le chiffre d’affaires au seuil non arrondi par l’addition moyenne de 43 € HT. On peut aussi calculer la contribution d’un couvert aux charges fixes par $43 \times 0{,}59$, soit 25,37 €, puis diviser les charges fixes par cette contribution.

$$
N_{\mathrm{seuil}} = \frac{284\,692}{25{,}37}
$$

On obtient environ 11 221,60. À 11 221 couverts, la marge de $11\,221 \times 25{,}37$ vaut 284 676,77 €, ce qui laisse une perte de 15,23 €. À 11 222 couverts, elle atteint 284 702,14 € et couvre les charges fixes. **Il faut donc au minimum 11 222 couverts.**

### Q3.4

> [!INDICATION]
> Comparez d’abord le projet au résultat actuel, puis comparez l’activité prévisionnelle au seuil. Pour apprécier le risque commercial, confrontez aussi le volume à atteindre au volume déjà servi.

#### Solution

**Gain attendu.** Le résultat courant avant impôt prévisionnel de 114 378 € est supérieur de 67 181 € aux 47 197 € de 2023. Il offre donc davantage de marge aux associés pour se rémunérer. La part du résultat dans le CA baisse toutefois de 18,08 % (taux affiché dans l’annexe 2) à 16,91 % (question 3.2), soit 1,17 point de moins.

**Marge de sécurité.** On retranche du CA prévisionnel le CA au seuil, ce qui donne environ **193 861 € HT**. Cette marge représente 28,66 % du CA prévu, d’après $\frac{193\,861}{676\,390} \times 100$. En volume, $15\,730 - 11\,222$ laisse une marge de **4 508 couverts** par rapport au minimum entier. Le taux de fréquentation correspondant à ce minimum, calculé par $11\,222 / 24\,200$, est d’environ **46,4 %**. La prévision de 65 % est donc au-dessus de ce point d’équilibre.

**Risque commercial et financier.** Les 11 222 couverts nécessaires dépassent de 1 179 les 10 043 couverts servis en 2023. À 43 € HT par couvert, le restaurant peut atteindre ce volume en attirant de nouveaux clients ou en faisant revenir plus souvent ses habitués. À titre d’illustration, à 50 % de fréquentation et avec la même addition moyenne, 12 100 couverts produiraient un CA de 520 300 €. Avec les coûts du modèle, $0{,}59 \times 520\,300 - 284\,692$ donne 22 285 € de résultat. Le projet serait rentable à cette fréquentation, mais rapporterait moins qu’en 2023.

**Avis favorable sous conditions.** La hausse prévue du résultat justifie le déménagement si la demande locale permet de tenir le volume et le ticket moyen prévus. Les associés doivent aussi vérifier que le financement couvre l’équipement et l’aménagement du local, puis suivre les réservations, le ticket moyen et les coûts après l’ouverture. Un démarrage lent réduit la marge sur coût variable disponible pour absorber les 284 692 € de charges fixes.

## Bilan

- Relier capacité, fréquentation et ticket moyen pour expliquer un chiffre d’affaires. Une part de coût se commente à partir de sa base et du périmètre comptable retenu.
- Justifier un prix en confrontant le coût unitaire, le prix accepté sur le panel et les offres concurrentes comparables. Le passage du HT au TTC doit être explicite.
- Raisonner sur un changement d’emplacement à partir des usages des clients et des contraintes du nouveau local.
- Calculer le seuil à partir de la marge sur coût variable, puis convertir en volume avec l’addition moyenne HT. Comparer ensuite le résultat attendu à celui que l’exploitant souhaite améliorer.
