# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a248935e45e14a0cb227404a0faffcf02dfb4bac#diff-12a840526fb20c904501ca8d0aaff39e616051f1d55b5980e2831a38ea2fdef5) |

## Présentation du sujet

Le sujet du 19 juin 2024 comporte trois exercices indépendants à traiter en 3 h 30. La calculatrice en mode examen ou sans mémoire est autorisée. L’annexe de la lunette, page 12 du sujet, se rend avec la copie.

- **Vers le bleu de thymol (9 points).** On suit le thymol depuis son extraction ou sa synthèse jusqu’à l’étude du bleu de thymol en titrage. Les premières questions mobilisent la structure des molécules, la solubilité et les rendements. La Q14 combine les informations de quatre figures pour justifier le choix de l’indicateur.
- **Observation d’un avion en vol (5 points).** Il faut construire les rayons de la lunette afocale, relier angles apparents et résolution de l’œil, puis exploiter le décalage Doppler d’une source sonore mobile. Les tracés de l’annexe et la justification du choix en Q8 demandent de la précision.
- **Accéléromètre d’un mobile multifonction (6 points).** On prévoit le mouvement sans frottement, puis on teste cette prévision grâce aux courbes. Enfin, on interprète la pente et l’ordonnée à l’origine d’un ajustement affine.

Un repère pour répartir le temps est de consacrer environ 1 h 30 à l’exercice 1, 50 min à l’exercice 2 et 1 h à l’exercice 3, en gardant 10 min pour relire. La lecture de la CCM, le calcul de l’angle apparent de l’avion et l’identification des courbes d’énergie peuvent se traiter rapidement. Pour les questions ouvertes, pose la relation ou relève les valeurs dont tu disposes, puis poursuis le raisonnement même si la lecture graphique est hésitante.

## Exercice 1 — Vers le bleu de thymol (9 points)

### 1. Extractions successives

**Rappels de cours.** Dans une formule topologique, les sommets et extrémités sans symbole sont des carbones. Les hydrogènes qui leur sont liés complètent leur valence. Un schéma de Lewis fait également apparaître les doublets non liants.

Une extraction liquide-liquide exploite la différence de solubilité d’une espèce dans deux solvants non miscibles. Lors de la décantation, la phase de plus faible masse volumique se place au-dessus de l’autre. Le pH peut modifier la forme chimique de l’espèce à extraire.

### Q1

> [!INDICATION]
> Repère les carbones du cycle et ceux des ramifications. Développe les groupes alkyles en complétant le nombre d’hydrogènes de chaque carbone.

#### Solution

La formule semi-développée du thymol est représentée ci-dessous. Les crochets entourent le groupe demandé.

```text
                  CH3
                  |
                  C
                /   \\
              CH     CH
              ||     |
              CH     C—[OH]
                \   //
                  C
                  |
              H3C—CH—CH3
```

**Le groupe caractéristique est le groupe hydroxyle –OH. Porté par un carbone du cycle aromatique, il caractérise ici la fonction phénol.**

Sur la figure 1, la ramification terminée par deux extrémités correspond à un $\mathrm{CH}$ lié à deux $\mathrm{CH_3}$. En numérotant le cycle à partir du carbone portant l’hydroxyle, ce groupe isopropyle est en position 2 et le méthyle est en position 5.

### Q2

> [!INDICATION]
> Pars de la configuration électronique pour compter les électrons de valence de l’oxygène. Compte la liaison à $\mathrm R$, puis répartis les électrons autour de l’oxygène pour compléter l’octet.

#### Solution

L’oxygène a six électrons de valence à l’état neutre. Dans l’ion thymolate, il porte trois doublets non liants et forme une liaison simple avec $\mathrm{R}$. On lui attribue donc sept électrons, d’où la charge formelle $-1$.

$$\boxed{\left[\mathrm{R}{-}\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm{O}}}\!:\right]^{-}}$$

> [!METHODE]
> À la perte du proton, le doublet de la liaison $\mathrm{O-H}$ reste sur l’oxygène. Il devient un doublet non liant. La liaison simple qui subsiste et les trois doublets libres donnent l’octet autour de cet atome.

### Du thym à l’huile essentielle de thym

### Q3

> [!INDICATION]
> Observe d’abord la piste du dépôt expérimental. Que peut-on conclure du nombre de taches ?

> [!INDICATION]
> Compare ensuite leur hauteur de migration avec celle de la tache de référence sur la même plaque.

#### Solution

Sur le chromatogramme, le dépôt $\mathrm{HEe}$ donne plusieurs taches distinctes. L’une est à la même hauteur que la tache du thymol de référence $\mathrm{Tc}$, donc elle a le même rapport frontal dans ces conditions. **L’huile essentielle extraite est un mélange qui contient du thymol.**

On définit le rapport frontal à partir de la ligne de dépôt.

$$R_f=\frac{\text{distance parcourue par la tache}}{\text{distance parcourue par le front de l’éluant}}$$

Les taches étant sur une même plaque et ayant migré dans le même éluant, la comparaison de leurs hauteurs suffit ici.

### De l’huile essentielle au thymol

### Q4

> [!INDICATION]
> Identifie l’espèce acide présente en solution aqueuse. Écris le transfert d’un seul proton à partir du couple thymol/thymolate.

#### Solution

L’acide chlorhydrique apporte des ions oxonium $\mathrm{H_3O^+}$, qui cèdent un proton à l’ion thymolate. Les ions chlorure sont spectateurs.

$$\boxed{\mathrm{R{-}O^-}+\mathrm{H_3O^+}\longrightarrow\mathrm{R{-}OH}+\mathrm{H_2O}}$$

### Q5

> [!INDICATION]
> Reprends la forme chimique obtenue après acidification et utilise les données de solubilité. Compare ensuite les deux densités pour placer les phases dans l’ampoule.

#### Solution

Le thymol formé est peu soluble dans l’eau et très soluble dans le solvant organique. L’hexane et l’eau sont non miscibles. L’hexane, de densité $0{,}66$, est moins dense que la phase aqueuse. **On récupère le thymol dans la phase organique supérieure.**

La solution basique transforme d’abord le thymol en thymolate, sous forme ionique dans la phase aqueuse. L’acidification rétablit ensuite le thymol sous forme neutre, favorable à son extraction par l’hexane. L’évaporation de l’hexane permet alors de récupérer les cristaux.

### Q6

> [!INDICATION]
> Suis la matière dans l’ordre du protocole, de la plante à l’huile, puis de l’huile au thymol et du thymol aux cristaux.

> [!INDICATION]
> À chaque étape, exprime la masse obtenue en fonction de la masse à l’entrée de cette étape. Remonte ensuite jusqu’à la masse de départ.

#### Solution

Au maximum d’extraction d’huile, sa masse représente $2\,\%$ de la masse de thym. L’huile contient en moyenne $53\,\%$ de thymol, dont le protocole récupère $31\,\%$. En notant $m_{\mathrm{plante}}$ la masse de plante et $m_{\text{réc}}$ la masse de thymol récupérée, on obtient

$$m_{\text{réc}}=0{,}020\times 0{,}53\times 0{,}31\,m_{\mathrm{plante}}$$

Pour récupérer $1\,\mathrm{g}$ de thymol avec ces hypothèses, il faut donc

$$m_{\mathrm{plante}}=\frac{m_{\text{réc}}}{0{,}020\times 0{,}53\times 0{,}31}$$

$$\boxed{m_{\mathrm{plante}}\simeq 3{,}0\times 10^2\,\mathrm{g}}$$

> [!METHODE]
> Ramener le calcul à la base donnée de $100\,\mathrm g$ de plante permet un contrôle rapide. Les $2\,\mathrm g$ d’huile renferment en moyenne $1{,}06\,\mathrm g$ de thymol et le protocole en isole environ $0{,}33\,\mathrm g$. Il faut donc environ trois fois cette masse de plante pour isoler $1\,\mathrm g$.

### 2. Synthèse du thymol

**Rappels de cours.** Des isomères ont la même formule brute et des structures différentes. Le rendement de synthèse rapporte la quantité isolée à la quantité théorique maximale, laquelle se calcule à partir du réactif limitant et de la stœchiométrie.

### Q7

> [!INDICATION]
> Compte les carbones du cycle et des ramifications. Pour les hydrogènes du cycle, regarde combien de positions portent des substituants.

> [!INDICATION]
> Après la comparaison des formules brutes, repère les positions relatives des groupes par rapport à l’hydroxyle.

#### Solution

Le thymol et P2 comportent chacun un cycle benzénique portant un hydroxyle, un méthyle et un groupe isopropyle. Ils ont la même formule brute $\mathrm{C_{10}H_{14}O}$, mais le groupe isopropyle est voisin de l’hydroxyle dans le thymol et en position opposée dans P2. **P2 est un isomère de position du thymol.**

P4 porte un groupe isopropyle supplémentaire et a pour formule brute $\mathrm{C_{13}H_{20}O}$. **Sa formule brute différente exclut l’isomérie avec le thymol.**

Pour compter les hydrogènes, il reste trois $\mathrm{C-H}$ sur le cycle du thymol et de P2, auxquels s’ajoutent les hydrogènes de $\mathrm{OH}$, de $\mathrm{CH_3}$ et de $\mathrm{CH(CH_3)_2}$. Le cycle de P4 a quatre substituants, donc seulement deux $\mathrm{C-H}$ sur le cycle. Le second isopropyle ajoute sept hydrogènes et remplace l’un des hydrogènes du cycle.

### Q8

> [!INDICATION]
> Raisonne d’abord à température fixée. Quel effet la présence du catalyseur a-t-elle sur le temps nécessaire à la transformation ?

#### Solution

**Un catalyseur augmente la vitesse d’une transformation et est régénéré au cours de celle-ci.** Il permet d’atteindre un avancement donné en un temps plus court à température fixée. On peut ainsi travailler à une température plus basse tout en conservant une vitesse de synthèse suffisante.

> [!METHODE]
> La catalyse agit sur la durée nécessaire pour atteindre un état donné. À température fixée, c’est la constante d’équilibre qui fixe la relation entre les concentrations à l’équilibre.

### Q9

> [!INDICATION]
> Le propène figure du côté des réactifs. Demande-toi dans quel sens l’équilibre évolue lorsqu’on augmente la quantité disponible de cette espèce.

#### Solution

Le propène est un réactif et la transformation est limitée par un équilibre. L’introduire en excès favorise le sens de sa consommation, c’est-à-dire le sens direct. **L’excès de propène augmente ainsi la conversion du $m$-crésol et la quantité de thymol formée par la réaction étudiée.**

### Q10

> [!INDICATION]
> À pression fixée, utilise les températures d’ébullition pour comparer les volatilités. Cherche quelle espèce enrichit les premières vapeurs.

#### Solution

À la pression des données, les températures d’ébullition du $m$-crésol et du thymol sont respectivement $203\,^\circ\mathrm{C}$ et $233\,^\circ\mathrm{C}$. Cette différence permet d’envisager une séparation par distillation fractionnée. **Le $m$-crésol, plus volatil, est récupéré en premier.**

### Q11

> [!INDICATION]
> Exprime la quantité de thymol correspondant à $1{,}0\,\mathrm g$. Utilise le rendement pour remonter à la quantité maximale théorique, puis relie-la à la quantité de réactif limitant.

> [!INDICATION]
> Passe de la quantité de réactif à sa masse et utilise une masse volumique en $\mathrm{g\,mL^{-1}}$ pour obtenir directement le volume en millilitres.

#### Solution

La réaction donne au maximum une mole de thymol par mole de $m$-crésol, réactif limitant. On relie le rendement $\eta$ de $0{,}73$ à la quantité initiale de $m$-crésol.

$$n_{\mathrm{thymol,obtenu}}=\frac{m_{\mathrm{thymol}}}{M_{\mathrm{thymol}}}$$

$$n_{m\text{-crésol},i}=\frac{n_{\mathrm{thymol,obtenu}}}{\eta}$$

Comme la masse volumique du $m$-crésol vaut $\rho_{m\text{-crésol}}=1{,}03\,\mathrm{g\,mL^{-1}}$, le volume initial nécessaire est

$$V_{m\text{-crésol}}=\frac{m_{\mathrm{thymol}}M_{m\text{-crésol}}}{\eta M_{\mathrm{thymol}}\rho_{m\text{-crésol}}}$$

$$V_{m\text{-crésol}}=\frac{1{,}0\times108{,}1}{0{,}73\times150{,}2\times1{,}03}\,\mathrm{mL}$$

$$\boxed{V_{m\text{-crésol}}\simeq 0{,}96\,\mathrm{mL}}$$

Le volume est bien inférieur à $1\,\mathrm{mL}$.

> [!PIEGE]
> Pour remonter de la quantité effectivement synthétisée à la quantité théorique, divise par le rendement exprimé sous forme décimale. Comme ce rendement est inférieur à un, la quantité de réactif nécessaire est plus grande que celle calculée pour une synthèse de rendement maximal.

### 3. Le bleu de thymol

**Rappels de cours.** Dans un couple acide-base, les deux espèces se distinguent par un proton. Un indicateur présente des couleurs différentes selon la forme qui prédomine. Lors d’un titrage, la zone de virage doit se trouver dans le saut de pH pour que le changement de couleur ait lieu au voisinage du volume équivalent.

### Q12

> [!INDICATION]
> Une espèce amphotère peut agir dans les deux sens d’un transfert de proton. Observe la place de chaque espèce dans les deux couples fournis.

#### Solution

**La forme amphotère est $\mathrm{BTH}^-$.** Elle peut capter un proton pour donner $\mathrm{BTH_2}$ ou céder un proton pour donner $\mathrm{BT}^{2-}$.

> [!METHODE]
> Lis toujours un couple dans l’ordre acide/base. Une forme intermédiaire est amphotère lorsqu’elle joue le rôle de base dans un couple et le rôle d’acide dans le suivant.

### Q13

> [!INDICATION]
> Écris la réaction de l’acide avec l’eau, puis applique l’expression d’une constante d’équilibre aux espèces dissoutes.

#### Solution

L’équilibre de l’acide $\mathrm{HA}$ dans l’eau s’écrit

$$\mathrm{HA}+\mathrm{H_2O}\rightleftharpoons\mathrm{A^-}+\mathrm{H_3O^+}$$

En utilisant les valeurs numériques des concentrations exprimées en $\mathrm{mol\,L^{-1}}$, on écrit

$$\boxed{K_{\mathrm A}=\frac{[\mathrm{A^-}]_{\mathrm{eq}}[\mathrm{H_3O^+}]_{\mathrm{eq}}}{[\mathrm{HA}]_{\mathrm{eq}}}}$$

L’eau est le solvant. Pour écrire explicitement une constante d’acidité sans dimension, on rapporte chaque concentration à la concentration de référence $c^\circ=1\,\mathrm{mol\,L^{-1}}$. Avec cette unité, les valeurs numériques sont celles de l’expression encadrée.

### Q14

> [!INDICATION]
> Cherche à quel pH les deux formes du couple étudié ont la même concentration. Relie ce pH au $pK_{\mathrm A}$ par l’expression de $K_{\mathrm A}$.

> [!INDICATION]
> Déduis-en une zone de virage approchée et reporte-la sur la partie raide de la courbe de titrage.

> [!INDICATION]
> Pour chaque forme du couple, relève la longueur d’onde du maximum d’absorption. Utilise le cercle chromatique pour retrouver la couleur visible.

#### Solution

Pour le couple $\mathrm{BTH}^-/\mathrm{BT}^{2-}$, la constante d’acidité conduit à

$$\mathrm{pH}=pK_{\mathrm A}+\log\!\left(\frac{[\mathrm{BT}^{2-}]_{\mathrm{eq}}}{[\mathrm{BTH}^-]_{\mathrm{eq}}}\right)$$

Lorsque ces deux concentrations sont égales, le logarithme s’annule. Les courbes de distribution des deux formes se croisent vers $50\,\%$ chacune sur la figure 5.

$$\boxed{pK_{\mathrm A}\simeq 8{,}9}$$

La zone de virage estimée par $pK_{\mathrm A}\pm1$ s’étend donc environ de $\mathrm{pH}\ 7{,}9$ à $\mathrm{pH}\ 9{,}9$. Elle est proche de celle de la phénolphtaléine, de $8{,}2$ à $9{,}9$. Le volume équivalent correspond à une quantité de base versée égale à la quantité initiale d’acide. La réaction de titrage a en effet des coefficients stœchiométriques de 1 pour les deux réactifs.

$$\mathrm{CH_3COOH}+\mathrm{HO^-}\longrightarrow\mathrm{CH_3COO^-}+\mathrm{H_2O}$$

$$C_{\mathrm{base}}V_{\mathrm E}=C_{\mathrm{acide}}V_{\mathrm{acide}}$$

Les concentrations étant égales, $V_{\mathrm E}$ vaut $10{,}0\,\mathrm{mL}$. La figure 4 place les deux zones de virage dans le saut de pH autour de ce volume.

**Le bleu de thymol permet donc de repérer l’équivalence de ce titrage.**

Au voisinage du saut de pH, la figure 5 montre que les formes présentes en proportions significatives sont $\mathrm{BTH}^-$ et $\mathrm{BT}^{2-}$.

D’après les figures 6 et 7, $\mathrm{BTH}^-$ absorbe surtout vers $440\,\mathrm{nm}$, dans le violet. La couleur observée est le jaune, complémentaire du violet. $\mathrm{BT}^{2-}$ absorbe surtout vers $600\,\mathrm{nm}$, dans l’orange. Sa couleur observée est le bleu, complémentaire de l’orange. **Quand on ajoute la base, le virage se fait du jaune au bleu.**

> [!METHODE]
> Repère la partie presque verticale de la courbe près du volume équivalent. Lis sur l’axe des ordonnées les valeurs de pH qui délimitent le saut. Si la zone de virage est comprise dans cet intervalle, les deux teintes se succèdent près de l’équivalence. Le cercle chromatique sert à associer la lumière principalement absorbée à la couleur complémentaire observée.

### Q15

> [!INDICATION]
> Calcule l’écart absolu entre la valeur lue et la référence, puis exprime cet écart en nombre d’incertitudes-types.

#### Solution

On compare la lecture graphique à la valeur tabulée à $25\,^\circ\mathrm{C}$ en calculant l’écart normalisé.

$$z=\frac{\lvert pK_{\mathrm A,\;graph}-pK_{\mathrm A,\;ref}\rvert}{u(pK_{\mathrm A})}$$

Avec la lecture arrondie à $8{,}9$, on obtient

$$z\simeq\frac{\lvert 8{,}9-8{,}9\rvert}{0{,}2}$$

$$z\simeq 0$$

L’écart est inférieur à deux incertitudes-types. **La valeur lue est compatible avec la valeur tabulée.**

> [!METHODE]
> L’écart normalisé est sans unité. Il rapporte la différence à la précision de la mesure. Ici le zéro résulte de l’arrondi des deux valeurs à un chiffre après la virgule.

## Exercice 2 — Observation d’un avion en vol (5 points)

### 1. Observation d’un avion A312 avec une lunette astronomique

**Rappels de cours.** Un rayon passant par le centre optique d’une lentille mince se prolonge sans déviation. Les rayons parallèles issus d’un point à l’infini se rejoignent dans le plan focal image, qui est perpendiculaire à l’axe. À l’inverse, des rayons issus d’un même point du plan focal objet émergent parallèles.

Pour appliquer l’approximation des petits angles, la distance de l’objet et la dimension observée doivent être dans la même unité. On compare au seuil de résolution l’angle sous lequel l’œil reçoit effectivement les rayons.

### Q1

> [!INDICATION]
> Pars d’un point objet très éloigné, dont les rayons arrivent parallèles sur l’objectif. Quelle caractéristique du faisceau définit une lunette afocale ?

#### Solution

**Une lunette afocale donne d’un objet à l’infini une image finale à l’infini.** Un faisceau incident parallèle ressort donc parallèle.

Dans la lunette étudiée, l’objectif forme une image intermédiaire réelle. L’oculaire transforme le faisceau issu de cette image en faisceau parallèle, ce qui permet à un œil réglé à l’infini de l’observer.

### Q2

> [!INDICATION]
> Repère où l’objectif formerait l’image du point situé à l’infini sur l’axe. Quelle position de cette image par rapport à l’oculaire permet une image finale à l’infini ?

> [!INDICATION]
> Une fois le foyer objet placé, utilise la symétrie des foyers d’une lentille mince autour de son centre optique.

#### Solution

Dans une lunette afocale, le foyer image de l’objectif coïncide avec le foyer objet de l’oculaire. **Sur l’annexe, placer $F_2$ en $F'_1$ et $F'_2$ au symétrique de $F_2$ par rapport au centre optique $O_2$ de l’oculaire.** Les deux foyers sont sur l’axe optique. $F'_2$ est au-dessus de l’oculaire sur le dessin, du côté émergent.

### Q3

> [!INDICATION]
> Commence par prolonger le rayon qui passe par le centre de l’objectif. Cherche son intersection avec le plan focal image.

> [!INDICATION]
> Construis ensuite le rayon qui passerait par le centre de l’oculaire en partant de l’image intermédiaire. Il donne la direction des rayons sortants.

#### Solution

1. Noter $O_1$ le centre de l’objectif, à son intersection avec l’axe. Prolonger sans déviation le rayon issu de $B_\infty$ qui passe par $O_1$. Il coupe le plan focal image de l’objectif, perpendiculaire à l’axe et passant par $F'_1$, en **$B_1$, à droite de l’axe sur l’annexe**.
2. Relier à $B_1$ le point d’incidence du second rayon sur l’objectif. Le point $A_\infty$ étant sur l’axe, **$A_1$ coïncide avec $F'_1$**. Le segment $A_1B_1$ est l’image intermédiaire.
3. Prolonger les deux rayons au-delà de $B_1$ jusqu’à l’oculaire. Comme $B_1$ est dans le plan focal objet de celui-ci, tracer après l’oculaire **deux rayons parallèles à la droite $B_1O_2$**. Sur l’annexe, ils montent en s’inclinant vers la gauche.

> [!PIEGE]
> Le foyer $F'_1$ est le point où convergent les rayons incidents parallèles à l’axe, issus ici de $A_\infty$. Pour le faisceau oblique qui vient de $B_\infty$, utilise le plan focal et le rayon non dévié pour fixer le point de convergence.

### Q4

> [!INDICATION]
> Forme un triangle à l’aide de la longueur de l’avion, de la distance et de la direction de visée. Applique l’approximation des petits angles, puis compare au seuil de l’œil.

#### Solution

À la verticale de l’observateur, l’avion de longueur $L$ est vu à la distance $h$. Dans l’approximation des petits angles, on obtient

$$\alpha\simeq\frac{L}{h}$$

Avec $L=44{,}5\,\mathrm m$ et $h=10{,}4\times10^3\,\mathrm m$, on obtient

$$\alpha\simeq 4{,}3\times10^{-3}\,\mathrm{rad}$$

Cet angle est supérieur au seuil de $3{,}0\times10^{-4}\,\mathrm{rad}$. **On peut distinguer l’avant de l’avion de sa queue à l’œil nu.**

Pour obtenir la relation géométrique, on prend le segment observé perpendiculaire à la direction de visée, comme sur l’annexe où un point est sur l’axe. Sa longueur est le côté opposé à $\alpha$ dans le triangle de visée. Le côté adjacent est $h$. La tangente peut être assimilée à l’angle en radians à cette distance.

### Q5

> [!INDICATION]
> L’axe matérialise la direction associée au point $A_\infty$. Repère les directions associées à $B_\infty$ avant et après les lentilles.

#### Solution

Sur l’annexe, placer $\alpha$ entre l’axe optique et la direction des rayons incidents issus de $B_\infty$. Placer $\alpha'$ entre l’axe et leur direction émergente, celle de la droite $B_1O_2$. Pour ces angles pris comme ouvertures positives, le grossissement est

$$\boxed{G=\frac{\alpha'}{\alpha}}$$

> [!METHODE]
> Les deux angles se mesurent par rapport à l’axe, un de chaque côté de la lunette. Un angle entre deux rayons du même faisceau après l’oculaire serait nul, puisqu’ils sont parallèles.

### Q6

> [!INDICATION]
> Sélectionne la dimension qui sépare les deux côtés verticaux. Calcule l’angle sous lequel elle est vue à distance $h$.

> [!INDICATION]
> Teste le grossissement le moins favorable de la plage. Si l’œil résout les deux bords à ce réglage, que peut-on conclure pour les autres ?

#### Solution

L’écart entre les bords verticaux d’un hublot est sa largeur $\ell$, soit $0{,}23\,\mathrm m$. L’angle apparent à l’œil nu vaut, aux petits angles,

$$\alpha_{\mathrm{hublot}}\simeq\frac{\ell}{h}$$

$$\alpha_{\mathrm{hublot}}\simeq 2{,}2\times10^{-5}\,\mathrm{rad}$$

Avec le plus faible grossissement disponible, on obtient

$$\alpha'_{\mathrm{min}}=G_{\mathrm{min}}\alpha_{\mathrm{hublot}}$$

$$\alpha'_{\mathrm{min}}\simeq 3{,}5\times10^{-4}\,\mathrm{rad}$$

Cet angle dépasse le seuil de l’œil, $3{,}0\times10^{-4}\,\mathrm{rad}$. **Les deux bords verticaux sont distinguables sur toute la plage de grossissements de la lunette, dans le modèle proposé.**

Le seuil permet aussi de déterminer le grossissement juste suffisant.

$$G_{\mathrm{seuil}}=\frac{\alpha_{\mathrm{seuil}}}{\alpha_{\mathrm{hublot}}}$$

$$G_{\mathrm{seuil}}\simeq 14$$

La lunette atteint déjà cette valeur au réglage le plus faible.

### 2. Détermination de la vitesse d’un avion A312 en phase d’atterrissage

**Rappel de cours.** La fréquence reçue par un observateur fixe dépend de la distance entre les fronts d’onde successifs. Le son continue de se propager à la célérité $c$ dans l’air. Pendant que la source parcourt une certaine distance entre deux émissions, elle change le point de départ du front suivant.

### Q7

> [!INDICATION]
> Associe la variation de hauteur du son au mouvement relatif de la source et du récepteur.

#### Solution

Le changement de fréquence associé au mouvement de la source sonore par rapport à l’observateur est **l’effet Doppler**.

### Q8

> [!INDICATION]
> Vérifie que les expressions ont l’unité d’une fréquence. Examine ensuite le sens de variation de la fréquence entre approche et éloignement.

> [!INDICATION]
> Pour les propositions qui restent, représente deux fronts d’onde émis à une période d’intervalle. Quel déplacement de la source faut-il prendre en compte durant cette période ?

#### Solution

**La proposition B est correcte.**

$$\boxed{f_{\mathrm A}=f_0\frac{c}{c-v}}$$

$$\boxed{f_{\mathrm E}=f_0\frac{c}{c+v}}$$

La proposition A donne des rapports sans dimension pour des fréquences. La proposition C donnerait une fréquence d’approche inférieure à celle d’éloignement, à l’inverse des mesures.

Pour départager B et D, considérons deux fronts d’onde émis à une période $T_0$ d’intervalle. Le premier front parcourt $cT_0$ et la source avance de $vT_0$ vers l’observateur. À l’approche, leur écart est donc $(c-v)T_0$.

Avec $f_{\mathrm A}=c/\lambda_{\mathrm A}$ et $T_0=1/f_0$, on retrouve le dénominateur $c-v$. Le terme $2v$ de D est injustifié.

> [!METHODE]
> Dessine la position de la source à l’émission du premier front puis une période plus tard. Le déplacement de la source pendant cet intervalle suffit à retrouver le signe et le coefficient du terme en $v$.

### Q9

> [!INDICATION]
> Les deux fréquences mesurées font intervenir la même fréquence d’émission. Cherche une opération qui élimine cette inconnue.

> [!INDICATION]
> Une fois $v$ isolée, conserve les deux fréquences dans une unité commune et convertis la vitesse obtenue en $\mathrm{km\,h^{-1}}$.

#### Solution

Le quotient des deux fréquences élimine $f_0$.

$$\frac{f_{\mathrm A}}{f_{\mathrm E}}=\frac{c+v}{c-v}$$

Effectue le produit en croix puis rassemble les termes qui contiennent $v$ du même côté.

$$f_{\mathrm A}(c-v)=f_{\mathrm E}(c+v)$$

$$(f_{\mathrm A}-f_{\mathrm E})c=(f_{\mathrm A}+f_{\mathrm E})v$$

On isole alors la vitesse.

$$v=c\,\frac{f_{\mathrm A}-f_{\mathrm E}}{f_{\mathrm A}+f_{\mathrm E}}$$

Avec $c=345\,\mathrm{m\,s^{-1}}$ et les deux fréquences dans la même unité, on obtient

$$v\simeq 65\,\mathrm{m\,s^{-1}}$$

$$\boxed{v\simeq 2{,}3\times10^2\,\mathrm{km\,h^{-1}}}$$

Cette vitesse est nettement inférieure aux $863\,\mathrm{km\,h^{-1}}$ de croisière, ce qui est cohérent avec la phase d’atterrissage.

> [!PIEGE]
> Les fréquences peuvent toutes deux rester en kilohertz dans le quotient. Il est sans dimension, donc l’unité de $v$ vient de celle de $c$. Multiplie la vitesse en $\mathrm{m\,s^{-1}}$ par $3{,}6$ pour obtenir des $\mathrm{km\,h^{-1}}$.

## Exercice 3 — Accéléromètre d’un mobile multifonction (6 points)

### 1. Modèle de la chute libre sans frottement

**Rappels de cours.** La deuxième loi de Newton s’applique à un système défini dans un référentiel galiléen. On écrit d’abord la relation vectorielle, puis on projette sur l’axe orienté. La succession accélération, vitesse, position se retrouve par deux prises de primitives, chacune avec sa condition initiale.

### Q1

> [!INDICATION]
> Identifie les forces retenues dans le modèle de chute libre. Projette la deuxième loi de Newton en tenant compte du sens de l’axe.

#### Solution

Pendant la chute libre, le smartphone est soumis uniquement à son poids $\vec P=-mg\,\vec k$. Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne

$$m\vec a=\vec P$$

L’axe $(Oz)$ est orienté vers le haut. En projetant sur cet axe, on obtient

$$ma_z=-mg$$

$$\boxed{a_z=-g}$$

La valeur de $g$ est positive. Le signe dans la projection de l’accélération vient de l’orientation de l’axe vers le haut.

### Q2

> [!INDICATION]
> Écris les liens entre $a_z$, $v_z$ et $z$ sous forme de dérivées. Utilise pour chaque primitive la condition connue au moment du lâcher.

#### Solution

Puisque $a_z$ est la dérivée de $v_z$ et que le téléphone est lâché sans vitesse, une primitive de $-g$ avec $v_z(0)=0$ donne

$$\boxed{v_z(t)=-gt}$$

La coordonnée $v_z$ est la dérivée de $z$. On prend une primitive et on utilise $z(0)=h$.

$$\boxed{z(t)=h-\frac12 gt^2}$$

> [!METHODE]
> La constante intégrée dans l’expression de la vitesse vaut $v_z(0)$. Celle qui apparaît dans l’expression de l’altitude vaut $z(0)$. Pour $t$ positif, la coordonnée de vitesse est négative, en accord avec une descente.

### Q3

> [!INDICATION]
> Cherche si une force dissipative agit dans ce modèle, puis évalue les deux termes de l’énergie mécanique à l’instant initial.

#### Solution

Le poids est une force conservative et c’est la seule force qui travaille pendant la chute libre. L’énergie mécanique $E_{\mathrm M}$ se conserve donc. Au lâcher, l’énergie cinétique est nulle et l’énergie potentielle de pesanteur vaut $mgh$ avec l’origine choisie.

$$\boxed{E_{\mathrm M}=mgh}$$

Pendant la descente, la diminution de l’énergie potentielle de pesanteur se retrouve intégralement en augmentation d’énergie cinétique dans ce modèle.

### 2. Étude expérimentale de la chute du smartphone

**Rappels de cours.** L’énergie cinétique s’exprime avec la norme de la vitesse. Avec l’origine choisie au niveau du coussin, l’énergie potentielle de pesanteur est proportionnelle à l’altitude. Pour une représentation affine, l’ordonnée à l’origine est la valeur prédite pour une abscisse nulle, et l’unité de la pente se déduit du rapport des unités des deux axes.

### Q4

> [!INDICATION]
> Compare l’évolution attendue de $a_z$ avec la suite de points. Regarde la tendance sur tout l’enregistrement.

#### Solution

La figure 2 montre une accélération verticale qui augmente, d’environ $-9{,}8\,\mathrm{m\,s^{-2}}$ au début à environ $-8{,}4\,\mathrm{m\,s^{-2}}$ à la fin de l’enregistrement. La chute libre sans frottement imposerait une accélération constante, égale à $-g$. **L’évolution mesurée est incompatible avec ce modèle.**

> [!PIEGE]
> Une accélération qui passe de $-9{,}8$ à $-8{,}4\,\mathrm{m\,s^{-2}}$ augmente algébriquement. Sa norme diminue et elle reste dirigée vers le bas.

### Q5

> [!INDICATION]
> Au lâcher, exploite la vitesse initiale et la hauteur initiale. Suis ensuite l’évolution de chacune de ces grandeurs pendant la descente.

#### Solution

**La courbe A représente l’énergie potentielle de pesanteur.** Cette énergie vaut $mgz$. Elle est proche de $mgh$ au début et diminue lorsque l’altitude baisse.

**La courbe B représente l’énergie cinétique.** Elle est quasi nulle au lâcher et augmente à mesure que le téléphone prend de la vitesse.

La courbe $E_{\mathrm M}$ est la somme des courbes A et B. Sa légère diminution au cours du relevé est cohérente avec le travail résistant du frottement de l’air.

### Q6

> [!INDICATION]
> Pars de $t=0{,}45\,\mathrm s$ sur l’axe des abscisses et lis l’ordonnée sur la courbe d’énergie cinétique identifiée en Q5. Isole ensuite la vitesse dans l’expression de l’énergie cinétique.

#### Solution

Sur la courbe B de la figure 3, on lit une énergie cinétique d’environ $2{,}1\,\mathrm J$ à $t=0{,}45\,\mathrm s$. On utilise la masse du smartphone en kilogrammes.

$$v=\sqrt{\frac{2E_{\mathrm C}}{m}}$$

$$\boxed{v(0{,}45\,\mathrm s)\simeq 4{,}8\,\mathrm{m\,s^{-1}}}$$

Cette vitesse est bien proche de $5\,\mathrm{m\,s^{-1}}$.

La racine carrée donne une norme. Lors de cette descente verticale, $v_z$ est l’opposé de $v$. C’est bien la norme $v$ qui intervient dans la loi de frottement.

### Q7

> [!INDICATION]
> Fais le bilan des deux forces. Attribue un signe à chaque composante selon le sens de l’axe, puis isole le terme qui représente le frottement.

#### Solution

Le poids est orienté vers le bas et la force de frottement vers le haut. En notant $f$ la coordonnée verticale de cette force, la deuxième loi de Newton projetée sur l’axe $(Oz)$ donne

$$ma_z=-mg+f$$

$$\boxed{f=m(a_z+g)}$$

> [!METHODE]
> Le poids contribue négativement à la projection, le frottement positivement. Avec cet axe, $f$ est à la fois la coordonnée verticale et la norme de $\vec f$.

### Q8

> [!INDICATION]
> Que devient la relation de Q7 lorsque la vitesse est nulle ? Repère le coefficient du modèle affine correspondant à cette situation.

#### Solution

À vitesse nulle, le frottement est nul. L’ordonnée à l’origine du modèle affine représente donc $-g_{\mathrm{exp}}$. Cette ordonnée vaut $-9{,}80\,\mathrm{m\,s^{-2}}$.

$$\boxed{g_{\mathrm{exp}}=9{,}80\,\mathrm{m\,s^{-2}}}$$

La valeur expérimentale obtenue par cette méthode est très proche de la valeur de $9{,}81\,\mathrm{m\,s^{-2}}$ fournie comme donnée.

### Q9

> [!INDICATION]
> Introduis le modèle affine dans l’expression de la force. Utilise la valeur expérimentale de $g$ obtenue avec ce même modèle.

> [!INDICATION]
> Pour trouver l’unité du coefficient, tu peux diviser l’unité de la force par celle du carré de la vitesse.

#### Solution

Écrivons le modèle affine sous la forme suivante, en notant $s$ sa pente.

$$a_z=s v^2-g_{\mathrm{exp}}$$

Le rapport d’une accélération à une vitesse au carré donne l’unité de la pente.

$$[s]=\frac{\mathrm{m\,s^{-2}}}{\mathrm{m^2\,s^{-2}}}$$

La pente vaut donc $0{,}0555\,\mathrm{m^{-1}}$. Dans la relation de Q7, on remplace la somme $a_z+g_{\mathrm{exp}}$ par $sv^2$. On obtient alors la loi de frottement.

$$\boxed{f=k v^2}$$

$$k=ms$$

$$\boxed{k\simeq 1{,}01\times10^{-2}\,\mathrm{kg\,m^{-1}}}$$

> [!PIEGE]
> Utilise ensemble la pente et l’ordonnée à l’origine issues du même ajustement. Le choix de $g_{\mathrm{exp}}$ assure ainsi que la force modélisée s’annule à vitesse nulle.

### Q10

> [!INDICATION]
> Prends la valeur de $v$ près de la fin du relevé pour appliquer la loi de frottement. Quantifie la comparaison au poids par un rapport.

#### Solution

En fin d’enregistrement, $v$ est proche de $5{,}0\,\mathrm{m\,s^{-1}}$, ce qui correspond à la dernière abscisse de la figure 4, voisine de $25\,\mathrm{m^2\,s^{-2}}$. La loi $f=kv^2$ donne alors

$$\boxed{f\simeq 0{,}25\,\mathrm N}$$

Le poids a pour valeur $P=mg$, soit

$$P\simeq 1{,}79\,\mathrm N$$

$$\frac{f}{P}\simeq 0{,}14$$

**En fin de relevé, le frottement atteint environ $14\,\%$ du poids.** Le poids reste prépondérant et le frottement explique l’écart observé avec la chute libre.

Le dernier relevé précède le contact avec le coussin, comme le montre l’énergie potentielle encore positive sur la figure 3. La valeur calculée décrit la fin du suivi expérimental. Le rapport $f/P$ explique pourquoi l’accélération y reste dirigée vers le bas, avec une norme inférieure à $g$.

## Bilan

- **Suivre une espèce au fil d’un procédé.** Les Q4 à Q6 de l’exercice 1 relient la forme chimique du thymol à la phase où il se dissout, puis les masses récupérées aux rendements successifs.
- **Choisir un indicateur coloré.** Retrouve le $pK_{\mathrm A}$ à l’intersection des deux courbes du couple, compare la zone de virage au saut de pH, puis déduis la couleur observée à partir de la couleur absorbée.
- **Construire les rayons et interpréter une fréquence.** Pour une lunette, mobilise le plan focal image, les centres optiques et le seuil de résolution de l’œil. Pour le Doppler sonore, raisonne sur l’espacement des fronts d’onde, puis élimine la fréquence d’émission au moyen des deux mesures.
- **Tester un modèle avec des données.** Fixe le signe des composantes des forces, puis examine la tendance de l’accélération et le bilan énergétique. Les Q7 à Q10 de l’exercice 3 montrent comment interpréter les deux coefficients d’une droite expérimentale pour obtenir une loi de frottement.
