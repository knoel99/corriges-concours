# Bac technologique STI2D — Ingénierie, innovation et développement durable (SIN), Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2904d84e46cf87c600ad505ead25faefd792f079#diff-3e57329bde1fa7f8fcecb327cf5bfdda33f9e64e097f71b2dbd311aafa3ad0fb) |

## Présentation du sujet

La ville de Mons-en-Barœul rénove l’école maternelle Charles de Gaulle. L’étude cherche à maintenir la classe n° 1 à bonne température et à éclairer la salle de jeux en dépensant moins d’énergie.

Les **29 questions** occupent **4 h**. Les deux parties sont obligatoires et indépendantes. La calculatrice est autorisée en mode examen ou de type collège sans mémoire. Tous les documents réponses sont à rendre.

| Temps conseillé | Étude | Travail à prévoir |
|---|---|---|
| 2 h 30 pour 12 points | Partie commune, Q1.1 à Q1.17 | Justifier un scénario thermique, compléter DR1 et DR2, comparer les implantations de LED et chiffrer une économie |
| 1 h 30 pour 8 points | Partie spécifique SIN, A.1 à B.6 | Compléter DRS1 et DRS2, dimensionner l’acquisition, décoder une commande puis expliquer le pilotage à distance |

Q1.1, Q1.4, A.2 et B.1 se traitent rapidement. La difficulté est de choisir les bonnes données. En Q1.7, repérer le poste d’énergie demandé. En Q1.13 à Q1.17, noter l’effectif de luminaires de chaque calcul. Garder quelques minutes pour relire les unités et les documents réponses.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

L’étude thermique porte d’abord sur le bâtiment entier, puis sur un mur de la classe n° 1. L’étude de l’éclairage passe d’un luminaire isolé à la salle de jeux entière.

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

**Rappel de cours.** À écart de température donné, plus la résistance thermique du mur est élevée, plus le flux de chaleur est faible. Le régulateur compense les pertes par des mises en chauffe intermittentes.

### Q1.1

> [!INDICATION]
> Pour chaque pilier, chercher dans le DT1 une conséquence concrète pour le milieu naturel, les usagers ou le budget communal.

#### Solution

**Oui.** Le diagramme des exigences permet de rattacher un effet précis à chaque pilier.

| Pilier | Engagement de la ville | Effet attendu |
|---|---|---|
| Environnemental | Isoler les parois extérieures | Limiter les pertes et la quantité de chaleur à produire pour une même température de classe |
| Sociétal | Aménager le cheminement depuis l’école vers le réfectoire | Permettre aux personnes à mobilité réduite d’accéder au réfectoire |
| Économique | Rénover les équipements et le bâti | Réduire la facture énergétique de l’école de 30 à 50 % |

La mise en situation mentionne aussi la récupération de chaleur à Halluin. L’isolation fournit ici un argument environnemental directement lié aux travaux de l’école.

### Q1.2

> [!INDICATION]
> Choisir le point d’entrée du DT2 d’après la nature des travaux. Suivre ensuite une seule branche à l’aide des caractéristiques du DT1.

#### Solution

L’école est déjà construite et les travaux portent sur les locaux en service. On entre donc par « Existant ». Trois tests successifs déterminent la branche à retenir.

| Test du DT2 | Donnée du projet dans le DT1 |
|---|---|
| Année de construction | Après 1948 |
| Surface de plancher supérieure à 1 000 m² | 1 500 m² |
| Coût des travaux de rénovation thermique supérieur au quart de la valeur du bâtiment | Plus de 25 % de cette valeur |

Le dernier embranchement conduit à la **réglementation thermique globale des bâtiments existants**, associée dans le DT2 à l’arrêté du 13 juin 2008.

> [!METHODE]
> Justifier le parcours en associant chaque test à une donnée du projet.

### Q1.3

> [!INDICATION]
> Dans le DT3, souligner les deux conditions qui portent sur la consommation primaire. À quelle valeur compare-t-on le projet dans chacune d’elles ?

> [!INDICATION]
> Dans le DT4, regarder d’abord la colonne « Satisfaite ». Pour expliquer un refus, revenir aux valeurs numériques de la ligne correspondante.

#### Solution

Le besoin bioclimatique $B_{\mathrm{bio}}$ dépend des besoins de chauffage, de refroidissement et d’éclairage liés au bâti. En RT 2012, il ne doit pas dépasser sa valeur maximale. Pour la rénovation étudiée, le DT4 contrôle l’isolation en vérifiant que le coefficient de transmission global $U_{\text{bât}}$ ne dépasse pas son propre maximum.

La consommation primaire $C_{\mathrm{ep}}$ regroupe chauffage, refroidissement, eau chaude sanitaire, ventilation, éclairage et auxiliaires. Selon le DT3, elle doit respecter deux plafonds. Réduire la consommation d’au moins 30 % revient à en conserver au plus 70 %.

$$C_{\mathrm{ep,projet}}\leq 0{,}70\,C_{\mathrm{ep,initiale}}$$

$$C_{\mathrm{ep,projet}}<C_{\text{ep,référence}}$$

La température opérative maximale $T_{\mathrm{ic}}$ en occupation un jour chaud doit rester sous la référence de confort d’été. Les garde-fous imposent des performances minimales à l’isolation, à la ventilation et au chauffage.

La consommation primaire initiale est de 253,69 kWh par m². Le premier plafond est donc d’environ 177,58 kWh par m². On lit dans le DT4 les résultats suivants.

| Contrôle | Scénario 1 | Scénario 2 |
|---|---:|---:|
| $U_{\text{bât}}$ en W/(m²·K), maximum 0,934 | 0,576 | 0,576 |
| Consommation primaire du projet en kWh par m² | 171,04 | 99,43 |
| Baisse par rapport à l’état initial | 32,58 % | 60,81 % |
| Référence du projet en kWh d’énergie primaire par m² | 144,26 | 133,47 |
| Température de confort et garde-fous | Conformes | Conformes |

Le premier projet économise assez d’énergie par rapport à l’existant, mais 171,04 dépasse 144,26. Le second passe les deux tests de consommation puisque 99,43 est inférieur à 177,58 et à 133,47. Les autres contrôles sont satisfaits.

**On retient le scénario 2.** Il prévoit l’isolation des murs et de la toiture, le remplacement des menuiseries et de l’éclairage et l’installation d’une ventilation mécanique contrôlée (VMC) double flux.

> [!PIEGE]
> Chaque scénario possède sa propre référence. Comparer les deux valeurs d’une même colonne.

### Q1.4

> [!INDICATION]
> Lire la note au bas du DR1. Dans le quotient donnant la résistance, où placer l’épaisseur pour qu’un mur plus épais isole davantage ?

#### Solution

Pour une couche homogène d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance surfacique vaut

$$R=\frac{e}{\lambda}$$

En divisant des mètres par des watts par mètre-kelvin, on obtient des m²·K/W. Les épaisseurs du DR1 sont déjà en mètres.

| Composant | Épaisseur en m | Conductivité en W/(m·K) | Calcul | Résistance en m²·K/W |
|---|---:|---:|---:|---:|
| Béton plein armé | 0,20 | 2,3 | $0{,}20/2{,}3$ | **0,09** |
| Polystyrène expansé | 0,05 | 0,05 | $0{,}05/0{,}05$ | **1,00** |
| Panneau en mousse rigide | 0,14 | 0,022 | $0{,}14/0{,}022$ | **6,36** |

Le DR1 exclut la lame d’air et le parement en brique, car l’ensemble laisse passer l’air. Les résistances superficielles sont fournies.

> [!METHODE]
> Le béton, plus épais que la mousse, conduit plus de cent fois mieux la chaleur. Sa faible résistance est donc cohérente.

### Q1.5

> [!INDICATION]
> Suivre le trajet de la chaleur de l’air intérieur à l’air extérieur. Repérer les deux résistances qui subsistent même en dehors des couches de matériau.

> [!INDICATION]
> Dans le DT5, croiser la nature de la paroi et le type de travaux.

#### Solution

Le même flux traverse successivement les deux surfaces et les trois couches. On additionne leurs résistances en série.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\text{panneau}}+R_e$$

$$R_{\mathrm{therm}}=0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04$$

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\ \mathrm{m^2\cdot K/W}}$$

Reporter ce résultat au bas du DR1. Il dépasse largement le minimum de 2,3 m²·K/W à la ligne « Murs », colonne « Rénovation », du DT5. **Le mur est conforme.**

> [!PIEGE]
> Une bonne isolation se traduit par une résistance élevée et une faible transmission. Le DT5 impose un minimum de résistance au mur et le DT4 un maximum de transmission au bâtiment.

### Q1.6

> [!INDICATION]
> Localiser le thermomètre, le signal périodique et le comparateur. Pour chacun, retrouver la fonction physique qu’il représente.

> [!INDICATION]
> S’agit-il d’un réglage interne au composant ou d’un signal qui circule sur une liaison ?

#### Solution

Le régulateur compare la température mesurée à la consigne. Les radiateurs apportent à l’air de la classe l’énergie qu’il perd à travers les murs.

| Position sur le DR2 | Lettre à placer | Indices et fonction |
|---|---|---|
| Grand cadre en haut à gauche | **B** | Comparateur, commande et radiateur assurent le chauffage régulé. |
| Petit cadre en haut à droite | **C** | Le volume d’air emmagasine de l’énergie. Le thermomètre mesure la température intérieure. |
| Cadre inférieur à droite | **A** | Le signal de température extérieure et le modèle de paroi déterminent les pertes. |

| Paramètre ou signal | Type demandé | Justification |
|---|---|---|
| Conductivité thermique | **Interne** | Propriété fixée dans le modèle de paroi |
| Épaisseur de la paroi | **Interne** | Dimension fixée dans le même modèle |
| Variation de la température extérieure | **Externe** | Signal climatique appliqué au modèle de paroi |
| Variation de la température intérieure | **Externe** | Signal envoyé par le thermomètre au comparateur du régulateur et à l’afficheur |

La température intérieure est calculée par le modèle de la salle et communiquée à d’autres blocs. Le classement « externe » s’entend ici à l’échelle du composant.

### Q1.7

> [!INDICATION]
> Comparer les pentes de refroidissement puis compter les créneaux. Quelle durée moyenne s’applique à chacun ?

> [!INDICATION]
> Repérer le poste chauffage du DT4 et conserver l’ordre avant/après dans les deux rapports.

#### Solution

Le DT6 représente les mêmes 12 h avant et après travaux. La température extérieure varie entre 6,5 et 14,5 °C. Les deux tracés intérieurs évoluent entre environ 18 et 20 °C. Après isolation, la classe met beaucoup plus longtemps à se refroidir entre deux mises en marche.

**Durées de marche.** On compte les impulsions de la commande, au bas de chaque graphique. Avec $n$ impulsions de durée moyenne $\tau$, le temps total de fonctionnement vaut $t=n\tau$.

| État de la classe | Impulsions | Durée moyenne en s | Temps de chauffe en s |
|---|---:|---:|---:|
| Avant travaux | 23 | 305 | 7 015 |
| Après travaux | 5 | 305 | 1 525 |

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{23\times305}{5\times305}$$

$$\boxed{R_t=4{,}6}$$

Pour des radiateurs de puissance constante $P$, l’énergie de chauffage vaut $P t$. La puissance se simplifie dans le rapport, tout comme la durée moyenne d’une impulsion.

**Consommations de chauffage.** Dans le scénario 2 du DT4, on lit 188,176 kWh d’énergie primaire par m² sur la ligne « initial » et 53,841 sur la ligne « projet » de la colonne « Chauffage ».

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

**Interprétation.** Pour un rapport avant/après $r$, la part économisée vaut $1-1/r$. On trouve 78,3 % pour la classe simulée et 71,4 % pour le chauffage dans le DT4.

Le DR2 limite les pertes aux murs extérieurs sur un cycle climatique simplifié de 12 h. Il néglige les planchers, le toit, les vitrages et le renouvellement d’air. L’étude du bâtiment intègre davantage d’échanges, le climat local et l’occupation horaire. L’effet relatif de l’isolation y est moins marqué.

> [!PIEGE]
> La baisse globale de 60,81 % en Q1.3 inclut entre autres l’eau chaude et l’éclairage. Ici, isoler la part du chauffage.

### Q1.8

> [!INDICATION]
> Quel critère peut éliminer un panneau ? Pour comparer les autres indicateurs, fixer surface, durée et épaisseur.

#### Solution

Le mur ne doit pas recevoir plus de 10 kg supplémentaires par m². Pour l’analyse du cycle de vie, l’unité fonctionnelle du DT7 correspond à 1 m² de paroi assurant sa fonction pendant 50 ans.

| Indicateur du DT7 | Laine de roche, parements acier | Mousse rigide, parements aluminium |
|---|---:|---:|
| Masse par unité de surface en kg/m² | 19,5 | 4,48 |
| Changement climatique en kg équivalent CO₂ par unité fonctionnelle | 47,7 | 6,99 |
| Conductivité en W/(m·K) | 0,043 | 0,022 |

La laine de roche dépasse la charge admissible de 9,5 kg/m². Le panneau en mousse conserve une marge de 5,52 kg/m². Le rapport des impacts climatiques, obtenu en divisant 47,7 par 6,99, est d’environ 6,8 en faveur de la mousse.

À épaisseur égale, les résistances thermiques varient en sens inverse des conductivités.

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{\lambda_{\mathrm{laine}}}{\lambda_{\mathrm{mousse}}}$$

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{0{,}043}{0{,}022}$$

La mousse offre une résistance environ 1,95 fois supérieure. **Les trois critères conduisent au panneau en mousse rigide avec parements en aluminium.**

> [!METHODE]
> Le DT7 attribue aussi davantage de déchets dangereux au panneau en mousse. Limiter la conclusion au critère climatique étudié.

### Q1.9

> [!INDICATION]
> Séparer ce qui est démontré pour un mètre carré de mur, pour la classe puis pour l’école entière. Quelle information manquerait pour calculer le montant d’une facture ?

#### Solution

Avec 14 cm de mousse, le mur atteint **7,62 m²·K/W** pour un minimum de 2,3. La charge de 4,48 kg/m² reste sous les 10 kg/m² admis. Le panneau retenu est aussi le plus favorable au regard du changement climatique.

La classe reste dans la même plage de température avec cinq mises en chauffe au lieu de vingt-trois. **L’ITE permet de préserver le confort tout en réduisant les besoins de chauffage.**

Le scénario 2 réduit la consommation primaire de 60,81 % pour l’ensemble des travaux. Pour vérifier l’objectif de 30 à 50 % sur la facture, il faudrait connaître les quantités facturées, les tarifs et les parts fixes.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

Trois puits de lumière apportent de l’éclairage naturel à la salle de jeux. Il faut choisir les appareils, les répartir, puis évaluer l’intérêt d’une commande qui ajuste la puissance aux besoins.

**Rappel de cours.** Le flux lumineux $\Phi$ s’exprime en lumens (lm). L’éclairement $E$ mesure le flux reçu par unité de surface, en lux (lx). Un lux correspond à un lumen par mètre carré. L’efficacité lumineuse indique le flux produit par watt électrique absorbé.

### Q1.10

> [!INDICATION]
> Repérer le prix initial, la pente entre deux achats et les pointillés de remplacement. Comparer les courbes à la même date.

#### Solution

Le coût global réunit achat, remplacements et consommation. La courbe de la LED part du prix le plus élevé mais croît le plus lentement.

| Technologie du DT8 | Remplacements visibles | Coût global lu à dix ans |
|---|---|---:|
| Halogène | Environ tous les deux ans | Environ 78 € |
| Fluocompacte | Vers la sixième année | Environ 25 € |
| LED | Aucun sur les dix ans | Environ 20 € |

**La LED a la durée d’usage la plus longue et le coût global le plus faible sur dix ans.**

> [!PIEGE]
> Les 6 W du DT8 concernent l’exemple de comparaison. La puissance des luminaires de l’école figure au DT9.

### Q1.11

> [!INDICATION]
> Chercher les lignes « Flux lumineux initial » et « Angle d’ouverture du faisceau de lumière ». Quel angle entre dans le cosinus ?

#### Solution

Le DT9 donne pour le CoreLine Downlight **2 200 lm de flux initial** et **120° d’ouverture**. Le sol constitue le plan utile et se trouve à 2,8 m du luminaire.

Le calcul approché proposé par le sujet est

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

La moitié de l’angle d’ouverture vaut 60°. En mode degrés, le cosinus de cet angle vaut 0,5.

$$E=\frac{2\,200\times0{,}5}{2{,}8^2}$$

$$\boxed{E\approx 140{,}3\ \mathrm{lx}}$$

On trouve donc **environ 140 lx pour un appareil**. On conserve la valeur non arrondie pour la suite.

> [!METHODE]
> Le cosinus d’un angle de 60° est positif. Un éclairement négatif invite à contrôler le demi-angle et le réglage degrés ou radians de la calculatrice.

### Q1.12

> [!INDICATION]
> Isoler la surface dans la définition de l’éclairement moyen. Vérifier l’unité obtenue en divisant un flux par un éclairement.

#### Solution

En supposant le flux uniformément réparti sur une surface équivalente $S$, on a

$$E=\frac{\Phi}{S}$$

$$S=\frac{\Phi}{E}$$

En remplaçant $E$ par l’expression de Q1.11, le flux se simplifie. On peut donc calculer la surface sans arrondir l’éclairement.

$$S=\frac{d^2}{\cos(\alpha/2)}$$

$$S=\frac{2{,}8^2}{0{,}5}\ \mathrm{m^2}$$

$$\boxed{S=15{,}68\ \mathrm{m^2}}$$

On retient **15,7 m²**. Cette valeur sert au dimensionnement moyen. Les variations d’un point à l’autre de la salle apparaissent sur les courbes isolux.

### Q1.13

> [!INDICATION]
> Former un rapport qui indique par quel facteur il faudrait multiplier l’éclairement d’un appareil pour atteindre l’exigence du DT1.

> [!INDICATION]
> Examiner les espaces entre luminaires au centre de la salle. Quelle solution nécessite le moins d’appareils tout en couvrant la zone ?

#### Solution

Le DT1 demande 300 lx sur les plans d’activité. Un appareil isolé fournit environ 140 lx. Il faut donc que les faisceaux de plusieurs appareils se recouvrent.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$f\approx\frac{300}{140{,}3}$$

$$\boxed{f\approx 2{,}14}$$

Une courbe isolux relie les points recevant le même éclairement. On privilégie la zone centrale où se déroule l’essentiel des activités.

| Implantation | Nombre de luminaires | Lecture du DT10 |
|---|---:|---|
| 1 | 19 | Les courbes de 180 et 240 lx traversent la zone de jeux. |
| 2 | 29 | On atteint localement 300 lx, mais il subsiste des espaces à environ 240 lx entre les appareils. |
| 3 | 41 | La courbe de 350 lx délimite une large zone centrale bien éclairée. |
| 4 | 54 | Le niveau central atteint environ 450 lx, au prix de treize appareils de plus que dans la troisième solution. |

**On retient l’implantation 3.** C’est la moins équipée des solutions assurant un niveau suffisant et assez uniforme au centre. L’éclairement reste plus faible en bordure.

### Q1.14

> [!INDICATION]
> Combien de surfaces équivalentes faut-il pour couvrir la pièce une fois ? Appliquer le facteur imposé avant d’arrondir.

#### Solution

Le rapport des surfaces donne une couverture simple. On le multiplie par le facteur d’insuffisance pour tenir compte du recouvrement nécessaire.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f$$

La valeur imposée pour la suite est 2,15.

$$N_{\mathrm{th}}=\frac{215}{15{,}68}\times2{,}15$$

$$N_{\mathrm{th}}\approx 29{,}48$$

Vingt-neuf appareils restent en dessous du besoin. **Le minimum théorique est donc de 30 luminaires.**

> [!PIEGE]
> Le calcul suppose le flux réparti uniformément. Le DT10 simule quatre dispositions précises. Ces simulations ne permettent pas d’exclure toutes les dispositions à moins de 41 appareils.

### Q1.15

> [!INDICATION]
> Relever la grandeur exprimée en lumens par watt et prendre l’ancienne valeur comme base du calcul de variation relative.

#### Solution

Le DT9 donne **107 lm/W** pour le luminaire LED. Les tubes fluorescents fournissaient environ 80 lm/W. À puissance égale, le gain relatif de flux est le gain relatif d’efficacité.

$$g_\eta=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g_\eta=\frac{107-80}{80}$$

$$\boxed{g_\eta=33{,}75\,\%}$$

**Rappel de cours.** Pour produire un flux donné, la puissance requise vaut $P=\Phi/\eta$. À flux et durée identiques, la fraction d’énergie économisée se calcule donc en inversant le rapport des efficacités.

$$g_{\text{énergie}}=1-\frac{\eta_{\mathrm{tube}}}{\eta_{\mathrm{LED}}}$$

$$g_{\text{énergie}}\approx 25{,}2\,\%$$

Le chiffre demandé de 33,75 % exprime le supplément de lumens obtenus pour un watt. Le second chiffre exprime les watts économisés pour fournir les mêmes lumens.

### Q1.16

> [!INDICATION]
> Construire le bilan annuel des luminaires sans gestion intelligente. Convertir la puissance en kilowatts avant de la multiplier par le nombre d’heures.

> [!INDICATION]
> Séparer les deux parts de ce bilan, celle que l’école consomme encore et celle qu’elle évite d’acheter.

#### Solution

Le calcul porte sur **30 luminaires**. La puissance initiale absorbée $P_u$ du DT9 est de 20,5 W par appareil. Le fonctionnement sans gestion correspond à dix heures par jour, cinq jours par semaine, pendant trente-six semaines.

| Grandeur | Calcul | Résultat |
|---|---|---:|
| Puissance totale $P=N P_u$ | $30\times20{,}5$ en W | 615 W, soit 0,615 kW |
| Durée annuelle $t$ | $36\times5\times10$ en h | 1 800 h |
| Énergie sans gestion $E_0=P t$ | $0{,}615\times1\,800$ en kWh | 1 107 kWh |

Avec un taux d’économie $a$ de 60 %, la consommation restante correspond à 40 % de la valeur initiale.

$$E_{\text{gérée}}=(1-a)E_0$$

$$E_{\text{gérée}}=0{,}40\times1\,107\ \mathrm{kWh}$$

$$\boxed{E_{\text{gérée}}=442{,}8\ \mathrm{kWh/an}}$$

L’énergie évitée est la différence entre les deux consommations, soit 664,2 kWh sur une année. À un prix $p$ de 0,20 €/kWh, l’économie annuelle vaut

$$\Delta C=p\,(E_0-E_{\text{gérée}})$$

$$\Delta C=0{,}20\times664{,}2\ \text{euros}$$

$$\boxed{\Delta C=132{,}84\ \text{euros/an}}$$

> [!METHODE]
> Vérifier le calcul à partir des coûts. La dépense annuelle passe de 221,40 € à 88,56 €. La différence doit redonner l’économie calculée.

### Q1.17

> [!INDICATION]
> Relire l’exigence « Éclairage » du DT1. Associer à chaque objectif une preuve issue de la simulation ou une fonction de la commande.

#### Solution

**L’implantation 3 satisfait le seuil de 300 lx dans la zone centrale d’activité.** Avec 41 appareils, le DT10 indique environ 350 lx au centre et des éclairements inférieurs à 300 lx en bordure. L’interface DALI du luminaire (DT9) permet de moduler le flux.

La commande réduit l’apport des LED quand les trois puits de lumière éclairent la salle. Les horaires et la détection de présence limitent les allumages inutiles. La longévité des LED limite les remplacements.

L’économie de 132,84 € par an concerne 30 LED. Évaluer le temps de retour de l’implantation retenue exigerait son propre bilan et les coûts d’achat et de pose.

## Partie spécifique — Gestion de l’éclairage de la salle de jeux avec un bus DALI

La salle est partagée en deux zones de même superficie. Une seule bénéficie directement des puits de lumière. L’étude suit le trajet d’une mesure locale puis celui d’une consigne envoyée à distance.

## Partie A — Comment acquérir l’information de luminosité pour piloter le système d’éclairage ?

**Rappel de cours.** Un capteur transforme une grandeur physique en signal électrique. Le conditionnement adapte ce signal à l’entrée d’un convertisseur analogique-numérique (CAN). Un programme peut alors exploiter le code mesuré pour élaborer une commande.

### QA.1

> [!INDICATION]
> Suivre dans le DTS1 les informations venues des capteurs et de l’utilisateur. Qui prend la décision ? Quel support transporte l’ordre ?

#### Solution

Le DRS1 se lit de gauche à droite.

| Fonction à inscrire | Constituants à placer en dessous | Informations concernées |
|---|---|---|
| **Acquérir** | Capteurs de luminosité et de présence, boutons variateurs | Mesure ambiante, présence, demande manuelle |
| **Traiter** | Contrôleur DALI | Calcul de l’ordre de gradation |
| **Communiquer** | Bus « ligne DALI » à deux fils | Échanges de données et transmission des ordres aux gradateurs |

Les gradateurs reçoivent la commande et adaptent la puissance électrique des luminaires. Le DRS1 s’arrête à la communication de l’ordre.

### QA.2

> [!INDICATION]
> Sur le diagramme de séquence, repérer les messages qui apportent une valeur au contrôleur. Pour chacun, se demander si deux états suffisent à décrire l’information.

#### Solution

Le DTS2 distingue la marche ou l’arrêt et la présence ou l’absence, qui n’ont que deux états. La consigne et la mesure ont chacune plusieurs niveaux codés numériquement.

| Nom | Désignation dans le DRS2 | Type | Valeurs indiquées dans le DTS2 |
|---|---|---|---|
| **E** | État du bouton variateur | Booléen | Marche ou arrêt |
| **V** | Niveau lumineux désiré | Entier | De 0 à 10 000 |
| **P** | Présence d’un usager | Booléen | Vrai ou faux |
| **L** | Éclairement ambiant | Entier | De 0 à 10 000 lx |

> [!PIEGE]
> Une grandeur physique peut varier continûment alors que sa représentation dans le contrôleur est entière. Le tableau porte sur les variables du programme.

### QA.3

> [!INDICATION]
> Utiliser la loi de la photodiode pour chaque éclairement cité. Bien distinguer les points où le courant est demandé et la plage sur laquelle on veut adapter la tension au CAN.

> [!INDICATION]
> Dans le schéma équivalent, appliquer la loi d’Ohm à l’extrémité haute de la plage de réglage. Convertir le courant en ampères avant de calculer la résistance.

#### Solution

La photodiode BPW21 fournit un courant proportionnel à l’éclairement. Dans la loi du sujet, $E_x$ est exprimé en lux et $I_p$ en microampères.

$$I_p=\frac{E_x}{100}$$

| Éclairement reçu | Calcul en µA | Courant |
|---|---:|---:|
| 0 lx | $0/100$ | **0 µA** |
| 1 000 lx | $1\,000/100$ | **10 µA** |
| 10 000 lx | $10\,000/100$ | **100 µA** |

À 10 000 lx, on a calculé le courant de la photodiode. Pour adapter la plage **0 à 1 000 lx** au CAN, on doit faire correspondre 10 µA à 5 V. En régime continu, le schéma donne

$$V_{\mathrm{out}}=R_F I_p$$

$$R_F=\frac{V_{\mathrm{out,max}}}{I_p(1\,000\ \mathrm{lx})}$$

$$R_F=\frac{5}{10\times10^{-6}}\ \Omega$$

$$\boxed{R_F=500\,000\ \Omega}$$

Avec **500 kΩ**, on obtient 5 mV par lux. À 10 000 lx, la loi linéaire exigerait 50 V, hors de la plage 0 à 5 V du CAN.

Le condensateur $C_F$ associé à $R_F$ forme un passe-bas à 15 Hz. Il conserve les évolutions lentes de la lumière du jour et atténue les fluctuations rapides qui entraîneraient des corrections intempestives de l’éclairage.

### QA.4

> [!INDICATION]
> Compter les combinaisons possibles de bits. Diviser ensuite la plage d’entrée par le nombre d’intervalles de quantification donné par le modèle du sujet.

> [!INDICATION]
> Conserver le quantum exact pour diviser la tension d’entrée. Prendre la partie entière du résultat, puis la décomposer en puissances de deux.

#### Solution

Chaque bit peut valoir 0 ou 1. Pour $n$ bits, le nombre de codes vaut $2^n$. Le CAN de 10 bits dispose donc de **1 024 codes**, numérotés de 0 à 1 023.

Le quantum $q$ est la largeur d’un intervalle de tension associé à un code. La plage $P_e$ vaut 5 V.

$$q=\frac{P_e}{2^n}$$

$$q=\frac{5}{1\,024}\ \mathrm{V}$$

$$\boxed{q\approx 4{,}88\ \mathrm{mV}}$$

À la sensibilité de 5 mV par lux, l’entrée de 100 mV correspond à 20 lx. En exprimant la tension et le quantum en volts, on trouve

$$\frac{U_e}{q}=\frac{0{,}100\times1\,024}{5}$$

$$\frac{U_e}{q}=20{,}48$$

Le code retenu est la partie entière, soit **20 en décimal**. Les poids 16 et 4 suffisent pour former ce nombre.

| Poids du bit | 512 | 256 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Bit de sortie | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |

$$\boxed{N_{100}=(0000010100)_2}$$

> [!METHODE]
> Vérifier l’intervalle. Le code 20 commence à 97,66 mV environ et le code 21 à 102,54 mV environ. La tension de 100 mV est bien comprise entre ces deux seuils.

### QA.5

> [!INDICATION]
> Repartir du mot envoyé au gradateur. Numéroter ses bits de droite à gauche à partir de zéro. Sur le DTS3, identifier l’axe portant les valeurs décimales.

#### Solution

Dans `0010110100`, les bits actifs sont de rang 7, 5, 4 et 2. On additionne leurs poids.

$$(0010110100)_2=2^7+2^5+2^4+2^2$$

$$N_{\mathrm{commande}}=128+32+16+4$$

$$\boxed{N_{\mathrm{commande}}=180}$$

Sur la courbe de gradation du DTS3, on part de 180 sur l’axe vertical, on va horizontalement jusqu’à la courbe, puis on redescend sur l’axe du niveau lumineux relatif. On lit **environ 30 % d’éclairement**.

> [!PIEGE]
> La gradation est non linéaire. Une règle de trois sur le code maximal donnerait une valeur erronée. Distinguer aussi la mesure d’A.4 et la commande d’A.5.

### QA.6

> [!INDICATION]
> Pour chaque constituant, préciser ce qu’il reçoit, ce qu’il produit et comment la zone éclairée naturellement peut en profiter.

#### Solution

| Étape | Rôle dans la régulation |
|---|---|
| Acquisition | La photodiode transforme la lumière en courant. Le détecteur renseigne sur l’occupation et les boutons sur la demande manuelle. |
| Conditionnement | L’amplificateur et la résistance convertissent les microampères en une tension exploitable. Le filtre atténue le bruit. |
| Conversion | Le CAN quantifie la tension pour la rendre lisible par le microcontrôleur. |
| Traitement | Le contrôleur détermine un pourcentage selon les priorités du DTS2, de la demande manuelle aux données de présence et de lumière. |
| Transmission | La ligne DALI distribue les ordres aux gradateurs des luminaires concernés. |

Le DTS2 place en tête l’état du bouton, puis la valeur souhaitée, la présence et enfin la luminosité ambiante. Le gradateur adapte la puissance des LED et le capteur mesure le nouvel éclairement. Cette mesure ferme la boucle de régulation.

**L’adressage individuel ou par groupe permet de différencier les deux zones.** Quand le jour augmente sous les puits de lumière, on peut réduire la puissance dans cette zone tout en maintenant l’éclairage nécessaire dans l’autre.

## Partie B — Comment piloter le système à distance ?

La passerelle relie le réseau informatique de l’école à la ligne DALI. On cherche à la repérer sur le réseau puis à suivre l’envoi des seuils.

**Rappel de cours.** L’adresse MAC identifie une interface. L’adresse IP permet de la joindre sur le réseau. Le service DHCP peut attribuer une adresse temporaire ou réserver une adresse fixe.

### QB.1

> [!INDICATION]
> Dans les caractéristiques du DTS4, relever les interfaces de communication filaires et radio. Vérifier ensuite laquelle est utilisée dans l’école.

#### Solution

La carte Raspberry Pi du DTS4 dispose des connexions suivantes.

| Interface | Caractéristiques |
|---|---|
| **Ethernet** | Liaison filaire Gigabit |
| **Wi-Fi** | Liaison radio bibande à 2,4 et 5 GHz, avec le 802.11ac à 5 GHz |
| **Bluetooth** | Version 5.0 avec prise en charge de Bluetooth Low Energy (BLE) |

L’école relie la passerelle au réseau par câble Ethernet. Il faut donc identifier cette interface dans la table DHCP.

### QB.2

> [!INDICATION]
> Utiliser la ligne de la classe choisie dans le DTS5. Pour retrouver les effectifs, séparer les bits qui identifient la classe de ceux qui peuvent varier.

#### Solution

Le réseau de l’école est de classe B dans le modèle d’adressage du sujet. En IPv4, une adresse compte 32 bits. Le masque de la classe B réserve les 16 premiers au réseau. Les deux premiers bits sont fixés à `10` par la classe. Il reste donc 14 bits variables pour distinguer les réseaux.

$$N_{\text{réseaux}}=2^{16-2}$$

$$\boxed{N_{\text{réseaux}}=16\,384}$$

Les 16 bits restants permettent 65 536 combinaisons par réseau. Deux sont réservées, celle dont tous les bits d’hôte sont nuls pour le réseau et celle dont tous les bits d’hôte valent 1 pour la diffusion.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

> [!PIEGE]
> Les bits fixes de classe interviennent dans le calcul du nombre de réseaux. Les deux adresses réservées sont retirées du nombre d’adresses de chaque réseau.

### QB.3

> [!INDICATION]
> Appliquer le masque aux quatre octets. Écrire les valeurs extrêmes possibles de la partie hôte et écarter les deux adresses réservées.

> [!INDICATION]
> Dans le DTS6, utiliser l’adresse physique complète pour sélectionner une ligne. Les colonnes de droite permettent de qualifier l’attribution.

#### Solution

L’adresse réseau est `172.16.0.0`. Le masque `255.255.0.0`, ou `/16`, fixe les deux premiers octets. Les deux derniers varient ensemble.

| Rôle | Adresse |
|---|---|
| Réseau | `172.16.0.0` |
| Premier hôte | **`172.16.0.1`** |
| Dernier hôte | **`172.16.255.254`** |
| Diffusion | `172.16.255.255` |

La plage attribuable va donc de **`172.16.0.1` à `172.16.255.254`**, sous réserve des adresses déjà affectées.

Le DTS6 écrit l’adresse physique `28:47:E6:D5:62:44` avec des tirets. La même ligne donne **`172.16.48.41`**. Les mentions `Static` et `N/A` indiquent une attribution fixe sans échéance, valable tant que la configuration est maintenue.

> [!METHODE]
> La table contient deux lignes statiques. Comparer les six octets de l’adresse MAC pour les départager.

### QB.4

> [!INDICATION]
> Dans le DTS7, retrouver la balise d’ouverture du formulaire. Distinguer l’attribut qui fixe le mode d’envoi de celui qui désigne le destinataire.

#### Solution

La balise `<form method="get" action="save_seuil.php">` indique que la méthode d’envoi est **GET**. L’attribut `action` donne le chemin du script chargé de recevoir les valeurs.

### QB.5

> [!INDICATION]
> Relever les noms des champs dans le code et les valeurs saisies dans l’aperçu. Conserver l’ordre des champs et regarder le type exact de chaque bouton.

> [!INDICATION]
> Reprendre la structure de l’exemple du DTS8 en y plaçant le domaine et le chemin du formulaire de l’école. Quel nom est commun aux deux boutons ?

#### Solution

Avec GET, les données figurent dans l’URL demandée au serveur. Le navigateur résout le chemin de l’action, ajoute `?` puis les couples `nom=valeur`, séparés par `&`. Le formulaire du DTS7 appelle la page **`save_seuil.php`**.

| Élément transmis | Nom du champ | Valeur |
|---|---|---|
| Seuil de la zone 1 | `Z1` | `250` |
| Seuil de la zone 2 | `Z2` | `300` |
| Bouton utilisé | `btn` | `Valider` ou `Annuler` |

En reprenant le protocole HTTP de l’exemple du DTS8 et en supposant que le formulaire est à la racine du site, on obtient les deux adresses suivantes.

**Appui sur Valider**

`http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Valider`

**Appui sur Annuler**

`http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Annuler`

> [!PIEGE]
> « Annuler » est aussi de type `submit`. Il envoie les seuils au serveur avec une valeur différente de `btn`. Le script doit tenir compte du bouton choisi avant tout enregistrement.

### QB.6

> [!INDICATION]
> Suivre une modification de seuil depuis l’écran de l’utilisateur jusqu’au gradateur. Identifier le rôle de l’adresse fixe et le passage entre les deux moyens de communication.

#### Solution

L’utilisateur saisit les deux seuils dans son navigateur. Le serveur reçoit les valeurs et identifie le bouton utilisé. L’adresse IP fixe de la passerelle permet de la joindre sur le réseau Ethernet de l’école.

Le Raspberry Pi équipé de la carte AL DALI HAT relie Ethernet au bus d’éclairage. Le contrôleur calcule la gradation à partir des consignes et des mesures. La ligne DALI transmet les ordres aux gradateurs concernés.

**On peut régler séparément les deux zones depuis un poste du réseau, sans accéder physiquement aux luminaires.** L’apport de lumière naturelle continue d’être pris en compte localement.

## Bilan

Trois vérifications permettent de retrouver les résultats essentiels de cette étude.

- **Comparer des grandeurs de même nature.** Le mur se vérifie avec une résistance minimale. Le scénario se vérifie avec les critères du bâtiment entier. Un gain sur le chauffage ne donne pas directement une baisse de facture.
- **Préciser l’échelle du calcul.** Les 30 luminaires viennent d’une hypothèse de répartition uniforme. Les 41 luminaires sont ceux de la première implantation simulée satisfaisante. Les 132,84 € économisés par an concernent le calcul à 30 appareils.
- **Suivre les conversions.** Pour la mesure, 20 lx donnent 100 mV puis le code 20. Pour la commande, le mot de valeur 180 correspond à environ 30 % sur la courbe du bus. Le réseau IP permet de régler les consignes et le bus DALI de les appliquer par zone.

Pour s’entraîner, refaire le DR1, vérifier l’intervalle de quantification d’une tension puis reconstruire une URL d’après un formulaire.
