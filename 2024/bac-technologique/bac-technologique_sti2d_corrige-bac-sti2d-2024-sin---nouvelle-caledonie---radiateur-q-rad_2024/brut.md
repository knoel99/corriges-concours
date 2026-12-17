# Bac technologique STI2D — Corrigé — Bac STI2D 2024 SIN - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ece81f38c518568cd97a11ca715e67bd0a599daf#diff-0dab352054b07782ab9f73f2b0c2790406d01afd0ea32d7f74310d308f8edd45) |

## Présentation du sujet

Le Q.RAD exécute des calculs pour des entreprises et chauffe un logement avec la chaleur dégagée par ses processeurs. L’étude porte sur un parc de **240 radiateurs**.

L’épreuve de 4 h comprend **29 questions**. La partie commune (12 points, 2 h 30) porte sur l’innovation, la régulation thermique et les choix économiques et environnementaux. La partie spécifique SIN (8 points, 1 h 30) vérifie les capacités de calcul et de transmission du parc, puis étudie l’affichage de la qualité de l’air sur un smartphone.

## Partie commune (12 points)

*Le radiateur numérique Q.RAD, une solution de chauffage innovante*

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1
#### Solution

- **Environnement.** La chaleur des processeurs sert à chauffer les bâtiments. Déporter une partie des calculs dans les logements réduit les besoins en centres de données et en refroidissement de ces centres.
- **Société.** Les occupants bénéficient d’une chaleur douce et silencieuse. Ils peuvent ajuster la température sur place ou à distance.
- **Économie.** L’exploitant vend des heures de calcul aux entreprises à un tarif compétitif et rembourse aux occupants l’électricité consommée par les radiateurs.

### Q1.2
#### Solution

Dans le DR1.1, le signe « + » indique l’appareil le plus avantageux pour le critère considéré, « − » le moins avantageux et « = » une égalité.

| Critère | Q.RAD | Radiateur basse consommation |
|---|---|---|
| Puissance de chauffe disponible | − (500 W) | + (1 500 W) |
| Chaleur douce | = | = |
| Pilotage à distance | = | = |
| Surface moyenne chauffée | + (20,5 m²) | − (17 m²) |
| Économies pour l’occupant | + (électricité remboursée) | − (électricité à sa charge) |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

Les surfaces moyennes correspondent aux milieux des plages de surfaces annoncées.

$$
S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}
$$

$$
\begin{aligned}
S_{\mathrm{Q.RAD}} &= \frac{14+27}{2}\ \mathrm{m^2} \\
                    &= 20{,}5\ \mathrm{m^2} \\
S_{\mathrm{inertie}} &= \frac{15+19}{2}\ \mathrm{m^2} \\
                      &= 17\ \mathrm{m^2}
\end{aligned}
$$

La pièce de 24 m² entre uniquement dans la plage du Q.RAD. **Le Q.RAD couvre une surface moyenne supérieure et le chauffage est gratuit pour l’occupant après remboursement.** Les économies sur la facture peuvent amortir le surcoût d’achat. Le remboursement seul ne permet pas de chiffrer une économie d’énergie.

### Q1.3
#### Solution

Dans le DR1.2, la fonction **« convertir » revient au processeur** de la carte mère, qui dégage de la chaleur en effectuant les calculs. **« Transmettre » revient au dissipateur**, qui cède cette chaleur à la pièce.

### Q1.4
#### Solution

Les quatre flèches repérées sur le DR1.2 indiquent les flux **à l’entrée** des fonctions.

| Fonction | Alimenter | Distribuer | Convertir | Transmettre |
|---|---|---|---|---|
| Nature du flux entrant | Électrique | Électrique | Électrique | Thermique |

**Le flux devient thermique en sortie du processeur** et le reste jusqu’au local à chauffer.

### Q1.5
#### Solution

Je retiens une **innovation de rupture dans le service proposé**. Le radiateur devient une unité de calcul décentralisée. La vente des calculs finance le chauffage des occupants. Du seul point de vue du chauffage électrique, on peut aussi défendre une **innovation incrémentale** car on conserve le service de chauffage réglable en valorisant l’électricité consommée pour un second usage.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1
#### Solution

Le bloc « Conduction 1 » du mur 2 (DT1.5) utilise **la surface du mur** en m² (`long_mur*haut_mur`), **l’épaisseur du béton** en m (`larg_beton`) et **sa conductivité thermique** en W/(m·K) (`coef_cond_beton`).

### Q2.2
#### Solution

Pour la fenêtre seule, la surface vaut le produit de la hauteur par la largeur.

$$
\begin{aligned}
S &= h\,l \\
  &= 1{,}1\times 1{,}7\ \mathrm{m^2} \\
  &= \boxed{1{,}87\ \mathrm{m^2}}
\end{aligned}
$$

Le bloc modélise une vitre. Il faut donc inscrire **1,87 m²** dans `Area` et **0,04 m** dans `Thickness`. Le champ de conductivité conserve `coef_cond`.

### Q2.3
#### Solution

Sur le DT1.7, la température extérieure passe d’un minimum voisin de 3,5 °C le matin à près de 20 °C l’après-midi. La température intérieure varie seulement d’environ 18 à 19,5 °C. **Elle reste proche de la consigne tracée, voisine de 19 °C**, avec un léger dépassement l’après-midi. Le besoin annoncé est de 19,5 °C.

À écart de température fixé, la puissance thermique traversant une paroi plane vaut en valeur absolue

$$
\Phi=\frac{\lambda S}{e}\,\lvert\Delta T\rvert
$$

| Paramètre du DR1.3 | Évolution | Justification |
|---|:---:|---|
| Conductivité thermique $\lambda$ | **−** | Un matériau moins conducteur laisse passer moins de chaleur. |
| Épaisseur $e$ | **+** | Une plus grande épaisseur augmente la résistance thermique. |
| Surface $S$ | **−** | Une surface vitrée plus petite réduit le flux à travers le vitrage. |

### Q2.4
#### Solution

Après lecture de la température ambiante et de la consigne, on calcule l’écart signé.

$$
\varepsilon=\theta_c-\theta_a
$$

Le DR1.4 se complète par les tests successifs suivants.

| Test | Branche « oui » | Branche « non » |
|---|---|---|
| $\varepsilon>2\,^\circ\mathrm{C}$ | $F_u=F_{\max}$ | Test suivant |
| $\varepsilon>1\,^\circ\mathrm{C}$ | $F_u=0{,}8F_{\max}$ | Test suivant |
| $\varepsilon>0{,}5\,^\circ\mathrm{C}$ | $F_u=0{,}6F_{\max}$ | $F_u=0{,}4F_{\max}$ |

Chaque affectation mène à la fin de l’algorigramme. **Le minimum de 40 % s’applique aussi lorsque la pièce est plus chaude que la consigne.**

### Q2.5
#### Solution

Pour compléter le DR1.5, on retranche la température ambiante de la consigne à chaque instant et on applique les tests de Q2.4.

| Heure | Consigne (°C) | Ambiance (°C) | Écart (°C) | Fréquence en % du maximum |
|---|---:|---:|---:|---:|
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 |
| 7 h 15 | 19,5 | 17,3 | 2,2 | 100 |
| 7 h 45 | 19,5 | 18,5 | 1 | 60 |
| 8 h | 19,5 | 19 | 0,5 | 40 |
| 8 h 30 | 19,5 | 19,5 | 0 | 40 |
| 9 h | 16,5 | 19,7 | −3,2 | 40 |
| 9 h 30 | 16,5 | 19,2 | −2,7 | 40 |
| 10 h 30 | 16,5 | 17,5 | −1 | 40 |

**Chronogramme de 6 h à 11 h** (lecture graphique)

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └───────────────────────────────────
      06:00  06:45       07:45                                11:00
                   ≈07:20   08:00
```

Après le passage à 100 % à 6 h 45, la consigne reste à 19,5 °C. La température ambiante atteint successivement 17,5 °C, 18,5 °C et 19 °C. La commande descend donc à 80 % vers 7 h 20, à 60 % vers 7 h 45 et à 40 % vers 8 h. **Le palier à 40 % prédomine**, de 6 h à 6 h 45 puis de 8 h à 11 h, soit environ 3 h 45.

### Q2.6
#### Solution

Pour un Q.RAD de puissance moyenne 425 W, les 5 000 h de calcul du film demandent l’énergie

$$
\begin{aligned}
E &= P_{\mathrm{moy}}\,t \\
  &= 0{,}425\times5\,000\ \mathrm{kWh} \\
  &= \boxed{2\,125\ \mathrm{kWh}}
\end{aligned}
$$

Avec la consommation moyenne $D_E$ de 10 kWh par jour donnée dans la question, la durée estimée vaut

$$
\begin{aligned}
t_{\mathrm{est}} &= \frac{E}{D_E} \\
                &= \frac{2\,125\ \mathrm{kWh}}{10\ \text{kWh par jour}} \\
                &= \boxed{212{,}5\ \text{jours}}
\end{aligned}
$$

Le calcul se termine **au cours du 213ᵉ jour**. À 425 W en continu, 5 000 h représenteraient 208 jours et 8 h, avec une consommation de 10,2 kWh par jour. L’écart vient des deux moyennes fournies.

### Q2.7
#### Solution

Le dernier octet fournit huit bits pour les hôtes. On réserve `192.168.23.0` pour identifier le réseau et `192.168.23.255` pour la diffusion.

$$
N_{\text{hôtes}}=2^8-2
$$

**Les 254 adresses utilisables suffisent pour les 240 radiateurs.** Il en reste 14 pour d’autres équipements.

| Octet source du DT1.8 | `C0` | `A8` | `00` | `16` |
|---|---:|---:|---:|---:|
| Calcul en base dix | $12\times16+0$ | $10\times16+8$ | $0\times16+0$ | $1\times16+6$ |
| Valeur décimale | 192 | 168 | 0 | 22 |

L’adresse source est **`192.168.0.22`**. Son troisième octet la situe hors du réseau `192.168.23.0/24` du parc.

### Q2.8
#### Solution

Après l’en-tête `07 04`, le compteur d’impulsions du DT1.8 occupe quatre octets, **`00 00 07 62`**.

$$
\begin{aligned}
n &= 7\times16^2+6\times16+2 \\
  &= 1\,890
\end{aligned}
$$

Avec $k$ égal à 300 impulsions par kWh, la consommation journalière et le gain relatif valent

$$
\begin{aligned}
E_1 &= \frac{n}{k} \\
    &= \frac{1\,890}{300}\ \mathrm{kWh} \\
    &= \boxed{6{,}3\ \mathrm{kWh}}
\end{aligned}
$$

$$
\begin{aligned}
g &= \frac{E_0-E_1}{E_0} \\
  &= \frac{10-6{,}3}{10} \\
  &= 0{,}37 \\
  &= \boxed{37\,\%}
\end{aligned}
$$

### Q2.9
#### Solution

Sur le diagramme d’Ashby du DT1.9, on sélectionne la zone située sur ou au-dessus de l’horizontale à 100 W/(m·°C) et strictement à gauche de la verticale à 10 €/kg. **Le corrigé officiel retient les alliages d’aluminium, de magnésium et de cuivre.** Le libellé du cuivre chevauche la limite de prix et le diagramme ne délimite pas le domaine de la famille. Le choix du cuivre pour la comparaison de Q2.10 s’appuie donc sur le corrigé officiel.

### Q2.10
#### Solution

Pour un volume de 2,5 dm³, on calcule la masse de chaque dissipateur avec la masse volumique $\rho$, puis son empreinte $B$ avec le facteur d’émission massique $f$ du DT1.10.

$$
m=\rho V
$$

$$
B=mf
$$

| Alliage | Masse volumique (kg/dm³) | Masse (kg) | Facteur (kg de CO₂/kg) | Empreinte (kg de CO₂) |
|---|---:|---:|---:|---:|
| Aluminium | 2,7 | 6,75 | 12,5 | **84,38** |
| Cuivre | 8,9 | 22,25 | 5,3 | 117,93 |
| Magnésium | 1,8 | 4,50 | 23,5 | 105,75 |

**L’alliage d’aluminium minimise l’empreinte carbone du dissipateur.** Le cuivre émet moins par kilogramme, mais sa masse à volume fixé est bien plus élevée.

### Q2.11
#### Solution

Dans un **logement neuf bien isolé**, les faibles déperditions limitent les besoins de chauffage. Les processeurs travaillent plus souvent à faible fréquence et l’exploitant vend moins de calculs. L’investissement est donc plus difficile à amortir.

Dans un **logement ancien peu isolé**, la demande de chaleur permet davantage de calculs à fréquence élevée. L’installation est plus intéressante pour l’exploitant si la puissance disponible suffit à chauffer le local.

Les **piscines couvertes**, les **établissements scolaires** et les **ateliers industriels** ayant des besoins de chaleur réguliers peuvent aussi valoriser la chaleur des processeurs.

## Partie spécifique (8 points) — Systèmes d’information et numérique

## Partie A — Étude de l’efficience de l’installation

L’étude compare les volumes de données traitées et renvoyées en 24 h à l’objectif de 55 To.

### QA.1
#### Solution

D’après le DTS1, un Q.RAD contient quatre cartes mères portant chacune un processeur, soit **quatre processeurs de fréquence maximale 3,9 GHz chacun**. À pleine fréquence, chacun traite 1 Go en 10 min, donc 6 Go en une heure. En une heure, les quatre processeurs traitent ensemble

$$
\begin{aligned}
V_{\max} &= N_{\mathrm{proc}}\,V_{\mathrm{lot}}\frac{t}{t_{\mathrm{lot}}} \\
         &= 4\times1\times\frac{60}{10}\ \mathrm{Go} \\
         &= 24\ \mathrm{Go}
\end{aligned}
$$

Pour une fraction $p$ de la fréquence maximale, le modèle proportionnel du DRS1 donne

$$
F_u=pF_{\max}
$$

$$
V_{\mathrm{1h}}=pV_{\max}
$$

| Fraction de la fréquence maximale | 100 % | 80 % | 60 % | 40 % |
|---|---:|---:|---:|---:|
| Fréquence par processeur (GHz) | 3,9 | 3,12 | 2,34 | 1,56 |
| Volume traité par un Q.RAD en 1 h (Go) | **24** | **19,2** | **14,4** | **9,6** |

### QA.2
#### Solution

Le minimum correspond à 3 h à 60 % et aux 21 h restantes à 40 %. En multipliant le débit de calcul de chaque palier par sa durée, puis la somme par le nombre d’appareils, on obtient

$$
\begin{aligned}
V_{\min} &= N\left(t_{60}D_{60}+t_{40}D_{40}\right) \\
         &= 240\left(3\times14{,}4+21\times9{,}6\right)\ \mathrm{Go} \\
         &= 58\,752\ \mathrm{Go} \\
         &= \boxed{58{,}752\ \mathrm{To}}
\end{aligned}
$$

**La capacité minimale de traitement dépasse les 55 To demandés en 24 h.**

### QA.3
#### Solution

Pour un débit $D$ de 100 Mbit/s, le temps de transmission d’un bit est

$$
\begin{aligned}
t_b &= \frac{1}{D} \\
    &= \frac{1}{100\times10^6}\ \mathrm{s} \\
    &= \boxed{10\ \mathrm{ns}}
\end{aligned}
$$

### QA.4
#### Solution

L’en-tête IP du DTS2 compte six lignes de 32 bits, options comprises, soit 24 octets. On additionne le préambule et le délimiteur, les deux adresses MAC, le type, l’en-tête IP, les données utiles, le contrôle FCS et l’équivalent de 12 octets d’intervalle.

$$
\begin{aligned}
L &= 8+6+6+2+24+1\,500+4+12 \\
  &= \boxed{1\,562\ \text{octets}}
\end{aligned}
$$

L’envoi et l’intervalle occupent la liaison pendant l’équivalent de 12 496 bits. La durée correspondante vaut

$$
\begin{aligned}
T &= 8L\,t_b \\
  &= 12\,496\times10^{-8}\ \mathrm{s} \\
  &= \boxed{0{,}00012496\ \mathrm{s}}
\end{aligned}
$$

### QA.5
#### Solution

Les 1 500 octets de données utiles représentent **12 000 bits**. En les rapportant à la durée complète de 124,96 µs, on obtient

$$
\begin{aligned}
D_u &= \frac{8L_{\mathrm{utile}}}{T} \\
    &= \frac{12\,000}{124{,}96\times10^{-6}}\ \mathrm{bit/s} \\
    &\simeq \boxed{96{,}03\ \mathrm{Mbit/s}}
\end{aligned}
$$

### QA.6
#### Solution

Avec le débit utile imposé de 96 Mbit/s, la capacité de la liaison en une heure est

$$
\begin{aligned}
V_{\mathrm{liaison}} &= \frac{D_u\,t}{8} \\
                      &= \frac{96\times10^6\times3\,600}{8}\ \text{octets} \\
                      &= \boxed{43\,200\,000\,000\ \text{octets}}
\end{aligned}
$$

À pleine fréquence, le radiateur reçoit 24 Go. Le retour représente 70 % de cette quantité, soit 16,8 Go.

$$
\begin{aligned}
V_{\mathrm{total}} &= V_{\text{reçu}}+V_{\mathrm{retour}} \\
                    &= 24\ \mathrm{Go}+16{,}8\ \mathrm{Go} \\
                    &= \boxed{40{,}8\ \mathrm{Go}}
\end{aligned}
$$

**Les échanges tiennent dans les 43,2 Go disponibles**, avec une marge de 2,4 Go en une heure.

### QA.7
#### Solution

**Selon la lecture du corrigé officiel, le parc est efficient.** Il traite au minimum 58,752 To de données reçues en 24 h, au-delà des 55 To demandés en entrée, et peut renvoyer les résultats correspondants. Même à pleine charge, chaque radiateur échange au plus 40,8 Go en une heure pour une capacité de 43,2 Go. Cette conclusion suppose que chaque appareil dispose du débit étudié.

Si le seuil de 55 To s’applique aussi au volume effectivement renvoyé, **le parc n’atteint pas l’objectif dans le scénario de QA.2**. Avec 21 h à 40 % et même en portant les 3 h restantes à 100 %, le volume renvoyé est au plus

$$
\begin{aligned}
V_{\mathrm{retour,max}} &= 0{,}70\times240\times(21\times9{,}6+3\times24)\ \mathrm{Go} \\
                        &= 45{,}9648\ \mathrm{To}
\end{aligned}
$$

## Partie B — Ajout d’une fonction supplémentaire au radiateur Q.RAD

### QB.1
#### Solution

Le DRS2 conserve la commande du chauffage et complète la chaîne d’information.

| Étape | Éléments du radiateur modifié |
|---|---|
| Acquérir | Écran tactile et thermistance, auxquels s’ajoutent **un capteur de CO₂ et un capteur de COV** |
| Traiter | Carte de commande à microcontrôleur qui détermine le niveau de qualité de l’air |
| Communiquer | Écran tactile et **module Bluetooth** |
| Restituer à l’usager | Affichage sur l’écran tactile et **affichage dans l’application du smartphone** |

### QB.2
#### Solution

On calcule le volume d’encombrement des trois capteurs numériques du DTS5 à partir de leurs dimensions extérieures.

$$
V=L\,l\,h
$$

| Capteur | Dimensions (mm) | Volume (mm³) | Plage de mesure (ppm) |
|---|---|---:|---|
| SEN0159 | 32 × 52 × 23 | 38 272 | 350 à 10 000 |
| MHZ16B | 92 × 20 × 17 | 31 280 | 0 à 2 000 |
| SEN0220 | 110 × 20 × 17 | 37 400 | 0 à 2 000 |

**Je choisis le SEN0159.** Sa sortie est numérique et il peut mesurer de part et d’autre du seuil de 2 500 ppm du DTS4. Les deux modèles moins volumineux plafonnent à 2 000 ppm.

### QB.3
#### Solution

Le montage définitif emploie le **SGP30** pour les deux mesures et le **HC-05** pour le Bluetooth. Les raccordements du DRS3, d’après les DTS6 et DTS7, sont les suivants.

| Module | Broche du module | Raccordement sur la carte de commande |
|---|---|---|
| SGP30 | VIN | 5 V |
| SGP30 | 1V8 | Laisser libre |
| SGP30 | GND | GND |
| SGP30 | SCL | SCL (A5) |
| SGP30 | SDA | SDA (A4) |
| HC-05 | VCC | 5 V |
| HC-05 | GND | GND |
| HC-05 | TXD | RX (0) |
| HC-05 | RXD | TX (1) |

**Les masses sont communes.** Les lignes I²C relient les bornes de même nom. Chaque émetteur UART est relié au récepteur opposé.

### QB.4
#### Solution

Dans les six cases de `Serial.write` du DRS4, les codes sont, de haut en bas, **3, 2, 1 pour les COV puis 3, 2, 1 pour le CO₂**. Le DTS8 inclut 50 ppb et 500 ppm dans le niveau 2. Les deux tests extérieurs deviennent donc `sgp.TCOV >= 50` et `sgp.eCO2 >= 500`.

Le gabarit de la carte envoie deux codes successifs, alors que le programme en blocs attend une valeur déjà traitée. Pour que la couleur reflète les deux mesures, la carte envoie le plus grand des deux codes sous la forme d’un seul octet numérique. Le caractère `'3'` aurait pour code ASCII 51. En Python, pour une liaison série déjà initialisée, on obtient le programme suivant.

```python
def niveau(mesure, seuil_bas, seuil_haut):
    if mesure > seuil_haut:
        return 3
    if mesure >= seuil_bas:
        return 2
    return 1

def transmettre(sgp, liaison):
    code_cov = niveau(sgp.TCOV, 50, 750)
    code_co2 = niveau(sgp.eCO2, 500, 1000)
    code = max(code_cov, code_co2)
    liaison.write(bytes([code]))
```

Le programme en blocs utilise l’octet ainsi reçu dans `valeur_recue`. Un seul dépassement du seuil haut suffit à imposer le rouge. Les propriétés `Visible` sont les suivantes.

| `valeur_recue` | `emoji_rouge` | `emoji_jaune` | `emoji_vert` | `prob_de_connexion` |
|---|---|---|---|---|
| 1 | Faux | Faux | Vrai | Faux |
| 2 | Faux | Vrai | Faux | Faux |
| 3 | Vrai | Faux | Faux | Faux |
| Autre | Faux | Faux | Faux | Vrai |

### QB.5
#### Solution

La carte émet les résultats sur sa **broche TX (1)** vers la **broche RXD du HC-05**. Le signal est celui de la **liaison série asynchrone UART** entre le microcontrôleur et le module Bluetooth.

### QB.6
#### Solution

Après le bit de départ à 0, le DTS9 donne, du bit de poids faible au bit de poids fort, `1 1 0 0 0 0 0 0`. Les bits de parité et d’arrêt sont exclus de la donnée. L’octet s’écrit donc `00000011` en notation usuelle.

$$
\begin{aligned}
N &= 1\times2^0+1\times2^1 \\
  &= \boxed{3}
\end{aligned}
$$

**L’application affiche l’émoji rouge.** Le code 3 indique qu’au moins une des deux mesures dépasse son seuil haut.

## Bilan

La chaleur des calculs permet de chauffer les logements. L’amélioration des fenêtres réduit ici la consommation de **37 %** et l’alliage d’aluminium donne la plus faible empreinte carbone du dissipateur. Les 240 radiateurs peuvent traiter **58,752 To par jour** au minimum dans le scénario étudié. Le signal de l’essai confirme la transmission du **niveau 3**, affiché en rouge.
