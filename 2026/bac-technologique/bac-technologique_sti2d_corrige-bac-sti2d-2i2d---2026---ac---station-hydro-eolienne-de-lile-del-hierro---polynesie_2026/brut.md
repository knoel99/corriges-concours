# Bac technologique STI2D — Corrigé — Bac STI2D-2I2D - 2026 - AC - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Max standard

## Présentation du sujet

El Hierro, dans les Canaries, est isolée du réseau électrique des autres îles. Ses cinq éoliennes alimentent les usagers et permettent de remonter de l’eau vers un réservoir d’altitude. En période de vent faible, la station de transfert d’énergie par pompage (STEP) restitue une partie de cette énergie.

L’épreuve dure **3 h 30**. Les vingt questions communes portent sur l’eau, l’électricité, les émissions, le stockage dans les véhicules et la supervision du parc. Les dix questions d’architecture et construction concernent les murs de la salle des turbines et les poutres qui supportent les machines.

## Partie commune (14 points) — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1
#### Solution

Le DT1 relie chacun des trois piliers à un effet concret de l’exploitation de la station.

| Pilier | Exigence du DT1 | Argument |
|---|---|---|
| Environnemental | 1.1 | La substitution d’électricité renouvelable à une partie de la production diesel réduit les émissions de CO₂. |
| Sociétal | 1.2 | Le stockage d’eau douce en altitude assure aux agriculteurs une réserve pour l’irrigation. |
| Économique | 1.4 | La baisse des besoins en diesel réduit les coûts de transport du combustible vers l’île. |

### Q1.2
#### Solution

Le DT2 prévoit **556 000 m³** pour le réservoir supérieur. L’exigence 1.2.1 du DT1 évalue le besoin agricole annuel à 350 000 m³.

$$
\begin{aligned}
\Delta V &= V_{\text{prévu}}-V_{\mathrm{agriculture}} \\
&= (556\,000-350\,000)\ \mathrm{m^3} \\
&= 206\,000\ \mathrm{m^3}.
\end{aligned}
$$

La capacité prévue couvre donc le besoin annuel avec **206 000 m³ de marge**.

### Q1.3
#### Solution

Les dimensions relevées sur le DT3 sont 264,19 m et 113,78 m. Pour un bassin rectangulaire de profondeur constante $p$, on obtient

$$
\begin{aligned}
V_{\mathrm{sup}} &= L\,\ell\,p \\
&= 264{,}19\times113{,}78\times12\ \mathrm{m^3} \\
&\approx 360\,714\ \mathrm{m^3}.
\end{aligned}
$$

Il reste une marge d’environ **10 714 m³** au-dessus des 350 000 m³ requis. **La capacité estimée satisfait l’exigence agricole** dans ce modèle.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

### Q2.1
#### Solution

En turbinage, l’eau descend du réservoir supérieur et entraîne la turbine. L’arbre de celle-ci entraîne l’alternateur. Le DR1 se complète de gauche à droite.

| Fonction du DR1 | Constituant | Énergie transmise au constituant suivant |
|---|---|---|
| Stocker / Alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Électrique, vers les usagers |

### Q2.2
#### Solution

Le DT2 donne les altitudes des deux réservoirs. La hauteur de chute vaut

$$
\begin{aligned}
h &= z_{\mathrm{sup}}-z_{\mathrm{inf}} \\
&= (714-54)\ \mathrm{m} \\
&= \boxed{660\ \mathrm{m}}.
\end{aligned}
$$

Le réservoir inférieur limite le volume transférable à 150 000 m³. Avec une masse volumique de $1\,000\ \mathrm{kg\,m^{-3}}$, la masse d’eau transférable est $m=\rho V_{\mathrm{inf}}$, soit $1{,}50\times10^8\ \mathrm{kg}$.

$$
\begin{aligned}
W_{\mathrm{p,max}} &= mgh \\
&= 1{,}50\times10^8\times9{,}81\times660\ \mathrm{J} \\
&= 9{,}7119\times10^{11}\ \mathrm{J}.
\end{aligned}
$$

Un mégawattheure représente $3{,}6\times10^9\ \mathrm{J}$. La conversion donne

$$
\boxed{W_{\mathrm{p,max}}=269{,}775\ \mathrm{MWh}}.
$$

### Q2.3
#### Solution

Le rendement de turbinage est le rapport de l’énergie électrique produite à l’énergie potentielle consommée.

$$
\begin{aligned}
W_{\mathrm{e,max}} &= \eta W_{\mathrm{p,max}} \\
&= 0{,}85\times269{,}775\ \mathrm{MWh} \\
&\approx 229{,}3\ \mathrm{MWh}.
\end{aligned}
$$

**La STEP peut restituer environ 229 MWh d’électricité.**

### Q2.4
#### Solution

Les 42 GWh consommés en une année représentent 42 000 MWh. Sur une année de 365 jours, la consommation journalière moyenne vaut

$$
\begin{aligned}
E_{\mathrm{jour}} &= \frac{E_{\mathrm{an}}}{365} \\
&= \frac{42\,000}{365}\ \mathrm{MWh} \\
&\approx 115{,}1\ \mathrm{MWh}.
\end{aligned}
$$

L’énoncé retient 230 MWh d’énergie électrique disponible. Le nombre de journées couvertes est donc

$$
\begin{aligned}
n &= \frac{W_{\mathrm{disponible}}}{E_{\mathrm{jour}}} \\
&= \frac{230}{42\,000/365} \\
&\approx 2{,}00.
\end{aligned}
$$

La réserve correspond à **environ deux jours de consommation moyenne**.

### Q2.5
#### Solution

Le DT2 indique quatre turbines Pelton de 2,83 MW chacune. En fonctionnement simultané à pleine puissance,

$$
\begin{aligned}
P_{\max} &= nP_{\mathrm{unitaire}} \\
&= 4\times2{,}83\ \mathrm{MW} \\
&= 11{,}32\ \mathrm{MW}.
\end{aligned}
$$

La puissance disponible dépasse de 3,82 MW la pointe de 7,5 MW. **La STEP peut répondre aux appels de puissance de l’île** tant que la réserve d’eau le permet.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1
#### Solution

Sur l’ensemble des vingt-quatre mois du DT4, le maximum est atteint en **août 2024** (5 371 MWh) et le minimum en **novembre 2024** (367 MWh). Ces valeurs figurent dans le DT5. Pour 2023 prise séparément, le maximum est en **août** et le minimum en **octobre**.

### Q3.2
#### Solution

Le DT5 répartit la production entre le diesel et l’éolien. Le pompage puis le turbinage permettent de différer l’utilisation de l’énergie éolienne. Pour chaque période, la part renouvelable en pourcentage vaut

$$
r=100\,\frac{E_{\text{éolien}}}{E_{\mathrm{totale}}}.
$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | 80,26 % |
| Décembre 2024 | 4 560 | 1 921 | 42,13 % |
| Année 2024 | 63 677 | 31 845 | 50,01 % |

En juillet, le rapport $4\,911/6\,119$ dépasse 80 %. En décembre, la part n’est que de 42 % et, sur l’année, elle est de 50 % à l’unité près. **L’exigence 1.3.1 de 80 % tout au long de l’année n’est pas satisfaite.**

### Q3.3
#### Solution

Le DT6 donne des intensités de **956 g éq. CO₂/kWh pour le diesel** et de **13 g éq. CO₂/kWh pour l’éolien**. Pour une production $E$ en MWh et une intensité $i$ en g éq. CO₂/kWh, la masse en tonnes équivalent CO₂ vaut

$$
m=\frac{E\times1\,000\times i}{10^6}.
$$

On applique cette relation aux deux productions annuelles du DT5.

| Filière | Production (MWh) | Calcul de la masse (t éq. CO₂) | Résultat (t éq. CO₂) |
|---|---:|---:|---:|
| Diesel | 31 832 | $31\,832\times956/1\,000$ | 30 431,392 |
| Éolien | 31 845 | $31\,845\times13/1\,000$ | 413,985 |
| Ensemble | 63 677 | $30\,431{,}392+413{,}985$ | 30 845,377 |

**La production de 2024 a émis environ 30 845 t éq. CO₂.**

### Q3.4
#### Solution

Pour produire la même énergie uniquement au diesel, la masse émise en tonnes équivalent CO₂ aurait été

$$
\begin{aligned}
m_{\text{réf}} &= \frac{E_{\mathrm{totale}}\,i_{\mathrm{diesel}}}{1\,000} \\
&= \frac{63\,677\times956}{1\,000} \\
&= 60\,875{,}212.
\end{aligned}
$$

Le gain annuel en tonnes équivalent CO₂ vaut donc

$$
\begin{aligned}
\Delta m &= m_{\text{réf}}-m_{\mathrm{2024}} \\
&= 60\,875{,}212-30\,845{,}377 \\
&= 30\,029{,}835.
\end{aligned}
$$

Avec **environ 30 030 t éq. CO₂ évitées**, la réduction dépasse les 17 500 tonnes demandées. **L’exigence 1.1.1 est respectée.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1
#### Solution

La pente de 5 % correspond à un angle $\alpha=\arctan(5/100)$, soit environ $2{,}86^\circ$. Avec la convention de l’énoncé, $P_x$ désigne la valeur positive de la composante du poids qui s’oppose à la montée.

$$
\begin{aligned}
P_x &= mg\sin\alpha \\
&= 1\,500\times9{,}81\times\sin(\arctan(0{,}05))\ \mathrm{N} \\
&\approx \boxed{734{,}8\ \mathrm{N}}.
\end{aligned}
$$

À vitesse constante, la force motrice compense les trois résistances du DT7.

$$
\begin{aligned}
F_{\mathrm{motrice}} &= F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x \\
&\approx (55{,}5+178+734{,}8)\ \mathrm{N} \\
&\approx \boxed{968{,}3\ \mathrm{N}}.
\end{aligned}
$$

### Q4.2
#### Solution

L’énoncé fixe ici la force à **1 000 N**. La vitesse de 40 km/h correspond à $40/3{,}6$ mètres par seconde. La puissance mécanique aux roues vaut

$$
\begin{aligned}
P &= F_{\mathrm{motrice}}v \\
&= 1\,000\times\frac{40}{3{,}6}\ \mathrm{W} \\
&\approx \boxed{11{,}11\ \mathrm{kW}}.
\end{aligned}
$$

Le rendement de la chaîne batterie-roues est de 80 %. La puissance électrique absorbée vaut donc

$$
\begin{aligned}
P_e &= \frac{P}{\eta} \\
&= \frac{1\,000\times40}{3{,}6\times0{,}80}\ \mathrm{W} \\
&\approx \boxed{13{,}89\ \mathrm{kW}}.
\end{aligned}
$$

### Q4.3
#### Solution

La puissance moyenne **mesurée** à l’aller est de 14 kW pendant 25 minutes. Le retour consomme 65 % de l’énergie de l’aller.

$$
\begin{aligned}
W_{\mathrm{aller}} &= \overline{P_e}\,\Delta t \\
&= 14\times\frac{25}{60}\ \mathrm{kWh} \\
&\approx 5{,}83\ \mathrm{kWh} \\
W_{\mathrm{retour}} &= (1-0{,}35)W_{\mathrm{aller}} \\
&\approx 3{,}79\ \mathrm{kWh}.
\end{aligned}
$$

L’aller-retour consomme 9,625 kWh avant arrondi. La batterie contient alors 31,375 kWh. La limite de décharge de 80 % oblige à conserver 20 % des 41 kWh initiaux, soit 8,2 kWh. L’énergie mobilisable vaut

$$
\begin{aligned}
W_{\mathrm{rest}} &= 0{,}80\,W_{\mathrm{batterie}}-W_{\mathrm{aller}}-W_{\mathrm{retour}} \\
&= \left(0{,}80\times41-1{,}65\times14\times\frac{25}{60}\right)\mathrm{kWh} \\
&= 23{,}175\ \mathrm{kWh}.
\end{aligned}
$$

**La voiture peut fournir environ 23,2 kWh au réseau** en conservant la réserve imposée.

### Q4.4
#### Solution

Le V2G permet de restituer au réseau l’énergie disponible dans les batteries des véhicules. Les deux jours supplémentaires représentent 48 h à une puissance moyenne de 5 200 kW.

$$
\begin{aligned}
W_{\mathrm{supp}} &= P_{\mathrm{moy}}\Delta t \\
&= 5\,200\times48\ \mathrm{kWh} \\
&= \boxed{249\,600\ \mathrm{kWh}}.
\end{aligned}
$$

À raison de 23 kWh par voiture comme l’impose la question, il faut arrondir le quotient à l’entier supérieur.

$$
\begin{aligned}
N_{\min} &= \left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{voiture}}}\right\rceil \\
&= \left\lceil\frac{249\,600}{23}\right\rceil \\
&= 10\,853.
\end{aligned}
$$

Avec 10 852 voitures, on obtiendrait 249 596 kWh, soit 4 kWh de moins que le besoin. Il faudrait **10 853 voitures disponibles pour 11 000 habitants**, soit presque une par habitant. **Le V2G seul paraît irréaliste pour assurer ces deux jours supplémentaires.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1
#### Solution

Sur le DT8, l’interface de l’éolienne 5 reliée au réseau exploitant porte l’adresse **`172.16.32.25/20`**.

### Q5.2
#### Solution

Le préfixe `/20` fixe les vingt premiers bits du masque à 1, soit deux octets complets et quatre bits du troisième octet. Le masque binaire `11111111.11111111.11110000.00000000` donne **`255.255.240.0`**.

Le troisième octet du réseau `172.16.32.0/20` vaut 32, soit `00100000` en binaire. Les quatre premiers bits sont fixes. Quand les quatre bits d’hôte valent tous 1, on obtient `00101111`, soit 47. Le quatrième octet varie de 0 à 255.

| Rôle | Adresse IPv4 |
|---|---|
| Réseau | `172.16.32.0` |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion | **`172.16.47.255`** |

### Q5.3
#### Solution

Les 12 bits d’hôte permettent $2^{12}$ combinaisons, dont deux sont réservées au réseau et à la diffusion.

$$
\begin{aligned}
N_{\max} &= 2^{32-20}-2 \\
&= 4\,094.
\end{aligned}
$$

**Le réseau peut adresser les 2 500 machines** prévues au maximum par l’exigence 1.5.1 du DT1.

### Q5.4
#### Solution

Les bits à 1 de l’octet transmis ont pour poids 64, 32, 4, 2 et 1.

$$
\begin{aligned}
(01100111)_2 &= 2^6+2^5+2^2+2^1+2^0 \\
&= 103.
\end{aligned}
$$

La droite du DT9 passe par l’origine et associe le code 200 à 100 °C. Pour un code $c$, la température s’obtient par proportionnalité.

$$
\begin{aligned}
T &= \frac{100}{200}\,c\ ^\circ\mathrm{C} \\
&= \frac{100}{200}\times103\ ^\circ\mathrm{C} \\
&= 51{,}5\ ^\circ\mathrm{C}.
\end{aligned}
$$

La lecture donne **environ 52 °C**, en dessous du seuil de 80 °C. **Aucun échauffement anormal du réducteur n’est détecté à cet instant.**

## Partie spécifique (6 points) — Architecture et construction · Salle des turbines

## Partie A — Comment vérifier la conformité aux exigences d’isolation thermique et acoustique de la salle des turbines ?

### QA.1
#### Solution

Le DTS1 fixe deux critères pour les parois de la salle des turbines.

- En **isolation thermique** (1.4.1.1), le coefficient de transmission doit vérifier $U\leq 0{,}36\ \mathrm{W\,m^{-2}\,K^{-1}}$.
- En **isolation acoustique** (1.4.2.1), l’indice d’affaiblissement doit vérifier $R>50\ \mathrm{dB}$.

Ces critères contribuent à maintenir la température intérieure entre 5 °C et 25 °C et à limiter l’augmentation du niveau sonore à 5 dB le jour et 3 dB la nuit.

### QA.2
#### Solution

Chaque couche d’épaisseur $e$ et de conductivité $\lambda$ a pour résistance thermique surfacique $R_{\mathrm{th}}=e/\lambda$. La finition et l’enduit sont négligeables d’après le DTS2.

| Élément | Épaisseur (m) | Conductivité (W·m⁻¹·K⁻¹) | Résistance (m²·K·W⁻¹) |
|---|---:|---:|---:|
| Surface extérieure | — | — | 0,04 |
| Béton | 0,300 | 1,5 | 0,20 |
| Isolant | 0,050 | 0,02 | 2,50 |
| Surface intérieure | — | — | 0,13 |

Les résistances s’ajoutent en série.

$$
\begin{aligned}
R_{\mathrm{th,mur}} &= R_{\mathrm{se}}+R_{\text{béton}}+R_{\mathrm{isolant}}+R_{\mathrm{si}} \\
&= (0{,}04+0{,}20+2{,}50+0{,}13)\ \mathrm{m^2\,K\,W^{-1}} \\
&= \boxed{2{,}87\ \mathrm{m^2\,K\,W^{-1}}}.
\end{aligned}
$$

### QA.3
#### Solution

$$
\begin{aligned}
U &= \frac{1}{R_{\mathrm{th,mur}}} \\
&= \frac{1}{2{,}87}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
&\approx 0{,}348\ \mathrm{W\,m^{-2}\,K^{-1}}.
\end{aligned}
$$

Ce coefficient est inférieur au maximum de $0{,}36\ \mathrm{W\,m^{-2}\,K^{-1}}$. **Le mur respecte l’exigence d’isolation thermique.**

### QA.4
#### Solution

Pour une paroi verticale, le DTS3 donne une masse volumique de 2 300 kg/m³ pour le béton lourd et de 30 kg/m³ pour la laine de verre. Les masses par unité de surface s’ajoutent.

$$
\begin{aligned}
M_{\mathrm{mur}} &= \rho_{\text{béton}}e_{\text{béton}}+\rho_{\mathrm{isolant}}e_{\mathrm{isolant}} \\
&= (2\,300\times0{,}300+30\times0{,}050)\ \mathrm{kg\,m^{-2}} \\
&= \boxed{691{,}5\ \mathrm{kg\,m^{-2}}}.
\end{aligned}
$$

### QA.5
#### Solution

Pour la suite de l’étude, l’énoncé retient une masse surfacique de 700 kg/m². À la fréquence de 500 Hz, la loi de masse du DTS3 donne l’indice d’affaiblissement en décibels.

$$
\begin{aligned}
R_{\mathrm{mur}} &= 20\log_{10}(f)+20\log_{10}(M_{\mathrm{mur}})-47 \\
&= 20\log_{10}(500)+20\log_{10}(700)-47 \\
&\approx 63{,}9.
\end{aligned}
$$

L’affaiblissement de **63,9 dB** dépasse le seuil de 50 dB. **L’exigence acoustique du mur est satisfaite à 500 Hz.**

## Partie B — Comment vérifier le choix des poutres supportant les machines électro-hydrauliques ?

### QB.1
#### Solution

La plaque de poids négligeable répartit les 90 kN d’une machine sur deux poutres de longueur $L$ égale à 5 m (DTS4). La charge uniforme par poutre est

$$
\begin{aligned}
q_{\mathrm{poutre}} &= \frac{P_{\mathrm{machine}}}{2L} \\
&= \frac{90\,000}{2\times5}\ \mathrm{N\,m^{-1}} \\
&= \boxed{9\,000\ \mathrm{N\,m^{-1}}}.
\end{aligned}
$$

La charge de la machine est permanente. À l’état limite ultime (ELU), en l’absence de charge variable,

$$
\begin{aligned}
q_{\mathrm{tot,ELU}} &= 1{,}35\,q_{\mathrm{poutre}} \\
&= 1{,}35\times9\,000\ \mathrm{N\,m^{-1}} \\
&= \boxed{12\,150\ \mathrm{N\,m^{-1}}}.
\end{aligned}
$$

### QB.2
#### Solution

On retient **le modèle 2 du DTS5**. Chaque poutre repose sur deux supports amortisseurs supposés rigides, modélisés par une articulation à une extrémité et un appui simple à l’autre. La plaque répartit la charge sur toute la portée.

### QB.3
#### Solution

Sur le deuxième diagramme du DTS6, la parabole du moment fléchissant atteint son maximum à mi-portée, à 2,50 m d’un appui. La graduation $2{,}813\times10^4$ donne

$$
\boxed{M_{fz,\max}\approx 28\,130\ \mathrm{N\,m}}.
$$

La charge de 13 000 N/m annoncée après B.2 conduirait, avec deux appuis et une charge uniforme, à un autre résultat.

$$
\begin{aligned}
M_{\mathrm{th}} &= \frac{qL^2}{8} \\
&= \frac{13\,000\times5^2}{8}\ \mathrm{N\,m} \\
&= 40\,625\ \mathrm{N\,m}.
\end{aligned}
$$

Le premier diagramme indique un effort de 22 500 N à chaque appui. La charge simulée est donc de $2\times22\,500/5$ N/m, soit 9 000 N/m. On retient **28 130 N·m** pour exploiter la simulation demandée.

### QB.4
#### Solution

Pour l’IPE 140, le DTS7 donne une hauteur de 140 mm et un moment quadratique de 541 cm⁴, soit $5{,}41\times10^{-6}\ \mathrm{m^4}$. Les fibres extrêmes sont à 0,070 m de l’axe neutre. Avec le moment relevé en B.3,

$$
\begin{aligned}
\sigma_{\max} &= \frac{M_{fz,\max}}{I_z}\,\frac{h}{2} \\
&= \frac{28\,130\times0{,}070}{5{,}41\times10^{-6}}\ \mathrm{Pa} \\
&\approx 3{,}64\times10^8\ \mathrm{Pa}.
\end{aligned}
$$

**La contrainte maximale déduite de la simulation vaut environ 364 MPa.** Pour le moment théorique de 40 625 N·m, elle atteindrait environ 526 MPa.

### QB.5
#### Solution

L’épaisseur de semelle de l’IPE 140 vaut 6,9 mm (DTS7). La ligne des épaisseurs inférieures ou égales à 16 mm du DTS8 donne pour le S275 une limite élastique **$f_y=275\ \mathrm{MPa}$**.

La contrainte de 364 MPa dépasse cette limite, de même que celle de 526 MPa calculée avec la charge annoncée. **Les poutres IPE 140 en S275 ne conviennent pas.** Il faut augmenter le module de résistance en flexion de la section. À section identique, le S355 resterait insuffisant puisque sa limite élastique de 355 MPa est inférieure à la contrainte simulée.

## Bilan

Le réservoir supérieur couvre le besoin agricole dans le modèle retenu. La STEP peut alimenter une pointe de **7,5 MW** et stocke l’équivalent d’environ **deux jours de consommation moyenne**. En 2024, l’île a évité environ **30 030 t éq. CO₂**, mais la part renouvelable annuelle reste proche de **50 %**. Le V2G exigerait presque une voiture disponible par habitant.

Le réseau exploitant offre assez d’adresses et le réducteur reste sous le seuil d’alerte. Dans la salle des turbines, **le mur satisfait les deux critères d’isolation**. La contrainte de flexion dans les **IPE 140 en S275** dépasse la limite élastique de l’acier.
