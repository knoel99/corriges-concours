# Bac technologique STI2D — 10 - Système de mesurage Bluelab Guardian Monitor Connect - SIN 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3df057a40c5ddf642f4f1e7eac0ada3a5a0723b1#diff-80ccf217e4479280b3ae7637db4b3b398c75690c44b0d5461f02fee4ece4f38b) |

## Présentation du sujet

Cet oral de contrôle de STI2D, session 2024, porte le code 2024-19-SIN. Il prévoit une heure de préparation avec calculatrice autorisée, puis vingt minutes d’interrogation. Les dix premières minutes servent à exposer les conclusions de l’étude de cas.

La ferme aquaponique étudiée associe culture végétale et élevage de poissons. Le moniteur Bluelab Guardian Monitor Connect enregistre les mesures sur l’eau et permet de les consulter à distance. La première partie relie les enjeux du développement durable aux dépenses électriques et au projet photovoltaïque. La seconde suit les mesures depuis leur conversion en codes numériques jusqu’à leur transmission, puis dresse le bilan des solutions pour la ferme.

Les calculs de consommation et de conversion sont courts. Pendant la préparation, consacrer du temps à la lecture du plan et du chronogramme, puis reporter les valeurs relevées à côté de leur justification. Pour l’exposé, chaque résultat peut être relié à un besoin concret de la ferme, comme alimenter les pompes en continu ou détecter une dérive du pH.

## Partie relative aux enseignements communs

Le bilan énergétique commence par les durées de fonctionnement des pompes. Il permet ensuite de chiffrer la dépense et de comparer le besoin journalier à la production photovoltaïque.

### Q1

> [!INDICATION]
> Relier chacun des trois piliers à un effet concret du projet décrit. Examiner le cycle de l’eau, la commercialisation et l’implantation de la ferme.

#### Solution

- **Pilier environnemental.** L’eau chargée en déjections des poissons rejoint les cultures. Les bactéries transforment l’ammonium en nitrates, absorbés par les plantes. L’eau est renvoyée aux poissons. La recirculation réutilise l’eau et la récupération des nutriments limite le recours aux engrais.
- **Pilier économique.** Une ferme proche de ses débouchés peut vendre directement sa production. Le trajet des produits est plus court, ce qui réduit les frais de transport et soutient l’activité économique locale.
- **Pilier social.** La possibilité d’implanter la ferme en ville ou à proximité rapproche la production alimentaire des habitants. La vente directe améliore l’accès à des produits locaux et crée un lien entre producteurs et consommateurs.

> [!METHODE]
> Pour justifier un pilier, partir d’un fait du dossier et préciser son effet. Un même choix, comme l’implantation près de la ville, peut avoir un effet sur les coûts de livraison et sur les relations entre producteurs et habitants.

### Q2

> [!INDICATION]
> Pour chaque pompe, déterminer la durée réelle de fonctionnement sur trente jours. Séparer les régimes continus des régimes par cycles.

> [!INDICATION]
> Choisir les unités de puissance et de temps qui donnent directement une énergie en kilowattheures. Pour la pompe de relevage, expliciter la fréquence de cycle retenue.

#### Solution

La puissance électrique $P$ est l’énergie consommée par unité de temps. Pour une puissance constante, l’énergie pendant la durée $t$ vaut

$$E=P\,t$$

L’utilisation de kilowatts et d’heures donne des kilowattheures. On divise donc les puissances du DTR1 par 1 000.

La pompe à eau principale et la pompe à air tournent toutes les deux en continu.

$$t_{\mathrm{continu}}=30\times24\,\mathrm{h}$$

La pompe à eau des tables à marées fonctionne quatre fois quinze minutes par jour.

$$t_{\text{marées}}=30\times4\times\frac{15}{60}\,\mathrm{h}$$

Le DTR1 indique un cycle de vingt minutes pour la pompe de relevage. Avec l’hypothèse d’un cycle par jour,

$$t_{\mathrm{relevage}}=30\times\frac{20}{60}\,\mathrm{h}$$

| Pompe | Puissance (kW) | Durée sur 30 jours (h) | Énergie (kWh) |
| --- | ---: | ---: | ---: |
| À eau principale | 0,155 | 720 | 111,60 |
| À eau des tables à marées | 0,045 | 30 | 1,35 |
| De relevage pour la minéralisation | 0,250 | 10 | 2,50 |
| À air | 0,400 | 720 | 288,00 |

$$E_{\mathrm{mois}}=(111{,}60+1{,}35+2{,}50+288{,}00)\,\mathrm{kWh}$$

$$\boxed{E_{\mathrm{mois}}=403{,}45\,\mathrm{kWh}}$$

> [!METHODE]
> Si le nombre de cycles de relevage est connu, multiplier l’énergie d’un cycle par ce nombre. Un cycle représente $0{,}250\times(20/60)\,\mathrm{kWh}$, soit environ 0,0833 kWh. Les trois autres pompes totalisent 400,95 kWh sur le mois.

### Q3

> [!INDICATION]
> Lire l’ordonnée de la courbe à l’année demandée. Mettre le prix dans l’unité qui permettra de chiffrer la dépense en euros.

> [!INDICATION]
> Pour obtenir un taux d’augmentation, rapporter l’écart à la valeur choisie comme point de départ de la comparaison.

#### Solution

Sur le DTR2, reporter la valeur de la courbe à l’abscisse 2030 sur l’axe des prix. La lecture donne environ 27,3 centimes par kilowattheure. Un euro valant cent centimes, le prix pris dans le calcul est de 0,273 €/kWh.

La Q3 utilise la consommation annuelle fournie, soit 4 922 kWh.

$$C_{2030}=E_{\mathrm{an}}\,p_{2030}$$

$$C_{2030}\approx (4\,922\times0{,}273)\,\text{euros}$$

$$\boxed{C_{2030}\approx 1\,344\,\text{euros}}$$

La dépense de départ est celle de 2018, 802,32 €. Le numérateur du taux représente l’augmentation en euros. Garder le produit intermédiaire du calcul précédent pour déterminer le taux.

$$\tau=\frac{C_{2030}-C_{2018}}{C_{2018}}$$

$$\tau\approx\frac{1\,343{,}706-802{,}32}{802{,}32}$$

Le quotient vaut environ 0,675. Exprimé en pourcentage,

$$\boxed{\tau\approx 67{,}5\,\%}$$

> [!METHODE]
> Lorsqu’un prix est lu sur un graphique, la précision de la dépense et du taux dépend de celle de cette lecture. Écrire la valeur lue permet de justifier les arrondis.

### Q4

> [!INDICATION]
> L’irradiation donne l’énergie solaire reçue sur un mètre carré. Utiliser le rendement pour passer à l’énergie électrique fournie sur cette même surface.

> [!INDICATION]
> Relier ensuite la production par mètre carré à la production de toute la surface, puis imposer le besoin journalier à couvrir.

#### Solution

Le rendement $\eta$ est le rapport de l’énergie électrique délivrée à l’énergie solaire reçue. Sur un mètre carré, l’énergie électrique produite dans la journée s’obtient donc en appliquant le rendement à l’irradiation journalière $H_j$.

$$e_{\mathrm{PV}}=\eta H_j$$

Avec 14 % de rendement et 3 kWh/m² reçus en une journée d’après le DTR1,

$$e_{\mathrm{PV}}=0{,}14\times3\,\mathrm{kWh\cdot m^{-2}}$$

$$\boxed{e_{\mathrm{PV}}=0{,}42\,\mathrm{kWh\cdot m^{-2}}}$$

Pour des panneaux d’aire totale $S$, la production journalière est

$$E_{\mathrm{PV}}=S\,e_{\mathrm{PV}}$$

La surface minimale permet de produire exactement l’énergie journalière consommée $E_j$, avec l’irradiation donnée.

$$S_{\min}=\frac{E_j}{e_{\mathrm{PV}}}$$

$$S_{\min}=\frac{13{,}5\,\mathrm{kWh}}{0{,}42\,\mathrm{kWh\cdot m^{-2}}}$$

$$\boxed{S_{\min}\approx 32{,}1\,\mathrm{m^2}}$$

> [!METHODE]
> Vérifier l’unité par le quotient. En divisant des kilowattheures par des kilowattheures par mètre carré, on obtient des mètres carrés.

### Q5

> [!INDICATION]
> Repérer le rectangle hachuré sur le plan d’implantation. Pour la dimension sans cote directe, chercher deux cotes ayant la même extrémité.

#### Solution

Le rectangle hachuré du DTR3 occupe 12,00 m dans le sens de la hauteur du plan. À l’horizontale, la cote totale part du bord gauche et la cote de 15,75 m part du bord droit de la zone hachurée. Les deux cotes se terminent au bord droit du plan.

$$l_{\mathrm{zone}}=(22{,}00-15{,}75)\,\mathrm{m}$$

La zone fait 6,25 m de large. Son aire vaut

$$S_{\mathrm{zone}}=12{,}00\times 6{,}25\,\mathrm{m^2}$$

$$\boxed{S_{\mathrm{zone}}=75{,}0\,\mathrm{m^2}}$$

**Les 40 m² de panneaux tiennent dans la zone au regard des surfaces.** Leur production dans le modèle de la Q4 vaut

$$E_{\mathrm{PV}}=40\,\mathrm{m^2}\times0{,}42\,\mathrm{kWh\cdot m^{-2}}$$

Les **16,8 kWh produits sur la journée** couvrent les 13,5 kWh consommés dans le bilan journalier.

## Partie relative à l'enseignement spécifique

Un convertisseur analogique-numérique associe un code à la tension issue de la chaîne de mesure. La liaison série envoie les données au module XBee, puis la liaison ZigBee les transmet vers le PC via le Connect Stick.

### Q6

> [!INDICATION]
> Relever la résolution du CAN dans le DTR4. Déterminer combien de codes différents sont représentables avec ce nombre de bits.

> [!INDICATION]
> Le quantum est la largeur d’un intervalle de conversion. Diviser l’étendue de tension par le nombre d’intervalles.

#### Solution

Le PIC18F4423 possède un **CAN de 12 bits**. Avec $n$ bits, chacun ayant deux états possibles, le nombre de codes est

$$N=2^n$$

Il y a donc 4 096 intervalles de quantification. Pour la plage de 0 à 5 V retenue ici, la largeur d’un intervalle est

$$q=\frac{V_{\mathrm{ref}+}-V_{\mathrm{ref}-}}{N}$$

$$q=\frac{5\,\mathrm{V}}{4\,096}$$

$$\boxed{q\approx 1{,}22\,\mathrm{mV}}$$

> [!METHODE]
> À étendue de tension fixée, un bit supplémentaire double le nombre de codes et divise le quantum par deux. Chaque code représente alors un intervalle de tension plus étroit.

### Q7

> [!INDICATION]
> Quel est le premier code disponible du CAN ? Pour l’écriture en hexadécimal, combien de bits correspondent à un chiffre ?

#### Solution

Avec 4 096 codes commençant à zéro, le dernier code s’obtient en retranchant un au nombre de codes.

$$N_{\max}=2^{12}-1$$

$$\boxed{N_{\max}=4\,095}$$

Le mot correspondant contient douze bits à 1, soit les trois groupes 1111 1111 1111. Un groupe 1111 a pour valeur $8+4+2+1$, soit 15. En hexadécimal, le chiffre de valeur 15 est F. **La plus grande valeur est donc 4 095 en décimal et 0xFFF en hexadécimal.**

### Q8

> [!INDICATION]
> Utiliser la figure 3 pour repérer le front de départ et l’écart entre les curseurs. Découper la trame en créneaux de durée identique.

> [!INDICATION]
> Le DTR5 et la figure 4 précisent le poids du premier bit de données. Pour le débit, déterminer combien de créneaux de bit passent en une seconde.

#### Solution

Le signal est au niveau logique 1 au repos. Le premier front descendant marque le début du START au niveau 0. Les curseurs encadrent ce premier bit et donnent environ 104 µs. À partir du front de départ, on reporte cette durée à chaque créneau, y compris quand le tracé conserve le même niveau sur plusieurs bits.

| Créneau | START | B0 | B1 | B2 | B3 | B4 | B5 | B6 | B7 | STOP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Niveau relevé sur la figure 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

D’après la figure 4, la transmission des données commence par le bit de poids faible $B_0$. Dans l’écriture usuelle, le bit de poids fort $B_7$ se place à gauche. On obtient **01000001 en binaire**. Les poids des bits à 1 sont ceux de $B_6$ et $B_0$.

$$N=2^6+2^0$$

$$\boxed{N=65}$$

Le format comporte un bit de START, huit bits de données et un bit de STOP. Avec dix créneaux de 104 µs, la durée d’un caractère est d’environ 1,04 ms. À la base de temps de 200 µs par division, cela représente environ 5,2 divisions.

Le débit binaire est l’inverse de la durée $T_b$ d’un créneau.

$$D=\frac{1}{T_b}$$

$$D\approx\frac{1}{104\times10^{-6}\,\mathrm{s}}$$

$$D\approx 9{,}62\times10^3\,\mathrm{bit\cdot s^{-1}}$$

Cette lecture confirme le débit nominal de **9 600 bit/s**.

> [!METHODE]
> Sur un plateau, relever le niveau au milieu de chaque créneau. Un plateau peut porter plusieurs bits identiques. Pour calculer la valeur de l’octet, additionner uniquement les poids des bits de données qui valent 1.

### Q9

> [!INDICATION]
> Associer chaque ligne de la table des fréquences du DTR6 à la région indiquée. Mettre cette information en relation avec les débouchés du fabricant.

#### Solution

La figure 6 du DTR6 donne les bandes radio de ZigBee.

| Région indiquée dans le DTR6 | Bande (MHz) | Débit binaire indiqué (kbit/s) |
| --- | --- | ---: |
| Europe | 868 à 868,6 | 20 |
| États-Unis | 902 à 928 | 40 |
| Toutes les régions | 2 400 à 2 483,50 | 250 |

Bluelab vise le marché international. **La bande de 2,4 GHz est indiquée pour toutes les régions dans le DTR6**, ce qui permet au fabricant d’utiliser la même bande pour ses moniteurs sur ses différents marchés. Le tableau indique aussi seize canaux dans cette bande.

> [!METHODE]
> Distinguer la fréquence porteuse, exprimée ici en gigahertz, du débit de données, exprimé en bits par seconde. Les 9 600 bit/s de la Q8 concernent la liaison série locale entre le PIC et le module XBee.

### Q10

> [!INDICATION]
> Pour chaque solution étudiée, partir d’un besoin de la ferme. Associer à ce besoin un résultat technique et un effet concret sur le fonctionnement ou les dépenses de l’exploitation.

> [!INDICATION]
> Comparer les horaires de fonctionnement des pompes et de production des panneaux. À quel moment un excédent journalier de production doit-il être disponible pour assurer la continuité ?

#### Solution

L’élevage et les cultures partagent la même eau. Une dérive de la température, du pH ou de la conductivité doit être repérée pour que l’exploitant puisse intervenir. **Le moniteur facilite cette surveillance** en mesurant et en enregistrant les trois grandeurs. Le Connect Stick reçoit les relevés par ZigBee et les fournit au poste informatique distant par USB. La faible consommation et le débit adapté à de petits messages de capteurs rendent ZigBee pertinent pour transmettre ces relevés.

La recirculation de l’eau valorise les nutriments issus des poissons et limite les renouvellements d’eau. La pompe à eau principale et la pompe à air représentent à elles deux 399,60 kWh sur les 403,45 kWh du bilan mensuel de la Q2. Leur fonctionnement permanent impose d’assurer la continuité de l’alimentation électrique.

**Le photovoltaïque peut réduire le recours à l’électricité achetée.** La zone disponible permet d’implanter les 40 m² prévus. Avec l’irradiation retenue, ils peuvent fournir 16,8 kWh en une journée pour un besoin de 13,5 kWh. Pour assurer l’autonomie en exploitation, il faut aussi couvrir la nuit et les périodes de faible production solaire, par exemple avec un stockage dimensionné à partir du profil de consommation et de production.

## Bilan

- **Énergie et coût.** Calculer la durée réelle de service de chaque appareil, appliquer $E=P\,t$ dans des unités cohérentes et additionner les énergies. Pour une augmentation relative, utiliser le coût de départ au dénominateur.
- **Photovoltaïque.** Passer de l’irradiation à la production surfacique avec le rendement. Tester la surface nécessaire par le bilan énergétique et la surface disponible par le plan. Pour juger de l’autonomie continue, examiner à quels moments l’énergie est produite et consommée.
- **Numérisation et transmission.** Revoir le lien entre résolution, quantum et codes. Sur une trame série, repérer les bits de début et de fin, lire le rang des bits de données selon le protocole et obtenir le débit par l’inverse de la durée d’un bit.
- **Synthèse orale.** Appuyer chaque conclusion sur un résultat de l’étude. La centrale de mesure aide à surveiller le milieu aquaponique et les panneaux peuvent couvrir les besoins du bilan journalier étudié.
