# Bac technologique STI2D — Corrigé — Bac STI2D 2024 - Systèmes d'Information et Numérique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2e239dd0aa2d1a695472b8549d1fc67eb182dcc4#diff-fe9954b3698f2052692ac4a7006d3bd3531debaca516019352e7a9f9d66f791a) |

## Présentation du sujet

Téléo relie l’université Paul-Sabatier (UPS) à l’Oncopole (ONC) en passant par le CHU de Rangueil. L’épreuve du 20 juin 2024 dure **4 h** et comporte **47 questions**.

La partie commune (2 h 30, 12 points) étudie la mobilité, l’entraînement du câble, l’accessibilité, la vidéoprotection et le confort des passagers. L’enseignement spécifique SIN (1 h 30, 8 points) porte sur les communications avec la cabine, l’éclairage de la gare ONC et le refroidissement des supercapacités.

## Partie 1 — Le téléphérique de Toulouse est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1
#### Solution

En 2019, **la voiture reste majoritaire** en France métropolitaine. D’après le DT2, sa part passe de 65 % des déplacements en 2008 à 63 % en 2019, soit **une baisse de 2 points**. Celle des transports en commun passe de 8 % à 9 %, soit **une hausse de 1 point**.

### Q1.2
#### Solution

Le DT1 exige **1 500 voyageurs par heure et par sens**, avec possibilité de passer à **2 000** par ajout de cabines. La vitesse maximale doit atteindre **7,5 m/s** sur les **3 km** entre UPS et ONC.

Dans le DT3, seule la **télécabine tricâble 3S** atteint 3 000 m, contre 1 500 m pour la bicâble et au plus 800 m pour les installations doubles monocâbles citées. La vitesse des monocâbles simples est limitée à 6 m/s. Elle admet 7,5 m/s et jusqu’à 4 500 voyageurs par heure et par sens. Deux câbles portent les cabines et un troisième les tracte.

### Q1.3
#### Solution

À vitesse constante hors arrêt, la durée du trajet est

$$
\begin{aligned}
t &= \frac{d}{v}+t_{\mathrm{CHU}}\\
  &= \left(\frac{3\,000}{7{,}5}+20\right)\ \mathrm{s}\\
  &= 420\ \mathrm{s}.
\end{aligned}
$$

Le trajet dure **7 min**, arrêt au CHU compris. Le gain de temps pour chaque trajet vaut

$$g=t_{\mathrm{voiture}}-t_{\text{Téléo}}.$$

- En circulation normale, le trajet en voiture dure 14 min. On gagne donc **7 min**.
- Aux heures de pointe, il dure 28 min. On gagne alors **21 min**.

### Q1.4
#### Solution

Pour un passager transporté sur un kilomètre, le DT4 donne 300 g de CO₂ en voiture et 10 g en téléphérique.

$$
\begin{aligned}
R &= \frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}}\\
  &= \frac{300}{10}\\
  &= 30.
\end{aligned}
$$

À distance égale, **les émissions du téléphérique sont divisées par 30** par rapport à celles de la voiture. Ce rapport confirme le facteur annoncé par Tisséo dans le DT5.

### Q1.5
#### Solution

**Téléo relie les trois pôles sans subir les embouteillages de la rocade.** Sur le trajet UPS–ONC, le gain atteint 21 min en pointe dans les conditions de la Q1.3. Le téléphérique présente aussi les émissions par passager-kilomètre les plus faibles des modes comparés dans le DT4. Le report de trajets automobiles vers Téléo peut donc réduire à la fois le trafic routier et les émissions de gaz à effet de serre.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1
#### Solution

Le DT6 montre **deux moteurs**, M1 et M2, et **trois poulies** en contact avec le câble tracteur. **Deux poulies peuvent être motrices**, celles de M1 et M2. La troisième, mobile, assure la déviation et le réglage de la tension du câble. Chaque moteur peut assurer seul l’entraînement.

### Q2.2
#### Solution

Les deux diagrammes du DR1 se complètent dans le sens du transfert d’énergie.

- **Dans les deux systèmes**, le variateur reçoit de l’**énergie électrique** et fournit de l’**énergie électrique modulée** au moteur.
- **Système 1** — Le moteur asynchrone délivre de l’**énergie mécanique de rotation** au réducteur. Celui-ci fournit à la poulie de l’**énergie mécanique de rotation adaptée**.
- **Système 2** — Le moteur sans balais délivre directement à la poulie de l’**énergie mécanique de rotation adaptée**.

### Q2.3
#### Solution

Le rendement global est le produit des rendements des constituants en série.

$$
\begin{aligned}
r_1 &= \eta_{\mathrm{var}}\eta_{\mathrm{asyn}}\eta_{\mathrm{red}}\\
    &= 0{,}97\times 0{,}96\times 0{,}92\\
    &= 0{,}856704.
\end{aligned}
$$

$$
\begin{aligned}
r_2 &= \eta_{\mathrm{var}}\eta_{\mathrm{mot}}\\
    &= 0{,}97\times 0{,}95\\
    &= 0{,}9215.
\end{aligned}
$$

**L’entraînement direct offre un rendement de 92,15 % contre 85,7 % avec réducteur.** La suppression du réducteur réduit les pertes et donc la puissance électrique nécessaire à puissance utile identique. On retient le **système 2 (Direct Drive)**.

### Q2.4
#### Solution

Le temps normal en voiture est de 14 min, soit 840 s. Le DR3 donne déjà la durée à la vitesse 1. Pour la vitesse 2, on lit dans le DT7 l’abscisse du dernier retour à vitesse nulle.

```text
DR3                     Vitesse 1     Vitesse 2
Vitesse maximale          6,0 m/s       6,8 m/s
Durée UPS–ONC               560 s   500 à 510 s
Comparaison à 840 s    Inférieure    Inférieure
```

**À 6,8 m/s, le trajet dure entre 500 et 510 s**, soit moins de 8 min 30 s.

### Q2.5
#### Solution

La poulie a un diamètre de 4,55 m, soit un rayon de 2,275 m. Sans glissement, la vitesse du câble égale la vitesse tangentielle de la poulie.

$$
\begin{aligned}
\omega_2 &= \frac{v_2}{R}\\
         &= \frac{6{,}8}{2{,}275}\ \mathrm{rad\,s^{-1}}\\
         &\approx \boxed{2{,}99\ \mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

### Q2.6
#### Solution

En prise directe, le moteur fournit à la poulie le couple de 307 kN·m. En conservant la vitesse angulaire non arrondie,

$$
\begin{aligned}
P_2 &= C\,\omega_2\\
    &= 307\times\frac{6{,}8}{2{,}275}\ \mathrm{kW}\\
    &\approx \boxed{917{,}6\ \mathrm{kW}}.
\end{aligned}
$$

### Q2.7
#### Solution

Pour cette étude, le rendement imposé à l’ensemble variateur-moteur est de 95 %. La puissance électrique absorbée vaut

$$
\begin{aligned}
P_{a2} &= \frac{P_2}{\eta}\\
       &= \frac{917{,}6}{0{,}95}\ \mathrm{kW}\\
       &\approx \boxed{965{,}9\ \mathrm{kW}}.
\end{aligned}
$$

### Q2.8
#### Solution

Le moteur fonctionne deux heures par jour à la vitesse 2. L’énergie électrique consommée pendant cette plage vaut

$$
\begin{aligned}
E_2 &= P_{a2}\,\Delta t_2\\
    &\approx 965{,}9\times 2\ \mathrm{kWh}\\
    &\approx \boxed{1\,931{,}8\ \mathrm{kWh}}.
\end{aligned}
$$

Le DR3 réunit les valeurs fournies pour le régime 1 et les résultats du régime 2.

```text
DR3                         Régime 1      Régime 2
Vitesse angulaire         2,64 rad/s    2,99 rad/s
Puissance mécanique        809,67 kW      917,6 kW
Puissance absorbée         852,28 kW      965,9 kW
Énergie sur la plage   13 636,55 kWh   1 931,8 kWh
```

### Q2.9
#### Solution

Avec les deux consommations journalières données, le gain d’énergie vaut

$$
\begin{aligned}
\Delta E &= E_{\mathrm{max}}-E_{\text{modulé}}\\
         &= (19\,200-15\,569)\ \mathrm{kWh}\\
         &= 3\,631\ \mathrm{kWh}.
\end{aligned}
$$

Au tarif TTC de 0,075 € par kWh, l’économie journalière est

$$
\begin{aligned}
G &= \Delta E\times p_{\mathrm{kWh}}\\
  &= 3\,631\times 0{,}075\ \mathrm{EUR}\\
  &= 272{,}325\ \mathrm{EUR}.
\end{aligned}
$$

**L’économie journalière s’élève à 272,33 € TTC** après arrondi au centime.

### Q2.10
#### Solution

**L’entraînement direct limite les pertes et la modulation de vitesse réduit l’énergie consommée de 3 631 kWh par jour** par rapport à la marche permanente à vitesse maximale. À 6 m/s en heures normales, le parcours dure environ 560 s, sous la limite de 720 s. À 6,8 m/s en pointe, il dure moins de 510 s, sous la limite de 600 s. Les deux temps respectent le DT1 et restent inférieurs aux 14 min d’un trajet automobile en circulation normale.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1
#### Solution

Pour 500 places et une proportion minimale de 2 %, le nombre de places adaptées à prévoir est

$$
\begin{aligned}
N_{\mathrm{PMR}} &= \frac{p}{100}\,N_{\mathrm{total}}\\
                 &= \frac{2}{100}\times 500\\
                 &= 10.
\end{aligned}
$$

Deux rangées de cinq places apparaissent sur le DT8. Le DR4 se complète ainsi.

- **Situation — oui.** Les dix places adaptées sont proches de la rampe d’accès au quai.
- **Repérage — oui pour les deux critères.** Les places sont signalées par un marquage au sol et des panneaux verticaux.
- **Nombre — oui.** Les dix places requises sont présentes, en plus de celle de l’arrêt minute.
- **Caractéristiques dimensionnelles — oui pour les trois critères.** Le dévers maximal de 1,75 % est inférieur à 2 %. La largeur de 3,30 m et la longueur de 5 m atteignent les minima exigés. La place en épi de l’arrêt minute mesure 6,25 m de long, soit une surlongueur de 1,25 m pour un minimum de 1,20 m.
- **Atteinte et usage — oui.** Les interphones vidéo sur bornes basses permettent de voir le conducteur.

**Les cinq rubriques du DR4 sont satisfaites.**

### Q3.2
#### Solution

Entre 1N et 6N, la dénivelée et la somme des cinq distances horizontales du DT9, exprimées en mètres, valent

$$
\begin{aligned}
H &= z_{6\mathrm{N}}-z_{1\mathrm{N}}\\
  &= (145{,}649-144{,}414)\ \mathrm{m}\\
  &= 1{,}235\ \mathrm{m}.
\end{aligned}
$$

$$
\begin{aligned}
L &= L_{12}+L_{23}+L_{34}+L_{45}+L_{56}\\
  &= (7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\ \mathrm{m}\\
  &= 32{,}070\ \mathrm{m}.
\end{aligned}
$$

La pente moyenne, exprimée en pourcentage, est donc

$$
\begin{aligned}
p &= 100\,\frac{H}{L}\\
  &= 100\times\frac{1{,}235}{32{,}070}\\
  &\approx 3{,}85.
\end{aligned}
$$

**La rampe monte en moyenne de 3,85 %.**

### Q3.3
#### Solution

Le parking satisfait les cinq rubriques du DR4. La pente de la rampe nord, de **3,85 %**, est inférieure à la limite de **6 %**. **La zone Oncopole est conforme pour les critères étudiés.** Les documents ne permettent pas de contrôler les éventuels ressauts ni la hauteur des garde-corps.

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1
#### Solution

Le masque `255.255.0.0` conserve les deux premiers octets du réseau `172.20.0.0/16`. **Les quatre adresses proposées sont distinctes et libres sur le DR2.**

```text
Caméra    Adresse IPv4 et préfixe
V_CHU01   172.20.0.31/16
V_CHU02   172.20.0.32/16
V_CHU03   172.20.0.33/16
V_CHU04   172.20.0.34/16
```

### Q4.2
#### Solution

Le préfixe `/16` laisse 16 bits pour les hôtes. On réserve l’adresse du réseau `172.20.0.0` et celle de diffusion `172.20.255.255`.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2\\
                 &= \boxed{65\,534}.
\end{aligned}
$$

**Le masque convient aux 280 caméras**, avec une capacité suffisante pour les autres équipements du site.

### Q4.3
#### Solution

L’axe optique partage le champ de 70° en deux angles de 35°. La demi-largeur du champ est le côté opposé à l’angle de 35° dans le triangle rectangle de côté adjacent 6 m.

$$\tan\left(\frac{\alpha}{2}\right)=\frac{L/2}{d}.$$

On en déduit la largeur surveillée.

$$
\begin{aligned}
L &= 2d\tan\left(\frac{\alpha}{2}\right)\\
  &= 2\times 6\tan(35^\circ)\ \mathrm{m}\\
  &\approx \boxed{8{,}4\ \mathrm{m}}.
\end{aligned}
$$

### Q4.4
#### Solution

Avec la largeur de 8,5 m retenue pour cette question, soit 850 cm pour 2 688 pixels horizontaux,

$$
\begin{aligned}
\ell_{\mathrm{px}} &= \frac{L}{N_{\mathrm{px}}}\\
                   &= \frac{850}{2\,688}\ \mathrm{cm/pixel}\\
                   &\approx \boxed{0{,}316\ \mathrm{cm/pixel}}.
\end{aligned}
$$

### Q4.5
#### Solution

Le DT1 exige l’**identification dans de bonnes conditions**. Le DT10 fixe pour ce besoin un minimum de **40 pixels horizontaux sur la largeur du visage**.

### Q4.6
#### Solution

Pour un visage de 16 cm de large et la valeur imposée de 0,32 cm par pixel,

$$
\begin{aligned}
N_{\mathrm{visage}} &= \frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{px}}}\\
                     &= \frac{16}{0{,}32}\\
                     &= 50.
\end{aligned}
$$

**Les 50 pixels obtenus dépassent le minimum de 40.** L’exigence d’identification dans de bonnes conditions est vérifiée.

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

### Q5.1
#### Solution

Par temps chaud, le DT1 limite l’écart entre la température intérieure et la température extérieure à **+2 °C en fonctionnement normal** et à **+5 °C en arrêt prolongé**.

### Q5.2
#### Solution

Sur le DR5, l’avant de la cabine est à gauche. Les flèches des grilles s’appliquent aux ouvertures hautes et basses. En présence de passagers, les deux ventilateurs bas (VB) soufflent vers l’intérieur.

```text
Emplacement       Marche normale     Arrêt prolongé
Grilles avant     → air entrant      → air entrant
Grilles arrière   → air sortant      ← air entrant
VB avant          → vers le centre   → vers le centre
VB arrière        ← vers le centre   ← vers le centre
VEX en toiture    Arrêté             ↑ air sortant
```

**En marche, l’air s’évacue par l’arrière. À l’arrêt prolongé, VEX l’extrait par le toit.**

### Q5.3
#### Solution

Le bit DP vaut 1 en présence de passagers. Un 1 en sortie commande la marche. La table du DR5 est donc la suivante.

```text
Mode             B1   B0   DP   VB   VEX
Normal            0    0    0    0     0
Normal            0    0    1    1     0
Arrêt prolongé    0    1    0    0     0
Arrêt prolongé    0    1    1    1     1
Extraction        1    0    0    1     1
Extraction        1    0    1    1     1
Parking           1    1    0    0     0
Parking           1    1    1    0     0
```

**VB suit DP dans les deux premiers modes, reste actif en extraction et reste arrêté en parking.**

### Q5.4
#### Solution

Le DR6 teste successivement les modes normal, arrêt prolongé et extraction. La dernière branche correspond au parking.

```text
Tant que vrai
    Si fonctionnement normal
        Si présence de passagers
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si arrêt prolongé
        Si présence de passagers
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si extraction
        Activer VB
        Activer VEX
    Sinon
        Arrêter VB
        Arrêter VEX
    Fin si
Fin tant que
```

### Q5.5
#### Solution

Pour une température extérieure de 37,5 °C, les écarts calculés à partir du DT11 sont donnés par

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}.$$

Les températures sont en degrés Celsius. L’écart figure entre parenthèses.

```text
Essai   Spoilers            Marche   Arrêt prolongé   Conforme
1       Aucun          38,5 (+1,0)      44,0 (+6,5)        Non
2       Arrière seul   38,0 (+0,5)      42,7 (+5,2)        Non
3       Avant seul     38,5 (+1,0)      42,7 (+5,2)        Non
4       Les deux       37,7 (+0,2)      42,0 (+4,5)        Oui
```

Tous les essais respectent les 2 °C en marche. Seul l’essai 4 reste sous les 5 °C à l’arrêt. **Les deux spoilers sont nécessaires parmi les configurations testées.**

## Partie A — Comment communiquer et maintenir la communication entre la cabine et le réseau informatique local tout le long du trajet ?

### QA.1
#### Solution

Dans la trame du DRS1, les positions à entourer sont exprimées en hexadécimal, bornes incluses.

```text
Champ                 Source              Destination
Octets MAC            0006 à 000B         0000 à 0005
Adresse MAC           c8:58:c0:9e:9d:eb   14:13:33:ee:b0:e1
Octets IPv4           001A à 001D         001E à 0021
IPv4 en hexadécimal   AC 14 0A 01         AC 14 65 05
IPv4 en décimal       172.20.10.1         172.20.101.5
```

La destination IP s’étend sur deux lignes, avec `AC 14` en fin de ligne `0010` et `65 05` en début de ligne `0020`. La conversion en base dix donne en particulier

$$
\begin{aligned}
(\mathrm{AC})_{16} &= 10\times16+12\\
                   &= 172\\
(65)_{16} &= 6\times16+5\\
          &= 101.
\end{aligned}
$$

Les adresses IP correspondent au **poste de supervision** en émission et à **l’écran voyageurs de la cabine n° 1** en réception.

### QA.2
#### Solution

De `0x0042` à `0x004B` inclus, on relève les dix octets

```text
43 48 55 3E 31 33 3A 32 30 00
```

Les trois premiers octets codent `CHU`. Les octets `3E` et `3A` représentent respectivement `>` et `:`. Le dernier octet `00` termine la chaîne. Le décodage ASCII des neuf caractères affichables donne **`CHU>13:20`**.

### QA.3
#### Solution

Entre 442 s et 463 s, la cabine s’éloigne du pylône P3. Le signal reçu s’atténue et le débit montant baisse. Lorsque le signal du client fixe de P2 devient plus puissant, la cabine se connecte à celui-ci. **Le passage de P3 à P2 explique la remontée brusque du débit.**

### QA.4
#### Solution

Sur le graphe des performances maximales entre UPS et ONC, on relève les valeurs approchées suivantes.

- **Liaison montante (UPLINK)** — minimum de **22 Mbit/s**, maximum de **68 Mbit/s**.
- **Liaison descendante (DOWNLINK)** — minimum de **2 Mbit/s**, maximum d’environ **17 Mbit/s** à l’arrivée à ONC. Sur le reste du trajet, les crêtes les plus hautes avoisinent 15 Mbit/s.

### QA.5
#### Solution

La cabine émet au plus 7 Mbit/s, pour 22 Mbit/s disponibles au minimum. Elle reçoit au plus 200 kbit/s, soit 0,2 Mbit/s, pour un minimum disponible de 2 Mbit/s. **Les débits mesurés suffisent dans les deux sens sur tout le trajet pour une cabine.**

### QA.6
#### Solution

Dans chaque sens, le nombre maximal de cabines desservies par un client fixe est

$$n=\left\lfloor\frac{D_{\mathrm{disponible}}}{D_{\mathrm{cabine}}}\right\rfloor.$$

À la sortie du CHU, les débits en Mbit/s donnent

$$
\begin{aligned}
n_{\mathrm{montant}} &= \left\lfloor\frac{22}{7}\right\rfloor\\
                     &= 3\\
n_{\mathrm{descendant}} &= \left\lfloor\frac{2}{0{,}2}\right\rfloor\\
                        &= 10.
\end{aligned}
$$

Trois cabines demandent 21 Mbit/s en émission et 0,6 Mbit/s en réception. Quatre exigeraient déjà 28 Mbit/s en émission. **La liaison montante limite la connexion à trois cabines** par client Wi-Fi fixe dans cette zone.

## Partie B — Comment piloter l’éclairage de la gare ONC depuis le poste de supervision situé à plusieurs kilomètres ?

### QB.1
#### Solution

Les gares UPS et ONC sont distantes de **3 km**. Le DTS4 indique moins de 100 m par segment pour l’Ethernet cuivre. Une liaison Gigabit Ethernet sur fibre de type 1000BASE-LX couvre les 3 km, en deçà de la limite de 5 km du tableau. **La fibre intégrée à un câble porteur permet donc la liaison directe entre les gares.**

### QB.2
#### Solution

En retirant les bits de début, de parité et de fin, puis en replaçant le bit de poids fort à gauche dans chaque octet, on complète le DRS2.

```text
Octet   Émis (D0 à D7)   Écrit (D7 à D0)   Hexadécimal
2       10101000         0001 0101         0x15
3       00011100         0011 1000         0x38
```

Les deux demi-octets `0001` et `0101` donnent la zone 1 et la ligne 5. L’octet 3 représente le numéro de participant.

$$
\begin{aligned}
(38)_{16} &= 3\times 16+8\\
          &= 56.
\end{aligned}
$$

**L’adresse physique KNX de l’émetteur est `1.5.56`.**

### QB.3
#### Solution

Sur le DTS6, la branche « quai public 2 » passe par les bornes 13 et 14 du module `1.5.56`. **La sortie G commande la bobine du relais de puissance KM7.**

### QB.4
#### Solution

Avec 15 zones, 15 lignes par zone et 63 participants par ligne, la capacité maximale est

$$
\begin{aligned}
N_{\mathrm{max}} &= n_{\mathrm{zones}}\,n_{\text{lignes par zone}}\,n_{\text{participants par ligne}}\\
                 &= 15\times 15\times 63\\
                 &= \boxed{14\,175}.
\end{aligned}
$$

**Les quelque 300 participants du site sont adressables** en les répartissant sur plusieurs lignes.

## Partie C — Comment optimiser la durée de vie des supercapacités embarquées dans la cabine ?

### QC.1
#### Solution

La grandeur déterminante est **la température**. Le DTS7 indique une durée de vie de 10 ans à 25 °C et de seulement 1 500 h à 65 °C. **La température maximale d’utilisation est de 65 °C.**

### QC.2
#### Solution

Le DRS3 se complète en suivant le trajet de l’information depuis le coffret.

```text
Grandeur ou signal   Nature       Bloc récepteur
Température T        Analogique   Capteur de température
Résistance RT        Analogique   Adaptation par pont diviseur
Tension UT           Analogique   CAN
Entier N             Numérique    Traitement
CMD_VENT (0 ou 1)    Logique      Interface à relais
Tension U_VENT       Analogique   Ventilateur
```

**Le convertisseur analogique-numérique (CAN) transforme la tension en un entier.** Le traitement produit l’ordre logique. Le relais commute l’alimentation `UBAT` vers le ventilateur, qui extrait l’air du coffret.

### QC.3
#### Solution

Les repères désignent les six verticales en pointillés du DRS4, comptées de gauche à droite. Le ventilateur est initialement arrêté. Il démarre au-dessus de 35 °C et s’arrête au-dessous de 25 °C. Entre ces seuils, bornes comprises, il conserve son état.

```text
Repère   Seuil franchi       État juste après
1        25 °C en montée     Arrêt
2        35 °C en montée     Marche
3        35 °C en descente   Marche
4        25 °C en descente   Arrêt
5        25 °C en montée     Arrêt
6        35 °C en montée     Marche
```

Le temps va de gauche à droite. Les intervalles du tracé sont schématiques.

```text
Repère        1     2     3     4     5     6
Marche              ┌───────────┐           ┌────
Arrêt    ───────────┘           └───────────┘
```

Le chronogramme présente donc **deux fronts montants aux repères 2 et 6 et un front descendant au repère 4**.

### QC.4
#### Solution

La courbe du DTS9 décroît avec la température. Pour cette thermistance à coefficient de température négatif (CTN), l’ordonnée lue à 35 °C sur l’échelle logarithmique vaut

$$\boxed{R_T\approx 60\ \mathrm{k}\Omega}.$$

### QC.5
#### Solution

La tension $U_T$ se mesure aux bornes de $R_1$, entre A1 et la masse. Le pont est alimenté sous 5 V et comporte une résistance fixe de 100 kΩ. On obtient

$$
\begin{aligned}
U_T &= V_{\mathrm{CC}}\frac{R_1}{R_1+R_T}\\
    &= 5\times\frac{100}{100+60}\ \mathrm{V}\\
    &= \boxed{3{,}125\ \mathrm{V}}.
\end{aligned}
$$

### QC.6
#### Solution

Pour un CAN de 10 bits de référence 5 V, le quantum vaut

$$
\begin{aligned}
q &= \frac{V_{\mathrm{REF}}}{2^n}\\
  &= \frac{5}{1\,024}\ \mathrm{V}\\
  &\approx \boxed{4{,}88\ \mathrm{mV}}.
\end{aligned}
$$

En conservant le quantum exact, le code obtenu à 35 °C est

$$
\begin{aligned}
N &= \left\lfloor\frac{U_T}{q}\right\rfloor\\
  &= \left\lfloor\frac{1\,024\times 3{,}125}{5}\right\rfloor\\
  &= \boxed{640}.
\end{aligned}
$$

À 25 °C, la tension de 2,5 V correspond à la moitié des 1 024 niveaux du CAN. On obtient les deux lignes de fonctionnement suivantes pour le DRS4.

```text
Température   Résistance RT   Tension UT   Code N
25 °C                100 kΩ        2,5 V      512
35 °C               ≈ 60 kΩ      3,125 V      640
```

### QC.7
#### Solution

Les quatre connexions du DRS5 sont les suivantes.

```text
Pont, borne VCC               ───  5V
Point commun RT et R1 (UT)    ───  A1
Masse du pont                 ───  GND
Commande du relais CMD_VENT   ←──  D2
```

Quand la température augmente, la résistance de la thermistance diminue et la tension sur A1 augmente. Le ventilateur démarre quand le code dépasse 640 et s’arrête quand le code passe sous 512.

```cpp
int N;

void setup() {
    pinMode(A1, INPUT);
    pinMode(2, OUTPUT);
    digitalWrite(2, LOW);
}

void loop() {
    N = analogRead(A1);
    if (N > 640) digitalWrite(2, HIGH);
    if (N < 512) digitalWrite(2, LOW);
}
```

**De 512 à 640 inclus, aucune écriture ne modifie la sortie D2.** Le ventilateur garde son état précédent.

## Partie D — Synthèse

### QD.1
#### Solution

**Cabines en mouvement.** Une liaison filaire permanente avec une cabine mobile est impraticable. La cabine sélectionne le client Wi-Fi fixe dont le signal est le plus puissant dans chacune des treize zones du trajet. Les débits mesurés permettent la communication avec trois cabines simultanément par client fixe dans la zone la moins favorable.

**Supervision à distance.** La fibre optique intégrée à un câble porteur relie UPS à ONC sur 3 km. Le routeur IP/KNX permet de piloter les équipements de la gare. Les 14 175 adresses disponibles couvrent les quelque 300 participants du site.

**Autonomie entre deux gares.** Les deux supercapacités se rechargent en gare et alimentent la cabine sur le trajet. La ventilation du coffret limite leur échauffement et préserve leur durée de vie. Elle démarre au-dessus de 35 °C et s’arrête au-dessous de 25 °C. L’écart entre ces seuils évite les commutations répétées.

## Bilan

Le trajet reste plus court qu’en voiture aux deux vitesses d’exploitation et la modulation économise **3 631 kWh par jour**. Les critères étudiés pour l’accessibilité et l’identification sont satisfaits. Le confort à l’arrêt prolongé exige les deux spoilers. La supervision associe **Wi-Fi pour les cabines, fibre et KNX pour les installations fixes**. La ventilation du coffret protège les supercapacités contre l’échauffement.
