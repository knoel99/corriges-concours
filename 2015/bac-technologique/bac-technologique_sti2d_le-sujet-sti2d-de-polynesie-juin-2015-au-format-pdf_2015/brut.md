# Bac technologique STI2D — Le sujet STI2D de Polynésie Juin 2015 au format Pdf 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_le-sujet-sti2d-de-polynesie-juin-2015-au-format-pdf_2015/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (15ET2D, 4 h, coefficient 8) porte sur la **navette maritime électro-solaire du Vieux-Port de Marseille**. La partie I étudie la modernisation du bateau, son autonomie et ses manœuvres. La partie II examine l’accès à bord en fauteuil roulant. Les deux parties sont indépendantes.

## Partie I

La navette « Ferry-boat » a remplacé le « César » en 2010 sur la même liaison entre deux pontons.

## I.1 — Comment moderniser la navette maritime ?

### Q1

#### Solution

**I.1.1 — Parcours.** La navette effectue des allers-retours entre les deux rives. Chaque traversée de 283 m prend environ cinq minutes, embarquement et débarquement compris. Les deux bateaux sont **amphidromes**. La symétrie de la proue et de la poupe permet de repartir en sens inverse sans demi-tour, ce qui réduit le temps et l’espace de manœuvre.

### Q2

#### Solution

**I.1.2 — Continuité esthétique.** Le « Ferry-boat » conserve **les dimensions, la silhouette symétrique, les couleurs, la forme du toit et les grandes surfaces vitrées** du « César ». Les photographies du DT1 illustrent ces correspondances.

### Q3

#### Solution

**I.1.3 — Comparaison des navires, DR1.** Les caractéristiques de construction viennent du DT1. Le DT3 précise la masse à vide du nouveau navire et la puissance de chacun de ses deux moteurs.

| Caractéristique | « César » (1953) | « Ferry-boat » (2010) |
|---|---|---|
| Motorisation de propulsion | Diesel de 45 ch (33 kW) | Deux moteurs électriques sans balais de 15 kW chacun, soit 30 kW |
| Longueur × largeur | 13 m × 4,70 m | 13 m × 4,70 m |
| Masse | 30 t | 11 t à vide |
| Coque | Chêne | Catamaran en composite PVC et fibres de verre |
| Pont | Chêne | Teck |
| Baies vitrées | Verre | Plexiglas, baies latérales courbes et coulissantes |

### Q4

#### Solution

**I.1.4 — Impacts en phase d’utilisation.** À vitesse donnée, l’allègement réduit l’énergie cinétique à fournir à chaque départ. Cet avantage se répète douze fois par heure. Les moteurs électriques évitent la combustion de gazole à bord et réduisent le bruit et les odeurs. **La navette limite ainsi les nuisances locales** pour une capacité inchangée de 45 passagers. Chaque kilowattheure fourni par les panneaux du toit réduit d’autant l’énergie à prélever au quai dans le bilan du sujet.

## I.2 — Valider le choix d’une solution « tout électrique »

### Q5

#### Solution

**I.2.1 — Besoin en énergie, vitesse autorisée.** Un nœud vaut $1{,}852\ \mathrm{km\,h^{-1}}$. Pour quatre nœuds, la conversion donne

$$v=4\times1{,}852\ \mathrm{km\,h^{-1}}$$

$$\boxed{v=7{,}408\ \mathrm{km\,h^{-1}}}$$

### Q6

#### Solution

**I.2.2 — Durée à vitesse constante.** Pour une distance de $0{,}283\ \mathrm{km}$ parcourue à vitesse constante, la durée est

$$t=\frac{d}{v}$$

Le quotient donne des heures, que l’on convertit en secondes.

$$t=\frac{0{,}283}{7{,}408}\times 3\,600\ \mathrm{s}$$

$$\boxed{t\simeq 137{,}5\ \mathrm{s}}$$

La traversée durerait environ **2 min 18 s**.

### Q7

#### Solution

**I.2.3 — Phases de la traversée, DR2.** Les cinq zones du graphe se lisent de gauche à droite.

| Case de gauche à droite | Temps lu sur le DR2 (environ) | Phase |
|---:|---|---|
| 1 | 0 à 24 s | **Accélération** |
| 2 | 24 à 54 s | **Passage ponton 1** |
| 3 | 54 à 98 s | Zone de turbulence |
| 4 | 98 à 124 s | Passage ponton 2 |
| 5 | 124 à 152 s | **Ralentissement** |

Le premier pic, d’environ **18 kW vers 16 s**, correspond à la mise en vitesse du bateau. Le second, d’environ **15 kW vers 2 min 08 s**, correspond au freinage à l’approche du ponton 2. Les hélices consomment de l’énergie pour exercer une poussée opposée au mouvement.

### Q8

#### Solution

**I.2.4 — Durée du relevé.** Le graphe n° 1 du DT6 s’étend sur **2 min 32 s**, environ 14,5 s de plus que le trajet théorique. La navette accélère, adapte sa poussée dans la zone de turbulence puis ralentit pour accoster. Sa vitesse moyenne est donc inférieure à quatre nœuds. Les cinq minutes annoncées incluent aussi les opérations à quai.

### Q9

#### Solution

**I.2.5 — Besoin en énergie par jour, DR2.** Pour une durée de service $T$ exprimée en heures, le nombre de traversées est $N=12T$. Le DT6 donne 237 Wh par traversée en éco-conduite et 338 Wh sans éco-conduite.

$$E_{\mathrm{jour}}=N E_{\mathrm{trajet}}$$

| Durée et mois | Traversées | Avec éco-conduite | Sans éco-conduite |
|---|---:|---:|---:|
| 8 h · janvier, février, novembre, décembre | 96 | **22 752 Wh** | **32 448 Wh** |
| 10 h · mars, avril, septembre, octobre | 120 | **28 440 Wh** | **40 560 Wh** |
| 18 h · mai, juin, juillet, août | 216 | **51 192 Wh** | **73 008 Wh** |

Pour la colonne sans éco-conduite, on retient les **338 Wh par traversée** fournis par le DT6. La puissance moyenne et la durée affichées sur le graphe n° 2 sont incohérentes avec cette donnée. À 8 000 W pendant 132 s, on obtiendrait environ 293 Wh.

### Q10

#### Solution

**I.2.6 — Apport en énergie solaire.** D’après le DT7, la production journalière maximale des panneaux de propulsion atteint environ **18 kWh en juin**. Elle reste inférieure au plus petit besoin journalier en éco-conduite, soit 22,752 kWh. En juin, le besoin atteint 51,192 kWh, soit un déficit d’environ 33,2 kWh. **Même en éco-conduite, aucun des douze mois ne permet l’autonomie solaire.**

### Q11

#### Solution

**I.2.7 — Répartition des panneaux.** Les nombres portés sur les deux branches du bloc « Alimentation électrique » du DT3 indiquent **16 panneaux pour la propulsion et 8 pour le circuit de service** de 24 V.

### Q12

#### Solution

**I.2.8 — Entrées du modèle.** La puissance crête de l’installation de propulsion est la somme des puissances crêtes des panneaux.

$$P_{\mathrm{c}}=nP_{\mathrm{c,unitaire}}$$

$$P_{\mathrm{c}}=16\times220\ \mathrm{Wc}$$

$$\boxed{P_{\mathrm{c}}=3\,520\ \mathrm{Wc}}$$

Les panneaux identiques conservent le rendement donné par le DT3.

$$\boxed{\eta=13{,}8\,\%}$$

### Q13

#### Solution

**I.2.9 — Orientation et inclinaison.** La puissance solaire directe reçue est maximale lorsque les rayons arrivent perpendiculairement au panneau. À Marseille, une surface fixe inclinée vers le sud favorise le captage lorsque le Soleil est bas. Sur la navette, l’inclinaison est nulle. L’orientation du bateau n’a donc pas d’effet sur l’exposition de la face horizontale. **La pose à plat convient aux variations de cap et au soleil haut de l’été**, mais capte moins bien le soleil bas de l’hiver.

### Q14

#### Solution

**I.2.10 — Stockage de l’énergie, constitution d’un parc.** Chaque parc de propulsion doit délivrer 384 V (DT3). La tension nominale d’une batterie STM 5-140 MR est de 6 V (DT9). Les tensions s’additionnent en série.

$$n=\frac{U_{\mathrm{parc}}}{U_{\mathrm{batterie}}}$$

$$n=\frac{384}{6}$$

Il faut **64 batteries en série par parc**, soit 128 batteries de propulsion au total.

### Q15

#### Solution

**I.2.11 — Énergie disponible.** La capacité nominale est de 136 Ah par batterie (DT9). Elle reste de 136 Ah pour chaque série. L’énergie nominale des deux parcs est

$$E_{\mathrm{nom}}=2U_{\mathrm{parc}}C$$

$$E_{\mathrm{nom}}=2\times384\times136\ \mathrm{Wh}$$

$$E_{\mathrm{nom}}=104\,448\ \mathrm{Wh}$$

La profondeur de décharge autorisée donne la fraction utilisable.

$$E_{\mathrm{disponible}}=0{,}70 E_{\mathrm{nom}}$$

$$\boxed{E_{\mathrm{disponible}}=73\,113{,}6\ \mathrm{Wh}}$$

### Q16

#### Solution

**I.2.12 — Dimensionnement et durée de vie.** Un seul parc à 70 % de décharge fournirait 36 556,8 Wh, moins que les 51 192 Wh nécessaires en 18 h d’éco-conduite sans soleil. Avec les deux parcs, le cas le plus exigeant du DR2 est couvert de justesse. La marge sans éco-conduite ni soleil vaut

$$M=E_{\mathrm{disponible}}-E_{\mathrm{jour}}$$

$$M=(73\,113{,}6-73\,008)\ \mathrm{Wh}$$

$$\boxed{M=105{,}6\ \mathrm{Wh}}$$

Pour une énergie solaire utilisable $E_{\mathrm{PV}}$, la profondeur de décharge, exprimée en fraction, est l'énergie prélevée rapportée à l'énergie nominale, selon la définition de l'énoncé :

$$D=\frac{E_{\mathrm{jour}}-E_{\mathrm{PV}}}{E_{\mathrm{nom}}}$$

Le modèle de la page 4 indique une production de 17,9 kWh pour une journée de juillet. On suppose cette énergie intégralement utilisable.

| Journée de 18 h | Énergie prélevée sur le stock | Profondeur de décharge |
|---|---:|---:|
| Sans éco-conduite, sans soleil | 73 008 Wh | 69,9 % |
| Éco-conduite, sans soleil | 51 192 Wh | 49,0 % |
| Éco-conduite, production de juillet de 17,9 kWh | 33 292 Wh | 31,9 % |

Le DT9 donne environ 1 500 cycles à 70 % de décharge, 2 500 à 50 % et 4 500 à 30 %. **L’éco-conduite puis l’apport solaire réduisent la profondeur de décharge et augmentent le nombre de cycles possibles.**

### Q17

#### Solution

**I.2.13 — Charge des batteries.** Les repères du schéma d’alimentation DT4 donnent les tensions suivantes.

| Point | Liaison | Nature de la tension |
|---|---|---|
| 1 | Prise de quai vers les chargeurs | **Alternative** |
| 2 | Sortie des panneaux photovoltaïques de propulsion | **Continue** |
| 3 | Sortie du chargeur de propulsion vers le système de contrôle | **Continue** |
| 4 | Départ 384 V du parc de propulsion 1 | **Continue** |

Le chargeur convertit l’alternatif du réseau en continu pour la charge. Les panneaux et les batteries délivrent du continu.

### Q18

#### Solution

**I.2.14 — Tension de la batterie auxiliaire.** Pour l’identifiant 612, le DT10 place la tension auxiliaire dans le quatrième octet des données, soit `F3`. Sa valeur décimale est

$$N=15\times16+3$$

$$N=243$$

Avec une résolution de 0,1 V par unité de code, on obtient

$$U_{\mathrm{aux}}=243\times0{,}1\ \mathrm{V}$$

$$\boxed{U_{\mathrm{aux}}=24{,}3\ \mathrm{V}}$$

### Q19

#### Solution

**I.2.15 — Codage du courant maximal.** Pour l’identifiant 618, l’intervalle de 0 à 50 A par pas de 0,1 A exige $50/0{,}1+1$ valeurs, soit **501 codes** en comptant zéro. Un octet non signé offre $2^8$ codes, de 0 à 255, donc un courant maximal de 25,5 A. Avec 9 bits, on dispose de 512 codes. **Il faut donc au moins 9 bits**. Le protocole réserve les octets 2 et 3 à ce champ.

### Q20

#### Solution

**I.2.16 — Impact écologique, moyenne de 2013.** De janvier à décembre, les douze facteurs du DT8, en grammes équivalent CO₂ par kWh, sont 48, 54, 57, 41, 23, 19, 40, 34, 47, 50, 46 et 34. Leur somme vaut 493. En donnant le même poids à chaque mois, on obtient

$$\overline{f}=\frac{f_1+\cdots+f_{12}}{12}$$

$$\overline{f}=\frac{493}{12}\ \mathrm{g}\,\text{éq.}\,\mathrm{CO_2/kWh}$$

$$\boxed{\overline{f}\simeq41{,}08\ \mathrm{g}\,\text{éq.}\,\mathrm{CO_2/kWh}}$$

### Q21

#### Solution

**I.2.17 — Émissions évitées.** Les panneaux évitent de prélever 4 400 kWh par an sur le réseau. Pour exprimer en kilogrammes la masse obtenue en grammes, on divise par mille.

$$m_{\text{évitée}}=E_{\text{économisée}}\overline{f}$$

$$m_{\text{évitée}}=\frac{4\,400\times493}{12\times1\,000}\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2/an}$$

$$\boxed{m_{\text{évitée}}\simeq181\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2/an}}$$

### Q22

#### Solution

**I.2.18 — Synthèse.** En éco-conduite, les 216 traversées de la plus longue journée demandent 51,192 kWh. Les deux parcs chargés en fournissent 73,114 kWh environ à 70 % de décharge. **Le « Ferry-boat » peut donc assurer le service quotidien**, même sans soleil, dans les conditions de l’étude.

L’éco-conduite économise 101 Wh par traversée, soit près de 30 % de la consommation initiale. Le solaire réduit encore la décharge et évite environ 181 kg équivalent CO₂ par an sur la production d’électricité du réseau. Le bruit et les rejets locaux diminuent. **La recharge nocturne à quai reste indispensable**, car la production solaire ne couvre pas la dépense journalière.

## I.3 — Vérifier la manœuvrabilité du « Ferry-boat »

### Q23

#### Solution

**I.3.1 — Transmission d’orientation.** Une **courroie crantée** relie la poulie motrice du moteur d’orientation (8) à la poulie réceptrice (9), solidaire du mât rotatif (4). L’engrènement des dents transmet la rotation sans glissement (DT2).

### Q24

#### Solution

**I.3.2 — Manœuvres, DR1.** Les orientations du DT2 correspondent aux cinq configurations suivantes.

| Manœuvre | $\beta_1$ | $\beta_2$ |
|---|---:|---:|
| Ligne droite, voyage aller | $0^\circ$ | $0^\circ$ |
| **Ligne droite, voyage retour** | $180^\circ$ | $180^\circ$ |
| **Rotation axiale sur place** | $-90^\circ$ | $+90^\circ$ |
| **Compensation de la dérive due au vent ou au courant** | $+20^\circ$ | $+20^\circ$ |
| **Trajectoire courbe** | $-45^\circ$ | $+45^\circ$ |

Deux poussées transversales opposées de même intensité créent un couple. À 45°, une composante longitudinale s’ajoute à cet effet de rotation. Les deux orientations identiques à 20° permettent de contrer la dérive.

### Q25

#### Solution

**I.3.3 — Diagramme d’états, DR3.** Les deux cases vides sont les états d’attente après la rotation des pods lorsqu’une manette du poste choisi est hors du neutre.

| Case du DR3 | Actions à inscrire |
|---|---|
| Branche de la station A | **Clignotement lent du voyant « Commande active » A. Moteurs de propulsion à l’arrêt.** |
| Branche de la station B | **Clignotement lent du voyant « Commande active » B. Moteurs de propulsion à l’arrêt.** |

Chaque boucle revient au test du neutre. Une fois les manettes revenues au neutre, le voyant du poste choisi devient fixe, les moteurs restent arrêtés et la commande est disponible. Il faut ensuite agir sur une manette pour démarrer.

### Q26

#### Solution

**I.3.4 — Sécurité de fonctionnement.** Les quatre manettes doivent être au neutre avant et pendant le retournement. Un flash signale une manette engagée avant la demande. Pendant les 180° de rotation, les quatre manettes sont désactivées, le voyant choisi clignote rapidement et le voyant opposé s’éteint. Après rotation, le clignotement lent signale l’attente du neutre. **Un seul poste prend la commande, sans remise en marche intempestive de la propulsion.**

## Partie II — Accès à bord d’une personne en fauteuil roulant

### Q27

#### Solution

**II.1 — Liaisons avec le quai.** Le DT11 fait apparaître deux mobilités.

| Ensemble | Liaison | Fonction |
|---|---|---|
| Ponton flottant et quai | **Glissière verticale** | Guider la montée et la descente du ponton avec le niveau de la mer. |
| Passerelle inclinable et quai | **Pivot d’axe horizontal transversal** | Permettre à la passerelle de s’incliner pour suivre le ponton. |

### Q28

#### Solution

**II.2 — Pente admissible.** L’extrait réglementaire de la page 8 prescrit une pente **inférieure à 5 %**. La tolérance jusqu’à 12 % sur 0,50 m au maximum ne s’applique pas aux 3 m de la rampe.

### Q29

#### Solution

**II.3 — Angle limite.** La pente en fraction est le rapport du dénivelé à la distance horizontale, soit la tangente de l’angle.

$$\alpha_{\mathrm{lim}}=\arctan\left(\frac{5}{100}\right)$$

$$\boxed{\alpha_{\mathrm{lim}}\simeq2{,}86^\circ}$$

### Q30

#### Solution

**II.4 — Inclinaison à mer basse.** La passerelle est horizontale pour une distance quai-mer de 616 mm (DT11). Le ponton s’abaisse donc de la différence des deux hauteurs.

$$\Delta h=h-h_{\mathrm{moy}}$$

$$\Delta h=(716-616)\ \mathrm{mm}$$

$$\Delta h=100\ \mathrm{mm}$$

Avec la cote horizontale $L$ de 3 m portée sur le DT11, on obtient

$$\tan\alpha=\frac{\Delta h}{L}$$

$$\alpha=\arctan\left(\frac{100}{3\,000}\right)$$

$$\boxed{\alpha\simeq1{,}91^\circ}$$

La pente correspondante est d’environ **3,33 %**.

### Q31

#### Solution

**II.5 — Flèche de la passerelle.** La charge répartie vaut $p=7\,000\ \mathrm{N/m}$. Avec l’axe vertical orienté vers le haut, la flèche au milieu de la portée s’écrit

$$y_C=-\frac{5p\ell^4}{384 E I_{Gz}}$$

$$y_C=-\frac{5\times7\,000\times3^4}{384\times210\times10^9\times863\times10^{-8}}\ \mathrm{m}$$

$$\boxed{y_C\simeq-4{,}07\ \mathrm{mm}}$$

Le signe négatif indique une déformation vers le bas.

### Q32

#### Solution

**II.6 — Synthèse.** À mer basse, l’inclinaison de **1,91°** reste inférieure à la limite de **2,86°**. La pente de 3,33 % reste aussi sous le seuil de 4 % qui déclenche l’exigence de paliers de repos. Sous la charge indiquée, la flèche de **4,07 mm** en valeur absolue reste inférieure aux **10 mm** admis. **La passerelle permet l’accès en fauteuil roulant au regard des deux critères étudiés.**

## Bilan

Le « Ferry-boat » repart sans demi-tour et peut effectuer les **216 traversées** d’une journée d’été avec ses batteries chargées. En juillet, l’éco-conduite et le solaire ramènent le prélèvement journalier sur le stock à environ **33,3 kWh**. La prise de quai complète la recharge. À mer basse, la pente et la déformation de la passerelle restent dans les limites fixées.
