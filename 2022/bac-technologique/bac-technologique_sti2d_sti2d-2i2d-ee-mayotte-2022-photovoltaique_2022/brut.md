# Bac technologique STI2D — 2I2D, Énergies et Environnement · Mayotte 2022 · Centrale photovoltaïque de Porette de Nérone · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/839e659119f3490d61c82b5577920032910f8f32#diff-2d59aee99b402c884007be186a9b96d98c1857372e6932e6324bac1d9ef99001) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la centrale photovoltaïque de Porette de Nérone, en Corse. La partie commune, prévue sur 2 h 30 et notée sur 12 points, porte sur l’implantation, l’orientation des panneaux et la chaîne de production électrique. À l’examen, les parties 1, 2, 3 et 6 sont obligatoires. On traite au choix la partie 4 sur l’ancrage ou la partie 5 sur la mesure du vent. Les deux options sont corrigées ici.

Les quatre parties A à D de l’enseignement spécifique Énergies et Environnement sont obligatoires (1 h 30, 8 points). Elles étudient le gain du suivi solaire, la commande MPPT, l’effet de la température et le rendement de la chaîne. Les tracés demandés sont décrits à partir des documents du sujet. Les lectures de courbes et de schémas sont données à leur précision graphique.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

### Q1.1

#### Solution

Trois éléments du DT1 justifient le site **bien ensoleillé, peu pentu et proche d’un poste source**. La Corse bénéficie d’un climat méditerranéen favorable au photovoltaïque. Une pente inférieure à 6° facilite l’implantation des rangées. Le site est dans le périmètre de 5 km d’un poste source, ce qui limite la longueur du raccordement électrique.

### Q1.2

#### Solution

La tonne équivalent pétrole est une unité d’énergie. Elle permet de ramener des productions d’origines différentes à une même référence énergétique, celle du pétrole. La centrale produit près de 5 700 MWh en un an.

$$N_{\mathrm{tep}}=\frac{E_{\mathrm{ann}}}{11{,}63\,\mathrm{MWh/tep}}$$

$$\boxed{N_{\mathrm{tep}}\simeq490\,\mathrm{tep}}$$

### Q1.3

#### Solution

La production annuelle maximale s’obtient en multipliant la surface par la productivité maximale des biocarburants de deuxième génération.

$$E_{\mathrm{bio}}=7{,}8\,\mathrm{ha}\times7{,}5\,\mathrm{tep/(ha\cdot an)}$$

$$\boxed{E_{\mathrm{bio}}=58{,}5\,\mathrm{tep/an}}$$

### Q1.4

#### Solution

On divise la production annuelle de la mise en situation, soit 5 700 000 kWh, par la consommation annuelle d’un habitant.

$$N_{\mathrm{hab}}=\frac{5\,700\,000}{2\,300}$$

$$\boxed{N_{\mathrm{hab}}\simeq2\,478}$$

Cela représente environ **521 habitants de plus que les 1 957 habitants d’Aléria**. La production annuelle dépasse donc la consommation annuelle de la population au niveau de consommation retenu.

### Q1.5

#### Solution

Avec la production annuelle de 5 680 MWh donnée pour le calcul économique, la recette annuelle du rachat est le produit de l’énergie par le tarif.

$$R_{\mathrm{an}}=5\,680\,000\,\mathrm{kWh}\times0{,}15\,\mathrm{EUR/kWh}$$

DR1 complété, montants en euros.

| Poste | Investissement | Dépenses annuelles | Dépenses sur 20 ans | Recettes annuelles | Recettes sur 20 ans |
|---|---:|---:|---:|---:|---:|
| Construction de la centrale | 11 800 000 | — | — | — | — |
| Compensation financière | 110 000 | — | — | — | — |
| Enfouissement de la ligne | 390 000 | — | — | — | — |
| Taxe locale | — | 106 500 | 2 130 000 | — | — |
| Maintenance | — | 83 500 | 1 670 000 | — | — |
| Rachat EDF | — | — | — | 852 000 | 17 040 000 |
| **Total** | **12 300 000** | **190 000** | **3 800 000** | **852 000** | **17 040 000** |

### Q1.6

#### Solution

On retranche des recettes les dépenses d’exploitation et l’investissement initial.

$$G_{20}=R_{20}-D_{20}-I$$

$$G_{20}=(17\,040\,000-3\,800\,000-12\,300\,000)\,\mathrm{EUR}$$

$$\boxed{G_{20}=940\,000\,\mathrm{EUR}}$$

L’excédent annuel est de 662 000 €. À recettes et charges constantes, le temps de retour simple vaut

$$t_{\mathrm{retour}}=\frac{I}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

$$t_{\mathrm{retour}}\simeq18{,}6\,\mathrm{ans}$$

**L’investissement est amorti avant les 20 ans du contrat dans le modèle du sujet.**

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

### Q2.1

#### Solution

Sur le DR2, relier **le repère 9 h de la trajectoire du soleil au point A**, bord haut du panneau 1. Prolonger cette droite au-delà de A jusqu’au panneau 2. La flèche de propagation va de l’est vers l’ouest, du repère 9 h vers A, puis en direction du panneau 2.

### Q2.2

#### Solution

Soit $I$ l’intersection du rayon tracé en Q2.1 avec le panneau 2, $B$ son bord haut et $C$ son bord bas. Sur le DR2, hachurer **la portion $IC$, du point d’intersection jusqu’au bord bas**. La portion $BI$ reçoit directement le soleil.

La largeur étant la même pour les deux portions de la rangée, le rapport de surfaces est celui des longueurs mesurées en coupe.

$$\frac{S_{\text{éclairée}}}{S_{\text{totale}}}=\frac{BI}{BC}$$

$$\boxed{\frac{S_{\text{éclairée}}}{S_{\text{totale}}}\simeq38\,\%}$$

La zone d’ombre couvre donc environ **62 % de la surface du panneau**.

### Q2.3

#### Solution

L’ombre quitte le panneau 2 lorsque le rayon passant par A atteint exactement son bord bas $C$. Prolonger la droite $(AC)$ vers l’est jusqu’à la trajectoire du soleil. Elle rencontre cette trajectoire **vers 10 h** sur le DR2.

### Q2.4

#### Solution

Sur le DR3, pour une même inclinaison des deux panneaux, tracer la droite passant par le repère 9 h et le bord haut du panneau 1. Chercher l’inclinaison de plus grande valeur absolue, parmi celles dessinées, qui place le bord bas du panneau 2 à la limite de l’ombre ou au-dessus. À $-30^\circ$, le rayon coupe encore le panneau 2. À $-20^\circ$, il rase son bord bas à la précision du schéma.

**On retient une inclinaison d’environ $-20^\circ$.**

### Q2.5

#### Solution

Sur la portion de matinée représentée, le **backtracking est utilisé de 9 h à environ 10 h**. Il réduit l’inclinaison pour dégager la rangée voisine. Vers 10 h, l’ombre disparaît même à $-45^\circ$ (Q2.3). **La commande de suivi peut alors reprendre** jusqu’au repère 14 h du DR3.

Pour estimer quand les panneaux peuvent être perpendiculaires aux rayons, on prend comme référence le milieu des deux pivots, à l’aplomb du repère 14 h. Depuis ce milieu, la normale au panneau en butée à $-45^\circ$ monte vers l’est à $45^\circ$ et rencontre la trajectoire solaire vers 12 h. Avec cette lecture du DR3, les panneaux restent en butée de 10 h à environ 12 h, puis **le suivi perpendiculaire est possible d’environ 12 h à 14 h**.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

### Q3.1

#### Solution

On multiplie le nombre de lignes par le nombre de panneaux par ligne, soit $9\times13$.

$$\boxed{N_{\mathrm{bloc}}=117}$$

### Q3.2

#### Solution

Un bloc occupe un rectangle de 15 m par 50 m.

$$\boxed{S_{\mathrm{bloc}}=750\,\mathrm{m^2}}$$

Avec un raisonnement fondé uniquement sur les superficies,

$$N_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

La surface disponible est de 78 000 m², d’où

$$\boxed{N_{\mathrm{th}}=104}$$

### Q3.3

#### Solution

Sur le DR4, placer le côté de 50 m du bloc dans la profondeur de chaque bande et le côté de 15 m dans sa longueur. Pour que le rectangle entier tienne dans la bande, on prend la longueur exploitable à sa section la plus étroite. La bande 1 dispose de 510 m après retrait des deux marges latérales de 10 m. Le bord oblique retranche 55 m par bande supplémentaire. Sur la dernière bande, le décrochement à droite retranche encore 180 m.

| Bande | Longueur exploitable (m) | Nombre de blocs entiers de 15 m |
|---|---:|---:|
| 1 | 510 | 34 |
| 2 | 455 | 30 |
| 3 | 400 | 26 |
| 4 | 165 | 11 |
| **Total** | | **101** |

On aligne les blocs depuis la limite droite exploitable de chaque bande. Les 34 blocs de la bande 1 comprennent le bloc 001 déjà placé.

### Q3.4

#### Solution

$$N_{\mathrm{parc}}=101\times117$$

$$\boxed{N_{\mathrm{parc}}=11\,817}$$

**Le total est identique aux 11 817 modules du DT2.**

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

### Q4.1

#### Solution

Les 13 actions aérodynamiques sur un portique ont la même direction et le même sens. Leurs intensités s’ajoutent.

$$F_p=13\times F_a$$

$$\boxed{F_p=13\,\mathrm{kN}}$$

### Q4.2

#### Solution

Le poteau intermédiaire reprend la moitié de la charge totale, soit $F_{\mathrm{am}}=F_p/2$.

$$\boxed{F_{\mathrm{am}}=6{,}5\,\mathrm{kN}}$$

On projette sur l’horizontale puis sur la verticale.

$$F_t=F_{\mathrm{am}}\cos 45^\circ$$

$$F_v=F_{\mathrm{am}}\sin 45^\circ$$

Les deux intensités valent **environ 4,60 kN**. Sur le schéma du vent de face, la composante horizontale est dans le sens $+\vec{x}$ et la composante verticale dans le sens $-\vec{y}$.

### Q4.3

#### Solution

De face, l’effort vertical est dirigé vers le sol. Il met le poteau en **compression** et tend à l’enfoncer. Par l’arrière, la force normale au panneau est inversée. Sa composante verticale est dirigée vers le haut, met le poteau en **traction** et tend à l’arracher.

### Q4.4

#### Solution

La distance perpendiculaire de $E$ à la ligne d’action horizontale vaut $OE$, soit 1,5 m. Dans le cas du vent de face, l’effort en $O$ pousse le haut du poteau vers la droite. Le moment autour de $E$ est donc horaire.

$$M_{F_t/E}=-OE\,F_t$$

$$\boxed{M_{F_t/E}\simeq-6{,}9\,\mathrm{kN\cdot m}}$$

L’intensité du moment est de **6,9 kN·m**. Il sollicite le poteau en flexion et tend à faire basculer son ancrage.

### Q4.5

#### Solution

La partie enterrée permet au sol de reprendre **la poussée horizontale, le moment de basculement et les efforts verticaux**, en particulier l’arrachement lorsque le vent souffle par l’arrière. L’enfouissement sur 1,5 m donne une longueur d’appui latéral et d’adhérence avec le sol. Le calcul d’une profondeur suffisante demanderait aussi les caractéristiques mécaniques du sol et de l’ancrage.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

### Q5.1

#### Solution

$$v=\frac{90}{3{,}6}\,\mathrm{m/s}$$

On reporte l’abscisse 25 m/s sur le DR5. La droite de l’anémomètre passe par 0 V à 0 m/s et 10 V à 50 m/s.

$$\boxed{U_a=5{,}0\,\mathrm V}$$

### Q5.2

#### Solution

Le mot de 8 bits prend 256 valeurs, de 0 à 255. Entre les deux codes extrêmes, on compte 255 incréments pour 10 V.

$$\Delta U=\frac{10\,\mathrm V}{2^8-1}$$

$$\boxed{\Delta U\simeq39{,}2\,\mathrm{mV}}$$

### Q5.3

#### Solution

La sensibilité du capteur est de $0{,}20\,\mathrm{V/(m/s)}$ d’après le DR5. Un incrément de tension correspond donc à

$$\Delta v=\frac{\Delta U}{0{,}20\,\mathrm{V/(m/s)}}$$

$$\Delta v\simeq0{,}196\,\mathrm{m/s}$$

Cela représente environ **0,71 km/h par incrément**, inférieur à 3 km/h. **La résolution du convertisseur est suffisante** pour la précision demandée, du point de vue de la quantification.

### Q5.4

#### Solution

Le masque 255.255.255.0 fixe les 24 premiers bits. Les 8 bits d’hôte donnent $2^8$ combinaisons. On réserve l’adresse du réseau (partie hôte à 0) et celle de diffusion (partie hôte à 255).

$$\boxed{N_{\mathrm{hote}}=254}$$

### Q5.5

#### Solution

Avec ce masque, on garde les trois premiers octets et on met à zéro le dernier pour obtenir l’adresse du réseau. Pour 192.168.200.201 comme pour 192.168.200.100, on obtient **192.168.200.0/24**. Les deux équipements ont des adresses d’hôtes distinctes sur le même sous-réseau et **peuvent communiquer directement sur le LAN**.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

### Q6.1

#### Solution

Les modules fournissent un courant continu (DC). Les onduleurs convertissent le continu en alternatif (AC). Les transformateurs élèvent la tension alternative avant le raccordement au réseau. Les effectifs se lisent sur le diagramme DT2.

| Constituant du DR6 | Nombre | Courant à l’entrée électrique | Courant à la sortie |
|---|---:|---|---|
| Modules photovoltaïques | **11 817** | — | DC |
| Onduleurs | **6** | DC | AC |
| Transformateurs (postes) | **3** | AC | AC |

### Q6.2

#### Solution

Le DT3 indique **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface exposée est celle du rectangle de face.

$$S_{\mathrm{PV}}=1{,}559\,\mathrm m\times1{,}046\,\mathrm m$$

$$\boxed{S_{\mathrm{PV}}\simeq1{,}631\,\mathrm{m^2}}$$

### Q6.3

#### Solution

Avec un éclairement énergétique de $G=1\,000\,\mathrm{W/m^2}$, la puissance solaire reçue est le produit de $G$ par la surface du panneau.

$$P_{\mathrm{RP}}=G\,S_{\mathrm{PV}}$$

$$\boxed{P_{\mathrm{RP}}\simeq1\,631\,\mathrm W}$$

Le rendement est le rapport de la puissance électrique utile à la puissance solaire reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\boxed{\eta_{\mathrm{PV}}\simeq19{,}6\,\%}$$

### Q6.4

#### Solution

**Figure 1 — Association en série.** Le pôle négatif d’un module est relié au pôle positif de l’autre. Les deux pôles libres constituent la sortie.

**Figure 2 — Association en parallèle.** Les deux pôles positifs sont reliés entre eux, et les deux pôles négatifs entre eux.

### Q6.5

#### Solution

Les 13 modules en série additionnent leurs tensions. Les 9 chaînes en parallèle ont la même tension et additionnent leurs courants.

$$U_{\mathrm{bloc}}=13\times54{,}7\,\mathrm V$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\,\mathrm V}$$

$$I_{\mathrm{bloc}}=9\times5{,}86\,\mathrm A$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\,\mathrm A}$$

### Q6.6

#### Solution

La division de 101 par 6 donne 16 blocs par onduleur et un reste de 5 blocs. On ajoute un bloc à chacun de cinq onduleurs pour limiter l’écart de charge à un seul bloc.

| Ligne du DR7 | Onduleur 1 | Onduleur 2 | Onduleur 3 | Onduleur 4 | Onduleur 5 | Onduleur 6 |
|---|---:|---:|---:|---:|---:|---:|
| Nombre de blocs | **17** | **17** | **17** | **17** | **17** | **16** |

### Q6.7

#### Solution

Les 17 blocs en parallèle conservent la tension de 711,1 V et leurs courants s’ajoutent.

$$I_{\text{entrée}}=17\,I_{\mathrm{bloc}}$$

$$\boxed{I_{\text{entrée}}\simeq896{,}6\,\mathrm A}$$

$$P_{\text{entrée}}=U_{\mathrm{bloc}}\,I_{\text{entrée}}$$

$$\boxed{P_{\text{entrée}}\simeq638\,\mathrm{kW}}$$

Au point de fonctionnement étudié, l’onduleur doit accepter **environ 900 A et 638 kW côté continu**, ce qui conduit à une puissance nominale admissible à l’entrée de l’ordre de **640 kW**.

## Partie A — Le système de suivi du soleil permet-il d’optimiser la production de la centrale ?

### QA.1

#### Solution

Sur le graphique mensuel du DTS1, la production avec tracker est supérieure **de mars à octobre**. Sur la journée ensoleillée de juin représentée, l’avantage est marqué **le matin, d’environ 5 h à midi, puis l’après-midi et en soirée, de 13 h environ à 20 h**. Les courbes se rejoignent autour du maximum de milieu de journée.

### QA.2

#### Solution

Le graphique 2 du DTS1 donne environ 137 kWh en mai et 143 kWh en juin pour la structure fixe, et 208 kWh en juillet pour les trackers. On complète le DRS1 avec ces trois lectures, puis on additionne les valeurs mensuelles de chaque ligne.

| Production (kWh) | Janv. | Févr. | Mars | Avr. | Mai | Juin | Juil. | Août | Sept. | Oct. | Nov. | Déc. | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Structure fixe | 72 | 78 | 110 | 128 | **137** | **143** | 147 | 142 | 123 | 102 | 79 | 69 | **1 330** |
| Tracker un axe | 62 | 73 | 118 | 146 | 168 | 190 | **208** | 184 | 145 | 108 | 66 | 58 | **1 526** |

$$G_{\mathrm{ap}}=E_{\mathrm{tracker}}-E_{\mathrm{fixe}}$$

$$\boxed{G_{\mathrm{ap}}\simeq196\,\mathrm{kWh}}$$

$$G_{\mathrm{ap}\%}=\frac{G_{\mathrm{ap}}}{E_{\mathrm{fixe}}}$$

$$\boxed{G_{\mathrm{ap}\%}\simeq14{,}7\,\%}$$

### QA.3

#### Solution

On applique à la production de la centrale sans tracker le gain relatif estimé sur le DRS1.

$$G_{\mathrm{centrale}}=\frac{G_{\mathrm{ap}}}{E_{\mathrm{fixe}}}\,E_{\mathrm{centrale,fixe}}$$

$$G_{\mathrm{centrale}}\simeq\frac{196}{1\,330}\times4\,970\,\mathrm{MWh}$$

$$\boxed{G_{\mathrm{centrale}}\simeq732\,\mathrm{MWh}}$$

### QA.4

#### Solution

Le fonctionnement cumulé par moteur représente $365\times2/60$ heures par an. Les 2 minutes journalières comprennent l’aller-retour.

$$E_{\mathrm{acm}}=101\times4{,}680\,\mathrm{kW}\times\frac{2}{60}\,\mathrm h\times365$$

$$\boxed{E_{\mathrm{acm}}\simeq5{,}75\,\mathrm{MWh}}$$

### QA.5

#### Solution

On retranche la consommation des motoréducteurs au supplément de production. En conservant le rapport issu du DRS1 avant arrondi,

$$G_{\mathrm{net}}=G_{\mathrm{centrale}}-E_{\mathrm{acm}}$$

$$\boxed{G_{\mathrm{net}}\simeq727\,\mathrm{MWh}}$$

Les motoréducteurs consomment environ **0,8 % de l’énergie supplémentaire**. Le tracking reste nettement avantageux dans ce bilan, avec un gain net proche de **15 %** de la production sans tracker.

## Partie B — Comment optimiser la puissance fournie par les panneaux photovoltaïques ?

### QB.1

#### Solution

À l’abscisse 48 V sur le DTS2, relever sur l’axe droit les ordonnées des cinq courbes de puissance $P=f(U)$. On obtient les valeurs approchées suivantes pour le DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| $P_{\mathrm{PV}}$ avec onduleur classique (W) | **59** | **109** | **169** | **236** | **299** |

### QB.2

#### Solution

Pour chaque ensoleillement, relever sur le DTS2 l’ordonnée du sommet de la courbe de puissance correspondante. C’est le point de fonctionnement visé par le MPPT.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| $P_{\mathrm{PV}}$ avec onduleur MPPT (W) | **65** | **116** | **187** | **260** | **330** |

### QB.3

#### Solution

Pour une puissance constante sur deux heures, l’énergie fournie est

$$E=P\,\Delta t$$

On multiplie chaque puissance de QB.1 par 2 h, ce qui donne la ligne B.3 du DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| Énergie avec onduleur classique (Wh) | **118** | **218** | **338** | **472** | **598** |

### QB.4

#### Solution

On multiplie chaque puissance maximale de QB.2 par 2 h, ce qui donne la ligne B.4 du DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| Énergie avec onduleur MPPT (Wh) | **130** | **232** | **374** | **520** | **660** |

### QB.5

#### Solution

Les cinq périodes sont successives. Les énergies se cumulent pour chaque configuration.

$$E_{\mathrm{TC}}\simeq(118+218+338+472+598)\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{TC}}\simeq1\,744\,\mathrm{Wh}}$$

$$E_{\mathrm{TMPPT}}\simeq(130+232+374+520+660)\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{TMPPT}}\simeq1\,916\,\mathrm{Wh}}$$

### QB.6

#### Solution

On rapporte le supplément d’énergie à l’énergie fournie avec l’onduleur classique.

$$G_{\mathrm{MPPT}\%}=\frac{E_{\mathrm{TMPPT}}-E_{\mathrm{TC}}}{E_{\mathrm{TC}}}$$

$$\boxed{G_{\mathrm{MPPT}\%}\simeq9{,}9\,\%}$$

**Le MPPT augmente d’environ 10 % l’énergie fournie par le module sur le profil étudié.** L’adaptation de la tension permet de rester près du maximum de puissance lorsque l’ensoleillement change.

## Partie C — Quelle est l’influence de la température sur le fonctionnement de l’onduleur ?

### QC.1

#### Solution

Le bloc « Onduleur » du DTS3 indique une plage admissible à l’entrée continue comprise **entre 500 et 820 V**.

### QC.2

#### Solution

Sur le DTS4, reporter chaque température extrême sur l’axe horizontal et projeter le point correspondant de la droite sur l’axe des tensions.

$$\boxed{U(-20\,^\circ\mathrm C)\simeq810\,\mathrm V}$$

$$\boxed{U(70\,^\circ\mathrm C)\simeq610\,\mathrm V}$$

### QC.3

#### Solution

La tension décroît sur l’intervalle de température. Elle est maximale au froid, autour de 810 V, et minimale à chaud, autour de 610 V. Ces deux tensions sont dans la plage autorisée de 500 à 820 V. **Selon le DTS4, l’installation couvre toute la plage de température du site.**

## Partie D — Quelle est l’influence des différents rendements des constituants sur le rendement global de la centrale ?

### QD.1

#### Solution

Le DRS3 donne 3 781,44 kW à la sortie des panneaux. Les liaisons dissipent 38 kW sur l’ensemble de la centrale.

$$P_L=P-P_J$$

$$\boxed{P_L=3\,743{,}44\,\mathrm{kW}}$$

La puissance à la sortie des onduleurs vaut

$$P_{\mathrm{OND}}=\eta_{\mathrm{OND}}\,P_L$$

$$\boxed{P_{\mathrm{OND}}\simeq3\,668{,}57\,\mathrm{kW}}$$

La puissance à la sortie des postes de transformation vaut

$$P_S=\eta_{\mathrm{PT}}\,P_{\mathrm{OND}}$$

$$\boxed{P_S\simeq3\,521{,}83\,\mathrm{kW}}$$

### QD.2

#### Solution

Le rendement global rapporte la puissance utile injectée à la puissance solaire incidente $P_E$, égale à 19 270 kW sur le DRS3.

$$\eta_G=\frac{P_S}{P_E}$$

$$\boxed{\eta_G\simeq18{,}3\,\%}$$

Le rendement des modules vaut

$$\eta_{\mathrm{panneaux}}=\frac{P}{P_E}$$

$$\eta_{\mathrm{panneaux}}\simeq19{,}6\,\%$$

Il est inférieur à ceux des liaisons (environ 99 %), des onduleurs (98 %) et des postes de transformation (96 %). **Les panneaux photovoltaïques constituent le groupe de plus faible rendement.**

## Bilan

Le site peut accueillir **101 blocs et 11 817 modules** dans le plan proposé. Dans les hypothèses du sujet, la centrale couvre les besoins électriques annuels de la population d’Aléria et l’investissement est récupéré en **environ 18,6 ans**.

Le backtracking évite l’ombre portée en début de matinée. Le suivi solaire apporte un gain net annuel estimé à **environ 727 MWh** après consommation des actionneurs. Le MPPT apporte **environ 10 %** sur le profil journalier étudié. Le rendement global, du rayonnement à l’électricité injectée, est d’environ **18,3 %**.
