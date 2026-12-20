# BTS CIM — e51 bts cim juin — travail demande 2018 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e2a5ad90da6d5b2b54ef9ba263174ada4691e0a0#diff-32c671b0ca04c3c38ebeed8ee3cde3da76b3dce1399664c48ea341d3f896e588) |

## Présentation du sujet

La sous-épreuve E51 de pré-industrialisation du BTS CIM (code 18-CDE5PI-ME1, 4 h, coefficient 2) porte sur le bras de tangage d’un stabilisateur de téléphone. Le dossier distingue un modèle métallique haut de gamme et une version en plastique destinée à des séries plus grandes. Les DT décrivent le produit et les ressources techniques. Les DR donnent les vues et tableaux à compléter.

Les quatorze questions prennent la pièce à différents stades. L’étude 1 compare les matériaux pour les deux versions. L’étude 2 adapte la version plastique à l’injection et à l’assemblage. Les études 3 à 5 suivent le bras métallique, du moule à la reprise sur un montage cinq axes. L’étude 6 évalue l’intérêt économique de cette reprise.

Commencez par repérer sur le DT5 les interfaces de fixation, de guidage et du moteur. La lecture des références de brides, les calculs de coupe et la comparaison des coûts peuvent être traités à partir de leurs propres dossiers. Gardez du temps pour les vues du DR3 au DR8. Avant de dessiner, décidez sur quelle pièce se ferme le serrage et dans quelle direction chaque forme doit se démouler.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

**Rappel de cours.** À volume égal, la masse augmente avec la masse volumique selon $m=\rho V$. La limite élastique marque le début de la déformation permanente. La coulabilité sert à comparer l’aptitude de la matière à remplir l’empreinte, notamment dans les zones minces. Le tableau cumule les rangs attribués dans chaque famille.

### Q1-1

> [!INDICATION]
> Sur les graphiques des DT7 à DT9, lisez la propriété sur l’axe vertical. Quel sens de classement correspond à un bras plus léger ?

> [!INDICATION]
> Remplissez une ligne à la fois. Pour chaque propriété, comparez séparément les quatre alliages et les deux plastiques. Gardez le même rang si leurs performances sont équivalentes.

#### Solution

On classe les matériaux par famille, de 4 à 1 pour les alliages et de 2 à 1 pour les plastiques. Une limite élastique élevée, une masse volumique faible, une bonne usinabilité et une bonne coulabilité reçoivent les meilleures notes. Les départages et égalités se lisent sur les diagrammes des DT7 à DT9.

| Critère | Alliage de titane | Alliage de zinc | Alliage de magnésium | Alliage d’aluminium | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Poids total** | **8** | **12** | **12** | **10** | **7** | **7** |

> [!PIEGE]
> Le prix figure en abscisse pour situer les familles. Le DR2 demande quatre notes de propriétés. Une famille de matériaux correspond à une plage de valeurs. Lisez le rang demandé à partir de cette plage sans lui attribuer une valeur précise de nuance.

### Q1-2

> [!INDICATION]
> Pour chaque famille, relevez les ex æquo au maximum de la somme. Reprenez ensuite la contrainte de masse du DT3.

> [!INDICATION]
> Dans le DT12, lisez la colonne de la géométrie 2 et comparez aussi la nature des reprises. Quel compromis fait-on entre masse et simplification de la fabrication ?

#### Solution

- **Version métal — alliage de magnésium.** À égalité de score avec le zinc, sa masse volumique est nettement plus faible. À géométrie et volume identiques, il donne donc le bras le plus léger des deux, conformément à la priorité du DT3. Le zinc présente un avantage en gamme au DT12 puisqu’il permet de modifier et d’intégrer le pivot de la géométrie 2, alors que les quatre géométries du bras en magnésium exigent une reprise. Le DR2 renvoie au DT12 pour départager l’égalité, et ce critère désignerait le zinc ; le magnésium est retenu parce que le DT3 place la légèreté en tête des contraintes. Une vérification de la limite de 40 g exige le volume réel du bras et la masse volumique de la nuance choisie.
- **Version plastique — polyamide (PA).** À égalité avec l’ABS, le PA combine une meilleure note de limite élastique et, selon le DT12, un pivot intégré qui permet de supprimer les roulements. Les avant-trous pour les vis sont moulés et l’axe central est surmoulé.

> [!METHODE]
> Lorsque deux matériaux obtiennent le même total, revenez aux exigences fonctionnelles et aux opérations de la gamme. La faible densité favorise le magnésium. L’intégration du pivot dans le tableau de finition favorise le zinc. Dans la version plastique, le pivot intégré en PA répond à l’exigence de suppression des roulements.

## Étude 2 — Modifications du sous-ensemble de tangage en version « plastique »

**Rappel de cours.** Un pivot laisse une rotation. Deux cylindres coaxiaux en ajustement glissant guident cette rotation, et des faces d’arrêt peuvent limiter le débattement axial. Un encastrement supprime le mouvement relatif. Avec un insert surmoulé, des obstacles disposés suivant des directions différentes peuvent retenir l’insert axialement et reprendre un couple.

### Q2-1

> [!INDICATION]
> Suivez le couple depuis la molette jusqu’à la spirale du DR3. Quelles fonctions de l’axe supprimé doivent être transférées à une pièce conservée ?

> [!INDICATION]
> En coupe, cherchez où la vis peut fermer son serrage tout en laissant le bras libre autour de l’ensemble tournant.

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

> [!PIEGE]
> Contrôlez les contacts en suivant l’effort de la tête de vis jusqu’au filet. La vis doit retenir l’empilage mobile spirale–molette en laissant le bras libre. Lors de la cotation d’un ajustement injecté, vérifiez que le plus petit diamètre du logement dépasse le plus grand diamètre de la portée après retrait et tolérancement.

### Q2-2

> [!INDICATION]
> Sur le DR4, séparez le tronçon emmanché des zones qui servent au guidage et à la limitation angulaire.

> [!INDICATION]
> Choisissez une forme qui s’oppose à l’arrachement, puis une forme qui offre une prise au plastique lorsque le moteur exerce un couple sur l’axe.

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

> [!METHODE]
> Contrôlez séparément la retenue axiale et la reprise de couple. Les deux flancs de gorge donnent des obstacles à la translation. Le méplat donne un obstacle à la rotation. Une section circulaire noyée dans le plastique demanderait de compter sur le serrage et le frottement pour transmettre le couple. L’indexation de l’insert reporte l’orientation de la butée dès le moulage.

### Q2-3

> [!INDICATION]
> Sur le DT16, repérez quels diamètres appartiennent à la vis, à la pièce traversée et au fût. Choisissez d’abord une ligne du catalogue.

> [!INDICATION]
> Sur la coupe A-A, repérez les axes des deux fûts. Sur le grand fût, différenciez la portée de guidage des faces auxquelles on peut donner une dépouille.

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

> [!METHODE]
> Dessinez la coupe en partant du noyau qui moule l’avant-trou. Vérifiez la présence du lamage, la prise de filet et la matière résiduelle sous la pointe. Les diamètres du fût et de l’avant-trou fixent localement l’épaisseur radiale à 0,84 mm. Cette cote du bossage suit la prescription du fabricant. Vérifiez séparément l’épaisseur des parois courantes du bras.

## Étude 3 — Représentation d’une solution constructive d’injection métal

**Rappel de cours.** Le plan de joint est la séparation des demi-moules. Une contre-dépouille accroche une partie du moule dans la direction d’ouverture retenue. Un tiroir permet de retirer cette partie suivant une autre direction. L’éjection dégage ensuite la pièce du demi-moule sur lequel elle est restée.

### Q3-1

> [!INDICATION]
> Suivez le contour du bras dans les coupes du DT11. Dans le sens d’ouverture des demi-moules, quelles géométries retiendraient encore le brut ?

> [!INDICATION]
> Choisissez les points d’éjection dans les zones qui peuvent supporter l’effort. Cherchez un emplacement de seuil laissant une trace facile à ébarber.

#### Solution

Sur les vues du DR6, la direction d’ouverture principale est parallèle à l’axe du fût central du bras. En vue de profil, le plan de joint passe au niveau du pourtour de la cuvette. En vue en bout, son trait passe par l’axe de la tête circulaire. Les coupes longitudinale et transversale du DT11 permettent d’attribuer les surfaces aux éléments d’empreinte.

| Repérage sur le DR6 | Éléments à représenter |
|---|---|
| Rouge | Demi-empreinte fixe 1 et fond d’empreinte fixe. Reporter les surfaces extérieures correspondantes du corps. |
| Vert | Demi-empreinte mobile 2 et noyau central mobile. Reporter les surfaces de la cuvette formées côté mobile et la broche du logement central entraînée avec le noyau. |
| Bleu | Plan de joint et deux contre-dépouilles. La tête circulaire côté moteur se libère avec un tiroir longitudinal à commande mécanique. La lumière oblongue du flanc se libère avec un tiroir transversal à commande hydraulique. |
| Noir | Sept éjecteurs dans le demi-moule mobile, parallèles à l’ouverture. Répartir les points sur les quatre coins du corps, les deux zones d’appui près de la tête et le bossage voisin du fût central. |

Le tiroir longitudinal porte les formes de la cuvette et du perçage axial côté moteur qui sont transversales à l’ouverture principale. Pour le seuil, **proposer une entrée latérale au plan de joint**, sur un bord accessible à l’ébarbage et à l’écart des alésages fonctionnels. Après solidification, libérer la lumière au moyen du tiroir hydraulique. L’ouverture commande le retrait du tiroir longitudinal. Éjecter du côté mobile après dégagement des deux contre-dépouilles.

> [!METHODE]
> En coupe longitudinale, suivez le mouvement du tiroir qui pénètre dans la tête du bras. En coupe transversale, suivez celui de l’organe qui forme la lumière latérale. Reportez les deux flèches en perspective. Vérifiez sur les trois vues que la sortie des éjecteurs se produit une fois ces deux géométries dégagées.

## Étude 4 — Définition du montage d’usinage 5 axes

**Rappel de cours.** La mise en position géométrique est assurée par les appuis et les butées. Le maintien en position vient des efforts de serrage. Sur un montage cinq axes, on doit conserver les mêmes contacts quand on réoriente la pièce et dégager le passage de la broche et des outils.

### Q4-1

> [!INDICATION]
> Repérez les contacts d’orientation sur le DT15. Comparez la hauteur de la pièce sur la semelle avec les hauteurs proposées au DT19.

> [!INDICATION]
> Cherchez, dans la fiche catalogue, combien de contacts rigides fournit chaque forme de butée.

#### Solution

Choisir **deux butées fixes hautes 25-115**, disposées aux points d’orientation 4 et 5. La hauteur de bridage de 7,5 mm permet de prendre le flanc au-dessus des plots d’appui de 3 mm. La variante basse, de 2,5 mm, est trop basse. Une **butée double haute 25-120** convient si ses deux contacts coïncident avec la zone d’appui disponible. Le flanc à positionner permet l’emploi de butées fixes.

> [!METHODE]
> Calculez le nombre de contacts avant de choisir le nombre de composants. Une butée simple donne un contact rigide. Une butée double donne deux contacts sur un même corps, dont l’écartement doit être compatible avec la face réelle de la pièce.

### Q4-2

> [!INDICATION]
> Dans le DT20, cherchez une bride dont le bec atteint le flanc malgré les plots. Tracez le sens de l’effort sur la pièce et celui des réactions d’appui.

#### Solution

Choisir les **crampons plaqueurs hauts à excentrique 25-215** du DT20. Leur hauteur de bridage de 7,5 mm convient au bras posé sur les plots de 3 mm. Ils poussent la pièce contre les butées d’orientation et la plaquent sur les appuis plans. La référence basse 25-210 ne présente que 2,5 mm de hauteur de bridage.

> [!PIEGE]
> La cote de surélévation du modèle haut est de 5 mm sur le dessin. La hauteur de bridage à comparer aux 3 mm de saillie des plots est de 7,5 mm d’après le tableau du DT20.

### Q4-3

> [!INDICATION]
> Associez chaque coupe du DR8 à un organe. Distinguez les pièces à emmancher des éléments de catalogue portés par des vis ou un fourreau.

> [!INDICATION]
> Sur les fiches DT19 et DT20, utilisez le panneau de réalisation du montage. Où sont cotés les logements de centrage ?

#### Solution

Reporter les implantations sur les coupes repérées du DR8.

| Élément | Représentation et cotation proposée |
|---|---|
| Plot de l’appui plan, coupe B-B | Plot cylindrique épaulé, emmanché dans la semelle. Saillie de 3 mm. Proposer l’ajustement de transition H7/m6 entre le trou et la queue. Les trois faces d’appui 1, 2 et 3 sont coplanaires. |
| Butée de plaquage 25-115, coupe C-C | Deux vis spéciales M4 à portée de Ø4,2 mm. Prévoir deux logements Ø4,2 H7, profonds de 3,5 mm, prolongés par des taraudages M4 de profondeur 12 mm. Entraxe $18\pm0{,}01$ mm. Placer la ligne des axes à 15 mm du plan de contact dans l’implantation du DR8. |
| Plot de la butée 6, coupe A-A | Plot cylindrique épaulé dans le support d’extrémité. La tête prend appui axial sur la pièce. Proposer H7/m6 pour l’emmanchement de sa queue dans le support. |
| Crampon plaqueur 25-215, coupe B-B | Représenter le fourreau et son logement Ø12 H7, de profondeur minimale 18,5 mm. Placer son axe à 15 mm du plan de contact dans l’implantation du DR8. Orienter le bec vers le bras. |

Le montage réalise une mise en position **3–2–1**. Les points 1 à 3 portent le bras, les points 4 et 5 orientent son flanc, et le point 6 arrête le bras longitudinalement. Les crampons opposés maintiennent la pièce sur ces références.

> [!METHODE]
> Pour les plots, l’épaulement fixe la saillie et la portée cylindrique fixe la position latérale. Sur le dessin du montage, cotez la saillie depuis la surface d’appui sur la semelle. H7/m6 est un ajustement de transition. Si l’emmanchement doit garantir une retenue par serrage, un ajustement serré tel que H7/p6 peut être spécifié selon le montage et le démontage prévus.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

**Rappel de cours.** On déduit les opérations des surfaces à obtenir. Une cotation H7 porte sur l’alésage. Le diamètre de calcul de la vitesse de coupe est celui de l’outil. Le repère d’usinage et les surfaces fonctionnelles du dessin guident le choix des orientations.

### Q5-1

> [!INDICATION]
> Au DT13, répartissez les surfaces entre les deux directions d’accès. Notez pour chaque alésage ce qui doit le précéder.

> [!INDICATION]
> Cherchez les opérations pour lesquelles on peut conserver un outil après avoir réorienté la pièce. Vérifiez aussi quelles surfaces coaxiales peuvent être groupées sur une ligne.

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

> [!METHODE]
> Pour chaque indexation, listez les surfaces que la broche peut atteindre. La même fraise brise-copeaux Ø6 peut passer de la portée de roulements à la portée d’axe après indexation. Pour les deux alésages concentriques côté moteur, le même outil peut suivre deux trajectoires.

### Q5-2

> [!INDICATION]
> Passez de la vitesse périphérique au nombre de tours par minute. Si le DR10 donne une avance par dent, cherchez le nombre de dents sur la ligne du catalogue correspondant à l’outil.

> [!INDICATION]
> Pour le taraud, déterminez la distance axiale qu’il parcourt quand il fait un tour dans son propre filet.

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

> [!PIEGE]
> Le perçage et le taraudage emploient ici une avance par tour. La fraise et l’alésoir ont une avance par dent et demandent donc le facteur $Z$. En fraisage de la portée Ø12 H7, utilisez le diamètre de la fraise Ø10 mm pour la vitesse. Les valeurs 357 et 950 mm/min des deux premières lignes sont préremplies dans le DR10. À partir des fréquences affichées, on retrouve environ 358 et 948 mm/min. Le calcul direct avec Vc et le diamètre donne 796 tr/min pour l’alésoir (20 m/min, Ø8), et non 790 : l’écart est faible.

## Étude 6 — Comparaison de rentabilité des procédés

**Rappel de cours.** Dans un modèle de coût affine, l’ordonnée à l’origine représente les frais engagés avant la première pièce et la pente représente le coût d’une pièce supplémentaire. Le croisement des deux droites permet de comparer les procédés pour une même production.

### Q6-1

> [!INDICATION]
> Distinguez la dépense engagée avant la première pièce de celle qui augmente à chaque bras fabriqué.

#### Solution

Pour une quantité cumulée $n$ de bras métalliques, les coûts sont en euros. Le procédé sans usinage cinq axes coûte 25 € par bras. Le procédé cinq axes coûte 18 € par bras, avec un investissement initial de 120 000 €.

$$\boxed{C_{\mathrm{sans}}(n)=25n}$$

$$\boxed{C_{\mathrm{5\ axes}}(n)=120\,000+18n}$$

> [!PIEGE]
> Les prix de vente des stabilisateurs métal et plastique sont donnés dans le contexte. Le DR11 compare deux procédés qui fabriquent le même bras métallique. Seuls le coût unitaire et l’investissement modifient l’écart étudié.

### Q6-2

> [!INDICATION]
> Calculez deux points par procédé. Choisissez les échelles pour faire apparaître le départ des droites et leur intersection.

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

> [!METHODE]
> Pour reproduire le graphique sur le DR12, on peut choisir une graduation de 1 000 pièces en abscisse et de 50 000 € en ordonnée. Vérifiez deux positions relatives de part et d’autre du croisement. À 10 000 pièces le cinq axes est plus cher de 50 000 €. À 20 000 pièces il est moins cher de 20 000 €.

### Q6-3

> [!INDICATION]
> Au seuil, écrivez l’égalité des coûts. Vérifiez ensuite quel procédé coûte le moins cher à la première quantité entière au-delà de l’égalité.

> [!INDICATION]
> Convertissez le volume de vente annuel en quantité mensuelle. Quel temps faut-il pour produire le volume seuil à cette cadence ?

#### Solution

Au croisement des droites, l’économie de 7 € par bras couvre exactement l’investissement.

$$25n_*=120\,000+18n_*$$

$$n_*=\frac{120\,000}{25-18}$$

$$n_*\simeq 17\,142{,}86\ \text{bras}$$

Le premier total entier pour lequel le procédé cinq axes coûte moins cher est **17 143 bras**. À 9 000 stabilisateurs par an, avec un bras métallique par stabilisateur, le débit moyen est de 750 bras par mois.

$$t=\frac{n_*}{9\,000/12}$$

$$\boxed{t\simeq 22{,}86\ \text{mois}}$$

Le retour sur investissement intervient **au cours du 23e mois** à cadence moyenne constante.

> [!METHODE]
> Le calcul mensuel se vérifie à partir des économies. À 750 bras par mois, les 7 € économisés par bras représentent 5 250 € par mois. Au bout d’un an, 63 000 € ont été récupérés sur 120 000 €. Si l’on fait le bilan seulement à la fin des lots de 1 000 bras, le premier total favorable est 18 000 bras, soit 24 mois à ce débit moyen.

## Bilan

- **Choisir une matière.** Reprendre les quatre classements de Q1-1, puis justifier un départage par les exigences du produit et la gamme de finition. Une vérification de masse nécessite le volume réel.
- **Concevoir pour l’injection.** Refaire les coupes de Q2-1 à Q2-3 en faisant apparaître les surfaces de guidage, les zones d’ancrage, les épaulements et les jeux. Sur le moule, distinguer le plan de joint, le déplacement des deux tiroirs et la course d’éjection.
- **Préparer une reprise.** Reconstituer l’appui 3–2–1 de Q4-3, puis refaire la gamme de Q5-1 à partir des orientations des surfaces. Revoir la lecture d’un ajustement et les conversions d’avance par tour ou par dent de Q5-2.
- **Décider d’un investissement.** Savoir tracer les deux droites à partir des coûts fixes et unitaires, calculer le volume d’égalité et le convertir en délai. Vérifier les unités et distinguer le résultat continu du premier volume entier favorable.
