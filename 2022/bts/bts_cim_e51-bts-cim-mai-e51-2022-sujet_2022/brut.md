# BTS CIM — e51 bts cim mai — e51 2022 sujet 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol Max standard

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et de pré-industrialisation (4 h, coefficient 2) porte sur un moulin à poivre électrique à mouture réglable. Les six activités étudient la rentabilité de nouveaux porte-satellites, le surmoulage d'un pignon, le choix du matériau de la couronne, la conception d'une bague, le moule du porte-satellites et la mise en bande de la bride du broyeur. Les descriptions des tracés suivent les vues et repères des documents-réponses.

## Activité 1 — Valider économiquement une amélioration

### Q1.1

#### Solution

La production mensuelle moyenne $N_m$ et le nombre mensuel de retours $N_r$ sont donnés par la série annuelle et le taux de non-conformité.

$$N_m = \frac{15\,000}{12}$$

$$N_r = 1\,250 \times 0{,}02$$

En valorisant les 25 produits retournés au prix de vente unitaire $p_v$, on obtient le coût mensuel suivant.

$$C_{\mathrm{nc}} = N_r p_v$$

$$\boxed{C_{\mathrm{nc}} = 2\,000\ \text{€/mois}}$$

### Q1.2

#### Solution

Le réducteur comporte quatre étages, avec trois satellites et donc trois axes rapportés par étage. Le coût unitaire $c_a$ comprend l'axe et son assemblage. Les douze axes par moulin reviennent à 0,24 €.

$$C_a = N_m \times 4 \times 3 \times c_a$$

$$\boxed{C_a = 300\ \text{€/mois}}$$

### Q1.3

#### Solution

L'investissement $I$ réunit le nouveau moule des porte-satellites, la modification du moule des satellites et le poste d'assemblage des axes.

$$I = (25\,000 + 500 + 10\,000)\ \text{€}$$

$$\boxed{I = 35\,500\ \text{€}}$$

### Q1.4

#### Solution

Dans le scénario où la modification supprime le coût de non-conformité étudié, les coûts cumulés après $t$ mois sont les suivants.

$$C_{\mathrm{actuel}}(t) = 2\,000t$$

$$C_{\text{amélioré}}(t) = 35\,500 + 300t$$

À l'égalité des deux coûts, le gain mensuel net a compensé l'investissement.

$$t = \frac{I}{C_{\mathrm{nc}} - C_a}$$

$$\boxed{t \approx 20{,}9\ \text{mois}}$$

Le premier mois entier d'amortissement est **le 21e mois**.

### Q1.5

#### Solution

À 24 mois, le coût cumulé des retours de la version actuelle vaut 48 000 €. Dans le scénario de la Q1.4, la version améliorée a coûté 42 700 €, soit une économie de 5 300 €.

Si le taux résiduel $r$ est non nul, le coût mensuel des retours restants vaut $N_m p_v r$. La condition d'amortissement à la fin de la deuxième année devient

$$24\left(C_{\mathrm{nc}} - C_a - N_m p_v r\right) \ge I$$

$$\boxed{r \lesssim 0{,}221\,\%}$$

**Le projet est rentable en deux ans si la modification ramène le taux de retour de 2 % à environ 0,22 % ou moins.**

## Activité 2 — Adapter une pièce à un procédé de fabrication

### Q2.1

#### Solution

Dans la zone cylindrique A de l'insert en Inox 304 fritté, réaliser **une gorge annulaire à flancs perpendiculaires à l'axe et deux méplats longitudinaux opposés**. La matière injectée pénètre dans la gorge et s'oppose à la translation axiale. Elle épouse les méplats et transmet le couple entre le pignon et le porte-satellites dans les deux sens.

| Vue du DR1 | Tracé à l'échelle 6 |
|---|---|
| Face en coupe du pignon seul | Prolonger l'ébauche sous la denture dans la zone A. Couper perpendiculairement aux méplats pour faire apparaître le décrochement de la gorge et les deux portées cylindriques à ses extrémités. Hachurer l'Inox. |
| Dessous du pignon seul | Tracer deux cordes parallèles matérialisant les méplats. Conserver les arcs du diamètre nominal de 7 mm entre leurs extrémités. |
| Coupe de l'ensemble | Fermer le contour du porte-satellites autour de l'insert, avec le plastique figuré jusque dans la gorge. Délimiter les deux matériaux par le profil de l'insert et utiliser des hachures distinctes. |

La zone modifiable garde son diamètre d'enveloppe de $7\pm 0{,}2$ mm et sa hauteur de $2{,}5\pm 0{,}1$ mm. Conserver la hauteur totale de $5{,}7^{+0{,}2}_{-0}$ mm, l'alésage et la denture de neuf dents de module 0,6. Les trois logements de satellites restent dégagés.

## Activité 3 — Choisir un matériau pour satisfaire à l’association produit-matériau-procédé

### Q3.1

#### Solution

DT8 fixe la contrainte maximale à 64 MPa. La limite élastique à viser pour un facteur de sécurité $s$ est

$$\sigma_e = s\,\sigma_{\max}$$

Les facteurs 2 et 3 donnent respectivement 128 et 192 MPa.

$$\boxed{\sigma_e \in [128\ \mathrm{MPa},\,192\ \mathrm{MPa}]}$$

### Q3.2

#### Solution

La bande verticale de 128 à 192 MPa coupe les domaines suivants sur le premier abaque de DT10.

| Famille injectable | Limite élastique lue sur l'abaque |
|---|---|
| TPU(r) à 30 % de fibres de verre longues | Jusqu'à environ 140 MPa. Retenir la partie à partir de 128 MPa. |
| PA66 à 30–33 % de fibres de verre | Environ 138 à 140 MPa. |
| PARA à 30 % de fibres de verre | Environ 140 à 175 MPa. |

Le domaine du PC renforcé s'approche de la borne basse par les valeurs inférieures, à la précision du tracé.

### Q3.3

#### Solution

Le PA66 à 30–33 % de fibres de verre reste sous 70 MPa en fatigue et son empreinte carbone dépasse 6 kg de CO₂ par kg. Le PARA à 30 % de fibres de verre atteint au mieux le voisinage de 70 MPa en fatigue et coûte davantage que le TPU(r).

**Retenir un grade de TPU(r) à 30 % de fibres de verre longues** dans la zone de son domaine qui satisfait simultanément l'encadrement élastique et une limite de fatigue à $10^7$ cycles strictement supérieure à 70 MPa. Ce domaine monte vers 75 MPa en fatigue. Le second abaque situe le TPU(r) autour de 4,5 kg de CO₂ par kg et de 4,4 €/kg. Il est donc sous le plafond carbone et présente le prix le plus bas parmi les familles qui satisfont les critères.

## Activité 4 — Concevoir une pièce de liaison

### Q4.1

#### Solution

Dans le détail A du DR3, inscrire dans l'enveloppe une bague épaulée dont les deux portées de centrage ont l'axe de l'arbre moteur. Prolonger les axes des passages de vis dans la bague en laissant les vis hors du tracé.

| Interface | Mise en position | Ajustement et condition axiale |
|---|---|---|
| Moteur–bague | Appui plan sur la face du moteur et centrage sur son bossage de 6 mm par un logement à fond circulaire. | Ø6 $\mathrm{G10/h8}$ avec jeu de montage. Dégagement sous la lèvre de centrage sur toute la saillie du bossage, au plus de 2,0 mm. |
| Bague–corps | Appui de l'épaulement de la bague sur la face d'entrée du corps et emboîtement de la jupe dans le lamage de 21 mm. | Ø21 $\mathrm{H10/g10}$ avec jeu de montage. Conserver un jeu entre l'extrémité de la jupe et le fond du lamage, dont la profondeur minimale est 3,0 mm. |

Le pignon monté peut atteindre 7,02 mm de diamètre (DT14). Dans le voile, ménager une entrée traversante décentrée de diamètre minimal supérieur à 7,02 mm, reliée au logement de centrage ouvert. Élargir la cavité sous la lèvre sur toute la trajectoire du pignon jusqu'à sa position coaxiale. Le pignon traverse l'entrée, puis la bague coulisse transversalement sur le moteur jusqu'au fond du logement. Le demi-cercle de centrage et ses deux joues tangentes reçoivent le bossage. La lèvre reste dans la hauteur utile du bossage et la cavité dégage le pignon en rotation.

Reporter sur le détail A **les appuis plans, les deux ajustements et les jeux axiaux au fond du lamage et sous le bossage**. Le maintien se fait par les deux vis axiales M2,5 côté moteur et les trois vis radiales autotaraudeuses côté corps.

### Q4.2

#### Solution

Tracer les vues du DR4 à l'échelle 4 suivant les axes de vis déjà indiqués.

| Vue | Formes à représenter |
|---|---|
| Face en coupe brisée B–B | À gauche sur l'axe 2, jupe de centrage engagée dans le futur lamage, avec un avant-trou radial recevant la vis plastique. À droite sur l'axe 5, passage de vis axial lisse et logement de la tête accessible côté réducteur. Au centre, voile, lèvre du logement moteur, passage traversant et dégagement inférieur. Hachurer les seules zones de matière coupées. |
| Dessus, côté moteur | Contour de la bague, face d'appui du moteur, deux passages axiaux sur les axes 4 et 5 d'entraxe 14 mm, et lumière en trou de serrure débouchant sur le logement de centrage. Placer son entrée entre les directions de vissage pour préserver leurs zones d'appui et d'ancrage. |
| Dessous, côté réducteur | Épaulement et contour de la jupe, dégagement du pignon et accès aux deux têtes des vis moteur. Reporter les trois avant-trous radiaux sur les axes 1, 2 et 3 espacés de 120°, à la hauteur des trois perçages du corps. |

Relier les portées par un voile d'épaisseur sensiblement constante. Évider les surépaisseurs aux bossages, raccorder les parois par des congés et prévoir les dépouilles sur les faces non fonctionnelles. Les passages axiaux sont lisses puisque les filetages sont dans le moteur. Prévoir la profondeur des sièges des têtes pour la prise des vis M2,5 × 4. Les avant-trous radiaux sont dimensionnés pour la prise des vis plastique de 1,6 mm. **La bague seule est dessinée sans cotation sur le DR4.**

## Activité 5 — Proposer une solution constructive d’un moule d’injection

### Q5.1

#### Solution

Le moule s'ouvre selon l'axe de la denture centrale. Les trois logements périphériques des satellites, fermés axialement par les deux flasques, imposent trois retraits radiaux séparés de 120°.

Sur la coupe B–B du DR5, colorier par exemple **en bleu le logement de gauche, en rouge celui en haut à droite et en vert celui en bas à droite**. Pour chaque couleur, reporter dans les autres vues les joues du logement et les faces internes des flasques qui bordent son ouverture, jusqu'au raccord avec le noyau axial. Les passages des axes des satellites sont obtenus par des broches axiales.

### Q5.2

#### Solution

Représenter le tiroir du logement de gauche. En A–A, son nez fermé s'insère entre les deux flasques et vient au raccord du noyau. En B–B, tracer le nez suivant les joues du logement, avec un corps de tiroir prolongé vers l'extérieur. Reproduire ces contours en position ouverte, translatés radialement vers la gauche jusqu'au dégagement de la silhouette projetée.

Les mesures sur les vues à l'échelle 2, ramenées à la pièce, donnent **$L\approx 8{,}2$ mm**, **$H\approx 2{,}6$ mm** et **$C_{\min}\approx 4{,}9$ mm**. La largeur $L$ se lit transversalement au déplacement en B–B. La hauteur $H$ se lit entre les flasques en A–A. Reporter $C$ parallèlement au déplacement entre les positions fermée et ouverte d'un même point du nez.

### Q5.3

#### Solution

La course de l'unité doit couvrir le retrait minimal et la marge imposée.

$$C_{\mathrm{requis}} = C_{\min} + 0{,}5\ \mathrm{mm}$$

$$C_{\mathrm{requis}} \approx 5{,}4\ \mathrm{mm}$$

Les unités de DT17 dont les courses sont de 4,2 ou de 5,2 mm sont trop courtes. La référence **E 3310/18/18x14, type A**, offre une course de 6,2 mm. La largeur brute de 18 mm et la hauteur brute de 14 mm permettent d'usiner le nez de 8,2 mm sur 2,6 mm.

### Q5.4

#### Solution

La solution 1 du DR7, à broche traversante maintenue en place, est rejetée. La broche traverse le nez et le verrouille dans le sens du retrait radial.

| Proposition pour le DR7 | Tracé dans le plan du trou | Faisabilité et validation |
|---|---|---|
| Solution 2, deux broches coaxiales opposées | Dessiner une broche dans l'empreinte fixe et une dans l'empreinte mobile. Chacune traverse le flasque voisin et s'arrête sur la face correspondante du tiroir. | Valider. Les pointes s'appuient en fermeture et laissent le tiroir coulisser. Aligner et régler les deux broches pour obtenir les deux portées coaxiales et éviter une bavure à la jonction. |
| Solution 3, broche traversante à retrait commandé | Dessiner une broche guidée dans la partie mobile, traversant les deux flasques et le nez, et une flèche axiale de retrait qui la dégage entièrement du nez. | Valider avec une commande séquencée. Rétracter d'abord la broche après solidification, puis ouvrir le moule pour actionner le tiroir. La broche unique garantit l'alignement des deux portées. |

Répéter le principe sur les trois axes espacés de 120°, sur le cercle de diamètre 12,6 mm, pour former les trous de diamètre 1,45 H10 du DT15. **La solution 2 convient à l'ouverture du moule avec les tiroirs standard de DT17.**

### Q5.5

#### Solution

Sur le DR8, compléter le moule fermé avec les éléments suivants.

| Organe | Placement dans la coupe |
|---|---|
| Empreintes et noyau | La partie fixe forme le pignon au-dessus du plan de joint. Placer le noyau axial étagé dans la partie mobile pour former l'évidement central et les surfaces coaxiales. |
| Tiroir | Prolonger le tiroir représenté vers le noyau, avec un nez épousant le logement du satellite. Les deux autres tiroirs sont répartis à 120° autour de l'axe de la pièce. |
| Broches | Faire partir deux broches courtes coaxiales des empreintes opposées pour chaque axe de satellite. Les extrémités affleurent sur les faces opposées du nez en fermeture. |
| Éjection | Partir des plaques d'éjection mobiles et placer les tiges sous des surfaces pleines du flasque, réparties autour du noyau. Placer un arrache-carotte et un éjecteur du canal du côté mobile. |
| Alimentation | Relier la buse du côté fixe au canal de distribution au plan de joint. Dessiner un seuil tunnel oblique vers un flasque, hors du passage des tiroirs et des broches. |

À l'ouverture, les coulisses dégagent les contre-dépouilles et la carotte est entraînée du côté mobile. Éjecter ensuite la pièce et la grappe. Le déplacement de la grappe au seuil tunnel provoque **la séparation automatique du canal et de la pièce**.

## Activité 6 — Adapter une solution de découpe / emboutissage

### Q6.1

#### Solution

Le profil de DT21 comporte quatre plis à 90°. Sous le sommet, le rayon intérieur est de 3 mm. Aux pieds, la cote de 1,3 mm vise le rayon extérieur. À mi-épaisseur de la tôle de 0,8 mm, les rayons de fibre neutre sont

$$r_{\mathrm{sommet}} = 3 + 0{,}4$$

$$r_{\mathrm{pied}} = 1{,}3 - 0{,}4$$

La distance entre les fibres neutres des branches verticales vaut 27,8 mm, pour une cote intérieure de 27 mm. La différence de niveau entre les horizontales neutres est de 15 mm. La longueur projetée entre les extrémités vaut 41 mm. Les longueurs droites, en millimètres, sont alors

$$\ell_{\mathrm{sommet}} = 27{,}8 - 2r_{\mathrm{sommet}}$$

$$\ell_{\mathrm{branche}} = 15 - r_{\mathrm{sommet}} - r_{\mathrm{pied}}$$

$$\ell_{\mathrm{patte}} = \frac{41 - 27{,}8}{2} - r_{\mathrm{pied}}$$

On obtient 21,0 mm pour le sommet, 10,7 mm par branche et 5,7 mm par patte. En négligeant le développé du motif embouti, on ajoute les quatre quarts de cercle.

$$L_{\mathrm{dev}} = \ell_{\mathrm{sommet}} + 2\ell_{\mathrm{branche}} + 2\ell_{\mathrm{patte}} + \pi\bigl(r_{\mathrm{sommet}} + r_{\mathrm{pied}}\bigr)$$

$$\boxed{L_{\mathrm{dev}} \approx 67{,}3\ \mathrm{mm}}$$

### Q6.2

#### Solution

La bande de la bride plate est plus large que sa pièce de 6,5 mm. En conservant cette marge transversale totale et le pas inchangé de 14 mm, on obtient

$$B_{\mathrm{U}} = L_{\mathrm{dev}} + (44 - 37{,}5)\ \mathrm{mm}$$

$$\boxed{B_{\mathrm{U}} \approx 74\ \mathrm{mm}}$$

### Q6.3

#### Solution

L'effort de découpe sur une longueur cisaillée $\ell$ vaut $\ell eR_g$. Pour l'Inox de DT23,

$$R_g = 0{,}8 R_m$$

$$R_g = 440\ \mathrm{N/mm^2}$$

En négligeant les échancrures et les changements de trous, la mise à plat rallonge chacun des deux bords longitudinaux de la différence de longueur des brides. Le supplément de découpe vaut

$$\Delta F_{\text{déc}} = 2\bigl(L_{\mathrm{dev}} - 37{,}5\ \mathrm{mm}\bigr)eR_g$$

$$\boxed{\Delta F_{\text{déc}} \approx 21{,}0\ \mathrm{kN}}$$

Pour le cambrage, la longueur équivalente de cisaillement est celle des quatre lignes de pliage. En négligeant les échancrures des deux pieds, elle vaut quatre fois la largeur nominale de 9,5 mm.

$$F_{\mathrm{camb}} = 0{,}10 \times 4 \times (9{,}5\ \mathrm{mm})\,eR_g$$

$$\boxed{F_{\mathrm{camb}} \approx 1{,}34\ \mathrm{kN}}$$

### Q6.4

#### Solution

En cumulant les efforts d'un outil à suivre, on additionne la découpe initiale, son supplément, l'emboutissage inchangé et le cambrage.

$$F_{\mathrm{U}} = 43\ \mathrm{kN} + \Delta F_{\text{déc}} + 26\ \mathrm{kN} + F_{\mathrm{camb}}$$

$$F_{\mathrm{U}} \approx 91{,}3\ \mathrm{kN}$$

La presse de 15 tonnes-force, limitée à 80 %, fournit 12 tonnes-force utiles.

$$F_{\mathrm{adm}} = 0{,}8 \times 15\,000\ \mathrm{kg} \times g$$

$$F_{\mathrm{adm}} \approx 117{,}7\ \mathrm{kN}$$

**La presse de 15 t convient en effort** puisque 91,3 kN restent inférieurs à 117,7 kN.

### Q6.5

#### Solution

Le DR9 montre qu'au dernier poste les deux plis des extrémités sont déjà formés. Le dernier cambrage rabat les branches autour des deux plis supérieurs de la bride en U.

| Position | Matrice fixe sous la bande | Poinçon mobile au-dessus de la bande |
|---|---|---|
| PMH, avant pliage | Tracer un formeur central sous le méplat du sommet, avec deux épaules arrondies. Prévoir le dégagement des branches et des pattes sur les côtés. | Tracer un profil enveloppant relevé, avec deux joues qui rabattront les branches. Leur entrée laisse passer les pattes relevées. |
| PMB, après pliage | Garder la même position. Épouser le profil intérieur des deux épaules de rayon 3 mm et des deux branches, avec une largeur intérieure nominale de 27 mm. | Descendre le profil autour du formeur. Tracer aux épaules un profil complémentaire de rayon nominal 3,8 mm, séparé de la matrice par l'épaisseur nominale de 0,8 mm. Dégager les rayons et les pattes déjà cambrés. |

Ménager un dégagement dans le profil au droit de l'embouti du sommet afin de le conserver. **La position de la matrice est commune aux deux croquis et le poinçon seul se translate.**

## Bilan

La modification du réducteur est amortie au 21e mois dans l'hypothèse de suppression des retours étudiés. Le TPU(r) à 30 % de fibres de verre longues fournit un domaine de choix admissible. Les solutions de conception s'appuient sur un ancrage axial et en rotation de l'insert, deux centrages démontables, puis trois tiroirs radiaux avec des broches compatibles avec leur retrait. Le développé de la bride conduit à une bande de 74 mm et la presse de 15 t satisfait la limite d'effort retenue.
