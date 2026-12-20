# BTS STI — sous e51 notice de calculs sujet 2 — u51 2015 corrige 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f3ee0a2bb1ab7e230a2ef8374bb525614e29d7b#diff-a969fc0a4f30aef99f830753172ca44199b56b3010136e7384359757047b19fc) |

## Présentation du sujet

Cette épreuve de notice de calculs du BTS Aménagement Finition (E51, session 2015) dure deux heures et autorise la calculatrice. Elle porte sur un caisson en MDF destiné à recevoir des bidons d'huile et suspendu à une cloison sur montants métalliques Stil M48.

Les 15 questions suivent le chemin des actions mécaniques. On calcule d'abord les poids, puis l'effort de traction sur chaque cheville. On isole ensuite le montant le plus sollicité pour trouver ses réactions d'appui et tracer les diagrammes. Le moment maximal sert à vérifier la contrainte de flexion. Enfin, une déformée fournie permet de contrôler la flèche.

Les Q1 à Q3, Q9, Q12 et Q14 sont des calculs directs. La statique et le tracé sur le DR1 demandent davantage de temps. L'énoncé conseille 50 minutes pour cette étude mécanique. Prévoir de terminer le tableau du DR2 avant de passer à la contrainte, qui se calcule avec l'inertie donnée à la Q11.

## 1 — Étude de la charge du caisson

Le poids d'un corps homogène s'obtient en passant du volume à la masse grâce à la masse volumique, puis de la masse à la force grâce à $g$. Les questions demandent de présenter les forces en décanewtons.

### Q1

> [!INDICATION]
> Repérer le volume de MDF et chercher dans le DT2 la masse volumique correspondant à l'épaisseur des panneaux.

#### Solution

Le DT1.A donne directement le volume de matière du caisson, $0{,}12\,\mathrm{m^3}$, et l'épaisseur des panneaux, $30\,\mathrm{mm}$. Cette épaisseur appartient à la colonne de $22$ à $30\,\mathrm{mm}$ du DT2, où la masse volumique moyenne vaut $710\,\mathrm{kg/m^3}$.

$$m_{\mathrm{MDF}}=\rho_{\mathrm{MDF}}V_{\mathrm{MDF}}$$

$$m_{\mathrm{MDF}}=85{,}2\,\mathrm{kg}$$

Le poids se calcule avec la valeur de $g$ demandée par le sujet.

$$P_p=m_{\mathrm{MDF}}g$$

$$P_p=852\,\mathrm N$$

$$\boxed{P_p=85{,}2\,\mathrm{daN}}$$

> [!PIEGE]
> Le produit hauteur × largeur × profondeur donnerait le volume de l'enveloppe du caisson, espace de rangement compris. Le volume de MDF est fourni séparément.

### Q2

> [!INDICATION]
> Convertir la capacité d'un bidon dans l'unité compatible avec la masse volumique, puis tenir compte du nombre de bidons.

#### Solution

Un litre vaut $10^{-3}\,\mathrm{m^3}$. Les 24 bidons contiennent ensemble 120 litres. L'hypothèse du sujet permet de retenir seulement l'huile.

$$V_{\mathrm{huile}}=24\times 5\times 10^{-3}\,\mathrm{m^3}$$

$$m_{\mathrm{huile}}=\rho_{\mathrm{huile}}V_{\mathrm{huile}}$$

$$m_{\mathrm{huile}}=920\times 0{,}120\,\mathrm{kg}$$

La masse d'huile obtenue est de $110{,}4\,\mathrm{kg}$. Le poids correspondant vaut

$$P_e=m_{\mathrm{huile}}g$$

$$P_e=1\,104\,\mathrm N$$

$$\boxed{P_e=110{,}4\,\mathrm{daN}}$$

> [!METHODE]
> Avec la convention de l'épreuve, $g$ vaut $10\,\mathrm{m/s^2}$. Le nombre de kilogrammes et celui de décanewtons coïncident alors numériquement. Indiquer l'unité à chaque étape permet de distinguer les deux grandeurs.

### Q3

> [!INDICATION]
> Établir le sens des deux forces de pesanteur avant de calculer la norme de leur résultante.

#### Solution

Le poids du caisson vide et celui de l'huile agissent tous deux verticalement vers le bas. On additionne leurs normes dans la même unité.

$$P_t=P_p+P_e$$

$$P_t=(85{,}2+110{,}4)\,\mathrm{daN}$$

$$\boxed{P_t=195{,}6\,\mathrm{daN}}$$

Cette valeur correspond à $1\,956\,\mathrm N$. Le croquis de la Q4 porte une autre valeur, $1\,920\,\mathrm N$, que la statique de cette question utilise.

## 2 — Choix des fixations du caisson

Le centre de gravité est décalé par rapport à la cloison. Le poids tend donc à faire tourner le caisson autour de son pied. Les fixations supérieures s'opposent à cette rotation en exerçant une traction horizontale vers la cloison.

### Q4

> [!INDICATION]
> Isoler le caisson et choisir un point de calcul des moments qui élimine deux composantes inconnues.

> [!INDICATION]
> Pour la traction horizontale, utiliser le bras de levier vertical. Le schéma en coupe représente l'action combinée des deux fixations symétriques.

#### Solution

Le contact inférieur en $O$ exerce une réaction horizontale. Les fixations exercent une action horizontale vers la cloison et une composante verticale vers le haut. Le poids est appliqué en $G$. La réaction en $O$ et la composante verticale supérieure ont un moment nul autour de $O$, car leurs lignes d'action passent par ce point.

Le poids a un bras de levier horizontal de $0{,}20\,\mathrm m$. Les fixations ont un bras de levier vertical de $0{,}70\,\mathrm m$. En choisissant le sens trigonométrique positif, le poids donne un moment négatif et la traction un moment positif. Les deux attaches, placées symétriquement, reprennent chacune une force horizontale de norme $F_x$.

$$2F_x\times 0{,}70-P_t\times 0{,}20=0$$

$$F_x=\frac{P_t\times 0{,}20}{2\times 0{,}70}$$

Le croquis de l'énoncé porte $P_t=1\,920\,\mathrm N$. L'effort total vaut donc $548{,}57\,\mathrm N$ et l'effort d'arrachement par fixation vaut

$$\boxed{F_x\approx 27{,}43\,\mathrm{daN}}$$

Si l'on reprend le poids de $1\,956\,\mathrm N$ calculé à la Q3, la même relation donne $27{,}94\,\mathrm{daN}$ par fixation. À partir de la Q6, le sujet impose $27{,}9\,\mathrm{daN}$ au montant étudié. Le dossier corrigé écrit $557{,}7\,\mathrm N$ pour l'effort total : ce nombre ne correspond ni à $1\,920\,\mathrm N$ ni à $1\,956\,\mathrm N$, mais il redonne $27{,}9\,\mathrm{daN}$ par fixation.

> [!METHODE]
> Le bras de levier est la distance perpendiculaire entre le point où l'on calcule le moment et la ligne d'action de la force. Cette distance explique pourquoi la composante verticale des fixations disparaît de l'équation choisie.

### Q5

> [!INDICATION]
> Chercher la traction axiale sur le support d'essai et lire l'intitulé de la valeur avant de la comparer à l'effort d'une fixation.

#### Solution

La fiche DT3.A décrit une cheville métallique HM à expansion pour support creux. Le tableau DT3.B associe au type HM 4 une valeur de $35\,\mathrm{daN}$ en traction axiale sur une plaque de carton-plâtre BA13. Cette valeur dépasse l'effort d'une fixation, que l'on prenne le poids du croquis ($27{,}43\,\mathrm{daN}$) ou celui de la Q3 ($27{,}94\,\mathrm{daN}$). **On retient donc le type HM 4 pour le choix demandé par l'épreuve.**

Les $35\,\mathrm{daN}$ correspondent à une moyenne à la rupture dans les conditions de l'essai. La marge n'est donc que de $35/27{,}9\approx 1{,}25$, sans coefficient de sécurité. Pour dimensionner une pose, la comparaison se fait avec une charge admissible pour le support utilisé, et une cheville de 65 daN (HM 5, HM 6 ou HM 8, marge d'environ $2{,}3$) serait plus prudente. La référence de longueur se détermine à partir de la plage de serrage compatible avec l'épaisseur traversée : pour une plaque BA13 de 13 mm, la HM 4×46 (plage 5 à 18 mm) convient.

## 3 — Vérification de la résistance d’un montant

Les actions du caisson sur le montant sont opposées aux actions du montant sur le caisson. On travaille dans le plan des efforts transversaux. Un appui simple idéal fournit une réaction selon sa normale et un pivot plan fournit deux composantes de réaction. Les moments de liaison sont nuls dans ce modèle.

### Q6

> [!INDICATION]
> Isoler le montant. Repérer les deux contacts avec le caisson et identifier quelles composantes chaque liaison peut transmettre.

> [!INDICATION]
> Partir de l'appui inférieur et reporter les cotes du DR1 corrigé. Pour les sens de $Q$ et $F$, appliquer le principe des actions réciproques au croquis du caisson.

#### Solution

Sur le montant, la fixation haute tire vers le caisson et le contact bas pousse vers la cloison. Les deux forces transversales ont la même norme, fixée par l'hypothèse de cette partie.

$$F=27{,}9\,\mathrm{daN}$$

$$Q=27{,}9\,\mathrm{daN}$$

On oriente le sens transversal positif vers le caisson. Comme sur le DR1 corrigé, on compte $s$ à partir de l'extrémité basse. Le DT4 place $A$ en haut et $B$ en bas, lettres inverses de celles du DR1 : l'appui simple est donc en haut ($s=2{,}50\,\mathrm m$, lettre $A$ du DT4) et le pivot en bas ($s=0$, lettre $B$ du DT4). Les positions physiques se repèrent grâce aux cotes : le contact bas est à $1{,}00\,\mathrm m$ de l'extrémité basse, la fixation haute à $1{,}70\,\mathrm m$.

| Action à dessiner | $s$ (m) | Direction et sens initial |
|---|---:|---|
| Réaction du pivot, en bas ($s=0$) | $0$ | Une flèche transversale supposée positive et une flèche parallèle au montant |
| Effort de contact $Q$ | $1{,}00$ | Une flèche transversale vers la cloison |
| Effort d'arrachement $F$ | $1{,}70$ | Une flèche transversale vers le caisson |
| Réaction de l'appui simple, en haut ($s=2{,}50$) | $2{,}50$ | Une flèche transversale supposée positive, sans flèche axiale |

On note $R_A$ (en bas) et $R_B$ (en haut) les composantes transversales, et $R_{A,\parallel}$ la composante axiale du pivot. Le sens supposé des inconnues fixe la convention. Leur signe après résolution donnera le sens réel. Dans le modèle, on néglige la transmission des efforts verticaux du caisson au montant.

### Q7

> [!INDICATION]
> Projeter le bilan sur les deux directions. Prendre ensuite le moment autour de l'appui qui élimine une réaction inconnue.

#### Solution

L'appui simple ne fournit qu'une composante transversale, et aucune force donnée n'agit suivant l'axe longitudinal du montant. La projection axiale donne donc

$$R_{A,\parallel}=0$$

La résultante transversale est nulle. Avec $Q$ et $F$ désignant des normes, elle donne

$$R_A-Q+F+R_B=0$$

Dans le repère du DR1 corrigé, les bras de levier en $A$ sont $1{,}00\,\mathrm m$ pour $Q$, $1{,}70\,\mathrm m$ pour $F$ et $2{,}50\,\mathrm m$ pour $R_B$.

$$Q\times 1{,}00-F\times 1{,}70-R_B\times 2{,}50=0$$

$$R_B=\frac{27{,}9\times 1{,}00-27{,}9\times 1{,}70}{2{,}50}\,\mathrm{daN}$$

$$\boxed{R_B=-7{,}812\,\mathrm{daN}}$$

Comme $Q$ et $F$ se compensent dans la résultante transversale, celle-ci impose deux réactions opposées.

$$\boxed{R_A=+7{,}812\,\mathrm{daN}}$$

La réaction de l'appui inférieur est vers le caisson et celle de l'appui supérieur vers la cloison. Dans les lettres du DT4, cela donne une réaction positive en $B$ et négative en $A$.

> [!METHODE]
> Deux forces opposées de même norme peuvent se compenser dans la somme des forces tout en produisant un couple. Ici, leur séparation de $0{,}70\,\mathrm m$ explique la présence de réactions transversales aux deux appuis.

### Q8

> [!INDICATION]
> Faire une coupe dans chacun des trois intervalles où aucune force ponctuelle ne s'applique. Additionner algébriquement les forces précédant chaque coupe selon la convention choisie.

> [!INDICATION]
> Partir d'un moment nul à l'appui. La variation de $M$ sur un intervalle est le produit de sa longueur par la valeur de $V$ sur cet intervalle.

#### Solution

On construit le diagramme avec $V$ égal à la somme algébrique des forces transversales précédant la section de coupe. Les forces ponctuelles donnent des sauts de $V$. En franchissant $Q$, la somme diminue de $27{,}9\,\mathrm{daN}$. En franchissant $F$, elle augmente de la même quantité.

| Intervalle de $s$ (m) | Forces comptées | $V$ (daN) |
|---|---|---:|
| $0<s<1{,}00$ | $R_A$ | $+7{,}812$ |
| $1{,}00<s<1{,}70$ | $R_A-Q$ | $-20{,}088$ |
| $1{,}70<s<2{,}50$ | $R_A-Q+F$ | $+7{,}812$ |

Sur le DR1, tracer les paliers et leurs sauts aux positions des actions. À l'extérieur du montant, l'effort tranchant est nul. Le saut final en $B$ confirme l'équilibre de la somme des forces.

Dans la convention choisie, la pente de $M$ vaut $V$. Les appuis ne transmettent pas de couple et les charges intermédiaires sont ponctuelles, donc $M$ est continu et affine par morceaux.

$$M(1{,}00)=7{,}812\times 1{,}00\,\mathrm{daN\,m}$$

$$M(1{,}70)=(7{,}812-20{,}088\times 0{,}70)\,\mathrm{daN\,m}$$

| $s$ (m) | $M$ ($\mathrm{daN\,m}$) |
|---:|---:|
| $0$ | $0$ |
| $1{,}00$ | $+7{,}812$ |
| $1{,}70$ | $-6{,}2496$ |
| $2{,}50$ | $0$ |

Le dernier segment remonte de $6{,}2496\,\mathrm{daN\,m}$ jusqu'à zéro. Relier les quatre points par des droites. Les valeurs maximales en module sont **$20{,}088\,\mathrm{daN}$ pour $V$ et $7{,}812\,\mathrm{daN\,m}$ pour $M$**, car les valeurs extrêmes de chaque segment du moment se trouvent à ses extrémités.

> [!PIEGE]
> Une force ponctuelle fait sauter le diagramme de $V$ et change la pente du diagramme de $M$. La présence d'un saut de $M$ supposerait un couple ponctuel.

### Q9

> [!INDICATION]
> Comparer les deux valeurs extrêmes en module et traduire une majoration de 35 % par le coefficient multiplicateur correspondant.

#### Solution

Le maximum du module de $M$ vaut $7{,}812\,\mathrm{daN\,m}$. Il est atteint au niveau de $Q$. Le dimensionnement garde cette valeur telle quelle et y ajoute $35\,\%$.

$$M_{f,\max}=(1+0{,}35)\,\max_s|M(s)|$$

$$\boxed{M_{f,\max}=10{,}5462\,\mathrm{daN\,m}}$$

Conserver cette précision dans le calcul de contrainte évite un nouvel arrondi intermédiaire.

## 4 — Vérification d’un montant à la contrainte de flexion

Le moment fléchissant met une face du montant en traction et l'autre en compression. La contrainte dépend de la distance à l'axe neutre et du moment quadratique de la section autour de cet axe. On traite successivement la géométrie de la section, la contrainte extrême et la comparaison à la valeur admissible.

### Q10

> [!INDICATION]
> Repérer l'axe de symétrie et décomposer la section en une âme, deux ailes et deux retours. Pour la coordonnée qui reste à calculer, pondérer chaque centre par l'aire de son rectangle.

> [!INDICATION]
> Pour le moment quadratique, calculer la contribution de chaque rectangle autour de son propre axe parallèle à $Z$, puis transporter cette contribution à l'axe $GZ$.

#### Solution

Sur le DR2, $Y$ est vertical et $Z$ part de l'âme vers l'ouverture. Les deux ailes et les deux retours sont disposés symétriquement de part et d'autre de $OZ$, et l'âme est centrée sur cet axe. Les moments statiques des parties supérieures et inférieures se compensent pour le calcul de $Y_G$.

$$\boxed{Y_G=0}$$

L'épaisseur du profilé indiquée au DT5 est de $0{,}59\,\mathrm{mm}$. Pour le barycentre, on utilise les aires du DR2 et l'approximation par rectangles. Le milieu de l'âme est à une demi-épaisseur du bord extérieur. Le milieu des ailes est à mi-largeur et le milieu des retours est à une demi-épaisseur du bord de l'ouverture. La largeur totale de référence vaut $36\,\mathrm{mm}$.

| Élément | Nombre | Aire unitaire ($\mathrm{mm^2}$) | Coordonnée $Z_i$ (mm) |
|---|---:|---:|---:|
| Âme | $1$ | $26{,}74$ | $0{,}295$ |
| Aile | $2$ | $21{,}24$ | $18$ |
| Retour | $2$ | $3{,}54$ | $35{,}705$ |

$$Z_G=\frac{\sum_i S_iZ_i}{\sum_i S_i}$$

$$Z_G=\frac{26{,}74\times 0{,}295+2\times 21{,}24\times 18+2\times 3{,}54\times 35{,}705}{76{,}30}\,\mathrm{mm}$$

$$\boxed{Z_G\approx 13{,}44\,\mathrm{mm}}$$

L'axe $GZ$ coïncide avec l'axe de symétrie. Si un rectangle a pour dimensions $b_i$ suivant $Z$ et $h_i$ suivant $Y$, son moment quadratique autour de l'axe horizontal passant par son centre vaut

$$I_{iz}=\frac{b_i h_i^3}{12}$$

Par exemple, l'âme est modélisée sur la hauteur libre entre les ailes, $46{,}5-2\times 0{,}59$ en millimètres. Son axe horizontal propre coïncide avec $GZ$. Pour l'aile, c'est l'épaisseur qui intervient au cube dans le moment propre. La plus grande part de sa contribution provient de l'éloignement de l'axe neutre. On ajoute ce terme avec le théorème de Huygens.

$$I_{Gz}=\sum_i\left(I_{iz}+S_i d_i^2\right)$$

La distance $d_i$ est mesurée suivant $Y$. Voici le calcul à partir des lignes arrondies du DR2.

| Élément | $I_{iz}$ ($\mathrm{mm^4}$) | $d_i$ (mm) | $S_i$ ($\mathrm{mm^2}$) | $S_i d_i^2$ ($\mathrm{mm^4}$) |
|---|---:|---:|---:|---:|
| Retour supérieur | $10{,}62$ | $20{,}5$ | $3{,}54$ | $1\,487{,}7$ |
| Aile supérieure | $0{,}616$ | $22{,}955$ | $21{,}24$ | $11\,192$ |
| Âme | $4\,576{,}4$ | $0$ | $26{,}74$ | $0$ |
| Aile inférieure | $0{,}616$ | $22{,}955$ | $21{,}24$ | $11\,192$ |
| Retour inférieur | $10{,}62$ | $20{,}5$ | $3{,}54$ | $1\,487{,}7$ |
| Totaux recalculés | $4\,598{,}872$ | | $76{,}30$ | $25\,359{,}4$ |

$$I_{Gz}=(4\,598{,}872+25\,359{,}4)\,\mathrm{mm^4}$$

$$\boxed{I_{Gz}\approx 29\,958\,\mathrm{mm^4}}$$

Le tableau permet de retrouver un ordre de grandeur de $3{,}00\times 10^4\,\mathrm{mm^4}$. Pour la Q11, on emploie la valeur $29\,920\,\mathrm{mm^4}$ du dossier corrigé (voir la remarque de la Q11).

> [!PIEGE]
> Le décalage pour Huygens se mesure perpendiculairement à l'axe d'inertie étudié. La coordonnée $Z_i$ sert au calcul du barycentre suivant $Z$. Le décalage $d_i$ pour $I_{Gz}$ vient des coordonnées suivant $Y$.

### Q11

> [!INDICATION]
> Calculer la distance à la fibre extrême. Choisir les unités du moment de manière à obtenir une contrainte en $\mathrm{N/mm^2}$ avec le moment quadratique imposé.

#### Solution

En flexion, la contrainte normale varie linéairement avec la distance signée à l'axe neutre. Comme $OZ$ est à mi-hauteur, les deux fibres extrêmes sont à la même distance $\nu$ de l'axe neutre.

$$\nu=\frac{46{,}5}{2}\,\mathrm{mm}$$

$$\nu=23{,}25\,\mathrm{mm}$$

Le décanewton apporte un facteur $10$ et le mètre un facteur $1\,000$ lors de la conversion en newtons et millimètres.

$$M_{f,\max}=10{,}5462\times 10^4\,\mathrm{N\,mm}$$

Avec $I_{Gz}=29\,920\,\mathrm{mm^4}$ du dossier corrigé, la valeur absolue maximale de la contrainte vaut

$$|\sigma_{\max}|=\frac{M_{f,\max}\nu}{I_{Gz}}$$

$$|\sigma_{\max}|=\frac{105\,462\times 23{,}25}{29\,920}\,\mathrm{N/mm^2}$$

$$\boxed{|\sigma_{\max}|\approx 82{,}0\,\mathrm{MPa}}$$

Le quotient donne environ $81{,}95\,\mathrm{N/mm^2}$. Un $\mathrm{N/mm^2}$ vaut un MPa. Les deux fibres extrêmes subissent des contraintes de même module et de signes opposés.

Le dossier corrigé imprime $83{,}6\,\mathrm{MPa}$, que ces données ne reproduisent pas. L'énoncé donne $I_{Gz}=25\,520\,\mathrm{mm^4}$ : avec cette valeur, $|\sigma_{\max}|\approx 96{,}1\,\mathrm{MPa}$, et la conclusion de la Q12 ne change pas.

### Q12

> [!INDICATION]
> Comparer le module de la contrainte extrême à la limite donnée pour l'acier S235 dans le cadre de l'exercice.

#### Solution

La contrainte admissible retenue par l'énoncé est $235\,\mathrm{MPa}$. La valeur calculée à partir du moment majoré vérifie

$$\boxed{81{,}95\,\mathrm{MPa}<235\,\mathrm{MPa}}$$

Elle représente environ $35\,\%$ de la limite retenue. **Le montant est vérifié en résistance à la flexion.** Le contrôle de la déformée porte ensuite sur une autre grandeur, le déplacement transversal maximal.

## 5 — Vérification de la déformée du montant

Le DT6 de l'énoncé donne le déplacement transversal par rapport à la géométrie initiale. Le critère de service compare la plus grande valeur absolue de ce déplacement à une fraction de la portée entre appuis.

### Q13

> [!INDICATION]
> Suivre l'axe non déformé, puis chercher où la courbe s'en écarte le plus. Relever le repère de cette section et la valeur du déplacement.

#### Solution

La ligne de référence du DT6 représente le montant avant déformation. La courbe de déplacement rejoint cette ligne aux deux appuis, qui bloquent la translation transversale. Entre les appuis, la courbe présente deux lobes opposés. Le lobe inférieur a la plus grande amplitude.

$$\boxed{|v|_{\max}=6{,}37\,\mathrm{mm}}$$

Le repère $0{,}848\,\mathrm m$ se situe au niveau de ce maximum, en partant de l'appui inférieur. Cette position résulte du déplacement de l'ensemble du montant sous les charges et les réactions. Le moment de flexion sert à déterminer la courbure, tandis que la flèche se lit sur l'écart à l'axe initial.

### Q14

> [!INDICATION]
> Calculer la limite avec la distance entre appuis, exprimée dans la même unité que la flèche fournie.

#### Solution

La portée du montant vaut $2{,}50\,\mathrm m$, soit $2\,500\,\mathrm{mm}$. On applique le critère de service donné dans la question.

$$v_{\mathrm{adm}}=\frac{L}{300}$$

$$v_{\mathrm{adm}}=\frac{2\,500}{300}\,\mathrm{mm}$$

$$v_{\mathrm{adm}}\approx 8{,}33\,\mathrm{mm}$$

La flèche lue vaut $6{,}37\,\mathrm{mm}$. La marge disponible est d'environ $1{,}96\,\mathrm{mm}$.

$$\boxed{6{,}37\,\mathrm{mm}<8{,}33\,\mathrm{mm}}$$

**Le montant vérifie le critère de flèche.**

### Q15

> [!INDICATION]
> À matériau, charge et longueur inchangés, identifier la propriété de la section qui permet d'augmenter la rigidité du montant.

#### Solution

La rigidité en flexion est le produit du module d'Young $E$ du matériau et du moment quadratique $I_{Gz}$ de la section. Une section plus rigide fléchit moins sous le même chargement. **On peut doubler le montant et solidariser les deux profils** pour qu'ils reprennent ensemble la charge. On peut aussi utiliser un profilé de plus forte inertie dans le plan de flexion étudié.

Réduire l'entraxe des montants peut diminuer la flèche du montant étudié si le système de fixation ou une traverse répartit effectivement le chargement sur davantage de montants.

## Bilan

- Pour les charges, convertir les volumes avant d'appliquer la masse volumique et distinguer la masse du poids.
- Pour une fixation excentrée, choisir le centre des moments de manière à éliminer les inconnues inutiles. Comparer la traction par cheville à une donnée pertinente pour le support.
- Pour une poutre portant des forces ponctuelles, faire le bilan des réactions, calculer les paliers de $V$ et relier les valeurs de $M$ en vérifiant l'annulation du moment aux deux appuis.
- Pour une section composée, trouver le barycentre puis transporter les moments quadratiques autour du bon axe. Garder les unités $\mathrm{N}$ et $\mathrm{mm}$ dans le calcul de la contrainte.
- Les deux vérifications donnent ici environ $82{,}0\,\mathrm{MPa}$ en flexion et $6{,}37\,\mathrm{mm}$ de flèche. Chacune se compare à sa propre limite.
