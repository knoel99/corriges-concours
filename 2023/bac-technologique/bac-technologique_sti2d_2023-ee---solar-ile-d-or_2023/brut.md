# Bac technologique STI2D — 2023-EE - Solar île d'Or 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3627a23d15541a39cf14a65a2e6b1ae717b15d8a#diff-dd5366ae52ef19e0b66f14b009fa837977587759c5ee869eead5b22401ade3b3) |

## Présentation du sujet

Cet oral de contrôle d'ingénierie, innovation et développement durable (2023-20-EE) étudie l'équipement solaire d'une tour de l'île d'Or, à Saint-Raphaël. L'habitation est isolée du réseau électrique et occupée de juin à août. L'installation doit fournir de l'électricité et de l'eau chaude sanitaire.

Les cinq premières questions portent sur les exigences du système, la mesure de la tension des batteries, sa transmission et le choix du bois. La partie Énergies et environnement compare deux sites et vérifie le dimensionnement photovoltaïque du préau.

## Partie relative aux enseignements communs

### Q1

#### Solution

Le DTR1 impose au préau d'**utiliser des matériaux écologiques** (3.1), de **s'intégrer dans le paysage** (3.2) et d'**être invisible depuis la mer** (3.2.1).

L'habitation doit mettre à disposition de l'énergie verte (1), maîtriser sa consommation énergétique (1.1) et produire de l'eau chaude sanitaire solaire sans consommation d'électricité pour cette production (1.1.1.1.1). Elle doit aussi limiter sa consommation d'eau (2.1) et stocker l'eau de pluie (2.2).

### Q2

#### Solution

D'après l'exigence 3.4 du DTR1, **le préau est orienté au sud et incliné de 20° par rapport à l'horizontale**. L'exigence 3.3 donne une longueur $L$ de 6 m et une largeur $\ell$ de 5 m. La surface disponible dans le plan des panneaux est celle du rectangle.

$$
S = L\ell
$$

$$
\boxed{S = 30\ \mathrm{m^2}}
$$

### Q3

#### Solution

Le pont diviseur $K_1$ applique à l'entrée du CAN le dixième de la tension des batteries.

$$
V_{\mathrm{in}} = \frac{V_{\mathrm{bat}}}{10}
$$

Avec $V_{\mathrm{bat}}$ de 47,25 V, le CAN reçoit **4,725 V**. Le DTR2 fixe la référence à 5 V. La formule fournie donne le code avant arrondi.

$$
N_{\mathrm{calc}} = \frac{2^{12} V_{\mathrm{in}}}{V_{\mathrm{ref}}}
$$

$$
N_{\mathrm{calc}} = 3\,870{,}72
$$

À l'entier le plus proche, le code vaut **3 871** en base dix, soit **F1F** en hexadécimal. Le mot binaire sur 12 bits est donc

$$
\boxed{N = (\mathtt{111100011111})_2}
$$

### Q4

#### Solution

Le DTR3 situe les douze bits utiles à la suite du bit nul, dans l'ordre de $B_{11}$ à $B_0$. Dans le DTR4, on lit DOUT quand CS est au niveau bas, sur les fronts montants de CLK. Le bit nul est lu sur le 12e front montant et les données sur les fronts 13 à 24. Le report des niveaux donne le mot de la simulation.

| Bit | $B_{11}$ | $B_{10}$ | $B_9$ | $B_8$ | $B_7$ | $B_6$ | $B_5$ | $B_4$ | $B_3$ | $B_2$ | $B_1$ | $B_0$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DOUT | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

$$
\boxed{N_{\mathrm{bat}} = (\mathtt{100011101001})_2}
$$

Ce mot vaut 2 281 en décimal. Avec le montage du DTR2, on obtient $V_{\mathrm{bat}} \approx 10\times \frac{2\,281}{4\,096}\times 5\ \mathrm{V}$, soit environ **27,84 V**. La trame simulée du DTR4 ne correspond donc pas aux 47,25 V de Q3.

### Q5

#### Solution

D'après le DTR5, la fabrication d'un poteau en bois présente le **bilan de CO₂ le plus bas**, avec −1,32 kg, contre 225,1 kg pour l'aluminium et 87,42 kg pour l'acier galvanisé. Elle demande aussi **le moins d'énergie**, avec 183,13 MJ, contre 2 727 MJ et 991,4 MJ respectivement. Le bois est donc pertinent sur les deux critères fournis.

La **possibilité de réemploi en fin de vie** est un critère supplémentaire. Elle permet de limiter la fabrication d'un poteau neuf.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

- **Soleil** (DTR6). Les courbes situent l'île Noire aux environs de $3{,}6\ \mathrm{kWh\,m^{-2}\,j^{-1}}$ et l'île d'Or dans un secteur voisin de $5{,}0$ à $5{,}2\ \mathrm{kWh\,m^{-2}\,j^{-1}}$. La ressource solaire est supérieure à l'île d'Or.
- **Vent** (DTR7). Dans la colonne « At a sea coast » à 50 m au-dessus du sol, l'île Noire est en regard de la zone 2 (400 à $700\ \mathrm{W\,m^{-2}}$). L'île d'Or est en regard de la zone 3 (250 à $400\ \mathrm{W\,m^{-2}}$), près de la zone 4 (150 à $250\ \mathrm{W\,m^{-2}}$). La ressource éolienne est supérieure à l'île Noire.

Les ressources des deux sites rendent pertinents **le photovoltaïque à l'île d'Or et l'éolien à l'île Noire**.

### Q7

#### Solution

Pour chaque équipement, avec $n_i$ appareils de puissance unitaire $P_i$ utilisés pendant $t_i$ heures par jour, l'énergie journalière s'obtient par

$$
E_i = n_i P_i t_i
$$

| Équipement | Nombre × puissance (W) × durée (h/j) | Énergie (Wh/j) |
| --- | ---: | ---: |
| Lampes LED | $20\times 5\times 4$ | 400 |
| Réfrigérateur | $1\times 80\times 12$ | 960 |
| Pompe | $1\times 1\,300\times 2$ | 2 600 |
| Téléviseur | $1\times 60\times 2$ | 120 |
| Radio-réveil | $1\times 2\times 24$ | 48 |

Une lampe consomme 20 Wh/j. L'énergie totale est la somme des cinq postes.

$$
E_{\mathrm{JT}} = (400 + 960 + 2\,600 + 120 + 48)\ \mathrm{Wh\,j^{-1}}
$$

$$
\boxed{E_{\mathrm{JT}} = 4\,128\ \mathrm{Wh\,j^{-1}}}
$$

### Q8

#### Solution

La ligne « Globale (IGP) » du DTR8 donne les valeurs suivantes dans le plan des panneaux.

| Mois d'occupation | IGP ($\mathrm{kWh\,m^{-2}\,j^{-1}}$) |
| --- | ---: |
| Juin | 6,85 |
| Juillet | 7,35 |
| Août | 6,55 |

On dimensionne pour **août**, le mois occupé le moins favorable.

$$
\boxed{\mathrm{IGP}_{\mathrm{retenue}} = 6{,}55\ \mathrm{kWh\,m^{-2}\,j^{-1}}}
$$

### Q9

#### Solution

La surface de 30 m² reçoit une énergie solaire journalière proportionnelle à l'IGP retenue en Q8.

$$
E_{\mathrm{sol}} = \mathrm{IGP}_{\mathrm{retenue}}\,S
$$

$$
\boxed{E_{\mathrm{sol}} = 196{,}5\ \mathrm{kWh\,j^{-1}}}
$$

Le DTR9 donne un rendement photovoltaïque de 18,3 % pour le module Dualsun SPRING 300 Black. Pour le préau entièrement couvert, l'énergie électrique quotidienne produite au niveau des panneaux vaut

$$
E_{\text{élec}} = \eta_{\mathrm{PV}} E_{\mathrm{sol}}
$$

$$
\boxed{E_{\text{élec}} \approx 36{,}0\ \mathrm{kWh\,j^{-1}}}
$$

### Q10

#### Solution

La production estimée en août est d'environ 36,0 kWh/j pour un besoin de 4,1 kWh/j, soit près de 8,8 fois ce besoin. **Le dimensionnement photovoltaïque satisfait le bilan électrique journalier moyen dans les conditions retenues.** Le résultat porte sur la production des panneaux et sur l'irradiation moyenne du mois. La disponibilité de l'électricité à toute heure dépend du stockage et des pertes de la chaîne.

## Bilan

Sur le préau de 30 m² orienté au sud, l'irradiation d'août conduit à une production photovoltaïque estimée à 36,0 kWh/j. Les équipements consomment environ 4,1 kWh/j. Le choix est validé sur ce critère énergétique journalier.
