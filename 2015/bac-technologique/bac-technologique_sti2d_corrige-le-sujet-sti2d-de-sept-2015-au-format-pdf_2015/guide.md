# Bac technologique STI2D — Corrigé — Le sujet STI2D de Sept 2015 au format Pdf 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-sti2d-de-sept-2015-au-format-pdf_2015/guide.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de la session 2015 dure quatre heures, avec calculatrice autorisée. Elle porte sur une maison près de Lyon et comprend deux parties indépendantes. La première étudie l’éclairage naturel du séjour par deux conduits de lumière. La seconde évalue un chauffe-eau solaire individuel (CESI) à appoint électrique, de son bilan énergétique à la régulation du circulateur.

La première partie se traite en environ une heure et la seconde en trois heures, selon les repères du sujet. Les conversions des Q1.3 et Q2.6 et l’identification des composants sont des points d’entrée directs. Réservez du temps pour le DR3 et les reports graphiques du DR2, puis faites une lecture complète du diagramme d’état avant de classer les quatre exemples. Pour vous entraîner, essayez chaque question avant d’ouvrir l’indication.

## Partie 1 — Le conduit de lumière

Cette partie passe d’une carte d’éclairement à un bilan annuel. La carte montre **où** le séjour reçoit de la lumière. Les tableaux d’usage permettent ensuite de déterminer **combien de temps** il faut allumer l’éclairage et **quelle énergie** cette utilisation demande.

**Rappel de cours.** Un flux lumineux $\Phi$ se mesure en lumens. Pour une surface d’aire $S$ qui reçoit ce flux uniformément, l’éclairement moyen s’exprime en lux.

$$E_v=\frac{\Phi}{S}$$

En un point du séjour, le facteur de lumière du jour compare l’éclairement naturel intérieur à l’éclairement extérieur horizontal simultané de référence par ciel couvert.

$$\mathrm{FLJ}=\frac{E_{\mathrm{int}}}{E_{\mathrm{ext}}}\times100\ \%$$

### Q1.1

> [!INDICATION]
> Situez le séjour sur le plan du rez-de-chaussée. Sur la première carte du DT1, suivez une ligne qui part de la fenêtre et s’en éloigne.

> [!INDICATION]
> Faites correspondre les valeurs lues près de la fenêtre et au fond de la pièce aux classes de la légende. Reliez le contraste à l’emplacement des ouvertures.

#### Solution

Dans le séjour, la figure 1 du DT1 indique des facteurs de lumière du jour (FLJ) d’environ 0,1 à 0,7 % dans des zones éloignées de la fenêtre. La légende les classe comme **insuffisants** sous 0,5 % et **faibles** entre 0,5 et 1 %. La petite fenêtre éclaire surtout ses abords et le séjour ne dispose d’aucune ouverture sur sa façade sud côté rue. **Une partie du séjour reçoit donc trop peu de lumière naturelle pour offrir un bon confort visuel.**

> [!METHODE]
> Une carte de FLJ décrit une grandeur locale. Deux points de la même pièce peuvent appartenir à des classes très différentes. Pour expliquer un inconfort, nommez la zone concernée et l’obstacle aux apports de lumière dans cette zone.

### Q1.2

> [!INDICATION]
> Suivez le trajet d’un rayon depuis la toiture jusqu’au plafond sur le DT2. Attribuez un rôle à chaque élément traversé.

#### Solution

En toiture, le **collecteur** capte la lumière du jour par une coupole. L’anneau de préassemblage permet le montage et la jupe assure l’étanchéité de la traversée. Le **convoyeur**, un tube à paroi réfléchissante, transmet la lumière vers le séjour par réflexions successives. Le **diffuseur**, placé au plafond, répartit le flux dans la pièce.

### Q1.3

> [!INDICATION]
> Rappelez-vous ce que mesure un lux et fixez la surface de comparaison à un mètre carré.

> [!INDICATION]
> Comparez le flux à recevoir avec celui d’un tube. Cherchez le plus petit nombre entier de tubes permettant d’atteindre l’objectif.

#### Solution

Un lux correspond à un lumen reçu par mètre carré. L’éclairement de 35 000 lx correspond donc à **35 000 lm par mètre carré**, soit 35 000 lm reçus sur une surface de 1 m² uniformément éclairée. Dans l’hypothèse où tout le flux des tubes atteint ce mètre carré, leur nombre $N$ doit satisfaire

$$N \ge \frac{35\,000}{3\,400}$$

Le quotient vaut environ 10,29. Il faut donc **11 tubes fluorescents pour 1 m²** dans cette comparaison idéale.

> [!PIEGE]
> La comparaison porte sur le flux reçu par 1 m². Dans une pièce réelle, la distribution de l’éclairement dépend aussi des luminaires, des surfaces et de la géométrie. Le nombre trouvé ici résulte du modèle posé pour le calcul.

### Q1.4

> [!INDICATION]
> Calculez d’abord la section circulaire en mètres carrés, puis le flux incident correspondant.

> [!INDICATION]
> Dans le DT3, suivez la colonne du bon diamètre. Le dessin indique la forme du diffuseur et permet de sélectionner son coefficient.

#### Solution

Pour un diamètre $d$ de 0,375 m, la section est

$$S=\frac{\pi d^2}{4}$$

Sa valeur est d’environ 0,11045 m². Le DT3 donne 81 % pour le collecteur, 91 % pour le diffuseur rond et 98 % pour un convoyeur de 0,60 à 1,20 m (les trois lignes correspondantes du DT3 donnent 98 % pour 375 mm). Le flux transmis vaut

$$F_t=E_{\mathrm{ext}}\,S\,T_1\,T_2\,\eta$$

$$F_t=35\,000\times \frac{\pi(0{,}375)^2}{4}\times0{,}81\times0{,}91\times0{,}98\ \mathrm{lm}$$

$$\boxed{F_t\approx2\,792\ \mathrm{lm}}$$

Cette valeur correspond à **un conduit**.

> [!METHODE]
> Convertissez le diamètre avant de l’élever au carré et multipliez les facteurs écrits sous forme décimale. Le produit des trois transmissions vaut environ 0,722. Il reste donc environ 72 % des 3 866 lm qui arrivent sur la section du conduit.

### Q1.5

> [!INDICATION]
> Relisez les deux cartes au même endroit, dans la zone du séjour la plus sombre à l’état initial. Utilisez la même légende pour les deux figures.

#### Solution

La figure 2 du DT1 montre que la zone du séjour qui était la plus sombre atteint désormais environ **3 à 7 % de FLJ** au voisinage des conduits. Elle passe ainsi des classes « insuffisant » ou « faible » aux classes « très bon » ou « excellent » près des apports. Des secteurs restent vers 1 à 2 %. **Les deux conduits corrigent le déficit principal du séjour.**

### Q1.6

> [!INDICATION]
> Dans les DT4 et DT5, sélectionnez les indicateurs liés à l’énergie et ceux liés au confort. Relevez les valeurs de la colonne annuelle.

> [!INDICATION]
> Identifiez dans la description de la maison le souhait d’aménagement que l’éclairage par la toiture permet de respecter.

#### Solution

À durée d’occupation identique de 2 695 h, les bilans annuels DT4 et DT5 donnent les évolutions suivantes.

| Indicateur annuel | Sans conduits | Avec deux conduits |
|---|---:|---:|
| Durée d’éclairage artificiel | 1 949 h | 1 262 h |
| Autonomie lumineuse affichée | 27 % | 53 % |
| Durée de confort | 1 133 h | 1 556 h |
| Consommation d’éclairage | 51 kWh | 34 kWh |

$$\Delta E = (51-34)\ \mathrm{kWh}$$

**L’économie annuelle est de 17 kWh**, soit environ un tiers de la consommation d’éclairage initiale. La durée d’éclairage artificiel baisse de 687 h et la durée de confort augmente de 423 h. Les cases mensuelles de consommation des DT4 et DT5 totalisent 45 et 27 kWh, et non 51 et 34 kWh comme les cases annuelles : l’économie de 17 kWh retient ces dernières, la somme mensuelle donnerait 18 kWh. La lumière est captée en toiture, ce qui préserve l’absence d’ouverture côté rue dans le séjour.

## Partie 2 — Le chauffe-eau solaire individuel (CESI)

L’étude suit le trajet de l’énergie depuis les capteurs jusqu’aux usages. Après le bilan solaire et la comparaison économique, elle porte sur le stockage dans le ballon, puis sur la commande du circulateur.

**Rappels de cours.** Dans une boucle à circulation forcée, le fluide transporte de la chaleur jusqu’à l’échangeur. Pour chauffer une masse d’eau sans changement d’état, multipliez sa masse par sa chaleur massique et par l’élévation de température. Pour passer d’une puissance constante $P$ à l’énergie consommée sur une durée $\Delta t$, utilisez la relation suivante.

$$E=P\,\Delta t$$

Avec la puissance en kW et la durée en heures, l’énergie s’exprime en kWh. Pour un diagramme d’état, identifiez d’abord l’état d’origine, puis les conditions de la transition et enfin l’action exécutée dans l’état d’arrivée.

### Q2.1

> [!INDICATION]
> Repérez dans le DT6 le trajet de la chaleur du soleil jusqu’à l’eau sanitaire. Identifiez aussi ce qui chauffe l’eau quand le soleil est insuffisant.

> [!INDICATION]
> Lisez le verbe de chaque exigence et associez-lui l’organe qui la satisfait dans le schéma.

#### Solution

Les cinq blocs à compléter sur le DR1 sont les suivants.

| Exigence du DR1 | Composant |
|---|---|
| Chauffer un fluide caloporteur | Capteur solaire thermique |
| Assurer la circulation de l’énergie | Pompe de circulation |
| Stocker l’eau froide et l’eau chaude | Ballon de stockage |
| Restituer l’énergie solaire | Échangeur solaire |
| Pallier l’insuffisance d’ensoleillement | Résistance électrique d’appoint |

> [!METHODE]
> Dans ce diagramme d’exigences, la relation « satisfy » relie un besoin exprimé par un verbe à un bloc qui le satisfait. Le fluide caloporteur, la sonde de température et l’unité de régulation sont déjà renseignés.

### Q2.2

> [!INDICATION]
> Repérez le serpentin et les deux raccordements du ballon au réseau sanitaire. Pour chaque couleur, suivez une conduite continue jusqu’à son prochain raccord.

#### Solution

Sur le DR2, le **capteur** est le panneau incliné à gauche. La **pompe** est sur la conduite de retour du circuit solaire, dans le groupe de transfert. Le **ballon** est la cuve à droite. Il contient la **résistance d’appoint**, figurée horizontalement, et l’**échangeur**, figuré par le serpentin inférieur.

| Couleur | Chemin à repasser sur le DR2 |
|---|---|
| Vert | Boucle fermée du caloporteur, du capteur au serpentin inférieur et retour au capteur par la pompe. |
| Rouge | Sortie d’eau chaude en haut du ballon jusqu’à l’entrée chaude du mitigeur thermostatique. |
| Bleu | Arrivée du réseau d’eau froide vers le bas du ballon par le groupe de sécurité, avec la dérivation vers l’entrée froide du mitigeur. |

> [!PIEGE]
> Dans le serpentin, l’eau glycolée échange de la chaleur à travers la paroi. La boucle verte reste fermée. Le seul mélange représenté a lieu au mitigeur entre l’eau chaude et l’eau froide sanitaires, en aval de leurs arrivées.

### Q2.3

> [!INDICATION]
> Pour chacun des deux transferts solaires, identifiez la source d’énergie, l’organe traversé et le milieu qui reçoit l’énergie.

#### Solution

Le **capteur solaire thermique** absorbe le rayonnement solaire et transmet de la chaleur au fluide caloporteur. L’**échangeur solaire** transfère, à travers la paroi du serpentin, la chaleur du caloporteur à l’eau sanitaire du ballon.

### Q2.4

> [!INDICATION]
> Lisez successivement la carte d’irradiation, l’abaque d’inclinaison et l’abaque d’orientation. Associez chaque lecture au facteur de la formule fournie.

> [!INDICATION]
> Choisissez la surface utile de chaque panneau dans le tableau du DT6. À partir des unités, déterminez si le produit obtenu est une énergie journalière ou une puissance.

#### Solution

Le DT6 donne une irradiation d’environ 3,9 kWh par mètre carré et par jour à Lyon. L’inclinaison de 45° donne $f_i\approx0{,}99$ et le relèvement indiqué sur le plan, d’environ 60° par rapport au sud, conduit à $f_o\approx0{,}78$. On applique aussi $f_c=0{,}90$.

$$E_s=\frac{1}{2} E f_i f_o f_c$$

$$E_s=\frac{1}{2}\times3{,}9\times0{,}99\times0{,}78\times0{,}90\ \mathrm{kWh\,m^{-2}\,j^{-1}}$$

$$\boxed{E_s\approx1{,}36\ \mathrm{kWh\,m^{-2}\,j^{-1}}}$$

La surface d’entrée est de 2,00 m² par capteur. L’énergie utile journalière des deux capteurs, obtenue avec la valeur non arrondie de $E_s$, est

$$E_{\mathrm{inst}}=E_s\,S_{\mathrm{tot}}$$

$$\boxed{E_{\mathrm{inst}}\approx5{,}42\ \mathrm{kWh\,j^{-1}}}$$

La puissance moyenne sur 24 h est d’environ **226 W**, obtenue en divisant 5,42 kWh par 24 h. Les données fournissent un bilan journalier.

Les coefficients lus sur les abaques restent approximatifs. Le facteur 1/2 vient directement de la formule donnée par l’énoncé : il n’est pas lu sur un abaque.

> [!PIEGE]
> La surface extérieure du panneau vaut 2,30 m², alors que sa surface utile d’entrée vaut 2,00 m². Les unités se simplifient par multiplication par la surface utile et donnent des kWh par jour. Une puissance moyenne suppose de préciser la durée retenue.

### Q2.5

> [!INDICATION]
> Situez l’installation existante par rapport au sommet de chacun des deux abaques du DT6. Examinez aussi ce qui arriverait en été si l’on augmentait la surface solaire.

#### Solution

L’alignement des capteurs sur le bâtiment favorise leur intégration architecturale, avec un facteur d’orientation d’environ 0,78. Le DT6 indique un maximum pour des capteurs **orientés plein sud et inclinés d’environ 40°**, avec $f_o$ et $f_i$ tous deux égaux à 1. Le gain d’orientation est ici le plus important, puisque le facteur d’inclinaison est déjà proche de 1. Une plus grande surface de capteurs augmenterait l’énergie récupérable, avec un risque accru d’excédent et de surchauffe en été.

> [!METHODE]
> Le facteur d’orientation passe d’environ 0,78 à 1 en visant le sud, alors que celui d’inclinaison ne progresse que d’environ 0,99 à 1. On peut donc prioriser l’orientation si l’intégration architecturale le permet.

### Q2.6

> [!INDICATION]
> Convertissez le volume en masse avec la masse volumique de l’eau. Calculez ensuite l’écart entre la température d’arrivée et la consigne donnée pour ce calcul.

> [!INDICATION]
> Utilisez la chaleur massique pour obtenir des joules, puis convertissez en kWh avant de passer au mois.

#### Solution

Un volume de 140 L d’eau correspond à 0,140 m³, soit une masse de 140 kg. L’écart entre 15 °C et 60 °C vaut 45 K. L’énergie à fournir chaque jour est

$$Q=mc\,\Delta T$$

$$Q=140\times4\,185\times45\ \mathrm{J}$$

$$Q=26\,365\,500\ \mathrm{J}$$

Avec 3 600 000 J par kWh, on obtient

$$\boxed{Q\approx7{,}32\ \mathrm{kWh\,j^{-1}}}$$

À consommation constante, en conservant les chiffres avant arrondi, il faut **219,71 kWh pour 30 jours**.

> [!PIEGE]
> La différence entre deux températures a la même valeur numérique en degrés Celsius et en kelvins. Pour établir le bilan de la famille, utilisez les 140 L consommés dans la journée. Le volume du ballon sert aux questions de stockage.

### Q2.7

> [!INDICATION]
> Pour un mois donné, demandez-vous quelle quantité de solaire peut satisfaire un besoin plafonné par la consommation de ce mois.

> [!INDICATION]
> Pour le taux annuel, additionnez d’abord les énergies utiles et les besoins. Comparez le résultat à la moyenne simple des pourcentages mensuels.

#### Solution

Pour chaque mois, on note $B$ le besoin et $S$ l’énergie solaire fournie. La part solaire réellement utilisée s’arrête au besoin du mois.

$$S_{\mathrm{utile}}=\min(S,B)$$

$$\mathrm{TCS}=\frac{S_{\mathrm{utile}}}{B}\times100\ \%$$

$$E_{\mathrm{appoint}}=B-S_{\mathrm{utile}}$$

| Période | Besoin (kWh) | Solaire fourni (kWh) | TCS (%) | Appoint (kWh) |
|---|---:|---:|---:|---:|
| Janvier | 267 | 75 | 28,1 | 192 |
| Février | 239 | 123 | 51,5 | 116 |
| Mars | 254 | 198 | 78,0 | 56 |
| Avril | 238 | 240 | 100 | 0 |
| Mai | 236 | 272 | 100 | 0 |
| Juin | 219 | 284 | 100 | 0 |
| Juillet | 223 | 326 | 100 | 0 |
| Août | 111 | 288 | 100 | 0 |
| Septembre | 224 | 234 | 100 | 0 |
| Octobre | 242 | 165 | 68,2 | 77 |
| Novembre | 247 | 80 | 32,4 | 167 |
| Décembre | 264 | 48 | 18,2 | 216 |
| **Année** | **2 764** | **2 333** | **70,2** | **824** |

Les besoins sont **entièrement couverts d’avril à septembre**. L’énergie solaire valorisée sur l’année vaut 1 940 kWh, ce qui couvre **70,2 % du besoin annuel**. Les 73 % affichés sur le DR3 correspondent à la moyenne des taux mensuels. Le besoin moyen du DR3 est d’environ 230 kWh par mois, proche de l’estimation de 220 kWh obtenue en Q2.6.

> [!METHODE]
> En juillet, 326 kWh sont fournis pour 223 kWh nécessaires. Le surplus du mois vaut 103 kWh et l’appoint est nul. En octobre, il manque 77 kWh après les apports solaires. Le tableau fait les bilans séparément mois par mois. Une moyenne de taux donne autant de poids à août qu’à janvier, malgré leurs besoins différents.

### Q2.8

> [!INDICATION]
> Écrivez un coût cumulé sous la forme investissement de départ plus coût de l’énergie par an multiplié par le nombre d’années.

> [!INDICATION]
> Choisissez deux dates éloignées pour tracer la droite. À chaque intersection avec une autre droite, regardez laquelle se trouve au-dessous après le croisement.

#### Solution

Le DT7 donne un coût d’énergie annuel de 107,12 € pour l’appoint électrique. Pour $x$ années de fonctionnement, le coût cumulé en euros est

$$C_{\mathrm{CESI}}(x)=2\,500+107{,}12x$$

Sur l’axe du DR3, 2012 correspond à la première année comptabilisée. Placer les points ci-dessous, puis tracer la droite qui les relie.

| Année | Nombre d’années comptabilisées | Coût cumulé (€) |
|---|---:|---:|
| 2012 | 1 | 2 607,12 |
| 2032 | 21 | 4 749,52 |

Le coût du chauffe-eau électrique classique est donné par

$$C_{\text{élec}}(x)=950+359{,}32x$$

Le surcoût initial de 1 550 € est compensé par une économie annuelle de 252,20 €, soit au bout d’environ **6,15 ans**. Sur le DR3, le CESI à appoint électrique devient moins coûteux vers **2018** que le chauffe-eau électrique classique et vers **2027** que le chauffe-eau au gaz. La droite du CESI à appoint gaz a une pente plus faible, de 57,68 €/an. Elle passe sous celle du CESI électrique vers **2021–2022**, selon la lecture du graphique.

> [!METHODE]
> L’ordonnée à l’origine de la droite modélise l’achat, et sa pente, le coût annuel. Une solution au prix initial plus élevé peut devenir moins chère si sa pente est assez faible. À la date d’égalité, les deux coûts cumulés coïncident. Les chiffres sont ceux du scénario à tarifs constants de l’épreuve.

### Q2.9

> [!INDICATION]
> Pour chacun des deux graphiques du DT8, utilisez la légende afin de comparer les trois phases pour un même appareil.

#### Solution

Sur les deux graphiques du DT8, les barres correspondant à l’**utilisation** dominent celles de la fabrication et de la fin de vie. L’utilisation est donc la phase la plus impactante, à la fois pour les émissions de CO₂ équivalent et pour la consommation d’énergie primaire non renouvelable sur le cycle de vie de 20 ans étudié.

### Q2.10

> [!INDICATION]
> Rassemblez les résultats de Q2.7 et Q2.8 pour l’économie. Pour l’environnement, classez les équipements pour chacun des deux indicateurs du DT8.

#### Solution

Le solaire réduit la dépense annuelle d’énergie et permet au CESI électrique de devenir moins coûteux que le chauffe-eau électrique à partir de 2018 et que le chauffe-eau gaz à partir de 2027, dans le scénario du DT7. L’investissement initial est plus élevé, un appoint reste nécessaire une partie de l’année et le CESI à appoint gaz devient moins coûteux à long terme.

Dans la comparaison du DT8, le CESI électrique présente **les plus faibles émissions de CO₂ équivalent**. En consommation d’énergie primaire non renouvelable, il se classe **troisième sur quatre**, devant le chauffe-eau électrique classique, derrière les deux solutions au gaz.

> [!METHODE]
> Un classement environnemental dépend de l’indicateur. La consommation d’énergie primaire non renouvelable renseigne sur les ressources mobilisées. Les émissions de CO₂ équivalent renseignent sur la contribution au changement climatique. Donnez les deux classements utiles avant de conclure.

### Q2.11

> [!INDICATION]
> Dans le paragraphe « Isolation » du DT9, cherchez les propriétés qui décrivent la géométrie de la couche et l’aptitude du matériau à conduire la chaleur.

#### Solution

Les deux paramètres manquants du bloc « isolation » sont **l’épaisseur**, de **31 mm**, et **la conductivité thermique** du polyuréthane, de **0,030 W·m⁻¹·K⁻¹**, d’après le DT9.

### Q2.12

> [!INDICATION]
> Décomposez le solide isolant en une couronne latérale et deux fonds pleins. Distinguez le rayon de la paroi extérieure de celui qui délimite le vide intérieur.

> [!INDICATION]
> Calculez d’abord le volume d’isolant. Utilisez pour la masse la masse volumique du matériau indiqué par le DT9.

#### Solution

Le rayon extérieur $R$ vaut 0,300 m. Le rayon intérieur $r$ est obtenu en retranchant 0,031 m, soit 0,269 m. La couronne latérale est comptée sur la hauteur $H$ de 1,20 m, puis on ajoute les deux disques d’extrémité d’épaisseur $e$.

$$V_{\mathrm{isolant}}=\pi H(R^2-r^2)+2\pi R^2 e$$

$$m_{\mathrm{isolant}}=\rho_{\mathrm{isolant}}\,V_{\mathrm{isolant}}$$

Avec la masse volumique de 40 kg·m⁻³ donnée par le DT9, on trouve

$$m_{\mathrm{isolant}}=40\pi\left[1{,}20(0{,}300^2-0{,}269^2)+2\times0{,}300^2\times0{,}031\right]\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{isolant}}\approx3{,}36\ \mathrm{kg}}$$

Pour construire la couronne latérale, on déduit une aire de rayon $r$ d’une aire de rayon $R$. Aux extrémités, les deux disques isolants couvrent toute la section. Le volume obtenu est d’environ 0,0840 m³.

> [!PIEGE]
> Pour la paroi latérale, soustrayez les aires des deux disques avant de multiplier par la hauteur. Le volume de la couronne vaut environ 0,0665 m³. Les deux fonds pleins ajoutent environ 0,0175 m³. La hauteur de 1,20 m se mesure entre les fonds sur le dessin.

### Q2.13

> [!INDICATION]
> Convertissez un jour en secondes puis lisez l’ordonnée sur la courbe de déperdition, dont l’axe vertical est gradué en Wh.

> [!INDICATION]
> À écart de température donné, cherchez comment faire augmenter la résistance thermique de la couche.

#### Solution

À l’abscisse de 86 400 s, soit 24 h, la courbe des pertes cumulées du DT9 indique **environ 2 550 Wh**, soit 2,55 kWh. Pour diminuer ces pertes et la constante de refroidissement $C_r$, le constructeur peut **augmenter l’épaisseur de l’isolant** ou **choisir un matériau de conductivité thermique plus faible**. En augmentant l’épaisseur, il faut tenir compte de l’évolution de la surface extérieure d’échange.

Pour une paroi plane d’épaisseur $e$ et de conductivité $\lambda$, la résistance thermique ramenée à l’unité de surface vérifie

$$R_{\mathrm{th,s}}=\frac{e}{\lambda}$$

Ce modèle explique l’effet des deux réglages. Dans la simulation, la courbe de température du ballon décroît à partir de 60 °C. La valeur de 2,55 kWh est la lecture du graphique des pertes cumulées.

> [!METHODE]
> La constante de refroidissement caractérise une perte journalière ramenée à un litre et à un degré d’écart entre eau et local. Une comparaison à volume et écart de référence identiques associe une perte plus faible à une meilleure valeur de la constante.

### Q2.14

> [!INDICATION]
> Vérifiez quelle unité fonctionnelle est commune aux deux graphiques sur les matériaux. Cherchez une solution qui réduit les deux indicateurs par rapport à l’isolant d’origine.

#### Solution

On peut proposer de la **ouate de cellulose insufflée**. Pour 1 m² d’isolant et une même résistance thermique de 5 m²·K·W⁻¹, le DT8 lui attribue une contribution à l’effet de serre et une consommation d’énergie primaire non renouvelable inférieures à celles du polyuréthane. La comparaison se fait à résistance thermique égale. L’épaisseur nécessaire et l’intégration autour du ballon restent à vérifier.

> [!METHODE]
> Pour 1 m² et la résistance thermique fixée par le DT8, les barres de la ouate et du polyuréthane sont respectivement proches de −10 et de +14 kg de CO₂ équivalent. En énergie primaire non renouvelable, elles sont proches de 20 et de 118 kWh. Ces lectures permettent de justifier le choix sur les deux critères à service thermique comparable.

### Q2.15

> [!INDICATION]
> Sur le DT10, comparez le régime de la pompe quand l’écart de température augmente le matin puis quand il diminue dans l’après-midi.

> [!INDICATION]
> Repérez séparément le seuil qui déclenche le pompage et celui au-dessous duquel il s’arrête. Interprétez la zone intermédiaire.

#### Solution

On pose $\Delta T=T_{\mathrm{cap}}-T_{\mathrm{bal}}$. Sur la journée type du DT10, la pompe reste arrêtée le matin tant que l’écart reste sous le seuil de démarrage de 7 °C. Elle démarre à **100 %** lorsque ce seuil est franchi. Lorsque l’écart redescend de 7 à 3 °C, le régime de rotation baisse progressivement de **100 % à 30 %**, puis la pompe s’arrête sous le seuil de 3 °C.

Le démarrage attend un écart favorable au transfert de chaleur. La réduction du régime prolonge les échanges lorsque l’apport solaire faiblit, et l’arrêt évite une dépense électrique pour un gain thermique trop faible. Les deux seuils limitent les cycles marche-arrêt.

Dans le domaine intermédiaire, le DT11 utilise une loi affine pour la fraction $u$ de commande, avec $\Delta T$ exprimé en degrés Celsius.

$$u=0{,}175\,\Delta T-0{,}225$$

Cette loi rejoint les niveaux de 100 % à 7 °C et de 30 % à 3 °C. Les deux seuils déterminent quand elle s’applique. En production normale, l’atteinte de la consigne de 65 °C du diagramme provoque également l’arrêt du pompage.

> [!METHODE]
> Le démarrage et l’arrêt utilisent des seuils distincts. C’est une hystérésis. Dans la plage intermédiaire, une pompe déjà en production peut continuer au régime réduit alors qu’une pompe arrêtée attend que l’écart remonte au seuil de démarrage.

### Q2.16

> [!INDICATION]
> Sur le graphe supérieur, associez chaque hauteur à la courbe de la vitesse imposée. Relevez le débit à cette intersection.

> [!INDICATION]
> Descendez à la même abscisse dans le graphe inférieur. Pour le pourcentage d’économie, identifiez la puissance prise comme référence.

#### Solution

Pour chaque vitesse, tracer une horizontale depuis la hauteur imposée jusqu’à la courbe de hauteur correspondante. Reporter verticalement le débit ainsi obtenu sur la courbe de puissance de la même vitesse, puis lire la puissance en ordonnée.

| Vitesse | Point du diagramme de hauteur (débit, hauteur) | Point du diagramme de puissance (débit, puissance) |
|---|---|---|
| Maximale | (≈ 2,0 m³/h, 3,6 m CE) | (≈ 2,0 m³/h, 0,080 kW) |
| Minimale | (≈ 1,2 m³/h, 1,3 m CE) | (≈ 1,2 m³/h, 0,044 kW) |

$$g=\frac{P_{\max}-P_{\min}}{P_{\max}}\times100\ \%$$

Pour une baisse de puissance de 36 W par rapport à 80 W, **l’économie relative est de 45 %**.

> [!PIEGE]
> Chaque graphique partage la même abscisse, le débit volumique. La hauteur se lit en mètres de colonne d’eau, puis seule l’abscisse est reportée. Pour une baisse relative au régime maximal, le dénominateur est 80 W.

### Q2.17

> [!INDICATION]
> Reliez énergie électrique, puissance et durée de marche. Indiquez la condition qui permet de transposer directement le pourcentage de Q2.16 à une énergie.

#### Solution

Pour une même durée de marche, le régime minimal consomme **45 % d’énergie électrique de moins** que le régime maximal aux deux points étudiés. Le gain de la régulation sur une journée dépend des durées d’arrêt et de marche ainsi que de la répartition des régimes.

> [!METHODE]
> Sur une heure constante, 80 W correspondent à 80 Wh absorbés, et 44 W à 44 Wh. Le gain est alors de 36 Wh. Sur une journée, faites un bilan des durées à chaque régime si elles sont connues.

### Q2.18

> [!INDICATION]
> Dans le graphe de situation extrême, comparez les températures pendant les cycles de protection du capteur et durant la circulation du soir. Identifiez à chaque fois le milieu le plus chaud.

#### Solution

**Non.** Le transfert peut aussi se faire **du ballon vers le capteur**. En situation de fort ensoleillement, la pompe peut d’abord évacuer la chaleur du capteur vers le ballon, sous la limite de sécurité de 85 °C du ballon. Quand le capteur devient ensuite plus froid que le ballon, la circulation peut extraire de la chaleur du ballon et la dissiper par le capteur. Le sens du transfert thermique est alors inversé.

Le DT10 illustre des cycles de protection autour de 120 °C et 110 °C. En mode de protection du capteur, la circulation reprend au seuil haut si le ballon peut recevoir de la chaleur. Elle cesse après une baisse de 10 °C ou à la limite de sécurité du ballon.

> [!METHODE]
> Le transfert se fait du milieu le plus chaud vers le plus froid, quelle que soit la circulation retenue pour le fluide. Le soleil chauffe le capteur pendant la journée. Le soir, le capteur devenu plus froid peut servir à évacuer la chaleur du ballon.

### Q2.19

> [!INDICATION]
> Sur le DR4, suivez les branches successives à partir de l’acquisition des sondes. Relevez les trois destinations et les conditions symboliques.

> [!INDICATION]
> Remplacez les paramètres de seuil à l’aide des DT10 et DT11. Lisez les inégalités sur le DR4 pour traiter également les cas à la limite.

#### Solution

Depuis l’état « Acquérir tensions capteurs », les gardes du DR4 se testent dans l’ordre suivant. Dans chaque ligne, toutes les conditions indiquées doivent être vérifiées.

| Macro-état d’arrivée | Conditions à inscrire sur la transition |
|---|---|
| Production d’eau chaude sanitaire | $T_{\mathrm{cap}}-T_{\mathrm{bal}}>7\,^\circ\mathrm C$ et $T_{\mathrm{bal}}<65\,^\circ\mathrm C$ et $T_{\mathrm{cap}}<120\,^\circ\mathrm C$ |
| Gestion des surchauffes | $T_{\mathrm{cap}}\ge120\,^\circ\mathrm C$ et $T_{\mathrm{bal}}<85\,^\circ\mathrm C$ |
| Refroidissement | $T_{\mathrm{bal}}>65\,^\circ\mathrm C$ et $T_{\mathrm{bal}}-T_{\mathrm{cap}}>2\,^\circ\mathrm C$ |

Si aucune de ces gardes ne s’applique, le système revient à l’acquisition, **pompe arrêtée**.

> [!PIEGE]
> Une garde composée avec « && » exige que toutes ses conditions soient vraies. Dans le DR4, la gestion des surchauffes est accessible à 120 °C exactement. Pour la production, le test du seuil de démarrage est strictement supérieur à 7 °C. La limite de sécurité à 85 °C du ballon se distingue de la consigne de 65 °C du diagramme.

### Q2.20

> [!INDICATION]
> Pour chacun des couples de températures, appliquez les tests de Q2.19 dans leur ordre. Déterminez ensuite l’action de la pompe à l’entrée dans le mode sélectionné.

#### Solution

| Point | $T_{\mathrm{cap}}$ | $T_{\mathrm{bal}}$ | État ou macro-état et action |
|---|---:|---:|---|
| 1 | 20 °C | 32 °C | **Acquérir tensions capteurs.** L’écart vaut −12 °C et le ballon est sous 65 °C. La pompe reste arrêtée et les sondes sont lues. |
| 2 | 55 °C | 43 °C | **Production d’eau chaude sanitaire.** L’écart de 12 °C dépasse le seuil de démarrage et le ballon est sous sa consigne. Pompe en marche à 100 %, transfert vers le ballon. |
| 3 | 121 °C | 65 °C | **Gestion des surchauffes.** Le capteur franchit 120 °C et le ballon est sous 85 °C. La pompe démarre pour refroidir le capteur. |
| 4 | 67 °C | 70 °C | **Refroidissement.** Le ballon dépasse 65 °C et le capteur est plus froid de 3 °C. La pompe se met en marche à l’entrée du macro-état pour refroidir le ballon. |

Le tableau donne l’action à l’entrée de chaque mode. Dans le macro-état de refroidissement, le DT11 prévoit un pompage initial à 100 %. La garde interne d’arrêt imprimée y est déjà vraie pour le point 4 et ne permet pas de déduire une durée de pompage à partir de ce seul couple de températures.

### Q2.21

> [!INDICATION]
> Associez chaque mode à l’effet qu’il recherche, puis reliez cet effet à la consommation d’électricité ou à la durée de vie de l’installation.

#### Solution

L’unité de régulation utilise les mesures des sondes pour faire circuler le caloporteur lorsque l’échange thermique est utile. Elle adapte la vitesse à l’écart de température et arrête la pompe lorsque le gain est insuffisant, ce qui réduit sa consommation électrique. Les modes de protection limitent les surchauffes du capteur et du ballon, protègent le fluide glycolé et contribuent à prolonger la durée de vie du système.

### Q2.22

> [!INDICATION]
> Reprenez les quatre objectifs du préambule et choisissez pour chacun un résultat de l’étude. Faites apparaître le rôle de l’appoint dans votre conclusion.

#### Solution

**Le CESI à appoint électrique est adapté aux besoins étudiés de cette famille.** Il s’intègre à la maison et couvre entièrement, par le solaire, la demande d’avril à septembre. Sur l’ensemble de l’année, il couvre environ 70 % du besoin par le solaire, l’appoint assurant le complément. Dans le scénario étudié, il réduit les émissions de CO₂ équivalent et devient moins coûteux que les chauffe-eau classiques après plusieurs années. L’isolation limite les pertes de stockage et peut être améliorée. Le circulateur à vitesse variable et les modes de protection optimisent les échanges et protègent le fluide caloporteur.

## Bilan

Les deux conduits améliorent le FLJ dans les zones sombres et économisent **17 kWh d’éclairage par an** d’après les totaux du dossier. Le CESI valorise **1 940 kWh solaires par an** et nécessite **824 kWh d’appoint**. Les méthodes transposables sont le bilan de flux, la comparaison de coûts cumulés, le calcul de pertes de stockage et la lecture des gardes d’une régulation.


Pour refaire un bilan de couverture solaire, commencez par déterminer l’énergie solaire utile à chaque période. Ramenez ensuite la somme des énergies utiles à la somme des besoins. Sur le graphique des coûts, repérez l’ordonnée initiale, identifiez la pente et interprétez chaque point d’intersection sur la période étudiée.

Pour réviser la lecture technique, reprenez les reports entre courbes hauteur-débit et puissance-débit de Q2.16. Testez ensuite les gardes de Q2.19 avec des températures juste de part et d’autre des seuils. Vous vérifierez ainsi le rôle de l’hystérésis et la différence entre protection du capteur et refroidissement du ballon.
