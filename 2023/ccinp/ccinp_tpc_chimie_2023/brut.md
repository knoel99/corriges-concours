# CCINP TPC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0d3280ea2fc660a1a1ab66770cd4d7c02a52c154#diff-8c510afdb63f3d51dc1a55cbeb5d6d4e0503f17f1b7d5ed7d0235da582c332d1) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2023 (épreuve TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **55 questions** :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q31)** : chimie organique — stéréochimie (descripteurs R/S et E/Z, dénombrement des stéréoisomères), spectroscopies IR et RMN ¹H, mécanismes réactionnels, réactifs organométalliques (organomagnésiens, allylborane chiral), dérivatisation de Mosher, protections orthogonales, hydrazones chirales de Corey–Enders, synthèse supportée sur résine ;
- **Problème 2 — Le cyanure de potassium (Q32 à Q55)** : cristallographie (maille CFC), dissolution et produits de solubilité, solutions tampons, diagramme potentiel–pH, cinétique chimique (ordre partiel, constante de vitesse, énergie d'activation, suivi par titrage potentiométrique), et procédé industriel d'extraction de l'or (cyanuration, adsorption sur charbon actif, électrolyse).

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

### Q1
#### Solution
Dans l'ordre des numéros de la figure 2, on reconnaît les familles suivantes.

1. **Époxyde** (éther cyclique à trois atomes, entre C12 et C13).
2. **Alcool secondaire** (–OH entouré en C7).
3. **Cétone** (carbonyle en C5).
4. **Ester** (lactone macrocyclique, C1 et O16).
5. **Alcène** (double liaison C=C de la chaîne latérale).

### Q2
#### Solution
L'oxygène de –OH est prioritaire et H vient en dernier. En excluant C7, C6 et C8 sont chacun liés à deux carbones et un hydrogène. Pour départager ces deux branches, on compare C5, lié à (O, O, C) en comptant deux fois l'oxygène du carbonyle, à C9, lié à (C, H, H). Les deux méthyles sont équivalents à ce rang.

$$\mathrm{OH} > \mathrm{C6} > \mathrm{C8} > \mathrm{H}$$

Avec H en arrière (figure 2), la séquence 1 → 2 → 3 tourne dans le sens trigonométrique.

$$\boxed{\text{descripteur du C7 : } S}$$

### Q3
#### Solution
Sur le carbone supérieur de l'alcène latéral de la figure 2, le groupe thiazolyle est prioritaire sur H. Sur le carbone inférieur, C15, lié à (O, C, H), est prioritaire sur le méthyle, lié à (H, H, H). Les deux groupes prioritaires se trouvent de part et d'autre de la double liaison.

$$\boxed{\text{descripteur : } E}$$

### Q4
#### Solution
**a.** Les **7 carbones asymétriques** sont C3, C6, C7, C8, C12, C13 et C15. C4 porte deux méthyles identiques.

**b.** Chacun de ces sept centres admet deux configurations. La double liaison latérale admet indépendamment les configurations E et Z. Aucune symétrie du squelette ne rend deux de ces combinaisons identiques. Il y a donc

$$\boxed{2^7 \times 2 = 256\ \text{stéréoisomères de configuration}}$$

## Partie II — Synthèse du fragment I

### Q5
#### Solution
La transformation 1 → 2 est la **réduction de l'ester en alcool primaire** : le réactif proposé est **LiAlH₄** (tétrahydruroaluminate de lithium) dans l'éther anhydre, suivi d'une hydrolyse. Le composé 2 est le (2-méthyl-1,3-thiazol-4-yl)méthanol.

### Q6
#### Solution
La transformation 2 → 3 est l'**oxydation d'un alcool primaire en aldéhyde**. Elle doit être **contrôlée** car l'aldéhyde 3 est lui-même oxydable. Une oxydation plus poussée donnerait l'**acide carboxylique** correspondant.

### Q7
#### Solution
- bande **1 675 cm⁻¹, forte** : vibration d'élongation $\nu(\mathrm{C{=}O})$ de l'**aldéhyde conjugué** au noyau thiazole (table : C=O aldéhyde conjugué, 1 660 – 1 705 cm⁻¹, intense) ;
- bande **1 624 cm⁻¹, faible** : vibration $\nu(\mathrm{C{=}C})$ **conjuguée** du cycle thiazole (table : C=C alcène conjugué, 1 620 – 1 650 cm⁻¹, faible).

### Q8
#### Solution
Dans le 2-chloropropanal $\mathrm{CH_3{-}CH(Cl){-}CHO}$ (4), **deux carbones sont électrophiles**. Les électronégativités de O (3,44) et de Cl (3,16) dépassent celle de C (2,55). Le carbone du carbonyle et celui qui porte Cl portent donc chacun une charge partielle positive. C'est le second qui subit la substitution nucléophile du schéma 2.

### Q9
#### Solution
**a.** En notant Ph un phényle, le schéma de Lewis s'écrit

$$\mathrm{Ph{-}\overset{\cdot\,\cdot}{P}(Ph){-}Ph}$$

Le phosphore central porte trois liaisons simples P–C et **un doublet non liant**. Son octet est complet et sa charge formelle est nulle.

**b.** VSEPR : le phosphore est de type **AX₃E₁** (3 doublets liants + 1 doublet non liant) → géométrie **pyramide trigonale** (sites tétraédriques), angles voisins de 109° (légèrement inférieurs, ≈ 103–107° à cause du doublet non liant).

**c.** Le doublet non liant est disponible et haut en énergie (HOMO) ; P est peu électronégatif ($\chi = 2{,}19 < 2{,}55$) et polarisable : PPh₃ est donc un bon **nucléophile**, qui attaque les carbones $\delta+$ (SN2 sur les halogénures, Q10).

### Q10
#### Solution
Le sel 5 est le **sel de phosphonium** obtenu par SN2 de la triphénylphosphine sur l'halogénure 4 :

$$\boxed{\mathrm{[CH_3{-}CH(P^{+}Ph_3){-}CHO]\,Cl^-}}$$

Le phosphore remplace Cl sur le carbone voisin du carbonyle. Il porte désormais quatre liaisons et une charge positive.

### Q11
#### Solution
L'organomagnésien 8 est un **halogénure d'allylmagnésium** (préparé à partir d'un halogénure d'allyle et de magnésium dans l'éther anhydre) :

$$\boxed{\mathrm{CH_2{=}CH{-}CH_2{-}MgX}}$$

Le groupe –CH₂–CH=CH₂ est la chaîne carbonée ajoutée au carbone du groupe –CHO de 7 (schéma 2). On peut choisir X = Br.

### Q12
#### Solution
**Mécanisme.** On écrit 7 sous la forme R–CHO. Dans le modèle de l'addition nucléophile 1,2, le doublet de la liaison C–Mg forme une liaison avec le carbone du carbonyle et le doublet π de C=O se reporte sur O. L'hydrolyse protone ensuite l'alcoolate.

$$\mathrm{R{-}CHO \xrightarrow{8} R{-}CH(O^-){-}CH_2{-}CH{=}CH_2 \xrightarrow{H_2O} R{-}CH(OH){-}CH_2{-}CH{=}CH_2}$$

**Activité optique.** Les réactifs 7 et 8 et le milieu sont achiraux. Les deux faces du carbonyle plan sont donc attaquées avec la même probabilité. Les deux énantiomères de l'alcool homoallylique se forment en proportions égales et leurs rotations se compensent. Le mélange **racémique est optiquement inactif** ($\alpha = 0$).

### Q13
#### Solution
On reprend les indices de la figure 3. La liaison entre le carbone portant $\mathrm{H^i}$ et celui portant $\mathrm{H^j}$ et $\mathrm{H^k}$ est la double liaison terminale des schémas 2 et 3, mal représentée sur la figure 3.

- **9,57 ppm** correspond à $\mathrm{H^e}$ de l'aldéhyde 7 (9,1–10,3 ppm). Le carbone voisin ne porte aucun hydrogène, d'où le singulet.
- **5,58–5,79 ppm** correspond à $\mathrm{H^i}$ du fragment I. Ce proton éthylénique est couplé aux deux protons du CH₂ terminal et à $\mathrm{H^g}$ et $\mathrm{H^h}$ du CH₂ voisin, d'où le multiplet.
- **5,02 ppm** correspond à $\mathrm{H^j}$, **trans** à $\mathrm{H^i}$ (17,1 Hz dans l'intervalle 12–18 Hz).
- **4,97 ppm** correspond à $\mathrm{H^k}$, **cis** à $\mathrm{H^i}$ (10,3 Hz dans l'intervalle 5–12 Hz).

Les trois derniers signaux se situent dans la zone éthylénique (4,6–7,0 ppm). Le couplage géminé entre les deux protons terminaux est négligeable, d'où les deux doublets. Les deux énantiomères donnent les mêmes signaux dans le solvant achiral. Les intégrales du singulet de 7 et du multiplet du produit, correspondant chacune à un proton, permettent de suivre la conversion par le rapport $I_i/(I_i+I_{e,7})$.

### Q14
#### Solution
On note Th le groupe 2-méthylthiazol-4-yle. L'**ester de Mosher 10a** a pour structure

$$\boxed{\mathrm{Th{-}CH{=}C(CH_3){-}CH[O{-}CO{-}C(OMe)(CF_3)Ph]{-}CH_2{-}CH{=}CH_2}}$$

La double liaison conjuguée reste E. Les deux centres stéréogènes gardent les dispositions spatiales du schéma 3. Sur le fragment I, la liaison au carbone vinylique substitué reste en avant et H en arrière. Sur la partie issue de 9, OMe reste en avant et CF₃ en arrière.

On écrit le fragment I R–OH et 9 A–COCl. Le doublet de l'oxygène alcoolique attaque le carbone du carbonyle dont le doublet π se reporte sur l'oxygène. On obtient l'intermédiaire tétraédrique $\mathrm{A{-}C(O^-)(Cl){-}O^+(H)R}$. Le carbonyle se reforme avec départ de Cl⁻. La pyridine déprotone l'ester protoné, ce qui donne 10a et du chlorure de pyridinium.

### Q15
#### Solution
10a et 10b, issus de deux alcools énantiomères et d'un même auxiliaire chiral, sont des **diastéréoisomères** (et non des énantiomères) :

$$\boxed{10a \text{ et } 10b \text{ : diastéréoisomères}}$$

La réaction avec 9 étant quantitative, les proportions de 10a et 10b reflètent celles du fragment I et de son énantiomère ; or deux diastéréoisomères ont des spectres RMN ¹H **différents** (signaux distincts, par exemple du groupe OCH₃ ou des protons aromatiques) : l'intégration comparative de deux signaux résolus correspondant au même nombre de protons donne le rapport des énantiomères.

### Q16
#### Solution
Le mélange contient 98,5 % de fragment I et 1,5 % de son énantiomère, soit une fraction énantiomérique nette :

$$x_{\mathrm{I}} - x_{\mathrm{ent}} = 0{,}985 - 0{,}015 = 0{,}970$$

Le pouvoir rotatoire mesuré, avec $l = 1$ dm et $c = 1{,}0$ g·mL⁻¹, donne :

$$[\alpha]_{D}^{22}(\text{mélange}) = \frac{\alpha}{l\,c} = -20{,}2\ {}^\circ\mathrm{\cdot mL\cdot g^{-1}\cdot dm^{-1}}$$

D'après la loi de Biot, les contributions des deux énantiomères s'ajoutent et leurs pouvoirs rotatoires spécifiques sont opposés. Celui du mélange vaut donc 0,970 fois celui du fragment I pur.

$$\boxed{[\alpha]_{D}^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ {}^\circ\mathrm{\cdot mL\cdot g^{-1}\cdot dm^{-1}}}$$

## Partie III — Synthèse du fragment II

### Q17
#### Solution
Le β-cétoaldéhyde 11 possède deux carbonyles : l'**aldéhyde**, plus électrophile que la cétone (un seul groupe alkyle donneur, moins d'encombrement stérique, charge δ+ plus marquée). L'allylborane, assimilé à un organomagnésien, attaque préférentiellement le carbonyle aldéhydique → addition chimiosélective sur CHO, la cétone restant intacte dans 12 (alcool homoallylique).

### Q18
#### Solution
La silylation **protège l'alcool secondaire** de 12 sous forme d'éther de silyle (–O–SiMe₂tBu, noté –OTBS). On évite ainsi son oxydation lors des étapes suivantes et sa déprotonation par la base en Q28.

### Q19
#### Solution
Dans le schéma 4, la rupture de la liaison entre les deux carbones de l'alcène terminal donne l'aldéhyde R–CHO (15) et le méthanal HCHO (16).

$$\mathrm{R{-}CH{=}CH_2 + 2\,H_2O \rightarrow R{-}CHO + HCHO + 4\,H^+ + 4\,e^-}$$

Chacun des deux carbones augmente son nombre d'oxydation de deux unités. La libération de quatre électrons justifie le terme **coupure oxydante**.

## Partie IV — Synthèse du fragment III

### Q20
#### Solution
Il faut associer **A, E et C**. On note Bn le benzyle et R le groupe $\mathrm{{-}(CH_2)_4{-}OBn}$. On écrit la SAMP **E** sous la forme $\mathrm{H_2N{-}N^*}$, où $\mathrm{N^*}$ représente l'azote du cycle avec le reste de l'auxiliaire chiral.

1. À 60 °C, le propanal **A** se condense avec **E** en éliminant de l'eau. L'hydrazone est $\mathrm{CH_3{-}CH_2{-}CH{=}N{-}N^*}$.
2. Le diisopropylamidure de lithium (LDA) arrache un proton en α dans le THF à 0 °C. On obtient l'azaénolate $(E)\text{-}\mathrm{CH_3{-}CH{=}CH{-}N^-{-}N^*}$ associé à Li⁺.
3. Entre −100 et 0 °C, le carbone α de l'azaénolate attaque le carbone lié à l'iode dans **C** (I–R) par substitution nucléophile. On obtient l'hydrazone alkylée $\mathrm{CH_3{-}CH(R){-}CH{=}N{-}N^*}$.
4. L'ozonolyse (O₃ dans CH₂Cl₂ à −78 °C) régénère la SAMP et l'aldéhyde **17**, $\mathrm{OHC{-}CH(CH_3){-}(CH_2)_4{-}OBn}$.

Dans le document 1, on a $\mathrm{R^2=H}$, $\mathrm{R^1=Me}$ et $\mathrm{R^3=R}$. Dans les deux hydrazones, la chaîne carbonée et l'auxiliaire sont de part et d'autre de la liaison C=N. Sur le dessin de l'hydrazone alkylée, la chaîne R vient vers l'observateur. En tournant autour de la liaison entre le carbone α et le carbone du groupe CHO, on place R dans le plan à droite et Me en arrière, comme sur le schéma 5. Le choix B et D intervertirait les rôles de Me et R et donnerait la configuration opposée.

### Q21
#### Solution
Dans le modèle du transfert d'hydrure, le doublet d'une liaison B–H de BH₄⁻ forme une liaison C–H avec le carbone de l'**aldéhyde** 17. Le doublet π du carbonyle se reporte sur O. L'alcoolate capte ensuite un proton du méthanol.

$$\mathrm{R'{-}CHO \xrightarrow{BH_4^-} R'{-}CH_2O^- \xrightarrow{MeOH} R'{-}CH_2OH}$$

On obtient l'**alcool primaire 18**. Le carbone réduit porte deux H, donc aucun centre asymétrique n'est créé. La configuration du carbone voisin est conservée.

### Q22
#### Solution
La **tache haute** ($R_f \approx 0{,}55$) correspond à l'aldéhyde **17**, seul composé du dépôt 1. La **tache basse** ($R_f \approx 0{,}24$) correspond à l'alcool **18**. Son groupe –OH forme des liaisons hydrogène avec la silice polaire, qui le retient davantage dans l'éluant hexane/éther (3:2).

Le dépôt 2 superpose le témoin 17 et le prélèvement. La tache haute y reste donc visible à tous les instants. Dans le dépôt 3, qui ne contient que le prélèvement, la tache haute s'atténue tandis que la tache basse s'intensifie.

### Q23
#### Solution
À 10 min, la tache de 17 est encore nette dans le dépôt 3. À 15 min, il n'en reste qu'un point infime, identique à celui observé à 20 min (figure 5). La transformation peut donc être considérée comme **pratiquement totale dès 15 min**, dans la limite de détection de la CCM.

### Q24
#### Solution
Ordre retenu : **d'abord la silylation** de l'alcool libre de 18 (TBSCl, imidazole → éther de silyle), **puis la débenzylation** (H₂, métal de transition, ex. Pd/C) de l'éther de benzyle → 19.

Justification (document 2) : les deux protections sont **orthogonales** — H₂/métal ne coupe pas l'éther de silyle, et F⁻/H₂O ne coupe pas l'éther de benzyle, donc chaque déprotection laisse l'autre intacte. Silylater après débenzylation serait non sélectif (deux alcools libres disponibles).

### Q25
#### Solution
Le butane-1,4-diol 21 est symétrique. Avec un équivalent de NaH, l'ion hydrure prélève le proton de l'un des deux groupes –OH. L'acide formé, H₂ (pKa 35), est beaucoup plus faible que l'alcool (pKa 16 à 18).

$$\mathrm{HO{-}(CH_2)_4{-}OH + NaH \longrightarrow HO{-}(CH_2)_4{-}O^-\,Na^+ + H_2(g)}$$

**[22]** est le **monoalcoolate de sodium** et le gaz dégagé est le **dihydrogène**.

### Q26
#### Solution
On note P le support de polystyrène. Le doublet de l'oxygène chargé négativement de [22] attaque le carbone du groupe P–CH₂–Cl, à l'opposé du chlore. Simultanément, le doublet de la liaison C–Cl part sur Cl. Cette **substitution nucléophile bimoléculaire** forme un éther.

$$\mathrm{P{-}CH_2Cl + {}^-O{-}(CH_2)_4{-}OH \longrightarrow P{-}CH_2{-}O{-}(CH_2)_4{-}OH + Cl^-}$$

Après hydrolyse, **23** porte un groupe –OH libre à l'extrémité de la chaîne. La résine reste intacte.

### Q27
#### Solution
Le départ de HO⁻, base forte, est défavorable. TsCl transforme l'alcool de 23 en **tosylate** $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}OTs}$. La triéthylamine capte le proton libéré. L'ion tosylate est un bon groupe partant car sa charge est délocalisée sur les oxygènes.

L'ion iodure de NaI attaque alors le carbone primaire portant –OTs par un mécanisme $\mathrm{S_N2}$. On obtient **24**, $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}I}$, toujours fixé à la résine.

## Partie V — Accès à l'épothilone A

### Q28
#### Solution
Le **fragment II** contient un acide carboxylique (pKa de 3 à 5) et une cétone. Le premier équivalent de LDA forme le carboxylate. Le second arrache un proton du CH₂ du groupe éthyle, en α de la cétone (pKa voisin de 22). De l'autre côté, le carbone quaternaire ne porte aucun H. Ces deux déprotonations sont favorables car le pKa de l'acide conjugué du LDA, la diisopropylamine, vaut 36.

L'énolate **[25]** est donc un dianion associé à deux ions lithium. La configuration du carbone portant –OTBS est conservée.

$$\boxed{\mathrm{CH_3{-}CH{=}C(O^-){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}\quad+\quad 2\,\mathrm{Li^+}}$$

### Q29
#### Solution
On écrit le fragment III R–CHO et on note A le groupe $\mathrm{{-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}$. La forme mésomère $\mathrm{CH_3{-}CH^-{-}C({=}O){-}A}$ de [25] fait apparaître le carbone nucléophile.

Lors de l'**aldolisation croisée**, son doublet attaque le carbone du groupe –CHO du fragment III. Le doublet π de C=O se déplace sur O. On obtient l'alcoolate $\mathrm{R{-}CH(O^-){-}CH(CH_3){-}C({=}O){-}A}$. L'hydrolyse acide protone l'alcoolate et le carboxylate, donnant la β-hydroxycétone **26**.

$$\mathrm{R{-}CH(OH){-}CH(CH_3){-}C({=}O){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2H}$$

### Q30
#### Solution
**a.** Le groupe carboxyle de 26 (R–COOH) réagit avec le groupe alcool du **fragment I** (R′–OH). L'alcool encombré de 26 reste intact. On peut proposer une **estérification intermoléculaire** sous catalyse acide douce, compatible avec l'éther de silyle.

1. La protonation de l'oxygène du carbonyle rend son carbone plus électrophile.
2. L'oxygène de R′–OH attaque ce carbone et les électrons π se reportent sur O. L'intermédiaire est $\mathrm{R{-}C(OH)_2{-}O^+(H)R'}$.
3. Des transferts de proton donnent $\mathrm{R{-}C(OH)(OH_2^+){-}OR'}$. Le carbonyle se reforme avec départ d'eau.
4. La déprotonation de l'ester protoné régénère le catalyseur et donne **27**, $\mathrm{R{-}C({=}O){-}OR'}$.

**b.** Cette estérification est réversible. Un **excès de fragment I** ou l'**élimination de l'eau** au fur et à mesure de sa formation, par exemple sur tamis moléculaire, déplace l'équilibre vers 27.

### Q31
#### Solution
On peut utiliser un **peroxyacide**, par exemple l'**acide méta-chloroperbenzoïque** (mCPBA). La transformation recherchée est l'**époxydation de la liaison C12=C13** du macrocycle de 28. Le peroxyacide transfère un atome d'oxygène à l'alcène pour former le cycle à trois atomes. La double liaison latérale conjuguée au thiazole doit être préservée.

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

### Q32
#### Solution
**Maille de type NaCl.** Coupes parallèles à une face, en coordonnées réduites. La ligne et la colonne centrales correspondent à la coordonnée 1/2.

```text
   z = 0          z = 1/2          z = 1
  A──B──A         B──A──B         A──B──A
  │  │  │         │  │  │         │  │  │
  B──A──B         A──B──A         B──A──B
  │  │  │         │  │  │         │  │  │
  A──B──A         B──A──B         A──B──A

  A = CN⁻         B = K⁺
```

- Les ions CN⁻ occupent les huit sommets et les six centres des faces, soit $8\times 1/8+6\times 1/2=4$ anions par maille.
- Les ions K⁺ occupent les douze milieux des arêtes et le centre du cube, soit $12\times 1/4+1=4$ cations par maille.

La maille contient 4 motifs KCN : la stœchiométrie du cristal est bien **KCN** (Z = 4).

### Q33
#### Solution
**a.** KCN(s) ⇌ K⁺(aq) + CN⁻(aq). En négligeant la basicité de CN⁻, les deux concentrations valent $s$. Dans le modèle idéal, $K_s=(s/c^\circ)^2$ avec $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$.

$$K_s=10^{-pK_s}=10^{2{,}08}$$

$$\boxed{s=c^\circ\sqrt{K_s}\approx 11\ \mathrm{mol\cdot L^{-1}}}$$

Cela correspond à environ 714 g·L⁻¹. KCN est **très soluble**, comme l'indique l'énoncé. À cette concentration, l'assimilation des activités aux concentrations réduites est une approximation grossière.

**b.** La réaction CN⁻ + H₂O ⇌ HCN + HO⁻ diminue la concentration en CN⁻ libre à quantité dissoute donnée. Pour rétablir le produit de solubilité, davantage de solide se dissout. **La basicité augmente donc la solubilité** à modèle d'activités inchangé.

### Q34
#### Solution
Les orbitales σ ont une symétrie de révolution autour de C–N (axe z). Les orbitales π ont un plan nodal contenant cet axe. Un nœud supplémentaire entre les noyaux caractérise les combinaisons antiliantes. Les surfaces a et f font apparaître les lobes suivant x. Dans d et b, les lobes suivant y se superposent partiellement en projection.

| Surface (figure 7) | Niveau (figure 6) | Type | Caractère |
|---|---|---|---|
| a | $\phi_6$ | $\pi_x^*$ | antiliant |
| b | $\phi_4$ | $\pi_y$ | liant |
| c | $\phi_1$ | $\sigma$ | liant |
| d | $\phi_7$ | $\pi_y^*$ | antiliant |
| e | $\phi_8$ | $\sigma^*$ | antiliant |
| f | $\phi_3$ | $\pi_x$ | liant |

La surface c entoure les deux noyaux sans nœud intermédiaire. Dans e, les lobes axiaux qui se font face sont de signes opposés. Les niveaux $\phi_3,\phi_4$ d'une part, $\phi_6,\phi_7$ d'autre part, sont dégénérés. La numérotation peut être permutée au sein de chaque paire.

### Q35
#### Solution
L'ion CN⁻ possède $4+5+1=10$ électrons de valence (C : 2s²2p², N : 2s²2p³, un électron supplémentaire pour la charge). Par ordre d'énergie croissante, on remplit les cinq orbitales les plus basses de la figure 6 avec deux électrons de spins opposés par orbitale.

$$(\phi_1)^2\,(\phi_2)^2\,(\phi_3)^2\,(\phi_4)^2\,(\phi_5)^2$$

On compte 8 électrons liants (ϕ1, ϕ3, ϕ4, ϕ5) et 2 électrons antiliants (ϕ2). L'ordre de liaison vaut $(8-2)/2 = 3$. L'ion est **diamagnétique** car tous ses électrons sont appariés.

### Q36
#### Solution
Une solution tampon est une solution dont le **pH varie peu** lors d'un ajout modéré d'acide ou de base, ou lors d'une dilution modérée. Elle est constituée d'un **couple acide/base conjugué** en concentrations voisines ; zone tampon efficace : pH ≈ pKa ± 1 ; capacité tampon maximale lorsque pH = pKa ([A⁻] = [HA]).

### Q37
#### Solution
Le couple tampon adapté à pH = 12,0 est le couple **HPO₄²⁻/PO₄³⁻** (pKa₃ = 12,3, le plus proche de 12,0 → meilleure capacité tampon). Relation de Henderson–Hasselbalch :

$$\mathrm{pH} = \mathrm{p}K_{a3} + \log\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]}$$

$$\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]} = 10^{12{,}0-12{,}3} = 10^{-0{,}3} \approx 0{,}50$$

**Convention usuelle du tampon.** On prend pour concentration totale celle des espèces phosphatées. À ce pH, les deux formes plus protonées sont négligeables (pKa₂ = 7,2). En posant $r=10^{-0{,}3}$, on obtient, en mol·L⁻¹,

$$a=[\mathrm{HPO_4^{2-}}]=\frac{1{,}0}{1+r}\approx 0{,}666$$

$$b=[\mathrm{PO_4^{3-}}]=ra\approx 0{,}334$$

En assimilant les concentrations introduites aux concentrations d'équilibre, on trouve pour 1,0 L de tampon environ **95 g de Na₂HPO₄** et **55 g de Na₃PO₄** (masses molaires respectives 142 et 164 g·mol⁻¹).

Pour affiner ce calcul dans le modèle idéal, on tient compte de l'hydrolyse de PO₄³⁻ en HPO₄²⁻ et HO⁻. À pH 12,0, $h=[\mathrm{HO^-}]=0{,}010\ \mathrm{mol\cdot L^{-1}}$. Il faut donc introduire les deux sels aux concentrations respectives $a-h$ et $b+h$, soit **93,2 g et 56,4 g** pour 1,0 L.

**Si l'on compte tous les ions dissous**, l'électroneutralité donne $[\mathrm{Na^+}]=2a+3b+h$. La somme des concentrations devient alors

$$1{,}0=(3+4r)a+2h$$

On obtient $a\simeq 0{,}196$ et $b\simeq 0{,}098$ en mol·L⁻¹. Les mêmes bilans donnent dans cette convention **26,4 g de Na₂HPO₄ et 17,7 g de Na₃PO₄**.

**Protocole.** Peser les deux sels anhydres pour la convention retenue, les dissoudre dans environ 800 mL d'eau distillée et transvaser quantitativement dans une fiole jaugée de 1,0 L. Y ajouter les eaux de rinçage, compléter au trait et homogénéiser. Vérifier le pH au pH-mètre étalonné, car les activités peuvent s'écarter des concentrations réduites.

### Q38
#### Solution
Masse molaire de KCN : $M = 39{,}1 + 12{,}0 + 14{,}0 = 65{,}1$ g·mol⁻¹. Quantité pour 1,00 kg :

$$n(\mathrm{KCN}) = \frac{1000}{65{,}1} \approx 15{,}4\ \mathrm{mol}$$

La transformation étant quantitative et de stœchiométrie 1:1 (HCN → CN⁻) :

$$V_a = \frac{n}{C_a} = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}$$

$$\boxed{V_a \approx 8{,}8\ \mathrm{L}\text{ de solution d'acide cyanhydrique à } 1{,}75\ \mathrm{mol\cdot L^{-1}}}$$

### Q39
#### Solution
À la frontière verticale entre les domaines de deux espèces dissoutes d'un même couple acide-base, leurs concentrations sont égales, donc pH = pKa. La figure 8 donne les estimations suivantes.

- couple **HOCN(aq)/OCN⁻(aq)** : pKa₁ ≈ 3,7 ;
- couple **HCN(aq)/CN⁻(aq)** : pKa₂ ≈ 9,2.

### Q40
#### Solution
À pH = 12,0, avec pKa(HCN/CN⁻) ≈ 9,2 :

$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = 10^{\mathrm{pH}-\mathrm{p}K_a} = 10^{2{,}8} \approx 6{,}3\times 10^{2} \gg 1$$

Plus de 99,8 % de HCN est sous forme CN⁻ : la transformation de HCN en KCN est **quantitative** au pH retenu.

### Q41
#### Solution
Couple CNO⁻/CN⁻ : CNO⁻ + 2 H⁺ + 2 e⁻ ⇌ CN⁻ + H₂O. À la frontière, [CNO⁻] = [CN⁻], donc la droite frontière suit :

$$E = E^{\circ} - 0{,}06\ \mathrm{pH}$$

Sur le segment séparant les deux anions, on lit $E \simeq -0{,}72\ \mathrm{V}$ à pH 10. Il faut extrapoler ce segment jusqu'à pH 0, car à ce pH les espèces prédominantes sont protonées.

$$\boxed{E^\circ(\mathrm{CNO^-}/\mathrm{CN^-}) \simeq (-0{,}72+0{,}06\times 10)\ \mathrm{V} = -0{,}12\ \mathrm{V}}$$

### Q42
#### Solution
**a.** En milieu basique désaéré, on compare la frontière CNO⁻/CN⁻ à celle du couple H₂O/H₂. À pH 10, cette dernière se situe à −0,60 V, au-dessus de la première (−0,72 V). Les deux droites sont parallèles. Les domaines de stabilité de l'eau et de CN⁻ sont donc disjoints dans cette zone et **l'eau peut oxyder CN⁻** même en l'absence de dioxygène.

**b.** En milieu basique, les demi-équations sont

$$\mathrm{CN^- + 2\,HO^- \rightarrow CNO^- + H_2O + 2\,e^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,HO^-}$$

$$\boxed{\mathrm{CN^-(aq) + H_2O(l) \rightarrow CNO^-(aq) + H_2(g)}}$$

Le pH disparaît du bilan. Pour la réaction écrite, la différence des potentiels standard vaut $0-(-0{,}12)=+0{,}12\ \mathrm{V}$ (Q41). Avec deux électrons échangés, on obtient à 298 K

$$\log_{10} K^\circ \simeq \frac{2\times 0{,}12}{0{,}06}=4$$

$$\boxed{K^\circ \simeq 10^4}$$

La lecture graphique ne permet de donner qu'un ordre de grandeur.

**Conclusion.** La réaction est thermodynamiquement très favorable, ce qui est compatible avec la lenteur observée.

### Q43
#### Solution
Le prélèvement doit représenter le milieu à l'instant choisi. On maintient le milieu réactionnel homogène, thermostaté et à l'abri de l'air. On effectue rapidement le prélèvement, puis une **trempe** par refroidissement immédiat pour ralentir la réaction de Q42 pendant le titrage. Une dilution éventuelle du prélèvement ne change pas la quantité de matière à titrer si l'on dose la totalité.

On maintient le milieu basique et désaéré. On isole l'électrode au calomel saturé par une allonge contenant un électrolyte inerte, par exemple du nitrate de potassium. Cela évite l'apport d'ions chlorure susceptibles de précipiter avec Ag⁺ et de perturber le titrage.

### Q44
#### Solution
L'électrode au calomel saturé (ECS) est l'**électrode de référence** du montage : son potentiel est **fixe, stable et reproductible** (E ≈ +0,24 V/ESH). Elle ferme le circuit électrochimique et sert de référence pour mesurer le potentiel de l'électrode d'argent (électrode indicatrice) ; le voltmètre à haute impédance ne laisse passer pratiquement aucun courant, donc aucune polarisation de l'ECS.

### Q45
#### Solution
**Réaction de complexation** (avant l'équivalence) :

$$\mathrm{Ag^+_{(aq)} + 2\,CN^-_{(aq)} \rightarrow [Ag(CN)_2]^-_{(aq)}}$$

$$K_1 = \beta_2 = 10^{21{,}1}$$

**Réaction de précipitation** (au-delà du point anguleux) :

$$\mathrm{[Ag(CN)_2]^-_{(aq)} + Ag^+_{(aq)} \rightarrow 2\,AgCN_{(s)}}$$

On additionne la dissociation d'un ion complexe (constante $1/\beta_2$) et deux fois la précipitation d'AgCN (constante $1/K_s$ pour la formation d'une mole). On obtient

$$K_2=\frac{1}{\beta_2 K_s^2}$$

$$\boxed{K_2=10^{2\times 15{,}8-21{,}1}=10^{10{,}5}}$$

**Commentaire** : $K_1$ et $K_2$ sont toutes deux très supérieures à 1 → les deux réactions sont **quantitatives** ; le titrage est donc possible, avec un saut de potentiel net au point anguleux (début de la précipitation d'AgCN).

### Q46
#### Solution
**a.** Au point anguleux, la complexation est achevée et la précipitation commence. D'après la première réaction de Q45, **un ion Ag⁺ complexe deux ions CN⁻**. Pour le prélèvement de volume $V'$, on a donc

$$C(t_i)=\frac{2C_{\mathrm{Ag}}V_{\text{éq}}}{V'}$$

$$C(t_i)=2\times 1{,}0\times 10^{-2}\times \frac{4{,}81}{10{,}0}=9{,}62\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

Le facteur 2 est exact. Pour les trois grandeurs indépendantes, on divise chaque tolérance par $\sqrt{3}$ avant de composer les incertitudes relatives.

$$\frac{u(C)}{C}=\frac{1}{\sqrt{3}}\sqrt{0{,}01^2+\left(\frac{0{,}01}{4{,}81}\right)^2+\left(\frac{0{,}02}{10{,}0}\right)^2}\simeq 6{,}01\times10^{-3}$$

L'incertitude-type est donc $u(C)\simeq 5{,}8\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$.

$$\boxed{C(t_i)=(9{,}62\pm 0{,}06)\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**b.** L'ordonnée de la figure 10 est le logarithme de la valeur numérique de la concentration en mol·L⁻¹. On trouve $\ln(0{,}00962)\simeq -4{,}644$, ce qui correspond, compte tenu de l'incertitude, au **dernier point**, d'abscisse **$t_i\simeq 48\ \mathrm{h}$**.

### Q47
#### Solution
Les points de la figure 10 sont sensiblement alignés compte tenu des barres d'incertitude. Pour un **ordre $a=1$**, la loi $-\mathrm{d}C/\mathrm{d}t=k_1 C$ donne par séparation des variables et intégration

$$\ln C(t)=\ln C_0-k_1 t$$

La régression imprimée sur la figure 10 est $\ln C(t)=-0{,}0008\,t-4{,}6046$, avec $t$ en heures et $C$ en mol·L⁻¹. L'ordonnée à l'origine est proche de $\ln(10^{-2})\simeq -4{,}6052$, ce qui conforte l'hypothèse. La pente est l'opposé de la constante de vitesse.

$$\boxed{k_1(50\,{}^\circ\mathrm{C})\simeq 8\times10^{-4}\ \mathrm{h^{-1}}}$$

### Q48
#### Solution
La loi d'Arrhenius $k_1=A\exp[-E_a/(RT)]$ conduit à

$$\ln k_1=\ln A-\frac{E_a}{R}\frac{1}{T}$$

On complète le tableau 1 par la valeur de Q47. Avec $T=\theta+273$ et $k_1$ exprimée en h⁻¹, les valeurs à porter en ordonnée sont les suivantes.

| $T$ (K) | 323 | 345 | 354 | 368 |
|---|---:|---:|---:|---:|
| $\ln k_1$ | −7,131 | −4,576 | −3,990 | −2,538 |

La régression linéaire de $\ln k_1$ en fonction de $1/T$ donne une pente $p\simeq -1{,}199\times 10^4\ \mathrm{K}$. On en déduit

$$\boxed{E_a=-Rp\simeq 9{,}96\times 10^4\ \mathrm{J\cdot mol^{-1}}\simeq 100\ \mathrm{kJ\cdot mol^{-1}}}$$

## Partie II — Extraction de l'or par cyanuration

**II.1 — Cyanuration de l'or**

### Q49
#### Solution
- Au : nombre d'oxydation 0 dans Au(s) → **+I** dans Au(CN)₂⁻ : Au est **oxydé** → c'est le **réducteur** ;
- O : 0 dans O₂(aq) → **–II** dans H₂O/HO⁻ : O₂ est réduit → c'est l'**oxydant**.

(C et N gardent leurs n.o. dans CN⁻ : C +II, N –III.)

**II.2 — Adsorption par le charbon actif**

### Q50
#### Solution
On assimile le complexe Au(CN)₂⁻ à un **dipôle permanent**, conformément à l'hypothèse de l'énoncé. Avec le carbone (graphite) très polarisable, il se développe des interactions de **London** (dipôle instantané – dipôle induit, toujours présentes) et de **Debye** (dipôle permanent – dipôle induit). Ordre de grandeur de l'énergie de ces interactions de Van der Waals :

$$\boxed{E \sim \text{quelques kJ·mol}^{-1}\ \text{à quelques dizaines de kJ·mol}^{-1}}$$

(adsorption exothermique, $\Delta_{ads}H^{\circ} < 0$).

### Q51
#### Solution
Relation de Van't Hoff : $\dfrac{d\ln K}{dT} = \dfrac{\Delta_rH^{\circ}}{RT^2}$. Ici $\Delta_{ads}H^{\circ} < 0$ (exothermique) → **K diminue quand T augmente**. Conséquence : le **refroidissement** favorise l'adsorption du complexe sur le charbon (K plus grand à basse T) ; le traitement par **l'eau chaude** favorise la désorption (K plus petit à haute T), le complexe passant dans le filtrat chaud récupéré.

**II.3 — Électrolyse permettant d'obtenir l'or métallique**

### Q52
#### Solution
```text
                Générateur (1,7 V, 20 mA)
          ┌────── (+)           (−) ───────┐
       e⁻ ↑                                ↓ e⁻
          │                                │
     Anode (+)                       Cathode (−)
       plomb                         laine d'acier
    │     │                                │     │
    │~~~~~│~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~│~~~~~│
    │     │     Filtrat basique, pH 14     │     │
    └────────────────────────────────────────────┘
```

Les électrons vont de l'anode à la borne positive et de la borne négative à la cathode. Dans la solution, les ions transportent le courant.

**À l'anode**, l'oxydation de l'eau en milieu basique libère du dioxygène.

$$\mathrm{4\,HO^- \longrightarrow O_2 + 2\,H_2O + 4\,e^-}$$

**À la cathode**, le complexe d'or et l'eau peuvent être réduits.

$$\mathrm{[Au(CN)_2]^- + e^- \longrightarrow Au(s) + 2\,CN^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \longrightarrow H_2 + 2\,HO^-}$$

Si du dioxygène dissous atteint la cathode, il peut aussi y être réduit selon la réaction inverse de celle de l'anode. On néglige cette éventuelle contribution dans le tracé du dépôt d'or.

### Q53
#### Solution
On prend des pressions de gaz standard et, faute de concentrations, des activités unitaires pour le complexe et CN⁻. On estime ainsi le potentiel de dépôt de l'or à −0,60 V. Pour l'eau, la correction de pH vaut $-0{,}06\times14=-0{,}84$ V. En ajoutant les surpotentiels fournis, on obtient les seuils suivants.

| Réaction | Potentiel d'équilibre (V) | Surpotentiel (V) | Seuil (V) |
|---|---:|---:|---:|
| Formation de H₂ sur acier | −0,84 | −0,40 | −1,24 |
| Dépôt de Au sur acier | −0,60 | 0 | −0,60 |
| Formation de O₂ sur plomb | +0,39 | +0,60 | +0,99 |
| Formation de O₂ sur acier | +0,39 | +1,00 | +1,39 |

Sur ce tracé qualitatif, les courants d'oxydation sont positifs. La réduction du complexe d'or présente un palier de diffusion.

```text
                             i
                             ↑             O₂ (Pb)   O₂ (acier)
                             │                ╱         ╱
                             │               ╱         ╱
                             │             _╱        _╱
 ──────┬────────────┬────────┼────────────┬─────────┬──────→ E (V)
      ╱            ╱         │          +0,99     +1,39
     ╱   _________╱ Au       │
    ╱ H₂                     │
    −1,24         −0,60      0
```

Le **dépôt d'or à la cathode** et le **dégagement de dioxygène à l'anode de plomb** sont possibles dès que la tension atteint approximativement

$$U_{\min} = [0{,}99-(-0{,}60)]\ \mathrm{V}=1{,}59\ \mathrm{V}$$

Le dégagement de H₂ demanderait environ $0{,}99-(-1{,}24)=2{,}23$ V. La tension de **1,7 V** permet donc le dépôt sélectif dans ce modèle et laisse environ 0,11 V pour la chute ohmique et la polarisation supplémentaire à courant non nul.

### Q54
#### Solution
La **laine d'acier** offre une plus grande surface développée qu'une plaque de même encombrement. À intensité égale, elle diminue la densité de courant et la polarisation. Elle augmente aussi la valeur absolue du courant limite de diffusion du complexe.

Le surpotentiel de dégagement de O₂ est plus faible sur le **plomb** (+0,6 V) que sur l'acier (+1,0 V). Une anode d'acier porterait le seuil estimé à $1{,}39-(-0{,}60)=1{,}99$ V, au-delà de la tension disponible.

### Q55
#### Solution
Quantité d'or visée : $n(\mathrm{Au}) = \dfrac{1{,}0}{197{,}0} = 5{,}08\times10^{-3}$ mol. La réduction Au⁺ + e⁻ → Au exige 1 électron par atome :

$$Q = n(\mathrm{Au})\,F = 5{,}08\times10^{-3} \times 9{,}65\times10^{4} \approx 4{,}9\times10^{2}\ \mathrm{C}$$

Avec un rendement faradique de 90 % :

$$t = \frac{Q}{0{,}90\,I} = \frac{4{,}9\times10^{2}}{0{,}90 \times 0{,}020} \approx 2{,}7\times10^{4}\ \mathrm{s}$$

$$\boxed{t \approx 2{,}7\times10^{4}\ \mathrm{s} \approx 7{,}6\ \mathrm{h}\ \text{(environ 7 h 34 min)}}$$

## Bilan

- **Problème 1 (chimie organique)** : stéréochimie (CIP, R/S et E/Z, $2^8 = 256$ stéréoisomères pour l'épothilone A) ; spectroscopies (IR : C=O conjugué ≈ 1 675 cm⁻¹, C=C conjugué ≈ 1 624 cm⁻¹ ; RMN ¹H : CHO ≈ 9,6 ppm, vinyle terminal 5,0–5,8 ppm avec ³J trans ≈ 17 Hz et cis ≈ 10 Hz) ; synthèse (réduction par LiAlH₄, oxydation contrôlée, allylmagnésien, allylborane chiral, dérivatisation de Mosher) ; protections orthogonales (silyle/benzyle) ; CCM (polarité, Rf) ; Corey–Enders (SAMP/LDA) ; pouvoir rotatoire spécifique [α]D²²(fragment I) ≈ –20,8°·mL·g⁻¹·dm⁻¹ (e.e. = 97,0 %).
- **Problème 2 (chimie générale et électrochimie)** : maille CFC de KCN (Z = 4) ; solubilité $s = c^\circ \sqrt{K_s} \approx 11$ mol·L⁻¹, augmentée par la basicité de CN⁻ ; tampon phosphate pH 12,0 (pKa₃ = 12,3, ratio 0,50) ; $V_a \approx 8{,}8$ L pour 1,00 kg de KCN ; diagramme E–pH (pKa ≈ 3,7 et 9,2 ; E°(CNO⁻/CN⁻) ≈ –0,12 V ; réaction CN⁻ + H₂O → CNO⁻ + H₂, K° ≈ 10⁴, lente) ; titrage par Ag⁺ ($\beta_2 = 10^{21{,}1}$, $K_2 = 1/(\beta_2 K_s^2) = 10^{10{,}5}$) : C = (9,62 ± 0,06)×10⁻³ mol·L⁻¹ vers 48 h ; cinétique d'ordre 1, k₁(50 °C) ≈ 8×10⁻⁴ h⁻¹, Ea ≈ 100 kJ·mol⁻¹ ; cyanuration de l'or (O₂ oxydant, Au réducteur) ; adsorption exothermique (Van't Hoff) ; électrolyse à 1,7 V (dépôt d'or à la cathode d'acier, O₂ au plomb) : ≈ 7,6 h pour 1,0 g d'or à 90 %.
