# Bac technologique STI2D — Corrigé — Bac STI2D 2023 AC - Réunion - Trambus 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1e42a269818e6fd6520641e7d6ac65103454a196#diff-620266a76b954035bf054df5cc7f7cb98511d4bf0f3627c5cbbbd29d6d7b63e7) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure 4 h. La partie commune (2 h 30, 12 points) étudie la mobilité entre Bayonne, Anglet et Biarritz, l’empreinte carbone, le coût du service, les recharges et les équipements du Trambus. La partie architecture et construction (1 h 30, 8 points) porte sur le mur de soutènement et l’éclairage du parc relais de Garròs.

**Repères de lecture.** Le PDF fourni est la correction de la session 2022 (22-2D2IDACME2C). Ce corrigé en conserve les 43 repères et indique les écarts avec l’énoncé Réunion 2023 (23-2D2IDACLR1, 39 questions). Pour cet énoncé, lire les 5.2, 5.3 et 5.4 aux repères Q5.3, Q5.4 et Q5.5 ci-dessous. La synthèse 6.1 se trouve en Q7.1. Les quatre questions sur le réseau portent sur la correction de 2022.

## Partie commune — Le Trambus du Pays Basque

Les deux lignes du réseau totalisent 25,2 km. L’étude de l’autonomie porte sur la ligne T2, entre Bayonne Marrac et Tarnos Garròs.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

### Q1.1

#### Solution

Sans changement, l’agglomération prévoit **30 % de voitures supplémentaires en dix ans**. La forte fréquentation touristique en été aggrave le risque de saturation des voies.

Le programme vise à réduire les embouteillages, le bruit et la pollution. Il doit offrir **une alternative fiable à la voiture**, y compris aux heures de pointe et en été, à un coût maîtrisé pour les usagers. Les correspondances entre voiture, bus, vélo et marche doivent faciliter le changement de mode de déplacement.

### Q1.2

#### Solution

La population passe de 160 000 personnes hors saison à 365 274 pendant la première quinzaine d’août.

$$
\begin{aligned}
\Delta N &= N_{\text{août}}-N_{\text{hors saison}} \\
&= 365\,274-160\,000 \\
&= 205\,274
\end{aligned}
$$

$$
\begin{aligned}
t &= \frac{\Delta N}{N_{\text{hors saison}}} \\
&= \frac{205\,274}{160\,000} \\
&\approx 128{,}3\,\%
\end{aligned}
$$

Il y a **205 274 personnes supplémentaires**, soit une augmentation d’environ **128 %**. La **voiture** arrive en tête avec **81 %** des arrivées de touristes.

### Q1.3

#### Solution

Sur le DR1, je place un quatrième symbole **P+R au sud-ouest de l’agglomération, vers la gare de Biarritz**, sur l’axe venant de Saint-Jean-de-Luz par Bidart, au contact du tracé de transport collectif.

Le DT1 indique environ **30 000 véhicules par jour** sur cet axe. Les trois autres parcs desservent déjà les grands flux du nord vers Tarnos, de l’est vers Navarre et du sud vers Bassussarry. Ces implantations périphériques permettent de laisser la voiture avant de gagner le centre.

### Q1.4

#### Solution

**Le projet est pertinent sur le plan sociétal.** Habitants et visiteurs peuvent rejoindre les centres sans y conduire ni y chercher une place. En interceptant les principaux flux aux entrées de l’agglomération, le Trambus peut réduire la congestion et les nuisances, sous réserve d’une desserte suffisamment fréquente et fiable.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

### Q2.1

#### Solution

Pour une distance journalière $d$, sur $n$ années de $j$ jours, la distance parcourue par un bus vaut

$$
\begin{aligned}
D &= d\,j\,n \\
&= 200\times365\times12 \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

### Q2.2

#### Solution

Le DT2 donne **1 544 g CO₂e/km** pour le diesel. Pour un facteur $f$ exprimé en g CO₂e/km et une distance $D$ en km, la masse en tonnes est

$$
\begin{aligned}
M_{\mathrm{diesel}} &= \frac{f_{\mathrm{diesel}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6} \\
&= \boxed{1\,352{,}544\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.3

#### Solution

Le véhicule électrique à batteries (VEB) a une empreinte de **244 g CO₂e/km**.

$$
\begin{aligned}
M_{\mathrm{VEB}} &= \frac{f_{\mathrm{VEB}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6} \\
&= \boxed{213{,}744\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.4

#### Solution

Le gain par autobus sur douze ans est

$$
\begin{aligned}
\Delta M &= M_{\mathrm{diesel}}-M_{\mathrm{VEB}} \\
&= 1\,352{,}544-213{,}744 \\
&= 1\,138{,}8\ \mathrm{t\ CO_2e}
\end{aligned}
$$

Le VEB évite donc **environ 1 139 tonnes de CO₂e** par rapport au diesel.

### Q2.5

#### Solution

En circulation, le moteur électrique ne rejette **aucun CO₂ à l’échappement** et réduit le bruit de motorisation. Les voyageurs gagnent en confort. Le DT2 relève aussi un avantage économique pour la collectivité quand on tient compte des coûts sanitaires du bruit et de la pollution ainsi que de l’impact climatique de l’exploitation.

La fabrication des batteries et la production d’électricité contribuent au bilan. Sur les 876 000 km étudiés, le VEB réduit néanmoins l’empreinte d’environ **84 %** par rapport au diesel. **Le choix est donc écologiquement pertinent** dans les conditions du DT2.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

### Q3.1

#### Solution

Pour huit millions de voyageurs par an, la fréquentation quotidienne moyenne vaut

$$
\begin{aligned}
N_{\mathrm{jour}} &= \frac{N_{\mathrm{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, on place cette valeur en abscisse entre 18 000 et 36 000, près de 22 000, puis on trace la verticale correspondante.

### Q3.2

#### Solution

La lecture graphique du DR2 à 21 918 voyageurs par jour donne les coûts moyens suivants.

| Mode de transport | Coût pour l’agglomération par voyage |
|---|---:|
| Tramway, courbe orange | **environ 3,40 €** |
| Trambus, courbe bleue | **environ 2,90 €** |

### Q3.3

#### Solution

À la fréquentation prévue, l’écart par voyage vaut

$$
\begin{aligned}
\Delta c &= c_{\text{tramway}}-c_{\text{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx 0{,}50\ \text{euro}
\end{aligned}
$$

**Le Trambus est le plus économique des deux modes étudiés** pour l’agglomération à ce niveau de fréquentation.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

### Q4.1

#### Solution

Sur chaque plage horaire du vendredi, on divise la durée de la plage par l’intervalle entre deux passages. Les plages incluent leur début et excluent leur fin.

| Plage horaire | Durée en minutes | Intervalle en minutes | Départs |
|---|---:|---:|---:|
| 6 h à 7 h | 60 | 20 | 3 |
| 7 h à 19 h | 720 | 15 | 48 |
| 19 h à minuit | 300 | 30 | 10 |

$$
\begin{aligned}
N_{\mathrm{AR}} &= 3+48+10 \\
&= \boxed{61\ \text{allers-retours}}
\end{aligned}
$$

Les huit véhicules assurent donc ensemble une soixantaine d’allers-retours.

### Q4.2

#### Solution

La moyenne par véhicule est

$$
\begin{aligned}
\overline n &= \frac{N_{\mathrm{AR}}}{N_{\mathrm{bus}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

Le dimensionnement retient **8 allers-retours par bus**. Pour une distance $\ell$ entre terminus, on obtient

$$
\begin{aligned}
d &= 2n\ell \\
&= 2\times8\times13{,}3 \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

Cela représente environ **213 km par jour** pour le véhicule le plus sollicité.

### Q4.3

#### Solution

À pleine charge et par plus de 35 °C, le DT5 indique une consommation de 3,7 kWh/km. Avec la distance conventionnelle de 200 km, le besoin journalier sans recharge intermédiaire vaut

$$
\begin{aligned}
E_{\text{jour}} &= c\,d_{\text{retenue}} \\
&= 3{,}7\times200 \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

### Q4.4

#### Solution

Chaque batterie stocke 50 kWh. Le nombre théorique de batteries est

$$
\begin{aligned}
n_{\text{th}} &= \frac{E_{\text{jour}}}{E_{\text{batterie}}} \\
&= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut **15 batteries** pour disposer d’au moins 740 kWh.

### Q4.5

#### Solution

La grande dimension d’une batterie occupe la largeur de la zone 5. Dans le sens de la longueur du bus, on peut juxtaposer trois gabarits. Une mesure sur le DT6, à taille d’origine, donne environ 29 mm sur 19 mm pour la zone et 9 mm sur 19 mm pour un gabarit. Quatre gabarits occuperaient donc une aire supérieure à celle de la zone, même en les faisant pivoter. Le toit reçoit donc **au maximum trois batteries**.

$$
\begin{aligned}
E_{\max} &= n_{\max}E_{\text{batterie}} \\
&= 3\times50 \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Les 15 batteries nécessaires pour la journée ne tiennent pas sur le toit. **Les recharges partielles aux terminus, ou biberonnages, sont indispensables.**

### Q4.6

#### Solution

À puissance constante et en négligeant les pertes de charge, la borne apporte à l’ensemble des batteries

$$
\begin{aligned}
E_{\mathrm{r}} &= P\,\Delta t \\
&= 500\times\frac{5}{60}\ \mathrm{kWh} \\
&= \frac{125}{3}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Un trajet consomme 47 kWh. Chaque arrêt compense presque toute cette dépense, avec un **déficit d’environ 5,3 kWh par trajet**.

### Q4.7

#### Solution

Huit allers-retours représentent 16 trajets simples. À l’arrivée au dernier terminus, il y a eu 16 consommations et seulement 15 recharges intermédiaires. En partant du stock plein $E_0$, il reste donc

$$
\begin{aligned}
E_{\text{avant}} &= E_0-16E_{\text{trajet}}+15E_{\mathrm r} \\
&= 150-16\times47+15\times\frac{125}{3} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après le dernier biberonnage, la charge est

$$
\begin{aligned}
E_{\text{après}} &= E_{\text{avant}}+E_{\mathrm r} \\
&= 23+\frac{125}{3} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Avec l’arrondi intermédiaire de 41,7 kWh par arrêt, les deux valeurs deviennent respectivement **23,5 kWh et 65,2 kWh**.

### Q4.8

#### Solution

Les stocks successifs à l’arrivée diminuent puisque la recharge compense moins de 47 kWh. Le minimum est atteint **avant la dernière recharge**. Il reste alors 23 kWh, donc le stock est resté positif toute la journée. **Les huit allers-retours sont réalisables** dans les conditions de l’étude.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

### Q5.1

#### Solution

**Le centre de gravité est le point $G_1$.** Son abscisse est de 1 830 mm. Son ordonnée est indiquée à 2 050 mm sur le DR3 annoté et à 2 090 mm dans l’énoncé de 2023. Les deux lectures désignent le même point. Il se situe à gauche de la verticale passant par le pied $A$.

### Q5.3

#### Solution

L’enveloppe de 144 kg et les éléments internes de 120 kg forment une masse totale de 264 kg. Le poids vaut

$$
\begin{aligned}
P &= (m_{\text{enveloppe}}+m_{\text{interne}})g \\
&= (144+120)\times9{,}81 \\
&= 2\,589{,}84\ \mathrm{N} \\
&\approx \boxed{2\,590\ \mathrm{N}}
\end{aligned}
$$

À l’échelle $s$ de 500 N par centimètre, la longueur de la flèche vaut

$$
\begin{aligned}
L_P &= \frac{P}{s} \\
&= \frac{2\,589{,}84}{500}\ \mathrm{cm} \\
&\approx 5{,}18\ \mathrm{cm}
\end{aligned}
$$

Sur le DR3, tracer **depuis $G_1$ une flèche verticale vers le bas de 5,2 cm**, notée $\vec P$.

### Q5.4

#### Solution

Le poids est vertical. Son bras de levier par rapport à $A$ est la distance horizontale entre la verticale de $G_1$ et celle de $A$.

$$
\begin{aligned}
d &= x_A-x_G \\
&= 2\,500-1\,830 \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Sur le DR3, tracer une **cote horizontale de 670 mm** entre ces deux verticales, à la hauteur de $G_1$. Elle mesure 33,5 mm sur un dessin au 1/20.

### Q5.5

#### Solution

Le poids décalé par rapport à $A$ produit un moment d’intensité

$$
\begin{aligned}
|\mathcal M_A(\vec P)| &= P\,d \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx 1{,}74\ \mathrm{kN\,m}
\end{aligned}
$$

Le sol doit exercer une réaction verticale ascendante et un couple de sens opposé à ce moment. **Un encastrement du pied dans une fondation** peut transmettre ces deux actions. La forme de la borne seule ne garantit donc pas son équilibre.

## Partie 6 de la correction 2022 — Réseau informatique du Trambus

### Q6.1

#### Solution

Le DT7 identifie **quatre équipements embarqués**.

| Équipement | Adresse IPv4 |
|---|---|
| Modem Wi-Fi | `192.168.16.1` |
| Ordinateur de bord | `192.168.16.2` |
| Badgeuse | `192.168.16.9` |
| Afficheur | `192.168.16.10` |

Les antennes relais et le poste de supervision sont extérieurs au bus.

### Q6.2

#### Solution

Le préfixe `/24` réserve les trois premiers octets au réseau. Le masque vaut **`255.255.255.0`**. En mettant à zéro le dernier octet d’une des adresses, on obtient l’adresse de réseau **`192.168.16.0`**.

### Q6.3

#### Solution

Les huit bits du dernier octet offrent 256 combinaisons. L’adresse du réseau `192.168.16.0` et celle de diffusion `192.168.16.255` sont réservées. Il reste 254 adresses attribuables, dont quatre sont occupées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-N_{\text{occupées}} \\
&= 256-2-4 \\
&= \boxed{250\ \text{adresses}}
\end{aligned}
$$

### Q6.4

#### Solution

Les 155 utilisateurs ont besoin de 155 adresses s’ils connectent chacun un appareil. Le réseau en offre 250.

$$
\begin{aligned}
N_{\text{restantes}} &= N_{\text{libres}}-N_{\text{utilisateurs}} \\
&= 250-155 \\
&= 95
\end{aligned}
$$

**Tous les utilisateurs peuvent recevoir une adresse IP** et 95 adresses restent disponibles.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

### Q7.1

#### Solution

**Le Trambus répond aux trois dimensions du développement durable.** Les parcs relais et les deux lignes offrent une alternative à la voiture dans les zones encombrées. La motorisation électrique réduit le bruit et supprime les émissions de CO₂ à l’échappement. Sur douze ans, chaque véhicule évite environ 1 139 t de CO₂e par rapport au diesel. À la fréquentation prévue, le coût pour la collectivité est inférieur d’environ 0,50 € par voyage à celui du tramway.

**Le biberonnage permet d’assurer huit allers-retours avec trois batteries embarquées** au lieu des quinze qu’exigerait une journée sans recharge. Il limite le nombre de batteries à fabriquer et la masse à déplacer, ce qui réduit les besoins de traction. Le service suppose que les bornes soient disponibles aux deux terminus.

## Enseignement spécifique — Architecture et construction

Au terminus de Garròs, le mur de soutènement retient les terres entre le parking et la route en contrebas. La solution 1 utilise des panneaux préfabriqués en L et la solution 2 des blocs autoportants.

## Partie A — La solution constructive du mur de soutènement impacte-t-elle la durée de réalisation ?

### QA.1

#### Solution

À l’échelle $1/k$, la longueur réelle $L$ en mètres se déduit de la longueur $\ell$ en centimètres. Sur le plan de 2023, on obtient

$$
\begin{aligned}
L &= \frac{k\ell}{100} \\
&= \frac{1\,200\times2{,}5}{100} \\
&= \boxed{30\ \mathrm{m}}
\end{aligned}
$$

Sur le DRS1 de 2023, on inscrit **2,5 cm au 1/1 200, soit 30 m**. Le plan du DRS1 corrigé donne **3 cm au 1/1 000**, soit la même longueur réelle. La hauteur est de 4 m.

**Solution 1.** Un élément de 2,48 m de long couvre toute la hauteur.

$$
\begin{aligned}
n_1 &= \frac{L}{L_1} \\
&= \frac{30}{2{,}48} \\
&\approx 12{,}1
\end{aligned}
$$

Douze éléments couvrent 29,76 m. Pour atteindre 30 m sans compter de joints, prévoir **13 éléments**, avec une adaptation en extrémité. Le DRS1 corrigé admet aussi 12 éléments pour la longueur approchée.

**Solution 2.** Le DTS3 donne des blocs de 1,20 m de long et 0,80 m de haut. La valeur de 80 mm imprimée dans le DRS1 de 2023 doit donc se lire 800 mm. Il faut 25 blocs par rang et 5 rangs.

$$
\begin{aligned}
n_2 &= \frac{L}{L_2}\times\frac{H}{h_2} \\
&= \frac{30}{1{,}20}\times\frac{4}{0{,}80} \\
&= \boxed{125\ \text{blocs}}
\end{aligned}
$$

### QA.2

#### Solution

Le bloc est assimilé à un pavé de dimensions 1,20 m, 0,80 m et 0,80 m. Son volume et sa masse valent

$$
\begin{aligned}
V_b &= L_b\,l_b\,h_b \\
&= 1{,}20\times0{,}80\times0{,}80 \\
&= 0{,}768\ \mathrm{m^3}
\end{aligned}
$$

$$
\begin{aligned}
m_b &= \rho_{\text{béton}} V_b \\
&= 2\,700\times0{,}768 \\
&= \boxed{2\,073{,}6\ \mathrm{kg}}
\end{aligned}
$$

Pour 25 t de charge utile, le quotient de la charge par la masse d’un bloc vaut

$$
\begin{aligned}
q &= \frac{M_{\text{utile}}}{m_b} \\
&= \frac{25\,000}{2\,073{,}6} \\
&\approx 12{,}06
\end{aligned}
$$

On peut transporter **12 blocs par camion**.

### QA.3

#### Solution

À raison de 12 blocs par chargement, le nombre minimal de rotations est

$$
\begin{aligned}
N_{\text{rotations}} &= \left\lceil\frac{n_2}{n_{\text{par camion}}}\right\rceil \\
&= \left\lceil\frac{125}{12}\right\rceil \\
&= \boxed{11}
\end{aligned}
$$

Dix chargements livrent 120 blocs et le onzième apporte les cinq derniers. Il faut **11 rotations**, ou 11 camions si chacun ne fait qu’un voyage.

### QA.4

#### Solution

Pour la solution 2, la durée est le quotient de la quantité à réaliser par la production journalière. Le fond de forme avance à 15 m par jour et la pose à 21 blocs par jour.

$$
\begin{aligned}
t_{\text{fond}} &= \frac{L}{r_{\text{fond}}} \\
&= \frac{30}{15}\ \text{jours} \\
&= \boxed{2\ \text{jours}}
\end{aligned}
$$

$$
\begin{aligned}
t_{\text{pose}} &= \frac{n_2}{r_{\text{pose}}} \\
&= \frac{125}{21}\ \text{jours} \\
&\approx \boxed{6\ \text{jours}}
\end{aligned}
$$

Le fond de forme commence à J11 et la pose à J12. Le DTS4 prévoit ensuite six jours pour le drain, les remblais et le compactage, puis deux jours pour le repliement. Après les deux tâches communes déjà placées, les cases du DRS2 à remplir sont les suivantes.

| Tâche de la solution 2 | Jours travaillés | Durée |
|---|---|---:|
| Fond de forme en sable | J11 et J12 | 2 jours |
| Pose des blocs | J12 puis J15 à J19 | 6 jours |
| Drain, remblais et compactage | J22 à J26 puis J29 | 6 jours |
| Repliement du chantier | J30 et J31 | 2 jours |

Le repliement de la solution 1 s’achève à J30. **Le mur en panneaux préfabriqués est plus rapide d’un jour** sur le planning fourni. Ce planning prévoit quatre jours de pose à trois panneaux par jour, soit douze panneaux.

## Partie B — La solution par blocs est-elle plus compétitive économiquement ?

### QB.1

#### Solution

**Les coûts directs varient avec la technique** retenue. Le déboursé sec comprend les fournitures, les matériaux, la location des engins de levage et la main-d’œuvre de pose ou de préparation du béton.

Le DTS6 applique à chaque déboursé les **mêmes taux** de 10 % pour les frais de chantier, 15 % pour les frais généraux et 2 % pour les bénéfices et aléas. Les montants en euros dépendent du déboursé de chaque solution.

### QB.2

#### Solution

La longrine a une hauteur de 0,132 m, une largeur de 0,60 m et une longueur de 30 m. Son volume géométrique vaut

$$
\begin{aligned}
V &= h\,l\,L \\
&= 0{,}132\times0{,}60\times30 \\
&= \boxed{2{,}376\ \mathrm{m^3}}
\end{aligned}
$$

Pour les granulats, la masse par mètre cube de béton est le produit du volume dosé en litres par la masse volumique en kg/L. La masse d’eau vaut la moitié de celle du ciment, avec environ 1 kg par litre d’eau.

| Constituant du DRS3 | Calcul pour 1 m³ | Quantité pour 1 m³ | Quantité pour la longrine |
|---|---|---:|---:|
| Ciment CEM I 42,5 | Dosage donné | 350 kg | **832 kg** |
| Sable 0/5 | $460\times1{,}65$ | 759 kg | **1 803 kg** |
| Gravillons 5/25 | $680\times1{,}6$ | 1 088 kg | **2 585 kg** |
| Eau | $350\times0{,}5$ | 175 L | **416 L** |

Les valeurs de la dernière colonne sont les quantités unitaires multipliées par 2,376 et arrondies à l’unité.

### QB.3

#### Solution

La surface des panneaux et le volume de béton à préparer, pertes comprises, sont

$$
\begin{aligned}
S &= L H \\
&= 30\times4 \\
&= 120\ \mathrm{m^2}
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{réel}} &= V(1+p) \\
&= 2{,}376\times1{,}03 \\
&= 2{,}44728\ \mathrm{m^3}
\end{aligned}
$$

À raison de 1,3 h par mètre cube, le temps de préparation vaut

$$
\begin{aligned}
t_{\text{préparation}} &= r\,V_{\text{réel}} \\
&= 1{,}3\times2{,}44728 \\
&= 3{,}181464\ \mathrm{h}
\end{aligned}
$$

Chaque coût est le produit de la quantité facturée par le prix unitaire. Le tableau reprend les heures de levage et de manœuvres déjà chiffrées sur le DRS4.

| Poste de la solution 1 | Quantité du DRS4 | Calcul du coût en euros | Coût à l’euro près |
|---|---:|---:|---:|
| Panneaux préfabriqués | 120 m² | $120\times400$ | 48 000 € |
| Béton de longrine | 2,44728 m³ | $2{,}44728\times90$ | 220 € |
| Location du matériel de levage | 32 h | $32\times300$ | 9 600 € |
| Manœuvres | 32 h | $32\times22$ | 704 € |
| Préparateur béton | 2,44728 m³ | $2{,}44728\times1{,}3\times25$ | 80 € |
| **Déboursé sec** | | **Somme des cinq postes** | **58 604 €** |

### QB.4

#### Solution

On compare le déboursé calculé en QB.3 pour les panneaux au déboursé donné par le DTS5 pour les blocs.

| Poste | Solution 1, panneaux | Solution 2, blocs |
|---|---:|---:|
| Éléments du mur | 48 000 € | 12 500 € |
| Béton de longrine | 220 € | — |
| Levage | 9 600 € | 1 280 € |
| Main-d’œuvre, préparation comprise | 784 € | 1 408 € |
| **Déboursé sec** | **58 604 €** | **15 188 €** |

L’économie sur ces montants est de **43 416 €**. Elle provient surtout des éléments du mur et des 32 h de levage facturées 40 €/h pour les blocs contre 300 €/h pour les panneaux. Le surcoût de main-d’œuvre des blocs reste limité à 624 €.

Le prix unitaire affiché par le DTS5 conduit toutefois à un autre total.

$$
\begin{aligned}
C_{\text{blocs}} &= n_2 p_{\text{bloc}} \\
&= 125\times150\ \text{euros} \\
&= 18\,750\ \text{euros}
\end{aligned}
$$

$$
\begin{aligned}
D_{2,\text{recalculé}} &= C_{\text{blocs}}+C_{\text{levage}}+C_{\text{main-d’œuvre}} \\
&= 18\,750+1\,280+1\,408 \\
&= 21\,438\ \text{euros}
\end{aligned}
$$

Même avec ce déboursé, l’économie est de **37 166 €**. **Je retiens la solution 2 par blocs** si le chantier peut durer un jour de plus.

### QB.5

#### Solution

Les trois majorations sont toutes calculées sur le déboursé sec $D$. Le prix de vente hors taxes est donc

$$
\begin{aligned}
PV_{\mathrm{HT}} &= D+0{,}10D+0{,}15D+0{,}02D \\
&= 1{,}27D
\end{aligned}
$$

**Avec le total donné par le DTS5**, le prix demandé vaut

$$
\begin{aligned}
PV_{\mathrm{HT}} &= 1{,}27\times15\,188 \\
&= \boxed{19\,288{,}76\ \text{euros HT}}
\end{aligned}
$$

**Si le prix unitaire de 150 € par bloc est maintenu**, le déboursé recalculé en QB.4 donne

$$
\begin{aligned}
PV_{\mathrm{HT}}' &= 1{,}27\times21\,438 \\
&= \boxed{27\,226{,}26\ \text{euros HT}}
\end{aligned}
$$

## Partie C — En quoi le développement durable impacte-t-il l’éclairage d’un parking ?

### QC.1

#### Solution

Je choisis **un éclairage direct extensif, dans les classes F à J**. Il dirige le flux vers le sol avec une grande ouverture. Il éclaire ainsi une zone étendue sans envoyer directement de lumière vers le ciel. Les classes A à E dirigent aussi la lumière vers le bas, avec un faisceau plus concentré.

### QC.2

#### Solution

Pour une **aire de stationnement** à priorité piétonne, le DTS8 donne les valeurs d’éclairement moyen suivantes.

| Niveau d’exigence | Éclairement moyen requis |
|---|---:|
| Faible | **7,5 lx** |
| Fort | **15 lx** |

### QC.3

#### Solution

Le demi-angle au sommet vaut 60°. Avec un mât de hauteur $h$ et un angle total $\theta$, le rayon de la zone éclairée est

$$
\begin{aligned}
R &= h\tan\left(\frac{\theta}{2}\right) \\
&= 4\tan(60^\circ)\ \mathrm{m} \\
&= 4\sqrt{3}\ \mathrm{m} \\
&\approx \boxed{6{,}93\ \mathrm{m}}
\end{aligned}
$$

La surface du disque au sol vaut

$$
\begin{aligned}
S &= \pi R^2 \\
&= 48\pi\ \mathrm{m^2} \\
&\approx \boxed{150{,}8\ \mathrm{m^2}}
\end{aligned}
$$

Si le disque reçoit les 5 100 lm du luminaire, l’éclairement moyen est

$$
\begin{aligned}
E_{\text{moy}} &= \frac{\Phi}{S} \\
&= \frac{5\,100}{48\pi}\ \mathrm{lx} \\
&\approx \boxed{33{,}8\ \mathrm{lx}}
\end{aligned}
$$

Cette moyenne dépasse 15 lx et 7,5 lx. **Les deux exigences de moyenne sont satisfaites sur le disque dans ce modèle.**

### QC.4

#### Solution

Sur le DRS5 de 2023 au 1/500, les 7 m de rayon imposés pour le tracé deviennent

$$
\begin{aligned}
R_{\text{plan}} &= \frac{R_{\text{réel en cm}}}{500} \\
&= \frac{700}{500}\ \mathrm{cm} \\
&= \boxed{1{,}4\ \mathrm{cm}}
\end{aligned}
$$

**Implantation sur le DRS5 de 2023.** Prendre comme origine l’angle inférieur droit du parking, à l’intersection du bord droit et de la limite du bas. Tracer à partir de ce point un quadrillage de mailles carrées de 1,9 cm, parallèles aux bords de la feuille, vers le haut et la gauche. Dans chaque maille qui empiète sur une place, une allée ou le cheminement vers le terminus, placer une croix au centre et tracer un cercle de 1,4 cm de rayon autour de cette croix. Les voies extérieures et les espaces verts peuvent rester hors du quadrillage utile.

La distance du centre au coin d’une maille vaut $0{,}95\sqrt 2\ \mathrm{cm}$, soit environ 1,34 cm. Le disque de rayon 1,4 cm couvre donc toute la maille. Si un mât doit être décalé vers une bordure, vérifier sur le tracé que les places et les cheminements restent couverts. Cette vérification porte sur la couverture géométrique dans le modèle de l’exercice. L’éclairement ponctuel dépend aussi de la répartition réelle du flux.

**Repère pour le DRS5 de la correction 2022.** Sur sa vue d’ensemble, le rayon représente les sept dixièmes de l’intervalle entre 0 et 10 m sur l’échelle graphique. La proposition de 2022 comporte **10 lampadaires**. Le schéma ci-dessous restitue leur disposition sans échelle. Sur le plan de 2023, les axes des îlots sont espacés d’environ 3,4 cm, davantage que les 2,8 cm du diamètre d’une zone de diffusion. Des croix sur ces seuls axes laissent des intervalles non couverts.

```text
Haut du plan                           Voie du Trambus

              X        X               Îlot court

        X        X        X            Premier îlot long

        X        X        X            Second îlot long

                 X             X       Accès au terminus

Bas du plan
```

Dans la proposition de 2022, les deux premières croix sont sur la bande centrale de l’îlot court et les deux séries de trois sur les bandes des îlots longs. En bas, une croix est près des dernières places horizontales et l’autre, à droite, vers le passage d’accès au terminus.

### QC.5

#### Solution

**L’éclairage permet aux conducteurs et aux piétons de se voir**, notamment en sortie de place, dans les allées et sur le chemin du terminus. Il facilite les manœuvres et le repérage des obstacles.

Les luminaires à LED de 45 W dirigent le flux utile vers le sol. Un espacement adapté limite les zones d’ombre, l’éblouissement et les recouvrements excessifs. On cherche ainsi à **satisfaire les exigences d’éclairement en limitant la consommation et la lumière perdue**.

## Bilan

Le Trambus réduit l’empreinte carbone par rapport au diesel et le coût par voyage par rapport au tramway à la fréquentation prévue. Les trois batteries et les recharges aux terminus assurent les huit allers-retours. La borne doit être encastrée dans sa fondation.

Au terminus, **le mur en blocs est le plus économique** et **le mur en panneaux gagne un jour**. L’éclairage direct extensif donne une moyenne théorique de **33,8 lx** par disque. Les zones de diffusion doivent couvrir les places et les cheminements, où les piétons et les obstacles doivent rester visibles.
