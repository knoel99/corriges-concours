# Bac technologique STI2D — Corrigé — Boiséo 2022 STI2D EE 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c80c23b71cb9775eefea0df715a0a7f09ae7bf34#diff-8d0dc5e24f1bd1466ee173d0ea7a9956547e3c8f69e032d6f8306f190950154b) |

## Présentation du sujet

À La Broque, dans le Bas-Rhin, la communauté de communes de la vallée de la Bruche (CCVB) veut faciliter l’apprentissage de la natation. Le centre Boiséo doit accueillir des publics variés, chauffer de grands volumes d’eau et éclairer un bassin en toute sécurité. Le sujet demande de tirer de chaque document technique une donnée ou une règle, puis de justifier une décision.

L’épreuve du 12 mai 2022 dure **4 h**. Les deux options figurent dans ce corrigé pour permettre de s’entraîner sur chacune.

- **Partie commune, 2 h 30 pour 12 points.** Les parties 1, 2, 5 et 6 mobilisent la lecture d’un diagramme d’exigences, les échelles, les pentes et les bilans d’énergie. Il faut aussi traiter **soit la partie 3**, sur la résistance du poteau, **soit la partie 4**, sur le réseau et la logique des tourniquets.
- **Partie spécifique, 1 h 30 pour 8 points.** Les parties A, B et C sont obligatoires. On étudie le solaire thermique, les performances des pompes à chaleur et l’éclairage immergé.

**Gestion du temps.** Parcourir d’abord le DT4 et le DR1 pour choisir l’option. Les relevés directs de Q1.2, Q1.3, Q5.2 et QB.3 sont rapides si l’on repère la bonne ligne. Réserver du temps aux justifications de Q2.5 et QC.4, puis vérifier les documents réponses à rendre. La difficulté principale est de suivre les changements d’hypothèses, en particulier de Q5.1 à Q5.4.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Le DT1 décrit les accidents à l’échelle nationale. Le DT2 précise ce que la collectivité attend du centre. Il faut passer de l’un à l’autre pour relier le risque observé à la réponse locale.

**Rappel de cours.** Un diagramme d’exigences SysML organise les besoins par niveaux. Chaque bloc porte un identifiant, un intitulé et un texte. Le texte donne souvent le critère chiffré qui permettra de vérifier l’exigence.

### Q1.1
> [!INDICATION]
> Repérer dans la légende la série qui compte tous les accidents. Utiliser les vendredis de l’axe horizontal pour situer les maxima.

> [!INDICATION]
> Examiner aussi la période grisée. L’un des pics les plus marqués n’est pas entouré sur la courbe.

#### Solution

Le tracé bleu donne les noyades accidentelles totales. La courbe rouge n’en compte que la fraction suivie d’un décès. Sur le tracé bleu, les pointes se concentrent **pendant les week-ends de juillet et d’août**.

- **En juillet**, les deux premiers week-ends et celui du 14 juillet se détachent.
- **En août**, on retrouve des pics le premier week-end, puis les deuxième et troisième week-ends, de part et d’autre du 15 août.

Le premier pic de juillet dépasse 60 noyades en une journée. Le pic du début août en atteint environ 60. La zone grisée signale la particularité de l’été 2018, **un épisode de canicule de fin juillet à début août**.

### Q1.2
> [!INDICATION]
> Dans le DT2, chercher le bloc portant le nom de la collectivité. Identifier la sous-population concernée par l’apprentissage scolaire.

#### Solution

Le bloc 1.7.2 décrit les 26 communes de la CCVB. Sur 21 338 habitants, il recense **3 265 scolaires**. Cet effectif mesure le public potentiel des séances organisées avec les écoles et les collèges.

### Q1.3
> [!INDICATION]
> Suivre la branche « Gestion de l’accès » jusqu’au critère d’affluence. Vérifier de quel côté le tableau des catégories inclut la valeur frontière.

#### Solution

L’exigence 1.7.1.2.1 « Affluence » fixe à **700 personnes** le nombre maximal d’usagers accueillis simultanément. Dans le classement des établissements recevant du public (ERP) fourni, la troisième catégorie va de 301 à 700 personnes. La deuxième commence à 701. **Boiséo relève donc de la 3e catégorie.**

> [!PIEGE]
> Une même classe vient à plusieurs séances et les classes se succèdent. L’effectif des scolaires de la vallée et l’effectif présent à un instant donné répondent à deux questions différentes.

### Q1.4
> [!INDICATION]
> Suivre les liens qui partent de « Bassin de vie ». Pour chaque exigence de premier niveau, chercher son effet sur les personnes, sur les dépenses ou sur le milieu.

> [!INDICATION]
> Une dépense évitée peut aussi correspondre à une ressource économisée. Vérifier que les huit identifiants ont été pris en compte.

#### Solution

Le classement s’appuie sur la finalité de chaque exigence. Les exigences plus détaillées, par exemple « Parcours PMR », aident à justifier le choix de la dimension.

- **Dimension sociale.** Les exigences « Nager santé » (1.1), « Accessibilité » (1.3) et « Gestion de la sécurité » (1.8) concernent directement les usagers. Ils doivent pouvoir apprendre à nager, accéder aux bassins et y évoluer en sécurité.
- **Dimension économique.** L’implantation locale (1.2) réduit les trajets en bus. La gestion de l’énergie (1.5) limite les coûts d’exploitation. Le développement économique (1.7) passe par une meilleure attractivité de la vallée.
- **Dimension environnementale.** L’enveloppe (1.4) assure l’intégration au paysage. La gestion de l’énergie (1.5) vise à économiser des ressources. Le respect des normes sanitaires (1.6) inclut la qualité de l’eau et de l’air.

**L’exigence 1.5 figure dans deux lignes.** Récupérer de la chaleur solaire, par exemple, réduit à la fois la facture de gaz et l’utilisation d’une ressource fossile.

### Q1.5
> [!INDICATION]
> Distinguer le moment où les accidents sont fréquents, ce qui expose une personne au danger et ce que la collectivité peut améliorer durablement.

#### Solution

Les noyades sont nombreuses les jours de repos et pendant les fortes chaleurs. Ces périodes incitent à se baigner pour se rafraîchir, ce qui augmente l’exposition au risque. Un enfant qui ne sait pas flotter ou rejoindre le bord est particulièrement vulnérable lors d’une immersion imprévue.

**Apprendre à nager constitue donc une priorité de prévention.** En milieu rural, la distance à la piscine peut compliquer l’organisation des séances scolaires. Boiséo réduit les déplacements des classes de la vallée. Les élèves peuvent pratiquer régulièrement, avec un encadrement, et acquérir progressivement de l’autonomie dans l’eau.

> [!METHODE]
> Un graphique de comptage indique quand les accidents ont eu lieu. Pour calculer un risque par baignade, il faudrait aussi connaître le nombre de baignades. On peut proposer une explication des pics sans attribuer chaque accident à une cause unique.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Le trajet se décompose en trois étapes. Il faut pouvoir quitter son véhicule, rejoindre le parvis et franchir le pédiluve en fauteuil roulant. À chaque étape, la réponse doit préciser le critère vérifié.

**Rappel de cours.** À l’échelle $1/k$, toute longueur du plan représente $k$ fois cette longueur dans la réalité, dans la même unité. Une pente de $p$ pour cent correspond à une dénivelée de $p$ mètres pour 100 mètres de déplacement horizontal.

### Q2.1
> [!INDICATION]
> Observer le bas du DT3. Distinguer ce que le conducteur voit sur le revêtement et ce qu’il peut repérer de loin.

#### Solution

**Au sol**, un pictogramme représentant une personne en fauteuil roulant identifie chaque place adaptée. **Sur le panneau**, le symbole d’interdiction de stationner est complété par un panonceau indiquant l’exception pour les titulaires de la carte de stationnement correspondante. La première indication délimite les places concernées, la seconde signale leur réservation.

### Q2.2
> [!INDICATION]
> Sélectionner le nombre de places de véhicules légers. Appliquer le taux du DT3 puis vérifier que le nombre entier choisi atteint bien le minimum.

#### Solution

La zone étudiée comporte 120 places pour véhicules légers. Les emplacements pour bus et motos et les supports à vélos sont décomptés séparément. Pour un taux minimal de $r$ pour cent sur $N$ places, le quota théorique est

$$n_{\mathrm{th}}=\frac{rN}{100}$$

$$n_{\mathrm{th}}=\frac{2\times120}{100}$$

On trouve 2,4 places. Deux places représenteraient seulement 1,67 % du total. Avec trois places, on atteint 2,5 %. L’arrondi à l’unité supérieure demandé dans le DT3 donne donc **3 places adaptées au minimum**.

### Q2.3
> [!INDICATION]
> Mesurer une seule place au format d’origine du plan. Convertir le facteur d’échelle en mètres réels pour un millimètre de papier.

#### Solution

Le DT3 est à l’échelle 1/180. Ainsi, 1 mm sur le plan représente 180 mm, soit 0,18 m en réalité. Pour une dimension $d$ mesurée en millimètres sur la feuille, la valeur en mètres est donnée par

$$d_{\text{réel}}=\frac{180\,d}{1\,000}$$

Les mesures sont d’environ 28 mm dans le sens de la longueur et 19 mm dans le sens de la largeur.

- La longueur vaut $28\times0{,}18$ m, soit **5,04 m**.
- La largeur vaut $19\times0{,}18$ m, soit **3,42 m**.

> [!PIEGE]
> Le zoom sur un écran modifie la taille apparente. Si l’échelle d’impression a changé, on peut retrouver le facteur de conversion avec une longueur cotée sur le même plan.

### Q2.4
> [!INDICATION]
> Comparer séparément les deux dimensions aux minima du DT3. Examiner aussi le nombre d’emplacements matérialisés.

#### Solution

Le DT3 demande une longueur minimale de 5 m et une largeur minimale de 3,30 m.

```text
Critère    Mesure    Minimum   Marge
Longueur   5,04 m     5,00 m   0,04 m
Largeur    3,42 m     3,30 m   0,12 m
Places        3          3        0
```

Les deux marges dimensionnelles sont positives. Les trois places sont repérées au sol et par le panneau. **Le stationnement représenté satisfait aux critères vérifiés.**

### Q2.5
> [!INDICATION]
> Suivre la flèche de cote portant la mention « Zone 3 ». Relever l’altitude aux deux points noirs qui encadrent cette portion du trajet.

> [!INDICATION]
> Le DT3 donne deux seuils de pente qui n’ont pas la même fonction. Examiner la longueur à parcourir jusqu’au parvis s’il n’y avait pas de palier intermédiaire.

#### Solution

La zone 3 commence à la sortie de la zone 2, à 325,18 m. Elle aboutit à l’entrée de la zone 4, à 325,62 m. Sa longueur en projection horizontale est **9,16 m**. La hauteur franchie est $h=z_{\mathrm{haut}}-z_{\mathrm{bas}}$.

$$h=(325{,}62-325{,}18)\,\mathrm{m}$$

$$h=0{,}44\,\mathrm{m}$$

On exprime la dénivelée et la longueur horizontale $L$ dans la même unité. La pente est leur rapport.

$$p=\frac{h}{L}$$

$$p=\frac{0{,}44}{9{,}16}$$

Le quotient vaut environ 0,048. On multiplie ce nombre par 100 pour l’écrire en pourcentage.

$$\boxed{p\simeq4{,}8\,\%}$$

La zone 3 respecte la pente courante maximale de 5 % du DT3. Dès 4 %, il faut aussi prévoir un palier de repos tous les 10 m, en plus des paliers en haut et en bas de chaque plan incliné. Les zones 3 et 5 représentent ensemble 18,64 m de trajet incliné. La zone 4 les sépare en deux tronçons de 9,16 m et 9,48 m, chacun inférieur à 10 m.

Les deux extrémités de la zone 4 sont cotées à 325,62 m. Sa surface horizontale, d’environ 2 m sur 2 m, permet d’inscrire le rectangle de 1,20 m sur 1,40 m requis. **La zone 4 permet donc à l’usager de s’arrêter sur un palier conforme aux dimensions demandées.**

> [!METHODE]
> Un contrôle rapide consiste à calculer la hauteur franchissable à 5 % sur 9,16 m. On trouve 45,8 cm, légèrement plus que les 44 cm du projet. Une pente calculée juste en dessous de 5 % est cohérente.

### Q2.6
> [!INDICATION]
> Pour une roue qui roule sans glisser, imaginer le déroulement du pneu au sol. Comparer la distance correspondant au nombre de tours exigé à la cote du pédiluve.

#### Solution

Entre les vestiaires et les plages des bassins, la vue en plan donne une longueur $L$ de **4,29 m**. Le diamètre de la roue arrière est de 610 mm, soit 0,610 m. Le périmètre de la roue est $C=\pi D$.

$$C=\pi\times0{,}610\,\mathrm{m}$$

$$C\simeq1{,}916\,\mathrm{m}$$

Pour effectuer deux tours, il faut parcourir environ 3,83 m. Le pédiluve offre donc environ 46 cm de plus que le minimum. On peut aussi compter directement les tours.

$$n=\frac{L}{\pi D}$$

$$n=\frac{4{,}29}{\pi\times0{,}610}$$

$$\boxed{n\simeq2{,}24\ \text{tours}}$$

**La roue effectue plus de deux tours complets dans le pédiluve.** Chaque point de sa bande de roulement passe donc au moins deux fois au contact de l’eau.

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

*Au choix avec la partie 4.* L’auvent abrite les usagers de la pluie et de la neige. L’étude suit les charges depuis une portion de toiture jusqu’à la section d’acier qui les supporte.

**Rappel de cours.** Multiplier une charge surfacique par une aire donne une force. Diviser une force axiale par la section du matériau donne une contrainte normale. Les deux aires concernent des objets différents.

### Q3.1
> [!INDICATION]
> Sur la photographie du DT4, suivre le trajet des efforts depuis la zone colorée de la toiture jusqu’au sol.

#### Solution

Le poteau est un appui de l’auvent. La zone colorée, de 34,76 m², est la portion de toiture dont ce poteau reprend les charges. Il **transmet à la fondation la part correspondante du poids propre et des charges climatiques**, en particulier la neige.

### Q3.2
> [!INDICATION]
> Regarder la direction des deux flèches du modèle de chargement. L’effort tend-il à rapprocher ou à éloigner les extrémités du tube ?

#### Solution

La toiture appuie sur la tête du poteau, vers le bas. L’appui inférieur exerce une réaction vers le haut. Les deux forces sont opposées et situées sur l’axe du tube. Elles tendent à le raccourcir. Le modèle correspond donc à une **compression simple**.

### Q3.3
> [!INDICATION]
> Calculer d’abord séparément les deux actions réparties sur la surface attribuée au poteau. Vérifier leur unité.

> [!INDICATION]
> Reprendre la combinaison du DT4. Chacun des deux coefficients de pondération s’applique à une action précise.

#### Solution

Le poids propre est présent en permanence. La neige apporte une charge variable. Pour une charge uniforme sur la surface $S$, les résultantes se calculent ainsi.

- L’action permanente vaut $G=gS$. Le produit $0{,}28\times34{,}76$ donne **9,7328 kN**.
- L’action de la neige vaut $S_n=s_n S$. Le produit $0{,}45\times34{,}76$ donne **15,642 kN**.

Dans chaque produit, les mètres carrés se simplifient et il reste des kilonewtons. Le DT4 majore le poids propre d’un facteur 1,35 et l’action de la neige d’un facteur 1,5.

$$F=1{,}35G+1{,}5S_n$$

$$F=(1{,}35\times9{,}7328+1{,}5\times15{,}642)\,\mathrm{kN}$$

$$\boxed{F\simeq36{,}6\,\mathrm{kN}}$$

> [!PIEGE]
> Les deux flèches du DT4 représentent l’effort appliqué et la réaction de l’appui. Additionner leurs intensités doublerait à tort l’effort transmis dans le tube.

### Q3.4
> [!INDICATION]
> Utiliser l’effort fixé dans la question et la section réelle d’acier du tube creux. Choisir des unités qui donnent directement des mégapascals.

> [!INDICATION]
> Le coefficient de sécurité indique par quel facteur on pourrait multiplier la contrainte calculée pour atteindre la limite élastique du matériau dans ce modèle.

#### Solution

La question fixe l’effort à 37 kN, soit 37 000 N. La section de matière donnée par le DT4 est de 2 703 mm². En compression centrée, la valeur absolue de la contrainte normale moyenne est

$$|\sigma|=\frac{F}{A}$$

$$|\sigma|=\frac{37\,000}{2\,703}\,\mathrm{N\,mm^{-2}}$$

Un newton par millimètre carré correspond à un mégapascal.

$$\boxed{|\sigma|\simeq13{,}7\,\mathrm{MPa}}$$

L’acier S235 a pour limite élastique 235 MPa. En conservant la valeur non arrondie de la contrainte, on obtient un coefficient sans unité.

$$s=\frac{R_e}{|\sigma|}$$

$$s=\frac{235\times2\,703}{37\,000}$$

$$\boxed{s\simeq17{,}2}$$

**La limite élastique est environ dix-sept fois supérieure à la contrainte calculée.** Le tube satisfait donc au critère de résistance demandé en compression simple.

> [!METHODE]
> Toujours préciser le critère vérifié. Ici, on examine l’élasticité de l’acier sous effort axial. L’étude de la stabilité d’un poteau élancé, notamment du flambement, demanderait d’autres données.

## Partie 4 — Comment contrôler l’accès à la piscine « Boiséo » ?

*Au choix avec la partie 3.* Les équipements doivent communiquer sur un même réseau. L’alarme d’un tourniquet doit ensuite distinguer le sens de passage demandé du sens réellement détecté.

**Rappel de cours.** Un masque IPv4 fixe les bits communs aux appareils d’un sous-réseau. En logique combinatoire, une porte ET exige toutes ses entrées à 1, une porte OU en exige au moins une et une porte NON inverse son entrée.

### Q4.1
> [!INDICATION]
> Lire le masque d’un poste déjà configuré. Repérer les octets communs, puis dresser la liste des adresses indisponibles avant de choisir les cinq adresses.

#### Solution

Le masque `255.255.255.0` fixe les 24 premiers bits, soit les trois octets `200.128.10`. Dans ce réseau, le dernier octet vaut 0 pour l’adresse réseau et 255 pour la diffusion. Les autres valeurs vont de 1 à 254.

Le routeur occupe `200.128.10.1`, le serveur `200.128.10.2` et la caisse 2 `200.128.10.20`. On garde le même masque pour chaque client et on peut proposer la répartition suivante.

```text
Client du DR1            Adresse IPv4
Gestion 1                200.128.10.4
Gestion bassin-piscine   200.128.10.3
Caisse 1                 200.128.10.10
Tourniquet 1             200.128.10.200
Tourniquet 2             200.128.10.210
```

**Toute attribution de cinq adresses libres et distinctes dans ce sous-réseau convient.**

### Q4.2
> [!INDICATION]
> Compter les combinaisons du dernier octet, puis retirer les adresses réservées et celles qu’utilisent tous les appareils représentés sur le DR1.

#### Solution

Il reste 8 bits variables, donc 256 combinaisons. Après retrait des adresses de réseau et de diffusion, 254 adresses sont attribuables. Le schéma comporte deux postes de gestion, deux caisses, deux tourniquets, un serveur et un routeur. Huit adresses sont ainsi occupées.

$$N_{\mathrm{libres}}=2^8-2-8$$

$$\boxed{N_{\mathrm{libres}}=246}$$

Le plan d’adressage permet donc **246 clients supplémentaires**.

### Q4.3
> [!INDICATION]
> Pour chaque ligne, associer la demande à une détection dans le sens opposé. Traiter ensuite l’acquittement, commun aux deux défauts.

#### Solution

Si une sortie est demandée (SD) et qu’une entrée est détectée (SED), il y a contresens. Il en va de même pour une entrée demandée (ED) suivie d’une sortie détectée (SSD). La barre sur AA indique que l’alarme ne sonne qu’en l’absence d’acquittement.

$$\mathrm{ALARME}=(\mathrm{SD}\cdot\mathrm{SED}+\mathrm{ED}\cdot\mathrm{SSD})\cdot\overline{\mathrm{AA}}$$

Dans la deuxième ligne, une demande seule ne suffit pas. La troisième et la quatrième réunissent chacune les deux conditions d’un contresens. Dans les quatre dernières, l’acquittement force la sortie à zéro.

```text
SD  SED  ED  SSD  AA   ALARME
 0   0    0   0    0      0
 1   0    0   0    0      0
 1   1    0   0    0      1
 0   0    1   1    0      1
 0   0    0   0    1      0
 1   0    0   0    1      0
 1   1    0   0    1      0
 0   0    1   1    1      0
```

**Les quatre cases grisées se complètent par 0, 1, 1, 0 dans l’ordre du DR1.**

### Q4.4
> [!INDICATION]
> Construire le schéma depuis les parenthèses intérieures de l’équation. Repérer la seule entrée qui porte une barre de négation.

#### Solution

On utilise le bloc `&` pour chaque produit logique et le bloc `≥1` pour la somme logique. Le petit cercle en sortie du bloc `1` signale une inversion.

```text
       ┌───┐
SD  ───┤ & ├────┐
SED ───┤   │    │  ┌────┐
       └───┘    └──┤ ≥1 ├────┐
       ┌───┐    ┌──┤    │    │  ┌───┐
ED  ───┤ & ├────┘  └────┘    └──┤ & ├── ALARME
SSD ───┤   │       ┌────┐    ┌──┤   │
       └───┘       │    │    │  └───┘
AA  ───────────────┤ 1  ├○───┘
                   └────┘
```

Les deux premières portes ET produisent les défauts de sens. Leur OU rejoint la sortie de l’inverseur dans la dernière porte ET. **AA agit ainsi sur les deux défauts à la fois.**

> [!METHODE]
> Pour contrôler le schéma, suivre la troisième ligne de la table, puis la septième. Seul AA change. Il faut que l’alarme passe de 1 à 0 alors que le contresens persiste.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine « Boiséo » et gérer le chauffage des bassins ?

On estime d’abord l’énergie que le soleil apporte aux deux terrasses. On cherche ensuite la part récupérée sous forme de chaleur et la condition qui commande l’appoint.

**Rappel de cours.** Une puissance s’exprime en kW. L’énergie produite ou reçue pendant une durée donnée s’exprime par exemple en kWh. Le rendement est le rapport de l’énergie utile à l’énergie reçue sur le même intervalle.

### Q5.1
> [!INDICATION]
> Repérer les deux surfaces colorées du DT5 et relever les deux cotes propres à chacune. Utiliser les dimensions inscrites sur les agrandissements.

#### Solution

La surface exploitable correspond à deux rectangles. On calcule chaque aire avec le produit de ses côtés, puis on additionne les résultats.

$$S_t=L_1l_1+L_2l_2$$

- La première terrasse couvre $23{,}79\times10{,}48$ m², soit **249,3192 m²**.
- La seconde couvre $15{,}07\times8{,}25$ m², soit **124,3275 m²**.

$$S_t=(249{,}3192+124{,}3275)\,\mathrm{m^2}$$

$$\boxed{S_t\simeq373{,}65\,\mathrm{m^2}}$$

Cette surface maximale disponible est une borne pour le projet. Une partie de la toiture peut rester libre une fois les capteurs posés.

### Q5.2
> [!INDICATION]
> Se servir de l’unité de la grandeur cherchée pour choisir la colonne du DT6. La question concerne l’ensemble de l’année.

#### Solution

Les terrasses sont horizontales. On lit la colonne « Rayonnement solaire quotidien – horizontal ». La ligne « Annuel » fournit la moyenne quotidienne pour le site de La Broque, à partir des données climatiques de référence de Strasbourg-Entzheim.

$$\boxed{I=3{,}05\,\mathrm{kWh\,m^{-2}\,jour^{-1}}}$$

Un mètre carré horizontal reçoit en moyenne 3,05 kWh en une journée. Le DT6 montre aussi la variation saisonnière de cet apport quotidien, de 0,66 kWh en décembre à 5,54 kWh en juin pour un mètre carré.

> [!PIEGE]
> L’énoncé emploie le mot « irradiance ». L’unité du DT6 précise qu’il s’agit ici d’une énergie cumulée sur une journée par unité de surface. La multiplier à nouveau par 24 compterait deux fois la durée.

### Q5.3
> [!INDICATION]
> Relever les deux valeurs fixées au début de la question. Chercher l’opération qui fait disparaître les mètres carrés dans l’unité finale.

#### Solution

On prend ici une surface de 350 m² et une énergie journalière de 3 kWh par mètre carré. Chaque mètre carré apporte la même contribution au total théorique.

$$W_{\mathrm{tq}}=IS_t$$

$$W_{\mathrm{tq}}=3\times350\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{W_{\mathrm{tq}}=1\,050\,\mathrm{kWh\,jour^{-1}}}$$

C’est l’énergie du rayonnement qui arrive sur la surface retenue, avant conversion en chaleur utile.

### Q5.4
> [!INDICATION]
> Relire la première donnée de Q5.4 avant d’appliquer le rendement. L’énergie effectivement transmise à l’eau doit rester inférieure à l’énergie incidente.

#### Solution

Pour cette question, le sujet fixe l’énergie incidente à 1 000 kWh par jour. Les panneaux convertissent en chaleur utile 80 unités d’énergie sur 100 reçues.

$$W_{\mathrm{psth}}=\eta W_{\mathrm{tq}}$$

$$W_{\mathrm{psth}}=0{,}80\times1\,000\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{W_{\mathrm{psth}}=800\,\mathrm{kWh\,jour^{-1}}}$$

Le bilan s’équilibre avec 200 kWh par jour non récupérés.

> [!METHODE]
> Une consigne « en prenant » donne une nouvelle base de calcul. En conservant les 1 050 kWh de la question précédente, on obtiendrait 840 kWh utiles pour une autre hypothèse.

### Q5.5
> [!INDICATION]
> Écrire l’écart de température en retranchant la température du bassin à celle du fluide solaire. Le losange du DR2 contient déjà le signe de comparaison.

> [!INDICATION]
> Suivre chaque flèche depuis le losange et essayer une température située exactement au seuil. Les deux branches doivent ensuite rejoindre le début du cycle.

#### Solution

Le capteur du bassin donne $T_b$, celui du liquide caloporteur donne $T_{\mathrm{cps}}$. Le DR2 teste si l’écart entre le fluide et l’eau dépasse 50 °C. En ajoutant $T_b$ aux deux membres de la comparaison, on obtient le test à inscrire dans le losange.

$$\boxed{T_{\mathrm{cps}}>T_b+50\,^\circ\mathrm{C}}$$

- **OUI, à droite.** Le solaire suffit au maintien de la température. La case ChPC reçoit **ARRÊT**.
- **NON, en bas.** Il faut un complément de chaleur. La case ChPC reçoit **MARCHE**.

Après la commande, l’algorigramme revient à la lecture de $T_b$ puis de $T_{\mathrm{cps}}$. L’apport solaire reste utilisé dans les deux branches. Pour le seul cycle de chauffage des bassins décrit par le DR2, le gaz est réservé à la mise en chauffe initiale.

> [!PIEGE]
> Avec une eau à 28 °C et un fluide à 78 °C, l’écart vaut exactement 50 °C. Le test strict est faux. La pompe reste en marche.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

Le bilan couvre maintenant l’ensemble du complexe. On distingue les besoins courants et le surcroît de chaleur nécessaire quand les bassins viennent d’être remplis.

**Rappel de cours.** À puissance utile constante $P$ pendant une durée $t$, l’énergie transmise vaut $W=Pt$. Pour chauffer une masse d’eau sans changement d’état, on utilise sa chaleur massique $C_p$ et l’élévation de température $\Delta T$.

### Q6.1
> [!INDICATION]
> Explorer les branches de l’exigence 1.5 du DT2. Pour chaque apport, distinguer son origine dans la nature des transformations qu’il a déjà subies.

#### Solution

Une énergie est primaire lorsqu’elle est disponible dans la nature avant transformation. Une énergie secondaire résulte d’une conversion. Le caractère renouvelable dépend de la reconstitution de la ressource à l’échelle humaine.

- **Soleil (1.5.1).** C’est une énergie primaire et renouvelable. Les capteurs reçoivent directement le rayonnement solaire.
- **Gaz naturel (1.5.2).** C’est une énergie primaire et non renouvelable. Le combustible est prélevé dans un stock fossile.
- **Électricité (1.5.1.1).** C’est une énergie secondaire. Le mélange des sources de production détermine sa part renouvelable.

### Q6.2
> [!INDICATION]
> Comparer les apports en pensant au coût de la ressource pendant l’exploitation et à sa disponibilité dans le temps.

#### Solution

**On utilise en priorité le solaire thermique dès que l’ensoleillement le permet.** Le rayonnement est renouvelable et son utilisation n’occasionne pas d’achat de combustible. Chaque kilowattheure de chaleur solaire utile réduit la chaleur que doivent apporter les équipements d’appoint. Il reste des coûts liés à l’installation et à l’entretien des capteurs.

### Q6.3
> [!INDICATION]
> Vérifier si la puissance indiquée pour les pompes à chaleur est une valeur unitaire ou celle du groupe. Les trois modes de production peuvent fonctionner simultanément.

#### Solution

Les panneaux fournissent 45 kW, les trois pompes à chaleur (PAC) fournissent ensemble 75 kW et la chaudière peut fournir 700 kW. Il s’agit de puissances thermiques disponibles pour le chauffage.

$$P_{\max}=P_{\mathrm{sol}}+P_{\mathrm{PAC}}+P_{\mathrm{gaz,max}}$$

$$P_{\max}=(45+75+700)\,\mathrm{kW}$$

$$\boxed{P_{\max}=820\,\mathrm{kW}}$$

### Q6.4
> [!INDICATION]
> Répartir le besoin de l’ensemble du site entre les producteurs dans l’ordre de priorité donné. Calculer ensuite ce qui reste disponible sur la chaudière.

#### Solution

Les 300 kW représentent le besoin global en régime nominal. Le DR2 de Q5.5 portait uniquement sur la régulation de l’eau des bassins. Ici, le solaire et les PAC couvrent ensemble 120 kW et le gaz assure la différence.

$$P_{\mathrm{ch}}=P_{\mathrm{besoin}}-P_{\mathrm{sol}}-P_{\mathrm{PAC}}$$

$$P_{\mathrm{ch}}=(300-45-75)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{ch}}=180\,\mathrm{kW}}$$

La chaudière peut encore augmenter sa production jusqu’à sa puissance nominale.

$$P_{\mathrm{marge}}=P_{\mathrm{gaz,max}}-P_{\mathrm{ch}}$$

$$P_{\mathrm{marge}}=(700-180)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{marge}}=520\,\mathrm{kW}}$$

> [!METHODE]
> La différence entre la puissance maximale de l’ensemble du site et son besoin nominal donne aussi 520 kW. Les deux calculs coïncident car seule la chaudière dispose encore d’une réserve.

### Q6.5
> [!INDICATION]
> Relever l’unité de la chaleur massique pour décider comment convertir les 660 m³. Repérer ensuite les deux températures utiles.

> [!INDICATION]
> Pour passer des joules aux kilowattheures, exprimer un kilowatt en watts et une heure en secondes.

#### Solution

La masse d’eau est $m=\rho V$. Chaque mètre cube a une masse de 1 000 kg.

$$m=1\,000\times660\,\mathrm{kg}$$

$$m=660\,000\,\mathrm{kg}$$

L’eau du réseau arrive à 12 °C. Le chauffage l’amène à 28 °C. La différence entre température finale et température initiale est donc de **16 °C**.

Avec une chaleur massique de 4 185 joules par kilogramme et par degré, l’énergie thermique absorbée par l’eau vaut

$$W_{\mathrm{th}}=m C_p\Delta T$$

$$W_{\mathrm{th}}=660\,000\times4\,185\times16\,\mathrm{J}$$

$$\boxed{W_{\mathrm{th}}=44\,193\,600\,000\,\mathrm{J}}$$

Un appareil de 1 000 W fonctionnant pendant 3 600 s fournit 3 600 000 J. Cette énergie représente 1 kWh.

$$W_{\mathrm{th}}=\frac{44\,193\,600\,000}{3\,600\,000}\,\mathrm{kWh}$$

$$\boxed{W_{\mathrm{th}}=12\,276\,\mathrm{kWh}}$$

> [!PIEGE]
> Employer 28 °C dans le produit reviendrait à faire partir l’eau de 0 °C. Seule la variation de température intervient dans ce calcul.

### Q6.6
> [!INDICATION]
> Identifier la puissance expressément affectée à l’eau lors du remplissage. Choisir l’unité d’énergie qui permet d’obtenir directement des heures.

#### Solution

La question affecte 500 kW utiles au réchauffement de l’eau. Cette valeur est compatible avec la réserve de 520 kW trouvée en Q6.4. À puissance constante, on isole la durée dans la relation entre énergie et puissance.

$$t=\frac{W_{\mathrm{th}}}{P_{\mathrm{disponible}}}$$

$$t=\frac{12\,276}{500}\,\mathrm{h}$$

$$\boxed{t=24{,}552\,\mathrm{h}}$$

La fraction d’heure représente environ 33 minutes. Il faut donc **environ 24 h 33 min**. La chaudière de 700 kW peut fournir à la fois les 180 kW prévus au bilan courant et ces 500 kW supplémentaires. Elle permet de remettre les bassins en service en un peu plus d’une journée après un remplissage à froid.

> [!METHODE]
> En 24 heures, 500 kW fournissent 12 000 kWh. Les 276 kWh restants expliquent pourquoi la durée dépasse légèrement une journée.

## Partie A — Quel est l’apport en énergie des nattes solaires ?

L’enseignement spécifique commence par la solution effectivement retenue. De nombreux petits conduits exposés au soleil forment une natte dans laquelle circule un fluide. Le besoin étudié est le chauffage de l’eau des bassins à 28 °C.

**Rappel de cours.** Un capteur solaire thermique chauffe un fluide. Une cellule photovoltaïque produit de l’électricité. Pour comparer deux solutions, il faut regarder la forme d’énergie utile recherchée et les conversions à effectuer pour l’obtenir.

### QA.1
> [!INDICATION]
> Dans le DTS1, choisir trois arguments qui correspondent au volume d’eau à chauffer, à la période d’utilisation ou au coût d’exploitation. Relier ensuite les rendements à la forme d’énergie produite.

#### Solution

Trois caractéristiques du DTS1 répondent aux besoins de la piscine.

- **Le grand débit** permet de réchauffer une quantité d’eau importante.
- **La période de baignade estivale** coïncide avec une période favorable au captage solaire.
- **Le rapport entre prix et performance** permet de réduire les frais d’exploitation et favorise un amortissement rapide.

Sur 100 kWh de rayonnement reçus, les nattes peuvent fournir jusqu’à 87 kWh de chaleur. Les panneaux photovoltaïques du comparatif fourniraient environ 20 kWh d’électricité. Pour un chauffage électrique direct par résistance, ces 20 kWh donneraient au mieux 20 kWh de chaleur. **Les nattes assurent directement la conversion recherchée avec un rendement thermique annoncé pouvant atteindre 87 %.**

### QA.2
> [!INDICATION]
> Utiliser la surface réellement posée donnée dans la partie A. Partir de la puissance reçue par mètre carré, puis appliquer le rendement du DTS1.

#### Solution

L’éclairement énergétique $E$ vaut ici 1 kW par mètre carré. Les nattes couvrent 300 m² de toiture. La puissance du rayonnement reçu est

$$P_{\mathrm{abs}}=ES$$

$$P_{\mathrm{abs}}=1\times300\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{abs}}=300\,\mathrm{kW}}$$

La fraction convertie en puissance thermique dans les conditions annoncées est de 0,87.

$$P_{\mathrm{th}}=\eta P_{\mathrm{abs}}$$

$$P_{\mathrm{th}}=0{,}87\times300\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{th}}=261\,\mathrm{kW}}$$

> [!PIEGE]
> Les 261 kW correspondent à l’ensoleillement imposé ici et au rendement annoncé du DTS1. Pour le bilan de puissance de Q6.3, la donnée solaire du sujet était de 45 kW. Une puissance de pointe ne permet pas à elle seule de prévoir l’énergie d’une journée.

### QA.3
> [!INDICATION]
> Comparer deux moments où la piscine a le même besoin de chauffage alors que les conditions d’ensoleillement diffèrent.

#### Solution

Une énergie est dite **intermittente** lorsque sa disponibilité varie et peut s’interrompre sans que l’utilisateur puisse commander la ressource à la demande. La nuit, les nattes ne reçoivent plus de rayonnement solaire. Le jour, la nébulosité, la hauteur du soleil et la durée d’ensoleillement font varier l’apport.

**La production solaire peut donc être faible ou nulle alors que les bassins ont encore besoin de chaleur.** C’est ce qui justifie la présence d’un appoint dans le système de régulation.

## Partie B — Quel est l’apport en énergie renouvelable des pompes à chaleur ?

On passe de la performance d’une machine à un point d’essai à celle de trois machines sur une année réelle. Les fiches DTS2 à DTS4 et les compteurs ne décrivent pas tous les mêmes conditions.

**Rappel de cours.** Une pompe à chaleur (PAC) consomme de l’électricité pour transférer de la chaleur d’une source froide vers l’eau à chauffer. Dans un bilan simplifié, l’énergie fournie à l’eau est la somme de l’énergie électrique reçue et de la chaleur prélevée à l’extérieur.

### QB.1
> [!INDICATION]
> Pour chaque indicateur, identifier ce que l’utilisateur obtient pour une unité d’électricité consommée. Distinguer la mesure à un instant donné du bilan d’une saison.

#### Solution

À un point de fonctionnement fixé, le **coefficient de performance en chauffage** compare la puissance thermique fournie à l’eau et la puissance électrique absorbée par la machine.

$$\mathrm{COP}=\frac{P_{\mathrm{th}}}{P_e}$$

Le **coefficient de performance saisonnier** compare, sur toute une saison de chauffe, l’énergie thermique fournie pour couvrir les besoins et l’énergie électrique consommée pendant la même période.

$$\mathrm{SCOP}=\frac{W_{\mathrm{chauffage}}}{W_e}$$

Les rapports sont sans unité. Le premier utilise deux puissances et le second deux énergies. Ce dernier tient compte des durées de fonctionnement dans les différentes conditions saisonnières.

La PAC apporte de la chaleur puisée dans l’environnement en plus de l’énergie électrique qu’elle reçoit. **Elle peut donc livrer plusieurs kilowattheures de chaleur pour un kilowattheure d’électricité acheté.** C’est l’intérêt de coefficients de performance supérieurs à 1.

> [!METHODE]
> Pour retrouver le sens du quotient, lire un COP de 3 comme une puissance de chauffage de 3 kW pour 1 kW électrique absorbé. Les 2 kW supplémentaires correspondent au transfert de chaleur depuis la source froide.

### QB.2
> [!INDICATION]
> Écarter d’abord les machines qui ne remplissent pas la fonction demandée. Comparer ensuite les températures d’eau associées aux performances saisonnières du DTS2.

#### Solution

L’eau du bassin doit être maintenue à 28 °C. Il faut donc une machine capable de fournir de la chaleur à un circuit un peu plus chaud que le bassin.

- La **30WGA** est destinée aux applications de froid. Elle ne remplit pas la fonction demandée.
- La **61WG** vise le chauffage à haute température. Son SCOP atteint 5,14 en régime 47/55 °C. Ce niveau de température est inutile pour le bassin.
- La **30WG** assure le chauffage et le refroidissement. Son SCOP atteint 6,37 en régime 30/35 °C, adapté à ce besoin de chaleur à basse température.

**On retient la 30WG.** Elle couvre le besoin et présente le meilleur SCOP annoncé pour les régimes indiqués. Les maxima des deux gammes sont donnés à des températures différentes.

### QB.3
> [!INDICATION]
> Dans le DTS4, croiser la colonne du modèle installé et les deux lignes HW1 de la rubrique chauffage. L’une concerne la pleine charge, l’autre la saison.

#### Solution

Pour la **30WG-025**, on lit la colonne 025. Dans « Performances à pleine charge », la ligne COP en HW1 donne

$$\boxed{\mathrm{COP}=3{,}63}$$

Dans « Efficacité saisonnière », la ligne SCOP en HW1 donne

$$\boxed{\mathrm{SCOP}=5{,}45}$$

> [!PIEGE]
> Le maximum commercial de la gamme et la valeur du modèle 025 ont des portées différentes. Pour le bilan annuel suivant, seule la ligne saisonnière de la machine installée convient.

### QB.4
> [!INDICATION]
> La donnée porte sur une machine et sur une année entière. Isoler l’énergie électrique dans le rapport saisonnier, puis calculer la part de chaleur qui reste à expliquer.

#### Solution

La PAC a fourni 90 000 kWh de chaleur sur l’année. Avec les performances saisonnières HW1, la consommation électrique s’obtient en divisant cette quantité par le SCOP.

$$W_e=\frac{W_{\mathrm{chauffage}}}{\mathrm{SCOP}}$$

$$W_e=\frac{90\,000}{5{,}45}\,\mathrm{kWh}$$

$$\boxed{W_e\simeq16\,514\,\mathrm{kWh}}$$

Dans ce bilan simplifié, la part renouvelable correspond à la chaleur prélevée par la PAC dans l’environnement.

$$W_{\mathrm{ext}}=W_{\mathrm{chauffage}}-W_e$$

$$\boxed{W_{\mathrm{ext}}\simeq73\,486\,\mathrm{kWh}}$$

Sa part dans la chaleur fournie vaut

$$f_{\mathrm{ext}}=\frac{W_{\mathrm{ext}}}{W_{\mathrm{chauffage}}}$$

$$\boxed{f_{\mathrm{ext}}\simeq81{,}7\,\%}$$

**Pour 1 kWh électrique consommé, 4,45 kWh sont puisés dans l’environnement, soit au total 5,45 kWh transmis à l’eau.** Cet apport renouvelable représente ainsi plus des quatre cinquièmes de la chaleur fournie par cette PAC.

### QB.5
> [!INDICATION]
> Prendre les deux relevés de compteurs portant sur le même ensemble de machines. Choisir ensuite la valeur constructeur qui correspond à une comparaison sur l’année.

#### Solution

Les 310 054 kWh thermiques et les 70 424 kWh électriques concernent tous deux les trois PAC en 2020. Leur quotient donne directement la performance du groupe.

$$\mathrm{SCOP}_{2020}=\frac{W_{\mathrm{th},2020}}{W_{e,2020}}$$

$$\mathrm{SCOP}_{2020}=\frac{310\,054}{70\,424}$$

$$\boxed{\mathrm{SCOP}_{2020}\simeq4{,}40}$$

Pour exprimer le déficit relatif, on prend comme référence le SCOP constructeur en HW1.

$$d=\frac{\mathrm{SCOP}_{\mathrm{HW1}}-\mathrm{SCOP}_{2020}}{\mathrm{SCOP}_{\mathrm{HW1}}}$$

$$\boxed{d\simeq19{,}2\,\%}$$

**La performance saisonnière réelle est inférieure à la valeur HW1 de 5,45.** Elle est légèrement supérieure au SCOP de 4,37 annoncé par le DTS4 pour le même modèle en HW3. La température de la source froide, la température de départ de l’eau ou la répartition des heures à charge partielle peuvent différer des conditions de référence. Les compteurs annuels seuls ne permettent pas d’attribuer l’écart à l’une de ces causes.

> [!METHODE]
> La mesure annuelle de 4,40 est supérieure au COP ponctuel de 3,63. Ce constat est compatible avec un SCOP inférieur au SCOP de référence. Seuls deux indicateurs portant sur la même durée permettent ici de chiffrer l’écart saisonnier.

## Partie C — Comment peut-on installer un éclairage du bassin sportif en toute sécurité ?

Le schéma de l’épreuve distingue le côté réseau à 230 V et le côté immergé à 12 V. On va vérifier les caractéristiques des luminaires, puis suivre le départ qui alimente le transformateur T1.

**Rappel de cours.** En alternatif monophasé, la puissance apparente $S=UI$ s’exprime en voltampères (VA) avec les valeurs efficaces de tension et de courant. La puissance active $P$ s’exprime en watts. Le facteur de puissance est le rapport $P/S$.

### QC.1
> [!INDICATION]
> Placer mentalement le projecteur sur la coupe du DTS5. Lire ensuite le paragraphe consacré à la zone qu’il occupe et relever séparément les deux modes d’alimentation.

#### Solution

Le volume 0 du DTS5 comprend l’intérieur du bassin et les ouvertures accessibles de ses parois. Les projecteurs sont sous la surface de l’eau, donc **dans le volume 0**.

Dans ce volume, le DTS5 limite la tension d’alimentation à **12 V en alternatif** ou à **30 V en continu**. Le type de courant doit donc être identifié avant de comparer la tension du projecteur à la limite correspondante.

**TBTS signifie très basse tension de sécurité.** La source de sécurité qui sépare le circuit des projecteurs du réseau doit se trouver à l’extérieur des volumes 0, 1 et 2 selon le DTS5.

### QC.2
> [!INDICATION]
> Dans le DTS6, vérifier la nature de la tension et lire la puissance d’un seul spot. Dans le DTS7, chercher quel chiffre de l’indice IP renseigne sur l’immersion.

#### Solution

Le spot LED du DTS6 est prévu pour **12 V alternatifs**, soit la limite admise dans le volume étudié. Son indice **IP68** se lit chiffre par chiffre. Le 6 correspond à une étanchéité totale à la poussière. Le 8 concerne l’immersion dans les conditions précisées par le fabricant. Le modèle de piscine répond ainsi aux deux critères examinés.

La puissance active indiquée est de **12 W**. Le calcul de l’exercice suppose un facteur de puissance égal à 1. Sous cette hypothèse, le courant efficace d’un spot vaut

$$I=\frac{P}{U}$$

$$I=\frac{12}{12}\,\mathrm{A}$$

$$\boxed{I=1\,\mathrm{A}}$$

> [!PIEGE]
> Le DTS6 ne précise pas le facteur de puissance du spot. S’il était inférieur à 1, le courant efficace nécessaire pour fournir les mêmes 12 W serait plus élevé. La valeur trouvée repose sur la simplification de l’exercice.

### QC.3
> [!INDICATION]
> Sur le schéma, suivre les conducteurs N, L1, L2 et L3 à travers Q10, puis le seul départ de T1. Repérer l’élément commun aux quatre conducteurs et distinguer les deux indications d’intensité.

#### Solution

**Q10 est un disjoncteur-sectionneur différentiel tétrapolaire.** Il commande la coupure des trois phases et du neutre. Sa fonction de disjoncteur protège les circuits contre les surcharges et les courts-circuits. Sa fonction différentielle détecte un déséquilibre des courants dû à une fuite et contribue à la protection des personnes contre les contacts indirects.

- Le marquage $I_n=10\,\mathrm{A}$ indique le courant assigné, ou calibre, de la protection contre les surintensités.
- Le marquage $I_{\Delta n}=30\,\mathrm{mA}$ indique le courant différentiel résiduel assigné de déclenchement, ou sensibilité différentielle.

**Q100 est un disjoncteur-sectionneur phase et neutre.** Il assure la protection contre les surcharges et les courts-circuits du départ alimentant le primaire de T1. Il permet d’isoler cette branche.

> [!METHODE]
> Un courant de charge circule normalement dans la phase et revient par le neutre sur un départ monophasé. La sensibilité différentielle concerne l’écart entre les courants aller et retour. Elle peut donc être très inférieure au courant assigné du départ.

### QC.4
> [!INDICATION]
> Compter les projecteurs reliés au seul transformateur T1. Identifier de quel côté du transformateur se trouve Q100.

> [!INDICATION]
> Distinguer la puissance demandée par les projecteurs et la puissance nominale inscrite sur T1. La première sert à vérifier la capacité du transformateur, la seconde à déterminer son courant primaire nominal.

#### Solution

**Courant secondaire.** Les 18 projecteurs du bassin sportif se répartissent à égalité entre T1 et T2. Les neuf projecteurs de T1 reçoivent chacun 12 V. Pour ces charges identiques en parallèle, les courants s’ajoutent.

$$I_{T1}=N I$$

$$\boxed{I_{T1}=9\,\mathrm{A}}$$

**Puissance demandée.** La puissance active totale $P_{\mathrm{tot}}=NP$ vaut 108 W. Pour comparer la charge à la valeur de 250 VA du transformateur, on calcule sa puissance apparente au secondaire.

$$S_{\mathrm{charge}}=U_s I_{T1}$$

$$S_{\mathrm{charge}}=12\times9\,\mathrm{VA}$$

$$\boxed{S_{\mathrm{charge}}=108\,\mathrm{VA}}$$

La charge mobilise environ 43 % de la puissance nominale de 250 VA. **T1 est suffisant dans les hypothèses du calcul.**

**Courant primaire nominal.** Le primaire reçoit 230 V. Pour connaître son courant à la charge nominale, on utilise la puissance de la plaque du transformateur.

$$I_p=\frac{S_n}{U_p}$$

$$I_p=\frac{250}{230}\,\mathrm{A}$$

$$\boxed{I_p\simeq1{,}09\,\mathrm{A}}$$

**Choix de Q100.** Dans le tableau « 1 Ph + N » du DTS8, le premier calibre disponible au-dessus de ce courant est 2 A. À cette ligne, seule la colonne « courbe C » comporte une référence. On choisit **MJT702, calibre 2 A, courbe C**.

> [!PIEGE]
> Les 9 A circulent du côté 12 V. Q100 se trouve du côté 230 V. Utiliser les 9 A pour choisir Q100 reviendrait à confondre les deux enroulements.

### QC.5
> [!INDICATION]
> Repartir du projecteur immergé et remonter jusqu’à l’arrivée du réseau. Pour chaque dispositif, préciser le risque traité et la partie de l’installation concernée.

#### Solution

- **Immersion.** L’enveloppe IP68 protège les projecteurs contre la pénétration de l’eau dans les conditions prévues par le fabricant.
- **Contact électrique dans le bassin.** Les transformateurs de sécurité séparent les luminaires du réseau et les alimentent en TBTS sous 12 V alternatifs.
- **Défaut d’isolement en amont des transformateurs.** La fonction différentielle 30 mA de Q10 contribue à la protection des personnes contre les contacts indirects.
- **Surcharge ou court-circuit.** Q10 protège l’alimentation générale. Q100, Q101 et Q102 protègent respectivement les départs de T1, T2 et T3.

**La protection des baigneurs repose au niveau du bassin sur la séparation électrique et la très basse tension.** Les protections en tête et sur les départs complètent ce dispositif côté réseau et permettent de sectionner les circuits.

## Bilan

Trois vérifications permettent de retrouver les principaux résultats du sujet.

- **Comparer au bon seuil.** Une pente de 4,8 % respecte la limite de 5 % et dépasse le seuil de 4 % qui impose un palier tous les 10 m. Dans le DR2, l’égalité au seuil de température maintient la pompe en marche.
- **Fixer le périmètre du bilan.** Les 75 kW de la partie commune concernent trois PAC. Les 90 000 kWh de QB.4 concernent une seule machine. Le SCOP de 4,40 mesuré en 2020 s’obtient avec les deux compteurs du groupe.
- **Suivre les unités.** Diviser 12 276 kWh par 500 kW donne un peu plus de 24 h. Diviser 250 VA par 230 V donne le courant nominal du primaire, celui qui sert au choix de Q100.

Pour s’entraîner, reprendre le DR1 en changeant uniquement l’acquittement, puis le DR2 en plaçant la température du fluide juste de part et d’autre du seuil. Ces deux essais permettent de vérifier le sens d’une négation logique et celui d’une inégalité stricte.
