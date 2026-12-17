# Bac technologique STI2D — Corrigé — bac STI2D 2I2D SIN 2025 - Bateau nettoyeur 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9fcba0300273cdc3042d79640cc36d796768ccb#diff-761f9926eab11a978c7cd7d914a3b1e58da5ecbc1f8666165c57b5d398a7a64b) |

## Présentation du sujet

Le **Manta** est un projet de bateau-usine qui collecte des déchets en mer et valorise une partie des plastiques à bord. L’épreuve de 2I2D dure **4 h**. Ses deux parties indépendantes sont à traiter sur des copies séparées, avec les documents réponses.

La partie commune (12 points, 2 h 30) étudie l’impact du projet, les capacités de collecte et de traitement, la rentabilité des équipements énergétiques et le choix de la coque. La partie spécifique SIN (8 points, 1 h 30) porte sur le démarrage de la turbine à air chaud, l’acquisition d’une température et sa transmission par Modbus/TCP.

## Partie commune (12 points)

L’objectif du Manta est de récupérer 500 tonnes de déchets plastiques par an. L’étude compare cette cible aux rejets mondiaux et aux capacités du navire.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

### Q1.1

#### Solution

Le DT1 donne deux arguments pour chacun des trois piliers du développement durable.

| Pilier | Premier argument | Second argument |
|---|---|---|
| Économique | Le coût de la pollution plastique pour la pêche et le tourisme est estimé à **13 milliards d’euros**. | D’ici à 2040, la gestion des déchets plastiques pourrait représenter un risque annuel de **670 milliards de dollars** pour les entreprises et les États. |
| Social | Une personne ingère ou inhale environ **121 000 microparticules** de plastique par an selon le dossier. | Dans les communautés les moins équipées, la pollution menace l’accès à l’eau potable et complique la lutte contre les maladies. |
| Environnemental | La pollution plastique touche **3 800 espèces**. | Elle entraîne la mort d’environ **1,5 million d’animaux par an**. |

### Q1.2

#### Solution

Pour un débit de rejet $q$ de 17 tonnes par minute, supposé constant sur 365 jours, la masse déversée vaut

$$M_{\mathrm{rejets}}=q\,\Delta t_{\mathrm{an}}$$

$$M_{\mathrm{rejets}}=17\times60\times24\times365\ \mathrm{t}$$

$$\boxed{M_{\mathrm{rejets}}=8\,935\,200\ \mathrm{t}}$$

La part de ces rejets que représente l’objectif annuel de 500 t est

$$p=\frac{M_{\mathrm{objectif}}}{M_{\mathrm{rejets}}}$$

$$\boxed{p\approx0{,}0056\,\%}$$

### Q1.3

#### Solution

Le DT2 demande de **naviguer en haute mer en consommant peu d’énergie**, de **limiter l’empreinte carbone** par la voile et la production électrique à bord, et de **sensibiliser les populations** en recevant le public à quai. Le Manta doit aussi **accueillir des scientifiques** pour localiser, caractériser et quantifier les nappes de déchets, mission précisée dans la mise en situation et illustrée par le laboratoire du DT3.

### Q1.4

#### Solution

Même si le Manta atteint son objectif, il retire l’équivalent d’environ **0,006 % des rejets mondiaux d’une année**. Son action directe peut être utile dans des zones très polluées. À l’échelle mondiale, son intérêt tient aussi à la prévention de nouveaux rejets, au repérage des zones d’intervention par les scientifiques et à la diffusion de techniques de gestion des déchets.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

### Q2.1

#### Solution

Le DT4 décrit quatre moyens complémentaires.

- Les **tapis roulants inclinés** récupèrent les déchets entre les coques.
- Les **filets de surface** tractés à l’arrière récupèrent les déchets flottants jusqu’à 1 m de profondeur.
- La **grue** extrait les gros débris.
- Les **deux bateaux Mobula** interviennent dans les zones étroites, peu profondes ou difficiles d’accès.

### Q2.2

#### Solution

Avec la conversion fournie pour le nœud, la vitesse de collecte est

$$V_c=2{,}5\times1{,}857\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_c\approx4{,}64\ \mathrm{km\,h^{-1}}}$$

Le DT3 donne une envergure $L_m$ de 58 m, soit 0,058 km. Le débit surfacique des filets vaut

$$S_R=L_mV_c$$

$$S_R=0{,}058\times4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R\approx0{,}269\ \mathrm{km^2\,h^{-1}}}$$

### Q2.3

#### Solution

Pour les filets seuls, la masse collectée pendant une durée $\Delta t$ est

$$M=\sigma_d S_R\Delta t$$

Avec une densité de $250\ \mathrm{kg\,km^{-2}}$ et la surface horaire arrondie à la question précédente, on obtient en une heure

$$M_h=250\times0{,}269\times1\ \mathrm{kg}$$

$$\boxed{M_h\approx67{,}3\ \mathrm{kg}}$$

En 20 h de collecte par jour (DT4), on recueille

$$M_j=250\times0{,}269\times20\ \mathrm{kg}$$

$$\boxed{M_j\approx1{,}345\ \mathrm{t}}$$

### Q2.4

#### Solution

Sur le DR1, on trace la verticale d’abscisse **22 h** jusqu’à la droite de traitement, puis l’horizontale de ce point jusqu’à l’axe des masses. Les deux traits de construction font apparaître une capacité d’environ **1,75 t par jour**.

```text
Déchets traités (t)
     |                         /
1,75 +----------------------o
     |                   /  :
     |                /     :
     +----------------------+--> Durée de traitement (h)
                            22
```

Les quatre moyens réunis permettent de collecter 1,70 t par jour. La marge est d’environ 0,05 t, soit **50 kg par jour**. L’unité peut donc traiter la récolte quotidienne.

### Q2.5

#### Solution

Pour $n_j$ jours de collecte à la masse quotidienne $M_{\mathrm{tdr}}$, on obtient

$$M_{\mathrm{tot}}=n_j M_{\mathrm{tdr}}$$

$$M_{\mathrm{tot}}=300\times1{,}70\ \mathrm{t}$$

$$\boxed{M_{\mathrm{tot}}=510\ \mathrm{t}}$$

Comme l’unité peut traiter chaque récolte journalière, **l’objectif annuel de 500 t est réalisable** dans ces conditions, avec une marge de 10 t.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

### Q3.1

#### Solution

Les panneaux photovoltaïques délivrent en moyenne 110 kW pendant les 6 h d’ensoleillement de la journée type.

$$E_{\mathrm{PV},j}=P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV},j}=110\times6\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kWh}}$$

### Q3.2

#### Solution

Pour les 21 journées du transit, la case « Énergie produite durant le transit » du DR2 reçoit la valeur

$$E_{\mathrm{PV}}=n_j E_{\mathrm{PV},j}$$

$$E_{\mathrm{PV}}=21\times660\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV}}=13\,860\ \mathrm{kWh}}$$

### Q3.3

#### Solution

Les deux lignes à compléter dans le DR2 se déduisent du diagramme de définition des blocs du DT3.

| Équipement | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| Deux éoliennes à axe vertical | **12 kW au total** | **25 %** |
| Hydro-générateurs | **160 kW** | **83 %** |

### Q3.4

#### Solution

Pour un taux $d$ exprimé en pourcentage, la puissance réellement disponible est

$$P_{\mathrm{dispo}}=P_{\max}\frac{d}{100}$$

| Équipement | Calcul en kW | Valeur portée sur le DR2 |
|---|---:|---:|
| Éoliennes | $12\times0{,}25$ | **3 kW** |
| Hydro-générateurs | $160\times0{,}83$ | **132,8 kW**, arrondis à **133 kW** |

L’unité de valorisation des déchets est indisponible pendant ce transit. Sa puissance disponible est nulle.

### Q3.5

#### Solution

Les éoliennes et les hydro-générateurs produisent pendant les heures de navigation. La durée cumulée est de $21\times20$ heures, soit **420 h**. Pour chaque équipement, l’énergie est le produit de la puissance disponible par sa durée de production.

$$E=P_{\mathrm{dispo}}\Delta t$$

| Équipement du DR2 | Calcul en kWh | Énergie sur le transit |
|---|---:|---:|
| Panneaux photovoltaïques | $660\times21$ | 13 860 kWh |
| Éoliennes | $3\times420$ | 1 260 kWh |
| Hydro-générateurs | $133\times420$ | 55 860 kWh |
| Unité de valorisation des déchets | $0\times420$ | 0 kWh |
| **Total** | $13\,860+1\,260+55\,860$ | **70 980 kWh** |

En gardant 132,8 kW jusqu’au calcul final, on obtient 55 776 kWh d’origine hydraulique et **70 896 kWh** au total. Les deux calculs donnent environ **71 MWh**.

### Q3.6

#### Solution

Sans production renouvelable, les générateurs diesel fournissent les 110 MWh nécessaires, soit 110 000 kWh. Avec une consommation massique $c_m$ de 215 g par kWh, la masse de fioul en tonnes vaut

$$m_f=\frac{E_{\mathrm{gl}}c_m}{10^6}$$

$$m_f=\frac{110\,000\times215}{10^6}\ \mathrm{t}$$

On achète donc 23,65 t à un prix $C_f$ de 1 000 € par tonne.

$$C_0=m_f C_f$$

$$\boxed{C_0=23\,650\ \text{euros}}$$

### Q3.7

#### Solution

Pour cette comparaison, l’énoncé fixe l’énergie fournie à bord à **72 MWh**. Sa part dans le besoin global vaut

$$p_{\mathrm{emb}}=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$p_{\mathrm{emb}}=\frac{72}{110}$$

$$\boxed{p_{\mathrm{emb}}\approx65{,}5\,\%}$$

Cette part appartient à la **fourchette annoncée de 40 à 75 %**.

### Q3.8

#### Solution

L’énergie que les générateurs diesel n’ont plus à produire vaut 72 000 kWh. L’économie par transit est

$$\Delta C=\frac{E_{\mathrm{emb}}c_m}{10^6}C_f$$

$$\Delta C=\frac{72\,000\times215}{10^6}\times1\,000\ \text{euros}$$

$$\boxed{\Delta C=15\,480\ \text{euros}}$$

Cela correspond à **15,48 t de fioul économisées**.

### Q3.9

#### Solution

Avec un investissement $I$ de 690 000 €, le nombre de transits équivalents nécessaire au remboursement est

$$n=\frac{I}{\Delta C}$$

$$n=\frac{690\,000}{15\,480}$$

$$n\approx44{,}57$$

En supposant des transits identiques de 21 jours enchaînés sans interruption, le temps de retour en années est

$$t_{\mathrm{retour}}=\frac{21n}{365}$$

$$\boxed{t_{\mathrm{retour}}\approx2{,}56\ \mathrm{ans}}$$

L’investissement est compensé après environ **936 jours**, au cours du **45e transit**. Le délai se situe entre deux et trois ans. Le projet est donc **« discutable »** selon la grille des investisseurs.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

### Q4.1

#### Solution

Chaque avantage vaut $+1$ et chaque inconvénient $-1$. D’après le DT5, la forte résistance de l’acier aux chocs est un avantage, tandis que la surveillance et le traitement de la corrosion rendent son entretien contraignant.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

### Q4.2

#### Solution

**L’acier** est le seul matériau dont le score est positif. Sa résistance aux chocs, sa capacité à supporter les deux Mobula et le filet chargé, ainsi que sa recyclabilité compensent sa masse élevée et ses contraintes d’entretien.

## Partie spécifique — Systèmes d’information et numérique (8 points)

L’unité de valorisation énergétique des déchets (WECU) utilise la chaleur des gaz de combustion. Le contrôleur commande le ventilateur de la turbine à partir de la température des gaz à l’entrée de l’échangeur air/gaz.

## Partie A — Comment contrôler de façon optimale la turbine à air chaud ?

### QA.1

#### Solution

Sur la branche verticale du DRS1, on place les actions dans l’ordre suivant.

1. **Mise en marche par l’opérateur** depuis l’interface homme-machine.
2. **Démarrage et autotest** des contrôleurs.
3. Alimentation de l’incinérateur en déchets plastiques, déjà indiquée.
4. **Préchauffage de la turbine à air chaud et allumage de l’incinérateur**.

Sur les branches de droite, on place **« Réglage ventilateur 50 % »** après le premier test vrai, puis **« Réglage ventilateur 100 % »** après le second test vrai. Si un test est faux, sa branche de réglage est contournée.

Le premier seuil inscrit sur le DRS1 est **250 °C**. Le DTS1 indique 200 °C. On conserve le seuil préimprimé du DRS1 pour le tracé du DRS2. Le second seuil est **600 °C** dans les deux documents.

### QA.2

#### Solution

On repère les intersections de la température croissante avec les horizontales à 250 °C et 600 °C. On reporte ces deux abscisses verticalement sur le graphe de vitesse.

| Phase du démarrage | Vitesse du ventilateur en pourcentage du maximum |
|---|---:|
| Jusqu’à 250 °C inclus | **0 %** |
| Au-dessus de 250 °C et jusqu’à 600 °C inclus | **50 %** |
| Au-dessus de 600 °C | **100 %** |

Les deux fronts montants se placent environ à la **3e** et à la **6e division** après l’origine. L’axe temporel ne donne pas la durée d’une division.

```text
Vitesse du ventilateur (%)
100 |                        +--------
    |                        |
 50 |            +-----------+
    |            |
  0 +------------+
    0            3           6        divisions
```

## Partie B — Comment valider la chaîne d’acquisition de la température des gaz de combustion afin de contrôler la turbine à air chaud ?

### QB.1

#### Solution

Sur le DTS2, la conduite de gaz entre la chambre de mélange et l’entrée de l’échangeur porte le repère **TT W2003** (TT-W2003 dans le DTS3). À pleine charge, l’écran indique **800 °C**.

### QB.2

#### Solution

Le TT-W2003 est un **thermocouple de type K**. D’après le DTS3, il permet des mesures au-delà de 1 000 °C. Il couvre donc les 800 °C à mesurer. La sonde PT100 proposée atteint sa limite à **600 °C**, soit 200 °C en dessous de la température requise.

### QB.3

#### Solution

De gauche à droite, les trois cases du DRS3 sont les suivantes.

| Liaison | Information | Nature |
|---|---|---|
| Thermocouple vers amplificateur | Tension $V_{\mathrm{th}}$ | **Analogique** |
| Amplificateur vers convertisseur | Tension $V_e$ | **Analogique** |
| Convertisseur vers registre | Mot $N$ de 14 bits | **Numérique** |

L’amplificateur change l’amplitude de la tension. Le convertisseur analogique-numérique (CAN) lui associe un entier.

### QB.4

#### Solution

Pour un entier non signé codé sur $n$ bits, la valeur maximale s’obtient en mettant tous les bits à 1.

$$N_{\max}=2^n-1$$

Avec les 14 bits du CAN, on obtient

$$N_{\max}=2^{14}-1$$

$$\boxed{N_{\max}=16\,383}$$

Chaque unité du code représente un dixième de degré Celsius.

$$T_{\max}=\frac{N_{\max}}{10}\,{}^\circ\mathrm{C}$$

$$\boxed{T_{\max}=1\,638{,}3\,{}^\circ\mathrm{C}}$$

### QB.5

#### Solution

La température maximale de service de 800 °C correspond au code $10\times800$, soit **8 000**. Ce code est inférieur à 16 383. **Le CAN de 14 bits permet de couvrir toute la plage utile par pas de 0,1 °C.**

### QB.6

#### Solution

Sur le DRS4, on trace la verticale à **1 638 °C** jusqu’au prolongement en pointillés de la caractéristique du thermocouple K, puis l’horizontale vers l’axe des tensions. On lit **environ 65 mV**.

```text
Vth (mV)
     |                         ..
  65 +----------------------o
     |                   .  :
     |                /     :
     +----------------------+--> Température (°C)
                          1 638
```

Avec $V_e=K V_{\mathrm{th}}$, on veut obtenir 10 V en pleine échelle.

$$K=\frac{V_{e,\max}}{V_{\mathrm{th}}(T_{\max})}$$

$$K\approx\frac{10}{65\times10^{-3}}$$

$$\boxed{K\approx154}$$

En assimilant la caractéristique du DRS4 à une droite passant par l’origine, ce gain répartit les 1 638 °C de pleine échelle sur 16 383 intervalles de codage, soit environ **0,1 °C par pas**.

### QB.7

#### Solution

**La chaîne convient au modèle demandé.** Le thermocouple K couvre les 800 °C. Le gain voisin de 154 adapte la tension du capteur à l’entrée 0–10 V du CAN. Les 14 bits permettent le codage au dixième de degré et le registre de deux octets, soit 16 bits, contient tous les codes du convertisseur.

La résolution de codage est validée. La justesse réelle de la mesure dépend aussi des erreurs du capteur et du conditionnement.

## Partie C — Comment faire communiquer tous les éléments de contrôle et de pilotage du WECU ?

### QC.1

#### Solution

Les sept équipements ont le préfixe commun **`192.168.110.0/24`**. Les huit derniers bits identifient les hôtes. On réserve l’adresse de réseau `192.168.110.0` et celle de diffusion `192.168.110.255`.

$$N_{\mathrm{libres}}=2^{32-24}-2-7$$

$$\boxed{N_{\mathrm{libres}}=247}$$

On peut donc connecter **247 équipements supplémentaires**.

### QC.2

#### Solution

Avec $h$ bits d’hôte, il faut satisfaire

$$2^h-2\geq7$$

Trois bits donnent six adresses utilisables, quatre bits en donnent quatorze. Le masque optimal est donc **`/28`**, soit **`255.255.255.240`**. Il reste **7 adresses libres** après affectation des sept équipements.

Ce choix suppose de pouvoir modifier certaines adresses. Dans `192.168.110.128/28`, les adresses utilisables vont de `.129` à `.142`. Les adresses `.128` et `.143` sont réservées, tandis que `.210` et `.240` sont hors de ce sous-réseau.

### QC.3

#### Solution

La ligne 3 de la capture indique les deux participants suivants.

| Rôle dans la requête | Équipement | Adresse IPv4 |
|---|---|---|
| Source | **IHM d’affichage des données** | `192.168.110.131` |
| Destination | **Contrôleur de la turbine à air chaud** | `192.168.110.138` |

### QC.4

#### Solution

La ligne 3 est marquée `Query`. Son adresse source est celle de **l’IHM**, qui est le client à l’origine de la requête. Le contrôleur de la turbine joue le rôle de serveur.

### QC.5

#### Solution

Les 12 octets de la requête sont `00 D2 00 00 00 06 01 03 00 0C 00 01`. Le tableau 1 du DRS5 se complète ainsi.

| Base | Transaction | Protocole | Longueur | Unité | Fonction | Premier registre | Quantité |
|---|---|---|---|---|---|---|---|
| Hexadécimale | `00 D2` | `00 00` | `00 06` | `01` | `03` | `00 0C` | `00 01` |
| Décimale | 210 | 0 | 6 | 1 | 3 | 12 | 1 |

La fonction 3 demande la lecture d’un registre à l’adresse **`0x000C`**. Le DTS3 l’associe au **thermocouple K TT-W2003** mesurant la température des gaz de combustion à l’entrée de l’échangeur air/gaz.

### QC.6

#### Solution

La réponse surlignée contient 11 octets, `00 D2 00 00 00 05 01 03 02 19 3D`. On remplit le tableau 2 du DRS5 en respectant la taille des champs du DTS4.

| Base | Transaction | Protocole | Longueur | Unité | Fonction | Nombre d’octets de données | Contenu |
|---|---|---|---|---|---|---|---|
| Hexadécimale | `00 D2` | `00 00` | `00 05` | `01` | `03` | `02` | `19 3D` |
| Décimale | 210 | 0 | 5 | 1 | 3 | 2 | 6 461 |

Le champ de longueur annonce cinq octets après lui. L’unité, la fonction et le compteur occupent chacun un octet, puis le registre en occupe deux. Le compteur est donc **`02` sur un seul octet**.

### QC.7

#### Solution

Le plus grand entier non signé sur un octet est

$$N_{\max,8}=2^8-1$$

Il vaut 255, soit **25,5 °C** au pas imposé. Il faut pouvoir stocker le code 8 000 pour 800 °C. **Deux octets sont nécessaires** et permettent de stocker jusqu’à 65 535, donc tous les codes du CAN.

### QC.8

#### Solution

Dans le mot `0x193D`, le chiffre hexadécimal `D` vaut 13.

$$N=1\times16^3+9\times16^2+3\times16+13$$

$$N=6\,461$$

Le registre contient des dixièmes de degré Celsius.

$$T=\frac{N}{10}\,{}^\circ\mathrm{C}$$

$$\boxed{T=646{,}1\,{}^\circ\mathrm{C}}$$

### QC.9

#### Solution

L’écart à la limite admissible vaut

$$\Delta T=T_{\mathrm{limite}}-T$$

$$\Delta T=(800-646{,}1)\,{}^\circ\mathrm{C}$$

$$\boxed{\Delta T=153{,}9\,{}^\circ\mathrm{C}}$$

**La contrainte est respectée à l’instant de la mesure.**

## Bilan

Les quatre dispositifs fournissent ensemble **510 t par an** dans le scénario étudié. Les filets seuls fourniraient environ 404 t sur les mêmes 300 jours. La capacité de traitement permet donc d’atteindre l’objectif grâce à la complémentarité des moyens de collecte.

La coque retenue est en **acier**. Pour le transit de référence, l’économie de fioul atteint **15 480 €**, avec un retour simple en **2,56 ans** à activité continue. La mesure du **TT-W2003** transmise à l’IHM vaut **646,1 °C** et reste sous la limite de 800 °C.
