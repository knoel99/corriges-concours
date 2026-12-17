# Bac technologique STI2D — Corrigé Bac STI2D-2I2D - 2026 - SIN - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/625c5fc22267dd6a3f4d0a5f910437c118f6286c#diff-247ed2a2fa9a6412a7f305fc58d6b36813042dbe14e0516e0abc32a93c661852) |

## Présentation du sujet

À El Hierro, les éoliennes alimentent le réseau et, en cas d’excédent, les pompes qui remontent l’eau dans un réservoir. Lorsque le vent faiblit, la station de transfert d’énergie par pompage (STEP) restitue de l’électricité en turbinant cette eau.

L’épreuve de 3 h 30 comprend **20 questions communes** sur les réservoirs, la production d’électricité, le bilan carbone, les batteries des véhicules et la supervision, puis **12 questions de spécialité SIN** sur la mesure du vent et les échanges de données dans une éolienne.

## Partie commune (14 points) — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1
#### Solution

Les exigences du DT1 couvrent les trois piliers du développement durable.

| Pilier | Exigence | Apport de la station |
|---|---|---|
| Environnemental | **1.1** ou **1.3** | Réduire les émissions de CO₂ (1.1) en développant les énergies renouvelables (1.3). |
| Sociétal | **1.2** | Mettre de l’eau douce à la disposition des agriculteurs en altitude pour irriguer les cultures. |
| Économique | **1.4** | Diminuer les dépenses de transport du diesel vers l’île. |

### Q1.2
#### Solution

Le DT2 prévoit **556 000 m³** pour le réservoir supérieur. Les besoins annuels d’irrigation s’élèvent à 350 000 m³ (exigence 1.2.1). La capacité prévue dépasse donc le besoin de **206 000 m³**.

### Q1.3
#### Solution

Pour un réservoir de base rectangulaire et de profondeur constante $p$, le volume vaut $V_{\mathrm{sup}}=L\ell p$. Avec les dimensions du DT3, on obtient

$$264{,}19\times113{,}78\times12\simeq\boxed{360\,714\ \mathrm{m^3}}$$

La marge est encore d’environ **10 714 m³**. Dans ce modèle, **l’exigence 1.2.1 reste satisfaite**.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

### Q2.1
#### Solution

**DR1 — Chaîne d’énergie en turbinage**, dans le sens de circulation de l’énergie.

| Fonction | Constituant | Énergie transmise au bloc suivant |
|---|---|---|
| Stocker / Alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Fin de la chaîne du DR1 |

### Q2.2
#### Solution

La hauteur de chute est la différence d’altitude entre les surfaces des deux réservoirs du DT2.

$$h=z_{\mathrm{sup}}-z_{\mathrm{inf}}$$

$$714-54=\boxed{660\ \mathrm{m}}$$

Le réservoir inférieur limite le volume transférable à 150 000 m³. La masse d’eau $m=\rho V$ vaut donc $1{,}50\times10^8\ \mathrm{kg}$. L’énergie potentielle disponible est $W_{p,\max}=mgh$.

$$1{,}50\times10^8\times9{,}81\times660=9{,}7119\times10^{11}\ \mathrm{J}$$

Un mégawattheure vaut $3{,}6\times10^9\ \mathrm{J}$. Ainsi,

$$\frac{9{,}7119\times10^{11}}{3{,}6\times10^9}=\boxed{269{,}775\ \mathrm{MWh}}$$

### Q2.3
#### Solution

Le rendement de turbinage donne $W_{e,\max}=\eta W_{p,\max}$.

$$0{,}85\times269{,}775\simeq\boxed{229{,}3\ \mathrm{MWh}}$$

### Q2.4
#### Solution

Sur une année de 365 jours, la consommation journalière moyenne vaut $E_j=E_{\mathrm{an}}/365$. Les 42 GWh annuels représentent 42 000 MWh.

$$E_j=\frac{42\,000}{365}\ \mathrm{MWh}$$

L’île consomme donc environ **115 MWh par jour**. Avec la réserve de 230 MWh fixée par l’énoncé, le nombre de jours couverts est $n=W_{e,\max}/E_j$.

$$\frac{230}{42\,000/365}\simeq\boxed{2{,}00\ \text{jours}}$$

### Q2.5
#### Solution

La puissance maximale est le produit du nombre de turbines par leur puissance unitaire. Le DT2 indique quatre turbines Pelton de 2,83 MW chacune.

$$P_{\max}=4\times2{,}83\ \mathrm{MW}$$

La STEP peut délivrer **11,32 MW**, soit 3,82 MW de plus que la pointe de 7,5 MW. **Elle peut couvrir les appels de puissance** tant qu’il reste de l’eau à turbiner.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1
#### Solution

Sur les deux années du DT4, la production éolienne est **maximale en août 2024** et **minimale en novembre 2024**. Le DT5 donne respectivement **5 371 MWh** et **367 MWh**. Pour la seule année 2023, le maximum se situe en **août** et le minimum en **octobre**.

### Q3.2
#### Solution

Le DT5 répartit la production entre le diesel et l’éolien. La part renouvelable, en pourcentage, vaut donc

$$r=100\,\frac{E_{\text{éolien}}}{E_{\text{totale}}}$$

**DR2 — Part des énergies renouvelables dans la production électrique**

| Période | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | **80,3 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,1 %** |
| Année 2024 | 63 677 | 31 845 | **50,0 %** |

Le seuil de 80 % est atteint en juillet. La part de décembre et le bilan annuel montrent que **l’exigence 1.3.1 de 80 % tout au long de l’année n’est pas respectée**.

### Q3.3
#### Solution

Le DT6 donne **956 g de CO₂e par kWh pour le diesel** et **13 g de CO₂e par kWh pour l’éolien**. Avec $E$ en MWh et l’intensité carbone $I$ en g de CO₂e par kWh, la masse en tonnes vaut

$$m=\frac{E\times10^3\times I}{10^6}$$

| Filière | Production en 2024 (MWh) | Calcul en tonnes de CO₂e | Émissions (t de CO₂e) |
|---|---:|---:|---:|
| Diesel | 31 832 | $31\,832\times956/1\,000$ | 30 431,392 |
| Éolien | 31 845 | $31\,845\times13/1\,000$ | 413,985 |

La somme des deux contributions atteint 30 845,377 t, soit **environ 30 845 t de CO₂e en 2024**.

### Q3.4
#### Solution

À production totale identique, la masse émise avec le seul diesel serait $m_{\text{tout diesel}}=E_{\text{totale}}I_{\text{diesel}}/1\,000$ dans les unités précédentes.

$$\frac{63\,677\times956}{1\,000}=60\,875{,}212\ \mathrm{t\ de\ CO_2e}$$

Le gain est la différence entre cette masse et les émissions de 2024.

$$60\,875{,}212-30\,845{,}377=30\,029{,}835\ \mathrm{t\ de\ CO_2e}$$

La station évite **environ 30 030 t de CO₂e**. Cette réduction dépasse les 17 500 t annuelles exigées. **L’exigence 1.1.1 est satisfaite.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1
#### Solution

Pour une pente de 5 %, $\tan\alpha=0{,}05$, d’où $\alpha\simeq2{,}862^\circ$. La composante du poids dirigée vers le bas de la pente a pour intensité $P_x=mg\sin\alpha$.

$$1\,500\times9{,}81\times\sin(\arctan(0{,}05))\simeq\boxed{734{,}8\ \mathrm{N}}$$

À vitesse constante, la force motrice compense la traînée, le roulement et cette composante du poids.

$$F_{\text{motrice}}=F_{\text{traînée}}+F_{\text{roulement}}+P_x$$

$$55{,}5+178+734{,}8=\boxed{968{,}3\ \mathrm{N}}$$

### Q4.2
#### Solution

Pour cette question, la force est fixée à 1 000 N. À 40 km/h, la vitesse vaut $40/3{,}6$ en m/s. La puissance mécanique est $P=F_{\text{motrice}}v$.

$$1\,000\times\frac{40}{3{,}6}\simeq\boxed{11\,111\ \mathrm{W}}$$

La puissance électrique absorbée vaut $P_e=P/\eta$.

$$\frac{1\,000\times40}{3{,}6\times0{,}80}\simeq\boxed{13\,889\ \mathrm{W}}$$

### Q4.3
#### Solution

La puissance moyenne mesurée à l’aller est de 14 kW pendant 25 min. Avec $W_{\text{aller}}=P_{\text{moy}}\Delta t$, on obtient

$$14\times\frac{25}{60}\simeq\boxed{5{,}83\ \mathrm{kWh}}$$

Le retour consomme 65 % de l’énergie de l’aller.

$$W_{\text{retour}}=0{,}65\,W_{\text{aller}}$$

$$0{,}65\times14\times\frac{25}{60}\simeq\boxed{3{,}79\ \mathrm{kWh}}$$

Sur les 41 kWh de la batterie pleine, 80 % sont utilisables. Les deux trajets consomment ensemble 9,625 kWh avant arrondi.

$$W_{\text{rest}}=0{,}80\,E_{\text{batterie}}-W_{\text{aller}}-W_{\text{retour}}$$

$$0{,}80\times41-9{,}625=\boxed{23{,}175\ \mathrm{kWh}}$$

Il reste donc **environ 23,2 kWh pour le réseau** après les deux trajets.

### Q4.4
#### Solution

À la puissance moyenne de 5 200 kW, l’énergie supplémentaire pour deux jours vaut $W_{\text{supp}}=P_{\text{moy}}\Delta t$.

$$5\,200\times48=\boxed{249\,600\ \mathrm{kWh}}$$

Avec les 23 kWh par véhicule fixés par l’énoncé, il faut arrondir le quotient à l’entier supérieur.

$$\frac{249\,600}{23}\simeq10\,852{,}17$$

Avec 10 852 voitures, il manquerait 4 kWh. Il faudrait donc mobiliser **10 853 voitures** pour 11 000 habitants, soit presque une par habitant. **Le V2G seul ne constitue pas une solution réaliste pour gagner deux jours d’autonomie.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1
#### Solution

Sur le réseau **exploitant** `172.16.32.0/20`, le DT8 attribue à l’éolienne 5 l’adresse **`172.16.32.25/20`**. Son autre interface, `172.16.16.42/20`, appartient au réseau installateur.

### Q5.2
#### Solution

Le préfixe `/20` fixe les vingt premiers bits de l’adresse IPv4. Le masque binaire `11111111.11111111.11110000.00000000` correspond à **`255.255.240.0`**.

Dans le troisième octet, les quatre bits de poids fort sont fixés à `0010`. Les quatre autres peuvent varier, ce qui donne les valeurs de 32 à 47. Le quatrième octet varie de 0 à 255.

| Adresse du réseau exploitant | Valeur |
|---|---|
| Réseau | `172.16.32.0` |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion | **`172.16.47.255`** |

### Q5.3
#### Solution

Le préfixe de 20 bits laisse 12 bits d’hôte sur 32, soit $2^{12}$ combinaisons. On réserve les adresses de réseau et de diffusion.

$$N_{\max}=2^{12}-2$$

Les **4 094 adresses utilisables** suffisent pour les 2 500 machines prévues par réseau. **L’exigence 1.5.1 est satisfaite.**

### Q5.4
#### Solution

Les bits à 1 de `01100111` sont ceux de poids 64, 32, 4, 2 et 1.

$$64+32+4+2+1=\boxed{103}$$

La droite du DT9 passe par l’origine et associe 100 °C au code 200. Pour un code $n$, la température en degrés Celsius vaut $T=100n/200$.

$$\frac{100\times103}{200}=\boxed{51{,}5\ ^\circ\mathrm{C}}$$

La lecture graphique donne environ 52 °C. La température reste inférieure à 80 °C. **Aucun échauffement anormal du réducteur n’est détecté à cet instant.**

## Partie spécifique (6 points) — Systèmes d’information et numérique

**Système d’information du parc éolien**

## Partie A — Comment acquérir et traiter la vitesse et la direction du vent ?

### QA.1
#### Solution

D’après le DTS1, l’anémomètre réalise **deux mesures par seconde** de la vitesse et de la direction du vent. Il calcule localement les moyennes sur deux et dix minutes ainsi que les maxima. Il gère le **protocole CIBus** et transmet les résultats à un afficheur. Le capteur assure donc l’acquisition, le traitement et la communication des mesures.

### QA.2
#### Solution

La distance entre transducteurs est $L=0{,}20\ \mathrm{m}$. Pour chaque axe, avec les durées en secondes, le DTS1 donne

$$V=\frac{L}{2}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

Les durées du DRS1 sont en microsecondes. Après conversion, les composantes en m/s sont données par

$$V_{NS}=0{,}10\times10^6\left(\frac{1}{576{,}53}-\frac{1}{600{,}42}\right)$$

$$V_{EW}=0{,}10\times10^6\left(\frac{1}{568{,}26}-\frac{1}{609{,}66}\right)$$

**DRS1 — Vitesse des composantes du vent**

| Axe | $T_1$ (µs) | $T_2$ (µs) | Vitesse (m/s) |
|---|---:|---:|---:|
| N–S | 576,53 | 600,42 | **6,90** |
| E–W | 568,26 | 609,66 | **11,95** |

### QA.3
#### Solution

Dans les deux cas, le trajet de durée $T_1$ est le plus rapide. D’après les flèches de l’anémomètre, l’air se déplace donc du nord vers le sud et de l’est vers l’ouest.

Sur le DRS1, chaque graduation représente 1 m/s. À partir du centre $O$, tracer $\vec V_{NS}$ sur **7 graduations vers le sud** jusqu’en $A$. Tracer $\vec V_{EW}$ sur **12 graduations vers l’ouest** jusqu’en $B$. Les parallèles aux axes passant par ces points complètent le rectangle.

```text
                                 N
                                 │
Ouest    B ◀─────────────────────O    Est
           ·                  ╱  │
           ·               ╱     │
           ·            ╱        │
           ·         ╱           │
           ·      ╱              │
           ·   ╱                 │
         R ↙·····················▼ A
                                 S
```

La diagonale $\overrightarrow{OR}$ donne la résultante $\vec V_r=\vec V_{NS}+\vec V_{EW}$. Elle pointe **vers le sud-ouest**, 12 graduations à gauche et 7 en dessous du centre.

### QA.4
#### Solution

Les composantes sont orthogonales. En reprenant les valeurs de QA.2 avant l’arrondi du tracé, on obtient

$$V_r=\sqrt{V_{NS}^2+V_{EW}^2}$$

$$\sqrt{6{,}90^2+11{,}95^2}\simeq\boxed{13{,}8\ \mathrm{m\,s^{-1}}}$$

$$3{,}6\times13{,}8\simeq\boxed{49{,}7\ \mathrm{km\,h^{-1}}}$$

La direction météorologique indique la provenance du vent. Sur le DRS1, prolonger la diagonale à l’opposé de la flèche, vers le nord-est. L’angle compté du nord vers l’est vérifie

$$\theta=\arctan\left(\frac{V_{EW}}{V_{NS}}\right)$$

$$\arctan\left(\frac{11{,}95}{6{,}90}\right)\simeq\boxed{60^\circ}$$

Le vent **vient du nord-est, au 060°**. L’air se déplace dans la direction 240°. L’angle de la flèche avec l’axe ouest est le complémentaire, **30°**.

### QA.5
#### Solution

Dans la capture, la suite des trois champs de vent est `30113 22165 31128`. Le DTS3 attribue la moyenne des deux dernières minutes au troisième champ, `DDVV3`. Le groupe `31128` se décompose en `31` dizaines de degrés et `128` dixièmes de m/s. La direction est **310°** et la vitesse moyenne **12,8 m/s**.

### QA.6
#### Solution

**DRS2 — Fonction de calcul.** L’arctangente est exprimée en degrés et `arrondir` donne l’entier le plus proche.

```text
FONCTION Calcul
    distance ← 0.2
    vitesse : float
    direction : integer

    T1 ← lireTempsNordSud() / 1000000
    T2 ← lireTempsSudNord() / 1000000
    T3 ← lireTempsEstOuest() / 1000000
    T4 ← lireTempsOuestEst() / 1000000

    V_NS ← (distance / T1 - distance / T2) / 2
    V_EW ← (distance / T3 - distance / T4) / 2
    vitesse ← racine(V_NS^2 + V_EW^2)
    direction ← arrondir(arctan(V_EW / V_NS))
FIN FONCTION
```

Avec les deux composantes positives du DRS1, la fonction donne **13,8 m/s et 60°**. Pour couvrir tous les quadrants, il faudrait aussi traiter les signes des composantes et le cas où `V_NS` est nul.

### QA.7
#### Solution

**DRS3 — Code Arduino.** Le programme reçoit les grandeurs déjà calculées par le capteur dans une ligne qui contient les champs `SPD:` et `DIR:` séparés par un caractère. Les commentaires repèrent les six lignes complétées sur le DRS3.

```cpp
#include <SoftwareSerial.h>

SoftwareSerial capteurSerial(10, 11);  // Ligne 4

void setup() {
    Serial.begin(9600);         // Ligne 8
    capteurSerial.begin(9600);  // Ligne 11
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
        Serial.print(vitesse);    // Ligne 32
        Serial.println(" m/s");

        Serial.print("Direction : ");
        Serial.print(direction);  // Ligne 36
        Serial.println("°");
    }
    delay(1000);  // Ligne 40
}
```

Les broches 10 et 11 assurent respectivement la réception et l’émission. Les deux liaisons fonctionnent à **9 600 bauds**. Les appels à `print` laissent l’unité sur la même ligne que la valeur. L’attente dure **une seconde**. Ce format de ligne est distinct du codage par position de la trame CIBus de QA.5.

## Partie B — Comment assurer la communication des données dans une éolienne ?

### QB.1
#### Solution

Le DTS2 place **Modbus en couche 7, Application**, du modèle OSI. Le protocole définit les requêtes du calculateur et les réponses des capteurs.

### QB.2
#### Solution

Le DTS5 limite à 1, 10 et 32 le nombre de récepteurs sur une ligne RS-232, RS-422 et RS-485 respectivement.

**DRS4 — Liaisons série du Modbus RTU**

| Liaison avec le PC104 Top Control Panel | Récepteurs | Choix justifié |
|---|---|---|
| Nacelle | 12 accéléromètres et 1 microphone, soit 13 | **RS-485 uniquement**, car 13 dépasse la limite de 10 en RS-422. |
| Tour | 5 accéléromètres | **RS-422 ou RS-485**, car chacune accepte au moins 5 récepteurs. |

On peut retenir **RS-485 pour les deux lignes**. La RS-232 ne convient à aucune des deux.

### QB.3
#### Solution

Le calculateur doit communiquer avec les deux groupes de capteurs en Modbus RTU et avec le PC104 Hub en CAN. Le choix indiqué par l’en-tête du DTS6 est la **famille PCM-3680/I**, qui mentionne le format PC/104, le CAN et les interfaces RS-422/485. Les deux autres cartes sont aux formats ISA et PCI.

La fiche distingue toutefois le module PCM-3680 à quatre ports RS-422/485 et le PCM-3680I à deux ports CAN. **Elle ne garantit pas la gestion simultanée des trois liaisons par une seule référence.**

### QB.4
#### Solution

Le DTS2 situe le **bus CAN en couche 2, Liaison de données**, pour la communication par trames entre les deux calculateurs.

### QB.5
#### Solution

**DRS5 — Types de communication des liaisons série**

| Liaison avec le PC104 Top Control Panel | Protocole | Type de communication |
|---|---|---|
| Accéléromètres et microphone de la nacelle | Modbus RTU | **Hiérarchique** |
| Accéléromètres de la tour | Modbus RTU | **Hiérarchique** |
| PC104 Hub du nez de l’éolienne | CAN | **Distribué** |

Sur chacune des deux liaisons Modbus, le maître interroge les capteurs esclaves. Sur le bus CAN multi-maître, chaque calculateur peut prendre l’initiative d’un envoi.

## Bilan

La capacité estimée du réservoir supérieur couvre le besoin d’irrigation. La STEP peut répondre à la pointe de **7,5 MW** et stocke de quoi assurer **environ deux jours de consommation moyenne**. L’apport des voitures serait insuffisant à l’échelle d’un parc réaliste.

En 2024, l’éolien représente **50,0 %** de la production. Le seuil de 80 % sur toute l’année reste hors d’atteinte pour cette période, mais la réduction d’environ **30 030 t de CO₂e** dépasse l’objectif. Le réseau exploitant peut adresser les 2 500 machines prévues. Dans chaque éolienne, le calculateur interroge les capteurs de vibration en Modbus RTU et échange avec le calculateur du nez par le bus CAN.
