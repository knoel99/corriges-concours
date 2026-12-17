# Bac technologique STI2D — Bac STI2D 2I2D SIN 2025 - Station de traitement des eaux usées 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/15820c90dc4884a615d8307ca1f654524369252a#diff-1a8537ca2a2af1dfa61d7b3790e671fc967974e4b6ff7daabf043c1616907232) |

## Présentation du sujet

L’épreuve 2I2D du 10 septembre 2025 dure 4 heures. La partie commune vaut 12 points et étudie le dimensionnement de la station de la Feyssine, la valorisation des boues, la sécurité du personnel, la centrifugation et l’implantation d’une torchère. La partie spécifique Systèmes d’information et numérique vaut 8 points et porte sur la mesure de température du digesteur, la transmission sur le bus de terrain et le traitement des relevés. Les deux parties sont indépendantes.

## Partie commune

La station de la Feyssine, mise en service en 2011, est étudiée avec son unité de méthanisation.

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

### Q1.1

#### Solution

Dans le DT1, les barres de DBO₅ entrante de 2006 à 2010 sont au-dessus de la charge nominale. **La station de Saint-Fons était saturée avant 2011.** La station de la Feyssine apporte une capacité de traitement supplémentaire et déleste Saint-Fons. Elle permet ainsi d’accompagner la croissance démographique et de respecter les exigences de traitement des eaux usées. Après sa mise en service en 2011, les barres de Saint-Fons passent sous la charge nominale sur la période présentée.

### Q1.2

#### Solution

| Exigence du DT2 | Caractéristique du terrain lue dans le DT3 |
| --- | --- |
| Accès pour les semi-remorques | Le site est proche du boulevard périphérique à deux fois deux voies. |
| Rejet des eaux traitées dans un cours d’eau | La station est en bordure du Rhône. |
| Collecte des effluents | Un collecteur d’égout passe à proximité. |
| Réduction des nuisances pour les riverains | La station est à l’écart des zones d’habitation figurées sur le plan, près des parcs naturels. |

**Le site répond aux quatre exigences d’implantation représentées.**

### Q1.3

#### Solution

La surface et l’investissement se calculent en multipliant la donnée unitaire du DT4 par la capacité de 300 000 équivalents-habitants. L’énergie se calcule avec la masse de DBO₅ éliminée, soit 17 100 kg.

| Case du DR1 | Calcul | Valeur à reporter |
| --- | --- | --- |
| Surface du filtre planté de roseaux | $10 \times 300\,000$ | **3 000 000 m²** |
| Énergie consommée par le traitement à boues activées | $3{,}2 \times 17\,100$ | **54 720 kW·h** |
| Investissement pour le biofiltre | $2\,142 \times 300\,000$ | **642,6 M€** |

Le dernier produit donne 642 600 000 € avant conversion en millions d’euros.

### Q1.4

#### Solution

Le filtre planté de roseaux exige 3 000 000 m², ce qui excède les 400 000 m² disponibles. Le traitement à boues activées et le biofiltre tiennent sur le terrain avec respectivement 318 000 m² et 75 000 m². Parmi les procédés qui tiennent sur le terrain, **les boues activées à aération prolongée** demandent le plus faible investissement (68,4 M€ contre 642,6 M€) et la plus faible consommation d’énergie (54 720 kW·h contre 76 950 kW·h).

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

### Q2.1

#### Solution

On suit les traits pleins du DT5 qui traversent la limite de chaque station.

| Type de STEU | Flux d’énergie entrants | Flux d’énergie sortants |
| --- | --- | --- |
| Type 1, sans digestion | **Énergie électrique** | **Aucun flux d’énergie sortant figuré** |
| Type 2, avec digestion | **Énergie électrique et gaz naturel du réseau GRDF** | **Énergie du biogaz réinjecté sur le réseau GRDF et énergie thermique perdue à la torchère en cas de surpression** |

Le biogaz utilisé pour chauffer le digesteur constitue un flux interne. Les boues évacuées sont représentées par un flux de matière.

### Q2.2

#### Solution

L’émission annuelle est le produit de l’énergie électrique consommée par le facteur d’émission.

$$I_{\mathrm{elec,1}} = 6\,160\,000 \times 0{,}1$$

On reporte **616 000 kg éq. CO₂/an** dans la colonne du type 1 à la ligne (1) du DR2.

### Q2.3

#### Solution

Le crédit d’émissions est le produit de l’énergie annuelle du biogaz réinjecté par le facteur donné. Il se retranche du bilan du type 2.

$$I_{\mathrm{biogaz,2}} = -5\,296\,000 \times 0{,}2$$

L’impact à la ligne (4) vaut **−1 059 200 kg éq. CO₂/an**. Dans le DR2, le signe moins est déjà imprimé, il faut donc inscrire **1 059 200** dans la case du type 2. L’énergie indiquée est de 5 296 000 kW·h/an et l’impact est nul pour le type 1.

### Q2.4

#### Solution

L’impact total est la somme algébrique des postes (1) à (5).

| Type de STEU | Somme des cinq postes | Total en kg éq. CO₂/an |
| --- | --- | ---: |
| Type 1 | $616\,000 + 0 + 89\,005 + 0 + 575\,600$ | **1 280 605** |
| Type 2 | $760\,000 + 1\,284\,700 + 9\,767 - 1\,059\,200 - 106\,000$ | **889 267** |

La digestion avec valorisation réduit le bilan du DR2 de **391 338 kg éq. CO₂/an**, soit environ **31 %** du total du type 1. La réinjection du biogaz et la valorisation des boues en combustible compensent une partie des émissions. Le transport des boues diminue également, avec 91 allers-retours contre 2 665.

La vente du biogaz après filtration peut procurer une recette à la station. Pour les riverains, la digestion réduit les nuisances olfactives.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

### Q3.1

#### Solution

Le masque 255.255.0.0 est un masque **/16**. Les 16 bits restants identifient l’hôte. En retranchant l’adresse du réseau et celle de diffusion, on obtient

$$\boxed{N_{\mathrm{h}} = 2^{16} - 2}$$

Le réseau peut donc contenir **65 534 hôtes**. On convertit séparément les quatre octets du DT6.

| Octet binaire | Somme des poids des bits à 1 | Valeur décimale |
| --- | --- | ---: |
| 10101100 | $128 + 32 + 8 + 4$ | 172 |
| 00010000 | $16$ | 16 |
| 00110010 | $32 + 16 + 2$ | 50 |
| 11001000 | $128 + 64 + 8$ | 200 |

L’adresse de la borne n°1 est **172.16.50.200**.

### Q3.2

#### Solution

**172.16.50.201** est une adresse possible pour la borne n°2, sous réserve qu’elle soit libre. Elle appartient au réseau 172.16.0.0/16 et se trouve dans la plage réservée aux bornes selon le DT6, de **172.16.50.0 à 172.16.50.255**. Elle est distincte de l’adresse de la borne n°1.

### Q3.3

#### Solution

La plage réservée offre **256 adresses** dans le réseau /16, ce qui permet d’adresser les **150 bornes** de l’installation. Les bornes sont déployées pour couvrir le site et transmettre en temps réel les données des détecteurs multigaz au réseau de supervision. **Le dispositif permet de détecter une exposition à des gaz nocifs et de donner l’alerte pour intervenir rapidement.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

### Q4.1

#### Solution

| Emplacement sur le DR3 | Nature du flux |
| --- | --- |
| Sortie du variateur vers le moteur | **Énergie électrique** |
| Sortie du moteur vers le multiplicateur à arbres parallèles | **Énergie mécanique de rotation** |
| Sortie du multiplicateur vers le bol et la vis conique, au niveau de la branche repérée vers la vis | **Énergie mécanique de rotation** |

Le variateur module l’alimentation électrique. Le moteur la convertit en énergie mécanique, que le multiplicateur transmet.

### Q4.2

#### Solution

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. Pour une fréquence $n$ en tours par minute,

$$\Omega_{\mathrm{bol}} = \frac{2\pi n}{60}$$

Avec 2 600 tr/min, on obtient

$$\boxed{\Omega_{\mathrm{bol}} \simeq 272\ \mathrm{rad\cdot s^{-1}}}$$

### Q4.3

#### Solution

Le DT7 modélise la masse des boues par le produit de leur masse volumique par le volume du bol. La force du modèle vaut

$$F_{\mathrm{cb}} = \rho_{\mathrm{boues}} V_{\mathrm{bol}} R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2$$

Avec la vitesse de 300 rad/s imposée pour cette question,

$$F_{\mathrm{cb}} = 1\,200 \times 1 \times 0{,}335 \times 300^2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{cb}} = 36\,180\ \mathrm{kN}}$$

### Q4.4

#### Solution

La force sur les boues vaut 36 180 kN, contre 30 200 kN pour l’eau. Elle est **environ 1,20 fois plus élevée**. Les boues, plus denses, se concentrent près de la paroi du bol où la vis les récupère. L’eau reste plus près de l’axe et est évacuée séparément. **La différence de masse volumique permet donc la séparation par centrifugation.**

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

### Q5.1

#### Solution

L’épaisseur de la paroi est de 0,010 m. Le diamètre intérieur vaut $D_{\mathrm{i}} = D - 2e$, soit **1,480 m**. Le volume d’inox est le produit de la hauteur par l’aire de la couronne.

$$V_{\text{fût}} = \frac{\pi H}{4}\left(D^2 - D_{\mathrm{i}}^2\right)$$

Pour une hauteur de 7 m et un diamètre extérieur de 1,500 m,

$$\boxed{V_{\text{fût}} \simeq 0{,}328\ \mathrm{m^3}}$$

### Q5.2

#### Solution

La masse du fût est obtenue avec la masse volumique de l’inox 316, soit 8 000 kg/m³.

$$m_{\text{fût}} = \rho_{\mathrm{inox}} V_{\text{fût}}$$

En conservant le volume non arrondi de la Q5.1 ($0{,}327668\ldots\ \mathrm{m^3}$), on obtient une masse d’environ **2 621 kg**. En supposant le poids du fût et des 1 250 kg d’équipements réparti uniformément sur les quatre cornières, la charge par cornière vaut

$$P_{\mathrm{c}} = \frac{(m_{\text{fût}} + m_{\text{équip.}})g}{4}$$

Avec $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ et le volume calculé à la question précédente,

$$\boxed{P_{\mathrm{c}} \simeq 9{,}49\ \mathrm{kN}}$$

### Q5.3

#### Solution

Sur le plan du DT8, la dalle mesure 4,00 m sur 2,50 m. En multipliant sa longueur par sa largeur, on trouve une aire $S$ de **10,0 m²**. Pour la dalle équipée de poids $P_{\mathrm{dalle}} = 200\,000\ \mathrm{N}$, la contrainte moyenne de compression du sol vaut

$$\sigma_{\mathrm{sol}} = \frac{P_{\mathrm{dalle}}}{S}$$

$$\sigma_{\mathrm{sol}} = 20\,000\ \mathrm{Pa}$$

La contrainte de **0,020 MPa** est inférieure à la valeur admissible de 0,10 MPa. **Le sol peut supporter la dalle équipée dans ce modèle.**

### Q5.4

#### Solution

La torchère permet de traiter les excédents de méthane en les brûlant. La combustion le transforme en dioxyde de carbone et en eau. Le dioxyde de carbone ayant un pouvoir de réchauffement plus faible que le méthane, cela limite l’impact climatique par rapport à son rejet direct. **La torchère est utile et son implantation est compatible avec la résistance du sol sous la dalle existante.**

Il reste à vérifier que la dalle elle-même peut supporter les **9,49 kN par cornière** calculés en Q5.2. Le sujet donne la contrainte admissible du sol, mais aucune charge admissible pour la dalle au droit des appuis.

## Partie enseignement spécifique — Systèmes d’information et numérique

La stabilité de la température du digesteur contribue à la stabilité de sa production de biogaz.

## Partie A — Comment maîtriser la température au sein du digesteur pour garantir son bon fonctionnement ?

### QA.1

#### Solution

Dans le DRS1, les trois blocs fonctionnels se lisent de gauche à droite.

| Bloc | Fonction à inscrire |
| --- | --- |
| Sonde PT100 | **Acquérir** la température avec une sonde dont la résistance varie |
| Pont de Wheatstone, amplificateur, filtre et CAN | **Traiter** le signal issu de la sonde en le conditionnant et en le numérisant |
| Traitement, liaison PROFIBUS-PA et afficheur | **Communiquer** la mesure à la supervision et à l’opérateur |

| Repère | Nature de l’information |
| --- | --- |
| F1 | **Grandeur physique** de température du digesteur |
| F2 | **Résistance électrique variable**, grandeur analogique en sortie de sonde |
| F3 | **Tension analogique** conditionnée à l’entrée du CAN |
| F4 | **Information numérique** en sortie du CAN |

### QA.2

#### Solution

Les bornes de F2 se lisent sur la caractéristique de la PT100 aux températures extrêmes. Le CAN donne $2^{15}$ codes distincts, dont le premier est zéro.

| Flux | Minimum | Maximum | Unité |
| --- | ---: | ---: | --- |
| F1 | −50 | 400 | °C |
| F2 | ≈ 80 | ≈ 255 | Ω |
| F3 | 0 | 5 | V |
| F4 | 0 | 32 767 | Sans unité |

### QA.3

#### Solution

**Amplification, entrée n°3 et sortie n°1.** Le relevé n°3 est de l’ordre de quelques millivolts. Le relevé n°1 atteint quelques volts et présente la même évolution avec des fluctuations rapides encore visibles.

**Filtre passe-bas.** Entre le relevé n°1 et le n°2, la variation lente de tension est conservée et les fluctuations rapides sont atténuées.

### QA.4

#### Solution

Le DTS2 répartit l’étendue de 5 V entre le code zéro et le code $2^{15}-1$. Pour un CAN de $N$ bits, le quantum en tension s’écrit

$$q = \frac{\mathrm{EM}_{\mathrm{CAN}}}{2^N - 1}$$

Avec 5 000 mV d’étendue et 15 bits,

$$\boxed{q \simeq 0{,}153\ \mathrm{mV}}$$

### QA.5

#### Solution

Le conditionnement associe à l’étendue de température $\Delta T$ de 450 °C une étendue en tension de 5 V. La résolution en température vaut

$$R = q \frac{\Delta T}{\mathrm{EM}_{\mathrm{CAN}}}$$

Avec le quantum imposé de 0,16 mV, soit 0,00016 V,

$$R = 0{,}00016 \times \frac{450}{5}\ {}^\circ\mathrm{C}$$

$$\boxed{R = 0{,}0144\ {}^\circ\mathrm{C}}$$

### QA.6

#### Solution

Le DTS4 demande une résolution de 0,02 °C et un temps de réponse à 90 % inférieur à 30 s. La résolution calculée est de **0,0144 °C**, plus fine que celle exigée. Le temps de réponse donné par le DTS1 est de **21 s**, ce qui respecte également le seuil. La gamme de −50 °C à 400 °C couvre la plage de fonctionnement de 35 °C à 37 °C. **La chaîne de mesure satisfait les exigences étudiées.**

## Partie B — Comment garantir la transmission des informations et la sécurité du site ?

### QB.1

#### Solution

L’exigence 5.3.3 du DTS4 fixe un débit **strictement supérieur à 10 kbit/s**. Le PROFIBUS-PA est compatible **ATEX zone 0 (II 1G)**. Selon le DTS5, ses **31,2 kbit/s** dépassent le seuil et ses **1 900 m** de portée maximale couvrent les 200 m requis. HART est également compatible avec la zone 0 dans le tableau, mais son débit de 3,6 kbit/s est insuffisant. **Le choix du PROFIBUS-PA satisfait les trois critères.**

### QB.2

#### Solution

Dans la décomposition $89 = 64 + 16 + 8 + 1$, seuls ces quatre poids sont actifs. L’adresse écrite sur sept bits, du bit de poids fort au bit de poids faible, est **1011001**.

| Poids du DIP dans le DRS4 | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Position | ON | OFF | OFF | ON | ON | OFF | ON |

On grise la moitié basse de **SW–HW** pour sélectionner **HW**, et la moitié haute de **ADDR ACTIVE** pour sélectionner **ON**.

### QB.3

#### Solution

La durée d’un bit est l’inverse du débit $D_{\mathrm{b}}$ fixé à 31 250 bit/s dans le DTS6.

$$t_{\mathrm{bit}} = \frac{1}{D_{\mathrm{b}}}$$

$$\boxed{t_{\mathrm{bit}} = 32\ \mathrm{\mu s}}$$

Chaque octet demande **11 bits** sur le bus, avec un bit de début, huit bits de données, un bit de parité et un bit d’arrêt. La durée pour 14 octets, soit 154 bits, vaut

$$t_{\mathrm{trame}} = 14 \times 11 \times t_{\mathrm{bit}}$$

$$\boxed{t_{\mathrm{trame}} = 4{,}928\ \mathrm{ms}}$$

### QB.4

#### Solution

Le capteur émet la réponse. Le champ SA, troisième octet de la trame, porte donc **0x59**. Cet octet s’écrit **01011001** en binaire usuel. Il contient quatre bits à 1, donc le bit de parité paire vaut 0. Pour compléter le DRS5, on place les valeurs dans l’ordre temporel suivant.

| Début | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Parité | Arrêt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

### QB.5

#### Solution

Le DTS7 situe le PDU aux octets 5 à 12. On lit ces octets dans le sens de la flèche sur le DRS5, puis on les traduit avec le DTS8.

| Octet hexadécimal | 30 | 33 | 36 | 2C | 31 | 34 | B0 | 43 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Caractère | 0 | 3 | 6 | , | 1 | 4 | ° | C |

La chaîne est **036,14°C**. La température renvoyée vaut donc **36,14 °C**.

### QB.6

#### Solution

**Le PROFIBUS-PA convient pour transmettre les mesures du digesteur.** Il répond aux exigences de compatibilité ATEX zone 0, de portée et de débit. La transmission de la trame de 14 octets prend environ 4,93 ms, une durée très courte à l’échelle des relevés effectués toutes les 10 s. L’adressage identifie la source et le destinataire et le PDU restitue la mesure de température.

## Partie C — Comment le traitement des informations délivrées par les capteurs permet d’optimiser la surveillance ?

### QC.1

#### Solution

| Ligne du DRS6 | Instruction | Messages correspondants du DTS9 |
| --- | --- | --- |
| 12 | Initialisation de la liste des alarmes | **1** |
| 134 | `read_data_digesteur()` | **2, 3 et 4** — requête de lecture, retour des relevés, calcul des variations |
| 135 | `check_alarms()` | **5, 6, 7 et 8** — tests des seuils et mise à jour des quatre indicateurs |
| 136 | `write_data_alarmes_digesteur()` | **9** — écriture dans la table des alarmes |

### QC.2

#### Solution

`alarm_Tinf` est le deuxième élément de `alarmes`, donc son indice est 1. La première ligne est déjà fournie dans le DRS7. Dans `check_alarms()`, on complète le test ainsi.

```python
if T < T_sinf:
    alarmes[1] = 1
else:
    alarmes[1] = 0
```

Le seuil bas vaut 35,1 °C. À l’égalité avec le seuil, l’indicateur vaut 0.

### QC.3

#### Solution

En 30 jours, pour un relevé toutes les 5 minutes, le nombre de relevés par capteur vaut

$$n = \frac{30 \times 24 \times 60}{5}$$

On trouve **8 640 relevés par capteur**. Pour $N = 320$ capteurs et une taille $s = 10$ octets par relevé, le volume de données est

$$V = Nns$$

$$V = 27\,648\,000\ \text{octets}$$

Avec un mégaoctet égal à un million d’octets, il faut **27,648 Mo**, soit environ **28 Mo** pour les relevés.

### QC.4

#### Solution

La supervision recueille la température, la hauteur des boues et la pression toutes les 10 s. Chaque minute, le script vérifie le seuil bas de 35,1 °C et le seuil haut de 36,9 °C. Il signale aussi les variations absolues qui dépassent 0,2 °C sur 5 min ou 0,8 °C sur 1 h. La base conserve les relevés du site sur 30 jours avant archivage externe, avec un besoin d’environ 28 Mo pour les données calculées. **L’installation assure le suivi des paramètres et le signalement des écarts prévus par le script.**

## Bilan

La station de la Feyssine déleste Saint-Fons. Dans la comparaison du DR2, la digestion et la valorisation des boues abaissent le bilan annuel d’émissions d’environ 31 %. La centrifugation sépare les boues et l’eau, et le sol supporte la dalle équipée de la torchère au regard du critère de compression.

La chaîne PT100–CAN atteint la résolution et le temps de réponse exigés. Le bus PROFIBUS-PA transmet les mesures en zone ATEX 0, puis la supervision exploite les relevés pour suivre le procédé et calculer les états des alarmes.
