# Bac technologique STI2D — Corrigé — Polynésie, septembre 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/254620d004504512b92d0c176d0d905688342026#diff-16f0e26445ec8a248bca2ede6163c876195052cc840da2ae659cc05dbb218858) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux 18ET2D dure quatre heures. La calculatrice est autorisée. La première partie étudie le réseau électrique métropolitain à partir de données de production et de consommation. La seconde part de la ressource du Fromveur pour dimensionner la ferme hydrolienne d’Ouessant et vérifier son ancrage, son instrumentation, sa communication et le choix des élingues.

Le sujet conseille une heure pour la partie 1 et trois heures pour la partie 2. Les parties sont indépendantes. Les calculs de conversion, les rendements et le choix du câble peuvent être traités rapidement. Réserver du temps aux reports sur les trois documents graphiques DR2 à DR4. Pour chaque question, essayer d’abord de trouver la démarche, puis ouvrir une indication en cas de blocage.

## Partie 1 — Le maillage de production électrique en France

**Rappel de cours.** Une puissance mesure un débit d’énergie. Les TWh des bilans annuels et les MW du transport décrivent deux grandeurs différentes. Un conducteur parcouru par un courant dissipe de la puissance par effet Joule. Dans la ligne équilibrée étudiée, les trois conducteurs de phase dissipent la même puissance.

### Q1.1

> [!INDICATION]
> Dans le DT1, chercher d’abord la valeur la plus élevée sur l’histogramme de consommation.

> [!INDICATION]
> Additionner tous les postes du diagramme de production, puis comparer les deux énergies dans la même unité.

#### Solution

Sur les dix dernières années du DT1 (2005 à 2014), le maximum de consommation annuelle est de **513,1 TWh en 2010**. L’énergie totale produite représentée dans le même document vaut

$$
E_{\mathrm{prod}}=(415{,}9+27{,}0+68{,}2+17{,}0+5{,}9+6{,}6)\ \mathrm{TWh}.
$$

$$
E_{\mathrm{prod}}=540{,}6\ \mathrm{TWh}.
$$

Ce total dépasse le maximum de consommation de **27,5 TWh**. La production représentée suffit à couvrir le besoin sur ce bilan annuel. La couverture des pointes instantanées demande une comparaison en puissance.

> [!METHODE]
> Comparer d’abord les ordres de grandeur et les unités. Un excédent annuel peut coexister avec des heures où la demande dépasse la puissance disponible.

### Q1.2

> [!INDICATION]
> Parmi les postes du diagramme, repérer les sources dont le caractère renouvelable est certain.

> [!INDICATION]
> Former le rapport à la production électrique totale. Traiter séparément le poste dont la composition est indéterminée.

#### Solution

L’hydraulique, l’éolien et le photovoltaïque totalisent $68{,}2+17{,}0+5{,}9$, soit **91,1 TWh**.

$$
\frac{91{,}1}{540{,}6}\times100\ \%\approx16{,}9\ \%.
$$

En comptant comme renouvelables la totalité des « autres sources d’énergie » (6,6 TWh), on obtient la borne haute suivante.

$$
\frac{91{,}1+6{,}6}{540{,}6}\times100\ \%\approx18{,}1\ \%.
$$

**La transition énergétique n’est donc pas respectée : la part renouvelable reste inférieure à la cible de 23 % dans les deux cas.**

### Q1.3

> [!INDICATION]
> Comparer sur le DT2 les zones de peuplement dense avec les emplacements des gros sites de production.

> [!INDICATION]
> Examiner ce que devient l’alimentation d’une région importatrice quand la demande augmente fortement.

#### Solution

Le croisement des cartes du DT2 fait ressortir **la Bretagne et la Provence-Alpes-Côte d’Azur**. Ces régions comportent des bassins de population importants et peu de sites de production de plus de 500 MW. Elles dépendent donc des apports extérieurs. Lors d’une pointe de consommation, par exemple pendant une vague de froid, la puissance locale et la capacité d’acheminement peuvent être insuffisantes, avec **un risque de coupure d’électricité**.

### Q1.4

> [!INDICATION]
> Isoler le courant dans la formule triphasée fournie. La tension donnée est la tension composée et la puissance doit être exprimée en watts.

#### Solution

La formule de puissance active triphasée donne, avec $\cos\varphi=1$,

$$
I=\frac{P}{U\sqrt{3}\cos\varphi}.
$$

$$
I=\frac{2{,}60\times10^9}{400\,000\sqrt{3}}\ \mathrm{A}.
$$

$$
\boxed{I\approx3\,753\ \mathrm{A}}
$$

### Q1.5

> [!INDICATION]
> Calculer la résistance d’un conducteur après avoir converti sa longueur et sa section en unités SI.

> [!INDICATION]
> Évaluer l’effet Joule dans une phase, puis additionner les contributions des trois phases. Pour le pourcentage, prendre pour référence la puissance fournie par la centrale.

#### Solution

La longueur d’un conducteur vaut $300\,000\ \mathrm{m}$ et sa section $1{,}30\times10^{-3}\ \mathrm{m^2}$. Sa résistance vaut

$$
R=\rho\frac{L}{S}.
$$

$$
R=\frac{28\times10^{-9}\times300\,000}{1{,}30\times10^{-3}}\ \Omega.
$$

$$
R\approx6{,}46\ \Omega.
$$

Les trois phases dissipent ensemble la puissance suivante.

$$
P_{\mathrm{pertes}}=3RI^2.
$$

$$
\boxed{P_{\mathrm{pertes}}\approx273\ \mathrm{MW}}
$$

Rapportées à la puissance délivrée par la centrale, les pertes valent

$$
\boxed{\frac{273}{2\,600}\times100\ \%=10{,}5\ \%}
$$

> [!PIEGE]
> Pour convertir une section, élever aussi le facteur de conversion au carré. Un millimètre carré vaut un millionième de mètre carré. Conserver le courant avec suffisamment de chiffres avant de l’élever au carré.

### Q1.6

> [!INDICATION]
> Reprendre la valeur de la perte calculée. Chercher un moyen de rapprocher la production des usages tout en modifiant la part des renouvelables.

#### Solution

**Environ un dixième de la puissance de départ est dissipé en ligne** dans le scénario étudié. Développer des sites renouvelables à proximité des bassins de consommation réduit les distances de transport et les pertes associées. Cela augmente aussi la part des renouvelables et réduit la dépendance locale aux apports des régions voisines.

## Partie 2 — Étude du projet hydrolien « Eussabella »

**Partie 2.1 — Implantation de l’hydrolienne**

**Rappel de cours.** Pour passer d’une distance parcourue par heure à une vitesse SI, convertir la distance en mètres puis diviser par le nombre de secondes d’une heure. Le signe d’une vitesse algébrique renseigne sur le sens du courant. Sa valeur absolue sert à classer le site.

### Q2.1.1

> [!INDICATION]
> Identifier la grandeur physique qui met l’hélice en mouvement, puis la forme d’énergie obtenue à la sortie. Dans le DT3, distinguer les paramètres liés à l’appareil de celui qui varie avec la marée.

#### Solution

L’hydrolienne reçoit **l’énergie cinétique du courant marin**, de nature hydraulique, et fournit **de l’énergie électrique**. Le facteur extérieur déterminant est **la vitesse du courant**. À masse volumique et section fixées, la puissance cinétique disponible varie comme le cube de la valeur absolue de cette vitesse.

### Q2.1.2

> [!INDICATION]
> Interpréter les valeurs de part et d’autre de zéro sur le graphique. Relier le changement de signe au mouvement de l’eau pendant un cycle de marée.

#### Solution

Le signe repère le sens du courant par rapport à une orientation choisie. **Le courant de marée s’inverse** entre le flot et le jusant, d’où des vitesses positives dans un sens et négatives dans l’autre.

### Q2.1.3

> [!INDICATION]
> Écrire un nœud comme une distance en mètres parcourue pendant une heure, puis convertir cette durée en secondes.

#### Solution

Un nœud correspond à $1\,852\ \mathrm{m}$ parcourus en $3\,600\ \mathrm{s}$. On multiplie donc les valeurs en nœuds par $1\,852/3\,600$.

| Coefficient de marée | Vitesse moyenne (nœuds) | Vitesse moyenne (m/s) |
| --- | ---: | ---: |
| De 0 à 40 | 0,48 | **0,25** |
| De 40 à 70 | 2,48 | **1,28** |
| De 70 à 100 | 3,5 | **1,80** |
| Supérieur à 100 | 4 | **2,06** |

### Q2.1.4

> [!INDICATION]
> Utiliser les vitesses moyennes converties et les seuils techniques du tableau 4.

> [!INDICATION]
> Pour juger du caractère exploitable, pondérer chaque classe de vitesse par sa fréquence dans le tableau 3 du DT4.

#### Solution

D’après le DT4, $0{,}25\ \mathrm{m/s}$ est en zone défavorable, $1{,}28\ \mathrm{m/s}$ et $1{,}80\ \mathrm{m/s}$ en zone favorable. La dernière vitesse, $2{,}06\ \mathrm{m/s}$, est en zone optimale. Les conditions sont favorables pour $40+43$, soit 83 % des marées, et optimales pour 14 %. **Le Fromveur est exploitable selon ces seuils, satisfaits pour 97 % des marées.**

> [!METHODE]
> Une fois les quatre classes placées, additionner les fréquences des catégories satisfaisantes. Une moyenne entre les vitesses sans tenir compte des fréquences masquerait la fréquence des conditions défavorables.

### Q2.1.5

> [!INDICATION]
> Associer une observation à chacun des trois piliers. Examiner la production d’électricité, l’acheminement jusqu’à l’île et l’usage du fond marin par les pêcheurs.

#### Solution

- **Environnement.** L’énergie des marées est renouvelable. Son exploitation réduit le recours aux groupes fonctionnant au fioul.
- **Économie.** La proximité de l’île réduit les pertes d’acheminement. L’économie de fioul importé peut réduire le coût de production électrique.
- **Social.** À 65 m, l’installation respecte la profondeur minimale de 40 m qui permet de préserver le chalutage. Elle reste dans la limite de 70 m imposée par le treuil de pose.

**Partie 2.2 — Quelle gestion énergétique pour l’île ?**

**Rappel de cours.** L’aire balayée par l’hélice fixe la section de fluide dont on évalue la puissance cinétique. Dans une chaîne de conversion, le rendement d’un étage est le rapport de sa puissance utile à sa puissance d’entrée. Le dimensionnement de la ferme utilise ensuite une énergie journalière calculée pour une marée typique.

### Q2.2.1

> [!INDICATION]
> Exprimer l’aire du disque balayé par l’hélice en fonction du diamètre.

> [!INDICATION]
> Insérer cette aire dans la formule du DT3 avec la masse volumique de l’eau de mer. Repérer l’exposant appliqué à la vitesse.

#### Solution

Le disque de captage a pour aire

$$
A=\pi\left(\frac{D}{2}\right)^2.
$$

$$
A=25\pi\ \mathrm{m^2}.
$$

Avec l’eau de mer à $1\,025\ \mathrm{kg/m^3}$ et un courant de $2\ \mathrm{m/s}$, la puissance cinétique traversant le disque vaut

$$
P_{\mathrm{cin}}=\frac12\rho v^3 A.
$$

$$
P_{\mathrm{cin}}=\frac12\times1\,025\times2^3\times25\pi\ \mathrm{W}.
$$

$$
\boxed{P_{\mathrm{cin}}\approx322\ \mathrm{kW}}
$$

### Q2.2.2

> [!INDICATION]
> Suivre les transferts de la mer à la terre. Repérer l’étage qui crée une rotation et celui qui convertit cette rotation en électricité.

> [!INDICATION]
> Écrire chaque rendement sous forme décimale et calculer la fraction de puissance conservée après les quatre étages.

#### Solution

Le DR1 se complète dans l’ordre des transferts.

| Liaison | Nature de l’énergie |
| --- | --- |
| Courant marin → hélice | Hydraulique, cinétique |
| Hélice → génératrice | Mécanique, rotation |
| Génératrice → modulateur | Électrique |
| Modulateur → câbles | Électrique adaptée |
| Câbles → arrivée à terre | Électrique |

Les rendements des étages en série se multiplient.

$$
\eta_{\mathrm{glob}}=0{,}56\times0{,}90\times0{,}90\times0{,}985.
$$

$$
\boxed{\eta_{\mathrm{glob}}\approx44{,}68\ \%}
$$

> [!METHODE]
> L’entrée d’un étage est la sortie de l’étage précédent. Écrire successivement chaque puissance utile comme le produit de la puissance reçue par le rendement fait apparaître le produit des quatre rendements.

### Q2.2.3

> [!INDICATION]
> Reprendre la puissance traversant le disque et la fraction conservée à l’issue de la chaîne. Garder les valeurs intermédiaires avec plusieurs chiffres significatifs.

#### Solution

La puissance récupérable à terre est la puissance cinétique disponible multipliée par le rendement global.

$$
P_{\mathrm{terre}}=\eta_{\mathrm{glob}}P_{\mathrm{cin}}.
$$

$$
P_{\mathrm{terre}}\approx0{,}446796\times322\,013\ \mathrm{W}.
$$

$$
\boxed{P_{\mathrm{terre}}\approx144\ \mathrm{kW}}
$$

> [!PIEGE]
> Arrondir le rendement pour l’affichage est possible. Dans le calcul qui suit, conserver son produit décimal complet. Une puissance calculée pour un courant de 2 m/s décrit ce point de fonctionnement.

### Q2.2.4

> [!INDICATION]
> Pour chaque ligne du DR2, diviser l’énergie produite par le même besoin journalier.

> [!INDICATION]
> Vérifier aussi si les énergies du tableau suivent toutes la proportion attendue avec le nombre de machines.

#### Solution

Pour une consommation quotidienne moyenne de $84\,471\ \mathrm{kWh}$, la part couverte se calcule par

$$
t=100\ \%\times\frac{E_{\mathrm{produite}}}{E_{\text{consommée}}}.
$$

| Nombre d’hydroliennes | Énergie (kWh) | Part calculée |
| --- | ---: | ---: |
| 1 | 16 995 | **20,12 %** |
| 2 | 33 990 | **40,24 %** |
| 4 | 67 980 | **80,48 %** |
| 6, valeur imprimée au DR2 | 135 960 | 160,95 % |
| 6, six productions unitaires (retenu) | 101 970 | **120,72 %** |

La dernière énergie imprimée vaut huit fois la production unitaire, ce qui semble être une erreur de l’énoncé. En conservant l’hypothèse de productions unitaires identiques, six machines produiraient **101 970 kWh**, soit **120,72 %** de la consommation moyenne : c’est ce pourcentage qu’il faut reporter sur le DR2.

### Q2.2.5

> [!INDICATION]
> Traduire le seuil du cahier des charges en énergie minimale par jour, puis comparer avec la production des différentes tailles de ferme.

#### Solution

Le seuil de 70 % correspond à une production de

$$
E_{\mathrm{seuil}}=0{,}70\times84\,471\ \mathrm{kWh}.
$$

$$
E_{\mathrm{seuil}}=59\,129{,}7\ \mathrm{kWh}.
$$

Deux machines produisent $33\,990\ \mathrm{kWh}$. Même trois machines, avec $50\,985\ \mathrm{kWh}$, resteraient sous le seuil. Les quatre machines fournissent $67\,980\ \mathrm{kWh}$, soit $80{,}48\ \%$ du besoin moyen. **Entourer 4 sur le DR2.**

> [!METHODE]
> Lorsque les machines ont la même production journalière, diviser l’énergie exigée par la production unitaire et arrondir à l’entier supérieur. On obtient ici un besoin d’environ 3,48 machines avant l’arrondi.

### Q2.2.6

> [!INDICATION]
> Identifier la courbe de production associée au nombre de machines retenu. Pour chaque heure, lire sa hauteur et celle de la courbe de consommation.

> [!INDICATION]
> Partir de la ligne déjà remplie à 16 h pour retrouver la convention de signe. Déduire la contribution des groupes lorsqu’il manque de la puissance.

#### Solution

Surligner sur le DR2 **la courbe orange en tirets et points des quatre hydroliennes**, dont les plateaux atteignent $4\,000\ \mathrm{kW}$. La courbe de production passe alternativement au-dessus et au-dessous de la courbe rouge de consommation. À chaque heure, on soustrait la consommation à la production, puis on retient la puissance manquante si cet écart est négatif.

| Heure | Production (kW) | Consommation (kW) | Écart (kW) | Appoint des groupes (kW) |
| --- | ---: | ---: | ---: | ---: |
| 16 h | 4 000 | 3 000 | +1 000 | **0** |
| 6 h | ≈ 1 300 | ≈ 3 300 | ≈ −2 000 | **≈ 2 000** |
| 9 h | ≈ 4 000 | ≈ 3 100 | ≈ +900 | **0** |
| 11 h | ≈ 3 400 | ≈ 4 000 | ≈ −600 | **≈ 600** |

**Les groupes couvrent le déficit instantané : l’hydrolienne et les groupes sont complémentaires, leur somme devant couvrir la consommation à chaque instant.** Sans stockage électrique, un excédent ne peut couvrir un déficit ultérieur. Il peut être valorisé sur place, par exemple pour chauffer de l’eau, ou la production peut être limitée.

> [!METHODE]
> Si la production dépasse la demande, on relève un excédent et les groupes restent à l’arrêt dans le bilan. Si elle passe sous la demande, l’appoint est l’opposé de l’écart. Le seuil journalier de la question précédente s’applique à une somme de productions sur une journée.

**Partie 2.3 — Assurer l’ancrage de l’hydrolienne**

**Rappel de cours.** Pour une force d’appui perpendiculaire à la surface, la pression moyenne s’obtient en divisant l’intensité de la force par l’aire de contact. Un pascal vaut un newton par mètre carré. Pour utiliser l’abaque, il faut ensuite exprimer cette aire dans l’unité de l’axe vertical.

### Q2.3.1

> [!INDICATION]
> Dans le tableau 5 du DT5, repérer la composante liée à l’axe vertical et son signe pour chacun des trois pieds.

#### Solution

| Pied | Composante verticale de la force exercée sur le sol |
| --- | ---: |
| Arrière | **−1 500 kN** |
| Avant droit | **−750 kN** |
| Avant gauche | **−750 kN** |

Les signes lus dans le DT5 correspondent à des forces dirigées vers le bas.

### Q2.3.2

> [!INDICATION]
> Chercher quel pied s’enfonce le moins à résistance du sol identique. Utiliser la force d’appui en valeur absolue.

> [!INDICATION]
> Convertir l’empreinte dans l’unité du DR3, puis partir de l’axe des ordonnées pour atteindre la courbe.

#### Solution

L’effort d’appui est minimal pour chacun des deux pieds avant. Cela donne la plus petite empreinte et, puisque la courbe du DR3 est croissante, le plus faible enfoncement, ce qui en fait le cas le plus défavorable pour l’accroche. Avec une résistance du sol de $25\ \mathrm{MPa}$,

$$
S=\frac{|F_z|}{R_{\mathrm{sol}}}.
$$

$$
S=\frac{750\times10^3}{25\times10^6}\ \mathrm{m^2}.
$$

$$
S=0{,}030\ \mathrm{m^2}.
$$

Cette empreinte vaut $30\,000\ \mathrm{mm^2}$. Sur le DR3, on rejoint la courbe à cette ordonnée, puis on projette le point sur l’axe des profondeurs. On lit **environ 17 à 18 cm**, au-delà des 15 cm requis. **L’accroche lors de la pose est validée.**

> [!PIEGE]
> Un mètre carré contient un million de millimètres carrés. Sur l’abaque, l’aire est en ordonnée et la profondeur en abscisse.

**Partie 2.4 — Surveillance du bon positionnement de l’hydrolienne**

**Rappel de cours.** Une boucle de courant représente la grandeur mesurée par l’intensité qui circule. Une borne basse strictement positive laisse des valeurs électriques disponibles pour détecter un défaut de liaison.

### Q2.4.1

> [!INDICATION]
> Comparer les colonnes du DT6 selon la sensibilité aux parasites et la possibilité de détecter la coupure d’un câble.

> [!INDICATION]
> Pour les sorties en courant, rechercher celle dont toute la plage de mesure reste au-dessus de la valeur observée en circuit ouvert.

#### Solution

On choisit **une sortie analogique en courant de 4 à 20 mA**. Selon le DT6, elle est peu sensible aux parasites de la génératrice et convient aux liaisons longues. Le minimum normal de mesure correspond à 4 mA. Un courant nul peut donc signaler une rupture de liaison, même quand la grandeur mesurée est à son minimum.

> [!METHODE]
> Dans une gamme d’inclinaison symétrique, l’angle nul se situe au milieu de la plage de mesure. Les 4 mA codent la borne basse de cette plage.

### Q2.4.2

> [!INDICATION]
> Vérifier la nature de la sortie et le nombre d’axes dans la fiche du DT6. Mettre ces deux caractéristiques en regard de l’angle à surveiller.

#### Solution

**La référence IS1AxxP18 convient.** Le capteur mesure l’inclinaison selon un axe, ce qui suffit pour surveiller l’angle d’assiette. Il offre la sortie en courant de 4 à 20 mA retenue en Q2.4.1.

**Partie 2.5 — Organisation matérielle du dispositif de communication**

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Le masque indique quels bits constituent le préfixe du sous-réseau. Les bits restants identifient les hôtes et servent aussi à former les deux adresses réservées du bloc.

### Q2.5.1

> [!INDICATION]
> Comparer les distances maximales du tableau 2 avec la longueur de la liaison entre l’hydrolienne et le poste de contrôle.

#### Solution

La distance à couvrir est de 2 km. Le tableau 2 donne 100 m pour les liaisons en cuivre et 550 m pour la fibre multimode. **La fibre optique monomode** permet une communication bidirectionnelle simultanée sur une distance allant jusqu’à 5 km. Elle couvre donc les 2 km demandés.

### Q2.5.2

> [!INDICATION]
> Lire le nombre de bits du préfixe sur le DT7. Écrire les 32 bits du masque par groupes de huit, puis convertir chaque groupe en décimal.

#### Solution

Le DT7 indique un préfixe $/29$. Le masque comporte trois octets à $255$ et un dernier octet binaire $11111000$, de valeur $128+64+32+16+8$, soit $248$. Le masque décimal est **255.255.255.248**.

### Q2.5.3

> [!INDICATION]
> Prendre l’adresse d’une machine du sous-réseau. Sous chaque bit de l’adresse, placer le bit du masque et appliquer la règle du ET logique.

#### Solution

On applique un **ET logique bit à bit** entre l’adresse IP de l’hydrolienne 1, $192.168.1.2$, et le masque trouvé.

| Octet | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Adresse IP | 11000000 | 10101000 | 00000001 | 00000010 |
| Masque | 11111111 | 11111111 | 11111111 | 11111000 |
| Résultat du ET | 11000000 | 10101000 | 00000001 | 00000000 |

L’adresse du réseau est **192.168.1.0/29**.

> [!METHODE]
> Le ET binaire conserve le bit d’adresse là où le masque vaut 1 et le met à 0 là où le masque vaut 0. Ici les trois premiers octets restent identiques et les trois derniers bits sont effacés.

### Q2.5.4

> [!INDICATION]
> Compter les combinaisons de bits d’hôte, puis retirer les deux adresses réservées. Compter ensuite tous les matériels qui doivent avoir une adresse propre.

> [!INDICATION]
> Examiner l’adresse du serveur sur le schéma et vérifier qu’elle appartient à la plage utilisable.

#### Solution

Le préfixe $/29$ laisse trois bits d’hôte, donc huit adresses. On réserve $192.168.1.0$ pour le réseau et $192.168.1.7$ pour la diffusion. Il reste six adresses d’hôte, de $192.168.1.1$ à $192.168.1.6$. Le routeur et le serveur occupent deux de ces places. **Ce sous-réseau peut donc accueillir au plus quatre hydroliennes.**

Le DT7 attribue au serveur l’adresse de diffusion $192.168.1.7$. Pour rétablir l’adressage local des quatre machines et du serveur, celui-ci doit employer **192.168.1.1/29**, seule adresse d’hôte libre.

> [!PIEGE]
> Les bits d’hôte tous à 1 forment l’adresse de diffusion. Une adresse située dans le bloc de huit peut donc être indisponible pour un équipement.

**Partie 2.6 — Montage de la nacelle sur l’embase en toute sécurité**

**Rappel de cours.** Pour un solide en équilibre, la résultante des forces et celle de leurs moments sont nulles. Sous trois forces non parallèles, leurs supports doivent être concourants et leurs vecteurs se placent bout à bout dans un triangle fermé.

### Q2.6.1

> [!INDICATION]
> Utiliser la relation entre poids et masse. La valeur de l’accélération donnée suppose une masse exprimée en kilogrammes.

#### Solution

La masse de la nacelle vaut $90\,000\ \mathrm{kg}$. L’intensité de son poids vaut

$$
P=mg.
$$

$$
P=90\,000\times9{,}81\ \mathrm{N}.
$$

$$
\boxed{P=882\,900\ \mathrm{N}}
$$

### Q2.6.2

> [!INDICATION]
> Isoler la nacelle. Placer l’action de la pesanteur au centre de gravité et les actions des liaisons aux points d’ancrage.

#### Solution

Sur le DR4, tracer les supports $(AC)$ et $(BC)$ en reliant les points d’ancrage $A$ et $B$ au point $C$. Les élingues tirent la nacelle vers $C$. La troisième action est le poids, vertical et dirigé vers le bas.

| Action sur la nacelle | Point d’application | Support | Sens | Intensité |
| --- | --- | --- | --- | ---: |
| Poids | $G$ | Verticale passant par $G$ | Vers le bas | 882 900 N |
| Traction gauche | $A$ | $(AC)$ | De $A$ vers $C$ | ≈ 460 000 N |
| Traction droite | $B$ | $(BC)$ | De $B$ vers $C$ | ≈ 460 000 N |

Les intensités des tractions se lisent par la construction de Q2.6.3.

### Q2.6.3

> [!INDICATION]
> Commencer le triangle des forces par le seul vecteur connu en direction, en sens et en intensité.

> [!INDICATION]
> À chacune des extrémités de ce vecteur, reporter l’un des deux autres supports par des parallèles, puis mesurer les côtés obtenus.

#### Solution

L’équilibre de la nacelle impose

$$
\vec P+\vec F_A+\vec F_B=\vec 0.
$$

À l’échelle de $150\ \mathrm{kN}$ par centimètre, tracer le poids verticalement vers le bas sur $5{,}89\ \mathrm{cm}$. Par sa pointe, tracer une parallèle à $(AC)$. Par son origine, tracer une parallèle à $(BC)$. Leur intersection ferme le triangle des forces. Les sens sont donnés par le parcours du triangle. Les supports sont symétriques par rapport à la verticale, d’où deux tractions de longueurs voisines de 3 cm. La lecture retenue donne **environ 460 kN de chaque côté**.

> [!METHODE]
> Le dessin de la nacelle sert à déterminer les supports et les sens. Dans le triangle des forces, les vecteurs sont translatés parallèlement à leurs supports. Mesurer leurs longueurs sur ce triangle, puis appliquer l’échelle.

### Q2.6.4

> [!INDICATION]
> Repérer dans la formule donnée le facteur de partage entre les élingues et celui qui corrige leur inclinaison par rapport à la verticale.

#### Solution

Pour les quatre élingues réelles, la relation donnée par l’énoncé conduit à

$$
F_{\text{élingue}}=\frac{F_A}{2\cos 15^\circ}.
$$

$$
F_{\text{élingue}}\approx\frac{460}{2\cos 15^\circ}\ \mathrm{kN}.
$$

$$
\boxed{F_{\text{élingue}}\approx238\ \mathrm{kN}}
$$

> [!PIEGE]
> Les 15° interviennent dans le modèle des quatre élingues réelles. Pour la construction plane précédente, utiliser les directions tracées sur le DR4.

### Q2.6.5

> [!INDICATION]
> Choisir le coefficient indiqué pour le lieu de manutention. Rechercher ensuite dans le DT8 la première charge limite qui atteint le minimum requis.

#### Solution

Le levage se fait à terre, donc en extérieur. La charge limite de travail à exiger par élingue se calcule avec le coefficient 3.

$$
F_{\text{exigée}}=3F_{\text{élingue}}.
$$

$$
F_{\text{exigée}}\approx714\ \mathrm{kN}.
$$

D’après le DT8, la GPL 50 est limitée à $500\ \mathrm{kN}$. **La GPL 80, de charge limite de travail égale à 800 kN, est la première référence admissible.**

## Bilan

- Pour un bilan électrique, identifier d’abord l’échelle temporelle. Comparer en TWh ou kWh sur une période, et en MW ou kW pour un besoin instantané. Pour calculer les pertes, convertir les dimensions du conducteur avant de multiplier la dissipation par le nombre de phases.
- Pour dimensionner une installation, isoler le critère du cahier des charges, établir le bilan du point de fonctionnement et appliquer les rendements en série. Sur une courbe horaire, lire production et consommation à la même abscisse avant de calculer l’appoint.
- Pour exploiter un dossier technique, contrôler les valeurs par un ordre de grandeur. Les productions unitaires, les adresses réservées et les unités d’un abaque permettent ici de détecter plusieurs incohérences.
- Pour refaire les questions de statique, reconstruire le polygone des forces avant de calculer la traction par élingue. Arrondir selon la précision du tracé, puis comparer la charge majorée aux références du catalogue.
