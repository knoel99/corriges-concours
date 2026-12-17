# Bac technologique STI2D — Bac STI2D AC 2024 - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/56b7a6451575db3acbd7f3573c0c74cf45e55bac#diff-739ad816add8adb406f2e88080b27f83376bbe4ec50b48701118f789fcc33619) |

## Présentation du sujet

L’épreuve de quatre heures associe une étude de produit à une étude de bâtiment. La calculatrice avec mode examen actif ou la calculatrice sans mémoire est autorisée. Les deux parties se traitent sur des copies séparées et les documents réponses sont à rendre.

- **Partie commune, 12 points et 2 h 30 indicatives.** Les questions 1.1 à 1.5 étudient les services que rend le radiateur Q.RAD, sa chaîne de puissance et son innovation. Les questions 2.1 à 2.11 font intervenir la conduction thermique, la commande par seuils, les calculs d’énergie, le codage d’une trame et le choix d’un alliage.
- **Partie spécifique Architecture et Construction, 8 points et 1 h 30 indicative.** Les parties A à D, sur le confort de l’habitat, étudient la mise en œuvre du sol du terrarium, la tenue du plancher, l’éclairage et la condensation. La conclusion rassemble ces résultats.

Plusieurs calculs courts se préparent dès la lecture des données, en particulier ceux d’aire, d’énergie et de coût. Les questions de chronogramme et de point de rosée demandent du temps pour suivre les bonnes graduations sur les documents réponses. Pour travailler avec ce guide, chercher d’abord sur le sujet, consulter l’indication en cas de blocage et refaire le calcul avant d’ouvrir la solution.

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

La comparaison du Q.RAD avec un radiateur à inertie se fait du point de vue de l’occupant. La chaîne de puissance suit ensuite l’énergie du réseau jusqu’au local chauffé, tandis que la chaîne d’information décrit la commande et son retour à l’utilisateur.

### Q1.1

> [!INDICATION]
> Classer les effets du DT1.1 selon ce à quoi ils se rapportent. Penser aux ressources mobilisées, aux dépenses des acteurs et aux conditions d’usage.

> [!INDICATION]
> Pour chaque pilier, repérer un effet concret et indiquer qui en bénéficie.

#### Solution

- **Pilier environnemental.** La chaleur des processeurs est récupérée pour chauffer les logements. Le calcul déporté réduit les besoins de refroidissement en centre de données et le recours à un chauffage séparé.
- **Pilier économique.** La société vend la puissance de calcul, facturée 0,25 €/h dans le DT1.1, et rembourse à l’occupant l’électricité consommée par le radiateur.
- **Pilier social.** L’occupant bénéficie d’une chaleur douce et silencieuse, avec un réglage sur écran tactile ou à distance. Les entreprises et centres de recherche disposent d’une offre de calcul accessible à moindre coût.

> [!METHODE]
> Un même choix technique peut agir sur plusieurs piliers. Décrire pour chacun un effet distinct et le relier à une information du dossier. Par exemple, pour un usage domestique, les commandes accessibles et la qualité de l’ambiance relèvent du confort de vie.

### Q1.2

> [!INDICATION]
> Comparer les deux appareils ligne par ligne. Extraire les deux bornes de chaque plage de surfaces et prendre le milieu de chacune.

> [!INDICATION]
> Pour la puissance et les économies d’énergie, indiquer ce que l’on juge favorable à l’occupant et distinguer les kWh de leur coût.

#### Solution

| Critère du DR1.1 | Q.RAD | Radiateur basse consommation | Justification |
|---|:---:|:---:|---|
| Puissance | + | - | 500 W contre 1 500 W. Une puissance installée plus faible est favorable pour un local qu’elle suffit à chauffer. |
| Chaleur douce | = | = | Les deux appareils procurent une chaleur douce. |
| Pilotage à distance | = | = | Disponible pour le Q.RAD et indiqué comme courant pour les radiateurs à inertie. |
| Surface moyenne chauffée | + | - | Milieux des plages annoncées de 14 à 27 m² et de 15 à 19 m², soit 20,5 m² et 17 m². |
| Économies d’énergie | + | - | La récupération valorise l’énergie du calcul pour le chauffage. Le remboursement supprime en plus la dépense d’électricité du Q.RAD pour l’occupant. |
| Prix d’achat | - | + | 4 000 € contre 400 à 2 000 €. |

**Le Q.RAD offre une chaleur douce et pilotable, avec une surface moyenne annoncée supérieure et un coût d’usage remboursé. Son prix d’achat est plus élevé.** Une comparaison des kWh consommés à confort identique demanderait des mesures dans les mêmes conditions.

> [!PIEGE]
> Une puissance en watts caractérise le rythme de transfert de l’énergie. Pour comparer des consommations en kWh, il faut aussi connaître la durée de fonctionnement et les conditions de chauffe. Si l’on juge la réserve de chauffe à la pointe, la puissance maximale la plus élevée est avantagée et les signes de la ligne « puissance » s’inversent.

### Q1.3

> [!INDICATION]
> Repérer dans le diagramme de blocs internes le premier composant qui dégage la chaleur, puis l’élément qui permet son transfert vers la pièce.

#### Solution

Sur le DR1.2, inscrire **processeurs** pour « convertir » et **dissipateur thermique** pour « transmettre ». Les processeurs dégagent de la chaleur en fonctionnant et le dissipateur transfère cette chaleur vers la pièce.

> [!METHODE]
> Dans une chaîne de puissance, la fonction est un verbe d’action. La solution technique est le nom du composant qui l’exécute. Un bloc SysML peut contenir plusieurs composants, chacun associé à une fonction différente.

### Q1.4

> [!INDICATION]
> En partant du réseau électrique, suivre les flèches épaisses du DR1.2. Localiser la fonction où la forme de l’énergie change.

#### Solution

| Liaison de la chaîne de puissance | Nature de la puissance |
|---|---|
| Réseau électrique → Alimenter | Électrique |
| Alimenter → Distribuer | Électrique |
| Distribuer → Convertir | Électrique |
| Convertir → Transmettre | Thermique |
| Transmettre → Agir sur le local | Thermique |

Les quatre cases à pointer sur le DR1.2 se remplissent de gauche à droite par **électrique, électrique, électrique, thermique**. Le flux d’information et les ordres relèvent de la chaîne d’information.

> [!METHODE]
> La nature du flux se note sur la liaison entre deux fonctions. L’alimentation peut adapter la tension tout en conservant une puissance de nature électrique. Le changement de nature a lieu au niveau de la conversion.

### Q1.5

> [!INDICATION]
> Lister les services rendus aux deux types d’utilisateurs du DT1.3. Examiner si le principe d’usage et la manière de financer le service changent.

#### Solution

C’est une **innovation de rupture**. Le système réunit deux services, le chauffage des locaux et le calcul informatique vendu à des clients. Il déplace une partie des serveurs vers les lieux qui ont besoin de leur chaleur. Leur fonctionnement fournit alors une chaleur utile et les revenus du calcul permettent le remboursement de l’électricité à l’occupant.

> [!METHODE]
> Une innovation incrémentale améliore une solution en conservant son principe et son usage. Pour justifier une rupture, préciser quel changement de service, d’organisation ou de modèle économique transforme l’usage du produit.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

La température intérieure dépend à la fois des déperditions du local et de la commande du radiateur. On étudie ces deux effets avant de traiter les relevés numériques et de comparer les matériaux du dissipateur.

### Q2.1

> [!INDICATION]
> Dans le DT1.5, partir du sous-ensemble « Mur 2 » et ouvrir la représentation de « Conduction 1 ». Associer les noms des champs à leurs unités.

#### Solution

Les réglages du bloc « Conduction 1 » de « Mur 2 » dans le DT1.5 sont les suivants.

| Paramètre | Expression du simulateur | Unité |
|---|---|---|
| Surface du mur | `long_mur*haut_mur` | m² |
| Épaisseur du béton | `larg_beton` | m |
| Conductivité thermique du béton | `coef_cond_beton` | W·m⁻¹·K⁻¹ |

> [!METHODE]
> Pour une paroi en conduction, l’épaisseur se mesure dans le sens de la traversée de la chaleur. L’aire du bloc correspond à la face traversée et la conductivité caractérise le matériau.

### Q2.2

> [!INDICATION]
> Sur le DT1.6, repérer les cotes de la fenêtre et les distinguer de celles de la porte vitrée. Regarder quels champs sont désignés par les flèches du DR1.3.

#### Solution

Pour le bloc « Conduction 1 » de la fenêtre, la surface est le produit de la hauteur par la largeur.

$$S_{\text{fenêtre}}=h_{\text{fenêtre}}\,l_{\text{fenêtre}}$$

$$\boxed{S_{\text{fenêtre}}=1{,}87\ \mathrm{m^2}}$$

Reporter **1,87 m²** dans « Surface » et **0,04 m** dans « Épaisseur ». Le champ de conductivité porte le paramètre `coef_cond`.

> [!PIEGE]
> Le modèle du DT1.5 sépare les deux vitres du double vitrage en deux blocs de conduction. Chaque bloc représente une seule vitre et prend son épaisseur propre.

### Q2.3

> [!INDICATION]
> Sur le DT1.7, comparer les amplitudes des deux températures puis repérer les moments où la courbe intérieure s’approche de la droite de consigne.

> [!INDICATION]
> À écart de température donné, examiner l’effet de chaque paramètre de la vitre sur le flux par conduction. Faire varier un seul paramètre à la fois.

#### Solution

D’après le DT1.7, la température extérieure varie d’environ 3,5 à 20 °C. La température intérieure varie bien moins, entre environ 18 et 20 °C. Elle est généralement supérieure à la température extérieure. Les deux courbes se rapprochent vers 15 à 17 h. La température intérieure reste proche de la consigne du graphe, lue vers 19 °C. Elle est en dessous en début et en fin de journée et la dépasse légèrement l’après-midi. Elle n’approche la cible de **19,5 °C** annoncée dans le texte que durant la période la plus douce.

En régime permanent, on note $T_1$ et $T_2$ les températures des deux faces d’une même vitre du double vitrage (DT1.5). À écart de température donné entre ces faces, le flux thermique par conduction dépend de la conductivité $\lambda$, de la surface $S$ et de l’épaisseur $e$.

$$|\Phi|=\frac{\lambda S}{e}\,|T_1-T_2|$$

| Paramètre du DR1.3 | Sens | Justification |
|---|:---:|---|
| Conductivité thermique | - | Un matériau moins conducteur laisse passer moins de chaleur. |
| Épaisseur | + | Une vitre plus épaisse présente davantage de résistance thermique. |
| Surface | - | Une surface vitrée plus faible réduit le flux total à travers la fenêtre. |

> [!METHODE]
> Pour une plaque homogène, la résistance à la conduction est proportionnelle à l’épaisseur et inversement proportionnelle à la conductivité et à l’aire. À différence de température fixée, une résistance plus élevée donne un flux de chaleur plus faible. La consigne du graphe sert de référence pour commenter cette simulation. La cible de l’énoncé sert à juger l’objectif de l’utilisateur.

### Q2.4

> [!INDICATION]
> Le DR1.4 a trois décisions successives. Après un « non », tenir compte de la borne qui vient d’être franchie.

> [!INDICATION]
> Vérifier le chemin suivi quand l’écart est exactement égal à un seuil. Le dernier « non » rejoint une case de fréquence sans autre condition.

#### Solution

On lit les deux températures, puis on calcule l’écart.

$$\varepsilon=\theta_c-\theta_a$$

Le DR1.4 teste les seuils dans l’ordre décroissant. À chaque « non », passer au test suivant.

| Test dans le DR1.4 | Fréquence si « oui » |
|---|---:|
| $\varepsilon>2\,°\mathrm C$ | $100\,\%$ de $F_{\max}$ |
| $\varepsilon>1\,°\mathrm C$ | $80\,\%$ de $F_{\max}$ |
| $\varepsilon>0{,}5\,°\mathrm C$ | $60\,\%$ de $F_{\max}$ |

Le dernier « non » mène à **40 % de $F_{\max}$** pour tout $\varepsilon\leq 0{,}5\,°\mathrm C$, cas qui inclut une ambiance au-dessus de la consigne. Le DR1.4 donne cette branche finale sans autre test.

> [!PIEGE]
> Conserver l’ordre des tests et le caractère strict de chaque comparaison. Un test « supérieur à » est faux à l’égalité et fait donc passer à la branche suivante.

### Q2.5

> [!INDICATION]
> Lire d’abord la consigne et l’ambiance aux heures du tableau. Calculer leur différence dans le bon ordre, puis appliquer l’algorigramme.

> [!INDICATION]
> Pour tracer les paliers, chercher aussi les instants entre les heures du tableau où l’écart rejoint un seuil. Pendant la période où la consigne est haute, transformer chaque seuil d’écart en une température ambiante à repérer sur le graphe.

#### Solution

Les températures ambiantes sont lues sur la courbe pointillée du DR1.5. Les températures désirées se lisent sur la courbe en trait plein.

| Heure | 6 h 15 | 6 h 45 | 7 h 15 | 7 h 45 | 8 h | 8 h 30 | 9 h | 9 h 30 | 10 h 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Désirée (°C) | 16,5 | 19,5 | 19,5 | 19,5 | 19,5 | 19,5 | 16,5 | 16,5 | 16,5 |
| Ambiante (°C, environ) | 16,3 | 16,3 | 17,2 | 18,5 | 19,0 | 19,5 | 19,7 | 19,4 | 17,5 |
| $\varepsilon$ (°C, environ) | 0,2 | 3,2 | 2,3 | 1,0 | 0,5 | 0,0 | −3,2 | −2,9 | −1,0 |
| Fréquence (% de $F_{\max}$) | 40 | 100 | 100 | 60 | 40 | 40 | 40 | 40 | 40 |

À 6 h 45, la hausse de la consigne impose le passage de 40 à 100 %. Pour la consigne de 19,5 °C, les températures ambiantes de 17,5 °C, 18,5 °C et 19,0 °C marquent respectivement les bascules à 80, 60 et 40 %, vers 7 h 20, 7 h 45 et 8 h. Le saut de consigne de 9 h laisse la commande à 40 %.

```text
100 %            +------+
 80 %            |      +----+
 60 %            |           +--+
 40 %   ---------+              +------------------------------------
        6 h         7 h         8 h         9 h        10 h        11 h
```

**Le palier à 40 % est utilisé le plus longtemps**, pendant environ 3 h 45 au total.

> [!METHODE]
> Un chronogramme en créneaux demande les instants de changement, même entre deux relevés. Pour identifier le régime dominant, additionner les durées passées dans chaque état. Une transition proche d’une graduation est à traiter avec la précision de lecture du dessin.

### Q2.6

> [!INDICATION]
> Pour obtenir des kWh, exprimer la puissance moyenne en kW tout en gardant les heures de calcul. Puis chercher combien de consommations journalières représentent ces kWh.

#### Solution

Pour un radiateur, la puissance moyenne vaut 0,425 kW. L’énergie de calcul s’obtient en multipliant la puissance moyenne par le temps de fonctionnement.

$$E=P_{\mathrm{moy}}t$$

L’application numérique est $0{,}425\times 5\,000$, en kilowattheures.

$$\boxed{E=2\,125\ \mathrm{kWh}}$$

Pour une consommation moyenne de $10\ \mathrm{kWh}$ par jour, le nombre de jours est le quotient suivant.

$$n=\frac{E}{E_{\mathrm{jour}}}$$

$$\boxed{n=212{,}5\ \text{jours}}$$

La réalisation s’achève **au cours du 213ᵉ jour**.

> [!METHODE]
> Une puissance moyenne multipliée par une durée fournit une énergie. La durée en jours demandée ici utilise la consommation journalière fournie. La valeur de 10 kWh par jour est une moyenne arrondie, cohérente avec une puissance d’environ 0,4 kW utilisée toute la journée.

### Q2.7

> [!INDICATION]
> Compter les combinaisons que peut prendre le dernier octet et écarter les deux combinaisons réservées.

> [!INDICATION]
> Pour lire l’adresse de la trame du DT1.8, prendre les quatre premiers octets. Convertir chacun comme un nombre de deux chiffres hexadécimaux.

#### Solution

Le masque est **255.255.255.0**. Pour le réseau 192.168.23.0/24, les deux adresses réservées sont **192.168.23.0** (adresse du réseau) et **192.168.23.255** (diffusion).

$$N_{\mathrm{utilisables}}=2^8-2$$

On peut donc adresser **254 machines au maximum**, ce qui suffit pour les **240 radiateurs**.

| Octet de l’adresse source du DT1.8 | Calcul en base 10 | Valeur |
|---|---|---:|
| `C0` | $12\times16+0$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0\times16+0$ | 0 |
| `16` | $1\times16+6$ | 22 |

L’adresse source de la **trame d’exemple** est **192.168.0.22**. Le troisième octet vaut 0 dans cette trame et 23 dans le plan d’adressage du parc.

> [!METHODE]
> Un octet a huit bits et s’écrit sur deux chiffres en base 16. Dans sa décomposition, le premier chiffre a un poids de 16 et le second un poids de 1. L’écriture décimale pointée conserve l’ordre et les séparations entre les quatre octets. Le masque sert à repérer la partie réseau commune aux hôtes.

### Q2.8

> [!INDICATION]
> Associer l’énergie au compteur d’impulsions dans le DT1.8. Utiliser la longueur du champ pour isoler l’information.

> [!INDICATION]
> Convertir le compteur avec les puissances de 16, puis utiliser la correspondance entre impulsions et kilowattheures. Prendre la consommation initiale comme référence de la baisse.

#### Solution

Le champ `wattmeter pulses count` contient **`00 00 07 62`**, soit **`0x00000762`**.

$$N_{\mathrm{impulsions}}=7\times16^2+6\times16+2$$

$$N_{\mathrm{impulsions}}=1\,890$$

Le relevé de cette journée donne l’énergie suivante.

$$E_{\mathrm{nouvelle}}=\frac{N_{\mathrm{impulsions}}}{300}\ \mathrm{kWh}$$

La nouvelle consommation moyenne est **6,3 kWh/jour**. Le gain se calcule par rapport aux 10 kWh/jour initiaux.

$$g_E=\frac{10-6{,}3}{10}$$

$$\boxed{g_E=37\,\%}$$

> [!PIEGE]
> Les deux octets du type et de la longueur du champ précèdent les données. Utiliser uniquement les quatre octets de données dans la conversion. La diminution relative se rapporte à la consommation initiale.

### Q2.9

> [!INDICATION]
> Placer les deux limites sur les axes du diagramme d’Ashby et délimiter la zone qui satisfait simultanément les critères de prix et de conductivité.

#### Solution

Dans le DT1.9, il faut regarder la zone située au-dessus du seuil de conductivité de $100\ \mathrm{W\,m^{-1}\,°C^{-1}}$ (seuil inclus) et à gauche du prix de 10 €/kg. Les trois familles visées sont **les alliages d’aluminium, de magnésium et de cuivre**. L’étiquette du cuivre chevauche la limite de prix et le DT1.10 ne fournit aucun tarif. On retient donc le cuivre sous réserve de choisir un alliage à moins de 10 €/kg.

> [!METHODE]
> Sur une échelle logarithmique, deux intervalles de même longueur correspondent à un même rapport de valeurs. Pour une famille représentée près d’un seuil, la position de son libellé permet une lecture qualitative. Un prix précis demande une donnée de matériau plus détaillée.

### Q2.10

> [!INDICATION]
> Les dissipateurs ont le même volume. Calculer d’abord la masse obtenue avec chaque masse volumique. Lire ensuite dans quelle unité l’empreinte du DT1.10 est exprimée.

#### Solution

Pour un volume $V$ de 2,5 dm³, la masse se calcule avec la masse volumique $\rho$. L’empreinte $I$ se déduit du facteur massique $a$ du DT1.10.

$$m=\rho V$$

$$I=am$$

| Alliage | Masse (kg) | Facteur (kg de CO₂ par kg d’alliage) | Empreinte pour le dissipateur (kg de CO₂) |
|---|---:|---:|---:|
| Aluminium | 6,75 | 12,5 | 84,4 |
| Magnésium | 4,50 | 23,5 | 105,8 |
| Cuivre | 22,25 | 5,3 | 117,9 |

**L’alliage d’aluminium présente l’empreinte carbone la plus faible pour le volume demandé.**

> [!METHODE]
> Pour comparer des pièces de géométrie imposée, effectuer le calcul pour le volume de chaque pièce. Le facteur en kg de CO₂ par kg d’alliage caractérise une masse de matériau. Le produit de ce facteur par la masse volumique donne l’empreinte par unité de volume.

### Q2.11

> [!INDICATION]
> Pour chaque type de logement, mettre en regard ses besoins de chaleur, la puissance disponible et le temps pendant lequel cette chaleur peut servir.

> [!INDICATION]
> Pour proposer un autre bâtiment, vérifier qu’il offre des locaux à chauffer et une connexion qui permette d’y déporter des calculs.

#### Solution

- **Logements neufs.** Une bonne isolation diminue les besoins de chaleur. Un Q.RAD de 500 W a davantage de chances de suffire et consomme moins pour chauffer. La moindre demande de chaleur peut aussi réduire la durée de calcul à haute fréquence.
- **Logements anciens.** La récupération de chaleur est intéressante là où le chauffage fonctionne longtemps. Il faut vérifier que 500 W compensent les déperditions de la pièce. Une rénovation thermique ou un chauffage d’appoint peut être nécessaire.
- **Autres bâtiments.** Des bureaux, des établissements scolaires, des bibliothèques ou des bâtiments municipaux peuvent en bénéficier si leurs besoins de chaleur et leur connexion permettent de valoriser le calcul déporté.

## Partie A — Comment mettre en œuvre et étudier la structure du terrarium ?

Le plan, les coupes et les documents réponses donnent la géométrie à compléter. Pour la vérification du plancher, le bureau d’études fournit déjà les résultats des calculs de structure sur la grande portée.

### QA.1

> [!INDICATION]
> Associer les vivaces sauvages à la plage de substrat du DTS2.2 et repérer, sur le DRS2.2, l’épaisseur retenue pour la suite.

> [!INDICATION]
> Placer les couches en suivant le trajet de l’eau depuis la végétation. Faire un bilan d’épaisseurs à partir de la hauteur du muret.

#### Solution

Le DTS2.2 donne une épaisseur de substrat de 12 à 18 cm pour les vivaces sauvages. On retient **18 cm**, valeur reprise au DRS2.2. Le muret offre une hauteur disponible de 50 cm. La membrane a une épaisseur négligée.

$$e_{\text{végétale}}=\bigl[50-(18+5+10)\bigr]\,\mathrm{cm}$$

La couche végétale a **17 cm** d’épaisseur. Le détail du DRS2.1 se complète avec l’ordre suivant, du dessus vers le plancher porteur.

| Couche | Épaisseur |
|---|---:|
| Couche végétale | 17 cm |
| Substrat | 18 cm |
| Billes d’argile drainantes | 5 cm |
| Membrane d’étanchéité, relevée aux bords | Négligée |
| Isolant thermique | 10 cm |
| **Hauteur totale au-dessus du plancher** | **50 cm** |

> [!METHODE]
> Les billes forment la couche drainante qui reçoit l’eau traversant le substrat. L’étanchéité placée sous le drainage protège les couches inférieures et le plancher. En coupe, le relevé périphérique de la membrane prolonge cette protection contre le muret et les parois.

### QA.2

> [!INDICATION]
> Délimiter sur le plan la surface réellement remplie par les couches. Repérer où commencent et finissent les lignes de cote de part et d’autre du muret.

#### Solution

Les cotes intérieures du sol, lues dans le plan du DTS2.1, sont **2,30 m** et **2,73 m**. La cote de 2,80 m inclut les 7 cm du muret.

$$S=L_{\mathrm{int}}\,l_{\mathrm{int}}$$

$$S=2{,}30\times2{,}73\ \mathrm{m^2}$$

Reporter **6,279 m²**, soit **6,28 m²** à deux décimales, dans la cinquième colonne du DRS2.2.

> [!METHODE]
> Une cote écrite entre deux lignes d’attache prime sur une mesure prise à la règle sur le dessin. Garder le produit des dimensions avant arrondi pour le calcul des masses et du flux lumineux.

### QA.3

> [!INDICATION]
> Choisir le calcul en regardant l’unité fournie pour chaque couche. En kg/m², la surface suffit. En kg/m³, il faut d’abord obtenir le volume.

> [!INDICATION]
> Après le calcul des masses, appliquer la pesanteur. Vérifier l’unité à inscrire dans la dernière colonne.

#### Solution

Pour la couche végétale, de masse surfacique $\mu$, puis pour les couches de masse volumique $\rho$ et d’épaisseur $e$, on utilise les expressions suivantes.

$$m_{\text{végétale}}=\mu S$$

$$m_{\mathrm{couche}}=\rho e S$$

On calcule le poids avec $g=9{,}81\ \mathrm{N\,kg^{-1}}$. La division par $1\,000$ convertit les newtons en kilonewtons.

$$P=mg$$

| Élément | Calcul de la masse (kg) | Masse (kg) | Poids (kN) |
|---|---|---:|---:|
| Couche végétale | $250\times6{,}279$ | 1 569,75 | 15,40 |
| Substrat | $1\,400\times0{,}180\times6{,}279$ | 1 582,31 | 15,52 |
| Billes d’argile | $300\times0{,}050\times6{,}279$ | 94,19 | 0,92 |
| Membrane d’étanchéité | Négligée | Négligée | Négligé |
| Isolant | $20\times0{,}100\times6{,}279$ | 12,56 | 0,12 |
| **Total calculé avant arrondi** | | **3 258,80** | **31,97** |

> [!METHODE]
> La vérification des unités permet de repérer un facteur géométrique oublié. Une masse volumique en kg/m³ se multiplie par un volume en m³. Pour une couche d’épaisseur constante, le volume est le produit de son aire par son épaisseur exprimée en mètres.
>
> Calculer le total à partir des données avant arrondi limite les écarts dus à l’addition de valeurs déjà arrondies.

### QA.4

> [!INDICATION]
> Repérer la plus grande excursion verticale sur chacune des courbes du DTS2.3. Vérifier la position des appuis, l’unité de déplacement et le signe utilisé.

> [!INDICATION]
> Mettre la portée et les flèches dans la même unité avant de comparer au critère du DRS2.3.

#### Solution

Pour la grande portée $l_y$ de 6,00 m, le DTS2.3 donne des déplacements verticaux extrêmes d’environ −0,00860 m sans le terrarium et −0,01394 m avec le terrarium. La flèche maximale se compare en valeur absolue.

$$f_{\mathrm{adm}}=\frac{L}{200}$$

$$f_{\mathrm{adm}}=\frac{6\,000}{200}\ \mathrm{mm}$$

| Cas, grande portée $l_y$ | Flèche maximale (mm) | Flèche admissible (mm) |
|---|---:|---:|
| Sans terrarium | 8,60 | 30 |
| Avec terrarium | 13,94 | 30 |

$$\boxed{13{,}94\ \mathrm{mm}<30\ \mathrm{mm}}$$

**La flèche est admissible avec le terrarium.**

> [!PIEGE]
> Une flèche dirigée vers le bas est représentée avec une ordonnée négative sur le DTS2.3. Le critère de flèche concerne l’amplitude du déplacement. La portée du calcul est la distance entre les appuis du plancher.

### QA.5

> [!INDICATION]
> Lire les extrémités des échelles d’isocontraintes pour la grande portée, avec et sans aménagement. Comparer leur plus grand module à la contrainte admissible.

#### Solution

Sur les diagrammes d’isocontraintes normales du DTS2.3, prendre le plus grand module de contrainte de flexion pour chacun des cas de la grande portée.

| Cas, grande portée $l_y$ | Contrainte maximale de flexion (MPa) | Contrainte admissible (MPa) |
|---|---:|---:|
| Sans terrarium | 8,14 | 15 |
| Avec terrarium | 14,03 | 15 |

$$\boxed{14{,}03\ \mathrm{MPa}<15\ \mathrm{MPa}}$$

**La contrainte de flexion est admissible avec le terrarium.**

> [!METHODE]
> Dans la section fléchie, une zone est comprimée et une autre est tendue. Les signes de l’échelle distinguent ces effets. Le seuil du sujet est une limite en valeur absolue. Le contrôle en déplacement et le contrôle en contrainte vérifient deux critères distincts du modèle fourni.

## Partie B — Comment calculer la consommation d’énergie en fonction des lampes utilisées dans le logement ?

Les conditions au point froid font choisir la ligne utile du tableau du DTS2.4. Les données de flux lumineux, de distance et de puissance répondent à trois questions différentes du dimensionnement.

### QB.1

> [!INDICATION]
> Choisir la ligne du DTS2.4 qui correspond à la température du point froid. Considérer l’éclairement correspondant sur l’aire calculée en A.2.

> [!INDICATION]
> Transformer les lux en lumens à fournir sur cette aire. Comparer le flux nécessaire à celui d’une seule lampe et tenir compte du nombre entier d’appareils.

#### Solution

Le point froid est à **27 °C**. La ligne correspondante du DTS2.4 donne un éclairement de **1 600 lx**. Pour un éclairement moyen $E$ sur la surface $S$, le flux lumineux à fournir est le suivant.

$$\Phi_{\mathrm{lum}}=ES$$

$$\Phi_{\mathrm{lum}}=10\,046{,}4\ \mathrm{lm}$$

Une lampe fournit $4\,327\ \mathrm{lm}$. Dans le modèle où tout ce flux éclaire la surface utile, le rapport vaut

$$\frac{\Phi_{\mathrm{lum}}}{\Phi_{\mathrm{lampe}}}\approx 2{,}32$$

Il faut donc **au moins trois lampes** d’après ce modèle.

> [!METHODE]
> Le lux mesure un flux reçu par unité de surface. Le lumen mesure un flux lumineux. La relation entre les deux donne ici un dimensionnement à partir de l’éclairement moyen. La répartition des lampes, les ombres et le flux réellement intercepté par le sol influencent l’éclairement local.

### QB.2

> [!INDICATION]
> Placer sur une même verticale le plancher du logement, le sol du terrarium, la lampe et le plafond. Attribuer une hauteur ou une distance à chacun des intervalles connus.

#### Solution

Pour obtenir 27 °C, le DTS2.4 indique une distance lampe–animal de **1,35 m**. Le point froid est pris au niveau du sol du terrarium, à 0,50 m du plancher du logement. La hauteur sous plafond lue sur la coupe A-A est de **2,50 m**.

$$d_{\mathrm{suspension}}=H_{\text{pièce}}-h_{\mathrm{sol}}-d_{\mathrm{lampe,animal}}$$

$$\boxed{d_{\mathrm{suspension}}=0{,}65\ \mathrm m}$$

> [!PIEGE]
> La distance donnée par le tableau est celle entre la lampe et l’animal, placé ici au point froid. La hauteur sous plafond de la coupe A-A est mesurée depuis le plancher du logement. Intercaler l’épaisseur du sol du terrarium lorsqu’on additionne les distances.

### QB.3

> [!INDICATION]
> Utiliser le nombre de lampes imposé dans cette question avec la puissance électrique d’une lampe. Multiplier par le temps de fonctionnement continu et convertir le résultat avant d’appliquer le prix du kWh.

#### Solution

Les cinq lampes de 38,4 W représentent une puissance totale de **192 W**. Sur une année de 365 jours, elles fonctionnent **8 760 h**.

$$E_{\mathrm{annuelle}}=5P_{\mathrm{lampe}}\,t_{\mathrm{annuel}}$$

$$\boxed{E_{\mathrm{annuelle}}=1\,681\,920\ \mathrm{Wh}}$$

Cette énergie vaut **1 681,92 kWh**. Au tarif de 0,1765 € par kWh, le coût de l’éclairage s’obtient par le produit suivant.

$$C=1\,681{,}92\times0{,}1765\ \text{euros}$$

$$\boxed{C\approx 296{,}86\ \text{euros par an}}$$

> [!METHODE]
> Un contrôle d’ordre de grandeur peut prendre une puissance voisine de 0,2 kW et une durée annuelle voisine de 9 000 h. Cela donne un ordre de grandeur de 1 800 kWh. Revenir aux données exactes pour chiffrer le coût demandé.

## Partie C — Comment déterminer s’il y a de la condensation sur les parois du logement ?

La condensation se décide à l’interface entre un air humide et une surface. Il faut une lecture du diagramme de l’air humide et un calcul de température superficielle à partir des résistances de la paroi.

### QC.1

> [!INDICATION]
> Partir de la température moyenne de l’air du terrarium et de son humidité relative. Suivre l’isotherme appropriée jusqu’à la courbe du bon pourcentage.

> [!INDICATION]
> Avant le début de la condensation, la teneur en vapeur d’eau, en g/kg d’air sec, reste fixe au cours du refroidissement. Repérer le sens de déplacement correspondant sur le diagramme jusqu’à la saturation.

#### Solution

L’air du terrarium est à **30 °C**, avec **80 % d’humidité relative**. Sur le DRS2.4, on croise l’isotherme de 30 °C avec la courbe à 80 %. On descend à teneur en vapeur d’eau constante jusqu’à la courbe de saturation à 100 %, puis on lit l’isotherme correspondante.

$$\boxed{T_{\text{rosée}}\approx 26\,°\mathrm C}$$

> [!METHODE]
> Au refroidissement, une même quantité de vapeur représente une part croissante de ce que l’air peut contenir à saturation. Le point de rosée est la température à laquelle cette part atteint 100 %. Les isothermes du diagramme sont inclinées. On lit la température de la courbe atteinte en la suivant jusqu’à son étiquette.

### QC.2

> [!INDICATION]
> Traiter les deux échanges superficiels et le verre comme trois résistances en série. Utiliser la fiche du vitrage pour la résistance de la couche centrale.

> [!INDICATION]
> Orienter le flux de l’air chaud vers l’air froid. Pour passer de l’air à la face du verre, calculer une différence de température égale au produit du flux surfacique par la résistance superficielle correspondante.

#### Solution

Le DTS2.5 donne **$R_{\mathrm{verre}}=0{,}0455\ \mathrm{m^2\,K\,W^{-1}}$**. Les deux résistances superficielles s’ajoutent à celle du verre, en série.

$$R_{\mathrm{tot}}=R_{\mathrm{si}}+R_{\mathrm{verre}}+R_{\mathrm{se}}$$

$$\boxed{R_{\mathrm{tot}}=0{,}3055\ \mathrm{m^2\,K\,W^{-1}}}$$

On oriente le flux du terrarium vers le bureau.

$$\varphi=\frac{T_{\mathrm{terrarium}}-T_{\mathrm{bureau}}}{R_{\mathrm{tot}}}$$

$$\boxed{\varphi\approx 36{,}0\ \mathrm{W\,m^{-2}}}$$

| Position du DRS2.5 | Calcul | Température |
|---|---|---:|
| Air du terrarium | Donnée | 30 °C |
| Face du verre côté terrarium | $T_{\mathrm{terrarium}}-R_{\mathrm{si}}\varphi$ | **25,3 °C** |
| Face du verre côté bureau | $T_{\mathrm{bureau}}+R_{\mathrm{se}}\varphi$ | **23,7 °C** |
| Air du bureau | Donnée | 19 °C |

> [!METHODE]
> La densité de flux est commune aux trois résistances dans le modèle stationnaire du DRS2.5. Le produit d’une résistance en m²·K/W et d’une densité de flux en W/m² donne une différence de température en kelvins. La même différence numérique s’utilise en degrés Celsius. En suivant le flux, les températures des surfaces s’intercalent dans l’ordre décroissant entre les deux températures d’air.

### QC.3

> [!INDICATION]
> Comparer la température de la face du verre à la température à laquelle l’air en contact avec cette même face devient saturé. Employer le point de rosée de l’air du terrarium.

#### Solution

$$T_{\mathrm{surface,\,terrarium}}<T_{\text{rosée}}$$

La face du verre côté terrarium est à environ 25,3 °C et l’air humide y atteint la saturation vers 26 °C. **Il y a donc un risque de condensation sur la face côté terrarium.**

> [!PIEGE]
> La température ambiante sert à situer l’état initial de l’air humide. Le déclenchement de la condensation dépend de la température locale de la face qui refroidit cet air.

## Partie D — Conclusion

La conclusion rassemble les vérifications techniques et le coût chiffré par l’étude. Une synthèse complète précise les conditions de mise en œuvre.

### QD.1

> [!INDICATION]
> Synthétiser les critères vérifiés pour la structure, le résultat du calcul d’éclairage et la conséquence de la comparaison au point de rosée. Préciser les hypothèses du coût annuel.

#### Solution

Le plancher respecte les deux critères mécaniques avec le terrarium. Les cinq lampes retenues par le propriétaire dépassent le minimum de trois calculé en B.1. Suspendues à 65 cm sous le plafond, elles respectent la distance requise au point froid (B.2). Leur fonctionnement continu coûte **environ 297 € d’électricité par an**. La face intérieure du verre se trouve sous le point de rosée.

**L’aménagement est techniquement envisageable à condition de traiter la condensation**, par exemple en augmentant la résistance thermique de la cloison vitrée pour relever la température de sa face côté terrarium. Le coût calculé correspond à l’éclairage annuel.

> [!METHODE]
> Une augmentation de la résistance thermique du vitrage réduit la densité de flux pour les mêmes températures d’air. La chute de température à travers la résistance superficielle côté terrarium diminue, ce qui rapproche la face intérieure de la température de l’air chaud. Ce raisonnement permet de proposer une mesure qui cible le phénomène mis en évidence.

## Bilan

- **Lire une chaîne de puissance.** Identifier le composant de chaque fonction et la nature de ce qui circule entre deux blocs. Les diagrammes de cas d’utilisation aident à expliquer les services rendus.
- **Passer d’une courbe analogique à une commande par paliers.** Définir la grandeur comparée, ordonner les tests, vérifier les égalités et relever les instants où l’écart change d’intervalle.
- **Rendre des calculs vérifiables.** Poser l’expression littérale, garder les unités cohérentes et choisir la valeur de référence avant d’exprimer un gain relatif. Les mêmes réflexes servent à la conversion d’un compteur, au bilan carbone d’une pièce et au calcul d’un coût d’usage.
- **Vérifier un aménagement.** Lire les cotes utiles, compléter les modèles de charge et comparer les valeurs maximales aux critères admissibles. Un résultat d’éclairage moyen se lit avec son hypothèse de répartition sur la surface utile.
- **Diagnostiquer la condensation.** Déterminer le point de rosée de l’air humide, calculer la température de la face en contact avec cet air puis comparer ces deux températures. Pour revoir la méthode, refaire le trajet thermique du DRS2.5 en partant de la face côté bureau.
