# BTS CIM — e51 bts cim juin — dossier technique 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/751aacc9263bd929a198b5656fcbbf40826bb1c4#diff-30b0b0c08ab1501e439954125f15a62bdd733e3cac16e2a17be5e0e91553675d) |

## Présentation du sujet

La sous-épreuve E51 de pré-industrialisation (4 h, coefficient 2) étudie le bras de tangage d’un stabilisateur de téléphone. Les six études portent sur le choix des matériaux, l’adaptation du sous-ensemble à l’injection plastique, le moule métallique, le montage de reprise, la gamme d’usinage et sa rentabilité. Les 14 questions sont formulées dans le dossier Travail demandé (TD) et renvoient au dossier technique (DT) et aux documents-réponses (DR) de la même session. Les croquis sont donnés sous forme de tracés de principe et d’instructions de report sur les vues d’origine.

## Étude 1 — Choix d’un matériau pour chacune des versions métallique et plastique

### Q1-1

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

### Q1-2

#### Solution

**L’alliage de magnésium est retenu pour la version métal.** Il obtient le total le plus élevé (14), devant le zamak et l’aluminium (13). Il se moule en chambre chaude (DT6, § 4-3) et exige une reprise sur chacune des quatre géométries, comme la gamme de référence de DT12 et DT13. Le zamak est écarté par la masse, comme indiqué ci-dessous.

**Le polyamide (PA) est retenu pour la version plastique.** Il totalise 10 contre 9 pour l’ABS. Les deux polymères admettent des avant-trous moulés pour vis auto-formeuses, ainsi que le surmoulage de la cloche, de l’aimant et de l’axe central. Le PA permet en plus d’intégrer le pivot sans roulements, conformément à l’évolution de l’étude 2.

La masse maximale de 40 g (DT3) se vérifie par la relation suivante, où $V$ est le volume de matière du bras et $\rho$ la masse volumique du matériau :

$$
\rho V \le 40\,\mathrm{g}
$$

Ordre de grandeur, pour une emprise d’environ 60 × 45 mm, une hauteur d’environ 20 mm (lecture approchée de DT4) et une paroi de 1,5 mm (DT3) : le volume de matière avoisine 10 cm³. Le zamak (environ 7 g/cm³) donne environ 72 g, il est donc exclu. L’aluminium donne environ 28 g et le magnésium environ 19 g : les deux respectent la limite. Le magnésium, plus léger que l’aluminium, est retenu : c’est ce qu’exige la consigne « le plus léger possible » (DT3). Nervures et bossages ne sont pas comptés ; le volume net reste à établir sur le dessin de définition.

## Étude 2 — Modifications du sous-ensemble de tangage en version plastique

### Q2-1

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

### Q2-2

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

### Q2-3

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

## Étude 3 — Représentation d’une solution constructive d’injection métal

### Q3-1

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

## Étude 4 — Définition du montage d’usinage 5 axes

### Q4-1

#### Solution

**Deux butées fixes simples hautes Mini-Clamp, référence 25-115 (DT19).** Chacune apporte un seul appui rigide. Elles matérialisent les points d’orientation 4 et 5 de DT15, espacés le long du flanc. DR8 montre deux fixations par butée. La hauteur de bridage de 7,5 mm atteint le flanc du bras surélevé par les plots de 3 mm.

### Q4-2

#### Solution

**Deux crampons plaqueurs excentriques à fourreau hauts, référence 25-215 (DT20).** Leur hauteur de bridage est de 7,5 mm. Montés en regard des butées 4 et 5, ils poussent le bras contre celles-ci et le plaquent sur les appuis 1, 2 et 3. Le catalogue donne une course de 0,86 mm et un effort maximal de 4 000 N pour un couple de serrage de 9 N·m. Le serrage secondaire de DT15 agit sur l’extrémité moteur.

### Q4-3

#### Solution

La mise en position est de type **3–2–1**. Les plots 1, 2 et 3 définissent le plan d’appui. Les butées 4 et 5 orientent le bras dans ce plan. Le plot 6 fixe sa position longitudinale. Reporter les solutions suivantes sur les coupes DR8.

| Zone | Représentation et cotation |
|---|---|
| Coupe B–B, plot d’appui plan | Dessiner le plot étagé, queue cylindrique dans la semelle et épaulement en appui. Prévoir un montage serré H7/p6 sur la queue, avec diamètre nominal à dimensionner. Les trois faces d’appui sont coplanaires et à 3 mm au-dessus de la semelle (DT15). |
| Coupe C–C, butée de plaquage | Pour chaque 25-115, deux logements Ø4,2 H7 de profondeur 3,5 mm, prolongés par deux taraudages M4 de profondeur 12 mm. Entraxe de 18,0 ± 0,01 mm. Pour la face de contact droite, placer la ligne des axes à 15 mm du plan de contact (DT19). |
| Coupe A–A, plot de butée 6 | Dessiner le plot étagé dans le support vertical, face de contact contre le bras et épaulement appuyé sur le support. Proposer un montage serré H7/p6 sur la queue. Coter la saillie fonctionnelle de la face depuis le support suivant la position d’arrêt du bras. |
| Coupe B–B, élément de serrage | Pour chaque 25-215, réaliser un logement Ø12 H7 de profondeur minimale 18,5 mm. Placer l’axe à 15 mm du plan de contact pour un contact droit (DT20). Représenter le fourreau dans son logement et orienter l’excentrique vers la pièce. |

Pour les implantations Mini-Clamp, le catalogue indique 14 mm au lieu de 15 mm dans le cas d’un élément rectifié avec rayon. La position des plots est cotée depuis les références du montage.

## Étude 5 — Avant-projet d’usinage de la phase 20 « version métal »

### Q5-1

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

### Q5-2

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

## Étude 6 — Comparaison de rentabilité des procédés

### Q6-1

#### Solution

Pour une quantité cumulée $n$ de bras métalliques, on additionne le coût fixe et le produit du coût unitaire par la quantité. Le coût sans la machine 5 axes, en euros, est

$$
\boxed{C_{\mathrm{sans}}(n)=25n}
$$

En imputant une seule fois l’investissement de 120 000 €, on obtient

$$
\boxed{C_{\mathrm{avec}}(n)=120\,000+18n}
$$

### Q6-2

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

### Q6-3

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

## Bilan

Le choix conduit au magnésium (total le plus élevé, masse respectée) et au PA (pivot intégré). La version plastique intègre un pivot glissant et des éléments surmoulés. La gamme de référence métal assure les reprises sur deux orientations en conservant la mise en position du bras. Le gain de 7 € par pièce couvre l’investissement 5 axes à partir de 17 143 bras.
