# BTS CIM — E4 : conception préliminaire d’un système microtechnique — 20-CDE4CP-ME1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b75ab201598fbe88d379c78e82544db6148dbda4#diff-7ed194d1d915e2d0d12741e9d1b8d641295a5292af2c47418b06c44f2ca35a37) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure **4 heures** et a un coefficient de 2. Elle étudie une imprimante d’étiquettes par transfert thermique. La tête chauffe par colonnes, le galet entraîne le ruban de façon synchronisée, puis une lame mobile sépare l’étiquette. La cassette à reconnaître appartient à une gamme de 26 couleurs. Le cahier des charges fixe notamment la largeur des étiquettes de 3,5 à 24 mm, une vitesse d’impression de 30 mm/s et un cycle de coupe d’au plus 2 s.

| Activités | Travail demandé | Documents à ouvrir |
|---|---|---|
| 1 | Coder la couleur et câbler un contact | TD2 et DR2 |
| 2 et 3 | Dimensionner l’avance, valider le moteur pas à pas et raccorder son driver | DT4, DT9, DT10, DT16, DR2 et DR3 |
| 4 | Construire la séquence des phases, piloter l’impression et dimensionner le voyant | TD5, DT10, DT15 et DR4 |
| 5 et 6 | Comparer les systèmes de coupe, établir les efforts et sélectionner un moteur | DT6, DT11 à DT14 et DR5 à DR6 |
| 7 et 8 | Détecter la fin du tour de coupe et calculer l’autonomie | DT15, DT17, DR7 et TD9 |

Le TD1 conseille 30 min de lecture et 40 min chacune pour les activités 2 et 6. Repérer dès la lecture les valeurs imposées pour la suite des calculs. Les questions sur le codage, la DEL et la conversion de charge sont courtes. Prévoir davantage de temps pour reconstruire les bras de levier de la Q24 et reporter la solution de la Q31 sur les deux vues.

Les schémas, courbes et tableaux graphiques se consultent dans le PDF du sujet. Les nombres précédés d’« environ » à la suite d’une lecture de courbe sont à interpréter à la précision de ses graduations.

## Activité 1 — Conception de l’acquisition « couleur de cassette »

**Rappel de cours.** Chaque contact apporte un bit d’information. Sur une entrée à haute impédance, une résistance de rappel fixe le niveau du nœud lorsque le contact est ouvert. Pour déterminer l’état fermé, remplacer le contact par un conducteur et suivre sa liaison à l’alimentation ou à la masse.

### Q1

> [!INDICATION]
> Associer chaque contact à un chiffre qui prend deux valeurs. Compter les mots possibles lorsque l’on ajoute un détecteur.

#### Solution

Chaque détecteur fournit deux états. Avec $n$ détecteurs, on dispose de $2^n$ codes. Quatre détecteurs donnent 16 codes, cinq en donnent 32. **Cinq détecteurs sont nécessaires.**

### Q2

> [!INDICATION]
> Suivre le sens de circulation de l’information entre le contact et le microcontrôleur, puis regarder la nature des états à reconnaître.

#### Solution

Sur le DR2, garder **ENTRÉE** et **LOGIQUE**. Le microcontrôleur lit chacun des deux états du contact sous la forme d’un niveau bas ou haut.

### Q3

> [!INDICATION]
> Placer d’abord la liaison qui fixe la tension dans le cas du contact fermé.

> [!INDICATION]
> Lorsque le contact s’ouvre, le nœud de lecture doit encore être relié à un potentiel défini. Utiliser la résistance dessinée sur le DR2.

#### Solution

Relier la résistance de rappel de $100\ \mathrm{k\Omega}$ entre **3V3 et PA0**, puis le détecteur entre **PA0 et la masse**.

| État du capot | Contact | Tension sur PA0 |
|---|---|---|
| Absence de puits | Fermé | $0\ \mathrm V$ |
| Présence d’un puits | Ouvert | $3{,}3\ \mathrm V$ |

> [!METHODE]
> Le contact fermé met PA0 au niveau bas et établit un courant de rappel d’environ $33\ \mathrm{\mu A}$. À l’ouverture du contact, l’entrée absorbe un courant négligeable dans le modèle. La chute de tension dans les $100\ \mathrm{k\Omega}$ est alors négligeable et PA0 remonte à 3,3 V.

## Activité 2 — Validation du moteur d’entraînement des rubans

**Rappel de cours.** Un roulement sans glissement convertit un angle en distance selon $s=R\theta$, avec l’angle exprimé en radians. Le même principe donne la vitesse tangentielle à partir de la vitesse angulaire. Un rapport de réduction inférieur à 1 désigne ici la vitesse en sortie divisée par la vitesse à l’entrée, en valeur absolue.

Le sujet fait intervenir deux distances sur le ruban. La première mesure la largeur commune à deux empreintes. La seconde mesure la distance entre les débuts de deux empreintes successives sur le ruban. Les questions 5 et 7 demandent chacune l’angle associé à l’une de ces longueurs.

### Q4

> [!INDICATION]
> Repérer sur la figure 2 la dimension de la pastille parallèle à l’avance du ruban.

> [!INDICATION]
> Entre deux colonnes successives, seule la partie hors de la surface commune constitue l’avance.

#### Solution

La dimension d’un élément chauffant dans le sens de l’avance est $b=0{,}180\ \mathrm{mm}$. Avec un taux de recouvrement $k$ de 20 %, la largeur commune aux colonnes vaut $\Delta s=kb$.

$$\boxed{\Delta s=0{,}036\ \mathrm{mm}}$$

L’écart entre deux impressions vaut $X_{\mathrm{dépl}}=b-\Delta s$.

$$\boxed{X_{\mathrm{dépl}}=0{,}144\ \mathrm{mm}}$$

### Q5

> [!INDICATION]
> Associer $\Delta s$ à un arc à la surface du galet. Faire le produit en croix avec un tour entier.

#### Solution

Sans glissement, le déplacement du ruban est la longueur de l’arc parcouru sur le galet de rayon $R_2=7\ \mathrm{mm}$. Pour le recouvrement $\Delta s$, l’angle en degrés vaut

$$\Delta\Theta_2=\frac{180}{\pi}\frac{\Delta s}{R_2}$$

$$\boxed{\Delta\Theta_2\simeq 0{,}295^\circ}$$

> [!PIEGE]
> La relation $s=R_2\theta$ fournit directement des radians. Le passage aux degrés intervient après ce calcul. La flèche $\Delta s$ représente le recouvrement. La distance entre deux impressions sert à la Q7.

### Q6

> [!INDICATION]
> Comparer l’angle demandé au galet à l’angle délivré par le moteur en un pas. Vérifier l’ordre entrée-sortie du rapport.

#### Solution

Un pas moteur de $\Delta\Theta_m=15^\circ$ produit au galet le déplacement unitaire de la Q5. Le rapport en valeur absolue est donc

$$i_2=\frac{\Delta\Theta_2}{\Delta\Theta_m}$$

$$\boxed{i_2\simeq 0{,}0196}$$

Ce rapport est proche de $1/51$.

### Q7

> [!INDICATION]
> Reprendre la relation entre arc et angle avec $X_{\mathrm{dépl}}$.

> [!INDICATION]
> Exprimer ensuite l’angle obtenu en unités de l’angle du galet par pas moteur.

#### Solution

L’avance utile imposée correspond à l’angle $\Theta_2=(180/\pi)X_{\mathrm{dépl}}/R_2$ en degrés.

$$\boxed{\Theta_2\simeq 1{,}179^\circ}$$

Le nombre de pas est $n=\Theta_2/\Delta\Theta_2$. Le rapport des arcs donne directement $n=0{,}144/0{,}036$. **Il faut quatre pas moteur entre deux colonnes imprimées.**

> [!METHODE]
> Les deux angles se rapportent au même rayon, ce qui permet de simplifier le rapport avant tout calcul numérique. Avec la valeur imposée $i_2=1/51$, le déplacement d’un pas vaut environ $0{,}0359\ \mathrm{mm}$. Quatre pas donnent ainsi environ $0{,}144\ \mathrm{mm}$.

### Q8

> [!INDICATION]
> Calculer la longueur déroulée en un tour du galet, puis convertir la cadence en tours par minute.

#### Solution

Un tour du galet fait avancer le ruban de $\pi D_2$. Pour une vitesse $v$ exprimée en millimètres par seconde, la fréquence de rotation en tours par minute vaut

$$N_{\mathrm{galet\,2}}=\frac{60v}{\pi D_2}$$

$$\boxed{N_{\mathrm{galet\,2}}\simeq 40{,}9\ \mathrm{tr/min}}$$

### Q9

> [!INDICATION]
> Remonter de la sortie à l’entrée avec le rapport imposé.

> [!INDICATION]
> La deuxième conversion utilise le nombre de pas d’un tour moteur donné au DT10.

#### Solution

Avec le rapport imposé $i_2=1/51$, on obtient

$$N_{\mathrm{moteur}}=\frac{N_{\mathrm{galet\,2}}}{i_2}$$

$$\boxed{N_{\mathrm{moteur}}\simeq 2\,087\ \mathrm{tr/min}}$$

Le moteur effectue $n_{\mathrm{tr}}=24$ pas par tour.

$$f_{\mathrm{pas}}=\frac{n_{\mathrm{tr}}N_{\mathrm{moteur}}}{60}$$

$$\boxed{f_{\mathrm{pas}}\simeq 835\ \mathrm{pas/s}}$$

### Q10

> [!INDICATION]
> Écrire le rendement du réducteur au moyen des deux puissances mécaniques.

> [!INDICATION]
> Remplacer chaque puissance par un produit couple-vitesse et simplifier le quotient des vitesses.

#### Solution

Le rendement $\eta_{g2}$ est le rapport de la puissance utile du galet 2 à la puissance que le moteur fournit à cette branche. En utilisant la valeur absolue du rapport de vitesses, il vient

$$C_{\mathrm{moteur},2}=\frac{C_{\mathrm{galet\,2}}\,i_2}{\eta_{g2}}$$

$$\boxed{C_{\mathrm{moteur},2}\simeq 1{,}57\ \mathrm{mN\,m}}$$

Le calcul utilise $C_{\mathrm{galet\,2}}=56\ \mathrm{mN\,m}$ et $\eta_{g2}=0{,}7$.

> [!METHODE]
> Le galet tourne plus lentement que le moteur. Il peut transmettre un couple plus grand à puissance donnée. Pour établir le couple total à l’arbre, les contributions des branches doivent toutes être ramenées à cet arbre. La Q11 fournit ce total, qui tient aussi compte du galet 1 et du dévidoir.

### Q11

> [!INDICATION]
> Prendre le couple de l’ensemble des entraînements et lire le facteur d’échelle de l’axe gauche du DR2.

> [!INDICATION]
> Repérer la frontière de démarrage et celle du régime établi à l’abscisse calculée.

#### Solution

Sur le DR2, placer le point d’abscisse **835 pas/s** et d’ordonnée **40** sur l’échelle de gauche, car le couple total imposé de $4\ \mathrm{mN\,m}$ représente 40 unités de $10^{-4}\ \mathrm{N\,m}$. Le point est sous la courbe *pull-in*, qui indique environ $12\ \mathrm{mN\,m}$ à cette fréquence, et sous la courbe *pull-out*. **Le moteur convient en régime établi et au démarrage ou à l’arrêt selon le diagramme fourni.**

> [!METHODE]
> La frontière pull-out s’applique à la marche à fréquence établie. La frontière pull-in s’applique au démarrage direct et à l’arrêt à la cadence indiquée. Un point entre les deux courbes imposerait des rampes de fréquence. L’ordonnée du point demandé est inférieure à celle des deux courbes.

## Activité 3 — Conception de la commande du moteur d’entraînement des rubans

**Rappel de cours.** Un pont en H permet d’appliquer aux bornes d’un enroulement la polarité voulue. Un driver bipolaire utilise un pont par phase. Une résistance de faible valeur produit une tension proportionnelle au courant. Le comparateur de limitation exploite cette tension pour commander le hachage.

### Q12

> [!INDICATION]
> Comparer les caractéristiques des sorties logiques à celles des bobinages. Considérer aussi la commande du sens du courant dans une phase.

#### Solution

Les sorties du microcontrôleur délivrent des signaux logiques à $3{,}3\ \mathrm V$ sous $4\ \mathrm{mA}$ au maximum. Les phases nécessitent une alimentation de puissance de $9\ \mathrm V$ et un courant de $210\ \mathrm{mA}$ chacune. **Le BD6380 reçoit la commande logique et commute l’alimentation moteur.** Ses ponts en H inversent le courant dans les bobinages et sa régulation en limite l’amplitude.

### Q13

> [!INDICATION]
> Chercher au DT16 les broches d’alimentation moteur, d’alimentation logique et les sorties des deux ponts.

> [!INDICATION]
> Pour chaque bobinage, faire correspondre les deux sorties du pont aux fils identifiés dans le DT10.

#### Solution

Le DT16 donne les broches du BD6380. Le DT10 identifie les fils du moteur. Sur le DR3, réaliser les connexions suivantes.

| Broche | Signal | Connexion |
|---|---|---|
| 9 | VM1 | VH, alimentation moteur 9 à 12 V |
| 10 | OUT1A | A1, fil noir |
| 11 | OUT1B | A3, fil marron |
| 14 | OUT2B | B3, fil jaune |
| 15 | OUT2A | B1, fil orange |
| 16 | VM2 | VH, alimentation moteur 9 à 12 V |
| 24 | VCC | Alimentation logique 3,3 V |
| 23 | VREF | En l’air |

> [!METHODE]
> Suivre une phase de bout en bout avant de raccorder l’autre. Les entrées IN1A et IN1B pilotent le premier pont et sont reliées à PB0 et PB1 sur le DR3. Les entrées IN2A et IN2B sont reliées à PB2 et PB3. Garder cet ordre aux sorties préserve le sens de marche spécifié par la table des phases.

### Q14

> [!INDICATION]
> Identifier dans le DR3 les résistances reliées aux entrées SENSE.

> [!INDICATION]
> Au seuil de limitation, relier la consigne à la tension développée par le courant de phase dans la résistance.

#### Solution

Sur le DR3, chaque résistance de mesure vaut $R_{\mathrm{sense}}=0{,}68\ \mathrm{\Omega}$. Au seuil de régulation, la tension SENSE égale la consigne commune aux entrées VLIM1 et VLIM2.

$$U_{\mathrm{MCU\_VREF}}=R_{\mathrm{sense}}I_{\mathrm{phase}}$$

$$\boxed{U_{\mathrm{MCU\_VREF}}\simeq 0{,}143\ \mathrm V}$$

> [!PIEGE]
> Le DT16 donne un schéma d’application générique. La valeur de la résistance de mesure à employer vient du montage proposé sur le DR3. Le courant demandé est celui de chaque phase, mesuré par sa propre résistance. Les deux comparateurs reçoivent la même consigne.

### Q15

> [!INDICATION]
> Identifier la grandeur physique comparée dans le driver et le périphérique du microcontrôleur qui peut lui fournir une valeur réglée.

#### Solution

Utiliser **une sortie analogique en tension**, fournie par un convertisseur numérique-analogique, pour établir la consigne de $0{,}143\ \mathrm V$. Le sujet ne décrit pas ce convertisseur : le microcontrôleur n’annonce que des sorties logiques à 3,3 V. S’il n’en possède pas, une **sortie MLI (PWM)** de rapport cyclique $0{,}143/3{,}3\approx 4{,}3\ \%$, lissée par un filtre passe-bas RC, donne la même tension moyenne.

## Activité 4 — Conception de la communication et du traitement de l’information

**Rappel de cours.** Sur quatre bits, l’écriture d’un mot logique suit l’ordre du poids fort au poids faible. Une boucle intérieure peut répéter une séquence de commutation pour faire avancer le ruban. Une boucle extérieure décompte les colonnes d’impression. Dans le circuit du voyant, la loi des mailles fixe la tension de la résistance et la loi d’Ohm donne son courant.

### Q16

> [!INDICATION]
> Compter les avances élémentaires dans la longueur totale de l’étiquette. Comparer ce compte aux valeurs maximales des formats proposés.

#### Solution

Le nombre de lignes vaut $N_{\mathrm{ligne}}=L_{\mathrm{étiquette}}/X_{\mathrm{dépl}}$.

$$\boxed{N_{\mathrm{ligne}}=500}$$

Parmi les formats proposés, **l’entier de 16 bits** est le plus petit qui représente 500. Un octet non signé s’arrête à 255.

> [!METHODE]
> Un compteur 8 bits offre 256 états, de 0 à 255. Le nombre 500 demanderait au moins 9 bits sans signe. Le format disponible immédiatement supérieur est l’entier de 16 bits.

### Q17

> [!INDICATION]
> Suivre sur le DT10 l’ordre indiqué par la flèche CW.

> [!INDICATION]
> Réordonner les signes des fils dans l’ordre PB3 à PB0 avant de les traduire en bits.

#### Solution

Dans l’ordre horaire du DT10, les combinaisons 3 et 4 complètent les lignes $n=2$ et $n=3$ du DR4. On code un signe positif par 1 et un signe négatif par 0, puis on range les bits suivant l’ordre du port B.

| $n$ | PB[n] | PB3 (B3, jaune) | PB2 (B1, orange) | PB1 (A3, marron) | PB0 (A1, noir) |
|---|---|---|---|---|---|
| 2 | **0110** | 0 | 1 | 1 | 0 |
| 3 | **1010** | 1 | 0 | 1 | 0 |

> [!METHODE]
> Pour vérifier le remplissage du DR4, comparer deux lignes voisines, y compris lors du retour à la première. Une phase garde sa polarité pendant que l’autre l’inverse. Les deux bits de chacune des phases sont complémentaires dans les quatre états demandés.

### Q18

> [!INDICATION]
> Suivre la variable $n$ depuis sa remise à zéro. Compter les écritures sur le port nécessaires avant d’imprimer une colonne.

> [!INDICATION]
> Utiliser le nombre de colonnes restantes pour compléter le traitement et le test situés après l’appel du sous-programme.

#### Solution

Initialiser $N_{\mathrm{ligne}}$ à 500 à l’entrée de la tâche. Sur le DR4, compléter les trois cases de haut en bas.

| Case | Inscription | Effet |
|---|---|---|
| Test après la temporisation | **$n=4$ ?** | Après les quatre sorties PB[0] à PB[3], imprimer la ligne $N_{\mathrm{ligne}}$. Sinon, écrire PB[n] sur les quatre bits de poids faible. |
| Traitement après l’impression | **$N_{\mathrm{ligne}}\leftarrow N_{\mathrm{ligne}}-1$** | Décompter la ligne imprimée. |
| Test final | **$N_{\mathrm{ligne}}=0$ ?** | Terminer si oui. Sinon, remettre $n$ à zéro et passer à la ligne suivante. |

La simulation de cet algorigramme conserve la temporisation de **1,15 ms par pas** inscrite sur le DR4.

> [!METHODE]
> Le premier test intervient après l’incrémentation de $n$. Ainsi le tableau est lu aux indices 0 à 3 et le sous-programme s’exécute quand le compte arrive à 4. Le compteur extérieur est décrémenté après l’appel, ce qui utilise les indices d’impression de 500 à 1 selon le DR4. Les quatre temporisations totalisent 4,60 ms d’attente par colonne sur ce document. Le rythme de la Q9 correspond à environ $1{,}20\ \mathrm{ms}$ par pas.

### Q19

> [!INDICATION]
> Identifier le type de transistor et le chemin du courant de la DEL. Chercher quel état de sa base le rend conducteur.

#### Solution

Le schéma du TD5 présente un transistor NPN côté masse. Avec **CMD_LED à l’état logique 1**, il sature et permet au courant de circuler de 3V3_BV à la masse à travers $R$ et la DEL D1. **D1 est allumée à l’état haut.**

### Q20

> [!INDICATION]
> Écrire la loi des mailles pour la branche DEL-résistance lorsque le transistor est saturé.

#### Solution

À saturation, la tension collecteur-émetteur est supposée nulle. La loi des mailles donne

$$R=\frac{U_{\mathrm{3V3\_BV}}-V_f}{I_f}$$

À $3{,}3\ \mathrm V$ d’alimentation, $2{,}2\ \mathrm V$ de tension directe et $15\ \mathrm{mA}$ de courant, on obtient

$$\boxed{R\simeq 73{,}3\ \mathrm{\Omega}}$$

### Q21

> [!INDICATION]
> Repérer les deux valeurs normalisées qui encadrent le résultat de la Q20. Comparer leurs écarts à la valeur cherchée.

#### Solution

Les valeurs E12 encadrant la résistance calculée sont $68\ \mathrm{\Omega}$ et $82\ \mathrm{\Omega}$. La valeur la plus proche est **$68\ \mathrm{\Omega}$**. Le courant obtenu avec le modèle du sujet est d’environ $16{,}2\ \mathrm{mA}$.

> [!METHODE]
> Le passage à une valeur de catalogue modifie le point de fonctionnement. Le calcul avec $I=(U_{\mathrm{3V3\_BV}}-V_f)/R$ permet de vérifier le courant obtenu et fournit le courant à utiliser dans le calcul thermique.

### Q22

> [!INDICATION]
> Utiliser la tension aux bornes de la résistance et sa valeur normalisée pour calculer la dissipation.

> [!INDICATION]
> Appliquer le coefficient de sécurité avant de parcourir les références de boîtier par taille croissante.

#### Solution

La puissance dissipée avec la résistance normalisée vaut

$$P_R=\frac{(U_{\mathrm{3V3\_BV}}-V_f)^2}{R}$$

$$P_R\simeq 17{,}8\ \mathrm{mW}$$

En appliquant le facteur de sécurité, la puissance admissible du boîtier doit atteindre $2P_R$, soit $35{,}6\ \mathrm{mW}$. **Le boîtier 0402 convient.** C’est le plus petit du DT15 et il admet $62{,}5\ \mathrm{mW}$.

> [!PIEGE]
> Le facteur de sécurité porte sur la puissance que le composant doit pouvoir dissiper. Dans le tableau du DT15, la puissance de 1/16 W se lit comme 62,5 mW. Comparer les deux puissances dans cette même unité.

## Activité 5 — Choix du système de coupe de l’étiquette

Comparer les trois dispositifs à effort de coupe identique. Le couple de pointe dimensionne l’entraînement, tandis que la géométrie du mécanisme indique le mouvement à donner au moteur pour le retour de la lame. Pour juger la complexité, examiner les liaisons et les formes ajoutées après la roue 3, puisque le train de réduction est commun.

### Q23

> [!INDICATION]
> Examiner le mouvement de la lame en fin de coupe. Identifier comment elle peut revenir à sa position de départ pour chaque solution.

> [!INDICATION]
> Comparer le maximum des couples lus au DT11, au DT12 et au DT13 et examiner le guidage de la lame dans chaque montage.

#### Solution

Les trois solutions utilisent le même réducteur jusqu’à la roue 3. Les efforts de coupe sont identiques dans les simulations du DT11 au DT13. Une notation argumentée sur quatre est la suivante.

| Critère du DR5 | 1 — Engrenage cylindrique | 2 — Pignon-crémaillère | 3 — Excentrique et rainure oblongue |
|---|---|---|---|
| Inversion du moteur | **1**. L’inversion ramène la lame pivotante après la coupe. | **1**. L’inversion ramène la lame en translation après la coupe. | **4**. Un tour dans le même sens entraîne l’aller et le retour. |
| Couple sur la roue 3 | **1**. Environ $372\ \mathrm{mN\,m}$. | **3**. Environ $80{,}6\ \mathrm{mN\,m}$. | **4**. Maximum simulé d’environ $41{,}2\ \mathrm{mN\,m}$. |
| Complexité relative | **3**. La denture à intégrer à la lame s’ajoute à son guidage en pivot. | **2**. La crémaillère et le guidage en translation demandent de tenir l’alignement sur toute la course. | **3**. La lame est sur pivot, avec un axe excentré et une rainure oblongue à réaliser. |
| Somme | **5** | **6** | **11** |
| Classement | **3e** | **2e** | **1re** |

**Choix de la solution 3.** L’excentrique réalise le cycle dans un seul sens et demande le couple maximal le plus faible. La deuxième solution se classe devant la première grâce à son couple plus faible.

> [!METHODE]
> Pour l’excentrique, le couple varie avec l’angle. Le DT13 donne des valeurs échantillonnées sur deux secondes. La comparaison utilise le plus grand échantillon, à 1,60 s (0,041185 N·m), car le réducteur et la motorisation doivent fournir les pointes rencontrées au cours du cycle.

## Activité 6 — Choix de l’actionneur de la chaîne d’énergie du coupe étiquette

**Rappel de cours.** Dans le plan du mécanisme, le moment d’une force autour d’un pivot vaut le produit de la force par la distance perpendiculaire entre le pivot et sa droite d’action. Le signe dépend du sens de rotation qu’elle tend à produire. Pour le réducteur, la puissance mécanique vaut $P=C\omega$ et les rendements des éléments en série se multiplient.

Pour choisir le moteur, déterminer les contraintes de couple et de vitesse à son arbre, puis lire le courant au même point de fonctionnement.

### Q24

> [!INDICATION]
> Commencer par déterminer la direction de l’action entre le pion et le flanc de la rainure. Utiliser le mouvement du pion pour déterminer le sens de l’effort.

> [!INDICATION]
> Écrire les moments d’abord en B sur la lame, puis en D sur la roue. Pour chacune des deux vues, repérer la position relative des points B, C et D sur la rainure.

#### Solution

**24.1 — Direction et sens de l’effort**

En modélisant le contact sans frottement, tracer en C sur le DR6 une flèche **perpendiculaire à la rainure, vers le bas et la droite, dans les deux cas**. L’excentrique est à droite et tourne dans le sens horaire sur la figure a. Il est à gauche et tourne dans le sens trigonométrique sur la figure b. Dans les deux configurations, son action tend à faire pivoter la lame dans le sens horaire et équilibre le moment de l’effort de coupe.

**24.2 — Effort exercé en C**

On isole la lame. L’action au pivot en B a un moment nul en B. L’effort en A est perpendiculaire à $BA$ et l’effort en C est perpendiculaire à $BC$ dans les positions étudiées. En prenant le sens trigonométrique positif, l’équilibre des moments en B s’écrit

$$F_A\,AB-\lVert\vec C_{3\to4}\rVert\,BC=0$$

On en déduit

$$\lVert\vec C_{3\to4}\rVert=\frac{F_A\,AB}{BC}$$

Dans la figure a, $BC$ vaut $BD+e$, soit $57\ \mathrm{mm}$.

$$\boxed{\lVert\vec C_{3\to4}\rVert_a\simeq 4{,}18\ \mathrm N}$$

Dans la figure b, $BC$ vaut $BD-e$, soit $39\ \mathrm{mm}$.

$$\boxed{\lVert\vec C_{3\to4}\rVert_b\simeq 6{,}10\ \mathrm N}$$

**24.3 — Couple d’entraînement de la roue**

Sur la roue isolée, l’action en C est l’opposée de $\vec C_{3\to4}$. Elle est perpendiculaire à $DC$, de longueur $e$. Le couple d’entraînement équilibre son moment en D.

$$\lvert C_{\mathrm{red}}\rvert=e\lVert\vec C_{3\to4}\rVert$$

$$\boxed{\lvert C_{\mathrm{red},a}\rvert\simeq 37{,}6\ \mathrm{mN\,m}}$$

$$\boxed{\lvert C_{\mathrm{red},b}\rvert\simeq 54{,}9\ \mathrm{mN\,m}}$$

Le couple d’entraînement est horaire en a et trigonométrique en b.

> [!METHODE]
> À la première isolation, la droite d’action inconnue passe par C. En prenant le moment en B, on élimine l’action du pivot sans calculer ses composantes. L’effort de coupe tend à tourner la lame dans le sens trigonométrique. L’action du pion exerce donc un moment horaire. À la seconde isolation, appliquer les actions réciproques en C et prendre les moments en D. Une même longueur $DC$ est utilisée dans les deux cas. La différence d’effort provient du bras de levier $BC$.

### Q25

> [!INDICATION]
> Comparer les couples d’entraînement obtenus sur la roue 3. Puis compter les inversions entre le pignon moteur et cette roue.

#### Solution

La configuration a, **roue excentrique en sens horaire**, demande le plus faible couple. Les trois engrènements extérieurs du TD6 inversent chacun le sens de rotation. Vu du même côté des axes, **le moteur doit tourner en sens trigonométrique**.

### Q26

> [!INDICATION]
> Délimiter le réducteur entre le pignon moteur et la roue excentrique. Relever les engrènements et les pivots guidant les mobiles à l’intérieur de ce périmètre.

#### Solution

Le réducteur comprend trois engrènements et trois pivots, ceux des mobiles 1 et 2 et de la roue 3 par rapport au bâti. Le bilan va de l’arbre du moteur à la roue 3.

$$\eta_g=\eta_{\mathrm{eng}}^3\eta_{\mathrm{pivot}}^3$$

$$\boxed{\eta_g\simeq 0{,}625}$$

> [!METHODE]
> Sur le schéma, les deux mobiles composés 1 et 2 ont chacun un arbre commun à leur roue et à leur pignon. Le troisième arbre est celui de la roue excentrique. Compter un pivot par arbre guidé. Le bilan du réducteur commence à la puissance mécanique déjà disponible sur l’arbre moteur.

### Q27

> [!INDICATION]
> Parcourir les engrènements en relevant les nombres de dents de la roue menante et de la roue menée. Les deux roues solidaires d’un mobile partagent la même vitesse.

#### Solution

Un engrènement extérieur donne l’opposé du quotient du nombre de dents du menant par celui du mené. Les roues et pignons d’un même mobile tournent ensemble. En orientant les trois axes d’engrènement de façon identique, le rapport de réduction algébrique est

$$r=-\frac{Z_{\mathrm{pignon\,moteur}}}{Z_{\mathrm{1roue}}}\frac{Z_{\mathrm{1pignon}}}{Z_{\mathrm{2roue}}}\frac{Z_{\mathrm{2pignon}}}{Z_{\mathrm{3roue}}}$$

$$r=-\frac{14}{63}\frac{14}{76}\frac{14}{64}$$

$$\boxed{r\simeq -0{,}00895}$$

Le rapport en valeur absolue est voisin de $1/112$.

> [!METHODE]
> Dans un train composé, transporter la vitesse d’une roue à son pignon solidaire avant de franchir l’engrènement suivant. Le signe fournit le sens de rotation. Pour calculer la durée et le couple en valeur absolue, employer $\lvert r\rvert$.

### Q28

> [!INDICATION]
> Écrire le rendement à partir des produits couple-vitesse et tenir compte de la valeur de couple imposée à la sortie.

#### Solution

Le rapport des puissances mécaniques vaut $\eta_g$. Avec le couple de sortie imposé $C_{\mathrm{red}}=37\ \mathrm{mN\,m}$, le couple moteur en valeur absolue vaut

$$C_m=\frac{\lvert r\rvert C_{\mathrm{red}}}{\eta_g}$$

$$\boxed{C_m\simeq 0{,}530\ \mathrm{mN\,m}}$$

### Q29

> [!INDICATION]
> Traduire le temps maximal d’un cycle en fréquence minimale de la roue 3, puis ramener cette fréquence au moteur.

#### Solution

Le DT6 impose un cycle de découpe d’au plus $t_{\max}=2\ \mathrm s$. Un tour en deux secondes impose à la roue une fréquence minimale de $30\ \mathrm{tr/min}$. La fréquence moteur minimale en tours par minute est

$$N_{m,\min}=\frac{60}{t_{\max}\lvert r\rvert}$$

$$\boxed{N_{m,\min}\simeq 3\,350\ \mathrm{tr/min}}$$

> [!METHODE]
> La limite de deux secondes concerne un tour de l’excentrique, donc le cycle aller-retour de la lame. Le moteur doit effectuer environ 112 tours pendant ce temps. Utiliser le rapport de réduction avant de convertir la vitesse en tours par minute.

### Q30

> [!INDICATION]
> Sur l’abscisse du DT14, exprimer en N·m le couple donné sur le DR6. Lire la vitesse, le courant et la puissance au même point.

> [!INDICATION]
> Examiner chaque caractéristique demandée. La puissance minimale se déduit du couple imposé et de la vitesse minimale.

#### Solution

On utilise $C_m=0{,}50\ \mathrm{mN\,m}$ comme demandé. À ce couple, la puissance mécanique minimale correspondant à la vitesse calculée en Q29 vaut

$$P_{\min}=C_m\frac{2\pi N_{m,\min}}{60}$$

$$P_{\min}\simeq 175\ \mathrm{mW}$$

À $U_m=6\ \mathrm V$, la lecture du DT14 au voisinage de $0{,}00050\ \mathrm{N\,m}$ donne environ $4\,250\ \mathrm{tr/min}$, $72\ \mathrm{mA}$ et $220\ \mathrm{mW}$ pour le RF-300EA-8Z485. Ce point est proche du point tabulé à $0{,}49\ \mathrm{mN\,m}$. Les autres valeurs sont celles du DR6.

| Caractéristique du DR6 | Mabuchi RF-300EA-1D390 | Mabuchi RF-300EA-8Z485 | DC-Maxon RE10-118387 |
|---|---|---|---|
| $N$, minimum $3\,350\ \mathrm{tr/min}$ | $5\,780\ \mathrm{tr/min}$ ✓ | $\approx 4\,250\ \mathrm{tr/min}$ ✓ | $5\,900\ \mathrm{tr/min}$ ✓ |
| $I$, maximum $100\ \mathrm{mA}$ | $110\ \mathrm{mA}$ | $\approx 72\ \mathrm{mA}$ ✓ | $130\ \mathrm{mA}$ |
| $P$, minimum $175\ \mathrm{mW}$ | $330\ \mathrm{mW}$ ✓ | $\approx 220\ \mathrm{mW}$ ✓ | $350\ \mathrm{mW}$ ✓ |

**Le Mabuchi RF-300EA-8Z485 est retenu.** Il fournit la vitesse nécessaire tout en respectant la limite de courant au point demandé. Le cycle prend environ 1,6 s selon $t=60/(\lvert r\rvert N_m)$.

> [!PIEGE]
> Le courant croît avec la charge dans le graphique du DT14. Le point à vide s’applique à un couple nul. Sur le DR6, les trois moteurs sont comparés au couple imposé de $0{,}50\ \mathrm{mN\,m}$. Pour le RF-300EA-8Z485, $P=C_m\omega_m$ redonne environ 220 mW, comme la lecture du DT14. Pour les deux autres, la même relation donne environ 303 et 309 mW, un peu moins que les 330 et 350 mW du DR6 : le seuil de 175 mW reste franchi dans les trois cas.

## Activité 7 — Recherche d’une solution pour actionner le détecteur « Fin de découpe »

**Rappel de cours.** La mise en position définit la position et l’orientation d’une pièce. Le maintien en position empêche la perte des appuis sous l’effort. Ici le capteur est fixe et son levier est actionné par un relief tournant. Le repère angulaire doit se retrouver une fois à chaque tour.

### Q31

> [!INDICATION]
> Repérer les deux perçages et le levier du microrupteur. Chercher sur le bâti un support qui rende ce levier accessible à la roue.

> [!INDICATION]
> Faire correspondre un événement de commutation à une unique orientation de l’excentrique. Suivre l’état du contact au départ et au retour.

#### Solution

Monter le microrupteur à levier du DT15 sur une équerre solidaire du bâti. Pour la **mise en position**, appuyer une face latérale du boîtier contre l’équerre et positionner son contour par un appui latéral et une butée d’extrémité. Pour le **maintien en position**, visser le boîtier à l’équerre par ses deux perçages.

Sur le DR7, ajouter à la roue 3 un **bossage de came unique à rampes**, sur une piste circulaire de sa face libre, à l’intérieur de la denture. Compléter les deux vues ainsi.

| Vue du DR7 | Éléments à tracer |
|---|---|
| Coupe A-A | À droite, repérer le centre D de la roue 3 et tracer la piste concentrique. Au repère initial de l’excentrique, placer la rampe d’entrée du bossage au niveau de l’extrémité du levier. Dessiner le boîtier fixe et son équerre près du secteur supérieur droit, dégagé des autres roues. |
| Vue de côté | Reporter la piste et son relief sur la face de la roue, puis l’équerre et le capteur en vis-à-vis. Le levier se trouve à la hauteur de la piste et s’enfonce axialement sur le bossage. Ménager le jeu nécessaire avec les engrenages et la lame sur toute sa course. |

```text
Coupe A-A, en regard de la roue 3        Vue de côté, au niveau du capteur

                 équerre ── bâti                       bâti ── équerre
                    │                                              │
                 [capteur]                 roue 3 ║           [capteur]
                    ╲ levier                     ║▰ → levier
             .-------●--.                         ║
            (     ⊙ D    )              axe D ────╫──────────
             '----------'                         ║
            ● bossage sur la piste                ▰ relief axial
```

En utilisant le contact normalement ouvert, le bossage le ferme au repère initial. La rotation libère le levier et le contact s’ouvre. **La première refermeture après cette ouverture correspond au retour à la position initiale**, après un tour depuis le même front. Ce front commande l’arrêt du moteur.

> [!METHODE]
> La coupe A-A établit la position angulaire du capteur. La vue de côté permet de contrôler le recouvrement du levier avec la came et l’espace libre pendant la course. Régler la hauteur des rampes pour assurer le basculement du contact à chaque tour dans la course admissible du levier. Pour la commande, attendre l’ouverture au départ avant d’armer l’arrêt sur la fermeture suivante.

## Activité 8 — Validation de la contrainte d’autonomie

**Rappel de cours.** La quantité d’électricité consommée est l’aire sous la courbe du courant en fonction du temps. Un palier fournit l’aire d’un rectangle. Le courant moyen est la hauteur d’un rectangle de même aire sur toute la durée du cycle. La capacité donnée en mA·h se compare à la charge consommée après conversion des durées.

### Q32

> [!INDICATION]
> Utiliser les rectangles du modèle de l’étiquette de 50 mm. Compter les deux coupes et le repos dans la durée totale.

> [!INDICATION]
> Pondérer les niveaux par le temps passé sur chaque palier avant de diviser par la durée du cycle.

#### Solution

Le modèle de DT17 pour une étiquette de 50 mm donne les paliers suivants.

| Phase du cycle | Courant | Durée |
|---|---|---|
| Éjection de la bande morte | $600\ \mathrm{mA}$ | $1\ \mathrm s$ |
| Première coupe | $120\ \mathrm{mA}$ | $2\ \mathrm s$ |
| Éjection et impression | $800\ \mathrm{mA}$ | $1{,}7\ \mathrm s$ |
| Coupe finale | $120\ \mathrm{mA}$ | $2\ \mathrm s$ |
| Repos entre deux impressions | $60\ \mathrm{mA}$ | $10\ \mathrm s$ |

On calcule la moyenne pondérée par les durées des paliers.

$$I_{\mathrm{moy}}=\frac{\sum_k I_k\Delta t_k}{T_{\mathrm{cycle}}}$$

$$I_{\mathrm{moy}}=\frac{600\cdot1+120\cdot2+800\cdot1{,}7+120\cdot2+60\cdot10}{16{,}7}\ \mathrm{mA}$$

$$\boxed{I_{\mathrm{moy}}\simeq 182\ \mathrm{mA}}$$

> [!PIEGE]
> Le relevé en haut du DT17 documente l’essai réalisé sur une étiquette de 72 mm. Les paliers utiles à la question sont ceux du modèle de 50 mm en bas de la page. Le courant de repos se compte pendant dix secondes au total dans le cycle.

### Q33

> [!INDICATION]
> Revenir à l’aire sous la courbe de la Q32. Convertir ensuite l’unité de temps de la seconde à l’heure.

#### Solution

La quantité d’électricité consommée par étiquette dans le cycle de la Q32 est

$$Q_{\mathrm{étiquette}}=I_{\mathrm{moy}}T_{\mathrm{cycle}}$$

En utilisant la somme des aires des paliers, on obtient

$$\boxed{Q_{\mathrm{étiquette}}=3\,040\ \mathrm{mA\,s}}$$

Une heure valant $3\,600\ \mathrm s$, on en déduit

$$\boxed{Q_{\mathrm{étiquette}}\simeq 0{,}8444\ \mathrm{mA\,h}}$$

> [!METHODE]
> Réutiliser l’aire calculée avant l’arrondi de $I_{\mathrm{moy}}$. Une même charge s’exprime par une valeur numérique plus petite en mA·h qu’en mA·s, puisque l’heure est l’unité de durée la plus grande.

### Q34

> [!INDICATION]
> Suivre le courant à travers les piles en série pour déterminer la capacité de la batterie.

> [!INDICATION]
> Diviser la charge disponible par la charge consommée par le cycle type et compter les étiquettes complètes.

#### Solution

Les six piles en série fournissent une tension nominale de $9\ \mathrm V$. Le même courant traverse toutes les piles, donc la capacité de l’ensemble reste $Q_{\mathrm{bat}}=3\,000\ \mathrm{mA\,h}$. Pour des étiquettes entières, et en conservant la valeur de charge non arrondie, on obtient

$$N_{\mathrm{étiquettes}}=\left\lfloor\frac{Q_{\mathrm{bat}}}{Q_{\mathrm{étiquette}}}\right\rfloor$$

$$\boxed{N_{\mathrm{étiquettes}}=3\,552}$$

**L’exigence de 3 000 étiquettes de 50 mm est satisfaite dans les conditions du modèle.**

## Bilan

Pour l’avance des rubans, reprendre un exercice de roulement sans glissement en identifiant le déplacement associé à un pas et celui associé à une impression. Vérifier ensuite que les vitesses, les couples et la temporisation se rapportent à la bonne partie de la chaîne. Le diagramme du moteur associe à chaque fréquence une limite de couple pour démarrer et une autre pour poursuivre la rotation.

Pour la coupe, tracer d’abord les droites d’action. Choisir ensuite le centre de moments qui élimine la réaction du pivot et transporter la puissance jusqu’à l’arbre moteur à l’aide des rendements. La sélection sur une courbe caractéristique consiste à vérifier les valeurs de vitesse et de courant au couple demandé. Pour l’autonomie, additionner les charges de toutes les phases en tenant compte de leur durée et utiliser la capacité d’une branche pour des piles en série.
