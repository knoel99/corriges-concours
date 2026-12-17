# Bac technologique STI2D — 2I2D SIN, Mayotte 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6dcfee1118d2d9f9e12b49a225621c79a11fa808#diff-7c8ce12c7ef7cd443e63b45277a573f0128261f5b8555c25163a06b015681a57) |

## Présentation du sujet

L’épreuve de 2I2D dure 4 h. Elle étudie la centrale photovoltaïque de Porette de Nérone en Corse. La partie commune (12 points, durée indicative de 2 h 30) comprend les parties obligatoires 1, 2, 3 et 6, ainsi qu’une partie au choix entre 4 et 5. Les deux options sont corrigées ci-dessous. Les cinq parties de l’enseignement spécifique SIN (8 points, durée indicative de 1 h 30) suivent l’acquisition de l’inclinaison, le pilotage des trackers et la transmission des mesures.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

### Q1.1

#### Solution

Le DT1 indique trois critères favorables au site. **Le climat méditerranéen de la Corse offre un fort ensoleillement. Le terrain est en zone de plaine, compatible avec le critère de pente inférieure à 6°. Le site se trouve dans le périmètre de 5 km d’un poste source**, ce qui limite la longueur du raccordement au réseau.

### Q1.2

#### Solution

La tep est une unité d’énergie de référence. Elle exprime sur une même base des productions de sources différentes, comme l’électricité photovoltaïque et l’énergie des carburants.

$$E_{\mathrm{tep}} = \frac{E_{\mathrm{annuelle}}}{11{,}63\ \mathrm{MWh/tep}}$$

Pour la production annoncée d’environ $5\,700\ \mathrm{MWh}$ par an, on obtient **environ 490 tep par an**.

### Q1.3

#### Solution

Avec la productivité maximale annuelle $p$ et la surface $S$ du site, l’énergie annuelle maximale est donnée par la relation suivante.

$$E_{\mathrm{bio}} = S p$$

$$E_{\mathrm{bio}} = 7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{bio}} = 58{,}5\ \mathrm{tep/an}}$$

### Q1.4

#### Solution

On divise l’énergie annuelle produite par la consommation annuelle moyenne par habitant $e_{\mathrm{hab}}$.

$$N = \frac{E_{\mathrm{annuelle}}}{e_{\mathrm{hab}}}$$

$$N = \frac{5\,700\,000}{2\,300}$$

La centrale fournit l’équivalent de la consommation annuelle d’**environ 2 480 habitants**. Ce nombre dépasse les 1 957 habitants d’Aléria d’environ 520.

### Q1.5

#### Solution

La recette annuelle est le produit de la production moyenne $E_{\mathrm{an}}$ par le prix de rachat $p$.

$$R_{\mathrm{an}} = p E_{\mathrm{an}}$$

$$R_{\mathrm{an}} = 0{,}15\times 5\,680\,000\ \text{€}$$

Les dépenses récurrentes et les recettes sont multipliées par 20. Le DR1 se complète avec les montants suivants.

| Poste | Investissement | Dépenses annuelles | Dépenses sur 20 ans | Recettes annuelles | Recettes sur 20 ans |
|---|---:|---:|---:|---:|---:|
| Construction de la centrale | 11 800 000 € | — | — | — | — |
| Compensation financière | 110 000 € | — | — | — | — |
| Enfouissement de la ligne | 390 000 € | — | — | — | — |
| Taxe locale | — | 106 500 € | 2 130 000 € | — | — |
| Maintenance | — | 83 500 € | 1 670 000 € | — | — |
| Rachat EDF | — | — | — | 852 000 € | 17 040 000 € |
| **Total** | **12 300 000 €** | **190 000 €** | **3 800 000 €** | **852 000 €** | **17 040 000 €** |

### Q1.6

#### Solution

Le gain sur vingt ans retranche l’investissement initial $I_0$ et les dépenses récurrentes $D_{20}$ des recettes $R_{20}$.

$$G_{20} = R_{20}-D_{20}-I_0$$

$$G_{20} = (17\,040\,000-3\,800\,000-12\,300\,000)\ \text{€}$$

Le **gain est de 940 000 €**. Avec un excédent annuel constant, le temps de retour simple vaut

$$t_{\mathrm{r}} = \frac{I_0}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

L’excédent annuel est de 662 000 €.

$$\boxed{t_{\mathrm{r}} \simeq 18{,}6\ \text{ans}}$$

**La centrale est rentable selon le bilan du DR1. L’investissement est récupéré avant la fin des vingt ans.**

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

### Q2.1

#### Solution

Sur le DR2, tracer à la règle **la droite qui joint le repère solaire « 9 h » au point A**, bord supérieur du panneau 1. Prolonger le rayon au-delà de A vers le panneau 2, dans le sens est vers ouest.

### Q2.2

#### Solution

Appelons $I$ le point où le rayon prolongé rencontre le panneau 2. **Hachurer la partie allant de $I$ au bord inférieur du panneau 2**, à droite sur la coupe. La partie comprise entre le bord supérieur et $I$ est éclairée.

À largeur identique, le rapport des aires se lit comme un rapport des longueurs sur la coupe.

$$\frac{S_{\mathrm{ecl}}}{S_{\mathrm{tot}}} = \frac{L_{\mathrm{ecl}}}{L_{\mathrm{tot}}}$$

**Environ 40 % de la surface du panneau 2 est éclairée**. Près de 60 % est donc ombragée à 9 h, ce qui réduit la production.

### Q2.3

#### Solution

Relier le **bord inférieur du panneau 2** à A et prolonger la droite au-delà de A jusqu’à la courbe des positions du Soleil. Elle coupe cette courbe près du repère **10 h**. L’ombre disparaît donc **vers 10 h** pour cette inclinaison de 45°.

### Q2.4

#### Solution

Sur le DR3, pour chaque inclinaison testée, joindre le repère « 9 h » au bord supérieur du panneau 1 et prolonger vers le panneau 2, réglé au même angle. Le tracé limite rase le bord inférieur du panneau 2 à la précision du dessin. **On retient une inclinaison de $-20^\circ$ vers l’est à 9 h.**

### Q2.5

#### Solution

Le **backtracking** réduit l’inclinaison pour éviter l’ombre sur la rangée voisine **du début de la matinée jusqu’à 10 h environ** (Q2.3). Sur la journée de septembre représentée page 24, il commence vers 8 h.

Sur le DR3, tracer la perpendiculaire au panneau 1 incliné à $-45^\circ$ en son bord supérieur (point A du DR2). Elle coupe la trajectoire du Soleil vers 11 h. Les panneaux restent donc **en butée à $-45^\circ$ entre 10 h et 11 h environ**. Le **tracking**, qui maintient les panneaux perpendiculaires aux rayons du Soleil, commence **vers 11 h et se poursuit jusqu’à la fin de la matinée**.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

### Q3.1

#### Solution

Les 9 lignes comptent chacune 13 panneaux.

$$N_{\mathrm{bloc}} = n_{\mathrm{lignes}} n_{\mathrm{panneaux/ligne}}$$

**Un bloc contient $9\times 13$, soit 117 panneaux.**

### Q3.2

#### Solution

La surface d’un bloc est le produit de ses dimensions au sol.

$$S_{\mathrm{bloc}} = 15\ \mathrm{m}\times 50\ \mathrm{m}$$

$$\boxed{S_{\mathrm{bloc}} = 750\ \mathrm{m^2}}$$

Le nombre théorique de blocs se calcule par le rapport des surfaces.

$$N_{\mathrm{th}} = \frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

**La limite théorique est de 104 blocs**, obtenue en divisant $78\,000\ \mathrm{m^2}$ par $750\ \mathrm{m^2}$.

### Q3.3

#### Solution

Sur le DR4, placer les blocs suivant l’orientation du bloc 001, en partant du bord droit intérieur de chaque bande. Chaque bloc occupe 15 m dans la longueur de la bande. La longueur intérieure de référence est de 510 m, après retrait de 10 m de circulation à chaque extrémité des 530 m. Le bord gauche oblique retire 55 m de longueur utile par bande successive. On utilise le côté le plus étroit de chaque bande. La dernière comporte aussi le retrait de 180 m à droite.

| Bande | Calcul de longueur utilisable | Longueur utilisable | Nombre entier de blocs |
|---|---:|---:|---:|
| 1 | $530-2\times 10$ | 510 m | 34 |
| 2 | $510-55$ | 455 m | 30 |
| 3 | $510-2\times 55$ | 400 m | 26 |
| 4 | $510-3\times 55-180$ | 165 m | 11 |

**L’implantation de 34, 30, 26 et 11 blocs donne bien 101 blocs.**

### Q3.4

#### Solution

$$N_{\mathrm{total}} = N_{\mathrm{blocs}} N_{\mathrm{bloc}}$$

$$N_{\mathrm{total}} = 101\times 117$$

**Les 11 817 panneaux calculés concordent avec le nombre de modules solaires indiqué au DT2.**

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

### Q4.1

#### Solution

Les 13 efforts aérodynamiques ont la même direction et le même sens.

$$F_p = 13 F_a$$

Chaque panneau reçoit une force de $1\ \mathrm{kN}$. **Le portique reprend donc 13 kN.**

### Q4.2

#### Solution

Le poteau intermédiaire reprend la moitié de la charge du portique.

$$F_{am} = \frac{F_p}{2}$$

$$\boxed{F_{am} = 6{,}5\ \mathrm{kN}}$$

La force est inclinée de $45^\circ$. Ses composantes ont les intensités suivantes.

$$F_t = F_{am}\cos(45^\circ)$$

$$F_v = F_{am}\sin(45^\circ)$$

**Chaque composante vaut environ 4,60 kN.** Sur le dessin, $\vec F_t$ est orientée vers $+x$ et $\vec F_v$ vers le bas.

### Q4.3

#### Solution

Face aux panneaux, $\vec F_v$ est dirigée vers le bas. **Elle comprime le poteau et tend à l’enfoncer.** Pour un vent d’arrière, la force normale change de sens. **La composante verticale est alors dirigée vers le haut et tend à arracher le poteau.**

### Q4.4

#### Solution

Le bras de levier de la composante horizontale vaut $OE$, soit $1{,}5\ \mathrm m$. Cette force tend à faire tourner le poteau dans le sens horaire, donc le moment est négatif avec la convention du sujet.

$$M_{F_t/E,z} = -OE\,F_t$$

$$M_{F_t/E,z} \simeq -6{,}9\ \mathrm{kN\,m}$$

**Le moment a une intensité d’environ 6,9 kN·m et tend à faire basculer le poteau vers la droite.** Le sol autour de la partie enterrée s’oppose à cette rotation.

### Q4.5

#### Solution

L’enfouissement sur 1,5 m permet de mobiliser des réactions du sol le long du poteau. **L’ancrage s’oppose au déplacement horizontal, au basculement sous le moment de flexion et à l’arrachement lorsque le vent agit par l’arrière.**

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

### Q5.1

#### Solution

$$v_{\mathrm{seuil}} = \frac{90}{3{,}6}\ \mathrm{m\,s^{-1}}$$

À $25\ \mathrm{m\,s^{-1}}$, la caractéristique du DR5 donne **une tension de 5,0 V**.

### Q5.2

#### Solution

Le CAN possède $2^8$ codes de 0 à 255. D’après les correspondances des codes extrêmes, le pas vaut

$$q = \frac{U_{\max}-U_{\min}}{2^8-1}$$

$$q = \frac{10}{255}\ \mathrm V$$

**Une augmentation d’une unité du mot binaire correspond à environ 39,2 mV.**

### Q5.3

#### Solution

La droite du DR5 relie $0\ \mathrm V$ à $0\ \mathrm{m\,s^{-1}}$ et $10\ \mathrm V$ à $50\ \mathrm{m\,s^{-1}}$. Un pas de tension $q$ correspond à un pas de vitesse

$$\Delta v = \frac{50\ \mathrm{m\,s^{-1}}}{10\ \mathrm V}\,q$$

$$\Delta v \simeq 0{,}196\ \mathrm{m\,s^{-1}}$$

**Un pas représente environ 0,71 km/h**, inférieur à 3 km/h. La résolution du CAN est donc suffisante pour la précision exigée.

### Q5.4

#### Solution

Le masque `255.255.255.0` laisse 8 bits pour la partie hôte. On retire les valeurs réservées à l’adresse de réseau et à l’adresse de diffusion.

$$N_{\mathrm{hotes}} = 2^8-2$$

**Le réseau peut adresser 254 hôtes.**

### Q5.5

#### Solution

Le ET logique de chaque adresse avec le masque donne la même adresse de réseau **`192.168.200.0`**. Les identifiants d’hôte 201 et 100 sont distincts et utilisables. **Les deux équipements appartiennent au même sous-réseau et peuvent communiquer directement sur le LAN.**

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

### Q6.1

#### Solution

Les effectifs proviennent du DT2. La conversion continu–alternatif a lieu à l’onduleur, puis le transformateur élève la tension alternative.

| Élément du DR6 | Nombre | Courant en entrée électrique | Courant en sortie |
|---|---:|:---:|:---:|
| Modules photovoltaïques | **11 817** | — | **DC** |
| Onduleurs | **6** | **DC** | **AC** |
| Transformateurs | **3** | **AC** | **AC** |

### Q6.2

#### Solution

Le DT3 indique **1 559 mm par 1 046 mm**, avec une épaisseur de **46 mm**. La surface de la face du module se calcule à partir de sa longueur et de sa largeur.

$$S = L l$$

$$S = 1{,}559\ \mathrm m\times 1{,}046\ \mathrm m$$

$$\boxed{S \simeq 1{,}631\ \mathrm{m^2}}$$

### Q6.3

#### Solution

Pour l’éclairement énergétique surfacique $G$ de $1\,000\ \mathrm{W\,m^{-2}}$, la puissance reçue est

$$P_{\mathrm{RP}} = G S$$

$$\boxed{P_{\mathrm{RP}} \simeq 1\,631\ \mathrm W}$$

Le rapport entre la puissance électrique nominale et la puissance reçue donne le rendement.

$$\eta_{\mathrm{PV}} = \frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

Pour $P_{\mathrm{nom}}$ de 320 W, **le rendement est d’environ 19,6 %**, ce qui concorde avec le DT3.

### Q6.4

#### Solution

Dans la **figure 1, les modules sont en série**. Le pôle négatif de l’un est relié au pôle positif de l’autre. Dans la **figure 2, ils sont en parallèle**. Les deux pôles positifs sont reliés ensemble, de même que les deux pôles négatifs.

### Q6.5

#### Solution

Les tensions s’additionnent dans les 13 modules en série. Les courants des 9 chaînes parallèles s’additionnent à la sortie du bloc.

$$U_{\mathrm{bloc}} = 13 V_{\mathrm{pm}}$$

$$I_{\mathrm{bloc}} = 9 I_{\mathrm{pm}}$$

$$\boxed{U_{\mathrm{bloc}} = 711{,}1\ \mathrm V}$$

$$\boxed{I_{\mathrm{bloc}} = 52{,}74\ \mathrm A}$$

### Q6.6

#### Solution

La division euclidienne donne

$$101 = 6\times 16+5$$

**On relie 17 blocs à chacun de cinq onduleurs et 16 blocs au sixième.** Sur le DR7, on peut inscrire 17 pour les onduleurs 1 à 5 et 16 pour l’onduleur 6.

### Q6.7

#### Solution

Les 17 blocs sont en parallèle à l’entrée de chacun des onduleurs les plus chargés. La tension reste de 711,1 V, dans la plage de 500 à 820 V du DT2.

$$I_{\mathrm{entree,max}} = 17 I_{\mathrm{bloc}}$$

$$\boxed{I_{\mathrm{entree,max}} = 896{,}58\ \mathrm A}$$

La puissance électrique continue correspondante vaut

$$P_{\mathrm{entree,max}} = U_{\mathrm{bloc}} I_{\mathrm{entree,max}}$$

$$\boxed{P_{\mathrm{entree,max}} \simeq 638\ \mathrm{kW}}$$

**Il faut donc un onduleur dimensionné pour environ 640 kW côté continu**, capable de recevoir environ 897 A à cette tension. La puissance nominale de sortie s’obtient en tenant compte du rendement de l’onduleur.

## Enseignement spécifique SIN — Système de contrôle des trackers solaires

## Partie A — Comment acquérir l’inclinaison des panneaux ?

### QA.1

#### Solution

Dans la chaîne de mesure de l’inclinaison du DTS2, **l’inclinomètre acquiert** la grandeur, **le microcontrôleur traite** la mesure et **l’adaptateur ZigBee communique** les informations par radio. L’horloge temps réel fournit la date et l’heure au microcontrôleur.

### QA.2

#### Solution

| Point du DTS2 | Nature de l’information |
|---|---|
| 1 | **Grandeur physique**, inclinaison du panneau |
| 2 | **Information numérique sans fil**, liaison ZigBee |
| 3 | **Information numérique filaire**, liaison I2C |
| 4 | **Information numérique filaire**, liaison série avec l’adaptateur ZigBee |

### QA.3

#### Solution

Deux périodes de SCL occupent environ un carreau sur le DRS1, à $20\ \mathrm{\mu s}$ par carreau.

$$T_{\mathrm{SCL}} \simeq 10\ \mathrm{\mu s}$$

$$f_{\mathrm{SCL}} = \frac{1}{T_{\mathrm{SCL}}}$$

**La fréquence est d’environ 100 kHz**, d’où une cadence nominale de **100 kbit/s** avec un bit par période, soit le **Standard-mode** du DTS3.

### QA.4

#### Solution

- **START.** Entourer le premier front descendant de SDA alors que SCL est encore à l’état haut, à environ deux carreaux du bord gauche du quadrillage.
- **Premier ACK.** Après les sept bits d’adresse et le bit de direction, entourer l’état bas de SDA pendant le **neuvième créneau haut** de SCL qui suit START, vers 6,75 carreaux depuis le bord gauche.

### QA.5

#### Solution

Sur le DRS1, les niveaux de SDA pendant les sept premiers créneaux hauts de SCL après START sont `0 0 1 1 1 0 1`, lus du poids fort au poids faible. Le huitième bit indique la direction de l’échange.

$$\boxed{\mathrm{adresse} = (0011101)_2}$$

En complétant à gauche pour former les groupes $0001$ et $1101$, on lit **l’adresse hexadécimale 0x1D**.

## Partie B — Comment déterminer l’angle d’inclinaison des panneaux ?

### QB.1

#### Solution

D’après le DTS4, les deux premiers octets de données, après l’adresse de lecture, donnent la mesure sur l’axe X. Dans la trame de la page 23, on lit **OUT_X_MSB = 0x1E** et **OUT_X_LSB = 0xC0**.

### QB.2

#### Solution

Les deux octets assemblés dans l’ordre MSB puis LSB donnent `0001 1110 1100 0000`. Les deux derniers zéros sont les bits inutilisés du registre. **Les 14 bits utiles sont `00011110110000`.**

### QB.3

#### Solution

Le mot utile commence par 0. Sa valeur est positive et vaut **1 968** en décimal. Avec le pas $q_a$ de $0{,}00025\,g$ par unité, on obtient

$$a_X = 1\,968\,q_a$$

$$\boxed{a_X = 0{,}492\,g}$$

L’accélération est bien **proche de $0{,}49\,g$**.

### QB.4

#### Solution

Pour utiliser la formule du DTS4, l’accélération est exprimée en unités de $g$.

$$\theta_X = \arcsin\!\left(\frac{a_X}{g}\right)$$

Avec $a_X/g$ de 0,492 et un calcul en degrés, on trouve

$$\boxed{\theta_X \simeq +29{,}5^\circ}$$

## Partie C — Comment piloter l’inclinaison des panneaux ?

### QC.1

#### Solution

| Repère sur la courbe | Étape |
|---|---|
| 1 | **Position nocturne**, panneaux horizontaux |
| 2 | **Backtracking** du matin |
| 3 | **Inclinaison extrême** vers l’est, $-45^\circ$ |
| 4 | **Suivi** du Soleil |
| 5 | **Inclinaison extrême** vers l’ouest, $+45^\circ$ |
| 6 | **Backtracking** de fin de journée |
| 7 | **Position nocturne**, panneaux horizontaux |

### QC.2

#### Solution

**Les panneaux photovoltaïques fournissent l’électricité du motoréducteur.** Le convertisseur du Tracker Controller alimente le pont en H sous 24 V et ce pont alimente le moteur. Il faut **commander la position nocturne tant que l’ensoleillement fournit encore assez d’énergie**, avant la tombée de la nuit.

### QC.3

#### Solution

**Consigne et Mesure sont de type FLOTTANT.** Exprimées en degrés, elles peuvent être négatives et comporter une décimale, par exemple $-12{,}3^\circ$.

### QC.4

#### Solution

L’ouest correspond à une augmentation de l’angle et l’est à une diminution. La seconde boucle doit donc commander la rotation vers l’est quand **`(Consigne - Mesure) < -0.5`**.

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

### QC.5

#### Solution

| Consigne | Mesure | Consigne − Mesure | Commande |
|---:|---:|---:|---|
| $+26^\circ$ | $+24{,}7^\circ$ | $+1{,}3^\circ$ | **Moteur(Ouest)** |
| $+26^\circ$ | $+25{,}5^\circ$ | $+0{,}5^\circ$ | **Moteur(Arrêt)** |
| $+26^\circ$ | $+25{,}8^\circ$ | $+0{,}2^\circ$ | **Moteur(Arrêt)** |
| $+24^\circ$ | $+25{,}8^\circ$ | $-1{,}8^\circ$ | **Moteur(Est)** |

L’écart de $+0{,}5^\circ$ appartient à la zone d’arrêt, puisque le test de rotation est strict.

## Partie D — Comment les informations du site de production sont-elles accessibles par le PC de supervision de l’exploitant ?

### QD.1

#### Solution

**A est le routeur de l’exploitant et B le routeur du site de production.** Chacun relie son LAN Ethernet au WAN et achemine les paquets IP entre ces réseaux.

### QD.2

#### Solution

Le DTS6 situe les trackers les plus éloignés à **environ 470 m** du Main Controller d’après l’échelle du plan. La portée de 10 m du Bluetooth du DTS5 est insuffisante. Le Wi-Fi en étoile y est donné pour une portée maximale de 300 m et une consommation de 0,2 W. **ZigBee permet de relayer les messages entre trackers en réseau maillé**, avec une portée de 300 m par liaison selon le tableau et une consommation de 90 µW. Sur le DTS6, le Tracker Controller de la colonne centrale situé à hauteur du Main Controller peut servir de relais. Il se trouve à environ 260 m de ce dernier et à moins de 220 m des trackers de la colonne la plus à droite. Le débit de ZigBee, de 20 à 250 kbit/s, convient à l’échange de mesures et de consignes.

### QD.3

#### Solution

Le préambule et le SFD sont inclus dans les 22 octets de l’en-tête Ethernet du DTS7. L’en-tête IPv4 débute donc au 23ᵉ octet, par `45`. Ses quatre derniers octets, de rangs 39 à 42 dans la trame, donnent l’adresse IP destinataire.

**En hexadécimal, l’adresse est `C0 A8 C8 64`. En notation décimale pointée, elle est `192.168.200.100`.**

## Partie E — Conclusion de l’étude

### QE.1

#### Solution

**L’inclinomètre transmet la mesure par bus I2C au microcontrôleur du Tracker Controller.** Celui-ci la transmet par liaison série à l’adaptateur ZigBee, puis par radio au **Main Controller**. Le **serveur SCADA** récupère cette mesure sur le LAN Ethernet du site. Du serveur, la mesure rejoint le **routeur B**, traverse Internet et passe par le **routeur A** jusqu’au **PC de supervision de l’exploitant**.

## Bilan

Le bilan du site donne un investissement récupéré en environ 18,6 ans. L’écartement des rangées et le backtracking limitent l’ombrage. La production des panneaux est collectée en courant continu avant l’injection en courant alternatif. Le contrôle des trackers associe la mesure numérique de l’inclinaison, la commande du motoréducteur dans les deux sens et la supervision à distance via le Main Controller et le serveur SCADA.
