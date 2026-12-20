# BTS CIM — e51 bts cim juin — garde u51 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/60b66f9fb0cdb38069c7156b79ac9edf1991ac13#diff-38a7dff64c1040df2a4e7d3ecdd6f619351fa0c12bb130da72abc20624368b5c) |

## Présentation du sujet

La sous-épreuve E51 « Conception détaillée – Pré-industrialisation » du BTS Conception et industrialisation en microtechniques, session 2018, dure 4 heures, coefficient 2. La calculatrice est autorisée et aucun document n'est autorisé. Le dossier Travail demandé (TD1 à TD4), le Dossier technique (DT1 à DT20) et les Documents réponses (DR1 à DR12) portent le code 18-CDE5PI-ME1 indiqué sur la garde. Les documents réponses sont à rendre, y compris ceux laissés vierges.

Les six études portent sur le bras de tangage d'un stabilisateur de téléphone, proposé en métal et en plastique. Elles abordent le choix du matériau, l'adaptation de l'assemblage au plastique injecté, le moule d'injection métal, le montage de reprise, la phase d'usinage et sa rentabilité.

## Étude 1 — Choix d'un matériau pour chacune des versions métallique et plastique

### Q1-1

#### Solution

Le DR2 classe séparément les quatre alliages (notes de 1 à 4) et les deux plastiques (notes de 1 à 2). On favorise une masse volumique faible et, pour les trois autres critères, une performance élevée. Les notes peuvent être identiques sur une ligne.

| Critère | Titane | Zinc | Magnésium | Aluminium | PA | ABS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Total** | **8** | **12** | **12** | **10** | **7** | **7** |

### Q1-2

#### Solution

**Version métal — alliage de magnésium.** Le magnésium et le zinc obtiennent 12 points. Le DT12 prévoit avec le zinc une liaison pivot intégrée pour la géométrie 2, ce qui économise la reprise correspondante. Le magnésium exige la reprise des quatre géométries et présente la masse volumique la plus faible. On le retient en donnant la priorité à l'allègement demandé au DT3. Le respect de la limite de 40 g se vérifie sur la géométrie retenue, à partir de son volume.

**Version plastique — polyamide (PA).** L'ABS et le PA obtiennent 7 points. Pour le PA, le DT12 prévoit explicitement un pivot intégré au bras, qui permet de supprimer les roulements de la géométrie 2. Les avant-trous et le surmoulage des éléments du moteur suivent les mêmes principes pour les deux plastiques.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

### Q2-1

#### Solution

Intégrer à la molette injectée un tourillon coaxial qui traverse l'alésage du bras. Son extrémité reprend le méplat de la spirale existante et l'entraîne lorsque la molette tourne. Une seule vis auto-formeuse, introduite du côté de la spirale dans l'avant-trou axial du tourillon, plaque la spirale sur l'épaulement du tourillon.

| À reporter en coupe sur DR3 | Représentation |
| --- | --- |
| Guidage et surfaces à colorier | Portée cylindrique extérieure du tourillon et alésage correspondant du bras, en ajustement glissant. |
| Jeu axial côté spirale | Espace entre la face inférieure de la spirale et la face supérieure du bras. |
| Jeu axial côté molette | Espace entre la face supérieure de la molette et la face inférieure du bras. |
| Molette injectée | Tourillon et molette d'une seule pièce. Prévoir un évidement accessible dans le sens du démoulage, avec dépouille et raccords arrondis. |

**La molette et la spirale tournent ensemble dans le bras.** L'épaulement reprend l'effort de la vis et les jeux laissent la rotation libre. Le tourillon intégré remplace l'axe de verrouillage séparé et le guidage direct remplace les roulements.

### Q2-2

#### Solution

**Surmouler la partie d'ancrage de l'axe métallique.** Prévoir sur cette partie une gorge annulaire dont les deux flancs sont emprisonnés dans le plastique pour arrêter la translation axiale dans les deux sens. Ajouter un méplat sur une portion noyée adjacente pour que le plastique s'oppose à la rotation autour de l'axe. La matière qui entoure la portée noyée assure le centrage et s'oppose au basculement.

| Vue du DR4 | Éléments à dessiner et à repérer |
| --- | --- |
| Coupe axiale | Bras hachuré en prise dans la gorge et autour de l'ancrage. Portées du moteur et face d'appui axial laissées dégagées. |
| Vue de face | Méplat de la zone noyée. Profil de la butée de limitation de battement conservé à l'orientation $\alpha$ du dessin. |
| Perspective de l'axe seul | Cylindres étagés coaxiaux, flancs de la gorge, méplat et profil de butée. Légender le guidage radial, l'appui axial, le blocage en translation, le blocage en rotation et la butée angulaire. |

Le logement d'insert dans le moule centre l'axe, fixe sa position axiale et l'indexe avant l'injection pour conserver le calage de la butée.

### Q2-3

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

## Étude 3 — Représentation d'une solution constructive d'injection métal

### Q3-1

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

## Étude 4 — Définition du montage d'usinage 5 axes

### Q4-1

#### Solution

**Deux butées fixes simples hautes 25-115** assurent les contacts latéraux 4 et 5 du DT15. Leur hauteur de bridage de 7,5 mm permet d'atteindre le flanc de la pièce surélevée de 3 mm par les plots. Le flanc rectiligne permet d'utiliser des butées fixes. Une butée double haute 25-120 convient si ses deux touches coïncident avec les appuis prévus. Les butées orientables 25-125 et 25-130 ne sont pas retenues : le flanc est rectiligne et les deux appuis fixes suffisent, sans réglage d'orientation.

### Q4-2

#### Solution

**Crampon plaqueur à excentrique et à fourreau haut 25-215**, de hauteur de bridage 7,5 mm (DT20). Cette hauteur atteint la pièce sur les plots d'appui plan de 3 mm. L'excentrique applique la pièce contre les butées et la plaque sur ses appuis.

### Q4-3

#### Solution

| Zone du DR8 | Représentation et cotation proposées |
| --- | --- |
| Plot d'appui plan, coupe B–B | Plot cylindrique épaulé, tige montée dans la semelle en H7/m6, tête à face plane. Coter une saillie de 3 mm et aligner les faces des trois plots dans le même plan. |
| Butée 6, coupe A–A | Plot épaulé, emmanché en H7/m6 dans le support vertical, face d'appui tournée vers le bras et normale à la direction de mise en butée. |
| Butée fixe 25-115, coupe C–C | Corps posé sur la semelle, touche vers la pièce. Deux vis spéciales M4 avec portées de positionnement Ø4,2 H7 sur une profondeur de 3,5 mm, taraudages M4 sur 12 mm, entraxe 18 ± 0,01 mm. Coter le recul nominal de 15 mm entre la ligne des axes de fixation et la face de contact (DT19). |
| Crampon plaqueur 25-215, coupe B–B | Fourreau dans un logement Ø12 H7 de profondeur minimale 18,5 mm. Coter 15 mm entre l'axe du logement et la face de la pièce à serrer. Orienter la touche vers la pièce, du côté opposé aux butées (DT20). |

Les plots et butées matérialisent **trois appuis primaires, deux appuis latéraux et une butée longitudinale**. Les crampons maintiennent ces contacts pendant l'usinage.

## Étude 5 — Avant-projet d'usinage de la phase 20 « version métal »

### Q5-1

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

### Q5-2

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

## Étude 6 — Comparaison de rentabilité des procédés

### Q6-1

#### Solution

Pour $n$ bras de tangage métalliques produits, le DR11 donne les coûts cumulés en euros.

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{\mathrm{avec}}(n)=120\,000+18n}$$

### Q6-2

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

### Q6-3

#### Solution

Au croisement des deux droites, l'économie de 7 € par pièce couvre l'investissement.

$$7n_*=120\,000$$

$$n_*=\frac{120\,000}{7}$$

$$n_*\approx 17\,142{,}86\ \text{pièces}$$

**La première quantité entière avantageuse pour le 5 axes est 17 143 pièces.** Les deux coûts valent environ 428 571 € au croisement. Avec un bras par stabilisateur et une cadence moyenne de 9 000 unités par an, la production moyenne mensuelle est de 750 pièces.

$$t_*=\frac{120\,000}{7\times 750}\ \text{mois}$$

$$\boxed{t_*\approx 22{,}9\ \text{mois}}$$

L'investissement est donc récupéré au cours du 23e mois à cette cadence.

## Bilan

Le bras léger conduit à retenir un alliage de magnésium pour le métal et un polyamide à pivot intégré pour le plastique. La fixation surmoulée de l'axe, le guidage glissant de la molette et les formes démoulables répondent aux contraintes de la version plastique. Pour le métal, l'injection suivie d'une reprise 5 axes permet d'enchaîner les finitions après indexage sur le même montage. L'investissement est couvert vers 17 143 pièces, soit environ 23 mois à la cadence prévue.
