# Bac technologique STI2D — Corrigé — Boiséo 2022 STI2D ITEC 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f9173fef4868e686c71daa1adf49ef84ad69e099#diff-204212a654e589e4bcdb9acf646505edba3cf572bb5128c6ce7238816d0e3f26) |

## Présentation du sujet

À La Broque, Boiséo facilite l’apprentissage de la natation. Comment une personne en fauteuil roulant passe-t-elle du parking à l’eau du bassin ? Cette question relie l’étude du bâtiment à celle du soulève-personne.

L’épreuve d’ingénierie, innovation et développement durable dure **4 h**. Sur les **49 questions** corrigées, on en traite **45** en examen.

- **Partie commune, 2 h 30 et 12 points.** Traiter les parties 1 et 2 sur le besoin et l’accessibilité, puis 5 et 6 sur le chauffage. Choisir **la partie 3 ou la partie 4** selon son aisance en résistance des matériaux ou en informatique et logique.
- **Partie spécifique ITEC, 1 h 30 et 8 points.** Les trois parties obligatoires portent sur la cinématique du vérin (A), le rendement de la chaîne de puissance (B) et la conception du bras (C).

Commencer par les lectures directes, par exemple Q1.2, Q5.2 et QB.1. Réserver du temps aux tracés sur DRS1, DRS3 et DRS4. La difficulté principale consiste à repérer les changements de données ou de phase de fonctionnement. Rendre tous les documents réponses.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Le DT1 décrit les accidents. Le DT2 traduit les besoins de la collectivité en exigences.

**Rappel de cours.** Dans un diagramme SysML, chaque exigence porte un identifiant. Ses sous-exigences en précisent le contenu.

### Q1.1

> [!INDICATION]
> Repérer la courbe de tous les accidents et projeter ses sommets sur l’axe des dates.

> [!INDICATION]
> Les graduations indiquent des vendredis. Examiner aussi la zone grisée.

#### Solution

La courbe des noyades accidentelles totales du DT1 présente des pics les **deux premiers week-ends de juillet et celui du 14 juillet**, puis le **premier week-end d’août et les deux week-ends qui encadrent le 15 août**. Les maxima se situent début juillet et début août. L’été 2018 a connu une **canicule** de fin juillet à début août.

On lit environ 66 accidents sur la journée du premier grand pic et 60 sur celle du pic de début août. Le total bleu inclut les décès signalés en rouge.

### Q1.2

> [!INDICATION]
> Chercher le sous-ensemble demandé dans le bloc du DT2 consacré à la population.

#### Solution

L’exigence 1.7.2 du DT2 dénombre **3 265 scolaires** parmi les habitants des 26 communes de la vallée de la Bruche. Le nombre de 21 338 correspond à toute la population du territoire.

### Q1.3

> [!INDICATION]
> Suivre la branche « Gestion de l’accès » et examiner les bornes des catégories ERP.

#### Solution

L’exigence « Affluence » 1.7.1.2.1 fixe la capacité à **700 personnes**. La tranche de 301 à 700 personnes correspond à un **établissement recevant du public de catégorie 3**. La catégorie 2 commence à 701 personnes.

> [!PIEGE]
> La catégorie ERP dépend du nombre de personnes accueillies simultanément.

### Q1.4

> [!INDICATION]
> Partir du bloc « Bassin de vie » et suivre uniquement les liens vers les exigences de premier niveau.

> [!INDICATION]
> Pour chaque exigence, identifier son effet sur les usagers, le coût du service ou les ressources naturelles. Certains effets se cumulent.

#### Solution

Les huit exigences directement rattachées à « Bassin de vie » se répartissent selon les trois dimensions du développement durable.

| Dimension | Exigences du DT2 | Effet recherché |
|---|---|---|
| Sociale | 1.1 Nager santé, 1.3 Accessibilité, 1.8 Gestion de la sécurité | Apprendre à nager, accueillir tous les publics et les protéger |
| Économique | 1.2 Implanté local, 1.5 Gestion de l’énergie, 1.7 Développement économique | Réduire les frais de transport et d’exploitation, renforcer l’attractivité de la vallée |
| Environnementale | 1.4 Enveloppe, 1.5 Gestion de l’énergie, 1.6 Respecter les normes sanitaires | Intégrer le bâtiment au paysage, économiser les ressources et préserver la qualité de l’air et de l’eau |

**L’exigence 1.5 relève de deux dimensions**, car réduire les consommations limite les dépenses et préserve les ressources.

> [!METHODE]
> Pointer les identifiants de 1.1 à 1.8. « Apprentissage » détaille « Nager santé » et relève donc du niveau suivant.

### Q1.5

> [!INDICATION]
> Relier les occasions de baignade, les compétences des enfants et les obstacles locaux à la pratique de la natation.

#### Solution

Plusieurs pics de noyades surviennent le week-end. Celui du début d’août se produit pendant la canicule, quand la chaleur favorise les baignades. Une fréquentation accrue des plans d’eau expose davantage les enfants qui maîtrisent mal la nage. Si les canicules deviennent plus fréquentes, ces situations d’exposition pourraient se multiplier.

**L’apprentissage de la natation est donc prioritaire.** À proximité des écoles et des collèges de la vallée, Boiséo réduit les déplacements en bus et facilite des séances régulières, encadrées, pour les 3 265 scolaires concernés.

> [!METHODE]
> Le DT1 ne prouve pas que la chaleur est la cause de chaque accident. Pour estimer le risque par baignade, il faudrait aussi connaître le nombre de baignades.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Du parking aux bassins, chaque étape du trajet en fauteuil comporte une exigence à vérifier.

**Rappel de cours.** À l’échelle $1/n$, multiplier la distance lue par $n$ donne la distance réelle. Une pente rapporte le dénivelé à la distance horizontale, dans la même unité.

### Q2.1

> [!INDICATION]
> Au bas du DT3, distinguer le marquage au sol du panneau.

#### Solution

Le **marquage horizontal** est un pictogramme de personne en fauteuil roulant sur chaque place réservée. La **signalisation verticale** associe un panneau d’interdiction de stationner et un panonceau réservant la place aux titulaires de la carte de stationnement.

### Q2.2

> [!INDICATION]
> Après le calcul du pourcentage de places pour véhicules légers, vérifier si l’entier inférieur convient.

#### Solution

Le DT3 impose d’arrondir à l’entier supérieur la part minimale de 2 % des 120 places pour véhicules légers.

$$N_{\min}=\left\lceil 0{,}02\,N_{\mathrm{VL}}\right\rceil$$

Le calcul de 2 % de 120 donne 2,4. Il faut donc réserver **3 places adaptées**.

Deux places sur 120 ne représenteraient qu’environ 1,67 % du total. Avec trois places, on atteint 2,5 %.

> [!METHODE]
> Le symbole $\lceil x\rceil$ désigne le plus petit entier supérieur ou égal à $x$. C’est l’arrondi qui garantit le quota minimal.

### Q2.3

> [!INDICATION]
> Mesurer les deux côtés d’une place entre leurs traits de délimitation, puis appliquer l’échelle avant de convertir les millimètres en mètres.

#### Solution

Sur le DT3 au 1/180, on mesure environ 28 mm de longueur et 19 mm de largeur. Une longueur réelle vaut 180 fois la longueur mesurée dans la même unité.

$$L=\frac{180\times28}{1\,000}\,\mathrm{m}$$

$$l=\frac{180\times19}{1\,000}\,\mathrm{m}$$

La place mesure environ **5,04 m de long sur 3,42 m de large**.

> [!PIEGE]
> Un centimètre du plan représente 1,80 m sur le parking. Cette correspondance suppose une impression sans agrandissement ni réduction.

### Q2.4

> [!INDICATION]
> Comparer séparément chacun des côtés au minimum correspondant dans le DT3.

#### Solution

La longueur dépasse de 4 cm le minimum de 5 m et la largeur dépasse de 12 cm le minimum de 3,30 m. **Les dimensions sont conformes aux prescriptions du DT3.** Les trois places adaptées figurent sur le plan avec leur signalisation.

Une aire suffisante pourrait encore masquer un manque de largeur pour sortir le fauteuil.

### Q2.5

> [!INDICATION]
> Repérer les deux points noirs qui délimitent la zone 3 et les cotes correspondantes.

> [!INDICATION]
> Que demande le DT3 aux extrémités de chaque plan incliné ? Examiner où se situe la zone 4.

#### Solution

La zone 3 monte de **325,18 m à 325,62 m** sur une longueur en plan de **9,16 m** (DT3). Le dénivelé est la différence des altitudes.

$$h=(325{,}62-325{,}18)\,\mathrm{m}$$

$$p=\frac{h}{L}$$

La division de 0,44 par 9,16 donne environ 0,048, soit

$$\boxed{p\approx 4{,}8\,\%}$$

La pente de la zone 3 respecte la limite de 5 %. Le DT3 exige un palier en haut et en bas de chaque plan incliné, quelle que soit sa longueur. **La zone 4 sert de palier en haut de la zone 3 et en bas de la zone 5.** L’égalité des cotes à 325,62 m aux deux extrémités confirme que le palier est horizontal. Cet espace d’environ 2 m sur 2 m contient le rectangle minimal de 1,20 m sur 1,40 m. Les tronçons de 9,16 m et de 9,48 m sont chacun plus courts que l’espacement maximal de 10 m prévu entre les paliers dès que la pente atteint 4 %.

> [!PIEGE]
> Le rapport 0,048 se multiplie par cent pour l’exprimer en pourcentage. Appliquer la règle des paliers d’extrémité quelle que soit la pente du plan incliné.

### Q2.6

> [!INDICATION]
> Quelle distance sépare deux contacts successifs d’une même marque sur le pneu avec le sol ?

> [!INDICATION]
> Convertir le diamètre en mètres et calculer la distance parcourue en deux tours.

#### Solution

Le pédiluve mesure **4,29 m**. En roulement sans glissement, une roue de diamètre $D$ avance d’une circonférence par tour.

$$C=\pi D$$

$$C\approx 1{,}916\,\mathrm{m}$$

$$n=\frac{L_{\text{pédiluve}}}{\pi D}$$

Avec un diamètre de 0,610 m, deux tours nécessitent environ 3,83 m. **La roue effectue environ 2,24 tours dans le pédiluve. La longueur est suffisante.**

La marge disponible vaut

$$\Delta L=L_{\text{pédiluve}}-2\pi D$$

$$\Delta L\approx0{,}46\,\mathrm{m}$$

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

Cette option porte sur la résistance du poteau de l’auvent.

**Rappel de cours.** Une charge surfacique multipliée par la surface de toiture donne une force. Cette force divisée par l’aire de la section du poteau donne une contrainte. Un newton par millimètre carré équivaut à un mégapascal.

### Q3.1

> [!INDICATION]
> Suivre le chemin des efforts depuis la portion de toiture repérée sur le DT4 jusqu’au sol.

#### Solution

L’auvent abrite les usagers de la pluie et de la neige. Le poteau **reprend le poids propre et les charges climatiques** de la portion d’auvent de 34,76 m² qui lui revient et les transmet à sa fondation.

### Q3.2

> [!INDICATION]
> Les forces tendent-elles à allonger le poteau, à le raccourcir, à le courber ou à le faire tourner ?

#### Solution

Les forces sont opposées, sur l’axe du poteau et dirigées vers son intérieur. Elles tendent à le raccourcir. C’est une **compression simple**.

### Q3.3

> [!INDICATION]
> Passer d’une charge par mètre carré à une force sur la surface portée.

> [!INDICATION]
> Appliquer à chaque action son propre coefficient du DT4 avant de faire la somme.

#### Solution

Le poids propre $G$ et la charge de neige $S_n$ s’obtiennent en multipliant chaque charge surfacique par la surface d’auvent reprise par le poteau.

$$G=gS$$

$$G=0{,}28\times34{,}76\,\mathrm{kN}$$

$$S_n=s_nS$$

$$S_n=0{,}45\times34{,}76\,\mathrm{kN}$$

On obtient **9,7328 kN pour le poids propre et 15,642 kN pour la neige**. Le DT4 donne la combinaison pondérée

$$F=1{,}35G+1{,}5S_n$$

$$F=(1{,}35\times9{,}7328+1{,}5\times15{,}642)\,\mathrm{kN}$$

$$\boxed{F\approx36{,}6\,\mathrm{kN}}$$

> [!METHODE]
> En pondérant d’abord les charges par mètre carré, on obtient 1,053 kN·m⁻². Sur près de 35 m², on attend donc un peu plus de 35 kN.

### Q3.4

> [!INDICATION]
> Quelle aire du DT4 associer à des newtons pour obtenir des mégapascals ?

> [!INDICATION]
> Par quel facteur faudrait-il multiplier la contrainte pour atteindre la limite élastique ?

#### Solution

Pour la force imposée de 37 kN et la section métallique $A$ de 2 703 mm², la valeur absolue de la contrainte normale vaut

$$|\sigma|=\frac{F}{A}$$

$$|\sigma|=\frac{37\,000}{2\,703}\,\mathrm{N\,mm^{-2}}$$

$$\boxed{|\sigma|\approx13{,}7\,\mathrm{MPa}}$$

Le coefficient de sécurité par rapport à la limite élastique de 235 MPa est

$$s=\frac{R_e}{|\sigma|}$$

$$s=\frac{235\times2\,703}{37\,000}$$

$$\boxed{s\approx17{,}2}$$

**Le tube en acier S235 résiste à la compression simple** dans le modèle adopté.

La contrainte atteint 5,8 % de la limite élastique. Une étude du flambement demanderait aussi la longueur du poteau et ses liaisons.

> [!PIEGE]
> Utiliser l’aire du disque entier au lieu de celle de l’anneau d’acier sous-estimerait la contrainte.

## Partie 4 — Comment contrôler l’accès à la piscine « Boiséo » ?

Le DR1 réunit le plan d’adressage du réseau et la table de vérité de l’alarme.

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Dans un masque, les bits à 1 indiquent la partie réseau. Les autres bits permettent de distinguer les hôtes. En logique binaire, ET exige toutes les entrées à 1, OU en exige au moins une et NON inverse l’état reçu.

### Q4.1

> [!INDICATION]
> Repérer les octets imposés par le masque, puis les adresses déjà utilisées.

#### Solution

Avec le masque `255.255.255.0`, les clients conservent le préfixe `200.128.10`. Les valeurs 0 et 255 du dernier octet sont réservées au réseau et à la diffusion. Le routeur, le serveur et la caisse 2 occupent déjà respectivement 1, 2 et 20. Voici **une affectation possible pour le DR1**.

| Client | Adresse IPv4 |
|---|---|
| Poste de gestion 1 | `200.128.10.4` |
| Poste de gestion bassin-piscine | `200.128.10.3` |
| Caisse 1 | `200.128.10.10` |
| Tourniquet 1 | `200.128.10.200` |
| Tourniquet 2 | `200.128.10.210` |

Les cinq adresses sont distinctes et appartiennent au réseau `200.128.10.0/24`.

### Q4.2

> [!INDICATION]
> Compter les combinaisons d’un octet, puis retirer les adresses réservées et celles des appareils du schéma.

#### Solution

Les huit bits d’hôte donnent 256 adresses. Après déduction des deux adresses réservées et de celles des huit équipements du DR1, il reste

$$N_{\text{libres}}=2^8-2-8$$

soit **246 clients supplémentaires**.

Le DR1 compte deux postes de gestion, deux caisses, deux tourniquets, un serveur et un routeur.

### Q4.3

> [!INDICATION]
> Associer chaque demande au sens détecté qui la contredit.

> [!INDICATION]
> Quelle variable porte la barre de négation ? Traiter ensemble les lignes avec acquittement.

#### Solution

Une sortie demandée (SD) et une entrée détectée (SED) signalent un contresens. Il en va de même pour une entrée demandée (ED) et une sortie détectée (SSD). L’acquittement (AA) inhibe l’alarme dans les deux cas.

$$\mathrm{ALARME}=\bigl((\mathrm{SD}\cdot\mathrm{SED})+(\mathrm{ED}\cdot\mathrm{SSD})\bigr)\cdot\overline{\mathrm{AA}}$$

| SD | SED | ED | SSD | AA | ALARME |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 1 | 0 | **1** |
| 0 | 0 | 0 | 0 | 1 | **0** |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 |

La ligne 2 contient une demande de sortie seule. Les lignes 3 et 4 correspondent aux deux contresens possibles. Dès la ligne 5, l’acquittement impose une sortie nulle.

> [!METHODE]
> Respecter l’ordre des colonnes du DR1. Ici, SED suit immédiatement SD, bien que la liste des définitions commence par les deux demandes.

### Q4.4

> [!INDICATION]
> Partir des parenthèses intérieures et représenter un bloc par opération.

#### Solution

Les deux portes ET de gauche détectent chacune un contresens. Leurs sorties alimentent une porte OU. La dernière porte ET reçoit le résultat du OU et le signal d’acquittement inversé.

```text
      ┌───┐
SD  ──┤   │
      │ & ├──┐   ┌────┐
SED ──┤   │  └───┤    │
      └───┘      │ ≥1 ├──┐   ┌───┐
      ┌───┐  ┌───┤    │  └───┤   │
ED  ──┤   │  │   └────┘      │ & ├── ALARME
      │ & ├──┘           ┌───┤   │
SSD ──┤   │              │   └───┘
      └───┘              │
AA  ──[1]▷───────────────┘
```

Le triangle à la sortie du bloc `1` matérialise la **négation de AA**.

`&` traduit ET et `≥1` traduit OU. Aux lignes 3 et 7 du DR1, seul l’acquittement change. La sortie passe bien de 1 à 0.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine « Boiséo » et gérer le chauffage des bassins ?

Des toitures aux bassins, on suit la conversion du rayonnement en chaleur puis la commande de l’appoint.

**Rappel de cours.** Le watt mesure une puissance et le wattheure une énergie. Multiplier les kWh par m² et par jour du DT6 par une surface donne des kWh par jour.

### Q5.1

> [!INDICATION]
> Repérer les quatre cotes rouges sur le DT5 et calculer chaque aire séparément.

#### Solution

Les deux surfaces du DT5 s’obtiennent en multipliant leur longueur par leur largeur.

$$S_1=23{,}79\times10{,}48\,\mathrm{m^2}$$

$$S_1=249{,}3192\,\mathrm{m^2}$$

$$S_2=15{,}07\times8{,}25\,\mathrm{m^2}$$

$$S_2=124{,}3275\,\mathrm{m^2}$$

Les terrasses sont disjointes. Leurs aires s’ajoutent.

$$S_t=S_1+S_2$$

$$\boxed{S_t\approx373{,}65\,\mathrm{m^2}}$$

### Q5.2

> [!INDICATION]
> Repérer la colonne par son unité et la ligne qui résume une année complète.

#### Solution

La ligne « Annuel » du DT6 donne l’énergie solaire quotidienne moyenne reçue par unité de surface horizontale à La Broque.

$$\boxed{I=3{,}05\,\mathrm{kWh\,m^{-2}\,jour^{-1}}}$$

Les 5,54 kWh par m² et par jour de juin surestimeraient l’apport moyen sur l’année.

### Q5.3

> [!INDICATION]
> Avec les valeurs imposées ici, quelle opération élimine les mètres carrés de l’unité finale ?

#### Solution

Pour les valeurs imposées de 3 kWh par m² et par jour et de 350 m², l’énergie incidente quotidienne vérifie

$$W_{\mathrm{tq}}=I S_t$$

$$W_{\mathrm{tq}}=3\times350\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{W_{\mathrm{tq}}=1\,050\,\mathrm{kWh\,jour^{-1}}}$$

Ce total précède les pertes des capteurs.

### Q5.4

> [!INDICATION]
> Vérifier la valeur de départ de cette question et convertir le pourcentage en nombre décimal.

#### Solution

La question fixe cette fois l’énergie incidente à 1 000 kWh par jour. Les capteurs thermiques en récupèrent 80 %.

$$W_{\mathrm{psth}}=\eta W_{\mathrm{tq}}$$

$$W_{\mathrm{psth}}=0{,}80\times1\,000\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{W_{\mathrm{psth}}=800\,\mathrm{kWh\,jour^{-1}}}$$

Les 200 kWh restants ne sont pas transmis à l’eau sous forme de chaleur utile.

> [!PIEGE]
> Les 840 kWh que l’on obtiendrait à partir de 1 050 kWh correspondraient aux données de Q5.3.

### Q5.5

> [!INDICATION]
> Le losange contient déjà le signe « supérieur à ». Exprimer le seuil à partir de la température de l’eau.

> [!INDICATION]
> Examiner l’égalité avant de remplir les deux blocs de commande.

#### Solution

Après lecture de la température de l’eau $T_b$ et de celle du fluide solaire $T_{\mathrm{cps}}$, le test du DR2 est

$$T_{\mathrm{cps}}>T_b+50\,^\circ\mathrm{C}$$

| Branche | Commande du chauffage par pompe à chaleur (ChPC) |
|---|---|
| Oui, à droite | **ARRÊT** |
| Non, vers le bas | **MARCHE** |

Les branches rejoignent la boucle de lecture. **À l’égalité, la pompe fonctionne.** L’apport solaire reste utilisé dans les deux cas.

Avec une eau à 28 °C, le seuil est de 78 °C. À 78 °C de fluide solaire, on suit la branche « Non ». À 79 °C, on suit la branche « Oui ».

> [!METHODE]
> Tester une valeur de chaque côté du seuil et la valeur du seuil permet de contrôler le sens de l’inégalité et le cas d’égalité.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

On dimensionne le chauffage du centre puis on estime la durée de chauffe après remplissage.

**Rappel de cours.** Une énergie primaire existe dans la nature. Une énergie secondaire résulte d’une transformation. Le caractère renouvelable concerne le renouvellement de la ressource à l’échelle humaine.

### Q6.1

> [!INDICATION]
> Suivre les branches du DT2 consacrées à la gestion de l’énergie. Pour chaque apport, identifier sa forme à l’arrivée et son mode de production.

#### Solution

Le DT2 distingue trois apports d’énergie.

| Apport | Nature | Origine |
|---|---|---|
| Rayonnement solaire | Primaire | Renouvelable |
| Gaz naturel | Primaire | Non renouvelable, fossile |
| Électricité du réseau | Secondaire | Produite à partir de sources renouvelables ou non, selon le mix électrique |

Une pompe à chaleur utilise l’électricité pour transférer de la chaleur. Le DT2 compte l’apport électrique une seule fois.

### Q6.2

> [!INDICATION]
> Chercher quelle ressource locale peut être valorisée dès qu’elle est disponible et expliquer l’effet sur les achats d’énergie.

#### Solution

**Le solaire thermique est prioritaire.** Le rayonnement est renouvelable et disponible sans achat de combustible. Sa valorisation réduit les achats de gaz et d’électricité nécessaires pour fournir la même quantité de chaleur. La disponibilité varie avec l’ensoleillement. Le centre a donc besoin d’un appoint pour maintenir la température de consigne.

### Q6.3

> [!INDICATION]
> La puissance indiquée pour les pompes concerne-t-elle une seule pompe ou l’ensemble ?

#### Solution

En fonctionnement simultané à pleine puissance, les panneaux, l’ensemble des trois pompes à chaleur et la chaudière fournissent au maximum

$$P_{\max}=P_{\text{solaire}}+P_{\mathrm{PAC}}+P_{\text{chaudière,max}}$$

$$P_{\max}=(45+75+700)\,\mathrm{kW}$$

$$\boxed{P_{\max}=820\,\mathrm{kW}}$$

> [!PIEGE]
> Les 75 kW comprennent déjà les trois pompes.

### Q6.4

> [!INDICATION]
> Équilibrer la demande et les contributions des trois systèmes. Quelle part de la puissance de la chaudière reste inutilisée ?

#### Solution

Dans le bilan nominal de l’ensemble du bâtiment, le besoin est de 300 kW. Les deux sources prioritaires en couvrent 120 kW.

$$P_{\mathrm{ch}}=P_{\text{besoin}}-P_{\text{solaire}}-P_{\mathrm{PAC}}$$

$$P_{\mathrm{ch}}=(300-45-75)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{ch}}=180\,\mathrm{kW}}$$

La marge de puissance de la chaudière est donc

$$P_{\text{marge}}=P_{\text{chaudière,max}}-P_{\mathrm{ch}}$$

$$P_{\text{marge}}=(700-180)\,\mathrm{kW}$$

$$\boxed{P_{\text{marge}}=520\,\mathrm{kW}}$$

On retrouve les 520 kW en retranchant les 300 kW de besoin aux 820 kW de capacité totale, puisque les deux autres systèmes fonctionnent à pleine puissance.

> [!METHODE]
> Le DR2 réserve le gaz à la chauffe initiale des bassins. Le bilan de Q6.4 inclut aussi le chauffage des locaux.

### Q6.5

> [!INDICATION]
> Convertir le volume en masse et calculer la hausse de température. Lire l’unité de la chaleur massique.

> [!INDICATION]
> Pour convertir les kilowattheures, exprimer les kilowatts en watts et les heures en secondes.

#### Solution

La masse volumique de l’eau est prise égale à 1 000 kg par mètre cube.

$$m=\rho V$$

$$m=1\,000\times660\,\mathrm{kg}$$

$$\Delta\theta=\theta_{\text{finale}}-\theta_{\text{initiale}}$$

$$\Delta\theta=(28-12)\,^\circ\mathrm{C}$$

Les 660 000 kg d’eau doivent gagner 16 °C. Il faut 4 185 J par kilogramme et par degré.

$$W_{\mathrm{th}}=m C_p\Delta\theta$$

$$W_{\mathrm{th}}=660\,000\times4\,185\times16\,\mathrm{J}$$

$$\boxed{W_{\mathrm{th}}=44\,193\,600\,000\,\mathrm{J}}$$

Un kilowattheure est l’énergie fournie à 1 000 W pendant 3 600 s.

$$1\,\mathrm{kWh}=3\,600\,000\,\mathrm{J}$$

On divise donc la valeur en joules par 3 600 000.

$$\boxed{W_{\mathrm{th}}=12\,276\,\mathrm{kWh}}$$

> [!PIEGE]
> Une hausse de 16 °C est aussi une hausse de 16 K. Un écart de température se conserve lors de cette conversion.

### Q6.6

> [!INDICATION]
> Avec une énergie en kWh, quelle unité de puissance donne une durée en heures ?

> [!INDICATION]
> Comparer la puissance affectée à l’eau à la marge calculée en Q6.4.

#### Solution

À puissance constante, l’énergie reçue est proportionnelle à la durée.

$$W_{\mathrm{th}}=P_{\text{disponible}}\,t$$

Avec une puissance utile constante de 500 kW affectée à l’eau, la durée de chauffe hors pertes est

$$t=\frac{W_{\mathrm{th}}}{P_{\text{disponible}}}$$

$$t=\frac{12\,276}{500}\,\mathrm{h}$$

$$\boxed{t=24{,}552\,\mathrm{h}}$$

Il faut environ **24 h 33 min**. La chaudière de 700 kW permet de consacrer 500 kW au réchauffage après remplissage tout en assurant les 180 kW d’appoint calculés en Q6.4. Elle réduit ainsi le délai de remise en service.

La fraction d’heure se convertit en minutes en multipliant 0,552 par 60. Les pertes thermiques peuvent allonger cette durée.

## Partie A — Comment garantir un transport confortable et en toute sécurité de la PMR ?

Le mât reste fixe. On construit deux positions du bras sur le DRS1, puis on compare les commandes du vérin sur le DRS2.

**Rappel de cours.** Dans une rotation plane, chaque point hors du pivot décrit un arc de cercle autour de celui-ci. Tous tournent du même angle. Sur une courbe de vitesse en fonction du temps, la pente donne l’accélération et l’aire algébrique donne le déplacement.

### QA.1

> [!INDICATION]
> Retrouver dans le DTS1 l’exigence de position. Identifier les surfaces de référence sur le DRS1.

#### Solution

L’exigence 1.1.3.1 du DTS1 fixe une hauteur minimale de **650 mm** pour le centre de gravité de la personne. Sur le DRS1, on inscrit **650 mm dans chacune des deux cases**, de la plage au niveau de $G$ et du fond du bassin au niveau de $G_1$.

Mesurer verticalement depuis la surface située sous la personne. Pour la position immergée, c’est le fond du bassin.

### QA.2

> [!INDICATION]
> Où placer la pointe sèche du compas pour tracer les deux trajectoires ?

#### Solution

Le bras (2) pivote par rapport au mât fixe (1). Son mouvement dans le plan est une **rotation de centre B**. Les distances au pivot restent constantes.

| Trajectoire sur le DRS1 | Tracé |
|---|---|
| $T_{C\in 2/1}$ | Grand arc de cercle de centre $B$ et de rayon $BC$, à droite |
| $T_{A\in 2/1}$ | Petit arc de cercle de centre $B$ et de rayon $BA$, à gauche |

> [!PIEGE]
> La tige coulisse par rapport au corps du vérin. Par rapport au mât, son attache $A$ suit l’arc imposé par le bras.

### QA.3

> [!INDICATION]
> L’accrochage appartient au bras et le harnais conserve sa longueur. Comment exploiter la position immergée déjà placée ?

#### Solution

1. Sur le dessin, prendre au compas l’écartement entre $C$ et $G$ en position haute.
2. Tracer la verticale passant par $G_1$. Reporter sur cette verticale, vers le haut, la distance prise au compas.
3. Appeler **$C_1$** le point ainsi obtenu. Il doit coïncider, à la précision du dessin, avec le grand arc de trajectoire de $C$.

Les deux distances à contrôler sont

$$C_1G_1=CG$$

$$BC_1=BC$$

Le harnais est suspendu. C’est ce qui impose le report vers le haut.

### QA.4

> [!INDICATION]
> Repérer le pivot entre les extrémités alignées du bras. Reproduire cet alignement avec le point de QA.3.

> [!INDICATION]
> Mesurer les longueurs depuis l’attache fixe. Quelle différence donne la course ?

#### Solution

Le bras est rigide. On prolonge la droite $C_1B$ au-delà de $B$ jusqu’au petit cercle de rayon $BA$. L’intersection donne $A_1$. Le segment $[A_1C_1]$ matérialise le bras abaissé.

À l’échelle 1/18, chaque longueur réelle est 18 fois la lecture sur le dessin.

| Segment | Lecture sur DRS1 | Longueur réelle estimée |
|---|---|---|
| $DA$ | 50 mm | 900 mm |
| $DA_1$ | 64 mm | 1 152 mm |

$$c=DA_1-DA$$

$$c\approx18(64-50)\,\mathrm{mm}$$

La différence lue donne 252 mm, soit **environ 250 mm de course utile** à la précision du tracé.

Quand $C$ descend, $A$ monte de l’autre côté du pivot. Le vérin s’allonge bien.

> [!METHODE]
> Un millimètre sur le tracé représente 18 mm en réalité. Au vu de cette précision, on retient environ 1 150 mm pour la longueur du vérin en position basse.

### QA.5

> [!INDICATION]
> Dans la branche 1.3 du DTS1, repérer les exigences de durée et de confort. Identifier le point dont on limite le balancement.

#### Solution

Le DTS1 impose **5 s au maximum pour l’entrée dans l’eau** (1.3.3) et une **accélération de balancement de la personne limitée à 0,8 m·s⁻² en valeur absolue** (1.3.2).

Le DTS3 donne la composante horizontale de l’accélération de $G$. L’accélération de la tige se calcule séparément à partir du DTS2.

### QA.6

> [!INDICATION]
> Relever sur le DTS2 la fin du freinage. Sur le DTS3, examiner aussi les creux des courbes.

> [!INDICATION]
> Compléter séparément les deux lignes du tableau. Pour le meilleur essai, calculer la pente du segment montant du DTS2.

#### Solution

La durée se lit au retour à zéro de la vitesse sur le DTS2. On compare le plus grand écart à zéro des courbes d’accélération de $G$ sur le DTS3 à la limite de confort.

| Critère du DRS2 | Test 1 | Test 2 | Test 3 |
|---|---|---|---|
| Durée | 4,5 s, validé | 5 s, validé | 6 s, non validé |
| Pic absolu estimé en m·s⁻² | 1,1 (non validé) | 0,7 (validé) | 0,3 (validé) |

Le test 1 est trop brusque, le test 3 trop long. **Seul le test 2 vérifie les deux critères du DRS2.** La durée limite de 5 s est admise.

Pour le test 2, la phase d’accélération dure **1 s**. La vitesse augmente linéairement pendant cette phase.

$$a_{\text{tige}}=\frac{V_f-V_i}{t_f-t_i}$$

$$a_{\text{tige}}=\frac{0{,}033-0}{1-0}\,\mathrm{m\,s^{-2}}$$

$$\boxed{a_{\text{tige}}=0{,}033\,\mathrm{m\,s^{-2}}}$$

> [!PIEGE]
> À 4 s, les trois essais commencent à ralentir. La durée totale inclut encore le freinage.

### QA.7

> [!INDICATION]
> Quelle distance la tige parcourrait-elle à vitesse maximale pendant tout le mouvement ?

> [!INDICATION]
> Décomposer le trapèze de vitesse en deux triangles et un rectangle.

#### Solution

La géométrie impose une **course minimale d’environ 250 mm**. Le test 2 prescrit une **vitesse de plateau de 0,033 m·s⁻¹** et une **accélération initiale de 0,033 m·s⁻²**.

Même à vitesse maximale pendant 5 s, la tige ne parcourrait que 165 mm. La distance réelle de l’essai est plus courte car la tige doit accélérer et ralentir.

| Intervalle | Aire sous la courbe de vitesse du test 2 | Déplacement |
|---|---|---|
| De 0 à 1 s | Triangle de base 1 s et de hauteur 33 mm·s⁻¹ | 16,5 mm |
| De 1 à 4 s | Rectangle de base 3 s et de hauteur 33 mm·s⁻¹ | 99 mm |
| De 4 à 5 s | Triangle de base 1 s et de hauteur 33 mm·s⁻¹ | 16,5 mm |

$$d=d_{\text{acc}}+d_{\text{plateau}}+d_{\text{déc}}$$

$$\boxed{d=132\,\mathrm{mm}}$$

**La validation du DRS2 porte sur la durée et le confort.** Si le profil s’applique à la totalité du débattement de QA.4, il manque environ 118 mm. On ne peut donc pas conclure que les trois performances sont atteintes simultanément.

> [!METHODE]
> Le produit de la vitesse maximale par la durée donne une borne supérieure de la distance, même si l’aire sous la courbe est difficile à calculer.

## Partie B — Comment diagnostiquer l’efficience de la chaîne d’énergie de l’appareil ?

Lors de l’extraction du socle, la charge du vérin change. On cherche les pertes de puissance dans cette phase.

**Rappel de cours.** Un rendement rapporte la puissance utile à la puissance absorbée. Dans une chaîne sans dérivation, la sortie d’un étage alimente le suivant. Les rendements se multiplient.

### QB.1

> [!INDICATION]
> Reporter le début de la référence dans les cases du DTS4. Suivre les traits qui relient les codes aux rubriques « Voltage », « Charge nominale » et « Course ».

#### Solution

Le DTS4 permet de décoder la référence `MAX30-A 650 930 A25100-516` du vérin électrique.

| Code | Caractéristique |
|---|---|
| 0 après MAX3 | **Tension continue de 24 V** |
| A après le tiret | **Charge nominale de 8 000 N** |
| 650 930 | **Course totale de 650 mm**, rangement compris |

La course totale est celle dont on dispose jusqu’au repli complet. Le mouvement étudié en partie A n’en mobilise qu’une fraction.

### QB.2

> [!INDICATION]
> Isoler la charge effective dans la définition du facteur de sécurité. Vérifier l’ordre de grandeur sur le graphique central du DTS5 à l’abscisse de la course totale.

> [!INDICATION]
> Sur les deux graphiques du bas, l’abscisse représente désormais une force. Conserver le style de trait qui correspond à la référence de QB.1.

#### Solution

La charge nominale est celle que définit le code A du vérin. On utilise le facteur de sécurité donné dans l’énoncé.

$$S=\frac{F}{F_e}$$

$$F_e=\frac{F}{S}$$

$$\boxed{F_e=4\,000\,\mathrm{N}}$$

À 650 mm de course, le graphique central du DTS5 pour un facteur de 2 confirme une charge voisine de 4 000 N.

En partant de 4 000 N, on trace une verticale jusqu’au trait noir continu de chacun des deux diagrammes. La projection sur les ordonnées donne environ **2,6 A** et **6 mm·s⁻¹**. Il faut diviser la vitesse par 1 000 pour l’exprimer en mètres par seconde.

$$\boxed{V\approx0{,}006\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Le trait gris discontinu décrit un autre modèle, de charge nominale 4 000 N. La charge effective fixe le point de lecture sur la courbe du vérin installé. Elle ne change pas sa référence.

### QB.3

> [!INDICATION]
> Identifier les deux grandeurs électriques aux bornes du vérin, puis les deux grandeurs mécaniques au niveau de la tige. Pour l’effort, reprendre la charge effective de l’extraction.

#### Solution

La puissance électrique absorbée sous tension continue vaut

$$P_{\mathrm{abs}}=UI$$

$$P_{\mathrm{abs}}=24\times2{,}6\,\mathrm{W}$$

$$\boxed{P_{\mathrm{abs}}=62{,}4\,\mathrm{W}}$$

L’effort de la tige est parallèle à sa vitesse. La puissance mécanique utile vaut

$$P_u=F_e V$$

$$P_u=4\,000\times0{,}006\,\mathrm{W}$$

$$\boxed{P_u=24\,\mathrm{W}}$$

Le vérin fournit moins de puissance mécanique qu’il ne reçoit de puissance électrique. L’écart correspond aux pertes dans le moteur, le réducteur et le système vis-écrou pris ensemble.

> [!METHODE]
> Pour le produit d’une force et d’une vitesse, vérifier que les unités donnent des newtons-mètres par seconde, donc des watts. Un résultat en milliers de watts ici signalerait l’oubli de la conversion des millimètres.

### QB.4

> [!INDICATION]
> Entourer sur le DTS6 le bloc « Vérin électrique ». Vérifier quels composants sont déjà pris en compte dans son rendement.

> [!INDICATION]
> Imaginer qu’une unité d’énergie entre dans le variateur. Quelle fraction arrive au vérin, puis au bras et enfin à la sortie de chaîne ?

#### Solution

Le rendement du vérin est le rapport de sa puissance utile à sa puissance absorbée.

$$\eta_{\text{vérin}}=\frac{P_u}{P_{\mathrm{abs}}}$$

$$\boxed{\eta_{\text{vérin}}\approx38{,}5\,\%}$$

Le variateur, le vérin et le bras se succèdent dans la chaîne de puissance du DTS6.

$$\eta_g=\eta_1\,\eta_{\text{vérin}}\,\eta_2$$

$$\eta_g=0{,}82\times\frac{24}{62{,}4}\times0{,}76$$

$$\boxed{\eta_g\approx24\,\%}$$

En conservant la fraction du vérin jusqu’au bout, le produit vaut environ 0,2397. Il est inférieur à chaque rendement individuel.

### QB.5

> [!INDICATION]
> À énergie stockée fixée, relier le rendement au travail disponible par cycle. Identifier l’étage où se perd la plus grande fraction de la puissance reçue.

#### Solution

En extraction, la chaîne restitue environ **24 % de l’énergie fournie par la batterie**. À travail utile fixé, les pertes augmentent l’énergie consommée par manœuvre et réduisent donc l’autonomie.

Le vérin dissipe à lui seul 38,4 W, différence entre 62,4 W et 24 W. **Le vérin est le premier poste de pertes.**

Pour comparer les pertes en watts, on calcule les puissances à la sortie de la batterie et à la sortie du bras.

$$P_{\text{batterie}}=\frac{P_{\mathrm{abs}}}{\eta_1}$$

$$P_{\text{sortie}}=\eta_2 P_u$$

| Étage | Puissance reçue | Puissance transmise | Pertes |
|---|---|---|---|
| Variateur | 76,1 W | 62,4 W | 13,7 W |
| Vérin | 62,4 W | 24,0 W | 38,4 W |
| Bras | 24,0 W | 18,2 W | 5,8 W |

Le bilan vaut pour l’extraction étudiée. Pour déterminer le nombre de cycles complets par charge, il faudrait connaître l’énergie consommée dans chacune des phases du cycle.

## Partie C — Comment optimiser le rapport résistance/masse afin d’obtenir une durée de vie plus longue du système ?

On localise la section la plus sollicitée du bras, puis on distingue deux choix. La géométrie agit sur la contrainte en flexion. La nuance du matériau doit offrir une rigidité suffisante pour sa masse, résister à l’effort et convenir au milieu aquatique.

**Rappel de cours.** Le module d’Young $E$ caractérise la rigidité élastique du matériau. La limite élastique $R_e$ sert à vérifier que la sollicitation ne laisse pas de déformation permanente. Le moment quadratique $I_{Gz}$ dépend de la répartition de la matière dans la section autour de l’axe considéré.

### QC.1

> [!INDICATION]
> Relever le défaut le plus représenté sur le diagramme circulaire du DTS7. Vérifier sur la série chronologique si son importance tient à une seule année.

#### Solution

Les défauts de structure représentent **47 % des problèmes** recensés dans le DTS7. Ils réapparaissent chaque année de 2011 à 2018, avec notamment un pic de 22 signalements en 2017. Le bras (2) transmet l’effort de levage et porte la personne par le harnais. Sa défaillance compromettrait le maintien de la charge. **Sa résistance doit donc être vérifiée.**

La statistique concerne l’ensemble de la structure. Elle ne précise pas la part des défaillances du seul bras.

### QC.2

> [!INDICATION]
> Lire la nature de l’effort interne tracé sur le DTS8. Chercher le point dont l’ordonnée s’éloigne le plus de zéro et lire son abscisse.

#### Solution

Le diagramme de moment fléchissant du DTS8 caractérise une sollicitation de **flexion**. La valeur extrême se situe en $B$, à l’abscisse 360 mm.

$$M_{fz}(B)=-1{,}762\times10^6\,\mathrm{N\,mm}$$

Le dimensionnement utilise le maximum en valeur absolue, soit **1 762 000 N·mm ou 1 762 N·m**.

Le signe indique le sens de la flexion pour la convention choisie.

> [!PIEGE]
> Le diagramme utilise des N·mm. Si l’on conserve le module de flexion en mm³, on garde aussi le moment en N·mm pour obtenir directement des N·mm⁻².

### QC.3

> [!INDICATION]
> Dans la formule de la contrainte, regrouper les deux grandeurs qui dépendent de la forme de la section. À moment fixé, quel rapport peut-on comparer directement dans le DTS9 ?

> [!INDICATION]
> Les hauteurs diffèrent d’un profilé à l’autre. Vérifier dans le tableau l’effet de la distance à la fibre extrême avant de choisir.

#### Solution

La contrainte est la plus forte sur la fibre la plus éloignée de l’axe neutre, à la distance $v$. Le rapport des deux grandeurs géométriques est le module de flexion.

$$W_f=\frac{I_{Gz}}{v}$$

$$\sigma_{\max}=\frac{|M_{fz}|_{\max}}{W_f}$$

Pour un même moment fléchissant, le plus grand module donne la plus faible contrainte. On compare la dernière colonne du DTS9.

| Section | Module de flexion en mm³ |
|---|---|
| Carré plein | 2 929 |
| Rectangle plein | 6 900 |
| Carré creux | 12 380 |
| Rectangle creux | **13 963** |
| Tube circulaire | 10 870 |

Le **rectangle creux** présente le meilleur résultat. Ses dimensions extérieures sont de 40 mm sur 80 mm et ses dimensions intérieures de 34 mm sur 74 mm. La paroi mesure 3 mm d’épaisseur. On place la plus grande dimension verticalement.

Pour vérifier la valeur du tableau, on soustrait le moment quadratique du rectangle intérieur de celui du rectangle extérieur, autour du même axe.

$$I_{Gz}=\frac{BH^3-bh^3}{12}$$

$$I_{Gz}=\frac{40\times80^3-34\times74^3}{12}\,\mathrm{mm^4}$$

On obtient 558 532 mm⁴. La fibre extrême est à mi-hauteur extérieure, soit à 40 mm du centre. En divisant par cette distance,

$$\boxed{W_f\approx13\,963\,\mathrm{mm^3}}$$

> [!METHODE]
> Le tube rond a un moment quadratique plus élevé que le tube carré, mais son module de flexion est inférieur. Cet exemple du DTS9 montre pourquoi le classement doit tenir compte de la distance à la fibre extrême.

### QC.4

> [!INDICATION]
> Isoler le module d’Young dans l’indice de performance. Si la masse volumique double à indice constant, par quel facteur faut-il multiplier le module ?

> [!INDICATION]
> Placer le point de départ sur la première graduation de masse volumique. Tracer une parallèle aux lignes d’équiperformance puis comparer deux points de même abscisse.

#### Solution

L’indice de performance d’une poutre légère et rigide s’écrit

$$M=\frac{\sqrt{E}}{\rho}$$

À indice constant,

$$E=M^2\rho^2$$

Dans le diagramme logarithmique DRS3, la droite d’équiperformance a une pente de 2. Elle passe par les points suivants.

| Masse volumique en kg·m⁻³ | Module d’Young en GPa |
|---|---|
| 1 000 | 1 |
| 2 000 | 4 |
| 10 000 | 100 |

On conserve la région **au-dessus de la droite**, où $M$ augmente à masse volumique donnée. Les candidats repérés en gris foncé appartiennent aux **métaux et alliages** et aux **composites**.

Multiplier la masse volumique par dix multiplie le module par cent à indice constant. Cela donne deux décennies verticales pour une décennie horizontale.

> [!PIEGE]
> Sur une échelle logarithmique, il n’y a pas de zéro. Placer la cote de 1 GPa à la première graduation de masse volumique, soit 1 000 kg·m⁻³.

### QC.5

> [!INDICATION]
> Combiner le moment maximal en valeur absolue et le module de flexion choisi. Vérifier l’unité obtenue avant de poursuivre.

> [!INDICATION]
> La contrainte admissible est la limite élastique divisée par le coefficient de sécurité. Isoler la limite élastique dans l’inégalité.

#### Solution

En B, la contrainte normale maximale se calcule en divisant le moment fléchissant en valeur absolue par le module de flexion.

$$\sigma_{\max}=\frac{|M_{fz}(B)|}{W_f}$$

$$\sigma_{\max}=\frac{1\,762\,000}{13\,963}\,\mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma_{\max}\approx126{,}19\,\mathrm{MPa}}$$

La condition de résistance avec le coefficient de sécurité $c_s$ impose

$$R_e\geq c_s\sigma_{\max}$$

$$R_{e,\min}=3\,\sigma_{\max}$$

$$\boxed{R_{e,\min}\approx378{,}6\,\mathrm{MPa}}$$

On peut contrôler le seuil de 400 MPa retenu pour la suite. Avec un coefficient de 3, il donne une contrainte admissible d’environ 133,3 MPa. Elle est supérieure aux 126,19 MPa calculés.

### QC.6

> [!INDICATION]
> Utiliser l’axe horizontal pour appliquer le seuil de résistance du DRS4. Parmi les repères admissibles, remonter dans le diagramme en suivant l’axe de l’indice de performance.

#### Solution

Sur le DRS4, on trace la verticale à **400 MPa**. Pour isoler les indices $M$ les plus élevés à droite de cette verticale, on trace une horizontale entre les repères des aciers, en haut, et ceux des fontes, plus bas. **La zone d’investigation se situe à droite de la verticale, seuil inclus, et au-dessus de l’horizontale.** Elle contient les repères suivants.

- Acier à teneur moyenne en carbone.
- Acier inoxydable.
- Acier à haute teneur en carbone.
- Acier faiblement allié.

La verticale se place entre 200 et 500 MPa, près de 500 sur l’échelle logarithmique. Le repère de l’acier à basse teneur en carbone est à gauche de cette limite.

### QC.7

> [!INDICATION]
> Réunir le choix de section et la sélection de matériaux. Quel élément de l’environnement de la piscine reste à prendre en compte pour départager les candidats ?

#### Solution

On retient **un tube rectangulaire creux de 40 × 80 × 3 mm en acier inoxydable**, avec la hauteur de 80 mm dans le plan de flexion. La nuance devra présenter une limite élastique d’au moins 400 MPa.

La section creuse éloigne la matière de l’axe neutre et limite la contrainte à masse comparable. Parmi les quatre candidats, l’inox apporte une résistance à la corrosion adaptée à l’atmosphère humide de la piscine. L’acier est également recyclable.

> [!METHODE]
> Une famille de matériaux rassemble plusieurs nuances. La résistance minimale de la nuance reste à spécifier même après le choix de la famille.

## Bilan

Pour reprendre l’étude sans les indications, on peut refaire quatre vérifications.

- **Comparer une mesure à une exigence.** En Q2.5, la limite de pente et le seuil de repos ont des fonctions différentes. En QA.6, la durée et le confort demandent deux courbes distinctes.
- **Contrôler une loi de mouvement.** En QA.7, la pente et l’aire sous la courbe de vitesse donnent deux informations complémentaires. L’essai 2 satisfait le tableau mais couvre 132 mm sur les quelque 250 mm demandés.
- **Définir le système étudié.** En Q6.6, seule la puissance affectée à l’eau détermine le temps de chauffe. En QB.4, le rendement du vérin et celui de la chaîne entière portent sur des entrées et sorties différentes.
- **Justifier un choix de conception.** En QC.3, comparer le module de flexion. En QC.4 et QC.6, séparer le seuil obligatoire de résistance et l’indice à maximiser. En QC.7, compléter le raisonnement par la tenue à la corrosion.

Les notions à revoir en priorité sont la conversion des unités, la lecture d’une courbe à deux échelles logarithmiques, le bilan de puissance et la distinction entre rigidité et résistance.
