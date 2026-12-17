# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D EE 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/006716e1ec1520e95317617a08be992d00543dab#diff-89696a0b9d5eb54e8b100666464da80b95fdf452372b8c02a8b177d503d3f607) |

## Présentation du sujet

L’épreuve 26-2D2IDEEME3 dure **3 h 30** et porte sur la ligne 15 Sud du Grand Paris Express. La calculatrice est autorisée dans les conditions indiquées en première page. Les deux volets, indépendants, sont à traiter sur des copies séparées.

- La **partie commune** représente 14 points pour une durée indicative de 2 h 30. Ses 26 questions portent sur l’intérêt de la ligne pour les voyageurs et les riverains, l’empreinte carbone du béton, la commande et la consommation des éclairages, puis la chaîne de puissance des escaliers mécaniques.
- La **partie spécifique Énergies et environnement** représente 6 points pour une durée indicative de 1 h. Ses 12 questions suivent la distribution d’énergie du poste de redressement jusqu’aux caténaires, puis la conversion de la puissance électrique en puissance mécanique à bord du train.

Les calculs d’émissions par trajet, de volume et de durée de parcours sont accessibles dès que les unités sont posées. Pour les questions sur les schémas, suivez d’abord un chemin ou une branche entière au brouillon avant de remplir les cases. Gardez un temps de relecture pour vérifier les documents réponses et le périmètre de chaque résultat, par exemple une voiture ou une rame entière.

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

Les documents comparent plusieurs trajets et fournissent les horaires de passage. Un facteur d’émission en grammes de CO₂ équivalent par voyageur-kilomètre s’applique à la distance parcourue avec le mode correspondant. Un taux de réduction rapporte la quantité évitée à la valeur choisie comme référence.

### Q1.1

> [!INDICATION]
> Dans le DT1, associer chaque mesure à ce sur quoi elle agit directement, par exemple sur un milieu naturel, sur des personnes ou sur des entreprises.

#### Solution

- **Environnement**. Le projet prévoit la restauration de mares forestières qui constituent des habitats pour les amphibiens (DT1).
- **Société**. Des heures de chantier sont réservées à des personnes en insertion (DT1).
- **Économie**. Une partie des travaux est confiée à des groupements d’entreprises du territoire, ce qui soutient l’activité locale (DT1).

Pour justifier un pilier, nommer une mesure concrète et préciser son effet. L’insertion explique la dimension sociétale par le public qui bénéficie des heures réservées.

### Q1.2

> [!INDICATION]
> Repérer la distance et le facteur d’émission associés à chaque mode de transport.

> [!INDICATION]
> Scinder le trajet en métro + RER en deux tronçons avant de comparer les trois totaux.

#### Solution

Pour chaque mode de transport, les émissions sont le produit de la distance $d$ par le facteur d’émission $f$ du DT2. Pour un trajet mixte, on additionne les émissions de chaque tronçon.

$$
G_{\text{métro + RER}} = d_{\text{métro}} f_{\text{métro}} + d_{\mathrm{RER}} f_{\mathrm{RER}}
$$

| Mode | Calcul en g CO₂e par voyageur | Émissions par voyageur |
|---|---:|---:|
| Métro + RER | $13 \times 3{,}8 + 26 \times 6{,}6$ | **221 g CO₂e** |
| Bus | $32 \times 89$ | 2 848 g CO₂e |
| Voiture | $30 \times 134$ | 4 020 g CO₂e |

**Le trajet en métro + RER est le moins carboné parmi les trajets actuels.**

> [!METHODE]
> Le DT2 donne déjà des facteurs par voyageur. En multipliant par une distance en kilomètres, on obtient directement des grammes de CO₂e par voyageur. Le trajet mixte s’obtient en additionnant les contributions de 49,4 g pour le métro et de 171,6 g pour le RER.

### Q1.3

> [!INDICATION]
> Choisir le facteur du mode utilisé sur l’ensemble de la nouvelle ligne.

> [!INDICATION]
> Rapporter la différence entre le trajet actuel et le nouveau trajet à la situation de départ.

#### Solution

On applique aux 33 km de la ligne 15 Sud le facteur d’émission du métro, soit 3,8 g CO₂e par voyageur et par kilomètre.

$$
G_{15} = d_{15} f_{\text{métro}}
$$

$$
\boxed{G_{15} = 125{,}4\ \mathrm{g\,CO_2e}\ \text{par voyageur}}
$$

La baisse relative se calcule à partir du trajet actuel en métro + RER.

$$
r = \frac{G_{\text{métro + RER}}-G_{15}}{G_{\text{métro + RER}}}
$$

$$
\boxed{r \approx 43{,}3\,\%}
$$

L’écart est de 95,6 g CO₂e par voyageur. On divise cet écart par les 221 g CO₂e du trajet de référence, puis on exprime le quotient en pourcentage.

### Q1.4

> [!INDICATION]
> Dans le DT3, repérer l’encadré qui se termine à Pont de Sèvres et lire les deux lignes du tableau de temps.

#### Solution

Le trajet Arcueil-Cachan → Pont de Sèvres dure 50 min avec la solution actuelle et 10 min 45 s avec la ligne 15 Sud (DT3).

$$
\Delta t = t_{\mathrm{actuel}} - t_{15}
$$

En retranchant 10 min 45 s de 50 min, on obtient **un gain de 39 min 15 s**.

Pour effectuer la soustraction directement, on peut écrire 50 min sous la forme 49 min 60 s. Cela permet de retrancher les secondes et les minutes séparément.

### Q1.5

> [!INDICATION]
> Dans le DT4, additionner les durées des plages où le passage des trains est le plus fréquent.

> [!INDICATION]
> Calculer le nombre d’arrêts sur une voie. Puis appliquer le taux de voyageurs à la capacité correspondant aux deux sens de circulation.

#### Solution

Les créneaux de pointe sont 8 h–10 h et 17 h–19 h (DT4). Les trains passent toutes les 2 min dans chacun des deux sens. Le nombre de passages par sens est donc donné par le rapport de la durée des pointes $T_{\mathrm{pointe}}$ à l’intervalle $\Delta t$.

$$
n = \frac{T_{\mathrm{pointe}}}{\Delta t}
$$

$$
n = \frac{240}{2}
$$

On compte 120 passages dans chaque sens. Chaque train a une capacité $C$ de 1 000 voyageurs. Par paire de passages, le nombre moyen de voyageurs entrant ou sortant de la gare représente $p=20\,\%$ de la capacité cumulée $2C$, soit 400 voyageurs.

$$
N_{\mathrm{pointe}} = 2n p C
$$

$$
N_{\mathrm{pointe}} = 2 \times 120 \times 0{,}20 \times 1\,000
$$

**Le total pour les deux sens est de 48 000 voyageurs pendant les quatre heures de pointe.**

> [!PIEGE]
> Les 20 % portent sur les voyageurs entrant **ou** sortant. On utilise le taux une fois sur la capacité des deux trains, qui vaut 2 000 voyageurs pour une paire de passages.

### Q1.6

> [!INDICATION]
> Vérifier à quelle période se rapporte chacun des deux effectifs avant de calculer le total journalier.

#### Solution

$$
N_{\mathrm{jour}} = N_{\mathrm{pointe}} + N_{\mathrm{normal}}
$$

$$
\boxed{N_{\mathrm{jour}} = 93\,000\ \text{voyageurs}}
$$

Le total de 48 000 et 45 000 voyageurs est **inférieur de 2 000 voyageurs à la prévision de 95 000**, soit un écart d’environ 2,1 % de la prévision.

Les 45 000 voyageurs des heures normales sont déjà un total journalier pour cette période. L’écart relatif utilise 95 000 au dénominateur puisqu’il mesure l’écart à la prévision.

### Q1.7

> [!INDICATION]
> Chercher un avantage lié au trajet des voyageurs, puis une conséquence locale d’une baisse de l’usage de la voiture.

#### Solution

- **Pour les usagers**, le trajet Arcueil-Cachan → Pont de Sèvres est raccourci de **39 min 15 s**.
- **Pour les riverains**, le report de trajets de la voiture vers le métro peut réduire la circulation routière et les nuisances sonores associées.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

Le calcul part de la géométrie des parois, puis convertit un volume de béton en une masse de ciment. La grandeur en kg CO₂e/t est un facteur par unité de masse. À dosage identique, la comparaison des émissions des deux ciments dépend de leurs facteurs d’émission.

### Q2.1

> [!INDICATION]
> Lire les deux diagrammes du DT6. L’un décrit la composition du béton et l’autre la contribution des constituants à l’empreinte carbone.

#### Solution

Le béton étudié est constitué d’**eau, de ciment, de sable et de graviers**. Le sable et les graviers forment les granulats. Le **ciment** représente 98 % de l’empreinte carbone de la fabrication des composants dans le DT6.

> [!PIEGE]
> Le ciment compte pour 12 % de la masse moyenne et 98 % des émissions de fabrication des composants dans le DT6. Pour désigner le principal émetteur, exploiter le second pourcentage.

### Q2.2

> [!INDICATION]
> Distinguer le CO₂ produit par les combustibles et celui libéré par la transformation du calcaire. Associer l’action à la source dominante dans le DT7.

#### Solution

Lors de la cuisson du calcaire et de l’argile pour produire le clinker, la **décarbonatation du calcaire** libère du CO₂. Elle représente **60 % des émissions** de la fabrication du ciment selon le DT7. On réduit ces émissions en **diminuant la part de clinker** dans le ciment et en la remplaçant par davantage d’ajouts, comme des laitiers ou des cendres.

Le DT7 attribue les 40 % restants à la combustion. L’usage de combustibles alternatifs vise cette autre source. La substitution d’ajouts au clinker réduit la quantité de calcaire à décarbonater par tonne de ciment.

### Q2.3

> [!INDICATION]
> Associer à la surface du DT6 la dimension perpendiculaire à cette surface. Convertir celle-ci dans l’unité cohérente avec les mètres carrés.

#### Solution

Le volume est le produit de la surface des parois par leur épaisseur. Le DT6 donne 30 000 m² et 122 cm, soit 1,22 m.

$$
V = S e
$$

$$
\boxed{V = 36\,600\ \mathrm{m^3}}
$$

> [!METHODE]
> La surface de 30 000 m² couvre déjà l’ensemble des parois spécifiées dans le DT6. Le produit m² × m donne le volume de béton en m³.

### Q2.4

> [!INDICATION]
> À partir du volume de béton, calculer la masse totale de ciment avec le dosage donné.

> [!INDICATION]
> Lire les deux facteurs d’émission dans le DT7 et vérifier l’unité de masse demandée sur le DR1.

#### Solution

Le dosage $d$ de 385 kg par mètre cube correspond à 0,385 t par mètre cube. Pour les deux ciments, la masse est la même.

$$
m = V d
$$

$$
m = 14\,091\ \mathrm{t}
$$

Le DT7 donne un facteur d’émission $f$ de 866 kg CO₂e/t pour le CEM I et de 461 kg CO₂e/t pour le CEM III/A. Les émissions de fabrication du ciment de chaque variante sont données par le produit suivant.

$$
G = m f
$$

| Grandeur du DR1 | CEM I standard | CEM III/A bas carbone |
|---|---:|---:|
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e/t) | 866 | 461 |
| Émissions totales (kg CO₂e) | 12 202 806 | **6 495 951** |

$$
\Delta G = G_{\mathrm{CEM\,I}} - G_{\mathrm{CEM\,III/A}}
$$

**La quantité de CO₂e évitée est de 5 706 855 kg.** La variation signée du CEM III/A par rapport au CEM I vaut −5 706 855 kg CO₂e.

L’unité kg CO₂e/t impose une masse de ciment en tonnes. Le produit fournit les kg CO₂e pour une variante. La valeur du CEM I déjà présente dans le DR1 permet de vérifier à la fois la conversion et le produit.

### Q2.5

> [!INDICATION]
> Identifier la référence citée par l’énoncé. Exprimer l’écart comme une fraction de cette valeur.

#### Solution

Le CEM I est la référence. La masse est la même dans les deux variantes, donc le rapport des émissions peut se calculer à partir des facteurs d’émission.

$$
r = \frac{G_{\mathrm{CEM\,I}}-G_{\mathrm{CEM\,III/A}}}{G_{\mathrm{CEM\,I}}}
$$

$$
r = \frac{866-461}{866}
$$

**La réduction est d’environ 46,8 %**, soit une variation signée de −46,8 % sur le DR1.

Un taux de réduction positif exprime la quantité évitée. Dans la ligne du DR1 qui demande une différence du CEM III/A par rapport au CEM I, le signe négatif traduit la baisse.

### Q2.6

> [!INDICATION]
> Comparer le taux calculé au seuil fixé dans le sujet. S’aider du DT6 pour estimer l’effet sur le béton complet.

#### Solution

La substitution réduit d’environ 46,8 % les émissions dues au ciment. Si les autres constituants gardent la même empreinte et que le ciment représente 98 % de l’empreinte du béton de référence (DT6), la réduction estimée pour le béton des parois est de $0{,}98 \times \frac{866-461}{866}$, soit environ **45,8 %**. **L’exigence de réduction d’au moins 40 % est satisfaite pour les parois moulées dans ce modèle.**

La réduction de 46,8 % s’applique à la contribution du ciment au bilan. Les émissions des autres composants sont supposées constantes en valeur absolue. La réduction de l’empreinte totale du béton est donc le produit de la part du ciment par le taux de réduction de cette part. Cette estimation concerne les parois étudiées.

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

Les caractéristiques des luminaires donnent une puissance. Pour passer à une énergie, on multiplie la puissance en kW par le temps en heures. Un chronogramme à plusieurs niveaux demande de découper la journée en intervalles de puissance constante.

### Q3.1

> [!INDICATION]
> Repérer dans le DT5 quelles puissances sont données par équipement et laquelle est donnée par mètre.

#### Solution

On multiplie la puissance unitaire par le nombre d’éclairages de chaque type. Le DT5 donne la puissance d’un éclairage latéral par mètre, ce qui impose de multiplier aussi par la longueur d’un bandeau.

| Éclairages | Calcul pour une voiture en W | Puissance pour une voiture |
|---|---:|---:|
| Latéraux | $2 \times 18 \times 8$ | **288 W** |
| Centraux | $3 \times 25$ | **75 W** |
| Seuils de porte | $6 \times 5$ | **30 W** |

Les deux bandeaux d’une voiture représentent ensemble 36 mètres d’éclairage latéral. Pour les deux autres types, chaque appareil est déjà caractérisé par une puissance en watts.

### Q3.2

> [!INDICATION]
> Reprendre les puissances par voiture de Q3.1. Appliquer le nombre de voitures du DT5 et identifier le poste à négliger dans ce bilan.

#### Solution

Pour chaque type d’éclairage retenu, la puissance du train vaut six fois celle d’une voiture. La puissance des seuils est négligée dans cette question.

| Éclairages | Calcul pour le train en W | Puissance retenue pour le train |
|---|---:|---:|
| Latéraux | $6 \times 288$ | **1 728 W** |
| Centraux | $6 \times 75$ | **450 W** |
| Seuils de porte | Puissance négligée | Case grisée du DR2 à laisser vide |

La puissance calculée est de **2 178 W**. Pour les calculs suivants, l’énoncé fixe la puissance de référence à 2 150 W.

> [!PIEGE]
> Le DR2 demande la puissance déduite du nombre de luminaires. À partir de Q3.3, l’énoncé impose une puissance de référence pour les calculs d’énergie.

### Q3.3

> [!INDICATION]
> Exprimer la puissance en kilowatts et convertir les minutes en fraction d’heure avant de multiplier.

#### Solution

L’éclairage fonctionne 19 h 45 min par jour, soit 19,75 h, avec une puissance constante de 2,150 kW.

$$
E_{\mathrm{fixe}} = P t
$$

$$
\boxed{E_{\mathrm{fixe}} \approx 42{,}46\ \mathrm{kWh}}
$$

Quarante-cinq minutes représentent trois quarts d’heure. Le produit d’une puissance en kW et d’une durée en h fournit directement des kWh.

### Q3.4

> [!INDICATION]
> Suivre chaque branche de l’algorigramme DR3 en commençant par le premier losange.

> [!INDICATION]
> Pour les branches qui atteignent les tests horaires, relever le niveau du chronogramme et se demander à quelle condition les seuils peuvent être allumés.

#### Solution

Le DR3 teste d’abord si le train est en gare avec des portes ouvertes. La branche « oui » force les trois types d’éclairage au niveau 3. Dans la branche « non », les trois tests horaires déterminent les sorties suivantes.

| Condition sélectionnée sur le DR3 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---:|
| En gare, portes ouvertes | 3 | 3 | 3 |
| 5 h 30–6 h ou 21 h–1 h 15 | **1** | **1** | **0** |
| 6 h–9 h, 12 h–15 h ou 18 h–21 h | **2** | **2** | **0** |
| 9 h–12 h ou 15 h–18 h | **3** | **3** | **0** |

Chaque bloc d’action revient au test « Train en gare portes ouvertes ? ».

> [!METHODE]
> Tester la priorité avant les conditions ordinaires. Pour l’intervalle qui traverse minuit, on peut tester sur une horloge de 24 h si l’heure atteint 21 h **ou** si elle est avant 1 h 15. Le retour de boucle permet de prendre en compte la fermeture des portes et les changements de créneau.

### Q3.5

> [!INDICATION]
> Regrouper les plages où le chronogramme présente la même hauteur. Découper la dernière plage à minuit si nécessaire.

> [!INDICATION]
> Prendre la puissance du DR4 associée à chaque niveau et la convertir avant de calculer l’énergie en kWh.

#### Solution

On additionne les durées des créneaux d’un même niveau. Le créneau 21 h–1 h 15 dure 4 h 15 min, en comptant le passage à minuit. L’énergie de chaque niveau se calcule sur la durée cumulée $t_i$ avec la puissance du DR4.

$$
E_i = P_i t_i
$$

| Grandeur du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---:|---:|
| Pourcentage de la puissance | 57 % | 76 % | 100 % |
| Puissance absorbée (W) | 1 225,5 | 1 634 | 2 150 |
| Durée cumulée (h) | $0{,}50 + 4{,}25$ | $3 + 3 + 3$ | $3 + 3$ |
| Durée à reporter (h) | **4,75** | **9** | **6** |
| Calcul de l’énergie en kWh | $1{,}2255 \times 4{,}75$ | $1{,}634 \times 9$ | $2{,}150 \times 6$ |
| Énergie consommée (kWh) | **5,821** | **14,706** | **12,900** |

Le calcul suit les niveaux programmés des éclairages latéraux et centraux. Il faudrait connaître les durées d’ouverture des portes pour chiffrer l’effet des passages forcés au niveau 3.

L’intervalle 21 h–24 h dure 3 h et la partie après minuit dure 1 h 15. Le total des trois durées de niveau doit couvrir 19,75 h. Ce contrôle fait apparaître rapidement un créneau oublié ou compté deux fois.

### Q3.6

> [!INDICATION]
> Additionner les résultats cumulés par niveau du DR4 en gardant une unité commune.

#### Solution

$$
E_{\mathrm{cycle}} = E_1 + E_2 + E_3
$$

$$
\boxed{E_{\mathrm{cycle}} \approx 33{,}43\ \mathrm{kWh}}
$$

Les trois énergies correspondent à des intervalles complémentaires de la même journée. Additionner les valeurs avant arrondi évite qu’une accumulation d’arrondis modifie le total.

### Q3.7

> [!INDICATION]
> Comparer les deux énergies journalières à durée de service identique. Utiliser la situation à puissance fixe comme base pour quantifier le gain.

#### Solution

On compare les énergies journalières avant arrondi.

$$
\Delta E = E_{\mathrm{fixe}}-E_{\mathrm{cycle}}
$$

$$
\Delta E \approx 9{,}04\ \mathrm{kWh}
$$

$$
r = \frac{\Delta E}{E_{\mathrm{fixe}}}
$$

**Le cycle circadien réduit la consommation quotidienne d’environ 21,3 %** dans le calcul du sujet, grâce aux plages durant lesquelles l’éclairage est réglé aux niveaux 1 ou 2.

La baisse de consommation dépend de la durée passée à chacun des niveaux réduits. Un retour temporaire au niveau 3 pendant un créneau de niveau 1 ou 2 ajouterait une énergie égale au supplément de puissance multiplié par la durée de ce retour.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

Le DR5 suit l’énergie du réseau électrique aux marches. Une fonction de la chaîne désigne le rôle assuré par un composant, tandis que les flux indiquent la forme de l’énergie qui entre ou sort. Pour le calcul du temps, la distance utile est celle mesurée dans la direction du déplacement.

### Q4.1

> [!INDICATION]
> Suivre le chemin de puissance du DR5 et décrire avec un verbe le rôle de chaque équipement fléché.

#### Solution

| Bloc repéré sur le DR5 | Fonction |
|---|---|
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

Le variateur règle l’énergie électrique fournie au moteur. Le réducteur adapte vitesse de rotation et couple à la sortie mécanique. Les chaînes transmettent ensuite l’effort d’entraînement jusqu’aux marches.

### Q4.2

> [!INDICATION]
> Repérer le bloc à la sortie duquel l’énergie change de forme. Distinguer ensuite le déplacement d’un arbre et celui des marches.

#### Solution

| Liaison repérée sur le DR5 | Énergie |
|---|---|
| Variateur → moteur asynchrone | **Électrique** |
| Moteur asynchrone → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation des marches** |

La sortie du variateur reste électrique même lorsque la fréquence d’alimentation change. Le moteur fournit un couple à un arbre. C’est ensuite le mouvement de la chaîne qui entraîne les marches en translation sur la partie inclinée.

### Q4.3

> [!INDICATION]
> Dans le triangle rectangle, placer le dénivelé en face de l’angle donné, puis repérer la longueur parcourue.

> [!INDICATION]
> Une fois la longueur connue, utiliser la définition de la vitesse en contrôlant les unités.

#### Solution

Le dénivelé $H$ est le côté opposé à l’angle de 30° et la distance inclinée $L_1$ est l’hypoténuse.

$$
L_1 = \frac{H}{\sin(30^\circ)}
$$

$$
\boxed{L_1 = 14{,}8\ \mathrm{m}}
$$

Pour une vitesse de 0,5 m/s, le temps de parcours de la partie inclinée est donné par le rapport de la distance à la vitesse.

$$
t = \frac{L_1}{v}
$$

$$
\boxed{t = 29{,}6\ \mathrm{s}}
$$

> [!METHODE]
> Le sinus relie le côté opposé à l’hypoténuse. La projection horizontale servirait à calculer l’encombrement au sol. Dans le calcul du temps, diviser des mètres par des mètres par seconde donne des secondes.

### Q4.4

> [!INDICATION]
> Dans le DT8, isoler le premier escalier entre le rez-de-chaussée et le niveau −1. Lire la durée portée sur le tronçon incliné.

#### Solution

Le DT8 indique **30 s** pour l’escalier du rez-de-chaussée au niveau −1. Les 29,6 s calculées s’arrondissent à 30 s. **Les deux durées concordent à la seconde près.**

Le DT8 affiche aussi des durées de cheminement sur les paliers. La comparaison porte sur la flèche de l’escalier entre les deux cotes, au même périmètre que le calcul de Q4.3.

### Q4.5

> [!INDICATION]
> Identifier les deux plages de pointe du DT4 et calculer leur durée cumulée pour le même escalier.

#### Solution

Les créneaux de pointe du DT4 durent 4 h au total. Pour un escalier, la puissance moyenne pendant ces créneaux est de 12 kW.

$$
E_{\mathrm{pointe}} = P_{\mathrm{pointe}} T_{\mathrm{pointe}}
$$

$$
\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\ \text{par jour}}
$$

Les 12 kW représentent une puissance moyenne par escalier sur ces plages. Le calcul porte donc sur le temps cumulé des deux pointes et le résultat est déjà journalier pour un escalier.

### Q4.6

> [!INDICATION]
> Comparer les deux nombres en kWh. Chercher ensuite comment l’équipement pourrait reconnaître qu’il est momentanément peu sollicité.

#### Solution

Un escalier absorbe 52 kWh aux heures normales, soit **4 kWh de plus** que les 48 kWh des heures de pointe. Les heures normales s’étendent sur 15 h 45 min contre 4 h de pointe.

On peut **faire fonctionner l’escalier à vitesse réduite en l’absence de voyageurs**, grâce à un détecteur à l’entrée qui déclenche le retour à la vitesse normale à l’approche d’un usager.

L’énergie des heures normales est un peu plus élevée parce que la durée correspondante est beaucoup plus longue. La puissance moyenne y vaut environ 3,30 kW en divisant 52 kWh par 15,75 h. Une commande liée à la présence d’un usager permet d’ajuster le fonctionnement pendant ces plages.

## Partie A — Comment sont alimentés les trains circulant sur la ligne 15 Sud ?

Le poste reçoit du courant alternatif du réseau et délivre du courant continu aux caténaires. Une classe de tension dépend à la fois de la valeur nominale et du régime. Sur un schéma de distribution, on suit le départ vers la charge et le chemin de retour.

### QA.1

> [!INDICATION]
> Lire à chaque repère la valeur indiquée et l’information sur le régime, par exemple la fréquence ou la mention DC.

> [!INDICATION]
> Utiliser la colonne correspondante du DTS1 et vérifier si la borne est incluse.

#### Solution

On lit la tension de chaque point sur le DRS1, puis on utilise la colonne alternatif ou continu du DTS1.

| Point | Tension indiquée | Régime | Domaine |
|---|---:|---|---|
| 1, arrivée Enedis | 20 kV à 50 Hz | **Alternatif (AC)** | **HTA** |
| 2, départs vers les transformateurs | 20 kV à 50 Hz | **Alternatif (AC)** | **HTA** |
| 3, entrées des redresseurs | 1 170 V à 50 Hz | **Alternatif (AC)** | **HTA** |
| 4, sorties des redresseurs | 1 500 V | **Continu (DC)** | **BT** |

La HTA en alternatif commence strictement au-dessus de 1 000 V. En continu, la borne de 1 500 V appartient à la BT.

> [!PIEGE]
> La borne haute de la basse tension dépend du régime. Une tension de 1 170 V à 50 Hz dépasse le plafond de la BT alternative, alors que 1 500 V en continu atteint exactement le plafond de la BT continue.

### QA.2

> [!INDICATION]
> Sur le DRS1, comparer les indications du côté primaire avec celles relevées aux secondaires des transformateurs.

#### Solution

Les transformateurs GTG1a, GTG1b, GTG2a et GTG2b réalisent une adaptation **AC/AC**. Ils **abaissent la tension triphasée de 20 kV à 1 170 V**. La fréquence reste de 50 Hz.

Le primaire est le côté relié à la distribution haute tension. Au secondaire, la tension est adaptée au niveau d’entrée des redresseurs en gardant la fréquence du réseau.

### QA.3

> [!INDICATION]
> Lire les informations des points situés de part et d’autre du symbole de redressement. Associer le sigle électrique à chaque régime.

#### Solution

RED G1 et RED G2 réalisent une conversion **AC/DC**. Ils redressent les tensions et courants alternatifs triphasés aux secondaires des transformateurs (1 170 V à 50 Hz) et fournissent une **tension continue de 1 500 V** à la distribution de traction, sous laquelle circule le courant continu de traction.

Le signe des bornes en sortie repère la polarité de la distribution continue. Le courant de traction revient par les rails reliés au conducteur négatif.

### QA.4

> [!INDICATION]
> Partir de la section 1 de chaque caténaire et remonter le DRS1 jusqu’au jeu de barres, puis vers chaque redresseur.

> [!INDICATION]
> Vérifier les liaisons de section et suivre le retour par les rails vers les bornes négatives.

#### Solution

On surligne sur le DRS1 les deux arrivées au jeu de barres positif, puis les deux départs A.

```text
RED G1 (+) → SIA G1 → DIS G1 → jeu de barres positif
RED G2 (+) → SIA G2 → DIS G2 → jeu de barres positif

Jeu de barres → DUR A1 → SEC A1 → caténaire voie 1, section 1
Jeu de barres → DUR A2 → SEC A2 → caténaire voie 2, section 1
```

Le retour se fait par les **rails communs aux sections**, reliés au conducteur négatif puis, via les pôles négatifs de SIA G1 et SIA G2, aux bornes négatives des redresseurs. On maintient ouverts les départs B1 et B2 ainsi que les liaisons CSEP vers la section 2 et les liaisons ISCC vers le retour.

> [!METHODE]
> Sur le DRS1, les coupures de caténaire délimitent les sections. Les points de jonction matérialisent les connexions du retour commun aux rails. Un simple croisement de traits laisse les circuits distincts.

### QA.5

> [!INDICATION]
> Comparer la grandeur et le régime disponibles côté caténaire à la tension nominale et au minimum permanent du DTS2.

#### Solution

Le DRS1 indique **1 500 V DC** à la distribution de traction. Cette valeur correspond à la tension nominale de captation du MR6V (DTS2) et dépasse sa tension minimale permanente de 1 200 V DC. **L’alimentation est compatible avec la rame au régime nominal.**

Le pantographe prélève la tension de la caténaire par rapport aux rails. Le contrôle se fait ici sur les valeurs nominales. Une vérification en charge demanderait aussi de connaître la chute de tension le long de la voie.

## Partie B — Quels sont les éléments constitutifs de la chaîne de traction d’un train et quel est son rendement lorsque celui-ci se déplace ?

Le bilan suit la puissance depuis la caténaire jusqu’à l’arbre de chaque moteur. Un rendement est le rapport entre puissance utile et puissance absorbée sur un périmètre défini. Pour deux étages successifs, la puissance utile du premier est la puissance absorbée par le second.

### QB.1

> [!INDICATION]
> Dans le DTS5, suivre le chemin qui part de la caténaire. Associer les symboles aux noms de blocs du DTS4.

#### Solution

| Repère du DTS5 | Élément identifié avec le DTS4 |
|---|---|
| 1 | **Pantographe** |
| 2 | **Convertisseur de puissance DC/AC** (onduleur) |
| 3 | **Moteur de traction asynchrone triphasé** |
| 4 | **Roue motrice**, dans l’ensemble « réducteurs + roues » |

Le repère 2 pointe vers le symbole DC/AC à l’intérieur du coffre, qui comprend aussi des organes de commutation, de protection et de filtrage. La lettre M signale le moteur et le repère 4 désigne une roue du bogie.

### QB.2

> [!INDICATION]
> Compter les départs depuis les pantographes dans le DTS3 et repérer le nombre de coffres alimentés par chaque départ.

#### Solution

Chacun des quatre pantographes du train alimente un coffre de traction (DTS3). La rame dispose donc de **quatre coffres de traction**. On répartit également entre eux la puissance de traction de 3 500 kW absorbée à la caténaire.

$$
P_{\mathrm{abs,coffre}} = \frac{P_{\text{caténaire}}}{N_{\mathrm{coffres}}}
$$

$$
\boxed{P_{\mathrm{abs,coffre}} = 875\ \mathrm{kW}}
$$

La puissance de 3,5 MW vaut 3 500 kW. La répartition égale entre coffres identiques est celle du modèle de calcul du sujet, qui affecte déjà toute cette puissance à la traction.

### QB.3

> [!INDICATION]
> Écrire la définition du rendement et repérer de quel côté du coffre se trouve la puissance calculée en Q B.2.

#### Solution

Avec un rendement de 95 % pour le convertisseur et des pertes négligeables dans les autres éléments du coffre, la puissance électrique fournie aux moteurs est donnée par le produit suivant.

$$
P_{\mathrm{sortie,coffre}} = \eta_{\mathrm{convertisseur}} P_{\mathrm{abs,coffre}}
$$

$$
\boxed{P_{\mathrm{sortie,coffre}} = 831{,}25\ \mathrm{kW}}
$$

La puissance donnée en Q B.2 est celle qui entre dans le coffre. Avec 95 % de rendement, 5 % de cette puissance est perdue dans la conversion, soit 43,75 kW par coffre.

### QB.4

> [!INDICATION]
> Dans le DTS3, partir d’un seul coffre et compter les symboles M desservis sur ses bogies.

#### Solution

Chaque coffre alimente deux bogies de deux moteurs, donc **quatre moteurs de traction**. En répartissant également la puissance de sortie du coffre entre eux, on obtient la puissance électrique absorbée par un moteur.

$$
P_{\mathrm{abs,moteur}} = \frac{P_{\mathrm{sortie,coffre}}}{4}
$$

$$
\boxed{P_{\mathrm{abs,moteur}} \approx 207{,}8\ \mathrm{kW}}
$$

La valeur 831,25 kW est déjà donnée par coffre. La division se fait donc par le nombre de moteurs desservis par ce coffre, chacun recevant la même puissance dans le modèle.

### QB.5

> [!INDICATION]
> Convertir le rendement en coefficient et identifier la puissance à l’arbre que l’on pourra comparer à la valeur du DTS6.

#### Solution

On applique le rendement de 94,4 % à la puissance électrique absorbée par un moteur.

$$
P_{\mathrm{utile,moteur}} = \eta_{\mathrm{moteur}} P_{\mathrm{abs,moteur}}
$$

$$
\boxed{P_{\mathrm{utile,moteur}} \approx 196{,}2\ \mathrm{kW}}
$$

**Le moteur fonctionne en dessous de sa puissance nominale** de 250 kW (DTS6). Le point étudié représente environ 78,5 % de cette puissance.

> [!METHODE]
> Comparer deux puissances prises au même endroit de la chaîne. Ici, la valeur nominale du moteur et la puissance utile calculée sont toutes deux des puissances mécaniques à l’arbre.

### QB.6

> [!INDICATION]
> Compter les moteurs de la rame en partant des véhicules motorisés.

> [!INDICATION]
> Pour le rendement global, prendre la puissance électrique absorbée à la caténaire et la puissance mécanique produite par l’ensemble des moteurs.

#### Solution

Les quatre voitures motorisées totalisent seize moteurs. En conservant les valeurs de calcul avant arrondi, on obtient la puissance mécanique disponible aux arbres des moteurs.

$$
P_{\mathrm{utile,total}} = 16 P_{\mathrm{utile,moteur}}
$$

$$
P_{\mathrm{utile,total}} = 3\,138{,}8\ \mathrm{kW}
$$

Le rendement demandé rapporte cette puissance à la puissance absorbée à la caténaire pour la traction.

$$
\eta_{\mathrm{traction}} = \frac{P_{\mathrm{utile,total}}}{P_{\text{caténaire}}}
$$

$$
\boxed{\eta_{\mathrm{traction}} = 89{,}68\,\%}
$$

On peut vérifier le résultat en multipliant les rendements des deux conversions successives.

$$
\eta_{\mathrm{traction}} = 0{,}95 \times 0{,}944
$$

La puissance électrique fournie par les convertisseurs sert de puissance absorbée aux moteurs. Elle se simplifie dans le produit des deux rapports.

### QB.7

> [!INDICATION]
> Interpréter le rendement comme une fraction de puissance convertie et identifier les étages où se produisent les pertes retenues dans le calcul.

#### Solution

Dans les conditions de l’étude, **près de 90 % de la puissance électrique de traction prélevée à la caténaire est convertie en puissance mécanique aux arbres des moteurs**. Les pertes des convertisseurs et des moteurs représentent environ 361 kW sur les 3 500 kW absorbés.

Les convertisseurs dissipent ensemble 175 kW. Les moteurs perdent 186,2 kW entre leur alimentation et leurs arbres. L’addition de ces pertes correspond à la différence entre la puissance absorbée à la caténaire et la puissance mécanique utile.

## Bilan

Pour comparer deux variantes, fixer d’abord le périmètre et la référence. À la Q1.3, la référence est le trajet en métro + RER. À la Q2.5, c’est le ciment standard. À la Q3.7, c’est l’éclairage maintenu à pleine puissance pendant la journée de service. Dans chaque cas, la valeur de référence est le dénominateur du taux de réduction.

Les contrôles d’unités sont transposables à d’autres sujets. La distance multipliée par un facteur en g CO₂e par voyageur-kilomètre donne des émissions par voyageur. Le volume multiplié par un dosage donne une masse à convertir dans l’unité du facteur d’émission. La puissance en kW multipliée par une durée en heures donne une énergie en kWh.

Pour relire une chaîne de puissance, repérer la source, la charge et la forme d’énergie à chaque étape. La caténaire fournit 1 500 V continus au train. L’onduleur alimente les moteurs en alternatif et l’arbre fournit la puissance mécanique. Les rendements se multiplient entre étages successifs, ce qui donne **89,68 %** de la caténaire aux arbres dans le cas étudié.
