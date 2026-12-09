# CCINP TPC — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2021 (4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants et 56 questions**.

- **Problème 1 (Q1–Q22)** — « Le musc : de la Sibérie au laboratoire de chimie » : synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (voie Ando, 1998). Stéréochimie, spectroscopie IR, réactif de Grignard, protection/déprotection d'alcool (éther silylé TBDMS), réaction de Wittig, oxydation de Jones, métathèse cyclisante (mécanismes de Chauvin et de Grubbs), hydrogénation sur Pd/C, pouvoir rotatoire ; puis justification de la voie retenue par comparaison des catalyseurs 10 et 14 (tableau de Kirkland et Grubbs).
- **Problème 2 (Q23–Q56)** — « Chimie analytique et contrôle d'innocuité d'un après-rasage » : détection et quantification de l'atranol et du chloroatranol (interdits depuis 2019). Solutions tampons et résonance de l'ion phosphate, spectrophotométrie UV-visible (effet bathochrome, OM frontalières, loi de Beer-Lambert, détermination spectrophotométrique du pKa), chromatographie HPLC en phase inverse, diagramme binaire liquide-vapeur méthanol-eau (variance, analyse thermique, distillation fractionnée, écart à l'idéalité, loi de Van't Hoff), détection électrochimique à trois électrodes (électrode Ag/AgCl, courbe i–E, dosage) et conclusion sur un échantillon commercial.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs schémas et figures (schéma 1, figures 2 à 8, schémas 2 et 3, tableau 1, diagrammes 6 et 7) sont des images partiellement illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Problème 1 — Le musc : de la Sibérie au laboratoire de chimie

## Partie 1 — Synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (Q1–Q17)

### Q1
#### Solution
Le (+)-citronellal 2 ne possède qu'un seul atome de carbone asymétrique (le C3, porteur du groupe méthyle) : il existe donc deux stéréoisomères de configuration, qui sont énantiomères.

$$\boxed{\text{(R)-(+)-citronellal 2 et (S)-(-)-citronellal}}$$

Le descripteur stéréochimique du carbone asymétrique de 2 est **R**.

Intérêt synthétique : 2 est une molécule chirale énantiomériquement pure (issue du « pool chiral ») ; sa stéréochimie est transférée au produit : le C3 du citronellal devient le C3 stéréogène de la muscone, ce qui fournit la (R)-(–)-muscone 1 énantiopure sans auxiliaire chiral externe ni dédoublement.

### Q2
#### Solution
Signaux IR pertinents pour savoir si 2 a été globalement transformé en 1 :

- la bande de valence ν(C=C) (vers 1650 cm⁻¹) et les ν(=C–H) de l'alcène, présents dans 2, **disparaissent** dans 1 ;
- les deux bandes ν(C–H) de l'aldéhyde (vers 2720 et 2820 cm⁻¹) de 2 disparaissent ;
- la bande ν(C=O) se déplace d'environ 1725 cm⁻¹ (aldéhyde ; table : 1720–1740 cm⁻¹) vers environ 1700–1710 cm⁻¹ (cétone cyclique ; table : 1700 cm⁻¹).

En pratique : on enregistre le spectre IR (ATR, ou pastille KBr, ou film entre plaques de NaCl) du produit isolé et on le compare au spectre de référence de la muscone 1 : disparition des bandes C=C et C–H aldéhyde, déplacement de la bande C=O.

### Q3
#### Solution
- Abscisse : le **nombre d'onde** $\tilde\nu$ des radiations IR, en cm⁻¹ ;
- ordonnée : la **transmittance** T, en %.

Ce spectre est exploitable dans le cadre de la synthèse pour le suivi des fonctions (bande C=O à 1727 cm⁻¹, bande C–H aldéhyde à 2716 cm⁻¹, bandes C–H et C=C) : un spectre IR enregistré dans un milieu achiral est **identique pour les deux énantiomères**. Il ne permet donc ni de distinguer le (S) du (R), ni de mesurer une pureté énantiomérique (il faudrait pour cela la polarimétrie ou une méthode chirale : HPLC chirale, réactif de déplacement chiral...).

### Q4
#### Solution
Dans le réacteur contenant 3 et Mg dans l'éther Et2O se forme l'**organomagnésien mixte** (réactif de Grignard), par insertion de Mg dans la liaison C–Br :

$$\mathrm{R{-}Br + Mg \xrightarrow{Et_2O} R{-}MgBr}$$

On doit cette réaction à **Victor Grignard** (prix Nobel de chimie 1912).

### Q5
#### Solution
Protocole (montage sous atmosphère inerte d'argon, verrerie et éther anhydres) :

```
          Ar
           |
   ballon tricol ---- ampoule de coulée (solution de 3 dans Et2O, puis de 2 dans Et2O)
           |
       réfrigérant (garde CaCl2 en sortie)
           |
       agitation magnétique
```

- Introduire les copeaux de magnésium dans un peu d'Et2O anhydre ; amorcer la réaction (cristal d'iode ou quelques gouttes de 1,2-dibromoéthane ; léger chauffage jusqu'au trouble) ;
- ajouter goutte à goutte la solution du bromure 3 dans Et2O en maintenant un reflux doux (réaction exothermique) : formation de R–MgBr ;
- refroidir (bain eau-glace), puis ajouter goutte à goutte le (+)-citronellal 2 dissous dans Et2O ; agiter ;
- hydrolyse acide par une solution aqueuse saturée de NH4Cl (ou HCl dilué glacé) : obtention de l'alcool 4.

Équations des transformations invoquées :

$$\mathrm{R{-}Br + Mg \to R{-}MgBr}$$

$$\mathrm{R'{-}CHO + R{-}MgBr \to R'{-}CH(R){-}O{-}MgBr}$$

$$\mathrm{R'{-}CH(R){-}O{-}MgBr + H_3O^+ \to R'{-}CH(R){-}OH + Mg^{2+} + Br^- + H_2O}$$

### Q6
#### Solution
Ph3P=CH2 appartient à la famille des **ylures de phosphonium** (ylide de Wittig). On peut l'obtenir à partir du **bromométhane CH3Br** (ou de l'iodométhane CH3I) par substitution nucléophile de PPh3, suivie d'une déprotonation par une base forte :

$$\mathrm{PPh_3 + CH_3Br \to [PPh_3CH_3]^+Br^- \xrightarrow{BuLi} Ph_3P{=}CH_2 + LiBr + C_4H_{10}}$$

### Q7
#### Solution
Le dialdéhyde 6 est `OHC-(CH2)8-CH(OTBDMS)-CH2-CH(CH3)-CH2-CH2-CHO` ; l'ylure de méthylène Ph3P=CH2 transforme chaque fonction aldéhyde en alcène terminal. Le constituant 7 est donc le diène :

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OTBDMS){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

La réaction qui transforme 6 en 7 est la **réaction de Wittig**.

### Q8
#### Solution
Le TBAF apporte des ions fluorure, qui clivent sélectivement la liaison Si–O (formation d'un pentacoordiné sur Si) : 8 est l'alcool libre correspondant :

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OH){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

### Q9
#### Solution
La transformation 8 → 9 appartient à la famille des **oxydations** : le réactif de Jones (Cr(VI) en milieu acide — ions dichromate Cr2O7²⁻ et H2SO4 — dans l'acétone) oxyde l'**alcool secondaire** 8 en cétone 9, sans attaquer les doubles liaisons C=C dans ces conditions.

`9 = CH2=CH-(CH2)8-CO-CH2-CH(CH3)-CH2-CH2-CH=CH2`

### Q10
#### Solution
Le dégagement gazeux observé est de l'**éthylène** CH2=CH2 : la métathèse cyclisante de deux alcènes terminaux libère une molécule d'éthylène et crée la double liaison interne du cycle.

$$\mathrm{2\ CH_2{=}CHR \to RCH{=}CHR + CH_2{=}CH_2}$$

### Q11
#### Solution
La métathèse cyclisante de 9 fournit un cycloalcène à 15 chaînons, porteur d'une double liaison (position C14=C15, fixée par les deux extrémités terminales CH2=) et d'un méthyle en C3. Le mélange 11 est donc constitué des deux stéréoisomères **(E) et (Z) de la 3-méthylcyclopentadéc-14-én-1-one**, de formule C16H28O.

Les sous-produits de formule C32H56O2 résultent de la **métathèse croisée intermoléculaire** (dimérisation acyclique) : deux molécules de 9 se couplent avec perte de deux molécules d'éthylène :

$$\mathrm{2\ C_{18}H_{32}O - 2\ C_2H_4 = C_{32}H_{56}O_2}$$

### Q12
#### Solution
Le palladium sur charbon est le **catalyseur hétérogène de l'hydrogénation** de la double liaison C=C de 11 en muscone 1 (C16H30O) ; le groupe C=O n'est pas touché dans ces conditions douces. Mécanisme (Horiuti–Polanyi) : adsorption dissociative de H2 à la surface du Pd (formation de 2 H adsorbés), adsorption de l'alcène, puis addition **syn** des deux atomes d'hydrogène (ajoutés du même côté de la double liaison) par migrations successives, et désorption de l'alcane.

### Q13
#### Solution
L'étape 4 → 5 **protège la fonction alcool** sous forme d'éther de tert-butyldiméthylsilyle (TBDMS). L'éther silylé est stable dans les conditions oxydantes de la coupure sélective des doubles liaisons C=C (5 → 6) et dans les conditions des étapes suivantes (Wittig) ; il est ensuite clivé sélectivement par le fluorure (TBAF), qui n'attaque pas le reste de la molécule. Sans cette protection, l'alcool libre serait oxydé ou dégradé pendant la coupure oxydante.

### Q14
#### Solution
Le **pouvoir rotatoire** α d'un constituant chiral est l'angle (en degrés) dont tourne le plan de polarisation d'une lumière monochromatique polarisée rectilignement qui traverse le constituant (ou sa solution) ; le pouvoir rotatoire spécifique est :

$$[\alpha]_\lambda^T = \frac{\alpha}{l\,c}$$

avec $l$ en dm et $c$ en g·cm⁻³ (unité : deg·dm⁻¹·g⁻¹·cm³). C'est une grandeur **intensive** : elle ne dépend pas de la concentration.

Analyse : le produit obtenu à l'issue de la synthèse a $[\alpha] = -12{,}6$ (à c = 0,9 mol·L⁻¹), à comparer à la (R)-(–)-muscone de référence, $[\alpha] = -12{,}5$ (à c = 5,0 mol·L⁻¹ ; la différence de concentration est sans importance puisque [α] est intensif).

$$\boxed{\text{Le produit est la (R)-(-)-muscone, énantiomériquement (quasi) pure (ee } \approx 100\,\%)}$$

### Q15
#### Solution
Une métathèse est dite **dégénérée** lorsque le métallacyclobutane intermédiaire se rouvre en régénérant les mêmes espèces qu'au départ : aucune modification nette du substrat (par exemple [M]=CR2 + R2C=CR2 → [M]=CR2 + R2C=CR2). Ce processus « identité » échange néanmoins les fragments alkylidène entre le métal et l'alcène ; il est essentiel pour l'amorçage du cycle catalytique et explique les échanges observés (marquage isotopique).

### Q16
#### Solution
Dans le cycle du schéma 3 mettant en jeu 10 : le **précurseur de catalyseur** est le complexe benzylidène **10**, stable, à 16 électrons, porteur de deux ligands PCy3 ; par **dissociation d'un ligand PCy3**, il engendre le **catalyseur actif**, complexe à 14 électrons :

$$\mathrm{Cl_2(PCy_3)Ru{=}CHPh}$$

qui coordonne l'alcène et entre dans le cycle catalytique.

### Q17
#### Solution
Les actes élémentaires du cycle (mécanisme de Chauvin) sont : la **dissociation d'un ligand PCy3** (activation du précurseur 10 en espèce à 14 e⁻), la **coordination (addition) de l'alcène** sur le centre métallique, la **cycloaddition [2+2]** formant le métallacyclobutane, la **cycloréversion [2+2]** qui libère l'alcène (produit, ou substrat régénéré dans le cas dégénéré) et forme le nouveau carbène métallique, puis la **répétition du cycle**. (La correspondance exacte des lettres A à E du schéma 3, image partiellement illisible dans la source, suit ce cycle standard.)

## Partie 2 — Justification de la voie de synthèse employée (Q18–Q22)

### Q18
#### Solution
L'expérience 1 du tableau 1 est la métathèse cyclisante d'un diène acyclique porteur de deux groupes G = –CO2Et (type diallylmalonate) : elle fournit le cycloalcène correspondant et de l'éthylène :

$$\mathrm{CH_2{=}CH{-}CH_2{-}C(CO_2Et)_2{-}CH_2{-}CH{=}CH_2 \longrightarrow \text{cyclopent-3-ène-1,1-dicarboxylate de diéthyle} + CH_2{=}CH_2}$$

### Q19
#### Solution
En passant de l'expérience 2 à l'expérience 3, la double liaison réactive du substrat porte des substituants alkyle supplémentaires (alcène plus substitué, donc plus encombré). Avec le complexe 10 (ruthénium, ligands PCy3 encombrants), la cycloaddition [2+2] et la formation du métallacyclobutane sont alors **gênées stériquement** : la métathèse cyclisante ralentit fortement et le rendement chute de 96 % à 25 %.

### Q20
#### Solution
Les expériences 2 à 7 (substituants de plus en plus encombrants sur les doubles liaisons — H, méthyle, éthyle, tert-butyle d'après les indications du tableau) montrent qu'avec le complexe 10 le rendement s'effondre dès que l'encombrement stérique augmente (96 %, 25 %, puis 0 % pour les alcènes les plus substitués) : l'observation de Q19 se **généralise**. Ces métathèses ont a priori été réalisées sous **contrôle cinétique** : le rendement reflète la vitesse relative des étapes élémentaires (formation du métallacyclobutane), et non un équilibre thermodynamique entre produits.

### Q21
#### Solution
Avec le complexe 14, les rendements restent élevés quelle que soit la substitution (100 %, 100 %, 96 %, 100 %, 96 %, 93 %, 61 %) : on n'observe pas la chute constatée avec 10. La sensibilité à l'encombrement stérique est donc propre au catalyseur 10. **14 est beaucoup plus actif et sélectif que 10** vis-à-vis des alcènes substitués (centre métallique et ligands moins encombrants, meilleure tolérance stérique).

### Q22
#### Solution
La voie courte (schéma 4) laissait intacte la double liaison trisubstituée issue du citronellal, (CH3)2C=CH– ; avec le catalyseur 10, une telle alcène encombrée métathèse mal (contrôle cinétique, rendements faibles, oligomères), d'où le solide cireux 13 inattendu. La voie Ando (schéma 1) **coupe d'abord cette double liaison (coupure oxydante 5 → 6) et reconstruit des alcènes terminaux monosubstitués** (Wittig 6 → 7) : la métathèse cyclisante avec 10 y est alors rapide et efficace, ce qui conduit majoritairement au cycloalcène 11 puis à la muscone 1. La voie du schéma 1 est donc plus favorable à l'obtention de 1.

## Problème 2 — Chimie analytique et contrôle d'innocuité d'un après-rasage

## Partie 1 — Optimisation de la méthode de détection UV-visible (Q23–Q33)

### Q23
#### Solution
Une **solution tampon** est un mélange d'un acide faible et de sa base conjuguée (ou d'une base faible et de son acide conjugué) en concentrations voisines, qui s'oppose aux variations de pH ; son pH est voisin du pKa du couple et le pouvoir tampon est maximal pour pH = pKa (zone pKa ± 1).

Schéma de Lewis de l'ion phosphate PO4³⁻ (phosphore central tétraédrique : une liaison P=O et trois liaisons P–O⁻) :

```
          O
          ‖
      O⁻—P—O⁻
          |
          O⁻
```

L'hybride de résonance comporte **quatre formes limites équivalentes** (la double liaison se place successivement sur chacun des quatre oxygènes) ; ce sont les formes prépondérantes (équivalentes, même répartition des charges) : dans l'hybride, les quatre liaisons P–O sont équivalentes (ordre de liaison 1,25) et la charge −3 est répartie sur les quatre oxygènes.

Cet ion peut entrer dans des solutions tampons avec ses acides conjugués, par exemple les couples H2PO4⁻/HPO4²⁻ (pKa = 7,2) ou HPO4²⁻/PO4³⁻ (pKa = 12,4), accompagnés d'ions indifférents (Na⁺, K⁺, Cl⁻) assurant la force ionique : un mélange équimolaire H2PO4⁻/HPO4²⁻ tamponne vers pH 7,2.

### Q24
#### Solution
La base conjuguée A⁻ de l'atranol AH est l'**ion atranolate**, obtenu par déprotonation de l'hydroxyle phénolique le plus acide (celui situé en ortho du groupe –CHO, dont le phénolate conjugué est stabilisé par résonance avec le carbonyle et par liaison hydrogène intramoléculaire) :

```
   atranol AH :   HO–C6H2(CH3)–CHO   (deux OH phénoliques + un aldéhyde)
   atranolate A⁻ : déprotonation de l'OH en ortho de –CHO
          O⁻
          |
      HO–C6H2(CH3)–CHO
   + formes limites quinonoïdes (charge délocalisée sur le cycle et sur l'oxygène du C=O)
```

Les longueurs d'onde des deux pics d'absorption de A⁻ se lisent sur la figure 4 (spectre en pointillés, pH = 9,8) : elles sont **supérieures à celles de AH** (284 nm et 350 nm), ce qui traduit l'effet bathochrome (interprété en Q25). (Valeurs exactes à lire sur le spectre de la figure 4, image non lisible dans la source textuelle.)

### Q25
#### Solution
Le tableau 2 donne les énergies des OM frontalières ; l'écart HO–BV vaut :

$$\Delta E(\mathrm{atranol}) = -1{,}3 - (-10{,}1) = 8{,}8\ \mathrm{eV}$$

$$\Delta E(\mathrm{atranolates}) = 4{,}1 - (-1{,}5) = 5{,}6\ \mathrm{eV}$$

La déprotonation relève fortement l'énergie de la HO (le phénolate est riche en électrons) et diminue donc l'écart frontalier ; la transition de plus basse énergie passe de 8,8 eV à 5,6 eV. Comme $\lambda = hc/\Delta E$, la longueur d'onde d'absorption **augmente** : oui, les énergies des OM frontalières expliquent l'effet bathochrome observé lors du passage de l'atranol à l'atranolate.

### Q26
#### Solution
Le choix du matériau des cuves est dicté par sa **transparence dans l'UV** : d'après le tableau des domaines de transparence, le quartz transmet de 190 à 2500 nm, alors que le verre coupe en dessous de 320 nm et les plastiques encore plus haut (PS : 340 nm, PMMA : 285 nm). L'étude spectrophotométrique porte entre 250 et 500 nm (pics à 284, 350, 358 nm) : seul le **quartz** est transparent sur tout ce domaine. Sa fragilité et son coût sont secondaires devant cette exigence optique.

### Q27
#### Solution
À pH = 2,5, très inférieur aux pKa (8,23 pour l'atranol, 6,98 pour le chloroatranol), c'est la forme acide AH qui prédomine quasi totalement. On choisit alors la bande d'absorption la plus intense de AH, commune aux deux molécules, à 284 nm :

$$\boxed{\text{atranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

$$\boxed{\text{chloroatranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

(Les bandes de grande longueur d'onde — 350 nm pour l'atranol, 358 nm pour le chloroatranol à pH 2,5 — permettent de les distinguer.)

### Q28
#### Solution
Le détecteur UV de l'HPLC enregistre en continu l'absorbance à deux longueurs d'onde. **284 nm** est la bande intense commune à l'atranol et au chloroatranol (formes AH et A⁻) : voie de détection **sensible**. **354 nm** est un compromis entre les pics de grande longueur d'onde de AH (350 nm et 358 nm) : les deux analytes y absorbent encore, avec des intensités relatives différentes. La double détection à 284 nm et 354 nm fournit donc deux chromatogrammes simultanés, l'un sensible et l'autre sélectif, ce qui fiabilise l'identification des deux pics (le rapport des absorbances A284/A354 est caractéristique de chaque composé).

### Q29
#### Solution
À pH = 2, seule la forme AH est présente ; la loi de Beer-Lambert donne :

$$\boxed{\operatorname{Abs}(\mathrm{AH}) = \varepsilon(\mathrm{AH})\,L\,c}$$

Hypothèse supplémentaire : la loi de Beer-Lambert est valable (solution diluée, solvant et cuve transparents à λ, lumière monochromatique, pas d'interactions entre solutés) **et AH est la seule espèce absorbante à λ** (pH ≪ pKa).

### Q30
#### Solution
À pH = 12, seule la forme A⁻ est présente :

$$\boxed{\operatorname{Abs}(\mathrm{A}^-) = \varepsilon(\mathrm{A}^-)\,L\,c}$$

### Q31
#### Solution
À un pH quelconque, seules AH et A⁻ absorbent à λ, aux fractions molaires (1−α) et α :

$$\operatorname{Abs} = \varepsilon(\mathrm{AH})\,L\,c\,(1-\alpha) + \varepsilon(\mathrm{A}^-)\,L\,c\,\alpha$$

soit, d'après Q29–Q30 :

$$\operatorname{Abs} = (1-\alpha)\operatorname{Abs}(\mathrm{AH}) + \alpha\operatorname{Abs}(\mathrm{A}^-)$$

d'où :

$$\boxed{\alpha = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}(\mathrm{AH})}}$$

### Q32
#### Solution
La relation de Henderson-Hasselbalch du couple AH/A⁻ s'écrit :

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{\alpha}{1-\alpha}$$

Avec l'expression de α obtenue en Q31 :

$$\frac{\alpha}{1-\alpha} = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}$$

$$\boxed{\mathrm{pH} = \mathrm{p}K_a + \log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}}$$

### Q33
#### Solution
Méthode : à une longueur d'onde λ fixée (par exemple 350 nm), préparer des solutions de concentration c en atranol (ou chloroatranol) à des pH croissant de 2 à 12 (milieu tamponné), mesurer Abs(AH) à pH = 2, Abs(A⁻) à pH = 12, puis Abs à chaque pH. D'après Q32, tracer :

$$\log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}} = f(\mathrm{pH})$$

on obtient une droite de pente 1 ; le **pKa est le pH pour lequel le logarithme s'annule**, c'est-à-dire où Abs = (Abs(AH) + Abs(A⁻))/2 (α = 1/2). C'est la valeur ainsi déterminée par Boeye et coauteurs (pKa = 8,23 pour l'atranol ; 6,98 pour le chloroatranol).

## Partie 2 — Optimisation de la séparation chromatographique (Q34–Q37)

### Q34
#### Solution
La bande à 284 nm est la bande π→π* intense, commune aux deux analytes (coefficient d'absorption molaire ε élevé), tandis qu'à 354 nm on se situe sur la bande de grande longueur d'onde, moins intense. Les pics sont donc plus hauts à 284 nm :

$$\boxed{\text{courbe supérieure : détection à } 284\ \mathrm{nm}}$$

$$\boxed{\text{courbe inférieure : détection à } 354\ \mathrm{nm}}$$

### Q35
#### Solution
La phase stationnaire est constituée de billes de silice greffées par des chaînes octadécyle C18 : sa surface est hydrophobe et apolaire (interactions de dispersion de London avec les solutés) → phase **apolaire**. La phase mobile (méthanol + eau) est formée de petites molécules polaires (moments dipolaires 1,7 D et 1,8 D) capables de liaisons hydrogène → phase **polaire**.

### Q36
#### Solution
Quand le pourcentage de méthanol augmente, la phase mobile devient moins polaire et son **pouvoir éluant vis-à-vis des solutés organiques apolaires augmente** : les analytes se répartissent davantage dans la phase mobile organique, le facteur de rétention $k = (t_R - t_0)/t_0$ diminue, donc les temps de rétention diminuent. Le chloroatranol, plus apolaire que l'atranol (atome de chlore), est plus affecté : son temps de rétention diminue davantage.

### Q37
#### Solution
La double détection à 284 nm (sensible, peu sélective) et à 354 nm (plus sélective ; rapport d'absorbance caractéristique de chaque analyte) fournit deux chromatogrammes complémentaires : elle permet de confirmer l'identité des pics (coïncidence des temps de rétention et rapport A284/A354) et de réduire les interférences de la matrice. C'est un gain de fiabilité et de sélectivité pour le contrôle.

## Partie 3 — Autour de la phase mobile chromatographique (Q38–Q48)

### Q38
#### Solution
- Domaine **A** (sous la courbe D) : une seule phase, **liquide homogène** L (méthanol et eau mélangés) ;
- Domaine **B** (entre les deux courbes) : deux phases en équilibre, **liquide L + vapeur V** ;
- Domaine **C** (au-dessus de la courbe E) : une seule phase, **vapeur homogène** V.

Dans chaque phase, les deux espèces méthanol et eau sont présentes. La courbe **D** (bord inférieur du domaine diphasé) est la **courbe d'ébullition** (liquidus) ; la courbe **E** (bord supérieur) est la **courbe de rosée** (vaporus).

### Q39
#### Solution
Le domaine liquide A s'étend sur toutes les fractions molaires (pas de lacune de miscibilité liquide-liquide) : **le méthanol et l'eau sont totalement miscibles à l'état liquide**. Conséquence pour l'HPLC : la phase mobile méthanol/eau reste un **liquide homogène quelle que soit sa composition** ; on peut faire varier continûment (voire en gradient) le pourcentage de méthanol sans risque de démixtion dans la pompe ou dans la colonne.

### Q40
#### Solution
L'eau et le méthanol sont de petites molécules polaires possédant un groupe –OH à la fois donneur et accepteur de **liaisons hydrogène** ; les interactions eau–méthanol (liaisons H) sont du même ordre que les interactions eau–eau et méthanol–méthanol, et la courte chaîne méthyle ne rompt pas ce réseau : les deux liquides sont miscibles en toutes proportions (à la différence des alcools à longue chaîne, qui ne le sont pas).

### Q41
#### Solution
Quantités de matière pour V = 50 mL = 50·10⁻⁶ m³ :

$$n_{\mathrm{MeOH}} = \frac{\rho V}{M} = \frac{791{,}4 \times 50\cdot10^{-6}}{32{,}0\cdot10^{-3}} = 1{,}24\ \mathrm{mol}$$

$$n_{\mathrm{eau}} = \frac{998{,}2 \times 50\cdot10^{-6}}{18{,}0\cdot10^{-3}} = 2{,}77\ \mathrm{mol}$$

$$\boxed{x_{\mathrm{MeOH}} = \frac{1{,}24}{1{,}24 + 2{,}77} \approx 0{,}31}$$

### Q42
#### Solution
Allure de la courbe d'analyse thermique T(t) lors du chauffage lent et régulier de M (x = 0,31) de 335 K à 375 K : la température croît continûment ; elle traverse la **courbe d'ébullition** en T1 ≈ 350 K (lecture sur la figure 6 pour x = 0,31), puis la **courbe de rosée** en T2 ≈ 360 K. Il n'y a **pas de plateau** (variance 1 dans le domaine diphasé), seulement deux ruptures de pente aux points (t1, T1) et (t2, T2).

Variances à l'équilibre (à p fixée, règle de Gibbs : v = C − φ + 1, avec C = 2) :

- de 335 K à T1 : liquide seul, φ = 1, donc v = 2 − 1 + 1 = **2** ;
- de T1 à T2 : liquide + vapeur, φ = 2, donc v = 2 − 2 + 1 = **1** (exemple de calcul détaillé : à p fixée, seuls T et une composition de phase peuvent varier librement) ;
- de T2 à 375 K : vapeur seule, φ = 1, donc v = **2**.

### Q43
#### Solution
À 358 K (entre T1 et T2), le système est diphasé L + V. La conodale horizontale à 358 K coupe la courbe d'ébullition en x_L ≈ 0,25 et la courbe de rosée en y_V ≈ 0,60 (lectures graphiques sur la figure 6) : le liquide contient environ 25 % de méthanol, la vapeur environ 60 % (le méthanol, plus volatil, est enrichi dans la vapeur).

Bilan de matière (règle des moments) avec n_tot = 4,01 mol et z = 0,31 :

$$n_L = n_{tot}\frac{y_V - z}{y_V - x_L} \approx 4{,}01 \times \frac{0{,}60 - 0{,}31}{0{,}60 - 0{,}25} \approx 3{,}3\ \mathrm{mol}$$

$$n_V = n_{tot} - n_L \approx 0{,}7\ \mathrm{mol}$$

D'où environ 0,8 mol de méthanol et 2,5 mol d'eau dans le liquide, et 0,4 mol de méthanol et 0,3 mol d'eau dans la vapeur (valeurs arrondies, liées aux lectures graphiques sur le diagramme).

### Q44
#### Solution
Le méthanol est le constituant le plus volatil (température d'ébullition ≈ 338 K, inférieure à 373 K pour l'eau) : la distillation fractionnée du mélange M recueille le **méthanol pur en tête de colonne** (l'eau restant en pied de colonne).

Nombre de plateaux : par la construction de McCabe-Thiele entre la courbe d'équilibre (figure 6) et la droite opératoire (diagonale à reflux total), en partant de x_D ≥ 0,95 et en descendant jusqu'à la charge x_F = 0,31 (liquide injecté à son point d'ébullition), on compte les marches :

$$\boxed{\text{environ 4 à 5 plateaux théoriques}}$$

(valeur graphique, dépendant du tracé sur le diagramme).

### Q45
#### Solution
À l'équilibre liquide-vapeur du mélange idéal, l'égalité des potentiels chimiques de Ci dans les deux phases s'écrit (liquide idéal : a_i = x_i ; gaz parfait : p_i = y_i p) :

$$\mu_i^\circ(l) + RT\ln x_i = \mu_i^\circ(g) + RT\ln\frac{y_i\,p}{p^\circ}$$

Pour l'équilibre Ci(l) ⇌ Ci(g), la constante thermodynamique vaut $K_i^\circ(T) = p_i^*(T)/p^\circ$ (tension de vapeur du liquide pur à T). On en déduit :

$$\boxed{\ln\frac{y_i\,p}{x_i\,p^\circ} = \ln K_i^\circ(T)}$$

### Q46
#### Solution
Loi de Van't Hoff pour un équilibre de constante K°(T) et d'enthalpie standard de réaction ΔrH° :

$$\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$$

### Q47
#### Solution
En intégrant la loi de Van't Hoff à ΔvapH° supposée constante :

$$\ln K_i^\circ(T) = -\frac{\Delta_{vap}H_i^\circ}{R}\frac{1}{T} + \text{constante}$$

À la température d'ébullition Téb,i sous la pression p, on a p_i* = p, donc K°(Téb,i) = p/p°. En éliminant la constante entre T et Téb,i :

$$\boxed{\ln\frac{y_i\,p}{x_i\,p^\circ} = \frac{\Delta_{vap}H_i^\circ}{R}\left(\frac{1}{T_{\acute{e}b,i}} - \frac{1}{T}\right)}$$

### Q48
#### Solution
La figure 7 (courbes calculées en supposant le mélange idéal) ne se superpose pas aux courbes expérimentales de la figure 6 : le mélange méthanol-eau **n'est pas idéal** (écarts à la loi de Raoult, liés au fait que les interactions eau–méthanol diffèrent des interactions entre molécules identiques, notamment à cause des liaisons hydrogène).

## Partie 4 — Détection électrochimique (Q49–Q54)

### Q49
#### Solution
Schéma du système à trois électrodes relié au potentiostat :

```
   électrode de référence          électrode de travail        contre-électrode
   Ag/AgCl/KCl 3 mol/L             carbone vitreux             or
          |                              |                          |
          └────────── potentiostat ─────┴──────────────────────────┘
                              cellule (solution à analyser)
```

- **Électrode de travail** (carbone vitreux) : c'est le siège de la réaction étudiée (oxydation de l'atranol ou du chloroatranol) ; le potentiostat en impose le potentiel ;
- **Électrode de référence** (Ag/AgCl) : elle définit le potentiel de référence ; (quasi) aucun courant ne la traverse grâce au potentiostat ;
- **Contre-électrode** (or) : elle assure le passage du courant dans la cellule (réaction complémentaire, par exemple réduction du dioxygène dissous) et ferme le circuit électrique, protégeant ainsi l'électrode de référence.

### Q50
#### Solution
Un **matériau vitreux** est un solide **amorphe** (sans ordre à longue distance), obtenu par refroidissement rapide (trempe) d'un liquide qui n'a pas pu cristalliser : sa structure, désordonnée comme celle du liquide, est « figée » à l'état solide.

Le carbone vitreux convient comme électrode de travail parce qu'il combine une **large fenêtre (domaine) d'inertie électrochimique** — peu de réactions parasites de l'électrode ou du solvant entre 0,5 et 1,2 V —, une grande inertie chimique, une bonne conductivité électronique et une dureté comparable à celle du verre : surface reproductible et potentiel contrôlable sur un large domaine.

### Q51
#### Solution
- Conducteur **électronique** de l'électrode de référence : Ag(s) ; conducteur **ionique** : la solution aqueuse de KCl 3 mol·L⁻¹ (ions K⁺ et Cl⁻) ;
- Couple rédox dont les deux espèces conjuguées sont présentes dans l'électrode : **AgCl(s)/Ag(s)** (en présence des ions Cl⁻ de la solution), soit AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻.

Potentiel d'équilibre à 298 K, avec $pK_s(\mathrm{AgCl}) = 9{,}75$ donc $K_s = [\mathrm{Ag^+}][\mathrm{Cl^-}]$ :

$$E = E^\circ(\mathrm{Ag^+/Ag}) + \frac{RT}{F}\ln[\mathrm{Ag^+}] = E^\circ(\mathrm{Ag^+/Ag}) + \frac{RT}{F}\ln\frac{K_s}{[\mathrm{Cl^-}]}$$

$$E = 0{,}80 + 0{,}059\,\log\frac{10^{-9{,}75}}{3}$$

$$\boxed{E \approx 0{,}197\ \mathrm{V} \approx 0{,}20\ \mathrm{V/ESH}}$$

### Q52
#### Solution
L'écart entre la valeur annoncée (0,21 V/ESH à 25 °C) et la valeur calculée (0,197 V) s'explique par les **activités** : à 3 mol·L⁻¹, $a(\mathrm{Cl^-}) = \gamma\,[\mathrm{Cl^-}]$ avec γ < 1 (γ ≈ 0,7 à cette force ionique), ce qui relève E d'environ 0,01 V ; s'y ajoute le **potentiel de jonction liquide** à la jonction poreuse (fritté) entre la solution interne de KCl 3 mol·L⁻¹ et la solution à analyser. L'ordre de grandeur annoncé (0,21 V) est ainsi retrouvé.

### Q53
#### Solution
Le couple Ag⁺/Ag étant **rapide** sur l'argent, l'électrode est **peu polarisable** : tant que le transfert électronique suit, son potentiel reste fixé par l'équation de Nernst, quelle que soit l'intensité qui la traverse ; la courbe intensité-potentiel est donc une **droite verticale** E = E_Nernst.

C'est précisément ce qui permet de l'utiliser comme électrode de référence : dans le montage à trois électrodes, le potentiostat ne fait passer (quasi) aucun courant par elle, de sorte que son potentiel reste stable et reproductible (0,21 V/ESH annoncé par le fabricant).

### Q54
#### Solution
Seul l'atranol (respectivement le chloroatranol) étant électroactif dans les conditions de l'expérience, à un potentiel fixé (1,15 V) supérieur à son potentiel d'oxydation (1,1 V, respectivement 1,0 V), l'oxydation est limitée par la **diffusion** du composé vers l'électrode de travail : le courant limite est proportionnel à la concentration (couche de diffusion d'épaisseur δ) :

$$i = n\,F\,S\,\frac{D}{\delta}\,c \ \propto\ c$$

La mesure de l'intensité du courant d'oxydation permet donc de doser le composé. Méthodologie pratique : établir une **courbe d'étalonnage** i = f(c) à partir de solutions étalons de concentration connue (même milieu hydroalcoolique tamponné, même potentiel appliqué), par exemple par la méthode des ajouts dosés ; mesurer ensuite i pour l'échantillon analysé et en déduire sa concentration par lecture sur la courbe.

## Partie 5 — Analyse d'un après-rasage commercial (Q55–Q56)

### Q55
#### Solution
La double détection est **complémentaire** : la détection spectrophotométrique (354 nm) répond à toutes les espèces absorbant à cette longueur d'onde (risque d'interférences de la matrice), tandis que la détection électrochimique (courant à 1,15 V) est **sélective** des espèces électroactives comme l'atranol et le chloroatranol. La coïncidence d'un pic dans les deux détecteurs au même temps de rétention confirme l'identité du composé et fiabilise le contrôle de l'absence des deux molécules interdites.

### Q56
#### Solution
Sur les chromatogrammes de la figure 8, les courbes **inférieures** (après-rasage seul) ne présentent **aucun pic** aux temps de rétention de l'atranol (6,0 min) et du chloroatranol (11,5 min), que ce soit en détection UV à 354 nm (partie A) ou en détection électrochimique à 1,15 V (partie B) ; les courbes **supérieures** (après-rasage enrichi en atranol et chloroatranol de référence) montrent bien ces deux pics, ce qui confirme les temps de rétention.

$$\boxed{\text{L'après-rasage analysé ne contient pas d'atranol ni de chloroatranol détectables : il est conforme à la réglementation (interdiction de vente depuis 2019).}}$$

## Bilan

- **Problème 1 (synthèse organique)** : stéréoisomères de configuration d'une molécule à un seul centre asymétrique (2 énantiomères, descripteur R) et transfert de chiralité depuis le pool chiral ; suivi IR d'une transformation (disparition de ν(C=C) et des ν(C–H) aldéhyde, déplacement de ν(C=O)) ; réactif de Grignard (Victor Grignard, Nobel 1912) et son protocole (milieu anhydre, amorçage à l'iode, ajout du carbonylé, hydrolyse acide NH4Cl) ; ylure de phosphonium (Wittig) obtenu depuis CH3Br ; protection d'alcool par éther silylé TBDMS (stable à la coupure oxydante des C=C, clivé sélectivement par TBAF) ; oxydation de Jones (alcool secondaire → cétone) ; métathèse cyclisante (dégagement d'éthylène, mélange E/Z du cycloalcène, dimères C32H56O2 par métathèse croisée) ; mécanisme de Chauvin (cycloaddition [2+2] / cycloréversion, métallacyclobutane, métathèse dégénérée) et cycle de Grubbs (précurseur à 16 e⁻ bis-PCy3 → catalyseur à 14 e⁻) ; effet de l'encombrement stérique des alcènes sur le rendement (contrôle cinétique), comparaison des catalyseurs 10 (Ru) et 14 (Mo, plus tolérant) ; hydrogénation hétérogène sur Pd/C (mécanisme de Horiuti–Polanyi, addition syn) ; pouvoir rotatoire spécifique [α] = α/(l·c), grandeur intensive, comparée à la référence pour conclure à la pureté énantiomérique.
- **Problème 2 (chimie analytique)** : solution tampon (pH ≈ pKa ± 1), résonance de PO4³⁻ (quatre formes limites équivalentes) ; spectrophotométrie UV-visible (loi de Beer-Lambert, cuves en quartz transparentes dès 190 nm), effet bathochrome expliqué par la diminution de l'écart HO–BV (8,8 → 5,6 eV) ; détermination spectrophotométrique du pKa (tracé de log[(Abs − Abs(AH))/(Abs(A⁻) − Abs)] en fonction du pH, droite de pente 1, pKa à α = 1/2) ; HPLC en phase inverse C18 (tR diminue quand le pourcentage de méthanol augmente, d'autant plus pour le composé le plus apolaire) ; double détection 284/354 nm (sensible + sélective) ; diagramme binaire liquide-vapeur isobare (courbe d'ébullition et courbe de rosée, variance v = C − φ + 1 à p fixée, conodale et règle des moments, distillation fractionnée : le plus volatil en tête, construction de McCabe-Thiele pour le nombre de plateaux) ; écart à l'idéalité (figures 6 vs 7) et loi de Van't Hoff intégrée ; électrochimie à trois électrodes (rôles respectifs, électrode de référence Ag/AgCl : E = E°(Ag⁺/Ag) + (RT/F) ln(Ks/[Cl⁻]) ≈ 0,20 V/ESH, effet des activités et du potentiel de jonction, électrode peu polarisable si le couple est rapide → courbe i–E verticale, courant limite de diffusion i ∝ c pour le dosage par étalonnage) ; double détection UV + électrochimique et confirmation par dopage.
- **Limites** : les questions appuyées sur des figures images (schéma 1, figures 2 à 8, schémas 2 et 3, tableau 1) ont été traitées par la méthode et les réponses déductibles du texte (structure du bromure 3 déduite de la formule C16H28O de 11 ; lectures graphiques approchées sur les diagrammes 6 et 7) — limites détaillées dans la revue.
