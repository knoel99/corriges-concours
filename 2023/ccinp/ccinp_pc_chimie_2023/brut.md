# CCINP PC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2023 (épreuve PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, et **50 questions** au total :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q25)** : chimie organique de synthèse (stéréochimie, descripteurs R/S et E/Z, mécanismes réactionnels, RMN ¹H et IR, dérivatisation de Mosher, méthode SAMP de Corey–Enders, groupes protecteurs, CCM, synthèse supportée sur résine). Les espèces sont désignées par des numéros (1 à 28) définis sur les figures et schémas.
- **Problème 2 — Le cyanure de potassium (Q26 à Q50)** : cristallochimie (maille CFC), dissolution, thermochimie des solutions aqueuses (tampons, pKₐ, diagramme E–pH), cinétique chimique (loi de vitesse, énergie d'activation), et procédé industriel d'extraction de l'or par cyanuration (adsorption, électrolyse).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 9 et les schémas 1 à 8 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou de la chimie connue de l'épothilone A est indiquée ; les limites sont signalées dans la revue.

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

### Q1
#### Solution
Sur la structure de l'épothilone A (figure 2), les cinq familles fonctionnelles entourées sont :

- **ester** (lactone du macrocycle) ;
- **cétone** (carbonyle du cycle) ;
- **alcool** (hydroxyle secondaire) ;
- **époxyde** (cycle oxirane) ;
- **hétérocycle aromatique** (noyau thiazole de la chaîne latérale).

La double liaison C=C hors du cycle, traitée à la Q3, n'est pas l'une des cinq familles entourées.

### Q2
#### Solution
Règles de Cahn–Ingold–Prelog appliquées au carbone 7 : le substituant prioritaire est le groupe –OH (Z = 8 > 6 > 1) ; l'atome d'hydrogène est le moins prioritaire (4). Les deux chemins carbonés du cycle sont classés par exploration successive des sphères d'atomes voisins (première différence rencontrée). L'hydrogène étant placé à l'arrière, la lecture du sens 1 → 2 → 3 donne :

$$\boxed{\text{le carbone 7 de l'épothilone A naturelle est } S}$$

### Q3
#### Solution
Sur chaque carbone de la double liaison hors cycle, les priorités CIP sont :

- côté macrocycle : la chaîne du cycle (C lié à C, C, H) est prioritaire sur le groupe méthyle (C lié à H, H, H) ;
- côté chaîne latérale : le carbone du noyau thiazole (C lié à N, S, C) est prioritaire sur le méthyle.

Les deux groupes prioritaires étant situés de part et d'autre opposés de la double liaison :

$$\boxed{\text{la double liaison est de descripteur } E}$$

### Q4
#### Solution
Éléments stéréogènes de l'épothilone A :

- **7 atomes de carbone asymétriques** : C3 et C7 (porteurs des OH), C6 et C8 (porteurs des méthyles), C12 et C13 (carbone de l'époxyde), C15 (porteur de la chaîne thiazole) ;
- **1 double liaison stéréogène** (configuration E, Q3).

La molécule ne possédant aucun élément de symétrie interne (pas de forme méso), le nombre de stéréoisomères de configuration est :

$$\boxed{2^{7+1} = 256}$$

## Partie II — Synthèse du fragment I

### Q5
#### Solution
La transformation 1 → 2 (ester → alcool primaire) est une **réduction** : on propose l'hydrure de lithium et d'aluminium :

$$\mathrm{LiAlH_4 \ (THF), \ \text{puis hydrolyse}}$$

La transformation 2 → 3 (alcool → aldéhyde 3) exige une **oxydation contrôlée** : l'aldéhyde formé est facilement sur-oxydé en acide carboxylique (l'aldéhyde est un réducteur plus fort que l'alcool) ; il faut donc un oxydant doux ou des conditions ménagées (MnO₂, periodinane de Dess–Martin, oxydation de Swern), ou un arrêt au stade aldéhyde.

### Q6
#### Solution
La bande de forte intensité à 1 695 cm⁻¹, dans la plage 1 660 – 1 705 cm⁻¹ du tableau de données, est la vibration d'élongation du **carbonyle d'aldéhyde conjugué** (conjugaison avec le noyau thiazole, qui abaisse la fréquence par rapport à l'aldéhyde non conjugué, 1 720 – 1 740 cm⁻¹) :

$$\boxed{\nu(\mathrm{C=O}) \text{ de l'aldéhyde conjugué de } 3}$$

### Q7
#### Solution
L'espèce 4 est un **sel de phosphonium** $[\mathrm{Ph_3P{-}R}]^+\,\mathrm{X^-}$, obtenu par attaque nucléophile de la triphénylphosphine sur un halogénure d'alkyle. Son **site électrophile** est le **carbone en α du phosphore** : la liaison C–P⁺ est fortement polarisée (charge partielle δ+ sur le carbone, qui porte de plus un hydrogène acide, site de la déprotonation en ylide de Wittig) ; l'atome de phosphore lui-même est également un centre accepteur.

VSEPR de l'atome de phosphore de Ph₃P : doublet non liant + 3 liaisons → **AX₃E₁**, géométrie moléculaire **pyramide trigonale** (environnement tétraédrique, angles voisins de 109°28′, légèrement inférieurs).

Le caractère nucléophile du phosphore vient de son **doublet non liant** (HOMO), mou et polarisable, qui attaque les halogénures d'alkyle par SN2 pour donner le sel de phosphonium 4.

### Q8
#### Solution
L'organomagnésien 8 est le **bromure d'allylmagnésium** :

$$\mathrm{CH_2=CH-CH_2-MgBr}$$

Mécanisme : le carbanion allylique attaque le carbone électrophile du carbonyle de l'aldéhyde 7 (addition nucléophile) ; l'intermédiaire alcoolate tétraédrique est protoné lors de l'hydrolyse pour donner l'alcool homoallylique, qui est le fragment I.

Les réactifs 7 et 8 étant achiraux, le produit est formé en mélange **racémique** (fragment I + son énantiomère en proportions égales) : ce mélange est **optiquement inactif** (pouvoir rotatoire nul, compensation des pouvoirs rotatoires opposés).

### Q9
#### Solution
Attributions (tableau de données RMN) :

- signal **disparaissant à 9,57 ppm** (singulet, 1H) : proton de l'**aldéhyde** H–C=O du composé 7 (plage 9,1 – 10,3 ppm) ;
- signal **apparaissant à 5,79 – 5,87 ppm** (multiplet, 1H) : proton **vinylique interne** C=C–H du groupe allyle (plage 4,6 – 7,0 ppm) ;
- signaux **apparaissant à 5,02 ppm** (d, J = 17,1 Hz) et **4,97 ppm** (d, J = 10,3 Hz) : les deux protons du **CH₂= terminal** de l'allyle, couplés au proton vinylique interne (³J trans = 12 – 18 Hz → 17,1 Hz ; ³J cis = 5 – 12 Hz → 10,3 Hz).

La disparition du signal aldéhyde et l'apparition des signaux allyliques permettent bien de suivre l'avancement : à chaque instant, l'intégration relative des signaux du CH₂= (2H) donne la quantité de fragment I formé.

### Q10
#### Solution
L'espèce 10a est l'**ester de Mosher** formé entre l'alcool du fragment I (R–OH) et le chlorure d'acide chiral 9 (chlorure de l'acide α-méthoxy-α-trifluorométhylphénylacétique, MTPA-Cl) :

$$\mathrm{R{-}O{-}C(=O){-}C(Ph)(CF_3)(OCH_3)}$$

Mécanisme : addition nucléophile de l'atome d'oxygène de l'alcool sur le carbone carbonyle du chlorure d'acide 9 (intermédiaire tétraédrique), puis élimination de l'ion chlorure et déprotonation (base présente, ex. pyridine, qui piège HCl) → ester 10a.

### Q11
#### Solution
Le chlorure d'acide 9 étant **chiral et énantiomériquement pur**, la réaction avec le fragment I et avec son énantiomère conduit à deux esters **diastéréoisomères** (10a et 10b), et non énantiomères :

$$\boxed{10a \text{ et } 10b \text{ sont diastéréoisomères}}$$

Les diastéréoisomères ont des propriétés physiques différentes, notamment des **déplacements chimiques RMN ¹H différents** : la réaction étant quantitative et 1:1, les rapports du mélange énantiomérique initial se retrouvent dans les rapports des deux diastéréoisomères, mesurables par intégration de signaux distincts (ex. OCH₃ du motif MTPA, protons vinyliques ou méthyles du fragment).

### Q12
#### Solution
Excès énantiomérique du mélange : ee = 98,5 % – 1,5 % = 97,0 % = 0,970. Pouvoir rotatoire spécifique du mélange, $[\alpha]_{\text{mélange}} = \alpha/(l\,c)$ :

$$\boxed{[\alpha]_{\text{mélange}} = -20{,}2\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

L'énantiomère majoritaire ayant un pouvoir rotatoire opposé à celui de l'autre, le pouvoir rotatoire du mélange vaut ee × [α] du fragment I pur :

$$\boxed{[\alpha]_D^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

## Partie III — Synthèse du fragment II

### Q13
#### Solution
Assimilé à un organomagnésien, l'allylborane (–)-Ipc₂B(allyl) est un nucléophile « dur » qui attaque le **carbonyle le plus électrophile**. Dans le β-cétoaldéhyde 11, l'**aldéhyde** est plus réactif que la cétone (moins encombré, liaison C=O plus polarisée, cétone de plus stabilisée) : l'addition 1,2 a donc lieu sélectivement sur le groupe aldéhyde pour donner l'alcool allylique 12, la cétone restant intacte :

$$\boxed{\text{chimiosélectivité : addition sur l'aldéhyde, la cétone est épargnée}}$$

### Q14
#### Solution
La différence de réactivité vient du **groupe partant** de la substitution nucléophile sur le silicium : –OSO₂CF₃ (triflate) pour 13a contre –Cl pour 13b. D'après les pKₐ donnés, CF₃SO₃H (pKₐ = –14,7) est un acide beaucoup plus fort que HCl (pKₐ = –5,9) : l'ion CF₃SO₃⁻ est donc une base beaucoup plus faible que Cl⁻, très stabilisé (délocalisation de la charge sur les trois oxygènes du sulfonate, effet –I de CF₃). Meilleur groupe partant, la liaison Si–OTf est plus rompue facilement :

$$\boxed{\text{la silylation est beaucoup plus rapide avec le triflate 13a qu'avec le chlorure 13b}}\!$$

### Q15
#### Solution
La transformation 14 → 15 + 16 est une **ozonolyse** de la double liaison C=C de 14 (coupure oxydante en deux composés carbonylés 15 et 16). Nombre d'oxydation des deux carbones de la double liaison :

- avant : –1 pour un carbone =CH–, 0 pour un carbone =C⟨ ;
- après : +1 pour un aldéhyde (C=O : +2, C–H : –1), +2 pour une cétone.

Chaque carbone voit son nombre d'oxydation augmenter de **+2** :

$$\boxed{\Delta n.o. = +2 \text{ pour chacun des deux atomes de carbone}}$$

La réaction consomme de l'ozone O₃ (oxydant) et augmente le n.o. des carbones : elle est bien **oxydante**.

## Partie IV — Synthèse du fragment III

### Q16
#### Solution
Séquence de Corey–Enders (document 1), à partir d'un aldéhyde R–CHO et d'un halogénure R₃–X choisis parmi les composés A à E de la figure 5 (image) :

1. condensation de l'aldéhyde avec la (2S)-1-amino-2-méthoxyméthylpyrrolidine (**SAMP**) → **hydrazone chirale** ;
2. déprotonation par le diisopropylamidure de lithium (LDA) à basse température → **azaénolate de configuration E** ;
3. piégeage par l'électrophile R₃X (SN2) → **hydrazone α-alkylée** ;
4. **ozonolyse** (O₃ puis Me₂S) → régénération de la fonction carbonyle et de l'auxiliaire SAMP, libérant l'**aldéhyde α-alkylé chiral 17**.

La chiralité de la SAMP induit la stéréosélectivité de l'alkylation (configuration E de l'azaénolate, attaque par la face la moins encombrée).

### Q17
#### Solution
La transformation 17 → 18 est une **aldolisation croisée** : une base (LDA) déprotonne en α d'une cétone (ou d'un ester) pour former un **énolate** ; celui-ci attaque le carbone carbonyle de l'aldéhyde 17 (addition nucléophile) ; l'alcoolate formé est protoné (réaction acide ou lors du traitement) pour donner la **β-hydroxycarbonylée 18**.

### Q18
#### Solution
Sur silice (phase stationnaire polaire), ce sont les composés les plus polaires qui sont le plus retenus (liaisons hydrogène avec les silanols) et migrent le moins :

- **tâche haute (Rf élevé)** : le composé 17 (aldéhyde, le moins polaire) ;
- **tâche basse (Rf faible)** : le composé 18 (alcool β-hydroxycarbonylé, plus polaire à cause du OH).

Au cours du temps, la tâche de 17 diminue et celle de 18 augmente. La transformation est **totale lorsque la tâche de 17 a disparu** des plaques (lue sur la figure 6, à t ≈ 20 min — figure image, valeur lue à titre indicatif).

### Q19
#### Solution
L'espèce 19 est obtenue par **silylation puis débenzylation** de 18. Ordre justifié par l'**orthogonalité** des deux protections (document 2) :

- la silylation (ex. TBSCl/imidazole) se fait sélectivement sur l'alcool **libre** de 18, l'autre OH étant masqué sous forme d'éther de benzyle (inerte vis-à-vis de la silylation) ;
- la débenzylation par hydrogénolyse (H₂, métal de transition) libère alors l'autre alcool **sans toucher à l'éther de silyle** (H₂/Pd coupe l'éther de benzyle, pas l'éther de silyle ; réciproquement F⁻ coupe le silyle, pas le benzyle).

Si l'on débenzylait d'abord, on obtiendrait un diol et la silylation ne serait plus sélective : l'ordre choisi assure la sélectivité vers 19.

### Q20
#### Solution
Lecture du schéma 6 (image) : 21 (alcool) est d'abord transformé en alcoolate **[22]** = R–O⁻ M⁺ par action d'une base forte (NaH ou Na) ; la formation de cet alcoolate s'accompagne du **dégagement de dihydrogène H₂** (gaz) :

$$\boxed{\text{gaz accompagnant la formation de [22] : } \mathrm{H_2}}$$

### Q21
#### Solution
L'espèce 23 est l'**ester sulfonique fixé sur la résine** : résine–SO₃–R (le polystyrène réticulé, chimiquement inerte, porte des groupes chlorure de sulfonyle –SO₂Cl). Mécanisme : attaque nucléophile de l'alcoolate [22] (R–O⁻) sur le soufre du chlorure de sulfonyle (addition sur S, intermédiaire pentacoordonné), puis départ de Cl⁻ et déprotonation → greffage de R–O– sur la résine avec libération de HCl.

### Q22
#### Solution
Séquence 23 → 24 (iodé) : **déplacement nucléophile SN2 par l'ion iodure** (Finkelstein sur support solide) : NaI dans l'acétone, I⁻ attaque le carbone portant l'OSO₂–résine, le sulfonate (bon groupe partant) est expulsé, la liaison C–O est rompue :

$$
\mathrm{résine{-}SO_3{-}R \ +\ I^- \ \longrightarrow\ résine{-}SO_3^- \ +\ R{-}I}
$$

Le composé iodé **24 = R–I** est libéré en solution et la résine est régénérée (lavages). Intermédiaire : état de transition SN2 [I···CH₂···OSO₂–résine]‡.

## Partie V — Accès à l'épothilone A

### Q23
#### Solution
L'énolate [25] est le **dianion** (alcoolate + énolate) du composé hydroxycarbonylé de départ. **Deux équivalents de LDA** sont nécessaires car le substrat possède deux hydrogènes acides : le premier équivalent déprotonne l'alcool (pKₐ ROH ≈ 16 – 18), le second déprotonne le carbone en α du carbonyle (pKₐ ≈ 20 – 22) pour former l'énolate ; ainsi, tout le substrat est converti en dianion [25], sans proton acide résiduel.

Mécanisme de la formation de 26 : le carbone nucléophile de l'énolate de [25] attaque par **SN2** le carbone de l'iodure 24 (iodure primaire, I⁻ bon groupe partant) → couplage C–C et formation de 26.

### Q24
#### Solution
L'alcool de 26 étant très encombré, son estérification par un acide carboxylique (formation de 27) doit être forcée : on propose les conditions de **Yamaguchi** (activation de l'acide en anhydride mixte avec le chlorure de 2,4,6-trichlorobenzoyle, Et₃N, puis DMAP, à **haute dilution**), ou une estérification de **Mitsunobu** (PPh₃, DEAD/DIAD, acide carboxylique), bien adaptées aux alcools encombrés.

### Q25
#### Solution
La transformation 28 → épothilone A est l'**époxydation** de la double liaison C=C de 28 (précurseur alcène de l'époxyde de l'épothilone A) par un **peracide** (ex. acide méta-chloroperbenzoïque, mCPBA, tamponné) :

$$\boxed{\text{réactif : un peracide (mCPBA)}}$$

Le sous-produit minoritaire de formule brute C₂₆H₃₉NO₇S est l'épothilone A (C₂₆H₃₉NO₆S) **plus un atome d'oxygène, sans changement du nombre d'hydrogènes** : c'est le **N-oxyde du motif thiazole de l'épothilone A** (oxydation du thiazole par le peracide), de formule C₂₆H₃₉NO₇S.

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

### Q26
#### Solution
Maille conventionnelle (cubique à faces centrées) : les anions CN⁻ occupent les **8 sommets** (1/8 chacun) et les **6 centres des faces** (1/2 chacun) ; les cations K⁺ occupent **tous les sites octaédriques** : le **centre** de la maille (1) et les **12 milieux d'arêtes** (1/4 chacun). Bilan :

- nombre de CN⁻ : $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ ;
- nombre de K⁺ : $1 + 12 \times \frac{1}{4} = 4$.

$$\boxed{Z = 4 \text{ motifs KCN par maille : la stœchiométrie du cristal est bien KCN}}$$

### Q27
#### Solution
Dissolution : KCN(s) = K⁺(aq) + CN⁻(aq), de constante $K_s = 10^{-pK_s} = 10^{2{,}08} \approx 1{,}2\cdot 10^{2}$. En négligeant la basicité de CN⁻, la solubilité s vérifie $s^2 = K_s$ :

$$\boxed{s = 10^{1{,}04} \approx 11\ \mathrm{mol\cdot L^{-1}}}$$

soit environ $11 \times 65{,}1 \approx 7\cdot 10^{2}$ g·L⁻¹ : la solubilité est très supérieure à 1 mol·L⁻¹, ce qui justifie quantitativement le caractère « très soluble dans l'eau » de KCN.

### Q28
#### Solution
Par ordre croissant d'énergie (figure 7), avec 10 électrons de valence de CN⁻ :

| Niveau | Type | Caractère |
|---|---|---|
| ϕ₁ | σ (2s) | liant |
| ϕ₂ | σ* (2s) | antiliant |
| ϕ₃, ϕ₄ | π (2px, 2py), dégénérées | liant |
| ϕ₅ | σ (2pz) | liant |
| ϕ₆, ϕ₇ | π* (2px, 2py), dégénérées | antiliant |
| ϕ₈ | σ* (2pz) | antiliant |

Les six surfaces d'isodensité a à f de la figure 8 correspondent, par énergie croissante, à ϕ₁ (σ liant, lobes fondus sans nœud entre C et N), ϕ₃ et ϕ₄ (π liant, un plan nodal contenant l'axe C–N), ϕ₆ et ϕ₇ (π* antiliant, plan nodal contenant l'axe + nœud entre les atomes), ϕ₈ (σ* antiliant, nœud entre C et N sur l'axe). (Lecture des panneaux de la figure 8, image ; la classification ci-dessus découle de la figure 7.)

### Q29
#### Solution
Configuration électronique de CN⁻ (10 électrons de valence) :

$$\boxed{(\phi_1)^2(\phi_2)^2(\phi_3)^2(\phi_4)^2(\phi_5)^2}$$

Indice de liaison : $\frac{8 - 2}{2} = 3$ → **liaison triple**. La HOMO est ϕ₅ (σ, plutôt localisée sur C, moins électronégatif), la LUMO est le couple π* ϕ₆/ϕ₇.

Structure de Lewis : $[:\mathrm{C}{\equiv}\mathrm{N}:]^-$ (liaison triple, doublet et charge formelle –1 sur le carbone, conformément à la HOMO σ localisée sur C). Le modèle des OM confirme la liaison triple et précise la répartition de la charge (HOMO sur le carbone), cohérente avec le doublet de Lewis porté par C.

### Q30
#### Solution
Une solution tampon est un mélange d'un **acide faible et de sa base conjuguée en proportions comparables** ; son pH, voisin du pKₐ du couple (pH ≈ pKₐ ± 1), **varie très peu** lors d'un ajout modéré d'acide ou de base, et lors d'une dilution.

### Q31
#### Solution
À pH = 12,0, le couple tampon adapté est HPO₄²⁻/PO₄³⁻ (pKₐ₂ = 12,3, le plus proche ; le couple H₂PO₄⁻/HPO₄²⁻, pKₐ₁ = 7,2, est hors de la zone tampon). Henderson–Hasselbalch, avec $r = [\mathrm{PO_4^{3-}}]/[\mathrm{HPO_4^{2-}}]$ :

$$r = 10^{12{,}0-12{,}3} \approx 0{,}501$$

Avec une concentration totale de 1,0 mol·L⁻¹ : $[\mathrm{PO_4^{3-}}] = 0{,}334$ mol·L⁻¹ et $[\mathrm{HPO_4^{2-}}] = 0{,}666$ mol·L⁻¹. Masses pour 1,0 L (M(Na₃PO₄) = 164,0 g·mol⁻¹ ; M(Na₂HPO₄) = 142,0 g·mol⁻¹) :

$$\boxed{m(\mathrm{Na_3PO_4}) = 0{,}334 \times 164{,}0 \approx 54{,}7\ \mathrm{g}}$$

$$\boxed{m(\mathrm{Na_2HPO_4}) = 0{,}666 \times 142{,}0 \approx 94{,}6\ \mathrm{g}}$$

Protocole : peser 54,7 g de Na₃PO₄(s) et 94,6 g de Na₂HPO₄(s), les dissoudre dans environ 800 mL d'eau distillée sous agitation, puis jauger à 1,00 L dans une fiole jaugée. Justification : pH = 12,0 ∈ [pKₐ₂ – 1 ; pKₐ₂ + 1] = [11,3 ; 13,3], le tampon est efficace ; NaH₂PO₄ est inutile ici.

### Q32
#### Solution
Quantité de KCN visée : $n \approx 15{,}4$ mol (M(KCN) = 39,1 + 12,0 + 14,0 = 65,1 g·mol⁻¹, $n = 1000/65{,}1$). La réaction HCN + HO⁻ = H₂O + CN⁻ étant quantitative et de stœchiométrie 1:1, $n(\mathrm{HCN}) = 15{,}4$ mol. Volume de la solution à $C_a = 1{,}75$ mol·L⁻¹ :

$$\boxed{V_a = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}}$$

### Q33
#### Solution
Sur un diagramme E–pH, une frontière **acido-basique** (aucun électron échangé) est une **droite verticale** ; à la frontière, les concentrations des deux espèces sont égales (convention C_tracé), donc la verticale est tracée à **pH = pKₐ**. Lecture sur la figure 9 :

$$\boxed{pK_a(\mathrm{HOCN/CNO^-}) \approx 3{,}5}$$

$$\boxed{pK_a(\mathrm{HCN/CN^-}) \approx 9{,}2}$$

### Q34
#### Solution
Réaction de synthèse : HCN + HO⁻ = H₂O + CN⁻, de constante $K^\circ = K_a(\mathrm{HCN})/K_e$ :

$$K^\circ = 10^{14-9{,}2} \approx 6\cdot 10^{4} \gg 10^{4}$$

À pH = 12,0, $[\mathrm{HO^-}] = 10^{-2}$ mol·L⁻¹, donc à l'équilibre :

$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = K^\circ [\mathrm{HO^-}] \approx 6\cdot 10^{2} \gg 1$$

HCN est consommé à plus de 99,8 % : la transformation est **quantitative** au pH retenu.

### Q35
#### Solution
Sur la figure 9, à pH basique (pH ≈ 13,3, celui de l'étude cinétique), le domaine de stabilité de CN⁻ **chevauche le domaine de réduction de l'eau** (H₂) : l'eau peut donc oxyder CN⁻ en CNO⁻, avec dégagement de H₂ :

$$\boxed{\mathrm{CN^-(aq) + H_2O(l) = CNO^-(aq) + H_2(g)}}$$

Constante d'équilibre (2 électrons échangés) : à pH = 13,3, $E(\mathrm{H_2O/H_2}) = -0{,}06 \times 13{,}3 \approx -0{,}78$ V et la frontière CNO⁻/CN⁻ est lue vers $E \approx -0{,}5$ V, soit $\Delta E \approx 0{,}3$ V :

$$\log K^\circ = \frac{n\,\Delta E}{0{,}06} \approx 10$$

$$\boxed{K^\circ \approx 10^{10} \gg 1}$$

**Conclusion** : la transformation est très favorisée thermodynamiquement, mais elle est **lente** cinétiquement — ce qui justifie l'étude cinétique qui suit.

### Q36
#### Solution
Entre le prélèvement de l'échantillon (V′ = 10,0 mL) et le titrage, il faut **bloquer la réaction** : on réalise une **trempe thermique** (refroidissement brutal de l'échantillon, bain d'eau glacée, avec dilution dans l'eau froide), afin que la lente décomposition de CN⁻ soit négligeable pendant la durée du titrage.

### Q37
#### Solution
Montage potentiométrique : bécher contenant l'échantillon titré + AgNO₃(aq) versé à la burette, sous agitation magnétique ; **électrode indicatrice = fil d'argent** (son potentiel suit [Ag⁺] par Nernst : $E = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$) ; **électrode de référence** (ECS ou Ag/AgCl) ; les deux électrodes sont reliées à un millivoltmètre (mode mV). Principe : tant qu'il reste CN⁻, [Ag⁺] est fixée par le produit de solubilité de AgCN (très faible) ; au voisinage de l'équivalence, [Ag⁺] varie brutalement → **saut de potentiel** repérant le volume équivalent.

### Q38
#### Solution
Réaction support du titrage (précipitation) :

$$\mathrm{Ag^+(aq) + CN^-(aq) = AgCN(s)}$$

$$K^\circ = \frac{1}{K_s(\mathrm{AgCN})} \approx 6\cdot 10^{15} \gg 10^{4}$$

**Commentaire** : constante très largement supérieure à 10⁴, la réaction est quantitative ; le titrage est possible et le saut de potentiel à l'équivalence sera net.

### Q39
#### Solution
À l'équivalence (stœchiométrie 1:1) : $C(t)\,V' = C_{Ag}\,V_{Ag,éq}$, donc :

$$C(t) = \frac{C_{Ag}\,V_{Ag,éq}}{V'} \approx 9{,}62\cdot 10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

$$\ln C(t) = \ln(9{,}62\cdot 10^{-3}) \approx -4{,}644$$

L'instant correspondant, lu sur la droite de régression $\ln C = -0{,}0008\,t - 4{,}6046$, est $t \approx 49$ h. Coordonnées du point expérimental : $t \approx 49$ h et $\ln C \approx -4{,}64$.

### Q40
#### Solution
Autre méthode physique : la **conductimétrie** (les conductivités molaires ioniques sont fournies). Avant l'équivalence, chaque Ag⁺ ajouté précipite un CN⁻ : on remplace progressivement CN⁻ (λ = 7,8 mS·m²·mol⁻¹) par NO₃⁻ (λ = 7,1), la conductance **diminue donc faiblement** ; après l'équivalence, on ajoute des ions Ag⁺ (6,2) et NO₃⁻ (7,1) libres, la conductance **augmente**. La courbe σ = f(V_Ag) présente un **minimum à l'équivalence**, ce qui permet d'accéder à la concentration en CN⁻ de l'échantillon prélevé.

### Q41
#### Solution
Loi de vitesse proposée : $v = -\frac{dC}{dt} = k_1\,[\mathrm{CN^-}]^a$. Si $a = 1$, $\ln C(t)$ est affine en t. La figure 10 montre justement une droite : $\ln C = -0{,}0008\,t - 4{,}6046$, donc la réaction est **d'ordre 1** par rapport à CN⁻ :

$$\boxed{a = 1}$$

Pente = –k₁ → $k_1 = 8\cdot 10^{-4}$ h⁻¹. L'ordonnée à l'origine donne $C_0 = e^{-4{,}6046} \approx 1{,}00\cdot 10^{-2}$ mol·L⁻¹, conforme à la concentration initiale : cohérence. Incertitude-type sur la pente estimée à partir de la dispersion des points (barres d'erreurs ≈ ±0,005 sur ln C, sur Δt = 50 h) : $u \approx 1\cdot 10^{-4}$ h⁻¹ :

$$\boxed{k_1(50\ °C) = (8 \pm 1)\cdot 10^{-4}\ \mathrm{h^{-1}}}$$

### Q42
#### Solution
Loi d'Arrhenius : $\ln k_1 = \ln A - \frac{E_a}{R}\cdot\frac{1}{T}$. Coordonnées (T = θ + 273) :

| θ (°C) | T (K) | 10³/T (K⁻¹) | ln k₁ |
|---|---|---|---|
| 72 | 345 | 2,898 | –4,48 |
| 81 | 354 | 2,825 | –3,99 |
| 95 | 368 | 2,717 | –2,54 |

Régression linéaire de ln k₁ en fonction de 1/T : pente = –Eₐ/R ≈ –1,10·10⁴ K, d'où :

$$\boxed{E_a = 1{,}10\cdot 10^{4} \times 8{,}31 \approx 9{,}1\cdot 10^{4}\ \mathrm{J\cdot mol^{-1}} \approx 91\ \mathrm{kJ\cdot mol^{-1}}}$$

## Partie II — Extraction de l'or par cyanuration

### II.1 — Cyanuration de l'or

### Q43
#### Solution
Dans le complexe $[\mathrm{Au(CN)_2}]^-$, avec CN⁻ de charge –1 : $x + 2\times(-1) = -1$, donc :

$$\boxed{\text{nombre d'oxydation de Au : } +\mathrm{I}}$$

### Q44
#### Solution
C'est une **réaction d'oxydoréduction** : l'or métallique Au(0) est oxydé en Au(I) (complexé), tandis que le dioxygène dissous O₂(0) est réduit en O(–II) (HO⁻). Les nombres d'oxydation de Au et de O changent au cours de la dissolution.

### II.2 — Adsorption par le charbon actif

### Q45
#### Solution
L'adsorption étant exothermique ($\Delta_{ads}H^\circ < 0$), la relation de Van't Hoff $\frac{d\ln K}{dT} = \frac{\Delta_{ads}H^\circ}{RT^2} < 0$ montre que **K diminue quand T augmente**. À θ₁ = 0 °C, K est grand : le complexe $[\mathrm{Au(CN)_2}]^-$ est **adsorbé** sélectivement sur le charbon actif (refroidissement favorisant la fixation). À θ₂ = 80 °C, K est petit : le complexe est **désorbé** et repasse dans l'eau chaude → le filtrat récupéré est enrichi en or.

### II.3 — Électrolyse permettant d'obtenir l'or métallique

### Q46
#### Solution
Schéma du dispositif :

```text
        générateur (U = 1,7 V, I = 20 mA)
   + ───────────┬──────────────┬───────────
                │              │
             [Pb] ← anode    [laine d'acier] ← cathode
                │    électrolyte = filtrat à pH 14   │
   - ───────────┴──────────────┴───────────
   sens des électrons dans le circuit extérieur : anode (Pb) → cathode (laine d'acier)
   dans la solution : anions (HO⁻, CN⁻) → anode ; cations (K⁺) → cathode
```

### Q47
#### Solution
**Cathode (laine d'acier, réduction possibles)** :

$$\mathrm{[Au(CN)_2]^- + e^- = Au(s) + 2\,CN^-}$$

$$\mathrm{2\,H_2O + 2\,e^- = H_2(g) + 2\,HO^-}$$

**Anode (plomb, oxydation possible)** :

$$\mathrm{4\,HO^- = O_2(g) + 2\,H_2O + 4\,e^-}$$

(les autres espèces sont électropassives d'après les données).

### Q48
#### Solution
À pH = 14, $E(\mathrm{O_2/H_2O}) = 1{,}23 - 0{,}06 \times 14 \approx +0{,}39$ V. Courbes i–E :

- **cathode (acier)** : la réduction du complexe a lieu à $E \approx -0{,}60$ V (couple rapide), bien avant la réduction de l'eau ($E = -0{,}84$ V, surpotentiel –0,4 V → –1,24 V) : c'est **le dépôt d'or** qui se produit à la cathode ;
- **anode (plomb)** : oxydation de l'eau à $E = +0{,}39$ V, surpotentiel +0,6 V → $E_a \approx +0{,}99$ V : **dégagement de O₂**.

Tension minimale : $U = E_a - E_c = 0{,}99 - (-0{,}60) = 1{,}59$ V ≈ 1,6 V. La tension appliquée de **1,7 V** (> 1,6 V, plus la chute ohmique) assure le passage du courant (20 mA) avec ces deux réactions.

### Q49
#### Solution
La **laine d'acier** offre une très grande surface développée : à intensité donnée, la densité de courant locale est faible, ce qui favorise le dépôt d'or et défavorise le dégagement de H₂ (surpotentiel de réduction de l'eau élevé sur l'acier, –0,4 V) ; la laine retient en outre le dépôt métallique. Le **plomb** est choisi à l'anode car le surpotentiel de dégagement de O₂ y est plus faible que sur l'acier (+0,6 V contre +1,0 V) : le potentiel d'anode est plus bas (0,99 V contre 1,39 V), la tension de cellule nécessaire est donc plus faible ; de plus, le plomb résiste mieux à l'oxydation anodique en milieu basique que l'acier.

### Q50
#### Solution
Quantité d'or visée : $n(\mathrm{Au}) \approx 5{,}08\cdot 10^{-3}$ mol ($n = 1{,}0/197{,}0$). La réduction Au(I) + e⁻ → Au consomme 1 électron par atome d'or ; avec un rendement de 90 %, la charge nécessaire est :

$$Q = \frac{n\,F}{0{,}90} \approx 5{,}44\cdot 10^{2}\ \mathrm{C}$$

Durée à I = 20 mA = 2,0·10⁻² A :

$$\boxed{t = \frac{Q}{I} \approx 2{,}7\cdot 10^{4}\ \mathrm{s} \approx 7{,}6\ \mathrm{h}}$$

## Bilan

- **Problème 1 (chimie organique)** : stéréochimie (CIP R/S et E/Z, dénombrement : 2ⁿ avec 7 C* + 1 liaison stéréogène → 256 stéréoisomères), spectroscopies (IR : ν(C=O) aldéhyde conjugué ≈ 1 695 cm⁻¹ ; RMN ¹H : CHO ≈ 9,57 ppm, protons allyliques 4,6 – 7,0 ppm avec ³J trans/cis), mécanismes (addition nucléophile sur carbonyle, SN2, époxydation), groupes protecteurs orthogonaux (silyle/benzyle), CCM (polarité, Rf), Corey–Enders (SAMP), dérivatisation de Mosher (diastéréoisomères), pouvoir rotatoire et excès énantiomérique ([α] = –20,8 °·mL·g⁻¹·dm⁻¹).
- **Problème 2 (chimie des solutions et électrochimie)** : maille CFC (Z = 4, stœchiométrie KCN) ; solubilité s = √K_s ≈ 11 mol·L⁻¹ ; modèle des OM de CN⁻ (liaison triple, (ϕ₁)²(ϕ₂)²(π)⁴(σ)²) ; tampon phosphate pH 12,0 (54,7 g Na₃PO₄ + 94,6 g Na₂HPO₄ pour 1 L) ; Vₐ ≈ 8,8 L ; pKₐ lus sur le diagramme E–pH (≈ 3,5 et 9,2) ; K°(HCN + HO⁻) = 10⁴·⁸ ; oxydation lente de CN⁻ par l'eau (K° ≈ 10¹⁰) ; titrage de CN⁻ par Ag⁺ (K° = 10¹⁵·⁸, point à ln C = –4,64, t ≈ 49 h) ; cinétique d'ordre 1, k₁ = (8 ± 1)·10⁻⁴ h⁻¹ à 50 °C, Eₐ ≈ 91 kJ·mol⁻¹ ; cyanuration de l'or (Au(I), oxydoréduction par O₂), adsorption exothermique (Van't Hoff), électrolyse à pH 14 (U ≈ 1,6 V théorique, 1,7 V appliquée ; dépôt d'or à la cathode d'acier, O₂ au plomb), durée ≈ 7,6 h pour 1,0 g d'or à 90 %.
- **Limites** : les figures 1 à 9 et schémas 1 à 8 étant des images non OCRisées, les questions qui en dépendent (notamment Q1–Q4, Q7–Q8, Q10, Q16–Q25) ont été traitées par la méthode et les réponses déductibles du texte ou de la structure connue de l'épothilone A ; les lectures graphiques (figure 6, figure 9) sont données à titre indicatif — le détail est dans la revue.
