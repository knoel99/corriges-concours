# Bac technologique STI2D — 2I2D SIN, Mayotte 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6dcfee1118d2d9f9e12b49a225621c79a11fa808#diff-8bb8aff9b3e998a57be0595a5ed1387466a64a4f91b13099dd54be48c54c0bca) |

## Présentation du sujet

L’épreuve de 2I2D dure 4 h et porte sur la centrale photovoltaïque de Porette de Nérone, en Corse. La calculatrice en mode examen ou la calculatrice sans mémoire est autorisée. Les documents réponses sont à rendre avec la copie.

- **Partie commune, 12 points et 2 h 30 indicatives.** Les parties 1 à 3 examinent le choix du site, le suivi du Soleil et l’implantation des blocs. Traitez ensuite au choix la partie 4 sur l’ancrage des poteaux ou la partie 5 sur la mesure du vent et le réseau local. La partie 6 sur la chaîne de production électrique est obligatoire.
- **Enseignement spécifique SIN, 8 points et 1 h 30 indicative.** Les cinq parties A à E sont obligatoires. Elles vont de l’acquisition de l’inclinaison à la supervision à distance, en passant par le décodage de données, la commande du moteur et les réseaux.

Les calculs directs de surface, de conversion ou de seuil permettent d’avancer vite. Gardez du temps pour les tracés du DR2 et du DR3 et pour le comptage des créneaux sur le DRS1. Les indications se lisent dans l’ordre. Réessayez le calcul ou le tracé avant d’ouvrir la solution.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

Les comparaisons portent d’abord sur des énergies annuelles. Dans le bilan économique, le coût initial est compté une fois et les flux de fonctionnement sont comptés pour chaque année. Le DR1 fournit des postes de dépense qui complètent le texte.

### Q1.1

> [!INDICATION]
> Lisez les deux cartes du DT1 puis les critères d’implantation. Cherchez un critère lié à la ressource solaire, un au relief et un au raccordement.

#### Solution

Le DT1 indique trois critères favorables au site. **Le climat méditerranéen de la Corse offre un fort ensoleillement. Le terrain est en zone de plaine, compatible avec le critère de pente inférieure à 6°. Le site se trouve dans le périmètre de 5 km d’un poste source**, ce qui limite la longueur du raccordement au réseau.

### Q1.2

> [!INDICATION]
> Identifiez la grandeur dont la tep est une unité. Imaginez la comparaison entre un site photovoltaïque et une culture de biocarburants.

> [!INDICATION]
> Utilisez la quantité d’énergie en MWh associée à une tep pour construire le facteur de conversion.

#### Solution

La tep est une unité d’énergie de référence. Elle exprime sur une même base des productions de sources différentes, comme l’électricité photovoltaïque et l’énergie des carburants.

$$E_{\mathrm{tep}} = \frac{E_{\mathrm{annuelle}}}{11{,}63\ \mathrm{MWh/tep}}$$

La production annoncée est d’environ $5\,700\ \mathrm{MWh}$ par an. On reporte cette valeur dans le quotient.

$$E_{\mathrm{tep}} = \frac{5\,700}{11{,}63}\ \mathrm{tep/an}$$

On obtient **environ 490 tep par an**.

### Q1.3

> [!INDICATION]
> Choisissez la productivité correspondant à la génération de biocarburants demandée. Associez-la à la surface, en laissant les hectares se simplifier dans le calcul.

#### Solution

Avec la productivité maximale annuelle $p$ et la surface $S$ du site, l’énergie annuelle maximale est donnée par la relation suivante.

$$E_{\mathrm{bio}} = S p$$

$$E_{\mathrm{bio}} = 7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_{\mathrm{bio}} = 58{,}5\ \mathrm{tep/an}}$$

### Q1.4

> [!INDICATION]
> Placez l’énergie produite et la consommation annuelle individuelle dans la même unité. Calculez ensuite le nombre de consommations individuelles équivalentes.

#### Solution

On divise l’énergie annuelle produite par la consommation annuelle moyenne par habitant $e_{\mathrm{hab}}$.

$$N = \frac{E_{\mathrm{annuelle}}}{e_{\mathrm{hab}}}$$

$$N = \frac{5\,700\,000}{2\,300}$$

La centrale fournit l’équivalent de la consommation annuelle d’**environ 2 480 habitants**. Ce nombre dépasse les 1 957 habitants d’Aléria d’environ 520.

> [!METHODE]
> Le quotient de deux énergies annuelles donne ici un nombre d’habitants équivalents. La comparaison porte sur la production et la consommation cumulées sur un an.

### Q1.5

> [!INDICATION]
> Repérez dans le DR1 les paiements liés à la construction et les charges qui reviennent chaque année.

> [!INDICATION]
> Pour la vente, multipliez la production annuelle en kWh par le prix du kWh. Reportez la recette annuelle dans le DR1, puis multipliez-la par 20 pour remplir la dernière colonne.

#### Solution

La recette annuelle est le produit de la production moyenne $E_{\mathrm{an}}$ par le prix de rachat $p$.

$$R_{\mathrm{an}} = p E_{\mathrm{an}}$$

$$R_{\mathrm{an}} = 0{,}15\times 5\,680\,000\ \text{€}$$

Les dépenses récurrentes et les recettes sont multipliées par 20. Le DR1 se complète avec les montants suivants.

| Poste | Investissement | Dépenses annuelles | Dépenses sur 20 ans | Recettes annuelles | Recettes sur 20 ans |
|---|---:|---:|---:|---:|---:|
| Construction de la centrale | 11 800 000 € | — | — | — | — |
| Compensation financière | 110 000 € | — | — | — | — |
| Enfouissement de la ligne | 390 000 € | — | — | — | — |
| Taxe locale | — | 106 500 € | 2 130 000 € | — | — |
| Maintenance | — | 83 500 € | 1 670 000 € | — | — |
| Rachat EDF | — | — | — | 852 000 € | 17 040 000 € |
| **Total** | **12 300 000 €** | **190 000 €** | **3 800 000 €** | **852 000 €** | **17 040 000 €** |

> [!PIEGE]
> L’énoncé donne une production arrondie pour la présentation du site, puis une production moyenne plus précise pour la vente. Utilisez la seconde et convertissez les MWh en kWh avant de multiplier par le tarif.

### Q1.6

> [!INDICATION]
> Partez des recettes cumulées. Reprenez les deux totaux de coûts, en tenant compte de la date à laquelle chacun est payé.

> [!INDICATION]
> Pour vérifier la date de récupération, raisonnez avec l’excédent annuel après paiement des dépenses de fonctionnement.

#### Solution

Le gain sur vingt ans retranche l’investissement initial $I_0$ et les dépenses récurrentes $D_{20}$ des recettes $R_{20}$.

$$G_{20} = R_{20}-D_{20}-I_0$$

$$G_{20} = (17\,040\,000-3\,800\,000-12\,300\,000)\ \text{€}$$

Le **gain est de 940 000 €**. Avec un excédent annuel constant, le temps de retour simple vaut

$$t_{\mathrm{r}} = \frac{I_0}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

L’excédent annuel est de 662 000 €.

$$\boxed{t_{\mathrm{r}} \simeq 18{,}6\ \text{ans}}$$

**La centrale est rentable selon le bilan du DR1. L’investissement est récupéré avant la fin des vingt ans.**

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

Les DR2 et DR3 sont des coupes de deux rangées. La limite géométrique d’une ombre se construit par un rayon rasant un bord du panneau qui fait écran. Une orientation qui capte bien le rayonnement peut demander une correction quand le Soleil est bas.

### Q2.1

> [!INDICATION]
> Sur le DR2, repérez l’origine du rayon sur la trajectoire solaire et le point du panneau 1 par lequel il doit passer. Prolongez son parcours jusqu’à la rangée voisine.

#### Solution

Sur le DR2, tracer à la règle **la droite qui joint le repère solaire « 9 h » au point A**, bord supérieur du panneau 1. Prolonger le rayon au-delà de A vers le panneau 2, dans le sens est vers ouest.

### Q2.2

> [!INDICATION]
> Repérez sur le panneau 2 l’intersection avec le rayon rasant. Regardez de quel côté de ce rayon le panneau 1 intercepte les rayons incidents.

> [!INDICATION]
> Mesurez à la règle la longueur éclairée et la longueur totale le long du panneau. Utilisez le même facteur de largeur pour les deux aires.

#### Solution

Appelons $I$ le point où le rayon prolongé rencontre le panneau 2. **Hachurer la partie allant de $I$ au bord inférieur du panneau 2**, à droite sur la coupe. La partie comprise entre le bord supérieur et $I$ est éclairée.

À largeur identique, le rapport des aires se lit comme un rapport des longueurs sur la coupe.

$$\frac{S_{\mathrm{ecl}}}{S_{\mathrm{tot}}} = \frac{L_{\mathrm{ecl}}}{L_{\mathrm{tot}}}$$

**Environ 40 % de la surface du panneau 2 est éclairée**. Près de 60 % est donc ombragée à 9 h, ce qui réduit la production.

> [!METHODE]
> Mesurez les deux segments sur le plan incliné du panneau. Une mesure à l’écran ou sur une impression donne le même rapport dès lors que l’échelle est identique pour les deux segments.

### Q2.3

> [!INDICATION]
> Cherchez le dernier point du panneau 2 à sortir de l’ombre lorsque le rayon rasant descend sur la coupe.

> [!INDICATION]
> Construisez la droite qui passe par ce point et par A, puis lisez son intersection avec la trajectoire horaire du Soleil.

#### Solution

Relier le **bord inférieur du panneau 2** à A et prolonger la droite au-delà de A jusqu’à la courbe des positions du Soleil. Elle coupe cette courbe près du repère **10 h**. L’ombre disparaît donc **vers 10 h** pour cette inclinaison de 45°.

Quand le Soleil monte davantage, le rayon rasant passant par A descend sous le bord inférieur du panneau 2 dans la coupe du DR2.

### Q2.4

> [!INDICATION]
> Procédez comme sur le DR2, en faisant pivoter ensemble les deux panneaux et en gardant le repère solaire du matin.

> [!INDICATION]
> Comparez les tracés associés à deux inclinaisons voisines pour trouver celle où le rayon rase juste le panneau 2.

#### Solution

Sur le DR3, pour chaque inclinaison testée, joindre le repère « 9 h » au bord supérieur du panneau 1 et prolonger vers le panneau 2, réglé au même angle. Le tracé limite rase le bord inférieur du panneau 2 à la précision du dessin. **On retient une inclinaison de $-20^\circ$ vers l’est à 9 h.**

> [!PIEGE]
> Prenez les extrémités correspondant à la même inclinaison sur les deux rangées. Le repère d’heure reste fixe pendant le changement d’angle.

### Q2.5

> [!INDICATION]
> Appuyez-vous sur l’heure à laquelle l’ombre disparaît pour l’inclinaison étudiée. Avant cette transition, demandez-vous à quoi sert de réduire l’inclinaison.

> [!INDICATION]
> Tracez la perpendiculaire au panneau 1 en son bord supérieur lorsqu’il est en butée. À quelle heure le rayon du Soleil suit-il cette direction ?

#### Solution

Le **backtracking** réduit l’inclinaison pour éviter l’ombre sur la rangée voisine **du début de la matinée jusqu’à 10 h environ** (Q2.3). Sur la journée de septembre représentée page 24, il commence vers 8 h.

Sur le DR3, tracer la perpendiculaire au panneau 1 incliné à $-45^\circ$ en son bord supérieur (point A du DR2). Elle coupe la trajectoire du Soleil vers 11 h. Les panneaux restent donc **en butée à $-45^\circ$ entre 10 h et 11 h environ**. Le **tracking**, qui maintient les panneaux perpendiculaires aux rayons du Soleil, commence **vers 11 h et se poursuit jusqu’à la fin de la matinée**.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

Le quotient des surfaces donne une capacité théorique. Pour une implantation, chaque rectangle de 15 m par 50 m doit tenir entièrement à l’intérieur du contour utile. Le DR4 conduit à raisonner bande par bande.

### Q3.1

> [!INDICATION]
> Calculez le total obtenu en répétant le nombre de panneaux d’une ligne sur toutes les lignes du bloc.

#### Solution

Les 9 lignes comptent chacune 13 panneaux.

$$N_{\mathrm{bloc}} = n_{\mathrm{lignes}} n_{\mathrm{panneaux/ligne}}$$

**Un bloc contient $9\times 13$, soit 117 panneaux.**

### Q3.2

> [!INDICATION]
> L’encombrement au sol d’un bloc est rectangulaire. Comparez sa surface à la surface totale exprimée également en mètres carrés.

#### Solution

La surface d’un bloc est le produit de ses dimensions au sol.

$$S_{\mathrm{bloc}} = 15\ \mathrm{m}\times 50\ \mathrm{m}$$

$$\boxed{S_{\mathrm{bloc}} = 750\ \mathrm{m^2}}$$

Le nombre théorique de blocs se calcule par le rapport des surfaces.

$$N_{\mathrm{th}} = \frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

**La limite théorique est de 104 blocs**, obtenue en divisant $78\,000\ \mathrm{m^2}$ par $750\ \mathrm{m^2}$.

### Q3.3

> [!INDICATION]
> Sur le DR4, repérez le contour intérieur à la zone de circulation et le sens d’implantation donné par le bloc 001.

> [!INDICATION]
> Comparez les longueurs horizontales disponibles en haut et en bas de chaque bande. Tenez compte de la pente du bord gauche et de la découpe à droite de la dernière bande.

#### Solution

Sur le DR4, placer les blocs suivant l’orientation du bloc 001, en partant du bord droit intérieur de chaque bande. Chaque bloc occupe 15 m dans la longueur de la bande. La longueur intérieure de référence est de 510 m, après retrait de 10 m de circulation à chaque extrémité des 530 m. Le bord gauche oblique retire 55 m de longueur utile par bande successive. On utilise le côté le plus étroit de chaque bande. La dernière comporte aussi le retrait de 180 m à droite.

| Bande | Calcul de longueur utilisable | Longueur utilisable | Nombre entier de blocs |
|---|---:|---:|---:|
| 1 | $530-2\times 10$ | 510 m | 34 |
| 2 | $510-55$ | 455 m | 30 |
| 3 | $510-2\times 55$ | 400 m | 26 |
| 4 | $510-3\times 55-180$ | 165 m | 11 |

**L’implantation de 34, 30, 26 et 11 blocs donne bien 101 blocs.**

Par exemple, pour la bande 3, l’oblique a réduit la longueur disponible de deux fois 55 m. Le quotient $400/15$ vaut environ 26,67. En plaçant 26 blocs, on occupe 390 m, avec 10 m libres dans la longueur utile de la bande.

> [!METHODE]
> Les blocs occupent toute la largeur de la bande. Divisez donc la plus petite des deux longueurs horizontales par les 15 m qu’occupe chaque bloc, puis gardez la partie entière du quotient.

### Q3.4

> [!INDICATION]
> Reprenez le nombre de panneaux par bloc et le nombre réel de blocs. Cherchez dans le DT2 la multiplicité associée au module solaire.

#### Solution

$$N_{\mathrm{total}} = N_{\mathrm{blocs}} N_{\mathrm{bloc}}$$

$$N_{\mathrm{total}} = 101\times 117$$

**Les 11 817 panneaux calculés concordent avec le nombre de modules solaires indiqué au DT2.**

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

Pour projeter une force, utilisez le cosinus pour la direction adjacente à l’angle indiqué et le sinus pour la direction opposée. Au pied du poteau, le moment d’une force vaut son intensité multipliée par la distance perpendiculaire entre le pied et la droite d’action. Le sens de rotation fixe le signe.

### Q4.1

> [!INDICATION]
> Considérez les actions du vent sur les panneaux d’un seul portique. Vérifiez leur direction et leur sens avant de sommer les intensités.

#### Solution

Les 13 efforts aérodynamiques ont la même direction et le même sens.

$$F_p = 13 F_a$$

Chaque panneau reçoit une force de $1\ \mathrm{kN}$. **Le portique reprend donc 13 kN.**

### Q4.2

> [!INDICATION]
> Calculez d’abord la part de charge reprise par le poteau du milieu. Décomposez la force oblique suivant les deux axes dessinés.

#### Solution

Le poteau intermédiaire reprend la moitié de la charge du portique.

$$F_{am} = \frac{F_p}{2}$$

$$\boxed{F_{am} = 6{,}5\ \mathrm{kN}}$$

La force est inclinée de $45^\circ$. Ses composantes ont les intensités suivantes.

$$F_t = F_{am}\cos(45^\circ)$$

$$F_v = F_{am}\sin(45^\circ)$$

**Chaque composante vaut environ 4,60 kN.** Sur le dessin, $\vec F_t$ est orientée vers $+x$ et $\vec F_v$ vers le bas.

Avec la convention du dessin, la projection signée selon l’axe vertical vaut donc environ $-4{,}60\ \mathrm{kN}$. L’intensité demandée reste positive.

### Q4.3

> [!INDICATION]
> Repérez le sens de la flèche verticale pour le vent de face. Inversez l’effort normal pour le vent d’arrière et observez l’effet sur le poteau.

#### Solution

Face aux panneaux, $\vec F_v$ est dirigée vers le bas. **Elle comprime le poteau et tend à l’enfoncer.** Pour un vent d’arrière, la force normale change de sens. **La composante verticale est alors dirigée vers le haut et tend à arracher le poteau.**

### Q4.4

> [!INDICATION]
> Dessinez mentalement la droite d’action de la composante horizontale. Mesurez sa distance à E et imaginez l’effet sur la tête du poteau.

> [!INDICATION]
> Associez le sens de rotation obtenu à la convention de signe indiquée dans le texte.

#### Solution

Le bras de levier de la composante horizontale vaut $OE$, soit $1{,}5\ \mathrm m$. Cette force tend à faire tourner le poteau dans le sens horaire, donc le moment est négatif avec la convention du sujet.

$$M_{F_t/E,z} = -OE\,F_t$$

$$M_{F_t/E,z} \simeq -6{,}9\ \mathrm{kN\,m}$$

**Le moment a une intensité d’environ 6,9 kN·m et tend à faire basculer le poteau vers la droite.** Le sol autour de la partie enterrée s’oppose à cette rotation.

> [!PIEGE]
> Le calcul du moment en E utilise la distance de E à la droite d’action de la force. La portion enterrée intervient dans la réaction du sol. E est au niveau du sol sur le schéma.

### Q4.5

> [!INDICATION]
> Rassemblez les sollicitations obtenues dans les questions précédentes. Indiquez quelles réactions la partie enterrée permet au sol d’exercer.

#### Solution

L’enfouissement sur 1,5 m permet de mobiliser des réactions du sol le long du poteau. **L’ancrage s’oppose au déplacement horizontal, au basculement sous le moment de flexion et à l’arrachement lorsque le vent agit par l’arrière.**

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

La caractéristique donne une correspondance entre vitesse et tension. La résolution du CAN se calcule en tension, puis se reporte sur cette caractéristique pour être comparée à l’exigence en vitesse. Les deux dernières questions utilisent le masque IPv4.

### Q5.1

> [!INDICATION]
> Vérifiez l’unité de l’abscisse du DR5 avant de placer le seuil sur la courbe. Relevez ensuite l’ordonnée du point correspondant.

#### Solution

$$v_{\mathrm{seuil}} = \frac{90}{3{,}6}\ \mathrm{m\,s^{-1}}$$

À $25\ \mathrm{m\,s^{-1}}$, la caractéristique du DR5 donne **une tension de 5,0 V**.

### Q5.2

> [!INDICATION]
> Écrivez le nombre de valeurs que peuvent prendre huit bits. Comptez ensuite les intervalles entre le code minimal et le code maximal.

#### Solution

Le CAN possède $2^8$ codes de 0 à 255. D’après les correspondances des codes extrêmes, le pas vaut

$$q = \frac{U_{\max}-U_{\min}}{2^8-1}$$

$$q = \frac{10}{255}\ \mathrm V$$

**Une augmentation d’une unité du mot binaire correspond à environ 39,2 mV.**

> [!PIEGE]
> Une liste de codes numérotés en partant de zéro contient un intervalle de moins que de codes. Relisez les deux correspondances extrêmes imposées par l’énoncé.

### Q5.3

> [!INDICATION]
> Utilisez la pente de la caractéristique du capteur pour traduire le plus petit écart en tension en écart de vitesse.

> [!INDICATION]
> Revenez à l’unité du cahier des charges avant de comparer les deux valeurs.

#### Solution

La droite du DR5 relie $0\ \mathrm V$ à $0\ \mathrm{m\,s^{-1}}$ et $10\ \mathrm V$ à $50\ \mathrm{m\,s^{-1}}$. Un pas de tension $q$ correspond à un pas de vitesse

$$\Delta v = \frac{50\ \mathrm{m\,s^{-1}}}{10\ \mathrm V}\,q$$

$$\Delta v \simeq 0{,}196\ \mathrm{m\,s^{-1}}$$

**Un pas représente environ 0,71 km/h**, inférieur à 3 km/h. La résolution du CAN est donc suffisante pour la précision exigée.

> [!METHODE]
> Le pas de quantification traduit l’écart entre deux codes successifs. Avec un arrondi au code le plus proche, l’erreur de quantification idéale est bornée par un demi-pas. Le pas entier donne ici une comparaison prudente.

### Q5.4

> [!INDICATION]
> Compte tenu du masque, repérez quels bits peuvent varier pour distinguer les hôtes. Les deux configurations extrêmes ont un rôle particulier dans le sous-réseau.

#### Solution

Le masque `255.255.255.0` laisse 8 bits pour la partie hôte. On retire les valeurs réservées à l’adresse de réseau et à l’adresse de diffusion.

$$N_{\mathrm{hotes}} = 2^8-2$$

**Le réseau peut adresser 254 hôtes.**

### Q5.5

> [!INDICATION]
> Appliquez le masque aux deux adresses IPv4. Comparez uniquement les résultats de cette opération pour décider si un routeur est nécessaire entre les deux équipements.

#### Solution

Le ET logique avec le masque conserve les trois premiers octets de chaque adresse. Le dernier octet devient 0, car ses huit bits sont associés à des zéros dans le masque. On obtient donc deux fois l’adresse de réseau **`192.168.200.0`**. Les identifiants d’hôte 201 et 100 sont distincts et utilisables. **Les deux équipements appartiennent au même sous-réseau et peuvent communiquer directement sur le LAN.**

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

Dans une chaîne en série, les modules sont parcourus par le même courant et leurs tensions s’ajoutent. Des branches parallèles ont la même tension et leurs courants s’ajoutent. Repérez à chaque échelle l’association réalisée, du module à l’entrée de l’onduleur.

### Q6.1

> [!INDICATION]
> Dans le DT2, relevez les multiplicités des blocs demandés. Sur le trajet de l’électricité, localisez le composant qui convertit le courant continu en courant alternatif.

#### Solution

Les effectifs proviennent du DT2. La conversion continu–alternatif a lieu à l’onduleur, puis le transformateur élève la tension alternative.

| Élément du DR6 | Nombre | Courant en entrée électrique | Courant en sortie |
|---|---:|:---:|:---:|
| Modules photovoltaïques | **11 817** | — | **DC** |
| Onduleurs | **6** | **DC** | **AC** |
| Transformateurs | **3** | **AC** | **AC** |

### Q6.2

> [!INDICATION]
> Sélectionnez sur le dessin coté du DT3 les deux dimensions qui délimitent la face recevant la lumière. Convertissez-les en mètres avant de calculer.

#### Solution

Le DT3 indique **1 559 mm par 1 046 mm**, avec une épaisseur de **46 mm**. La surface de la face du module se calcule à partir de sa longueur et de sa largeur.

$$S = L l$$

$$S = 1{,}559\ \mathrm m\times 1{,}046\ \mathrm m$$

$$\boxed{S \simeq 1{,}631\ \mathrm{m^2}}$$

### Q6.3

> [!INDICATION]
> L’énoncé donne une puissance reçue par mètre carré. Étendez-la à la face du panneau, puis comparez la puissance électrique délivrée à cette puissance reçue.

#### Solution

Pour l’éclairement énergétique surfacique $G$ de $1\,000\ \mathrm{W\,m^{-2}}$, la puissance reçue est

$$P_{\mathrm{RP}} = G S$$

$$\boxed{P_{\mathrm{RP}} \simeq 1\,631\ \mathrm W}$$

Le rapport entre la puissance électrique nominale et la puissance reçue donne le rendement.

$$\eta_{\mathrm{PV}} = \frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

Pour $P_{\mathrm{nom}}$ de 320 W, **le rendement est d’environ 19,6 %**, ce qui concorde avec le DT3.

> [!METHODE]
> Vérifiez les unités avant l’application numérique. Le produit du flux par unité de surface et de l’aire donne des watts. Le quotient de deux puissances est sans unité et se convertit en pourcentage.

### Q6.4

> [!INDICATION]
> Suivez les fils des deux schémas. Regardez si les modules partagent les mêmes bornes ou si le courant doit passer de l’un dans l’autre.

#### Solution

Dans la **figure 1, les modules sont en série**. Le pôle négatif de l’un est relié au pôle positif de l’autre. Dans la **figure 2, ils sont en parallèle**. Les deux pôles positifs sont reliés ensemble, de même que les deux pôles négatifs.

### Q6.5

> [!INDICATION]
> Faites le calcul d’abord le long d’une chaîne de modules, puis au point de jonction commun aux neuf chaînes. À chaque étape, identifiez la grandeur qui s’additionne.

#### Solution

Les tensions s’additionnent dans les 13 modules en série. Les courants des 9 chaînes parallèles s’additionnent à la sortie du bloc.

$$U_{\mathrm{bloc}} = 13 V_{\mathrm{pm}}$$

$$I_{\mathrm{bloc}} = 9 I_{\mathrm{pm}}$$

Les valeurs numériques utilisent $V_{\mathrm{pm}}$ de 54,7 V et $I_{\mathrm{pm}}$ de 5,86 A.

$$\boxed{U_{\mathrm{bloc}} = 711{,}1\ \mathrm V}$$

$$\boxed{I_{\mathrm{bloc}} = 52{,}74\ \mathrm A}$$

### Q6.6

> [!INDICATION]
> Calculez le quotient entier et le reste de la division du nombre de blocs par le nombre d’onduleurs. Répartissez le reste en équilibrant les charges.

#### Solution

La division euclidienne donne

$$101 = 6\times 16+5$$

**On relie 17 blocs à chacun de cinq onduleurs et 16 blocs au sixième.** Sur le DR7, on peut inscrire 17 pour les onduleurs 1 à 5 et 16 pour l’onduleur 6.

### Q6.7

> [!INDICATION]
> Sur le DR7, suivez le câblage des blocs jusqu’à l’entrée d’un onduleur. Repérez les lignes qui comportent le plus de blocs.

> [!INDICATION]
> Combinez la tension et le courant à l’entrée pour obtenir la puissance que doit accepter cet onduleur.

#### Solution

Les 17 blocs sont en parallèle à l’entrée de chacun des onduleurs les plus chargés. La tension reste de 711,1 V, dans la plage de 500 à 820 V du DT2.

$$I_{\mathrm{entree,max}} = 17 I_{\mathrm{bloc}}$$

$$\boxed{I_{\mathrm{entree,max}} = 896{,}58\ \mathrm A}$$

La puissance électrique continue correspondante vaut

$$P_{\mathrm{entree,max}} = U_{\mathrm{bloc}} I_{\mathrm{entree,max}}$$

$$\boxed{P_{\mathrm{entree,max}} \simeq 638\ \mathrm{kW}}$$

**Il faut donc un onduleur dimensionné pour environ 640 kW côté continu**, capable de recevoir environ 897 A à cette tension. La puissance nominale de sortie s’obtient en tenant compte du rendement de l’onduleur.

> [!PIEGE]
> Dimensionnez chaque onduleur d’après la ligne la plus chargée du DR7. La puissance moyenne par onduleur lisse l’écart entre les lignes à seize et à dix-sept blocs.

## Enseignement spécifique SIN — Système de contrôle des trackers solaires

## Partie A — Comment acquérir l’inclinaison des panneaux ?

La mesure est effectuée sur la carte du Tracker Controller. Sur le bus I2C, SDA porte les données et SCL fournit les instants auxquels les lire. Après START, distinguez l’adresse, le bit de direction et l’acquittement.

### QA.1

> [!INDICATION]
> Distinguez le bloc en contact avec la grandeur à mesurer, le bloc qui exécute les calculs et celui relié à l’extérieur par radio.

#### Solution

Dans la chaîne de mesure de l’inclinaison du DTS2, **l’inclinomètre acquiert** la grandeur, **le microcontrôleur traite** la mesure et **l’adaptateur ZigBee communique** les informations par radio. L’horloge temps réel fournit la date et l’heure au microcontrôleur.

### QA.2

> [!INDICATION]
> Suivez chaque liaison du DTS2 jusqu’aux blocs qu’elle relie. Déterminez s’il s’agit d’une grandeur mesurée ou d’un échange de données par un support identifié.

#### Solution

| Point du DTS2 | Nature de l’information |
|---|---|
| 1 | **Grandeur physique**, inclinaison du panneau |
| 2 | **Information numérique sans fil**, liaison ZigBee |
| 3 | **Information numérique filaire**, liaison I2C |
| 4 | **Information numérique filaire**, liaison série avec l’adaptateur ZigBee |

### QA.3

> [!INDICATION]
> Mesurez la distance entre deux fronts de même sens sur SCL. Vous pouvez compter plusieurs périodes et diviser pour améliorer la précision.

> [!INDICATION]
> Inversez la période exprimée en secondes, puis comparez la cadence au tableau des modes du DTS3.

#### Solution

Deux périodes de SCL occupent environ un carreau sur le DRS1, à $20\ \mathrm{\mu s}$ par carreau.

$$T_{\mathrm{SCL}} \simeq 10\ \mathrm{\mu s}$$

$$f_{\mathrm{SCL}} = \frac{1}{T_{\mathrm{SCL}}}$$

**La fréquence est d’environ 100 kHz**, d’où une cadence nominale de **100 kbit/s** avec un bit par période, soit le **Standard-mode** du DTS3.

> [!METHODE]
> Une période se mesure entre deux fronts montants successifs ou deux fronts descendants successifs. Sur un signal d’horloge, distinguez cette mesure de la durée d’un seul état haut.

### QA.4

> [!INDICATION]
> Pour repérer START, cherchez un changement sur SDA alors que l’horloge est encore au repos.

> [!INDICATION]
> Pour repérer l’acquittement, comptez les créneaux qui suivent START en tenant compte du bit de direction du premier octet.

#### Solution

- **START.** Entourer le premier front descendant de SDA alors que SCL est encore à l’état haut, à environ deux carreaux du bord gauche du quadrillage.
- **Premier ACK.** Après les sept bits d’adresse et le bit de direction, entourer l’état bas de SDA pendant le **neuvième créneau haut** de SCL qui suit START, vers 6,75 carreaux depuis le bord gauche.

> [!PIEGE]
> Un niveau bas de SDA pendant SCL haut peut aussi être un simple bit de données. Pour START, il faut un front descendant de SDA pendant que SCL est haut. L’ACK se repère par sa place après l’octet.

### QA.5

> [!INDICATION]
> Relevez un niveau de SDA par créneau haut de SCL, dans l’ordre de transmission. Prélevez uniquement les bits appartenant au champ adresse.

> [!INDICATION]
> Regroupez les bits par quatre en partant de la droite. Complétez le premier groupe si nécessaire, puis convertissez chaque groupe en un chiffre hexadécimal.

#### Solution

Sur le DRS1, les niveaux de SDA pendant les sept premiers créneaux hauts de SCL après START sont `0 0 1 1 1 0 1`, lus du poids fort au poids faible. Le huitième bit indique la direction de l’échange.

$$\boxed{\mathrm{adresse} = (0011101)_2}$$

En complétant à gauche pour former les groupes $0001$ et $1101$, on lit **l’adresse hexadécimale 0x1D**.

> [!METHODE]
> L’adresse du composant occupe sept bits. Le contrôleur émet ensuite le bit de lecture ou d’écriture. En le joignant aux sept premiers, on obtient l’octet transmis sur le bus, qui a une autre valeur numérique que l’adresse seule.

## Partie B — Comment déterminer l’angle d’inclinaison des panneaux ?

Le DTS4 indique l’ordre des octets et l’emplacement des bits utiles. Le passage à l’angle se fait ensuite à partir de l’accélération rapportée à la pesanteur, selon le modèle donné pour la mesure d’inclinaison.

### QB.1

> [!INDICATION]
> Repérez le début des données juste après le champ d’adresse. Le tableau du DTS4 donne ensuite l’ordre des paires d’octets.

#### Solution

D’après le DTS4, les deux premiers octets de données, après l’adresse de lecture, donnent la mesure sur l’axe X. Dans la trame de la page 23, on lit **OUT_X_MSB = 0x1E** et **OUT_X_LSB = 0xC0**.

### QB.2

> [!INDICATION]
> Convertissez chaque chiffre hexadécimal sur quatre bits. Collez les deux octets dans l’ordre donné par le DTS4 et repérez les bits de remplissage.

#### Solution

Les deux octets assemblés dans l’ordre MSB puis LSB donnent `0001 1110 1100 0000`. Les deux derniers zéros sont les bits inutilisés du registre. **Les 14 bits utiles sont `00011110110000`.**

> [!PIEGE]
> Le DTS4 place les bits de remplissage à droite du mot. Repérez leur position avant la conversion décimale pour conserver le bon poids des bits utiles.

### QB.3

> [!INDICATION]
> Convertissez le mot utile en décimal en tenant compte de son bit de signe. Appliquez ensuite le poids d’une unité de code donné par le DTS4.

#### Solution

Le mot utile commence par 0. Sa valeur est positive et vaut **1 968** en décimal. Avec le pas $q_a$ de $0{,}00025\,g$ par unité, on obtient

$$a_X = 1\,968\,q_a$$

$$\boxed{a_X = 0{,}492\,g}$$

L’accélération est bien **proche de $0{,}49\,g$**.

On peut contrôler la conversion en repassant par l’hexadécimal. Le mot utile s’écrit en hexadécimal `07B0`, et sa valeur décimale $N$ s’obtient par

$$N = 7\times 16^2+11\times 16$$

### QB.4

> [!INDICATION]
> Lisez la relation du DTS4. Donnez à l’arc sinus la valeur de l’accélération exprimée en unités de pesanteur et vérifiez le mode angulaire de votre calculatrice.

#### Solution

Pour utiliser la formule du DTS4, l’accélération est exprimée en unités de $g$.

$$\theta_X = \arcsin\!\left(\frac{a_X}{g}\right)$$

Avec $a_X/g$ de 0,492 et un calcul en degrés, on trouve

$$\boxed{\theta_X \simeq +29{,}5^\circ}$$

> [!METHODE]
> Gardez toutes les décimales de l’accélération disponible pour l’arc sinus, puis arrondissez l’angle final. En mode radians, convertissez le résultat en degrés.

## Partie C — Comment piloter l’inclinaison des panneaux ?

La courbe journalière distingue les phases de suivi, les butées et les positions adaptées aux moments où le Soleil est bas. Dans l’algorithme, le signe de l’écart indique dans quel sens modifier l’angle, tandis que son amplitude détermine s’il faut commander le moteur.

### QC.1

> [!INDICATION]
> Sur la courbe, distinguez les paliers, la variation de suivi et les portions incurvées au début ou à la fin de l’éclairement.

> [!INDICATION]
> Pour classer les paliers, vérifiez s’ils atteignent une butée mécanique ou correspondent à des panneaux horizontaux en dehors de la journée utile.

#### Solution

| Repère sur la courbe | Étape |
|---|---|
| 1 | **Position nocturne**, panneaux horizontaux |
| 2 | **Backtracking** du matin |
| 3 | **Inclinaison extrême** vers l’est, $-45^\circ$ |
| 4 | **Suivi** du Soleil |
| 5 | **Inclinaison extrême** vers l’ouest, $+45^\circ$ |
| 6 | **Backtracking** de fin de journée |
| 7 | **Position nocturne**, panneaux horizontaux |

### QC.2

> [!INDICATION]
> Remontez du motoréducteur vers la source en suivant les liaisons d’alimentation sur les DTS1 et DTS2. Demandez-vous jusqu’à quel moment cette source reste disponible.

#### Solution

**Les panneaux photovoltaïques fournissent l’électricité du motoréducteur.** Le convertisseur du Tracker Controller alimente le pont en H sous 24 V et ce pont alimente le moteur. Il faut **commander la position nocturne tant que l’ensoleillement fournit encore assez d’énergie**, avant la tombée de la nuit.

### QC.3

> [!INDICATION]
> Testez si chaque type proposé peut coder à la fois un signe et des dixièmes de degré dans l’unité utilisée par l’algorithme.

#### Solution

**Consigne et Mesure sont de type FLOTTANT.** Exprimées en degrés, elles peuvent être négatives et comporter une décimale, par exemple $-12{,}3^\circ$.

### QC.4

> [!INDICATION]
> La première boucle commande une augmentation de l’angle. Identifiez le signe de l’écart quand la mesure dépasse la valeur visée.

> [!INDICATION]
> Appliquez la même tolérance à la rotation dans l’autre sens et conservez le caractère strict de la comparaison.

#### Solution

L’ouest correspond à une augmentation de l’angle et l’est à une diminution. La seconde boucle doit donc commander la rotation vers l’est quand **`(Consigne - Mesure) < -0.5`**.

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

Le seuil de $0{,}5^\circ$ s’applique dans chaque sens. L’intervalle d’arrêt est fermé, de $-0{,}5^\circ$ à $+0{,}5^\circ$ pour l’écart consigne moins mesure.

> [!PIEGE]
> L’écart est défini dans un ordre précis, consigne moins mesure. Relisez les conventions est et ouest avant d’associer un test à une commande.

### QC.5

> [!INDICATION]
> Calculez d’abord l’écart signé dans chaque colonne. Testez-le par rapport aux deux seuils et vérifiez le cas d’égalité avec un seuil.

#### Solution

| Consigne | Mesure | Consigne − Mesure | Commande |
|---:|---:|---:|---|
| $+26^\circ$ | $+24{,}7^\circ$ | $+1{,}3^\circ$ | **Moteur(Ouest)** |
| $+26^\circ$ | $+25{,}5^\circ$ | $+0{,}5^\circ$ | **Moteur(Arrêt)** |
| $+26^\circ$ | $+25{,}8^\circ$ | $+0{,}2^\circ$ | **Moteur(Arrêt)** |
| $+24^\circ$ | $+25{,}8^\circ$ | $-1{,}8^\circ$ | **Moteur(Est)** |

L’écart de $+0{,}5^\circ$ appartient à la zone d’arrêt, puisque le test de rotation est strict.

## Partie D — Comment les informations du site de production sont-elles accessibles par le PC de supervision de l’exploitant ?

Le synoptique superpose trois types de liaisons, le réseau radio des trackers, le réseau Ethernet local et le WAN. Le DTS7 décrit où se trouve chaque champ dans la trame Ethernet. Servez-vous de la taille des en-têtes pour repérer les octets de l’adresse.

### QD.1

> [!INDICATION]
> Pour chaque équipement, repérez d’un côté le réseau Ethernet et de l’autre le WAN. Quel équipement permet à des paquets de passer d’un réseau IP à l’autre ?

#### Solution

**A est le routeur de l’exploitant et B le routeur du site de production.** Chacun relie son LAN Ethernet au WAN et achemine les paquets IP entre ces réseaux.

### QD.2

> [!INDICATION]
> Estimez la distance jusqu’à un tracker éloigné à l’aide de l’échelle du DTS6. Comparez-la aux portées directes du DTS5.

> [!INDICATION]
> Comparez les topologies possibles, la consommation et le débit nécessaire à l’échange de mesures courtes.

#### Solution

Le DTS6 situe les trackers les plus éloignés à **environ 470 m** du Main Controller d’après l’échelle du plan. La portée de 10 m du Bluetooth du DTS5 est insuffisante. Le Wi-Fi en étoile y est donné pour une portée maximale de 300 m et une consommation de 0,2 W. **ZigBee permet de relayer les messages entre trackers en réseau maillé**, avec une portée de 300 m par liaison selon le tableau et une consommation de 90 µW. Sur le DTS6, le Tracker Controller de la colonne centrale situé à hauteur du Main Controller peut servir de relais. Il se trouve à environ 260 m de ce dernier et à moins de 220 m des trackers de la colonne la plus à droite. Le débit de ZigBee, de 20 à 250 kbit/s, convient à l’échange de mesures et de consignes.

> [!METHODE]
> Vérifiez d’abord la portée d’un lien direct. En réseau maillé, chaque relais raccourcit le trajet radio élémentaire, à condition qu’il existe une suite de liaisons à portée.

### QD.3

> [!INDICATION]
> Délimitez l’en-tête Ethernet à partir de sa longueur dans le DTS7. Repérez la position de l’adresse de destination à l’intérieur de l’en-tête IPv4.

> [!INDICATION]
> Comptez quatre octets et convertissez leur valeur en décimal octet par octet, dans le même ordre.

#### Solution

Le préambule et le SFD sont inclus dans les 22 octets de l’en-tête Ethernet du DTS7. L’en-tête IPv4 débute donc au 23ᵉ octet, par `45`. Ses quatre derniers octets, de rangs 39 à 42 dans la trame, donnent l’adresse IP destinataire.

**En hexadécimal, l’adresse est `C0 A8 C8 64`. En notation décimale pointée, elle est `192.168.200.100`.**

Le premier octet de l’en-tête IP, `45`, indique une version 4 et une longueur de cinq mots de 32 bits, soit 20 octets. Le champ source situé juste avant le champ destination est `C0 A8 C8 14`.

| Octet de destination en hexadécimal | Conversion en décimal |
|---|---:|
| C0 | $12\times16+0$ soit 192 |
| A8 | $10\times16+8$ soit 168 |
| C8 | $12\times16+8$ soit 200 |
| 64 | $6\times16+4$ soit 100 |

> [!PIEGE]
> La trame contient des adresses MAC dans son en-tête Ethernet, puis deux adresses IP dans son en-tête IPv4. Le DTS7 précise leur longueur ainsi que l’ordre source et destination.

## Partie E — Conclusion de l’étude

Suivez le parcours de la mesure dans le sens de sa remontée vers la supervision. Les documents de la partie spécifique donnent successivement les liaisons sur la carte, sur le site et vers l’exploitant.

### QE.1

> [!INDICATION]
> Déroulez la chaîne à partir du capteur. Suivez d’abord les liens à l’intérieur du Tracker Controller, puis rejoignez le serveur qui centralise les mesures et enfin le poste à distance.

#### Solution

**L’inclinomètre transmet la mesure par bus I2C au microcontrôleur du Tracker Controller.** Celui-ci la transmet par liaison série à l’adaptateur ZigBee, puis par radio au **Main Controller**. Le **serveur SCADA** récupère cette mesure sur le LAN Ethernet du site. Du serveur, la mesure rejoint le **routeur B**, traverse Internet et passe par le **routeur A** jusqu’au **PC de supervision de l’exploitant**.

> [!METHODE]
> Lisez d’abord le diagramme interne du Tracker Controller pour identifier les blocs traversés. Utilisez ensuite le synoptique de la partie D pour placer le serveur et les deux passerelles du parcours externe.

## Bilan

La partie commune s’appuie sur trois types de vérification.

- **Énergie et coûts.** Revenez à une unité commune avant de calculer un rendement, de comparer deux productions ou d’utiliser un prix au kWh. Séparez le coût initial des dépenses annuelles dans le calcul du retour sur investissement.
- **Lecture en coupe et implantation.** Repérez le rayon limite pour un problème d’ombre et la longueur minimale pour un rectangle à inscrire. En mécanique, marquez la droite d’action de la force et le point auquel on calcule le moment.
- **Chaîne de production.** Identifiez le type de courant à chaque interface. À chaque regroupement de modules, appliquez les règles de tension et de courant correspondant au câblage observé.

Pour les exercices SIN, refaites une lecture d’oscillogramme en posant la base de temps puis les positions des bits. Revoyez la conversion binaire–hexadécimal, le poids d’un bit et l’application d’un masque IPv4. En commande, testez les deux signes de l’écart et les valeurs aux seuils. En supervision, nommez le support entre chaque paire d’équipements et repérez à quel endroit les mesures sont regroupées.
