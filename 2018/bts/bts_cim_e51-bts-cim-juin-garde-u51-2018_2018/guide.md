# BTS CIM — e51 bts cim juin — garde u51 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/60b66f9fb0cdb38069c7156b79ac9edf1991ac13#diff-8338a7b61c6a478f96a3b514d22695c19f0792482c4e8812576adc0cc9ec04d8) |

## Présentation du sujet

La sous-épreuve E51 « Conception détaillée – Pré-industrialisation » du BTS Conception et industrialisation en microtechniques, session 2018, dure 4 heures, coefficient 2. La calculatrice est autorisée et aucun document n'est autorisé. Le dossier Travail demandé (TD1 à TD4), le Dossier technique (DT1 à DT20) et les Documents réponses (DR1 à DR12) portent le code 18-CDE5PI-ME1 indiqué sur la garde. Les documents réponses sont à rendre, y compris ceux laissés vierges.

Le bras de tangage relie le support du téléphone au moteur de tangage. Pour la version métallique, l'étude organise les reprises du brut injecté sur une machine 5 axes. Pour la version plastique, elle adapte les assemblages et les formes à l'injection. Les six études combinent lecture de plans, choix technologiques, dessin et calcul. Les réponses graphiques ci-dessous précisent les tracés, cotes et couleurs à reporter sur les DR.

Pour gérer les quatre heures, repérer d'abord dans le TD les renvois aux DT et DR. Les études 1 et 6 donnent des résultats rapides à partir d'un tableau ou de données chiffrées. Prendre davantage de temps pour les coupes et la perspective des études 2 à 4. En étude 5, relever les diamètres finis avant d'assigner les outils et relever le nombre de dents avant de calculer les avances.

## Étude 1 — Choix d'un matériau pour chacune des versions métallique et plastique

Les diagrammes DT7 à DT9 permettent de classer les matériaux par propriété. Le DT3 donne les priorités de conception et le DT12 indique ce qui reste à fabriquer ou à assembler pour chaque matériau.

### Q1-1

> [!INDICATION]
> Pour chaque ligne du DR2, repérez l'ordonnée du diagramme correspondant dans le DT7, DT8 ou DT9. Faites deux classements, un pour les alliages et un pour les plastiques.

> [!INDICATION]
> Pour quelle propriété la meilleure note revient-elle aux ordonnées les plus basses ? Conservez les ex æquo lorsque les performances sont comparables.

#### Solution

Le DR2 classe séparément les quatre alliages (notes de 1 à 4) et les deux plastiques (notes de 1 à 2). On favorise une masse volumique faible et, pour les trois autres critères, une performance élevée. Les notes peuvent être identiques sur une ligne.

| Critère | Titane | Zinc | Magnésium | Aluminium | PA | ABS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Total** | **8** | **12** | **12** | **10** | **7** | **7** |

> [!METHODE]
> Le prix en abscisse aide à lire les diagrammes mais DR2 ne lui donne aucune ligne. Le tableau compare des rangs, ce qui explique par exemple que la meilleure note de coulabilité puisse être partagée en version plastique alors que l'échelle métallique est différente.

### Q1-2

> [!INDICATION]
> Repérez les ex æquo au total, puis relisez la colonne de la géométrie 2 au DT12.

> [!INDICATION]
> Comparez le gain de fabrication à la priorité d'allègement du DT3. Pour les plastiques, identifiez le procédé qui simplifie aussi l'assemblage.

#### Solution

**Version métal — alliage de magnésium.** Le magnésium et le zinc obtiennent 12 points. Le DT12 prévoit avec le zinc une liaison pivot intégrée pour la géométrie 2, ce qui économise la reprise correspondante. Le magnésium exige la reprise des quatre géométries et présente la masse volumique la plus faible. On le retient en donnant la priorité à l'allègement demandé au DT3. Le respect de la limite de 40 g se vérifie sur la géométrie retenue, à partir de son volume.

**Version plastique — polyamide (PA).** L'ABS et le PA obtiennent 7 points. Pour le PA, le DT12 prévoit explicitement un pivot intégré au bras, qui permet de supprimer les roulements de la géométrie 2. Les avant-trous et le surmoulage des éléments du moteur suivent les mêmes principes pour les deux plastiques.

> [!METHODE]
> Les notes servent à présélectionner. Le tableau de procédé départage ensuite les candidats en exposant les conséquences concrètes. Pour quantifier un seuil de masse, il faudrait multiplier la masse volumique de la nuance par le volume du bras retenu. Pour une même géométrie, le matériau de masse volumique inférieure donne le bras le plus léger.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

Le système de serrage doit transmettre le mouvement de la molette à la spirale et tourner par rapport au bras. Pour un insert surmoulé, les formes noyées assurent l'immobilisation. Pour une pièce injectée, des épaisseurs régulières, des dépouilles et des congés facilitent la fabrication.

### Q2-1

> [!INDICATION]
> Sur DR3, suivez le chemin du couple de la molette à la spirale et le chemin de l'effort de la vis. Identifiez l'interface qui doit continuer à tourner.

> [!INDICATION]
> Quels volumes peuvent être réunis en une seule pièce injectée ? Autour du bras, repérez les deux contacts axiaux qui risqueraient de freiner la rotation.

#### Solution

Intégrer à la molette injectée un tourillon coaxial qui traverse l'alésage du bras. Son extrémité reprend le méplat de la spirale existante et l'entraîne lorsque la molette tourne. Une seule vis auto-formeuse, introduite du côté de la spirale dans l'avant-trou axial du tourillon, plaque la spirale sur l'épaulement du tourillon.

| À reporter en coupe sur DR3 | Représentation |
| --- | --- |
| Guidage et surfaces à colorier | Portée cylindrique extérieure du tourillon et alésage correspondant du bras, en ajustement glissant. |
| Jeu axial côté spirale | Espace entre la face inférieure de la spirale et la face supérieure du bras. |
| Jeu axial côté molette | Espace entre la face supérieure de la molette et la face inférieure du bras. |
| Molette injectée | Tourillon et molette d'une seule pièce. Prévoir un évidement accessible dans le sens du démoulage, avec dépouille et raccords arrondis. |

**La molette et la spirale tournent ensemble dans le bras.** L'épaulement reprend l'effort de la vis et les jeux laissent la rotation libre. Le tourillon intégré remplace l'axe de verrouillage séparé et le guidage direct remplace les roulements.

Schéma axial de principe à reporter sur la coupe, avec les surfaces de guidage se faisant face autour du tourillon.

```text
                   tête de l'unique vis
                            |
                     spirale inchangée
                   jeu côté spirale
                   ┌────────┴────────┐
              bras │   tourillon     │ bras
                   └────────┬────────┘
                   jeu côté molette
               molette et tourillon solidaires
```

> [!METHODE]
> Le méplat transmet le couple, la vis retient la spirale et la portée cylindrique guide la rotation. Vérifiez à part le serrage de la vis et le jeu du pivot. La distance entre les deux faces tournantes encadrant le bras laisse une réserve axiale au montage.

### Q2-2

> [!INDICATION]
> Dans la zone cerclée du DR4, imaginez une section qui s'oppose à la rotation et des surfaces capables de retenir l'insert dans les deux sens axiaux.

> [!INDICATION]
> Dans la vue de face, relevez la position angulaire de la butée. Demandez-vous comment le moule reproduira cette orientation à chaque injection.

#### Solution

**Surmouler la partie d'ancrage de l'axe métallique.** Prévoir sur cette partie une gorge annulaire dont les deux flancs sont emprisonnés dans le plastique pour arrêter la translation axiale dans les deux sens. Ajouter un méplat sur une portion noyée adjacente pour que le plastique s'oppose à la rotation autour de l'axe. La matière qui entoure la portée noyée assure le centrage et s'oppose au basculement.

| Vue du DR4 | Éléments à dessiner et à repérer |
| --- | --- |
| Coupe axiale | Bras hachuré en prise dans la gorge et autour de l'ancrage. Portées du moteur et face d'appui axial laissées dégagées. |
| Vue de face | Méplat de la zone noyée. Profil de la butée de limitation de battement conservé à l'orientation $\alpha$ du dessin. |
| Perspective de l'axe seul | Cylindres étagés coaxiaux, flancs de la gorge, méplat et profil de butée. Légender le guidage radial, l'appui axial, le blocage en translation, le blocage en rotation et la butée angulaire. |

Le logement d'insert dans le moule centre l'axe, fixe sa position axiale et l'indexe avant l'injection pour conserver le calage de la butée.

> [!METHODE]
> Dans la perspective, séparez visuellement la partie noyée et les surfaces apparentes. Les deux flancs de gorge ont des normales axiales opposées. Le profil non circulaire crée une réaction tangentielle lorsqu'un couple sollicite l'axe. Le moteur conserve ses surfaces de guidage et d'appui.

### Q2-3

> [!INDICATION]
> Repérez sur le DR5 les axes des deux fûts. Lequel reçoit la vis et lequel participe au guidage du serrage du téléphone ?

> [!INDICATION]
> À partir du diamètre nominal choisi dans le catalogue, relevez les rapports qui donnent l'avant-trou, le lamage, l'encombrement et la profondeur d'implantation. Sur le grand fût, dissociez la zone de guidage et les formes à démouler.

#### Solution

**Géométrie 1.** Choisir une vis auto-formeuse de type 14, de diamètre nominal $d_1$ de 1,4 mm. Les dimensions du fût résultent du DT16.

| Cote | Règle du fabricant | Valeur retenue |
| --- | --- | ---: |
| Diamètre extérieur du fût $d_0$ | $2d_1$ | 2,80 mm |
| Diamètre du lamage de centrage $d_E$ | $d_1$ | 1,40 mm |
| Diamètre d'avant-trou $d_b$ | $0{,}8d_1$ | 1,12 mm |
| Hauteur d'implantation $t_e$ | $2d_1$ | 2,80 mm |
| Profondeur du lamage | 0,3 à 0,4 fois $d_1$ | 0,56 mm |
| Épaisseur de matière sous le fond de l'avant-trou | $0{,}5d_1$ | 0,70 mm |

Un passage de 1,50 mm dans la pièce rapportée satisfait la condition de passage du DT16. La longueur de vis se choisit selon l'épaisseur traversée et l'engagement dans le fût. En coupe A–A du DR5, dessiner seulement le petit fût de vis situé à côté de l'alésage central, avec avant-trou borgne, lamage d'entrée, congé à la base et raccordement au fond mince.

**Géométrie 2.** Représenter le gros fût autour de l'alésage du système de serrage. Conserver une portée cylindrique fonctionnelle pour le guidage glissant défini en Q2-1. Dépouiller l'extérieur du fût dans le sens de démoulage (2° pour cette proposition). En vue de dessus, le raccorder au bras par trois nervures espacées de 120°, avec des congés au pied. Dessiner des parois nominales de 1 à 2 mm et évider les zones épaisses.

> [!PIEGE]
> Sur le DR5, le diamètre de passage de la pièce rapportée se distingue du diamètre d'avant-trou. Le premier laisse entrer la vis, le second donne assez de matière pour former le filet. Le lamage centre l'engagement. Choisissez la longueur de vis après avoir vérifié l'implantation utile et la réserve au fond du trou.

> [!METHODE]
> Sur la coupe, dessinez la dépouille sur la face extérieure du grand fût et gardez une zone de guidage cylindrique compatible avec le tourillon de la molette. En vue de dessus, disposez les nervures autour du fût. Leur raccordement progressif et leurs congés limitent les concentrations de contraintes et les amas de matière.

## Étude 3 — Représentation d'une solution constructive d'injection métal

Une pièce injectée doit pouvoir se séparer des empreintes dans la direction d'ouverture. Lorsqu'un détail retient la pièce suivant cette direction, un tiroir se retire suivant un autre axe avant l'éjection.

### Q3-1

> [!INDICATION]
> Comparez l'empreinte fixe et l'empreinte mobile dans les coupes du DT11. Reportez la direction d'ouverture et la trace de leur séparation dans chaque vue du DR6.

> [!INDICATION]
> Cherchez les volumes qui accrochent dans la direction d'ouverture. Associez à chacun un sens de déplacement et placez les éjecteurs là où le bras peut recevoir leur effort.

#### Solution

Retenir le partage des DT9 à DT11. En face et en profil (première rangée du DR6), le trait du plan de joint passe par l'axe du logement circulaire du moteur. La partie fixe est sous le joint dans ces deux vues et au-dessus du joint dans les coupes retournées de la dernière rangée. Reporter les tracés suivants.

| Repère à porter sur le DR6 | Solution |
| --- | --- |
| Rouge | Surfaces obtenues par la demi-empreinte 1 et l'insert de fond de la partie fixe. |
| Vert | Surfaces obtenues par la demi-empreinte 2 et le noyau central mobile. Représenter en vert la broche axiale proposée, solidaire de ce noyau pour former l'avant-trou du fût central. |
| Bleu | Plan de joint et zones en contre-dépouille. Le logement du moteur se dégage par un tiroir longitudinal à commande mécanique, porté par le côté mobile dans la disposition du DT10. Le détail latéral oblong se dégage par le tiroir transversal à commande hydraulique. Flécher ces deux directions de retrait en perspective. |
| Noir | Éjecteurs parallèles à l'ouverture, portés par la partie mobile, avec des touches réparties sur les bossages et zones rigides autour du noyau et du contour. |
| Seuil d'injection proposé | Seuil latéral au joint, sur le flanc opposé à la rainure, près du raccord entre le bras étroit et le plateau. L'attaque débouche sur une zone accessible à l'ébarbage, hors des portées et des surfaces de référence. |

Au démoulage, dégager le tiroir transversal, ouvrir le moule avec retrait du tiroir longitudinal, puis éjecter le bras maintenu du côté mobile.

> [!METHODE]
> Commencez par la vue de face du logement moteur puis projetez le niveau de son axe sur le profil. Dans les coupes, reconnaissez le fond d'empreinte du côté fixe et le noyau du côté mobile en comparant les contours au DT11. En plan, la pointe des éjecteurs se place sur la pièce, tandis que la perspective sert à indiquer leur direction.

> [!PIEGE]
> Sur la vue de face, la broche longitudinale qui participe au logement du moteur se dégage avec le tiroir. La broche de l'alésage du fût central suit l'ouverture principale si elle est implantée dans le noyau mobile. Laissez aux deux tiroirs assez de course avant de commander les éjecteurs.

## Étude 4 — Définition du montage d'usinage 5 axes

Dans une mise en position 3–2–1, le plan primaire bloque une translation et deux rotations, les deux appuis latéraux bloquent une translation et la dernière rotation, et la butée terminale bloque la dernière translation. Les brides maintiennent le contact avec ces références.

### Q4-1

> [!INDICATION]
> Relevez la saillie des plots dans le DT15 et comparez-la aux hauteurs des butées dans le DT19. Observez la forme du flanc et le nombre de contacts requis.

#### Solution

**Deux butées fixes simples hautes 25-115** assurent les contacts latéraux 4 et 5 du DT15. Leur hauteur de bridage de 7,5 mm permet d'atteindre le flanc de la pièce surélevée de 3 mm par les plots. Le flanc rectiligne permet d'utiliser des butées fixes. Une butée double haute 25-120 convient si ses deux touches coïncident avec les appuis prévus. Les butées orientables 25-125 et 25-130 ne sont pas retenues : le flanc est rectiligne et les deux appuis fixes suffisent, sans réglage d'orientation.

> [!METHODE]
> Les appuis 4 et 5 doivent être écartés le long du flanc pour définir de façon stable l'orientation dans le plan. La version haute se sélectionne par sa hauteur de bridage dans le catalogue. La variante double suppose que l'écartement de ses touches convient à la surface disponible.

### Q4-2

> [!INDICATION]
> Dans le DT20, comparez la hauteur accessible par les deux crampons à la position du flanc sur les plots. Repérez le mouvement de la touche quand on actionne l'excentrique.

#### Solution

**Crampon plaqueur à excentrique et à fourreau haut 25-215**, de hauteur de bridage 7,5 mm (DT20). Cette hauteur atteint la pièce sur les plots d'appui plan de 3 mm. L'excentrique applique la pièce contre les butées et la plaque sur ses appuis.

> [!METHODE]
> Au dessin, fléchez l'effort vers les faces de référence. L'excentrique donne la course de serrage et la touche exerce un effet de plaquage. La hauteur de bridage du catalogue est mesurée à partir du plan de montage.

### Q4-3

> [!INDICATION]
> Identifiez les coupes A–A, B–B et C–C du DR8. Tracez chaque contact avec la pièce avant de dessiner la fixation correspondante dans le montage.

> [!INDICATION]
> Relevez les cotes des logements dans les encarts de montage des DT19 et DT20. Pour chaque plot, choisissez un ajustement entre sa tige et son logement.

#### Solution

| Zone du DR8 | Représentation et cotation proposées |
| --- | --- |
| Plot d'appui plan, coupe B–B | Plot cylindrique épaulé, tige montée dans la semelle en H7/m6, tête à face plane. Coter une saillie de 3 mm et aligner les faces des trois plots dans le même plan. |
| Butée 6, coupe A–A | Plot épaulé, emmanché en H7/m6 dans le support vertical, face d'appui tournée vers le bras et normale à la direction de mise en butée. |
| Butée fixe 25-115, coupe C–C | Corps posé sur la semelle, touche vers la pièce. Deux vis spéciales M4 avec portées de positionnement Ø4,2 H7 sur une profondeur de 3,5 mm, taraudages M4 sur 12 mm, entraxe 18 ± 0,01 mm. Coter le recul nominal de 15 mm entre la ligne des axes de fixation et la face de contact (DT19). |
| Crampon plaqueur 25-215, coupe B–B | Fourreau dans un logement Ø12 H7 de profondeur minimale 18,5 mm. Coter 15 mm entre l'axe du logement et la face de la pièce à serrer. Orienter la touche vers la pièce, du côté opposé aux butées (DT20). |

Les plots et butées matérialisent **trois appuis primaires, deux appuis latéraux et une butée longitudinale**. Les crampons maintiennent ces contacts pendant l'usinage.

> [!METHODE]
> Pour la mise en position, partez du plan commun aux trois têtes de plots, puis du bord appuyé sur les touches 4 et 5, puis de la face en contact avec le plot 6. Les cotes de fixation des brides se construisent à partir de ces surfaces. H7/m6 est un ajustement de transition à vérifier pour le diamètre retenu et le maintien voulu du plot. Les valeurs nominales des tiges dépendent du dimensionnement du support.

## Étude 5 — Avant-projet d'usinage de la phase 20 « version métal »

Les surépaisseurs d'injection du DT6 laissent de la matière pour la reprise. L'avant-projet distingue l'enlèvement de matière en demi-finition et l'obtention de la cote définitive en finition. L'indexage peut présenter un deuxième axe d'usinage sur le même montage.

### Q5-1

> [!INDICATION]
> Listez, à partir du DT13, les trous et les alésages. Pour chacun, séparez la préparation de la finition et repérez sa direction d'accès.

> [!INDICATION]
> Cherchez un outil de demi-finition qui puisse servir à deux orientations et regroupez les opérations des deux grands diamètres. Vérifiez que chaque finition vient après la préparation correspondante.

#### Solution

Garder le bras sur le montage de reprise. On appelle A l'orientation d'accès aux trous M2 et à la portée Ø12, et B l'orientation d'accès au logement moteur. Les profondeurs de perçage et de taraudage sont respectivement de 5 mm et 4 mm (DT4).

| Opération | Zone et opération | Outil | Outil / orientation |
| --- | --- | --- | --- |
| 20-01 | Pointage des neuf trous M2 | Foret à pointer Ø4 | Montage en A |
| 20-02 | Perçage des neuf avant-trous | Foret Ø1,6 | Changement d'outil, A |
| 20-03 | Taraudage des neuf trous | Taraud machine M2 × 0,4 | Changement d'outil, A |
| 20-04 | Demi-finition de la portée des roulements Ø12 H7 | Fraise brise-copeaux Ø6 | Changement d'outil, A |
| 20-05 | Demi-finition de la portée de l'axe moteur Ø8 H7 | Même fraise Ø6 | Indexage de A vers B |
| 20-06 | Demi-finition des alésages Ø32 H7 et Ø32,5 du logement moteur | Fraise brise-copeaux Ø20 | Changement d'outil, B |
| 20-07 | Finition de la portée de l'axe Ø8 H7 | Alésoir machine Ø8, D1950.080 | Changement d'outil, B |
| 20-08 | Finition des alésages Ø32 H7 et Ø32,5 du logement moteur | Fraise à profil constant Ø20, R3282.200 | Changement d'outil, B |
| 20-09 | Finition de la portée Ø12 H7 | Fraise à profil constant Ø10, R3282.100 | Changement d'outil, indexage de B vers A |
| 20-10 | Ligne disponible | — | — |

> [!METHODE]
> En A, l'axe de la broche est aligné sur la portée des roulements et le montage présente la face des taraudages. En B, le diviseur présente le logement du moteur. Grouper les deux grands alésages par outil permet de traiter les deux diamètres par des trajectoires différentes, avec la même fraise et le même réglage d'orientation.

> [!PIEGE]
> Un taraudage M2 se prépare par un avant-trou de diamètre inférieur à 2 mm. En demi-finition, laissez une réserve pour la fraise à profil constant ou l'alésoir qui donnera la cote H7.

### Q5-2

> [!INDICATION]
> Écrivez d'abord la relation entre vitesse de coupe, fréquence de rotation et diamètre de l'outil. Utilisez la même relation pour remonter au diamètre du foret.

> [!INDICATION]
> Pour la fraise, cherchez le nombre de dents dans la ligne de son diamètre au DT18. Pour le taraud, demandez-vous de combien le filet progresse à chaque tour.

#### Solution

Pour un diamètre d'outil $D$ en mm et une vitesse de coupe $V_c$ en m/min, la rotation $N$ est en tr/min.

$$N=\frac{1\,000\,V_c}{\pi D}$$

L'avance $F$ en mm/min se calcule avec l'avance par tour $f$ ou avec l'avance par dent $f_z$ et le nombre de dents $z$.

$$F=Nf$$

$$F=Nzf_z$$

Pour le foret, le diamètre déduit de la vitesse et de la rotation données vaut environ 1,60 mm.

$$D=\frac{1\,000\times 60}{\pi\times 11\,930}$$

Pour la fraise à profil constant Ø10, le catalogue DT18 donne **deux dents** (R3282.100).

$$N=\frac{1\,000\times 200}{\pi\times 10}$$

$$N\approx 6\,366\ \text{tr/min}$$

$$F\approx 6\,366\times 2\times 0{,}068\ \text{mm/min}$$

$$F\approx 866\ \text{mm/min}$$

Le taraud M2 avance d'un pas de 0,40 mm à chaque tour.

$$F=3\,180\times 0{,}40\ \text{mm/min}$$

| Opération | Outil | $V_c$ (m/min) | Avance unitaire | $N$ (tr/min) | $F$ (mm/min) |
| --- | --- | ---: | --- | ---: | ---: |
| Avant-trous M2 | Foret Ø1,6 | 60 | 0,03 mm/tr | 11 930 | 357 (DR10) |
| Finition Ø8 H7 | Alésoir machine Ø8, 3 dents | 20 | 0,40 mm/dent | 790 | 950 (DR10) |
| Finition Ø12 H7 | Fraise à profil constant Ø10, 2 dents | 200 | 0,068 mm/dent | **6 366** | **866** |
| Taraudages M2 | Taraud machine M2 × 0,4 | 20 | **0,40 mm/tr** | 3 180 | **1 272** |

> [!METHODE]
> Le facteur 1 000 convertit les mètres en millimètres. Au fraisage, multiplier l'avance par dent par le nombre de dents donne une avance par tour. Au taraudage synchronisé, utiliser directement le pas comme avance par tour. Avec les deux dents du Ø10, un tour correspond donc à 0,136 mm d'avance.

## Étude 6 — Comparaison de rentabilité des procédés

Un coût à investissement initial et coût unitaire constant se représente par une droite. Son ordonnée à l'origine représente le coût fixe et sa pente représente le coût marginal par pièce.

### Q6-1

> [!INDICATION]
> Pour chaque procédé, séparez ce qui est dépensé avant la première pièce et ce qui est payé à chaque pièce produite.

#### Solution

Pour $n$ bras de tangage métalliques produits, le DR11 donne les coûts cumulés en euros.

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{\mathrm{avec}}(n)=120\,000+18n}$$

> [!METHODE]
> Le terme fixe est déboursé une seule fois. Le coût unitaire du DR11 multiplie donc le cumul des pièces, y compris quand elles sont produites en plusieurs rafales.

### Q6-2

> [!INDICATION]
> Pour chacune des équations, calculez les coûts pour une série nulle et pour une série importante. Choisissez une échelle de DR12 qui permette de voir le croisement.

#### Solution

Abscisse en pièces et ordonnée en euros. Relier les points d'une même colonne de coûts pour tracer la droite correspondante sur DR12.

| Nombre de pièces | A — Sans 5 axes (€) | B — Avec 5 axes (€) |
| ---: | ---: | ---: |
| 0 | 0 | 120 000 |
| 5 000 | 125 000 | 210 000 |
| 10 000 | 250 000 | 300 000 |
| 15 000 | 375 000 | 390 000 |
| 20 000 | 500 000 | 480 000 |

Tracé schématique, avec croisement marqué par X.

```text
Coût (k€)
500 |                                        A
    |                                      AB
450 |                                    AB
    |                                  X
400 |                               BA
    |                            B A
350 |                          B A
    |                       B  A
300 |                    B   A
    |                 B    A
250 |              B     A
    |            B     A
200 |         B      A
    |      B       A
150 |   B        A
    |B         A
100 |        A
    |      A
 50 |    A
    |  A
  0 |A
    +---------+---------+---------+---------+
    0         5        10        15        20  (milliers de pièces)
```

> [!METHODE]
> Les deux points d'une même droite déterminent son tracé. L'ordonnée de départ de B permet d'identifier l'investissement et A croît plus vite. On peut graduer l'abscisse en milliers de pièces et l'ordonnée en milliers d'euros. Le tableau permet de placer le point de départ de B à 120 k€ et de vérifier le tracé près de 17 000 pièces.

### Q6-3

> [!INDICATION]
> Écrivez l'égalité qui caractérise l'intersection, puis isolez le nombre de pièces. Comparez le résultat théorique aux quantités entières qui l'encadrent.

> [!INDICATION]
> Convertissez la vente annuelle en cadence mensuelle. Chaque stabilisateur absorbe une pièce de la série étudiée.

#### Solution

Au croisement des deux droites, l'économie de 7 € par pièce couvre l'investissement.

$$7n_*=120\,000$$

$$n_*=\frac{120\,000}{7}$$

$$n_*\approx 17\,142{,}86\ \text{pièces}$$

**La première quantité entière avantageuse pour le 5 axes est 17 143 pièces.** Les deux coûts valent environ 428 571 € au croisement. Avec un bras par stabilisateur et une cadence moyenne de 9 000 unités par an, la production moyenne mensuelle est de 750 pièces.

$$t_*=\frac{120\,000}{7\times 750}\ \text{mois}$$

$$\boxed{t_*\approx 22{,}9\ \text{mois}}$$

L'investissement est donc récupéré au cours du 23e mois à cette cadence.

> [!METHODE]
> À 17 142 pièces, l'économie brute atteint 119 994 €, encore sous l'investissement. À 17 143 pièces, elle atteint 120 001 €. Si l'atelier ne compare que des cumuls de rafales complètes de 1 000 pièces, le premier cumul favorable est de 18 000 pièces. Le délai calculé à partir du débit moyen répond à la question du DR12.

## Bilan

- **Choix du matériau.** Savoir lire une famille sur un diagramme et convertir ses performances en rangs. Vérifier ensuite ce que changer de matériau implique pour les reprises, les roulements et la masse.
- **Injection et montage.** Revoir la distinction entre un guidage et un encastrement, les contraintes de dépouille et les formes d'ancrage d'un insert. Les mêmes réflexes servent à analyser un noyau, un tiroir et les points d'éjection d'un moule.
- **Usinage.** S'entraîner à retrouver les trois plans de mise en position, à placer les fixations des brides et à organiser les outils par orientation. Les calculs de rotation et d'avance se réutilisent dès que le diamètre, le nombre de dents et les unités sont identifiés.
- **Rentabilité.** À partir de deux devis, identifier la différence de coût variable, égaler les coûts cumulés et convertir le nombre de pièces en temps à l'aide d'une cadence.

Pour reprendre l'épreuve sur les DR, dessiner en premier le guidage de la molette, la butée orientée de l'insert et les appuis 1 à 6. Vérifier ensuite que le sens du démoulage, celui des efforts de serrage et les accès d'outil restent compatibles avec les vues.
