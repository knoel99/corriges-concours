# Bac technologique STI2D — sti2d nc2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cd9fae5382b9ba158db45a0bac62c268768ead08#diff-30d65b506820235607c736ab0eb8b127f2cba6fbdbae52c5ee45ae9e595f53f8) |

## Présentation du sujet

L’épreuve 18ET2DNC3 d’enseignements technologiques transversaux dure 4 heures et est de coefficient 8. La calculatrice est autorisée. Les 28 questions portent sur le tramway de Reims et sont réparties en deux parties indépendantes.

- **Partie 1 · 3 heures.** Les deux premières questions exploitent le diagramme des cas d’utilisation et le dossier de presse. Viennent ensuite le bilan d’énergie d’un trajet, les émissions associées et la chaîne de traction. La fin de la partie suit l’information du capteur de température jusqu’à la supervision.
- **Partie 2 · 1 heure.** Le poids d’une portée de caténaire sert à modéliser son action sur le bras. Les directions et les intensités des efforts se déterminent par statique graphique, puis la contrainte simulée dans le rétreint est comparée à la limite élastique.

Les questions de lecture et de conversion donnent des points d’appui rapides (1.3, 1.13, 1.14, 1.17, 2.1 et 2.6). Réserver du temps aux tracés du DR3 et du DR4, où il faut placer chaque palier ou chaque vecteur à la bonne position. Pour les deux exercices du DR3, les repères 1.19 et 1.21 imprimés sur la planche correspondent aux questions 1.16 et 1.18 du dossier sujet.

## Partie 1 — Analyse du fonctionnement d’une rame de tramway Citadis 302

**Rappels de cours.** Une chaîne d’énergie se lit en suivant ce que transmet chaque liaison et ce que change chaque bloc. L’énergie est le produit d’une puissance par sa durée d’application quand celle-ci est constante. Un rendement compare la grandeur utile en sortie à la grandeur absorbée en entrée. Dans la chaîne d’information, le capteur convertit une grandeur physique en donnée numérique, puis le réseau transporte cette donnée jusqu’à la supervision.

### Q1.1

> [!INDICATION]
> Repérer les acteurs qui utilisent ou pilotent le tramway. Identifier ensuite les éléments matériels extérieurs à la frontière du système.

> [!INDICATION]
> Lire la flèche « include » depuis le cas qui exige un service vers le cas inclus. Appliquer cette lecture à l’autorisation de mouvement.

#### Solution

Les **passagers** utilisent la rame pour se déplacer et le **pilote** la conduit. Ce sont les acteurs principaux. **Les stations, les rails et le réseau électrique** sont les acteurs secondaires non humains. Les autres usagers des voies de circulation forment un acteur secondaire humain.

Le cas « Autoriser le déplacement » inclut « Stopper la rame ». Dans la logique de sécurité du sujet, le déplacement est autorisé avec une fonction d’arrêt disponible, utilisable lorsque les conditions de circulation ou un danger imposent de stopper la rame.

### Q1.2

> [!INDICATION]
> Chercher dans les coupures un effet sur l’air ou le milieu urbain, un effet sur les usagers et un effet sur l’activité économique. Le DT3 décrit à la fois le chantier et la vie de la ville après sa mise en service.

#### Solution

| Axe | Apports relevés dans les documents |
| --- | --- |
| Environnemental | La traction électrique évite les gaz d’échappement sur le parcours. Le DT3 décrit aussi un transport peu bruyant qui occupe peu d’espace et des aménagements avec des arbres et des surfaces engazonnées. |
| Social | Le réseau de transports collectifs est renforcé, avec un réseau de bus réorganisé et une meilleure desserte. Le réaménagement élargit les trottoirs et crée des espaces piétons. Le DT2 relie les fumées du diesel à un risque accru de cancer du poumon, ce qui éclaire l’intérêt sanitaire d’une moindre exposition le long des voies. |
| Économique | Le chantier bénéficie en premier lieu aux travaux publics. Une fois en service, le tramway doit fluidifier les déplacements et les échanges, améliorer l’image de l’agglomération et stimuler l’activité dans les rues qu’il traverse. |

Le DT3 annonce un objectif de 42 millions de voyages par an sur l’ensemble du réseau collectif, contre 30 millions au moment de l’article. C’est une hausse visée de 40 %.

### Q1.3

> [!INDICATION]
> Sur le DT4, encadrer le segment horizontal du graphe de vitesse. Lire les deux instants qui délimitent le rectangle correspondant sur le graphe de puissance.

#### Solution

Le palier du DT4 s’étend de 14 s à 94 s, avec une puissance de $214\ \mathrm{kW}$.

$$\Delta t=94\ \mathrm{s}-14\ \mathrm{s}$$

$$\Delta t=80\ \mathrm{s}$$

L’énergie correspond à l’aire du rectangle sous la courbe de puissance.

$$E_{\mathrm{palier}}=P_{\mathrm{palier}}\Delta t$$

Comme $1\ \mathrm{kW}=1\ \mathrm{kJ/s}$, le produit de 214 par 80 donne une énergie en kilojoules.

$$\boxed{E_{\mathrm{palier}}=17\,120\ \mathrm{kJ}}$$

Une énergie de $1\ \mathrm{kWh}$ vaut $3\,600\ \mathrm{kJ}$. La division par 3 600 donne

$$E_{\mathrm{palier}}\approx 4{,}76\ \mathrm{kWh}$$

> [!PIEGE]
> Le temps indiqué à droite du palier est compté depuis le départ. La durée de cette phase se calcule par différence entre ses deux bornes.

### Q1.4

> [!INDICATION]
> Faire le bilan dans une seule unité d’énergie. Sur le DT4, regarder de quel côté de l’axe du temps se trouve la puissance de freinage.

#### Solution

La rame reçoit de l’énergie pendant l’accélération et le palier. L’énergie restituée au freinage intervient avec un signe négatif.

$$E_{\mathrm{trajet}}=E_{\mathrm{DEM}}+E_{\mathrm{palier}}+E_{\mathrm{FREIN}}$$

$$E_{\mathrm{trajet}}=(5\,495+17\,120-1\,650)\ \mathrm{kJ}$$

$$E_{\mathrm{trajet}}=20\,965\ \mathrm{kJ}$$

$$\boxed{E_{\mathrm{trajet}}\approx 5{,}82\ \mathrm{kWh}}$$

> [!METHODE]
> Le triangle de freinage a une base de 6 s et une hauteur de 550 kW en valeur absolue. Son aire permet de contrôler les $1\,650\ \mathrm{kJ}$ récupérés.

### Q1.5

> [!INDICATION]
> Relever la ligne de la France dans le tableau de la page 4. Choisir l’unité d’énergie qui se simplifie avec celle du facteur d’émission.

#### Solution

Pour l’électricité produite en France en 2013, le tableau donne le facteur $f_{\mathrm{FR}}=0{,}069\ \mathrm{kg\,CO_2e/kWh}$.

$$m_{\mathrm{CO_2e}}=f_{\mathrm{FR}}E_{\mathrm{trajet}}$$

$$m_{\mathrm{CO_2e}}\approx 0{,}069\times 5{,}82\ \mathrm{kg\,CO_2e}$$

$$\boxed{m_{\mathrm{CO_2e}}\approx 0{,}40\ \mathrm{kg\,CO_2e}}$$

Cela représente environ **402 g d’équivalent CO₂ pour la rame entière sur le trajet type**.

### Q1.6

> [!INDICATION]
> Reporter la valeur du tramway sur l’axe du diagramme comparatif. Regarder quelles barres s’arrêtent avant ou après ce repère.

#### Solution

| Transport | Émissions en g de CO₂ par km et par passager |
| --- | ---: |
| Métro | Environ 30 |
| Tramway de Reims | 53 (donnée de la question) |
| Bus | Environ 100 |
| Voiture moyenne | Environ 140 |
| 4 × 4 de luxe | Environ 315 |

**Le tramway émet moins de CO₂ par passager que le bus et les deux véhicules routiers du graphique. Le métro présente la valeur la plus basse.** Le tramway se situe aux environs de la moitié de la valeur du bus dans les conditions de cette comparaison.

> [!PIEGE]
> Le résultat de Q1.5 concerne toute la rame. Les 53 g du réseau de Reims tiennent déjà compte de la distance et de l’occupation.

### Q1.7

> [!INDICATION]
> Pour chaque flèche du DR1, repérer le composant qui vient de fournir l’énergie. Utiliser le DT6 pour déterminer la nature de l’électricité à la sortie du redresseur et de l’onduleur.

> [!INDICATION]
> Chercher où apparaît un arbre qui tourne. À partir de cette conversion, suivre les composants qui transmettent la rotation jusqu’à la roue.

#### Solution

Les transformateurs du DT5 abaissent la tension alternative de 63 kV à 20 kV, puis à 590 V. La ligne aérienne et le pantographe transmettent la sortie du redresseur aux deux onduleurs embarqués. L’onduleur 1 alimente les moteurs 1 et 2, et l’onduleur 2 alimente les moteurs 3 et 4.

| Liaison sur le DR1 | Forme de l’énergie |
| --- | --- |
| Entrée du transformateur HTB, liaison HTB–HTA et sortie du transformateur HTA | Électrique alternative triphasée |
| Redresseur → onduleurs 1 et 2 | **Électrique continue** |
| Onduleurs → moteurs | **Électrique alternative triphasée** |
| Moteurs → réducteurs | **Mécanique de rotation** |
| Réducteurs → essieux → roues | **Mécanique de rotation** |

> [!METHODE]
> Le symbole sinusoïdal du DT6 indique une alimentation alternative et le signe « = » indique du continu. Le redresseur et l’onduleur font les conversions inverses l’un de l’autre.

### Q1.8

> [!INDICATION]
> Utiliser l’adhérence du cas défavorable pour placer la verticale de lecture. Reporter la force nécessaire au démarrage sur cette verticale.

> [!INDICATION]
> Les droites du DR2 donnent des efforts transmissibles. Chercher les configurations dont la droite est au-dessus de la force nécessaire, pour le coefficient imposé.

#### Solution

Le point demandé est **à l’abscisse 0,30 et à l’ordonnée 80 kN**. Sur cette même verticale, on lit des limites d’environ 25 kN pour un moteur, 50 kN pour deux moteurs et 100 kN pour quatre moteurs.

**Parmi les configurations représentées, seuls quatre moteurs permettent de transmettre les 80 kN requis** dans le cas défavorable.

> [!METHODE]
> À coefficient d’adhérence donné, une charge normale totale plus élevée sur les essieux moteurs augmente l’effort que leurs roues peuvent transmettre aux rails.

### Q1.9

> [!INDICATION]
> À vitesse constante, traduire l’équilibre des forces suivant la direction du mouvement. La puissance mécanique d’un effort dans la direction du mouvement s’obtient avec la vitesse en mètres par seconde.

> [!INDICATION]
> La puissance calculée aux roues est celle de la rame entière. Remonter d’une sortie de réducteur à l’arbre du moteur correspondant.

#### Solution

À vitesse constante, la force de traction équilibre les $14{,}2\ \mathrm{kN}$ d’effort résistant du modèle. La conversion de la vitesse donne

$$v=\frac{38}{3{,}6}\ \mathrm{m/s}$$

La puissance totale délivrée aux roues vaut

$$P_{\mathrm{roues}}=F_{\mathrm{opp}}v$$

$$P_{\mathrm{roues}}\approx 149{,}9\ \mathrm{kW}$$

Chaque chaîne fournit un quart de la puissance aux roues. Elle reçoit la puissance mécanique $P_m$ à l’entrée de son réducteur de rendement $\eta_R$.

$$P_{\mathrm{roues}}=4\eta_R P_m$$

$$P_m=\frac{F_{\mathrm{opp}}v}{4\eta_R}$$

$$\boxed{P_m\approx 44{,}1\ \mathrm{kW}}$$

> [!PIEGE]
> En remontant de la puissance utile à la puissance d’entrée du réducteur, on divise par $\eta_R$. Les 80 kN servent à l’étude du démarrage en Q1.8 et les 14,2 kN à celle du palier.

### Q1.10

> [!INDICATION]
> Encadrer le moteur seul sur le schéma-bloc. Quelle puissance entre dans ce bloc et quelle puissance sort de son arbre ?

#### Solution

La puissance utile est celle calculée à l’arbre du moteur en Q1.9. La question donne $47{,}4\ \mathrm{kW}$ de puissance électrique absorbée par ce même moteur.

$$\eta_m=\frac{P_m}{P_{\mathrm{élec},m}}$$

$$\eta_m\approx \frac{44{,}1}{47{,}4}$$

$$\boxed{\eta_m\approx 93\ \%}$$

> [!PIEGE]
> Les 214 kW du DT4 caractérisent la rame entière dans le bilan du trajet. Le dénominateur du rendement demandé ici doit correspondre au moteur seul.

### Q1.11

> [!INDICATION]
> Écrire les rendements du moteur et du réducteur avec la puissance intermédiaire $P_m$. Chercher l’opération qui fait disparaître cette puissance.

#### Solution

Le réducteur reçoit la puissance mécanique $P_m$ à son entrée et fournit une puissance mécanique $P_{\mathrm{sortie},R}$ à sa sortie.

$$\eta_R=\frac{P_{\mathrm{sortie},R}}{P_m}$$

Le produit des rendements élimine la puissance intermédiaire $P_m$. Le rapport obtenu compare $P_{\mathrm{sortie},R}$ à la puissance électrique absorbée par le moteur.

$$\eta_{\mathrm{ensemble}}=\eta_m\eta_R$$

$$\eta_{\mathrm{ensemble}}\approx 0{,}93\times 0{,}85$$

$$\boxed{\eta_{\mathrm{ensemble}}\approx 79\ \%}$$

### Q1.12

> [!INDICATION]
> Relever le rendement du bus. Comparer les énergies absorbées par les deux chaînes pour une même énergie utile aux roues.

#### Solution

Le bus convertit en énergie utile aux roues 35 % de l’énergie fournie par le gazole, d’après le schéma. Le moteur et le réducteur du tramway fournissent aux roues 79 % environ de l’énergie électrique absorbée par le moteur. **Sur les chaînes modélisées, le rendement du tramway vaut environ 2,3 fois celui du bus.**

Pour une même énergie utile $E_{\mathrm{roues}}$, l’énergie reçue par une chaîne de rendement $\eta$ vaut

$$E_{\mathrm{entrée}}=\frac{E_{\mathrm{roues}}}{\eta}$$

En divisant le rendement du bus par celui du tramway, on trouve que ce dernier demande environ 44 % de l’énergie d’entrée du bus pour le même travail aux roues, sur les périmètres retenus.

### Q1.13

> [!INDICATION]
> Dans le DT7, relever les deux températures extrêmes de la colonne qui associe les températures aux codes.

#### Solution

On retient les températures extrêmes du tableau du DT7, soit **−55 °C à +130 °C**. Le quantum de $0{,}0625\ ^\circ\mathrm{C}$ donne l’écart de température entre deux codes consécutifs.

### Q1.14

> [!INDICATION]
> Repérer la colonne du signe dans le registre. Comparer le premier bit d’un exemple du DT7 au-dessus de zéro à celui d’un exemple en dessous de zéro.

#### Solution

Le code du DT7 à $+25\ ^\circ\mathrm{C}$ commence par 0 et celui à $-55\ ^\circ\mathrm{C}$ commence par 1. **Pour une température positive, le bit de signe vaut $D_{15}=0$.**

### Q1.15

> [!INDICATION]
> Séparer le signe, les bits d’état et les bits de température. Repérer dans ces derniers celui qui porte le poids $2^0$.

> [!INDICATION]
> Faire la somme des poids des positions qui contiennent un 1, puis appliquer le quantum du capteur.

#### Solution

Le bit $D_{15}$ vaut 0, donc la valeur est positive. Les trois derniers bits sont des bits d’état. La valeur utile est contenue dans les douze bits $D_{14}$ à $D_3$, lus de gauche à droite sous la forme $0011\,1010\,1100$.

Le poids le plus faible, $2^0$, est porté par $D_3$. Le premier 1 se trouve en $D_{12}$, de poids $2^9$. En poursuivant le repérage, on obtient

$$N=2^9+2^8+2^7+2^5+2^3+2^2$$

$$N=940$$

Chaque pas de code représente $q=0{,}0625\ ^\circ\mathrm{C}$. On multiplie donc le nombre de pas par le quantum.

$$\theta=Nq$$

$$\boxed{\theta=58{,}75\ ^\circ\mathrm{C}}$$

> [!PIEGE]
> Dans le registre de 16 bits, le poids faible de la température est en $D_3$. Le décodage direct du mot de 16 bits entier donnerait un poids erroné aux bits de température.

### Q1.16

> [!INDICATION]
> Appliquer la convention NRZ du sujet à une case de durée $T$ à la fois. Examiner les frontières entre deux cases portant des bits identiques.

#### Solution

Le premier tracé du DR3 se complète avec un palier de durée $T$ par bit, à $+V$ pour un 1 et à $-V$ pour un 0.

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| Niveau | +V | +V | −V | +V | −V | −V | −V | +V | −V | +V |

En comptant depuis le début de la première case, les fronts se situent aux instants $2T, 3T, 4T, 7T, 8T, 9T$. Une suite de bits identiques forme un seul palier qui dure plusieurs intervalles $T$.

### Q1.17

> [!INDICATION]
> Convertir la durée d’un bit en secondes. Déterminer combien de ces intervalles tiennent dans une seconde.

#### Solution

Le codage transmet un bit par intervalle de durée $T$.

$$T=2\times 10^{-6}\ \mathrm{s}$$

Le débit brut de transmission est donc

$$D_b=\frac{1}{T}$$

$$\boxed{D_b=500\,000\ \mathrm{bit\cdot s^{-1}}}$$

Ce débit vaut **500 kbit/s**, même quand plusieurs bits partagent un palier.

### Q1.18

> [!INDICATION]
> Lire le signal de départ du second tracé du DR3 en suivant les paliers de la gauche vers la droite. Compter les bits identiques consécutifs de la trame émise.

> [!INDICATION]
> Après chaque groupe de cinq bits émis de même polarité, ajouter un bit opposé et reprendre le comptage à partir de celui-ci.

#### Solution

Le signal de la ligne « Trame avant stuffing » occupe les cases 1 à 21. La numérotation ci-dessous désigne les positions dans cette trame d’origine. Les bits de bourrage apparaissent en gras.

| Positions d’origine | Bits lus | Bits transmis |
| --- | --- | --- |
| 1 à 2 | 1 0 | 1 0 |
| 3 à 9 | 1 1 1 1 1 1 1 | 1 1 1 1 1 **0** 1 1 |
| 10 à 15 | 0 0 0 0 0 0 | 0 0 0 0 0 **1** 0 |
| 16 à 21 | 1 1 1 1 0 1 | 1 1 1 1 0 1 |

Les ajouts suivent les bits d’origine 7 et 14. Ils occupent les cases 8 et 16 de la suite de **23 bits** à tracer, au niveau haut pour un 1 et bas pour un 0.

**Trame à reporter** — 1 0 1 1 1 1 1 **0** 1 1 0 0 0 0 0 **1** 0 1 1 1 1 0 1

> [!PIEGE]
> Les positions se décalent à chaque ajout. Le bit de bourrage s’insère après le cinquième bit identique, sans le remplacer, et décale d’une case les bits suivants.

### Q1.19

> [!INDICATION]
> Suivre une mesure de température du capteur à la supervision. Relier le mode différentiel et les transitions imposées aux perturbations que la transmission peut rencontrer.

#### Solution

Le LM92 fournit à la carte de surveillance une température numérisée sur la liaison I²C. Le bus CAN relie les cartes à la supervision. Il transmet les informations de fonctionnement à **500 kbit/s**. Les mesures sont ainsi disponibles pour le conducteur et le centre de maintenance, qui peuvent suivre l’état des organes et repérer les défauts.

La supervision bénéficie d’une transmission différentielle, qui réduit l’effet des perturbations communes aux deux fils. Le bourrage force des transitions, ce qui aide le récepteur à rester synchronisé. Dans la partie soumise au bourrage, une suite de plus de cinq bits de même polarité révèle une anomalie. **La liaison est adaptée au suivi des organes de la rame et fournit un moyen de détecter des défauts de transmission.**

### Q1.20

> [!INDICATION]
> Reprendre l’objectif de service et les trois études techniques. Pour chacun, retrouver un résultat ou une caractéristique qui motive la conclusion.

#### Solution

- **Service et cadre de vie.** La rame de 160 places à plancher plat constitue une offre de capacité accrue sur un itinéraire où la ligne de bus H était saturée. L’exploitation s’accompagne d’aménagements urbains, d’une desserte renforcée et des retombées économiques attendues dans le DT3.
- **Énergie et environnement.** Le trajet type consomme environ 5,82 kWh nets après récupération au freinage, pour environ 0,40 kg d’équivalent CO₂ lié à la production d’électricité. L’estimation de 53 g par kilomètre et par passager place le tramway sous les valeurs du bus et des voitures du graphique. La traction électrique évite les émissions d’échappement le long de la ligne.
- **Motorisation.** Quatre moteurs permettent de fournir les 80 kN de démarrage à l’adhérence minimale retenue. Le rendement moteur-réducteur d’environ 79 % est supérieur à celui de la chaîne du bus donnée dans le sujet, sur des périmètres différents (cf. Q1.12).
- **Information de sécurité.** Les capteurs et les cartes envoient les mesures à la supervision. Le bus différentiel et le bourrage contribuent à la fiabilité de ce transport d’information.

## Partie 2 — Ligne de contact pour l’alimentation en énergie

**Rappels de cours.** Un poids est une force verticale dirigée vers le bas, d’intensité $mg$. Dans le modèle plan du sujet, un pivot parfait transmet une force au point de liaison. Un solide immobile vérifie l’équilibre des forces et des moments. Le coefficient de sécurité utilisé ici rapporte la limite élastique du matériau à la contrainte maximale calculée.

### Q2.1

> [!INDICATION]
> Lire la longueur entre deux supports et choisir, dans le DT8, la ligne correspondant à la caténaire de tramway. Calculer sa masse avant son poids.

#### Solution

L’écartement de deux supports vaut $L=25\ \mathrm{m}$. La ligne « tramway » du tableau indique une masse linéique $\mu=1{,}52\ \mathrm{kg/m}$. La masse $m$ de la portée s’obtient par multiplication.

$$m=\mu L$$

$$m=38\ \mathrm{kg}$$

Le poids correspondant vaut

$$P_{\mathrm{cat}}=mg$$

Avec $g=9{,}81\ \mathrm{m/s^2}$, la valeur calculée est de $372{,}78\ \mathrm{N}$, soit

$$\boxed{P_{\mathrm{cat}}\approx 373\ \mathrm{N}}$$

### Q2.2

> [!INDICATION]
> Lire le sens positif des axes du DT9. Repérer le point où le modèle place la force de la caténaire et le point où le torseur est écrit.

#### Solution

En $D$, le modèle applique une force de poids dirigée vers le bas. Comme $\vec y$ est orienté vers le haut, la composante suivant $y$ est négative.

$$\vec F_{\mathrm{cat}\to 1}=-373\,\vec y\ \mathrm{N}$$

Le point de réduction du torseur est le point d’application $D$. Le bras de levier y est nul, donc le moment de cette force en $D$ est nul dans les trois directions. Dans la base du DT9, le torseur s’écrit

$$\left\{\mathcal T_{\text{caténaire}\to 1}\right\}_D=\begin{pmatrix}0 & 0 \\ -373 & 0 \\ 0 & 0\end{pmatrix}_{R}$$

La première colonne contient les composantes de la résultante en newtons. La seconde contient celles du moment en newtons-mètres.

### Q2.3

> [!INDICATION]
> Isoler le rétreint. Choisir l’un des deux pivots comme point de calcul des moments et raisonner sur le bras de levier de la force appliquée à l’autre pivot.

#### Solution

Le rétreint (2), de poids négligé, est soumis dans le plan aux deux forces des pivots en $A$ et $C$. On calcule les moments en $A$ où la force du pivot a un moment nul.

Pour équilibrer les moments, la force exercée en $C$ doit elle aussi avoir un moment nul par rapport à $A$. Sa droite d’action passe donc par les deux pivots. L’équilibre des forces impose deux forces opposées de même intensité. **Les deux actions ont pour support la droite $(AC)$.**

> [!METHODE]
> Pour un solide en équilibre sous deux forces, la droite joignant leurs points d’application donne leur direction commune. Le sens de chacune se détermine à partir du chargement.

### Q2.4

> [!INDICATION]
> Isoler le bras avec la charge équivalente placée en $G$. Deux droites d’action sont connues. Utiliser la propriété d’équilibre de trois forces coplanaires non parallèles.

> [!INDICATION]
> Convertir la charge de 1 230 N en longueur à l’échelle du DR4. Fermer ensuite le triangle des forces à l’aide de parallèles aux directions trouvées sur le schéma.

#### Solution

Le bras est soumis à l’action du fût en $B$, à celle du rétreint en $C$ et au poids équivalent $\vec P$ de $1\,230\ \mathrm{N}$ appliqué en $G$.

À l’équilibre, les droites d’action concourent. On prolonge donc $(AC)$ jusqu’à la verticale passant par $G$. Si $I$ est cette intersection, **la droite $(BI)$ est le support de l’action du fût en $B$**.

Le triangle des forces se construit dans la zone de tracé du DR4.

1. Depuis l’origine, tracer $\vec P$ vers le bas, de longueur $6{,}15\ \mathrm{cm}$ à raison de $200\ \mathrm{N}$ par centimètre.
2. Faire passer une parallèle à $(BI)$ par la pointe de $\vec P$. Faire passer une parallèle à $(AC)$ par l’origine. Le croisement de ces parallèles donne le troisième sommet du triangle.
3. Tracer $\vec B_{0\to 1}$ de la pointe de $\vec P$ vers ce sommet, en montant vers la droite. Compléter avec $\vec C_{2\to 1}$ du sommet vers l’origine, en montant vers la gauche.

On mesure environ $9{,}0\ \mathrm{cm}$ pour le premier de ces efforts et $9{,}6\ \mathrm{cm}$ pour le second.

$$\boxed{\lVert\vec B_{0\to 1}\rVert\approx 1{,}8\ \mathrm{kN}}$$

$$\boxed{\lVert\vec C_{2\to 1}\rVert\approx 1{,}9\ \mathrm{kN}}$$

> [!METHODE]
> Le schéma du bras donne les directions, et le triangle des forces donne les intensités. Sur un affichage redimensionné, on peut comparer les longueurs mesurées à celle du vecteur connu $\vec P$, puis multiplier les rapports par $1\,230\ \mathrm{N}$.

### Q2.5

> [!INDICATION]
> Repartir du sens de l’action en $C$ obtenue sur le bras. Inverser cette action pour connaître la force exercée par le bras sur le rétreint.

#### Solution

L’effort exercé par le rétreint sur le bras en $C$ est dirigé vers $A$. La force réciproque du bras sur le rétreint est donc dirigée de $A$ vers $C$.

Le fût tire à l’autre extrémité, dans le sens de $C$ vers $A$. Les deux forces tendent à allonger le rétreint. **Il travaille en traction axiale.**

> [!PIEGE]
> Le triangle des forces de Q2.4 porte sur le bras isolé. Pour décrire le chargement du rétreint, il faut prendre la force réciproque en $C$.

### Q2.6

> [!INDICATION]
> Relever la graduation haute de l’échelle des contraintes équivalentes. Convertir son unité en mégapascals.

#### Solution

La valeur maximale affichée sur le DT9 est de $26\,257\,598\ \mathrm{N/m^2}$. Un newton par mètre carré vaut un pascal. Comme un mégapascal vaut un million de pascals, on divise cette valeur par $10^6$.

$$\boxed{\sigma_{\max}\approx 26{,}26\ \mathrm{MPa}}$$

### Q2.7

> [!INDICATION]
> Lire la limite élastique sous l’image de simulation. Comparer cette limite à la contrainte de Q2.6 avec deux grandeurs exprimées dans la même unité.

#### Solution

Le DT9 donne $203\,943\,000\ \mathrm{N/m^2}$ pour la limite élastique, soit $203{,}943\ \mathrm{MPa}$. Le coefficient de sécurité vaut

$$s=\frac{R_e}{\sigma_{\max}}$$

$$s\approx\frac{203{,}943}{26{,}257\,598}$$

$$\boxed{s\approx 7{,}77}$$

Le coefficient est sans unité, car le numérateur et le dénominateur sont des contraintes.

### Q2.8

> [!INDICATION]
> Que signifie un coefficient de sécurité égal à 1 pour la contrainte du matériau ? Situer la valeur calculée par rapport à ce seuil.

#### Solution

Un coefficient de 1 correspond à une contrainte maximale égale à la limite élastique. Ici, la contrainte maximale atteint environ 13 % de la limite, puisque ce rapport vaut l’inverse du coefficient de sécurité. **Le rétreint dispose donc d’une marge importante vis-à-vis de la plastification pour la charge simulée.** Dans ce cas statique, le dimensionnement permet de maintenir le bras et la caténaire, ce qui contribue à la sécurité des usagers et à la continuité de l’alimentation.

## Bilan

- **Trajet et émissions.** Savoir lire les bornes d’une phase sur un graphe, calculer les aires algébriques et passer des kilojoules aux kilowattheures. Vérifier ensuite le périmètre du facteur d’émission et l’unité de chaque valeur comparée (Q1.3 à Q1.6).
- **Chaîne de traction.** Utiliser $P=Fv$ aux roues, répartir la puissance entre les moteurs et remonter le réducteur avec son rendement. Retrouver le rendement de plusieurs blocs successifs en identifiant les puissances communes entre eux (Q1.7 à Q1.12).
- **Chaîne d’information.** Distinguer le signe, le code utile et les bits d’état. Sur une trame, relier la durée d’un bit à son débit, puis compter les bits effectivement transmis pour le bourrage (Q1.13 à Q1.19).
- **Statique et résistance des matériaux.** Isoler le bon solide pour faire le bilan des actions. Construire les droites d’action, puis le polygone des forces à l’échelle. Déterminer la sollicitation à partir du sens des forces et comparer les contraintes dans une unité commune (Q2.1 à Q2.8).
