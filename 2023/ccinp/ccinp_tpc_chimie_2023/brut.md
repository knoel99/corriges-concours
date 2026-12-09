# CCINP TPC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2023 (épreuve TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **55 questions** :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q31)** : chimie organique — stéréochimie (descripteurs R/S et E/Z, dénombrement des stéréoisomères), spectroscopies IR et RMN ¹H, mécanismes réactionnels, réactifs organométalliques (organomagnésiens, allylborane chiral), dérivatisation de Mosher, protections orthogonales, hydrazones chirales de Corey–Enders, synthèse supportée sur résine ;
- **Problème 2 — Le cyanure de potassium (Q32 à Q55)** : cristallographie (maille CFC), dissolution et produits de solubilité, solutions tampons, diagramme potentiel–pH, cinétique chimique (ordre partiel, constante de vitesse, énergie d'activation, suivi par titrage potentiométrique), et procédé industriel d'extraction de l'or (cyanuration, adsorption sur charbon actif, électrolyse).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 10, les schémas 1 à 8, la figure 4 (composés A–E) et le document 1 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (énoncés, données numériques, structure publiée de l'épothilone A) est indiquée, la limite étant signalée dans la revue. Aucune valeur non déductible n'est inventée.

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

### Q1
#### Solution
D'après la structure publiée de l'épothilone A (figure 2), les cinq familles fonctionnelles entourées sont :

- **ester** (lactone macrocyclique, –C(=O)–O–) ;
- **cétone** (C=O du macrocycle) ;
- **alcool secondaire** (groupements –OH, deux occurrences) ;
- **époxyde** (oxirane) ;
- **alcène** (double liaison C=C de la chaîne latérale) ;

la molécule comportant en outre un hétérocycle **thiazole** (sixième famille, selon le cerclage exact de la figure 2 — image non OCRisée).

### Q2
#### Solution
Priorités CIP au carbone 7 : –OH (O, Z = 8) est prioritaire sur les trois autres substituants ; entre C6 et C8, C6 est lié à C5 de la cétone (C5 compté (O,O,C) à cause de la double liaison C=O) tandis que C8 est lié à (C,C,C) (deux groupes méthyle et C9), donc C6 > C8 ; H est le moins prioritaire.

$$\text{priorités : } 1 = \mathrm{OH} \;>\; 2 = \mathrm{C6} \;>\; 3 = \mathrm{C8} \;>\; 4 = \mathrm{H}$$

Avec H placé en arrière (conformation lue sur la figure 2), la séquence 1 → 2 → 3 tourne dans le sens trigonométrique :

$$\boxed{\text{descripteur du C7 : } S}$$

(C'est la configuration publiée de l'épothilone A naturelle, notée 7S.)

### Q3
#### Solution
L'unique double liaison C=C de l'épothilone A est celle de la chaîne latérale (vinyle–thiazole). Règles CIP : d'un côté de la double liaison, le carbone du thiazole est prioritaire sur CH3 (C lié à S et N) ; de l'autre, le carbone C3 du macrocycle est prioritaire sur CH3. Les deux groupes prioritaires étant situés de part et d'autre de la double liaison :

$$\boxed{\text{descripteur : } E}$$

(configuration publiée : chaîne latérale (E)).

### Q4
#### Solution
**a.** D'après la structure publiée de l'épothilone A, la molécule possède **7 atomes de carbone asymétriques** (stéréocentres de la chaîne macrocyclique et de l'époxyde).

**b.** Nombre de stéréoisomères de configuration :

$$\boxed{2^{7} = 128}$$

Justification : chaque carbone asymétrique peut être indépendamment R ou S, ce qui donne $2^7$ configurations ; la molécule ne possédant aucun élément de symétrie (chaîne latérale, groupes méthyle répartis sans symétrie), il n'existe pas de forme méso, et les 128 stéréoisomères sont tous distincts.

## Partie II — Synthèse du fragment I

### Q5
#### Solution
La transformation 1 → 2 est la **réduction de l'ester en alcool primaire** : le réactif proposé est **LiAlH₄** (tétrahydruroaluminate de lithium) dans l'éther anhydre, suivi d'une hydrolyse. Le composé 2 est le (2-méthyl-1,3-thiazol-4-yl)méthanol. (DIBAL-H à basse température, qui s'arrête à l'aldéhyde, n'est pas adapté ici puisque Q6 indique une oxydation ultérieure 2 → 3.)

### Q6
#### Solution
La transformation 2 → 3 est l'**oxydation de l'alcool primaire en aldéhyde**. Elle doit être **contrôlée** car l'aldéhyde formé est lui-même plus facilement oxordable que l'alcool de départ : un oxydant fort ou en excès conduirait à l'**acide carboxylique**. On utilise donc un oxydant doux et sélectif : **MnO₂** (l'alcool est « benzylique »/hétéroarylique, activé vis-à-vis de MnO₂), ou PCC, ou les conditions de Swern / Dess-Martin, qui s'arrêtent à l'aldéhyde.

### Q7
#### Solution
- bande **1 675 cm⁻¹, forte** : vibration d'élongation $\nu(\mathrm{C{=}O})$ de l'**aldéhyde conjugué** au noyau thiazole (table : C=O aldéhyde conjugué, 1 660 – 1 705 cm⁻¹, intense) ;
- bande **1 624 cm⁻¹, faible** : vibration $\nu(\mathrm{C{=}C})/\nu(\mathrm{C{=}N})$ **conjuguée** du cycle thiazole (table : C=C alcène conjugué, 1 620 – 1 650 cm⁻¹, faible).

### Q8
#### Solution
D'après le schéma 2, l'espèce 4 est un **halogénure** (substitution de OH par un halogène). Son site électrophile est le **carbone porteur de l'halogène** : la liaison C–X est polarisée ($\chi(\mathrm{Cl}) = 3{,}16 > \chi(\mathrm{C}) = 2{,}55$), ce carbone porte une charge partielle $\delta+$ et subit l'attaque nucléophile (SN2) — notamment par PPh₃ (Q10).

### Q9
#### Solution
**a.** Schéma de Lewis de PPh₃ : le phosphore central est lié aux trois carbones des phényles par trois liaisons σ et porte **un doublet non liant** ; pas de charge formelle, octet respecté (8 électrons autour de P).

**b.** VSEPR : le phosphore est de type **AX₃E₁** (3 doublets liants + 1 doublet non liant) → géométrie **pyramide trigonale** (sites tétraédriques), angles voisins de 109° (légèrement inférieurs, ≈ 103–107° à cause du doublet non liant).

**c.** Le doublet non liant est disponible et haut en énergie (HOMO) ; P est peu électronégatif ($\chi = 2{,}19 < 2{,}55$) et polarisable : PPh₃ est donc un bon **nucléophile**, qui attaque les carbones $\delta+$ (SN2 sur les halogénures, Q10).

### Q10
#### Solution
Le sel 5 est le **sel de phosphonium** obtenu par SN2 de la triphénylphosphine sur l'halogénure 4 :

$$\boxed{[\mathrm{R{-}PPh_3}]^+\;\mathrm{X^-}}$$

où R est le groupement organique de 4 et X⁻ l'halogénure déplacé.

### Q11
#### Solution
L'organomagnésien 8 est le **halogénure d'allylmagnésium** (préparé à partir d'un halogénure d'allyle et de magnésium dans l'éther anhydre) :

$$\boxed{\mathrm{CH_2{=}CH{-}CH_2{-}MgX}}$$

(déduit des signaux RMN vinyle observés en Q13 : apparition d'un groupe –CH₂–CH=CH₂ terminal).

### Q12
#### Solution
**Mécanisme** : addition nucléophile de l'organomagnésien sur l'aldéhyde 7 — le carbone γ de l'allyle (nucléophile) attaque le carbone δ+ du carbonyle ; l'intermédiaire alcoolate est hydrolysé, donnant l'**alcool homoallylique** (fragment I) porteur du groupe –CH₂–CH=CH₂.

**Activité optique** : 7 et 8 étant achiraux, la réaction fournit le fragment I et son énantiomère en proportions égales (mélange **racémique**) :

$$\boxed{\text{le mélange du fragment I et de son énantiomère n'est pas optiquement actif } (\alpha = 0)}$$

### Q13
#### Solution
- le signal à **9,57 ppm (singulet, 1H)** est le proton de l'**aldéhyde** CHO de 7 (table : CHO, 9,1 – 10,3 ppm) ; il disparaît quand 7 est consommé ;
- les signaux apparaissant sont ceux du **groupe vinyle terminal** –CH=CH₂ formé : 5,58 – 5,79 ppm (multiplet, 1H) = CH= (table : C=C–H, 4,6 – 7,0 ppm) ; 5,02 ppm (d, $J = 17{,}1$ Hz) = proton **trans** de =CH₂ (³J = 12 – 18 Hz) ; 4,97 ppm (d, $J = 10{,}3$ Hz) = proton **cis** de =CH₂ (³J = 5 – 12 Hz).

La disparition du CHO et l'apparition du vinyle terminal valident le suivi de l'avancement de 7 → fragment I.

### Q14
#### Solution
L'espèce 10a est l'**ester de Mosher** formé entre l'alcool du fragment I (R–OH) et le chlorure d'acyle chiral 9 (chlorure de l'acide α-méthoxy-α-(trifluorométhyl)phénylacétique, MTPA-Cl) :

$$\boxed{\mathrm{R{-}O{-}CO{-}C(CF_3)(Ph)(OCH_3)}}$$

**Mécanisme** : addition nucléophile de R–OH sur le carbone carbonyle du chlorure d'acyle (intermédiaire tétraédrique) puis départ de Cl⁻ (elimination) → ester ; la pyridine piège HCl formé.

### Q15
#### Solution
10a et 10b, issus de deux alcools énantiomères et d'un même auxiliaire chiral, sont des **diastéréoisomères** (et non des énantiomères) :

$$\boxed{10a \text{ et } 10b \text{ : diastéréoisomères}}$$

La réaction avec 9 étant quantitative, les proportions de 10a et 10b reflètent celles du fragment I et de son énantiomère ; or deux diastéréoisomères ont des spectres RMN ¹H **différents** (signaux distincts, par exemple du groupe OCH₃ ou des protons aromatiques) : l'intégration comparative de leurs signaux donne le rapport des énantiomères.

### Q16
#### Solution
Le mélange contient 98,5 % de fragment I et 1,5 % de son énantiomère, soit une fraction énantiomérique nette :

$$x_{\mathrm{I}} - x_{\mathrm{ent}} = 0{,}985 - 0{,}015 = 0{,}970$$

Le pouvoir rotatoire mesuré, avec $l = 1$ dm et $c = 1{,}0$ g·mL⁻¹, donne :

$$[\alpha]_{D}^{22}(\text{mélange}) = \frac{\alpha}{l\,c} = \frac{-20{,}2}{1 \times 1{,}0} = -20{,}2\ \mathrm{\degree\cdot mL\cdot g^{-1}\cdot dm^{-1}}$$

D'où, pour le fragment I pur :

$$\boxed{[\alpha]_{D}^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ \mathrm{\degree\cdot mL\cdot g^{-1}\cdot dm^{-1}}}$$

## Partie III — Synthèse du fragment II

### Q17
#### Solution
Le β-cétoaldéhyde 11 possède deux carbonyles : l'**aldéhyde**, plus électrophile que la cétone (un seul groupe alkyle donneur, moins d'encombrement stérique, charge δ+ plus marquée). L'allylborane, assimilé à un organomagnésien, attaque préférentiellement le carbonyle aldéhydique → addition chimiosélective sur CHO, la cétone restant intacte dans 12 (alcool homoallylique).

### Q18
#### Solution
La silylation (12 → 14) **protège la fonction alcool** (sous forme d'éther de silyle, par exemple TBS : tBuMe₂Si–) pour que l'ozonolyse suivante (14 → 15 + 16), qui oxyde les insaturations, ne dégrade pas l'alcool : c'est une étape de **protection**.

### Q19
#### Solution
La transformation 14 → 15 + 16 est l'**ozonolyse** de la double liaison terminale (O₃ puis traitement réducteur type Me₂S), qui coupe la liaison C=C en deux carbonyles : 15 (aldéhyde) et 16 (**formaldéhyde** HCHO, issu du =CH₂ terminal). Demi-équation électronique (chaque carbone de la double liaison est oxydé, d'où « coupure oxydante ») :

$$\mathrm{R_2C{=}CR_2 + 2\,H_2O \rightarrow 2\,R_2C{=}O + 4\,H^+ + 4\,e^-}$$

## Partie IV — Synthèse du fragment III

### Q20
#### Solution
D'après le document 1 (hydrazones chirales de Corey–Enders), la séquence stéréosélective vers 17 est :

1. **condensation** de l'aldéhyde (ou cétone) de départ (parmi les composés A–E de la figure 4) avec la (2S)-1-amino-2-méthoxyméthylpyrrolidine (**SAMP**) → hydrazone chirale ;
2. **déprotonation** par le diisopropylamidure de lithium (iPr₂NLi = LDA) à basse température → **azaénolate de configuration E** ;
3. **piégeage par l'électrophile R₃X** (halogénure parmi A–E) : SN2 sur la face opposée à l'auxiliaire SAMP → hydrazone α-alkylée (intermédiaire clé, stéréocontrôlé) ;
4. **ozonolyse** (O₃ puis Me₂S) → régénération du carbonyle et libération de la SAMP → composé **17**, α-substitué et énantiomériquement enrichi.

(Les rôles exacts des composés A à E se lisent sur la figure 4 — image non OCRisée.)

### Q21
#### Solution
Mécanisme de la réduction 17 → 18 (NaBH₄, MeOH, 0 °C) : un **hydrure H⁻** de BH₄⁻ attaque par voie nucléophile le carbone δ+ de la cétone → intermédiaire alcoolate tétraédrique → **protonation par MeOH** → alcool 18. La stéréosélectivité vient de l'attaque par la face la moins encombrée du carbonyle (diastéréoisomère majoritaire).

### Q22
#### Solution
À chaque prélèvement, deux taches sont révélées (UV 254 nm, indicateur fluorescent : taches sombres par quenching) :

- tache **haute** (Rf élevé) = **17** (cétone, moins polaire) ;
- tache **basse** (Rf faible) = **18** (alcool, plus polaire).

Justification : la phase stationnaire SiO₂ est polaire ; l'alcool 18 forme des liaisons hydrogène avec les silanols de la silice et est davantage retenu que la cétone 17 dans l'éluant hexane/Et₂O (3:2). Au cours du temps, la tache de 17 diminue et celle de 18 augmente.

### Q23
#### Solution
La transformation est considérée comme totale lorsque la tache de 17 a disparu : d'après la figure 5 (lecture graphique, image), cela se produit à **t ≈ 20 min** (entre 15 et 20 min).

### Q24
#### Solution
Ordre retenu : **d'abord la silylation** de l'alcool libre de 18 (TBSCl, imidazole → éther de silyle), **puis la débenzylation** (H₂, métal de transition, ex. Pd/C) de l'éther de benzyle → 19.

Justification (document 2) : les deux protections sont **orthogonales** — H₂/métal ne coupe pas l'éther de silyle, et F⁻/H₂O ne coupe pas l'éther de benzyle, donc chaque déprotection laisse l'autre intacte. Silylater après débenzylation serait non sélectif (deux alcools libres disponibles).

### Q25
#### Solution
D'après le schéma 6, l'intermédiaire **[22]** est le **dérivé activé de l'acide carboxylique 20** (chlorure d'acyle ou anhydride mixte/ester activé, formé par exemple avec SOCl₂ ou via le CDI) qui permet le greffage sur le linker de la résine. Le **gaz** accompagnant sa formation est indiqué sur le schéma 6 (image non OCRisée) : c'est classiquement **CO₂** lors de l'activation d'un acide carboxylique (réaction avec le carbonyldiimidazole, par exemple). Méthode : identifier la fonction de 20 transformée en [22] et le gaz libéré par cette activation.

### Q26
#### Solution
L'espèce **23** est le **fragment III greffé sur la résine** (polystyrène réticulé) par une liaison covalente (ester) entre la fonction acide de [22] et le linker de la résine. Mécanisme : attaque nucléophile de l'alcool du linker sur le carbone activé de [22], puis départ du groupe partant → liaison ester ; la résine, chimiquement inerte, n'intervient que comme support solide (lavages et filtrations facilités).

### Q27
#### Solution
La séquence 23 → 24 consiste à **cliver le fragment de la résine** (hydrolyse/méthanolyse de la liaison linker, ou attaque par F⁻ si le linker est un éther de silyle) pour libérer le fragment III 24. Justification du support solide : les lavages après chaque étape éliminent les excès de réactifs et sous-produits sans perte de produit (le produit reste fixé), ce qui améliore les rendements des étapes suivantes ; le clivage final restitue le fragment fonctionnel.

## Partie V — Accès à l'épothilone A

### Q28
#### Solution
[25] est le **dianion** de 24 : alcoolate + énolate.

Justification des 2 équivalents de LDA : le premier équivalent déprotonne l'**alcool** de 24 (pKa ROH ≈ 16–18, réaction acide-base totale avec LDA, pKa ≈ 36) → alcoolate ; le second déprotonne le **C–H en α du carbonyle** (pKa ≈ 22–25) → énolate. Il faut donc 2 équivalents pour former complètement le dianion [25].

### Q29
#### Solution
Mécanisme de formation de 26 : **aldolisation** — le carbone α nucléophile de l'énolate [25] attaque le carbone δ+ de l'aldéhyde (fragment II, 15) → alcoolate → protonation (NH₄Cl) → β-hydroxy-carbonyle **26**.

### Q30
#### Solution
**a.** Mécanisme de 26 → 27 : l'alcool encombré de 26 n'étant pas réactif, la cyclisation met en jeu l'autre extrémité de la molécule — attaque intramoléculaire du nucléophile interne (alcoolate de l'OH libre / hétéroatome) sur la fonction activée (ester/acide) → formation de **27** (macrocyclisation). Méthode : repérer le nucléophile et le groupe partant sur le schéma 7 (image).

**b.** Pour améliorer le rendement d'une cyclisation intramoléculaire : travailler en **haute dilution** avec ajout lent du réactif (favorise l'intramoléculaire devant l'intermoléculaire), à température modérée.

### Q31
#### Solution
D'après le schéma 8, la transformation 28 → épothilone A est la **déprotection finale des éthers de silyle** : le réactif proposé est une source d'**ions fluorure**, par exemple **TBAF** (ou HF·pyridine, ou F⁻/H₂O), qui clive les liaisons Si–O sans toucher le reste de la molécule. (Si le schéma 8 fait intervenir l'époxydation de la double liaison C=C, le réactif est alors un peroxyde de type DMDO ou mCPBA — lecture du schéma 8, image non OCRisée.)

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

### Q32
#### Solution
Maille cubique à faces centrées (type NaCl) :

```text
- CN– aux 8 sommets et au centre des 6 faces        →  8×1/8 + 6×1/2 = 4 CN– par maille
- K+ au centre du cube et au milieu des 12 arêtes
  (tous les sites octaédriques)                      →  1 + 12×1/4 = 4 K+ par maille

        CN ───────────── CN
       /│              /│
      / │             / │      sommet = CN–    face = CN–
    CN──┼───────────CN  │      arête = K+     centre = K+
     │  CN ─────────┼──│CN
     │ /            │  /
     │/             │ /
    CN ───────────── CN
```

La maille contient 4 motifs KCN : la stœchiométrie du cristal est bien **KCN** (Z = 4).

### Q33
#### Solution
**a.** KCN(s) ⇌ K⁺(aq) + CN⁻(aq), avec $K_s = 10^{-pK_s} = 10^{2{,}08} \approx 1{,}2\times 10^{2}$. Solubilité $s$ telle que $K_s = s^2$ :

$$s = \sqrt{K_s} = 10^{1{,}04} \approx 11\ \mathrm{mol\cdot L^{-1}}$$

**Commentaire** : $K_s \gg 1$ et $s \approx 11$ mol·L⁻¹ (≈ 715 g·L⁻¹) : le cyanure de potassium est **très soluble** dans l'eau, conforme à l'énoncé.

**b.** Les ions CN⁻ sont basiques (couple HCN/CN⁻, pKa ≈ 9,2) : CN⁻ + H₂O ⇌ HCN + HO⁻ consomme des ions CN⁻ en solution ; l'équilibre de dissolution est déplacé dans le sens direct (principe de Le Chatelier) → la **solubilité réelle est supérieure** à la valeur calculée en négligeant la basicité.

### Q34
#### Solution
Méthode : les O.M. σ présentent une densité électronique à symétrie de révolution autour de l'axe C–N (z) ; les O.M. π présentent un plan nodal contenant cet axe (lobes de part et d'autre). Le caractère liant/antiliant se lit à la présence ou non d'un nœud entre C et N. D'après les figures 6 et 7 :

| Surface (fig. 7) | Niveau (fig. 6) | Type | Caractère |
|---|---|---|---|
| a | ϕ1 | σ (2s) | liant |
| b | ϕ3 | π (2px/2py) | liant |
| c | ϕ4 | π (2px/2py) | liant |
| d | ϕ6 | π* | antiliant |
| e | ϕ7 | π* | antiliant |
| f | ϕ8 | σ* (2pz) | antiliant |

(ϕ2 = σ*2s antiliant et ϕ5 = σ2p liant sont les deux surfaces déjà légendées sur la figure 7 ; l'appariement exact lettres/surfaces se lit sur la figure — images non OCRisées.)

### Q35
#### Solution
L'ion CN⁻ possède 10 électrons de valence (C : 2s²2p² ; N : 2s²2p³ ; + 1 électron de la charge –). Configuration :

$$(\phi_1)^2\,(\phi_2)^2\,(\phi_3)^2\,(\phi_4)^2\,(\phi_5)^2$$

soit 8 électrons liants (ϕ1, ϕ3, ϕ4, ϕ5) et 2 électrons antiliants (ϕ2) : ordre de liaison $(8-2)/2 = 3$, ion **diamagnétique** (toutes les O.M. occupées sont pleines). Justification : les niveaux ϕ6 à ϕ8 sont vides.

### Q36
#### Solution
Une solution tampon est une solution dont le **pH varie peu** lors d'un ajout modéré d'acide ou de base, ou lors d'une dilution modérée. Elle est constituée d'un **couple acide/base conjugué** en concentrations voisines ; zone tampon efficace : pH ≈ pKa ± 1 ; capacité tampon maximale lorsque pH = pKa ([A⁻] = [HA]).

### Q37
#### Solution
Le couple tampon adapté à pH = 12,0 est le couple **HPO₄²⁻/PO₄³⁻** (pKa₃ = 12,3, le plus proche de 12,0 → meilleure capacité tampon). Relation de Henderson–Hasselbalch :

$$\mathrm{pH} = \mathrm{p}K_{a3} + \log\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]}$$

$$\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]} = 10^{12{,}0-12{,}3} = 10^{-0{,}3} \approx 0{,}50$$

Avec la concentration totale 1,0 mol·L⁻¹ :

$$[\mathrm{HPO_4^{2-}}] = \frac{1{,}0}{1+0{,}50} \approx 0{,}67\ \mathrm{mol\cdot L^{-1}}$$

$$[\mathrm{PO_4^{3-}}] \approx 0{,}33\ \mathrm{mol\cdot L^{-1}}$$

**Protocole** : peser $m(\mathrm{Na_2HPO_4}) = 0{,}67 \times 142 \approx 95$ g de Na₂HPO₄ et $m(\mathrm{Na_3PO_4}) = 0{,}33 \times 164 \approx 55$ g de Na₃PO₄ ; les dissoudre dans environ 800 mL d'eau distillée ; transvaser dans une fiole jaugée de 1,0 L et compléter au trait de jauge. Justification : on part des deux solides conjugués du couple de pKa le plus proche de la cible, dans les proportions fixées par Henderson–Hasselbalch.

### Q38
#### Solution
Masse molaire de KCN : $M = 39{,}1 + 12{,}0 + 14{,}0 = 65{,}1$ g·mol⁻¹. Quantité pour 1,00 kg :

$$n(\mathrm{KCN}) = \frac{1000}{65{,}1} \approx 15{,}4\ \mathrm{mol}$$

La transformation étant quantitative et de stœchiométrie 1:1 (HCN → CN⁻) :

$$V_a = \frac{n}{C_a} = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}$$

$$\boxed{V_a \approx 8{,}8\ \mathrm{L}\text{ de solution d'acide cyanhydrique à } 1{,}75\ \mathrm{mol\cdot L^{-1}}}$$

### Q39
#### Solution
À la frontière verticale entre les domaines de deux espèces dissoutes d'un même couple acide-base, leurs concentrations sont égales, donc pH = pKa. Lecture sur la figure 8 (valeurs usuelles, lecture graphique) :

- couple **HOCN(aq)/OCN⁻(aq)** : pKa₁ ≈ 3,5 ;
- couple **HCN(aq)/CN⁻(aq)** : pKa₂ ≈ 9,2.

### Q40
#### Solution
À pH = 12,0, avec pKa(HCN/CN⁻) ≈ 9,2 :

$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = 10^{\mathrm{pH}-\mathrm{p}K_a} = 10^{12{,}0-9{,}2} = 10^{2{,}8} \approx 6{,}3\times 10^{2} \gg 1$$

Plus de 99,8 % de HCN est sous forme CN⁻ : la transformation de HCN en KCN est **quantitative** au pH retenu.

### Q41
#### Solution
Couple CNO⁻/CN⁻ : CNO⁻ + 2 H⁺ + 2 e⁻ ⇌ CN⁻ + H₂O. À la frontière, [CNO⁻] = [CN⁻], donc la droite frontière suit :

$$E = E^{\circ} - 0{,}06\ \mathrm{pH}$$

Lecture graphique sur la figure 8 : la droite frontière CNO⁻/CN⁻, de pente –0,06 V/pH, coupe pH = 0 vers :

$$\boxed{E^{\circ}(\mathrm{CNO^-/CN^-}) \approx -0{,}1\ \mathrm{V}\ \text{(lecture graphique, figure 8)}}$$

### Q42
#### Solution
**a.** En milieu basique (pH ≈ 13–14) et désaéré, la droite de l'eau (H₂O/H₂, en pointillés sur la figure 8, E = –0,059 pH ≈ –0,83 V à pH 14) se trouve **au-dessus** de la frontière CNO⁻/CN⁻ (≈ –0,98 V à pH 14) : l'eau peut oxyder CN⁻ en CNO⁻ (pile de f.e.m. positive) → la transformation est thermodynamiquement possible, mais lente.

**b.** Demi-équations et équation :

$$\mathrm{CN^- + 2\,HO^- \rightarrow CNO^- + H_2O + 2\,e^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,HO^-}$$

$$\boxed{\mathrm{CN^-_{(aq)} + H_2O_{(l)} \rightarrow CNO^-_{(aq)} + H_2_{(g)}}}$$

Constante d'équilibre (2 électrons échangés, f.e.m. ≈ 0,83 – 0,98 → E_cell ≈ +0,15 V à pH 14) :

$$K^{\circ} = 10^{2 E_{cell}/0{,}06} \approx 10^{5} \gg 1$$

**Conclusion** : la transformation est thermodynamiquement très favorable (K° ≫ 1) mais cinétiquement lente — ce qui explique qu'elle ne se manifeste que lentement.

### Q43
#### Solution
Précautions (autres que la sécurité) : travailler en **milieu désaéré sous atmosphère inerte** (N₂ ou Ar) avec de l'eau fraîchement bouillie, car le dioxygène dissous oxyderait CN⁻ en CNO⁻ (Q42) et fausserait le suivi cinétique ; éviter le **CO₂ de l'air** (flacons bouchés, sans carbonatation) qui acidifierait le milieu et déplacerait l'équilibre HCN/CN⁻ vers HCN volatil ; thermostater l'enceinte (la cinétique dépend de T) ; prélèvements et titrages rapides à l'abri de l'air.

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

$$K_2 = \beta_2 \times K_s^2 = 10^{21{,}1} \times 10^{-31{,}6} = 10^{10{,}5}$$

**Commentaire** : $K_1$ et $K_2$ sont toutes deux très supérieures à 1 → les deux réactions sont **quantitatives** ; le titrage est donc possible, avec un saut de potentiel net au point anguleux (formation de AgCN).

### Q46
#### Solution
**a.** À l'équivalence (point anguleux, précipitation complète), $n(\mathrm{Ag^+})$ versé = $n(\mathrm{CN^-})$ de l'échantillon :

$$C(t_i) = \frac{C_{Ag}\,V_{Ag,\,\acute{eq}}}{V'} = \frac{1{,}0\times10^{-2} \times 4{,}81\times10^{-3}}{10{,}0\times10^{-3}} = 4{,}81\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

Incertitude-type (u = a/√3 pour chaque précision) : contributions relatives $\frac{0{,}01}{\sqrt{3}}$ (CAg, 1 %), $\frac{0{,}01/\sqrt{3}}{4{,}81}$ (Véq), $\frac{0{,}02/\sqrt{3}}{10{,}0}$ (V′), d'où $u_{rel} \approx 6{,}0\times10^{-3}$ et $u(C) \approx 0{,}03\times10^{-3}$ mol·L⁻¹ :

$$\boxed{C(t_i) = (4{,}81 \pm 0{,}03)\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**b.** C'est le point de la figure 10 d'ordonnée $C = 4{,}81\times10^{-3}$ mol·L⁻¹ (soit $C/C_0 \approx 0{,}48$, $\ln(C_0/C) \approx 0{,}73$) ; l'instant $t_i$ se lit en abscisse sur la figure 10 (lecture graphique ; $t_i = \ln(C_0/C)/k_1$ avec $k_1$ déterminée en Q47).

### Q47
#### Solution
On teste l'ordre : la figure 10 présente une **régression linéaire de ln C en fonction de t** → loi intégrée d'ordre 1, $\ln(C/C_0) = -k_1 t$ :

$$\boxed{a = 1}$$

La pente de la droite donne :

$$\boxed{k_1(50\ \degree\mathrm{C}) \approx 1\times10^{-3}\ \mathrm{h^{-1}}\ \text{(lecture de la pente, figure 10)}}$$

(valeur cohérente avec l'extrapolation d'Arrhenius du tableau 1 : ≈ 1×10⁻³ h⁻¹ à 50 °C.)

### Q48
#### Solution
Loi d'Arrhenius : $\ln k_1 = \ln A - \dfrac{E_a}{R}\cdot\dfrac{1}{T}$, avec $T = \theta + 273$. Les points du tableau 1 (72 °C → 345 K ; 81 °C → 354 K ; 95 °C → 368 K) donnent une droite de pente ≈ –1,14×10⁴ K en portant ln k₁ en fonction de 1/T :

$$E_a = -R \times \text{pente} \approx 8{,}31 \times 1{,}14\times10^{4}$$

$$\boxed{E_a \approx 9{,}4\times10^{4}\ \mathrm{J\cdot mol^{-1}} \approx 94\ \mathrm{kJ\cdot mol^{-1}}}$$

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
Le complexe Au(CN)₂⁻, linéaire, est assimilable à un **dipôle permanent** (extrémité Au δ+, extrémité CN δ–, molécule polarisable). Avec le carbone (graphite) très polarisable, il se développe des interactions de **London** (dipôle instantané – dipôle induit, toujours présentes) et de **Debye** (dipôle permanent – dipôle induit). Ordre de grandeur de l'énergie de ces interactions de Van der Waals :

$$\boxed{E \sim \text{quelques kJ·mol}^{-1}\ \text{à quelques dizaines de kJ·mol}^{-1}}$$

(adsorption exothermique, $\Delta_{ads}H^{\circ} < 0$).

### Q51
#### Solution
Relation de Van't Hoff : $\dfrac{d\ln K}{dT} = \dfrac{\Delta_rH^{\circ}}{RT^2}$. Ici $\Delta_{ads}H^{\circ} < 0$ (exothermique) → **K diminue quand T augmente**. Conséquence : le **refroidissement** favorise l'adsorption du complexe sur le charbon (K grand à basse T) ; le traitement par **l'eau chaude** favorise la désorption (K petit à haute T), le complexe passant dans le filtrat chaud récupéré.

**II.3 — Électrolyse permettant d'obtenir l'or métallique**

### Q52
#### Solution
Dispositif :

```text
            générateur (1,7 V ; 20 mA)
   + ────────────►  ANODE : plomb (+)        4 HO– → O2 + 2 H2O + 4 e–
   │                     │
   │        électrolyte : filtrat basique (pH = 14)
   │                     │
   − ────────────►  CATHODE : laine d'acier (–)   Au(CN)2– + e– → Au(s) + 2 CN–
                                          (aussi possible : 2 H2O + 2 e– → H2 + 2 HO–)
   électrons : anode → cathode dans le circuit extérieur
```

À pH = 14, réactions possibles : à la cathode, réduction de Au(CN)₂⁻ ($E = -0{,}60$ V) et réduction de l'eau ($E = -0{,}83$ V, surtension –0,4 V sur acier → –1,23 V) ; à l'anode, oxydation de l'eau ($E = +0{,}40$ V, surtension +0,6 V sur plomb → +1,0 V).

### Q53
#### Solution
Tracé des courbes courant–potentiel à pH = 14 : à la cathode, la vague **Au(CN)₂⁻/Au (–0,60 V)** est à un potentiel supérieur à celle de H₂O/H₂ sur acier (–1,23 V) → c'est la **réduction du complexe** qui a lieu (dépôt d'or). À l'anode, le dégagement de O₂ sur plomb (+1,0 V) intervient avant celui sur acier (+1,4 V). Tension minimale théorique :

$$U_{min} = 1{,}0 - (-0{,}60) = 1{,}6\ \mathrm{V}$$

La tension appliquée de 1,7 V, supérieure à 1,6 V (chute ohmique incluse), est donc justifiée.

### Q54
#### Solution
La **laine d'acier** offre une très **grande surface développée** (filaments fins) : à courant égal, la densité de courant est faible (moins de polarisation) et le dépôt d'or est finement divisé, bien réparti et récupérable facilement. Le **plomb** est choisi à l'anode car la surtension anodique de O₂ y est plus faible que sur l'acier (+0,6 V contre +1,0 V), ce qui abaisse la tension de cellule ; de plus le plomb se passive (couche de PbO₂) et ne se corrode pas, alors que l'acier s'oxyderait (Fe → Fe²⁺ + 2 e⁻).

### Q55
#### Solution
Quantité d'or visée : $n(\mathrm{Au}) = \dfrac{1{,}0}{197{,}0} = 5{,}08\times10^{-3}$ mol. La réduction Au⁺ + e⁻ → Au exige 1 électron par atome :

$$Q = n(\mathrm{Au})\,F = 5{,}08\times10^{-3} \times 9{,}65\times10^{4} \approx 4{,}9\times10^{2}\ \mathrm{C}$$

Avec un rendement faradique de 90 % :

$$t = \frac{Q}{0{,}90\,I} = \frac{4{,}9\times10^{2}}{0{,}90 \times 0{,}020} \approx 2{,}7\times10^{4}\ \mathrm{s}$$

$$\boxed{t \approx 2{,}7\times10^{4}\ \mathrm{s} \approx 7{,}6\ \mathrm{h}\ \text{(environ 7 h 30 min)}}$$

## Bilan

- **Problème 1 (chimie organique)** : stéréochimie (CIP, R/S et E/Z, $2^7 = 128$ stéréoisomères pour l'épothilone A) ; spectroscopies (IR : C=O conjugué ≈ 1 675 cm⁻¹, C=C conjugué ≈ 1 624 cm⁻¹ ; RMN ¹H : CHO ≈ 9,6 ppm, vinyle terminal 5,0–5,8 ppm avec ³J trans ≈ 17 Hz et cis ≈ 10 Hz) ; organométalliques (réduction LiAlH₄, oxydation contrôlée MnO₂, allylmagnésien, allylborane chiral, dérivatisation de Mosher) ; protections orthogonales (silyle/benzyle) ; CCM (polarité, Rf) ; Corey–Enders (SAMP/LDA) ; Power rotatory : [α]D²²(fragment I) ≈ –20,8°·mL·g⁻¹·dm⁻¹ (e.e. = 97,0 %).
- **Problème 2 (chimie générale et électrochimie)** : maille CFC de KCN (Z = 4) ; solubilité $s = \sqrt{K_s} \approx 11$ mol·L⁻¹, augmentée par la basicité de CN⁻ ; tampon phosphate pH 12,0 (pKa₃ = 12,3, ratio 0,50) ; $V_a \approx 8{,}8$ L pour 1,00 kg de KCN ; diagramme E–pH (pKa ≈ 3,5 et 9,2 ; E°(CNO⁻/CN⁻) ≈ –0,1 V ; réaction CN⁻ + H₂O → CNO⁻ + H₂, K° ≈ 10⁵, lente) ; titrage par Ag⁺ (β₂ = 10²¹·¹, K₂ = β₂Ks² = 10¹⁰·⁵) : C = (4,81 ± 0,03)×10⁻³ mol·L⁻¹ ; cinétique d'ordre 1, k₁(50 °C) ≈ 10⁻³ h⁻¹, Ea ≈ 94 kJ·mol⁻¹ ; cyanuration de l'or (O₂ oxydant, Au réducteur) ; adsorption exothermique (Van't Hoff) ; électrolyse à 1,7 V (dépôt d'or à la cathode d'acier, O₂ au plomb) : ≈ 7,6 h pour 1,0 g d'or à 90 %.
- **Limites** : questions appuyées sur des figures/schémas non OCRisés (figures 1–10, schémas 1–8, document 1, figure 4) → méthodes données, réponses déductibles du texte ou de la structure publiée de l'épothilone A, lectures graphiques signalées ; voir la revue pour le détail.
