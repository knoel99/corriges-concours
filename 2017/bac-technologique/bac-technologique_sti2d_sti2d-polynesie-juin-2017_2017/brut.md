# Bac technologique STI2D — sti2d polynesie juin 2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/471bea8530a6de3f5722250144400b5fe7eeba7c#diff-fce6542859602a54a964ada10e2e34d0c0da57558ac3e6d026e6edc2c7201943) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (17ET2D, 4 h, coefficient 8, calculatrice autorisée) porte sur **la logistique à l’hôpital Sainte Musse de Toulon**. Huit véhicules TRANSCAR assurent la distribution et la collecte de 460 conteneurs par jour.

Les deux parties sont indépendantes. La première étudie les effets de l’automatisation, le déplacement des véhicules, le levage et la supervision informatique (3 h). La seconde compare trois passerelles pour desservir un nouveau bâtiment (1 h). Les réponses aux DR1 et DR2 figurent aux questions correspondantes.

## Partie 1 — Analyse de la solution de robotisation du service « logistique » du nouvel hôpital de Toulon

### Q1.1

#### Solution

Les transports automatiques lourds assurent l’approvisionnement des services sept jours sur sept. En divisant par quatre les manutentions, ils **réduisent la pénibilité et les risques d’accident** et laissent aux agents davantage de temps pour les patients.

### Q1.2

#### Solution

Les 2,3 kWh par jour concernent l’ensemble des transports. Sur 365 jours, l’énergie consommée vaut

$$E_{\mathrm{an}}=365\,E_{\mathrm{jour}}$$

$$E_{\mathrm{an}}=839{,}5\ \mathrm{kWh}$$

En notant $k$ le facteur d’émission par kilowattheure, la masse de dioxyde de carbone correspondante est

$$m_{\mathrm{CO_2}}=k\,E_{\mathrm{an}}$$

$$m_{\mathrm{CO_2}}=839{,}5\times83\ \mathrm{g}$$

$$\boxed{m_{\mathrm{CO_2}}\approx69{,}68\ \mathrm{kg}}$$

En un an, chaque mètre carré absorbe une masse de 272 g. En notant $b$ cette capacité d’absorption annuelle par unité de surface, on obtient

$$S=\frac{m_{\mathrm{CO_2}}}{b}$$

$$S=\frac{69\,678{,}5}{272}\ \mathrm{m^2}$$

$$\boxed{S\approx256{,}17\ \mathrm{m^2}}$$

Il faut donc **257 m²** si l’on retient un nombre entier de mètres carrés.

### Q1.3

#### Solution

- **Émissions (1.4.1), critère respecté.** La flotte émet 69,68 kg de CO₂ par an, en dessous des 70 kg fixés.
- **Compensation (1.4.1.2), critère respecté.** Les 300 m² boisés peuvent absorber 81,6 kg de CO₂ par an.
- **Énergie (1.4.1.1), critère non respecté.** La flotte consomme 839 500 Wh par an. Le DT2 impose moins de 2 500 Wh **par an**.

**L’exigence 1.4 n’est donc que partiellement satisfaite dans sa rédaction actuelle.** Si le plafond de 2 500 Wh était journalier, les 2 300 Wh par jour le respecteraient.

L’hôpital associe la traction électrique sur batteries, la planification des parcours pour limiter les déplacements et la compensation par l’espace boisé du site.

### Q1.4

#### Solution

Le DT2 donne une vitesse de **1,5 m/s** et une distance minimale de détection de **5 m**. Le DT3 situe le freinage sur obstacle en phase 7, de 60 s à 63 s.

$$\boxed{t_f=3\ \mathrm{s}}$$

### Q1.5

#### Solution

La vitesse décroît linéairement jusqu’à zéro. La pente du segment du DT3 correspond à la décélération prévue par le DT2.

$$a=\frac{0-v_0}{t_f}$$

$$a=-0{,}5\ \mathrm{m\,s^{-2}}$$

La distance parcourue pendant le freinage est donc

$$D=\frac{1}{2}a\,t_f^2+v_0t_f$$

$$D=\left[\frac{1}{2}\times(-0{,}5)\times3^2+1{,}5\times3\right]\mathrm{m}$$

$$\boxed{D=2{,}25\ \mathrm{m}}$$

### Q1.6

#### Solution

Avec un freinage dès la détection, la distance restant devant l’obstacle fixe est

$$d_{\mathrm{reste}}=d_{\text{détection}}-D$$

$$\boxed{d_{\mathrm{reste}}=2{,}75\ \mathrm{m}}$$

**Le TRANSCAR s’arrête avant l’obstacle.** La distance de détection de l’exigence 1.1 est suffisante dans ces conditions.

### Q1.7

#### Solution

Le classement du DR2 se déduit du signe de la pente de la courbe de vitesse du DT3.

```text
Régime              Phases
-----------------   ------------------------
Vitesse constante   2, 4, 6, 8 (arrêt) et 10
Accélération        1, 5 et 9
Décélération        3, 7 et 11
```

### Q1.8

#### Solution

En phase 7, la tension décroît linéairement de 40 V à 0 V. Sa moyenne est la demi-somme des valeurs extrêmes, soit 20 V. Le courant reste à $-2\ \mathrm{A}$. En convention récepteur, la puissance moyenne et l’énergie reçue par le moteur valent

$$\overline P_7=\overline U_7 I_7$$

$$\overline P_7=-40\ \mathrm{W}$$

$$E_7=\overline P_7\,t_f$$

$$E_7=-120\ \mathrm{J}$$

Le moteur convertit une partie de l’énergie cinétique en énergie électrique. Le variateur réversible permet de renvoyer cette énergie vers les batteries. **L’énergie récupérable aux bornes du moteur vaut 120 J**, avant pertes.

### Q1.9

#### Solution

Pour chaque phase à courant constant, l’énergie comptée positivement en consommation est $E_i=\overline U_i I_i\,\Delta t_i$. Le bilan du moteur de déplacement sur le DR2 est le suivant.

```text
Phase  U moy (V)  I (A)  P moy (W)  Δt (s)  E (J)
-----  ---------  -----  ---------  ------  -----
1             20      6        120       4    480
2             40      2         80      31  2 480
3             33      0          0       2      0
4             26      2         52      10    520
5             33      4        132       2    264
6             40      2         80      11    880
7             20     −2        −40       3   −120
8              0      0          0       7      0
9             20      6        120       4    480
10            40      2         80      36  2 880
11            20     −2        −40       3   −120
-----  ---------  -----  ---------  ------  -----
Aller                                  113  7 744
```

La phase 8 dure 7 s, de 63 s à 70 s sur le DT3. Le zéro préimprimé dans la colonne « Temps » du DR2 est incohérent avec ce relevé. La puissance du moteur reste nulle pendant cet arrêt.

Les phases motrices consomment 7 984 J. Après déduction des deux freinages récupérateurs, l’aller demande 7 744 J. Le retour est supposé identique.

$$E_{\text{aller-retour}}=2E_{\mathrm{aller}}$$

La conversion en wattheures donne

$$E_{\text{aller-retour}}=\frac{2\times7\,744}{3\,600}\ \mathrm{Wh}$$

$$\boxed{E_{\text{aller-retour}}\approx4{,}30\ \mathrm{Wh}}$$

### Q1.10

#### Solution

Les tensions s’ajoutent en série. Le bloc présente une tension de $4\times12\ \mathrm{V}$, soit 48 V, et conserve la capacité de 63 Ah d’une batterie. L’énergie nominale du bloc vaut

$$E_{\mathrm{nom}}=U_{\mathrm{bloc}}\,Q$$

$$\boxed{E_{\mathrm{nom}}=3\,024\ \mathrm{Wh}}$$

La décharge maximale de 70 % fixe l’énergie utilisable.

$$E_{\mathrm{utile}}=0{,}70\,E_{\mathrm{nom}}$$

$$\boxed{E_{\mathrm{utile}}=2\,116{,}8\ \mathrm{Wh}}$$

La dépense $e$ par aller-retour, levage et accessoires inclus, est de 36 Wh. Le nombre de trajets complets est la partie entière du quotient de l’énergie utilisable par cette dépense.

$$\frac{E_{\mathrm{utile}}}{e}=\frac{2\,116{,}8}{36}$$

$$\frac{E_{\mathrm{utile}}}{e}=58{,}8$$

Le véhicule peut effectuer **58 allers-retours complets**. Le 59e porterait la dépense cumulée à 2 124 Wh.

### Q1.11

#### Solution

Les 50 allers-retours imposés par l’exigence 1.3 demandent $50\times36\ \mathrm{Wh}$, soit 1 800 Wh. **L’autonomie est suffisante**, avec une marge de huit allers-retours complets avant recharge.

### Q1.12

#### Solution

En partant du brin déjà tracé sur le DR2, on ferme la courroie suivant le parcours ci-dessous. Les cercles vides représentent les cinq galets et M la poulie motrice.

```text
     (1) ──────────────────────→ (2)
       ↖                         ↙
        ○                       ○
        ↑                       ↓
        │                       ○ ──────→ (M)
        │                                ↙
        ○                       ○ ←─────┘
       ↗                         ↘
     (3) ←────────────────────── (4)
```

Les brins rectilignes sont tangents aux roues. La face crantée engrène sur les poulies, le dos prend appui sur les galets. Le brin inférieur relie les points bas des poulies 4 et 3.

Sur la poulie 3, l’arc de contact part du repère $0^\circ$, passe par $90^\circ$ et se termine un peu au-delà de $135^\circ$, à la tangence vers le galet inférieur gauche. On relève approximativement

$$\boxed{\alpha\approx145^\circ}$$

### Q1.13

#### Solution

Les 30 dents sont réparties sur un tour. Le nombre de pas couverts par la courroie est

$$z_p\simeq z\,\frac{\alpha}{360^\circ}$$

$$z_p\simeq30\times\frac{145}{360}$$

On retient **12 dents entières en prise**. À 55 N par dent,

$$F_{\mathrm{mc}}=z_p\,F_{\mathrm{dmax}}$$

$$\boxed{F_{\mathrm{mc}}=660\ \mathrm{N}}$$

La valeur de α est une lecture graphique, faite à quelques degrés près. Si le tracé donne plutôt 135°, on compte 11 dents : F = 605 N et, à la question suivante, un couple de 14,5 N·m. La conclusion de Q1.15 reste la même.

### Q1.14

#### Solution

Le rayon primitif vaut la moitié de 47,8 mm, soit 0,0239 m. Le couple maximal transmissible est

$$C_{\mathrm{mp}}=F_{\mathrm{mc}}\frac{d_0}{2}$$

$$C_{\mathrm{mp}}=660\times0{,}0239\ \mathrm{N\,m}$$

$$\boxed{C_{\mathrm{mp}}\approx15{,}8\ \mathrm{N\,m}}$$

### Q1.15

#### Solution

La pointe de couple en début de montée est d’environ 6,25 N·m, inférieure aux 15,8 N·m transmissibles. Les galets augmentent l’arc d’enroulement et assurent l’engagement d’un nombre suffisant de dents. La courroie crantée entraîne ainsi les quatre poulies identiques sans glissement ni saut de dent sous l’effort simulé. Les quatre vis de même pas avancent ensemble. **La table initialement horizontale reste horizontale.**

### Q1.16

#### Solution

Le serveur gère automatiquement le trafic, les missions et les échanges avec les périphériques. Le client assure l’affichage et les commandes de l’opérateur (DT1 et DT5).

```text
Tâche du DR1                           Serveur   Client
------------------------------------   -------   ------
Gérer le trafic des TRANSCAR              ×
Gérer les automates PLC                   ×
Afficher les positions en temps réel               ×
Modifier le planning                               ×
Piloter un véhicule à distance                     ×
Gérer la charge des batteries             ×
Affecter une mission aux véhicules        ×
```

### Q1.17

#### Solution

L’opération ET logique entre l’adresse 10.1.114.129 et le masque 255.255.255.128 conserve les 25 premiers bits et annule les 7 autres.

```text
DR1              Octet 1   Octet 2   Octet 3   Octet 4
--------------  --------  --------  --------  --------
Premier hôte    00001010  00000001  01110010  10000001
Masque          11111111  11111111  11111111  10000000
ET logique      00001010  00000001  01110010  10000000
Réseau décimal        10         1       114       128
```

**L’adresse du réseau LAN est 10.1.114.128/25.**

### Q1.18

#### Solution

Le masque réserve 7 bits aux hôtes. On déduit des combinaisons possibles l’adresse du réseau et celle de diffusion.

$$N_{\max}=2^{32-25}-2$$

$$\boxed{N_{\max}=126\ \text{hôtes}}$$

Les adresses utilisables vont de 10.1.114.129 à 10.1.114.254 incluses.

### Q1.19

#### Solution

Le premier appareil est le point d’accès 01 (**10.1.114.129**) et le dernier le TRANSCAR n° 8 (**10.1.114.218**). On suppose les adresses attribuées sans interruption. En comptant les deux extrémités de la plage, on obtient

$$N=218-129+1$$

$$\boxed{N=90\ \text{hôtes}}$$

### Q1.20

#### Solution

Les liaisons radio du DT1 relient aux points d’accès Wi-Fi **les TRANSCAR, le terminal mobile PDA et le PC portable de maintenance**.

### Q1.21

#### Solution

Le point d’accès Cisco Aironet 1242 prend en charge **WPA2 avec chiffrement CCMP** (DT7). L’authentification permet de réserver l’accès aux utilisateurs ou appareils autorisés et le chiffrement protège les données échangées par radio.

### Q1.22

#### Solution

- **Mobilité (1.5.2) respectée.** Les 42 bornes Wi-Fi du site permettent aux TRANSCAR de recevoir leurs missions et de transmettre leur état sans liaison filaire avec le serveur.
- **Adaptabilité (1.5.3) respectée.** Le réseau peut adresser les 126 hôtes demandés. Avec 90 adresses occupées, 36 restent disponibles pour l’extension.
- **Sécurité (1.5.1) réalisable sous condition.** Les bornes prennent en charge WPA2. La protection contre les connexions non autorisées suppose que l’authentification soit activée et les accès contrôlés. Le DT7 décrit les capacités des bornes sans attester leur configuration effective.

## Partie 2 — Vérifier la résistance de la passerelle pour le « TRANSCAR »

### Q2.1

#### Solution

La solution 1 correspond au cas C1 du formulaire, avec une poutre sur deux appuis et une charge ponctuelle au milieu. La flèche maximale en valeur absolue se trouve à mi-portée.

$$f_1=\frac{PL^3}{48EI}$$

$$f_1=\frac{6\,867\times10^3}{48\times2{,}1\times10^{11}\times3\times10^{-6}}\ \mathrm{m}$$

$$\boxed{f_1\approx0{,}227\ \mathrm{m}}$$

### Q2.2

#### Solution

La flèche maximale admissible pour 10 m de portée est

$$f_{\mathrm{adm}}=\frac{L}{300}$$

$$f_{\mathrm{adm}}\approx33{,}3\ \mathrm{mm}$$

```text
Solution             Flèche maximale   Exigence 1
------------------   ---------------   -------------
1 sans garde-corps            227 mm   Non respectée
2 avec garde-corps             30 mm   Respectée
3 contreventée                 10 mm   Respectée
```

**Les solutions 2 et 3 conviennent pour la flèche.** La troisième se déforme trois fois moins que la deuxième (DT8).

### Q2.3

#### Solution

Sur le modèle 3 déformé du DT8, la passerelle s’incurve vers le bas. La membrure inférieure s’allonge et la membrure supérieure se raccourcit. Les **barres 1 à 4 sont en traction** et les **barres 5 à 8 en compression**.

### Q2.4

#### Solution

- **Solution 2, 600 MPa.** Les plus fortes contraintes se situent aux angles des cadres, à la jonction des montants et des barres horizontales.
- **Solution 3, 230 MPa.** Les zones les plus sollicitées sont les nœuds du treillis, notamment aux extrémités des diagonales et à leur jonction centrale basse.

Les diagonales triangulent les cadres et transmettent les efforts par traction et compression. Le contreventement **réduit la flèche de 30 à 10 mm** et **abaisse la contrainte maximale de 370 MPa**, soit environ 62 %.

### Q2.5

#### Solution

La limite d’élasticité du DT9, exprimée en mégapascals, vaut

$$R_e=\frac{282\,685\,049}{10^6}\ \mathrm{MPa}$$

$$R_e\approx282{,}7\ \mathrm{MPa}$$

La contrainte maximale du modèle 3 vaut 230 MPa. La marge avant la limite d’élasticité est donc

$$\Delta\sigma=R_e-\sigma_{\max,3}$$

$$\boxed{\Delta\sigma\approx52{,}7\ \mathrm{MPa}}$$

La marge est positive. **La solution 3 respecte l’exigence 3** sous la charge étudiée.

### Q2.6

#### Solution

**On retient la solution 3, avec garde-corps et contreventement.** La première dépasse la flèche admissible. La deuxième satisfait au critère de flèche mais ses 600 MPa dépassent la limite d’élasticité. La troisième satisfait aux trois exigences pour un seul TRANSCAR. Sa flèche est de 10 mm, sa contrainte maximale est la plus faible des deux modèles comparés au DT9 et elle reste dans le domaine élastique.

**Ces exigences ne suffisent pas à dimensionner l’ouvrage réel.** Il faut encore fixer une marge de sécurité, vérifier la stabilité des barres comprimées au flambement et examiner les efforts dynamiques et la fatigue dus aux passages répétés.

## Bilan

Le TRANSCAR s’arrête 2,75 m avant l’obstacle et peut effectuer 58 allers-retours complets. Les quatre vis de levage restent synchronisées. Le réseau offre 36 adresses supplémentaires sous l’hypothèse d’une attribution continue. La configuration effective de WPA2 reste à vérifier.

Les 300 m² boisés compensent les émissions annuelles de la flotte, mais la consommation dépasse le seuil annuel imprimé au DT2. Pour le franchissement, la passerelle contreventée présente une flèche de 10 mm et une contrainte maximale de 230 MPa.
