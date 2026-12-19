# CCINP PC — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bdd6d2cbfab045dd127709f6434ef536ff862067#diff-98aa4424b2ec47acb5d7c6b906e094f2a20c5b2c94f5f4eb11e8d25fec0f72db) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2019 (jeudi 2 mai, 14 h – 18 h, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, chacun en trois parties, soit **48 questions**, et se termine par une page de données (tables RMN ¹H et IR, numéros atomiques des platinoïdes, données cristallographiques de Rh et Pt, enthalpies standard de formation, $R = 8{,}31\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$).

**Découpage et notions mobilisées** :

- **Problème 1 — La serricornine** (Q1–Q25), phéromone du scarabée du tabac : partie I, étude de la molécule (nomenclature IUPAC, équilibre céto-alcool/forme cyclique hémiacétalique, descripteur stéréochimique CIP, mécanismes en catalyse acide, acétylation, RMN ¹H et IR) ; partie II, synthèse de Pilli et Murta (1988) à partir de la 2-méthyl-2-triméthylsilyloxypentan-3-one (énolate de LDA, aldolisation, réduction $\mathrm{NaBH_4}$, coupure de diol-1,2, réaction de Horner–Wadsworth–Emmons du document 1, hydrogénation, transestérification, lactonisation) ; partie III, synthèse de Mori (1982) à partir de la cellulose (dithioacétals et umpolung de Corey–Seebach du document 2, tosylation, époxyde, organomagnésien, protection en acétal mixte par l'éther vinylique).
- **Problème 2 — Le rhodium** (Q26–Q48) : partie I, extraction (configuration électronique, règle de Klechkowski et ses exceptions, stabilité de Rh(III), stéréoisomérie des complexes octaédriques, équilibres de complexation successifs, extraction liquide-liquide) ; partie II, catalyse et cinétique (cycle catalytique de l'hydroformylation, économie atomique, loi de vitesse $v = k[\mathrm{NO}]^p[\mathrm{O_2}]^q$, ordre partiel, AEQ, bilan en réacteur agité) ; partie III, alliages et industrie (maille CFC, rayon métallique, règles de Hume-Rothery, diagramme binaire à fuseau et variance, courbe d'analyse thermique, affinité chimique, van't Hoff, bilan thermique du four Ostwald).

**Difficulté et gestion du temps** : 4 h pour 48 questions, deux problèmes indépendants — on peut les traiter dans l'ordre (ou commencer par celui où l'on est le plus à l'aise). Questions rapides à ne pas manquer : Q1–Q3, Q6–Q7 (spectroscopies), Q12 (document 1 en texte), Q14, Q17, Q26–Q31, Q38, Q42–Q44, Q47–Q48 (calculs guidés). Les mécanismes (Q4, Q5, Q9, Q10, Q12, Q19, Q21) demandent du soin mais suivent des schémas classiques.

**Limite de la source** : extraction texte sans OCR ; les schémas réactionnels (schémas 1 à 4), la figure 1, les graphiques des documents 3 et 4 et le diagramme binaire du document 5 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Problème 1 — La serricornine · Partie I (Autour de la serricornine)

**Rappel de cours** : une hydroxycétone dont le OH est en position β, γ, δ… du carbonyle peut former un hémiacétal cyclique (lactol) par attaque intramoléculaire ; les hémiacétals sont en équilibre avec la forme ouverte en présence de traces d'acide. En nomenclature, la chaîne la plus longue portant la fonction prioritaire (cétone) est numérotée pour donner l'indice le plus faible au carbonyle. En RMN ¹H, un proton sur carbone lié à O apparaît entre 3,5 et 7 ppm selon le groupe, et sa multiplicité se lit par le nombre de voisins non équivalents (n voisins → n+1 pics).

### Q1
> [!INDICATION]
> La serricornine est une molécule nommée : chercher sa structure (hydroxycétone) et appliquer les règles de nomenclature IUPAC (chaîne la plus longue, fonction cétone prioritaire).

> [!INDICATION]
> Compter les atomes de la chaîne principale et repérer les positions du carbonyle, des méthyles et de l'hydroxyle.

#### Solution
La forme linéaire de la serricornine est la 7-hydroxycétone :

$$\mathrm{CH_3CH_2COCH(CH_3)CH_2CH(CH_3)CH(OH)CH_2CH_3}$$

La chaîne la plus longue compte 9 carbones, le carbonyle est en position 3 (indice minimal), les méthyles en 4 et 6, l'hydroxyle en 7 :

$$\boxed{\text{7-hydroxy-4,6-diméthylnonan-3-one}}$$

### Q2
> [!INDICATION]
> Quelles fonctions reconnaissez-vous sur la forme linéaire ? Et sur la forme cyclique, quel carbone porte à la fois OH et un groupe OR ?

#### Solution
- **Forme linéaire** : $\mathrm{C{=}O}$ en C3 (fonction **cétone**) et $\mathrm{OH}$ en C7 (fonction **alcool secondaire**).
- **Forme cyclique** : le OH de C7 a attaqué C3 → **hémiacétal cyclique (lactol)**, cycle oxane à 6 sommets (O–C7–C6–C5–C4–C3), le carbone hémiacétalique C3 portant $\mathrm{OH}$ et éthyle.

> [!METHODE]
> Forme cyclique d'une hydroxycétone = compter les atomes du cycle (chaîne du carbonyle au carbone porteur de OH, plus l'oxygène) : ici 5 carbones + O = cycle à 6 sommets (oxane).

### Q3
> [!INDICATION]
> Appliquer les règles CIP au carbone marqué : classer les quatre substituants par numéro atomique décroissant.

> [!INDICATION]
> Comparer les deux chaînes carbonées : celle qui est liée à (C, C, H) passe avant celle liée à (C, H, H). La serricornine naturelle a pour configuration absolue (4S,6S,7S).

#### Solution
Au carbone marqué (carbinol C7, schéma 1), les priorités CIP sont : $\mathrm{OH}$ (1) > chaîne C6 (2, C lié à C, C, H) > chaîne C8 éthyle (3, C lié à C, H, H) > $\mathrm{H}$ (4). Avec la représentation de la serricornine naturelle $(4S,6S,7S)$ :

$$\boxed{\text{descripteur } S}$$

### Q4
> [!INDICATION]
> En présence de traces d'acide, quelle fonction est protonée en premier ? Quel nucléophile intramoléculaire attaque ensuite le carbonyle activé ?

> [!INDICATION]
> Mécanisme en trois étapes : protonation, attaque nucléophile intramoléculaire de l'OH, déprotonation (l'acide est régénéré).

#### Solution
1. Protonation de l'oxygène du carbonyle : $\mathrm{R_2C{=}O + H^+ \rightarrow R_2C{=}OH^+}$, qui rend le carbone carbonyle plus électrophile.
2. Attaque nucléophile intramoléculaire de l'oxygène de l'alcool (C7) sur C3 → intermédiaire tétraédrique cyclique (oxonium).
3. Déprotonation → hémiacétal cyclique + régénération de $\mathrm{H^+}$ (catalyseur).

### Q5
> [!INDICATION]
> L'acétylation d'un alcool par un anhydride d'acide est une addition-élimination : quel atome attaque quel carbonyle, et quel groupe part ?

> [!INDICATION]
> Quel acide est formé ? Pourquoi la triéthylamine est-elle ajoutée (rôle de base, milieu non acide) ?

#### Solution
Mécanisme sur l'anhydride acétique $\mathrm{(CH_3CO)_2O}$ :

1. Attaque nucléophile de l'oxygène de l'alcool (C7) sur un carbone carbonyle de $\mathrm{Ac_2O}$ → intermédiaire tétraédrique.
2. Rupture de la liaison C–O centrale : départ de $\mathrm{CH_3CO_2^-}$, formation de l'ester $\mathrm{C7{-}O{-}COCH_3}$.
3. Déprotonation par $\mathrm{Et_3N}$.

Produit : **7-acétoxy-4,6-diméthylnonan-3-one**. **Rôle de $\mathrm{Et_3N}$** : base — elle neutralise l'acide acétique formé (déplacement de l'équilibre) et évite un milieu acide, qui catalyserait l'ouverture du cycle (retour à la forme linéaire).

> [!PIEGE]
> Ne pas oublier que la forme acétylée bloque l'équilibre céto-hémiacétalique : c'est le but de l'acétylation (analyse facilitée).

### Q6
> [!INDICATION]
> Quel proton de la molécule acétylée résonne vers 4,6–7,0 ppm (table de l'énoncé) ? Compter ses voisins non équivalents.

> [!INDICATION]
> Un proton couplé à 2 H équivalents (un seul $^{3}J$) et à 1 H (un autre $^{3}J$) donne un doublet de triplet (dt).

#### Solution
Le signal $\delta = 4{,}64$ ppm (dt, $^{3}J = 7{,}9$ Hz et $4{,}9$ Hz, 1 H) est le **proton du carbone C7 lié à l'oxygène de l'ester** ($\mathrm{CH{-}OAc}$) : gamme 4,6–7,0 ppm de la table. Il est couplé aux 2 H du méthylène C8 ($^{3}J = 7{,}9$ Hz → triplet) et au 1 H du méthine C6 ($^{3}J = 4{,}9$ Hz → doublet) : d'où le **doublet de triplet**, 1 H.

### Q7
> [!INDICATION]
> La serricornine acétylée possède deux carbonyles : lesquels, et dans quelles gammes de la table IR tombent 1735 et 1715 cm⁻¹ ?

#### Solution
- $1735\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{=}O})$ de l'**ester saturé** (acétate, gamme $1730$–$1750\ \mathrm{cm^{-1}}$) ;
- $1715\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{=}O})$ de la **cétone saturée** en C3 (gamme $1705$–$1725\ \mathrm{cm^{-1}}$).

#### Compléments de cours — Partie I (structure, spectroscopies)

**Hémiacétals cycliques.** Une hydroxycétone s'équilibre avec son hémiacétal cyclique en catalyse acide (mécanisme : protonation du carbonyle, attaque intramoléculaire du OH, déprotonation). L'acétylation de l'OH bloque cet équilibre. La taille du cycle se compte : chaîne du C=O au C–OH + l'oxygène (ici oxane à 6 sommets).

**Nomenclature et stéréochimie.** Chaîne la plus longue portant la fonction prioritaire, indice minimal pour celle-ci ; règles CIP : priorité au numéro atomique le plus élevé, comparaison atome par atome le long des chaînes ; descripteur R/S lu avec le plus petit substituant à l'arrière.

**RMN ¹H.** Déplacement chimique : environnement chimique (proton sur C lié à O : ~3,5–7 ppm selon le groupe). Multiplicité : n voisins non équivalents → n+1 raies ; couplage $^{3}J$ entre protons portés par des carbones voisins (4–8 Hz pour H–C–C–H saturé). Un proton couplé à 2 H (un $^{3}J$) et 1 H (un autre $^{3}J$) donne un doublet de triplet.

**IR.** Bandes intenses de $\nu(\mathrm{C{=}O})$ : ester saturé ~1735–1750, cétone saturée ~1705–1725, aldéhyde saturé ~1720–1740 cm⁻¹ ; la conjugaison abaisse la fréquence.

## Problème 1 — La serricornine · Partie II (Synthèse de Pilli et Murta, 1988)

**Rappel de cours** : la LDA est une base forte, encombrée et non nucléophile, qui forme l'énolate cinétique d'une cétone (proton α arraché). Un énolate réagit avec un composé carbonylé par **aldolisation** (attaque du C énolique sur C=O, puis protonation) → β-hydroxycétone. Une cétone est réduite en alcool par $\mathrm{NaBH_4}$ (addition d'hydrure) ; un **diol-1,2** est coupé par l'acide périodique $\mathrm{HIO_4}$ (ou $\mathrm{Pb(OAc)_4}$) en deux composés carbonylés. Une double liaison C=C est réduite par hydrogénation catalytique ($\mathrm{H_2}$, $\mathrm{PtO_2}$). Le document 1 décrit la réaction de Horner–Wadsworth–Emmons : phosphonate (obtenu par Michaelis–Arbuzov à partir du phosphite et d'un dérivé bromé) + base → carbanion stabilisé, qui avec un aldéhyde donne un ester α,β-insaturé majoritairement (E), avec libération d'un phosphate hydrosoluble.

Le substrat de départ, nommé dans l'énoncé, est la cétone α-silyloxée $\mathrm{(CH_3)_2C(OSi(CH_3)_3)COCH_2CH_3}$ (schéma 2, image non OCRisée : les structures des intermédiaires se lisent sur le schéma ; mécanismes et conclusions forcées par l'énoncé donnés ci-dessous).

### Q8
> [!INDICATION]
> Quels protons α de la cétone de départ sont acides ? Lequel la LDA arrache-t-elle (un seul côté porte des H) ?

> [!INDICATION]
> Écrire l'énolate formé (forme O⁻Li⁺ et forme carbanion résonante) et le sous-produit (diisopropylamine).

#### Solution
Le seul carbone α porteur d'hydrogène est le $\mathrm{CH_2}$ du groupe éthyle (l'autre carbone α, $\mathrm{C(CH_3)_2(OTMS)}$, est quaternaire). [2] est l'**énolate lithié** :

$$\mathrm{CH_3CH{=}C(O^-Li^+)C(CH_3)_2OSi(CH_3)_3}$$

avec la forme carbanion résonante $\mathrm{CH_3CH^-{-}C({=}O)C(CH_3)_2OSiMe_3}$ ; la LDA est consommée en diisopropylamine.

> [!METHODE]
> Devant une cétone + LDA, chercher d'abord les protons α disponibles de chaque côté, puis écrire l'énolate (les deux formes résonantes).

### Q9
> [!INDICATION]
> Un énolate + un composé carbonylé = quelle réaction ? Quel atome attaque quel atome ?

> [!INDICATION]
> Le produit est une β-hydroxycétone : après l'attaque, protonation de l'alkolate (au workup).

#### Solution
[2] réagit par **aldolisation** sur le composé carbonylé figuré au schéma 2 : le carbone énolique de [2] attaque le carbone carbonyle, formant un alcoolate, protoné au workup → **β-hydroxycétone 3** (l'OH apporté est en β du carbonyle de la cétone). Mécanisme : addition nucléophile sur $\mathrm{C{=}O}$ puis protonation.

### Q10
> [!INDICATION]
> Quel réactif transforme 4 en 5 (schéma 2) ? $\mathrm{NaBH_4}$ : quelle fonction réduit-il, et en quoi ?

> [!INDICATION]
> La réduction du carbonyle crée un nouveau carbone asymétrique : combien de stéréoisomères obtient-on, et quelle relation les lie (épimères) ?

#### Solution
Le composé **5** est obtenu à partir de **4** par **réduction de la cétone** par le tétrahydruroborate de sodium $\mathrm{NaBH_4}$ (schéma 2). Mécanisme : **addition nucléophile d'un ion hydrure** $\mathrm{H^-}$ sur le carbone du carbonyle, puis protonation de l'alcoolate (EtOH) → **alcool secondaire**. La réduction crée un **nouveau carbone asymétrique** (le carbinol), les autres centres étant fixés dans 4 : on obtient **2 stéréoisomères**, **épimères** en ce carbone, donc **diastéréoisomères** (la réduction n'est pas stéréosélective). (Structure exacte de 5 : schéma 2, image.)

> [!PIEGE]
> Ne pas confondre diastéréoisomères (ici épimères : une seule configuration diffère) et énantiomères (toutes les configurations sont inversées).

### Q11
> [!INDICATION]
> Après la réduction (Q10), 5 porte deux $\mathrm{OH}$ sur des carbones voisins : quel type de motif est-ce ? Quelle réaction coupe un tel motif ?

> [!INDICATION]
> La coupure oxydante d'un diol-1,2 (acide périodique) donne deux composés carbonylés : lequel, en $\mathrm{C_3H_6O}$, accompagne l'aldéhyde 7 ?

#### Solution
Le composé **5** est un **diol-1,2** (α-glycol) : la réduction de Q10 a formé un alcool secondaire **voisin** de l'alcool tertiaire $\mathrm{{-}C(CH_3)_2OH}$ (motif $\mathrm{{-}CH(OH){-}C(CH_3)_2OH}$). Le réactif **6** est l'**acide périodique** $\mathrm{HIO_4}$ (ou $\mathrm{Pb(OAc)_4}$), qui réalise la **coupure oxydante du diol-1,2** : la liaison C–C entre les deux carbinols est rompue → **aldéhyde 7** + cétone. Le sous-produit $\mathrm{C_3H_6O}$ est la **propanone** :

$$\boxed{\mathrm{(CH_3)_2C{=}O}}$$

(la coupure de $\mathrm{{-}CH(OH){-}C(CH_3)_2OH}$ libère l'acétone ; cohérent avec le schéma 2).

### Q12
> [!INDICATION]
> Document 1 : la HWE utilise un phosphonate stabilisé par un groupe électro-attracteur (CO₂R). Lequel proposez-vous pour obtenir un ester α,β-insaturé ?

> [!INDICATION]
> Comment préparer ce phosphonate en deux étapes à partir d'un phosphite et d'un dérivé bromé (réaction de Michaelis–Arbuzov, sous-produit volatil) ?

> [!INDICATION]
> Mécanismes : Arbuzov (SN2 du phosphite sur C–Br, puis déalkylation par Br⁻) ; HWE (carbanion sur C=O, oxaphosphetane, cycloréversion). Pourquoi sélectivité (E) et purification facile ?

#### Solution
L'ester α,β-insaturé **9** porte un **méthyle en α** du $\mathrm{CO_2Et}$ (schéma 2, motif $\mathrm{{-}CH{=}C(CH_3){-}CO_2Et}$) : le réactif 8 est donc le **2-(diéthoxyphosphoryl)propanoate d'éthyle** :

$$\boxed{\mathrm{(EtO)_2P(O)CH(CH_3)CO_2Et}}$$

**Séquence en deux étapes** : (1) Michaelis–Arbuzov $\mathrm{P(OEt)_3 + BrCH(CH_3)CO_2Et \xrightarrow{\Delta} (EtO)_2P(O)CH(CH_3)CO_2Et + EtBr}$ (2-bromopropanoate d'éthyle) ; (2) HWE : déprotonation par une base (Et₃N, MeONa, NaH…) puis réaction avec l'aldéhyde 7 → **ester α,β-insaturé 9 (E)**, avec libération de phosphate $(\mathrm{EtO})_2\mathrm{P(O)O^-}$, hydrosoluble (séparation facile). La sélectivité (E) élevée vient de la géométrie de l'oxaphosphetane (stérique).

> [!METHODE]
> HWE = alternative à Wittig quand on veut la sélectivité (E) et un sous-produit hydrosoluble : phosphonate + base + aldéhyde.

### Q13
> [!INDICATION]
> Que fait $\mathrm{H_2}$ sur un catalyseur $\mathrm{PtO_2}$ (schéma 2, 9 → 10) à l'ester α,β-insaturé 9 ? Le groupe acétoxy, lui, est conservé.

#### Solution
Le composé **10** est obtenu par **hydrogénation catalytique** de l'ester α,β-insaturé 9 ($\mathrm{H_2}$, $\mathrm{PtO_2}$ cat. — catalyseur d'Adams ; schéma 2) : la double liaison $\mathrm{C{=}C}$ est réduite, le groupe acétoxy déjà présent (depuis 4) étant conservé. On obtient l'**ester saturé** :

$$\mathrm{CH_3CH_2{-}CH(OAc){-}CH(CH_3){-}CH_2{-}CH(CH_3){-}CO_2Et}$$

### Q14
> [!INDICATION]
> Comment prépare-t-on classiquement un alcoolate (méthanolate) en solution dans son alcool ?

#### Solution
Réaction du **sodium métallique** sur le méthanol anhydre :

$$\mathrm{2\,Na + 2\,CH_3OH \rightarrow 2\,CH_3ONa + H_2\uparrow}$$

(ajout progressif du Na, refroidissement, méthanol anhydre).

### Q15
> [!INDICATION]
> MeO⁻ sur un ester acétate = quelle réaction (addition-élimination sur le carbonyle) ? Quels produits ?

#### Solution
Transestérification de l'acétate de 10 par $\mathrm{MeO^-}$ : attaque de $\mathrm{MeO^-}$ sur le carbonyle de l'acétate, départ de l'alcoolate de 10, protonation → **hydroxy ester [11]** + libération d'**acétate de méthyle** :

$$\mathrm{10{-}OAc + MeO^- \rightarrow [11]{-}OH + MeCO_2Me}$$

### Q16
> [!INDICATION]
> La figure 1 montre deux conformations chaise d'une lactone : de quelle taille de cycle s'agit-il ? Comment passe-t-on de l'une à l'autre ?

> [!INDICATION]
> Quelle conformation chaise est la plus stable quand le cycle porte un substituant volumineux (penser aux interactions 1,3-diaxiales) ?

#### Solution
La lactone 12 est une **δ-lactone (cycle à 6 sommets)**, d'où l'existence de deux conformations **chaise** (obtenues par retournement du cycle). La plus stable est celle où le(s) substituant(s) volumineux est (sont) en position **équatoriale**, ce qui minimise les interactions 1,3-diaxiales avec les H axiaux. (Figure 1 en image : méthode donnée, lecture de la position des substituants sur le schéma.)

### Q17
> [!INDICATION]
> Un réactif de Grignard s'obtient par insertion de Mg dans une liaison C–X, dans un éther anhydre. Quelles précautions (eau, air, exothermie) ?

#### Solution
$$\mathrm{EtBr + Mg^0 \xrightarrow{Et_2O\ (ou\ THF)\ anhydre} EtMgBr}$$

**Trois précautions** : (1) verrerie et solvant **rigoureusement anhydres** ($\mathrm{EtMgBr + H_2O \rightarrow C_2H_6 + Mg(OH)Br}$) ; (2) **atmosphère inerte** (N₂/Ar, tube à CaCl₂) contre O₂ et CO₂ ; (3) ajout **progressif** de EtBr et amorçage (chauffage doux, cristal d'I₂) pour maîtriser l'exothermie.

> [!METHODE]
> Grignard = magnésien : jamais d'eau, jamais d'air, ajout progressif du halogénure, solvant éther anhydre.

#### Compléments de cours — Partie II (synthèse organique)

**Énolates et aldolisation.** Base forte encombrée (LDA) → énolate cinétique. L'énolate attaque un aldéhyde/une cétone (aldolisation) → β-hydroxycétone. Réduction d'une cétone en alcool par $\mathrm{NaBH_4}$ (un nouveau carbinol asymétrique → diastéréoisomères). Coupure oxydante d'un **diol-1,2** par l'acide périodique $\mathrm{HIO_4}$ (ou $\mathrm{Pb(OAc)_4}$) en deux carbonylés. Réduction d'une C=C par hydrogénation catalytique ($\mathrm{H_2/PtO_2}$).

**Horner–Wadsworth–Emmons (document 1).** Phosphonate (Michaelis–Arbuzov : phosphite + R–X, sous-produit volatil) + base → carbanion stabilisé ; avec un carbonylé → alcène (E majoritaire) + phosphate hydrosoluble. Avantages sur Wittig : bases variées, séparation facile, sélectivité (E).

**Transestérification et lactonisation.** Un alcoolate (ici MeONa/MeOH, préparé par Na + MeOH) transestérifie un ester (ici l'acétate de 10 → alcool + AcOMe). Un hydroxy ester chauffé se cyclise en lactone ; les lactones à 6 sommets (δ-lactones) adoptent des conformations chaise, la plus stable ayant les gros substituants en équatorial.

**Réactifs de Grignard.** $\mathrm{R{-}X + Mg \rightarrow R{-}MgX}$ en éther anhydre, sous atmosphère inerte ; détruits par l'eau (d'où l'anhydrose stricte) ; formation exothermique (ajout progressif, amorçage).

## Problème 1 — La serricornine · Partie III (Synthèse de Mori et coll., 1982)

**Rappel de cours** (document 2, en texte) : les dithioacétals (motif 1,3-dithiane) protègent les aldéhydes/cétones (formation avec un dithiol en catalyse acide, élimination d'eau) ; ils sont clivés par les réactifs mercuriques (forte affinité Hg²⁺/S) ; le H en C2 du dithiane est acide (umpolung de Corey–Seebach : déprotonation par BuLi puis réaction avec un électrophile). Schéma 3 en image non OCRisée.

### Q18
> [!INDICATION]
> Compter les doublets et les liaisons autour de chaque soufre du 1,3-dithiane, puis appliquer VSEPR (géométrie des doublets, géométrie de la molécule).

> [!INDICATION]
> Pourquoi l'angle mesuré (99°) est-il inférieur à l'angle tétraédrique (répulsions des doublets non liants, orbitales 3p du soufre) ?

#### Solution
Chaque S est entouré de 2 liaisons C–S et 2 doublets non liants : VSEPR **AX₂E₂**, doublets en tétraèdre, molécule **coudée**, angle prévu ~109,5°. L'angle mesuré (99°) est plus faible : les doublets non liants repoussent davantage (lp–lp > lp–bp > bp–bp) et compriment l'angle C–S–C ; les orbitales 3p du S recouvrent imparfaitement celles du C.

### Q19
> [!INDICATION]
> Document 2 : quel dithiol donne un dithioacétal cyclique à 6 sommets (motif 1,3-dithiane) ? Quelles conditions (catalyse acide, élimination de l'eau) ?

> [!INDICATION]
> Mécanisme analogue à la formation des acétals : protonation du C=O, attaque du 1ᵉʳ thiol, perte d'eau, attaque du 2ᵉ thiol, déprotonation.

#### Solution
Le réactif 14 est le **1,3-propanedithiol** $\mathrm{HS{-}(CH_2)_3{-}SH}$, en présence d'acide catalytique (ex. $\mathrm{BF_3\cdot Et_2O}$ ou HCl) avec **élimination de l'eau** (Dean-Stark) pour déplacer l'équilibre. Mécanisme : protonation du carbonyle → attaque du 1ᵉʳ thiol → hémithioacétal → protonation de OH, perte d'eau → ion thionium → attaque du 2ᵉ thiol → déprotonation → **1,3-dithiane 15**.

### Q20
> [!INDICATION]
> Le composé 15 porte deux alcools (schéma 3) : une primaire et une secondaire. Avec un seul TsCl, lequel réagit (encombrement) ?

> [!INDICATION]
> À quoi servira le groupe OTs à l'étape suivante (Q21), et quel alcool doit rester libre pour cela ?

#### Solution
Le composé 15 porte **deux alcools voisins**, une **primaire** ($\mathrm{HOCH_2{-}}$) et une **secondaire** ($\mathrm{{-}CH(OH){-}}$). Avec **un seul équivalent** de TsCl (pyridine, 0 °C), seul l'**alcool primaire** (moins encombré, plus réactif) est tosylé : $\mathrm{R{-}CH_2OH + TsCl \xrightarrow{pyridine} R{-}CH_2OTs + HCl}$. C'est la **sélectivité** (l'alcool secondaire, plus encombré, reste libre ; un excès tosylerait les deux). Le produit **16** est le **tosylate primaire**. **Intérêt** : $\mathrm{OTs}$ est un excellent groupe partant ; l'alcoolate secondaire voisin pourra alors fermer l'**époxyde 18** (Q21).

### Q21
> [!INDICATION]
> Pour fermer un époxyde à partir d'un tosylate, quelle base faut-il (17) et quel mécanisme (SN2 intramoléculaire, attaque par l'arrière) ?

#### Solution
17 = **base forte** (NaOH, KOH, NaH). Mécanisme (Williamson intramoléculaire) : déprotonation de l'alcool résiduel de 16 → alcoolate, attaque par l'arrière du C portant $\mathrm{OTs}$ (SN2) → **époxyde 18** + $\mathrm{TsO^-}$.

> [!METHODE]
> Halogénure/tosylate + alcoolate voisin + base = époxyde (Williamson intramoléculaire, stéréospécifique).

### Q22
> [!INDICATION]
> Quels organométalliques ouvrent un époxyde ? Sur quel carbone attaque le nucléophile (régiosélectivité) ?

#### Solution
19 = **organomagnésien $\mathrm{RMgX}$** (ex. $\mathrm{EtMgBr}$, cf. Q17 ; un cuprate $\mathrm{R_2CuLi}$ convient aussi). L'ouverture de l'époxyde 18 a lieu par attaque SN2 sur le **carbone le moins encombré** (contrôle stérique) → **alcool 20**. C'est la régiosélectivité de l'ouverture des époxydes par les organométalliques.

### Q23
> [!INDICATION]
> Protonation de l'éther vinylique : sur quel carbone peut tomber H⁺ ? Écrire les deux carbocations et comparer leur stabilité (mésomérie de l'oxygène).

> [!INDICATION]
> Contrôle cinétique + état de transition tardif (postulat de Hammond) : lequel des deux carbocations conduit majoritairement au produit 23 ? Quel rôle joue 23 (protection) ?

#### Solution
Deux carbocations : $\mathrm{EtO{-}CH^+{-}CH_3}$ (protonation du $\mathrm{CH_2}$ terminal) et $\mathrm{EtO{-}CH_2{-}CH_2^+}$ (protonation du CH interne, primaire). Le plus stable est $\mathrm{EtO{-}CH^+{-}CH_3}$, stabilisé par mésomérie donneur de O (forme oxonium $\mathrm{EtO^+{=}CHCH_3}$). Avec un ET tardif ressemblant au carbocation (Hammond), le plus stable se forme le plus vite : **oui, la formation majoritaire de 23 était prévisible a priori**. Utilité : l'addition de l'alcool de 21 sur ce carbocation donne un **acétal mixte** (éther de **1-éthoxyéthyle**) = alcool **protégé** (stable en milieu basique, clivé en hydrolyse acide).

> [!PIEGE]
> Ne pas oublier le rôle de l'oxygène : un carbocation voisin d'un O est fortement stabilisé par mésomérie (+M), ce qui gouverne la régiosélectivité de protonation des éthers vinyliques.

### Q24
> [!INDICATION]
> Le dithiane est déjà dans 23. Document 2 (umpolung de Corey–Seebach) : que fait $n$BuLi sur le H en C2 du dithiane, puis l'iodoéthane sur le carbanion formé ?

#### Solution
Le 1,3-dithiane est **déjà présent** dans 23 (depuis 15) ; son **proton en C2 est acide** (umpolung de Corey–Seebach, document 2). Le passage 23 → 24 est une **alkylation** : le *n*-butyllithium déprotone le C2 du dithiane → **carbanion nucléophile**, qui réagit avec l'**iodoéthane** (SN2) en y fixant un groupe **éthyle**. Le composé **24** est donc le dérivé de 23 dont le C2 du dithiane porte désormais un **éthyle** (l'alcool restant protégé en acétal mixte) ; cet éthyle deviendra le groupe éthyle de la cétone de la serricornine après hydrolyse du dithiane (Q25).

### Q25
> [!INDICATION]
> Deux groupes protecteurs à ôter : le dithiane (document 2 : réactif mercurique) et l'acétal mixte (hydrolyse acide). Dans quel ordre, et quels réactifs ?

#### Solution
Deux étapes : (1) **déprotection du dithioacétal** par un réactif mercurique (Hg²⁺, ex. $\mathrm{Hg(ClO_4)_2}$, NCS/Ag⁺ — forte affinité Hg²⁺/S, document 2) → régénération de la **cétone** (portant l'éthyle introduit en Q24) ; (2) **hydrolyse acide** ($\mathrm{H_3O^+}$) de l'**acétal mixte** → régénération de l'alcool. On obtient la serricornine (équilibre forme linéaire/cyclique).

#### Compléments de cours — Partie III (protection de fonctions, umpolung)

**Dithioacétals (document 2).** Protection des carbonyles par les dithiols (catalyse acide, élimination d'eau) ; clivage par Hg²⁺ (affinité Hg–S). Le H en C2 du 1,3-dithiane est acide (pKa ~ 30) : déprotonation par BuLi (umpolung de Corey–Seebach) puis alkylation — le carbone carbonylé devient nucléophile.

**VSEPR au soufre.** S dans un thioéther/dithiane : AX₂E₂, molécule coudée, angle < 109,5° (répulsion des doublets non liants).

**Époxydes.** Formation : halohydrine/tosylate + base (Williamson intramoléculaire, SN2). Ouverture par organomagnésien/cuprate : attaque sur le carbone le moins encombré → alcool. **Protection en acétal mixte** : éther vinylique + H⁺ → carbocation stabilisé par O (oxonium) → acétal mixte (éther de 1-éthoxyéthyle), clivé par hydrolyse acide.

## Problème 2 — Le rhodium · Partie I (Extraction du rhodium)

**Rappel de cours** : période 5 = Z 37 à 54 ; groupe 9 = 9 électrons de valence. Configurations électronique : règle de Klechkowski et ses exceptions (Nb, Mo, Ru, Rh, Pd en période 5 ; la stabilité de configurations comme $d^8 s^1$ vient de la quasi-dégénérescence des niveaux 4d et 5s et de l'énergie d'échange). Pour un cation, on retire d'abord les électrons de plus grand n. Complexes octaédriques $\mathrm{MA_2B_4}$ : 2 stéréoisomères (cis/trans, diastéréoisomères). Règles de remplissage et stabilité de Rh(III) : $d^6$ bas spin octaédrique = $t_{2g}^6$ (règle des 18 électrons).

### Q26
> [!INDICATION]
> 5ᵉ ligne + 9 électrons de valence : en déduire Z. Puis écrire la configuration en remplissant 4d et 5s (attention aux exceptions de la période 5).

#### Solution
Période 5 (Z de 37 à 54), 9 électrons de valence (groupe 9) :

$$\boxed{Z(\mathrm{Rh}) = 45}$$

Configuration observée :

$$\boxed{[\mathrm{Kr}]\,4d^8\,5s^1}$$

(au lieu de $4d^7 5s^2$ prévue par Klechkowski : anomalie de la période 5, due à la stabilité particulière de $4d^8 5s^1$, les niveaux 4d et 5s étant quasi dégénérés).

### Q27
> [!INDICATION]
> Pour former Rh(III), quels électrons partent en premier (règle : les plus hauts en n) ? La configuration obtenue suit-elle Klechkowski ?

> [!INDICATION]
> D'où vient la stabilité particulière de Rh(III) (penser au champ des ligands octaédrique, $t_{2g}^6$, règle des 18 électrons) ?

#### Solution
Rh(III) : on retire 3 électrons en commençant par le 5s :

$$\mathrm{Rh^{3+}:\ [Kr]\,4d^6}$$

Cette configuration **ne suit pas** Klechkowski appliquée mécaniquement à 42 électrons ($[\mathrm{Kr}]\,5s^2\,4d^4$) : les règles de remplissage concernent les atomes neutres ; pour un cation, les électrons 5s partent d'abord. La **stabilité particulière de Rh(III)** vient du champ des ligands : en octaédrique, $d^6$ bas spin = $t_{2g}^6$ (règle des 18 électrons, stabilisation maximale), d'où des complexes Rh(III) très stables et inertes cinétiquement.

### Q28
> [!INDICATION]
> Parmi les platinoïdes (Ru, Rh, Pd, Os, Ir, Pt), lequel est dans la même colonne que Rh ? (penser à la contraction des lanthanides pour les rayons ioniques).

#### Solution
L'**iridium Ir** (Z = 77), sous Rh dans le groupe 9 : mêmes électrons de valence ; la contraction des lanthanides rend $r(\mathrm{Rh^{3+}})$ et $r(\mathrm{Ir^{3+}})$ quasi identiques → propriétés chimiques très semblables (complexes octaédriques stables à +III).

### Q29
> [!INDICATION]
> 6 ligands autour d'un centre métallique : quelle géométrie (VSEPR/camp cristallin) ? Quels angles ? Représentation de Cram de l'octaèdre.

#### Solution
$\mathrm{PtCl_6^{2-}}$ : géométrie **octaédrique**. Cram : 6 Cl aux sommets $\pm x, \pm y, \pm z$ (4 équatoriaux, 2 axiaux, traits pleins/pointillés). Angles Cl–Pt–Cl : **90°** (adjacents) et **180°** (opposés).

### Q30
> [!INDICATION]
> Complexe octaédrique de type MA₂B₄ : combien de dispositions des deux A (adjacents ou opposés) ?

#### Solution
$[\mathrm{RhCl_2(H_2O)_4}]^+$ (p = 2, q = 4) : **2 stéréoisomères**, **cis** (Cl adjacents, 90°) et **trans** (Cl opposés, 180°), qui sont des **diastéréoisomères** (isomères géométriques).

### Q31
> [!INDICATION]
> Formule générale $[\mathrm{RhCl_p(H_2O)_q}]^{x+}$ avec $p + q = 6$ et charge $x = 3 - p$ : classer A à G par p croissant (0 à 6) à mesure que $[\mathrm{Cl^-}]$ augmente.

#### Solution
$$\mathrm{A = [Rh(H_2O)_6]^{3+}}$$

$$\mathrm{B = [RhCl(H_2O)_5]^{2+}}$$

$$\mathrm{C = [RhCl_2(H_2O)_4]^+}$$

$$\mathrm{D = [RhCl_3(H_2O)_3]}$$

$$\mathrm{E = [RhCl_4(H_2O)_2]^-}$$

$$\mathrm{F = [RhCl_5(H_2O)]^{2-}}$$

$$\mathrm{G = [RhCl_6]^{3-}}$$

### Q32
> [!INDICATION]
> Écrire l'échange d'un ligand aqua par Cl⁻ (A → B) ; écrire la constante d'équilibre (eau en excès : activité 1).

> [!INDICATION]
> Méthode graphique : $K = \dfrac{[\mathrm{B}]/[\mathrm{A}]}{[\mathrm{Cl^-}]}$ ; au croisement des courbes A et B, $K \approx 1/[\mathrm{Cl^-}]$. (Graphique en image : méthode donnée.)

#### Solution
$$\mathrm{[Rh(H_2O)_6]^{3+} + Cl^- \rightleftharpoons [RhCl(H_2O)_5]^{2+} + H_2O}$$

$$K = \frac{[\mathrm{B}]}{[\mathrm{A}]\,[\mathrm{Cl^-}]}$$

Estimation graphique (document 3, image ; limite signalée) : en chaque point, $K = \dfrac{[\mathrm{B}]/[\mathrm{A}]}{[\mathrm{Cl^-}]}$ ; au croisement A = B, $K \approx 1/[\mathrm{Cl^-}]_{\text{croisement}}$.

### Q33
> [!INDICATION]
> Document 4 : à quelle concentration C en AlCl₃ l'extraction de Rh vaut-elle ~90 % ? Reste-t-elle modérée (C ≤ 2 mol·L⁻¹) ? Convertir en $[\mathrm{Cl^-}] = 3C$.

> [!INDICATION]
> Reporter $\log[\mathrm{Cl^-}]$ sur le document 3 : quel complexe prédomine à cette abscisse ? (Attention : ce n'est pas forcément le plus chloruré.)

#### Solution
Méthode : lire $C_{90}$ sur le document 4, le convertir en $[\mathrm{Cl^-}] = 3C$, reporter sur le document 3. $C_{90}$ restant **modéré** ($\lesssim 2\ \mathrm{mol\cdot L^{-1}}$, borne du document 4), $[\mathrm{Cl^-}] \lesssim 6\ \mathrm{mol\cdot L^{-1}}$ ($\log[\mathrm{Cl^-}] \lesssim 0{,}8$) : le complexe majoritaire à cette abscisse est un **chlorocomplexe intermédiaire**, $\mathrm{B = [RhCl(H_2O)_5]^{2+}}$ ou $\mathrm{F = [RhCl_5(H_2O)]^{2-}}$ selon la position exacte de $C_{90}$.

Le complexe $\mathrm{G = [RhCl_6]^{3-}}$ n'est **pas** la réponse : d'après le document 3, G ne devient majoritaire qu'aux très fortes $[\mathrm{Cl^-}]$ ($\log[\mathrm{Cl^-}]$ bien au-delà de 1), hors de la plage d'extraction du document 4.

(limite : documents 3 et 4 en images ; la lecture précise de $C_{90}$ départage B et F.)

### Q34
> [!INDICATION]
> Pour chaque étape du mode opératoire (ébullition acide, dilution, extractions L/L, neutralisation/séchage) : quel rôle (dissolution en chlorocomplexes, sélectivité, purification) ?

#### Solution
- **Ébullition 45 min dans $\mathrm{AlCl_3}$/HNO₃** : dissolution quantitative de Pt(IV) et Rh(III) en chlorocomplexes (forte $[\mathrm{Cl^-}]$ déplaçant les équilibres ; milieu acide évitant hydrolyse et précipitation d'hydroxydes) ;
- **ajout de 5 mL d'eau** : dilution à 10 mL fixant $[\mathrm{Cl^-}]$ et l'acidité avant extraction (reproductibilité) ;
- **extractions liquide-liquide** (50 mL de phase organique, agent d'extraction dans le toluène) : transfert sélectif des chlorocomplexes vers la phase organique ;
- **neutralisation puis séchage** : élimination de l'acide et de l'eau avant la suite.

(Les mots en gras de l'original ne sont pas conservés par l'extraction texte.)

#### Compléments de cours — Partie I (rhodium : atome, complexes, extraction)

**Configuration électronique.** Période 5, groupe 9 → Z = 45, $[\mathrm{Kr}]\,4d^8 5s^1$ (exception à Klechkowski, comme Nb, Mo, Ru, Pd). Cation : on retire d'abord les électrons 5s → $\mathrm{Rh^{3+}}\,[\mathrm{Kr}]4d^6$. Stabilité de Rh(III) = champ octaédrique $t_{2g}^6$ (18 e⁻, inerte cinétiquement). L'iridium (même colonne, rayons quasi identiques par contraction des lanthanides) a des propriétés voisines.

**Complexes octaédriques.** 6 ligands → octaèdre, angles 90°/180°. Type $\mathrm{MA_2B_4}$ : 2 stéréoisomères cis/trans (diastéréoisomères). Substitution successive de ligands aqua par Cl⁻ : $[\mathrm{RhCl_p(H_2O)_q}]^{3-p+}$, $p+q=6$ ; à $[\mathrm{Cl^-}]$ croissante, p croît de 0 (A) à 6 (G).

**Extraction liquide-liquide.** Dissolution des métaux en chlorocomplexes (milieu chlorhydrique acide), puis extraction sélective par une phase organique contenant un agent d'extraction ; neutralisation et séchage de la phase organique.

## Problème 2 — Le rhodium · Partie II (Catalyse et cinétique)

**Rappel de cours** : cycle catalytique = succession d'étapes élémentaires (coordination, insertion migratoire, addition oxydante, élimination réductrice) régénérant le catalyseur ; le NO d'oxydation varie aux étapes d'addition oxydante (+2) et d'élimination réductrice (−2). Économie d'atomes $E_a = \dfrac{M_{\text{produit}}}{\sum M_{\text{réactifs}}}$ = 1 s'il n'y a pas de sous-produit. Cinétique : loi $v = k[\mathrm{NO}]^p[\mathrm{O_2}]^q$ ; méthode des grandes réserves d'un réactif pour isoler l'ordre partiel de l'autre ; AEQ pour le mécanisme proposé. Réacteur agité isotherme en régime permanent : bilan entrée − sortie = consommation × V.

### Q35
> [!INDICATION]
> Sur le schéma 4, les complexes sont M, N, P, Q, R, S. T, U, V, W sont sur les flèches : ce sont les petites molécules qui **entrent ou sortent** du cycle. Lesquelles (alcène, CO, H₂, aldéhyde) ?

> [!INDICATION]
> Équation-bilan : alcène + CO + H₂ → aldéhyde (le butanal est le produit principal, donc l'alcène est le propène).

#### Solution
Les **complexes** du Rh sont M, N, P, Q, R, S (M = $\mathrm{RhH(CO)(PPh_3)_2}$, Rh(I), 16 e). **T, U, V, W sont les espèces entrant/sortant** sur les flèches :

- **T** = l'**alcène** (propène $\mathrm{CH_2{=}CHCH_3}$), qui se coordine à M (M → N) ;
- **U** = le **monoxyde de carbone** $\mathrm{CO}$ (P → Q) ;
- **V** = le **dihydrogène** $\mathrm{H_2}$, addition oxydante (R → S) ;
- **W** = le **butanal** $\mathrm{CH_3CH_2CH_2CHO}$ (produit), libéré par élimination réductrice (S → M).

Bilan :

$$\boxed{\mathrm{CH_2{=}CHCH_3 + CO + H_2 \rightarrow CH_3CH_2CH_2CHO}}$$

### Q36
> [!INDICATION]
> Quelles étapes changent le NO du métal ? L'addition oxydante de H₂ (+2) et l'élimination réductrice (−2). Repérez-les parmi Q → R, R → S, S → M, et nommez chacune.

#### Solution
Variation de NO : **addition oxydante de $\mathrm{H_2}$** (R → S : Rh(I) → Rh(III), $\Delta\mathrm{NO} = +2$) et **élimination réductrice** du butanal (S → M : Rh(III) → Rh(I), $\Delta\mathrm{NO} = -2$). Noms des étapes demandées :

- **Q → R** = **insertion migratoire du CO** dans la liaison Rh–alkyle (formation du complexe acyle) ;
- **R → S** = **addition oxydante** du dihydrogène $\mathrm{H_2}$ ;
- **S → M** = **élimination réductrice** du butanal (régénère M).

### Q37
> [!INDICATION]
> L'autre isomère de chaîne du butanal : quel aldéhyde ramifié en C₂ ? D'où vient-il (insertion du propène dans l'autre orientation) ?

> [!INDICATION]
> Comment qualifier la sélectivité (régiosélectivité) ? En RMN ¹H, que donne le proton aldéhydique de chaque isomère (t vs d) et les 6 H des deux CH₃ de l'isomère ramifié ?

#### Solution
L'isomère de chaîne est l'**isobutanal** :

$$\boxed{\mathrm{(CH_3)_2CHCHO}}$$

issu de l'insertion 2,1 du propène (alkyle secondaire). La réaction est **régiosélective** (majorité de linéaire). RMN ¹H : butanal = CHO en **triplet** (~9,8 ppm) ; isobutanal = CHO en **doublet** (~9,6 ppm, $^{3}J \approx 1$ Hz) + **6 H en doublet** (~1,1 ppm, deux $\mathrm{CH_3}$ équivalents) + CH en septuplet.

### Q38
> [!INDICATION]
> Économie d'atomes : tous les atomes des réactifs se retrouvent-ils dans le produit ? Calculer $E_a$.

#### Solution
Oui : alcène + CO + H₂ → aldéhyde sans aucun sous-produit, donc $E_a = 1$ (**économie d'atomes de 100 %**) — avec la catalyse, c'est un principe de chimie verte, d'où la place privilégiée de l'hydroformylation.

## Problème 2 — Le rhodium · Partie III (Alliages Pt-Rh et procédé Ostwald)

**Rappel de cours** : maille CFC, rayon métallique $r = a\sqrt{2}/4$, rayon du site octaédrique $r_t = (\sqrt{2}-1)r \approx 0{,}414r$ ; règles de Hume-Rothery (même structure, $\Delta r/r < 15\,\%$ → substitution). Diagramme binaire isobare à fuseau : liquidus, solidus, variance $v = C - \varphi + 2$, variance réduite $v' = v - 1$ à P fixée ; règle des moments. Affinité $A = -\Delta_r G$ ; van't Hoff : $d\ln K/dT = \Delta_r H^\circ/(RT^2)$ (réaction exothermique favorisée à basse T). Gaz parfait : $C = p/(RT)$. Cinétique en réacteur agité : bilan en régime permanent.

### Q39
> [!INDICATION]
> Données cristallographiques : quelle maille pour Pt et Rh pur ? Rayon métallique en CFC ($r = a\sqrt{2}/4$) : calculer pour les deux métaux.

> [!INDICATION]
> Un alliage d'insertion exige des atomes très petits (sites interstitiels de rayon ~0,414r). Comparer au rayon de Rh. Pourquoi la substitution est-elle vraisemblable (Hume-Rothery) ?

#### Solution
Maille **CFC** pour les deux (atomes aux sommets et centres des faces ; $a_{\mathrm{Pt}} = 392$ pm, $a_{\mathrm{Rh}} = 380$ pm). Rayons :

$$r_{\mathrm{Pt}} = \frac{392\sqrt{2}}{4} \approx 139\ \mathrm{pm}$$

$$r_{\mathrm{Rh}} = \frac{380\sqrt{2}}{4} \approx 134\ \mathrm{pm}$$

Site octaédrique d'une CFC : $r_t = (\sqrt{2}-1)r \approx 0{,}414r \approx 57$ pm $\ll 134$ pm : **pas d'alliage d'insertion possible**. Même structure CFC et $\Delta r/r \approx 3\,\% < 15\,\%$ (Hume-Rothery) : **alliage de substitution vraisemblable**.

### Q40
> [!INDICATION]
> Document 5 : le diagramme ne montre qu'un fuseau entre liquidus et solidus (pas de palier eutectique) : que conclure sur la miscibilité à l'état solide ?

> [!INDICATION]
> Nommer les deux courbes et les trois domaines ; variance dans le fuseau : $v = C - \varphi + 2$, puis variance réduite isobare $v' = v - 1$.

#### Solution
**Miscibilité totale à l'état solide** (solution solide de substitution α continue). Allure : liquidus au-dessus, solidus en dessous, fuseau L + α entre les deux, entre $T_f(\mathrm{Pt}) \approx 1770\ \degree\mathrm{C}$ et $T_f(\mathrm{Rh}) \approx 1965\ \degree\mathrm{C}$ (données usuelles ; diagramme en image). Domaines : L (au-dessus du liquidus), α (sous le solidus), L + α (fuseau). Variance dans le fuseau : $v = 2 - 2 + 2 = 2$ ; isobare :

$$\boxed{v' = 1}$$

### Q41
> [!INDICATION]
> Refroidissement de $w_{\mathrm{Rh}} = 0{,}25$ depuis 2000 °C : décrire les phases à chaque étape (liquidus, fuseau, solidus) et la composition du solide formé (riche en quel composant, le plus hautement fondant ?).

> [!INDICATION]
> Courbe d'analyse thermique : quelles ruptures de pente (début et fin de solidification, chaleur latente) ? Règle des moments pour les fractions massiques.

#### Solution
Depuis 2000 °C (liquide L homogène) : à $T_L$ (liquidus), premier cristal α de composition $w_s > 0{,}25$ (solide enrichi en Rh, plus hautement fondant) ; dans le fuseau, liquide et solide suivent respectivement liquidus et solidus (règle des moments pour les fractions) ; à $T_S$ (solidus pour $w = 0{,}25$), disparition de la dernière goutte de liquide ($w_l < 0{,}25$) ; sous $T_S$, solide α homogène à $w = 0{,}25$. Courbe T(t) : décroissante, **rupture de pente à $T_L$** (chaleur latente de solidification), pente atténuée dans le fuseau, **seconde rupture à $T_S$** (fin de solidification). (Températures lues sur le document 5, image.)

> [!METHODE]
> Courbe d'analyse thermique d'un alliage à fuseau : deux ruptures de pente (liquidus, solidus) ; dans le fuseau, T continue de baisser (v' = 1), la pente est seulement atténuée par le dégagement de chaleur latente.

### Q42
> [!INDICATION]
> Calculer $\Delta_r H^\circ$ de la combustion de NH₃ avec les enthalpies de formation (réaction exothermique → échauffement). Pourquoi la durée de contact ~1 ms ?

> [!INDICATION]
> Affinité et pression : calculer $\Delta\nu_{\text{gaz}}$ de la réaction ; que vaut $Q \propto P^{\Delta\nu}$ ? Abaisser P augmente-t-il l'affinité si $\Delta\nu > 0$ ?

#### Solution
$\Delta\nu_{\text{gaz}} = (4+6)-(4+5) = +1$. $Q \propto P^{+1}$ : abaisser la pression augmente l'affinité $A = -\Delta_r G$ (déplacement vers les produits, côté des plus grandes moles de gaz) ; travailler à 1,0 bar (atmosphérique, sans compression) est favorable au rendement en NO. Échauffement :

$$\Delta_r H^\circ = 4\times 90{,}2 + 6\times(-241{,}8) - 4\times(-45{,}9) = -906{,}4\ \mathrm{kJ\cdot mol^{-1}}$$

réaction très exothermique → fort dégagement de chaleur, d'où la durée de contact ~1 ms pour rester près de 650 °C (au-delà, l'équilibre se déplacerait en arrière et le catalyseur se dégraderait).

### Q43
> [!INDICATION]
> Oxydation de NO : calculer $\Delta_r H^\circ$ (exothermique ?) et $\Delta\nu_{\text{gaz}}$. Que dit van't Hoff sur K quand T diminue ?

> [!INDICATION]
> En quoi 100 °C (basse température) rend-il l'oxydation quantitative (affinité grande, K ≫ Q) ?

#### Solution
$\Delta_r H^\circ = 2\times 33{,}2 - 2\times 90{,}2 = -114{,}0\ \mathrm{kJ\cdot mol^{-1}}$, $\Delta\nu_{\text{gaz}} = -1$ : réaction **exothermique**. Van't Hoff : $\dfrac{d\ln K}{dT} = \dfrac{\Delta_r H^\circ}{RT^2} < 0$ → K augmente quand T diminue ; à 100 °C, K est très grande, l'affinité $A = RT\ln(K/Q)$ très positive : oxydation **quasi quantitative** à 100 °C dans le réacteur ③.

### Q44
> [!INDICATION]
> Gaz parfait : relation entre p et C molaire. Expérience 1 : quel réactif est en grand excès ? Conséquence sur la loi de vitesse (pseudo-ordre) ?

> [!INDICATION]
> Expérience 2 : c'est l'autre réactif qui est en grand excès : quel ordre partiel peut-on lire sur le suivi de p(O₂)(t) ?

#### Solution
$p = CRT$, soit $C = p/(RT)$. Expérience 1 : $\mathrm{O_2}$ en grand excès (rapport ~500) → $[\mathrm{O_2}]$ quasi constant → $v \approx k_{\text{app}}[\mathrm{NO}]^p$, $k_{\text{app}} = k[\mathrm{O_2}]^q$ : le suivi de $p(\mathrm{NO})(t)$ donne **p**. Expérience 2 : NO en grand excès → le suivi de $p(\mathrm{O_2})(t)$ donne **q**.

### Q45
> [!INDICATION]
> En expérience 1, tester l'ordre 1 (ln p affine en t ?) puis l'ordre 2 : que doit être affine en t si p = 2 (avec [O₂] constant) ?

> [!INDICATION]
> Calculer 1/p aux différents temps et montrer que la pente est constante.

#### Solution
Test ordre 1 : $\ln(p/p_0)$ vs t non linéaire (pentes de $4{,}1\times10^{-2}$ à $2{,}8\times10^{-2}$ min⁻¹). Test ordre 2 : $1/p$ ($\mathrm{Pa^{-1}}$) = 0,04032 ; 0,04202 ; 0,04386 ; 0,04739 ; 0,05435 ; 0,06211 ; 0,07634 ; 0,09346 aux temps 0 ; 1 ; 2 ; 4 ; 8 ; 12 ; 20 ; 30 min. Pentes successives ≈ $1{,}7$–$1{,}9\times10^{-3}\ \mathrm{Pa^{-1}\cdot min^{-1}}$, constantes : $1/p$ affine en t →

$$\boxed{p = 2}$$

> [!METHODE]
> Déterminer un ordre partiel : tracer ln p (ordre 1) et 1/p (ordre 2) ; c'est la courbe affine qui donne l'ordre (ici 1/p, donc p = 2).

### Q46
> [!INDICATION]
> Mécanisme : équilibre rapide 2 NO ⇌ N₂O₂ (K = k₁/k₋₁), puis N₂O₂ + O₂ lent. AEQ sur N₂O₂ : exprimer v.

> [!INDICATION]
> Retrouve-t-on v = k[NO]²[O₂] (p = 2, q = 1) ?

#### Solution
AEQ : $[\mathrm{N_2O_2}] = K[\mathrm{NO}]^2$. Étape lente : $v = k_2[\mathrm{N_2O_2}][\mathrm{O_2}] = k_2K[\mathrm{NO}]^2[\mathrm{O_2}]$ → $v = k[\mathrm{NO}]^2[\mathrm{O_2}]$, conforme à la loi de Q45 (p = 2, q = 1) : **mécanisme compatible**.

### Q47
> [!INDICATION]
> Bilan en NO en régime permanent dans le réacteur ③ : débit molaire entrant − sortant = consommation. Avec C = p/(RT) et la stœchiométrie (2 NO par réaction) : isoler v₁.

#### Solution
$$D\,C_e - D\,C_s = 2\,v_1 V$$

$$\frac{D\,(P_e - P_s)}{RT} = 2\,v_1 V$$

$$\boxed{v_1 = \frac{D\,(P(\mathrm{NO})_{\text{entrée}} - P(\mathrm{NO})_{\text{sortie}})}{2RTV}}$$

> [!PIEGE]
> Le facteur 2 vient de la stœchiométrie : 2 molécules de NO consommées par réaction élémentaire.

### Q48
> [!INDICATION]
> $P_s = P_e/2$, $P_e = 1{,}0\times10^5$ Pa. Convertir D = 50 L·min⁻¹ en m³·s⁻¹ et V = 100 L en m³. Appliquer la formule de Q47 avec T = 373 K.

#### Solution
$$v_1 = \frac{8{,}33\times10^{-4} \times (1{,}0\times10^5 - 5{,}0\times10^4)}{2\times 8{,}31 \times 373 \times 0{,}100}$$

$$\boxed{v_1 \approx 6{,}7\times10^{-2}\ \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

soit $6{,}7\times10^{-5}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$.

#### Compléments de cours — Partie III (alliages, thermodynamique, cinétique)

**Cristallographie des métaux.** CFC : $r = a\sqrt{2}/4$ ; site octaédrique $r_t = 0{,}414r$. Alliage d'insertion = petits atomes (H, B, C, N) dans les interstices ; alliage de substitution = métaux de même structure et de rayons voisins (Hume-Rothery : $\Delta r/r < 15\,\%$).

**Diagrammes binaires isobares.** Fuseau liquidus/solidus = miscibilité totale à l'état solide. Variance $v = C - \varphi + 2$ ; à P fixée, variance réduite $v' = v - 1$ (dans le fuseau : $v' = 1$). Analyse thermique : ruptures de pente au liquidus et au solidus (chaleur latente). Règle des moments pour les fractions de phases.

**Affinité chimique et équilibre.** $A = -\Delta_r G = RT\ln(K/Q)$ ; van't Hoff : réaction exothermique → K croît quand T diminue (favorisée à basse T) ; pour les gaz, $Q \propto P^{\Delta\nu}$ : abaisser P favorise le côté où $\Delta\nu > 0$. Application : combustion de NH₃ ($\Delta\nu = +1$, exothermique, basse pression favorable, échauffement à limiter) ; oxydation de NO ($\Delta\nu = -1$, exothermique, basse T favorable → 100 °C quantitatif).

**Cinétique chimique.** Gaz parfait : $C = p/(RT)$. Ordres partiels : méthode du grand excès d'un réactif (pseudo-ordre) ; ordre 1 → ln p affine en t ; ordre 2 → 1/p affine en t. Mécanisme avec équilibre rapide (AEQ) : $2\,\mathrm{NO} \rightleftharpoons \mathrm{N_2O_2}$ puis $\mathrm{N_2O_2 + O_2 \rightarrow 2NO_2}$ donne $v = k[\mathrm{NO}]^2[\mathrm{O_2}]$. Réacteur agité isotherme en régime permanent : bilan entrée − sortie = consommation × V, avec le coefficient stœchiométrique (2 NO) : $v_1 = D\,\Delta P/(2RTV)$.

## Bilan

**Méthodes à retenir** :

- Chimie organique : nomenclature et fonctions (cétone/alcool/hémiacétal) ; mécanismes d'acétalisation et d'acétylation (addition-élimination, catalyse acide, rôle d'une base comme Et₃N) ; spectroscopies (RMN : δ et multiplicité dt ; IR : bandes C=O selon la fonction) ; énolate de LDA → aldolisation → β-hydroxycétone ; réduction $\mathrm{NaBH_4}$ (nouveau carbinol, diastéréoisomères) → coupure oxydante d'un diol-1,2 par $\mathrm{HIO_4}$ (aldéhyde + acétone) ; HWE (Arbuzov + carbanion de phosphonate α-méthylé, sélectivité E, phosphate hydrosoluble) ; hydrogénation catalytique ($\mathrm{H_2/PtO_2}$) ; transestérification (MeONa) et lactonisation (chaises, substituant équatorial) ; Grignard (anhydre, inerte, ajout progressif) ; dithioacétals (protection, umpolung, alkylation puis déprotection Hg²⁺) ; époxydes (Williamson intramoléculaire, ouverture au carbone le moins encombré) ; protection en acétal mixte (carbocation oxonium, contrôle cinétique).
- Chimie générale : configurations électroniques (exceptions de la période 5 ; Rh³⁺ $4d^6$, stabilité $t_{2g}^6$) ; complexes octaédriques (cis/trans) ; équilibres de complexation successifs ; maille CFC, rayons, Hume-Rothery ; diagramme à fuseau, variance réduite, analyse thermique ; affinité, van't Hoff, $Q \propto P^{\Delta\nu}$ ; cinétique (pseudo-ordres, test ln p vs 1/p, AEQ, bilan en réacteur agité $v_1 = D\Delta P/(2RTV) \approx 6{,}7\times10^{-2}\ \mathrm{mol\cdot m^{-3}\cdot s^{-1}}$).

**Pré-requis à revoir** : nomenclature IUPAC et règles CIP ; mécanismes réactionnels de la chimie organique (addition-élimination, addition nucléophile, SN2, Williamson intramoléculaire) ; spectroscopies RMN/IR ; VSEPR et champ cristallin ; cristallographie des métaux et diagrammes binaires ; thermodynamique chimique (affinité, van't Hoff, enthalpies de formation) ; cinétique chimique (lois de vitesse, AEQ, réacteurs).

**Questions classiques transposables** : Q3 (CIP), Q6 (multiplicité RMN), Q12 (HWE/Arbuzov), Q16 (conformations chaise), Q17 (Grignard), Q26–Q28 (configurations électroniques), Q30 (stéréoisomérie octaédrique), Q39–Q41 (alliages, diagramme binaire, analyse thermique), Q42–Q43 (affinité et température), Q45–Q46 (ordre 2, AEQ), Q47–Q48 (bilan en réacteur).

**Limites** : les questions appuyées sur des images non OCRisées (schémas 1–4, figure 1, graphiques des documents 3 et 4, diagramme du document 5) ont été traitées par la méthode et les réponses déduites du texte ; les lectures graphiques (constante de Q32, complexe de Q33, températures de Q41) ne sont pas restituées — voir la revue.
