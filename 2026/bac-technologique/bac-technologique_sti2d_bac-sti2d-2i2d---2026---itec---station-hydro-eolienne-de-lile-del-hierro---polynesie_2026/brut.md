# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - ITEC - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2383b2d6a9c8e6d57c920f622d5b841d8b71870#diff-78ec8bfcf7e91375f3e1535a9bb639f23aadde3e8b2ca36d9960c2dfe40ded2e) |

## Présentation du sujet

L’épreuve dure 3 h 30. La partie commune (14 points, 2 h 30 indicatives) étudie les réservoirs, le turbinage, la production électrique, le stockage par les véhicules et la supervision du parc. La partie spécifique ITEC (6 points, 1 h indicative) porte sur le calage des pales, l’orientation de la nacelle et la résistance du mât.

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

### Q1.1

#### Solution

| Pilier | Exigence du DT1 et justification |
| --- | --- |
| Environnemental | **1.1**. La réduction des émissions de CO₂ limite l’impact climatique de la production électrique. |
| Sociétal | **1.2**. Les ressources en eau douce disponibles en altitude répondent aux besoins d’irrigation de l’agriculture locale. |
| Économique | **1.4**. La réduction de la dépendance au diesel diminue les coûts de transport du combustible vers l’île. |

### Q1.2

#### Solution

Le DT2 indique un **volume prévu de 556 000 m³** pour le réservoir supérieur. Le DT1 estime les besoins annuels en eau douce de l’agriculture à **350 000 m³**. Le volume prévu dépasse ce besoin de **206 000 m³**.

### Q1.3

#### Solution

Les dimensions lues sur le DT3 sont de 264,19 m et 113,78 m. En assimilant le réservoir à un parallélépipède rectangle de profondeur $d$ de 12 m, son volume vaut

$$
V_{\mathrm{Sup}}=L\ell d
$$

$$
\boxed{V_{\mathrm{Sup}}\simeq 3{,}61\times10^5\,\mathrm{m^3}}
$$

**La capacité estimée dépasse les 350 000 m³ requis pour l’agriculture.**

## Partie 2 — La centrale hydroélectrique de la station répond-t-elle aux appels de puissance électrique de l’île ?

### Q2.1

#### Solution

Le DR1 se complète dans le sens de circulation de l’énergie.

| Fonction | Constituant | Énergie transmise à l’étape suivante |
| --- | --- | --- |
| Stocker / Alimenter | **Réservoir supérieur** | **Potentielle** de pesanteur |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | Électrique vers les usagers |

### Q2.2

#### Solution

Les altitudes des réservoirs du DT2 sont respectivement 714 m et 54 m.

$$
h=z_{\mathrm{haut}}-z_{\mathrm{bas}}
$$

$$
\boxed{h=660\,\mathrm m}
$$

Le volume turbinable est limité par les 150 000 m³ du réservoir inférieur. Avec la masse d’eau $m=\rho V_{\mathrm{bas}}$, l’énergie potentielle disponible vaut

$$
W_{\mathrm{p,max}}=\rho V_{\mathrm{bas}}gh
$$

$$
W_{\mathrm{p,max}}=9{,}7119\times10^{11}\,\mathrm J
$$

Une énergie de $1\,\mathrm{MWh}$ représente $3{,}6\times10^9\,\mathrm J$. La conversion donne

$$
\boxed{W_{\mathrm{p,max}}\simeq 270\,\mathrm{MWh}}
$$

### Q2.3

#### Solution

L’énergie électrique restituée s’obtient en appliquant le rendement de 0,85 à l’énergie potentielle.

$$
W_{\mathrm{e,max}}=\eta W_{\mathrm{p,max}}
$$

$$
\boxed{W_{\mathrm{e,max}}\simeq229{,}3\,\mathrm{MWh}}
$$

Le sujet retient **230 MWh** pour la suite.

### Q2.4

#### Solution

Avec une consommation annuelle de 42 000 MWh sur 365 jours, la consommation journalière moyenne est

$$
W_{\mathrm{jour}}=\frac{W_{\mathrm{an}}}{365}
$$

$$
\boxed{W_{\mathrm{jour}}\simeq115{,}1\,\mathrm{MWh}}
$$

La réserve de turbinage de 230 MWh représente **environ deux jours de consommation moyenne**.

### Q2.5

#### Solution

Le DT2 indique quatre turbines Pelton de 2,83 MW chacune.

$$
P_{\mathrm{STEP,max}}=4P_{\mathrm{turbine}}
$$

$$
\boxed{P_{\mathrm{STEP,max}}=11{,}32\,\mathrm{MW}}
$$

**Cette puissance maximale couvre l’appel de pointe de 7,5 MW**, tant que la réserve d’eau permet le turbinage.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

### Q3.1

#### Solution

Les extrema des deux années se lisent sur le DT4.

| Année | Production éolienne maximale | Production éolienne minimale |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

### Q3.2

#### Solution

Dans le bilan du DT5, l’éolien représente la production renouvelable. Sa part est le rapport

$$
f_{\mathrm{EnR}}=\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}
$$

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,13 %** |
| Année 2024 | 63 677 | 31 845 | **50,01 %** |

Le seuil de 80 % de l’exigence 1.3.1 est atteint en juillet. Décembre et le bilan annuel restent sous le seuil. **L’exigence d’atteindre 80 % tout au long de l’année n’est pas satisfaite.**

### Q3.3

#### Solution

Le DT6 donne **956 g éq. CO₂/kWh pour le diesel** et **13 g éq. CO₂/kWh pour l’éolien**, soit respectivement 0,956 et 0,013 t éq. CO₂ par MWh. Avec $I$ l’intensité carbone et $W$ la production annuelle de chaque filière, on obtient

$$
M_{\mathrm{2024}}=I_{\mathrm{diesel}}W_{\mathrm{diesel}}+I_{\text{éolien}}W_{\text{éolien}}
$$

$$
M_{\mathrm{2024}}=(0{,}956\times31\,832+0{,}013\times31\,845)\,\mathrm t
$$

$$
\boxed{M_{\mathrm{2024}}\simeq30\,845\,\mathrm t}
$$

### Q3.4

#### Solution

Pour une production identique de 63 677 MWh assurée intégralement au diesel, les émissions en tonnes équivalent CO₂ auraient été

$$
M_{\mathrm{tout\,diesel}}=I_{\mathrm{diesel}}W_{\mathrm{total}}
$$

$$
\boxed{M_{\mathrm{tout\,diesel}}\simeq60\,875\,\mathrm t}
$$

Le gain est la différence avec le bilan réel.

$$
\Delta M=M_{\mathrm{tout\,diesel}}-M_{\mathrm{2024}}
$$

$$
\boxed{\Delta M\simeq30\,030\,\mathrm t}
$$

**Le gain dépasse les 17 500 tonnes fixées par l’exigence 1.1.1.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

### Q4.1

#### Solution

L’inclinaison associée à une pente de 5 % se calcule par

$$
\alpha=\arctan\!\left(\frac{p}{100}\right)
$$

$$
\alpha\simeq2{,}86^\circ
$$

Le poids s’oppose à la montée avec une composante de valeur

$$
P_x=mg\sin\alpha
$$

$$
\boxed{P_x\simeq735\,\mathrm N}
$$

La vitesse est constante. La force motrice compense cette composante et les deux résistances du DT7.

$$
F_{\mathrm{motrice}}=P_x+F_{\mathrm{roulement}}+F_{\text{traînée}}
$$

$$
\boxed{F_{\mathrm{motrice}}\simeq968\,\mathrm N}
$$

### Q4.2

#### Solution

Avec les 1 000 N imposés pour cette question et $V=40/3{,}6\,\mathrm{m\,s^{-1}}$, la puissance mécanique nécessaire vaut

$$
P=F_{\mathrm{motrice}}V
$$

$$
\boxed{P\simeq11{,}1\,\mathrm{kW}}
$$

Le rendement global relie cette puissance utile à la puissance électrique fournie.

$$
P_{\mathrm e}=\frac{P}{\eta}
$$

$$
\boxed{P_{\mathrm e}\simeq13{,}9\,\mathrm{kW}}
$$

### Q4.3

#### Solution

Pour l’aller, on utilise la puissance moyenne mesurée de 14 kW pendant $25/60$ h.

$$
W_{\mathrm{aller}}=P_{\mathrm{e,moy}}\Delta t
$$

$$
\boxed{W_{\mathrm{aller}}\simeq5{,}83\,\mathrm{kWh}}
$$

Le retour consomme 65 % de l’énergie de l’aller.

$$
W_{\mathrm{retour}}=0{,}65W_{\mathrm{aller}}
$$

$$
\boxed{W_{\mathrm{retour}}\simeq3{,}79\,\mathrm{kWh}}
$$

La part déchargeable de la batterie est de 80 %. Après déduction des deux trajets, l’énergie disponible pour le réseau est

$$
W_{\mathrm{rest}}=0{,}80W_{\mathrm{bat}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}
$$

$$
\boxed{W_{\mathrm{rest}}\simeq23{,}2\,\mathrm{kWh}}
$$

### Q4.4

#### Solution

Deux jours représentent 48 h. À la puissance moyenne de 5 200 kW, il faut

$$
W_{\mathrm{supp}}=P_{\mathrm{moy}}\Delta t
$$

$$
\boxed{W_{\mathrm{supp}}=249\,600\,\mathrm{kWh}}
$$

À raison de 23 kWh par voiture, le quotient $W_{\mathrm{supp}}/W_{\mathrm{voiture}}$ vaut environ 10 852,17. L’arrondi à l’entier supérieur donne **10 853 voitures**. Cela représente près d’une voiture mobilisable par habitant pour une population de 11 000 habitants. **Le stockage V2G pourrait fournir cette énergie à condition de mobiliser un parc de cette taille, ce qui rend l’objectif très difficile à atteindre.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

### Q5.1

#### Solution

L’interface de l’éolienne 5 reliée au réseau exploitant du DT8 porte l’adresse **`172.16.32.25`**, avec le préfixe `/20`.

### Q5.2

#### Solution

Le réseau doit pouvoir accueillir 2 500 machines. Avec 11 bits d’hôte, seules 2 046 adresses sont utilisables. Avec 12 bits, il y en a 4 094. Le plus petit bloc suffisant réserve donc 12 bits aux hôtes. Sur les 32 bits de l’adresse IPv4, il en reste 20 pour le réseau, ce qui correspond au préfixe `/20` du DT8. Les deux premiers octets du masque valent 255, le troisième vaut 240 en raison de ses quatre bits de poids fort à 1, et le quatrième vaut 0. Le masque est **`255.255.240.0`**.

Le DT8 donne le réseau `172.16.32.0/20`. Les quatre bits d’hôte du troisième octet font varier cet octet de 32 à 47.

| Adresse demandée | IPv4 |
| --- | --- |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion (broadcast) | **`172.16.47.255`** |

### Q5.3

#### Solution

Parmi les adresses obtenues avec les 12 bits d’hôte, on écarte l’adresse du réseau et l’adresse de diffusion.

$$
N_{\text{hôtes}}=2^{12}-2
$$

$$
\boxed{N_{\text{hôtes}}=4\,094}
$$

**Le sous-réseau peut accueillir les 2 500 machines prévues par le DT1.**

### Q5.4

#### Solution

L’octet se convertit en additionnant les poids des bits à 1.

$$
(01100111)_2=2^6+2^5+2^2+2^1+2^0
$$

$$
\boxed{n=103}
$$

La droite du DT9 passe par l’origine et atteint 100 °C pour la valeur décimale 200. Sa pente est de 0,5 °C par unité.

$$
\boxed{T\simeq51{,}5\,^\circ\mathrm C}
$$

**La température est inférieure à 80 °C. Aucune alerte d’échauffement ne se déclenche à cet instant.**

## Partie A — Comment dimensionner les vérins hydrauliques dédiés au réglage du pas des pales des éoliennes ?

### QA.1

#### Solution

La tige se translate par rapport au corps suivant l’axe du vérin. Le modèle spatial usuel d’un guidage cylindrique libre en rotation axiale est le **pivot glissant** de même axe. Le DTS2 identifie une **rotule** en bout de tige.

| Cadre du DRS1 | Tracé des deux liaisons |
| --- | --- |
| À gauche, corps–tige | Relier au corps vert le rectangle du **pivot glissant**. Aligner son grand axe sur les deux segments rouges de la tige. |
| À droite, tige–embase | Centrer la **rotule** à la rencontre des prolongements de la tige rouge et du bras bleu. Relier le cercle au bras bleu et l’arc concentrique à l’œil de la tige rouge. |

Si l’on ne retient que les mouvements dans le plan du DRS1, le pivot glissant se réduit à une **glissière** suivant la tige et la rotule à un **pivot** d’axe perpendiculaire au dessin, comme en O et en B.

### QA.2

#### Solution

Le DTS3 donne **$\alpha_1=2^\circ$** pour la position normale en charge partielle et **$\alpha_2=92^\circ$** pour la mise en drapeau. Le débattement vaut

$$
\Delta\alpha=\alpha_2-\alpha_1
$$

$$
\boxed{\Delta\alpha=90^\circ}
$$

### QA.3

#### Solution

Sur le DRS1, on lit $a=1{,}2\,\mathrm m$, $b=0{,}30\,\mathrm m$ et $R=0{,}80\,\mathrm m$. La longueur du vérin est donnée par

$$
x(\alpha)=\sqrt{a^2+b^2+R^2+2aR\sin\alpha-2bR\cos\alpha}
$$

En évaluant cette loi à $2^\circ$ puis à $92^\circ$, on obtient les longueurs à reporter.

$$
\boxed{x_1\simeq1\,325{,}6\,\mathrm{mm}}
$$

$$
\boxed{x_2\simeq2\,026{,}2\,\mathrm{mm}}
$$

$$
c=x_2-x_1
$$

$$
\boxed{c\simeq700{,}6\,\mathrm{mm}}
$$

### QA.4

#### Solution

Le DTS4 indique une force maximale d’environ $8{,}0\times10^4\,\mathrm N$. Pour un effort exercé sur la pleine section du piston, la relation entre la force et la pression est

$$
F_{\mathrm{max}}=p\frac{\pi D^2}{4}
$$

$$
D=\sqrt{\frac{4F_{\mathrm{max}}}{\pi p}}
$$

Avec $p=20\,\mathrm{MPa}$, on obtient

$$
\boxed{D\simeq71{,}4\,\mathrm{mm}}
$$

**La gamme ISO 6022 du DTS2 convient pour ce dimensionnement**. Ses diamètres de piston vont de 40 à 220 mm et sa course maximale de 2 700 mm dépasse la course requise.

## Partie B — Comment valider la solution électromécanique dédiée au positionnement de la nacelle ?

### QB.1

#### Solution

Pour le NX860VAF, la colonne « Rotation lente » du DTS6 donne **$C_{\mathrm{serv}}=64\,\mathrm{N\,m}$**. Les couples des quatre servomoteurs s’ajoutent à l’entrée de la transmission.

$$
C_{\mathrm{4serv}}=4C_{\mathrm{serv}}
$$

$$
\boxed{C_{\mathrm{4serv}}=256\,\mathrm{N\,m}}
$$

### QB.2

#### Solution

Le couple cumulé de 256 N·m est très inférieur aux $2\times10^6\,\mathrm{N\,m}$ requis au démarrage de la nacelle. **Le réducteur diminue la vitesse angulaire et multiplie le couple disponible en sortie.**

### QB.3

#### Solution

Avec le rendement de 0,98 et le rapport de vitesse $r=4/36\,000$, le bilan de puissance donne

$$
C_{\mathrm{nacelle}}=\eta\frac{C_{\mathrm{4serv}}}{r}
$$

$$
\boxed{C_{\mathrm{nacelle}}\simeq2{,}26\times10^6\,\mathrm{N\,m}}
$$

Ce couple est supérieur à celui exigé au démarrage. **Les quatre servomoteurs associés à cette transmission conviennent pour l’orientation à vitesse lente.**

## Partie C — Comment vérifier que le mât de l’éolienne résiste aux efforts mécaniques sur l’île d’El Hierro ?

### QC.1

#### Solution

L’aire balayée par les pales est celle d’un disque de rayon 35 m.

$$
A=\pi R_{\mathrm p}^2
$$

$$
A\simeq3\,848\,\mathrm{m^2}
$$

Avec la vitesse relative $V_{\mathrm r}$ de 66,8 m/s, l’effort aérodynamique vaut

$$
F_{\mathrm{pales}}=\frac{1}{2}\rho_{\mathrm{air}}AV_{\mathrm r}^{2}C
$$

$$
\boxed{F_{\mathrm{pales}}\simeq16{,}8\,\mathrm{MN}}
$$

L’ensemble nacelle et rotor a une masse de 190 000 kg.

$$
P_{\mathrm{n+r}}=M_{\mathrm{n+r}}g
$$

$$
\boxed{P_{\mathrm{n+r}}\simeq1{,}86\,\mathrm{MN}}
$$

| Emplacement sur le DRS2 | Action à tracer |
| --- | --- |
| Point A | Flèche horizontale vers la droite, dans le sens du vent, pour $F_{\mathrm{pales}}$. |
| Point G | Flèche verticale vers le bas pour $P_{\mathrm{n+r}}$. |
| Le long du mât | Flèches horizontales vers la droite pour la pression répartie du vent, de résultante $F_{\text{mât}}$ égale à 250 kN. |

### QC.2

#### Solution

Le poids transmis en tête soumet le mât à une **compression axiale**. Les actions transversales du vent, appliquées sur les pales et réparties sur le mât, engendrent **une flexion et un effort tranchant**. Le mât est donc soumis à une flexion combinée à la compression.

### QC.3

#### Solution

Les légendes du DTS7 donnent la contrainte maximale de von Mises, le déplacement maximal et la limite élastique du matériau.

$$
\boxed{\sigma_{\mathrm{max}}=9{,}732\,\mathrm{MPa}}
$$

$$
\boxed{u_{\mathrm{max}}=16{,}98\,\mathrm{mm}}
$$

Avec la limite élastique $R_{\mathrm e}$ de 620,4 MPa et le coefficient de sécurité $s$ de 2,5, la contrainte admissible est

$$
\sigma_{\mathrm{adm}}=\frac{R_{\mathrm e}}{s}
$$

$$
\sigma_{\mathrm{adm}}=248{,}16\,\mathrm{MPa}
$$

**La contrainte maximale reste inférieure à la contrainte admissible. Le mât satisfait le critère de résistance pour le cas simulé.**

## Bilan

La STEP couvre la pointe de demande, avec une réserve équivalente à environ deux jours de consommation moyenne. Le bilan 2024 valide l’objectif de réduction des émissions, tandis que la part renouvelable reste insuffisante sur l’année. Deux jours supplémentaires de stockage V2G exigeraient presque un véhicule mobilisable par habitant. Les vérifications ITEC valident la gamme du vérin, le couple disponible à la nacelle et la résistance statique du mât dans le cas étudié.
