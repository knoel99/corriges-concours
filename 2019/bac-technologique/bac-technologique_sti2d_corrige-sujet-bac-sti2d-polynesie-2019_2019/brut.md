# Bac technologique STI2D — Enseignements technologiques transversaux, Polynésie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f321721fe3789c250571a3bde9efc9a155c71ed4#diff-43c93e9cb53f478740df1b2ee80cda54f3f99cda3c360d536b7951c82d5fe7c0) |

## Présentation du sujet

Le refuge du Goûter, à 3 835 m d’altitude, ne peut être raccordé aux réseaux d’eau et d’énergie. Son ravitaillement se fait par hélicoptère. L’épreuve d’enseignements technologiques transversaux (4 h, coefficient 8) comporte deux parties indépendantes. La première étudie l’autonomie du refuge (3 h), la seconde le choix du matériau de son ossature (1 h).

## Partie 1 — Comment tendre vers un refuge autonome ?

## 1.1 — Comment choisir l’enveloppe du refuge afin de limiter les déperditions thermiques ?

### Q1.1.1

#### Solution

Le DR1 fixe le volume à $V=1\,600\ \mathrm{m^3}$. La surface extérieure $S$ comprend le plancher en contact avec le sol. La compacité vaut $C=V/S$.

Le parallélépipède à base carrée a deux faces de côté 11,10 m et quatre faces de hauteur 13 m. Le cube a six faces de côté 11,70 m.

$$
\begin{aligned}
S_{\text{pavé}} &= (2\times11{,}10^2+4\times11{,}10\times13)\ \mathrm{m^2} \\
&= 823{,}62\ \mathrm{m^2}, \\
S_{\text{cube}} &= 6\times11{,}70^2\ \mathrm{m^2} \\
&= 821{,}34\ \mathrm{m^2}.
\end{aligned}
$$

```text
Forme                  Surface (m²)    Compacité (m)
Parallélépipède            823,62          1,943
Cube                       821,34          1,948
Ovoïde                     640             2,500
```

### Q1.1.2

#### Solution

**L’ovoïde est la forme la plus compacte des trois.** À volume fixé, la réduction de surface par rapport au cube vaut

$$
\begin{aligned}
g &= \frac{S_{\text{cube}}-S_{\text{ovoïde}}}{S_{\text{cube}}} \\
&= \frac{821{,}34-640}{821{,}34} \\
&\approx 0{,}221.
\end{aligned}
$$

À isolation et écart de température identiques, **les pertes à travers les parois diminuent donc d’environ 22 %**.

### Q1.1.3

#### Solution

Pour chaque couche homogène, la résistance thermique surfacique vaut $R=e/\lambda$. Pour la laine de roche du DR2, on obtient

$$
\begin{aligned}
R_{\text{laine}} &= \frac{0{,}030}{0{,}041}\ \mathrm{m^2\cdot K\cdot W^{-1}} \\
&\approx 0{,}732\ \mathrm{m^2\cdot K\cdot W^{-1}}.
\end{aligned}
$$

Le DR2 indique l’épaisseur $e$ en mètres. La conductivité $\lambda$ est en $\mathrm{W\cdot m^{-1}\cdot K^{-1}}$ et la résistance $R$ en $\mathrm{m^2\cdot K\cdot W^{-1}}$.

```text
Couche                           e       λ        R
Panneau de fibres de bois      0,080   0,044    1,82
Isolation en fibres de bois    0,200   0,038    5,26
Laine de roche                 0,030   0,041    0,732
Autres éléments                  —       —      0,10
```

Les couches sont en série. Avec les valeurs du tableau, leur résistance totale est

$$
\begin{aligned}
R_{\text{paroi}} &= (1{,}82+5{,}26+0{,}732+0{,}10)\ \mathrm{m^2\cdot K\cdot W^{-1}} \\
&= \boxed{7{,}912\ \mathrm{m^2\cdot K\cdot W^{-1}}}.
\end{aligned}
$$

### Q1.1.4

#### Solution

Les seuils donnés pour les types RT 2000, RT 2005 et RT 2012 sont respectivement de 2,5, 3 et 4 $\mathrm{m^2\cdot K\cdot W^{-1}}$. **La résistance de la paroi dépasse les trois seuils et atteint presque le double du seuil RT 2012.**

### Q1.1.5

#### Solution

Pour une paroi uniforme soumise à un écart de température $\Delta T$, la puissance thermique perdue est donnée par

$$
\Phi=\frac{S\,\Delta T}{R_{\text{paroi}}}.
$$

La forme ovoïde réduit la surface d’échange et l’isolation augmente la résistance thermique. **Ces deux dispositions passives réduisent le besoin de chauffage sans consommer d’énergie pour fonctionner.**

## 1.2 — Comment tendre vers une autonomie énergétique totale ?

### Q1.2.1

#### Solution

Le diagramme DT1 distingue les cinq flux suivants.

1. **Énergie chimique** du combustible qui alimente le moteur.
2. **Énergie solaire** reçue par les modules photovoltaïques.
3. **Énergie électrique** fournie par les modules aux régulateurs.
4. **Énergie électrique** échangée entre les régulateurs et les batteries.
5. **Énergie thermique** récupérée sur l’unité de cogénération.

Les fonctions à cocher sur le DR3 sont les suivantes.

```text
Constituant                    Convertir   Stocker   Adapter
Onduleur                           —          —         X
Capteur solaire thermique          X          —         —
Batterie électrique                —          X         —
Pompes du circuit d’eau froide     X          —         —
```

L’onduleur adapte la forme de l’électricité. Le capteur transforme le rayonnement en chaleur et les pompes transforment l’énergie électrique en énergie hydraulique.

### Q1.2.2

#### Solution

Le fondoir reçoit la chaleur des **capteurs solaires thermiques**, celle des **occupants de la salle commune** récupérée par les échangeurs et celle de la **cogénération** issue du combustible.

Le volume quotidien est le produit du nombre d’occupants par le besoin individuel. Avec une masse volumique de l’eau voisine de 1 kg/L, on obtient

$$
\begin{aligned}
V_{\text{jour}} &= 120\times11{,}6\ \mathrm{L} \\
&= 1\,392\ \mathrm{L}, \\
m &= \rho_{\text{eau}}V_{\text{jour}} \\
&= 1\,392\ \mathrm{kg}.
\end{aligned}
$$

À chaque étape, l’énergie est le produit de la masse par l’énergie massique du DT2.

```text
Étape                         Wh par kg     Wh par jour
Neige de −10 °C à 0 °C           5,72          7 962,24
Fusion à 0 °C                   92,5         128 760
Eau liquide de 0 °C à 10 °C     11,7          16 286,40
```

$$
\begin{aligned}
E_{\text{jour}} &= m(e_{\text{neige}}+e_{\text{fusion}}+e_{\text{eau}}) \\
&= \frac{1\,392(5{,}72+92{,}5+11{,}7)}{1\,000}\ \mathrm{kWh} \\
&\approx \boxed{153\ \mathrm{kWh}}.
\end{aligned}
$$

Le DT5 affiche 154 kWh pour ce même poste : l’écart d’environ 1 kWh ne se retrouve pas avec les valeurs du DT2, et le calcul demandé donne 153 kWh.

### Q1.2.3

#### Solution

Les **trois cases grisées du DR3** portent, de gauche à droite, les signes **« = », « + », « + »**. La courte décharge entre les deux charges est déjà indiquée.

- **De 5 h à environ 9 h, maintien (=).** La production est insuffisante et la charge de 29 % est inférieure au seuil de 30 %. La cogénération assure l’appoint.
- **D’environ 9 h à un peu avant midi, charge (+).** Les batteries non pleines absorbent l’excédent photovoltaïque.
- **Autour de midi, décharge (−).** La demande dépasse temporairement la production.
- **D’environ 13 h à 16 h, charge (+).** La production photovoltaïque redevient excédentaire.

### Q1.2.4

#### Solution

Entre 15 h et 19 h, la salle commune se remplit et la puissance appelée atteint près de 14 kW. À 21 h, les 120 occupants sont au dortoir. La puissance continue de baisser et atteint 5 à 6 kW vers 22 h. Entre 2 h et 3 h, une grande partie des occupants revient en salle commune et la puissance remonte à environ 11 kW. Elle baisse à nouveau au départ des alpinistes, vers 5 h.

**À effectif total égal, l’occupation de la salle commune entraîne une consommation électrique plus forte que celle du dortoir**, notamment pour l’éclairage et la ventilation.

### Q1.2.5

#### Solution

Par beau temps, la somme des cinq postes électriques du DT5 donne, sur une journée,

$$
\begin{aligned}
E_{\text{élec}} &= (7+6+30+8+41)\ \mathrm{kWh} \\
&= \boxed{92\ \mathrm{kWh}}.
\end{aligned}
$$

Les modules photovoltaïques produisent 69 kWh. À charge identique des batteries en début et en fin de journée, le complément vaut

$$
\begin{aligned}
E_{\text{complément}} &= E_{\text{élec}}-E_{\text{photovoltaïque}} \\
&= \boxed{23\ \mathrm{kWh}}.
\end{aligned}
$$

**Même par beau temps, la cogénération doit fournir chaque jour un quart de l’électricité consommée.** Elle fournit simultanément 40 kWh de chaleur d’après le DT5.

### Q1.2.6

#### Solution

Le refuge limite ses besoins grâce à son enveloppe et à des équipements performants. Il exploite le soleil pour produire de l’électricité et de la chaleur, et récupère la chaleur des occupants pour faire fondre la neige. Les batteries décalent l’utilisation de l’électricité solaire. Les huit réservoirs, d’une capacité totale de 24 m³, permettent de disposer d’eau froide lorsque le fondoir ne produit plus.

Même avec ces réserves, il manque 23 kWh d’électricité par jour de beau temps à occupation nominale. La cogénération assure l’appoint électrique et thermique avec du combustible livré par hélicoptère. **Le refuge fonctionne sans raccordement aux réseaux, mais son autonomie énergétique reste partielle.**

## 1.3 — Quel est l’intérêt d’avoir une gestion technique à distance du refuge ?

### Q1.3.1

#### Solution

1. La sonde délivre une tension de 0 à 10 V. Le signal est **analogique**.
2. Le réseau IP transporte des messages **numériques**.
3. La pompe présente ou non un défaut. Le signal est **tout ou rien (TOR)**.
4. Les compteurs transmettent des trames **numériques** sur la liaison Modbus RS485.

La passerelle doit communiquer sans fil sur 10 km jusqu’à la vallée. Le Wi-Fi et ZigBee ne portent qu’à 140 m et 100 m selon le DT7. Ethernet et RS485 sont filaires. **Le GPRS/2G+ convient** car sa portée annoncée atteint 12 km.

### Q1.3.2

#### Solution

La sonde délivre de 0 à 10 V pour une température de 0 à 50 °C. À 7 °C, la tension et le nombre entier associé dans l’automate A2 valent

$$
\begin{aligned}
U &= U_{\text{max}}\frac{T}{T_{\text{max}}} \\
&= 10\times\frac{7}{50}\ \mathrm{V} \\
&= \boxed{1{,}4\ \mathrm{V}}, \\
N &= N_{\text{max}}\frac{U}{U_{\text{max}}} \\
&= 1\,000\times\frac{1{,}4}{10} \\
&= \boxed{140}.
\end{aligned}
$$

La décomposition de 140 en puissances de deux donne $140=128+8+4$. En binaire,

$$
\boxed{N=(1000\,1100)_2}.
$$

### Q1.3.3

#### Solution

Le masque /24, soit 255.255.255.0, laisse huit bits pour les hôtes. On réserve 10.121.33.0 au réseau et 10.121.33.255 à la diffusion.

**Les adresses attribuables vont de 10.121.33.1 à 10.121.33.254 incluses.** Les $2^8-2$ adresses utilisables, soit 254, suffisent pour les cinq machines du DT6, à savoir la passerelle, les trois automates et le poste local.

### Q1.3.4

#### Solution

Les crochets repèrent les champs à entourer sur le DR4, en notation hexadécimale.

```text
Requête    [11] 03 00 81 00 01 25 3D
Réponse     11  03 02 [04 CD] 02 8E
```

Entourer **en bleu** le numéro du compteur `11` au début de la requête et **en vert** les deux octets `04 CD` de la mesure dans la réponse.

Le premier octet de la réponse reprend le numéro du compteur. Le troisième octet, `02`, annonce une donnée de deux octets. Les deux derniers, `02 8E`, constituent le champ de contrôle.

### Q1.3.5

#### Solution

L’adresse `11` en hexadécimal vaut $1\times16+1$, soit 17 en décimal. Il s’agit du **compteur C**. La requête lit un mot à l’adresse `00 81`, celle de la puissance active totale absorbée, exprimée en watts dans le DT9.

Le poids fort est transmis en premier. Le mot `04 CD` donne

$$
\begin{aligned}
P &= (4\times 16^2+12\times16+13)\ \mathrm{W} \\
&= \boxed{1\,229\ \mathrm{W}}.
\end{aligned}
$$

### Q1.3.6

#### Solution

**En période d’inoccupation**, l’automate peut alerter le poste distant si la température passe sous 7 °C ou si une pompe tombe en panne. Le gestionnaire peut alors intervenir avant que les installations ne gèlent.

**En période d’occupation**, le suivi de l’eau, de l’électricité et de la chaleur permet de repérer une surconsommation, de comparer production et besoins et d’adapter les commandes aux usages. Les historiques permettent d’évaluer l’autonomie du refuge et de prévoir les ravitaillements.

## 1.4 — Pourquoi choisir une unité de cogénération pour satisfaire les besoins énergétiques du refuge en cas de mauvais temps ?

### Q1.4.1

#### Solution

Dans le DR5, les panneaux et les batteries n’apportent aucune énergie électrique. L’alternateur doit fournir 94 kWh en 7 h. Sa puissance moyenne pendant le fonctionnement est

$$
\begin{aligned}
P_{\text{élec,moy}} &= \frac{E_{\text{élec}}}{t} \\
&= \frac{94}{7}\ \mathrm{kW} \\
&\approx \boxed{13{,}43\ \mathrm{kW}}.
\end{aligned}
$$

### Q1.4.2

#### Solution

Les deux moteurs tournent au régime nominal de **2 000 tr/min** (DT11). Sans glissement, la vitesse de rotation de la poulie menée rapportée à celle de la poulie menante est égale au rapport inverse des diamètres. D’après le DT13,

$$
\begin{aligned}
r &= \frac{56}{50}\times\frac{118}{106} \\
&\approx 1{,}247, \\
n_{\text{alt}} &= r\,n_{\text{moteur}} \\
&\approx \boxed{2\,494\ \mathrm{tr/min}}.
\end{aligned}
$$

En divisant le nombre de tours par minute par 60, on obtient la fréquence de rotation mécanique.

$$
\begin{aligned}
f_{\text{rot}} &= \frac{n_{\text{alt}}}{60} \\
&\approx \boxed{41{,}6\ \mathrm{Hz}}.
\end{aligned}
$$

### Q1.4.3

#### Solution

Le rendement de la transmission par poulies et celui de l’alternateur se multiplient.

$$
\begin{aligned}
\eta &= 0{,}82\times0{,}86 \\
&= 0{,}7052.
\end{aligned}
$$

Pour les **13 kW électriques nominaux** imposés à cette question, le DR5 se complète par

$$
\begin{aligned}
P_{\text{moteur}} &= \frac{P_{\text{élec}}}{\eta} \\
&= \frac{13}{0{,}7052}\ \mathrm{kW} \\
&\approx \boxed{18{,}43\ \mathrm{kW}}.
\end{aligned}
$$

Le moteur à gaz de 17 kW est insuffisant. **On choisit le moteur diesel de 21 kW.** Pour fournir exactement 94 kWh en 7 h, il faudrait $94/(7\times0{,}7052)$ kW mécaniques, soit environ 19,04 kW. Le choix reste le même.

### Q1.4.4

#### Solution

Avec un débit volumique $q_v$ de 6,7 L/h pendant 7 h, le volume consommé par journée de mauvais temps vaut

$$
\begin{aligned}
V &= q_v\,t \\
&= 6{,}7\times7\ \mathrm{L} \\
&= 46{,}9\ \mathrm{L}.
\end{aligned}
$$

La masse volumique du diesel de 850 kg/m³ correspond à 0,850 kg/L. La masse consommée vaut donc

$$
\begin{aligned}
m &= \rho\,q_v\,t \\
&= 0{,}850\times6{,}7\times7\ \mathrm{kg} \\
&= 39{,}865\ \mathrm{kg}.
\end{aligned}
$$

**La consommation nominale est d’environ 39,9 kg par jour.**

### Q1.4.5

#### Solution

Le nombre de journées entières est la partie entière du rapport de la masse livrée à la masse consommée par jour.

$$
\begin{aligned}
N &= \left\lfloor\frac{400}{39{,}865}\right\rfloor \\
&= \boxed{10}.
\end{aligned}
$$

Dix jours demandent 398,65 kg. La masse restante de 1,35 kg ne suffit pas pour une onzième journée.

### Q1.4.6

#### Solution

Pour des services énergétiques équivalents, on additionne les consommations du groupe et de la chaudière (DT10). Chaque livraison apporte au plus 400 kg de combustible.

Le groupe et la chaudière consomment ensemble $38+10=48$ kg de gaz ou $51+13=64$ kg de diesel par jour.

```text
Solution                    kg/jour   kg en 10 j   Jours entiers
Cogénération diesel          39,865      398,65         10
Groupe et chaudière gaz      48          480             8
Groupe et chaudière diesel   64          640             6
```

Avec les productions séparées, les autonomies sont de $400/48$ jours au gaz et $400/64$ jours au diesel, soit respectivement 8,33 et 6,25 jours environ.

**La cogénération diesel est la solution la plus économe en masse de combustible.** La récupération de chaleur permet d’économiser environ 24,1 kg de diesel par jour par rapport aux deux appareils diesel séparés. L’intervalle entre deux livraisons augmente de deux jours par rapport à la solution au gaz et de quatre jours par rapport à la production séparée au diesel. Le nombre de vols en hélicoptère diminue donc sur la saison.

## Partie 2 — Avec quel matériau construire la structure du refuge ?

## Dilatation de la structure

### Q2.1

#### Solution

Les températures extrêmes du DT15 sont −32,5 °C en février et 5,6 °C en juin et en août. L’écart maximal vaut

$$
\begin{aligned}
\Delta T &= T_{\text{max}}-T_{\text{min}} \\
&= \bigl(5{,}6-(-32{,}5)\bigr)\ \mathrm{K} \\
&= 38{,}1\ \mathrm{K}.
\end{aligned}
$$

Pour une longueur initiale $L_0$ et un coefficient de dilatation $\alpha$, l’allongement relatif exprimé en pourcentage se calcule par

$$
100\,\frac{\Delta L}{L_0}=100\,\alpha\,\Delta T.
$$

- **Bois lamellé-collé.** Avec $\alpha=4\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,01524 %**, soit 7,62 mm.
- **Acier.** Avec $\alpha=11\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,04191 %**, soit 20,96 mm.
- **Béton armé.** Avec $\alpha=10\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,03810 %**, soit 19,05 mm.

### Q2.2

#### Solution

Le DT14 impose une dilatation strictement inférieure à 0,02 % de la longueur, soit moins de 10 mm pour 50 m. **Seul le bois lamellé-collé satisfait cette exigence**, avec 7,62 mm.

## Résistance au feu

### Q2.3

#### Solution

La structure doit conserver au moins 60 % de sa capacité portante pendant une heure. Sur le DT17, à 60 min, **le bois lamellé-collé conserve environ 65 % de sa capacité initiale**. Sa courbe reste au-dessus du seuil durant toute l’heure. Les courbes de l’acier et du béton atteignent zéro vers 30 et 50 min respectivement. **Seul le bois satisfait le critère.**

## Bilan carbone

### Q2.4

#### Solution

L’arbre absorbe du dioxyde de carbone par photosynthèse et incorpore le carbone dans le bois. Ce carbone reste stocké dans la poutre. Dans le périmètre du DR6, le stockage comptabilisé dépasse les émissions d’extraction et de fabrication. **Le facteur net du lamellé-collé est donc négatif.**

### Q2.5

#### Solution

Pour une masse linéique $\mu$ et une longueur $L$, la masse vaut $m=\mu L$. Le nombre de rotations est le quotient de la masse en kilogrammes par 500 kg, arrondi à l’entier supérieur. Chaque aller-retour émet 184 kg éq. CO₂. Le facteur de fabrication s’applique à la masse en tonnes.

La poutre en bois de 50 m pèse $60\times50=3\,000$ kg. Les 3 t demandent six rotations. Pour le bois, le bilan exprimé en kg éq. CO₂ vaut

$$
\begin{aligned}
B_{\text{transport}} &= 6\times184 \\
&= 1\,104, \\
B_{\text{fabrication}} &= 3\times(-917) \\
&= -2\,751, \\
B_{\text{total}} &= 1\,104-2\,751 \\
&= \boxed{-1\,647}.
\end{aligned}
$$

Dans le DR6, les trois dernières lignes sont exprimées en kg éq. CO₂.

```text
Poste                          Lamellé-collé  Acier IPE 300  Béton armé
Masse en kg                         3 000          2 110       12 500
Allers-retours                          6              5           25
Transport                           1 104            920        4 600
Extraction et fabrication          −2 751          4 526       10 775
Total                              −1 647          5 446       15 375
```

L’acier nécessite un vol de moins que le bois. En revanche, sur l’ensemble des postes étudiés, **le bois lamellé-collé minimise le bilan carbone de la poutre**, conformément à l’objectif environnemental du DT14.

## Vérification de la résistance d’un élément de structure du refuge

### Q2.6

#### Solution

La barre AE est articulée aux deux extrémités et son poids est négligé. Les efforts sont axiaux. Sur les diagrammes du DT18, la contrainte normale est constante le long de la barre.

- **Cas n° 1, refuge occupé** — la contrainte de −2,1 MPa correspond à une **compression**.
- **Cas n° 2, refuge vide** — la contrainte de +3,2 MPa correspond à une **traction**.

### Q2.7

#### Solution

L’effort de 184 kN sur la section carrée de côté 240 mm confirme la contrainte de traction lue sur le DT18.

$$
\begin{aligned}
\sigma_{\text{calculée}} &= \frac{F}{S} \\
&= \frac{184\,000}{240^2}\ \mathrm{N/mm^2} \\
&\approx 3{,}2\ \mathrm{MPa}.
\end{aligned}
$$

La contrainte limite en traction du bois GL 28h est de 19,5 MPa. Avec la contrainte de la simulation, le coefficient de sécurité réel vaut

$$
\begin{aligned}
s &= \frac{\sigma_{\text{limite en traction}}}{\sigma_{\text{calculée}}} \\
&= \frac{19{,}5}{3{,}2} \\
&\approx \boxed{6{,}09}.
\end{aligned}
$$

Le minimum exigé est de 3. **La section de la barre AE convient en traction dans le cas n° 2.**

## Synthèse

### Q2.8

#### Solution

**Le choix du bois lamellé-collé est justifié pour l’ossature du refuge.** Malgré les fortes variations de température en altitude, la poutre de 50 m s’allonge de seulement 7,62 mm. Le bois conserve environ 65 % de sa capacité portante après une heure d’incendie, ce qui répond à l’exigence d’évacuation. Sous vent latéral, la barre AE travaille selon le cas en compression ou en traction. Dans le cas de traction étudié, son coefficient de sécurité dépasse le minimum imposé.

L’héliportage de la poutre en bois demande six rotations, contre vingt-cinq pour le béton et cinq pour l’acier. En incluant l’extraction et la fabrication, le bois présente le bilan carbone le plus faible des trois solutions.

## Bilan

L’enveloppe limite les besoins thermiques. Le soleil, la récupération de chaleur et le stockage réduisent les besoins d’approvisionnement, mais la cogénération reste indispensable. Par mauvais temps, 400 kg de diesel assurent **dix jours entiers** de fonctionnement au régime étudié. Pour la structure, **le lamellé-collé** satisfait les critères de dilatation et de tenue au feu, et la résistance en traction de la barre AE est vérifiée.
