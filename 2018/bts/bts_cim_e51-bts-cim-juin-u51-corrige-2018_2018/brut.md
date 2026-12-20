# BTS CIM — e51 bts cim juin — u51 corrige 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c657653d3640fc49458363479ffadb77ce655fbb#diff-1814c549cce2f4693e72cbe78ff71350eb3ade26904850bc2366aa49e134e20d) |

## Présentation du sujet

La sous-épreuve E51 « Conception détaillée : pré-industrialisation » dure 4 heures et porte sur le bras de tangage d'un stabilisateur de téléphone portable, décliné en versions métal et plastique. Les dossiers de travail demandé (TD), technique (DT) et réponses (DR) accompagnent les quatorze questions. Les six études couvrent le choix des matériaux, l'adaptation de la version plastique, le moule d'injection de la version métal, le montage d'usinage à cinq axes, la phase de reprise et la rentabilité des procédés.

## Étude 1 — Choix d'un matériau pour chacune des versions métallique et plastique

### Q1-1

#### Solution

On classe séparément chaque famille à partir des graphes DT7 à DT9. La note augmente avec la limite élastique, l'usinabilité et la coulabilité. Pour alléger le bras à volume donné, la note de masse volumique augmente quand cette dernière diminue.

| Critère | Alliage Ti | Alliage Zn | Alliage Mg | Alliage Al | PA | ABS |
|---|---:|---:|---:|---:|---:|---:|
| Limite élastique | 4 | 3 | 1 | 2 | 2 | 1 |
| Masse volumique | 2 | 1 | 4 | 3 | 1 | 2 |
| Usinabilité | 1 | 4 | 4 | 2 | 2 | 2 |
| Coulabilité | 1 | 4 | 3 | 3 | 2 | 2 |
| **Total** | **8** | **12** | **12** | **10** | **7** | **7** |

### Q1-2

#### Solution

- **Version plastique — Polyamide (PA).** Les deux plastiques obtiennent 7 points. Le tableau DT12 indique que le PA permet d'intégrer le pivot à la pièce et de supprimer les roulements. Les autres solutions de réalisation y sont identiques pour le PA et l'ABS.
- **Version métal — Alliage de magnésium.** Le magnésium et le zinc obtiennent 12 points. Le zinc présente l'avantage d'un pivot intégré, avec une reprise de moins selon DT12. On privilégie ici la masse du bras, limitée à 40 g par DT3. À volume identique, l'alliage de magnésium donne le bras le plus léger des deux.

## Étude 2 — Modifications du sous-ensemble de tangage en version « plastique »

### Q2-1

#### Solution

Sur la coupe du DR3, prolonger la molette par un **moyeu moulé d'une seule pièce**, au centre de l'alésage du bras, à la place de l'axe de verrouillage supprimé par la contrainte 3. Sa portée cylindrique tourne directement dans l'alésage avec un **ajustement glissant**. Repérer en couleur les deux surfaces cylindriques en regard, sur le moyeu et dans le bras.

Le sommet du moyeu reprend le méplat qui s'engage dans la spirale conservée et transmet la rotation. Une **seule vis autoformeuse**, introduite dans l'axe par la spirale, mord dans l'avant-trou du moyeu et solidarise axialement la spirale et la molette.

Coter le jeu diamétral à la portée et repérer les jeux axiaux sur la coupe, autour du bras, côté spirale et côté épaulement de la molette. La rotation de l'ensemble reste libre après serrage de la vis. Évider le moyeu côté molette et incliner les flancs de cet évidement dans le sens du démoulage. La portée ajustée reste cylindrique. Le profil se démoule axialement sans contre-dépouille.

### Q2-2

#### Solution

Le bras en plastique est **surmoulé sur le pied de l'axe métallique**. Un épaulement annulaire noyé dans le plastique assure l'arrêt dans les deux sens axiaux et un méplat sur le pied assure l'antirotation. Le pied est centré dans le moule et calé angulairement pour conserver l'orientation $\alpha$ de la butée de limitation du battement indiquée sur le DR4/12.

- En coupe longitudinale, représenter l'axe étagé, l'épaulement emprisonné par le plastique et la portion saillante laissée libre pour l'assemblage du moteur.
- En vue de face, repérer le méplat d'ancrage et reporter l'angle $\alpha$ de la butée à partir de la verticale descendante du DR4/12. En perspective, représenter un axe décolleté avec son pied d'ancrage, ses portées cylindriques coaxiales, ses faces d'épaulement et son extrémité filetée. Identifier les portées de guidage, la face d'appui axial, la face de limitation du battement et les surfaces d'ancrage surmoulées.

### Q2-3

#### Solution

**Géométrie 1.** Choisir la vis autoformeuse de type 14 du DT16/20, de diamètre nominal $d_1$ égal à $1{,}4\ \mathrm{mm}$.

| Cote du fût | Prescription du DT16/20 | Valeur retenue |
| --- | --- | --- |
| Diamètre extérieur $d_0$ | $2d_1$ | $2{,}8\ \mathrm{mm}$ |
| Diamètre de l'avant-trou $d_b$ | $0{,}8d_1$ | $1{,}12\ \mathrm{mm}$ |
| Diamètre du lamage de centrage $d_E$ | $d_1$ | $1{,}4\ \mathrm{mm}$ |
| Profondeur du lamage | De $0{,}3d_1$ à $0{,}4d_1$ | $0{,}56\ \mathrm{mm}$ |
| Hauteur d'implantation $t_e$ | $2d_1$ | $2{,}8\ \mathrm{mm}$ |
| Prolongement de l'avant-trou sous cette hauteur | $0{,}5d_1$ | $0{,}7\ \mathrm{mm}$ |

Un trou de passage de diamètre $1{,}5\ \mathrm{mm}$ dans la pièce rapportée laisse passer la vis. Représenter le seul fût traversé par la coupe A–A, à côté du fût central, avec un raccord arrondi au fond du bras, le lamage à l'entrée et l'avant-trou borgne. Choisir la longueur sous tête en tenant compte de l'épaisseur de la pièce serrée et du dégagement avant le fond.

**Géométrie 2.** Conserver des parois de corps de 1 à 2 mm conformément au DT3/20. Mouler un fût central creux dont la portée intérieure reçoit directement la partie tournante du système de serrage avec un ajustement glissant. Donner une **dépouille extérieure de $2^\circ$** dans le sens du démoulage. En vue en plan, représenter **trois nervures radiales à $120^\circ$**, raccordées à la paroi sans créer de masse épaisse au pied du fût.

## Étude 3 — Représentation d'une solution constructive d'injection métal

### Q3-1

#### Solution

| Élément | Report sur le DR6/12 |
| --- | --- |
| Plan de joint | En bleu, prolonger dans les vues de profil et de face le niveau passant par le centre du logement moteur. Reporter la même séparation sur les coupes. |
| Demi-empreintes | Pour les vues du haut du DR6, les surfaces sous le plan de joint relèvent de la partie fixe en rouge et celles au-dessus de la partie mobile en vert, à l'exception des zones travaillées par les tiroirs. L'orientation des deux coupes du bas est inversée. |
| Contre-dépouilles | En bleu, repérer le logement circulaire du moteur et la rainure oblongue du flanc. Un tiroir longitudinal à commande mécanique, suivant l'axe du logement moteur, forme le logement et son avant-trou central. Un tiroir transversal hydraulique forme la rainure et se retire par le côté. |
| Noyau et broche | Reporter en vert le noyau central solidaire de la demi-empreinte mobile. Une broche dans l'axe d'ouverture, solidaire de ce noyau, forme l'ébauche de l'alésage central sous le système de serrage. |
| Éjection | Tracer en noir les sept éjecteurs du côté mobile, parallèles à l'ouverture. En vue en plan, répartir leurs appuis aux quatre coins de la partie large, aux deux extrémités latérales près du logement moteur et près du fût central. |
| Seuil d'injection proposé | Raccorder un canal à un seuil latéral dans le plan de joint, sur le bord de la partie large, hors des futures surfaces fonctionnelles et des courses des tiroirs. |

Les tiroirs libèrent les contre-dépouilles avant l'éjection. Les portées et alésages repris à l'usinage conservent les surépaisseurs du brut du DT6/20.

## Étude 4 — Définition du montage d'usinage 5 axes

### Q4-1

#### Solution

Les plots de l'appui plan placent la pièce à $3\ \mathrm{mm}$ au-dessus du montage. La hauteur de bridage de la butée doit dépasser cette cote. Le DT19/20 conduit à choisir **deux butées fixes hautes 25-115**, de hauteur $7{,}5\ \mathrm{mm}$, pour réaliser les appuis latéraux 4 et 5 séparés sur le DT15/20. Une **butée fixe double haute 25-120** convient si ses deux contacts réalisent les deux appuis du montage.

### Q4-2

#### Solution

Choisir les **crampons plaqueurs à fourreau haut 25-215**. Selon le DT20/20, leur hauteur de bridage de $7{,}5\ \mathrm{mm}$ dépasse la hauteur de $3\ \mathrm{mm}$ des plots. L'excentrique applique la pièce contre les butées et la maintient plaquée sur ses appuis. La hauteur de bridage de la référence basse 25-210 est seulement de $2{,}5\ \mathrm{mm}$.

### Q4-3

#### Solution

Reporter le montage sur les coupes du DR8/12. Les trois plots d'appui plan 1 à 3, les deux contacts latéraux 4 et 5 et la butée terminale 6 forment la mise en position de la pièce.

| Élément | Représentation et cotation |
|---|---|
| Plot d'appui plan, coupe B–B | Emmancher le fût cylindrique dans le socle et faire porter le bras sur la face plane de la tête. La tête dépasse de **3 mm** d'après le DT15. Proposer un ajustement **H7/m6** entre le logement et le fût. |
| Butée de plaquage 25-115, coupe C–C | Diriger le contact rigide vers le flanc du bras. Pour chaque butée, prévoir deux logements **Ø4,2 H7**, profonds de **3,5 mm**, suivis de taraudages **M4** pour les vis spéciales. Coter la profondeur des taraudages à **12 mm** depuis la face de montage. Placer les axes à **15 mm** de la face d'appui du bras, avec un entraxe de **18,00 ± 0,01 mm**. |
| Plot de la butée terminale 6, coupe A–A | Emmancher le plot dans la traverse et tourner sa tête vers la face d'extrémité du bras, côté moteur. Proposer un ajustement **H7/m6** entre le logement et le fût. |
| Crampon plaqueur 25-215, coupe B–B | Loger le fourreau dans un alésage **Ø12 H7** de profondeur minimale **18,5 mm**. Coter son axe à **15 mm** de la face de référence et tourner le mors vers la pièce pour la ramener sur ses appuis. |

Pour les deux plots, reporter la tolérance **H7** sur le logement et **m6** sur le fût de même diamètre nominal. Le diamètre nominal de ces fûts reste à définir sur le dessin du montage.

## Étude 5 — Avant-projet d'usinage de la phase 20 « version métal »

### Q5-1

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

### Q5-2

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

## Étude 6 — Comparaison de rentabilité des procédés

### Q6-1

#### Solution

Pour $n$ bras de tangage fabriqués, le coût total en euros est le coût unitaire multiplié par l'effectif, augmenté de l'investissement pour le procédé cinq axes.

$$
\boxed{C_{\mathrm{sans}}(n)=25n}
$$

$$
\boxed{C_{\mathrm{5\,axes}}(n)=120\,000+18n}
$$

### Q6-2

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

### Q6-3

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

## Bilan

Le polyamide est retenu pour la version plastique et l'alliage de magnésium pour la version métallique légère. Pour le bras métallique, la mise en position 3–2–1 et l'indexation du montage permettent de reprendre les diamètres fonctionnels et les neuf taraudages au cours de la phase 20. Au rythme prévisionnel, l'économie unitaire de 7 € amortit l'investissement en **environ 23 mois**.
