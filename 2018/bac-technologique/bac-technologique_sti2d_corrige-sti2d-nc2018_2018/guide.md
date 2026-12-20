# Bac technologique STI2D — Corrigé — sti2d nc2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9d84d08cb78ea2836553fd86efd00960813ba24#diff-a20a93b63dc333b88f2ba710f44f1c80e08769a0a14ab7fc27218c3842ae34d3) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux étudie le tramway de Reims. Elle dure 4 heures, avec calculatrice. Le sujet propose de consacrer environ 3 heures à la rame Citadis 302 et 1 heure au support de caténaire. Les deux parties sont indépendantes.

La première partie demande de passer du service rendu à la mesure des performances. On exploite successivement un diagramme de cas d’utilisation, un profil de puissance, une chaîne d’énergie, puis des données de capteur et de transmission. Les conversions d’unités et le calcul des rendements permettent d’avancer rapidement. Réserver du temps pour compléter les graphiques du démarrage et du bus CAN. Dans la seconde partie, la construction du triangle des forces demande une lecture soignée de l’échelle et des sens.

Lire une indication lorsque la démarche bloque, puis essayer le calcul ou le tracé avant d’ouvrir la solution.

## PARTIE 1 — Analyse du fonctionnement d’une rame de tramway Citadis 302

Le secteur desservi comprend l’ancienne ligne H, où les bus articulés ne suffisaient plus aux heures de pointe. Pour relier l’effet du tramway sur l’agglomération à ses caractéristiques, on étudie le cycle d’une rame entre deux stations, puis ses équipements de traction et de surveillance.

### Q1.1

> [!INDICATION]
> Sur le DT1, regarder de quel côté se trouvent le pilote et les voyageurs, puis relever les éléments non humains extérieurs à la rame.

> [!INDICATION]
> Suivre la flèche « include » et se demander quelle action doit faire partie de la desserte d’une station.

#### Solution

Les **passagers** et le **pilote** sont les acteurs principaux. Les **stations**, les **rails** et le **réseau électrique** sont les acteurs secondaires non humains. Le lien « include » indique que « Stopper la rame » fait partie du scénario « Autoriser le déplacement ». L’arrêt à la station est obligatoire pour permettre la montée et la descente des passagers.

> [!METHODE]
> Un acteur SysML est un élément extérieur qui interagit avec le système étudié. Un lien « include » désigne un comportement obligatoire du cas d’utilisation d’origine. Il ne fixe pas à lui seul l’ordre chronologique des actions.

### Q1.2

> [!INDICATION]
> À la lecture des coupures de presse, repérer ce qui concerne l’air et le bruit, les déplacements et l’espace public, puis les activités liées aux travaux et à la circulation.

#### Solution

| Axe | Apports du tramway |
| --- | --- |
| Environnemental | En remplaçant des bus diesel, la traction électrique évite les gaz d’échappement liés à ces trajets dans les rues desservies. Le dossier souligne aussi la réduction du bruit et les plantations d’arbres, de fleurs et de gazon. |
| Social | L’offre de transport facilite les déplacements. Le réaménagement de l’espace public améliore les cheminements piétons, notamment grâce à des trottoirs élargis. |
| Économique | Le chantier génère de l’activité pour les entreprises de travaux publics. Le réaménagement des circulations peut réduire les encombrements et renforcer l’attractivité des quartiers desservis. |

### Q1.3

> [!INDICATION]
> Sur le DT4, repérer les deux extrémités du palier de vitesse. Sur le graphique du dessous, quelle surface donne l’énergie absorbée pendant ce même intervalle ?

> [!INDICATION]
> Calculer cette surface avec la puissance en kilowatts et le temps en secondes, puis convertir les kilojoules obtenus.

#### Solution

Sur le DT4, le palier de vitesse va de $14$ à $94\ \mathrm{s}$. Sa durée vaut $80\ \mathrm{s}$. L’énergie électrique absorbée à puissance constante est le produit de la puissance par la durée.

$$E_{\text{palier}}=P_{\text{palier}}\,\Delta t$$

$$E_{\text{palier}}=214\times80\ \mathrm{kJ}$$

$$E_{\text{palier}}=17\,120\ \mathrm{kJ}$$

Un kilowattheure vaut $3\,600\ \mathrm{kJ}$, d’où **environ 4,76 kWh**.

> [!METHODE]
> Sur un graphe puissance–temps, un palier donne une aire rectangulaire. Le joule correspond à un watt pendant une seconde. Le kilowattheure correspond à un kilowatt pendant 3 600 secondes. On convertit donc les kilojoules en kilowattheures en divisant par 3 600.

### Q1.4

> [!INDICATION]
> Établir un bilan sur les trois phases du trajet et regarder le signe de l’énergie de freinage dans l’énoncé. Utiliser une unité commune avant de faire la somme.

#### Solution

L’énergie de freinage est récupérée. Elle est comptée négativement dans l’énergie nette fournie à la rame sur le trajet type.

$$E_{\text{trajet}}=E_{\text{DEM}}+E_{\text{palier}}+E_{\text{FREIN}}$$

$$E_{\text{trajet}}=(5\,495+17\,120-1\,650)\ \mathrm{kJ}$$

$$E_{\text{trajet}}=20\,965\ \mathrm{kJ}$$

$$\boxed{E_{\text{trajet}}\approx5{,}82\ \mathrm{kWh}}$$

> [!PIEGE]
> Garder les valeurs en kilojoules pendant la somme, car les valeurs en kilowattheures de l’énoncé sont déjà approchées. L’arrêt de 15 s à la station est distinct des phases du DT4. Aucune puissance d’arrêt n’est donnée pour ajouter un terme au bilan représenté.

### Q1.5

> [!INDICATION]
> Relever le facteur français dans le tableau et choisir l’unité d’énergie qui simplifiera les unités du produit.

#### Solution

Dans le tableau de l’énoncé, le facteur associé à l’électricité produite en France en 2013 est $f_{\mathrm{CO_2}}=0{,}069\ \mathrm{kg\,CO_2e/kWh}$. Pour le trajet type d’une rame, les émissions liées à la production de l’électricité valent

$$m_{\mathrm{CO_2e}}=f_{\mathrm{CO_2}}\,E_{\text{trajet}}$$

$$\boxed{m_{\mathrm{CO_2e}}\approx0{,}40\ \mathrm{kg\,CO_2e}}$$

### Q1.6

> [!INDICATION]
> Placer mentalement la valeur de la rame sur l’axe horizontal de l’histogramme. Lire la fin de chaque barre et classer les modes dans l’unité commune.

#### Solution

En grammes de $\mathrm{CO_2}$ par kilomètre et par passager, le graphique donne environ **30 pour le métro**, **100 pour le bus**, **140 pour la voiture moyenne** et **315 pour le 4×4 de luxe**. Avec **53 g par kilomètre et par passager**, le tramway émet moins que le bus qu’il remplace et que les deux véhicules particuliers représentés. Le métro a le plus faible niveau d’émissions dans cette comparaison. À Reims, le coût des travaux et les vestiges archéologiques du sous-sol compliqueraient son implantation.

> [!METHODE]
> Le résultat de Q1.5 concerne l’énergie consommée par une rame sur le trajet type. La comparaison de Q1.6 utilise un autre indicateur, déjà rapporté à un passager et à un kilomètre. Cette normalisation tient compte des conditions de service et de fréquentation retenues dans le sujet.

### Q1.7

> [!INDICATION]
> Partir du réseau et suivre les liaisons du DR1 jusqu’aux roues. Utiliser les symboles du DT6 pour déterminer les formes d’énergie de part et d’autre du redresseur et des onduleurs.

> [!INDICATION]
> Repérer le composant qui convertit l’énergie électrique en rotation. Décrire ensuite une branche jusqu’aux roues et vérifier que les autres lui sont analogues.

#### Solution

| Liaison du DR1 | Forme de l’énergie |
| --- | --- |
| Réseau ERDF → transformateur HTB → transformateur HTA → redresseur | Électrique alternative à chaque liaison |
| Redresseur → ligne aérienne → onduleurs 1 et 2 | Électrique continue |
| Onduleur 1 → moteurs 1 et 2 | Électrique alternative |
| Onduleur 2 → moteurs 3 et 4 | Électrique alternative |
| Chaque moteur → son réducteur → son essieu → les roues | Mécanique à chaque liaison |

> [!METHODE]
> Un transformateur change le niveau de tension en alternatif. Le DT5 indique deux étages, de 63 à 20 kV puis de 20 kV à 590 V. Le redresseur transforme ensuite l’alternatif en continu. À bord, chaque onduleur convertit le continu de la ligne en alternatif pour ses deux moteurs.

### Q1.8

> [!INDICATION]
> Fixer le coefficient d’adhérence à la valeur défavorable. Projeter cette abscisse sur chacune des trois courbes du DR2.

> [!INDICATION]
> Comparer les ordonnées ainsi lues à la limite d’effort demandée au démarrage.

#### Solution

Sur le DR2, tracer la verticale d’abscisse $0{,}3$. À cette abscisse, l’intersection avec la courbe à quatre moteurs donne une force maximale d’environ **100 kN**. Les courbes à deux et à un moteur atteignent respectivement environ $50$ et $25\ \mathrm{kN}$. Le besoin au démarrage correspond à l’ordonnée $80\ \mathrm{kN}$. **Seule la configuration à quatre moteurs dépasse ce seuil** dans le cas d’adhérence défavorable retenu.

> [!PIEGE]
> Les courbes d’adhérence donnent une force maximale transmissible au rail avec la configuration considérée. L’horizontale à 80 kN représente le besoin. L’écart entre la courbe retenue et cette horizontale correspond à la marge disponible dans le cas examiné.

### Q1.9

> [!INDICATION]
> À vitesse constante sur ce trajet, quelle force la traction doit-elle compenser ? En déduire la puissance mécanique totale aux roues après conversion de la vitesse en mètres par seconde.

> [!INDICATION]
> Raisonner sur une branche parmi les quatre et remonter du côté roues au côté moteur en tenant compte du réducteur.

#### Solution

À vitesse constante, la force de traction compense la résistance $F=14{,}2\ \mathrm{kN}$. La puissance aux roues vaut $Fv$. Avec quatre moteurs qui se partagent l’effort et un rendement $\eta_R$ pour chaque réducteur, la puissance mécanique fournie par un moteur vaut

$$P_m=\frac{Fv}{4\eta_R}$$

$$P_m=\frac{14\,200\,(38/3{,}6)}{4\times0{,}85}\ \mathrm{W}$$

$$\boxed{P_m\approx44{,}1\ \mathrm{kW}}$$

> [!METHODE]
> La puissance d’une force alignée sur la vitesse est le produit de leurs intensités. Le réducteur ne fournit aux roues qu’une fraction de la puissance qu’il reçoit. Pour remonter de la roue au moteur, diviser par le rendement. Conserver la vitesse sous la forme $38/3{,}6$ jusqu’à la dernière opération.

### Q1.10

> [!INDICATION]
> Pour délimiter le système au seul moteur, prendre la puissance obtenue en Q1.9 à l’arbre et la puissance électrique donnée à l’entrée.

#### Solution

Le rendement du moteur rapporte la puissance mécanique fournie à la puissance électrique absorbée.

$$\eta_M=\frac{P_m}{P_{\text{élec}}}$$

$$\eta_M\approx\frac{44{,}1}{47{,}4}$$

$$\boxed{\eta_M\approx0{,}93}$$

### Q1.11

> [!INDICATION]
> Écrire le rendement du moteur et celui du réducteur à partir de leurs puissances d’entrée et de sortie. Quelle puissance est commune aux deux rapports ?

#### Solution

Les rendements du moteur et du réducteur se multiplient.

$$\eta_g=\eta_M\eta_R$$

$$\eta_g\approx0{,}93\times0{,}85$$

$$\boxed{\eta_g\approx0{,}79}$$

> [!METHODE]
> Dans une chaîne en série, la puissance intermédiaire sort du premier composant et entre dans le second. Elle se simplifie lorsqu’on multiplie les deux rapports. Le résultat rapporte directement la puissance finale à la puissance électrique initiale.

### Q1.12

> [!INDICATION]
> Comparer les deux rendements et identifier les frontières de chaque chaîne sur les schémas. Donner un sens physique à l’écart observé.

#### Solution

Le schéma donne **35 %** pour la chaîne du bus, du gazole fourni à la station-service jusqu’aux roues, contre environ **79 %** pour l’ensemble moteur–réducteur du tramway. Au point de fonctionnement étudié, la chaîne représentée pour le tramway convertit donc en puissance mécanique utile une part plus importante de la puissance qu’elle reçoit. L’écart tient surtout au moteur à combustion interne du bus, dont une grande part de l’énergie du gazole est perdue en chaleur. Les frontières ne sont toutefois pas identiques. La chaîne du tramway part de l’électricité absorbée par le moteur et ne compte pas les pertes des transformateurs, du redresseur et des onduleurs, que le sujet ne chiffre pas.

### Q1.13

> [!INDICATION]
> Lire les deux températures extrêmes du tableau du DT7. Le quantum indiqué au milieu du tableau répond à une autre question.

#### Solution

D’après le DT7, le capteur LM92 couvre la plage **de −55 °C à +130 °C**.

### Q1.14

> [!INDICATION]
> Dans le tableau du DT7, observer le bit le plus à gauche pour plusieurs valeurs strictement positives.

#### Solution

Les exemples de températures positives du DT7 ont leur bit de signe à zéro. Pour une température positive, **$D_{15}=0$**.

### Q1.15

> [!INDICATION]
> À l’aide des légendes du registre, sélectionner les bits de température et lire le signe avant de convertir le nombre.

> [!INDICATION]
> Former trois paquets de quatre bits pour passer par l’hexadécimal. Appliquer ensuite le quantum à la valeur décimale obtenue.

#### Solution

On écarte les bits d’état $D_2$ à $D_0$. Le bit de signe est nul et les douze bits de valeur donnent `0011 1010 1100`, soit `03AC` en hexadécimal. La valeur décimale s’obtient à partir des chiffres hexadécimaux A et C, qui valent respectivement 10 et 12.

$$N=3\times16^2+10\times16+12$$

$$N=940$$

Avec un quantum $q=0{,}0625\ ^\circ\mathrm{C}$, la température lue est

$$\theta=Nq$$

$$\boxed{\theta=58{,}75\ ^\circ\mathrm{C}}$$

> [!PIEGE]
> La valeur numérique doit être lue dans le champ température. Si l’on inclut les bits d’état dans la conversion du mot, le poids des bits est décalé et la résolution de $0{,}0625\ ^\circ\mathrm C$ ne s’applique plus au nombre obtenu.

### Q1.16

> [!INDICATION]
> Dans le premier tracé du DR3, placer un palier par case avec la convention de signe donnée par le sujet.

> [!INDICATION]
> Repérer les frontières entre bits différents. C’est là que l’on trace les fronts verticaux.

#### Solution

Sur le chronogramme du DR3, chaque niveau est maintenu sur une période $T$. Les fronts se placent aux frontières des créneaux dont les bits diffèrent.

| Rang du bit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| Niveau | $+V$ | $+V$ | $-V$ | $+V$ | $-V$ | $-V$ | $-V$ | $+V$ | $-V$ | $+V$ |

### Q1.17

> [!INDICATION]
> Convertir la durée d’un bit en secondes, puis chercher combien de créneaux de cette durée tiennent dans une seconde.

#### Solution

Un bit est transmis pendant une durée $T=2\ \mathrm{\mu s}$.

$$D=\frac{1}{T}$$

$$D=\frac{1}{2\times10^{-6}}\ \mathrm{bit\,s^{-1}}$$

$$\boxed{D=500\ \mathrm{kbit\,s^{-1}}}$$

> [!METHODE]
> Le débit obtenu compte tous les bits transmis sur la ligne. Un bit d’insertion, lorsqu’il est nécessaire, occupe lui aussi une période $T$. Le débit de données utiles dépend donc aussi de la composition de la trame.

### Q1.18

> [!INDICATION]
> Lire les paliers du signal d’origine de gauche à droite. Mettre à part les cases où seul le quadrillage est visible.

> [!INDICATION]
> Compter les bits consécutifs de même niveau dans le flux émis. Au cinquième, insérer le niveau contraire et reprendre le comptage à partir de ce niveau.

#### Solution

Le signal du DR3 représente `101111111000000111101`. Un **0** est inséré après le bit d’origine **7**, à l’issue des cinq `1` des rangs 3 à 7. Un **1** est inséré après le bit d’origine **14**, à l’issue des cinq `0` des rangs 10 à 14. Les crochets repèrent les bits ajoutés dans la trame transmise.

```text
1011111 [0] 1100000 [1] 0111101
```

La trame obtenue comporte **23 bits**. Le signal d’origine est tracé jusqu’au rang 21 sur le DR3.

> [!METHODE]
> Pour contrôler le résultat, supprimer les bits marqués par les crochets et comparer la suite restante au tracé de départ. Sur la trame effectivement émise, les insertions occupent les rangs 8 et 16. Les rangs 7 et 14 utilisés pour les localiser se rapportent à la trame avant insertion.

### Q1.19

> [!INDICATION]
> Suivre l’information du moteur jusqu’à la supervision. Pour chaque liaison, préciser son rôle et l’intérêt des transitions pour le récepteur.

#### Solution

Le LM92 mesure la température du moteur dans la plage spécifiée et transmet la mesure par I²C à la carte de contrôle. Le bus CAN différentiel l’achemine ensuite vers la supervision embarquée. Le *bit-stuffing* introduit des transitions qui facilitent la synchronisation du récepteur et dont le contrôle permet de repérer des violations de la règle de codage. L’ensemble permet de **suivre la température et de signaler les défauts** au conducteur et à la maintenance.

> [!PIEGE]
> La règle d’insertion aide à la synchronisation et au contrôle de forme de la trame. Le respect de cette règle, à lui seul, ne prouve pas l’exactitude de la mesure ni la détection de toutes les erreurs de transmission.

### Q1.20

> [!INDICATION]
> Reprendre les conclusions des études sur la desserte, l’énergie et les émissions, la traction, puis la surveillance. Pour chacune, citer un résultat ou un choix technique qui appuie le bilan.

#### Solution

Le Citadis 302 renforce l’offre de transport collectif sur des axes où les bus étaient saturés. Sa traction électrique, associée à la récupération au freinage, limite l’énergie électrique nette prélevée à environ **5,82 kWh** sur le trajet type. Avec le mix français retenu dans le sujet, son bilan d’émissions d’usage par passager-kilomètre est plus favorable que celui du bus. Sur les lignes remplacées, il évite les gaz d’échappement des bus diesel, classés cancérogènes par le CIRC (DT2), et il est silencieux (DT3). Il répond donc aussi à l’objectif de santé posé en introduction de la partie 1. Les **quatre moteurs** satisfont le besoin d’effort au démarrage avec l’adhérence étudiée. À $38\ \mathrm{km\,h^{-1}}$, la chaîne moteur–réducteur a un **rendement d’environ 79 %**. La mesure de température et sa transmission permettent la surveillance en exploitation.

## PARTIE 2 — Ligne de contact pour l’alimentation en énergie

Le rétreint maintient le bras qui porte la caténaire. En statique, on commence par isoler le solide étudié. Un solide au repos a une résultante extérieure et un moment extérieur total nuls. Une liaison pivot parfaite peut transmettre une force. Dans le plan de l’étude, elle laisse libre la rotation et ne transmet donc aucun couple autour de son axe.

### Q2.1

> [!INDICATION]
> Sur le DT8, choisir la ligne « tramway » et lire la distance entre deux supports. Utiliser la masse par mètre pour calculer la masse de la portée, puis son poids.

#### Solution

Le DT8 donne une masse linéique $\mu=1{,}52\ \mathrm{kg\,m^{-1}}$ et une portée $L=25\ \mathrm m$. La masse de la caténaire entre deux supports vaut

$$m=\mu L$$

$$m=38\ \mathrm{kg}$$

Son poids a pour intensité

$$P=mg$$

$$P=38\times9{,}81\ \mathrm N$$

$$\boxed{P\approx373\ \mathrm N}$$

### Q2.2

> [!INDICATION]
> Dans le repère du DT9, vérifier l’orientation de la verticale avant de signer la force. Quel est le bras de levier de cette force autour de son point d’application ?

#### Solution

Dans le DT9, l’action de la caténaire est modélisée par une force appliquée en $D$. Elle est verticale et descendante, donc sa seule composante non nulle est $-373\ \mathrm N$ sur l’axe $y$ orienté vers le haut. Son moment en $D$ est nul puisque sa droite d’action passe par $D$. Dans la base du DT9, le torseur s’écrit avec la résultante à gauche et le moment à droite.

$$\left\{\mathcal T_{\text{caténaire}\to 1}\right\}_D=\begin{pmatrix}0&0\\-373&0\\0&0\end{pmatrix}$$

> [!METHODE]
> Les composantes de la résultante décrivent la force. Les composantes du moment dépendent du point où l’on réduit le torseur. Une même force verticale a un moment nul sur sa droite d’action et peut avoir un moment non nul en un autre point, par exemple en B.

### Q2.3

> [!INDICATION]
> Isoler uniquement le rétreint et faire l’inventaire de ses actions extérieures.

> [!INDICATION]
> Pour déterminer la droite d’action de la force en C, prendre les moments au point A. L’une des deux actions disparaît de l’équation.

#### Solution

Le rétreint (2), de poids négligé, subit seulement les deux actions des pivots en $A$ et en $C$. L’équilibre des forces impose des résultantes de même intensité et de sens opposés. À l’équilibre, le moment en $A$ de la force appliquée en $C$ est nul puisque la force en $A$ a elle-même un moment nul en ce point. La droite d’action de la force en $C$ passe donc par $A$. **Les deux forces sont portées par la droite $(AC)$.**

> [!METHODE]
> Pour un solide à deux forces en équilibre, la somme des forces donne leurs sens opposés. L’équilibre des moments relie leurs points d’application par une même droite d’action. Les deux conditions sont nécessaires.

### Q2.4

> [!INDICATION]
> Le DR4 donne en G une action équivalente pour l’ensemble bras–caténaire. Reporter sur le croquis les droites d’action du poids et de la force en C. En déduire le support de la réaction en B par concours.

> [!INDICATION]
> Construire le triangle des forces depuis l’origine du tracé, à l’échelle du DR4. Partir du vecteur poids et utiliser des parallèles aux deux supports déterminés sur le croquis.

#### Solution

Sur le DR4, le poids équivalent du bras et de la caténaire est de $1\,230\ \mathrm N$ en $G$. Sa verticale coupe la droite $(AC)$ en $I$. Le bras est en équilibre sous trois forces non parallèles, donc leurs droites d’action sont concourantes en $I$. La réaction en $B$ est ainsi portée par $(BI)$.

À l’échelle de $200\ \mathrm N$ par centimètre, tracer le poids vertical vers le bas sur $6{,}15\ \mathrm{cm}$. Depuis sa pointe, tracer la réaction en $B$ selon $(BI)$ vers le haut et la droite, puis fermer le triangle par l’action en $C$ parallèle à $(AC)$ vers le haut et la gauche. Les longueurs lues sont $8{,}9\ \mathrm{cm}$ pour la réaction en $B$ et $9{,}4\ \mathrm{cm}$ pour l’action en $C$.

$$\boxed{\lVert\vec B_{0\to1}\rVert\approx1\,780\ \mathrm N}$$

$$\boxed{\lVert\vec C_{2\to1}\rVert\approx1\,880\ \mathrm N}$$

> [!METHODE]
> Le croquis d’isolement sert à déterminer les supports des actions. Dans le triangle des forces, on translate les vecteurs et on les place bout à bout pour représenter leur somme nulle. Garder les deux dessins distincts. Le poids à utiliser pour le triangle vaut 1 230 N selon le DR4.

### Q2.5

> [!INDICATION]
> Le vecteur construit en C agit sur le bras. Pour isoler le rétreint, inverser ce vecteur par action et réaction, puis observer si les forces à ses extrémités tendent à l’étirer ou à le raccourcir.

#### Solution

Le rétreint tire le bras vers $A$ au point $C$. Par action et réaction, le bras tire le rétreint en $C$ dans le sens de $A$ vers $C$. L’action en $A$ est opposée. Les forces tendent donc à écarter les deux extrémités du rétreint dans son axe. **Il est sollicité en traction simple.**

### Q2.6

> [!INDICATION]
> Sur la carte de simulation du DT9, relever la borne haute de l’échelle colorée. Convertir les newtons par mètre carré en mégapascals.

#### Solution

Le maximum de l’échelle des contraintes équivalentes du DT9 vaut environ $26{,}26\times10^6\ \mathrm{N\,m^{-2}}$. Puisqu’un mégapascal correspond à un million de pascals, on lit

$$\boxed{\sigma_{\max}\approx26{,}26\ \mathrm{MPa}}$$

> [!PIEGE]
> La simulation tient compte de la géométrie du rétreint et représente une contrainte locale. Un calcul d’effort divisé par une section donnerait une contrainte moyenne en traction et ne fournirait pas la lecture du maximum demandé.

### Q2.7

> [!INDICATION]
> Exprimer la limite élastique et la contrainte maximale dans la même unité. Former le rapport qui indique combien de fois la limite élastique dépasse la contrainte de service.

#### Solution

La limite élastique donnée au DT9 vaut $R_e\approx203{,}94\ \mathrm{MPa}$. Le coefficient de sécurité est le rapport entre cette limite et la contrainte maximale calculée par la simulation.

$$s=\frac{R_e}{\sigma_{\max}}$$

$$s\approx\frac{203{,}94}{26{,}26}$$

$$\boxed{s\approx7{,}77}$$

### Q2.8

> [!INDICATION]
> Interpréter la valeur du rapport par rapport à l’unité et préciser le cas de chargement auquel s’applique la conclusion.

#### Solution

La contrainte maximale est environ 7,8 fois plus faible que la limite élastique. **Le rétreint dispose donc d’une marge importante vis-à-vis de la plastification dans le cas de charge étudié.** Cette marge contribue à la sécurité des usagers passant sous le support et au maintien de la caténaire en position.

> [!METHODE]
> Conclure en nommant le critère vérifié, ici la marge à la limite élastique sous le chargement étudié. Le nombre obtenu ne renseigne pas, à lui seul, sur les autres modes possibles de dégradation du support.

## Bilan

- **Énergie et émissions.** Lire le temps sur la courbe de vitesse, calculer l’aire sous la courbe de puissance, puis tenir compte du signe de la puissance au freinage. Dans la comparaison des modes de transport, vérifier à quelle distance et à combien de passagers se rapporte l’indicateur.
- **Traction.** Repérer les conversions sur le schéma, tester le besoin d’effort dans le cas défavorable, puis suivre les puissances d’une branche jusqu’aux roues. S’entraîner à retrouver la puissance d’entrée à partir du rendement.
- **Information.** Regrouper les bits du mot selon leur fonction avant de lire une température. Refaire les chronogrammes en associant un niveau à chaque bit émis et en comptant les bits insérés.
- **Statique et résistance.** Distinguer l’isolement à deux forces du rétreint et l’isolement à trois forces du bras. Utiliser le concours des supports puis fermer le triangle des forces. Comparer ensuite la contrainte maximale simulée à la limite élastique dans les mêmes unités.
