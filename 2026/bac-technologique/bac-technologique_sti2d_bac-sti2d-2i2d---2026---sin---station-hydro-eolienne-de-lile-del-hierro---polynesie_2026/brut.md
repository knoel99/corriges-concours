# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb85415fcc37bd037101af40239cb2b9c3d19d94#diff-1a986a811e24de0b0bf84e3efa98da32704c5cb2397aca93476cf80c0cde2dbc) |

## Présentation du sujet

L’épreuve dure 3 h 30. La partie commune (14 points, 2 h 30 indicatives) étudie la station hydro-éolienne d’El Hierro, son bilan énergétique et environnemental, l’apport éventuel du stockage dans les véhicules électriques et la supervision des éoliennes. La partie spécifique SIN (6 points, 1 heure indicative) porte sur l’anémomètre ultrasonique et les liaisons série de l’éolienne. Les deux parties sont indépendantes et se rendent sur des copies séparées avec les documents réponses.

## Partie commune (14 points)

**Station hydro-éolienne de l’île d’El Hierro**

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1

#### Solution

D’après le diagramme des exigences DT1, l’exploitation de la station répond aux trois piliers suivants.

| Pilier | Exigence et argument |
|---|---|
| Environnemental | **Id 1.1** — diminuer les émissions de CO₂ liées à la production d’électricité. |
| Sociétal | **Id 1.2** — assurer l’autonomie en eau douce en la rendant disponible en altitude pour l’irrigation des terres agricoles. |
| Économique | **Id 1.4** — réduire les coûts liés au transport du diesel jusqu’à l’île. |

### Q1.2

#### Solution

Le DT2 donne une capacité prévue de **556 000 m³** pour le réservoir supérieur. L’exigence 1.2.1 du DT1 fixe le besoin annuel d’eau douce pour l’agriculture à **350 000 m³**. La capacité prévue dépasse ce besoin de **206 000 m³**.

### Q1.3

#### Solution

Le DT3 donne une longueur de 264,19 m et une largeur de 113,78 m. Avec une profondeur constante $e$ de 12 m, le modèle rectangulaire donne

$$
V_{\mathrm{Sup}} = L\,\ell\,e
$$

$$
V_{\mathrm{Sup}} = (264{,}19\times113{,}78\times12)\,\mathrm{m^3}
$$

$$
\boxed{V_{\mathrm{Sup}}\approx3{,}61\times10^5\,\mathrm{m^3}}
$$

Le volume estimé dépasse de près de 11 000 m³ les 350 000 m³ demandés. **L’exigence 1.2.1 est satisfaite avec le modèle proposé.**

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

### Q2.1

#### Solution

DR1 complété dans l’ordre du turbinage.

| Fonction | Constituant | Énergie en sortie du constituant |
|---|---|---|
| Stocker / alimenter | **Réservoir supérieur** | **Potentielle** |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | Électrique vers l’île |

### Q2.2

#### Solution

Le DT2 donne 714 m pour le réservoir supérieur et 54 m pour le réservoir inférieur. La hauteur de chute est la différence des altitudes.

$$
h = z_{\mathrm{sup}}-z_{\mathrm{inf}}
$$

$$
\boxed{h = 660\,\mathrm{m}}
$$

Le plus petit réservoir est celui du bas, de volume $V_{\mathrm{inf}}$ égal à 150 000 m³. La masse d’eau turbinable vaut $\rho V_{\mathrm{inf}}$.

$$
W_{\mathrm{pmax}} = \rho V_{\mathrm{inf}} g h
$$

L’application numérique donne $9{,}7119\times10^{11}\,\mathrm{J}$. Un mégawattheure correspond à $3{,}6\times10^9\,\mathrm{J}$.

$$
\boxed{W_{\mathrm{pmax}}\approx269{,}8\,\mathrm{MWh}}
$$

### Q2.3

#### Solution

Le rendement du turbinage est le rapport de l’énergie électrique produite à l’énergie potentielle utilisée.

$$
W_{\mathrm{emax}}=\eta W_{\mathrm{pmax}}
$$

$$
W_{\mathrm{emax}}\approx(0{,}85\times269{,}775)\,\mathrm{MWh}
$$

$$
\boxed{W_{\mathrm{emax}}\approx229{,}3\,\mathrm{MWh}}
$$

### Q2.4

#### Solution

Sur une année de 365 jours, on divise l’énergie annuelle consommée par le nombre de jours $N_{\mathrm{j}}$.

$$
W_{\mathrm{jour}}=\frac{W_{\mathrm{an}}}{N_{\mathrm{j}}}
$$

$$
W_{\mathrm{jour}}=\frac{42\,000\,\mathrm{MWh}}{365}
$$

$$
\boxed{W_{\mathrm{jour}}\approx115\,\mathrm{MWh}}
$$

Les 230 MWh retenus pour la suite représentent **environ deux jours de consommation moyenne**.

### Q2.5

#### Solution

Le DT2 indique quatre turbines Pelton d’une puissance unitaire de 2,83 MW.

$$
P_{\mathrm{max}}=nP_{\mathrm{unitaire}}
$$

$$
\boxed{P_{\mathrm{max}}=11{,}32\,\mathrm{MW}}
$$

Cette puissance dépasse les 7,5 MW demandés en pointe. **La STEP peut satisfaire les appels de puissance en turbinage tant que la réserve d’eau le permet.**

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1

#### Solution

On relève les points d’ordonnée maximale et minimale du DT4 pour chaque année.

| Année | Production maximale | Production minimale |
|---|---|---|
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

### Q3.2

#### Solution

Dans le bilan du DT5, la production renouvelable est comptée dans la colonne éolienne. La part en pourcentage est

$$
p_{\mathrm{ENR}}=100\,\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}
$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable (%) |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | **80,26** |
| Décembre 2024 | 4 560 | 1 921 | **42,13** |
| Année 2024 | 63 677 | 31 845 | **50,01** |

Le seuil de 80 % est atteint en juillet. Le résultat de décembre suffit à établir que **l’exigence 1.3.1 n’est pas satisfaite sur l’année**.

### Q3.3

#### Solution

Le DT6 donne **956 g éq. CO₂ par kWh pour le diesel** et **13 g éq. CO₂ par kWh pour l’éolien**. En notant $I_{\mathrm{D}}$ et $I_{\mathrm{E}}$ les intensités en g éq. CO₂ par kWh, on utilise les productions du DT5, exprimées en kWh, pour calculer une masse en grammes.

$$
M_{2024}=W_{\mathrm{D}} I_{\mathrm{D}} + W_{\mathrm{E}} I_{\mathrm{E}}
$$

$$
M_{2024}=(31\,832\,000\times956 + 31\,845\,000\times13)\,\mathrm{g}
$$

$$
\boxed{M_{2024}\approx30\,845\,\mathrm{t}}
$$

### Q3.4

#### Solution

Le scénario tout diesel fournit la même production totale de 63 677 MWh. Sa masse émise est

$$
M_{\mathrm{diesel}}=W_{\mathrm{total}} I_{\mathrm{D}}
$$

$$
M_{\mathrm{diesel}}=(63\,677\,000\times956)\,\mathrm{g}
$$

$$
M_{\mathrm{diesel}}\approx60\,875\,\mathrm{t}
$$

Le gain en équivalent CO₂ s’obtient par différence.

$$
\Delta M=M_{\mathrm{diesel}}-M_{2024}
$$

$$
\boxed{\Delta M\approx30\,030\,\mathrm{t}}
$$

Ce gain dépasse les 17 500 t exigées dans le DT1. **L’exigence 1.1.1 est satisfaite.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1

#### Solution

L’angle de la pente de 5 % est

$$
\alpha = \arctan\!\left(\frac{5}{100}\right)
$$

$$
\alpha\approx2{,}86^\circ
$$

La valeur de la composante du poids qui s’oppose à la montée vaut

$$
P_x=mg\sin\alpha
$$

$$
\boxed{P_x\approx735\,\mathrm{N}}
$$

À vitesse constante, la force motrice compense cette composante, le roulement (178 N) et la traînée (55,5 N), d’après le DT7.

$$
F_{\mathrm{motrice}}=F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x
$$

$$
\boxed{F_{\mathrm{motrice}}\approx968\,\mathrm{N}}
$$

### Q4.2

#### Solution

On retient désormais la force de 1 000 N fixée par l’énoncé. La vitesse de 40 km/h correspond à environ 11,11 m/s.

$$
P=Fv
$$

$$
\boxed{P\approx11{,}1\,\mathrm{kW}}
$$

Avec un rendement global $\eta$ de 0,80, la puissance à fournir électriquement vaut

$$
P_{\mathrm{e}}=\frac{P}{\eta}
$$

$$
\boxed{P_{\mathrm{e}}\approx13{,}9\,\mathrm{kW}}
$$

### Q4.3

#### Solution

Au trajet aller, $P_{\mathrm{e,aller}}$ vaut 14 kW et $t_{\mathrm{aller}}$ vaut $25/60$ d’heure.

$$
W_{\mathrm{aller}}=P_{\mathrm{e,aller}}\,t_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{aller}}\approx5{,}83\,\mathrm{kWh}}
$$

Le retour consomme 65 % de l’énergie de l’aller.

$$
W_{\mathrm{retour}}=(1-0{,}35)\,W_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{retour}}\approx3{,}79\,\mathrm{kWh}}
$$

La profondeur de décharge maximale autorise à prélever 80 % de la capacité nominale de 41 kWh. Les deux trajets sont déjà compris dans ce prélèvement.

$$
W_{\mathrm{rest}}=0{,}80\,W_{\mathrm{batterie}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}
$$

$$
\boxed{W_{\mathrm{rest}}\approx23{,}2\,\mathrm{kWh}}
$$

### Q4.4

#### Solution

Deux jours correspondent à 48 h et la puissance moyenne est de 5 200 kW.

$$
W_{\mathrm{supp}}=P_{\mathrm{moy}}\,\Delta t
$$

$$
\boxed{W_{\mathrm{supp}}=249\,600\,\mathrm{kWh}}
$$

On retient 23 kWh restituables par voiture. Il faut arrondir le quotient à l’entier supérieur pour disposer d’assez d’énergie.

$$
N_{\min}=\left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{voiture}}}\right\rceil
$$

$$
\boxed{N_{\min}=10\,853}
$$

Il faudrait **au moins 10 853 voitures disponibles et raccordées**, soit près d’une voiture par habitant pour 11 000 habitants. La technologie peut apporter du stockage, mais atteindre les deux jours supplémentaires avec ce seul moyen paraît peu réaliste à cette échelle.

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1

#### Solution

Le DT8 indique l’adresse **`172.16.32.25/20`** pour l’interface de l’éolienne 5 reliée au réseau exploitant.

### Q5.2

#### Solution

Le préfixe /20 du DT8 fixe 20 bits du masque à 1. En binaire, il s’écrit `11111111.11111111.11110000.00000000`, soit **`255.255.240.0`**. Il laisse 12 bits d’hôte. Avec 11 bits, on obtiendrait 2 046 adresses utilisables, en deçà des 2 500 machines du DT1. Les 12 bits permettent ce dimensionnement.

Le sous-réseau commence à `172.16.32.0`. Les quatre bits d’hôte du troisième octet font varier celui-ci de 32 à 47.

| Adresse demandée | IPv4 |
|---|---|
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion (Broadcast) | **`172.16.47.255`** |

### Q5.3

#### Solution

Pour $b$ bits d’hôte, on exclut l’adresse de réseau et celle de diffusion des $2^b$ combinaisons.

$$
N_{\max}=2^b-2
$$

$$
\boxed{N_{\max}=4\,094}
$$

Le sous-réseau peut accueillir jusqu’à **4 094 machines**, ce qui couvre les 2 500 machines prévues par l’exigence 1.5.1.

### Q5.4

#### Solution

Chaque bit actif apporte le poids de sa position dans l’octet.

$$
(01100111)_2=2^6+2^5+2^2+2^1+2^0
$$

$$
\boxed{(01100111)_2=(103)_{10}}
$$

La droite DT9 passe par l’origine et associe la valeur 200 à 100 °C. Si $n$ désigne la valeur de l’octet, la température est donc

$$
T(n)=\frac{100}{200}\,n\,{}^\circ\mathrm{C}
$$

$$
\boxed{T(103)=51{,}5\,{}^\circ\mathrm{C}}
$$

La température est inférieure au seuil de 80 °C. **Aucune alerte d’échauffement n’est déclenchée à cet instant.**

## Partie spécifique (6 points)

**Systèmes d’information et numérique — Système d’information du parc éolien**

## Partie A — Comment acquérir et traiter la vitesse et la direction du vent ?

### QA.1

#### Solution

L’anémomètre ultrasonique du DTS1 mesure **la vitesse et la direction deux fois par seconde**. Il calcule localement les grandeurs utiles, dont les moyennes sur 2 et 10 minutes et les maxima, puis transmet ses données via **CIBus**. Il assure ainsi acquisition, traitement et communication pour la supervision. Son réchauffage permet aussi l’utilisation en conditions de givrage.

### QA.2

#### Solution

Pour chaque axe, on convertit les durées de microsecondes en secondes et on applique la formule du DTS1 avec la distance $L$ de 0,20 m.

$$
V=\frac{L}{2}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)
$$

| Axe du DRS1 | $T_1$ (µs) | $T_2$ (µs) | Composante (m/s) |
|---|---:|---:|---:|
| N–S | 576,53 | 600,42 | **6,90** |
| E–W | 568,26 | 609,66 | **11,95** |

Les résultats positifs correspondent aux sens des parcours $T_1$, du nord vers le sud et de l’est vers l’ouest.

### QA.3

#### Solution

Sur le DRS1, depuis le centre $O$, tracer $\vec V_{\mathrm{NS}}$ sur **7 graduations vers le sud** et $\vec V_{\mathrm{EW}}$ sur **12 graduations vers l’ouest**. La résultante $\vec V_{\mathrm r}$ est la diagonale issue de $O$ du rectangle construit sur ces deux vecteurs. Avec l’est en abscisse positive et le nord en ordonnée positive, la diagonale aboutit au point **$(-12\,;\,-7)$**.

```text
                             N
                             │             ·
                             │  θ      ·
                             │      ·
     12 m/s                  │  ·
W    ◄───────────────────────O────────────── E
     ┆                    ╱  │
     ┆                ╱      │
     ┆             ╱         │
     ┆         ╱             │
     ┆      ╱                │
     ┆  ╱                    │
   R ↙┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄▼ 7 m/s
                             S
```

### QA.4

#### Solution

Les axes sont perpendiculaires. On utilise les valeurs calculées à la Q A.2 avant l’arrondi graphique.

$$
V_{\mathrm r}=\sqrt{V_{\mathrm{NS}}^2+V_{\mathrm{EW}}^2}
$$

$$
\boxed{V_{\mathrm r}\approx13{,}80\,\mathrm{m/s}}
$$

Pour exprimer la vitesse en km/h, on multiplie sa valeur en m/s par 3,6.

$$
\boxed{V_{\mathrm r}\approx49{,}7\,\mathrm{km/h}}
$$

La direction du vent désigne sa provenance. Ici, on prolonge la résultante en sens inverse dans le quadrant nord-est et on mesure l’angle depuis le nord vers l’est.

$$
\theta=\arctan\!\left(\frac{V_{\mathrm{EW}}}{V_{\mathrm{NS}}}\right)
$$

$$
\boxed{\theta\approx60{,}0^\circ}
$$

Sur le DRS1, inscrire **60° depuis le nord, côté est**, pour le vent venant du nord-est. La flèche de la vitesse pointe vers le sud-ouest, d’azimut 240°.

### QA.5

#### Solution

Le DTS3 définit `DDVV3` comme le champ du vent moyen sur les deux dernières minutes. Dans la trame de la page 19, c’est le troisième champ de vent après `VSS`, donc **`31128`**. Le préfixe `31` compte des dizaines de degrés et le suffixe `128` des dixièmes de m/s.

**Direction moyenne de 310° et vitesse moyenne de 12,8 m/s.**

### QA.6

#### Solution

Pseudo-code du DRS2 complété pour le cas étudié. Les fonctions de lecture fournies mesurent les durées en microsecondes. La conversion du résultat de `arctan` en degrés utilise la constante `pi`.

```text
FONCTION Calcul
    distance ← 0.2
    V : réel
    D : réel

    T_NS_aller ← lireTempsNordSud()
    T_NS_retour ← lireTempsSudNord()
    T_EW_aller ← lireTempsEstOuest()
    T_EW_retour ← lireTempsOuestEst()

    T1 ← T_NS_aller / 1000000
    T2 ← T_NS_retour / 1000000
    T3 ← T_EW_aller / 1000000
    T4 ← T_EW_retour / 1000000

    V_NS ← ((distance / T1) - (distance / T2)) / 2
    V_EW ← ((distance / T3) - (distance / T4)) / 2

    V ← racine(V_NS^2 + V_EW^2)
    D ← arctan(V_EW / V_NS) * 180 / pi
FIN FONCTION
```

### QA.7

#### Solution

Le DRS3 reçoit la vitesse et la direction sous forme de champs textuels `SPD:` et `DIR:`. Les deux liaisons sont réglées à 9 600 bauds. Le programme complété extrait les deux champs et les affiche sur le moniteur série.

```cpp
#include <SoftwareSerial.h>

SoftwareSerial capteurSerial(10, 11);

void setup() {
    Serial.begin(9600);
    capteurSerial.begin(9600);
    Serial.println("Demarrage du capteur de vent...");
}

void loop() {
    if (capteurSerial.available()) {
        String trame = capteurSerial.readStringUntil('\n');
        int indexSPD = trame.indexOf("SPD:");
        int indexDIR = trame.indexOf("DIR:");

        String vitesse = trame.substring(indexSPD + 4, indexDIR - 1);
        String direction = trame.substring(indexDIR + 4);

        Serial.print("Vitesse : ");
        Serial.print(vitesse);
        Serial.println(" m/s");
        Serial.print("Direction : ");
        Serial.print(direction);
        Serial.println("°");
    }

    delay(1000);
}
```

## Partie B — Comment assurer la communication des données dans une éolienne ?

### QB.1

#### Solution

D’après le classement du DTS2, **Modbus relève de la couche 7 du modèle OSI, Application**. Il définit les échanges de requêtes et de réponses. RTU désigne le mode de transmission des trames sur la liaison série.

### QB.2

#### Solution

Le DRS4 distingue deux lignes. On compare leurs nombres d’équipements à la capacité en récepteurs par ligne du DTS5.

| Liaison vers le PC104 Top Control Panel | Choix selon le DTS5 |
|---|---|
| Nacelle (12 accéléromètres et 1 microphone) | **RS-485**. Il y a 13 équipements. La RS-422 admet 10 récepteurs et la RS-485 en admet 32. |
| Tour (5 accéléromètres) | **RS-422** suffit pour cinq récepteurs selon le tableau, qui en autorise dix. La **RS-485** a aussi une capacité suffisante. |

En pratique, pour des échanges Modbus RTU où plusieurs esclaves répondent sur une même paire, **RS-485 convient aux deux bus**.

### QB.3

#### Solution

Si l’on suit le repère « RS485 » de la liaison vers le nez (p. 20), on retient **le module PCM-3680**. Son interface PC/104 convient au calculateur et la rubrique « Ordering Information » du DTS6 lui attribue **quatre ports RS-422/485** pour les trois liaisons. La PCM-3680I est la variante PCI-104 à deux ports CAN isolés.

Ce choix reste conditionnel. La ligne « Ports » de la même colonne du DTS6 indique seulement deux ports. De plus, le schéma désigne aussi la liaison vers le nez comme un bus CAN. Un port RS-485 seul ne permet pas de communiquer en CAN natif. Le DTS6 ne confirme donc pas qu’une seule carte puisse gérer les deux liaisons Modbus et une liaison CAN native.

### QB.4

#### Solution

Le DTS2 place le **CAN-Bus dans la couche 2 du modèle OSI, Liaison de données**. Cette couche gère notamment les trames et l’accès au bus.

### QB.5

#### Solution

On renseigne les trois lignes du DRS5.

| Liaison | Type de communication | Justification |
|---|---|---|
| PC104 Top Control Panel et capteurs de la nacelle (Modbus RTU) | **Hiérarchique** | Le calculateur maître interroge les esclaves. |
| PC104 Top Control Panel et accéléromètres de la tour (Modbus RTU) | **Hiérarchique** | Le calculateur maître initie les échanges avec les cinq capteurs. |
| PC104 Top Control Panel et PC104 Hub (CAN-Bus) | **Distribuée** | Les deux calculateurs peuvent prendre l’initiative d’émettre sur le bus multi-maître. |

## Bilan

La STEP peut fournir **11,32 MW** et restituer **environ 229 MWh** sur sa réserve. La production de l’année 2024 atteint **50,01 % de renouvelables** et évite **environ 30 030 t équivalent CO₂** par rapport au scénario tout diesel. L’apport V2G de deux jours demanderait **10 853 véhicules**. Le réseau exploitant dispose de **4 094 adresses utilisables**. La partie SIN combine la mesure ultrasonique du vent, l’exploitation de trames et le choix de liaisons adaptées aux équipements de l’éolienne.
