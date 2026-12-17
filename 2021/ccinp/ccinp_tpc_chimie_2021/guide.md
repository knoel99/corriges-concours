# CCINP TPC — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/78435ed7377767f66fa5134c16c150b5ccebe0ff#diff-904a815998c18064ce226efa3935bee51fb1f068dbc08dbb25fb32b61f67ecc9) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2021 (TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants et 56 questions** ; des données sont regroupées en fin de chaque problème (pouvoir rotatoire de référence, table IR, pKa des couples du phosphate, potentiels standard, pKs(AgCl), domaines de transparence des cuves, masses volumiques et volumes de polarisabilité).

**Découpage et notions mobilisées**

- **Problème 1 (Q1–Q22)** — « Le musc : de la Sibérie au laboratoire de chimie ». **Partie 1 (Q1–Q17)** : synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (voie Ando, 1998) — stéréochimie (énantiomères, descripteur R/S, transfert de chiralité), spectroscopie IR (bandes C=O, C=C, C–H aldéhyde), réactif de Grignard (formation, protocole, hydrolyse), protection d'alcool par éther silylé TBDMS, coupure oxydante des C=C en dialdéhyde, réaction de Wittig, déprotection au TBAF, oxydation de Jones, métathèse cyclisante (mécanisme de Chauvin, cycle de Grubbs, dégagement d'éthylène), hydrogénation sur Pd/C (Horiuti–Polanyi), pouvoir rotatoire. **Partie 2 (Q18–Q22)** : justification de la voie retenue par l'étude des rendements de métathèse cyclisante selon le catalyseur (10 = complexe de Grubbs au ruthénium ; 14 = alkylidène de Schrock au molybdène) et selon l'encombrement des alcènes (tableau de Kirkland et Grubbs) — contrôle cinétique.
- **Problème 2 (Q23–Q56)** — « Chimie analytique et contrôle d'innocuité d'un après-rasage » (atranol et chloroatranol, interdits depuis 2019). **Partie 1 (Q23–Q33)** : solutions tampons et résonance de PO4³⁻, spectrophotométrie UV-visible (Beer-Lambert, cuves en quartz, effet bathochrome et OM frontalières, choix de λ et du pH, détermination spectrophotométrique du pKa). **Partie 2 (Q34–Q37)** : HPLC en phase inverse C18 (temps de rétention, effet du pourcentage de méthanol, double détection). **Partie 3 (Q38–Q48)** : diagramme binaire liquide-vapeur méthanol-eau (domaines, courbes d'ébullition et de rosée, variance, analyse thermique, conodale et règle des moments, distillation fractionnée et plateaux théoriques, écart à l'idéalité, loi de Van't Hoff). **Partie 4 (Q49–Q54)** : électrochimie à trois électrodes (rôles, potentiostat, électrode de référence Ag/AgCl et son potentiel, polarisabilité, courbe i–E, dosage par étalonnage). **Partie 5 (Q55–Q56)** : double détection et conclusion sur un échantillon commercial (méthode du dopage).

**Difficulté et gestion du temps** : 4 h pour 56 questions (environ 4 min par question en moyenne) ; les deux problèmes sont indépendants, on peut les enchaîner dans l'ordre. **Questions abordables à ne pas manquer** : Q1–Q4, Q6, Q9–Q10, Q14 (cours direct), Q23, Q26–Q27, Q29–Q33 (Beer-Lambert et pKa, calculs guidés), Q38–Q41, Q45–Q47 (démonstrations courtes), Q49–Q51, Q54–Q56. Les questions de lecture graphique (figures 4 à 8, diagrammes 6 et 7) demandent de la méthode plus que des valeurs exactes.

## Problème 1 — Le musc : de la Sibérie au laboratoire de chimie

## Partie 1 — Synthèse de la (R)-(–)-muscone à partir du (+)-citronellal (Q1–Q17)

Cette partie enchaîne l'étude stéréochimique et spectroscopique du citronellal (Q1–Q3), le montage de la réaction de Grignard (Q4–Q5), la préparation d'un ylure (Q6) et le reste de la séquence synthétique (Q7–Q14), puis le mécanisme de la métathèse (Q15–Q17). **Rappels de cours** : si les n carbones asymétriques sont les seuls éléments stéréogènes, il existe au plus 2ⁿ stéréoisomères de configuration ; les descripteurs R/S se lisent par les règles de Cahn-Ingold-Prelog. En IR, ν(C=O) aldéhyde ≈ 1720–1740 cm⁻¹, ν(C=O) cétone ≈ 1700 cm⁻¹, ν(C=C) ≈ 1650 cm⁻¹, ν(C–H) aldéhyde ≈ 2720 et 2820 cm⁻¹. Le réactif de Grignard R–MgBr s'obtient par insertion de Mg dans R–Br (Et2O anhydre, atmosphère inerte) et réagit avec l'eau pour donner RH. C'est l'alcoolate obtenu après addition sur l'aldéhyde qui fournit l'alcool par hydrolyse. L'ylure de phosphonium Ph3P=CH2 (réaction de Wittig) transforme un aldéhyde en alcène terminal. La métathèse des alcènes (Chauvin, Grubbs, Nobel 2005) passe par un métallacyclobutane : cycloaddition [2+2] puis cycloréversion.

### Q1
> [!INDICATION]
> Combien d'atomes de carbone asymétriques possède le citronellal ? Pour n centres asymétriques, combien de stéréoisomères de configuration ?

> [!INDICATION]
> Quel descripteur (R ou S) porte le (+)-citronellal naturel ? Pourquoi partir d'une molécule énantiopure est-il intéressant en synthèse totale ?

#### Solution
Le (+)-citronellal 2 ne possède qu'un seul atome de carbone asymétrique (le C3, porteur du groupe méthyle). L'un des carbones de la double liaison porte deux méthyles identiques, ce qui exclut une isomérie E/Z. Il existe donc deux stéréoisomères de configuration, qui sont énantiomères.

$$\boxed{\text{(R)-(+)-citronellal 2 et (S)-(-)-citronellal}}$$

En C3, les priorités de Cahn, Ingold et Prelog sont

$$\mathrm{CH_2CHO > CH_2CH_2CH{=}C(CH_3)_2 > CH_3 > H}.$$

Les deux groupes commençant par un CH₂ se départagent au rang suivant, où (O, O, H) prime sur (C, H, H). Sur le schéma 1, le méthyle est en arrière, donc H est vers l'observateur. Il faut inverser le sens antihoraire lu de 1 à 2 à 3. Le descripteur stéréochimique du carbone asymétrique de 2 est **R**.

Intérêt synthétique : 2 est une molécule chirale énantiomériquement pure (issue du « pool chiral ») ; sa stéréochimie est transférée au produit : le C3 du citronellal devient le C3 stéréogène de la muscone, ce qui fournit la (R)-(–)-muscone 1 énantiopure sans auxiliaire chiral externe ni dédoublement.

> [!METHODE]
> En synthèse asymétrique, « pool chiral » = réactif de départ énantiopur et disponible naturellement ; sa stéréochimie est transmise au produit (transfert de chiralité), ce qui évite un auxiliaire chiral coûteux.

### Q2
> [!INDICATION]
> Quelles fonctions disparaissent entre 2 (aldéhyde + alcène) et 1 (cétone cyclique seule) ? Quelles bandes IR signent ces fonctions (utiliser la table de données) ?

#### Solution
Signaux IR pertinents pour savoir si 2 a été globalement transformé en 1 :

- la bande de valence ν(C=O) passe de **1 727 cm⁻¹** (aldéhyde, transmittance de 4 % dans le spectre fourni) à **environ 1 700 cm⁻¹** (cétone, d'après la table) ;
- la bande ν(C–H) aldéhydique bien visible à **2 716 cm⁻¹** disparaît. L'autre composante habituelle du doublet, vers 2 820 cm⁻¹, est mal résolue ici ;
- les vibrations de l'alcène disparaissent aussi, mais la bande ν(C=C) attendue vers 1 650 cm⁻¹ est peu discernable sur le spectre de départ.

En pratique, on enregistre dans les mêmes conditions les spectres IR de 2 et du produit isolé, par exemple en réflexion totale atténuée (ATR). On vérifie le déplacement de la bande carbonyle et la disparition du signal aldéhydique. On peut aussi comparer le produit à une référence de muscone.

### Q3
> [!INDICATION]
> Quelles grandeurs portent classiquement les axes d'un spectre IR (transmittance) ? Un spectre IR permet-il de distinguer deux énantiomères ?

#### Solution
- En abscisse, le **nombre d'onde** $\tilde\nu=1/\lambda_0$ est l'inverse de la longueur d'onde dans le vide, en cm⁻¹ si $\lambda_0$ est en cm.
- En ordonnée, la **transmittance** $T=I/I_0$ est le rapport de l'intensité transmise à l'intensité de référence. Le spectre porte $100\,T$ en pourcentage.

Ce spectre est exploitable dans le cadre de la synthèse pour le suivi des fonctions (bande C=O à 1727 cm⁻¹, bande C–H aldéhyde à 2716 cm⁻¹, bandes C–H et C=C) : un spectre IR enregistré dans un milieu achiral est **identique pour les deux énantiomères**. Il ne permet donc ni de distinguer le (S) du (R), ni de mesurer une pureté énantiomérique (il faudrait pour cela la polarimétrie ou une méthode chirale : HPLC chirale, réactif de déplacement chiral...).

> [!PIEGE]
> « Le spectre donné est celui du (S)-citronellal » ne change rien en IR : deux énantiomères ont le même spectre IR dans un environnement achiral. Le signe du pouvoir rotatoire ne donne pas le descripteur R ou S. Une mesure polarimétrique s'interprète par comparaison à une référence.

### Q4
> [!INDICATION]
> Quelle réaction se produit quand un halogénure organique R–Br est agité avec du magnésium dans l'éther ? Écrire l'équation. Qui a reçu le prix Nobel pour cette réaction, et quand ?

#### Solution
Dans le réacteur contenant 3 et Mg dans l'éther Et₂O se forme l'**organomagnésien mixte** (réactif de Grignard), par insertion de Mg dans la liaison C–Br. Dans le schéma 1, le bromure 3 s'écrit R–Br avec $R=\mathrm{CH_2{=}CH{-}(CH_2)_8{-}}$.

$$\mathrm{R{-}Br + Mg \xrightarrow{Et_2O} R{-}MgBr}$$

On doit cette réaction à **Victor Grignard** (prix Nobel de chimie 1912).

### Q5
> [!INDICATION]
> Pourquoi faut-il de l'éther sec et une verrerie sèche ? Relier le mode d'addition du bromure au dégagement de chaleur et aux réactions parasites.

#### Solution
Protocole (montage sous atmosphère inerte d'argon, verrerie et éther anhydres) :

```text
                       sortie du gaz par une garde à CaCl₂
                                   │
                    sortie d'eau ← │
                            réfrigérant vertical
                     entrée d'eau →│
    ampoule de coulée              │           arrivée d'argon
    (3 dans Et₂O sec) ─────── ballon tricol ────────┘
                          (Mg, Et₂O, barreau)
                         agitateur magnétique
```

- Introduire les copeaux de magnésium en léger excès dans un peu d'éther sec. Sous agitation, verser une petite fraction de la solution de 3. Un cristal de diiode peut aider à activer la surface du métal ($\mathrm{Mg+I_2\to MgI_2}$).
- Attendre l'amorçage (échauffement et léger reflux) avant d'ajouter le reste de la solution goutte à goutte. On maîtrise ainsi l'exothermie et on limite le couplage parasite avec le bromure. L'argon sec écarte le dioxygène et l'humidité. L'eau détruirait l'organomagnésien par protonation. Les réactions à éviter sont

$$\begin{aligned}
\mathrm{R{-}MgBr + R{-}Br} &\longrightarrow \mathrm{R{-}R + MgBr_2} \\
\mathrm{R{-}MgBr + H_2O} &\longrightarrow \mathrm{R{-}H + MgBrOH}.
\end{aligned}$$

- Maintenir un reflux doux jusqu'à la fin de la formation de R–MgBr. Pour poursuivre la synthèse de 4,
  refroidir (bain eau-glace), puis ajouter goutte à goutte le (+)-citronellal 2 dissous dans Et₂O et agiter.
- Procéder à l'hydrolyse acide par une solution aqueuse saturée de NH4Cl (ou HCl dilué glacé) pour obtenir l'alcool 4.

On note R′–CHO le citronellal et on écrit l'hydrolyse avec les ions oxonium.

$$\mathrm{R{-}Br + Mg \to R{-}MgBr}$$

$$\mathrm{R'{-}CHO + R{-}MgBr \to R'{-}CH(R){-}O{-}MgBr}$$

$$\mathrm{R'{-}CH(R){-}O{-}MgBr + H_3O^+ \to R'{-}CH(R){-}OH + Mg^{2+} + Br^- + H_2O}$$

> [!PIEGE]
> Ne jamais verser d'eau sur un réactif de Grignard en cours de formation : hydrolyse contrôlée en fin de réaction, à froid, avec NH4Cl saturé (acide doux qui détruit l'organomagnésien sans dégrader l'alcool formé).

### Q6
> [!INDICATION]
> Écrire une forme limite de Ph₃P=CH₂ avec séparation des charges. Quel sel pourrait donner cette espèce par déprotonation ?

#### Solution
Ph3P=CH2 appartient à la famille des **ylures de phosphonium** (réactif de Wittig). On peut l'obtenir à partir du **bromométhane CH3Br** (ou de l'iodométhane CH3I) par substitution nucléophile de l'halogène par PPh3, suivie d'une déprotonation par une base forte :

$$\mathrm{PPh_3 + CH_3Br \to [PPh_3CH_3]^+Br^- \xrightarrow{BuLi} Ph_3P{=}CH_2 + LiBr + C_4H_{10}}$$

### Q7
> [!INDICATION]
> Comparer le nombre de carbones des extrémités de 6 et de 9. Déterminer le devenir de chaque carbonyle de 6 sous l'action de Ph₃P=CH₂.

#### Solution
Le dialdéhyde 6 est `OHC-(CH2)8-CH(OTBDMS)-CH2-CH(CH3)-CH2-CH2-CHO` ; l'ylure de méthylène Ph3P=CH2 transforme chaque fonction aldéhyde en alcène terminal. Le constituant 7 est donc le diène :

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OTBDMS){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

Dans les formules topologiques ci-dessous, chaque point représente un carbone du squelette. Le méthyle en tirets est dirigé vers l'arrière comme dans 6. La configuration du carbone portant OTBDMS n'est pas spécifiée.

```text
                      OTBDMS
                      │
                      │   CH₃
                      │   ┊
      •   •   •   •   •   •   •
     ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
•═══•   •   •   •   •   •   •   •═══•
```

La réaction qui transforme 6 en 7 est la **réaction de Wittig**.

> [!METHODE]
> Règle de la réaction de Wittig : R–CHO + Ph3P=CHR' → R–CH=CHR' + Ph3P=O. Avec l'ylure de méthylène (R' = H), on obtient un alcène terminal.

### Q8
> [!INDICATION]
> Quel réactif clive sélectivement un éther silylé TBDMS ? (Penser au fluorure.) Quelle fonction est régénérée ?

#### Solution
Le TBAF apporte des ions fluorure qui clivent sélectivement la liaison Si–O. Après protonation de l'alcoolate, 8 est l'alcool libre correspondant.

$$\boxed{\mathrm{CH_2{=}CH{-}(CH_2)_8{-}CH(OH){-}CH_2{-}CH(CH_3){-}CH_2{-}CH_2{-}CH{=}CH_2}}$$

```text
                      OH
                      │
                      │   CH₃
                      │   ┊
      •   •   •   •   •   •   •
     ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
•═══•   •   •   •   •   •   •   •═══•
```

Le squelette et la configuration du carbone portant le méthyle sont conservés.

### Q9
> [!INDICATION]
> Repérer le carbone qui change de fonction entre 8 et 9. Comment varie son nombre d'oxydation ?

#### Solution
La transformation 8 → 9 appartient à la famille des **oxydations** : le réactif de Jones (ions dichromate Cr2O7²⁻ et H2SO4 dans l'acétone) oxyde l'**alcool secondaire** 8 en cétone 9, sans attaquer les doubles liaisons C=C dans ces conditions. Le carbone portant OH perd sa liaison C–H et gagne une liaison à l'oxygène. Son nombre d'oxydation passe de 0 à +II.

`9 = CH2=CH-(CH2)8-CO-CH2-CH(CH3)-CH2-CH2-CH=CH2`

### Q10
> [!INDICATION]
> Dans le schéma 2, suivre les deux carbones terminaux des doubles liaisons au cours de la propagation.

#### Solution
Le dégagement gazeux observé est de l'**éthylène** CH2=CH2 : la métathèse cyclisante de deux alcènes terminaux libère une molécule d'éthylène et crée la double liaison interne du cycle.

$$\mathrm{C_{18}H_{32}O\ (9) \longrightarrow C_{16}H_{28}O\ (11) + C_2H_4\,(g)}$$

### Q11
> [!INDICATION]
> Suivre la chaîne depuis le carbonyle, du côté du méthyle. Quels carbones de 9 restent dans le cycle ? Combien d'éthylènes doit-on retirer de deux molécules de 9 pour retrouver la formule des sous-produits ?

#### Solution
La métathèse cyclisante de 9 fournit un cycle à 15 chaînons. On numérote à partir du carbonyle C1 en passant par C2 puis par C3, porteur du méthyle. Après les deux groupes CH₂ en C4 et C5 viennent les deux carbones vinyliques conservés, puis huit CH₂ referment le cycle sur C1. La double liaison est donc **C6=C7**.

Les deux constituants de 11 sont les **(3R,6E)- et (3R,6Z)-3-méthylcyclopentadéc-6-én-1-ones**, de formule C₁₆H₂₈O. Les liaisons vers C5 et C8 sont de côtés opposés pour E et du même côté pour Z.

```text
      (3R,6E)                  (3R,6Z)

          •───────•                •───•
         ╱         ╲              ╱     ╲
    •───•           •        •───•       •
   ╱                │       ╱            │
  •                 │      •             │
  │                 │      │             │
  │                 •      │             •
  │                ╱       │              ╲
  │               •        │               •
  │      CH₃      ║        │      CH₃      ║
  │       ┊       ║        │       ┊       ║
  │       ┊       ║        │       ┊       ║
  •       •       •        •       •       •
   ╲     ╱ ╲     ╱          ╲     ╱ ╲     ╱
    •───•   •───•            •───•   •───•
    ║                        ║
    ║                        ║
    O                        O
```

Une première métathèse **intermoléculaire** entre deux molécules de 9 libère un éthylène et donne un dimère ouvert C₃₄H₆₀O₂. Une seconde métathèse, cette fois **intramoléculaire**, relie les deux extrémités restantes et libère un second éthylène. On obtient ainsi des dimères cycliques à 30 chaînons.

$$\mathrm{2\,C_{18}H_{32}O \longrightarrow C_{32}H_{56}O_2 + 2\,C_2H_4}$$

### Q12
> [!INDICATION]
> Quelles espèces s'adsorbent sur le métal ? Suivre le devenir de la double liaison et des deux atomes d'hydrogène jusqu'à la libération du produit.

#### Solution
Le palladium sur charbon est le **catalyseur hétérogène de l'hydrogénation** de la double liaison C=C de 11 en muscone 1 (C16H30O) ; le groupe C=O n'est pas touché dans ces conditions douces. Mécanisme (Horiuti–Polanyi) : adsorption dissociative de H2 à la surface du Pd (formation de 2 H adsorbés), adsorption de l'alcène, puis addition **syn** des deux atomes d'hydrogène (ajoutés du même côté de la double liaison) par migrations successives, et désorption de la cétone saturée, qui libère les sites catalytiques. Le charbon disperse le palladium et augmente la surface métallique accessible.

> [!METHODE]
> Hydrogénation catalytique sur métal (Pd, Pt, Ni) : addition syn de H2, chimiosélective (C=C réduit, C=O intact en conditions douces).

### Q13
> [!INDICATION]
> À quoi sert de transformer l'alcool 4 en éther silylé 5 avant la coupure oxydante des C=C ? Pourquoi le TBAF (F⁻) clive-t-il sélectivement ce groupe en fin de séquence ?

#### Solution
L'étape 4 → 5 **protège la fonction alcool** sous forme d'éther de tert-butyldiméthylsilyle (TBDMS). L'éther silylé est stable dans les conditions oxydantes de la coupure sélective des doubles liaisons C=C (5 → 6) et dans les conditions des étapes suivantes (Wittig) ; il est ensuite clivé sélectivement par le fluorure (TBAF), qui n'attaque pas le reste de la molécule. Les conditions de la coupure ne sont pas précisées. La protection évite une éventuelle oxydation de l'alcool et empêche que son proton ne consomme de l'ylure basique. Oxyder dès ce stade l'alcool en cétone exposerait aussi cette cétone à la réaction de Wittig.

### Q14
> [!INDICATION]
> Relier le pouvoir rotatoire à la longueur du trajet optique et à la concentration massique. Le rapport des deux valeurs spécifiques est-il physiquement admissible comme excès énantiomérique ?

#### Solution
Le **pouvoir rotatoire** α d'un constituant chiral est l'angle (en degrés) dont tourne le plan de polarisation d'une lumière monochromatique polarisée rectilignement qui traverse le constituant (ou sa solution) ; le pouvoir rotatoire spécifique est :

$$[\alpha]_\lambda^T = \frac{\alpha}{l\,c}$$

avec $l$ en dm et $c$ la concentration **massique** en g·cm⁻³. L'unité de $[\alpha]$ est donc °·dm⁻¹·g⁻¹·cm³. L'exposant −3 de cm dans l'unité imprimée est une coquille.

À 18 °C, à la raie D et dans le méthanol, le produit est lévogyre comme la (R)-(–)-muscone de référence. Les valeurs −12,6 et −12,5 sont très proches. La loi de Biot donnerait, pour un mélange des seuls énantiomères à pouvoirs rotatoires spécifiques comparables, un excès énantiomérique apparent de

$$\frac{-12{,}6}{-12{,}5}\times 100\,\%=100{,}8\,\%.$$

Ce résultat dépasse légèrement la limite physique de 100 %. Les incertitudes ne sont pas précisées et les concentrations diffèrent (0,9 et 5,0 mol·L⁻¹). Une grandeur intensive peut dépendre de la concentration. La mesure est **compatible avec une muscone presque énantiopure de configuration R**, sans permettre de chiffrer plus précisément sa pureté.

### Q15
> [!INDICATION]
> Dans les lignes du schéma 2 dites « dégénérées », comparer les espèces avant et après l'échange. Que verrait-on si l'on pouvait suivre un seul carbone ?

#### Solution
Une métathèse est dite **dégénérée** lorsque l'échange de fragments alkylidène redonne les mêmes espèces chimiques. Par exemple, dans le schéma 3, le méthylidène du ruthénium et le CH₂ terminal de l'alcène s'échangent. Une étoile fictive permet de suivre un carbone.

$$\begin{aligned}
&\mathrm{[M]{=}{}^{*}CH_2 + RCH{=}CH_2}\\
&\qquad\longrightarrow\mathrm{[M]{=}CH_2 + RCH{=}{}^{*}CH_2}.
\end{aligned}$$

Sans marquage, le bilan est nul. Ces échanges ont lieu en propagation dans le schéma 2.

### Q16
> [!INDICATION]
> Distinguer le complexe introduit, l'espèce formée après le départ d'un ligand et celle qui est régénérée à chaque tour de la boucle B–E.

#### Solution
Le **précurseur** est le complexe benzylidène **10** à deux ligands PCy₃. La perte d'une phosphine libère un site de coordination et donne le benzylidène actif $\mathrm{Cl_2(PCy_3)Ru{=}CHPh}$. Les étapes d'initiation marquées d'un astérisque le convertissent en méthylidène. C'est ce dernier qui est **le catalyseur régénéré dans la boucle B–E** du schéma 3.

$$\boxed{\mathrm{Cl_2(PCy_3)Ru{=}CH_2}}$$

### Q17
> [!INDICATION]
> Suivre le schéma 3 dans le sens A puis B à E. Distinguer l'ouverture du cycle à quatre atomes de la rupture de la liaison de coordination.

#### Solution
- **A** — Dissociation d'un ligand PCy₃ du précurseur 10.
- **B** — Coordination de l'alcène au ruthénium par sa liaison π.
- **C** — Cycloaddition [2+2] entre Ru=CH₂ et C=C, avec formation du métallacyclobutane.
- **D** — Cycloréversion [2+2] selon l'autre paire de liaisons. L'alcène formé reste coordonné au ruthénium.
- **E** — Dissociation de cet alcène et régénération du méthylidène de ruthénium.

> [!METHODE]
> Mécanisme de Chauvin de la métathèse : [M]=CR2 + R'CH=CHR' → métallacyclobutane → [M]=CHR' + R2C=CHR'. Une cycloaddition [2+2] est suivie d'une cycloréversion [2+2].

## Partie 2 — Justification de la voie de synthèse employée (Q18–Q22)

Cette partie exploite le tableau de Kirkland et Grubbs (Q18–Q21) pour expliquer l'échec de la voie courte (schéma 4) et le succès de la voie Ando (Q22). **Rappel de cours** : la métathèse cyclisante (RCM) d'un diène à deux doubles liaisons terminales de type =CH₂ forme un cycloalcène + éthylène ; son rendement dépend du catalyseur et de l'encombrement stérique des doubles liaisons (formation gênée du métallacyclobutane) ; un contrôle cinétique signifie que le rendement reflète les vitesses relatives, sans rééquilibration thermodynamique. G désigne –CO2Et.

### Q18
> [!INDICATION]
> Repérer les deux groupes G et tous les substituants des carbones vinyliques de l'expérience 1. Vérifier la conservation des carbones lors de la fermeture du cycle.

#### Solution
Dans l'expérience 1, le diène porte deux groupes G = –CO₂Et et un méthyle sur l'un des carbones vinyliques. Les deux CH₂ terminaux donnent l'éthylène. En notant « cyclo » la fermeture entre le premier et le dernier carbone du motif entre crochets, on obtient

$$\begin{aligned}
&\mathrm{CH_2{=}CH{-}CH_2{-}C(G)_2{-}CH_2{-}C(CH_3){=}CH_2}\\
&\quad\longrightarrow \mathrm{cyclo\!{-}[C(G)_2{-}CH_2{-}C(CH_3){=}CH{-}CH_2]+CH_2{=}CH_2}.
\end{aligned}$$

Le produit cyclique est le **3-méthylcyclopent-3-ène-1,1-dicarboxylate de diéthyle**.

### Q19
> [!INDICATION]
> Comparer la taille des cycles et le nombre de substituants de chaque double liaison. Combien de CH₂ séparent le carbone portant les deux groupes G de l'alcène méthylé ?

#### Solution
Les expériences 2 et 3 forment toutes deux un cycle à sept chaînons à partir d'un alcène monosubstitué et d'un alcène 1,1-disubstitué. Dans l'expérience 2, deux CH₂ séparent C(G)₂ de C(CH₃)=CH₂. Dans l'expérience 3, il n'en reste qu'un, l'autre CH₂ étant passé sur l'autre bras du diène. La **proximité des deux groupes volumineux G** accroît la gêne stérique au voisinage de l'alcène déjà le plus encombré. Elle peut freiner son approche du ruthénium et la formation du métallacyclobutane, ce qui explique la chute du rendement de 96 % à 25 % avec 10.

### Q20
> [!INDICATION]
> Comparer les expériences 4 et 5, puis examiner ce que les substrats 6 et 7 ont en commun. Un changement de catalyseur modifie-t-il une constante d'équilibre ?

#### Solution
L'effet de l'encombrement se retrouve avec 10. À taille de cycle et position des groupes G identiques, remplacer l'éthyle de l'expérience 4 par un tert-butyle dans l'expérience 5 fait passer le rendement de **93 % à 0 %**. Dans les expériences 6 et 7, les deux doubles liaisons de départ sont 1,1-disubstituées. Le rendement est nul dans les deux cas, que le cycle visé ait cinq ou six chaînons.

Ces résultats suggèrent un **contrôle cinétique**. L'encombrement ralentit les étapes nécessitant l'approche du catalyseur. Pour un même substrat, les rendements peuvent changer fortement avec le catalyseur, alors que celui-ci ne modifie pas la constante d'équilibre.

### Q21
> [!INDICATION]
> Comparer pour chaque complexe l'écart de rendement entre les substrats les plus et les moins encombrés. Que signifie la sélectivité vis-à-vis de ces substrats ?

#### Solution
Avec le complexe 14, les rendements des expériences 1 à 7 valent respectivement 100 %, 100 %, 96 %, 100 %, 96 %, 93 % et 61 %. L'encombrement peut encore pénaliser la cyclisation, surtout dans l'expérience 7, mais 14 transforme même les substrats 5 à 7 qui ne cyclisent pas avec 10. **14 tolère donc mieux les alcènes encombrés. Le complexe 10 est le plus sélectif en faveur des doubles liaisons peu encombrées.**

### Q22
> [!INDICATION]
> Comparer les deux extrémités de 12 à celles de 9. Repérer dans 13 les doubles liaisons conservées et celle que la métathèse a formée.

#### Solution
La voie courte (schéma 4) laissait intacte la double liaison trisubstituée issue du citronellal, (CH3)2C=CH– ; le complexe 10 réagit difficilement avec cet alcène encombré de 12. Deux molécules de 12 réagissent donc entre elles par leurs doubles liaisons terminales peu encombrées, avec départ d'éthylène. Le solide cireux 13 est le **dimère ouvert** qui conserve les deux doubles liaisons trisubstituées. La voie Ando (schéma 1) **coupe d'abord les deux doubles liaisons (coupure oxydante 5 → 6) et reconstruit des alcènes terminaux monosubstitués** (Wittig 6 → 7) : la métathèse cyclisante avec 10 y est alors rapide et efficace, ce qui conduit majoritairement au cycloalcène 11 puis à la muscone 1. La voie du schéma 1 est donc plus favorable à l'obtention de 1.

> [!METHODE]
> RCM et catalyse : les alcènes terminaux (monosubstitués) sont les meilleurs substrats pour le catalyseur de Grubbs 10 ; la présence d'une double liaison disubstituée n'exclut toutefois pas une cyclisation efficace avec 10 (expériences 1, 2 et 4). En conception de synthèse, on peut transformer une C=C encombrée en alcène terminal (ozonolyse + Wittig) pour rendre la RCM efficace.

## Problème 2 — Chimie analytique et contrôle d'innocuité d'un après-rasage

## Partie 1 — Optimisation de la méthode de détection UV-visible (Q23–Q33)

Cette partie met en place la spectrophotométrie UV-visible de l'atranol AH et du chloroatranol (formes acide AH et basique A⁻). **Rappels de cours** : solution tampon = mélange acide faible/base conjuguée, pH ≈ pKa ± 1, pouvoir tampon maximal à pH = pKa ; loi de Beer-Lambert Abs = εLc (valable en solution diluée) ; Henderson-Hasselbalch : pH = pKa + log([A⁻]/[AH]) ; effet bathochrome = déplacement des bandes vers les grandes longueurs d'onde quand le gap HO–BV diminue ; cuves en quartz car transparentes dès 190 nm.

### Q23
> [!INDICATION]
> À quelles perturbations le pH d'un tampon résiste-t-il ? Pour le phosphate, compter les électrons de valence et comparer les charges formelles des différentes représentations. Envisager ensuite des protonations successives.

#### Solution
Le pH d'une **solution tampon** varie peu lors d'une dilution modérée ou de l'ajout de petites quantités d'acide ou de base. Un mélange d'un acide faible et de sa base conjuguée en concentrations voisines joue ce rôle autour du pKa du couple (zone pKa ± 1).

L'ion phosphate PO₄³⁻ possède $5+4\times6+3=32$ électrons de valence, soit 16 doublets. Voici une forme de Lewis et l'hybride de résonance, en projection. Les nombres entre parenthèses indiquent les doublets non liants de chaque oxygène. Dans l'hybride, chaque trait pointillé représente une liaison d'ordre moyen 1,25.

```text
         O(2)                     O
         ║                        ┊
 (3)O⁻───P───O⁻(3)            O┄┄┄P┄┄┄O
         │                        ┊
         O⁻(3)                    O
     Forme limite             Hybride (3−)
```

La double liaison P=O peut être placée sur chacun des quatre oxygènes. Les **quatre formes limites équivalentes** évitent la séparation supplémentaire de charges qu'imposeraient quatre liaisons simples (P⁺ et quatre O⁻). Elles placent les charges négatives sur l'oxygène, plus électronégatif que P. Dans l'hybride tétraédrique, les quatre liaisons ont le même ordre $(2+3)/4$ et chaque O porte en moyenne une charge formelle de $-3/4$.

En protonant progressivement PO₄³⁻, par exemple avec un acide fort, on peut obtenir les couples HPO₄²⁻/PO₄³⁻ (pKa = 12,4), H₂PO₄⁻/HPO₄²⁻ (7,2) ou H₃PO₄/H₂PO₄⁻ (2,1). Ce dernier convient à pH 2,5. À pH 9,8, éloigné des trois pKa, le pouvoir tampon des seuls phosphates est faible.

### Q24
> [!INDICATION]
> Comparer les positions des deux groupes OH par rapport à CHO et à CH₃. Sur la figure 4, suivre les deux bandes de la courbe en pointillés attribuée à l'atranol.

#### Solution
L'atranol est le 2,6-dihydroxy-4-méthylbenzaldéhyde. Les deux hydroxyles phénoliques, tous deux en ortho du groupe –CHO, sont équivalents. En enlevant H⁺ à l'un d'eux, on obtient l'**ion atranolate**. Voici une forme de Lewis de l'anion, avec le nombre de doublets non liants entre parenthèses après chaque oxygène.

```text
           O⁻(3)
           │
     CH ── C ══ C ── C(═O(2))─H
     ║          │
H₃C─ C ── CH ══ C ── O(2)─H
```

La charge négative peut se délocaliser sur le cycle et sur l'oxygène du carbonyle. À pH 9,8, les deux maxima de la courbe en pointillés de l'atranol se lisent vers **295 nm et 395 nm**, contre 284 nm et 350 nm pour AH (figure 4).

### Q25
> [!INDICATION]
> Calculer les deux écarts HO–BV du tableau 2. Quel lien existe-t-il entre l'énergie d'un photon et sa longueur d'onde ?

#### Solution
Le tableau 2 donne les énergies des OM frontalières ; l'écart HO–BV vaut :

$$\Delta E(\mathrm{atranol}) = -1{,}3 - (-10{,}1) = 8{,}8\ \mathrm{eV}$$

$$\Delta E(\mathrm{atranolate}) = 4{,}1 - (-1{,}5) = 5{,}6\ \mathrm{eV}$$

La déprotonation relève davantage l'énergie de la HO que celle de la BV. La diminution de l'écart HO–BV suggère une transition de plus basse énergie, donc, d'après $\lambda=hc/\Delta E$, une absorption à plus grande longueur d'onde. **L'accord est qualitatif.** Assimiler les écarts d'orbitales aux énergies des photons donnerait environ 141 et 221 nm (avec $hc\simeq1\,240\ \mathrm{eV\,nm}$), loin des maxima observés.

### Q26
> [!INDICATION]
> Quel matériau couvre la totalité de l'intervalle étudié, y compris son extrémité à 250 nm ? Consulter les domaines de transparence fournis.

#### Solution
Le choix du matériau des cuves est dicté par sa **transparence dans l'UV** : d'après le tableau des domaines de transparence, le quartz transmet de 190 à 2500 nm, alors que le verre coupe en dessous de 320 nm et que les seuils des plastiques sont de 340 nm pour le PS et de 285 nm pour le PMMA. L'étude spectrophotométrique porte entre 250 et 500 nm (pics à 284, 350, 358 nm) : seul le **quartz** est transparent sur tout ce domaine. Sa fragilité et son coût sont secondaires devant cette exigence optique.

### Q27
> [!INDICATION]
> Les spectres ont été enregistrés à concentration et trajet optique identiques. Pour chaque molécule, comparer les hauteurs des maxima aux deux pH.

#### Solution
À concentration et trajet optique identiques, l'absorbance la plus élevée donne la meilleure sensibilité dans le domaine de Beer-Lambert. À pH 2,5, les maxima à 284 nm valent environ 1,27 pour l'atranol et 0,66 pour le chloroatranol. À pH 9,8, les maxima respectifs n'atteignent qu'environ 1,06 et 0,57 (figure 4). On retient donc pour les formes acides prédominantes

$$\boxed{\text{atranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

$$\boxed{\text{chloroatranol : } \lambda = 284\ \mathrm{nm},\ \mathrm{pH} = 2{,}5}$$

(Les bandes de grande longueur d'onde — 350 nm pour l'atranol, 358 nm pour le chloroatranol à pH 2,5 — sont moins intenses et se recouvrent largement.)

### Q28
> [!INDICATION]
> Comparer les positions des deux maxima de chaque forme acide avec les longueurs d'onde retenues. Quel intérêt présente une deuxième mesure dans un mélange complexe ?

#### Solution
Le détecteur UV de l'HPLC enregistre en continu l'absorbance à deux longueurs d'onde. **284 nm** est la bande intense commune à l'atranol et au chloroatranol sous leurs formes acides AH : voie de détection **sensible**. **354 nm** est un compromis entre les pics de grande longueur d'onde de AH (350 nm et 358 nm) : les deux analytes y absorbent encore, avec des intensités relatives différentes. La double détection à 284 nm et 354 nm fournit donc deux chromatogrammes simultanés, l'un plus sensible et l'autre susceptible de limiter les interférences, ce qui fiabilise l'identification des deux pics (le rapport des absorbances A284/A354 est caractéristique de chaque composé).

### Q29
> [!INDICATION]
> Quelle loi relie l'absorbance à la concentration ? Que mesurerait-on avec une cuve contenant seulement le milieu tampon ?

#### Solution
À pH = 2, seule la forme AH est présente ; la loi de Beer-Lambert donne :

$$\boxed{\operatorname{Abs}(\mathrm{AH}) = \varepsilon(\mathrm{AH})\,L\,c}$$

On suppose la loi de Beer-Lambert applicable à la concentration étudiée (lumière monochromatique, solution assez diluée pour négliger les interactions entre solutés). **Seule AH contribue à l'absorbance mesurée** à cette longueur d'onde, le signal de la cuve, du solvant et du tampon étant négligeable ou retranché par un blanc.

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

On peut isoler $\alpha$ à condition de choisir une longueur d'onde telle que $\operatorname{Abs}(\mathrm{A}^-)\ne\operatorname{Abs}(\mathrm{AH})$.

$$\boxed{\alpha = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}(\mathrm{AH})}}$$

> [!METHODE]
> Mélange de deux espèces absorbantes : Abs = (1−α)Abs(AH) + αAbs(A⁻) (additivité de Beer-Lambert), avec α fraction molaire de A⁻.

### Q32
> [!INDICATION]
> Exprimer séparément α et 1−α à l'aide de Q31 avant de former le rapport des concentrations. Vérifier le dénominateur imprimé dans le sujet.

#### Solution
Pour $0<\alpha<1$, en assimilant le rapport des activités à celui des concentrations, on a $[\mathrm{A}^-]/[\mathrm{AH}]=\alpha/(1-\alpha)$. La relation de Henderson-Hasselbalch du couple AH/A⁻ s'écrit

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{\alpha}{1-\alpha}$$

Avec l'expression de α obtenue en Q31 :

$$\frac{\alpha}{1-\alpha} = \frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}$$

$$\boxed{\mathrm{pH} = \mathrm{p}K_a + \log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}}}$$

**Coquille de l'énoncé (page 12).** Le dénominateur imprimé $\operatorname{Abs}(\mathrm{A}^-)-\operatorname{Abs}(\mathrm{AH})$ donnerait $\alpha$ sous le logarithme. Le rapport requis est $\alpha/(1-\alpha)$, d'où le dénominateur $\operatorname{Abs}(\mathrm{A}^-)-\operatorname{Abs}$ obtenu ci-dessus.

### Q33
> [!INDICATION]
> Quelle valeur prend le logarithme lorsque les concentrations des deux formes sont égales ? Traduire cette condition sur l'absorbance.

#### Solution
Méthode : à une longueur d'onde λ fixée (par exemple 395 nm pour l'atranol), préparer des solutions de concentration c en atranol (ou chloroatranol) à des pH croissant de 2 à 12 (milieu tamponné), mesurer Abs(AH) à pH = 2, Abs(A⁻) à pH = 12, puis Abs à chaque pH. Réserver les absorbances limites au calcul des références. Pour les points intermédiaires où $0<\alpha<1$, tracer d'après Q32

$$\log\frac{\operatorname{Abs} - \operatorname{Abs}(\mathrm{AH})}{\operatorname{Abs}(\mathrm{A}^-) - \operatorname{Abs}} = f(\mathrm{pH})$$

On obtient une droite de pente 1 ; le **pKa est le pH pour lequel le logarithme s'annule**, c'est-à-dire où Abs = (Abs(AH) + Abs(A⁻))/2 (α = 1/2). C'est la valeur ainsi déterminée par Boeye et coauteurs (pKa = 8,23 pour l'atranol ; 6,98 pour le chloroatranol).

## Partie 2 — Optimisation de la séparation chromatographique (Q34–Q37)

Cette partie exploite les chromatogrammes de la figure 5 (détection à 284 et 354 nm). **Rappels de cours** : en HPLC en phase inverse (stationnaire apolaire C18, mobile polaire eau/méthanol), le facteur de rétention k = (tR − t0)/t0 diminue quand le pouvoir éluant de la phase mobile augmente (plus de méthanol) ; la rétention est d'autant plus forte que l'affinité relative du soluté pour les chaînes C18 est élevée. Pour attribuer les courbes, tenir compte du milieu acide de la phase mobile.

### Q34
> [!INDICATION]
> Dans la phase mobile acide, quelles courbes de la figure 4 utiliser pour comparer les réponses du détecteur aux deux longueurs d'onde ?

#### Solution
La phase mobile contient de l'acide phosphorique. On utilise donc les spectres des formes acides de la figure 4. La bande à 284 nm est intense pour les deux analytes (coefficient d'absorption molaire ε élevé), tandis qu'à 354 nm on se situe sur la bande de grande longueur d'onde, moins intense. Les pics sont donc plus hauts à 284 nm :

$$\boxed{\text{courbe supérieure : détection à } 284\ \mathrm{nm}}$$

$$\boxed{\text{courbe inférieure : détection à } 354\ \mathrm{nm}}$$

### Q35
> [!INDICATION]
> Quels types de liaisons trouve-t-on à la surface des billes greffées ? Comparer avec les molécules de la phase mobile et consulter les moments dipolaires fournis.

#### Solution
La phase stationnaire est constituée de billes de silice greffées par des chaînes octadécyle C18 : les liaisons C–C et C–H de ces chaînes sont peu ou pas polarisées. La surface est donc **apolaire** et interagit avec les solutés surtout par dispersion de London. La phase mobile (méthanol + eau) est formée de petites molécules polaires (moments dipolaires 1,7 D et 1,8 D) capables de liaisons hydrogène → phase **polaire**.

### Q36
> [!INDICATION]
> Comparer les volumes de polarisabilité de l'eau et du méthanol. Comment la solvatation des cycles aromatiques influe-t-elle sur le temps passé dans la colonne ?

#### Solution
Le méthanol, moins polaire et plus polarisable que l'eau (volumes de polarisabilité respectifs de 3,3 et 1,45 en unités de $10^{-30}\,\mathrm{m^3}$), interagit mieux par dispersion avec la partie aromatique des deux molécules. Quand sa proportion augmente, les analytes sont mieux solvatés dans la phase mobile et passent moins de temps sur les chaînes C18. **Les temps de rétention diminuent** à débit constant. Le chloroatranol, initialement plus retenu (11,5 min contre 6,0 min à 50 % de méthanol), est le plus affecté.

### Q37
> [!INDICATION]
> Comment tester l'attribution d'un pic si un constituant de la matrice possède un temps de rétention voisin de celui d'un étalon ?

#### Solution
La double détection à 284 nm (sensible, peu sélective) et à 354 nm (plus sélective ; rapport d'absorbance caractéristique de chaque analyte) fournit deux chromatogrammes complémentaires : elle permet de conforter l'attribution des pics (coïncidence des temps de rétention et rapport A284/A354) et de réduire les interférences de la matrice. C'est un gain de fiabilité et de sélectivité pour le contrôle.

## Partie 3 — Autour de la phase mobile chromatographique (Q38–Q48)

Cette partie étudie le diagramme binaire isobare liquide-vapeur méthanol-eau (figure 6) et sa comparaison au modèle idéal (figure 7). **Rappels de cours** : dans un diagramme isobare T = f(x), le domaine liquide est sous la courbe d'ébullition, le domaine vapeur au-dessus de la courbe de rosée, et entre les deux le système est diphasé L + V ; règle de Gibbs à p fixée : v = C − φ + 1 (C = 2) ; conodale horizontale + règle des moments pour les quantités de matière ; distillation fractionnée : le plus volatil en tête, nombre de plateaux par vaporisations et condensations successives ; loi de Van't Hoff dlnK°/dT = ΔrH°/(RT²), intégrée à ΔH° constante.

### Q38
> [!INDICATION]
> Partir d'un mélange liquide à basse température et suivre son chauffage à composition globale fixée. À quoi correspondent les deux frontières rencontrées ?

#### Solution
- Domaine **A** (sous la courbe D) : une seule phase, **liquide homogène** L (méthanol et eau mélangés) ;
- Domaine **B** (entre les deux courbes) : deux phases en équilibre, **liquide L + vapeur V** ;
- Domaine **C** (au-dessus de la courbe E) : une seule phase, **vapeur homogène** V.

Dans chaque phase, les deux espèces méthanol et eau sont présentes. La courbe **D** (bord inférieur du domaine diphasé) est la **courbe d'ébullition** ; la courbe **E** (bord supérieur) est la **courbe de rosée**.

### Q39
> [!INDICATION]
> Le domaine liquide A s'étend-il sur toutes les fractions molaires (miscibilité totale ou partielle) ? Conséquence pour la phase mobile HPLC (variation continue de la composition méthanol/eau) ?

#### Solution
Le domaine liquide A s'étend sur toutes les fractions molaires (pas de lacune de miscibilité liquide-liquide) : **le méthanol et l'eau sont totalement miscibles à l'état liquide**. Conséquence pour l'HPLC : la phase mobile méthanol/eau reste un **liquide homogène quelle que soit sa composition** ; on peut faire varier continûment (voire en gradient) le pourcentage de méthanol sans risque de démixtion dans la pompe ou dans la colonne.

### Q40
> [!INDICATION]
> Comparer les interactions de l'eau et du méthanol entre eux et celles qui existent dans chaque liquide pur. Quelle est l'importance de la partie hydrophobe du méthanol ?

#### Solution
L'eau et le méthanol sont de petites molécules polaires possédant un groupe –OH à la fois donneur et accepteur de **liaisons hydrogène** ; les interactions eau–méthanol (liaisons H) sont du même ordre que les interactions eau–eau et méthanol–méthanol, et la courte chaîne méthyle ne rompt pas ce réseau : les deux liquides sont miscibles en toutes proportions (à la différence des alcools à longue chaîne, qui ne le sont pas).

### Q41
> [!INDICATION]
> Calculer n(MeOH) = ρV/M et n(eau) = ρV/M (V = 50 mL, masses molaires 32,0 et 18,0 g/mol, masses volumiques du tableau), puis x(MeOH) = n(MeOH)/(n total).

#### Solution
Quantités de matière pour V = 50 mL = 50·10⁻⁶ m³ :

$$\begin{aligned}
n_{\mathrm{MeOH}} &= \frac{\rho_{\mathrm{MeOH}} V}{M_{\mathrm{MeOH}}}\\
&= \frac{791{,}4 \times 50\cdot10^{-6}}{32{,}0\cdot10^{-3}} \\
&\simeq 1{,}24\ \mathrm{mol}.
\end{aligned}$$

$$n_{\mathrm{eau}} = \frac{998{,}2 \times 50\cdot10^{-6}}{18{,}0\cdot10^{-3}} \simeq 2{,}77\ \mathrm{mol}$$

$$\boxed{x_{\mathrm{MeOH}} = \frac{1{,}24}{1{,}24 + 2{,}77} \approx 0{,}31}$$

### Q42
> [!INDICATION]
> Tracer la verticale de composition globale du mélange dans la figure 6. Que devient la vitesse de chauffage pendant la vaporisation ? Dénombrer les paramètres intensifs indépendants à pression fixée.

#### Solution
Pour la fraction molaire globale $z\simeq0{,}308$, la verticale de la figure 6 coupe la courbe d'ébullition vers **351 K** (première bulle, instant $t_1$) puis la courbe de rosée vers **365 K** (dernière goutte, instant $t_2$). À puissance constante, une partie de la chaleur sert à vaporiser le mélange entre ces deux instants. La pente de $T(t)$ diminue puis augmente à nouveau, **sans palier**.

```text
T (K)
375 │                                  ●
    │                                 ╱
    │                                ╱
365 │                             .─●
    │                     __..──‾‾
    │             __..──‾‾
    │      _..──‾‾
351 │     ●
    │    ╱
    │   ╱
    │  ╱
335 │ ●
    └─────┬─────────────────────────┬─────→ t
          t₁                        t₂
      L             L + V              V
vₚ    2               1                2
```

Avec deux constituants et $\varphi$ phases, la variance à pression fixée est $v_p=2+1-\varphi$. Les variances avant fixation de la pression seraient respectivement 3, 2 et 3.

- **Liquide seul, puis vapeur seule** — $v_p=2$ (température et composition). Pour le mélange M de composition imposée, seule la température varie sur ces portions.
- **Liquide et vapeur** — Les trois variables $T$, $x_L$ et $y_V$ sont liées par deux égalités de potentiels chimiques, une par constituant. Il reste donc $v_p=3-2=1$. Choisir la température fixe les deux compositions. La composition globale impose alors les proportions des phases.

### Q43
> [!INDICATION]
> Tracer l'horizontale à 358 K sur la figure 6. Identifier ses intersections avec les deux courbes, puis écrire les bilans de matière total et en méthanol.

#### Solution
À 358 K, l'horizontale de la figure 6 donne les fractions molaires de méthanol **$x_L\simeq0{,}14$ dans le liquide** et **$y_V\simeq0{,}50$ dans la vapeur**, soit respectivement 0,86 et 0,50 pour l'eau. La vapeur est enrichie en méthanol.

En notant $n$ la quantité totale, les bilans s'écrivent

$$\begin{aligned}
n_L+n_V &= n,\\
x_L n_L+y_V n_V &= zn.
\end{aligned}$$

Avec $n\simeq4{,}009\ \mathrm{mol}$ et $z\simeq0{,}3084$ avant arrondi en Q41, la règle des moments donne

$$\begin{aligned}
n_L &= n\frac{y_V-z}{y_V-x_L}\\
&\simeq 2{,}13\ \mathrm{mol},\\
n_V &= n-n_L\\
&\simeq 1{,}88\ \mathrm{mol}.
\end{aligned}$$

On multiplie la quantité de chaque phase par la fraction molaire du constituant dans cette phase. Les valeurs sont approchées, compte tenu de la lecture graphique.

| Phase | Méthanol (mol) | Eau (mol) |
|---|---:|---:|
| Liquide | 0,30 | 1,83 |
| Vapeur | 0,94 | 0,94 |
| Total | 1,24 | 2,77 |

> [!METHODE]
> Système diphasé binaire à T fixée : conodale horizontale (x_L, y_V) + règle des moments n_L/n_V = (y_V − z)/(z − x_L). Le constituant le plus volatil s'enrichit dans la vapeur.

### Q44
> [!INDICATION]
> À partir de la composition de M, lire la composition de la première vapeur. Si on la condense entièrement, quelle composition a le liquide à vaporiser à l'étage suivant ?

#### Solution
Le méthanol est le constituant le plus volatil (température d'ébullition voisine de 338 K, contre 373 K pour l'eau). La vapeur est toujours plus riche en méthanol que le liquide pour un mélange des deux espèces. Il n'y a pas d'azéotrope. On peut donc tendre vers le **méthanol pur en tête de colonne**.

Sur la figure 6, on part de la courbe d'ébullition à $x=0{,}308$ et on rejoint horizontalement la courbe de rosée. La condensation totale de cette vapeur donne le liquide suivant, obtenu en redescendant verticalement sur la courbe d'ébullition. Les pointillés de la figure 7 complètent la lecture sous les étiquettes de la figure 6.

| Équilibre | Température (K) | Fraction de méthanol du liquide | Fraction de méthanol de la vapeur |
|---|---:|---:|---:|
| 1 | 351 | 0,308 | 0,68 |
| 2 | 343 | 0,68 | 0,86 à 0,87 |
| 3 | 340 | 0,86 à 0,87 | environ 0,95 |
| 4 | 339 | environ 0,95 | 0,98 |

La troisième vapeur est à la limite de lecture du seuil (environ 0,947). On retient **quatre étages théoriques** pour dépasser strictement 0,95, soit le bouilleur et trois plateaux si l'on compte séparément le premier équilibre.

### Q45
> [!INDICATION]
> Écrire les activités du constituant dans chacune des deux phases, puis le quotient de réaction de sa vaporisation à l'équilibre.

#### Solution
On note $x_i=x_i^{\mathrm L}$ et $y_i=x_i^{\mathrm G}$. À l'équilibre liquide-vapeur, les potentiels chimiques de chaque constituant sont égaux. Pour le liquide idéal, on prend $a_i^{\mathrm L}=x_i$ en négligeant l'effet de la pression sur le liquide pur. Pour le mélange de gaz parfaits, $a_i^{\mathrm G}=y_i p/p^\circ$. Ainsi

$$\mu_i^\circ(l) + RT\ln x_i = \mu_i^\circ(g) + RT\ln\frac{y_i\,p}{p^\circ}$$

Pour la vaporisation de $C_i$, la différence $\mu_i^\circ(g)-\mu_i^\circ(l)$ vaut $\Delta_{\mathrm{vap}}G_i^\circ=-RT\ln K_i^\circ(T)$. En regroupant les logarithmes puis en divisant par $RT$, on obtient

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

$$\ln K_i^\circ(T) = -\frac{\Delta_{\mathrm{vap}}H_i^\circ}{R}\frac{1}{T} + \text{constante}$$

À la température d'ébullition $T_i^{\text{éb}}$ du constituant pur sous la pression $p$, les deux fractions molaires valent 1. La Q45 donne alors $K_i^\circ(T_i^{\text{éb}})=p/p^\circ$. En soustrayant les valeurs du logarithme aux deux températures, on obtient

$$\begin{aligned}
\ln K_i^\circ(T)-\ln K_i^\circ(T_i^{\text{éb}})
&=\ln\frac{y_i p}{x_i p^\circ}-\ln\frac{p}{p^\circ}\\
&=\ln\frac{y_i}{x_i}.
\end{aligned}$$

Les termes de pression s'éliminent donc et il vient

$$\boxed{\ln\frac{x_i^{\mathrm G}}{x_i^{\mathrm L}}=\frac{\Delta_{\mathrm{vap}}H_i^\circ}{R}\left(\frac{1}{T_i^{\text{éb}}}-\frac{1}{T}\right)}$$

### Q48
> [!INDICATION]
> Lire la légende de la figure 7 puis comparer, pour une même fraction molaire, les températures d'ébullition expérimentale et calculée.

#### Solution
Dans la figure 7, pour une fraction molaire de méthanol de 0,30, la température d'ébullition expérimentale (pointillés) est voisine de 351 K, contre 358 K pour le modèle idéal (trait plein). Le mélange méthanol-eau **n'est pas idéal** (écarts à la loi de Raoult, liés au fait que les interactions eau–méthanol diffèrent des interactions entre molécules identiques, notamment à cause des liaisons hydrogène).

## Partie 4 — Détection électrochimique (Q49–Q54)

Cette partie décrit le dispositif à trois électrodes et l'électrode de référence Ag/AgCl. **Rappels de cours** : le potentiostat contrôle le potentiel de l'électrode de travail par rapport à la référence, le courant passant par la contre-électrode ; électrode de référence Ag/AgCl : E = E°(Ag⁺/Ag) + (RT/F)ln(Ks/[Cl⁻]) ; pour un couple rapide, la pente de la courbe i–E est forte au voisinage de l'équilibre. Sur un plateau de diffusion, le courant limite est proportionnel à la concentration. L'étalonnage permet de vérifier la réponse à un potentiel donné.

### Q49
> [!INDICATION]
> Distinguer les deux bornes entre lesquelles on mesure la tension et les deux bornes par lesquelles passe le courant. Où placer un voltmètre de très grande résistance ?

#### Solution
Schéma du système à trois électrodes relié au potentiostat :

```text
   ┌───────────────── Potentiostat ───────────────────────┐
   │   Référence          Travail        Contre-électrode │
   └──────┬──────────────────┬──────────────────┬─────────┘
          │ i ≈ 0            │ i                │ −i
  │       │                  │                  │       │
  │  Ag/AgCl/KCl       carbone vitreux          or      │
  │  (3 mol/L)                                          │
  │                 solution à analyser                 │
  └─────────────────────────────────────────────────────┘
```

Le potentiostat mesure la tension entre travail et référence à haute impédance. Il ajuste le courant entre travail et contre-électrode pour maintenir cette tension à la consigne.

- **Électrode de travail** (carbone vitreux) : c'est le siège de la réaction étudiée (oxydation de l'atranol ou du chloroatranol) ; le potentiostat en impose le potentiel ;
- **électrode de référence** (Ag/AgCl) : elle définit le potentiel de référence ; (quasi) aucun courant ne la traverse grâce au potentiostat ;
- **contre-électrode** (or) : elle assure le passage du courant dans la cellule (réaction complémentaire, par exemple réduction du dioxygène dissous) et ferme le circuit électrique, protégeant ainsi l'électrode de référence.

### Q50
> [!INDICATION]
> À quelle échelle la structure d'un verre se distingue-t-elle de celle d'un cristal ? Relier les propriétés données au transport des électrons et aux réactions parasites.

#### Solution
Un **matériau vitreux** est un solide **amorphe**, dépourvu d'ordre périodique à longue distance. Sa structure désordonnée est figée. On peut par exemple obtenir un verre en refroidissant un liquide assez vite pour éviter sa cristallisation.

Le carbone vitreux convient comme électrode de travail parce qu'il combine une **large fenêtre (domaine) d'inertie électrochimique** — peu de réactions parasites de l'électrode ou du solvant entre 0,5 et 1,2 V —, une grande inertie chimique, une bonne conductivité électronique et une dureté comparable à celle du verre : surface reproductible et potentiel contrôlable sur un large domaine.

### Q51
> [!INDICATION]
> Identifier les deux modes de conduction dans l'électrode. Quel équilibre impose l'activité des ions Ag⁺ en présence d'AgCl solide et d'ions chlorure ? Combiner cet équilibre avec la loi de Nernst.

#### Solution
- Conducteur **électronique** de l'électrode de référence : Ag(s) ; conducteur **ionique** : la solution aqueuse de KCl 3 mol·L⁻¹ (ions K⁺ et Cl⁻) ;
- Couple rédox dont les deux espèces conjuguées sont présentes dans l'électrode : **AgCl(s)/Ag(s)** (en présence des ions Cl⁻ de la solution), soit AgCl(s) + e⁻ ⇌ Ag(s) + Cl⁻.

À 298 K, la présence du solide AgCl impose $K_s=a(\mathrm{Ag^+})\,a(\mathrm{Cl^-})$ avec $\mathrm{p}K_s=9{,}75$. La loi de Nernst pour Ag⁺/Ag donne

$$\begin{aligned}
E &= E^\circ(\mathrm{Ag^+/Ag})+\frac{RT}{F}\ln a(\mathrm{Ag^+})\\
&= E^\circ(\mathrm{Ag^+/Ag})+\frac{RT}{F}\ln\frac{K_s}{a(\mathrm{Cl^-})}.
\end{aligned}$$

En première approximation, on remplace $a(\mathrm{Cl^-})$ par $[\mathrm{Cl^-}]/c^\circ$ avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Ainsi

$$E\simeq E^\circ(\mathrm{Ag^+/Ag})+\frac{RT}{F}\ln\frac{K_s c^\circ}{[\mathrm{Cl^-}]}.$$

$$E = 0{,}80 + 0{,}059\,\log\frac{10^{-9{,}75}}{3}$$

$$\boxed{E \approx 0{,}197\ \mathrm{V} \approx 0{,}20\ \mathrm{V/ESH}}$$

### Q52
> [!INDICATION]
> À 3 mol·L⁻¹, quelle approximation de Q51 devient discutable ? Quel sens de variation de l'activité des chlorures expliquerait l'écart ?

#### Solution
À 3 mol·L⁻¹, la solution est concentrée. Il faut tenir compte de l'**activité** $a(\mathrm{Cl^-})=\gamma_{\mathrm{Cl^-}}[\mathrm{Cl^-}]/c^\circ$. Par rapport à Q51, la correction est $-0{,}059\log\gamma_{\mathrm{Cl^-}}$ en volts. Un coefficient inférieur à 1 augmente donc le potentiel. Si cet effet expliquait seul l'écart, il suffirait d'un coefficient effectif de l'ordre de

$$10^{(0{,}197-0{,}210)/0{,}059}\simeq0{,}60.$$

Un potentiel de jonction liquide au niveau du fritté peut aussi contribuer à l'écart.

### Q53
> [!INDICATION]
> Placer le point de courant nul et repérer de part et d'autre le sens du transfert électronique. Quel effet un très petit courant a-t-il sur le potentiel d'un couple rapide ?

#### Solution
Le couple Ag⁺/Ag étant **rapide** sur l'argent, une faible surtension suffit à faire apparaître un courant. La courbe $i(E)$ est croissante et **très pentue au voisinage de l'équilibre**, où $i=0$. Voici son allure locale, avec la convention anodique positive.

```text
       i
       ↑                 ╱  oxydation de l'argent
       │                ╱
       │               ╱
       ├──────────────●──────────────→ E
       │             ╱ Eéq
       │            ╱
       │           ╱  réduction des ions Ag⁺
```

L'électrode est **peu polarisable** près de l'équilibre. À courant plus élevé, le transport de matière peut limiter la réponse. Dans le montage à trois électrodes, le courant de référence est presque nul. L'activité de Cl⁻ est maintenue par la solution interne de KCl et celle des ions Ag⁺ est fixée par l'équilibre avec AgCl solide. Le potentiel de référence est donc stable et reproductible.

### Q54
> [!INDICATION]
> Quelle grandeur électrique mesure la vitesse d'oxydation ? Distinguer le début d'une vague et son plateau. Comment vérifier expérimentalement la relation entre signal et concentration ?

#### Solution
Après soustraction du blanc, le courant faradique traduit la vitesse d'oxydation du seul composé électroactif considéré. À 1,15 V par rapport à la référence, on dépasse les seuils observés pour l'atranol (1,1 V) et le chloroatranol (1,0 V). **Le seul dépassement du seuil ne garantit pas que le plateau de diffusion soit atteint.**

Sur un tel plateau, le composé est pratiquement épuisé à la surface de l'électrode. Pour une couche de diffusion d'épaisseur $\delta$, le flux molaire vers la surface est alors voisin de $Dc/\delta$, d'où

$$i_{\mathrm{lim}}=n\,F\,S\,\frac{D}{\delta}\,c \ \propto\ c.$$

Ici $D$ est le coefficient de diffusion, $S$ la surface active et $n$ le nombre d'électrons échangés par molécule.

Pour chaque composé, préparer un blanc et une gamme d'étalons de concentrations connues dans le même milieu. À potentiel, débit, surface et volume injecté identiques, mesurer la hauteur du pic de courant corrigée du blanc. **Tracer la courbe d'étalonnage** en fonction de la concentration et vérifier le domaine de linéarité à 1,15 V. Mesurer l'échantillon dans les mêmes conditions et interpoler sur la courbe.

## Partie 5 — Analyse d'un après-rasage commercial (Q55–Q56)

Dernière partie : la méthode complète (HPLC + double détection UV à 354 nm et électrochimique à 1,15 V) est appliquée à un après-rasage réel, non dopé puis dopé (ajout d'atranol et de chloroatranol de référence). **Rappel de cours** : l'enrichissement en composés de référence permet ici de repérer leurs pics dans la matrice. La double détection croise deux signaux indépendants (UV et électrochimique).

### Q55
> [!INDICATION]
> Comparer les deux tracés de la figure 8 autour de 12 min. Un composé de la matrice se manifeste-t-il nécessairement dans les deux détecteurs ?

#### Solution
La double détection est **complémentaire** : la détection spectrophotométrique (354 nm) répond à toutes les espèces absorbant à cette longueur d'onde (risque d'interférences de la matrice), tandis que la détection électrochimique (courant à 1,15 V) est **sélective** des espèces électroactives comme l'atranol et le chloroatranol. Par exemple, le grand pic de courant vers 12,2 min sur la figure 8B n'a pas d'équivalent intense en UV. La concordance des deux réponses aux temps de rétention des étalons renforce une identification et réduit le risque de faux positif.

### Q56
> [!INDICATION]
> Sur la figure 8, comparer les courbes inférieures (après-rasage seul) et supérieures (après-rasage dopé) aux temps de rétention repérés par les ajouts, dans les deux détections (A : 354 nm ; B : courant à 1,15 V). Que conclut-on sur la conformité réglementaire ?

#### Solution
Sur les chromatogrammes de la figure 8, les courbes **inférieures** (après-rasage seul) ne présentent **aucun pic** aux positions repérées par les ajouts d'atranol (vers 6 min) et de chloroatranol (vers 11 min, 11,5 min pour la référence de la figure 5), que ce soit en détection UV à 354 nm (partie A) ou en détection électrochimique à 1,15 V (partie B) ; les courbes **supérieures** (après-rasage enrichi en atranol et chloroatranol de référence) montrent bien ces deux pics, ce qui permet de les localiser dans la matrice. Le pic de courant déjà présent vers 12,2 min est distinct de celui du chloroatranol ajouté.

**Ni l'atranol ni le chloroatranol ne sont détectés dans l'après-rasage initial. Dans les limites de détection de la méthode, l'échantillon est conforme au critère du sujet.**

## Bilan

**Méthodes à retenir**

- **Synthèse organique (problème 1)** : stéréoisomères de configuration (au plus 2ⁿ si les n centres sont les seuls éléments stéréogènes, descripteurs R/S) et transfert de chiralité depuis le pool chiral ; suivi IR (disparition ν(C=C)/ν(C–H aldéhyde), déplacement ν(C=O) aldéhyde → cétone) ; réactif de Grignard (formation R–Br + Mg, protocole anhydre + amorçage, hydrolyse NH4Cl) et prix Nobel associé (V. Grignard, 1912) ; protection d'alcool par éther silylé (stable lors de la coupure des doubles liaisons, clivé par TBAF) ; Wittig avec Ph₃P=CH₂ (aldéhyde → alcène terminal) ; oxydation de Jones (alcool II → cétone) ; métathèse cyclisante (libération d'éthylène, mélange E/Z, dimères cycliques après deux métathèses) et mécanisme de Chauvin (cycloaddition/cycloréversion [2+2], métallacyclobutane, métathèse dégénérée, précurseur benzylidène 10 puis méthylidène régénéré) ; effet stérique des substituants sur le rendement de RCM (contrôle cinétique), comparaison Grubbs 10 vs Schrock 14 ; hydrogénation Pd/C (Horiuti–Polanyi, addition syn) ; [α] = α/(l·c) intensif, comparaison à la référence à interpréter en tenant compte des conditions de mesure (Q1–Q22).
- **Chimie analytique (problème 2)** : solution tampon et résonance de PO4³⁻ (4 formes équivalentes) ; Beer-Lambert et cuves en quartz (transparence UV) ; effet bathochrome interprété qualitativement par la baisse de l'écart HO–BV (8,8 → 5,6 eV) ; détermination spectrophotométrique du pKa (droite de pente 1, pKa à α = 1/2) ; HPLC phase inverse (tR diminue avec le % de méthanol, plus pour le composé le plus retenu ici) et double détection 284/354 nm ; diagramme binaire L–V (courbes d'ébullition et de rosée, v = C − φ + 1, conodale + règle des moments, plateaux théoriques, Van't Hoff intégrée, non-idéalité) ; électrochimie à trois électrodes (Ag/AgCl : E ≈ 0,20 V/ESH, activités et jonction, électrode peu polarisable, i ∝ c au plateau de diffusion pour le dosage) ; double détection UV/électrochimique et méthode du dopage (Q23–Q56).

**Pré-requis à revoir** : stéréochimie (R/S, énantiomères), spectroscopie IR, organomagnésiens, réactions de Wittig et d'oxydation, catalyse et métathèse des alcènes, loi de Beer-Lambert et spectrophotométrie UV, acide-base (tampons, Henderson-Hasselbalch, pKa), chromatographie de partage, thermochimie des mélanges binaires (variance, diagrammes, Van't Hoff), électrochimie des électrodes (Nernst, polarisabilité, courbes i–E).

**Questions classiques transposables à d'autres sujets** : Q1 (stéréoisomères), Q4–Q5 (Grignard), Q7 (Wittig), Q11 (RCM, E/Z, dimères), Q14 ([α] et pureté énantiomérique), Q19–Q22 (effet stérique en catalyse, contrôle cinétique), Q29–Q33 (dosage spectrophotométrique d'un pKa), Q41–Q44 (diagramme binaire, variance, moments, distillation), Q51 (potentiel d'une électrode de référence), Q53–Q54 (courbe i–E, dosage électrochimique).
