# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 0 — ene4jct u42 sujet 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2020/bts/bts_environnement-nucleaire_sous-e42-bts-environnement-nucleaire-juin-0-ene4jct-u42-sujet_2020/guide.md) |

## Présentation du sujet

La sous-épreuve U42 « Détermination et justification de choix techniques » dure quatre heures et a pour coefficient 3. La calculatrice autorisée est celle dont le mode examen est actif ou un modèle de type collège sans mémoire. Les documents-réponses DR1, DR2 et DR3 sont à rendre avec la copie.

Le circuit de refroidissement du réacteur à l’arrêt, dit RRA, prélève de l’eau du circuit primaire et en évacue la chaleur résiduelle. Le disque obturateur de la vanne de réglage a été endommagé. Le sujet étudie les choix mécaniques et électriques liés au remplacement de cette vanne RRA 013 VP par le modèle 7600-8.

- **Partie A, QA1 à QA4.** Identifier les flux qui traversent le circuit puis la vanne et compléter deux actigrammes sur le DR1.
- **Partie B, QB1.1 à QB3.3.** Passer d’une pression à une force, vérifier le cisaillement de l’axe, exploiter le tracé du DR2 pour l’actionneur et calculer la puissance de manœuvre.
- **Partie C, QC1.1 à QC1.7.** Interpréter un signal 4–20 mA, retenir les références compatibles dans les tableaux et compléter le DR3 pour la mesure de température.

Une répartition possible des quatre heures est de consacrer 25 minutes à la partie A, 1 h 55 à B, 1 h 10 à C et 30 minutes à la lecture initiale et à la vérification des trois documents-réponses. Les cotes et les références retrouvées dans le PDF local sont données avec la précision qu’autorise le document.

## Partie A — Analyse et compréhension

L’analyse descend du circuit complet vers l’un de ses composants. À chaque niveau, la fonction décrit la transformation que le système réalise sur la matière d’œuvre.

### QA1

> [!INDICATION]
> Suivre le trajet de l’eau entre son point de prélèvement et les points de refoulement. Chercher quelle grandeur physique le circuit transforme.

> [!INDICATION]
> Dans un actigramme, le flux à transformer entre par la gauche. Les énergies et les consignes arrivent par le haut. Le nom du système figure sous le bloc.

#### Solution

Le circuit RRA prélève l’eau du primaire et la fait circuler dans les échangeurs pour évacuer la puissance résiduelle. Le DR1 se complète ainsi.

| Emplacement dans l’actigramme A-0 | Inscription |
| --- | --- |
| Entrée de matière d’œuvre | Eau chaude du circuit primaire, prélevée dans la branche chaude de la boucle 2 |
| Fonction inscrite dans le bloc | **Refroidir l’eau du circuit primaire pour évacuer la puissance résiduelle du réacteur à l’arrêt** |
| Sortie de matière d’œuvre | Eau refroidie, refoulée dans les branches froides des boucles 1 et 3 |
| Énergie | Électricité pour les pompes et air comprimé pour la commande de la vanne étudiée |
| Données de contrôle et de réglage | Conditions de mise en service à l’arrêt, consignes de température et de débit |
| Moyen sous le bloc | Circuit RRA |

L’évacuation de la chaleur résiduelle permet notamment le refroidissement lors du déchargement ou du rechargement du combustible.

> [!METHODE]
> Formuler la fonction avec un verbe à l’infinitif et son complément. Décrire le flux d’entrée et le flux de sortie avec un nom et un état reconnaissable.

### QA2

> [!INDICATION]
> Se placer aux deux extrémités de la vanne. Identifier le fluide qui la traverse et la grandeur sur laquelle agit la position du papillon.

#### Solution

La vanne RRA 013 VP **règle le débit d’eau de la branche où elle est implantée** en faisant varier l’ouverture de son disque. L’entrée est l’eau du circuit RRA en amont de la vanne. La sortie est l’eau du même circuit en aval, au débit réglé.

La variation d’ouverture modifie la perte de charge de la branche et donc son débit de fonctionnement. Pour une ouverture donnée, en régime établi, le même débit traverse l’entrée et la sortie de la vanne.

### QA3

> [!INDICATION]
> Relever l’énergie qui agit sur le piston pendant le fonctionnement normal. Repérer à quoi sert le volant.

#### Solution

La source d’énergie normale est **l’air comprimé**, donc une énergie pneumatique. L’air exerce une force sur le piston de l’actionneur. Le volant permet la manœuvre manuelle de secours avec l’énergie mécanique fournie par l’opérateur.

### QA4

> [!INDICATION]
> Reprendre les réponses précédentes et placer chaque élément sur sa flèche. Que reçoit la vanne de la régulation avant de changer d’ouverture ?

#### Solution

| Emplacement dans l’actigramme de la vanne, DR1 | Inscription |
| --- | --- |
| Entrée à gauche | Eau du circuit RRA en amont de la vanne |
| Fonction du bloc | **Régler le débit d’eau du circuit RRA** |
| Sortie à droite | Eau en aval de la vanne, au débit réglé |
| Flèche supérieure de gauche | Énergie pneumatique de l’air comprimé |
| Flèche de contrôle et de réglage | Ordre d’ouverture issu de la régulation de débit |
| Moyen sous le bloc | Vanne RRA 013 VP |

Dans la boucle de régulation, la mesure et la consigne de débit servent à établir l’ordre transmis à la vanne. L’actionneur utilise l’air comprimé pour réaliser cet ordre.

## Partie B — Étude du pompage des effluents du circuit RRA

L’étude enchaîne la résistance de l’axe, la géométrie levier–barre–ressort et la puissance de rotation. Repérer la pièce sur laquelle s’exerce chaque action avant de choisir sa surface, son bras de levier ou sa vitesse.

## Partie B1 — Étude du disque obturateur repère 2 de la vanne RRA 013 VP

**Rappel de cours.** Une pression uniforme sur une surface plane produit une force normale proportionnelle à l’aire. Une contrainte moyenne de cisaillement s’obtient en divisant l’effort transmis par l’aire totale qui le reprend. Le pascal vaut un newton par mètre carré. Avec des forces en newtons et des aires en millimètres carrés, la contrainte s’exprime directement en mégapascals.

### QB1.1

> [!INDICATION]
> Le disque est fermé et sa surface chargée est plane. Calculer son aire avant de multiplier par la pression.

> [!INDICATION]
> Pour obtenir une force en newtons, employer la pression en pascals et le diamètre en mètres.

#### Solution

Le disque de diamètre $d_2=0{,}198\ \mathrm{m}$ présente l’aire suivante.

$$
S_2=\frac{\pi d_2^2}{4}
$$

$$
S_2\simeq3{,}08\times10^{-2}\ \mathrm{m^2}
$$

La pression uniforme de $20\ \mathrm{bar}$ correspond à $2{,}0\times10^6\ \mathrm{Pa}$. La résultante s’exerce suivant la normale au disque, dans le sens de la poussée du fluide.

$$
F_{P/2}=pS_2
$$

$$
\boxed{F_{P/2}\simeq61{,}6\ \mathrm{kN}}
$$

### QB1.2

> [!INDICATION]
> Identifier sur le schéma les plans où l’axe serait sectionné de part et d’autre du disque. Quelle aire intervient dans chacun ?

#### Solution

Les deux plans cisaillent l’axe en deux sections circulaires de même diamètre, $d_3=25{,}4\ \mathrm{mm}$. Une section a une aire d’environ $507\ \mathrm{mm^2}$. En les additionnant, on obtient

$$
S_3=2\frac{\pi d_3^2}{4}
$$

$$
\boxed{S_3\simeq1{,}01\times10^3\ \mathrm{mm^2}}
$$

### QB1.3

> [!INDICATION]
> Relire la valeur d’effort que la question impose pour le cisaillement. Associer la force totale à l’aire totale calculée juste avant.

#### Solution

L’effort retenu est $F_{\mathrm{cisaillement}}=60\,000\ \mathrm{N}$. Il se répartit sur les deux sections. Avec la valeur non arrondie de $S_3$, on trouve

$$
\tau=\frac{F_{\mathrm{cisaillement}}}{S_3}
$$

$$
\boxed{\tau\simeq59{,}2\ \mathrm{MPa}}
$$

> [!PIEGE]
> Si l’on fait le calcul sur un seul plan, l’effort dans ce plan vaut la moitié de l’effort total dans le modèle symétrique. Employer la même répartition au numérateur et au dénominateur.

### QB1.4

> [!INDICATION]
> Partir de la ligne du repère 3 dans la nomenclature. Passer du nom de la nuance à son numéro dans le tableau de correspondance du DT4.

#### Solution

Le DT1 bis associe l’axe repère 3 à la nuance **X6 Cr 17**. Dans le DT4, elle correspond à l’inox **1.4016**, AISI 430. Dans le tableau des caractéristiques mécaniques, on lit la colonne de la limite d’élasticité conventionnelle à 0,2 %.

$$
\boxed{R_e=260\ \mathrm{MPa}}
$$

La colonne « résistance traction » correspond à une autre grandeur. Le calcul du critère à la question suivante emploie la limite d’élasticité.

### QB1.5

> [!INDICATION]
> Appliquer les deux réductions indiquées par la formule du sujet, celle liée au glissement puis le coefficient de sécurité. Comparer la valeur obtenue à la contrainte de QB1.3.

#### Solution

La limite pratique avec le coefficient de sécurité de l’énoncé est

$$
R_{\mathrm{pg}}=\frac{0{,}5R_e}{k}
$$

$$
R_{\mathrm{pg}}=65\ \mathrm{MPa}
$$

Le critère est satisfait puisque la contrainte vaut environ $59{,}2\ \mathrm{MPa}$. **L’axe résiste au cisaillement dans les conditions modélisées**, avec une marge d’environ $6\ \mathrm{MPa}$ sur la contrainte admissible.

## Partie B2 — Étude de l’actionneur du disque

Le levier 221 transforme le mouvement de la barre 206 en rotation du papillon. Le ressort ramène le piston en butée haute quand la pression de commande est nulle. La pression d’air déplace le piston vers la butée basse pour ouvrir la vanne.

### QB2.1

> [!INDICATION]
> Sur le DT5, tracer mentalement la droite d’action de la force tangentielle en B. Chercher la distance perpendiculaire entre cette droite et le pivot A.

#### Solution

Pour le moment d’une force, le bras de levier est la distance entre le pivot et la droite d’action. Le DT5 représente $\vec F_B$ perpendiculaire au segment $AB$. Le bras est donc $AB$, dont la cote de $78\ \mathrm{mm}$ se convertit en $0{,}078\ \mathrm{m}$.

$$
F_B=\frac{C_A}{AB}
$$

En utilisant le couple de norme $C_A=50\ \mathrm{N}\cdot\mathrm{m}$, on trouve

$$
\boxed{F_B\simeq641\ \mathrm{N}}
$$

### QB2.2

> [!INDICATION]
> Pour trouver la composante verticale, repérer l’angle entre la force et la verticale sur l’isolement du levier 221.

#### Solution

Sur le DT5, la force $\vec F_B$ fait un angle de $27^\circ$ avec le sens positif de l’axe $z$. La composante issue de la projection est positive.

$$
B_{221/206,z}=F_B\cos(27^\circ)
$$

$$
\boxed{\vec B_{221/206}\simeq571\ \mathrm{N}\,\vec e_z}
$$

Le ressort exerce sur la plaque un effort vers le haut. Pour les questions suivantes, l’énoncé retient pour sa norme $571\ \mathrm N$.

> [!METHODE]
> Le cosinus s’emploie avec l’angle mesuré depuis l’axe de projection. Sur un dessin, vérifier aussi le signe en regardant le sens de la flèche le long de cet axe.

### QB2.3

> [!INDICATION]
> Repérer la pièce qui tourne et le point guidé en translation. Choisir le centre du premier tracé et la direction du second.

> [!INDICATION]
> Une fois B’ placé, utiliser la longueur de la barre comme ouverture de compas. La valeur mesurée sur le DR2 doit ensuite être ramenée à l’échelle réelle.

#### Solution

Sur le DR2, B décrit un arc de cercle de centre A et de rayon $AB$. Partir du rayon $AB$, à environ $45^\circ$ au-dessus de l’horizontale à gauche de A. Tourner de $72^\circ$ vers le bas. Le nouveau rayon est à $27^\circ$ sous l’horizontale, en accord avec le DT5. Son intersection avec le cercle donne **B’**.

Le point C se déplace le long de la verticale $z$. Pour placer **C’**, tracer le cercle de centre B’ et de rayon $BC$, puis garder son intersection supérieure avec cette verticale. Le point trouvé est sous C. Les trajectoires à marquer sont l’arc $BB'$ et le segment vertical $CC'$.

La lecture sur le DR2 donne environ $15\ \mathrm{mm}$ pour $CC'$. L’échelle 1:6 signifie qu’un millimètre sur le dessin correspond à six millimètres sur la pièce.

$$
\Delta l=6\,CC'_{\mathrm{dessin}}
$$

Le calcul de l’écart entre les altitudes de $B$ et $B'$ fournit un contrôle. Dans l’approximation où la barre reste verticale, le déplacement de $C$ est égal à celui de $B$ en projection sur $z$.

$$
\Delta l\simeq AB\bigl(\sin(45^\circ)+\sin(27^\circ)\bigr)
$$

Les deux altitudes sont de part et d’autre de l’horizontale de $A$. Leurs distances à cette horizontale s’additionnent. On obtient environ $91\ \mathrm{mm}$ par le calcul, en accord avec la construction.

$$
\boxed{\Delta l\simeq90\ \mathrm{mm}}
$$

### QB2.4

> [!INDICATION]
> Isoler la raideur dans la loi du ressort fournie. Employer la course réelle, en millimètres.

#### Solution

L’énoncé associe la force de rappel retenue à la course $\Delta l$. On calcule donc

$$
k=\frac{\lVert\vec C_{\mathrm{ressort}/201}\rVert}{\Delta l}
$$

$$
\boxed{k\simeq6{,}3\ \mathrm{N}\cdot\mathrm{mm}^{-1}}
$$

Cette valeur correspond à la proportionnalité posée dans l’exercice entre $571\ \mathrm{N}$ et environ $90\ \mathrm{mm}$. Pour un ressort linéaire monté avec une précompression, une variation de longueur donne la variation de force. L’effort initial dépend de la précompression.

### QB2.5

> [!INDICATION]
> Sur la coupe, repérer le diamètre du fil puis le diamètre associé au milieu du fil. Convertir les deux longueurs à l’échelle réelle.

> [!INDICATION]
> Compter les tours qui se déforment entre les appuis. Isoler le module de cisaillement $G$ dans la formule où le diamètre du fil figure à la puissance quatre.

#### Solution

Le DT6 permet de lire un diamètre de fil d’environ $3\ \mathrm{mm}$ et un diamètre extérieur de spire d’environ $20\ \mathrm{mm}$ sur le dessin. À l’échelle 1:6, on a donc $d\simeq18\ \mathrm{mm}$ et $D_{\mathrm{ext}}\simeq120\ \mathrm{mm}$. Le diamètre $D$ traverse les centres des sections de fil opposées. On le calcule par

$$
D=D_{\mathrm{ext}}-d
$$

$$
D\simeq102\ \mathrm{mm}
$$

Le dessin montre environ 18 tours au total. Les extrémités en appui étant difficiles à distinguer, on estime le nombre de spires utiles entre 16 et 18. Le module de Coulomb, ou module de cisaillement, s’obtient par

$$
G=\frac{8knD^3}{d^4}
$$

Le rapport des unités donne des $\mathrm{N}\cdot\mathrm{mm}^{-2}$, donc des mégapascals. Avec la raideur de QB2.4 et les cotes relevées, on obtient

$$
\boxed{G\simeq(8\ \text{à}\ 9)\times10^3\ \mathrm{MPa}}
$$

Ce résultat est près de dix fois inférieur à l’ordre de grandeur d’un acier, environ $80\ \mathrm{GPa}$ : il n’est pas retenu comme module du matériau. Comme $d$ intervient à la puissance quatre, la lecture du fil est la première cote à reprendre sur le dessin. Avec $n\simeq18$ et $D\simeq102\ \mathrm{mm}$, un fil de $10$ à $11\ \mathrm{mm}$ en vraie grandeur, soit environ $1{,}7$ à $1{,}8\ \mathrm{mm}$ sur le dessin au 1:6, redonnerait l’ordre de grandeur de l’acier.

> [!METHODE]
> Mesurer l’épaisseur du fil sur plusieurs sections visibles. Une faible différence sur $d$ change sensiblement le résultat parce que le dénominateur contient $d^4$. L’ordre de grandeur usuel du module de cisaillement d’un acier est voisin de $80\ \mathrm{GPa}$. L’écart avec la valeur tirée du tracé appelle à vérifier les cotes et la compression associée aux $571\ \mathrm{N}$ avant d’identifier une propriété du matériau.

### QB2.6

> [!INDICATION]
> Suivre le repère 201 du DT6 pour identifier la pièce soumise à la pression. Sur la coupe axiale, mesurer la largeur de sa partie circulaire.

#### Solution

La plaque 201 mesure environ $62\ \mathrm{mm}$ d’un bord à l’autre sur le plan. Le diamètre réel $d_{201}$ est voisin de $0{,}37\ \mathrm m$.

$$
S_{201}=\frac{\pi d_{201}^2}{4}
$$

$$
S_{201}\simeq0{,}11\ \mathrm{m^2}
$$

L’air à $2{,}4\ \mathrm{bar}$ exerce une pression de $2{,}4\times10^5\ \mathrm{Pa}$. La résultante des actions de pression sur le disque de surface $S_{201}$ est dirigée vers le bas, ce qui entraîne le piston vers la butée d’ouverture.

$$
F_{\mathrm{air}/201}=p_{\mathrm{air}}S_{201}
$$

$$
\boxed{F_{\mathrm{air}/201}\simeq2{,}6\times10^4\ \mathrm{N}}
$$

> [!PIEGE]
> Les $20\ \mathrm{bar}$ de la partie B1 agissent sur le papillon. Dans cette question, relever le diamètre de la plaque et la pression d’air de commande.

## Partie B3 — Étude de la commande du disque

Pour une action en rotation, la puissance mécanique est le produit du couple par la vitesse angulaire. Le rendement rapporte la puissance utile en sortie à la puissance fournie en entrée.

### QB3.1

> [!INDICATION]
> Convertir en radians l’écart entre les deux positions extrêmes. Diviser par la durée limite pour trouver la vitesse moyenne de référence.

#### Solution

L’ouverture va de $0^\circ$ à $72^\circ$. La fermeture parcourt le même angle en sens inverse. Avec $\pi$ radians pour $180^\circ$, l’amplitude est de $2\pi/5\ \mathrm{rad}$. Le mouvement doit être effectué en $60\ \mathrm{s}$ au plus. À cette durée limite, la valeur absolue de la vitesse angulaire moyenne est

$$
\omega=\frac{\theta}{t}
$$

$$
\boxed{\omega\simeq2{,}09\times10^{-2}\ \mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

### QB3.2

> [!INDICATION]
> Identifier la grandeur qui joue le rôle de l’effort en rotation. L’associer à la vitesse obtenue à la question précédente.

#### Solution

Au couple minimal $C=50\ \mathrm{N}\cdot\mathrm{m}$, dans l’hypothèse de liaisons parfaites, la puissance nécessaire pour actionner le disque est

$$
P_{\mathrm{utile}}=C\omega
$$

$$
\boxed{P_{\mathrm{utile}}\simeq1{,}05\ \mathrm{W}}
$$

On peut contrôler cette valeur par le travail du couple sur l’angle de manœuvre. Le produit $C\theta$ donne environ $63\ \mathrm{J}$, à fournir en $60\ \mathrm{s}$.

### QB3.3

> [!INDICATION]
> Partir du rapport entre puissance utile et puissance fournie. Vérifier l’ordre des deux puissances pour un rendement inférieur à l’unité.

#### Solution

L’ouverture exige la même puissance mécanique au disque. Avec les pertes, une fraction $\eta=0{,}5$ de la puissance fournie arrive au disque.

$$
P_{\mathrm{fournie}}=\frac{P_{\mathrm{utile}}}{\eta}
$$

$$
\boxed{P_{\mathrm{fournie}}\simeq2{,}1\ \mathrm{W}}
$$

Avec ce rendement, l’entrée du mécanisme doit recevoir le double de la puissance utile.

## Partie C — Étude de la partie commande de la nouvelle vanne

La chaîne de mesure part d’un capteur, transmet un courant et convertit ce courant en valeur numérique pour l’automate. Le débitmètre possède une sortie courant. La sonde PT100 fournit une résistance que le RMPT70BD transforme en signal analogique.

### QC1.1

> [!INDICATION]
> Examiner ce qui arrive au courant d’une boucle série si les fils sont longs. Comparer le signal au bas de l’échelle à celui que recevrait l’entrée si la liaison était coupée.

#### Solution

- **Résistance de ligne.** Le courant est le même tout le long de la boucle. La résistance des fils augmente la tension nécessaire pour l’établir. L’émetteur maintient le courant demandé tant que sa tension disponible suffit.
- **Perturbations et distance.** Une liaison en courant offre une bonne immunité aux perturbations dans les conditions usuelles de câblage industriel et convient aux liaisons longues.
- **Zéro vivant.** La valeur minimale mesurée est représentée par $4\ \mathrm{mA}$. Un courant presque nul permet de détecter notamment une rupture de fil ou une perte d’alimentation.
- **Alimentation éventuelle par la boucle.** Un transmetteur conçu pour fonctionner en deux fils peut recevoir son alimentation et véhiculer sa mesure sur la même paire.

### QC1.2

> [!INDICATION]
> Repérer le débit maximal que la chaîne doit mesurer. Convertir dans la même unité les limites de gamme données par les constructeurs.

> [!INDICATION]
> Pour le modèle qui couvre cette plage, vérifier aussi la nature du fluide mesuré et le signal envoyé à l’automate.

#### Solution

L’installation doit mesurer jusqu’à $910\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ et fournir une mesure analogique en 4–20 mA. Le critère de débit départage les modèles des DT9 à DT12.

| Modèles | Limite supérieure annoncée |
| --- | --- |
| Promag 10D et D 400 | $4\,700\ \mathrm{dm^3}\cdot\mathrm{min}^{-1}$, soit $282\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ |
| Promag 10H, 50H et H 100 | $600\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ |
| Promag 50P | $9\,600\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ selon le diamètre |

Le **Promag 50P** est un débitmètre électromagnétique pour liquides dont la gamme permet de couvrir le débit demandé. Sa fiche indique une sortie **4–20 mA**. Le diamètre de la variante retenue doit convenir à la conduite et à la plage configurée. Le DT12 indique des variantes de classe PN 10 à PN 40 et une plage de température produit de −40 à 180 °C. La pression et la température locales ainsi que le diamètre de conduite précisent le choix de la variante.

> [!METHODE]
> Ramener d’abord les débits à la même unité. Pour les valeurs exprimées en litres par minute, diviser par mille pour obtenir des mètres cubes par minute, puis multiplier par soixante pour obtenir des mètres cubes par heure.

### QC1.3

> [!INDICATION]
> Partir de l’abscisse demandée et rejoindre la droite. Lire le courant sur l’axe vertical.

> [!INDICATION]
> Pour affiner la lecture, calculer la pente avec les deux points d’extrémité. Relever l’ordonnée à l’origine avant d’écrire l’équation de la droite.

#### Solution

Sur le graphe de la page 10, placer $Q=120\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ entre les graduations 100 et 200. Monter jusqu’à la droite et reporter horizontalement sur l’axe $I$. La lecture donne **environ $6{,}1\ \mathrm{mA}$**.

Le débit nul correspond à $4\ \mathrm{mA}$. Le débit maximal d’échelle, $910\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$, correspond à $20\ \mathrm{mA}$. Le courant suit la relation affine

$$
I=I_{\min}+(I_{\max}-I_{\min})\frac{Q-Q_{\min}}{Q_{\max}-Q_{\min}}
$$

L’augmentation relative entre les deux bornes vaut $120/910$. Elle représente la même fraction de l’étendue de courant de $16\ \mathrm{mA}$.

$$
\boxed{I(120)\simeq6{,}11\ \mathrm{mA}}
$$

> [!PIEGE]
> La droite part de $4\ \mathrm{mA}$ pour un débit physique nul. Le « débit nul » de la pompe cité dans la présentation est le nom d’un régime à $120\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$. Pour la pente, prendre $910\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$, la valeur de pleine échelle.

### QC1.4

> [!INDICATION]
> Dans le DT7, lire simultanément le nombre de voies, le type d’entrée et la résolution. Écarter une référence dès qu’un de ces trois critères manque.

#### Solution

Le **TSX AEZ 802** fournit **huit entrées**, accepte la gamme courant **4–20 mA** et numérise sur **12 bits**. Le TSX AEZ 801 convient aux signaux de tension. Le TSX AEZ 414 comporte quatre voies seulement.

Un code naturel non signé sur 12 bits offre $2^{12}$ niveaux, numérotés de 0 à 4 095. Dans la convention de calcul de DT7, le pas de numérisation sur la plage 4–20 mA vaut

$$
q_I=\frac{I_{\max}-I_{\min}}{2^{12}}
$$

$$
q_I\simeq3{,}91\ \mathrm{\mu A}
$$

Le calcul d’un code à partir d’un courant dans cette gamme prend le bas d’échelle $4\ \mathrm{mA}$ comme origine.

### QC1.5

> [!INDICATION]
> Dresser la liste des interfaces à fournir. Séparer l’alimentation de l’automate, l’alimentation du transmetteur et les entrées et sorties qui véhiculent une mesure ou une commande.

#### Solution

L’automate retenu est le **TSX 37 22 001** du DT8. Il accepte le secteur $230\ \mathrm{V}$ alternatif dans sa plage d’alimentation de 100 à 240 V. Sa sortie analogique intégrée 0–10 V remplit l’exigence de sortie. Un de ses emplacements reçoit le module d’entrée **TSX AEZ 802** choisi en QC1.4.

Le débitmètre occupe une voie 4–20 mA de cette carte. La PT100 est raccordée au RMPT70BD qui transmet la température en 4–20 mA sur une autre voie. Le RMPT70BD demande une source $24\ \mathrm{V}$ continu, à prévoir pour son alimentation sur le DR3.

### QC1.6

> [!INDICATION]
> Pour chaque famille du DT8, vérifier l’alimentation secteur, puis compter les fonctions analogiques intégrées et les emplacements libres.

#### Solution

| Variante ou famille | Conséquence pour le cahier des charges |
| --- | --- |
| TSX 37-05, 37-08, 37-10 | Leur configuration de base offre des entrées-sorties tout ou rien et un emplacement disponible. Avec le TSX AEZ 802 sur cet emplacement, une sortie analogique réclame une extension et une carte sur les modèles qui les acceptent. |
| TSX 37 21 001 | L’alimentation secteur et les emplacements conviennent. La sortie analogique demande une carte supplémentaire. |
| TSX 37 22 101 | La sortie analogique est intégrée. L’automate s’alimente en $24\ \mathrm{V}$ continu. |
| **TSX 37 22 001** | **Alimentation secteur 100–240 V, sortie 0–10 V intégrée et trois emplacements disponibles en configuration de base.** |

Le DT7 annonce 8 bits pour les voies intégrées du TSX 37 22. La carte **TSX AEZ 802** fournit les entrées 12 bits en courant requises.

### QC1.7

> [!INDICATION]
> Suivre séparément le trajet de l’énergie du secteur vers le RMPT70BD et celui de la mesure entre la sonde et le TSX.

> [!INDICATION]
> Sur une PT100 à trois fils, deux conducteurs rejoignent le même côté de la résistance. Choisir pour la sortie du transmetteur une gamme commune avec la voie de la carte utilisée.

#### Solution

**Alimentation.** Sur le DR3, placer une alimentation $230\ \mathrm{V}$ alternatif vers $24\ \mathrm{V}$ continu. Relier la phase X2 à L, le neutre X1 à N et X3 à la borne de terre de l’alimentation si celle-ci en possède une. Amener le +24 V à A1 et le retour 0 V à A2, selon le repérage usuel.

**Entrée PT100 à trois fils.** Relier les deux fils du même côté de la résistance aux deux bornes que le schéma constructeur assigne à cette extrémité en montage trois fils. Relier le fil de l’autre côté à la borne assignée à l’autre extrémité. Sur une sonde déconnectée, la paire raccordée à la même extrémité se reconnaît à sa faible résistance, formée par les deux conducteurs. Entre des fils d’extrémités opposées, la mesure comprend aussi la résistance du capteur, voisine de $100\ \Omega$ à $0\,^\circ\mathrm{C}$.

Le DR3 donne les noms RL1 à RL3 et IP1 à IP4. Les fiches DT13 et DT14 décrivent la compatibilité trois fils sans fournir le schéma de bornage. L’affectation numérotée des RL aux IP et l’éventuel pontage restent indéterminés à partir de ces pièces.

**Sortie vers le TSX.** Relier Vo à l’entrée positive en courant d’une voie libre du TSX AEZ 802 et 0V à son commun. Régler la voie pour le courant 4–20 mA. **Noircir la case 4–20 mA à droite sur le DR3.** La fiche du RMPT70BD spécifie une charge de sortie d’au plus $500\ \Omega$ pour ce réglage.

> [!METHODE]
> Le montage trois fils permet de compenser l’effet de la résistance des conducteurs, sous réserve que les résistances de ligne utilisées pour la compensation soient voisines. Repérer les deux fils reliés au même côté avant de reporter les bornes du montage.

## Bilan

- L’analyse fonctionnelle suit le flux d’eau et décrit sa transformation à deux niveaux, refroidissement dans le RRA puis réglage du débit au niveau de la vanne étudiée.
- En double cisaillement, utiliser l’effort total et la somme des aires. Ici, $59{,}2\ \mathrm{MPa}$ reste sous la limite pratique de $65\ \mathrm{MPa}$.
- Pour un renvoi de mouvement, fixer d’abord les trajectoires. Le point du levier suit un cercle et la plaque suit une verticale. Le tracé donne environ $90\ \mathrm{mm}$ de course, d’où une raideur calculée d’environ $6{,}3\ \mathrm{N}\cdot\mathrm{mm}^{-1}$.
- En rotation, convertir l’angle en radians et calculer la puissance au disque avant d’appliquer le rendement. La puissance fournie vaut ici environ $2{,}1\ \mathrm W$.
- En instrumentation, vérifier toute la chaîne, de la plage physique au signal et à la carte. Le **Promag 50P**, la carte **TSX AEZ 802** et l’automate **TSX 37 22 001** répondent aux exigences de mesure de débit et d’acquisition de l’étude.
