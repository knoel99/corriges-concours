# Bac technologique STI2D — Boiséo (SIN) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/14787194652feeeecf5a3f8d60c5c008d2dd500b#diff-768f22add96ee6b725f3145ab73c3576b7713ddb00fc4715bedf432bf1d509dd) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable (2I2D), enseignement spécifique Système d’information et numérique (SIN), dure 4 heures. Le sujet porte sur la piscine Boiséo, à La Broque. Il suit les usages de l’établissement depuis l’accès du public jusqu’au chauffage des bassins, puis étudie deux fonctions numériques du complexe.

| Partie de l’épreuve | Temps indicatif et points | Travail demandé |
| --- | --- | --- |
| Commune | 2 h 30 pour 12 points | Traiter les parties 1, 2, 5 et 6. Choisir **une seule** des parties 3 (auvent) et 4 (réseau et alarme). Les deux options sont corrigées ici. |
| Spécifique SIN | 1 h 30 pour 8 points | Traiter A et B sur la température, puis C et D sur l’identification et le comptage des usagers. |

Choisis ton option après avoir repéré les annexes dont tu auras besoin. Les calculs directs de la partie commune, comme le nombre de places PMR ou la puissance totale, se traitent rapidement. Dans le spécifique, réserve du temps pour lire les adresses dans les captures et pour compléter les algorigrammes. Les documents réponses sont tous à rendre avec la copie.

Essaie chaque question avant d’ouvrir une indication. Pour les lectures graphiques et les questions sur les trames, garde le document technique et le document réponse côte à côte.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Le DT1 présente des observations dans le temps. Le diagramme d’exigences du DT2 décrit ce que le projet doit permettre. Garde le repère et l’intitulé de l’exigence quand tu relies une réponse au diagramme.

### Q1.1

> [!INDICATION]
> Identifie la courbe qui représente toutes les noyades accidentelles. Repère les pointes annotées et la zone grisée sur l’axe du temps.

#### Solution

Les pics les plus élevés du DT1 surviennent les **deux premiers week-ends de juillet** et au **début août**, pendant la canicule. Le graphique signale aussi des pics le troisième week-end de juillet et les deuxième et troisième week-ends d’août. Une **canicule de la fin juillet au début août** a marqué cet été 2018.

> [!PIEGE]
> Une courbe décrit toutes les noyades accidentelles et l’autre en extrait les cas mortels. Additionner les deux séries compterait deux fois les cas mortels. Les dates en abscisse sont celles des vendredis, ce qui aide à situer chaque week-end.

### Q1.2

> [!INDICATION]
> Dans le bloc consacré à la communauté de communes, distingue les effectifs du territoire et de la population scolaire.

#### Solution

Le bloc « Communauté de Communes de la Vallée de la Bruche » du DT2 (exigence 1.7.2) indique **3 265 scolaires**.

### Q1.3

> [!INDICATION]
> Cherche l’exigence du DT2 qui précise l’effectif maximal. Compare cette valeur aux bornes de la grille ERP donnée par le sujet.

#### Solution

Le bloc « Affluence » du DT2 fixe la capacité d’accueil à **700 personnes au maximum**. Cette valeur est la borne haute de la tranche de 301 à 700 personnes, d’où le classement en **ERP de catégorie 3**.

### Q1.4

> [!INDICATION]
> Relève les huit exigences directement reliées à « Bassin de vie ». Utilise les sous-exigences pour comprendre l’objectif de chacune.

> [!INDICATION]
> Pour chaque exigence, demande-toi quel effet le diagramme met en avant sur les usagers, l’activité de la vallée ou les ressources et le milieu.

#### Solution

| Catégorie | Exigences rattachées à « Bassin de vie » |
| --- | --- |
| Sociale | **1.1 Nager santé**, avec l’apprentissage, le sport et la détente. **1.3 Accessibilité**, avec le parcours PMR et l’accès à l’eau. **1.8 Gestion de la sécurité**, avec la prévention de l’incendie et de la noyade. |
| Économique | **1.2 Implanté local**, pour réduire les frais de transport en bus. **1.5 Gestion de l’énergie**, pour limiter les dépenses de chauffage et d’éclairage. **1.7 Développement économique**, pour renforcer l’attractivité de la vallée, notamment par l’amplitude d’ouverture de l’établissement. |
| Environnementale | **1.4 Enveloppe**, pour l’insertion dans le paysage et l’adaptation aux aléas naturels. **1.5 Gestion de l’énergie**, pour maîtriser la consommation. **1.6 Respecter les normes sanitaires**, dont le texte vise la réduction de l’impact énergétique et dont découlent les exigences de qualité de l’air et de l’eau. |

> [!METHODE]
> Justifie le classement des exigences qui touchent plusieurs domaines. L’implantation locale facilite l’accès des scolaires et réduit leurs déplacements. La réduction des trajets en bus a aussi un effet environnemental en limitant les émissions. La maîtrise des consommations réduit à la fois les dépenses et les prélèvements sur les ressources. La gestion de la qualité de l’air et de l’eau protège aussi la santé des usagers.

### Q1.5

> [!INDICATION]
> Relie le moment des pics à l’exposition à la baignade, puis cherche quelle action le complexe peut mener auprès des scolaires.

#### Solution

Les week-ends et les fortes chaleurs favorisent la baignade, ce qui accroît l’exposition au risque. Une maîtrise insuffisante de la nage rend les baigneurs plus vulnérables. Boiséo offre aux scolaires un équipement de proximité où **apprendre à nager en sécurité**, ce qui répond à la vocation prioritaire du projet.

Le DT1 situe les pics dans le temps. Le rapprochement avec la fréquentation constitue une explication plausible.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Suis le parcours d’un usager, du parking au pédiluve. Les vérifications portent successivement sur un effectif de places, des longueurs, une pente et une distance parcourue par une roue.

### Q2.1

> [!INDICATION]
> Repère le symbole placé dans chaque emplacement et la flèche qui désigne l’équipement implanté à côté.

#### Solution

Sur le DT3, la signalisation horizontale est un **pictogramme de fauteuil roulant peint au sol** sur chacune des places adaptées. La signalisation verticale associe un **panneau d’interdiction barré en croix** à un **panonceau portant le même pictogramme** pour réserver ces places aux personnes autorisées.

### Q2.2

> [!INDICATION]
> Applique le pourcentage au nombre de places pour véhicules légers. Vérifie ensuite la règle d’arrondi du DT3.

#### Solution

Le DT3 impose au moins 2 % de places adaptées. Sur les 120 places pour véhicules légers, cela donne

$$N_{2\%}=0{,}02\times120$$

$$N_{2\%}=2{,}4$$

L’arrondi réglementaire se fait à l’entier supérieur. Il faut **au moins trois places adaptées**.

> [!PIEGE]
> Le résultat doit satisfaire une borne minimale. Avec deux places adaptées, la proportion serait d’environ 1,67 %, sous le seuil de 2 %.

### Q2.3

> [!INDICATION]
> Mesure séparément un grand côté et un petit côté du rectangle sur le plan à taille d’origine. Applique le rapport d’échelle en gardant la même unité jusqu’à la conversion.

#### Solution

Sur le DT3 reproduit à sa taille d’origine, on mesure entre les bords intérieurs des traits environ $2{,}8\ \mathrm{cm}$ en longueur et $1{,}9\ \mathrm{cm}$ en largeur. À l’échelle $1/180$, la dimension réelle s’obtient par

$$d_{\text{réel}}=180\,d_{\mathrm{plan}}$$

On multiplie par 180 la longueur de $0{,}028\ \mathrm{m}$ et la largeur de $0{,}019\ \mathrm{m}$ mesurées sur le plan.

$$\boxed{L_{\text{réelle}}\approx5{,}04\ \mathrm{m}}$$

$$\boxed{\ell_{\text{réelle}}\approx3{,}42\ \mathrm{m}}$$

> [!METHODE]
> À l’échelle $1/180$, chaque centimètre du plan représente $1{,}80\ \mathrm{m}$ sur le terrain. Sur un PDF, la longueur mesurée à la règle change avec le zoom ou l’ajustement à la taille du papier. Utilise les dimensions de la page à 100 % ou étalonne la mesure sur une cote lisible du même plan.

### Q2.4

> [!INDICATION]
> Compare la longueur puis la largeur à leurs deux seuils respectifs dans le DT3.

#### Solution

La longueur mesurée est supérieure au minimum de $5{,}00\ \mathrm{m}$. La largeur mesurée est supérieure au minimum de $3{,}30\ \mathrm{m}$. **Les deux dimensions respectent l’extrait de l’arrêté du 20 avril 2017 donné au DT3.**

### Q2.5

> [!INDICATION]
> Suis la zone 3 dans le sens parking vers entrée. Utilise les flèches de cote pour associer chaque altitude à la bonne extrémité.

> [!INDICATION]
> Le pourcentage est le dénivelé rapporté à la distance horizontale, multiplié par 100. Observe aussi les altitudes aux deux extrémités de la zone 4.

#### Solution

La zone 3 s’étend sur $9{,}16\ \mathrm{m}$. On relève $325{,}18\ \mathrm{m}$ à son pied et $325{,}62\ \mathrm{m}$ à son sommet.

$$p=100\frac{h_{\mathrm{haut}}-h_{\mathrm{bas}}}{L_{\mathrm{horizontale}}}$$

$$p=100\frac{325{,}62-325{,}18}{9{,}16}$$

La pente vaut **environ 4,8 %** et respecte la limite ordinaire de 5 % du DT3. La zone 4 garde la même altitude de $325{,}62\ \mathrm{m}$ à ses deux extrémités. Elle constitue **le palier de repos en haut de la zone 3 et au pied de la zone 5**.

Le dénivelé de la zone 3 est de $0{,}44\ \mathrm{m}$. Le DT3 prévoit un palier à chaque extrémité d’un plan incliné et, à partir de 4 % de pente, un palier tous les 10 m. Avec $9{,}16\ \mathrm{m}$ de long, la zone 3 atteint son palier haut avant cette distance.

### Q2.6

> [!INDICATION]
> Relève la cote dans le sens du passage. Calcule la distance au sol correspondant à un tour de la roue arrière, puis à deux tours.

#### Solution

Le pédiluve mesure **4,29 m**. En roulement sans glissement, la distance parcourue pour deux tours d’une roue de diamètre $D$ est

$$d_{\text{2 tours}}=2\pi D$$

$$d_{\text{2 tours}}\approx3{,}83\ \mathrm{m}$$

La longueur de $4{,}29\ \mathrm{m}$ est supérieure à cette distance. **Le passage permet aux roues de faire au moins deux tours complets.**

> [!METHODE]
> Le diamètre de 610 mm mesure $0{,}610\ \mathrm{m}$. Pour un tour, le périmètre s’écrit $\pi D$. Le quotient entre la longueur du pédiluve et le périmètre donne ici environ $2{,}24$ tours.

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

L’option étudie un effort axial. En compression simple, la contrainte moyenne est le quotient de l’intensité de l’effort par l’aire de la section de matière. Le DT4 donne le modèle de chargement et la limite élastique de l’acier.

### Q3.1

> [!INDICATION]
> Suis le trajet des efforts à partir de la surface de toiture indiquée dans le DT4. Quelle pièce reçoit ces efforts et où les transmet-elle ?

#### Solution

Le poteau **soutient la partie de l’auvent qui lui est attribuée et transmet ses charges au sol**. Il reprend le poids des éléments et la charge de neige sur la surface $S$ du DT4.

### Q3.2

> [!INDICATION]
> Place les deux actions mécaniques aux extrémités du poteau et regarde dans quel sens elles agissent le long de son axe.

#### Solution

L’effort du toit sur le poteau est dirigé vers le bas selon l’axe du tube. La réaction à son pied s’exerce en sens opposé. Le poteau est sollicité en **compression axiale**.

### Q3.3

> [!INDICATION]
> Convertis séparément le poids et la charge de neige par mètre carré en forces appliquées au poteau.

> [!INDICATION]
> Pour obtenir l’effort de calcul, utilise les coefficients de la combinaison du DT4 sur les forces obtenues.

#### Solution

$$G=gS$$

$$\boxed{G\approx9{,}73\ \mathrm{kN}}$$

$$S_n=s_nS$$

$$\boxed{S_n\approx15{,}64\ \mathrm{kN}}$$

Les valeurs sont calculées sur $34{,}76\ \mathrm{m^2}$ avec $g=0{,}28\ \mathrm{kN\cdot m^{-2}}$ et $s_n=0{,}45\ \mathrm{kN\cdot m^{-2}}$. La combinaison pondérée donne

$$F=1{,}35G+1{,}5S_n$$

$$\boxed{F\approx36{,}6\ \mathrm{kN}}$$

> [!METHODE]
> Les charges en $\mathrm{kN\cdot m^{-2}}$ deviennent des forces en $\mathrm{kN}$ après multiplication par les mètres carrés de toiture. Garde les valeurs intermédiaires avec leur précision de calcul jusqu’à la combinaison pondérée.

### Q3.4

> [!INDICATION]
> Utilise l’aire de la section de métal indiquée dans le DT4. Mets la contrainte calculée et la limite élastique dans la même unité avant d’en faire le rapport.

#### Solution

Pour une section $A$ de $2\,703\ \mathrm{mm^2}$ et un effort imposé de $37\,000\ \mathrm{N}$, la contrainte de compression en valeur absolue vaut

$$\lvert\sigma\rvert=\frac{F}{A}$$

$$\boxed{\lvert\sigma\rvert\approx13{,}7\ \mathrm{MPa}}$$

Avec la limite élastique $R_e$ de $235\ \mathrm{MPa}$, le coefficient de sécurité est

$$s=\frac{R_e}{\lvert\sigma\rvert}$$

$$\boxed{s\approx17{,}2}$$

La contrainte est inférieure à la limite d’élasticité. **Le tube satisfait le critère de résistance en compression du DT4.**

> [!METHODE]
> Convertis les kilonewtons en newtons et conserve les millimètres carrés. L’unité $\mathrm{N\cdot mm^{-2}}$ équivaut au mégapascal. Le rapport de deux contraintes est sans unité.

## Partie 4 — Comment contrôler l’accès à la piscine Boiséo ?

L’option mobilise deux modèles. Le masque IPv4 fixe la partie commune des adresses sur le réseau local. En logique combinatoire, un produit désigne un ET et une somme désigne un OU.

### Q4.1

> [!INDICATION]
> Applique le masque à une adresse déjà fournie pour repérer les octets du réseau. Pour chaque équipement à renseigner, choisis une valeur d’hôte libre.

#### Solution

Le masque `255.255.255.0` indique que les trois premiers octets identifient le réseau. On lit donc le préfixe `200.128.10` dans l’adresse `200.128.10.1` du routeur sur le DR1. Voici une proposition d’adresses distinctes, qui évite celles déjà affectées au routeur, au serveur et au poste caisse 2.

| Case du DR1 | Adresse proposée |
| --- | --- |
| Poste gestion 1 | `200.128.10.10` |
| Poste gestion bassin - piscine | `200.128.10.51` |
| Poste caisse 1 | `200.128.10.19` |
| Tourniquet 1 | `200.128.10.30` |
| Tourniquet 2 | `200.128.10.31` |

Le choix du poste gestion bassin - piscine reprend l’adresse lue dans la trame de B.1. Pour tester une autre proposition sur le DR1, compare chaque octet d’hôte aux valeurs déjà utilisées et aux deux valeurs réservées.

### Q4.2

> [!INDICATION]
> Compte les adresses disponibles pour les machines, puis les équipements déjà présents sur le DR1. Prends en compte les adresses réservées au réseau et à la diffusion.

#### Solution

Le dernier octet peut prendre 256 valeurs. La valeur 0 est réservée à l’adresse du réseau et 255 à la diffusion. Les huit équipements déjà raccordés sur le DR1 occupent huit des adresses utilisables.

$$N_{\mathrm{ajout}}=2^8-2-8$$

$$\boxed{N_{\mathrm{ajout}}=246}$$

Un routeur occupe une adresse sur son interface locale, au même titre que le serveur en utilise une pour ses échanges. Ils entrent donc dans le compte des adresses occupées du schéma simplifié.

### Q4.3

> [!INDICATION]
> Repère les deux cas de passage dans un sens opposé à celui demandé.

> [!INDICATION]
> Calcule d’abord les deux produits logiques de la parenthèse. Examine ensuite l’effet du trait au-dessus de `AA`.

#### Solution

L’alarme est active si un sens opposé à celui demandé est détecté et si l’alarme est non acquittée.

$$\mathrm{ALARME}=\bigl(\mathrm{SD}\cdot\mathrm{SED}+\mathrm{ED}\cdot\mathrm{SSD}\bigr)\cdot\overline{\mathrm{AA}}$$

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

Par exemple, dans la troisième ligne, la sortie est demandée et le sens d’entrée détecté, d’où un produit `SD·SED` qui vaut 1. Compare cette ligne à la septième, qui décrit le même passage avec un acquittement actif.

### Q4.4

> [!INDICATION]
> Pars des opérations portant sur deux entrées à l’intérieur de la parenthèse. Associe ensuite une porte à chacune des opérations restantes.

#### Solution

Les symboles `&` et `≥1` représentent les portes ET et OU. Le triangle en sortie du bloc `1` indique l’inversion de `AA`.

```text
 SD ─┐
     [&]───┐
SED ─┘     │
           [≥1]───┐
 ED ─┐     │      │
     [&]───┘      [&]── ALARME
SSD ─┘            │
 AA ──[1]▷────────┘
```

> [!METHODE]
> Le dernier ET applique l’acquittement aux deux cas d’erreur de sens réunis par le OU.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine Boiséo et gérer le chauffage des bassins ?

La surface disponible fixe l’énergie solaire reçue. Le rendement donne la fraction utilisable pour chauffer l’eau. La commande de la pompe à chaleur travaille sur une différence de températures mesurées.

### Q5.1

> [!INDICATION]
> Repère les limites des deux zones exploitables en couleur et relève les deux cotes de chacune. Le changement d’orientation d’un rectangle sur le plan ne change pas son aire.

#### Solution

Les deux surfaces exploitables délimitées dans le DT5 sont des rectangles. La terrasse 1 mesure $23{,}79\ \mathrm{m}$ sur $10{,}48\ \mathrm{m}$. La terrasse 2 mesure $15{,}07\ \mathrm{m}$ sur $8{,}25\ \mathrm{m}$.

$$S_t=L_1\ell_1+L_2\ell_2$$

$$S_t=(23{,}79\times10{,}48+15{,}07\times8{,}25)\ \mathrm{m^2}$$

$$S_t=373{,}6467\ \mathrm{m^2}$$

La surface exploitable est donc d’environ **374 m²**.

Les deux produits donnent respectivement $249{,}3192\ \mathrm{m^2}$ et $124{,}3275\ \mathrm{m^2}$ avant arrondi. Le total correspond à l’aire exploitable délimitée par le DT5.

### Q5.2

> [!INDICATION]
> Trouve la colonne du rayonnement quotidien sur une surface horizontale. Quelle ligne donne la moyenne sur l’ensemble de l’année ?

#### Solution

La ligne « Annuel » de la colonne « Rayonnement solaire quotidien - horizontal » du DT6 donne

$$\boxed{I_{\mathrm{moy}}=3{,}05\ \mathrm{kWh\cdot m^{-2}\cdot jour^{-1}}}$$

L’unité du tableau se lit en kilowattheures reçus sur un mètre carré pendant une journée. Le rayonnement varie avec les mois. La valeur annuelle résume leur effet sur une journée moyenne.

### Q5.3

> [!INDICATION]
> Pars de l’énergie reçue par un mètre carré chaque jour. Passe à l’étendue totale en utilisant les deux valeurs imposées dans cette question.

#### Solution

Avec l’irradiance $I$ et la surface $S_t$ imposées par la question, l’énergie quotidienne incidente est

$$W_{\mathrm{tq}}=I S_t$$

$$W_{\mathrm{tq}}=(3\times350)\ \mathrm{kWh\cdot jour^{-1}}$$

$$\boxed{W_{\mathrm{tq}}=1\,050\ \mathrm{kWh\cdot jour^{-1}}}$$

> [!METHODE]
> Vérifie l’unité par le produit. Les mètres carrés de la surface compensent le facteur par mètre carré de la donnée solaire. Il reste une énergie par jour.

### Q5.4

> [!INDICATION]
> Exprime le rendement sous forme décimale. Applique-le à la quantité d’énergie incidente indiquée dans la question.

#### Solution

On applique le rendement $\eta$ de 80 % à l’énergie incidente de $1\,000\ \mathrm{kWh\cdot jour^{-1}}$ imposée ici.

$$W_{\mathrm{psth}}=\eta W_{\mathrm{tq}}$$

$$\boxed{W_{\mathrm{psth}}=800\ \mathrm{kWh\cdot jour^{-1}}}$$

### Q5.5

> [!INDICATION]
> Reformule la règle sur la différence entre la température du caloporteur et celle du bassin.

> [!INDICATION]
> Adapte cette règle au losange déjà imprimé, qui commence par `Tcps >`. Décide dans quelle branche tombe l’égalité.

#### Solution

Dans le DR2, lire $T_b$, puis $T_{\mathrm{cps}}$. Compléter le losange par le test

$$\boxed{T_{\mathrm{cps}}>T_b+50\,{}^\circ\mathrm{C}}$$

| Branche du DR2 | Consigne de chauffage par la pompe à chaleur |
| --- | --- |
| OUI, à droite | `ChPC = « ARRÊT »` |
| NON, en bas | `ChPC = « MARCHE »` |

Les deux branches rebouclent vers la lecture des températures. Le solaire thermique est utilisé en permanence dans ce mode de régulation et le gaz sert à la mise en chauffe initiale selon le DR2.

> [!PIEGE]
> Pour un bassin à 28 °C, le seuil est 78 °C côté caloporteur. À 78 °C exactement, la pompe reste en marche, puisque le test du losange porte sur un dépassement strict.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

Une puissance est une énergie fournie par unité de temps. Un bilan de puissances décrit le fonctionnement à un instant donné. Le chauffage initial demande de calculer une énergie et la durée nécessaire pour la fournir.

### Q6.1

> [!INDICATION]
> Repère les trois apports dans la branche « Gestion de l’énergie » du diagramme. Examine pour chacun s’il provient directement d’une ressource naturelle ou s’il résulte d’une conversion.

#### Solution

| Source dans le DT2 | Primaire ou secondaire | Origine renouvelable ou non renouvelable |
| --- | --- | --- |
| Rayonnement solaire | Primaire | Renouvelable |
| Gaz naturel | Primaire | Non renouvelable |
| Électricité | Secondaire, obtenue par conversion | Dépend des sources primaires utilisées pour la produire. Le DT2 ne précise pas leur répartition. |

> [!METHODE]
> Le caractère primaire ou secondaire décrit le mode d’obtention de l’énergie. Le caractère renouvelable décrit la ressource d’origine. Une électricité issue du rayonnement solaire et une électricité obtenue à partir du gaz sont toutes deux secondaires. Leurs ressources d’origine diffèrent.

### Q6.2

> [!INDICATION]
> Compare les apports selon leur disponibilité sur place et les ressources qu’il faut consommer pour obtenir de la chaleur.

#### Solution

**Le solaire thermique est à utiliser en priorité**. Il chauffe l’eau à partir d’une ressource renouvelable disponible sur place et réduit le recours au gaz et à l’électricité lorsque l’ensoleillement le permet.

Le DT6 montre que l’apport solaire fluctue au cours de l’année. La priorité au solaire laisse donc une place à l’appoint quand l’apport est insuffisant.

### Q6.3

> [!INDICATION]
> Repère la puissance thermique fournie par chaque ensemble lorsque tous fonctionnent. La donnée des pompes à chaleur porte sur l’ensemble des trois unités.

#### Solution

Les trois puissances thermiques s’additionnent lorsque les équipements fonctionnent simultanément.

$$P_{\mathrm{MAX}}=P_{\mathrm{sol}}+P_{\mathrm{PAC}}+P_{\mathrm{ch,max}}$$

$$P_{\mathrm{MAX}}=(45+75+700)\ \mathrm{kW}$$

$$\boxed{P_{\mathrm{MAX}}=820\ \mathrm{kW}}$$

### Q6.4

> [!INDICATION]
> Retranche du besoin nominal ce que fournissent déjà le solaire et les PAC. La puissance maximale de la chaudière fixe ensuite la réserve.

#### Solution

Le solaire et les PAC fournissent ensemble $120\ \mathrm{kW}$. La chaudière assure le complément sur le besoin nominal de $300\ \mathrm{kW}$.

$$P_{\mathrm{ch}}=P_{\mathrm{nom}}-P_{\mathrm{sol}}-P_{\mathrm{PAC}}$$

$$\boxed{P_{\mathrm{ch}}=180\ \mathrm{kW}}$$

$$P_{\mathrm{Marge}}=P_{\mathrm{ch,max}}-P_{\mathrm{ch}}$$

$$\boxed{P_{\mathrm{Marge}}=520\ \mathrm{kW}}$$

Le bilan de cette question porte sur le besoin nominal annoncé pour les bassins et les locaux. En Q5.5, le DR2 décrit la régulation des bassins avec la pompe à chaleur. Les deux calculs s’appuient sur leurs conditions respectives.

### Q6.5

> [!INDICATION]
> Transforme le volume des bassins en masse et calcule la différence entre les deux températures. Utilise ensuite la relation fournie et convertis son résultat en kilowattheures.

#### Solution

Les $660\ \mathrm{m^3}$ d’eau représentent une masse de $660\,000\ \mathrm{kg}$. L’élévation de température vaut $16\,{}^\circ\mathrm{C}$, de 12 à 28 °C.

$$W_{\mathrm{th}}=mC_p\Delta\theta$$

$$W_{\mathrm{th}}=(660\,000\times4\,185\times16)\ \mathrm{J}$$

$$\boxed{W_{\mathrm{th}}=44\,193\,600\,000\ \mathrm{J}}$$

Un kilowattheure représente $3{,}6\times10^6\ \mathrm{J}$. On divise donc la valeur en joules par ce facteur.

$$\boxed{W_{\mathrm{th}}=12\,276\ \mathrm{kWh}}$$

> [!METHODE]
> Un kilowatt vaut $1\,000\ \mathrm{J\cdot s^{-1}}$ et une heure vaut $3\,600\ \mathrm{s}$. Le produit donne $3\,600\,000\ \mathrm{J}$ pour $1\ \mathrm{kWh}$.

### Q6.6

> [!INDICATION]
> Écris la relation entre énergie, puissance constante et durée. Pour un résultat en heures, pars de l’énergie en kilowattheures.

#### Solution

Avec une puissance disponible de $500\ \mathrm{kW}$ supposée constante, la durée de chauffe théorique vaut

$$\Delta t=\frac{W_{\mathrm{th}}}{P}$$

$$\Delta t=\frac{12\,276}{500}\ \mathrm{h}$$

$$\boxed{\Delta t\approx24{,}6\ \mathrm{h}}$$

La chaudière de $700\ \mathrm{kW}$ **répond au besoin de puissance lors de la mise en chauffe initiale**. Sa puissance permet d’accélérer la montée en température lorsque davantage de puissance est disponible pour les bassins.

> [!PIEGE]
> La puissance nominale de la chaudière et la puissance effectivement disponible pour chauffer les bassins apparaissent toutes deux dans l’énoncé. Le calcul de durée utilise la puissance disponible de 500 kW. La partie décimale de $24{,}552\ \mathrm{h}$ correspond à environ 33 minutes.

## Partie A — Comment mesurer la température de l’eau des bassins ?

Le DS18B20 mesure la température et transmet un mot numérique. Vérifie d’abord ses caractéristiques et les liaisons électriques, puis distingue l’ordre d’arrivée des octets de leur poids dans ce mot.

### QA.1

> [!INDICATION]
> Retrouve dans la liste « Fonctionnalités » une donnée pour chacune des quatre exigences. Pour la précision, vérifie sur quelle plage elle est garantie.

#### Solution

| Exigence | Extrait du DTS1 et vérification |
| --- | --- |
| Alimentation à 5 V | « Plage de tension : de 3,0 V à 5,5 V ». La plage inclut 5 V. |
| Mesure de 5 à 60 °C | « Mesure des températures de -55°C à +125°C ». La plage requise est incluse. |
| Précision de ±0,5 °C | « Précision ±0,5°C de -10°C à +85°C ». Elle est garantie sur toute la plage de 5 à 60 °C. |
| Conversion en moins de 1 s | « Convertit la température 12 bits en mot numérique en 750 ms (max.) ». Ce délai maximal est inférieur à 1 s. |

**Les quatre exigences sont satisfaites.**

### QA.2

> [!INDICATION]
> Associe les trois broches à leurs fonctions dans le DTS1. Suis aussi la résistance déjà reliée au +5 V sur le DRS1 pour retrouver le nœud de données.

#### Solution

| Broche du DS18B20 à trois broches | Raccordement sur le DRS1 |
| --- | --- |
| 1 — GND | Borne GND de l’unité de traitement. |
| 2 — DQ | Entrée `I-O_03` et extrémité libre de la résistance de rappel de $4{,}7\ \mathrm{k\Omega}$. |
| 3 — VDD | Borne +5 V de l’unité de traitement, commune avec l’autre extrémité de la résistance. |

> [!METHODE]
> La résistance de rappel tire la ligne DQ vers le +5 V lorsqu’aucun dispositif ne l’impose au niveau bas. Son extrémité libre et l’entrée choisie doivent être sur le même nœud que DQ. Une masse commune donne la même référence électrique aux deux appareils.

### QA.3

> [!INDICATION]
> À partir des exemples du DTS1, détermine comment passer d’un mot hexadécimal à une température positive.

> [!INDICATION]
> Pour la ligne donnée en degrés, fais la conversion inverse. Un chiffre hexadécimal correspond à quatre positions binaires.

#### Solution

Pour les températures positives du tableau, on reconstitue la valeur entière $N$ du mot de 16 bits à partir des deux octets.

$$N=256\,\mathrm{data}[1]+\mathrm{data}[0]$$

Le codage du DTS1 donne $T=N/16$ en degrés Celsius. Réciproquement, la valeur entière correspondant à $27\,{}^\circ\mathrm{C}$ est $27\times16$, soit 432.

| Température | data[1] en binaire | data[0] en binaire | Mot en hexadécimal |
| --- | --- | --- | --- |
| **+31,5 °C** | `0000 0001` | `1111 1000` | `01F8` |
| **+27,0 °C** | `0000 0001` | `1011 0000` | `01B0` |
| **+22,5 °C** | `0000 0001` | `0110 1000` | `0168` |

Pour le premier mot, `F8` vaut 248 en décimal et l’octet fort ajoute 256. Diviser 504 par 16 donne $31{,}5\,{}^\circ\mathrm{C}$. Sur la troisième ligne, `68` vaut 104 et l’octet fort porte le total à 360, d’où $22{,}5\,{}^\circ\mathrm{C}$.

> [!METHODE]
> Sur les mots négatifs du DTS1, le bit de poids fort est à 1. Pour obtenir l’entier signé, on retranche $2^{16}$ à la valeur lue sans signe avant de diviser par 16. Les trois lignes à compléter correspondent ici à des mots positifs.

### QA.4

> [!INDICATION]
> Relève dans le DTS1 la commande qui lance la mesure et la commande qui lit le résultat. Repère le poids respectif des deux octets dans la formule du DRS1.

#### Solution

1. Envoyer **`44h`** (« Convert T »).
2. Attendre 1 s.
3. Envoyer **`BEh`** (« Read Scratchpad »), puis lire `data[0]` et `data[1]` dans cet ordre.
4. Compléter le calcul de la température en degrés Celsius par

   $$T=16\,\mathrm{data}[1]+\frac{\mathrm{data}[0]}{16}$$

5. Appeler le sous-programme d’affichage et recommencer l’acquisition.

> [!PIEGE]
> `data[0]` arrive en premier parce que c’est l’octet de poids faible. Dans le calcul, `data[1]` garde le plus grand poids. Si l’algorigramme est implanté dans un langage à division entière, une division réelle par 16 préserve les fractions de degré.

## Partie B — Comment transmettre la valeur de la température sur l’écran d’affichage de la piscine via le réseau informatique local ?

La requête ICMP permet d’identifier les deux extrémités de l’échange et de mesurer un aller-retour. La valeur affichée vient d’une autre capture, celle du paquet contenant le texte HTML.

### QB.1

> [!INDICATION]
> Utilise le DTS2 pour retrouver les positions des champs « source » et « destination ». Lis ensuite ces positions dans la requête du DRS2.

> [!INDICATION]
> Les étiquettes de ligne donnent l’adresse du premier octet. Pour un repère comme `1A`, déplace-toi sur la ligne `0010` jusqu’à la colonne A.

#### Solution

On repère les champs selon les positions hexadécimales du DTS2. Dans la requête du DRS2, l’émetteur est le poste de gestion et le destinataire est l’unité de traitement.

| Client | MAC lue dans la trame | Octets IPv4 en hexadécimal | IPv4 en décimal pointé |
| --- | --- | --- | --- |
| Source — poste de gestion | `6h` à `Bh` → **`E8:9A:8F:61:84:BD`** | `1Ah` à `1Dh` → `C8 80 0A 33` | **`200.128.10.51`** |
| Destination — unité de traitement | `0h` à `5h` → **`00:50:C2:3E:71:93`** | `1Eh` à `21h` → `C8 80 0A 64` | **`200.128.10.100`** |

> [!METHODE]
> Conserve les octets de MAC en hexadécimal. Pour convertir chaque octet de l’adresse IPv4 en décimal, multiplie la valeur du chiffre hexadécimal de gauche par 16 et ajoute celle du chiffre de droite. Par exemple, `33h` vaut trois fois 16 plus 3, soit 51. Pour l’adresse IPv4 de destination, le champ commence en fin de ligne `0010` et se termine au début de `0020`.

### QB.2

> [!INDICATION]
> Associe chaque demande d’écho à la réponse qui suit. Calcule un écart de temps par paire et vérifie l’unité avant la comparaison.

#### Solution

Pour chaque paire, on soustrait l’heure de la requête à celle de la réponse.

$$\Delta t=t_{\text{réponse}}-t_{\text{requête}}$$

| Paire | Requête (s) | Réponse (s) | Délai (ms) |
| --- | --- | --- | --- |
| 1 | 30,337888 | 30,341651 | **3,763** |
| 2 | 31,338833 | 31,342251 | **3,418** |
| 3 | 32,340860 | 32,344057 | **3,197** |
| 4 | 33,342951 | 33,346833 | **3,882** |

**Les quatre délais sont inférieurs à 10 ms.**

Pour la première paire, le résultat de la soustraction est $0{,}003763\ \mathrm{s}$. Le passage aux millisecondes multiplie cette valeur numérique par 1 000. Le seuil s’applique à chaque paire, donc même le plus grand des quatre délais doit être inférieur à 10 ms.

### QB.3

> [!INDICATION]
> Sépare le numéro de ligne et le numéro de colonne dans chaque adresse hexadécimale. Pense au changement de ligne après une colonne F.

#### Solution

Sur le DRS2, entourer `2B` en colonne F de la ligne `0180`, puis `32 36 2E 30` dans les colonnes 0 à 3 de la ligne `0190`. Les cinq octets de la plage demandée sont **`2B 32 36 2E 30`**.

La plage est inclusive. On prend une case en fin de ligne et quatre cases au début de la suivante. Ce décompte permet de contrôler qu’on a bien entouré les cinq octets demandés.

### QB.4

> [!INDICATION]
> Dans la table ASCII, lis successivement le caractère de chaque octet repéré en B.3. Conserve le signe et le séparateur décimal.

#### Solution

| Octet hexadécimal | `2B` | `32` | `36` | `2E` | `30` |
| --- | --- | --- | --- | --- | --- |
| Caractère ASCII | `+` | `2` | `6` | `.` | `0` |

La plage indiquée donne `+26.0`, soit **+26,0 °C**, valeur illustrée sur l’écran du sujet. Dans l’extrait HTML, l’octet suivant, à l’adresse `194`, vaut `36` et ajoute le chiffre `6`. Le nombre écrit dans le champ complet est donc **+26,06 °C**.

Dans la trame, le texte `+26.06` est suivi d’un espace puis de l’entité HTML `&deg;` et de la lettre `C`. L’indication de la plage borne la lecture demandée à cinq caractères.

## Partie C — Comment contrôler l’accès à la piscine à l’aide de cartes RFID ?

Les huit bits d’un octet portent une valeur. Un message peut aussi contenir des bits de début, de fin et de contrôle. Le DTS3 indique l’ordre de transmission des bits de données.

### QC.1

> [!INDICATION]
> Convertis la longueur de l’identifiant en bits. Détermine ensuite le nombre de mots binaires possibles avec cette longueur fixe.

#### Solution

Un identifiant de quatre octets contient 32 bits, chacun ayant deux valeurs possibles.

$$N_{\mathrm{ID}}=2^{4\times8}$$

$$N_{\mathrm{ID}}=4\,294\,967\,296$$

Ce nombre dépasse les 10 000 abonnements et les 550 personnes présentes au maximum. **Le codage permet d’attribuer suffisamment d’identifiants distincts.**

Une carte reste attribuée à son titulaire lorsque celui-ci est absent. Les abonnements mobilisent des identifiants indépendamment des présences.

### QC.2

> [!INDICATION]
> Utilise les repères de l’oscillogramme pour isoler les huit créneaux de données.

> [!INDICATION]
> Repère dans DTS3 le poids du premier bit reçu. Réécris le mot dans l’ordre habituel et groupe les bits par quatre pour le convertir.

#### Solution

Les huit créneaux de données de l’oscillogramme, lus dans l’ordre temporel, donnent `1 0 1 1 1 1 0 0`. Le poids faible est transmis en premier. En écriture usuelle, du poids fort vers le poids faible, on obtient **`0011 1101`**, soit **`3D`** en hexadécimal. C’est le deuxième octet de l’identifiant `2A 3D 8D D7`.

Le groupe de poids fort `0011` donne `3` et le groupe de poids faible `1101` donne `D`. Les cinq bits de données à 1 et le bit de contrôle à 0 forment un total impair sur cet oscillogramme, ce qui est incompatible avec la mention « parité paire » du DTS3. Le bit de contrôle reste en dehors de l’octet demandé.

## Partie D — Comment comptabiliser et gérer les entrées sorties de la piscine ?

Les deux voies du codeur sont déphasées. Le sens du mouvement se lit en observant la voie B au moment d’une transition de la voie A. Le bilan des passages commande ensuite les admissions.

### QD.1

> [!INDICATION]
> Sur le chronogramme du sens entrée, regarde quelle voie atteint en premier un même type de front. Inverse cet ordre pour le sens sortie.

> [!INDICATION]
> Sur le DRS3, conserve les fronts donnés de A. Utilise le décalage lu sur le chronogramme d’entrée pour placer les fronts de B entre ceux de A.

#### Solution

En sortie, la voie **B est en retard d’un quart de période** sur la voie A. En reprenant la voie A du DRS3, on place le front montant de B au milieu de chaque créneau haut de A et le front descendant de B au milieu du créneau bas qui suit.

| Instant repéré sur A | A après cet instant | B après cet instant |
| --- | --- | --- |
| Front montant | 1 | **0** |
| Milieu du niveau haut | 1 | 1 |
| Front descendant | 0 | 1 |
| Milieu du niveau bas | 0 | 0 |

Au début du tracé du DRS3, le premier niveau bas de A est déjà visible. B est d’abord haut et descend un quart de période avant le premier front montant de A.

> [!METHODE]
> Sur le chronogramme d’entrée, le front montant de B arrive un quart de période avant celui de A et B est haut quand A monte. En sortie, B est déjà à l’état bas quand A monte. Son front descendant a eu lieu un quart de période plus tôt. Un échantillon de B au bon instant suffit donc à distinguer les deux sens.

### QD.2

> [!INDICATION]
> Sépare le signal qui déclenche l’interruption du signal lu par cette interruption. Suis le losange de l’algorigramme pour associer chaque niveau lu à la mise à jour de `Personnes`.

#### Solution

Sur un front montant de la voie A, reliée à la broche 2, l’interruption lit la voie B sur la broche 3. Un niveau 1 indique une entrée et un niveau 0 une sortie.

```cpp
int VoieA = 2;
int VoieB = 3;
int Personnes;
int etat;

void setup()
{
    pinMode(VoieB, INPUT);
    attachInterrupt(digitalPinToInterrupt(VoieA), FrontMontantVoieA, RISING);
}

void loop()
{
}

void FrontMontantVoieA()
{
    etat = digitalRead(VoieB);
    if (etat == 1)
    {
        Personnes = Personnes + 1;
    }
    else
    {
        Personnes = Personnes - 1;
    }
}
```

Dans le DRS3, il faut remplacer la coquille `INTPUT` par `INPUT` pour configurer la broche en entrée. L’appel à `digitalPinToInterrupt(VoieA)` fixe le déclenchement sur la broche 2. La broche 3 mentionnée par erreur dans un commentaire imprimé sert à lire le niveau de B.

### QD.3

> [!INDICATION]
> Repère dans le texte le premier effectif pour lequel l’accès est refusé. Place le test avant de choisir les blocs d’affichage et d’admission de chaque branche.

#### Solution

Placer en tête la lecture de la valeur de `Personnes`. Inscrire `Personnes ≥ 550` dans le losange.

| Branche du DRS4 | Premier bloc | Deuxième bloc |
| --- | --- | --- |
| OUI, à droite | Affichage **« COMPLET »** | **Admissions refusées** |
| NON, en bas | Affichage du nombre de personnes présentes | **Admissions autorisées** |

Après chaque branche, revenir à la lecture de `Personnes`.

> [!METHODE]
> Vérifie la valeur juste en dessous du seuil et la valeur au seuil. À 549, l’affichage indique le nombre de personnes et une admission reste possible. À 550, l’affichage devient « COMPLET ». La boucle refait le test à chaque mise à jour, ce qui permet de rouvrir les admissions après une sortie.

## Bilan

- **Comparer une mesure à une exigence.** Lis la grandeur et son unité dans le document, indique les conditions de mesure, puis compare à la limite. Fais-le pour l’échelle du parking, la pente et le nombre de tours de roue en Q2.3 à Q2.6.
- **Calculer un bilan thermique.** Passe d’une énergie solaire par unité de surface à une énergie totale, puis applique le rendement. Passe de l’énergie de chauffage à la durée avec la puissance disponible. Reprends Q5.3, Q5.4, Q6.5 et Q6.6 en écrivant les unités à chaque transition.
- **Décoder des données.** Repère d’abord les positions des octets. Dans un mot de capteur, applique leur poids. Dans un champ HTML, donne à chaque octet son caractère ASCII. Dans le chronogramme RFID, tiens compte de l’ordre de transmission des bits. Compare QA.3, QB.3 et QC.2.
- **Commander à partir d’une condition.** Teste les deux branches du losange et la valeur exacte du seuil. Pour un comptage par interruption, identifie également le signal qui déclenche l’événement et celui dont tu lis l’état. Reprends Q5.5, QD.2 et QD.3.
