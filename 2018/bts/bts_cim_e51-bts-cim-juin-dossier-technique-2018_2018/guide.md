# BTS CIM — e51 bts cim juin — dossier technique 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/751aacc9263bd929a198b5656fcbbf40826bb1c4#diff-637bb585dc147b412a7b67df9c6bbac82fc5a89d85b5a4cda18d17d9016db6d3) |

## Présentation du sujet

La sous-épreuve E51 de pré-industrialisation (4 h, coefficient 2, calculatrice autorisée) étudie le bras de tangage d’un stabilisateur de téléphone. Le même produit sert de fil conducteur à deux projets industriels. Le modèle métallique haut de gamme conserve des usinages de précision après injection. Le modèle plastique vise une production plus importante avec un bras adapté au moulage et moins d’opérations de montage.

Le dossier **Travail demandé** (TD) énonce 14 questions en six études. Les **documents-réponses** (DR) donnent les vues à compléter et les **documents techniques** (DT) fournissent les plans et les catalogues. Garder les trois dossiers ouverts côte à côte pour passer de la consigne à la vue de réponse, puis à la donnée technique.

| Étude | Travail à faire | Temps indicatif |
|---|---|---:|
| 1 | Lire les diagrammes de matériaux et justifier deux choix | 20 min |
| 2 | Concevoir le guidage, le surmoulage de l’axe et les formes injectées | 60 min |
| 3 | Définir le joint, les tiroirs, l’éjection et l’alimentation | 40 min |
| 4 | Choisir les brides et coter leurs implantations | 35 min |
| 5 | Organiser la gamme et calculer les conditions de coupe | 45 min |
| 6 | Tracer les coûts et calculer le retour sur investissement | 25 min |

Il reste 15 minutes pour relire les jeux, les cotes et les unités. Les calculs de coût et de coupe peuvent être traités dès la première lecture. Les vues à compléter demandent davantage de temps, en particulier lorsqu’un même détail doit se retrouver en coupe et en vue de dessus. Les solutions graphiques se reportent sur les fonds du DR.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

Le tableau classe des familles de matériaux. Une fois les critères classés, DT12 relie le choix aux opérations de finition réellement nécessaires.

### Q1-1

> [!INDICATION]
> Dans chaque diagramme, lire le critère sur l’axe des ordonnées. Repérer son sens de préférence.

> [!INDICATION]
> Comparer tous les domaines sur ce critère, métaux et polymères compris. Lorsque deux domaines se recouvrent fortement, préciser la convention qui conduit à l’ex æquo.

#### Solution

On classe les domaines de DT7 à DT9 sur l’axe vertical, critère par critère. On favorise une limite élastique, une usinabilité et une coulabilité élevées, ainsi qu’une masse volumique faible. Les domaines voisins conduisent à des ex æquo. Le tableau emploie la même note pour les domaines jugés équivalents et descend d’un point au rang distinct suivant.

| Critère | Ti | Zn (Zamak) | Mg | Al (Alpax) | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 5 | 4 | 3 | 4 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 5 | 5 |
| Usinabilité | 1 | 4 | 4 | 3 | 2 | 2 |
| Coulabilité | 2 | 4 | 3 | 3 | 1 | 1 |
| **Poids total** | **10** | **13** | **14** | **13** | **10** | **9** |

La différence de masse volumique entre les deux polymères est faible. L’ordre retenu correspond à la position centrale des domaines. Le titane domine en limite élastique et le magnésium en légèreté parmi les métaux.

> [!METHODE]
> Un diagramme d’aide au choix décrit des domaines de propriétés pour des familles. Une note n’est qu’un rang relatif : elle indique la place du domaine sur le critère, pas la valeur de la propriété. Un essai sur une nuance identifiée donnerait une valeur utilisable pour calculer une contrainte admissible.

> [!PIEGE]
> Le prix est l’abscisse des diagrammes. Ajouter une ligne « prix » modifierait la pondération fixée par DR2. Pour la masse volumique, le domaine situé le plus bas reçoit la meilleure note. Pour les autres critères, le sens est inverse.

### Q1-2

> [!INDICATION]
> Entourer les meilleurs totaux de chaque version, puis comparer leurs lignes dans DT12.

> [!INDICATION]
> Comparer les totaux, puis chercher quelles opérations et quels composants disparaissent. Vérifier la contrainte de masse avant de valider le choix.

#### Solution

**L’alliage de magnésium est retenu pour la version métal.** Il obtient le total le plus élevé (14), devant le zamak et l’aluminium (13). Il se moule en chambre chaude (DT6, § 4-3) et exige une reprise sur chacune des quatre géométries, comme la gamme de référence de DT12 et DT13. Le zamak est écarté par la masse, comme indiqué ci-dessous.

**Le polyamide (PA) est retenu pour la version plastique.** Il totalise 10 contre 9 pour l’ABS. Les deux polymères admettent des avant-trous moulés pour vis auto-formeuses, ainsi que le surmoulage de la cloche, de l’aimant et de l’axe central. Le PA permet en plus d’intégrer le pivot sans roulements, conformément à l’évolution de l’étude 2.

La masse maximale de 40 g (DT3) se vérifie par la relation suivante, où $V$ est le volume de matière du bras et $\rho$ la masse volumique du matériau :

$$
\rho V \le 40\,\mathrm{g}
$$

Ordre de grandeur, pour une emprise d’environ 60 × 45 mm, une hauteur d’environ 20 mm (lecture approchée de DT4) et une paroi de 1,5 mm (DT3) : le volume de matière avoisine 10 cm³. Le zamak (environ 7 g/cm³) donne environ 72 g, il est donc exclu. L’aluminium donne environ 28 g et le magnésium environ 19 g : les deux respectent la limite. Le magnésium, plus léger que l’aluminium, est retenu : c’est ce qu’exige la consigne « le plus léger possible » (DT3). Nervures et bossages ne sont pas comptés ; le volume net reste à établir sur le dessin de définition.

> [!METHODE]
> La masse dépend du matériau et de la géométrie finale. Pour une nuance de masse volumique connue, diviser la masse autorisée par la masse volumique pour obtenir le volume admissible. Prendre des unités compatibles, par exemple le gramme et le gramme par centimètre cube. Pour le zamak, le volume admissible tombe à environ 5,7 cm³, alors que la coque estimée dépasse 10 cm³.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

Partir de la fonction à conserver pour chaque liaison. Déterminer ensuite quelles formes la réalisent et dans quelle direction le moule pourra les libérer.

### Q2-1

> [!INDICATION]
> Suivre le couple depuis la main de l’utilisateur jusqu’à la spirale dans la version métal. Repérer les rôles du méplat, de la vis et des roulements.

> [!INDICATION]
> Chercher une pièce moulée capable de reprendre les fonctions de l’axe supprimé. En coupe, repérer le chemin de l’effort de serrage et les surfaces de guidage.

#### Solution

Sur DR3, représenter la molette et la tige monobloc. Mouler la molette et sa tige dans une même pièce. Prolonger la tige à travers le bras et lui donner, en tête, un profil complémentaire du méplat existant de la spirale. Ce méplat transmet le couple. Une seule vis auto-formeuse, introduite par le passage axial existant de la spirale, prend dans l’avant-trou axial moulé de la tige. Elle serre la spirale sur l’épaulement de la tige. La molette et la spirale tournent ensemble.

```text
                           Vis auto-formeuse
                                  ↓
     Spirale conservée ── centrage et méplat ── spirale
                                  │
                       Épaulement de la tige
                            Jeu axial total
         Bras fixe      │ alésage  ║ tige │      Bras fixe
                        │       jeu radial│
                                  │
                      Molette et tige monobloc
```

Colorier les deux portées cylindriques en regard, sur la tige et dans le bras. Repérer distinctement le centrage et le méplat d’entraînement sur la spirale inchangée. Les faces de la spirale et de la molette de part et d’autre du bras limitent la translation. Pour un guidage glissant, le diamètre minimal de l’alésage $D_{\min}$ dépasse le diamètre maximal de la tige $d_{\max}$.

$$
J_{\mathrm{diam},\min}=D_{\min}-d_{\max}
$$

Pour les deux faces de retenue, leur écart minimal $L_{\min}$ dépasse l’empilement maximal $e_{\max}$ du bras entre ses faces d’arrêt.

$$
J_{\mathrm{ax},\min}=L_{\min}-e_{\max}
$$

Le serrage de la vis laisse ce jeu axial. Aligner les broches de moulage de la douille et de l’avant-trou avec les directions de démoulage des pièces concernées. Le méplat en bout débouche axialement. Les roulements et l’axe de verrouillage séparé sont supprimés.

> [!METHODE]
> Dans une liaison pivot, deux portées cylindriques coaxiales guident la rotation. Deux arrêts axiaux opposés limitent la translation. L’ensemble vis–spirale–tige–molette doit pouvoir tourner par rapport au bras. Vérifier les deux chaînes de cotes au pire des tolérances et observer sur la coupe où passe l’effort de serrage de la vis.

> [!PIEGE]
> Si la vis appuie à travers les deux faces du bras, son serrage peut bloquer la rotation. Faire passer cet effort par l’épaulement solidaire de la tige et prévoir un jeu axial maîtrisé autour du bras.

### Q2-2

> [!INDICATION]
> Dans la zone surmoulée, chercher des surfaces qui s’opposent à l’arrachement et à la rotation. Repérer les surfaces du moteur qui doivent rester accessibles.

> [!INDICATION]
> Sur DR4, repérer le rayon de référence et le côté où se trouve le flanc actif. Penser à l’orientation de l’insert avant l’injection.

#### Solution

**Conserver l’axe du moteur en insert et réaliser son encastrement par obstacle.** Dans la partie noyée, usiner une gorge annulaire. Le plastique qui la remplit immobilise l’insert dans les deux sens axiaux. Un méplat dans la partie noyée empêche la rotation. Les surfaces cylindriques assurent le centrage. Une portée cylindrique et un épaulement servent à positionner l’insert dans le moule. Indexer l’insert par un logement détrompé qui engage son profil orienté.

Sur la vue de face DR4, reprendre le flanc actif de la butée de limitation de battement sur le rayon oblique vers le bas à droite, à l’angle $\alpha$ indiqué à partir du rayon vertical vers le bas. Sur la coupe, entourer de plastique la gorge et le méplat. Dégager la butée, les portées cylindriques du moteur, l’épaulement d’appui et l’extrémité filetée.

```text
    Côté bras (noyé)                       Côté moteur (dégagé)

         _____________
        /  méplat    /|          __________         ______
       (____________( |___      / épaulem. \_______/ fileté\
       |            |/    \____(            )     (         )
        \___________/          \____________/       \_______/
                           ↑                  ↑
                    Gorge annulaire      Portée cylindrique
```

Sur la perspective, repérer en plus le flanc d’arrêt angulaire sur la partie émergente. En coupe longitudinale, hachurer le plastique et l’insert selon des orientations distinctes.

> [!METHODE]
> Distinguer les surfaces de prise dans le plastique, celles de positionnement pendant le moulage et celles qui travaillent après assemblage. Une gorge axisymétrique fournit deux épaules qui reprennent les efforts axiaux. Le méplat offre une surface dissymétrique sur laquelle le plastique peut reprendre un couple. Placer ces formes assez loin des portées finies pour que le plastique n’empiète pas sur elles.

> [!PIEGE]
> Si le maintien de l’insert impose seulement son centrage, il peut encore tourner et modifier le débattement du moteur. Repérer la butée avec un détrompeur avant injection.

### Q2-3

> [!INDICATION]
> Dans la coupe A–A, distinguer l’axe du pivot de celui du fût. Prendre dans DT16 un diamètre nominal de vis compatible avec le petit assemblage.

> [!INDICATION]
> Lire sur le détail fabricant les proportions de l’avant-trou, du lamage et du fût. Vérifier à part la longueur utile et l’espace pour la pointe.

#### Solution

**Géométrie 1.** Choisir une vis auto-formeuse série 20 de diamètre nominal $d_1=2\,\mathrm{mm}$. DT16 donne les proportions suivantes.

| Grandeur | Relation fabricant | Cote |
|---|---|---:|
| Diamètre extérieur du fût | $d_0=2d_1$ | 4 mm |
| Diamètre du lamage de centrage | $d_E=d_1$ | 2 mm |
| Diamètre de l’avant-trou | $d_b=0{,}8d_1$ | 1,6 mm |
| Profondeur du lamage | $0{,}3d_1$ à $0{,}4d_1$ | 0,6 à 0,8 mm |
| Hauteur implantée sous le lamage | $t_e=2d_1$ | 4 mm |
| Épaisseur de matière au fond, suivant le schéma DT16 | $0{,}5d_1$ | 1 mm |

Le passage dans la pièce rapportée a un diamètre au moins égal à $d_E$. La longueur sous tête se choisit d’après l’épaisseur traversée et la profondeur disponible, en vérifiant l’implantation et la garde en fond de trou. Sur A–A, dessiner seulement le fût à droite de l’axe du pivot, au droit du trou isolé (détail G de DT4). Coter les diamètres concentriques et le lamage côté entrée. Relier le fût creux au fond par un congé. En vue de dessus, le fût est excentré par rapport au logement circulaire.

**Géométrie 2.** En coupe A–A, former une douille cylindrique solidaire du bras, débouchante et coaxiale à la tige de Q2-1. En vue de dessus, tracer les cercles concentriques de la douille et de son alésage. Coter le guidage à partir du jeu minimal positif avec la tige. Prévoir des dégagements axiaux pour la spirale et la molette, des parois de 1 à 2 mm, des congés de raccordement et des dépouilles compatibles avec le guidage. Le noyau de l’alésage se retire suivant l’axe du pivot.

> [!METHODE]
> Une vis auto-formeuse déplace de la matière dans l’avant-trou en créant son filet. Le fût doit supporter l’expansion locale et transmettre l’effort au voile. Un fût creux raccordé par un congé limite les variations d’épaisseur à son pied. Pour le guidage voisin, garder une zone cylindrique utile et appliquer les dépouilles aux zones compatibles avec le jeu fonctionnel.

> [!PIEGE]
> L’avant-trou de 1,6 mm est ici la cote fabricant d’une vis auto-formeuse Ø2. En Q5-2, la même valeur vient du pas du filetage métrique. Repartir du modèle adapté si l’on change de vis.

## Étude 3 — Représentation d’une solution constructive d’injection métal

Reconstituer les mouvements des deux demi-moules et des tiroirs. Les deux coupes du DT11 montrent comment les noyaux se rejoignent autour de la pièce.

### Q3-1

> [!INDICATION]
> Comparer les vues de DT10 sans et avec le bras. Attribuer les surfaces visibles à l’empreinte fixe, à l’empreinte mobile ou à un tiroir.

> [!INDICATION]
> Sur chaque coupe DT11, suivre les contacts entre les blocs. Pour une forme qui accroche à l’ouverture principale, chercher la direction du dégagement qui la libère.

> [!INDICATION]
> Placer les éjecteurs sur des zones qui supportent leur poussée et le seuil à un endroit où sa trace pourra être éliminée.

#### Solution

Sur les vues de DR6, reporter la répartition des surfaces et les organes à partir des deux demi-empreintes de DT10 et des coupes de DT11.

| Couleur sur DR6 | Report sur la pièce et le moule |
|---|---|
| Rouge, partie fixe | Surfaces contre la demi-empreinte 1 et le fond d’empreinte fixe, notamment le fond extérieur de la coque. |
| Vert, partie mobile | Surfaces contre la demi-empreinte 2 et le noyau central, notamment le fond et les parois intérieures accessibles suivant l’ouverture. |
| Bleu, plan de joint | Ligne d’intersection des surfaces de joint avec le bras. Suivre le contour et reporter les décrochements visibles dans les deux coupes de DT11. |
| Bleu, contre-dépouilles | À l’extrémité du bras, logement annulaire du moteur et avant-trou coaxial de l’axe s’il est moulé, libérés par le tiroir longitudinal mécanique. Sur le flanc du bras, oblong libéré par le tiroir transversal hydraulique. |
| Vert, broche proposée | Broche du logement de roulements dans la partie mobile, suivant l’ouverture principale, avec accostage côté fixe si l’avant-trou est débouchant. Le noyau étagé et la broche coaxiale du logement moteur suivent le tiroir longitudinal. |
| Noir, éjection | Éjecteurs dans la partie mobile, répartis sur des zones planes et rigides du bras, hors portées fonctionnelles, avec des traces compatibles avec les reprises. |

**Proposer un seuil latéral en éventail** au plan de joint sur une bordure non fonctionnelle du corps du bras, accessible à l’ébavurage. Dessiner son débouché sur le contour, hors de la glissière et des alésages. Après solidification, escamoter le tiroir transversal par commande hydraulique et le longitudinal par la cinématique d’ouverture, puis éjecter la pièce restée sur le mobile. Préserver la surépaisseur de DT6, soit 1 mm sur les diamètres et les surfaces planes prévues pour la reprise. Les taraudages M2 sont réalisés à la phase d’usinage.

> [!METHODE]
> Vérifier une contre-dépouille par une translation mentale du noyau suivant son axe de sortie. Si le noyau traverse le volume solide lors de cette translation, réorienter le démoulage ou ajouter un mouvement de tiroir. En coupe, le contour de la pièce se déduit du contact avec les éléments du moule. Reporter les mêmes séparations en vue de face et de dessus.

> [!PIEGE]
> Les couleurs de DT10 identifient les blocs du modèle. DR6 impose sa propre légende. Le tiroir dessiné en rouge sur DT10 correspond par exemple à une zone repérée en bleu sur le DR.

## Étude 4 — Définition du montage d’usinage 5 axes

La pièce reçoit une position définie par six contacts. Les crampons maintiennent ces contacts pendant les indexages et les usinages.

### Q4-1

> [!INDICATION]
> Vérifier sur DT15 combien de points orientent le bras le long du flanc. Observer les fixations dessinées pour chaque butée sur DR8.

> [!INDICATION]
> Comparer les hauteurs disponibles à la position de la pièce sur ses plots. Utiliser ensuite le tableau des références DT19.

#### Solution

**Deux butées fixes simples hautes Mini-Clamp, référence 25-115 (DT19).** Chacune apporte un seul appui rigide. Elles matérialisent les points d’orientation 4 et 5 de DT15, espacés le long du flanc. DR8 montre deux fixations par butée. La hauteur de bridage de 7,5 mm atteint le flanc du bras surélevé par les plots de 3 mm.

> [!METHODE]
> Trois appuis dans le plan principal bloquent une translation et deux rotations. Deux contacts espacés sur le flanc bloquent une autre translation et une rotation. Le dernier contact fixe la position longitudinale. Suivre la numérotation de DT15 pour relier cette règle à la position physique des éléments.

### Q4-2

> [!INDICATION]
> Repérer le côté d’où doit venir l’effort de bridage pour maintenir le bras sur les appuis et contre les butées.

> [!INDICATION]
> Dans DT20, comparer les hauteurs de prise au niveau du flanc du bras en position.

#### Solution

**Deux crampons plaqueurs excentriques à fourreau hauts, référence 25-215 (DT20).** Leur hauteur de bridage est de 7,5 mm. Montés en regard des butées 4 et 5, ils poussent le bras contre celles-ci et le plaquent sur les appuis 1, 2 et 3. Le catalogue donne une course de 0,86 mm et un effort maximal de 4 000 N pour un couple de serrage de 9 N·m. Le serrage secondaire de DT15 agit sur l’extrémité moteur.

> [!METHODE]
> Un crampon plaqueur combine une action latérale vers les butées et une action vers le plan d’appui. Placer les organes de serrage à proximité des points résistants limite la déformation. La valeur de 4 000 N décrit la capacité catalogue. Régler l’effort effectivement appliqué selon la coupe et la rigidité du brut.

### Q4-3

> [!INDICATION]
> Sur DR8, attribuer les quatre zones de dessin aux deux types de plots et aux deux organes Mini-Clamp.

> [!INDICATION]
> Pour les éléments achetés, relever les dimensions d’implantation dans le catalogue. Pour les plots, prévoir la surface d’appui, la queue et le type d’ajustement.

#### Solution

La mise en position est de type **3–2–1**. Les plots 1, 2 et 3 définissent le plan d’appui. Les butées 4 et 5 orientent le bras dans ce plan. Le plot 6 fixe sa position longitudinale. Reporter les solutions suivantes sur les coupes DR8.

| Zone | Représentation et cotation |
|---|---|
| Coupe B–B, plot d’appui plan | Dessiner le plot étagé, queue cylindrique dans la semelle et épaulement en appui. Prévoir un montage serré H7/p6 sur la queue, avec diamètre nominal à dimensionner. Les trois faces d’appui sont coplanaires et à 3 mm au-dessus de la semelle (DT15). |
| Coupe C–C, butée de plaquage | Pour chaque 25-115, deux logements Ø4,2 H7 de profondeur 3,5 mm, prolongés par deux taraudages M4 de profondeur 12 mm. Entraxe de 18,0 ± 0,01 mm. Pour la face de contact droite, placer la ligne des axes à 15 mm du plan de contact (DT19). |
| Coupe A–A, plot de butée 6 | Dessiner le plot étagé dans le support vertical, face de contact contre le bras et épaulement appuyé sur le support. Proposer un montage serré H7/p6 sur la queue. Coter la saillie fonctionnelle de la face depuis le support suivant la position d’arrêt du bras. |
| Coupe B–B, élément de serrage | Pour chaque 25-215, réaliser un logement Ø12 H7 de profondeur minimale 18,5 mm. Placer l’axe à 15 mm du plan de contact pour un contact droit (DT20). Représenter le fourreau dans son logement et orienter l’excentrique vers la pièce. |

Pour les implantations Mini-Clamp, le catalogue indique 14 mm au lieu de 15 mm dans le cas d’un élément rectifié avec rayon. La position des plots est cotée depuis les références du montage.

> [!METHODE]
> Dans H7/p6, la majuscule désigne l’alésage et la minuscule la queue du plot. La zone p6 est décalée vers les diamètres supérieurs. L’ajustement serré maintient le plot dans son support et l’épaulement fixe sa cote axiale. Après avoir déterminé le diamètre nominal, vérifier les serrages extrêmes et les efforts de montage.

> [!PIEGE]
> Le numéro 6 de la coupe A–A désigne l’appui de DT15. Le même chiffre repère aussi un article dans le catalogue DT19. Identifier l’organe sur la coupe avant de chercher une référence.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

Les opérations dépendent de l’accès aux surfaces, du type d’outil et de la précision demandée. La gamme vise peu de changements d’outils.

### Q5-1

> [!INDICATION]
> Lister les opérations de DT13 et associer chaque surface à une orientation du montage.

> [!INDICATION]
> Chercher les opérations qui emploient le même outil. Limiter ses rappels tout en gardant l’ordre demi-finition puis finition.

#### Solution

On suit la gamme de référence de DT12–DT13, avec la portée Ø12 H7. Soit A la position horizontale de DT14, qui présente la portée des roulements et les neuf M2 à la broche, et B la position verticale, qui présente le logement du moteur. Basculer le montage de 90° autour du 4ᵉ axe et l’orienter au besoin avec le 5ᵉ axe pour présenter l’axe du logement moteur à la broche. Le bridage de la pièce est conservé. La fraise de demi-finition Ø6 peut travailler en interpolation sur les quatre diamètres sous réserve de portée suffisante et de dégagement du porte-outil.

| Opération | Orientation | Usinage et outil |
|---|---|---|
| 20-01 | A | Demi-finir l’alésage Ø12 avec une fraise brise-copeaux Ø6, R3271.060. |
| 20-02 | B, indexer | Demi-finir l’alésage Ø8 par interpolation, même fraise. Laisser une faible réserve régulière pour l’alésoir. |
| 20-03 | B | Demi-finir les deux diamètres coaxiaux Ø32 et Ø32,5 aux niveaux définis sur la pièce, même fraise. |
| 20-04 | B | Finir l’alésage débouchant Ø8 H7 à l’alésoir machine Ø8, D1950.080. |
| 20-05 | B | Finir l’alésage Ø32 H7 en interpolation, fraise à profil constant Ø10, R3282.100. |
| 20-06 | B | Finir l’alésage Ø32,5 au niveau correspondant, même fraise. |
| 20-07 | A, réindexer | Finir l’alésage Ø12 H7, même fraise à profil constant Ø10. |
| 20-08 | A | Pointer les neuf M2 avec une fraise à pointer Ø3 proposée. Limiter la profondeur de pointage pour que l’empreinte reste compatible avec l’avant-trou Ø1,6. |
| 20-09 | A | Percer les neuf avant-trous au foret Ø1,6 sur 5 mm de profondeur (DT4). |
| 20-10 | A | Tarauder les neuf trous sur 4 mm utiles au taraud machine M2 × 0,4 (DT4). |

Les deux demi-finitions coaxiales sont regroupées. Les six outils sont appelés une seule fois. Les positions et profondeurs sont prises dans le repère pièce transformé lors de l’indexage.

> [!METHODE]
> Une fraise brise-copeaux enlève la matière de demi-finition en laissant une réserve régulière. Pour l’interpolation circulaire, le rayon de la trajectoire du centre de fraise est la moitié de la différence entre les diamètres de l’alésage et de l’outil. L’alésoir finit le Ø8 avec une faible réserve et doit pouvoir déboucher. La fraise brise-copeaux Ø6 proposée a une longueur taillée de 13 mm (DT17). Vérifier cette longueur et les dégagements avant de valider la gamme.

> [!PIEGE]
> Ne pas reprendre à la version métal le pivot intégré de l’étude 2, qui concerne la version plastique. Le magnésium garde les roulements de la géométrie 2 et la portée Ø12 H7 de la gamme de référence, qui s’applique sans changement. Vérifier que les outils conviennent à cette nuance : l’alésoir de DT17 est indiqué pour l’aluminium et le magnésium.

### Q5-2

> [!INDICATION]
> Utiliser le diamètre de l’outil dans la formule de vitesse de coupe. Chercher le nombre de dents sur la ligne de catalogue de la fraise.

> [!INDICATION]
> Distinguer avance par dent et avance par tour. Pour le taraud, retrouver dans DT13 le déplacement axial entraîné par un tour.

#### Solution

Pour un diamètre d’outil $D$ en mm et une vitesse de coupe $V_c$ en m/min, la fréquence $N$ en tr/min vaut

$$
N=\frac{1000V_c}{\pi D}
$$

En fraisage et pour l’alésoir, l’avance $F$ en mm/min s’obtient à partir de l’avance par dent $f_z$ et du nombre de dents $z$.

$$
F=N z f_z
$$

Pour une avance par tour $f$, la relation est

$$
F=Nf
$$

Le foret d’avant-trou du M2 × 0,4 est de diamètre nominal $D_{\mathrm{foret}}\simeq D_{\mathrm{filet}}-p$. On retient **Ø1,6 mm**, ce que confirme le calcul inverse avec la vitesse de coupe et la fréquence fournies. Le taraudage synchronisé avance d’un pas par tour, soit **0,40 mm/tr**.

| Opération | Outil | $V_c$ (m/min) | Avance élémentaire | $N$ (tr/min) | $F$ (mm/min) |
|---|---|---:|---|---:|---:|
| Perçage des neuf avant-trous M2 | Foret **Ø1,6** | 60 | 0,03 mm/tr | 11 930 | 357 |
| Finition Ø8 H7 débouchant | Alésoir Ø8 à 3 dents | 20 | 0,40 mm/dent | 790 | 950 |
| Finition Ø12 H7 | Fraise Ø10 à profil constant R3282.100, 2 dents (DT18) | 200 | 0,068 mm/dent | **6 366** | **866** |
| Taraudage des neuf M2 | Taraud machine M2 × 0,4 | 20 | **0,40 mm/tr** | 3 180 | **1 272** |

Les réglages déjà donnés sur DR10 sont conservés. La fréquence théorique utilise le diamètre de l’outil, donc Ø10 pour la finition de l’alésage Ø12.

> [!METHODE]
> Le facteur 1 000 convertit la vitesse de coupe de mètres en millimètres par minute ; le diamètre est déjà en millimètres. Pour la fraise à deux dents, 0,068 mm/dent donne 0,136 mm/tr. À 6 366 tr/min, on obtient environ 866 mm/min. Pour le taraudage, synchroniser le déplacement axial avec la broche. À 3 180 tr/min, chaque tour avance ici de 0,40 mm, d’où 1 272 mm/min.

## Étude 6 — Comparaison de rentabilité des procédés

Le modèle compare les coûts cumulés d’un même bras métallique. Le volume de vente transforme le seuil exprimé en pièces en un délai.

### Q6-1

> [!INDICATION]
> Classer les données de DR11 selon qu’elles s’appliquent une seule fois ou à chaque pièce produite.

#### Solution

Pour une quantité cumulée $n$ de bras métalliques, on additionne le coût fixe et le produit du coût unitaire par la quantité. Le coût sans la machine 5 axes, en euros, est

$$
\boxed{C_{\mathrm{sans}}(n)=25n}
$$

En imputant une seule fois l’investissement de 120 000 €, on obtient

$$
\boxed{C_{\mathrm{avec}}(n)=120\,000+18n}
$$

> [!METHODE]
> Un coût affine est défini par son ordonnée à l’origine et sa pente. L’origine porte l’investissement. La pente mesure ce que coûte une pièce supplémentaire. Les prix de vente n’interviennent pas dans la comparaison entre deux procédés appliqués au même bras.

### Q6-2

> [!INDICATION]
> Lire les deux coûts à quantité nulle. Choisir une seconde quantité qui fasse tenir les deux droites sur le même repère.

> [!INDICATION]
> Vérifier que la droite de coût unitaire le plus élevé possède aussi la pente la plus grande.

#### Solution

Placer le nombre de pièces en abscisse et le coût total en ordonnée. Pour tracer chaque droite sur DR12, utiliser ses points du tableau. Le tracé indicatif repère les deux pentes et leur croisement.

| Nombre de pièces | Sans 5 axes (€) | Avec 5 axes (€) |
|---:|---:|---:|
| 0 | 0 | 120 000 |
| 6 000 | 150 000 | 228 000 |
| 12 000 | 300 000 | 336 000 |
| 18 000 | 450 000 | 444 000 |
| 24 000 | 600 000 | 552 000 |

```text
Coût (k€)          S sans 5 axes · A avec 5 axes · * voisinage du croisement
 600 |                                                S
     |                                              SS
     |                                            SS AA
     |                                          SSAAA
 500 |                                        S*AA
     |                                      S*A
     |                                    **A
     |                                 A**
 400 |                              AA*S
     |                           AAASS
     |                         AA SS
     |                      AAA SS
 300 |                   AAA  SS
     |                AAA   SS
     |              AA    SS
     |           AAA    SS
 200 |        AAA     SS
     |     AAA      SS
     |  AAA       SS
     |AA        SS
 100 |        SS
     |      SS
     |    SS
     |  SS
   0 |SS
     +-------------------------------------------------
      0           6           12          18          24
                           Quantité (milliers de bras)
```

> [!METHODE]
> Pour reproduire le graphe sur DR12, choisir par exemple une graduation en milliers de pièces et une graduation en milliers d’euros. Deux points du tableau par droite permettent de les tracer à la règle. L’intersection est proche de 17 milliers de pièces et de 430 k€. La Q6-3 précise sa position par le calcul.

### Q6-3

> [!INDICATION]
> Égaliser les deux expressions de coût, puis interpréter le résultat pour un nombre entier de pièces.

> [!INDICATION]
> Ramener les ventes annuelles à une cadence mensuelle et diviser la quantité du seuil par cette cadence.

#### Solution

Avec un coût fixe $I$ et des coûts unitaires $c_{\mathrm{sans}}$ et $c_{\mathrm{avec}}$, l’égalité des coûts donne le seuil théorique

$$
n_\ast=\frac{I}{c_{\mathrm{sans}}-c_{\mathrm{avec}}}
$$

$$
n_\ast=\frac{120\,000}{25-18}
$$

$$
n_\ast\simeq 17\,142{,}86\ \text{bras}
$$

Le croisement se situe à environ **428 571 €**. Le premier nombre entier pour lequel le 5 axes revient moins cher est **17 143 bras**. En supposant une vente régulière de 9 000 stabilisateurs par an à raison d’un bras métallique par stabilisateur, le délai en mois vaut

$$
t_{\mathrm{mois}}=\frac{12n_\ast}{q_{\mathrm{annuelle}}}
$$

$$
t_{\mathrm{mois}}\simeq 22{,}86\ \text{mois}
$$

**L’investissement est récupéré au cours du 23ᵉ mois.** Si le suivi s’effectue par rafales complètes de 1 000 pièces, la première rafale qui dépasse le seuil porte le cumul à 18 000 bras.

> [!METHODE]
> Les 7 € d’économie par bras représentent 63 000 € par an à 9 000 bras par an. Avec un rythme uniforme, le délai en années est aussi le quotient de l’investissement par cette économie annuelle. À deux ans exactement, 18 000 bras ont produit une économie de 126 000 €, supérieure à la somme investie.

> [!PIEGE]
> Le seuil théorique est un point d’intersection et peut être fractionnaire. Pour la première pièce strictement rentable, comparer les coûts aux deux entiers voisins. Le suivi par séries complètes relève d’un autre arrondi, au lot supérieur.

## Bilan

- **Matériaux.** Lire le sens de chaque critère avant d’attribuer des notes. Vérifier séparément une exigence absolue telle que la limite de 40 g. Utiliser les opérations supprimées pour départager les solutions de score comparable.
- **Conception moulée.** Pour une liaison, distinguer guidage, arrêt axial et transmission du couple. Sur un plan de moule, retrouver la direction d’ouverture avant de décider des tiroirs. Sur un fût de vis, contrôler les cotes du fabricant et la régularité des épaisseurs.
- **Préparation d’usinage.** Repérer les contacts de mise en position avant le bridage. Grouper par outil chaque fois que l’accès est permis. Vérifier les unités et utiliser le diamètre de l’outil pour calculer la fréquence de rotation.
- **Rentabilité.** Construire les coûts totaux avec un terme fixe et un coût unitaire. Interpréter le croisement comme un nombre de pièces puis comme une durée à une cadence donnée.

Sur un autre dossier, reprendre la chaîne de cotes d’un pivot en Q2-1, la lecture de deux coupes de moule en Q3-1, le montage isostatique en Q4-3 et le calcul d’une avance en Q5-2. Sur cette épreuve, comparer ses propres croquis aux vues d’origine et vérifier qu’une même surface conserve le même rôle d’une vue à l’autre.
