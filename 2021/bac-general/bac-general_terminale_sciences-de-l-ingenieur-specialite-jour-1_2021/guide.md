# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0072738f05960476b5e258e9db4a00938e2834ef#diff-8726ea3556c7cb0e001439fc53af9c2155d2f3868c2109de1617f318ea87ecd3) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comprend trois heures indicatives de sciences de l’ingénieur (coefficient 12) et une heure de sciences physiques (coefficient 4), sur des copies séparées. La calculatrice est autorisée dans les conditions indiquées sur le sujet. En sciences de l’ingénieur, on traite la sous-partie obligatoire puis l’un des deux choix. En sciences physiques, on traite deux exercices sur trois et on indique lesquels sur sa copie. Les documents-réponses et l’annexe sont à rendre selon les consignes de l’épreuve.

La sous-partie obligatoire suit la puissance de la batterie jusqu’aux roues du bus électrique NEMO, puis passe de la consommation d’un tronçon à celle d’une journée. Le premier choix utilise l’équilibre statique pour évaluer les charges par essieu. Le second fait intervenir une boucle d’asservissement, un algorigramme et un délai de transmission. En physique, l’exercice A associe mesure d’une pente, cinématique et énergie. Le B conduit du bilan thermique à une lecture de constante de temps. Le C associe une échelle logarithmique et des interférences.

Les premières lectures du sujet (Q1.1, Q1.2 et Q1.5) et les questions directes des exercices de physique peuvent être traitées rapidement. Garder du temps pour les tracés à reporter sur les documents-réponses, les moments de forces en statique et l’écriture des conclusions au regard des exigences. Dans le guidé, chercher chaque question avant de déplier la première indication, puis revenir à sa copie d’essai avant de lire la solution.

## Partie 1 — Sciences de l’ingénieur

### Mise en situation

Le bus NEMO doit pouvoir assurer le service de la ligne N2 et circuler sur les ouvrages et dans les carrefours existants.

## Sous-partie 1 — À traiter obligatoirement

Le bilan porte d’abord sur le trajet type, puis sur un aller de la ligne N2 et sur les 20 allers-retours du service. La figure 4 distingue les énergies installées des puissances nominales. Le DR2 fournit les phases successives à utiliser dans le calcul.

**Rappel de cours.** Le rendement d’un composant est le rapport de la puissance utile à la puissance reçue, pour un sens donné de transfert. Le rendement global d’une chaîne de composants en série est le produit de leurs rendements. Une puissance constante en kilowatts appliquée pendant une durée en heures donne une énergie en kilowattheures.

### Q1.1

> [!INDICATION]
> Repérer quelle batterie est raccordée à chaque dispositif. Relever le lieu, le moment, la durée et le matériel pour remplir une ligne par type de charge.

#### Solution

| Type de charge | Batterie | Lieu et moment | Durée | Moyen |
| --- | --- | --- | --- | --- |
| **Lente** | Principale | Au dépôt, la nuit, après le service | **4 h** | Chargeur externe relié au secteur, de puissance nominale **150 kW** |
| **Rapide** | Additionnelle | À chaque terminus, pendant les arrêts en journée | **5 min** | Borne de recharge, raccordée au bus par le pantographe, de puissance nominale **650 kW** |

### Q1.2

> [!INDICATION]
> Comparer les lignes « énergie installée » et « puissance de charge » de la figure 4. Quelles données décrivent une capacité de stockage ?

> [!INDICATION]
> Exprimer les deux capacités dans l’unité demandée avant de les réunir.

#### Solution

D’après la figure 4, les énergies installées de la batterie principale et de la batterie additionnelle sont respectivement de $525\,\mathrm{kWh}$ et de $150\,\mathrm{kWh}$. La capacité énergétique totale est leur somme.

$$E_{\max}=E_{\text{principale}}+E_{\text{additionnelle}}$$

$$\boxed{E_{\max}=675\,000\,\mathrm{Wh}}$$

> [!METHODE]
> Le wattheure est une unité d’énergie. Le préfixe kilo donne $1\,\mathrm{kWh}=1\,000\,\mathrm{Wh}$. Une puissance multipliée par une durée donne une énergie si les unités sont compatibles.

### Q1.3

> [!INDICATION]
> Suivre le trajet de l’énergie sur la figure 5 et regarder, à chaque bloc, si la nature de l’énergie change.

> [!INDICATION]
> Associer tension et courant au lien électrique, puis distinguer les grandeurs mécaniques sur un arbre tournant et au niveau du déplacement du bus.

#### Solution

On complète le DR1 de gauche à droite.

| Fonction | Constituant | Rendement | Effort en sortie | Flux en sortie |
| --- | --- | --- | --- | --- |
| Stocker et alimenter | Batteries lithium-ion | $90\,\%$ | Tension continue $U$ (V) | Courant continu $I$ (A) |
| Distribuer | Onduleur continu-alternatif | $98\,\%$ | Tension alternative (V) | Courant alternatif (A) |
| Convertir | Moteur synchrone | $90\,\%$ | Couple moteur $C$ ($\mathrm{N\cdot m}$) | Vitesse angulaire $\omega$ ($\mathrm{rad\cdot s^{-1}}$) |
| Transmettre | Boîte de vitesses, différentiel et roues motrices | $93{,}1\,\%$ | Force de traction $F$ (N) | Vitesse du bus $v$ ($\mathrm{m\cdot s^{-1}}$) |

La boîte et le différentiel se succèdent, avec des rendements de $95\,\%$ et $98\,\%$. Les pertes au contact des roues avec la route sont négligées dans le modèle. Entre le différentiel et les roues, la puissance est encore transmise par des couples et des vitesses angulaires.

$$\eta_{\text{transmission}}=\eta_{\text{boîte}}\,\eta_{\text{différentiel}}$$

$$\boxed{\eta_{\text{transmission}}=93{,}1\,\%}$$

> [!METHODE]
> Pour contrôler les couples effort-flux, vérifier leurs unités et la nature de la puissance. Sur un arbre, un couple en newtons-mètres multiplié par une vitesse angulaire en radians par seconde produit une puissance en watts. Pour une translation dans la direction de l’effort, on multiplie la force par la vitesse.

### Q1.4

> [!INDICATION]
> Délimiter le calcul par la sortie électrique de la batterie et l’arbre du moteur. Quels constituants l’énergie traverse-t-elle entre ces deux points ?

> [!INDICATION]
> Exprimer d’abord la puissance utile en fonction de la puissance amont en multipliant les rendements rencontrés.

#### Solution

La puissance nominale de $235\,\mathrm{kW}$ est la puissance mécanique à l’arbre du moteur. Entre la sortie électrique de la batterie et cet arbre, la puissance traverse l’onduleur et le moteur.

$$P_{\text{arbre}}=\eta_{\text{moteur}}\,\eta_{\text{onduleur}}\,P_{\text{batterie, élec}}$$

Avec les rendements de $90\,\%$ et $98\,\%$, on divise $235\,\mathrm{kW}$ par leur produit.

$$\boxed{P_{\text{batterie, élec}}\simeq 266\,\mathrm{kW}}$$

> [!PIEGE]
> Le rendement d’une batterie lithium-ion de la figure 6 relie l’énergie chimique stockée à l’énergie électrique fournie. La puissance demandée est déjà évaluée au port électrique. Pour remonter de l’arbre du moteur à ce port, seul le produit des rendements des deux blocs intermédiaires intervient.

### Q1.5

> [!INDICATION]
> Sur le DR2, repérer les instants où la pente du graphe change. Pour chacun des intervalles, examiner la pente et la valeur de la vitesse.

#### Solution

| Phase | Intervalle | Identification |
| --- | --- | --- |
| 1 | 0 à 10 s | **Arrêt initial**, vitesse nulle |
| 2 | 10 à 20 s | **Accélération**, vitesse croissante |
| 3 | 20 à 85 s | **Mouvement uniforme** à $50\,\mathrm{km\cdot h^{-1}}$ |
| 4 | 85 à 95 s | **Ralentissement** jusqu’à l’arrêt |
| 5 | 95 à 100 s | **Arrêt final**, vitesse nulle |

> [!METHODE]
> Une portion horizontale du graphe correspond à une vitesse constante. L’ordonnée de ce palier indique si le bus est arrêté ou s’il roule.

### Q1.6

> [!INDICATION]
> Convertir chacun des pourcentages signés en coefficient multiplicatif de la puissance de référence du DR2.

> [!INDICATION]
> Pour passer des puissances aux énergies, lire la durée de chaque phase. Quel effet sur le total aura une phase de puissance négative ?

#### Solution

On applique les pourcentages signés du DR2 à la puissance nominale installée $P_n$ de $235\,\mathrm{kW}$ donnée figure 4. Pour une phase de taux $r_i$ et de durée $\Delta t_i$, la puissance et l’énergie s’écrivent comme suit.

$$P_i=r_iP_n$$

$$E_i=P_i\Delta t_i$$

| Phase | Taux | Puissance (W) | Durée (s) | Énergie signée (kJ) |
| --- | --- | --- | --- | --- |
| 1 | 0 % | 0 | 10 | 0 |
| 2 | 80 % | **188 000** | 10 | 1 880 |
| 3 | 40 % | **94 000** | 65 | 6 110 |
| 4 | −30 % | **−70 500** | 10 | −705 |
| 5 | 0 % | 0 | 5 | 0 |

La phase 4 correspond à une récupération d’énergie. Avec la puissance nominale de l’arbre comme référence, la somme algébrique sur les cinq phases donne l’énergie mécanique nette de propulsion.

$$E_{\text{prop},100}=E_1+E_2+E_3+E_4+E_5$$

$$E_{\text{prop},100}=7{,}285\,\mathrm{MJ}$$

$$\boxed{E_{\text{prop},100}\simeq 2{,}024\,\mathrm{kWh}}$$

Pour obtenir la puissance électrique absorbée par le moteur en traction, on divise la puissance à l’arbre par son rendement de $0{,}90$. On trouve environ $208\,900\,\mathrm W$ en phase 2 et $104\,400\,\mathrm W$ en phase 3. Aux arrêts, la puissance de propulsion est nulle. Au freinage, la puissance électrique signée vaut $-70\,500\,\eta_{\text{g}}\,\mathrm W$, où $\eta_{\text{g}}$ est le rendement de la machine en génératrice. L’énergie électrique nette au niveau du moteur vaut donc

$$E_{\text{moteur, élec}}=\frac{(1\,880+6\,110)/0{,}90-705\,\eta_{\text{g}}}{3\,600}\,\mathrm{kWh}$$

La figure 6 ne précise pas le rendement de cette machine au freinage. Si on l’assimile à l’alternateur du tableau, on prend $\eta_{\text{g}}=0{,}95$. La puissance en phase 4 vaut alors $-66\,975\,\mathrm W$ et le moteur consomme au total **$2{,}28\,\mathrm{kWh}$ nets**.

Si les taux du DR2 désignent une puissance électrique signée à la sortie de la batterie, la base est celle de la Q1.4. Les puissances de ces cinq phases valent alors, en kilowatts, environ 0, 213, 107, −79,9 et 0 dans cet ordre. Avec les valeurs avant arrondi, la même somme pondérée par les durées donne $2{,}294\,\mathrm{kWh}$ par cycle avec cette lecture.

> [!PIEGE]
> Le tableau porte sur la propulsion. La consommation des équipements sera ajoutée à la Q1.7, y compris pendant les arrêts. Si l’on modélise explicitement le freinage régénératif depuis l’arbre mécanique, l’énergie récupérée est l’énergie disponible multipliée par un rendement de retour. La variante électrique applique les taux à une puissance déjà définie au port de la batterie.

### Q1.7

> [!INDICATION]
> Ramener le temps d’un aller et la durée du trajet type à la même unité. Utiliser ensuite le rapport des deux durées.

> [!INDICATION]
> Les équipements fonctionnent pendant tout l’aller. Calculer leur énergie en multipliant leur puissance par la durée en heures.

#### Solution

Le bilan simplifié assimile l’énergie électrique de propulsion à l’énergie mécanique nette du DR2. Il néglige donc les pertes du moteur et de l’onduleur dans les deux sens. Un aller de 24 min représente $14{,}4$ trajets types de 100 s en durée équivalente. Les équipements consomment $26{,}0\,\mathrm{kWh}$ pendant les $0{,}400\,\mathrm{h}$ de l’aller.

$$E_{\text{aller}}=\frac{t_{\text{aller}}}{\Delta t_{\text{type}}}E_{\text{prop},100}+P_{\text{équipements}}t_{\text{aller}}$$

$$E_{\text{aller}}=14{,}4\times\frac{7\,285}{3\,600}\,\mathrm{kWh}+65\,\mathrm{kW}\times 0{,}400\,\mathrm{h}$$

$$\boxed{E_{\text{aller}}\simeq 55{,}1\,\mathrm{kWh}}$$

Avec les taux rapportés à la puissance électrique nominale de la Q1.4, la même expression donne **$59{,}0\,\mathrm{kWh}$ par aller**.

> [!METHODE]
> Le rapport des temps sert à extrapoler l’énergie moyenne du cycle de 100 s. Sa partie fractionnaire revient à prolonger la moyenne du cycle sur le reliquat de durée.

### Q1.8

> [!INDICATION]
> Faire figurer sur le bilan l’énergie stockée au départ, celles de toutes les recharges rapides et celle dépensée pendant tous les allers simples.

> [!INDICATION]
> Relire le critère 1.2 sur la figure 3. Pour tester cette distance sans recharge, ramener la consommation du trajet type à une énergie par kilomètre.

#### Solution

Sur la ligne N2, on compte 40 allers simples et 39 recharges rapides. On suppose que toute la capacité installée est utilisable et que la batterie additionnelle dispose à chaque terminus de la place nécessaire pour la recharge. À chaque recharge, la puissance annoncée de $650\,\mathrm{kW}$ est appliquée pendant $5/60$ d’heure. Dans ce bilan, l’énergie fournie en charge rapide est comptée comme stockée.

$$E_{\text{rapide}}=P_{\text{rapide}}t_{\text{rapide}}$$

$$E_{\text{rapide}}\simeq 54{,}17\,\mathrm{kWh}$$

$$E_{\text{fin}}=E_{\max}+39E_{\text{rapide}}-40E_{\text{aller}}$$

$$E_{\text{fin}}=675\,\mathrm{kWh}+39\times 650\,\mathrm{kW}\times \frac{5}{60}\,\mathrm{h}-40\times 55{,}14\,\mathrm{kWh}$$

$$\boxed{E_{\text{fin}}\simeq 582\,\mathrm{kWh}}$$

Chaque aller dépense davantage d’énergie qu’une recharge rapide n’en apporte. La réserve à chaque arrivée avant recharge diminue donc tout en restant positive. Le déficit de fin de service vaut environ $93\,\mathrm{kWh}$. Le chargeur du dépôt fournit jusqu’à $150\,\mathrm{kW}$ pendant 4 h, ce qui donne une marge pour reconstituer cette réserve dans le modèle.

L’exigence 1.2 de la figure 3 fixe également une autonomie de 60 km sans recharge. L’aire sous la courbe de vitesse du DR2 donnerait $(65+10/2+10/2)\times 50/3{,}6\simeq 1\,042\,\mathrm m$. Pour la consommation par kilomètre, on retient les 850 m indiqués par le sujet. On note $E_{\text{éq},100}$ l’énergie consommée par les équipements en 100 s.

$$E_{60\,\mathrm{km}}=\frac{60\,\mathrm{km}}{0{,}850\,\mathrm{km}}\left(E_{\text{prop},100}+E_{\text{éq},100}\right)$$

$$E_{60\,\mathrm{km}}\simeq 270\,\mathrm{kWh}$$

**Les recharges prévues permettent le service de la journée dans le bilan simplifié. La capacité de $675\,\mathrm{kWh}$ couvre aussi les 60 km sans recharge sur la base de ce trajet type.**

La variante fondée sur la puissance électrique nominale de Q1.4 conduit à une réserve d’environ $426\,\mathrm{kWh}$ et à un besoin d’environ $289\,\mathrm{kWh}$ pour les 60 km. Les deux vérifications restent satisfaites.

Ces réserves sont calculées au dernier terminus en supposant les batteries pleines au premier départ de La Paix. La figure 7 situe le dépôt à 7 km de ce terminus. Si le bus part à pleine charge du dépôt le matin et y revient le soir, les deux liaisons ajoutent 14 km. Leur consommation n’est pas précisée. En prenant celle du trajet type par kilomètre, on retranche encore $(14/60)E_{60\,\mathrm{km}}$. **Au dépôt, juste avant la charge lente, il resterait alors environ 519 kWh dans le bilan simplifié ou 358 kWh avec les taux électriques.**

> [!METHODE]
> Distinguer la fin du service sur la ligne et le retour au dépôt avant la charge lente. Écrire le nombre de trajets et le nombre de recharges sur deux lignes du brouillon, puis comparer la dépense d’un aller à l’apport d’une recharge pour suivre l’évolution de la réserve. Le test des 60 km utilise la consommation par kilomètre du modèle de l’énoncé. L’autonomie annoncée par le constructeur se rapporte, elle, à un cycle normalisé distinct.

## Sous-partie 2 — Choix 1

On commence avec le bus entier, puis on isole chacune des parties représentées dans les figures 10 et 11. Les réactions recherchées sont des charges verticales par essieu.

**Rappel de cours.** Pour une force, le bras de levier est la distance perpendiculaire entre le point choisi et sa ligne d’action. Avec des forces verticales, il se lit horizontalement sur le schéma. Pour convertir une masse équivalente en charge, on multiplie la masse en kilogrammes par $g$.

### Q1.9

> [!INDICATION]
> Tracer la frontière du système en englobant les deux parties articulées. Quelles interactions franchissent cette frontière ?

> [!INDICATION]
> Pour la deuxième équation, choisir un point où passe déjà une réaction afin de simplifier l’écriture du moment.

#### Solution

Le principe fondamental de la statique, dans le référentiel terrestre assimilé à un référentiel galiléen, impose que la résultante et le moment en un point des actions mécaniques extérieures soient nuls pour un système à l’équilibre.

On isole le bus entier. On note $\vec A$, $\vec B$ et $\vec C$ les réactions du sol aux trois essieux.

Les poids de l’avant et de l’arrière sont $\vec P_1$ et $\vec P_2$. L’interaction à la rotule est interne à l’ensemble isolé. On exprime les moments en $B$.

$$\boxed{\vec A+\vec B+\vec C+\vec P_1+\vec P_2=\vec 0}$$

$$\boxed{\overrightarrow{BA}\times\vec A+\overrightarrow{BC}\times\vec C+\overrightarrow{BP_1}\times\vec P_1+\overrightarrow{BP_2}\times\vec P_2=\vec 0}$$

> [!METHODE]
> Dans un problème plan, le signe du moment est fixé par le sens de rotation que tendrait à produire la force. Avec $X$ vers la droite et $Y$ vers le haut, une force vers le haut située à droite du point choisi a un moment positif autour de l’axe sortant de la feuille.

### Q1.10

> [!INDICATION]
> Projeter les équations vectorielles obtenues en Q1.9. Compter les équations utiles et les réactions inconnues avant de chercher à les calculer.

#### Solution

Les cinq forces sont verticales dans le modèle de la figure 9. Seules la projection de la résultante sur $Y$ et celle du moment selon l’axe perpendiculaire à la figure fournissent des équations scalaires indépendantes. Les trois normes $A$, $B$ et $C$ des réactions sont inconnues. **Deux équations pour trois inconnues ne permettent pas de déterminer les trois réactions par l’isolement du bus entier.**

> [!METHODE]
> En statique plane, on dispose au plus de deux équations de forces et d’une équation de moment. Ici la projection horizontale donne une identité, puisque le modèle impose des forces verticales. Un second isolement peut donner les informations manquantes sur la répartition des efforts.

### Q1.11

> [!INDICATION]
> Pour l’arrière seul, l’action exercée par l’avant sur la rotule fait partie des actions extérieures. Repérer son point d’application.

> [!INDICATION]
> Construire les bras de levier horizontaux de $C$ et $P_2$ par rapport à $R$ à partir des cotes de la figure 10.

#### Solution

Sur la partie arrière, le schéma de la figure 10 représente la réaction du sol $\vec C$, le poids $\vec P_2$ et l’action $\vec R_{\text{av/ar}}$ de l’avant dirigée vers le haut en $R$. Une rotule effectivement bloquée, comme le suppose l’énoncé pour le bus entier, pourrait aussi transmettre un couple inconnu. Les réactions resteraient alors indéterminées. Pour la suite, on suit les figures 10 et 11 en supposant que la liaison transmet seulement une force, de moment nul en $R$.

$$\boxed{\vec C+\vec P_2+\vec R_{\text{av/ar}}=\vec 0}$$

$$\boxed{\overrightarrow{RC}\times\vec C+\overrightarrow{RP_2}\times\vec P_2=\vec 0}$$

À gauche de la rotule, les bras de levier de la réaction du sol et du poids valent respectivement $4{,}50\,\mathrm m$ et $4{,}00\,\mathrm m$. Les deux forces exercent des moments de sens opposés.

En notant $d_{RC}$ et $d_{RP_2}$ les bras de levier correspondants, la condition en moment donne

$$d_{RC}C=d_{RP_2}M_2g$$

$$C=\frac{4{,}00}{4{,}50}\times 140\,\mathrm{kN}$$

$$\boxed{C\simeq 124{,}4\,\mathrm{kN}}$$

L’équilibre vertical donne alors la norme de l’action en $R$.

$$R_{\text{av/ar}}=M_2g-C$$

$$\boxed{R_{\text{av/ar}}\simeq 15{,}6\,\mathrm{kN}}$$

> [!METHODE]
> Le moment d’une force en un point de sa ligne d’action est nul. Le choix de $R$ permet d’obtenir l’effort en $C$ par l’équilibre en rotation, puis le calcul de l’action en $R$ se termine avec l’équilibre vertical.

### Q1.12

> [!INDICATION]
> Utiliser le principe des actions réciproques pour orienter l’action exercée par l’arrière sur l’avant en $R$.

> [!INDICATION]
> Prendre les moments en $B$. Pour le signe de l’action en $R$, tenir compte à la fois du sens de la force et du côté de $B$ où elle s’applique.

#### Solution

Sur la partie avant, l’arrière exerce la force $\vec R_{\text{ar/av}}$ vers le bas, opposée à $\vec R_{\text{av/ar}}$. Les autres actions extérieures sont les réactions $\vec A$ et $\vec B$ et le poids $\vec P_1$.

$$\boxed{\vec A+\vec B+\vec P_1+\vec R_{\text{ar/av}}=\vec 0}$$

$$\boxed{\overrightarrow{BA}\times\vec A+\overrightarrow{BP_1}\times\vec P_1+\overrightarrow{BR}\times\vec R_{\text{ar/av}}=\vec 0}$$

Le bras de levier de la réaction en $A$ est de $6{,}00\,\mathrm m$. Ceux du poids et de la force de la rotule valent respectivement $3{,}00\,\mathrm m$ et $2{,}00\,\mathrm m$.

Autour de $B$, la force appliquée en $R$ et la réaction en $A$ ont le même sens de moment.

$$d_{BA}A-d_{BP_1}M_1g+d_{BR}R_{\text{av/ar}}=0$$

$$A=\frac{d_{BP_1}M_1g-d_{BR}R_{\text{av/ar}}}{d_{BA}}$$

$$\boxed{A\simeq 74{,}8\,\mathrm{kN}}$$

$$B=M_1g+R_{\text{av/ar}}-A$$

$$\boxed{B\simeq 100{,}7\,\mathrm{kN}}$$

> [!METHODE]
> Après les deux isolements, contrôler l’équilibre vertical du bus entier. La somme des trois réactions retrouvées est bien d’environ $300\,\mathrm{kN}$, le poids total des deux parties. Les actions réciproques en $R$ disparaissent de cette vérification.

### Q1.13

> [!INDICATION]
> Repérer la plus grande des trois réactions et convertir la limite de charge par essieu dans la même unité.

#### Solution

L’essieu $C$ est le plus chargé. La limite de 13 tonnes correspond, avec $g=10\,\mathrm{m\cdot s^{-2}}$, à la force maximale suivante.

$$F_{\text{lim}}=m_{\text{lim}}g$$

$$F_{\text{lim}}=130\,\mathrm{kN}$$

Avec $124{,}4\,\mathrm{kN}$, l’essieu $C$ supporte l’équivalent d’environ $12{,}44\,\mathrm t$, en dessous de la limite. **Le critère 1.3.3 est respecté et le bus peut franchir le pont avec le modèle de liaison sans couple des figures 10 et 11.**

> [!PIEGE]
> Les 13 tonnes caractérisent une limite par essieu. Le poids total du bus intervient dans les calculs de statique, puis la comparaison porte sur l’essieu qui supporte la charge maximale.

## Sous-partie 3 — Choix 2

L’étude commence par la régulation de la vitesse du bus. Elle se poursuit avec le programme des feux et la comparaison du délai de préparation avec le temps d’approche du bus.

**Rappel de cours.** Un asservissement compare la mesure à une valeur de consigne et agit sur l’écart. L’erreur statique est l’écart après stabilisation. Pour une lecture d’oscillogramme, les divisions horizontales sont graduées en temps et les divisions verticales en tension.

### Q1.14

> [!INDICATION]
> Partir du comparateur et suivre la commande jusqu’à la vitesse réelle. Repérer le bloc qui fournit une mesure de cette vitesse et l’entrée à laquelle il doit être raccordé.

#### Solution

Sur le DR3, la chaîne directe et le retour sont les suivants.

~~~text
Consigne → comparateur → régulateur → moteur → véhicule → vitesse réelle
                                                   ↑
                                           perturbations extérieures

Vitesse réelle → capteur → entrée − du comparateur
~~~

La consigne est reliée à l’entrée $+$ du comparateur. Le régulateur reçoit l’écart entre la consigne et la vitesse mesurée.

> [!METHODE]
> Sur un schéma d’asservissement, le retour de mesure ferme la boucle. Une augmentation de la vitesse mesurée, à consigne fixée, diminue l’écart envoyé par le comparateur au régulateur.

### Q1.15

> [!INDICATION]
> Comparer le palier de fin de courbe à la consigne. Déterminer l’écart à l’échelle du graphique.

#### Solution

La vitesse se stabilise à environ $50\,\mathrm{km\cdot h^{-1}}$ sur la figure 13. La consigne a cette même valeur.

$$\varepsilon_{\text{stat}}=v_{\text{consigne}}-v_{\infty}$$

$$\boxed{\varepsilon_{\text{stat}}\simeq 0\,\mathrm{km\cdot h^{-1}}}$$

> [!PIEGE]
> Le dépassement observé après la montée est un écart transitoire. L’erreur statique se lit sur la courbe une fois les oscillations amorties.

### Q1.16

> [!INDICATION]
> Traduire le texte en deux branches à partir du test « Présence bus ? ». Dans la branche affirmative, ordonner les changements de feux et les attentes.

> [!INDICATION]
> Pour le délai demandé, s’arrêter à l’instant où le feu du bus devient vert.

#### Solution

Sur le DR4, la branche descendante du test « Présence bus ? » correspond à « Oui » et celle de droite à « Non ».

| Résultat du test | Suite des opérations |
| --- | --- |
| **Non** | Mettre ou maintenir le feu du bus au rouge, éteindre les feux « piéton interdit » et laisser les feux des voitures suivre leur cycle normal, puis revenir au test. |
| **Oui** | Allumer les feux « piéton interdit », passer les feux des voitures à l’orange, attendre 2 s, passer les feux des voitures au rouge, attendre 2 s, passer le feu du bus au vert, attendre les 20 s de traversée à compter de l’entrée du bus (voir Q1.18), puis revenir au test. La reprise du cycle normal suppose que le bus a quitté le carrefour. |

L’interdiction pour les piétons est activée au début de la séquence. Les deux temporisations de $2\,\mathrm s$ précèdent le vert du bus.

$$\boxed{\Delta t_{\text{feux}}=4\,\mathrm{s}}$$

> [!METHODE]
> Pour remplir un algorigramme, identifier d’abord l’événement testé, écrire ensuite une action par étape, puis placer les temporisations entre les actions qu’elles séparent. Le vert du bus intervient seulement une fois les voitures au rouge et les piétons avertis.

### Q1.17

> [!INDICATION]
> Compter les grands carreaux sur l’axe horizontal entre les repères de début et de fin. Lire le calibre de la base de temps.

#### Solution

Les repères « Début » et « Fin » sont séparés de six divisions horizontales sur la figure 14.

$$t_{\text{trame}}=n_{\text{div}}\,b_{\text{temps}}$$

Avec $50\,\mathrm{\mu s}$ par division, la durée est

$$\boxed{t_{\text{trame}}=300\,\mathrm{\mu s}}$$

### Q1.18

> [!INDICATION]
> Ajouter le temps d’envoi de la trame et le délai des feux dans une même unité.

> [!INDICATION]
> Calculer ensuite le temps dont dispose le système entre le début de la transmission et l’arrivée du bus, à partir de la distance et de la vitesse.

#### Solution

Le délai de préparation du passage est la somme de la durée de la trame et des deux temporisations des feux.

$$t_{\text{préparation}}=t_{\text{trame}}+\Delta t_{\text{feux}}$$

$$t_{\text{préparation}}=4{,}0003\,\mathrm s$$

Le bus se trouve à $100\,\mathrm m$ du feu. On convertit la vitesse de $50\,\mathrm{km\cdot h^{-1}}$ en $50/3{,}6\,\mathrm{m\cdot s^{-1}}$.

$$t_{\text{arrivée}}=\frac{d}{v}$$

$$t_{\text{arrivée}}=7{,}2\,\mathrm s$$

**Le passage est prêt à temps.** Les feux « piéton interdit » sont allumés et les voitures ont le feu rouge. Le feu du bus passe au vert environ $3{,}2\,\mathrm s$ avant son arrivée.

Si les 20 s du DR4 sont comptées dès le vert, il ne reste qu’environ $16{,}8\,\mathrm s$ à l’entrée du bus. Pour couvrir 20 s de traversée effective, il faut compter ces 20 s à partir de l’entrée ou maintenir les interdictions pendant au moins $23{,}2\,\mathrm s$ à partir du vert dans ce scénario. **Le critère 1.3.1 est respecté si la protection est maintenue jusqu’à la sortie du bus.**

> [!METHODE]
> La marge se calcule en retranchant au temps de parcours disponible le délai complet de préparation. Une marge positive signifie que le passage est prêt quand le véhicule atteint le feu, dans le scénario à vitesse constante.

## Partie 2 — Sciences physiques

Le candidat indique sur sa copie les deux exercices choisis.

## Exercice A — Performance d’une voiture électrique au démarrage

On estime d’abord l’accélération de deux manières, puis on utilise le modèle de mouvement rectiligne uniformément accéléré pour en tirer des distances, une force et un gain d’énergie cinétique.

**Rappel de cours.** La pente de la courbe vitesse-temps est l’accélération dans le mouvement rectiligne. L’aire sous la courbe de vitesse donne la distance parcourue lorsque le sens du mouvement reste le même. Un départ à l’arrêt simplifie les expressions de la vitesse et de la position.

### Q1

> [!INDICATION]
> Identifier l’objet par rapport auquel le déplacement de la voiture est observé dans la situation.

#### Solution

Le compteur indique la vitesse de la voiture par rapport à la route. Le référentiel est le **référentiel terrestre lié au sol**.

### Q2

> [!INDICATION]
> Écrire la variation du vecteur vitesse entre le départ et l’arrivée. Utiliser les unités du système international avant de diviser par la durée.

#### Solution

Le mouvement est rectiligne et le départ a lieu à l’arrêt. L’accélération moyenne est dirigée selon le mouvement. Sa norme se calcule en convertissant la vitesse finale en mètres par seconde.

$$a_{\text{moy}}=\frac{v_f-v_i}{\Delta t}$$

$$a_{\text{moy}}=\frac{100/3{,}6}{8{,}3}\,\mathrm{m\cdot s^{-2}}$$

$$\boxed{a_{\text{moy}}\simeq 3{,}3\,\mathrm{m\cdot s^{-2}}}$$

> [!METHODE]
> Pour passer de kilomètres par heure à mètres par seconde, convertir le kilomètre en mètres et l’heure en secondes. Le quotient de ces deux facteurs donne la division par $3{,}6$.

### Q3

> [!INDICATION]
> Une relation de proportionnalité est représentée par une droite particulière. Sur l’annexe, tracer une droite de ce type qui répartit les points de part et d’autre.

> [!INDICATION]
> Prendre deux points éloignés sur cette droite et exploiter son coefficient directeur.

#### Solution

Sur le document-réponse 1 de l’annexe, tracer une droite passant par l’origine et au milieu du nuage. Pour une droite représentative, on peut prendre l’origine et le point de la droite à environ $100\,\mathrm{km\cdot h^{-1}}$ pour $8{,}0\,\mathrm s$. Dessiner le triangle de pente entre ces deux points.

$$a_{\text{graph}}=\frac{\Delta v}{\Delta t}$$

$$a_{\text{graph}}\simeq \frac{100/3{,}6}{8{,}0}\,\mathrm{m\cdot s^{-2}}$$

$$\boxed{a_{\text{graph}}\simeq 3{,}5\,\mathrm{m\cdot s^{-2}}}$$

Cette estimation graphique est proche de la valeur obtenue à la Q2, compte tenu de la dispersion des points et du choix de la droite.

> [!METHODE]
> On lit deux points de la droite construite, idéalement près de graduations commodes. La pente en $\mathrm{(km/h)/s}$ est à convertir en $\mathrm{m\cdot s^{-2}}$. Une lecture avec des points très rapprochés amplifie l’effet de la largeur du tracé et des incertitudes de lecture.

### Q4

> [!INDICATION]
> Représenter le modèle vitesse-temps pendant l’essai. Quelle opération sur la vitesse permet de trouver la distance en tenant compte de la durée ?

#### Solution

À accélération constante depuis l’arrêt, la vitesse moyenne pendant le test est la moitié de la vitesse finale. La distance est l’aire du triangle sous la courbe de vitesse du modèle.

$$d=\frac{v_f\Delta t}{2}$$

$$d\simeq 115\,\mathrm m$$

**Il faut de l’ordre de $120\,\mathrm m$ pour atteindre $100\,\mathrm{km\cdot h^{-1}}$**, une distance comparable à la longueur d’un terrain de football. À l’échelle d’un trajet en ville, cela représente déjà une distance notable pour la seule mise en vitesse.

> [!PIEGE]
> La vitesse augmente pendant le test. Pour utiliser la formule distance égale vitesse moyenne fois durée, prendre la moyenne des vitesses initiale et finale dans le modèle à accélération constante.

### Q5

> [!INDICATION]
> Écrire la vitesse et la distance en fonction de la durée pour un départ arrêté, puis remplacer la durée par sa moitié dans les deux expressions.

#### Solution

Pour un départ arrêté à accélération constante $a$, la vitesse est proportionnelle à la durée et la distance est proportionnelle au carré de cette durée.

$$v(t)=at$$

$$d(t)=\frac12 at^2$$

$$v(t/2)=\frac{v(t)}{2}$$

$$d(t/2)=\frac{d(t)}{4}$$

**La vitesse atteinte est divisée par deux et la distance parcourue par quatre.**

### Q6

> [!INDICATION]
> Choisir la loi qui relie la somme des forces extérieures au vecteur accélération. Examiner sa direction et sa norme.

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne la résultante des forces extérieures.

$$\sum\vec F_{\text{ext}}=m\vec a$$

En prenant pour accélération constante l’estimation de Q2 avant arrondi et pour masse $1{,}6\times10^3\,\mathrm{kg}$, la résultante est dirigée le long de la trajectoire, vers l’avant, et de norme

$$F_{\text{rés}}=ma$$

$$\boxed{F_{\text{rés}}\simeq 5{,}4\times10^3\,\mathrm N}$$

> [!METHODE]
> Isoler la voiture comme système. Dans le modèle simple d’une route horizontale, le poids et la composante normale de la réaction du sol se compensent. La résultante longitudinale correspond à l’effet total de l’adhérence motrice et des forces qui s’opposent au mouvement.

### Q7

> [!INDICATION]
> Le test débute à l’arrêt. Chercher d’abord la vitesse après une distance donnée, en combinant les expressions de la Q5.

> [!INDICATION]
> Pour le diagramme, identifier l’énergie stockée au départ, le transfert de la batterie au moteur et l’effet mécanique utile sur le véhicule.

#### Solution

En éliminant la durée entre les expressions de la vitesse et de la distance de Q5, on obtient $v^2=2ad$. L’énergie cinétique initiale est nulle.

$$\Delta E_c=\frac12 mv^2$$

$$\Delta E_c=mad$$

Pour $d=100\,\mathrm m$, avec l’accélération de Q2 avant arrondi, on obtient

$$\boxed{\Delta E_c\simeq 5{,}4\times10^5\,\mathrm J}$$

Le diagramme énergétique de la voiture s’écrit ainsi.

~~~text
Énergie chimique stockée (batterie)
    ↓ conversion dans la batterie
Énergie électrique
    ↓ conversion dans le moteur et transmission aux roues
Énergie mécanique → augmentation de l’énergie cinétique de la voiture

Batterie, moteur et résistances au mouvement → énergie thermique dissipée
~~~

> [!METHODE]
> On retrouve aussi la variation d’énergie cinétique par le travail de la résultante des forces. À accélération constante, la force résultante est constante et parallèle au déplacement, donc son travail sur la distance $d$ vaut $F_{\text{rés}}d$. La valeur trouvée décrit le gain d’énergie cinétique. Calculer l’énergie prélevée sur la batterie demanderait des données de rendement et de pertes.

## Exercice B — Préparer un thé

L’étude commence à l’arrêt du chauffage. Le thermostat représente l’air extérieur à température constante. Le bilan thermique s’écrit pour l’eau et la bouilloire prises ensemble.

**Rappel de cours.** La capacité thermique mesure l’énergie nécessaire pour augmenter d’un degré la température du système. Elle s’exprime en $\mathrm{J\cdot K^{-1}}$. Dans la loi de Newton, un plus grand écart entre la température du système et celle du thermostat produit un flux thermique de plus grande valeur absolue.

### Q1

> [!INDICATION]
> Écrire le bilan en prenant comme système l’eau et la bouilloire. Identifier l’échange qui subsiste après la coupure de l’alimentation.

> [!INDICATION]
> Relier la variation d’énergie interne à la variation de température et multiplier le flux thermique par la durée de l’échange.

#### Solution

On isole le système {eau + bouilloire}, d’énergie interne $U$ et de capacité thermique $C$. La résistance est hors tension. Le système reçoit algébriquement par transfert thermique l’énergie $Q$ pendant la durée $\Delta t$.

$$\Delta U=Q$$

$$\Delta U=C\bigl[T(t+\Delta t)-T(t)\bigr]$$

Pour $\Delta t$ suffisamment petit, on considère le flux constant et égal à $\phi(t)$ sur l’intervalle. La loi de Newton donne alors $Q\simeq hS[T_0-T(t)]\Delta t$. D’où, dans cette approximation,

$$\boxed{C\bigl[T(t+\Delta t)-T(t)\bigr]=hS\bigl[T_0-T(t)\bigr]\Delta t}$$

Le membre de droite est négatif pendant le refroidissement puisque l’eau est plus chaude que l’air.

> [!METHODE]
> Avec une convention où un transfert est positif s’il entre dans le système, le flux convectif est négatif ici. Le produit du flux en watts par une durée en secondes donne l’énergie transférée en joules.

### Q2

> [!INDICATION]
> Faire apparaître le taux de variation de la température sur l’intervalle étudié, puis reconnaître sa limite quand la durée de l’intervalle tend vers zéro.

#### Solution

On divise le bilan de Q1 par $C\Delta t$.

$$\frac{T(t+\Delta t)-T(t)}{\Delta t}=\frac{hS}{C}\bigl[T_0-T(t)\bigr]$$

À la limite quand $\Delta t$ tend vers zéro, le quotient du premier membre devient la dérivée de $T$.

$$\boxed{\frac{\mathrm dT}{\mathrm dt}=a\bigl[T_0-T(t)\bigr]}$$

$$\boxed{a=\frac{hS}{C}}$$

> [!METHODE]
> Le quotient $hS/C$ a pour unité l’inverse d’un temps. En unités SI, $hS$ est une puissance par kelvin et $C$ une énergie par kelvin. Le coefficient de l’équation différentielle s’exprime donc en $\mathrm{s^{-1}}$.

### Q3

> [!INDICATION]
> Déterminer le signe de la pente en comparant la température du système et celle du thermostat. Examiner ensuite comment évolue leur écart.

#### Solution

Le coefficient $a$ est positif. Tant que $T(t)>T_0$, la pente est négative et sa valeur absolue est proportionnelle à l’écart de température avec le milieu extérieur.

$$\left|\frac{\mathrm dT}{\mathrm dt}\right|=a\bigl[T(t)-T_0\bigr]$$

**La valeur absolue de la pente diminue quand le système se refroidit.** Elle tend vers zéro quand $T$ se rapproche de $T_0$.

### Q4

> [!INDICATION]
> Écrire l’équation différentielle vérifiée par l’écart à la température extérieure.

> [!INDICATION]
> Utiliser l’expression de cet écart à l’instant $t=\tau$ pour déterminer l’ordonnée à reporter sur l’annexe.

#### Solution

L’écart $T(t)-T_0$ suit une décroissance exponentielle. Avec $T_i$ la température initiale et $\tau=1/a$, la solution de l’équation différentielle est

$$T(t)=T_0+(T_i-T_0)\exp(-t/\tau)$$

Pour lire $\tau$, on trace sur le document-réponse 2 l’horizontale où l’écart à $T_0$ vaut $(T_i-T_0)/\mathrm e$.

$$T(\tau)=T_0+\frac{T_i-T_0}{\mathrm e}$$

$$T(\tau)\simeq 49{,}4\,^\circ\mathrm C$$

On trace une courbe lisse au voisinage des points. L’horizontale coupe cette courbe entre les points situés vers $(90\,\mathrm{min},57\,^\circ\mathrm C)$ et $(130\,\mathrm{min},44\,^\circ\mathrm C)$. On projette l’intersection avec l’horizontale de $49{,}4\,^\circ\mathrm C$ sur l’axe des temps.

$$\boxed{\tau\simeq 110\,\mathrm{min}}$$

> [!METHODE]
> Poser $\Theta(t)=T(t)-T_0$ ramène l’équation à $\Theta'(t)=-\Theta(t)/\tau$. Le facteur $\exp(-1)$ multiplie l’écart initial au bout d’une constante de temps. Une construction équivalente sur la courbe du modèle consiste à tracer sa tangente au départ. Elle coupe l’asymptote de température extérieure à l’abscisse $\tau$. La lecture à environ $49\,^\circ\mathrm C$ s’appuie sur les points qui encadrent la température recherchée.

### Q5

> [!INDICATION]
> Reprendre l’expression littérale de la constante de temps. Pour chaque affirmation, indiquer quel paramètre change et ce que cela implique.

#### Solution

La durée typique dépend de $C$, de $h$ et de la surface $S$.

$$\tau=\frac{C}{hS}$$

- **a. Faux.** À bouilloire identique, moins d’eau implique une capacité thermique totale $C$ plus faible. La durée typique diminue.
- **b. Faux, à $h$, $S$ et $C$ fixés.** La température du milieu extérieur change. L’écart initial est alors plus grand, ce qui accélère le refroidissement initial, mais la constante de temps garde la même valeur.
- **c. Vrai.** La ventilation augmente le coefficient d’échange convectif $h$. La durée typique diminue.

> [!PIEGE]
> La constante de temps décrit la décroissance de l’écart à la température extérieure quand on rapporte cet écart à sa valeur initiale. La durée pour atteindre une température donnée dépend aussi de la valeur finale fixée par le thermostat. Ces durées peuvent donc réagir différemment à une variation de la température extérieure.

### Q6

> [!INDICATION]
> Repérer $90\,^\circ\mathrm C$ sur l’axe vertical et se concentrer sur les premiers points du graphe.

> [!INDICATION]
> Pour utiliser l’équation du modèle en vérification, isoler le facteur exponentiel puis appliquer le logarithme népérien.

#### Solution

Sur le graphe du document-réponse 2, on trace l’horizontale $T=90\,^\circ\mathrm C$, puis on projette sur l’axe des temps l’intersection avec la courbe passant au voisinage des premiers points. On lit **environ 11 min** après l’arrêt du chauffage.

Dans le modèle exponentiel de Q4, la durée pour atteindre $90\,^\circ\mathrm C$ s’obtient aussi en inversant la relation de température.

$$t_{90}=\tau\ln\!\left(\frac{T_i-T_0}{90\,^\circ\mathrm C-T_0}\right)$$

$$t_{90}\simeq 110\,\mathrm{min}\times\ln(80/70)$$

$$\boxed{t_{90}\simeq 15\,\mathrm{min}\text{ selon le modèle}}$$

La lecture directe des premiers points donne une durée un peu plus courte que le modèle ajusté sur un refroidissement plus long.

## Exercice C — De la musique dans le calme

La première partie étudie l’atténuation avec un seul haut-parleur. La seconde traite la superposition de deux ondes, d’abord pour un casque antibruit puis pour deux haut-parleurs qui émettent en phase.

**Rappel de cours.** Une source ponctuelle qui rayonne de la même manière dans toutes les directions répartit sa puissance sur une sphère centrée sur elle. L’aire de cette sphère croît comme le carré de sa distance à la source. Pour des interférences, le déphasage à la réception dépend du déphasage à l’émission et de la différence de marche.

### Première partie

### Q1

> [!INDICATION]
> Identifier deux façons de diminuer l’intensité à la réception. Penser à la propagation de l’onde dans l’espace et à ce qu’elle peut rencontrer.

#### Solution

- **S’éloigner du haut-parleur.** L’onde se répartit sur une surface de plus en plus grande. La puissance reçue par unité de surface baisse par atténuation géométrique.
- **Interposer une protection absorbante**, par exemple des bouchons. L’atténuation se fait par absorption d’une partie de l’énergie transportée par l’onde avant qu’elle n’atteigne l’oreille.

### Q2

> [!INDICATION]
> Partir de la définition logarithmique du niveau sonore et isoler le rapport $I_1/I_0$.

#### Solution

Le niveau sonore $L_1$ est lié à l’intensité $I_1$ et à l’intensité de référence $I_0$.

$$L_1=10\log_{10}\!\left(\frac{I_1}{I_0}\right)$$

$$I_1=I_0\,10^{L_1/10}$$

Pour $I_0=1{,}0\times10^{-12}\,\mathrm{W\cdot m^{-2}}$ et $L_1=85\,\mathrm{dB}$, on obtient

$$\boxed{I_1\simeq 3{,}2\times10^{-4}\,\mathrm{W\cdot m^{-2}}}$$

> [!METHODE]
> Le décibel exprime ici le logarithme d’un rapport d’intensités. À chaque augmentation de $10\,\mathrm{dB}$, l’intensité est multipliée par dix.

### Q3

> [!INDICATION]
> Écrire le rapport des intensités à deux distances en utilisant la loi de l’atténuation géométrique.

> [!INDICATION]
> Soustraire les expressions des niveaux en décibels en gardant le facteur 10 devant le logarithme décimal du rapport des intensités. Retrouver ensuite le rapport des distances.

#### Solution

À puissance sonore constante, l’intensité est inversement proportionnelle au carré de la distance à la source. Le rapport d’intensités correspondant à une baisse du niveau de $10\,\mathrm{dB}$ vaut $1/10$.

$$\frac{I_2}{I_1}=\left(\frac{d_1}{d_2}\right)^2$$

$$L_1-L_2=10\log_{10}\!\left(\frac{I_1}{I_2}\right)$$

$$d_2=d_1\,10^{(L_1-L_2)/20}$$

Avec $d_1=1{,}0\,\mathrm m$, le musicien doit se placer à la distance suivante du haut-parleur.

$$\boxed{d_2\simeq 3{,}2\,\mathrm m}$$

> [!METHODE]
> À puissance fixée, doubler la distance divise l’intensité par quatre et abaisse le niveau d’environ $6\,\mathrm{dB}$. C’est un contrôle de l’ordre de grandeur de la distance trouvée pour une baisse plus importante.

### Deuxième partie

### Q4

> [!INDICATION]
> Mesurer l’intervalle entre deux motifs identiques de la courbe. En déduire la fréquence et la placer dans le spectre des fréquences audibles.

#### Solution

Sur le document-réponse 3, deux maxima successifs sont espacés d’environ $1{,}0\,\mathrm{ms}$. La fréquence correspondante vaut

$$f=\frac{1}{T}$$

$$\boxed{f\simeq 1{,}0\times10^3\,\mathrm{Hz}}$$

Cette fréquence appartient au **domaine audible**, qui s’étend approximativement de 20 Hz à 20 kHz pour l’être humain.

> [!METHODE]
> Les sommets de la courbe donnent des repères équivalents d’une période à la suivante. On peut aussi mesurer plusieurs périodes successives puis diviser la durée lue par leur nombre. L’axe vertical porte la tension du microphone. La fréquence se lit avec l’échelle horizontale.

### Q5

> [!INDICATION]
> L’onde mesurée et l’onde émise par le casque se superposent à l’oreille. Se demander quelle somme on veut obtenir à chaque instant.

> [!INDICATION]
> Repérer sur l’annexe les passages par zéro et les extrema du signal pour reconstruire la courbe à tracer.

#### Solution

Le signal à produire à l’oreille est le symétrique du signal mesuré par rapport à l’axe horizontal $u=0$. Il conserve la période et l’amplitude du bruit. Il est en opposition de phase avec le signal initial.

$$\boxed{u_{\text{casque}}(t)=-u_{\text{bruit}}(t)}$$

Pour reproduire la sinusoïde sur le document-réponse 3, placer les points suivants, puis prolonger périodiquement avec une période de $1{,}0\,\mathrm{ms}$.

| $t$ (ms) | 0 | 0,25 | 0,50 | 0,75 | 1,00 |
| --- | --- | --- | --- | --- | --- |
| $u_{\text{casque}}$ (mV) | 0 | −12 | 0 | +12 | 0 |

La superposition donne une amplitude résultante nulle à l’oreille. Il s’agit d’**interférences destructives**.

### Q6

> [!INDICATION]
> Comparer le chemin parcouru par chacune des deux ondes jusqu’au milieu du segment. Relier le résultat au déphasage à la réception.

#### Solution

Les haut-parleurs émettent en phase à la même fréquence. Au milieu, le musicien est à la même distance des deux sources et la différence de marche est nulle. Les deux ondes arrivent en phase et leurs amplitudes s’ajoutent. **L’intensité correspond à un maximum d’interférences constructives.**

> [!METHODE]
> Deux signaux de même fréquence issus d’une source commune gardent entre eux un déphasage stable en chaque point. S’ils sont émis en phase, un écart de marche égal à un nombre entier de longueurs d’onde les fait arriver en phase.

### Q7

> [!INDICATION]
> Calculer la longueur d’onde, puis rechercher le plus petit écart de marche qui produise une opposition de phase.

> [!INDICATION]
> Dessiner le milieu et une nouvelle position sur l’axe des haut-parleurs. Exprimer séparément ce que gagne l’un des trajets et ce que perd l’autre.

#### Solution

Pour localiser le premier minimum, on néglige la variation des amplitudes reçues au voisinage du milieu. Les haut-parleurs émettant en phase, ce minimum est obtenu pour une différence de marche égale à une demi-longueur d’onde.

$$\lambda=\frac{c}{f}$$

$$\lambda=0{,}340\,\mathrm m$$

Pour un déplacement de norme $x$ sur l’axe vers l’un des haut-parleurs, les distances deviennent $D/2-x$ et $D/2+x$. La différence de marche vaut $2x$. Dans toute autre direction, l’inégalité triangulaire borne la variation de chacune des distances par $x$, donc la différence de marche par $2x$.

$$2x_{\min}=\frac{\lambda}{2}$$

$$x_{\min}=\frac{\lambda}{4}$$

$$\boxed{x_{\min}=8{,}5\,\mathrm{cm}}$$

Le musicien se déplace de cette distance vers l’un ou l’autre haut-parleur, sur leur axe.

> [!PIEGE]
> Sur l’axe, un mouvement vers une source rapproche l’auditeur de cette source et l’éloigne de l’autre de la même longueur. L’écart de marche varie donc deux fois plus vite que le déplacement. Les deux ondes peuvent avoir des amplitudes différentes à cette position. L’opposition de phase correspond alors à une forte atténuation avec un son résiduel.

Avec des haut-parleurs de même puissance, le modèle géométrique donne un écart de niveaux d’environ $1{,}5\,\mathrm{dB}$ entre les sons évalués séparément aux distances de $0{,}935\,\mathrm m$ et $1{,}105\,\mathrm m$. Cet écart est inférieur au seuil de masquage donné dans l’énoncé. La forte atténuation au premier minimum s’explique par les interférences.

## Bilan

- Dans une chaîne de puissance, repérer les deux points entre lesquels on calcule le rendement. Dans un bilan d’énergie, intégrer les transferts sur leurs durées et conserver le signe des phases de récupération. Le passage à un aller complet repose sur l’énergie moyenne d’un cycle et sur la consommation des équipements pendant tout le trajet.
- En statique, tracer la frontière du système avant d’écrire le bilan des forces. Choisir le point où l’on calcule les moments en fonction de la réaction que l’on souhaite éliminer. Terminer en comparant la plus grande charge au seuil par essieu. Pour le carrefour, distinguer les délais avant l’ouverture du passage et le temps de franchissement.
- Pour un mouvement rectiligne, associer pente et accélération, aire sous le graphe et distance. Après un départ arrêté à accélération constante, la distance croît comme le carré du temps et l’énergie cinétique croît comme la distance.
- Pour un refroidissement exponentiel, travailler avec l’écart à la température du thermostat. La constante de temps se lit à partir de la fraction $1/\mathrm e$ de l’écart initial. La lecture au voisinage d’une température cible donne une estimation directe de son temps d’atteinte.
- Pour l’acoustique, distinguer l’intensité et son niveau en décibels. En présence de deux ondes cohérentes, calculer la différence de marche, puis la comparer à la longueur d’onde. La géométrie détermine comment cette différence varie lorsqu’on se déplace.
