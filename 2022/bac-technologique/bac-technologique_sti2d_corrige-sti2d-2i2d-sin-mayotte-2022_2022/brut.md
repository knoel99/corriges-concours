# Bac technologique STI2D — 2I2D SIN, Mayotte 2022 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93d2ddf30660179429e3b66abfd7c4bbb07ac343#diff-5b41ed9aa8962c6e6bf3588250e72b083637abe6a988bcf9dda886555e90f138) |

## Présentation du sujet

La centrale photovoltaïque de **Porette de Nérone**, en Corse, alimente le réseau local d’Aléria. L’étude porte sur le choix du site, l’orientation et l’implantation des panneaux, les effets du vent et la conversion de l’énergie. La partie spécifique suit la mesure de l’inclinaison jusqu’au poste de supervision de l’exploitant.

L’épreuve dure **4 h**. Dans la partie commune (2 h 30, 12 points), les parties 1, 2, 3 et 6 sont obligatoires. Il faut choisir **une seule des parties 4 et 5**. Les deux sont corrigées ici. Les parties A à E de l’enseignement spécifique SIN (1 h 30, 8 points) sont toutes obligatoires.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

### Q1.1
#### Solution

Trois caractéristiques du site justifient le choix de Porette de Nérone.

- **L’ensoleillement** du littoral corse est favorable à la production photovoltaïque, comme le montre la carte 1 du DT1.
- **La proximité d’un poste source**, à moins de 5 km d’après la carte 2, limite la longueur du raccordement au réseau.
- **Le maintien du pâturage** entre les rangées et sous les panneaux permet de conserver un usage agricole du terrain.

### Q1.2
#### Solution

La **tonne équivalent pétrole (tep)** est une unité d’énergie commune qui permet de comparer des productions de natures différentes. Une tep représente 11,63 MWh. Pour convertir les 5 700 MWh produits en un an, on divise par l’énergie correspondant à une tep.

$$E_{\mathrm{PV}}=\frac{E_{\mathrm{annuelle}}}{11{,}63\ \mathrm{MWh/tep}}$$

$$E_{\mathrm{PV}}=\frac{5\,700}{11{,}63}\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{PV}}\approx 490\ \mathrm{tep/an}}$$

### Q1.3
#### Solution

La production maximale des biocarburants de deuxième génération est le produit de la surface $S$ par la productivité annuelle maximale $p$.

$$E_{\mathrm{bio}}=S\,p$$

$$E_{\mathrm{bio}}=7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{bio}}=58{,}5\ \mathrm{tep/an}}$$

### Q1.4
#### Solution

En divisant la production annuelle en kWh par la consommation annuelle moyenne d’un habitant, on obtient le nombre d’habitants dont la consommation peut être couverte.

$$N=\frac{E_{\mathrm{annuelle}}}{e_{\mathrm{habitant}}}$$

$$N=\frac{5\,700\times 1\,000}{2\,300}$$

$$\boxed{N\approx 2\,478\ \text{habitants}}$$

La centrale produit sur l’année de quoi couvrir la consommation moyenne des **1 957 habitants d’Aléria**, avec une marge équivalente à environ 521 habitants. Ce bilan annuel ne garantit pas l’autonomie à chaque instant.

### Q1.5
#### Solution

Le coût initial $I$ réunit la construction, la compensation et l’enfouissement de la ligne. Les dépenses annuelles $D$ comprennent la taxe et la maintenance. La recette annuelle $R$ est le produit de l’énergie vendue en kWh par le tarif $p$.

$$I=(11\,800\,000+110\,000+390\,000)\ \text{euros}$$

$$D=(106\,500+83\,500)\ \text{euros/an}$$

$$R=E_{\mathrm{vendue}}\,p$$

Pour la vente, la moyenne de **5 680 MWh/an** donnée dans l’énoncé financier conduit à $5\,680\,000\times 0{,}15$ euros par an.

**DR1 complété, en euros.** L’investissement s’élève à **12 300 000 €**. Les dépenses d’exploitation atteignent **190 000 € par an**.

**Investissement initial**

```text
Poste                            Montant
---------------------------   ----------
Construction de la centrale   11 800 000
Compensation financière          110 000
Enfouissement sur 5 km           390 000
Total investi                 12 300 000
```

**Dépenses et recettes d’exploitation**

```text
Poste                    Sur un an   Sur 20 ans
----------------------   ---------   ----------
Taxe locale                106 500    2 130 000
Maintenance                 83 500    1 670 000
Total des dépenses         190 000    3 800 000
Recettes du rachat EDF     852 000   17 040 000
```

Avec les **5 700 MWh/an** arrondis de la présentation, hypothèse du DR1 corrigé, le rachat s’élève à **855 000 €/an**, soit **17 100 000 € en 20 ans**. Les dépenses restent identiques.

### Q1.6
#### Solution

Le coût cumulé comprend l’investissement initial et vingt années de fonctionnement.

$$C_{20}=I+20D$$

$$C_{20}=16\,100\,000\ \text{euros}$$

Le gain sur la durée du contrat vaut donc

$$G_{20}=20R-C_{20}$$

$$G_{20}=(17\,040\,000-16\,100\,000)\ \text{euros}$$

$$\boxed{G_{20}=940\,000\ \text{euros}}$$

Avec la production arrondie du DR1 corrigé, la différence entre 17 100 000 € et 16 100 000 € donne **1 000 000 €**. Dans les deux cas, **l’investissement est rentable sur 20 ans**. Avec la moyenne de 5 680 MWh/an, le délai de retour simple vaut

$$t_{\mathrm{retour}}=\frac{I}{R-D}$$

$$t_{\mathrm{retour}}=\frac{12\,300\,000}{852\,000-190\,000}\ \text{ans}$$

$$\boxed{t_{\mathrm{retour}}\approx 18{,}6\ \text{ans}}$$

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

### Q2.1
#### Solution

Sur le DR2, le Soleil est à l’est, à droite du dessin. On trace **la demi-droite issue du repère 9 h et passant par A**, bord supérieur du panneau 1. On la prolonge vers la gauche et vers le bas jusqu’à son intersection $B$ avec la face du panneau 2.

### Q2.2
#### Solution

On note $H$ le bord haut du panneau 2, à gauche, et $L$ son bord bas, à droite. On hachure **la partie inférieure**, de $B$ à $L$, dans l’ombre du panneau 1. La partie éclairée s’étend de $H$ à $B$.

La largeur étant commune aux deux surfaces, le pourcentage éclairé se déduit des longueurs mesurées le long du panneau.

$$p_{\text{éclairé}}=100\,\frac{HB}{HL}$$

Sur le DR2 à taille réelle, on mesure environ 22 mm éclairés sur 57 mm. Le rapport donne 39 % à la règle. À la précision du tracé, on retient **environ 40 % de surface éclairée et 60 % à l’ombre**. Cet ombrage réduit la production du panneau 2.

### Q2.3
#### Solution

Pour une inclinaison de 45° en valeur absolue, la droite passant par le bord inférieur $L$ du panneau 2 et par $A$ atteint le repère **10 h** du DR2. À cet instant, le rayon limite effleure le bord bas et l’ombre disparaît du panneau 2.

### Q2.4
#### Solution

Sur le DR3, on fait tourner les deux panneaux du même angle. Le rayon issu du repère 9 h doit frôler le bord haut du panneau 1 et le bord bas du panneau 2. Les deux silhouettes en pointillés qui réalisent cette limite donnent l’inclinaison

$$\boxed{\theta\approx -20^\circ}$$

Le signe négatif indique une orientation vers l’est.

### Q2.5
#### Solution

Le matin, le **backtracking** réduit l’inclinaison pour éviter l’ombre dès la mise en service et **jusqu’à 10 h**. Le **tracking** redevient possible **à partir de 10 h** pour le reste de la matinée, dans les limites mécaniques du tracker.

Sur la journée du tracé, par symétrie autour de 14 h, la plage sans correction d’ombre s’étend **de 10 h à 18 h**. Le backtracking reprend après 18 h jusqu’au retour en position nocturne.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

### Q3.1
#### Solution

Un bloc comporte neuf lignes de treize panneaux chacune.

$$N_{\mathrm{bloc}}=9\times 13$$

$$\boxed{N_{\mathrm{bloc}}=117\ \text{panneaux}}$$

### Q3.2
#### Solution

L’emprise rectangulaire d’un bloc vaut

$$S_{\mathrm{bloc}}=L\,\ell$$

$$S_{\mathrm{bloc}}=50\times 15\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{bloc}}=750\ \mathrm{m^2}}$$

En supposant toute la surface utilisable, le nombre théorique de blocs est le quotient de la surface disponible par cette emprise.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

$$N_{\mathrm{th}}=\frac{78\,000}{750}$$

$$\boxed{N_{\mathrm{th}}=104\ \text{blocs}}$$

### Q3.3
#### Solution

Sur le DR4, on place les blocs de droite à gauche, dans l’orientation du bloc 001. Chaque bloc occupe 15 m le long de la bande et 50 m en profondeur. La première bande offre 510 m après retrait des deux voies latérales de 10 m. Le côté oblique retire 55 m par bande supplémentaire. Le décrochement à droite retire encore 180 m à la quatrième bande.

```text
Bande   Longueur disponible (m)    Blocs   Repères
-----   ------------------------   -----   ---------
1       530 − 2 × 10 = 510            34   001 à 034
2       510 − 55 = 455                30   035 à 064
3       510 − 2 × 55 = 400            26   065 à 090
4       510 − 3 × 55 − 180 = 165      11   091 à 101
```

Le nombre de blocs par bande est la partie entière de la longueur disponible en mètres divisée par 15. L’implantation donne **34 + 30 + 26 + 11, soit 101 blocs**.

### Q3.4
#### Solution

Le nombre de modules est le produit du nombre de blocs implantés par l’effectif d’un bloc.

$$N_{\mathrm{PV}}=101\times 117$$

$$\boxed{N_{\mathrm{PV}}=11\,817\ \text{panneaux}}$$

Ce total correspond exactement à la multiplicité du bloc « Module solaire » dans le DT2.

## Partie 4 — Comment assurer le non-renversement des portiques en cas de rafale de vent inattendue ?

### Q4.1
#### Solution

Les treize forces aérodynamiques de 1 kN chacune ont même direction et même sens. Leurs intensités s’ajoutent sur la poutre du portique.

$$F_p=13\,F_a$$

$$\boxed{F_p=13\ \mathrm{kN}}$$

### Q4.2
#### Solution

Le poteau intermédiaire reprend la moitié de la charge.

$$F_{am}=\frac{F_p}{2}$$

$$\boxed{F_{am}=6{,}5\ \mathrm{kN}}$$

L’effort est dirigé vers la droite et vers le bas. Dans le repère du schéma, les projections sont

$$F_t=F_{am}\cos 45^\circ$$

$$\boxed{F_t\approx +4{,}6\ \mathrm{kN}}$$

$$F_v=-F_{am}\sin 45^\circ$$

$$\boxed{F_v\approx -4{,}6\ \mathrm{kN}}$$

Les deux composantes ont la même intensité de 4,6 kN.

### Q4.3
#### Solution

**Par vent de face**, la composante verticale est descendante. Elle comprime le poteau et tend à l’enfoncer dans le sol.

**Par vent de dos**, l’effort normal au panneau change de sens. La composante verticale ascendante met le poteau en traction et tend à l’arracher.

### Q4.4
#### Solution

La force horizontale s’applique en $O$, à 1,5 m au-dessus du pied $E$. Elle tend à faire tourner le poteau dans le sens horaire, opposé au sens positif du schéma.

$$M_E=-F_t\,EO$$

$$M_E=-6{,}5\cos(45^\circ)\times 1{,}5\ \mathrm{kN\,m}$$

$$\boxed{M_E\approx -6{,}9\ \mathrm{kN\,m}}$$

Ce moment sollicite le poteau en **flexion** et tend à le **renverser** autour de son pied.

### Q4.5
#### Solution

L’ancrage sur **1,5 m dans le sol** permet de mobiliser les réactions du sol le long de la partie enterrée. Ces réactions s’opposent à l’enfoncement et à l’arrachement. Les efforts latéraux exercés à différentes profondeurs créent aussi un moment résistant au renversement.

## Partie 5 — Comment obtenir la vitesse du vent pour piloter le tracker ?

### Q5.1
#### Solution

La mise à l’horizontale des panneaux est commandée à 90 km/h. On convertit cette vitesse dans l’unité de l’axe horizontal du DR5.

$$v=\frac{90}{3{,}6}\ \mathrm{m/s}$$

$$v=25\ \mathrm{m/s}$$

La droite du DR5 passe par l’origine et atteint 10 V pour 50 m/s. À mi-échelle, on lit

$$\boxed{U_a=5\ \mathrm{V}}$$

### Q5.2
#### Solution

Les huit bits donnent 256 codes, de 0 à 255. Les tensions de 0 V et 10 V correspondent aux deux codes extrêmes. Un incrément du code représente donc

$$q=\frac{U_{\max}-U_{\min}}{2^8-1}$$

$$q=\frac{10}{255}\ \mathrm{V}$$

$$\boxed{q\approx 39{,}2\ \mathrm{mV}}$$

### Q5.3
#### Solution

La pente $k$ de la caractéristique vaut 0,2 V par m/s. Pour un écart de vitesse de 3 km/h, on calcule la variation de tension après conversion en m/s.

$$\Delta U=k\,\Delta v$$

$$\Delta U=\frac{10}{50}\times\frac{3}{3{,}6}\ \mathrm{V}$$

$$\Delta U\approx 166{,}7\ \mathrm{mV}$$

Cette variation dépasse quatre pas du convertisseur. Un pas représente environ 0,71 km/h. **La résolution du convertisseur est suffisante pour la tolérance de ±3 km/h**, sous réserve des autres erreurs de mesure.

### Q5.4
#### Solution

Le masque `255.255.255.0` réserve 24 bits au réseau et laisse 8 bits pour les hôtes. On retire l’adresse du réseau (dernier octet 0) et celle de diffusion (dernier octet 255).

$$N_{\text{hôtes}}=2^8-2$$

$$\boxed{N_{\text{hôtes}}=254}$$

### Q5.5
#### Solution

L’opération ET bit à bit entre chaque adresse et le masque conserve les trois premiers octets et annule le dernier.

```text
Équipement             Adresse IPv4      Adresse réseau
--------------------   ---------------   --------------
Station météo 1        192.168.200.201   192.168.200.0
Contrôleur principal   192.168.200.100   192.168.200.0
```

Les deux adresses d’hôte sont distinctes et appartiennent au **même sous-réseau `192.168.200.0/24`**. Les deux appareils peuvent communiquer directement sur le réseau local, sans passer par un routeur.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

### Q6.1
#### Solution

Le DT2 fournit les effectifs et les types de courant à reporter dans le DR6. Les modules reçoivent le rayonnement solaire.

```text
Composants                Nombre   Entrée   Sortie
-----------------------   ------   ------   ------
Modules photovoltaïques   11 817     —      DC
Onduleurs                      6   DC       AC
Transformateurs                3   AC       AC
```

L’onduleur transforme le **courant continu (DC)** des modules en **courant alternatif (AC)**. Le transformateur élève ensuite la tension alternative pour le raccordement au réseau.

### Q6.2
#### Solution

Le DT3 donne **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface exposée au rayonnement est celle de la grande face.

$$S=L\,\ell$$

$$S=1{,}559\times 1{,}046\ \mathrm{m^2}$$

$$\boxed{S\approx 1{,}63\ \mathrm{m^2}}$$

### Q6.3
#### Solution

Pour un éclairement énergétique $G$ de 1 000 W/m² et une température de cellule de 25 °C, on utilise la surface non arrondie.

$$P_{\mathrm{RP}}=G\,S$$

$$P_{\mathrm{RP}}=1\,000\times 1{,}630714\ \mathrm{W}$$

$$\boxed{P_{\mathrm{RP}}\approx 1\,631\ \mathrm{W}}$$

La puissance électrique nominale vaut 320 W. Le rendement est le rapport de la puissance électrique fournie à la puissance solaire reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\eta_{\mathrm{PV}}=\frac{320}{1\,630{,}714}$$

$$\boxed{\eta_{\mathrm{PV}}\approx 19{,}6\,\%}$$

### Q6.4
#### Solution

- **Figure 1, montage en série.** La borne négative d’un module rejoint la borne positive du suivant. Les deux modules sont traversés par le même courant.
- **Figure 2, montage en parallèle ou en dérivation.** Les bornes de même signe sont reliées entre elles. La tension est commune aux modules.

### Q6.5
#### Solution

Les tensions des treize modules en série s’ajoutent dans chaque chaîne. Les neuf chaînes en parallèle ont cette même tension et leurs courants s’ajoutent dans le bloc de jonctions.

$$U_{\mathrm{bloc}}=13\,U_{\mathrm{module}}$$

$$U_{\mathrm{bloc}}=13\times 54{,}7\ \mathrm{V}$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\ \mathrm{V}}$$

$$I_{\mathrm{bloc}}=9\,I_{\mathrm{module}}$$

$$I_{\mathrm{bloc}}=9\times 5{,}86\ \mathrm{A}$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\ \mathrm{A}}$$

### Q6.6
#### Solution

La division euclidienne du nombre de blocs par le nombre d’onduleurs donne

$$101=6\times 16+5$$

Sur le DR7, on affecte un bloc supplémentaire à cinq des six onduleurs. On obtient **cinq onduleurs de 17 blocs et un de 16 blocs**. L’écart minimal de charge est d’un bloc.

```text
Onduleur    1    2    3    4    5    6
Blocs      17   17   17   17   17   16
```

### Q6.7
#### Solution

Sur les onduleurs les plus chargés, les dix-sept blocs sont en parallèle. La tension reste de 711,1 V et le courant d’entrée vaut

$$I_{\max}=17\,I_{\mathrm{bloc}}$$

$$I_{\max}=17\times 52{,}74\ \mathrm{A}$$

$$\boxed{I_{\max}=896{,}58\ \mathrm{A}}$$

La puissance continue à accepter en entrée est

$$P_{\text{entrée}}=U_{\mathrm{bloc}}\,I_{\max}$$

$$P_{\text{entrée}}=711{,}1\times 896{,}58\ \mathrm{W}$$

$$\boxed{P_{\text{entrée}}\approx 638\ \mathrm{kW}}$$

On choisit un onduleur de **puissance nominale supérieure à 638 kW** dans le modèle de l’étude, capable d’accepter environ **897 A**. La tension de fonctionnement est bien dans la plage de 500 à 820 V du DT2.

## Enseignement spécifique SIN — Système de contrôle des trackers solaires

Dans l’enseignement spécifique « Systèmes d’information et numérique » (SIN), la mesure d’inclinaison sert à la fois au pilotage local du tracker et à la supervision à distance.

## Partie A — Comment acquérir l’inclinaison des panneaux ?

### QA.1
#### Solution

Dans le contrôleur local (*Tracker Controller*), le DTS2 associe chaque fonction de la chaîne d’information à un composant.

- **Acquérir** revient à mesurer une composante de l’accélération liée à l’inclinaison grâce à l’**inclinomètre**.
- **Traiter** est le rôle du **microcontrôleur**, qui calcule l’angle et le compare à la consigne.
- **Communiquer** avec le contrôleur principal est le rôle de l’**adaptateur ZigBee**.

### QA.2
#### Solution

1. L’inclinaison du panneau à l’entrée de l’inclinomètre est une **grandeur physique**.
2. La liaison radio ZigBee véhicule une **information numérique sans fil**.
3. Le bus I²C entre l’inclinomètre et le microcontrôleur véhicule une **information numérique filaire**.
4. La liaison série entre le microcontrôleur et l’adaptateur ZigBee véhicule une **information numérique filaire**.

### QA.3
#### Solution

Sur le DRS1, deux périodes de l’horloge SCL occupent un carreau de 20 µs. La période et la fréquence sont donc

$$T_{\mathrm{SCL}}=\frac{20\ \mathrm{\mu s}}{2}$$

$$\boxed{T_{\mathrm{SCL}}=10\ \mathrm{\mu s}}$$

$$f_{\mathrm{SCL}}=\frac{1}{T_{\mathrm{SCL}}}$$

$$\boxed{f_{\mathrm{SCL}}=100\ \mathrm{kHz}}$$

Un bit est transmis à chaque période d’horloge. Le débit binaire brut est de **100 kbit/s**, soit le **mode standard** du bus I²C d’après le DTS3.

### QA.4
#### Solution

Deux zones sont à entourer sur le DRS1.

- **START** au premier front descendant de SDA, vers le deuxième carreau depuis la gauche, alors que SCL est encore à l’état haut.
- **Premier ACK** au neuvième niveau haut de SCL après le départ, juste à droite de l’axe vertical central. SDA est maintenue à 0 après les sept bits d’adresse et le bit de direction.

### QA.5
#### Solution

On relève SDA pendant les sept premiers états hauts de SCL après START, poids fort en premier.

```text
Cycle    1    2    3    4    5    6    7     8     9
SDA      0    0    1    1    1    0    1     0     0
Champ   A6   A5   A4   A3   A2   A1   A0   R/W   ACK
```

L’adresse sur sept bits est **`001 1101`**. Avec un zéro ajouté à gauche pour la conversion, `0001 1101` donne **`0x1D`**. Le huitième bit indique ici une écriture et le neuvième confirme l’acquittement.

## Partie B — Comment déterminer l’angle d’inclinaison des panneaux ?

### QB.1
#### Solution

Le DTS4 place les mesures des axes X, Y puis Z dans la réponse. Après l’indication de lecture `R1D`, les deux premiers octets de données concernent X.

- Le registre `OUT_X_MSB` contient l’octet de poids fort **`0x1E`**.
- Le registre `OUT_X_LSB` contient l’octet de poids faible **`0xC0`**.

### QB.2
#### Solution

Les deux octets donnent, dans l’ordre, `0001 1110` et `1100 0000`. Le DTS4 indique que les deux derniers bits sont inutilisés. On les retire à droite du mot de seize bits. Les **quatorze bits utiles** de D13 à D0 sont donc

```text
0001 1110 1100 00
```

### QB.3
#### Solution

Le bit de signe est nul. L’octet fort `0x1E` vaut 30 et l’octet faible `0xC0` vaut 192. Le premier a un poids de 256 dans le mot brut. Retirer les deux zéros de droite revient à diviser ce mot par quatre.

$$N_X=\frac{30\times 256+192}{2^2}$$

$$N_X=1\,968$$

Le pas de mesure du capteur vaut $0{,}00025\,g$ par unité de code.

$$a_X=N_X\times 0{,}00025\,g$$

$$\boxed{a_X=0{,}492\,g}$$

L’accélération est donc bien voisine de **0,49 g**.

### QB.4
#### Solution

Pour un panneau immobile, le rapport $a_X/g$ est le sinus de l’angle recherché. Le DTS4 donne

$$\theta_X=\arcsin\left(\frac{a_X}{g}\right)$$

$$\theta_X=\arcsin(0{,}492)$$

$$\boxed{\theta_X\approx 29{,}47^\circ}$$

L’inclinaison vaut donc **+29,5° au dixième de degré**.

## Partie C — Comment piloter l’inclinaison des panneaux ?

### QC.1
#### Solution

La courbe de septembre présente sept phases successives.

1. **Position nocturne** à l’horizontale, angle nul.
2. **Backtracking du matin** avec une inclinaison progressive vers l’est pour éviter l’ombre.
3. **Inclinaison extrême** au palier de −45°.
4. **Suivi du Soleil** avec augmentation de l’angle et passage par zéro.
5. **Inclinaison extrême** au palier de +45°.
6. **Backtracking du soir** avec diminution de l’inclinaison pour éviter l’ombre.
7. **Position nocturne** à l’horizontale, angle nul.

### QC.2
#### Solution

D’après les DTS1 et DTS2, les **panneaux photovoltaïques** alimentent le contrôleur local. Son convertisseur fournit 24 V au pont en H, qui alimente le motoréducteur. Il n’y a pas de batterie sur cette chaîne.

Il faut donc **achever le retour à l’horizontale avant la nuit**, tant que la puissance photovoltaïque disponible suffit à faire tourner le moteur.

### QC.3
#### Solution

Les deux angles peuvent être négatifs ou positifs et comportent des dixièmes de degré. Pour les exprimer directement en degrés entre −60,0° et +60,0°, on retient le type **FLOTTANT**.

```text
ConsigneInclinaison et MesureInclinaison de type FLOTTANT
```

Ces deux variables sont appelées `Consigne` et `Mesure` dans le corps de l’algorithme.

### QC.4
#### Solution

On pose $e=\text{Consigne}-\text{Mesure}$. Tourner vers l’ouest augmente l’angle et tourner vers l’est le diminue. Le test de la deuxième boucle est donc **`(Consigne - Mesure) < -0.5`**. L’algorithme complété du DRS2 s’écrit

```text
VARIABLES
    Consigne et Mesure de type FLOTTANT
DÉBUT
    Consigne ← Inclinaison(p1, p2, p3, p4, p5)
    Mesure ← MesureInclinaison()
    TANT QUE (Consigne - Mesure) > 0.5 FAIRE
        Moteur(Ouest)
        Mesure ← MesureInclinaison()
    FIN TANT QUE
    TANT QUE (Consigne - Mesure) < -0.5 FAIRE
        Moteur(Est)
        Mesure ← MesureInclinaison()
    FIN TANT QUE
    Moteur(Arrêt)
FIN
```

La mesure est actualisée à chaque rotation. La zone d’arrêt comprend les deux seuils de −0,5° et +0,5°.

### QC.5
#### Solution

Pour chaque cas du DRS2, l’écart est la consigne diminuée de la mesure.

```text
Cas   Consigne   Mesure   Écart   Commande
---   --------   ------   -----   -------------
1         +26°   +24,7°   +1,3°   Moteur(Ouest)
2         +26°   +25,5°   +0,5°   Moteur(Arrêt)
3         +26°   +25,8°   +0,2°   Moteur(Arrêt)
4         +24°   +25,8°   −1,8°   Moteur(Est)
```

Les quatre commandes sont donc **Ouest, arrêt, arrêt, Est**. Le deuxième cas donne l’arrêt puisque la rotation exige un écart strictement supérieur à 0,5° en valeur absolue.

## Partie D — Comment les informations du site de production sont-elles accessibles par le PC de supervision de l’exploitant ?

### QD.1
#### Solution

**A et B sont des routeurs.** A relie le réseau local Ethernet de l’exploitant à Internet. B relie le réseau local du site de production à Internet. Chacun sert de passerelle entre son réseau local (LAN) et le réseau étendu (WAN) en acheminant les paquets selon leur adresse IP de destination.

### QD.2
#### Solution

D’après l’échelle du DTS6, le contrôleur local le plus éloigné se trouve à environ **460 m** du contrôleur principal. Les liaisons directes en étoile du DTS5 sont insuffisantes pour atteindre cette distance, avec 10 m en Bluetooth et jusqu’à 300 m en Wi-Fi.

La portée d’une liaison ZigBee est aussi de 300 m, mais les contrôleurs voisins sont espacés d’environ 100 m ou moins sur les trajets possibles. **Le maillage ZigBee permet de relayer la mesure de proche en proche** jusqu’au contrôleur principal, sans ajouter de répéteur dédié.

### QD.3
#### Solution

Dans le découpage du DTS7, les 22 premiers octets comprennent le préambule et l’en-tête Ethernet. L’en-tête IPv4 de 20 octets débute par `45 00`. Ses huit derniers octets contiennent les deux adresses.

- L’adresse source `C0 A8 C8 14` correspond au serveur SCADA, d’adresse `192.168.200.20`.
- **L’adresse de destination est `C0 A8 C8 64`, soit `192.168.200.100`** en notation décimale pointée. Le destinataire est le contrôleur principal.

On convertit chaque octet séparément. Le dernier octet `64` en hexadécimal vaut $6\times 16+4$ en base dix, soit 100.

## Partie E — Conclusion de l’étude

### QE.1
#### Solution

La mesure d’inclinaison parcourt les équipements suivants, dans le sens de sa remontée vers l’exploitant.

1. **Inclinomètre** → bus I²C → **microcontrôleur du Tracker Controller**, qui détermine l’angle.
2. Microcontrôleur → liaison série → **adaptateur ZigBee** → réseau radio maillé → **Main Controller**.
3. Main Controller → réseau local Ethernet → **serveur SCADA**, qui interroge les équipements et centralise les mesures.
4. Serveur SCADA → **routeur B** du site → Internet → **routeur A** de l’exploitant → réseau local → **PC de supervision**.

## Bilan

Les **101 blocs de 117 panneaux** totalisent 11 817 modules. À 9 h, le réglage à **−20°** évite l’ombrage de la rangée voisine. Les cinq onduleurs les plus chargés reçoivent chacun environ **897 A sous 711 V**, soit **638 kW**. Sur vingt ans, le gain atteint **940 000 €** avec la production moyenne de 5 680 MWh/an et **1 000 000 €** avec la valeur arrondie de 5 700 MWh/an.

La mesure de **0,492 g** correspond à une inclinaison de **29,5°**. Le contrôleur local corrige l’orientation dès que l’écart dépasse **0,5°** en valeur absolue. Le réseau ZigBee puis le serveur SCADA rendent cette mesure disponible au poste de supervision.
