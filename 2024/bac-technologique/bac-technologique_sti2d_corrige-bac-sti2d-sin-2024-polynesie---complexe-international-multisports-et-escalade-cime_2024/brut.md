# Bac technologique STI2D — Corrigé — Bac STI2D SIN 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4698b20c6aff2d73865b599c12e1a7946d843606#diff-ee2cdc1527369087358e704750bee65f722010c5cf873864ba9814d08738763e) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable porte sur le Complexe international multisports et escalade (CIME), dans l’Aube. Elle dure **4 heures** et comporte **39 questions** réparties en deux parties indépendantes.

La partie commune (12 points, 2 h 30) étudie le transport de la délégation, les poteaux de la charpente, la ventilation, le marquage lumineux et le réseau du bâtiment. La partie spécifique SIN (8 points, 1 h 30) porte sur la régulation de la température et l’envoi d’une alerte de maintenance par SMS.

## Partie commune (12 points)

## Partie 1 — Comment le complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1

#### Solution

- **Pilier environnemental.** Les circuits courts d’approvisionnement réduisent les distances parcourues par les matériaux et les émissions de CO₂ dues à leur transport.
- **Pilier sociétal.** L’aire multisports adaptée au handisport et les places accessibles en tribune ouvrent le complexe aux sportifs et aux spectateurs en situation de handicap.
- **Pilier économique.** L’accueil d’équipes en stage et de spectateurs lors des compétitions apporte des clients aux hôtels et restaurants locaux.

### Q1.2

#### Solution

Pour une distance $d$ en kilomètres et une consommation $c_{100}$ donnée pour 100 km, la quantité consommée par véhicule est proportionnelle à la distance.

$$
\begin{aligned}
C &= c_{100}\frac{d}{100}\\
C_{\text{car}} &= 30{,}5\times\frac{186}{100}\ \mathrm{L}\\
C_{\text{van}} &= 20{,}8\times\frac{186}{100}\ \mathrm{kWh}
\end{aligned}
$$

Pour un aller, **un car consomme 56,73 L de gazole et un van 38,688 kWh**, soit environ **38,69 kWh**.

### Q1.3

#### Solution

Pour $P$ personnes et $p$ places par véhicule, il faut arrondir le quotient à l’entier supérieur. Avec un prix unitaire $u$, le nombre de véhicules $n$ et le coût $K$ de l’aller s’écrivent

$$
\begin{aligned}
n &= \left\lceil\frac{P}{p}\right\rceil\\
K &= n\,C\,u.
\end{aligned}
$$

- **Cars.** Le quotient $91/61$ vaut environ 1,49. Il faut **2 cars**. Le gazole à 1,90 €/L coûte $2\times56{,}73\times1{,}90$, soit **215,57 €**.
- **Vans électriques.** Le quotient $91/7$ donne exactement **13 vans**. L’électricité à 0,2062 €/kWh coûte $13\times38{,}688\times0{,}2062$, soit **103,71 €**.

Les coûts sont arrondis au centime après calcul sur l’ensemble des véhicules.

### Q1.4

#### Solution

Un litre de gazole contient $h=9{,}82\ \mathrm{kWh}$ d’énergie finale. Avec un rendement de raffinage $\eta=0{,}94$, la consommation d’énergie primaire du car par kilomètre vaut

$$
\begin{aligned}
e_{\text{car}} &= \frac{c_{100}\,h}{100\,\eta}\\
&= \frac{30{,}5\times9{,}82}{100\times0{,}94}\\
&\approx 3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}.
\end{aligned}
$$

À pleine occupation, on divise la consommation kilométrique du véhicule par sa capacité $p$.

$$
\begin{aligned}
e_{\text{passager}} &= \frac{e}{p}\\
e_{\text{passager, car}} &= \frac{e_{\text{car}}}{61}\\
&\approx 0{,}0522\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}\\
e_{\text{passager, van}} &= \frac{0{,}71}{7}\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}\\
&\approx 0{,}1014\ \mathrm{kWh_{ep}\,km^{-1}\,passager^{-1}}.
\end{aligned}
$$

Les deux cars offrent 122 places aux **91 voyageurs de la délégation**. Il reste donc 31 places vides. La consommation moyenne des cars par voyageur et par kilomètre est donc $2e_{\text{car}}/91$, soit **0,0700 kWh d’énergie primaire**. Les treize vans sont pleins.

### Q1.5

#### Solution

Chaque véhicule parcourt 186 km, quel que soit son remplissage dans le modèle retenu. Le total pour la délégation s’obtient en multipliant la consommation kilométrique par la distance et le nombre de véhicules.

$$
\begin{aligned}
E_{\mathrm{ep}} &= n\,d\,e\\
E_{\text{cars}} &= 2\times186\times\frac{30{,}5\times9{,}82}{100\times0{,}94}\ \mathrm{kWh_{ep}}\\
E_{\text{cars}} &\approx 1\,185{,}29\ \mathrm{kWh_{ep}}\\
E_{\text{vans}} &= 13\times186\times0{,}71\ \mathrm{kWh_{ep}}\\
E_{\text{vans}} &= 1\,716{,}78\ \mathrm{kWh_{ep}}.
\end{aligned}
$$

Les **deux cars** prélèvent donc environ **531 kWh d’énergie primaire de moins** que les treize vans sur l’aller. En utilisant les consommations par place arrondies au millième dès la question 1.4, on trouve respectivement environ 1 180 et 1 710 kWh d’énergie primaire.

### Q1.6

#### Solution

Le facteur d’émission $f$ est donné par véhicule et par kilomètre. La masse émise pendant l’aller vaut $M=n\,d\,f$. Pour les cars, on obtient $2\times186\times1\,409$ grammes équivalent CO₂.

```text
Critère pour la délégation            2 cars       13 vans
Coût de l’énergie (€)                 215,57        103,71
Énergie primaire (kWh)              1 185,29      1 716,78
Émissions directes (kg éq. CO₂)       524,148         0
```

**Les vans électriques sont préférables pour le coût et les émissions directes à l’usage. Les cars consomment moins d’énergie primaire.** Le choix environnemental dépend du critère privilégié.

Pour réduire encore l’impact, on peut ajuster la capacité des véhicules à l’effectif et éviter les retours à vide. Un bilan sur le cycle de vie tiendrait aussi compte de la fabrication des véhicules et des batteries, ainsi que de la production de l’électricité de recharge.

## Partie 2 — Dans une démarche d’éco-conception, comment optimiser le choix des matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1

#### Solution

D’après le DT2, le pin massif permet de réaliser un poteau de 7 m au maximum. Le pin lamellé-collé, obtenu par assemblage de planches, permet d’atteindre 45 m. **Seul le lamellé-collé convient pour les 12 m demandés** parmi ces deux solutions.

### Q2.2

#### Solution

Pour une section constante $S$ exprimée en mm², une longueur $L$ de 12 m et une masse volumique $\rho$ en kg/m³, le volume en m³ puis la masse en kg s’obtiennent par

$$
\begin{aligned}
V &= S\times10^{-6}\times L\\
m &= \rho V.
\end{aligned}
$$

**DR1 — Volumes et masses des poteaux**

```text
Poteau              Section     Masse volumique    Volume      Masse
                      (mm²)             (kg/m³)      (m³)       (kg)
Bois lamellé-collé  120 000                 430     1,440      619,2
Acier HEA             8 000               7 850     0,096      753,6
Béton armé          160 000               2 500     1,920    4 800,0
```

Au kilogramme près, les masses à reporter sont **619 kg pour le bois, 754 kg pour l’acier et 4 800 kg pour le béton armé à ultra-haute performance**.

### Q2.3

#### Solution

La section au pied du poteau supporte la charge de tête $F=19\,600\ \mathrm{N}$ et le poids de tout le poteau. On prend $g\simeq10\ \mathrm{N/kg}$. En valeur absolue, la contrainte de compression maximale vaut

$$
\begin{aligned}
F_{\text{pied}} &= F+mg\\
\sigma &= \frac{F_{\text{pied}}}{S}.
\end{aligned}
$$

Avec la force en newtons et la section en mm², la contrainte s’exprime directement en MPa. Les valeurs du DR1 sont arrondies au centième.

- **Bois.** Le poids de 6 192 N porte l’effort à 25 792 N. Le quotient $25\,792/120\,000$ donne **0,21 MPa**.
- **Acier.** Le poids de 7 536 N porte l’effort à 27 136 N. Le quotient $27\,136/8\,000$ donne **3,39 MPa**.
- **Béton armé.** Le poids de 48 000 N porte l’effort à 67 600 N. Le quotient $67\,600/160\,000$ donne **0,42 MPa**.

### Q2.4

#### Solution

Avec un coefficient de sécurité de 2, la contrainte doit rester inférieure ou égale à la moitié de la limite élastique $\sigma_e$.

$$
\boxed{\sigma\leqslant\frac{\sigma_e}{2}}
$$

```text
Poteau      Limite élastique   Contrainte admissible   Contrainte au pied
                       (MPa)                   (MPa)                (MPa)
Bois                      32                    16                   0,21
Acier                    295                   147,5                 3,39
Béton armé                60                    30                   0,42
```

**Les trois poteaux satisfont au critère de compression simple.** Leur masse modifie la charge transmise aux fondations et leur fabrication présente des bilans carbone différents. Ces deux critères départagent les solutions admissibles.

### Q2.5

#### Solution

Le meilleur matériau reçoit 3 points par critère, le deuxième 2 et le troisième 1. On privilégie une masse faible, un rapport $\sigma_e/\sigma$ élevé et un bilan carbone faible.

Les deux premières colonnes numériques donnent la marge mécanique et le bilan en kg éq. CO₂ par tonne. Les quatre dernières correspondent aux points du DR2.

```text
Poteau       Marge    Bilan     Masse   Mécanique   Carbone   Total
Bois         148,9    −47,2       3         3          3        9
Acier         87,0   +2 211       2         1          1        4
Béton armé   142,0     +159       1         2          2        5
```

Les marges sont calculées avec les contraintes avant arrondi. Le classement global est **bois, béton armé, acier**.

### Q2.6

#### Solution

Le **bois lamellé-collé** obtient **9 points sur 9**, contre 5 pour le béton et 4 pour l’acier. Le poteau de 619,2 kg est le plus léger et présente la plus grande marge en compression. Son bilan carbone est le plus favorable, y compris à l’échelle du poteau. En multipliant le bilan par tonne par la masse en tonnes, on trouve environ −29 kg éq. CO₂ pour le bois, +763 pour le béton et +1 666 pour l’acier. **Le choix du bureau d’étude est justifié** dans le modèle étudié.

## Partie 3 — Comment assurer efficacement le renouvellement d’air du bâtiment « CIME » ?

### Q3.1

#### Solution

Le DT3 prescrit 25 m³/h par sportif, remplaçants compris, et 18 m³/h par spectateur. Pour $n_j$ sportifs et $n_s$ spectateurs, le débit nécessaire en m³/h est

$$
Q=25n_j+18n_s.
$$

**DR3 — Débits d’air neuf en m³/h**

```text
Discipline     Sportifs   Débit joueurs   Public   Débit public    Total
Tennis double      4            100          500        9 000      9 100
Basket            17            425          500        9 000      9 425
Handball          14            350          500        9 000      9 350
Escalade           4            100        3 000       54 000     54 100
```

Les effectifs du DT3 comprennent 5 joueurs et 12 remplaçants au basket, 7 joueurs et 7 remplaçants au handball.

En simple, le tennis demanderait 9 050 m³/h. L’escalade avec les tribunes étendues impose le débit maximal. **Le débit d’air neuf retenu est de 54 100 m³/h.**

### Q3.2

#### Solution

Pour tenir compte des pertes de charge, le débit de dimensionnement est porté à 60 000 m³/h. Le plus grand modèle du DT4, le SIE20, fournit 20 000 m³/h.

$$
\begin{aligned}
n_{\min} &= \left\lceil\frac{Q_{\text{dimensionnement}}}{Q_{\text{max par caisson}}}\right\rceil\\
&= \left\lceil\frac{60\,000}{20\,000}\right\rceil\\
&= 3.
\end{aligned}
$$

Il faut donc **trois caissons SIE20 en parallèle**, de dimensions extérieures 2 556 × 940 × 605 mm chacun.

### Q3.3

#### Solution

Dans un caisson, l’air traverse la section intérieure de largeur $l$ et de hauteur $h$. Le débit $Q_c$ en m³/h est divisé par 3 600 pour obtenir des m³/s.

$$
\begin{aligned}
S &= l h\\
&= 2{,}550\times0{,}935\ \mathrm{m^2}\\
&= 2{,}38425\ \mathrm{m^2}\\
v &= \frac{Q_c}{3\,600\,S}\\
&= \frac{20\,000}{3\,600\times2{,}38425}\ \mathrm{m/s}\\
&\approx 2{,}33\ \mathrm{m/s}.
\end{aligned}
$$

**La vitesse de 2,33 m/s est inférieure à la limite de 4 m/s** fixée par le DT5 pour une salle de sport. Aucune gêne sonore liée à une vitesse excessive de l’air n’est donc attendue pendant les rencontres.

### Q3.4

#### Solution

On choisit le **filtre A7, classe PM2,5**, de dimensions 2 550 × 935 × 600 mm. Sa face correspond au passage d’air du caisson. Il admet 22 500 m³/h pour 20 000 m³/h demandés et sa perte de charge initiale de 85 Pa reste sous le plafond de 100 Pa.

D’après les seuils du DT6, le filtre A7 traite la fraction de magnésie comprise entre 2,5 et 10 µm qui échapperait au filtre A5 de classe PM10. Le filtre plus fin UF7 imposerait 120 Pa. **La rétention de toutes les particules de moins de 2,5 µm n’est pas établie.**

### Q3.5

#### Solution

La **centrale de traitement de l’air (CTA) équipée de trois SIE20 et d’un filtre A7 par caisson** offre 60 000 m³/h pour un besoin maximal de 54 100 m³/h. Elle satisfait aux critères de débit, de vitesse d’air et de perte de charge initiale tout en filtrant une partie des poussières fines de magnésie.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1

#### Solution

Les rubans de diodes électroluminescentes (DEL) encastrés dans le sol permettent de **n’afficher que les lignes du sport sélectionné**. Les joueurs et le public identifient plus facilement les limites du terrain. La commande permet de changer rapidement de discipline et le revêtement diffuse la lumière sans éblouir les sportifs.

### Q4.2

#### Solution

Le DT7 donne 320 DEL par mètre et 8 W par mètre. Les rubans de 5 m se découpent tous les 5 cm. Le DT8 donne une puissance nominale de 400 W par bloc de 24 V. On obtient les quantités suivantes pour une longueur $L$ en mètres.

$$
\begin{aligned}
N_{\text{DEL}} &= 320L\\
n_{\text{rubans entiers à prévoir}} &= \left\lceil L/5\right\rceil\\
P &= 8L\ \mathrm{W}\\
n_{\text{blocs}} &= \left\lceil P/(400\ \mathrm{W})\right\rceil.
\end{aligned}
$$

**DR4 — Dimensionnement de chaque tracé séparément**

```text
Sport      Longueur     DEL      Rubans de 5 m      Puissance   Blocs
                (m)   posées    utilisés  entiers          (W)   24 V
Foot            156   49 920      31,2       32          1 248      4
Basket          258   82 560      51,6       52          2 064      6
Hand            217   69 440      43,4       44          1 736      5
Tennis          147   47 040      29,4       30          1 176      3
```

La colonne « utilisés » indique l’équivalent de la longueur posée en rubans de 5 m. La colonne « entiers » donne le nombre de rouleaux à prévoir avant découpe. Il faut respectivement **4, 6, 5 et 3 blocs**.

La puissance correspond à la longueur effectivement éclairée. Les fractions de ruban inutilisées restent disponibles comme chutes.

### Q4.3

#### Solution

Sur le DT10, la résistance de rappel de 10 kΩ relie la sortie au +5 V quand le contact est ouvert. La fermeture du contact relie directement ce point à la masse.

- **Bouton relâché.** La tension $V_{\text{Stop}}$ vaut **5 V** et le niveau logique $NL_{\text{Stop}}$ vaut **1**.
- **Bouton appuyé.** La tension $V_{\text{Stop}}$ vaut **0 V** et le niveau logique $NL_{\text{Stop}}$ vaut **0**.

La commande Stop est **active au niveau bas**.

### Q4.4

#### Solution

Dans le premier losange vide du DR5, inscrire `X = 0 ?`, puis reporter les tests des boutons dans les quatre losanges suivants. Sous chaque case préremplie d’allumage du voyant, inscrire l’allumage des rubans du sport choisi, puis `X ← 1`. Dans l’algorigramme d’interruption, les deux cases vides reçoivent l’extinction des rubans et `X ← 0`.

```text
Programme principal
  Éteindre les rubans de toutes les aires
  X ← 0
  Autoriser les interruptions externes
  Tant que vrai
    Tant que X = 0
      Si BP Foot appuyé
        Allumer la DEL Foot
        Allumer les rubans DEL du foot fauteuil
        X ← 1
      Sinon si BP Basket appuyé
        Allumer la DEL Basket
        Allumer les rubans DEL du basket fauteuil
        X ← 1
      Sinon si BP Hand appuyé
        Allumer la DEL Hand
        Allumer les rubans DEL du hand fauteuil
        X ← 1
      Sinon si BP Tennis appuyé
        Allumer la DEL Tennis
        Allumer les rubans DEL du tennis fauteuil
        X ← 1
      Fin si
    Fin tant que
  Fin tant que
```

```text
Interruption sur appui de BP Stop
  Éteindre toutes les DEL du pupitre
  Éteindre les rubans de toutes les aires
  X ← 0
  Revenir au programme principal
```

**Une sélection verrouille le tracé jusqu’à l’appui sur Stop.** Sans appui sur un bouton de sport, le programme recommence les tests.

### Q4.5

#### Solution

Pour diminuer le nombre de blocs, on peut **augmenter la puissance disponible par bloc à 24 V**, ce qui suppose de changer de gamme puisque le constructeur du DT8 s’arrête à 400 W. À gamme inchangée, on peut diminuer la puissance linéique des rubans à éclairement suffisant.

Un **écran tactile** affichant un aperçu du terrain, le sport sélectionné et une commande d’extinction permettrait de piloter le plancher.

## Partie 5 — Comment le réseau informatique contribue au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

### Q5.1

#### Solution

Le sous-réseau `172.16.3.0/24` a pour masque `255.255.255.0`. On conserve les trois premiers octets et on attribue un dernier octet distinct compris entre 1 et 254 à chacun des six équipements.

```text
Équipement                                Adresse IPv4 proposée
Automate de traitement de l’air           172.16.3.10
Automate de chauffage                     172.16.3.20
Automate du plancher lumineux             172.16.3.30
Automate d’éclairage                      172.16.3.40
Automate de contrôle d’accès              172.16.3.50
Console de supervision des automates      172.16.3.60
```

### Q5.2

#### Solution

Les 8 bits de la partie hôte donnent 256 combinaisons. On retire l’adresse du réseau `172.16.3.0`, celle de diffusion `172.16.3.255` et les six adresses affectées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^{32-24}-2-N_{\text{affectées}}\\
&= 256-2-6\\
&= 248.
\end{aligned}
$$

Il reste **248 adresses IPv4 disponibles**.

### Q5.3

#### Solution

La caméra de l’accueil a l’adresse `172.16.2.1`. Un ET logique bit à bit avec le masque donne l’adresse du réseau de sécurité.

```text
Adresse    10101100.00010000.00000010.00000001
Masque     11111111.11111111.11111111.00000000
ET         10101100.00010000.00000010.00000000
```

Le réseau est **`172.16.2.0/24`**. En mettant les huit bits de la partie hôte à 1, on obtient l’adresse de diffusion **`172.16.2.255`**.

### Q5.4

#### Solution

Le technicien émet la requête ICMP. On relève donc les adresses **source** de la trame du DT13.

- Les six octets de `0006` à `000B` donnent l’adresse MAC **`54-BF-64-87-72-97`**.
- Les quatre octets de `001A` à `001D` donnent l’adresse IPv4 hexadécimale **`AC-10-01-0A`**.

En base 16, `AC` représente $10\times16+12$, soit 172. Les trois octets suivants valent respectivement 16, 1 et 10. L’ordinateur du technicien a donc pour adresse IPv4 **`172.16.1.10`**.

### Q5.5

#### Solution

Les trois sous-réseaux en `/24` partagent un segment Ethernet. En l’absence de routage entre eux, seules les machines d’un même sous-réseau communiquent directement en IPv4.

**DR6 — Matrice de communication locale**

```text
Équipement                Ordinateur     Console     Console des
                          de l’accueil   vidéo       automates
Imprimante                    OUI          NON           NON
Serveur de stockage vidéo     NON          OUI           NON
Automate d’éclairage          NON          NON           OUI
```

La ligne supplémentaire « Passerelle Internet » du DR6 corrigé indique **OUI / OUI / OUI**. Cette ligne suppose un accès configuré pour les trois sous-réseaux. L’adresse `172.16.0.254/16` figurant sur le DT12 est extérieure aux trois préfixes `/24` des postes. Son seul masque ne suffit donc pas à établir cette accessibilité.

## Partie spécifique — Systèmes d’information et numérique (8 points)

## Partie A — Comment élaborer une loi de commande permettant d’optimiser le confort thermique ?

### QA.1

#### Solution

Le capteur de la chaîne d’acquisition est le **LM35**. Les documents DTS1 et DTS2 précisent sa plage de mesure, sa précision et sa sensibilité.

- L’étendue de mesure va de **−50 °C à +150 °C**.
- La précision annoncée à 25 °C est **±0,5 °C**.
- La sensibilité vaut **10 mV/°C**, soit 0,010 V/°C.

La tension $V_{s1}$ en volts dépend de la température ambiante $T_{\mathrm{amb}}$ en degrés Celsius selon la loi

$$
\boxed{V_{s1}=0{,}010\,T_{\mathrm{amb}}}
$$

Aux deux extrémités de la plage, le capteur fournit respectivement **−0,500 V et +1,500 V**.

### QA.2

#### Solution

L’adaptateur amplifie la tension du LM35 et lui ajoute un décalage. D’après les DTS2 et DTS3, la tension de sortie en volts se calcule ainsi.

$$
\begin{aligned}
V_{s2} &= 2{,}5\,V_{s1}+1{,}25\\
&= 0{,}025\,T_{\mathrm{amb}}+1{,}25.
\end{aligned}
$$

**DRS1 — Points des deux droites à tracer**

```text
Température (°C)     −50       0      50     100     150
Vs1 (V)            −0,50    0,00    0,50    1,00    1,50
Vs2 (V)             0,00    1,25    2,50    3,75    5,00
```

On place la température en abscisse et les tensions en ordonnée. On relie les points pleins pour la sortie du capteur et les points creux pour la sortie de l’adaptateur.

```text
    V            ↑
  5,0            ┤                             ○  Vs2
                 │                           ○
  4,5            ┤                         ○
                 │                       ○
  4,0            ┤                     ○
                 │                   ○
  3,5            ┤                 ○
                 │               ○
  3,0            ┤             ○
                 │           ○
  2,5            ┤         ○
                 │       ○
  2,0            ┤     ○
                 │   ○
  1,5            ┤ ○                           ●  Vs1
                 ○                        ●
  1,0          ○ ┤                   ●
             ○   │              ●
  0,5      ○     ┤         ●
         ○       │    ●
  0,0  ○─────────●─────────┼─────────┼─────────┼──→ T (°C)
            ●    │
 -0,5  ●         ┤
      -50        0        50        100       150
```

**La droite du capteur passe par l’origine et celle de l’adaptateur couvre toute l’entrée de 0 à 5 V du convertisseur.**

### QA.3

#### Solution

Le convertisseur analogique-numérique (CAN) fournit des codes sur 10 bits, de 0 à 1 023. Avec la convention du sujet, son quantum vaut

$$
\begin{aligned}
q &= \frac{V_{\mathrm{ref}}}{2^n-1}\\
&= \frac{5\,000}{1\,023}\ \mathrm{mV}\\
&\approx 4{,}89\ \mathrm{mV}.
\end{aligned}
$$

On utilise le quantum non arrondi et la partie entière du quotient.

$$
N=\left\lfloor\frac{1\,023\,V_{s2}}{5}\right\rfloor
$$

**DRS2 — Conversion de la température**

```text
Tamb (°C)   Vs1 (V)   Vs2 (V)   N décimal   b9 … b0      N hexadécimal
     8        0,080     1,450      296      0100101000        128
    18        0,180     1,700      347      0101011011        15B
    23        0,230     1,825      373      0101110101        175
```

La plage de 200 °C est répartie sur 1 023 intervalles.

$$
\begin{aligned}
q_T &= \frac{T_{\max}-T_{\min}}{2^n-1}\\
&= \frac{150-(-50)}{1\,023}\ {}^\circ\mathrm{C}\\
&\approx 0{,}196\ {}^\circ\mathrm{C}.
\end{aligned}
$$

**Un pas de conversion vaut environ 0,2 °C. La résolution du CAN est suffisante pour le critère de ±0,5 °C.** La vérification de la précision globale demanderait aussi de tenir compte des erreurs du capteur et de l’adaptateur.

### QA.4

#### Solution

La consigne est de 18 °C et la bande proportionnelle de 3 °C. Le chauffage est à pleine commande jusqu’à 15 °C. Entre 15 et 18 °C, le rapport cyclique du signal de modulation de largeur d’impulsion (MLI) décroît linéairement. Il est nul à partir de 18 °C. Dans la bande, les relations du DTS4 s’écrivent avec $\alpha$ exprimé entre 0 et 1.

$$
\begin{aligned}
\alpha &= \frac{T_{\mathrm{cons}}-T_{\mathrm{amb}}}{\mathrm{BP}}\\
V_{s6} &= 10\,\alpha\ \mathrm{V}.
\end{aligned}
$$

**DRS3 — Conversion MLI / tension**

```text
Température (°C)   Rapport cyclique de s3   Tension de s6 (V)
       14                100 %                   10
       16                 66,67 %                 6,67
       18                  0 %                    0
```

À 16 °C, la commande vaut exactement les deux tiers de sa valeur maximale.

### QA.5

#### Solution

Un enregistrement toutes les 15 minutes donne quatre enregistrements par heure. Le DTS5 indique un en-tête de 45 octets et des lignes de 28 octets, fins de ligne incluses. Pour une année de 365 jours, on obtient

$$
\begin{aligned}
N_{\text{an}} &= \frac{60}{15}\times24\times365\\
&= 35\,040\\
S_1 &= S_{\text{en-tête}}+N_{\text{an}}S_{\text{ligne}}\\
&= 45+35\,040\times28\\
&= 981\,165\ \text{octets}.
\end{aligned}
$$

Le fichier `températures.csv` contient donc **35 040 relevés et occupe 981 165 octets** à la fin de la première année. Le sujet limite un fichier FAT32 à 4 Go, même sur une carte de 8 Go. L’en-tête n’est écrit qu’une fois.

$$
\begin{aligned}
n_{\text{ans}} &= \left\lfloor\frac{S_{\max}-S_{\text{en-tête}}}{N_{\text{an}}S_{\text{ligne}}}\right\rfloor\\
&= \left\lfloor\frac{4\times10^9-45}{35\,040\times28}\right\rfloor\\
&= 4\,076.
\end{aligned}
$$

La limite de taille autorise théoriquement **4 076 années complètes** de 365 jours.

### QA.6

#### Solution

D’après le DTS6, la régulation tout ou rien commute entre 0 et 100 % de puissance. La température oscille entre **17 et 19 °C** autour des 18 °C demandés.

En régulation proportionnelle, la puissance diminue progressivement dès 15 °C et se stabilise vers 10 %. L’écart statique est de 0,3 °C, soit une température stabilisée de **17,7 °C**. Cette puissance résiduelle compense les pertes thermiques du bâtiment.

**La régulation proportionnelle améliore le confort en limitant les fluctuations et les commutations.** Elle demande un réglage de la bande proportionnelle et laisse subsister un petit écart à la consigne. Une action intégrale permettrait de le résorber.

## Partie B — Comment mettre en œuvre un système de communication fiable pour avertir le service maintenance d’une défaillance technique ?

### QB.1

#### Solution

Le DTS7 indique que le terminal Siemens TC35i est un appareil GSM bibande.

- Sur la bande **900 MHz**, la puissance de sortie est de **2 W**.
- Sur la bande **1 800 MHz**, elle est de **1 W**.

Le microcontrôleur pilote le terminal par **commandes AT**. Les signaux TX3 et RX2 du terminal utilisent une **liaison série asynchrone RS-232**.

### QB.2

#### Solution

- **État de la SIM et saisie du PIN.** La commande `AT+CPIN?` interroge la carte. Si elle réclame le PIN, `AT+CPIN="1234"` lui fournit le code d’exemple du DTS11.
- **Format du SMS.** La commande `AT+CMGF=1` sélectionne le mode texte.
- **Jeu de caractères.** La commande `AT+CSCS="GSM"` sélectionne l’alphabet GSM. Le DTS11 omet les guillemets autour du paramètre chaîne `"GSM"`.
- **Envoi du SMS.** La commande `AT+CMGS="+33XXXXXXXXX"` indique le destinataire. Elle est suivie du texte du message puis de la validation par Ctrl+Z.

Les `X` représentent les chiffres du numéro du destinataire.

### QB.3

#### Solution

En ASCII, A se code `41` en hexadécimal et T se code `54`. La liaison envoie le bit de poids faible en premier, avec un bit de départ à 0, huit bits de données, aucune parité et un bit d’arrêt à 1.

```text
Caractère   Octet de b7 à b0    Départ   Données de b0 à b7    Arrêt
    A          01000001            0         10000010            1
    T          01010100            0         00101010            1
```

**DRS4 — Chronogramme de la commande AT**

Chaque case dure un temps de bit. R désigne le repos, D le départ, 0 à 7 les indices des bits de données et F le bit d’arrêt. Les deux trames se suivent sans intervalle supplémentaire.

```text
             ┌───────────── A ─────────────┬───────────── T ─────────────┐
Champ      R  D  0  1  2  3  4  5  6  7  F  D  0  1  2  3  4  5  6  7  F  R
Bit        1  0  1  0  0  0  0  0  1  0  1  0  0  0  1  0  1  0  1  0  1  1
TX1  5 V  ───┐  ┌──┐              ┌──┐  ┌──┐        ┌──┐  ┌──┐  ┌──┐  ┌─────
     0 V     └──┘  └──────────────┘  └──┘  └────────┘  └──┘  └──┘  └──┘

TX2 +10 V    ┌──┐  ┌──────────────┐  ┌──┐  ┌────────┐  ┌──┐  ┌──┐  ┌──┐
    -10 V ───┘  └──┘              └──┘  └──┘        └──┘  └──┘  └──┘  └─────
```

Sur TX1, les valeurs logiques 0 et 1 correspondent à 0 V et 5 V. Sur TX2, elles correspondent respectivement à +10 V et −10 V. Avec le débit $D=9\,600\ \mathrm{bit/s}$, les durées sont

$$
\begin{aligned}
\Delta t_{\text{bit}} &= \frac{1}{D}\\
&\approx 104{,}17\ \mathrm{\mu s}\\
\Delta t_{\text{trame A}} &= \frac{1+8+1}{D}\\
&\approx 1{,}042\ \mathrm{ms}\\
\Delta t_{\text{AT}} &= \frac{2\times10}{D}\\
&\approx 2{,}083\ \mathrm{ms}.
\end{aligned}
$$

**La transmission des deux seuls caractères A et T dure environ 2,08 ms.**

### QB.4

#### Solution

Pour le tracé du DRS5, on note $b_i$ le bit original du créneau $i$. Le niveau initial avant le premier créneau est 0. Le résultat du OU exclusif vaut 1 lors d’un changement de niveau.

$$
x_i=b_i\oplus b_{i-1}
$$

**DRS5 — Séquence et tracé de la porteuse, de gauche à droite**

```text
Créneau        1    2    3    4    5    6    7    8    9   10   11
Bit original   0    1    1    0    1    0    0    1    1    0    1
Bit précédent  0    0    1    1    0    1    0    0    1    1    0
Après XOR      0    1    0    1    1    1    0    1    0    1    1
XOR      1        ┌────┐    ┌──────────────┐    ┌────┐    ┌─────────
         0   ─────┘    └────┘              └────┘    └────┘
Arches GMSK    ∪    ∩∪   ∩    ∪∩   ∪∩   ∪∩   ∪    ∩∪   ∩    ∪∩   ∪∩
```

La séquence modifiée est **`01011101011`**. Dans le modèle graphique du sujet, `∩` représente une demi-sinusoïde positive et `∪` une demi-sinusoïde négative. Sur chaque créneau, on trace **une demi-période pour 0, une période pour 1**, à amplitude constante. Le signal part de zéro vers le minimum et les arches se raccordent sans saut de phase.

### QB.5

#### Solution

Les sept cases grisées du DRS6 sont les arguments des appels ci-dessous. Le numéro est représenté par le gabarit du DTS11.

Dans `setup()`, on complète les quatre commandes qui suivent l’initialisation des deux ports à 9 600 bit/s.

```cpp
TC35iSerial.println("AT");
updateTC35iSerial();
TC35iSerial.println("AT+CPIN=\"1234\"");
updateTC35iSerial();
delay(4000);
TC35iSerial.println("AT+CMGF=1");
updateTC35iSerial();
TC35iSerial.println("AT+CSCS=\"GSM\"");
updateTC35iSerial();
```

Dans `loop()`, lorsque la lecture de D4 indique un défaut (`stateDefaultCTA == 1`), les trois appels à compléter se placent après la remise à zéro de la variable.

```cpp
TC35iSerial.println("AT+CMGS=\"+33XXXXXXXXX\"");
updateTC35iSerial();
TC35iSerial.println("Dysfonctionnement de la centrale de traitement de l'air");
updateTC35iSerial();
TC35iSerial.write(26);
updateTC35iSerial();
```

Les guillemets échappés délimitent le PIN, le jeu de caractères et le numéro dans les commandes transmises. **L’octet de valeur décimale 26 représente Ctrl+Z et valide l’envoi du SMS.**

### QB.6

#### Solution

La liaison à 9 600 bit/s est configurée en **8N1**, sans bit de parité ni contrôle de flux. Une inversion d’un bit de données peut laisser le départ et l’arrêt corrects et modifier la commande ou le message sans être détectée.

**Une fiabilité accrue est souhaitable** pour que la maintenance soit prévenue d’une panne de CTA. Si les deux extrémités le permettent, on peut activer la même parité paire ou impaire sur chacune. Elle détecte un nombre impair d’inversions dans le mot protégé, sans corriger les erreurs. Le microcontrôleur peut aussi vérifier les réponses du terminal et prévoir une nouvelle tentative en cas d’échec signalé.

## Bilan

Les **treize vans** minimisent la facture d’énergie et les émissions directes du trajet. Les **deux cars** utilisent moins d’énergie primaire. Le **bois lamellé-collé** arrive en tête du classement des poteaux. Trois caissons **SIE20 avec filtres A7** répondent au besoin de ventilation.

Le plancher affiche un seul tracé à la fois, avec un maximum de **six blocs** pour le basket. Les trois sous-réseaux locaux séparent les usages. La CTA se stabilise vers **17,7 °C** avec la commande proportionnelle. En cas de défaut, le microcontrôleur demande l’envoi d’un SMS au TC35i. Le contrôle des réponses du terminal complète utilement la vérification de la transmission série.
