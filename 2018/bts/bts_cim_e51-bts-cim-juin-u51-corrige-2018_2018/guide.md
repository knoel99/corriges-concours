# BTS CIM — e51 bts cim juin — u51 corrige 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c657653d3640fc49458363479ffadb77ce655fbb#diff-35d45227159189c135a3537994d0b42ad53299b981f38ac4a7aa10477a2a30d8) |

## Présentation du sujet

La sous-épreuve E51 « Conception détaillée : pré-industrialisation » dure 4 heures. Elle étudie le bras de tangage d'un stabilisateur de téléphone portable. Le modèle haut de gamme reçoit un bras métallique dont la fabrication est revue. Le modèle de moyenne gamme demande une nouvelle conception adaptée à l'injection plastique.

Le dossier de travail demandé (TD) ordonne les quatorze questions. Le dossier technique (DT) fournit les graphes de sélection, les coupes, les tableaux de gamme et les extraits de catalogues. Le dossier réponses (DR) donne les vues et tableaux à compléter.

- **Étude 1** (Q1-1 à Q1-2) — comparer les matériaux, puis arbitrer selon la masse et les opérations de finition.
- **Étude 2** (Q2-1 à Q2-3) — revoir le guidage du serrage, l'encastrement d'un axe surmoulé et les formes injectées du bras.
- **Étude 3** (Q3-1) — répartir les surfaces du brut entre les éléments du moule d'injection métallique.
- **Étude 4** (Q4-1 à Q4-3) — choisir les brides et représenter leur montage sur le dispositif d'usinage à cinq axes.
- **Étude 5** (Q5-1 à Q5-2) — ordonner les opérations de reprise et calculer les conditions de coupe.
- **Étude 6** (Q6-1 à Q6-3) — comparer les coûts de deux procédés en fonction du volume produit et déterminer le retour sur l'investissement.

Les tableaux de Q1-1 et Q5-2 ainsi que les équations de Q6-1 offrent des points d'entrée directs. Réserver du temps aux coupes de l'étude 2 et au montage de Q4-3. Pour éviter de chercher dans tout le dossier, partir à chaque question de la page du DT indiquée dans le TD.

## Étude 1 — Choix d'un matériau pour chacune des versions métallique et plastique

Les graphes comparent les propriétés de familles de matériaux. Le tableau des opérations de finition renseigne ensuite l'effet de chaque choix sur la fabrication et l'assemblage.

### Q1-1

> [!INDICATION]
> Relever l'ordonnée sur chaque graphe. Pour décider dans quel sens classer, relire les contraintes de masse et de tenue mécanique en DT3.

> [!INDICATION]
> Comparer les alliages entre eux puis les deux plastiques entre eux. Des plages très proches peuvent donner un même rang.

#### Solution

La limite élastique s'évalue au niveau de contrainte que peut supporter le matériau avant l'apparition d'une déformation permanente. Elle se maximise. La masse volumique se minimise, puisque la masse est le produit de la masse volumique par le volume. Une bonne usinabilité facilite la reprise du brut et une bonne coulabilité facilite le remplissage de l'empreinte, en particulier dans les parois minces.

Les plages des graphes DT7 à DT9 donnent les pondérations suivantes.

| Critère | Alliage Ti | Alliage Zn | Alliage Mg | Alliage Al | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Total** | **8** | **12** | **12** | **10** | **7** | **7** |

> [!PIEGE]
> Le prix figure en abscisse des graphes. La question demande de classer selon les quatre propriétés en ordonnée. Le total est un score de comparaison propre à chaque famille.

### Q1-2

> [!INDICATION]
> Repérer les colonnes à égalité dans chaque famille. Dans la ligne correspondante de DT12, chercher les différences de réalisation et d'assemblage.

> [!INDICATION]
> Pour la version métal, confronter aussi l'avantage de fabrication à la contrainte de masse imposée au bras.

#### Solution

On retient le **polyamide (PA)**. L'ABS et le PA obtiennent chacun 7 points. Avec le PA, le pivot est intégré et les deux roulements situés sous le système de serrage sont supprimés. Les deux plastiques permettent l'injection des avant-trous et le surmoulage des autres éléments indiqués en DT12.

On retient l'**alliage de magnésium**. Avec 12 points chacun, le magnésium et le zinc ont le même score. Le tableau DT12 donne un avantage réel au zinc sur la géométrie 2, puisque le pivot intégré évite la reprise de l'alésage pour roulements. Le choix du magnésium privilégie la contrainte de masse de DT3. Pour un même volume $V$, l'écart de masse est donné par

$$
m_{\mathrm{Zn}}-m_{\mathrm{Mg}}=V(\rho_{\mathrm{Zn}}-\rho_{\mathrm{Mg}})
$$

Cet écart est positif. Le magnésium laisse donc davantage de marge par rapport à la limite de 40 g. Pour conclure au respect effectif de cette limite, il faudrait connaître le volume du bras dans la configuration retenue.

## Étude 2 — Modifications du sous-ensemble de tangage en version « plastique »

Pour chaque modification, partir des surfaces qui assurent le guidage, le maintien et la transmission du couple, puis vérifier que le profil obtenu se démoule.

### Q2-1

> [!INDICATION]
> Distinguer trois fonctions sur la coupe métallique du DR3. Repérer la liaison de rotation dans le bras, l'entraînement de la spirale et sa retenue dans le sens axial.

> [!INDICATION]
> Chercher quelle pièce peut porter un prolongement injecté. Identifier ensuite, sur la spirale conservée, les formes à exploiter pour l'entraîner et la fixer avec une vis.

#### Solution

La **molette moulée avec son moyeu** remplace la molette montée sur l'axe de verrouillage, que la contrainte 3 supprime. Dans la coupe du DR3, tracer le moyeu suivant l'axe de l'alésage du bras. Sa portée cylindrique se monte glissante dans le bras et assure directement le guidage que fournissaient les deux roulements. Colorier sur le DR les deux surfaces cylindriques ajustées en regard. Le jeu diamétral minimal se calcule par

$$
J_{\mathrm{dia,min}}=D_{\mathrm{alésage,min}}-d_{\mathrm{portée,max}}
$$

Le méplat au sommet reprend la forme existante de la spirale. C'est ce contact qui transmet le couple lorsque l'on tourne la molette. Depuis la face supérieure de la spirale, représenter la **vis autoformeuse unique** en prise dans l'avant-trou axial du moyeu. Elle retient la spirale et la molette ensemble. Sur la coupe, placer les jeux axiaux côté spirale et côté épaulement de la molette, de sorte que le serrage de cette vis laisse libre le pivotement dans le bras.

Pour l'injection, figurer l'évidement ouvert sous la molette. Incliner ses flancs pour permettre le retrait du noyau dans l'axe. Garder la portée de guidage cylindrique et éviter tout épaulement rentrant qui emprisonnerait le noyau.

> [!PIEGE]
> Une vis serrée doit solidariser les pièces tournantes. Si, après montage, la spirale et l'épaulement prennent le bras en étau, la molette se bloque malgré le bon ajustement diamétral.

### Q2-2

> [!INDICATION]
> Sur le DR4/12, repérer la zone du pied de l'axe qui était montée serrée et distinguer les surfaces de l'axe qui doivent encore participer à l'assemblage du moteur. Identifier ensuite les mouvements que le plastique doit empêcher au niveau du pied.

> [!INDICATION]
> Examiner séparément l'arrachement dans le sens de l'axe et le couple autour de l'axe. Quelle forme noyée en travers de l'axe peut reprendre le premier effort ? Pourquoi faut-il aussi une forme qui rompra la symétrie de révolution ?

#### Solution

Le pied de l'axe métallique devient un **insert surmoulé**. On ajoute un épaulement annulaire captif dans le plastique pour résister aux efforts axiaux dans les deux sens. Un méplat sur le pied rompt la symétrie de révolution et transmet le couple par appui. Une fois l'axe centré dans l'outillage, on l'indexe par rapport au repère du DR4/12 afin de conserver l'angle $\alpha$ de la butée. Cet angle fixe la position de la surface qui arrête l'élément mobile du moteur.

Sur la coupe longitudinale du DR, tracer l'axe décolleté étagé, son épaulement d'arrêt et la matière plastique qui entoure le pied. Hachurer distinctement l'insert et le bras. Les surfaces qui dépassent du bras restent libres. Dans la vue de face, reporter le contour du pied avec son méplat et la face de butée à l'angle $\alpha$ pris depuis la verticale descendante, comme sur le DR4/12.

Pour le croquis en perspective, partir d'un trait d'axe, dessiner plusieurs ellipses coaxiales aux changements de diamètre et relier leurs extrémités pour former les portées cylindriques. Ajouter l'épaulement annulaire au pied avec le méplat et représenter le filetage à l'autre extrémité. Les surfaces fonctionnelles sont repérées dans le tableau.

| Surface | Fonction |
| --- | --- |
| Portées cylindriques coaxiales | Centrage et guidage de l'ensemble monté sur l'axe. |
| Faces d'épaulement et extrémité filetée | Positionnement axial et fixation des éléments assemblés. |
| Face de la butée | Limitation du battement à l'orientation imposée. |
| Épaulement et méplat noyés | Reprise des efforts axiaux et du couple dans le bras. |

> [!METHODE]
> Un encastrement interdit les trois translations et les trois rotations. Dans un surmoulage, la géométrie de l'insert fournit des surfaces d'appui adaptées à l'arrachement et au couple. Le calage de l'insert dans le moule fixe sa position pendant l'injection.

### Q2-3

> [!INDICATION]
> Le DT16/20 fournit les proportions du fût en fonction du diamètre nominal de la vis. Distinguer le diamètre extérieur du fût, le lamage de centrage et l'avant-trou dans lequel la vis formera son filet.

> [!INDICATION]
> Dans la coupe A–A du DR5/12, retrouver l'axe du système de serrage et celui du seul fût de vis à compléter. Reporter en vue en plan les raidisseurs du fût central.

#### Solution

**Géométrie 1.** La vis autoformeuse de **type 14** a pour diamètre nominal $d_1$ la valeur $1{,}4\ \mathrm{mm}$. La vis doit former son filet dans la matière du fût tout en traversant librement la pièce rapportée. Les cotes de la coupe se déduisent du DT16/20.

| Cote | Formule fabricant | Valeur à porter |
| --- | --- | --- |
| Diamètre extérieur du fût $d_0$ | $2d_1$ | $2{,}8\ \mathrm{mm}$ |
| Diamètre de l'avant-trou $d_b$ | $0{,}8d_1$ | $1{,}12\ \mathrm{mm}$ |
| Diamètre du lamage $d_E$ | $d_1$ | $1{,}4\ \mathrm{mm}$ |
| Profondeur du lamage | De $0{,}3d_1$ à $0{,}4d_1$ | $0{,}56\ \mathrm{mm}$ au maximum de la plage de 0,42 à 0,56 mm |
| Hauteur d'implantation $t_e$ | $2d_1$ | $2{,}8\ \mathrm{mm}$ |
| Prolongement de l'avant-trou | $0{,}5d_1$ | $0{,}7\ \mathrm{mm}$ sous la hauteur d'implantation |

On choisit pour la pièce rapportée un diamètre de passage de $1{,}5\ \mathrm{mm}$. Le diamètre inférieur au nominal dans le fût fournit la matière nécessaire à l'autoformage. Le lamage centre la vis à l'entrée, puis la longueur implantée reprend l'effort de serrage. La longueur de la vis tient compte de l'épaisseur traversée et laisse du dégagement en fond de trou.

En coupe A–A, placer un bossage sur l'axe repéré à côté du fût central. Dessiner le raccord arrondi au fond du bras, l'avant-trou borgne et son lamage concentrique. Les autres fûts restent hors de cette coupe.

**Géométrie 2.** Respecter l'épaisseur de 1 à 2 mm pour les parois du corps. Le fût central guide directement la partie tournante du système de serrage. Préserver la portée intérieure cylindrique et le jeu de l'ajustement glissant. À l'extérieur, appliquer **une dépouille de $2^\circ$** pour dégager la pièce lorsque le moule s'ouvre. En plan, placer **trois nervures radiales à $120^\circ$** reliant le fût à la paroi. Les nervures, minces et raccordées au pied, limitent la flexion locale avec une faible augmentation de matière.

> [!PIEGE]
> Les trois diamètres répondent à trois fonctions distinctes. Le trou de passage laisse entrer la vis, le lamage la centre et l'avant-trou plus petit fournit la prise du filet.

## Étude 3 — Représentation d'une solution constructive d'injection métal

Commencer par identifier la direction d'ouverture sur les coupes du DT11/20. À chaque élément ajouté au dessin, associer la surface qu'il forme ou l'effort qu'il exerce sur le brut.

### Q3-1

> [!INDICATION]
> Reconstituer les deux demi-empreintes à partir des vues avec et sans pièce du DT10/20. Utiliser les coupes du DT11/20 pour reporter leur interface sur le DR6/12.

> [!INDICATION]
> Imaginer le retrait du brut selon l'axe d'ouverture principal. Rechercher les formes qui emprisonneraient la pièce, puis déterminer une direction de retrait propre à chacune.

#### Solution

**Partage des empreintes.** Tracer en bleu la trace du plan de joint passant par le centre du logement du moteur. Sur les deux vues supérieures du DR6/12, colorer en rouge les surfaces formées par la partie fixe, sous cette trace, et en vert celles formées par la partie mobile, au-dessus. Les coupes du bas sont retournées et placent la partie fixe en haut. Sur chacune des vues, reporter en bleu les surfaces obtenues par les tiroirs.

**Retrait des contre-dépouilles.** Le tiroir longitudinal mécanique coulisse suivant l'axe du logement moteur. Il forme le logement circulaire et l'ébauche du trou central correspondant. Le tiroir transversal hydraulique se retire vers le côté du bras pour dégager la rainure oblongue du flanc. Dans la vue en perspective, indiquer les sens de retrait par deux flèches, l'une dans l'axe du moteur et l'autre perpendiculaire à la paroi portant la rainure.

**Noyau et broche.** Le DT9/20 identifie le noyau central comme un insert de la partie mobile. Le reporter en vert dans les coupes. Pour ébaucher l'alésage du fût central sous le système de serrage, placer une broche dans l'axe du noyau, fixée à la même demi-empreinte mobile et tracée en vert. La pièce est dégagée de ce noyau et de sa broche au moment de l'éjection. Les surfaces indiquées au DT6/20 gardent les surépaisseurs nécessaires aux reprises.

**Éjection.** Représenter en noir sept éjecteurs parallèles au mouvement d'ouverture, sur la partie mobile. Leurs axes se répartissent aux quatre coins de la partie large, en deux points de la partie étroite au voisinage du logement moteur, et en un point proche du fût central. Ces appuis distribués en plusieurs zones poussent le bras en limitant son basculement. Les tiroirs sont dégagés avant que les éjecteurs poussent la pièce.

**Alimentation.** Un seuil latéral débouche dans le bord non fonctionnel de la partie large, au plan de joint. Tracer le canal d'alimentation jusqu'à ce seuil dans une zone dégagée des tiroirs. L'attache restant sur cette arête est accessible pour la séparation de la grappe et l'ébavurage.

> [!METHODE]
> Pour vérifier la conception, suivre l'ordre d'ouverture. Dégager les obstacles latéraux, vérifier que la pièce reste portée par le côté mobile, puis contrôler que les éjecteurs peuvent pousser selon l'axe de démoulage.

## Étude 4 — Définition du montage d'usinage 5 axes

Dans le montage du DT15/20, les plots fournissent l'appui plan, les butées positionnent latéralement le bras et le serrage le maintient sur ces références. Les cotes de bridage se lisent sur le catalogue à partir de la face d'appui des éléments de montage.

### Q4-1

> [!INDICATION]
> Repérer la hauteur des plots et l'emplacement des deux contacts latéraux sur le DT15/20. Dans le DT19/20, comparer les hauteurs de bridage et le nombre de contacts rigides des butées.

#### Solution

Les plots d'appui plan rehaussent le bras de $3\ \mathrm{mm}$. À $2{,}5\ \mathrm{mm}$, une butée basse se trouve sous le niveau du bras. La butée haute atteint $7{,}5\ \mathrm{mm}$, ce qui rend possible le contact avec sa face latérale. Cette face est rectiligne et permet d'employer des butées fixes.

Le montage à deux points latéraux distincts s'obtient avec **deux butées fixes simples hautes 25-115**, une au repère 4 et une au repère 5. La **butée fixe double haute 25-120** peut remplir la même fonction si son entraxe de contacts et son implantation conviennent au bras.

### Q4-2

> [!INDICATION]
> Dans le DT20/20, chercher la famille qui fournit l'effort de serrage. Comparer sa hauteur utile à celle des plots et repérer la direction de l'effort exercé par l'excentrique.

#### Solution

Le **crampon plaqueur 25-215** est la version à fourreau haut. Sa hauteur de bridage est de $7{,}5\ \mathrm{mm}$ d'après le DT20/20. La version basse 25-210 atteint $2{,}5\ \mathrm{mm}$, sous la surface d'appui de la pièce sur les plots de $3\ \mathrm{mm}$. En tournant, l'excentrique amène le crampon au contact latéral du bras. La pièce est alors poussée vers ses butées et plaquée sur les plots.

> [!PIEGE]
> Comparer la hauteur de bridage qui figure dans le libellé du catalogue avec la hauteur des plots. Le dessin coté comporte aussi des hauteurs partielles qui servent à définir le profil du crampon.

### Q4-3

> [!INDICATION]
> Repérer sur le DT15 les six contacts qui fixent la position du bras. Sur le DR8, retrouver le plot du socle, la butée terminale et les deux familles de brides sur leurs coupes respectives.

> [!INDICATION]
> Pour les brides, relever les cotes des encarts « Réalisation du montage » des DT19 et DT20. Pour les plots, choisir les zones de tolérance du logement et du fût.

#### Solution

Reporter le montage sur les coupes du DR8/12. Les trois plots d'appui plan 1 à 3, les deux contacts latéraux 4 et 5 et la butée terminale 6 forment la mise en position de la pièce.

| Élément | Représentation et cotation |
|---|---|
| Plot d'appui plan, coupe B–B | Emmancher le fût cylindrique dans le socle et faire porter le bras sur la face plane de la tête. La tête dépasse de **3 mm** d'après le DT15. Proposer un ajustement **H7/m6** entre le logement et le fût. |
| Butée de plaquage 25-115, coupe C–C | Diriger le contact rigide vers le flanc du bras. Pour chaque butée, prévoir deux logements **Ø4,2 H7**, profonds de **3,5 mm**, suivis de taraudages **M4** pour les vis spéciales. Coter la profondeur des taraudages à **12 mm** depuis la face de montage. Placer les axes à **15 mm** de la face d'appui du bras, avec un entraxe de **18,00 ± 0,01 mm**. |
| Plot de la butée terminale 6, coupe A–A | Emmancher le plot dans la traverse et tourner sa tête vers la face d'extrémité du bras, côté moteur. Proposer un ajustement **H7/m6** entre le logement et le fût. |
| Crampon plaqueur 25-215, coupe B–B | Loger le fourreau dans un alésage **Ø12 H7** de profondeur minimale **18,5 mm**. Coter son axe à **15 mm** de la face de référence et tourner le mors vers la pièce pour la ramener sur ses appuis. |

Pour les deux plots, reporter la tolérance **H7** sur le logement et **m6** sur le fût de même diamètre nominal. Le diamètre nominal de ces fûts reste à définir sur le dessin du montage.

> [!METHODE]
> Une mise en position isostatique de type 3–2–1 fixe les six degrés de liberté. Les trois points du plan principal arrêtent une translation et deux rotations. Les deux points latéraux arrêtent une translation et une rotation. L'appui terminal arrête la dernière translation. Le serrage maintient le contact avec ces références pendant l'usinage et lors des rotations du montage.

> [!PIEGE]
> Sur le DT15, le chiffre 6 désigne la butée terminale du montage. Sur le DT19, le numéro 6 repère un modèle du catalogue. Les deux repères ont des fonctions différentes.

## Étude 5 — Avant-projet d'usinage de la phase 20 « version métal »

La phase 20 reprend les surfaces fonctionnelles laissées avec une surépaisseur après fonderie. **Rappel de cours.** La demi-finition laisse la matière nécessaire à la dernière passe. La fraise à profil constant réalise la finition des grandes portées et l'alésoir calibre le petit alésage débouchant. Le diamètre nominal de l'outil est parfois distinct de celui de la surface finie, comme lors du fraisage circulaire.

### Q5-1

> [!INDICATION]
> Séparer les accès de broche à partir des deux vues du DT13. Noter l'ordre imposé pour chaque famille de surfaces.

> [!INDICATION]
> Chercher une fraise brise-copeaux qui entre dans les deux petits alésages et un outil que les deux diamètres de la cloche peuvent partager. L'indexation rend possible le passage de l'un à l'autre sans déposer la pièce.

#### Solution

En position A, la broche accède aux trous M2 et à la portée Ø12 H7. En position B, elle accède, côté moteur, à la portée d'axe Ø8 H7 et aux deux diamètres Ø32 H7 et Ø32,5. La pièce reste bridée pendant l'indexation.

| Opération | Désignation et outil | Changement ou rotation (avant l'opération) |
|---|---|---|
| 20-01 | Pointer les neuf trous M2 au foret à pointer Ø4. | Mise en position A. |
| 20-02 | Percer les neuf avant-trous au foret Ø1,6 sur 5 mm de profondeur (DT4/20). | Changer d'outil. |
| 20-03 | Tarauder les neuf trous sur 4 mm de profondeur avec un taraud machine M2 au pas de 0,4 mm (DT4/20). | Changer d'outil. |
| 20-04 | Réaliser la demi-finition de la portée des roulements Ø12 H7 à la fraise brise-copeaux Ø6. | Changer d'outil. |
| 20-05 | Réaliser la demi-finition de la portée de l'axe central Ø8 H7 avec la même fraise Ø6. | Indexer en position B. |
| 20-06 | Réaliser la demi-finition des deux alésages Ø32 H7 et Ø32,5 à la fraise brise-copeaux Ø20. | Changer d'outil. |
| 20-07 | Finir la portée de l'axe central à l'alésoir machine Ø8. | Changer d'outil. |
| 20-08 | Finir les deux alésages Ø32 H7 et Ø32,5 à la fraise à profil constant Ø20. | Changer d'outil. |
| 20-09 | Finir la portée des roulements Ø12 H7 à la fraise à profil constant Ø10. | Revenir en A et changer d'outil. |

Les deux diamètres côté cloche sont repris avec le même outil à chaque étape. Les opérations 20-04 et 20-05 partagent également leur fraise. La ligne 20-10 du DR peut rester libre.

> [!METHODE]
> Préparer la gamme en associant à chaque surface une orientation, une succession d'opérations et un outil. Les opérations à outil commun peuvent être regroupées si l'ordre d'usinage reste possible. En particulier, aléser après la demi-finition et tarauder après le pointage puis le perçage.

> [!PIEGE]
> Le DT13 distingue deux diamètres du côté de la cloche. Inscrire les deux dans les lignes 20-06 et 20-08 permet de les usiner au cours du même passage d'outil.

### Q5-2

> [!INDICATION]
> Calculer la longueur parcourue par le tranchant en un tour, à partir du diamètre de l'outil. Convertir les mètres en millimètres avant de calculer la fréquence.

> [!INDICATION]
> Relever le nombre de dents sur la ligne de la fraise du DT18. Pour le taraudage, demander de combien le taraud doit avancer pendant une révolution.

#### Solution

Pour un diamètre d'outil $D$ en mm et une vitesse de coupe $V_c$ en m/min, la fréquence $N$ est exprimée en tr/min.

$$
N=\frac{1000V_c}{\pi D}
$$

Pour une avance $f$ en mm/tr, l'avance de travail en mm/min s'écrit

$$
F=Nf
$$

Pour $z$ dents et une avance $f_z$ en mm/dent, le calcul devient

$$
F=Nzf_z
$$

Le diamètre déduit de la fréquence inscrite au DR10/12 est

$$
D=\frac{1000\times60}{\pi\times11\,930}\ \mathrm{mm}
$$

$$
D\simeq 1{,}60\ \mathrm{mm}
$$

Le DT18/20 donne **deux dents** pour la fraise à profil constant Ø10. Pour la finition de la portée Ø12 H7, on calcule

$$
N=\frac{1000\times200}{\pi\times10}\ \mathrm{tr/min}
$$

$$
N\simeq 6\,366\ \mathrm{tr/min}
$$

$$
F\simeq 6\,366\times2\times0{,}068\ \mathrm{mm/min}
$$

$$
F\simeq 866\ \mathrm{mm/min}
$$

En taraudage, l'avance par tour est le pas du filetage M2, soit **0,40 mm/tr**. À la fréquence du DR, on obtient

$$
F=3\,180\times0{,}40\ \mathrm{mm/min}
$$

$$
F=1\,272\ \mathrm{mm/min}
$$

| Opération | Outil | $V_c$ (m/min) | Avance élémentaire | $N$ (tr/min) | $F$ (mm/min) |
|---|---|---:|---|---:|---:|
| Perçage des neuf avant-trous M2 | **Foret Ø1,6** | 60 | $f$ de 0,03 mm/tr | 11 930 | 357, valeur du DR |
| Finition de la portée Ø8 H7 débouchante | Alésoir machine Ø8, trois dents | 20 | $f_z$ de 0,4 mm/dent | 790 | 950, valeur du DR |
| Finition de la portée Ø12 H7 | Fraise Ø10 à profil constant, deux dents | 200 | $f_z$ de 0,068 mm/dent | **6 366** | **866** |
| Taraudage des neuf trous M2 | Taraud machine M2 | 20 | **$f$ de 0,40 mm/tr** | 3 180 | **1 272** |

> [!PIEGE]
> Pour la ligne de fraisage, le diamètre de coupe est celui de la fraise, soit 10 mm. Le DT18 distingue cette fraise de l'outil brise-copeaux du DT17. Le choix de la ligne du catalogue change le nombre de dents et donc l'avance de travail.

Les fréquences préremplies du DR sont des réglages arrondis. Par exemple, à 790 tr/min, trois dents et 0,4 mm/dent donnent 948 mm/min, arrondis à 950 sur le tableau. La finition Ø12 H7 et le taraudage sont calculés au moyen des données disponibles pour chaque ligne.

## Étude 6 — Comparaison de rentabilité des procédés

Le choix se fait à partir du **coût cumulé de fabrication**. Les ventes servent à estimer le rythme auquel l'entreprise récupère sa dépense initiale.

### Q6-1

> [!INDICATION]
> Pour chaque procédé, identifier ce qui est dépensé une seule fois et ce qui varie avec le nombre de bras fabriqués.

#### Solution

Pour $n$ bras de tangage fabriqués, le coût total en euros est le coût unitaire multiplié par l'effectif, augmenté de l'investissement pour le procédé cinq axes.

$$
\boxed{C_{\mathrm{sans}}(n)=25n}
$$

$$
\boxed{C_{\mathrm{5\,axes}}(n)=120\,000+18n}
$$

> [!METHODE]
> Dans un modèle de coût affine, l'ordonnée à l'origine est le coût fixe. La pente donne le coût d'une pièce supplémentaire. Reporter les euros dans les deux expressions avant de convertir éventuellement les résultats en milliers d'euros pour le graphique.

### Q6-2

> [!INDICATION]
> Choisir une échelle qui laisse apparaître l'intersection et permet de lire les ordonnées à l'origine. Calculer les coûts aux mêmes effectifs pour les deux procédés.

#### Solution

Placer le nombre de pièces en abscisse et le coût total en ordonnée. Relier les points par une droite pour chacun des procédés.

| Nombre de pièces | A · Sans cinq axes (k€) | B · Avec cinq axes (k€) |
|---:|---:|---:|
| 0 | 0 | 120 |
| 10 000 | 250 | 300 |
| 20 000 | 500 | 480 |

```text
Coût (k€)
500 |                                        A
475 |                                      AB
450 |                                    AB
425 |                                  X
400 |                               BA
375 |                            B A
350 |                          B A
325 |                       B  A
300 |                    B   A
275 |                 B    A
250 |              B     A
225 |            B     A
200 |         B      A
175 |      B       A
150 |   B        A
125 | B        A
100 |        A
 75 |      A
 50 |    A
 25 |  A
  0 |A
    +---------+---------+---------+---------+
     0         5         10        15        20
                    Quantité (milliers de pièces)
```

Les droites se croisent au voisinage de **17 100 pièces et 429 k€** (repère X du tracé).

> [!METHODE]
> Choisir deux points éloignés par procédé pour tracer chaque droite avec précision. Vérifier l'intersection en reportant un troisième point calculé de part et d'autre. Ici, à 10 000 pièces la gamme sans cinq axes coûte moins cher, puis à 20 000 pièces l'ordre s'inverse.

### Q6-3

> [!INDICATION]
> Égaler les deux coûts et isoler le nombre de pièces. Comparer ensuite le résultat à l'entier inférieur et à l'entier supérieur.

> [!INDICATION]
> Exprimer la demande annuelle en nombre de bras par mois pour convertir le seuil en date de retour. On peut aussi raisonner en euros économisés par mois.

#### Solution

L'égalité des coûts donne

$$
25n_\star=120\,000+18n_\star
$$

$$
n_\star=\frac{120\,000}{25-18}
$$

$$
n_\star\simeq17\,142{,}86
$$

Le coût commun est d'environ **428 571 €** et le cinq axes devient moins coûteux **dès 17 143 pièces**. La vente prévisionnelle est de 9 000 appareils par an. À raison d'un bras par appareil et avec une cadence moyenne constante, le retour sur investissement vérifie

$$
t=\frac{n_\star}{9\,000/12}
$$

$$
\boxed{t\simeq22{,}9\ \text{mois}}
$$

Le débit moyen mensuel est de **750 appareils**, soit 750 bras. L'économie mensuelle de fabrication correspondante vaut

$S_{\text{mois}}=750\times7\ \text{€}$

$S_{\text{mois}}=5\,250\ \text{€}$

Le quotient de l'investissement par cette économie conduit au même délai, soit **environ 23 mois**. Ce modèle prend la production et les ventes au rythme moyen. Si l'on suit uniquement des rafales complètes de 1 000 bras, la dix-huitième est la première à faire dépasser le seuil cumulé.

> [!PIEGE]
> L'abscisse d'intersection n'est généralement pas entière. Pour désigner le premier effectif réellement favorable, vérifier le sens de l'inégalité et choisir le premier entier strictement au-delà du seuil. Une lecture à 17 100 pièces sur le tracé convient à une estimation graphique.

## Bilan

- Pour choisir un matériau, relier le classement de chaque critère à la fonction du produit, puis examiner les effets du choix sur les reprises, le montage et la masse.
- Pour concevoir une pièce injectée, distinguer les surfaces de guidage, les reliefs de verrouillage de l'insert et les surfaces tirées selon l'axe de démoulage. Un dessin en coupe permet de relier les jeux à la mobilité attendue.
- Pour un montage d'usinage, compter les appuis indépendants puis orienter l'effort des brides vers ces appuis. Construire la gamme à partir des accès de broche et contrôler les avances à l'aide des unités et du nombre de dents.
- Pour comparer deux gammes, calculer d'abord l'économie unitaire, puis le volume nécessaire pour couvrir le surcoût fixe. Convertir le volume en délai à l'aide d'une cadence exprimée dans l'unité de temps demandée.
