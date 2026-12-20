# BTS CIM — e51 bts cim juin — dossier reponses 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80d4c6cd66760c4f7174aea209cf20c6b8caa02b#diff-bff1e8ac1d12fbaf36dce1e3e2f144bb4b5a1d2b3e80b0528c2276ceca46d7c2) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et de pré-industrialisation (4 heures, coefficient 2) étudie le bras de tangage d’un stabilisateur de téléphone portable. Les six études portent sur le choix des matériaux, l’adaptation de la conception à l’injection plastique, le moule d’injection métal, le montage de reprise, la gamme d’usinage et la rentabilité du centre 5 axes. Les repères DR, TD et DT désignent respectivement les documents-réponses, le travail demandé et le dossier technique de la session.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

### Q1-1

#### Solution

Les diagrammes DT7 à DT9 donnent les classements par famille. On favorise une limite élastique élevée, une faible masse volumique et les meilleures aptitudes à l’usinage et à la coulée. On attribue la même note lorsque les performances sont jugées équivalentes.

| Critère | Alliage de Ti | Alliage de Zn | Alliage de Mg | Alliage d’Al | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Poids total** | **8** | **12** | **12** | **10** | **7** | **7** |

### Q1-2

#### Solution

**Version plastique — Polyamide (PA).** Le PA et l’ABS totalisent 7 points. Le DT12 indique, pour le PA, un pivot intégré à la pièce qui permet de supprimer les roulements de la géométrie 2. L’avant-trou des vis est moulé et l’axe central est surmoulé, comme pour l’ABS.

**Version métal — Alliage de magnésium.** Le magnésium et le zinc totalisent 12 points. Le DT12 prévoit pour le zinc un pivot intégré qui réduit les reprises. Le magnésium conserve les reprises des quatre géométries et la solution à roulements. On retient le magnésium en donnant la priorité à la légèreté du bras imposée par DT3, avec une masse maximale de 40 g. À volume égal, son alliage est le plus léger des quatre. Le contrôle de la masse de la pièce nécessite le volume de la géométrie retenue.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

### Q2-1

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

### Q2-2

#### Solution

**L’axe central est un insert métallique surmoulé.** Conserver les portées libres du moteur, son passage axial et la butée de limitation de battement. Dans l’épaisseur du bras, donner à l’insert une zone d’ancrage avec un relief axialement retenu par le plastique et une forme non circulaire qui transmet le couple. Une collerette à méplats, prise dans la matière sur ses deux faces, remplit ces deux fonctions. Centrer l’insert dans le moule suivant l’axe du logement et l’indexer sur le repère de la butée pour retrouver l’orientation $\alpha$ du DR4.

Sur la vue de face, tracer les cercles des portées libres et le profil non circulaire de la zone d’ancrage. Sur la coupe, faire apparaître la matière plastique de part et d’autre de la collerette, la butée et les surfaces libres de l’axe. Sur le croquis en perspective, aligner sur un même axe l’ellipse du passage central, le profil de la collerette à méplats, la portée cylindrique libre et l’extrémité filetée. Légender les **portées de centrage, faces d’arrêt axial, méplats d’antirotation et forme de limitation du battement**. La portée annulaire du moteur repérée Ø32 H7/m6 reste dégagée.

### Q2-3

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

## Étude 3 — Représentation d’une solution constructive d’injection métal

### Q3-1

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

## Étude 4 — Définition du montage d’usinage 5 axes

### Q4-1

#### Solution

**Deux butées fixes hautes simples Mini-Clamp 25-115 (DT19).** Chacune matérialise un appui rigide, soit les deux contacts latéraux 4 et 5 du DT15. La hauteur de bridage de **7,5 mm** permet d’atteindre la pièce surélevée sur des plots de **3 mm**. Les modèles bas de 2,5 mm sont insuffisants. Les faces de positionnement sont droites, ce qui permet d’utiliser des butées fixes. Le modèle double haut **25-120** convient si ses deux points de contact reproduisent les appuis prescrits.

### Q4-2

#### Solution

**Crampon plaqueur à excentrique à fourreau haut Mini-Clamp 25-215 (DT20).** Sa hauteur de bridage est de **7,5 mm**. Il exerce un effort latéral vers les butées de positionnement et plaque le bras sur ses appuis plans. Le modèle bas 25-210 présente une hauteur de 2,5 mm, inférieure à celle des plots.

### Q4-3

#### Solution

Les plots **1, 2, 3** définissent l’appui plan. Les butées latérales **4, 5** orientent le bras et la **butée 6** arrête la dernière translation. Les brides maintiennent les contacts pendant l’usinage.

| Zone du DR8 | Représentation et cotation |
|---|---|
| A–A, en haut à droite | Monter la butée 6 dans l’alésage horizontal du support. Son extrémité touche la face arrière du logement moteur. Proposer **H7/m6** entre le logement et la queue cylindrique. |
| B–B, ellipse inférieure | Implanter le plot avec sa tête plane au niveau de la surface d’appui et sa queue dans le support. Dépassement du plot **3 mm**, montage de la queue **H7/m6**. |
| B–B, ellipse supérieure | Implanter le 25-215 avec le mors dirigé vers la pièce. Logement **Ø12 H7**, profondeur **18,5 mm au minimum**, axe à **15 mm** de la ligne de contact pour le montage droit. |
| C–C, ellipse inférieure | Implanter la 25-115 sur le côté opposé aux éléments de serrage. Par butée, prévoir **deux M4 profonds de 12 mm**, chacun avec entrée **Ø4,2 H7 sur 3,5 mm**. Entraxe **18 ± 0,01 mm** et ligne des axes à **15 mm** du bord de positionnement, suivant DT19. |

Les diamètres nominaux des queues des deux plots sont à fixer à partir des pièces choisies. L’ajustement de transition est donné sur le diamètre nominal commun au logement et à la queue.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

### Q5-1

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

### Q5-2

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

## Étude 6 — Comparaison de rentabilité des procédés

### Q6-1

#### Solution

Pour une série de $n$ bras métalliques, les coûts totaux en euros sont

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{5}(n)=120\,000+18n}$$

Le coût fixe de 120 000 € correspond à l’investissement dans le procédé 5 axes.

### Q6-2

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

### Q6-3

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

## Bilan

Le **PA** permet de remplacer les roulements du système de serrage par un pivot intégré. L’**alliage de magnésium** privilégie la légèreté de la version métal. Le moule libère les contre-dépouilles au moyen de deux tiroirs. Le montage de reprise conserve une mise en position 3–2–1 pendant les changements d’orientation, et le regroupement des opérations par outil limite les changements. Au volume prévisionnel de l’étude économique, le 5 axes amortit son coût fixe au cours du 23e mois.
