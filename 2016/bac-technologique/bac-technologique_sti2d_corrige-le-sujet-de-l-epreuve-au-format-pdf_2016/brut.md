# Bac technologique STI2D — Corrigé — Le sujet de l'épreuve au format Pdf 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2016/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-de-l-epreuve-au-format-pdf_2016/brut.md) |

## Présentation du sujet

L'épreuve d'enseignements technologiques transversaux 16ET2D (4 h, coefficient 8, calculatrice autorisée) étudie une microcentrale située à Pagny-sur-Moselle, entre la Moselle et son canal latéral. La première partie (3 h) évalue l'ajout d'une vis hydrodynamique à l'installation Kaplan existante. La seconde (1 h) étudie le dégrilleur qui maintient le débit vers la Kaplan.

## Partie 1 — Comment augmenter la production d'une énergie renouvelable tout en préservant la biodiversité et en respectant la réglementation ?

### Q1.1

#### Solution

Le taux d'augmentation d'une puissance installée de $P_{2009}$ à $P_{2020}$ se calcule par $100(P_{2020}-P_{2009})/P_{2009}$.

| Domaine | Objectif | Puissance en 2009 | Puissance visée en 2020 | Hausse |
|---|---|---:|---:|---:|
| Énergies renouvelables | Développer la production d'électricité renouvelable | 41,3 GW | 61 GW | **47,7 %** |
| Hydraulique | Augmenter la production hydroélectrique | 25,3 GW | 28 GW | **10,67 %** |

Pour les renouvelables, les totaux proviennent de $25{,}3+2+5+0+9$ GW en 2009 et de $28+3+6+5+19$ GW en 2020. Les deux actions sont la création de nouvelles centrales et le suréquipement ou la modernisation des installations existantes. L'utilisation de l'eau du canal impose de préserver la qualité de l'eau, de respecter les débits réservés et de protéger les poissons, notamment les anguilles.

### Q1.2

#### Solution

Sur la coupe du DT2, la différence entre les deux niveaux d'eau est de **850 cm, soit 8,5 m**. Sur le DR1, mener la verticale issue de 8,5 m jusqu'à la courbe du débit maximal autorisé de $6{,}20\ \mathrm{m^3\,s^{-1}}$, puis projeter horizontalement sur l'axe des puissances. On lit une **puissance disponible d'environ 400 kW**. Le prélèvement à ce débit est autorisé si le débit dans le canal dépasse $25\ \mathrm{m^3\,s^{-1}}$.

### Q1.3

#### Solution

À l'intersection de la verticale de 8,5 m et de l'horizontale de 330 kW, le DR1 donne un débit utilisé d'environ **5,00 m³/s**. Le débit encore disponible dans la limite de l'autorisation vaut

$$Q_{\mathrm{disponible}}=Q_{\mathrm{max}}-Q_{\mathrm{Kaplan}}$$

$$\boxed{Q_{\mathrm{disponible}}=1{,}20\ \mathrm{m^3\,s^{-1}}}$$

### Q1.4

#### Solution

Dans le DT3, Pelton, Kaplan, Francis et Banki sont classées comme non ichtyocompatibles. La turbine VLH est ichtyocompatible, mais sa plage de hauteurs (1,5 à 4,5 m) et de débits (10 à 27 m³/s) exclut le point de fonctionnement de la nouvelle unité.

**On choisit la vis hydrodynamique.** Ses plages de fonctionnement (1 à 10 m et 0 à 10 m³/s) contiennent le point étudié (8,5 m et 1,20 m³/s). Elle est ichtyocompatible et le rendement annoncé dans le tableau de choix est de 92 %.

### Q1.5

#### Solution

L'ajout des 70 kW de la vis aux 330 kW de la Kaplan porte la puissance prévue à **400 kW**. Les deux unités prélèvent au total $5{,}00+1{,}20\ \mathrm{m^3\,s^{-1}}$, soit le plafond autorisé de **6,20 m³/s**. Le rendement annoncé de 92 % dans le comparatif satisfait le critère de sélection, fixé au-dessus de 90 %. Le passage des poissons reste possible par la vis ichtyocompatible. **Le choix répond aux objectifs techniques et environnementaux du dossier.**

## Comment implanter la nouvelle unité hydroélectrique dans la digue sans la fragiliser ?

### Q1.6

#### Solution

En A, le guidage est une **liaison linéaire annulaire d'axe $\vec x_1$**. Elle laisse libre la translation axiale et transmet seulement des composantes de force transversales. En B, le guidage est une **liaison rotule de centre B**. Elle bloque les translations et peut notamment transmettre une composante selon $\vec x_1$. **Le palier B reprend donc l'effort axial.**

### Q1.7

#### Solution

Isolons la vis. Elle est en équilibre sous les actions des paliers en A et B et sous la résultante $\vec R$ du poids et de l'eau appliquée en G. Les trois supports sont concourants. Le point I est l'intersection du support de $\vec R$ et de la droite menée par A selon $\vec y_1$. Le support de l'action en B est donc $(IB)$.

À partir de D, tracer $\vec R$ à l'échelle du DR2, soit une longueur $172/38$ cm, environ 4,53 cm. Par l'extrémité de $\vec R$, mener la parallèle à $(IB)$. Son intersection avec la parallèle à $\vec y_1$ passant par D ferme le triangle des forces. Dans l'orientation de la vue du DR2, on obtient les actions suivantes sur la vis.

| Action sur la vis | Point | Support et sens | Intensité | Composante verticale vers le haut |
|---|---|---|---:|---:|
| Poids et eau | G | Direction de $\vec R$, vers le bas et la droite | 172 kN | |
| Palier A | A | Selon $\vec y_1$, vers le haut et la droite | **55 kN** | **46 kN** |
| Palier B | B | Selon $(IB)$, vers le haut et la gauche | **144 kN** | **119 kN** |

Les actions de la vis sur les paliers ont les mêmes supports et intensités, avec des sens opposés. Les paliers subissent donc les composantes verticales **46 kN en haut et 119 kN en bas, dirigées vers le bas**.

### Q1.8

#### Solution

La section de béton armé comprend deux voiles et un fond. En exprimant les dimensions de la coupe B-B en mètres, on trouve

$$S=2(2{,}50+0{,}15)\times0{,}30+3{,}40\times0{,}30$$

$$S=2{,}61\ \mathrm{m^2}$$

Le poids linéique est le produit de la section par le poids volumique $\gamma_{\mathrm{béton}}$, égal à 25 kN/m³.

$$p_{\mathrm{auge}}=\gamma_{\mathrm{béton}}S$$

$$\boxed{p_{\mathrm{auge}}=65{,}25\ \mathrm{kN\,m^{-1}}}$$

### Q1.9

#### Solution

Le poids de l'auge de longueur $L$ est $P_{\mathrm{auge}}=p_{\mathrm{auge}}L$. Avec une longueur de 15,81 m, il vaut environ 1 032 kN. La convention du DR3 affecte un tiers à l'appui haut, soit 344 kN, et deux tiers à l'appui bas, soit 688 kN.

| Poste du DR3 | Charge verticale (kN) | Appui haut (kN) | Appui bas (kN) |
|---|---:|---:|---:|
| Action de la vis sur la structure | 164 | 46 | 119 |
| Bac métallique | 38 | 13 | 25 |
| Auge en béton armé | 1 032 | 344 | 688 |
| Béton de scellement du bac | 506 | 169 | 337 |
| Eau dans la vis | 185 | 62 | 123 |
| Structure et eau à l'appui haut | 466 | 466 | 0 |
| Structure et eau à l'appui bas | 208 | 0 | 208 |
| **Total retenu** | **environ 2 600** | **1 100** | **1 500** |

La somme de la colonne des charges vaut 2 599 kN avec les valeurs affichées. La ligne « action de la vis » est déjà renseignée au DR3 : 164 kN, dont 46 kN en appui haut et 119 kN en appui bas. C'est la projection verticale de la résultante $\vec R$ du poids et de l'eau (172 kN, DR2). Les deux projections relevées au DR2, 46 kN et 119 kN, donnent 165 kN à l'arrondi près.

### Q1.10

#### Solution

Pour un micropieu de diamètre 200 mm et de profondeur 18,50 m, le DT7 donne

$$Q_{\max}=\frac{0{,}7Q_{\mathrm{su}}}{1{,}40}$$

Avec $Q_{\mathrm{su}}=629\ \mathrm{kN}$, on obtient **314,5 kN par micropieu**, soit environ **315 kN**.

### Q1.11

#### Solution

Pour chaque appui, le nombre entier minimal de micropieux est l'arrondi par excès du quotient de sa charge par la capacité d'un micropieu.

| Appui | Quotient à partir de 314,5 kN | Nombre minimal |
|---|---:|---:|
| Haut | $1\,100/314{,}5\approx3{,}50$ | **4** |
| Bas | $1\,500/314{,}5\approx4{,}77$ | **5** |

**Neuf micropieux suffisent au calcul des charges axiales verticales.** Les dix prévus suffisent donc : l'implantation ne fragilise pas la digue, dès lors que la répartition assure au moins quatre micropieux en haut et cinq en bas.

## Comment exploiter l'énergie de la rotation lente de la vis hydrodynamique ?

### Q1.12

#### Solution

| Connexion du DR4 | Nature de l'énergie transportée |
|---|---|
| Eau → vis hydrodynamique | Hydraulique |
| Vis → multiplicateur | Mécanique de rotation |
| Multiplicateur → génératrice | Mécanique de rotation |
| Génératrice → transformateur | Électrique alternative triphasée |
| Transformateur → réseau | Électrique alternative triphasée |

### Q1.13

#### Solution

En sortie de vis, le DT6 donne **$P_V=85{,}79\ \mathrm{kW}$** et **$N_V=25{,}25\ \mathrm{tr\,min^{-1}}$**. La vitesse angulaire et le couple s'en déduisent.

$$\omega_V=\frac{2\pi N_V}{60}$$

$$\omega_V\approx2{,}644\ \mathrm{rad\,s^{-1}}$$

$$C_V=\frac{P_V}{\omega_V}$$

$$\boxed{C_V\approx32{,}4\ \mathrm{kN\,m}}$$

### Q1.14

#### Solution

Pour la génératrice asynchrone triphasée de 75 kW à six pôles, le DT8 donne le **rendement nominal de 93,7 %** et la **vitesse nominale de 1 018 tr/min** à reporter dans le DR4.

### Q1.15

#### Solution

La vitesse de sortie du multiplicateur est la vitesse nominale de la génératrice. Avec la convention sortie sur entrée, le rapport est

$$r=\frac{N_N}{N_V}$$

$$\boxed{r\approx40{,}3}$$

### Q1.16

#### Solution

En partant de la puissance mécanique utile de la vis, on applique les rendements du multiplicateur et de la génératrice.

$$P_G=P_V\eta_M\eta_G$$

$$P_G=85{,}79\times0{,}874\times0{,}937\ \mathrm{kW}$$

$$\boxed{P_G\approx70{,}3\ \mathrm{kW}}$$

Le multiplicateur porte la rotation de la vis à la vitesse nominale de la génératrice. **La puissance électrique en sortie de génératrice atteint les 70 kW attendus.**

## Comment gérer à distance la production totale d'énergie de la nouvelle centrale ?

### Q1.17

#### Solution

La carte réseau de l'automate programmable industriel (API) de la vis communique avec la box par **Wi-Fi**.

### Q1.18

#### Solution

L'adresse réseau s'obtient en appliquant un ET logique bit à bit entre l'adresse IPv4 et le masque.

| Donnée | Binaire | Décimal |
|---|---|---|
| Adresse de l'API | `11000000.10101000.00000010.00110010` | `192.168.2.50` |
| Masque | `11111111.11111111.11111111.00000000` | `255.255.255.0` |
| Résultat du ET | `11000000.10101000.00000010.00000000` | `192.168.2.0` |

**L'adresse appartient à `192.168.2.0/24`.** Le réseau de l'installation est `192.168.1.0/24`, donc l'API est dans un autre sous-réseau.

### Q1.19

#### Solution

La plage d'adresses attribuables est **`192.168.1.1` à `192.168.1.254`**. L'adresse `192.168.1.0` identifie le réseau et `192.168.1.255` sert à la diffusion. La box, la Kaplan, le dégrilleur, le poste et l'imprimante occupent respectivement les adresses de fin `.1`, `.10`, `.20`, `.30` et `.40`. On peut attribuer **`192.168.1.50`** à l'API de la vis, avec le masque `255.255.255.0`.

### Q1.20

#### Solution

Quatre paquets sont envoyés, quatre réponses sont reçues et la perte est nulle. Les temps de réponse vont de 1 à 4 ms. **Le poste atteint l'API sur le réseau local.** Cette connectivité rend possible la supervision depuis le poste si le service de commande est disponible. Pour une gestion depuis l'extérieur, l'accès de l'application à l'API reste à vérifier séparément.

## L'investissement engagé est-il rentable, l'entreprise viable et le choix technologique vivable ?

### Q1.21

#### Solution

Pour chaque saison, on soustrait la production avant travaux à celle après travaux. Le tarif d'été comprend le tarif de base et la prime de petite installation. Le tarif d'hiver ajoute la prime de régularité.

| Saison | Après travaux (kWh) | Avant travaux (kWh) | Surcroît (kWh) | Tarif (€/kWh) |
|---|---:|---:|---:|---:|
| Été | 1 857 936 | 1 591 152 | **266 784** | 0,0857 |
| Hiver | 1 449 672 | 1 264 680 | **184 992** | 0,1025 |

Avec les tarifs $t_{\mathrm{été}}$ et $t_{\mathrm{hiver}}$, la recette annuelle supplémentaire est

$$G=\Delta E_{\mathrm{été}}t_{\mathrm{été}}+\Delta E_{\mathrm{hiver}}t_{\mathrm{hiver}}$$

$$G=266\,784\times0{,}0857+184\,992\times0{,}1025$$

**La recette supplémentaire est de 41 825,07 € par an.**

### Q1.22

#### Solution

Après 40 % de subventions, l'investissement net vaut $595\,000\times0{,}60$, soit 357 000 €. La recette supplémentaire diminuée des 1 000 € d'entretien représente un gain net de 40 825,07 € par an.

$$T=\frac{\text{investissement net}}{\text{gain annuel net}}$$

$$T\approx8{,}74\ \mathrm{ans}$$

**Le retour sur investissement est d'environ 9 ans**, sous le seuil de 13 ans fixé dans l'énoncé. La rentabilité satisfait le critère du dossier.

### Q1.23

#### Solution

Pour une même quantité d'électricité, la production par la vis présente des valeurs plus faibles que le mix électrique français sur les huit indicateurs du graphique, notamment la consommation d'énergie non renouvelable, l'effet de serre et l'écotoxicité aquatique. Avec un retour sur investissement d'environ 9 ans, **l'ajout de la vis est justifié sur les plans économique et environnemental dans le cadre de l'étude**.

## Partie 2 — Comment garantir un débit d'eau nécessaire au bon fonctionnement de l'unité de production initiale (type Kaplan) ?

### Q2.1

#### Solution

La **grille** retient les déchets et bloque l'accès des poissons à la turbine Kaplan, pour laquelle le dossier indique une mortalité directe de 70 %. Le **dégrilleur** enlève les déchets accumulés sur la grille afin de maintenir le débit d'eau vers la turbine.

### Q2.2

#### Solution

| Fonction sur le DR6 | Bloc à identifier |
|---|---|
| Mesurer les niveaux d'eau de part et d'autre de la grille | Sonde de niveau, en deux exemplaires |
| Retenir les déchets et bloquer les poissons | Grille |
| Saisir les déchets | Râteau |
| Ouvrir et fermer le balancier OF | Vérin A |
| Monter et descendre le bras M/D | Vérin B |
| Recueillir les déchets | Bac de réception |
| Supporter le bras et guider le râteau | Bâti |

### Q2.3

#### Solution

**a)** Les relevés avec dégrilleur actif sont les relevés 3, 11, 13 et 16. Les différences de courant correspondantes valent respectivement 1,6 mA, 1,8 mA, 2,1 mA et 1,9 mA. Le minimum correspond au relevé 3, soit **18,3 mA pour la sonde 1** et **16,7 mA pour la sonde 2**.

**b)** Pour une échelle de 0 à 2 m correspondant à 0 à 20 mA, avec $I$ en mA et $H$ en m, on a

$$H=\frac{2}{20}I$$

$$H_{\mathrm{S1}}=1{,}83\ \mathrm m$$

$$H_{\mathrm{S2}}=1{,}67\ \mathrm m$$

**c)** La différence au déclenchement est de 0,16 m. La condition à reporter dans le diagramme est

$$\boxed{H_{\mathrm{S1}}-H_{\mathrm{S2}}\geq 0{,}16\ \mathrm m}$$

### Q2.4

#### Solution

La position de repos est la position haute fermée, avec la tige A sortie et la tige B rentrée. Lorsque l'écart de niveaux atteint le seuil, le cycle s'enchaîne comme suit.

| Étape du DR8 | Action des vérins et condition de passage |
|---|---|
| 1 | Rentrer la tige A jusqu'à sa position intermédiaire. |
| 2 et 3 | En parallèle, continuer à rentrer A et sortir B. |
| 4 | Une fois A rentrée, continuer de sortir B. |
| 5 | Une fois B sortie, sortir A pour mettre le râteau en appui. |
| 6 et 7 | Après 5 s d'appui, poursuivre la sortie d'A et rentrer B en parallèle. |
| Repos | Retour lorsque A est sortie et B rentrée. |

### Q2.5

#### Solution

Le DT14 donne un coefficient de sécurité minimal de **6,14** et une contrainte maximale de von Mises de **44,91 MPa**. Avec $\sigma_{\mathrm{pe}}=\sigma_{\max}$, la définition de la limite pratique conduit à

$$\sigma_{e,\min}=C_S\sigma_{\max}$$

$$\sigma_{e,\min}\approx275{,}7\ \mathrm{MPa}$$

**On retient l'acier inoxydable du DT13**. Sa limite élastique de 280 MPa satisfait la valeur minimale calculée, et sa résistance à la corrosion est adaptée au milieu humide.

### Q2.6

#### Solution

La mesure réelle à l'extrémité de la tige vaut **0,3 mm**. Le déplacement maximal simulé est **0,2735 mm**, sous un effort de 40 kN et avec des frottements négligés. Durant la remontée, les frottements s'opposent au mouvement et peuvent accroître l'effort transmis à la tige. Dans le domaine élastique, **un effort de traction plus élevé explique un allongement réel supérieur à celui du modèle**.

### Q2.7

#### Solution

Les deux sondes détectent l'encrassement par l'écart de niveau. À partir du seuil de 0,16 m, le cycle du râteau évacue les déchets et rétablit le passage de l'eau à travers la grille. Le matériau de la tige satisfait le critère de résistance de la simulation. **Le système répond à l'objectif de maintenir un débit suffisant vers la turbine Kaplan.**

## Bilan

La vis valorise le débit disponible de 1,20 m³/s et la chaîne d'énergie fournit environ 70,3 kW à la sortie de la génératrice. Le calcul des charges verticales exige au moins quatre micropieux à l'appui haut et cinq à l'appui bas. Avec un retour sur investissement d'environ 9 ans, l'extension satisfait le critère économique. Le dégrilleur de l'unité Kaplan déclenche le nettoyage lorsque l'écart de niveaux atteint 0,16 m.
