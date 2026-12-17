# Bac technologique STI2D — Polynésie 2023 — Architecture et construction · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/75e2d89cee7974a7d2c685c41d0e407bc1c79505#diff-3e278b3593eaf238258cccc9b9c34dec01b53bde499732a8fe91e783121948dc) |

## Présentation du sujet

L’école maternelle Charles de Gaulle à Mons-en-Barœul doit réduire ses dépenses de chauffage et d’éclairage. La commune envisage aussi de végétaliser la toiture de la salle de jeux et de corriger l’acoustique de la classe 3.

L’épreuve dure **4 h** et comporte **27 questions**. Les deux parties sont indépendantes. Sur les **2 h 30 de la partie commune (12 points)**, on peut réserver 1 h 20 à la thermique et 1 h 10 à l’éclairage. Sur les **1 h 30 de la partie spécifique (8 points)**, prévoir 55 min pour les fondations et 35 min pour l’acoustique, relecture comprise. Tous les documents réponses sont à rendre.

Les calculs de résistance, de volume et de surface sont accessibles d’emblée. Le principal défi consiste à choisir les données pertinentes. Vérifier quel local est étudié en Q1.7, quel effectif est imposé en Q1.16 et quelles charges combiner en QA.5.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

On part du cahier des charges de la commune, puis on étudie une paroi et la régulation d’une classe. Le dernier choix concerne le panneau isolant, dont il faut aussi évaluer le poids et l’impact climatique.

### Q1.1

> [!INDICATION]
> Relier chaque objectif du DT1 à ce qu’il change pour les ressources, pour les usagers ou pour le budget de la commune.

#### Solution

**Les trois dimensions du développement durable sont présentes.**

| Pilier | Choix ou engagement du projet | Effet recherché |  
|---|---|---|  
| Environnemental | Isoler les parois par l’extérieur | Réduire les pertes de chaleur et l’énergie à fournir à l’école |  
| Sociétal | Permettre l’accès au réfectoire depuis l’école aux personnes à mobilité réduite | Assurer l’autonomie des usagers pour le trajet du repas |  
| Économique | Réduire de 30 à 50 % la facture énergétique de l’école | Diminuer une dépense récurrente de la collectivité |

### Q1.2

> [!INDICATION]
> Partir de la nature de l’opération dans le DT2. À chaque embranchement, inscrire la donnée du DT1 qui justifie le chemin suivi.

#### Solution

L’école existe déjà et les travaux visent sa rénovation. Dans la branche « existant » du DT2, trois renseignements du DT1 permettent de continuer.

1. La construction est postérieure à 1948.
2. La surface de plancher de 1 500 m² dépasse le seuil de 1 000 m².
3. Le coût des travaux de rénovation thermique excède 25 % de la valeur du bâtiment.

On arrive à la **RT globale de l’existant, arrêté du 13 juin 2008**, selon l’organigramme du dossier.

### Q1.3

> [!INDICATION]
> Pour chaque critère du DT3, chercher la ligne de contrôle correspondante dans chacun des deux tableaux du DT4.

> [!INDICATION]
> Examiner les deux comparaisons demandées pour l’énergie primaire. À quoi sert l’état initial ? À quoi sert la référence du moteur de calcul ?

#### Solution

**Rappel de cours.** Le besoin bioclimatique $B_{\mathrm{bio}}$ traduit l’effet de la conception sur les besoins de chauffage, de rafraîchissement et d’éclairage artificiel. Le DT2 indique qu’il doit rester sous sa valeur de référence. Le coefficient $U_{\text{bât}}$ caractérise les déperditions à travers l’enveloppe. Plus il est faible, plus l’enveloppe est isolante. Le DT4 vérifie qu’il ne dépasse pas sa valeur maximale.

La consommation primaire $C_{\mathrm{ep}}$ rassemble les usages énergétiques du bâtiment. Le DT3 exige un gain d’au moins 30 % par rapport à l’état initial et le respect de la consommation de référence. Pour un état initial de 253,69 kWh d’énergie primaire par m², le premier test fixe la limite suivante.

$$C_{\mathrm{limite}}=0{,}70\,C_{\mathrm{ep,initiale}}$$

$$C_{\mathrm{limite}}\approx177{,}58\ \mathrm{kWh_{ep}/m^2}$$

Il faut aussi que la température opérative maximale $T_{\mathrm{ic}}$ en occupation par temps chaud reste sous sa référence et que les composants respectent leurs performances minimales, appelées garde-fous.

| Vérification du DT4 | Scénario 1 | Scénario 2 |  
|---|---:|---:|  
| $U_{\text{bât}}$ pour un maximum de 0,934 W/(m²·K) | 0,576 | 0,576 |  
| Baisse de la consommation primaire totale | 32,58 % | 60,81 % |  
| Consommation du projet en kWh d’énergie primaire par m² | 171,04 | 99,43 |  
| Référence respective dans la même unité | 144,26 | 133,47 |  
| Confort d’été et garde-fous | Conformes | Conformes |

La consommation des deux scénarios reste sous la limite de 177,58 kWh d’énergie primaire par m². En revanche, 171,04 dépasse 144,26 dans le scénario 1, alors que 99,43 reste sous 133,47 dans le scénario 2. Les autres contrôles étant satisfaits, **on retient le scénario 2**. Aux travaux sur les murs, la toiture et les menuiseries, il ajoute une ventilation mécanique contrôlée (VMC) double flux et le remplacement de l’éclairage.

> [!METHODE]
> Lire les références dans la colonne du scénario concerné. Comparer ensuite chaque résultat à sa propre limite. Un seul critère obligatoire en échec suffit à écarter une solution.

### Q1.4

> [!INDICATION]
> Dans le DR1, vérifier l’unité des épaisseurs et lire le renvoi sous le tableau avant d’effectuer les divisions.

#### Solution

**Rappel de cours.** La conductivité $\lambda$ mesure la capacité d’un matériau à transmettre la chaleur. Pour une couche homogène, augmenter l’épaisseur $e$ ou diminuer la conductivité augmente la résistance thermique surfacique.

$$R=\frac{e}{\lambda}$$

Le panneau est plus épais et moins conducteur que le polystyrène. On s’attend donc à une résistance plus grande pour cette couche.

| Couche du DR1 | Épaisseur en m | Conductivité en W/(m·K) | Résistance en m²·K/W |  
|---|---:|---:|---:|  
| Béton plein armé | 0,20 | 2,3 | 0,087 soit **0,09** |  
| Polystyrène expansé | 0,05 | 0,05 | **1,00** |  
| Panneau sandwich en mousse rigide | 0,14 | 0,022 | 6,364 soit **6,36** |

On laisse les lignes de la lame d’air de 2 cm et de la vêture en brique de 10 cm hors du calcul. L’air communique avec l’extérieur, ce qui explique la consigne donnée au bas du DR1.

> [!METHODE]
> La division d’une épaisseur en mètres par une conductivité en W/(m·K) donne des m²·K/W. Cette vérification permet de détecter une inversion du quotient.

### Q1.5

> [!INDICATION]
> Suivre le trajet de la chaleur de l’air intérieur jusqu’à l’air extérieur. Quelles résistances faut-il ajouter aux trois valeurs calculées ?

> [!INDICATION]
> Croiser la ligne du type de paroi et la colonne du type de travaux dans le DT5.

#### Solution

La chaleur traverse successivement les couches de la paroi. Leurs résistances sont en série. Les échanges avec l’air des deux côtés apportent les résistances superficielles $R_i$ et $R_e$.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\mathrm{m^2\,K/W}$$

$$\boxed{R_{\mathrm{therm}}\approx7{,}62\ \mathrm{m^2\,K/W}}$$

Le DT5 fixe à 2,3 m²·K/W le minimum pour ce mur en rénovation. La résistance obtenue dépasse trois fois ce minimum. **La paroi rénovée satisfait l’exigence.**

### Q1.6

> [!INDICATION]
> Repérer d’abord le radiateur, le thermomètre et le signal sinusoïdal. Suivre ensuite la flèche qui ramène la mesure au comparateur.

#### Solution

Le chauffage apporte de la chaleur à l’air intérieur. La paroi en laisse passer vers l’extérieur. L’évolution de la température mesurée dépend du bilan de ces deux échanges et de la capacité thermique de l’air.

| Repère à placer sur le DR2 | Position | Indices et fonction |  
|---|---|---|  
| **B** | Grand cadre supérieur gauche | Consigne, comparateur, commande et radiateur. Le descriptif prévoit la mise en marche sous 17 °C et l’arrêt à 20 °C. |  
| **C** | Cadre supérieur droit | Volume d’air chauffé et thermomètre. La mesure revient vers le comparateur. |  
| **A** | Cadre inférieur droit | Variation de température extérieure et paroi qui modélise les déperditions. |

On adopte la convention du DR2. Les paramètres réglés dans le composant sont internes. Les signaux d’entrée et de sortie du composant sont externes.

| Grandeur du DR2 | Type | Rôle |  
|---|---|---|  
| Conductivité thermique de la paroi | Interne | Propriété du matériau |  
| Épaisseur de la paroi | Interne | Paramètre géométrique |  
| Variation de la température extérieure | Externe | Entrée imposée par le climat |  
| Variation de la température intérieure | Externe | Sortie mesurée et transmise au régulateur |

> [!PIEGE]
> Dans « température intérieure », le mot « intérieure » précise le lieu de mesure. Pour classer la variable, il faut regarder si la valeur est échangée entre les blocs.

### Q1.7

> [!INDICATION]
> Comparer la pente des phases de refroidissement, puis compter les créneaux de commande du chauffage sur toute la durée de chaque simulation.

> [!INDICATION]
> Dans le DT4, choisir le poste qui correspond au phénomène simulé. Conserver le même sens du rapport pour les temps et pour les consommations.

#### Solution

**Lecture du DT6.** La température extérieure varie entre 6,5 et 14,5 °C sur 12 h. La température intérieure descend d’environ 20 à 18 °C entre deux relances. Après les travaux, la pente de refroidissement est plus faible. On passe de 23 créneaux de chauffe à 5. Les 18 °C sont lus sur les courbes, tandis que le texte du DR2 indique un seuil bas de 17 °C pour le bloc B.

**Durées de marche.** Avec $n$ impulsions de durée moyenne $\tau$, le temps de marche est $t=n\tau$. Chaque impulsion dure en moyenne 305 s.

| État | Impulsions | Temps de marche |  
|---|---:|---:|  
| Avant rénovation | 23 | 7 015 s |  
| Après rénovation | 5 | 1 525 s |

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{7\,015}{1\,525}$$

$$\boxed{R_t=4{,}60}$$

**Consommation primaire de chauffage.** Le tableau inférieur du scénario 2 fournit 188,176 kWh d’énergie primaire par m² dans l’état initial, puis 53,841 dans le projet.

$$R_c=\frac{C_{\mathrm{ep,chauffage,avant}}}{C_{\text{ep,chauffage,après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx3{,}50}$$

À puissance constante, l’énergie délivrée est proportionnelle au temps de fonctionnement. Le gain relatif correspondant à un rapport avant/après $R$ vaut $1-1/R$. On trouve ainsi **78,3 % de réduction du temps de chauffe** dans la simulation et **71,4 % de réduction de l’énergie primaire de chauffage** dans l’étude thermique.

La classe simulée ne perd de chaleur que par ses parois extérieures modélisées. Le cycle climatique se limite à une variation entre deux moyennes hivernales. À l’échelle de l’école, les planchers, la toiture, les fenêtres et la ventilation participent aux déperditions. Le calcul réglementaire tient aussi compte des horaires d’occupation et du climat local. Ces différences expliquent qu’on ne retrouve pas le même rapport.

### Q1.8

> [!INDICATION]
> Utiliser d’abord la surcharge du DT1 comme critère éliminatoire. Puis comparer les deux produits pour une même surface de paroi et une même durée de service.

#### Solution

Le DT1 limite la surcharge à 10 kg/m². Le DT7 décrit les panneaux complets, parements compris. On peut donc comparer directement leurs masses surfaciques.

| Critère du DT7 | Laine de roche et acier | Mousse rigide et aluminium |  
|---|---:|---:|  
| Masse surfacique en kg/m² | 19,5 | 4,48 |  
| Changement climatique en kg éq. CO₂ pour 1 m² sur 50 ans | 47,7 | 6,99 |  
| Conductivité en W/(m·K) | 0,043 | 0,022 |

**Seul le panneau en mousse rigide à parements aluminium convient** pour la charge. La marge disponible est de 5,52 kg/m². La laine de roche avec ses parements dépasse la limite de 9,5 kg/m².

Le rapport des impacts climatiques, obtenu en divisant 47,7 par 6,99, vaut environ 6,82. Le panneau retenu réduit donc l’impact de près de **85 %** sur cet indicateur.

À épaisseur commune, le quotient des résistances se déduit de celui des conductivités.

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{\lambda_{\mathrm{laine}}}{\lambda_{\mathrm{mousse}}}$$

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}\approx1{,}95$$

La mousse procure presque le double de résistance thermique pour la même épaisseur.

> [!PIEGE]
> Le DT7 distingue plusieurs impacts. La ligne « déchets dangereux » est moins favorable à la mousse. La conclusion environnementale doit préciser le critère que la question demande de comparer.

### Q1.9

> [!INDICATION]
> Relier chaque choix à une exigence chiffrée. Distinguer ce que l’on sait du mur, du bâtiment entier et de la dépense en euros.

#### Solution

Le bardage en mousse rigide de 14 cm limite la surcharge à 4,48 kg/m², sous les 10 kg/m² admis. La paroi atteint 7,62 m²·K/W pour un minimum de 2,3. L’impact climatique est le plus faible des deux solutions et le chauffage se déclenche moins souvent.

On peut quantifier le seul effet de la paroi à écart de température constant. La résistance initiale, obtenue en retirant le panneau du calcul de Q1.5, vaut environ 1,257 m²·K/W. La puissance thermique traversant une paroi de surface $S$ soumise à un écart $\Delta T$ vaut

$$P_{\mathrm{perdue}}=\frac{S\,\Delta T}{R_{\mathrm{therm}}}$$

$$\frac{P_{\text{après}}}{P_{\mathrm{avant}}}=\frac{R_{\mathrm{avant}}}{R_{\text{après}}}$$

Le quotient vaut environ 0,165. **Les pertes à travers ce mur diminuent donc d’environ 83,5 %** dans ces conditions.

À l’échelle de l’école, le scénario 2 associe plusieurs travaux et réduit de 60,81 % la consommation primaire totale. **L’ITE répond aux exigences techniques et contribue à l’objectif de baisse de facture de 30 à 50 %.** Pour chiffrer la rentabilité de l’ITE seule, il faudrait isoler sa part dans les économies, connaître le prix de l’énergie et le montant des travaux correspondants.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

Il faut successivement comparer les coûts, estimer l’éclairement au sol et déterminer la dépense annuelle. Les trois puits de lumière naturelle interviennent dans le choix de la commande.

### Q1.10

> [!INDICATION]
> Sur le DT8, regarder l’ordonnée à l’origine, la pente entre deux achats et les sauts signalés par des cercles. Comparer les courbes à une date commune.

#### Solution

L’ordonnée à l’origine représente l’achat de la première lampe. La pente entre deux remplacements traduit le coût d’usage par an. Un saut correspond à l’achat d’une nouvelle lampe. La LED démarre vers 11 €, au-dessus des deux autres, puis son coût augmente plus lentement.

| Technologie | Remplacements visibles sur dix ans | Coût global vers dix ans |  
|---|---|---:|  
| Halogène | Environ tous les deux ans | 78 € |  
| Fluocompacte | Un rachat vers six ans | 25 € |  
| LED | Aucun | 20 € |

**La LED revient le moins cher sur dix ans** et sa durée de service couvre toute la période observée.

> [!METHODE]
> Le DT8 compare des lampes représentatives. La LED de 6 W du graphique sert uniquement à cette comparaison. Les calculs de la salle de jeux utilisent la fiche du DT9.

### Q1.11

> [!INDICATION]
> Chercher le flux dans les performances initiales et l’angle dans les caractéristiques générales du DT9. Sur un croquis en coupe, situer l’axe du faisceau entre ses deux bords.

#### Solution

Le DT9 présente le Philips CoreLine Downlight **DN140B**. Sa ligne « Flux lumineux initial » indique **2 200 lm**. La ligne « Angle d’ouverture du faisceau de lumière » donne **120°**. Le demi-angle, mesuré à partir de l’axe, est donc de 60°.

**Rappel de cours.** Le flux lumineux $\Phi$ s’exprime en lumens. L’éclairement $E$ mesure le flux reçu par unité de surface, en lux. Un lux correspond à un lumen par mètre carré.

Pour la hauteur $h$ entre le luminaire et le plan d’activité, l’estimation simplifiée employée dans cette épreuve s’écrit

$$E=\frac{\Phi\cos(\alpha/2)}{h^2}$$

Le sol est à 2,8 m. En mode degrés, le cosinus du demi-angle vaut 0,5.

$$E=\frac{2\,200\times0{,}5}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\approx140\ \mathrm{lx}}$$

> [!PIEGE]
> Le DT9 comporte aussi une ligne « Faisceau du luminaire » à 90°. L’intitulé demandé reprend celui de l’angle d’ouverture. Le calcul proposé pour cette épreuve reste une estimation. Un calcul point par point demande la répartition de l’intensité lumineuse selon la direction.

### Q1.12

> [!INDICATION]
> Quelle surface reçoit le flux disponible si on suppose que chaque mètre carré reçoit le même nombre de lumens ?

#### Solution

Lorsque l’éclairement est uniforme, le flux reçu est le produit de l’éclairement par l’aire. En supposant que l’on utilise tout le flux au niveau estimé à la question précédente,

$$S=\frac{\Phi}{E}$$

Avec 2 200 lm et un éclairement voisin de 140,3 lx avant arrondi, on trouve

$$\boxed{S\approx15{,}7\ \mathrm{m^2}}$$

Cette **surface équivalente** sert à estimer un nombre de luminaires. Dans une salle réelle, l’éclairement varie d’un point à l’autre. Les courbes du DT10 permettent d’étudier ces variations.

### Q1.13

> [!INDICATION]
> Lire l’exigence « Éclairage » du DT1. Dans quel sens faut-il former le quotient pour qu’une insuffisance donne un facteur supérieur à un ?

> [!INDICATION]
> Suivre les courbes passant entre les luminaires au centre de la pièce. Chercher l’implantation la moins fournie qui éclaire suffisamment toute cette zone.

#### Solution

Le plan d’activité doit recevoir 300 lx. Les 140 lx estimés pour un appareil laissent un déficit d’environ 160 lx. **Un luminaire isolé ne suffit pas.** Pour connaître le facteur d’insuffisance, on divise le niveau exigé par le niveau obtenu.

$$f=\frac{E_{\text{exigé}}}{E}$$

$$f\approx\frac{300}{140}$$

$$\boxed{f\approx2{,}14}$$

Une courbe isolux relie les points de même éclairement. Il faut examiner les creux entre les appareils.

| Implantation du DT10 | Luminaires | Lecture des courbes isolux |  
|---|---:|---|  
| 1 | 19 | Le centre reste sous 300 lx, avec des courbes à 180 et 240 lx. |  
| 2 | 29 | Des zones à 240 lx subsistent entre les zones à 300 lx. |  
| 3 | 41 | Une large zone centrale atteint environ 350 lx. |  
| 4 | 54 | Environ 450 lx au centre, avec 13 appareils de plus que pour l’implantation 3. |

**L’implantation 3, avec 41 luminaires, est la plus adaptée.** Elle couvre régulièrement la zone centrale où jouent les enfants. Les valeurs plus faibles se situent en périphérie.

### Q1.14

> [!INDICATION]
> Commencer par estimer combien de surfaces équivalentes couvrent la salle. Appliquer ensuite le facteur fixé pour cette question et choisir le sens de l’arrondi.

#### Solution

On cherche le nombre de luminaires permettant à la fois de couvrir la surface et d’augmenter l’éclairement moyen. On utilise le facteur 2,15 donné pour la suite.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f$$

$$N_{\mathrm{th}}\approx\frac{215}{15{,}7}\times2{,}15$$

Le résultat vaut environ 29,44. La valeur entière immédiatement supérieure est **30 luminaires**.

> [!METHODE]
> Pour contrôler ce minimum, imaginer que tout le flux arrive uniformément au sol. La salle demande alors 215 fois 300, soit 64 500 lm. Avec 29 appareils, on dispose de 63 800 lm. Avec 30, on atteint 66 000 lm. Ce calcul ignore les pertes et les écarts d’éclairement entre les points du sol.

### Q1.15

> [!INDICATION]
> Repérer l’efficacité à la mise en service sur le DT9. Pour mesurer une progression, à quelle valeur doit-on rapporter la différence ?

#### Solution

**Rappel de cours.** L’efficacité lumineuse est le flux fourni par watt électrique absorbé.

$$\eta=\frac{\Phi}{P}$$

Le DT9 indique **107 lm/W**, valeur cohérente avec les 2 200 lm obtenus pour 20,5 W. Les tubes donnaient environ 80 lm/W. Chaque watt produit donc 27 lm supplémentaires.

$$g_\eta=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g_\eta=\frac{27}{80}$$

$$\boxed{g_\eta=33{,}75\,\%}$$

> [!PIEGE]
> Le pourcentage précédent mesure le gain de flux par watt. À flux identique, la puissance nécessaire vaut $\Phi/\eta$. La fraction de puissance économisée est alors $1-80/107$, soit environ **25,2 %**. Une hausse d’efficacité et une baisse de consommation ont des bases de calcul différentes.

### Q1.16

> [!INDICATION]
> Dresser le bilan annuel des 30 appareils en supposant d’abord qu’ils fonctionnent à pleine puissance pendant toute l’ouverture.

> [!INDICATION]
> Partager cette énergie de référence en deux fractions. Laquelle sert à calculer la nouvelle consommation ? Laquelle faut-il valoriser au prix du kWh ?

#### Solution

Pour $N$ luminaires de puissance unitaire $p$, la puissance totale est $Np$. Les 30 appareils de 20,5 W absorbent 615 W, soit 0,615 kW. L’école ouvre 36 semaines de 5 jours, 10 h par jour.

$$t=36\times5\times10\ \mathrm{h}$$

On dispose donc de 1 800 h par an. Le produit d’une puissance en kW par une durée en heures donne l’énergie en kWh.

$$E_0=Npt$$

$$E_0=0{,}615\times1\,800\ \mathrm{kWh}$$

La consommation annuelle de référence est de 1 107 kWh. Pour une économie relative $r$ de 60 %, la part encore consommée est de 40 %.

$$E_{\text{gérée}}=(1-r)E_0$$

$$\boxed{E_{\text{gérée}}=442{,}8\ \mathrm{kWh/an}}$$

La gestion évite la consommation de 664,2 kWh par an. Au prix $c$ de 0,20 €/kWh, l’économie annuelle vaut

$$\Delta C=c\,(E_0-E_{\text{gérée}})$$

$$\Delta C=0{,}20\times664{,}2\ \text{euros/an}$$

$$\boxed{\Delta C=132{,}84\ \text{euros/an}}$$

> [!METHODE]
> Vérifier par différence de factures. La dépense annuelle passe de 221,40 € à 88,56 €. Leur différence redonne le montant économisé.

### Q1.17

> [!INDICATION]
> Reprendre les deux éléments de l’exigence d’éclairage du DT1. Associer à chacun une preuve tirée de la simulation ou des possibilités de commande du luminaire.

#### Solution

**Le projet répond à l’objectif d’éclairement au centre et permet une gestion automatique.** La troisième implantation à 41 LED fournit environ 350 lx dans la zone d’activité, ce qui permet d’assurer les 300 lx demandés.

La programmation horaire et la détection de présence évitent de laisser les lampes allumées dans une salle inoccupée. En présence des enfants, un capteur d’éclairement permet de réduire le flux artificiel lorsque les trois puits de lumière apportent davantage de lumière naturelle. L’interface DALI et la gradation du DT9 rendent cet ajustement possible.

L’efficacité de 107 lm/W et la longévité des LED limitent les dépenses d’usage et de remplacement. Les **60 % d’économie** relèvent de l’hypothèse de gestion. Le calcul de 132,84 € par an porte sur le lot théorique de 30 appareils. Le chiffrage du plan retenu nécessiterait de reprendre le calcul pour 41 appareils.

## Partie spécifique — Architecture et construction

## Partie A — Le dimensionnement des structures existantes sera-t-il suffisant pour accueillir une terrasse végétalisée ?

La toiture elle-même est supposée vérifiée. On suit ses charges jusqu’à la semelle S1 pour contrôler la pression moyenne sur le sol et la rigidité de la semelle.

### QA.1

> [!INDICATION]
> Sur la coupe du DTS1, suivre le trajet du poids du plancher bas jusqu’au premier élément qui le porte.

#### Solution

Le sol supporte directement la dalle flottante du rez-de-chaussée sur terre-plein. Son poids ne transite donc pas par P1. **On exclut le plancher bas de la descente de charges sur S1.** La toiture transmet une partie de son poids à P1 par la poutre.

### QA.2

> [!INDICATION]
> Sur le plan de la salle de jeux, repérer les porteurs voisins de P1 dans les quatre directions. Quelle fraction de chaque portée doit-on attribuer à P1 ?

#### Solution

**Rappel de cours.** Dans le partage géométrique demandé, la surface d’influence d’un porteur s’arrête à mi-portée du porteur suivant. Les deux distances de part et d’autre de l’axe peuvent différer.

Sur le DRS1, on reporte les demi-portées suivantes à partir de l’axe de P1.

| Direction sur le plan | Portée en m | Distance de P1 au bord du rectangle en m |  
|---|---:|---:|  
| Gauche | 5,15 | 2,575 |  
| Droite | 5,22 | 2,610 |  
| Haut | 7,01 | 3,505 |  
| Bas | 7,15 | 3,575 |

Par les quatre repères, on trace en rouge les parallèles aux porteurs qui délimitent le rectangle. On hachure l’intérieur et on inscrit les cotes **5,185 m à l’horizontale** et **7,08 m à la verticale**. La surface est le produit des deux dimensions.

$$S_{\mathrm{influence}}=\frac{5{,}15+5{,}22}{2}\times\frac{7{,}01+7{,}15}{2}\ \mathrm{m^2}$$

$$S_{\mathrm{influence}}=36{,}7098\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{influence}}\approx36{,}71\ \mathrm{m^2}}$$

> [!PIEGE]
> Le DRS3 fixe ensuite la largeur à 5,19 m. Conserver 5,185 m pour le calcul sur le plan permet de comprendre le léger écart entre les deux documents.

### QA.3

> [!INDICATION]
> Associer la zone de la carte à la bonne ligne d’altitude, puis utiliser l’angle du toit avec l’horizontale pour choisir le coefficient de forme.

#### Solution

Le DTS4 situe Mons-en-Barœul en **zone A1**. À 30 m, on est dans la tranche inférieure à 200 m. La charge caractéristique de neige au sol $S_k$ vaut 0,45 kN/m².

La toiture-terrasse se trouve dans la plage de 0 à 30°. Son coefficient de forme $\mu$ vaut 0,8. L’exposition $C_e$ et le coefficient thermique $C_t$ valent chacun 1.

$$S=S_k\,\mu\,C_e\,C_t$$

$$S=0{,}45\times0{,}8\times1\times1\ \mathrm{kN/m^2}$$

$$\boxed{S=0{,}36\ \mathrm{kN/m^2}}$$

C’est la charge de neige sur un mètre carré de toiture. La multiplication par la surface portée interviendra dans la descente de charges.

### QA.4

> [!INDICATION]
> Le symbole de cotation du poteau désigne-t-il son rayon ou son diamètre ? Vérifier ensuite l’unité du poids volumique.

#### Solution

La section de P1 est un disque. Le diamètre de 35 cm correspond à un rayon de 0,175 m. Le DTS1 donne une hauteur de 2,60 m pour le poteau. Le volume est le produit de l’aire du disque par la hauteur.

$$V=\pi\left(\frac{D}{2}\right)^2H$$

$$V=\pi\times0{,}175^2\times2{,}60\ \mathrm{m^3}$$

$$\boxed{V\approx0{,}250\ \mathrm{m^3}}$$

Le poids volumique du béton armé est de 25 kN/m³. En le notant $\gamma$, on obtient

$$P=\gamma V$$

$$\boxed{P\approx6{,}25\ \mathrm{kN}}$$

> [!PIEGE]
> Le produit de kN/m³ par des m³ donne directement des kN. Le poids volumique tient déjà compte de la pesanteur.

### QA.5

> [!INDICATION]
> Lire l’unité de chaque donnée du DRS3 avant de choisir les dimensions à multiplier. Repérer la partie de la poutre qui est déjà comptée dans la dalle.

> [!INDICATION]
> Dans l’expression de l’ELU, le sujet écrit « Q ou S ». Former les deux combinaisons possibles avant de choisir la charge à retenir.

#### Solution

**Rappel de cours.** Une charge permanente $G$ reste présente, par exemple le poids du béton. L’entretien crée une charge d’exploitation $Q$ et la neige crée une charge climatique. Dans la combinaison à l’état limite ultime (ELU), les coefficients de pondération s’appliquent aux forces en kN.

On suit les dimensions du DRS3. Pour les éléments répartis sur toute la zone d’influence, la surface de calcul est

$$S_{\mathrm{DRS3}}=7{,}08\times5{,}19\ \mathrm{m^2}$$

On obtient 36,7452 m². Une charge surfacique $q$ donne un poids $qS_{\mathrm{DRS3}}$. Ainsi, pour la couche drainante, 0,10 kN/m² sur cette aire donne environ 3,67 kN.

Pour une charge volumique, on multiplie aussi par l’épaisseur. La terre représente ainsi environ 3,675 m³ à 21 kN/m³. La dalle inclut déjà le béton de la poutre sur les 20 cm de son épaisseur. On ajoute uniquement la retombée de 20 cm sous la dalle.

| Élément du DRS3 | Charge unitaire | Dimensions prises en compte en m | Poids en kN |  
|---|---:|---:|---:|  
| Terre végétale | 21 kN/m³ | 7,08 × 5,19 × 0,10 | 77,16 |  
| Couche filtrante et drainante | 0,10 kN/m² | 7,08 × 5,19 | 3,67 |  
| Étanchéité multicouche | 0,12 kN/m² | 7,08 × 5,19 | 4,41 |  
| Dalle en béton armé | 25 kN/m³ | 7,08 × 5,19 × 0,20 | 183,73 |  
| Retombée de poutre | 25 kN/m³ | 5,19 × 0,35 × 0,20 | 9,08 |  
| Poteau P1 | 25 kN/m³ | Diamètre 0,35 et hauteur 2,60 | 6,25 |  
| Semelle S1 | 25 kN/m³ | 1,20 × 1,20 × 0,40 | 14,40 |  
| **Total permanent** | | | **298,70** |  
| Entretien de la terrasse | 1,00 kN/m² | 7,08 × 5,19 | **36,74** |  
| Neige | 0,36 kN/m² | 7,08 × 5,19 | **13,23** |

Le total $G$ vaut 298,70 kN en additionnant les sept poids affichés. Pour retrouver la convention du DRS3, on reporte la charge d’entretien de 36,74 kN, tronquée au centième. La neige sur la surface portée représente 13,23 kN. Dans les formules suivantes, $S$ désigne cette force totale.

**Avec la charge d’entretien**, on trouve

$$P_{u,Q}=1{,}35G+1{,}50Q$$

$$P_{u,Q}=(1{,}35\times298{,}70+1{,}50\times36{,}74)\ \mathrm{kN}$$

$$P_{u,Q}\approx458{,}36\ \mathrm{kN}$$

**Avec la neige**, on obtient

$$P_{u,S}=1{,}35G+1{,}50S$$

$$P_{u,S}=(1{,}35\times298{,}70+1{,}50\times13{,}23)\ \mathrm{kN}$$

$$P_{u,S}\approx423{,}09\ \mathrm{kN}$$

Le coefficient appliqué aux deux actions variables est le même. L’entretien, plus lourd que la neige, donne le cas défavorable.

$$\boxed{P_u\approx458{,}36\ \mathrm{kN}}$$

> [!METHODE]
> Un arrondi usuel de 36,7452 à 36,75 kN conduit à 458,37 kN avec le même total permanent. Comparer les arrondis des différentes lignes avant de rechercher une erreur dans les dimensions.

### QA.6

> [!INDICATION]
> Relire l’hypothèse introduite juste avant la question. Dans les unités choisies par l’énoncé, quelle force répartie sur 1 m² donne une pression de 1 MPa ?

#### Solution

Le sujet impose désormais **450 kN**, soit 0,45 MN. Un mégapascal équivaut à un méganewton par mètre carré.

Pour une résultante verticale centrée, le modèle du sujet répartit l’effort sur la surface d’assise $S_f$. La condition est

$$\frac{P_u}{S_f}\leq \sigma_{\mathrm{sol}}$$

Augmenter la surface diminue la pression. La plus petite surface acceptable correspond donc à l’égalité avec la contrainte admissible.

$$S_{\min}=\frac{P_u}{\sigma_{\mathrm{sol}}}$$

$$S_{\min}=\frac{0{,}45}{0{,}40}\ \mathrm{m^2}$$

$$\boxed{S_{\min}=1{,}125\ \mathrm{m^2}}$$

### QA.7

> [!INDICATION]
> Passer de l’aire au côté d’un carré. Pour appliquer le DTS5, identifier ce que représentent les dimensions avec et sans prime.

> [!INDICATION]
> Une semelle plus large déborde davantage du poteau. Refaire le contrôle de rigidité avec la largeur de la semelle réellement construite.

#### Solution

**Semelle minimale.** Les dimensions $b'$ et $c'$ d’une semelle carrée ont la même valeur $a$. Sa surface vaut $a^2$. Il vient

$$a_{\min}=\sqrt{S_{\min}}$$

$$a_{\min}\approx1{,}06066\ \mathrm{m}$$

Le DTS5 impose la plus contraignante des deux directions pour la hauteur utile.

$$d\geq\max\left(\frac{b'-b}{4},\frac{c'-c}{4}\right)$$

Ici, le diamètre du poteau donne 0,35 m dans chaque direction. Les deux termes sont égaux. On ajoute ensuite 6 cm pour passer de la hauteur utile à la hauteur totale.

$$d_{\min}=\frac{a_{\min}-0{,}35\ \mathrm{m}}{4}$$

$$d_{\min}\approx0{,}1777\ \mathrm{m}$$

$$h_{\min}=d_{\min}+0{,}06\ \mathrm{m}$$

$$h_{\min}\approx0{,}2377\ \mathrm{m}$$

Un côté de 1,06 m donnerait seulement 1,1236 m². On arrondit donc le côté au centimètre supérieur. À 1,07 m de côté, la hauteur requise vaut 0,24 m. **Les dimensions minimales au centimètre sont 1,07 m × 1,07 m × 0,24 m.**

**Vérification de S1.** Le DTS1 donne une semelle carrée de 1,20 m de côté et de 0,40 m de haut. Son aire de 1,44 m² dépasse le minimum. On contrôle la pression obtenue.

$$\sigma=\frac{P_u}{a^2}$$

$$\sigma=\frac{0{,}45}{1{,}20^2}\ \mathrm{MPa}$$

La pression de 0,3125 MPa est inférieure aux 0,4 MPa admissibles. Pour cette largeur, la hauteur nécessaire est

$$h_{\mathrm{requis}}=\left(\frac{1{,}20-0{,}35}{4}+0{,}06\right)\mathrm{m}$$

$$h_{\mathrm{requis}}=0{,}2725\ \mathrm{m}$$

La hauteur disponible de 0,40 m est suffisante. **La semelle S1 satisfait les deux vérifications demandées.** La vérification des porteurs intermédiaires est hors du périmètre de l’étude.

## Partie B — Comment améliorer les ambiances acoustiques ?

La classe 3 est étudiée vide, à 1 000 Hz. Il s’agit de limiter la persistance du son dans la classe. Le dossier fixe une durée de réverbération comprise entre 0,8 et 1,2 s.

### QB.1

> [!INDICATION]
> Déplier mentalement les quatre murs en une bande dont la longueur est le périmètre de la classe. Isoler les surfaces dont le revêtement diffère du plâtre peint.

#### Solution

La pièce mesure 8 m de long, 7 m de large et 2,40 m de haut. En notant ces dimensions $L$, $\ell$ et $H$, on obtient la surface verticale brute.

$$S_{\mathrm{verticale}}=2(L+\ell)H$$

$$S_{\mathrm{verticale}}=72\ \mathrm{m^2}$$

Les deux portes de 2,05 m sur 1 m occupent 4,10 m². Les fenêtres comprennent un vitrage carré de 1 m de côté et deux vitrages de 1 m sur 1,75 m. Leur surface cumulée est de 4,50 m². On retire ces ouvertures des murs peints.

$$S_{\mathrm{murs}}=S_{\mathrm{verticale}}-S_{\mathrm{portes}}-S_{\text{fenêtres}}$$

$$S_{\mathrm{murs}}=(72-4{,}10-4{,}50)\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{murs}}=63{,}40\ \mathrm{m^2}}$$

La surface au sol et celle du plafond valent chacune 56 m². Avec les murs peints, leur somme atteint 175,40 m². Pour la **surface totale de toutes les parois**, on réintègre les portes et les vitrages, qui absorbent aussi une partie du son.

$$S_{\mathrm{totale}}=2L\ell+S_{\mathrm{verticale}}$$

$$\boxed{S_{\mathrm{totale}}=184\ \mathrm{m^2}}$$

> [!METHODE]
> Contrôler la somme des surfaces du tableau par l’aire des six faces de la pièce. La présence de plusieurs matériaux change la répartition de ces surfaces, mais leur somme reste la même.

### QB.2

> [!INDICATION]
> Pour chaque paroi du DRS2, chercher dans le DTS6 le coefficient du matériau exposé au son. Que représente le produit de ce coefficient par la surface ?

> [!INDICATION]
> Pour appliquer la formule de Sabine, identifier au numérateur le volume de la pièce et au dénominateur l’aire pondérée. Garder les produits non arrondis jusqu’à la fin.

#### Solution

**Rappel de cours.** Le coefficient d’absorption $\alpha_i$ est la fraction de l’énergie sonore incidente absorbée par un matériau à la fréquence étudiée. Une valeur proche de zéro traduit une faible absorption. L’aire équivalente d’absorption est l’aire d’une surface parfaitement absorbante qui produirait la même absorption.

$$A=\sum_i\alpha_i S_i$$

Pour les portes, par exemple, 4,10 m² de bois de coefficient 0,09 contribuent pour 0,369 m². Il n’y a ni occupants ni mobilier à ajouter. On obtient le DRS2 suivant.

| Paroi | Revêtement | Surface en m² | Coefficient $\alpha_i$ à 1 000 Hz | $\alpha_i S_i$ en m² |  
|---|---|---:|---:|---:|  
| Plafond | Plâtre peint | 56,00 | 0,03 | 1,680 |  
| Sol | Carrelage | 56,00 | 0,03 | 1,680 |  
| Portes | Bois | 4,10 | 0,09 | 0,369 |  
| Fenêtres | Vitrage courant | 4,50 | 0,12 | 0,540 |  
| Murs hors baies | Plâtre peint | 63,40 | 0,03 | 1,902 |  
| **Total** | | **184,00** | | **6,171** |

L’aire d’absorption vaut **6,17 m²** au centième. Le grand écart entre l’aire géométrique et l’aire d’absorption s’explique par les faibles coefficients du plâtre peint et du carrelage.

Le volume est le produit des trois dimensions intérieures.

$$V=L\ell H$$

$$V=134{,}40\ \mathrm{m^3}$$

La formule de Sabine du DTS6, avec le volume en m³ et l’aire en m², donne une durée en secondes.

$$T_r=0{,}16\,\frac{V}{A}$$

$$T_r=0{,}16\times\frac{134{,}40}{6{,}171}\ \mathrm{s}$$

$$\boxed{T_r\approx3{,}48\ \mathrm{s}}$$

La durée dépasse le maximum de 1,2 s. **La classe est trop réverbérante.** Les réflexions prolongent les sons et peuvent gêner la compréhension des syllabes successives. Pour raccourcir cette durée à volume constant, il faut augmenter l’absorption.

### QB.3

> [!INDICATION]
> Choisir sur le DTS7 la courbe graduée propre à la classe 3. Partir du niveau au moment où la source s’arrête et déterminer le niveau à atteindre pour une baisse de 60 dB.

> [!INDICATION]
> Relever les deux abscisses correspondantes. Le chronomètre de la réverbération démarre-t-il à l’origine du graphique ?

#### Solution

**Lecture de la simulation.** La source s’arrête à environ 0,2 s. À cet instant, le niveau sonore est voisin de 80 dB. La diminution demandée de 60 dB amène le niveau à 20 dB. La courbe atteint cette valeur vers 1,1 s.

$$T_r=t_{20\,\mathrm{dB}}-t_{80\,\mathrm{dB}}$$

$$T_r\approx(1{,}1-0{,}2)\ \mathrm{s}$$

$$\boxed{T_r\approx0{,}9\ \mathrm{s}}$$

**La correction est conforme à 1 000 Hz.** Les 0,9 s lus sur la courbe se situent entre les deux bornes de 0,8 et 1,2 s.

**Vérification par le calcul.** La moitié des 56 m² de plafond, soit 28 m², passe d’un coefficient de 0,03 à 0,66. Il faut retirer la contribution du plâtre recouvert avant d’ajouter celle du faux plafond.

$$A'=A+\frac{S_{\mathrm{plafond}}}{2}\bigl(\alpha_{\mathrm{dalles}}-\alpha_{\text{plâtre}}\bigr)$$

$$A'=\bigl(6{,}171+28\times(0{,}66-0{,}03)\bigr)\ \mathrm{m^2}$$

On trouve une aire de 23,811 m². À volume inchangé, la formule de Sabine donne

$$T'_r=0{,}16\times\frac{134{,}4}{23{,}811}\ \mathrm{s}$$

La valeur de 0,903 s confirme la lecture graphique à la précision du tracé.

## Bilan

| Étude | Résultat à savoir justifier | Contrôle à refaire sur un autre sujet |  
|---|---|---|  
| Thermique | Le scénario 2 satisfait tous les critères. Le mur atteint 7,62 m²·K/W. | Vérifier à la fois le gain sur l’état initial et la limite de référence. |  
| Éclairage | Le minimum théorique est de 30 appareils. Le plan retenu en compte 41. | Contrôler l’éclairement entre les sources puis séparer puissance, énergie et coût. |  
| Fondations | S1 offre 1,44 m² et 0,40 m de hauteur. | Suivre le trajet de chaque charge et vérifier la rigidité pour la largeur réelle. |  
| Acoustique | La réverbération passe de 3,48 s à environ 0,9 s. | Compter chaque surface une fois et mesurer la durée entre deux niveaux distants de 60 dB. |

Pour s’entraîner, refaire sans aide les calculs de résistances en série, d’énergie consommée, de charges transmises et d’absorption. Terminer chaque étude par une phrase précisant la valeur obtenue, le seuil et la zone ou l’élément concerné.
