# Bac technologique STI2D — Corrigé Bac STI2D-2I2D - 2026 - EE - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c7e38789aabeb1124e65b1a1883bc2e8202e7ec#diff-f2de7032564a5c5a972f46d8b10867b0ef3f2e31ea0fdb2476003ba12a873477) |

## Présentation du sujet

Sur l’île d’El Hierro, cinq éoliennes alimentent un réseau isolé. Quand leur production dépasse la demande, une station de transfert d’énergie par pompage (STEP) remonte de l’eau vers un réservoir d’altitude. Cette eau peut ensuite redescendre en entraînant des turbines.

Les **20 questions communes** portent sur l’irrigation, le stockage, les émissions, les batteries des véhicules et la supervision. Les **12 questions spécifiques** étudient le choix des machines hydrauliques et la récupération d’énergie au freinage. L’épreuve dure 3 h 30.

## Partie commune (14 points)

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1

#### Solution

| Pilier | Exigence du DT1 | Effet recherché sur l’île |
|---|---|---|
| Environnemental | 1.1, diminution des émissions de CO₂ | Remplacer une partie de la production au diesel par l’électricité du vent. |
| Sociétal | 1.2, autonomie en eau douce | Mettre de l’eau douce à la disposition des agriculteurs en altitude. |
| Économique | 1.4, réduction de la dépendance énergétique | Réduire le coût du transport du diesel jusqu’à l’île. |

L’exigence **1.3**, qui vise à développer les énergies renouvelables, illustre également le pilier environnemental.

### Q1.2

#### Solution

Le DT2 prévoit **556 000 m³** dans le réservoir supérieur. Le DT1 fixe les besoins annuels d’irrigation à 350 000 m³ (exigence 1.2.1).

$$
\begin{aligned}
\Delta V &= V_{\text{prévu}}-V_{\text{agriculture}}\\
&= (556\,000-350\,000)\ \mathrm{m^3}\\
&= 206\,000\ \mathrm{m^3}
\end{aligned}
$$

**La capacité prévue couvre les besoins annuels de l’agriculture.**

### Q1.3

#### Solution

Les deux cotes du DT3 sont 264,19 m et 113,78 m. Pour un bassin rectangulaire de profondeur constante $h$,

$$
\begin{aligned}
V_{\text{sup}} &= L\ell h\\
&= 264{,}19\times113{,}78\times12\ \mathrm{m^3}\\
&\approx 360\,714\ \mathrm{m^3}
\end{aligned}
$$

La marge se réduit à environ 10 714 m³. **Le volume estimé reste suffisant pour l’irrigation** dans le modèle retenu.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

### Q2.1

#### Solution

En turbinage, l’eau en descente entraîne la turbine, qui fait tourner l’arbre de l’alternateur. Le **DR1** se complète dans le sens suivant.

| Fonction | Constituant | Énergie en sortie |
|---|---|---|
| Stocker et alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Électrique vers les usagers |

### Q2.2

#### Solution

D’après le DT2, la hauteur de chute est la différence entre les altitudes des réservoirs.

$$
\begin{aligned}
h &= z_{\text{sup}}-z_{\text{inf}}\\
&= (714-54)\ \mathrm{m}\\
&= 660\ \mathrm{m}
\end{aligned}
$$

Le réservoir inférieur limite le volume transférable à 150 000 m³. Avec $\rho=1\,000\ \mathrm{kg/m^3}$, la masse turbinable est de $1{,}50\times10^8\ \mathrm{kg}$.

$$
\begin{aligned}
W_{p,\max} &= \rho V_{\text{inf}}gh\\
&= 1\,000\times150\,000\times9{,}81\times660\ \mathrm{J}\\
&= 9{,}7119\times10^{11}\ \mathrm{J}
\end{aligned}
$$

Un MWh vaut $3{,}6\times10^9\ \mathrm{J}$. Après conversion,

$$
\boxed{W_{p,\max}=269{,}775\ \mathrm{MWh}}
$$

### Q2.3

#### Solution

Le turbinage restitue 85 % de cette énergie sous forme électrique.

$$
\begin{aligned}
W_{e,\max} &= \eta W_{p,\max}\\
&= 0{,}85\times269{,}775\ \mathrm{MWh}\\
&\approx \boxed{229{,}3\ \mathrm{MWh}}
\end{aligned}
$$

### Q2.4

#### Solution

La consommation annuelle de 42 GWh représente 42 000 MWh. Sur une année de 365 jours,

$$
\begin{aligned}
E_{\text{jour}} &= \frac{E_{\text{an}}}{365}\\
&= \frac{42\,000}{365}\ \mathrm{MWh}\\
&\approx 115{,}1\ \mathrm{MWh}
\end{aligned}
$$

Avec les 230 MWh fixés pour la suite, le rapport $230/115{,}1$ donne **environ deux jours de consommation moyenne**.

### Q2.5

#### Solution

Les quatre groupes du DT2 peuvent fournir simultanément leur puissance nominale.

$$
\begin{aligned}
P_{\max} &= nP_{\text{unitaire}}\\
&= 4\times2{,}83\ \mathrm{MW}\\
&= \boxed{11{,}32\ \mathrm{MW}}
\end{aligned}
$$

**La STEP couvre la pointe de 7,5 MW**, avec une marge de 3,82 MW tant que la réserve d’eau le permet.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1

#### Solution

La lecture du DT4, complétée par les valeurs du DT5 pour 2024, donne les extrêmes suivants.

| Année | Maximum éolien | Minimum éolien |
|---|---|---|
| 2023 | Août, environ 3 750 MWh | Octobre, environ 650 MWh |
| 2024 | Août, 5 371 MWh | Novembre, 367 MWh |

Sur l’ensemble des deux années, le **maximum est en août 2024** et le **minimum en novembre 2024**.

### Q3.2

#### Solution

Le DT5 distingue les productions diesel et éolienne. L’électricité restituée par la STEP provient d’une énergie déjà comptée. La part renouvelable à reporter au **DR2** est donc le rapport suivant, exprimé en pourcentage dans le tableau.

$$
r=\frac{E_{\text{éolien}}}{E_{\text{total}}}
$$

| Période | Production totale (MWh) | Éolien (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | 80,26 % |
| Décembre 2024 | 4 560 | 1 921 | 42,13 % |
| Année 2024 | 63 677 | 31 845 | 50,01 % |

Juillet atteint le seuil de 80 %. Décembre reste en dessous et la part annuelle n’est que d’environ 50 %. **L’exigence 1.3.1 de 80 % tout au long de l’année n’est pas satisfaite.**

### Q3.3

#### Solution

Le DT6 indique **956 g éq. CO₂/kWh pour le diesel** et **13 g éq. CO₂/kWh pour l’éolien**. Pour une énergie $E$ en MWh et une intensité carbone $i$ dans ces unités, la masse en tonnes vaut

$$
m=\frac{Ei}{1\,000}
$$

En effet, on multiplie par 1 000 pour passer aux kWh et on divise par un million pour convertir les grammes en tonnes. Avec les productions annuelles du DT5,

$$
\begin{aligned}
m_{\text{diesel}} &= \frac{31\,832\times956}{1\,000}\ \mathrm{t}\\
&= 30\,431{,}392\ \mathrm{t}\\
m_{\text{éolien}} &= \frac{31\,845\times13}{1\,000}\ \mathrm{t}\\
&= 413{,}985\ \mathrm{t}
\end{aligned}
$$

Les deux contributions totalisent **30 845 t éq. CO₂ en 2024**, à la tonne près.

### Q3.4

#### Solution

À production totale inchangée, la centrale diesel aurait fourni les 63 677 MWh.

$$
\begin{aligned}
m_{\text{tout diesel}} &= \frac{E_{\text{total}}i_{\text{diesel}}}{1\,000}\\
&= \frac{63\,677\times956}{1\,000}\ \mathrm{t}\\
&= 60\,875{,}212\ \mathrm{t}
\end{aligned}
$$

Le gain correspond à la différence entre les deux bilans.

$$
\begin{aligned}
\Delta m &= m_{\text{tout diesel}}-m_{\text{2024}}\\
&= (60\,875{,}212-30\,845{,}377)\ \mathrm{t}\\
&\approx \boxed{30\,030\ \mathrm{t}}
\end{aligned}
$$

**L’exigence 1.1.1 est respectée** puisque la réduction annuelle dépasse 17 500 t éq. CO₂.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1

#### Solution

Pour une pente de 5 %, $\alpha=\arctan(0{,}05)$, soit environ $2{,}86^\circ$. La composante du poids s’oppose à la montée. Sa valeur absolue, avec les données du DT7, est

$$
\begin{aligned}
P_x &= mg\sin\alpha\\
&= 1\,500\times9{,}81\times\sin(\arctan(0{,}05))\ \mathrm{N}\\
&\approx 734{,}8\ \mathrm{N}
\end{aligned}
$$

À vitesse constante, la force motrice compense les trois résistances.

$$
\begin{aligned}
F_{\text{motrice}} &= F_{\text{traînée}}+F_{\text{roulement}}+P_x\\
&\approx (55{,}5+178+734{,}8)\ \mathrm{N}\\
&\approx \boxed{968{,}3\ \mathrm{N}}
\end{aligned}
$$

### Q4.2

#### Solution

Avec la force de 1 000 N imposée pour cette question et la vitesse de 40 km/h,

$$
\begin{aligned}
P &= Fv\\
&= 1\,000\times\frac{40}{3{,}6}\ \mathrm{W}\\
&\approx \boxed{11{,}1\ \mathrm{kW}}
\end{aligned}
$$

Le rendement global est le rapport de la puissance aux roues à la puissance électrique fournie.

$$
\begin{aligned}
P_e &= \frac{P}{\eta}\\
&= \frac{1\,000\times40}{3{,}6\times0{,}80}\ \mathrm{W}\\
&\approx \boxed{13{,}9\ \mathrm{kW}}
\end{aligned}
$$

### Q4.3

#### Solution

La puissance mesurée à l’aller est de 14 kW pendant 25 min. Le retour consomme 65 % de l’énergie de l’aller.

$$
\begin{aligned}
W_{\text{aller}} &= P_{\text{moy}}\,\Delta t\\
&= 14\times\frac{25}{60}\ \mathrm{kWh}\\
&\approx 5{,}83\ \mathrm{kWh}\\
W_{\text{retour}} &= 0{,}65\,W_{\text{aller}}\\
&\approx 3{,}79\ \mathrm{kWh}
\end{aligned}
$$

Au départ, 80 % des 41 kWh sont mobilisables, soit 32,8 kWh. L’aller-retour consomme 9,625 kWh avant arrondi.

$$
\begin{aligned}
W_{\text{rest}} &= 0{,}80\,W_{\text{batterie}}-W_{\text{aller}}-W_{\text{retour}}\\
&= (32{,}8-9{,}625)\ \mathrm{kWh}\\
&\approx \boxed{23{,}18\ \mathrm{kWh}}
\end{aligned}
$$

Cette énergie peut être cédée au réseau en laissant 20 % de charge dans la batterie.

### Q4.4

#### Solution

Deux jours supplémentaires représentent 48 h à la puissance moyenne de 5,2 MW.

$$
\begin{aligned}
W_{\text{supp}} &= P_{\text{moy}}\,\Delta t\\
&= 5\,200\times48\ \mathrm{kWh}\\
&= 249\,600\ \mathrm{kWh}
\end{aligned}
$$

Chaque voiture peut céder 23 kWh selon l’hypothèse de la question. Il faut arrondir le quotient à l’entier supérieur.

$$
\begin{aligned}
N_{\min} &= \left\lceil\frac{W_{\text{supp}}}{W_{\text{voiture}}}\right\rceil\\
&= \left\lceil\frac{249\,600}{23}\right\rceil\\
&= \boxed{10\,853}
\end{aligned}
$$

Il faudrait disposer simultanément de presque une voiture raccordée par habitant pour les 11 000 habitants considérés. **Le V2G seul ne permet pas d’envisager de façon réaliste ces deux jours supplémentaires.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1

#### Solution

Sur le DT8, l’interface de l’éolienne 5 reliée au réseau **exploitant** porte l’adresse **`172.16.32.25/20`**. L’autre interface appartient au réseau installateur.

### Q5.2

#### Solution

Le DT1 prévoit jusqu’à 2 500 machines par réseau. Avec 11 bits d’hôte, on ne disposerait que de $2^{11}-2$, soit 2 046 adresses utilisables. Il faut au moins 12 bits d’hôte, comme le prévoit le préfixe `/20` du DT8.

Le préfixe `/20` réserve 20 bits au réseau. Le masque binaire `11111111.11111111.11110000.00000000` vaut **`255.255.240.0`**. Les quatre bits de poids faible du troisième octet peuvent varier, ce qui donne les valeurs de 32 à 47.

| Repère | Adresse IPv4 |
|---|---|
| Réseau | `172.16.32.0` |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion | **`172.16.47.255`** |

### Q5.3

#### Solution

Il reste 12 bits pour les machines. On retire les adresses du réseau et de diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-20}-2\\
&= \boxed{4\,094}
\end{aligned}
$$

**Le réseau peut accueillir les 2 500 machines prévues** par l’exigence 1.5.1. Il reste 1 594 adresses utilisables.

### Q5.4

#### Solution

Les bits à 1 de l’octet ont les poids 64, 32, 4, 2 et 1.

$$
\begin{aligned}
(01100111)_2 &= 64+32+4+2+1\\
&= 103
\end{aligned}
$$

La droite du DT9 passe par l’origine et atteint 100 °C au code 200.

$$
\begin{aligned}
T &= \frac{100}{200}\times103\ ^\circ\mathrm{C}\\
&= 51{,}5\ ^\circ\mathrm{C}
\end{aligned}
$$

La température du réducteur est donc d’environ **52 °C**, inférieure au seuil de 80 °C. **Aucun échauffement anormal n’est détecté à cet instant.**

## Partie spécifique — Énergies et environnement (6 points)

## Partie A — Comment valider les solutions techniques en turbinage et en pompage de la centrale hydroélectrique ?

### QA.1

#### Solution

Pour une turbine, le DTS1 donne un **débit de 0,50 m³/s** et une **puissance installée de 2,83 MW**. Sur le DRS1, la verticale d’abscisse 660 m et l’horizontale d’ordonnée 0,50 m³/s se coupent dans la zone des **turbines Pelton**.

Traits de construction sur un extrait du DRS1, en échelles logarithmiques.

```text
      Q (m³/s)
 1,00 ┤
      │
 0,50 ├────────────────────────────────────● Pelton
      │                                    │
      │                                    │
      │                                    │
      │                                    │
 0,10 └────────────────────────────────────┴───────┘ H (m)
     100                                  660    1 000
```

### QA.2

#### Solution

Le DTS1 indique quatre turbines.

$$
\begin{aligned}
P_{\text{installée}} &= nP_{\text{unitaire}}\\
&= 4\times2{,}83\ \mathrm{MW}\\
&= 11{,}32\ \mathrm{MW}
\end{aligned}
$$

**La puissance installée dépasse les 7,5 MW demandés.** Trois groupes à leur puissance nominale fourniraient déjà 8,49 MW.

### QA.3

#### Solution

Le DTS1 indique d’abord le débit maximal, puis le débit minimal. Les valeurs unitaires sont

$$
\boxed{Q_{p,\min}=0{,}138\ \mathrm{m^3/s}}
$$

$$
\boxed{Q_{p,\max}=0{,}46\ \mathrm{m^3/s}}
$$

Sur le DRS2, on trace l’horizontale à 660 m de colonne d’eau et les verticales aux deux débits. Les deux intersections se situent dans le domaine des **pompes centrifuges**.

Traits de construction sur un extrait du DRS2, en échelles logarithmiques.

```text
       H (m de colonne d’eau)
 1 000 ┤
   660 ├─────●──────────────────────●  Centrifuges
       │     │                      │
       │     │                      │
       │     │                      │
       │     │                      │
   100 └─────┴──────────────────────┴──────────────┘ Q (m³/s)
      0,1  0,138                  0,46             1
```

### QA.4

#### Solution

L’injection directe sur le réseau absorbe 60 % des 11,5 MW éoliens. Le solde affecté au pompage est

$$
\begin{aligned}
P_e &= (1-0{,}60)P_{\text{éolien}}\\
&= 0{,}40\times11{,}5\ \mathrm{MW}\\
&= \boxed{4{,}6\ \mathrm{MW}}
\end{aligned}
$$

### QA.5

#### Solution

Les six pompes de 0,5 MW totalisent 3 MW. Les deux pompes de 1,5 MW apportent 3 MW supplémentaires. La puissance totale installée vaut

$$
\begin{aligned}
P_{\text{pompes}} &= n_1P_1+n_2P_2\\
&= (6\times0{,}5+2\times1{,}5)\ \mathrm{MW}\\
&= 6{,}0\ \mathrm{MW}
\end{aligned}
$$

Le rendement moteur-pompe du DTS1 vaut 0,72. En interprétant les puissances indiquées comme des puissances utiles, la puissance électrique requise vaut

$$
\begin{aligned}
P_{\text{abs}} &= \frac{P_{\text{pompes}}}{\eta}\\
&= \frac{6{,}0}{0{,}72}\ \mathrm{MW}\\
&\approx \boxed{8{,}33\ \mathrm{MW}}
\end{aligned}
$$

**Les 4,6 MW disponibles ne suffisent pas à alimenter les huit pompes simultanément à pleine puissance.** Même si les puissances nominales étaient déjà électriques, les 6 MW requis dépasseraient le solde disponible.

## Partie B — Comment caractériser la réversibilité de la chaîne de puissance d’un véhicule électrique lors d’un trajet urbain tout en évitant une décharge profonde de sa batterie ?

### QB.1

#### Solution

En traction, la batterie alimente le moteur par l’intermédiaire du modulateur. Le **DRS3** se lit de gauche à droite.

| Fonction technique | Composant | Puissance en sortie |
|---|---|---|
| Alimenter | (batterie) | Électrique |
| Moduler | (modulateur) | Électrique modulée |
| Convertir | (moteur) | Mécanique de rotation |
| Transmettre et adapter | (réducteur) | Mécanique de rotation adaptée |

### QB.2

#### Solution

Les deux dernières lignes du **DRS3** associent à chaque sortie les grandeurs suivantes.

| Sortie | Grandeur d’effort | Grandeur de flux |
|---|---|---|
| Batterie | Tension (V) | Courant (A) |
| Modulateur | Tension modulée (V) | Courant (A) |
| Moteur | Couple moteur (N·m) | Vitesse angulaire du moteur (rad/s) |
| Réducteur | Couple de sortie (N·m) | Vitesse angulaire de sortie (rad/s) |

Le produit effort-flux donne la puissance électrique instantanée $p=ui$ ou la puissance mécanique $P=C\Omega$.

### QB.3

#### Solution

Sur le DTS2, les deux pointes de courant sont d’environ **60 A vers 13 s** puis **175 A vers 27 à 28 s**. Elles coïncident avec les deux **accélérations** du véhicule, qui nécessitent un couple moteur élevé.

### QB.4

#### Solution

Sur le DTS2, les 123,3 Ah relevés à 30 s correspondent à une décharge intermédiaire d’environ 0,16 %. Sur le cycle complet de 100 s, la charge passe d’environ 123,5 Ah à 123,1 Ah. La perte nette après récupération est donc voisine de 0,4 Ah.

$$
\begin{aligned}
\mathrm{DoD}_{\text{trajet}} &= \frac{Q_0-Q_{\text{fin}}}{Q_0}\\
&\approx \frac{0{,}4}{123{,}5}\\
&\approx 0{,}0032\\
&= 0{,}32\ \%
\end{aligned}
$$

La charge utilisable est de $0{,}80\times123{,}5$, soit 98,8 Ah. À raison de 0,4 Ah par trajet, le bilan en fin de cycle donne **247 trajets** identiques sans recharge extérieure.

Avant la récupération, la charge descend jusqu’à environ 122,9 Ah, soit un prélèvement maximal de 0,6 Ah. Pour respecter la limite à tout instant du trajet numéro $n$,

$$
(n-1)\times0{,}4+0{,}6\leq 98{,}8
$$

Avec ces lectures au dixième d’Ah, on obtient **246 trajets complets** sans franchissement temporaire, soit un ordre de grandeur de **250 trajets**. Le graphique ne permet pas de garantir le résultat à un trajet près.

### QB.5

#### Solution

On relève $N$ sur la courbe de vitesse moteur du DTS2. Les conversions à appliquer sont

$$
\Omega=\frac{2\pi N}{60}
$$

$$
P_{\text{méca}}\ (\mathrm{kW})=\frac{C\Omega}{1\,000}
$$

Le tableau du **DRS4** conserve les points 1 et 3 fournis. Comme dans ces deux colonnes, on garde la partie entière de la vitesse en rad/s avant de calculer la puissance.

| Point | Temps (s) | $C$ (N·m) | $N$ (tr/min) | $\Omega$ (rad/s) | $P_{\text{méca}}$ (kW) | Signe |
|---:|---:|---:|---:|---:|---:|:---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 12,5 | 162 | 800 | 83 | 13,4 | + |
| 2 | 20 | 12,5 | 1 420 | 148 | 1,85 | + |
| 3 | 28 | 190 | 2 300 | 240 | 45,6 | + |
| 4 | 30 | 78 | 3 190 | 334 | 26,1 | + |
| 5 | 45 | 19 | 4 970 | 520 | 9,9 | + |
| 6 | 55 | 0 | 4 830 | 505 | 0 | 0 |
| 7 | 70 | −17 | 3 550 | 371 | −6,3 | − |
| 8 | 80 | −54 | 1 920 | 201 | −10,9 | − |

Au point 7, par exemple, le produit de −17 N·m par 371 rad/s donne −6 307 W, soit environ **−6,3 kW**.

### QB.6

#### Solution

Chaque point du DRS4 a pour abscisse le couple $C$ et pour ordonnée la vitesse $\Omega$ du tableau précédent. Le placement schématique est le suivant.

```text
Ω (rad/s)
520              │   5
505              6
371           7  │
334              │               4
240              │                                     3
201   8          │
148              │  2
 83              │                               1
  0 ─────────────0──────────────────────────────────────── C (N·m)
    −60          0         50        100       150       200
```

- Les points **1 à 5** ont un couple et une vitesse positifs. La machine fonctionne en **moteur, quadrant Q1** du DTS3.
- Les points **7 et 8** ont un couple négatif et une vitesse positive. La machine fonctionne en **générateur, quadrant Q4** du DTS3.
- Les points 0 et 6 sont sur les axes. La puissance mécanique y est nulle.

Les axes sont inversés entre les deux documents. Les points du quadrant Q4 du DTS3 se trouvent donc en haut à gauche sur le DRS4.

### QB.7

#### Solution

Pendant la **décélération avec freinage récupératif**, les roues entraînent la machine. Le couple devient négatif alors que la vitesse de rotation reste positive. La puissance mécanique $C\Omega$ est donc négative et la machine fonctionne en générateur. Le courant de batterie négatif indique une recharge.

| DRS5 | 0 à 10 s | 10 à 55 s | 55 à 90 s | 90 à 100 s |
|---|:---:|:---:|:---:|:---:|
| Batterie | $\rule{1.4em}{0.2em}$ | $\textcolor{red}{\rule{6.3em}{0.2em}}$ | $\textcolor{green}{\rule{4.9em}{0.2em}}$ | $\rule{1.4em}{0.2em}$ |
| État | Repos | Décharge | Recharge | Repos |
| Motorisation | $\rule{1.4em}{0.2em}$ | $\textcolor{red}{\rule{6.3em}{0.2em}}$ | $\textcolor{green}{\rule{4.9em}{0.2em}}$ | $\rule{1.4em}{0.2em}$ |
| Mode | Inactive | Moteur | Générateur | Activité faible, puis arrêt |

Sur les deux lignes, le **rouge** correspond à la traction et le **vert** à la récupération. Les traits noirs repèrent les intervalles où les échanges d’énergie sont nuls ou négligeables. Les limites sont approximatives. La vitesse commence à baisser vers 50 s, le courant change de signe vers 55 s et le véhicule s’immobilise vers 93 s.

## Bilan

La réserve électrique d’environ **230 MWh** représente **deux jours de consommation moyenne**. Les turbines peuvent couvrir une pointe de **7,5 MW**. Le solde éolien de 4,6 MW impose en revanche de limiter le pompage simultané.

En 2024, l’éolien couvre environ **50 %** de la production. La station évite environ **30 030 t éq. CO₂** par rapport au tout-diesel. Le freinage récupératif réduit la décharge des batteries, mais il faudrait **10 853 voitures** disponibles pour gagner deux jours d’autonomie par V2G.
