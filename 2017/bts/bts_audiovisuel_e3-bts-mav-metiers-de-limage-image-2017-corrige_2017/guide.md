# BTS Audiovisuel — e3 bts mav metiers de limage — image 2017 corrige 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b90abcdad972cf3c1338b1a4f9d0f6022cc9ee3d#diff-9b06b401db5982789188a6bcd92bf06292ff6a311e1dba023dc79b8b8ce29ac1) |

## Présentation du sujet

L’épreuve U3 part d’un cas de production en studio. Quatre caméras Sony HDC-2500 filment un journal télévisé franco-allemand en 1080/50i. Le fond comprend vingt écrans Panasonic TH-55LFV70W sur trois murs. La difficulté est d’obtenir en même temps un fond lisible, des visages correctement exposés et des raccords cohérents entre les axes de prise de vue.

Le sujet comporte 39 questions de technologie et 27 questions de physique, avec trois heures conseillées par partie. La calculatrice autonome est autorisée. Commencez chaque partie par les relevés et calculs directs, puis réservez du temps aux abaques et aux deux documents-réponses. En technologie, les dimensions des écrans, les familles de projecteurs et la lecture des menus se traitent assez vite. En physique, l’inventaire des puissances et le décompte des codes DMX peuvent être menés indépendamment des tracés.

Cherchez d’abord avec les annexes. Si vous bloquez, ouvrez la première indication et reprenez le calcul ou le tracé. Les lectures d’abaque sont des estimations. Les cotes et coordonnées fournies permettent de reconstruire les deux tracés demandés.

## Première partie – Technologie des équipements et supports

## 1. Optimisation de l’affichage sur mur d’écran

**Rappel de cours.** La résolution linéaire compte les pixels par unité de longueur. Son inverse est le pas du pixel. La correction de bord réserve la portion d’image que le cadre masque dans le décor assemblé. Une ligne oblique retrouve ainsi sa direction en passant d’un écran au suivant.

### Q1.1

> [!INDICATION]
> Identifiez la largeur réellement occupée par l’image dans la fiche écran. Établissez un quotient dont l’unité est le pixel par millimètre.

#### Solution

La résolution linéaire horizontale $r$ est le quotient du nombre $n_x$ de colonnes par la largeur active $l_x$.

$$r=\frac{n_x}{l_x}$$

$$\boxed{r\simeq 1{,}59\ \mathrm{px/mm}}$$

On utilise les 1 920 colonnes sur 1 209,6 mm. Les 1 080 lignes sur 680,4 mm donnent le même résultat verticalement.

### Q1.2

> [!INDICATION]
> Relevez la ligne consacrée à la largeur du cadre. Associez chacune des deux valeurs aux côtés nommés par le fabricant.

#### Solution

L’annexe 1a indique **2,25 mm en haut et à gauche** et **1,25 mm en bas et à droite**.

### Q1.3

> [!INDICATION]
> Dessinez deux zones actives et, entre elles, les deux bords physiquement en contact.

> [!INDICATION]
> Convertissez cette largeur en pixels avec la résolution linéaire calculée à la Q1.1. La boîte NVIDIA attend une longueur en pixels.

#### Solution

Deux écrans accolés présentent une distance $e$ de 3,50 mm entre les zones actives. Elle est égale à la somme des deux bords en contact, de 2,25 mm et de 1,25 mm, dans les deux directions.

$$n_{\mathrm{joint}}=r\,e$$

$$n_{\mathrm{joint}}\simeq 5{,}56\ \mathrm{px}$$

Le calcul donne **environ 5,6 pixels par jonction**, soit **6 pixels** pour un réglage au pixel entier, horizontalement et verticalement.

Dans cette configuration, la correction doit s’appliquer aux deux directions. C’est la largeur du vide sur l’image virtuelle qui se calcule. Elle représente deux bordures adjacentes. Renseigner la largeur d’un seul cadre laisserait un décalage visible aux raccords de la mire.

## 2. Intégration du mur d’image dans le dispositif de captation

## 2.1. Filmage d’écrans en multi-caméra

**Rappel de cours.** La normale est perpendiculaire à l’écran. Pour un angle de vision symétrique, chaque caméra se place d’un côté ou de l’autre de cette normale. Le contraste pour une incidence donnée dépend de la dalle et du seuil choisi pour spécifier l’angle de vision.

### Q2.1.1

> [!INDICATION]
> Comparez ce que reçoit une caméra sur la normale à la dalle et lorsque son axe devient oblique. Quelle grandeur décrit la lumière émise vers la caméra ?

#### Solution

L’émission apparente d’une dalle LCD dépend de la direction d’observation. Lorsque l’axe de la caméra s’écarte sensiblement de la normale, **la luminance apparente peut diminuer**. Le contraste et les couleurs peuvent également varier en fonction de l’angle.

### Q2.1.2

> [!INDICATION]
> Sur la fiche écran, repérez si la valeur angulaire est un angle total ou un écart maximal à la normale. Faites la comparaison dans la même convention.

#### Solution

L’angle de vision annoncé de 178° couvre **89° de chaque côté de la normale**, horizontalement comme verticalement. L’incidence maximale de **50°** demeure dans cette plage et les dalles conviennent sur ce critère. Un essai sur mire avec les différents axes permet de mesurer la variation réelle de luminance.

### Q2.1.3

> [!INDICATION]
> Cherchez la mention qui décrit l’état de surface de la dalle. Reliez la diffusion de surface à l’apparence d’un reflet de projecteur.

#### Solution

La ligne « Panel Surface Treatment » annonce un **traitement antireflet diffusant** (« Anti-glare treatment », indice de voile *Haze* de 44 %). Il réduit le caractère spéculaire des reflets.

L’indice de voile renseigne sur la fraction de la lumière transmise qui est diffusée par la surface. La lumière diffusée peut encore relever le niveau des noirs si le projecteur éclaire directement la dalle.

### Q2.1.4

> [!INDICATION]
> Rappelez-vous comment un LCD module la lumière de ses pixels. Pensez à l’effet d’un polariseur orientable sur les reflets et sur la lumière utile.

#### Solution

**Un polariseur sur les objectifs est déconseillé ici.** La lumière utile en sortie du LCD est déjà polarisée. Tourner le filtre pour atténuer un reflet peut donc assombrir fortement l’image du mur. Le réglage devrait préserver la transmission de l’écran, ce qui limite la possibilité de supprimer le reflet.

## 2.2. Paramétrages colorimétriques des écrans

**Rappel de cours.** La température de couleur décrit la dominante du blanc. En abaissant cette température, on obtient un blanc plus chaud. Un filtre CTO réchauffe un faisceau, un filtre CTB le refroidit. À exposition fixe, chaque diaphragme de perte correspond à un éclairement divisé par deux.

### Q2.2.1

> [!INDICATION]
> Cherchez la commande qui fait passer le blanc affiché d’une teinte chaude à une teinte froide.

#### Solution

Il faut relever **« Colour Temperature »**, le réglage de la température de couleur du blanc dans le menu image (annexe 1b).

### Q2.2.2

> [!INDICATION]
> Relevez la température nominale du tungstène de studio et vérifiez sa présence parmi les réglages de l’annexe 1b.

#### Solution

Le menu propose **3 200 K**, valeur nominale des sources tungstène-halogène de studio. En adoptant ce préréglage pour les écrans et la balance des caméras, on accorde le blanc affiché au blanc des objets éclairés.

### Q2.2.3

> [!INDICATION]
> Dans chaque solution, choisissez un seul blanc cible, puis décidez de quel côté intervenir.

> [!INDICATION]
> Identifiez dans quel sens il faut déplacer la température de couleur et ce que coûte un filtre en lumière transmise.

#### Solution

- **Côté écrans**, un filtre orangé CTO ramène le blanc D65, voisin de 6 500 K, vers 3 200 K. Il atténue le flux et sa pose sur les dalles est délicate. Une surface de filtre brillante peut créer des reflets supplémentaires.
- **Côté éclairage**, un CTB devant les projecteurs tungstène rapproche leur lumière de D65. Une perte d’environ deux diaphragmes divise l’éclairement utile par quatre. Il faut alors environ quatre fois le flux avant filtrage pour retrouver le niveau demandé, à géométrie identique.

Dans chaque cas, la balance caméra se fait pour le blanc commun obtenu.

## 2.3. Prise en compte des écrans de diffusion dans le dimensionnement de l’éclairage du plateau

**Rappel de cours.** La luminance, en cd/m², caractérise ici la lumière que la dalle envoie vers l’objectif. L’éclairement, en lux, mesure le flux lumineux reçu par unité de surface du décor. Le spotmètre vise le blanc de l’écran, et la référence de la caméra sert à établir l’éclairement nécessaire sur la personne.

### Q2.3.1

> [!INDICATION]
> La caméra vise directement la dalle. Cherchez une grandeur en candelas par mètre carré dans l’annexe 1a.

#### Solution

La caractéristique « Brightness » de l’annexe 1a est la **luminance nominale du blanc, $700\ \mathrm{cd/m^2}$**, utile pour régler l’exposition du mur.

### Q2.3.2

> [!INDICATION]
> Relevez dans l’annexe 4a le couple nombre d’ouverture–éclairement correspondant au mode de production.

> [!INDICATION]
> Distinguez cadence des images et cadence des trames en 1080/50i. Isolez ensuite la sensibilité dans la relation fournie.

#### Solution

En 1080/50i la caméra donne l’exposition de référence à **$f/11$ sous 2 000 lx**. Avec une durée de pose $T$ de $1/50\ \mathrm{s}$, la relation de l’énoncé fournit

$$S_{\mathrm{ISO}}=\frac{245N^2}{E\,T}$$

$$S_{\mathrm{ISO}}=\frac{245\times 11^2}{2\,000\times(1/50)}$$

**La sensibilité à renseigner est d’environ 740 ISO** (741 à l’unité près).

La fiche donne aussi les conditions du point de sensibilité, à 3 200 K et pour une réflectance de 89,9 %. Le temps de pose retenu correspond à une trame. Employer 1/25 s parce que la vidéo représente 25 images entrelacées par seconde diviserait par deux la sensibilité calculée dans cet exercice.

### Q2.3.3

> [!INDICATION]
> Gardez le même temps de pose et le même gain. Formez le rapport des éclairements correspondant à deux nombres d’ouverture, puis appliquez-le aux bornes de la cellule.

#### Solution

À sensibilité et durée constantes, avec $E_{11}$ l’éclairement à $f/11$,

$$E(N)=E_{11}\left(\frac{N}{11}\right)^2$$

$$E(5{,}6)\simeq 518\ \mathrm{lx}$$

$$E(11)=2\,000\ \mathrm{lx}$$

La plage nominale est **d’environ 500 à 2 000 lx**. L’arrondi à 500 lx correspond à l’écart usuel de deux diaphragmes entre $f/5{,}6$ et $f/11$.

## 3. Choix et réglage des objectifs de prise de vue

## 3.1. Choix d’objectifs adaptés à la captation

**Rappel de cours.** À dimensions de capteur fixes, une focale courte donne un champ angulaire plus grand. Pour un objet de hauteur donnée, une focale plus longue est nécessaire quand la caméra recule. Avec un zoom, vérifiez séparément que la plage atteint les deux focales limites.

### Q3.1.1

> [!INDICATION]
> Pour déduire une focale à partir d’un cadrage, relevez le format du capteur. Demandez-vous quelle dimension utile intervient pour un champ horizontal ou vertical.

#### Solution

La Sony HDC-2500 utilise **trois CCD de type 2/3 de pouce** (annexe 4a). Ce format correspond ici à une diagonale d’environ 11 mm, avec un champ image utile de **9,6 mm × 5,4 mm**. Ces dimensions interviennent dans le calcul du champ couvert par l’objectif.

### Q3.1.2

> [!INDICATION]
> Sur le plan d’implantation à l’échelle, tracez les deux visées depuis la caméra repérée jusqu’aux extrémités à inclure.

> [!INDICATION]
> Prenez la visée horizontale comme origine angulaire. Reconstituez les deux côtés du triangle rectangle de la visée oblique.

#### Solution

Sur le plan caméra (annexe 3), on joint la caméra 2 aux deux bords extrêmes du décor. Une visée suit l’horizontale du plan. Pour l’autre, le triangle rectangle de visée présente les cotes de 2,0 m le long de cette horizontale et de 4,6 m perpendiculairement.

$$\alpha=\arctan\!\left(\frac{4{,}6}{2{,}0}\right)$$

$$\boxed{\alpha\simeq 66{,}5^\circ}$$

Les 2,0 m proviennent de la différence entre les cotes 7,6 m et 5,6 m du plan. Une des deux directions extrêmes coïncide déjà avec le côté longitudinal du triangle. L’angle obtenu est l’angle entier entre ces directions. La Q4.2.1 utilise un autre triangle, délimité par l’axe et un seul bord d’un faisceau symétrique.

### Q3.1.3

> [!INDICATION]
> Dans chaque fiche de zoom, repérez la focale courte et le champ horizontal correspondant. Assurez-vous de lire la colonne du format vidéo et de la configuration utiles.

#### Solution

En comparant le champ horizontal donné aux focales minimales par les annexes 5 et 6 au seuil de 66,5°, **seuls le Canon HJ17ex6,2B IRSE S/IASE S et le Fujinon HA18×5,5 BERM/BERD** conviennent. Ils atteignent respectivement environ 75,5° et 82°10′. Les deux autres zooms documentés, le Canon HJ40×10B et le Fujinon HA18×7,6, atteignent respectivement 51,3° et 64°30′.

### Q3.1.4

> [!INDICATION]
> Cherchez la position du travelling qui impose la focale la plus longue pour un même champ vertical.

> [!INDICATION]
> Reliez la hauteur sur le capteur à la hauteur cadrée par le grandissement. Exprimez les distances dans la même unité.

#### Solution

Dans le modèle de prise de vue à grande distance, la taille de l’image $h'$ du champ vertical $h$ vérifie $h'/h\simeq f'/D$. La focale nécessaire est maximale à $D=8\ \mathrm{m}$.

$$f'_{\max}\simeq D\frac{h'}{h}$$

$$f'_{\max}\simeq 8\,000\frac{5{,}4}{500}\ \mathrm{mm}$$

**Il faut pouvoir atteindre environ 86 mm**. L’approximation donne 86,4 mm et la conjugaison exacte de la lentille mince donne 85,5 mm.

Avec le modèle de lentille mince, la distance image est le produit de la distance objet et du grandissement absolu. En remplaçant cette distance image dans la conjugaison, la focale s’écrit

$$f'=\frac{D\,h'}{h+h'}$$

Le terme supplémentaire de 5,4 mm au dénominateur explique l’écart d’environ 1 mm entre les deux résultats. Les deux focales conduisent au même choix de zoom.

### Q3.1.5

> [!INDICATION]
> Pour chaque zoom grand-angle retenu, vérifiez aussi sa focale maximale. Comparez ensuite les rapports de zoom des modèles qui passent les deux critères.

#### Solution

Les deux zooms retenus pour le plan d’ensemble dépassent 86 mm en longue focale. Le Canon va de 6,2 à 106 mm, le Fujinon de 5,5 à 100 mm. Le rapport le plus faible est **17×**, d’où le choix du **Canon HJ17ex6,2B IRSE S / IASE S**.

### Q3.1.6

> [!INDICATION]
> Relevez les nombres d’ouverture maximaux aux deux extrémités de la zone de perte d’ouverture.

> [!INDICATION]
> Comparez les diamètres de pupille obtenus en divisant la focale par le nombre d’ouverture. Utilisez le diamètre limite à la plus longue focale du mouvement prévu.

#### Solution

À 85 mm, le Canon est dans la zone de perte d’ouverture en fin de zoom, au-delà de 65,8 mm. Les deux valeurs constructeur, $f/1{,}8$ à 65,8 mm et $f/2{,}9$ à 106 mm, correspondent à un diamètre de pupille d’entrée quasi constant. On l’estime à partir de la focale maximale.

$$d_{\max}\simeq\frac{106}{2{,}9}\ \mathrm{mm}$$

$$N_{\min}(85\ \mathrm{mm})\simeq\frac{85\ \mathrm{mm}}{d_{\max}}$$

**La limite estimée est $f/2{,}33$**, soit environ $f/2{,}3$. Sur une bague par demi-crans, choisir le demi-cran entre $f/2$ et $f/2{,}8$ (environ $f/2{,}4$) maintient l’ouverture jusqu’à 85 mm.

## 3.2. Détermination du réglage d’ouverture pour répondre à la demande artistique

**Rappel de cours.** La profondeur de champ décrit la zone jugée nette selon un diamètre de cercle de confusion. À focale et distance de mise au point fixes, fermer le diaphragme augmente cette zone. L’hyperfocale augmente avec le carré de la focale et diminue lorsque le nombre d’ouverture augmente.

### Q3.2.1

> [!INDICATION]
> Repérez quel mur se trouve derrière le présentateur pour la caméra 1. Mesurez les deux distances à partir de la caméra.

#### Solution

La mise au point s’effectue sur le présentateur à $D=5\ \mathrm{m}$. Le mur de cinq écrans est 2 m derrière lui. La limite arrière de netteté recherchée se trouve à $D_2=7\ \mathrm{m}$.

$$\boxed{\frac{D_2}{D}=1{,}4}$$

### Q3.2.2

> [!INDICATION]
> Repérez la branche de l’abaque qui décrit la limite arrière. Partez de l’ordonnée calculée et projetez l’intersection sur l’axe des abscisses.

#### Solution

Sur l’abaque de l’annexe 8, l’ordonnée 1,4 de la courbe $D_2/D$ mène à une abscisse $h/D$ de l’ordre de **3,5 à 3,6**. En multipliant par $D=5\ \mathrm{m}$, on obtient **une hyperfocale voisine de 18 m**.

Dans l’approximation usuelle des abaques, la limite arrière pour $D<h$ est donnée par

$$D_2\simeq\frac{hD}{h-D}$$

Le rapport demandé conduit alors à $h\simeq17{,}5\ \mathrm{m}$. Cette vérification situe le résultat à l’échelle du graphique.

### Q3.2.3

> [!INDICATION]
> Placez la focale et l’hyperfocale sur l’annexe 7, puis repérez la droite de diaphragme la plus proche. Vérifiez dans quel sens la netteté s’étend lorsque l’on ferme.

#### Solution

Pour une focale de 34 mm et une hyperfocale d’environ 18 m, l’abaque de l’annexe 7 donne **$f/8$ au demi-diaphragme le plus proche**. La lecture est approchée. Pour imposer une borne stricte avec le seuil théorique voisin de 8,3, on peut fermer au demi-cran suivant, voisin de $f/9{,}5$.

L’annexe 7 repose sur un cercle de confusion $c$ de 0,008 mm. Avec $h\simeq17{,}5\ \mathrm{m}$, la comparaison approchée se fait par

$$N\simeq\frac{f'^2}{c\,h}$$

Avec $f'=34\ \mathrm{mm}$, $c=0{,}008\ \mathrm{mm}$ et $h=17\,500\ \mathrm{mm}$, on obtient $N\simeq 8{,}3$. La lecture au demi-cran le plus proche et le choix d’un cran qui garantit une limite calculée à au moins 7 m répondent à deux exigences légèrement différentes. La section 3.3 fixe explicitement $f/8$ comme borne pratique à utiliser.

## 3.3. Choix du niveau de lumière à produire sur le plateau

On a maintenant deux contraintes sur le diaphragme, l’une issue des mesures des écrans, l’autre de la netteté. Écrivez-les avec la même variable. En lisant une bague de diaphragme, un nombre plus petit correspond à une ouverture physique plus grande.

### Q3.3.1

> [!INDICATION]
> Écrivez les deux conditions sur le nombre d’ouverture et prenez leur intersection. Dans cette plage, choisissez le réglage demandant le moins de lumière.

#### Solution

Les écrans autorisent $5{,}6\leq N\leq 11$ et la consigne de cette section impose $N\geq 8$. La plage utilisable va **de $f/8$ à $f/11$**. On choisit **$f/8$**, l’ouverture effective la plus grande dans cette plage, pour réduire l’éclairement demandé et la consommation associée.

### Q3.3.2

> [!INDICATION]
> Utilisez la référence de sensibilité de la caméra. À temps et gain constants, le quotient des éclairements dépend du carré du quotient des nombres d’ouverture.

#### Solution

En conservant le gain et le temps de pose du réglage de référence,

$$E_8=E_{11}\left(\frac{8}{11}\right)^2$$

$$E_8\simeq 1{,}06\times10^3\ \mathrm{lx}$$

Le niveau nominal demandé est **d’environ 1 000 lx** sur le présentateur et le décor, soit environ la moitié des 2 000 lx de référence à $f/11$.

## 4. Étude et réglage du dispositif d’éclairage

## 4.1. Technologie et utilisation des projecteurs

**Rappel de cours.** Une source étendue apparaît sous plusieurs directions depuis le sujet. Au voisinage d’un bord d’ombre, seule une partie de la surface émettrice reste visible. La transition par cette zone de pénombre est d’autant plus large que la source est grande en angle.

### Q4.1.1

> [!INDICATION]
> Reliez la taille apparente de chaque source à la pénombre qu’elle produit. Cherchez dans les fiches les angles de faisceau et les possibilités de focalisation ou de diffusion.

#### Solution

| Critère | Fresnel LED | Panneau rayonnant |
|---|---|---|
| Faisceau et transitions | Cône à section circulaire, champ délimité avec un bord adouci | Champ très large (115° à mi-intensité), niveau décroissant progressivement hors axe |
| Réglages optiques | Ouverture de faisceau de 15° à 50° par focalisation | Diffusion modifiable par accessoire, sans focalisation de type Fresnel |
| Ombres | Ombres marquées d’une source de petite taille apparente | Ombres douces d’une source étendue d’environ 1,29 m × 0,30 m |

### Q4.1.2

> [!INDICATION]
> Séparez la fonction de modelé du visage et la fonction de contrôle du contraste. Demandez-vous quel type de source relève les ombres en leur ajoutant peu de contour.

#### Solution

**Le Fresnel fixe la direction et le niveau de la lumière principale** et donne le modelé par ses ombres. **Le panneau assure un remplissage diffus plus faible**. Il relève les zones d’ombre, réduit le contraste et préserve la direction lumineuse dominante.

## 4.2. Choix d’un modèle de projecteur

**Rappel de cours.** À axe, faisceau et orientation de la surface constants, une source assimilable à une source ponctuelle donne un éclairement axial proportionnel à l’inverse du carré de la distance. Pour un panneau étendu, cette estimation s’utilise à distance suffisante, en vérifiant sa cohérence avec les points fournis par le constructeur.

### Q4.2.1

> [!INDICATION]
> Tracez en coupe l’axe et les deux bords du faisceau, puis repérez le triangle rectangle qui contient la moitié du champ.

#### Solution

Pour un champ de largeur $w$ dans un plan perpendiculaire à l’axe et à la distance $d$, le calcul donne l’angle total $\alpha$.

$$\alpha=2\arctan\!\left(\frac{w}{2d}\right)$$

Avec $w=2\ \mathrm{m}$ et $d=4\ \mathrm{m}$, on règle **un angle d’environ 28°**.

### Q4.2.2

> [!INDICATION]
> Comparez les modèles à angle et distance identiques.

> [!INDICATION]
> Ramenez l’éclairement exigé à la distance de la fiche avec une loi en inverse du carré, puis classez les solutions compatibles par puissance absorbée.

#### Solution

À angle de faisceau fixé, on utilise la loi en inverse du carré de la distance pour comparer l’exigence à la fiche donnée à 5 m.

$$E_{5,\min}=E_{4,\min}\left(\frac{4}{5}\right)^2$$

$$E_{5,\min}=640\ \mathrm{lx}$$

À 30° et 5 m, le L5-T donne 448 lx, le L7-T 768 lx et le L10-T 1 840 lx. Le L7-T atteint ainsi 1 200 lx à 4 m. **On retient l’Arri L7-T**, qui franchit le seuil avec une puissance nominale de 160 W, contre 400 W pour le L10-T.

### Q4.2.3

> [!INDICATION]
> Cherchez la ligne correspondant à la bonne température de couleur et au diffuseur standard. Pour déduire une distance maximale, raisonnez au maximum de gradation.

#### Solution

À 3 200 K, avec diffuseur standard, le SPC 120 fournit 488 lx à 5 m à pleine puissance (annexe 11a). Le variateur permet seulement de réduire ce niveau. Pour obtenir 500 lx,

$$d_{\max}=5\ \mathrm{m}\sqrt{\frac{488}{500}}$$

$$\boxed{d_{\max}\simeq 4{,}94\ \mathrm{m}}$$

On retient **environ 5 m** : à 5 m, le diffuseur standard donne 488 lx, soit 2,4 % de moins que 500 lx, écart acceptable pour « environ 500 lx ».

## 4.3. Câblage et contrôle à distance des projecteurs

**Rappel de cours.** Un octet DMX code un entier de 0 à 255. La fonction associée à cet octet dépend du mode et de la table du projecteur. Une variation en mired s’applique sur l’inverse de la température, ce qui traduit le caractère non linéaire des conversions entre températures de couleur.

### Q4.3.1

> [!INDICATION]
> Comparez les types de courant et les tensions nominales du réseau et du projecteur. Identifiez l’équipement qui assure la conversion.

#### Solution

Les panneaux P1 à P3 sont prévus pour une alimentation **48 V continu**. Il faut leurs **blocs d’alimentation secteur 230 V alternatif vers 48 V continu**, dimensionnés pour la puissance requise.

### Q4.3.2

> [!INDICATION]
> Distinguez le chaînage du signal de commande de l’alimentation des appareils. Relevez la nature du câble de données et le type de connecteur de la console.

#### Solution

On relie la sortie de la console à l’entrée du premier projecteur, puis chaque sortie DMX à l’entrée du suivant. La liaison **DMX512 utilise un câble de données pour RS-485 et des connecteurs XLR à cinq broches**. Une terminaison en bout de ligne évite les réflexions du signal.

### Q4.3.3

> [!INDICATION]
> Choisissez le mode de l’annexe 10 où le réglage de température tient sur un octet. Lisez la valeur associée au blanc demandé.

#### Solution

Pour le mode à huit bits par paramètre du L7-TT, la correspondance de l’annexe 10 donne **153 sur le canal 2** de F1 et de F2 pour obtenir **3 200 K**.

Le tableau du constructeur se vérifie par interpolation. À 3 200 K, le réglage se situe à 60 % de la plage 2 600–3 600 K. Sur une pleine échelle de 255 unités, 60 % correspondent à 153.

### Q4.3.4

> [!INDICATION]
> Effectuez la correction sur l’échelle des températures inverses. Vérifiez si le résultat en kelvins doit être supérieur ou inférieur à la référence.

#### Solution

L’effet de réchauffement de F3 correspond à ajouter 64 mireds à la température inverse de référence. Le mired vaut $10^{-6}\ \mathrm{K^{-1}}$.

$$\frac{10^6}{T}=\frac{10^6}{3\,200}+64$$

$$\boxed{T\simeq 2\,656\ \mathrm{K}}$$

### Q4.3.5

> [!INDICATION]
> Trouvez d’abord la position de la température obtenue dans la plage de réglage du L7-TT. Transformez cette proportion de la course en valeur d’octet.

#### Solution

La plage de commande du L7-TT est de 2 600 à 3 600 K. La fraction $u$ de sa course s’obtient par interpolation.

$$u=\frac{2\,656-2\,600}{3\,600-2\,600}$$

$$u\simeq 0{,}056$$

$$C=\operatorname{arrondi}(255\,u)$$

On programme **14 sur le canal 2 de F3**.

### Q4.3.6

> [!INDICATION]
> Dans le mode 16 GEL, choisissez successivement le blanc de base, le nuancier, la famille de filtres et enfin la référence de gélatine.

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

Les filtres optiques agissent avant le capteur. Les réglages de courbe, de détail et de saturation agissent sur le signal. Pensez au stade auquel apparaît le défaut avant de choisir un menu.

### Q5.1

> [!INDICATION]
> Séparez le filtre qui adapte le blanc à la lumière du plateau de celui qui atténue la lumière sur tout le spectre. Tenez compte de la sensibilité qui a servi au dimensionnement.

#### Solution

Placer le filtre de correction colorimétrique **CC sur B – 3 200 K** pour l’éclairage retenu et le filtre neutre **ND sur 1 – CLEAR** pour conserver la sensibilité de référence.

### Q5.2

> [!INDICATION]
> Cherchez dans les menus la fonction qui comprime le signal au-delà d’un certain niveau. Distinguez le point à partir duquel elle agit de la pente qui règle le contraste.

#### Solution

Le réglage **KNEE** comprime les hautes lumières avant l’écrêtage sans changer le diaphragme. **K SLOPE** fixe la pente de cette compression, donc le contraste des hautes lumières encore enregistrables.

Le paramètre K POINT place le coude de la courbe, et K SLOPE règle la pente après ce coude. Une pente plus faible comprime davantage les écarts de niveau. Cette correction conserve davantage de nuances tant que le signal en amont contient encore l’information. Une saturation déjà intervenue au capteur efface ces nuances.

### Q5.3

> [!INDICATION]
> Cherchez le traitement réservé aux tons chair puis l’option qui lie son intensité à la position du zoom. Il faut deux dosages adaptés aux deux échelles de plan.

#### Solution

Activer **SKIN DETAIL** puis **Zoom Link**. Ajuster **TELE** pour atténuer les détails fins des visages en plan serré et régler **WIDE** pour conserver leur netteté en plan large.

### Q5.4

> [!INDICATION]
> Dans le menu de saturation, repérez un traitement sélectif associé à une plage de basses luminances. Déterminez le signe de la correction.

#### Solution

Dans **SATURATION**, activer **LOW KEY SAT** et régler son niveau sur une valeur positive. Le paramètre **RANGE** détermine le domaine de luminance visé. Le réglage renforce ainsi la saturation des zones sombres.

## Deuxième partie – Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Réglage colorimétrique des écrans

**Rappel de cours.** En synthèse additive, les coordonnées de chromaticité sont obtenues en normalisant les composantes trichromatiques par leur somme. Une multiplication commune des trois commandes change la luminance sans déplacer le point dans le diagramme. Le mélange des primaires reste à l’intérieur du triangle qu’elles définissent.

### Q1.1.1

> [!INDICATION]
> Décodez la lettre D comme une famille d’illuminants et le nombre comme une indication de température de couleur.

#### Solution

**D65** désigne un illuminant normalisé de la CIE de la famille des lumières du jour. Le nombre indique une **température de couleur corrélée d’environ 6 500 K** (environ 6 504 K).

### Q1.1.2

> [!INDICATION]
> Observez les coefficients de la somme définissant le signal de luminance. Quelles valeurs des commandes permettent d’atteindre le maximum de la somme ?

#### Solution

Le signal $E_Y$ est une somme pondérée de commandes comprises entre 0 et 1. Les coefficients, tous positifs, totalisent 1. Le blanc de luminance maximale s’obtient donc avec **les trois commandes au maximum**.

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

### Q1.1.3

> [!INDICATION]
> Calculez séparément le dénominateur et les deux numérateurs en utilisant les commandes de la question précédente. Comparez ensuite aux coordonnées annoncées.

#### Solution

En remplaçant les trois commandes par 1 dans les relations de l’énoncé, le dénominateur $D$ vaut 3,0395, le numérateur de $x$ vaut 0,9504 et celui de $y$ vaut 1,0000.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1{,}0000}{3{,}0395}$$

On retrouve **$x\simeq 0{,}3127$ et $y\simeq 0{,}3290$**.

### Q1.1.4

> [!INDICATION]
> Préparez les couples de coordonnées avant le report sur le document-réponse. Dessinez aussi les côtés du triangle des primaires pour vous aider à lire la position des deux blancs.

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

> [!INDICATION]
> Suivez le déplacement du point blanc à l’intérieur du triangle.

> [!INDICATION]
> Imaginez d’abord ce qui se passe en diminuant la composante bleue. Examinez ensuite la répartition entre les deux primaires restantes pour atteindre l’abscisse de M.

#### Solution

Le déplacement de D65 vers M exige **de renforcer la commande du rouge par rapport à celles du vert et du bleu**. La diminution relative du bleu est la plus forte. Une variation commune des trois commandes conserverait la chromaticité.

On peut contrôler le raisonnement sans estimer les distances à l’œil. En fixant provisoirement les commandes rouge et verte au même niveau et en annulant le bleu, l’abscisse atteint seulement 0,419 environ. Pour arriver à $x_M=0{,}425$ avec une part bleue positive, il faut donc aussi donner plus de poids au rouge par rapport au vert.

### Q1.1.6

> [!INDICATION]
> Partez des commandes de D65 et de la contrainte qui impose de diminuer seulement certaines d’entre elles. Gardez au maximum la primaire à privilégier par rapport aux autres.

#### Solution

Le rouge est la primaire à favoriser relativement et sa commande est déjà maximale pour D65. On conserve donc **$E_R=1$**, tandis que **$E_G$ et $E_B$ diminuent**. On obtient ainsi le blanc visé en conservant la luminance maximale compatible avec la limite sur les commandes.

Les deux équations s’obtiennent en multipliant les relations de chromaticité de Q1.1.3 par leur dénominateur commun et en imposant les coordonnées de M. Résolues avec le rouge à 1, elles conduisent à

$$E_G\simeq 0{,}512$$

$$E_B\simeq 0{,}188$$

Pour un même point M, une diminution commune des trois commandes réduirait également la luminance. Le choix du rouge au maximum évite cette perte supplémentaire.

## 1.2. Calcul du niveau d’éclairement

**Rappel de cours.** La relation entre commande et luminance d’écran utilise un coefficient de proportionnalité déterminé sur le blanc nominal. Une feuille éclairée renvoie seulement une fraction du flux reçu. Si elle est lambertienne, sa luminance est indépendante de la direction de visée.

### Q1.2.1

> [!INDICATION]
> Utilisez la luminance annoncée pour l’écran réglé en blanc D65. Dans le modèle, quelle est la valeur du signal normalisé dans cette situation ?

#### Solution

La luminance nominale de l’écran pour le blanc D65 est **$L_1=700\ \mathrm{cd/m^2}$**. Comme $E_{Y1}$ vaut 1 et que $L_1=k_L E_{Y1}$,

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

### Q1.2.2

> [!INDICATION]
> Appliquez les trois coefficients de luminance aux commandes corrigées. Avant de prendre un pourcentage, décidez si vous calculez la fraction de lumière conservée ou la fraction perdue.

#### Solution

Avec les commandes de rouge, vert et bleu respectivement égales à 1, 0,51 et 0,19,

$$E_{Y3}=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$E_{Y3}=0{,}59107$$

$$L_3=k_L\,E_{Y3}$$

$$L_3\simeq 414\ \mathrm{cd/m^2}$$

$$\frac{L_1-L_3}{L_1}\simeq 0{,}409$$

Le blanc à 3 200 K conserve **59 % de la luminance** du blanc nominal, soit **une perte d’environ 41 %**.

### Q1.2.3

> [!INDICATION]
> Reliez d’abord luminance et exitance pour un diffuseur lambertien. Reliez ensuite exitance et éclairement par le facteur de réflexion.

#### Solution

Pour une feuille lambertienne, l’exitance vaut $\pi L_3$. Elle est aussi égale au produit de l’éclairement incident par le facteur de réflexion $\rho_W=0{,}9$.

$$E_3=\frac{\pi L_3}{\rho_W}$$

$$\boxed{E_3\simeq 1{,}45\times 10^3\ \mathrm{lx}}$$

La luminance à atteindre ici est celle d’une surface blanche d’albédo 0,9 sous lumière incidente. L’éclairement obtenu dépend de la luminance imposée au mur.

## 1.3. Emplacement des projecteurs d’éclairage

**Rappel de cours.** Pour un miroir plan, les angles d’incidence et de réflexion, mesurés par rapport à la normale, sont égaux. Par réversibilité des trajets, on peut déterminer les sources visibles en suivant des rayons depuis la caméra vers le miroir. L’image virtuelle de la caméra transforme cette recherche en un alignement de points.

### Q1.3.1

> [!INDICATION]
> Représentez le centre optique de la caméra par son image virtuelle derrière le miroir.

> [!INDICATION]
> Faites passer les droites de visée par les bords haut et bas de la surface réfléchissante. Comparez P à la zone comprise entre leurs prolongements du côté du plateau.

#### Solution

Sur la coupe du document-réponse 2, placer $C'$ symétrique de $C$ derrière le plan du mur. Il est à 7 m du mur et à 1,60 m du sol. Tracer les droites issues de $C'$ passant par le bord bas du mur à 0,40 m et par le bord haut à 2,50 m. Les prolonger du côté du plateau. Les parties de ces droites entre le plateau et le mur sont les rayons incidents limites. Les rayons réfléchis relient chacun des deux bords à $C$.

Hachurer, côté plateau, la région entre les deux prolongements. **P est au-dessus du rayon incident supérieur. Le projecteur est invisible par réflexion dans le mur.**

Pour refaire le dessin à partir des seules cotes, choisir l’origine au pied du plan vertical du mur. En abscisse, compter positivement vers le plateau. La caméra est en $(7\,;\,1{,}6)$, son symétrique en $(-7\,;\,1{,}6)$ et le projecteur en $(5{,}3\,;\,4)$, en mètres. Les extrémités du miroir se placent à l’abscisse 0. Ce repère suffit pour reporter les deux trajets extrêmes à l’échelle, avec des flèches du plateau vers le miroir puis du miroir vers $C$.

### Q1.3.2

> [!INDICATION]
> Choisissez le bord du miroir qui borne le champ du côté du projecteur. Calculez la pente du rayon limite et comparez la hauteur de ce rayon à celle du gril au droit de P.

#### Solution

Le rayon supérieur s’élève, côté plateau, d’une hauteur de $2{,}50-1{,}60$ mètres pour 7 m horizontaux. À la distance $x$ du mur, sa hauteur $z_{\mathrm{sup}}$ vaut

$$z_{\mathrm{sup}}(x)=2{,}50\ \mathrm{m}+\frac{0{,}90}{7}\,x$$

Le projecteur se trouve à $x_P=5{,}30\ \mathrm{m}$ du mur et à 4,00 m du sol. À son aplomb, la limite supérieure est à

$$z_{\mathrm{sup}}(x_P)\simeq 3{,}18\ \mathrm{m}$$

Comme **4,00 m dépasse 3,18 m**, le projecteur est hors champ réfléchi. À la hauteur du gril, la limite serait à environ 11,7 m du mur.

Une seconde vérification consiste à joindre $P$ à $C'$ et à chercher l’intersection avec le plan du mur. Elle se trouve à environ 2,97 m du sol, au-dessus du bord à 2,50 m. Les deux calculs vérifient le même critère de visibilité.

## 2. Étude de l’alimentation électrique du plateau

**Rappel de cours.** Le produit tension efficace–courant efficace donne la puissance apparente. Le facteur de puissance convertit cette valeur en puissance active disponible. Pour le calcul demandé, un circuit de départ correspond à une limite individuelle, et le quotient du bilan total par cette limite doit être arrondi vers le haut.

### Q2.1

> [!INDICATION]
> Dans les fiches des trois appareils, relevez la puissance absorbée maximale en watts. Une fiche peut aussi présenter la puissance nominale et la puissance apparente.

#### Solution

Les puissances maximales relevées sont **330 W par écran**, **220 W par Fresnel Arri L7-TT** et **430 W par panneau SPC 120**.

### Q2.2

> [!INDICATION]
> Pour chaque famille, multipliez la puissance d’un appareil par l’effectif. Identifiez les deux puissances qui sont déjà des totaux dans l’inventaire.

#### Solution

On ajoute aux vingt écrans, quatre Fresnel et trois panneaux les charges de 6 000 W de tungstène et de 1 100 W de l’amplificateur.

$$P_{\mathrm{tot}}=(20\times330+4\times220+3\times430+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{tot}}=15\,870\ \mathrm{W}}$$

### Q2.3

> [!INDICATION]
> Calculez le produit tension efficace–courant efficace pour un seul départ. Divisez ensuite la puissance totale par la capacité d’un départ selon le modèle de l’exercice.

#### Solution

Un départ 230 V de 16 A fournit une puissance apparente maximale

$$S_{\mathrm{départ}}=U\,I_{\max}$$

$$S_{\mathrm{départ}}=3\,680\ \mathrm{VA}$$

À facteur de puissance unitaire, cela représente 3 680 W. Le nombre minimal de circuits dans ce modèle est

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

**Il faut au minimum cinq départs**, sous les hypothèses de l’exercice et avec une répartition des charges compatible avec la limite par départ.

Dans le modèle retenu, quatre départs totaliseraient 14 720 W et cinq totaliseraient 18 400 W. Pour établir un tableau de répartition réel, il faudrait les courants de chaque charge, y compris ceux des différents appareils dont les puissances sont données globalement.

## 3. Étude de la prise de vue

**Rappel de cours.** Pour un objet réel et une image réelle, les distances objet et image prises positives sont liées à la focale par la relation de conjugaison. Le grandissement en valeur absolue est un rapport de tailles positives. Pour un objet lointain, la distance image se rapproche de la focale.

### Q3.1

> [!INDICATION]
> Écrivez d’abord le rapport image sur objet. Passez aux millimètres avant de remplacer les longueurs.

#### Solution

Le grandissement absolu est le quotient de la hauteur $h'$ de l’image par celle $h$ de l’objet. Convertir les 30 cm de champ en 300 mm donne

$$\gamma=\frac{h'}{h}$$

$$\boxed{\gamma=0{,}018}$$

### Q3.2

> [!INDICATION]
> Dans la formule de conjugaison, la distance de 5,2 m se rapporte au visage. Exprimez la distance image avec le grandissement précédent et la distance objet.

#### Solution

L’objet est à une distance $d=5{,}2\ \mathrm{m}$ du centre optique. Le grandissement impose une distance image $d'=\gamma d$. La conjugaison de la lentille mince donne

$$\frac{1}{f'}=\frac{1}{d}+\frac{1}{d'}$$

$$f'=\frac{d\,\gamma}{1+\gamma}$$

$$\boxed{f'\simeq 91{,}9\ \mathrm{mm}}$$

### Q3.3

> [!INDICATION]
> Consultez la plage annoncée pour le Fujinon sans multiplicateur. Placez la focale du gros plan dans cet intervalle.

#### Solution

**Oui.** Les 91,9 mm demandés appartiennent à la plage **de 7,6 à 137 mm** du Fujinon HA18×7,6 BERD sans multiplicateur.

### Q3.4

> [!INDICATION]
> Déterminez le nombre de dalles en largeur et en hauteur. Décidez si le mur assemblé comprend les bords quand vous choisissez les dimensions d’une dalle.

#### Solution

Les dimensions extérieures d’un écran sont 1,213 m de large et 0,684 m de haut. Quatre écrans juxtaposés sur trois rangées donnent

$$l=4\times 1{,}213\ \mathrm{m}$$

$$h=3\times 0{,}684\ \mathrm{m}$$

**Le mur mesure 4,852 m × 2,052 m.**

### Q3.5

> [!INDICATION]
> Le mur est à une distance différente de celle du visage. Utilisez cette distance dans l’approximation lointaine, puis appliquez le grandissement à chacune des dimensions du mur.

#### Solution

Le mur est à $L=7\,000\ \mathrm{mm}$ et l’objectif est à sa focale minimale de $f'=7{,}6\ \mathrm{mm}$. En valeur absolue, le grandissement approché vaut

$$\gamma\simeq\frac{f'}{L}$$

$$\gamma\simeq 1{,}086\times10^{-3}$$

Les dimensions de l’image sont obtenues en multipliant chaque dimension du mur par $\gamma$.

$$l'=\gamma\,l$$

$$h'=\gamma\,h$$

**L’image du mur mesure environ 5,27 mm × 2,23 mm.**

Le signe du grandissement algébrique serait négatif pour une image réelle renversée. Le sujet définit le grandissement comme un rapport de tailles, donc positif. Pour évaluer l’encombrement sur le capteur, il suffit de multiplier les dimensions par cette valeur absolue.

### Q3.6

> [!INDICATION]
> Comparez largeur à largeur et hauteur à hauteur. Vérifiez aussi le principe du placement du mur dans le cadre.

#### Solution

Dans le cadrage de face, on peut faire tenir le mur sur le capteur en l’axant dans le cadre. **Ses 5,27 mm de largeur et 2,23 mm de hauteur sont inférieurs aux 9,6 mm et 5,4 mm disponibles.**

Le cadrage dispose d’une marge totale d’environ 4,33 mm en largeur et 3,17 mm en hauteur. Au centre du cadre, chaque bord dispose de la moitié de la marge correspondante. Le champ permet ainsi une composition qui conserve les quatre colonnes et les trois rangées.

## 4. Étude de la télécommande des projecteurs du plateau TV

**Rappel de cours.** Plus un variateur dispose de bits, plus le pas entre deux valeurs voisines est faible à pleine échelle constante. Dans une commande sur deux octets, le premier donne les changements grossiers et le second les subdivisions. Le gain observable dépend ensuite de la grandeur physique et du seuil de mesure ou de perception.

### Q4.1

> [!INDICATION]
> Dans le tableau du mode 2, repérez les deux lignes associées au paramètre de température de couleur. Identifiez le rôle de chacune.

#### Solution

En mode 2, le réglage de température de couleur d’un L7-TT utilise **deux canaux de huit bits**, le **canal 3** pour l’octet de poids fort et le **canal 4** pour l’octet de poids faible.

### Q4.2

> [!INDICATION]
> Comptez les emplacements occupés dans la table d’un L7-TT en mode 2. Les quatre projecteurs doivent pouvoir être réglés indépendamment.

#### Solution

Chaque L7-TT en mode 2 occupe six canaux. Les canaux 1 et 2 règlent la gradation, les canaux 3 et 4 la température de couleur et les canaux 5 et 6 la saturation vert-magenta.

$$n_{\mathrm{canaux}}=4\times6$$

Les quatre projecteurs occupent **24 canaux DMX** au total.

### Q4.3

> [!INDICATION]
> Chaque bit peut prendre deux états. Comptez les mots binaires possibles de huit chiffres, en incluant le mot nul.

#### Solution

Avec huit bits et deux états par bit,

$$\boxed{2^8=256}$$

On dispose de **256 codes**, numérotés de 0 à 255.

### Q4.4

> [!INDICATION]
> Décomposez le mot binaire en puissances de deux. Placez ensuite le code décimal sur l’échelle du variateur en supposant une réponse linéaire.

#### Solution

Le bit à 1 a le poids $2^7$.

$$(1000\,0000)_2=128_{10}$$

Pour une commande linéaire de 0 à 1 000 lx sur 0 à 255,

$$E=1\,000\,\frac{128}{255}\ \mathrm{lx}$$

**Le code 128 donne environ 500 lx** (502 lx sur cette échelle).

### Q4.5

> [!INDICATION]
> Pour deux octets, comptez tous les bits utilisables avant de calculer le nombre de mots possibles.

#### Solution

Deux octets donnent seize bits distincts.

$$\boxed{2^{16}=65\,536}$$

Le variateur dispose de **65 536 codes** en mode 2.

### Q4.6

> [!INDICATION]
> Le changement du bit de poids faible représente un seul pas. Reliez le nombre d’intervalles à la pleine échelle d’éclairement dans chacun des modes.

#### Solution

Si le premier et le dernier code correspondent aux deux bornes de la plage, $n$ bits donnent $2^n-1$ intervalles d’éclairement. Le poids du bit de poids faible est la largeur d’un intervalle.

$$q_1=\frac{1\,000}{2^8-1}\ \mathrm{lx}$$

$$q_2=\frac{1\,000}{2^{16}-1}\ \mathrm{lx}$$

Les pas valent **environ 3,9 lx en mode 1** et **0,015 lx en mode 2**. La convention $1\,000/2^n$ donne les mêmes valeurs arrondies.

Pour rapprocher le calcul de l’annexe, le premier code commande 0 % et le dernier 100 %. Entre les deux, un code sur seize bits change le niveau d’environ un soixante-cinq millième de la pleine échelle. Le passage de huit à seize bits réduit le pas d’un facteur proche de 256.

### Q4.7

> [!INDICATION]
> Transformez la sensibilité relative de l’œil donnée dans l’énoncé en seuil absolu. Comparez ce seuil au pas du mode le moins précis.

#### Solution

Le seuil de perception retenu au voisinage de 500 lx vaut

$$\Delta E_{\mathrm{seuil}}=0{,}05\times 500\ \mathrm{lx}$$

Le seuil est de 25 lx, alors que le pas à huit bits est d’environ 3,9 lx. **Le passage à 16 bits n’apporte pas de gain perceptible selon le critère de l’énoncé, autour de 500 lx.**

Le résultat porte sur une observation à 500 lx et sur le seuil perceptif fourni. Une variation radiométrique plus faible reste mesurable avec un instrument adapté. L’exercice demande de juger le gain pour l’œil avec la comparaison numérique ci-dessus.

## Bilan

- Pour dimensionner un mur d’images, séparez largeur utile, taille du châssis et largeur de jonction. Vérifiez ensuite les conditions réelles de prise de vue, notamment axe, luminance et accord du blanc.
- Pour choisir un zoom, traitez le grand-angle et le plan serré séparément. Pour régler l’exposition, gardez dans une même chaîne la sensibilité, le temps de pose et le nombre d’ouverture. Une lecture d’abaque gagne à être contrôlée avec une relation approchée.
- Pour reconstruire un document-réponse, notez les coordonnées et les cotes avant le tracé. Dans le cas du miroir, l’image virtuelle transforme les deux réflexions limites en deux droites faciles à reporter.
- Pour les exercices d’électricité et de DMX, conservez les unités de chaque grandeur et distinguez une capacité maximale, un nombre de codes et un nombre d’intervalles. La dernière comparaison doit porter sur la tolérance ou le seuil que le problème donne.
