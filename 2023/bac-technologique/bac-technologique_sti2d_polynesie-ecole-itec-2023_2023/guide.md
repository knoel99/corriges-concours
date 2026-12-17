# Bac technologique STI2D — Polynésie, École ITEC 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3705e89c8546b651d48201eb89d6921cfecd0429#diff-1ca968e09513b0bbe230e4c0d73aa9d3a372740ff8a02c9e338a161af45829ea) |

## Présentation du sujet

L’épreuve de quatre heures porte sur l’école maternelle Charles-de-Gaulle à Mons-en-Barœul. La rénovation doit réduire la dépense énergétique et rendre le réfectoire accessible aux élèves à mobilité réduite. L’épreuve comporte 34 questions réparties en deux ensembles indépendants, à traiter tous les deux.

- **Partie commune (12 points, 2 h 30 indicatives)** — Les questions 1.1 à 1.9 portent sur la réglementation thermique, l’isolation des murs et la régulation du chauffage de la classe n° 1. Les questions 1.10 à 1.17 étudient l’éclairage de la salle de jeux, de son dimensionnement à l’économie d’énergie procurée par sa gestion.
- **Partie spécifique ITEC (8 points, 1 h 30 indicative)** — Les questions A.1 à A.6 vérifient l’adaptation du FlexStep à l’école. Les questions B.1 à B.11 étudient les effets d’une modification de la transmission sur la vitesse et le couple de l’actionneur.

Les calculs commencent souvent par une donnée à repérer dans un tableau ou sur une courbe. Les résistances du DR1, l’efficacité lumineuse et le rapport de réduction sont des applications directes. L’interprétation comparée des deux études thermiques et le choix d’une implantation d’éclairage demandent davantage de temps. Prévoir de reporter les réponses dans le DR1 et le DR2, qui sont à rendre avec la copie.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

**Rappel de cours.** La résistance thermique d’une couche de matériau augmente avec son épaisseur et diminue avec sa conductivité. Pour des couches successives traversées par le même flux, les résistances thermiques s’additionnent. À écart de température fixé, une paroi de plus grande résistance laisse passer moins de chaleur.

### Q1.1

> [!INDICATION]
> Chercher dans le DT1 un effet des travaux sur l’usage des ressources, un effet pour les élèves et un effet sur le budget de l’école.

#### Solution

- **Pilier environnemental** — L’isolation extérieure réduit les pertes à travers les murs. Pour un même confort thermique, l’école a besoin de moins d’énergie de chauffage.
- **Pilier sociétal** — Aménager l’accès au réfectoire permet aux élèves à mobilité réduite de participer à la vie de l’école et d’utiliser le service de restauration.
- **Pilier économique** — Le DT1 vise une baisse de 30 à 50 % de la facture énergétique. Atteindre cet objectif réduirait les dépenses de fonctionnement de l’établissement.

### Q1.2

> [!INDICATION]
> Suivre dans le DT2 la branche correspondant à la nature des travaux. Relever dans le DT1 les données nécessaires aux embranchements suivants.

#### Solution

Il s’agit d’une rénovation d’un bâtiment existant construit après 1948. Le DT1 indique une surface de plancher de 1 500 m² et un coût de travaux supérieur à 25 % de la valeur du bâtiment. Dans le DT2, la branche « existant » se poursuit donc par « après 1948 », puis par une surface supérieure à 1 000 m² et un coût supérieur à 25 % de la valeur du bâti. **C’est la réglementation thermique globale des bâtiments existants qui s’applique selon le dossier.**

### Q1.3

> [!INDICATION]
> Associer à chaque indicateur du DT3 une performance à contrôler. Pour la consommation, relever les deux comparaisons que le moteur de calcul doit valider.

> [!INDICATION]
> Dans chacun des tableaux du DT4, lire ensemble le résultat du projet, la référence et la colonne « Satisfaite ».

#### Solution

Le **besoin bioclimatique** $B_{\mathrm{bio}}$ concerne les besoins de chauffage, de rafraîchissement et d’éclairage artificiel liés à la conception du bâti. Le coefficient $U_{\text{bât}}$ donne une mesure de sa performance d’isolation. La **consommation d’énergie primaire** $C_{\mathrm{ep}}$ regroupe le chauffage, le refroidissement, la ventilation, l’éclairage, l’eau chaude sanitaire et les auxiliaires. Pour le projet, elle doit présenter une baisse d’au moins 30 % et rester sous la référence réglementaire du dossier. La **température opérative d’été** $T_{\mathrm{ic}}$ doit rester sous sa valeur de référence lors d’un jour chaud en période d’occupation. Il faut aussi satisfaire les performances minimales des composants, appelées garde-fous.

Pour l’état initial, le DT4 indique 253,69 kWh d’énergie primaire par m². Le seuil correspondant à la baisse de 30 % vaut environ 177,58 kWh d’énergie primaire par m². On compare également chaque scénario à sa propre référence.

| Scénario | Consommation du projet (kWh d’énergie primaire par m²) | Consommation de référence (même unité) | Conclusion du DT4 |
| --- | ---: | ---: | --- |
| 1 | 171,04 | 144,26 | Baisse de 32,58 % et référence dépassée |
| 2 | 99,43 | 133,47 | Baisse de 60,81 % et référence respectée |

Dans le scénario 2, $U_{\text{bât}}$ atteint 0,576 W·m⁻²·K⁻¹, sous le maximum de 0,934 W·m⁻²·K⁻¹. Le moteur de calcul valide aussi les garde-fous et la température opérative. **Le scénario 2 est retenu**. Il comprend l’isolation des murs et de la toiture, le remplacement des menuiseries, l’installation d’une VMC double flux et le remplacement des systèmes d’éclairage.

### Q1.4

> [!INDICATION]
> Associer à chaque couche à calculer son épaisseur et sa conductivité. Utiliser les épaisseurs en mètres.

#### Solution

Pour une couche homogène de résistance surfacique $R$, la relation à appliquer est la suivante.

$$R=\frac{e}{\lambda}$$

| Composant du DR1 | Épaisseur (m) | Conductivité (W·m⁻¹·K⁻¹) | Résistance (m²·K·W⁻¹) |
| --- | ---: | ---: | ---: |
| Béton plein armé | 0,20 | 2,3 | **0,087** |
| Polystyrène expansé | 0,05 | 0,05 | **1,00** |
| Panneau sandwich en mousse rigide | 0,14 | 0,022 | **6,36** |

En divisant l’épaisseur en mètres par la conductivité en watts par mètre-kelvin, on obtient bien des mètres carrés-kelvins par watt. Le panneau rapporté à l’extérieur fournit la plus grande part de la résistance de la paroi rénovée.

### Q1.5

> [!INDICATION]
> Repérer sur le DR1 les résistances superficielles et les couches que la note de bas de tableau exclut du calcul.

> [!INDICATION]
> Pour vérifier la conformité, croiser la ligne correspondant à la paroi et la colonne correspondant au type de travaux du DT5.

#### Solution

En série, on additionne les résistances du béton, du polystyrène et du panneau. On ajoute les échanges superficiels sur les deux faces, représentés par $R_i$ et $R_e$. Selon le DR1, la lame d’air et la vêture en brique sont écartées à cause de la non-étanchéité de cet ensemble à l’air.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{therm}}\approx7{,}62\,\mathrm{m^2\,K\,W^{-1}}}$$

Pour un mur en rénovation, le tableau du DT5 donne ici une résistance minimale de 2,3 m²·K·W⁻¹. La valeur calculée la dépasse. **Le critère de résistance thermique du mur rénové est satisfait.**

### Q1.6

> [!INDICATION]
> Sur le schéma du DR2, distinguer le générateur de température extérieure, la commande du chauffage et la mesure de température de la pièce.

> [!INDICATION]
> Prendre la salle et sa paroi comme système étudié. Se demander si chaque grandeur appartient au système ou décrit l’environnement auquel il est soumis.

#### Solution

- **A** va dans le cadre inférieur, où la température extérieure est imposée et reliée à l’élément représentant les déperditions à travers la paroi.
- **B** va dans le cadre supérieur gauche, avec le comparateur, la commande et le chauffage. La consigne de régulation allume le chauffage lorsque la température passe sous 18 °C et le coupe lorsqu’elle atteint 20 °C.
- **C** va dans le cadre à droite, où figurent la capacité thermique associée à l’air de la salle et la mesure de sa température. La température mesurée revient vers la commande du bloc B.

| Paramètre du DR2 | Type | Justification |
| --- | --- | --- |
| Conductivité thermique de la paroi | **Interne** | Propriété de la paroi modélisée |
| Épaisseur de la paroi | **Interne** | Paramètre géométrique de cette paroi |
| Variations de la température extérieure | **Externe** | Évolution imposée par l’environnement |
| Variations de la température intérieure | **Interne** | Réponse de la salle aux apports et aux pertes de chaleur |

> [!METHODE]
> Une température imposée de l’extérieur peut être produite par un bloc du schéma de simulation. La frontière physique du système permet d’identifier cette grandeur comme externe.

### Q1.7

> [!INDICATION]
> Comparer la pente de refroidissement entre deux impulsions. Compter ensuite les créneaux où la commande du chauffage est active.

> [!INDICATION]
> Dans le DT4, relever le poste qui correspond aux radiateurs et utiliser le scénario retenu. Comparer le périmètre des deux études.

#### Solution

Les simulations du DT6 couvrent la même évolution de température extérieure entre 6,5 et 14,5 °C pendant 12 h. La température de la classe reste entre environ 18 et 20 °C dans les deux cas. Après rénovation, la température baisse plus lentement lorsque le chauffage est coupé. Les intervalles entre deux déclenchements s’allongent.

Le nombre $n$ d’impulsions et leur durée moyenne $\tau$ de 305 s donnent la durée totale de fonctionnement.

$$t=n\tau$$

| État du bâtiment | Impulsions comptées sur le DT6 | Durée de fonctionnement estimée (s) |
| --- | ---: | ---: |
| Avant rénovation | 23 | 7 015 |
| Après rénovation | 5 | 1 525 |

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{23\times305}{5\times305}$$

$$\boxed{R_t=4{,}6}$$

Dans le scénario 2 du DT4, la colonne « Chauffage » indique 188,176 kWh d’énergie primaire par m² dans l’état initial et 53,841 pour le projet.

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx3{,}50}$$

À puissance installée inchangée et avec la commande tout ou rien du modèle, la durée reflète l’énergie délivrée par les radiateurs. Les rapports correspondent à une baisse d’environ 78 % de cette énergie dans la classe modélisée et de 71 % de l’énergie primaire de chauffage pour l’école dans le scénario 2. La simulation simplifie le bâtiment en prenant **le volume d’air d’une seule salle**, une paroi extérieure équivalente et une température extérieure imposée sur 12 h. Elle ne représente pas les échanges par les autres parois, la ventilation, les infiltrations ni les apports internes et solaires. L’étude réglementaire du scénario 2 couvre le bâtiment entier et prend en compte, entre autres, les menuiseries, la toiture et la VMC double flux.

> [!METHODE]
> Avant de rapprocher des rapports, identifier la grandeur et le périmètre de chaque étude. Une durée de marche permet d’estimer une énergie à puissance fixée. L’énergie primaire dépend également des conventions de l’étude et de la chaîne d’approvisionnement.

### Q1.8

> [!INDICATION]
> Vérifier d’abord la masse par mètre carré par rapport au DT1. Comparer ensuite le même indicateur environnemental pour la même unité fonctionnelle dans le DT7.

#### Solution

Le DT1 fixe à 10 kg·m⁻² la surcharge maximale. Le DT7 donne les valeurs suivantes.

| Panneau | Masse surfacique (kg·m⁻²) | Changement climatique (kg éq. CO₂ par unité fonctionnelle) | Conductivité (W·m⁻¹·K⁻¹) |
| --- | ---: | ---: | ---: |
| Laine de roche et parements acier | 19,5 | 47,7 | 0,043 |
| Mousse rigide et parements aluminium | 4,48 | 6,99 | 0,022 |

**Le panneau en mousse rigide et aluminium est le seul qui respecte le critère de masse.** L’unité fonctionnelle commune est 1 m² de paroi sur 50 ans. Pour cette unité, le panneau retenu a aussi le plus faible impact en matière de changement climatique. À épaisseur égale, sa conductivité plus faible donne une meilleure résistance thermique. Avec 14 cm de ce panneau, la résistance totale du mur atteint les 7,62 m²·K·W⁻¹ calculés à la Q1.5.

### Q1.9

> [!INDICATION]
> Rassembler la vérification du mur, le résultat de la simulation et le choix du matériau. Relier chacun à une exigence ou à un effet des travaux.

#### Solution

Le panneau en mousse rigide et aluminium **respecte le critère de surcharge du panneau et permet au mur de dépasser la résistance de rénovation exigée**. Sa faible conductivité réduit les pertes lorsque la température extérieure est inférieure à celle de la pièce. La régulation simulée maintient la plage de température avec moins de temps de chauffage, ce qui contribue à la maîtrise des dépenses à l’usage. Le choix du panneau réduit aussi l’impact climatique associé à l’isolation selon le DT7. L’ITE contribue ainsi à la rénovation énergétique. La conformité à l’échelle du bâtiment est obtenue dans le scénario 2, qui agit également sur la ventilation et l’éclairage.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

**Rappel de cours.** Un flux lumineux se mesure en lumens et un éclairement se mesure en lux. Un lux correspond à un lumen réparti sur un mètre carré. L’efficacité lumineuse mesure le flux obtenu par watt électrique absorbé. Pour calculer une énergie en kWh, on multiplie la puissance en kW par une durée en heures.

### Q1.10

> [!INDICATION]
> Lire sur le DT8 la valeur au départ, la pente des courbes et les zones entourées. Comparer les coûts cumulés après une même durée.

#### Solution

Le coût au départ correspond à l’achat. La pente du coût global traduit le coût d’usage, et les zones entourées signalent les rachats. Le graphe montre un achat initial de DEL plus cher et une hausse du coût d’usage plus lente. Des remplacements apparaissent pour l’halogène et la fluocompacte, tandis que la DEL d’origine dure au moins les dix années représentées.

À dix ans, le coût global lu sur le graphe est d’environ **20 € pour la DEL**, 25 € pour la fluocompacte et 78 € pour l’halogène. **La technologie DEL est pertinente pour sa durée d’usage et son coût cumulé sur la période étudiée.**

### Q1.11

> [!INDICATION]
> Relever dans le DT9 les lignes qui emploient les mêmes termes que l’énoncé. Vérifier quel angle entre dans le cosinus de la formule.

#### Solution

Le flux lumineux initial est de **2 200 lm**. La ligne « Angle d’ouverture du faisceau de lumière » indique **120°**. On emploie donc le demi-angle de 60° dans la relation de l’énoncé, avec une distance au plan d’activité de 2,8 m.

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2200\cos(60^\circ)}{2{,}8^2}\,\mathrm{lx}$$

$$\boxed{E\approx140\,\mathrm{lx}}$$

> [!PIEGE]
> La fiche comporte aussi un champ « Faisceau du luminaire » à 90°. Pour cette question, le libellé à faire correspondre est « Angle d’ouverture du faisceau de lumière ». Sur la calculatrice, sélectionner les degrés.

### Q1.12

> [!INDICATION]
> Isoler la surface dans la relation donnée et réutiliser l’éclairement avant arrondi.

#### Solution

Le flux du luminaire est réparti sur une surface équivalente $S$ dans le modèle de l’énoncé. On obtient la surface en divisant le flux par l’éclairement. En utilisant la relation de la question précédente, le flux se simplifie.

$$S=\frac{\Phi}{E}$$

$$S=\frac{d^2}{\cos(\alpha/2)}$$

$$S=\frac{2{,}8^2}{0{,}5}\,\mathrm{m^2}$$

$$\boxed{S\approx15{,}68\,\mathrm{m^2}}$$

### Q1.13

> [!INDICATION]
> Lire l’exigence chiffrée dans le DT1. Pour le quotient, placer au numérateur l’éclairement qu’il faut atteindre.

> [!INDICATION]
> Sur les cartes du DT10, examiner le niveau d’éclairement entre les points lumineux au centre de la salle. Retenir le premier agencement qui couvre la zone d’activité.

#### Solution

Un luminaire produit environ 140 lx selon le modèle de calcul. Le DT1 impose 300 lx sur les plans d’activité. **Le luminaire convient si le recouvrement des contributions de plusieurs appareils permet d’atteindre l’exigence.** Le facteur nécessaire vaut le rapport de l’éclairement demandé à celui d’un appareil.

$$F=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$F\approx\frac{300}{140{,}306}$$

$$\boxed{F\approx2{,}14}$$

| Implantation du DT10 | Luminaires | Lecture de l’éclairement de la zone centrale |
| --- | ---: | --- |
| 1 | 19 | Éclairement inférieur à 300 lx |
| 2 | 29 | Quelques zones atteignent 300 lx, avec des zones séparatrices autour de 240 lx |
| 3 | 41 | Zone centrale à environ 350 lx ou davantage |
| 4 | 54 | Éclairement au centre supérieur à celui de l’implantation 3 |

**L’implantation 3 est le meilleur choix parmi celles simulées pour le besoin annoncé.** Elle couvre la zone centrale d’activité au-dessus du seuil avec le plus petit nombre de luminaires parmi les implantations qui y parviennent. Le DT10 montre aussi des valeurs plus faibles en périphérie, où se trouve une partie des courbes à 280 lx.

### Q1.14

> [!INDICATION]
> Partir du nombre de surfaces éclairées nécessaires pour couvrir la salle, tenir compte du facteur imposé et réfléchir au sens de l’arrondi.

#### Solution

La salle fait 215 m² et la surface équivalente d’un luminaire vaut 15,68 m². Dans ce calcul théorique, le quotient des surfaces estime le nombre d’appareils pour éclairer l’ensemble. Le facteur d’insuffisance fixé à 2,15 corrige cet effectif pour atteindre l’éclairement visé.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}F$$

$$N_{\mathrm{th}}\approx2{,}15\times\frac{215}{15{,}68}$$

$$N_{\mathrm{th}}\approx29{,}48$$

On arrondit vers le haut afin de satisfaire un minimum. **Il faut au moins 30 luminaires dans cette estimation.** Les cartes du DT10 affinent l’étude en montrant comment le recouvrement et la géométrie de la pièce déterminent l’éclairement local.

### Q1.15

> [!INDICATION]
> Chercher le flux produit par watt dans les performances initiales du DT9. Pour un gain relatif, prendre comme référence l’équipement avant travaux.

#### Solution

Le luminaire à DEL a une efficacité annoncée de **107 lm·W⁻¹**. Le flux obtenu par watt augmente de 27 lm·W⁻¹ par rapport aux anciens tubes. Pour obtenir le pourcentage d’augmentation, on rapporte cet écart à l’efficacité initiale de 80 lm·W⁻¹.

$$g=\frac{\eta_{\mathrm{DEL}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

### Q1.16

> [!INDICATION]
> Calculer l’énergie annuelle de référence des 30 DEL en supposant qu’elles fonctionnent à leur puissance nominale pendant toute l’ouverture.

> [!INDICATION]
> Distinguer la part d’énergie économisée de celle qui reste consommée. Valoriser le nombre de kWh économisés au tarif fourni.

#### Solution

L’ouverture représente 5 journées de 10 h par semaine pendant 36 semaines. La durée d’ouverture est donc de 1 800 h par an. Le DT9 donne une puissance absorbée de 20,5 W par luminaire. Pour 30 luminaires, la puissance totale vaut 615 W, soit 0,615 kW. La consommation de référence des DEL pendant l’ouverture est la suivante.

$$E_{\text{réf}}=P_{\mathrm{tot}}t_{\mathrm{ouverture}}$$

$$E_{\text{réf}}=0{,}615\times1800\,\mathrm{kWh}$$

$$E_{\text{réf}}=1107\,\mathrm{kWh}$$

La gestion intelligente réduit cette consommation de 60 %. La part consommée est de 40 %.

$$E_{\text{gérée}}=0{,}40E_{\text{réf}}$$

$$\boxed{E_{\text{gérée}}=442{,}8\,\mathrm{kWh}}$$

L’énergie économisée s’élève à 664,2 kWh. Au tarif de 0,20 € par kWh, on trouve le gain suivant.

$$G=(E_{\text{réf}}-E_{\text{gérée}})p_{\mathrm{kWh}}$$

$$G=664{,}2\times0{,}20\,\text{euros}$$

$$\boxed{G=132{,}84\,\text{euros sur un an}}$$

### Q1.17

> [!INDICATION]
> Vérifier séparément la capacité à éclairer le plan d’activité et la possibilité de moduler l’éclairage en fonction des conditions d’usage.

#### Solution

Le DT1 demande 300 lx sur les plans d’activité et une gestion intelligente. Pour la zone centrale d’activité, les DEL satisfont l’exigence d’éclairement lorsqu’elles sont disposées selon l’implantation 3 du DT10. La fiche indique que les appareils sont graduables et équipés de l’interface de commande DALI. La commande peut limiter l’éclairage aux périodes d’occupation et moduler le flux lumineux en fonction de la lumière naturelle apportée par les trois puits de lumière. **La technologie et la gestion proposées répondent donc à l’exigence d’éclairage du DT1 dans les conditions étudiées.**

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment mettre en conformité un bâtiment pour accueillir les personnes à mobilité réduite ?

**Rappel de cours.** Une translation conserve l’orientation du solide. Elle est rectiligne quand les points du solide se déplacent suivant des droites parallèles. Sur un graphique de vitesse en fonction du temps, l’aire sous la courbe donne le déplacement lorsque le mouvement garde le même sens. Un palier de vitesse donne une aire rectangulaire.

### QA.1

> [!INDICATION]
> Chercher dans le DTS1 la fiche qui concerne le trajet du couloir à la salle à manger. Lire le niveau d’accessibilité pour le handicap moteur.

#### Solution

La fiche 35 du DTS1 situe l’accès du couloir à la salle à manger au **niveau 1 pour le handicap moteur**, ce qui signifie que cet accès est impraticable pour un élève qui reste dans son fauteuil. Elle préconise un ascenseur conforme aux dispositions de l’article 7.2 de l’arrêté du 8 décembre 2014 ou à la norme NF EN 81-70. Le projet remplit la fonction de franchissement par **un élévateur pour personne à mobilité réduite**, le FlexStep. L’élève de la classe n° 2 peut embarquer sur la plateforme, franchir le dénivelé en restant dans son fauteuil et sortir au niveau de la salle à manger. Le mode escalier conserve le passage usuel entre les niveaux et le système ne requiert pas de fosse.

### QA.2

> [!INDICATION]
> Les deux cotes de la figure 1 sont données par rapport au même niveau de référence. Calculer leur différence en valeur absolue et la convertir dans l’unité du DTS4.

#### Solution

Les altitudes indiquées sont 43,89 m NGF pour la salle à manger et 44,36 m NGF pour le couloir. Comme on cherche une hauteur à franchir, la différence est une valeur positive.

$$h=\lvert z_{\mathrm{couloir}}-z_{\mathrm{salle}}\rvert$$

$$h=\lvert44{,}36-43{,}89\rvert\,\mathrm{m}$$

$$\boxed{h=470\,\mathrm{mm}}$$

Le choix du modèle dépend de la plage « hauteur de palier à franchir » du DTS4. Les 470 mm se situent dans l’intervalle 360 à 550 mm. **Le FlexStep à trois marches est adapté.**

### QA.3

> [!INDICATION]
> Pour chaque ligne du DTS2, relever la grandeur à contrôler, son unité et le type de tolérance.

#### Solution

La vitesse maximale de déplacement doit rester au plus égale à la limite du DTS2.

$$\boxed{V_{\max}\leq15\,\mathrm{cm\,s^{-1}}}$$

À l’arrêt, l’écart vertical entre le plateau et le niveau du palier doit être au plus de 10 mm.

$$\boxed{\lvert z_{\text{arrêt}}-z_{\mathrm{palier}}\rvert\leq10\,\mathrm{mm}}$$

### QA.4

> [!INDICATION]
> Sur le DTS3, regarder si le plateau change d’orientation en montant. Sur le DTS5, observer le signe de la pente dans chacun des trois intervalles.

#### Solution

Le fauteuil repose sur la plateforme restée horizontale entre la position basse et la position haute. Les points de la plateforme se déplacent suivant des droites verticales. La montée est une **translation rectiligne verticale** par rapport au bâtiment.

| Phase lue sur le DTS5 | Évolution de la vitesse | Nature du mouvement |
| --- | --- | --- |
| 1, de 0 à 1,5 s | Augmente à peu près linéairement depuis zéro | Rectiligne accéléré, assimilé à une accélération constante |
| 2, de 1,5 à 9,0 s | Reste proche de la valeur maximale | Rectiligne quasi uniforme |
| 3, de 9,0 à 10,5 s | Diminue à peu près linéairement jusqu’à zéro | Rectiligne ralenti, assimilé à une décélération constante |

La pente de la courbe de vitesse représente l’accélération. Dans la phase 3, la plateforme poursuit sa montée pendant que sa vitesse positive diminue jusqu’à l’arrêt.

### QA.5

> [!INDICATION]
> Lire le niveau du palier et ses deux abscisses de début et de fin. En déduire la durée de chacune des deux premières phases.

> [!INDICATION]
> Utiliser la formule du départ au repos pour la phase 1. Pour la phase 2, calculer l’aire du rectangle sous le palier de vitesse.

#### Solution

La vitesse maximale sur le palier est **d’environ 5,25 cm·s⁻¹**. Le palier commence à 1,5 s et finit à 9,0 s. La valeur de 5,25 cm·s⁻¹ est cohérente avec une accélération de 3,5 cm·s⁻² pendant 1,5 s, à partir du repos.

**Phase 1.** On utilise l’accélération $a$ sur toute la phase depuis le départ au repos.

$$X_1=\tfrac{1}{2}at_1^2$$

$$X_1=\tfrac{1}{2}\times3{,}5\times1{,}5^2\,\mathrm{cm}$$

$$\boxed{X_1\approx3{,}94\,\mathrm{cm}}$$

**Phase 2.** La durée de déplacement à vitesse quasi constante est de 7,5 s.

$$X_2=V_{\max}(t_2-t_1)$$

$$X_2=5{,}25\times7{,}5\,\mathrm{cm}$$

$$\boxed{X_2\approx39{,}38\,\mathrm{cm}}$$

**Course totale.** L’énoncé fournit 3,94 cm pour la phase de freinage. On additionne les trois distances en gardant les valeurs intermédiaires avant arrondi.

$$X_T=X_1+X_2+X_3$$

$$X_T=(3{,}9375+39{,}375+3{,}94)\,\mathrm{cm}$$

$$\boxed{X_T\approx47{,}25\,\mathrm{cm}}$$

> [!PIEGE]
> L’abscisse de fin du palier est mesurée depuis le départ de la plateforme. La durée de la phase 2 s’obtient en retirant de cette abscisse celle du début du palier.

### QA.6

> [!INDICATION]
> Pour l’arrêt, comparer la course reconstruite à la hauteur déterminée sur le plan. Exprimer l’écart dans l’unité de la tolérance.

#### Solution

La vitesse maximale d’environ 5,25 cm·s⁻¹ reste en deçà de la limite de 15 cm·s⁻¹. Le palier devrait être atteint après 47,0 cm. La comparaison à la course calculée donne l’erreur d’arrêt estimée.

$$\Delta=\lvert X_T-h\rvert$$

$$\Delta\approx\lvert47{,}25-47{,}0\rvert\,\mathrm{cm}$$

$$\boxed{\Delta\approx2{,}5\,\mathrm{mm}}$$

**Les deux critères du DTS2 sont satisfaits pour l’essai étudié**. L’erreur d’arrêt estimée est inférieure à 10 mm et sa valeur dépend de la lecture du chronogramme.

## Partie B — Est-il possible d’améliorer les performances déjà attendues ?

**Rappel de cours.** Pour un réducteur, le rapport de transmission utilisé ici se calcule en divisant la fréquence de sortie par celle d’entrée. Le système vis–écrou transforme ensuite chaque tour de vis en une avance égale au pas donné. En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire. Le rendement d’une transmission relie la puissance de sortie à la puissance d’entrée.

### QB.1

> [!INDICATION]
> Identifier la valeur qui sert de référence au pourcentage et vérifier que les deux vitesses sont exprimées dans la même unité.

#### Solution

La vitesse annoncée pour la sortie de tige est de 5,25 cm·s⁻¹ dans le DTS4. La limite de référence est 15 cm·s⁻¹ selon le DTS2.

$$q=\frac{V_{\mathrm{constructeur}}}{V_{\mathrm{limite}}}$$

$$q=\frac{5{,}25}{15}$$

$$\boxed{q=35\,\%}$$

La vitesse annoncée représente 35 % de la vitesse limite. L’écart à la limite, rapporté à cette même limite, est de 65 %.

### QB.2

> [!INDICATION]
> Suivre la transmission du moteur à la vis, puis de l’écrou à la plateforme. Repérer à quel endroit on peut agir sur la rotation et à quel endroit on peut agir sur l’avance par tour.

#### Solution

Le moteur (1) entraîne le réducteur (2), qui met en rotation la vis (3). L’écrou (4) avance et déplace la tige (5) solidaire de la plateforme (6). Trois paramètres peuvent augmenter la vitesse d’ascension.

- **La fréquence de rotation du moteur (1)**, en choisissant une fréquence plus élevée.
- **Le rapport du réducteur (2)**, en augmentant le rapport de la fréquence de sortie sur celle d’entrée.
- **Le pas de l’ensemble vis (3)–écrou (4)**, en augmentant l’avance pour un tour de vis.

### QB.3

> [!INDICATION]
> Relier le rôle du réducteur à la vitesse de la vis et au couple disponible pour l’entraîner.

#### Solution

**Le réducteur adapte la vitesse de rotation et le couple du moteur à l’entraînement de la vis.** Il fait tourner la vis moins vite que le moteur. À puissance mécanique transmise comparable, la vitesse angulaire plus faible en sortie permet de disposer d’un couple plus élevé. Les pertes du réducteur diminuent la puissance transmise.

### QB.4

> [!INDICATION]
> Dans le rapport de réduction, prendre la vis comme sortie et le moteur comme entrée. Isoler la fréquence de rotation de la vis.

#### Solution

La sortie tourne à 35 % de la fréquence d’entrée. On applique le rapport à la fréquence moteur de 3 000 tr·min⁻¹.

$$N_3=R_2N_{\mathrm{mot}}$$

$$N_3=0{,}35\times3000\,\mathrm{tr\,min^{-1}}$$

$$\boxed{N_3=1050\,\mathrm{tr\,min^{-1}}}$$

### QB.5

> [!INDICATION]
> Multiplier le déplacement par tour par le nombre de tours par minute. Convertir ensuite les millimètres en centimètres et les minutes en secondes.

#### Solution

Un tour de la vis fait avancer l’écrou de 3 mm. L’écrou et la tige entraînent la plateforme en translation à la même vitesse d’avance.

$$V_6=N_3p$$

$$V_6=1050\times3\,\mathrm{mm\,min^{-1}}$$

$$V_6=3150\,\mathrm{mm\,min^{-1}}$$

On divise par 10 pour exprimer la distance en centimètres et par 60 pour exprimer la vitesse par seconde.

$$\boxed{V_6=5{,}25\,\mathrm{cm\,s^{-1}}}$$

### QB.6

> [!INDICATION]
> Rapprocher la vitesse calculée de la fiche constructeur, du plateau expérimental et de la limite fournie.

#### Solution

Le calcul donne **5,25 cm·s⁻¹**, la valeur annoncée pour la sortie de tige au DTS4. Le chronogramme expérimental du DTS5 montre un palier autour de cette même valeur, sous la limite de 15 cm·s⁻¹. La transmission étudiée est donc **validée du point de vue de la vitesse d’ascension** dans la configuration du constructeur.

### QB.7

> [!INDICATION]
> Combiner le rapport de réduction et la relation d’avance. Exprimer la vitesse limite dans les unités du pas et de la fréquence du moteur.

#### Solution

Le calcul conserve le moteur de 3 000 tr·min⁻¹ et le pas de 3 mm par tour. La vitesse cible de 15 cm·s⁻¹ correspond à 9 000 mm·min⁻¹. Comme la vitesse de la plateforme est le produit du pas et de la fréquence de la vis, on peut isoler le rapport de transmission nécessaire.

$$V_6=pR_2N_{\mathrm{mot}}$$

$$R_{2,\mathrm{lim}}=\frac{V_{\mathrm{limite}}}{pN_{\mathrm{mot}}}$$

$$R_{2,\mathrm{lim}}=\frac{9000}{3\times3000}$$

$$\boxed{R_{2,\mathrm{lim}}=1}$$

Ce rapport **1:1** signifie que la vis doit tourner à la même fréquence que le moteur pour atteindre la vitesse cible.

### QB.8

> [!INDICATION]
> Calculer le temps nécessaire pour parcourir la même distance de phase 2 à la vitesse limite. Soustraire ce temps à celui de la configuration actuelle.

#### Solution

La phase à vitesse quasi constante couvre 39,375 cm dans le calcul avant arrondi de la QA.5. Elle dure 7,50 s à 5,25 cm·s⁻¹. À la vitesse limite, on obtient la durée suivante pour la même distance.

$$t_{2,\mathrm{lim}}=\frac{X_2}{V_{\mathrm{limite}}}$$

$$t_{2,\mathrm{lim}}=\frac{39{,}375}{15}\,\mathrm{s}$$

$$t_{2,\mathrm{lim}}=2{,}625\,\mathrm{s}$$

$$\Delta t_2=t_{2,\mathrm{actuel}}-t_{2,\mathrm{lim}}$$

$$\boxed{\Delta t_2=4{,}875\,\mathrm{s}}$$

Le gain théorique est donc **d’environ 4,88 s**, soit **65 % de la durée initiale de la phase 2**. Le calcul compare le déplacement sur la seule course $X_2$ à vitesse constante.

### QB.9

> [!INDICATION]
> Convertir d’abord les tours par minute en radians par seconde. Relier ensuite le couple à la puissance mécanique et à la vitesse angulaire.

#### Solution

Un tour représente $2\pi$ radians. La fréquence du moteur, de 3 000 tr·min⁻¹, vaut 50 tours par seconde.

$$\omega_{\mathrm{mot}}=\frac{2\pi N_{\mathrm{mot}}}{60}$$

$$\omega_{\mathrm{mot}}=100\pi\,\mathrm{rad\,s^{-1}}$$

$$\boxed{\omega_{\mathrm{mot}}\approx314\,\mathrm{rad\,s^{-1}}}$$

Le rendement du moteur étant pris égal à 1, la puissance mécanique disponible à son arbre vaut 200 W. Pour un mouvement de rotation, $P=C\omega$. On en déduit le couple du moteur.

$$C_{\mathrm{mot}}=\frac{P_{\mathrm{mot}}}{\omega_{\mathrm{mot}}}$$

$$C_{\mathrm{mot}}=\frac{200}{100\pi}\,\mathrm{N\,m}$$

$$\boxed{C_{\mathrm{mot}}\approx0{,}637\,\mathrm{N\,m}}$$

### QB.10

> [!INDICATION]
> Écrire le bilan des puissances en entrée et en sortie du réducteur. Exprimer la vitesse angulaire de la vis à partir de celle du moteur et du rapport calculé en QB.7.

#### Solution

Le réducteur transmet 95 % de la puissance de rotation du moteur. Le rapport de vitesses angulaires est le même que le rapport de fréquences de rotation. Les deux relations à combiner sont les suivantes.

$$C_{\mathrm{vis}}\omega_3=\eta_2 C_{\mathrm{mot}}\omega_{\mathrm{mot}}$$

$$\omega_3=R_{2,\mathrm{lim}}\omega_{\mathrm{mot}}$$

On peut donc isoler le couple transmis à la vis.

$$C_{\mathrm{vis}}=\frac{\eta_2 C_{\mathrm{mot}}}{R_{2,\mathrm{lim}}}$$

$$C_{\mathrm{vis}}=\frac{0{,}95}{1}\times\frac{200}{100\pi}\,\mathrm{N\,m}$$

$$\boxed{C_{\mathrm{vis}}\approx0{,}605\,\mathrm{N\,m}}$$

> [!METHODE]
> Appliquer le rendement à la puissance transmise. Le passage de la puissance au couple fait ensuite intervenir le rapport des vitesses.

### QB.11

> [!INDICATION]
> Comparer le couple disponible au couple minimal exigé. Indiquer à quelle configuration s’applique la conclusion.

#### Solution

Le rapport 1:1 fournirait la vitesse cible dans le calcul cinématique. À ce rapport, le couple disponible à la vis est de 0,605 N·m, alors que l’énoncé exige un couple strictement supérieur à 1 N·m. **La modification du seul réducteur pour atteindre 15 cm·s⁻¹ est donc infaisable avec le moteur et le pas de vis retenus.** Dans ce modèle, à puissance moteur et à pas de vis fixés, le gain en vitesse se traduit par une baisse du couple disponible à la vis.

## Bilan

- **Isolation et régulation** — Additionner les résistances utiles de la paroi et vérifier le seuil de rénovation. Pour exploiter des impulsions de chauffage, compter les créneaux actifs, puis préciser ce que la durée représente à puissance constante.
- **Éclairage** — Relier flux, éclairement et surface en conservant les valeurs intermédiaires. Utiliser la carte Isolux pour vérifier le niveau atteint dans la zone utile. Pour une économie d’énergie, préciser la consommation de référence et la durée considérée.
- **Plateforme et transmission** — Déterminer une course à partir du chronogramme de vitesse, puis comparer l’arrêt au palier. Dans la chaîne moteur–réducteur–vis, calculer successivement la fréquence, la vitesse linéaire et le couple. La validation d’une modification exige que la vitesse et le couple soient compatibles avec le besoin au même point de fonctionnement.
