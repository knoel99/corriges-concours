# Bac technologique STI2D — 9 - Le voilier 2WS - ITEC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9943ea6b2a0efaeebddb4bdc5096ef31c7eec7f0#diff-b8ad5c2aaae28bcb98531d26bc8821963be631ee6e8cd47d1aaa3b12060c0dfa) |

## Présentation du sujet

Cet oral de contrôle de STI2D, enseignement spécifique ITEC, pose la question de la pertinence du cargo-voile 2WS pour transporter des conteneurs le long des côtes européennes et sur des fleuves comme le Rhône. Les dix questions relient les choix de conception aux besoins de propulsion, de chargement et de navigation.

- **Enseignements communs, Q1 à Q5.** Argumenter à partir des trois piliers du développement durable et des deux brevets, lire les chaînes d'information et de puissance, puis relier traînée, poussée et puissance mécanique.
- **Enseignement spécifique, Q6 à Q10.** Choisir une pompe sur catalogue, appliquer le principe d'Archimède, traduire une coupe de coque en volume immergé et comparer les couples de redressement.

Pendant l'heure de préparation, on peut consacrer cinq minutes au repérage des DTR, vingt aux Q1 à Q5, vingt aux Q6 à Q9 et dix à la synthèse de Q10. Garder cinq minutes pour vérifier les unités et préparer l'exposé de dix minutes sur les vingt de l'oral. Q3, Q4 et Q6 sont rapides. Q5 et Q8 demandent une lecture soignée des courbes et de la coupe de coque. Les figures sont lues dans le PDF du sujet.

## Partie relative aux enseignements communs

Une justification de développement durable relie un choix technique à des effets concrets pour l'environnement, l'économie et la société. Pour le dimensionnement de la propulsion, on part de l'effort nécessaire au déplacement avant de remonter jusqu'à la puissance sur l'arbre.

### Q1

> [!INDICATION]
> Chercher dans la mise en situation un effet sur les ressources et les émissions, un effet sur les coûts ou l'activité, et un effet sur les habitants ou l'emploi. Relier chacun à un usage précis du bateau.

#### Solution

- **Pilier environnemental.** Utiliser le vent pour avancer diminue le besoin de carburant pendant les trajets à la voile et les émissions associées à cette consommation. Acheminer des conteneurs par voie d'eau, notamment sur le Rhône, permet aussi de substituer un transport fluvial à une partie des trajets en camion.
- **Pilier économique.** L'énergie du vent et la vitesse commerciale envisagée de 11 nœuds au lieu de 15 réduisent le poste carburant. L'exploitation des ports, fleuves et canaux existants limite les dépenses d'aménagement et soutient l'activité des ports côtiers et fluviaux.
- **Pilier social.** La construction et l'exploitation des navires peuvent créer des emplois dans la filière navale et la logistique portuaire. La livraison par voie d'eau réduit la pression du trafic routier dans les villes. Lorsqu'il sert d'entrepôt, le bateau contribue aussi à répondre au manque de place en zone urbaine.

> [!METHODE]
> À l'oral, construire chaque argument en deux temps. Citer le choix réalisé, puis expliquer qui ou quoi bénéficie de son effet. Un même choix, comme le recours au vent, peut avoir deux effets distincts sur les émissions et sur la dépense de carburant.

### Q2

> [!INDICATION]
> Pour chaque brevet du DTR1, identifier le composant modifié et le principe technique. Relier ensuite les caractéristiques annoncées à la fabrication, à l'entretien ou à l'usage du bateau.

#### Solution

**Strongall®** désigne une coque en V autoporteuse en tôles épaisses d'alliage d'aluminium. Le DTR1 annonce un allègement d'environ 30 % par rapport à une coque en acier de résistance comparable. Une coque plus légère réduit la masse à déplacer. L'emploi de tôles épaisses donne une structure homogène, résistante à la corrosion et moins exposée à la fatigue selon le dossier. Ces propriétés favorisent une durée de service plus longue. Les parties émergées et le pont peuvent se passer de peinture de protection, ce qui réduit les produits d'entretien utilisés. Une structure transversale réduite dégage du volume pour la cargaison.

**TurboKeels®** utilise deux quilles fixes comme réservoirs. Le circuit fermé actionné par une pompe transfère le lest entre elles. En déplaçant le plomb vers la quille au vent, on déplace le centre de gravité du même côté. Le poids du bateau crée alors un moment qui s'oppose davantage à l'inclinaison provoquée par le vent. La réduction de la gîte aide à mieux exploiter la voile. Le tirant d'eau réduit par rapport à une quille pendulaire équivalente est un atout pour les zones peu profondes. Le DTR1 associe aussi la simplicité de la solution à un faible budget et à une meilleure fiabilité.

### Q3

> [!INDICATION]
> Dans le DTR2, repérer d'abord les blocs qui reçoivent les grandeurs mesurées. Pour le moteur de propulsion, suivre la liaison portant l'ordre qui arrive à l'interface de puissance.

#### Solution

**Les capteurs de profondeur, de position et de vitesse assurent l'acquisition.** Ils mesurent les grandeurs physiques et envoient leurs signaux à l'unité de traitement 1.

Pour la propulsion mécanique, on suit la liaison issue du bloc « Commandes manuelles » jusqu'à l'interface de puissance. **L'opérateur actionne donc le moteur par une commande manuelle.** L'interface fournit au moteur la puissance électrique selon l'ordre reçu.

### Q4

> [!INDICATION]
> Partir de chacune des deux sources d'énergie du DTR2 et suivre son trajet jusqu'à l'effet mécanique qui fait avancer le bateau.

#### Solution

En **propulsion mécanique**, la chaîne est **réservoir de biocarburant → groupe électrogène → interface de puissance → moteur → hélice**. Le réservoir stocke le carburant. Le groupe électrogène fournit la puissance électrique à l'interface. Celle-ci alimente le moteur, qui convertit l'énergie électrique en énergie mécanique de rotation. L'hélice, entraînée par le moteur, exerce une poussée qui fait avancer le bateau.

En **propulsion vélique**, la chaîne est **vent → voile → coque → déplacement**. Le vent exerce un effort sur la voile. Son montage transmet cet effort à la coque, et sa composante propulsive contribue à l'avancement.

> [!METHODE]
> Sur un diagramme comportant plusieurs circuits, suivre le flux d'énergie jusqu'à l'action demandée. Les capteurs et les unités de traitement suivent le trajet de l'information. La pompe appartient au circuit de transfert du lest.

### Q5

> [!INDICATION]
> Que vaut la somme des forces dans le sens du déplacement lorsque le bateau avance en ligne droite à vitesse constante ? Utiliser le DTR3 pour évaluer l'effort de résistance à la vitesse demandée.

> [!INDICATION]
> Dans le DTR4, chercher d'abord une abscisse sur la courbe de poussée. Conserver cette abscisse pour lire le couple avec l'autre échelle verticale.

> [!INDICATION]
> La puissance mécanique de rotation s'obtient à partir du couple et de la vitesse angulaire. Convertir la fréquence de rotation en tenant compte des radians par tour et des secondes par minute.

#### Solution

À vitesse établie, l'accélération est nulle. Les deux forces longitudinales du modèle, poussée de l'hélice et traînée de la coque, sont opposées et de même intensité.

$$
F_h - T = 0
$$

Dans le DTR3, on monte depuis l'abscisse $2{,}5\ \mathrm{m\cdot s^{-1}}$ jusqu'à la courbe, puis on lit **$T\approx500\ \mathrm N$** sur l'axe des ordonnées. Il faut une poussée d'environ 500 N.

Dans le DTR4, on part de 500 N sur **l'axe de gauche** et on cherche son intersection avec la courbe de poussée $F_h$. La projection sur l'axe horizontal donne **$N_{\min}\approx680\ \mathrm{tr\cdot min^{-1}}$**. La poussée est croissante sur la courbe, ce qui justifie le caractère minimal de cette vitesse. À cette même abscisse, on rejoint la courbe de couple et on lit **$C\approx35\ \mathrm{N\cdot m}$** sur **l'axe de droite**.

Un tour vaut $2\pi$ radians et une minute contient 60 secondes. La vitesse angulaire en radians par seconde s'écrit donc

$$
\omega = \frac{2\pi N_{\min}}{60}
$$

La puissance mécanique nécessaire à l'hélice s'écrit

$$
P_\mathrm{arbre} = C\omega
$$

$$
P_\mathrm{arbre} \approx 35\times\frac{2\pi\times680}{60}\ \mathrm W
$$

$$
\boxed{P_\mathrm{arbre} \approx 2{,}5\ \mathrm{kW}}
$$

À 680 tr/min, on obtient environ 2,49 kW avec 35 N·m. Une lecture de 35,5 N·m, également compatible avec le graphique, donnerait environ 2,53 kW. **Les courbes ne permettent donc pas de garantir que les 2,5 kW du moteur suffisent à 2,5 m/s en eau calme**, même en supposant la transmission sans pertes. Des pertes de transmission augmenteraient la puissance à fournir par le moteur pour le même point de fonctionnement.

> [!PIEGE]
> Le produit $Tv$ correspond à la puissance utile d'avancement de la coque. Le produit $C\omega$ donne la puissance sur l'arbre, à comparer aux 2,5 kW du moteur dans le modèle retenu.

## Partie relative à l'enseignement spécifique

La sélection hydraulique combine une grandeur mesurable, le débit, et une contrainte d'alimentation électrique. En mécanique, la flottabilité repose sur l'équilibre vertical des forces et le redressement sur un couple qui s'oppose à la gîte.

### Q6

> [!INDICATION]
> Relever le débit dans l'exigence « Flotter et rester stable » du DTR5. Convertir séparément les litres et les minutes pour lire ensuite le catalogue dans les mêmes unités.

> [!INDICATION]
> Filtrer le tableau du DTR6 d'après l'alimentation électrique demandée. Comparer ensuite les débits maximaux des modèles restants au débit minimal du système.

#### Solution

L'exigence du DTR5 fixe le débit de la pompe à $230\ \mathrm{L\cdot min^{-1}}$. La pompe met en circulation l'huile et la grenaille de plomb transite par une conduite distincte. Il passe 60 fois plus de litres en une heure qu'en une minute, à débit constant. Un mètre cube contient 1 000 litres.

$$
q_\mathrm{requis} = \frac{230\times60}{1\,000}\ \mathrm{m^3\cdot h^{-1}}
$$

$$
\boxed{q_\mathrm{requis} = 13{,}8\ \mathrm{m^3\cdot h^{-1}}}
$$

Les modèles limités à $10{,}5\ \mathrm{m^3\cdot h^{-1}}$ sont insuffisants. On peut retenir **la CMH 43.220.3**, alimentée en triphasé $3\times400\ \mathrm V$ et donnée pour $22\ \mathrm{m^3\cdot h^{-1}}$ au maximum. Les CMH 44.220.3 et 45.300.3 satisfont aussi ces deux critères de catalogue.

> [!METHODE]
> Un débit maximal sert à écarter les modèles insuffisants. Pour valider la sélection, il faut ensuite lire le débit sur la caractéristique de la pompe à la hauteur manométrique nécessaire, avec le fluide du circuit, et vérifier la tension d'alimentation disponible.

### Q7

> [!INDICATION]
> Dans le DTR5, relever la masse du voilier à vide et celle des marchandises. Exprimer ensuite le poids du bateau et celui de l'eau déplacée.

> [!INDICATION]
> Convertir la masse volumique de l'eau en kilogrammes par mètre cube avant de calculer un volume en mètres cubes.

#### Solution

Le diagramme donne 150 tonnes à vide et 350 tonnes de chargement. On additionne les deux masses et on convertit le total en kilogrammes avec 1 000 kg par tonne.

$$
m_b = m_\mathrm{vide} + m_\mathrm{charge}
$$

$$
\boxed{m_b = 500\,000\ \mathrm{kg}}
$$

La poussée d'Archimède, dirigée vers le haut, vaut $m_e g$ en intensité. À l'équilibre, elle compense le poids $m_b g$. En simplifiant par $g$, on obtient $m_e=m_b$.

$$
\boxed{m_e = 500\,000\ \mathrm{kg}}
$$

La relation masse-volume de l'eau donne

$$
v_e = \frac{m_e}{\rho}
$$

Puisque $1\ \mathrm{m^3}$ contient $1\,000\ \mathrm{dm^3}$, la donnée $1\ \mathrm{kg\cdot dm^{-3}}$ correspond à $1\,000\ \mathrm{kg\cdot m^{-3}}$. La division de la masse d'eau déplacée par cette masse volumique donne

$$
\boxed{v_e = 500\ \mathrm{m^3}}
$$

Le volume immergé $v_i$ est égal au volume d'eau déplacée. On utilisera pour la suite les $500\ \mathrm{m^3}$ imposés par l'énoncé, quel que soit le calcul précédent.

### Q8

> [!INDICATION]
> Sur la figure de droite du DTR7, repérer la forme située sous la ligne de flottaison. Calculer l'aire de cette section en fonction de $h$, puis la multiplier par la longueur.

> [!INDICATION]
> Après avoir isolé $h$, comparer sa valeur à la hauteur totale de coque et à l'exigence du DTR5 sur la position de la ligne de flottaison.

#### Solution

La partie immergée est modélisée par un prisme de longueur $L=50\ \mathrm m$. À la coupe, la ligne d'eau ferme un triangle de base $b=12\ \mathrm m$ et de hauteur $h$. L'aire de la section immergée vaut

$$
A_i = \frac{b h}{2}
$$

Le volume du prisme vaut

$$
v_i = L A_i
$$

On isole la hauteur à laquelle la coque doit s'enfoncer pour déplacer le volume imposé.

$$
h = \frac{2v_i}{L b}
$$

$$
h = \frac{2\times500}{50\times12}\ \mathrm m
$$

$$
\boxed{h \approx 1{,}67\ \mathrm m}
$$

La coupe centrale, de hauteur $H=2{,}50\ \mathrm m$, garde environ $0{,}83\ \mathrm m$ de coque au-dessus de l'eau. **La flottabilité est vérifiée pour la charge et la forme simplifiée considérées.** La hauteur calculée respecte aussi la limite de $1{,}80\ \mathrm m$ fixée par le DTR5.

> [!PIEGE]
> La section immergée est le triangle sous la ligne d'eau. Son sommet inférieur est le point de départ de la cote $h$. Pour mesurer le tirant d'eau total, la référence basse est l'extrémité de la quille.

### Q9

> [!INDICATION]
> Classer les solutions du DTR8 selon le couple de redressement. Prendre la meilleure des solutions concurrentes comme référence pour évaluer le gain.

> [!INDICATION]
> Relier le résultat mécanique à la navigation fluviale. Le schéma du DTR2 donne un critère d'accès aux zones peu profondes.

#### Solution

Le couple de redressement traduit la capacité du voilier à s'opposer à l'inclinaison sous l'effet du vent. Avec l'hypothèse de même longueur, largeur et chargement du DTR8, on lit les valeurs simulées suivantes.

| Système de lestage | Couple de redressement (N·m) |
|---|---:|
| Quille fixe | 63 400 |
| Class 40 à quille fixe | 68 400 |
| Class 40 à quille fixe avec ballasts (50/50) | 74 700 |
| Bi-quille pendulaire | 82 800 |
| Quille pendulaire avec deux dérives sabres | 93 100 |
| TurboKeels® (15°) | 99 000 |
| TurboKeels® (23°) | 108 400 |

On prend pour référence le meilleur couple parmi les systèmes concurrents, soit 93 100 N·m avec la quille pendulaire et deux dérives sabres. On rapporte l'écart de couple à cette valeur pour obtenir le gain relatif.

$$
\text{gain relatif} = \frac{C_{r,\mathrm{TurboKeels}}-C_{r,\mathrm{ref}}}{C_{r,\mathrm{ref}}}
$$

**Les deux variantes TurboKeels® dominent le comparatif de redressement**, avec un gain d'environ 6,3 % pour la configuration (15°) et 16,4 % pour la configuration (23°). Elles contrent ainsi mieux le moment inclinant du vent. Le DTR2 illustre un tirant d'eau de 1,80 m avec TurboKeels®, contre 3,40 m avec une quille pendulaire équivalente. Cette réduction facilite la navigation dans les chenaux et ports peu profonds.

### Q10

> [!INDICATION]
> Préparer la réponse autour de trois besoins concrets du cargo-voile. Associer à chacun un choix technique et un résultat de l'étude qui permet de le justifier.

> [!INDICATION]
> Suivre une opération de transport, du chargement aux manœuvres portuaires en passant par l'avancement à la voile. Citer des effets environnementaux qui découlent des solutions mises en œuvre.

#### Solution

**L'innovation concerne la structure et la stabilité.** La coque Strongall® libère du volume et, à résistance comparable, est annoncée environ 30 % plus légère qu'une coque en acier. Le lest transférable TurboKeels® déplace le centre de gravité entre les deux quilles et améliore le redressement. Les deux variantes étudiées obtiennent les meilleurs couples de redressement du DTR8. Le tirant d'eau réduit annoncé dans le DTR2 répond aux besoins d'accès en eau peu profonde. Le DTR5 prévoit aussi le repli des voiles pour les passages à hauteur limitée.

**Les résultats donnent des repères de performance pour le fret.** Au chargement de 350 tonnes, le bateau déplace 500 m³ d'eau dans les conditions du sujet. La coupe simplifiée donne une flottaison à environ 1,67 m au-dessus du fond de coque et valide le critère de 1,80 m. Le moteur de secours et de manœuvre complète la voile. Sa puissance de 2,5 kW est proche du besoin calculé à 2,5 m/s en eau calme. La pompe de transfert peut être présélectionnée sur le débit de 13,8 m³/h et l'alimentation triphasée.

**La navigation à la voile réduit le besoin de carburant en usage.** L'exploitation à 11 nœuds envisagée dans le dossier va dans le même sens. Le groupe électrogène alimenté en biocarburant sert à la propulsion d'appoint et les liaisons fluviales et côtières permettent de substituer la voie d'eau à certains trajets routiers. Ces arguments concernent l'exploitation du 2WS. Pour chiffrer le gain environnemental sur l'ensemble du cycle de vie, il faudrait aussi connaître les impacts de la construction, les consommations réelles, l'entretien et la fin de vie.

## Bilan

- **Lire un diagramme pluritechnologique.** Suivre séparément la mesure, l'ordre de commande et l'énergie de propulsion. Nommer chaque équipement entre la source et l'effet utile.
- **Dimensionner une propulsion à vitesse établie.** Équilibrer les forces longitudinales, passer de la poussée à la fréquence de rotation puis au couple, convertir les tours par minute et comparer des puissances exprimées dans les mêmes unités.
- **Vérifier flottabilité et stabilité.** Utiliser le poids de l'eau déplacée pour obtenir le volume immergé, puis la forme de la section pour obtenir la hauteur de flottaison. Comparer ensuite le redressement à l'aide des couples simulés.
- **Préparer la conclusion orale.** Rattacher chaque résultat à l'exigence correspondante et préciser les conditions de validité représentées dans le dossier, notamment l'eau calme, la forme de coque simplifiée et les données de catalogue.
