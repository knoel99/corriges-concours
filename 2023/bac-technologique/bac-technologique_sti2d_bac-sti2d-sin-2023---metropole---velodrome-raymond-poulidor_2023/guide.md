# Bac technologique STI2D — Bac STI2D SIN 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/13586d0a2aa46e291072c6419fd92b1dfde0daeb#diff-53dd029328316a7dca3433b1994d3fc7886ea17aabc1b0fb1595d033065c3095) |

## Présentation du sujet

Cette épreuve de quatre heures étudie le vélodrome Raymond Poulidor à Bonnac-la-Côte. Elle comporte 42 questions réparties entre deux volets indépendants. Le sujet prévoit des copies séparées et demande de rendre tous les documents réponses.

- **Partie commune, 12 points et 2 h 30 indicatives.** Justifier la géométrie et la construction de la piste, vérifier le soulèvement du dôme, dimensionner la soufflerie et étudier la condensation. La trigonométrie, les relations entre pression et force, les conversions de débit et la lecture de tableaux donnent l’essentiel des outils.
- **Partie spécifique SIN, 8 points et 1 h 30 indicative.** Choisir une sonde, suivre la conversion de la mesure en un code numérique, compléter la commande de déshumidification, puis exploiter les documents sur la sécurité du site et l’enregistrement vidéo.

Les lectures directes de documents, comme Q1.2, Q2.3, QA.1, QB.4 et QD.1, peuvent être traitées rapidement. Pour les calculs en chaîne, noter l’unité et conserver quelques chiffres intermédiaires. Les tableaux du corrigé reprennent les réponses à reporter dans les DR et DRS. Pour t’entraîner, fais le tracé ou le calcul sur le document réponse avant d’ouvrir la solution.

## Partie commune — Vélodrome Raymond Poulidor

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

Une comparaison multicritère associe un score à chaque critère et multiplie chaque score par son poids. Pour la géométrie de la piste, on mobilise la tangente au cercle pour le vecteur vitesse et les rapports trigonométriques dans le triangle rectangle pour le relèvement.

### Q1.1

> [!INDICATION]
> Repère dans le DT1 ce qu’apporte chaque solution pour les locaux, le paysage et la quantité de béton.

> [!INDICATION]
> Attribue +1 à la solution favorisée sur chaque critère. Utilise ensuite la ligne des coefficients pour établir le classement.

#### Solution

Le remblai est plus économique et s’insère mieux dans le paysage. Sa réalisation exige le compactage de la terre. L’ossature permet d’aménager des locaux sous la dalle et consomme davantage de béton, ce qui alourdit le bilan carbone selon le DT1.

| DR1 | Prix | Mise en œuvre | Vestiaires et stockage | Insertion dans le paysage | Bilan carbone | Total pondéré |
|---|---:|---:|---:|---:|---:|---:|
| Coefficient | 5 | 2 | 3 | 4 | 3 | 17 |
| Béton sur remblai | +1 | 0 | 0 | +1 | +1 | **12** |
| Béton sur ossature | 0 | +1 | +1 | 0 | 0 | **5** |

Les scores s’obtiennent en additionnant les produits de chaque note par son coefficient.

$$S_{\mathrm{remblai}}=1\times5+0\times2+0\times3+1\times4+1\times3$$

$$S_{\mathrm{ossature}}=0\times5+1\times2+1\times3+0\times4+0\times3$$

**La piste sur remblai est retenue avec 12 points contre 5.** Le résultat dépend des poids retenus dans le DR1.

### Q1.2

> [!INDICATION]
> Pour chaque pilier, cherche si le critère concerne d’abord le budget, l’empreinte environnementale ou les personnes.

#### Solution

| Pilier | Critère du DR1 | Justification |
|---|---|---|
| Économique | **Prix** | Il intervient dans le coût de l’investissement. |
| Écologique | **Bilan carbone** | Il rend compte des émissions liées à la construction, notamment à la quantité de béton. |
| Sociétal | **Insertion dans le paysage** | Elle touche au cadre de vie des riverains, mentionné dans le DT1. |

### Q1.3

> [!INDICATION]
> Détermine la distance parcourue en un demi-tour, puis exprime le kilomètre dans la même unité.

#### Solution

La longueur $L_g$ de 250 m correspond à un tour complet. Un demi-tour mesure donc 125 m.

$$n_{\mathrm{demi\text{-}tours}}=\frac{1\,000\ \mathrm{m}}{125\ \mathrm{m}}$$

$$\boxed{n_{\mathrm{demi\text{-}tours}}=8}$$

**Le nombre de demi-tours est entier.** Cela représente quatre tours complets et satisfait l’exigence de la FFC.

### Q1.4

> [!INDICATION]
> Cherche la direction de la tangente au point occupé par le cycliste en t’aidant du rayon issu de $O$.

> [!INDICATION]
> La flèche de parcours fixe le sens. L’échelle du DR2 fixe la longueur à tracer sur la feuille.

#### Solution

Le support du vecteur vitesse est la tangente au cercle au point représentant le cycliste. Sur le DR2, le cycliste est à droite de $O$ et le rayon est horizontal. La tangente est donc verticale. Le sens de parcours indiqué sur le bord du virage donne une flèche **vers le haut de la feuille**.

À raison de 20 km/h par centimètre, la longueur à tracer est

$$\ell=\frac{85\ \mathrm{km\,h^{-1}}}{20\ \mathrm{km\,h^{-1}\,cm^{-1}}}$$

$$\boxed{\ell=4{,}25\ \mathrm{cm}}$$

Placer l’origine de la flèche sur le point du cycliste.

> [!METHODE]
> Pour construire un vecteur vitesse, déterminer séparément son point d’application, sa direction, son sens et sa longueur à l’échelle.

### Q1.5

> [!INDICATION]
> Dans la coupe du virage, construis un triangle rectangle avec la hauteur du remblai et la largeur de la piste. Repère l’hypoténuse.

> [!INDICATION]
> Calcule l’angle en degrés, puis relève dans le DT2 les valeurs minimale et maximale admises.

#### Solution

Dans la coupe, la largeur de 7 m suit la pente. Elle est l’hypoténuse. La hauteur de 4,5 m est le côté opposé à $\alpha_p$.

$$\sin\alpha_p=\frac{4{,}5}{7}$$

$$\alpha_p=\arcsin\!\left(\frac{4{,}5}{7}\right)$$

$$\boxed{\alpha_p\approx 40{,}0^\circ}$$

**L’inclinaison est conforme**, puisque 40,0° est compris entre 39,39° et 40,39°.

> [!PIEGE]
> Le rapport à utiliser dépend de la dimension cotée. Le rapport hauteur sur largeur inclinée est un sinus. Le rapport hauteur sur distance horizontale serait une tangente.

### Q1.6

> [!INDICATION]
> Reprends le classement des solutions constructives et les deux vérifications de géométrie.

#### Solution

**Le choix est pertinent.** Le béton résiste aux intempéries et le remblai est favorisé par le coût, l’insertion paysagère et le bilan carbone. Un compactage soigné est nécessaire à sa mise en œuvre. La longueur de 250 m satisfait la règle des demi-tours par kilomètre. L’inclinaison obtenue avec une largeur de 7 m et une hauteur de remblai de 4,5 m respecte les limites du DT2.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

Le poids est le produit d’une masse par l’intensité de la pesanteur. Une pression relative est l’écart entre la pression intérieure et la pression extérieure. Elle s’exprime en pascals, avec $1\ \mathrm{Pa}=1\ \mathrm{N\,m^{-2}}$.

### Q2.1

> [!INDICATION]
> Identifie la surface qui correspond à la masse surfacique. Calcule la masse de la toile avant de passer au poids.

#### Solution

Le bloc « Dôme » du DT2 indique une masse surfacique de 2,17 kg/m² et une surface réelle de 11 158 m².

$$m_{\text{dôme}}=\sigma S_{\text{dôme}}$$

$$m_{\text{dôme}}=2{,}17\times 11\,158\ \mathrm{kg}$$

La masse vaut environ 24 213 kg. Le poids est dirigé vers le bas.

$$P_{\text{dôme}}=m_{\text{dôme}}g$$

$$P_{\text{dôme}}=24\,212{,}86\times 9{,}81\ \mathrm{N}$$

$$\boxed{P_{\text{dôme}}\approx 2{,}38\times 10^5\ \mathrm{N}}$$

### Q2.2

> [!INDICATION]
> Relève dans le DT3 la surface liée à la composante verticale de la force. Compare ensuite les deux forces qui s’opposent.

#### Solution

Sur chaque portion de toile, la pression agit perpendiculairement à la surface. Dans le modèle du DT3, la résultante verticale est proportionnelle à l’aire de la projection horizontale. La surface projetée de 7 200 m² est indiquée sur ce document.

$$F_{\mathrm{pression}}=p_{\mathrm{rel}}S_{\mathrm{proj}}$$

$$F_{\mathrm{pression}}=300\times7\,200\ \mathrm{N}$$

$$\boxed{F_{\mathrm{pression}}=2{,}16\times 10^6\ \mathrm{N}}$$

Cette force vers le haut dépasse le poids d’un facteur d’environ 9,1. **La surpression maximale permet le soulèvement du dôme en l’absence de perturbations extérieures.**

> [!PIEGE]
> Les deux questions utilisent des surfaces différentes. Le poids dépend de la quantité de toile, la résultante verticale de sa projection sur le plan horizontal.

### Q2.3

> [!INDICATION]
> Dans le diagramme de contexte, choisis deux éléments liés à la météo qui imposent un effort au dôme.

#### Solution

**Le vent** exerce des efforts sur la couverture. **La neige**, lorsqu’elle s’accumule, ajoute une charge verticale. Ces deux perturbations figurent dans le DT4.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

Le débit volumique est le volume d’air qui traverse une section par unité de temps. Pour une vitesse uniforme et perpendiculaire à la section, on multiplie la vitesse par l’aire de la section. Il faut ensuite mettre les débits dans la même unité pour les comparer.

### Q3.1

> [!INDICATION]
> Dans la formule donnée en tête de la page 9, utilise l’écart de pression entre le dôme et l’extérieur.

#### Solution

La pression relative est de 300 Pa et la masse volumique de l’air vaut 1,25 kg/m³.

$$V=\sqrt{\frac{2p_{\mathrm{rel}}}{\rho_{\mathrm{air}}}}$$

$$V=\sqrt{\frac{2\times 300}{1{,}25}}\ \mathrm{m\,s^{-1}}$$

$$\boxed{V\approx 21{,}9\ \mathrm{m\,s^{-1}}}$$

Cette vitesse représente l’écoulement à travers l’ouverture équivalente à l’ensemble des fuites.

### Q3.2

> [!INDICATION]
> Utilise la surface équivalente de fuite et la vitesse calculée. Combien de volumes écoulés en une seconde faut-il compter pour une heure ?

#### Solution

La surface totale de fuite est modélisée par une ouverture de 0,315 m².

$$Q_{\mathrm{fuites}}=VS$$

$$Q_{\mathrm{fuites}}\approx 21{,}91\times0{,}315\ \mathrm{m^3\,s^{-1}}$$

$$\boxed{Q_{\mathrm{fuites}}\approx 6{,}90\ \mathrm{m^3\,s^{-1}}}$$

On multiplie le nombre de mètres cubes écoulés en une seconde par 3 600 en conservant les décimales du calcul.

$$Q_{\mathrm{fuites}}\approx 6{,}9013\times3\,600\ \mathrm{m^3\,h^{-1}}$$

$$\boxed{Q_{\mathrm{fuites}}\approx 24\,845\ \mathrm{m^3\,h^{-1}}}$$

### Q3.3

> [!INDICATION]
> Constitue le débit global demandé à l’ensemble des appareils en tenant compte des deux besoins de l’énoncé.

> [!INDICATION]
> Les trois générateurs sont identiques. Lis le débit du DT5 par appareil, à la pression demandée, et cherche le premier modèle qui franchit le seuil.

#### Solution

Le gonflage seul nécessite 60 000 m³/h. La compensation des fuites porte le débit total requis à environ 84 845 m³/h.

$$Q_{\mathrm{appareil,min}}=\frac{Q_{\mathrm{gonflage}}+Q_{\mathrm{fuites}}}{3}$$

$$Q_{\mathrm{appareil,min}}\approx \frac{60\,000+24\,845}{3}\ \mathrm{m^3\,h^{-1}}$$

$$Q_{\mathrm{appareil,min}}\approx 28\,282\ \mathrm{m^3\,h^{-1}}$$

| Modèle du DT5 | Débit par appareil à 300 Pa (m³/h) | Débit de trois appareils (m³/h) |
|---|---:|---:|
| PKE320K | 21 800 | 65 400 |
| PKE420K | 30 000 | 90 000 |
| PKE550K | 35 000 | 105 000 |

**Trois PKE420K (P00)** fournissent le débit requis avec le plus petit modèle admissible.

### Q3.4

> [!INDICATION]
> À chaque étape, repère les portes ouvertes. Avec quel milieu le sas peut-il équilibrer sa pression ? Quand il est fermé, quelle pression avait-il juste avant ?

#### Solution

À l’étape 1, le sas communique avec l’extérieur. Quand les deux portes sont fermées, on conserve le niveau de pression atteint juste avant la fermeture. Le modèle suppose que l’équilibrage a eu lieu quand une porte est ouverte.

| Étape | État du sas | Pression du sas et report dans le DR3 |
|---|---|---|
| 2 | Deux portes fermées, juste après l’entrée depuis l’extérieur | **Pression extérieure, une croix.** |
| 3 | Porte intérieure ouverte, porte extérieure fermée | **Pression intérieure du dôme, trois croix.** |
| 4 | Deux portes fermées, juste après le passage vers le vélodrome | **Pression intérieure du dôme, trois croix.** |

### Q3.5

> [!INDICATION]
> Imagine le trajet de l’air si les deux portes étaient ouvertes en même temps. Relie cette situation au débit que doivent fournir les générateurs.

#### Solution

En ouvrant les portes l’une après l’autre, le sas évite un passage direct de l’air du dôme vers l’extérieur. L’air échangé à chaque entrée est limité par le volume du sas. **La perte de pression reste réduite et les générateurs ont moins de débit à compenser**, ce qui limite leur dimensionnement.

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

Le point de rosée est la température à laquelle l’air d’humidité donnée atteint la saturation lorsqu’il se refroidit. Au contact d’une piste plus froide que son point de rosée, l’air peut déposer de l’eau liquide. La température de l’air et son humidité relative servent à calculer le point de rosée, puis on compare celui-ci à la température de surface.

### Q4.1

> [!INDICATION]
> Pour chaque case vide du DR4, convertis la résistance en température avec la loi de la Pt100, puis arrondis comme dans les cases données.

#### Solution

Une Pt100 vaut 100 Ω à 0 °C. Dans le modèle du sujet, sa résistance augmente de 0,385 Ω par degré.

$$\theta_{\mathrm{sol}}=\frac{R-100}{0{,}385}$$

$$\theta_{\mathrm{sol},1}=\frac{102{,}7-100}{0{,}385}\,^\circ\mathrm{C}$$

$$\theta_{\mathrm{sol},2}=\frac{103{,}1-100}{0{,}385}\,^\circ\mathrm{C}$$

| Zone | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Résistance de la sonde au sol (Ω) | 102,7 | 103,1 | 102,7 | 102,6 | 102,7 | 102,6 |
| Température du sol (°C) | **7,01** | **8,05** | 7,01 | 6,75 | 7,01 | 6,75 |

Les valeurs déjà données confirment que deux sondes de même résistance donnent la même température avec cette loi.

### Q4.2

> [!INDICATION]
> Dans le DT7, croise la ligne de température de l’air intérieur et la colonne d’humidité relative lues dans le DT6.

> [!INDICATION]
> Compare le point de rosée de chaque zone à la température de son sol. Appuie-toi sur l’inégalité donnée dans l’exemple de la page 10.

#### Solution

Pour la zone 1, la ligne 20,2 °C et la colonne 43 % donnent 7,2 °C. Pour la zone 2, la ligne 21 °C et la colonne 42 % donnent 7,6 °C. Le DR4 fournit déjà les points de rosée des zones 3 à 6.

| Zone | Air (°C) | Humidité relative | Point de rosée (°C) | Sol (°C) | Condensation |
|---|---:|---:|---:|---:|---|
| 1 | 20,2 | 43 % | **7,2** | 7,01 | **OUI** |
| 2 | 21,0 | 42 % | **7,6** | 8,05 | **NON** |
| 3 | 20,8 | 42 % | 7,4 | 7,01 | **OUI** |
| 4 | 20,3 | 42 % | 7,0 | 6,75 | **OUI** |
| 5 | 21,6 | 40 % | 7,4 | 7,01 | **OUI** |
| 6 | 21,0 | 41 % | 7,2 | 6,75 | **OUI** |

En zone 1, le sol à 7,01 °C est plus froid que le seuil de 7,2 °C et la condensation apparaît. En zone 2, le sol reste plus chaud que son point de rosée et la piste reste sèche selon le critère donné.

> [!METHODE]
> Pour traiter un relevé de condensation, garder ensemble les trois mesures de chaque zone. La décision se prend sur l’écart entre le point de rosée et la température de la surface exposée.

### Q4.3

> [!INDICATION]
> Compare les réponses « OUI » et « NON » du DR4. Que montrerait un relevé limité à une seule de ces zones ?

#### Solution

La zone 2 est sèche alors que les cinq autres sont en situation de condensation. Un capteur placé en zone 2 ne permettrait donc pas de détecter ces zones humides. **Les mesures réparties sur la piste sont nécessaires**, car la température de surface, la température de l’air et l’humidité varient avec l’emplacement.

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

Une roue dessiccante comporte une partie qui capte l’humidité de l’air envoyé vers le dôme et une partie que l’on assèche pour lui rendre sa capacité d’absorption. À température d’air donnée, diminuer l’humidité abaisse le point de rosée.

### Q5.1

> [!INDICATION]
> Suis d’abord l’air destiné au vélodrome. À quel endroit perd-il son humidité ? Suis ensuite l’air qui régénère la roue jusqu’à son rejet.

#### Solution

L’entrée « Air extérieur » du DR5 alimente deux parcours. L’air de soufflage passe par le filtre, traverse une partie de la roue et ressort sec vers le ventilateur 2 puis le dôme. En parallèle, l’air de régénération est chauffé avant de traverser l’autre partie de la roue. Il se charge de l’humidité retirée de celle-ci et le ventilateur 1 le rejette à l’extérieur.

| Couleur proposée | Liaisons à repasser sur le DR5 |
|---|---|
| **Bleu — air humide** | Air extérieur → Filtre → Roue déshydratante. Sur l’autre branche, Air extérieur → Réchauffeur → Roue déshydratante → Ventilateur 1 → Vers Extérieur. |
| **Rouge — air sec** | Roue déshydratante → Ventilateur 2 → Dôme. |

La rotation de la roue fait passer successivement chaque secteur du côté du séchage de l’air au côté de la régénération.

### Q5.2

> [!INDICATION]
> Calcule le seuil de chaque cas en suivant le losange du DR6. Associe ensuite VRAI et FAUX aux actions figurant sous le losange.

#### Solution

Le losange demande si la température minimale du sol dépasse strictement le minimum de condensation augmenté de 5 °C. La branche VRAI correspond à la désactivation. La branche FAUX correspond à l’activation.

| Cas | Minimum sol (°C) | Minimum de condensation (°C) | Seuil (°C) | Test « sol strictement supérieur au seuil » | Activation |
|---|---:|---:|---:|---|---|
| 1 | 14 | 15 | 20 | Faux | **OUI** |
| 2 | 14 | 8 | 13 | Vrai | **NON** |
| 3 | 10 | 8 | 13 | Faux | **OUI** |

L’égalité au seuil relèverait de la branche FAUX et activerait la roue.

### Q5.3

> [!INDICATION]
> Mets en relation le temps de renouvellement de l’air et le moment où le dôme doit commencer à être déshumidifié.

#### Solution

La roue agit progressivement sur l’air d’un grand volume. Le renouvellement complet prend environ quatre heures. Si les températures évoluent pendant ce délai, la piste peut atteindre le point de rosée alors que la déshumidification commence à peine. **Le seuil augmenté de 5 °C permet d’engager l’action alors qu’une marge thermique subsiste.**

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment mesurer la température de surface de la piste du vélodrome ?

Le choix de la sonde dépend de son montage mécanique et de sa précision. Une Pt100 transforme une température en résistance. La classe fixe la tolérance du capteur et le nombre de fils intervient dans la compensation de la résistance des connexions.

### QA.1

> [!INDICATION]
> Inventorie les capteurs d’une installation type du DTS1, puis reproduis le comptage pour les zones intérieures.

#### Solution

Dans chaque zone, un capteur est fixé au sol. Le boîtier à 1 m contient une sonde de température d’air et un hygromètre. Avec six zones, on compte **six sondes de sol, six sondes d’air et six hygromètres**, soit **18 capteurs**.

### QA.2

> [!INDICATION]
> Élimine le montage prévu pour une autre surface. Mets ensuite en regard la classe de précision et le type de câblage.

#### Solution

| Modèle du DTS2 | Montage | Classe et câblage |
|---|---|---|
| SS3 | Collage ou vis d’appui sur une surface | Classe A, quatre fils |
| SS5 | Collage sur une surface | Classe B, deux fils |
| SS6 | Collier sur un tuyau | Classe A, trois fils |

**La SS3 est adaptée à la piste et appartient à la classe A.** Elle répond à la contrainte de fixation au sol. Le montage quatre fils mesure la tension aux bornes de la Pt100 avec deux fils distincts de ceux qui amènent le courant. Le DTS3 indique que ce montage compense les résistances de connexion.

### QA.3

> [!INDICATION]
> Utilise la ligne de la classe retenue dans le DTS2. Pour vérifier le cahier des charges, concentre-toi sur la température explicitement demandée.

#### Solution

Le DTS2 écrit la tolérance de classe A sous la forme $\pm\delta_A$, avec $\theta$ en °C.

$$\delta_A(\theta)=0{,}15+0{,}002\theta$$

| Température (°C) | Calcul avec le DTS2 | Tolérance (°C) |
|---|---|---:|
| −5 | $0{,}15+0{,}002\times(-5)$ | **±0,140** |
| 0 | $0{,}15+0{,}002\times0$ | **±0,150** |
| 23 | $0{,}15+0{,}002\times23$ | **±0,196** |

La tolérance usuelle de classe A s’exprime avec la valeur absolue de la température. Elle donne ±0,160 °C à −5 °C. Les deux expressions coïncident à 23 °C.

**Le capteur seul satisfait le cahier des charges à 23 °C**, puisque 0,196 °C est inférieur à 0,3 °C. La question B.7 ajoute l’effet du CAN.

## Partie B — Comment transmettre et acquérir l’information température avec un automate situé à plus de 200 mètres ?

La sonde transforme la température en une résistance. Le transmetteur local adapte cette grandeur en courant analogique pour l’acheminer sur la liaison distante. Le convertisseur analogique-numérique (CAN) associe ensuite au courant d’entrée un entier sur un nombre fixé de bits.

### QB.1

> [!INDICATION]
> Suis l’information de la mesure physique jusqu’au message d’alerte. Repère les deux étapes qui changent sa forme.

#### Solution

| Repère | Fonction à reporter sur le DRS2 | Rôle de l’organe |
|---|---|---|
| A | **ACQUÉRIR** | La sonde réagit à la température. |
| B | **ADAPTER** | Le transmetteur 4–20 mA transforme la variation de résistance en variation de courant. |
| C | **ADAPTER** | Le CAN transforme le signal analogique en code numérique. |
| D | **TRAITER** | Le programme de l’automate exploite le code issu du CAN. |
| E | **COMMUNIQUER** | Le système envoie un message d’alerte. |

### QB.2

> [!INDICATION]
> Lis séparément la grandeur électrique portée par chaque liaison et la nature du signal correspondant.

#### Solution

De la Pt100 au transmetteur, la grandeur est une résistance qui varie continûment avec la température. Du transmetteur au convertisseur, le courant varie continûment entre 4 et 20 mA.

| Liaison du DRS2 | Grandeur | Nature du signal |
|---|---|---|
| Sonde → transmetteur | **F — RÉSISTANCE** | **G — ANALOGIQUE** |
| Transmetteur → CAN | **H — COURANT** | **I — ANALOGIQUE** |

### QB.3

> [!INDICATION]
> Identifie les codes extrêmes d’un mot de 12 bits et les deux courants auxquels ils correspondent.

> [!INDICATION]
> Détermine la fraction de la plage parcourue depuis 4 mA. La partie entière s’applique en fin de calcul.

#### Solution

Douze bits donnent $2^{12}$ codes, soit 4 096 valeurs de 0 à 4 095. L’entrée de 4 mA correspond au code 0 et celle de 20 mA au code 4 095. Pour $I$ en mA, la fraction de la plage parcourue depuis 4 mA vaut $(I-4)/16$. Le code est la partie entière de cette fraction multipliée par l’étendue des codes.

$$N=\operatorname{ENT}\!\left[\frac{2^{12}-1}{20-4}(I-4)\right]$$

$$N=\operatorname{ENT}\!\left[\frac{4095}{16}(I-4)\right]$$

Comme $4095/16$ vaut 255,9375 et que le terme constant est son produit par −4, on obtient

$$\boxed{N=\operatorname{ENT}\!\left[255{,}9375\,I-1023{,}75\right]}$$

> [!METHODE]
> Pour vérifier une formule de conversion linéaire, tester les deux valeurs aux extrémités. Ici, 4 mA et 20 mA doivent donner les codes extrêmes.

### QB.4

> [!INDICATION]
> Recherche la plus petite valeur dans la colonne des minima et la plus grande dans celle des maxima du DTS3.

#### Solution

Janvier et décembre ont le minimum le plus bas, **$\theta_{\min}=-5\,^\circ\mathrm{C}$**. Août a le maximum le plus haut, **$\theta_{\max}=35\,^\circ\mathrm{C}$**. Les deux valeurs sont à reporter sur le DRS1.

### QB.5

> [!INDICATION]
> Parmi les valeurs admises pour chaque borne, retiens celles qui permettent la plus grande excursion de température.

> [!INDICATION]
> Pour chaque ligne du tableau, convertis la température en courant, puis le courant en code.

#### Solution

La borne basse du DRS1 peut aller de −10 °C à −2 °C et la borne haute de 32 °C à 40 °C. **On choisit −10 °C pour valeur1 et 40 °C pour valeur2.** Ces deux valeurs couvrent les variations envisagées au-delà des extrêmes observés.

Le courant part de 4 mA à −10 °C et augmente de 16 mA lorsqu’on gagne 50 °C. La relation écrite dans le DRS1 donne, avec $\theta$ en °C et $I$ en mA,

$$I=\frac{16\theta+360}{50}$$

On applique ensuite la relation du CAN.

$$N=\operatorname{ENT}\!\left[\frac{4095}{16}(I-4)\right]$$

| Température (°C) | Courant (mA) | Code $N$ |
|---|---:|---:|
| −10 | **4,0** | **0** |
| 10 | **10,4** | **1 638** |
| 40 | **20,0** | **4 095** |

À 10 °C, on a parcouru 20 °C sur les 50 °C de la plage, soit 40 % de l’étendue. Le code 1 638 représente bien 40 % de 4 095.

### QB.6

> [!INDICATION]
> Isole $\Delta\theta$ dans la relation donnée. Quel écart entre deux codes correspond au plus petit pas possible ?

#### Solution

La pente de 81,9 codes par degré donne la correspondance entre une variation de code et une variation de température.

$$\Delta\theta=\frac{\Delta N}{81{,}9}$$

$$\Delta\theta=\frac{1}{81{,}9}\ ^\circ\mathrm{C}$$

$$\boxed{\Delta\theta\approx 0{,}0122\ ^\circ\mathrm{C}}$$

La résolution mesure la finesse du pas de mesure numérique. La tolérance de la sonde contribue aussi à la précision globale.

### QB.7

> [!INDICATION]
> Réunis la tolérance de la sonde à 23 °C et le pas de quantification. Cherche une borne valable même si les deux erreurs se cumulent.

#### Solution

D’après QA.3, l’écart dû à la sonde est borné par 0,196 °C à 23 °C. La partie entière prend le code immédiatement inférieur ou égal à la valeur calculée avant quantification. L’erreur correspondante est donc inférieure à un pas de 0,0122 °C environ.

$$\delta_{\mathrm{tot}}=\delta_A+\Delta\theta$$

$$\delta_{\mathrm{tot}}\approx (0{,}196+0{,}0122)\ ^\circ\mathrm{C}$$

$$\boxed{\delta_{\mathrm{tot}}\approx 0{,}208\ ^\circ\mathrm{C}}$$

**Pour les deux erreurs étudiées, le cahier des charges est validé.** La borne obtenue reste inférieure à 0,3 °C à la température demandée.

### QB.8

> [!INDICATION]
> Compte un canal d’entrée par transmetteur. Soustrais les canaux disponibles sur l’automate et détermine le nombre entier de modules couvrant le besoin restant.

#### Solution

Il faut **18 entrées 4–20 mA**, soit trois entrées pour chacune des six zones. Le DTS4 donne 12 voies intégrées. Le tableau du DTS5 réserve les six voies restantes aux modules et indique quatre entrées 4–20 mA par TXM1.

$$n_{\text{entrées en extension}}=18-12$$

Un module couvre quatre entrées. **Deux TXM1** en couvrent huit et laissent deux voies libres. Ce nombre est compatible avec la limite de quatre modules du DTS4. La commande D0 relève de la sortie numérique indiquée dans le DTS5.

## Partie C — Comment contrôler le système de déshumidification en fonction des données techniques températures sol, air et l’humidité de chaque zone (1 à 6) ?

Un tableau associe ici l’indice d’une zone à sa mesure. Pour calculer un minimum en un parcours, on initialise le résultat avec la première valeur, puis on le met à jour chaque fois qu’une valeur plus petite est rencontrée. La commande prend ensuite une décision binaire à partir des seuils.

### QC.1

> [!INDICATION]
> Repère dans le DTS5 la broche d’hygrométrie de la première zone puis celle de la dernière. Déduis le décalage constant à ajouter à l’indice de zone.

#### Solution

Les broches 1 à 6 correspondent au sol et les broches 7 à 12 à l’air. L’hygrométrie utilise les broches 13 à 18. Pour passer de la zone d’indice $i$ à la broche correspondante, on ajoute 12 à cet indice. On reprend le facteur fourni dans le DRS3.

```text
humidite[i] = hum_vers_N * lectureEntreeAnalogique(broche_automate[i + 12])
```

Avec un code $N$ brut, retrouver une température à partir de l’étalonnage de QB.5 implique de diviser le code par 81,9 et d’ajouter la borne basse de −10 °C. La conversion d’un code brut en humidité relative dépend de la plage d’étalonnage du transmetteur d’hygrométrie. La ligne à compléter reprend la forme imposée par le DRS3.

### QC.2

> [!INDICATION]
> Transpose au tableau des points de rosée le test déjà donné dans le DRS4 pour les températures du sol.

#### Solution

Le minimum de condensation vaut initialement `temp_condensation[1]`. Pour chaque indice de 2 à 6, le test compare le point de rosée courant à la meilleure valeur déjà trouvée.

```text
Si temp_condensation[i] < temp_mini_condensation
Alors temp_mini_condensation = temp_condensation[i]
Fin de Si
```

Après chaque passage, `temp_mini_condensation` est le minimum sur les zones déjà parcourues. En fin de boucle, il porte donc sur les six zones.

> [!METHODE]
> Pour initialiser un minimum, une valeur réellement présente dans le tableau fonctionne pour tout jeu de données, y compris lorsque toutes les valeurs ont le même signe.

### QC.3

> [!INDICATION]
> Pour chaque branche du DRS4, identifie d’abord l’action demandée. Cherche ensuite dans le DTS5 le niveau logique correspondant.

#### Solution

Le DTS5 associe le niveau 1 à la mise en marche et le niveau 0 à l’arrêt. Lorsque le minimum sol dépasse strictement le seuil avec marge, le DRS4 arrête la roue.

```text
Si temp_mini_sol > temp_mini_condensation + 5
Alors D0 = 0
Sinon D0 = 1
Fin de Si
```

À l’égalité, le test est faux et D0 vaut 1. Ce choix est cohérent avec le DR6.

### QC.4

> [!INDICATION]
> Explique le rôle de chacune des trois mesures d’une zone. Compare ensuite la décision par zone avec la décision obtenue à partir des minima globaux.

#### Solution

Le couple température de l’air et humidité relative donne le point de rosée. La température de la piste permet d’évaluer le risque local. Le système diffuse de l’air plus sec lorsque la roue est commandée. La marge de 5 °C sert à lancer cette action en avance.

Le minimum de condensation et le minimum du sol sont recherchés séparément. Prenons deux zones à 14 °C au sol, l’une avec un point de rosée de 8 °C, l’autre avec un point de rosée de 15 °C. Si les autres zones ont des températures du sol au moins égales à 14 °C et des points de rosée au moins égaux à 8 °C, le test global compare 14 °C à 13 °C. Il arrête la roue alors que la seconde zone est déjà en situation de condensation.

**Pour intervenir dès qu’une zone est à risque avec la marge du sujet**, on calcule l’écart pour chaque zone.

$$\Delta T_i=T_{\mathrm{sol},i}-T_{\mathrm{condensation},i}$$

On active la roue dès qu’au moins un de ces écarts est inférieur ou égal à 5 °C.

> [!PIEGE]
> Un point de rosée plus élevé peut créer un risque même sur une zone moins froide. Pour une décision locale, associer les deux températures de la même zone avant de chercher l’écart minimal.

## Partie D — Comment sécuriser le site ?

Un détecteur de chocs signalant des impacts répétés, des détecteurs de mouvement aux accès et une observation vidéo apportent des informations complémentaires. Un algorigramme distingue les tests, placés dans les losanges, des actions placées dans les rectangles.

### QD.1

> [!INDICATION]
> Relève un dispositif pour la clôture, un pour la surveillance visuelle et un pour les accès.

#### Solution

- **Le dispositif de détection des chocs sur la clôture** comprend le fil et le module électronique de comptage.
- **Les caméras IP** assurent la surveillance vidéo continue.
- **Les détecteurs volumétriques** surveillent les mouvements devant les portails fermés.

### QD.2

> [!INDICATION]
> Compare un choc accidentel isolé à une succession de chocs rapprochés. Quel est le rôle de la durée dans le tri entre ces deux situations ?

#### Solution

Un ballon peut provoquer un choc ponctuel. Le seuil de **trois chocs pendant une durée de sept secondes** demande plusieurs événements rapprochés avant de signaler une intrusion. Ce filtrage réduit les alertes accidentelles. Trois chocs comptés dans la période suffisent à déclencher l’émission d’un message sur le réseau 4G.

### QD.3

> [!INDICATION]
> Compte les portails sur le schéma du DTS6 et repère les emplacements à surveiller après fermeture.

#### Solution

**Un détecteur volumétrique est installé devant chacun des deux portails.** Après la fermeture, il repère les mouvements dans sa zone de passage. Les deux détecteurs couvrent ainsi les deux accès et complètent la surveillance de la clôture.

### QD.4

> [!INDICATION]
> Le premier losange contrôle la durée. Retrouve la grandeur que doit tester le second et affecte l’action à chaque issue.

#### Solution

La fenêtre d’acquisition dure 7 000 ms. Quand le premier test devient vrai, le second compare le nombre de chocs acquis à 3. Le DRS5 se complète ainsi.

| Emplacement | Texte à inscrire |
|---|---|
| Losange | **nb_choc >= 3** |
| Rectangle de la branche VRAI | **Détection d’intrusion** |
| Rectangle de la branche FAUX | **Pas de détection d’intrusion** |

Le signe `>=` inclut le cas d’exactement trois chocs.

### QD.5

> [!INDICATION]
> Pour conclure, relie chaque dispositif à son rôle dans le repérage, l’alerte ou la vérification.

#### Solution

**La protection associe la détection périmétrique et la surveillance des accès.** Un événement détecté sur la clôture peut donner lieu à une alerte 4G après filtrage des chocs isolés. Les capteurs volumétriques signalent les mouvements aux portails fermés. Les caméras servent à la levée de doute et l’enregistrement permet de revenir sur un événement récent.

## Partie E — Comment visualiser le site et stocker des images vidéo ?

À capacité de disque fixée, la durée d’enregistrement dépend du débit de la vidéo. À réglages vidéo identiques, huit caméras produisent ensemble huit fois le volume d’une seule caméra sur la même durée.

### QE.1

> [!INDICATION]
> Choisis dans les deux tableaux du DTS7 la même ligne de résolution et la même colonne de capacité pour lire deux durées comparables.

#### Solution

À 30 images/s, en 1 280 × 1 024 pixels et sur un disque de 1 TB, le tableau donne 14 jours pour une caméra en H-264 et 8 jours en MPEG-4. **Le H-264 permet l’enregistrement le plus long** aux paramètres comparés dans le DTS7.

### QE.2

> [!INDICATION]
> Le tableau est établi pour une caméra. Exprime le besoin des huit caméras en nombre de journées d’enregistrement pour une seule caméra.

> [!INDICATION]
> Compare ce nombre aux durées indiquées dans la ligne H-264 à 1 280 × 1 024 pixels et à 30 images/s.

#### Solution

En H-264, une caméra utilise 1 TB pour 14 jours aux paramètres demandés. Huit caméras sur trois jours demandent l’équivalent de 24 jours pour une caméra.

$$C_{\mathrm{requise}}=\frac{8\times3}{14}\ \mathrm{TB}$$

$$C_{\mathrm{requise}}\approx 1{,}71\ \mathrm{TB}$$

Le DTS7 donne 28 jours avec 2 TB pour une caméra. Le même disque, partagé entre les huit caméras, fournit la durée suivante.

$$t_{\text{8 caméras}}=\frac{28}{8}\ \mathrm{jours}$$

$$\boxed{t_{\text{8 caméras}}=3{,}5\ \mathrm{jours}}$$

**Le disque de 2 TB est le plus petit proposé qui permette de conserver trois jours.** Cette durée laisse un délai pour examiner la vidéo après un événement et reste compatible avec le disque choisi.

## Bilan

| Questions à retravailler | Méthode réutilisable |
|---|---|
| Q1.4 à Q1.5 | Construire une tangente à la trajectoire, puis choisir le rapport trigonométrique à partir des côtés réellement cotés. |
| Q2.1 à Q3.3 | Identifier la surface adaptée à la grandeur recherchée, homogénéiser les unités, puis sélectionner le premier équipement qui satisfait le débit requis. |
| Q4.1 à Q5.3 | Convertir la résistance de la Pt100, lire le point de rosée et interpréter un seuil avec marge, y compris le cas de l’égalité. |
| QB.3 à QB.8 | Retrouver une conversion à partir de ses deux extrémités, majorer la quantification et vérifier le nombre de voies d’acquisition. |
| QC.1 à QC.4 | Indexer un tableau à partir du câblage, rechercher un minimum et valider le critère de décision sur des zones aux mesures différentes. |
| QD.4 et QE.2 | Vérifier le traitement de l’égalité dans un test, puis dimensionner une capacité à partir d’un abaque par appareil. |

Les prérequis à revoir sont les ordres de grandeur et conversions d’unités, la notion de point de rosée, l’interpolation linéaire, les codes binaires et les boucles de parcours d’un tableau.
