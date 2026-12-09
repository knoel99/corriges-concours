# CCINP PC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2023 (épreuve PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, et **50 questions** au total.

**Découpage et notions mobilisées** :

- **Problème 1 — Synthèse de l'épothilone A (Q1–Q25)** : chimie organique de synthèse. Partie I : stéréochimie (règles CIP, descripteurs R/S et E/Z, dénombrement des stéréoisomères). Parties II–V : mécanismes réactionnels (réduction, oxydation, addition nucléophile, SN2, Wittig, aldolisation, ozonolyse, époxydation), spectroscopies (IR, RMN ¹H : déplacements, couplages ²J/³J), dérivatisation de Mosher, méthode SAMP de Corey–Enders, groupes protecteurs orthogonaux (silyle/benzyle), CCM, synthèse supportée sur résine, pouvoir rotatoire et excès énantiomérique.
- **Problème 2 — Le cyanure de potassium (Q26–Q50)** : cristallochimie (maille CFC, stœchiométrie), dissolution (produit de solubilité), chimie des solutions (solutions tampons, pKₐ, diagramme E–pH, constantes d'équilibre), cinétique (loi de vitesse, ordre, énergie d'activation, Arrhenius), et procédé industriel d'extraction de l'or (oxydoréduction, adsorption, Van't Hoff, électrolyse : courbes i–E, surpotentiels, bilan de matière).

**Difficulté et gestion du temps** : 4 h pour 50 questions (≈ 4–5 min par question en moyenne). Le problème 2 est largement calculatoire et autonome : beaucoup de points rapides en Q26–Q27, Q31–Q34, Q38–Q42, Q43–Q45, Q50. Dans le problème 1, ne pas bloquer sur les mécanismes lourds (Q10, Q16, Q21, Q23) : les gagner point par point. Questions abordables à ne pas manquer : Q2–Q4 (stéréochimie), Q6, Q9 (spectroscopies avec les tableaux de données), Q12 (pouvoir rotatoire), Q26–Q27, Q30–Q34, Q38–Q42, Q43–Q45, Q48, Q50.

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 9 et les schémas 1 à 8 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou de la chimie connue de l'épothilone A est indiquée ; les limites sont signalées dans la revue.

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

**Rappel de cours** : descripteurs stéréochimiques — règles de Cahn–Ingold–Prelog (priorités fondées sur Z, exploration sphère par sphère ; H dernier ; H à l'arrière, sens 1→2→3 horaire = R, antihoraire = S) ; descripteur E/Z d'une double liaison (priorités CIP de part et d'autre, groupes prioritaires du même côté = Z, opposés = E) ; un stéréoisomère de configuration correspond à chaque arrangement de n éléments stéréogènes indépendants : 2ⁿ (sauf forme méso).

### Q1
> [!INDICATION]
> Repérer sur la structure de l'épothilone A les cinq groupes entourés : chercher les hétéroatomes (O, N, S) et les insaturations du squelette.

> [!INDICATION]
> La double liaison C=C hors cycle est traitée séparément à la Q3 : elle n'est donc pas l'une des cinq familles entourées.

> [!INDICATION]
> Associer chaque hétéroatome à sa famille : deux O dans le cycle (lactone + époxyde), un O d'alcool, un C=O de cétone, un noyau thiazole (N et S).

#### Solution
Les cinq familles fonctionnelles entourées sur la figure 2 sont :

- **ester** (lactone du macrocycle à 16 chaînons) ;
- **cétone** (carbonyle du cycle) ;
- **alcool** (hydroxyle secondaire) ;
- **époxyde** (cycle oxirane) ;
- **hétérocycle aromatique** (noyau thiazole de la chaîne latérale).

> [!METHODE]
> Pour nommer des familles fonctionnelles sur une structure complexe : lister les hétéroatomes et leurs environnements (O dans C=O, C–O–C, C–O–H, époxyde ; N/S dans un cycle aromatique), puis les insaturations.

### Q2
> [!INDICATION]
> Appliquer les règles CIP au carbone 7 : classer les quatre substituants (le OH, le H, et les deux chemins du cycle) par Z puis sphère par sphère.

> [!INDICATION]
> Placer le H (priorité 4) à l'arrière et lire le sens 1 → 2 → 3.

#### Solution
Priorités au carbone 7 : 1 = –OH (O, Z = 8) ; 4 = –H ; les deux chemins carbonés du cycle sont départagés par exploration CIP (première différence de Z rencontrée dans les sphères suivantes). H à l'arrière, la lecture 1 → 2 → 3 est antihoraire :

$$\boxed{\text{carbone 7 de l'épothilone A naturelle : } S}$$

> [!PIEGE]
> Ne pas oublier que la priorité se lit sur les atomes directement liés d'abord (O > C > H), pas sur la taille du groupe.

### Q3
> [!INDICATION]
> Sur chaque carbone de la double liaison hors cycle, classer les deux substituants par CIP (chaîne du cycle vs méthyle d'un côté ; thiazole vs méthyle de l'autre).

> [!INDICATION]
> Comparer les positions des deux groupes prioritaires : même côté = Z, côtés opposés = E.

#### Solution
Côté macrocycle : la chaîne du cycle (C lié à C, C, H) prime sur CH₃ (H, H, H). Côté chaîne latérale : le carbone du thiazole (lié à N, S, C) prime sur CH₃. Groupes prioritaires de côtés opposés :

$$\boxed{\text{descripteur } E}$$

### Q4
> [!INDICATION]
> Lister tous les éléments stéréogènes : compter les atomes de carbone asymétriques (4 liaisons différentes) puis les doubles liaisons stéréogènes.

> [!INDICATION]
> Le nombre de stéréoisomères de configuration vaut 2ⁿ ; se demander s'il existe une forme méso (symétrie interne).

#### Solution
Éléments stéréogènes : **7 carbones asymétriques** (C3 et C7 des OH, C6 et C8 des méthyles, C12–C13 de l'époxyde, C15 de la chaîne thiazole) et **1 double liaison stéréogène** (E). Pas de symétrie interne, donc pas de forme méso :

$$\boxed{2^{7+1} = 256 \text{ stéréoisomères de configuration}}$$

> [!METHODE]
> Dénombrement : 2ⁿ avec n = nombre d'éléments stéréogènes indépendants ; méso seulement s'il y a un plan/centre de symétrie.

## Partie II — Synthèse du fragment I

**Rappel de cours** : réduction d'un ester par LiAlH₄ → alcool primaire (puis hydrolyse) ; oxydation ménagée d'un alcool primaire → aldéhyde (MnO₂, DMP, Swern), à contrôler pour éviter l'acide carboxylique. IR : ν(C=O) aldéhyde 1 720–1 740 cm⁻¹, abaissé à 1 660–1 705 cm⁻¹ par conjugaison. RMN ¹H : δ(CHO) = 9,1–10,3 ; protons éthyléniques 4,6–7,0 ; ³J trans = 12–18 Hz, ³J cis = 5–12 Hz, ²J gem ≈ < 3 Hz. Triphénylphosphine : P AX₃E₁ (pyramide trigonale), doublet non liant nucléophile → sel de phosphonium avec R–X. Organomagnésien allylique : addition nucléophile sur C=O puis hydrolyse → alcool ; réactifs achiraux → produit racémique (optiquement inactif).

### Q5
> [!INDICATION]
> 1 est un ester (éthoxycarbonyle) : 2 est obtenu par réduction complète ; quel hydrure réduit les esters en alcool primaire ?

> [!INDICATION]
> Pour 2 → 3, pourquoi « contrôlée » : quel risque courrait un oxydant trop fort sur un aldéhyde ?

> [!INDICATION]
> Le spectre IR de 3 (bande forte à 1 695 cm⁻¹, question suivante) oriente vers quelle fonction pour 3 ?

#### Solution
1 → 2 : réduction par **LiAlH₄** (THF) puis hydrolyse → alcool primaire 2. 2 → 3 : oxydation **contrôlée** (MnO₂, DMP ou Swern) → aldéhyde 3 ; le contrôle est nécessaire car l'aldéhyde, très réducteur, serait sur-oxydé en acide carboxylique.

### Q6
> [!INDICATION]
> 1 695 cm⁻¹, bande forte : consulter le tableau IR — quelle liaison C=O se situe dans 1 660 – 1 705 cm⁻¹, et pourquoi la conjugaison abaisse-t-elle la fréquence ?

#### Solution
Bande de la vibration d'élongation **ν(C=O) de l'aldéhyde conjugué** au noyau thiazole de 3 (plage 1 660 – 1 705 cm⁻¹, forte) :

$$\boxed{\nu(\mathrm{C=O}) \text{ aldéhyde conjugué de } 3 \approx 1\,695\ \mathrm{cm^{-1}}}$$

### Q7
> [!INDICATION]
> 4 provient de Ph₃P + un halogénure d'alkyle : c'est un sel de phosphonium. Où se situe la charge partielle positive (liaison C–P⁺ polarisée) ?

> [!INDICATION]
> VSEPR de P dans Ph₃P : compter liaisons et doublets. Pourquoi le doublet non liant rend-il P nucléophile ?
#### Solution
4 = sel de phosphonium $[\mathrm{Ph_3P{-}R}]^+\mathrm{X^-}$ ; site électrophile = **carbone α du P⁺** (liaison C–P⁺ polarisée, H acides) ; P aussi accepteur. P dans Ph₃P : **AX₃E₁**, **pyramide trigonale**. Nucléophilie = doublet non liant (HOMO) de P, qui attaque R–X par SN2.

### Q8
> [!INDICATION]
> Quels signaux RMN du produit (5,79–5,87 ; 5,02 ; 4,97 ppm) caractérisent un groupe allyle CH₂=CH–CH₂– ? 8 est donc l'organomagnésien de ce groupe.

> [!INDICATION]
> Mécanisme classique d'un organomagnésien sur un aldéhyde. Les réactifs sont-ils chiraux ? Que vaut le pouvoir rotatoire d'un racémique ?

#### Solution
8 = **bromure d'allylmagnésium** $\mathrm{CH_2=CH-CH_2MgBr}$. Mécanisme : attaque du carbanion allylique sur le C=O de 7 → alcoolate tétraédrique → hydrolyse → alcool homoallylique (fragment I). Réactifs achiraux → mélange **racémique**, **optiquement inactif** (α = 0).

> [!PIEGE]
> « Optiquement inactif » ne veut pas dire « achiral » : chaque molécule est chirale, mais le mélange racémique a un pouvoir rotatoire nul.

### Q9
> [!INDICATION]
> Faire correspondre chaque signal aux plages du tableau RMN : 9,57 ppm = CHO ; 5,79–5,87 = C=C–H ; 5,02 et 4,97 = CH₂= terminal.

> [!INDICATION]
> Pour les deux doublets du CH₂= : quelle plage de ³J correspond à 17,1 Hz (trans) et à 10,3 Hz (cis) ?

#### Solution
9,57 ppm (s, 1H) = H de l'**aldéhyde** de 7 (disparaît). 5,79–5,87 ppm (m, 1H) = H **vinylique interne** C=C–H. 5,02 ppm (d, J = 17,1 Hz) et 4,97 ppm (d, J = 10,3 Hz) = les deux H du **CH₂= terminal** (³J trans = 12–18 Hz ; ³J cis = 5–12 Hz). Le suivi de l'avancement se fait par l'intégration relative de ces signaux bien séparés.

### Q10
> [!INDICATION]
> 9 est le chlorure de l'acide de Mosher (MTPA-Cl) : réaction classique d'un alcool avec un chlorure d'acide → ester. Quels sont les atomes du carbonyle et le groupe partant ?

#### Solution
10a = ester de Mosher $\mathrm{R{-}O{-}C(=O){-}C(Ph)(CF_3)(OCH_3)}$. Mécanisme : addition nucléophile de ROH sur le carbonyle de 9, intermédiaire tétraédrique, départ de Cl⁻, déprotonation (base, ex. pyridine, piège HCl) → ester 10a.

### Q11
> [!INDICATION]
> 9 est chiral et énantiopur : que deviennent deux énantiomères après réaction avec une même molécule chirale énantiopure ?

> [!INDICATION]
> Pourquoi la RMN ¹H permet-elle alors de mesurer les proportions (propriétés physiques des diastéréoisomères ; réaction quantitative) ?

#### Solution
10a et 10b sont **diastéréoisomères** (et non énantiomères). Propriétés physiques différentes → signaux RMN distincts ; la réaction quantitative 1:1 conserve les rapports : l'intégration de signaux distincts (OCH₃ du MTPA, protons du fragment) donne les proportions du mélange énantiomérique initial.

> [!METHODE]
> Dérivatisation chirale = convertir un mélange d'énantiomères en mélange de diastéréoisomères, séparables/quantifiables par des méthodes physiques classiques (RMN, CCM, HPLC).

### Q12
> [!INDICATION]
> Rappeler la définition du pouvoir rotatoire spécifique [α] = α/(l·c) et celle de l'excès énantiomérique ee = (majoritaire – minoritaire)/total.

> [!INDICATION]
> Le pouvoir rotatoire du mélange vaut ee × [α] du composé pur (l'énantiomère a le [α] opposé).

#### Solution
ee = 98,5 – 1,5 = 97,0 % = 0,970. $[\alpha]_{\text{mélange}} = \alpha/(l\,c) \approx -20{,}2\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}$.

$$\boxed{[\alpha]_D^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

> [!PIEGE]
> Ne pas diviser par la fraction massique du majoritaire (0,985) mais par l'excès énantiomérique (0,970) : la fraction d'énantiomère "utile" est (0,985 – 0,015).

## Partie III — Synthèse du fragment II

**Rappel de cours** : réactivité relative des carbonyles (aldéhyde > cétone : encombrement et polarisation) ; silylation d'un alcool (SN sur Si) et groupes partants (triflate ≫ chlorure, cf. pKₐ des acides conjugués : base plus faible = meilleur groupe partant) ; ozonolyse d'une alcène → deux carbonylés, avec augmentation du n.o. de +2 par carbone de la double liaison.

### Q13
> [!INDICATION]
> 11 est un β-cétoaldéhyde : comparer l'électrophilie des deux carbonyles (encombrement, polarisation, conjugaison).

#### Solution
L'allylborane attaque le carbonyle le plus électrophile, l'**aldéhyde** (moins encombré, C=O plus polarisé ; la cétone est moins réactive) : addition 1,2 chimiosélective sur CHO → alcool allylique 12, cétone intacte.

### Q14
> [!INDICATION]
> 13a = TBS–OTf, 13b = TBS–Cl. Comparer les groupes partants –OSO₂CF₃ et –Cl via les pKₐ donnés (CF₃SO₃H : –14,7 ; HCl : –5,9).

> [!INDICATION]
> Rappel : plus l'acide conjugué du groupe partant est fort (pKₐ faible), plus le groupe partant est bon.

#### Solution
CF₃SO₃H (pKₐ = –14,7) est bien plus fort que HCl (–5,9) : CF₃SO₃⁻ est une base beaucoup plus faible que Cl⁻ (charge délocalisée sur SO₃, effet –I de CF₃), donc **meilleur groupe partant** → substitution sur le silicium beaucoup plus rapide avec 13a :

$$\boxed{\text{silylation plus rapide avec le triflate 13a}}$$

### Q15
> [!INDICATION]
> 14 → 15 + 16 coupe la double liaison en deux carbonylés : reconnaître une ozonolyse. Calculer le n.o. de chaque carbone de la C=C avant/après.

> [!INDICATION]
> Rappel : dans un composé organique, C–H compte –1, C–C compte 0, C=O compte +2 pour le carbone.

#### Solution
Ozonolyse. Avant : n.o. = –1 (=CH–) ou 0 (=C⟨) ; après : +1 (aldéhyde) ou +2 (cétone). Chaque carbone gagne **+2** ; la réaction consomme O₃ (oxydant) :

$$\boxed{\Delta n.o. = +2 \text{ par carbone, transformation oxydante}}$$

## Partie IV — Synthèse du fragment III

**Rappel de cours** : méthode SAMP de Corey–Enders (hydrazone chirale → LDA → azaénolate E → alkylation → ozonolyse régénérant le carbonyle) ; aldolisation (énolate + aldéhyde → β-hydroxycarbonylé) ; CCM sur SiO₂ (les composés polaires migrent moins, Rf faible) ; protections orthogonales (éther de benzyle clivé par H₂/Pd, éther de silyle clivé par F⁻).

### Q16
> [!INDICATION]
> Le document 1 décrit la séquence complète : condensation avec la SAMP, déprotonation par LDA, alkylation par R₃X, ozonolyse. Quels composés A–E jouent le rôle de l'aldéhyde et de l'halogénure ?

> [!INDICATION]
> Représenter chaque intermédiaire : hydrazone, azaénolate E, hydrazone alkylée, puis 17 après ozonolyse.

#### Solution
Séquence : R–CHO + (S)-SAMP → **hydrazone chirale** ; LDA (basse température) → **azaénolate E** ; R₃X (SN2) → **hydrazone α-alkylée** ; ozonolyse (O₃ puis Me₂S) → **aldéhyde α-alkylé chiral 17** (+ régénération de la SAMP). La stéréosélectivité vient de la SAMP et de la configuration E de l'azaénolate.

### Q17
> [!INDICATION]
> 17 → 18 ressemble à une aldolisation : qui forme l'énolate, qui attaque qui ?

#### Solution
Base (LDA) → énolate de la cétone/ester ; attaque nucléophile du C=O de 17 → alcoolate ; protonation → **β-hydroxycarbonylé 18**.

### Q18
> [!INDICATION]
> Sur SiO₂ polaire, quel composé migre le moins : l'aldéhyde 17 ou l'alcool 18 ? Penser aux liaisons hydrogène avec les silanols.

> [!INDICATION]
> Comment évolue la plaque quand la réaction avance : quelle tâche disparaît, à quel moment la réaction est-elle totale ?

#### Solution
Tâche haute (Rf élevé) = **17** (moins polaire) ; tâche basse = **18** (alcool, retenu par la silice). La tâche de 17 diminue ; réaction **totale quand elle a disparu** (lu sur la figure 6 ≈ 20 min — image, valeur indicative).

### Q19
> [!INDICATION]
> Document 2 : les deux protections sont orthogonales (H₂/Pd coupe Bn pas Si ; F⁻ coupe Si pas Bn). Sur quel alcool la silylation est-elle sélective ?

> [!INDICATION]
> Si l'on débenzylait d'abord, que deviendrait la sélectivité de la silylation ?

#### Solution
Silylation d'abord sur l'OH libre (l'autre étant sous forme d'éther de benzyle, inerte), puis débenzylation (H₂/Pd) libérant l'autre OH sans toucher au silyle : l'orthogonalité rend l'ordre compatible, et la sélectivité impose cet ordre (débenzylation d'abord → diol → silylation non sélective).

### Q20
> [!INDICATION]
> Lecture du schéma 6 : 21 (alcool) est d'abord converti en alcoolate [22] par une base forte (NaH/Na). Quel gaz se dégage lors de la formation d'un alcoolate par NaH ?

#### Solution
[22] = **alcoolate R–O⁻ M⁺** ; la formation par NaH (ou Na) libère du **dihydrogène H₂** (gaz) :

$$\boxed{\text{gaz : } \mathrm{H_2}}$$

### Q21
> [!INDICATION]
> La résine (polystyrène réticulé inerte) porte des groupes réactifs de type chlorure de sulfonyle. Quel type de liaison se forme entre l'alcoolate [22] et la résine ?

> [!INDICATION]
> Mécanisme : attaque nucléophile de R–O⁻ sur le soufre, départ de Cl⁻ → ester sulfonique supporté 23.

#### Solution
23 = **ester sulfonique fixé sur la résine** (résine–SO₃–R). Mécanisme : attaque de R–O⁻ sur S du –SO₂Cl de la résine (intermédiaire pentacoordonné), départ de Cl⁻, déprotonation → greffage + HCl libéré.

### Q22
> [!INDICATION]
> Pour passer d'un sulfonate à un iodure : quel réactif classique déplace les sulfonates (et les chlorures) par I⁻ ?

> [!INDICATION]
> Écrire la SN2 : I⁻ attaque le carbone, le sulfonate part ; quel produit est libéré en solution ?

#### Solution
NaI dans l'acétone : **SN2** de I⁻ sur le carbone portant –OSO₂–résine (bon groupe partant) → libération de **24 = R–I** en solution et régénération de la résine (résine–SO₃⁻). Intermédiaire : [I···CH₂···OSO₂–résine]‡.

## Partie V — Accès à l'épothilone A

**Rappel de cours** : formation d'un énolate par LDA (pKₐ de l'α-H d'une cétone/ester ≈ 20–22 ; pKₐ d'un alcool ≈ 16–18 ; pKₐ de la LDA ≈ 36) ; alkylation d'un énolate par un iodure primaire (SN2) ; estérification d'alcools encombrés (Yamaguchi, Mitsunobu, haute dilution) ; époxydation d'un alcène par un peracide ; formules brutes et masse molaire pour identifier un sous-produit.

### Q23
> [!INDICATION]
> Pourquoi 2 équivalents de LDA : compter les hydrogènes acides du substrat (OH et H en α du carbonyle) et les pKₐ.

> [!INDICATION]
> Mécanisme de 26 : l'énolate attaque quel carbone de l'iodure 24, et pourquoi SN2 ?

#### Solution
[25] = **dianion** (alcoolate + énolate) : 1er eq LDA déprotonne l'OH (pKₐ ≈ 16–18), 2e déprotonne le C α (pKₐ ≈ 20–22) → conversion totale en [25]. Mécanisme : attaque SN2 du carbone de l'énolate sur le C–I de 24 (I⁻ bon groupe partant) → couplage C–C → 26.

### Q24
> [!INDICATION]
> Alcool encombré + acide carboxylique → ester : quelles conditions classiques pour les alcools encombrés (activation forte de l'acide, haute dilution ; ou Mitsunobu) ?

#### Solution
Conditions de **Yamaguchi** (chlorure de 2,4,6-trichlorobenzoyle, Et₃N, puis DMAP, **haute dilution**) ou estérification de **Mitsunobu** (PPh₃ + DEAD/DIAD) : adaptées à l'alcool encombré de 26 pour former 27 avec un bon rendement.

### Q25
> [!INDICATION]
> 28 → épothilone A ajoute un atome d'oxygène sur une insaturation sans changer le nombre de H : penser époxydation par un peracide.

> [!INDICATION]
> Le sous-produit C₂₆H₃₉NO₇S = épothilone A (C₂₆H₃₉NO₆S) + 1 O : où le peracide peut-il oxyder en plus de l'alcène (quel hétéroatome du thiazole) ?

#### Solution
Réactif : **peracide (mCPBA)** → époxydation de la C=C de 28. Sous-produit minoritaire C₂₆H₃₉NO₇S = **N-oxyde du thiazole de l'épothilone A** (le peracide oxyde lentement le thiazole en N-oxyde, +1 O sans changer H).

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

**Rappel de cours** : maille CFC (8 sommets × 1/8 + 6 faces × 1/2 = 4 motifs ; sites octaédriques = centre + 12 milieux d'arêtes × 1/4 = 4) ; dissolution et produit de solubilité (s = √K_s pour un sel 1:1) ; modèle des OM d'une diatomique à 10 électrons de valence (CN⁻, comme N₂ : σ2s, σ*2s, π2p ×2, σ2p, puis π*, σ* ; indice de liaison 3) ; solution tampon (acide faible + base conjuguée, pH ≈ pKₐ ± 1, Henderson–Hasselbalch) ; diagramme E–pH (frontière acido-basique verticale à pH = pKₐ ; domaine de stabilité de l'eau entre les deux droites pointillées) ; cinétique (loi de vitesse, ordre, intégration, Arrhenius).

### Q26
> [!INDICATION]
> CN⁻ en CFC, K⁺ dans tous les sites octaédriques : compter les motifs par maille (sommets, faces, centre, arêtes).

#### Solution
CN⁻ : $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ ; K⁺ : $1 + 12 \times \frac{1}{4} = 4$.

$$\boxed{Z = 4\ \text{KCN par maille : stœchiométrie KCN vérifiée}}$$

### Q27
> [!INDICATION]
> Écrire la dissolution KCN(s) = K⁺ + CN⁻ et exprimer K_s avec pK_s = –2,08. En négligeant la basicité de CN⁻, quelle relation lie la solubilité s à K_s ?

#### Solution
$K_s = 10^{2{,}08} \approx 1{,}2\cdot 10^{2}$ ; $s^2 = K_s$ :

$$\boxed{s = 10^{1{,}04} \approx 11\ \mathrm{mol\cdot L^{-1}}}$$

(soit environ 7·10² g·L⁻¹ avec M(KCN) = 65,1 g·mol⁻¹). Solubilité très supérieure à 1 mol·L⁻¹ : KCN est bien « très soluble dans l'eau ».

### Q28
> [!INDICATION]
> CN⁻ a 10 électrons de valence : remplir les niveaux de la figure 7 et repérer les dégénérescences (π = 2px/2py). Associer chaque niveau à son type σ/π et son caractère.

#### Solution
Par énergie croissante : ϕ₁ σ(2s) liant ; ϕ₂ σ*(2s) antiliant ; ϕ₃/ϕ₄ π(2px, 2py) liant ; ϕ₅ σ(2pz) liant ; ϕ₆/ϕ₇ π* antiliant ; ϕ₈ σ*(2pz) antiliant. Les surfaces a–f de la figure 8 se lisent dans cet ordre (ϕ₁ : lobes fondus ; π : un plan nodal contenant l'axe ; π*/σ* : nœud entre atomes). (Figure 8 image : classification déduite de la figure 7.)

### Q29
> [!INDICATION]
> Remplir les 10 électrons sur les niveaux de Q28 ; calculer l'indice de liaison (liants – antiliants)/2.

> [!INDICATION]
> Lewis de CN⁻ : où placer le doublet et la charge formelle (C moins électronégatif que N) ? Confronter avec la HOMO du modèle OM.

#### Solution
$$\boxed{(\phi_1)^2(\phi_2)^2(\phi_3)^2(\phi_4)^2(\phi_5)^2}$$

d'où un **indice de liaison de 3**. Lewis $[:\mathrm{C}{\equiv}\mathrm{N}:]^-$ (triple liaison, doublet et charge –1 sur C). Le modèle OM confirme la liaison triple ; sa HOMO ϕ₅ (σ, plutôt sur C) correspond au doublet de Lewis porté par C.

### Q30
> [!INDICATION]
> Quelles sont les deux espèces d'un tampon acide-base, et pourquoi le pH résiste-t-il aux ajouts d'acide/base et à la dilution ?

#### Solution
Mélange **acide faible + base conjuguée en proportions comparables** ; pH ≈ pKₐ ± 1 ; le pH varie très peu lors d'ajouts modérés d'acide/base ou d'une dilution.

### Q31
> [!INDICATION]
> À pH = 12,0, quel couple phosphoré a un pKₐ proche (7,2 ou 12,3) ? Appliquer Henderson–Hasselbalch avec la concentration totale 1,0 mol·L⁻¹.

> [!INDICATION]
> Retrouver les masses des solides Na₃PO₄ et Na₂HPO₄ à partir des concentrations et des masses molaires ; décrire le protocole (dissolution, fiole jaugée 1,0 L).

#### Solution
Couple HPO₄²⁻/PO₄³⁻ (pKₐ₂ = 12,3) : $r = 10^{12{,}0-12{,}3} \approx 0{,}501$ → $[\mathrm{PO_4^{3-}}] = 0{,}334$ mol·L⁻¹, $[\mathrm{HPO_4^{2-}}] = 0{,}666$ mol·L⁻¹.

$$\boxed{m(\mathrm{Na_3PO_4}) \approx 54{,}7\ \mathrm{g}}$$

$$\boxed{m(\mathrm{Na_2HPO_4}) \approx 94{,}6\ \mathrm{g}}$$

Protocole : dissoudre ces deux solides dans ~800 mL d'eau distillée, jauger à 1,00 L. pH = 12,0 ∈ [11,3 ; 13,3] : tampon efficace.

> [!PIEGE]
> Ne pas utiliser NaH₂PO₄ ici : le pH visé est loin de pKₐ₁ = 7,2.

### Q32
> [!INDICATION]
> Écrire le bilan de matière de HCN + HO⁻ = H₂O + CN⁻ (quantitative, 1:1) pour 1,00 kg de KCN : calculer n(KCN) avec M = 65,1 g·mol⁻¹, puis Vₐ = n/Cₐ.

#### Solution
$n \approx 15{,}4$ mol ($n = 1000/65{,}1$) ; $n(\mathrm{HCN}) = 15{,}4$ mol.

$$\boxed{V_a = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}}$$

### Q33
> [!INDICATION]
> Sur un diagramme E–pH, une frontière sans échange d'électrons (acido-basique) est verticale : à quelle condition de concentrations, et à quel pH ?

#### Solution
Frontière verticale à pH = pKₐ (égalité des concentrations à la frontière, convention C_tracé). Lecture figure 9 :

$$\boxed{pK_a(\mathrm{HOCN/CNO^-}) \approx 3{,}5}$$

$$\boxed{pK_a(\mathrm{HCN/CN^-}) \approx 9{,}2}$$

### Q34
> [!INDICATION]
> Exprimer la constante de HCN + HO⁻ = H₂O + CN⁻ à partir de Kₐ(HCN) et Kₑ. Que vaut [HO⁻] à pH 12, et le rapport [CN⁻]/[HCN] à l'équilibre ?

#### Solution
constante $K^\circ = K_a/K_e \approx 6\cdot 10^{4} \gg 10^{4}$. À pH 12 : $[\mathrm{HO^-}] = 10^{-2}$ mol·L⁻¹ et $\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = K^\circ[\mathrm{HO^-}] \approx 6\cdot 10^{2} \gg 1$ : transformation **quantitative**.

### Q35
> [!INDICATION]
> En milieu basique désaéré, le seul oxydant possible est l'eau : sur la figure 9, le domaine de CN⁻ chevauche-t-il le domaine de réduction de l'eau (H₂) ?

> [!INDICATION]
> Écrire la demi-équation d'oxydation de CN⁻ en CNO⁻ et celle de réduction de l'eau ; sommer. Estimer K° à pH 13,3 par log K° = nΔE/0,06 avec les E lus sur la figure.

#### Solution
Oui : à pH ≈ 13,3, CN⁻ est dans le domaine de H₂ → réaction possible :

$$\boxed{\mathrm{CN^- + H_2O = CNO^- + H_2(g)}}$$

$E(\mathrm{H_2O/H_2}) = -0{,}06 \times 13{,}3 \approx -0{,}78$ V ; frontière CNO⁻/CN⁻ lue ≈ –0,5 V ; $\Delta E \approx 0{,}3$ V, n = 2 :

$$\log K^\circ = \frac{n\,\Delta E}{0{,}06} \approx 10$$

$$\boxed{K^\circ \approx 10^{10} \gg 1}$$

Conclusion : réaction très favorisée thermodynamiquement mais **lente** cinétiquement (d'où l'étude cinétique). (Valeurs lues approximativement sur la figure 9.)

### Q36
> [!INDICATION]
> La réaction étudiée est lente mais non négligeable sur la durée d'un titrage : que faire de l'échantillon prélevé pour figer [CN⁻] à l'instant t ?

#### Solution
**Trempe thermique** : refroidir brutalement l'échantillon (bain d'eau glacée) et diluer dans l'eau froide, pour bloquer la réaction pendant le titrage.

### Q37
> [!INDICATION]
> Quels électrodes pour suivre [Ag⁺] ? (fil d'argent indicatrice, ECS de référence, millivoltmètre). Pourquoi le potentiel varie-t-il brutalement à l'équivalence ?

#### Solution
Montage : burette d'AgNO₃, bécher agité, **fil d'argent** (indicatrice, $E = E^\circ + 0{,}06\log[\mathrm{Ag^+}]$), **ECS** (référence), millivoltmètre. Tant que CN⁻ reste, [Ag⁺] est fixée par K_s(AgCN) ; à l'équivalence, [Ag⁺] explose → saut de potentiel.

### Q38
> [!INDICATION]
> Écrire la réaction de précipitation Ag⁺ + CN⁻ = AgCN(s) ; exprimer K° avec pK_s(AgCN) = 15,8. Que faut-il pour qu'un titrage soit possible (K° ≫ 10⁴) ?

#### Solution
$$\mathrm{Ag^+ + CN^- = AgCN(s)}$$

$$K^\circ = \frac{1}{K_s} \approx 6\cdot 10^{15} \gg 10^{4}$$

Réaction quantitative : titrage possible, saut de potentiel net.

### Q39
> [!INDICATION]
> À l'équivalence, C(t)·V′ = C_Ag·V_Ag,éq : calculer C(t), puis ln C(t), puis t par la droite de régression de la figure 10.

#### Solution
$C(t) \approx 9{,}62\cdot 10^{-3}$ mol·L⁻¹ ($C(t) = C_{Ag}V_{Ag,éq}/V'$) ; $\ln C \approx -4{,}644$ ; $t \approx 49$ h. Coordonnées du point expérimental : $t \approx 49$ h et $\ln C \approx -4{,}64$.

### Q40
> [!INDICATION]
> Autre méthode physique utilisant les conductivités molaires ioniques fournies : la conductimétrie. Quelles espèces remplacent quelles espèces avant l'équivalence, et après ?

#### Solution
**Conductimétrie** : avant l'équivalence, Ag⁺ + CN⁻ → AgCN(s) remplace CN⁻ (λ = 7,8) par NO₃⁻ (7,1) → σ diminue faiblement ; après l'équivalence, Ag⁺ (6,2) et NO₃⁻ (7,1) s'accumulent → σ augmente. Courbe en V, minimum à l'équivalence → [CN⁻] de l'échantillon.

### Q41
> [!INDICATION]
> Si v = k₁[CN⁻]^a avec a = 1, ln C(t) est affine : que donne la pente ? Que vaut l'ordonnée à l'origine (cohérence avec C₀ = 10⁻² mol·L⁻¹) ?

> [!INDICATION]
> Estimer l'incertitude sur la pente à partir de la dispersion des points (barres d'erreurs) et de la durée 50 h.

#### Solution
La droite $\ln C = -0{,}0008\,t - 4{,}6046$ impose **a = 1** ; pente = –k₁ → $k_1 = 8\cdot 10^{-4}$ h⁻¹ ; $C_0 = e^{-4{,}6046} \approx 1{,}00\cdot 10^{-2}$ mol·L⁻¹ ✓. Dispersion ±0,005 sur ln C pour Δt = 50 h → u(pente) ≈ 1·10⁻⁴ h⁻¹ :

$$\boxed{k_1(50\ °C) = (8 \pm 1)\cdot 10^{-4}\ \mathrm{h^{-1}}}$$

### Q42
> [!INDICATION]
> Loi d'Arrhenius : ln k₁ = ln A – Eₐ/(RT). Tracer ln k₁ en fonction de 1/T (T = θ + 273) avec les 3 points du tableau 1 ; la pente vaut –Eₐ/R.

#### Solution
Points (10³/T ; ln k₁) : (2,898 ; –4,48), (2,825 ; –3,99), (2,717 ; –2,54). Régression : pente ≈ –1,10·10⁴ K = –Eₐ/R :

$$\boxed{E_a \approx 1{,}10\cdot 10^{4} \times 8{,}31 \approx 9{,}1\cdot 10^{4}\ \mathrm{J\cdot mol^{-1}} \approx 91\ \mathrm{kJ\cdot mol^{-1}}}$$

## Partie II — Extraction de l'or par cyanuration

**Rappel de cours** : nombre d'oxydation dans un complexe (x + somme des ligands = charge) ; oxydoréduction (un élément oxydé, un autre réduit) ; Van't Hoff (dlnK/dT = ΔH°/RT² : K diminue avec T si ΔH° < 0) ; électrolyse (anode = oxydation, cathode = réduction ; E à pH 14 : E = E° – 0,06 pH pour les couples avec H⁺/HO⁻ ; surpotentiels ; U = E_anode – E_cathode + chute ohmique) ; bilan de matière en électrolyse (Q = nF = I·t).

### II.1 — Cyanuration de l'or

### Q43
> [!INDICATION]
> Dans [Au(CN)₂]⁻, CN⁻ vaut –1 et la charge totale –1 : écrire x + 2(–1) = –1.

#### Solution
$$\boxed{\text{n.o. de Au dans } [\mathrm{Au(CN)_2}]^- : +\mathrm{I}}$$

### Q44
> [!INDICATION]
> Quels éléments changent de nombre d'oxydation dans 4 Au + 8 CN⁻ + O₂ + 2 H₂O = 4 [Au(CN)₂]⁻ + 4 HO⁻ ?

#### Solution
**Oxydoréduction** : Au(0) → Au(I) (oxydé) ; O₂(0) → O(–II) dans HO⁻ (réduit). L'oxygène dissous est l'oxydant.

### II.2 — Adsorption par le charbon actif

### Q45
> [!INDICATION]
> Δ_adsH° < 0 (exothermique) : quel est le signe de dlnK/dT (Van't Hoff) ? Dans quel sens évolue K avec T ?

> [!INDICATION]
> Relier aux deux températures du procédé : 0 °C (adsorption) et 80 °C (désorption dans l'eau chaude).

#### Solution
Van't Hoff : $\frac{d\ln K}{dT} = \frac{\Delta_{ads}H^\circ}{RT^2} < 0$ → K **diminue** quand T augmente. À 0 °C, K grand → **adsorption** du complexe sur le charbon ; à 80 °C, K petit → **désorption** dans l'eau chaude, filtrat enrichi en or.

### II.3 — Électrolyse permettant d'obtenir l'or métallique

### Q46
> [!INDICATION]
> Schéma : générateur, deux électrodes (Pb anode +, laine d'acier cathode –) plongées dans le filtrat à pH 14 ; sens des électrons dans le circuit extérieur (anode → cathode).

#### Solution
```text
        générateur (U = 1,7 V, I = 20 mA)
   + ───────────┬──────────────┬───────────
                │              │
             [Pb] anode     [laine d'acier] cathode
                │   filtrat pH 14    │
   - ───────────┴──────────────┴───────────
   e⁻ : anode → cathode dans le circuit extérieur ; anions → anode, cations → cathode en solution
```

### Q47
> [!INDICATION]
> À la cathode, quelles réductions sont possibles parmi les couples donnés (complexe Au(I)/Au et eau/H₂ à pH 14) ? À l'anode, quelle oxydation (O₂/H₂O) ?

#### Solution
Cathode : $\mathrm{[Au(CN)_2]^- + e^- = Au + 2\,CN^-}$ et $\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,HO^-}$. Anode : $\mathrm{4\,HO^- = O_2 + 2\,H_2O + 4\,e^-}$.

### Q48
> [!INDICATION]
> Calculer E(O₂/H₂O) à pH 14 (E° – 0,06×14) et ajouter le surpotentiel sur plomb ; comparer avec E([Au(CN)₂]−/Au) = –0,60 V et la réduction de l'eau sur acier (–0,84 V – 0,4 V). Quelle réaction à chaque électrode, et quelle tension minimale U = E_a – E_c ?

#### Solution
$E(\mathrm{O_2/H_2O})_{pH\,14} \approx +0{,}39$ V ; anode Pb : +0,39 + 0,6 = **+0,99 V** (O₂). Cathode acier : dépôt d'Au à **–0,60 V** (avant H₂ à –1,24 V). U_min = 0,99 – (–0,60) = 1,59 V ≈ 1,6 V ; la tension appliquée **1,7 V** (> 1,6 V + chute ohmique) assure l'électrolyse à 20 mA.

> [!METHODE]
> Électrolyse : choisir à chaque électrode la réaction de potentiel (avec surpotentiel) le plus favorable ; U_min = E_a – E_c.

### Q49
> [!INDICATION]
> Comparer surface développée (laine vs plaque) et densité de courant ; comparer les surpotentiels O₂ sur Pb (+0,6 V) et sur acier (+1,0 V).

#### Solution
Laine d'acier = grande surface → densité de courant faible → dépôt d'or favorisé, H₂ défavorisé (surpotentiel –0,4 V sur acier) ; la laine retient le dépôt. Plomb à l'anode : surpotentiel O₂ plus faible (+0,6 vs +1,0 V) → potentiel d'anode 0,99 V au lieu de 1,39 V (tension de cellule plus faible), et le plomb résiste mieux à l'oxydation anodique en milieu basique.

### Q50
> [!INDICATION]
> Bilan : n(Au) = m/M ; 1 électron par Au (Au(I) + e⁻ → Au) ; rendement 90 % → Q = nF/0,90 ; t = Q/I.

#### Solution
$n = \frac{1{,}0}{197{,}0} \approx 5{,}08\cdot 10^{-3}$ mol ; $Q = \frac{nF}{0{,}90} \approx 5{,}44\cdot 10^{2}$ C ; $t = Q/I$ :

$$\boxed{t \approx 2{,}7\cdot 10^{4}\ \mathrm{s} \ \text{(soit environ } 7{,}6\ \mathrm{h})}$$

> [!PIEGE]
> Ne pas oublier le rendement de 90 % au numérateur (charge réellement nécessaire = nF/0,90), et 1 électron par atome d'or (Au est +I dans le complexe).

## Bilan

**Méthodes à retenir** :

- Stéréochimie : règles CIP (R/S, E/Z), dénombrement 2ⁿ des stéréoisomères de configuration, méso seulement avec symétrie interne (Q1–Q4).
- Chimie organique de synthèse : réduction ester → alcool (LiAlH₄), oxydation contrôlée → aldéhyde ; addition nucléophile d'organométalliques (racémique si réactifs achiraux) ; SN2 (halogénures, sulfonates, iodure) ; aldolisation ; ozonolyse (+2 n.o. par carbone) ; époxydation (peracide) ; groupes protecteurs orthogonaux ; CCM (polarité/Rf) ; Corey–Enders (SAMP) ; Mosher (diastéréoisomères) ; pouvoir rotatoire et ee ([α] = α/(l·c·ee)) (Q5–Q25).
- Spectroscopies : IR (ν(C=O) selon conjugaison), RMN ¹H (δ caractéristiques, ³J trans/cis des alcènes) avec les tableaux de données (Q6, Q9).
- Chimie des solutions : maille CFC (Z = 4) ; solubilité s = √K_s ; OM de CN⁻ (liaison triple) ; tampon (Henderson–Hasselbalch, pH ≈ pKₐ ± 1) ; diagramme E–pH (frontières verticales à pH = pKₐ ; superposition des domaines = réaction possible) ; constantes d'équilibre K° = 10^{ΔpKₐ} ou 10^{nΔE/0,06} (Q26–Q35).
- Cinétique : loi de vitesse, ordre (affinité de ln C), Arrhenius (pente de ln k vs 1/T = –Eₐ/R) ; trempe, titrage (K° ≫ 10⁴), conductimétrie (Q36–Q42).
- Électrochimie et procédé : n.o. dans un complexe ; oxydoréduction ; Van't Hoff (exothermique → K↓ quand T↑) ; électrolyse (E à pH 14, surpotentiels, U = E_a – E_c, réactions choisies aux électrodes) ; bilan Q = nF = I·t avec rendement (Q43–Q50).

**Pré-requis à revoir** : règles CIP et stéréochimie ; mécanismes réactionnels de base (SN2, addition nucléophile, aldol) ; spectroscopies IR/RMN ; cristallochimie (maille CFC) ; acide-base et tampons ; diagrammes E–pH ; cinétique formelle et Arrhenius ; électrochimie (Nernst, surpotentiels, électrolyse).

**Questions classiques transposables** : Q2–Q4 (stéréochimie), Q9 (RMN alcène), Q12 (pouvoir rotatoire/ee), Q27 (solubilité), Q31 (tampon), Q33–Q35 (pKₐ et E–pH), Q38–Q41 (titrage, ordre, k₁), Q42 (Eₐ), Q45 (Van't Hoff), Q48–Q50 (électrolyse, bilan).

**Limites** : figures 1 à 9 et schémas 1 à 8 en images non OCRisées → méthodes données et réponses déductibles du texte ; lectures graphiques (figures 6, 9, 10) indicatives — détail dans la revue.

#### Compléments de cours — Problème 1 (chimie organique de synthèse)

**Stéréochimie.** Règles de Cahn–Ingold–Prelog : on classe les quatre substituants d'un carbone asymétrique par numéro atomique Z décroissant (à égalité, on explore la sphère suivante, atome par atome, jusqu'à la première différence) ; le groupe de priorité 4 (souvent H) étant placé à l'arrière, le sens 1 → 2 → 3 horaire donne R, antihoraire S. Pour une double liaison, on applique CIP de chaque côté ; groupes prioritaires du même côté = Z, opposés = E. Le nombre de stéréoisomères de configuration vaut 2ⁿ (n = éléments stéréogènes indépendants), réduit par les formes méso éventuelles (symétrie interne).

**Mécanismes usuels.** Addition nucléophile d'un organomagnésien (ou d'un allylborane) sur un aldéhyde : attaque du carbanion sur le carbone carbonyle, alcoolate tétraédrique, protonation lors de l'hydrolyse → alcool. SN2 : attaque nucléophile en anti du groupe partant (halogène, sulfonate), inversion de configuration au carbone. Aldolisation : énolate formé par une base forte (LDA), attaque d'un aldéhyde, protonation → β-hydroxycarbonylé. Ozonolyse : coupure oxydante d'une C=C en deux carbonylés, chaque carbone de la double liaison voyant son n.o. augmenter de +2. Époxydation d'un alcène par un peracide.

**Spectroscopies (avec les tableaux de données du sujet).** IR : ν(C=O) ≈ 1 720–1 740 cm⁻¹ (aldéhyde), abaissé à 1 660–1 705 cm⁻¹ par conjugaison. RMN ¹H : δ(CHO) = 9,1–10,3 ; C=C–H = 4,6–7,0 ; C=C–CH = 1,6–2,3 ; –CH–O– = 3,5–4,8 ; couplages des protons éthyléniques : ³J trans = 12–18 Hz, ³J cis = 5–12 Hz, ²J gem < 3 Hz.

**Chimie analytique et stéréochimie préparative.** Dérivatisation de Mosher : un réactif chiral énantiopur transforme un mélange d'énantiomères en diastéréoisomères, quantifiables par RMN (déplacements chimiques différents). Pouvoir rotatoire : [α] = α/(l·c) (l en dm, c en g·mL⁻¹) ; pour un mélange, α = ee × l × c × [α]_pur avec ee = (fraction majoritaire – fraction minoritaire).

**Groupes protecteurs et chromatographie.** Éther de benzyle (clivé par H₂/Pd) et éther de silyle (clivé par F⁻) sont orthogonaux : on choisit l'ordre des déprotections pour ne garder qu'un alcool libre à chaque étape. CCM sur SiO₂ : les composés polaires (liaisons H avec les silanols) ont un Rf faible ; les composés UV-actifs sont révélés à la lampe UV.

#### Compléments de cours — Problème 2 (chimie des solutions, cinétique, électrochimie)

**Cristallochimie et dissolution.** Maille CFC : 4 motifs par maille (8 sommets × 1/8 + 6 faces × 1/2) ; les sites octaédriques (centre + 12 arêtes × 1/4) forment aussi 4 sites par maille. Dissolution d'un sel 1:1 : K_s = s² en négligeant les réactions acido-basiques des ions (ici la basicité de CN⁻).

**Orbitales moléculaires de CN⁻.** 10 électrons de valence (4 + 5 + 1) comme N₂ : (σ2s)²(σ*2s)²(π2p)⁴(σ2p)² ; indice de liaison 3 (liaison triple), HOMO σ (doublet plutôt sur C), LUMO π* — cohérent avec la structure de Lewis [:C≡N:]⁻.

**Solutions tampons.** pH = pKₐ + log([base]/[acide]) (Henderson–Hasselbalch) ; zone d'efficacité pKₐ ± 1 ; un tampon résiste aux ajouts modérés d'acide/base et à la dilution. Préparation à partir des solides NaH₂PO₄/Na₂HPO₄/Na₃PO₄ en visant le couple de pKₐ le plus proche du pH désiré.

**Diagrammes E–pH.** Frontière acido-basique (pas d'échange d'électrons) = verticale à pH = pKₐ (égalité des concentrations à la frontière, convention C_tracé). Frontière redox = droite de pente –0,06·(m/n)·pH (m H⁺, n e⁻). Un domaine chevauchant celui de l'eau (entre les droites pointillées H₂O/H₂ et O₂/H₂O) indique une réaction possible avec l'eau. Constantes d'équilibre : K° = 10^(ΔpKₐ) pour une acido-basique ; log K° = n·ΔE/0,06 à 298 K pour une redox.

**Cinétique formelle.** v = –d[CN⁻]/dt = k₁[CN⁻]^a ; si a = 1, ln C = ln C₀ – k₁t (droite de pente –k₁, ordonnée à l'origine donnant C₀). Loi d'Arrhenius : ln k = ln A – Eₐ/(RT), donc la pente de ln k en fonction de 1/T vaut –Eₐ/R. Suivi d'une réaction lente : prélèvements, trempe (refroidissement brutal), titrage (réaction de titrage de constante K° ≫ 10⁴, repérée par potentiométrie ou conductimétrie).

**Électrolyse.** À pH 14, E = E° – 0,06 × 14 pour les couples faisant intervenir H⁺/HO⁻. À chaque électrode, la réaction retenue est celle de potentiel (avec surpotentiel) le plus favorable : cathode = réduction (plus grand E), anode = oxydation (plus petit E). Tension minimale U = E_anode – E_cathode ; la tension appliquée doit la dépasser (plus la chute ohmique). Bilan : Q = n·F = I·t, avec n = quantité d'électrons échangés (1 e⁻ par Au(I) réduit) et le rendement.
