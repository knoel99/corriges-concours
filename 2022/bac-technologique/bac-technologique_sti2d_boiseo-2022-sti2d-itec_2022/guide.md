# Bac technologique STI2D — Boiséo 2022 STI2D ITEC 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5e6a2cbba955ff98fd01ee0da2207db9136da134#diff-0bcbf8ef631b6bc4796574e2c7e418e2fab0caa2e63e1551020bdf2104e14ba3) |

## Présentation du sujet

Le complexe aquatique Boiséo, à La Broque, doit offrir un accès de proximité à l’apprentissage de la natation tout en maîtrisant son fonctionnement et sa consommation d’énergie. L’épreuve du 12 mai 2022 dure quatre heures. La partie commune compte pour 12 points et la partie spécifique ITEC pour 8 points.

Les parties communes 1 et 2 portent sur les besoins des usagers, les exigences d’un établissement recevant du public et le cheminement des personnes à mobilité réduite. La partie 3 applique la résistance des matériaux à un poteau d’auvent. La partie 4 mobilise l’adressage IPv4 et la logique combinatoire pour les tourniquets. Le jour de l’épreuve, on choisit une seule de ces deux parties. Les parties 5 et 6, obligatoires comme les parties 1 et 2, étudient le solaire thermique, la commande des sources d’énergie et la mise en chauffe de l’eau.

Les trois parties ITEC sont obligatoires. Elles suivent un même appareil, le soulève-personne mobile, de l’entrée dans l’eau à l’extraction de son socle, puis au choix de la section et du matériau du bras. Elles demandent des constructions à l’échelle, des lectures de courbes, des bilans de puissance et une vérification en flexion.

Prévoir environ 2 h 30 pour la partie commune et 1 h 30 pour la partie spécifique. Les calculs de stationnement, de récupération solaire et de chauffage sont assez courts. Les constructions sur le DRS1 et la comparaison des courbes de confort prennent davantage de temps. Reprendre les valeurs imposées dans chaque question, puis garder quelques minutes pour vérifier les branches des algorigrammes, les unités et les documents réponses à rendre.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Un diagramme d’exigences relie un besoin principal à des exigences plus précises. Les identifiants hiérarchiques permettent de remonter d’un critère, comme la capacité maximale, à l’exigence qu’il détaille. Sur un graphique de santé publique, le choix de la courbe et de son unité précède l’interprétation des pics.

### Q1.1

> [!INDICATION]
> Identifiez dans la légende la courbe des noyades totales. Repérez ses maxima et associez-les aux annotations du graphique.

> [!INDICATION]
> Regardez aussi ce que représente la bande grisée. Que se passe-t-il au cours de cet intervalle ?

#### Solution

Sur la courbe des noyades accidentelles totales du DT1, les deux premiers week-ends de juillet présentent des pics d’environ 66 et 50 noyades par jour. Le troisième week-end de juillet et les deuxième et troisième week-ends d’août présentent aussi des pics signalés, de l’ordre de 27 par jour. **L’été 2018 a connu un épisode de canicule de la fin juillet au début août**, pendant lequel le nombre quotidien de noyades atteint environ 60.

> [!METHODE]
> Pour donner l’ordre de grandeur d’un pic, projetez son sommet sur l’axe vertical. Pour dater le pic, lisez séparément l’axe horizontal. Les repères hebdomadaires du DT1 sont les vendredis, tandis que les points représentent des valeurs quotidiennes.

### Q1.2

> [!INDICATION]
> Cherchez dans le DT2 le bloc qui décrit la communauté de communes. Le nombre demandé désigne un sous-ensemble de la population.

#### Solution

L’exigence 1.7.2 du DT2 indique **3 265 élèves** dans les 26 communes de la communauté de communes de la vallée de la Bruche.

### Q1.3

> [!INDICATION]
> Relevez la capacité dans le bloc « Affluence », puis cherchez l’intervalle qui la contient. Faites attention aux bornes du classement.

#### Solution

L’exigence « Affluence » du DT2 fixe la capacité à **700 personnes au maximum**. Comme la catégorie 3 couvre de 301 à 700 personnes, Boiséo est un **ERP de catégorie 3**.

### Q1.4

> [!INDICATION]
> Partez du bloc 1 et suivez les liens vers les exigences 1.1 à 1.8. Pour chacune, relevez le besoin qu’elle formule.

> [!INDICATION]
> Associez les exigences à leurs effets sur les usagers, sur l’activité de la vallée ou sur le milieu et les ressources.

#### Solution

| Catégorie | Exigences rattachées à « Bassin de vie » dans le DT2 |
| --- | --- |
| **Sociale** | **1.1 Nager santé**, avec l’apprentissage et la détente, **1.3 Accessibilité**, avec le parcours PMR et l’entrée dans l’eau, et **1.8 Gestion de la sécurité**, avec les dispositifs anti-incendie et anti-noyade. |
| **Économique** | **1.7 Développement économique**, qui vise à renforcer l’attractivité de la vallée et se décline notamment en exigences d’ouverture et de gestion de l’accès. |
| **Environnementale** | **1.2 Implanté local**, pour réduire les trajets en bus, **1.4 Enveloppe**, pour l’intégration paysagère, **1.5 Gestion de l’énergie** et **1.6 Respecter les normes sanitaires**, dont découlent les exigences sur la qualité de l’air et de l’eau. |

L’exigence « Enveloppe » comprend aussi la tenue de la structure aux aléas naturels. L’exigence sanitaire se rattache ici à l’environnement par la gestion de l’eau et de l’air, avec un effet direct sur la santé des usagers. Le classement suit la finalité dominante de chaque exigence du premier niveau.

### Q1.5

> [!INDICATION]
> Reliez les périodes de forte fréquentation aux occasions de se baigner. Retrouvez dans la mise en situation le public visé en priorité par le projet.

#### Solution

Les pics coïncident avec des périodes propices à une forte fréquentation des lieux de baignade, notamment les week-ends et la canicule. Une maîtrise insuffisante de la natation accroît la vulnérabilité en cas de difficulté dans l’eau. **Boiséo donne la priorité à l’apprentissage de la natation pour les scolaires** en leur offrant un équipement de proximité. Le projet prévoit aussi l’accessibilité des bassins et un dispositif anti-noyade.

> [!METHODE]
> Distinguez l’observation et son explication. Le graphique situe les périodes de risque élevé. Le contexte du sujet permet ensuite de relier ce risque à une forte exposition à la baignade et de justifier la prévention par l’apprentissage.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Le parcours s’étudie du parking jusqu’aux bassins. À l’échelle $1/n$, une longueur réelle vaut $n$ fois la longueur mesurée sur le plan. La pente est le rapport de la dénivelée à la distance horizontale, exprimé en pourcentage.

### Q2.1

> [!INDICATION]
> Observez l’extrait du stationnement au bas du DT3. Distinguez ce qui identifie chaque emplacement de ce qui signale la zone depuis l’allée.

#### Solution

La signalisation **horizontale** est matérialisée par un **pictogramme de fauteuil roulant peint au sol** sur chaque place adaptée. La signalisation **verticale** est assurée par un **panneau d’interdiction d’arrêt et de stationnement** complété par un **panonceau portant le pictogramme du fauteuil roulant**.

### Q2.2

> [!INDICATION]
> Repérez les places prévues pour le public. Relevez dans le DT3 le taux minimal et la règle d’arrondi.

#### Solution

D’après le DT3, les places adaptées représentent au moins 2 % du nombre total de places de stationnement prévues pour le public. Le minimum s’obtient en arrondissant à l’entier supérieur.

$$
N_{\min}=\left\lceil 0{,}02 N_{\mathrm{public}}\right\rceil
$$

Pour les 120 places de véhicules légers, le produit $0{,}02\times120$ donne 2,4 avant arrondi. Même en incluant les 3 places de bus et les 8 emplacements pour motos, on obtient $0{,}02\times131=2{,}62$, soit le même minimum après arrondi.

$$
\boxed{N_{\min}=3}
$$

> [!METHODE]
> Pour un minimum réglementaire, utilisez l’entier supérieur dès que le calcul donne une partie décimale. Vérifiez que le quotient entre le nombre retenu et le nombre de places satisfait le minimum prescrit.

### Q2.3

> [!INDICATION]
> Mesurez sur le DT3 de bord à bord une seule place, dans les deux directions. Utilisez le plan à son format d’origine.

> [!INDICATION]
> Convertissez chaque mesure en dimension réelle à partir du dénominateur de l’échelle. Pensez à l’unité demandée.

#### Solution

Une place adaptée mesure environ **29 mm de long et 19,5 mm de large sur le plan** du DT3 à son format d’origine. À l’échelle 1:180, chaque dimension réelle est obtenue en multipliant la mesure sur le plan par 180.

$$
L_{\text{réelle}}=180L_{\mathrm{plan}}
$$

$$
\boxed{L_{\text{réelle}}\simeq 5{,}2\ \mathrm{m}}
$$

$$
\ell_{\text{réelle}}=180\ell_{\mathrm{plan}}
$$

$$
\boxed{\ell_{\text{réelle}}\simeq 3{,}5\ \mathrm{m}}
$$

Par exemple, en convertissant dès le départ la largeur sur le plan en mètres, on obtient $180\times 0{,}0195\ \mathrm{m}$, soit 3,51 m avant arrondi.

> [!PIEGE]
> Une impression redimensionnée change les longueurs mesurées à la règle. Utilisez le document à son format d’origine ou tenez compte du facteur de redimensionnement.

### Q2.4

> [!INDICATION]
> Comparez chaque dimension réelle au minimum qui lui correspond dans l’extrait de l’arrêté.

#### Solution

La longueur relevée est d’environ 5,2 m, pour un minimum de 5,00 m. La largeur est d’environ 3,5 m, pour un minimum de 3,30 m. **Les dimensions des places adaptées respectent les deux minima de l’arrêté cité au DT3.**

### Q2.5

> [!INDICATION]
> Repérez sur le plan les cotes altimétriques et la longueur de la zone 3. Faites la différence des deux altitudes.

> [!INDICATION]
> Lisez les altitudes de part et d’autre de la zone 4, puis cherchez au DT3 le rôle de ce type de zone entre deux plans inclinés.

#### Solution

La zone 3 remonte de **325,18 m à 325,62 m sur 9,16 m**. La pente en pourcentage s’obtient en rapportant la dénivelée à la distance horizontale.

$$
p=\frac{z_{\mathrm{haut}}-z_{\mathrm{bas}}}{L}
$$

$$
\boxed{p\simeq 4{,}8\,\%}
$$

Cette pente respecte le seuil général de 5 %. Aux deux extrémités de la zone 4, l’altitude est de 325,62 m. **La zone 4 est le palier de repos horizontal** en haut de la zone 3 et en bas de la zone 5. Le DT3 impose un palier à chaque extrémité d’un plan incliné et au moins tous les 10 m lorsque la pente atteint 4 %.

La dénivelée de 0,44 m représente environ 4,8 m par 100 m horizontaux. Sur le plan, les zones 2 et 4 forment les paliers bas et haut de la zone 3.

### Q2.6

> [!INDICATION]
> Relevez la cote sur la figure du pédiluve. Exprimez le trajet nécessaire à deux rotations à partir du diamètre de la roue.

#### Solution

Le pédiluve a une longueur de **4,29 m**. En roulement sans glissement, deux tours de roue correspondent à deux circonférences.

$$
L_{2\ \mathrm{tours}}=2\pi D
$$

$$
L_{2\ \mathrm{tours}}\simeq 3{,}83\ \mathrm{m}
$$

Avec un diamètre de 0,610 m, les 4,29 m disponibles permettent environ 2,24 tours. **Le pédiluve est assez long pour assurer deux tours de roue.**

> [!METHODE]
> En roulement sans glissement, la distance parcourue sur le sol par tour est le périmètre extérieur de la roue. Convertissez le diamètre et la longueur du trajet dans la même unité avant de calculer le nombre de tours.

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

*Option de la partie commune.*

On transforme une charge répartie sur le toit en force exercée sur le poteau. En compression axiale, la valeur absolue de la contrainte moyenne est le quotient de l’effort normal par l’aire de la section. Le rapport entre limite élastique et contrainte mesure la réserve vis-à-vis de ce critère.

### Q3.1

> [!INDICATION]
> Suivez le trajet des efforts dus au poids de l’auvent et à la neige jusqu’au sol. Situez le poteau dans ce trajet.

#### Solution

Le poteau **soutient l’auvent** qui abrite l’entrée et transmet à son appui les charges verticales reprises sur les 34,76 m² de toiture qui lui sont attribués.

### Q3.2

> [!INDICATION]
> Sur le modèle du DT4, observez la direction, la ligne d’action et le sens des efforts aux deux extrémités du poteau.

#### Solution

Les efforts modélisés au DT4 sont axiaux et dirigés vers l’intérieur du poteau à ses deux extrémités. Le poteau travaille en **compression**.

### Q3.3

> [!INDICATION]
> Les deux charges fournies sont par mètre carré. Calculez les deux résultantes sur la surface reprise par le poteau.

> [!INDICATION]
> Employez ensuite la combinaison de charges avec, pour chaque action, le coefficient indiqué au DT4.

#### Solution

Sur la surface reprise par le poteau, les charges surfaciques donnent les actions suivantes.

$$
G=gS
$$

$$
\boxed{G\simeq 9{,}73\ \mathrm{kN}}
$$

$$
S_n=s_nS
$$

$$
\boxed{S_n\simeq 15{,}64\ \mathrm{kN}}
$$

La combinaison pondérée par les coefficients du DT4 fournit la force de calcul.

$$
F=1{,}35G+1{,}5S_n
$$

$$
\boxed{F\simeq 36{,}6\ \mathrm{kN}}
$$

Le contrôle des unités donne des kilonewtons quand une charge exprimée en kilonewtons par mètre carré est multipliée par une aire en mètres carrés. Les coefficients 1,35 et 1,5 sont sans unité.

### Q3.4

> [!INDICATION]
> Pour obtenir des MPa, utilisez la force en newtons et l’aire en millimètres carrés. Comparez la contrainte obtenue à la limite élastique par un quotient.

#### Solution

Avec $F=37\,000\ \mathrm{N}$ et une section $A=2\,703\ \mathrm{mm^2}$, la valeur absolue de la contrainte normale vaut

$$
|\sigma|=\frac{F}{A}
$$

$$
\boxed{|\sigma|\simeq 13{,}7\ \mathrm{MPa}}
$$

Pour l’acier S235, le coefficient de sécurité vis-à-vis de la limite élastique vaut

$$
c_s=\frac{R_e}{|\sigma|}
$$

$$
\boxed{c_s\simeq 17{,}2}
$$

La contrainte reste très inférieure à 235 MPa. **Le tube est correctement dimensionné au regard du critère de résistance élastique en compression axiale.**

> [!PIEGE]
> Le tube est creux. L’aire de métal est la différence des aires des deux disques définis par les diamètres extérieur et intérieur. Le diamètre intérieur se déduit en retranchant deux fois l’épaisseur au diamètre extérieur.

## Partie 4 — Comment contrôler l’accès à la piscine Boiséo ?

*Option de la partie commune.*

Le masque IPv4 distingue la partie réseau de la partie hôte. Pour la logique combinatoire, le point correspond à ET, le signe plus à OU et la barre au-dessus d’une variable à NON. La table de vérité et le schéma de portes traduisent la même équation.

### Q4.1

> [!INDICATION]
> À l’aide du masque et des trois adresses déjà inscrites, repérez la partie commune à toutes les adresses. Consultez les adresses déjà prises avant de choisir la partie hôte.

#### Solution

Le DR1 impose le réseau **200.128.10.0/24**. Le routeur, le serveur et le poste caisse 2 emploient déjà les adresses terminées par 1, 2 et 20. On peut proposer les cinq adresses suivantes, avec le masque 255.255.255.0 dans chaque case.

| Équipement | Adresse IPv4 proposée |
| --- | --- |
| Poste gestion 1 | 200.128.10.10 |
| Poste gestion bassin-piscine | 200.128.10.11 |
| Poste caisse 1 | 200.128.10.19 |
| Tourniquet 1 | 200.128.10.30 |
| Tourniquet 2 | 200.128.10.31 |

Le masque fixe les trois premiers octets de l’adresse de chaque hôte. Le dernier octet peut prendre une valeur de 1 à 254, à condition qu’elle soit encore libre dans ce sous-réseau. D’autres séries de cinq adresses satisfont ces règles.

### Q4.2

> [!INDICATION]
> Comptez les bits réservés à l’hôte par le masque, puis retirez les adresses du réseau et de diffusion.

> [!INDICATION]
> Comptez tous les équipements qui ont une adresse sur le schéma, y compris ceux qui assurent le routage ou fournissent un service.

#### Solution

Le dernier octet fournit $2^8$ possibilités. Après réservation de l’adresse du réseau (dernier octet 0) et de l’adresse de diffusion (255), 254 adresses sont attribuables. Le schéma comporte huit équipements adressés, routeur et serveur compris.

$$
\boxed{N_{\mathrm{ajout}}=2^8-2-8}
$$

**246 clients supplémentaires** peuvent être ajoutés.

### Q4.3

> [!INDICATION]
> Calculez d’abord les deux produits logiques, puis leur OU. Lisez attentivement la barre de complémentation dans le DR1.

#### Solution

L’acquittement est complémenté dans l’équation du DR1.

$$
\mathrm{ALARME}=\big((\mathrm{SD}\cdot\mathrm{SED})+(\mathrm{ED}\cdot\mathrm{SSD})\big)\cdot\overline{\mathrm{AA}}
$$

| SD | SED | ED | SSD | AA | ALARME |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 1 | 0 | **1** |
| 0 | 0 | 0 | 0 | 1 | **0** |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 |

Pour la ligne où une sortie est demandée et où le sens d’entrée est détecté, le premier produit logique vaut 1. Avec $AA=0$, le signal complémenté autorise le déclenchement. Pour la ligne qui reprend la même situation avec $AA=1$, l’inverseur bloque la dernière porte ET.

### Q4.4

> [!INDICATION]
> Construisez le logigramme de l’intérieur des parenthèses vers l’extérieur. Traitez séparément le signal d’acquittement avant la dernière porte.

#### Solution

Les deux portes ET d’entrée détectent chacune une demande suivie d’une rotation dans le sens opposé. La porte OU réunit ces défauts. Un dernier ET autorise l’alarme tant que le défaut reste à acquitter.

```text
SD  ─┐
     [&]──┐
SED ─┘    │
          [≥1]──┐
ED  ─┐    │     [&]── ALARME
     [&]──┘     │
SSD ─┘          │
AA ──[1]◺───────┘
```

Sur le schéma à rendre, l’inverseur NON est le bloc marqué « 1 » muni du symbole de complémentation en sortie.

> [!METHODE]
> Décomposez l’équation en signaux intermédiaires. Pour contrôler le schéma, essayez un passage dans le mauvais sens, puis changez seulement l’état de l’acquittement. Vous devez retrouver les deux lignes correspondantes de la table.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine Boiséo et gérer le chauffage des bassins ?

Une énergie reçue par unité de surface et par jour se multiplie par la surface de captage pour donner une énergie par jour. Le rendement relie l’énergie reçue à celle que les panneaux transmettent sous forme de chaleur. L’algorigramme traduit ensuite une comparaison de températures en commande.

### Q5.1

> [!INDICATION]
> Identifiez sur le DT5 les deux zones exploitables et leurs dimensions. La terrasse dessinée de biais conserve sa forme propre.

#### Solution

Les surfaces exploitables indiquées au DT5 sont deux rectangles. Chacune a pour aire le produit de ses deux dimensions.

$$
S_t=L_1\ell_1+L_2\ell_2
$$

$$
S_t=(23{,}79\times10{,}48+15{,}07\times8{,}25)\ \mathrm{m^2}
$$

$$
\boxed{S_t\simeq 374\ \mathrm{m^2}}
$$

Les produits par terrasse donnent environ 249,32 m² et 124,33 m² avant l’arrondi de leur somme. La rotation du deuxième rectangle sur le plan laisse son aire inchangée.

### Q5.2

> [!INDICATION]
> Cherchez l’intersection de la colonne de rayonnement horizontal quotidien et de la ligne qui résume l’année.

#### Solution

La case de la ligne « Annuel » dans la colonne « Rayonnement solaire quotidien – horizontal » du DT6 donne

$$
\boxed{I_{\mathrm{moy}}=3{,}05\ \mathrm{kW\cdot h\cdot m^{-2}\cdot jour^{-1}}}
$$

> [!PIEGE]
> Le tableau comporte une ligne pour chaque mois et une ligne « Annuel ». L’unité de cette colonne reste l’énergie par mètre carré et par jour, y compris pour la moyenne annuelle.

### Q5.3

> [!INDICATION]
> Remplacez dans l’expression les grandeurs par celles imposées dans la question. Vérifiez que le mètre carré disparaît de l’unité finale.

#### Solution

Avec les valeurs imposées à cette question, $I=3\ \mathrm{kW\cdot h\cdot m^{-2}\cdot jour^{-1}}$ et $S_t=350\ \mathrm{m^2}$, on obtient l’énergie théorique suivante.

$$
W_{\mathrm{tq}}=IS_t
$$

$$
\boxed{W_{\mathrm{tq}}=1\,050\ \mathrm{kW\cdot h\cdot jour^{-1}}}
$$

### Q5.4

> [!INDICATION]
> Écrivez le rapport qui définit le rendement, puis isolez l’énergie utile. Transformez le pourcentage en nombre décimal.

#### Solution

Le rendement thermique vaut $\eta=0{,}80$. Avec la base de $1\,000\ \mathrm{kW\cdot h\cdot jour^{-1}}$ fixée à cette question, l’énergie utile récupérée est

$$
W_{\mathrm{psth}}=\eta W_{\mathrm{tq}}
$$

$$
\boxed{W_{\mathrm{psth}}=800\ \mathrm{kW\cdot h\cdot jour^{-1}}}
$$

> [!METHODE]
> Repérez les valeurs de reprise avant chaque calcul. En Q5.3, les valeurs sont choisies pour calculer une énergie théorique. En Q5.4, la base imposée est celle à laquelle appliquer le rendement.

### Q5.5

> [!INDICATION]
> Traduisez la condition sur l’écart de température en une comparaison directe de $T_{\mathrm{cps}}$ à un seuil dépendant de $T_b$.

> [!INDICATION]
> Dans le losange du DR2, la comparaison est stricte. Vérifiez dans quelle branche tombe l’égalité.

#### Solution

Après la lecture des deux températures, le losange du DR2 demande si $T_{\mathrm{cps}}$ dépasse $T_b+50\ ^\circ\mathrm{C}$.

| Case du DR2 | Contenu à inscrire |
| --- | --- |
| Seuil comparé à $T_{\mathrm{cps}}$ | **$T_b+50\ ^\circ\mathrm{C}$** |
| Branche **OUI** | **ChPC = « ARRÊT »** |
| Branche **NON** | **ChPC = « MARCHE »** |

À 50 °C d’écart exactement, la pompe est en marche. Les deux branches rebouclent vers la lecture des températures. L’apport solaire reste utilisé dans les deux cas.

Le passage du texte au losange consiste à transformer $T_{\mathrm{cps}}-T_b>50\ ^\circ\mathrm{C}$ en $T_{\mathrm{cps}}>T_b+50\ ^\circ\mathrm{C}$. Cette écriture conserve le sens et le caractère strict de l’inégalité.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

Les puissances de sources simultanées s’additionnent. Pour chauffer une masse d’eau, il faut multiplier sa masse, sa capacité thermique massique et l’élévation de température. La durée s’obtient en divisant l’énergie par la puissance disponible, avec des unités compatibles.

### Q6.1

> [!INDICATION]
> Relevez les trois formes d’énergie de la branche énergie du DT2. Pour chacune, demandez-vous à quel stade a lieu la première conversion.

#### Solution

Les trois sources repérées dans le DT2 sont les suivantes.

| Source | Énergie primaire ou secondaire | Caractère renouvelable |
| --- | --- | --- |
| **Rayonnement solaire** | Primaire | Renouvelable |
| **Gaz naturel** | Primaire | Non renouvelable, d’origine fossile |
| **Électricité** | Secondaire, issue d’une conversion | Dépend des sources de production. Le DT2 ne précise pas leur origine. |

> [!METHODE]
> Posez deux questions indépendantes. La source est-elle disponible directement dans la nature ? À quelle vitesse se renouvelle-t-elle à l’échelle humaine ? Pour une énergie obtenue par conversion, le caractère renouvelable de la production dépend de son origine.

### Q6.2

> [!INDICATION]
> Comparez l’origine des sources et ce que change leur utilisation pour la consommation du complexe. Tenez compte de leur disponibilité.

#### Solution

Le **solaire thermique** est à utiliser en priorité lorsque l’ensoleillement le permet. Le rayonnement solaire est renouvelable et disponible sur la toiture. La chaleur récupérée réduit le recours à la chaudière à gaz et la consommation d’électricité des pompes à chaleur.

### Q6.3

> [!INDICATION]
> Repérez les puissances des trois systèmes. Identifiez laquelle correspond à plusieurs appareils déjà regroupés.

#### Solution

Les puissances thermiques disponibles s’ajoutent lors du fonctionnement simultané.

$$
P_{\max}=P_{\mathrm{sol}}+P_{\mathrm{PAC}}+P_{\mathrm{gaz,max}}
$$

$$
\boxed{P_{\max}=820\ \mathrm{kW}}
$$

Les 75 kW correspondent à la puissance totale des trois pompes à chaleur.

### Q6.4

> [!INDICATION]
> Écrivez le bilan des puissances pour couvrir le besoin nominal. Évaluez ensuite ce que la chaudière peut encore fournir avant d’atteindre sa puissance maximale.

#### Solution

Avec 45 kW fournis par les panneaux et 75 kW par les PAC, la chaudière fournit le complément au besoin de 300 kW. Sa marge est la différence entre sa puissance maximale et la puissance appelée.

$$
P_{\mathrm{ch}}=P_{\mathrm{besoin}}-P_{\mathrm{sol}}-P_{\mathrm{PAC}}
$$

$$
\boxed{P_{\mathrm{ch}}=180\ \mathrm{kW}}
$$

$$
P_{\mathrm{marge}}=P_{\mathrm{gaz,max}}-P_{\mathrm{ch}}
$$

$$
\boxed{P_{\mathrm{marge}}=520\ \mathrm{kW}}
$$

Les deux sources prioritaires contribuent pour 120 kW dans ce bilan. Si leur production varie, le même bilan s’applique avec les puissances qu’elles fournissent effectivement. Le DR2 donne, pour Q5.5, une règle de commande qui réserve le gaz à la mise en chauffe initiale.

### Q6.5

> [!INDICATION]
> Convertissez le volume d’eau en masse. La relation donnée par l’énoncé fait intervenir la différence entre les deux températures.

> [!INDICATION]
> Pour la conversion finale, cherchez le nombre de joules délivrés en une heure par une puissance de 1 kW.

#### Solution

Le volume de 660 m³ représente une masse d’eau de 660 000 kg. L’élévation de température de 12 à 28 °C vaut 16 °C.

$$
W_{\mathrm{th}}=mC_p\Delta\theta
$$

$$
\boxed{W_{\mathrm{th}}\simeq 4{,}42\times10^{10}\ \mathrm{J}}
$$

Comme 1 kW·h correspond à $3{,}6\times10^6\ \mathrm{J}$, le calcul donne 12 276 kW·h avant arrondi.

$$
\boxed{W_{\mathrm{th}}\simeq 1{,}23\times10^4\ \mathrm{kW\cdot h}}
$$

Le produit à effectuer en joules est $660\,000\times 4\,185\times 16$. L’eau stocke cette énergie sous forme thermique. Le résultat est indépendant de la puissance des appareils qui la délivrent.

### Q6.6

> [!INDICATION]
> Reprenez l’énergie en kW·h et la puissance disponible imposée dans la question. Demandez-vous comment la durée varie quand cette puissance augmente.

#### Solution

Avec une puissance thermique disponible de 500 kW supposée constante et en négligeant les pertes, la durée de mise en chauffe est

$$
t=\frac{W_{\mathrm{th}}}{P}
$$

$$
\boxed{t\simeq 24{,}6\ \mathrm{h}}
$$

Une chaudière de 700 kW donne une **réserve de puissance pour accélérer la mise en température initiale** et couvrir des besoins thermiques élevés.

> [!PIEGE]
> Si vous partez d’une énergie en joules, employez une puissance en watts pour obtenir la durée en secondes. Avec des kW·h et des kW, le quotient donne directement des heures.

## Partie A — Comment garantir un transport confortable et en toute sécurité de la PMR ?

Le vérin fait pivoter le bras et ses deux points repérés décrivent des arcs concentriques. Pour la loi de commande trapézoïdale, la pente de la courbe vitesse-temps donne l’accélération de la tige et l’aire sous la courbe donne son déplacement. Le confort s’évalue aussi sur une grandeur distincte, l’accélération du centre de gravité de la personne.

### QA.1

> [!INDICATION]
> Dans le DTS1, repérez l’exigence sur la position de la PMR. Vérifiez que les deux cotes du DRS1 partent des surfaces de référence indiquées.

#### Solution

L’exigence « Position de la PMR » du DTS1 prescrit **650 mm au minimum**. Reporter cette valeur dans les deux cases de hauteur du DRS1, au-dessus du sol en position haute et au-dessus du fond du bassin en position immergée.

### QA.2

> [!INDICATION]
> Repérez la liaison entre le bras et le mât. Cherchez ce qui reste constant dans la distance de chaque point du bras à cette liaison.

#### Solution

Le bras (2) a un mouvement de **rotation autour du pivot B** par rapport au mât fixe (1), autour de l’axe perpendiculaire au plan de la figure. Sur le DRS1, inscrire $T_{C\in 2/1}$ près du **grand arc de cercle** de centre B et de rayon $BC$, et $T_{A\in 2/1}$ près du **petit arc de cercle** de centre B et de rayon $BA$.

Dans une rotation du bras autour de B, chaque point garde sa distance à B. C est plus éloigné du pivot que A, d’où le repérage des deux arcs sur le document réponse.

### QA.3

> [!INDICATION]
> Le point $C_1$ respecte deux distances. L’une vient de la longueur du bras entre B et C et l’autre de la longueur du harnais.

#### Solution

Tracer un arc de centre $G_1$ et de rayon $CG$ pour conserver la longueur du harnais. **$C_1$ est l’intersection de cet arc avec la trajectoire de C**, du côté du bassin au-dessus de $G_1$. Relier $C_1$ à $G_1$.

### QA.4

> [!INDICATION]
> Conservez l’alignement et l’ordre des points du bras autour du pivot sur le DRS1. Repérez l’intersection du côté de la tige.

> [!INDICATION]
> Mesurez le vérin entre ses axes d’attache dans les deux positions. Convertissez les deux longueurs, puis prenez leur différence.

#### Solution

Prolonger la droite $(C_1B)$ au-delà de B jusqu’à la trajectoire de A, du côté du vérin. Cette intersection est $A_1$. Tracer le segment $[A_1C_1]$.

À l’échelle 1:18, les mesures sur le DRS1 sont d’environ 49,5 mm pour $DA$ et 63,5 mm pour $DA_1$. En multipliant les deux mesures par 18, on obtient environ **0,89 m** et **1,14 m**. La course utile est la variation de la distance entre les deux points d’attache du vérin.

$$
C_{\mathrm{utilisation}}=DA_1-DA
$$

$$
\boxed{C_{\mathrm{utilisation}}\simeq 0{,}25\ \mathrm{m}}
$$

On peut aussi reporter sur le petit cercle l’angle décrit par $[BC]$ entre les deux positions. A et C appartiennent au même solide et tournent du même angle dans le même sens. Les mesures se font entre les centres des pivots.

### QA.5

> [!INDICATION]
> Repérez les exigences intitulées « Durée » et « Confort » dans le DTS1. Reportez chaque valeur avec son unité.

#### Solution

Le DTS1 fixe la **durée maximale d’entrée dans l’eau à 5 s** et la **valeur maximale de l’accélération de balancement à 0,8 m·s⁻²**.

### QA.6

> [!INDICATION]
> Sur DTS2, lisez l’instant auquel la vitesse redevient nulle pour chacun des trois tests. Sur DTS3, comparez les plus grands écarts à zéro avec le seuil de confort.

> [!INDICATION]
> Sur la courbe retenue, repérez le début et la fin de la rampe de vitesse. Utilisez l’augmentation de vitesse pendant ce seul intervalle.

#### Solution

Le DTS2 donne la durée totale jusqu’au retour de la vitesse à zéro. Sur le DTS3, on relève le plus grand écart de l’accélération horizontale de la PMR par rapport à zéro. **La vérification du balancement se limite aux 4,6 s représentées**, y compris pour les tests 2 et 3 qui durent plus longtemps.

| Critère du DRS2 | Test 1 | Test 2 | Test 3 |
| --- | --- | --- | --- |
| Durée au plus égale à 5 s | **Validé**, 4,5 s | **Validé**, 5 s | **Non validé**, 6 s |
| Balancement au plus égal à 0,8 m·s⁻² | **Non validé**, environ 1,1 m·s⁻² | **Validé**, environ 0,7 m·s⁻² | **Validé**, environ 0,35 m·s⁻² |

Le **test 2** est le seul à valider les deux critères à partir des courbes fournies. Sa phase d’accélération dure **1,0 s** et se termine à 0,033 m·s⁻¹.

$$
a_{\mathrm{tige}}=\frac{v_{\mathrm{palier}}-v_{\text{départ}}}{\Delta t}
$$

$$
\boxed{a_{\mathrm{tige}}=0{,}033\ \mathrm{m\cdot s^{-2}}}
$$

La phase descendante, de 4 à 5 s, donne une pente négative et correspond à une décélération de la tige. Pour le tableau de confort, les accélérations des deux signes comptent, car le balancement peut s’exercer des deux côtés.

> [!METHODE]
> Identifiez le point auquel se rapporte chaque courbe avant de comparer des accélérations. La pente du DTS2 concerne la tige et la courbe du DTS3 concerne le centre de gravité de la personne.

### QA.7

> [!INDICATION]
> Rapprochez le débattement du DRS1 et la commande du test choisi. Pour vérifier quel déplacement couvre le test, exploitez l’aire sous le trapèze.

#### Solution

La construction donne une **course utile d’environ 250 mm**, compatible en amplitude avec la course nominale de 650 mm relevée en QB.1. La consigne du test 2 atteint une **vitesse de palier de 33 mm·s⁻¹** et une **accélération initiale de la tige de 0,033 m·s⁻²**.

L’aire sous la courbe de vitesse de ce test correspond à $0{,}033(3+0{,}5+0{,}5)\ \mathrm{m}$, soit **132 mm** de déplacement de tige. Le test 2 respecte la durée imposée et le seuil de balancement sur l’intervalle observé. Il ne couvre qu’une partie des 250 mm de course utile.

Sur les 5 s du test 2, la vitesse est au palier pendant 3 s et les deux rampes de 1 s valent ensemble 1 s à vitesse de palier. Pour parcourir 250 mm au plafond de 33 mm·s⁻¹, il faudrait au minimum environ 7,6 s. Si les 5 s s’appliquent à tout le débattement, les exigences de durée et de vitesse sont donc incompatibles.

La vitesse de 33 mm·s⁻¹ est une **consigne de simulation**. Sur la plage de charge du DTS5, le vérin de 8 000 N retenu en QB.1 ne fournit qu’environ 5 à 7 mm·s⁻¹. Il ne peut donc pas suivre cette consigne dans les conditions indiquées.

## Partie B — Comment diagnostiquer l’efficience de la chaine de puissance de l’appareil ?

Le vérin transforme une puissance électrique en puissance mécanique de translation. Les abaques donnent le courant et la vitesse pour un modèle et une charge donnés. Le rendement global d’une chaîne en série est le produit des rendements de ses composants.

### QB.1

> [!INDICATION]
> Dans la référence du vérin, localisez les codes de tension, de charge et de course. Utilisez chaque code sur sa ligne du DTS4.

#### Solution

La référence EWELLIX MAX30-A 650 930 A25100-516 se lit à l’aide du DTS4. Le code de tension « 0 » donne **24 V en courant continu**, le code « A » donne une **charge nominale de 8 000 N** et le code « 650 930 » donne une **course totale de 650 mm**.

### QB.2

> [!INDICATION]
> Dans le premier groupe d’abaques, choisissez le facteur de sécurité, la courbe du modèle et la course en position pliée. L’extraction se fait lors de la sortie de la tige.

> [!INDICATION]
> Reportez la charge lue dans chacun des deux abaques inférieurs en gardant la courbe du même modèle. Vérifiez l’unité de vitesse.

#### Solution

Le facteur de sécurité est défini par $S=F/F_e$. Avec $S=2$ et une charge nominale de 8 000 N, on obtient

$$
\boxed{F_e=\frac{F}{S}=4\,000\ \mathrm{N}}
$$

L’abaque de poussée du DTS5 pour $S=2$ confirme cette valeur à 650 mm de course sur la courbe noire du modèle de 8 000 N. Cette valeur reportée sur les courbes noires de courant et de vitesse donne **$I\simeq 2{,}6\ \mathrm{A}$** et **$V\simeq 6{,}0\times10^{-3}\ \mathrm{m\cdot s^{-1}}$**.

Sur les abaques de vitesse et de courant, partez de $F_e$ sur l’axe horizontal. Montez jusqu’au trait noir et reportez la hauteur sur l’axe vertical. Les 6 mm·s⁻¹ lus deviennent 0,006 m·s⁻¹. Les valeurs et les rendements qui en découlent sont approximatifs, car ce sont des lectures graphiques.

### QB.3

> [!INDICATION]
> Identifiez la grandeur d’effort et la grandeur de flux de chaque côté du vérin. Pour la sortie mécanique, utilisez la vitesse en mètres par seconde.

#### Solution

La puissance électrique absorbée et la puissance mécanique utile en sortie du vérin s’écrivent

$$
P_{\mathrm{abs}}=UI
$$

$$
\boxed{P_{\mathrm{abs}}\simeq 62\ \mathrm{W}}
$$

$$
P_u=F_e V
$$

$$
\boxed{P_u\simeq 24\ \mathrm{W}}
$$

### QB.4

> [!INDICATION]
> Formez le quotient de sortie sur entrée pour le vérin. Suivez ensuite le trajet de la puissance au DTS6 en appliquant le rendement de chaque bloc.

#### Solution

Le rendement du vérin est le rapport de la puissance utile à la puissance absorbée. Les rendements en série du variateur, du vérin et du bras se multiplient.

$$
\eta_{\text{vérin}}=\frac{P_u}{P_{\mathrm{abs}}}
$$

$$
\boxed{\eta_{\text{vérin}}\simeq 38\ \%}
$$

$$
\eta_g=\eta_1\,\eta_{\text{vérin}}\,\eta_2
$$

$$
\boxed{\eta_g\simeq 24\ \%}
$$

Le DTS6 donne $\eta_1=0{,}82$ pour le variateur et $\eta_2=0{,}76$ pour le bras.

En gardant 62,4 W avant arrondi au dénominateur, le rendement du vérin vaut environ 0,385. Le produit par 0,82 et par 0,76 donne environ 0,240. Chaque facteur réduit la puissance disponible pour l’étage suivant.

### QB.5

> [!INDICATION]
> Pour une manœuvre de travail utile fixé, exprimez l’énergie à tirer de la batterie en fonction du rendement global. Identifiez l’étage où les pertes relatives sont les plus importantes.

#### Solution

À ce point de fonctionnement, environ **24 % de l’énergie prélevée à la batterie** parvient à la sortie utile de la chaîne. Le vérin est l’élément dont le rendement est le plus faible. Pour un même travail utile, ces pertes accroissent l’énergie à prélever et **réduisent le nombre de manœuvres possibles par charge**. Ce nombre dépend de l’énergie disponible à la batterie et de l’énergie consommée pendant un cycle complet.

À énergie utile fixée, l’énergie à fournir par la batterie s’écrit

$$
W_{\mathrm{batterie}}=\frac{W_{\mathrm{utile}}}{\eta_g}
$$

Au point étudié, il faut donc prélever environ 4,2 unités d’énergie à la batterie pour en fournir une à la sortie utile. Une estimation de l’autonomie sur des cycles complets demanderait la durée et la puissance absorbée de chaque phase.

## Partie C — Comment optimiser le rapport résistance/masse afin d’obtenir une durée de vie plus longue du système ?

La flexion donne les plus fortes contraintes normales aux fibres les plus éloignées de l’axe neutre. À aire égale, la disposition de la matière influe sur le module de section. La sélection du matériau combine ensuite un indice de rigidité et de masse, un seuil de limite élastique et la tenue au milieu humide.

### QC.1

> [!INDICATION]
> Comparez la part des défauts de structure aux autres catégories du DTS7, puis suivez leur évolution. Reliez ce constat au rôle mécanique du bras.

#### Solution

Le DTS7 attribue **47 % des problèmes signalés aux défauts de structure**, la catégorie la plus fréquente. Le nombre de signalements de cette catégorie varie d’une année à l’autre et atteint environ 22 en 2017. Le bras est un élément porteur qui transmet les efforts liés à la charge suspendue. **La fréquence des défauts de structure et le rôle du bras justifient d’en vérifier la résistance.**

### QC.2

> [!INDICATION]
> Lisez la grandeur portée en ordonnée. Cherchez l’endroit du diagramme où sa valeur s’écarte le plus de zéro.

#### Solution

Le bras est principalement sollicité en **flexion**. Sur le diagramme du DTS8, l’extrémum se trouve au point B, à l’abscisse 360 mm, avec un moment algébrique de $-1{,}762\times10^6\ \mathrm{N\cdot mm}$.

$$
\boxed{|M_f|_{\max}=1{,}762\times10^6\ \mathrm{N\cdot mm}}
$$

> [!METHODE]
> Le signe du moment indique un sens de flexion selon la convention du diagramme. Pour évaluer la contrainte normale maximale dans une section, utilisez l’amplitude du moment.

### QC.3

> [!INDICATION]
> Dans la formule de flexion, repérez les grandeurs liées à la section. Dans le DTS9, cherchez quelle colonne combine ces deux grandeurs.

#### Solution

La géométrie intervient par le moment quadratique $I_{Gz}$ et la distance $v=h/2$ à la fibre extrême. À moment fléchissant fixé, la contrainte maximale diminue lorsque $W_f=I_{Gz}/v$ augmente. Parmi les sections d’aire voisine de 685 mm² du DTS9, le **tube rectangulaire creux de 40 mm de large et 80 mm de haut** est le meilleur. Sa section a le plus grand module de flexion du DTS9, **13 963 mm³**. Ses dimensions intérieures de 34 mm sur 74 mm donnent une paroi de 3 mm.

Les cotes du tube donnent une aire de métal de $40\times80-34\times74=684\ \mathrm{mm^2}$. Les sections du tableau ont donc, à matériau fixé, des masses linéiques voisines. Une section creuse et haute place davantage de matière loin de l’axe neutre.

### QC.4

> [!INDICATION]
> À indice fixé, isolez $E$ en fonction de $\rho$. Déduisez comment $E$ évolue si la masse volumique double.

> [!INDICATION]
> Placez le point de référence demandé sur la grille logarithmique. Pour déterminer le côté à retenir, comparez deux points à même masse volumique.

#### Solution

Une ligne d’équi-performance vérifie $E=M^2\rho^2$. Sur le diagramme logarithmique DRS3, prendre le point de départ à 1 GPa au repère de masse volumique $10^3\ \mathrm{kg\cdot m^{-3}}$. Tracer la droite de pente 2, qui passe aussi par **4 GPa à $2\times10^3\ \mathrm{kg\cdot m^{-3}}$**. La région d’investigation se situe **au-dessus de la droite** car, à masse volumique fixée, un module d’Young plus élevé accroît $M$. Dans cette région, seuls les domaines en gris foncé du DRS3 représentent les candidats encore en lice. Ils appartiennent aux familles des **métaux et alliages** et des **composites**.

Pour tracer la droite sur le quadrillage du DRS3, on peut s’appuyer sur la relation suivante à partir du point de référence $(\rho_{\mathrm{ref}},E_{\mathrm{ref}})$.

$$
\frac{E}{E_{\mathrm{ref}}}=\left(\frac{\rho}{\rho_{\mathrm{ref}}}\right)^2
$$

À $5\times10^3\ \mathrm{kg\cdot m^{-3}}$, elle passe par 25 GPa. Sur cette grille logarithmique, l’exposant 2 donne une pente de 2.

### QC.5

> [!INDICATION]
> Utilisez la valeur absolue du moment et le module de la section choisie dans le DTS9.

> [!INDICATION]
> Isolez la limite élastique dans l’inégalité de résistance en conservant le coefficient de sécurité imposé.

#### Solution

Pour le tube rectangulaire, on utilise le module de section du DTS9 et la valeur absolue du moment maximal.

$$
\sigma_{\max}=\frac{|M_f|_{\max}}{W_f}
$$

$$
\boxed{\sigma_{\max}\simeq 126\ \mathrm{MPa}}
$$

Avec le coefficient de sécurité imposé de 3, la limite élastique minimale est

$$
R_{e,\min}=c_s\sigma_{\max}
$$

$$
\boxed{R_{e,\min}\simeq 379\ \mathrm{MPa}}
$$

Les N·mm du moment, divisés par les mm³ du module de section, donnent des N·mm⁻², unités équivalentes aux MPa. Le seuil fixé à 400 MPa dans la question suivante est légèrement supérieur au minimum calculé.

### QC.6

> [!INDICATION]
> Repérez le seuil sur l’axe des abscisses. Cherchez, parmi les domaines qui satisfont ce critère, ceux qui montent le plus haut sur le DRS4.

#### Solution

Tracer sur le DRS4 la **verticale à 400 MPa** et conserver la région située à sa droite, frontière comprise. Parmi les familles qui atteignent ce seuil, quatre figurent dans la zone supérieure du diagramme. Ce classement suit l’indice affiché en ordonnée sur le DRS4.

- **Aciers à teneur moyenne en carbone.**
- **Aciers à haute teneur en carbone.**
- **Aciers inoxydables.**
- **Aciers faiblement alliés.**

L’axe horizontal est logarithmique. La verticale à 400 MPa se place entre 200 et 500 MPa, plus près du repère 500 MPa. Une famille est candidate si son domaine atteint le demi-plan admissible. Au sein de cette famille, la nuance choisie devra y appartenir. Le DRS4 est libellé $E^2/\rho$ en ordonnée. La droite de QC.4 est construite avec l’indice $E^{1/2}/\rho$ fixé par l’énoncé.

### QC.7

> [!INDICATION]
> Conservez la forme retenue en flexion. Parmi les familles sélectionnées, tenez compte du milieu de fonctionnement et de la limite élastique à garantir.

#### Solution

Retenir **un tube rectangulaire creux de 40 × 80 mm, d’épaisseur 3 mm, en acier inoxydable**, dans une nuance dont la limite élastique atteint au moins 400 MPa. La section place une partie de la matière loin de l’axe neutre, ce qui améliore sa tenue en flexion à masse donnée. L’acier inoxydable répond à l’exigence de résistance à la corrosion en milieu humide.

## Bilan

Pour refaire ce type d’étude, partir des critères chiffrés et garder la trace du document qui fournit chacun.

- **Accessibilité et résistance.** Mesurer sur le plan à la bonne échelle, puis comparer chaque résultat réglementaire à son seuil. En résistance des matériaux, passer des charges réparties à un effort, puis de l’effort ou du moment à une contrainte.
- **Contrôle d’accès.** Pour un masque IPv4, repérer le préfixe et décompter les adresses hôtes utilisables. En logique, évaluer séparément chaque produit, le OU et l’acquittement pour passer de l’équation à la table, puis au schéma de portes.
- **Énergie et chauffage.** Distinguer puissance et énergie, vérifier les conversions entre joule et kW·h et appliquer le rendement au bon flux. Lire la condition et les branches de l’algorigramme, en examinant le cas d’égalité.
- **Mécanisme et puissance.** Utiliser d’abord la géométrie des pivots pour la course. Sur une courbe vitesse-temps, lire la pente pour l’accélération et l’aire pour le déplacement. Pour la chaîne de puissance, conserver le même point de fonctionnement dans les deux abaques avant de calculer les rendements.
- **Choix de matériau.** Maximiser le module de section à aire fixée pour réduire la contrainte. Sur un diagramme de sélection, appliquer d’abord le seuil imposé, puis comparer les candidats admis avec l’indice affiché et les contraintes de milieu.
