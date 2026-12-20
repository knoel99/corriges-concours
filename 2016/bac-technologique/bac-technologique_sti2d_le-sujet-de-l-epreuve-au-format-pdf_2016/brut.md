# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb63cb173fa4af64d7fc879847bc85627ab5381b#diff-8f85ab1080db7b46f6d3fd21d10cf5dfc121ff332e032d40474f16a7c45627a2) |

## Présentation du sujet

À Pagny-sur-Moselle, une turbine Kaplan de 330 kW utilise la chute entre le canal et la Moselle. L'exploitant veut produire davantage d'électricité en préservant le passage des poissons.

L'épreuve d'enseignements technologiques transversaux (16ET2D, 4 h, coefficient 8) comporte deux parties indépendantes. La première étudie l'ajout d'une vis hydrodynamique, ses fondations, sa génératrice, sa commande et sa rentabilité (3 h). La seconde porte sur le nettoyage automatique de la grille de la Kaplan (1 h).

## Partie 1 — Comment augmenter la production d'une énergie renouvelable tout en préservant la biodiversité et en respectant la réglementation ?

### Q1.1

#### Solution

D'après les deux feuillets du DT1, les objectifs de puissance du DR1 sont les suivants.

| Filière | Objectif | Installé en 2009 | Prévu en 2020 | Hausse |
|---|---|---:|---:|---:|
| Ensemble des renouvelables | Développer la production d'électricité d'origine renouvelable | 41,3 GW | environ 61 GW | +47,7 % |
| Hydraulique | Augmenter la capacité de production hydroélectrique et contribuer à l'équilibre entre offre et demande | 25,3 GW | 28 GW | **+10,7 %** |

Pour l'hydraulique, la hausse de 2,7 GW se rapporte à la puissance initiale.

$$
\begin{aligned}
t_{\mathrm{hyd}} &= \frac{P_{2020}-P_{2009}}{P_{2009}} \\
&= \frac{28-25{,}3}{25{,}3} \\
&\approx 0{,}107.
\end{aligned}
$$

**Actions du ministère.** La première consiste à créer de nouvelles centrales, notamment au fil de l'eau. La seconde consiste à **moderniser et suréquiper les installations existantes**.

**Contraintes liées au canal.** Il faut préserver la qualité de l'eau, maintenir les débits réservés et permettre les migrations des poissons, notamment le retour des anguilles vers l'océan en limitant leur mortalité dans les turbines.

### Q1.2

#### Solution

Sur la coupe DT2, la cote entre les surfaces libres du canal et de la Moselle est de 850 cm, soit **8,50 m**. Le prélèvement maximal de 6,2 m³/s est autorisé lorsque le débit du canal dépasse strictement 25 m³/s.

Sur le DR1, on trace la verticale d'abscisse 8,50 m jusqu'à la courbe de 6,20 m³/s. L'horizontale menée de ce point vers l'axe des puissances donne

$$
\boxed{P_{\mathrm{disponible}}\approx 400\ \mathrm{kW}}.
$$

### Q1.3

#### Solution

L'horizontale d'ordonnée 330 kW coupe la verticale de 8,50 m sur la courbe de débit **5,0 m³/s** environ. Il reste donc, lorsque le prélèvement maximal est autorisé,

$$
\begin{aligned}
Q_{\mathrm{disponible}} &= Q_{\max}-Q_{\mathrm{Kaplan}} \\
&\approx (6{,}2-5{,}0)\ \mathrm{m^3/s} \\
&\approx \boxed{1{,}2\ \mathrm{m^3/s}}.
\end{aligned}
$$

### Q1.4

#### Solution

Le DT4 impose le passage des poissons du canal vers la Moselle. On compare les machines du DT3 pour une chute de 8,50 m, un débit voisin de 1,2 m³/s et un rendement supérieur à 90 %.

| Turbine | Motif d'élimination ou de choix |
|---|---|
| Pelton | Il faut au moins 200 m de chute et 4 m³/s. Le rendement de 90 % est insuffisant et la turbine ne permet pas le passage des poissons. |
| Kaplan | La chute et le débit conviennent, mais la turbine n'est pas ichtyocompatible : le DT3 annonce une mortalité directe de 70 % et une mortalité indirecte. |
| Francis | Il faut au moins 10 m et 4 m³/s. Elle est également incompatible avec le passage des poissons. |
| Banki | Son rendement de 82 % est insuffisant et elle est incompatible avec le passage des poissons. |
| VLH | Elle laisse passer les poissons, mais la chute maximale est de 4,5 m et le débit minimal de 10 m³/s. |
| Vis hydrodynamique | Les plages de 1 à 10 m et de 0 à 10 m³/s couvrent le site. Le rendement indiqué est de 92 % et les poissons peuvent passer. |

**On retient la vis hydrodynamique.**

### Q1.5

#### Solution

La puissance totale visée atteint **400 kW** avec les 70 kW supplémentaires. La hausse relative vaut

$$
\begin{aligned}
t_P &= \frac{P_{\text{ajoutée}}}{P_{\mathrm{initiale}}} \\
&= \frac{70}{330} \\
&\approx 0{,}212.
\end{aligned}
$$

**La puissance augmente de 21,2 %.** Le suréquipement d'une centrale existante contribue ainsi aux objectifs du Grenelle. La vis lente ménage un passage pour les poissons. Au point de fonctionnement étudié, les deux unités utilisent ensemble environ 6,2 m³/s, dans la limite autorisée lorsque le débit du canal dépasse 25 m³/s.

## Partie 1 (suite) — Comment implanter la nouvelle unité hydroélectrique dans la digue sans la fragiliser ?

### Q1.6

#### Solution

Le DT5 donne en **A une liaison linéaire annulaire** d'axe $(A,\vec x_1)$ et en **B une liaison rotule** de centre B. Les deux liaisons assurent ensemble le guidage en rotation autour de la droite $(AB)$.

En A, la translation axiale est libre et la composante de l'effort suivant $\vec x_1$ est nulle. La rotule peut transmettre trois composantes de force. **Seul le palier B reprend l'effort axial.**

### Q1.7

#### Solution

La vis 1 isolée est en équilibre sous trois forces non parallèles. Leurs supports sont concourants et leur somme vectorielle est nulle.

$$
\vec R+\vec A_{0\to 1}+\vec B_{0\to 1}=\vec 0.
$$

Sur le DR2, on prolonge le support de $\vec R$ passant par G et la droite passant par A perpendiculaire à l'axe de la vis. On note I leur intersection. Le support de la troisième force est **la droite $(BI)$**.

Dans le dynamique, E est la pointe du vecteur $\overrightarrow{DE}$ représentant les 172 kN, soit 4,53 cm à l'échelle de 38 kN par centimètre. La parallèle à $(AI)$ issue de E coupe en F la parallèle à $(BI)$ issue de D. On lit les réactions sur $\overrightarrow{EF}$ (environ 1,47 cm) et $\overrightarrow{FD}$ (environ 3,8 cm).

| Action sur la vis | Point | Support | Sens | Intensité | Projection sur la verticale ascendante |
|---|---|---|---|---:|---:|
| Poids et eau | G | Droite $(GI)$ | Bas et droite | 172 kN | environ −165 kN, pour contrôle |
| Palier A sur la vis | A | Suivant $\vec y_1$ | Haut et droite | **environ 56 kN** | +46 kN |
| Palier B sur la vis | B | Droite $(BI)$ | Haut et gauche | **environ 144 kN** | +119 kN |

Par actions réciproques, **la vis charge A vers le bas et la gauche et B vers le bas et la droite**, avec les mêmes intensités. Les composantes verticales descendantes valent respectivement environ 46 et 119 kN.

### Q1.8

#### Solution

La coupe B-B du DT6 donne pour le U en béton armé une largeur extérieure $b$ de 3,40 m, une hauteur $h$ de 2,95 m et une épaisseur $e$ de 0,30 m. En retirant le rectangle intérieur, on obtient

$$
\begin{aligned}
S &= bh-(b-2e)(h-e) \\
&= (3{,}40\times 2{,}95-2{,}80\times 2{,}65)\ \mathrm{m^2} \\
&= \boxed{2{,}61\ \mathrm{m^2}}.
\end{aligned}
$$

Avec le poids volumique du béton armé, le poids linéique à inscrire dans le DR3 vaut

$$
\begin{aligned}
p &= \gamma_{\mathrm{BA}}S \\
&= 25\times 2{,}61\ \mathrm{kN/m} \\
&= \boxed{65{,}25\ \mathrm{kN/m}}.
\end{aligned}
$$

### Q1.9

#### Solution

Avec la longueur indiquée sur le DR3, le poids de l'auge vaut

$$
\begin{aligned}
F_{\mathrm{auge}} &= pL \\
&= 65{,}25\times 15{,}81\ \mathrm{kN} \\
&\approx 1\,032\ \mathrm{kN}.
\end{aligned}
$$

Le tiers de cette charge revient à l'appui haut et les deux tiers à l'appui bas. En additionnant chaque colonne du DR3, on trouve les charges suivantes, arrondies au kilonewton.

| Charge | Total (kN) | Appui haut (kN) | Appui bas (kN) |
|---|---:|---:|---:|
| Vis | 164 | 46 | 119 |
| Bac métallique | 38 | 13 | 25 |
| **Auge en béton armé** | **1 032** | **344** | **688** |
| Béton de scellement | 506 | 169 | 337 |
| Eau dans la vis | 185 | 62 | 123 |
| Structure et eau en haut | 466 | 466 | 0 |
| Structure et eau en bas | 208 | 0 | 208 |
| **Effort vertical total** | **2 599** | **1 100** | **1 500** |

L'écart de 1 kN vient de la ligne « Vis » du DR3, où les deux parts totalisent 165 kN pour 164 kN indiqués. La charge globale est donc d'environ **2 600 kN**.

### Q1.10

#### Solution

Pour un micropieu de diamètre 200 mm et de profondeur 18,50 m, le DT7 donne

$$
\begin{aligned}
Q_{\max} &= \frac{0{,}7\,Q_{\mathrm{su}}}{1{,}40} \\
&= \frac{0{,}7\times 629}{1{,}40}\ \mathrm{kN} \\
&= \boxed{314{,}5\ \mathrm{kN}}.
\end{aligned}
$$

### Q1.11

#### Solution

La charge par micropieu doit rester inférieure à $Q_{\max}$ sur chaque appui. Pour une répartition uniforme au sein de chaque groupe, on obtient

| Appui | Charge divisée par la capacité d'un micropieu | Nombre minimal | Charge par micropieu |
|---|---:|---:|---:|
| Bas | $1\,500/314{,}5\approx 4{,}77$ | **5** | 300 kN |
| Haut | $1\,100/314{,}5\approx 3{,}50$ | **4** | 275 kN |

**Neuf micropieux sont nécessaires pour ces efforts verticaux.** Les dix prévus par le bureau d'études suffisent s'il y en a au moins cinq en bas et quatre en haut. Les charges axiales étudiées ne mettent donc pas en évidence de risque de surcharge des fondations de la digue.

## Partie 1 (suite) — Comment exploiter l'énergie de la rotation lente de la vis hydrodynamique ?

### Q1.12

#### Solution

Les cinq flux principaux du DR4, de gauche à droite, sont les suivants.

| Connexion | Nature de l'énergie |
|---|---|
| Eau du canal → vis | Hydraulique |
| Vis → multiplicateur | Mécanique de rotation à basse vitesse |
| Multiplicateur → génératrice | Mécanique de rotation à vitesse élevée |
| Génératrice → transformateur | Électrique alternative triphasée, 400 V, 50 Hz |
| Transformateur → réseau | Électrique alternative triphasée, 20 kV, 50 Hz |

Les connexions de l'unité 1 et des condensateurs au transformateur sont également électriques alternatives. Les condensateurs assurent une compensation de puissance réactive.

### Q1.13

#### Solution

À la sortie de la vis, le DT6 donne **85,79 kW** pour $P_V$ et **25,25 tr/min** pour $N_V$. Le formulaire du DR4 donne la vitesse angulaire.

$$
\begin{aligned}
\omega_V &= \frac{2\pi N_V}{60} \\
&= \frac{2\pi\times 25{,}25}{60}\ \mathrm{rad/s} \\
&\approx 2{,}644\ \mathrm{rad/s}.
\end{aligned}
$$

Le couple sur l'arbre de la vis est donc

$$
\begin{aligned}
C_V &= \frac{P_V}{\omega_V} \\
&= \frac{85\,790\times 60}{2\pi\times 25{,}25}\ \mathrm{N\,m} \\
&\approx \boxed{32\,445\ \mathrm{N\,m}}.
\end{aligned}
$$

### Q1.14

#### Solution

Dans le DT8, la ligne de 75 kW correspond à la génératrice à six pôles **LSES 315 SN**. Les valeurs à reporter sur le DR4 sont

$$
\boxed{\eta_G=93{,}7\,\%}
$$

$$
\boxed{N_N=1\,018\ \mathrm{tr/min}}.
$$

### Q1.15

#### Solution

Le rapport de transmission du multiplicateur, en valeur absolue, est le rapport de la vitesse de sortie à la vitesse d'entrée.

$$
\begin{aligned}
r &= \frac{N_N}{N_V} \\
&= \frac{1\,018}{25{,}25} \\
&\approx \boxed{40{,}32}.
\end{aligned}
$$

### Q1.16

#### Solution

Le multiplicateur de rendement 0,874 fournit à l'arbre de la génératrice

$$
\begin{aligned}
P_{\text{entrée G}} &= \eta_{\mathrm{mult}}P_V \\
&= 0{,}874\times 85{,}79\ \mathrm{kW} \\
&\approx 74{,}98\ \mathrm{kW}.
\end{aligned}
$$

La puissance électrique en sortie de génératrice vaut

$$
\begin{aligned}
P_G &= \eta_G\,\eta_{\mathrm{mult}}P_V \\
&= 0{,}937\times 0{,}874\times 85{,}79\ \mathrm{kW} \\
&\approx \boxed{70{,}26\ \mathrm{kW}}.
\end{aligned}
$$

**L'objectif de 70 kW est atteint aux bornes de la génératrice.** Le multiplicateur permet de conserver la rotation lente de la vis tout en entraînant la génératrice à sa vitesse nominale, avec près de 75 kW à son entrée.

## Partie 1 (suite) — Comment gérer à distance la production totale d'énergie de la nouvelle centrale ?

### Q1.17

#### Solution

Le schéma de la page 6 relie la carte de l'automate programmable industriel (API) de la vis à la box par une **liaison sans fil Wi-Fi**.

### Q1.18

#### Solution

On effectue le ET logique bit à bit entre l'adresse de la carte et le masque du DR5.

| DR5 | Écriture binaire | Écriture décimale |
|---|---|---|
| Carte de la vis | `11000000.10101000.00000010.00110010` | `192.168.2.50` |
| Masque | `11111111.11111111.11111111.00000000` | `255.255.255.0` |
| Résultat du ET | `11000000.10101000.00000010.00000000` | `192.168.2.0` |

**La carte appartient au réseau `192.168.2.0/24`.** Son troisième octet diffère de celui du réseau existant `192.168.1.0/24`.

### Q1.19

#### Solution

Pour le masque `255.255.255.0`, l'adresse de réseau est `192.168.1.0` et l'adresse de diffusion est `192.168.1.255`. Les adresses attribuables vont de **`192.168.1.1` à `192.168.1.254`** incluses.

Les terminaisons 1, 10, 20, 30 et 40 sont déjà utilisées sur le schéma. On peut donc attribuer **`192.168.1.50`**, avec le même masque.

### Q1.20

#### Solution

La capture du test « Ping » montre **quatre réponses sur quatre, sans perte**, avec des temps de 1 à 4 ms. Le poste peut joindre la carte de la vis sur le réseau local. **La gestion à distance est donc envisageable** avec l'application prévue. Ce test local ne vérifie à lui seul ni l'accès depuis Internet ni l'exécution d'un ordre par l'automate.

## Partie 1 (suite) — L'investissement engagé est-il rentable, l'entreprise viable et le choix technologique vivable ?

### Q1.21

#### Solution

Pour chaque saison, on soustrait la production avant travaux de celle après travaux. Le tarif d'été du DT9 inclut la prime de petite installation, soit 6,07 + 2,50 centimes d'euro par kWh. La régularité de la production en hiver permet d'ajouter 1,68 centime par kWh pour cette saison.

| Saison | Après − avant (kWh) | Supplément (kWh) | Tarif (€/kWh) | Recette supplémentaire |
|---|---:|---:|---:|---:|
| Été | 1 857 936 − 1 591 152 | **266 784** | 0,0857 | 22 863,39 € |
| Hiver | 1 449 672 − 1 264 680 | **184 992** | 0,1025 | 18 961,68 € |
| Année | | **451 776** | | **41 825,07 €** |

La recette annuelle supplémentaire est donnée par

$$
\begin{aligned}
G &= \Delta E_{\text{été}}\,t_{\text{été}}+\Delta E_{\text{hiver}}\,t_{\text{hiver}} \\
&= (266\,784\times 0{,}0857+184\,992\times 0{,}1025)\ \mathrm{EUR} \\
&\approx \boxed{41\,825{,}07\ \mathrm{EUR}}.
\end{aligned}
$$

### Q1.22

#### Solution

Après déduction des 40 % de subventions, l'exploitant finance

$$
\begin{aligned}
I_{\mathrm{net}} &= I_0(1-s) \\
&= 595\,000(1-0{,}40)\ \mathrm{EUR} \\
&= 357\,000\ \mathrm{EUR}.
\end{aligned}
$$

L'entretien réduit le gain annuel à **40 825,07 €**. Le temps de retour vaut

$$
\begin{aligned}
T &= \frac{I_{\mathrm{net}}}{G-C_{\mathrm{entretien}}} \\
&= \frac{357\,000}{41\,825{,}07-1\,000}\ \text{ans} \\
&\approx \boxed{8{,}74\ \text{ans}}.
\end{aligned}
$$

### Q1.23

#### Solution

Pour la même quantité d'électricité, **la vis hydrodynamique a le plus faible impact sur les huit indicateurs** du graphique de la page 8. Par exemple, l'écotoxicité aquatique est voisine de 1 000 points pour la microcentrale contre 13 000 pour le mix électrique français.

**L'investissement est justifié selon les deux critères du sujet.** Le temps de retour est inférieur à 13 ans et les impacts évalués diminuent. La vis permet en outre le passage des poissons du canal vers la Moselle.

## Partie 2 — Comment garantir un débit d'eau nécessaire au bon fonctionnement de l'unité de production initiale (type Kaplan) ?

### Q2.1

#### Solution

D'après le DT10, **la grille** retient les déchets et empêche les poissons d'entrer dans la turbine Kaplan. **Le dégrilleur** enlève les branches et les déchets accumulés pour rétablir le passage de l'eau et maintenir le débit d'alimentation de la turbine.

### Q2.2

#### Solution

Les sept blocs à compléter sur le DR6 correspondent aux éléments suivants du DT11.

| Fonction inscrite dans le bloc | Nom du bloc |
|---|---|
| Indiquer le niveau d'eau | **Sonde de niveau** (deux sondes, une de chaque côté de la grille) |
| Retenir les déchets et bloquer les poissons | **Grille** |
| Saisir les déchets | **Râteau** |
| Ouvrir et fermer le balancier | **Vérin A** |
| Monter et descendre le bras principal | **Vérin B** |
| Collecter les déchets | **Bac de réception** |
| Supporter le bras et guider le râteau | **Bâti**, avec la tôle de raccordement pour le guidage |

### Q2.3

#### Solution

**a)** Les relevés actifs 3, 11, 13 et 16 du DT12 donnent respectivement des écarts de 1,6 mA, 1,8 mA, 2,1 mA et 1,9 mA. Le plus petit écart correspond au **relevé 3**, avec **18,3 mA en amont et 16,7 mA en aval**.

**b)** La droite d'étalonnage passe par l'origine et associe 20 mA à 2 m. La hauteur est proportionnelle au courant.

$$
\begin{aligned}
H &= \frac{H_{\max}}{I_{\max}}I \\
H_{s1} &= \frac{2}{20}\times 18{,}3\ \mathrm{m} \\
&= 1{,}83\ \mathrm{m} \\
H_{s2} &= \frac{2}{20}\times 16{,}7\ \mathrm{m} \\
&= 1{,}67\ \mathrm{m}.
\end{aligned}
$$

**c)** La différence est de 0,16 m. La condition à porter sur la transition du DR7 est

$$
\boxed{H_{s1}-H_{s2}\geq 0{,}16\ \mathrm{m}}.
$$

### Q2.4

#### Solution

Dans le DR8, 1 désigne une tige entièrement sortie et 0 une tige entièrement rentrée. Les états 2 et 3 sont simultanés, de même que les états 6 et 7.

| État | Mouvement à inscrire ou position maintenue | Fin de la phase |
|---|---|---|
| Repos | A sortie, B rentrée | Écart de niveau d'au moins 0,16 m |
| 1 | Rentrer la tige A, B immobile | A en position intermédiaire |
| 2 et 3 | **2. Continuer à rentrer A** et **3. Sortir B** | A entièrement rentrée, B encore en mouvement |
| 4 | **Continuer à sortir B**, A immobile | B entièrement sortie |
| 5 | Sortir A pour plaquer le râteau, B immobile | Après 5 s |
| 6 et 7 | **6. Continuer à sortir A** et **7. Rentrer B** | A entièrement sortie et B entièrement rentrée |

La remontée simultanée maintient le râteau au contact de la grille. Au sommet, la perte de contact avec la tôle facilite le déchargement dans le bac. Le système revient au repos.

### Q2.5

#### Solution

Au raccordement de la tige à l'œillet, le DT14 indique un **coefficient de sécurité minimal de 6,14** et une **contrainte maximale de 44,91 MPa**. En assimilant cette contrainte à la limite pratique élastique, on obtient

$$
\begin{aligned}
\sigma_e &= CS_{\min}\,\sigma_{\mathrm{pe}} \\
&= 6{,}14\times 44{,}91\ \mathrm{MPa} \\
&\approx \boxed{276\ \mathrm{MPa}}.
\end{aligned}
$$

Le DT13 conduit à choisir **l'acier inoxydable de limite élastique 280 MPa**. C'est la plus petite valeur proposée qui couvre le besoin. Sa résistance à la corrosion convient au milieu humide.

### Q2.6

#### Solution

Le DT14 prévoit un déplacement maximal de 0,2735 mm en bout de tige. La différence avec la mesure vaut

$$
\begin{aligned}
\Delta u &= u_{\text{mesuré}}-u_{\text{simulé}} \\
&= (0{,}3-0{,}2735)\ \mathrm{mm} \\
&= \boxed{0{,}0265\ \mathrm{mm}}.
\end{aligned}
$$

**La valeur simulée s'arrondit à 0,3 mm au dixième**, précision d'affichage de la mesure dans l'énoncé. De plus, le modèle néglige les frottements et suppose un effort de 40 kN. Les frottements et une charge réelle variable pendant le nettoyage peuvent modifier l'allongement.

### Q2.7

#### Solution

**Le dégrilleur convient pour limiter la perte de débit due au colmatage.** Dès que la différence de niveau atteint 16 cm, les deux vérins positionnent le râteau au pied de la grille puis remontent les déchets jusqu'au bac. La tige du vérin B reste dans le domaine élastique pour la charge étudiée et l'allongement mesuré est compatible avec la simulation.

Le nettoyage rétablit la section de passage disponible pour la Kaplan. Le débit du canal doit lui-même être suffisant, soit plus de 19 m³/s pour l'exigence 9 du DT10.

## Bilan

La nouvelle unité porte la puissance visée de **330 à 400 kW** en utilisant le débit encore disponible et en ménageant un passage pour les poissons. Les dix micropieux prévus couvrent le besoin calculé de neuf pour les charges axiales. Les **451 776 kWh supplémentaires par an** permettent un retour en **8,74 ans** dans les conditions du sujet. Sur la prise d'eau de la Kaplan, le nettoyage automatique se déclenche pour **16 cm** d'écart entre les niveaux.
