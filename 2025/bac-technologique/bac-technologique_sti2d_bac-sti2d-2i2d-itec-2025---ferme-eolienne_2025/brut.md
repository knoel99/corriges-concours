# Bac technologique STI2D — bac STI2D 2I2D ITEC 2025 - Ferme éolienne 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f74506335b541e815611c55ecd68af075390e76c#diff-dbbe231dcda2261a4dddd1e4b3eece3ea89ffc198c8d6a7c01e4858d60f980c9) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure quatre heures. Elle étudie un projet de ferme de cinq éoliennes N117 de 2,4 MW. La partie commune, sur 12 points, porte sur l’implantation, la production, la rentabilité, la chaîne de puissance, le mât et la surveillance à distance. La partie spécifique ITEC, sur 8 points, étudie la vitesse du rotor, le vérin de calage et la liaison entre le moyeu et la pale. Les deux parties sont indépendantes et se rendent sur des copies séparées, avec tous les documents réponses.

## Partie commune

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

### Q1.1

#### Solution

Sur chacun des plans du DR1, tracer un cercle centré sur chaque éolienne, de rayon **2,5 fois le segment d’échelle de 200 m**. Il faut six cercles pour le projet 1 et cinq pour le projet 2. Le cercle d’E5 du projet 2 dépasse le bord nord du plan. Aucune habitation représentée ne se trouve à l’intérieur des disques. **Les deux implantations respectent donc la distance de 500 m pour les habitations du DR1.**

### Q1.2

#### Solution

Pondérations à reporter dans le DR2 d’après les effets décrits au DT1.

| Projet 1 | C1.1 | C1.2 | C1.3 | C1.4 | C1.5 | C1.6 | C1.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |

Les critères favorables sont l’absence d’implantation en zone à enjeu écologique et la compatibilité avec les pratiques agricoles. Les cinq autres décrivent des impacts défavorables.

| Projet 2 | C2.1 | C2.2 | C2.3 | C2.4 | C2.5 | C2.6 | C2.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

Les sept critères sont favorables. Le projet réduit notamment l’emprise au sol, l’effet barrière et l’impact visuel. Il éloigne les machines de la Mâtre et des zones humides.

### Q1.3

#### Solution

**Le projet 2 est le plus pertinent.** D’après le DR1, les deux projets satisfont la contrainte de distance. Le projet 2 obtient le meilleur bilan d’impact, avec un score de +7 contre −3. Sa largeur est ramenée de 1 600 à 1 100 m, ce qui réduit l’effet barrière pour les oiseaux. Il occupe moins de sol et limite l’impact visuel depuis les habitations du sud-est.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

### Q2.1

#### Solution

Le DT2 donne un facteur de charge éolien de 22 %. L’année retenue compte 8 760 h.

$$E_{\mathrm{an}}=f_c\,nP_{\mathrm n}\,\Delta t$$

$$E_{\mathrm{an}}=0{,}22\times 5\times 2{,}4\times 8\,760\ \mathrm{MWh}$$

$$\boxed{E_{\mathrm{an}}=23\,126{,}4\ \mathrm{MWh}}$$

### Q2.2

#### Solution

Un foyer consomme en moyenne 3,2 MWh par an hors eau chaude sanitaire et chauffage.

$$n_{\mathrm{foyers}}=\frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}$$

$$\frac{23\,126{,}4}{3{,}2}=7\,227$$

**La production annuelle correspond à la consommation de 7 227 foyers.**

### Q2.3

#### Solution

Les 7 000 foyers représentent un besoin annuel de $7\,000\times 3{,}2\ \mathrm{MWh}$, soit 22 400 MWh. La ferme produit **l’équivalent de la consommation annuelle des foyers des communes environnantes**, pour les usages considérés. L’électricité produite utilise une source renouvelable et peut se substituer à une partie de la production d’origine fossile. La comparaison porte sur des énergies cumulées sur l’année. L’injection sur le réseau et les besoins des foyers varient au cours du temps.

## Partie 3 — Ce projet est-il économiquement viable ?

### Q3.1

#### Solution

Soit $I$ l’investissement, $M$ la maintenance annuelle et $R_{\mathrm{an}}$ la recette annuelle. La puissance installée vaut 12 000 kW et la production retenue dans cette partie vaut 25 000 MWh par an.

$$I=c_{\mathrm{inst}}P_{\mathrm{inst}}$$

$$M=0{,}03I$$

$$R_{\mathrm{an}}=c_{\mathrm{achat}}E_{\mathrm{an}}$$

Application avec 1 500 € par kW installé et 100 € par MWh acheté.

| Investissement initial | Exploitation, entretien et maintenance par an | Recettes par an |
|---:|---:|---:|
| **18 000 k€** | **540 k€** | **2 500 k€** |

### Q3.2

#### Solution

Pour $t$ en années, les recettes et dépenses cumulées sont exprimées en k€.

$$R(t)=2\,500t$$

$$D(t)=18\,000+540t$$

Sur le DR4, tracer les droites à partir des points suivants.

| Grandeur | Légende de tracé | Ordonnée en k€ à 0 an | Ordonnée en k€ à 15 ans |
|---|---|---:|---:|
| Recettes | Trait plein | 0 | 37 500 |
| Dépenses | Trait interrompu (tirets) | 18 000 | 26 100 |

### Q3.3

#### Solution

Le seuil de rentabilité correspond à l’intersection des droites.

$$R(t_{\mathrm s})=D(t_{\mathrm s})$$

$$t_{\mathrm s}=\frac{I}{R_{\mathrm{an}}-M}$$

$$\frac{18\,000}{2\,500-540}\approx9{,}18$$

**L’investissement est récupéré après environ 9,18 ans, pendant la dixième année.** Le délai est inférieur à la durée de vie de 25 ans du DT3. Le projet est donc financièrement viable selon les hypothèses de l’étude.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

### Q4.1

#### Solution

Dans les trois étiquettes à contour plein du DR5, inscrire les formes suivantes dans le sens de circulation de l’énergie.

| Liaison repérée | Forme de l’énergie |
|---|---|
| Sortie du rotor vers l’arbre principal | **Mécanique** |
| Sortie du multiplicateur vers la génératrice | **Mécanique** |
| Sortie de la génératrice vers le convertisseur | **Électrique** |

### Q4.2

#### Solution

- **A — Énergie primaire.** Le vent apporte l’énergie cinétique disponible dans la nature.
- **B — Énergie secondaire.** L’électricité résulte de la conversion de l’énergie du vent et est injectée dans le réseau. L’énergie finale correspond à celle livrée à l’utilisateur après acheminement.

### Q4.3

#### Solution

**En rouge**, suivre le chemin du vent (A) vers le réseau (B).

Vent → rotor à pales → arbre principal → multiplicateur (train épicycloïdal puis train classique) → génératrice (rotor puis stator) → convertisseur → transformateur → réseau électrique.

**En vert**, repasser les liaisons d’information du DR5. Les deux mesures de position angulaire, celle des pales et celle de la nacelle, vont vers l’unité de contrôle-commande. Tracer aussi les quatre échanges à double sens entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

### Q4.4

#### Solution

Sur le DR6, partir de l’abscisse 5,5 m·s⁻¹, monter verticalement jusqu’à la courbe, marquer le point et lire son ordonnée par projection horizontale.

$$\boxed{P_v\approx1\,000\ \mathrm{kW}}$$

### Q4.5

#### Solution

Les rendements du DT4 se reportent dans les cinq cases grisées du DR5.

| Pale | Multiplicateur | Génératrice | Convertisseur | Transformateur |
|---:|---:|---:|---:|---:|
| **80 %** | **85 %** | **90 %** | **99 %** | **95 %** |

### Q4.6

#### Solution

Les rendements des blocs en série se multiplient.

$$\eta=\eta_p\eta_m\eta_g\eta_c\eta_t$$

$$\eta=0{,}80\times0{,}85\times0{,}90\times0{,}99\times0{,}95$$

$$\boxed{\eta\approx57{,}6\,\%}$$

Pour une éolienne, la puissance moyenne du vent imposée est de 1 MW. L’énergie électrique annuelle est donc

$$E_1=\eta P_v\Delta t$$

$$\boxed{E_1\approx5{,}04\times10^3\ \mathrm{MWh}}$$

### Q4.7

#### Solution

$$E_{\mathrm{parc}}=5E_1$$

$$E_{\mathrm{parc}}\approx25\,210\ \mathrm{MWh}$$

L’écart par rapport à 25 000 MWh est d’environ 210 MWh, soit 0,8 %. **L’estimation du bureau d’études est cohérente avec le modèle de rendement utilisé.**

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

### Q5.1

#### Solution

Le vent exerce des actions horizontales sur le mât vertical et sur le rotor. Ces actions transversales courbent le mât encastré à sa base. La sollicitation étudiée est la **flexion**.

### Q5.2

#### Solution

Entourer **la zone 1**, au pied du mât sur le DR7. Le moment fléchissant dû aux efforts horizontaux est maximal au voisinage de l’encastrement.

### Q5.3

#### Solution

$$s=\frac{R_e}{\sigma_{\max}}$$

$$\boxed{\frac{6{,}204\times10^8}{7{,}056\times10^7}\approx8{,}79}$$

### Q5.4

#### Solution

Le coefficient obtenu, 8,79, dépasse le minimum de 3. **Le mât résiste à la sollicitation étudiée avec une marge importante.**

### Q5.5

#### Solution

- Réduire l’épaisseur de la paroi dans les zones les moins sollicitées.
- Adopter un diamètre extérieur décroissant vers le sommet, en conservant une section plus large au pied, où le moment fléchissant est plus élevé.

Pour chaque géométrie modifiée, vérifier que la nouvelle contrainte maximale reste inférieure ou égale à $R_e/3$.

### Q5.6

#### Solution

$$g_V=\frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}}$$

$$\boxed{\frac{34{,}7-27{,}78}{34{,}7}\approx19{,}9\,\%}$$

Les piliers **environnemental** et **économique** sont directement concernés. La solution conique nécessite moins d’acier, ce qui réduit la quantité de matière première et l’énergie nécessaire à sa production. Elle réduit aussi le coût de la matière.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

### Q6.1

#### Solution

Le masque 255.255.255.0 du DR8 définit le réseau 210.119.73.0/24. Le routeur côté LAN et le serveur utilisent déjà 210.119.73.1 et 210.119.73.5. Une attribution possible est la suivante.

| Éolienne | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| Adresse IPv4 | 210.119.73.6 | 210.119.73.7 | 210.119.73.8 | 210.119.73.9 | 210.119.73.10 |

### Q6.2

#### Solution

Les 8 bits hôtes donnent 256 adresses. On réserve 210.119.73.0 au réseau et 210.119.73.255 à la diffusion. Sept adresses d’hôtes sont prises par les cinq éoliennes, le serveur et le routeur côté LAN. Le DR8 n’attribue pas d’adresse au commutateur.

$$n_{\mathrm{disponibles}}=2^8-2-7$$

**Il reste 247 adresses disponibles.**

### Q6.3

#### Solution

Les bits à 1 ont pour poids $2^6$, $2^5$, $2^3$ et $2^0$.

$$N=64+32+8+1$$

$$\boxed{N=105}$$

L’octet représente dix fois la fréquence réelle.

$$\frac{105}{10}=10{,}5$$

**Les pales tournent à 10,5 tr·min⁻¹.**

### Q6.4

#### Solution

Les 100 éoliennes sont réparties sur 20 réseaux locaux. Chaque site dispose de suffisamment d’adresses LAN et son routeur permet de transmettre les mesures par le WAN. La supervision peut identifier les données par site, puis par éolienne.

Un octet non signé code les entiers de 0 à 255. Avec le codage retenu, la valeur maximale représentable est 25,5 tr·min⁻¹ et le pas est 0,1 tr·min⁻¹. La vitesse maximale réelle de 13,2 tr·min⁻¹ correspond au code 132. **L’architecture permet la supervision des vingt sites et le codage couvre la plage demandée au pas requis.** La précision de la mesure dépend aussi du capteur, dont l’énoncé ne donne pas l’erreur.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — La vitesse de rotation du rotor est-elle conforme aux données du bureau d’études ?

### QA.1

#### Solution

Sur le plan mécanique, les efforts centrifuges sur les pales et leur liaison au moyeu croissent avec le carré de la fréquence de rotation. Une vitesse excessive augmente les contraintes et les risques de dégradation de la structure. Sur le plan acoustique, l’écoulement de l’air autour des pales, notamment à leurs extrémités, génère davantage de bruit lorsque leur vitesse augmente.

### QA.2

#### Solution

Le DTS1 indique une vitesse nominale du vent de **11 m·s⁻¹**. À cette abscisse, le DRS1 atteint le palier de **2 400 kW**, puissance électrique maximale de l’éolienne.

$$\omega_{\max}=\frac{2\pi N_{\max}}{60}$$

$$\omega_{\max}=\frac{2\pi\times13{,}2}{60}\ \mathrm{rad}\cdot\mathrm{s}^{-1}$$

$$\boxed{\omega_{\max}\approx1{,}38\ \mathrm{rad}\cdot\mathrm{s}^{-1}}$$

### QA.3

#### Solution

Le rotor est en **rotation par rapport à la nacelle autour d’un axe fixe passant par O**. Dans le modèle du DRS2, le point M décrit un cercle dans le plan du rotor, de centre O. Le diamètre balayé est de 116,8 m.

$$\frac{116{,}8}{2}=58{,}4$$

**Le rayon $R$ vaut 58,4 m.**

### QA.4

#### Solution

$$V_t=R\omega_{\max}$$

$$V_t\approx80{,}7\ \mathrm m\cdot\mathrm s^{-1}$$

$$\boxed{V_t\approx291\ \mathrm{km}\cdot\mathrm h^{-1}}$$

Sur le DRS2, reporter à partir de M un vecteur **horizontal vers la droite**, tangent au cercle et orienté dans le sens horaire. À l’échelle de 1 cm pour 20 m·s⁻¹, il mesure environ **4,04 cm**.

### QA.5

#### Solution

La vitesse de coupure du DTS1 est de 20 m·s⁻¹, soit 72 km·h⁻¹.

$$\lambda=\frac{V_t}{V_{\mathrm{vent}}}$$

$$\boxed{\frac{290}{72}\approx4{,}03}$$

### QA.6

#### Solution

La vitesse de bout de pale calculée est inférieure à 300 km·h⁻¹ et le TSR évalué avec les valeurs imposées dépasse 3. **Le rotor est conforme aux deux exigences du bureau d’études.**

## Partie B — Les composants hydrauliques du dispositif de calage sont-ils correctement dimensionnés ?

### QB.1

#### Solution

| Vitesse du vent | Valeur (DTS1) | Angle de calage |
|---|---:|---:|
| Démarrage | 3 m·s⁻¹ | **0°** |
| Coupure | 20 m·s⁻¹ | **90°**, position drapeau |

### QB.2

#### Solution

Renseigner les quatre branches du DRS3 d’après les symboles du DTS2.

| Solides liés | Liaison | Direction de l’axe | Point |
|---|---|---|---|
| Moyeu 16 et corps de vérin 19a | Pivot | $\vec{z}_0$ | A |
| Corps de vérin 19a et tige de vérin 19b | Pivot glissant | $\vec{x}_1$ | B |
| Moyeu 16 et pale 17 | Pivot | $\vec{z}_0$ | C |
| Tige de vérin 19b et pale 17 | Pivot | $\vec{z}_0$ | D |

### QB.3

#### Solution

Sur le DRS4, tracer l’arc de centre C et de rayon $CD$. Sur la demi-droite de calage à 90°, placer **D′**, image de D par la rotation de 90° dans le sens antihoraire indiqué. Tracer le nouvel axe du vérin, **la droite $(AD')$**. Sur le segment $[AD']$, placer **B′** à la distance $AB$ de A, puisque A et B sont des points du corps de vérin. A reste fixe dans le moyeu.

### QB.4

#### Solution

La course correspond à la diminution de la distance entre le point B du corps et l’extrémité D de la tige. Mesurer les deux longueurs et convertir à l’aide du segment d’échelle de 20 cm. On lit environ 1 460 mm pour $BD$ et 540 mm pour $B'D'$.

$$c_{\min}=BD-B'D'$$

$$\boxed{c_{\min}\approx920\ \mathrm{mm}}$$

### QB.5

#### Solution

Le dernier champ de la référence CD H2 MT4/100/70/950 donne la course de 950 mm. Elle dépasse de **30 mm** la course minimale imposée de 920 mm. **Le vérin couvre la plage de réglage de 90°.**

### QB.6

#### Solution

Dans les deux positions, la conduite 1 amène l’huile de la pompe au distributeur et la conduite 4 la ramène du distributeur au réservoir.

| Position du distributeur | Conduite 2, côté plein du piston | Conduite 3, côté tige | Case à cocher |
|---|---|---|---|
| **1** | Distributeur → vérin | Vérin → distributeur | **La tige sort** |
| **2** | Vérin → distributeur | Distributeur → vérin | **La tige rentre** |

### QB.7

#### Solution

La référence indique un diamètre de piston $D$ de **100 mm** et un diamètre de tige $d$ de **70 mm**. En sortie, l’huile pousse sur la section entière du piston.

$$S_1=\frac{\pi D^2}{4}$$

$$\boxed{S_1\approx7\,854\ \mathrm{mm}^2}$$

En rentrée, la section utile est celle de la couronne autour de la tige.

$$S_2=\frac{\pi(D^2-d^2)}{4}$$

$$\boxed{S_2\approx4\,006\ \mathrm{mm}^2}$$

### QB.8

#### Solution

À 250 bars, la pression d’alimentation vaut 25 N·mm⁻². Le modèle du sujet donne, avec un retour à pression négligeable,

$$F_2=pS_2$$

$$\boxed{F_2\approx100\ \mathrm{kN}}$$

À pression égale, $S_2<S_1$ implique $F_2<F_1$. **La rentrée limite donc la capacité du vérin à fournir un effort dans les deux sens.** Si le calage peut demander jusqu’à 110 kN, les 100 kN en rentrée sont insuffisants et le calcul de $F_1$ est inutile pour ce constat. Si les 110 kN sont lus comme le plafond annoncé par le texte, la rentrée respecte ce plafond. Dans ce cas, l’énoncé ne précise pas l’effort nécessaire au calage. On ne peut donc pas affirmer que 100 kN suffisent.

### QB.9

#### Solution

**La course convient. La validation en effort dépend du sens des 110 kN.** Pour un effort à garantir jusqu’à 110 kN, le vérin échoue en rentrée. Pour un plafond de 110 kN à respecter dans les deux sens, à pleine pression la surface pressurisée devrait rester au plus égale à

$$S_{\mathrm{lim}}=\frac{F_{\mathrm{lim}}}{p}$$

$$\frac{110\,000}{25}=4\,400$$

La surface $S_1$ vaut environ 7 854 mm², soit plus que les 4 400 mm² admissibles. En sortie, une alimentation directe à 250 bars pourrait donc excéder le plafond. **Le choix ne peut être validé en effort dans les conditions données.**

## Partie C — La liaison moyeu/pale résiste-t-elle à l’effort axial ?

### QC.1

#### Solution

La masse d’une pale vaut 8 300 kg (DTS1).

$$P=mg$$

$$P=8\,300\times9{,}81\ \mathrm N$$

$$\boxed{P=81\,423\ \mathrm N}$$

Pour les deux positions du DRS6, tracer $\vec P_{\mathrm{pale}}$ en vert depuis G, vertical vers le bas, sur **2,04 cm** à l’échelle de 40 000 N par centimètre.

### QC.2

#### Solution

Pour la force centrifuge, le rayon à utiliser est le rayon $OG$ de 15,4 m.

$$F_{\mathrm{cent}}=m\,OG\,\omega_{\max}^2$$

$$\boxed{F_{\mathrm{cent}}\approx244\ \mathrm{kN}}$$

Tracer en rouge à partir de G un vecteur **de 6,11 cm**, dirigé le long de la pale vers l’extérieur. Il pointe vers le bas en position basse et vers le haut en position haute.

### QC.3

#### Solution

En position haute, le poids et la force centrifuge sont de sens opposés. La norme de l’effort axial du moyeu vaut alors environ 163 kN. En **position basse**, le poids et la force centrifuge sont de même sens. Leur somme donne le cas le plus contraignant.

$$E_{\max}=P+F_{\mathrm{cent}}$$

$$\boxed{E_{\max}\approx326\ \mathrm{kN}}$$

La force du moyeu sur la pale équilibre cette somme. Sur la pale basse du DRS6, tracer en bleu depuis E un vecteur **vertical vers le haut**, de **8,14 cm** à l’échelle.

### QC.4

#### Solution

L’effort axial maximal de 326 kN est inférieur à la limite de 1 000 kN fixée par le bureau d’études.

$$s=\frac{F_{\mathrm{lim}}}{E_{\max}}$$

$$\boxed{s\approx3{,}07}$$

**La liaison résiste à l’effort axial dans les deux positions étudiées.**

## Bilan

Le projet d’implantation à cinq éoliennes présente le meilleur bilan d’impact. Le parc fournit l’équivalent des besoins annuels visés et l’investissement est récupéré pendant la dixième année dans le modèle économique du sujet. Le rendement de chaîne confirme l’ordre de grandeur de 25 000 MWh par an. Le mât, la surveillance, la vitesse du rotor et la liaison moyeu/pale satisfont les critères étudiés. Le vérin couvre la course demandée, avec une réserve sur la validation en effort liée au seuil de 110 kN.
