# Bac technologique STI2D — 2I2D SIN, Mayotte 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93d2ddf30660179429e3b66abfd7c4bbb07ac343#diff-ce79957f3ea2c43fe9a1697a617c0b3b6dab53b5f71fdccb1c6a6d967a1d9e8f) |

## Présentation du sujet

L’étude suit deux parcours à travers la centrale de **Porette de Nérone**, en Corse. Le premier va du rayonnement solaire à l’électricité injectée sur le réseau d’Aléria. Le second part d’une mesure sur un panneau et aboutit à une commande de moteur et à un affichage chez l’exploitant.

**Organisation des 4 h.** La partie commune vaut 12 points et occupe environ 2 h 30. Les parties 1, 2, 3 et 6 sont imposées. On traite **soit la partie 4, soit la partie 5**. La partie spécifique SIN vaut 8 points et occupe environ 1 h 30. Ses cinq parties sont obligatoires. Le guide couvre les 50 questions proposées, dont 45 à traiter le jour de l’épreuve.

- **Parties 1 à 3.** Prévoir environ 1 h 15 pour le bilan d’énergie et de coût, les rayons limites et le plan d’implantation. Les conversions de Q1.2 à Q1.4 et les calculs de Q3.1 et Q3.2 sont de bons points de départ.
- **Option et partie 6.** Garder environ 30 min pour l’option choisie, puis 45 min pour la chaîne d’énergie et la vérification des documents réponses. La partie 4 demande de projeter un effort et de calculer un moment. La partie 5 combine lecture de capteur, conversion numérique et adressage IPv4.
- **Parties A à E.** Consacrer environ 35 min à l’acquisition et au décodage, 25 min au pilotage, puis 30 min au réseau, à la synthèse et à la relecture. La difficulté principale est de délimiter ce qu’on lit, depuis les bits d’adresse jusqu’aux octets d’une trame.

Les documents techniques sont repérés DT et DTS, les documents réponses DR et DRS. Pour les tracés, garder le document réponse sous les yeux et essayer la construction après la première indication.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

**Rappel de cours.** Une puissance exprime un débit d’énergie. Pour une puissance constante $P$ fournie pendant une durée $t$, l’énergie vaut $E=Pt$. Des kW multipliés par des heures donnent des kWh. On peut alors comparer des productions sur une même durée, puis appliquer un tarif de rachat.

### Q1.1
> [!INDICATION]
> Sélectionner un critère sur chacune des cartes du DT1, puis rechercher une activité qui peut se poursuivre sur la parcelle.

#### Solution

Trois caractéristiques du site justifient le choix de Porette de Nérone.

- **L’ensoleillement** du littoral corse est favorable à la production photovoltaïque, comme le montre la carte 1 du DT1.
- **La proximité d’un poste source**, à moins de 5 km d’après la carte 2, limite la longueur du raccordement au réseau.
- **Le maintien du pâturage** entre les rangées et sous les panneaux permet de conserver un usage agricole du terrain.

### Q1.2
> [!INDICATION]
> Que faut-il connaître pour comparer une masse de combustible à une production d’électricité ?

> [!INDICATION]
> Utiliser le facteur de conversion dans le sens qui élimine les MWh de l’expression finale.

#### Solution

La **tonne équivalent pétrole (tep)** est une unité d’énergie commune qui permet de comparer des productions de natures différentes. Une tep représente 11,63 MWh. Pour convertir les 5 700 MWh produits en un an, on divise par l’énergie correspondant à une tep.

$$E_{\mathrm{PV}}=\frac{E_{\mathrm{annuelle}}}{11{,}63\ \mathrm{MWh/tep}}$$

$$E_{\mathrm{PV}}=\frac{5\,700}{11{,}63}\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{PV}}\approx 490\ \mathrm{tep/an}}$$

### Q1.3
> [!INDICATION]
> Isoler la productivité de la génération de biocarburants demandée. Quelle unité disparaît quand on l’applique à toute la parcelle ?

#### Solution

La production maximale des biocarburants de deuxième génération est le produit de la surface $S$ par la productivité annuelle maximale $p$.

$$E_{\mathrm{bio}}=S\,p$$

$$E_{\mathrm{bio}}=7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{bio}}=58{,}5\ \mathrm{tep/an}}$$

À surface égale, la production photovoltaïque représente environ $490/58{,}5$, soit **8,4 fois** la production maximale des cultures.

### Q1.4
> [!INDICATION]
> Ramener les deux énergies annuelles à la même unité avant de diviser.

#### Solution

En divisant la production annuelle en kWh par la consommation annuelle moyenne d’un habitant, on obtient le nombre d’habitants dont la consommation peut être couverte.

$$N=\frac{E_{\mathrm{annuelle}}}{e_{\mathrm{habitant}}}$$

$$N=\frac{5\,700\times 1\,000}{2\,300}$$

$$\boxed{N\approx 2\,478\ \text{habitants}}$$

La centrale produit sur l’année de quoi couvrir la consommation moyenne des **1 957 habitants d’Aléria**, avec une marge équivalente à environ 521 habitants. Ce bilan annuel ne garantit pas l’autonomie à chaque instant.

**Vérification.** Les habitants d’Aléria consomment en moyenne

$$E_{\text{Aléria}}=1\,957\times 2\,300\ \mathrm{kWh}$$

$$E_{\text{Aléria}}=4\,501\,100\ \mathrm{kWh}$$

Leur consommation annuelle est bien inférieure aux 5 700 000 kWh produits.

### Q1.5
> [!INDICATION]
> Sur le DR1, distinguer les paiements effectués au départ et les flux qui se reproduisent chaque année.

> [!INDICATION]
> Relire la phrase qui suit le tarif de rachat. La production moyenne utilisée pour facturer l’énergie est plus précise que celle de la présentation.

#### Solution

Le coût initial $I$ réunit la construction, la compensation et l’enfouissement de la ligne. Les dépenses annuelles $D$ comprennent la taxe et la maintenance. La recette annuelle $R$ est le produit de l’énergie vendue en kWh par le tarif $p$.

$$I=(11\,800\,000+110\,000+390\,000)\ \text{euros}$$

$$D=(106\,500+83\,500)\ \text{euros/an}$$

$$R=E_{\mathrm{vendue}}\,p$$

Pour la vente, la moyenne de **5 680 MWh/an** donnée dans l’énoncé financier conduit à $5\,680\,000\times 0{,}15$ euros par an.

**DR1 complété, en euros.** L’investissement s’élève à **12 300 000 €**. Les dépenses d’exploitation atteignent **190 000 € par an**.

**Investissement initial**

```text
Poste                            Montant
---------------------------   ----------
Construction de la centrale   11 800 000
Compensation financière          110 000
Enfouissement sur 5 km           390 000
Total investi                 12 300 000
```

**Dépenses et recettes d’exploitation**

```text
Poste                    Sur un an   Sur 20 ans
----------------------   ---------   ----------
Taxe locale                106 500    2 130 000
Maintenance                 83 500    1 670 000
Total des dépenses         190 000    3 800 000
Recettes du rachat EDF     852 000   17 040 000
```

Avec les **5 700 MWh/an** arrondis de la présentation, hypothèse du DR1 corrigé, le rachat s’élève à **855 000 €/an**, soit **17 100 000 € en 20 ans**. Les dépenses restent identiques.

**Contrôle du tableau.** Pour la maintenance, on doit retrouver

$$D_{\mathrm{maintenance},20}=20\times 83\,500\ \text{euros}$$

$$D_{\mathrm{maintenance},20}=1\,670\,000\ \text{euros}$$

Les deux hypothèses de production diffèrent de 20 000 kWh/an. À 0,15 € le kWh, cela explique l’écart de 3 000 € par an entre les recettes.

### Q1.6
> [!INDICATION]
> Écrire ce qui reste à l’exploitant sur une année d’exploitation. Quel paiement initial ce solde doit-il rembourser ?

#### Solution

Le coût cumulé comprend l’investissement initial et vingt années de fonctionnement.

$$C_{20}=I+20D$$

$$C_{20}=16\,100\,000\ \text{euros}$$

Le gain sur la durée du contrat vaut donc

$$G_{20}=20R-C_{20}$$

$$G_{20}=(17\,040\,000-16\,100\,000)\ \text{euros}$$

$$\boxed{G_{20}=940\,000\ \text{euros}}$$

Avec la production arrondie du DR1 corrigé, la différence entre 17 100 000 € et 16 100 000 € donne **1 000 000 €**. Dans les deux cas, **l’investissement est rentable sur 20 ans**. Avec la moyenne de 5 680 MWh/an, le délai de retour simple vaut

$$t_{\mathrm{retour}}=\frac{I}{R-D}$$

$$t_{\mathrm{retour}}=\frac{12\,300\,000}{852\,000-190\,000}\ \text{ans}$$

$$\boxed{t_{\mathrm{retour}}\approx 18{,}6\ \text{ans}}$$

> [!METHODE]
> Le solde annuel de 662 000 € rapporte 11 916 000 € en 18 ans et 12 578 000 € en 19 ans. On franchit donc le coût initial de 12 300 000 € pendant la dix-neuvième année.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

Le Soleil se lève du côté est, situé à droite sur le DR2. Le suivi solaire cherche à orienter la face des panneaux vers le Soleil. Quand le Soleil est bas, il faut aussi préserver l’éclairement de la rangée voisine.

**Rappel de cours.** En coupe, un obstacle opaque délimite une zone d’ombre. Le rayon lumineux passant au ras de son bord sépare les points qui voient la source de ceux qui ne la voient plus.

### Q2.1
> [!INDICATION]
> Repérer l’est sur le DR2. Quel bord du premier panneau un rayon doit-il frôler pour délimiter l’ombre sur le suivant ?

#### Solution

Sur le DR2, le Soleil est à l’est, à droite du dessin. On trace **la demi-droite issue du repère 9 h et passant par A**, bord supérieur du panneau 1. On la prolonge vers la gauche et vers le bas jusqu’à son intersection $B$ avec la face du panneau 2.

### Q2.2
> [!INDICATION]
> Choisir un point de chaque côté de l’intersection et regarder, dans la direction du Soleil, lequel est masqué par le panneau 1.

> [!INDICATION]
> Les rangées ont une largeur constante. Quelle mesure à la règle permet alors de comparer les aires ?

#### Solution

On note $H$ le bord haut du panneau 2, à gauche, et $L$ son bord bas, à droite. On hachure **la partie inférieure**, de $B$ à $L$, dans l’ombre du panneau 1. La partie éclairée s’étend de $H$ à $B$.

La largeur étant commune aux deux surfaces, le pourcentage éclairé se déduit des longueurs mesurées le long du panneau.

$$p_{\text{éclairé}}=100\,\frac{HB}{HL}$$

Sur le DR2 à taille réelle, on mesure environ 22 mm éclairés sur 57 mm. Le rapport donne 39 % à la règle. À la précision du tracé, on retient **environ 40 % de surface éclairée et 60 % à l’ombre**. Cet ombrage réduit la production du panneau 2.

Si $b$ est la largeur perpendiculaire au dessin, on a en effet

$$\frac{S_{\text{éclairée}}}{S_{\text{totale}}}=\frac{b\times HB}{b\times HL}$$

> [!PIEGE]
> Prendre le complément de la fraction hachurée. Une telle lecture de surface ne donne pas directement la perte de puissance électrique, qui dépend aussi du comportement des cellules sous ombrage.

### Q2.3
> [!INDICATION]
> Chercher le dernier point du panneau 2 à sortir de l’ombre. Remonter le trajet de la lumière depuis ce point jusqu’aux repères horaires.

#### Solution

Pour une inclinaison de 45° en valeur absolue, la droite passant par le bord inférieur $L$ du panneau 2 et par $A$ atteint le repère **10 h** du DR2. À cet instant, le rayon limite effleure le bord bas et l’ombre disparaît du panneau 2.

Quand le Soleil monte, l’intersection se déplace vers le bas du panneau 2. Après le contact avec le bord inférieur, le rayon limite passe sous le panneau.

### Q2.4
> [!INDICATION]
> Sur le DR3, la position du Soleil est imposée, mais le bord haut du panneau 1 se déplace quand le panneau tourne.

> [!INDICATION]
> Tester les silhouettes par paires de même inclinaison. Chercher le cas limite dans lequel le rayon effleure deux extrémités.

#### Solution

Sur le DR3, on fait tourner les deux panneaux du même angle. Le rayon issu du repère 9 h doit frôler le bord haut du panneau 1 et le bord bas du panneau 2. Les deux silhouettes en pointillés qui réalisent cette limite donnent l’inclinaison

$$\boxed{\theta\approx -20^\circ}$$

Le signe négatif indique une orientation vers l’est.

> [!PIEGE]
> Le point A de la position à 45° a changé de place. Pour chaque essai, repartir de l’extrémité haute du profil en pointillés choisi. L’angle à relever est celui du panneau avec l’horizontale. Le trait qui représente le rayon lumineux a une autre inclinaison.

### Q2.5
> [!INDICATION]
> À quel moment le masquage de la rangée voisine cesse-t-il de contraindre le réglage du matin ?

#### Solution

Le matin, le **backtracking** réduit l’inclinaison pour éviter l’ombre dès la mise en service et **jusqu’à 10 h**. Le **tracking** redevient possible **à partir de 10 h** pour le reste de la matinée, dans les limites mécaniques du tracker.

Sur la journée du tracé, par symétrie autour de 14 h, la plage sans correction d’ombre s’étend **de 10 h à 18 h**. Le backtracking reprend après 18 h jusqu’au retour en position nocturne.

Sur les DR2 et DR3, les heures de fonctionnement se déduisent de l’ombre portée. La courbe de septembre de la partie C distingue en plus les périodes où le mouvement est limité par les butées.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

On passe du panneau à un ensemble mobile, puis de cet ensemble au terrain. **Rappel de cours.** Diviser deux aires donne une capacité théorique. Pour vérifier qu’une rangée tient réellement, il faut contrôler ses deux dimensions et conserver seulement les blocs entiers.

### Q3.1
> [!INDICATION]
> Distinguer le nombre de lignes et le nombre de panneaux dans une ligne.

#### Solution

Un bloc comporte neuf lignes de treize panneaux chacune.

$$N_{\mathrm{bloc}}=9\times 13$$

$$\boxed{N_{\mathrm{bloc}}=117\ \text{panneaux}}$$

### Q3.2
> [!INDICATION]
> Commencer par l’aire du rectangle occupé par un bloc, espaces compris. Supposer ensuite toute la parcelle aménageable.

#### Solution

L’emprise rectangulaire d’un bloc vaut

$$S_{\mathrm{bloc}}=L\,\ell$$

$$S_{\mathrm{bloc}}=50\times 15\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{bloc}}=750\ \mathrm{m^2}}$$

En supposant toute la surface utilisable, le nombre théorique de blocs est le quotient de la surface disponible par cette emprise.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

$$N_{\mathrm{th}}=\frac{78\,000}{750}$$

$$\boxed{N_{\mathrm{th}}=104\ \text{blocs}}$$

> [!PIEGE]
> Les 750 m² incluent les intervalles entre les rangées. Pour la puissance reçue en partie 6, on utilisera seulement l’aire de la face exposée du module.

### Q3.3
> [!INDICATION]
> Repérer la dimension du bloc 001 qui se répète le long d’une bande et réserver la voie périphérique.

> [!INDICATION]
> Mesurer la longueur disponible au bord le plus court de chaque bande. Le recul du bord gauche se cumule et la dernière bande a aussi un retrait à droite.

#### Solution

Sur le DR4, on place les blocs de droite à gauche, dans l’orientation du bloc 001. Chaque bloc occupe 15 m le long de la bande et 50 m en profondeur. La première bande offre 510 m après retrait des deux voies latérales de 10 m. Le côté oblique retire 55 m par bande supplémentaire. Le décrochement à droite retire encore 180 m à la quatrième bande.

```text
Bande   Longueur disponible (m)    Blocs   Repères
-----   ------------------------   -----   ---------
1       530 − 2 × 10 = 510            34   001 à 034
2       510 − 55 = 455                30   035 à 064
3       510 − 2 × 55 = 400            26   065 à 090
4       510 − 3 × 55 − 180 = 165      11   091 à 101
```

Le nombre de blocs par bande est la partie entière de la longueur disponible en mètres divisée par 15. L’implantation donne **34 + 30 + 26 + 11, soit 101 blocs**.

**Contrôle de l’implantation.** La longueur occupée par $n$ blocs est $15n$ mètres. On peut vérifier les marges sans avoir à compter tous les rectangles sur le plan.

```text
Bande   Disponible   Occupé   Reste
-----   ----------   ------   -----
1            510 m    510 m     0 m
2            455 m    450 m     5 m
3            400 m    390 m    10 m
4            165 m    165 m     0 m
```

Aucune bande ne déborde, et aucune ne conserve 15 m libres pour un bloc entier de plus.

### Q3.4
> [!INDICATION]
> Utiliser l’effectif réellement implanté, puis retrouver sur le DT2 le nombre porté par la liaison avec « Module solaire ».

#### Solution

Le nombre de modules est le produit du nombre de blocs implantés par l’effectif d’un bloc.

$$N_{\mathrm{PV}}=101\times 117$$

$$\boxed{N_{\mathrm{PV}}=11\,817\ \text{panneaux}}$$

Ce total correspond exactement à la multiplicité du bloc « Module solaire » dans le DT2.

## Partie 4 — Comment assurer le non-renversement des portiques en cas de rafale de vent inattendue ?

**Option de mécanique.** Le portique reprend les efforts du vent sur treize panneaux. On étudie ensuite le seul poteau intermédiaire, puis l’action de ce poteau sur l’ancrage.

**Rappel de cours.** La projection d’une force sur un axe est algébrique. Son signe indique le sens de l’action. Le moment d’une force mesure son effet de rotation et dépend de la distance perpendiculaire entre le point choisi et la droite d’action.

### Q4.1
> [!INDICATION]
> Les panneaux ont tous la même inclinaison. Examiner les directions et les sens des actions du vent avant de les additionner.

#### Solution

Les treize forces aérodynamiques de 1 kN chacune ont même direction et même sens. Leurs intensités s’ajoutent sur la poutre du portique.

$$F_p=13\,F_a$$

$$\boxed{F_p=13\ \mathrm{kN}}$$

### Q4.2
> [!INDICATION]
> Relever la part de l’effort total reprise par le poteau étudié. La répartition est-elle uniforme entre les appuis ?

> [!INDICATION]
> Construire le triangle des projections dans le repère du dessin, puis placer le signe de chaque composante d’après le sens de sa flèche.

#### Solution

Le poteau intermédiaire reprend la moitié de la charge.

$$F_{am}=\frac{F_p}{2}$$

$$\boxed{F_{am}=6{,}5\ \mathrm{kN}}$$

L’effort est dirigé vers la droite et vers le bas. Dans le repère du schéma, les projections sont

$$F_t=F_{am}\cos 45^\circ$$

$$\boxed{F_t\approx +4{,}6\ \mathrm{kN}}$$

$$F_v=-F_{am}\sin 45^\circ$$

$$\boxed{F_v\approx -4{,}6\ \mathrm{kN}}$$

Les deux composantes ont la même intensité de 4,6 kN.

Le côté horizontal du triangle est adjacent à l’angle de 45°. Le côté vertical lui est opposé et pointe vers les ordonnées décroissantes. On retrouve la valeur de l’effort initial par le théorème de Pythagore.

$$\sqrt{F_t^2+F_v^2}=F_{am}$$

> [!PIEGE]
> La présence de trois poteaux ne suffit pas à déterminer la charge de chacun. Le cas extrême du sujet attribue explicitement la moitié de la charge au poteau intermédiaire.

### Q4.3
> [!INDICATION]
> Suivre la flèche verticale le long de l’axe du poteau. Refaire le dessin en inversant le sens du vent.

#### Solution

**Par vent de face**, la composante verticale est descendante. Elle comprime le poteau et tend à l’enfoncer dans le sol.

**Par vent de dos**, l’effort normal au panneau change de sens. La composante verticale ascendante met le poteau en traction et tend à l’arracher.

### Q4.4
> [!INDICATION]
> Repérer le point d’application de la force horizontale et son bras de levier par rapport au sol.

> [!INDICATION]
> Imaginer la rotation autour de E que produirait cette force si le poteau pouvait pivoter. Comparer au sens positif indiqué.

#### Solution

La force horizontale s’applique en $O$, à 1,5 m au-dessus du pied $E$. Elle tend à faire tourner le poteau dans le sens horaire, opposé au sens positif du schéma.

$$M_E=-F_t\,EO$$

$$M_E=-6{,}5\cos(45^\circ)\times 1{,}5\ \mathrm{kN\,m}$$

$$\boxed{M_E\approx -6{,}9\ \mathrm{kN\,m}}$$

Ce moment sollicite le poteau en **flexion** et tend à le **renverser** autour de son pied.

> [!METHODE]
> Abaisser la perpendiculaire issue de E sur la droite d’action de la force. La composante verticale passe par E et son bras de levier est nul.

### Q4.5
> [!INDICATION]
> Classer les actions à reprendre par le sol suivant qu’elles provoquent un déplacement vertical ou une rotation du poteau.

#### Solution

L’ancrage sur **1,5 m dans le sol** permet de mobiliser les réactions du sol le long de la partie enterrée. Ces réactions s’opposent à l’enfoncement et à l’arrachement. Les efforts latéraux exercés à différentes profondeurs créent aussi un moment résistant au renversement.

Les actions calculées permettent de justifier l’intérêt d’un ancrage profond. Le calcul d’une profondeur minimale demanderait en plus la résistance du terrain et les caractéristiques du poteau.

## Partie 5 — Comment obtenir la vitesse du vent pour piloter le tracker ?

**Option de mesure et de communication.** On suit successivement une vitesse, une tension, un code numérique et l’adresse de l’équipement qui transmet ce code.

**Rappel de cours.** La sensibilité d’un capteur linéaire est le rapport entre une variation de sa sortie et la variation correspondante de sa grandeur d’entrée. Le pas de conversion est l’écart de tension entre deux codes successifs.

### Q5.1
> [!INDICATION]
> Deux vitesses de vent sont citées. Choisir celle qui déclenche la manœuvre, puis la convertir dans l’unité du DR5.

#### Solution

La mise à l’horizontale des panneaux est commandée à 90 km/h. On convertit cette vitesse dans l’unité de l’axe horizontal du DR5.

$$v=\frac{90}{3{,}6}\ \mathrm{m/s}$$

$$v=25\ \mathrm{m/s}$$

La droite du DR5 passe par l’origine et atteint 10 V pour 50 m/s. À mi-échelle, on lit

$$\boxed{U_a=5\ \mathrm{V}}$$

Le point se construit en montant verticalement depuis 25 m/s jusqu’à la droite, puis en allant horizontalement vers l’axe des tensions. Les 180 km/h mentionnés en début de partie caractérisent la tenue de la structure.

### Q5.2
> [!INDICATION]
> Écrire en décimal les deux mots binaires auxquels le sujet associe des tensions connues.

> [!INDICATION]
> Compter les intervalles entre les deux codes extrêmes, puis répartir la plage de tension entre ces intervalles.

#### Solution

Les huit bits donnent 256 codes, de 0 à 255. Les tensions de 0 V et 10 V correspondent aux deux codes extrêmes. Un incrément du code représente donc

$$q=\frac{U_{\max}-U_{\min}}{2^8-1}$$

$$q=\frac{10}{255}\ \mathrm{V}$$

$$\boxed{q\approx 39{,}2\ \mathrm{mV}}$$

> [!METHODE]
> Refaire le raisonnement avec deux bits. Les codes 00, 01, 10 et 11 déterminent quatre valeurs et trois passages d’une valeur à la suivante. Ici aussi, les tensions sont fixées aux deux codes extrêmes.

### Q5.3
> [!INDICATION]
> Convertir la tolérance de vitesse en une variation de tension au moyen de la pente du DR5.

#### Solution

La pente $k$ de la caractéristique vaut 0,2 V par m/s. Pour un écart de vitesse de 3 km/h, on calcule la variation de tension après conversion en m/s.

$$\Delta U=k\,\Delta v$$

$$\Delta U=\frac{10}{50}\times\frac{3}{3{,}6}\ \mathrm{V}$$

$$\Delta U\approx 166{,}7\ \mathrm{mV}$$

Cette variation dépasse quatre pas du convertisseur. Un pas représente environ 0,71 km/h. **La résolution du convertisseur est suffisante pour la tolérance de ±3 km/h**, sous réserve des autres erreurs de mesure.

On peut ramener le pas de tension à l’entrée de la chaîne. La pleine échelle de 50 m/s correspond à 180 km/h.

$$q_v=\frac{180}{255}\ \mathrm{km/h}$$

$$q_v\approx 0{,}706\ \mathrm{km/h}$$

Pour un arrondi au code le plus proche, l’erreur de quantification est au plus un demi-pas, soit environ 0,35 km/h. Même un pas entier reste inférieur à 3 km/h.

### Q5.4
> [!INDICATION]
> Dans le masque écrit en binaire, compter les bits qui peuvent varier pour les hôtes. Repérer les deux combinaisons réservées.

#### Solution

Le masque `255.255.255.0` réserve 24 bits au réseau et laisse 8 bits pour les hôtes. On retire l’adresse du réseau (dernier octet 0) et celle de diffusion (dernier octet 255).

$$N_{\text{hôtes}}=2^8-2$$

$$\boxed{N_{\text{hôtes}}=254}$$

Sur le réseau considéré, le dernier octet des adresses attribuables va de 1 à 254 inclus.

### Q5.5
> [!INDICATION]
> Appliquer à chaque adresse le même masque, octet par octet. Quels identifiants faut-il comparer pour décider si un routage est nécessaire ?

#### Solution

L’opération ET bit à bit entre chaque adresse et le masque conserve les trois premiers octets et annule le dernier.

```text
Équipement             Adresse IPv4      Adresse réseau
--------------------   ---------------   --------------
Station météo 1        192.168.200.201   192.168.200.0
Contrôleur principal   192.168.200.100   192.168.200.0
```

Les deux adresses d’hôte sont distinctes et appartiennent au **même sous-réseau `192.168.200.0/24`**. Les deux appareils peuvent communiquer directement sur le réseau local, sans passer par un routeur.

> [!METHODE]
> L’opération ET donne 1 seulement si les deux bits valent 1. Un octet de masque à 255 recopie donc l’octet de l’adresse, et un octet de masque à 0 l’efface.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

On identifie les trois étages de la chaîne de production. On vérifie ensuite le rendement d’un module et les grandeurs reçues par chaque onduleur.

**Rappel de cours.** Un éclairement énergétique s’exprime en watts par mètre carré. Un rendement compare deux puissances exprimées dans la même unité. En courant continu, la puissance électrique est le produit de la tension par l’intensité.

### Q6.1
> [!INDICATION]
> Suivre les flèches de la chaîne d’énergie sur le DR6. Relever les effectifs aux extrémités des liaisons du DT2.

#### Solution

Le DT2 fournit les effectifs et les types de courant à reporter dans le DR6. Les modules reçoivent le rayonnement solaire.

```text
Composants                Nombre   Entrée   Sortie
-----------------------   ------   ------   ------
Modules photovoltaïques   11 817     —      DC
Onduleurs                      6   DC       AC
Transformateurs                3   AC       AC
```

L’onduleur transforme le **courant continu (DC)** des modules en **courant alternatif (AC)**. Le transformateur élève ensuite la tension alternative pour le raccordement au réseau.

### Q6.2
> [!INDICATION]
> Sur les vues de face et de côté du DT3, identifier les deux cotes qui délimitent la surface éclairée. Les convertir en mètres avant de les multiplier.

#### Solution

Le DT3 donne **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface exposée au rayonnement est celle de la grande face.

$$S=L\,\ell$$

$$S=1{,}559\times 1{,}046\ \mathrm{m^2}$$

$$\boxed{S\approx 1{,}63\ \mathrm{m^2}}$$

### Q6.3
> [!INDICATION]
> L’éclairement énergétique est donné pour un mètre carré. Quelle surface intercepte ce rayonnement ?

> [!INDICATION]
> Pour former le rendement, identifier la puissance que l’on cherche à produire et celle que le Soleil apporte.

#### Solution

Pour un éclairement énergétique $G$ de 1 000 W/m² et une température de cellule de 25 °C, on utilise la surface non arrondie.

$$P_{\mathrm{RP}}=G\,S$$

$$P_{\mathrm{RP}}=1\,000\times 1{,}630714\ \mathrm{W}$$

$$\boxed{P_{\mathrm{RP}}\approx 1\,631\ \mathrm{W}}$$

La puissance électrique nominale vaut 320 W. Le rendement est le rapport de la puissance électrique fournie à la puissance solaire reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\eta_{\mathrm{PV}}=\frac{320}{1\,630{,}714}$$

$$\boxed{\eta_{\mathrm{PV}}\approx 19{,}6\,\%}$$

> [!METHODE]
> Garder la valeur de la surface en mémoire sur la calculatrice. Le quotient des puissances vaut environ 0,196. La multiplication par 100 donne le pourcentage, cohérent avec le rendement annoncé dans le DT3.

### Q6.4
> [!INDICATION]
> Suivre un fil depuis la borne négative du module du haut. À quelle borne du second module aboutit-il dans chaque montage ?

#### Solution

- **Figure 1, montage en série.** La borne négative d’un module rejoint la borne positive du suivant. Les deux modules sont traversés par le même courant.
- **Figure 2, montage en parallèle ou en dérivation.** Les bornes de même signe sont reliées entre elles. La tension est commune aux modules.

### Q6.5
> [!INDICATION]
> Commencer par une seule chaîne. Repérer la grandeur commune à tous les modules de cette chaîne.

> [!INDICATION]
> Passer aux neuf chaînes reliées au bloc de jonctions. Quelle grandeur s’additionne à un nœud électrique ?

#### Solution

Les tensions des treize modules en série s’ajoutent dans chaque chaîne. Les neuf chaînes en parallèle ont cette même tension et leurs courants s’ajoutent dans le bloc de jonctions.

$$U_{\mathrm{bloc}}=13\,U_{\mathrm{module}}$$

$$U_{\mathrm{bloc}}=13\times 54{,}7\ \mathrm{V}$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\ \mathrm{V}}$$

$$I_{\mathrm{bloc}}=9\,I_{\mathrm{module}}$$

$$I_{\mathrm{bloc}}=9\times 5{,}86\ \mathrm{A}$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\ \mathrm{A}}$$

**Contrôle par la puissance.** On doit retrouver les 117 modules de la partie 3.

$$U_{\mathrm{bloc}}I_{\mathrm{bloc}}=117\,U_{\mathrm{module}}I_{\mathrm{module}}$$

> [!PIEGE]
> Utiliser les valeurs au point de puissance maximale. La tension à vide et le courant de court-circuit sont mesurés dans deux situations différentes.

### Q6.6
> [!INDICATION]
> Combien de blocs peut-on attribuer à chaque onduleur avant de distribuer le reste aussi équitablement que possible ?

#### Solution

La division euclidienne du nombre de blocs par le nombre d’onduleurs donne

$$101=6\times 16+5$$

Sur le DR7, on affecte un bloc supplémentaire à cinq des six onduleurs. On obtient **cinq onduleurs de 17 blocs et un de 16 blocs**. L’écart minimal de charge est d’un bloc.

```text
Onduleur    1    2    3    4    5    6
Blocs      17   17   17   17   17   16
```

Avec au plus 16 blocs par onduleur, on ne raccorderait que 96 blocs. La solution proposée atteint donc le minimum possible pour la charge maximale.

### Q6.7
> [!INDICATION]
> Dimensionner sur la ligne la plus chargée du DR7. Identifier ce que le raccordement des blocs change pour la tension et le courant.

#### Solution

Sur les onduleurs les plus chargés, les dix-sept blocs sont en parallèle. La tension reste de 711,1 V et le courant d’entrée vaut

$$I_{\max}=17\,I_{\mathrm{bloc}}$$

$$I_{\max}=17\times 52{,}74\ \mathrm{A}$$

$$\boxed{I_{\max}=896{,}58\ \mathrm{A}}$$

La puissance continue à accepter en entrée est

$$P_{\text{entrée}}=U_{\mathrm{bloc}}\,I_{\max}$$

$$P_{\text{entrée}}=711{,}1\times 896{,}58\ \mathrm{W}$$

$$\boxed{P_{\text{entrée}}\approx 638\ \mathrm{kW}}$$

On choisit un onduleur de **puissance nominale supérieure à 638 kW** dans le modèle de l’étude, capable d’accepter environ **897 A**. La tension de fonctionnement est bien dans la plage de 500 à 820 V du DT2.

**Contrôle par la puissance des modules.** Avec la valeur nominale du DT3, on obtient

$$P_{\mathrm{modules}}=17\times 117\times 320\ \mathrm{W}$$

$$P_{\mathrm{modules}}=636{,}48\ \mathrm{kW}$$

Le faible écart avec 637,56 kW vient des valeurs tabulées. Le produit de 54,7 V par 5,86 A vaut 320,542 W. On conserve le calcul à partir du courant d’entrée demandé.

## Enseignement spécifique SIN — Système de contrôle des trackers solaires

Dans l’enseignement spécifique « Systèmes d’information et numérique » (SIN), la mesure d’inclinaison sert à la fois au pilotage local du tracker et à la supervision à distance.

## Partie A — Comment acquérir l’inclinaison des panneaux ?

On suit la mesure depuis le mouvement du panneau jusqu’aux fils du bus I²C. Le DTS2 donne les liaisons, le DTS3 les règles de transmission et le DRS1 les signaux effectivement observés.

**Rappel de cours.** Sur un bus synchrone, une horloge commune rythme les échanges. Ici, SCL fournit les instants de lecture et SDA porte les bits. Une variation de SDA peut coder une condition particulière selon l’état de SCL.

### QA.1
> [!INDICATION]
> Parcourir le DTS2 depuis l’entrée « Inclinaison » jusqu’à la liaison avec le contrôleur principal. Quel composant assure chacune des trois fonctions ?

#### Solution

Dans le contrôleur local (*Tracker Controller*), le DTS2 associe chaque fonction de la chaîne d’information à un composant.

- **Acquérir** revient à mesurer une composante de l’accélération liée à l’inclinaison grâce à l’**inclinomètre**.
- **Traiter** est le rôle du **microcontrôleur**, qui calcule l’angle et le compare à la consigne.
- **Communiquer** avec le contrôleur principal est le rôle de l’**adaptateur ZigBee**.

### QA.2
> [!INDICATION]
> Pour chaque pastille, identifier ce qui traverse la frontière du bloc. Distinguer le phénomène mesuré, la façon dont il est codé et son support de transmission.

#### Solution

1. L’inclinaison du panneau à l’entrée de l’inclinomètre est une **grandeur physique**.
2. La liaison radio ZigBee véhicule une **information numérique sans fil**.
3. Le bus I²C entre l’inclinomètre et le microcontrôleur véhicule une **information numérique filaire**.
4. La liaison série entre le microcontrôleur et l’adaptateur ZigBee véhicule une **information numérique filaire**.

> [!PIEGE]
> Les points 2 et 4 appartiennent au même adaptateur. Au point 4, les bits circulent sur les fils de la liaison série à l’intérieur du contrôleur. Au point 2, l’adaptateur échange l’information par radio.

### QA.3
> [!INDICATION]
> Sur la voie SCL, mesurer le temps entre deux fronts de même sens. Utiliser plusieurs périodes si elles sont courtes.

> [!INDICATION]
> Passer d’une durée en secondes à un nombre de périodes par seconde, puis consulter les modes du DTS3.

#### Solution

Sur le DRS1, deux périodes de l’horloge SCL occupent un carreau de 20 µs. La période et la fréquence sont donc

$$T_{\mathrm{SCL}}=\frac{20\ \mathrm{\mu s}}{2}$$

$$\boxed{T_{\mathrm{SCL}}=10\ \mathrm{\mu s}}$$

$$f_{\mathrm{SCL}}=\frac{1}{T_{\mathrm{SCL}}}$$

$$\boxed{f_{\mathrm{SCL}}=100\ \mathrm{kHz}}$$

Un bit est transmis à chaque période d’horloge. Le débit binaire brut est de **100 kbit/s**, soit le **mode standard** du bus I²C d’après le DTS3.

La fréquence compte les cycles d’horloge par seconde. Le débit brut compte les bits par seconde. Les cycles d’adressage et d’acquittement réduisent le débit de données utiles.

### QA.4
> [!INDICATION]
> Au repos, les deux signaux sont hauts. Observer lequel change en premier.

> [!INDICATION]
> Après le départ, compter les impulsions réservées à l’adresse et à la direction. Examiner SDA au cycle suivant.

#### Solution

Deux zones sont à entourer sur le DRS1.

- **START** au premier front descendant de SDA, vers le deuxième carreau depuis la gauche, alors que SCL est encore à l’état haut.
- **Premier ACK** au neuvième niveau haut de SCL après le départ, juste à droite de l’axe vertical central. SDA est maintenue à 0 après les sept bits d’adresse et le bit de direction.

> [!METHODE]
> Sur le DRS1, placer une petite marque au centre de chaque palier haut de SCL après le départ. Reporter ces marques verticalement sur SDA. Le premier acquittement se lit à une position définie dans l’échange, même si SDA est déjà basse juste avant.

### QA.5
> [!INDICATION]
> Préparer sept cases et remplir une case à chaque niveau haut de SCL après le départ.

> [!INDICATION]
> Pour passer en hexadécimal, regrouper les bits par quatre à partir de la droite, en respectant le poids des bits utiles.

#### Solution

On relève SDA pendant les sept premiers états hauts de SCL après START, poids fort en premier.

```text
Cycle    1    2    3    4    5    6    7     8     9
SDA      0    0    1    1    1    0    1     0     0
Champ   A6   A5   A4   A3   A2   A1   A0   R/W   ACK
```

L’adresse sur sept bits est **`001 1101`**. Avec un zéro ajouté à gauche pour la conversion, `0001 1101` donne **`0x1D`**. Le huitième bit indique ici une écriture et le neuvième confirme l’acquittement.

Les rangs à 1 donnent en décimal

$$A=16+8+4+1$$

$$A=29$$

Avec un groupe de seize et treize unités, on retrouve les chiffres 1 et D.

> [!PIEGE]
> En incorporant le bit de direction, on lirait l’octet `0011 1010`, soit `0x3A`. Le DRS1 montre une écriture et la partie B une lecture à la même adresse.

## Partie B — Comment déterminer l’angle d’inclinaison des panneaux ?

La trame de cette partie montre une lecture de l’inclinomètre. Il faut passer des octets reçus au code de mesure, puis à une accélération et enfin à un angle.

**Rappel de cours.** Un octet contient huit bits. Un chiffre hexadécimal en représente quatre. La fiche du capteur indique quels bits portent réellement la mesure et quel facteur permet de la convertir en grandeur physique.

### QB.1
> [!INDICATION]
> Sur le dessin de la trame, repérer l’accolade qui délimite la réponse du capteur. Comparer l’ordre des données avec le tableau du DTS4.

#### Solution

Le DTS4 place les mesures des axes X, Y puis Z dans la réponse. Après l’indication de lecture `R1D`, les deux premiers octets de données concernent X.

- Le registre `OUT_X_MSB` contient l’octet de poids fort **`0x1E`**.
- Le registre `OUT_X_LSB` contient l’octet de poids faible **`0xC0`**.

### QB.2
> [!INDICATION]
> Écrire les quatre chiffres hexadécimaux sur seize bits en conservant les zéros initiaux.

> [!INDICATION]
> Dans le schéma du DTS4, localiser D13 et D0 avant de délimiter le champ utile.

#### Solution

Les deux octets donnent, dans l’ordre, `0001 1110` et `1100 0000`. Le DTS4 indique que les deux derniers bits sont inutilisés. On les retire à droite du mot de seize bits. Les **quatorze bits utiles** de D13 à D0 sont donc

```text
0001 1110 1100 00
```

**Décomposition du mot reçu**

```text
Octet          Hexadécimal   Bits utiles   Bits inutilisés
------------   -----------   -----------   ---------------
Poids fort     1E            0001 1110     Aucun
Poids faible   C0            1100 00       00
```

> [!METHODE]
> Compter les positions conservées. Le premier octet apporte huit bits et le second en apporte six. Le dernier bit utile a le poids 1 dans le code extrait, même s’il occupait le rang 2 dans le mot reçu.

### QB.3
> [!INDICATION]
> Convertir en décimal le champ utile de la question précédente. Contrôler le résultat en repartant du mot de seize bits.

#### Solution

Le bit de signe est nul. L’octet fort `0x1E` vaut 30 et l’octet faible `0xC0` vaut 192. Le premier a un poids de 256 dans le mot brut. Retirer les deux zéros de droite revient à diviser ce mot par quatre.

$$N_X=\frac{30\times 256+192}{2^2}$$

$$N_X=1\,968$$

Le pas de mesure du capteur vaut $0{,}00025\,g$ par unité de code.

$$a_X=N_X\times 0{,}00025\,g$$

$$\boxed{a_X=0{,}492\,g}$$

L’accélération est donc bien voisine de **0,49 g**.

On peut contrôler le décodage directement sur les quatorze bits. En numérotant les positions de droite à gauche à partir de zéro, les bits à 1 ont les rangs 10, 9, 8, 7, 5 et 4.

$$N_X=2^{10}+2^9+2^8+2^7+2^5+2^4$$

Cette somme redonne 1 968. Si l’on conservait les deux zéros inutilisés, on multiplierait artificiellement la mesure par quatre.

### QB.4
> [!INDICATION]
> La grandeur qui entre dans la fonction trigonométrique doit être sans dimension. Reprendre la valeur avant arrondi et vérifier le mode angulaire de la calculatrice.

#### Solution

Pour un panneau immobile, le rapport $a_X/g$ est le sinus de l’angle recherché. Le DTS4 donne

$$\theta_X=\arcsin\left(\frac{a_X}{g}\right)$$

$$\theta_X=\arcsin(0{,}492)$$

$$\boxed{\theta_X\approx 29{,}47^\circ}$$

L’inclinaison vaut donc **+29,5° au dixième de degré**.

> [!PIEGE]
> L’arrondi intermédiaire à 0,49 g donne 29,34°. Pour conserver la précision du capteur, arrondir seulement l’angle final.

## Partie C — Comment piloter l’inclinaison des panneaux ?

Le contrôleur calcule une consigne à partir de la date, de l’heure, des coordonnées géographiques, des dimensions des panneaux et de leur espacement. Il mesure ensuite l’inclinaison réelle.

**Rappel de cours.** Une commande en boucle fermée utilise la mesure de la sortie pour choisir l’action suivante. Une zone morte autour de la consigne évite de corriger en permanence de très petits écarts.

### QC.1
> [!INDICATION]
> Distinguer les paliers et les portions de courbe où l’inclinaison varie.

> [!INDICATION]
> Parmi les portions variables, repérer celle qui traverse l’horizontale en pleine journée, puis celles qui se situent quand le Soleil est bas.

#### Solution

La courbe de septembre présente sept phases successives.

1. **Position nocturne** à l’horizontale, angle nul.
2. **Backtracking du matin** avec une inclinaison progressive vers l’est pour éviter l’ombre.
3. **Inclinaison extrême** au palier de −45°.
4. **Suivi du Soleil** avec augmentation de l’angle et passage par zéro.
5. **Inclinaison extrême** au palier de +45°.
6. **Backtracking du soir** avec diminution de l’inclinaison pour éviter l’ombre.
7. **Position nocturne** à l’horizontale, angle nul.

> [!METHODE]
> Pour identifier une phase, regarder la pente autour du point étudié. À 0°, le panneau peut rester horizontal pendant la nuit ou traverser cette position en plein suivi. Les paliers à −45° et +45° signalent les limites mécaniques de la journée représentée.

### QC.2
> [!INDICATION]
> Remonter la liaison d’alimentation du moteur sur le DTS2, puis poursuivre sur le DTS1.

> [!INDICATION]
> Quand l’éclairement devient faible, existe-t-il une réserve d’énergie entre la source et le moteur ?

#### Solution

D’après les DTS1 et DTS2, les **panneaux photovoltaïques** alimentent le contrôleur local. Son convertisseur fournit 24 V au pont en H, qui alimente le motoréducteur. Il n’y a pas de batterie sur cette chaîne.

Il faut donc **achever le retour à l’horizontale avant la nuit**, tant que la puissance photovoltaïque disponible suffit à faire tourner le moteur.

Le DTS1 montre aussi une alimentation à 230 V. Elle arrive au contrôleur principal. La liaison ZigBee transmet ses ordres au contrôleur local, mais la puissance du moteur vient du circuit photovoltaïque.

### QC.3
> [!INDICATION]
> Essayer de représenter directement avec chaque type proposé un angle négatif comportant un chiffre après la virgule.

#### Solution

Les deux angles peuvent être négatifs ou positifs et comportent des dixièmes de degré. Pour les exprimer directement en degrés entre −60,0° et +60,0°, on retient le type **FLOTTANT**.

```text
ConsigneInclinaison et MesureInclinaison de type FLOTTANT
```

Ces deux variables sont appelées `Consigne` et `Mesure` dans le corps de l’algorithme.

Une variable booléenne ne peut prendre que deux états. Entre −60,0° et +60,0° au pas de 0,1°, on compte 1 201 valeurs possibles, ce qui dépasse les 256 valeurs d’un octet. Un entier permettrait un codage en dixièmes de degré à condition de changer d’unité et d’adapter les tests du DRS2. Le type flottant conserve l’unité choisie dans l’algorithme.

### QC.4
> [!INDICATION]
> Si l’angle mesuré dépasse la cible, quel est le signe de l’erreur calculée dans l’ordre du DRS2 ?

> [!INDICATION]
> Le second test doit déclencher une diminution de l’angle seulement au-delà de la tolérance. Examiner aussi le cas d’égalité.

#### Solution

On pose $e=\text{Consigne}-\text{Mesure}$. Tourner vers l’ouest augmente l’angle et tourner vers l’est le diminue. Le test de la deuxième boucle est donc **`(Consigne - Mesure) < -0.5`**. L’algorithme complété du DRS2 s’écrit

```text
VARIABLES
    Consigne et Mesure de type FLOTTANT
DÉBUT
    Consigne ← Inclinaison(p1, p2, p3, p4, p5)
    Mesure ← MesureInclinaison()
    TANT QUE (Consigne - Mesure) > 0.5 FAIRE
        Moteur(Ouest)
        Mesure ← MesureInclinaison()
    FIN TANT QUE
    TANT QUE (Consigne - Mesure) < -0.5 FAIRE
        Moteur(Est)
        Mesure ← MesureInclinaison()
    FIN TANT QUE
    Moteur(Arrêt)
FIN
```

La mesure est actualisée à chaque rotation. La zone d’arrêt comprend les deux seuils de −0,5° et +0,5°.

Pour une consigne fixée, une mesure trop petite donne une erreur positive. En augmentant l’angle, le mouvement vers l’ouest réduit cette erreur.

> [!METHODE]
> Suivre la variable `Mesure` à chaque passage dans la boucle. Sans nouvel appel à `MesureInclinaison()`, un test initialement vrai le resterait.

### QC.5
> [!INDICATION]
> Calculer les quatre écarts avec le même ordre de soustraction. Pour chaque écart, appliquer successivement les deux tests de l’algorithme.

#### Solution

Pour chaque cas du DRS2, l’écart est la consigne diminuée de la mesure.

```text
Cas   Consigne   Mesure   Écart   Commande
---   --------   ------   -----   -------------
1         +26°   +24,7°   +1,3°   Moteur(Ouest)
2         +26°   +25,5°   +0,5°   Moteur(Arrêt)
3         +26°   +25,8°   +0,2°   Moteur(Arrêt)
4         +24°   +25,8°   −1,8°   Moteur(Est)
```

Les quatre commandes sont donc **Ouest, arrêt, arrêt, Est**. Le deuxième cas donne l’arrêt puisque la rotation exige un écart strictement supérieur à 0,5° en valeur absolue.

**Vérification des cas limites.** Pour une consigne de 26°, toute mesure entre 25,5° et 26,5° inclus conduit à l’arrêt. Les cas 2 et 3 appartiennent à cet intervalle. Les cas 3 et 4 ont la même mesure, mais le changement de consigne place le dernier cas hors de la zone d’arrêt.

## Partie D — Comment les informations du site de production sont-elles accessibles par le PC de supervision de l’exploitant ?

Le réseau local relie les équipements de la centrale. L’exploitant dispose de son propre réseau et consulte les informations à distance.

**Rappel de cours.** La portée d’une liaison concerne deux équipements en communication directe. La topologie décrit les liaisons entre les équipements. Dans un message encapsulé, chaque protocole dispose de ses propres champs d’adressage ou de repérage.

### QD.1
> [!INDICATION]
> Identifier les réseaux reliés de chaque côté de A puis de B. Quel équipement oriente les paquets entre réseaux différents ?

#### Solution

**A et B sont des routeurs.** A relie le réseau local Ethernet de l’exploitant à Internet. B relie le réseau local du site de production à Internet. Chacun sert de passerelle entre son réseau local (LAN) et le réseau étendu (WAN) en acheminant les paquets selon leur adresse IP de destination.

### QD.2
> [!INDICATION]
> Utiliser la barre d’échelle du DTS6 pour estimer la distance entre le contrôleur principal et le contrôleur local le plus éloigné.

> [!INDICATION]
> Comparer aussi les distances entre voisins. Quelle topologie du DTS5 peut exploiter ces liaisons successives ?

#### Solution

D’après l’échelle du DTS6, le contrôleur local le plus éloigné se trouve à environ **460 m** du contrôleur principal. Les liaisons directes en étoile du DTS5 sont insuffisantes pour atteindre cette distance, avec 10 m en Bluetooth et jusqu’à 300 m en Wi-Fi.

La portée d’une liaison ZigBee est aussi de 300 m, mais les contrôleurs voisins sont espacés d’environ 100 m ou moins sur les trajets possibles. **Le maillage ZigBee permet de relayer la mesure de proche en proche** jusqu’au contrôleur principal, sans ajouter de répéteur dédié.

Sur le plan, tracer un chemin de la colonne de droite au contrôleur principal. Vérifier la longueur de chaque saut à l’aide de la barre d’échelle. Le débit seul ne permet pas de conclure sur la couverture du terrain.

### QD.3
> [!INDICATION]
> Délimiter les en-têtes à l’aide du DTS7 en comptant depuis le premier octet du préambule.

> [!INDICATION]
> Dans l’en-tête IP, localiser le champ source avant de relever le champ cherché. Poursuivre le comptage à travers l’espace entre les deux groupes d’octets.

#### Solution

Dans le découpage du DTS7, les 22 premiers octets comprennent le préambule et l’en-tête Ethernet. L’en-tête IPv4 de 20 octets débute par `45 00`. Ses huit derniers octets contiennent les deux adresses.

- L’adresse source `C0 A8 C8 14` correspond au serveur SCADA, d’adresse `192.168.200.20`.
- **L’adresse de destination est `C0 A8 C8 64`, soit `192.168.200.100`** en notation décimale pointée. Le destinataire est le contrôleur principal.

On convertit chaque octet séparément. Le dernier octet `64` en hexadécimal vaut $6\times 16+4$ en base dix, soit 100.

**Repérage des octets.** En comptant à partir de 1, l’en-tête IP occupe les octets 23 à 42. La destination occupe les octets 39 à 42, les deux derniers du groupe de gauche et les deux premiers du groupe de droite sur la troisième ligne.

```text
Octet   Conversion    Valeur
-----   -----------   ------
C0      12 × 16 + 0      192
A8      10 × 16 + 8      168
C8      12 × 16 + 8      200
64      6 × 16 + 4       100
```

> [!PIEGE]
> Le premier champ « destination » du DTS7 est une adresse MAC sur six octets. La question demande une adresse IP sur quatre octets.

## Partie E — Conclusion de l’étude

On rassemble les résultats précédents en suivant une seule information. Le serveur de supervision et d’acquisition de données, appelé SCADA, centralise les mesures du site.

### QE.1
> [!INDICATION]
> Partir du capteur et nommer les appareils qui acquièrent, transmettent, centralisent puis affichent l’information.

#### Solution

La mesure d’inclinaison parcourt les équipements suivants, dans le sens de sa remontée vers l’exploitant.

1. **Inclinomètre** → bus I²C → **microcontrôleur du Tracker Controller**, qui détermine l’angle.
2. Microcontrôleur → liaison série → **adaptateur ZigBee** → réseau radio maillé → **Main Controller**.
3. Main Controller → réseau local Ethernet → **serveur SCADA**, qui interroge les équipements et centralise les mesures.
4. Serveur SCADA → **routeur B** du site → Internet → **routeur A** de l’exploitant → réseau local → **PC de supervision**.

> [!METHODE]
> Distinguer les deux sens d’échange. En QD.3, le serveur SCADA adresse une requête au contrôleur principal. Ici, on remonte la mesure reçue en réponse jusqu’à l’écran de l’exploitant. Le passage par le serveur explique comment les mesures de plusieurs équipements sont rassemblées.

## Bilan

Pour vérifier une autre installation de ce type, on peut appliquer quatre contrôles.

- **Énergie et coût.** Exprimer la production et le tarif dans des unités compatibles. Séparer l’investissement initial des dépenses annuelles, puis vérifier que l’année de retour est cohérente avec le gain annoncé.
- **Géométrie et mécanique.** Pour une limite d’ombre, rechercher les deux bords effleurés par le rayon. Pour un effort, choisir les axes avant de projeter et repérer le bras de levier avant de calculer le moment.
- **Chaîne d’énergie.** Repartir d’un module, puis d’une chaîne, d’un bloc et enfin d’un onduleur. À chaque étage, contrôler le produit de la tension par le courant à l’aide du nombre de modules.
- **Chaîne d’information.** Délimiter les champs d’un message avant toute conversion. Garder les bits utiles, appliquer le pas du capteur, puis utiliser l’unité attendue par l’algorithme. Tester une erreur positive, une erreur négative et les deux seuils d’arrêt.

**Pour s’entraîner**, refaire le DRS1 en masquant les annotations puis retrouver l’angle à partir des deux octets de X. Sur le synoptique réseau, suivre ensuite la requête du serveur et le retour de la mesure en deux couleurs. Ce dernier exercice permet de vérifier le sens des échanges et la place de chaque équipement.
