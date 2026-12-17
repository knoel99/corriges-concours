# BTS CIM — E51 Conception détaillée et pré-industrialisation 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/41a55bb1f958c0701d3db1e1185ad15e11833374#diff-ac7ac4325a20b5cae2c69c527f67cbcfa14697a3b10115387723449a1683f3fc) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et de pré-industrialisation dure 4 heures et porte le coefficient 2. Elle étudie le réducteur à quatre étages d'un moulin à poivre électrique et la bride qui participe au réglage de la mouture. Les 21 questions mobilisent l'économie de fabrication, le dessin industriel, la lecture d'abaques, la conception des pièces injectées et l'outillage de découpe et de formage.

| Temps conseillé par le sujet | Travail |
|---|---|
| 15 min | Parcourir le dossier technique et repérer les documents-réponses. |
| 30 min | Activité 1. Comparer les coûts cumulés des deux versions. |
| 30 min | Activité 2. Concevoir l'ancrage d'un insert surmoulé. |
| 15 min | Activité 3. Filtrer des familles de matériaux à partir de deux abaques. |
| 50 min | Activité 4. Construire les vues cohérentes d'une bague démontable. |
| 50 min | Activité 5. Démouler les contre-dépouilles d'un porte-satellites et dessiner son moule. |
| 50 min | Activité 6. Calculer le développé de la bride et vérifier la capacité de la presse. |

Les premières questions de coût et d'encadrement sont rapides. Pour les activités 4 et 5, reporter d'abord les axes, surfaces d'appui et directions de mouvement sur les DR. Les solutions de dessin indiquent les contours et les organes à reporter sur les fonds fournis.

## Activité 1 — Valider économiquement une amélioration

Un coût fixe est payé une fois. Un coût récurrent s'ajoute à chaque mois de production. Dans un graphique de coût cumulé, le coût fixe donne l'ordonnée à l'origine et le coût récurrent donne la pente.

### Q1.1

> [!INDICATION]
> Ramener la série annuelle à un mois, puis prélever la fraction correspondant aux retours.

> [!INDICATION]
> Valoriser chaque unité retournée avec la donnée économique fournie dans DT5.

#### Solution

La production mensuelle moyenne $N_m$ et le nombre mensuel de retours $N_r$ sont donnés par la série annuelle et le taux de non-conformité.

$$N_m = \frac{15\,000}{12}$$

$$N_r = 1\,250 \times 0{,}02$$

En valorisant les 25 produits retournés au prix de vente unitaire $p_v$, on obtient le coût mensuel suivant.

$$C_{\mathrm{nc}} = N_r p_v$$

$$\boxed{C_{\mathrm{nc}} = 2\,000\ \text{EUR/mois}}$$

Le calcul utilise une production moyenne de 1 250 moulins par mois et un coût par retour de 80 €. La conversion en mois place ce coût sur la même base que l'assemblage de la Q1.2. Ici le prix de vente sert de valorisation économique, seule grandeur unitaire donnée pour les retours.

### Q1.2

> [!INDICATION]
> Suivre la chaîne de comptage depuis les satellites d'un étage jusqu'à la production d'un mois.

#### Solution

Le réducteur comporte quatre étages, avec trois satellites et donc trois axes rapportés par étage. Le coût unitaire $c_a$ comprend l'axe et son assemblage. Les douze axes par moulin reviennent à 0,24 €.

$$C_a = N_m \times 4 \times 3 \times c_a$$

$$\boxed{C_a = 300\ \text{EUR/mois}}$$

> [!METHODE]
> Suivre les unités à chaque étage du calcul. Le nombre d'étages par moulin multiplié par le nombre d'axes par étage donne les axes par moulin. Le coût unitaire multiplié par ce résultat donne des euros par moulin. La production mensuelle donne enfin des euros par mois.

### Q1.3

> [!INDICATION]
> Distinguer les moyens à acheter ou à modifier et les fournitures consommées sur chaque moulin.

#### Solution

L'investissement $I$ réunit le nouveau moule des porte-satellites, la modification du moule des satellites et le poste d'assemblage des axes.

$$I = (25\,000 + 500 + 10\,000)\ \text{EUR}$$

$$\boxed{I = 35\,500\ \text{EUR}}$$

Les moyens de production actuels sont déjà amortis. Le budget de 35 500 € se place au lancement de la version améliorée. Le coût d'un axe et de sa pose intervient à la pente de coût, pour chaque unité produite.

### Q1.4

> [!INDICATION]
> Écrire pour chaque version une fonction du nombre de mois. Identifier le coût éventuel à la date de lancement.

> [!INDICATION]
> Chercher le croisement des coûts cumulés. La différence des pentes exprime l'économie nette faite en un mois.

#### Solution

Dans le scénario où la modification supprime le coût de non-conformité étudié, les coûts cumulés après $t$ mois sont les suivants.

$$C_{\mathrm{actuel}}(t) = 2\,000t$$

$$C_{\text{amélioré}}(t) = 35\,500 + 300t$$

À l'égalité des deux coûts, le gain mensuel net a compensé l'investissement.

$$t = \frac{I}{C_{\mathrm{nc}} - C_a}$$

$$\boxed{t \approx 20{,}9\ \text{mois}}$$

Le premier mois entier d'amortissement est **le 21e mois**.

Sur le graphique proposé par le sujet, placer pour la version actuelle les points de coordonnées (0 mois, 0 €) et (24 mois, 48 000 €). Pour la version modifiée, placer (0 mois, 35 500 €) et (24 mois, 42 700 €). Les deux droites se coupent entre 20 et 21 mois, vers 41 765 € de coût cumulé. L'abscisse répond à la question. L'ordonnée représente le coût cumulé à cette date.

### Q1.5

> [!INDICATION]
> Calculer l'écart entre les coûts au terme de la durée maximale. Examiner de quoi dépend cet écart si une partie des retours subsiste.

#### Solution

À 24 mois, le coût cumulé des retours de la version actuelle vaut 48 000 €. Dans le scénario de la Q1.4, la version améliorée a coûté 42 700 €, soit une économie de 5 300 €.

Si le taux résiduel $r$ est non nul, le coût mensuel des retours restants vaut $N_m p_v r$. La condition d'amortissement à la fin de la deuxième année devient

$$24\left(C_{\mathrm{nc}} - C_a - N_m p_v r\right) \ge I$$

$$\boxed{r \lesssim 0{,}221\,\%}$$

**Le projet est rentable en deux ans si la modification ramène le taux de retour de 2 % à environ 0,22 % ou moins.**

Pour retrouver le seuil de retour, il faut économiser chaque mois le coût des axes et une part de l'investissement.

$$\frac{I}{24} + C_a \approx 1\,779{,}17\ \text{EUR/mois}$$

Sur les 2 000 € de retours mensuels initiaux, il peut donc rester au plus environ 220,83 € de retours par mois. Il faut ainsi éviter près de 89 % du coût des retours modélisé. Une prévision du taux résiduel permettrait de confirmer le gain sur la série réelle.

## Activité 2 — Adapter une pièce à un procédé de fabrication

Le surmoulage consiste à injecter le plastique autour d'un insert maintenu dans l'empreinte. Un ancrage de forme transmet les efforts par contact des surfaces. Le dessin doit montrer quelles faces reprennent la poussée axiale et quelles faces reprennent le couple.

### Q2.1

> [!INDICATION]
> Dans la zone A, chercher des faces dont la normale peut s'opposer à un arrachement suivant l'axe.

> [!INDICATION]
> Faire aussi tourner mentalement l'insert autour de son axe. Quel caractère du contour doit changer pour que la matière moulée reprenne le couple ?

#### Solution

Dans la zone cylindrique A de l'insert en Inox 304 fritté, réaliser **une gorge annulaire à flancs perpendiculaires à l'axe et deux méplats longitudinaux opposés**. La matière injectée pénètre dans la gorge et s'oppose à la translation axiale. Elle épouse les méplats et transmet le couple entre le pignon et le porte-satellites dans les deux sens.

| Vue du DR1 | Tracé à l'échelle 6 |
|---|---|
| Face en coupe du pignon seul | Prolonger l'ébauche sous la denture dans la zone A. Prendre un plan axial **parallèle aux méplats** pour couper les deux portées cylindriques de part et d'autre de la gorge. Conserver le fond du trou borgne et hachurer l'Inox. |
| Dessous du pignon seul | Tracer deux cordes horizontales symétriques matérialisant les méplats. Conserver les arcs du diamètre nominal de 7 mm entre leurs extrémités. Indiquer le cercle du fond de gorge en traits interrompus. |
| Coupe de l'ensemble | Fermer le contour du porte-satellites autour de l'insert, avec le plastique figuré jusque dans la gorge. Délimiter les deux matériaux par le profil de l'insert et utiliser des hachures distinctes. |

La zone modifiable garde son diamètre d'enveloppe de $7\pm 0{,}2$ mm et sa hauteur de $2{,}5\pm 0{,}1$ mm. Conserver la hauteur totale de $5{,}7^{+0{,}2}_{-0}$ mm, l'alésage et la denture de neuf dents de module 0,6. Les trois logements de satellites restent dégagés.

Un exemple de tracé à l'échelle 6 donne 38,4 mm entre les deux cordes pour 6,4 mm sur plats. Centrer une gorge de diamètre de fond 6 mm et de largeur 0,9 mm dans la hauteur de 2,5 mm. Sur la feuille, son fond mesure 36 mm de diamètre et ses deux flancs sont distants de 5,4 mm, avec une portée de 4,8 mm de chaque côté.

Le profil ci-dessous montre la gorge dans un plan qui coupe les secteurs cylindriques conservés. Les deux zones de plastique visibles dans la gorge sont les sections d'un même bourrelet annulaire.

```text
          Denture existante
           │     Inox     │
           └─┐          ┌─┘
   plastique │          │ plastique
           ┌─┘          └─┐
           │              │
           └──────────────┘
```

Pour reporter la vue de dessous, partir du cercle d'enveloppe et enlever la même portion sur deux côtés opposés pour former les méplats. Sur le papier à l'échelle 6, l'enveloppe nominale de 7 mm occupe 42 mm, la hauteur de 2,5 mm occupe 15 mm et la hauteur totale de 5,7 mm occupe 34,2 mm.

> [!PIEGE]
> La gorge axisymétrique retient l'insert axialement. Les méplats fournissent les faces d'entraînement nécessaires sous le couple de broyage.

## Activité 3 — Choisir un matériau pour satisfaire à l’association produit-matériau-procédé

Le facteur de sécurité est ici le rapport de la limite élastique à la contrainte maximale. Dans un abaque de sélection, une bulle représente une plage de propriétés. L'encadrement mécanique, la fatigue et le carbone filtrent les candidats avant la comparaison des prix.

### Q3.1

> [!INDICATION]
> Isoler la limite élastique dans la relation de DT9 et utiliser la valeur arrondie retenue par DT8.

#### Solution

DT8 fixe la contrainte maximale à 64 MPa. La limite élastique à viser pour un facteur de sécurité $s$ est

$$\sigma_e = s\,\sigma_{\max}$$

Les facteurs 2 et 3 donnent respectivement 128 et 192 MPa.

$$\boxed{\sigma_e \in [128\ \mathrm{MPa},\,192\ \mathrm{MPa}]}$$

Les deux bornes proviennent d'une relation croissante en $s$. L'extrémité faible est celle qui satisfait tout juste le facteur minimal demandé. Garder la borne supérieure puisque la question impose aussi un facteur maximal pour la sélection.

### Q3.2

> [!INDICATION]
> Sur le premier abaque, matérialiser les deux bornes par des verticales. Relever les domaines qui pénètrent dans la bande.

#### Solution

La bande verticale de 128 à 192 MPa coupe les domaines suivants sur le premier abaque de DT10.

| Famille injectable | Limite élastique lue sur l'abaque |
|---|---|
| TPU(r) à 30 % de fibres de verre longues | Jusqu'à environ 140 MPa. Retenir la partie à partir de 128 MPa. |
| PA66 à 30–33 % de fibres de verre | Environ 138 à 140 MPa. |
| PARA à 30 % de fibres de verre | Environ 140 à 175 MPa. |

Le domaine du PC renforcé s'approche de la borne basse par les valeurs inférieures, à la précision du tracé.

Le diagramme de DT10 porte la limite élastique en abscisse et la fatigue en ordonnée. Les valeurs représentatives du PA66 non renforcé, du PA66 à 20–25 % de fibres de verre et du PPS à 30 % de fibres longues se situent à gauche de la bande. Seule la partie de la bulle TPU(r) incluse dans la bande est candidate. Les intervalles lus graphiquement ont la précision du diagramme.

### Q3.3

> [!INDICATION]
> Ajouter la frontière de fatigue au premier abaque et examiner les portions qui passent les deux filtres mécaniques.

> [!INDICATION]
> Reporter les familles compatibles sur le second abaque. Utiliser le plafond carbone avant de comparer les prix.

#### Solution

Le PA66 à 30–33 % de fibres de verre reste sous 70 MPa en fatigue et son empreinte carbone dépasse 6 kg de CO₂ par kg. Le PARA à 30 % de fibres de verre atteint au mieux le voisinage de 70 MPa en fatigue et coûte davantage que le TPU(r).

**Retenir un grade de TPU(r) à 30 % de fibres de verre longues** dans la zone de son domaine qui satisfait simultanément l'encadrement élastique et une limite de fatigue à $10^7$ cycles strictement supérieure à 70 MPa. Ce domaine monte vers 75 MPa en fatigue. Le second abaque situe le TPU(r) autour de 4,5 kg de CO₂ par kg et de 4,4 €/kg. Il est donc sous le plafond carbone et présente le prix le plus bas parmi les familles qui satisfont les critères.

Le problème impose des inégalités strictes pour la fatigue et le carbone. Dans le premier abaque, sélectionner la portion du domaine du TPU(r) au-dessus de la ligne 70 MPa et à droite de 128 MPa. Dans le second, ce matériau dispose d'une marge nette sous 6 kg de CO₂ par kg. Les diagrammes permettent de sélectionner la famille. Lors du choix d'une nuance précise, ses données doivent confirmer l'association des propriétés mécaniques requises.

> [!PIEGE]
> La limite élastique intervient dès la sollicitation statique. La limite de fatigue de DT10 correspond à une tenue en sollicitation répétée à $10^7$ cycles. Vérifier les deux propriétés du grade retenu.

## Activité 4 — Concevoir une pièce de liaison

La mise en position (MIP) fixe la géométrie relative des pièces. Le maintien en position (MAP) conserve ces contacts en service. Un appui plan associé à un centrage court définit la position axiale et la coaxialité. Contrôler ensuite que la trajectoire d'assemblage est possible avec le pignon en place.

### Q4.1

> [!INDICATION]
> Associer chaque diamètre de centrage à sa surface complémentaire, puis placer les deux plans d'appui.

> [!INDICATION]
> Lire le diamètre maximal du pignon dans DT14. Imaginer sa trajectoire jusqu'à la position coaxiale en gardant le pignon sur l'arbre.

#### Solution

Dans le détail A du DR3 à l'échelle 6, inscrire dans l'enveloppe une bague de diamètre extérieur nominal 21 mm dont les deux portées de centrage ont l'axe de l'arbre moteur. Prolonger les axes des passages de vis dans la bague en laissant les vis hors du tracé.

| Interface | Mise en position | Ajustement et condition axiale |
|---|---|---|
| Moteur–bague | Appui plan sur la face du moteur et centrage sur son bossage de 6 mm par un logement à fond semi-circulaire. | Ø6 $\mathrm{G10/h8}$ avec jeu de montage. Limiter la hauteur de la lèvre à 1,6 mm et dégager le bossage jusqu'à sa saillie maximale de 2,0 mm. |
| Bague–corps | Centrage de la périphérie de la bague dans le lamage de 21 mm et appui de sa face annulaire sur le fond du lamage. | Ø21 $\mathrm{H10/g10}$ avec jeu de montage. L'épaisseur minimale de la bague entre ses plans d'appui doit dépasser la profondeur maximale du lamage, soit 3,1 mm, pour laisser un jeu entre le corps et le moteur. |

Le pignon monté peut atteindre 7,02 mm de diamètre (DT14). Dans le voile, ménager une entrée traversante décentrée de diamètre minimal supérieur à 7,02 mm, reliée au logement de centrage ouvert. Élargir la cavité sous la lèvre sur toute la trajectoire du pignon jusqu'à sa position coaxiale. Le pignon traverse l'entrée, puis la bague coulisse transversalement sur le moteur jusqu'au fond du logement. Plaquer le bossage contre le fond semi-circulaire entre les joues tangentes et maintenir cet appui pendant le serrage. La cavité dégage le pignon en rotation.

Reporter sur le détail A **les deux appuis, les deux ajustements et les jeux axiaux entre corps et moteur et entre lèvre et pignon**. Pour ce dernier jeu, la valeur minimale est de $(7{,}10-5{,}05)-1{,}60=0{,}45$ mm d'après DT14. Le maintien se fait par les deux vis axiales M2,5 côté moteur et les trois vis radiales autotaraudeuses côté corps.

Pour contrôler le tracé, appeler $j_{d}$ le jeu diamétral d'un centrage et comparer les deux valeurs les plus défavorables.

$$j_{d,\min} = D_{\text{alésage},\min} - D_{\text{portée},\max}$$

Le logement G10 sur le bossage h8 et le lamage H10 sur la périphérie g10 donnent un jeu diamétral positif. Le jeu radial vaut la moitié du jeu diamétral. Le contour extérieur du DR4 ne permet pas de faire déborder un épaulement sur la face d'entrée du corps. En prenant appui au fond du lamage, la bague d'épaisseur $e_b$ doit dépasser axialement du corps même lorsque la profondeur du lamage est maximale.

$$J_{\mathrm{corps},\min} = e_{b,\min} - 3{,}1\ \mathrm{mm}$$

$$J_{\mathrm{corps},\min} > 0$$

Dans le cas le plus serré, l'extrémité la plus proche du moteur du pignon est à au moins 2,05 mm du plan d'appui. Cette position se déduit de DT14 par différence entre la distance totale minimale à la face éloignée du pignon et la hauteur maximale du pignon.

$$z_{\mathrm{pignon},\min} = (7{,}10 - 5{,}05)\ \mathrm{mm}$$

Une lèvre de centrage entièrement inscrite dans les 1,6 mm de hauteur minimale du bossage reste en amont du pignon. Dessiner le dégagement à la suite de la lèvre et conserver un espace libre autour du bossage jusqu'à son extrémité. Une fois le moteur vissé, la bague entre axialement dans le corps du réducteur jusqu'en appui au fond du lamage.

> [!METHODE]
> Pour vérifier une pièce de liaison, parcourir dans l'ordre l'introduction, la mise en appui et le serrage. Une coupe en position assemblée fournit les jeux locaux. Une vue de face du montage montre le passage nécessaire en cours d'introduction.

### Q4.2

> [!INDICATION]
> Repérer dans DR4 la famille d'axes qui correspond aux vis du moteur et celle des vis du corps. Suivre les deux plans de la coupe brisée.

> [!INDICATION]
> Projeter le voile et la paroi périphérique dans les deux vues d'extrémité. Examiner les jonctions de parois du point de vue de l'injection.

#### Solution

Tracer les vues du DR4 à l'échelle 4 suivant les axes de vis déjà indiqués.

| Vue | Formes à représenter |
|---|---|
| Face en coupe brisée B–B | À gauche sur l'axe 2, tracer la paroi extérieure de centrage, la portée d'appui au fond du lamage et un bossage percé radialement pour la vis plastique. À droite sur l'axe 5, tracer le passage axial lisse et le logement de tête ouvert côté réducteur. Au centre, représenter le voile, la lèvre et le dégagement inférieur du pignon. Hachurer les seules zones de matière coupées. |
| Dessus, côté moteur (sous B–B) | Contour de la bague, face d'appui du moteur, deux passages axiaux sur les axes 4 et 5 d'entraxe 14 mm et lumière en trou de serrure. Placer le centre de l'entrée sur la bissectrice entre 2 et 3, en haut à gauche du centre de cette vue. Raccorder l'entrée au logement central par les deux joues parallèles. |
| Dessous, côté réducteur (au-dessus de B–B) | Tracer la portée annulaire, l'accès aux deux têtes des vis moteur et le dégagement oblong du pignon, qui va de l'entrée en bas à gauche jusqu'au centre. Reporter en traits interrompus les trois avant-trous radiaux sur les axes 1, 2 et 3 espacés de 120°. |

Par exemple, une entrée de diamètre minimal 7,2 mm décalée de 3,6 mm et un dégagement de même largeur sous la lèvre laissent passer le pignon. Placer les axes des avant-trous à $3-1{,}6=1{,}4$ mm du plan d'appui au fond du lamage aux cotes nominales de DT13.

Relier les portées par un voile d'épaisseur sensiblement constante. Évider les surépaisseurs aux bossages, raccorder les parois par des congés et prévoir les dépouilles sur les faces non fonctionnelles. Les passages axiaux sont lisses puisque les filetages sont dans le moteur. Loger les têtes sans saillie côté réducteur en assurant la prise des vis M2,5 × 4 dans le moteur. Les avant-trous radiaux sont dimensionnés pour la prise des vis plastique de 1,6 mm. **La bague seule est dessinée sans cotation sur le DR4.**

Les trois vis du corps entrent depuis sa périphérie. Leur axe est parallèle au plan de la bague et se trouve à 1,6 mm nominalement du plan d'entrée du corps. Les vis du moteur entrent côté réducteur suivant des axes parallèles à l'arbre. Vérifier sur les trois vues que les avant-trous radiaux restent dans leurs bossages et que la lumière d'introduction reste hors de leurs zones d'ancrage. Reporter la lumière et son dégagement continu dans les deux vues d'extrémité. Dans B–B, représenter ces formes suivant leur intersection avec les plans de coupe.

> [!METHODE]
> Pour une bague injectée, une paroi périphérique mince et des nervures locales donnent du raidissement. Des bossages évidés gardent une épaisseur régulière au voisinage du voile et limitent les retassures.

## Activité 5 — Proposer une solution constructive d’un moule d’injection

Une contre-dépouille empêche la séparation suivant la direction d'ouverture du moule. Un tiroir libère d'abord les surfaces latérales par translation. Une broche fixe ou mobile crée un trou suivant son propre axe. Les trajectoires de ces éléments doivent être compatibles.

### Q5.1

> [!INDICATION]
> Repérer l'axe de l'ouverture du moule. Dans les coupes, chercher les surfaces qui emprisonneraient une empreinte déplacée suivant cet axe.

#### Solution

Le moule s'ouvre selon l'axe de la denture centrale. Les trois logements périphériques des satellites, fermés axialement par les deux flasques, imposent trois retraits radiaux séparés de 120°.

Sur la coupe B–B du DR5, les **trois évidements en V** entre les logements sont eux aussi pris entre les flasques. Chaque tiroir forme un logement et le V dont un flanc est parallèle à son retrait. Le second flanc s'écarte dans le sens de la sortie.

| Couleur du tiroir sur DR5 | Logement de satellite | Évidement en V associé |
|---|---|---|
| Bleu | À gauche | En haut à gauche |
| Rouge | En haut à droite | À droite |
| Vert | En bas à droite | En bas à gauche |

Pour chaque couleur, repasser les contours concernés en coupe et colorier sur les perspectives les joues du logement, les deux flancs du V et les faces internes des flasques bordant ces deux ouvertures. Laisser libres les nervures hachurées et les passages des axes obtenus par broches.

Sur B–B, chaque direction de retrait passe par le centre du logement correspondant. Sur A–A, repérer en bleu les faces en regard dans l'ouverture de gauche et en rouge celles du V à droite. Les flèches de B–B sont inversées entre DT15 et DR5. Le V associé au tiroir de gauche se trouve en bas à gauche sur DT15 et en haut à gauche sur DR5 et DR6. Projeter ensuite les mêmes surfaces sur la perspective. La denture droite centrale se démoule suivant son axe. Les cylindres des trous sont traités par les broches de la Q5.4.

### Q5.2

> [!INDICATION]
> Repérer en B–B toutes les surfaces affectées à une même couleur en Q5.1. Construire le profil du tiroir correspondant entre les deux flasques.

> [!INDICATION]
> Translater le profil tout entier selon la direction de retrait. Repérer les derniers points à franchir le contour extérieur du flasque.

#### Solution

Représenter le tiroir de gauche. En A–A, son nez fermé s'insère entre les deux flasques et vient au raccord du noyau. En B–B, tracer le nez principal suivant les joues du logement et l'arc du noyau Ø9. Au-dessus, ajouter sur le même tiroir une aile remplissant le V supérieur gauche. Réunir les deux reliefs à l'extérieur du Ø17,3 en réservant la nervure qui les sépare. Reproduire l'ensemble en position ouverte par translation vers la gauche jusqu'au dégagement du flasque.

Sur la position ouverte du DR6, porter **$L\approx 12{,}6$ mm** en B–B, du bord inférieur du nez principal au bord supérieur de l'aile. Les 8,2 mm de DT15 ne couvrent que le nez principal. À partir de l'axe de retrait, on mesure environ 4,1 mm vers le bas et 8,5 mm vers le haut. Porter **$H\approx 2{,}6$ mm** entre les faces du nez en A–A.

Coter la course parallèlement au retrait en B–B. Les deux coins du nez au raccord avec le noyau sont les derniers à dégager le flasque. À la demi-largeur de $6{,}6/2=3{,}3$ mm, la différence des distances à l'axe, en millimètres, donne

$$C_{\min}=\sqrt{8{,}65^2-3{,}3^2}-\sqrt{4{,}5^2-3{,}3^2}$$

$$\boxed{C_{\min}\approx 4{,}94\ \mathrm{mm}}$$

À l'échelle 2, les cotes réelles s'obtiennent en divisant les longueurs sur la feuille par deux. Sur un affichage redimensionné, utiliser la hauteur de 10,35 mm comme étalon en A–A et le diamètre extérieur de 17,3 mm en B–B. Dans l'axe du logement, le retrait de $8{,}65-4{,}5=4{,}15$ mm libérerait le milieu du nez, mais ses coins resteraient sous le flasque. À leur niveau, chaque distance horizontale se calcule par le théorème de Pythagore, avec le rayon pour hypoténuse.

```text
B–B        Fermé                       Ouvert
    ┌───────────────╮           ↑  ┌───────────────╮
    │              ╱  aile      │  │              ╱
    │       ┌─────╯             │  │       ┌─────╯
    │       │  nervure          L  │       │
    │       └─────╮             │  │       └─────╮←── C ─→┊
    │     nez    ( noyau )      │  │     nez    (        ( noyau )
    └─────────────╯             ↓  └─────────────╯

A–A    flasque supérieur                      flasque supérieur
         ───────                               ───────
    ────────────┐ noyau        ↑  ────────────┐       │ noyau
        nez     │              H      nez     │       │
    ────────────┘              ↓  ────────────┘       │
         ───────                               ───────
       flasque inférieur                      flasque inférieur
```

### Q5.3

> [!INDICATION]
> Comparer la course avec marge à la colonne Stroke. Comparer ensuite la section à usiner aux deux dimensions de la section brute du tiroir.

#### Solution

La course de l'unité doit couvrir le retrait minimal et la marge imposée.

$$C_{\mathrm{requis}} = C_{\min} + 0{,}5\ \mathrm{mm}$$

$$C_{\mathrm{requis}} \approx 5{,}4\ \mathrm{mm}$$

Les unités de DT17 dont les courses sont de 4,2 ou de 5,2 mm sont trop courtes. La référence **E 3310/18/18x14, type A**, offre une course de 6,2 mm. La largeur brute de 18 mm et la hauteur brute de 14 mm permettent d'usiner le nez et son aile sur une hauteur de 2,6 mm. Même centré sur l'axe du satellite, le brut offre 9 mm de chaque côté, ce qui couvre les 8,5 mm du côté de l'aile.

Dans DT17, $b$ et $s$ sont les dimensions de la section du tiroir usinable. La cote $b_2$ se rapporte à l'unité. L'unité 15/15x12 pourrait contenir les deux reliefs en les décentrant. Sa course de 5,2 mm laisse environ 0,3 mm de marge sur la mesure de 4,9 mm, alors que le sujet prescrit 0,5 mm.

### Q5.4

> [!INDICATION]
> Suivre séparément la trajectoire de la broche et celle du tiroir de la solution 1. Localiser le volume commun.

> [!INDICATION]
> Pour les deux propositions, agir sur la longueur des broches ou sur l'ordre des mouvements.

#### Solution

La solution 1 du DR7, à broche traversante maintenue en place, est rejetée. La broche traverse le nez et le verrouille dans le sens du retrait radial.

| Proposition pour le DR7 | Tracé dans le plan du trou | Faisabilité et validation |
|---|---|---|
| Solution 2, deux broches coaxiales opposées | Dessiner une broche dans l'empreinte fixe et une dans l'empreinte mobile. Chacune traverse le flasque voisin et s'arrête sur la face correspondante du tiroir. | Valider. Les pointes s'appuient en fermeture et laissent le tiroir coulisser. Aligner et régler les deux broches pour obtenir les deux portées coaxiales et éviter une bavure à la jonction. |
| Solution 3, broche traversante à retrait commandé | Dessiner une broche guidée dans la partie mobile, traversant les deux flasques et le nez, et une flèche axiale de retrait qui la dégage entièrement du nez. | Valider avec une commande séquencée. Rétracter d'abord la broche après solidification, puis ouvrir le moule pour actionner le tiroir. La broche unique garantit l'alignement des deux portées. |

Répéter le principe sur les trois axes espacés de 120°, sur le cercle de diamètre 12,6 mm, pour former les trous de diamètre 1,45 H10 du DT15. **La solution 2 convient à l'ouverture du moule avec les tiroirs standard de DT17.**

Le DR7 est une coupe dans un flasque puis dans le logement de satellite. Représenter les deux variantes sur le même axe vertical. Répéter le dessin pour les trois axes de satellites dans le moule.

```text
Deux broches courtes         Broche commandée en fermeture
     broche fixe                        │
         │                      flasque supérieur
 flasque supérieur                      │
          ─ face sup.       tiroir ─────│───── nez
 tiroir ←   nez                         │
          ─ face inf.           flasque inférieur
 flasque inférieur                      ↓ retrait axial
         │
    broche mobile
```

Le montage à deux broches demande des portées guidées en regard ainsi qu'un appui réglé sur les faces du tiroir. Le montage à broche unique demande une course axiale de retrait et un enchaînement des mouvements qui garantisse la liberté du tiroir au premier déplacement du moule.

### Q5.5

> [!INDICATION]
> Placer ce qui forme la pièce de part et d'autre du plan de joint. Relier chaque organe mobile au côté qui le porte.

> [!INDICATION]
> Suivre la matière depuis la buse jusqu'à l'empreinte, puis suivre séparément la pièce et la grappe à l'ouverture.

#### Solution

Sur le DR8, compléter le moule fermé avec les éléments suivants.

| Organe | Placement dans la coupe |
|---|---|
| Empreintes et noyau | La partie fixe forme le pignon au-dessus du plan de joint. Depuis la partie mobile, tracer le noyau axial étagé Ø9, Ø7,2 puis Ø2,5. Le prolonger par une broche Ø1,5 en appui sur l'empreinte fixe pour le trou débouchant du pignon. |
| Tiroir | Prolonger le tiroir de gauche vers le noyau par le nez du logement. Son aile latérale qui forme le V est hors du plan de coupe. Répéter le tiroir complet à 120° et 240° autour de l'axe de la pièce. |
| Broches | Faire partir deux broches courtes coaxiales des empreintes opposées pour chaque axe de satellite. Les extrémités affleurent sur les faces opposées du nez en fermeture. |
| Éjection | Partir des plaques d'éjection mobiles et placer les tiges sous des surfaces pleines du flasque, réparties autour du noyau. Placer un arrache-carotte et un éjecteur du canal du côté mobile. |
| Alimentation | Relier la buse du côté fixe au canal de distribution au plan de joint. Dessiner un seuil tunnel oblique vers un flasque, hors du passage des tiroirs et des broches. |

À l'ouverture, les coulisses dégagent les contre-dépouilles et la carotte est entraînée du côté mobile. Éjecter ensuite la pièce et la grappe. Le déplacement de la grappe au seuil tunnel provoque **la séparation automatique du canal et de la pièce**.

Prendre pour repères la buse à droite, le tiroir déjà dessiné à gauche et la pièce au centre de la coupe. Partir de la buse et faire descendre la carotte jusqu'au plan de joint. Disposer le canal et le seuil dans un secteur libre du moule, puis suivre séparément les trajets d'éjection.

```text
 Partie fixe       empreinte, broche courte         buse
                           │                          │
 Plan de joint ────────────┼──────────────────── canal
                           │              seuil tunnel
 Partie mobile   tiroir → nez  pièce ←──────────────╯
                           │    noyau
                        broche  éjecteurs ↑          ↑ grappe
                                   plaques d'éjection
```

Au recul de la partie mobile, le mécanisme standard retire le nez et l'arrache-carotte entraîne l'alimentation froide. Quand les surfaces de la pièce sont libres, les tiges poussent le flasque mobile. Prévoir l'éjection du canal de sorte que la liaison au seuil mince se cisaille lors du dégrappage. Positionner les tiges en dehors du passage des tiroirs pour ne pas marquer les logements des satellites.

## Activité 6 — Adapter une solution de découpe / emboutissage

La longueur développée suit la fibre neutre et additionne des segments et des arcs tangents. En découpe, l'effort dépend de l'aire cisaillée. Dans une mise en bande progressive, chaque coup de presse peut charger plusieurs postes sur des pièces à différents stades de fabrication.

### Q6.1

> [!INDICATION]
> Prolonger les droites du profil et repérer les tangences. Vérifier si chaque flèche de rayon aboutit à la face intérieure ou extérieure du pli.

> [!INDICATION]
> Passer à la fibre neutre à mi-épaisseur. Décomposer un demi-profil en trois segments et deux quarts de cercle.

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

Par symétrie, on peut parcourir le demi-profil suivant.

| Élément de la fibre neutre | Contribution sur un demi-profil |
|---|---|
| Demi-sommet horizontal | 10,5 mm |
| Quart de cercle au sommet | Rayon de 3,4 mm |
| Branche verticale | 10,7 mm |
| Quart de cercle au pied | Rayon de 0,9 mm |
| Patte horizontale | 5,7 mm |

La hauteur de 15 mm est cotée entre la face intérieure du sommet et la face inférieure du pied. Les fibres neutres correspondantes sont toutes deux décalées vers le haut de 0,4 mm. La différence de niveau reste donc égale à la cote donnée.

> [!PIEGE]
> Le rayon du pied est coté sur la face convexe. La fibre neutre est à un rayon plus petit de 0,4 mm. Au sommet, le rayon intérieur de 3 mm augmente de 0,4 mm lorsqu'on passe à la fibre neutre.

### Q6.2

> [!INDICATION]
> Dégager des cotes de la bride plate une marge transversale totale. La même marge peut être reportée sur le nouveau développé.

#### Solution

La bande de la bride plate est plus large que sa pièce de 6,5 mm. En conservant cette marge transversale totale et le pas inchangé de 14 mm, on obtient

$$B_{\mathrm{U}} = L_{\mathrm{dev}} + (44 - 37{,}5)\ \mathrm{mm}$$

$$\boxed{B_{\mathrm{U}} \approx 74\ \mathrm{mm}}$$

La marge de rive vaut 3,25 mm de chaque côté si la bande est centrée. La longueur développée s'étale dans la largeur de la bande. Le pas est mesuré le long du sens d'avance et reste de 14 mm.

### Q6.3

> [!INDICATION]
> Faire la différence des longueurs cisaillées en suivant chacun des bords dont la longueur change. Ramener la résistance à des N/mm².

> [!INDICATION]
> Pour l'effort de cambrage, compter les lignes qui sont effectivement pliées au fil des postes et former la longueur totale correspondante.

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

L'allongement d'un bord vaut environ 29,8 mm. Les deux bords représentent ensemble environ 59,6 mm supplémentaires à cisailler. L'épaisseur et la résistance au cisaillement donnent la force par millimètre de coupe.

$$eR_g = 352\ \mathrm{N/mm}$$

Le cisaillement équivalent pour le cambrage est évalué sur 38 mm de lignes de pliage. Le coefficient 0,10 multiplie l'effort de coupe sur cette longueur. Les deux plis d'extrémité et les deux plis du sommet sont réalisés sur des postes différents, au cours des frappes sur les pièces successives.

### Q6.4

> [!INDICATION]
> Faire le bilan des opérations qui chargent la presse dans l'outil à suivre. Convertir la capacité admissible dans la même unité que les efforts.

#### Solution

En cumulant les efforts d'un outil à suivre, on additionne la découpe initiale, son supplément, l'emboutissage inchangé et le cambrage.

$$F_{\mathrm{U}} = 43\ \mathrm{kN} + \Delta F_{\text{déc}} + 26\ \mathrm{kN} + F_{\mathrm{camb}}$$

$$F_{\mathrm{U}} \approx 91{,}3\ \mathrm{kN}$$

La presse de 15 tonnes-force, limitée à 80 %, fournit 12 tonnes-force utiles.

$$F_{\mathrm{adm}} = 0{,}8 \times 15\,000\ \mathrm{kg} \times g$$

$$F_{\mathrm{adm}} \approx 117{,}7\ \mathrm{kN}$$

**La presse de 15 t convient en effort** puisque 91,3 kN restent inférieurs à 117,7 kN.

Une tonne-force vaut environ 9,81 kN. Le total calculé vaut environ 9,3 tonnes-force, soit environ 62 % de la capacité nominale. La marge sous le seuil autorisé vaut environ 26,4 kN pour les hypothèses de calcul du sujet.

### Q6.5

> [!INDICATION]
> Comparer les silhouettes aux deux positions du poinçon. Identifier les deux plis créés au dernier poste et tracer la trajectoire des pattes déjà formées.

> [!INDICATION]
> En fin de course, reconstruire les surfaces d'outil à partir des deux faces de la tôle. Reporter la matrice au même endroit dans les deux vues.

#### Solution

Le DR9 montre qu'au dernier poste les deux plis des extrémités sont déjà formés. Le dernier cambrage rabat les branches autour des deux plis supérieurs de la bride en U.

| Position | Matrice fixe sous la bande | Poinçon mobile au-dessus de la bande |
|---|---|---|
| PMH, avant pliage | Tracer un formeur central sous le méplat du sommet, avec deux épaules arrondies. Prévoir le dégagement des branches et des pattes sur les côtés. | Tracer un profil enveloppant relevé, avec deux joues qui rabattront les branches. Les deux joues descendent entre les pattes déjà relevées, de part et d'autre du formeur. |
| PMB, après pliage | Garder la même position. Épouser le profil intérieur des deux épaules de rayon 3 mm et des deux branches, avec une largeur intérieure nominale de 27 mm. | Descendre le profil autour du formeur. Tracer aux épaules un profil complémentaire de rayon nominal 3,8 mm, séparé de la matrice par l'épaisseur nominale de 0,8 mm. Espacer les faces internes des joues de $27+2\times 0{,}8=28{,}6$ mm. Arrêter les joues au-dessus des plis de pied pour dégager les pattes. |

Ménager un dégagement dans le profil au droit de l'embouti du sommet afin de le conserver. **La position de la matrice est commune aux deux croquis et le poinçon seul se translate.**

La matrice sert de forme à l'intérieur du profil en U renversé dans la vue du DR9. Le poinçon peut être dessiné avec deux joues symétriques qui poussent les branches à l'extérieur de cette forme. En PMH, garder les joues au-dessus des pattes et vérifier leur dégagement au cours de la rotation. En PMB, donner aux joues des dégagements latéraux autour des pattes horizontales. La section suivante indique les positions relatives des outils, à reporter sur les deux silhouettes fournies.

```text
         PMH                             PMB
     ██████████████████
     ███████    ███████
     ██              ██
     ██              ██
     ██              ██
     ██              ██

            ↓
 │                        │          ██████████████████
 │          ╭──╮          │          ███████╭──╮███████
 ╰──────────╯  ╰──────────╯          ██╭────╯  ╰────╮██
        ▒▒▒▒▒▒▒▒▒▒▒▒                 ██│▒▒▒▒▒▒▒▒▒▒▒▒│██
        ▒▒▒▒▒▒▒▒▒▒▒▒                 ██│▒▒▒▒▒▒▒▒▒▒▒▒│██
        ▒▒▒▒▒▒▒▒▒▒▒▒                 ██│▒▒▒▒▒▒▒▒▒▒▒▒│██
        ▒▒▒▒▒▒▒▒▒▒▒▒                   │▒▒▒▒▒▒▒▒▒▒▒▒│
        ▒▒▒▒▒▒▒▒▒▒▒▒               ────╯▒▒▒▒▒▒▒▒▒▒▒▒╰────

 █ Poinçon mobile     ▒ Matrice fixe     ─ Tôle
```

Raccorder les surfaces de formage avec les rayons de DT21 et conserver le jeu normal à la tôle. Le dégagement du motif central et des pieds permet de former les deux dernières épaules tout en conservant le résultat des postes précédents.

## Bilan

- **Rentabilité.** Écrire les coûts cumulés, puis isoler l'économie mensuelle qui finance l'investissement. La durée calculée dépend du taux de retour résiduel.
- **Conception et matériaux.** Identifier les surfaces qui transmettent les efforts, appliquer les seuils dans l'ordre, puis contrôler les jeux aussi bien à la position finale que pendant l'assemblage.
- **Moule.** Superposer les directions d'ouverture, de débrochage, de retrait latéral et d'éjection. Suivre le trajet de la matière et vérifier que le canal peut être séparé au seuil.
- **Tôlerie.** Refaire le développé à partir des rayons à la fibre neutre et exprimer tous les efforts en kN avant de conclure sur la presse.

Les exercices les plus directement transposables sont la comparaison de deux coûts cumulés (Q1.4), la sélection à partir de deux abaques (Q3.2–Q3.3), l'analyse de la trajectoire d'un tiroir (Q5.2–Q5.4) et le calcul de la longueur développée (Q6.1).
