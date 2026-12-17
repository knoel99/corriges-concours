# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - AC - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9efa7c88f1948c8296b1927a217db4a20b7c003#diff-d40dec83d23e6935c061a12329ed105769f1928b6abe678f15c77a6536f824c8) |

## Présentation du sujet

Cette épreuve de 3 h 30 porte sur la production d’électricité d’une île des Canaries et sur la salle des turbines de sa centrale hydraulique. La partie commune (14 points) traite des réservoirs, du turbinage, du bilan de production, du stockage par les véhicules électriques et de la supervision du parc. La partie Architecture et Construction (6 points) étudie l’isolation des murs et la résistance des poutres.

## Partie commune — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1

#### Solution

| Pilier | Exigence du DT1 | Argument |
| --- | --- | --- |
| Environnemental | **1.1** | Réduire les émissions de CO₂ liées à la production d’électricité. |
| Sociétal | **1.2** | Assurer l’accès à l’eau douce pour l’agriculture locale. |
| Économique | **1.4** | Réduire les coûts de transport du diesel vers l’île. |

### Q1.2

#### Solution

Le réservoir haut du DT2 est prévu pour **556 000 m³**. Le DT1 chiffre le besoin annuel en eau douce pour l’agriculture à **350 000 m³** (id 1.2.1). Le volume prévu dépasse le besoin de **206 000 m³**.

### Q1.3

#### Solution

Le DT3 donne une longueur de 264,19 m et une largeur de 113,78 m. Avec la profondeur de 12 m et le modèle rectangulaire demandé, le volume s’écrit $V_{\mathrm{Sup}}=L\ell h$.

$$\boxed{V_{\mathrm{Sup}}\approx 360\,714\ \mathrm{m^3}}$$

**L’exigence est satisfaite** avec ce modèle. Le volume estimé dépasse le besoin de 350 000 m³ d’environ 10 700 m³.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

### Q2.1

#### Solution

Le DR1 se complète de gauche à droite selon le tableau suivant.

| Fonction | Constituant | Énergie vers le bloc suivant |
| --- | --- | --- |
| Stocker / Alimenter | **Réservoir supérieur** | **Potentielle de pesanteur** |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | — |

### Q2.2

#### Solution

D’après le DT2, l’eau descend de 714 m d’altitude à 54 m. La hauteur de chute est la différence entre ces deux altitudes.

$$h=z_{\mathrm{haut}}-z_{\mathrm{bas}}$$

$$\boxed{h=660\ \mathrm m}$$

Le réservoir bas limite le volume turbinable à 150 000 m³. Avec $m=\rho V_{\mathrm{bas}}$, l’énergie potentielle vaut

$$W_{\mathrm{p,max}}=\rho V_{\mathrm{bas}}gh$$

Avec $\rho=1\,000\ \mathrm{kg\cdot m^{-3}}$ et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, on obtient $9{,}7119\times10^{11}\ \mathrm J$. On divise par $3{,}6\times10^9$ pour convertir les joules en mégawattheures.

$$\boxed{W_{\mathrm{p,max}}\approx 269{,}8\ \mathrm{MW\cdot h}}$$

### Q2.3

#### Solution

$$W_{\mathrm{e,max}}=\eta W_{\mathrm{p,max}}$$

Avec un rendement de 0,85, on obtient

$$\boxed{W_{\mathrm{e,max}}\approx 229{,}3\ \mathrm{MW\cdot h}}$$

### Q2.4

#### Solution

On divise la consommation annuelle par le nombre de jours de l’année.

$$W_{\mathrm{jour}}=\frac{W_{\mathrm{annuel}}}{365}$$

$$\boxed{W_{\mathrm{jour}}\approx 115\ \mathrm{MW\cdot h}}$$

L’application numérique utilise 42 000 MW·h par an. L’énergie maximale retenue par le sujet, 230 MW·h, correspond à **environ deux jours de consommation moyenne**.

### Q2.5

#### Solution

Le DT2 indique quatre turbines Pelton de 2,83 MW chacune. Leurs puissances s’ajoutent.

$$P_{\max}=nP_{\mathrm{unitaire}}$$

$$\boxed{P_{\max}=11{,}32\ \mathrm{MW}}$$

**La STEP peut couvrir l’appel de pointe de 7,5 MW** en turbinage, tant que la réserve d’eau le permet.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1

#### Solution

Les points extrêmes du DT4 se lisent pour chaque année.

| Année | Plus forte production éolienne | Plus faible production éolienne |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

### Q3.2

#### Solution

Dans le bilan du DT5, la production renouvelable est comptée dans la colonne éolienne. La part renouvelable exprimée en pourcentage s’obtient par

$$p_{\mathrm{ren}}=100\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}$$

| Période du DR2 | Production électrique totale (MW·h) | Production éolienne (MW·h) | Part renouvelable |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,13 %** |
| Année 2024 | 63 677 | 31 845 | **50,01 %** |

**L’objectif de 80 % tout au long de l’année (id 1.3.1) est manqué.** Le taux dépasse le seuil en juillet et reste en dessous en décembre. Le taux annuel est également en dessous du seuil.

### Q3.3

#### Solution

Le DT6 donne **956 g éq. CO₂ par kW·h pour le diesel** et **13 g éq. CO₂ par kW·h pour l’éolien**. Avec les énergies en MW·h, les facteurs valent respectivement 0,956 et 0,013 tonne d’équivalent CO₂ par MW·h.

$$m_{2024}=I_{\mathrm{diesel}}W_{\mathrm{diesel}}+I_{\text{éolien}}W_{\text{éolien}}$$

$$m_{2024}=0{,}956\times31\,832+0{,}013\times31\,845$$

$$\boxed{m_{2024}\approx 30\,845\ \text{t éq. CO}_2}$$

### Q3.4

#### Solution

Pour produire les mêmes 63 677 MW·h uniquement au diesel, la masse émise serait

$$m_{\text{réf}}=I_{\mathrm{diesel}}W_{\mathrm{total}}$$

$$\boxed{m_{\text{réf}}\approx 60\,875\ \text{t éq. CO}_2}$$

Le gain est la différence entre cette référence et les émissions du mix réel.

$$\Delta m=m_{\text{réf}}-m_{2024}$$

$$\boxed{\Delta m\approx 30\,030\ \text{t éq. CO}_2}$$

**L’exigence de réduction annuelle supérieure à 17 500 t (id 1.1.1) est respectée.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1

#### Solution

Pour une pente de 5 %, l’angle s’obtient par $\alpha=\arctan(5/100)$, soit environ 2,86°. Avec les données du DT7,

$$P_x=mg\sin\alpha$$

$$\boxed{P_x\approx 735\ \mathrm N}$$

Cette composante s’oppose à la montée. La force motrice compense aussi les résistances aérodynamique et de roulement.

$$F_{\mathrm{motrice}}=F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x$$

Avec 55,5 N et 178 N pour les deux résistances, on obtient

$$\boxed{F_{\mathrm{motrice}}\approx 968\ \mathrm N}$$

### Q4.2

#### Solution

On utilise la force imposée de 1 000 N et la vitesse de $40/3{,}6\ \mathrm{m\cdot s^{-1}}$.

$$P=Fv$$

$$\boxed{P\approx 11{,}1\ \mathrm{kW}}$$

La puissance électrique nécessaire selon le rendement donné est

$$P_{\mathrm e}=\frac{P}{\eta}$$

$$\boxed{P_{\mathrm e}\approx 13{,}9\ \mathrm{kW}}$$

### Q4.3

#### Solution

La durée du trajet aller vaut $25/60\ \mathrm h$ et la puissance moyenne mesurée vaut 14 kW.

$$W_{\mathrm{aller}}=P_{\mathrm{moy}}\,t_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{aller}}\approx 5{,}83\ \mathrm{kW\cdot h}}$$

$$W_{\mathrm{retour}}=(1-0{,}35)W_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{retour}}\approx 3{,}79\ \mathrm{kW\cdot h}}$$

On peut utiliser 80 % des 41 kW·h, soit 32,8 kW·h. Après les deux trajets, la quantité injectable vaut

$$W_{\mathrm{rest}}=0{,}80W_{\mathrm{batterie}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}$$

$$\boxed{W_{\mathrm{rest}}\approx 23{,}2\ \mathrm{kW\cdot h}}$$

### Q4.4

#### Solution

Deux jours représentent 48 h, à une puissance moyenne de 5 200 kW.

$$W_{\mathrm{supp}}=P_{\mathrm{moy}}\,\Delta t$$

$$\boxed{W_{\mathrm{supp}}=249\,600\ \mathrm{kW\cdot h}}$$

Chaque voiture fournit 23 kW·h selon l’hypothèse retenue. On arrondit le quotient à l’entier supérieur.

$$N_{\min}=\left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{voiture}}}\right\rceil$$

$$\boxed{N_{\min}=10\,853}$$

Pour 11 000 habitants, ce résultat représente presque une voiture compatible et disponible par habitant. **Le V2G seul nécessiterait un parc de véhicules très difficile à mobiliser pour ces deux jours.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1

#### Solution

D’après le DT8, l’adresse de l’éolienne 5 sur le réseau exploitant est **172.16.32.25**, avec le préfixe /20.

### Q5.2

#### Solution

Le préfixe /20 du DT8 fixe 20 bits à 1 dans le masque. Les deux premiers octets valent 255, le troisième est $(11110000)_2$ (240) et le dernier vaut 0. Le masque est donc **255.255.240.0**. Onze bits hôte donnent 2 046 adresses utilisables. Les 12 bits hôte du /20 permettent de couvrir les 2 500 machines mentionnées dans le DT1.

| Adresse | Valeur |
| --- | --- |
| Réseau | 172.16.32.0 |
| Première machine | **172.16.32.1** |
| Dernière machine | **172.16.47.254** |
| Diffusion | **172.16.47.255** |

Les 4 bits hôte du troisième octet donnent un bloc de 16 valeurs, de 32 à 47. Les 8 bits du dernier octet vont de 0 à 255.

### Q5.3

#### Solution

Les 12 bits hôte donnent $2^{12}$ adresses. On réserve l’adresse réseau et l’adresse de diffusion.

$$\boxed{N_{\text{hôtes}}=2^{12}-2}$$

**Le réseau peut adresser 4 094 machines.** Cette capacité suffit pour le maximum de 2 500 machines par réseau fixé par l’exigence 1.5.1. Pour vérifier le respect de ce plafond en exploitation, il faudrait connaître le nombre de machines effectivement connectées.

### Q5.4

#### Solution

Les bits à 1 occupent les rangs 6, 5, 2, 1 et 0.

$$(01100111)_2=2^6+2^5+2^2+2^1+2^0$$

$$\boxed{(01100111)_2=(103)_{10}}$$

Le DT9 présente une droite passant par l’origine et donnant 100 °C pour 200 unités numériques. Pour une valeur décimale $n$, la température en degrés Celsius vaut $T(n)=0{,}5n$.

$$\boxed{T(103)=51{,}5\ ^\circ\mathrm C}$$

**La température est inférieure au seuil de 80 °C.** La mesure n’indique aucun échauffement anormal à cet instant.

## Partie spécifique — Architecture et Construction — Salle des turbines

## Partie A — Comment vérifier la conformité aux exigences d’isolation thermique et acoustique de la salle des turbines ?

### QA.1

#### Solution

| Exigence du DTS1 | Critère associé |
| --- | --- |
| Isolation thermique (id 1.4.1.1) | **Coefficient de transmission $U$ inférieur ou égal à 0,36 W·m⁻²·K⁻¹.** |
| Isolation acoustique (id 1.4.2.1) | **Indice d’affaiblissement $R$ strictement supérieur à 50 dB.** |

Les exigences générales correspondantes fixent une température intérieure entre 5 °C et 25 °C et une hausse maximale du niveau sonore de 5 dB le jour et de 3 dB la nuit par rapport à la situation initiale.

### QA.2

#### Solution

Le béton et l’isolant sont en série. On néglige la finition et l’enduit et on ajoute les résistances superficielles.

$$R_{\mathrm{th,mur}}=R_{\mathrm{si}}+\frac{e_{\text{béton}}}{\lambda_{\text{béton}}}+\frac{e_{\mathrm{isolant}}}{\lambda_{\mathrm{isolant}}}+R_{\mathrm{se}}$$

$$R_{\mathrm{th,mur}}=0{,}13+\frac{0{,}300}{1{,}5}+\frac{0{,}050}{0{,}02}+0{,}04$$

$$\boxed{R_{\mathrm{th,mur}}=2{,}87\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

### QA.3

#### Solution

$$U=\frac{1}{R_{\mathrm{th,mur}}}$$

$$\boxed{U\approx 0{,}348\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

Ce coefficient est inférieur à 0,36 W·m⁻²·K⁻¹. **L’exigence d’isolation thermique du mur est respectée.**

### QA.4

#### Solution

On retient la masse volumique du béton des parois verticales (2 300 kg·m⁻³) et celle de la laine de verre (30 kg·m⁻³).

$$M_{\mathrm{mur}}=\rho_{\text{béton}}e_{\text{béton}}+\rho_{\mathrm{isolant}}e_{\mathrm{isolant}}$$

$$M_{\mathrm{mur}}=2\,300\times0{,}300+30\times0{,}050$$

$$\boxed{M_{\mathrm{mur}}=691{,}5\ \mathrm{kg\cdot m^{-2}}}$$

### QA.5

#### Solution

On applique la loi de masse du DTS3 avec $f=500\ \mathrm{Hz}$ et la masse surfacique imposée de 700 kg·m⁻².

$$R_{\mathrm{mur}}=20\log_{10}(f)+20\log_{10}(M_{\mathrm{mur}})-47$$

$$\boxed{R_{\mathrm{mur}}\approx 63{,}9\ \mathrm{dB}}$$

L’indice est supérieur à 50 dB. **L’exigence d’isolation acoustique du mur est respectée à 500 Hz dans ce modèle.**

## Partie B — Comment vérifier le choix des poutres supportant les machines électro-hydrauliques ?

### QB.1

#### Solution

La machine pèse 90 000 N, répartis également sur les deux poutres de longueur 5 m (DTS4). Le poids de la plaque est négligé. La charge linéique due à la machine vaut

$$q_{\mathrm{poutre}}=\frac{P_{\mathrm{machine}}}{2L}$$

$$\boxed{q_{\mathrm{poutre}}=9\,000\ \mathrm{N\cdot m^{-1}}}$$

Pour cette charge permanente, le coefficient à l’ELU est 1,35.

$$q_{\mathrm{tot,ELU}}=1{,}35\,q_{\mathrm{poutre}}$$

$$\boxed{q_{\mathrm{tot,ELU}}=12\,150\ \mathrm{N\cdot m^{-1}}}$$

Ce calcul néglige le poids propre de la poutre. Si on l’inclut dans les charges permanentes, la masse linéique de 12,9 kg·m⁻¹ de l’IPE 140 (DTS7) conduit à

$$1{,}35\,(9\,000+12{,}9\times9{,}81)\approx 12\,321\ \mathrm{N\cdot m^{-1}}$$

### QB.2

#### Solution

Le **modèle 2 du DTS5** convient. La poutre repose sur deux amortisseurs modélisés par une articulation et un appui simple. Les appuis permettent la rotation et le poids transmis par la plaque est uniformément réparti sur la portée.

### QB.3

#### Solution

La courbe de moment fléchissant du DTS6, légendée « ELU », atteint son maximum à mi-portée, soit à 2,50 m.

$$\boxed{M_{\mathrm{fz,sim}}\approx 28\,130\ \mathrm{N\cdot m}}$$

Pour deux appuis et une charge uniforme, la symétrie donne une réaction $qL/2$ à chaque appui. Le bilan des moments à mi-portée donne $M_{\max}=qL^2/8$. Avec les 13 000 N·m⁻¹ imposés dans l’énoncé sur 5 m, on trouve

$$\boxed{M_{\mathrm{fz,ELU}}=40\,625\ \mathrm{N\cdot m}}$$

**La lecture de la simulation et le calcul sous la charge imposée diffèrent.** Le tracé correspond à une charge d’environ 9 000 N·m⁻¹.

### QB.4

#### Solution

Pour l’IPE 140, le DTS7 donne $h=0{,}140\ \mathrm m$ et $I_z=541\ \mathrm{cm^4}$. Le moment quadratique vaut $5{,}41\times10^{-6}\ \mathrm{m^4}$. La contrainte maximale de flexion est

$$\sigma_{\max}=\frac{|M_{\mathrm{fz}}|}{I_z}\frac{h}{2}$$

Avec le moment lu à la question B.3, on obtient

$$\boxed{\sigma_{\mathrm{sim}}\approx 364\ \mathrm{MPa}}$$

Avec le moment calculé sous la charge ELU de 13 000 N·m⁻¹, on obtient

$$\boxed{\sigma_{\mathrm{ELU}}\approx 526\ \mathrm{MPa}}$$

### QB.5

#### Solution

L’épaisseur de semelle de l’IPE 140 vaut 6,9 mm (DTS7). La ligne $t\le16\ \mathrm{mm}$ du DTS8 donne pour l’acier S275

$$\boxed{f_y=275\ \mathrm{MPa}}$$

Les contraintes de 364 MPa (moment lu) et de 526 MPa (charge ELU imposée) dépassent toutes deux cette limite élastique. **Les poutres IPE 140 sont insuffisantes en flexion.**

## Bilan

Le bilan distingue la puissance instantanée de la STEP de son énergie stockée. La STEP peut répondre à la pointe de 7,5 MW avec une réserve d’eau suffisante. En 2024, la production atteint environ 50 % d’énergie renouvelable et le gain d’émissions dépasse le seuil de 17 500 t éq. CO₂. Le mur atteint les deux critères d’isolation étudiés. La vérification en flexion écarte l’IPE 140 avec les deux valeurs de moment.
