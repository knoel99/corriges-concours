# Bac technologique STI2D — Corrigé — bac STI2D 2023 - La Réunion - ITEC 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Max standard

## Présentation du sujet

À Bayonne, Anglet et Biarritz, deux lignes de bus électriques desservent l’agglomération. La partie commune étudie le choix du Trambus et sa recharge aux terminus (2 h 30, 12 points). La partie ITEC porte sur le pantographe qui relie le toit du bus au portique de recharge (1 h 30, 8 points).

**Repères de lecture.** Les 50 questions suivent la correction fournie, dont la couverture porte « session 2022 ». Voici comment retrouver les questions de l’énoncé de La Réunion 2023 sur le même Trambus.

- Les questions **1.1 à 5.1** et **A.1 à D.3** gardent les mêmes numéros.
- Pour le poids, le bras de levier et la fixation de la borne, les questions **5.2, 5.3 et 5.4** de 2023 correspondent respectivement à **Q5.3, Q5.4 et Q5.5** ci-dessous.
- La correction fournie ajoute quatre questions sur le réseau embarqué, **Q6.1 à Q6.4**. La synthèse, numérotée **6.1** dans l’énoncé 2023, figure donc en **Q7.1**.

## Partie commune — Le Trambus du Pays Basque

Le projet associe deux lignes de bus à haut niveau de service, des parcs relais et des bornes de recharge rapide.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

### Q1.1
#### Solution
Selon l’étude de mobilité de 2015 (DT1), sans nouvelle offre de transport, le nombre de voitures augmenterait de **30 % en dix ans**. Les arrivées touristiques concentrent en outre la demande en été. Les voies de l’agglomération risquent donc de saturer.

Le projet vise à **réduire la dépendance à la voiture** pour limiter le bruit, la pollution et les embouteillages. Il doit offrir un service fiable même aux heures de pointe et en saison, à budget maîtrisé, et faciliter les correspondances avec les autres bus, le vélo et la marche.

### Q1.2
#### Solution
Du 1er au 15 août, on passe de 160 000 à 365 274 personnes. En notant $N_0$ l’effectif hors saison et $N_1$ celui de la première quinzaine, on obtient

$$
\begin{aligned}
\Delta N &= N_1-N_0 \\
&= 365\,274-160\,000 \\
&= 205\,274
\end{aligned}
$$

$$
\begin{aligned}
t &= \frac{\Delta N}{N_0}\times 100 \\
&\approx 128{,}3\,\%
\end{aligned}
$$

L’agglomération accueille donc **205 274 personnes de plus**, soit environ **128 % d’augmentation**. La **voiture** est le mode d’arrivée privilégié par **81 % des touristes**.

### Q1.3
#### Solution
Les parcs de Tarnos, de Navarre et du secteur de Bassussarry interceptent les grands flux du nord, du nord-est et du sud. Le quatrième axe arrive du sud-ouest, depuis Saint-Jean-de-Luz, Guéthary et Bidart. C’est le plus chargé, avec **environ 30 000 véhicules par jour** pour l’ensemble de l’axe.

Sur le DR1, je placerais le quatrième symbole de parc relais **près de Biarritz Gare, sur l’axe venant de Bidart**, au contact du tracé de transport collectif. Les automobilistes pourraient y laisser leur véhicule avant de rejoindre les secteurs les plus encombrés.

### Q1.4
#### Solution
**Le projet est pertinent sur le plan sociétal.** La population fait plus que doubler dans la première quinzaine d’août et la voiture domine les arrivées. Les parcs relais permettent de venir jusqu’en périphérie en voiture puis de poursuivre en bus. Le report d’une partie des trajets réduit la circulation en centre-ville et les nuisances pour les riverains.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

### Q2.1
#### Solution
Pour une distance journalière $d$ et une durée de $n$ années de 365 jours, le parcours d’un bus vaut

$$
\begin{aligned}
D &= d\times 365\times n \\
&= 200\times 365\times 12 \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

### Q2.2
#### Solution
Le DT2 donne pour le diesel un facteur $f_{\mathrm{d}}$ de **1 544 g d’équivalent CO₂ par kilomètre**. Avec $D$ en kilomètres et un million de grammes par tonne, la masse en tonnes vaut

$$
\begin{aligned}
M_{\mathrm{d}} &= \frac{f_{\mathrm{d}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6} \\
&= \boxed{1\,352{,}544\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.3
#### Solution
Pour le véhicule électrique à batteries (VEB), le DT2 indique **244 g d’équivalent CO₂ par kilomètre**. On obtient sur la même durée

$$
\begin{aligned}
M_{\mathrm{e}} &= \frac{f_{\mathrm{e}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6} \\
&= \boxed{213{,}744\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.4
#### Solution
La masse d’équivalent CO₂ évitée en remplaçant un bus diesel par un VEB vaut

$$
\begin{aligned}
\Delta M &= M_{\mathrm{d}}-M_{\mathrm{e}} \\
&= 1\,352{,}544-213{,}744 \\
&= \boxed{1\,138{,}8\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le gain atteint donc **environ 1 139 tonnes par bus en douze ans**, soit 84,2 % des émissions du diesel.

### Q2.5
#### Solution
Le bus électrique n’émet **aucun CO₂ à l’échappement** et sa motorisation est moins bruyante. Ces avantages améliorent le confort des voyageurs et des riverains et réduisent les nuisances dont la collectivité supporte le coût.

La fabrication des batteries et la production d’électricité ont une empreinte. Le DT2 les prend en compte et le gain sur la durée de vie reste important. **Le choix du VEB est donc favorable au climat et à la qualité de vie en ville.**

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

### Q3.1
#### Solution
La fréquentation journalière moyenne du réseau est

$$
\begin{aligned}
N_{\mathrm{jour}} &= \frac{N_{\mathrm{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, cette abscisse est située à environ **22 % de l’intervalle** allant de 18 000 à 36 000 voyageurs par jour, à partir de la première graduation.

### Q3.2
#### Solution
À cette fréquentation, le DR2 donne les coûts suivants pour l’agglomération.

- La courbe orange du tramway indique **environ 3,40 € par voyageur**.
- La courbe bleue du Trambus indique **environ 2,90 € par voyageur**.

### Q3.3
#### Solution
En notant $c$ le coût par voyageur, l’économie unitaire vaut

$$
\begin{aligned}
\Delta c &= c_{\mathrm{tramway}}-c_{\mathrm{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx \boxed{0{,}50\ \text{euro par voyageur}}
\end{aligned}
$$

**Le Trambus est le moins coûteux des deux modes** pour la fréquentation envisagée.

## Partie 4 — Les apports d’énergie électrique suffisent-ils pour les trajets aller-retour quotidiens ?

Le vendredi, huit véhicules desservent la ligne T2 entre Bayonne Marrac et Tarnos Garròs, distants de 13,3 km.

### Q4.1
#### Solution
Le nombre de départs par plage est le quotient de sa durée par l’intervalle entre deux départs. Pour un sens de la ligne T2, on obtient les départs suivants à partir du DT4.

```text
Plage horaire       Durée    Intervalle    Départs
De 6 h à 7 h       60 min      20 min          3
De 7 h à 19 h     720 min      15 min         48
De 19 h à minuit  300 min      30 min         10
```

En associant à chaque aller un retour et sans compter de départ à minuit, on obtient

$$
\begin{aligned}
N_{\mathrm{AR}} &= 3+48+10 \\
&= \boxed{61\ \text{allers-retours}}
\end{aligned}
$$

### Q4.2
#### Solution
Le nombre moyen d’allers-retours par véhicule est

$$
\begin{aligned}
\overline n &= \frac{N_{\mathrm{AR}}}{N_{\text{véhicules}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

On dimensionne donc le service pour **8 allers-retours** par véhicule. Avec une longueur $L$ de 13,3 km par aller, le parcours journalier correspondant est

$$
\begin{aligned}
d &= 2nL \\
&= 2\times 8\times 13{,}3 \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

### Q4.3
#### Solution
Pour ce calcul, le sujet fixe $d$ à 200 km. Au-dessus de 35 °C et à pleine charge, le DT5 donne une consommation $c$ de $3{,}7\ \mathrm{kWh/km}$. L’énergie nécessaire sans recharge intermédiaire vaut

$$
\begin{aligned}
E_{\mathrm{jour}} &= cd \\
&= 3{,}7\times200 \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

### Q4.4
#### Solution
On note $E_{\mathrm{bat}}$ la capacité d’une batterie, soit 50 kWh. Le besoin, exprimé en nombre de batteries, vaut

$$
\begin{aligned}
\frac{E_{\mathrm{jour}}}{E_{\mathrm{bat}}} &= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut donc **15 batteries** pour disposer d’au moins 740 kWh sans recharge.

### Q4.5
#### Solution
Sur le DT6, le grand côté d’une batterie occupe la largeur de la zone 5. Dans la longueur disponible, on peut aligner trois petits côtés. Une quatrième batterie dépasserait. Le toit reçoit donc **trois batteries au maximum**, pour une capacité

$$
\begin{aligned}
E_{\max} &= 3E_{\mathrm{bat}} \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Cette capacité est insuffisante pour la journée entière. Il faut **recharger en cours de service** aux terminus, par biberonnage.

### Q4.6
#### Solution
À la puissance de 500 kW indiquée sur le DT3, on obtient pour cinq minutes de charge sans pertes

$$
\begin{aligned}
E_{\mathrm{r}} &= P\Delta t \\
&= 500\times \frac{5}{60} \\
&= \frac{125}{3}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Le trajet consomme 47 kWh. **La recharge est partielle** et il manque environ **5,3 kWh** pour compenser chaque trajet.

### Q4.7
#### Solution
Huit allers-retours représentent seize trajets simples. À la dernière arrivée, quinze recharges ont déjà eu lieu. Les batteries sont pleines au départ. On note $E_0$ leur énergie initiale de 150 kWh et $E_{\mathrm{t}}$ les 47 kWh nécessaires par trajet. Il reste alors

$$
\begin{aligned}
E_{\text{arrivée}} &= E_0-16E_{\mathrm{t}}+15E_{\mathrm{r}} \\
&= 150-16\times47+15\times\frac{125}{3} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après la recharge au dernier terminus, il reste

$$
\begin{aligned}
E_{\mathrm{fin}} &= E_{\text{arrivée}}+E_{\mathrm{r}} \\
&= 23+\frac{125}{3} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

En arrondissant chaque apport à 41,7 kWh dès le départ, on retrouve les valeurs de la correction fournie, **23,5 kWh avant et 65,2 kWh après la dernière recharge**.

### Q4.8
#### Solution
Chaque recharge restitue moins d’énergie que le trajet précédent n’en a consommé. Les niveaux à l’arrivée diminuent donc d’un trajet au suivant. Le minimum est atteint avant la dernière recharge et vaut encore **23 kWh**. **Les huit allers-retours sont réalisables** dans les conditions de charge retenues.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

Le DR3 représente la borne et la verticale du point de fixation A. Le repère 5.2 est absent de la correction fournie.

### Q5.1
#### Solution
L’abscisse de 1 830 mm et l’ordonnée de 2 050 mm portées sur le DR3 annoté désignent **$G_1$**, le centre de gravité de la borne. L’ordonnée de 2 090 mm indiquée dans l’énoncé 2023 conduit au même choix.

### Q5.3
#### Solution
La borne complète a une masse de 264 kg. Son poids vaut

$$
\begin{aligned}
P &= (m_{\mathrm{env}}+m_{\mathrm{int}})g \\
&= (144+120)\times9{,}81 \\
&= 2\,589{,}84\ \mathrm{N} \\
&\approx \boxed{2\,590\ \mathrm{N}}
\end{aligned}
$$

À l’échelle de 500 N par centimètre, la longueur de la flèche est

$$
\ell_P=\frac{2\,589{,}84}{500}\ \mathrm{cm}
$$

Sur le DR3, tracer en **$G_1$ une flèche verticale vers le bas de 5,2 cm**, notée $\vec P$.

### Q5.4
#### Solution
Pour le poids vertical, le bras de levier par rapport à $A$ est horizontal. On calcule

$$
\begin{aligned}
d &= x_A-x_G \\
&= 2\,500-1\,830 \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Tracer sur le DR3 la cote **670 mm** entre $G_1$ et la verticale passant par $A$, avec une ligne de cote horizontale à deux flèches.

### Q5.5
#### Solution
La ligne d’action du poids passe à gauche de la fixation. Le poids crée autour de $A$ un moment de valeur

$$
\begin{aligned}
\lvert M_A(\vec P)\rvert &= Pd \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx 1{,}74\ \mathrm{kN\,m}
\end{aligned}
$$

Le sol doit transmettre une force verticale ascendante et un moment opposé à celui du poids. Il faut **une liaison encastrement en A, réalisée par ancrage dans une fondation**.

## Partie 6 — Réseau informatique du Trambus

Le plan du DT7 permet de dénombrer les adresses utilisées à bord.

### Q6.1
#### Solution
Le DT7 identifie **quatre équipements dotés d’une adresse IP dans le bus**.

```text
Équipement            Adresse IPv4
Modem Wi-Fi           192.168.16.1
Ordinateur de bord    192.168.16.2
Badgeuse              192.168.16.9
Afficheur             192.168.16.10
```

### Q6.2
#### Solution
Le préfixe `/24` fixe les trois premiers octets. Le masque est **`255.255.255.0`**. En mettant le dernier octet à zéro, on obtient l’adresse de réseau **`192.168.16.0`**.

### Q6.3
#### Solution
Les huit bits d’hôte donnent 256 combinaisons. On réserve `192.168.16.0` au réseau et `192.168.16.255` à la diffusion. Parmi les 254 adresses d’hôte, quatre sont occupées.

$$
\begin{aligned}
N_{\mathrm{libres}} &= 2^8-2-N_{\text{occupées}} \\
&= 254-4 \\
&= \boxed{250}
\end{aligned}
$$

### Q6.4
#### Solution
Avec un appareil par voyageur, les 155 voyageurs demandent 155 adresses. Il en restera

$$
\begin{aligned}
N_{\mathrm{restantes}} &= N_{\mathrm{libres}}-N_{\mathrm{voyageurs}} \\
&= 250-155 \\
&= \boxed{95}
\end{aligned}
$$

**Tous les voyageurs peuvent donc recevoir une adresse IPv4 simultanément.**

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

### Q7.1
#### Solution
Les parcs relais et les deux lignes offrent une solution de remplacement à la voiture pour entrer dans l’agglomération. **La qualité de vie** bénéficie de la réduction du trafic et du bruit de motorisation. **Pour la collectivité**, le Trambus coûte environ 0,50 € de moins par voyageur que le tramway à la fréquentation prévue.

**Sur le plan environnemental**, le bus ne rejette pas de CO₂ à l’échappement et évite environ 1 139 t d’équivalent CO₂ sur douze ans par rapport au diesel. Le biberonnage permet d’assurer le service avec **trois batteries au lieu des quinze qu’exigerait une autonomie journalière**. Cela limite la quantité de batteries à fabriquer pour équiper le bus et la masse à déplacer. Le service dépend en contrepartie de la disponibilité des bornes à chaque terminus.

## Enseignement spécifique — Innovation technologique et éco-conception

Sur le Trambus de Bayonne, le pantographe déploie le contacteur pour appuyer ses quatre contacts contre les rails du portique de recharge.

## Partie A — La cinématique du mécanisme permet-elle le respect du cahier des charges ?

### QA.1
#### Solution
Le schéma cinématique du DTS2 conduit aux mouvements suivants.

- **Tringle 6 par rapport au bâti 0.** Le pivot en $G_2$ permet une **rotation autour de l’axe $(G_2,\vec y)$**.
- **Bras 1 par rapport au bâti 0.** Le pivot en $D$ permet une **rotation autour de l’axe $(D,\vec y)$**.
- **Tige 5 par rapport au corps 4.** La glissière permet une **translation rectiligne suivant $(FH)$**.

### QA.2
#### Solution
La coupe du DTS1 montre une surface sphérique logée dans une portée de même centre à l’extrémité de la tringle. Le centre reste commun aux pièces 6 et 2 tandis que la tringle peut changer d’orientation. La liaison $L_{6/2}$ est donc une **rotule de centre $B_1$**.

Le tableau du DRS1 se complète avec 0 pour une mobilité bloquée et 1 pour une mobilité permise.

```text
Axe     Translation    Rotation
 x           0             1
 y           0             1
 z           0             1
```

### QA.3
#### Solution
Sur le DRS2, les axes des deux pivots sont perpendiculaires au plan du dessin. On trace au compas deux arcs dans le sens du déploiement.

- **$T_{A,1/0}$** est l’arc de centre **$D$** et de rayon **$DA$** passant par A.
- **$T_{B_1,6/0}$** est l’arc de centre **$G_2$** et de rayon **$G_2B_1$** passant par l’extrémité mobile de la tringle.

Les deux points se déplacent vers le haut et la gauche sur la vue du DRS2.

### QA.4
#### Solution
Dans la position intermédiaire du DRS2, le bras fait $30^\circ$ avec l’horizontale. En position déployée, il fait $60^\circ$. Tracer depuis $D$ la demi-droite montante à $60^\circ$ vers la droite. **Son intersection avec l’arc de centre $D$ tracé en QA.3 est $A'$.**

$$
DA'=DA
$$

### QA.5
#### Solution
La tringle 6 impose la première distance et le contacteur rigide 2 impose la seconde.

$$
G_2B'_1=G_2B_1
$$

$$
A'B'_1=AB_1
$$

Tracer l’arc de centre $A'$ et de rayon $AB_1$. À son intersection avec la trajectoire de $B_1$, retenir **$B'_1$ à droite et légèrement au-dessous de $A'$**, comme sur la position déployée du DTS2.

### QA.6
#### Solution
Le triangle $AB_1C$ est indéformable. Tracer un premier arc de centre $A'$ et de rayon $AC$. Tracer ensuite un arc de centre $B'_1$ et de rayon $B_1C$.

**L’intersection située au-dessus de $A'$ donne $C'$**. Ce choix conserve l’orientation du triangle initial. On y retrouve l’angle $\widehat{C'A'B'_1}$ de $121{,}5^\circ$ indiqué sur le DRS2.

### QA.7
#### Solution
Sur l’épure obtenue, $C'$ se trouve à la verticale de $A'$ à la précision du tracé. La droite $(A'C')$ fait **environ $90^\circ$ avec l’horizontale**, soit un écart à la verticale voisin de $0^\circ$. **Le contacteur est vertical en position déployée**, conformément à l’exigence de connexion.

### QA.8
#### Solution
Au repliement, le vérin électrique entraîne le mécanisme. Le DTS3 montre que la **vitesse de translation de la tige est constante**, alors que la vitesse angulaire du bras et la vitesse verticale du contacteur varient avec la position. Il est donc logique d’imposer la vitesse de la tige à la simulation et de calculer les deux autres vitesses à partir de la géométrie du mécanisme.

## Partie B — Quelle est l’utilité des ressorts pour le fonctionnement du pantographe ?

En position déployée, le vérin n’exerce aucun effort sur le bras. L’effort presseur exigé au contact vaut au minimum 250 N.

### QB.1
#### Solution
Un ressort est en équilibre sous les actions de ses deux attaches, son poids étant négligé. Ces actions sont opposées et colinéaires. Leur support commun passe donc par les deux attaches.

Sur le DRS3, tracer **la droite $(E_2K)$**, direction de la résultante $\vec F_{3\to1}$ des deux ressorts sur le bras dans le plan de l’étude.

### QB.2
#### Solution
Le ressort passe de sa longueur libre $L_0$ de 267 mm à une longueur $L$ de 325 mm. Son allongement est de 58 mm. Avec la raideur $k$ de 27 N/mm, un ressort exerce

$$
\begin{aligned}
F_{\mathrm{un}} &= k(L-L_0) \\
&= 27\times(325-267)\ \mathrm{N} \\
&= \boxed{1\,566\ \mathrm{N}}
\end{aligned}
$$

Les deux actions de même direction et de même sens s’ajoutent. L’intensité à inscrire en bas de la colonne des ressorts du DRS3 est

$$
\begin{aligned}
F_{3\to1} &= 2F_{\mathrm{un}} \\
&= \boxed{3\,132\ \mathrm{N}}
\end{aligned}
$$

### QB.3
#### Solution
Le ressort étiré tire l’attache du bras vers l’attache fixe. À l’échelle de 1 000 N par centimètre, la longueur à tracer est

$$
\begin{aligned}
\ell_F &= \frac{F_{3\to1}}{1\,000\ \mathrm{N/cm}} \\
&= 3{,}132\ \mathrm{cm}
\end{aligned}
$$

En **$E_2$**, tracer sur $(E_2K)$ une flèche de **3,13 cm orientée vers $K$**, vers la droite et légèrement vers le haut. La composante horizontale positive compense celle du bâti, de $-3\,130\ \mathrm{N}$.

### QB.4
#### Solution
Pendant le repliement, la distance $KE_2$ augmente. Les ressorts s’allongent et leur traction augmente. Le vérin travaille contre cette traction. La simulation confirme que **l’effort moteur augmente** pendant la fermeture.

Pour une force dans le sens du déplacement de la tige, la puissance mécanique est

$$
P_{\text{méc}}=F_{\text{vérin}}v_{\mathrm{tige}}
$$

La vitesse de tige étant constante dans le modèle, **la puissance augmente avec l’effort**.

### QB.5
#### Solution
Au déploiement, les ressorts se raccourcissent et entraînent le bras. **Le vérin accompagne et régule la montée** en contrôlant la vitesse de sa tige, supposée constante dans le modèle. Une fois le contact établi, le vérin n’a plus à fournir l’effort de maintien.

### QB.6
#### Solution
**Les ressorts assurent le déploiement puis le maintien du contact électrique.** Le DRS3 donne en $A$ une action verticale du contacteur sur le bras de 256 N vers le bas. Par action réciproque, le bras pousse le contacteur vers le haut avec 256 N. Dans le modèle, l’effort presseur satisfait l’exigence de 250 N avec **6 N de marge**.

## Partie C — Quel vérin choisir pour assurer la fermeture du pantographe ?

### QC.1
#### Solution
La course de la tige s’achève à **4,28 s**. Cette durée est supérieure à 3 s et inférieure à 5 s. **Le repliement simulé respecte le cahier des charges.**

### QC.2
#### Solution
L’effort du vérin croît pendant le repliement. Il est maximal à la fin de la course, à 4,28 s. Le DTS3 donne

$$
\boxed{F_{\max}=4\,474\ \mathrm{N}}
$$

### QC.3
#### Solution
La charge admissible doit atteindre au moins $4\,474\ \mathrm{N}$. La correction fournie retient **`DAxx-10B65` et `DAxx-21B65`**. Le tableau du DTS4 de 2023 permet aussi de retenir `DAxx-20B65` sur le seul critère d’effort.

```text
Famille       Charge admissible     Marge
DAxx-10B65          4 500 N            26 N
DAxx-20B65          4 500 N            26 N
DAxx-21B65          6 800 N         2 326 N
```

Les autres modèles du tableau ne dépassent pas 2 250 N.

### QC.4
#### Solution
La courbe de vitesse du DTS3 indique **22 mm/s**. La courbe de déplacement passe de $-21{,}5\ \mathrm{mm}$ à un maximum de $61{,}7\ \mathrm{mm}$. La course lue sur cette seconde courbe est donc

$$
\begin{aligned}
c &= x_{\max}-x_{\min} \\
&= \bigl(61{,}7-(-21{,}5)\bigr)\ \mathrm{mm} \\
&= \boxed{83{,}2\ \mathrm{mm}}
\end{aligned}
$$

Les deux courbes ne concordent pas exactement. À vitesse constante de 22 mm/s pendant 4,28 s, on obtiendrait

$$
\begin{aligned}
c_v &= v\Delta t \\
&= 22\times4{,}28\ \mathrm{mm} \\
&= 94{,}16\ \mathrm{mm}
\end{aligned}
$$

Dans les deux cas, la plus petite course standard suffisante est **100 mm**, soit le suffixe `M10`. Les familles 20B65 et 21B65 restent sous 16 mm/s. Parmi les modèles compatibles avec l’effort, seul le 10B65 atteint 22 mm/s sur une partie de la plage de charge. Sous 24 V, le choix proposé est donc **`DA24-10B65M10`**.

**Réserve sur la vitesse.** À 4 474 N, la courbe du 10B65 donne environ 19 à 20 mm/s. Le catalogue ne garantit donc pas 22 mm/s constants jusqu’à l’effort maximal.

## Partie D — Comment dimensionner le bras du pantographe ?

Le DTS5 compare deux bras en U soumis au même chargement, l’un en tôle pleine de 1,5 mm, l’autre en tôle ajourée de 2 mm.

### QD.1
#### Solution
L’acier est commun aux deux bras. La valeur indiquée sous les échelles de contraintes du DTS5 est à reporter en tête du DRS4.

$$
\begin{aligned}
R_e &= 2{,}827\times10^2\ \mathrm{MPa} \\
&= \boxed{282{,}7\ \mathrm{MPa}}
\end{aligned}
$$

### QD.2
#### Solution
Le coefficient de sécurité vis-à-vis de la limite d’élasticité est

$$
s=\frac{R_e}{\sigma_{\max}}
$$

Pour les deux formes, on obtient

$$
\begin{aligned}
s_{\mathrm{plein}} &= \frac{282{,}7}{74{,}23} \\
&\approx 3{,}81 \\
s_{\text{ajouré}} &= \frac{282{,}7}{71{,}98} \\
&\approx 3{,}93
\end{aligned}
$$

**Tableau du DRS4 complété**

```text
Grandeur                 Tôle pleine    Tôle ajourée
Contrainte maximale        74,23 MPa       71,98 MPa
Déplacement maximal        2,196 mm        1,794 mm
Masse du DRS4 fourni          15 kg           14 kg
Masse du DTS5 de 2023         23 kg           19 kg
Coefficient de sécurité      3,8             3,9
```

Les deux versions donnent les mêmes contraintes et déplacements. **Pour remplir le DRS4 de l’épreuve 2023, les masses à relever sur son DTS5 sont 23 kg et 19 kg.**

### QD.3
#### Solution
Les deux bras travaillent dans le domaine élastique, avec des coefficients de sécurité proches. Le bras ajouré est légèrement moins contraint. Sous le même chargement, son déplacement maximal diminue de

$$
\begin{aligned}
\Delta u &= u_{\mathrm{plein}}-u_{\text{ajouré}} \\
&= (2{,}196-1{,}794)\ \mathrm{mm} \\
&= 0{,}402\ \mathrm{mm}
\end{aligned}
$$

Cette baisse représente **18,3 %** du déplacement du bras plein. Le bras ajouré est donc plus rigide. Il est aussi plus léger de 1 kg selon le DRS4 fourni, ou de 4 kg selon le DTS5 de 2023. **Je retiens le bras en tôle ajourée de 2 mm**, plus léger et plus rigide à résistance comparable.

## Bilan

À la fréquentation prévue, le Trambus revient moins cher par voyageur que le tramway. Par rapport au diesel, il évite environ **1 139 t d’équivalent CO₂ par bus** sur douze ans. Trois batteries et les recharges de cinq minutes suffisent pour les huit allers-retours modélisés.

Le pantographe assure la verticalité du contacteur et un effort presseur de **256 N**. Le repliement simulé dure **4,28 s**. Le bras ajouré est préférable. Pour le vérin retenu, la vitesse à pleine charge reste à vérifier.
