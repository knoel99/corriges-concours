# Bac technologique STI2D — sti 2d nc 2017 remplacement 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2d408330b91a7e7fd13bdbe39c2689303f4e7897#diff-4a5eea5d58b03ba2431c55756a2da09100d3c6be3114d1227f85e6fb9ff772fe) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux 17ET2D dure quatre heures, avec calculatrice autorisée. La partie 1 étudie le tram-train Mulhouse–Vallée de la Thur sous quatre angles. Elle aborde les émissions de CO₂, l’accès depuis les quais, le passage entre deux réseaux électriques et l’information des voyageurs en cas de panne du GPS. La partie 2, indépendante, vérifie le dimensionnement des appareils d’appui du pont Foch sous charge verticale et lors des variations de température.

## Partie 1 — Étude du système tram-train

**Étude 1.1 — Quel est l’impact du tram-train sur les émissions de GES liées au trafic routier ?**

### Q1.1.1

#### Solution

Sur les 25 km routiers, 20 km sont périurbains et 5 km urbains. Les facteurs du DT1 sont exprimés en grammes de CO₂ par passager-kilomètre. On multiplie chacun par la distance correspondante, puis on convertit les grammes en kilogrammes.

$$
E_{\mathrm{voiture}} = \frac{20 \times 161{,}7 + 5 \times 206}{1\,000}\,\mathrm{kg}
$$

$$
\boxed{E_{\mathrm{voiture}} = 4{,}264\,\mathrm{kg}}
$$

Sur 22 km, le tram-train est assimilé au RER.

$$
E_{\text{tram-train}} = \frac{22 \times 6{,}2}{1\,000}\,\mathrm{kg}
$$

$$
\boxed{E_{\text{tram-train}} = 0{,}1364\,\mathrm{kg}}
$$

Ces émissions s’entendent **par passager et par trajet simple**.

### Q1.1.2

#### Solution

Le nombre de navetteurs quotidiens est le trafic dans un sens multiplié par la part domicile-travail.

$$
N = 30\,000 \times 0{,}30
$$

Chacun des 9 000 navetteurs effectue deux trajets par jour. Sur une année, on compte 230 jours travaillés.

$$
M_{\mathrm{jour}} = 2N E_{\mathrm{voiture}}
$$

$$
\boxed{M_{\mathrm{jour}} = 76{,}752\,\mathrm{t}}
$$

$$
M_{\mathrm{an}} = 230 M_{\mathrm{jour}}
$$

$$
\boxed{M_{\mathrm{an}} = 17\,652{,}96\,\mathrm{t}}
$$

### Q1.1.3

#### Solution

Le report concerne $0{,}05N$, soit 450 navetteurs et donc 207 000 trajets simples sur l’année. Pour chacun, l’économie est la différence entre les émissions de la voiture et du tram-train.

$$
\Delta M_{\mathrm{an}} = 2 \times 230 \times 0{,}05N \left(E_{\mathrm{voiture}}-E_{\text{tram-train}}\right)
$$

$$
\boxed{\Delta M_{\mathrm{an}} \approx 854\,\mathrm{t}}
$$

### Q1.1.4

#### Solution

**Le report modal étudié contribue à l’objectif de réduction des émissions du PDU.** Il économiserait environ 854 tonnes de CO₂ par an sur les déplacements domicile-travail d’un axe qui représente 20 % des GES routiers de la zone. À l’échelle de tout le PDU, la figure 2 du DT1 indique une baisse des émissions routières de 475 à 440 kilotonnes d’équivalent CO₂ entre 2010 et 2013. Le graphique mesure une évolution globale des émissions de GES du transport routier de la zone. Le calcul du report modal chiffre un effet de moindre ampleur, limité aux trajets transférés dans le scénario.

**Étude 1.2 — Comment faciliter l’accès au tram-train des passagers PMR ?**

### Q1.2.1

#### Solution

Selon l’arrêté du 18 janvier 2008 reproduit dans le DT2, les lacunes maximales entre le quai et le seuil accessible sont de **50 mm horizontalement et 50 mm verticalement**, dans les conditions de référence définies par l’arrêté. L’extrait du 1er août 2006 concerne le cheminement accessible. Il admet un **ressaut de 20 mm au plus**, à bord arrondi ou chanfreiné, lorsque cet écart de niveau est inévitable. En cas de dénivellation nécessitant un plan incliné, la pente indiquée est de **5 % au plus**.

### Q1.2.2

#### Solution

La rame est centrée, si bien que la réduction de largeur de 34 mm éloigne le seuil de chaque quai de 17 mm. En zone urbaine, on ajoute ce retrait à la lacune nominale du tramway.

$$
H_{\mathrm{urbain}} = 35\,\mathrm{mm} + 17\,\mathrm{mm}
$$

$$
\boxed{H_{\mathrm{urbain}} = 52\,\mathrm{mm}}
$$

Selon le DT3, la distance de l’axe de la voie au nez du quai est de 1 555 mm sur le réseau ferré national et de 1 337 mm en zone urbaine. On ajoute la différence de ces cotes à la lacune urbaine.

$$
H_{\mathrm{RFN}} = H_{\mathrm{urbain}} + (1\,555-1\,337)\,\mathrm{mm}
$$

$$
\boxed{H_{\mathrm{RFN}} = 270\,\mathrm{mm}}
$$

**Les deux lacunes horizontales dépassent 50 mm.** Dans les deux cas, le seuil fixe seul est insuffisant pour respecter la limite du DT2.

### Q1.2.3

#### Solution

On complète la figure 1 du DR1 selon l’ordre de la chaîne d’énergie.

| Fonction | Constituant |
| --- | --- |
| Alimenter | Réseau électrique de la rame du tram-train |
| Distribuer | Contacteurs de l’unité de commande |
| Convertir | Moteur électrique de l’unité d’entraînement |
| Adapter | Réducteur de l’unité d’entraînement |
| Transmettre | Ensemble pignon-crémaillère de l’unité de poussée |

### Q1.2.4

#### Solution

Les cinq cartouches à compléter sur le DR1, figure 2, se rapportent aux liaisons suivantes.

| Emplacement | Flux à inscrire |
| --- | --- |
| Entrée de l’unité d’entraînement, vers le moteur | W électrique |
| Du moteur au réducteur | W mécanique rotation |
| Sortie du réducteur, à la sortie de l’unité d’entraînement | W mécanique rotation adaptée |
| Entrée de l’unité de poussée, vers le pignon | W mécanique rotation adaptée |
| Sortie de la crémaillère, à la sortie de l’unité de poussée | W mécanique translation |

### Q1.2.5

#### Solution

Pour le pignon, le diamètre primitif est le produit du module par le nombre de dents.

$$
d_p = m Z_p
$$

$$
d_p = 24\,\mathrm{mm}
$$

Le rapport de réduction est pris comme le rapport de la fréquence de sortie à celle du moteur.

$$
n_p = rn
$$

$$
n_p = 100\,\mathrm{tr\,min^{-1}}
$$

La crémaillère avance d’une circonférence primitive par tour du pignon. Une fois $d_p$ converti en mètres et $n_p$ exprimé en tours par minute, la vitesse en mètres par seconde s’obtient par la relation suivante.

$$
v = \pi d_p \frac{n_p}{60}
$$

$$
\boxed{v \approx 0{,}126\,\mathrm{m\,s^{-1}}}
$$

### Q1.2.6

#### Solution

Le DT4 indique une **course maximale de 370 mm**. Avec la vitesse constante de Q1.2.5, le temps est le quotient de la course par la vitesse.

$$
t = \frac{c_{\max}}{v}
$$

$$
\boxed{t \approx 2{,}94\,\mathrm{s}}
$$

**Le déploiement respecte la durée maximale de 3 s** fixée par l’exigence 21 du DT6 dans les conditions du calcul.

**Partie 1.3 — Comment passer du réseau électrique Tram au réseau SNCF ?**

### Q1.3.1

#### Solution

Le DT7 associe à chacun des trois états de la rame une configuration des interrupteurs. Le DR2 se complète ainsi.

| Grandeur | Zone SNCF (Train) | Zone de transition | Zone urbaine (Tram) |
| --- | --- | --- | --- |
| Forme d’onde | Alternative, 50 Hz | Absence de tension d’alimentation | Continue |
| Valeur de tension | 25 000 V | 0 V | 750 V |
| État de Qsncf | Fermé | Fermé | Ouvert |
| État de Qtram | Ouvert | Fermé | Fermé |
| État de Qcouplage | Ouvert | Fermé | Fermé |

### Q1.3.2

#### Solution

Sur le DT8, on relève l’abscisse du point où la vitesse atteint zéro.

$$
\boxed{t_{\text{arrêt}} \approx 42\,\mathrm{s}}
$$

### Q1.3.3

#### Solution

Sur la courbe de position du DR2, tracer la verticale à l’abscisse 42 s jusqu’à la courbe, puis l’horizontale jusqu’à l’axe des positions. Cette ordonnée donne la distance d’arrêt puisque la position de départ est nulle. Le tableau donne 173,46 m à 42 s, puis le même relevé à 44 s et à 46 s.

$$
\boxed{d_{\text{arrêt}} = 173{,}46\,\mathrm{m}}
$$

### Q1.3.4

#### Solution

À 30 km/h en entrée de zone, la distance d’arrêt en roue libre dépasse la longueur de la section neutre.

$$
173{,}46\,\mathrm{m} > 100\,\mathrm{m}
$$

**La rame peut franchir la zone de transition dans les conditions de l’essai.** Elle atteint la fin de la section avant de s’arrêter.

**Étude 1.4 — Comment informer les voyageurs en l’absence de GPS ?**

### Q1.4.1

#### Solution

Le SIV doit déclencher automatiquement les informations visuelles et acoustiques selon l’endroit atteint (DT9).

- **Affichage interne** — il est commandé d’après les données du GPS ou les impulsions de l’odomètre.
- **Affichage externe** — les voyageurs à quai voient la destination, c’est-à-dire la gare terminus.
- **Annonces vocales** — avant l’entrée en gare, le SIV annonce le prochain arrêt et le nom de la gare.

### Q1.4.2

#### Solution

**a)** Le récepteur GPS exploite les signaux d’au moins trois satellites de puissance suffisante selon le DT10. L’ordinateur UKR utilise les coordonnées obtenues pour repérer la rame sur le parcours.

**b)** Les annonces et affichages des arrêts en gare sont **déclenchés automatiquement** par le SIV en fonction de la position obtenue.

### Q1.4.3

#### Solution

**a)** L’UKR combine le sens de marche déterminé à l’aide du gyromètre avec la distance déduite des impulsions. Le DT10 prévoit, en stratégie A, une **synchronisation par l’ouverture des portes avant deux minutes de trajet**.

**b)** Le conducteur déclenche **manuellement** les annonces et les affichages des arrêts en gare via l’IHM.

### Q1.4.4

#### Solution

**a)** En stratégie B, l’UKR calcule la distance parcourue depuis le dernier repère à partir des impulsions de l’odomètre. Dans cet état, le DT10 indique une absence de synchronisation via les portes après deux minutes de trajet.

**b)** Le conducteur déclenche **manuellement** les annonces et les affichages des arrêts en gare via l’IHM.

### Q1.4.5

#### Solution

Il s’agit d’un **codeur incrémental**. Le passage des créneaux devant les détecteurs à effet Hall produit des impulsions. Le boîtier les compte ou les décompte suivant le sens de rotation et obtient ainsi une position relative à la dernière remise à zéro.

### Q1.4.6

#### Solution

Chaque créneau donne une impulsion de distance comptée. La roue possède 64 créneaux, donc la **résolution est de 64 impulsions par tour**.

### Q1.4.7

#### Solution

En roulement sans glissement, un tour correspond à la circonférence de la roue du tram-train, de diamètre $D = 0{,}6\,\mathrm{m}$, valeur donnée par l’énoncé.

$$
d_{\mathrm{tour}} = \pi D
$$

$$
\boxed{d_{\mathrm{tour}} \approx 1{,}885\,\mathrm{m}}
$$

Le pas de distance est cette circonférence divisée par le nombre $N_p$ d’impulsions par tour.

$$
p = \frac{d_{\mathrm{tour}}}{N_p}
$$

$$
\boxed{p \approx 0{,}02945\,\mathrm{m}}
$$

### Q1.4.8

#### Solution

Avec $N$ le nombre d’impulsions reçues, la distance estimée vaut $Np$. On garde le pas avant arrondi pour le calcul.

$$
d_{\mathrm{est}} = 64\,286 \times \frac{\pi \times 0{,}6}{64}\,\mathrm{m}
$$

$$
\boxed{d_{\mathrm{est}} \approx 1\,893{,}38\,\mathrm{m}}
$$

### Q1.4.9

#### Solution

On retranche la distance réelle de 1 884 m à la distance estimée.

$$
e = d_{\mathrm{est}} - d_{\mathrm{ref}}
$$

$$
\boxed{e \approx +9{,}38\,\mathrm{m}}
$$

L’odomètre surestime la distance.

### Q1.4.10

#### Solution

On rapporte l’erreur à la distance réelle du premier tronçon pour obtenir la dérive relative.

$$
\tau = \frac{e}{d_{\mathrm{ref}}}
$$

$$
\tau \approx 0{,}498\,\%
$$

À dérive relative constante, l’erreur sur 22 km est proportionnelle à la distance.

$$
e_{\mathrm{total}} = \tau \times 22\,000\,\mathrm{m}
$$

$$
\boxed{e_{\mathrm{total}} \approx +110\,\mathrm{m}}
$$

### Q1.4.11

#### Solution

**L’usure des roues** peut rendre leur diamètre réel inférieur au diamètre d’étalonnage. Chaque impulsion représente alors une distance réelle plus courte que celle calculée. **Le patinage** peut aussi fausser le comptage de la distance parcourue sur la voie.

### Q1.4.12

#### Solution

Si l’événement d’ouverture est associé à une gare connue, le recalage étudié dans cette question rétablit la position de référence à chaque arrêt. **L’erreur s’accumule alors sur un seul trajet intergare**, au lieu d’atteindre environ 110 m sur toute la ligne à dérive constante. L’odométrie est donc pertinente pour estimer la position entre deux gares avec ce recalage. Dans la stratégie B décrite par le DT10, le calcul odométrique sert au suivi du parcours et les annonces restent déclenchées manuellement par le conducteur. Ce raisonnement suppose que l’ouverture des portes recale la position à chaque gare. Or le DT10 exclut cette synchronisation en stratégie B après deux minutes de trajet : la conclusion vaut donc pour les intergares parcourues dans ce délai.

## Partie 2 — Étude du pont Foch

### Q2.1

#### Solution

Le DT12 classe les usagers qui franchissent le pont en quatre catégories : **les usagers en voiture** (automobilistes), **les usagers légers** (piétons et cyclistes), **les usagers spéciaux** (camions) et **les usagers en transports en commun** (voyageurs du tram-train).

### Q2.2

#### Solution

Sur la vue A du DR3, inscrire **« tablier »** au repère supérieur, qui pointe la dalle portant la chaussée et les voies, et **« poutres »** au repère de gauche, qui pointe les éléments sous la dalle. Le repère inférieur de droite désigne l’**« appareil d’appui »**, interposé entre une poutre et la culée.

### Q2.3

#### Solution

Pour chaque poste, le DR4 donne une masse par unité de volume, de surface ou de longueur. On multiplie cette donnée par le volume, la surface ou la longueur correspondants. Les valeurs du tableau ci-dessous sont en tonnes.

| Poste du DR4 | Calcul de la masse | Masse en t |
| --- | --- | ---: |
| Tablier | $28{,}234 \times 16{,}5 \times 0{,}15 \times 2{,}5$ | 174,70 |
| Poutres | $0{,}30 \times 0{,}60 \times 16{,}5 \times 2{,}5 \times 57$ | **423,23** |
| Revêtement | $28{,}234 \times 16{,}5 \times 0{,}16$ | **74,54** |
| Bordure | $82{,}876 \times 0{,}280 + 382{,}985 \times 0{,}925$ | 377,47 |
| Garde-corps | $0{,}105 \times 16{,}5$ | 1,73 |
| Corniche | $0{,}950 \times 16{,}5$ | **15,68** |

La masse totale est la somme des six postes.

$$
M = \sum_i m_i
$$

$$
\boxed{M \approx 1\,067{,}33\,\mathrm{t}}
$$

En additionnant les valeurs déjà arrondies du tableau, on obtient 1 067,35 t.

### Q2.4

#### Solution

Chaque poutre repose sur deux appareils d’appui. La charge verticale due au poids propre se répartit uniformément sur les 114 appareils. En tonnes, comme dans le DR4, elle s’exprime par la masse équivalente suivante.

$$
G = \frac{M}{2 \times 57}
$$

$$
\boxed{G \approx 9{,}36\,\text{t par appui}}
$$

### Q2.5

#### Solution

Les trois cas de surcharge donnés valent 4,79 t, 12,29 t et 12,73 t par appui. Le cas le plus défavorable est donc **la surcharge du tramway, de 12,73 t par appui**.

### Q2.6

#### Solution

On applique la combinaison à l’état limite ultime au poids propre de 9,36 t et à la surcharge du tramway de 12,73 t.

$$
P_u = 1{,}35G + 1{,}50Q
$$

$$
P_u = (1{,}35 \times 9{,}36 + 1{,}50 \times 12{,}73)\,\mathrm{t}
$$

$$
\boxed{P_u \approx 31{,}73\,\mathrm{t}}
$$

### Q2.7

#### Solution

La référence $150 \times 200 \times 2\,(8+2)$ indique des dimensions en plan de **150 mm sur 200 mm**, **deux frettes en acier**, un feuillet intermédiaire d’**élastomère de 8 mm** et une épaisseur de **2 mm par frette**. Selon la disposition illustrée dans le DT14, les deux couches extérieures d’élastomère font chacune 4 mm.

Le DT14 donne une charge verticale admissible de 45 t à la ligne $150 \times 200$ et dans la colonne $n(8+2)$.

$$
31{,}73\,\mathrm{t} < 45\,\mathrm{t}
$$

**La référence choisie supporte la charge verticale à l’ELU.**

### Q2.8

#### Solution

La variation de longueur de la poutre est le produit de la déformation unitaire $\varepsilon$ par sa longueur $L$, de 16,5 m d’après le DT13.

$$
\Delta L = \varepsilon L
$$

En courte durée, la dilatation maximale est obtenue pour $\varepsilon = 3 \times 10^{-4}$.

$$
\boxed{\Delta L_{+} = +4{,}95\,\mathrm{mm}}
$$

La contraction maximale correspond à $\varepsilon = -4 \times 10^{-4}$.

$$
\boxed{\Delta L_{-} = -6{,}60\,\mathrm{mm}}
$$

**La contraction de courte durée est le cas le plus défavorable.** Son amplitude de 6,60 mm dépasse celle du déplacement de longue durée, de 3,86 mm.

### Q2.9

#### Solution

Avec deux couches extérieures de 4 mm et le feuillet intermédiaire de 8 mm, la hauteur nette d’élastomère est de **16 mm**. Pour vérifier l’appareil, on lui applique le déplacement longitudinal le plus défavorable de la poutre, soit une déformation horizontale de **6,60 mm en valeur absolue**.

Le DT14 donne une déformation admissible de $\pm 4n$ mm pour la colonne $n(8+2)$, soit $\pm 8$ mm avec deux frettes.

$$
6{,}60\,\mathrm{mm} < 8\,\mathrm{mm}
$$

**La référence $150 \times 200 \times 2\,(8+2)$ convient** aux sollicitations verticale et thermique étudiées.

## Bilan

Le report modal étudié économise environ **854 t de CO₂ par an**. Le seuil fixe laisse une lacune supérieure à 50 mm sur les deux réseaux. Le marchepied coulissant parcourt sa course maximale en **2,94 s**. La rame dispose de **173,46 m** avant l’arrêt en roue libre pour franchir une section neutre de **100 m**. L’odomètre fournit une estimation de position qui gagne à être recalée en gare.

Pour le pont Foch, la charge verticale de **31,73 t** à l’ELU et le déplacement horizontal maximal de **6,60 mm** restent dans les limites admissibles de l’appareil d’appui étudié.
