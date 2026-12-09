# CCINP TPC — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2021 (TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants et 56 questions** ; des données sont regroupées en fin de chaque problème (pouvoir rotatoire de référence, table IR, pKa des couples du phosphate, potentiels standard, pKs(AgCl), domaines de transparence des cuves, masses volumiques et volumes de polarisabilité).

**Découpage et notions mobilisées**

- **Problème 1 (Q1–Q22)** — « Le musc : de la Sibérie au laboratoire de chimie ». **Partie 1 (Q1–Q17)** : synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (voie Ando, 1998) — stéréochimie (énantiomères, descripteur R/S, transfert de chiralité), spectroscopie IR (bandes C=O, C=C, C–H aldéhyde), réactif de Grignard (formation, protocole, hydrolyse), protection d'alcool par éther silylé TBDMS, coupure oxydante des C=C en dialdéhyde, réaction de Wittig, déprotection au TBAF, oxydation de Jones, métathèse cyclisante (mécanisme de Chauvin, cycle de Grubbs, dégagement d'éthylène), hydrogénation sur Pd/C (Horiuti–Polanyi), pouvoir rotatoire. **Partie 2 (Q18–Q22)** : justification de la voie retenue par l'étude des rendements de métathèse cyclisante selon le catalyseur (10 = complexe de Grubbs au ruthénium ; 14 = alkylidène de Schrock au molybdène) et selon l'encombrement des alcènes (tableau de Kirkland et Grubbs) — contrôle cinétique.
- **Problème 2 (Q23–Q56)** — « Chimie analytique et contrôle d'innocuité d'un après-rasage » (atranol et chloroatranol, interdits depuis 2019). **Partie 1 (Q23–Q33)** : solutions tampons et résonance de PO4³⁻, spectrophotométrie UV-visible (Beer-Lambert, cuves en quartz, effet bathochrome et OM frontalières, choix de λ et du pH, détermination spectrophotométrique du pKa). **Partie 2 (Q34–Q37)** : HPLC en phase inverse C18 (temps de rétention, effet du pourcentage de méthanol, double détection). **Partie 3 (Q38–Q48)** : diagramme binaire liquide-vapeur méthanol-eau (domaines, courbes d'ébullition et de rosée, variance, analyse thermique, conodale et règle des moments, distillation fractionnée et McCabe-Thiele, écart à l'idéalité, loi de Van't Hoff). **Partie 4 (Q49–Q54)** : électrochimie à trois électrodes (rôles, potentiostat, électrode de référence Ag/AgCl et son potentiel, polarisabilité, courbe i–E, dosage par courant limite de diffusion). **Partie 5 (Q55–Q56)** : double détection et conclusion sur un échantillon commercial (méthode du dopage).

**Difficulté et gestion du temps** : 4 h pour 56 questions (environ 4 min par question en moyenne) ; les deux problèmes sont indépendants, on peut les enchaîner dans l'ordre. **Questions abordables à ne pas manquer** : Q1–Q4, Q6, Q9–Q10, Q14 (cours direct), Q23, Q26–Q27, Q29–Q33 (Beer-Lambert et pKa, calculs guidés), Q38–Q41, Q45–Q47 (démonstrations courtes), Q49–Q51, Q54–Q56. Les questions de lecture graphique (figures 4 à 8, diagrammes 6 et 7) demandent de la méthode plus que des valeurs exactes.

**Limite de la source** : extraction texte sans OCR ; les schémas et figures (schéma 1, figures 2 à 8, schémas 2 et 3, tableau 1, diagrammes 6 et 7) sont des images partiellement illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Problème 1 — Le musc : de la Sibérie au laboratoire de chimie

## Partie 1 — Synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (Q1–Q17)

Cette partie enchaîne l'étude stéréochimique et spectroscopique du citronellal (Q1–Q3), le montage de la réaction de Grignard (Q4–Q6) et le reste de la séquence synthétique (Q7–Q14), puis le mécanisme de la métathèse (Q15–Q17). **Rappels de cours** : une molécule possédant n carbones asymétriques possède au plus 2ⁿ stéréoisomères de configuration ; les descripteurs R/S se lisent par les règles de Cahn-Ingold-Prelog. En IR, ν(C=O) aldéhyde ≈ 1720–1740 cm⁻¹, ν(C=O) cétone ≈ 1700 cm⁻¹, ν(C=C) ≈ 1650 cm⁻¹, ν(=C–H) aldéhyde ≈ 2720 et 2820 cm⁻¹. Le réactif de Grignard R–MgBr s'obtient par insertion de Mg dans R–Br (Et2O anhydre, atmosphère inerte) et s'hydrolyse en alcool par NH4Cl aqueux. L'ylure de phosphonium Ph3P=CH2 (réaction de Wittig) transforme un aldéhyde en alcène terminal. La métathèse des alcènes (Chauvin, Grubbs, Nobel 2005) passe par un métallacyclobutane : cycloaddition [2+2] puis cycloréversion.

### Q1
> [!INDICATION]
> Combien d'atomes de carbone asymétriques possède le citronellal ? Pour n centres asymétriques, combien de stéréoisomères de configuration ?

> [!INDICATION]
> Quel descripteur (R ou S) porte le (+)-citronellal naturel ? Pourquoi partir d'une molécule énantiopure est-il intéressant en synthèse totale ?

#### Solution
Le (+)-citronellal 2 ne possède qu'un seul atome de carbone asymétrique (le C3, porteur du groupe méthyle) : il existe donc deux stéréoisomères de configuration, qui sont énantiomères.

$$\boxed{\text{(R)-(+)-citronellal 2 et (S)-(-)-citronellal}}$$

Le descripteur stéréochimique du carbone asymétrique de 2 est **R**.

Intérêt synthétique : 2 est une molécule chirale énantiomériquement pure (issue du « pool chiral ») ; sa stéréochimie est transférée au produit : le C3 du citronellal devient le C3 stéréogène de la muscone, ce qui fournit la (R)-(–)-muscone 1 énantiopure sans auxiliaire chiral externe ni dédoublement.

> [!METHODE]
> En synthèse asymétrique, « pool chiral » = réactif de départ énantiopur et disponible naturellement ; sa stéréochimie est transmise au produit (transfert de chiralité), ce qui évite un auxiliaire chiral coûteux.

### Q2
> [!INDICATION]
> Quelles fonctions disparaissent entre 2 (aldéhyde + alcène) et 1 (cétone cyclique seule) ? Quelles bandes IR signent ces fonctions (utiliser la table de données) ?

#### Solution
Signaux IR pertinents pour savoir si 2 a été globalement transformé en 1 :

- la bande de valence ν(C=C) (vers 1650 cm⁻¹) et les ν(=C–H) de l'alcène, présents dans 2, **disparaissent** dans 1 ;
- les deux bandes ν(C–H) de l'aldéhyde (vers 2720 et 2820 cm⁻¹) de 2 disparaissent ;
- la bande ν(C=O) se déplace d'environ 1725 cm⁻¹ (aldéhyde ; table : 1720–1740 cm⁻¹) vers environ 1700–1710 cm⁻¹ (cétone cyclique ; table : 1700 cm⁻¹).

En pratique : on enregistre le spectre IR (ATR, ou pastille KBr, ou film entre plaques de NaCl) du produit isolé et on le compare au spectre de référence de la muscone 1 : disparition des bandes C=C et C–H aldéhyde, déplacement de la bande C=O.

### Q3
> [!INDICATION]
> Quelles grandeurs portent classiquement les axes d'un spectre IR (transmittance) ? Un spectre IR permet-il de distinguer deux énantiomères ?

#### Solution
- Abscisse : le **nombre d'onde** $\tilde\nu$ des radiations IR, en cm⁻¹ ;
- ordonnée : la **transmittance** T, en %.

Ce spectre est exploitable dans le cadre de la synthèse pour le suivi des fonctions (bande C=O à 1727 cm⁻¹, bande C–H aldéhyde à 2716 cm⁻¹, bandes C–H et C=C) : un spectre IR enregistré dans un milieu achiral est **identique pour les deux énantiomères**. Il ne permet donc ni de distinguer le (S) du (R), ni de mesurer une pureté énantiomérique (il faudrait pour cela la polarimétrie ou une méthode chirale : HPLC chirale, réactif de déplacement chiral...).

> [!PIEGE]
> « Le spectre donné est celui du (S)-citronellal » ne change rien en IR : deux énantiomères ont le même spectre IR dans un environnement achiral. La chiralité se lit en polarimétrie (signe de [α]) ou par méthode chirale.

### Q4
> [!INDICATION]
> Quelle réaction se produit quand un halogénure organique R–Br est agité avec du magnésium dans l'éther ? Écrire l'équation. Qui a reçu le prix Nobel pour cette réaction, et quand ?

#### Solution
Dans le réacteur contenant 3 et Mg dans l'éther Et2O se forme l'**organomagnésien mixte** (réactif de Grignard), par insertion de Mg dans la liaison C–Br :

$$\mathrm{R{-}Br + Mg \xrightarrow{Et_2O} R{-}MgBr}$$

On doit cette réaction à **Victor Grignard** (prix Nobel de chimie 1912).

### Q5
> [!INDICATION]
> Quelles précautions impose la réaction de Grignard (eau, dioxygène) ? Quels sont les trois montages/éléments indispensables (réfrigérant, ampoule de coulée, atmosphère inerte) ? Comment amorce-t-on ? Comment termine-t-on (hydrolyse) ?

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

> [!PIEGE]
> Ne jamais verser d'eau sur un réactif de Grignard en cours de formation : hydrolyse contrôlée en fin de réaction, à froid, avec NH4Cl saturé (acide doux qui détruit l'organomagnésien sans dégrader l'alcool formé).

### Q6
> [!INDICATION]
> Ph3P=CH2 est un ylure : de quelle famille fonctionnelle s'agit-il ? À partir de quel halogénure méthylé l'obtient-on, et par quelles deux étapes (SN2 par PPh3, puis déprotonation par une base forte) ?

#### Solution
Ph3P=CH2 appartient à la famille des **ylures de phosphonium** (ylide de Wittig). On peut l'obtenir à partir du **bromométhane CH3Br** (ou de l'iodométhane CH3I) par substitution nucléophile de PPh3, suivie d'une déprotonation par une base forte :

$$\mathrm{PPh_3 + CH_3Br \to [PPh_3CH_3]^+Br^- \xrightarrow{BuLi} Ph_3P{=}CH_2 + LiBr + C_4H_{10}}$$

### Q7
> [!INDICATION]
> Le dialdéhyde 6 possède deux fonctions –CHO ; que fait l'ylure de méthylène sur un aldéhyde (réaction de Wittig) ? Écrire la formule topologique de 7 (chaîne carbonée avec l'éther silylé et le méthyle conservés).

#### Solution
Le dialdéhyde 6 est `OHC-(CH2)8-CH(OTBDMS)-CH2-CH(CH3)-CH2-CH2-CHO` ; l'ylure de méthylène Ph3P=CH2 transforme chaque fonction aldéhyde en alcène terminal. Le constituant 7 est donc le diène :

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OTBDMS){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

La réaction qui transforme 6 en 7 est la **réaction de Wittig**.

> [!METHODE]
> Règle de la réaction de Wittig : R–CHO + Ph3P=CHR' → R–CH=CHR' + Ph3P=O. Avec l'ylure de méthylène (R' = H), on obtient un alcène terminal.

### Q8
> [!INDICATION]
> Quel réactif clive sélectivement un éther silylé TBDMS ? (Penser au fluorure.) Quelle fonction est régénérée ?

#### Solution
Le TBAF apporte des ions fluorure, qui clivent sélectivement la liaison Si–O (formation d'un intermédiaire pentacoordiné sur le silicium, très favorable) : 8 est l'alcool libre correspondant :

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OH){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

### Q9
> [!INDICATION]
> Quelle famille de réactions transforme un alcool secondaire en cétone ? Quel est l'oxydant du réactif de Jones (Cr(VI) en milieu acide) ? Pourquoi les C=C ne sont-elles pas attaquées ici ?

#### Solution
La transformation 8 → 9 appartient à la famille des **oxydations** : le réactif de Jones (ions dichromate Cr2O7²⁻ et H2SO4 dans l'acétone) oxyde l'**alcool secondaire** 8 en cétone 9, sans attaquer les doubles liaisons C=C dans ces conditions douces.

`9 = CH2=CH-(CH2)8-CO-CH2-CH(CH3)-CH2-CH2-CH=CH2`

### Q10
> [!INDICATION]
> En métathèse, quelle molécule gazeuse est toujours libérée quand deux alcènes terminaux CH2=CHR réagissent ? Écrire l'équation générale.

#### Solution
Le dégagement gazeux observé est de l'**éthylène** CH2=CH2 : la métathèse cyclisante de deux alcènes terminaux libère une molécule d'éthylène et crée la double liaison interne du cycle.

$$\mathrm{2\ CH_2{=}CHR \to RCH{=}CHR + CH_2{=}CH_2}$$

### Q11
> [!INDICATION]
> Compter les atomes du cycle formé par métathèse cyclisante de 9 (15 chaînons + méthyle = C16H28O). Pourquoi obtient-on DEUX constituants dans 11 ? D'où viennent les produits en C32H56O2 (penser à une métathèse intermoléculaire entre deux molécules de 9) ?

#### Solution
La métathèse cyclisante de 9 fournit un cycloalcène à 15 chaînons, porteur d'une double liaison (position C14=C15, fixée par les deux extrémités terminales CH2=) et d'un méthyle en C3. Le mélange 11 est donc constitué des deux stéréoisomères **(E) et (Z) de la 3-méthylcyclopentadéc-14-én-1-one**, de formule C16H28O.

Les sous-produits de formule C32H56O2 résultent de la **métathèse croisée intermoléculaire** (dimérisation acyclique) : deux molécules de 9 se couplent avec perte de deux molécules d'éthylène :

$$\mathrm{2\ C_{18}H_{32}O - 2\ C_2H_4 = C_{32}H_{56}O_2}$$

### Q12
> [!INDICATION]
> Quel rôle joue Pd/C avec H2 (catalyse hétérogène) ? Décrire le mécanisme de Horiuti–Polanyi (adsorption de H2, adsorption de l'alcène, deux transferts d'hydrure, addition syn).

#### Solution
Le palladium sur charbon est le **catalyseur hétérogène de l'hydrogénation** de la double liaison C=C de 11 en muscone 1 (C16H30O) ; le groupe C=O n'est pas touché dans ces conditions douces. Mécanisme (Horiuti–Polanyi) : adsorption dissociative de H2 à la surface du Pd (formation de 2 H adsorbés), adsorption de l'alcène, puis addition **syn** des deux atomes d'hydrogène (ajoutés du même côté de la double liaison) par migrations successives, et désorption de l'alcane.

> [!METHODE]
> Hydrogénation catalytique sur métal (Pd, Pt, Ni) : addition syn de H2, chimiosélective (C=C réduit, C=O intact en conditions douces).

### Q13
> [!INDICATION]
> À quoi sert de transformer l'alcool 4 en éther silylé 5 avant la coupure oxydante des C=C ? Pourquoi le TBAF (F⁻) clive-t-il sélectivement ce groupe en fin de séquence ?

#### Solution
L'étape 4 → 5 **protège la fonction alcool** sous forme d'éther de tert-butyldiméthylsilyle (TBDMS). L'éther silylé est stable dans les conditions oxydantes de la coupure sélective des doubles liaisons C=C (5 → 6) et dans les conditions des étapes suivantes (Wittig) ; il est ensuite clivé sélectivement par le fluorure (TBAF), qui n'attaque pas le reste de la molécule. Sans cette protection, l'alcool libre serait oxydé ou dégradé pendant la coupure oxydante.

### Q14
> [!INDICATION]
> Définir [α] = α/(l·c) et ses unités ; cette grandeur dépend-elle de la concentration ? Comparer −12,6 (produit) à −12,5 (référence (R)-muscone) : que conclure sur la nature et la pureté énantiomérique du produit ?

#### Solution
Le **pouvoir rotatoire** α d'un constituant chiral est l'angle (en degrés) dont tourne le plan de polarisation d'une lumière monochromatique polarisée rectilignement qui traverse le constituant (ou sa solution) ; le pouvoir rotatoire spécifique est :

$$[\alpha]_\lambda^T = \frac{\alpha}{l\,c}$$

avec $l$ en dm et $c$ en g·cm⁻³ (unité : deg·dm⁻¹·g⁻¹·cm³). C'est une grandeur **intensive** : elle ne dépend pas de la concentration.

Analyse : le produit obtenu à l'issue de la synthèse a $[\alpha] = -12{,}6$ (à c = 0,9 mol·L⁻¹), à comparer à la (R)-(–)-muscone de référence, $[\alpha] = -12{,}5$ (à c = 5,0 mol·L⁻¹ ; la différence de concentration est sans importance puisque [α] est intensif).

$$\boxed{\text{Le produit est la (R)-(-)-muscone, énantiomériquement (quasi) pure (ee } \approx 100\,\%)}$$

### Q15
> [!INDICATION]
> Dans le cycle de Chauvin, le métallacyclobutane peut se rouvrir « dans l'autre sens » : que se passe-t-il quand il se rouvre en redonnant les réactifs de départ ? Pourquoi parle-t-on alors de métathèse « dégénérée » (aucun changement net, mais échange de fragments alkylidène) ?

#### Solution
Une métathèse est dite **dégénérée** lorsque le métallacyclobutane intermédiaire se rouvre en régénérant les mêmes espèces qu'au départ : aucune modification nette du substrat (par exemple [M]=CR2 + R2C=CR2 → [M]=CR2 + R2C=CR2). Ce processus « identité » échange néanmoins les fragments alkylidène entre le métal et l'alcène ; il est essentiel pour l'amorçage du cycle catalytique et explique les échanges observés (marquage isotopique).

### Q16
> [!INDICATION]
> Le complexe 10 porte deux ligands PCy3 (16 e⁻). Quel est le catalyseur actif, obtenu après dissociation d'un seul PCy3 (14 e⁻) ? Pourquoi cette dissociation est-elle nécessaire avant la coordination de l'alcène ?

#### Solution
Dans le cycle du schéma 3 mettant en jeu 10 : le **précurseur de catalyseur** est le complexe benzylidène **10**, stable, à 16 électrons, porteur de deux ligands PCy3 ; par **dissociation d'un ligand PCy3**, il engendre le **catalyseur actif**, complexe à 14 électrons :

$$\mathrm{Cl_2(PCy_3)Ru{=}CHPh}$$

qui coordonne l'alcène et entre dans le cycle catalytique.

### Q17
> [!INDICATION]
> Rappeler les actes élémentaires du mécanisme de Chauvin : dissociation de PCy3, coordination de l'alcène, cycloaddition [2+2] (métallacyclobutane), cycloréversion [2+2] (libération de l'alcène + nouveau carbène), répétition. (La correspondance exacte des lettres A–E du schéma 3, image partiellement illisible, suit ce cycle.)

#### Solution
Les actes élémentaires du cycle (mécanisme de Chauvin) sont : la **dissociation d'un ligand PCy3** (activation du précurseur 10 en espèce à 14 e⁻), la **coordination (addition) de l'alcène** sur le centre métallique, la **cycloaddition [2+2]** formant le métallacyclobutane, la **cycloréversion [2+2]** qui libère l'alcène (produit, ou substrat régénéré dans le cas dégénéré) et forme le nouveau carbène métallique, puis la **répétition du cycle**. (La correspondance exacte des lettres A à E du schéma 3, image partiellement illisible dans la source, suit ce cycle standard.)

> [!METHODE]
> Mécanisme de Chauvin de la métathèse : [M]=CR2 + R'CH=CHR' → métallacyclobutane → [M]=CHR' + R2C=CHR'. Les deux étapes clés sont des cycloadditions [2+2] (et leurs inverses, les cycloréversions).

## Partie 2 — Justification de la voie de synthèse employée (Q18–Q22)

Cette partie exploite le tableau de Kirkland et Grubbs (Q18–Q21) pour expliquer l'échec de la voie courte (schéma 4) et le succès de la voie Ando (Q22). **Rappel de cours** : la métathèse cyclisante (RCM) d'un diène acyclique forme un cycloalcène + éthylène ; son rendement dépend du catalyseur et de l'encombrement stérique des doubles liaisons (formation gênée du métallacyclobutane) ; un contrôle cinétique signifie que le rendement reflète les vitesses relatives, sans rééquilibration thermodynamique. G désigne –CO2Et.

### Q18
> [!INDICATION]
> Écrire l'équation générale d'une RCM : diène acyclique → cycloalcène + éthylène. L'expérience 1 est de type diallylmalonate (deux groupes G sur le carbone central) : nommer le produit cyclique.

#### Solution
L'expérience 1 du tableau 1 est la métathèse cyclisante d'un diène acyclique porteur de deux groupes G = –CO2Et (type diallylmalonate) : elle fournit le cycloalcène correspondant et de l'éthylène :

$$\mathrm{CH_2{=}CH{-}CH_2{-}C(CO_2Et)_2{-}CH_2{-}CH{=}CH_2 \longrightarrow \text{cyclopent-3-ène-1,1-dicarboxylate de diéthyle} + CH_2{=}CH_2}$$

### Q19
> [!INDICATION]
> Entre les expériences 2 et 3, quel paramètre structural change (substitution de la double liaison réactive) ? Pourquoi le rendement avec 10 chute-t-il (96 % → 25 %) : penser à l'encombrement stérique autour du métallacyclobutane avec un catalyseur au ruthénium portant deux PCy3.

#### Solution
En passant de l'expérience 2 à l'expérience 3, la double liaison réactive du substrat porte des substituants alkyle supplémentaires (alcène plus substitué, donc plus encombré). Avec le complexe 10 (ruthénium, ligands PCy3 encombrants), la cycloaddition [2+2] et la formation du métallacyclobutane sont alors **gênées stériquement** : la métathèse cyclisante ralentit fortement et le rendement chute de 96 % à 25 %.

### Q20
> [!INDICATION]
>Observer la série des rendements avec 10 (expériences 2 à 7 : substituants de plus en plus gros, jusqu'à 0 %) : la tendance se généralise-t-elle ? Ces réactions sont-elles sous contrôle cinétique ou thermodynamique ?

#### Solution
Les expériences 2 à 7 (substituants de plus en plus encombrants sur les doubles liaisons — H, méthyle, éthyle, tert-butyle d'après les indications du tableau) montrent qu'avec le complexe 10 le rendement s'effondre dès que l'encombrement stérique augmente (96 %, 25 %, puis 0 % pour les alcènes les plus substitués) : l'observation de Q19 se **généralise**. Ces métathèses ont a priori été réalisées sous **contrôle cinétique** : le rendement reflète la vitesse relative des étapes élémentaires (formation du métallacyclobutane), et non un équilibre thermodynamique entre produits.

### Q21
> [!INDICATION]
>Lecture du tableau avec 14 : les rendements restent-ils élevés quelle que soit la substitution ? Que peut-on en conclure sur la sélectivité relative de 14 et de 10 vis-à-vis des alcènes encombrés ?

#### Solution
Avec le complexe 14, les rendements restent élevés quelle que soit la substitution (100 %, 100 %, 96 %, 100 %, 96 %, 93 %, 61 %) : on n'observe pas la chute constatée avec 10. La sensibilité à l'encombrement stérique est donc propre au catalyseur 10. **14 est beaucoup plus actif et sélectif que 10** vis-à-vis des alcènes substitués (centre métallique et ligands moins encombrants, meilleure tolérance stérique).

### Q22
> [!INDICATION]
> Quelle double liaison encombrée (trisubstituée, issue du citronellal) la voie courte (schéma 4) laissait-elle intacte jusqu'à la métathèse ? Comment la voie Ando (schéma 1) s'en affranchit-elle (coupure oxydante puis Wittig → alcènes terminaux) ?

#### Solution
La voie courte (schéma 4) laissait intacte la double liaison trisubstituée issue du citronellal, (CH3)2C=CH– ; avec le catalyseur 10, une telle alcène encombrée métathèse mal (contrôle cinétique, rendements faibles, oligomères), d'où le solide cireux 13 inattendu. La voie Ando (schéma 1) **coupe d'abord cette double liaison (coupure oxydante 5 → 6) et reconstruit des alcènes terminaux monosubstitués** (Wittig 6 → 7) : la métathèse cyclisante avec 10 y est alors rapide et efficace, ce qui conduit majoritairement au cycloalcène 11 puis à la muscone 1. La voie du schéma 1 est donc plus favorable à l'obtention de 1.

> [!METHODE]
> RCM et catalyse : les alcènes terminaux (monosubstitués) sont les meilleurs substrats pour le catalyseur de Grubbs 10 ; les alcènes di- ou trisubstitués exigent le catalyseur de Schrock 14. En conception de synthèse, on peut transformer une C=C encombrée en alcène terminal (ozonolyse + Wittig) pour rendre la RCM efficace.

## Problème 2 — Chimie analytique et contrôle d'innocuité d'un après-rasage

## Partie 1 — Optimisation de la méthode de détection UV-visible (Q23–Q33)

Cette partie met en place la spectrophotométrie UV-visible de l'atranol AH et du chloroatranol (formes acide AH et basique A⁻). **Rappels de cours** : solution tampon = mélange acide faible/base conjuguée, pH ≈ pKa ± 1, pouvoir tampon maximal à pH = pKa ; loi de Beer-Lambert Abs = εLc (valable en solution diluée) ; Henderson-Hasselbalch : pH = pKa + log([A⁻]/[AH]) ; effet bathochrome = déplacement des bandes vers les grandes longueurs d'onde quand le gap HO–BV diminue ; cuves en quartz car transparentes dès 190 nm.

### Q23
> [!INDICATION]
> Définir une solution tampon (couple acide/base conjuguée, pH ≈ pKa). Dessiner PO4³⁻ (P central, un P=O et trois P–O⁻) et discuter l'hybride de résonance (combien de formes limites équivalentes ?). Quels couples du phosphate (pKa donnés en données) permettent de tamponner, et avec quels contre-ions ?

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
> [!INDICATION]
> Quelle protonation/déprotonation définit la base conjuguée A⁻ d'un phénol ? (Déprotonation de l'OH phénolique le plus acide, stabilisé par résonance avec le C=O et liaison H intramoléculaire.) Quelles longueurs d'onde pour les pics de A⁻ ? (Lire la figure 4 : spectre en pointillés à pH 9,8, effet bathochrome.)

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
> [!INDICATION]
> Calculer l'écart HO–BV (énergie BV − énergie HO) pour l'atranol et pour l'atranolate à partir du tableau 2. La relation λ = hc/ΔE permet-elle d'expliquer le bathochrome ?

#### Solution
Le tableau 2 donne les énergies des OM frontalières ; l'écart HO–BV vaut :

$$\Delta E(\mathrm{atranol}) = -1{,}3 - (-10{,}1) = 8{,}8\ \mathrm{eV}$$

$$\Delta E(\mathrm{atranolates}) = 4{,}1 - (-1{,}5) = 5{,}6\ \mathrm{eV}$$

La déprotonation relève fortement l'énergie de la HO (le phénolate est riche en électrons) et diminue donc l'écart frontalier ; la transition de plus basse énergie passe de 8,8 eV à 5,6 eV. Comme $\lambda = hc/\Delta E$, la longueur d'onde d'absorption **augmente** : oui, les énergies des OM frontalières expliquent l'effet bathochrome observé lors du passage de l'atranol à l'atranolate.

### Q26
> [!INDICATION]
> Consulter le tableau des domaines de transparence des cuves : quel matériau transmet au-delà de 250 nm (domaine d'étude 250–500 nm) ? Le verre et les plastiques conviennent-ils ?

#### Solution
Le choix du matériau des cuves est dicté par sa **transparence dans l'UV** : d'après le tableau des domaines de transparence, le quartz transmet de 190 à 2500 nm, alors que le verre coupe en dessous de 320 nm et les plastiques encore plus haut (PS : 340 nm, PMMA : 285 nm). L'étude spectrophotométrique porte entre 250 et 500 nm (pics à 284, 350, 358 nm) : seul le **quartz** est transparent sur tout ce domaine. Sa fragilité et son coût sont secondaires devant cette exigence optique.

### Q27
> [!INDICATION]
> À quel pH la forme AH prédomine-t-elle (comparer pH = 2,5 aux pKa 8,23 et 6,98) ? Quelle bande de AH choisir pour la détection la plus sensible (284 nm, bande intense commune) ?

#### Solution
À pH = 2,5, très inférieur aux pKa (8,23 pour l'atranol, 6,98 pour le chloroatranol), c'est la forme acide AH qui prédomine quasi totalement. On choisit alors la bande d'absorption la plus intense de AH, commune aux deux molécules, à 284 nm :

$$\boxed{\text{atranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

$$\boxed{\text{chloroatranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

(Les bandes de grande longueur d'onde — 350 nm pour l'atranol, 358 nm pour le chloroatranol à pH 2,5 — permettent de les distinguer.)

### Q28
> [!INDICATION]
> Pourquoi travailler en continu à 284 nm (bande commune intense, sensible) et à 354 nm (compromis entre 350 et 358 nm, sélectif, rapport A284/A354 caractéristique) ?

#### Solution
Le détecteur UV de l'HPLC enregistre en continu l'absorbance à deux longueurs d'onde. **284 nm** est la bande intense commune à l'atranol et au chloroatranol (formes AH et A⁻) : voie de détection **sensible**. **354 nm** est un compromis entre les pics de grande longueur d'onde de AH (350 nm et 358 nm) : les deux analytes y absorbent encore, avec des intensités relatives différentes. La double détection à 284 nm et 354 nm fournit donc deux chromatogrammes simultanés, l'un sensible et l'autre sélectif, ce qui fiabilise l'identification des deux pics (le rapport des absorbances A284/A354 est caractéristique de chaque composé).

### Q29
> [!INDICATION]
> À pH = 2, AH est seule présente : appliquer Beer-Lambert (Abs = εLc). Quelles hypothèses (dilution, transparence du solvant, monochromaticité, AH seule espèce absorbante) ?

#### Solution
À pH = 2, seule la forme AH est présente ; la loi de Beer-Lambert donne :

$$\boxed{\operatorname{Abs}(\mathrm{AH}) = \varepsilon(\mathrm{AH})\,L\,c}$$

Hypothèse supplémentaire : la loi de Beer-Lambert est valable (solution diluée, solvant et cuve transparents à λ, lumière monochromatique, pas d'interactions entre solutés) **et AH est la seule espèce absorbante à λ** (pH ≪ pKa).

### Q30
> [!INDICATION]
> Même démarche à pH = 12 où A⁻ est seule présente.

#### Solution
À pH = 12, seule la forme A⁻ est présente :

$$\boxed{\operatorname{Abs}(\mathrm{A}^-) = \varepsilon(\mathrm{A}^-)\,L\,c}$$

### Q31
> [!INDICATION]
> À pH quelconque, quelles fractions (1−α) de AH et α de A⁻ absorbent ? Exprimer Abs, puis isoler α en fonction de Abs, Abs(AH), Abs(A⁻).

#### Solution
À un pH quelconque, seules AH et A⁻ absorbent à λ, aux fractions molaires (1−α) et α :

$$\operatorname{Abs} = \varepsilon(\mathrm{AH})\,L\,c\,(1-\alpha) + \varepsilon(\mathrm{A}^-)\,L\,c\,\alpha$$

soit, d'après Q29–Q30 :

$$\operatorname{Abs} = (1-\alpha)\operatorname{Abs}(\mathrm{AH}) + \alpha\operatorname{Abs}(\mathrm{A}^-)$$

d'où :

$$\boxed{\alpha = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}(\mathrm{AH})}}$$

> [!METHODE]
> Mélange de deux espèces absorbantes : Abs = (1−α)Abs(AH) + αAbs(A⁻) (additivité de Beer-Lambert), avec α fraction molaire de A⁻.

### Q32
> [!INDICATION]
> Partir de Henderson-Hasselbalch (pH = pKa + log(α/(1−α))) et substituer α/(1−α) par le rapport des différences d'absorbance obtenu en Q31. (La source textuelle est illisible au dénominateur : la formule cohérente est Abs(A⁻) − Abs.)

#### Solution
La relation de Henderson-Hasselbalch du couple AH/A⁻ s'écrit :

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{\alpha}{1-\alpha}$$

Avec l'expression de α obtenue en Q31 :

$$\frac{\alpha}{1-\alpha} = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}$$

$$\boxed{\mathrm{pH} = \mathrm{p}K_a + \log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}}$$

### Q33
> [!INDICATION]
> Comment exploiter la relation de Q32 expérimentalement ? (Tracer log[(Abs − Abs(AH))/(Abs(A⁻) − Abs)] en fonction du pH : droite de pente 1 ; pKa = pH où le log = 0, c'est-à-dire α = 1/2, Abs = moyenne des deux absorbances limites.)

#### Solution
Méthode : à une longueur d'onde λ fixée (par exemple 350 nm), préparer des solutions de concentration c en atranol (ou chloroatranol) à des pH croissant de 2 à 12 (milieu tamponné), mesurer Abs(AH) à pH = 2, Abs(A⁻) à pH = 12, puis Abs à chaque pH. D'après Q32, tracer :

$$\log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}} = f(\mathrm{pH})$$

on obtient une droite de pente 1 ; le **pKa est le pH pour lequel le logarithme s'annule**, c'est-à-dire où Abs = (Abs(AH) + Abs(A⁻))/2 (α = 1/2). C'est la valeur ainsi déterminée par Boeye et coauteurs (pKa = 8,23 pour l'atranol ; 6,98 pour le chloroatranol).

## Partie 2 — Optimisation de la séparation chromatographique (Q34–Q37)

Cette partie exploite les chromatogrammes de la figure 5 (détection à 284 et 354 nm). **Rappels de cours** : en HPLC en phase inverse (stationnaire apolaire C18, mobile polaire eau/méthanol), le facteur de rétention k = (tR − t0)/t0 diminue quand le pouvoir éluant de la phase mobile augmente (plus de méthanol) ; un composé plus apolaire est plus retenu, et plus sensible à l'augmentation du méthanol. L'absorbance à 284 nm (bande intense π→π*) est supérieure à celle à 354 nm.

### Q34
> [!INDICATION]
> Quelle courbe (supérieure ou inférieure) correspond à la détection à 284 nm ? (Comparer les coefficients d'absorption molaire : bande intense à 284 nm, bande faible à 354 nm → pics plus hauts à 284 nm.)

#### Solution
La bande à 284 nm est la bande π→π* intense, commune aux deux analytes (coefficient d'absorption molaire ε élevé), tandis qu'à 354 nm on se situe sur la bande de grande longueur d'onde, moins intense. Les pics sont donc plus hauts à 284 nm :

$$\boxed{\text{courbe supérieure : détection à } 284\ \mathrm{nm}}$$

$$\boxed{\text{courbe inférieure : détection à } 354\ \mathrm{nm}}$$

### Q35
> [!INDICATION]
> Pourquoi les chaînes C18 greffées sur la silice rendent-elles la stationnaire apolaire (interactions de London, surface hydrophobe) ? Pourquoi eau/méthanol est-il polaire (moments dipolaires, liaisons H) ?

#### Solution
La phase stationnaire est constituée de billes de silice greffées par des chaînes octadécyle C18 : sa surface est hydrophobe et apolaire (interactions de dispersion de London avec les solutés) → phase **apolaire**. La phase mobile (méthanol + eau) est formée de petites molécules polaires (moments dipolaires 1,7 D et 1,8 D) capables de liaisons hydrogène → phase **polaire**.

### Q36
> [!INDICATION]
> Que devient le pouvoir éluant de la phase mobile quand le pourcentage de méthanol augmente ? Conséquence sur k et tR ? Pourquoi le chloroatranol (atome de Cl, plus apolaire) est-il plus affecté ?

#### Solution
Quand le pourcentage de méthanol augmente, la phase mobile devient moins polaire et son **pouvoir éluant vis-à-vis des solutés organiques apolaires augmente** : les analytes se répartissent davantage dans la phase mobile organique, le facteur de rétention $k = (t_R - t_0)/t_0$ diminue, donc les temps de rétention diminuent. Le chloroatranol, plus apolaire que l'atranol (atome de chlore), est plus affecté : son temps de rétention diminue davantage.

### Q37
> [!INDICATION]
> Quel intérêt à enregistrer deux chromatogrammes à deux longueurs d'onde (sensibilité à 284 nm, sélectivité/identification à 354 nm, rapport A284/A354 caractéristique, moins d'interférences) ?

#### Solution
La double détection à 284 nm (sensible, peu sélective) et à 354 nm (plus sélective ; rapport d'absorbance caractéristique de chaque analyte) fournit deux chromatogrammes complémentaires : elle permet de confirmer l'identité des pics (coïncidence des temps de rétention et rapport A284/A354) et de réduire les interférences de la matrice. C'est un gain de fiabilité et de sélectivité pour le contrôle.

## Partie 3 — Autour de la phase mobile chromatographique (Q38–Q48)

Cette partie étudie le diagramme binaire isobare liquide-vapeur méthanol-eau (figure 6) et sa comparaison au modèle idéal (figure 7). **Rappels de cours** : dans un diagramme isobare T = f(x), le domaine liquide est sous la courbe d'ébullition (liquidus), le domaine vapeur au-dessus de la courbe de rosée (vaporus), et entre les deux le système est diphasé L + V ; règle de Gibbs à p fixée : v = C − φ + 1 (C = 2) ; conodale horizontale + règle des moments pour les quantités de matière ; distillation fractionnée : le plus volatil en tête, nombre de plateaux par McCabe-Thiele ; loi de Van't Hoff dlnK°/dT = ΔrH°/(RT²), intégrée à ΔH° constante.

### Q38
> [!INDICATION]
> Sur la figure 6, identifier les trois domaines A, B, C (liquide seul, L+V, vapeur seule) et nommer les courbes D (liquidus) et E (vaporus). Quelles espèces dans chaque phase ?

#### Solution
- Domaine **A** (sous la courbe D) : une seule phase, **liquide homogène** L (méthanol et eau mélangés) ;
- Domaine **B** (entre les deux courbes) : deux phases en équilibre, **liquide L + vapeur V** ;
- Domaine **C** (au-dessus de la courbe E) : une seule phase, **vapeur homogène** V.

Dans chaque phase, les deux espèces méthanol et eau sont présentes. La courbe **D** (bord inférieur du domaine diphasé) est la **courbe d'ébullition** (liquidus) ; la courbe **E** (bord supérieur) est la **courbe de rosée** (vaporus).

### Q39
> [!INDICATION]
> Le domaine liquide A s'étend-il sur toutes les fractions molaires (miscibilité totale ou partielle) ? Conséquence pour la phase mobile HPLC (variation continue de la composition méthanol/eau) ?

#### Solution
Le domaine liquide A s'étend sur toutes les fractions molaires (pas de lacune de miscibilité liquide-liquide) : **le méthanol et l'eau sont totalement miscibles à l'état liquide**. Conséquence pour l'HPLC : la phase mobile méthanol/eau reste un **liquide homogène quelle que soit sa composition** ; on peut faire varier continûment (voire en gradient) le pourcentage de méthanol sans risque de démixtion dans la pompe ou dans la colonne.

### Q40
> [!INDICATION]
> Quelles interactions (liaisons H via les groupes –OH) rendent eau et méthanol miscibles ? Pourquoi la chaîne CH3, courte, ne rompt-elle pas le réseau de liaisons H ?

#### Solution
L'eau et le méthanol sont de petites molécules polaires possédant un groupe –OH à la fois donneur et accepteur de **liaisons hydrogène** ; les interactions eau–méthanol (liaisons H) sont du même ordre que les interactions eau–eau et méthanol–méthanol, et la courte chaîne méthyle ne rompt pas ce réseau : les deux liquides sont miscibles en toutes proportions (à la différence des alcools à longue chaîne, qui ne le sont pas).

### Q41
> [!INDICATION]
> Calculer n(MeOH) = ρV/M et n(eau) = ρV/M (V = 50 mL, masses molaires 32,0 et 18,0 g/mol, masses volumiques du tableau), puis x(MeOH) = n(MeOH)/(n total).

#### Solution
Quantités de matière pour V = 50 mL = 50·10⁻⁶ m³ :

$$n_{\mathrm{MeOH}} = \frac{\rho V}{M} = \frac{791{,}4 \times 50\cdot10^{-6}}{32{,}0\cdot10^{-3}} = 1{,}24\ \mathrm{mol}$$

$$n_{\mathrm{eau}} = \frac{998{,}2 \times 50\cdot10^{-6}}{18{,}0\cdot10^{-3}} = 2{,}77\ \mathrm{mol}$$

$$\boxed{x_{\mathrm{MeOH}} = \frac{1{,}24}{1{,}24 + 2{,}77} \approx 0{,}31}$$

### Q42
> [!INDICATION]
> Allure de T(t) pour le chauffage de M (x = 0,31) de 335 à 375 K : traversée de la courbe d'ébullition en T1, puis de la courbe de rosée en T2 (lectures fig. 6) ; pas de plateau car variance 1 en L+V. Calculer v = C − φ + 1 sur chaque partie (liquide : φ = 1 ; L+V : φ = 2 ; vapeur : φ = 1).

#### Solution
Allure de la courbe d'analyse thermique T(t) lors du chauffage lent et régulier de M (x = 0,31) de 335 K à 375 K : la température croît continûment ; elle traverse la **courbe d'ébullition** en T1 ≈ 350 K (lecture sur la figure 6 pour x = 0,31), puis la **courbe de rosée** en T2 ≈ 360 K. Il n'y a **pas de plateau** (variance 1 dans le domaine diphasé), seulement deux ruptures de pente aux points (t1, T1) et (t2, T2).

Variances à l'équilibre (à p fixée, règle de Gibbs : v = C − φ + 1, avec C = 2) :

- de 335 K à T1 : liquide seul, φ = 1, donc v = 2 − 1 + 1 = **2** ;
- de T1 à T2 : liquide + vapeur, φ = 2, donc v = 2 − 2 + 1 = **1** (exemple de calcul détaillé : à p fixée, seuls T et une composition de phase peuvent varier librement) ;
- de T2 à 375 K : vapeur seule, φ = 1, donc v = **2**.

### Q43
> [!INDICATION]
> À 358 K (entre T1 et T2), lire la conodale sur la figure 6 (x_L sur le liquidus, y_V sur le vaporus), puis appliquer la règle des moments avec n_tot et z = 0,31 pour trouver n_L et n_V, et les quantités de chaque constituant dans chaque phase.

#### Solution
À 358 K (entre T1 et T2), le système est diphasé L + V. La conodale horizontale à 358 K coupe la courbe d'ébullition en x_L ≈ 0,25 et la courbe de rosée en y_V ≈ 0,60 (lectures graphiques sur la figure 6) : le liquide contient environ 25 % de méthanol, la vapeur environ 60 % (le méthanol, plus volatil, est enrichi dans la vapeur).

Bilan de matière (règle des moments) avec n_tot = 4,01 mol et z = 0,31 :

$$n_L = n_{tot}\frac{y_V - z}{y_V - x_L} \approx 4{,}01 \times \frac{0{,}60 - 0{,}31}{0{,}60 - 0{,}25} \approx 3{,}3\ \mathrm{mol}$$

$$n_V = n_{tot} - n_L \approx 0{,}7\ \mathrm{mol}$$

D'où environ 0,8 mol de méthanol et 2,5 mol d'eau dans le liquide, et 0,4 mol de méthanol et 0,3 mol d'eau dans la vapeur (valeurs arrondies, liées aux lectures graphiques sur le diagramme).

> [!METHODE]
> Système diphasé binaire à T fixée : conodale horizontale (x_L, y_V) + règle des moments n_L/n_V = (y_V − z)/(z − x_L). Le constituant le plus volatil s'enrichit dans la vapeur.

### Q44
> [!INDICATION]
> Quel constituant (méthanol, Téb ≈ 338 K, ou eau, 373 K) est recueilli pur en tête de colonne ? Pour le nombre de plateaux, construire McCabe-Thiele entre la courbe d'équilibre et la diagonale (reflux total), de x_D ≥ 0,95 à x_F = 0,31 : compter les marches.

#### Solution
Le méthanol est le constituant le plus volatil (température d'ébullition ≈ 338 K, inférieure à 373 K pour l'eau) : la distillation fractionnée du mélange M recueille le **méthanol pur en tête de colonne** (l'eau restant en pied de colonne).

Nombre de plateaux : par la construction de McCabe-Thiele entre la courbe d'équilibre (figure 6) et la droite opératoire (diagonale à reflux total), en partant de x_D ≥ 0,95 et en descendant jusqu'à la charge x_F = 0,31 (liquide injecté à son point d'ébullition), on compte les marches :

$$\boxed{\text{environ 4 à 5 plateaux théoriques}}$$

(valeur graphique, dépendant du tracé sur le diagramme).

### Q45
> [!INDICATION]
> Écrire l'égalité des potentiels chimiques à l'équilibre L–V (liquide idéal : a = x ; gaz parfait : p_i = y_i p). Quelle est la constante d'équilibre de Ci(l) ⇌ Ci(g) (K° = p_i*/p°) ? En déduire ln(y_i p/(x_i p°)) = ln K°.

#### Solution
À l'équilibre liquide-vapeur du mélange idéal, l'égalité des potentiels chimiques de Ci dans les deux phases s'écrit (liquide idéal : a_i = x_i ; gaz parfait : p_i = y_i p) :

$$\mu_i^\circ(l) + RT\ln x_i = \mu_i^\circ(g) + RT\ln\frac{y_i\,p}{p^\circ}$$

Pour l'équilibre Ci(l) ⇌ Ci(g), la constante thermodynamique vaut $K_i^\circ(T) = p_i^*(T)/p^\circ$ (tension de vapeur du liquide pur à T). On en déduit :

$$\boxed{\ln\frac{y_i\,p}{x_i\,p^\circ} = \ln K_i^\circ(T)}$$

### Q46
> [!INDICATION]
> Énoncer la loi de Van't Hoff (dérivée de ln K° par rapport à T).

#### Solution
Loi de Van't Hoff pour un équilibre de constante K°(T) et d'enthalpie standard de réaction ΔrH° :

$$\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$$

### Q47
> [!INDICATION]
> Intégrer Van't Hoff à ΔvapH° constante ; utiliser la condition à T = Téb,i (p_i* = p, donc K° = p/p°) pour éliminer la constante d'intégration et retrouver la formule demandée.

#### Solution
En intégrant la loi de Van't Hoff à ΔvapH° supposée constante :

$$\ln K_i^\circ(T) = -\frac{\Delta_{vap}H_i^\circ}{R}\frac{1}{T} + \text{constante}$$

À la température d'ébullition Téb,i sous la pression p, on a p_i* = p, donc K°(Téb,i) = p/p°. En éliminant la constante entre T et Téb,i :

$$\boxed{\ln\frac{y_i\,p}{x_i\,p^\circ} = \frac{\Delta_{vap}H_i^\circ}{R}\left(\frac{1}{T_{\acute{e}b,i}} - \frac{1}{T}\right)}$$

### Q48
> [!INDICATION]
> Comparer les courbes calculées en supposant l'idéalité (figure 7, pointillés) aux courbes expérimentales (figure 6) : le mélange méthanol-eau est-il idéal ? (Interactions eau–méthanol vs molécules identiques, liaisons H.)

#### Solution
La figure 7 (courbes calculées en supposant le mélange idéal) ne se superpose pas aux courbes expérimentales de la figure 6 : le mélange méthanol-eau **n'est pas idéal** (écarts à la loi de Raoult, liés au fait que les interactions eau–méthanol diffèrent des interactions entre molécules identiques, notamment à cause des liaisons hydrogène).

## Partie 4 — Détection électrochimique (Q49–Q54)

Cette partie décrit le dispositif à trois électrodes et l'électrode de référence Ag/AgCl. **Rappels de cours** : le potentiostat contrôle le potentiel de l'électrode de travail par rapport à la référence, le courant passant par la contre-électrode ; électrode de référence Ag/AgCl : E = E°(Ag⁺/Ag) + (RT/F)ln(Ks/[Cl⁻]) ; couple rapide = électrode peu polarisable (courbe i–E verticale) ; à potentiel fixé au-delà du seuil d'oxydation, le courant est limité par la diffusion : i ∝ c (dosage par étalonnage).

### Q49
> [!INDICATION]
> Dessiner la cellule à trois électrodes + potentiostat. Rôle de chacune : travail (réaction étudiée, potentiel imposé), référence (potentiel de référence, aucun courant), contre-électrode (ferme le circuit, passage du courant).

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
- **électrode de référence** (Ag/AgCl) : elle définit le potentiel de référence ; (quasi) aucun courant ne la traverse grâce au potentiostat ;
- **contre-électrode** (or) : elle assure le passage du courant dans la cellule (réaction complémentaire, par exemple réduction du dioxygène dissous) et ferme le circuit électrique, protégeant ainsi l'électrode de référence.

### Q50
> [!INDICATION]
> Qu'est-ce qu'un solide vitreux (amorphie obtenue par trempe) ? Quelles propriétés du carbone vitreux en font une bonne électrode de travail (fenêtre d'inertie électrochimique, inertie chimique, conductivité, dureté) ?

#### Solution
Un **matériau vitreux** est un solide **amorphe** (sans ordre à longue distance), obtenu par refroidissement rapide (trempe) d'un liquide qui n'a pas pu cristalliser : sa structure, désordonnée comme celle du liquide, est « figée » à l'état solide.

Le carbone vitreux convient comme électrode de travail parce qu'il combine une **large fenêtre (domaine) d'inertie électrochimique** — peu de réactions parasites de l'électrode ou du solvant entre 0,5 et 1,2 V —, une grande inertie chimique, une bonne conductivité électronique et une dureté comparable à celle du verre : surface reproductible et potentiel contrôlable sur un large domaine.

### Q51
> [!INDICATION]
> Nommer le conducteur électronique (Ag) et le conducteur ionique (KCl aq) de l'électrode de référence ; couple AgCl(s)/Ag(s). Exprimer E via E°(Ag⁺/Ag) et Ks (E = E° + (RT/F)ln(Ks/[Cl⁻])) ; calculer à 298 K avec pKs = 9,75 et [Cl⁻] = 3 mol/L (0,059 V = (RT/F)ln10).

#### Solution
- Conducteur **électronique** de l'électrode de référence : Ag(s) ; conducteur **ionique** : la solution aqueuse de KCl 3 mol·L⁻¹ (ions K⁺ et Cl⁻) ;
- Couple rédox dont les deux espèces conjuguées sont présentes dans l'électrode : **AgCl(s)/Ag(s)** (en présence des ions Cl⁻ de la solution), soit AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻.

Potentiel d'équilibre à 298 K, avec $pK_s(\mathrm{AgCl}) = 9{,}75$ donc $K_s = [\mathrm{Ag^+}][\mathrm{Cl^-}]$ :

$$E = E^\circ(\mathrm{Ag^+/Ag}) + \frac{RT}{F}\ln[\mathrm{Ag^+}] = E^\circ(\mathrm{Ag^+/Ag}) + \frac{RT}{F}\ln\frac{K_s}{[\mathrm{Cl^-}]}$$

$$E = 0{,}80 + 0{,}059\,\log\frac{10^{-9{,}75}}{3}$$

$$\boxed{E \approx 0{,}197\ \mathrm{V} \approx 0{,}20\ \mathrm{V/ESH}}$$

### Q52
> [!INDICATION]
> La valeur calculée (0,197 V) utilise des concentrations ; la valeur annoncée (0,21 V) tient compte des activités (γ < 1 à 3 mol/L) et du potentiel de jonction liquide au fritté. Expliquer l'écart.

#### Solution
L'écart entre la valeur annoncée (0,21 V/ESH à 25 °C) et la valeur calculée (0,197 V) s'explique par les **activités** : à 3 mol·L⁻¹, $a(\mathrm{Cl^-}) = \gamma\,[\mathrm{Cl^-}]$ avec γ < 1 (γ ≈ 0,7 à cette force ionique), ce qui relève E d'environ 0,01 V ; s'y ajoute le **potentiel de jonction liquide** à la jonction poreuse (fritté) entre la solution interne de KCl 3 mol·L⁻¹ et la solution à analyser. L'ordre de grandeur annoncé (0,21 V) est ainsi retrouvé.

### Q53
> [!INDICATION]
> Si le couple Ag⁺/Ag est rapide sur Ag, que vaut la courbe i–E de l'électrode (E fixé par Nernst, droite verticale = électrode peu polarisable) ? Pourquoi est-ce une bonne référence (le potentiostat n'y fait passer aucun courant) ?

#### Solution
Le couple Ag⁺/Ag étant **rapide** sur l'argent, l'électrode est **peu polarisable** : tant que le transfert électronique suit, son potentiel reste fixé par l'équation de Nernst, quelle que soit l'intensité qui la traverse ; la courbe intensité-potentiel est donc une **droite verticale** E = E_Nernst.

C'est précisément ce qui permet de l'utiliser comme électrode de référence : dans le montage à trois électrodes, le potentiostat ne fait passer (quasi) aucun courant par elle, de sorte que son potentiel reste stable et reproductible (0,21 V/ESH annoncé par le fabricant).

### Q54
> [!INDICATION]
> À E fixé (1,15 V) au-delà du seuil d'oxydation, seul l'atranol étant électroactif, le courant est limité par la diffusion : i = nFSDc/δ ∝ c. Comment doser en pratique (courbe d'étalonnage i = f(c), ou ajouts dosés) ?

#### Solution
Seul l'atranol (respectivement le chloroatranol) étant électroactif dans les conditions de l'expérience, à un potentiel fixé (1,15 V) supérieur à son potentiel d'oxydation (1,1 V, respectivement 1,0 V), l'oxydation est limitée par la **diffusion** du composé vers l'électrode de travail : le courant limite est proportionnel à la concentration (couche de diffusion d'épaisseur δ) :

$$i = n\,F\,S\,\frac{D}{\delta}\,c \ \propto\ c$$

La mesure de l'intensité du courant d'oxydation permet donc de doser le composé. Méthodologie pratique : établir une **courbe d'étalonnage** i = f(c) à partir de solutions étalons de concentration connue (même milieu hydroalcoolique tamponné, même potentiel appliqué), par exemple par la méthode des ajouts dosés ; mesurer ensuite i pour l'échantillon analysé et en déduire sa concentration par lecture sur la courbe.

## Partie 5 — Analyse d'un après-rasage commercial (Q55–Q56)

Dernière partie : la méthode complète (HPLC + double détection UV à 354 nm et électrochimique à 1,15 V) est appliquée à un après-rasage réel, non dopé puis dopé (ajout d'atranol et de chloroatranol de référence). **Rappel de cours** : la méthode du dopage (ajouts dosés) confirme l'attribution des pics par les temps de rétention ; la double détection croise deux signaux orthogonaux (UV et électrochimique).

### Q55
> [!INDICATION]
> Pourquoi croiser une détection UV (toutes les espèces absorbantes, risque d'interférences) et une détection électrochimique (sélective des espèces électroactives comme atranol/chloroatranol) ?

#### Solution
La double détection est **complémentaire** : la détection spectrophotométrique (354 nm) répond à toutes les espèces absorbant à cette longueur d'onde (risque d'interférences de la matrice), tandis que la détection électrochimique (courant à 1,15 V) est **sélective** des espèces électroactives comme l'atranol et le chloroatranol. La coïncidence d'un pic dans les deux détecteurs au même temps de rétention confirme l'identité du composé et fiabilise le contrôle de l'absence des deux molécules interdites.

### Q56
> [!INDICATION]
> Sur la figure 8, comparer les courbes inférieures (après-rasage seul) et supérieures (après-rasage dopé) aux temps de rétention 6,0 min et 11,5 min, dans les deux détections (A : 354 nm ; B : courant à 1,15 V). Que conclut-on sur la conformité réglementaire ?

#### Solution
Sur les chromatogrammes de la figure 8, les courbes **inférieures** (après-rasage seul) ne présentent **aucun pic** aux temps de rétention de l'atranol (6,0 min) et du chloroatranol (11,5 min), que ce soit en détection UV à 354 nm (partie A) ou en détection électrochimique à 1,15 V (partie B) ; les courbes **supérieures** (après-rasage enrichi en atranol et chloroatranol de référence) montrent bien ces deux pics, ce qui confirme les temps de rétention.

$$\boxed{\text{L'après-rasage analysé ne contient pas d'atranol ni de chloroatranol détectables : il est conforme à la réglementation (interdiction de vente depuis 2019).}}$$

## Bilan

**Méthodes à retenir**

- **Synthèse organique (problème 1)** : stéréoisomères de configuration (2ⁿ pour n centres, descripteurs R/S) et transfert de chiralité depuis le pool chiral ; suivi IR (disparition ν(C=C)/ν(C–H aldéhyde), déplacement ν(C=O) aldéhyde → cétone) ; réactif de Grignard (formation R–Br + Mg, protocole anhydre + amorçage, hydrolyse NH4Cl) et prix Nobel associé (V. Grignard, 1912) ; protection d'alcool par éther silylé (stable à l'ozonolyse, clivé par TBAF) ; Wittig (aldéhyde → alcène terminal) ; oxydation de Jones (alcool II → cétone) ; métathèse cyclisante (libération d'éthylène, mélange E/Z, dimères par métathèse croisée) et mécanisme de Chauvin (cycloaddition/cycloréversion [2+2], métallacyclobutane, métathèse dégénérée, précurseur 16 e⁻ → catalyseur 14 e⁻) ; effet stérique des substituants sur le rendement de RCM (contrôle cinétique), comparaison Grubbs 10 vs Schrock 14 ; hydrogénation Pd/C (Horiuti–Polanyi, addition syn) ; [α] = α/(l·c) intensif, comparaison à la référence pour la pureté énantiomérique (Q1–Q22).
- **Chimie analytique (problème 2)** : solution tampon et résonance de PO4³⁻ (4 formes équivalentes) ; Beer-Lambert et cuves en quartz (transparence UV) ; bathochrome expliqué par la baisse du gap HO–BV (8,8 → 5,6 eV) ; détermination spectrophotométrique du pKa (droite de pente 1, pKa à α = 1/2) ; HPLC phase inverse (tR diminue avec le % de méthanol, plus pour le composé apolaire) et double détection 284/354 nm ; diagramme binaire L–V (liquidus/vaporus, v = C − φ + 1, conodale + règle des moments, McCabe-Thiele, Van't Hoff intégrée, non-idéalité) ; électrochimie à trois électrodes (Ag/AgCl : E ≈ 0,20 V/ESH, activités et jonction, électrode peu polarisable, i ∝ c au plateau de diffusion pour le dosage) ; double détection UV/électrochimique et méthode du dopage (Q23–Q56).

**Pré-requis à revoir** : stéréochimie (R/S, énantiomères), spectroscopie IR, organomagnésiens, réactions de Wittig et d'oxydation, catalyse et métathèse des alcènes, loi de Beer-Lambert et spectrophotométrie UV, acide-base (tampons, Henderson-Hasselbalch, pKa), chromatographie de partage, thermochimie des mélanges binaires (variance, diagrammes, Van't Hoff), électrochimie des électrodes (Nernst, polarisabilité, courbes i–E).

**Questions classiques transposables à d'autres sujets** : Q1 (stéréoisomères), Q4–Q5 (Grignard), Q7 (Wittig), Q11 (RCM, E/Z, dimères), Q14 ([α] et pureté énantiomérique), Q19–Q22 (effet stérique en catalyse, contrôle cinétique), Q29–Q33 (dosage spectrophotométrique d'un pKa), Q41–Q44 (diagramme binaire, variance, moments, distillation), Q51 (potentiel d'une électrode de référence), Q53–Q54 (courbe i–E, dosage électrochimique).

**Limites** : les questions appuyées sur des documents images non OCRisés (schéma 1, figures 2 à 8, schémas 2 et 3, tableau 1, diagrammes 6 et 7) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (pics de A⁻, T1/T2, x_L/y_V, nombre de plateaux) sont données à titre indicatif et la revue détaille ces limites.
