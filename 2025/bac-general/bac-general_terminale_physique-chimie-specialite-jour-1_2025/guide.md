# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/45053ee6d2b599e3289b6ca5817b44b51e737087#diff-0855469c1aca8fd1da7c727f0bce2fba6e59a81617f4265e2b9ccc90c95ecf53) |

## Présentation du sujet

L’épreuve du 17 juin 2025 dure 3 h 30. Dans le premier exercice (9 points), on synthétise et on identifie le bleu de bromophénol, puis on étudie les changements de couleur de cet indicateur dans un emballage alimentaire. Le deuxième exercice (6 points) associe décroissance radioactive et ajustement affine pour dater une roche. Le troisième (5 points) relie la vitesse limite d’une bille à la viscosité de l’huile et estime la durée du régime transitoire.

Les trois exercices sont indépendants. Les premières questions de chacun mobilisent des connaissances directes, comme les étapes d’une synthèse, la définition d’isotopes et l’analyse d’unités. Les graphiques de chimie et la deuxième loi de Newton demandent ensuite de préciser la méthode et les conventions de signe. Un repère de temps possible est de consacrer environ 1 h 25 à l’exercice 1, 1 h à l’exercice 2 et 50 min à l’exercice 3, avec 15 min de relecture.

## Exercice 1 — Un emballage intelligent au rayon poissonnerie

On identifie d’abord le bleu de bromophénol (BBP) à l’aide de plusieurs méthodes. On étudie ensuite comment les transferts de protons et la cinétique se traduisent par un changement durable ou temporaire de la couleur de la pastille.

### 1. Synthèse du bleu de bromophénol

Une chromatographie sur couche mince sépare des espèces selon leurs affinités avec la phase fixe et l’éluant. Un spectre d’absorption indique les longueurs d’onde auxquelles une solution absorbe la lumière.

### Q1

> [!INDICATION]
> Repérez le moment où les réactifs sont mis en contact. Identifiez ensuite le rôle du retrait du solvant et celui des deux mesures finales.

#### Solution

- **Étape 1 — Transformation des réactifs.** Le rouge de phénol dissous réagit avec le dibrome libéré dans le milieu.
- **Étape 2 — Séparation.** On élimine le solvant, puis on recueille les cristaux par filtration et on les sèche.
- **Étapes 3 et 4 — Analyse du produit brut.** La chromatographie et la spectrophotométrie permettent de caractériser le solide obtenu.

### Q2

> [!INDICATION]
> Comparez les hauteurs des taches du dépôt c à celles des dépôts a et b.

> [!INDICATION]
> Examinez ensuite le nombre de taches distinctes du dépôt c. Demandez-vous ce qu’elles révèlent sur sa composition.

#### Solution

La tache la plus haute du dépôt c est absente des dépôts a et b. À conditions chromatographiques identiques, cette nouvelle tache révèle la formation d’une espèce chimique. **Il y a eu une transformation chimique.**

Le dépôt c comporte deux taches distinctes. La plus basse est à la même hauteur que la tache du dépôt b, ce qui est compatible avec la persistance d’un constituant de ce dépôt. La présence de deux taches indique **au moins deux espèces détectées dans le produit brut**. Il est donc impur.

> [!METHODE]
> Sur une même plaque, comparez les taches à partir de la ligne de dépôt. Comptez les taches pour établir le nombre minimal d’espèces détectées.

### Q3

> [!INDICATION]
> Repérez la bande principale de chaque spectre. Quelle grandeur lit-on en abscisse au sommet de chaque bande ?

#### Solution

Les deux spectres présentent leur maximum d’absorbance à une longueur d’onde voisine de **590 nm**. Le produit brut possède donc la bande caractéristique observée pour le BBP de référence. **Le produit brut contient du BBP.**

> [!METHODE]
> Pour comparer deux spectres enregistrés dans les mêmes conditions, repérez la position des bandes. Leur intensité varie notamment avec la concentration de l’espèce absorbante.

### Q4

> [!INDICATION]
> Le produit a été isolé sous forme de cristaux. Cherchez dans les données une propriété mesurable de ce solide et une valeur de référence.

#### Solution

On peut mesurer la **température de fusion** des cristaux avec un appareil à capillaire et la comparer à la température de fusion du BBP pur, **273 °C**. Un intervalle de fusion étroit autour de cette température appuie l’identification. Des impuretés peuvent modifier la température observée et élargir l’intervalle de fusion.

### 2. Identification du produit synthétisé par une mesure de $pK_A$

On détermine le $pK_A$ du couple du BBP à partir du pH pendant le titrage. Le pH mesure l’effet de la concentration en ions oxonium. Le $pK_A$ se déduit de la constante d’acidité du couple.

### Q5

> [!INDICATION]
> Écrivez la réaction de l’acide $\mathrm{BH_2}$ avec l’eau. Dans le quotient de réaction, rapportez chaque concentration à la concentration standard.

#### Solution

L’acide cède un proton à une molécule d’eau. L’équilibre correspondant est

$$
\mathrm{BH_2(aq)} + \mathrm{H_2O}(\ell) \rightleftharpoons \mathrm{BH^-(aq)} + \mathrm{H_3O^+(aq)}
$$

L’eau est le solvant. Dans le quotient, chaque espèce dissoute est représentée par sa concentration divisée par $c^\circ$. À l’équilibre, on a

$$
K_A = \frac{([\mathrm{BH^-}]/c^\circ)([\mathrm{H_3O^+}]/c^\circ)}{[\mathrm{BH_2}]/c^\circ}
$$

$$
\boxed{K_A = \frac{[\mathrm{BH^-}][\mathrm{H_3O^+}]}{c^\circ[\mathrm{BH_2}]}}
$$

La concentration standard rend la constante d’acidité **sans dimension**.

### Q6

> [!INDICATION]
> Isolez $[\mathrm{H_3O^+}]/c^\circ$ dans l’expression de $K_A$.

> [!INDICATION]
> Prenez l’opposé du logarithme décimal et utilisez les propriétés du logarithme d’un produit et d’un quotient.

#### Solution

L’expression de Q5 donne

$$
\frac{[\mathrm{H_3O^+}]}{c^\circ} = K_A\frac{[\mathrm{BH_2}]}{[\mathrm{BH^-}]}
$$

D’après la définition du pH et celle de $pK_A$, on en déduit

$$
pH = pK_A-\log\!\left(\frac{[\mathrm{BH_2}]}{[\mathrm{BH^-}]}\right)
$$

L’opposé du logarithme d’un quotient est le logarithme du quotient inverse.

$$
\boxed{pH = pK_A+\log\!\left(\frac{[\mathrm{BH^-}]}{[\mathrm{BH_2}]}\right)}
$$

### Q7

> [!INDICATION]
> Appuyez-vous sur les coefficients de la réaction de titrage pour relier la quantité versée et la quantité initialement présente.

#### Solution

À l’équivalence, **les réactifs titrant et titré ont été introduits dans les proportions stœchiométriques de la réaction de titrage**. Ici, un ion hydroxyde réagit avec une entité de $\mathrm{BH_2}$. En notant $c_b$ la concentration en ions hydroxyde de la solution titrante et $n_0$ la quantité initiale d’acide, on a

$$
c_bV_E = n_0
$$

Avant ce volume, les ions hydroxyde ajoutés sont le réactif limitant. Au-delà, ils sont en excès.

### Q8

> [!INDICATION]
> Repérez la zone où la courbe de pH est la plus raide.

> [!INDICATION]
> Utilisez la courbe dérivée pour préciser l’abscisse où la pente du pH est maximale.

#### Solution

À l’équivalence, le pH varie le plus rapidement avec le volume versé. La dérivée $\mathrm{d}pH/\mathrm{d}V$ présente alors un maximum. On repère le sommet du pic principal sur la figure 1 et on le projette sur l’axe des volumes.

$$
\boxed{V_E \simeq 14{,}8\ \mathrm{mL}}
$$

> [!PIEGE]
> Lisez l’abscisse du maximum de la dérivée. Sa hauteur indique la pente de la courbe de pH à cet endroit.

### Q9

> [!INDICATION]
> À la demi-équivalence, exprimez la quantité d’ions hydroxyde ajoutée en fonction de la quantité d’acide introduite.

> [!INDICATION]
> Avant l’équivalence, comptez les entités d’acide consommées et les ions de sa base conjuguée formés à l’aide des coefficients stœchiométriques.

#### Solution

Au voisinage de la demi-équivalence, on néglige dans le bilan la quantité de $\mathrm{BH^-}$ formée par réaction de l’acide avec l’eau (Q5). On compte donc uniquement les ions $\mathrm{BH^-}$ formés par la réaction de titrage.

Avant l’équivalence, les ions hydroxyde versés sont entièrement consommés. Chacun réagit avec une entité de $\mathrm{BH_2}$ et forme un ion $\mathrm{BH^-}$. L’équivalence vérifie $c_b V_E=n_0$. On a donc versé à la demi-équivalence

$$
n_{\text{versée}}(\mathrm{OH^-}) = c_b\frac{V_E}{2}
$$

Cette quantité vaut $n_0/2$. La moitié de l’acide introduit a été transformée. Il reste $n_0/2$ d’acide et il s’est formé la même quantité de sa base conjuguée. On divise les deux quantités par le même volume de solution.

$$
\boxed{[\mathrm{BH^-}] = [\mathrm{BH_2}]}
$$

### Q10

> [!INDICATION]
> Remplacez le quotient des concentrations dans la relation de Q6 à l’aide de Q9. Identifiez la grandeur accessible sur le graphique.

#### Solution

À la demi-équivalence, le quotient des concentrations vaut 1. Son logarithme est nul, d’où

$$
pK_A = pH(V_E/2)
$$

Le demi-volume équivalent est voisin de $7{,}4\ \mathrm{mL}$. À cette abscisse, on rejoint la courbe de pH, repérée par les croix sur la figure 1, puis on lit son ordonnée.

$$
\boxed{pK_{A,\mathrm{exp}} \simeq 3{,}9}
$$

### Q11

> [!INDICATION]
> Comparez la distance entre la mesure et la référence à l’incertitude-type donnée.

#### Solution

On calcule l’écart normalisé.

$$
z = \frac{|pK_{A,\mathrm{exp}}-pK_{A,\mathrm{ref}}|}{u(pK_A)}
$$

$$
z \simeq \frac{|3{,}9-4{,}1|}{0{,}3}
$$

L’écart est d’environ $0{,}7$ incertitude-type. **Le résultat est compatible avec la présence de BBP dans le produit purifié.**

### 3. Étude de la couleur de la pastille dans l’emballage intelligent

La couleur observée dépend des radiations qui traversent la solution. La proportion des formes acide et basique du BBP dépend du pH du milieu.

### Q12

> [!INDICATION]
> Estimez la longueur d’onde au maximum de la figure 2 et placez cette radiation sur le cercle chromatique.

> [!INDICATION]
> Cherchez la couleur diamétralement opposée à celle de la radiation principalement absorbée.

#### Solution

Le pH de la solution étudiée est $2{,}0$, inférieur au $pK_A$ du BBP. Elle contient majoritairement la forme acide. Le maximum de la figure 2 se situe vers **435 nm**, dans la zone violette du cercle chromatique.

La solution éclairée en lumière blanche transmet une lumière appauvrie en violet. La couleur perçue est sa complémentaire. En face du violet, la figure 3 indique le **jaune**. C’est donc la couleur de la forme acide en solution.

### Q13

> [!INDICATION]
> Calculez d’abord la concentration de la solution souhaitée à partir du pH. Pour la solution commerciale, raisonnez sur la masse de chlorure d’hydrogène contenue dans un litre.

> [!INDICATION]
> Écrivez la conservation de la quantité de soluté lors d’une dilution et comparez le volume à prélever aux volumes des pipettes.

#### Solution

L’acide chlorhydrique est un acide fort. À la concentration visée, une mole de chlorure d’hydrogène apportée produit une mole d’ions oxonium. La définition du pH donne

$$
c_{\mathrm{cible}} = c^\circ 10^{-pH}
$$

$$
c_{\mathrm{cible}} = 1{,}0\times10^{-2}\ \mathrm{mol\cdot L^{-1}}
$$

La masse d’un litre de solution commerciale s’obtient par sa densité et la masse volumique de l’eau. La fraction massique de chlorure d’hydrogène est $t_m=0{,}37$. En divisant la masse de soluté par sa masse molaire, on obtient la quantité de matière par litre.

$$
c_{\mathrm{com}} = \frac{t_m d\rho_{\mathrm{eau}}}{M}
$$

$$
c_{\mathrm{com}} \simeq \frac{0{,}37\times1{,}18\times1{,}0\times10^3}{36{,}5}\ \mathrm{mol\cdot L^{-1}}
$$

La concentration commerciale vaut environ $12\ \mathrm{mol\cdot L^{-1}}$. Pour une fiole de volume $V$, la quantité de soluté du prélèvement de volume $V_0$ doit égaler celle de la solution diluée.

$$
c_{\mathrm{com}}V_0 = c_{\mathrm{cible}}V
$$

$$
V_0 = \frac{c_{\mathrm{cible}}V}{c_{\mathrm{com}}}
$$

$$
V_0 \simeq 0{,}17\ \mathrm{mL}
$$

Ce volume est inférieur à celui de la plus petite pipette jaugée, de $1{,}0\ \mathrm{mL}$. **Une seule dilution avec cette verrerie est impossible.**

> [!METHODE]
> On peut aussi comparer les facteurs de dilution. Le plus grand facteur réalisable en une fois avec la fiole est 200. Le facteur recherché est voisin de 1 200.

### Q14

> [!INDICATION]
> Partez du nom méthanamine. Dans « N,N-diméthyl », repérez le nombre de groupes ajoutés et l’atome qui les porte.

#### Solution

La méthanamine est $\mathrm{CH_3{-}NH_2}$. Dans « N,N-diméthyl », « diméthyl » désigne deux groupes méthyle et chaque lettre $N$ indique que le groupe correspondant se fixe sur l’azote. Les deux hydrogènes de l’azote sont ainsi remplacés par des groupes méthyle. L’azote est lié à trois groupes $\mathrm{CH_3}$. La formule $(\mathrm{CH_3})_3\mathrm{N}$ correspond à la **molécule B**.

### Q15

> [!INDICATION]
> Identifiez la forme du BBP présente dans la pastille jaune et l’espèce qui arrive au contact de cette pastille. Attribuez à chacune son rôle dans le transfert du proton.

#### Solution

La forme jaune $\mathrm{BH_2}$ cède un proton. L’amine $\mathrm{R_3N}$ le capte et devient l’ion $\mathrm{R_3NH^+}$.

$$
\boxed{\mathrm{BH_2(aq)} + \mathrm{R_3N(aq)} \longrightarrow \mathrm{BH^-(aq)} + \mathrm{R_3NH^+(aq)}}
$$

Les charges des deux ions produits sont opposées, ce qui conserve la charge totale. L’augmentation de la proportion de $\mathrm{BH^-}$, la forme basique du BBP, fait passer la pastille **du jaune au bleu**.

### 4. Cinétique d’ordre 1 de la décoloration du BBP en présence d’ion hydroxyde

Le temps de demi-réaction correspond à la date à laquelle l’avancement atteint la moitié de sa valeur finale. Quand le réactif suivi est entièrement consommé, on peut lire cette date à la moitié de sa concentration initiale.

### Q16

> [!INDICATION]
> Recherchez l’espèce obtenue en ajoutant un proton à $\mathrm{BH^-}$ et celle obtenue en lui retirant un proton.

#### Solution

L’ion $\mathrm{BH^-}$ est la **base** du couple $\mathrm{BH_2/BH^-}$, car il peut capter un proton. Par exemple, avec un ion oxonium, on obtient

$$
\mathrm{BH^-(aq)} + \mathrm{H_3O^+(aq)} \rightleftharpoons \mathrm{BH_2(aq)} + \mathrm{H_2O}(\ell)
$$

L’ion $\mathrm{BH^-}$ est aussi l’**acide** du couple $\mathrm{BH^-/B^{2-}}$. Il peut céder un proton à un ion hydroxyde.

$$
\mathrm{BH^-(aq)} + \mathrm{OH^-(aq)} \longrightarrow \mathrm{B^{2-}(aq)} + \mathrm{H_2O}(\ell)
$$

La possibilité de jouer les deux rôles établit son caractère amphotère.

### Q17

> [!INDICATION]
> Déterminez le réactif qui sera épuisé à l’état final. Repérez sur la figure 4 la concentration correspondant à la moitié du changement total.

> [!INDICATION]
> Comparez le temps que vous lisez à la durée de dégradation du poisson. Associez chaque étape à la forme du BBP qui est produite ou consommée.

#### Solution

Les ions hydroxyde sont introduits en excès et la transformation est considérée comme totale. En notant $c(t)$ la concentration en $\mathrm{BH^-}$, la concentration finale est nulle. À mi-avancement, on a donc

$$
c(t_{1/2}) = \frac{c(0)}{2}
$$

On lit environ $5{,}6\ \mu\mathrm{mol\cdot L^{-1}}$ à l’origine. On trace mentalement une horizontale à $2{,}8\ \mu\mathrm{mol\cdot L^{-1}}$ jusqu’aux données expérimentales, puis on projette sur l’axe des temps.

$$
\boxed{t_{1/2} \simeq 7{,}5\times10^2\ \mathrm{s}}
$$

La pastille est **jaune** au départ, car le BBP y est sous sa forme acide. L’amine produite par le poisson en dégradation forme des ions $\mathrm{BH^-}$ et la pastille devient **bleue**. Si le milieu devient très basique, ces ions sont ensuite convertis en $\mathrm{B^{2-}}$ et la pastille se **décolore**.

Dans les conditions du suivi, la concentration de la forme bleue est divisée par deux en douze minutes et demie environ. Cette durée est très courte à l’échelle de la dégradation du poisson, qui prend plusieurs jours. **En milieu assez basique pour déclencher cette réaction, la perte rapide de la couleur rend le signal peu durable et compromet l’usage de la pastille.**

> [!METHODE]
> Pour juger l’effet pratique d’une réaction, comparez son temps caractéristique à la durée pendant laquelle le signal doit rester lisible. Le temps mesuré ici caractérise l’essai en milieu très basique.

## Exercice 2 — Datation d’une roche

L’exercice établit d’abord que le rubidium 87 reste détectable dans les conditions proposées. Il utilise ensuite les rapports isotopiques mesurés sur plusieurs échantillons pour déterminer l’âge de la roche.

### 1. Le rubidium 87, un isotope radioactif adapté pour dater une roche

Dans la notation d’un noyau, $Z$ compte les protons et $A$ compte l’ensemble des nucléons. Sur le diagramme donné, le nombre de neutrons se lit en ordonnée et le numéro atomique en abscisse.

### Q1

> [!INDICATION]
> Demandez-vous quel entier définit l’élément et ce qui peut varier d’un noyau à l’autre pour cet élément.

#### Solution

Deux noyaux sont isotopes s’ils ont **le même nombre de protons $Z$ et des nombres de neutrons différents**. Ils correspondent au même élément chimique. Par exemple, le strontium 86 et le strontium 87 ont le même numéro atomique et des nombres de masse différents.

### Q2

> [!INDICATION]
> Lisez les noyaux au départ et à la pointe de la flèche. Faites ensuite les bilans des nombres de masse et des charges.

#### Solution

La flèche relie le rubidium 87, de numéro atomique 37, au strontium 87, de numéro atomique 38. Le bilan des nombres de masse donne 0 pour la particule chargée émise. Le bilan des charges lui attribue un nombre de charge de $-1$. C’est un électron.

$$
\boxed{{}^{87}_{37}\mathrm{Rb} \longrightarrow {}^{87}_{38}\mathrm{Sr}+{}^{0}_{-1}\mathrm{e}}
$$

La désintégration émet aussi un antineutrino électronique. Cette particule est neutre et ne contient aucun nucléon. On l’omet dans cette écriture simplifiée car elle ne modifie aucun des deux bilans.

### Q3

> [!INDICATION]
> Reliez la nature de la particule émise au nom de la désintégration.

#### Solution

L’émission d’un électron caractérise une **désintégration $\beta^-$**. Le nombre de nucléons reste constant, avec un neutron de moins et un proton de plus dans le noyau fils. Ce changement correspond au déplacement d’une case vers les numéros atomiques croissants et d’une case vers les nombres de neutrons décroissants.

### Q4

> [!INDICATION]
> Formulez la définition à partir du rapport entre la population de noyaux restante et la population initiale.

#### Solution

La **demi-vie** est la durée au bout de laquelle il reste la moitié des noyaux radioactifs de départ. Sous la même loi de décroissance, la population restante est de nouveau divisée par deux au cours de la demi-vie suivante.

### Q5

> [!INDICATION]
> Écrivez la population restante après $n$ divisions successives par deux.

> [!INDICATION]
> Transformez la condition de détection en une borne sur $2^n$ et exploitez l’encadrement du rapport donné dans le sujet.

#### Solution

Après $n$ demi-vies, en notant $t_{1/2}$ la demi-vie du rubidium 87, la population restante est

$$
N_{\mathrm{Rb}}(nt_{1/2}) = N_{\mathrm{Rb}}(0)\,2^{-n}
$$

Pour qu’elle soit au moins égale à $N_{\min}$, il faut

$$
2^n \le \frac{N_{\mathrm{Rb}}(0)}{N_{\min}}
$$

Le rapport, égal à $2{,}9\times10^{11}$, est compris entre $2^{38}$ et $2^{39}$. Il reste environ $2{,}1\times10^9$ noyaux à la fin de la 38e demi-vie, ce qui dépasse le seuil de $2{,}0\times10^9$ noyaux. À la fin de la 39e, il en reste environ $1{,}1\times10^9$. **On peut donc attendre au maximum 38 demi-vies entières.**

### Q6

> [!INDICATION]
> Convertissez le nombre de demi-vies de Q5 en années. Comparez cette durée avec l’ordre de grandeur de l’âge de la roche de Meymac donné au début de l’exercice.

#### Solution

La durée de 38 demi-vies, notée $T_{38}$, vaut

$$
T_{38} = 38\,t_{1/2}
$$

$$
T_{38} \simeq 1{,}87\times10^{12}\ \mathrm{a}
$$

L’âge annoncé pour la roche de Meymac est de quelques centaines de millions d’années. C’est une durée très inférieure au temps pendant lequel une population initiale de $5{,}8\times10^{20}$ noyaux reste détectable. **Le rubidium 87 est adapté à la datation de cet échantillon selon le critère proposé.**

### 2. Décroissance radioactive du rubidium 87 dans une roche

La loi exponentielle permet de calculer la date à laquelle la population atteint exactement le seuil de détection. On passe de l’encadrement en demi-vies entières à une durée continue.

### Q7

> [!INDICATION]
> Dérivez la fonction proposée et reconnaissez un multiple de cette même fonction dans l’expression obtenue.

#### Solution

La dérivée de $\mathrm e^{-\lambda t}$ est $-\lambda\mathrm e^{-\lambda t}$. La valeur initiale $N_{\mathrm{Rb}}(0)$ est constante. On a ainsi

$$
\frac{\mathrm{d}N_{\mathrm{Rb}}}{\mathrm{d}t} = -\lambda N_{\mathrm{Rb}}(0)\,\mathrm e^{-\lambda t}
$$

Le produit $N_{\mathrm{Rb}}(0)\mathrm e^{-\lambda t}$ est précisément $N_{\mathrm{Rb}}(t)$, ce qui donne le membre de droite attendu. À $t=0$, le facteur exponentiel vaut 1. **La fonction proposée satisfait l’équation différentielle et la condition initiale.**

### Q8

> [!INDICATION]
> Imposez la condition au seuil de détection. Une fois l’exponentielle isolée, appliquez la fonction qui inverse l’exponentielle.

#### Solution

À la date $t_f$, il reste exactement $N_{\min}$ noyaux. Diviser par la population initiale donne

$$
\mathrm{e}^{-\lambda t_f} = \frac{N_{\min}}{N_{\mathrm{Rb}}(0)}
$$

L’application du logarithme népérien donne

$$
-\lambda t_f = \ln\!\left(\frac{N_{\min}}{N_{\mathrm{Rb}}(0)}\right)
$$

On divise par $-\lambda$ et on inverse le rapport pour faire disparaître le signe négatif.

$$
\boxed{t_f = \frac{1}{\lambda}\ln\!\left(\frac{N_{\mathrm{Rb}}(0)}{N_{\min}}\right)}
$$

> [!PIEGE]
> Vérifiez le signe avant le calcul numérique. Le logarithme du rapport population initiale sur population minimale est positif, comme la durée attendue.

### Q9

> [!INDICATION]
> Identifiez l’unité de temps à partir de celle de $\lambda$. Comparez la durée obtenue et l’âge de la roche.

#### Solution

Le rapport des nombres de noyaux est sans unité. Comme $\lambda$ est exprimée en $\mathrm{a^{-1}}$, la durée obtenue est en années.

$$
t_f \simeq \frac{\ln(2{,}9\times10^{11})}{1{,}41\times10^{-11}}\ \mathrm{a}
$$

$$
\boxed{t_f \simeq 1{,}87\times10^{12}\ \mathrm{a}}
$$

Avec les valeurs avant arrondi, le résultat est compris entre 38 et 39 demi-vies et est très proche de la borne inférieure. Il est très supérieur à l’âge géologique de la roche de Meymac. **Le calcul confirme la réponse à Q6 sur la détectabilité du rubidium 87 à cet âge.**

### 3. Datation d’une roche du site de Meymac au strontium 87

La quantité de strontium 87 formée augmente à mesure que le rubidium 87 disparaît. Les rapports isotopiques des échantillons sont normalisés par le nombre de noyaux de strontium 86, stable et supposé constant dans chaque échantillon.

### Q10

> [!INDICATION]
> Comptez d’abord les noyaux de rubidium 87 qui se sont désintégrés entre la formation de la roche et la date $t$.

#### Solution

La différence entre le nombre initial de noyaux de rubidium 87 et le nombre encore présent à la date $t$ donne le nombre de désintégrations. Comme chacune produit un noyau de strontium 87, on obtient

$$
\boxed{N_{\text{Sr formé}}(t) = N_{\mathrm{Rb}}(0)-N_{\mathrm{Rb}}(t)}
$$

Le strontium 87 initial intervient séparément dans le nombre total de noyaux de strontium 87.

### Q11

> [!INDICATION]
> Isolez $N_{\mathrm{Rb}}(0)$ dans la loi de décroissance, puis remplacez-le dans le bilan de Q10.

#### Solution

Multiplier la loi de décroissance par $\mathrm e^{\lambda t}$ permet d’exprimer le nombre initial à partir du nombre restant.

$$
N_{\mathrm{Rb}}(0) = N_{\mathrm{Rb}}(t)\,\mathrm e^{\lambda t}
$$

Après substitution dans le bilan de Q10, les deux termes contiennent $N_{\mathrm{Rb}}(t)$. On le met en facteur.

$$
\boxed{N_{\text{Sr formé}}(t) = N_{\mathrm{Rb}}(t)\bigl(\mathrm e^{\lambda t}-1\bigr)}
$$

### Q12

> [!INDICATION]
> Comparez les deux écritures de la droite et repérez, dans chacune, le coefficient qui multiplie $x$.

> [!INDICATION]
> Isolez l’exponentielle pour remonter à la durée depuis la formation de la roche.

#### Solution

Dans le modèle, le coefficient directeur est $\mathrm e^{\lambda t_{\mathrm{roche}}}-1$. La droite d’ajustement a pour pente $0{,}0042$. Son ordonnée à l’origine, $0{,}7105$, correspond au rapport initial de strontium.

$$
\mathrm e^{\lambda t_{\mathrm{roche}}}-1 = 0{,}0042
$$

En ajoutant 1, puis en appliquant le logarithme et en divisant par $\lambda$, on obtient

$$
t_{\mathrm{roche}} = \frac{\ln(1+0{,}0042)}{\lambda}
$$

$$
\boxed{t_{\mathrm{roche}} \simeq 3{,}0\times10^8\ \mathrm{a}}
$$

L’âge de la roche est d’environ **300 millions d’années**.

## Exercice 3 — Viscosimètre à chute de bille

La deuxième loi de Newton relie la résultante des forces à l’accélération. Une fois la vitesse limite atteinte, la résultante s’annule. On exploite cet équilibre pour mesurer la viscosité, puis on utilise la solution temporelle pour estimer la durée du démarrage.

### Q1

> [!INDICATION]
> Isolez la viscosité dans la relation qui donne la norme du frottement. Remplacez chaque grandeur du quotient par son unité.

#### Solution

La norme de la force de frottement est $\alpha\eta_C v$. La force s’exprime en newtons, le coefficient géométrique $\alpha$ en mètres et la vitesse en mètres par seconde. Ainsi

$$
[\eta_C] = \frac{\mathrm{N}}{\mathrm{m}\cdot(\mathrm{m\cdot s^{-1}})}
$$

$$
\boxed{[\eta_C] = \mathrm{N\cdot m^{-2}\cdot s}}
$$

Cette unité est aussi le pascal-seconde, car un pascal est un newton par mètre carré.

### Q2

> [!INDICATION]
> Prenez la norme de la force et identifiez le coefficient qui multiplie la valeur de la vitesse.

#### Solution

La norme de la force est

$$
\lVert\vec f\rVert = \alpha\eta_C v
$$

Le coefficient $\alpha\eta_C$ est constant et positif. **Quand la vitesse augmente, la valeur du frottement augmente proportionnellement.** Le signe moins dans la composante de la force traduit son orientation opposée à la chute.

### Q3

> [!INDICATION]
> Placez les trois forces sur la verticale. Pour le frottement, tenez compte du sens de déplacement de la bille.

> [!INDICATION]
> Déduisez de l’accélération à la vitesse limite la relation entre les longueurs des flèches.

#### Solution

Le poids est orienté vers le bas. La poussée d’Archimède est dirigée vers le haut. La bille descend et le frottement s’oppose au déplacement, donc il est lui aussi dirigé vers le haut. Les deux flèches ascendantes sont superposées et les trois flèches partent du centre de la bille.

```text
   ↑ poussée d’Archimède
   │
   ↑ frottement
   │
   ● centre de la bille
   │
   │
   │
   │
   │
   ↓ poids, dans le sens de +Oz
```

À la vitesse limite, le mouvement est rectiligne uniforme. L’accélération est alors nulle. Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne

$$
\vec P+\vec P_A+\vec f = \vec 0
$$

**La longueur de la flèche du poids égale la somme des longueurs des flèches du frottement et de la poussée d’Archimède.**

### Q4

> [!INDICATION]
> Projetez le bilan de Q3 sur l’axe orienté vers le bas. Exprimez la masse de la bille en fonction de son volume et de sa masse volumique.

#### Solution

La composante du poids est positive sur $Oz$. Celles de la poussée d’Archimède et du frottement sont négatives. À la vitesse limite, la résultante est nulle, d’où

$$
\rho_b V_b g-\rho_h V_b g-\alpha\eta_C v_{\mathrm{lim}} = 0
$$

On isole le terme de frottement et on factorise $V_bg$.

$$
\alpha\eta_C v_{\mathrm{lim}} = V_bg(\rho_b-\rho_h)
$$

En utilisant le volume de la sphère, on retrouve

$$
\boxed{\alpha\eta_C v_{\mathrm{lim}} = \frac{4\pi r^3 g(\rho_b-\rho_h)}{3}}
$$

### Q5

> [!INDICATION]
> Isolez $\eta_C$ dans le résultat précédent. Vérifiez que le rayon et la vitesse sont exprimés en unités SI avant de calculer.

#### Solution

On obtient la viscosité en divisant le poids apparent de la bille, c’est-à-dire son poids diminué de la poussée d’Archimède, par $\alpha v_{\mathrm{lim}}$.

$$
\eta_C = \frac{4\pi r^3 g(\rho_b-\rho_h)}{3\alpha v_{\mathrm{lim}}}
$$

On utilise $r=0{,}993\times10^{-3}\ \mathrm m$ et $v_{\mathrm{lim}}=5{,}37\times10^{-3}\ \mathrm{m\cdot s^{-1}}$. Le calcul donne environ $0{,}08936\ \mathrm{N\cdot m^{-2}\cdot s}$ avant l’arrondi final.

$$
\boxed{\eta_C \simeq 0{,}089\ \mathrm{N\cdot m^{-2}\cdot s}}
$$

> [!PIEGE]
> Convertissez le rayon en mètres avant de l’élever au cube. Le facteur de conversion intervient trois fois dans $r^3$.

### Q6

> [!INDICATION]
> Calculez le quotient de l’écart absolu à la référence par l’incertitude-type. Utilisez les chiffres intermédiaires de Q5.

#### Solution

Pour comparer la mesure à la référence, on calcule l’écart normalisé $z$.

$$
z = \frac{|\eta_C-\eta_{\mathrm{ref}}|}{u(\eta_C)}
$$

$$
z \simeq \frac{|0{,}08936-0{,}093|}{0{,}003}
$$

L’écart normalisé, d’environ $1{,}2$, est inférieur au seuil usuel de 2. **La mesure est compatible avec la valeur de référence.**

### Q7

> [!INDICATION]
> Reprenez les trois composantes de Q4 pour une vitesse quelconque. Gardez le terme d’accélération dans la deuxième loi de Newton.

#### Solution

En projetant sur $Oz$ la deuxième loi de Newton appliquée à la bille dans le référentiel terrestre supposé galiléen, on trouve

$$
ma = mg-\rho_hV_bg-\alpha\eta_C v
$$

Le poids accélère la bille dans le sens positif. La poussée d’Archimède et le frottement ont des composantes négatives. On divise par $m$ et on regroupe les termes contenant $g$.

$$
\boxed{a = g\left(1-\frac{\rho_hV_b}{m}\right)-\frac{\alpha\eta_C}{m}v}
$$

### Q8

> [!INDICATION]
> Reliez l’accélération à la dérivée de $v$. Dans les coefficients, remplacez $m$ par son expression en fonction de la masse volumique de la bille et de son volume.

#### Solution

On a $a=\mathrm{d}v/\mathrm{d}t$. On regroupe les termes dépendant de $v$ ou de sa dérivée dans le membre de gauche.

$$
\frac{\mathrm{d}v}{\mathrm{d}t}+\frac{\alpha\eta_C}{m}v = g\left(1-\frac{\rho_hV_b}{m}\right)
$$

Comme $m=\rho_bV_b$, le rapport de droite devient $\rho_h/\rho_b$. Dans le coefficient de $v$, on utilise le volume de la sphère.

$$
\boxed{\frac{\mathrm{d}v}{\mathrm{d}t}+\frac{3\alpha\eta_C}{4\rho_b\pi r^3}v = g\left(1-\frac{\rho_h}{\rho_b}\right)}
$$

Le coefficient devant $v$ a la dimension de l’inverse d’un temps. C’est l’inverse du temps caractéristique $\tau$ donné ensuite.

### Q9

> [!INDICATION]
> Calculez $\tau$ avec la viscosité de référence. Examinez l’écart à la vitesse limite après quelques multiples de $\tau$.

> [!INDICATION]
> Pendant le démarrage, majorez la distance parcourue en prenant la vitesse limite sur toute cette courte durée. Comparez cette distance à la hauteur du tube.

#### Solution

On calcule le temps caractéristique avec la viscosité de référence.

$$
\tau = \frac{4\rho_b\pi r^3}{3\alpha\eta_{\mathrm{ref}}}
$$

$$
\boxed{\tau \simeq 2{,}4\times10^{-3}\ \mathrm{s}}
$$

Pour quantifier le démarrage, on prend $t=5\tau$, soit environ $1{,}2\times10^{-2}\ \mathrm{s}$. La loi donnée conduit à

$$
\frac{v(5\tau)}{v_{\mathrm{lim}}} = 1-\mathrm e^{-5}
$$

Ce rapport vaut environ $0{,}993$. La vitesse est alors à moins de 1 % de sa valeur limite. Comme la vitesse ne dépasse pas $v_{\mathrm{lim}}$, la distance parcourue dans ces premiers instants vérifie

$$
d(5\tau) \le 5\tau v_{\mathrm{lim}}
$$

La borne vaut environ $6{,}5\times10^{-5}\ \mathrm m$, moins d’un dixième de millimètre. Le tube mesure environ $15\ \mathrm{cm}$, ce qui correspond à une durée de parcours à la vitesse limite de l’ordre de $28\ \mathrm s$. **Le régime transitoire est négligeable, en durée et en distance, à l’échelle de la chute dans le tube.**

## Bilan

- En chimie, une tache nouvelle sur la CCM établit la formation d’une espèce, une bande d’absorption aide à l’identifier et le pH de demi-équivalence donne son $pK_A$ dans le modèle du titrage. Pour juger si la couleur sert d’indicateur, il faut comparer la durée du changement à la durée d’utilisation.
- En radioactivité, la loi exponentielle permet de passer d’une population mesurée à une durée. Pour la roche de Meymac, l’information à exploiter est la pente de la droite qui relie les rapports isotopiques.
- En mécanique, commencez par orienter l’axe et placer les forces. Annulez l’accélération pour étudier la vitesse limite, puis comparez le temps caractéristique et la distance de démarrage aux échelles de l’expérience.
