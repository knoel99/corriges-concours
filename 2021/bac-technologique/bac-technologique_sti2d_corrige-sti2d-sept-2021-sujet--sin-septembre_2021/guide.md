# Bac technologique STI2D — Corrigé — STI2D sept-2021-sujet -SIN (septembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/bac-technologique/bac-technologique_sti2d_corrige-sti2d-sept-2021-sujet--sin-septembre_2021/guide.md) |

## Présentation du sujet

Une chaudière à granulés peut-elle remplacer une chaudière au fioul tout en réduisant les émissions et en assurant le même confort ? Pour répondre, on suit le combustible depuis le silo jusqu’à la chambre de combustion. On s’intéresse ensuite à ce que l’on peut déduire de la pesée du stock.

L’épreuve dure **4 h**. Les deux parties sont indépendantes et se rédigent sur des copies séparées. La répartition conseillée est de **2 h 30 pour les 12 points de la partie commune** et de **1 h 30 pour les 8 points de la spécialité SIN**. Les documents réponses sont à rendre avec les copies.

| Étape | Travail à effectuer | Documents utiles |
|---|---|---|
| Parties 1 et 2 | Comparer les émissions de gaz à effet de serre et de PM10 | DT1, deux feuillets |
| Partie 3 | Passer de la consommation de fioul au volume du silo, puis à la production nationale | DT2 à DT6 |
| Partie 4 | Déterminer la puissance, doser les granulés et régler l’air | DT3, DT4, DT7 à DT9, DR1 et DR2 |
| Partie A | Vérifier si deux pesées successives seront différentes | DTS1 à DTS4 et DRS1 |
| B **ou** C | B suit une valeur jusqu’au serveur. C décode un échange entre cartes. | DRS2 et DTS5, DTS7, DTS8 pour B. DRS3 pour C. |
| Parties D et E | Consulter le stock, interpréter les écarts et chiffrer l’archivage | DTS5, DTS6 et DRS4 à DRS6 |

Le sujet est long. Les lectures directes en Q1.1, Q1.2, Q3.1 et QA.5 permettent d’avancer vite. Réserver du temps aux changements d’unités en partie 4 et à la résolution de la chaîne de pesage en A. En spécialité, traiter **A, D et E** ainsi qu’**une seule** des parties B et C. Les deux options figurent dans le corrigé.

Pour s’entraîner, essayer d’abord de répondre avec le document technique. En cas de blocage, lire une indication, reprendre le calcul, puis comparer les unités et la conclusion à la solution.

## Partie commune — Chaudière à granulés

Les calculs changent plusieurs fois d’échelle. On passe des émissions nationales aux émissions franciliennes, puis de la consommation d’une maison sur un hiver au fonctionnement de la chaudière pendant quelques secondes. Préciser à chaque étape le périmètre du résultat.

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

**Rappel de cours — Énergie utile et facteur d’émission.** Le MWh utile mesure la chaleur effectivement livrée pour le chauffage. Un facteur d’émission indique la masse de gaz à effet de serre, exprimée en équivalent CO₂, imputable à cette quantité de chaleur. Le DT1 compte aussi les opérations nécessaires pour préparer et transporter le combustible.

### Q1.1
> [!INDICATION]
> Sur le premier feuillet du DT1, choisir le graphique dont l’axe porte une unité de masse par unité d’énergie. Repérer la barre la plus longue.

#### Solution

D’après le DT1, **le fioul** a le facteur d’émission le plus élevé, avec **466 kg équivalent CO₂ par MWh utile** de chaleur.

### Q1.2
> [!INDICATION]
> Dans le DT1, chercher le tableau qui décrit l’équipement des foyers. Comparer les parts en pourcentage.

#### Solution

**L’électricité** arrive en tête avec **35,1 %** des foyers, devant le gaz (28,6 %).

> [!PIEGE]
> Un appareil très répandu peut émettre peu par MWh. Le classement par taux d’équipement et le classement par facteur d’émission répondent à deux questions différentes.

### Q1.3
> [!INDICATION]
> Quelle contribution attribuer à une source d’énergie si l’on connaît à la fois sa fréquence d’utilisation et les émissions par MWh ? Examiner l’exemple du gaz dans le tableau.

> [!INDICATION]
> Pour chaque colonne, diviser le pourcentage par 100 avant de le multiplier par la valeur lue sur le diagramme. Comparer les quatre produits.

#### Solution

Pour chaque énergie, on multiplie la proportion de foyers qui l’utilisent par son facteur d’émission. Les contributions sont exprimées en kg équivalent CO₂ par MWh utile.

| Grandeur | Gaz | Électricité | Fioul | Bois moyen |
|---|---:|---:|---:|---:|
| Part des foyers | 28,6 % | 35,1 % | 15,4 % | 17,3 % |
| Facteur d’émission | 222 | 180 | 466 | 37 |
| Calcul | $0{,}286\times222$ | $0{,}351\times180$ | $0{,}154\times466$ | $0{,}173\times37$ |
| Contribution | **63,5** | **63,2** | **71,8** | **6,4** |

Malgré une part de 15,4 % des foyers, **le fioul contribue le plus aux émissions** des quatre énergies étudiées.

Par exemple, avec 15,4 % des foyers chauffés au fioul, on attribue au fioul la fraction 0,154 du MWh utile moyen dans le modèle du tableau. Le produit vaut 71,764 avant arrondi. Le gaz équipe davantage de foyers, mais son facteur d’émission est moins de la moitié de celui du fioul.

> [!METHODE]
> Pour pondérer des facteurs d’émission, on utiliserait idéalement la part de chaque énergie dans la chaleur utile totale. Le tableau utilise la part des foyers comme approximation, ce qui revient à supposer des besoins moyens identiques.

### Q1.4
> [!INDICATION]
> Former un premier bilan en additionnant les contributions déjà pondérées. Dans le deuxième bilan, donner tout le poids à la filière bois.

> [!INDICATION]
> Calculer d’abord l’économie en kg équivalent CO₂ par MWh utile. Pour l’exprimer en pourcentage, choisir comme dénominateur les émissions avant changement.

#### Solution

Avec les quatre contributions arrondies de Q1.3, le bilan de départ vaut, en kg équivalent CO₂ par MWh utile,

$$
\begin{aligned}
e_{\mathrm{actuel}} &= 63{,}5+63{,}2+71{,}8+6{,}4 \\
&= 204{,}9.
\end{aligned}
$$

Pour un chauffage intégralement au bois, le DT1 donne une moyenne de 37 dans la même unité. Le gain par MWh utile est donc

$$
\begin{aligned}
g &= e_{\mathrm{actuel}}-e_{\mathrm{bois}} \\
&= 204{,}9-37 \\
&= 167{,}9\ \text{kg éq. CO}_2/\text{MWh utile}.
\end{aligned}
$$

$$
\frac{g}{e_{\mathrm{actuel}}}\times100 \approx 81{,}9\,\%.
$$

**Le remplacement du fioul par le bois est favorable sur ce critère.** Le scénario tout bois réduit les émissions d’environ **82 %** dans ce calcul simplifié. Les rubriques « autres » et « GPL bouteilles » du DT1 n’entrent pas dans le tableau.

> [!PIEGE]
> Le bois figure déjà dans la situation initiale. Dans la situation finale, le facteur 37 s’applique à toute la chaleur. Garder aussi la contribution de 6,4 ferait compter deux fois une partie du bois.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

**Rappel de cours — Pourcentages successifs.** Si un secteur représente une fraction $a$ du total et qu’une activité représente une fraction $b$ de ce secteur, la part de l’activité dans le total est $a\times b$. Dans cette partie, le total désigne les émissions de PM10 de toute l’Île-de-France en 2010.

### Q2.1
> [!INDICATION]
> Dans le DT1, relever une propriété physique des PM10, puis repérer ce qu’elles peuvent transporter et les risques associés.

#### Solution

Les PM10 pénètrent dans les voies respiratoires en raison de leur faible diamètre, inférieur à 10 µm. Elles peuvent transporter des métaux lourds et des hydrocarbures cancérogènes. Le DT1 indique des risques accrus **d’accidents cardiaques et vasculaires cérébraux, de cancers du poumon et des sinus de la face**.

### Q2.2
> [!INDICATION]
> Sur 100 unités de PM10 émises dans la région, combien sont dues au secteur résidentiel ? Appliquer la proportion liée au bois à ce sous-ensemble.

> [!INDICATION]
> Comparer ensuite la part obtenue à celle du trafic routier lue directement sur le diagramme.

#### Solution

En Île-de-France en 2010, le résidentiel représente 29 % des émissions totales de PM10. La combustion de bois en représente 80 % dans ce secteur.

$$
\begin{aligned}
p_{\mathrm{bois}} &= p_{\text{résidentiel}}\times 0{,}80 \\
&= 0{,}29\times 0{,}80 \\
&= 23{,}2\,\%.
\end{aligned}
$$

**La combustion du bois par les ménages représente 23,2 % du total régional**, soit 1,8 point de moins que le trafic routier (25 %). Les deux contributions sont du même ordre de grandeur.

> [!METHODE]
> Représenter les 100 unités d’émissions par une bande. Sur la portion de 29 unités réservée au résidentiel, en colorier quatre cinquièmes. La portion coloriée peut alors être comparée directement aux 25 unités du trafic routier.

### Q2.3
> [!INDICATION]
> Le pourcentage attribué aux cheminées ouvertes porte seulement sur le chauffage au bois. Repartir du résultat de Q2.2.

#### Solution

Les foyers ouverts produisent la moitié des émissions domestiques dues au bois.

$$
\begin{aligned}
p_{\mathrm{ouvert}} &= p_{\mathrm{bois}}\times 0{,}50 \\
&= 23{,}2\,\%\times 0{,}50 \\
&= \boxed{11{,}6\,\%}.
\end{aligned}
$$

Cette part se rapporte à l’ensemble des émissions régionales de PM10.

### Q2.4
> [!INDICATION]
> Séparer les émissions qui changent lors du remplacement de toutes celles qui restent identiques.

> [!INDICATION]
> Sur une base initiale de 100, retirer les émissions des anciens appareils puis ajouter celles des nouveaux.

#### Solution

À service de chauffage égal, le passage aux granulés divise par huit les émissions des appareils remplacés. Rapportées au total initial des émissions de PM10, elles représentent désormais

$$
\begin{aligned}
p_{\mathrm{remplacement}} &= \frac{p_{\mathrm{ouvert}}}{8} \\
&= 1{,}45\,\%.
\end{aligned}
$$

La contribution des appareils concernés baisse donc de **10,15 points** sur cette base. Si les autres sources restent inchangées, les émissions régionales passent de 100 à **89,85 unités**, soit **10,15 % de PM10 en moins**. Le chauffage aux granulés réduit donc sensiblement les rejets des anciens foyers ouverts.

Les appareils remplacés émettent initialement 11,6 unités et les autres sources 88,4 unités. Le nouveau total se reconstitue par addition.

$$
\begin{aligned}
M_{\text{après}} &= 88{,}4+\frac{11{,}6}{8} \\
&= 89{,}85.
\end{aligned}
$$

> [!PIEGE]
> Toujours préciser le total de référence. Les 1,45 unités représentent 1,45 % des émissions initiales. Si l’on demande leur part dans les émissions restantes, il faut diviser 1,45 par 89,85, ce qui donne environ 1,61 %.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

**Rappel de cours — Énergie et rendement.** Le pouvoir calorifique inférieur (PCI) mesure l’énergie dégagée par unité de produit. Le rendement est la fraction de cette énergie transmise au circuit de chauffage. Pour un combustible vendu à la masse,

$$
E_{\mathrm{utile}}=\eta\,m\,\mathrm{PCI}.
$$

Si le PCI est exprimé par litre, le volume en litres remplace la masse. Pour comparer deux chaudières qui chauffent la même maison, on impose le même besoin de chaleur utile.

### Q3.1
> [!INDICATION]
> Dans le DT2, lire les lignes entières. Le nombre de kilowattheures ne prend son sens qu’avec l’unité d’achat du combustible.

#### Solution

Le DT2 donne les pouvoirs calorifiques inférieurs suivants.

| Combustible | Unité de produit | Énergie libérée |
|---|---|---:|
| Fioul domestique | 1 litre | **9,97 kWh** |
| Granulés de bois | 1 tonne | **4 600 kWh** |

Un kilogramme de granulés fournit ainsi 4,6 kWh avant prise en compte du rendement.

### Q3.2
> [!INDICATION]
> Calculer l’énergie contenue dans le volume annuel de fioul. Quelle fraction atteint ensuite l’eau du chauffage ?

#### Solution

La chaleur utile annuelle est le produit de l’énergie du combustible par le rendement de l’ancienne chaudière.

$$
\begin{aligned}
E_T &= \eta_f V_f\,\mathrm{PCI}_f \\
&= 0{,}75\times1\,380\times9{,}97 \\
&= \boxed{10\,318{,}95\ \mathrm{kWh}}.
\end{aligned}
$$

On peut contrôler l’ordre de grandeur du résultat avant de poursuivre. Les 1 380 L de fioul contiennent 13 758,6 kWh. L’énergie utile en représente les trois quarts, le dernier quart correspondant aux pertes de l’ancienne chaudière.

### Q3.3
> [!INDICATION]
> Le DT3 donne deux rendements. Choisir celui qui correspond au régime demandé.

> [!INDICATION]
> Commencer par calculer la chaleur utile obtenue avec un kilogramme de granulés. Combien de fois cette énergie est-elle nécessaire sur l’hiver ?

#### Solution

La chaudière Euroclima 32 a un rendement à charge partielle de **91 %** (DT3). Pour produire la même chaleur utile avec un PCI de 4,6 kWh par kilogramme,

$$
\begin{aligned}
m_G &= \frac{E_T}{\eta_G\,\mathrm{PCI}_G} \\
&= \frac{10\,318{,}95}{0{,}91\times4{,}6} \\
&\approx \boxed{2\,465\ \mathrm{kg}}.
\end{aligned}
$$

> [!METHODE]
> Un kilogramme de granulés apporte ici $0{,}91\times4{,}6$ kWh utiles, soit 4,186 kWh. En multipliant à nouveau cette valeur par 2 465 kg, on retrouve à l’arrondi près la demande de la maison. Ce contrôle permet de repérer une inversion du rendement.

### Q3.4
> [!INDICATION]
> La masse volumique indique combien de kilogrammes occupent un mètre cube. En déduire le volume, puis contrôler séparément les deux limites de la fiche du silo.

#### Solution

La masse volumique en vrac vaut 600 kg par mètre cube (DT4).

$$
\begin{aligned}
V_G &= \frac{m_G}{\rho_G} \\
&\approx \frac{2\,465}{600} \\
&\approx \boxed{4{,}11\ \mathrm{m^3}}.
\end{aligned}
$$

Le silo ECO200P du DT5 offre, suivant son réglage, de 3,2 à 4,6 m³ et de 2,1 à 3,1 t. **Il convient dans une configuration offrant au moins 4,11 m³ et permettant de stocker 2,47 t.** Le réglage minimal serait insuffisant.

Le réglage minimal ne permettrait de placer que $3{,}2\times600$ kg, soit 1 920 kg à la masse volumique du DT4 ; la fiche DT5 indique 2,1 t pour ce même réglage. Au volume maximal, on pourrait placer $4{,}6\times600$ kg, soit 2 760 kg. Cette dernière masse couvre le besoin saisonnier et reste sous les 3,1 t de tonnage indiqués par la fiche DT5.

### Q3.5
> [!INDICATION]
> Sur le DT6, suivre les flèches qui identifient les deux courbes à la dernière graduation. Vérifier le multiplicateur de l’axe vertical.

> [!INDICATION]
> Écrire le bilan des quantités disponibles en France en ajoutant ce qui entre sur le territoire et en retirant ce qui en sort.

#### Solution

À l’abscisse 2019, les deux courbes supérieures du DT6 donnent environ **1 800 000 t consommées** et **1 650 000 t produites** en France. L’écart est d’environ **150 000 t**. Les importations dépassent les exportations et compensent ce déficit, aux variations de stocks près.

Le repère « K » sur l’axe vertical signifie mille tonnes. La lecture est graphique. On peut retenir une plage de 1,75 à 1,85 million de tonnes pour la consommation et de 1,60 à 1,70 million pour la production.

> [!METHODE]
> À stock constant, la quantité consommée est la production augmentée des importations et diminuée des exportations. Le signe de l’écart entre les deux courbes principales doit donc être cohérent avec la position relative des courbes d’importation et d’exportation.

### Q3.6
> [!INDICATION]
> Choisir sur le graphique la quantité qui aurait été disponible sans apport étranger. Exprimer les deux masses dans la même unité.

#### Solution

Avec une consommation moyenne de 2,5 t par foyer et par an, la production française de 2019 aurait permis de chauffer

$$
\begin{aligned}
N &= \frac{M_{\mathrm{produite}}}{m_{\mathrm{foyer}}} \\
&\approx \frac{1\,650\,000}{2{,}5} \\
&\approx \boxed{660\,000\ \text{foyers}}.
\end{aligned}
$$

> [!PIEGE]
> Diviser la consommation française par 2,5 inclurait les granulés importés. La question demande combien de foyers la production nationale seule pourrait alimenter.

### Q3.7
> [!INDICATION]
> Comparer les granulés successivement au fioul et aux foyers ouverts. Quel indicateur change entre ces deux comparaisons ?

> [!INDICATION]
> Distinguer ce qui est établi pour une maison de ce qui resterait à vérifier pour équiper de très nombreux foyers. Examiner l’environnement, le coût et l’accès à l’équipement.

#### Solution

**Le chauffage aux granulés présente un intérêt environnemental, mais sa généralisation dépend des ressources et des conditions d’équipement.** Il valorise les résidus de l’industrie du bois, réduit les émissions de gaz à effet de serre par rapport au fioul et limite les PM10 par rapport aux foyers ouverts. La combustion émet encore des particules. Malgré sa progression, la production nationale de granulés était inférieure à la demande en 2019.

Il faut vérifier la capacité des forêts à se renouveler, les émissions du transport et de la fabrication, puis comparer le coût du silo, de la chaudière, de l’entretien et du combustible aux économies réalisables. L’accès des ménages modestes à l’équipement et les emplois locaux de la filière sont aussi à étudier.

> [!METHODE]
> Pour argumenter une généralisation, associer une donnée à chaque conclusion. Le gain calculé en Q1.4 porte sur la moyenne du bois, la baisse des PM10 en Q2.4 concerne le remplacement des foyers ouverts et le déficit en Q3.5 concerne la filière française en 2019. Ces résultats n’ont pas tous le même champ d’application.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

La puissance demandée dépend de la température de départ du circuit d’eau. La vis de dosage règle l’apport de combustible par intermittence. Le ventilateur fait varier l’apport d’air.

**Rappel de cours — Élever une température.** Pour une masse $m$ de capacité thermique massique $C$, la chaleur reçue pendant une élévation de température $\Delta\theta$ vaut $mC\Delta\theta$. Un watt correspond à un transfert d’un joule par seconde. La durée de chauffe et la durée d’alimentation du moteur interviennent dans des calculs différents.

### Q4.1
> [!INDICATION]
> Pour chaque trait du DR1, nommer ce qui circule effectivement entre les deux blocs. Distinguer la grandeur mesurée, le matériau déplacé et l’énergie transférée.

> [!INDICATION]
> Partir de la consigne et des sondes pour les températures. Suivre ensuite un granulé jusqu’au foyer, puis repérer la liaison qui chauffe l’échangeur.

#### Solution

Sur le diagramme de blocs internes DR1, les traits à repasser sont les suivants.

| Couleur demandée | Flux | Liaisons à repasser |
|---|---|---|
| Bleu | Information de température | Consigne → tableau de commande. Sonde extérieure → carte de gestion du chauffage. Départ d’eau → sonde de départ → carte de gestion du chauffage. |
| Vert | Matière | Entrée des granulés → silo journalier → vis de dosage → vis anti-retour de flammes → chambre de combustion. |
| Orange ou jaune (rouge dans l'énoncé complet, p. 7/36) | Énergie | Chambre de combustion → échangeur de chaleur, sur la liaison « Chaleur ». |

Les ordres de rotation des vis sont des informations de commande. Le flux de chaleur suit une liaison distincte de celle des fumées chaudes.

> [!METHODE]
> Partir de ce que transporte la liaison. Une vis reçoit un ordre de rotation et déplace des granulés. Pour le trajet de matière, il faut suivre les granulés en entrée et en sortie de la vis. Pour le trajet de température, il faut suivre la mesure jusqu’à la carte qui l’utilise.

### Q4.2
> [!INDICATION]
> À 5 h, le programme change de consigne. Quelle courbe de température intérieure faut-il suivre pour retrouver le confort ?

> [!INDICATION]
> Partir de la température extérieure sur l’axe horizontal du DT7. Monter jusqu’à la courbe choisie, puis reporter l’intersection sur l’axe vertical.

#### Solution

Après 5 h, la consigne de confort passe à 20 °C. Sur le DT7, on trace la verticale à 7 °C extérieurs jusqu’à la courbe de consigne 20 °C. L’ordonnée se lit entre 42 et 43 °C. On retient **43 °C au départ du chauffage** par arrondi à l’entier supérieur. Une lecture à 42 °C est également admise.

> [!PIEGE]
> Juste avant 5 h, l’ambiance intérieure est à 16 °C et l’eau de départ à 36 °C. Ces deux valeurs décrivent le régime réduit. Après 5 h, le point de fonctionnement est fixé par la nouvelle consigne et la température extérieure.

### Q4.3
> [!INDICATION]
> Chercher dans le DT3 la contenance en eau de la chaudière. Convertir le volume en mètres cubes avant d’utiliser la masse volumique.

> [!INDICATION]
> Quelle est la température de l’eau qui revient des radiateurs ? C’est elle qui fixe le départ du calcul de l’élévation de température.

#### Solution

Les 90 L d’eau du DT3 occupent 0,090 m³. Avec une masse volumique de 1 000 kg par mètre cube, leur masse est de 90 kg. Pour un retour à 23 °C,

$$
\begin{aligned}
Q_E &= m_{\mathrm{eau}} C\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}}) \\
&= 90\times4\,185\times(43-23) \\
&= \boxed{7\,533\,000\ \mathrm{J}}.
\end{aligned}
$$

Avec un départ à 42 °C, l’écart est de 19 °C et la chaleur nécessaire vaut **7 156 350 J**.

**Vérification de l’unité.** La capacité thermique massique vaut 4 185 joules par kilogramme et par degré Celsius. Pour chaque degré gagné par les 90 kg d’eau, la chaudière doit fournir 376 650 J. C’est précisément la différence entre les deux résultats admis.

### Q4.4
> [!INDICATION]
> La question porte sur une puissance en watts. Combien de secondes l’eau met-elle à recevoir l’énergie de Q4.3 ?

#### Solution

La montée en température dure 600 s. La puissance thermique moyenne à fournir à l’eau est

$$
\begin{aligned}
P_c &= \frac{Q_E}{\Delta t} \\
&= \frac{7\,533\,000}{600} \\
&= \boxed{12\,555\ \mathrm{W}}.
\end{aligned}
$$

Il faut donc **environ 12,6 kW** pour 43 °C. Pour 42 °C, on obtient environ **11 927 W**, soit 11,9 kW.

Les puissances calculées sont comprises entre les deux points de fonctionnement indiqués dans le DT3, 9 kW à charge partielle et 32 kW à puissance nominale. Elles sont donc cohérentes avec l’ordre de grandeur de la chaudière étudiée.

> [!PIEGE]
> Diviser les joules par 10 donnerait une énergie par minute. Pour trouver des watts, le temps doit être en secondes.

### Q4.5
> [!INDICATION]
> Écrire séparément les facteurs de conversion du kilogramme en grammes et du mètre cube en millimètres cubes.

> [!INDICATION]
> Multiplier la masse volumique convertie par le volume utile d’un tour de vis indiqué dans le DT4.

#### Solution

Un kilogramme contient $10^3$ g et un mètre cube contient $10^9$ mm³. La masse volumique des granulés s’écrit donc

$$
\begin{aligned}
\rho_G &= \frac{600\times10^3}{10^9}\ \mathrm{g\,mm^{-3}} \\
&= \boxed{6{,}0\times10^{-4}\ \mathrm{g\,mm^{-3}}}.
\end{aligned}
$$

Pour un volume utile de 125 000 mm³ par tour (DT4),

$$
\begin{aligned}
m_{\mathrm{tour}} &= \rho_G V_{\mathrm{tour}} \\
&= 6{,}0\times10^{-4}\times125\,000 \\
&= \boxed{75\ \mathrm{g}}.
\end{aligned}
$$

> [!METHODE]
> Vérifier la conversion dans une unité intermédiaire. Une masse volumique de 600 kg/m³ correspond à 0,6 g/cm³. Le volume d’un tour est de 125 cm³. Leur produit donne bien la même masse en grammes.

### Q4.6
> [!INDICATION]
> Le DT8 donne une vitesse en tours par minute. Exprimer la durée d’un cycle dans la même unité de temps.

#### Solution

La vitesse de sortie du motoréducteur est de 3 tours par minute (DT8). Pendant un cycle d’alimentation de 20 s, le nombre de tours effectués est

$$
\begin{aligned}
N_{\mathrm{tour}} &= n\,t_{\mathrm{cycle}} \\
&= 3\times\frac{20}{60} \\
&= \boxed{1\ \text{tour par cycle}}.
\end{aligned}
$$

### Q4.7
> [!INDICATION]
> Le débit moyen s’applique à toute la durée de chauffe. Déterminer la masse visée, puis l’apport d’un seul cycle moteur.

> [!INDICATION]
> Comparer ce que fournissent les deux nombres entiers de cycles qui encadrent le quotient obtenu.

#### Solution

À 0,7 g par seconde en moyenne pendant 10 min, la masse nécessaire est

$$
\begin{aligned}
m &= \dot m\,\Delta t \\
&= 0{,}7\times600 \\
&= \boxed{420\ \mathrm{g}}.
\end{aligned}
$$

La vis délivre au maximum 75 g par cycle. Le nombre théorique de cycles à pleine charge vaut

$$
\begin{aligned}
N_{\mathrm{th}} &= \frac{m}{m_{\mathrm{cycle}}} \\
&= \frac{420}{75} \\
&= 5{,}6.
\end{aligned}
$$

**On commande six cycles entiers** en 10 min. Cinq cycles fourniraient au plus 375 g. Six cycles pleins délivrent 450 g, soit 30 g de plus que la cible.

La vis fonctionne par intermittence. Lorsqu’elle tourne à pleine charge, elle transporte 75 g en 20 s, soit 3,75 g/s. Le débit moyen de 0,7 g/s tient compte des temps d’arrêt.

> [!PIEGE]
> Six cycles entiers de 20 s occupent 120 s sur les 600 s de chauffe. Avec des doses pleines, le débit moyen effectif serait de 0,75 g/s. Le résultat entier couvre le besoin en arrondissant par excès. Il ne permet pas d’obtenir exactement 420 g avec des doses fixes de 75 g.

### Q4.8
> [!INDICATION]
> À l’abscisse de référence du DT9, lire le rapport des deux masses. Laquelle se trouve au numérateur ?

> [!INDICATION]
> Raisonner sur un seul cycle plein. Dans quelle unité doit-on exprimer la masse d’air pour obtenir un volume en mètres cubes avec la masse volumique fournie ?

#### Solution

Pour $\lambda_{\text{réf}}=1{,}3$, on lit sur le DT9 un rapport massique air/granulés **voisin de 7,8**. Pour un cycle apportant 75 g de granulés,

$$
\begin{aligned}
m_{\mathrm{air}} &= \frac{A}{G}\,m_{\mathrm{cycle}} \\
&\approx 7{,}8\times75 \\
&\approx \boxed{585\ \mathrm{g}}.
\end{aligned}
$$

Avec la masse volumique de l’air exprimée en kg par mètre cube,

$$
\begin{aligned}
V_{\mathrm{air}} &= \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}} \\
&\approx \frac{0{,}585}{1{,}204} \\
&\approx \boxed{0{,}486\ \mathrm{m^3}}.
\end{aligned}
$$

**Rappel de cours — Rapport massique.** Le rapport $A/G$ est sans unité lorsque les deux masses sont exprimées dans la même unité. Ici, 1 g de granulés demande environ 7,8 g d’air. La lecture sur le DT9 peut varier de 7,4 à 8. Le volume se déduit ensuite en divisant une masse en kilogrammes par une masse volumique en kg/m³.

### Q4.9
> [!INDICATION]
> Quel temps a-t-on pour faire entrer le volume calculé en Q4.8 ? Ramener le débit à une heure avant de le comparer au DT3.

#### Solution

Le volume précédent doit entrer pendant les 20 s du cycle. Le débit horaire correspondant est

$$
\begin{aligned}
D_{\mathrm{air}} &= \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}} \\
&\approx \frac{0{,}486}{20/3\,600} \\
&\approx \boxed{87{,}5\ \mathrm{m^3\,h^{-1}}}.
\end{aligned}
$$

Dans le modèle, le volume extrait est égal au volume d’air frais admis. Le maximum de 290 m³/h du DT3 dépasse le débit requis. **Le moto-ventilateur convient.**

> [!METHODE]
> Une heure contient 180 intervalles de 20 s. Le débit à assurer quand la vis fonctionne s’obtient aussi en multipliant le volume d’un cycle par 180. Cette conversion n’implique pas que le moteur tourne toute l’heure.

### Q4.10
> [!INDICATION]
> Dans le DT9, projeter les deux bords verticaux de la bande grisée sur l’axe des abscisses.

#### Solution

Les deux bords de la zone idéale du DT9 donnent **une limite basse de 1,2 et une limite haute de 1,4** pour le coefficient $\lambda$.

### Q4.11
> [!INDICATION]
> Sur le DR2, observer l’effet d’une augmentation de la consigne sur la vitesse du ventilateur. Relier l’extraction des fumées à l’entrée d’air.

> [!INDICATION]
> Le premier losange conduit à diminuer la consigne. Quel côté de la zone idéale impose cette correction ? Prévoir aussi le cas où aucune correction n’est nécessaire.

#### Solution

Le premier losange du DR2 teste **$\lambda>1{,}4$**. En cas d’excès d’air, il faut ralentir l’extraction. Si le premier test est faux, le second teste **$\lambda<1{,}2$**. Un manque d’air impose d’accélérer l’extraction pour augmenter l’admission d’air frais.

```text
Début
    Cv ← 512
    Attendre 10 s
    Tant que la chaudière est en marche
        Lire λ
        Si λ > 1,4 alors
            Cv ← Cv - 10
        Sinon si λ < 1,2 alors
            Cv ← Cv + 10
        Fin si
        Attendre 10 s
    Fin tant que
Fin
```

**La consigne reste inchangée dans la zone idéale, bornes comprises.**

Le DR2 montre que la vitesse augmente avec $C_v$. Plus le ventilateur extrait de fumées, plus l’air entre dans la chambre. Le débit d’air et le coefficient $\lambda$ augmentent alors. Chaque correction doit ramener la mesure vers la zone idéale.

| Lecture de $\lambda$ | Décision pour un seul passage avec $C_v$ initialement à 512 |
|---|---|
| 1,5 | Excès d’air, la consigne passe à 502. |
| 1,3 | Dans la zone, la consigne reste à 512. |
| 1,1 | Manque d’air, la consigne passe à 522. |

> [!METHODE]
> Pour vérifier un algorigramme de régulation, tester une valeur de part et d’autre de la zone et une valeur au milieu. Essayer aussi les deux bornes. Ici, ni 1,2 ni 1,4 ne doivent provoquer de correction.

## Partie spécifique — Systèmes d’information et numérique

Le silo saisonnier repose sur quatre capteurs. La carte Arduino acquiert leurs mesures et transmet la masse de granulés restante à un serveur local. La partie C étudie séparément les échanges entre les cartes de la chaudière.

## Partie A — Peut-on obtenir 6 mesures de consommation différentes par jour pour un débit moyen de 0,7 g/s ?

**Rappel de cours — Acquisition et résolution.** Un capteur transforme une grandeur physique en signal électrique. Un amplificateur change l’amplitude de ce signal. Le convertisseur analogique-numérique (CAN) associe un code entier à une plage de tensions. Une petite variation de tension peut donc rester invisible dans le code.

Il faut vérifier successivement que la charge maximale est supportée, que les tensions exploitent la plage des entrées et que la perte de masse en quatre heures produit une variation discernable.

### QA.1
> [!INDICATION]
> Suivre la déformation depuis le barreau jusqu’au fil très fin de la jauge. Quelle propriété électrique de ce fil varie quand on l’étire ?

#### Solution

Le poids appliqué déforme le barreau métallique du capteur. Les jauges collées au barreau s’allongent ou se compriment avec lui, ce qui fait varier leurs résistances électriques. Dans un pont de mesure alimenté à tension constante, ces variations déséquilibrent le pont. **La tension différentielle obtenue est proportionnelle à la charge** dans le domaine linéaire du capteur.

Dans le DTS2, deux jauges sont placées au-dessus du barreau et deux au-dessous. Lors d’une flexion, une face s’allonge pendant que l’autre se raccourcit. Un montage en pont permet de combiner ces variations de résistances de sens opposés. L’information mesurée est la différence de potentiel entre les deux sorties du capteur.

### QA.2
> [!INDICATION]
> Faire deux schémas de répartition des masses, l’un pour la structure vide, l’autre pour les granulés. Le nombre de pieds sollicités est-il le même ?

#### Solution

Chaque pied supporte un quart de la masse propre du silo. Dans le cas défavorable, les pieds 1 et 2 se partagent à eux seuls les 3 000 kg de granulés. Sur chacun de ces deux pieds,

$$
\begin{aligned}
C_{\mathrm{capteur}} &= \frac{m_{\mathrm{silo}}}{4}+\frac{m_{\text{granulés}}}{2} \\
&= \frac{240}{4}+\frac{3\,000}{2} \\
&= \boxed{1\,560\ \mathrm{kg}}.
\end{aligned}
$$

**Contrôle de la répartition.** Dans ce cas défavorable, chacun des deux autres pieds ne supporte que 60 kg. La somme des quatre indications doit restituer la masse totale du silo chargé.

$$
2\times1\,560+2\times60=3\,240\ \mathrm{kg}.
$$

### QA.3
> [!INDICATION]
> Raisonner sur le pied le plus chargé. Comparer la valeur obtenue en QA.2 aux calibres disponibles pour un seul capteur.

#### Solution

Un capteur de 1 000 kg serait surchargé sous chacun des deux pieds les plus sollicités. **2 000 kg est la première capacité proposée supérieure à 1 560 kg.** Un capteur de ce calibre sous chaque pied permet de recueillir les quatre réactions d’appui et de les additionner, même si la charge est mal répartie.

> [!PIEGE]
> Une moyenne de 810 kg par pied pourrait conduire à choisir le calibre 1 000 kg. Or les pieds 1 et 2 dépassent chacun ce calibre de 560 kg dans le cas défavorable.

### QA.4
> [!INDICATION]
> Pour chaque flèche du DRS1, identifier le composant qui la précède et celui qui la reçoit.

> [!INDICATION]
> À quel endroit le programme reçoit-il un nombre représentant la tension mesurée ?

#### Solution

Les quatre cadres du DRS1 se complètent dans le sens de circulation de l’information.

| Emplacement | Mention à inscrire |
|---|---|
| Action du silo et des granulés sur les capteurs | **Poids de l’ensemble** |
| Du capteur à l’amplificateur | **Tension analogique** |
| De l’amplificateur à l’entrée analogique de l’Arduino | **Tension analogique amplifiée** |
| Du convertisseur analogique-numérique (CAN) au programme | **Information numérique** |

Sur le dessin, les quatre voies sont parallèles. Par exemple, pour le pied 1, la tension différentielle du capteur entre dans l’amplificateur. La tension de sortie $U_{01}$ arrive sur l’entrée A1. Le CAN fournit ensuite le code $N_1$ au programme. Les trois autres voies se lisent de la même façon.

### QA.5
> [!INDICATION]
> Choisir d’abord le bon trait dans la légende du DTS3. Se placer ensuite à la capacité nominale sur l’axe des masses.

#### Solution

À l’abscisse 2 000 kg, la droite du DTS3 correspondant à une alimentation de 10 V donne la tension nominale différentielle

$$
\boxed{(V_{\mathrm{IN}+}-V_{\mathrm{IN}-})_{\mathrm{nom}}=20\ \mathrm{mV}}.
$$

> [!PIEGE]
> Les 1 560 kg servent à choisir le calibre. Le point nominal demandé ici se lit à l’extrémité de la caractéristique du capteur choisi, à 2 000 kg. La tension d’alimentation est exprimée en volts et la sortie en millivolts.

### QA.6
> [!INDICATION]
> Comparer la tension nominale obtenue en QA.5 à la plage de l’entrée analogique. Quelle fraction de cette plage serait utilisée en liaison directe ?

> [!INDICATION]
> Le gain est un rapport de tensions. Exprimer les deux tensions dans la même unité avant la division.

#### Solution

Le signal de 20 mV n’occupe que 0,4 % de la plage de 0 à 5 V du CAN. L’amplificateur adapte l’amplitude de chaque signal à cette plage. Pour obtenir 5 V à la charge nominale,

$$
\begin{aligned}
G &= \frac{U_{0,\mathrm{nom}}}{(V_{\mathrm{IN}+}-V_{\mathrm{IN}-})_{\mathrm{nom}}} \\
&= \frac{5}{20\times10^{-3}} \\
&= \boxed{250}.
\end{aligned}
$$

On peut vérifier le résultat à mi-échelle. Sous 10 V d’alimentation, le DTS3 donne 10 mV pour 1 000 kg. Multipliés par 250, ces 10 mV donnent 2,5 V, soit exactement la moitié de la plage de conversion.

### QA.7
> [!INDICATION]
> Déterminer le plus grand entier codable sur dix bits en partant du code zéro.

> [!INDICATION]
> Sur la droite du DTS4, la pleine échelle correspond à ce code maximal. Quelle variation de tension correspond à une augmentation d’une unité du code ?

#### Solution

Sur 10 bits, le code maximal est $2^{10}-1$, soit 1 023. La droite du DTS4 associe ce code à la pleine échelle de 5 V. La tension correspondant à un incrément de code vaut donc

$$
\begin{aligned}
q &= \frac{U_{\mathrm{PE}}}{2^n-1} \\
&= \frac{5}{1\,023}\ \mathrm{V} \\
&\approx \boxed{4{,}888\ \mathrm{mV}}.
\end{aligned}
$$

> [!METHODE]
> Dix bits permettent de former 1 024 codes, de 0 à 1 023. Entre le premier code et le dernier, on compte 1 023 écarts. C’est la convention de la droite fournie dans le DTS4. Elle explique le dénominateur utilisé ici.

### QA.8
> [!INDICATION]
> La relation entre masse et tension attend des volts. L’appliquer à la tension d’un seul pas du CAN.

> [!INDICATION]
> Pour le seuil retenu dans l’exercice, considérer un changement d’un pas sur chacune des quatre voies.

#### Solution

Avec le coefficient de 400 kg par volt, un incrément sur une voie représente

$$
\begin{aligned}
m_{\mathrm{mini}} &= 400\,q \\
&= 400\times\frac{5}{1\,023} \\
&\approx \boxed{1{,}955\ \mathrm{kg}}.
\end{aligned}
$$

En comptant un incrément sur chacune des quatre voies, le seuil dû à la conversion est

$$
\begin{aligned}
m_{4\mathrm{mini},\mathrm{CAN}} &= 4\,m_{\mathrm{mini}} \\
&\approx \boxed{7{,}82\ \mathrm{kg}}.
\end{aligned}
$$

> [!PIEGE]
> Un changement d’un seul code sur une seule voie fait déjà varier la somme numérique. Le seuil de 7,82 kg est l’estimation prudente de l’exercice pour une variation répartie sur les quatre pieds. Garder cette hypothèse pour la suite.

### QA.9
> [!INDICATION]
> Pour la chaîne complète, ajouter au seuil de conversion l’erreur de mesure de 1,36 kg introduite par les capteurs.

> [!INDICATION]
> Exprimer la masse en grammes pour utiliser le débit donné. Passer ensuite des secondes aux heures.

#### Solution

Pour la chaîne complète, on ajoute aux 7,82 kg de la conversion l’erreur de mesure de 1,36 kg indiquée pour les capteurs. On retient ainsi **9,18 kg**, soit 9 180 g. À débit constant,

$$
\begin{aligned}
t &= \frac{m_{4\mathrm{mini}}}{\dot m} \\
&= \frac{9\,180}{0{,}7}\ \mathrm{s} \\
&\approx 13\,114\ \mathrm{s} \\
&\approx \boxed{3{,}64\ \mathrm{h}}.
\end{aligned}
$$

Si l’on considère uniquement la conversion, il faut environ 3,10 h pour consommer les 7,82 kg de QA.8.

Une vérification directe consiste à passer le débit en kilogrammes par heure.

$$
\begin{aligned}
\dot m &= \frac{0{,}7\times3\,600}{1\,000}\ \mathrm{kg\,h^{-1}} \\
&= 2{,}52\ \mathrm{kg\,h^{-1}}.
\end{aligned}
$$

On retrouve environ 3,64 h en divisant 9,18 par 2,52. La partie décimale de l’heure se convertit en minutes par multiplication par 60, ce qui donne environ **3 h 39 min** pour la durée totale.

### QA.10
> [!INDICATION]
> Comparer le temps trouvé en QA.9 à l’intervalle entre deux relevés régulièrement espacés dans la journée.

> [!INDICATION]
> Comparer, en kilogrammes, les contributions de la conversion et du pesage. Reste-t-il de la marge pour augmenter le gain à pleine charge ?

#### Solution

Six mesures régulièrement espacées sur 24 h imposent un intervalle de 4 h. En 4 h, la consommation atteint $0{,}7\times4\times3\,600$ g, soit **10,08 kg**. Elle dépasse le seuil de 9,18 kg. **Les six relevés peuvent donc être distincts** au débit moyen retenu.

On améliore en priorité **la résolution des CAN**. Leur contribution de 7,82 kg domine l’erreur des capteurs de 1,36 kg et les amplificateurs exploitent déjà toute la plage disponible. Sur 12 bits, la contribution des quatre CAN deviendrait

$$
m_{4\mathrm{mini},\mathrm{CAN\,12}}=\frac{4\times400\times5}{2^{12}-1}\ \mathrm{kg}.
$$

On obtiendrait environ **1,95 kg** pour la conversion, soit 3,31 kg en incluant les capteurs et environ **1,31 h** entre deux valeurs discernables.

**Contrôle de la marge.** En quatre heures, la perte de masse prévue excède le seuil de 0,90 kg. Pour connaître le débit moyen minimal permettant cette distinction dans le modèle, on peut inverser le calcul.

$$
\begin{aligned}
\dot m_{\mathrm{lim}} &= \frac{m_{4\mathrm{mini}}}{t_{\text{relevé}}} \\
&= \frac{9\,180}{4\times3\,600}\ \mathrm{g\,s^{-1}} \\
&\approx 0{,}638\ \mathrm{g\,s^{-1}}.
\end{aligned}
$$

La carte peut toujours enregistrer une valeur toutes les quatre heures. À faible consommation, deux valeurs successives pourraient toutefois être identiques.

## Partie B — Choix 1 — Comment vérifier la bonne réception de la valeur de la masse de granulés par le serveur ?

Le stock passe par trois représentations. Le programme manipule d’abord des codes de conversion, puis une masse en kilogrammes. Il transmet finalement la valeur sous forme de caractères. On peut ainsi contrôler la cohérence de la mesure jusqu’à la réponse du serveur.

### QB.1
> [!INDICATION]
> À la sortie de la boucle, dans quelle unité est exprimée la variable `somme` ? Dans quelle unité est exprimée la tare ?

> [!INDICATION]
> Repérer le coefficient qui donne des kilogrammes à partir d’un code. Quelle fraction du poids de la structure chaque capteur prend-il en compte ?

#### Solution

La boucle a additionné les quatre codes dans `somme`. On convertit cette somme en kilogrammes, puis on retire une seule fois la masse du silo vide. La ligne 17 du DRS2 est

```text
masseGranulesFloat ← somme * NversM - tare
```

> [!METHODE]
> Lire les types et les unités dans les déclarations du DRS2. `somme` contient des pas de conversion et `NversM` exprime une masse par pas. Le produit donne une masse brute en kilogrammes. On peut alors lui soustraire la tare, exprimée elle aussi en kilogrammes.

### QB.2
> [!INDICATION]
> Exécuter la boucle avec les quatre codes fournis. Utiliser la constante inscrite à la ligne 8 et attendre la ligne 18 pour passer à l’entier.

#### Solution

Les codes des quatre voies donnent

$$
\begin{aligned}
S &= 307+276+317+245 \\
&= 1\,145.
\end{aligned}
$$

Avec la constante de conversion fixée par le programme et la tare de 240 kg,

$$
\begin{aligned}
m_{\mathrm{nette}} &= S\times1{,}955-240 \\
&= 1\,998{,}475\ \mathrm{kg}.
\end{aligned}
$$

La fonction `INT` garde la partie entière. **`masseGranulesInt` vaut 1 998 kg.**

On peut suivre les quatre passages dans la boucle du DRS2.

| Indice `i` | Entrée | Valeur lue | `somme` après addition |
|---|---|---:|---:|
| 0 | A1 | 307 | 307 |
| 1 | A2 | 276 | 583 |
| 2 | A3 | 317 | 900 |
| 3 | A4 | 245 | 1 145 |

La masse brute, structure comprise, vaut 2 238,475 kg. Pour reproduire le programme, la valeur 1,955 inscrite dans `NversM` est celle à utiliser.

### QB.3
> [!INDICATION]
> Dans le DTS7, suivre les octets encadrés, y compris au changement de ligne. Chercher chaque octet dans la colonne hexadécimale de la table ASCII.

#### Solution

Les quatre octets qui suivent `masse=` dans la trame 310 du DTS7 se décodent avec le DTS8.

| Octet hexadécimal | `31` | `39` | `39` | `38` |
|---|---|---|---|---|
| Caractère ASCII | `1` | `9` | `9` | `8` |

Le paramètre est **`masse=1998`**. La valeur transmise correspond à la masse entière calculée en QB.2.

**Rappel de cours — Codage ASCII.** Dans la table du DTS8, les codes des chiffres se suivent à partir de l’octet hexadécimal `30` pour le caractère `0`. Dans la capture, `31` termine une ligne et les trois autres octets ouvrent la suivante. Le passage à la ligne du tableau hexadécimal n’interrompt pas la valeur du paramètre.

### QB.4
> [!INDICATION]
> Contrôler le sens de circulation de la trame 312 par rapport à la trame 310. Quelle information le statut de la réponse donne-t-il sur le traitement de la requête ?

#### Solution

La trame 312 est la réponse du serveur à la carte Arduino. Son statut **`HTTP/1.1 200 OK`** indique que le serveur a reçu et traité avec succès la requête portant la valeur 1 998. La vérification de l’écriture en base nécessiterait une relecture de l’enregistrement.

> [!METHODE]
> Séparer le contrôle du contenu et le contrôle du traitement. QB.3 permet de comparer le texte de la requête au calcul de l’Arduino. QB.4 établit que l’application a répondu avec un statut de succès.

## Partie C — Choix 2 — Comment gérer la transmission d’information au sein de la chaudière ?

**Rappel de cours — Transmission série.** Un octet contient huit bits. Sur une liaison série, ils défilent dans un ordre imposé par le protocole. Le récepteur peut s’appuyer sur des bits supplémentaires pour repérer le début et la fin d’un caractère. Le débit annoncé compte tous les bits qui circulent.

### QC1
> [!INDICATION]
> Identifier la carte qui demande les informations et celle qui les fournit. Reporter leurs adresses dans les champs source et destination en respectant le sens de chaque flèche.

> [!INDICATION]
> Coder la température extérieure sur un octet en hexadécimal. Réserver la consigne de départ pour la lecture du chronogramme.

#### Solution

La carte de gestion de la chaudière (`0B`) interroge la carte de gestion du chauffage (`02`). Les adresses s’inversent pour la réponse. La température extérieure de 7 °C est codée `07`. En réservant la case `TT` à la consigne d’eau de départ, on obtient dans le DRS3 les trames hexadécimales suivantes.

| Trame | Octets dans l’ordre de transmission |
|---|---|
| Requête (1) | `0B 02 05 00 01 AA 77 00 AA` |
| Réponse (2) | `02 0B 05 01 05 AA TT 39 07 64 A2 00 AA` |

> [!PIEGE]
> Le tableau de commande a aussi une adresse sur le bus, `03`, mais il ne participe pas à cet échange. Les deux premiers octets de chaque trame donnent dans l’ordre l’expéditeur puis le destinataire.

### QC.2
> [!INDICATION]
> Écarter le bit de départ et le bit d’arrêt. Relever le niveau au milieu de chaque intervalle de transmission, de $D_0$ à $D_7$.

> [!INDICATION]
> Comparer l’ordre d’arrivée des bits à celui utilisé pour écrire un nombre binaire. Regrouper ensuite les bits par quatre.

#### Solution

Entre les bits de départ et d’arrêt, le chronogramme donne `0 1 0 1 0 1 0 0` dans l’ordre de $D_0$ à $D_7$. L’octet écrit du poids fort au poids faible est **`0010 1010`**, soit **`2A`** en hexadécimal.

$$
\begin{aligned}
T &= 2\times16+10 \\
&= 42.
\end{aligned}
$$

La consigne transmise vaut **42 °C**. La réponse complète du DRS3 est `02 0B 05 01 05 AA 2A 39 07 64 A2 00 AA`.

La correspondance entre l’ordre temporel et les poids binaires peut se vérifier sans aucune conversion intermédiaire en hexadécimal.

| Bit dans l’ordre d’arrivée | $D_0$ | $D_1$ | $D_2$ | $D_3$ | $D_4$ | $D_5$ | $D_6$ | $D_7$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Niveau | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| Poids | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |

Seuls les poids 2, 8 et 32 s’ajoutent, ce qui redonne 42. Cette lecture est cohérente avec la précision du DT7 de la partie commune.

> [!PIEGE]
> Le bit de départ et $D_0$ sont consécutifs au niveau bas. Ils occupent deux intervalles de temps malgré l’absence de changement de niveau. Le diagramme marque les intervalles de bit par des durées égales.

### QC3
> [!INDICATION]
> Compter les intervalles du chronogramme entre le début et la fin d’un caractère, même lorsque le niveau du signal ne change pas.

> [!INDICATION]
> Additionner les longueurs des trois trames, y compris les 11 octets de fin. Convertir en bits transmis avant d’utiliser le débit du bus.

#### Solution

Un caractère comprend un bit de départ, huit bits utiles et un bit d’arrêt, soit **10 bits transmis**.

| Trame | Octets | Bits transmis |
|---|---:|---:|
| Demande | 9 | 90 |
| Réponse | 13 | 130 |
| Fin de transmission | 11 | 110 |
| **Total** | **33** | **330** |

Au débit de 2 400 bit/s, sans délai supplémentaire entre les trames,

$$
\begin{aligned}
t_{\text{échange}} &= \frac{N_{\mathrm{bits}}}{D} \\
&= \frac{330}{2\,400}\ \mathrm{s} \\
&= \boxed{137{,}5\ \mathrm{ms}}.
\end{aligned}
$$

> [!METHODE]
> Distinguer les données de l’ensemble des caractères transmis. Dans la réponse, les cinq octets de données s’accompagnent de champs d’adresse, de commande et de contrôle. Les treize octets doivent tous être transmis, chacun avec ses bits de départ et d’arrêt.

### QC4
> [!INDICATION]
> Dans la trame de réponse, localiser le champ qui donne la longueur des données. Identifier les paramètres correspondants, puis comparer la durée totale de l’échange aux durées caractéristiques de la chaudière.

#### Solution

Le champ de longueur `05` annonce **cinq paramètres** dans la réponse. On reçoit le statut du chauffage, les consignes de départ et d’eau chaude sanitaire, la température extérieure et la performance de la chaudière. **L’eBUS convient** car un échange complet prend environ 0,14 s, durée très courte devant les 10 s entre deux lectures de la régulation et les 20 s d’un cycle d’alimentation.

Le premier `05` de la réponse est un champ de contrôle. Le second, au cinquième emplacement, donne le nombre d’octets de données. Les valeurs utiles se lisent comme suit.

| Octet | Information portée par la réponse |
|---|---|
| `AA` | Statut du chauffage |
| `2A` | Consigne de l’eau de départ, 42 °C |
| `39` | Consigne d’eau chaude sanitaire, 57 °C |
| `07` | Température extérieure, 7 °C |
| `64` | Performance de la chaudière, 100 % |

Un seul échange occupe environ 1,38 % d’un intervalle de 10 s. La comparaison des durées permet de justifier le choix du bus, même si son débit est modeste.

## Partie D — Comment suivre la consommation énergétique du chauffage de l’habitation ?

**Rappel de cours — Client et serveur.** Le client demande une page. Le serveur HTTP peut interroger une base pour la construire. Le diagramme de séquence représente les participants en colonnes et se lit du haut vers le bas. Pour identifier le demandeur, il faut ensuite étudier la trame qui ouvre cette consultation.

### QD.1
> [!INDICATION]
> Suivre la demande depuis l’appareil de consultation. Quel participant doit attendre le résultat d’une autre interrogation avant de pouvoir répondre ?

> [!INDICATION]
> Les numéros à reporter sont ceux de la liste des actions. Les flèches de retour en pointillés indiquent à qui va chaque réponse.

#### Solution

Les numéros à placer de haut en bas sur le DRS4 sont **2, 3, 1, 4**.

| Action | Émetteur → destinataire | Message |
|---|---|---|
| 2 | Ordinateur ou smartphone → serveur HTTP | Demande de la masse restante |
| 3 | Serveur HTTP → base de données | Interrogation de la base |
| 1 | Base de données → serveur HTTP | Retour de la valeur demandée |
| 4 | Serveur HTTP → client | Envoi de la page HTML |

Les deux colonnes de droite correspondent à deux rôles distincts hébergés sur le même Raspberry Pi. Le serveur HTTP reçoit les demandes du réseau et construit les pages, tandis que la base de données conserve les mesures horodatées.

### QD.2
> [!INDICATION]
> Dans la requête capturée, chercher les champs source. Tenir compte de l’absence du préambule et du délimiteur dans le découpage du DTS6.

> [!INDICATION]
> Pour IPv4, compter les lignes de 32 bits qui précèdent l’adresse source. Convertir ses octets séparément et rechercher le poste correspondant dans le DTS5.

#### Solution

La capture commence directement par les six octets de destination. Les six octets suivants donnent l’**adresse MAC source `78:24:af:82:eb:9a`**. Après le champ de type `08 00`, on compte douze octets dans l’en-tête IPv4 pour atteindre les quatre octets de l’adresse source.

| Hexadécimal | `C0` | `A8` | `00` | `1F` |
|---|---:|---:|---:|---:|
| Décimal | 192 | 168 | 0 | 31 |

L’adresse IP source est **`C0 A8 00 1F`**, soit **`192.168.0.31`**. Le DTS5 identifie le demandeur comme **PC1**.

**Lecture de la capture.** En comptant le premier octet à partir de zéro, le champ MAC source commence à la position 6. Après les douze octets d’adresses MAC et les deux octets de type, l’en-tête IPv4 commence à la position 14. Trois lignes de quatre octets précèdent l’IP source. Elle commence donc à la position 26, soit `1A` en hexadécimal.

Pour chaque octet hexadécimal, multiplier la valeur du premier chiffre par 16 et ajouter celle du second. Ainsi `C0` donne $12\times16$, soit 192. Pour `A8`, on trouve $10\times16+8$, soit 168. Enfin `1F` donne $1\times16+15$, soit 31.

> [!PIEGE]
> L’Arduino envoie les mesures au serveur, tandis que PC1 demande à les consulter. L’adresse source dépend de la requête étudiée. Celle qui est adressée au serveur en partie D vient du poste de consultation.

### QD.3
> [!INDICATION]
> Le premier cadre doit fournir des kWh à partir des kilogrammes consommés au cours du mois. Choisir la grandeur qui permet cette conversion.

> [!INDICATION]
> Le test situé après le second cadre doit signaler en rouge une consommation supérieure à la référence. En déduire le sens de la soustraction.

#### Solution

Pour chacun des douze mois précédant le mois en cours, le premier cadre du DRS5 convertit en kWh la masse $C_n$ consommée en kg. Le second calcule l’écart signé à la référence du même mois.

$$
\boxed{E_n=4{,}6\,C_n}
$$

$$
\boxed{\Delta E_n=E_n-E_{\mathrm{ref},n}}
$$

Un écart positif s’affiche en rouge. Un écart nul ou négatif s’affiche en vert.

> [!PIEGE]
> Le stock $G$ s’exprime en kg, comme la consommation mensuelle $C_n$. Seule la seconde grandeur renseigne sur les granulés brûlés pendant le mois. Le DRS5 compare l’énergie du combustible à une référence exprimée sur la même base. Le rendement de la chaudière interviendrait pour passer à la chaleur utile fournie à la maison.

### QD.4
> [!INDICATION]
> Pour chacun des trois mois, commencer par comparer le stock du jour au seuil fixé par le DRS5.

> [!INDICATION]
> Reprendre ensuite les deux lignes d’énergie. Déterminer le signe de l’écart avant de choisir la couleur.

#### Solution

Le seuil de rechargement est de 15 % des 3 000 kg de capacité du silo, soit **450 kg**. Le message apparaît si le stock $G$ est strictement inférieur à ce seuil. On complète ainsi le DRS6.

| Grandeur | Mai | Décembre | Mars |
|---|---:|---:|---:|
| Stock $G$ (kg) | 430 | 2 707 | 904 |
| Alerte de rechargement (O/N) | **O** | **N** | **N** |
| $E_n$ (kWh) | 197 | 2 487 | 863 |
| $E_{\mathrm{ref},n}$ (kWh) | 658 | 1 897 | 1 068 |
| $\Delta E_n$ (kWh) | **−461** | **+590** | **−205** |
| Couleur de l’écart | **Vert** | **Rouge** | **Vert** |

Seul **mai** déclenche l’alerte de niveau et seul **décembre** présente une surconsommation.

Pour mai, le test de stock est vrai car $430<450$. L’écart d’énergie se calcule indépendamment de ce test.

$$
\begin{aligned}
\Delta E_{\mathrm{mai}} &= 197-658 \\
&= -461\ \mathrm{kWh}.
\end{aligned}
$$

L’avertissement de rechargement apparaît donc en rouge alors que l’écart est vert. En décembre, il reste beaucoup de granulés dans le silo, mais l’écart est rouge. Les deux indications répondent à des besoins différents.

> [!METHODE]
> Vérifier le sens des comparaisons aux seuils. Pour un stock de 450 kg exactement, il n’y a pas d’alerte. Pour un écart de 0 kWh, la couleur retenue est le vert.

## Partie E — Conclusion

La conclusion doit réunir trois vérifications indépendantes. La variation de masse doit être perceptible, les valeurs enregistrées doivent aider l’utilisateur à agir et l’espace de stockage doit suffire sur dix ans.

### QE.1
> [!INDICATION]
> Additionner les tailles de l’index, de la masse et de l’horodatage pour un relevé.

> [!INDICATION]
> Déterminer le nombre d’enregistrements par jour de fonctionnement, puis sur la période d’archivage. Passer en ko à la fin.

#### Solution

Chaque relevé occupe 4 octets pour l’index, 2 pour la masse et 20 pour la date et l’heure, soit **26 octets**. On enregistre six relevés par jour de fonctionnement.

$$
\begin{aligned}
N_{\text{relevés}} &= \frac{24}{4}\times245\times10 \\
&= 14\,700.
\end{aligned}
$$

$$
\begin{aligned}
S_{\mathrm{min}} &= 26\,N_{\text{relevés}} \\
&= 382\,200\ \text{octets} \\
&= \boxed{382{,}2\ \mathrm{ko}}.
\end{aligned}
$$

Il s’agit du volume minimal des données, avec 1 000 octets par ko, hors surcoût de gestion de la base.

**Contrôle par année.** Chaque jour de fonctionnement produit $6\times26$ octets, soit 156 octets. Sur 245 jours, on obtient 38 220 octets. Le facteur dix pour la durée de l’archive conduit bien à 382 200 octets.

> [!PIEGE]
> Les champs sont déjà exprimés en octets. Une multiplication par huit donnerait une taille en bits. Le kilo-octet demandé ici est décimal.

### QE.2
> [!INDICATION]
> Reprendre un résultat de chacune des parties A, D et E. Pour chacun, relier la grandeur obtenue à un service rendu à l’utilisateur.

#### Solution

**La solution est viable au débit de 0,7 g/s.** La baisse de masse en quatre heures est détectable. Les relevés horodatés permettent de calculer la consommation par différence de stocks, en tenant compte des livraisons. La consultation du serveur permet d’anticiper un rechargement et de repérer les mois où la consommation dépasse celle de logements comparables. Dix ans de relevés nécessitent seulement 382,2 ko de données utiles.

Une variation de stock ne suffit à mesurer la consommation que si les entrées de granulés sont connues. Entre deux dates, le bilan de masse s’écrit

$$
m_{\text{consommée}}=G_{\text{début}}+m_{\text{livrée}}-G_{\mathrm{fin}}.
$$

Sans livraison, on retrouve la simple différence de pesées. Lors d’un remplissage, tenir compte de la masse livrée évite de conclure à une consommation négative.

## Bilan

Le fil conducteur est la **masse de granulés**. Elle sert à dimensionner le silo pour une saison, à doser le combustible pour un cycle, puis à évaluer la consommation en comparant deux stocks.

| Problème à reconnaître | Réflexe à réutiliser | Vérification dans ce sujet |
|---|---|---|
| Une émission attribuée à un sous-ensemble | Conserver le même total de référence à chaque étape. | Les foyers ouverts représentent la moitié des 23,2 % dus au bois domestique. |
| Deux équipements rendent le même service | Fixer l’énergie utile avant de comparer les combustibles. | Les 2,47 t de granulés doivent restituer environ 10 319 kWh utiles. |
| Une alimentation discontinue | Distinguer le débit pendant la marche du débit moyen sur toute la durée. | Six cycles pleins apportent 450 g pour une cible de 420 g. |
| Une chaîne de mesure | Ramener toutes les limites à l’unité de la grandeur mesurée. | En quatre heures, 10,08 kg sont consommés pour un seuil de 9,18 kg. |
| Une transmission | Identifier l’émetteur, les champs utiles et le codage avant tout calcul. | Les caractères ASCII de B et l’octet de température de C représentent des nombres de deux façons différentes. |
| Une alerte ou une comparaison | Identifier les deux grandeurs comparées et tester l’égalité au seuil. | En mai, il faut recharger bien que l’écart de consommation soit favorable. |

Pour réviser, reprendre le calcul de puissance avec l’autre lecture admise de la courbe de chauffe, puis refaire le calcul de résolution avec un CAN de 12 bits. Dans les deux cas, vérifier quelles grandeurs changent et si la conclusion technique reste valable.
