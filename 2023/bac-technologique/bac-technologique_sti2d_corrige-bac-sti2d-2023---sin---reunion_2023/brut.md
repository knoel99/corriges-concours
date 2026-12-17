# Bac technologique STI2D — SIN — Le Trambus du Pays Basque · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c964e6ea51891c8d243d529a30c3de7e47657263#diff-830717419c96b0687f553435524d5e37f501ae3c7320da70268ad62745e42650) |

## Présentation du sujet

Le Trambus relie Bayonne, Anglet et Biarritz par deux lignes de bus électriques. La partie commune (2 h 30, 12 points) étudie les déplacements, l’empreinte carbone, le coût du service, la recharge aux terminus, la stabilité de la borne et le réseau embarqué. La partie spécifique SIN (1 h 30, 8 points) suit les informations des trois blocs de batteries, de la mesure du courant à la décision de recharge.

**Repères de lecture.** Le PDF fourni est un document de correction de la session 2022, de code `22-2D2IDSINME2C`. Les 41 repères de ce document sont conservés. L’énoncé Réunion 2023 (`23-2D2IDSINLR1`) complète les consignes et les figures. Le tableau donne la correspondance des repères qui diffèrent.

| Travail demandé | Repère dans ce corrigé | Repère dans l’énoncé 2023 |
|---|---|---|
| Calculer et tracer le poids | Q5.3 | Q5.2 |
| Coter le bras de levier | Q5.4 | Q5.3 |
| Choisir la liaison au sol | Q5.5 | Q5.4 |
| Étudier le réseau embarqué | Q6.1 à Q6.4 | Questions absentes de cette version |
| Conclure sur le développement durable | Q7.1 | Q6.1 |

## Partie commune — Le Trambus du Pays Basque

Le Trambus est entièrement électrique. Chaque véhicule part du dépôt avec ses batteries chargées et reçoit des recharges rapides aux terminus. Ce procédé, appelé **biberonnage**, permet de limiter la masse des batteries embarquées.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

### Q1.1

#### Solution

D’après l’étude de mobilité de 2015 (DT1), sans changement de politique de transport, **le nombre de voitures augmenterait de 30 % en dix ans**. L’afflux de touristes en été aggrave le risque de saturation des voies.

Le Trambus doit offrir une alternative fiable à la voiture, même aux heures de pointe et en été, pour un coût maîtrisé. L’accès à pied ou à vélo aux stations permet de combiner plusieurs modes pour un même déplacement. La baisse du trafic doit limiter les embouteillages, le bruit et la pollution.

### Q1.2

#### Solution

La hausse de population est la différence entre l’effectif de la première quinzaine d’août et l’effectif hors saison.

$$\Delta N=N_{\text{août}}-N_{\text{hors saison}}$$

$$365\,274-160\,000=\boxed{205\,274\ \text{personnes}}$$

Le taux d’augmentation se calcule par rapport à la population hors saison.

$$t=\frac{\Delta N}{N_{\text{hors saison}}}$$

$$\frac{205\,274}{160\,000}\approx\boxed{128{,}3\,\%}$$

D’après le diagramme du DT1, **81 % des touristes viennent en voiture**. C’est le mode d’accès majoritaire.

### Q1.3

#### Solution

Sur le DR1, je place le quatrième parc relais **au sud-ouest de l’agglomération, près de la gare de Biarritz, sur l’axe venant de Saint-Jean-de-Luz par Bidart**. Ce secteur donne accès à la ligne de transport en commun. Le DT1 y signale le plus gros flux, de l’ordre de 30 000 véhicules par jour.

Les trois parcs déjà indiqués desservent les arrivées du nord, du nord-est et du sud. Avec le quatrième, les automobilistes des quatre grands axes peuvent laisser leur voiture en périphérie avant de rejoindre le centre en Trambus.

### Q1.4

#### Solution

**Le projet répond au besoin de mobilité des habitants et des visiteurs.** Les parcs relais permettent aux personnes qui arrivent en voiture de terminer leur déplacement en transport collectif. Le dispositif peut ainsi réduire le trafic dans les centres urbains, notamment en période estivale, et préserver la qualité de vie des riverains.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

### Q2.1

#### Solution

Pour une distance journalière $d$ et une durée de vie de $n$ années de 365 jours, la distance totale est

$$D=d\times365\times n$$

$$200\times365\times12=\boxed{876\,000\ \mathrm{km}}$$

### Q2.2

#### Solution

Le DT2 donne **1 544 g de CO₂e par kilomètre** pour le bus diesel. Avec un facteur d’émission $f$ en grammes par kilomètre, la masse en tonnes vaut

$$M=\frac{fD}{10^6}$$

$$M_{\mathrm{diesel}}=\frac{1\,544\times876\,000}{10^6}\ \mathrm{t\,CO_2e}$$

$$\boxed{M_{\mathrm{diesel}}\approx1\,352{,}5\ \mathrm{t\,CO_2e}}$$

### Q2.3

#### Solution

Pour le véhicule électrique à batteries (VEB), le DT2 donne **244 g de CO₂e par kilomètre**. Sur la même distance,

$$M_{\mathrm{VEB}}=\frac{244\times876\,000}{10^6}\ \mathrm{t\,CO_2e}$$

$$\boxed{M_{\mathrm{VEB}}\approx213{,}7\ \mathrm{t\,CO_2e}}$$

### Q2.4

#### Solution

À distance identique, on retranche aux émissions du diesel celles du VEB.

$$G=\frac{(f_{\mathrm{diesel}}-f_{\mathrm{VEB}})D}{10^6}$$

$$\frac{(1\,544-244)\times876\,000}{10^6}=\boxed{1\,138{,}8\ \mathrm{t\,CO_2e}}$$

Cela représente **environ 1 139 tonnes de CO₂e évitées par bus en douze ans**.

### Q2.5

#### Solution

Le bus électrique ne rejette pas de CO₂ à l’échappement et sa motorisation est peu bruyante. Les voyageurs gagnent en confort et la collectivité peut réduire les coûts liés aux nuisances sonores et à la pollution de l’air.

**Le choix du VEB est pertinent dans les conditions du DT2.** La réduction relative des émissions sur le cycle de vie est

$$r=\frac{f_{\mathrm{diesel}}-f_{\mathrm{VEB}}}{f_{\mathrm{diesel}}}$$

$$\frac{1\,544-244}{1\,544}\approx\boxed{84{,}2\,\%}$$

Ce bilan tient aussi compte des émissions liées à la production d’électricité et à la fabrication du véhicule.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

### Q3.1

#### Solution

On répartit la fréquentation annuelle sur les 365 jours de l’année.

$$N_{\mathrm{jour}}=\frac{N_{\mathrm{an}}}{365}$$

$$\frac{8\,000\,000}{365}\approx\boxed{21\,918\ \text{voyageurs par jour}}$$

Sur l’axe horizontal du DR2, on place ce point entre 18 000 et 36 000, à environ 22 % de l’intervalle à partir de 18 000.

### Q3.2

#### Solution

La verticale tracée en 21 918 coupe les deux courbes du DR2. En projetant les intersections sur l’axe des ordonnées, on lit le coût supporté par la collectivité.

| Mode de transport | Coût approximatif par voyageur |
|---|---:|
| Tramway, courbe orange | **3,40 €** |
| Trambus, courbe bleue | **2,90 €** |

### Q3.3

#### Solution

À la fréquentation prévue, l’écart de coût unitaire vaut

$$\Delta c=c_{\mathrm{tramway}}-c_{\mathrm{Trambus}}$$

$$3{,}40-2{,}90=\boxed{0{,}50\ \text{euro par voyageur}}$$

**Le Trambus est le moins coûteux des deux modes pour l’agglomération** à ce niveau de fréquentation.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

### Q4.1

#### Solution

Le vendredi, on compte les départs de T2 depuis un même terminus, en incluant le début de chaque plage horaire et en excluant sa fin. Chaque départ ainsi compté correspond à un aller-retour pour la flotte.

| Plage horaire du DT4 | Intervalle | Nombre de départs |
|---|---:|---:|
| De 6 h à 7 h | 20 min | $60/20=3$ |
| De 7 h à 19 h | 15 min | $12\times4=48$ |
| De 19 h à minuit | 30 min | $5\times2=10$ |

Sans départ supplémentaire à minuit, on obtient

$$3+48+10=\boxed{61\ \text{allers-retours}}$$

### Q4.2

#### Solution

Avec huit véhicules, la moyenne est de $61/8$ allers-retours, soit 7,625. L’arrondi supérieur demandé conduit à **dimensionner le service pour huit allers-retours par véhicule**. La distance entre les terminus est de 13,3 km.

$$D_{\mathrm{jour}}=2n_{\mathrm{AR}}\,d_{\mathrm{aller}}$$

$$2\times8\times13{,}3=\boxed{212{,}8\ \mathrm{km}}$$

Un véhicule qui assure huit allers-retours parcourt donc environ **213 km**.

### Q4.3

#### Solution

Pour la distance conventionnelle de 200 km, on retient la consommation la plus élevée du DT5, soit 3,7 kWh/km à pleine charge et au-dessus de 35 °C.

$$E_{\mathrm{jour}}=c\,D_{\mathrm{jour}}$$

$$3{,}7\times200=\boxed{740\ \mathrm{kWh}}$$

### Q4.4

#### Solution

Sans recharge en ligne, la capacité totale des batteries doit atteindre au moins 740 kWh.

$$\frac{E_{\mathrm{jour}}}{E_{\mathrm{bloc}}}=\frac{740}{50}$$

Le quotient vaut 14,8. Il faut donc **15 batteries de 50 kWh**, soit 750 kWh de capacité totale.

### Q4.5

#### Solution

Dans la zone 5 du DT6, le grand côté du gabarit d’une batterie occupe la largeur disponible. Le petit côté tient trois fois dans la longueur de cette zone. Sans superposition, le toit peut donc recevoir **trois batteries au maximum**.

$$E_{\mathrm{max}}=N_{\mathrm{max}}E_{\mathrm{bloc}}$$

$$3\times50=\boxed{150\ \mathrm{kWh}}$$

La capacité disponible est très inférieure aux 740 kWh nécessaires. **Une recharge nocturne seule ne suffit pas.** Le biberonnage apporte de l’énergie à chaque terminus.

### Q4.6

#### Solution

Pendant les cinq minutes d’arrêt, en négligeant les pertes, l’énergie reçue par les trois batteries ensemble vaut

$$E_{\mathrm{r}}=P\,\Delta t$$

$$500\times\frac{5}{60}\approx\boxed{41{,}7\ \mathrm{kWh}}$$

Un trajet demande 47 kWh. **Chaque recharge laisse un déficit d’environ 5,3 kWh par trajet**, prélevé sur la réserve initiale.

### Q4.7

#### Solution

Huit allers-retours représentent seize trajets simples. Les batteries contiennent initialement 150 kWh. La dépense retenue pour les seize trajets est de $16\times47$ kWh, soit 752 kWh. Elle remplace l’estimation sur 200 km de Q4.3.

À l’arrivée au dernier terminus, quinze recharges ont eu lieu. Pour une énergie initiale $E_0$ et une consommation $E_{\mathrm{t}}$ par trajet,

$$E_{\mathrm{arr}}=E_0-16E_{\mathrm{t}}+15E_{\mathrm{r}}$$

$$E_{\mathrm{fin}}=E_{\mathrm{arr}}+E_{\mathrm{r}}$$

En reprenant les 41,7 kWh arrondis de Q4.6, on trouve

$$150-16\times47+15\times41{,}7=\boxed{23{,}5\ \mathrm{kWh}}$$

$$23{,}5+41{,}7=\boxed{65{,}2\ \mathrm{kWh}}$$

Avec la valeur non arrondie de l’apport, on trouve pour ces deux mêmes instants

$$150-752+15\times\frac{500}{12}=\boxed{23\ \mathrm{kWh}}$$

$$23+\frac{500}{12}\approx\boxed{64{,}7\ \mathrm{kWh}}$$

La réserve est donc de **23 kWh avant le dernier branchement et de 64,7 kWh après**, à 0,1 kWh près.

### Q4.8

#### Solution

La recharge compense moins que la dépense d’un trajet. Les réserves à l’arrivée décroissent donc tout au long de la journée. Le minimum, atteint **avant la dernière recharge**, reste positif, à 23 kWh sans arrondi intermédiaire. **Les huit allers-retours sont réalisables** dans les conditions de l’étude.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

### Q5.1

#### Solution

L’abscisse du centre de gravité représente $1\,830/2\,500$ de la distance horizontale de $O$ à $A$, soit 73,2 %. Sur le DR3, la verticale correspondante passe par **$G_1$, centre de gravité de la borne**. Le DR3 corrigé situe ce point à 2 050 mm de hauteur. L’énoncé 2023 donne 2 090 mm, avec la même abscisse.

### Q5.3

#### Solution

La masse de la borne comprend l’enveloppe et les éléments internes.

$$P=(m_{\mathrm{env}}+m_{\mathrm{int}})g$$

$$(144+120)\times9{,}81=2\,589{,}84\ \mathrm{N}$$

Le poids vaut donc **environ 2 590 N**. À raison de 500 N par centimètre, la longueur de la flèche sur le DR3 vaut

$$\ell=\frac{P}{500\ \mathrm{N/cm}}$$

$$\ell\approx\boxed{5{,}2\ \mathrm{cm}}$$

Tracer en **$G_1$ une flèche verticale dirigée vers le bas**, de cette longueur.

### Q5.4

#### Solution

Le bras de levier du poids par rapport à $A$ est la distance horizontale entre les deux verticales passant par $G_1$ et $A$.

$$d=x_A-x_G$$

$$2\,500-1\,830=\boxed{670\ \mathrm{mm}}$$

Sur le DR3 au 1/20, tracer entre ces verticales une cote horizontale de 33,5 mm et inscrire **670 mm**.

### Q5.5

#### Solution

Le poids décalé par rapport à $A$ crée un moment de basculement de valeur

$$\lvert M_A\rvert=P\,d$$

$$2\,589{,}84\ \mathrm{N}\times0{,}670\ \mathrm{m}\approx\boxed{1{,}74\ \mathrm{kN\,m}}$$

Le sol doit exercer une force verticale de 2 590 N vers le haut et un couple de 1,74 kN·m en sens horaire, opposé au moment du poids. Une force appliquée en $A$ seule aurait un moment nul en ce point. **Une liaison encastrement en $A$, réalisée par ancrage dans une fondation**, assure ces deux actions.

## Partie 6 — Le réseau informatique du Trambus (document de correction 2022)

### Q6.1

#### Solution

Le plan du réseau (DT7 et DTS3) fait apparaître **quatre équipements embarqués ayant une adresse IPv4**. Les antennes relais et le poste de supervision se trouvent à l’extérieur du bus.

| Équipement | Adresse |
|---|---|
| Modem Wi-Fi | `192.168.16.1` |
| Ordinateur de bord | `192.168.16.2` |
| Badgeuse | `192.168.16.9` |
| Afficheur | `192.168.16.10` |

### Q6.2

#### Solution

Le préfixe `/24` réserve les trois premiers octets à la partie réseau. En mettant à zéro les huit bits de la partie hôte, on obtient **l’adresse réseau `192.168.16.0`**. Le masque comporte trois octets dont tous les bits valent 1 et un octet nul, soit **`255.255.255.0`**.

### Q6.3

#### Solution

Sur les $2^8$ adresses du sous-réseau, on retire l’adresse réseau, celle de diffusion (`192.168.16.255`), puis les quatre adresses affectées.

$$N_{\mathrm{libres}}=2^8-2-4$$

$$\boxed{N_{\mathrm{libres}}=250}$$

### Q6.4

#### Solution

À raison d’une adresse par passager, les 155 passagers occupent au plus 155 des 250 adresses libres. **L’adressage permet donc de connecter tout le monde**, avec une marge de 95 adresses.

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

### Q7.1

#### Solution

**Le Trambus répond aux trois dimensions du développement durable.** Les parcs relais facilitent l’accès au réseau et réduisent le besoin d’entrer en ville en voiture. La motorisation électrique limite le bruit et les rejets locaux. Sur douze ans, chaque VEB évite environ 1 139 tonnes de CO₂e par rapport au diesel. À la fréquentation prévue, il coûte à la collectivité environ 0,50 € de moins par voyageur que le tramway.

**Le biberonnage permet d’assurer le service avec trois batteries au lieu des quinze nécessaires sans recharge en ligne.** Il limite ainsi la quantité de batteries à fabriquer et la masse à transporter, ce qui réduit les besoins de traction. Le service dépend en contrepartie de la disponibilité des bornes aux terminus.

## Enseignement spécifique — Systèmes d’information et numérique

**ie_Tram — Un tramway sur le bitume**

## Partie A — Comment détecter une défaillance des batteries ?

### QA.1

#### Solution

Le capteur intelligent de batterie (IBS) mesure trois grandeurs et communique avec l’ordinateur de bord. Sur le DRS1, les fonctions sont les suivantes.

| Élément | Fonction |
|---|---|
| Résistance shunt, mesure du courant | **Acquérir** |
| Pont diviseur, mesure de la tension | **Acquérir** |
| Capteur de température | **Acquérir** |
| Convertisseur analogique-numérique (CAN) | **Adapter** |
| Contrôleur | **Traiter** |
| Émetteur-récepteur LIN | **Communiquer** |

Les entrées des capteurs et les signaux à l’entrée du CAN sont **analogiques**. La sortie du CAN, la liaison du contrôleur avec l’émetteur-récepteur et les échanges sur le bus LIN sont **numériques**.

### QA.2

#### Solution

Le DTS1 indique une résistance shunt de **12 mΩ**. La tension mesurée suit la loi d’Ohm.

$$U_{\mathrm{Ibat}}=R_{\mathrm{shunt}}I_{\mathrm{bat}}$$

Elle est nulle à courant nul. Pour 400 A,

$$12\times10^{-3}\times400=\boxed{4{,}8\ \mathrm V}$$

La tension varie de 0 à 4,8 V sur une plage de 0 à 5 V. **Le CAN utilise 96 % de sa plage**, avec une marge de 0,2 V.

### QA.3

#### Solution

La pleine échelle de 5 V représente 5 000 mV. Le CAN de 12 bits la répartit sur $2^{12}$ niveaux, soit 4 096 codes.

$$q_U=\frac{U_{\mathrm{PE}}}{2^n}$$

$$\frac{5\,000}{4\,096}\approx\boxed{1{,}221\ \mathrm{mV}}$$

Le pas en courant se déduit de la tension aux bornes du shunt.

$$q_I=\frac{q_U}{R_{\mathrm{shunt}}}$$

$$\frac{5}{4\,096\times12\times10^{-3}}\ \mathrm A\approx\boxed{101{,}7\ \mathrm{mA}}$$

Ce pas est inférieur à 500 mA. **La résolution de l’IBS satisfait le critère demandé.**

## Partie B — Comment communiquer les informations à l’ordinateur de bord ?

### QB.1

#### Solution

Le Break occupe 13 bits à 0 puis un bit à 1. Chaque octet qui suit comporte un bit de début et un bit de fin en plus de ses huit bits. L’en-tête comprend le Break, la synchronisation Sync et l’octet Id, formé des six bits d’identifiant et des deux parités. La réponse comprend les deux octets SoH et SoC et l’octet de contrôle Checksum.

$$N=N_{\mathrm{Break}}+5(1+8+1)$$

$$14+10+10+20+10=\boxed{64\ \text{bits}}$$

### QB.2

#### Solution

Au débit $D$ de 1 000 bit/s, la durée d’une trame vaut

$$t_{\mathrm{trame}}=\frac{N}{D}$$

$$\frac{64}{1\,000}\ \mathrm s=\boxed{64\ \mathrm{ms}}$$

Pour interroger successivement les trois blocs, hors temps d’attente,

$$t_{\mathrm{total}}=3t_{\mathrm{trame}}$$

$$3\times64=\boxed{192\ \mathrm{ms}}$$

**La durée de transmission est inférieure aux 500 ms imposées.** Il reste une marge de 308 ms sur la limite pour les autres délais.

### QB.3

#### Solution

Sur le DRS2, la ligne est au repos à 1 de part et d’autre de la trame. On numérote les bits à partir du premier 0 du Break.

| Bits de la trame | Champ | Bits dans l’ordre de transmission |
|---|---|---|
| 1 à 14 | Break | `00000000000001` |
| 15 à 24 | Sync | `0 10101010 1` |
| 25 à 34 | Id et parité | `0 110101 ?? 1` |
| 35 à 44 | Data1, SoH | `0 11010010 1` |
| 45 à 54 | Data2, SoC | `0 01001100 1` |
| 55 à 64 | Checksum | `0 10111110 1` |

**L’ordinateur de bord émet l’en-tête** jusqu’à la fin de l’identifiant. **L’IBS répond** avec les deux données et l’octet de contrôle. Les deux `?` occupent les positions de $P_0$ puis $P_1$.

### QB.4

#### Solution

Après retrait des bits de début et de fin, on réécrit les bits utiles avec le poids fort à gauche, le bus transmettant le poids faible en premier.

| Champ | Bits utiles reçus | Valeur binaire | Valeur décimale |
|---|---|---|---:|
| Identifiant seul | `110101` | **`101011`** | 43 |
| SoH | `11010010` | **`01001011`** | **75** |
| SoC | `01001100` | **`00110010`** | **50** |

Pour le SoH, les poids actifs donnent $64+8+2+1=75$. Pour le SoC, on obtient $32+16+2=50$.

### QB.5

#### Solution

Le bloc a un **état de santé de 75 %**. Sa capacité énergétique maximale actuelle vaut donc les trois quarts de sa capacité à neuf. Son **état de charge de 50 %** signifie qu’il contient la moitié de cette capacité actuelle.

$$\frac{E_{\mathrm{disponible}}}{E_{\mathrm{max,\,neuve}}}=\frac{75}{100}\times\frac{50}{100}$$

$$0{,}75\times0{,}50=\boxed{0{,}375}$$

Il reste **37,5 % de la capacité nominale du bloc neuf**.

### QB.6

#### Solution

On lit l’identifiant `101011` de droite à gauche pour renseigner les indices croissants.

| $id_0$ | $id_1$ | $id_2$ | $id_3$ | $id_4$ | $id_5$ |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 0 | 1 |

Le OU exclusif $\oplus$ vaut 1 lorsque le nombre de bits à 1 est impair. On compte deux bits à 1 pour le premier groupe et trois pour le second. Le second calcul comporte une inversion finale.

$$P_0=id_0\oplus id_1\oplus id_2\oplus id_4$$

$$1\oplus1\oplus0\oplus0=\boxed{0}$$

$$P_1=\overline{id_1\oplus id_3\oplus id_4\oplus id_5}$$

$$\overline{1\oplus1\oplus0\oplus1}=\boxed{0}$$

On complète le DRS2 par **deux niveaux bas, `00`**. Les valeurs concordent avec celles de l’ordinateur de bord. **Le contrôle de parité ne détecte aucune erreur sur l’identifiant.**

## Partie C — Comment gérer le biberonnage ?

### QC.1

#### Solution

Pour un véhicule fonctionnel à l’heure, l’énoncé 2023 demande la charge si la moyenne des trois états de charge ne dépasse pas 90 %, soit une somme au plus égale à $3\times90$. Si l’énergie est insuffisante pour rejoindre le terminus suivant, la charge s’impose quel que soit le retard.

```text
(NON Retard ET (SOC1 + SOC2 + SOC3 ≤ 270)) OU (EBatt < Emin)
```

Le document de correction de 2022 utilise le test strict `SOC1 + SOC2 + SOC3 < 270`, qui écarte l’égalité dans le premier terme.

### QC.2

#### Solution

Un appel à `donnerEtatTram` vérifie les trois états de santé. Pour un véhicule fonctionnel, l’estimation d’énergie est renouvelée après chaque lecture des batteries. La ligne 7 du DRS3 reprend le seuil de l’énoncé 2023.

```text
 1 Fonction gererBiberonnage(idTram)
 2   SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 ← lectureDonnees(idTram)
 3   tramFonctionnel ← donnerEtatTram(SOH1, SOH2, SOH3)
 4   SI tramFonctionnel ALORS
 5     Retard ← horaireDepasse(idTram)
 6     EBatt ← estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
 7     TANT QUE (NON Retard ET (SOC1 + SOC2 + SOC3 ≤ 270))
                OU (EBatt < Emin) FAIRE
 8       demanderCharge(idTram)
 9       Retard ← horaireDepasse(idTram)
10       SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 ← lectureDonnees(idTram)
11       EBatt ← estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
12     FIN TANT QUE
13     stopperCharge(idTram)
14   SINON
15     stopperTram(idTram)
16   FIN SI
```

Les lignes 9 à 11 actualisent le retard, les états des batteries et l’énergie avant le test suivant. Si aucun motif de charge ne subsiste, la ligne 13 **ordonne l’arrêt de la charge et le départ**. Si l’état de santé est insuffisant à la ligne 4, la ligne 15 **ordonne l’arrêt définitif du véhicule**.

### QC.3

#### Solution

La charge moyenne de 50 % correspond à une somme de 150. Le retard rend néanmoins `NON Retard` faux. Comme l’énergie dépasse le minimum requis, `EBatt < Emin` est également faux. La boucle se termine et la ligne 13 est exécutée. **Le conducteur reçoit l’ordre de stopper la charge et de repartir.**

## Bilan

À la fréquentation prévue, le Trambus coûte environ **2,90 € par voyageur**. Par rapport au diesel, le gain sur douze ans atteint **1 139 tonnes de CO₂e par véhicule**. Avec les recharges de cinq minutes, les trois batteries assurent les huit allers-retours et conservent au moins **23 kWh** dans le modèle étudié.

Les trois capteurs transmettent leurs données en **192 ms**. L’ordinateur peut ainsi suivre la charge et le vieillissement de chaque bloc. Pour un véhicule fonctionnel en retard, la poursuite de la recharge dépend de l’énergie requise pour le prochain trajet.
