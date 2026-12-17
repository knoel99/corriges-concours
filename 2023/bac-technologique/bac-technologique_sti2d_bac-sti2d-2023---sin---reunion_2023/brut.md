# Bac technologique STI2D — Bac STI2D 2023 - SIN - Réunion 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74d3e69286058d88986e2b0b74ff8d79c62d7bfe#diff-c62d0dd900a516137d9e706477e215f122755b29b6ad41d7c04881c8fa9fadb7) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Ingénierie, innovation et développement durable » du baccalauréat STI2D, enseignement spécifique Systèmes d'information et numérique (SIN), session 2023, sujet de La Réunion (23-2D2IDSINLR1). Durée 4 h, calculatrice autorisée, 32 pages. Les deux parties sont indépendantes et se rédigent sur des copies séparées.

- **Partie commune (12 points, 2 h 30 indicatives) : le Trambus du Pays Basque**, bus à haut niveau de service 100 % électrique rechargé à chaque terminus par « biberonnage ». Six parties : pertinence sociétale (Q1.1 à Q1.4), écologique (Q2.1 à Q2.5) et économique (Q3.1 à Q3.3), bilan énergétique d'un véhicule et nécessité du biberonnage (Q4.1 à Q4.8), stabilité de la borne de recharge (Q5.1 à Q5.4), synthèse (Q6.1).
- **Partie spécifique SIN (8 points, 1 h 30) : l'ie_tram**, surveillance des trois blocs de batteries. Chaîne d'information et précision du capteur intelligent IBS (QA.1 à QA.3), transmission par bus LIN et décodage d'une trame (QB.1 à QB.6), algorithme de gestion du biberonnage (QC.1 à QC.3).

Les documents réponses (DR1 à DR3, DRS1 à DRS3) sont complétés ici en texte, en tableaux ou en blocs de code. Les valeurs tirées des graphiques et des schémas ont été lues sur le PDF du sujet.

## Partie 1 — Le Trambus est-il pertinent d'un point de vue sociétal ?

### Q1.1

#### Solution

**Arguments montrant l'urgence d'augmenter l'offre de transport en commun (DT1) :**

- si rien n'est fait, le territoire de l'agglomération bayonnaise comptera **30 % de voitures en plus dans 10 ans** ;
- cette hausse conduira inéluctablement, d'ici quelques années, à l'**engorgement des voies de circulation** automobile ;
- la voiture est le mode de déplacement quasi unique (logique du « tout voiture »), source de congestion urbaine, de bruit, de pollution et d'embouteillages ;
- la saison touristique aggrave la situation : la population passe de 160 000 personnes hors saison à 365 274 début août, et 81 % des touristes arrivent en voiture.

**Enjeux du programme Trambus :**

- maintenir la **qualité de vie**, atout du territoire, en luttant contre les nuisances de la voiture (bruit, pollution, embouteillages) ;
- proposer une **solution de déplacement alternative et fiable**, même aux heures de pointe et en pleine saison estivale ;
- offrir une solution de déplacement **à budget maîtrisé** et favoriser la **complémentarité des modes alternatifs** (bus, vélo, marche à pied) ;
- plus largement, favoriser le **report modal** de la voiture vers les transports collectifs et instaurer une autre culture du déplacement.

### Q1.2

#### Solution

D'après l'histogramme du DT1, l'agglomération compte 365 274 personnes entre le 1er et le 15 août et 160 000 hors saison.

$$\Delta N = N_{\text{août}} - N_{\text{hors saison}}$$

$$\Delta N = 365\,274 - 160\,000$$

$$\boxed{\Delta N = 205\,274\ \text{personnes}}$$

La population augmente de 128 % : elle fait plus que doubler pendant la première quinzaine d'août.

Le mode de transport privilégié par les touristes pour venir sur l'agglomération est **la voiture, avec 81 %** des arrivées, loin devant le train (8 %).

### Q1.3

#### Solution

**Implantation proposée sur le DR1 :** au **sud-ouest** de l'agglomération, à l'entrée côté Bidart et Biarritz (secteur de la gare de Biarritz), sur l'axe littoral qui arrive de Saint-Jean-de-Luz et de l'Espagne, au contact d'une ligne de transport en commun en site propre.

**Justification à l'aide du DT1 :** les trois parcs relais existants, entourés sur le DR1, sont placés aux entrées de l'agglomération, sur les principaux flux de véhicules entrants. Ils captent les voitures avant les zones congestionnées et proposent la fin du trajet en transport en commun.

| Parc relais existant | Trafic de l'axe desservi (DT1 2/2) |
|---|---|
| Au nord, à Tarnos | axe des Landes par Tarnos et Ondres, environ 15 000 véhicules par jour |
| Au nord-est, à Navarre | axe de Saint-Martin-de-Seignanx, environ 15 000 véhicules par jour |
| Au sud, entre Bassussarry et Villefranque | axe d'Ustaritz, environ 15 000 véhicules par jour |

Les flèches du DT1 sont à double sens, sans détail par sens de circulation. L'axe du sud-ouest (Saint-Jean-de-Luz, côte basque) est le plus fréquenté, avec **environ 30 000 véhicules par jour**. Le quatrième parc relais permettrait d'y capter les automobilistes à l'entrée de l'agglomération.

### Q1.4

#### Solution

Le Trambus offre une alternative fiable à la voiture face à la saturation annoncée (30 % de voitures en plus en 10 ans) et au doublement estival de la population. Les parcs relais placés sur les grands flux entrants permettent aux automobilistes de laisser leur véhicule aux portes de l'agglomération. En réduisant le bruit, la pollution et les embouteillages, le projet préserve la qualité de vie des habitants. **Le Trambus est donc pertinent d'un point de vue sociétal.**

## Partie 2 — Le Trambus en agglomération est-il pertinent d'un point de vue écologique ?

### Q2.1

#### Solution

$$d = 200 \times 365 \times 12$$

$$\boxed{d = 876\,000\ \text{km}}$$

### Q2.2

#### Solution

Sur le graphique du DT2, un bus diesel (VTH Diesel) émet **1 544 gCO₂e/km** sur sa durée de vie.

$$m_{\text{diesel}} = 1\,544 \times 876\,000$$

$$m_{\text{diesel}} = 1\,352\,544\,000\ \text{g}$$

$$\boxed{m_{\text{diesel}} \approx 1\,352{,}5\ \text{t}}$$

### Q2.3

#### Solution

Sur le graphique du DT2, un bus électrique à batteries (VEB) émet **244 gCO₂e/km**.

$$m_{\text{VEB}} = 244 \times 876\,000$$

$$m_{\text{VEB}} = 213\,744\,000\ \text{g}$$

$$\boxed{m_{\text{VEB}} \approx 213{,}7\ \text{t}}$$

### Q2.4

#### Solution

$$\Delta m = m_{\text{diesel}} - m_{\text{VEB}}$$

$$\Delta m = 1\,352{,}5 - 213{,}7$$

$$\boxed{\Delta m \approx 1\,139\ \text{t}}$$

Rapporté aux émissions du bus diesel :

$$\frac{\Delta m}{m_{\text{diesel}}} = \frac{1\,544 - 244}{1\,544}$$

$$\frac{\Delta m}{m_{\text{diesel}}} \approx 84\ \%$$

Sur son cycle de vie, un bus VEB évite environ **1 139 t de CO₂e**, soit 84 % des émissions d'un bus diesel.

### Q2.5

#### Solution

**Avantages du bus électrique VEB (DT2) :**

- la plus faible empreinte carbone des six solutions comparées sur la durée de vie : 244 gCO₂e/km, soit 6,3 fois moins que le diesel (1 544), et moins que le bioGNC (360) ou que l'hydrogène (438 en France, 274 avec 100 % d'énergies renouvelables) ;
- aucune émission directe de CO₂ à l'échappement en phase de roulage. Les 244 gCO₂e/km proviennent des autres étapes du cycle de vie, comme la fabrication du véhicule et de ses batteries ou la production de l'électricité ;
- un véhicule silencieux, confortable et économique ;
- un coût pour la collectivité plus avantageux que celui du diesel dès que l'on compte les coûts sanitaires des pollutions atmosphérique et sonore et l'impact sur le climat.

**Conclusion :** avec 84 % d'émissions de CO₂e en moins sur le cycle de vie, une motorisation plus silencieuse et aucun gaz d'échappement en ville, le choix du Trambus électrique est **pertinent d'un point de vue écologique**. Pour les huit véhicules de la ligne T2, l'économie dépasse 9 000 t de CO₂e sur 12 ans.

## Partie 3 — Le Trambus est-il la meilleure solution d'un point de vue économique ?

### Q3.1

#### Solution

$$N_{\text{jour}} = \frac{8\,000\,000}{365}$$

$$\boxed{N_{\text{jour}} \approx 21\,900\ \text{voyageurs par jour}}$$

Sur le DR2, cette valeur se reporte sur l'axe horizontal « Voyageurs / jour », entre les graduations 18 000 et 36 000, à environ 22 % de l'intervalle à partir de 18 000 (les graduations sont espacées d'environ 18 000 voyageurs).

### Q3.2

#### Solution

On trace la verticale d'abscisse 21 900 jusqu'aux deux courbes, puis on lit les ordonnées sur l'axe « € / voyageur ».

| Mode de transport | Coût d'un voyageur pour l'agglomération |
|---|---|
| Tramway | ≈ 3,45 € |
| Trambus | ≈ 2,95 € |

Lecture graphique à 0,05 € près. Aux points voisins, le tramway coûte environ 3,7 € à 18 000 voyageurs par jour et 2,5 € à 36 000 ; le Trambus environ 3,15 € et 2,2 €.

### Q3.3

#### Solution

Pour 21 900 voyageurs par jour, le Trambus coûte environ 0,5 € de moins par voyageur que le tramway, soit environ 15 % de moins. Sur une année :

$$\Delta C \approx 0{,}5 \times 8\,000\,000$$

$$\Delta C \approx 4\ \text{millions d'euros par an}$$

La courbe du Trambus reste sous celle du tramway quelle que soit la fréquentation, et l'écart est le plus grand aux faibles fréquentations, ce qui est le cas de l'agglomération. **Le Trambus est la solution la plus économique** et répond à l'enjeu d'un budget maîtrisé.

## Partie 4 — Les apports d'énergie électrique sont-ils suffisants pour les trajets aller-retour quotidiens ?

### Q4.1

#### Solution

On compte les départs du vendredi depuis un seul terminus (DT4). La fréquence est la même dans les deux sens. À chaque aller correspond donc un retour depuis l'autre terminus.

| Tranche horaire | Durée | Fréquence | Nombre de départs |
|---|---|---|---|
| 6 h à 7 h | 60 min | toutes les 20 min | 60 / 20 = 3 |
| 7 h à 19 h | 720 min | toutes les 15 min | 720 / 15 = 48 |
| 19 h à 0 h | 300 min | toutes les 30 min | 300 / 30 = 10 |

$$N_{AR} = 3 + 48 + 10$$

$$\boxed{N_{AR} = 61}$$

L'ensemble des véhicules effectue bien **une soixantaine de trajets aller-retour** le vendredi.

### Q4.2

#### Solution

$$n = \frac{61}{8}$$

$$n \approx 7{,}6$$

Pour dimensionner un véhicule, on arrondit à l'entier supérieur et on retient **8 trajets aller-retour**. Un aller-retour mesure 2 × 13,3 km.

$$D = 8 \times 2 \times 13{,}3$$

$$\boxed{D = 212{,}8\ \text{km}}$$

### Q4.3

#### Solution

Dans les conditions climatiques les plus sévères (température supérieure à 35 °C et pleine charge), le DT5 donne 3,7 kWh/km.

$$E = 200 \times 3{,}7$$

$$\boxed{E = 740\ \text{kWh}}$$

### Q4.4

#### Solution

$$N_{\text{bat}} = \frac{740}{50}$$

$$N_{\text{bat}} = 14{,}8$$

Le nombre de batteries s'arrondit à l'entier supérieur : **il faudrait 15 batteries** de 50 kWh.

### Q4.5

#### Solution

Sur le DT6, la zone 5 réservée aux batteries de traction mesure environ trois largeurs de batterie dans le sens de la longueur du véhicule, et sa profondeur correspond à la longueur d'une batterie. Les batteries n'étant pas superposables, on peut en placer **au maximum 3**, côte à côte.

$$E_{\max} = 3 \times 50$$

$$E_{\max} = 150\ \text{kWh}$$

150 kWh est très inférieur aux 740 kWh nécessaires : embarquer toute l'énergie de la journée (15 batteries) est **irréalisable**. Avec 150 kWh, l'autonomie en conditions sévères vaut :

$$d_{\max} = \frac{150}{3{,}7}$$

$$d_{\max} \approx 40\ \text{km}$$

soit environ 3 trajets de 13,3 km (1,5 aller-retour) pour 8 allers-retours à assurer. **Le biberonnage est indispensable** : les batteries doivent être rechargées au cours de la journée, à chaque terminus.

### Q4.6

#### Solution

$$E_{\text{bib}} = P \times \Delta t$$

$$E_{\text{bib}} = 500 \times \frac{5}{60}$$

$$E_{\text{bib}} = \frac{125}{3}\ \text{kWh}$$

$$\boxed{E_{\text{bib}} \approx 41{,}7\ \text{kWh}}$$

Un trajet consomme 47 kWh : la recharge au terminus ne compense qu'environ 89 % de la consommation d'un trajet.

$$\Delta E = 47 - \frac{125}{3}$$

$$\Delta E \approx 5{,}3\ \text{kWh}$$

Chaque trajet suivi d'un biberonnage fait baisser l'énergie stockée d'environ 5,3 kWh.

### Q4.7

#### Solution

Huit allers-retours représentent 16 trajets d'un terminus à l'autre, chacun suivi d'une recharge de 5 min au terminus d'arrivée.

$$E_{\text{fin}} = E_0 - 16 \times 47 + 16 \times \frac{125}{3}$$

$$E_{\text{fin}} = 150 - 752 + \frac{2\,000}{3}$$

$$\boxed{E_{\text{fin}} \approx 64{,}7\ \text{kWh}}$$

Il reste environ 65 kWh, soit 43 % de l'énergie stockée en début de journée. Chaque recharge est entièrement absorbée : après le premier trajet, l'énergie remonte à 144,7 kWh, sous la capacité de 150 kWh. Le niveau le plus bas est atteint à l'arrivée du dernier trajet, juste avant la dernière recharge : 150 − 752 + 15 × (125/3) = 23 kWh, toujours positif. Si l'on ne compte pas de recharge après le dernier trajet (retour au dépôt), il reste 23 kWh en fin de journée, ce qui ne change pas la conclusion.

### Q4.8

#### Solution

Avec les **47 kWh par trajet** fixés par l'énoncé, l'énergie stockée reste positive pendant toute la journée. **Les véhicules peuvent assurer leurs huit allers-retours quotidiens grâce au biberonnage.** Une seule recharge manquée avant le dernier trajet ferait toutefois perdre 41,7 kWh, plus que les 23 kWh de marge à la dernière arrivée. La surveillance des recharges est donc nécessaire.

Cette conclusion dépend de la consommation retenue. Au taux maximal du DT5, les 212,8 km non arrondis demanderaient 212,8 × 3,7 = 787,36 kWh. Seules 15 recharges sont utilisables avant la dernière arrivée, soit 150 + 15 × (125/3) = 775 kWh disponibles en comptant la charge initiale. Il manquerait alors 12,36 kWh.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

### Q5.1

#### Solution

À l'échelle 1/20 du DR3, le centre de gravité G (1 830 ; 2 090) se trouve à 1 830 / 20 = 91,5 mm à droite de O et à 2 090 / 20 = 104,5 mm au-dessus de l'axe x, soit à 33,5 mm à gauche de la verticale passant par A, à mi-hauteur du mât courbé. Seul le point **G1** occupe cette position : G2 est trop à gauche et trop haut, sous la tête de la borne, et G3 est presque au niveau du sol. **Le centre de gravité de la borne est G1.**

### Q5.2

#### Solution

$$P = (m_{\text{enveloppe}} + m_{\text{internes}}) \times g$$

$$P = (144 + 120) \times 9{,}81$$

$$\boxed{P \approx 2\,590\ \text{N}}$$

Représentation sur le DR3 : vecteur **appliqué en G1, vertical, orienté vers le bas**, de longueur

$$\ell = \frac{2\,590}{500}$$

$$\ell \approx 5{,}2\ \text{cm}$$

### Q5.3

#### Solution

$$d = x_A - x_G$$

$$d = 2\,500 - 1\,830$$

$$\boxed{d = 670\ \text{mm}}$$

Sur le DR3, à l'échelle 1/20, la cote mesure 670 / 20 = 33,5 mm. Elle se trace horizontalement entre la verticale passant par G1 et la verticale passant par A (trait interrompu « projection du point de fixation »).

### Q5.4

#### Solution

Le poids ne passe pas par le pied A de la borne : il crée en A un moment qui tend à la faire basculer.

$$M_A = P \times d$$

$$M_A = 2\,590 \times 0{,}670$$

$$M_A \approx 1\,735\ \text{N}\cdot\text{m}$$

Pour l'équilibre, l'action du sol sur la borne en A doit comporter une force verticale de 2 590 N dirigée vers le haut **et** un moment de 1 735 N·m de sens opposé à celui du poids. Seule une **liaison encastrement** (liaison complète, qui supprime tout mouvement) transmet à la fois des forces et des moments dans toutes les directions : la borne doit être encastrée dans le sol, par exemple par une platine boulonnée sur des tiges d'ancrage scellées dans un massif en béton. Un simple appui ou une articulation laisserait la borne basculer. **Le design de la borne ne suffit donc pas à sa stabilité : il faut l'encastrer.**

## Partie 6 — Le Trambus s'inscrit-il dans une démarche de développement durable ?

### Q6.1

#### Solution

**Bien-fondé du bus électrique : les trois piliers du développement durable sont satisfaits.**

- **Pilier social (sociétal)** : alternative fiable à la voiture face à la saturation annoncée et au doublement estival de la population, parcs relais aux entrées de l'agglomération, meilleure qualité de vie (partie 1).
- **Pilier environnemental** : environ 1 139 t de CO₂e évitées par bus sur 12 ans (84 % de moins qu'un diesel), aucune émission de CO₂ à l'échappement et moins de bruit de motorisation (partie 2).
- **Pilier économique** : coût par voyageur inférieur d'environ 0,5 € à celui du tramway, soit environ 4 millions d'euros par an (partie 3).

**Plus-value du biberonnage :**

- le biberonnage divise par cinq le nombre de batteries à embarquer. Les 3 batteries du toit (150 kWh) suffisent avec les recharges de la Q4.7. Sans recharge en ligne, il faudrait 15 batteries de 50 kWh, soit 750 kWh de capacité pour les 740 kWh nécessaires en Q4.3.
- réduire le nombre de batteries allège le véhicule et limite les besoins en matières premières. Cela peut aussi réduire la consommation, le coût d'achat des batteries et leur empreinte carbone de fabrication.
- la recharge de 5 min s'effectue pendant l'arrêt prévu au terminus : le véhicule reste en service toute la journée sans retour au dépôt ;
- le réseau informatique du Trambus (DT7) relie l'ordinateur de bord, la badgeuse et l'afficheur au poste de supervision par un modem Wi-Fi et des antennes relais. Cette liaison permet de transmettre régulièrement l'état des batteries au poste de supervision. En cas de recharge manquée, celui-ci peut prévenir le conducteur et organiser une intervention.

**Le Trambus électrique à biberonnage s'inscrit donc pleinement dans une démarche de développement durable.**

## Partie A (SIN) — Comment détecter une défaillance des batteries ?

### QA.1

#### Solution

**Fonctions (DRS1) :**

| Bloc du capteur IBS | Fonction |
|---|---|
| Résistance shunt (mesure de courant) | Acquérir |
| Pont diviseur de tension (mesure de la tension) | Acquérir |
| Capteur de température | Acquérir |
| Convertisseur analogique/numérique | Adapter |
| Contrôleur | Traiter |
| Émetteur/récepteur LIN | Communiquer |

**Nature de l'information (parties grisées du DRS1) :**

| Emplacement | Nature |
|---|---|
| Grandeurs mesurées en entrée (courant, tension, température de la batterie) | Analogique |
| Signaux entre les capteurs et le convertisseur | Analogique |
| Données entre le convertisseur et le contrôleur | Numérique |
| Données entre le contrôleur et l'émetteur/récepteur LIN | Numérique |
| Trame sur le bus LIN | Numérique |

### QA.2

#### Solution

Le DTS1 donne $R_{\text{shunt}} = 12\ \text{m}\Omega$.

$$U_{I\max} = R_{\text{shunt}} \times I_{\max}$$

$$U_{I\max} = 12 \times 10^{-3} \times 400$$

$$\boxed{U_{I\max} = 4{,}8\ \text{V}}$$

La tension maximale de 4,8 V reste inférieure à 5 V : la plage du convertisseur **n'est pas utilisée dans toute son amplitude**, mais à 96 % (0,2 V restent inutilisés). Le choix est judicieux : la plage est presque entièrement exploitée, sans risque de saturation à 400 A.

### QA.3

#### Solution

Quantum en tension d'un convertisseur 12 bits de plage 0 à 5 V :

$$q_U = \frac{5}{2^{12}}$$

$$q_U = \frac{5}{4\,096}$$

$$\boxed{q_U \approx 1{,}22\ \text{mV}}$$

Quantum en courant, par la relation du shunt :

$$q_I = \frac{q_U}{R_{\text{shunt}}}$$

$$q_I \approx \frac{1{,}22 \times 10^{-3}}{12 \times 10^{-3}}\ \text{A}$$

$$\boxed{q_I \approx 102\ \text{mA}}$$

Le pas de mesure de 102 mA est inférieur aux 500 mA exigés. **La résolution est suffisante dans le modèle du sujet.** Le quantum seul ne permet pas d'évaluer la précision globale du capteur.

## Partie B (SIN) — Comment communiquer les informations à l'ordinateur de bord ?

### QB.1

#### Solution

| Champ | Composition (DTS2) | Nombre de bits |
|---|---|---|
| Break | 13 bits à 0 et 1 bit à 1 | 14 |
| Sync | start, 1 octet, stop | 10 |
| Id | start, 6 bits d'identifiant, 2 bits de parité, stop | 10 |
| Data | 2 octets (SoH puis SoC), chacun avec start et stop | 20 |
| Checksum | start, 1 octet, stop | 10 |

$$N = 14 + 10 + 10 + 2 \times 10 + 10$$

$$\boxed{N = 64\ \text{bits}}$$

### QB.2

#### Solution

$$t_{\text{trame}} = \frac{N}{D}$$

$$t_{\text{trame}} = \frac{64}{1\,000}$$

$$\boxed{t_{\text{trame}} = 64\ \text{ms}}$$

L'ordinateur de bord interroge séparément les trois blocs, soit trois trames :

$$t_3 = 3 \times 64$$

$$t_3 = 192\ \text{ms}$$

Comme 192 ms < 500 ms, **l'état des trois blocs est obtenu dans le temps imposé : le cahier des charges est respecté**, avec une marge d'environ 300 ms pour les temps morts entre les trames.

### QB.3

#### Solution

Découpage de la trame du DRS2, bits lus de gauche à droite dans l'ordre d'émission :

```text
Ligne au repos : 11
Break          : 0000000000000 1   (13 bits à 0, puis le délimiteur à 1)
Sync           : 0 10101010 1      (start, octet 55 hexa émis poids faible en tête, stop)
Id             : 0 110101 ?? 1     (start, Id0 à Id5, P0 et P1, stop)
Data 1 (SoH)   : 0 11010010 1      (start, b0 à b7, stop)
Data 2 (SoC)   : 0 01001100 1      (start, b0 à b7, stop)
Checksum       : 0 10111110 1      (start, b0 à b7, stop)
Ligne au repos : 11
```

Les cinq cases grisées du DRS2 reçoivent, de gauche à droite : **Sync**, **Identifiant (Id)**, **Data 1 = SoH**, **Data 2 = SoC**, **Checksum**. Break, Sync et Id forment l'en-tête émis par le maître (l'ordinateur de bord) ; Data et Checksum forment la réponse émise par l'esclave (le capteur IBS).

### QB.4

#### Solution

Après retrait des bits de start et de stop, on conserve les six bits de l'identifiant sans les deux bits de parité, et les huit bits de chaque donnée. Ils sont émis poids faible en tête. On les réécrit donc du poids fort au poids faible.

| Champ | Bits reçus après le start | Valeur binaire | Valeur décimale |
|---|---|---|---|
| Identifiant (Id0 à Id5) | 1 1 0 1 0 1 | (101011)₂ | 43 |
| SoH (b0 à b7) | 1 1 0 1 0 0 1 0 | (01001011)₂ | 75 |
| SoC (b0 à b7) | 0 1 0 0 1 1 0 0 | (00110010)₂ | 50 |

$$\text{SoH} = 2^6 + 2^3 + 2^1 + 2^0$$

$$\boxed{\text{SoH} = 75}$$

$$\text{SoC} = 2^5 + 2^4 + 2^1$$

$$\boxed{\text{SoC} = 50}$$

À compléter sur le DRS2 : identifiant (101011)₂ ; SoH (01001011)₂, soit 75 ; SoC (00110010)₂, soit 50. L'octet de contrôle se lit (01111101)₂, soit 125. Le DTS2 ne donne pas sa règle de calcul. L'égalité 125 = 75 + 50 ne suffit donc pas à valider les données.

### QB.5

#### Solution

- **SoH = 75 %** : le bloc a perdu un quart de sa capacité nominale.
- **SoC = 50 %** : le bloc est chargé à la moitié de sa capacité actuelle, soit 0,75 × 0,50 = 37,5 % de sa capacité nominale.

**Le bloc a vieilli et il est à mi-charge.** Le DTS1 ne fixe aucun seuil de remplacement. La décision de recharger le véhicule dépend aussi de l'état des deux autres blocs et du retard éventuel du Trambus.

### QB.6

#### Solution

L'identifiant (101011)₂ s'écrit id5 id4 id3 id2 id1 id0 :

| id5 | id4 | id3 | id2 | id1 | id0 |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 1 | 1 |

$$P_0 = \mathrm{id}_0 \oplus \mathrm{id}_1 \oplus \mathrm{id}_2 \oplus \mathrm{id}_4$$

$$P_0 = 1 \oplus 1 \oplus 0 \oplus 0$$

$$\boxed{P_0 = 0}$$

$$P_1 = \overline{\mathrm{id}_1 \oplus \mathrm{id}_3 \oplus \mathrm{id}_4 \oplus \mathrm{id}_5}$$

$$P_1 = \overline{1 \oplus 1 \oplus 0 \oplus 1}$$

$$P_1 = \overline{1}$$

$$\boxed{P_1 = 0}$$

Les deux bits « ?? » du champ Id sur le DRS2 valent donc 0 et 0.

Les valeurs recalculées à la réception (P0 = 0 et P1 = 0) concordent avec les valeurs attendues. **Le contrôle de parité ne détecte aucune erreur sur l'identifiant.** Il ne garantit pas que l'identifiant est exact. Par exemple, si id0 et id2 s'inversent ensemble, P0 reste inchangé et ces bits n'interviennent pas dans P1. La parité de l'identifiant ne contrôle pas les octets SoH et SoC.

## Partie C (SIN) — Comment gérer le biberonnage ?

### QC.1

#### Solution

La charge est validée si le véhicule n'est pas en retard **et** si la charge moyenne des trois blocs ne dépasse pas 90 %, **ou** si l'énergie stockée est inférieure à l'énergie minimale nécessaire pour un trajet :

$$\overline{\mathrm{Retard}}\ \&\ \left(\frac{\mathrm{SOC1} + \mathrm{SOC2} + \mathrm{SOC3}}{3} \le 90\right) + \left(\mathrm{EBatt} < \mathrm{Emin}\right)$$

Le premier blanc reçoit (SOC1 + SOC2 + SOC3) / 3 ≤ 90 et le second EBatt. « & » désigne le ET logique, « + » le OU logique et la barre le NON. La condition sur la moyenne peut aussi s'écrire SOC1 + SOC2 + SOC3 ≤ 270 ; l'inégalité stricte (< 90) ne diffère que pour une moyenne exactement égale à 90 %.

### QC.2

#### Solution

Les fonctions du DTS5 non encore utilisées sont donnerEtatTram, estimerEnergie, stopperCharge et stopperTram.

```text
1  Fonction gererBiberonnage( idTram ) :
2      SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 = LectureDonnees( idTram )
3      tramFonctionnel = donnerEtatTram(SOH1, SOH2, SOH3)
4      Si tramFonctionnel alors :
5          Retard = horaireDepasse(idTram)
6          EBatt = estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
7          Tant que : (NON Retard ET (SOC1 + SOC2 + SOC3) / 3 <= 90) OU (EBatt < Emin) Faire :
8              demanderCharge(idTram)
9              Retard = horaireDepasse(idTram)
10             SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 = LectureDonnees( idTram )
11             EBatt = estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
12         Fin Tant que
13         stopperCharge(idTram)
14     Sinon :
15         stopperTram(idTram)
16     Fin Si
```

Correspondance avec le DTS4 : la ligne 3 réalise « Lecture état Trambus », les lignes 6 et 11 « Estimation énergie batteries », la ligne 13 « Transmission ordre de stopper la charge » (sortie non du test « Activer la charge ? ») et la ligne 15 « Transmission ordre de stopper le Trambus » (sortie non du test « Trambus fonctionnel ? »).

### QC.3

#### Solution

Avec Retard = vrai, EBatt > Emin et une charge moyenne de 50 % :

- $\overline{\mathrm{Retard}} = 0$ : le premier terme est faux, bien que la charge moyenne soit inférieure à 90 % ;
- la comparaison EBatt < Emin est fausse : le second terme est faux ;
- la condition du « Tant que » vaut 0 + 0 = 0 : la boucle s'arrête au test suivant.

Le programme exécute alors la ligne 13, stopperCharge(idTram) : **le chauffeur reçoit l'ordre de stopper la charge** et de reprendre la route. C'est le cas 2 du DTS5 : en retard, le véhicule n'est rechargé que jusqu'à disposer de l'énergie suffisante pour atteindre le prochain terminus.

## Bilan

- **Sociétal** : 30 % de voitures en plus prévues en 10 ans, population portée de 160 000 à 365 274 personnes début août (205 274 de plus), 81 % des touristes en voiture. Quatrième parc relais au sud-ouest, sur l'axe de Saint-Jean-de-Luz (30 000 véhicules par jour).
- **Écologique** : 876 000 km en 12 ans ; 1 352,5 t de CO₂e pour un bus diesel, 213,7 t pour un bus VEB, soit 1 139 t évitées (84 %).
- **Économique** : environ 21 900 voyageurs par jour ; environ 3,45 € par voyageur en tramway et 2,95 € en Trambus, soit près de 4 millions d'euros économisés par an.
- **Énergie** : 61 allers-retours le vendredi, 8 retenus par véhicule pour le dimensionnement (212,8 km, arrondis à 200 km) ; 740 kWh nécessaires, soit 15 batteries, mais 3 seulement sur le toit (150 kWh) ; biberonnage de 41,7 kWh pour 47 kWh consommés par trajet ; 64,7 kWh restants après 8 allers-retours.
- **Borne** : G = G1, poids de 2 590 N (5,2 cm), cote de 670 mm (33,5 mm sur le DR3), moment de 1 735 N·m en A, liaison encastrement.
- **SIN** : fonctions acquérir, adapter, traiter et communiquer ; shunt à 4,8 V sous 400 A ; quantum de 1,22 mV, soit 102 mA, sous les 500 mA exigés ; trame LIN de 64 bits, 64 ms par trame et 192 ms pour trois blocs ; identifiant (101011)₂, SoH = 75 %, SoC = 50 %, P0 = P1 = 0 ; boucle de charge tant que la condition de QC.1 est vraie, arrêt de la charge en cas de retard dès que l'énergie suffit.
