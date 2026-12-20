# BTS Audiovisuel — e3 bts mav metiers de limage — image 2017 corrige 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b90abcdad972cf3c1338b1a4f9d0f6022cc9ee3d#diff-5be4cec1179fada6d37f878237fab44fef780f20e5868e536d96d89e553981be) |

## Présentation du sujet

L’épreuve U3 étudie la captation d’un journal télévisé en 1080/50i sur un plateau comportant vingt écrans répartis sur trois murs. L’épreuve a un coefficient de 4 et dure six heures. Le sujet conseille trois heures par partie et demande de rendre les deux parties sur des copies séparées. La technologie traite du mur d’images, du cadrage, de l’éclairage et des réglages des caméras. La physique approfondit la colorimétrie, la photométrie, l’optique, le bilan de puissance et la commande DMX. La numérotation recommence à la seconde partie.

## Première partie – Technologie des équipements et supports

## 1. Optimisation de l’affichage sur mur d’écran

### Q1.1

#### Solution

La résolution linéaire horizontale $r$ est le quotient du nombre $n_x$ de colonnes par la largeur active $l_x$.

$$r=\frac{n_x}{l_x}$$

$$\boxed{r\simeq 1{,}59\ \mathrm{px/mm}}$$

On utilise les 1 920 colonnes sur 1 209,6 mm. Les 1 080 lignes sur 680,4 mm donnent le même résultat verticalement.

### Q1.2

#### Solution

L’annexe 1a indique **2,25 mm en haut et à gauche** et **1,25 mm en bas et à droite**.

### Q1.3

#### Solution

Deux écrans accolés présentent une distance $e$ de 3,50 mm entre les zones actives. Elle est égale à la somme des deux bords en contact, de 2,25 mm et de 1,25 mm, dans les deux directions.

$$n_{\mathrm{joint}}=r\,e$$

$$n_{\mathrm{joint}}\simeq 5{,}56\ \mathrm{px}$$

Le calcul donne **environ 5,6 pixels par jonction**, soit **6 pixels** pour un réglage au pixel entier, horizontalement et verticalement.

## 2. Intégration du mur d’image dans le dispositif de captation

## 2.1. Filmage d’écrans en multi-caméra

### Q2.1.1

#### Solution

L’émission apparente d’une dalle LCD dépend de la direction d’observation. Lorsque l’axe de la caméra s’écarte sensiblement de la normale, **la luminance apparente peut diminuer**. Le contraste et les couleurs peuvent également varier en fonction de l’angle.

### Q2.1.2

#### Solution

L’angle de vision annoncé de 178° couvre **89° de chaque côté de la normale**, horizontalement comme verticalement. L’incidence maximale de **50°** demeure dans cette plage et les dalles conviennent sur ce critère. Un essai sur mire avec les différents axes permet de mesurer la variation réelle de luminance.

### Q2.1.3

#### Solution

La ligne « Panel Surface Treatment » annonce un **traitement antireflet diffusant** (« Anti-glare treatment », indice de voile *Haze* de 44 %). Il réduit le caractère spéculaire des reflets.

### Q2.1.4

#### Solution

**Un polariseur sur les objectifs est déconseillé ici.** La lumière utile en sortie du LCD est déjà polarisée. Tourner le filtre pour atténuer un reflet peut donc assombrir fortement l’image du mur. Le réglage devrait préserver la transmission de l’écran, ce qui limite la possibilité de supprimer le reflet.

## 2.2. Paramétrages colorimétriques des écrans

### Q2.2.1

#### Solution

Il faut relever **« Colour Temperature »**, le réglage de la température de couleur du blanc dans le menu image (annexe 1b).

### Q2.2.2

#### Solution

Le menu propose **3 200 K**, valeur nominale des sources tungstène-halogène de studio. En adoptant ce préréglage pour les écrans et la balance des caméras, on accorde le blanc affiché au blanc des objets éclairés.

### Q2.2.3

#### Solution

- **Côté écrans**, un filtre orangé CTO ramène le blanc D65, voisin de 6 500 K, vers 3 200 K. Il atténue le flux et sa pose sur les dalles est délicate. Une surface de filtre brillante peut créer des reflets supplémentaires.
- **Côté éclairage**, un CTB devant les projecteurs tungstène rapproche leur lumière de D65. Une perte d’environ deux diaphragmes divise l’éclairement utile par quatre. Il faut alors environ quatre fois le flux avant filtrage pour retrouver le niveau demandé, à géométrie identique.

Dans chaque cas, la balance caméra se fait pour le blanc commun obtenu.

## 2.3. Prise en compte des écrans de diffusion dans le dimensionnement de l’éclairage du plateau

### Q2.3.1

#### Solution

La caractéristique « Brightness » de l’annexe 1a est la **luminance nominale du blanc, $700\ \mathrm{cd/m^2}$**, utile pour régler l’exposition du mur.

### Q2.3.2

#### Solution

En 1080/50i la caméra donne l’exposition de référence à **$f/11$ sous 2 000 lx**. Avec une durée de pose $T$ de $1/50\ \mathrm{s}$, la relation de l’énoncé fournit

$$S_{\mathrm{ISO}}=\frac{245N^2}{E\,T}$$

$$S_{\mathrm{ISO}}=\frac{245\times 11^2}{2\,000\times(1/50)}$$

**La sensibilité à renseigner est d’environ 740 ISO** (741 à l’unité près).

### Q2.3.3

#### Solution

À sensibilité et durée constantes, avec $E_{11}$ l’éclairement à $f/11$,

$$E(N)=E_{11}\left(\frac{N}{11}\right)^2$$

$$E(5{,}6)\simeq 518\ \mathrm{lx}$$

$$E(11)=2\,000\ \mathrm{lx}$$

La plage nominale est **d’environ 500 à 2 000 lx**. L’arrondi à 500 lx correspond à l’écart usuel de deux diaphragmes entre $f/5{,}6$ et $f/11$.

## 3. Choix et réglage des objectifs de prise de vue

## 3.1. Choix d’objectifs adaptés à la captation

### Q3.1.1

#### Solution

La Sony HDC-2500 utilise **trois CCD de type 2/3 de pouce** (annexe 4a). Ce format correspond ici à une diagonale d’environ 11 mm, avec un champ image utile de **9,6 mm × 5,4 mm**. Ces dimensions interviennent dans le calcul du champ couvert par l’objectif.

### Q3.1.2

#### Solution

Sur le plan caméra (annexe 3), on joint la caméra 2 aux deux bords extrêmes du décor. Une visée suit l’horizontale du plan. Pour l’autre, le triangle rectangle de visée présente les cotes de 2,0 m le long de cette horizontale et de 4,6 m perpendiculairement.

$$\alpha=\arctan\!\left(\frac{4{,}6}{2{,}0}\right)$$

$$\boxed{\alpha\simeq 66{,}5^\circ}$$

### Q3.1.3

#### Solution

En comparant le champ horizontal donné aux focales minimales par les annexes 5 et 6 au seuil de 66,5°, **seuls le Canon HJ17ex6,2B IRSE S/IASE S et le Fujinon HA18×5,5 BERM/BERD** conviennent. Ils atteignent respectivement environ 75,5° et 82°10′. Les deux autres zooms documentés, le Canon HJ40×10B et le Fujinon HA18×7,6, atteignent respectivement 51,3° et 64°30′.

### Q3.1.4

#### Solution

Dans le modèle de prise de vue à grande distance, la taille de l’image $h'$ du champ vertical $h$ vérifie $h'/h\simeq f'/D$. La focale nécessaire est maximale à $D=8\ \mathrm{m}$.

$$f'_{\max}\simeq D\frac{h'}{h}$$

$$f'_{\max}\simeq 8\,000\frac{5{,}4}{500}\ \mathrm{mm}$$

**Il faut pouvoir atteindre environ 86 mm**. L’approximation donne 86,4 mm et la conjugaison exacte de la lentille mince donne 85,5 mm.

### Q3.1.5

#### Solution

Les deux zooms retenus pour le plan d’ensemble dépassent 86 mm en longue focale. Le Canon va de 6,2 à 106 mm, le Fujinon de 5,5 à 100 mm. Le rapport le plus faible est **17×**, d’où le choix du **Canon HJ17ex6,2B IRSE S / IASE S**.

### Q3.1.6

#### Solution

À 85 mm, le Canon est dans la zone de perte d’ouverture en fin de zoom, au-delà de 65,8 mm. Les deux valeurs constructeur, $f/1{,}8$ à 65,8 mm et $f/2{,}9$ à 106 mm, correspondent à un diamètre de pupille d’entrée quasi constant. On l’estime à partir de la focale maximale.

$$d_{\max}\simeq\frac{106}{2{,}9}\ \mathrm{mm}$$

$$N_{\min}(85\ \mathrm{mm})\simeq\frac{85\ \mathrm{mm}}{d_{\max}}$$

**La limite estimée est $f/2{,}33$**, soit environ $f/2{,}3$. Sur une bague par demi-crans, choisir le demi-cran entre $f/2$ et $f/2{,}8$ (environ $f/2{,}4$) maintient l’ouverture jusqu’à 85 mm.

## 3.2. Détermination du réglage d’ouverture pour répondre à la demande artistique

### Q3.2.1

#### Solution

La mise au point s’effectue sur le présentateur à $D=5\ \mathrm{m}$. Le mur de cinq écrans est 2 m derrière lui. La limite arrière de netteté recherchée se trouve à $D_2=7\ \mathrm{m}$.

$$\boxed{\frac{D_2}{D}=1{,}4}$$

### Q3.2.2

#### Solution

Sur l’abaque de l’annexe 8, l’ordonnée 1,4 de la courbe $D_2/D$ mène à une abscisse $h/D$ de l’ordre de **3,5 à 3,6**. En multipliant par $D=5\ \mathrm{m}$, on obtient **une hyperfocale voisine de 18 m**.

### Q3.2.3

#### Solution

Pour une focale de 34 mm et une hyperfocale d’environ 18 m, l’abaque de l’annexe 7 donne **$f/8$ au demi-diaphragme le plus proche**. La lecture est approchée. Le seuil théorique est voisin de 8,3 : avec $c = 0{,}008$ mm (critère imprimé sur l’annexe 7) et $h \simeq 17{,}5$ m, $N \simeq f'^2/(c\,h) = 34^2/(0{,}008 \times 17\,500) \simeq 8{,}3$. Pour imposer une borne stricte, on peut donc fermer au demi-cran suivant, voisin de $f/9{,}5$.

## 3.3. Choix du niveau de lumière à produire sur le plateau

### Q3.3.1

#### Solution

Les écrans autorisent $5{,}6\leq N\leq 11$ et la consigne de cette section impose $N\geq 8$. La plage utilisable va **de $f/8$ à $f/11$**. On choisit **$f/8$**, l’ouverture effective la plus grande dans cette plage, pour réduire l’éclairement demandé et la consommation associée.

### Q3.3.2

#### Solution

En conservant le gain et le temps de pose du réglage de référence,

$$E_8=E_{11}\left(\frac{8}{11}\right)^2$$

$$E_8\simeq 1{,}06\times10^3\ \mathrm{lx}$$

Le niveau nominal demandé est **d’environ 1 000 lx** sur le présentateur et le décor, soit environ la moitié des 2 000 lx de référence à $f/11$.

## 4. Étude et réglage du dispositif d’éclairage

## 4.1. Technologie et utilisation des projecteurs

### Q4.1.1

#### Solution

| Critère | Fresnel LED | Panneau rayonnant |
|---|---|---|
| Faisceau et transitions | Cône à section circulaire, champ délimité avec un bord adouci | Champ très large (115° à mi-intensité), niveau décroissant progressivement hors axe |
| Réglages optiques | Ouverture de faisceau de 15° à 50° par focalisation | Diffusion modifiable par accessoire, sans focalisation de type Fresnel |
| Ombres | Ombres marquées d’une source de petite taille apparente | Ombres douces d’une source étendue d’environ 1,29 m × 0,30 m |

### Q4.1.2

#### Solution

**Le Fresnel fixe la direction et le niveau de la lumière principale** et donne le modelé par ses ombres. **Le panneau assure un remplissage diffus plus faible**. Il relève les zones d’ombre, réduit le contraste et préserve la direction lumineuse dominante.

## 4.2. Choix d’un modèle de projecteur

### Q4.2.1

#### Solution

Pour un champ de largeur $w$ dans un plan perpendiculaire à l’axe et à la distance $d$, le calcul donne l’angle total $\alpha$.

$$\alpha=2\arctan\!\left(\frac{w}{2d}\right)$$

Avec $w=2\ \mathrm{m}$ et $d=4\ \mathrm{m}$, on règle **un angle d’environ 28°**.

### Q4.2.2

#### Solution

À angle de faisceau fixé, on utilise la loi en inverse du carré de la distance pour comparer l’exigence à la fiche donnée à 5 m.

$$E_{5,\min}=E_{4,\min}\left(\frac{4}{5}\right)^2$$

$$E_{5,\min}=640\ \mathrm{lx}$$

À 30° et 5 m, le L5-T donne 448 lx, le L7-T 768 lx et le L10-T 1 840 lx. Le L7-T atteint ainsi 1 200 lx à 4 m. **On retient l’Arri L7-T**, qui franchit le seuil avec une puissance nominale de 160 W, contre 400 W pour le L10-T.

### Q4.2.3

#### Solution

À 3 200 K, avec diffuseur standard, le SPC 120 fournit 488 lx à 5 m à pleine puissance (annexe 11a). Le variateur permet seulement de réduire ce niveau. Pour obtenir 500 lx,

$$d_{\max}=5\ \mathrm{m}\sqrt{\frac{488}{500}}$$

$$\boxed{d_{\max}\simeq 4{,}94\ \mathrm{m}}$$

On retient **environ 5 m** : à 5 m, le diffuseur standard donne 488 lx, soit 2,4 % de moins que 500 lx, écart acceptable pour « environ 500 lx ».

## 4.3. Câblage et contrôle à distance des projecteurs

### Q4.3.1

#### Solution

Les panneaux P1 à P3 sont prévus pour une alimentation **48 V continu**. Il faut leurs **blocs d’alimentation secteur 230 V alternatif vers 48 V continu**, dimensionnés pour la puissance requise.

### Q4.3.2

#### Solution

On relie la sortie de la console à l’entrée du premier projecteur, puis chaque sortie DMX à l’entrée du suivant. La liaison **DMX512 utilise un câble de données pour RS-485 et des connecteurs XLR à cinq broches**. Une terminaison en bout de ligne évite les réflexions du signal.

### Q4.3.3

#### Solution

Pour le mode à huit bits par paramètre du L7-TT, la correspondance de l’annexe 10 donne **153 sur le canal 2** de F1 et de F2 pour obtenir **3 200 K**.

### Q4.3.4

#### Solution

L’effet de réchauffement de F3 correspond à ajouter 64 mireds à la température inverse de référence. Le mired vaut $10^{-6}\ \mathrm{K^{-1}}$.

$$\frac{10^6}{T}=\frac{10^6}{3\,200}+64$$

$$\boxed{T\simeq 2\,656\ \mathrm{K}}$$

### Q4.3.5

#### Solution

La plage de commande du L7-TT est de 2 600 à 3 600 K. La fraction $u$ de sa course s’obtient par interpolation.

$$u=\frac{2\,656-2\,600}{3\,600-2\,600}$$

$$u\simeq 0{,}056$$

$$C=\operatorname{arrondi}(255\,u)$$

On programme **14 sur le canal 2 de F3**.

### Q4.3.6

#### Solution

Pour P2 et P3 en mode 16 GEL, les plages de l’annexe 11b conduisent aux choix suivants.

| Canal | Fonction | Valeur ou plage valide |
|---|---|---:|
| 2 | Température de base de 3 200 K | 0 à 128 |
| 4 | Nuancier LEE | 129 à 255 |
| 5 | Catégorie « Color Correction » | 0 à 50 |
| 6 | LEE 203, quart de CTB | 8 ou 9 |

Par exemple, **0, 129, 0 et 8**, dans cet ordre, réalisent le réglage demandé.

## 5. Réglage des caméras

### Q5.1

#### Solution

Placer le filtre de correction colorimétrique **CC sur B – 3 200 K** pour l’éclairage retenu et le filtre neutre **ND sur 1 – CLEAR** pour conserver la sensibilité de référence.

### Q5.2

#### Solution

Le réglage **KNEE** comprime les hautes lumières avant l’écrêtage sans changer le diaphragme. **K SLOPE** fixe la pente de cette compression, donc le contraste des hautes lumières encore enregistrables.

### Q5.3

#### Solution

Activer **SKIN DETAIL** puis **Zoom Link**. Ajuster **TELE** pour atténuer les détails fins des visages en plan serré et régler **WIDE** pour conserver leur netteté en plan large.

### Q5.4

#### Solution

Dans **SATURATION**, activer **LOW KEY SAT** et régler son niveau sur une valeur positive. Le paramètre **RANGE** détermine le domaine de luminance visé. Le réglage renforce ainsi la saturation des zones sombres.

## Deuxième partie – Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Réglage colorimétrique des écrans

### Q1.1.1

#### Solution

**D65** désigne un illuminant normalisé de la CIE de la famille des lumières du jour. Le nombre indique une **température de couleur corrélée d’environ 6 500 K** (environ 6 504 K).

### Q1.1.2

#### Solution

Le signal $E_Y$ est une somme pondérée de commandes comprises entre 0 et 1. Les coefficients, tous positifs, totalisent 1. Le blanc de luminance maximale s’obtient donc avec **les trois commandes au maximum**.

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

### Q1.1.3

#### Solution

En remplaçant les trois commandes par 1 dans les relations de l’énoncé, le dénominateur $D$ vaut 3,0395, le numérateur de $x$ vaut 0,9504 et celui de $y$ vaut 1,0000.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1{,}0000}{3{,}0395}$$

On retrouve **$x\simeq 0{,}3127$ et $y\simeq 0{,}3290$**.

### Q1.1.4

#### Solution

Reporter les cinq points suivants sur le diagramme du document-réponse 1 en prenant $x$ en abscisse et $y$ en ordonnée.

| Point | $x$ | $y$ |
|---|---:|---:|
| Rouge R | 0,640 | 0,330 |
| Vert G | 0,300 | 0,600 |
| Bleu B | 0,150 | 0,060 |
| Blanc D65 | 0,3127 | 0,3290 |
| Blanc M, à 3 200 K | 0,425 | 0,400 |

En joignant R, G et B, on obtient le triangle des mélanges accessibles. **D65 et M sont à l’intérieur**. M est en haut à droite de D65 sur le diagramme.

### Q1.1.5

#### Solution

Le déplacement de D65 vers M exige **de renforcer la commande du rouge par rapport à celles du vert et du bleu**. La diminution relative du bleu est la plus forte. Une variation commune des trois commandes conserverait la chromaticité.

### Q1.1.6

#### Solution

Le rouge est la primaire à favoriser relativement et sa commande est déjà maximale pour D65. On conserve donc **$E_R=1$**, tandis que **$E_G$ et $E_B$ diminuent**. On obtient ainsi le blanc visé en conservant la luminance maximale compatible avec la limite sur les commandes.

## 1.2. Calcul du niveau d’éclairement

### Q1.2.1

#### Solution

La luminance nominale de l’écran pour le blanc D65 est **$L_1=700\ \mathrm{cd/m^2}$**. Comme $E_{Y1}$ vaut 1 et que $L_1=k_L E_{Y1}$,

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

### Q1.2.2

#### Solution

Avec les commandes de rouge, vert et bleu respectivement égales à 1, 0,51 et 0,19,

$$E_{Y3}=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$E_{Y3}=0{,}59107$$

$$L_3=k_L\,E_{Y3}$$

$$L_3\simeq 414\ \mathrm{cd/m^2}$$

$$\frac{L_1-L_3}{L_1}\simeq 0{,}409$$

Le blanc à 3 200 K conserve **59 % de la luminance** du blanc nominal, soit **une perte d’environ 41 %**.

### Q1.2.3

#### Solution

Pour une feuille lambertienne, l’exitance vaut $\pi L_3$. Elle est aussi égale au produit de l’éclairement incident par le facteur de réflexion $\rho_W=0{,}9$.

$$E_3=\frac{\pi L_3}{\rho_W}$$

$$\boxed{E_3\simeq 1{,}45\times 10^3\ \mathrm{lx}}$$

## 1.3. Emplacement des projecteurs d’éclairage

### Q1.3.1

#### Solution

Sur la coupe du document-réponse 2, placer $C'$ symétrique de $C$ derrière le plan du mur. Il est à 7 m du mur et à 1,60 m du sol. Tracer les droites issues de $C'$ passant par le bord bas du mur à 0,40 m et par le bord haut à 2,50 m. Les prolonger du côté du plateau. Les parties de ces droites entre le plateau et le mur sont les rayons incidents limites. Les rayons réfléchis relient chacun des deux bords à $C$.

Hachurer, côté plateau, la région entre les deux prolongements. **P est au-dessus du rayon incident supérieur. Le projecteur est invisible par réflexion dans le mur.**

### Q1.3.2

#### Solution

Le rayon supérieur s’élève, côté plateau, d’une hauteur de $2{,}50-1{,}60$ mètres pour 7 m horizontaux. À la distance $x$ du mur, sa hauteur $z_{\mathrm{sup}}$ vaut

$$z_{\mathrm{sup}}(x)=2{,}50\ \mathrm{m}+\frac{0{,}90}{7}\,x$$

Le projecteur se trouve à $x_P=5{,}30\ \mathrm{m}$ du mur et à 4,00 m du sol. À son aplomb, la limite supérieure est à

$$z_{\mathrm{sup}}(x_P)\simeq 3{,}18\ \mathrm{m}$$

Comme **4,00 m dépasse 3,18 m**, le projecteur est hors champ réfléchi. À la hauteur du gril, la limite serait à environ 11,7 m du mur.

## 2. Étude de l’alimentation électrique du plateau

### Q2.1

#### Solution

Les puissances maximales relevées sont **330 W par écran**, **220 W par Fresnel Arri L7-TT** et **430 W par panneau SPC 120**.

### Q2.2

#### Solution

On ajoute aux vingt écrans, quatre Fresnel et trois panneaux les charges de 6 000 W de tungstène et de 1 100 W de l’amplificateur.

$$P_{\mathrm{tot}}=(20\times330+4\times220+3\times430+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{tot}}=15\,870\ \mathrm{W}}$$

### Q2.3

#### Solution

Un départ 230 V de 16 A fournit une puissance apparente maximale

$$S_{\mathrm{départ}}=U\,I_{\max}$$

$$S_{\mathrm{départ}}=3\,680\ \mathrm{VA}$$

À facteur de puissance unitaire, cela représente 3 680 W. Le nombre minimal de circuits dans ce modèle est

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

**Il faut au minimum cinq départs**, sous les hypothèses de l’exercice et avec une répartition des charges compatible avec la limite par départ.

## 3. Étude de la prise de vue

### Q3.1

#### Solution

Le grandissement absolu est le quotient de la hauteur $h'$ de l’image par celle $h$ de l’objet. Convertir les 30 cm de champ en 300 mm donne

$$\gamma=\frac{h'}{h}$$

$$\boxed{\gamma=0{,}018}$$

### Q3.2

#### Solution

L’objet est à une distance $d=5{,}2\ \mathrm{m}$ du centre optique. Le grandissement impose une distance image $d'=\gamma d$. La conjugaison de la lentille mince donne

$$\frac{1}{f'}=\frac{1}{d}+\frac{1}{d'}$$

$$f'=\frac{d\,\gamma}{1+\gamma}$$

$$\boxed{f'\simeq 91{,}9\ \mathrm{mm}}$$

### Q3.3

#### Solution

**Oui.** Les 91,9 mm demandés appartiennent à la plage **de 7,6 à 137 mm** du Fujinon HA18×7,6 BERD sans multiplicateur.

### Q3.4

#### Solution

Les dimensions extérieures d’un écran sont 1,213 m de large et 0,684 m de haut. Quatre écrans juxtaposés sur trois rangées donnent

$$l=4\times 1{,}213\ \mathrm{m}$$

$$h=3\times 0{,}684\ \mathrm{m}$$

**Le mur mesure 4,852 m × 2,052 m.**

### Q3.5

#### Solution

Le mur est à $L=7\,000\ \mathrm{mm}$ et l’objectif est à sa focale minimale de $f'=7{,}6\ \mathrm{mm}$. En valeur absolue, le grandissement approché vaut

$$\gamma\simeq\frac{f'}{L}$$

$$\gamma\simeq 1{,}086\times10^{-3}$$

Les dimensions de l’image sont obtenues en multipliant chaque dimension du mur par $\gamma$.

$$l'=\gamma\,l$$

$$h'=\gamma\,h$$

**L’image du mur mesure environ 5,27 mm × 2,23 mm.**

### Q3.6

#### Solution

Dans le cadrage de face, on peut faire tenir le mur sur le capteur en l’axant dans le cadre. **Ses 5,27 mm de largeur et 2,23 mm de hauteur sont inférieurs aux 9,6 mm et 5,4 mm disponibles.**

## 4. Étude de la télécommande des projecteurs du plateau TV

### Q4.1

#### Solution

En mode 2, le réglage de température de couleur d’un L7-TT utilise **deux canaux de huit bits**, le **canal 3** pour l’octet de poids fort et le **canal 4** pour l’octet de poids faible.

### Q4.2

#### Solution

Chaque L7-TT en mode 2 occupe six canaux. Les canaux 1 et 2 règlent la gradation, les canaux 3 et 4 la température de couleur et les canaux 5 et 6 la saturation vert-magenta.

$$n_{\mathrm{canaux}}=4\times6$$

Les quatre projecteurs occupent **24 canaux DMX** au total.

### Q4.3

#### Solution

Avec huit bits et deux états par bit,

$$\boxed{2^8=256}$$

On dispose de **256 codes**, numérotés de 0 à 255.

### Q4.4

#### Solution

Le bit à 1 a le poids $2^7$.

$$(1000\,0000)_2=128_{10}$$

Pour une commande linéaire de 0 à 1 000 lx sur 0 à 255,

$$E=1\,000\,\frac{128}{255}\ \mathrm{lx}$$

**Le code 128 donne environ 500 lx** (502 lx sur cette échelle).

### Q4.5

#### Solution

Deux octets donnent seize bits distincts.

$$\boxed{2^{16}=65\,536}$$

Le variateur dispose de **65 536 codes** en mode 2.

### Q4.6

#### Solution

Si le premier et le dernier code correspondent aux deux bornes de la plage, $n$ bits donnent $2^n-1$ intervalles d’éclairement. Le poids du bit de poids faible est la largeur d’un intervalle.

$$q_1=\frac{1\,000}{2^8-1}\ \mathrm{lx}$$

$$q_2=\frac{1\,000}{2^{16}-1}\ \mathrm{lx}$$

Les pas valent **environ 3,9 lx en mode 1** et **0,015 lx en mode 2**. La convention $1\,000/2^n$ donne les mêmes valeurs arrondies.

### Q4.7

#### Solution

Le seuil de perception retenu au voisinage de 500 lx vaut

$$\Delta E_{\mathrm{seuil}}=0{,}05\times 500\ \mathrm{lx}$$

Le seuil est de 25 lx, alors que le pas à huit bits est d’environ 3,9 lx. **Le passage à 16 bits n’apporte pas de gain perceptible selon le critère de l’énoncé, autour de 500 lx.**

## Bilan

Le dimensionnement relie l’exposition commune du plateau et des écrans au diaphragme disponible, à la profondeur de champ et aux caractéristiques photométriques des sources. Le cadrage se vérifie avec le grandissement et les dimensions actives du capteur. Les deux autres vérifications quantitatives portent sur le budget de puissance par départ et la finesse de réglage des projecteurs à l’échelle du seuil visuel demandé.
