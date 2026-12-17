# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D ITEC 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2aab4c706ba83010db130f2159a471c25a07131#diff-6efec5243f8b2e906f0b6860ad16d6c9d84df14774ded1d4eb57b7b18239045c) |

## Présentation du sujet

L’épreuve dure 3 h 30. Elle porte sur la ligne 15 Sud du Grand Paris Express et sur la gare Arcueil-Cachan. La partie commune (14 points, 2 h 30 indicatives) demande de comparer des modes de transport et des ciments, puis d’étudier les consommations de l’éclairage et des escaliers mécaniques. La partie spécifique ITEC (6 points, 1 h indicative) associe la cinématique d’un vantail au dimensionnement d’un vitrage soumis à une poussée de foule. Les deux parties sont indépendantes et sont rédigées sur des copies séparées.

Les questions de lecture directe, comme Q1.4, QA.4 et QB.2, permettent d’avancer rapidement. Les questions Q2.3 à Q2.6, Q3.3 à Q3.7 et QA.6 à QA.10 forment des chaînes de calcul. En cas de blocage sur une valeur, écrire la relation littérale permet de traiter la suite. Reporter les résultats sur les documents réponses au fil des questions.

## Partie commune

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

**Rappel de cours** — Une émission par voyageur et par kilomètre se multiplie par la distance pour obtenir l’émission par voyageur. Pour comparer des trajets ayant les mêmes extrémités, on additionne les émissions de tous les tronçons, même si leurs longueurs diffèrent selon le mode.

### Q1.1

> [!INDICATION]
> Dans le DT1, choisir une mesure liée aux déplacements ou aux milieux naturels, une liée à l’accès aux services et une liée à l’activité des entreprises.

#### Solution

- **Pilier environnemental** — La ligne permet de remplacer des trajets en voiture par des trajets en transport en commun, ce qui réduit les émissions de gaz à effet de serre liées à ces déplacements.
- **Pilier sociétal** — Les nouvelles dessertes, avec leurs correspondances, facilitent l’accès aux services de santé, à l’enseignement et à la culture.
- **Pilier économique** — Une partie des marchés de travaux est attribuée à des groupements d’entreprises du territoire, ce qui soutient leur activité.

### Q1.2

> [!INDICATION]
> Le tableau du DT2 donne un facteur par kilomètre. Décomposer le premier itinéraire en tronçons avant de comparer les émissions sur le trajet complet.

#### Solution

Pour un mode donné, on multiplie le facteur d’émission $f$ par la distance $d$. La distance annule le « par kilomètre » du facteur.

$$
E = d\,f
$$

Le premier trajet comprend 13 km de métro puis 26 km de RER. Avec les facteurs du DT2, ces tronçons émettent respectivement 49,4 g CO₂e et 171,6 g CO₂e par voyageur.

| Trajet actuel | Calcul à partir du DT2 | Émissions par voyageur (g CO₂e) |
| --- | --- | ---: |
| Métro puis RER | $13\times 3{,}8 + 26\times 6{,}6$ | **221** |
| Bus | $32\times 89$ | **2 848** |
| Voiture | $30\times 134$ | **4 020** |

**Le trajet en métro puis RER est le moins carboné**, bien que sa distance totale soit la plus longue des trois.

### Q1.3

> [!INDICATION]
> Associer les 33 km au facteur du mode utilisé sur toute la ligne. Pour le pourcentage de réduction, repérer quel trajet sert de référence.

#### Solution

Le trajet sur la ligne 15 Sud se fait entièrement en métro. Le facteur est de 3,8 g CO₂e par voyageur et par kilomètre.

$$
E_{15} = d_{15}\,f_{\text{métro}}
$$

$$
\boxed{E_{15} = 125{,}4\,\mathrm{g\,CO_2e}\text{ par voyageur}}
$$

Par rapport aux 221 g CO₂e du trajet actuel en métro puis RER, on évite 95,6 g CO₂e. On rapporte cette économie à l’émission initiale.

$$
r = \frac{E_{\text{réf}}-E_{15}}{E_{\text{réf}}}
$$

$$
\boxed{r \approx 43{,}3\,\%}
$$

> [!METHODE]
> Pour calculer une baisse relative, l’écart se divise par la valeur de départ. Le passage du rapport au pourcentage se fait en multipliant par 100.

### Q1.4

> [!INDICATION]
> Repérer dans le DT3 la fiche dont la destination est Pont de Sèvres. Emprunter une minute, soit 60 secondes, si besoin lors de la soustraction.

#### Solution

Le DT3 indique un temps de 10 min 45 s avec la ligne 15 Sud et de 50 min avec la solution actuelle. Pour soustraire les durées, on écrit 50 min sous la forme 49 min 60 s. L’écart représente **un gain de 39 min 15 s**.

### Q1.5

> [!INDICATION]
> Calculer d’abord le nombre de passages dans un sens sur les créneaux de pointe. Employer la même unité pour la durée totale et l’intervalle entre trains.

> [!INDICATION]
> Pour un instant de passage dans chacun des deux sens, appliquer le pourcentage à la capacité cumulée des deux rames.

#### Solution

Le DT4 donne deux périodes de pointe de deux heures, de 8 h à 10 h et de 17 h à 19 h. Elles totalisent 240 min. À raison d’un train toutes les 2 min dans chaque sens, cela fait 120 passages par sens, soit 120 paires de trains.

$$
N_{\mathrm{paires}} = \frac{T_{\mathrm{pointe}}}{\Delta t}
$$

Une paire représente 2 000 places et donc 400 voyageurs entrant ou sortant de la gare à 20 % de cette capacité. Avec $n_{\mathrm{paire}}$ le nombre de ces voyageurs pour une paire, le total est

$$
N_{\mathrm{pointe}} = N_{\mathrm{paires}}\,n_{\mathrm{paire}}
$$

$$
\boxed{N_{\mathrm{pointe}} = 48\,000\text{ voyageurs par jour}}
$$

> [!PIEGE]
> Le pourcentage de l’énoncé regroupe les voyageurs qui entrent et ceux qui sortent. Le calcul compte donc une fois les 400 voyageurs par paire de trains.

### Q1.6

> [!INDICATION]
> Les heures de pointe et les heures normales couvrent ensemble la journée. Additionner leurs effectifs, puis mesurer l’écart avec la prévision de la gare.

#### Solution

$$
N_{\mathrm{jour}} = N_{\mathrm{pointe}} + N_{\mathrm{heures\ normales}}
$$

$$
\boxed{N_{\mathrm{jour}} = 93\,000\text{ voyageurs par jour}}
$$

L’écart avec la prévision vaut 2 000 voyageurs. Pour en apprécier l’importance, on le compare à la prévision.

$$
r_{\text{écart}} = \frac{2\,000}{95\,000}
$$

**L’estimation se situe environ 2,1 % sous la prévision, donc reste proche des 95 000 voyageurs attendus.**

### Q1.7

> [!INDICATION]
> Pour chacun des deux publics, choisir une conséquence concrète. Réutiliser un résultat chiffré de trajet, puis expliquer l’effet d’un report de la voiture vers le métro.

#### Solution

- **Pour les usagers**, la ligne libère 39 min 15 s sur un trajet entre Arcueil-Cachan et Pont de Sèvres.
- **Pour les riverains**, la ligne peut réduire la circulation routière en offrant une alternative à la voiture. Un voyageur qui passe de la voiture à la ligne 15 Sud sur le trajet Pont de Sèvres–Noisy-Champs passe de 4 020 à 125,4 g CO₂e pour ce déplacement.

## Partie 2 — Comment les solutions technologiques envisagées limitent-elles les impacts environnementaux lors de la construction de la gare ?

**Rappel de cours** — Un facteur d’émission par tonne de ciment se multiplie par une masse en tonnes. Pour mesurer l’effet du changement de ciment, on garde le même volume de béton et le même dosage. Cette base de comparaison permet de faire apparaître l’effet du facteur d’émission.

### Q2.1

> [!INDICATION]
> Regarder les deux diagrammes du DT6. Relever la liste des constituants dans celui qui indique les masses, puis chercher le contributeur principal dans l’autre.

#### Solution

Les constituants sont **l’eau, le ciment, le sable et les graviers**. Le sable et les graviers constituent les granulats. Dans la répartition moyenne du DT6, le ciment représente 12 % de la masse du béton et **98 % de l’empreinte carbone de fabrication des constituants**. C’est donc le constituant à privilégier quand on cherche à réduire cette empreinte.

### Q2.2

> [!INDICATION]
> Le schéma du DT7 attribue deux parts d’émissions à la fabrication du clinker. Repérer la plus grande et les actions indiquées en regard.

#### Solution

**La décarbonatation du calcaire lors de la cuisson du clinker** rejette la plus grande part du CO₂, environ 60 % d’après le DT7. La réaction chimique libère du CO₂ à partir du calcaire chauffé. Pour réduire ces rejets par tonne de ciment, on diminue la proportion de clinker et on utilise davantage d’ajouts, comme les laitiers ou les cendres. La seconde source est la combustion qui chauffe le four. Sur ce poste, le DT7 indique un recours accru aux combustibles alternatifs.

> [!METHODE]
> Associer une action à sa source d’émission. La substitution d’une partie du clinker vise les émissions de la réaction chimique. Le choix des combustibles agit sur les émissions liées au chauffage du four.

### Q2.3

> [!INDICATION]
> Traiter la paroi comme un volume d’épaisseur uniforme. Convertir l’épaisseur dans l’unité compatible avec la surface donnée.

#### Solution

La surface des panneaux vaut 30 000 m² et leur épaisseur de 122 cm vaut 1,22 m. Multiplier les deux grandeurs donne le volume de béton coulé.

$$
V = S\,e
$$

$$
\boxed{V = 36\,600\,\mathrm{m^3}}
$$

### Q2.4

> [!INDICATION]
> Passer du volume de béton à la masse de ciment par le dosage, puis de la masse aux émissions grâce au graphique du DT7.

> [!INDICATION]
> Les facteurs du DT7 sont donnés par tonne de ciment. Vérifier l’unité de la masse avant de remplir les deux colonnes du DR1.

#### Solution

Le dosage $d$ vaut 385 kg de ciment par mètre cube de béton, soit 0,385 t/m³. Pour le volume calculé à la Q2.3, la masse totale de ciment est la même pour les deux bétons.

$$
m_{\mathrm{c}} = V\,d
$$

$$
m_{\mathrm{c}} = 14\,091\,\mathrm{t}
$$

Le DT7 donne 866 kg CO₂e par tonne de ciment pour le CEM I et 461 pour le CEM III/A. Le produit du facteur $f$ par la masse donne le total en kg CO₂e.

$$
E = m_{\mathrm{c}}\,f
$$

| Donnée du DR1 | CEM I | CEM III/A |
| --- | ---: | ---: |
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e par tonne de ciment) | 866 | 461 |
| Émissions totales (kg CO₂e) | 12 202 806 | 6 495 951 |

$$
\Delta E = E_{\mathrm{CEM\,I}}-E_{\mathrm{CEM\,III/A}}
$$

$$
\boxed{\Delta E = 5\,706\,855\,\mathrm{kg\,CO_2e}}
$$

Cette valeur à reporter au DR1 correspond aux émissions évitées. On retrouve dans le tableau les 12 202 806 kg CO₂e déjà indiqués pour le CEM I, ce qui vérifie l’unité de la masse et le calcul.

### Q2.5

> [!INDICATION]
> Reprendre la différence du DR1 et la rapporter au total correspondant au ciment standard.

#### Solution

$$
r_{\mathrm{ciment}} = \frac{E_{\mathrm{CEM\,I}}-E_{\mathrm{CEM\,III/A}}}{E_{\mathrm{CEM\,I}}}
$$

$$
r_{\mathrm{ciment}} = \frac{5\,706\,855}{12\,202\,806}
$$

$$
\boxed{r_{\mathrm{ciment}} \approx 46{,}8\,\%}
$$

La masse de ciment étant identique aux deux colonnes, on peut aussi utiliser directement les facteurs par tonne. La même masse apparaît au numérateur et au dénominateur du rapport et se simplifie.

### Q2.6

> [!INDICATION]
> Repérer le seuil demandé. Pour estimer la baisse sur le béton, regarder quelle fraction de l’empreinte de référence est attribuée au ciment dans le DT6.

#### Solution

La contribution du ciment baisse de 46,8 %. Si les autres constituants gardent la même empreinte, l’économie sur le béton est égale à celle sur le ciment, rapportée cette fois à l’empreinte totale du béton de référence. Avec la part moyenne du DT6 et le taux de la Q2.5 avant arrondi, on obtient

$$
r_{\text{béton}} \approx 0{,}98\,r_{\mathrm{ciment}}
$$

soit **environ 45,8 % de réduction**. Cette estimation dépasse le seuil de 40 %. **L’exigence est donc satisfaite pour le béton des parois moulées, avec les données de l’étude.**

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

**Rappel de cours** — La puissance mesure un débit d’énergie. À puissance constante, l’énergie est le produit de la puissance par la durée. Une puissance en kW associée à une durée en heures donne des kWh. Quand la puissance change par paliers, on calcule une énergie pour chaque palier, puis on fait la somme.

### Q3.1

> [!INDICATION]
> Repérer l’éclairage décrit par une puissance au mètre. Calculer la longueur totale correspondante pour une voiture et appliquer les puissances unitaires aux deux autres éclairages.

#### Solution

Les deux éclairages latéraux totalisent 36 m par voiture. Les autres éclairages se comptent par appareil. On utilise les trois puissances du DT5 pour renseigner la première ligne du DR2.

| Puissance pour une voiture (DR2) | Latéraux | Centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Calcul | $2\times 18\times 8$ | $3\times 25$ | $6\times 5$ |
| Résultat (W) | **288** | **75** | **30** |

### Q3.2

> [!INDICATION]
> Passer de la voiture au train en gardant les colonnes par famille d’éclairage. Appliquer l’hypothèse de l’énoncé pour les seuils.

#### Solution

Il y a six voitures. Les puissances latérales et centrales sont multipliées par six. La contribution des seuils est négligée pour cette ligne du DR2.

| Éclairage du train (DR2) | Latéraux | Centraux | Seuils de porte |
| --- | ---: | ---: | --- |
| Puissance retenue (W) | **1 728** | **450** | Négligeable |

Le total calculé pour les deux familles retenues vaut

$$
\boxed{P_{\text{latéraux}+\text{centraux}} = 2\,178\,\mathrm{W}}
$$

### Q3.3

> [!INDICATION]
> Utiliser la puissance explicitement donnée pour ce calcul. Convertir les watts en kilowatts et les minutes en fraction d’heure.

#### Solution

À partir de cette question, l’énoncé fixe la puissance à 2 150 W, soit 2,150 kW. Les 45 min représentent trois quarts d’heure. La durée de service de 19 h 45 min correspond donc à 19,75 h.

$$
E_{\mathrm{permanent}} = P\,\Delta t
$$

$$
E_{\mathrm{permanent}} = 2{,}150\times 19{,}75\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{permanent}} \approx 42{,}46\,\mathrm{kWh}\text{ par jour}}
$$

> [!PIEGE]
> En écriture décimale, 45 min valent 0,75 h. La puissance de 2 150 W fournie à cette question sert de référence pour la comparaison qui suit.

### Q3.4

> [!INDICATION]
> Partir du premier losange du DR3. L’ouverture des portes commande un niveau prioritaire. Quand les portes sont fermées, associer chaque test horaire à la hauteur du palier sur le graphe.

#### Solution

Lorsque le train est en gare avec les portes ouvertes, le premier test commande directement le niveau 3 pour les trois éclairages. Lorsque les portes se ferment, les seuils s’éteignent et les éclairages latéraux et centraux retrouvent le niveau du cycle horaire. Les changements de niveau interviennent au début de chaque nouveau créneau.

| Test du DR3 pendant le service | Latéraux | Centraux | Seuils de porte |
| --- | :---: | :---: | :---: |
| Train en gare et portes ouvertes | 3 | 3 | 3 |
| Sinon, de 5 h 30 à 6 h ou de 21 h à 1 h 15 le lendemain | **1** | **1** | **0** |
| Sinon, de 6 h à 9 h, de 12 h à 15 h ou de 18 h à 21 h | **2** | **2** | **0** |
| Sinon, de 9 h à 12 h ou de 15 h à 18 h | **3** | **3** | **0** |

> [!METHODE]
> Pour vérifier l’algorigramme, prendre un même horaire du soir avec les portes ouvertes puis fermées. L’ouverture doit allumer les seuils et forcer le niveau haut. Après la fermeture, le niveau est de nouveau déterminé par l’heure.

### Q3.5

> [!INDICATION]
> Regrouper les intervalles de même niveau. Pour l’intervalle qui traverse minuit, additionner la durée avant minuit et celle après minuit.

> [!INDICATION]
> Convertir chaque puissance du DR4 en kW avant d’utiliser sa durée en heures. Vérifier que la somme des durées couvre exactement le service.

#### Solution

Au niveau 1, le premier intervalle dure 30 min. Le second dure 3 h avant minuit et 1 h 15 min après minuit, soit 4 h 15 min. Au niveau 2, il y a trois intervalles de 3 h. Au niveau 3, il y a deux intervalles de 3 h.

| Ligne du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
| --- | ---: | ---: | ---: |
| Pourcentage de la puissance | 57 % | 76 % | 100 % |
| Puissance absorbée (kW) | 1,2255 | 1,634 | 2,150 |
| Durée (h) | **4,75** | **9** | **6** |
| Énergie consommée (kWh) | **5,82** | **14,71** | **12,90** |

La somme des durées est de 19,75 h. Le tableau donne les énergies au centième de kWh, calculées pour chaque palier à partir de sa puissance et de sa durée.

$$
E_i = P_i\,\Delta t_i
$$

Le niveau 1 se calcule par exemple avec le produit $1{,}2255\times 4{,}75$ en kWh.

### Q3.6

> [!INDICATION]
> Chaque ligne de calcul donne la consommation d’un palier sur tous ses créneaux. Additionner les trois énergies.

#### Solution

$$
E_{\mathrm{cycle}} = E_1 + E_2 + E_3
$$

$$
E_{\mathrm{cycle}} = \left(1{,}2255\times 4{,}75+1{,}634\times 9+2{,}150\times 6\right)\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{cycle}} \approx 33{,}43\,\mathrm{kWh}\text{ par jour}}
$$

Les puissances et les durées du DR4 décrivent ici le cycle horaire de base. Il faudrait connaître le temps cumulé d’ouverture des portes sur les plages des niveaux 1 et 2 pour chiffrer l’effet des passages temporaires au niveau 3.

### Q3.7

> [!INDICATION]
> Comparer la consommation du cycle à celle calculée pour la même durée à pleine puissance. Présenter l’économie absolue puis relative.

#### Solution

La consommation de référence est d’environ 42,46 kWh. Avec le cycle, elle est d’environ 33,43 kWh. On garde les valeurs avant arrondi pour calculer leur différence et le pourcentage.

$$
\Delta E = E_{\mathrm{permanent}}-E_{\mathrm{cycle}}
$$

$$
r_E = \frac{\Delta E}{E_{\mathrm{permanent}}}
$$

**Le cycle horaire réduit la consommation d’environ 9,04 kWh par jour et par train, soit 21,3 %.** L’économie vient des créneaux où les éclairages centraux et latéraux sont réglés à 57 % ou à 76 % de leur puissance maximale.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

**Rappel de cours** — Une chaîne de puissance suit l’énergie de la source jusqu’à l’action sur le système. On observe la forme de l’énergie avant et après chaque bloc pour reconnaître sa fonction. Pour les calculs de déplacement, à vitesse constante, le temps est le quotient de la longueur de trajectoire par la vitesse.

### Q4.1

> [!INDICATION]
> Suivre le trajet depuis le réseau électrique jusqu’aux marches. Déterminer quel bloc établit l’alimentation, lequel module l’énergie fournie et lequel change sa forme.

#### Solution

| Bloc du DR5 | Fonction | Rôle dans l’entraînement |
| --- | --- | --- |
| Coffret d’alimentation électrique et protections | **Alimenter** | Fournit l’énergie électrique issue du réseau et protège le circuit. |
| Variateur de vitesse | **Distribuer** | Alimente le moteur suivant la commande de vitesse. |
| Moteur asynchrone | **Convertir** | Produit une rotation mécanique à partir de la puissance électrique. |
| Réducteur | **Adapter** | Ajuste la vitesse de rotation et le couple. |
| Transmissions par chaînes | **Transmettre** | Acheminent la puissance mécanique vers les marches. |

### Q4.2

> [!INDICATION]
> Utiliser le moteur comme repère pour identifier le changement de forme d’énergie. Pour la sortie de chaîne, observer le déplacement utile des marches sur la partie inclinée.

#### Solution

| Liaison repérée sur le DR5 | Type d’énergie |
| --- | --- |
| Variateur → moteur | **Électrique** |
| Moteur → frein | **Mécanique de rotation** |
| Frein → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation** |

Les arbres de l’entraînement tournent entre le moteur et le mécanisme à chaînes. En sortie, les chaînes entraînent les marches qui se déplacent le long de la trajectoire utile.

### Q4.3

> [!INDICATION]
> Sur le triangle de l’énoncé, repérer le côté opposé à l’angle et l’hypoténuse. Pour le temps, employer la longueur trouvée dans la relation entre distance et vitesse.

#### Solution

La hauteur $H$ de 7,4 m est le côté opposé à l’angle de 30°. La longueur $L_1$ est l’hypoténuse. Le sinus vaut 0,5.

$$
L_1 = \frac{H}{\sin 30^\circ}
$$

$$
\boxed{L_1 = 14{,}8\,\mathrm{m}}
$$

La vitesse donnée de 0,5 m/s est la vitesse le long de l’escalier. Le temps de parcours de la partie inclinée vaut donc

$$
t = \frac{L_1}{v}
$$

$$
\boxed{t = 29{,}6\,\mathrm{s}}
$$

### Q4.4

> [!INDICATION]
> Repérer le premier tronçon incliné du schéma DT8. Comparer son temps affiché au calcul, avec la précision utilisée sur le schéma.

#### Solution

Le premier tronçon incliné descend du rez-de-chaussée au niveau −1. Il est annoté **30 s** dans le DT8. Le résultat de 29,6 s est à 0,4 s de la valeur affichée et s’y arrondit à la seconde près.

### Q4.5

> [!INDICATION]
> Le DT4 donne la durée des créneaux de pointe. Appliquer le calcul d’énergie à un escalier sur ces créneaux.

#### Solution

Un escalier fonctionne avec une puissance moyenne de 12 kW pendant 2 h le matin et 2 h le soir. On peut utiliser directement la puissance moyenne sur la durée totale de pointe.

$$
E_{\mathrm{pointe}} = P_{\mathrm{moy}}\,T_{\mathrm{pointe}}
$$

$$
\boxed{E_{\mathrm{pointe}} = 48\,\mathrm{kWh}\text{ par jour et par escalier}}
$$

### Q4.6

> [!INDICATION]
> Comparer d’abord les énergies puis les durées associées. Quel signal permettrait à la commande de détecter qu’un voyageur arrive ?

#### Solution

Un escalier absorbe **52 kWh aux heures normales et 48 kWh aux heures de pointe**. Les heures normales totalisent 15 h 45 min, ce qui explique qu’elles puissent représenter un peu plus d’énergie malgré une puissance moyenne plus faible. Le quotient de 52 kWh par 15,75 h donne une puissance moyenne d’environ 3,30 kW, contre 12 kW aux heures de pointe.

**Un détecteur de présence peut commander une marche à vitesse réduite quand l’escalier est vide**, puis demander le retour à la vitesse nominale à l’approche d’un voyageur. Le variateur du DR5 réalise le changement de vitesse sur commande.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment optimiser le temps d’échange voyageur en garantissant la sécurité des usagers ?

**Rappel de cours** — Pour un mouvement de translation, l’énergie cinétique est proportionnelle à la masse et au carré de la vitesse. Lorsqu’une accélération est constante, le gain de vitesse est son produit par la durée. Sur un graphe de vitesse, une rampe croissante décrit une accélération et un palier décrit une vitesse constante.

### QA.1

> [!INDICATION]
> Modéliser le vantail par un parallélépipède. Calculer son volume dans l’unité correspondant à la masse volumique du verre.

#### Solution

Les dimensions du vantail converties en mètres sont 0,900 m, 2,200 m et 0,020 m. Leur produit vaut 0,0396 m³. En multipliant ce volume par la masse volumique du verre, 2 500 kg/m³, on obtient

$$
m = \rho_{\mathrm{verre}}\,V
$$

$$
\boxed{m = 99\,\mathrm{kg}}
$$

### QA.2

> [!INDICATION]
> Le seuil indiqué concerne l’ensemble des parties mobiles. Répartir l’énergie admissible entre les vantaux ayant le même mouvement.

#### Solution

Les deux vantaux sont identiques et ferment avec le même profil de vitesse. Leurs énergies cinétiques s’additionnent. On divise le seuil de 20 J par deux.

$$
\boxed{E_{\mathrm{c,max,1}} = 10\,\mathrm{J}}
$$

### QA.3

> [!INDICATION]
> Utiliser le seuil d’énergie d’un vantail et la masse imposée pour la suite. Isoler le carré de la vitesse avant de prendre la racine.

#### Solution

La masse de calcul vaut 100 kg. À partir de l’expression de l’énergie cinétique, on obtient

$$
v_{\max} = \sqrt{\frac{2E_{\mathrm{c,max,1}}}{m}}
$$

$$
v_{\max} = \sqrt{\frac{2\times 10}{100}}\,\mathrm{m\,s^{-1}}
$$

$$
\boxed{v_{\max} \approx 0{,}447\,\mathrm{m\,s^{-1}}}
$$

### QA.4

> [!INDICATION]
> Suivre la courbe de vitesse du DTS1 de gauche à droite. Lire si la vitesse augmente, reste stable ou diminue sur chaque intervalle.

#### Solution

| Phase | Évolution de la vitesse | Nature du mouvement |
| --- | --- | --- |
| 1 | Augmentation linéaire depuis le repos | **Uniformément accéléré** |
| 2 | Palier | **À vitesse constante** |
| 3 | Diminution linéaire jusqu’à l’arrêt | **Uniformément décéléré** |

Le graphe d’accélération confirme cette lecture. L’accélération est positive en phase 1, nulle en phase 2 et négative en phase 3, avec le sens positif orienté dans le sens de fermeture.

### QA.5

> [!INDICATION]
> Sur le graphe de vitesse, relever l’abscisse de la transition entre la rampe et le palier. La phase 1 débute à l’origine des temps.

#### Solution

La première verticale en pointillés se trouve à **0,5 s**. Le départ est à 0 s, donc **la phase 1 dure 0,5 s**.

### QA.6

> [!INDICATION]
> Utiliser le graphe d’accélération et lire l’ordonnée du premier palier, avec son signe et son unité.

#### Solution

Sur le graphe $a(t)$ du DTS1, le premier palier est au-dessus de zéro, sur la graduation 0,8. L’accélération est constante en phase 1.

$$
\boxed{a_1 = +0{,}8\,\mathrm{m\,s^{-2}}}
$$

### QA.7

> [!INDICATION]
> Partir de la vitesse initiale nulle et calculer le gain de vitesse sur toute la première phase. Comparer le résultat à la limite de la QA.3.

#### Solution

Avec une accélération constante $a_1$ et une durée $\Delta t_1$ de 0,5 s, la vitesse atteinte s’obtient en ajoutant le gain de vitesse à la vitesse initiale nulle.

$$
v_1 = a_1\,\Delta t_1
$$

$$
\boxed{v_1 = 0{,}40\,\mathrm{m\,s^{-1}}}
$$

La vitesse maximale du profil est de 0,40 m/s, inférieure aux 0,447 m/s admissibles. Pour vérifier directement le seuil de la norme, on calcule l’énergie de deux vantaux à 0,40 m/s.

$$
E_{\mathrm{c,total}} = 2\times\frac12\,m\,v_1^2
$$

Deux vantaux de 100 kg à cette vitesse totalisent 16 J, valeur inférieure au seuil de 20 J. **Le profil satisfait donc le critère de sécurité lié à l’énergie cinétique.**

### QA.8

> [!INDICATION]
> Garder les trois distances en mètres. La course du vantail se répartit entre la rampe de démarrage, le palier et la rampe d’arrêt.

> [!INDICATION]
> Le palier commence à la vitesse atteinte en fin de phase 1. Employer cette vitesse pour obtenir le temps de parcours sur la distance restante.

#### Solution

La course totale vaut 0,90 m et chaque rampe occupe 0,10 m. Il reste pour le palier

$$
d_2 = d_{\mathrm{tot}} - d_1 - d_3
$$

$$
\boxed{d_2 = 0{,}70\,\mathrm{m}}
$$

La vitesse est alors constante à 0,40 m/s. Le quotient $\Delta t_2=d_2/v_1$ donne

$$
\boxed{\Delta t_2 = 1{,}75\,\mathrm{s}}
$$

### QA.9

> [!INDICATION]
> Additionner les trois durées. Transformer ensuite la tolérance de fermeture en un intervalle pour faire la comparaison.

#### Solution

Les durées de démarrage, de déplacement à vitesse constante et de freinage valent respectivement 0,5 s, 1,75 s et 0,5 s.

$$
t_{\mathrm{fermeture}} = \Delta t_1 + \Delta t_2 + \Delta t_3
$$

$$
\boxed{t_{\mathrm{fermeture}} = 2{,}75\,\mathrm{s}}
$$

La cible de $3{,}0\,\mathrm{s}$ à $\pm 0{,}5\,\mathrm{s}$ définit un intervalle allant de 2,50 à 3,50 s. **La durée calculée appartient à l’intervalle demandé.**

### QA.10

> [!INDICATION]
> Rédiger une conclusion qui reprend le temps total et l’énergie au point le plus rapide du profil.

#### Solution

**La fermeture est effectuée en 2,75 s**, soit 0,25 s sous la cible de 3 s et à l’intérieur de la plage autorisée. **L’énergie cinétique maximale des deux vantaux est de 16 J**, sous les 20 J admissibles d’après la norme citée. Ce profil concilie donc une fermeture dans le temps demandé et le respect du seuil d’énergie.

La durée obtenue ne dépasse que de 0,25 s la borne basse de 2,50 s. La phase 1 fixe la vitesse du palier à 0,40 m/s et les deux rampes laissent 0,70 m à parcourir. On ne peut donc pas raccourcir les 1,75 s du palier en conservant ces rampes. Toute modification du profil demanderait de vérifier à nouveau le seuil de 20 J.

## Partie B — Comment choisir le type de verre des panneaux de la façade de quai et vérifier leur déformation en cas de poussée d’une foule de voyageurs ?

**Rappel de cours** — Une charge linéique est une force par unité de longueur. Pour une charge uniforme, sa résultante sur un panneau se calcule en multipliant cette charge par la largeur chargée. L’étude vérifie ensuite deux critères, le déplacement qui renseigne sur le fonctionnement et la contrainte qui sert ici à évaluer la marge de résistance.

### QB.1

> [!INDICATION]
> Parcourir toutes les lignes de la grille de choix du verre. Vérifier en particulier les critères qui distinguent les deux verres les mieux notés contre l’effraction.

#### Solution

**Le verre feuilleté** est le choix indiqué par le DTS3. Il obtient « ++ » pour le vandalisme et l’effraction, comme le verre trempé sécurisé. Sa note de flexion et celle de prévention des coupures sont aussi « ++ ». Il reçoit « + » en protection incendie. L’intercalaire décrit au DTS4 maintient ensemble les fragments en cas de casse.

### QB.2

> [!INDICATION]
> Dans le DTS2, chercher « quais de gare » dans les exemples. Reporter la catégorie trouvée dans le tableau des charges horizontales.

#### Solution

Les quais de gare sont explicitement cités parmi les espaces susceptibles d’accueillir des foules importantes. Ils relèvent de la **catégorie C5**. La charge linéique horizontale correspondante vaut

$$
\boxed{q = 3{,}0\,\mathrm{kN\,m^{-1}}}
$$

### QB.3

> [!INDICATION]
> Convertir la largeur du panneau en mètres et la charge linéique en newtons par mètre. Le produit doit donner une force en newtons.

#### Solution

La largeur de 570 mm vaut 0,570 m. La charge linéique de la catégorie C5 vaut 3 000 N/m. Pour une charge uniforme sur toute cette largeur,

$$
F_{\mathrm{foule}} = q\,b
$$

$$
\boxed{F_{\mathrm{foule}} = 1\,710\,\mathrm{N}}
$$

Le DTS5 applique cette poussée horizontalement à 1,20 m au-dessus du quai fini.

### QB.4

> [!INDICATION]
> Reprendre l’exemple du 33.1 au DTS4. Identifier les chiffres désignant les feuilles de verre et le chiffre relatif à l’intercalaire.

#### Solution

Le 99.1 désigne deux feuilles de verre de 9 mm chacune et un intercalaire PVB. Comme demandé, on additionne les seules épaisseurs des deux feuilles de verre.

$$
\boxed{e = 18\,\mathrm{mm}}
$$

### QB.5

> [!INDICATION]
> Lire l’extrémité supérieure de l’échelle de déplacement du DTS5. Repérer où se trouve la zone de déplacement maximal et comparer la valeur au seuil.

#### Solution

Sur la carte de déplacement, le maximum est situé en partie haute du panneau et vaut **8,69 mm**. Il est inférieur à la limite de 10 mm, avec une marge de 1,31 mm. **Le critère de déplacement du cahier des charges est satisfait.**

### QB.6

> [!INDICATION]
> Lire l’extrémité haute de l’échelle de contrainte de Von Mises. Vérifier l’unité indiquée sur cette échelle.

#### Solution

La légende donne une contrainte maximale de **6,036 MPa**. L’unité N/mm² est équivalente au MPa.

### QB.7

> [!INDICATION]
> Former le rapport entre la résistance fournie et la contrainte maximale. Relire ensuite la conclusion de la QB.5 pour vérifier les deux critères étudiés.

#### Solution

Avec les valeurs en MPa, le coefficient de sécurité est un nombre sans unité.

$$
s = \frac{R_{\mathrm{flexion}}}{\sigma_{\max}}
$$

$$
s = \frac{120}{6{,}036}
$$

$$
\boxed{s \approx 19{,}9}
$$

La contrainte obtenue est donc bien inférieure à la résistance retenue dans l’étude. Le déplacement maximal est aussi inférieur à sa limite. **Dans le cas de charge simulé, le verre feuilleté de 18 mm convient aux deux critères vérifiés.**

## Bilan

- Pour un trajet ou une fabrication, convertir les activités dans l’unité du facteur d’émission, puis additionner les contributions. Les Q1.2, Q1.3, Q2.4 et Q2.5 permettent de s’exercer au calcul d’une baisse sur une référence explicitement désignée.
- Pour une consommation variable, établir d’abord le chronogramme de puissance, puis sommer les énergies par plage. Les Q3.4 à Q3.7 associent un algorigramme prioritaire, une lecture horaire qui traverse minuit et un calcul en kWh.
- Pour un mouvement en plusieurs phases, relier le graphe de vitesse, les distances et les durées. Les QA.3 et QA.7 à QA.10 vérifient un seuil énergétique puis une tolérance de temps.
- Pour une étude de résistance, convertir la charge linéique en force et comparer séparément le déplacement et la contrainte à leurs limites. Les QB.2, QB.3, QB.5 et QB.7 reprennent cette démarche.

Pour refaire le sujet, revoir les conversions d’unités, les calculs de variation en pourcentage, les fonctions de la chaîne de puissance et la lecture des échelles graphiques.
