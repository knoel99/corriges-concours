# CCINP TPC — Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3dcd6912b4a98ba690f299c8d4dbc05e2e26408a#diff-17001bdd7df95ba282ac6ccbf10fc0c4d89306573df7a6a30081d8cb67748ed4) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2020 (TPC3C, mardi 5 mai, 8 h – 12 h, calculatrices autorisées). Le sujet (16 pages) comporte **deux problèmes indépendants**, pour **47 questions** au total (Q1 à Q47) :

- **Problème 1 — Synthèse de la (+)-synargentolide B** (Q1–Q22) : chimie organique — chiralité et « pool chiral », chimie des sucres (ribose, acétonide, réaction de Wittig, tosylation, réduction par LiAlH4, lactide, synthèse magnésienne, oxydation au CrO3/pyridine, allylation asymétrique, métathèse cyclisante) et polymère (PLA) ;
- **Problème 2 — Le tétrahydruroborate de sodium NaBH4** (Q23–Q47) : structure électronique et VSEPR, thermochimie (variance, entropie de réaction), structure cristalline (type NaCl), stockage du dihydrogène (hydrolyse, capacités massiques), cinétique (AEQS), diagrammes d'OM (méthode des fragments), électrochimie (électrolyse de l'eau, énergie massique de combustion).

Des données sont fournies à la fin de chaque problème (tables RMN/IR, rayons, électronégativités, énergies d'OA/OM, enthalpies standard de formation, potentiels standard, surtensions, diagramme E–pH du bore).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et schémas réactionnels (figures 1 à 5, schémas 1 à 5) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1 — Synthèse de la (+)-synargentolide B

**1. Présentation de la (+)-synargentolide B.**

### Q1
#### Solution
La (+)-synargentolide B présente une **activité optique** : elle dévie le plan de polarisation d'une lumière polarisée linéairement (pouvoir rotatoire non nul ; le signe « + » indique qu'elle est dextrogyre). Elle la doit à sa **chiralité** : la molécule possède des centres stéréogènes (atomes de carbone asymétriques) et n'est pas superposable à son image dans un miroir ; c'est cette chiralité qui lui confère son pouvoir rotatoire.

### Q2
#### Solution
Les espèces de départ — acide (S)-lactique, acide (2S,3S)-tartrique, D-mannitol — sont des molécules **chirales et énantiopures**, d'origine naturelle, abondantes et peu coûteuses (lait, raisin, algues) : on parle de « pool chiral ». Partir d'un réactif énantiopur permet un **transfert de chiralité** : la stéréochimie du produit est imposée par celle du réactif, ce qui permet d'obtenir sélectivement le stéréoisomère voulu (ici la (+)-synargentolide B) sans mélange racémique, et de comparer ses propriétés physico-chimiques à celles de l'espèce isolée.

**2. Étude du ribose.**

### Q3
#### Solution
Forme linéaire acyclique du D-ribose (schéma 1) : $\mathrm{OHC{-}CHOH{-}CHOH{-}CHOH{-}CH_2OH}$. Les centres stéréogènes sont C2, C3 et C4. Dans la projection de Fischer du D-ribose, les trois OH sont à droite, ce qui donne :

$$\boxed{(2R,\ 3R,\ 4R)}$$

### Q4
#### Solution
La réaction est une **hémiacétalisation intramoléculaire** (cyclisation) : addition nucléophile d'un groupe hydroxyle de la chaîne sur le carbone de la fonction aldéhyde, conduisant à un hémiacétal cyclique — cycle à 5 atomes (ribofuranose) si l'OH de C4 attaque, cycle à 6 atomes (ribopyranose) si l'OH de C5 attaque. Mécanisme (catalyse acide, cas du pyranose) : protonation de l'oxygène du carbonyle ; attaque nucléophile de l'OH de C5 sur le carbone C1, avec fermeture du cycle à 6 atomes ; déprotonation : C1 devient le **carbone anomère**, porteur d'un OH.

### Q5
#### Solution
L'α-D-ribopyranose et le β-D-ribopyranose sont des **anomères** : diastéréoisomères (épimères) qui ne diffèrent que par la configuration du carbone anomère C1. Conformation a priori la plus stable du β-D-ribopyranose : dans le cycle à 6 atomes, C5 est un $\mathrm{CH_2}$ et les quatre groupes OH sont portés par C1, C2, C3 et C4. La **chaise $^{4}C_{1}$** est celle qui place le **maximum de OH en position équatoriale** — OH de C1, C2 et C4 équatoriaux, seul l'OH de C3 restant axial (représentation en perspective : chaise vue de biais, liaisons axiales verticales alternées, liaisons équatoriales dans le plan moyen). Justification : cette conformation minimise les **interactions 1,3-diaxiales** (un seul OH axial), ce qui la rend plus stable que l'autre chaise ($^{1}C_{4}$, trois OH axiaux) et que l'anomère α (deux OH axiaux) — d'où la prédominance du β-D-ribopyranose (58,5 %).

### Q6
#### Solution
On suit la transformation (mutarotation) par **polarimétrie** : mesure de l'angle de rotation $\alpha$ du plan de polarisation (les deux anomères ont des pouvoirs rotatoires spécifiques différents). À chaque instant, la rotation observée est la moyenne pondérée des contributions, et l'avancement volumique $x = \xi/V$ de la transformation $\alpha \to \beta$ s'en déduit :

$$\alpha(t) = l\,c_0\left[(1-x)\,[\alpha]_{\alpha} + x\,[\alpha]_{\beta}\right]$$

$$\boxed{x = \frac{\alpha(t) - \alpha(0)}{\alpha(\infty) - \alpha(0)}}$$

où $l$ est la longueur de la cuve et $c_0$ la concentration totale en ribose.

**3. Synthèse du synthon 7 à partir du ribose.**

### Q7
#### Solution
La formation de l'acétonide 2 est une **acétalisation** : protection du diol vicinal par la propanone (cétal cyclique) :

$$\boxed{\mathrm{ribofuranose + propanone \rightleftharpoons acétonide\ 2 + H_2O}}$$

Conditions opératoires (tableau 1) : **propanone** en excès (réactif et solvant) — ou **2,2-diméthoxypropane**, qui consomme l'eau formée (→ propanone + méthanol) et déplace l'équilibre — avec une quantité **catalytique d'APTS** (acide para-toluènesulfonique) comme catalyseur acide.

### Q8
#### Solution
Le dispositif usuel pour optimiser une réaction équilibrée produisant de l'eau est le **montage de Dean-Stark** : distillation azéotropique avec retour dans le ballon du solvant déshydraté — l'eau est éliminée en continu et l'équilibre est déplacé vers le produit (Le Chatelier). Il est utilisable ici **à condition de choisir le dichlorométhane** comme solvant/entraîneur : l'hétéroazéotrope eau–dichlorométhane bout à $T_H = 38\ °C$, température **inférieure** à l'ébullition de la propanone ($56\ °C$) : l'eau est entraînée à 38 °C sans entraîner la propanone. Avec le benzène, l'hétéroazéotrope bout à $69\ °C > 56\ °C$ : la propanone distillerait avant l'eau, le dispositif serait inopérant. **Conclusion** : Dean-Stark oui avec $\mathrm{CH_2Cl_2}$, non avec le benzène.

### Q9
#### Solution
La transformation de l'acétonide 2 en composé 3 est une **réaction de Wittig** ; elle est possible parce que 2 porte une fonction **aldéhyde** (forme ouverte du hémiacétal), que l'ylure de phosphonium transforme en alcène terminal $\mathrm{{=}CH_2}$. Préparation de $\mathrm{Ph_3P{=}CH_2}$ : (i) substitution nucléophile $\mathrm{PPh_3 + CH_3Br \to [Ph_3PCH_3]^+\,Br^-}$ (sel de méthyltriphénylphosphonium) ; (ii) déprotonation par une base forte (n-BuLi dans le THF anhydre, ou NaH) :

$$\boxed{\mathrm{[Ph_3PCH_3]^+Br^- + B^- \longrightarrow Ph_3P{=}CH_2 + BH + Br^-}}$$

### Q10
#### Solution
- $\delta = 1{,}43$ ppm, singulet, 6H : les **deux groupes méthyle équivalents** du groupe isopropylidène $\mathrm{C(CH_3)_2}$ de l'acétonide ; le carbone quaternaire voisin ne porte pas d'hydrogène, donc pas de couplage → singulet, intégration 6H.
- $\delta = 5{,}38$ ppm, ddd, 1H : le **proton vinylique** $\mathrm{-CH{=}CH_2}$ (zone 4,5–6,0 ppm de la table de données), couplé aux deux protons terminaux $\mathrm{{=}CH_2}$ (cis ≈ 10 Hz, trans ≈ 17 Hz) et au proton allylique voisin $\mathrm{-CH<}$ (≈ 6 Hz) → doublet de doublets de doublets.

Bandes IR caractéristiques de 4 : bande large **O–H** vers 3300–3600 cm⁻¹ (alcool primaire $\mathrm{CH_2OH}$) et bande **C=C** vers 1580–1620 cm⁻¹ ; pas de bande C=O.

### Q11
#### Solution
Le composé 5 est le **tosylate** du composé 4 (l'OH primaire de 4 est remplacé par $\mathrm{-OTs}$) : chaîne $\mathrm{CH_2{=}CH{-}CH{-}CH{-}CH_2{-}OTs}$ avec le pont acétonide $\mathrm{O{-}C(CH_3)_2{-}O}$ entre les deux carbones centraux. Intérêt : transformer l'OH, **mauvais groupe partant**, en groupe tosylate, **excellent groupe partant** (anion $\mathrm{TsO^-}$ stabilisé par résonance), ce qui permet ensuite une substitution nucléophile (par $\mathrm{H^-}$ de LiAlH4 → désoxygénation en $\mathrm{CH_3}$).

### Q12
#### Solution
Mécanisme : la triéthylamine déprotonne l'alcool de 4 → alcoolate $\mathrm{RO^-}$ ; celui-ci attaque le **soufre** du chlorure de tosyle (substitution nucléophile sur le soufre), en déplaçant $\mathrm{Cl^-}$ :

$$\boxed{\mathrm{RO^- + TsCl \longrightarrow RO{-}SO_2{-}C_6H_4{-}CH_3 + Cl^-}}$$

Rôle de $\mathrm{Et_3N}$ : **base** — elle déprotonne l'alcool et capte le HCl libéré (sel $\mathrm{Et_3NH^+Cl^-}$), ce qui déplace la réaction vers la formation du tosylate 5.

### Q13
#### Solution
Après les 3 h d'agitation : (i) ajout d'acide chlorhydrique 1 mol/L : **quench** — hydrolyse du chlorure de tosyle en excès et protonation de la triéthylamine ; (ii) extraction au dichlorométhane (2 × 15 mL) : le produit 5, organique, passe en phase organique ; (iii) lavage par $\mathrm{NaHCO_3}$ saturé : neutralisation des acides résiduels (HCl, acide tosylique), qui passent en phase aqueuse ; (iv) lavage à l'eau : élimination des sels dissous ; (v) séchage sur $\mathrm{MgSO_4}$ anhydre : élimination de l'eau résiduelle ; (vi) évaporation sous pression réduite : élimination du solvant → huile brute ; (vii) chromatographie séparative sur colonne de silice (éluant éthanoate d'éthyle/hexane 1:9) : **purification** de 5.

### Q14
#### Solution
La chromatographie sur colonne repose sur le même principe que la CCM : la **silice** (phase stationnaire polaire, groupes Si–OH) retient les composés par adsorption d'autant plus fortement qu'ils sont polaires ; la **phase mobile** (éluant) entraîne les composés d'autant plus vite qu'ils sont apolaires. L'éluant doit avoir une polarité intermédiaire : l'**hexane pur** est trop apolaire (les composés polaires restent en tête de colonne, non élués) ; l'**éthanoate d'éthyle pur** est trop polaire (tout élue avec le front de solvant, sans séparation). Le mélange éthanoate d'éthyle/hexane 1:9 ajuste la polarité pour viser un $R_f$ d'environ 0,2–0,3 et séparer 5 des impuretés.

### Q15
#### Solution
LiAlH4 est un réducteur très puissant qui réagit violemment avec les solvants protiques : dans le méthanol il serait détruit avant d'avoir réagi :

$$\mathrm{LiAlH_4 + 4\,CH_3OH \longrightarrow LiAl(OCH_3)_4 + 4\,H_2}$$

Le **THF**, solvant aprotique éthéré, le dissout et le stabilise (coordination de l'éther sur l'aluminium) : la réaction y est possible. NaBH4, beaucoup moins réactif, tolère au contraire le méthanol. Enchaînement 5 → 6 : (i) attaque nucléophile de l'hydrure $\mathrm{H^-}$ (délivré par LiAlH4) sur le carbone primaire porteur de $\mathrm{-OTs}$ : substitution $\mathrm{S_N2}$ avec départ de $\mathrm{TsO^-}$ → **désoxygénation** en $\mathrm{CH_3}$ ; (ii) hydrolyse acide (HCl 3 mol/L) de l'acétonide (acétal) → libération des deux OH → **diol 6**.

### Q16
#### Solution
**Non**, pas efficacement : avec de l'acide éthanoïque, on aurait une estérification de Fischer, lente et équilibrée (rendement limité ; il faudrait un catalyseur acide et éliminer l'eau). Il vaut mieux utiliser un dérivé activé de l'acide : **chlorure d'éthanoyle** $\mathrm{CH_3COCl}$ (ou anhydride éthanoïque $(\mathrm{CH_3CO)_2O}$), en présence d'une base (pyridine ou triéthylamine) dans un solvant anhydre : réaction rapide et quasi totale → diester 7.

### Q17
#### Solution
Par chauffage en présence de traces d'acide, deux molécules d'acide (S)-lactique $\mathrm{CH_3CH(OH)COOH}$ s'estérifient mutuellement en un **diester cyclique à 6 atomes**, le lactide (3,6-diméthyl-1,4-dioxane-2,5-dione, $\mathrm{C_6H_8O_4}$) :

$$\text{cycle}\quad \mathrm{-O{-}CH(CH_3){-}CO{-}O{-}CH(CH_3){-}CO{-}}$$

Vérification des données spectrales : IR — aucune bande au-delà de 3100 cm⁻¹, donc **pas de O–H libre**, cohérent avec un diester cyclique ; RMN $^1$H — deux massifs seulement : un **doublet** peu déblindé d'intensité relative 3 (les $\mathrm{CH_3}$, couplés au CH voisin, $J \approx 7$ Hz) et un **quadruplet** plus fortement déblindé d'intensité relative 1 (les $\mathrm{CH}$ de type O–CH–CO, couplés aux trois H du méthyle). Stéréoisomères de configuration : $(S,S)$ et $(R,R)$ (couple d'énantiomères) et la forme **méso** $(R,S)$ :

$$\boxed{3\ \text{stéréoisomères de configuration}}$$

### Q18
#### Solution
Suite proposée : (i) **estérification** de l'acide (S)-lactique par l'éthanol (catalyse acide) → (S)-lactate d'éthyle (la fonction acide est alors protégée sous forme d'ester) ; (ii) **synthèse magnésienne** : bromure d'allyle et magnésium dans l'éther anhydre (milieu strictement anhydre, atmosphère inerte) :

$$\boxed{\mathrm{CH_2{=}CH{-}CH_2Br + Mg \longrightarrow CH_2{=}CH{-}CH_2{-}MgBr}}$$

(iii) addition nucléophile (1 équivalent, à froid) de cet organomagnésien sur l'ester → après hydrolyse acide, la **cétone α-hydroxylée** $\mathrm{CH_3{-}CH(OH){-}CO{-}CH_2{-}CH{=}CH_2}$ ; (iv) **réduction** de la cétone (NaBH4) → diol $\mathrm{CH_3{-}CH(OH){-}CH(OH){-}CH_2{-}CH{=}CH_2}$, stéréoisomère du composé 6. L'organomagnésien est le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2{-}MgBr}$.

**4. Synthèse du synthon 10.**

### Q19
#### Solution
Le complexe $\mathrm{CrO_3}$/pyridine (réactif de Sarett/Collins) oxyde sélectivement l'**alcool primaire** de 4bis en **aldéhyde** 8 (l'acétonide est conservé) :

$$\boxed{\mathrm{8 = OHC{-}CH{-}CH{-}CH{=}CH_2}\quad\text{(pont acétonide entre les deux CH centraux)}}$$

Nature de la transformation : **oxydation ménagée** d'un alcool primaire en aldéhyde (sans suroxydation en acide carboxylique). Cohérent avec les données spectrales de 8 : bande IR vers 1720 cm⁻¹ (C=O) et signal RMN vers 10 ppm d'intensité 1 (proton $\mathrm{H{-}CO}$).

### Q20
#### Solution
On aurait pu utiliser le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2{-}MgBr}$, réactif de Grignard allylique de réactivité analogue (addition nucléophile de l'allyle sur l'aldéhyde → alcool homoallylique 9). Inconvénient majeur : c'est une base très forte, détruite par l'eau et les protons acides — il exige un milieu **strictement anhydre** et inerte, et peut réagir avec d'autres fonctions électrophiles de la molécule (l'acétonide étant acido-labile) : il est moins chimiosélectif que l'allylstannane, qui réagit en milieu neutre. Rôle du (R)-BINOL et de $\mathrm{Ti(O{-}iPr)_4}$ : ils forment un **catalyseur chiral** (complexe titane–BINOL) qui rend l'addition de l'allyle sur l'aldéhyde **énantiosélective** (allylation asymétrique) → alcool homoallylique 9 énantioenrichi.

**5. Synthèse de la (+)-synargentolide B.**

### Q21
#### Solution
La transformation est une **métathèse cyclisante** (RCM) du diène 10, catalysée par un complexe au ruthénium (type catalyseur de Grubbs) : elle ferme le cycle α,β-insaturé de la δ-lactone de la (+)-synargentolide B. Son élément « moteur » est le **dégagement d'éthylène gazeux** ($\mathrm{CH_2{=}CH_2}$), sous-produit de la métathèse, qui déplace l'équilibre vers les produits (Le Chatelier). Le produit secondaire présentant également un cycle à 6 atomes est le **carbocycle cyclohexénique** obtenu par métathèse entre les deux doubles liaisons terminales du diène (cycle à 6 atomes de carbone au lieu de la δ-lactone). (Les schémas 4 et 5 étant des images, les structures sont décrites en formules condensées — voir la revue.)

**6. Autre utilisation de l'acide (S)-lactique : formation d'acide polylactique.**

### Q22
#### Solution
Unité de répétition du PLA :

$$\boxed{\mathrm{{[}O{-}CH(CH_3){-}CO{]}}}\qquad \text{(polyester)}$$

Avantage de la voie lactide : la **polymérisation par ouverture de cycle** (ROP) du lactide conduit à un PLA de **masse molaire élevée** (alors que la polycondensation directe de l'acide lactique est limitée par l'élimination de l'eau et ne donne que des oligomères), avec en outre un contrôle possible de la tacticité. États physiques en fonction de la température : pour $T < T_g = 60\ °C$, solide **vitreux** (rigide et cassant) ; pour $60\ °C < T < T_f = 150\ °C$, solide **souple** (caoutchouteux au-dessus de $T_g$, éventuellement semi-cristallin) ; pour $T > 150\ °C$, **liquide fondu** (visqueux).

## Problème 2 — Le tétrahydruroborate de sodium NaBH4

**1. Présentation du bore et de NaBH4.**

### Q23
#### Solution
Configuration électronique du bore ($Z = 5$) dans l'état fondamental :

$$\boxed{\mathrm{B :\ 1s^2\,2s^2\,2p^1}}$$

OA de valence : $2s$ ($n = 2$, $\ell = 0$) et $2p$ ($n = 2$, $\ell = 1$).

### Q24
#### Solution
Schéma de Lewis de $\mathrm{BH_4^-}$ : atome de bore central entouré de quatre doublets liants B–H (8 électrons autour de B), la charge formelle $-1$ étant portée par B (3 électrons de valence − 4 liaisons). VSEPR : type $\mathrm{AX_4}$ → géométrie **tétraédrique** autour du bore, angles H–B–H ≈ 109,5°. Dénomination « hydrure » : les liaisons B–H sont polarisées $\mathrm{B^{\delta+}{-}H^{\delta-}}$ car $\chi(\mathrm{H}) = 2{,}20 > \chi(\mathrm{B}) = 2{,}04$ ; l'hydrogène porte donc une charge partielle négative et l'ion peut libérer des ions **hydrure $\mathrm{H^-}$** (nucléophiles) vers un substrat électrophile : NaBH4 est un réducteur « source d'hydrure ».

**2. Synthèses et structure de NaBH4 solide.**

### Q25
#### Solution
Équation de la transformation du triméthoxyborane par l'hydrure de sodium :

$$\boxed{\mathrm{B(OCH_3)_3(s) + 4\,NaH(s) \longrightarrow NaBH_4(s) + 3\,CH_3ONa(s)}}$$

Inconvénients industriels : NaH est un réactif **cher et dangereux** (pyrophorique, réagit violemment avec l'eau et l'humidité, risque d'emballement), il en faut **4 équivalents** par mole de borate, et la réaction exige une **haute température** (coût énergétique, sécurité). La réaction (1), $\mathrm{2\,B_2H_6(g) + 3\,CH_3ONa(s) \to 3\,NaBH_4(s) + B(OCH_3)_3(s)}$, est au contraire **exothermique** (autonome en énergie) et part du méthanolate de sodium, solide bien moins réactif que NaH ; en contrepartie elle met en jeu le diborane $\mathrm{B_2H_6}$, gaz toxique. Bilan : la voie (1) est industriellement intéressante (exothermique, réactifs solides/gaz moins dangereux hormis $\mathrm{B_2H_6}$) et le $\mathrm{B(OCH_3)_3}$ formé peut être recyclé dans la première voie.

### Q26
#### Solution
Le système comporte 4 espèces ($\mathrm{B_2H_6}$, $\mathrm{CH_3ONa}$, $\mathrm{NaBH_4}$, $\mathrm{B(OCH_3)_3}$) et 1 réaction indépendante, donc $C = 4 - 1 = 3$ constituants indépendants. Phases : 1 phase gazeuse et 3 phases solides pures, soit $\varphi = 4$. Variance :

$$\boxed{v = C + 2 - \varphi = 3 + 2 - 4 = 1}$$

**Conclusion** : le système à l'équilibre est **monovariant** — à température fixée, la pression de $\mathrm{B_2H_6}$ à l'équilibre est imposée (les solides purs ayant une activité égale à 1, $K^\circ(T) = 1\,p(\mathrm{B_2H_6})^{-2}$).

### Q27
#### Solution
Bilan de la réaction (1) : 2 mol de gaz disparaissent et 4 mol de solides apparaissent → le désordre diminue :

$$\boxed{\Delta_r S^\circ < 0}$$

Deux moyens d'optimiser le rendement : (i) la réaction étant **exothermique** ($\Delta_r H^\circ < 0$) avec $\Delta_r S^\circ < 0$, la constante $K^\circ$ diminue lorsque $T$ augmente → **abaisser la température** favorise les produits ; (ii) **déplacer l'équilibre** par un excès de l'un des réactifs (par exemple $\mathrm{B_2H_6}$ en excès) ou par élimination d'un produit au fur et à mesure (Le Chatelier).

### Q28
#### Solution
Dans la maille cubique conventionnelle, les centres des anions $\mathrm{BH_4^-}$ occupent les nœuds et les centres des faces (réseau cubique faces centrées), soit 4 anions par maille, aux positions (en unités de $a$) : $(0,0,0)$, $\left(\tfrac12,\tfrac12,0\right)$, $\left(\tfrac12,0,\tfrac12\right)$, $\left(0,\tfrac12,\tfrac12\right)$. Les anions les plus proches sont un sommet et un centre de face voisin, à la distance $a/\sqrt{2}$. La relation de non-contact s'écrit :

$$\frac{a}{\sqrt{2}} \geq 2\,r(\mathrm{BH_4^-})$$

$$\boxed{r(\mathrm{BH_4^-}) \leq \frac{a}{2\sqrt{2}} = \frac{0{,}610\ \mathrm{nm}}{2\sqrt{2}} \approx 0{,}216\ \mathrm{nm}}$$

### Q29
#### Solution
Les sites interstitiels octaédriques sont le **centre de la maille** $\left(\tfrac12,\tfrac12,\tfrac12\right)$ et les **milieux des 12 arêtes**, par exemple $\left(\tfrac12,0,0\right)$, $\left(0,\tfrac12,0\right)$, $\left(0,0,\tfrac12\right)$ : 4 sites, tous occupés par $\mathrm{Na^+}$. Le contact cation–anion a lieu le long d'une arête (distance $a/2$ entre le milieu d'une arête et un sommet) :

$$\frac{a}{2} = r(\mathrm{Na^+}) + r(\mathrm{BH_4^-})$$

$$r(\mathrm{BH_4^-}) = \frac{0{,}610}{2} - 0{,}10 = 0{,}305 - 0{,}10$$

$$\boxed{r(\mathrm{BH_4^-}) = 0{,}205\ \mathrm{nm}}$$

**Conclusion** : $0{,}205\ \mathrm{nm} \leq 0{,}216\ \mathrm{nm}$ → les anions ne se touchent pas ; c'est bien le contact $\mathrm{Na^+}$–$\mathrm{BH_4^-}$ qui est réalisé, ce qui valide la description de type NaCl.

### Q30
#### Solution
D'après les rayons covalents, la longueur de la liaison B–H vaut $r_{\mathrm{cov}}(\mathrm{B}) + r_{\mathrm{cov}}(\mathrm{H}) = 0{,}080 + 0{,}040 = 0{,}120\ \mathrm{nm}$. Rayon de l'anion estimé à partir des données : si l'hydrogène était purement covalent, $r(\mathrm{BH_4^-}) \approx 0{,}120 + 0{,}040 = 0{,}160\ \mathrm{nm}$ ; s'il était l'ion hydrure $\mathrm{H^-}$, $r(\mathrm{BH_4^-}) \approx 0{,}120 + 0{,}160 = 0{,}280\ \mathrm{nm}$. La valeur expérimentale est intermédiaire :

$$\boxed{0{,}160\ \mathrm{nm} < 0{,}205\ \mathrm{nm} < 0{,}280\ \mathrm{nm}}$$

**Conclusion** : la liaison B–H est une liaison **covalente polarisée** $\mathrm{B^{\delta+}{-}H^{\delta-}}$ à caractère hydrure partiel (cohérent avec $\chi(\mathrm{H}) > \chi(\mathrm{B})$), et non une liaison ionique — ce qui fonde la dénomination « hydrure » de $\mathrm{BH_4^-}$.

**3. Capacité de stockage du dihydrogène par NaBH4 ; influence de l'hydrolyse.**

### Q31
#### Solution
Sur le diagramme E–pH du bore (annexe), le domaine de prédominance de $\mathrm{BH_4^-}$ est situé **entièrement en dessous de la droite en pointillés** qui délimite le domaine de stabilité thermodynamique de l'eau (couple $\mathrm{H^+/H_2}$), et ce pour tout pH. Autrement dit, à tout pH :

$$E(\mathrm{BO_2^-/BH_4^-}) < E(\mathrm{H_2O/H_2}) = -0{,}06\,\mathrm{pH}\ \mathrm{V}$$

(par exemple $E^\circ(\mathrm{BO_2^-/BH_4^-}) = -0{,}41\ \mathrm{V} < 0$ à pH 0, et à pH 14 le couple bore vaut environ $-1{,}25\ \mathrm{V}$ contre $-0{,}84\ \mathrm{V}$ pour $\mathrm{H_2O/H_2}$). La réaction de $\mathrm{BH_4^-}$ avec l'eau, qui produit $\mathrm{H_2}$, a donc une f.é.m. positive à tout pH : **l'anion $\mathrm{BH_4^-}$ est thermodynamiquement instable dans l'eau, quel que soit le pH** (il est oxydé en $\mathrm{H_3BO_3}$ ou $\mathrm{BO_2^-}$ avec dégagement de dihydrogène).

### Q32
#### Solution
À pH 14, l'espèce du bore en solution est $\mathrm{BO_2^-}$ ; l'hydrolyse s'écrit :

$$\boxed{\mathrm{BH_4^- + 2\,H_2O \longrightarrow BO_2^- + 4\,H_2}}$$

Constante d'équilibre à 298 K : la réaction met en jeu $n = 8$ électrons, entre le couple $\mathrm{BO_2^-/BH_4^-}$ ($E^\circ = -0{,}41\ \mathrm{V}$, soit, à pH 14, $E = -0{,}41 - 0{,}06 \times 14 = -1{,}25\ \mathrm{V}$) et le couple $\mathrm{H_2O/H_2}$ ($E = -0{,}06 \times 14 = -0{,}84\ \mathrm{V}$ à pH 14). La f.é.m. standard de la pile ainsi constituée vaut :

$$E_{\mathrm{cell}} = E(\mathrm{H_2O/H_2}) - E(\mathrm{BO_2^-/BH_4^-}) = -0{,}84 - (-1{,}25) = +0{,}41\ \mathrm{V}$$

$$\log K = \frac{n\,E_{\mathrm{cell}}}{0{,}06} = \frac{8 \times 0{,}41}{0{,}06} \approx 54{,}7$$

$$\boxed{K \approx 10^{55}}$$

La réaction est **totale**. Capacité de stockage de la solution (S) : $M(\mathrm{NaBH_4}) = 23 + 11 + 4 = 38\ \mathrm{g\cdot mol^{-1}}$, donc $n(\mathrm{NaBH_4}) = 36/38 = 0{,}947\ \mathrm{mol}$ ; réaction totale → $n(\mathrm{H_2}) = 4 \times 0{,}947 = 3{,}79\ \mathrm{mol}$, soit $m(\mathrm{H_2}) = 2 \times 3{,}79 = 7{,}58\ \mathrm{g}$. Masse du système : $36\ \mathrm{g}$ de NaBH4 + 100 g de solution (densité 1), soit 136 g.

$$\boxed{\text{capacité massique} = \frac{7{,}58}{136} \approx 5{,}6\ \%}$$

(« quelques pourcents », cohérent avec l'énoncé).

### Q33
#### Solution
Réaction supposée totale (sans borate hydraté) :

$$\boxed{\mathrm{NaBH_4(s) + 2\,H_2O(l) \longrightarrow NaBO_2(s) + 4\,H_2(g)}}$$

En proportions stœchiométriques, 1 mol de $\mathrm{NaBH_4}$ (38 g) réagit avec 2 mol d'eau (36 g) et libère 4 mol de $\mathrm{H_2}$ (8 g) :

$$\boxed{\text{capacité} = \frac{8}{38 + 36} = \frac{8}{74} \approx 10{,}8\ \%}$$

(« une dizaine de pourcents », cohérent avec l'énoncé).

### Q34
#### Solution
Si le borate formé est hydraté, $\mathrm{NaBO_2 \cdot xH_2O}$, l'équation devient $\mathrm{NaBH_4 + (2+x)\,H_2O \to NaBO_2\cdot xH_2O + 4\,H_2}$ : une partie de l'eau est **piégée dans le solide** formé. La masse de $\mathrm{H_2}$ libérée est inchangée (4 mol par mole de $\mathrm{NaBH_4}$), mais la masse totale du système de stockage augmente de $x\,M(\mathrm{H_2O})$. La capacité massique étant le rapport $m(\mathrm{H_2})/m(\text{système})$, elle **diminue nécessairement** quand $x$ augmente (exemple chiffré de l'énoncé : $x = 4$ → $8/(38+108) \approx 5{,}5\ \%$).

**4. Étude cinétique de l'hydrolyse de NaBH4.**

### Q35
#### Solution
Si $k_{\mathrm{obs}} \propto [\mathrm{H_3O^+}]^\alpha$, alors $\log k_{\mathrm{obs}} = \mathrm{const} - \alpha\,\mathrm{pH}$ : l'ordre partiel $\alpha$ est l'opposé de la pente de la courbe $\log k_{\mathrm{obs}} = f(\mathrm{pH})$ (figure 4). Lecture de la figure 4 : deux domaines linéaires — à pH acide (avant la zone de transition, vers pH 9–10), pente ≈ −1 → **ordre 1** par rapport à $\mathrm{H_3O^+}$ ; à pH basique, plateau (pente 0) → **ordre 0** (la vitesse ne dépend plus de $[\mathrm{H_3O^+}]$ : attaque directe de l'eau). (La valeur exacte du pH de transition se lit sur la figure 4, image non OCRisée — voir la revue.)

### Q36
#### Solution
Loi de pseudo-premier ordre : $\dfrac{d[\mathrm{BH_4^-}]}{dt} = -k_{\mathrm{obs}}[\mathrm{BH_4^-}]$, d'où :

$$\boxed{[\mathrm{BH_4^-}](t) = [\mathrm{BH_4^-}]_0\, e^{-k_{\mathrm{obs}} t}}$$

$$\boxed{t_{1/2} = \frac{\ln 2}{k_{\mathrm{obs}}}}$$

Les valeurs de $k_{\mathrm{obs}}$ à pH 7 et à pH 14 se lisent sur la figure 4 ; la courbe montre $k_{\mathrm{obs}}$ très supérieure à pH 7 (domaine acide, ordre 1 en $\mathrm{H_3O^+}$) qu'à pH 14 (plateau), donc :

$$\boxed{t_{1/2}(\mathrm{pH\ 7}) \ll t_{1/2}(\mathrm{pH\ 14})}$$

**Conclusion** : l'hydrolyse est rapide en milieu neutre (NaBH4 y est détruit) et très lente en milieu fortement basique — c'est pourquoi la solution « stabilisée » (S) est rendue alcaline par NaOH (pH 14) : NaBH4 s'y conserve. (Valeurs numériques de $k_{\mathrm{obs}}$ à lire sur la figure 4 — voir la revue.)

### Q37
#### Solution
AEQS appliquée à $\mathrm{BH_5}$ et $\mathrm{BH_3}$ :

$$\frac{d[\mathrm{BH_5}]}{dt} = k_1[\mathrm{H_3O^+}][\mathrm{BH_4^-}] - k_{-1}[\mathrm{BH_5}][\mathrm{H_2O}] - k_2[\mathrm{BH_5}] = 0$$

$$[\mathrm{BH_5}] = \frac{k_1[\mathrm{H_3O^+}][\mathrm{BH_4^-}]}{k_{-1}[\mathrm{H_2O}] + k_2}$$

$$\frac{d[\mathrm{BH_3}]}{dt} = k_2[\mathrm{BH_5}] - k_3[\mathrm{BH_3}][\mathrm{H_2O}]^3 = 0$$

$$[\mathrm{BH_3}] = \frac{k_2[\mathrm{BH_5}]}{k_3[\mathrm{H_2O}]^3}$$

La vitesse d'apparition de $\mathrm{H_3BO_3}$ vaut $v = k_3[\mathrm{BH_3}][\mathrm{H_2O}]^3 = k_2[\mathrm{BH_5}]$, d'où :

$$\boxed{v = k_{\mathrm{obs}}[\mathrm{BH_4^-}]\quad\text{avec}\quad k_{\mathrm{obs}} = \frac{k_1 k_2\,[\mathrm{H_3O^+}]}{k_{-1}[\mathrm{H_2O}] + k_2}}$$

**Commentaire** : loi de pseudo-premier ordre en $\mathrm{BH_4^-}$, conforme à l'énoncé ; de plus $k_{\mathrm{obs}} \propto [\mathrm{H_3O^+}]$, soit un ordre 1 en $\mathrm{H_3O^+}$, ce qui explique la pente −1 du domaine acide de la figure 4 (Q35). À pH très élevé, $[\mathrm{H_3O^+}] \to 0$ mais $k_{\mathrm{obs}}$ tend expérimentalement vers une limite non nulle (plateau) : un second chemin, l'attaque directe de l'eau sur $\mathrm{BH_4^-}$ (non décrit par ce mécanisme à trois étapes), domine alors.

**5. Structure de BH5.**

### Q38
#### Solution
Les deux OA $1s$ de $\mathrm{H_2}$ se combinent en deux OM : une OM **σ liante** (même signe des coefficients, sans nœud entre les noyaux) d'énergie inférieure à celle des OA $1s$, et une OM **σ\* anti-liante** (coefficients de signes opposés, un plan nodal entre les noyaux) d'énergie supérieure :

$$E(\sigma) < E(1s) < E(\sigma^*)$$

Caractère : σ **liant**, σ\* **anti-liant**.

### Q39
#### Solution
Le fragment $\mathrm{H_4}$ (4 atomes H aux sommets d'un carré) fournit 4 OM à partir des 4 OA $1s$, classées par le nombre de plans nodaux : $\psi_1$ (aucun nœud, coefficients tous de même signe) → niveau le plus bas ; $\psi_2$ et $\psi_3$ (un plan nodal) → niveau **doublement dégénéré** ; $\psi_4$ (signes alternés, deux plans nodaux) → niveau le plus haut. Attribution :

$$\psi_1 \to -16{,}6\ \mathrm{eV}$$

$$\psi_2,\ \psi_3 \to -13{,}6\ \mathrm{eV}\quad\text{(niveau dégénéré)}$$

$$\psi_4 \to -9{,}6\ \mathrm{eV}$$

Le diagramme du fragment $\mathrm{H_4}$ comporte bien **3 niveaux d'énergie, dont un dégénéré**.

### Q40
#### Solution
Interactions possibles (par symétrie) : l'OA $2s$ du bore ($a_{1g}$) interagit avec $\psi_1$ ; les OA $2p_x$ et $2p_y$ ($e_u$) interagissent avec $\psi_2$ et $\psi_3$ ; $2p_z$ ($a_{2u}$) et $\psi_4$ n'ont pas de partenaire de même symétrie. Les 4 OM de plus basse énergie de $\mathrm{BH_4^-}$ plan-carré (les 8 électrons de valence les occupent toutes) sont donc : $a_{1g}$ (2s + $\psi_1$, **liante**, la plus basse) ; $e_u$ (2p$_x$, 2p$_y$ + $\psi_2$, $\psi_3$, **liante**, doublement dégénérée) ; et $\psi_4$, **non liante**, à $-9{,}6\ \mathrm{eV}$ (c'est la HO). Les OM anti-liantes ($e_u^*$, $a_{1g}^*$) sont au-dessus et vides ; $2p_z$ reste vide.

### Q41
#### Solution
Le tableau de coefficients fourni pour la géométrie « réelle » de $\mathrm{BH_4^-}$ comporte les OM $1a_1$ et $1t_{2x}$, $1t_{2y}$, $1t_{2z}$ : sa HO est **triplement dégénérée** ($t_2$) → ce diagramme est celui de la géométrie **tétraédrique** (diagramme 2 de la figure 5). L'autre diagramme (niveau $a_{1g}$ simple, niveau $e_u$ doublement dégénéré, HO $\psi_4$ simple et non liante) est celui de la géométrie **plan-carré** étudiée en Q40 (diagramme 1). Attribution selon la dégénérescence de la HO, la figure 5 étant une image (voir la revue). **Accord VSEPR/OM : oui.** VSEPR (Q24) prévoit le tétraèdre, et le modèle OM aussi : en géométrie tétraédrique, les 4 OM occupées ($a_1 + t_2$) sont toutes **liantes** (énergie électronique abaissée), tandis qu'en plan-carré la HO est **non liante** ($\psi_4$) : la géométrie tétraédrique est énergétiquement favorisée.

### Q42
#### Solution
$\mathrm{BH_5}$ résulte de la protonation de $\mathrm{BH_4^-}$ : le proton (OA $1s$ vide) interagit avec la **HO** de $\mathrm{BH_4^-}$ ($t_2$, tétraédrique). Il se forme une liaison **à 3 centres et 2 électrons** B–H–H : $\mathrm{BH_5}$ n'est pas un édifice pentacoordonné classique, mais un **complexe σ de type $\mathrm{BH_3(\eta^2{-}H_2)}$**, le dihydrogène étant lié « de flanc » (side-on) au fragment $\mathrm{BH_3}$ — structure dérivée de la bipyramide trigonale, avec une arête H–H pontante.

**6. Pouvoir énergétique du dihydrogène.**

### Q43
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
#### Solution
Il faut un électrolyte **conducteur** dont les ions ne soient ni oxydés ni réduits à la place de l'eau (activités = 1, surtensions sur Pt prises en compte) : (i) **solution d'acide sulfurique** : conductrice ($\mathrm{H^+}$, $\mathrm{SO_4^{2-}}$) ; à la cathode $\mathrm{H^+ \to H_2}$ ($E = 0 - 0{,}1 = -0{,}1\ \mathrm{V}$) ; à l'anode, l'oxydation de l'eau ($1{,}23 + 0{,}3 = 1{,}53\ \mathrm{V}$) est plus facile que celle des sulfates ($1{,}96 + 0{,}1 = 2{,}06\ \mathrm{V}$) → **électrolyse de l'eau** ✓ ; (ii) **acide chlorhydrique** : à l'anode, $\mathrm{2\,Cl^- \to Cl_2}$ ($1{,}36 + 0{,}1 = 1{,}46\ \mathrm{V}$) est plus facile que l'oxydation de l'eau ($1{,}53\ \mathrm{V}$) → dégagement de **dichlore** toxique, pas électrolyse de l'eau ✗ ; (iii) **eau désionisée** : quasi isolante (pas d'ions) → chute ohmique énorme, courant négligeable ✗. **Conclusion** : seule la solution aqueuse d'acide sulfurique convient.

### Q45
#### Solution
En milieu sulfurique, avec les seules espèces majoritaires ($\mathrm{H^+}$, $\mathrm{SO_4^{2-}}$, $\mathrm{H_2O}$) : cathode (réduction) :

$$\mathrm{2\,H^+ + 2\,e^- \longrightarrow H_2(g)}$$

anode (oxydation) :

$$\mathrm{2\,H_2O(l) \longrightarrow O_2(g) + 4\,H^+ + 4\,e^-}$$

bilan :

$$\boxed{\mathrm{2\,H_2O(l) \longrightarrow 2\,H_2(g) + O_2(g)}}$$

### Q46
#### Solution
Combustion du dihydrogène : $\mathrm{H_2(g) + \tfrac12\,O_2(g) \to H_2O(l)}$, d'où :

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{H_2O(l)}) - \Delta_f H^\circ(\mathrm{H_2}) - \tfrac12\,\Delta_f H^\circ(\mathrm{O_2}) = -240\ \mathrm{kJ\cdot mol^{-1}}$$

Énergie massique (masse molaire de $\mathrm{H_2}$ : 2 g/mol) :

$$\boxed{E_m = \frac{240\ \mathrm{kJ}}{2\ \mathrm{g}} = 120\ \mathrm{kJ\cdot g^{-1}} = 120\ \mathrm{MJ\cdot kg^{-1}}}$$

Cohérent avec l'énoncé (« supérieure à 100 MJ·kg⁻¹ »).

### Q47
#### Solution
Combustion de l'octane liquide : $\mathrm{C_8H_{18}(l) + \tfrac{25}{2}\,O_2(g) \to 8\,CO_2(g) + 9\,H_2O(l)}$, d'où :

$$\Delta_r H^\circ = 8(-390) + 9(-240) - (-230) = -5050\ \mathrm{kJ\cdot mol^{-1}}$$

Masse molaire $M(\mathrm{C_8H_{18}}) = 8 \times 12 + 18 = 114\ \mathrm{g\cdot mol^{-1}}$, soit une énergie massique de l'octane :

$$\frac{5050\ \mathrm{kJ}}{0{,}114\ \mathrm{kg}} \approx 44{,}3\ \mathrm{MJ\cdot kg^{-1}}$$

Énergie contenue dans 2,8 kg d'octane : $2{,}8 \times 44{,}3 \approx 124\ \mathrm{MJ}$, à comparer aux $120\ \mathrm{MJ}$ contenus dans 1,0 kg de $\mathrm{H_2}$ (Q46) : **l'équivalence « 1,0 kg de H2 = 2,8 kg d'essence » est vérifiée** (écart ≈ 3 %, dû aux arrondis des données). Volume d'essence correspondant ($\rho = 720\ \mathrm{kg\cdot m^{-3}}$) :

$$V = \frac{2{,}8\ \mathrm{kg}}{720\ \mathrm{kg\cdot m^{-3}}} = 3{,}9 \times 10^{-3}\ \mathrm{m^3}$$

$$\boxed{V \approx 3{,}9\ \mathrm{L}\ \text{d'essence}}$$

## Bilan

- **Problème 1 (chimie organique)** : chiralité, pouvoir rotatoire et pool chiral (Q1–Q2) ; stéréochimie des sucres — descripteurs R/S, anomérie α/β, chaise $^{4}C_{1}$ la plus stable, mutarotation suivie par polarimétrie (Q3–Q6) ; protection de diol par acétonide et Dean-Stark (Q7–Q8) ; réaction de Wittig et préparation de l'ylure (Q9) ; spectroscopies RMN $^1$H et IR (Q10) ; tosylation (bon groupe partant), protocole de traitement et chromatographie sur silice (Q11–Q14) ; LiAlH4 (THF aprotique) vs NaBH4 (méthanol), SN2 de l'hydrure, hydrolyse d'acétal (Q15) ; estérification par dérivé activé (Q16) ; lactide et ses 3 stéréoisomères (Q17) ; synthèse magnésienne allylique (Q18) ; oxydation CrO3/pyridine (Q19) ; allylation asymétrique (R)-BINOL/Ti(O-iPr)4 (Q20) ; métathèse cyclisante, moteur = éthylène (Q21) ; PLA (Q22).
- **Problème 2 (chimie générale, cinétique, électrochimie)** : configuration électronique et VSEPR de $\mathrm{BH_4^-}$ (Q23–Q24) ; voies de synthèse, variance $v = 1$, $\Delta_r S^\circ < 0$ et optimisation du rendement (Q25–Q27) ; structure NaCl, rayons de $\mathrm{BH_4^-}$ (Q28–Q30) ; instabilité thermodynamique de $\mathrm{BH_4^-}$ dans l'eau à tout pH, $K \approx 10^{55}$ à pH 14, capacités massiques 5,6 % (solution stabilisée) et 10,8 % (système solide/eau stœchiométrique) (Q31–Q34) ; cinétique d'hydrolyse, ordres partiels, $t_{1/2} = \ln 2/k_{\mathrm{obs}}$, AEQS du mécanisme à 3 étapes (Q35–Q37) ; méthode des fragments : OM de $\mathrm{H_2}$, de $\mathrm{H_4}$, de $\mathrm{BH_4^-}$ plan-carré vs tétraédrique, structure de $\mathrm{BH_5}$ en complexe σ (Q38–Q42) ; électrolyse de l'eau, choix de l'électrolyte avec surtensions sur Pt (Q43–Q45) ; énergie massique de combustion de $\mathrm{H_2}$ (120 MJ/kg) et équivalence 1 kg H2 ≈ 2,8 kg ≈ 3,9 L d'octane (Q46–Q47).
- **Limites** : les figures et schémas (figures 1–5, schémas 1–5, courbe figure 4) ont été extraits en images sans texte ; pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée — les points de détail sont signalés dans la revue.
