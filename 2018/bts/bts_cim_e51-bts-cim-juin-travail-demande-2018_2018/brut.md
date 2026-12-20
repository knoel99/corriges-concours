# BTS CIM — e51 bts cim juin — travail demande 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e2a5ad90da6d5b2b54ef9ba263174ada4691e0a0#diff-46212342fda267eca52849b9671b6eb1774695de55e8177fde1639d3c3c71e2a) |

## Présentation du sujet

La sous-épreuve E51 de pré-industrialisation (code 18-CDE5PI-ME1, 4 h, coefficient 2) porte sur le bras de tangage d’un stabilisateur de téléphone. Les six études couvrent le choix de matériaux, la reconception de la version plastique, le moule d’injection métal, le montage et la gamme de reprise sur centre cinq axes, puis la comparaison économique de deux procédés d’usinage du bras métallique. Les repères DT et DR désignent le dossier technique et le dossier réponses de la session. Les tracés demandés sont décrits par vue, avec leurs repères fonctionnels et les cotes disponibles.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

### Q1-1

#### Solution

On classe les matériaux par famille, de 4 à 1 pour les alliages et de 2 à 1 pour les plastiques. Une limite élastique élevée, une masse volumique faible, une bonne usinabilité et une bonne coulabilité reçoivent les meilleures notes. Les départages et égalités se lisent sur les diagrammes des DT7 à DT9.

| Critère | Alliage de titane | Alliage de zinc | Alliage de magnésium | Alliage d’aluminium | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Poids total** | **8** | **12** | **12** | **10** | **7** | **7** |

### Q1-2

#### Solution

- **Version métal — alliage de magnésium.** À égalité de score avec le zinc, sa masse volumique est nettement plus faible. À géométrie et volume identiques, il donne donc le bras le plus léger des deux, conformément à la priorité du DT3. Le zinc présente un avantage en gamme au DT12 puisqu’il permet de modifier et d’intégrer le pivot de la géométrie 2, alors que les quatre géométries du bras en magnésium exigent une reprise. Le DR2 renvoie au DT12 pour départager l’égalité, et ce critère désignerait le zinc ; le magnésium est retenu parce que le DT3 place la légèreté en tête des contraintes. Une vérification de la limite de 40 g exige le volume réel du bras et la masse volumique de la nuance choisie.
- **Version plastique — polyamide (PA).** À égalité avec l’ABS, le PA combine une meilleure note de limite élastique et, selon le DT12, un pivot intégré qui permet de supprimer les roulements. Les avant-trous pour les vis sont moulés et l’axe central est surmoulé.

## Étude 2 — Modifications du sous-ensemble de tangage en version « plastique »

### Q2-1

#### Solution

En coupe sur le DR3, représenter **une molette injectée d’un seul tenant avec une tige centrale creuse**. La tige traverse le fût du bras. Son extrémité reprend le méplat d’entraînement existant de la spirale, conservée telle quelle. Une seule vis auto-formeuse, introduite côté spirale, s’engage dans l’avant-trou axial de la tige et retient les deux pièces ensemble. Le méplat transmet le couple de manœuvre. L’axe de verrouillage séparé et les deux roulements sont supprimés.

```text
                          Vis auto-formeuse
                                 ↓
                  Spirale ━━━━━━[●]━━━━━━ Spirale
                      jeu J+    │ │ ← méplat
      Fût du bras (fixe) ─────┐ │ │ ┌───── Fût (fixe)
                              │ │ │ │
                              │ │ │ │  guidage glissant
                         ─────┘ │ │ └─────
                      jeu J−    │ │
                  Molette ━━━━━━┷━┷━━━━━━ Molette
                               tige
```

| Repère sur la coupe | Élément à tracer |
|---|---|
| Surfaces ajustées, en vert | Cylindre extérieur de la tige et alésage du fût du bras. Un jeu diamétral permet leur rotation relative. |
| Jeu axial supérieur | Entre la face inférieure de la spirale et la face supérieure du fût fixe. |
| Jeu axial inférieur | Entre la face inférieure du bras et l’épaulement de la molette. |

La vis serre la spirale contre son épaulement sur la tige. Les faces fixes du bras restent dégagées par les jeux axiaux. Évider la molette et sa tige, avec une dépouille sur les surfaces de moulage qui le permettent, notamment l’évidement intérieur. Former le méplat dans le sens du démoulage et préserver la portée cylindrique d’ajustement.

### Q2-2

#### Solution

Conserver les portées et la butée de limitation du battement de l’axe métallique. Sur le tronçon auparavant emmanché dans le bras, prévoir **une gorge annulaire d’ancrage axial et un méplat d’antirotation**. Le PA surmoulé remplit la gorge et vient en appui sur le méplat. Les flancs de la gorge retiennent l’axe dans les deux sens. Le méplat empêche sa rotation. Dans le moule, centrer l’insert sur une portée cylindrique, le mettre en butée axiale et l’indexer pour retrouver l’angle $\alpha$ de la butée. Protéger l’alésage axial et les surfaces du côté moteur de l’arrivée de matière.

Sur la vue en bout du DR4, reporter la butée à l’angle $\alpha$, mesuré depuis la verticale descendante jusqu’au rayon repéré sur la version métal. Sur la coupe, hachurer le plastique autour du tronçon d’ancrage. Le croquis de l’insert seul se lit de l’extrémité moteur vers la zone noyée.

```text
                portée moteur          tronçon surmoulé
             __________________       ________________
            /                  /|____/   méplat      /|
   alésage (  ○               ( |    |____    ______( |
            \__________________\|____\____|__|_______\|
              ↑                  ↑          ↑
       ouverture axiale    épaulement     gorge
```

```text
Vue en bout de principe

                    ╭─────────────╮
                    │      ○      ├┐  butée de limitation
                    ╰──────┬──╲───┤┘
                           │ α ╲  │
                  verticale ↓   ↘ rayon repéré sur le DR4
```

Identifier les **portées cylindriques**, l’**épaulement axial**, les **faces de la butée angulaire**, les **flancs de gorge** et le **méplat d’ancrage**.

### Q2-3

#### Solution

**Géométrie 1.** Choisir une vis auto-formeuse type 14 de diamètre $d_1=1{,}4$ mm. Le DT16 donne les dimensions suivantes.

| Dimension du fût | Règle du DT16 | Cote retenue |
|---|---|---:|
| Diamètre extérieur | $2d_1$ | 2,8 mm |
| Diamètre de l’avant-trou | $0{,}8d_1$ | 1,12 mm |
| Diamètre du lamage de centrage | $d_1$ | 1,4 mm |
| Profondeur du lamage | $0{,}3d_1$ à $0{,}4d_1$ | 0,56 mm |
| Hauteur d’implantation filetée | $2d_1$ | 2,8 mm |
| Matière sous l’extrémité de la vis | $0{,}5d_1$ | 0,70 mm |

Prévoir un passage libre pour la vis dans la pièce rapportée, par exemple Ø1,5 mm. Choisir la longueur au catalogue selon l’épaisseur traversée et la hauteur d’implantation, avec une garde en fond. Sur la coupe A-A du DR5, tracer seulement le fût indiqué, avec l’avant-trou moulé et le raccordement arrondi au fond du bras. En vue de dessus, le fût est décalé du fût central, à l’emplacement indiqué par son axe.

**Géométrie 2.** Représenter un fût central creux et son alésage fonctionnel coaxial à la molette de Q2-1. Conserver une portée cylindrique de guidage et prévoir une dépouille extérieure de l’ordre de 2°. En vue de dessus, relier le fût à la structure par **trois nervures à 120°**. Raccorder les nervures et le fût par des congés. Garder les parois courantes entre 1 et 2 mm et évider les accumulations de matière.

## Étude 3 — Représentation d’une solution constructive d’injection métal

### Q3-1

#### Solution

Sur les vues du DR6, la direction d’ouverture principale est parallèle à l’axe du fût central du bras. En vue de profil, le plan de joint passe au niveau du pourtour de la cuvette. En vue en bout, son trait passe par l’axe de la tête circulaire. Les coupes longitudinale et transversale du DT11 permettent d’attribuer les surfaces aux éléments d’empreinte.

| Repérage sur le DR6 | Éléments à représenter |
|---|---|
| Rouge | Demi-empreinte fixe 1 et fond d’empreinte fixe. Reporter les surfaces extérieures correspondantes du corps. |
| Vert | Demi-empreinte mobile 2 et noyau central mobile. Reporter les surfaces de la cuvette formées côté mobile et la broche du logement central entraînée avec le noyau. |
| Bleu | Plan de joint et deux contre-dépouilles. La tête circulaire côté moteur se libère avec un tiroir longitudinal à commande mécanique. La lumière oblongue du flanc se libère avec un tiroir transversal à commande hydraulique. |
| Noir | Sept éjecteurs dans le demi-moule mobile, parallèles à l’ouverture. Répartir les points sur les quatre coins du corps, les deux zones d’appui près de la tête et le bossage voisin du fût central. |

Le tiroir longitudinal porte les formes de la cuvette et du perçage axial côté moteur qui sont transversales à l’ouverture principale. Pour le seuil, **proposer une entrée latérale au plan de joint**, sur un bord accessible à l’ébarbage et à l’écart des alésages fonctionnels. Après solidification, libérer la lumière au moyen du tiroir hydraulique. L’ouverture commande le retrait du tiroir longitudinal. Éjecter du côté mobile après dégagement des deux contre-dépouilles.

## Étude 4 — Définition du montage d’usinage 5 axes

### Q4-1

#### Solution

Choisir **deux butées fixes hautes 25-115**, disposées aux points d’orientation 4 et 5. La hauteur de bridage de 7,5 mm permet de prendre le flanc au-dessus des plots d’appui de 3 mm. La variante basse, de 2,5 mm, est trop basse. Une **butée double haute 25-120** convient si ses deux contacts coïncident avec la zone d’appui disponible. Le flanc à positionner permet l’emploi de butées fixes.

### Q4-2

#### Solution

Choisir les **crampons plaqueurs hauts à excentrique 25-215** du DT20. Leur hauteur de bridage de 7,5 mm convient au bras posé sur les plots de 3 mm. Ils poussent la pièce contre les butées d’orientation et la plaquent sur les appuis plans. La référence basse 25-210 ne présente que 2,5 mm de hauteur de bridage.

### Q4-3

#### Solution

Reporter les implantations sur les coupes repérées du DR8.

| Élément | Représentation et cotation proposée |
|---|---|
| Plot de l’appui plan, coupe B-B | Plot cylindrique épaulé, emmanché dans la semelle. Saillie de 3 mm. Proposer l’ajustement de transition H7/m6 entre le trou et la queue. Les trois faces d’appui 1, 2 et 3 sont coplanaires. |
| Butée de plaquage 25-115, coupe C-C | Deux vis spéciales M4 à portée de Ø4,2 mm. Prévoir deux logements Ø4,2 H7, profonds de 3,5 mm, prolongés par des taraudages M4 de profondeur 12 mm. Entraxe $18\pm0{,}01$ mm. Placer la ligne des axes à 15 mm du plan de contact dans l’implantation du DR8. |
| Plot de la butée 6, coupe A-A | Plot cylindrique épaulé dans le support d’extrémité. La tête prend appui axial sur la pièce. Proposer H7/m6 pour l’emmanchement de sa queue dans le support. |
| Crampon plaqueur 25-215, coupe B-B | Représenter le fourreau et son logement Ø12 H7, de profondeur minimale 18,5 mm. Placer son axe à 15 mm du plan de contact dans l’implantation du DR8. Orienter le bec vers le bras. |

Le montage réalise une mise en position **3–2–1**. Les points 1 à 3 portent le bras, les points 4 et 5 orientent son flanc, et le point 6 arrête le bras longitudinalement. Les crampons opposés maintiennent la pièce sur ces références.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

### Q5-1

#### Solution

Le brut injecté comporte des surépaisseurs de reprise. Une gamme possible traite d’abord les M2 et amorce la portée de roulements. Elle indexe ensuite le montage côté moteur, puis revient côté roulements. La réorientation se fait sans déposer le bras du montage.

| Opération | Zone et opération | Outil et changement de position |
|---|---|---|
| 20-01 | Pointer les neuf trous M2 | Foret à pointer Ø4 mm |
| 20-02 | Percer les neuf avant-trous à 5 mm de profondeur | Changer pour le foret Ø1,6 mm |
| 20-03 | Tarauder les neuf M2 au pas de 0,4 mm, sur 4 mm de profondeur | Changer pour le taraud machine M2 |
| 20-04 | Demi-finir la portée de roulements Ø12 H7 | Changer pour la fraise brise-copeaux Ø6 mm, R3271.060 |
| 20-05 | Demi-finir la portée de l’axe central Ø8 H7 | Indexer côté moteur, conserver la fraise Ø6 mm |
| 20-06 | Demi-finir les alésages côté moteur Ø32 H7 et Ø32,5 mm | Changer pour la fraise brise-copeaux Ø20 mm, R3271.200 |
| 20-07 | Finir la portée d’axe Ø8 H7 débouchante | Changer pour l’alésoir machine Ø8 mm, D1950.080 |
| 20-08 | Finir les alésages Ø32 H7 et Ø32,5 mm | Changer pour la fraise à profil constant Ø20 mm, R3282.200 |
| 20-09 | Finir la portée de roulements Ø12 H7 | Revenir côté roulements, changer pour la fraise à profil constant Ø10 mm, R3282.100 |

Les deux diamètres côté moteur sont regroupés dans les lignes 20-06 et 20-08. La ligne 20-10 reste disponible. Chaque finition d’alésage est précédée d’une demi-finition.

### Q5-2

#### Solution

Avec $D$ en mm et $V_c$ en m/min, on calcule la fréquence $N$ en tr/min. Pour une avance par tour $f$ ou une avance par dent $f_z$ et un outil de $Z$ dents, on applique la relation correspondante.

$$N=\frac{1000V_c}{\pi D}$$

$$F=Nf$$

$$F=NZf_z$$

Le foret d’avant-trou pour le M2 au pas de $p=0{,}4$ mm se choisit par la règle suivante.

$$D_{\mathrm{foret}}\simeq D_{\mathrm{nominal}}-p$$

$$D_{\mathrm{foret}}=1{,}6\ \mathrm{mm}$$

Pour la fraise de finition Ø10 mm, la ligne R3282.100 du DT18 donne $Z=2$.

$$N=\frac{1000\times 200}{\pi\times 10}$$

$$N\simeq 6\,366\ \mathrm{tr/min}$$

$$F=6\,366\times 2\times 0{,}068$$

$$F\simeq 866\ \mathrm{mm/min}$$

En taraudage, l’avance par tour est égale au pas.

$$F=3\,180\times 0{,}4$$

$$F=1\,272\ \mathrm{mm/min}$$

| Opération | Outil | $V_c$ (m/min) | Avance unitaire | $N$ (tr/min) | $F$ (mm/min) |
|---|---|---:|---|---:|---:|
| Avant-trous des neuf M2 | Foret Ø1,6 mm | 60 | $f=0{,}03$ mm/tr | 11 930 | 357 |
| Finition de la portée d’axe Ø8 H7 débouchante | Alésoir Ø8 mm, 3 dents | 20 | $f_z=0{,}4$ mm/dent | 790 | 950 |
| Finition de la portée de roulements Ø12 H7 | Fraise Ø10 mm à profil constant, 2 dents | 200 | $f_z=0{,}068$ mm/dent | **6 366** | **866** |
| Neuf taraudages M2 | Taraud machine M2 | 20 | **$f=0{,}4$ mm/tr** | 3 180 | **1 272** |

Le tableau garde les valeurs préremplies du DR10 pour le foret (11 930 tr/min, 357 mm/min), l’alésoir (790 tr/min, 950 mm/min) et le taraud (3 180 tr/min). Le calcul direct avec Vc et le diamètre donne 11 937, 796 et 3 183 tr/min, soit environ 358, 955 et 1 273 mm/min : l’écart reste faible.

## Étude 6 — Comparaison de rentabilité des procédés

### Q6-1

#### Solution

Pour une quantité cumulée $n$ de bras métalliques, les coûts sont en euros. Le procédé sans usinage cinq axes coûte 25 € par bras. Le procédé cinq axes coûte 18 € par bras, avec un investissement initial de 120 000 €.

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{\mathrm{5\ axes}}(n)=120\,000+18n}$$

### Q6-2

#### Solution

Sur le DR12, graduer l’abscisse en milliers de pièces et l’ordonnée en euros. Reporter les points suivants et relier les points de chaque colonne de coût par une droite.

| $n$ (bras métalliques) | Sans cinq axes (€) | Avec cinq axes (€) |
|---:|---:|---:|
| 0 | 0 | 120 000 |
| 10 000 | 250 000 | 300 000 |
| 20 000 | 500 000 | 480 000 |

```text
Coût (k€)
500 |                                       SS
    |                                      SCC
    |                                   S××C
    |                                 C×C
400 |                              C××S
    |                           CCCS
    |                         CCSSS
    |                      CCC S
300 |                   CCC SSS
    |                CCC   S
    |              CC   SSS
    |           CCC    S
200 |        CCC    SSS
    |     CCC      S
    |  CCC      SSS
    |CC        S
100 |       SSS
    |      S
    |   SSS
    |  S
  0 |SS
    +---------+---------+---------+---------+
    0         5         10        15        20
                     Quantité (milliers de bras)

S : sans cinq axes    C : avec cinq axes
```

La droite sans cinq axes part de l’origine et a la pente la plus forte. La droite avec cinq axes part de 120 000 €. Elle passe au-dessous de l’autre après le croisement, situé vers **17 100 pièces** et **429 000 €**.

### Q6-3

#### Solution

Au croisement des droites, l’économie de 7 € par bras couvre exactement l’investissement.

$$25n_*=120\,000+18n_*$$

$$n_*=\frac{120\,000}{25-18}$$

$$n_*\simeq 17\,142{,}86\ \text{bras}$$

Le premier total entier pour lequel le procédé cinq axes coûte moins cher est **17 143 bras**. À 9 000 stabilisateurs par an, avec un bras métallique par stabilisateur, le débit moyen est de 750 bras par mois.

$$t=\frac{n_*}{9\,000/12}$$

$$\boxed{t\simeq 22{,}86\ \text{mois}}$$

Le retour sur investissement intervient **au cours du 23e mois** à cadence moyenne constante.

## Bilan

Le PA permet d’intégrer le pivot et le magnésium répond à la priorité de masse dans le classement proposé. Les surfaces fonctionnelles du bras commandent la conception des pièces injectées, le partage des empreintes et le montage de reprise. En usinage, le diamètre et le nombre de dents de l’outil déterminent les conditions de coupe. La décision d’investissement s’appuie sur l’économie par bras et le volume cumulé de plus de 17 142 bras.
