# Bac technologique STI2D — 2I2D, Énergies et Environnement · Mayotte 2022 · Centrale photovoltaïque de Porette de Nérone · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/839e659119f3490d61c82b5577920032910f8f32#diff-0ed839751dd47be2bfbf7a6374f165041d4e702b55c5ef17278130de843d2262) |

## Présentation du sujet

L’épreuve de quatre heures porte sur la centrale photovoltaïque de Porette de Nérone, en Corse. La partie commune (12 points, 2 h 30) suit le projet, du choix du terrain à l’injection sur le réseau. Les parties 1, 2, 3 et 6 sont obligatoires. Traitez **une seule** des deux options à l’examen, la partie 4 sur l’ancrage des portiques ou la partie 5 sur l’anémomètre et le réseau. Les deux sont corrigées ici.

L’enseignement spécifique Énergies et Environnement (8 points, 1 h 30) comporte quatre parties obligatoires. La partie A chiffre l’intérêt du suivi solaire et la partie B celui de la commande MPPT. Les parties C et D vérifient la plage de fonctionnement de l’onduleur et le rendement de l’installation.

Les calculs de coût (Q1.5–Q1.6), les associations de modules (Q6.4–Q6.7) et le bilan des puissances (QD.1–QD.2) s’enchaînent à partir d’un petit nombre de données. Les tracés d’ombrage et les lectures du DTS2 demandent davantage de soin. Après chaque lecture, notez la valeur et son unité avant de poursuivre le calcul. Prévoyez de reporter vos résultats sur les documents réponses. Les valeurs lues sur les figures du sujet sont données à leur précision graphique.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

On passe des critères du site aux bilans d’énergie et de coût. **Rappel de cours.** Une production annuelle est une énergie. On la convertit en kWh pour la comparer à une consommation ou lui appliquer un prix en €/kWh. Dans un calcul de temps de retour simple, chaque année apporte l’écart entre les recettes et les charges. Les frais de construction et de raccordement sont payés au départ.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérer séparément les informations sur la ressource solaire, le relief et le raccordement au réseau.

#### Solution

Trois éléments du DT1 justifient le site **bien ensoleillé, peu pentu et proche d’un poste source**. La Corse bénéficie d’un climat méditerranéen favorable au photovoltaïque. Une pente inférieure à 6° facilite l’implantation des rangées. Le site est dans le périmètre de 5 km d’un poste source, ce qui limite la longueur du raccordement électrique.

### Q1.2

> [!INDICATION]
> Identifier la grandeur mesurée par la tep. Utiliser la correspondance de l’énoncé pour savoir combien de fois l’énergie de référence est contenue dans la production annuelle.

#### Solution

La tonne équivalent pétrole est une unité d’énergie. Elle permet de ramener des productions d’origines différentes à une même référence énergétique, celle du pétrole. La centrale produit près de 5 700 MWh en un an.

$$N_{\mathrm{tep}}=\frac{E_{\mathrm{ann}}}{11{,}63\,\mathrm{MWh/tep}}$$

$$\boxed{N_{\mathrm{tep}}\simeq490\,\mathrm{tep}}$$

> [!METHODE]
> Dans une conversion de ce type, on peut vérifier l’opération par les unités. Une énergie en MWh divisée par une énergie en MWh par tep donne un équivalent en tep.

### Q1.3

> [!INDICATION]
> Relever la productivité de la génération de biocarburant demandée. Choisir une unité de surface qui se simplifie dans le calcul.

#### Solution

La production annuelle maximale s’obtient en multipliant la surface par la productivité maximale des biocarburants de deuxième génération.

$$E_{\mathrm{bio}}=7{,}8\,\mathrm{ha}\times7{,}5\,\mathrm{tep/(ha\cdot an)}$$

$$\boxed{E_{\mathrm{bio}}=58{,}5\,\mathrm{tep/an}}$$

### Q1.4

> [!INDICATION]
> Mettre la production et la consommation dans la même unité d’énergie. Quelle opération donne le nombre de consommations individuelles couvertes par la production ?

#### Solution

On divise la production annuelle de la mise en situation, soit 5 700 000 kWh, par la consommation annuelle d’un habitant.

$$N_{\mathrm{hab}}=\frac{5\,700\,000}{2\,300}$$

$$\boxed{N_{\mathrm{hab}}\simeq2\,478}$$

Cela représente environ **521 habitants de plus que les 1 957 habitants d’Aléria**. La production annuelle dépasse donc la consommation annuelle de la population au niveau de consommation retenu.

### Q1.5

> [!INDICATION]
> Dans le DR1, distinguer les postes payés à la construction, les charges récurrentes et la recette de rachat.

> [!INDICATION]
> Pour appliquer le tarif, convertir d’abord la production annuelle en kWh. Passer ensuite des flux annuels à leur cumul sur la durée du contrat.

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

> [!PIEGE]
> L’enfouissement est chiffré pour la totalité de la ligne de 5 km. Il figure une fois dans l’investissement. Dans les colonnes de dépenses sur 20 ans, seules la taxe et la maintenance se répètent.

### Q1.6

> [!INDICATION]
> Partir de ce que rapporte une année après paiement de la maintenance et de la taxe. Comparer le cumul de cet excédent avec les frais engagés au départ.

#### Solution

On retranche des recettes les dépenses d’exploitation et l’investissement initial.

$$G_{20}=R_{20}-D_{20}-I$$

$$G_{20}=(17\,040\,000-3\,800\,000-12\,300\,000)\,\mathrm{EUR}$$

$$\boxed{G_{20}=940\,000\,\mathrm{EUR}}$$

L’excédent annuel est de 662 000 €. À recettes et charges constantes, le temps de retour simple vaut

$$t_{\mathrm{retour}}=\frac{I}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

$$t_{\mathrm{retour}}\simeq18{,}6\,\mathrm{ans}$$

**L’investissement est amorti avant les 20 ans du contrat dans le modèle du sujet.**

> [!METHODE]
> On peut contrôler le retour sur investissement par années entières. Les excédents cumulés atteignent 11,916 M€ au bout de 18 ans et 12,578 M€ au bout de 19 ans. Le seuil de 12,3 M€ est franchi pendant la dix-neuvième année.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

Les DR2 et DR3 représentent une coupe est-ouest de deux rangées. **Rappel de cours.** Un rayon se propage en ligne droite. Le rayon qui passe par un bord de l’obstacle délimite l’ombre. Le tracking vise à orienter la face du panneau au plus près de la perpendiculaire aux rayons. Le backtracking adapte l’angle quand cette orientation ferait de l’ombre à la rangée suivante.

### Q2.1

> [!INDICATION]
> Trouver les deux points qui fixent la droite du rayon. Le soleil est à l’est et le panneau 2 se trouve à l’ouest du panneau 1.

#### Solution

Sur le DR2, relier **le repère 9 h de la trajectoire du soleil au point A**, bord haut du panneau 1. Prolonger cette droite au-delà de A jusqu’au panneau 2. La flèche de propagation va de l’est vers l’ouest, du repère 9 h vers A, puis en direction du panneau 2.

### Q2.2

> [!INDICATION]
> Sur le panneau 2, chercher quels points sont atteints par un rayon qui rencontre d’abord le panneau 1.

> [!INDICATION]
> Sur la vue en coupe, mesurer le segment éclairé le long du panneau. La même largeur de rangée intervient au numérateur et au dénominateur du rapport de surfaces.

#### Solution

Soit $I$ l’intersection du rayon tracé en Q2.1 avec le panneau 2, $B$ son bord haut et $C$ son bord bas. Sur le DR2, hachurer **la portion $IC$, du point d’intersection jusqu’au bord bas**. La portion $BI$ reçoit directement le soleil.

La largeur étant la même pour les deux portions de la rangée, le rapport de surfaces est celui des longueurs mesurées en coupe.

$$\frac{S_{\text{éclairée}}}{S_{\text{totale}}}=\frac{BI}{BC}$$

$$\boxed{\frac{S_{\text{éclairée}}}{S_{\text{totale}}}\simeq38\,\%}$$

La zone d’ombre couvre donc environ **62 % de la surface du panneau**.

> [!METHODE]
> Mesurer les deux longueurs sur le même document suffit. Le facteur d’échelle du dessin s’élimine dans le quotient. L’épaisseur du trait et le placement du point I expliquent une lecture proche de 40 %.

### Q2.3

> [!INDICATION]
> À l’instant limite, l’ombre se réduit à un point sur un bord du panneau 2. Repérer ce bord, puis prolonger le rayon qui le traverse pour lire l’heure.

#### Solution

L’ombre quitte le panneau 2 lorsque le rayon passant par A atteint exactement son bord bas $C$. Prolonger la droite $(AC)$ vers l’est jusqu’à la trajectoire du soleil. Elle rencontre cette trajectoire **vers 10 h** sur le DR2.

### Q2.4

> [!INDICATION]
> Pour chaque essai, choisir la même inclinaison sur les deux rangées. Suivre le rayon de 9 h tangent au bord supérieur du premier panneau.

> [!INDICATION]
> Comparer sa hauteur au bord inférieur du second panneau. Chercher l’angle qui dégage ce bord tout en orientant au mieux le panneau vers le soleil du matin.

#### Solution

Sur le DR3, pour une même inclinaison des deux panneaux, tracer la droite passant par le repère 9 h et le bord haut du panneau 1. Chercher l’inclinaison de plus grande valeur absolue, parmi celles dessinées, qui place le bord bas du panneau 2 à la limite de l’ombre ou au-dessus. À $-30^\circ$, le rayon coupe encore le panneau 2. À $-20^\circ$, il rase son bord bas à la précision du schéma.

**On retient une inclinaison d’environ $-20^\circ$.**

> [!METHODE]
> Le tracé est un test de visibilité. Depuis le bord bas du panneau 2, viser le soleil de 9 h. À l’inclinaison limite, cette ligne effleure le bord haut du panneau 1. Un angle de −10° dégage également la rangée, avec une inclinaison moindre vers le soleil du matin.

### Q2.5

> [!INDICATION]
> Repérer le moment où les panneaux inclinés comme sur le DR2 cessent de produire de l’ombre sur la rangée voisine. Vérifier ensuite à partir de quand la course du mécanisme permet de placer les panneaux perpendiculairement aux rayons.

#### Solution

Sur la portion de matinée représentée, le **backtracking est utilisé de 9 h à environ 10 h**. Il réduit l’inclinaison pour dégager la rangée voisine. Vers 10 h, l’ombre disparaît même à $-45^\circ$ (Q2.3). **La commande de suivi peut alors reprendre** jusqu’au repère 14 h du DR3.

Pour estimer quand les panneaux peuvent être perpendiculaires aux rayons, on prend comme référence le milieu des deux pivots, à l’aplomb du repère 14 h. Depuis ce milieu, la normale au panneau en butée à $-45^\circ$ monte vers l’est à $45^\circ$ et rencontre la trajectoire solaire vers 12 h. Avec cette lecture du DR3, les panneaux restent en butée de 10 h à environ 12 h, puis **le suivi perpendiculaire est possible d’environ 12 h à 14 h**.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

Le calcul d’aire donne une capacité théorique. Pour placer des rectangles entiers, il faut aussi respecter leurs dimensions dans les deux directions. **Rappel de cours.** Si des objets de largeur $l$ sont juxtaposés le long d’une longueur $L$, le nombre entier qui tient est la partie entière de $L/l$.

### Q3.1

> [!INDICATION]
> Compter les modules sur une ligne, puis utiliser le nombre de lignes identiques dans un bloc.

#### Solution

On multiplie le nombre de lignes par le nombre de panneaux par ligne, soit $9\times13$.

$$\boxed{N_{\mathrm{bloc}}=117}$$

### Q3.2

> [!INDICATION]
> Calculer d’abord l’aire du rectangle occupé par un bloc. Comparer ensuite le terrain à cette aire unitaire.

#### Solution

Un bloc occupe un rectangle de 15 m par 50 m.

$$\boxed{S_{\mathrm{bloc}}=750\,\mathrm{m^2}}$$

Avec un raisonnement fondé uniquement sur les superficies,

$$N_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

La surface disponible est de 78 000 m², d’où

$$\boxed{N_{\mathrm{th}}=104}$$

### Q3.3

> [!INDICATION]
> Observer l’orientation du bloc 001 et identifier le côté qui se répète le long de la bande.

> [!INDICATION]
> Dans chaque bande, prendre la section qui laisse le moins de place une fois retranchée la circulation. Le côté oblique et le décrochement réduisent différemment les longueurs utilisables.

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

> [!METHODE]
> La bande 2 permet de vérifier la construction. Elle offre 455 m à son extrémité la plus étroite. Trente blocs occupent 450 m et laissent 5 m disponibles. Dans la bande 4, les 165 m correspondent à onze blocs entiers à partir de la limite intérieure du décrochement.

### Q3.4

> [!INDICATION]
> Combiner le nombre de blocs réellement installés avec le résultat de Q3.1. Dans le DT2, lire la multiplicité à côté de « Module solaire ».

#### Solution

$$N_{\mathrm{parc}}=101\times117$$

$$\boxed{N_{\mathrm{parc}}=11\,817}$$

**Le total est identique aux 11 817 modules du DT2.**

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

Cette option étudie la transmission des efforts jusqu’au sol. **Rappel de cours.** Une force faisant un angle $\alpha$ avec l’horizontale a des composantes d’intensités $F\cos\alpha$ et $F\sin\alpha$. Le moment par rapport à un point s’obtient en multipliant l’intensité par la distance perpendiculaire du point à la ligne d’action. Le signe dépend du sens de rotation.

### Q4.1

> [!INDICATION]
> Se placer à l’échelle du portique. Comparer les directions et les sens des forces exercées par le vent sur ses différents panneaux.

#### Solution

Les 13 actions aérodynamiques sur un portique ont la même direction et le même sens. Leurs intensités s’ajoutent.

$$F_p=13\times F_a$$

$$\boxed{F_p=13\,\mathrm{kN}}$$

### Q4.2

> [!INDICATION]
> Utiliser la part de charge attribuée au poteau intermédiaire.

> [!INDICATION]
> Tracer le triangle des projections et repérer le côté adjacent à l’angle de 45°. Le schéma indique aussi le sens de chaque composante.

#### Solution

Le poteau intermédiaire reprend la moitié de la charge totale, soit $F_{\mathrm{am}}=F_p/2$.

$$\boxed{F_{\mathrm{am}}=6{,}5\,\mathrm{kN}}$$

On projette sur l’horizontale puis sur la verticale.

$$F_t=F_{\mathrm{am}}\cos 45^\circ$$

$$F_v=F_{\mathrm{am}}\sin 45^\circ$$

Les deux intensités valent **environ 4,60 kN**. Sur le schéma du vent de face, la composante horizontale est dans le sens $+\vec{x}$ et la composante verticale dans le sens $-\vec{y}$.

> [!PIEGE]
> L’intensité $F_v$ est positive. La composante algébrique suivant l’axe orienté vers le haut vaut $-F_v$ dans le cas du vent de face. Garder cette distinction quand on déduit le sens de l’effort.

### Q4.3

> [!INDICATION]
> Observer la flèche verticale du schéma pour le vent de face. Imaginer l’action aérodynamique inversée puis regarder dans quel sens elle tire ou pousse le poteau.

#### Solution

De face, l’effort vertical est dirigé vers le sol. Il met le poteau en **compression** et tend à l’enfoncer. Par l’arrière, la force normale au panneau est inversée. Sa composante verticale est dirigée vers le haut, met le poteau en **traction** et tend à l’arracher.

### Q4.4

> [!INDICATION]
> Tracer mentalement la ligne d’action de l’effort horizontal. Quelle distance la sépare du point E ? Imaginer le sens dans lequel l’effort ferait tourner le poteau autour de E.

#### Solution

La distance perpendiculaire de $E$ à la ligne d’action horizontale vaut $OE$, soit 1,5 m. Dans le cas du vent de face, l’effort en $O$ pousse le haut du poteau vers la droite. Le moment autour de $E$ est donc horaire.

$$M_{F_t/E}=-OE\,F_t$$

$$\boxed{M_{F_t/E}\simeq-6{,}9\,\mathrm{kN\cdot m}}$$

L’intensité du moment est de **6,9 kN·m**. Il sollicite le poteau en flexion et tend à faire basculer son ancrage.

> [!METHODE]
> Le bras de levier de la force horizontale est la hauteur au-dessus du sol, mesurée de E à O. Si la force horizontale s’inverse, le moment inverse son sens lui aussi.

### Q4.5

> [!INDICATION]
> Recenser les actions que l’ancrage transmet au sol. Penser au basculement et aux deux sens possibles de l’effort vertical.

#### Solution

La partie enterrée permet au sol de reprendre **la poussée horizontale, le moment de basculement et les efforts verticaux**, en particulier l’arrachement lorsque le vent souffle par l’arrière. L’enfouissement sur 1,5 m donne une longueur d’appui latéral et d’adhérence avec le sol. Le calcul d’une profondeur suffisante demanderait aussi les caractéristiques mécaniques du sol et de l’ancrage.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

Cette option suit la mesure du vent depuis le capteur jusqu’au réseau local. **Rappel de cours.** Un convertisseur à $b$ bits peut représenter $2^b$ codes. Pour retrouver l’écart entre deux vitesses correspondant à des codes voisins, on utilise la pente de la caractéristique du capteur. Sur un réseau IPv4, les bits à 1 du masque désignent la partie réseau de l’adresse.

### Q5.1

> [!INDICATION]
> Lire l’unité de l’axe horizontal du DR5. Convertir le seuil avant de chercher l’ordonnée correspondante.

#### Solution

$$v=\frac{90}{3{,}6}\,\mathrm{m/s}$$

On reporte l’abscisse 25 m/s sur le DR5. La droite de l’anémomètre passe par 0 V à 0 m/s et 10 V à 50 m/s.

$$\boxed{U_a=5{,}0\,\mathrm V}$$

### Q5.2

> [!INDICATION]
> Convertir les deux codes extrêmes en décimal. Compter les passages d’un code au suivant entre ces deux bornes.

#### Solution

Le mot de 8 bits prend 256 valeurs, de 0 à 255. Entre les deux codes extrêmes, on compte 255 incréments pour 10 V.

$$\Delta U=\frac{10\,\mathrm V}{2^8-1}$$

$$\boxed{\Delta U\simeq39{,}2\,\mathrm{mV}}$$

> [!PIEGE]
> La résolution se calcule à partir des intervalles. Par exemple, quatre codes consécutifs numérotés de 0 à 3 définissent trois incréments. L’énoncé associe explicitement les deux tensions limites aux codes extrêmes.

### Q5.3

> [!INDICATION]
> Sur le DR5, utiliser l’écart de vitesse associé à un écart de tension. Exprimer ensuite le pas de vitesse et la tolérance dans la même unité.

#### Solution

La sensibilité du capteur est de $0{,}20\,\mathrm{V/(m/s)}$ d’après le DR5. Un incrément de tension correspond donc à

$$\Delta v=\frac{\Delta U}{0{,}20\,\mathrm{V/(m/s)}}$$

$$\Delta v\simeq0{,}196\,\mathrm{m/s}$$

Cela représente environ **0,71 km/h par incrément**, inférieur à 3 km/h. **La résolution du convertisseur est suffisante** pour la précision demandée, du point de vue de la quantification.

> [!METHODE]
> Avec un arrondi au code le plus proche, l’erreur de quantification représente au plus un demi-pas, soit environ 0,35 km/h. La comparaison avec le pas entier, 0,71 km/h, donne déjà une borne suffisante pour cette vérification.

### Q5.4

> [!INDICATION]
> Écrire le masque par octets en binaire. Identifier les bits libres côté hôte et les deux combinaisons réservées.

#### Solution

Le masque 255.255.255.0 fixe les 24 premiers bits. Les 8 bits d’hôte donnent $2^8$ combinaisons. On réserve l’adresse du réseau (partie hôte à 0) et celle de diffusion (partie hôte à 255).

$$\boxed{N_{\mathrm{hote}}=254}$$

### Q5.5

> [!INDICATION]
> Appliquer le masque à chacune des adresses. Comparer les deux préfixes réseau obtenus.

#### Solution

Avec ce masque, on garde les trois premiers octets et on met à zéro le dernier pour obtenir l’adresse du réseau. Pour 192.168.200.201 comme pour 192.168.200.100, on obtient **192.168.200.0/24**. Les deux équipements ont des adresses d’hôtes distinctes sur le même sous-réseau et **peuvent communiquer directement sur le LAN**.

> [!METHODE]
> Les trois premiers octets du masque valent 255, soit huit bits à 1 chacun. Le dernier octet, à 0, efface la partie hôte dans les deux adresses. Le WAN donne un accès extérieur au LAN. Dans le cas demandé, la communication reste locale.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

La partie suit le trajet de l’énergie, du rayonnement à la sortie des transformateurs. **Rappel de cours.** En série, le courant est commun et les tensions s’ajoutent. En parallèle, la tension est commune et les courants s’ajoutent. En continu, la puissance électrique vaut $P=UI$.

### Q6.1

> [!INDICATION]
> Pour les effectifs, repérer les nombres portés par les liens du diagramme DT2. Pour le type de courant, suivre la conversion dans l’ordre des composants du DR6.

#### Solution

Les modules fournissent un courant continu (DC). Les onduleurs convertissent le continu en alternatif (AC). Les transformateurs élèvent la tension alternative avant le raccordement au réseau. Les effectifs se lisent sur le diagramme DT2.

| Constituant du DR6 | Nombre | Courant à l’entrée électrique | Courant à la sortie |
|---|---:|---|---|
| Modules photovoltaïques | **11 817** | — | DC |
| Onduleurs | **6** | DC | AC |
| Transformateurs (postes) | **3** | AC | AC |

### Q6.2

> [!INDICATION]
> Lire la vue de face et la vue de profil du DT3. Choisir les dimensions de la face exposée avant de les convertir en mètres.

#### Solution

Le DT3 indique **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface exposée est celle du rectangle de face.

$$S_{\mathrm{PV}}=1{,}559\,\mathrm m\times1{,}046\,\mathrm m$$

$$\boxed{S_{\mathrm{PV}}\simeq1{,}631\,\mathrm{m^2}}$$

### Q6.3

> [!INDICATION]
> L’éclairement est donné par mètre carré. Utiliser la surface trouvée en Q6.2, puis identifier la puissance électrique utile dans le rapport de rendement.

#### Solution

Avec un éclairement énergétique de $G=1\,000\,\mathrm{W/m^2}$, la puissance solaire reçue est le produit de $G$ par la surface du panneau.

$$P_{\mathrm{RP}}=G\,S_{\mathrm{PV}}$$

$$\boxed{P_{\mathrm{RP}}\simeq1\,631\,\mathrm W}$$

Le rendement est le rapport de la puissance électrique utile à la puissance solaire reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\boxed{\eta_{\mathrm{PV}}\simeq19{,}6\,\%}$$

> [!PIEGE]
> La donnée de 320 W concerne la puissance électrique en sortie. La puissance incidente se calcule avec l’éclairement de 1 000 W/m² et la surface de face du panneau. Conserver la surface avant arrondi donne le rendement annoncé par le DT3.

### Q6.4

> [!INDICATION]
> Suivre les fils à partir des bornes de chaque panneau. Repérer les connexions communes aux deux panneaux et les liaisons qui leur imposent d’être traversés l’un après l’autre.

#### Solution

**Figure 1 — Association en série.** Le pôle négatif d’un module est relié au pôle positif de l’autre. Les deux pôles libres constituent la sortie.

**Figure 2 — Association en parallèle.** Les deux pôles positifs sont reliés entre eux, et les deux pôles négatifs entre eux.

### Q6.5

> [!INDICATION]
> Calculer la tension et le courant d’une seule chaîne de modules identiques.

> [!INDICATION]
> Le bloc de jonctions rassemble plusieurs chaînes. Pour ce regroupement, identifier la grandeur commune aux branches et celle qui s’additionne.

#### Solution

Les 13 modules en série additionnent leurs tensions. Les 9 chaînes en parallèle ont la même tension et additionnent leurs courants.

$$U_{\mathrm{bloc}}=13\times54{,}7\,\mathrm V$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\,\mathrm V}$$

$$I_{\mathrm{bloc}}=9\times5{,}86\,\mathrm A$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\,\mathrm A}$$

> [!METHODE]
> Le produit de la tension et du courant du bloc doit redonner la puissance d’un module multipliée par 117. C’est un moyen de vérifier que les deux facteurs, 13 modules par chaîne et 9 chaînes, ont chacun été utilisés une fois.

### Q6.6

> [!INDICATION]
> Faire la division euclidienne du nombre de blocs par le nombre d’onduleurs. Répartir le reste en limitant l’écart entre les lignes du DR7.

#### Solution

La division de 101 par 6 donne 16 blocs par onduleur et un reste de 5 blocs. On ajoute un bloc à chacun de cinq onduleurs pour limiter l’écart de charge à un seul bloc.

| Ligne du DR7 | Onduleur 1 | Onduleur 2 | Onduleur 3 | Onduleur 4 | Onduleur 5 | Onduleur 6 |
|---|---:|---:|---:|---:|---:|---:|
| Nombre de blocs | **17** | **17** | **17** | **17** | **17** | **16** |

### Q6.7

> [!INDICATION]
> Partir d’un onduleur qui reçoit le plus grand nombre de blocs. Identifier sa tension et son courant d’entrée avant de calculer la puissance.

#### Solution

Les 17 blocs en parallèle conservent la tension de 711,1 V et leurs courants s’ajoutent.

$$I_{\text{entrée}}=17\,I_{\mathrm{bloc}}$$

$$\boxed{I_{\text{entrée}}\simeq896{,}6\,\mathrm A}$$

$$P_{\text{entrée}}=U_{\mathrm{bloc}}\,I_{\text{entrée}}$$

$$\boxed{P_{\text{entrée}}\simeq638\,\mathrm{kW}}$$

Au point de fonctionnement étudié, l’onduleur doit accepter **environ 900 A et 638 kW côté continu**, ce qui conduit à une puissance nominale admissible à l’entrée de l’ordre de **640 kW**.

> [!METHODE]
> Pour dimensionner l’entrée continue, utiliser le courant de la ligne à 17 blocs. La tension obtenue en Q6.5 reste commune à tous les blocs de cette ligne. La comparaison avec QC.1 confirme que cette tension nominale est dans la plage d’entrée indiquée.

## Partie A — Le système de suivi du soleil permet-il d’optimiser la production de la centrale ?

On mesure d’abord le supplément de production dû à la mobilité des panneaux. On en déduit le gain après alimentation des moteurs. **Rappel de cours.** Un gain relatif se calcule sur la valeur de départ. À puissance constante, l’énergie est le produit de la puissance par le temps de fonctionnement.

### QA.1

> [!INDICATION]
> Sur chaque graphique, identifier la courbe du tracker dans la légende. Relever les mois ou les heures où elle passe au-dessus de celle de la structure fixe.

#### Solution

Sur le graphique mensuel du DTS1, la production avec tracker est supérieure **de mars à octobre**. Sur la journée ensoleillée de juin représentée, l’avantage est marqué **le matin, d’environ 5 h à midi, puis l’après-midi et en soirée, de 13 h environ à 20 h**. Les courbes se rejoignent autour du maximum de milieu de journée.

> [!METHODE]
> Le graphique 1 décrit une journée typique ensoleillée de juin. Le graphique 2 décrit des productions mensuelles. Chaque intervalle doit être associé à la durée et aux conditions du graphique qui le fournit.

### QA.2

> [!INDICATION]
> Dans le DRS1, repérer les trois cases vides. Retrouver leur mois et leur série dans le graphique 2 du DTS1.

> [!INDICATION]
> Faire la somme de chaque ligne. Dans le calcul du gain en pourcentage, choisir la production qui correspond à l’état de départ.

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

> [!INDICATION]
> Identifier la production annuelle qui sert de base au gain relatif. Utiliser de préférence le quotient issu du tableau avant d’arrondir le pourcentage.

#### Solution

On applique à la production de la centrale sans tracker le gain relatif estimé sur le DRS1.

$$G_{\mathrm{centrale}}=\frac{G_{\mathrm{ap}}}{E_{\mathrm{fixe}}}\,E_{\mathrm{centrale,fixe}}$$

$$G_{\mathrm{centrale}}\simeq\frac{196}{1\,330}\times4\,970\,\mathrm{MWh}$$

$$\boxed{G_{\mathrm{centrale}}\simeq732\,\mathrm{MWh}}$$

> [!METHODE]
> Quelques dixièmes de point de pourcentage, appliqués aux 4 970 MWh de la centrale, déplacent le résultat de plusieurs MWh. Garder le quotient du DRS1 pendant le calcul et annoncer la valeur comme une estimation.

### QA.4

> [!INDICATION]
> Exprimer dans des unités compatibles la puissance d’un moteur et la durée pendant laquelle il tourne dans l’année. Étendre ensuite le calcul aux 101 équipements.

#### Solution

Le fonctionnement cumulé par moteur représente $365\times2/60$ heures par an. Les 2 minutes journalières comprennent l’aller-retour.

$$E_{\mathrm{acm}}=101\times4{,}680\,\mathrm{kW}\times\frac{2}{60}\,\mathrm h\times365$$

$$\boxed{E_{\mathrm{acm}}\simeq5{,}75\,\mathrm{MWh}}$$

> [!PIEGE]
> Le moteur tourne environ 12 h 10 min sur une année de 365 jours. Cette durée cumule déjà les trajets d’aller et de retour, car le sujet donne deux minutes pour le cycle entier.

### QA.5

> [!INDICATION]
> Le supplément de production calculé en QA.3 doit aussi alimenter les moteurs. Calculer le supplément restant, puis comparer les deux ordres de grandeur.

#### Solution

On retranche la consommation des motoréducteurs au supplément de production. En conservant le rapport issu du DRS1 avant arrondi,

$$G_{\mathrm{net}}=G_{\mathrm{centrale}}-E_{\mathrm{acm}}$$

$$\boxed{G_{\mathrm{net}}\simeq727\,\mathrm{MWh}}$$

Les motoréducteurs consomment environ **0,8 % de l’énergie supplémentaire**. Le tracking reste nettement avantageux dans ce bilan, avec un gain net proche de **15 %** de la production sans tracker.

## Partie B — Comment optimiser la puissance fournie par les panneaux photovoltaïques ?

Les courbes du DTS2 donnent le courant et la puissance d’un module pour plusieurs ensoleillements. **Rappel de cours.** Le point de fonctionnement fixe à la fois $U$ et $I$, donc leur produit $P$. Un contrôleur MPPT recherche la tension qui rend ce produit maximal pour l’ensoleillement du moment.

### QB.1

> [!INDICATION]
> Tracer une verticale à 48 V. Lire les intersections avec les courbes de puissance sur l’axe gradué en watts.

#### Solution

À l’abscisse 48 V sur le DTS2, relever sur l’axe droit les ordonnées des cinq courbes de puissance $P=f(U)$. On obtient les valeurs approchées suivantes pour le DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| $P_{\mathrm{PV}}$ avec onduleur classique (W) | **59** | **109** | **169** | **236** | **299** |

> [!METHODE]
> Pour contrôler la lecture à 1 000 W/m², on peut relever le courant à 48 V sur l’axe gauche, soit environ 6,2 A. Le produit par 48 V donne une puissance de l’ordre de 300 W.

### QB.2

> [!INDICATION]
> Pour chaque couleur de courbe de puissance, chercher le point le plus haut. L’ordonnée de ce point donne la grandeur demandée.

#### Solution

Pour chaque ensoleillement, relever sur le DTS2 l’ordonnée du sommet de la courbe de puissance correspondante. C’est le point de fonctionnement visé par le MPPT.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| $P_{\mathrm{PV}}$ avec onduleur MPPT (W) | **65** | **116** | **187** | **260** | **330** |

> [!METHODE]
> Le DTS2 donne les puissances à utiliser dans toute la partie B, y compris le sommet proche de 330 W à 1 000 W/m². Le DT3 fournit la puissance nominale de 320 W dans les conditions de référence utilisées en partie 6.

### QB.3

> [!INDICATION]
> Utiliser les puissances de QB.1. Quelle unité d’énergie obtient-on lorsqu’on multiplie des watts par des heures ?

#### Solution

Pour une puissance constante sur deux heures, l’énergie fournie est

$$E=P\,\Delta t$$

On multiplie chaque puissance de QB.1 par 2 h, ce qui donne la ligne B.3 du DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| Énergie avec onduleur classique (Wh) | **118** | **218** | **338** | **472** | **598** |

### QB.4

> [!INDICATION]
> Reprendre le calcul pour chaque intervalle de deux heures avec les puissances relevées en QB.2.

#### Solution

On multiplie chaque puissance maximale de QB.2 par 2 h, ce qui donne la ligne B.4 du DRS2.

| Ensoleillement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| Énergie avec onduleur MPPT (Wh) | **130** | **232** | **374** | **520** | **660** |

### QB.5

> [!INDICATION]
> Additionner les énergies des cinq créneaux pour chaque configuration. Garder l’unité des cases du tableau DRS2.

#### Solution

Les cinq périodes sont successives. Les énergies se cumulent pour chaque configuration.

$$E_{\mathrm{TC}}\simeq(118+218+338+472+598)\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{TC}}\simeq1\,744\,\mathrm{Wh}}$$

$$E_{\mathrm{TMPPT}}\simeq(130+232+374+520+660)\,\mathrm{Wh}$$

$$\boxed{E_{\mathrm{TMPPT}}\simeq1\,916\,\mathrm{Wh}}$$

### QB.6

> [!INDICATION]
> Former la différence des deux énergies totales. Identifier l’énergie disponible avant le changement d’onduleur pour choisir le dénominateur.

#### Solution

On rapporte le supplément d’énergie à l’énergie fournie avec l’onduleur classique.

$$G_{\mathrm{MPPT}\%}=\frac{E_{\mathrm{TMPPT}}-E_{\mathrm{TC}}}{E_{\mathrm{TC}}}$$

$$\boxed{G_{\mathrm{MPPT}\%}\simeq9{,}9\,\%}$$

**Le MPPT augmente d’environ 10 % l’énergie fournie par le module sur le profil étudié.** L’adaptation de la tension permet de rester près du maximum de puissance lorsque l’ensoleillement change.

## Partie C — Quelle est l’influence de la température sur le fonctionnement de l’onduleur ?

On confronte la caractéristique en température au domaine admissible de l’onduleur. **Rappel de cours.** Pour une courbe monotone sur un intervalle, les valeurs aux deux extrémités déterminent le minimum et le maximum. On peut donc vérifier le fonctionnement sur tout l’intervalle à partir de ces deux lectures.

### QC.1

> [!INDICATION]
> Repérer dans le DTS3 la caractéristique de l’onduleur qui porte sur son entrée continue. Relever les deux limites de cette caractéristique.

#### Solution

Le bloc « Onduleur » du DTS3 indique une plage admissible à l’entrée continue comprise **entre 500 et 820 V**.

### QC.2

> [!INDICATION]
> Sur le DTS4, partir des valeurs horizontales correspondant aux températures extrêmes, puis passer par la courbe avant de lire la tension.

#### Solution

Sur le DTS4, reporter chaque température extrême sur l’axe horizontal et projeter le point correspondant de la droite sur l’axe des tensions.

$$\boxed{U(-20\,^\circ\mathrm C)\simeq810\,\mathrm V}$$

$$\boxed{U(70\,^\circ\mathrm C)\simeq610\,\mathrm V}$$

### QC.3

> [!INDICATION]
> Vérifier le sens de variation de la courbe sur toute la plage. Associer ensuite chaque température extrême à la borne de tension qui pourrait limiter le fonctionnement.

#### Solution

La tension décroît sur l’intervalle de température. Elle est maximale au froid, autour de 810 V, et minimale à chaud, autour de 610 V. Ces deux tensions sont dans la plage autorisée de 500 à 820 V. **Selon le DTS4, l’installation couvre toute la plage de température du site.**

> [!METHODE]
> La limite haute de 820 V est celle à surveiller au froid. L’écart lu avec la tension à −20 °C est d’environ 10 V. À chaud, on dispose d’une marge d’environ 110 V au-dessus de la limite basse.

## Partie D — Quelle est l’influence des différents rendements des constituants sur le rendement global de la centrale ?

Dans le DRS3, la puissance utile de chaque étage alimente le suivant. **Rappel de cours.** Une perte donnée en kW se soustrait. Un rendement exprimé en pourcentage se convertit en coefficient multiplicateur.

### QD.1

> [!INDICATION]
> Suivre les flèches du DRS3 depuis la sortie des panneaux et repérer à quel endroit sont indiquées les pertes Joule.

> [!INDICATION]
> À chaque convertisseur, appliquer son rendement à la puissance disponible juste à son entrée.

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

> [!PIEGE]
> Les 38 kW représentent déjà la perte sur l’ensemble des liaisons des neuf zones. La multiplication par les rendements de 98 % et de 96 % s’effectue ensuite sur les puissances qui arrivent à chacun des deux étages.

### QD.2

> [!INDICATION]
> Pour chaque rendement, choisir la frontière du groupe étudié et écrire le rapport de sa sortie utile à son entrée. Utiliser d’abord les deux extrémités de la chaîne, puis comparer les étages.

#### Solution

Le rendement global rapporte la puissance utile injectée à la puissance solaire incidente $P_E$, égale à 19 270 kW sur le DRS3.

$$\eta_G=\frac{P_S}{P_E}$$

$$\boxed{\eta_G\simeq18{,}3\,\%}$$

Le rendement des modules vaut

$$\eta_{\mathrm{panneaux}}=\frac{P}{P_E}$$

$$\eta_{\mathrm{panneaux}}\simeq19{,}6\,\%$$

Il est inférieur à ceux des liaisons (environ 99 %), des onduleurs (98 %) et des postes de transformation (96 %). **Les panneaux photovoltaïques constituent le groupe de plus faible rendement.**

> [!METHODE]
> On obtient aussi le rendement global en multipliant les quatre rendements. Dans le produit $(P/P_E)(P_L/P)(P_{\mathrm{OND}}/P_L)(P_S/P_{\mathrm{OND}})$, toutes les puissances intermédiaires se simplifient. On retrouve bien $P_S/P_E$.

## Bilan

Le cas étudié associe un bilan économique, des choix d’implantation et des bilans de puissance. Sous les hypothèses du sujet, les 101 blocs et leurs 11 817 modules couvrent l’équivalent de la consommation annuelle d’Aléria. Le temps de retour simple est d’environ 18,6 ans. L’ordre de grandeur du gain net du suivi est de 727 MWh par an, avec des moteurs qui absorbent environ 5,75 MWh par an. Sur le profil journalier donné, la commande MPPT apporte environ 10 % d’énergie supplémentaire. Du rayonnement à l’électricité injectée, le rendement global est de 18,3 % environ.

- **Bilans et conversions.** En Q1.2, Q1.5 et QA.4, écrire les unités pendant le calcul. Un rendement, un gain relatif et un temps de retour ont chacun une grandeur de référence à identifier. QD.2, QA.2 et Q1.6 en donnent trois applications.
- **Lecture des schémas.** Pour l’ombre, tracer le rayon qui rase un bord et chercher le moment où il quitte l’autre rangée. Pour l’implantation, tester la place occupée par des rectangles entiers. Pour les efforts, passer de la force inclinée à ses projections, puis repérer la ligne d’action.
- **Capteur et réseau.** En Q5.1–Q5.5, revoir la lecture d’une pente, le calcul du pas d’un convertisseur et l’usage d’un masque IPv4. Ce sont trois vérifications directement réutilisables avec d’autres valeurs.
- **Chaîne de puissance.** Refaire Q6.5 avec un autre nombre de branches, puis QD.1 en écrivant la puissance d’entrée de chaque étage. Q6.7 et QC.3 examinent deux contraintes complémentaires à l’entrée de l’onduleur, la puissance à accepter et la plage de tension.
