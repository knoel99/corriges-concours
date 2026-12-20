# Bac technologique STI2D — Corrigé — Polynésie, septembre 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/254620d004504512b92d0c176d0d905688342026#diff-573c4ffd96599473e9615049cc5f054b312adb746b92260054a2339ad2673517) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux 18ET2D dure quatre heures. Elle étudie d’abord le maillage de la production électrique en France, puis l’implantation et l’exploitation d’une ferme hydrolienne dans le passage du Fromveur, près de l’île d’Ouessant.

## Partie 1 — Le maillage de production électrique en France

### Q1.1

#### Solution

Sur les dix dernières années du DT1 (2005 à 2014), le maximum de consommation annuelle est de **513,1 TWh en 2010**. L’énergie totale produite représentée dans le même document vaut

$$
E_{\mathrm{prod}}=(415{,}9+27{,}0+68{,}2+17{,}0+5{,}9+6{,}6)\ \mathrm{TWh}.
$$

$$
E_{\mathrm{prod}}=540{,}6\ \mathrm{TWh}.
$$

Ce total dépasse le maximum de consommation de **27,5 TWh**. La production représentée suffit à couvrir le besoin sur ce bilan annuel. La couverture des pointes instantanées demande une comparaison en puissance.

### Q1.2

#### Solution

L’hydraulique, l’éolien et le photovoltaïque totalisent $68{,}2+17{,}0+5{,}9$, soit **91,1 TWh**.

$$
\frac{91{,}1}{540{,}6}\times100\ \%\approx16{,}9\ \%.
$$

En comptant comme renouvelables la totalité des « autres sources d’énergie » (6,6 TWh), on obtient la borne haute suivante.

$$
\frac{91{,}1+6{,}6}{540{,}6}\times100\ \%\approx18{,}1\ \%.
$$

**La transition énergétique n’est donc pas respectée : la part renouvelable reste inférieure à la cible de 23 % dans les deux cas.**

### Q1.3

#### Solution

Le croisement des cartes du DT2 fait ressortir **la Bretagne et la Provence-Alpes-Côte d’Azur**. Ces régions comportent des bassins de population importants et peu de sites de production de plus de 500 MW. Elles dépendent donc des apports extérieurs. Lors d’une pointe de consommation, par exemple pendant une vague de froid, la puissance locale et la capacité d’acheminement peuvent être insuffisantes, avec **un risque de coupure d’électricité**.

### Q1.4

#### Solution

La formule de puissance active triphasée donne, avec $\cos\varphi=1$,

$$
I=\frac{P}{U\sqrt{3}\cos\varphi}.
$$

$$
I=\frac{2{,}60\times10^9}{400\,000\sqrt{3}}\ \mathrm{A}.
$$

$$
\boxed{I\approx3\,753\ \mathrm{A}}
$$

### Q1.5

#### Solution

La longueur d’un conducteur vaut $300\,000\ \mathrm{m}$ et sa section $1{,}30\times10^{-3}\ \mathrm{m^2}$. Sa résistance vaut

$$
R=\rho\frac{L}{S}.
$$

$$
R=\frac{28\times10^{-9}\times300\,000}{1{,}30\times10^{-3}}\ \Omega.
$$

$$
R\approx6{,}46\ \Omega.
$$

Les trois phases dissipent ensemble la puissance suivante.

$$
P_{\mathrm{pertes}}=3RI^2.
$$

$$
\boxed{P_{\mathrm{pertes}}\approx273\ \mathrm{MW}}
$$

Rapportées à la puissance délivrée par la centrale, les pertes valent

$$
\boxed{\frac{273}{2\,600}\times100\ \%=10{,}5\ \%}
$$

### Q1.6

#### Solution

**Environ un dixième de la puissance de départ est dissipé en ligne** dans le scénario étudié. Développer des sites renouvelables à proximité des bassins de consommation réduit les distances de transport et les pertes associées. Cela augmente aussi la part des renouvelables et réduit la dépendance locale aux apports des régions voisines.

## Partie 2 — Étude du projet hydrolien « Eussabella »

**Partie 2.1 — Implantation de l’hydrolienne**

### Q2.1.1

#### Solution

L’hydrolienne reçoit **l’énergie cinétique du courant marin**, de nature hydraulique, et fournit **de l’énergie électrique**. Le facteur extérieur déterminant est **la vitesse du courant**. À masse volumique et section fixées, la puissance cinétique disponible varie comme le cube de la valeur absolue de cette vitesse.

### Q2.1.2

#### Solution

Le signe repère le sens du courant par rapport à une orientation choisie. **Le courant de marée s’inverse** entre le flot et le jusant, d’où des vitesses positives dans un sens et négatives dans l’autre.

### Q2.1.3

#### Solution

Un nœud correspond à $1\,852\ \mathrm{m}$ parcourus en $3\,600\ \mathrm{s}$. On multiplie donc les valeurs en nœuds par $1\,852/3\,600$.

| Coefficient de marée | Vitesse moyenne (nœuds) | Vitesse moyenne (m/s) |
| --- | ---: | ---: |
| De 0 à 40 | 0,48 | **0,25** |
| De 40 à 70 | 2,48 | **1,28** |
| De 70 à 100 | 3,5 | **1,80** |
| Supérieur à 100 | 4 | **2,06** |

### Q2.1.4

#### Solution

D’après le DT4, $0{,}25\ \mathrm{m/s}$ est en zone défavorable, $1{,}28\ \mathrm{m/s}$ et $1{,}80\ \mathrm{m/s}$ en zone favorable. La dernière vitesse, $2{,}06\ \mathrm{m/s}$, est en zone optimale. Les conditions sont favorables pour $40+43$, soit 83 % des marées, et optimales pour 14 %. **Le Fromveur est exploitable selon ces seuils, satisfaits pour 97 % des marées.**

### Q2.1.5

#### Solution

- **Environnement.** L’énergie des marées est renouvelable. Son exploitation réduit le recours aux groupes fonctionnant au fioul.
- **Économie.** La proximité de l’île réduit les pertes d’acheminement. L’économie de fioul importé peut réduire le coût de production électrique.
- **Social.** À 65 m, l’installation respecte la profondeur minimale de 40 m qui permet de préserver le chalutage. Elle reste dans la limite de 70 m imposée par le treuil de pose.

**Partie 2.2 — Quelle gestion énergétique pour l’île ?**

### Q2.2.1

#### Solution

Le disque de captage a pour aire

$$
A=\pi\left(\frac{D}{2}\right)^2.
$$

$$
A=25\pi\ \mathrm{m^2}.
$$

Avec l’eau de mer à $1\,025\ \mathrm{kg/m^3}$ et un courant de $2\ \mathrm{m/s}$, la puissance cinétique traversant le disque vaut

$$
P_{\mathrm{cin}}=\frac12\rho v^3 A.
$$

$$
P_{\mathrm{cin}}=\frac12\times1\,025\times2^3\times25\pi\ \mathrm{W}.
$$

$$
\boxed{P_{\mathrm{cin}}\approx322\ \mathrm{kW}}
$$

### Q2.2.2

#### Solution

Le DR1 se complète dans l’ordre des transferts.

| Liaison | Nature de l’énergie |
| --- | --- |
| Courant marin → hélice | Hydraulique, cinétique |
| Hélice → génératrice | Mécanique, rotation |
| Génératrice → modulateur | Électrique |
| Modulateur → câbles | Électrique adaptée |
| Câbles → arrivée à terre | Électrique |

Les rendements des étages en série se multiplient.

$$
\eta_{\mathrm{glob}}=0{,}56\times0{,}90\times0{,}90\times0{,}985.
$$

$$
\boxed{\eta_{\mathrm{glob}}\approx44{,}68\ \%}
$$

### Q2.2.3

#### Solution

La puissance récupérable à terre est la puissance cinétique disponible multipliée par le rendement global.

$$
P_{\mathrm{terre}}=\eta_{\mathrm{glob}}P_{\mathrm{cin}}.
$$

$$
P_{\mathrm{terre}}\approx0{,}446796\times322\,013\ \mathrm{W}.
$$

$$
\boxed{P_{\mathrm{terre}}\approx144\ \mathrm{kW}}
$$

### Q2.2.4

#### Solution

Pour une consommation quotidienne moyenne de $84\,471\ \mathrm{kWh}$, la part couverte se calcule par

$$
t=100\ \%\times\frac{E_{\mathrm{produite}}}{E_{\text{consommée}}}.
$$

| Nombre d’hydroliennes | Énergie (kWh) | Part calculée |
| --- | ---: | ---: |
| 1 | 16 995 | **20,12 %** |
| 2 | 33 990 | **40,24 %** |
| 4 | 67 980 | **80,48 %** |
| 6, valeur imprimée au DR2 | 135 960 | 160,95 % |
| 6, six productions unitaires (retenu) | 101 970 | **120,72 %** |

La dernière énergie imprimée vaut huit fois la production unitaire, ce qui semble être une erreur de l’énoncé. En conservant l’hypothèse de productions unitaires identiques, six machines produiraient **101 970 kWh**, soit **120,72 %** de la consommation moyenne : c’est ce pourcentage qu’il faut reporter sur le DR2.

### Q2.2.5

#### Solution

Le seuil de 70 % correspond à une production de

$$
E_{\mathrm{seuil}}=0{,}70\times84\,471\ \mathrm{kWh}.
$$

$$
E_{\mathrm{seuil}}=59\,129{,}7\ \mathrm{kWh}.
$$

Deux machines produisent $33\,990\ \mathrm{kWh}$. Même trois machines, avec $50\,985\ \mathrm{kWh}$, resteraient sous le seuil. Les quatre machines fournissent $67\,980\ \mathrm{kWh}$, soit $80{,}48\ \%$ du besoin moyen. **Entourer 4 sur le DR2.**

### Q2.2.6

#### Solution

Surligner sur le DR2 **la courbe orange en tirets et points des quatre hydroliennes**, dont les plateaux atteignent $4\,000\ \mathrm{kW}$. La courbe de production passe alternativement au-dessus et au-dessous de la courbe rouge de consommation. À chaque heure, on soustrait la consommation à la production, puis on retient la puissance manquante si cet écart est négatif.

| Heure | Production (kW) | Consommation (kW) | Écart (kW) | Appoint des groupes (kW) |
| --- | ---: | ---: | ---: | ---: |
| 16 h | 4 000 | 3 000 | +1 000 | **0** |
| 6 h | ≈ 1 300 | ≈ 3 300 | ≈ −2 000 | **≈ 2 000** |
| 9 h | ≈ 4 000 | ≈ 3 100 | ≈ +900 | **0** |
| 11 h | ≈ 3 400 | ≈ 4 000 | ≈ −600 | **≈ 600** |

**Les groupes couvrent le déficit instantané : l’hydrolienne et les groupes sont complémentaires, leur somme devant couvrir la consommation à chaque instant.** Sans stockage électrique, un excédent ne peut couvrir un déficit ultérieur. Il peut être valorisé sur place, par exemple pour chauffer de l’eau, ou la production peut être limitée.

**Partie 2.3 — Assurer l’ancrage de l’hydrolienne**

### Q2.3.1

#### Solution

| Pied | Composante verticale de la force exercée sur le sol |
| --- | ---: |
| Arrière | **−1 500 kN** |
| Avant droit | **−750 kN** |
| Avant gauche | **−750 kN** |

Les signes lus dans le DT5 correspondent à des forces dirigées vers le bas.

### Q2.3.2

#### Solution

L’effort d’appui est minimal pour chacun des deux pieds avant. Cela donne la plus petite empreinte et, puisque la courbe du DR3 est croissante, le plus faible enfoncement, ce qui en fait le cas le plus défavorable pour l’accroche. Avec une résistance du sol de $25\ \mathrm{MPa}$,

$$
S=\frac{|F_z|}{R_{\mathrm{sol}}}.
$$

$$
S=\frac{750\times10^3}{25\times10^6}\ \mathrm{m^2}.
$$

$$
S=0{,}030\ \mathrm{m^2}.
$$

Cette empreinte vaut $30\,000\ \mathrm{mm^2}$. Sur le DR3, on rejoint la courbe à cette ordonnée, puis on projette le point sur l’axe des profondeurs. On lit **environ 17 à 18 cm**, au-delà des 15 cm requis. **L’accroche lors de la pose est validée.**

**Partie 2.4 — Surveillance du bon positionnement de l’hydrolienne**

### Q2.4.1

#### Solution

On choisit **une sortie analogique en courant de 4 à 20 mA**. Selon le DT6, elle est peu sensible aux parasites de la génératrice et convient aux liaisons longues. Le minimum normal de mesure correspond à 4 mA. Un courant nul peut donc signaler une rupture de liaison, même quand la grandeur mesurée est à son minimum.

### Q2.4.2

#### Solution

**La référence IS1AxxP18 convient.** Le capteur mesure l’inclinaison selon un axe, ce qui suffit pour surveiller l’angle d’assiette. Il offre la sortie en courant de 4 à 20 mA retenue en Q2.4.1.

**Partie 2.5 — Organisation matérielle du dispositif de communication**

### Q2.5.1

#### Solution

La distance à couvrir est de 2 km. Le tableau 2 donne 100 m pour les liaisons en cuivre et 550 m pour la fibre multimode. **La fibre optique monomode** permet une communication bidirectionnelle simultanée sur une distance allant jusqu’à 5 km. Elle couvre donc les 2 km demandés.

### Q2.5.2

#### Solution

Le DT7 indique un préfixe $/29$. Le masque comporte trois octets à $255$ et un dernier octet binaire $11111000$, de valeur $128+64+32+16+8$, soit $248$. Le masque décimal est **255.255.255.248**.

### Q2.5.3

#### Solution

On applique un **ET logique bit à bit** entre l’adresse IP de l’hydrolienne 1, $192.168.1.2$, et le masque trouvé.

| Octet | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Adresse IP | 11000000 | 10101000 | 00000001 | 00000010 |
| Masque | 11111111 | 11111111 | 11111111 | 11111000 |
| Résultat du ET | 11000000 | 10101000 | 00000001 | 00000000 |

L’adresse du réseau est **192.168.1.0/29**.

### Q2.5.4

#### Solution

Le préfixe $/29$ laisse trois bits d’hôte, donc huit adresses. On réserve $192.168.1.0$ pour le réseau et $192.168.1.7$ pour la diffusion. Il reste six adresses d’hôte, de $192.168.1.1$ à $192.168.1.6$. Le routeur et le serveur occupent deux de ces places. **Ce sous-réseau peut donc accueillir au plus quatre hydroliennes.**

Le DT7 attribue au serveur l’adresse de diffusion $192.168.1.7$. Pour rétablir l’adressage local des quatre machines et du serveur, celui-ci doit employer **192.168.1.1/29**, seule adresse d’hôte libre.

**Partie 2.6 — Montage de la nacelle sur l’embase en toute sécurité**

### Q2.6.1

#### Solution

La masse de la nacelle vaut $90\,000\ \mathrm{kg}$. L’intensité de son poids vaut

$$
P=mg.
$$

$$
P=90\,000\times9{,}81\ \mathrm{N}.
$$

$$
\boxed{P=882\,900\ \mathrm{N}}
$$

### Q2.6.2

#### Solution

Sur le DR4, tracer les supports $(AC)$ et $(BC)$ en reliant les points d’ancrage $A$ et $B$ au point $C$. Les élingues tirent la nacelle vers $C$. La troisième action est le poids, vertical et dirigé vers le bas.

| Action sur la nacelle | Point d’application | Support | Sens | Intensité |
| --- | --- | --- | --- | ---: |
| Poids | $G$ | Verticale passant par $G$ | Vers le bas | 882 900 N |
| Traction gauche | $A$ | $(AC)$ | De $A$ vers $C$ | ≈ 460 000 N |
| Traction droite | $B$ | $(BC)$ | De $B$ vers $C$ | ≈ 460 000 N |

Les intensités des tractions se lisent par la construction de Q2.6.3.

### Q2.6.3

#### Solution

L’équilibre de la nacelle impose

$$
\vec P+\vec F_A+\vec F_B=\vec 0.
$$

À l’échelle de $150\ \mathrm{kN}$ par centimètre, tracer le poids verticalement vers le bas sur $5{,}89\ \mathrm{cm}$. Par sa pointe, tracer une parallèle à $(AC)$. Par son origine, tracer une parallèle à $(BC)$. Leur intersection ferme le triangle des forces. Les sens sont donnés par le parcours du triangle. Les supports sont symétriques par rapport à la verticale, d’où deux tractions de longueurs voisines de 3 cm. La lecture retenue donne **environ 460 kN de chaque côté**.

### Q2.6.4

#### Solution

Pour les quatre élingues réelles, la relation donnée par l’énoncé conduit à

$$
F_{\text{élingue}}=\frac{F_A}{2\cos 15^\circ}.
$$

$$
F_{\text{élingue}}\approx\frac{460}{2\cos 15^\circ}\ \mathrm{kN}.
$$

$$
\boxed{F_{\text{élingue}}\approx238\ \mathrm{kN}}
$$

### Q2.6.5

#### Solution

Le levage se fait à terre, donc en extérieur. La charge limite de travail à exiger par élingue se calcule avec le coefficient 3.

$$
F_{\text{exigée}}=3F_{\text{élingue}}.
$$

$$
F_{\text{exigée}}\approx714\ \mathrm{kN}.
$$

D’après le DT8, la GPL 50 est limitée à $500\ \mathrm{kN}$. **La GPL 80, de charge limite de travail égale à 800 kN, est la première référence admissible.**

## Bilan

Le transport de Cordemais à Brest dissipe environ 10,5 % de la puissance de départ dans le scénario étudié. Quatre hydroliennes franchissent le seuil journalier théorique de 70 % à Ouessant, avec un appoint des groupes aux heures de déficit. L’enfoncement des dents respecte le seuil de pose, la mesure d’assiette est assurée par un inclinomètre à sortie en courant et le sous-réseau peut accueillir quatre machines après correction de l’adresse du serveur. Le levage étudié conduit au choix de la GPL 80.
