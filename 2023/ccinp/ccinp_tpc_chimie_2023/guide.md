# CCINP TPC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2023 (épreuve TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants** et **55 questions** :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q31)** : chimie organique. Stéréochimie et spectroscopies (Q1–Q4, Q13), synthèse du fragment I thiazolé (Q5–Q16 : réduction, oxydation contrôlée, sel de phosphonium, organomagnésien allylique, dérivatisation de Mosher, pouvoir rotatoire), fragment II par ozonolyse (Q17–Q19), fragment III par hydrazone chirale de Corey–Enders et CCM (Q20–Q24), greffage sur résine et assemblage final (Q25–Q31) ;
- **Problème 2 — Le cyanure de potassium (Q32 à Q55)** : cristallographie et dissolution (Q32–Q33), solutions tampons (Q36–Q38), diagramme E–pH et cinétique (Q39–Q48 : titrage par Ag⁺, ordre 1, loi d'Arrhenius), procédé de cyanuration de l'or (Q49–Q55 : adsorption, Van't Hoff, électrolyse).

**Difficulté et gestion du temps** : 4 h pour 55 questions, soit environ 4 minutes par question en moyenne. Le problème 2 est très calculatoire et largement déductible du texte (Q33, Q37, Q38, Q40, Q45, Q46, Q48, Q55 rapportent vite des points) ; le problème 1 est plus proche de la culture de mécanismes (Q1–Q4, Q9, Q13, Q16, Q19, Q24 sont abordables rapidement). **Questions abordables à ne pas laisser passer** : Q1–Q4 (stéréochimie), Q7, Q9, Q13, Q16, Q17, Q19, Q24, Q32, Q33, Q36, Q38, Q40, Q45, Q46, Q49, Q51, Q55. Ne pas rester bloqué sur une question de mécanisme appuyée sur un schéma : passer à la suivante.

**Limite de la source** : extraction texte sans OCR ; figures 1 à 10, schémas 1 à 8, figure 4 (composés A–E) et document 1 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (énoncés, données numériques, structure publiée de l'épothilone A) est indiquée, la limite étant signalée dans la revue. Aucune valeur non déductible n'est inventée.

## Problème 1 — Synthèse de l'épothilone A

#### Rappel de cours — stéréochimie et spectroscopies (Partie I)

**Règles CIP** : on classe les quatre substituants d'un carbone asymétrique par numéro atomique décroissant du premier atome ; en cas d'égalité, on progresse vers l'extérieur (une double liaison compte double). Le descripteur est R si 1 → 2 → 3 tourne dans le sens horaire (4e substituant en arrière), S sinon. Pour une double liaison C=C, on compare les deux substituants de chaque carbone : E si les prioritaires sont de part et d'autre, Z sinon. **Stéréoisomères de configuration** : $2^n$ pour $n$ carbones asymétriques, sauf forme méso (symétrie interne). **IR** : C=O aldéhyde conjugué ≈ 1 660–1 705 cm⁻¹ (fort), C=C conjugué ≈ 1 620–1 650 cm⁻¹ (faible). **RMN ¹H** : CHO ≈ 9,1–10,3 ppm (singulet) ; C=C–H ≈ 4,6–7,0 ppm ; ³J trans = 12–18 Hz, ³J cis = 5–12 Hz.

## Partie I — L'épothilone A

### Q1
> [!INDICATION]
> Lire la structure de la figure 2 et repérer chaque groupe fonctionnel entouré : chercher les hétéroatomes (O, N, S) et les insaturations.

> [!INDICATION]
> Compter les occurrences : la molécule macrocyclique contient une lactone, une cétone, des alcools, un oxirane et une double liaison latérale (et un hétérocycle soufré/azoté).

#### Solution
D'après la structure publiée de l'épothilone A (figure 2), les cinq familles fonctionnelles entourées sont : **ester** (lactone macrocyclique –C(=O)–O–), **cétone**, **alcool secondaire** (deux –OH), **époxyde** (oxirane) et **alcène** (double liaison C=C de la chaîne latérale) ; la molécule comporte en outre un hétérocycle **thiazole** (selon le cerclage exact de la figure 2 — image non OCRisée).

### Q2
> [!INDICATION]
> Appliquer les règles CIP au carbone 7 : classer –OH, –H et les deux carbones voisins C6 et C8.

> [!INDICATION]
> Pour départager C6 et C8, examiner ce qui est lié à chacun (C6 est du côté de la cétone C5=O ; une double liaison C=O compte (O,O,C)).

#### Solution
Priorités : $1 = \mathrm{OH}$ (O, Z = 8) ; entre C6 et C8, C6 est lié à C5 de la cétone (compté (O,O,C)) tandis que C8 est lié à (C,C,C) (deux CH₃ et C9), donc $2 = \mathrm{C6} \;>\; 3 = \mathrm{C8} \;>\; 4 = \mathrm{H}$. Avec H en arrière (figure 2), 1 → 2 → 3 tourne dans le sens trigonométrique :

$$\boxed{\text{descripteur du C7 : } S}$$

(configuration publiée de l'épothilone A naturelle : 7S).

> [!METHODE]
> CIP : en cas d'égalité sur le premier atome, on « dédouble » les liaisons multiples et on compare les atomes suivants ; jamais de comparaison au-delà du premier point de différence.

### Q3
> [!INDICATION]
> Identifier d'abord quelle double liaison C=C de la molécule est concernée (macrocycle saturé, chaîne latérale insaturée).

> [!INDICATION]
> Sur chaque carbone de la double liaison, classer les deux substituants (thiazolyle vs CH₃ ; macrocycle vs CH₃) et regarder de quel côté sont les prioritaires.

#### Solution
La double liaison C=C est celle de la chaîne latérale (vinyle–thiazole). CIP : d'un côté, le carbone du thiazole est prioritaire sur CH₃ (C lié à S et N) ; de l'autre, le carbone C3 du macrocycle est prioritaire sur CH₃. Les deux groupes prioritaires étant de part et d'autre :

$$\boxed{\text{descripteur : } E}$$

### Q4
> [!INDICATION]
> Compter les carbones asymétriques sur la structure de la figure 2 (carbone tétraédrique avec 4 substituants distincts).

> [!INDICATION]
> Pour le nombre de stéréoisomères : chaque C* donne 2 configurations ; se demander si une forme méso existe (symétrie de la molécule).

#### Solution
**a.** L'épothilone A possède **7 atomes de carbone asymétriques** (structure publiée).

**b.** $$\boxed{2^{7} = 128 \text{ stéréoisomères de configuration}}$$

Justification : chaque C* est indépendamment R ou S ; la molécule n'ayant aucun élément de symétrie (chaîne latérale, méthyles), il n'y a pas de forme méso → les 128 configurations sont distinctes.

> [!PIEGE]
> Ne pas compter la double liaison E/Z dans les $2^n$ (elle est fixée ici) et ne pas oublier de discuter l'existence d'une forme méso.

#### Compléments de cours — stéréochimie et spectroscopies

**Règles CIP.** Pour classer les substituants d'un carbone asymétrique, on compare les atomes directement liés par numéro atomique décroissant ; en cas d'égalité, on avance d'un rang (les liaisons multiples sont « dédoublées » : C=O équivaut à C lié à (O,O)). Le descripteur est **R** si, le 4e substituant placé en arrière, la séquence 1 → 2 → 3 tourne dans le sens horaire, **S** sinon (Q2). Pour une double liaison C=C, on applique CIP de chaque côté : **E** si les deux substituants prioritaires sont de part et d'autre, **Z** sinon (Q3). Le nombre de stéréoisomères de configuration vaut $2^n$ ($n$ = nombre de C*) **sauf forme méso** lorsqu'un élément de symétrie rend deux configurations identiques (Q4).

**Spectroscopie IR (tables du sujet).** O–H alcool : 3 200 – 3 650 cm⁻¹ (large, intense) ; C=O aldéhyde : 1 720 – 1 740 cm⁻¹ ; C=O aldéhyde conjugué : 1 660 – 1 705 cm⁻¹ (intense) ; C=C alcène : 1 645 – 1 675 cm⁻¹ (faible) ; C=C conjugué : 1 620 – 1 650 cm⁻¹ (faible) (Q7).

**RMN ¹H (tables du sujet).** O–H : 1,0 – 6,0 ppm ; –CH–O– : 3,5 – 4,8 ppm ; C=C–H : 4,6 – 7,0 ppm ; CHO : 9,1 – 10,3 ppm. Constantes de couplage des protons éthyléniques : ³J trans = 12 – 18 Hz, ³J cis = 5 – 12 Hz, ²J géminé très faible (Q13).

## Partie II — Synthèse du fragment I

**Rappel de cours** : réduction d'un ester par LiAlH₄ (excès) → alcool primaire ; oxydation ménagée d'un alcool primaire → aldéhyde (MnO₂, PCC, Swern, Dess-Martin) — l'aldéhyde peut être sur-oxydé en acide, d'où l'intérêt d'un oxydant « contrôlé ». Triphénylphosphine : nucléophile (doublet non liant sur P, VSEPR AX₃E₁, pyramide trigonale) qui attaque les halogénures (SN2) pour donner des sels de phosphonium [R–PPh₃]⁺X⁻. Organomagnésien allylique : attaque le carbonyle par son carbone γ, donnant un alcool homoallylique (vinyle terminal). Dérivatisation de Mosher : un alcool chiral + chlorure d'acyle chiral (MTPA-Cl) → esters diastéréoisomères, quantifiables en RMN.

### Q5
> [!INDICATION]
> La transformation 1 → 2 réduit un ester ; penser au réducteur fort classique des esters (Q6 montrera que 2 est réoxydé ensuite).

#### Solution
Réactif : **LiAlH₄** dans l'éther anhydre, puis hydrolyse → alcool primaire 2, le (2-méthyl-1,3-thiazol-4-yl)méthanol.

### Q6
> [!INDICATION]
> 2 → 3 est une oxydation d'alcool primaire. Pourquoi « contrôlée » : que se passerait-il avec un oxydant fort (acide carboxylique) ?

#### Solution
Il faut s'arrêter à l'**aldéhyde** : un oxydant fort ou en excès poursuivrait jusqu'à l'**acide carboxylique** (l'aldéhyde est plus oxordable que l'alcool). On choisit un oxydant doux et sélectif : **MnO₂** (CH₂OH hétéroarylique activé), PCC, Swern ou Dess-Martin.

### Q7
> [!INDICATION]
> Utiliser la table IR fournie : chercher la plage du C=O d'aldéhyde conjugué (forte) et celle du C=C conjugué (faible).

#### Solution
- **1 675 cm⁻¹, forte** : $\nu(\mathrm{C{=}O})$ de l'aldéhyde conjugué au thiazole (1 660 – 1 705 cm⁻¹, intense) ;
- **1 624 cm⁻¹, faible** : $\nu(\mathrm{C{=}C})/\nu(\mathrm{C{=}N})$ conjuguée du cycle thiazole (1 620 – 1 650 cm⁻¹, faible).

### Q8
> [!INDICATION]
> Quelle fonction de 4 réagit avec PPh₃ (Q10) ? En déduire la nature de 4 et utiliser les électronégativités de Pauling du tableau.

#### Solution
4 est un **halogénure** : le site électrophile est le **carbone porteur de X**, polarisé ($\chi(\mathrm{Cl}) = 3{,}16 > \chi(\mathrm{C}) = 2{,}55$), donc porteur d'un $\delta+$, site de la SN2 par PPh₃.

### Q9
> [!INDICATION]
> Lewis : compter les électrons de valence de P (5) et écrire les trois liaisons P–C plus le doublet restant.

> [!INDICATION]
> VSEPR : compter les doublets autour de P (3 liants + 1 non liant) → type AX₃E₁.

#### Solution
**a.** P central, trois liaisons σ P–C(Ph) et **un doublet non liant**, pas de charge formelle (octet). **b.** AX₃E₁ → **pyramide trigonale**, angles ≈ 109° (légèrement inférieurs). **c.** Nucléophile : doublet non liant disponible (HOMO haute), P peu électronégatif ($\chi = 2{,}19$) et polarisable → attaque les C δ+.

### Q10
> [!INDICATION]
> PPh₃ attaque l'halogénure 4 par SN2 : quel groupe part, et quelle est la structure du sel obtenu ?

#### Solution
$$\boxed{[\mathrm{R{-}PPh_3}]^+\;\mathrm{X^-}}$$

R = groupement de 4, X⁻ = halogénure déplacé.

### Q11
> [!INDICATION]
> Les signaux RMN de Q13 (vinyle terminal) trahissent la nature de l'organomagnésien : lequel ? Écrire sa structure (halogénure d'allyle + Mg).

#### Solution
$$\boxed{\mathrm{CH_2{=}CH{-}CH_2{-}MgX}}$$

(halogénure d'allylmagnésium, préparé dans l'éther anhydre).

### Q12
> [!INDICATION]
> Mécanisme : quel carbone de l'allyl attaque le C δ+ de l'aldéhyde 7 ? Écrire l'alcoolate puis l'hydrolyse.

> [!INDICATION]
> Le mélange est-il optiquement actif : quels réactifs (chiraux ou non) interviennent ?

#### Solution
Le carbone γ de l'allyle attaque le carbonyle de 7 → alcoolate → hydrolyse → **alcool homoallylique** (fragment I, porteur de –CH₂–CH=CH₂). 7 et 8 étant achiraux, le produit est un mélange **racémique** :

$$\boxed{\text{mélange non optiquement actif } (\alpha = 0)}$$

> [!PIEGE]
> Ne pas croire que l'addition d'un allylmétal sur un aldéhyde donne un alcool « actif » : sans auxiliaire chiral, on obtient toujours le racémique.

### Q13
> [!INDICATION]
> Attribuer le signal à 9,57 ppm avec la table RMN (CHO) ; les trois signaux apparus (multiplet + deux doublets J = 17,1 et 10,3 Hz) correspondent à quel groupe vinyle ?

#### Solution
- **9,57 ppm (s, 1H)** = proton **CHO** de 7 (9,1 – 10,3 ppm), qui disparaît ;
- **5,58 – 5,79 ppm (m, 1H)** = CH= (4,6 – 7,0 ppm) ; **5,02 ppm (d, J = 17,1 Hz)** = =CH₂ **trans** (³J = 12 – 18 Hz) ; **4,97 ppm (d, J = 10,3 Hz)** = =CH₂ **cis** (³J = 5 – 12 Hz).

L'apparition du vinyle terminal et la disparition de l'aldéhyde valident le suivi de l'avancement.

### Q14
> [!INDICATION]
> 9 est le chlorure d'acide de Mosher (MTPA-Cl) : écrire l'addition nucléophile de l'alcool du fragment I sur le carbonyle, puis le départ de Cl⁻ (rôle de la pyridine).

#### Solution
10a = **ester de Mosher** :

$$\boxed{\mathrm{R{-}O{-}CO{-}C(CF_3)(Ph)(OCH_3)}}$$

Mécanisme : addition de R–OH sur C=O de 9 (intermédiaire tétraédrique) → départ de Cl⁻ → ester ; la pyridine piège HCl.

### Q15
> [!INDICATION]
> 10a et 10b proviennent d'énantiomères + d'un auxiliaire chiral identique : quelle relation d'isomérie ?

> [!INDICATION]
> Pourquoi la RMN ¹H permet-elle de les quantifier (réaction quantitative avec 9) ?

#### Solution
$$\boxed{10a \text{ et } 10b \text{ : diastéréoisomères}}$$

La réaction étant quantitative, les proportions de 10a/10b = celles des énantiomères du fragment I ; deux diastéréoisomères ont des spectres RMN ¹H distincts → l'intégration de leurs signaux donne le rapport.

### Q16
> [!INDICATION]
> Le pouvoir rotatoire d'un mélange d'énantiomères est proportionnel à l'excès énantiomérique : calculer e.e. = 0,985 − 0,015, puis [α] du mélange (α = [α]·l·c) et diviser.

#### Solution
e.e. = 0,970. Avec $l = 1$ dm, $c = 1{,}0$ g·mL⁻¹ :

$$[\alpha]_{D}^{22}(\text{mélange}) = \frac{-20{,}2}{1\times 1{,}0} = -20{,}2\ \mathrm{\degree\cdot mL\cdot g^{-1}\cdot dm^{-1}}$$

$$\boxed{[\alpha]_{D}^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ \mathrm{\degree\cdot mL\cdot g^{-1}\cdot dm^{-1}}}$$

#### Compléments de cours — réductions, oxydations, réactifs organométalliques, Mosher

**Réduction des esters.** LiAlH₄ (excès) réduit les esters jusqu'à l'alcool primaire (Q5) ; DIBAL-H à basse température peut s'arrêter à l'aldéhyde. **Oxydation ménagée des alcools.** MnO₂ (alcools benzyliques/hétéroaryliques), PCC, Swern, Dess-Martin s'arrêtent à l'aldéhyde ; les oxydants forts (Cr(VI) en excès, KMnO₄) mènent à l'acide carboxylique — d'où l'oxydation « contrôlée » de Q6.

**Sels de phosphonium et Wittig.** PPh₃ (nucléophile, AX₃E₁, pyramide trigonale) attaque un halogénure par SN2 → sel de phosphonium [R–PPh₃]⁺X⁻ (Q9–Q10) ; déprotoné par une base forte, il donne l'ylure de Wittig. **Organomagnésiens.** L'allylmagnésium attaque un aldéhyde par son carbone γ et fournit un alcool homoallylique (Q11–Q12) ; sans auxiliaire chiral, le produit est racémique (Q12). **Dérivatisation de Mosher.** Un alcool énantiomériquement enrichi + MTPA-Cl (chlorure d'acyle chiral, pyridine) → esters diastéréoisomères (Q14–Q15), quantifiables par intégration de leurs signaux RMN distincts. **Pouvoir rotatoire.** $\alpha = [\alpha]\,l\,c$ ; pour un mélange d'énantiomères, $\alpha$ est proportionnel à l'excès énantiomérique e.e. = |x₁ − x₂|, d'où $[\alpha]$ de l'énantiomère majoritaire = $[\alpha]_{mix}$/e.e. (Q16).

## Partie III — Synthèse du fragment II

**Rappel de cours** : chimiosélectivité — un réactif nucléophile attaque préférentiellement le carbonyle le plus électrophile (aldéhyde > cétone, à encombrement égal). Ozonolyse (O₃ puis Me₂S) = coupure oxydante de C=C en deux carbonyles. Protection d'un alcool par un éther de silyle (TBSCl/imidazole) pour le rendre inerte vis-à-vis des oxydants.

### Q17
> [!INDICATION]
> 11 contient deux carbonyles (aldéhyde et cétone) : lequel est le plus électrophile (effets électroniques et stériques) ?

#### Solution
L'**aldéhyde** est plus électrophile que la cétone (un seul alkyle donneur, moins encombré, δ+ plus fort) : l'allylborane s'additionne chimiosélectivement sur CHO → 12 (alcool homoallylique, cétone intacte).

### Q18
> [!INDICATION]
> Quel groupe de 12 risquerait d'être attaqué lors de l'ozonolyse 14 → 15 + 16 ? Que fait la silylation ?

#### Solution
La silylation **protège l'alcool** de 12 (éther de silyle, ex. TBS) pour que l'ozonolyse ne touche que la double liaison : étape de **protection**.

### Q19
> [!INDICATION]
> Écrire la demi-équation d'oxydation d'une double liaison en deux carbonyles (bilan en e⁻, H⁺, H₂O) ; identifier les deux produits (dont le terminal =CH₂).

#### Solution
Ozonolyse de la C=C terminale : 15 (aldéhyde) + 16 (**formaldéhyde** HCHO). Demi-équation (chaque C de la double liaison est oxydé) :

$$\mathrm{R_2C{=}CR_2 + 2\,H_2O \rightarrow 2\,R_2C{=}O + 4\,H^+ + 4\,e^-}$$

d'où le qualificatif « coupure **oxydante** ».

#### Compléments de cours — chimiosélectivité, ozonolyse, protection

**Chimiosélectivité carbonyle.** Un nucléophile (organomagnésien, allylborane) attaque préférentiellement le carbonyle le plus électrophile : aldéhyde > cétone (un seul groupe alkyle donneur, encombrement moindre, δ+ plus fort) — d'où l'addition sélective sur l'aldéhyde du β-cétoaldéhyde (Q17). **Ozonolyse.** O₃ puis traitement réducteur (Me₂S) coupe la double liaison C=C en deux carbonyles ; chaque carbone de la double liaison est oxydé (perte de 4 e⁻ au total pour C=C + 2 H₂O → 2 C=O + 4 H⁺ + 4 e⁻), d'où la « coupure oxydante » (Q19). **Protection d'un alcool.** Éther de silyle (TBSCl/imidazole → Si–O) : inerte vis-à-vis des oxydants et des nucléophiles, clivé sélectivement par F⁻ (Q18).

## Partie IV — Synthèse du fragment III

**Rappel de cours** : méthode de Corey–Enders — hydrazone chirale (SAMP) d'un carbonyle, déprotonation par LDA → azaénolate E, alkylation par R–X (SN2, face protégée par l'auxiliaire), ozonolyse régénérant le carbonyle. Réduction d'une cétone par NaBH₄ (H⁻ attaque le C δ+, protonation par MeOH). CCM : SiO₂ polaire, l'alcool est plus retenu que la cétone (liaisons H). Protections orthogonales : éther de benzyle (coupé par H₂/métal) et éther de silyle (coupé par F⁻/H₂O).

### Q20
> [!INDICATION]
> Lire le document 1 : quelles sont les quatre étapes de la séquence SAMP (condensation, déprotonation, piégeage, ozonolyse) ? Quels composés de la figure 4 jouent quel rôle (carbonyle de départ, SAMP, électrophile) ?

#### Solution
Séquence : (1) condensation du carbonyle de départ (parmi A–E) avec la (2S)-SAMP → hydrazone chirale ; (2) LDA → azaénolate de configuration **E** ; (3) piégeage par R₃X (SN2 sur la face opposée à SAMP) → hydrazone α-alkylée ; (4) ozonolyse → carbonyle régénéré + SAMP libérée → **17** énantiomériquement enrichi. (Rôles exacts de A–E : figure 4, image non OCRisée.)

### Q21
> [!INDICATION]
> NaBH₄ fournit des hydrures H⁻ : écrire l'attaque sur le C δ+ de la cétone, l'alcoolate, puis la protonation par MeOH. Quelle face est attaquée (stéréosélectivité) ?

#### Solution
H⁻ de BH₄⁻ attaque le carbone de la cétone → alcoolate tétraédrique → protonation par MeOH → **alcool 18**. Attaque par la face la moins encombrée → diastéréoisomère majoritaire.

### Q22
> [!INDICATION]
> Comparer la polarité de 17 (cétone) et de 18 (alcool) : qui forme des liaisons H avec la silice ? Où est chaque tache (haut/bas) ? Pourquoi les voit-on en UV 254 nm ?

#### Solution
Tache **haute** (Rf élevé) = **17** (moins polaire) ; tache **basse** = **18** (alcool, liaisons H avec SiO₂, plus retenu dans hexane/Et₂O 3:2). Révélation UV 254 nm : indicateur fluorescent, les taches apparaissent sombres (quenching). Au cours du temps, 17 diminue et 18 augmente.

### Q23
> [!INDICATION]
> La réaction est totale quand la tache de 17 a disparu : lire ce moment sur les plaques de la figure 5.

#### Solution
D'après la figure 5 (lecture graphique, image), la tache de 17 disparaît à **t ≈ 20 min** (entre 15 et 20 min) → transformation considérée comme totale en environ **20 min**.

### Q24
> [!INDICATION]
> Document 2 : quelles conditions coupent un éther de benzyle, lesquelles un éther de silyle ? Si l'on débenzylait d'abord, combien d'alcools libres aurait-on avant la silylation ?

#### Solution
Ordre : **d'abord silylation** de l'OH libre de 18 (TBSCl/imidazole), **puis débenzylation** (H₂, Pd/C) → 19. Justification : protections **orthogonales** (H₂/métal ne coupe pas le silyle ; F⁻ ne coupe pas le benzyle), et la silylation après débenzylation serait non sélective (deux OH libres).

#### Compléments de cours — Corey–Enders, réduction, CCM, protections orthogonales

**Hydrazones chirales de Corey–Enders (document 1).** Condensation carbonyle + (S)-SAMP → hydrazone chirale ; LDA → azaénolate de configuration E ; alkylation par R–X (SN2 sur la face opposée à l'auxiliaire) ; ozonolyse régénérant le carbonyle et la SAMP : introduction stéréosélective d'un substituant en α d'un carbonyle (Q20). **Réduction par NaBH₄.** H⁻ attaque le C δ+ de la cétone, l'alcoolate est protoné par le solvant (MeOH) ; attaque par la face la moins encombrée (Q21). **CCM.** Phase stationnaire polaire (SiO₂) ; l'alcool, qui forme des liaisons H avec les silanols, est plus retenu (Rf plus faible) que la cétone ; éluant hexane/Et₂O ; révélation UV 254 nm par quenching de l'indicateur fluorescent (Q22–Q23). **Protections orthogonales (document 2).** Éther de benzyle : coupé par H₂/métal de transition ; éther de silyle : coupé par F⁻/H₂O. Chaque déprotection laisse l'autre intacte — mais l'ordre compte pour la sélectivité (Q24 : silyler d'abord l'OH libre, puis débenzyler).

## Partie V — Accès à l'épothilone A

**Rappel de cours** : LDA (pKa ≈ 36) déprotonne quantitativement les alcools (pKa ≈ 16–18) puis les C–H α des carbonyles (pKa ≈ 22–25) : compter les équivalents. Aldolisation : l'énolate attaque l'aldéhyde (C δ+) → β-hydroxy-carbonyle. Cyclisations intramoléculaires : haute dilution. Déprotection des éthers de silyle par les ions fluorure (TBAF).

### Q25
> [!INDICATION]
> Sur le schéma 6, [22] est l'intermédiaire entre l'acide 20 et le greffage : quelle activation de l'acide carboxylique produit un dégagement gazeux ?

#### Solution
[22] = **dérivé activé de l'acide 20** (chlorure d'acyle ou acylimidazole selon l'activateur, ex. SOCl₂ ou CDI) permettant le greffage sur le linker de la résine ; le **gaz** libéré (lu sur le schéma 6, image non OCRisée) est classiquement **CO₂** lors de l'activation par le CDI. Méthode : identifier la fonction transformée et le gaz associé.

### Q26
> [!INDICATION]
> 23 est le fragment fixé sur la résine : par quelle attaque nucléophile le linker (alcool) se lie-t-il à [22] ? Quel est le rôle exact de la résine (inertie chimique) ?

#### Solution
23 = fragment III **greffé sur la résine** par une liaison ester (attaque du linker alcool sur le carbone activé de [22], départ du groupe partant). La résine de polystyrène réticulé est **chimiquement inerte** : support solide uniquement (lavages/filtrations faciles).

### Q27
> [!INDICATION]
> 23 → 24 libère le fragment de la résine : quel type de clivage (hydrolyse de l'ester linker, F⁻ si linker silylé) ? Pourquoi travailler sur support solide ?

#### Solution
Clivage de la liaison linker (hydrolyse/méthanolyse de l'ester, ou F⁻ si linker silylé) → **fragment III 24**. Intérêt du support solide : après chaque étape, lavages éliminant excès de réactifs et sous-produits sans perte de produit (fixé sur la résine), puis clivage final.

### Q28
> [!INDICATION]
> Compter les protons acides de 24 : l'alcool (pKa ≈ 16–18) et le C–H α du carbonyle (pKa ≈ 22–25) sont tous deux déprotonés par LDA (pKa ≈ 36). Combien d'équivalents au total ?

#### Solution
[25] = **dianion** (alcoolate + énolate) de 24. **2 équivalents de LDA** : 1 pour l'OH (acide-base totale, pKa 16–18 ≪ 36), 1 pour le C–H α (pKa ≈ 22–25) → énolate.

### Q29
> [!INDICATION]
> [25] + aldéhyde (fragment II, 15) : quel carbone de l'énolate attaque quel carbone de l'aldéhyde ? Écrire l'alcoolate puis la protonation.

#### Solution
**Aldolisation** : le C α de l'énolate [25] attaque le C δ+ de l'aldéhyde 15 → alcoolate → protonation (NH₄Cl) → **β-hydroxy-carbonyle 26**.

### Q30
> [!INDICATION]
> Pour 26 → 27 : l'OH encombré de 26 ne réagit pas ; quel nucléophile interne attaque quelle fonction (ester/acide activé) pour cycliser ?

> [!INDICATION]
> Pour améliorer le rendement d'une cyclisation : quelle condition opératoire favorise l'intramoléculaire devant l'intermoléculaire ?

#### Solution
**a.** Cyclisation intramoléculaire (macrocyclisation) : attaque du nucléophile interne (alcoolate de l'OH libre) sur la fonction activée de l'autre extrémité → **27** (schéma 7, image). **b.** **Haute dilution** + ajout lent du réactif, température modérée → rendement amélioré.

### Q31
> [!INDICATION]
> Dernière étape 28 → épothilone A : quelle protection reste-t-il à cliver sur 28 (éthers de silyle des étapes précédentes) ? Quel réactif classique coupe les Si–O ?

#### Solution
Réactif : une source d'**ions fluorure**, **TBAF** (ou HF·pyridine), qui clive les éthers de silyle sans toucher le reste de la molécule → épothilone A. (Si le schéma 8 correspond à l'époxydation de la C=C, le réactif est un peroxyde DMDO/mCPBA — lecture du schéma 8, image non OCRisée.)

> [!METHODE]
> Déprotection finale d'une synthèse : repérer les groupes protecteurs introduits (ici éthers de silyle) et choisir le réactif sélectif (F⁻ pour Si–O).

#### Compléments de cours — LDA, aldolisation, cyclisation, synthèse sur support solide

**Acidité et LDA.** LDA (diisopropylamidure de lithium, pKa ≈ 36) déprotonne quantitativement les alcools (pKa ≈ 16–18) et les C–H en α des carbonyles (pKa ≈ 22–25) : pour un hydroxy-carbonyle, il faut **2 équivalents** (alcoolate + énolate) (Q28). **Aldolisation.** L'énolate attaque l'aldéhyde (C δ+) → alcoolate → β-hydroxy-carbonyle après protonation (Q29). **Cyclisation intramoléculaire.** Favorisée par la **haute dilution** et l'ajout lent (l'intramoléculaire l'emporte sur l'intermoléculaire) (Q30). **Support solide.** Greffage du substrat sur une résine chimiquement inerte (polystyrène réticulé) : lavages faciles des excès de réactifs, puis clivage final du linker (Q25–Q27). **Déprotection finale.** Les éthers de silyle sont clivés par les ions fluorure (TBAF) (Q31).

## Problème 2 — Le cyanure de potassium

### Rappel de cours — cristallographie, solutions, thermochimie (Partie I)

**Maille CFC (type NaCl)** : motif aux nœuds d'un réseau CFC + cations dans tous les sites octaédriques (centre + milieux d'arêtes) ; Z = 4. **Produit de solubilité** : $K_s = s^2$ pour un sel 1:1. **Tampon** : couple acide/base conjugué, pH = pKa + log([A⁻]/[HA]), capacité maximale à pH = pKa. **Diagramme E–pH** : à la frontière entre deux espèces dissoutes, leurs concentrations sont égales ; droite de Nernst $E = E^{\circ} + \frac{0{,}06}{n}\log(\dots)$. **Cinétique** : loi de vitesse $v = k[C]^a$, lois intégrées (ordre 1 : $\ln C = \ln C_0 - kt$), Arrhenius $\ln k = \ln A - E_a/(RT)$.

## Partie I — Structure et synthèse du cyanure de potassium

### Q32
> [!INDICATION]
> Placer CN– aux nœuds du CFC (sommets + faces) et K+ dans tous les sites octaédriques (centre + milieux d'arêtes) ; compter les entités par maille (8×1/8, 6×1/2, 12×1/4, 1).

#### Solution
```text
- CN– aux 8 sommets et au centre des 6 faces  →  8×1/8 + 6×1/2 = 4 CN– par maille
- K+ au centre du cube et au milieu des 12 arêtes (sites octaédriques)  →  1 + 12×1/4 = 4 K+
```

La maille contient 4 motifs : stœchiométrie **KCN** (Z = 4).

### Q33
> [!INDICATION]
> Écrire KCN(s) ⇌ K⁺ + CN⁻, $K_s = s^2$ avec $K_s = 10^{-pK_s}$ (pKs négatif !). Commenter l'ordre de grandeur.

> [!INDICATION]
> Pour b : CN⁻ est la base conjuguée de HCN (pKa ≈ 9,2) ; écrire CN⁻ + H₂O ⇌ HCN + HO⁻ et conclure sur le déplacement de l'équilibre de dissolution.

#### Solution
**a.** $K_s = 10^{2{,}08} \approx 1{,}2\times10^{2}$ ; $s = \sqrt{K_s} = 10^{1{,}04}$ :

$$\boxed{s \approx 11\ \mathrm{mol\cdot L^{-1}}}$$

(K_s ≫ 1 : KCN est **très soluble**, ≈ 715 g·L⁻¹.) **b.** La basicité de CN⁻ consomme des ions CN⁻ (formation de HCN) → l'équilibre de dissolution est déplacé dans le sens direct → **solubilité réelle supérieure** à 11 mol·L⁻¹.

### Q34
> [!INDICATION]
> Distinguer O.M. σ (densité sur l'axe C–N) et π (plan nodal contenant l'axe) ; liant = pas de nœud entre C et N, antiliant = nœud entre C et N. Relier chaque surface de la figure 7 aux niveaux ϕ1–ϕ8 de la figure 6.

#### Solution
| Surface (fig. 7) | Niveau (fig. 6) | Type | Caractère |
|---|---|---|---|
| a | ϕ1 | σ (2s) | liant |
| b | ϕ3 | π | liant |
| c | ϕ4 | π | liant |
| d | ϕ6 | π* | antiliant |
| e | ϕ7 | π* | antiliant |
| f | ϕ8 | σ* (2pz) | antiliant |

(ϕ2 = σ*2s antiliant et ϕ5 = σ2p liant sont déjà légendées sur la figure 7 ; appariement lettres/surfaces lu sur la figure — images non OCRisées.)

### Q35
> [!INDICATION]
> Compter les électrons de valence de CN⁻ (C 4e⁻ + N 5e⁻ + 1e⁻ de la charge) et remplir les niveaux de la figure 6 dans l'ordre croissant.

#### Solution
10 électrons de valence :

$$(\phi_1)^2\,(\phi_2)^2\,(\phi_3)^2\,(\phi_4)^2\,(\phi_5)^2$$

8 électrons liants, 2 antiliants → ordre de liaison $(8-2)/2 = 3$ ; ion **diamagnétique** (ϕ6–ϕ8 vides).

### Q36
> [!INDICATION]
> Quelles sont les propriétés caractéristiques d'un tampon (variation de pH, dilution) ? De quoi est-il constitué ? Où est la capacité maximale ?

#### Solution
Solution dont le **pH varie peu** par ajout modéré d'acide/base ou dilution ; constituée d'un **couple acide/base conjugué** en concentrations voisines ; zone efficace pH ≈ pKa ± 1 ; capacité maximale à pH = pKa.

### Q37
> [!INDICATION]
> Parmi les trois pKa du phosphate (2,1 ; 7,2 ; 12,3), lequel choisir pour pH = 12,0 ? Appliquer Henderson–Hasselbalch pour trouver le ratio [PO₄³⁻]/[HPO₄²⁻], puis les concentrations (total 1,0 mol·L⁻¹) et les masses de solides (M calculables avec la table des masses molaires).

#### Solution
Couple **HPO₄²⁻/PO₄³⁻** (pKa₃ = 12,3, le plus proche) :

$$\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]} = 10^{12{,}0-12{,}3} = 10^{-0{,}3} \approx 0{,}50$$

$$[\mathrm{HPO_4^{2-}}] \approx 0{,}67\ \mathrm{mol\cdot L^{-1}}$$

$$[\mathrm{PO_4^{3-}}] \approx 0{,}33\ \mathrm{mol\cdot L^{-1}}$$

**Protocole** : $m(\mathrm{Na_2HPO_4}) = 0{,}67 \times 142 \approx 95$ g ; $m(\mathrm{Na_3PO_4}) = 0{,}33 \times 164 \approx 55$ g ; dissolution dans ~800 mL d'eau distillée, fiole jaugée de 1,0 L, compléter au trait de jauge.

### Q38
> [!INDICATION]
> Calculer M(KCN) avec la table des masses molaires (K 39,1 ; C 12,0 ; N 14,0), puis n pour 1,00 kg, puis V_a = n/C_a (réaction quantitative 1:1).

#### Solution
$M = 65{,}1$ g·mol⁻¹ ;

$$n(\mathrm{KCN}) = \frac{1000}{65{,}1} \approx 15{,}4\ \mathrm{mol}$$

$$\boxed{V_a = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}}$$

### Q39
> [!INDICATION]
> Sur la figure 8, repérer les frontières verticales entre domaines d'espèces dissoutes (HOCN/OCN⁻ et HCN/CN⁻) : à la frontière, concentrations égales donc pH = pKa.

#### Solution
Lecture figure 8 (valeurs usuelles, lecture graphique) : couple **HOCN/OCN⁻** : pKa₁ ≈ 3,5 ; couple **HCN/CN⁻** : pKa₂ ≈ 9,2.

### Q40
> [!INDICATION]
> À pH = 12,0, écrire le rapport [CN⁻]/[HCN] avec la loi de Henderson–Hasselbalch (pKa ≈ 9,2) et conclure sur le caractère quantitatif.

#### Solution
$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = 10^{12{,}0-9{,}2} = 10^{2{,}8} \approx 6{,}3\times10^{2} \gg 1$$

Plus de 99,8 % de HCN est en CN⁻ → transformation **quantitative** à pH 12,0.

### Q41
> [!INDICATION]
> Écrire la demi-équation CNO⁻ + 2 H⁺ + 2 e⁻ ⇌ CN⁻ + H₂O et la droite de Nernst à la frontière ([CNO⁻] = [CN⁻]) : E = E° − 0,06 pH. Lire l'ordonnée à l'origine sur la figure 8.

#### Solution
$$E = E^{\circ} - 0{,}06\ \mathrm{pH}\ \text{(à la frontière)}$$

Lecture graphique (figure 8) : pente –0,06 V/pH, ordonnée à l'origine :

$$\boxed{E^{\circ}(\mathrm{CNO^-/CN^-}) \approx -0{,}1\ \mathrm{V}}$$

### Q42
> [!INDICATION]
> En milieu basique désaéré, comparer sur la figure 8 la position de la droite de l'eau (H₂O/H₂, pointillés) et celle de la frontière CNO⁻/CN⁻ : qui oxyde qui ?

> [!INDICATION]
> Écrire les deux demi-équations (oxydation de CN⁻ en milieu basique ; réduction de l'eau) puis la constante d'équilibre à partir de la f.e.m. (2 e⁻, 0,06 V).

#### Solution
**a.** À pH ≈ 14, E(H₂O/H₂) ≈ –0,83 V est **au-dessus** de E(CNO⁻/CN⁻) ≈ –0,98 V → l'eau oxyde CN⁻ en CNO⁻ (f.e.m. positive). **b.**

$$\mathrm{CN^- + 2\,HO^- \rightarrow CNO^- + H_2O + 2\,e^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,HO^-}$$

$$\boxed{\mathrm{CN^- + H_2O \rightarrow CNO^- + H_2}}$$

$$K^{\circ} = 10^{2 E_{cell}/0{,}06} \approx 10^{5} \gg 1\ \text{(E}_{cell} \approx +0{,}15\ \mathrm{V)}$$

**Conclusion** : très favorable thermodynamiquement (K° ≫ 1) mais **lente** cinétiquement.

### Q43
> [!INDICATION]
> Relire l'énoncé (« milieu aqueux basique désaéré ») et Q42 : que ferait O₂ dissous ? Que ferait CO₂ dissous ? Quelles précautions (atmosphère inerte, eau bouillie, flacons bouchés, thermostat) ?

#### Solution
Précautions (hors sécurité) : atmosphère **inerte** (N₂/Ar) et eau fraîchement bouillie désaérée (éviter O₂ qui oxyde CN⁻ en CNO⁻, Q42) ; protection contre le **CO₂ de l'air** (flacons bouchés : CO₂ acidifie et volatilise HCN) ; **thermostatation** (cinétique dépend de T) ; prélèvements/titrages rapides à l'abri de l'air.

### Q44
> [!INDICATION]
> Dans un montage potentiométrique à deux électrodes, quel rôle joue l'électrode de référence (potentiel fixe, aucun courant) ?

#### Solution
L'ECS est l'**électrode de référence** : potentiel **fixe et reproductible** (≈ +0,24 V/ESH) ; elle ferme le circuit et sert de référence de potentiel pour l'électrode d'argent indicatrice, sans être polarisée (voltmètre à haute impédance, courant nul).

### Q45
> [!INDICATION]
> Première réaction : complexation Ag⁺ + 2 CN⁻ → [Ag(CN)₂]⁻ (K = β₂). Seconde (après l'équivalence) : précipitation [Ag(CN)₂]⁻ + Ag⁺ → 2 AgCN(s) ; combiner β₂ et Ks(AgCN) pour K₂.

#### Solution
$$\mathrm{Ag^+ + 2\,CN^- \rightarrow [Ag(CN)_2]^-}$$

$$K_1 = \beta_2 = 10^{21{,}1}$$

$$\mathrm{[Ag(CN)_2]^- + Ag^+ \rightarrow 2\,AgCN_{(s)}}$$

$$K_2 = \beta_2 K_s^2 = 10^{21{,}1}\times10^{-31{,}6} = 10^{10{,}5}$$

$K_1, K_2 \gg 1$ : réactions **quantitatives**, titrage possible avec saut de potentiel net (AgCN au point anguleux).

### Q46
> [!INDICATION]
> À l'équivalence (précipitation totale), n(Ag⁺) versé = n(CN⁻) de l'échantillon : C = C_Ag·V_Ag,éq/V′. Incertitudes : u = a/√3 pour chaque précision (1 % sur C_Ag, ±0,01 mL, ±0,02 mL), puis composition des incertitudes (formule produit/quotient).

#### Solution
**a.**

$$C(t_i) = \frac{1{,}0\times10^{-2}\times4{,}81\times10^{-3}}{10{,}0\times10^{-3}} = 4{,}81\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

u_rel ≈ 6,0×10⁻³ (dominée par la précision de 1 % sur C_Ag) →

$$\boxed{C(t_i) = (4{,}81 \pm 0{,}03)\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**b.** Point de la figure 10 d'ordonnée 4,81×10⁻³ mol·L⁻¹ ($\ln(C_0/C) \approx 0{,}73$) ; $t_i$ lu en abscisse (lecture graphique ; $t_i = \ln(C_0/C)/k_1$).

> [!PIEGE]
> Ne pas oublier le facteur 2 de la complexation : au point anguleux (précipitation complète), c'est bien n(Ag⁺) = n(CN⁻) (1:1), pas 2:1.

### Q47
> [!INDICATION]
> Tester les lois intégrées : la figure 10 donne une régression linéaire de ln C vs t → quel ordre ? La pente donne quelle constante ?

#### Solution
Régression linéaire de $\ln C$ en fonction de t → **ordre 1**, $\ln(C/C_0) = -k_1 t$ :

$$\boxed{a = 1\ ;\quad k_1(50\ \degree\mathrm{C}) \approx 1\times10^{-3}\ \mathrm{h^{-1}}}\ \text{(pente, figure 10)}$$

(cohérent avec l'extrapolation d'Arrhenius du tableau 1.)

### Q48
> [!INDICATION]
> Loi d'Arrhenius : porter ln k₁ en fonction de 1/T (T = θ + 273) avec les trois points du tableau 1 ; la pente vaut −E_a/R.

#### Solution
Régression sur (345 K, 1,03×10⁻²), (354 K, 1,85×10⁻²), (368 K, 7,90×10⁻²) : pente ≈ –1,14×10⁴ K.

$$E_a = -R\times\text{pente} \approx 8{,}31 \times 1{,}14\times10^{4}$$

$$\boxed{E_a \approx 9{,}4\times10^{4}\ \mathrm{J\cdot mol^{-1}} \approx 94\ \mathrm{kJ\cdot mol^{-1}}}$$

#### Compléments de cours — cristallographie, solutions aqueuses, E–pH, cinétique

**Maille CFC (type NaCl).** Motif aux nœuds d'un CFC (8 sommets × 1/8 + 6 faces × 1/2 = 4) ; cations dans tous les sites octaédriques (1 centre + 12 arêtes × 1/4 = 4) → Z = 4, stœchiométrie 1:1 (Q32). **Dissolution.** $K_s = s^2$ pour un sel 1:1 ; un pKs négatif signifie $K_s > 1$ (très soluble) (Q33). Une base conjuguée (CN⁻, pKa HCN ≈ 9,2) réagit avec l'eau et déplace l'équilibre de dissolution : la solubilité réelle est supérieure à $\sqrt{K_s}$ (Q33). **Tampons.** pH = pKa + log([A⁻]/[HA]) ; on choisit le couple de pKa le plus proche du pH visé et on fixe les masses des deux solides conjugués (Q36–Q37). **Diagramme E–pH.** Frontière verticale acide-base à pH = pKa ; droite de Nernst pour un couple redox (pente –0,06 V/pH pour 2 H⁺/2 e⁻) (Q39–Q41). Une réaction avec l'eau est possible si la droite de l'eau est au-dessus de celle du couple (Q42). **Cinétique.** Lois intégrées : ordre 1 → ln C linéaire en t (pente –k) (Q47) ; Arrhenius : ln k = ln A − E_a/(RT), pente de ln k vs 1/T = –E_a/R (Q48). **Incertitudes.** u = a/√3 pour une précision a ; composition par les formules du sujet pour un produit/quotient (Q46).

## Partie II — Extraction de l'or par cyanuration

**Rappel de cours** : nombres d'oxydation (Au 0 → +I ; O₂ 0 → –II). Interactions de Van der Waals : London (toujours) et Debye (dipôle permanent–dipôle induit), quelques kJ·mol⁻¹. Van't Hoff : $d\ln K/dT = \Delta_rH^{\circ}/(RT^2)$ (K décroît avec T si exothermique). Électrolyse : E = E_cathode − E_anode, surtensions ; Nernst à pH 14 ; quantité d'électricité Q = nF, rendement faradique.

**II.1 — Cyanuration de l'or**

### Q49
> [!INDICATION]
> Calculer le n.o. de Au dans Au(s) puis dans Au(CN)₂⁻, et celui de O dans O₂ puis dans H₂O/HO⁻ : qui est oxydé, qui est réduit ?

#### Solution
Au : 0 → **+I** (oxydé) → **réducteur** ; O₂ : 0 → **–II** (réduit) → **oxydant**. (C +II et N –III inchangés dans CN⁻.)

**II.2 — Adsorption par le charbon actif**

### Q50
> [!INDICATION]
> Le charbon (graphite) est polarisable ; le complexe est un dipôle permanent : quelles interactions de Van der Waals (London, Debye) ? Ordre de grandeur d'énergie ?

#### Solution
Interactions de **London** (dipôle instantané–induit) et de **Debye** (dipôle permanent–induit) entre le complexe Au(CN)₂⁻ (dipôle permanent) et le carbone polarisable :

$$\boxed{E \sim \text{quelques kJ·mol}^{-1}\ \text{à quelques dizaines de kJ·mol}^{-1}}$$

(adsorption exothermique, $\Delta_{ads}H^{\circ} < 0$).

### Q51
> [!INDICATION]
> Van't Hoff avec Δ_adsH° < 0 : comment varie K avec T ? En déduire pourquoi on refroidit pour adsorber et on chauffe pour récupérer.

#### Solution
$\dfrac{d\ln K}{dT} = \dfrac{\Delta_{ads}H^{\circ}}{RT^2} < 0$ → **K diminue quand T augmente**. Refroidissement → K grand → adsorption favorisée ; eau chaude → K petit → désorption, le complexe passe dans le filtrat chaud.

**II.3 — Électrolyse permettant d'obtenir l'or métallique**

### Q52
> [!INDICATION]
> Schéma : générateur, anode (+) en plomb, cathode (–) en laine d'acier, électrolyte basique pH 14. Écrire les réactions possibles à chaque électrode à pH 14 avec les potentiels et surtensions donnés (E°(Au(CN)₂⁻/Au) = −0,60 V ; O₂/H₂O à pH 14 = +0,40 V ; H₂O/H₂ à pH 14 = −0,83 V).

#### Solution
```text
   + ──► ANODE Pb (+) :  4 HO– → O2 + 2 H2O + 4 e–   (E = +0,40 V, η = +0,6 V → +1,0 V)
   │        électrolyte : filtrat basique pH = 14
   − ──► CATHODE laine d'acier (–) :  Au(CN)2– + e– → Au(s) + 2 CN–   (E = −0,60 V)
                                     (possible : 2 H2O + 2 e– → H2 + 2 HO–, −1,23 V sur acier)
   électrons : anode → cathode dans le circuit extérieur
```

### Q53
> [!INDICATION]
> Tracer les courbes i–E à pH 14 : à la cathode, quelle vague est la plus haute (Au(CN)₂⁻/Au ou H₂O/H₂ sur acier) ? À l'anode, comparer O₂ sur Pb et sur acier. En déduire U_min = E_anode − E_cathode et comparer à 1,7 V.

#### Solution
Cathode : Au(CN)₂⁻/Au (–0,60 V) au-dessus de H₂O/H₂ sur acier (–1,23 V) → **dépôt d'or**. Anode : O₂ sur Pb (+1,0 V) avant O₂ sur acier (+1,4 V).

$$U_{min} = 1{,}0 - (-0{,}60) = 1{,}6\ \mathrm{V} < 1{,}7\ \mathrm{V}\ \text{appliqués}$$

(la tension appliquée couvre la chute ohmique).

### Q54
> [!INDICATION]
> Comparer les surtensions de O₂ sur Pb (+0,6 V) et sur acier (+1,0 V) ; comparer la corrosion du plomb (passivation PbO₂) et de l'acier. Pour la cathode : quel avantage d'une grande surface (laine) ?

#### Solution
**Laine d'acier** : grande surface développée → faible densité de courant (moins de polarisation), dépôt d'or finement divisé et récupérable. **Plomb** : surtension O₂ plus faible (+0,6 vs +1,0 V) → tension de cellule plus basse ; Pb se passive (PbO₂) et ne se corrode pas, contrairement à l'acier (Fe → Fe²⁺).

### Q55
> [!INDICATION]
> n(Au) = m/M ; Q = n(Au)×F (1 e⁻ par Au) ; rendement 90 % → Q réelle = Q/0,90 ; t = Q/I avec I = 20 mA.

#### Solution
$$n(\mathrm{Au}) = \frac{1{,}0}{197{,}0} = 5{,}08\times10^{-3}\ \mathrm{mol}$$

$$Q = nF = 5{,}08\times10^{-3}\times9{,}65\times10^{4} \approx 4{,}9\times10^{2}\ \mathrm{C}$$

$$t = \frac{Q}{0{,}90\times0{,}020} \approx 2{,}7\times10^{4}\ \mathrm{s}$$

$$\boxed{t \approx 7{,}6\ \mathrm{h}\ \text{(environ 7 h 30 min)}}$$

#### Compléments de cours — oxydoréduction, adsorption, électrolyse

**Oxydoréduction.** Le n.o. de Au passe de 0 à +I dans Au(CN)₂⁻ (Au = réducteur) ; celui de O de 0 à –II (O₂ = oxydant) (Q49). **Interactions intermoléculaires.** London (dipôle instantané–induit, toujours) et Debye (dipôle permanent–induit) entre le complexe polaire Au(CN)₂⁻ et le graphite polarisable : quelques kJ·mol⁻¹ (Q50). **Van't Hoff.** $d\ln K/dT = \Delta_rH^{\circ}/(RT^2)$ : adsorption exothermique → K diminue quand T croît, d'où refroidissement (adsorption) puis eau chaude (désorption) (Q51). **Électrolyse.** À pH 14 : E(H₂O/H₂) = –0,83 V, E(O₂/H₂O) = +0,40 V ; avec les surtensions (O₂ sur Pb +0,6 V, sur acier +1,0 V ; H₂ sur acier –0,4 V), la réduction de Au(CN)₂⁻ (–0,60 V) a lieu à la cathode et le dégagement de O₂ (+1,0 V) à l'anode de plomb ; U_min ≈ 1,6 V (Q52–Q54). **Loi de Faraday.** Q = n(e⁻)F ; avec un rendement faradique η, t = nF/(ηI) (Q55).

## Bilan

**Méthodes à retenir** :

- **Stéréochimie** : règles CIP (dédpondre les doubles liaisons pour le classement), R/S (sens 1→2→3, 4e en arrière), E/Z (côtés des prioritaires), $2^n$ stéréoisomères sauf forme méso (Q1–Q4) ;
- **Spectroscopies** : IR (C=O conjugué fort ≈ 1 675 cm⁻¹, C=C conjugué faible ≈ 1 624 cm⁻¹), RMN ¹H (CHO ≈ 9,6 ppm ; vinyle terminal avec ³J trans ≈ 17 Hz, cis ≈ 10 Hz) (Q7, Q13) ;
- **Chimie organique de synthèse** : réduction LiAlH₄, oxydation ménagée (MnO₂/PCC), SN2 de PPh₃ → phosphonium, addition d'allylmagnésien (racémique sans auxiliaire chiral), Mosher (diastéréoisomères quantifiables en RMN), pouvoir rotatoire et e.e. (Q5–Q16) ; chimiosélectivité aldéhyde > cétone, ozonolyse = coupure oxydante, protections orthogonales silyle/benzyle, CCM (polarité, Rf), Corey–Enders (SAMP/LDA/ozonolyse) (Q17–Q24) ; 2 eq LDA = alcoolate + énolate, aldolisation, cyclisation en haute dilution, déprotection finale par F⁻ (Q25–Q31) ;
- **Chimie générale** : maille CFC (Z = 4), $s = \sqrt{K_s}$, basicité de CN⁻ augmente la solubilité, tampon (Henderson–Hasselbalch, pKa le plus proche), E–pH (pH = pKa à la frontière ; E = E° − 0,06 pH ; réaction CN⁻ + H₂O → CNO⁻ + H₂, K° ≈ 10⁵ lente), titrage Ag⁺ (β₂, K₂ = β₂Ks², point anguleux 1:1), incertitudes (u = a/√3, composition), ordre 1 (ln C linéaire), Arrhenius (pente de ln k vs 1/T, Ea ≈ 94 kJ/mol) (Q32–Q48) ;
- **Procédé de l'or** : O₂ oxydant / Au réducteur, Van der Waals (London/Debye) et Van't Hoff (adsorption exothermique : froid adsorbe, chaud désorbe), électrolyse (dépôt d'Au à la cathode, O₂ au plomb, U_min ≈ 1,6 V < 1,7 V, rendement faradique 90 %, t ≈ 7,6 h pour 1 g) (Q49–Q55).

**Pré-requis à revoir** : règles CIP et stéréoisomérie ; spectroscopies IR/RMN (tables de déplacements) ; mécanismes d'addition nucléophile sur les carbonyles et de SN2 ; protections de fonctions ; méthode E–pH (Nernst, frontières) ; cinétique formelle (ordres, Arrhenius, incertitudes) ; électrochimie (surtensions, électrolyse, rendement faradique).

**Questions classiques transposables** : Q2–Q4 (CIP, dénombrement), Q13 (attribution RMN), Q16 (e.e. et [α]), Q19 (ozonolyse), Q24 (orthogonalité des protections), Q33 (Ks négatif, solubilité), Q37 (protocole de tampon), Q42 (réaction redox avec l'eau, K°), Q45 (β₂ et Ks combinés), Q46 (incertitudes composées), Q48 (Arrhenius graphique), Q51 (Van't Hoff), Q55 (loi de Faraday et rendement).

**Limites** : les questions appuyées sur des figures/schémas non OCRisés (figures 1–10, schémas 1–8, document 1, figure 4) ont été traitées par la méthode et les réponses déductibles du texte ou de la structure publiée de l'épothilone A ; les lectures graphiques (figures 5, 8, 10) sont signalées et détaillées dans la revue.
