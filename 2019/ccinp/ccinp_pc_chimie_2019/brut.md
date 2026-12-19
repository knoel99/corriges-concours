# CCINP PC — Chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bdd6d2cbfab045dd127709f6434ef536ff862067#diff-4d4192fc3976d7e28215f0633831de11e6929d2948b8873bdf87bc2e215f1b37) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2019 (jeudi 2 mai, 14 h – 18 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun découpé en trois parties, soit **48 questions** au total, et se termine par une page de données (tables RMN ¹H et IR, numéros atomiques des platinoïdes, données cristallographiques de Rh et Pt, enthalpies standard de formation, $R = 8{,}31\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$).

- **Problème 1 — La serricornine** (Q1–Q25) : phéromone sexuelle du scarabée du tabac. Partie I : étude de la molécule (nomenclature, équilibre forme linéaire/forme cyclique, stéréochimie, mécanismes, RMN ¹H et IR) ; partie II : synthèse de Pilli et Murta (1988) à partir de la 2-méthyl-2-triméthylsilyloxypentan-3-one (énolate de LDA, aldol, réaction de Horner–Wadsworth–Emmons du document 1, lactone) ; partie III : synthèse de Mori et coll. (1982) à partir de la cellulose (dithioacétals du document 2, umpolung de Corey–Seebach, époxyde, organomagnésien, protection de l'alcool en acétal mixte).
- **Problème 2 — Le rhodium** (Q26–Q48) : partie I, extraction : structure électronique de Rh, complexes chlorés Rh(III) (documents 3 et 4), stéréoisomérie ; partie II, catalyse : cycle d'hydroformylation catalysé par $\mathrm{RhH(CO)(PPh_3)_2}$, économie atomique, puis cinétique de l'oxydation de NO en NO₂ (loi de vitesse, mécanisme, bilan en réacteur agité) ; partie III, alliages et procédé industriel : maille CFC de Pt et Rh, diagramme binaire Pt–Rh (document 5), courbe d'analyse thermique, procédé Ostwald de synthèse de HNO₃ (document 6, affinité chimique et bilan thermique).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas réactionnels (schémas 1 à 4), la figure 1, les graphiques des documents 3 et 4 et le diagramme binaire du document 5 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1 — La serricornine · Partie I (Autour de la serricornine)

### Q1
#### Solution
La forme linéaire de la serricornine est la 7-hydroxycétone :

$$\mathrm{CH_3CH_2COCH(CH_3)CH_2CH(CH_3)CH(OH)CH_2CH_3}$$

$$\boxed{\text{7-hydroxy-4,6-diméthylnonan-3-one}}$$

### Q2
#### Solution
- **Forme linéaire** : groupe carbonyle $\mathrm{C{=}O}$ en C3 (fonction **cétone**) et groupe hydroxyle $\mathrm{OH}$ en C7 (fonction **alcool secondaire**).
- **Forme cyclique** : le doublet de l'oxygène de l'alcool attaque le carbone carbonyle : il se forme un **hémiacétal cyclique (lactol)**, cycle oxane à 6 sommets (O–C7–C6–C5–C4–C3), le carbone hémiacétalique C3 portant $\mathrm{OH}$ et le groupe éthyle.

### Q3
#### Solution
Le carbone asymétrique marqué (carbinol C7 de la forme linéaire, schéma 1) porte les substituants, par priorités CIP décroissantes : $\mathrm{OH}$ (1), chaîne C6 (2, carbone lié à C, C, H), chaîne C8 éthyle (3, carbone lié à C, H, H), $\mathrm{H}$ (4). La configuration absolue de la serricornine naturelle étant $(4S,6S,7S)$ :

$$\boxed{\text{descripteur } S \text{ pour le carbone marqué}}$$

### Q4
#### Solution
Mécanisme (catalyse acide, traces) de la cyclisation en hémiacétal :

1. Protonation de l'oxygène du carbonyle : $\mathrm{R_2C{=}O + H^+ \rightarrow R_2C{=}OH^+}$, qui active le carbone carbonyle (plus électrophile).
2. Attaque nucléophile intramoléculaire de l'oxygène de l'alcool (C7) sur le carbone carbonyle (C3) : intermédiaire tétraédrique cyclique (oxonium).
3. Déprotonation : régénération de $\mathrm{H^+}$ (catalyseur) et formation de l'hémiacétal cyclique.

L'équilibre est déplacé vers la forme cyclique par acétylation de l'OH (Q5).

### Q5
#### Solution
Acétylation par l'anhydride acétique (schéma 1) : mécanisme d'addition-élimination sur l'un des carbonyles de $\mathrm{(CH_3CO)_2O}$ :

1. Attaque nucléophile de l'oxygène de l'alcool (C7) sur le carbone carbonyle de $\mathrm{Ac_2O}$ → intermédiaire tétraédrique.
2. Rupture de la liaison C–O centrale : départ de l'ion acétate $\mathrm{CH_3CO_2^-}$ et formation de la liaison ester $\mathrm{C7{-}O{-}COCH_3}$.
3. Déprotonation par la triéthylamine.

Produit : **7-acétoxy-4,6-diméthylnonan-3-one**. **Rôle de $\mathrm{Et_3N}$** : base — elle neutralise l'acide acétique formé (déplacement de l'équilibre) et déprotonne l'intermédiaire ; elle évite un milieu acide, qui catalyserait l'ouverture du cycle (retour à la forme linéaire).

### Q6
#### Solution
Le signal $\delta = 4{,}64$ ppm (dt, $^{3}J = 7{,}9$ Hz et $4{,}9$ Hz, 1 H) est attribué au **proton porté par le carbone C7 lié à l'oxygène de l'ester** ($\mathrm{CH{-}OAc}$) : la table de données donne la gamme 4,6–7,0 ppm pour ce type de proton. Multiplicité : ce proton est couplé aux deux protons du méthylène C8 ($^{3}J = 7{,}9$ Hz → triplet) et au proton du méthine C6 ($^{3}J = 4{,}9$ Hz → doublet), d'où un **doublet de triplet** (dt), intégrant pour 1 H.

### Q7
#### Solution
La serricornine acétylée possède deux carbonyles non conjugués :

- bande à $1735\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{=}O})$ de l'**ester saturé** (acétate, gamme $1730$–$1750\ \mathrm{cm^{-1}}$) ;
- bande à $1715\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{=}O})$ de la **cétone saturée** en C3 (gamme $1705$–$1725\ \mathrm{cm^{-1}}$).

## Problème 1 — La serricornine · Partie II (Synthèse de Pilli et Murta, 1988)

Le substrat de départ, nommé dans l'énoncé, est la cétone $\alpha$-silyloxée :

$$\mathrm{(CH_3)_2C(OSi(CH_3)_3)COCH_2CH_3}$$

(schéma 2, image non OCRisée : les structures des intermédiaires 3, 5, 7, 9, 10, [11] et 12 se lisent sur le schéma ; on donne ci-dessous les mécanismes et les conclusions forcées par l'énoncé).

### Q8
#### Solution
La LDA, base forte et encombrée, arrache un proton $\alpha$ de la cétone. Le seul carbone $\alpha$ porteur d'hydrogène est le $\mathrm{CH_2}$ du groupe éthyle (l'autre côté, $\mathrm{C(CH_3)_2(OTMS)}$, est quaternaire). L'intermédiaire [2] est l'**énolate lithié** :

$$\mathrm{CH_3CH{=}C(O^-Li^+)C(CH_3)_2OSi(CH_3)_3}$$

avec la forme carbanion résonante $\mathrm{CH_3CH^-{-}C({=}O)C(CH_3)_2OSiMe_3}$, et formation de diisopropylamine.

### Q9
#### Solution
[2] réagit par **aldolisation** sur le composé carbonylé figuré au schéma 2 : attaque nucléophile du carbone énolique de [2] sur le carbone carbonyle, puis protonation de l'alkolate formé (au workup), ce qui donne la **β-hydroxycétone 3** (l'OH apporté est en position β par rapport au carbonyle de la cétone). Mécanisme type : addition nucléophile du carbanion énolate sur $\mathrm{C{=}O}$, intermédiaire alcoolate, protonation.

### Q10
#### Solution
Le composé **5** est obtenu à partir de **4** par **réduction de la cétone** par le tétrahydruroborate de sodium $\mathrm{NaBH_4}$ (schéma 2). Mécanisme : **addition nucléophile d'un ion hydrure** $\mathrm{H^-}$ (cédé par $\mathrm{NaBH_4}$) sur le carbone du carbonyle, formant un alcoolate, protoné au traitement (EtOH) → **alcool secondaire**. Cette réduction crée un **nouveau carbone asymétrique** (le carbinol issu du carbonyle), les autres centres étant fixés dans 4. On obtient donc **deux stéréoisomères**, **épimères** en ce nouveau carbone, qui sont **diastéréoisomères** l'un de l'autre (la réduction n'est pas stéréosélective). (Structure exacte de 5 : schéma 2.)

### Q11
#### Solution
Le composé **5** est un **diol-1,2** (α-glycol) : la réduction de Q10 a transformé la cétone de 4 en alcool secondaire, **voisin** de l'alcool tertiaire $\mathrm{{-}C(CH_3)_2OH}$ (motif $\mathrm{{-}CH(OH){-}C(CH_3)_2OH}$). Le réactif **6** est l'**acide périodique** $\mathrm{HIO_4}$ (ou le tétraacétate de plomb $\mathrm{Pb(OAc)_4}$), qui réalise la **coupure oxydante du diol-1,2** : la liaison C–C entre les deux carbones porteurs de $\mathrm{OH}$ est rompue, donnant l'**aldéhyde 7** d'un côté et une cétone de l'autre. Le sous-produit $\mathrm{C_3H_6O}$ est la **propanone (acétone)** :

$$\boxed{\mathrm{(CH_3)_2C{=}O}}$$

(la coupure du motif $\mathrm{{-}CH(OH){-}C(CH_3)_2OH}$ libère $\mathrm{(CH_3)_2C{=}O}$ ; cohérent avec le schéma 2).

### Q12
#### Solution
D'après le document 1, le réactif 8 est un **phosphonate stabilisé** par le groupe ester. L'ester α,β-insaturé **9** porte un **méthyle en α** du $\mathrm{CO_2Et}$ (schéma 2, motif $\mathrm{{-}CH{=}C(CH_3){-}CO_2Et}$) : le phosphonate est donc le **2-(diéthoxyphosphoryl)propanoate d'éthyle** :

$$\boxed{\mathrm{(EtO)_2P(O)CH(CH_3)CO_2Et}}$$

**Séquence en deux étapes** :
1. **Michaelis–Arbuzov** : $\mathrm{P(OEt)_3 + BrCH(CH_3)CO_2Et \xrightarrow{\Delta} (EtO)_2P(O)CH(CH_3)CO_2Et + EtBr}$ (à partir du 2-bromopropanoate d'éthyle ; le sous-produit $\mathrm{EtBr}$ est volatil, réaction sans solvant possible).
2. **Horner–Wadsworth–Emmons** : déprotonation du phosphonate 8 par une base (Et₃N, MeONa, NaH…) → carbanion $\mathrm{(EtO)_2P(O)C^-(CH_3)CO_2Et}$, qui réagit avec l'aldéhyde 7 pour donner l'**ester α,β-insaturé 9 de configuration (E)**, avec libération d'un phosphate hydrosoluble.

**Mécanismes** : Arbuzov = attaque SN2 du phosphite sur le C–Br, puis déalkylation de l'intermédiaire phosphonium par $\mathrm{Br^-}$ (départ de $\mathrm{EtBr}$). HWE = attaque du carbanion sur $\mathrm{C{=}O}$ de l'aldéhyde, intermédiaire oxaphosphetane, cycloréversion en alcène + phosphate ; la sélectivité **(E)** est élevée et le phosphate, soluble dans l'eau, se sépare facilement (purification facile).

### Q13
#### Solution
Le composé **10** est obtenu par **hydrogénation catalytique** de l'ester α,β-insaturé 9 ($\mathrm{H_2}$, $\mathrm{PtO_2}$ cat. — catalyseur d'Adams ; schéma 2) : la double liaison $\mathrm{C{=}C}$ est réduite, le groupe acétoxy déjà présent (depuis 4) étant conservé. On obtient l'**ester saturé** :

$$\mathrm{CH_3CH_2{-}CH(OAc){-}CH(CH_3){-}CH_2{-}CH(CH_3){-}CO_2Et}$$

### Q14
#### Solution
On fait réagir du **sodium métallique** sur du méthanol anhydre :

$$\mathrm{2\,Na + 2\,CH_3OH \rightarrow 2\,CH_3ONa + H_2\uparrow}$$

(ajout progressif du sodium, refroidissement, méthanol anhydre).

### Q15
#### Solution
Par transestérification de l'acétate de 10 par $\mathrm{MeO^-}$ (mécanisme addition-élimination sur le carbonyle de l'acétate, départ de l'alcoolate de 10), on obtient l'**hydroxy ester [11]**, avec libération d'**acétate de méthyle** :

$$\mathrm{10{-}OAc + MeO^- \rightarrow [11]{-}OH + MeCO_2Me}$$

### Q16
#### Solution
La lactone 12 est une **δ-lactone (cycle à 6 sommets)** — c'est ce que montre la figure 1 (image) avec ses deux conformations chaise. Les deux chaises s'obtiennent par retournement du cycle ; la **conformation chaise la plus stable est celle où le (les) substituant(s) volumineux est (sont) en position équatoriale**, car cela minimise les interactions 1,3-diaxiales (gauche) avec les hydrogènes axiaux du cycle.

### Q17
#### Solution
Préparation du bromure d'éthylmagnésium :

$$\mathrm{EtBr + Mg^0 \xrightarrow{Et_2O\ (ou\ THF)\ anhydre} EtMgBr}$$

**Trois précautions opératoires** : (1) verrerie et solvant **rigoureusement anhydres** (le réactif de Grignard est détruit par l'eau : $\mathrm{EtMgBr + H_2O \rightarrow C_2H_6 + Mg(OH)Br}$) ; (2) **atmosphère inerte** (N₂ ou Ar, tube à CaCl₂) pour exclure O₂ et CO₂ ; (3) ajout **progressif** de EtBr et amorçage (chauffage doux, cristal d'iode) pour maîtriser l'exothermie.

## Problème 1 — La serricornine · Partie III (Synthèse de Mori et coll., 1982)

(Schéma 3, image non OCRisée ; le document 2 (dithioacétals, umpolung) est en revanche entièrement en texte.)

### Q18
#### Solution
Chaque atome de soufre du 1,3-dithiane est entouré de 2 liaisons (C–S–C) et 2 doublets non liants : modèle VSEPR **AX₂E₂**, géométrie des doublets tétraédrique, molécule **coudée (angulaire)**, angle attendu voisin de 109,5°. La valeur mesurée (99°) est inférieure : les doublets non liants, plus volumineux, exercent des répulsions plus fortes (lp–lp > lp–bp > bp–bp) qui compriment l'angle C–S–C ; de plus les orbitales 3p du soufre recouvrent imparfaitement les orbitales du carbone.

### Q19
#### Solution
D'après le document 2, le réactif 14 est le **1,3-propanedithiol** $\mathrm{HS{-}(CH_2)_3{-}SH}$, en présence d'une quantité **catalytique d'acide** (par exemple $\mathrm{BF_3\cdot Et_2O}$ ou HCl), avec **élimination de l'eau** du milieu (Dean-Stark) pour déplacer l'équilibre. Mécanisme (analogue à celui des acétals) : protonation du carbonyle, attaque du premier thiol → hémithioacétal, protonation de l'OH puis perte d'eau → ion thionium, attaque du second thiol, déprotonation → **1,3-dithiane 15**.

### Q20
#### Solution
Le composé 15 porte **deux fonctions alcool voisines** : une **primaire** ($\mathrm{HOCH_2{-}}$) et une **secondaire** ($\mathrm{{-}CH(OH){-}}$) (schéma 3). Avec **un seul équivalent** de TsCl (pyridine, 0 °C), seul l'**alcool primaire**, moins encombré et donc plus réactif, est tosylé : $\mathrm{R{-}CH_2OH + TsCl \xrightarrow{pyridine} R{-}CH_2OTs + HCl}$ (la pyridine piège HCl). C'est la **sélectivité** recherchée : l'alcool secondaire, plus encombré, reste libre (un excès de TsCl tosylerait les deux). Le produit **16** est donc le **tosylate primaire**. **Intérêt** : $\mathrm{OTs}$ est un excellent groupe partant ; l'alcoolate secondaire voisin pourra alors fermer l'**époxyde 18** par substitution intramoléculaire (Q21).

### Q21
#### Solution
Le réactif 17 est une **base forte** (NaOH, KOH ou NaH). Mécanisme (Williamson intramoléculaire) : la base déprotonne l'alcool résiduel de 16 → alcoolate, qui attaque par l'arrière le carbone portant $\mathrm{OTs}$ (SN2 intramoléculaire), d'où l'**époxyde 18** et départ de $\mathrm{TsO^-}$.

### Q22
#### Solution
Le réactif 19 est un **organomagnésien $\mathrm{RMgX}$** (par exemple $\mathrm{EtMgBr}$, cf. Q17 ; un cuprate $\mathrm{R_2CuLi}$ convient aussi). L'ouverture de l'époxyde 18 se fait par attaque du carbanion sur le **carbone le moins encombré** de l'époxyde (SN2, contrôle stérique) : c'est la **régiosélectivité** de l'ouverture, qui conduit à l'**alcool 20**.

### Q23
#### Solution
Protonation de l'éther vinylique $\mathrm{EtO{-}CH{=}CH_2}$ : deux carbocations sont possibles :

- $\mathrm{EtO{-}CH^+{-}CH_3}$ (protonation du $\mathrm{CH_2}$ terminal) ;
- $\mathrm{EtO{-}CH_2{-}CH_2^+}$ (protonation du $\mathrm{CH}$ interne, primaire).

Le plus stable est $\mathrm{EtO{-}CH^+{-}CH_3}$, stabilisé par mésomérie donneur de l'oxygène (forme oxonium $\mathrm{EtO^+{=}CHCH_3}$). La réaction étant sous **contrôle cinétique** avec un état de transition **tardif** (postulat de Hammond : l'ET ressemble au carbocation), le carbocation le plus stable se forme le plus vite : **oui, la formation majoritaire de 23 était prévisible a priori**. Utilité : l'addition de l'alcool de 21 sur ce carbocation donne un **acétal mixte** (éther de **1-éthoxyéthyle**), c'est-à-dire la forme **protégée** de la fonction alcool (stable en milieu basique, clivable par hydrolyse acide).

### Q24
#### Solution
Le 1,3-dithiane est **déjà présent** dans 23 (introduit à l'étape 14 → 15) ; son **proton en C2 est acide** (umpolung de Corey–Seebach, document 2). Le passage 23 → 24 est une **alkylation** : le *n*-butyllithium déprotone le carbone C2 du dithiane → **carbanion nucléophile**, qui réagit avec l'**iodoéthane** (SN2) en y fixant un groupe **éthyle**. Le composé **24** est donc le dérivé de 23 dont le carbone C2 du dithiane, d'abord porteur d'un H, porte désormais un **éthyle** (l'alcool restant protégé en acétal mixte). Cet éthyle deviendra, après hydrolyse du dithiane (Q25), le groupe éthyle de la cétone de la serricornine.

### Q25
#### Solution
Les deux étapes sont :

1. **Déprotection du dithioacétal** par un réactif mercurique (Hg²⁺, par exemple $\mathrm{Hg(ClO_4)_2}$ ou NCS/Ag⁺) — haute affinité de Hg²⁺ pour le soufre (document 2) — qui régénère la **cétone** (portant l'éthyle introduit en Q24) ;
2. **Déprotection de l'acétal mixte** (éther de 1-éthoxyéthyle) par hydrolyse acide ($\mathrm{H_3O^+}$), qui régénère l'alcool.

On obtient alors la serricornine (équilibre entre forme linéaire et forme cyclique).

## Problème 2 — Le rhodium · Partie I (Extraction du rhodium)

### Q26
#### Solution
Rh appartient à la 5ᵉ ligne (période 5 : Z de 37 à 54) et possède 9 électrons de valence (groupe 9) :

$$\boxed{Z(\mathrm{Rh}) = 45}$$

Configuration électronique (observée) :

$$\boxed{[\mathrm{Kr}]\,4d^8\,5s^1}$$

(au lieu de $4d^7 5s^2$ prévue par la règle de Klechkowski : anomalie de la période 5, comme Nb, Mo, Ru, Pd, due à la stabilité particulière de la configuration $4d^8 5s^1$, les niveaux 4d et 5s étant quasi dégénérés).

### Q27
#### Solution
Rh(III) : on retire 3 électrons en commençant par ceux de plus grand $n$ (5s d'abord) :

$$\mathrm{Rh^{3+}:\ [Kr]\,4d^6}$$

Cette configuration **n'est pas celle que prévoit la règle de Klechkowski** appliquée mécaniquement à 42 électrons ($[\mathrm{Kr}]\,5s^2\,4d^4$) : les règles de remplissage s'appliquent aux atomes neutres, et pour un cation ce sont les électrons 5s qui partent d'abord. La **stabilité particulière de Rh(III)** provient du champ des ligands : en géométrie octaédrique, un système $d^6$ bas spin donne la configuration $t_{2g}^6$ (règle des 18 électrons, stabilisation de champ cristallin maximale), d'où des complexes Rh(III) très stables et cinétiquement inertes.

### Q28
#### Solution
C'est l'**iridium Ir** (Z = 77), situé juste sous Rh dans la classification (même groupe 9) : mêmes électrons de valence, et la contraction des lanthanides rend les rayons ioniques de $\mathrm{Rh^{3+}}$ et $\mathrm{Ir^{3+}}$ quasi identiques, d'où des propriétés chimiques très semblables (complexes octaédriques stables au degré +III).

### Q29
#### Solution
$\mathrm{PtCl_6^{2-}}$ possède 6 ligands autour de Pt(IV) : géométrie **octaédrique**. Représentation de Cram : octaèdre avec les 6 Cl aux sommets ($\pm x, \pm y, \pm z$ autour de Pt), 4 dans le plan équatorial et 2 en axial (traits pleins/pointillés selon l'avant/l'arrière). Angles valenciels Cl–Pt–Cl : **90°** (ligands adjacents) et **180°** (ligands opposés).

### Q30
#### Solution
Le complexe $[\mathrm{RhCl_2(H_2O)_4}]^+$ (p = 2, q = 4) est octaédrique, de type $\mathrm{MA_2B_4}$ : il existe **2 stéréoisomères**, **cis** (les deux Cl adjacents, angle 90°) et **trans** (Cl opposés, angle 180°). Ce sont des **diastéréoisomères** (isomères géométriques de configuration).

### Q31
#### Solution
Les complexes sont $[\mathrm{RhCl_p(H_2O)_q}]^{x+}$ avec $p+q=6$ et charge $x = 3-p$ ; à concentration croissante en $\mathrm{Cl^-}$, $p$ croît de 0 à 6 :

$$\mathrm{A = [Rh(H_2O)_6]^{3+}}$$

$$\mathrm{B = [RhCl(H_2O)_5]^{2+}}$$

$$\mathrm{C = [RhCl_2(H_2O)_4]^+}$$

$$\mathrm{D = [RhCl_3(H_2O)_3]}$$

$$\mathrm{E = [RhCl_4(H_2O)_2]^-}$$

$$\mathrm{F = [RhCl_5(H_2O)]^{2-}}$$

$$\mathrm{G = [RhCl_6]^{3-}}$$

### Q32
#### Solution
Réaction : $\mathrm{[Rh(H_2O)_6]^{3+} + Cl^- \rightleftharpoons [RhCl(H_2O)_5]^{2+} + H_2O}$ (complexe A → B). Constante :

$$K = \frac{[\mathrm{B}]}{[\mathrm{A}]\,[\mathrm{Cl^-}]}$$

(l'eau, solvant en large excès, a une activité prise égale à 1). **Estimation graphique** (document 3, image) : en tout point de l'axe des abscisses, $K = \dfrac{[\mathrm{B}]/[\mathrm{A}]}{[\mathrm{Cl^-}]}$ ; en particulier au croisement des courbes A et B ($[\mathrm{A}] = [\mathrm{B}]$), $K \approx 1/[\mathrm{Cl^-}]_{\text{croisement}}$. Lecture des valeurs sur le graphique (limite : image non OCRisée, méthode donnée).

### Q33
#### Solution
Sur le graphique du **document 4**, on lit la concentration $C$ en $\mathrm{AlCl_3}$ donnant ≈ 90 % d'extraction de Rh ; elle reste **modérée** ($C \lesssim 2\ \mathrm{mol\cdot L^{-1}}$, borne du document 4), d'où $[\mathrm{Cl^-}] = 3C \lesssim 6\ \mathrm{mol\cdot L^{-1}}$ ($\log[\mathrm{Cl^-}] \lesssim 0{,}8$). On reporte cette abscisse sur le **document 3** et on lit le complexe majoritaire : c'est un **chlorocomplexe intermédiaire**, $\mathrm{B = [RhCl(H_2O)_5]^{2+}}$ ou $\mathrm{F = [RhCl_5(H_2O)]^{2-}}$ selon la position exacte de $C_{90}$.

Le complexe entièrement substitué $\mathrm{G = [RhCl_6]^{3-}}$ n'est **pas** la réponse : d'après le document 3, G ne devient majoritaire qu'aux très fortes concentrations ($\log[\mathrm{Cl^-}]$ bien au-delà de 1, soit $[\mathrm{Cl^-}]$ hors de la plage d'extraction du document 4).

(limite : documents 3 et 4 en images ; la lecture précise de $C_{90}$ départage B et F.)

### Q34
#### Solution
Commentaire des étapes du mode opératoire (document 4 ; les mots en gras de l'original ne sont pas conservés par l'extraction texte) :

- **Ébullition 45 min dans $\mathrm{AlCl_3}$/HNO₃ 2 mol·L⁻¹** : dissolution quantitative de Pt(IV) et Rh(III) sous forme de chlorocomplexes (forte concentration en $\mathrm{Cl^-}$ déplaçant les équilibres de complexation ; milieu acide nitrique évitant l'hydrolyse et la précipitation des hydroxydes) ;
- **Ajout de 5 mL d'eau** : dilution à 10 mL, qui fixe la concentration en chlorures et l'acidité de la phase aqueuse avant extraction (reproductibilité) ;
- **Extractions liquide-liquide** (50 mL de phase organique, agent d'extraction dans le toluène) : transfert sélectif des chlorocomplexes de Pt et Rh vers la phase organique ;
- **Neutralisation puis séchage** de la phase organique : élimination de l'acide et de l'eau avant la suite (évaporation, analyse).

## Problème 2 — Le rhodium · Partie II (Catalyse et cinétique)

### Q35
#### Solution
Sur le schéma 4, les **complexes** du rhodium sont M, N, P, Q, R, S (M = $\mathrm{RhH(CO)(PPh_3)_2}$, Rh(I), 16 e) ; **T, U, V, W désignent les espèces (petites molécules) qui entrent ou sortent du cycle** sur les flèches :

- **T** = l'**alcène** (ici le propène $\mathrm{CH_2{=}CHCH_3}$), qui se coordine à M (M → N) ;
- **U** = le **monoxyde de carbone** $\mathrm{CO}$, qui se coordine au complexe alkyle (P → Q) ;
- **V** = le **dihydrogène** $\mathrm{H_2}$, qui s'additionne (addition oxydante) sur le complexe acyle (R → S) ;
- **W** = le **butanal** $\mathrm{CH_3CH_2CH_2CHO}$ (l'aldéhyde produit), libéré par élimination réductrice (S → M).

Équation-bilan (propène, produit principal = butanal) :

$$\boxed{\mathrm{CH_2{=}CHCH_3 + CO + H_2 \rightarrow CH_3CH_2CH_2CHO}}$$

### Q36
#### Solution
Les étapes faisant varier le nombre d'oxydation de Rh sont l'**addition oxydante de $\mathrm{H_2}$** (R → S : Rh(I) → Rh(III), $\Delta\mathrm{NO} = +2$) et l'**élimination réductrice** du butanal (S → M : Rh(III) → Rh(I), $\Delta\mathrm{NO} = -2$). Noms des étapes demandées :

- **Q → R** : **insertion migratoire du CO** dans la liaison Rh–alkyle (formation du complexe acyle) ;
- **R → S** : **addition oxydante** du dihydrogène $\mathrm{H_2}$ ;
- **S → M** : **élimination réductrice** du butanal (régénérant le catalyseur M).

### Q37
#### Solution
L'isomère de chaîne formé en faible quantité est l'**isobutanal (2-méthylpropanal)** :

$$\boxed{\mathrm{(CH_3)_2CHCHO}}$$

formé lorsque l'insertion du propène se fait dans l'autre orientation (complexe alkyle secondaire, insertion dite 2,1). On qualifie la réaction de **régiosélective** (formation majoritaire de l'aldéhyde linéaire). En RMN ¹H, les deux produits se distinguent nettement : le butanal a un proton aldéhydique en **triplet** (couplé au $\mathrm{CH_2}$ α) vers 9,8 ppm, tandis que l'isobutanal a un proton aldéhydique en **doublet** (couplé au seul CH, $^{3}J \approx 1$ Hz) vers 9,6 ppm, accompagné d'un signal de **6 H en doublet** (les deux $\mathrm{CH_3}$ équivalents) vers 1,1 ppm et d'un septuplet du CH.

### Q38
#### Solution
Dans l'hydroformylation, **tous les atomes des réactifs** (alcène, CO, H₂) se retrouvent dans le produit aldéhyde : il n'y a aucun sous-produit, donc une **économie d'atomes de 100 %** (efficacité atomique $E_a = 1$). C'est l'un des principes de la chimie verte (avec la catalyse par le complexe de Rh), d'où la place privilégiée de cette réaction.

## Problème 2 — Le rhodium · Partie III (Alliages Pt-Rh et procédé Ostwald)

### Q39
#### Solution
Pt et Rh cristallisent en **cubique faces centrées (CFC)** : maille cubique avec un atome à chaque sommet et au centre de chaque face ($a_{\mathrm{Pt}} = 392$ pm, $a_{\mathrm{Rh}} = 380$ pm). Dans une maille CFC, le rayon métallique vaut $r = a\sqrt{2}/4$ :

$$r_{\mathrm{Pt}} = \frac{392\times\sqrt{2}}{4} \approx 139\ \mathrm{pm}$$

$$r_{\mathrm{Rh}} = \frac{380\times\sqrt{2}}{4} \approx 134\ \mathrm{pm}$$

Un alliage d'insertion exige des atomes très petits venant occuper les sites interstitiels : dans une maille CFC, le rayon du site octaédrique vaut $r_{\text{trou}} = (\sqrt{2}-1)r \approx 0{,}414\,r \approx 57$ pm, très inférieur au rayon de Rh (134 pm) : **un alliage d'insertion est impossible**. En revanche, les deux métaux ont la **même structure CFC** et des rayons voisins ($\Delta r/r \approx 3\,\% < 15\,\%$, règle de Hume-Rothery) : l'hypothèse d'un **alliage de substitution** est pleinement vraisemblable.

### Q40
#### Solution
Le diagramme binaire Pt–Rh (document 5, image) ne présente pas de palier eutectique : il comporte un **fuseau** limité par deux courbes entre les températures de fusion des deux métaux (données usuelles : $T_f(\mathrm{Pt}) \approx 1770\ \degree\mathrm{C}$, $T_f(\mathrm{Rh}) \approx 1965\ \degree\mathrm{C}$). Les deux éléments sont donc **totalement miscibles à l'état solide** (solution solide de substitution continue, notée α). Allure (à reproduire) : en ordonnée $T$, en abscisse $w_{\mathrm{Rh}}$ de 0 à 1 ; la courbe supérieure est le **liquidus**, la courbe inférieure le **solidus** ; domaines : au-dessus du liquidus, liquide L ; sous le solidus, solide α ; entre les deux, le **fuseau L + α**. Variance dans le fuseau central : $v = C - \varphi + 2 = 2 - 2 + 2 = 2$ ; à pression fixée (isobare, $P = 1$ bar), la **variance réduite** vaut :

$$\boxed{v' = 1}$$

### Q41
#### Solution
Pour l'alliage $\mathrm{Pt_{75}Rh_{25}}$ ($w_{\mathrm{Rh}} = 0{,}25$), refroidi de 2000 °C (où il est entièrement liquide, au-dessus du liquidus) jusqu'à l'ambiante (document 5, image ; températures des points remarquables à lire sur le diagramme) :

- à $T_L$ (liquidus atteint) : apparition du premier cristal de solution solide α, de composition $w_s > 0{,}25$ (le solide s'enrichit en Rh, composant le plus hautement fondant) ; le système est dans le fuseau L + α ;
- entre $T_L$ et $T_S$ : la solidification continue, la composition du liquide suit le liquidus (diminue en $w_{\mathrm{Rh}}$) et celle du solide suit le solidus ; les fractions massiques se calculent par la règle des moments (levier) ;
- à $T_S$ (solidus atteint pour $w = 0{,}25$) : disparition de la dernière goutte de liquide, de composition $w_l < 0{,}25$ ; il ne reste que le solide homogène α à $w_{\mathrm{Rh}} = 0{,}25$.

**Courbe d'analyse thermique** (T en fonction du temps, refroidissement à vitesse constante) : décroissante ; **rupture de pente à $T_L$** (début de solidification : la chaleur latente de fusion libérée ralentit le refroidissement) ; pente atténuée dans le fuseau ; **seconde rupture de pente à $T_S$** (fin de la solidification : on repasse à une seule phase condensée, qui se refroidit plus vite). (Valeurs numériques de $T_L$ et $T_S$ : lecture sur le document 5, image.)

### Q42
#### Solution
Combustion : $4\,\mathrm{NH_3(g)} + 5\,\mathrm{O_2(g)} \rightarrow 4\,\mathrm{NO(g)} + 6\,\mathrm{H_2O(g)}$, avec $\Delta\nu_{\text{gaz}} = (4+6)-(4+5) = +1$. L'affinité chimique $A = -\Delta_r G$ ; le quotient réactionnel varie comme $Q \propto P^{\Delta\nu} = P^{+1}$ : **abaisser la pression déplace l'équilibre vers les produits** (plus de moles de gaz) et augmente l'affinité. Travailler à basse pression ($P = 1{,}0$ bar, pression atmosphérique, sans compression coûteuse) est donc favorable au rendement en NO. **Échauffement** : la réaction est fortement exothermique,

$$\Delta_r H^\circ = 4\times 90{,}2 + 6\times(-241{,}8) - 4\times(-45{,}9) = -906{,}4\ \mathrm{kJ\cdot mol^{-1}}$$

(soit environ $-227\ \mathrm{kJ}$ par mole de $\mathrm{NH_3}$) : le dégagement de chaleur provoque l'échauffement observé, d'où une **durée de contact très faible (~1 ms)** pour rester au voisinage de la température optimale du catalyseur (650 °C) — un échauffement excessif déplacerait l'équilibre en arrière (réaction exothermique) et dégraderait le catalyseur.

### Q43
#### Solution
Oxydation : $2\,\mathrm{NO(g)} + \mathrm{O_2(g)} \rightarrow 2\,\mathrm{NO_2(g)}$, avec $\Delta\nu_{\text{gaz}} = -1$ et

$$\Delta_r H^\circ = 2\times 33{,}2 - 2\times 90{,}2 = -114{,}0\ \mathrm{kJ\cdot mol^{-1}}$$

: réaction **exothermique**. D'après la loi de van't Hoff, $\dfrac{d\ln K}{dT} = \dfrac{\Delta_r H^\circ}{RT^2} < 0$ : la constante d'équilibre **augmente quand la température diminue**. À 100 °C, $K$ est donc très grande et l'affinité $A = RT\ln(K/Q)$ très positive : l'oxydation de NO en NO₂ est **quasi quantitative** à basse température, ce qui justifie l'abaissement à 100 °C dans le réacteur ③.

### Q44
#### Solution
Pour un gaz parfait : $p = CRT$, soit $C = \dfrac{p}{RT}$. **Expérience 1** : $p(\mathrm{O_2})_0 = 1{,}24\times10^4$ Pa $\gg p(\mathrm{NO})_0 = 24{,}8$ Pa (rapport ≈ 500) : la concentration en $\mathrm{O_2}$ varie très peu au cours du temps (consommation négligeable devant la quantité initiale) ; la loi $v = k[\mathrm{NO}]^p[\mathrm{O_2}]^q$ se réduit à $v \approx k_{\text{app}}[\mathrm{NO}]^p$ avec $k_{\text{app}} = k[\mathrm{O_2}]^q$ : le suivi de $p(\mathrm{NO})(t)$ permet de déterminer l'**ordre partiel $p$ par rapport à NO**. **Expérience 2** : $p(\mathrm{NO})_0 \gg p(\mathrm{O_2})_0$ : $[\mathrm{NO}]$ quasi constant, $v \approx k'_{\text{app}}[\mathrm{O_2}]^q$, et le suivi de $p(\mathrm{O_2})(t)$ donne l'**ordre partiel $q$ par rapport à $\mathrm{O_2}$**.

### Q45
#### Solution
En expérience 1 ($[\mathrm{O_2}]$ quasi constant), on teste l'ordre 1 en NO : $\ln(p/p_0)$ en fonction de $t$ n'est pas linéaire (pentes de $4{,}1\times10^{-2}$ à $2{,}8\times10^{-2}$ min⁻¹ décroissantes). On teste l'ordre 2 : pour $v \propto [\mathrm{NO}]^2$, $\dfrac{1}{p}$ doit être affine en $t$. Valeurs de $1/p$ ($\mathrm{Pa^{-1}}$) : 0,04032 (t=0) ; 0,04202 (1) ; 0,04386 (2) ; 0,04739 (4) ; 0,05435 (8) ; 0,06211 (12) ; 0,07634 (20) ; 0,09346 (30). Les pentes successives, $\approx 1{,}7\times10^{-3}$ à $1{,}9\times10^{-3}\ \mathrm{Pa^{-1}\cdot min^{-1}}$, sont constantes aux incertitudes près : $1/p$ est affine en $t$, donc

$$\boxed{p = 2}$$

### Q46
#### Solution
Mécanisme proposé : équilibre rapide $2\,\mathrm{NO} \rightleftharpoons \mathrm{N_2O_2}$ ($K = k_1/k_{-1}$), puis étape lente $\mathrm{N_2O_2 + O_2 \xrightarrow{k_2} 2\,NO_2}$. Approximation de l'état quasi stationnaire (ou de l'équilibre rapide) : $[\mathrm{N_2O_2}] = K[\mathrm{NO}]^2$. La vitesse de l'étape lente donne :

$$v = k_2[\mathrm{N_2O_2}][\mathrm{O_2}] = k_2 K\,[\mathrm{NO}]^2[\mathrm{O_2}]$$

soit $v = k[\mathrm{NO}]^2[\mathrm{O_2}]$, en accord avec la loi déterminée (Q45 : $p = 2$, $q = 1$ admis) : **le mécanisme est compatible avec la loi de vitesse**.

### Q47
#### Solution
Bilan de matière en NO en régime permanent dans le réacteur ③ (volume $V$, débit volumique $D$, isotherme) : entrée − sortie = consommation par la réaction. Avec $C = p/(RT)$ et la stœchiométrie (2 NO consommés par réaction) :

$$D\,C_e - D\,C_s = 2\,v_1 V$$

$$\frac{D\,(P(\mathrm{NO})_{\text{entrée}} - P(\mathrm{NO})_{\text{sortie}})}{RT} = 2\,v_1 V$$

$$\boxed{v_1 = \frac{D\,(P(\mathrm{NO})_{\text{entrée}} - P(\mathrm{NO})_{\text{sortie}})}{2RTV}}$$

### Q48
#### Solution
$P(\mathrm{NO})_{\text{sortie}} = P(\mathrm{NO})_{\text{entrée}}/2$, $P_e = 1{,}0$ bar $= 1{,}0\times10^5$ Pa, $D = 50\ \mathrm{L\cdot min^{-1}} = 8{,}33\times10^{-4}\ \mathrm{m^3\cdot s^{-1}}$, $V = 100\ \mathrm{L} = 0{,}100\ \mathrm{m^3}$, $T = 373$ K :

$$v_1 = \frac{8{,}33\times10^{-4} \times (1{,}0\times10^5 - 5{,}0\times10^4)}{2\times 8{,}31 \times 373 \times 0{,}100}$$

$$\boxed{v_1 \approx 6{,}7\times10^{-2}\ \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

soit $6{,}7\times10^{-5}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$.

## Bilan

- **Problème 1 (chimie organique)** : nomenclature et fonctions (cétone, alcool, hémiacétal) ; mécanismes d'acétalisation/acétylation (addition-élimination, catalyse acide) ; spectroscopies (RMN : déplacement chimique et multiplicité dt ; IR : bandes C=O ester/cétone) ; énolate de LDA et aldol ; réduction par $\mathrm{NaBH_4}$ (création d'un carbinol, diastéréoisomères) ; coupure oxydante d'un diol-1,2 (acide périodique) ; réaction de Horner–Wadsworth–Emmons (Arbuzov puis HWE, sélectivité E, phosphate hydrosoluble) ; hydrogénation catalytique ($\mathrm{H_2/PtO_2}$) ; transestérification et lactonisation (chaises, équatorial) ; réactifs de Grignard (précautions anhydres) ; dithioacétals (protection, umpolung de Corey–Seebach, alkylation puis déprotection par Hg²⁺) ; époxydes (formation par Williamson intramoléculaire, ouverture régiosélective au carbone le moins encombré) ; protection en acétal mixte par l'éther vinylique (carbocation oxonium stabilisé par mésomérie, contrôle cinétique).
- **Problème 2 (chimie générale et cinétique)** : configurations électroniques (anomalies de la période 5, stabilité $t_{2g}^6$ de Rh(III)) ; complexes octaédriques et stéréoisomérie cis/trans ; équilibres de complexation successifs (formules $[\mathrm{RhCl_p(H_2O)_q}]^{x+}$, $p+q=6$) ; maille CFC, rayons métalliques, règles de Hume-Rothery (substitution, pas insertion) ; diagramme binaire à fuseau, variance réduite $v' = 1$ dans le fuseau isobare, courbe d'analyse thermique à deux ruptures de pente ; affinité chimique et loi de van't Hoff (réactions exothermiques favorisées à basse température ; $\Delta\nu_{\text{gaz}} = +1$ pour la combustion de NH₃, d'où la basse pression) ; loi de vitesse $v = k[\mathrm{NO}]^2[\mathrm{O_2}]$ (test de l'ordre 2 par l'affinité de $1/p$, AEQ du mécanisme avec $\mathrm{N_2O_2}$) ; bilan en réacteur agité $v_1 = D\Delta P/(2RTV) \approx 6{,}7\times10^{-2}\ \mathrm{mol\cdot m^{-3}\cdot s^{-1}}$.
- **Limites** : questions appuyées sur des images non OCRisées (schémas 1–4, figure 1, graphiques des documents 3 et 4, diagramme du document 5) → méthodes données, réponses déduites du texte, lectures graphiques non restituées (revue détaillée).
