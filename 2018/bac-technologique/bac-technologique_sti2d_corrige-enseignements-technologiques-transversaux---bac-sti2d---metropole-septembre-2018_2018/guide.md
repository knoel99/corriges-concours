# Bac technologique STI2D — Corrigé — Enseignements technologiques transversaux - Bac STI2D - Métropole septembre 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_corrige-enseignements-technologiques-transversaux---bac-sti2d---metropole-septembre-2018_2018/guide.md) |

## Présentation du sujet

L’épreuve du 12 septembre 2018 (coefficient 8) comporte **29 questions en 4 h**, réparties en deux parties indépendantes. La calculatrice est autorisée. Le dossier comprend 16 documents techniques (DT) et 9 documents réponses (DR) à joindre à la copie.

- **Partie 1, 1 h conseillée.** La Glazboard est une planche de stand up paddle. Pour juger sa conception, on compare les impacts du lin et du verre, puis on étudie ce qui change quand on compacte le noyau en fin de vie.
- **Partie 2, 3 h conseillées.** À Paimpont, des bâtiments anciens accueillent le musée « La Porte des secrets ». On vérifie d’abord le dispositif de billetterie, puis on choisit un chauffage commun à plusieurs bâtiments et des planchers adaptés à deux zones du musée.

Le ticket, le diagramme des exigences et le tableau des charges permettent de répondre rapidement aux Q2.3, Q2.6 et Q2.19. Réserver du temps aux bilans thermiques. Leur difficulté tient aux changements de périmètre entre une salle, le musée et le réseau communal.

## Partie 1 — Stand up paddle

**Rappel de cours.** Une analyse du cycle de vie (ACV) suit un produit depuis l’obtention des matières premières jusqu’à leur traitement en fin de vie. Pour comparer deux produits qui rendent le même service, on examine séparément les indicateurs d’impact. La première partie se limite à l’âme, à la peau et au noyau du flotteur.

### Q1.1

> [!INDICATION]
> Sur le DT1, partir des constituants du flotteur et remonter chaque branche jusqu’à la matière première. Repérer les lieux indiqués à côté des symboles d’usines.

> [!INDICATION]
> Sur le DR1, distinguer le lieu de fabrication de la zone de distribution. Le paragraphe qui précède la Q1.3 précise ce que deviennent les constituants séparés.

#### Solution

L’âme de la Glazboard est en cellulose issue du bois. La peau associe des fibres de lin à une résine époxy biosourcée à 50 %. Le noyau est une mousse de polystyrène expansé, ou PSE. Le pétrole reste donc présent dans la chaîne de fabrication.

Voici le DR1 complété, avec la planche standard comme point de comparaison.

- **Matières premières.** La Glazboard associe des végétaux européens (bois et lin) et du pétrole. Les filières de la planche standard utilisent du pétrole et du sable aux États-Unis et en Afrique du Sud.
- **Fabrication.** La Glazboard est fabriquée en France et la planche standard aux États-Unis.
- **Distribution.** Le marché indiqué est l’Europe pour la Glazboard et les États-Unis pour le modèle standard.
- **Utilisation.** Dans les deux cas, l’impact est considéré comme nul à cette étape.
- **Fin de vie.** Après séparation, le polystyrène de la Glazboard est recyclé et ses parties en lin ou en cellulose sont compostées. Le modèle standard est incinéré et produit des déchets ultimes.

> [!PIEGE]
> « Biosourcée à 50 % » qualifie la résine. Ce pourcentage ne renseigne ni sur la fraction végétale de la planche entière ni sur la proportion recyclable.

### Q1.2

> [!INDICATION]
> Lire le graphique axe par axe. Pour chaque impact, chercher laquelle des deux courbes est la plus proche du centre.

> [!INDICATION]
> Pour interpréter le cas particulier de l’eutrophisation, suivre dans le DT2 le trajet d’un nutriment depuis un champ jusqu’à l’eau.

#### Solution

La courbe en pointillés du lin reste plus près du centre sur **huit axes sur neuf**. Cela concerne la perte de biodiversité, le réchauffement, la destruction de la couche d’ozone, la toxicité humaine, l’écotoxicité aquatique et terrestre, l’oxydation photochimique et l’acidification. **Le lin présente donc le profil le plus favorable pour les fibres de la peau : la Glazboard est le produit le moins impactant sur ces critères.**

Sur l’axe de **l’eutrophisation**, la courbe du lin s’étend plus loin que celle du verre. Le lin provient d’une culture agricole. Les engrais apportent de l’azote dont une fraction peut être entraînée vers les eaux par ruissellement ou lessivage. Or la disponibilité de l’azote limite habituellement la croissance des algues. Un excès favorise leur prolifération et perturbe le milieu aquatique, comme dans l’exemple des algues vertes du DT2.

> [!METHODE]
> Un graphique en étoile permet de repérer les avantages et les inconvénients par critère. Sans pondération, on ne peut pas additionner ces indicateurs pour obtenir une note environnementale globale.

### Q1.3

> [!INDICATION]
> Quelle limite le camion atteint-il en premier pour chaque forme du PSE, le volume de la caisse ou la charge utile ?

> [!INDICATION]
> Calculer la masse correspondant à la caisse pleine dans les deux cas. Quand elle dépasse la charge utile, repartir de la masse autorisée pour calculer le volume réellement occupé.

#### Solution

**Rappel de cours.** La masse volumique est la masse par unité de volume, soit $\rho=m/V$. Avec une masse volumique en kg/m³ et un volume en m³, on obtient une masse en kilogrammes. Le camion de 32 t ne peut emporter que **24 t de matière**, soit 24 000 kg.

**PSE non compacté.** Si la caisse est pleine, on a

$$
\begin{aligned}
m &= \rho V_{\max} \\
  &= 16\times92\ \mathrm{kg} \\
  &= 1\,472\ \mathrm{kg}.
\end{aligned}
$$

Le camion contient seulement 1,472 t de PSE quand les 92 m³ sont occupés. Le volume limite le chargement.

**PSE broyé et compacté.** Remplir les 92 m³ donnerait $300\times92$ kg, soit 27,6 t. Cette fois, on atteint la charge utile avant d’avoir rempli la caisse. Il faut calculer le volume de 24 t de PSE compacté.

$$
\begin{aligned}
V &= \frac{m_{\text{utile}}}{\rho} \\
  &= \frac{24\,000}{300}\ \mathrm{m^3} \\
  &= 80\ \mathrm{m^3}.
\end{aligned}
$$

```text
DR2 — PSE          Masse volumique  Masse chargée  Volume
-----------------  ---------------  -------------  ------
Non compacté              16 kg/m³        1,472 t   92 m³
Broyé et compacté        300 kg/m³           24 t   80 m³
```

Le rapport des chargements vaut $24/1{,}472$, soit environ 16,3. **Pour collecter 24 t, un seul chargement compacté suffit, contre 17 trajets chargés sans compactage**, le dernier étant partiel.

> [!PIEGE]
> Le rapport des masses volumiques surestime le gain par camion. Dans le deuxième cas, 12 m³ restent vides car toute la charge utile est déjà embarquée.

### Q1.4

> [!INDICATION]
> Le facteur de conversion correspond à une tonne sur une distance donnée. Combien de fois cette distance est-elle parcourue sur chaque trajet ?

> [!INDICATION]
> Traiter séparément les tronçons. Le chargement moyen change au passage chez le recycleur.

#### Solution

Le facteur de 0,0125 tonne équivalent pétrole correspond à 50 tonnes-kilomètres. Pour une masse $m$ en tonnes parcourant une distance $d$ en kilomètres, l’impact en tep vaut

$$I = m\,\frac{d}{50}\times0{,}0125.$$

**Du centre de tri au recycleur**, le camion chargé à 24 t parcourt huit fois 50 km.

$$
\begin{aligned}
I_1 &= 24\times\frac{400}{50}\times0{,}0125\ \mathrm{tep} \\
    &= 2{,}40\ \mathrm{tep}.
\end{aligned}
$$

**Du recycleur au site de fabrication**, il transporte en moyenne 20 t sur treize fois 50 km.

$$
\begin{aligned}
I_2 &= 20\times\frac{650}{50}\times0{,}0125\ \mathrm{tep} \\
    &= 3{,}25\ \mathrm{tep}.
\end{aligned}
$$

Le second trajet, plus long, a l’impact le plus élevé malgré un chargement plus léger. Sur les deux trajets décrits, on obtient

$$
\begin{aligned}
I_{\text{total}} &= I_1+I_2 \\
                 &= \boxed{5{,}65\ \mathrm{tep}}.
\end{aligned}
$$

> [!METHODE]
> On peut vérifier le calcul en additionnant d’abord les 9 600 et 13 000 tonnes-kilomètres des deux trajets. Le facteur de conversion commun s’applique alors une seule fois à leur somme.

### Q1.5

> [!INDICATION]
> Reprendre un argument sur la peau de la planche et un autre sur son noyau en fin de vie. Préciser jusqu’où ces résultats permettent de répondre au problème de départ.

#### Solution

**La démarche d’écoconception de la Glazboard est justifiée sur les critères examinés.** Pour la peau, le remplacement des fibres de verre par du lin améliore huit indicateurs environnementaux sur neuf. L’eutrophisation liée à la culture du lin reste à surveiller.

La séparation des constituants ouvre deux voies de valorisation, le compostage des parties en lin et en cellulose et le recyclage du PSE. À masse de PSE collectée égale, le broyage et le compactage limitent fortement le nombre de trajets.

Le bilan de 5,65 tep chiffre les deux transports décrits. Il faudrait une comparaison de consommations avant et après compactage pour chiffrer l’économie réalisée. De même, aucune mesure comparative de glisse ou de tenue mécanique n’est fournie pour établir l’équivalence des performances nautiques.

## Partie 2 — Bâtiment éco-durable

**Gestion du flux de visiteurs.** On suit un groupe de l’achat des billets à l’ouverture du portail, puis on vérifie comment les postes partagent l’état des séances.

### Q2.1

> [!INDICATION]
> Relever dans le DT4 les horaires qui s’appliquent au mois d’août. Convertir chacune des deux durées d’ouverture en minutes.

> [!INDICATION]
> Compter les créneaux complets sur chaque plage horaire, puis utiliser la taille maximale d’un groupe indiquée dans le DT3.

#### Solution

Le matin, de 9 h 40 à 11 h 40, on dispose de 2 h. L’après-midi, l’horaire d’été s’applique et la plage va de 14 h à 17 h, soit 3 h. On prend 11 h 40 et 17 h comme fins des plages.

```text
Plage         Durée  Créneaux de 20 min  Places
----------  -------  ------------------  ------
Matin       120 min                   6     120
Après-midi  180 min                   9     180
Journée     300 min                  15     300
```

Avec $n$ séances et $p$ places par séance, on obtient

$$
\begin{aligned}
N_{\max} &= n\,p \\
         &= 15\times20 \\
         &= 300.
\end{aligned}
$$

**Le musée peut accueillir au maximum 300 visiteurs par jour en août.**

> [!PIEGE]
> Chaque visiteur parcourt les cinq scènes avec le même billet. Multiplier le nombre d’entrées par cinq compterait plusieurs fois les mêmes personnes.

### Q2.2

> [!INDICATION]
> Mettre en regard les tâches du personnel dans le DT4 et les fonctions du logiciel dans le DT5. Pour chaque fonction retenue, expliquer quel problème concret elle résout lors d’une journée complète.

#### Solution

La billetterie doit gérer jusqu’à **300 entrées réparties sur 15 séances**, chacune limitée à 20 personnes. Plusieurs fonctions de la solution d’IREC répondent à ces contraintes.

- **Compter les visiteurs par séance.** L’accueil peut signaler une séance complète et proposer un autre créneau.
- **Vendre au guichet et imprimer un billet individuel codé.** La borne lit le numéro sans saisie manuelle à chaque passage, ce qui facilite les départs toutes les 20 minutes.
- **Suivre les opérations de caisse en temps réel.** L’identification des utilisateurs permet au responsable de retrouver une vente ou une correction, même en période d’affluence.

**Le choix d’IREC est justifié** à la fois par la maîtrise de l’effectif et par la rapidité du traitement individuel des billets.

### Q2.3

> [!INDICATION]
> Examiner les signes placés de part et d’autre des chiffres sous le code-barres du DT6. Comparer leur rôle aux principes de codage du DT7.

#### Solution

Sous les barres du billet, on lit `*351010036352*`. Deux astérisques délimitent le numéro. D’après le DT7, ces caractères de début et de fin identifient le **Code 39**.

### Q2.4

> [!INDICATION]
> Commencer par reconnaître le caractère de début à l’aide de sa ligne dans le DR3. Les deux chiffres recherchés le suivent immédiatement.

> [!INDICATION]
> Lors de la lecture de gauche à droite, compter les espaces blancs aussi bien que les barres noires. Isoler l’espace qui sépare deux caractères.

#### Solution

On lit successivement une barre noire puis un espace blanc, et on termine sur la cinquième barre noire. Les rangs impairs correspondent donc aux barres et les rangs pairs aux espaces. On écrit L pour « large » et E pour « étroit ».

```text
Rang       1  2  3  4  5  6  7  8  9
---------  -  -  -  -  -  -  -  -  -
Chiffre 3  L  E  L  L  E  E  E  E  E
Chiffre 5  L  E  E  L  L  E  E  E  E
```

Les deux lignes à reporter sont **3 → `LELLEEEEE`** et **5 → `LEELLEEEE`**. Pour le 3, les éléments larges occupent les rangs 1, 3 et 4. Pour le 5, ils occupent les rangs 1, 4 et 5.

> [!METHODE]
> Chaque ligne doit compter neuf éléments et exactement trois L. Pour contrôler la lecture, on peut retrouver le couple 35 vers la fin du numéro et comparer les deux motifs à ceux du début.

### Q2.5

> [!INDICATION]
> Convertir toutes les longueurs en millimètres. Sur le DR4, la distance au capteur se lit horizontalement et la hauteur par rapport à son axe se lit verticalement.

> [!INDICATION]
> Dessiner le code-barres comme un segment centré sur l’axe. Pour chacune des deux épaisseurs, observer la marge dont dispose ce segment si le visiteur rapproche le billet.

#### Solution

La distance au capteur est de 7 cm, soit **70 mm**. Le code-barres mesure 2 cm, soit 20 mm de haut. Comme il est centré, on en place 10 mm de chaque côté de l’axe. Sur le DR4, le segment a pour abscisse 70 mm et s’étend de −10 à +10 mm.

- **Bande fine de 0,2 mm.** Le champ lu sur le DR4 s’étend d’environ 70 à 140 mm pour ce segment. Le ticket est à la limite la plus proche du capteur.
- **Bande fine de 0,3 mm.** La plage s’étend d’environ 40 à 190 mm. Le ticket reste dans le champ si sa distance varie légèrement.

Avec les bandes de 0,2 mm, un ticket un peu trop proche peut être mal lu. Le visiteur doit alors le représenter, ce qui retarde le passage du groupe. **On retient 0,3 mm** pour disposer d’environ 30 mm de marge vers le capteur et de 120 mm en s’en éloignant.

> [!PIEGE]
> Une lecture effectuée sur la frontière du champ peut réussir. C’est l’absence de marge de positionnement qui rend ce réglage pénalisant.

### Q2.6

> [!INDICATION]
> Dans le DR5, chercher le bloc qui décrit l’information perçue par le visiteur. Lire le texte de l’exigence avant de relever son identifiant.

#### Solution

Le visiteur doit connaître les places encore disponibles lorsqu’il se présente devant l’entrée. Sur le DR5, il faut **entourer en bleu le bloc supérieur droit, 25.2.1.1 « Avertir de l’état des séances »**. L’écran fournit cette information visuelle en temps réel.

### Q2.7

> [!INDICATION]
> Suivre une vente au guichet. Quels équipements doivent tenir compte de cette nouvelle place occupée ?

> [!INDICATION]
> Pour la classe historique d’une adresse IPv4, examiner le premier octet. Pour la taille du sous-réseau effectivement utilisé, compter les bits à 1 du masque.

#### Solution

La billetterie met à jour le nombre de places dès qu’une entrée est vendue. Le poste du directeur sert à superviser la fréquentation et celui de l’office de tourisme permet de suivre les séances. L’écran affiche au public les horaires et les disponibilités. **Réunir les trois ordinateurs et l’écran sur le même réseau local** facilite l’échange direct de ces données et leur mise à jour simultanée.

**Rappel de cours.** Dans la classification historique, une adresse dont le premier octet est compris entre 192 et 223 appartient à la classe C. L’adresse `192.168.150.128` commence par 192. Elle relève donc de la **classe C**.

Le masque indiqué, `255.255.255.128`, contient trois octets entièrement à 1 et un bit supplémentaire à 1. Il fixe un préfixe de **25 bits**, d’où la notation `192.168.150.128/25`.

> [!PIEGE]
> La classe donne une information historique sur l’adresse. Pour savoir quels postes appartiennent au même sous-réseau, il faut utiliser le masque fourni, y compris le premier bit de son dernier octet.

### Q2.8

> [!INDICATION]
> Pour convertir un octet, attribuer aux huit positions les poids 128, 64, 32, 16, 8, 4, 2 et 1. Décomposer chaque valeur décimale en somme de ces poids.

> [!INDICATION]
> Superposer les bits de l’adresse et du masque. L’opération ET conserve un bit de l’adresse lorsque le bit du masque vaut 1.

#### Solution

Le DT3 donne `192.168.150.201` pour le directeur. Le dernier octet se décompose en $128+64+8+1$. Les positions correspondantes donnent `11001001`.

```text
Décimal  Poids retenus     Binaire
-------  ----------------  --------
    192  128 + 64          11000000
    168  128 + 32 + 8      10101000
    150  128 + 16 + 4 + 2  10010110
    201  128 + 64 + 8 + 1  11001001
    255  Tous              11111111
    128  128               10000000
```

Le ET donne 1 uniquement si les deux bits superposés valent 1. Les trois premiers octets sont intégralement conservés. Sur le dernier, seul le bit de poids 128 est conservé.

```text
Poste      11000000.10101000.10010110.11001001
Masque     11111111.11111111.11111111.10000000
ET         11000000.10101000.10010110.10000000
```

La dernière ligne redonne **`192.168.150.128`**, qui est le réseau imposé. Le poste du directeur appartient bien au sous-réseau et sa partie hôte, `1001001`, n’est ni entièrement nulle ni entièrement à 1. **La configuration est valide.**

### Q2.9

> [!INDICATION]
> Compter les zéros du masque pour déterminer le nombre de bits modifiables. Repérer les deux combinaisons réservées avant de choisir des adresses.

#### Solution

Une adresse IPv4 comporte 32 bits. Les 25 premiers sont fixés par le préfixe. Les 7 bits qui restent donnent $2^7$ combinaisons, soit 128 adresses.

- Avec tous les bits d’hôte à 0, on retrouve le réseau `192.168.150.128`.
- Avec tous ces bits à 1, on obtient l’adresse de diffusion `192.168.150.255`.

On réserve ces deux valeurs.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-25}-2 \\
                 &= \boxed{126}.
\end{aligned}
$$

Les adresses utilisables s’étendent de **`192.168.150.129` à `192.168.150.254`**, bornes comprises. Le masque est `255.255.255.128` pour les quatre équipements. Voici une attribution possible.

```text
Équipement          Adresse IPv4     Statut
------------------  ---------------  ------------------
Directeur           192.168.150.201  Imposée par le DT3
Billetterie         192.168.150.202  Proposée
Office de tourisme  192.168.150.203  Proposée
Écran               192.168.150.204  Proposée
```

> [!METHODE]
> Pour vérifier le nombre d’adresses d’une plage fermée, soustraire les derniers octets puis ajouter 1. Ici, $254-129+1$ redonne bien 126. Le directeur est compris dans cette capacité totale.

### Q2.10

> [!INDICATION]
> Reconstituer le parcours d’un visiteur depuis l’achat du billet. Distinguer l’information affichée, la décision d’ouvrir le portail et la possibilité d’intervention de l’accueil.

#### Solution

**La borne, l’écran et les postes en réseau répondent aux contraintes de fréquentation.** Le numéro lu par la borne rattache le billet à sa séance. Le comptage automatique accélère le contrôle, renseigne les trois postes et permet d’afficher les places libres pour chaque horaire.

Le portail peut s’ouvrir sur présentation d’un billet valide dans les cinq minutes qui précèdent la séance, tant que le groupe ne dépasse pas 20 personnes. Il reste fermé dès que la séance commence. L’accueil conserve une commande manuelle prioritaire. On peut ainsi enchaîner les groupes à 20 minutes d’intervalle en contrôlant leur effectif.

> [!METHODE]
> Si 20 visiteurs passent à la même borne en cinq minutes, chacun dispose en moyenne de 15 secondes. Une seconde lecture du ticket empiète sur ce temps.

## Partie 2 (suite) — Étude du confort thermique

L’étude passe des apports d’une salle en avril au bilan annuel du musée, puis au dimensionnement de la chaufferie commune.

**Rappel de cours.** La puissance mesure un débit d’énergie. À puissance constante, $E=P\,t$. Des watts multipliés par des heures donnent des wattheures. Un kilowattheure vaut 1 000 Wh.

### Q2.11

> [!INDICATION]
> Construire la durée quotidienne de fonctionnement d’un appareil à partir des heures d’ouverture et des deux quarts d’heure. Lire ensuite le nombre de jours ouverts dans la colonne d’avril du DT8.

> [!INDICATION]
> Les deux cases manquantes de la colonne « Matériel » ont la même valeur. Pour identifier le local le plus émissif, revenir à chaque ligne et additionner les deux sources de chaleur.

#### Solution

**Un vidéoprojecteur.** Les 15 min avant l’ouverture et les 15 min après la fermeture représentent ensemble une demi-heure par jour. Le DT8 compte 25,71 jours d’ouverture en avril, d’après le rythme de six jours sur sept.

$$
\begin{aligned}
t_{\text{jour}} &= \left(5+\frac{15+15}{60}\right)\ \mathrm{h} \\
                &= 5{,}5\ \mathrm{h} \\
t_{\text{avril}} &= 5{,}5\times25{,}71\ \mathrm{h} \\
                 &= 141{,}405\ \mathrm{h}.
\end{aligned}
$$

Pour le vidéoprojecteur de 250 W de l’espace d’interprétation 1, on obtient

$$
\begin{aligned}
E_{\text{vidéo}} &= P\,t_{\text{avril}} \\
                 &= 250\times141{,}405\ \mathrm{Wh} \\
                 &= 35\,351{,}25\ \mathrm{Wh}.
\end{aligned}
$$

Chaque vidéoprojecteur dégage **environ 35,35 kWh**. Les deux cases du DT8 sont en Wh. On y inscrit donc 35 351 Wh chacune, à l’unité près.

**Tout le matériel.** En conservant les valeurs en Wh avant arrondi, les lignes non nulles du DT8 donnent les contributions suivantes.

```text
Locaux                           Matériel en avril (Wh)
-------------------------------  ----------------------
Accueil et boutique                              59 786
Forum et salle pédagogique                   2 × 25 714
Espaces d’interprétation 1 et 2           2 × 35 351,25
Reprographie                                     15 429
Administration                                   95 657
Total                                         293 002,5
```

L’apport du matériel est donc de **293 kWh environ** pour avril.

**Comparaison des locaux.** Après ajout de l’éclairage, deux locaux arrivent presque à égalité.

```text
Local                      Matériel (Wh)  Éclairage (Wh)  Ensemble (Wh)
-------------------------  -------------  --------------  -------------
Espace d’interprétation 2      35 351,25         278 031     313 382,25
Administration                    95 657         215 469        311 126
```

**L’espace d’interprétation 2 arrive en tête avec environ 313,38 kWh.** L’éclairage en fournit près de 89 %, comme le montre le rapport $278\,031/313\,382{,}25$.

> [!PIEGE]
> L’administration a le plus fort apport de matériel. Le classement change lorsque l’on ajoute l’éclairage. Le total mensuel du matériel et le total par local répondent à deux questions différentes.

### Q2.12

> [!INDICATION]
> Dans le DT9, se placer à l’intersection de la ligne de l’espace d’interprétation 1 et de la colonne d’avril. Pendant quelle durée les visiteurs sont-ils réellement présents ?

#### Solution

La chaleur **sensible** dégagée par les personnes contribue à l’élévation de la température de la salle. Le DT9 indique en moyenne 10 visiteurs présents pendant 5 h par jour. Chacun dégage 108 W.

$$
\begin{aligned}
P_{\text{groupe}} &= nP_{\text{personne}} \\
                  &= 10\times108\ \mathrm{W} \\
                  &= 1\,080\ \mathrm{W}.
\end{aligned}
$$

L’occupation dure $5\times25{,}71$ heures sur le mois, soit 128,55 h. L’énergie correspondante vaut

$$
\begin{aligned}
E_{\text{visiteurs}} &= P_{\text{groupe}}\,t_{\text{présence}} \\
                     &= 1\,080\times128{,}55\ \mathrm{Wh} \\
                     &= 138\,834\ \mathrm{Wh} \\
                     &\approx \boxed{139\ \mathrm{kWh}}.
\end{aligned}
$$

> [!PIEGE]
> Les deux quarts d’heure de préparation et d’arrêt concernent le matériel. De même, les 20 places d’une séance complète en août ne donnent pas l’occupation moyenne d’une salle en avril.

### Q2.13

> [!INDICATION]
> Classer les flux selon leur origine. Lesquels dégagent de la chaleur à l’intérieur des locaux ? Quel apport provient de l’extérieur ?

> [!INDICATION]
> Écrire le bilan en considérant que le chauffage fournit ce qui manque pour atteindre le besoin brut. Pour mesurer le rôle des seuls apports internes, choisir le besoin avant toute déduction comme référence.

#### Solution

Sur la période de chauffage, du 1er octobre au 20 mai, les personnes, le matériel et l’éclairage apportent de l’énergie au musée. Leurs contributions annuelles sont déjà données.

$$
\begin{aligned}
A_{\text{int}} &= A_{\text{personnes}}+A_{\text{matériel}}+A_{\text{éclairage}} \\
               &= (3\,007+2\,061+6\,886)\ \mathrm{kWh} \\
               &= 11\,954\ \mathrm{kWh}.
\end{aligned}
$$

Le soleil fournit séparément 4 300 kWh. Dans le modèle du sujet, ces apports sont utilisables pour compenser une partie des pertes.

$$
\begin{aligned}
B_{\text{chauffage}} &= B_{\text{brut}}-A_{\text{int}}-A_{\text{solaire}} \\
                     &= (74\,535-11\,954-4\,300)\ \mathrm{kWh} \\
                     &= \boxed{58\,281\ \mathrm{kWh}}.
\end{aligned}
$$

La part des seuls apports internes dans le besoin initial vaut

$$
\begin{aligned}
p_{\text{int}} &= \frac{A_{\text{int}}}{B_{\text{brut}}} \\
               &= \frac{11\,954}{74\,535} \\
               &\approx 16{,}0\ \%.
\end{aligned}
$$

**Les apports internes couvrent environ un sixième du besoin brut.** Si le chauffage fournissait aussi cette énergie, les salles occupées risqueraient de dépasser la température de consigne. Les aérer pour les refroidir dissiperait alors de la chaleur inutilement produite.

> [!METHODE]
> Vérifier le bilan en additionnant ce que fournissent le chauffage, les sources internes et le soleil. On doit retrouver les 74 535 kWh initiaux. Les résultats d’avril sont déjà compris dans les valeurs annuelles.

### Q2.14

> [!INDICATION]
> Suivre le sens des flèches sur le DT10. Déterminer si les 535 222 kWh sont mesurés avant ou après les pertes du réseau et des chaudières.

#### Solution

Les 535 222 kWh annuels sont les besoins utiles de **l’ensemble des bâtiments** pour les locaux et l’eau chaude sanitaire. Le rendement global est le rapport de l’énergie utile reçue à l’énergie primaire fournie par les combustibles.

$$\eta=\frac{E_{\text{utile}}}{E_{\text{primaire}}}$$

Pour remonter de la sortie à l’entrée du système, on isole le dénominateur.

$$
\begin{aligned}
E_{\text{primaire}} &= \frac{E_{\text{utile}}}{\eta} \\
                    &= \frac{535\,222}{0{,}81}\ \mathrm{kWh/an} \\
                    &\approx \boxed{660\,768\ \mathrm{kWh/an}}.
\end{aligned}
$$

La différence représente environ 125 546 kWh de pertes par an dans la chaufferie et le réseau.

> [!METHODE]
> Avec un rendement inférieur à 1, il faut fournir plus d’énergie à l’entrée qu’on n’en récupère à la sortie. Ce contrôle permet de choisir entre multiplication et division.

### Q2.15

> [!INDICATION]
> Sur le DT11, suivre la courbe noire commune aux deux graphiques. Lire son point le plus haut puis l’abscisse du point où elle rejoint l’axe horizontal.

#### Solution

**Rappel de cours.** La monotone de chauffage range les puissances demandées par ordre décroissant. Pour une puissance donnée, l’abscisse de l’intersection avec la courbe donne le nombre d’heures où la demande atteint ou dépasse cette puissance.

La courbe part de **330 kW**, puissance maximale à couvrir. Elle atteint zéro au bout de **5 100 h de fonctionnement annuel**. Les deux graphiques représentent les mêmes besoins avec deux choix de chaudière.

> [!PIEGE]
> Les valeurs nominales des chaudières sont indiquées par des traits horizontaux. La puissance de pointe du bâtiment se lit sur la courbe des besoins.

### Q2.16

> [!INDICATION]
> Pour chaque chaudière bois, repérer les deux limites de fonctionnement sur le DT11. Examiner les portions de la courbe situées au-dessus de la puissance nominale et en dessous de la puissance minimale.

> [!INDICATION]
> Dans quelle situation l’appoint doit-il fournir seulement un complément ? Quand doit-il reprendre la totalité de la demande ?

#### Solution

Une chaudière à bois fonctionne mal à très faible charge. Dans le modèle du DT11, elle s’arrête sous sa puissance minimale. Les hachures montrent la part de la demande qu’elle assure.

**Solution 1.** La puissance nominale de 350 kW dépasse la pointe de 330 kW. La courbe atteint le seuil minimal de 100 kW vers 4 000 h. L’appoint doit pouvoir reprendre toute la demande dès ce seuil, donc fournir jusqu’à **100 kW**.

$$
\begin{aligned}
t_{\text{appoint 1}} &= t_{\text{total}}-t_{350} \\
                     &= (5\,100-4\,000)\ \mathrm{h} \\
                     &= 1\,100\ \mathrm{h}.
\end{aligned}
$$

**Solution 2.** La chaudière de 200 kW peut fonctionner jusqu’au seuil de 50 kW, atteint vers 4 800 h. La courbe dépasse sa puissance nominale pendant environ 1 000 h. À la pointe, l’appoint doit apporter la différence.

$$
\begin{aligned}
P_{\text{appoint 2}} &= P_{\max}-P_{\text{bois}} \\
                     &= (330-200)\ \mathrm{kW} \\
                     &= 130\ \mathrm{kW}.
\end{aligned}
$$

En dessous de 50 kW, l’appoint travaille seul pendant les 300 h restantes. Sa durée annuelle de fonctionnement s’élève donc à **1 300 h**. On peut alors compléter le DR6.

```text
DR6         Chaudière bois  Durée/an  Appoint         Durée/an
----------  --------------  --------  -------  ---------------
Solution 1          350 kW   4 000 h   100 kW          1 100 h
Solution 2          200 kW   4 800 h   130 kW  1 000 h + 300 h
```

**La chaudière de 200 kW fonctionne 800 h de plus dans sa plage utile.** Son seuil plus bas lui permet de couvrir davantage d’heures de demande modérée, sans dégrader la combustion.

> [!PIEGE]
> Dans la solution 2, les deux chaudières fonctionnent ensemble pendant 1 000 h. Pour retrouver les heures de service de la chaufferie, compter ces heures une fois. On obtient 4 800 h avec la chaudière bois, dont 1 000 h avec appoint, puis 300 h d’appoint seul.

### Q2.17

> [!INDICATION]
> Commencer par vérifier la puissance disponible lors des pointes et la possibilité de chauffer à faible demande. Ensuite, choisir au moins trois critères de comparaison dans le DT12.

> [!INDICATION]
> Lorsqu’une proposition associe deux combustibles, regrouper leurs coûts et leurs émissions. Distinguer le montant des travaux du temps de retour sur investissement.

#### Solution

**Je choisis la proposition 2 du DT12.** Elle associe une chaudière à plaquettes de bois de 200 kW et la chaudière au fioul existante du foyer, de 150 kW. Les 130 kW du DR6 expriment le besoin maximal d’appoint. L’appareil disponible de 150 kW suffit donc en pointe et peut prendre le relais à faible demande.

- **Temps de retour sans subvention.** Les 11,4 ans de la proposition 2 constituent le minimum du tableau. Il faut 15,9 ans pour la proposition 1 et 55,7 ans pour la proposition 4.
- **Travaux.** La proposition 2 nécessite 103 800 € HT. Les travaux coûtent 205 600 € HT dans la proposition 4 et 185 148 € HT dans la proposition 5.
- **Combustibles.** Le bois coûte 14 758 € et le fioul 3 287 € par an, soit **18 045 € HT** au total. Pour la proposition 1, les postes de 12 843 € et 9 030 € représentent ensemble 21 873 € HT par an.
- **Émissions.** Le bois et le fioul produisent respectivement 8 et 13,7 t de CO₂ par an. Le cumul de **21,7 t par an** est inférieur aux 44,6 t de la proposition 1 et aux 50,1 t de la proposition 3.

Les propositions 4 et 5 émettent moins de CO₂, avec 8,6 t par an chacune. La proposition 4 laisse toutefois les faibles demandes sans appoint dans le modèle du DT11. Pour la proposition 5, le temps de retour dépasse 100 ans. **La proposition 2 concilie couverture des besoins, baisse des émissions par rapport aux propositions 1 et 3 et retour rapide sur l’investissement.**

> [!METHODE]
> Le DT12 imprime 22 545 € HT par an pour la proposition 2 et 26 373 € pour la 1, mais ces totaux ne sont pas la somme des postes. En ajoutant les 7 500 € de frais annuels aux combustibles, on trouve respectivement 25 545 € et 29 373 €. L’écart reste de 3 828 € par an en faveur de la proposition 2, et le classement ne change pas.

### Q2.18

> [!INDICATION]
> Relier les trois décisions de l’étude. Comment éviter de trop chauffer une salle occupée, comment alimenter plusieurs bâtiments et comment faire face aux variations de la demande ?

#### Solution

Dans le musée, visiteurs, personnel, éclairage et équipements de scénographie apportent ensemble **16 % du besoin brut**. En tenant compte de ces apports et du soleil, il reste **58 281 kWh par an** à fournir. Ajuster le chauffage en fonction de l’occupation et de la mise en service des équipements permet de maintenir la température de consigne sans surchauffe.

La chaufferie commune alimente le chauffage et l’eau chaude sanitaire de plusieurs bâtiments. Elle limite le recours aux chaudières individuelles à gaz ou au fioul. La monotone montre que la puissance demandée varie fortement, jusqu’à 330 kW en pointe.

**Le bois assure le chauffage courant avec 200 kW.** La chaudière au fioul de 150 kW conservée au foyer complète cette puissance par grand froid et prend le relais par temps doux lorsque la combustion du bois deviendrait mauvaise. Le temps de retour annoncé est de **11,4 ans**.

## Partie 2 (suite) — Étude des planchers hauts du rez-de-chaussée du musée

Deux zones appellent deux décisions. Au-dessus de la boutique, on cherche à conserver le chêne existant. Au-dessus de l’accueil, les poutres dégradées imposent une autre ossature. Dans les deux cas, il faut vérifier la résistance des pièces et les déplacements du plancher en service.

### Q2.19

> [!INDICATION]
> Dans le DT14, classer le local selon l’usage du niveau porté par le plancher. Choisir la colonne dont l’unité correspond à une charge répartie sur une surface.

#### Solution

Le plancher situé au-dessus de la boutique porte une salle de musée. Elle relève de la catégorie C3, celle des espaces où les personnes peuvent circuler librement. On relève la charge surfacique $q_k$.

```text
Référence                Charge répartie       Occupation
-----------------------  ---------------  ---------------
DT14, salle de musée C3          4 kN/m²  1,5 personne/m²
DT13, bureau d’études          2,5 kN/m²    1 personne/m²
```

La charge retenue est inférieure de 1,5 kN/m² à la valeur préconisée. Le DT14 admet une adaptation à condition de la justifier. **Le comptage aux bornes doit donc permettre de limiter l’occupation simultanée à une personne par mètre carré** dans le cadre du projet.

La constitution de groupes de 20 personnes au plus va dans ce sens et améliore la visibilité des scènes. Il faut encore tenir compte de la surface de chaque zone et éviter que plusieurs groupes s’y accumulent.

> [!PIEGE]
> Le nombre de billets vendus sur une journée ne donne pas la charge instantanée du plancher. De plus, la charge d’exploitation inclut aussi le mobilier et les équipements mobiles.

### Q2.20

> [!INDICATION]
> Sur le DR7, suivre la courbe en pointillés d’un appui à l’autre. Où l’écart vertical avec le trait plein est-il le plus grand ?

#### Solution

**Rappel de cours.** La flèche est le déplacement transversal d’une section de la poutre par rapport à sa position initiale. Sur le DR7, la poutre repose sur deux appuis de même niveau et le chargement est réparti symétriquement.

Le déplacement vertical est nul aux appuis et maximal au milieu. On trace **à mi-portée une flèche verticale dirigée vers le bas**, du trait plein au point le plus bas de la courbe en pointillés. On la cote $f$.

```text
A ───────────────────┬─────────────────── B   avant chargement
   ·                 │ f               ·
       ·             │             ·
            ·   ·    ▼    ·   ·               sous charge
```

La flèche se mesure en millimètres. Les flèches de charge dessinées au-dessus de la poutre représentent, elles, des forces.

### Q2.21

> [!INDICATION]
> Relever la portée efficace dans le DT13 et la convertir dans l’unité utilisée pour les limites. Repérer laquelle des deux règles protège les cloisons et les faux plafonds.

> [!INDICATION]
> Pour chaque ligne du DR8, comparer la valeur calculée à sa propre limite. Un seul dépassement suffit à écarter une solution.

#### Solution

La portée efficace de 5,90 m donne $L=5\,900\ \mathrm{mm}$. Cette valeur est commune aux deux planchers. La première règle porte sur le déplacement total.

$$
\begin{aligned}
f_{\text{totale, adm}} &= \frac{L}{200} \\
                       &= \frac{5\,900}{200}\ \mathrm{mm} \\
                       &= \boxed{29{,}5\ \mathrm{mm}}.
\end{aligned}
$$

La seconde limite le déplacement susceptible d’endommager les éléments fragiles fixés sur ou sous le plancher.

$$
\begin{aligned}
f_{\text{nuisible, adm}} &= 5\ \mathrm{mm}+\frac{L}{1\,000} \\
                         &= (5+5{,}9)\ \mathrm{mm} \\
                         &= \boxed{10{,}9\ \mathrm{mm}}.
\end{aligned}
$$

Une vérification est valide si la grandeur calculée reste inférieure ou égale à sa valeur admissible. On complète le DR8 en reportant les deux limites dans chacune des colonnes.

```text
DR8 — Critère          Limite  Mixte bois-béton  Bois classique
-------------------  --------  ----------------  -------------------
Flèche totale         29,5 mm  6,0 mm   valide   35,7 mm  non valide
Flèche nuisible       10,9 mm  3,1 mm   valide   21,3 mm  non valide
Contrainte du bois   18,5 MPa  4,7 MPa  valide   17 MPa   valide
Contrainte du béton  16,7 MPa  3,9 MPa  valide   Sans objet
```

La poutre classique dépasse la limite de flèche totale de 6,2 mm et celle de flèche nuisible de 10,4 mm. Elle risque de détériorer les cloisons et les faux plafonds alors même que le bois résiste. **Le plancher mixte est le seul qui vérifie tous les critères pour la zone « Arbre d’or ».**

> [!METHODE]
> Deux contrôles sont indépendants. Les contraintes en MPa renseignent sur la résistance du matériau. Les déplacements en mm renseignent sur la rigidité et sur la compatibilité avec les autres éléments du bâtiment.

### Q2.22

> [!INDICATION]
> Sur les deux coupes du DT13, partir de la poutre de chêne et remonter vers la dalle. Dans quel cas les deux matériaux peuvent-ils transmettre des efforts l’un à l’autre le long de leur interface ?

#### Solution

Les deux coupes montrent une dalle de béton de 68 mm pour l’acoustique, des panneaux OSB et des solives. La poutre en chêne mesure 33 cm × 33 cm. Dans le plancher classique, cette poutre assure seule la flexion à son niveau.

Dans le plancher mixte, les connecteurs lient la partie supérieure en béton armé au chêne. Ils transmettent les efforts de cisaillement et limitent le glissement relatif. En milieu de travée, sous la charge descendante, le béton supérieur est comprimé et le bas de la poutre en bois est tendu.

**La section qui résiste à la flexion est plus haute et son moment quadratique effectif augmente.** La rigidité de l’ensemble explique la réduction de la flèche totale de 35,7 à 6,0 mm.

> [!PIEGE]
> La dalle apparaît sur les deux coupes. C’est la présence des connecteurs qui permet de faire travailler ensemble le béton et le chêne.

### Q2.23

> [!INDICATION]
> Sur le détail B du DT16, isoler uniquement la pièce 3. Identifier les points où le reste de la structure agit sur elle en négligeant son poids.

> [!INDICATION]
> Utiliser la condition d’équilibre d’un solide soumis à deux forces. Pour fixer le sens des flèches, se demander si chaque attache tire ou pousse le ridoir lors de la mise en tension.

#### Solution

Les extrémités du ridoir de diamètre 25 mm peuvent tourner sur leurs axes. Dans le modèle plan, on choisit une **liaison pivot à chaque extrémité** avec la pièce 4. Une rotule conviendrait aussi pour modéliser des articulations orientables dans l’espace.

A et B désignent les centres des deux articulations. Quand on néglige le poids du ridoir, deux actions extérieures subsistent.

- En A, l’attache 4 de gauche exerce la force $\vec F_A$ sur le ridoir.
- En B, l’attache 4 de droite exerce la force $\vec F_B$ sur le ridoir.

**Rappel de cours.** Pour qu’un solide soumis à deux forces reste en équilibre, ces forces doivent avoir la même droite d’action, des sens opposés et des intensités égales. La droite d’action passe donc par A et B. Elle est horizontale ici.

$$\vec F_B=-\vec F_A$$

Le schéma des forces exercées **sur le ridoir tendu** est le suivant.

```text
       F_A                                         F_B
      ←──────── A ─────── ridoir 3 ─────── B ────────→
```

Les actions sont axiales. Orientées vers l’extérieur du segment, elles mettent le ridoir en **traction**. Des actions inversées correspondraient à la **compression** d’une barre articulée. C’est la traction qui intervient dans la post-tension décrite ici.

### Q2.24

> [!INDICATION]
> Comparer les trois lignes du DR9 pour la résistance, la flèche et l’encombrement. Pour la dernière ligne, observer aussi la géométrie du plancher avant le chargement.

#### Solution

Au-dessus de l’accueil, le plancher doit rester dans une hauteur totale de 60 cm. Le DR9 permet de distinguer l’effet du treillis et celui du réglage des ridoirs.

1. **Solives seules.** Leur résistance est suffisante, mais la flèche est excessive. La rigidité manque.
2. **Solives avec sous-tension simple.** La résistance et la flèche conviennent, mais l’ensemble dépasse la hauteur disponible.
3. **Treillis avec post-tension.** La contre-flèche initiale compense le déplacement sous la charge prévue. On retient ce cas pour sa faible flèche finale et sa hauteur compatible avec le projet.

**Réponse à porter sur le DR9.** La triangulation permet d’obtenir une ossature légère dont les barres travaillent surtout en traction ou en compression. La mise en tension des ridoirs après réalisation du plancher fait remonter son milieu à vide. La charge prévue ramène le plancher presque à l’horizontale. On limite ainsi la flèche finale tout en respectant les 60 cm disponibles et en préservant le volume de l’accueil.

La structure peut aussi apporter un gain esthétique à la pièce.

> [!METHODE]
> La contre-flèche est un déplacement initial vers le haut. Elle peut compenser la descente prévue pour une charge donnée. Une variation ultérieure de charge peut encore faire fléchir le plancher.

## Bilan

- **Comparer les impacts** en précisant le périmètre. Pour la Glazboard, l’ACV compare les fibres et le calcul de transport porte sur le PSE. Le bénéfice du compactage s’explique par la limite atteinte en premier dans le camion.
- **Vérifier une lecture ou une configuration** à partir d’un repère précis. Sur le DR4, il faut placer toute la hauteur du code-barres. En IPv4, le ET avec le masque permet de retrouver l’adresse réseau.
- **Séparer énergie et puissance.** Les durées d’allumage et de présence donnent les apports en kWh. La monotone donne la pointe en kW et le temps passé dans chaque plage de puissance. Ces lectures expliquent le choix du bois avec appoint au fioul.
- **Justifier un choix de structure** en vérifiant chaque critère. Au-dessus de la boutique, les connecteurs rendent la poutre mixte plus rigide. Au-dessus de l’accueil, la post-tension permet de tenir à la fois la flèche recherchée et la hauteur disponible.
