# Bac technologique STI2D — sti2d polynesie septembre 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d0760be54c3ca480cd55eea0bc0f5363240b9c4e#diff-cd87d4dad98c255df7efc84f911f5e533229756252fadd4b6b619afc5d9f9b27) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (18ET2D, coefficient 8) dure quatre heures, calculatrice autorisée. Elle étudie l’hydrolienne D10 de l’île d’Ouessant à partir de huit documents techniques et de quatre documents réponses.

Le sujet prévoit une heure pour les six questions sur le maillage électrique français et trois heures pour les vingt-quatre questions sur le projet hydrolien. Les deux parties sont indépendantes. La seconde mobilise le bilan de puissance et d’énergie, l’étude d’une chaîne d’information et la statique plane. Les conversions de vitesse, le calcul de puissance cinétique et celui du poids sont des points d’entrée directs. Réservez du temps pour les lectures du DR2 et la construction du triangle des forces du DR4. Cherchez chaque question avant d’ouvrir sa première indication.

## Partie 1 — Le maillage de production électrique en France

Le dossier commence par une comparaison d’énergies annuelles, puis change d’échelle pour étudier la puissance sur une ligne entre Cordemais et Brest. **Rappel de cours.** Le watt mesure une puissance et le wattheure mesure une énergie. À puissance constante, l’énergie est le produit de la puissance par la durée.

### Q1.1

> [!INDICATION]
> Repérer le bâton le plus haut de la figure 5 du DT1 et lire son année. La figure 6 donne les valeurs à additionner pour calculer la production.

> [!INDICATION]
> Comparer les deux valeurs dans la même unité. Que mesure une grandeur exprimée en TWh sur une année ?

#### Solution

Sur les dix dernières années (2005–2014), le plus haut bâton du DT1 (figure 5) correspond à **513,1 TWh consommés en 2010**. Le total des productions de la figure 6 vaut

$$
E_{\text{produite}} = (415{,}9 + 27{,}0 + 68{,}2 + 17{,}0 + 5{,}9 + 6{,}6)\,\mathrm{TWh}
$$

$$
\boxed{E_{\text{produite}} = 540{,}6\,\mathrm{TWh}}
$$

La production annuelle indiquée dépasse de **27,5 TWh** le maximum de consommation annuelle de la période. Elle est donc suffisante pour couvrir ce volume d’énergie. Le bilan en TWh laisse ouverte la question de la puissance disponible à l’heure d’une pointe.

> [!PIEGE]
> L’axe de la figure 5 donne une énergie annuelle. La puissance exigée lors d’une vague de froid se compare, en GW, à la puissance des moyens disponibles à cet instant et à la capacité des lignes.

### Q1.2

> [!INDICATION]
> Identifier dans le diagramme les filières certainement renouvelables. Rapporter leur production à l’ensemble donné par le DT1.

> [!INDICATION]
> Pour la rubrique dont le détail manque, tester le cas le plus favorable à l’objectif.

#### Solution

L’hydraulique, l’éolien et le photovoltaïque totalisent

$$
E_{\text{renouvelable identifiée}} = (68{,}2 + 17{,}0 + 5{,}9)\,\mathrm{TWh}
$$

La part de ces filières dans la production électrique est

$$
t = \frac{E_{\text{renouvelable identifiée}}}{E_{\text{produite}}}
$$

$$
\boxed{t \simeq 16{,}9\,\%}
$$

En classant toute la rubrique « autres sources d’énergie » parmi les renouvelables, on obtiendrait au plus $97{,}7/540{,}6$, soit **18,1 %**. **Réponse : non, la transition énergétique n’est pas respectée sur ces données.** La production électrique représentée est **en deçà de l’objectif de 23 %** pris comme référence dans l’exercice. La comparaison porte sur le mix électrique du DT1, tandis que l’objectif cité vise le bouquet énergétique.

### Q1.3

> [!INDICATION]
> Repérer les bassins de population sur une carte, puis chercher sur l’autre où se trouvent les sites de plus de 500 MW.

> [!INDICATION]
> Envisager une pointe de demande dans une région alimentée principalement par des lignes venant d’autres régions.

#### Solution

Le croisement des deux cartes du DT2 fait ressortir **la Bretagne** et **la Provence-Alpes-Côte d’Azur**. Ces régions ont des bassins de population, autour de Rennes et de Brest ou de Marseille et de Nice, et peu de grands sites de production sur la carte. L’apport d’électricité par les lignes venant d’autres régions devient déterminant. Une forte demande ou l’indisponibilité d’une ligne peut entraîner une saturation du réseau et des coupures locales.

La figure 7 recense des sites thermiques et nucléaires de plus de 500 MW. Une estimation du déficit régional en MW demanderait de connaître les puissances disponibles et la demande à la même heure.

### Q1.4

> [!INDICATION]
> Isoler le courant de ligne dans la formule triphasée du sujet. Exprimer la puissance en watts avant le calcul.

#### Solution

En isolant le courant dans la formule de la puissance triphasée, on obtient

$$
I = \frac{P}{\sqrt{3}\,U\cos\varphi}
$$

Pour $P=2{,}6\times 10^9\,\mathrm{W}$, $U=4{,}0\times 10^5\,\mathrm{V}$ et $\cos\varphi=1$, le courant par phase vaut

$$
\boxed{I \simeq 3{,}75\times 10^3\,\mathrm{A}}
$$

La formule utilise une tension entre deux phases et fournit le courant transporté par un conducteur de ligne.

### Q1.5

> [!INDICATION]
> Calculer la résistance d’un conducteur. Convertir séparément la longueur et la section en unités SI.

> [!INDICATION]
> Calculer la perte par effet Joule sur un conducteur et tenir compte des trois phases. Rapporter la somme à la puissance fournie au départ.

#### Solution

Un conducteur a une longueur de $3{,}0\times 10^5\,\mathrm{m}$ et une section de $1{,}3\times 10^{-3}\,\mathrm{m^2}$. On exprime la résistivité en $\Omega\cdot\mathrm{m}$.

$$
R = \rho\frac{L}{S}
$$

$$
R \simeq 6{,}46\,\Omega
$$

Les trois phases dissipent au total, avec la valeur de $I$ avant arrondi,

$$
P_{\text{pertes}} = 3RI^2
$$

$$
\boxed{P_{\text{pertes}} \simeq 273\,\mathrm{MW}}
$$

La fraction perdue par rapport à la puissance au départ est

$$
t_{\text{pertes}} = \frac{P_{\text{pertes}}}{P}
$$

$$
\boxed{t_{\text{pertes}} \simeq 10{,}5\,\%}
$$

> [!METHODE]
> Une longueur de 1 mm vaut $10^{-3}\,\mathrm{m}$. Pour une section, le facteur de conversion est donc $10^{-6}$. Ici la perte par phase est de 91 MW. Le facteur trois s’applique aux pertes et le dénominateur du pourcentage est la puissance triphasée au départ.

### Q1.6

> [!INDICATION]
> Relier la résistance d’une ligne à sa longueur. Chercher un aménagement qui agisse aussi sur la composition de la production.

#### Solution

Environ **un dixième de la puissance** de départ est dissipé par effet Joule dans l’hypothèse du sujet. Ces pertes sont donc importantes. Implanter des moyens de production renouvelable près des foyers de consommation, par exemple une production hydrolienne ou éolienne en Bretagne, réduirait l’appel aux lignes de transport et augmenterait la part des renouvelables dans la production. Des interconnexions permettraient de compléter cet apport quand la production locale baisse.

À section et matériau identiques, la résistance est proportionnelle à la longueur. En réduisant l’intensité du courant importé sur les grandes distances, on agit en plus sur le terme au carré de la puissance dissipée. Le choix d’une filière renouvelable agit simultanément sur le mix de production.

## Partie 2 — Étude du projet hydrolien « Eussabella »

Le projet exploite les courants marins pour alimenter Ouessant. L’étude suit l’installation depuis le choix du site jusqu’à la vérification des moyens de levage et de surveillance.

## Partie 2.1 — Implantation de l’hydrolienne

Les tableaux de marée donnent à la fois des vitesses moyennes et des fréquences annuelles. Une fois les vitesses converties, on peut répartir les marées selon les seuils d’exploitabilité.

### Q2.1.1

> [!INDICATION]
> Suivre l’énergie depuis l’eau jusqu’à la sortie de la génératrice. Dans le DT3, repérer la grandeur d’écoulement qui dépend du site et de la marée.

#### Solution

L’hydrolienne reçoit **l’énergie cinétique de l’eau**. L’hélice la convertit en énergie mécanique de rotation et la génératrice fournit **de l’énergie électrique**. À masse volumique et section de captage fixées, le DT3 donne une puissance disponible proportionnelle au cube de la vitesse de l’eau. **La vitesse du courant marin** est donc le facteur externe déterminant.

À section et masse volumique fixées, un doublement de la vitesse multiplie la puissance cinétique disponible par huit. La mesure des courants a donc un effet important sur l’estimation de la production.

### Q2.1.2

> [!INDICATION]
> Relier les différentes phases de la marée à l’orientation de l’axe utilisé pour relever le courant.

#### Solution

Les courbes du DT4 passent des vitesses positives aux vitesses négatives vers le milieu du cycle. Le signe positif indique un écoulement dans le sens de référence et le signe négatif **un écoulement dans le sens opposé**. Ce changement de signe traduit l’inversion du courant de marée.

Vers 6 h dans le modèle du DT4, le courant est momentanément nul. Cette étale sépare les deux phases d’écoulement. Le classement du potentiel hydrocinétique utilise la valeur absolue de la vitesse.

### Q2.1.3

> [!INDICATION]
> Écrire un nœud comme un quotient distance sur durée. Convertir chaque terme du quotient avant de l’appliquer aux quatre valeurs.

#### Solution

Un nœud représente $1\,852\,\mathrm{m}$ parcourus en $3\,600\,\mathrm{s}$. Pour une vitesse de valeur numérique $v_{\text{nœuds}}$ en nœuds, sa valeur numérique en mètres par seconde est

$$
v_{\mathrm{SI}} = \frac{1\,852}{3\,600}\,v_{\text{nœuds}}
$$

| Coefficient de marée | Vitesse moyenne (nœuds) | Vitesse moyenne ($\mathrm{m\cdot s^{-1}}$) |
| --- | ---: | ---: |
| 0 à 40 | 0,48 | **0,247** |
| 40 à 70 | 2,48 | **1,28** |
| 70 à 100 | 3,5 | **1,80** |
| Supérieur à 100 | 4 | **2,06** |

Pour la classe 40 à 70, le produit $2{,}48\times 1\,852/3\,600$ donne environ $1{,}28\,\mathrm{m\cdot s^{-1}}$. Garder les décimales jusqu’à la comparaison au seuil est particulièrement utile pour la dernière classe, proche de $2\,\mathrm{m\cdot s^{-1}}$.

### Q2.1.4

> [!INDICATION]
> Comparer les quatre vitesses converties aux seuils du tableau 4, puis associer chaque situation à sa fréquence annuelle.

#### Solution

Le tableau 4 du DT4 fixe deux seuils de vitesse en valeur absolue.

| Vitesse moyenne ($\mathrm{m\cdot s^{-1}}$) | Classement | Part des marées |
| ---: | --- | ---: |
| 0,247 | Défavorable, sous 0,5 | 3 % |
| 1,28 | Favorable, entre 0,5 et 2 | 40 % |
| 1,80 | Favorable, entre 0,5 et 2 | 43 % |
| 2,06 | Optimale, au-dessus de 2 | 14 % |

On additionne les fréquences des trois dernières classes.

$$
\boxed{t_{\text{favorable ou optimal}} = (40+43+14)\,\%}
$$

Le Fromveur est **exploitable au regard du critère de vitesse**, avec des conditions favorables ou optimales pour 97 % des marées.

### Q2.1.5

> [!INDICATION]
> Associer la ressource marine, la distance de raccordement et les deux contraintes de profondeur à des effets concrets pour l’environnement, l’économie et les habitants.

#### Solution

- **Environnemental** — La production valorise une ressource renouvelable et réduit le recours au fioul, donc les émissions liées à sa combustion.
- **Économique** — Les courants sont exploitables et la proximité d’Ouessant limite les pertes de transport. Le site à 65 m reste accessible au treuil prévu, dont la limite est de 70 m, et la production locale réduit la consommation de fioul.
- **Social** — L’installation alimente l’île et sa profondeur de 65 m dépasse le seuil de 40 m prévu pour maintenir la possibilité de pratiquer le chalutage.

Le sujet chiffre la consommation de fioul à 2,3 millions de litres par an et le coût de la production insulaire à environ quatre fois celui de la métropole. Ces données motivent le remplacement d’une partie du fioul par l’énergie des courants.

## Partie 2.2 — Quelle gestion énergétique pour l’île ?

Les trois premières questions évaluent la puissance d’une machine dans un régime donné. Le DR2 fournit ensuite des énergies journalières pour dimensionner la ferme et des puissances horaires pour évaluer l’appoint.

### Q2.2.1

> [!INDICATION]
> Calculer l’aire de la section circulaire en partant du diamètre. Substituer ensuite les données du fluide dans la relation du DT3.

#### Solution

Pour l’hydrolienne D10 de diamètre $D=10\,\mathrm{m}$, la surface du disque de captage vaut

$$
A = \pi\left(\frac{D}{2}\right)^2
$$

$$
A \simeq 78{,}5\,\mathrm{m^2}
$$

Avec $\rho=1\,025\,\mathrm{kg\cdot m^{-3}}$ et $V=2\,\mathrm{m\cdot s^{-1}}$, la formule du DT3 donne

$$
P_{\text{cinétique}} = \frac{1}{2}\rho V^3 A
$$

$$
\boxed{P_{\text{cinétique}} \simeq 322\,\mathrm{kW}}
$$

> [!PIEGE]
> Le rayon est de 5 m. Employer 10 m comme rayon quadruplerait l’aire et la puissance calculée. La puissance du DT3 s’exprime en watts lorsque la surface est en $\mathrm{m^2}$ et la vitesse en $\mathrm{m\cdot s^{-1}}$.

### Q2.2.2

> [!INDICATION]
> Dans le DR1, suivre les transformations de l’énergie. Identifier le premier bloc à partir duquel elle circule sous forme électrique.

> [!INDICATION]
> Pour le rendement global, écrire quel rapport de puissances représente chaque rendement. Repérer les puissances intermédiaires qui se simplifient.

#### Solution

Dans le DR1, les cinq flux à renseigner sont les suivants.

| Liaison | Nature de l’énergie |
| --- | --- |
| Courant marin vers l’hélice | Cinétique de l’eau |
| Hélice vers génératrice | Mécanique de rotation |
| Génératrice vers modulateur | Électrique produite |
| Modulateur vers câbles | Électrique adaptée |
| Sortie des câbles | Électrique livrée à terre |

**Rappel de cours.** Le rendement d’un étage est la puissance qu’il délivre divisée par celle qu’il reçoit. La puissance sortant de l’hélice entre dans la génératrice, et ainsi de suite. Dans le produit des quatre rapports, les puissances intermédiaires se simplifient.

$$
\eta_{\text{globale}} = \eta_{\text{hélice}}\,\eta_{\text{génératrice}}\,\eta_{\text{modulateur}}\,\eta_{\text{câbles}}
$$

On exprime les quatre rendements en valeurs décimales pour effectuer le produit.

$$
\eta_{\text{globale}} = 0{,}56\times 0{,}90\times 0{,}90\times 0{,}985
$$

$$
\boxed{\eta_{\text{globale}} \simeq 44{,}7\,\%}
$$

### Q2.2.3

> [!INDICATION]
> Prendre la puissance disponible à l’entrée du DR1 et appliquer le rendement global sous forme décimale.

#### Solution

La puissance électrique récupérable à terre au régime considéré vaut

$$
P_{\text{terre}} = \eta_{\text{globale}}P_{\text{cinétique}}
$$

$$
\boxed{P_{\text{terre}} \simeq 144\,\mathrm{kW}}
$$

On effectue le produit avec $\eta_{\text{globale}}\simeq 0{,}4468$ avant l’arrondi final. Le résultat vaut pour le régime où le courant est de $2\,\mathrm{m\cdot s^{-1}}$. Le DR2 fournit ensuite des énergies sur une journée caractéristique, où le courant et la puissance varient.

### Q2.2.4

> [!INDICATION]
> Calculer un rapport entre l’énergie journalière produite et l’énergie journalière consommée. Vérifier que les deux sont dans la même unité.

> [!INDICATION]
> Contrôler la progression des valeurs d’énergie du DR2 quand le nombre de machines change.

#### Solution

La part $r_n$ de la consommation journalière représentée par la production de $n$ hydroliennes est

$$
r_n = \frac{E_n}{E_{\text{consommée}}}
$$

Pour $E_{\text{consommée}}=84\,471\,\mathrm{kWh}$, les valeurs inscrites au DR2 donnent

| Nombre d’hydroliennes | Énergie inscrite au DR2 (kWh) | Part de la consommation |
| ---: | ---: | ---: |
| 1 | 16 995 | **20,12 %** |
| 2 | 33 990 | **40,24 %** |
| 4 | 67 980 | **80,48 %** |
| 6 | 135 960 | **160,95 %** |

La dernière énergie imprimée correspond à huit fois celle d’une hydrolienne. Avec la même production journalière par machine, **six hydroliennes donneraient 101 970 kWh, soit 120,72 %**.

Par exemple, la division de 67 980 par 84 471 donne environ 0,805. En pourcentage, cette fraction de la consommation vaut 80,48 %. Un rapport supérieur à 100 % indique une production totale supérieure à la consommation du jour. Les deux grandeurs peuvent évoluer différemment au cours de la journée.

### Q2.2.5

> [!INDICATION]
> Examiner les configurations par ordre croissant de nombre de machines et repérer le premier dépassement du seuil demandé.

#### Solution

On peut aussi traduire le cahier des charges en énergie journalière à produire.

$$
E_{\min} = 0{,}70\,E_{\text{consommée}}
$$

$$
E_{\min} \simeq 59\,130\,\mathrm{kWh}
$$

Deux hydroliennes restent en deçà du seuil avec 33 990 kWh. Quatre le dépassent avec 67 980 kWh. Même avec un calcul par proportionnalité, trois machines produiraient 50 985 kWh, une énergie encore insuffisante. **Il faut entourer 4 sur le DR2.**

### Q2.2.6

> [!INDICATION]
> Repérer la courbe à surligner dans la légende. À chacune des heures demandées, suivre une verticale et lire les deux ordonnées sur la même échelle.

> [!INDICATION]
> Utiliser la ligne de 16 h pour fixer le signe de l’écart. Chercher à quelles heures les groupes doivent fournir une puissance positive.

#### Solution

Sur le DR2, il faut surligner **la courbe en tirets et points orange des quatre hydroliennes**, dont les plateaux sont à 4 000 kW. Elle est tantôt au-dessus, tantôt au-dessous de la courbe rouge de consommation.

L’écart est la puissance produite moins la puissance consommée. Le complément thermique vaut

$$
P_{\text{groupes}} = \max(0, P_{\text{consommation}}-P_{\text{hydroliennes}})
$$

Les lectures au droit des heures indiquées donnent les valeurs suivantes. La ligne de 16 h est préremplie dans le DR2.

Alignez la verticale sur le centre du repère de l’heure. Pour la courbe en tirets, prolongez le tracé entre deux marques si la verticale passe dans un blanc. Les valeurs ajoutées au tableau sont des lectures approchées.

| Heure | Production des quatre hydroliennes (kW) | Consommation (kW) | Écart production moins consommation (kW) | Complément des groupes (kW) |
| --- | ---: | ---: | ---: | ---: |
| 16 h | 4 000 | 3 000 | +1 000 | 0 |
| 6 h | ≈ 1 250 | ≈ 3 300 | ≈ −2 050 | ≈ 2 050 |
| 9 h | ≈ 4 000 | ≈ 3 150 | ≈ +850 | 0 |
| 11 h | ≈ 3 400 | ≈ 3 900 | ≈ −500 | ≈ 500 |

**Les groupes électrogènes fournissent le déficit instantané.** Sans stockage, une surproduction hydrolienne à une heure donnée est indisponible pour couvrir un déficit ultérieur. Le taux journalier de la Q2.2.5 porte sur la production totale. **Conclusion :** les deux sources sont complémentaires : les hydroliennes ne couvrent pas la consommation à toutes les heures (déficit à 6 h et à 11 h), et l’excédent de 9 h et de 16 h ne peut pas être stocké. Les groupes électrogènes restent donc indispensables.

> [!METHODE]
> Le complément des groupes est nul si les hydroliennes couvrent déjà l’appel de puissance. À chaque instant, la puissance hydrolienne effectivement utilisée est la plus petite des deux valeurs, production et consommation. Pour calculer l’énergie fournie à l’île sur la journée, il faudrait cumuler cette puissance utile sur les durées correspondantes.

## Partie 2.3 — Assurer l’ancrage de l’hydrolienne

Chaque dent prend appui sur une empreinte du sol marin. Le modèle relie la force verticale à l’aire de cette empreinte, puis le DR3 relie l’aire à la profondeur.

### Q2.3.1

> [!INDICATION]
> Repérer dans le tableau 5 la colonne associée à la verticale. Identifier le système qui exerce les efforts représentés dans ce tableau.

#### Solution

Les composantes verticales des forces exercées par les pieds sur le sol, données au DT5, sont les suivantes.

| Pied | $F_z$ (kN) |
| --- | ---: |
| Arrière | **−1 500** |
| Avant droit | **−750** |
| Avant gauche | **−750** |

Le signe négatif indique un effort dirigé vers le bas.

Le tableau décrit les forces des pieds sur le sol. En vertu des actions réciproques, les forces du sol sur les pieds sont dirigées vers le haut. Pour calculer l’aire de contact, on utilise la valeur absolue de la force verticale.

### Q2.3.2

> [!INDICATION]
> Suivre l’effet de la force d’appui sur l’empreinte, puis celui de l’empreinte sur la profondeur. Quel pied donne la plus faible profondeur ?

> [!INDICATION]
> Convertir la surface calculée dans l’unité de l’ordonnée du DR3 avant de lire l’abscisse correspondante.

#### Solution

Le cas le plus défavorable pour l’enfoncement est celui d’un pied avant, dont la force d’appui a la plus faible intensité. Pour $R_{\text{sol}}=25\times 10^6\,\mathrm{Pa}$, on obtient

$$
S = \frac{|F_z|}{R_{\text{sol}}}
$$

$$
S = 0{,}030\,\mathrm{m^2}
$$

$$
\boxed{S = 30\,000\,\mathrm{mm^2}}
$$

Sur le DR3, on part de cette ordonnée, on rejoint la courbe horizontalement, puis on projette sur l’axe des abscisses. On lit **environ 175 mm**. Cette profondeur dépasse les 150 mm exigés pour le pied le moins chargé. **Le critère d’ancrage est donc satisfait pour les trois pieds au posage.**

> [!METHODE]
> L’empreinte augmente quand l’effort augmente, puisque la résistance du sol est prise constante. Sur le DR3, une empreinte plus grande correspond à une profondeur plus grande. On peut aussi partir du seuil de 150 mm et lire l’aire requise, environ $25\,000\,\mathrm{mm^2}$, puis la comparer à l’empreinte calculée.

## Partie 2.4 — Surveillance du bon positionnement de l’hydrolienne

Le capteur doit transmettre une mesure d’assiette en présence de perturbations et permettre de repérer l’interruption de sa liaison. Le DT6 donne les caractéristiques de chaque signal et celles du capteur retenu.

### Q2.4.1

> [!INDICATION]
> Utiliser d’abord la ligne du DT6 concernant les parasites pour choisir une famille de signaux.

> [!INDICATION]
> Comparer le niveau d’un signal en cas de rupture au niveau normal le plus bas de chaque plage.

#### Solution

Il faut choisir **une sortie analogique en courant de 4 à 20 mA**. Le DT6 indique une faible sensibilité aux parasites pour les signaux en courant. Le signal normal reste au moins égal à 4 mA, ce qui permet de distinguer une liaison coupée, qui donne un courant nul, d’une mesure au bas de la plage.

Avec une boucle de 0 à 20 mA, une mesure au bas de la plage peut donner le même courant qu’une liaison coupée. En décalant le seuil de la mesure, la boucle choisie rend les deux situations discernables.

### Q2.4.2

> [!INDICATION]
> Lire la ligne « Interface » de la fiche de l’inclinomètre. Comparer ensuite le nombre d’axes indiqué à l’angle que l’installation doit surveiller.

#### Solution

La fiche du DT6 indique que l’**IS1AxxP18** est un inclinomètre **à un axe** doté d’une **boucle de courant de 4 à 20 mA**. Il convient à la surveillance de l’angle d’assiette et à la détection d’une rupture de liaison.

Le DT6 présente plusieurs étendues de mesure pour cette famille d’inclinomètres. Le choix de l’étendue dépendrait de l’amplitude maximale à surveiller. L’axe de mesure doit être orienté de manière à suivre l’angle d’assiette.

## Partie 2.5 — Organisation matérielle du dispositif de communication

Vérifiez d’abord la portée physique de la liaison. Le réseau logique est ensuite défini par un préfixe IPv4, qui fixe le nombre de bits réservés aux adresses des équipements.

### Q2.5.1

> [!INDICATION]
> Exprimer les portées dans la même unité avant de les comparer à la distance jusqu’au poste de contrôle. Vérifier le mode de communication du support retenu.

#### Solution

La liaison entre l’hydrolienne et le poste de contrôle doit couvrir 2 km. Dans le tableau 2, **la fibre optique monomode** est le seul support dont la portée atteint cette distance, avec un maximum de 5 km. Elle permet aussi la communication bidirectionnelle simultanée.

Les câbles à paires torsadées et le câble axial double sont limités à 100 m. La fibre multimode atteint 550 m. La comparaison des portées se fait avec les 2 000 m de la liaison à réaliser.

### Q2.5.2

> [!INDICATION]
> Lire le préfixe inscrit sur une unité de la ferme dans le DT7. Grouper les bits à un et les bits à zéro en octets de huit bits.

#### Solution

Le DT7 indique le préfixe `/29` pour le sous-réseau de la ferme. Le masque a trois octets pleins et un dernier octet `11111000`, dont la valeur est $128+64+32+16+8$. **Le masque décimal est 255.255.255.248.**

Le préfixe contient $8+8+8+5$ bits à un, suivis de trois bits à zéro. Le masque binaire complet est `11111111.11111111.11111111.11111000`. Le préfixe `/24` de l’exemple du DT7 concerne un masque différent de celui des unités de la ferme.

### Q2.5.3

> [!INDICATION]
> Dans le calcul bit à bit, un bit de masque à un conserve le bit correspondant de l’adresse. Un bit à zéro le remet à zéro.

#### Solution

On effectue un **ET bit à bit** entre l’adresse d’une unité, par exemple `192.168.1.2`, et le masque `255.255.255.248`. Les trois premiers octets restent identiques. Sur le dernier, `00000010 ET 11111000` donne `00000000`. **Le réseau est 192.168.1.0/29.**

Les trois bits remis à zéro sont les bits d’hôte. La même opération sur les adresses des autres unités et sur l’interface locale du routeur produit la même adresse réseau.

### Q2.5.4

> [!INDICATION]
> Déduire du préfixe le nombre de bits d’hôte et le nombre de combinaisons qu’ils offrent.

> [!INDICATION]
> Identifier les adresses dont tous les bits hôte sont nuls ou à un. Réserver aussi les adresses des équipements indispensables autres que les hydroliennes.

#### Solution

Les trois bits d’hôte offrent huit adresses. `192.168.1.0` désigne le réseau et `192.168.1.7` est l’adresse de diffusion. Les **six adresses d’hôtes**, de `192.168.1.1` à `192.168.1.6`, permettent d’adresser quatre hydroliennes, le routeur et le serveur.

Le DT7 attribue par erreur l’adresse de diffusion au serveur. En donnant au serveur l’adresse libre `192.168.1.1`, les six adresses utilisables sont occupées. **Réponse : non.** Seule l’adresse `192.168.1.1` est libre, mais le serveur doit recevoir une adresse d’hôte valide : il ne reste alors aucune adresse pour une cinquième hydrolienne. La supervision de plus de quatre hydroliennes exige donc de modifier le plan d’adressage.

> [!METHODE]
> Pour un sous-réseau IPv4 de ce type, avec $h$ bits d’hôte, on compte $2^h-2$ adresses attribuables. Déduire ensuite celles des équipements de service. Le routeur mobilise ici une adresse pour son interface côté ferme, et le serveur en mobilise une autre.

## Partie 2.6 — Montage de la nacelle sur l’embase en toute sécurité

L’équilibre de la nacelle fournit les efforts dans deux tractions équivalentes du modèle plan. La relation fournie par le sujet permet ensuite de dimensionner chacune des quatre élingues réelles.

### Q2.6.1

> [!INDICATION]
> Convertir la masse en kilogrammes. Utiliser l’intensité du champ de pesanteur pour obtenir une force en newtons.

#### Solution

La masse de 90 tonnes vaut $90\,000\,\mathrm{kg}$. L’intensité du poids est

$$
P = mg
$$

$$
\boxed{P = 882\,900\,\mathrm{N}}
$$

Le poids a une direction verticale et son sens est vers le bas. Pour le dessin à l’échelle, il est commode de convertir son intensité en 882,9 kN.

### Q2.6.2

> [!INDICATION]
> Isoler la nacelle. Repérer le centre de gravité et les deux points d’ancrage. Une élingue tendue tire le point où elle est fixée dans sa propre direction.

#### Solution

Sur le DR4, tracer les droites $(AC)$ et $(BC)$ et orienter les deux tractions vers $C$. Le bilan des actions extérieures sur la nacelle est le suivant. Les deux intensités des tractions se lisent à la question suivante.

| Force | Point d’application | Direction | Sens | Intensité (N) |
| --- | --- | --- | --- | ---: |
| Poids | $G$ | Verticale | Vers le bas | 882 900 |
| Traction gauche | $A$ | Droite $(AC)$ | De $A$ vers $C$ | À déterminer |
| Traction droite | $B$ | Droite $(BC)$ | De $B$ vers $C$ | À déterminer |

Le prolongement des deux supports de traction passe par le point $C$, situé sur la verticale du poids. Les trois supports concourent donc en $C$. En prenant les moments en ce point, chacune des trois contributions est nulle.

### Q2.6.3

> [!INDICATION]
> Construire le vecteur poids à l’échelle donnée. Les deux autres vecteurs doivent fermer le triangle.

> [!INDICATION]
> Depuis la pointe du poids, tracer une parallèle à la direction de l’effort gauche. Depuis l’origine du poids, tracer une parallèle à la direction de l’effort droit.

#### Solution

À l’équilibre, le triangle des forces est fermé.

$$
\vec P+\vec F_A+\vec F_B = \vec 0
$$

À l’échelle de 1 cm pour 150 kN, on trace d’abord le poids vertical vers le bas, de longueur $882{,}9/150$, soit 5,89 cm. Depuis sa pointe, on trace une parallèle à $(AC)$. Depuis son origine, on trace une parallèle à $(BC)$. L’intersection est l’extrémité de $\vec F_A$ et l’origine de $\vec F_B$, qui revient à l’origine du poids.

La construction donne deux côtés d’environ 3,0 cm, conformément à la symétrie du DR4. On complète le tableau avec **environ 450 000 N en $A$ et en $B$**.

On peut contrôler la lecture en décomposant les tractions. Par symétrie, leurs composantes horizontales s’annulent. Si $\alpha$ désigne le petit angle de chacune des droites du DR4 avec la verticale, les composantes verticales vérifient

$$
2F_A\cos\alpha = P
$$

Sur le DR4, $\alpha$ vaut environ $9^\circ$, ce qui donne un effort proche de 447 kN, cohérent avec la mesure de 3,0 cm.

### Q2.6.4

> [!INDICATION]
> Reprendre l’effort équivalent de l’élingage côté gauche. Appliquer le partage et la correction angulaire donnés par le sujet.

#### Solution

On applique la relation donnée pour l’élingage à quatre brins.

$$
F_{\text{élingue}} = \frac{F_A}{2\cos 15^\circ}
$$

Avec $F_A$ voisin de 450 kN, chaque élingue est soumise à un effort de

$$
\boxed{F_{\text{élingue}} \simeq 2{,}3\times 10^5\,\mathrm{N}}
$$

Le facteur $1/2$ partage l’effort d’un côté entre deux élingues. La division par le cosinus tient compte de la correction angulaire imposée pour cette configuration à quatre brins. Utiliser la calculatrice en mode degrés.

### Q2.6.5

> [!INDICATION]
> Choisir le coefficient de sécurité d’après le lieu du montage. Comparer la charge requise par élingue aux charges limites du DT8.

#### Solution

Le montage s’effectue à terre, donc à l’extérieur. Avec le coefficient 3, la charge limite de travail requise par élingue vaut au moins

$$
\mathrm{CLT}_{\min} = 3F_{\text{élingue}}
$$

$$
\mathrm{CLT}_{\min} \simeq 7{,}0\times 10^5\,\mathrm{N}
$$

La GPL 50 est limitée à 500 kN. La **GPL 80**, dont la charge limite est **800 kN** d’après le DT8, est la première référence du tableau qui satisfait le critère.

Pour un effort $F_A$ compris entre 430 et 470 kN, la charge requise reste entre 670 et 730 kN : la GPL 50 (500 kN) est insuffisante et la GPL 80 (800 kN) convient dans tous les cas.

## Bilan

- Lire l’unité avant de comparer les grandeurs. Le bilan du DT1 est annuel, le calcul de pertes est instantané et la consommation du DR2 s’étudie à la fois en kWh sur la journée et en kW à chaque heure.
- Dans une chaîne énergétique, repérer les frontières de chaque étape. Appliquer le cube à la vitesse dans le calcul de puissance disponible, puis multiplier les rendements jusqu’au point où la puissance est livrée.
- Pour une lecture graphique, partir de la grandeur connue, suivre les axes jusqu’à la courbe et conserver une précision cohérente avec le tracé. Cette méthode sert à lire la profondeur du DR3 et les puissances du DR2.
- Pour une boucle de courant, vérifier la valeur du signal lors d’une rupture de liaison. Pour un réseau IPv4, déterminer le nombre d’adresses attribuables à partir du masque avant de compter les équipements.
- Pour un solide en équilibre sous trois forces, tracer leurs supports et fermer le triangle des forces à l’échelle. Calculer ensuite la charge de travail requise avec le coefficient de sécurité donné dans l’énoncé.
