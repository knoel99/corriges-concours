# Bac technologique STI2D — Enseignements technologiques transversaux, Polynésie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f321721fe3789c250571a3bde9efc9a155c71ed4#diff-da92706c226d9ce0236ba32aad26e69801dcd81895c9c15f8bba0e2e463b80af) |

## Présentation du sujet

Au refuge du Goûter, à 3 835 m d’altitude, l’eau provient de la neige et les approvisionnements arrivent par hélicoptère. Comment limiter les livraisons tout en hébergeant 120 personnes et en maintenant les installations hors gel l’hiver ?

L’épreuve d’enseignements technologiques transversaux dure **4 h** (coefficient 8, calculatrice autorisée). Ses **31 questions** se répartissent en deux parties indépendantes.

- **Partie 1, 3 h.** Étudier les déperditions, faire les bilans d’eau et d’énergie, suivre les informations de la sonde jusqu’au poste distant, puis choisir le moteur de cogénération. Les quatre synthèses demandent de relier les résultats au problème de l’isolement.
- **Partie 2, 1 h.** Comparer trois matériaux, puis vérifier une barre de l’ossature. Les critères sont de nature différente. Certains imposent un seuil à respecter, d’autres demandent de minimiser un impact.

Les tableaux de surfaces (Q1.1.1), la mise à l’échelle de la sonde (Q1.3.2) et la dilatation (Q2.1) donnent des points d’entrée rapides. Les questions les plus délicates concernent les décisions de l’automate (Q1.2.3) et les deux niveaux de puissance de l’alternateur (Q1.4.1 et Q1.4.3). Garder quelques minutes dans chaque partie pour vérifier les unités et compléter les documents réponses DR1 à DR6.

## Partie 1 — Comment tendre vers un refuge autonome ?

La première économie se fait sur le besoin de chaleur. On pourra ensuite déterminer ce que fournissent les ressources locales et ce qui reste à apporter par le combustible.

## 1.1 — Comment choisir l’enveloppe du refuge afin de limiter les déperditions thermiques ?

**Rappel de cours.** La compacité compare le volume du bâtiment à la surface d’échange. À l’échelle d’une paroi, la résistance thermique surfacique mesure l’opposition au passage de la chaleur à travers un mètre carré.

### Q1.1.1

> [!INDICATION]
> Faire l’inventaire des faces de chaque solide, en tenant compte de la définition des parois extérieures donnée dans le sujet.

> [!INDICATION]
> Regrouper les faces identiques. Conserver le volume indiqué dans les trois colonnes du DR1 pour former le quotient demandé.

#### Solution

Le parallélépipède possède deux bases carrées de côté 11,10 m, dont celle au sol, et quatre rectangles de hauteur 13 m. Le cube possède six carrés de côté 11,70 m. Pour une base de côté $a$, une hauteur $h$ et une arête de cube $b$, on obtient

$$
\begin{aligned}
S_{\text{pavé}} &= 2a^2+4ah \\
&= (2\times11{,}10^2+4\times11{,}10\times13)\ \mathrm{m^2} \\
&= 823{,}62\ \mathrm{m^2}, \\
S_{\text{cube}} &= 6b^2 \\
&= 6\times11{,}70^2\ \mathrm{m^2} \\
&= 821{,}34\ \mathrm{m^2}.
\end{aligned}
$$

Le volume de référence est de 1 600 m³. La compacité $C=V/S$ s’exprime en mètres car on divise des mètres cubes par des mètres carrés.

```text
Forme                  Surface (m²)    Compacité (m)
Parallélépipède            823,62          1,943
Cube                       821,34          1,948
Ovoïde                     640             2,500
```

> [!PIEGE]
> Les cotes du dessin sont arrondies. Recalculer les volumes avec ces cotes ferait varier légèrement le volume d’une colonne à l’autre et fausserait la comparaison demandée.

### Q1.1.2

> [!INDICATION]
> À volume constant, examiner l’effet d’une diminution du dénominateur sur la compacité, puis relier cette variation à la surface qui perd de la chaleur.

#### Solution

La plus grande compacité est celle de l’ovoïde. On peut mesurer l’avantage par rapport au cube, qui est le plus compact des deux autres bâtiments. La fraction de surface économisée vaut

$$
\begin{aligned}
g &= \frac{S_{\text{cube}}-S_{\text{ovoïde}}}{S_{\text{cube}}} \\
&= \frac{821{,}34-640}{821{,}34} \\
&\approx 0{,}221.
\end{aligned}
$$

Chaque mètre carré perdant la même puissance dans les conditions de comparaison, **la forme ovoïde réduit d’environ 22 % les pertes par les parois par rapport au cube**, pour le même volume chauffé.

### Q1.1.3

> [!INDICATION]
> Sur la coupe, identifier la couche de laine de roche, relever son épaisseur et sa conductivité, puis regarder les unités de la colonne du DR2.

> [!INDICATION]
> La chaleur traverse successivement toutes les couches. Quelle grandeur s’additionne dans cette disposition ?

#### Solution

**Rappel de cours.** La résistance thermique surfacique d’une couche homogène est le quotient de son épaisseur $e$ en mètres par sa conductivité $\lambda$. Une couche plus épaisse ou moins conductrice oppose davantage de résistance.

Les 30 mm de laine de roche correspondent à 0,030 m. On calcule

$$
\begin{aligned}
R_{\text{laine}} &= \frac{e}{\lambda} \\
&= \frac{0{,}030}{0{,}041}\ \mathrm{m^2\cdot K\cdot W^{-1}} \\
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

Le même flux traverse les couches en série. Leurs résistances s’ajoutent, y compris la contribution des autres éléments.

$$
\begin{aligned}
R_{\text{paroi}} &= R_{\text{panneau}}+R_{\text{isolation}}+R_{\text{laine}}+R_{\text{autres}} \\
&\approx (1{,}82+5{,}26+0{,}732+0{,}10)\ \mathrm{m^2\cdot K\cdot W^{-1}} \\
&\approx \boxed{7{,}912\ \mathrm{m^2\cdot K\cdot W^{-1}}}.
\end{aligned}
$$

### Q1.1.4

> [!INDICATION]
> Repérer le sens de l’inégalité sur chaque ligne du tableau des standards. Pour quantifier la performance, faire le rapport à la valeur la plus exigeante.

#### Solution

Les trois valeurs de référence du sujet sont des minima. Elles valent, en $\mathrm{m^2\cdot K\cdot W^{-1}}$, 2,5 pour le type RT 2000, 3 pour le type RT 2005 et 4 pour le type RT 2012. Le rapport au plus grand minimum vaut

$$
\begin{aligned}
\frac{R_{\text{paroi}}}{R_{\text{RT 2012}}} &\approx \frac{7{,}912}{4} \\
&\approx 1{,}98.
\end{aligned}
$$

**La résistance de la paroi atteint environ 1,98 fois le minimum RT 2012 et dépasse les trois seuils.** Cette comparaison porte sur l’isolation de la paroi opaque étudiée.

### Q1.1.5

> [!INDICATION]
> Reprendre séparément l’effet de la géométrie et celui des matériaux. Chercher dans l’expression de la puissance perdue sur quel terme agit chaque choix.

#### Solution

Pour un écart de température $\Delta T$, la puissance perdue par mètre carré est $\Delta T/R_{\text{paroi}}$. Sur une surface homogène $S$, on obtient

$$
\Phi=\frac{S\,\Delta T}{R_{\text{paroi}}}.
$$

L’ovoïde réduit la surface au numérateur. L’isolation augmente la résistance au dénominateur. Pour une même température intérieure, il faut donc apporter moins de chaleur pour compenser les pertes. **Les deux choix abaissent durablement la consommation de chauffage par des moyens passifs.**

> [!METHODE]
> Pour contrôler le sens d’une formule, imaginer que l’on double la surface, puis que l’on double la résistance seule. Dans le premier cas la puissance perdue double, dans le second elle est divisée par deux.

## 1.2 — Comment tendre vers une autonomie énergétique totale ?

Le DT1 montre les trajets de l’énergie. Le DT3 donne les règles de gestion à un instant donné et le DT5 fait le bilan sur une journée. Il faut donc choisir le document en fonction de l’échelle de temps de la question.

### Q1.2.1

> [!INDICATION]
> Pour chaque flèche du DT1, identifier ce qui circule entre les deux composants. Le DT12 aide à distinguer les deux sorties de la cogénération.

> [!INDICATION]
> Pour le DR3, examiner si l’appareil change la nature de l’énergie, en modifie les caractéristiques ou permet de la restituer plus tard.

#### Solution

Le combustible entre dans le moteur. L’alternateur fournit de l’électricité et l’échangeur récupère la chaleur du moteur. Côté photovoltaïque, le rayonnement arrive sur les cellules et les régulateurs gèrent ensuite un courant électrique.

1. **Énergie chimique** du combustible qui alimente le moteur.
2. **Énergie solaire** reçue par les modules photovoltaïques.
3. **Énergie électrique** fournie par les modules aux régulateurs.
4. **Énergie électrique** échangée entre les régulateurs et les batteries.
5. **Énergie thermique** récupérée sur l’unité de cogénération.

On complète ensuite le DR3 en retenant la fonction principale de chaque constituant.

```text
Constituant                    Convertir   Stocker   Adapter
Onduleur                           —          —         X
Capteur solaire thermique          X          —         —
Batterie électrique                —          X         —
Pompes du circuit d’eau froide     X          —         —
```

L’onduleur adapte le courant continu à l’alimentation alternative des récepteurs. Le capteur transforme le rayonnement en chaleur. Les pompes fournissent de l’énergie hydraulique à partir d’électricité. La batterie conserve de l’énergie pour une utilisation ultérieure.

> [!PIEGE]
> Une batterie stocke de l’énergie sous forme chimique, mais le repère 4 se trouve sur ses fils de raccordement. Le type d’énergie à inscrire dépend de l’emplacement exact de la flèche.

### Q1.2.2

> [!INDICATION]
> Remonter les trois arrivées de chaleur du fondoir sur le DT1. Pour le calcul, commencer par la quantité d’eau quotidienne nécessaire à l’ensemble du refuge.

> [!INDICATION]
> Décrire l’état de l’eau à chaque étape entre la neige à −10 °C et l’eau liquide à 10 °C. Quelle transformation demande de l’énergie alors que la température reste constante ?

#### Solution

Le fondoir reçoit de la chaleur provenant des **capteurs solaires thermiques**, des **occupants de la salle commune** par les échangeurs des ventilo-convecteurs et de la **combustion dans l’unité de cogénération**.

Le volume d’eau est le produit de l’effectif par le besoin individuel. Pour une journée,

$$
\begin{aligned}
V &= 120\times11{,}6\ \mathrm{L} \\
&= 1\,392\ \mathrm{L}.
\end{aligned}
$$

À raison d’environ 1 kg par litre d’eau liquide, la masse à faire fondre est de 1 392 kg. La masse se conserve lors de la fusion.

**Rappel de cours.** La chaleur sensible fait varier la température d’une substance. La chaleur latente de fusion fait passer la glace à l’état liquide à température constante. Les valeurs du DT2 sont déjà des énergies par kilogramme pour chaque étape entière.

```text
Étape                         Wh par kg     Wh par jour
Neige de −10 °C à 0 °C           5,72          7 962,24
Fusion à 0 °C                   92,5         128 760
Eau liquide de 0 °C à 10 °C     11,7          16 286,40
```

$$
\begin{aligned}
E_{\text{jour}} &= m(e_{\text{neige}}+e_{\text{fusion}}+e_{\text{eau}}) \\
&= 153\,008{,}64\ \mathrm{Wh} \\
&\approx \boxed{153\ \mathrm{kWh}}.
\end{aligned}
$$

La fusion seule représente près de 84 % du besoin. On comprend ainsi pourquoi la production d’eau froide est un poste thermique important. Le DT5 affiche 154 kWh pour ce même poste : l’écart d’environ 1 kWh ne se retrouve pas avec les valeurs du DT2, et le calcul demandé donne 153 kWh.

> [!PIEGE]
> La ligne du DT2 qui commence à −15 °C correspond à une autre température initiale. Multiplier à nouveau les énergies massiques par un écart de température compterait deux fois le réchauffement.

### Q1.2.3

> [!INDICATION]
> Sur le DR3, distinguer les zones grisées à compléter de la bande blanche déjà renseignée. Dans chaque zone, regarder quelle courbe est au-dessus de l’autre.

> [!INDICATION]
> Lorsque la demande dépasse la production, suivre la branche de droite du DT3 jusqu’au test sur le niveau de charge. Lorsque la production est excédentaire, utiliser l’hypothèse sur la charge maximale.

#### Solution

La courbe en pointillés représente la puissance photovoltaïque. La courbe continue représente la puissance consommée. Le DT3 donne deux décisions différentes en cas de déficit selon que la charge des batteries est inférieure ou non à 30 %.

- **De 5 h à environ 9 h**, les panneaux produisent trop peu. Les batteries sont à 29 %. La cogénération assure l’appoint et préserve leur charge. On inscrit **« = »**.
- **D’environ 9 h à un peu avant midi**, la production dépasse les besoins. Les batteries ne sont jamais pleines dans ce scénario. Elles absorbent l’excédent. On inscrit **« + »**.
- **Autour de midi, jusqu’à environ 13 h**, la demande devient supérieure à la production. Le DR3 indique déjà une décharge par le signe **« − »**.
- **D’environ 13 h à 16 h**, la courbe de production repasse au-dessus de celle de la consommation. Les batteries se rechargent. On inscrit **« + »**.

**Les cases à remplir sont donc « = », « + », « + »**, de gauche à droite. En lisant aussi la bande déjà renseignée, la succession complète est maintien, charge, décharge, charge.

> [!METHODE]
> Le signe « = » signifie que la charge des batteries reste stable. La cogénération peut équilibrer un déficit photovoltaïque pendant ce temps.

### Q1.2.4

> [!INDICATION]
> Comparer deux heures où le refuge accueille le même nombre de personnes, mais où ces personnes ne se trouvent pas dans la même pièce.

#### Solution

On reporte les heures du DT4 sur l’axe horizontal du DR3. La courbe continue du DR3 renseigne sur la puissance électrique appelée par tout le refuge.

- **De 15 h à 19 h**, la salle commune passe d’environ 48 à 120 personnes. La puissance monte d’environ 10 kW à près de 14 kW.
- **De 21 h à 22 h**, les 120 personnes sont au dortoir. La puissance passe d’environ 9 kW à moins de 6 kW.
- **Entre 2 h et 3 h**, environ 96 personnes sont revenues dans la salle commune et 24 restent au dortoir. La puissance remonte à environ 11 kW.
- **Vers 5 h**, la salle commune se vide au départ des alpinistes. La puissance revient vers 9 kW.

Entre 19 h et 22 h, l’effectif total reste à 120, alors que la puissance appelée est divisée par plus de deux. **L’activité en salle commune sollicite davantage les équipements électriques que le repos au dortoir.** L’éclairage et la ventilation contribuent notamment à cette différence.

### Q1.2.5

> [!INDICATION]
> Sélectionner dans le DT5 la colonne de beau temps et les seules lignes qui représentent des usages électriques. Comparer leur somme à la production photovoltaïque.

> [!INDICATION]
> Examiner l’état des batteries au début et à la fin du cycle du DR3. Peuvent-elles apporter un complément net chaque jour dans ces conditions ?

#### Solution

Les cinq postes de consommation sont les composants divers, l’éclairage, les pompes et la ventilation, les matériels de cuisine et le traitement des eaux usées. Leur somme sur la journée vaut

$$
\begin{aligned}
E_{\text{consommée}} &= (7+6+30+8+41)\ \mathrm{kWh} \\
&= \boxed{92\ \mathrm{kWh}}.
\end{aligned}
$$

Le photovoltaïque apporte 69 kWh, soit les trois quarts du besoin. Les batteries reviennent à 29 % de charge. À stock inchangé sur un cycle, l’énergie électrique manquante est

$$
\begin{aligned}
E_{\text{cogénération}} &= E_{\text{consommée}}-E_{\text{photovoltaïque}} \\
&= (92-69)\ \mathrm{kWh} \\
&= \boxed{23\ \mathrm{kWh}}.
\end{aligned}
$$

**L’unité de cogénération doit donc fonctionner quotidiennement**, même par beau temps à 120 occupants. La ligne correspondante du DT5 confirme cet apport électrique et indique une récupération simultanée de 40 kWh de chaleur.

> [!PIEGE]
> Le DT5 indique aussi 182 kWh de production solaire thermique. Cette énergie alimente des usages thermiques. L’ajouter aux 69 kWh photovoltaïques ne permettrait pas d’établir le bilan électrique.

### Q1.2.6

> [!INDICATION]
> Classer les solutions du refuge selon leur rôle dans la réduction des besoins, la production locale et le décalage entre production et utilisation. Terminer par ce qu’il faut encore apporter de la vallée.

#### Solution

L’enveloppe isolante et les équipements performants limitent les consommations. Les modules photovoltaïques fournissent de l’électricité et les capteurs solaires thermiques de la chaleur. Le fondoir récupère aussi la chaleur des occupants. Les batteries rendent disponible une partie de l’électricité solaire après les périodes de production. Les huit réservoirs de 3 000 L permettent de conserver **24 m³ d’eau froide** pour les jours où la fonte est insuffisante.

Ces réserves permettent d’adapter les horaires de production aux besoins. Même par beau temps, la cogénération doit fournir les 23 kWh électriques quotidiens manquants et sa chaleur est récupérée. **L’autonomie reste partielle puisque l’hélicoptère doit livrer le combustible.**

> [!METHODE]
> Pour apprécier le rôle d’un stock, exprimer sa capacité en jours de consommation. Si les réservoirs sont pleins, le quotient $24\,000/1\,392$ représente environ 17 jours d’eau froide à occupation nominale, en l’absence de nouvel apport.

## 1.3 — Quel est l’intérêt d’avoir une gestion technique à distance du refuge ?

Une mesure suit plusieurs étapes avant d’être visible dans la vallée. La sonde traduit une température en tension, l’automate code cette tension et la passerelle transmet les données. Les compteurs disposent de leur propre liaison avec la passerelle.

### Q1.3.1

> [!INDICATION]
> Examiner ce que reçoit le destinataire à chaque repère du DT6. Peut-il lire une grandeur continue, seulement deux états ou une suite d’octets ?

> [!INDICATION]
> Dans le DT7, appliquer les contraintes de distance et de support physique avant de comparer les débits.

#### Solution

**Rappel de cours.** Un signal analogique peut prendre toutes les valeurs d’une plage. Un signal tout ou rien représente deux états. Une liaison numérique transporte des informations codées sous forme de bits.

1. La sonde délivre une tension de 0 à 10 V. Le signal est **analogique**.
2. Le réseau IP transporte des messages **numériques**.
3. La pompe présente ou non un défaut. Le signal est **tout ou rien (TOR)**.
4. Les compteurs transmettent des trames **numériques** sur la liaison Modbus RS485.

Il faut une liaison sans fil sur 10 km. Le Wi-Fi et ZigBee sont limités respectivement à 140 m et 100 m dans le DT7. Les deux autres, RS485 (1 200 m) et Ethernet (100 m), sont filaires. **Le GPRS/2G+**, avec une portée annoncée de 12 000 m, est la seule proposition du tableau compatible avec la distance demandée.

### Q1.3.2

> [!INDICATION]
> La fiche DT8 comporte plusieurs plages. Choisir celle de la température et exprimer la mesure comme une fraction de la pleine échelle.

> [!INDICATION]
> Appliquer cette fraction aux deux échelles successives. Pour passer en binaire, décomposer l’entier en puissances de deux distinctes.

#### Solution

La sortie température varie de 0 à 10 V lorsque la température va de 0 à 50 °C. Les deux échelles partent de zéro, ce qui permet un calcul de proportionnalité. La sensibilité est de 0,2 V par degré Celsius.

$$
\begin{aligned}
U &= U_{\text{max}}\frac{T}{T_{\text{max}}} \\
&= 10\times\frac{7}{50}\ \mathrm{V} \\
&= \boxed{1{,}4\ \mathrm{V}}.
\end{aligned}
$$

L’automate A2 associe l’entier 1 000 à 10 V. Le nombre interne est donc

$$
\begin{aligned}
N &= 1\,000\frac{U}{U_{\text{max}}} \\
&= 1\,000\times\frac{1{,}4}{10} \\
&= \boxed{140}.
\end{aligned}
$$

Les trois poids nécessaires pour former 140 sont 128, 8 et 4.

```text
Poids    128   64   32   16    8    4    2    1
Bit        1    0    0    0    1    1    0    0
```

$$
\boxed{(140)_{10}=(1000\,1100)_2}.
$$

> [!PIEGE]
> Les 24 V indiqués en tête du DT8 servent à alimenter la sonde. La conversion de la mesure se fait sur la plage de sa sortie température.

### Q1.3.3

> [!INDICATION]
> Compter les bits qui restent disponibles pour les hôtes, puis identifier les deux valeurs du dernier octet qui ont un rôle particulier.

#### Solution

Une adresse IPv4 comporte 32 bits. Le préfixe /24 fixe les trois premiers octets à 10.121.33. Le dernier octet peut prendre 256 valeurs.

- L’adresse 10.121.33.0 désigne le réseau.
- Les adresses **de 10.121.33.1 à 10.121.33.254 incluses** peuvent être attribuées aux machines.
- L’adresse 10.121.33.255 est réservée à la diffusion.

Le nombre d’adresses utilisables est

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-24}-2 \\
&= 254.
\end{aligned}
$$

Le réseau local du DT6 relie la passerelle, les automates A1, A2 et A3 et le poste local de gestion technique. **Le masque 255.255.255.0 convient aux cinq machines.** Les compteurs du bus RS485 sont identifiés sur ce bus et le poste distant se trouve dans la vallée.

### Q1.3.4

> [!INDICATION]
> Poser les formats du DT9 au-dessus des suites d’octets du DR4. Dans la réponse, utiliser la longueur annoncée pour séparer la mesure des octets de contrôle.

#### Solution

Chaque groupe de deux chiffres hexadécimaux désigne un octet. La passerelle commence par désigner le compteur, puis précise ce qu’elle souhaite lire. Les crochets matérialisent les entourages à reporter sur le DR4.

```text
Requête    [11] 03 00 81 00 01 25 3D
Réponse     11  03 02 [04 CD] 02 8E
```

- **En bleu**, entourer `11` au début de la requête. C’est le numéro de l’esclave. La réponse reprend ce numéro en tête.
- **En vert**, entourer `04 CD` dans la réponse. L’octet `02` qui suit le code fonction `03` annonce deux octets de données. Les deux derniers octets `02 8E` assurent le contrôle de la trame.

> [!METHODE]
> Distinguer les questions « quel appareil ? », « quelle grandeur ? » et « quelle valeur ? ». Les deux premières se lisent dans la requête. La mesure se lit dans la réponse.

### Q1.3.5

> [!INDICATION]
> Convertir le premier octet en décimal pour le comparer aux numéros du schéma. Chercher ensuite l’adresse du premier mot dans la table des variables du DT9.

> [!INDICATION]
> Dans le mot renvoyé, l’octet de poids fort précède celui de poids faible. Écrire les poids des quatre chiffres en base seize.

#### Solution

Le numéro `11` figure en hexadécimal sur la trame.

$$
\begin{aligned}
(11)_{16} &= 1\times16+1 \\
&= 17.
\end{aligned}
$$

Le DR4 attribue les numéros 9, 12 et 17 aux compteurs A, B et C respectivement. **Le compteur interrogé est C.**

Dans la requête, `00 81` est l’adresse du premier mot et `00 01` demande la lecture d’un seul mot. Le DT9 associe cette adresse à la **puissance active totale absorbée**, en watts. Le mot `04 CD` comporte les chiffres hexadécimaux C et D de valeurs décimales 12 et 13.

$$
\begin{aligned}
(04\mathrm{CD})_{16} &= 0\times16^3+4\times16^2+12\times16+13 \\
&= 1\,024+192+13 \\
&= 1\,229.
\end{aligned}
$$

**Le compteur C mesure une puissance active totale absorbée de 1 229 W.**

> [!PIEGE]
> Deux lignes voisines du DT9 donnent une puissance en W et une énergie en Wh. Seule l’adresse lue dans la requête permet de choisir la bonne unité.

### Q1.3.6

> [!INDICATION]
> Distinguer une alerte qui demande une réaction rapide et une mesure que l’on peut exploiter sur plusieurs semaines. Préciser l’utilité de chacune selon la saison.

#### Solution

**Pendant la fermeture**, l’automate A2 avertit le gestionnaire dans la vallée si la température passe sous 7 °C. Un défaut de pompe peut aussi être signalé à distance. Le gestionnaire peut vérifier le fonctionnement des équipements et organiser une intervention pour éviter le gel, malgré l’absence de gardien sur place.

**Pendant l’ouverture**, les compteurs permettent de suivre les consommations d’eau, de chaleur et d’électricité et de les comparer à la fréquentation du refuge. Le gestionnaire peut déceler une dérive de consommation et adapter les commandes. La comparaison des historiques de production et de consommation permet d’évaluer l’autonomie et de prévoir les livraisons de combustible.

## 1.4 — Pourquoi choisir une unité de cogénération pour satisfaire les besoins énergétiques du refuge en cas de mauvais temps ?

**Rappel de cours.** Dans une unité de cogénération, une partie de l’énergie du combustible entraîne un alternateur et une autre est récupérée sous forme de chaleur. Les poulies et l’alternateur sont successifs sur la branche électrique. L’échangeur se trouve sur une branche distincte.

### Q1.4.1

> [!INDICATION]
> Sur le DR5, isoler la branche qui alimente les récepteurs électriques. Choisir comme durée celle pendant laquelle l’alternateur fournit effectivement l’énergie.

#### Solution

Le besoin électrique est de 94 kWh par jour de mauvais temps. Le DR5 prévoit un apport nul des panneaux et des batteries dans ce cas. La totalité de l’énergie doit donc être produite pendant les 7 h de fonctionnement du groupe.

L’énergie fournie à puissance moyenne $P$ pendant une durée $t$ vaut $E=Pt$. La case Q1.4.1 du DR5 se complète ainsi.

$$
\begin{aligned}
P_{\text{élec,moy}} &= \frac{E_{\text{élec}}}{t} \\
&= \frac{94\ \mathrm{kWh}}{7\ \mathrm{h}} \\
&\approx \boxed{13{,}43\ \mathrm{kW}}.
\end{aligned}
$$

> [!PIEGE]
> Diviser par 24 h donnerait la demande moyenne du refuge sur toute la journée. Le groupe doit fournir l’énergie en un temps beaucoup plus court. En divisant des kWh par des heures, on obtient des kW.

### Q1.4.2

> [!INDICATION]
> Relever le régime de chaque moteur dans le DT11. Sur le DT13, suivre le mouvement depuis la poulie du moteur jusqu’à celle de l’alternateur en passant par l’arbre intermédiaire.

> [!INDICATION]
> Sans glissement, les vitesses périphériques des deux poulies d’une même courroie sont égales. Les deux poulies fixées sur l’arbre intermédiaire ont, elles, la même vitesse de rotation.

#### Solution

Le DT11 indique **2 000 tr/min pour les deux moteurs**, gaz et diesel. Pour une poulie de diamètre $D$ qui tourne à $n$ tours par minute, le bord parcourt $\pi Dn$ par minute. L’égalité des vitesses périphériques conduit à

$$
\frac{n_{\text{menée}}}{n_{\text{menante}}}=\frac{D_{\text{menante}}}{D_{\text{menée}}}.
$$

La poulie moteur de 56 mm entraîne celle de 50 mm. L’arbre intermédiaire entraîne à son tour l’alternateur par les poulies de 118 et 106 mm.

$$
\begin{aligned}
n_{\text{intermédiaire}} &= 2\,000\times\frac{56}{50}\ \mathrm{tr/min} \\
&= 2\,240\ \mathrm{tr/min}, \\
n_{\text{alt}} &= n_{\text{intermédiaire}}\frac{118}{106} \\
&\approx \boxed{2\,494\ \mathrm{tr/min}}.
\end{aligned}
$$

Le rapport global vaut environ 1,247. On retrouve une vitesse voisine de 2 500 tr/min. En tours par seconde, la fréquence de rotation mécanique vaut

$$
\begin{aligned}
f_{\text{rot}} &= \frac{n_{\text{alt}}}{60} \\
&\approx \boxed{41{,}6\ \mathrm{Hz}}.
\end{aligned}
$$

> [!METHODE]
> Chaque poulie menée est ici plus petite que la poulie qui l’entraîne. La vitesse de rotation doit donc augmenter à chaque étage. La fréquence électrique de la fiche de l’alternateur est une autre grandeur.

### Q1.4.3

> [!INDICATION]
> Relever la puissance électrique imposée dans cette question. Sur le DR5, suivre le trajet de la puissance depuis l’arbre moteur jusqu’à la sortie électrique.

> [!INDICATION]
> Écrire successivement la puissance disponible après la transmission et celle disponible après l’alternateur. Isoler ensuite la puissance de départ.

#### Solution

**Rappel de cours.** Un rendement est le rapport de la puissance utile à la puissance reçue. La transmission fournit à l’alternateur la fraction $\eta_1$ de la puissance du moteur. L’alternateur délivre la fraction $\eta_2$ de ce qu’il reçoit.

$$
\begin{aligned}
P_{\text{élec}} &= \eta_2\,\eta_1\,P_{\text{moteur}}, \\
\eta_{\text{global}} &= 0{,}82\times0{,}86 \\
&= 0{,}7052.
\end{aligned}
$$

Pour les **13 kW nominaux de la Q1.4.3**, on remonte la chaîne en divisant par le rendement. Le calcul à inscrire sur le DR5 est

$$
\begin{aligned}
P_{\text{moteur}} &= \frac{P_{\text{élec}}}{\eta_{\text{global}}} \\
&= \frac{13}{0{,}7052}\ \mathrm{kW} \\
&\approx \boxed{18{,}43\ \mathrm{kW}}.
\end{aligned}
$$

Le moteur à gaz fournit au plus 17 kW au régime nominal indiqué. **Seul le moteur diesel de 21 kW convient.**

On peut vérifier le choix avec la puissance moyenne de Q1.4.1. À 13 kW pendant 7 h, on produirait 91 kWh. Pour obtenir effectivement les 94 kWh en 7 h avec ces mêmes rendements, il faudrait

$$
\begin{aligned}
P_{\text{moteur,moy}} &= \frac{94}{7\times0{,}7052}\ \mathrm{kW} \\
&\approx 19{,}04\ \mathrm{kW}.
\end{aligned}
$$

Cette valeur reste comprise entre les puissances des deux moteurs.

> [!PIEGE]
> La puissance mécanique requise en amont doit être supérieure à la puissance électrique délivrée. Le rendement de la branche solaire thermique et la chaleur de l’échangeur n’interviennent pas dans ce calcul.

### Q1.4.4

> [!INDICATION]
> Le DT11 donne un volume consommé par heure. Déterminer d’abord le volume sur la plage de fonctionnement, puis choisir des unités compatibles avec la masse volumique.

#### Solution

Au régime nominal, le moteur diesel consomme 6,7 L par heure. Pour les 7 h de fonctionnement,

$$
\begin{aligned}
V_{\text{jour}} &= q_v\,t \\
&= 6{,}7\times7\ \mathrm{L} \\
&= 46{,}9\ \mathrm{L}.
\end{aligned}
$$

La masse volumique vaut 850 kg par mètre cube. Un mètre cube contient 1 000 L, donc un litre de diesel a une masse de 0,850 kg.

$$
\begin{aligned}
m_{\text{jour}} &= \rho V_{\text{jour}} \\
&= 0{,}850\times46{,}9\ \mathrm{kg} \\
&= 39{,}865\ \mathrm{kg}.
\end{aligned}
$$

**Il faut environ 39,9 kg de carburant par journée de mauvais temps.** On conserve 39,865 kg pour calculer l’autonomie nominale.

### Q1.4.5

> [!INDICATION]
> Avec la charge maximale d’un vol, calculer combien de consommations journalières complètes on peut couvrir. Tester aussi le jour suivant.

#### Solution

Avec 400 kg livrés, le quotient donnant la durée en jours vaut

$$
\frac{400}{39{,}865}\approx 10{,}03.
$$

Après dix jours, la consommation atteint 398,65 kg. Il ne reste que 1,35 kg, alors que le onzième jour demanderait encore 39,865 kg. **L’intervalle maximal est de dix jours entiers** dans les conditions nominales retenues.

> [!METHODE]
> Pour une autonomie, retenir l’entier inférieur, puisqu’une fraction de journée ne couvre pas une journée entière. Pour un nombre de voyages couvrant une charge totale, on devra au contraire arrondir vers le haut.

### Q1.4.6

> [!INDICATION]
> Le DT10 compare des systèmes qui assurent le même service. Pour chaque combustible, vérifier que tous les appareils nécessaires à ce service figurent dans la somme.

> [!INDICATION]
> Appliquer aux deux autres solutions le calcul de durée de Q1.4.5 avec la même masse livrée par vol.

#### Solution

Le groupe électrogène fournit l’électricité et la chaudière à condensation fournit la chaleur. Leurs consommations s’ajoutent. Le DT10 donne $38+10=48$ kg de gaz ou $51+13=64$ kg de diesel par jour.

Avec une livraison de 400 kg, le quotient $400/48$ donne environ 8,33 jours pour le gaz. Pour le diesel en production séparée, $400/64$ donne 6,25 jours.

```text
Solution                    kg/jour   kg en 10 j   Jours entiers
Cogénération diesel          39,865      398,65         10
Groupe et chaudière gaz      48          480             8
Groupe et chaudière diesel   64          640             6
```

Pour le même combustible diesel, la production simultanée économise chaque jour environ 24,1 kg par rapport aux deux appareils séparés, soit près de 38 % de leur consommation. Elle réduit aussi la masse à transporter par rapport à la combinaison au gaz.

**Le choix de la cogénération est pertinent.** La récupération de chaleur permet d’espacer les livraisons de deux à quatre jours selon la solution de comparaison. À l’échelle de la saison, cela réduit les besoins d’héliportage et l’énergie consacrée au ravitaillement.

## Partie 2 — Avec quel matériau construire la structure du refuge ?

Les premières questions portent sur la poutre de ceinture de 50 m, la tenue au feu et les émissions liées au choix du matériau. Les deux simulations finales concernent une autre pièce, la barre de contreventement AE.

## Dilatation de la structure

### Q2.1

> [!INDICATION]
> Chercher séparément la plus petite température de la colonne des minima et la plus grande de la colonne des maxima du DT15. Elles peuvent appartenir à des mois différents.

> [!INDICATION]
> Le formulaire donne un allongement relatif en pourcentage. À quel moment la longueur initiale est-elle utile si l’on veut aussi exprimer le déplacement en millimètres ?

#### Solution

Le minimum est de −32,5 °C en février et le maximum de 5,6 °C en juin et en août. L’écart de température est

$$
\begin{aligned}
\Delta T &= T_{\text{max}}-T_{\text{min}} \\
&= \bigl(5{,}6-(-32{,}5)\bigr)\ \mathrm{K} \\
&= 38{,}1\ \mathrm{K}.
\end{aligned}
$$

**Rappel de cours.** L’allongement relatif d’une pièce libre de se dilater vaut $\Delta L/L_0=\alpha\Delta T$. Pour l’exprimer en pourcentage, on multiplie le rapport par 100. Pour le bois, par exemple,

$$
\begin{aligned}
100\,\frac{\Delta L}{L_0} &= 100\times4\times10^{-6}\times38{,}1 \\
&= 0{,}01524.
\end{aligned}
$$

On applique le même calcul avec chaque coefficient du DT16. Pour obtenir l’allongement en millimètres, on multiplie $\alpha\Delta T$ par la longueur initiale de 50 000 mm.

- **Bois lamellé-collé.** Avec $\alpha=4\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,01524 %**, soit 7,62 mm.
- **Acier.** Avec $\alpha=11\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,04191 %**, soit 20,96 mm.
- **Béton armé.** Avec $\alpha=10\times10^{-6}\ \mathrm{K^{-1}}$, l’allongement est de **0,03810 %**, soit 19,05 mm.

### Q2.2

> [!INDICATION]
> Repérer le critère de dilatation du DT14 et exprimer la limite et les trois résultats dans la même unité.

#### Solution

L’exigence 004.2.1 impose un allongement inférieur à 0,02 % de la longueur. Sur la poutre de 50 m, la limite correspond à

$$
\begin{aligned}
\Delta L_{\text{seuil}} &= 50\,000\times\frac{0{,}02}{100}\ \mathrm{mm} \\
&= 10\ \mathrm{mm}.
\end{aligned}
$$

Le bois s’allonge de 7,62 mm. L’acier et le béton dépassent tous deux 19 mm. **Seul le bois lamellé-collé respecte la limite.**

## Résistance au feu

### Q2.3

> [!INDICATION]
> Relever dans le DT14 à la fois la durée et la capacité minimale demandées. Reporter ces deux repères sur le graphique du DT17 et suivre chaque courbe jusqu’à l’échéance.

#### Solution

L’exigence 004.2.2 demande de conserver au moins 60 % de la capacité portante pendant 1 h. Sur le DT17, on se place à l’abscisse 60 min et on compare les courbes à l’horizontale de 60 %.

- Le **lamellé-collé** conserve environ **65 %** à 60 min et reste au-dessus du seuil pendant toute l’heure.
- La courbe de l’acier atteint déjà zéro vers 30 min.
- La courbe du béton atteint zéro vers 50 min.

**Seul le bois satisfait l’exigence de tenue au feu dans les conditions présentées.**

> [!PIEGE]
> Le seuil de 60 % porte sur la capacité restante. Une perte de 60 % ne laisserait que 40 % de la capacité initiale.

## Bilan carbone

### Q2.4

> [!INDICATION]
> Remonter à la croissance de l’arbre. Où se trouve le carbone fixé pendant cette croissance lorsque la poutre est mise en place ?

#### Solution

Par photosynthèse, l’arbre prélève du CO₂ dans l’atmosphère et incorpore du carbone à sa matière. Une partie de ce carbone demeure dans le bois de la poutre. Le DR6 comptabilise ce stockage avec un signe négatif et les émissions de transformation avec un signe positif.

**Le stockage pris en compte dépasse les émissions d’extraction et de fabrication**, d’où le facteur net de −917 kg éq. CO₂ par tonne de lamellé-collé. Le calcul demandé s’arrête à la fabrication et au transport. Le devenir du carbone en fin de vie sort de ce périmètre.

### Q2.5

> [!INDICATION]
> Exprimer la masse de la poutre en kilogrammes puis en tonnes. Repérer l’unité à utiliser pour chaque facteur d’émission et déterminer le nombre de vols entiers.

> [!INDICATION]
> Le facteur d’héliportage est donné pour un aller-retour complet. Conserver le signe de chaque poste au moment de faire le total.

#### Solution

Pour la poutre en bois, la masse linéique $\mu$ vaut 60 kg/m. On obtient

$$
\begin{aligned}
m &= \mu L \\
&= 60\times50\ \mathrm{kg} \\
&= 3\,000\ \mathrm{kg}.
\end{aligned}
$$

Il faut transporter 3 t. La charge maximale du DR6 est de 500 kg par rotation pour les matériaux de structure. Le nombre de voyages s’obtient en arrondissant le quotient à l’entier supérieur.

$$
\begin{aligned}
N &= \left\lceil\frac{3\,000}{500}\right\rceil \\
&= 6.
\end{aligned}
$$

Chaque rotation représente 184 kg éq. CO₂. L’extraction et la fabrication sont comptées par tonne. Les trois résultats suivants sont exprimés en kg éq. CO₂.

$$
\begin{aligned}
B_{\text{transport}} &= 6\times184 \\
&= 1\,104, \\
B_{\text{fabrication}} &= 3\times(-917) \\
&= -2\,751, \\
B_{\text{total}} &= B_{\text{transport}}+B_{\text{fabrication}} \\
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

Sur le transport seul, l’acier arrive en tête avec cinq voyages. Sur la somme des deux postes, **le lamellé-collé donne le bilan carbone le plus faible**. Il répond donc le mieux à l’objectif de réduction de l’impact environnemental évalué ici.

> [!METHODE]
> Les 2 110 kg d’acier illustrent l’arrondi. Quatre vols ne transporteraient que 2 000 kg. Les 110 kg restants exigent un cinquième aller-retour. La limite de 400 kg de la partie 1 concernait le carburant.

## Vérification de la résistance d’un élément de structure du refuge

### Q2.6

> [!INDICATION]
> La barre est articulée aux deux bouts et son poids est négligé. Observer la position du diagramme de contrainte normale par rapport à l’axe zéro dans chacun des deux cas.

#### Solution

La barre n’est soumise qu’aux deux actions de liaison en A et E. À l’équilibre, elles sont opposées et leur droite d’action commune est celle de la barre. La contrainte normale est uniforme le long de AE sur chaque diagramme du DT18.

- **Cas n° 1, refuge occupé.** La contrainte vaut −2,1 MPa. Les extrémités tendent à se rapprocher, la barre est en **compression**.
- **Cas n° 2, refuge vide.** La contrainte vaut +3,2 MPa. Les extrémités tendent à s’écarter, la barre est en **traction**.

### Q2.7

> [!INDICATION]
> Choisir dans le DT18 la contrainte limite correspondant à la sollicitation du cas n° 2. La comparer à la contrainte de service avec des unités identiques.

> [!INDICATION]
> Pour contrôler la lecture du diagramme, diviser l’effort normal à une extrémité par l’aire de la section. Un newton par millimètre carré correspond à un mégapascal.

#### Solution

Le diagramme du cas n° 2 donne une contrainte de traction de 3,2 MPa. On peut la retrouver avec l’effort de 184 kN et la section carrée de côté 240 mm.

$$
\begin{aligned}
\sigma &= \frac{F}{S} \\
&= \frac{184\,000}{240\times240}\ \mathrm{N/mm^2} \\
&\approx 3{,}2\ \mathrm{MPa}.
\end{aligned}
$$

**Rappel de cours.** Le coefficient de sécurité est le rapport entre la contrainte limite dans le mode de sollicitation étudié et la valeur absolue de la contrainte en service. Pour le bois GL 28h, la limite en traction est de 19,5 MPa.

$$
\begin{aligned}
s &= \frac{\sigma_{\text{limite en traction}}}{\lvert\sigma\rvert} \\
&= \frac{19{,}5}{3{,}2} \\
&\approx \boxed{6{,}09}.
\end{aligned}
$$

Le coefficient réel dépasse le minimum de 3. **La barre AE est correctement dimensionnée en traction dans le cas n° 2.**

> [!PIEGE]
> La limite de 28 MPa correspond à la flexion. Les deux forces de 184 kN figurent sur deux extrémités opposées de la même barre. Une section de la barre transmet un effort de 184 kN.

## Synthèse

### Q2.8

> [!INDICATION]
> Pour chaque contrainte du site, associer une preuve tirée de la partie 2. Distinguer ce qui concerne les trois matériaux, la poutre transportée et la seule barre AE.

#### Solution

La structure doit supporter de forts écarts de température et conserver sa capacité portante assez longtemps pour permettre l’évacuation. Sur 50 m, le lamellé-collé s’allonge de 7,62 mm pour une limite de 10 mm. Il conserve encore environ 65 % de sa capacité portante au bout d’une heure de feu. Parmi les trois matériaux proposés, **seul le bois remplit simultanément ces deux conditions**.

Le site impose l’héliportage des éléments. La poutre en bois demande six rotations, une de plus que l’acier mais dix-neuf de moins que le béton. Le stockage de carbone dans le bois lui donne le meilleur bilan cumulé pour l’extraction, la fabrication et le transport. Enfin, sous vent latéral, la barre AE passe de la compression à la traction selon l’occupation du refuge. Dans le cas de traction, son coefficient de sécurité de 6,09 dépasse le minimum de 3. **Ces résultats justifient le choix du lamellé-collé pour le refuge.**

## Bilan

- **Bâtiment.** Pour comparer des formes, fixer le volume et compter toutes les surfaces d’échange. Pour comparer des isolants, calculer la résistance de chaque couche en utilisant l’épaisseur en mètres.
- **Énergie.** Distinguer la puissance à un instant, l’énergie sur une durée et la variation du stockage. En remontant une chaîne de conversion, diviser la puissance utile par les rendements successifs.
- **Information.** Pour une sonde, vérifier l’échelle physique puis l’échelle numérique. Pour une trame, identifier le destinataire, l’adresse de la grandeur et la valeur du mot avant la conversion de base.
- **Structure et transport.** Comparer chaque résultat au seuil correspondant et limiter la conclusion au cas vérifié. L’autonomie en jours entiers s’arrondit vers le bas, le nombre de vols nécessaires vers le haut.

Pour s’entraîner, reprendre le dimensionnement du moteur en partant des 94 kWh, puis refaire le bilan carbone de l’acier en justifiant le cinquième vol. Ces deux contrôles font travailler les conversions d’unités et le choix d’un arrondi adapté à la décision.
