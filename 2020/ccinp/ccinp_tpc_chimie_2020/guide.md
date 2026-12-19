# CCINP TPC — Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3dcd6912b4a98ba690f299c8d4dbc05e2e26408a#diff-9b0df80fc3ea74ebc165b0bb175bf13d2c9c3f157de3e6894b932e469f3f974c) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2020 (TPC3C, mardi 5 mai 2020, 8 h – 12 h, 4 h, calculatrices autorisées). Le sujet (16 pages) comporte **deux problèmes indépendants**, pour **47 questions** (Q1 à Q47), avec des données en fin de chaque problème (tables RMN $^1$H et IR, rayons covalents/ioniques, électronégativités, énergies d'OA/OM, enthalpies standard de formation, potentiels standard et surtensions sur Pt, diagramme E–pH du bore).

**Découpage et notions mobilisées** :

- **Problème 1 — Synthèse de la (+)-synargentolide B (Q1–Q22)** : chimie organique de synthèse. Chiralité et pool chiral (Q1–Q2) ; stéréochimie des sucres (ribose : descripteurs R/S, anomérie α/β, conformation chaise, mutarotation) (Q3–Q6) ; protection de diol (acétonide, Dean-Stark), réaction de Wittig (Q7–Q9) ; spectroscopies RMN/IR, tosylation, protocole de purification (Q10–Q14) ; réductions (LiAlH4 vs NaBH4), estérification (Q15–Q16) ; lactide et stéréoisomérie (Q17), synthèse magnésienne (Q18) ; oxydation au CrO3/pyridine, allylation asymétrique au (R)-BINOL/Ti(O-iPr)4 (Q19–Q20) ; métathèse cyclisante (Q21) ; polymère PLA (Q22).
- **Problème 2 — Le tétrahydruroborate de sodium NaBH4 (Q23–Q47)** : structure électronique, Lewis et VSEPR (Q23–Q24) ; thermochimie des synthèses (variance, entropie, rendement) (Q25–Q27) ; structure cristalline type NaCl et rayons ioniques (Q28–Q30) ; stabilité dans l'eau (diagramme E–pH), constante d'équilibre d'hydrolyse et capacités de stockage massique en H2 (Q31–Q34) ; cinétique (ordres partiels, temps de demi-réaction, AEQS) (Q35–Q37) ; méthode des fragments et diagrammes d'OM (H2, H4, BH4− plan-carré/tétraédrique, BH5) (Q38–Q42) ; électrolyse de l'eau et énergie massique de combustion (Q43–Q47).

**Difficulté et gestion du temps** : 4 h pour 47 questions, soit environ 5 minutes par question en moyenne — il faut avancer sans s'arrêter. **Questions abordables à ne pas manquer** : Q1–Q2 (définitions de cours), Q3–Q5 (stéréochimie classique), Q10 (lecture de spectre guidée par les tables), Q17 (spectres du lactide), Q23–Q24 (Lewis/VSEPR), Q26 (variance, formule directe), Q28–Q30 (géométrie de la maille NaCl), Q32–Q33 (calculs guidés), Q38 (diagramme de H2), Q46–Q47 (calculs d'énergie massique). Les questions de mécanisme (Q4, Q12, Q37) et de synthèse (Q18, Q21) demandent plus de réflexion : les laisser pour la fin si elles bloquent.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et schémas réactionnels (figures 1 à 5, schémas 1 à 5, courbe de la figure 4) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée (voir la revue).

## Problème 1 — Synthèse de la (+)-synargentolide B

**1. Présentation de la (+)-synargentolide B.** Cette courte partie pose le vocabulaire de la stéréochimie. **Rappel de cours** : une molécule est chirale lorsqu'elle n'est pas superposable à son image dans un miroir ; la cause usuelle est la présence d'un atome de carbone asymétrique (4 substituants différents). Une molécule chirale possède un **pouvoir rotatoire** non nul : elle fait tourner le plan de polarisation d'une lumière polarisée (dextrogyre « + », lévogyre « − »). Un réactif naturel énantiopur (acide lactique, acide tartrique, mannitol) appartient au « pool chiral » : sa chiralité est transmise au produit lors de la synthèse.

### Q1
> [!INDICATION]
> Le signe « (+) » devant le nom de la molécule est un indice : de quelle propriété physique ce signe est-il la convention usuelle ?

> [!INDICATION]
> Pourquoi une molécule peut-elle dévier le plan de polarisation de la lumière ? Chercher la cause structurale (centres stéréogènes, superposabilité à l'image dans un miroir).

#### Solution
La (+)-synargentolide B présente une **activité optique** : elle dévie le plan de polarisation d'une lumière polarisée linéairement (pouvoir rotatoire non nul ; le signe « + » indique qu'elle est dextrogyre). Elle la doit à sa **chiralité** : la molécule possède des centres stéréogènes (atomes de carbone asymétriques) et n'est pas superposable à son image dans un miroir ; c'est cette chiralité qui lui confère son pouvoir rotatoire.

> [!METHODE]
> « (+) » ou « (−) » devant un nom = pouvoir rotatoire positif ou négatif : penser immédiatement chiralité, puis rechercher les carbones asymétriques.

### Q2
> [!INDICATION]
> Quelles propriétés communes partagent l'acide (S)-lactique, l'acide (2S,3S)-tartrique et le D-mannitol (origine, coût, stéréochimie) ?

> [!INDICATION]
> Quel avantage un réactif énantiopur apporte-t-il pour la stéréochimie du produit formé (éviter le mélange racémique) ?

#### Solution
Ce sont des espèces **chirales et énantiopures**, d'origine naturelle, abondantes et peu coûteuses (lait, jus de raisin, algues marines) : on parle de « pool chiral ». Partir d'un réactif énantiopur permet un **transfert de chiralité** : la stéréochimie du produit est imposée par celle du réactif, ce qui permet d'obtenir sélectivement le stéréoisomère visé (la (+)-synargentolide B) sans mélange racémique — indispensable ici pour comparer les propriétés physico-chimiques des différents stéréoisomères à l'espèce isolée.

> [!PIEGE]
> Ne pas dire « ces molécules sont utilisées parce qu'elles sont naturelles » : l'argument décisif est leur **énantiopureté** (un seul énantiomère), pas leur origine.

**2. Étude du ribose.** Cette partie mobilise la stéréochimie des oses et la chimie des hémiacétals. **Rappel de cours** : un aldose linéaire cyclise par addition nucléophile intramoléculaire d'un OH sur le carbonyle (hémiacétalisation) ; le carbone carbonyle devient le **carbone anomère** C1. Les deux formes cycliques différant seulement par la configuration de C1 sont des **anomères** (α : OH anomère trans du CH2OH, β : cis, en série D). En solution, la forme linéaire, les furanoses et les pyranoses sont en équilibre (mutarotation), que l'on suit par polarimétrie. En projection de Fischer du D-ribose, tous les OH sont à droite. La conformation chaise $^{4}C_{1}$ d'un pyranose place les substituants soit axiaux (verticaux, alternés haut/bas), soit équatoriaux ; les gros substituants préfèrent l'équatorial (interactions 1,3-diaxiales).

### Q3
> [!INDICATION]
> Quels atomes de carbone de la forme linéaire $\mathrm{OHC{-}CHOH{-}CHOH{-}CHOH{-}CH_2OH}$ portent 4 substituants différents ?

> [!INDICATION]
> En projection de Fischer (OH à droite pour le D-ribose), appliquer la règle de lecture du descripteur (priorités CIP, H horizontal = vers l'observateur → inversion du sens de lecture).

#### Solution
Les centres stéréogènes sont C2, C3 et C4. Dans la projection de Fischer du D-ribose, les trois OH sont à droite, ce qui donne :

$$\boxed{(2R,\ 3R,\ 4R)}$$

> [!PIEGE]
> Erreur classique : croire que « OH à droite en Fischer = S ». Avec le H en horizontal (vers soi), le sens apparent est inversé : ici, tous les centres sont R.

### Q4
> [!INDICATION]
> Nommer la réaction entre un aldéhyde et un alcool intramoléculaire (produit : hémiacétal cyclique). Quels OH peuvent attaquer (C4 → cycle à 5, C5 → cycle à 6) ?

> [!INDICATION]
> Mécanisme en catalyse acide : protonation du carbonyle, attaque nucléophile de l'OH, déprotonation. Quels atomes forment le cycle dans le cas de la pyranose ?

#### Solution
La réaction est une **hémiacétalisation intramoléculaire** (cyclisation) : addition nucléophile d'un groupe hydroxyle de la chaîne sur le carbone de la fonction aldéhyde, conduisant à un hémiacétal cyclique — cycle à 5 atomes (ribofuranose) si l'OH de C4 attaque, cycle à 6 atomes (ribopyranose) si l'OH de C5 attaque. Mécanisme (catalyse acide, cas du pyranose) : protonation de l'oxygène du carbonyle ; attaque nucléophile de l'OH de C5 sur le carbone C1 avec fermeture du cycle à 6 atomes ; déprotonation : C1 devient le **carbone anomère**, porteur d'un OH.

### Q5
> [!INDICATION]
> α et β ne diffèrent que par un centre : lequel ? Nommer cette relation de stéréochimie (anomérie).

> [!INDICATION]
> Quelle conformation du pyranose minimise les répulsions stériques ? Où placer les 4 substituants du β-D-ribopyranose dans la chaise $^{4}C_{1}$ ?

#### Solution
L'α-D-ribopyranose et le β-D-ribopyranose sont des **anomères** : diastéréoisomères (épimères) qui ne diffèrent que par la configuration du carbone anomère C1. Conformation a priori la plus stable du β-D-ribopyranose : dans le cycle à 6 atomes, C5 est un $\mathrm{CH_2}$ et les quatre groupes OH sont portés par C1, C2, C3 et C4. La **chaise $^{4}C_{1}$** est celle qui place le **maximum de OH en position équatoriale** — OH de C1, C2 et C4 équatoriaux, seul l'OH de C3 restant axial (représentation en perspective : chaise vue de biais, liaisons axiales verticales alternées, liaisons équatoriales dans le plan moyen). Justification : cette conformation minimise les **interactions 1,3-diaxiales** (un seul OH axial), ce qui la rend plus stable que l'autre chaise ($^{1}C_{4}$, trois OH axiaux) et que l'anomère α (deux OH axiaux) — d'où la prédominance du β-D-ribopyranose (58,5 %).

> [!METHODE]
> Stabilité d'une chaise = compter les substituants axiaux (et leur taille) : la chaise avec le moins de gros groupes axiaux gagne.

### Q6
> [!INDICATION]
> Les deux anomères ont des pouvoirs rotatoires différents : quelle grandeur mesurée au polarimètre varie donc au cours de la mutarotation ?

> [!INDICATION]
> La rotation observée est la moyenne pondérée des rotations des deux espèces : écrire $\alpha(t)$ en fonction des fractions (1−x) et x, où $x = \xi/V$ est l'avancement volumique.

#### Solution
On suit la transformation (mutarotation) par **polarimétrie** : mesure de l'angle de rotation $\alpha$ du plan de polarisation. À chaque instant :

$$\alpha(t) = l\,c_0\left[(1-x)\,[\alpha]_{\alpha} + x\,[\alpha]_{\beta}\right]$$

où $l$ est la longueur de la cuve, $c_0$ la concentration totale en ribose et $x = \xi/V$ l'avancement volumique de la transformation $\alpha \to \beta$. D'où :

$$\boxed{x = \frac{\alpha(t) - \alpha(0)}{\alpha(\infty) - \alpha(0)}}$$

**3. Synthèse du synthon 7 à partir du ribose.** Cette partie enchaîne protection de diol, réaction de Wittig et transformations fonctionnelles classiques. **Rappel de cours** : un diol vicinal se protège en **acétonide** (cétal cyclique) par la propanone en catalyse acide ; la réaction est équilibrée et l'eau formée peut être éliminée (Dean-Stark, azéotrope). Un aldéhyde réagit avec l'ylure de phosphonium $\mathrm{Ph_3P{=}CH_2}$ (réaction de Wittig) pour donner un alcène terminal ; l'ylure se prépare par quaternisation de $\mathrm{PPh_3}$ par un halogénure de méthyle suivie d'une déprotonation par une base forte. En RMN $^1$H, la multiplicité se lit par le nombre de voisins équivalents (n+1) et les tables de $\delta$ et de $J$ sont fournies. Un alcool se transforme en tosylate (TsCl, base) : $\mathrm{-OTs}$ est un excellent groupe partant. LiAlH4 (dans un solvant aprotique comme le THF) délivre $\mathrm{H^-}$ et réduit les tosylates (SN2) ; NaBH4, plus doux, tolère le méthanol. Un acétal s'hydrolyse en milieu acide.

### Q7
> [!INDICATION]
> Propanone + diol en catalyse acide : nommer la réaction (acétalisation) et écrire l'équation avec l'eau comme sous-produit. Quel réactif du tableau 1 peut remplacer la propanone en piégeant l'eau ?

> [!INDICATION]
> Quel rôle joue l'APTS (acide para-toluènesulfonique) du tableau 1 ? Faut-il un solvant particulier ?

#### Solution
La formation de l'acétonide 2 est une **acétalisation** : protection du diol vicinal par la propanone (cétal cyclique) :

$$\boxed{\mathrm{ribofuranose + propanone \rightleftharpoons acétonide\ 2 + H_2O}}$$

Conditions opératoires (tableau 1) : **propanone** en excès (réactif et solvant) — ou **2,2-diméthoxypropane**, qui consomme l'eau formée (→ propanone + méthanol) et déplace l'équilibre — avec une quantité **catalytique d'APTS** comme catalyseur acide.

### Q8
> [!INDICATION]
> Pour déplacer un équilibre produisant de l'eau, quel montage élimine l'eau en continu par distillation azéotropique (Dean-Stark) ?

> [!INDICATION]
> Comparer les températures d'ébullition des hétéroazéotropes du tableau 2 (38 °C avec CH2Cl2, 69 °C avec le benzène) à celle de la propanone (56 °C, tableau 1) : avec quel solvant l'azéotrope part-il avant la propanone ?

#### Solution
Le dispositif usuel est le **montage de Dean-Stark** : distillation azéotropique avec retour du solvant déshydraté — l'eau est éliminée en continu et l'équilibre est déplacé vers le produit (Le Chatelier). Il est utilisable ici **à condition de choisir le dichlorométhane** : l'hétéroazéotrope eau–dichlorométhane bout à $T_H = 38\ °C$, **inférieure** à l'ébullition de la propanone ($56\ °C$) : l'eau est entraînée à 38 °C sans entraîner la propanone. Avec le benzène, l'hétéroazéotrope bout à $69\ °C > 56\ °C$ : la propanone distillerait avant l'eau, le dispositif serait inopérant. **Conclusion** : Dean-Stark oui avec $\mathrm{CH_2Cl_2}$, non avec le benzène.

> [!PIEGE]
> Le critère n'est pas « le solvant bout bas » mais « l'azéotrope eau–solvant bout plus bas que le réactif à conserver (propanone) ».

### Q9
> [!INDICATION]
> Quelle fonction de l'acétonide 2 rend la réaction de Wittig possible ? (penser à la forme ouverte du sucre)

> [!INDICATION]
> Préparation de l'ylure : quaternisation de PPh3 par CH3Br, puis déprotonation par une base forte — écrire les deux étapes.

#### Solution
La transformation de l'acétonide 2 en composé 3 est une **réaction de Wittig** ; elle est possible parce que 2 porte une fonction **aldéhyde** (forme ouverte du hémiacétal), que l'ylure transforme en alcène terminal $\mathrm{{=}CH_2}$. Préparation de $\mathrm{Ph_3P{=}CH_2}$ : (i) substitution nucléophile $\mathrm{PPh_3 + CH_3Br \to [Ph_3PCH_3]^+\,Br^-}$ (sel de méthyltriphénylphosphonium) ; (ii) déprotonation par une base forte (n-BuLi dans le THF anhydre, ou NaH) :

$$\boxed{\mathrm{[Ph_3PCH_3]^+Br^- + B^- \longrightarrow Ph_3P{=}CH_2 + BH + Br^-}}$$

### Q10
> [!INDICATION]
> δ = 1,43 ppm, singulet, 6H : chercher dans la molécule 4 un groupe de 6 H équivalents sans voisin hydrogène (acétonide C(CH3)2, carbone quaternaire).

> [!INDICATION]
> δ = 5,38 ppm, ddd, 1H : quelle zone de la table de δ correspond (4,5–6,0 ppm) ? Combien de voisins non équivalents pour obtenir un ddd (couplages cis/trans de =CH2 et couplage allylique) ?

#### Solution
- $\delta = 1{,}43$ ppm, singulet, 6H : les **deux groupes méthyle équivalents** du groupe isopropylidène $\mathrm{C(CH_3)_2}$ de l'acétonide ; le carbone quaternaire voisin ne porte pas d'hydrogène, donc pas de couplage → singulet, intégration 6H.
- $\delta = 5{,}38$ ppm, ddd, 1H : le **proton vinylique** $\mathrm{-CH{=}CH_2}$ (zone 4,5–6,0 ppm de la table), couplé aux deux protons terminaux $\mathrm{{=}CH_2}$ (cis ≈ 10 Hz, trans ≈ 17 Hz) et au proton allylique voisin $\mathrm{-CH<}$ (≈ 6 Hz) → doublet de doublets de doublets.

Bandes IR caractéristiques de 4 : bande large **O–H** vers 3300–3600 cm⁻¹ (alcool primaire $\mathrm{CH_2OH}$) et bande **C=C** vers 1580–1620 cm⁻¹ ; pas de bande C=O.

> [!METHODE]
> Attribuer un spectre RMN : intégration → nombre de H ; multiplicité → nombre de voisins ; δ → table de déplacements ; idem en IR avec la table des nombres d'onde.

### Q11
> [!INDICATION]
> 4 possède un OH primaire : avec TsCl, quelle fonction devient-on ? (tosylate). Représenter la chaîne carbonée de 5 en formule topologique.

> [!INDICATION]
> Pourquoi cette transformation est-elle utile ? Comparer le pouvoir de groupe partant de OH et de OTs.

#### Solution
Le composé 5 est le **tosylate** du composé 4 (l'OH primaire de 4 est remplacé par $\mathrm{-OTs}$) : chaîne $\mathrm{CH_2{=}CH{-}CH{-}CH{-}CH_2{-}OTs}$ avec le pont acétonide $\mathrm{O{-}C(CH_3)_2{-}O}$ entre les deux carbones centraux. Intérêt : transformer l'OH, **mauvais groupe partant**, en groupe tosylate, **excellent groupe partant** (anion $\mathrm{TsO^-}$ stabilisé par résonance), ce qui permet ensuite une substitution nucléophile (par $\mathrm{H^-}$ de LiAlH4 → désoxygénation en $\mathrm{CH_3}$).

### Q12
> [!INDICATION]
> Mécanisme de la tosylation : qui déprotonne l'alcool ? Sur quel atome l'alcoolate attaque-t-il TsCl (S, pas C) ? Quel ion est déplacé ?

> [!INDICATION]
> Rôle de Et3N : base qui capte HCl — écrire l'équation bilan avec Et3NH+Cl−.

#### Solution
Mécanisme : la triéthylamine déprotonne l'alcool de 4 → alcoolate $\mathrm{RO^-}$ ; celui-ci attaque le **soufre** du chlorure de tosyle (substitution nucléophile sur le soufre), en déplaçant $\mathrm{Cl^-}$ :

$$\boxed{\mathrm{RO^- + TsCl \longrightarrow RO{-}SO_2{-}C_6H_4{-}CH_3 + Cl^-}}$$

Rôle de $\mathrm{Et_3N}$ : **base** — elle déprotonne l'alcool et capte le HCl libéré (sel $\mathrm{Et_3NH^+Cl^-}$), ce qui déplace la réaction vers la formation du tosylate 5.

> [!PIEGE]
> L'attaque a lieu sur le soufre (substitution nucléophile au soufre, intermédiaire tétraédrique), pas sur le carbone aromatique.

### Q13
> [!INDICATION]
> Relire le protocole étape par étape et rattacher chaque opération à son rôle : quench acide, extraction, lavages (NaHCO3 puis eau), séchage, évaporation, chromatographie.

#### Solution
Après les 3 h d'agitation : (i) ajout d'acide chlorhydrique 1 mol/L : **quench** — hydrolyse du chlorure de tosyle en excès et protonation de la triéthylamine ; (ii) extraction au dichlorométhane (2 × 15 mL) : le produit 5, organique, passe en phase organique ; (iii) lavage par $\mathrm{NaHCO_3}$ saturé : neutralisation des acides résiduels (HCl, acide tosylique), qui passent en phase aqueuse ; (iv) lavage à l'eau : élimination des sels dissous ; (v) séchage sur $\mathrm{MgSO_4}$ anhydre : élimination de l'eau résiduelle ; (vi) évaporation sous pression réduite : élimination du solvant → huile brute ; (vii) chromatographie séparative sur colonne de silice (éluant éthanoate d'éthyle/hexane 1:9) : **purification** de 5.

> [!METHODE]
> Protocole de traitement : quench → extraction → lavages acide/base/eau → séchage → évaporation → purification. Chaque étape a un verbe dédié.

### Q14
> [!INDICATION]
> Principe de la chromatographie sur colonne : qui est la phase stationnaire (silice polaire), qui est la phase mobile ? Que retient la silice ?

> [!INDICATION]
> Pourquoi ni l'hexane pur ni l'éthanoate d'éthyle pur ? Ajuster la polarité du mélange pour viser Rf ≈ 0,2–0,3.

#### Solution
La chromatographie sur colonne repose sur le même principe que la CCM : la **silice** (phase stationnaire polaire, groupes Si–OH) retient les composés par adsorption d'autant plus fortement qu'ils sont polaires ; la **phase mobile** (éluant) entraîne les composés d'autant plus vite qu'ils sont apolaires. L'éluant doit avoir une polarité intermédiaire : l'**hexane pur** est trop apolaire (les composés polaires restent en tête de colonne, non élués) ; l'**éthanoate d'éthyle pur** est trop polaire (tout élue avec le front de solvant, sans séparation). Le mélange éthanoate d'éthyle/hexane 1:9 ajuste la polarité pour viser un $R_f$ d'environ 0,2–0,3 et séparer 5 des impuretés.

### Q15
> [!INDICATION]
> LiAlH4 est un hydrure puissant : que se passe-t-il avec un solvant protique comme le méthanol ? Pourquoi le THF convient-il (aprotique, éther) ?

> [!INDICATION]
> Enchaînement 5 → 6 : SN2 de H− sur le carbone portant OTs (désoxygénation), puis hydrolyse acide de l'acétonide. Dans quel ordre ?

#### Solution
LiAlH4 est un réducteur très puissant qui réagit violemment avec les solvants protiques : dans le méthanol il serait détruit avant d'avoir réagi :

$$\mathrm{LiAlH_4 + 4\,CH_3OH \longrightarrow LiAl(OCH_3)_4 + 4\,H_2}$$

Le **THF**, solvant aprotique éthéré, le dissout et le stabilise (coordination de l'éther sur l'aluminium) : la réaction y est possible. NaBH4, beaucoup moins réactif, tolère au contraire le méthanol. Enchaînement 5 → 6 : (i) attaque nucléophile de l'hydrure $\mathrm{H^-}$ (délivré par LiAlH4) sur le carbone primaire porteur de $\mathrm{-OTs}$ : substitution $\mathrm{S_N2}$ avec départ de $\mathrm{TsO^-}$ → **désoxygénation** en $\mathrm{CH_3}$ ; (ii) hydrolyse acide (HCl 3 mol/L) de l'acétonide (acétal) → libération des deux OH → **diol 6**.

> [!PIEGE]
> Ne pas confondre les deux hydrures : LiAlH4 = fort, solvant protique interdit (THF/éther) ; NaBH4 = doux, méthanol autorisé.

### Q16
> [!INDICATION]
> Acide éthanoïque + alcool = estérification de Fischer : lente, équilibrée, rendement limité. Quelle alternative avec un dérivé activé de l'acide (chlorure d'acyle ou anhydride) et une base ?

#### Solution
**Non**, pas efficacement : avec de l'acide éthanoïque, on aurait une estérification de Fischer, lente et équilibrée (rendement limité ; il faudrait un catalyseur acide et éliminer l'eau). Il vaut mieux utiliser un dérivé activé de l'acide : **chlorure d'éthanoyle** $\mathrm{CH_3COCl}$ (ou anhydride éthanoïque $(\mathrm{CH_3CO)_2O}$), en présence d'une base (pyridine ou triéthylamine) dans un solvant anhydre : réaction rapide et quasi totale → diester 7.

### Q17
> [!INDICATION]
> C6H8O4 = dimère de l'acide lactique C3H6O3 moins 2 H2O : réaction d'estérification intermoléculaire conduisant à un diester cyclique à 6 atomes. Lequel ?

> [!INDICATION]
> Vérifier la structure proposée avec les spectres : IR (pas de bande > 3100 cm−1 → pas de OH) ; RMN (deux massifs 3H/1H : CH3 doublet et CH quadruplet). Dénombrer ensuite les stéréoisomères (énantiomères + méso).

#### Solution
Par chauffage en présence de traces d'acide, deux molécules d'acide (S)-lactique $\mathrm{CH_3CH(OH)COOH}$ s'estérifient mutuellement en un **diester cyclique à 6 atomes**, le lactide (3,6-diméthyl-1,4-dioxane-2,5-dione, $\mathrm{C_6H_8O_4}$) :

$$\text{cycle}\quad \mathrm{-O{-}CH(CH_3){-}CO{-}O{-}CH(CH_3){-}CO{-}}$$

Vérification des données spectrales : IR — aucune bande au-delà de 3100 cm⁻¹, donc **pas de O–H libre**, cohérent avec un diester cyclique ; RMN $^1$H — deux massifs seulement : un **doublet** peu déblindé d'intensité relative 3 (les $\mathrm{CH_3}$, couplés au CH voisin, $J \approx 7$ Hz) et un **quadruplet** plus fortement déblindé d'intensité relative 1 (les $\mathrm{CH}$ de type O–CH–CO, couplés aux trois H du méthyle). Stéréoisomères de configuration : $(S,S)$ et $(R,R)$ (couple d'énantiomères) et la forme **méso** $(R,S)$ :

$$\boxed{3\ \text{stéréoisomères de configuration}}$$

> [!METHODE]
> Dénombrer les stéréoisomères d'un dimère cyclique à 2 centres identiques : (S,S)/(R,R) énantiomères + (R,S) méso = 3.

### Q18
> [!INDICATION]
> Objectif : fabriquer un diol allylique CH3–CHOH–CHOH–CH2–CH=CH2 à partir de l'acide lactique. Protéger d'abord la fonction acide (estérification par EtOH), puis faire réagir un réactif de Grignard allylique sur l'ester (1 équiv. → cétone après hydrolyse), puis réduire la cétone.

> [!INDICATION]
> Structure de l'organomagnésien et conditions de sa préparation : halogénure d'allyle + Mg dans l'éther anhydre, atmosphère inerte, pas d'eau.

#### Solution
Suite proposée : (i) **estérification** de l'acide (S)-lactique par l'éthanol (catalyse acide) → (S)-lactate d'éthyle ; (ii) **synthèse magnésienne** : bromure d'allyle et magnésium dans l'éther anhydre (milieu strictement anhydre, atmosphère inerte) :

$$\boxed{\mathrm{CH_2{=}CH{-}CH_2Br + Mg \longrightarrow CH_2{=}CH{-}CH_2{-}MgBr}}$$

(iii) addition nucléophile (1 équivalent, à froid) de cet organomagnésien sur l'ester → après hydrolyse acide, la **cétone α-hydroxylée** $\mathrm{CH_3{-}CH(OH){-}CO{-}CH_2{-}CH{=}CH_2}$ ; (iv) **réduction** de la cétone (NaBH4) → diol $\mathrm{CH_3{-}CH(OH){-}CH(OH){-}CH_2{-}CH{=}CH_2}$, stéréoisomère du composé 6. L'organomagnésien est le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2{-}MgBr}$.

> [!PIEGE]
> Un réactif de Grignard est détruit par tout proton acide (eau, alcool, acide) : montage anhydre, verrerie sèche, atmosphère inerte.

**4. Synthèse du synthon 10.** Oxydation sélective et addition asymétrique. **Rappel de cours** : le complexe $\mathrm{CrO_3}$/pyridine (Sarett/Collins) oxyde un alcool primaire en aldéhyde sans suroxydation. Un aldéhyde subit l'addition nucléophile d'un allylmétal (allylstannane ou allylGrignard) → alcool homoallylique. En présence d'un ligand chiral comme le (R)-BINOL complexant le titane, l'addition devient énantiosélective.

### Q19
> [!INDICATION]
> Quelle fonction de 4bis le réactif de CrO3/pyridine oxyde-t-il sélectivement ? (alcool primaire → aldéhyde). Quelles bandes/signaux le confirment dans les données de l'énoncé (1720 cm−1, 10 ppm) ?

#### Solution
Le complexe $\mathrm{CrO_3}$/pyridine (réactif de Sarett/Collins) oxyde sélectivement l'**alcool primaire** de 4bis en **aldéhyde** 8 (l'acétonide est conservé) :

$$\boxed{\mathrm{8 = OHC{-}CH{-}CH{-}CH{=}CH_2}\quad\text{(pont acétonide entre les deux CH centraux)}}$$

Nature de la transformation : **oxydation ménagée** d'un alcool primaire en aldéhyde (sans suroxydation en acide carboxylique). Cohérent avec les données spectrales de 8 : bande IR vers 1720 cm⁻¹ (C=O) et signal RMN vers 10 ppm d'intensité 1 (proton $\mathrm{H{-}CO}$).

### Q20
> [!INDICATION]
> Quel réactif organométallique allylique a une réactivité analogue à l'allyltributylstannane ? Son inconvénient (basicité, milieu anhydre strict) ?

> [!INDICATION]
> (R)-BINOL + Ti(O-iPr)4 : quel type de catalyseur forme ce couple, et quel effet sur la stéréochimie du produit 9 ?

#### Solution
On aurait pu utiliser le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2{-}MgBr}$, réactif de Grignard allylique de réactivité analogue (addition nucléophile de l'allyle sur l'aldéhyde → alcool homoallylique 9). Inconvénient majeur : c'est une base très forte, détruite par l'eau et les protons acides — il exige un milieu **strictement anhydre** et inerte, et peut réagir avec d'autres fonctions électrophiles de la molécule (l'acétonide étant acido-labile) : il est moins chimiosélectif que l'allylstannane, qui réagit en milieu neutre. Rôle du (R)-BINOL et de $\mathrm{Ti(O{-}iPr)_4}$ : ils forment un **catalyseur chiral** (complexe titane–BINOL) qui rend l'addition de l'allyle sur l'aldéhyde **énantiosélective** (allylation asymétrique) → alcool homoallylique 9 énantioenrichi.

**5. Synthèse de la (+)-synargentolide B.** Fermeture de cycle par métathèse. **Rappel de cours** : la **métathèse cyclisante** (RCM) de deux alcènes d'une même molécule, catalysée par un complexe de ruthénium (type Grubbs), ferme un cycle en libérant de l'éthylène $\mathrm{CH_2{=}CH_2}$ — ce dégagement gazeux déplace l'équilibre (moteur de la réaction).

### Q21
> [!INDICATION]
> Le composé 10 est un diène (dont un motif acrylate et un alcène terminal) : quelle réaction de fermeture de cycle forme la δ-lactone α,β-insaturée ? Quel sous-produit gazeux est libéré (élément « moteur ») ?

> [!INDICATION]
> Produit secondaire à cycle à 6 atomes : quelle autre paire de doubles liaisons du diène peut subir la métathèse (carbocycle cyclohexénique) ?

#### Solution
La transformation est une **métathèse cyclisante** (RCM) du diène 10, catalysée par un complexe au ruthénium (type catalyseur de Grubbs) : elle ferme le cycle α,β-insaturé de la δ-lactone de la (+)-synargentolide B. Son élément « moteur » est le **dégagement d'éthylène gazeux** ($\mathrm{CH_2{=}CH_2}$), sous-produit de la métathèse, qui déplace l'équilibre vers les produits (Le Chatelier). Le produit secondaire présentant également un cycle à 6 atomes est le **carbocycle cyclohexénique** obtenu par métathèse entre les deux doubles liaisons terminales du diène (cycle à 6 atomes de carbone au lieu de la δ-lactone). (Les schémas 4 et 5 étant des images, les structures sont décrites en formules condensées — voir la revue.)

> [!METHODE]
> « Élément moteur » d'une réaction de cyclisation = ce qui déplace l'équilibre : souvent un gaz qui s'échappe (éthylène en RCM, CO2, N2...).

**6. Autre utilisation de l'acide (S)-lactique : formation d'acide polylactique.** Polymères. **Rappel de cours** : le PLA est un polyester de l'acide lactique ; la polycondensation directe est limitée par l'eau éliminée (oligomères), tandis que la polymérisation par ouverture de cycle du lactide donne des masses molaires élevées. Un polymère présente une température de transition vitreuse $T_g$ (passage vitreux → caoutchouteux) et une température de fusion $T_f$ (solide → liquide).

### Q22
> [!INDICATION]
> Unité de répétition du PLA : écrire le motif ester –O–CH(CH3)–CO–. Pourquoi la voie lactide (ouverture de cycle) donne-t-elle de meilleures masses molaires que la polycondensation de l'acide lactique ?

> [!INDICATION]
> Placer les trois domaines (T < Tg ; Tg < T < Tf ; T > Tf) avec les états physiques correspondants (vitreux, caoutchouteux/souple, fondu).

#### Solution
Unité de répétition du PLA :

$$\boxed{\mathrm{{[}O{-}CH(CH_3){-}CO{]}}}\qquad \text{(polyester)}$$

Avantage de la voie lactide : la **polymérisation par ouverture de cycle** (ROP) du lactide conduit à un PLA de **masse molaire élevée** (la polycondensation directe de l'acide lactique est limitée par l'élimination de l'eau et ne donne que des oligomères), avec en outre un contrôle possible de la tacticité. États physiques : pour $T < T_g = 60\ °C$, solide **vitreux** (rigide et cassant) ; pour $60\ °C < T < T_f = 150\ °C$, solide **souple** (caoutchouteux au-dessus de $T_g$, éventuellement semi-cristallin) ; pour $T > 150\ °C$, **liquide fondu** (visqueux).

#### Compléments de cours — Problème 1 (chimie organique de synthèse)

**Chiralité et pool chiral.** Une molécule chirale (souvent par carbone asymétrique) dévie la lumière polarisée : pouvoir rotatoire, noté (+) dextrogyre ou (−) lévogyre. Les synthèses de produits naturels optiquement actifs partent de réactifs énantiopurs naturels (acides lactique et tartrique, sucres, mannitol) : transfert de chiralité, pas de mélange racémique (Q1–Q2).

**Ose, cyclisation, anomérie.** Aldose linéaire ⇌ hémiacétal cyclique (furanose 5, pyranose 6) par hémiacétalisation intramoléculaire ; C1 = carbone anomère ; α/β = anomères (Q4–Q5). Stéréoisomérie : descripteurs R/S (priorités CIP, règle de la projection de Fischer, Q3). Mutarotation suivie au polarimètre : $\alpha(t)$ moyenne pondérée, $x = (\alpha(t)-\alpha(0))/(\alpha(\infty)-\alpha(0))$ (Q6). Chaise la plus stable = moins de substituants axiaux (Q5).

**Protections et réactions de fonction.** Acétonide = protection de diol vicinal par la propanone (acétalisation, catalyse acide) ; Dean-Stark élimine l'eau (azéotrope eau–CH2Cl2 à 38 °C < 56 °C de la propanone : OK ; benzène 69 °C : non) (Q7–Q8). Wittig : aldéhyde + $\mathrm{Ph_3P{=}CH_2}$ → alcène ; ylure obtenu par $\mathrm{PPh_3 + CH_3Br}$ puis base forte (Q9). Tosylation : TsCl + Et3N transforme OH en OTs (bon groupe partant) (Q11–Q12) ; protocole de traitement : quench, extraction, lavages, séchage, évaporation, colonne de silice (éluant de polarité ajustée, Rf ≈ 0,2–0,3) (Q13–Q14). LiAlH4 (THF aprotique) délivre H− : SN2 sur C–OTs → désoxygénation ; NaBH4 tolère MeOH (Q15). Estérification : préférer chlorure d'acyle/anhydride + base à l'acide (Fischer, équilibrée) (Q16). Lactide = dimère cyclique de l'acide lactique, 3 stéréoisomères (Q17) ; synthèse magnésienne allylique (Q18).

**Oxydation, allylation asymétrique, RCM.** CrO3/pyridine : alcool I → aldéhyde (Q19). Allylation d'un aldéhyde : allylstannane (milieu neutre) ou allylGrignard (anhydre strict) ; (R)-BINOL/Ti(O-iPr)4 = catalyseur chiral → énantiosélectivité (Q20). RCM (Grubbs) : fermeture de cycle + libération d'éthylène (moteur) (Q21). PLA : unité –O–CH(CH3)–CO–, voie lactide = hautes masses molaires ; Tg = 60 °C, Tf = 150 °C (Q22).

## Problème 2 — Le tétrahydruroborate de sodium NaBH4

**1. Présentation du bore et de NaBH4.** Structure électronique et liaison. **Rappel de cours** : configuration électronique ($Z = 5$) ; OA de valence = 2s, 2p (n = 2, ℓ = 0 et 1). VSEPR : $\mathrm{AX_4}$ → tétraèdre. La polarité d'une liaison se lit sur les électronégativités de Pauling : ici $\chi(\mathrm{H}) > \chi(\mathrm{B})$ → $\mathrm{H^{\delta-}}$.

### Q23
> [!INDICATION]
> Z du bore = 5 : écrire la configuration électronique et entourer les OA de valence ; donner n et ℓ de chacune.

#### Solution
Configuration électronique du bore ($Z = 5$) dans l'état fondamental :

$$\boxed{\mathrm{B :\ 1s^2\,2s^2\,2p^1}}$$

OA de valence : $2s$ ($n = 2$, $\ell = 0$) et $2p$ ($n = 2$, $\ell = 1$).

### Q24
> [!INDICATION]
> Lewis de BH4− : 4 liaisons B–H, 8 électrons, charge formelle sur B. Géométrie VSEPR de AX4 ?

> [!INDICATION]
> Pourquoi « hydrure » : comparer χ(H) et χ(B) → polarité de la liaison B–H → libération de H−.

#### Solution
Schéma de Lewis de $\mathrm{BH_4^-}$ : atome de bore central entouré de quatre doublets liants B–H (8 électrons autour de B), la charge formelle $-1$ étant portée par B (3 électrons de valence − 4 liaisons). VSEPR : type $\mathrm{AX_4}$ → géométrie **tétraédrique**, angles H–B–H ≈ 109,5°. Dénomination « hydrure » : les liaisons B–H sont polarisées $\mathrm{B^{\delta+}{-}H^{\delta-}}$ car $\chi(\mathrm{H}) = 2{,}20 > \chi(\mathrm{B}) = 2{,}04$ ; l'hydrogène porte une charge partielle négative et l'ion peut libérer des ions **hydrure $\mathrm{H^-}$** vers un substrat électrophile : NaBH4 est un réducteur « source d'hydrure ».

**2. Synthèses et structure de NaBH4 solide.** Thermochimie et cristallographie. **Rappel de cours** : variance d'un système réactif $v = C + 2 - \varphi$ avec $C = N - r$ (N espèces, r réactions indépendantes) et $\varphi$ phases (chaque solide pur = une phase). $\Delta_r G^\circ = -nFE^\circ_{\mathrm{cell}}$ ; $\log K = nE^\circ_{\mathrm{cell}}/0{,}06$ à 298 K. Le Chatelier : température (signe de $\Delta_r H^\circ$ et $\Delta_r S^\circ$) ou excès/élimination d'un constituant. Structure NaCl : anions en cubique faces centrées, cations dans tous les sites octaédriques (centre + milieux d'arêtes) ; contacts le long de l'arête (a/2), non-contact anion–anion selon la diagonale de face (a/√2).

### Q25
> [!INDICATION]
> Équilibrer B(OCH3)3 + NaH → NaBH4 + CH3ONa (compter H, O, Na, B). Quels inconvénients industriels de NaH (coût, danger, 4 équivalents, haute température) ? Comparer avec la réaction (1) (exothermique, CH3ONa, B2H6 toxique).

#### Solution
Équation de la transformation du triméthoxyborane par l'hydrure de sodium :

$$\boxed{\mathrm{B(OCH_3)_3(s) + 4\,NaH(s) \longrightarrow NaBH_4(s) + 3\,CH_3ONa(s)}}$$

Inconvénients industriels : NaH est un réactif **cher et dangereux** (pyrophorique, réagit violemment avec l'eau et l'humidité, risque d'emballement), il en faut **4 équivalents** par mole de borate, et la réaction exige une **haute température** (coût énergétique, sécurité). La réaction (1), $\mathrm{2\,B_2H_6(g) + 3\,CH_3ONa(s) \to 3\,NaBH_4(s) + B(OCH_3)_3(s)}$, est au contraire **exothermique** et part du méthanolate de sodium, solide bien moins réactif que NaH ; en contrepartie elle met en jeu le diborane $\mathrm{B_2H_6}$, gaz toxique. Bilan : la voie (1) est industriellement intéressante et le $\mathrm{B(OCH_3)_3}$ formé peut être recyclé dans la première voie.

### Q26
> [!INDICATION]
> Variance : combien d'espèces, de réactions indépendantes, de phases (1 gaz + 3 solides purs) ? Appliquer v = C + 2 − φ.

> [!INDICATION]
> Conclure : que reste-t-il comme degré de liberté ? (à T fixée, p(B2H6) imposée, car les solides purs ont une activité 1)

#### Solution
Le système comporte 4 espèces ($\mathrm{B_2H_6}$, $\mathrm{CH_3ONa}$, $\mathrm{NaBH_4}$, $\mathrm{B(OCH_3)_3}$) et 1 réaction indépendante, donc $C = 4 - 1 = 3$ constituants indépendants. Phases : 1 phase gazeuse et 3 phases solides pures, soit $\varphi = 4$. Variance :

$$\boxed{v = C + 2 - \varphi = 3 + 2 - 4 = 1}$$

**Conclusion** : le système à l'équilibre est **monovariant** — à température fixée, la pression de $\mathrm{B_2H_6}$ à l'équilibre est imposée (les solides purs ayant une activité égale à 1, $K^\circ(T) = 1\,p(\mathrm{B_2H_6})^{-2}$).

> [!PIEGE]
> Chaque solide **pur** compte pour une phase : ne pas regrouper les trois solides en une seule phase.

### Q27
> [!INDICATION]
> Signe de ΔrS° : comparer gaz consommé (2 mol) et solides formés → le désordre diminue. Conséquence sur K(T) avec ΔrH° < 0 ?

> [!INDICATION]
> Deux leviers : abaisser T (K diminue quand T augmente ici) et déplacer l'équilibre (excès d'un réactif, élimination d'un produit).

#### Solution
Bilan de la réaction (1) : 2 mol de gaz disparaissent et 4 mol de solides apparaissent → le désordre diminue :

$$\boxed{\Delta_r S^\circ < 0}$$

Deux moyens d'optimiser le rendement : (i) la réaction étant **exothermique** ($\Delta_r H^\circ < 0$) avec $\Delta_r S^\circ < 0$, la constante $K^\circ$ diminue lorsque $T$ augmente → **abaisser la température** favorise les produits ; (ii) **déplacer l'équilibre** par un excès de l'un des réactifs (par exemple $\mathrm{B_2H_6}$ en excès) ou par élimination d'un produit au fur et à mesure (Le Chatelier).

### Q28
> [!INDICATION]
> Réseau CFC : quelles positions occupent les anions (sommets + centres de faces) ? Distance entre deux anions voisins (sommet–face) = a/√2.

> [!INDICATION]
> Non-contact : a/√2 ≥ 2r(BH4−) → condition sur r(BH4−) avec a = 0,610 nm.

#### Solution
Dans la maille cubique conventionnelle, les centres des anions $\mathrm{BH_4^-}$ occupent les nœuds et les centres des faces (réseau cubique faces centrées), soit 4 anions par maille, aux positions (en unités de $a$) : $(0,0,0)$, $\left(\tfrac12,\tfrac12,0\right)$, $\left(\tfrac12,0,\tfrac12\right)$, $\left(0,\tfrac12,\tfrac12\right)$. Les anions les plus proches sont un sommet et un centre de face voisin, à la distance $a/\sqrt{2}$. La relation de non-contact s'écrit :

$$\frac{a}{\sqrt{2}} \geq 2\,r(\mathrm{BH_4^-})$$

$$\boxed{r(\mathrm{BH_4^-}) \leq \frac{a}{2\sqrt{2}} = \frac{0{,}610\ \mathrm{nm}}{2\sqrt{2}} \approx 0{,}216\ \mathrm{nm}}$$

### Q29
> [!INDICATION]
> Sites octaédriques d'un CFC : lesquels (centre de maille + milieux des arêtes) ? Le contact Na+–BH4− a lieu le long de quelle direction (arête, distance a/2) ?

> [!INDICATION]
> a/2 = r(Na+) + r(BH4−) avec r(Na+) = 0,1 nm → valeur de r(BH4−). Conclure en comparant à la condition de non-contact de Q28.

#### Solution
Les sites interstitiels octaédriques sont le **centre de la maille** $\left(\tfrac12,\tfrac12,\tfrac12\right)$ et les **milieux des 12 arêtes**, par exemple $\left(\tfrac12,0,0\right)$, $\left(0,\tfrac12,0\right)$, $\left(0,0,\tfrac12\right)$ : 4 sites, tous occupés par $\mathrm{Na^+}$. Le contact cation–anion a lieu le long d'une arête (distance $a/2$ entre le milieu d'une arête et un sommet) :

$$\frac{a}{2} = r(\mathrm{Na^+}) + r(\mathrm{BH_4^-})$$

$$r(\mathrm{BH_4^-}) = \frac{0{,}610}{2} - 0{,}10 = 0{,}305 - 0{,}10$$

$$\boxed{r(\mathrm{BH_4^-}) = 0{,}205\ \mathrm{nm}}$$

**Conclusion** : $0{,}205\ \mathrm{nm} \leq 0{,}216\ \mathrm{nm}$ → les anions ne se touchent pas ; c'est bien le contact $\mathrm{Na^+}$–$\mathrm{BH_4^-}$ qui est réalisé, ce qui valide la description de type NaCl.

### Q30
> [!INDICATION]
> Estimer r(BH4−) à partir des données : longueur B–H = r_cov(B) + r_cov(H) = 0,120 nm ; ajouter r(H) covalent (0,040) ou r(H−) ionique (0,160 nm).

> [!INDICATION]
> Comparer la valeur expérimentale (0,205 nm) aux deux estimations : que dit la position intermédiaire sur la nature de la liaison B–H (covalente polarisée, caractère hydrure) ?

#### Solution
D'après les rayons covalents, la longueur de la liaison B–H vaut $r_{\mathrm{cov}}(\mathrm{B}) + r_{\mathrm{cov}}(\mathrm{H}) = 0{,}080 + 0{,}040 = 0{,}120\ \mathrm{nm}$. Rayon de l'anion estimé à partir des données : si l'hydrogène était purement covalent, $r(\mathrm{BH_4^-}) \approx 0{,}120 + 0{,}040 = 0{,}160\ \mathrm{nm}$ ; s'il était l'ion hydrure $\mathrm{H^-}$, $r(\mathrm{BH_4^-}) \approx 0{,}120 + 0{,}160 = 0{,}280\ \mathrm{nm}$. La valeur expérimentale est intermédiaire :

$$\boxed{0{,}160\ \mathrm{nm} < 0{,}205\ \mathrm{nm} < 0{,}280\ \mathrm{nm}}$$

**Conclusion** : la liaison B–H est une liaison **covalente polarisée** $\mathrm{B^{\delta+}{-}H^{\delta-}}$ à caractère hydrure partiel (cohérent avec $\chi(\mathrm{H}) > \chi(\mathrm{B})$), et non une liaison ionique — ce qui fonde la dénomination « hydrure » de $\mathrm{BH_4^-}$.

**3. Capacité de stockage du dihydrogène par NaBH4 ; influence de l'hydrolyse.** Thermochimie des solutions et diagramme E–pH. **Rappel de cours** : capacité de stockage massique en H2 = $m(\mathrm{H_2}$ libérable$)/m(\text{système})$. Sur un diagramme E–pH, une espèce est instable dans l'eau si son domaine est situé hors (en dessous) du domaine de stabilité de l'eau : elle réagit avec l'eau. Relation de Nernst : $E = E^\circ - (0{,}06/n)\log Q$ ; $E(\mathrm{H^+/H_2}) = -0{,}06\,\mathrm{pH}$.

### Q31
> [!INDICATION]
> Sur le diagramme E–pH, où se trouve le domaine de BH4− par rapport à la droite pointillée (domaine de stabilité de l'eau) ? Conséquence : E du couple bore < E de l'eau à tout pH → réaction avec l'eau favorisée.

#### Solution
Sur le diagramme E–pH du bore (annexe), le domaine de prédominance de $\mathrm{BH_4^-}$ est situé **entièrement en dessous de la droite en pointillés** qui délimite le domaine de stabilité thermodynamique de l'eau (couple $\mathrm{H^+/H_2}$), et ce pour tout pH. Autrement dit, à tout pH :

$$E(\mathrm{BO_2^-/BH_4^-}) < E(\mathrm{H_2O/H_2}) = -0{,}06\,\mathrm{pH}\ \mathrm{V}$$

(par exemple $E^\circ(\mathrm{BO_2^-/BH_4^-}) = -0{,}41\ \mathrm{V} < 0$ à pH 0, et à pH 14 le couple bore vaut environ $-1{,}25\ \mathrm{V}$ contre $-0{,}84\ \mathrm{V}$ pour $\mathrm{H_2O/H_2}$). La réaction de $\mathrm{BH_4^-}$ avec l'eau, qui produit $\mathrm{H_2}$, a donc une f.é.m. positive à tout pH : **l'anion $\mathrm{BH_4^-}$ est thermodynamiquement instable dans l'eau, quel que soit le pH** (il est oxydé en $\mathrm{H_3BO_3}$ ou $\mathrm{BO_2^-}$ avec dégagement de dihydrogène).

### Q32
> [!INDICATION]
> À pH 14, espèce du bore = BO2− (pKa = 9,2 < 14) : écrire l'hydrolyse BH4− + 2 H2O → BO2− + 4 H2 (équilibrer H, O, charges). Calculer K avec les couples (8 électrons, E_cell = E(H2O/H2) − E(BO2−/BH4−) à pH 14).

> [!INDICATION]
> Capacité de la solution (S) : n(NaBH4) = 36/38 mol ; H2 formé (4 par BH4−) ; masse du système = 36 g + 100 g (densité 1) ; capacité = m(H2)/m(système).

#### Solution
À pH 14, l'espèce du bore en solution est $\mathrm{BO_2^-}$ ; l'hydrolyse s'écrit :

$$\boxed{\mathrm{BH_4^- + 2\,H_2O \longrightarrow BO_2^- + 4\,H_2}}$$

Constante d'équilibre à 298 K : la réaction met en jeu $n = 8$ électrons, entre le couple $\mathrm{BO_2^-/BH_4^-}$ ($E^\circ = -0{,}41\ \mathrm{V}$, soit, à pH 14, $E = -0{,}41 - 0{,}06 \times 14 = -1{,}25\ \mathrm{V}$) et le couple $\mathrm{H_2O/H_2}$ ($E = -0{,}06 \times 14 = -0{,}84\ \mathrm{V}$ à pH 14). La f.é.m. de la pile ainsi constituée vaut :

$$E_{\mathrm{cell}} = E(\mathrm{H_2O/H_2}) - E(\mathrm{BO_2^-/BH_4^-}) = -0{,}84 - (-1{,}25) = +0{,}41\ \mathrm{V}$$

$$\log K = \frac{n\,E_{\mathrm{cell}}}{0{,}06} = \frac{8 \times 0{,}41}{0{,}06} \approx 54{,}7$$

$$\boxed{K \approx 10^{55}}$$

La réaction est **totale**. Capacité de stockage de la solution (S) : $M(\mathrm{NaBH_4}) = 23 + 11 + 4 = 38\ \mathrm{g\cdot mol^{-1}}$, donc $n(\mathrm{NaBH_4}) = 36/38 = 0{,}947\ \mathrm{mol}$ ; réaction totale → $n(\mathrm{H_2}) = 4 \times 0{,}947 = 3{,}79\ \mathrm{mol}$, soit $m(\mathrm{H_2}) = 2 \times 3{,}79 = 7{,}58\ \mathrm{g}$. Masse du système : 36 g de NaBH4 + 100 g de solution (densité 1), soit 136 g.

$$\boxed{\text{capacité massique} = \frac{7{,}58}{136} \approx 5{,}6\ \%}$$

(« quelques pourcents », cohérent avec l'énoncé).

> [!PIEGE]
> À pH 14, ne pas écrire H3BO3 : avec pKa(H3BO3/BO2−) = 9,2, c'est BO2− qui prédomine ; et l'équation équilibrée est bien BH4− + 2 H2O → BO2− + 4 H2.

### Q33
> [!INDICATION]
> Sans borate hydraté : équilibrer NaBH4(s) + ? H2O → NaBO2(s) + 4 H2. Capacité = m(H2)/(m(NaBH4) + m(eau stœchiométrique)).

#### Solution
Réaction supposée totale :

$$\boxed{\mathrm{NaBH_4(s) + 2\,H_2O(l) \longrightarrow NaBO_2(s) + 4\,H_2(g)}}$$

En proportions stœchiométriques, 1 mol de $\mathrm{NaBH_4}$ (38 g) réagit avec 2 mol d'eau (36 g) et libère 4 mol de $\mathrm{H_2}$ (8 g) :

$$\boxed{\text{capacité} = \frac{8}{38 + 36} = \frac{8}{74} \approx 10{,}8\ \%}$$

(« une dizaine de pourcents », cohérent avec l'énoncé).

### Q34
> [!INDICATION]
> Si NaBO2·xH2O se forme, l'équation devient NaBH4 + (2+x) H2O → NaBO2·xH2O + 4 H2 : comparer masse de H2 libérée (inchangée) et masse du système (augmentée de x M(H2O)). Que devient le rapport m(H2)/m(système) ?

#### Solution
Si le borate formé est hydraté, $\mathrm{NaBO_2 \cdot xH_2O}$, l'équation devient $\mathrm{NaBH_4 + (2+x)\,H_2O \to NaBO_2\cdot xH_2O + 4\,H_2}$ : une partie de l'eau est **piégée dans le solide** formé. La masse de $\mathrm{H_2}$ libérée est inchangée (4 mol par mole de $\mathrm{NaBH_4}$), mais la masse totale du système de stockage augmente de $x\,M(\mathrm{H_2O})$. La capacité massique étant le rapport $m(\mathrm{H_2})/m(\text{système})$, elle **diminue nécessairement** quand $x$ augmente (exemple chiffré de l'énoncé : $x = 4$ → $8/(38+108) \approx 5{,}5\ \%$).

**4. Étude cinétique de l'hydrolyse de NaBH4.** Cinétique formelle et AEQS. **Rappel de cours** : loi de vitesse $v = k\prod [\text{réactifs}]^{\alpha_i}$ ; ordre partiel $\alpha$ en $\mathrm{H_3O^+}$ = −pente de $\log k_{\mathrm{obs}}$ en fonction du pH (car $k \propto [\mathrm{H_3O^+}]^\alpha = 10^{-\alpha\,\mathrm{pH}}$). Loi intégrée du premier ordre : $[A](t) = [A]_0 e^{-kt}$ ; $t_{1/2} = \ln 2/k$. AEQS : espèces intermédiaires très réactives → dérivées nulles.

### Q35
> [!INDICATION]
> Si kobs ∝ [H3O+]^α, alors log kobs = const − α pH : lire les pentes des deux domaines linéaires de la figure 4. Quels ordres obtient-on (pente −1 puis 0) ?

#### Solution
Si $k_{\mathrm{obs}} \propto [\mathrm{H_3O^+}]^\alpha$, alors $\log k_{\mathrm{obs}} = \mathrm{const} - \alpha\,\mathrm{pH}$ : l'ordre partiel $\alpha$ est l'opposé de la pente de la courbe $\log k_{\mathrm{obs}} = f(\mathrm{pH})$ (figure 4). Lecture de la figure 4 : deux domaines linéaires — à pH acide (avant la zone de transition, vers pH 9–10), pente ≈ −1 → **ordre 1** par rapport à $\mathrm{H_3O^+}$ ; à pH basique, plateau (pente 0) → **ordre 0** (la vitesse ne dépend plus de $[\mathrm{H_3O^+}]$ : attaque directe de l'eau). (La valeur exacte du pH de transition se lit sur la figure 4, image non OCRisée — voir la revue.)

### Q36
> [!INDICATION]
> Loi de pseudo-premier ordre en BH4− : intégrer d[BH4−]/dt = −kobs[BH4−]. Exprimer t1/2. Lire kobs à pH 7 et pH 14 sur la figure 4.

> [!INDICATION]
> Comparer les deux kobs (domaine acide vs plateau) : que dire des deux temps de demi-réaction ? Pourquoi la solution (S) est-elle « stabilisée » par NaOH ?

#### Solution
Loi de pseudo-premier ordre : $\dfrac{d[\mathrm{BH_4^-}]}{dt} = -k_{\mathrm{obs}}[\mathrm{BH_4^-}]$, d'où :

$$\boxed{[\mathrm{BH_4^-}](t) = [\mathrm{BH_4^-}]_0\, e^{-k_{\mathrm{obs}} t}}$$

$$\boxed{t_{1/2} = \frac{\ln 2}{k_{\mathrm{obs}}}}$$

Les valeurs de $k_{\mathrm{obs}}$ à pH 7 et à pH 14 se lisent sur la figure 4 ; la courbe montre $k_{\mathrm{obs}}$ très supérieure à pH 7 (domaine acide, ordre 1 en $\mathrm{H_3O^+}$) qu'à pH 14 (plateau), donc :

$$\boxed{t_{1/2}(\mathrm{pH\ 7}) \ll t_{1/2}(\mathrm{pH\ 14})}$$

**Conclusion** : l'hydrolyse est rapide en milieu neutre (NaBH4 y est détruit) et très lente en milieu fortement basique — c'est pourquoi la solution « stabilisée » (S) est rendue alcaline par NaOH (pH 14) : NaBH4 s'y conserve. (Valeurs numériques de $k_{\mathrm{obs}}$ à lire sur la figure 4 — voir la revue.)

### Q37
> [!INDICATION]
> AEQS sur BH5 et BH3 : écrire d[BH5]/dt = 0 et d[BH3]/dt = 0 (les constantes k−1 et k3 incluent l'eau). Exprimer [BH5] puis [BH3].

> [!INDICATION]
> v = d[H3BO3]/dt = k3[BH3][H2O]3 : simplifier et faire apparaître kobs[BH4−]. Commenter : ordre en BH4−, dépendance en [H3O+], et limite à haut pH (plateau de la figure 4 = attaque directe de l'eau).

#### Solution
AEQS appliquée à $\mathrm{BH_5}$ et $\mathrm{BH_3}$ :

$$\frac{d[\mathrm{BH_5}]}{dt} = k_1[\mathrm{H_3O^+}][\mathrm{BH_4^-}] - k_{-1}[\mathrm{BH_5}][\mathrm{H_2O}] - k_2[\mathrm{BH_5}] = 0$$

$$[\mathrm{BH_5}] = \frac{k_1[\mathrm{H_3O^+}][\mathrm{BH_4^-}]}{k_{-1}[\mathrm{H_2O}] + k_2}$$

$$\frac{d[\mathrm{BH_3}]}{dt} = k_2[\mathrm{BH_5}] - k_3[\mathrm{BH_3}][\mathrm{H_2O}]^3 = 0$$

$$[\mathrm{BH_3}] = \frac{k_2[\mathrm{BH_5}]}{k_3[\mathrm{H_2O}]^3}$$

La vitesse d'apparition de $\mathrm{H_3BO_3}$ vaut $v = k_3[\mathrm{BH_3}][\mathrm{H_2O}]^3 = k_2[\mathrm{BH_5}]$, d'où :

$$\boxed{v = k_{\mathrm{obs}}[\mathrm{BH_4^-}]\quad\text{avec}\quad k_{\mathrm{obs}} = \frac{k_1 k_2\,[\mathrm{H_3O^+}]}{k_{-1}[\mathrm{H_2O}] + k_2}}$$

**Commentaire** : loi de pseudo-premier ordre en $\mathrm{BH_4^-}$, conforme à l'énoncé ; de plus $k_{\mathrm{obs}} \propto [\mathrm{H_3O^+}]$, soit un ordre 1 en $\mathrm{H_3O^+}$, ce qui explique la pente −1 du domaine acide de la figure 4 (Q35). À pH très élevé, $[\mathrm{H_3O^+}] \to 0$ mais $k_{\mathrm{obs}}$ tend expérimentalement vers une limite non nulle (plateau) : un second chemin, l'attaque directe de l'eau sur $\mathrm{BH_4^-}$ (non décrit par ce mécanisme à trois étapes), domine alors.

> [!METHODE]
> AEQS : écrire la dérivée de chaque intermédiaire = 0, éliminer les intermédiaires, faire apparaître v = kobs[réactif]. Le commentaire doit toujours rapprocher le résultat du mécanisme des observations expérimentales (ici la figure 4).

**5. Structure de BH5.** Méthode des fragments. **Rappel de cours** : deux OA forment deux OM (liante + anti-liante) ; un fragment H4 plan (carré) fournit 4 OM classées par le nombre de nœuds (1 niveau simple bas, 1 niveau double dégénéré, 1 niveau simple haut). Les OA du bore (2s, 2p) n'interagissent qu'avec les OM de même symétrie ; une OM sans partenaire reste non liante. La géométrie réelle se prévoit en comparant l'énergie des OM occupées (8 électrons de valence ici).

### Q38
> [!INDICATION]
> Deux OA 1s de H2 → deux OM : nommer σ et σ*, lequel est liant (sans nœud) / anti-liant (avec nœud) ? Ordonner leurs énergies par rapport à E(1s).

#### Solution
Les deux OA $1s$ de $\mathrm{H_2}$ se combinent en deux OM : une OM **σ liante** (même signe des coefficients, sans nœud entre les noyaux) d'énergie inférieure à celle des OA $1s$, et une OM **σ\* anti-liante** (coefficients de signes opposés, un plan nodal entre les noyaux) d'énergie supérieure :

$$E(\sigma) < E(1s) < E(\sigma^*)$$

Caractère : σ **liant**, σ\* **anti-liant**.

### Q39
> [!INDICATION]
> 4 OA 1s du fragment H4 → 4 OM. Classer ψ1 à ψ4 par nombre de plans nodaux (0, 1, 1, 2). Lesquels sont dégénérés ?

> [!INDICATION]
> Attribuer les énergies données (−16,6 ; −13,6 ×2 ; −9,6 eV) : plus il y a de nœuds, plus l'énergie est haute.

#### Solution
Le fragment $\mathrm{H_4}$ (4 atomes H aux sommets d'un carré) fournit 4 OM à partir des 4 OA $1s$, classées par le nombre de plans nodaux : $\psi_1$ (aucun nœud, coefficients tous de même signe) → niveau le plus bas ; $\psi_2$ et $\psi_3$ (un plan nodal) → niveau **doublement dégénéré** ; $\psi_4$ (signes alternés, deux plans nodaux) → niveau le plus haut. Attribution :

$$\psi_1 \to -16{,}6\ \mathrm{eV}$$

$$\psi_2,\ \psi_3 \to -13{,}6\ \mathrm{eV}\quad\text{(niveau dégénéré)}$$

$$\psi_4 \to -9{,}6\ \mathrm{eV}$$

Le diagramme du fragment $\mathrm{H_4}$ comporte bien **3 niveaux d'énergie, dont un dégénéré**.

### Q40
> [!INDICATION]
> Quelles OA du bore (2s, 2px, 2py, 2pz ; énergies −14,7 et −5,7 eV) ont la même symétrie que ψ1, ψ2/ψ3, ψ4 ? (2s avec ψ1 ; 2px, 2py avec ψ2, ψ3 ; 2pz et ψ4 sans partenaire.)

> [!INDICATION]
> Diagramme : OM liantes (2s+ψ1 ; 2p+ψ2,ψ3), OM non liante ψ4 à −9,6 eV. Les 8 électrons de valence occupent les 4 OM les plus basses : lesquelles, et quelle est la HO ?

#### Solution
Interactions possibles (par symétrie) : l'OA $2s$ du bore ($a_{1g}$) interagit avec $\psi_1$ ; les OA $2p_x$ et $2p_y$ ($e_u$) interagissent avec $\psi_2$ et $\psi_3$ ; $2p_z$ ($a_{2u}$) et $\psi_4$ n'ont pas de partenaire de même symétrie. Les 4 OM de plus basse énergie de $\mathrm{BH_4^-}$ plan-carré (les 8 électrons de valence les occupent toutes) sont donc : $a_{1g}$ (2s + $\psi_1$, **liante**, la plus basse) ; $e_u$ (2p$_x$, 2p$_y$ + $\psi_2$, $\psi_3$, **liante**, doublement dégénérée) ; et $\psi_4$, **non liante**, à $-9{,}6\ \mathrm{eV}$ (c'est la HO). Les OM anti-liantes ($e_u^*$, $a_{1g}^*$) sont au-dessus et vides ; $2p_z$ reste vide.

### Q41
> [!INDICATION]
> Dans la géométrie réelle (tétraédrique), le tableau de coefficients donne quelles OM (1a1, 1t2x/y/z) ? La HO y est de quelle dégénérescence ? Et dans l'autre diagramme (plan-carré, Q40) ?

> [!INDICATION]
> Accord VSEPR/OM : comparer l'énergie des OM occupées dans les deux géométries — toutes liantes en tétraédrique, HO non liante en plan-carré. Laquelle gagne ?

#### Solution
Le tableau de coefficients fourni pour la géométrie « réelle » de $\mathrm{BH_4^-}$ comporte les OM $1a_1$ et $1t_{2x}$, $1t_{2y}$, $1t_{2z}$ : sa HO est **triplement dégénérée** ($t_2$) → ce diagramme est celui de la géométrie **tétraédrique** (diagramme 2 de la figure 5). L'autre diagramme (niveau $a_{1g}$ simple, niveau $e_u$ doublement dégénéré, HO $\psi_4$ simple et non liante) est celui de la géométrie **plan-carré** étudiée en Q40 (diagramme 1). Attribution selon la dégénérescence de la HO, la figure 5 étant une image (voir la revue). **Accord VSEPR/OM : oui.** VSEPR (Q24) prévoit le tétraèdre, et le modèle OM aussi : en géométrie tétraédrique, les 4 OM occupées ($a_1 + t_2$) sont toutes **liantes** (énergie électronique abaissée), tandis qu'en plan-carré la HO est **non liante** ($\psi_4$) : la géométrie tétraédrique est énergétiquement favorisée.

### Q42
> [!INDICATION]
> BH5 = protonation de BH4− : le proton (1s vide) attaque quelle OM de BH4− (la HO, t2) ? Quelle liaison se forme (3 centres, 2 électrons) ?

> [!INDICATION]
> Structure de BH5 : complexe σ BH3(η²-H2) avec H2 « de flanc » (side-on), pas un édifice pentacoordonné classique.

#### Solution
$\mathrm{BH_5}$ résulte de la protonation de $\mathrm{BH_4^-}$ : le proton (OA $1s$ vide) interagit avec la **HO** de $\mathrm{BH_4^-}$ ($t_2$, tétraédrique). Il se forme une liaison **à 3 centres et 2 électrons** B–H–H : $\mathrm{BH_5}$ n'est pas un édifice pentacoordonné classique, mais un **complexe σ de type $\mathrm{BH_3(\eta^2{-}H_2)}$**, le dihydrogène étant lié « de flanc » (side-on) au fragment $\mathrm{BH_3}$ — structure dérivée de la bipyramide trigonale, avec une arête H–H pontante.

**6. Pouvoir énergétique du dihydrogène.** Électrochimie et combustion. **Rappel de cours** : électrolyse = réaction forcée par un générateur (oxydation à l'anode +, réduction à la cathode −) ; il faut un électrolyte conducteur dont les ions ne soient pas électrolysés à la place de l'eau (comparer E + surtensions). Énergie massique de combustion = $|\Delta_r H^\circ|/M$. Équivalence énergétique entre carburants : comparer les énergies massiques.

### Q43
> [!INDICATION]
> Principe : forcer une réaction non spontanée avec un générateur de courant continu. Quelles électrodes (anode +, cathode −) ? Sens de circulation des électrons (fil) et des ions (solution) ?

#### Solution
Principe de l'électrolyse : à l'aide d'un générateur de courant continu, on force une réaction d'oxydoréduction **non spontanée** — oxydation à l'**anode** (reliée à la borne +), réduction à la **cathode** (borne −). Schéma du dispositif (décrit en texte) : un bécher contient l'électrolyte ; deux électrodes de platine y plongent, reliées aux bornes d'un générateur (en série avec un ampèremètre) ; dans la solution, les **cations migrent vers la cathode** et les **anions vers l'anode** ; dans le circuit extérieur, les **électrons circulent de l'anode vers la cathode**.

```text
générateur courant continu
   borne + ──► ANODE (Pt)  : oxydation
   borne − ──► CATHODE (Pt) : réduction
   dans la solution : cations → cathode ; anions → anode
   dans les fils     : électrons → de l'anode vers la cathode
```

### Q44
> [!INDICATION]
> Il faut un électrolyte conducteur : éliminer l'eau désionisée (isolante). Parmi H2SO4 et HCl, comparer à l'anode les potentiels avec surtensions : O2/H2O (1,23 + 0,3 V) vs Cl2/Cl− (1,36 + 0,1 V) vs S2O8^2−/SO4^2− (1,96 + 0,1 V).

> [!INDICATION]
> À la cathode, H+ → H2 partout (E = −0,1 V avec surtension). Conclusion : quel électrolyte ne produit que H2 et O2 ?

#### Solution
Il faut un électrolyte **conducteur** dont les ions ne soient ni oxydés ni réduits à la place de l'eau (activités = 1, surtensions sur Pt prises en compte) : (i) **solution d'acide sulfurique** : conductrice ($\mathrm{H^+}$, $\mathrm{SO_4^{2-}}$) ; à la cathode $\mathrm{H^+ \to H_2}$ ($E = 0 - 0{,}1 = -0{,}1\ \mathrm{V}$) ; à l'anode, l'oxydation de l'eau ($1{,}23 + 0{,}3 = 1{,}53\ \mathrm{V}$) est plus facile que celle des sulfates ($1{,}96 + 0{,}1 = 2{,}06\ \mathrm{V}$) → **électrolyse de l'eau** ✓ ; (ii) **acide chlorhydrique** : à l'anode, $\mathrm{2\,Cl^- \to Cl_2}$ ($1{,}36 + 0{,}1 = 1{,}46\ \mathrm{V}$) est plus facile que l'oxydation de l'eau ($1{,}53\ \mathrm{V}$) → dégagement de **dichlore** toxique ✗ ; (iii) **eau désionisée** : quasi isolante → courant négligeable ✗. **Conclusion** : seule la solution aqueuse d'acide sulfurique convient.

> [!PIEGE]
> Avec HCl, c'est la **surtension** qui change la conclusion : thermodynamiquement O2 semble d'abord (1,23 < 1,36), mais avec les surtensions ηa, Cl2 part à 1,46 V < 1,53 V.

### Q45
> [!INDICATION]
> Écrire les demi-équations dans H2SO4 (espèces majoritaires H+, SO4^2−, H2O) : cathode (réduction de H+) et anode (oxydation de H2O). Bilan ?

#### Solution
En milieu sulfurique, avec les seules espèces majoritaires ($\mathrm{H^+}$, $\mathrm{SO_4^{2-}}$, $\mathrm{H_2O}$) : cathode (réduction) :

$$\mathrm{2\,H^+ + 2\,e^- \longrightarrow H_2(g)}$$

anode (oxydation) :

$$\mathrm{2\,H_2O(l) \longrightarrow O_2(g) + 4\,H^+ + 4\,e^-}$$

bilan :

$$\boxed{\mathrm{2\,H_2O(l) \longrightarrow 2\,H_2(g) + O_2(g)}}$$

### Q46
> [!INDICATION]
> Combustion : H2 + ½ O2 → H2O(l) ; ΔrH° = ΔfH°(H2O(l)) = −240 kJ/mol. Énergie massique = |ΔrH°|/M(H2) avec M = 2 g/mol.

#### Solution
Combustion du dihydrogène : $\mathrm{H_2(g) + \tfrac12\,O_2(g) \to H_2O(l)}$, d'où :

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{H_2O(l)}) - \Delta_f H^\circ(\mathrm{H_2}) - \tfrac12\,\Delta_f H^\circ(\mathrm{O_2}) = -240\ \mathrm{kJ\cdot mol^{-1}}$$

Énergie massique (masse molaire de $\mathrm{H_2}$ : 2 g/mol) :

$$\boxed{E_m = \frac{240\ \mathrm{kJ}}{2\ \mathrm{g}} = 120\ \mathrm{kJ\cdot g^{-1}} = 120\ \mathrm{MJ\cdot kg^{-1}}}$$

Cohérent avec l'énoncé (« supérieure à 100 MJ·kg⁻¹ »).

### Q47
> [!INDICATION]
> Écrire la combustion de C8H18(l) (25/2 O2 → 8 CO2 + 9 H2O), calculer ΔrH° avec les ΔfH° (−230, −240, −390 kJ/mol), puis l'énergie massique (M = 114 g/mol). Comparer 2,8 kg d'octane à 1 kg de H2 (120 MJ/kg).

> [!INDICATION]
> Volume d'essence : V = m/ρ avec ρ = 720 kg/m³. Conclusion en litres.

#### Solution
Combustion de l'octane liquide : $\mathrm{C_8H_{18}(l) + \tfrac{25}{2}\,O_2(g) \to 8\,CO_2(g) + 9\,H_2O(l)}$, d'où :

$$\Delta_r H^\circ = 8(-390) + 9(-240) - (-230) = -5050\ \mathrm{kJ\cdot mol^{-1}}$$

Masse molaire $M(\mathrm{C_8H_{18}}) = 8 \times 12 + 18 = 114\ \mathrm{g\cdot mol^{-1}}$, soit une énergie massique de l'octane :

$$\frac{5050\ \mathrm{kJ}}{0{,}114\ \mathrm{kg}} \approx 44{,}3\ \mathrm{MJ\cdot kg^{-1}}$$

Énergie contenue dans 2,8 kg d'octane : $2{,}8 \times 44{,}3 \approx 124\ \mathrm{MJ}$, à comparer aux $120\ \mathrm{MJ}$ contenus dans 1,0 kg de $\mathrm{H_2}$ (Q46) : **l'équivalence « 1,0 kg de H2 = 2,8 kg d'essence » est vérifiée** (écart ≈ 3 %, dû aux arrondis des données). Volume d'essence correspondant ($\rho = 720\ \mathrm{kg\cdot m^{-3}}$) :

$$V = \frac{2{,}8\ \mathrm{kg}}{720\ \mathrm{kg\cdot m^{-3}}} = 3{,}9 \times 10^{-3}\ \mathrm{m^3}$$

$$\boxed{V \approx 3{,}9\ \mathrm{L}\ \text{d'essence}}$$

#### Compléments de cours — Problème 2 (chimie générale, cinétique, électrochimie)

**Structure électronique, VSEPR, ionicité.** Configuration de B ($Z=5$) : $1s^2 2s^2 2p^1$ ; OA de valence 2s/2p. $\mathrm{BH_4^-}$ : AX4 → tétraèdre ; liaison polarisée $\mathrm{B^{\delta+}{-}H^{\delta-}}$ (χ) → caractère hydrure (Q23–Q24, Q30).

**Thermochimie des synthèses.** Variance $v = C + 2 - \varphi$ (solides purs = phases séparées) : v = 1 ici. $\Delta_r S^\circ < 0$ (gaz consommé) ; réaction exothermique → basse T et excès/élimination pour le rendement (Q25–Q27). Structure NaCl : CFC + sites octaédriques ; r(BH4−) = 0,205 nm (contact arête) ≤ 0,216 nm (non-contact face) (Q28–Q29).

**Stabilité dans l'eau et stockage.** Diagramme E–pH : domaine de BH4− sous la droite de stabilité de l'eau à tout pH → instable (Q31). À pH 14 : $\mathrm{BH_4^- + 2\,H_2O \to BO_2^- + 4\,H_2}$, $K \approx 10^{55}$ (Q32). Capacités massiques : 5,6 % (solution stabilisée), 10,8 % (NaBH4 + eau stœchiométrique), diminution si borate hydraté NaBO2·xH2O (eau piégée) (Q32–Q34).

**Cinétique.** Ordre partiel = −pente de log kobs vs pH (Q35) ; pseudo-premier ordre, $t_{1/2} = \ln 2/k_{\mathrm{obs}}$ (Q36) ; AEQS sur BH5 et BH3 → $k_{\mathrm{obs}} = k_1k_2[\mathrm{H_3O^+}]/(k_{-1}[\mathrm{H_2O}] + k_2)$, ordre 1 en $\mathrm{H_3O^+}$ puis plateau (attaque directe de l'eau) (Q37).

**Méthode des fragments.** H2 : σ/σ\* (Q38). H4 carré : 3 niveaux (simple, double dégénéré, simple) (Q39). BH4− plan-carré : a1g + e_u liantes, ψ4 non liante (HO) ; tétraédrique : a1 + t2 toutes liantes → tétraèdre gagnant, accord avec VSEPR (Q40–Q41). BH5 = complexe σ $\mathrm{BH_3(\eta^2{-}H_2)}$, liaison 3c-2e (Q42).

**Électrolyse et combustion.** Électrolyte conducteur + choix fondé sur E + surtensions (H2SO4 oui ; HCl → Cl2 ; eau pure non) (Q43–Q45). Énergie massique de H2 : 120 MJ/kg (Q46) ; octane : ΔrH° = −5050 kJ/mol → 44,3 MJ/kg → 1 kg H2 ≈ 2,8 kg ≈ 3,9 L d'octane (Q47).

## Bilan

**Méthodes à retenir** :

- **Stéréochimie** : descripteurs R/S (Fischer : H horizontal → inversion), anomères α/β, chaise la plus stable (moins de substituants axiaux), mutarotation suivie au polarimètre avec $x = (\alpha(t)-\alpha(0))/(\alpha(\infty)-\alpha(0))$ (Q3–Q6).
- **Chimie organique de synthèse** : protection de diol (acétonide) et Dean-Stark (azéotrope eau–CH2Cl2 à 38 °C < 56 °C) ; Wittig (ylure Ph3P=CH2 par quaternisation puis base forte) ; tosylation (TsCl/Et3N, bon groupe partant) et protocole de traitement (quench, extraction, lavages, séchage, colonne de silice, éluant de polarité ajustée) ; LiAlH4 en THF (H−, SN2 sur OTs) vs NaBH4 en MeOH ; estérification par chlorure d'acyle ; lactide (3 stéréoisomères) ; Grignard allylique (milieu anhydre) ; oxydation CrO3/pyridine ; allylation asymétrique (BINOL/Ti) ; RCM (moteur = éthylène) (Q7–Q22).
- **Thermochimie et cristallographie** : variance $v = C + 2 - \varphi$ (solides purs comptés séparément) ; $\Delta_r S^\circ < 0$ quand un gaz est consommé, rendement optimisé par basse T + excès ; structure NaCl, r(BH4−) = a/2 − r(Na+) = 0,205 nm ≤ a/(2√2) (Q25–Q30).
- **Équilibres en solution aqueuse** : diagramme E–pH (domaine hors de l'eau = instable), Nernst ($E = -0{,}06\,\mathrm{pH}$ pour H+/H2), $\log K = nE_{\mathrm{cell}}/0{,}06$ ; capacités de stockage massique en H2 (Q31–Q34).
- **Cinétique** : ordre = −pente de log k vs pH ; $t_{1/2} = \ln 2/k$ ; AEQS sur les intermédiaires (Q35–Q37).
- **OM par fragments** : niveaux classés par les nœuds, dégénérescences, OM non liantes sans partenaire de symétrie ; la géométrie réelle minimise l'énergie des OM occupées (Q38–Q42).
- **Électrochimie** : électrolyse (anode +, cathode −), choix de l'électrolyte avec les surtensions (Q43–Q45) ; énergies massiques de combustion et équivalences de carburants (Q46–Q47).

**Pré-requis à revoir** : stéréochimie (R/S, anomérie, conformations), mécanismes réactionnels de base (SN2, additions nucléophiles, estérification), VSEPR et méthode des OM, variance et déplacement d'équilibre, diagrammes E–pH et Nernst, cinétique formelle et AEQS, électrolyse et potentiels d'électrode.

**Questions classiques transposables** : Q5 (chaise la plus stable), Q8 (Dean-Stark et azéotropes), Q9 (Wittig), Q10 (lecture de spectre RMN/IR), Q15 (LiAlH4 vs NaBH4), Q17 (lactide et stéréoisomères), Q26 (variance), Q28–Q30 (maille NaCl et rayons), Q32 (K d'une hydrolyse à pH fixé), Q37 (AEQS), Q41 (géométrie par les OM), Q44 (choix de l'électrolyte avec surtensions), Q47 (équivalence énergétique carburants).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 1–5, schémas 1–5, courbe de la figure 4) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (pH de transition et kobs de la figure 4, attribution des diagrammes de la figure 5) sont données avec leur critère et la limite est détaillée dans la revue.



