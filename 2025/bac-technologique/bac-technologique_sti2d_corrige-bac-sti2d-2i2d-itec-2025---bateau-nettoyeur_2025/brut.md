# Bac technologique STI2D — 2I2D ITEC 2025 · Le bateau nettoyeur des mers · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/133df8a10591949d0bdb424da51abeff981fe70c#diff-a939a40acb3595fedd46af8e0b9046c9d4254d7dc9fe2feb0768132b9ef95ee6) |

## Présentation du sujet

L’épreuve de 2I2D dure **4 h**. Elle porte sur le **Manta**, un navire conçu pour collecter et valoriser les déchets plastiques en mer. La partie commune étudie l’utilité du projet, les quantités traitées, les économies de fioul et le matériau de la coque. La partie spécifique ITEC porte sur la grue de levage et la résistance de son bras.

## Partie commune (12 points)

Les 20 questions de cette partie sont prévues pour 2 h 30.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

### Q1.1

#### Solution

Le DT1 fournit deux arguments pour chacun des **trois piliers du développement durable**.

| Pilier | Premier argument | Second argument |
|---|---|---|
| **Économique** | La pollution plastique coûte environ 13 milliards d’euros au tourisme et à la pêche. | À l’horizon 2040, les coûts de gestion pourraient exposer entreprises et pouvoirs publics à un risque annuel de 670 milliards de dollars américains. |
| **Social** | Une personne ingère ou inhale environ 121 000 microparticules de plastique par an. | La pollution compromet l’accès à l’eau potable et la lutte contre les maladies dans les communautés les moins équipées. |
| **Environnemental** | La pollution plastique touche 3 800 espèces. | Elle entraîne la mort d’environ 1,5 million d’animaux par an. |

### Q1.2

#### Solution

Au débit massique moyen $q_m$ de 17 tonnes par minute, la masse rejetée pendant une durée $\Delta t$ vaut $M_{\mathrm{rejets}}=q_m\,\Delta t$. Pour une année de 365 jours,

$$17\times 60\times 24\times 365=8\,935\,200\ \mathrm{t}.$$

Pour un objectif de collecte de 500 t, la fraction des rejets que le navire peut retirer vaut

$$p=\frac{M_{\mathrm{collecte}}}{M_{\mathrm{rejets}}}.$$

$$\boxed{p=\frac{500}{8\,935\,200}\times 100\,\%\approx 0{,}0056\,\%}$$

### Q1.3

#### Solution

D’après le DT2, le Manta doit **naviguer en haute mer** en consommant le moins d’énergie possible, **limiter son empreinte carbone** en utilisant le vent et en produisant l’électricité de ses équipements, et **sensibiliser les populations** en accueillant du public à quai pour des conférences et des activités pédagogiques.

La mise en situation ajoute l’**accueil de scientifiques** pour localiser, caractériser et quantifier les nappes de déchets. Le DT3 indique la présence d’un laboratoire à bord.

### Q1.4

#### Solution

**La collecte a un effet local, mais sa portée mondiale reste faible.** En retirant 500 t de plastique en un an, le Manta compenserait moins de 0,006 % des rejets de cette même année. Les études scientifiques permettent de mieux cibler les interventions. La sensibilisation du public et la diffusion de procédés de traitement peuvent réduire les rejets à la source et prolonger l’action du navire.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

### Q2.1

#### Solution

D’après le DT4, les quatre moyens sont complémentaires.

- Les **tapis roulants inclinés** récupèrent les déchets qui passent entre les coques.
- Les **filets de surface** tractés à l’arrière interceptent les déchets flottants jusqu’à 1 m de profondeur.
- La **grue** extrait les gros débris.
- Les **deux bateaux Mobula** interviennent dans les passages étroits ou peu profonds.

### Q2.2

#### Solution

Avec le facteur de conversion $k$ du sujet et la vitesse en nœuds $V_n$, on a $V_C=kV_n$.

$$V_C=2{,}5\times 1{,}857\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_C\approx 4{,}64\ \mathrm{km\,h^{-1}}}$$

Les filets balaient une bande de largeur $L_m$ de 58 m, soit 0,058 km. La surface ratissée par heure vaut $S_R=L_m V_C$.

$$\boxed{S_R\approx 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

### Q2.3

#### Solution

Pour les seuls filets, la masse collectée pendant $\Delta t$ vaut

$$M=\sigma_d S_R\,\Delta t.$$

Avec la valeur arrondie de $S_R$ et une densité de 250 kg par km², on obtient en une heure

$$M_h=250\times 0{,}269\times 1\ \mathrm{kg}.$$

Cela représente **67,25 kg, soit environ 67,3 kg en une heure**. Le DT4 donne 20 h de collecte par jour.

$$M_j=20\times 67{,}25\ \mathrm{kg}$$

$$\boxed{M_j=1{,}345\ \mathrm{t}}$$

En conservant toutes les décimales de $S_R$, on trouve 1,346 t, soit également **environ 1,35 t par jour**.

### Q2.4

#### Solution

Sur le DR1, on trace la verticale à partir de **22 h** jusqu’à la droite de traitement, puis l’horizontale jusqu’à l’axe des masses. Les deux traits de construction restent apparents. La capacité lue est d’environ **1,75 t par jour**.

Les quatre modes de collecte fournissent ensemble 1,70 t par jour. **L’unité peut traiter la totalité de la collecte**, avec une marge d’environ 0,05 t, soit 50 kg par jour.

### Q2.5

#### Solution

Pour $N$ jours de collecte à raison de $M_{\mathrm{tdr}}$ par jour, la masse annuelle est $M_{\mathrm{tot}}=N M_{\mathrm{tdr}}$. Le DT4 prévoit 300 jours d’activité.

$$\boxed{300\times 1{,}70\ \mathrm{t}=510\ \mathrm{t}}$$

La capacité quotidienne étant suffisante, **l’objectif de 500 t par an est atteint**, avec une marge de 10 t.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

### Q3.1

#### Solution

L’énergie photovoltaïque produite en une journée vaut $E_{\mathrm{PV},j}=P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$. Les panneaux fournissent en moyenne 110 kW pendant 6 h.

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kWh}}$$

### Q3.2

#### Solution

Pour les 21 journées types, l’énergie à inscrire dans la dernière case de la ligne « Panneaux photovoltaïques » du DR2 est $E_{\mathrm{PV}}=N_j E_{\mathrm{PV},j}$.

$$\boxed{21\times 660\ \mathrm{kWh}=13\,860\ \mathrm{kWh}}$$

### Q3.3

#### Solution

Les deux lignes à compléter sur le DR2 se déduisent du DT3. La puissance éolienne est celle des **deux éoliennes réunies**.

| Équipement | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| Éoliennes à axe vertical | 12 kW (2 fois 6 kW) | 25 % |
| Hydrogénérateurs | 160 kW | 83 % |

### Q3.4

#### Solution

Pour une disponibilité de $a$ exprimée en pourcentage, la puissance réellement disponible est

$$P_{\mathrm{disp}}=P_{\max}\frac{a}{100}.$$

| Équipement | Calcul en kW | Puissance à reporter sur le DR2 |
|---|---:|---:|
| Éoliennes | $12\times 0{,}25$ | **3 kW** |
| Hydrogénérateurs | $160\times 0{,}83$ | **132,8 kW**, arrondis à **133 kW** |

L’unité de valorisation a une puissance maximale de 57 kW. Sa disponibilité étant nulle pendant le transit, elle fournit **0 kW**.

### Q3.5

#### Solution

La navigation dure $t_{\mathrm{nav}}=N_j t_j$, soit 420 h pour 21 jours de 20 h. L’énergie de chaque équipement vaut $E=P_{\mathrm{disp}}\,t$ sur sa durée de fonctionnement.

| Équipement | Calcul en kWh avec les puissances du DR2 | Énergie du transit |
|---|---:|---:|
| Panneaux photovoltaïques | $110\times 6\times 21$ | 13 860 kWh |
| Éoliennes | $3\times 420$ | 1 260 kWh |
| Hydrogénérateurs | $133\times 420$ | 55 860 kWh |
| Unité de valorisation | $0\times 420$ | 0 kWh |
| **Total à bord** | $13\,860+1\,260+55\,860$ | **70 980 kWh** |

En conservant 132,8 kW pour les hydrogénérateurs, on obtient 55 776 kWh pour ces derniers et **70 896 kWh** au total. L’écart provient de l’arrondi de la puissance.

### Q3.6

#### Solution

Sans production renouvelable, les générateurs diesel doivent fournir les 110 MWh du transit. Pour une consommation spécifique $c$ de 215 g par kWh, la masse de fioul est $m_f=E_{\mathrm{gl}}c$.

$$m_f=110\,000\times 215\ \mathrm{g}$$

Cette masse représente 23,65 t. Au prix $C_f$ de 1 000 € par tonne, la dépense vaut $D=m_f C_f$.

$$\boxed{D=23\,650\ \text{euros}}$$

### Q3.7

#### Solution

Pour la suite, l’énoncé fixe la production embarquée à **72 MWh**. Le taux de couverture est $p=E_{\mathrm{emb}}/E_{\mathrm{gl}}$.

$$\boxed{p=\frac{72}{110}\times 100\,\%\approx 65{,}5\,\%}$$

**La couverture est conforme à la plage annoncée de 40 % à 75 %.**

### Q3.8

#### Solution

L’énergie fournie à bord remplace 72 000 kWh de production diesel. La masse de fioul économisée vaut $m_{\text{économisée}}=E_{\mathrm{emb}}c$.

$$72\,000\times 215\ \mathrm{g}=15\,480\,000\ \mathrm{g}$$

On évite ainsi l’achat de 15,48 t de fioul. L’économie par transit vaut $G=m_{\text{économisée}}C_f$.

$$\boxed{G=15\,480\ \text{euros}}$$

### Q3.9

#### Solution

Le nombre de transits équivalents pour amortir l’investissement $K$ est $n=K/G$.

$$n=\frac{690\,000}{15\,480}$$

Il faut environ 44,57 transits. Le seuil est donc atteint **au cours du 45e transit**. En comptant 21 jours par transit et 365 jours par an, sans interruption, la durée de retour simple vaut

$$T=\frac{21}{365}\,\frac{K}{G}.$$

$$\boxed{T\approx 2{,}56\ \mathrm{ans}}$$

Cela représente environ 936 jours de transit. **Le projet est « discutable »** selon la grille des investisseurs, car le délai est compris entre 2 et 3 ans.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

### Q4.1

#### Solution

Chaque avantage vaut $+1$ et chaque inconvénient $-1$. On attribue les notes d’après les fiches du DT5 et on additionne chaque ligne du DR3.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

Le DT5 décrit l’acier comme très résistant aux chocs et exigeant une surveillance régulière de la corrosion. Ces caractéristiques justifient **+1 en résistance aux chocs et −1 en entretien**. Le DR3 fourni dans le corrigé intervertit ces deux notes, sans changer le total.

### Q4.2

#### Solution

**L’acier est retenu** avec le meilleur total, +1. Il résiste aux chocs, supporte les charges lourdes et se recycle facilement. Sa masse élevée et la nécessité de le protéger contre la corrosion constituent ses deux inconvénients.

## Partie spécifique (8 points) — Innovation technologique et éco-conception

Les 12 questions de cette partie sont prévues pour 1 h 30. Le bras télescopique de la grue porte en D un filet dont la masse totale en charge vaut 10 t.

## Partie A — Comment choisir le vérin de levage de la grue ?

### QA.1

#### Solution

On isole le vérin, formé du corps (2) et de la tige (3). Son poids est négligé. En équilibre sous deux forces, il subit des actions de même droite support, de même norme et de sens opposés. Pour soutenir le bras, le vérin travaille **en compression**. Le bilan des actions mécaniques extérieures (BAME) du DRS1 est donc le suivant.

| Action sur le vérin | Point | Direction | Sens | Norme |
|---|:---:|:---:|---|---:|
| Socle sur vérin $\vec B_{0\to(2+3)}$ | B | $(BC)$ | de B vers C | 437 500 N |
| Bras sur vérin $\vec C_{1\to(2+3)}$ | C | $(BC)$ | de C vers B | 437 500 N |

### QA.2

#### Solution

La masse de la charge est de 10 000 kg. Avec la pesanteur du sujet, la norme de l’action exercée en D vaut $P=mg$.

$$\boxed{10\,000\times 10\ \mathrm{N}=100\,000\ \mathrm{N}}$$

À l’échelle de 25 000 N par centimètre, la longueur de la flèche est $\ell_P=P/25\,000$ en centimètres. **On trace en D une flèche verticale de 4 cm vers le bas, représentant 100 000 N.**

### QA.3

#### Solution

Sur le bras (1), l’action en C est opposée à celle du bras sur le vérin. Les trois forces coplanaires en équilibre ayant des directions non parallèles, leurs supports se coupent en un même point. On appelle I l’intersection de $(BC)$ et de la verticale de D. La réaction en A a donc pour support $(AI)$. Elle est orientée vers la droite pour compenser la composante horizontale de l’effort du vérin.

| Action sur le bras (DRS2) | Point | Direction | Sens | Norme connue |
|---|:---:|:---:|---|---:|
| Vérin $\vec C_{(2+3)\to 1}$ | C | $(BC)$ | de B vers C | 437 500 N d’après le DRS1 |
| Socle $\vec A_{0\to 1}$ | A | $(AI)$ | de A vers I | À déterminer en QA.5 |
| Charge $\vec P_{\mathrm{charge}\to 1}$ | D | $(DI)$ | de D vers I | 100 000 N |

### QA.4

#### Solution

Sur le DRS3, on reporte le vecteur de la charge **depuis E, verticalement vers le bas, sur 4 cm**. On note F son extrémité. Le segment orienté de E vers F est le premier côté du triangle des forces. Sur le bras, la charge reste appliquée en D.

### QA.5

#### Solution

La somme vectorielle des actions sur le bras est nulle.

$$\vec P_{\mathrm{charge}\to 1}+\vec A_{0\to 1}+\vec C_{(2+3)\to 1}=\vec 0$$

On utilise les parallèles à $(AI)$ par F et à $(BC)$ par E sur le DRS3. Leur intersection G ferme le triangle dans l’ordre E, F, G, E. On mesure les côtés sur le DRS3 et on multiplie leur longueur en centimètres par 25 000 pour reporter les normes en newtons dans le DRS2.

| Côté orienté | Action | Longueur sur le DRS3 | Norme à reporter dans le DRS2 |
|---|---|---:|---:|
| De E vers F | Charge | 4 cm | 100 000 N |
| De F vers G | Socle | ≈ 14,1 cm | **≈ 352 500 N** |
| De G vers E | Vérin | ≈ 17,5 cm | **≈ 437 500 N** |

### QA.6

#### Solution

Pour le dimensionnement hydraulique, l’énoncé donne un effort de **425 000 N** sous une pression de 21,14 MPa, soit 21,14 N par mm². La relation $F=pS_{\mathrm{piston}}$ donne

$$S_{\mathrm{piston}}=\frac{F}{p}.$$

$$\boxed{\frac{425\,000}{21{,}14}\ \mathrm{mm^2}\approx 20\,104{,}07\ \mathrm{mm^2}}$$

### QA.7

#### Solution

La section circulaire du piston vaut $S_{\mathrm{piston}}=\pi d_{\mathrm{piston}}^2/4$. On en déduit

$$d_{\mathrm{piston}}=\sqrt{\frac{4S_{\mathrm{piston}}}{\pi}}.$$

$$\boxed{d_{\mathrm{piston}}\approx 160\ \mathrm{mm}}$$

### QA.8

#### Solution

Le vérin A4722ZQ de 140 mm est insuffisant avec 385 kN pour un besoin de 425 kN. Le **ZGJ321B** possède un piston de **160 mm** et une section de 20 106 mm², suffisante pour l’effort demandé à 21,14 MPa. Sa force de catalogue de 503 kN dépasse aussi les 437,5 kN du bilan statique. Avec cette section, le maintien du bras sous cet effort correspond à une pression d’environ 21,76 MPa. Le modèle ETYO21T de 250 mm pour 1 227 kN serait surdimensionné. **Le ZGJ321B est donc le plus petit vérin compatible.**

## Partie B — Vérifier si le coefficient de sécurité adopté lors de la conception du bras télescopique convient.

### QB.1

#### Solution

La charge appliquée à l’extrémité du bras provoque une courbure visible sur le DTS2. La sollicitation dominante est **la flexion**.

### QB.2

#### Solution

Pour 10 t, le DTS2 donne une contrainte maximale de $3{,}63\times 10^8\ \mathrm{N\,m^{-2}}$, soit **363 MPa**, et une limite élastique de 620,4 MPa. La résistance exige $\lvert\sigma_{\max}\rvert\leqslant\sigma_e$. Pour le coefficient imposé $C_s=3$, la contrainte admissible vaut

$$\sigma_e=\frac{R_e}{C_s}.$$

$$\frac{620{,}4}{3}\ \mathrm{MPa}=206{,}8\ \mathrm{MPa}$$

La contrainte simulée dépasse les **206,8 MPa** admissibles. Le coefficient effectivement obtenu est

$$C_{\mathrm{eff}}=\frac{R_e}{\sigma_{\max}}.$$

$$\boxed{C_{\mathrm{eff}}\approx 1{,}71}$$

**La condition de résistance avec le coefficient 3 n’est pas respectée.**

### QB.3

#### Solution

Le bureau d’études peut agir sur trois paramètres.

- **Matériau** — choisir une limite élastique plus élevée.
- **Géométrie du bras** — augmenter, par exemple, la hauteur de la section résistante pour réduire la contrainte de flexion.
- **Masse soulevée** — limiter la charge pour diminuer le moment de flexion.

### QB.4

#### Solution

À géométrie et portée identiques, la contrainte est proportionnelle à la masse soulevée dans le modèle élastique linéaire. Pour la masse de référence $M_0$ de 10 t, la contrainte atteint 363 MPa. À la masse limite, elle atteint 206,8 MPa.

$$M_{\max}=M_0\,\frac{\sigma_e}{\sigma_{\max}(M_0)}$$

$$M_{\max}=10\,\frac{206{,}8}{363}\ \mathrm{t}$$

$$\boxed{M_{\max}\approx 5{,}7\ \mathrm{t}}$$

## Bilan

Dans les conditions étudiées, le Manta peut collecter et traiter **510 t par an**. La couverture énergétique de **65,5 %** conduit à une économie de **15 480 € par transit**. L’acier obtient le meilleur score pour la coque.

Le vérin **ZGJ321B** convient au dimensionnement demandé. La résistance du bras reste déterminante pour le levage. Avec un coefficient de sécurité de 3, la masse limite calculée est d’environ **5,7 t** dans la configuration simulée.
