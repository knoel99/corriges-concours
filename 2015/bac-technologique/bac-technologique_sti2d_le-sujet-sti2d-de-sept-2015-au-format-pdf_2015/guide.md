# Bac technologique STI2D — Le sujet STI2D de Sept 2015 au format Pdf 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_le-sujet-sti2d-de-sept-2015-au-format-pdf_2015/guide.md) |

## Présentation du sujet

Comment améliorer le confort des habitants d’une maison près de Lyon tout en réduisant leur consommation d’électricité ? L’épreuve d’enseignements technologiques transversaux (15ET2DMLR3, coefficient 8) étudie deux usages de l’énergie solaire. Elle dure **4 h**, calculatrice autorisée, sans autre document que le dossier fourni.

| Partie indépendante | Temps conseillé | Travail demandé |
|---|---:|---|
| 1 — Le conduit de lumière, Q1.1 à Q1.6 | 1 h | Lire une carte d’éclairement, calculer un flux transmis et comparer deux bilans annuels. |
| 2 — Le chauffe-eau solaire individuel, Q2.1 à Q2.22 | 3 h | Identifier les circuits, estimer la production et les besoins, étudier le coût et les impacts, puis vérifier l’isolation et la régulation. |

Les questions de repérage Q1.2 et Q2.1 à Q2.3 ainsi que le calcul de chaleur de la Q2.6 sont de bons points de départ. Les lectures les plus délicates concernent l’orientation des capteurs, le passage d’un graphique de pompe à l’autre et les conditions de changement d’état.

Dans les trois heures de la seconde partie, on peut consacrer 1 h 15 à la production et au bilan sur vingt ans, 35 min à l’isolation, 55 min au circulateur et à la régulation, puis 15 min à la synthèse et à la vérification des quatre documents réponses à rendre. Les tableaux ci-dessous indiquent les cases, les couleurs et les points à reporter sur les DR1 à DR4.

## Partie 1 — Le conduit de lumière

La famille veut conserver une façade sans baie sur rue. Il faut localiser les zones sombres, déterminer ce qu’apporte un conduit, puis vérifier si la solution à deux conduits est utile sur l’année.

**Rappel de cours.** Le flux lumineux $\Phi$ mesure la quantité de lumière émise ou reçue par unité de temps, en lumens (lm). L’éclairement $E$ mesure le flux reçu par unité de surface, en lux (lx). Lorsque l’éclairement est uniforme, on a

$$E=\frac{\Phi}{S}$$

Le facteur de lumière du jour (FLJ) compare l’éclairement naturel intérieur en un point à l’éclairement horizontal extérieur simultané, sous ciel couvert. Il s’exprime en pourcentage.

$$\mathrm{FLJ}=100\,\frac{E_{\mathrm{int}}}{E_{\mathrm{ext}}}$$

### Q1.1

> [!INDICATION]
> Repérer le séjour sur le plan de la page 3. Suivre mentalement un trajet depuis sa baie jusqu’au fond de la pièce sur la première carte du DT1.

> [!INDICATION]
> Lire deux valeurs éloignées l’une de l’autre et chercher dans la légende à partir de quel FLJ la situation est jugée satisfaisante.

#### Solution

Le séjour de 44,62 m² s’étend loin de la baie visible en bas du plan. La façade sur rue ne comporte aucune fenêtre dans cette pièce. Plus on avance vers le fond, plus la portion de ciel visible par la baie se réduit.

| Emplacement sur la figure 1 | FLJ lu | Interprétation d’après le DT1 |
|---|---:|---|
| Au voisinage de la baie | 3 à 5 % | Zone bien éclairée |
| En s’éloignant vers le centre | 0,7 % | Faible |
| Vers le fond et le mur de droite | 0,1 à 0,4 % | Insuffisant |

Un FLJ de 0,1 % signifie qu’il ne parvient en ce point qu’un millième de l’éclairement extérieur. Une grande partie du séjour se situe sous le seuil de 1 % qui donne accès à la classe « satisfaisant ». **Le contraste avec la zone proche de la baie et la faiblesse de l’apport au fond expliquent l’inconfort.**

### Q1.2

> [!INDICATION]
> Sur la vue éclatée du DT2, suivre le trajet d’un rayon de la toiture au plafond du séjour. Associer à chaque ensemble une fonction optique.

#### Solution

La toiture offre une vue du ciel plus dégagée que le fond de la pièce. Trois ensembles permettent d’y prélever de la lumière et de l’amener dans le logement.

1. **La collecte.** La coupole du collecteur reçoit la lumière naturelle. La sortie de toit et la jupe d’étanchéité assurent son intégration dans la couverture.
2. **Le transport.** Dans le convoyeur, la lumière se réfléchit plusieurs fois sur les parois intérieures. Des éléments coudés permettent de décaler la sortie si les locaux l’exigent.
3. **La diffusion.** Le diffuseur prismatique placé au plafond répartit le flux dans le séjour.

Le système conserve la lumière sous forme de rayonnement tout au long du trajet. Aucun éclairage électrique n’est nécessaire au fonctionnement du conduit.

### Q1.3

> [!INDICATION]
> Choisir la surface indiquée par « par m² ». Que donne le produit de cette surface par l’éclairement en lux ?

> [!INDICATION]
> Après la division par le flux d’un tube, vérifier le flux disponible avec chacun des deux entiers qui encadrent le quotient.

#### Solution

Pour une surface de 1 m², on calcule le flux incident par

$$\Phi=ES$$

$$\Phi=35\,000\times 1\ \mathrm{lm}$$

L’apport vaut donc **35 000 lm par m²**. La longueur de 1,20 m caractérise le tube. Le flux indiqué de 3 400 lm vaut déjà pour un tube entier.

En supposant que la totalité du flux éclaire le mètre carré de référence, le nombre théorique de tubes vaut

$$n=\frac{\Phi}{\Phi_{\mathrm{tube}}}$$

$$n=\frac{35\,000}{3\,400}$$

$$n\approx 10{,}29$$

Dix tubes donnent 34 000 lm, en deçà de la cible. Onze tubes donnent 37 400 lm. **Il faut au moins 11 tubes entiers pour atteindre le flux de référence.**

> [!PIEGE]
> Cette comparaison donne un ordre de grandeur du flux extérieur. Elle ne fixe aucune consigne d’éclairage de 35 000 lx à l’intérieur du séjour.

### Q1.4

> [!INDICATION]
> Repérer sur la coupe du DT3 la forme du diffuseur et la cote de la partie droite. Lire ensuite les trois facteurs dans une seule colonne du tableau.

> [!INDICATION]
> Convertir le diamètre en mètres et calculer l’aire du disque. Chaque élément ne transmet qu’une fraction du flux qu’il reçoit.

#### Solution

La coupe montre un diffuseur rond et une longueur droite de 600 mm. Dans la colonne 375 mm, on relève les coefficients suivants.

| Élément | Ligne du DT3 | Facteur multiplicatif |
|---|---|---:|
| Collecteur | Transmission $T_1$ | 0,81 |
| Convoyeur | Rendement $\eta$ à 0,60 m | 0,98 |
| Diffuseur | Transmission $T_2$ du modèle rond | 0,91 |

La section est un disque de diamètre 0,375 m.

$$S=\frac{\pi D^2}{4}$$

$$S=\frac{\pi\times 0{,}375^2}{4}\ \mathrm{m^2}$$

$$S\approx 0{,}11045\ \mathrm{m^2}$$

Sous l’éclairement extérieur de la Q1.3, le flux intercepté vaut

$$\Phi_0=E_{\mathrm{ext}}S$$

$$\Phi_0\approx 3\,866\ \mathrm{lm}$$

Après les trois transmissions successives, il reste

$$F_t=E_{\mathrm{ext}}S T_1T_2\eta$$

$$F_t=35\,000\times\frac{\pi(0{,}375)^2}{4}\times 0{,}81\times 0{,}91\times 0{,}98$$

$$\boxed{F_t\approx 2\,792\ \mathrm{lm}\ \text{par conduit}}$$

> [!METHODE]
> Le produit des trois facteurs vaut environ 0,72. Retrouver un peu moins des trois quarts du flux intercepté permet de contrôler le calcul. Utiliser le diamètre à la place du rayon dans l’aire multiplierait le résultat par quatre.

### Q1.5

> [!INDICATION]
> Reprendre exactement les zones défavorisées en Q1.1. Que devient le contour correspondant au premier niveau acceptable du DT1 ?

#### Solution

Les deux zones circulaires de la figure 2 correspondent aux apports des deux diffuseurs. Au fond du séjour, on lit maintenant environ 4 % là où la première carte indiquait à peine 0,1 %. Entre les deux zones, on trouve des valeurs de 3 à 4 %. Près du diffuseur inférieur, le FLJ atteint localement 7 %, dans la classe « excellent ».

L’essentiel du séjour est désormais du côté favorable du contour à 1 %. **Les deux conduits répondent au problème posé** en apportant directement la lumière dans les zones éloignées de la baie. Il subsiste des endroits moins éclairés vers l’escalier et l’entrée.

> [!METHODE]
> La carte renseigne sur la répartition dans l’espace. Pour savoir pendant combien d’heures l’éclairage artificiel reste nécessaire, il faut une étude qui tienne compte de l’heure et de la saison.

### Q1.6

> [!INDICATION]
> Comparer les colonnes annuelles des DT4 et DT5 après avoir vérifié que les durées d’occupation sont identiques.

> [!INDICATION]
> Distinguer durée d’éclairage, autonomie, confort et énergie. Choisir un mois d’hiver et un mois d’été pour nuancer la conclusion annuelle.

#### Solution

Les deux scénarios portent sur 2 695 h d’occupation. Sur les graphiques horaires, la plage pendant laquelle le jour couvre la consigne s’élargit. Les données annuelles permettent de quantifier cet effet.

| Indicateur | DT4 sans conduit | DT5 avec deux conduits | Évolution |
|---|---:|---:|---:|
| Éclairage artificiel | 1 949 h | 1 262 h | 687 h de moins |
| Autonomie lumineuse | 27 % | 53 % | 26 points de plus |
| Durée de confort | 1 133 h | 1 556 h | 423 h de plus |
| Taux de confort | 41 % | 57 % | 16 points de plus |
| Électricité consommée | 51 kWh | 34 kWh | 17 kWh de moins |

Avec les conduits, l’autonomie est meilleure chaque mois. En juin, elle passe de 50 à 87 %. En janvier, elle ne passe que de 8 à 21 %. L’éclairage artificiel demeure utile, en particulier au début et à la fin des journées d’hiver.

Le gain annuel s’obtient par différence des consommations.

$$\Delta E=E_{\mathrm{sans}}-E_{\mathrm{avec}}$$

$$\boxed{\Delta E=17\ \mathrm{kWh/an}}$$

Rapporté à la situation initiale, ce gain vaut

$$g=100\,\frac{\Delta E}{E_{\mathrm{sans}}}$$

$$g\approx 33{,}3\,\%$$

**Les conduits réduisent d’un tiers la consommation d’éclairage du séjour et augmentent le temps de confort.**

> [!PIEGE]
> Un passage de 27 à 53 % représente 26 points d’autonomie. L’économie d’énergie se calcule séparément, à partir des kWh des colonnes annuelles. Les consommations mensuelles affichées en nombres entiers ne redonnent pas ces totaux : additionnées, elles font 45 kWh sans conduit et 27 kWh avec conduits.

## Partie 2 — Le chauffe-eau solaire individuel (CESI) – ATLANTIC SOLERIO

Les deux capteurs thermiques chauffent de l’eau glycolée. Un circulateur la conduit à l’échangeur du ballon. On étudie successivement le trajet de l’énergie, la part des besoins couverte par le soleil, les pertes de stockage et les décisions du régulateur.

**Rappel de cours.** Un diagramme d’exigences énonce ce que le système doit faire. Une relation « satisfy » relie à chaque exigence le composant qui la satisfait. Le schéma fluidique permet ensuite de savoir où passent les fluides et à quel endroit ils échangent de la chaleur.

### Q2.1

> [!INDICATION]
> Lire les exigences qui reçoivent une flèche « satisfy » depuis une case vide du DR1. Chercher dans le DT6 l’organe qui réalise le verbe de chaque exigence.

#### Solution

Le rayonnement chauffe un fluide. Ce fluide circule jusqu’à l’eau stockée, à laquelle il transmet sa chaleur. Si le soleil manque, un autre organe apporte le complément.

| Case vide de haut en bas | Exigence | Nom à porter sur le DR1 | Indice sur le DT6 |
|---|---|---|---|
| 1 | 1.1.1 — Chauffer un fluide | **Capteurs solaires thermiques** | Panneaux recevant le rayonnement |
| 2 | 1.2.1 — Assurer la circulation | **Pompe de circulation** | Circulateur sur le retour vers le toit |
| 3 | 1.3.1 et 1.3.2 — Stocker l’eau | **Ballon de stockage** | Même cuve pour l’arrivée froide et le départ chaud |
| 4 | 1.5.1 — Restituer l’énergie solaire | **Échangeur solaire** | Serpentin en partie basse |
| 5 | 1.5.2 — Pallier l’insuffisance d’ensoleillement | **Résistance électrique d’appoint** | Élément chauffant relié à l’alimentation électrique |

Les trois cases déjà renseignées désignent le fluide caloporteur, les sondes de température et l’unité de régulation. Les sondes mesurent les températures et le régulateur commande le circulateur.

### Q2.2

> [!INDICATION]
> Partir du compteur d’eau pour repérer les deux destinations de l’eau froide. Repartir ensuite de la pompe et suivre la conduite jusqu’à revenir au point de départ.

> [!INDICATION]
> Sur le serpentin et sur le mitigeur, se demander si les fluides sont séparés par une paroi ou s’ils se rejoignent.

#### Solution

Sur le DR2, inscrire **capteur solaire** à gauche du panneau incliné et **pompe de circulation** au-dessus du symbole circulaire à triangle. À droite de la cuve, les trois pointillés désignent, de haut en bas, le **ballon**, la **résistance électrique** et le **serpentin échangeur**.

| Couleur | Parcours à suivre |
|---|---|
| **Vert, eau glycolée** | Sortie haute du capteur, conduite descendante vers le ballon, intérieur du serpentin, retour par le circulateur et le clapet jusqu’à l’entrée basse du capteur. Fermer la boucle dans le capteur. Colorier les branches de ce circuit vers le purgeur, le manomètre, la soupape et le vase d’expansion. |
| **Bleu, eau froide sanitaire** | Du compteur à droite jusqu’au groupe de sécurité puis au bas du ballon. Colorier aussi la branche verticale avec clapet qui rejoint l’entrée inférieure du mitigeur. |
| **Rouge, eau chaude sanitaire** | Du haut du ballon à l’entrée gauche du mitigeur, puis du mitigeur jusqu’à la flèche de sortie d’eau chaude mitigée. |

L’eau froide arrive en bas du ballon et l’eau chaude est prélevée en haut. La paroi du serpentin isole l’eau glycolée de l’eau sanitaire. Le mitigeur mélange les deux arrivées d’eau sanitaire pour régler la température de distribution.

### Q2.3

> [!INDICATION]
> Rechercher à quel endroit l’énergie du rayonnement devient de la chaleur dans le circuit primaire, puis où cette chaleur passe à l’eau du logement.

#### Solution

Le **capteur solaire thermique** absorbe le rayonnement et cède de la chaleur à l’eau glycolée en circulation. Dans le ballon, la paroi du **serpentin échangeur** transmet cette chaleur du fluide primaire chaud à l’eau sanitaire plus froide.

> [!PIEGE]
> La pompe déplace le fluide. Pour justifier un transfert thermique, préciser la source de chaleur et le milieu qui la reçoit à chacun des deux endroits retenus.

### Q2.4

> [!INDICATION]
> Sur le plan de la page 6, tracer une perpendiculaire au grand côté du panneau vers la face exposée. Mesurer l’écart de cette direction au sud. Le texte au-dessus du plan donne l’inclinaison.

> [!INDICATION]
> Dans le DT6, relever l’énergie près de l’étoile de Lyon, puis lire les courbes aux angles du projet. Pour passer du mètre carré à l’installation, identifier la surface réellement exposée au rayonnement utile.

#### Solution

La face exposée regarde vers le sud-ouest, à environ 30° du sud. L’inclinaison de 45° est donnée par rapport à l’horizontale.

| Donnée | Lecture | Valeur retenue |
|---|---|---:|
| Énergie reçue $E$ | Étoile de Lyon entre 3,8 et 4,0 | ≈ 3,9 kWh/m² par jour |
| Facteur $f_i$ | Courbe du haut à 45° | ≈ 1,00 |
| Facteur $f_o$ | Branche ouest de la courbe du bas à 30° | ≈ 0,96 |
| Facteur $f_c$ | Donnée du sujet pour le fluide | 0,90 |

La formule de la page 6 comprend un facteur $1/2$. Elle donne l’énergie journalière disponible par mètre carré de capteur.

$$E_s=\frac{1}{2}E f_i f_o f_c$$

$$E_s\approx 0{,}5\times 3{,}9\times 1{,}00\times 0{,}96\times 0{,}90$$

$$\boxed{E_s\approx 1{,}68\ \mathrm{kWh\,m^{-2}\,jour^{-1}}}$$

Le DT6 distingue la surface hors tout de 2,30 m² et la surface d’entrée de 2,00 m² par capteur. Cette dernière coïncide avec la surface de l’absorbeur. On dispose donc de 4,00 m² utiles. En conservant les décimales intermédiaires,

$$E_{\mathrm{installation}}=2S_{\text{entrée}}E_s$$

$$E_{\mathrm{installation}}\approx 4{,}00\times 1{,}6848\ \mathrm{kWh/jour}$$

$$\boxed{E_{\mathrm{installation}}\approx 6{,}74\ \mathrm{kWh/jour}}$$

La précision est celle d’une lecture graphique. Par exemple, une lecture de 4,0 kWh/m² par jour, sur la courbe proche de Lyon, conduit avec les mêmes facteurs à environ 6,9 kWh/jour.

> [!PIEGE]
> Les pointillés du DT6 illustrent des lectures à 25° d’inclinaison et à 50° vers l’est. Replacer les angles de la maison sur les axes avant de relever les facteurs. Sur ces graphiques, la graduation 1 se trouve en bas.

### Q2.5

> [!INDICATION]
> Sur chacune des deux courbes du DT6, chercher l’angle pour lequel le facteur multiplicatif est le plus proche de l’unité. Identifier le réglage qui offre la plus grande marge de progrès.

#### Solution

À 45°, le facteur d’inclinaison est déjà très proche de son maximum, obtenu vers 40°. L’orientation actuelle conserve environ 96 % de l’apport disponible à inclinaison identique et plein sud.

**Faire pivoter les capteurs d’environ 30° vers le sud** et veiller à ce qu’aucun obstacle ne leur fasse d’ombre constituent les priorités. On peut aussi rapprocher l’inclinaison de 40°, pour un gain marginal.

Avec les deux facteurs géométriques proches de 1, le même modèle donnerait, pour 4 m²,

$$E_{\mathrm{opt}}\approx 4\times\frac{1}{2}\times 3{,}9\times 0{,}9\ \mathrm{kWh/jour}$$

$$E_{\mathrm{opt}}\approx 7{,}02\ \mathrm{kWh/jour}$$

L’amélioration estimée est de l’ordre de 0,28 kWh par jour moyen. Le DT6 fournit une énergie journalière. Il ne donne pas la puissance instantanée à midi.

### Q2.6

> [!INDICATION]
> Quel volume la famille consomme-t-elle chaque jour ? Utiliser la masse volumique pour en déduire la masse à chauffer.

> [!INDICATION]
> La chaleur massique est donnée en joules par kilogramme et par kelvin. Convertir le résultat en kilowattheures avant de passer au mois.

#### Solution

**Rappel de cours.** Pour chauffer une masse $m$ sans changement d’état, on multiplie cette masse par la capacité thermique massique et par la variation de température. Une variation de 1 °C a la même valeur numérique qu’une variation de 1 K.

La famille utilise 140 L par jour, soit 0,140 m³. On chauffe le volume renouvelé chaque jour.

$$m=\rho V$$

$$m=1\,000\times 0{,}140\ \mathrm{kg}$$

$$m=140\ \mathrm{kg}$$

Entre 15 et 60 °C, l’élévation de température est de 45 K. Hors pertes,

$$Q=mC\Delta T$$

$$Q=140\times 4\,185\times 45\ \mathrm{J}$$

$$\boxed{Q=26\,365\,500\ \mathrm{J}}$$

Un wattheure représente 3 600 J, donc un kilowattheure représente 3 600 000 J.

$$Q_{\mathrm{jour}}=\frac{26\,365\,500}{3\,600\,000}\ \mathrm{kWh}$$

$$\boxed{Q_{\mathrm{jour}}\approx 7{,}32\ \mathrm{kWh}}$$

En gardant la valeur complète pour le calcul du mois,

$$Q_{30}=30\times 7{,}32375\ \mathrm{kWh}$$

$$\boxed{Q_{30}\approx 219{,}7\ \mathrm{kWh}}$$

> [!METHODE]
> La valeur mensuelle correspond à trente jours identiques et à un écart de température constant. Pour la suite, utiliser les besoins propres à chaque mois du DR3, qui varient beaucoup, en particulier en août.

### Q2.7

> [!INDICATION]
> Commencer par juillet. Si les capteurs fournissent davantage que la demande, quelle quantité l’utilisateur peut-il réellement employer pendant ce mois ?

> [!INDICATION]
> Pour commenter l’année, additionner les appoints mensuels. On pourra alors retrouver la part solaire utile par différence avec le besoin annuel.

#### Solution

Pour un mois, notons $B$ le besoin et $S$ la fourniture solaire, en kWh. La contribution utile $U$ est la plus petite de ces deux valeurs. L’appoint $A$ complète le besoin et le taux de couverture solaire mesure la fraction déjà satisfaite.

$$U=\min(B,S)$$

$$A=B-U$$

$$\mathrm{TCS}=100\,\frac{U}{B}$$

En juillet, seuls 223 des 326 kWh solaires sont utilisables pour l’eau chaude demandée. Les 103 kWh en surplus ne peuvent pas rendre l’appoint négatif. En octobre et en décembre, toute la production est utile. Les taux manquants s’obtiennent par les calculs suivants.

$$\mathrm{TCS}_{\mathrm{oct}}=100\,\frac{165}{242}$$

$$\mathrm{TCS}_{\text{déc}}=100\,\frac{48}{264}$$

Voici le bilan recalculé à partir des deux premières lignes du DR3. Les six valeurs à inscrire figurent en gras.

| Mois | Besoin (kWh) | Solaire fourni (kWh) | Solaire utile (kWh) | TCS (%) | Appoint (kWh) |
|---|---:|---:|---:|---:|---:|
| Janvier | 267 | 75 | 75 | 28,1 | 192 |
| Février | 239 | 123 | 123 | 51,5 | 116 |
| Mars | 254 | 198 | 198 | 78,0 | 56 |
| Avril | 238 | 240 | 238 | 100 | 0 |
| Mai | 236 | 272 | 236 | 100 | 0 |
| Juin | 219 | 284 | 219 | 100 | 0 |
| Juillet | 223 | 326 | 223 | **100** | **0** |
| Août | 111 | 288 | 111 | 100 | 0 |
| Septembre | 224 | 234 | 224 | 100 | 0 |
| Octobre | 242 | 165 | 165 | **68,2** | **77** |
| Novembre | 247 | 80 | 80 | 32,4 | 167 |
| Décembre | 264 | 48 | 48 | **18,2** | **216** |
| Année | 2 764 | 2 333 | 1 940 | 70,2 | 824 |

**D’avril à septembre, le solaire suffit.** Hors de cette période, il faut 824 kWh d’appoint, dont 216 kWh pour le seul mois de décembre. Les 393 kWh solaires excédentaires des mois favorables ne sont pas transférés aux mois déficitaires.

Deux valeurs déjà imprimées sur le DR3 méritent d’être distinguées des résultats du calcul.

- En mars, 198 kWh sur 254 donnent 78,0 % à un chiffre après la virgule. Le DR3 indique 79 %.
- La moyenne arithmétique des douze taux mensuels est voisine des 73 % affichés. Elle donne le même poids à août, avec 111 kWh de besoins, et à janvier, avec 267 kWh. Pour le taux énergétique annuel, chaque kilowattheure doit compter de la même façon.

$$\mathrm{TCS}_{\mathrm{annuel}}=100\,\frac{2\,764-824}{2\,764}$$

$$\boxed{\mathrm{TCS}_{\mathrm{annuel}}\approx 70{,}2\,\%}$$

> [!METHODE]
> Vérifier chaque ligne en additionnant l’apport solaire utile et l’appoint. On doit retrouver exactement le besoin de la ligne, même lorsqu’il reste un excédent de production.

### Q2.8

> [!INDICATION]
> Pour chacun des deux appareils à comparer, relever la dépense initiale et le coût énergétique d’une année. Lequel de ces nombres donne la pente de la droite ?

> [!INDICATION]
> Prendre 2012 comme origine du temps. Tracer la nouvelle droite à partir de deux points éloignés et contrôler l’intersection par l’égalité des coûts cumulés.

#### Solution

**Rappel de cours.** Pour un investissement initial $I$ et une dépense annuelle constante $a$, le coût au bout de $x$ années est $C(x)=I+ax$. Le délai de retour est le temps mis par les économies annuelles pour compenser le surcoût initial.

Le DT7 donne 359,32 €/an pour le chauffe-eau électrique et 107,12 €/an pour le CESI à appoint électrique. On peut retrouver ce second montant en euros par an en multipliant les 824 kWh d’appoint par le prix de 0,13 € par kilowattheure.

$$a_{\mathrm{CESI}}=824\times 0{,}13$$

$$a_{\mathrm{CESI}}=107{,}12$$

Les deux coûts cumulés en euros s’écrivent

$$C_{\text{électrique}}(x)=950+359{,}32x$$

$$C_{\mathrm{CESI}}(x)=2\,500+107{,}12x$$

Sur le graphique du DR3, placer les points de 2012 et de 2032 de la colonne « CESI à appoint électrique » du tableau ci-dessous et les relier à la règle. Le point de 2022 permet de contrôler la pente.

| Année | Années écoulées | Chauffe-eau électrique | CESI à appoint électrique |
|---|---:|---:|---:|
| 2012 | 0 | 950,00 € | 2 500,00 € |
| 2018 | 6 | 3 105,92 € | 3 142,72 € |
| 2019 | 7 | 3 465,24 € | 3 249,84 € |
| 2022 | 10 | 4 543,20 € | 3 571,20 € |
| 2032 | 20 | 8 136,40 € | 4 642,40 € |

La droite du CESI part plus haut et monte moins vite. Elle coupe celle du tout électrique vers 2018. Pour préciser l’abscisse avec les données du DT7, on résout

$$2\,500+107{,}12x=950+359{,}32x$$

$$x=\frac{2\,500-950}{359{,}32-107{,}12}$$

$$\boxed{x\approx 6{,}15\ \mathrm{ans}}$$

Le surcoût de 1 550 € est amorti pendant la septième année, à environ 3 158 € de coût cumulé. Le gain net à vingt ans vaut **3 494 €**, en supposant les prix constants et en se limitant aux dépenses du DT7.

La lecture des deux autres droites du DR3 complète la comparaison. En 2032, les 4 642 € du CESI à appoint électrique se situent entre les quelque 4 200 € du CESI à appoint gaz et les 5 100 € du chauffe-eau à gaz classique.

> [!PIEGE]
> Diviser 2 500 € par l’économie annuelle compterait comme gratuit l’achat du chauffe-eau électrique de référence. Les deux solutions ont un coût de départ.

### Q2.9

> [!INDICATION]
> Identifier la famille de barres du CESI à appoint électrique dans le DT8. À l’intérieur de ce groupe, utiliser la légende pour comparer les trois phases sur chacun des deux graphiques du haut.

#### Solution

Le CESI étudié correspond à Esthace 2. Pour les deux critères, la barre d’utilisation est la plus haute. Sur la durée de vingt ans retenue par le DT8, on lit approximativement les valeurs suivantes pour cette phase.

| Indicateur d’utilisation | CESI à appoint électrique, Esthace 2 | Chauffe-eau électrique, Esthace 3 |
|---|---:|---:|
| Émissions en kg éq. CO₂ | 3 800 | 7 200 |
| Énergie primaire non renouvelable en MJ | 480 000 | 890 000 |

**L’utilisation est la phase dominante pour les deux indicateurs**, devant la fabrication et la fin de vie. Cette hiérarchie se retrouve pour les quatre solutions. Les valeurs sont des lectures des hauteurs de barres, avec les incertitudes figurant sur le document.

### Q2.10

> [!INDICATION]
> Organiser la réponse autour du coût initial, de la dépense annuelle et des deux indicateurs environnementaux. Pour chaque comparaison, nommer l’équipement de référence.

#### Solution

**Sur le plan économique**, le CESI à appoint électrique exige 1 550 € supplémentaires à l’achat par rapport au chauffe-eau électrique. Il économise ensuite 252,20 € d’énergie par an. Le gain devient positif après un peu plus de six ans et atteint 3 494 € sur vingt ans. Le circuit solaire demande aussi un entretien dont le DT7 ne chiffre pas le coût.

**Sur le plan environnemental**, la fabrication des capteurs, du ballon et du circuit supplémentaire pèse davantage que celle du chauffe-eau électrique seul. Le solaire se substitue toutefois à une grande partie de l’électricité de chauffage. Sur vingt ans, les valeurs centrales du DT8 indiquent une diminution des deux impacts globaux par rapport à l’électrique classique.

Le choix de l’appoint a aussi une influence. À l’usage, le CESI à appoint électrique émet moins de gaz à effet de serre que le CESI à appoint gaz selon le DT8, mais mobilise davantage d’énergie primaire non renouvelable. **Le bilan dépend donc du critère et du système de référence.**

### Q2.11

> [!INDICATION]
> Relire les paramètres déjà nommés dans le bloc « isolation » de la page 8. Quelle donnée du DT9 décrit la géométrie de la couche et quelle autre caractérise la conduction dans le matériau ?

#### Solution

**Rappel de cours.** Pour une paroi plane homogène d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance thermique surfacique s’exprime en m²·K/W et vaut

$$R_{\mathrm{th}}=\frac{e}{\lambda}$$

Le bloc « isolation » comporte déjà la masse, la chaleur massique, la température initiale et la surface. Le DT9 précise que le polyuréthane a une épaisseur de 31 mm pour les versions 200 et 300 L. La version 400 L reçoit une couche différente.

| Paramètre à ajouter | Valeur pour le modèle EC 300 |
|---|---|
| **Épaisseur de l’isolant** | $e=0{,}031\ \mathrm{m}$, soit 31 mm |
| **Conductivité thermique** | $\lambda=0{,}03\ \mathrm{W\,m^{-1}\,K^{-1}}$ |

La masse volumique de 40 kg/m³ servira à renseigner la masse, déjà prévue dans le bloc.

### Q2.12

> [!INDICATION]
> Regarder où aboutissent les flèches de cote sur la coupe de la page 9. Pour la hauteur et pour le diamètre, préciser si elles touchent les faces intérieures ou extérieures.

> [!INDICATION]
> Imaginer un cylindre plein dont on retire la cavité intérieure. Cette soustraction permet de compter les deux fonds exactement une fois.

#### Solution

Le diamètre de 600 mm va d’un bord extérieur à l’autre. La hauteur de 1 200 mm est mesurée entre les faces internes des deux fonds.

| Grandeur | Cylindre extérieur | Cavité intérieure |
|---|---:|---:|
| Rayon | 0,300 m | 0,269 m |
| Hauteur | 1,262 m | 1,200 m |

Pour passer au rayon intérieur, on retire une épaisseur au rayon extérieur. Pour passer à la hauteur extérieure, on ajoute deux épaisseurs à la hauteur intérieure.

Le volume d’un cylindre de rayon $R$ et de hauteur $h$ vaut $\pi R^2h$. Avec $H$ la hauteur intérieure, le volume recherché est

$$V_{\mathrm{isol}}=\pi R^2(H+2e)-\pi(R-e)^2H$$

$$V_{\mathrm{isol}}=\pi\left(0{,}300^2\times1{,}262-0{,}269^2\times1{,}200\right)\ \mathrm{m^3}$$

$$V_{\mathrm{isol}}\approx 0{,}08403\ \mathrm{m^3}$$

La masse à paramétrer est celle de la mousse qui occupe ce volume.

$$m_{\mathrm{isol}}=\rho_{\mathrm{isol}}V_{\mathrm{isol}}$$

$$m_{\mathrm{isol}}\approx 40\times0{,}08403\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{isol}}\approx 3{,}36\ \mathrm{kg}}$$

> [!METHODE]
> On peut contrôler le volume en additionnant celui de la paroi latérale sur la hauteur intérieure et celui de deux disques pleins de rayon extérieur. Les deux découpages doivent conduire à la même expression.

### Q2.13

> [!INDICATION]
> Convertir la durée d’une journée dans l’unité de l’axe horizontal du DT9. Sur lequel des deux graphiques l’ordonnée mesure-t-elle directement une énergie ?

> [!INDICATION]
> Reprendre la résistance thermique de la Q2.11. Comment agir séparément sur le numérateur et sur le dénominateur pour freiner la fuite de chaleur ?

#### Solution

Une journée dure 86 400 s. Sur l’axe gradué en dizaines de milliers de secondes, il faut donc se placer à 8,64, près du bout de la courbe.

- Le graphique de droite donne **environ 2 550 Wh de pertes**, soit **2,55 kWh en 24 h**.
- Sur celui de gauche, l’eau passe de 60 à environ 53 °C, tandis que le local reste à 15 °C. On constate une baisse d’environ 7 °C.

Pour une même surface et un même écart de température, augmenter la résistance thermique réduit les pertes. **Épaissir la couche isolante** augmente la distance que la chaleur doit traverser. **Choisir un matériau de conductivité plus faible** freine aussi le transfert.

La constante $C_r$ exprime la perte sur 24 h par litre et par degré d’écart avec le local. Une meilleure isolation la fait donc **diminuer**.

Pour contrôler l’ordre de grandeur, on peut utiliser la capacité nominale de 290 L donnée par le DT9 pour l’EC 300. La température de l’eau diminue presque linéairement. En prenant la moyenne des deux températures extrêmes, on obtient environ 56,5 °C, soit un écart moyen de 41,5 K avec le local.

$$C_r\approx\frac{E_{\mathrm{perdue}}}{V\,\Delta T_{\mathrm{moyen}}}$$

$$C_r\approx\frac{2\,550}{290\times 41{,}5}\ \mathrm{Wh\,L^{-1}\,K^{-1}}$$

On retrouve environ **0,21 Wh par litre et par degré sur 24 h**, comme dans la colonne EC 300 du DT9.

> [!PIEGE]
> Le tableau du DT9 annonce une consommation d’entretien de 2,97 kWh en 24 h pour l’EC 300. La question porte sur la simulation de refroidissement, dont on lit directement la perte cumulée sur la courbe.

### Q2.14

> [!INDICATION]
> Lire l’unité fonctionnelle des deux graphiques du bas du DT8. Chercher le matériau qui se classe favorablement sur les deux critères à service thermique égal.

#### Solution

La comparaison porte sur 1 m² d’isolant procurant une résistance de $5\ \mathrm{m^2\,K/W}$. Sur cette base commune, les ordres de grandeur sont les suivants.

| Isolant | Contribution à l’effet de serre (kg éq. CO₂/m²) | Énergie primaire non renouvelable (kWh/m²) |
|---|---:|---:|
| Polyuréthane actuel | +14 | 118 |
| Laine de roche | +9 à +10 | 35 |
| Ouate de cellulose insufflée | −10 | 20 |

**La ouate de cellulose insufflée** présente les valeurs les plus basses des deux graphiques. Le signe négatif du premier indicateur se rapporte au bilan retenu par le DT8. Il ne décrit pas une absorption de carbone pendant le fonctionnement du chauffe-eau.

Pour confirmer la substitution, il faudrait vérifier l’épaisseur requise, la place disponible et la tenue de l’isolant autour de la cuve. À résistance égale, des matériaux de conductivités différentes peuvent exiger des épaisseurs différentes.

### Q2.15

> [!INDICATION]
> Sur le premier graphique du DT10, suivre les deux courbes de température en même temps que le régime représenté en dessous. Observer en particulier ce qui se passe lorsque le même écart est franchi le matin puis l’après-midi.

#### Solution

**Rappel de cours.** Une régulation différentielle se fonde sur l’écart entre deux températures. Ici, une valeur positive indique que le capteur est plus chaud que l’eau au niveau de l’échangeur.

$$\Delta T=T_{\mathrm{cap}}-T_{\mathrm{bal}}$$

La lecture de gauche à droite du DT10 permet de reconstituer le cycle.

| Moment de la journée type | Évolution des températures | Régime de la pompe |
|---|---|---|
| Matin | Le capteur est d’abord plus froid. L’écart devient positif et franchit 3 K en montant. | Arrêt |
| Vers midi | L’écart franchit 7 K en montant. | Démarrage à 100 % |
| Période ensoleillée | L’écart reste supérieur à 7 K. | Maintien à 100 % |
| Vers 15 h | L’écart redescend de 7 à 3 K. | Modulation de 100 à 30 % |
| Fin de production | L’écart passe sous 3 K. | Arrêt |

Le DT11 précise la loi utilisée en phase de ralentissement. La commande $u$ est une fraction du régime maximal et l’écart est exprimé en degrés.

$$u=0{,}175\,\Delta T-0{,}225$$

Par exemple, pour un écart de 5 K dans cette phase, $u=0{,}65$, soit 65 %. En pleine production, la circulation rapide évacue la chaleur disponible. Quand l’apport baisse, ralentir économise de l’électricité. L’arrêt évite de faire circuler le fluide pour un apport trop faible ou pour un transfert en sens inverse.

> [!METHODE]
> Le démarrage et l’arrêt ont des seuils distincts. C’est une hystérésis. Pour un écart de 5 K, une pompe encore à l’arrêt le matin attend le seuil de démarrage, tandis qu’une pompe déjà en production peut tourner à régime réduit. Cette distinction limite les commutations répétées.

### Q2.16

> [!INDICATION]
> Sur le graphique du haut du DR2, partir de chaque hauteur et se déplacer horizontalement jusqu’à la courbe portant la bonne indication de vitesse.

> [!INDICATION]
> Les deux graphiques ont la même abscisse. Descendre à la verticale de chaque point vers la courbe de même vitesse du graphique du bas, puis lire son ordonnée.

#### Solution

La hauteur manométrique est indiquée en mètres de colonne d’eau. Le graphique supérieur permet de déterminer le débit volumique $Q_v$ associé à chaque hauteur. On obtient deux points distincts sur les courbes de puissance.

| Courbe | Hauteur imposée (m CE) | Débit à reporter (m³/h) | Puissance lue (kW) | Puissance (W) |
|---|---:|---:|---:|---:|
| « max. » | 3,6 | ≈ 2,0 | ≈ 0,080 | ≈ 80 |
| « min. » | 1,3 | ≈ 1,3 | ≈ 0,044 | ≈ 44 |

Pour chaque vitesse, les deux points à marquer sont donc sur une même verticale. Sur le graphique inférieur, une grande graduation représente 0,01 kW, soit 10 W. La référence du calcul est la puissance absorbée à vitesse maximale.

$$g=100\,\frac{P_{\max}-P_{\min}}{P_{\max}}$$

$$g\approx 100\,\frac{80-44}{80}$$

$$\boxed{g\approx 45\,\%}$$

La baisse est donc voisine de 36 W. La précision du pourcentage dépend de la lecture des deux courbes.

> [!PIEGE]
> Une vitesse commandée à 30 % ne signifie pas que la pompe absorbe 30 % de sa puissance maximale. Le DR2 fournit la relation entre le point de fonctionnement et la puissance électrique.

### Q2.17

> [!INDICATION]
> Imaginer que les deux régimes soient chacun maintenus une heure. De quelles durées aurait-on besoin pour généraliser le calcul à une année ?

#### Solution

Pour une puissance constante $P$ et une durée $t$, l’énergie consommée est $E=Pt$. Avec des watts et des heures, on obtient des wattheures.

$$\Delta E=(P_{\max}-P_{\min})t$$

Pour une heure passée au régime minimal au lieu du régime maximal, on économise **environ 36 Wh**, soit 45 % de l’énergie qu’aurait consommée la pompe à plein régime pendant cette heure.

La modulation réduit la consommation lorsque l’apport solaire faiblit. L’arrêt évite de consommer pendant les périodes sans échange utile, hors cycles de protection. Pour chiffrer l’économie annuelle, il faudrait connaître la durée de chaque régime et les cycles de refroidissement sur l’année.

### Q2.18

> [!INDICATION]
> Sur le second graphique du DT10, observer les impulsions de pompe une fois le ballon chargé. Comparer ensuite les températures du capteur et du ballon pendant la dernière plage de marche.

#### Solution

**Non. La circulation peut aussi protéger le capteur et évacuer une chaleur excédentaire du ballon.** Le DT10 montre trois phases.

1. **Ballon déjà chaud.** Hors mode absence, le ballon a atteint 65 °C. La production s’arrête alors que le capteur continue à s’échauffer.
2. **Refroidissement des capteurs.** Quand le capteur atteint 120 °C, la pompe repart. La température du capteur baisse d’environ 10 °C, vers 110 °C. Le graphique montre quatre cycles. Une partie de l’énergie se dissipe dans les tuyaux, le reste élève la température du ballon au-dessus de sa consigne habituelle. La charge de protection cesse si le ballon atteint 85 °C.
3. **Refroidissement du ballon.** En fin de journée, quand la température du capteur redescend sous 85 °C (repère 3 du DT10), la pompe repart et le capteur est devenu plus froid que le ballon. L’eau glycolée peut alors recevoir de la chaleur au niveau du serpentin et la rejeter à l’extérieur par les capteurs. La température du ballon redescend vers 65 °C hors mode absence, ou vers 45 °C avec ce mode.

La pompe continue à faire circuler le fluide dans la même boucle. C’est **le sens du transfert thermique** qui change quand le capteur devient plus froid que le ballon.

### Q2.19

> [!INDICATION]
> Sur le DR4, lire les conditions symboliques placées près des flèches. Retrouver dans le DT11 les consignes de démarrage et de fin de production, puis dans le DT10 le seuil de protection du capteur.

> [!INDICATION]
> Conserver les signes de comparaison du DR4. Distinguer le seuil habituel de charge du ballon et la limite autorisée pendant la protection du capteur.

#### Solution

**Rappel de cours.** La condition entre crochets d’une transition s’appelle une garde. Avec `&&` toutes les conditions doivent être satisfaites. Avec `||` une seule suffit. La branche `else` est suivie si l’autre condition du choix est fausse.

Le DR4 décrit l’aiguillage au départ de l’état « Acquisition tensions capteurs ». Le DT11 donne un écart de démarrage de 7 °C et une consigne maximale normale du ballon de 65 °C. Le DT10 montre le déclenchement de la protection du capteur à 120 °C et la limite de 85 °C pour le ballon.

Il faut donc reporter les trois gardes suivantes, avec les valeurs en degrés Celsius.

| Ordre de test | Macro-état atteint | Garde complétée du DR4 |
|---|---|---|
| 1 | Production d’eau chaude sanitaire | `[(Tcap-Tbal)>7 && Tbal<65 && Tcap<120]` |
| 2 | Gestion des surchauffes | `[Tcap>=120 && Tbal<85]` |
| 3 | Refroidissement | `[Tbal>65 && Tcap<(Tbal-2)]` |

Si les trois gardes sont fausses, le système reprend les mesures avec la pompe à l’arrêt. Dans le dernier test, le capteur doit être plus froid que le ballon de **plus de 2 °C** pour évacuer de la chaleur.

> [!PIEGE]
> Le besoin d’eau chaude de la Q2.6 est calculé pour 60 °C. Les transitions utilisent la consigne de régulation de 65 °C du DT11. L’écart de 3 °C intervient dans l’arrêt de la production déjà engagée.

### Q2.20

> [!INDICATION]
> Pour chaque point, repartir de la case d’acquisition. Tester les transitions dans l’ordre du DR4 et s’arrêter à la première vraie.

> [!INDICATION]
> Une fois le macro-état identifié, lire l’action appliquée à la pompe lors de son entrée. Au dernier point, examiner aussi la condition de passage à l’arrêt du DT11.

#### Solution

| Point | Températures capteur / ballon | Vérification | État ou macro-état et commande |
|---|---|---|---|
| 1 | 20 °C / 32 °C | L’écart est de −12 K. Le capteur est froid et le ballon reste sous sa consigne maximale. | **Acquisition, pompe arrêtée.** Les sondes continuent d’être lues. |
| 2 | 55 °C / 43 °C | L’écart est de 12 K. Il dépasse le seuil de démarrage. Le ballon est sous 65 °C et le capteur sous 120 °C. | **Production d’eau chaude sanitaire, pompe à 100 %.** Le serpentin réchauffe l’eau. |
| 3 | 121 °C / 65 °C | La production ordinaire est exclue. Le capteur franchit 120 °C et le ballon est encore sous la limite de 85 °C. | **Gestion des surchauffes, pompe en marche.** La circulation évacue une partie de la chaleur du capteur. |
| 4 | 67 °C / 70 °C | Le ballon dépasse 65 °C. La limite de comparaison vaut 68 °C. Le capteur à 67 °C est en dessous. | **Refroidissement du ballon, pompe à 100 % à l’entrée.** Le fluide peut transporter la chaleur vers le capteur. |

**Précision pour le point 4.** Le DR4 détermine sans ambiguïté l’entrée en refroidissement. Le DT11 commande d’abord la marche à 100 %, puis indique `[Tbal<85°C]` pour passer à l’arrêt. À 70 °C, cette condition est déjà vraie. En exécutant littéralement le diagramme, la commande de marche est donc immédiatement suivie de l’arrêt. Le cycle prolongé dessiné dans le DT10 ne peut pas être justifié avec cette seule condition. Le repère 3 du DT10 va dans le sens de la marche : la pompe se met en route pour refroidir le ballon quand le capteur passe sous 85 °C, et à 67 °C il est sous ce seuil.

> [!METHODE]
> Dans un diagramme hiérarchique, distinguer les conditions qui font entrer dans un macro-état, l’action de son premier état interne et la condition qui met fin à cette action. Cette lecture permet de localiser précisément une incohérence.

### Q2.21

> [!INDICATION]
> Rechercher ce que ferait une pompe laissée en marche lorsque le capteur est froid, puis ce que risquerait le fluide lors d’une forte exposition si toute circulation cessait dès que le ballon était chargé.

#### Solution

Le régulateur prend en compte les deux températures. Le même capteur à 55 °C peut chauffer un ballon à 43 °C ou, au contraire, retirer de la chaleur à un ballon à 70 °C. La mesure de la seule température du capteur ne suffirait donc pas.

- En **production**, la commande valorise le solaire, réduit le régime dès que l’écart diminue et arrête une circulation devenue peu utile. En mode économique, l’appoint est inhibé.
- En **gestion des surchauffes**, elle refroidit les capteurs, limite les fortes sollicitations thermiques de l’eau glycolée et interrompt cette charge à la limite du ballon.
- En **refroidissement**, elle profite d’un capteur plus froid pour évacuer l’excédent accumulé dans le ballon et retrouver une capacité de stockage pour le lendemain.

**La régulation économise de l’électricité et préserve les performances et la durée de vie du circuit.**

### Q2.22

> [!INDICATION]
> Reprendre les quatre contraintes de la page 11. Associer à chacune un chiffre ou un fait établi dans l’étude, puis énoncer la condition qui rend l’investissement intéressant pour cette famille.

#### Solution

**Je retiens le CESI à appoint électrique pour cette maison**, sous réserve d’un usage assez long pour amortir son surcoût. Les besoins journaliers de la famille s’élèvent à 140 L. Le DT9 indique que l’appoint de l’EC 300 peut chauffer 184 L, ce qui permet de couvrir ces besoins en période peu ensoleillée lorsque l’appoint est autorisé.

| Contrainte | Résultat de l’étude et conséquence |
|---|---|
| Privilégier le solaire | Les deux capteurs fournissent 1 940 kWh utiles par an et suffisent d’avril à septembre. L’appoint reste nécessaire pour 824 kWh. Une orientation plein sud augmenterait encore la collecte. |
| Investir durablement | L’économie annuelle de 252,20 € amortit le surcoût en un peu plus de six ans. Sur vingt ans, le bilan environnemental du DT8 est favorable par rapport au tout électrique malgré la fabrication plus coûteuse en ressources. |
| Limiter les pertes du ballon | La simulation montre encore environ 2,55 kWh perdus en 24 h. On peut renforcer la résistance thermique et étudier un matériau à plus faible impact. |
| Optimiser les échanges et préserver le matériel | La pompe ralentit quand le gain thermique devient faible. Les cycles de protection limitent l’échauffement du fluide et évacuent les excédents. |

Le bénéfice économique chiffré repose sur les tarifs constants du dossier. Il faut le mettre en regard de la durée réelle d’utilisation et des frais d’entretien.

## Bilan

**Trois contrôles sont particulièrement utiles pour refaire ce sujet.**

- **Choisir la bonne surface ou le bon volume.** Le flux lumineux dépend de la section du conduit. L’énergie solaire dépend de la surface d’entrée des capteurs. La chaleur à fournir dépend du volume d’eau consommé. La masse de mousse dépend de la différence entre deux volumes.
- **Comparer sur une même période.** Une carte de FLJ décrit la répartition spatiale. Les tableaux annuels donnent le gain en kWh. Pour le CESI, plafonner l’apport utile mois par mois avant d’additionner les énergies. Pour le coût, comparer les dépenses cumulées à la même date.
- **Conserver la grandeur commune aux graphiques.** Sur le DR2, c’est le débit qui relie la hauteur à la puissance. Sur le DT10, c’est l’instant qui relie les températures à la marche de la pompe. Sur le DR4, la décision dépend aussi de l’état depuis lequel on lit la transition.

Pour s’entraîner, refaire le tracé du coût en modifiant le prix du kilowattheure, puis reprendre la journée type en choisissant deux instants où l’écart capteur-ballon vaut 5 K. Le premier exercice fait travailler les fonctions affines et le second, la différence entre un seuil de démarrage et un seuil d’arrêt.
