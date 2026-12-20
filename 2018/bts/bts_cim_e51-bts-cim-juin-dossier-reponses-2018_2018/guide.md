# BTS CIM — e51 bts cim juin — dossier reponses 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80d4c6cd66760c4f7174aea209cf20c6b8caa02b#diff-1221ce62fc3b7ce0bc78a300737316c2098fcee204e860101dec5b12ec695f9f) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et de pré-industrialisation dure **4 heures** (coefficient 2). Elle demande d’étudier le bras de tangage d’un stabilisateur de téléphone portable dans deux versions. La version métallique haut de gamme fait l’objet d’une reprise sur centre 5 axes. La version plastique de moyenne gamme vise une fabrication en séries plus importantes, avec une simplification du montage du système de serrage.

Les quatorze questions passent de la sélection des matériaux à la conception des formes injectées, puis à l’outillage, aux conditions de coupe et à la comparaison des coûts. Les repères DR, TD et DT désignent respectivement les documents-réponses, le travail demandé et le dossier technique de la session. Repérer d’abord dans DT5 l’emplacement des quatre géométries étudiées et dans TD3 les modifications imposées à la version plastique. Réserver le plus de temps aux vues de l’étude 2 et aux coupes du montage. Les calculs des études 5 et 6 peuvent être menés indépendamment des croquis.

Chercher chaque question sur son DR. En cas de blocage, ouvrir une indication et reprendre le dessin ou le calcul avant de lire la solution. Les tableaux et schémas de la correction indiquent les reports à effectuer sur les planches d’origine.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

Les diagrammes DT7 à DT9 donnent des performances par familles de matériaux. On établit deux classements séparés, puis on utilise DT12 pour comparer les procédés et les montages des candidats ex æquo.

### Q1-1

> [!INDICATION]
> Vérifier dans DT3 le sens favorable de chaque critère. Lire ensuite en ordonnée les diagrammes de DT7 à DT9.

> [!INDICATION]
> Traiter séparément les matériaux métalliques et les matières plastiques. Repérer les performances équivalentes avant de sommer les notes.

#### Solution

Les diagrammes DT7 à DT9 donnent les classements par famille. On favorise une limite élastique élevée, une faible masse volumique et les meilleures aptitudes à l’usinage et à la coulée. On attribue la même note lorsque les performances sont jugées équivalentes.

| Critère | Alliage de Ti | Alliage de Zn | Alliage de Mg | Alliage d’Al | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Poids total** | **8** | **12** | **12** | **10** | **7** | **7** |

> [!METHODE]
> Dans une sélection multicritère, définir le sens favorable de chaque grandeur avant de lire le graphique. À volume donné, la masse est le produit du volume par la masse volumique. La meilleure note de masse volumique revient donc au matériau le moins dense. Les diagrammes utilisent le prix comme abscisse, tandis que le DR2 comporte quatre critères de notation.
>
> Les colonnes métal et plastique suivent des barèmes différents, avec un maximum de 16 et de 8 points. Les rangs servent à comparer les candidats au sein de chaque famille. Les égalités d’usinabilité et de coulabilité doivent rester visibles dans les notes.

### Q1-2

> [!INDICATION]
> Dans chaque famille, isoler les colonnes qui obtiennent le meilleur total. Comparer ensuite les lignes correspondantes du tableau DT12.

> [!INDICATION]
> Relever le devenir de la liaison pivot et des reprises d’usinage. Mettre ces conséquences en regard de la contrainte de masse de DT3.

#### Solution

**Version plastique — Polyamide (PA).** Le PA et l’ABS totalisent 7 points. Le DT12 indique, pour le PA, un pivot intégré à la pièce qui permet de supprimer les roulements de la géométrie 2. L’avant-trou des vis est moulé et l’axe central est surmoulé, comme pour l’ABS.

**Version métal — Alliage de magnésium.** Le magnésium et le zinc totalisent 12 points. Le DT12 prévoit pour le zinc un pivot intégré qui réduit les reprises. Le magnésium conserve les reprises des quatre géométries et la solution à roulements. On retient le magnésium en donnant la priorité à la légèreté du bras imposée par DT3, avec une masse maximale de 40 g. À volume égal, son alliage est le plus léger des quatre. Le contrôle de la masse de la pièce nécessite le volume de la géométrie retenue.

> [!METHODE]
> Une égalité fait passer du classement des propriétés au choix du produit. Pour le PA, la décision s’appuie sur un montage comportant moins de composants. Pour le magnésium, elle s’appuie sur la priorité de masse donnée par DT3, alors que le zinc offrirait un avantage sur la reprise de la géométrie 2. Énoncer ce critère de décision rend le choix vérifiable.
>
> Pour contrôler la cible de 40 g sur une pièce réelle, prendre son volume net, évidements compris, et utiliser la masse volumique de la nuance retenue. Le rang du matériau dans le tableau répond à la sélection relative.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

L’injection plastique change l’architecture du produit. La molette doit toujours commander la spirale, l’axe moteur doit rester solidaire du bras et les fûts de vis doivent pouvoir être moulés en conservant la résistance locale des parois.

### Q2-1

> [!INDICATION]
> Suivre le couple de la molette jusqu’à la spirale dans la coupe de la version métal. Identifier la fonction de chaque pièce que TD3 demande de supprimer.

> [!INDICATION]
> Chercher une forme moulée solidaire de l’un des composants conservés qui assure à la fois le guidage et la transmission du couple. Sur la coupe, vérifier quelles faces se touchent lorsque la vis est serrée.

#### Solution

**La molette injectée reçoit un moyeu tubulaire venu de moulage.** Le moyeu traverse le fût de guidage du bras et remplace l’axe de verrouillage séparé. Sa portée cylindrique extérieure tourne avec un ajustement glissant dans l’alésage du bras. En haut, un méplat reproduit l’interface avec la spirale, qui reste inchangée. Une seule vis auto-formeuse, introduite axialement depuis la spirale, se visse dans l’avant-trou du moyeu. Le méplat transmet le couple manuel et la vis maintient la spirale sur le moyeu.

À reporter dans la coupe du DR3, de haut en bas.

| Niveau en coupe | Forme ou liaison à tracer |
|---|---|
| Spirale | Vis axiale et engagement sur l’extrémité à méplat du moyeu. |
| Au-dessus du bras | Appui de la spirale sur le moyeu. Prévoir un jeu axial entre la spirale et le bras. |
| Dans le bras | Alésage coaxial et portée cylindrique correspondante du moyeu avec jeu radial de glissement. Repérer en bleu les surfaces cylindriques glissantes et en vert le centrage de la spirale sur le moyeu. |
| Sous le bras | Jeu axial entre la face inférieure du bras et la molette. Faire apparaître la continuité de matière entre la molette et le moyeu. |

```text
                  Vis auto-formeuse
                          ↓
                Spirale sur méplat
        ────────  Jeu axial haut  ────────
             Bras │ moyeu creux │ Bras
                  ↑             ↑
                  Portées glissantes
        ────────  Jeu axial bas   ────────
                Molette et moyeu
                     d’un bloc
```

Le serrage de la vis applique la spirale sur le moyeu et préserve les jeux autour du bras. Les deux roulements disparaissent. L’avant-trou et le moyeu creux s’obtiennent suivant l’axe de démoulage. Les formes rapportées sur la coupe restent démoulables sans tiroir.

> [!METHODE]
> Distinguer le **chemin du couple** et le **chemin des efforts de retenue**. Le méplat assure l’entraînement de la spirale. La vis retient la spirale sur son support. Le pivot glissant entre ce support et le bras n’autorise que la rotation utile après maintien axial de l’ensemble.
>
> Pour contrôler la coupe, suivre la tête de vis, la spirale et l’épaulement du moyeu. L’effort axial de la vis se referme sur ces éléments. Vérifier ensuite que les deux jeux axiaux laissent libres les faces du bras.

> [!PIEGE]
> Un montage avec une vis qui prend appui sur le bras au serrage immobiliserait aussi la molette. Les anciens ajustements des bagues de roulements du DR3 appartiennent à l’architecture métallique. Pour la version plastique, repérer les nouvelles surfaces qui glissent et celles qui transmettent le couple.

### Q2-2

> [!INDICATION]
> Repérer sur DR4 la partie de l’axe engagée dans le bras et les surfaces qui restent accessibles au moteur.

> [!INDICATION]
> Sur la zone destinée au surmoulage, chercher une forme qui bloque l’arrachement et une autre qui bloque la rotation. Utiliser la butée pour retrouver l’orientation de l’insert.

#### Solution

**L’axe central est un insert métallique surmoulé.** Conserver les portées libres du moteur, son passage axial et la butée de limitation de battement. Dans l’épaisseur du bras, donner à l’insert une zone d’ancrage avec un relief axialement retenu par le plastique et une forme non circulaire qui transmet le couple. Une collerette à méplats, prise dans la matière sur ses deux faces, remplit ces deux fonctions. Centrer l’insert dans le moule suivant l’axe du logement et l’indexer sur le repère de la butée pour retrouver l’orientation $\alpha$ du DR4.

Sur la vue de face, tracer les cercles des portées libres et le profil non circulaire de la zone d’ancrage. Sur la coupe, faire apparaître la matière plastique de part et d’autre de la collerette, la butée et les surfaces libres de l’axe. Sur le croquis en perspective, aligner sur un même axe l’ellipse du passage central, le profil de la collerette à méplats, la portée cylindrique libre et l’extrémité filetée. Légender les **portées de centrage, faces d’arrêt axial, méplats d’antirotation et forme de limitation du battement**. La portée annulaire du moteur repérée Ø32 H7/m6 reste dégagée.

> [!METHODE]
> Vérifier l’encastrement dans trois directions. Le siège cylindrique et son engagement limitent les déplacements transversaux et les basculements. Des faces d’ancrage opposées reprennent les efforts axiaux. Une géométrie non axisymétrique reprend le couple autour de l’axe et conserve l’orientation définie au moulage.
>
> Sur le croquis de l’insert seul, distinguer les surfaces qui restent nues de celles entourées de plastique après injection. Sur la coupe d’ensemble, hachurer différemment les deux matériaux. La comparaison des vues de face vérifie que la forme qui borne le débattement conserve sa position angulaire.

> [!PIEGE]
> L’angle $\alpha$ est un repère d’orientation lié à la butée. Le dossier permet de reporter cette orientation sur la vue du DR4. Il ne donne pas de valeur numérique à déduire de l’échelle du dessin.

### Q2-3

> [!INDICATION]
> Associer les formes à leurs fonctions dans DT5. Pour la petite fixation, choisir un diamètre du tableau DT16 et identifier les cotes qui en dépendent.

> [!INDICATION]
> Sur DR5, commencer par la vue en plan. Suivre la trace A–A pour repérer le fût de vis à figurer en coupe et préserver la surface qui guidera la molette.

#### Solution

**Géométrie 1 — Vis auto-formeuse de type 14, de diamètre nominal 1,4 mm (DT16).** Le fût est raccordé à la paroi par un congé, avec avant-trou moulé et lamage de centrage. La longueur sous tête est à choisir dans la gamme type 14 d’après l’épaisseur de l’élément rapporté, la longueur utile d’implantation et le dégagement de la pointe.

| Cote à reporter sur le croquis | Règle DT16 | Valeur pour le type 14 |
|---|---:|---:|
| Diamètre extérieur du fût $d_0$ | $2d_1$ | **2,80 mm** |
| Diamètre du lamage de centrage $d_E$ | $d_1$ | **1,40 mm** |
| Diamètre du passage dans la pièce rapportée | Au moins $d_E$ | **1,50 mm**, par exemple |
| Diamètre de l’avant-trou $d_b$ | $0{,}8d_1$ | **1,12 mm** |
| Profondeur du lamage | De $0{,}3d_1$ à $0{,}4d_1$ | **0,56 mm choisie** dans la plage 0,42 à 0,56 mm |
| Hauteur utile d’implantation $t_e$ | $2d_1$ | **2,80 mm** |
| Épaisseur résiduelle sous le fond | $0{,}5d_1$ | **0,70 mm** |

En plan, placer le fût de vis décalé à droite du logement central, sur A–A. En coupe, représenter **ce seul fût de vis** avec son avant-trou borgne et son lamage.

**Géométrie 2 — Guidage intégré du moyeu.** Remplacer le logement des roulements par un fût central annulaire. Dans la coupe A–A, réserver la portée cylindrique de glissement et prévoir une dépouille d’environ **2°** sur le contour extérieur démoulé. Évider le volume autour du fût pour garder des parois de 1 à 2 mm suivant DT3. En plan, tracer **trois nervures à 120°**, l’une vers la gauche et les deux autres vers la droite, de part et d’autre de A–A. Les raccorder par des congés au fût et à la paroi adjacente.

> [!METHODE]
> Une vis auto-formeuse façonne son filet au montage. Le diamètre du passage dans la pièce supérieure, le diamètre du lamage de centrage et celui de l’avant-trou ont chacun une fonction. Dans l’exemple, seul l’avant-trou est sensiblement inférieur au diamètre nominal de la vis.
>
> Dessiner d’abord le tube central et le petit fût en plan. Placer ensuite leur profil en coupe, avec un raccord progressif au fond et de la matière sous le bout de vis. La zone de guidage demande une portée cylindrique. La dépouille est portée par les faces extérieures compatibles avec la sortie du moule. Les nervures raidissent le tube sans former un massif épais propice aux retassures.

> [!PIEGE]
> Les indications de filetage M2 concernent la pièce métallique. La vis de la géométrie 1 du bras plastique se choisit dans DT16. Le diamètre de passage Ø1,50 mm est une valeur proposée au-dessus du minimum de 1,40 mm.

## Étude 3 — Représentation d’une solution constructive d’injection métal

Le moule associe une ouverture principale et deux mouvements de tiroirs. La coupe DT11 permet d’attribuer chaque portion du contour du bras à l’élément d’outillage qui la forme.

### Q3-1

> [!INDICATION]
> Comparer les deux coupes DT11. Chercher la direction dans laquelle on peut dégager le plateau et son fût central.

> [!INDICATION]
> Repérer les surfaces qui restent accrochées si les deux demi-empreintes suivent seulement ce mouvement. Chercher une direction de retrait propre à chaque forme bloquée.

#### Solution

La direction principale d’ouverture est parallèle à l’axe du fût central du plateau. Elle est perpendiculaire à l’axe du logement moteur. Reporter les éléments suivants sur le DR6 en suivant les coupes DT11.

| Trait ou symbole | Report sur les vues |
|---|---|
| **Rouge — Partie fixe** | Colorer le dessous extérieur du bras et les parois extérieures formées par la demi-empreinte 1 et son fond d’empreinte. Le fixe est en dessous du joint sur les vues du haut du DR6. |
| **Vert — Partie mobile** | Colorer les surfaces accessibles du côté ouvert du plateau, dont la cuvette et les formes autour du fût central, obtenues par la demi-empreinte 2 et le noyau mobile. |
| **Bleu — Joint** | Tracer le plan de séparation, parallèle au plateau. En élévation, faire passer sa trace par le niveau de l’axe du logement moteur comme sur la vue de bout. Reporter la séparation dans les coupes en suivant le profil de fermeture des empreintes. |
| **Bleu — Contre-dépouilles** | Repérer le logement moteur et son passage axial, ainsi que la rainure oblongue latérale. Le tiroir mécanique longitudinal libère les formes axiales du logement moteur. Le tiroir hydraulique transversal libère la rainure. |
| **Vert — Broches** | Placer la broche centrale sur l’axe du fût de guidage, dans le noyau central du mobile. Placer la broche du passage de l’axe moteur sur le tiroir longitudinal associé au mobile. |
| **Noir — Éjection** | Répartir sept éjecteurs côté mobile, quatre sur les bossages des coins du cadre du plateau, deux au bout des nervures près du moteur et un sur le petit bossage à côté du fût central. Leur déplacement est parallèle à la direction principale. |
| **Seuil d’injection** | Proposer un seuil latéral au joint, débouchant sur une rive épaisse du plateau et accessible pour l’ébarbage. Écarter les portées de guidage, de roulements et du moteur. |

Au démoulage, la sortie des tiroirs libère les formes latérales avant la course des éjecteurs. La pièce est éjectée du côté mobile.

> [!METHODE]
> Pour déterminer le plan de joint, réfléchir à la pièce dans la direction d’ouverture, puis repérer d’où provient chaque surface. Le fond d’empreinte et le noyau central dépendent de demi-empreintes distinctes. Dans les coupes placées en bas de DR6, reporter le plan en tenant compte de l’orientation inversée du dessin par rapport aux vues du haut.
>
> Dans la perspective, tracer le retrait longitudinal dans l’axe du moteur et le retrait transversal depuis l’oblong latéral. Sur la vue en plan, placer les sept points d’éjection. Leur répartition évite de concentrer l’effort sur la zone mince du bras. Choisir le seuil sur une zone permettant d’enlever la trace d’alimentation après coulée.

> [!PIEGE]
> La forme en contre-dépouille est la portion de pièce qui bloque la translation principale. Le tiroir ou la broche est l’organe du moule qui forme cette surface et se retire selon sa propre direction. Se référer à la légende du DR6 pour les couleurs.

## Étude 4 — Définition du montage d’usinage 5 axes

La mise en position donne la référence géométrique de la reprise. Le serrage maintient le bras sur cette référence lors du basculement sur le centre 5 axes. Partir des points numérotés de DT15 avant de choisir les composants dans DT19 et DT20.

### Q4-1

> [!INDICATION]
> Superposer mentalement la hauteur des plots de DT15 et les hauteurs de bridage de DT19. Relever le nombre de contacts rigides demandé sur le bord.

#### Solution

**Deux butées fixes hautes simples Mini-Clamp 25-115 (DT19).** Chacune matérialise un appui rigide, soit les deux contacts latéraux 4 et 5 du DT15. La hauteur de bridage de **7,5 mm** permet d’atteindre la pièce surélevée sur des plots de **3 mm**. Les modèles bas de 2,5 mm sont insuffisants. Les faces de positionnement sont droites, ce qui permet d’utiliser des butées fixes. Le modèle double haut **25-120** convient si ses deux points de contact reproduisent les appuis prescrits.

> [!METHODE]
> Lire les hauteurs du catalogue à partir de la surface du support. La hauteur de 3 mm sur DT15 décale la pièce au-dessus de cette surface. La version haute permet d’appliquer l’effort du mors à la bonne hauteur. Vérifier également la répartition des deux contacts latéraux. Avec deux références simples, on peut placer les appuis 4 et 5 aux emplacements de DT15.

### Q4-2

> [!INDICATION]
> Identifier dans DT20 la famille conçue pour pousser la pièce vers la butée et la plaquer sur son assise. Vérifier le niveau auquel le mors atteint le bras dans le montage.

#### Solution

**Crampon plaqueur à excentrique à fourreau haut Mini-Clamp 25-215 (DT20).** Sa hauteur de bridage est de **7,5 mm**. Il exerce un effort latéral vers les butées de positionnement et plaque le bras sur ses appuis plans. Le modèle bas 25-210 présente une hauteur de 2,5 mm, inférieure à celle des plots.

> [!METHODE]
> L’excentrique déplace le crampon et donne un effort qui pousse la pièce vers sa butée tout en la plaquant sur ses plots. Les butées fixent les coordonnées. Les crampons gardent la pièce en appui au cours de la rotation du montage et sous les efforts de coupe.
>
> Sur DT20, la rehausse du modèle haut vaut 5 mm. La cote de catalogue à comparer à l’élévation de la pièce est la hauteur de bridage de 7,5 mm.

### Q4-3

> [!INDICATION]
> Relier chaque ellipse du DR8 à sa fonction dans le montage de DT15. Séparer les logements des plots et les trous de fixation des Mini-Clamp.

> [!INDICATION]
> Relever dans les encarts de montage de DT19 et DT20 les profondeurs, les diamètres ajustés et la distance entre le bord de la pièce et les axes de fixation.

#### Solution

Les plots **1, 2, 3** définissent l’appui plan. Les butées latérales **4, 5** orientent le bras et la **butée 6** arrête la dernière translation. Les brides maintiennent les contacts pendant l’usinage.

| Zone du DR8 | Représentation et cotation |
|---|---|
| A–A, en haut à droite | Monter la butée 6 dans l’alésage horizontal du support. Son extrémité touche la face arrière du logement moteur. Proposer **H7/m6** entre le logement et la queue cylindrique. |
| B–B, ellipse inférieure | Implanter le plot avec sa tête plane au niveau de la surface d’appui et sa queue dans le support. Dépassement du plot **3 mm**, montage de la queue **H7/m6**. |
| B–B, ellipse supérieure | Implanter le 25-215 avec le mors dirigé vers la pièce. Logement **Ø12 H7**, profondeur **18,5 mm au minimum**, axe à **15 mm** de la ligne de contact pour le montage droit. |
| C–C, ellipse inférieure | Implanter la 25-115 sur le côté opposé aux éléments de serrage. Par butée, prévoir **deux M4 profonds de 12 mm**, chacun avec entrée **Ø4,2 H7 sur 3,5 mm**. Entraxe **18 ± 0,01 mm** et ligne des axes à **15 mm** du bord de positionnement, suivant DT19. |

Les diamètres nominaux des queues des deux plots sont à fixer à partir des pièces choisies. L’ajustement de transition est donné sur le diamètre nominal commun au logement et à la queue.

> [!METHODE]
> Le principe 3–2–1 élimine successivement les translations et rotations libres. Les trois appuis du plan bloquent une translation et deux basculements. Les deux appuis latéraux retirent une translation et la rotation dans le plan d’assise. Le sixième appui arrête la dernière translation. Dessiner les crampons du côté qui permet de maintenir ces contacts.
>
> Pour le montage droit, le déport de 15 mm se mesure perpendiculairement au bord de la pièce. L’entraxe de 18 mm se mesure le long de la paire de vis d’une butée fixe. Sur la coupe C–C, représenter le logement de centrage au-dessus du taraudage. Sur B–B, distinguer l’alésage du fourreau haut du trou recevant la queue du plot d’appui. Le serrage secondaire autour du moteur figure déjà sur la planche.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

DT13 donne les surfaces à reprendre après injection. Les deux orientations du DT14 rendent accessibles les trous du plateau et ceux du logement moteur. Le catalogue des outils de DT17 et DT18 permet de vérifier leur diamètre, leur profil et leur nombre de dents.

### Q5-1

> [!INDICATION]
> Former deux groupes sur DT13 en fonction de la direction de l’axe de chaque surface. Pour chacune, écrire les antériorités entre opérations.

> [!INDICATION]
> Chercher les diamètres d’outils utilisables sur plusieurs zones. Grouper les opérations qui peuvent garder le même outil, y compris si le montage doit pivoter.

#### Solution

Le DT13 impose trois opérations sur les neuf M2 et quatre alésages à reprendre. On appelle **H** la position d’accès à la face du plateau et **V** la position d’accès à la face du moteur. Le montage bascule de 90° entre ces deux positions. Le Ø32 H7 et le Ø32,5 sont coaxiaux, ce qui permet de les grouper par outil.

| Opération | Désignation | Outil, changement et position |
|---|---|---|
| 20-01 | Pointer les neuf trous M2. | Foret à pointer **Ø4 mm**. Premier outil, H. |
| 20-02 | Percer les neuf avant-trous M2. | Foret **Ø1,6 mm**. Changement, H. |
| 20-03 | Tarauder les neuf M2 sur le centre. | Taraud machine **M2 × 0,40**. Changement, H. |
| 20-04 | Demi-finir la portée de roulements Ø12 H7. | Fraise **Ø6 mm brise-copeaux**. Changement, H. |
| 20-05 | Demi-finir le passage de l’axe moteur Ø8 H7 en laissant la surépaisseur d’alésage. | Même fraise **Ø6 mm**. Basculement H vers V. |
| 20-06 | Demi-finir les deux diamètres de la cloche blindée, Ø32 H7 et Ø32,5. | Fraise **Ø20 mm brise-copeaux**. Changement, V. |
| 20-07 | Finir l’alésage débouchant de l’axe moteur Ø8 H7. | Alésoir machine **Ø8 H7**. Changement, V. |
| 20-08 | Finir la portée Ø32 H7 de la cloche blindée. | Fraise **Ø20 mm à profil constant**. Changement, V. |
| 20-09 | Finir le diamètre coaxial Ø32,5. | Même fraise **Ø20 mm**, V. |
| 20-10 | Finir la portée de roulements Ø12 H7. | Fraise **Ø10 mm à profil constant**. Changement et retour V vers H. |

Les lignes 20-08 et 20-09 détaillent les deux diamètres finis par la même fraise dans la position V.

> [!METHODE]
> Poser les contraintes d’ordre avant d’optimiser la gamme. Un avant-trou est pointé puis percé avant le taraudage. Un alésage est préparé avant la finition. La demi-finition à la fraise Ø6 peut suivre deux axes différents avec un seul outil, car son diamètre est inférieur à chacun des diamètres à préparer. La profondeur d’engagement et la surépaisseur pour l’alésoir restent à vérifier au réglage.
>
> Une fois en V, traiter les deux diamètres de la cloche dans le même repère, avec le même outil pour les deux demi-finitions puis le même outil pour les deux finitions. Le détail en deux lignes 20-08 et 20-09 change la description de la gamme et conserve la séquence de montage et d’outil.

### Q5-2

> [!INDICATION]
> Identifier le diamètre coupant de chaque outil dans la relation entre vitesse périphérique et fréquence de rotation.

> [!INDICATION]
> Pour la fraise, lire le nombre de dents à la ligne du diamètre utilisé dans DT18. Pour le taraud, partir de l’avance axiale imposée par un tour complet du filet.

#### Solution

Pour $D$ en mm et $V_c$ en m/min, la fréquence de rotation en tr/min est

$$N=\frac{1000V_c}{\pi D}$$

Dans un perçage ou un taraudage, avec $f$ en mm/tr, l’avance en mm/min est

$$F=fN$$

Avec $z$ dents et une avance par dent $f_z$, elle est

$$F=f_z zN$$

Pour le foret, on inverse la relation de vitesse de coupe.

$$D=\frac{1000V_c}{\pi N}$$

$$D=\frac{1000\times60}{\pi\times11\,930}$$

$$\boxed{D\simeq1{,}60\ \mathrm{mm}}$$

Pour la finition Ø12 H7, le diamètre de l’outil est Ø10 mm. La fraise R3282.100 du DT18 compte **deux dents**.

$$N=\frac{1000\times200}{\pi\times10}$$

$$\boxed{N\simeq6\,366\ \mathrm{tr/min}}$$

$$F=0{,}068\times2\times6\,366$$

$$\boxed{F\simeq866\ \mathrm{mm/min}}$$

Pour le taraud M2 à un filet, l’avance par tour est égale au pas de **0,40 mm** (DT13).

$$F=0{,}40\times3\,180$$

$$\boxed{F=1\,272\ \mathrm{mm/min}}$$

| Opération | Outil | $V_c$ (m/min) | Avance élémentaire | $N$ (tr/min) | $F$ (mm/min) |
|---|---|---:|---|---:|---:|
| Percer les avant-trous M2 | Foret **Ø1,6 mm** | 60 | 0,03 mm/tr | 11 930 | 357 |
| Aléser Ø8 H7 débouchant | Alésoir machine Ø8 H7 à 3 dents | 20 | 0,4 mm/dent | 790 | 950 |
| Finir Ø12 H7 | Fraise à profil constant Ø10 mm à 2 dents | 200 | 0,068 mm/dent | **6 366** | **866** |
| Tarauder les M2 | Taraud machine M2 × 0,40 | 20 | **0,40 mm/tr** | 3 180 | **1 272** |

> [!METHODE]
> Le facteur 1 000 convertit les mètres de $V_c$ en millimètres. En perçage, multiplier directement par l’avance par tour. En fraisage, convertir d’abord l’avance par dent en avance par tour à l’aide du nombre de dents. En taraudage, synchroniser la descente de la broche avec le pas.
>
> Pour contrôler les valeurs préremplies de l’alésoir, l’avance par tour est $0{,}4\times3=1{,}2\ \mathrm{mm/tr}$. À 790 tr/min, elle donne 948 mm/min, cohérents avec les 950 mm/min indiqués sur le DR10.

> [!PIEGE]
> Pour calculer la vitesse périphérique de la fraise, prendre Ø10 mm. Le Ø12 H7 décrit la surface à obtenir par interpolation. La ligne Ø10 du catalogue DT18 donne deux dents. Une valeur d’avance proche de 1 299 mm/min supposerait trois dents.

## Étude 6 — Comparaison de rentabilité des procédés

Le choix du procédé dépend du volume produit. Le prix de vente des stabilisateurs n’intervient pas dans la comparaison de leurs coûts de fabrication. Le nombre de pièces au croisement se convertit ensuite en durée à l’aide de la cadence mensuelle.

### Q6-1

> [!INDICATION]
> Calculer ce qui est dépensé avant la première pièce et ce qui s’ajoute à chaque pièce produite. Écrire un coût total par procédé.

#### Solution

Pour une série de $n$ bras métalliques, les coûts totaux en euros sont

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{5}(n)=120\,000+18n}$$

Le coût fixe de 120 000 € correspond à l’investissement dans le procédé 5 axes.

> [!METHODE]
> Pour un coût affine, le coefficient de la quantité est le coût marginal d’une pièce dans le modèle. La valeur à quantité nulle est le coût fixe retenu. Ici, les deux procédés sont comparés pour la même quantité produite. Les recettes seraient identiques à volume égal et s’annuleraient dans un calcul d’écart.

### Q6-2

> [!INDICATION]
> Utiliser l’origine ou l’intersection avec l’axe des coûts, puis un volume assez élevé pour distinguer les pentes. Prolonger le tracé assez loin pour observer le croisement.

#### Solution

En abscisse, porter le nombre de pièces. En ordonnée, porter le coût total en euros. Placer les points du tableau et tracer chaque droite à la règle.

| Nombre de pièces | Sans 5 axes (€) | Avec 5 axes (€) |
|---:|---:|---:|
| 0 | 0 | 120 000 |
| 9 000 | 225 000 | 282 000 |
| 18 000 | 450 000 | 444 000 |
| 24 000 | 600 000 | 552 000 |

Tracé schématique. S représente le procédé sans 5 axes et A le procédé avec 5 axes.

```text
Coût (k€)
600 |                                                S
540 |                                           S   A
480 |                                      S A
420 |                                  ×
360 |                           A S
300 |                    A   S
240 |             A     S
180 |       A      S
120 |A         S
 60 |     S
  0 |S
    ++-----------+-----------+-----------+-----------+
     0           6          12          18          24
                                 Nombre de pièces (milliers)
```

La droite S part de l’origine et monte plus vite. Elle croise A vers **17 143 pièces**, pour un coût proche de **429 000 €**.

> [!METHODE]
> Une droite est déterminée par deux points. Utiliser un troisième point du tableau pour contrôler le tracé. Le procédé 5 axes doit commencer à 120 k€ puis monter de 18 k€ par millier de pièces. Le procédé classique doit monter de 25 k€ par millier de pièces. Les deux droites se coupent à un volume positif puisque le procédé qui part le plus haut a la pente la plus faible.

### Q6-3

> [!INDICATION]
> Égaler les deux coûts totaux. Distinguer l’abscisse mathématique du croisement du premier effectif entier qui rend le 5 axes avantageux.

> [!INDICATION]
> Convertir les ventes annuelles en pièces par mois, puis utiliser cette cadence pour convertir le volume seuil en durée.

#### Solution

L’égalité des coûts donne

$$25n=120\,000+18n$$

$$7n=120\,000$$

$$n_*=\frac{120\,000}{7}$$

$$\boxed{n_*\simeq17\,142{,}86\ \text{pièces}}$$

**L’usinage 5 axes devient moins coûteux à partir de 17 143 pièces.** À raison d’un bras par stabilisateur et d’une production régulière, le débit mensuel $q_m$ vaut

$$q_m=\frac{9\,000}{12}$$

$$q_m=750\ \text{pièces par mois}$$

Le délai de retour de l’investissement est

$$t=\frac{n_*}{q_m}$$

$$\boxed{t\simeq22{,}86\ \text{mois}}$$

L’investissement est récupéré **au cours du 23e mois**.

> [!METHODE]
> On peut retrouver le délai sans calculer d’abord la quantité seuil. Chaque pièce économise 7 € et 750 pièces sont produites par mois. L’économie mensuelle est donc de 5 250 €. Diviser 120 000 € par cette économie donne le même délai.
>
> Vérifier le passage à l’entier à l’aide de l’écart de coût. À 17 142 pièces, les économies unitaires cumulent 119 994 €. À 17 143, elles cumulent 120 001 €. L’égalité mathématique se situe entre les deux.

## Bilan

Retenir quatre enchaînements.

- **Matériau et procédé.** Un tableau de classement identifie les candidats. Le procédé, la chaîne d’assemblage et la contrainte de masse permettent de trancher une égalité.
- **Conception et injection.** Attribuer une surface à chaque fonction mécanique. Vérifier ensuite le démoulage, la répartition des épaisseurs et l’accès de l’outil ou de la vis. Une contre-dépouille demande une direction de retrait dédiée.
- **Montage et usinage.** Séparer les six contacts de mise en position des efforts de maintien. Définir les antériorités d’usinage avant de regrouper par outil et par orientation. Dans les calculs d’avance, faire la distinction entre millimètres par tour et millimètres par dent.
- **Rentabilité.** Le différentiel de coût unitaire de 7 € amortit l’investissement sur 17 143 pièces. À cadence constante, le retour se situe au cours du 23e mois.
