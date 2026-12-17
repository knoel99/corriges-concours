# Bac technologique STI2D — bac STI2D 2I2D SIN 2025 - Ferme éolienne 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/751e16fb02f7f41968353d39752f9ed15530a079#diff-04c95bc8416b3d4df2fb41faf50d7f32f7a9c4301ad19059d4fb42632312747d) |

## Présentation du sujet

L’épreuve de spécialité 2I2D du 18 juin 2025 (25-2D2IDSINME1) dure 4 heures. La partie commune, sur 12 points, étudie l’implantation, la production, le financement, la résistance du mât et la surveillance d’un parc de cinq éoliennes. La partie spécifique SIN, sur 8 points, traite de l’orientation de la nacelle et de la supervision. Les parties sont indépendantes et se rendent sur des copies séparées avec les documents réponses.

## Partie commune — Projet de ferme éolienne

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

### Q1.1

#### Solution

Sur le DR1, prendre pour rayon **2,5 fois la longueur de la barre de 200 m**. Tracer un cercle de ce rayon centré sur chacune des six éoliennes du projet 1, puis sur chacune des cinq éoliennes du projet 2. Sur les deux plans, les symboles d’habitation restent à l’extérieur des disques. **Le recul minimal de 500 m est respecté pour les deux projets.**

### Q1.2

#### Solution

| Critère du projet 1 | Pondération | Critère du projet 2 | Pondération |
| --- | ---: | --- | ---: |
| C1.1 | −1 | C2.1 | +1 |
| C1.2 | +1 | C2.2 | +1 |
| C1.3 | −1 | C2.3 | +1 |
| C1.4 | −1 | C2.4 | +1 |
| C1.5 | +1 | C2.5 | +1 |
| C1.6 | −1 | C2.6 | +1 |
| C1.7 | −1 | C2.7 | +1 |
| **Total** | **−3** | **Total** | **+7** |

### Q1.3

#### Solution

**Retenir le projet 2.** Comme le projet 1, il respecte le recul réglementaire. Son score est supérieur. Avec cinq éoliennes, dont une décalée au nord, il réduit l’emprise au sol, l’effet barrière pour les oiseaux et l’impact visuel. Il éloigne également les éoliennes des secteurs sensibles proches de la Mâtre.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

### Q2.1

#### Solution

La puissance nominale totale est de 12 MW pour cinq machines de 2,4 MW. Le DT2 donne un facteur de charge éolien de 22 %. Sur une année de 365 jours, la durée considérée est de 8 760 h.

$$
E_{\mathrm{an}} = f_c P_{\mathrm{parc}} T
$$

$$
E_{\mathrm{an}} = 0{,}22 \times 12 \times 8\,760\ \mathrm{MWh}
$$

La production annuelle ainsi estimée vaut **23 126,4 MWh**, soit environ 23,1 GWh.

### Q2.2

#### Solution

La consommation de référence par foyer est de 3 200 kWh par an, soit 3,2 MWh par an.

$$
N_{\mathrm{foyers}} = \frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}
$$

$$
N_{\mathrm{foyers}} = \frac{23\,126{,}4}{3{,}2}
$$

La production équivaut à la consommation annuelle de **7 227 foyers**, hors eau chaude sanitaire et chauffage.

### Q2.3

#### Solution

$$
E_{\mathrm{besoins}} = 7\,000 \times 3{,}2\ \mathrm{MWh}
$$

Les besoins annuels retenus s’élèvent à **22 400 MWh**, un volume inférieur à la production estimée. Le parc produit donc l’équivalent annuel des besoins d’électricité des 7 000 foyers sur le périmètre étudié. Cette production renouvelable sans combustion contribue à réduire les émissions de gaz à effet de serre lorsqu’elle se substitue à des sources fossiles.

## Partie 3 — Ce projet est-il économiquement viable ?

### Q3.1

#### Solution

La puissance installée est de 12 000 kW. L’investissement $I$ est le produit du coût par kW par cette puissance. La maintenance annuelle $M$ représente 3 % de $I$. La recette annuelle $R$ est le produit du tarif de rachat par la production de 25 000 MWh prévue dans cette partie.

| Rubrique du DR3 | Calcul en k€ | Montant en k€ |
| --- | ---: | ---: |
| Investissement initial | $1\,500 \times 12\,000 / 1\,000$ | **18 000** |
| Exploitation, entretien et maintenance sur un an | $0{,}03 \times 18\,000$ | **540** |
| Recette de vente sur un an | $100 \times 25\,000 / 1\,000$ | **2 500** |

### Q3.2

#### Solution

Pour $t$ en années, les montants cumulés en k€ sont donnés par

$$
R(t) = 2\,500t
$$

$$
D(t) = 18\,000 + 540t
$$

Tracer sur le DR4 les deux droites à partir de ces points.

| Droite | Tracé du DR4 | À l’année 0 | À l’année 15 |
| --- | --- | ---: | ---: |
| Recettes | Trait plein | 0 k€ | 37 500 k€ |
| Dépenses | Trait discontinu à tirets | 18 000 k€ | 26 100 k€ |

### Q3.3

#### Solution

Au seuil de rentabilité, le gain annuel (recettes moins maintenance) cumulé compense l’investissement.

$$
t_{\mathrm{seuil}} = \frac{I}{R-M}
$$

$$
t_{\mathrm{seuil}} = \frac{18\,000}{2\,500-540}\ \mathrm{ans}
$$

Le seuil est franchi après **environ 9,18 ans, au cours de la dixième année**. À la fin de la neuvième année, les recettes restent en deçà des dépenses. À la fin de la dixième, elles les dépassent. La durée d’exploitation prévue étant de 25 ans, **le projet est viable selon le modèle du sujet**.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

### Q4.1

#### Solution

| Étiquette en traits pleins du DR5 | Forme d’énergie |
| --- | --- |
| Sortie du rotor à pales vers l’arbre principal | **Mécanique** |
| Sortie du multiplicateur vers la génératrice | **Mécanique** |
| Sortie de la génératrice vers le convertisseur | **Électrique** |

L’énergie reste électrique en sortie du convertisseur et du transformateur.

### Q4.2

#### Solution

- **A — énergie primaire**. Le vent apporte une énergie mécanique disponible dans la nature.
- **B — énergie secondaire**. L’électricité est issue de la conversion et livrée au réseau à la sortie du transformateur.

### Q4.3

#### Solution

En **rouge**, suivre le trajet **A (vent) → rotor à pales → arbre principal → multiplicateur → génératrice asynchrone → convertisseur → transformateur → B (réseau électrique)**. Dans le multiplicateur, le trajet passe par le train épicycloïdal puis le train classique. Dans la génératrice, relier en rouge le rotor au stator.

En **vert**, repasser les liaisons fines de l’unité de contrôle-commande. Elle reçoit les positions angulaires des pales et de la nacelle et échange des informations avec le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

### Q4.4

#### Solution

Sur le DR6, partir de **5,5 m/s** en abscisse, monter à la courbe, puis reporter son ordonnée. La puissance du vent à l’entrée d’une éolienne est d’environ **1 000 kW**.

### Q4.5

#### Solution

| Bloc du DR5 | Rendement fourni par le DT4 |
| --- | ---: |
| Pales ($\eta_p$) | **80 %** |
| Multiplicateur ($\eta_m$) | **85 %** |
| Génératrice asynchrone ($\eta_g$) | **90 %** |
| Convertisseur ($\eta_c$) | **99 %** |
| Transformateur ($\eta_t$) | **95 %** |

### Q4.6

#### Solution

$$
\eta = \eta_p \eta_m \eta_g \eta_c \eta_t
$$

$$
\eta = 0{,}80 \times 0{,}85 \times 0{,}90 \times 0{,}99 \times 0{,}95
$$

Le rendement global est d’environ **57,6 %**. Avec une puissance moyenne du vent $P_v$ de 1 MW par éolienne pendant 8 760 h, on obtient

$$
E_{\text{éolienne}} = \eta P_v T
$$

$$
E_{\text{éolienne}} \simeq 5\,042\ \mathrm{MWh}
$$

### Q4.7

#### Solution

En conservant le rendement non arrondi, on obtient

$$
E_{\mathrm{parc}} = 5 E_{\text{éolienne}}
$$

$$
E_{\mathrm{parc}} \simeq 25\,211\ \mathrm{MWh}
$$

L’écart avec les 25 000 MWh annoncés est d’environ 211 MWh, soit 0,84 % de cette estimation. **L’estimation du bureau d’études est cohérente avec les hypothèses du calcul.**

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

### Q5.1

#### Solution

**Le mât est principalement sollicité en flexion.** Les efforts horizontaux du vent sont transversaux à son axe et provoquent sa flexion par rapport à l’encastrement au sol.

### Q5.2

#### Solution

**Entourer la zone 1**, au pied du mât. La simulation du DR7 y montre les contraintes les plus élevées, ce qui correspond à la section où le moment de flexion est maximal.

### Q5.3

#### Solution

$$
s = \frac{R_e}{\sigma_{\max}}
$$

$$
s = \frac{6{,}204 \times 10^8}{7{,}056 \times 10^7}
$$

Le coefficient de sécurité vaut **environ 8,79**, sans unité.

### Q5.4

#### Solution

Avec un coefficient de sécurité de 8,79, supérieur au seuil de 3, **le mât résiste aux efforts du vent considérés**. La marge permet d’envisager une optimisation pour cette sollicitation.

### Q5.5

#### Solution

- Adapter la géométrie à la flexion, par exemple en adoptant un mât conique creux plus large au pied, afin de placer davantage de matière dans la zone la plus sollicitée.
- À géométrie inchangée, choisir une nuance d’acier moins coûteuse, même si sa limite élastique est plus basse, à condition de conserver un coefficient de sécurité d’au moins 3.

### Q5.6

#### Solution

Le volume économisé est de 6,92 m³ d’acier par mât.

$$
g = \frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}} \times 100\,\%
$$

$$
g = \frac{34{,}7-27{,}78}{34{,}7} \times 100\,\%
$$

**Le gain est d’environ 20 %.** Le pilier **environnemental** est concerné par la diminution de la masse d’acier à produire et des ressources associées. Le pilier **économique** l’est par la réduction de la quantité d’acier à acheter et à transporter.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

### Q6.1

#### Solution

Le DR8 donne le masque `255.255.255.0`, donc le sous-réseau `210.119.73.0/24`. Sur ce LAN, le routeur utilise `210.119.73.1` et le serveur local `210.119.73.5`.

| Éolienne | Adresse IPv4 proposée |
| --- | --- |
| E1 | `210.119.73.6` |
| E2 | `210.119.73.7` |
| E3 | `210.119.73.8` |
| E4 | `210.119.73.9` |
| E5 | `210.119.73.10` |

### Q6.2

#### Solution

Les huit bits de la partie hôte donnent $2^8$ possibilités. Retirer l’adresse réseau `210.119.73.0` et l’adresse de diffusion `210.119.73.255`, puis les sept adresses utilisées par le routeur, le serveur et les cinq éoliennes.

$$
N_{\mathrm{libres}} = 2^8 - 2 - 7
$$

**Il reste 247 adresses hôtes disponibles sur le LAN représenté.**

### Q6.3

#### Solution

$$
N = 2^6 + 2^5 + 2^3 + 2^0
$$

L’octet vaut **105 en décimal**. Comme $N$ représente dix fois la valeur réelle, on obtient

$$
\boxed{f = 10{,}5\ \mathrm{tr\cdot min^{-1}}}
$$

### Q6.4

#### Solution

Les cinq éoliennes de chaque site peuvent être adressées sur leur réseau local. Le routeur de chaque site permet la remontée vers la supervision distante. L’installation à surveiller comprend **100 éoliennes**, réparties sur 20 sites.

Le codage non signé sur un octet offre des codes de 0 à 255, soit une plage de 0 à 25,5 tr/min avec un pas de 0,1 tr/min. À 13,2 tr/min, le code est 132 et tient sur un octet. **L’adressage et le format de la mesure sont compatibles avec la surveillance demandée.**

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment acquérir l’orientation de la nacelle ?

### QA.1

#### Solution

| Bloc du DRS1 | Fonction |
| --- | --- |
| Codeur | **Acquérir** la position angulaire de la nacelle |
| Girouette | **Acquérir** l’orientation du vent |
| Unité de traitement | **Traiter** les données et élaborer les consignes |
| Carte réseau | **Communiquer** les informations |

### QA.2

#### Solution

| Point du DRS1 | Nature |
| --- | --- |
| 1 | **Grandeur physique**. Position angulaire de la nacelle, à l’entrée du codeur. |
| 2 | **Tension analogique**. Image de l’orientation du vent à la sortie de la girouette. |
| 3 | **Signal logique**. Consigne de sens de rotation sur deux états, 0 (avant) ou 1 (arrière). |
| 4 | **Information numérique**. Données échangées sur la liaison série avec la carte réseau. |

### QA.3

#### Solution

Le nombre de tours du codeur vaut le nombre de tours de la nacelle multiplié par $20/3$.

$$
n_{\max} = 3 \times \frac{20}{3}
$$

Il faut couvrir **20 tours du codeur** et connaître la position dès la lecture. Le **RM8003** du DTS1 est un codeur absolu multitours, d’étendue 4 096 tours, doté de l’interface SSI. Il répond aux trois critères.

### QA.4

#### Solution

Un code sur 12 bits comporte $2^{12}$ combinaisons. Le codeur mesure donc **4 096 positions distinctes par tour**.

### QA.5

#### Solution

Le rapport $r$ du nombre de tours du codeur à celui de la nacelle vaut $20/3$.

$$
\Delta\theta_{\mathrm{nacelle}} = \frac{360^\circ}{2^{12}r}
$$

$$
\boxed{\Delta\theta_{\mathrm{nacelle}} \simeq 0{,}0132^\circ}
$$

### QA.6

#### Solution

Le pas de mesure ramené à la nacelle, d’environ 0,0132°, est inférieur aux 2° requis. Les 20 tours du codeur correspondant aux trois tours de la nacelle entrent dans sa plage multitours. **Le système convient en résolution et en étendue de mesure.**

## Partie B — Comment obtenir une information exploitable de la position angulaire de la nacelle ?

### QB.1

#### Solution

Sur l’oscillogramme, lire le niveau de données CH2 pendant les douze périodes d’horloge CH1 du champ « position angulaire sur un tour », après le départ de trame. Reporter les bits du poids fort au poids faible dans la ligne supérieure du DRS2.

| Indice | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gray | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |

### QB.2

#### Solution

Copier le bit de poids fort, puis effectuer chaque OU exclusif avec le bit binaire déjà calculé, en descendant de l’indice 10 vers 0.

$$
B_{11} = G_{11}
$$

$$
B_i = G_i \oplus B_{i+1}
$$

| Indice | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Binaire | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

### QB.3

#### Solution

Compléter les trois zones grisées du DRS3 avec la copie du bit de poids fort, le parcours des indices 1 à 11 et le calcul par OU exclusif.

```text
tab_b[0] = tab_g[0];

POUR (octet i = 1; tant que i < 12; par pas de 1) {
    booléen memo = tab_b[i - 1];
    tab_b[i] = tab_g[i] ^ memo;
}
```

Pour obtenir une fonction opérationnelle à partir de l’extrait, **charger d’abord les 12 bits de `nbre_a_conv` dans `tab_g`, poids fort à l’indice 0**, et initialiser le mot `nbre_bin` avant sa recomposition.

### QB.4

#### Solution

Avec l’échelle d’affichage donnée, la valeur brute est **3 315**.

$$
n = 10 \times 331{,}5
$$

$$
3\,315 = 2^{11} + 2^{10} + 2^7 + 2^6 + 2^5 + 2^4 + 2^1 + 2^0
$$

Le mot attendu est **`110011110011`** comme en QB.2. **La conversion Gray vers binaire est validée pour cette trame**, avec le mot d’entrée chargé dans le tableau.

## Partie C — Comment orienter l’éolienne face au vent ?

### QC.1

#### Solution

D’après le DTS4, câbler le capteur du DRS4 ainsi.

| Fil de la girouette CS024A | Borne de l’unité de traitement |
| --- | --- |
| Noir, alimentation positive | **24 V CC** |
| Blanc, alimentation négative | **Gnd (0 V)** |
| Rouge, sortie analogique 0 à 10 V | **`I-A_03`** |

### QC.2

#### Solution

Placer les deux lectures dans les premiers parallélogrammes, le calcul de l’écart dans le rectangle, puis une commande dans chaque branche « oui ».

```text
Cap_Sens_Vent = Lecture capteur sens vent
Cap_Or_Eol = Lecture capteur orientation éolienne
α = Cap_Sens_Vent - Cap_Or_Eol

Si α > 6° :
    Tourner dans le sens trigonométrique
Sinon, si α < −6° :
    Tourner dans le sens horaire
Sinon :
    Fin, sans rotation
```

La nacelle est considérée comme alignée pour un écart compris entre **−6° et +6°**, bornes incluses.

### QC.3

#### Solution

La plage de 10 V est divisée en $2^{10}$ intervalles de quantification.

$$
q = \frac{10\ \mathrm{V}}{2^{10}}
$$

$$
\boxed{q \simeq 9{,}77\ \mathrm{mV}}
$$

### QC.4

#### Solution

$$
U_{\mathrm{e}} = Nq
$$

$$
\boxed{U_{\mathrm{e}} = 7{,}5\ \mathrm{V}}
$$

D’après le DTS4, 7,5 V correspond à 75 % de la course du potentiomètre, soit à 75 % de 360°. **L’orientation du vent est de 270°, vers le sud dans le repère du sujet.**

### QC.5

#### Solution

$$
\alpha = 270^\circ - 264{,}7^\circ
$$

L’écart calculé vaut **+5,3°**. Il appartient à la bande de tolérance de ±6°. **La nacelle est considérée comme alignée et le système ne commande aucune rotation dans ce cas.**

La marge avant déclenchement est de 0,7°. Compte tenu de l’exactitude de ±2° de la girouette (DTS4), un vent à 272° peut être mesuré à 270°. Si la nacelle est bien à 264,7°, l’écart réel serait alors de 7,3°. L’alignement physique n’est donc pas garanti par cette seule mesure.

## Partie D — Comment afficher les paramètres de chaque éolienne en temps réel dans la salle de supervision ?

### QD.1

#### Solution

Un enregistrement contient l’horodatage (8 octets), l’identifiant du site (1), l’identifiant de l’éolienne (1), l’identifiant du paramètre (2) et sa valeur (4), soit 16 octets.

$$
L = 300 \times 16\ \text{octets}
$$

Pour 300 paramètres, le fichier occupe 4 800 octets, soit **4,6875 ko** avec la convention du sujet.

### QD.2

#### Solution

La capture de la page 23 commence par la requête du PC n°2 à 0 s et se termine par son dernier acquittement à 0,003601 s. **Un transfert complet dure 3,601 ms.**

$$
n_{\max} = \left\lfloor \frac{1\ \mathrm{s}}{0{,}003601\ \mathrm{s}}\right\rfloor
$$

Le PC peut donc traiter **277 transferts complets par seconde**, à durée de dialogue identique et pour des transferts successifs. À raison d’un fichier par éolienne et par seconde, cela permet de superviser **277 éoliennes**.

### QD.3

#### Solution

Pour les cinq éoliennes de la ferme étudiée, le transfert prend $5 \times 3{,}601\ \mathrm{ms}$, soit **18,005 ms**.

Les 20 sites de 5 éoliennes représentent 100 fichiers par rafraîchissement. Le temps correspondant est

$$
T_{\mathrm{total}} = 100 \times 0{,}003601\ \mathrm{s}
$$

Soit **0,3601 s pour les 100 éoliennes**, en reprenant la durée mesurée par fichier sur le réseau local de supervision. **Le rafraîchissement de l’écran chaque seconde est faisable dans ces conditions.**

## Bilan

Le projet 2 respecte le recul réglementaire et minimise les impacts selon le DT1. Les deux estimations de production placent le parc au-dessus du besoin annuel retenu pour les communes. Le modèle financier conduit à un retour sur investissement pendant la dixième année. La marge en flexion ouvre une possibilité de réduction de matière. L’acquisition angulaire, le traitement de la trame et le transfert des fichiers satisfont les critères calculés pour l’orientation et la supervision.
