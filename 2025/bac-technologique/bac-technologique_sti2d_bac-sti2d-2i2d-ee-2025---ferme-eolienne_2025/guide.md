# Bac technologique STI2D — bac STI2D 2I2D EE 2025 - Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9535ad788b093bf733110be52941fb7fd9763105#diff-f2f70644747b02cb7db8cff661488937036cdeb36c6ad6d3bf2353060e7ff417) |

## Présentation du sujet

L’épreuve 2I2D du 18 juin 2025, enseignement spécifique Énergies et environnement, dure 4 h. Elle porte sur un parc de cinq éoliennes de 2,4 MW chacune. La partie commune (12 points, 2 h 30 indicatives) étudie le choix de l’implantation, la production annuelle, le financement, la chaîne de puissance, la résistance du mât et la télésurveillance. La partie spécifique (8 points, 1 h 30 indicative) étudie le point de fonctionnement, l’orientation de la nacelle et le couplage au réseau. Les deux parties sont indépendantes et se traitent sur des copies séparées.

Pour une première lecture, repérer les documents utiles à chaque partie. Les calculs d’énergie annuelle (Q2.1 à Q2.3), de sécurité (Q5.3 et Q5.4) et de conversion de vitesse (QA.2, QA.3 et QC.1 à QC.3) reposent sur des relations courtes. Garder du temps pour tracer au compas sur le DR1 et pour reporter les points de fonctionnement et les changements d’état sur les documents réponses. Pour une question bloquante, lire une indication, essayer le tracé ou le calcul, puis consulter la solution.

## Partie commune

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

Une carte à l’échelle représente les distances par des longueurs proportionnelles. Le cercle, centré sur l’éolienne, matérialise la limite de recul dans toutes les directions. Pour un lieu à vérifier, la distance se mesure en ligne droite sur le plan. La pondération s’utilise après cette vérification, car le recul minimal est une condition à satisfaire pour chaque éolienne.

### Q1.1

> [!INDICATION]
> La distance réglementaire doit être contrôlée dans toutes les directions autour d’une éolienne. Quel tracé délimite la zone à vérifier ?

> [!INDICATION]
> Diviser la distance réglementaire par la longueur représentée par la barre d’échelle, puis convertir ce rapport en ouverture de compas.

#### Solution

Sur chaque plan du DR1, mesurer la longueur $\ell_{200}$ de la barre représentant 200 m. Le rayon à ouvrir au compas est donné par la relation suivante.

$$
r_{\mathrm{plan}}=\frac{500}{200}\ell_{200}
$$

Tracer six cercles dans le projet 1 et cinq dans le projet 2, chacun centré sur le symbole de l’éolienne correspondante, avec ce même rayon de 2,5 barres d’échelle. **Aucune habitation figurée sur le DR1 ne se trouve à l’intérieur de ces cercles. Les deux projets respectent la distance minimale de 500 m.**

> [!METHODE]
> Conserver la barre d’échelle du plan comme étalon de tracé. Une impression agrandie change les longueurs sur le papier dans le même rapport, ce qui garde la construction valable.

### Q1.2

> [!INDICATION]
> Pour chaque critère du DT1, repérer si l’implantation augmente ou réduit l’impact étudié.

> [!INDICATION]
> Sur chaque ligne du DR2, faire le total des signes attribués, avec le même poids pour tous les critères.

#### Solution

Chaque critère favorable vaut $+1$ et chaque critère défavorable vaut $-1$. Pour le projet 1, seuls C1.2 (absence d’implantation en zone à enjeu écologique) et C1.5 (compatibilité avec les pratiques agricoles) sont favorables. Le DT1 présente les sept critères du projet 2 comme favorables.

| Projet 1 | C1.1 | C1.2 | C1.3 | C1.4 | C1.5 | C1.6 | C1.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |

| Projet 2 | C2.1 | C2.2 | C2.3 | C2.4 | C2.5 | C2.6 | C2.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

> [!PIEGE]
> Lire chaque critère en entier. Par exemple, l’expression « zone à enjeu écologique » figure dans la description d’une implantation qui évite cette zone. Le signe traduit l’effet du projet décrit dans la phrase.

### Q1.3

> [!INDICATION]
> Vérifier d’abord si chacun des deux projets peut être retenu au vu du recul minimal. Parmi les projets admissibles, lequel obtient le meilleur bilan multicritère ?

#### Solution

**Le projet 2 est le plus pertinent.** Les deux implantations satisfont la contrainte des 500 m, et le projet 2 obtient le meilleur score. Avec cinq éoliennes, une ligne plus courte et une éolienne décalée vers le nord, il réduit l’emprise au sol, l’effet barrière pour les oiseaux et l’impact visuel au sud-est. Les machines sont aussi plus éloignées du cours d’eau et des zones humides.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

Une puissance est un débit d’énergie. Pour une puissance constante ou moyenne, l’énergie sur une durée $\Delta t$ s’obtient par $E=P\,\Delta t$. Avec des MW et des heures, le résultat est en MWh. Le facteur de charge compare deux énergies sur la même durée. On peut aussi le lire comme le rapport de la puissance moyenne à la puissance nominale du parc.

### Q2.1

> [!INDICATION]
> Relever le facteur de charge de la filière éolienne dans le DT2 et calculer la durée annuelle en heures.

> [!INDICATION]
> Calculer l’énergie que donnerait le parc à puissance nominale durant toutes ces heures, puis tenir compte du facteur de charge.

#### Solution

Le facteur de charge éolien du DT2 est $f_c=0{,}22$. Pour cinq éoliennes de puissance nominale unitaire $P_{\mathrm{nom}}$, la production sur les 8 760 h d’une année de 365 jours est donnée par le facteur de charge appliqué à l’énergie nominale.

$$
E_{\mathrm{an}}=f_c\,(5P_{\mathrm{nom}})\,\Delta t
$$

$$
E_{\mathrm{an}}=0{,}22\times(5\times2{,}4\ \mathrm{MW})\times8\,760\ \mathrm{h}
$$

$$
\boxed{E_{\mathrm{an}}=23\,126{,}4\ \mathrm{MWh}}
$$

> [!PIEGE]
> Le facteur de charge s’écrit sous forme décimale dans le produit. Il tient déjà compte de l’écart entre la production annuelle réelle et le fonctionnement à pleine puissance sur toute l’année.

### Q2.2

> [!INDICATION]
> Choisir une même unité pour l’énergie du parc et celle d’un foyer. Quelle opération donne le nombre de consommations annuelles équivalentes ?

#### Solution

Le nombre de foyers équivalents est le quotient de la production annuelle par la consommation annuelle moyenne $E_{\mathrm{foyer}}$.

$$
n=\frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}
$$

$$
n=\frac{23\,126\,400\ \mathrm{kWh}}{3\,200\ \mathrm{kWh}}
$$

$$
\boxed{n=7\,227}
$$

La production correspond donc à la consommation annuelle d’environ **7 200 foyers**, hors eau chaude sanitaire et chauffage.

### Q2.3

> [!INDICATION]
> Comparer les besoins des 7 000 foyers et la production sur la même durée. Relier ensuite cette énergie renouvelable à la production d’origine fossile qu’elle peut remplacer.

#### Solution

Sur le périmètre retenu, les 7 000 foyers consomment annuellement l’équivalent de 22 400 MWh d’après le calcul suivant.

$$
E_{\mathrm{communes}}=7\,000\times 3{,}2\ \mathrm{MWh}
$$

**La production du projet dépasse leurs besoins annuels pour les usages considérés.** L’électricité injectée est renouvelable et peut éviter des émissions de gaz à effet de serre lorsqu’elle se substitue à de l’électricité d’origine fossile. Cette comparaison porte sur une année et la puissance disponible varie avec le vent.

> [!METHODE]
> Une comparaison en MWh annuels répond à une question de bilan. Pour dire si la production suffit à chaque instant, il faudrait comparer des profils de production et de consommation au fil du temps.

## Partie 3 — Ce projet est-il économiquement viable ?

Un investissement intervient au début du projet. Les frais annuels et les recettes annuelles font évoluer deux cumuls. Si leur montant annuel est constant, les cumuls sont représentés par des droites. L’ordonnée à l’origine rend compte de l’investissement et la pente traduit le montant annuel. La valeur où le solde cumulé s’annule est le temps de retour sur investissement du modèle.

### Q3.1

> [!INDICATION]
> Repérer dans le DT3 les trois bases de calcul. L’une dépend des kW installés, l’autre de l’investissement et la troisième des MWh vendus.

> [!INDICATION]
> Calculer d’abord pour le parc entier, puis convertir les montants obtenus en k€.

#### Solution

Avec $I_0$ l’investissement initial, $M_{\mathrm{an}}$ le coût annuel d’exploitation, d’entretien et de maintenance, et $R_{\mathrm{an}}$ la recette annuelle, les données du DT3 donnent les relations suivantes.

$$
I_0=P_{\text{installée}}\times\text{coût par kW installé}
$$

$$
M_{\mathrm{an}}=0{,}03 I_0
$$

$$
R_{\mathrm{an}}=E_{\mathrm{vendue}}\times\text{prix par MWh}
$$

| Poste du DR3 | Application numérique en euros | Montant |
|---|---|---:|
| Investissement initial | 12 000 kW × 1 500 €/kW | **18 000 k€** |
| Exploitation, entretien et maintenance | 0,03 × 18 000 000 € | **540 k€ par an** |
| Recette d’électricité | 25 000 MWh × 100 €/MWh | **2 500 k€ par an** |

> [!PIEGE]
> Le tarif d’installation s’applique aux kW et le prix de vente aux MWh. Partir de 12 MW impose donc une conversion pour l’investissement. La production à utiliser pour les recettes est l’estimation fixée dans la partie 3.

### Q3.2

> [!INDICATION]
> Se placer à l’année zéro et déterminer ce que le projet a déjà dépensé ou encaissé.

> [!INDICATION]
> Ajouter le coût de maintenance et les ventes année après année. Deux points par série suffisent pour tracer une droite.

#### Solution

Sur le DR4, l’abscisse $t$ est le temps en années. Les ordonnées sont les dépenses et les recettes cumulées en k€. Les dépenses démarrent à l’investissement initial et augmentent chaque année du coût de maintenance.

$$
D(t)=18\,000+540t
$$

Les recettes démarrent à l’origine et augmentent du montant annuel des ventes.

$$
R(t)=2\,500t
$$

| Année | Dépenses, en k€ (pointillés) | Recettes, en k€ (trait plein) |
|---:|---:|---:|
| 0 | 18 000 | 0 |
| 5 | 20 700 | 12 500 |
| 9 | 22 860 | 22 500 |
| 10 | 23 400 | 25 000 |
| 15 | 26 100 | 37 500 |

**Tracer la droite des dépenses en pointillés et celle des recettes en trait plein.**

> [!METHODE]
> La pente d’une droite se lit comme le changement d’ordonnée sur une année. Prendre deux années suffisamment espacées réduit l’effet des imprécisions de tracé.

### Q3.3

> [!INDICATION]
> Repérer l’intersection des deux tracés et lire son abscisse.

> [!INDICATION]
> Pour affiner la lecture, chercher au bout de combien de temps les recettes annuelles, après paiement de la maintenance, couvrent l’investissement. Comparer cette durée à la vie du projet.

#### Solution

Le projet atteint le seuil de rentabilité à l’intersection des deux droites, quand la marge annuelle cumulée couvre l’investissement initial.

$$
t_*=\frac{I_0}{R_{\mathrm{an}}-M_{\mathrm{an}}}
$$

$$
t_*=\frac{18\,000}{2\,500-540}\ \mathrm{ans}
$$

$$
\boxed{t_*\approx 9{,}2\ \mathrm{ans}}
$$

**L’installation devient rentable dans sa dixième année d’exploitation.** Le seuil est atteint bien avant la fin de vie de 25 ans. Avec les recettes et frais constants retenus, le bilan à 25 ans est positif de 31 000 k€.

> [!METHODE]
> Soustraire les coûts annuels des recettes annuelles donne une marge en k€ par an. Diviser un capital en k€ par cette marge donne un temps en années. Pour indiquer le premier bilan annuel bénéficiaire, comparer les deux années entières qui entourent le point d’équilibre.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Suivre la chaîne de puissance depuis la ressource jusqu’à la sortie permet de repérer les conversions. Un organe peut modifier les caractéristiques d’une puissance en conservant sa forme. Un multiplicateur adapte par exemple la vitesse et le couple d’un mouvement de rotation. Une chaîne comporte aussi des capteurs et des commandes, dont les liaisons transportent des informations.

La forme énergétique (mécanique, électrique, etc.) décrit la manière dont l’énergie se manifeste. Le statut dépend de l’étape considérée. Une énergie primaire est prélevée dans la nature, une énergie secondaire est issue d’une conversion, une énergie finale est livrée à l’usager et une énergie utile correspond à ce que l’équipement fournit pour l’usage recherché.

### Q4.1

> [!INDICATION]
> À chaque étiquette du DR5, identifier ce qui transmet la puissance, un arbre en mouvement ou une liaison électrique.

#### Solution

| Étiquette en trait plein au-dessus du flux principal (DR5) | Forme d’énergie |
|---|---|
| À la sortie du rotor, avant l’arbre principal | **Mécanique** |
| À la sortie du multiplicateur, vers la génératrice | **Mécanique** |
| À la sortie de la génératrice, vers le convertisseur | **Électrique** |

La forme reste électrique après le convertisseur et après le transformateur.

> [!METHODE]
> Sur une chaîne de rotation, on peut décrire une puissance mécanique par le couple et la vitesse angulaire. Après la conversion par la génératrice, ce sont des grandeurs électriques, par exemple la tension et le courant, qui caractérisent le transfert.

### Q4.2

> [!INDICATION]
> Repérer où se situent A et B par rapport à la ressource naturelle, aux conversions dans l’éolienne et à la livraison à l’usager.

#### Solution

**Au point A, l’énergie du vent est primaire.** Elle provient directement d’une ressource naturelle. **Au point B, l’électricité en sortie de l’éolienne est une énergie secondaire.** Elle résulte de la conversion et entre dans le réseau électrique.

### Q4.3

> [!INDICATION]
> Suivre la voie qui relie l’entrée A à la sortie B en passant par les blocs de conversion et d’adaptation.

> [!INDICATION]
> Pour les informations, relever les mesures et les liaisons qui ont l’unité de contrôle-commande comme extrémité.

#### Solution

- **En rouge** — suivre A (vent) → rotor et pales → arbre principal → multiplicateur (train épicycloïdal puis train classique) → génératrice asynchrone → convertisseur → transformateur → B (réseau électrique).
- **En vert** — repasser les deux liaisons de mesure de position angulaire des pales et de la nacelle vers l’unité de contrôle-commande, ainsi que les liaisons fines reliant cette unité au groupe hydraulique, au système de lubrification, au convertisseur et au transformateur.

> [!PIEGE]
> Repérer l’origine et l’arrivée de chaque liaison sur le DR5. Les branches de puissance du groupe hydraulique et du système de lubrification alimentent des fonctions auxiliaires. Le rouge demandé suit le chemin principal jusqu’au réseau et le vert suit les échanges d’information.

### Q4.4

> [!INDICATION]
> Utiliser la vitesse du vent comme abscisse. Lire la puissance en reportant l’intersection avec la courbe sur l’axe vertical.

#### Solution

Sur le DR6, partir de l’abscisse 5,5 m·s⁻¹, monter jusqu’à la courbe, puis projeter l’intersection sur l’axe des ordonnées. La lecture à l’entrée d’une éolienne donne la valeur suivante.

$$
\boxed{P_v\approx 1\,000\ \mathrm{kW}}
$$

### Q4.5

> [!INDICATION]
> Associer les cases de rendement du DR5 aux composants nommés dans le tableau du DT4.

#### Solution

Les cinq cases grisées du DR5 reprennent les rendements du DT4.

| Bloc | Rendement |
|---|---:|
| Pales $\eta_p$ | **80 %** |
| Multiplicateur $\eta_m$ | **85 %** |
| Génératrice $\eta_g$ | **90 %** |
| Convertisseur $\eta_c$ | **99 %** |
| Transformateur $\eta_t$ | **95 %** |

### Q4.6

> [!INDICATION]
> Exprimer le rendement d’un bloc comme le rapport de sa puissance de sortie à sa puissance d’entrée et écrire ce rapport pour les blocs successifs.

> [!INDICATION]
> Appliquer le rendement global à la puissance du vent fournie pour une machine, puis passer de la puissance moyenne à une énergie annuelle.

#### Solution

Les cinq rendements de la chaîne de puissance se multiplient.

$$
\eta=\eta_p\eta_m\eta_g\eta_c\eta_t
$$

$$
\eta=0{,}80\times0{,}85\times0{,}90\times0{,}99\times0{,}95
$$

$$
\boxed{\eta\approx57{,}6\,\%}
$$

Avec une puissance moyenne du vent de 1 MW par éolienne, l’énergie électrique annuelle d’une machine est obtenue en multipliant la puissance électrique moyenne par la durée.

$$
E_{\text{éolienne}}=\eta\,\overline{P}_v\,\Delta t
$$

$$
E_{\text{éolienne}}=0{,}575586\times 1\ \mathrm{MW}\times 8\,760\ \mathrm{h}
$$

$$
\boxed{E_{\text{éolienne}}\approx5\,042\ \mathrm{MWh}}
$$

> [!METHODE]
> La sortie d’un bloc est l’entrée du suivant. Dans le produit des rapports, les puissances intermédiaires se simplifient. Il reste le rapport de la puissance électrique injectée à la puissance du vent. Garder les décimales du rendement jusqu’au calcul de l’énergie du parc.

### Q4.7

> [!INDICATION]
> Ramener l’énergie calculée pour une machine à l’échelle du parc. Comparer des productions annuelles dans la même unité.

#### Solution

$$
E_{\mathrm{parc}}=5 E_{\text{éolienne}}
$$

$$
\boxed{E_{\mathrm{parc}}\approx25\,211\ \mathrm{MWh\ par\ an}}
$$

L’écart par rapport aux 25 000 MWh annoncés est d’environ 211 MWh, soit 0,84 %. **L’estimation du bureau d’études est cohérente avec ce modèle.**

> [!PIEGE]
> La partie 2 utilise le facteur de charge régional. La partie 4 utilise une puissance moyenne de vent imposée et des rendements de composants. Chaque résultat s’interprète avec ses propres hypothèses. Le DR6 montre aussi que la puissance du vent varie de façon non linéaire avec sa vitesse.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

Pour une structure encastrée, une force transversale crée un moment qui tend à courber la structure. Dans un modèle simple, le moment de cette force à une section est le produit de la force par son bras de levier. En flexion, une face de la section est en traction et l’autre en compression. La limite élastique est une caractéristique du matériau, tandis que la contrainte maximale dépend notamment de la section et du chargement.

### Q5.1

> [!INDICATION]
> Comparer la direction des efforts du vent à l’axe du mât. Parmi les sollicitations proposées, laquelle explique la courbure ?

#### Solution

Le mât est encastré à sa base. Les efforts aérodynamiques sont principalement transversaux à son axe et créent un moment qui le courbe. **La sollicitation principale à retenir est la flexion.**

### Q5.2

> [!INDICATION]
> Pour une même force, comparer son bras de levier par rapport à plusieurs sections du mât. Relier ce raisonnement aux zones du DR7.

#### Solution

**Entourer la zone 1 sur le DR7, au pied du mât.** Près de l’encastrement, les efforts du vent agissent avec le plus grand bras de levier et le moment fléchissant est le plus élevé.

> [!METHODE]
> Sur une poutre encastrée chargée latéralement, le bras de levier se mesure entre la section analysée et la ligne d’action de la force. On peut ainsi repérer le pied comme une zone critique même si le dessin montre un déplacement plus visible au sommet.

### Q5.3

> [!INDICATION]
> Mettre en rapport la contrainte qui marque la limite élastique et la contrainte maximale de service. Vérifier que les unités se simplifient.

#### Solution

Le coefficient de sécurité est le rapport de la limite élastique à la contrainte maximale, exprimées dans la même unité.

$$
s=\frac{R_e}{\sigma_{\max}}
$$

$$
s=\frac{6{,}204\times10^8\ \mathrm{Pa}}{7{,}056\times10^7\ \mathrm{Pa}}
$$

$$
\boxed{s\approx 8{,}79}
$$

> [!PIEGE]
> Le coefficient de sécurité est sans unité. Au besoin, convertir les deux contraintes en MPa avant la division. Ici, la limite vaut 620,4 MPa et la contrainte maximale vaut 70,56 MPa.

### Q5.4

> [!INDICATION]
> Comparer le coefficient calculé au minimum demandé. Préciser dans la conclusion le chargement auquel s’applique le calcul.

#### Solution

Le coefficient de sécurité calculé, 8,79, dépasse le minimum exigé de 3. **Le mât est suffisamment dimensionné pour résister à la flexion sous le chargement étudié.**

### Q5.5

> [!INDICATION]
> Exploiter la marge de sécurité. Chercher un levier qui change la répartition de matière avec la hauteur et un autre qui porte sur le choix de l’acier.

> [!INDICATION]
> Pour le matériau, exprimer la limite élastique minimale à partir de la contrainte maximale et du coefficient exigé.

#### Solution

- **Adapter la géométrie à la flexion.** Adopter une forme conique avec une section plus importante au pied et plus faible vers le sommet, où le moment fléchissant est moindre. Vérifier les contraintes de la nouvelle géométrie.
- **Envisager une nuance d’acier moins coûteuse.** À géométrie et contraintes inchangées, choisir une limite élastique d’au moins trois fois la contrainte maximale, soit environ 212 MPa, puis vérifier que la marge de sécurité est conservée.

> [!METHODE]
> Le coefficient trouvé caractérise la géométrie et le matériau étudiés. Changer la section modifie la contrainte et impose de recalculer la marge. Le seuil de limite élastique obtenu à partir de la contrainte initiale concerne une géométrie et un chargement inchangés.

### Q5.6

> [!INDICATION]
> Calculer le volume économisé et le rapporter au volume de la solution de départ.

> [!INDICATION]
> Identifier ce que l’économie d’acier change pour les ressources mobilisées et pour le coût.

#### Solution

Le gain est calculé par rapport au volume de la solution cylindrique.

$$
g_V=\frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}}\times 100\,\%
$$

$$
g_V=\frac{34{,}7-27{,}78}{34{,}7}\times100\,\%
$$

$$
\boxed{g_V\approx19{,}9\,\%}
$$

Les piliers principalement concernés sont **l’environnemental** (moins de ressources et d’énergie mobilisées pour produire l’acier) et **l’économique** (moins de matière à acheter et à transporter).

> [!PIEGE]
> Dans une économie relative, le dénominateur est la quantité de référence. La formulation « par rapport à la solution cylindrique » désigne le volume cylindrique.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

Une adresse IPv4 compte 32 bits. Pour un préfixe /24, le masque comporte 24 bits à 1 suivis de 8 bits à 0. Les trois premiers octets de l’adresse identifient le réseau et le dernier identifie l’hôte. Dans un réseau de ce type, il faut réserver l’adresse du réseau et celle de diffusion. Pour interpréter un octet de données, on calcule sa valeur entière, puis on applique le facteur d’échelle ou la conversion définis par le protocole.

### Q6.1

> [!INDICATION]
> Appliquer le masque aux adresses côté LAN du routeur et du serveur. Quels octets doivent être communs aux cinq éoliennes ?

> [!INDICATION]
> Affecter un numéro d’hôte différent à chaque machine, en tenant compte des adresses déjà utilisées et réservées.

#### Solution

Sur le DR8, le serveur occupe l’adresse 210.119.73.5 et le routeur côté LAN occupe 210.119.73.1. Appliquer le masque 255.255.255.0 à chacune de ces adresses revient à conserver les trois premiers octets et à mettre le dernier à zéro. On obtient ainsi le réseau 210.119.73.0/24. Chaque éolienne doit recevoir une adresse d’hôte distincte sur ce même réseau. Une attribution possible est donnée ci-dessous.

| Éolienne | Adresse IPv4 |
|---|---|
| 1 | **210.119.73.2** |
| 2 | **210.119.73.3** |
| 3 | **210.119.73.4** |
| 4 | **210.119.73.6** |
| 5 | **210.119.73.7** |

> [!PIEGE]
> Le routeur a une interface du côté des éoliennes et une autre du côté du réseau étendu. Le préfixe à utiliser pour configurer les machines se lit sur l’interface LAN.

### Q6.2

> [!INDICATION]
> Compter les combinaisons de bits qui identifient les hôtes, puis retirer les adresses réservées et celles des appareils déjà présents.

#### Solution

Les huit bits d’hôte donnent $2^8$ combinaisons. Deux sont réservées, l’adresse du réseau (dernier octet à 0) et la diffusion (dernier octet à 255). Les cinq éoliennes, le routeur côté LAN et le serveur local utilisent sept adresses.

$$
\boxed{N_{\mathrm{restant}}=2^8-2-7}
$$

**Il reste 247 adresses d’hôte disponibles** sur le réseau représenté.

> [!METHODE]
> Lister d’abord les hôtes qui consomment une adresse. Les postes techniques de collecte et la passerelle font partie du décompte, au même titre que les éoliennes.

### Q6.3

> [!INDICATION]
> En partant de la droite, attribuer les poids $2^0$, $2^1$, $2^2$, etc. aux bits. Garder seulement les poids dont le bit vaut 1.

> [!INDICATION]
> Après avoir calculé l’entier transmis, utiliser la relation entre la valeur encodée et la valeur physique.

#### Solution

On additionne les poids des bits à 1 dans l’octet.

$$
N_{10}=2^6+2^5+2^3+2^0
$$

$$
\boxed{N_{10}=105}
$$

La valeur transmise est dix fois la vitesse réelle $n$.

$$
n=\frac{N_{10}}{10}
$$

$$
\boxed{n=10{,}5\ \mathrm{tr}\cdot\mathrm{min}^{-1}}
$$

### Q6.4

> [!INDICATION]
> Distinguer le rôle du réseau de chaque parc et celui de la liaison entre les parcs et le lieu de surveillance.

> [!INDICATION]
> Trouver la plus grande valeur physique codable et le pas entre deux codes voisins. Comparer ces deux grandeurs aux exigences.

#### Solution

Les vingt parcs représentent 100 éoliennes. Sur chaque site, le LAN dispose d’assez d’adresses pour cinq machines et le routeur relie le site au WAN. **Une supervision centralisée est possible en adressant le serveur ou les équipements de chaque site via son routeur.**

L’octet non signé code 256 valeurs, de 0 à 255. Avec dix unités de code par tour par minute, la plage est de 0 à 25,5 tr·min⁻¹ et le pas vaut 0,1 tr·min⁻¹. La vitesse maximale de 13,2 tr·min⁻¹ correspond au code 132. **Le codage couvre la plage jusqu’à 13,2 tr·min⁻¹ avec la résolution demandée.**

> [!METHODE]
> Vérifier séparément l’étendue de la grandeur codée et la finesse du pas. Les bits déterminent le nombre de valeurs disponibles et le facteur d’échelle détermine l’écart entre deux valeurs physiques consécutives.

## Partie spécifique — Énergies et environnement

## Partie A — La production d’énergie électrique de l’éolienne est-elle optimale ?

Un graphique à plusieurs courbes contient une variable portée en abscisse et un paramètre qui repère les courbes. Ici, à chaque vent fixé, la puissance mécanique dépend du réglage de la vitesse de rotation. Deux constructions seront comparées sur le même graphique, une recherche de maximum courbe par courbe et une lecture à une abscisse commune.

Pour exprimer une vitesse de rotation en rad·s⁻¹, il faut convertir à la fois les tours en radians et les minutes en secondes. Un multiplicateur augmente la vitesse entre l’arbre lent et l’arbre rapide. Son rapport s’applique aux vitesses de rotation exprimées dans la même unité.

### QA.1

> [!INDICATION]
> Lire les deux axes et chercher la grandeur qui change dans les étiquettes portées par les courbes.

#### Solution

**Le paramètre qui distingue les courbes est la vitesse $V$ du vent**, en m·s⁻¹. Chaque courbe du DRS1 donne la puissance mécanique sur l’arbre lent en fonction de sa vitesse angulaire $\omega_L$ pour une valeur fixe de $V$.

### QA.2

> [!INDICATION]
> Écrire le rapport de multiplication avec la vitesse de la sortie et celle de l’entrée. Laquelle est à isoler ?

#### Solution

Le multiplicateur impose un rapport $m$ entre la vitesse de l’arbre rapide et celle de l’arbre lent.

$$
N_L=\frac{N_R}{m}
$$

$$
N_L=\frac{1\,500}{114{,}6}\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

$$
\boxed{N_L\approx 13{,}09\ \mathrm{tr}\cdot\mathrm{min}^{-1}}
$$

### QA.3

> [!INDICATION]
> Convertir les tours en radians et les minutes en secondes dans la vitesse calculée à la question précédente.

> [!INDICATION]
> Prendre cette abscisse sur le DRS1, choisir la courbe correspondant au vent donné et lire son ordonnée.

#### Solution

Un tour vaut $2\pi$ radians et une minute dure 60 secondes.

$$
\omega_L=\frac{2\pi N_L}{60}
$$

$$
\omega_L=\frac{2\pi}{60}\times\frac{1\,500}{114{,}6}\ \mathrm{rad}\cdot\mathrm{s}^{-1}
$$

$$
\boxed{\omega_L\approx1{,}37\ \mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

Sur le DRS1, placer le point de la courbe $V=11\ \mathrm{m}\cdot\mathrm{s}^{-1}$ situé à cette abscisse. **On lit environ 2,4 MW à l’ordonnée**, ce qui retrouve la valeur indiquée dans cette partie. La courbe représente la puissance mécanique sur l’arbre lent.

> [!PIEGE]
> Nommer la grandeur lue sur l’axe vertical. DRS1 donne une puissance mécanique à l’entrée du multiplicateur. La détermination de la puissance électrique livrée au réseau demanderait un bilan de la chaîne en aval.

### QA.4

> [!INDICATION]
> Sur chacune des courbes, chercher le point dont l’ordonnée est la plus haute. Reporter seulement les ordonnées dans le tableau DRS2.

#### Solution

Pour chaque vitesse de vent, reporter l’ordonnée du sommet de la courbe correspondante du DRS1 dans le DRS2.

| Vitesse du vent (m·s⁻¹) | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| **Puissance mécanique maximale lue (MW)** | **1,04** | **1,48** | **1,95** | **2,53** | **3,2** | **4,0** |

> [!METHODE]
> Les graduations de puissance sont espacées de 0,5 MW. Repérer les graduations qui encadrent chaque sommet puis interpoler visuellement. La lecture d’un maximum aplati admet une incertitude sur son abscisse et son ordonnée.

### QA.5

> [!INDICATION]
> Pour chaque sommet trouvé à la question précédente, identifier maintenant son abscisse sur le DRS3. Marquer les sommets sur leurs courbes respectives.

#### Solution

Sur le DRS3, marquer le sommet de chacune des six courbes. Les coordonnées à reporter sont des lectures graphiques.

| Vent (m·s⁻¹) | $\omega_L$ au sommet (rad·s⁻¹) | Puissance mécanique maximale (MW) |
|---:|---:|---:|
| 8 | 1,28 | 1,04 |
| 9 | 1,34 | 1,48 |
| 10 | 1,39 | 1,95 |
| 11 | 1,47 | 2,53 |
| 12 | 1,50 | 3,2 |
| 13 | 1,56 | 4,0 |

### QA.6

> [!INDICATION]
> La vitesse de rotation donnée est commune à toutes les courbes. Quel tracé permet de trouver tous les points qui ont cette même abscisse ?

#### Solution

Tracer la verticale d’abscisse $\omega_L=1{,}37\ \mathrm{rad}\cdot\mathrm{s}^{-1}$ sur le DRS3 et marquer les six intersections. Les ordonnées lues sont les suivantes.

| Vent (m·s⁻¹) | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| **Puissance mécanique à vitesse angulaire constante (MW)** | **0,95** | **1,46** | **1,95** | **2,4** | **2,97** | **3,43** |

> [!METHODE]
> Pour comparer les deux séries, on peut marquer les sommets avec des croix et les points à vitesse imposée avec des ronds. Les deux marques restent sur la courbe correspondant au même vent.

### QA.7

> [!INDICATION]
> Sur une même courbe, comparer le sommet et le point trouvé à vitesse fixe. Chercher un cas où ils se rapprochent et un cas où l’écart de puissance se voit nettement.

#### Solution

À 8 et 9 m·s⁻¹, les sommets sont à gauche de la verticale d’abscisse 1,37 rad·s⁻¹. À 10 m·s⁻¹, le point de fonctionnement est très proche du sommet. De 11 à 13 m·s⁻¹, les sommets sont à droite de la verticale. À 13 m·s⁻¹, on lit environ 3,43 MW à vitesse fixe, contre 4,0 MW au sommet vers 1,56 rad·s⁻¹. **Pour maximiser la puissance à chaque vitesse de vent, il faut ajuster la vitesse de rotation.**

> [!METHODE]
> Pour défendre une conclusion de lecture graphique, citer un point de fonctionnement et le sommet de sa propre courbe, avec la vitesse du vent et les deux puissances. La puissance gagnée se lit comme l’écart vertical entre ces deux ordonnées.

## Partie B — Quel dispositif permet d’améliorer la production d’énergie ?

Dans une boucle de position, on compare la consigne et la mesure. La girouette donne la consigne et la position de la nacelle revient au comparateur. Le correcteur demande un sens de rotation quand la condition de départ est franchie. La position mesurée évolue sous l’action des motoréducteurs et l’écart change à son tour.

Un diagramme d’état associe une commande à chaque état. Une transition se lit dans le sens de la flèche et se produit quand sa condition est vraie. Pour tracer une commande dans le temps, partir de l’état initial et suivre une seule transition à la fois.

### QB.1

> [!INDICATION]
> Identifier l’angle qui joue le rôle de consigne et l’angle mesuré de la nacelle. Respecter l’ordre de la soustraction.

#### Solution

L’écart est la consigne de position $\theta_g$ diminuée de la position mesurée $\theta_n$.

$$
e=\theta_g-\theta_n
$$

$$
e=28^\circ-15^\circ
$$

$$
\boxed{e=13^\circ}
$$

### QB.2

> [!INDICATION]
> Utiliser le seuil pour décider du départ et le signe de l’écart pour choisir le sens.

> [!INDICATION]
> Appliquer la condition de retour à l’arrêt pour déterminer l’angle total à parcourir, puis utiliser la vitesse donnée.

#### Solution

L’écart de $13^\circ$ dépasse le seuil positif de $12^\circ$. **Le moteur doit tourner dans le sens horaire.** Si la direction du vent reste constante, la nacelle doit parcourir les $13^\circ$ jusqu’à l’alignement.

$$
t_{\mathrm{alignement}}=\frac{|e|}{v_{\mathrm{nacelle}}}
$$

$$
t_{\mathrm{alignement}}=\frac{13^\circ}{0{,}5^\circ\cdot\mathrm{s}^{-1}}
$$

$$
\boxed{t_{\mathrm{alignement}}=26\ \mathrm{s}}
$$

> [!PIEGE]
> Le seuil angulaire sert à lancer la rotation. Le temps demandé est le temps jusqu’à l’alignement complet, en supposant la direction de la girouette stable pendant le mouvement.

### QB.3

> [!INDICATION]
> Séparer les flèches qui quittent l’état arrêt de celles qui y reviennent. Quelle condition déclenche chaque mouvement ? Quelle condition le termine ?

#### Solution

L’état initial est **Moteur à l’arrêt**. Compléter les flèches du DRS4 avec les conditions suivantes pour l’écart $e=\theta_g-\theta_n$.

| Transition | Condition |
|---|---|
| Arrêt → sens anti-horaire (−) | $e<-12^\circ$ |
| Sens anti-horaire (−) → arrêt | $e=0^\circ$ |
| Arrêt → sens horaire (+) | $e>+12^\circ$ |
| Sens horaire (+) → arrêt | $e=0^\circ$ |

> [!METHODE]
> Dans la bande de tolérance, l’état dépend aussi de l’histoire de l’écart. Le moteur peut rester à l’arrêt s’il attend un nouveau franchissement, ou continuer son mouvement s’il est en cours d’alignement.

### QB.4

> [!INDICATION]
> Se servir de la graduation de 3° comme repère. Reporter la même distance à l’axe du temps de part et d’autre.

#### Solution

Sur le graphe supérieur du DRS5, tracer deux horizontales, l’une à **+12°** et l’autre à **−12°**. Chacune est à quatre fois la distance entre 0° et la graduation de 3° du même côté de l’axe.

### QB.5

> [!INDICATION]
> Sur le graphe supérieur, repérer les franchissements vers l’extérieur des seuils et les retours de l’écart à zéro.

> [!INDICATION]
> Sur le graphe inférieur, partir de l’état initial. À chaque événement lu, appliquer seulement les transitions qui partent de l’état courant.

#### Solution

Sur le graphe supérieur du DRS5, l’écart franchit $+12^\circ$ à environ 24 s, puis revient à zéro vers 100 s. Il franchit ensuite $-12^\circ$ vers 174 s et revient à zéro vers 250 s. Aligner les changements d’état du graphe inférieur sur ces quatre abscisses.

| Intervalle lu sur le DRS5 | Commande à tracer |
|---|---|
| Du départ au premier franchissement, vers 24 s | **0** |
| Après le franchissement de +12° jusqu’au retour à zéro vers 100 s | **Sens +** |
| De ce retour à zéro au franchissement négatif, vers 174 s | **0** |
| Après le franchissement de −12° jusqu’au retour à zéro vers 250 s | **Sens −** |
| À partir du dernier retour à zéro | **0** |

Relier ces paliers par des sauts verticaux. Une fois lancée, la rotation se poursuit jusqu’au retour de l’écart à zéro.

> [!METHODE]
> Projeter verticalement chaque instant de transition du graphe de l’écart sur celui de la commande. La commande reste sur un niveau entre deux transitions, même lorsque la courbe de l’écart monte ou descend.

### QB.6

> [!INDICATION]
> Relier l’orientation de la nacelle à la puissance captée par le rotor, puis expliquer l’intérêt d’un seuil de démarrage du moteur.

#### Solution

**L’asservissement oriente la nacelle face au vent lorsque l’écart dépasse la tolérance.** Le rotor capte ainsi davantage d’énergie qu’avec une nacelle mal orientée. Le seuil de démarrage évite de commander le moteur à chaque petite variation de direction.

## Partie C — Comment produire une énergie électrique adaptée au réseau ?

La fréquence électrique et la vitesse mécanique de synchronisme sont reliées par le nombre de paires de pôles. À nombre de paires fixé, la vitesse est proportionnelle à la fréquence. Une plage de tolérance en fréquence peut donc être reportée sur la vitesse de l’arbre rapide, puis ramenée à l’arbre où la mesure est effectuée.

### QC.1

> [!INDICATION]
> Isoler le nombre de paires dans la relation de synchronisme, puis exprimer le nombre de pôles demandé.

#### Solution

Avec $p$ le nombre de paires de pôles, la relation de synchronisme donne le calcul suivant.

$$
p=\frac{60f}{N_s}
$$

$$
p=\frac{60\times50}{1\,500}
$$

$$
p=2
$$

**La génératrice possède quatre pôles**, soit deux paires.

### QC.2

> [!INDICATION]
> Appliquer la relation de synchronisme aux deux fréquences limites ou directement à la variation de fréquence. Le nombre de paires reste constant.

#### Solution

Dans le modèle sans glissement de l’énoncé, la vitesse de l’arbre rapide suit la vitesse de synchronisme. L’écart maximal en valeur absolue correspond à un écart de fréquence de 1 Hz.

$$
|\Delta N_R|_{\max}=\frac{60}{p}|\Delta f|_{\max}
$$

$$
|\Delta N_R|_{\max}=\frac{60}{2}\times 1\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

**L’écart admissible est de ±30 tr·min⁻¹ autour de 1 500 tr·min⁻¹**, soit une plage de 1 470 à 1 530 tr·min⁻¹.

> [!METHODE]
> Pour un modèle linéaire, on peut calculer les deux vitesses aux fréquences limites et soustraire la vitesse nominale. Le calcul direct sur les écarts donne les mêmes bornes.

### QC.3

> [!INDICATION]
> Ramener l’écart de l’arbre rapide vers l’arbre lent en utilisant le rapport de multiplication. Arrondir après le calcul.

#### Solution

Le rapport du multiplicateur s’applique aussi aux écarts de vitesse.

$$
|\Delta N_L|_{\max}=\frac{|\Delta N_R|_{\max}}{m}
$$

$$
|\Delta N_L|_{\max}=\frac{30}{114{,}6}\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

**À deux chiffres significatifs, l’écart admissible sur l’arbre lent est de ±0,26 tr·min⁻¹.**

### QC.4

> [!INDICATION]
> Comparer la précision du capteur à l’écart maximal en valeur absolue sur l’arbre où ce capteur est posé.

#### Solution

La précision annoncée de 0,1 tr·min⁻¹ sur l’arbre lent est plus fine que l’écart maximal autorisé de 0,26 tr·min⁻¹ autour de la vitesse nominale. **Le capteur permet donc de contrôler l’écart de vitesse exigé pour le couplage dans le modèle de l’énoncé.**

> [!METHODE]
> Ramener la tolérance et la précision au même arbre et les exprimer dans la même unité. La largeur de l’intervalle admissible vaut deux fois la tolérance autour de la valeur nominale.

## Bilan

- **Comparer des grandeurs sur le même périmètre.** Passer d’une puissance en MW à une énergie en MWh en utilisant la durée en heures. Pour le bilan annuel d’une installation, identifier si la donnée de départ est le facteur de charge ou la puissance moyenne reçue par la chaîne.
- **Construire un bilan économique cumulé.** Partir de la dépense d’installation à l’instant initial et reporter les flux annuels. L’intersection des deux droites se retrouve avec le capital initial divisé par la marge annuelle.
- **Lire plusieurs courbes paramétrées.** S’entraîner à marquer les sommets du DRS3 puis les intersections avec une verticale. Le paramètre est la vitesse de vent, l’abscisse la vitesse angulaire de l’arbre et l’ordonnée une puissance.
- **Associer la durée à l’état courant de la commande.** Étiqueter les flèches du diagramme, puis parcourir la courbe de l’écart dans l’ordre des temps. Un dépassement commande le départ et l’alignement commande l’arrêt.
- **Ramener la tolérance à la grandeur mesurée.** Convertir l’écart de fréquence en écart de vitesse de l’arbre rapide, puis en écart sur l’arbre lent avant d’évaluer le capteur. Pour un octet de mesure, calculer à la fois la portée et le pas du codage.

Les conversions kW–MW et tr·min⁻¹–rad·s⁻¹, les rapports de rendement, le moment d’une force et l’identification des hôtes IPv4 fournissent les principaux prérequis. Les valeurs des tableaux des questions QA.4 à QA.6 sont des estimations graphiques. L’abscisse d’un sommet aplati est particulièrement difficile à lire avec précision.
