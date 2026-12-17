# Bac technologique STI2D — Énergies et environnement · Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ab1f24dfeaa97326a84e4eeb06ad67e63318144#diff-7457701428ef92ab5c0a0e27e6f48fe03a1b7dc66b84865f524b9f4d74346284) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure 4 h. Le sujet compte 33 questions réparties entre deux parties indépendantes, à traiter sur des copies séparées. La calculatrice avec mode examen actif ou sans mémoire est autorisée. Tous les documents réponses sont à rendre.

- La **partie commune** (12 points, 2 h 30 indicatives) suit le fonctionnement du centre de tri de Morsbach. Elle associe lecture d’un bilan environnemental, calcul de cadence, décodage de messages et bilan photovoltaïque.
- La **partie spécifique Énergies et environnement** (8 points, 1 h 30 indicative) suit la chaleur issue de la cogénération jusqu’à la serre pédagogique. Elle demande ensuite d’interpréter le fonctionnement d’une boucle de température.

Le sujet alterne calculs courts, lectures de documents techniques et conclusions de validation. Le décodage du DR3 et l’analyse des scénarios du DTS7 demandent davantage d’attention à l’ordre des informations et aux signes. Pour avancer régulièrement, traitez les calculs directs et reportez aussitôt les valeurs dans les documents réponses. Gardez un temps de vérification pour les tableaux, les tracés et les conclusions comparatives.

Cherchez chaque question avant d’ouvrir son indication. Pour les questions à compléter sur un DR ou un DRS, les solutions donnent les valeurs à reporter et l’emplacement des éléments à entourer ou à tracer.

## Partie commune — Le centre de tri multiflux

L’étude porte sur le transport, la cadence des convoyeurs, la commande des trappes et la production photovoltaïque du centre.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

**Rappel de cours.** Les effectifs et masses se ramènent d’abord à la même durée. Un pourcentage massique multiplie la masse totale. Pour le bilan environnemental, DT3 et DR1 emploient le même indicateur et le même horizon de 50 ans. Sur un graphique à axe signé, une contribution sous la ligne zéro vient en déduction du total.

### Q1.1

> [!INDICATION]
> Calculez d’abord le nombre de jours de collecte sur l’année. Appliquez ensuite chaque pourcentage à la même masse de référence.

#### Solution

D’après le DT2, le centre reçoit 760 t de déchets par jour de collecte, à raison de cinq jours de collecte par semaine sur 52 semaines.

- **Total (100 %).** Le calcul $760 \times 5 \times 52$ donne **197 600 t/an**.
- **Déchets verts (26 %).** Le calcul $197\,600 \times 0{,}26$ donne **51 376 t/an**.
- **Recyclables (34 %).** Le calcul $197\,600 \times 0{,}34$ donne **67 184 t/an**.
- **Résiduels (40 %).** Le calcul $197\,600 \times 0{,}40$ donne **79 040 t/an**.

> [!METHODE]
> Pour contrôler une répartition, vérifiez que la somme des taux vaut 100 % et que les masses par catégorie reconstituent le total annuel.

### Q1.2

> [!INDICATION]
> Dans la figure 1, suivez la liaison entre l’usine de méthanisation et le camion. Le libellé de cette liaison donne la nature du carburant.

#### Solution

La liaison entre l’usine de méthanisation et le camion, dans la figure 1, indique que le carburant utilisé est le **biométhane**.

### Q1.3

> [!INDICATION]
> Repérez les deux scénarios du DT3, l’unité de l’axe vertical et le rôle de chaque couleur.

> [!INDICATION]
> Lisez chaque barre à partir de la ligne zéro. Pour le total du DR1, combinez les deux contributions en conservant leurs signes.

#### Solution

Dans le DT3, les barres orange donnent le bilan du transport et les barres bleues celui de la production. On reporte leur valeur signée, puis on additionne les deux contributions. Les valeurs de transport sont des lectures graphiques.

- **Collecte classique.** Le transport vaut environ $1{,}95 \times 10^6$ et la production vaut $0$. Le total vaut environ **$1{,}95 \times 10^6$**.
- **Collecte multiflux simultanée.** Le transport vaut environ $0{,}42 \times 10^6$ et la production vaut $-1{,}25 \times 10^6$. Le total vaut environ **$-0{,}83 \times 10^6$**.

Les valeurs sont exprimées en équivalents-jours d’un Européen moyen pour le cycle de 50 ans. La valeur de production multiflux figure déjà dans le DR1.

Pour estimer une hauteur entre deux graduations, prenez comme référence la distance entre les lignes 0 et $10^6$. L’incertitude de cette lecture se reporte sur le total calculé.

### Q1.4

> [!INDICATION]
> Comparez d’abord les deux barres de transport, puis les totaux. Relevez les deux différences entre les scénarios dans la légende du DT3.

#### Solution

Dans la simulation, le transport en multiflux mobilise environ un cinquième de l’énergie non renouvelable du transport classique. Le scénario combine la collecte des trois flux lors de la même tournée et l’utilisation d’un carburant renouvelable. Le crédit d’énergie non renouvelable de la phase de production dépasse la consommation associée au transport. **La collecte simultanée est avantageuse sur l’indicateur étudié.**

> [!PIEGE]
> Un bilan d’énergie non renouvelable est une mesure définie par le modèle. Conservez le nom de l’indicateur lorsque vous formulez votre conclusion.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

**Rappel de cours.** Deux relations relient le convoyeur à la cadence. La vitesse d’avance est une distance parcourue divisée par un temps. Pour une vis modélisée sans glissement, un tour produit une avance égale à son pas. Le DT5 donne une vitesse de rotation en tours par minute, à convertir avant de calculer une avance en mètres par seconde.

### Q2.1

> [!INDICATION]
> Mettez la longueur en mètres et identifiez la dimension de la sphère que la formule demande.

#### Solution

Le rayon du sac assimilé à une sphère est la moitié du diamètre, soit 0,25 m.

$$V = \frac{4\pi R^3}{3}$$

$$V = \frac{4\pi(0{,}25)^3}{3}\,\mathrm{m^3}$$

$$\boxed{V \simeq 0{,}0654\,\mathrm{m^3}}$$

> [!METHODE]
> Convertissez le rayon avant de le mettre au cube. Une conversion sur un volume multiplie par le cube du facteur de conversion des longueurs.

### Q2.2

> [!INDICATION]
> Repérez dans l’énoncé l’effectif théorique à majorer. Écrivez le coefficient multiplicateur associé à une augmentation de 25 %.

#### Solution

À partir des 1 384 sacs théoriques annoncés dans le sujet, une majoration de 25 % donne

$$N = N_{\mathrm{th}}\left(1+\frac{25}{100}\right)$$

$$N = 1\,384 \times 1{,}25$$

La capacité estimée est de **1 730 sacs par remorque**. Le sujet fixe à 1 800 sacs la capacité à retenir pour la suite.

On retrouve les 1 384 sacs théoriques en divisant les 90 m³ de la remorque par le volume arrondi à $0{,}065\,\mathrm{m^3}$, puis en prenant la partie entière du quotient. Conserver toutes les décimales du volume géométrique modifie légèrement ce quotient. Pour la majoration, la base de calcul reste la capacité théorique annoncée dans le sujet.

### Q2.3

> [!INDICATION]
> Suivez les sacs de la couleur retenue dans l’objectif de cadence. Identifiez sur la figure 2 la distance entre deux de ces sacs successifs.

> [!INDICATION]
> Pour obtenir la vitesse minimale, utilisez l’intervalle de temps maximal entre deux passages au même point d’une ligne.

#### Solution

Sur la figure 2, deux sacs orange successifs sont distants de 1,5 m. Pour que le second sac passe au même point au plus 5 s après le premier, la vitesse minimale vaut

$$v_{\min} = \frac{d}{\Delta t}$$

$$v_{\min} = \frac{1{,}5}{5}\,\mathrm{m\,s^{-1}}$$

Il faut donc **au moins 0,30 m/s** sur une ligne.

> [!PIEGE]
> La distance entre deux sacs orange fixe la cadence de passage. Le pas de la vis sert au calcul de l’avance mécanique par tour.

### Q2.4

> [!INDICATION]
> Comparez la dernière colonne du DT5 à la vitesse minimale. Pour la vérifier par le calcul, partez du nombre de tours par seconde de la vis.

#### Solution

D’après le DT5, la vis fait avancer les sacs d’un pas $p$ par tour. À partir de la vitesse de sortie $n$ en tours par minute, la vitesse d’avance vaut

$$v = p\frac{n}{60}$$

Le pas est de 0,510 m. On compare les vitesses d’avance à 0,30 m/s.

- **Modèle 1.** Le produit $0{,}510 \times 37/60$ donne **0,3145 m/s**, une vitesse suffisante.
- **Modèle 2.** Le produit $0{,}510 \times 27/60$ donne **0,2295 m/s**, une vitesse insuffisante.

**Le modèle 1 de la figure 2, NORD SK 9052.1 AZBH 132 LH/4 TF, respecte la vitesse minimale.**

À la cadence minimale d’un sac en 5 s par ligne, les cinq lignes traitent ensemble un sac orange par seconde. Les 18 remorques représentent $18 \times 1\,800$ sacs, soit 32 400 sacs. Cela demande 9 h de tri effectif au débit minimal. La comparaison du DT5 valide la vitesse du motoréducteur. La production par jour dépend aussi du temps de fonctionnement effectif des lignes.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Rappel de cours.** Le DT6 donne le sens des champs à l’échelle du message. La figure 4 et le DR3 décrivent la transmission d’un seul caractère, avec les bits de début et de fin qui encadrent les données et leur parité. Un octet s’écrit habituellement du poids fort au poids faible. Sur la liaison étudiée, le poids faible est transmis en premier.

### Q3.1

> [!INDICATION]
> Imaginez le parcours d’un sac si une trappe est ouverte dès le démarrage. À quel moment le système dispose-t-il de l’information nécessaire pour actionner une trappe ?

#### Solution

Une trappe ouverte laisse tomber le sac dans le convoyeur qui mène au bac associé. La fermeture de toutes les trappes place donc les cinq chaînes dans **un état initial connu**. Chaque sac poursuit son trajet jusqu’à l’ouverture commandée après la reconnaissance de sa couleur.

### Q3.2

> [!INDICATION]
> Cherchez dans le bloc « poste de contrôle » du DT6 l’adressage du message collectif. Les champs du DR2 permettent de distinguer ce qui désigne le destinataire et ce qui décrit l’action.

#### Solution

Le bloc « poste de contrôle » du DT6 associe l’adresse **`$00`** à l’envoi à toutes les chaînes. Sur le DR2, cette valeur complète le champ « adresse ». La donnée `$15` commande la fermeture de toutes les trappes.

### Q3.3

> [!INDICATION]
> Pour compléter le tableau, faites deux recherches distinctes dans le DT6. Repérez la chaîne par son adresse, puis associez la donnée à une trappe et à un sens de manœuvre.

#### Solution

Le DR2 se complète à l’aide du DT6.

- **Chaîne nº 3**, désignée par l’adresse `$30`.
- **Trappe des sacs orange**, désignée par la donnée `$01`.
- **Ouverture**, sens de manœuvre associé à cette donnée.
- **Oui** à la ligne « Objectif de tri atteint ». Le sac orange est dirigé vers le bac correspondant.

> [!METHODE]
> Décodez les champs d’une trame selon leur rôle. Identifiez d’abord le destinataire, puis l’action que le document technique attribue à la donnée.

### Q3.4

> [!INDICATION]
> Sur le DR3, repérez le début du caractère, les données, la parité et la fin. Comptez les cases de ces quatre champs en laissant de côté le repos du bus.

#### Solution

Un bit de début, huit bits de données, un bit de parité et un bit de fin donnent **11 bits transmis pour un octet**. Sur le DR3, entourer les huit cases situées entre `start` et `parité`, dans l’ordre temporel **`1 0 0 0 1 0 0 0`**.

Le bit de début est au niveau bas et le bit de fin au niveau haut. Les plages à l’état haut avant le bit de début et après le bit de fin indiquent le repos de la liaison.

### Q3.5

> [!INDICATION]
> La double flèche du DR3 mesure la largeur temporelle d’une case. Convertissez cette largeur en secondes avant de prendre son inverse.

#### Solution

La largeur indiquée sur le DR3 correspond à un bit de durée 104,16 µs. Le débit binaire $D$ est l’inverse de la durée $T_b$ d’un bit.

$$D = \frac{1}{T_b}$$

$$D = \frac{1}{104{,}16 \times 10^{-6}}\,\mathrm{bit\,s^{-1}}$$

On obtient **environ 9 600 bit/s**, conformément à la configuration, compte tenu de la précision de la durée affichée.

### Q3.6

> [!INDICATION]
> Utilisez la durée d’une case et le nombre total de cases nécessaires à l’envoi du caractère, calculé à la Q3.4.

#### Solution

La durée de transmission d’un octet avec ses bits d’encadrement et de parité vaut

$$T_{\mathrm{octet}} = 11T_b$$

$$T_{\mathrm{octet}} = 11 \times 104{,}16\,\mathrm{\mu s}$$

$$\boxed{T_{\mathrm{octet}} \simeq 1{,}146\,\mathrm{ms}}$$

Le temps obtenu va du début du bit de start à la fin du bit de stop. Pour plusieurs caractères, les éventuels intervalles de repos s’ajoutent aux durées des caractères.

### Q3.7

> [!INDICATION]
> Comptez les niveaux hauts dans les cases de données. Choisissez ensuite le niveau de parité qui rend pair le nouveau total.

#### Solution

L’octet de données contient deux bits à 1. Ce nombre est déjà pair. Le **bit de parité vaut 0**. Sur le DR3, prolonger le niveau bas pendant la case « parité », puis remonter au niveau haut à l’entrée du bit de stop.

> [!PIEGE]
> Les bits de début et de fin servent à l’encadrement. Le test de parité porte sur les données et leur bit de parité.

### Q3.8

> [!INDICATION]
> Vérifiez l’ordre des bits sur la figure 4 avant de recopier les valeurs dans le tableau du DR3, qui commence au bit 7.

> [!INDICATION]
> Pour l’hexadécimal, lisez un chiffre par groupe de quatre bits en partant de l’écriture usuelle de l’octet.

#### Solution

La figure 4 donne l’ordre de transmission du bit 0 au bit 7. Le tableau du DR3 s’écrit du bit 7 au bit 0.

De gauche à droite dans les cases « Valeur binaire » du DR3, inscrire **`0 0 0 1 0 0 0 1`**.

Les deux groupes de quatre bits sont `0001` et `0001`, chacun de valeur 1. L’octet **`00010001` vaut `$11` en hexadécimal**.

Les deux bits à 1 ont dans cette écriture les poids $2^4$ et $2^0$. Leur somme donne 17 en décimal, ce qui confirme l’écriture hexadécimale.

### Q3.9

> [!INDICATION]
> Cherchez le code obtenu parmi les ordres du DT6 et vérifiez son effet lorsqu’un sac bleu arrive.

> [!INDICATION]
> Demandez-vous ce que devient la parité si une case change de valeur, puis si deux cases changent de valeur.

#### Solution

D’après le DT6, `$11` est l’ordre de **fermeture de la trappe des sacs orange**. Pour le sac bleu qui arrive sur la chaîne nº 3, cet ordre est cohérent avec la nécessité de laisser la trappe orange fermée.

Le contrôle de parité accepte l’octet représenté et détecterait une inversion isolée. Toute inversion d’un nombre impair de bits parmi les huit bits de données et le bit de parité est détectée. Un nombre pair d’inversions conserve la parité.

Le code de fermeture de la trappe orange est compatible avec le passage d’un sac bleu sur la ligne. Si une commande devait ouvrir la trappe bleue, le DT6 lui associerait la donnée `$03`. Le contrôle étudié ici s’applique au seul caractère représenté.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

**Rappel de cours.** Le rendement d’un convertisseur est le rapport de l’énergie utile à l’énergie reçue. Dans une chaîne en série, l’énergie délivrée par le premier convertisseur alimente le second. Les bilans annuels utilisent l’énergie électrique en kWh, tandis que la puissance crête des panneaux s’exprime en kWc.

### Q4.1

> [!INDICATION]
> Suivez l’énergie du rayonnement reçu sur le toit jusqu’au réseau et identifiez le composant situé entre les flèches DC et AC.

> [!INDICATION]
> Pour le rendement global, exprimez la fraction conservée par chaque composant et raisonnez sur deux conversions successives.

#### Solution

Dans le DR4, l’entrée des panneaux est l’**énergie solaire rayonnante**. Les panneaux standard la convertissent en énergie électrique en courant continu (DC), avec un rendement de **15 %** (DT7). Le deuxième bloc est « Convertir l’énergie électrique DC en énergie électrique AC » et l’élément associé est l’**onduleur**, de rendement 96 %. L’électricité en courant alternatif (AC) est ensuite injectée sur le réseau Enedis. Le compteur mesure l’énergie injectée en kWh pour établir la recette de la vente.

$$\eta_{\mathrm{global}} = \eta_{\mathrm{panneaux}}\eta_{\mathrm{onduleur}}$$

$$\eta_{\mathrm{global}} = 0{,}15 \times 0{,}96$$

Le rendement global de la chaîne simplifiée est donc **14,4 %**.

Le DT7 indique que l’onduleur délivre du courant alternatif à 50 Hz et 400 V. Ces caractéristiques rendent la sortie compatible avec l’injection sur le réseau représentée dans le DR4.

### Q4.2

> [!INDICATION]
> Dans le DT8, repérez le total de l’énergie alternative produite sur douze mois. Appliquez le prix de revente donné dans la question.

> [!INDICATION]
> Cherchez combien d’années de recettes identiques sont nécessaires pour retrouver l’investissement de départ.

#### Solution

La ligne « Annual » de la colonne « AC Energy » du DT8 donne **48 575 kWh produits et revendus par an**. La recette annuelle $G_{\mathrm{an}}$ est le produit de l’énergie annuelle et du tarif de vente $c$.

$$G_{\mathrm{an}} = E_{\mathrm{an}}c$$

Avec 0,19 € par kWh, la vente rapporte **9 229,25 € par an**. Pour un investissement initial $I$ de 150 000 €, le temps de retour simple vaut

$$t_{\mathrm{retour}} = \frac{I}{G_{\mathrm{an}}}$$

$$t_{\mathrm{retour}} = \frac{150\,000}{9\,229{,}25}\,\mathrm{an}$$

Le temps de retour est d’environ **16,3 ans**.

> [!PIEGE]
> Le total « AC Energy » correspond déjà à la sortie en courant alternatif. Appliquez le tarif directement à cette énergie.

### Q4.3

> [!INDICATION]
> Utilisez la production annuelle et demandez-vous combien de grammes sont associés à chaque kilowattheure. Vérifiez l’unité du produit avant de l’exprimer en tonnes.

#### Solution

Avec le facteur d’émission $f$ de 80 g de CO₂ par kWh donné par le sujet, la masse de CO₂ évitée par an vaut

$$m_{\mathrm{CO_2}} = E_{\mathrm{an}}f$$

$$m_{\mathrm{CO_2}} = 48\,575 \times 80\,\mathrm{g\,an^{-1}}$$

L’économie est de **3 886 kg de CO₂ par an**, soit environ **3,9 t/an**.

### Q4.4

> [!INDICATION]
> Formulez séparément la condition de récupération de l’investissement et l’économie annuelle de CO₂. Précisez sur quelles données reposent les deux appréciations.

#### Solution

**L’installation présente un intérêt économique si elle peut fonctionner au-delà d’environ 16,3 ans**, au tarif et au niveau de production retenus. Ce temps de retour simple repose sur la recette de revente et l’investissement initial. **Sur le plan environnemental**, l’électricité solaire se substitue à une production d’électricité qui émettrait environ **3,9 tonnes de CO₂ par an** d’après le facteur fourni.

Le prix de revente et la production sont supposés constants pour le calcul du temps de retour. Au terme de cette durée, la recette brute cumulée atteint le montant de l’investissement initial. L’estimation d’émissions évitées porte sur l’énergie électrique injectée en exploitation.

## Partie spécifique — Serre pédagogique

L’étude vérifie la puissance de chauffage récupérable à Méthavalor, puis l’effet de la régulation sur la température intérieure.

## Partie A — L’intérêt environnemental de la solution de cogénération et de l’échangeur de chaleur est-il vérifié ?

**Rappel de cours.** Il faut fixer la frontière du système étudié avant d’écrire un bilan. La cogénération délivre deux puissances utiles. En aval, l’échangeur reçoit seulement le flux thermique et sa puissance utile alimente deux usages distincts. Placez les pertes et les prélèvements dans le bilan du bon équipement.

### QA.1

> [!INDICATION]
> Dans le DTS3, suivez le flux qui atteint la serre. Dans le DTS1, repérez les conditions à créer pour une culture tropicale sous le climat lorrain.

#### Solution

Le principal flux d’énergie récupéré sur le site pour la serre est **la chaleur du groupe de cogénération**, produite à partir du biogaz issu des biodéchets (DTS3). En Lorraine, la serre tropicale permet de cultiver et de faire découvrir des plantes qui demandent une ambiance chaude et très humide (DTS1). La chaleur disponible sur place couvre le besoin important de chauffage de cette serre.

### QA.2

> [!INDICATION]
> Suivez les flèches du DRS1 autour du moteur et de l’alternateur. Associez chaque flèche à la forme d’énergie qu’elle transporte.

> [!INDICATION]
> Repérez la branche thermique utile et la flèche qui quitte le groupe vers l’extérieur. Leurs destinations donnent leur rôle dans le bilan.

#### Solution

Sur le DRS1, le moteur thermique reçoit le **biogaz** (puissance chimique du combustible, 1 719 kW). Il transmet une **puissance mécanique de rotation** à l’alternateur, qui délivre une **puissance électrique** de 727 kW. Les 706 kW de puissance thermique utile sont dirigés vers l’échangeur principal. La flèche sortant du cadre du groupe représente les **pertes thermiques non récupérées**, dissipées dans l’environnement.

### QA.3

> [!INDICATION]
> Délimitez le groupe par le cadre en pointillés du DRS1, puis relevez la puissance entrante et les puissances sortantes.

> [!INDICATION]
> La puissance utile totale inclut toutes les formes d’énergie valorisées à l’extérieur du groupe. Utilisez-la à la fois dans le bilan et dans le rendement.

#### Solution

Le bilan à la frontière du groupe tient compte des deux puissances utiles.

$$P_{\mathrm{pertes}} = P_{\mathrm{comb}} - P_{\text{élec}} - P_{\mathrm{th}}$$

$$P_{\mathrm{pertes}} = (1\,719-727-706)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{pertes}} = 286\,\mathrm{kW}}$$

$$\eta_{\mathrm{cog}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{comb}}}$$

$$\eta_{\mathrm{cog}} = \frac{727+706}{1\,719}$$

$$\boxed{\eta_{\mathrm{cog}} \simeq 83{,}4\,\%}$$

> [!METHODE]
> Dans un bilan de cogénération, une chaleur récupérée compte parmi les sorties utiles. La flèche « pertes » désigne la chaleur dissipée dont on ne tire aucun usage.

### QA.4

> [!INDICATION]
> Les deux solutions doivent fournir les mêmes puissances utiles. Pour chaque filière du DRS2, utilisez la définition du rendement pour remonter de la puissance utile à la puissance fournie par le combustible.

> [!INDICATION]
> Pour comparer les ressources consommées, ramenez les deux filières séparées à une seule puissance totale de combustible.

#### Solution

Pour chaque filière, la puissance à fournir par le combustible est la puissance utile divisée par le rendement.

$$P_{\mathrm{comb}} = \frac{P_{\mathrm{utile}}}{\eta}$$

- **Centrale électrique.** Le quotient $727/0{,}50$ donne **1 454 kW** à l’entrée.
- **Chaudière.** Le quotient $706/0{,}93$ donne environ **759 kW** à l’entrée.
- **Total à reporter sur le DRS2.** La somme des deux puissances donne environ **2 213 kW**.

Le rendement global des filières séparées est d’environ 65 %, contre 83,4 % en cogénération. Pour les mêmes puissances utiles, la cogénération économise **environ 494 kW de puissance du combustible, soit 22 %**. Elle valorise le biogaz issu des biodéchets. À combustible comparable, la baisse de consommation réduit les rejets associés.

Pour retrouver le rendement des filières séparées, on divise la somme des deux puissances utiles par la somme des deux puissances du combustible. Pour retrouver l’économie relative, on rapporte la différence de puissance du combustible à la valeur initiale des filières séparées, soit environ 2 213 kW.

### QA.5

> [!INDICATION]
> Sur le DTS3, repérez le composant commun au circuit chaud du moteur et au circuit qui alimente les usages de la chaleur.

#### Solution

Dans le DTS3, **l’échangeur de chaleur principal** transfère la chaleur du circuit chaud de récupération du moteur vers le circuit d’eau à chauffer. Les deux fluides restent dans des circuits distincts.

### QA.6

> [!INDICATION]
> Dans le DTS4, relevez l’efficacité et la puissance qui entre dans l’échangeur principal. Calculez la puissance qui en ressort après les pertes.

> [!INDICATION]
> Suivez les deux branches en sortie. Identifiez le flux déjà affecté au digesteur pour connaître celui qui reste pour la serre.

#### Solution

Le DTS4 donne une puissance thermique en entrée de 706,31 kW et une efficacité de 95 % pour l’échangeur principal.

$$P_{\mathrm{utile}} = \eta_{\text{éch}}P_{\text{entrée}}$$

$$P_{\mathrm{utile}} = 0{,}95 \times 706{,}31\,\mathrm{kW}$$

La puissance utile en sortie de l’échangeur principal est d’environ **671 kW**. Une part de 87,23 kW est affectée au digesteur. La puissance disponible au niveau de l’émetteur de la serre vaut

$$P_{\text{émetteur}} = P_{\mathrm{utile}} - P_{\mathrm{digesteur}}$$

$$P_{\text{émetteur}} = (0{,}95 \times 706{,}31-87{,}23)\,\mathrm{kW}$$

$$\boxed{P_{\text{émetteur}} \simeq 584\,\mathrm{kW}}$$

Le rendement de 95 % s’applique en amont de la répartition des flux. Avec les valeurs du DTS4, la sortie utile vaut environ 670,99 kW et la puissance côté émetteur 583,76 kW avant l’arrondi au kilowatt.

### QA.7

> [!INDICATION]
> Le matériau défavorable est celui qui augmente le besoin de chauffage. Utilisez les deux résultats du DTS2 pour sélectionner le cas à comparer à la puissance disponible.

#### Solution

Le DTS2 donne des déperditions de 389 kW pour le verre double vitrage et de 412 kW pour le polycarbonate. Le polycarbonate est donc le matériau le plus défavorable dans cette simulation.

Dans le DRS3, inscrire **412 kW** à la ligne « Puissance thermique nécessaire » et **environ 584 kW** à la ligne « Puissance thermique disponible ».

La puissance disponible excède les déperditions d’environ 172 kW. **La chaleur récupérée via l’échangeur suffit à chauffer la serre dans le cas étudié.**

> [!METHODE]
> Pour valider un dimensionnement thermique, mettez les pertes et la puissance de chauffage à la même frontière, ici la serre, puis comparez au cas de besoin maximal.

## Partie B — La stabilité de la régulation de température de la serre pédagogique est-elle vérifiée ?

**Rappel de cours.** Dans une boucle de régulation, le capteur donne la mesure au comparateur et le correcteur agit selon l’écart à la consigne. Un correcteur tout ou rien commande deux états. Une hystérésis utilise deux seuils et conserve l’état de la commande dans l’intervalle séparant ces seuils.

### QB.1

> [!INDICATION]
> Ajoutez une courbe constante au DRS4. Comparez la courbe intérieure à la courbe extérieure, puis à la consigne.

> [!INDICATION]
> Pour le plus grand écart à la consigne, comparez les distances verticales aux extrêmes de la température intérieure.

#### Solution

Sur le DRS4, tracer **une horizontale à 28 °C** de janvier à décembre. La température intérieure sans chauffage suit les variations saisonnières de la température extérieure et lui reste supérieure sur les douze points. L’écart entre l’intérieur et l’extérieur varie de 2,2 °C en mars à 16,7 °C en juillet. La température intérieure est inférieure à la consigne sauf en juillet (32 °C) et en août (30 °C).

Le plus grand écart avec la consigne se produit en janvier, où la température intérieure sans chauffage est de 0 °C.

$$\Delta T_{\max} = (28-0)\,^\circ\mathrm{C}$$

L’écart maximal est de **28 °C**. Sans régulation, la consigne est loin d’être tenue sur l’ensemble de l’année.

Le dépassement positif le plus fort est en juillet, avec 4 °C au-dessus de la consigne. Le déficit de janvier est plus grand en valeur absolue, ce qui justifie le maximum retenu.

### QB.2

> [!INDICATION]
> Dans le DTS5, repérez l’indice du boîtier et lisez les deux chiffres à l’aide du tableau du DTS6.

> [!INDICATION]
> Comparez séparément la température ambiante, la plage mesurable d’humidité et l’humidité ambiante admissible avec les conditions indiquées au DTS1.

#### Solution

Selon le DTS5, le DTTH fonctionne entre −40 °C et +60 °C, ce qui inclut les 28 °C demandés. Le boîtier est **IP65**. D’après le DTS6, le chiffre 6 indique l’étanchéité à la poussière et le chiffre 5 la protection contre les jets d’eau provenant de toutes les directions.

La plage de mesure s’étend de 0 à 100 % d’humidité relative (HR). La fiche fixe l’humidité ambiante admissible à **90 % HR au maximum, sans condensation**. **La température et la protection contre les jets conviennent. Un boîtier directement exposé aux 98 % HR annoncés au DTS1 serait hors des conditions d’utilisation spécifiées.**

L’indication de précision d’humidité du DTS5 est de ±2 points d’humidité relative à 25 °C sur la plage de 10 à 90 % HR. Pour juger un montage en gaine, il faut vérifier les conditions auxquelles le boîtier est exposé et la précision dans l’air effectivement mesuré.

### QB.3

> [!INDICATION]
> Lisez les signes aux deux entrées du comparateur pour retrouver la définition de l’écart.

> [!INDICATION]
> Traduisez la température trop basse d’hiver et la température trop haute d’été en comparaisons signées sur cet écart.

#### Solution

Inscrire **28 °C** comme consigne dans les deux schémas du DRS5. Le comparateur reçoit la consigne sur l’entrée `+` et la température intérieure $T_i$ sur l’entrée `−`.

$$\varepsilon = T_{\mathrm{consigne}}-T_i$$

- **En hiver**, le domaine admissible correspond à $\varepsilon \leq +1\,^\circ\mathrm{C}$. Sous 27 °C, on a **$\varepsilon > +1\,^\circ\mathrm{C}$**, ce qui demande davantage de chauffage.
- **En été**, le domaine admissible correspond à $\varepsilon \geq -1\,^\circ\mathrm{C}$. Au-dessus de 29 °C, on a **$\varepsilon < -1\,^\circ\mathrm{C}$**, ce qui demande de réduire ou de couper le chauffage.

Si le chauffage est déjà coupé en été, la maîtrise des apports thermiques demande un autre moyen d’action, par exemple la ventilation évoquée dans l’énoncé lorsque les conditions extérieures le permettent.

> [!METHODE]
> Vérifiez le signe d’un écart avec un exemple de température prise de part ou d’autre de la consigne. Ce test donne le sens de réaction attendu du correcteur.

### QB.4

> [!INDICATION]
> Dans le DRS6, suivez la sortie du comparateur jusqu’au bloc de décision. Cherchez un pictogramme qui représente un trajet différent à la montée et à la descente.

> [!INDICATION]
> Dans chaque scénario du DTS7, lisez les extrêmes de température et observez la fréquence des passages de l’état arrêté à l’état en marche.

#### Solution

Sur le DRS6, entourer **le bloc à pictogramme de boucle à deux seuils placé juste après le comparateur $\Sigma$**. Il commande la bascule du chauffage.

- **Scénario nº 1 (±0,1 °C).** La température simulée reste très proche de 28 °C, entre environ 27,9 et 28,1 °C. Le chauffage commute très fréquemment.
- **Scénario nº 2 (±1 °C).** La température simulée oscille entre environ 27 et 29 °C. Le chauffage commute nettement moins souvent.

**Retenir le scénario nº 2, à ±1 °C.** Il respecte la plage de température demandée dans la simulation et réduit les cycles marche-arrêt, donc les sollicitations des équipements. Le nombre de commutations renseigne sur l’usure. L’énergie consommée se détermine à partir de la puissance et des durées de marche.

Dans la simulation du scénario nº 2, le chauffage s’enclenche autour de 27 °C quand la serre refroidit et s’arrête autour de 29 °C quand elle se réchauffe. Entre les deux, l’état précédent est maintenu. Les périodes de marche et d’arrêt s’allongent par rapport au réglage serré.

> [!PIEGE]
> Le DTS7 montre le comportement du chauffage pour une température extérieure comprise entre environ 5 et 25 °C. Le DRS4 montre aussi des cas où la serre dépasse la limite d’été en l’absence de chauffage.

### QB.5

> [!INDICATION]
> Reliez l’origine de la chaleur aux besoins d’énergie achetée. Reliez le réglage du chauffage au nombre de manœuvres et à l’entretien des équipements.

#### Solution

**L’association de la récupération de chaleur et de la régulation présente un double intérêt.** Sur le plan environnemental, elle valorise une chaleur disponible sur le site et limite le recours à un chauffage d’appoint. Sur le plan économique, elle évite l’achat de l’énergie de chauffage que fournit la récupération. La régulation adapte le chauffage aux besoins et le réglage retenu limite les commutations, ce qui peut réduire les coûts d’entretien.

Le transmetteur peut également servir à adapter le débit de ventilation en fonction des mesures. Réserver les débits élevés aux périodes où ils sont nécessaires permet de limiter les besoins énergétiques de la ventilation.

## Bilan

- **Cadence et environnement.** Identifier l’horizon de comparaison, l’unité et la grandeur de référence avant d’appliquer un taux. En cinématique de convoyeur, passer d’une distance entre objets et d’un intervalle de passage à la vitesse demandée, puis distinguer cette demande de la vitesse produite par l’entraînement.
- **Transmission.** Délimiter les bits d’un caractère, vérifier le sens de lecture sur la liaison et remettre les données dans l’ordre des poids avant de changer de base. La signification d’un code se lit dans le document du système qui l’emploie.
- **Bilans d’énergie.** Tracer la frontière de l’installation, recenser les flux utiles qui la franchissent et préciser si le résultat porte sur une puissance, une énergie annuelle ou une recette. Pour arbitrer entre deux solutions, les comparer à service rendu identique.
- **Régulation.** Définir le signe de l’écart, identifier les seuils de basculement et comparer les réponses sur deux critères observables, les écarts de température et les commutations. Relier séparément le choix du capteur aux limites d’utilisation de sa fiche.
