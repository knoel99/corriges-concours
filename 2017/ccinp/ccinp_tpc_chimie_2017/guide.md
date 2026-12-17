# CCINP TPC — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2017 (jeudi 4 mai 2017, 14 h – 18 h, **4 h**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec une annexe documentaire de 8 pages (documents 1 à 7) ; les données thermodynamiques du problème 1 figurent en fin d'énoncé.

**Découpage et notions mobilisées** :

- **Problème 1 — Le cobalt** (Q1–Q23). Partie I (Q1–Q10) : cristallographie (maille de MoS₂, masse volumique), adsorption, thermochimie (Δ_rH°, Δ_rS°, K° via Δ_rG° = −RT ln K°, loi de van't Hoff, Le Chatelier), distillation (courbes d'ébullition/rosée, McCabe–Thiele, Fenske). Partie II (Q11–Q23) : cinétique formelle (AEQS, mécanismes SN1/SN2), catalyse organométallique (cycle de l'hydroformylation, addition oxydante/élimination réductrice, nombres d'oxydation), liaison métal–ligand (effet π-accepteur, rétrodonation).
- **Problème 2 — L'haplophytine** (Q24–Q50). Partie I (Q24–Q31) : propriétés acido-basiques (amphotère), extractions liquide–liquide, pouvoir rotatoire, recristallisation, spectroscopies UV (π→π*) et IR. Partie II (Q32–Q50) : chimie organique de synthèse — auxiliaire chiral, réaction de Mannich, diastéréoisomérie, organozinciques (chimiosélectivité), mésylation, hydrolyse, cyclisation, oxydation au PCC.

**Difficulté et gestion du temps** : 4 h pour 50 questions (≈ 4–5 min/question en moyenne) ; les deux problèmes sont indépendants, il faut avancer sans s'arrêter. Questions rapides à ne pas manquer : Q2, Q4, Q8, Q9, Q13, Q16, Q17, Q24, Q27, Q30, Q32, Q38, Q50. Les questions de calcul un peu longues mais sûres : Q10, Q14, Q15, Q19.

**Limite de la source** : `sujet.txt` est une extraction texte sans OCR ; les figures 1–3 et les schémas des documents 1 (maille de MoS₂), 4 (cycle catalytique), 5 (diagramme d'OM) et 7 (schéma de synthèse) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Problème 1 — Le cobalt · Partie I — Catalyse hétérogène (Q1–Q10)

**Rappel de cours** : dans une maille, un atome au sommet compte pour 1/8 (3D) ; pour un feuillet 2D, on compte les atomes par motif. Masse volumique ρ = m/V avec m = M/N_A par motif. Thermochimie : Δ_rG° = Δ_rH° − TΔ_rS°, ln K° = −Δ_rG°/RT, van't Hoff dlnK°/dT = Δ_rH°/RT², Le Chatelier (effet de P si Δν_gaz ≠ 0). Distillation : courbe d'équilibre (x, y), droite opératoire, formule de Fenske à reflux total.

### Q1
> [!INDICATION]
> Repérer la maille élémentaire (losange en pointillés) sur la vue de dessus du document 1 et compter les atomes par motif.

> [!INDICATION]
> Vérifier le comptage grâce au volume de maille donné : à combien d'unités MoS₂ correspond V = 53,2×10⁻³ nm³ (cohérence avec la masse volumique de Q2) ?

#### Solution
La maille élémentaire du feuillet de MoS₂ (structure hexagonale) contient un motif MoS₂ :

$$\boxed{\text{1 atome de Mo et 2 atomes de S par maille élémentaire}}$$

Comptage : les atomes de Mo aux sommets du losange comptent pour 1 au total, les deux atomes de S associés comptent pour 2. Cohérence : V = 53,2×10⁻³ nm³ correspond à une unité MoS₂ (la masse volumique calculée en Q2, ≈ 5,0 g·cm⁻³, est la valeur connue de MoS₂).

### Q2
> [!INDICATION]
> Écrire la masse d'une maille (un motif MoS₂) : m = M/N_A, avec M = M_Mo + 2 M_S.

> [!INDICATION]
> Convertir le volume en m³ (1 nm³ = 10⁻²⁷ m³) puis appliquer ρ = m/V.

#### Solution
M = 95,94 + 2×32,07 = 160,08 g·mol⁻¹.

$$V_{maille} = 53{,}2\times10^{-3}\ \mathrm{nm^3} = 5{,}32\times10^{-29}\ \mathrm{m^3}$$

$$\rho = \frac{M/N_A}{V_{maille}} = \frac{160{,}08\times10^{-3}}{6{,}022\times10^{23}\times5{,}32\times10^{-29}}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{\rho \approx 5{,}0\times10^{3}\ \mathrm{kg\cdot m^{-3}} = 5{,}0\ \mathrm{g\cdot cm^{-3}}}$$

(valeur calculée : 4996 kg·m⁻³)

### Q3
> [!INDICATION]
> Définir l'adsorption (fixation d'un adsorbat sur un adsorbant) et distinguer physisorption et chimiosorption.

> [!INDICATION]
> Choisir un exemple lié au sujet : quel atome de l'éthanethiol se fixe sur quels atomes de bordure du catalyseur Co–MoS₂ ?

#### Solution
L'**adsorption** est la fixation de molécules à la surface d'un solide : physisorption (van der Waals, faible, réversible) ou chimiosorption (liaison chimique). Exemple : l'éthanethiol s'adsorbe sur le catalyseur Co–MoS₂/Al₂O₃ par le doublet du soufre sur les atomes de Co de bordure (chimiosorption), ce qui affaiblit la liaison C–S avant la réaction avec H₂.

> [!METHODE]
> Adsorption = étape préalable hétérogène : l'adsorbat se fixe en surface (physisorption de van der Waals ou chimiosorption avec liaison chimique) ; en catalyse hétérogène, c'est souvent l'adsorption qui active le réactif (affaiblissement de la liaison à rompre).

### Q4
> [!INDICATION]
> Écrire la réaction et appliquer les grandeurs de formation : Δ_rH° = Σν Δ_fH°, Δ_rS° = Σν S°.

> [!INDICATION]
> Passer à 620 K par l'approximation d'Ellingham (Δ_rH° et Δ_rS° constants) : Δ_rG°(620 K) = Δ_rH° − 620·Δ_rS°, puis K° = exp(−Δ_rG°/RT).

#### Solution
Réaction : $\mathrm{C_2H_5SH(g) + H_2(g) \rightleftharpoons C_2H_6(g) + H_2S(g)}$.

$$\Delta_r H^\circ = -84{,}5 - 20{,}6 + 46{,}2 = -58{,}9\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = 230{,}0 + 205{,}8 - 296{,}2 - 130{,}6 = +9{,}0\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(620\ \mathrm{K}) = -58{,}9\times10^{3} - 620\times9{,}0 = -64{,}5\times10^{3}\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ = \exp\!\left(\frac{64{,}5\times10^{3}}{8{,}314\times620}\right) = e^{12{,}5}$$

$$\boxed{K^\circ(620\ \mathrm{K}) \approx 2{,}7\times10^{5}}$$

**Commentaire** : K° ≫ 1 → équilibre très déplacé vers les produits à 620 K, réaction quasi totale (conditions standard).

> [!METHODE]
> Pour K° à une température autre que 298 K avec des données à 298 K : approximation d'Ellingham (Δ_rH°, Δ_rS° constants), puis ln K° = −Δ_rG°/RT.

### Q5
> [!INDICATION]
> Signe de Δ_rH° ? Appliquer la loi de van't Hoff pour prévoir l'effet de T sur K°.

> [!INDICATION]
> Si l'effet thermodynamique est défavorable, pourquoi chauffe-t-on quand même (penser loi d'Arrhenius) ?

#### Solution
Réaction exothermique (Δ_rH° < 0) : van't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$, donc T ↑ **diminue** K° : la haute température défavorise le rendement thermodynamique. Elle est choisie pour la **cinétique** (Arrhenius : la vitesse croît fortement avec T ; l'activation casse des liaisons C–S et H–H). Compromis cinétique.

### Q6
> [!INDICATION]
> Calculer Δν_gaz de la réaction et conclure sur l'effet de la pression à l'équilibre (Le Chatelier, gaz parfaits).

> [!INDICATION]
> À quoi sert alors la haute pression (100 bars) : penser pressions partielles, loi de vitesse, excès de H₂.

#### Solution
Δν_gaz = (1+1) − (1+1) = 0 : la pression n'a **aucun effet** sur K° ni sur la composition d'équilibre. L'intérêt de P ≈ 100 bars est cinétique et pratique : pressions partielles élevées (vitesse ↑) et fort excès de H₂ maintenu sur le catalyseur. La pression n'améliore pas la constante d'équilibre.

### Q7
> [!INDICATION]
> K° est une grandeur thermodynamique : de quoi dépend-elle uniquement ? Rôle cinétique du catalyseur.

#### Solution
Le catalyseur n'a **aucune influence sur K°** (qui ne dépend que de T). Il abaisse l'énergie d'activation et accélère la réaction dans les deux sens, sans déplacer l'équilibre.

> [!METHODE]
> « Le catalyseur n'a pas d'effet sur K° » est un classique de cours : K° = f(T) uniquement ; le catalyseur agit sur la cinétique (Ea ↓), jamais sur la thermodynamique.

### Q8
> [!INDICATION]
> Quels constituants, quelles interactions intermoléculaires dans le mélange butane–hexane (penser alcanes, forces de London, loi de Raoult) ?

> [!INDICATION]
> Que remarquez-vous sur les courbes T_e(x) et T_r(x) du document 2 (monotonie, écart, azéotrope éventuel) ?

#### Solution
Deux alcanes voisins → interactions comparables → solution **idéale** (loi de Raoult). Le document 2 le confirme : courbes régulières, monotones, T_e < T_r partout, sans extremum ni croisement (pas d'azéotrope).

$$\boxed{\text{mélange (quasi) idéal, sans azéotrope}}$$

### Q9
> [!INDICATION]
> Température d'ébullition commençante d'un mélange équimolaire : lire T_e à x_butane = 0,5 sur le document 2.

> [!INDICATION]
> Composition de la première vapeur : à T = T_e(0,5), quelle composition y satisfait T_r(y) = T_e(0,5) ? Interpoler sur la courbe de rosée.

#### Solution
À x = 0,5 :

$$\boxed{T_{\text{éb. commençante}} = 174{,}5\ ^\circ\mathrm{C}}$$

Vapeur en équilibre à cette température (courbe de rosée à 174,5 °C, entre 0,6 : 180,9 °C et 0,7 : 171,2 °C) :

$$y_{butane} = 0{,}6 + \frac{180{,}9 - 174{,}5}{180{,}9 - 171{,}2}\times0{,}1 \approx 0{,}67$$

$$\boxed{y_{butane} \approx 0{,}66\text{–}0{,}67}$$

La vapeur est enrichie en butane (plus volatil).

> [!PIEGE]
> Ne pas confondre T_e (courbe d'ébullition, liquide) et T_r (courbe de rosée, vapeur) : la composition de la vapeur se lit sur T_r à la température de bulle du liquide.

### Q10
> [!INDICATION]
> Construire la courbe d'équilibre (x, y) à partir du document 2 : à T fixée, le liquide x (T_e(x) = T) est en équilibre avec la vapeur y (T_r(y) = T).

> [!INDICATION]
> Évaluer la volatilité relative α = y(1−x)/(x(1−y)) sur cette courbe, puis appliquer Fenske à reflux total pour x_D = 0,99.

> [!INDICATION]
> Préciser l'hypothèse faite sur la composition du fond x_B (non fixée par l'énoncé) et le nombre de plateaux au-dessus de l'alimentation.

#### Solution
Courbe d'équilibre (exemples) : (0,1 ; 0,15), (0,2 ; 0,29), (0,3 ; 0,43), (0,4 ; 0,56), (0,5 ; 0,67), (0,6 ; 0,76), (0,7 ; 0,83), (0,8 ; 0,90), (0,9 ; 0,95). Volatilité relative α ≈ 2 (à x = 0,5 : α ≈ 0,67/0,33 ≈ 2,0). Fenske (reflux total, x_D = 0,99, x_B = 0,01 hypothèse symétrique) :

$$N_{min} = \frac{\ln\!\left[\dfrac{x_D}{1-x_D}\cdot\dfrac{1-x_B}{x_B}\right]}{\ln\alpha} = \frac{\ln(99\times99)}{\ln 2} \approx 13{,}3$$

$$\boxed{N_{min} \approx 13\text{–}14\ \text{plateaux théoriques à reflux total, dont } \approx 7 \text{ au-dessus du plateau d'alimentation}}$$

À reflux fini, il en faut davantage (Gilliland) ; le décompte graphique (marches sur le diagramme x–y) redonne le même ordre de grandeur.

> [!METHODE]
> Distillation binaire : construire (x, y) à partir des courbes T_e/T_r du document, lire α, puis Fenske N_min = ln[(x_D(1−x_B))/((1−x_D)x_B)]/ln α à reflux total ; McCabe–Thiele (marches) pour un reflux fini.

#### Compléments de cours — Partie I (cristallographie, thermochimie, distillation)

**Maille et masse volumique.** Dans un cristal (ou un feuillet), on compte les atomes par maille élémentaire (sommets, arêtes, faces, cœur) ; la masse d'une maille est m = M/N_A, d'où ρ = M/(N_A·V). Ici la maille de MoS₂ contient 1 Mo + 2 S, cohérent avec V = 53,2×10⁻³ nm³ et ρ ≈ 5,0 g·cm⁻³.

**Thermochimie des réactions.** Δ_rH° = Σν_i Δ_fH°_i et Δ_rS° = Σν_i S°_i (grandeurs de formation à 298 K) ; Δ_rG°(T) ≈ Δ_rH° − TΔ_rS° (Ellingham) ; K°(T) = exp(−Δ_rG°/RT). Loi de van't Hoff : dlnK°/dT = Δ_rH°/RT² (T ↑ déplace l'équilibre dans le sens endothermique). Le Chatelier : à T fixée, P ne déplace l'équilibre que si Δν_gaz ≠ 0. Un catalyseur n'agit jamais sur K°.

**Distillation binaire.** À pression fixée, le document donne la courbe d'ébullition T_e(x) et la courbe de rosée T_r(y) ; la courbe d'équilibre (x, y) s'en déduit point par point (même T). Volatilité relative α = (y_A/x_A)/(y_B/x_B) ≈ constante pour un mélange idéal. Méthode de McCabe–Thiele (marches entre droite opératoire et courbe d'équilibre) ; à reflux total la droite opératoire est la diagonale et le nombre minimal de plateaux est donné par Fenske : N_min = ln[(x_D/(1−x_D))·((1−x_B)/x_B)]/ln α.

## Problème 1 — Le cobalt · Partie II — Réactivité des complexes de cobalt (Q11–Q23)

**Rappel de cours** : en chimie organique, SN2 = substitution concertée bimoléculaire, SN1 = passage par carbocation (unimoléculaire) ; en chimie de coordination, mécanisme associatif/dissociatif. Cinétique formelle : AEQS sur l'intermédiaire. Hydroformylation : alcène + CO + H₂ → aldéhyde, catalyseur HCo(CO)₄. Nombres d'oxydation : CO = L (neutre), H hydrure = X (−1), alkyle/acyle = X (−1). Liaison M–CO : σ-donneur CO→M + π-accepteur (rétrodonation M→π*CO).

### Q11
> [!INDICATION]
> Le mécanisme I est une étape unique bimoléculaire : à quelle classe de la chimie organique cela correspond-il ?

> [!INDICATION]
> Le mécanisme II passe par un intermédiaire (complexe à 5 coordinences) : à quelle classe cela correspond-il ?

#### Solution
Mécanisme I = type **SN2** (concerté, bimoléculaire) ; mécanisme II = type **SN1** (dissociatif, via l'intermédiaire HPCo(OH₂), analogue du carbocation).

### Q12
> [!INDICATION]
> Mécanisme I : écrire la loi de vitesse de l'étape unique élémentaire (molécularité).

> [!INDICATION]
> Mécanisme II : appliquer l'AEQS à l'intermédiaire HPCo(OH₂) pour exprimer sa concentration, puis la vitesse v = k₂[intermédiaire][L].

#### Solution
Mécanisme I :

$$v = k\,[\mathrm{HPCo(OH_2)_2}]\,[L]$$

Mécanisme II (AEQS sur HPCo(OH₂)) :

$$\frac{d[\mathrm{HPCo(OH_2)}]}{dt} = k_1[\mathrm{HPCo(OH_2)_2}] - k_{-1}[\mathrm{HPCo(OH_2)}] - k_2[\mathrm{HPCo(OH_2)}][L] = 0$$

$$[\mathrm{HPCo(OH_2)}] = \frac{k_1[\mathrm{HPCo(OH_2)_2}]}{k_{-1} + k_2[L]}$$

$$v = k_{obs}[\mathrm{HPCo(OH_2)_2}]$$

$$\boxed{k_{obs} = \frac{k_1 k_2[L]}{k_{-1} + k_2[L]}}$$

(Si la première étape est limitante : k_obs = k₁, indépendant de [L].)

### Q13
> [!INDICATION]
> Comparer [L]₀ et [HPCo(OH₂)₂]₀ : quel est le rapport, et que devient [L] au cours du temps ?

> [!INDICATION]
> Conséquence cinétique : pseudo-ordre par rapport à quel réactif, et comment obtient-on k_obs expérimentalement (spectrophotométrie, Beer–Lambert) ?

#### Solution
[L]₀/[complexe]₀ = 125 à 2500 : L en **grand excès**, [L] ≈ [L]₀ constant → pseudo-ordre 1 par rapport au complexe, v = k_obs[HPCo(OH₂)₂] avec k_obs fonction de [L]₀ ; le suivi spectrophotométrique (Beer–Lambert) donne k_obs pour chaque [L]₀.

> [!METHODE]
> Grand excès d'un réactif (rapport ≥ 100) → sa concentration est constante : on se ramène à un pseudo-ordre, et la constante apparente k_obs intègre [L]₀.

### Q14
> [!INDICATION]
> Le mécanisme I prévoit k_obs proportionnel à [L]₀ : quelle grandeur faut-il donc calculer et qui devrait être constante ?

> [!INDICATION]
> Calculer k_obs/[L]₀ pour chaque point du document 3 et conclure (tendance aux fortes [L]₀ ?).

#### Solution
Mécanisme I ⇒ k_obs/[L]₀ = k = constante. Or :

| $[L]_0$ (mol·L⁻¹) | $k_{obs}$ (s⁻¹) | $k_{obs}/[L]_0$ (L·mol⁻¹·s⁻¹) |
|---|---|---|
| 2,5×10⁻³ | 3,2 | 1280 |
| 4,1×10⁻³ | 5,5 | 1340 |
| 6,3×10⁻³ | 6,4 | 1020 |
| 1,25×10⁻² | 11,2 | 896 |
| 1,50×10⁻² | 13,8 | 920 |
| 2,50×10⁻² | 14,2 | 568 |
| 4,00×10⁻² | 12,4 | 310 |
| 5,00×10⁻² | 14,6 | 292 |

k_obs/[L]₀ varie d'un facteur ≈ 4,6 et chute aux fortes [L] (saturation ≈ 14 s⁻¹) :

$$\boxed{\text{incompatible avec le mécanisme I}}$$

### Q15
> [!INDICATION]
> Réécrire k_obs du mécanisme II et trouver son asymptote à haute [L]₀.

> [!INDICATION]
> Confronter cette asymptote aux dernières valeurs expérimentales du document 3 (palier).

#### Solution
k_obs = k₁k₂[L]/(k₋₁+k₂[L]) → k₁ quand [L] → ∞. Le palier observé est ≈ 14 s⁻¹ :

$$\boxed{k_1 \approx 14\ \mathrm{s^{-1}}}$$

(à basse [L]₀, pente k₁k₂/k₋₁ ≈ 1,3×10³ L·mol⁻¹·s⁻¹, cohérente avec la montée initiale.)

### Q16
> [!INDICATION]
> « Hydroformylation » = formylation + hydrogénation : quels réactifs s'additionnent sur l'alcène, et quel groupe fonctionnel apparaît ?

#### Solution
$$\mathrm{R{-}CH{=}CH_2 + CO + H_2 \longrightarrow R{-}CH_2{-}CH_2{-}CHO}$$

(aldéhyde linéaire ; le branché RCH(CH₃)CHO est le sous-produit.)

### Q17
> [!INDICATION]
> Le document 4 indique des complexes de Co +I (sauf Co₂(CO)₈, Co 0) : quel hydrure de cobalt carbonyle est le catalyseur actif, et comment le forme-t-on ?

#### Solution
Catalyseur : **HCo(CO)₄** (Co +I), formé in situ :

$$\mathrm{Co_2(CO)_8 + H_2 \rightleftharpoons 2\ HCo(CO)_4}$$

> [!METHODE]
> Dans un cycle catalytique, distinguer le **précurseur** (ici Co₂(CO)₈, Co 0) et l'espèce active (ici HCo(CO)₄, Co +I) ; le document 4 le précise (complexes à Co +I sauf Co₂(CO)₈).

### Q18
> [!INDICATION]
> Dans le cycle, l'insertion 1,2 est celle de l'alcène dans la liaison Co–H : quel complexe alkyle obtient-on (régiochimie anti-Markovnikov) ?

> [!INDICATION]
> L'insertion 1,1 est celle du CO dans la liaison Co–alkyle : quel complexe acyle obtient-on ?

#### Solution
Insertion 1,2 (alcène dans Co–H) → complexe **n-alkyle** :

$$\mathrm{(CO)_3Co{-}H + RCH{=}CH_2 \to (CO)_3Co{-}CH_2{-}CH_2R}$$

Insertion 1,1 (CO dans Co–alkyle) → complexe **acyle** :

$$\mathrm{(CO)_3Co{-}CH_2CH_2R + CO \to (CO)_3Co{-}C({=}O){-}CH_2CH_2R}$$

### Q19
> [!INDICATION]
> Addition oxydante de H₂ sur le complexe acyle (Co +I, 16 e⁻) : quels ligands s'ajoutent, quelle géométrie, quel nombre d'électrons ?

> [!INDICATION]
> Nombre d'oxydation : compter avec CO neutre (L), H hydrure (−1), acyle (−1) et la neutralité du complexe.

#### Solution
Intermédiaire : $\mathrm{(CO)_3Co(H)_2(C({=}O)R)}$, octaédrique 18 e⁻, puis élimination réductrice → aldéhyde + HCo(CO)₃. Bilan de charge :

$$\mathrm{n.o.(Co)} + 2\times(-1) + (-1) = 0$$

$$\boxed{\mathrm{n.o.(Co) = +III}}$$

> [!METHODE]
> Nombre d'oxydation en complexe : méthode des ligands L (neutres, 2 e⁻) et X (anioniques, 1 e⁻) ; n.o.(M) = charge du complexe − Σ charges des X.

### Q20
> [!INDICATION]
> Repérer dans le cycle les étapes d'échange de ligands : que se passe-t-il avant la coordination de l'alcène ?

> [!INDICATION]
> Un ligand part avant qu'un autre n'arrive : mécanisme dissociatif ou concerté ? (type I ou II du document 3 ?)

#### Solution
Dissociation d'un CO de HCo(CO)₄ (→ HCo(CO)₃, 16 e⁻) puis coordination de l'alcène (puis re-coordination d'un CO) : échange par dissociation préalable →

$$\boxed{\text{mécanisme de type II (dissociatif)}}$$

### Q21
> [!INDICATION]
> Polarités : comparer χ_C = 2,5 et χ_Co = 1,8 (liaison Co–C de l'alkyle) ; le doublet du CO libre (HOMO 5σ, sur C) en fait un donneur σ.

> [!INDICATION]
> Étape 4 : qui attaque qui entre CO et le complexe 16 e⁻ ? Étape 5 : qui attaque le carbone du CO coordiné ?

#### Solution
χ_C > χ_Co → C de l'alkyle ^δ− (nucléophile). Étape 4 : CO (doublet donneur) se fixe sur le complexe insaturé 16 e⁻ (accepteur) → CO **nucléophile**. Étape 5 : l'alkyle nucléophile attaque le carbone du CO coordiné → CO coordiné **électrophile**. **Conclusion** : la coordination inverse la réactivité de CO (activation, qui permet l'insertion 1,1).

### Q22
> [!INDICATION]
> Quelles orbitales de CO sont vacantes et accessibles (voir les niveaux d'énergie du document 5) ? Avec quelles orbitales du Co (3d, E = −7,54 eV) se recouvrent-elles ?

#### Solution
CO possède des orbitales π* (2π) vacantes ; les 3d remplies du Co s'y recouvrent → liaison π de rétrodonation M→L en plus de la σ L→M (document 5 : orbitale liante M–L occupée, antiliante vacante). CO est **π-accepteur**.

### Q23
> [!INDICATION]
> Quel effet a le peuplement de π*(CO) sur la liaison C≡O et sur le caractère électrophile du carbone ? (analogie avec un carbonyle organique)

#### Solution
La rétrodonation affaiblit C≡O (ordre de liaison ↓) et rend le carbone de CO électrophile (analogie C=O organique) : l'alkyle nucléophile l'attaque (insertion 1,1). La rétrodonation **active le CO coordiné**.

#### Compléments de cours — Partie II (cinétique de coordination, catalyse au cobalt, liaison M–CO)

**Mécanismes de substitution de ligands.** Type SN2 (concerté, v ∝ [complexe][L]) et SN1/dissociatif (intermédiaire, AEQS : k_obs = k₁k₂[L]/(k₋₁+k₂[L]), saturant à haute [L] : k_obs → k₁). Test expérimental : k_obs/[L] constant (SN2) ou non (dissociatif). Grand excès de ligand → pseudo-ordre 1.

**Hydroformylation au cobalt.** HCo(CO)₄ (précurseur Co₂(CO)₈ + H₂) ; cycle : dissociation de CO (16 e⁻) → coordination de l'alcène → insertion 1,2 (alkyle linéaire) → coordination de CO → insertion 1,1 (acyle) → addition oxydante de H₂ (intermédiaire Co(III) dihydrure-acyle, 18 e⁻) → élimination réductrice (aldéhyde). L'échange CO/alcène est dissociatif (type II).

**Liaison métal–carbonyle.** CO = σ-donneur (doublet 5σ sur C) et π-accepteur (π* vides) ; effet synergique : la rétrodonation M→π* renforce M–C, affaiblit C≡O, et rend le C de CO électrophile (attaque par les nucléophiles, insertion). Électronégativités : χ_C = 2,5 > χ_Co = 1,8 (alkyle nucléophile), χ_H = 2,1 > χ_Co (hydrure).

## Problème 2 — L'haplophytine · Partie I — Extraction et isolement (Q24–Q31)

**Rappel de cours** : amphotère = à la fois acide et basique (ex. acides aminés) ; extraction L/L (solubilité des formes ionisées dans l'eau, de la forme neutre dans CHCl₃) ; pouvoir rotatoire [α] (raie D du Na, 589 nm, 25 °C) ≠ 0 → molécule chirale ; recristallisation = dissolution à chaud dans un bon solvant + précipitation à froid (mauvais solvant) ; UV : transitions π→π* (chromophores conjugués) ; IR : ν(O–H)/ν(N–H) vers 3 700–3 000 cm⁻¹, ν(C=O) vers 1 850–1 620 cm⁻¹.

### Q24
> [!INDICATION]
> Soluble en milieu acide ET en milieu basique : quelles fonctions de la molécule (azotes, OH) réagissent avec H₃O⁺ et avec OH⁻ ?

> [!INDICATION]
> Quelles formes (charges) obtient-on, et pourquoi sont-elles hydrosolubles alors que la forme neutre ne l'est pas ?

#### Solution
Sites basiques (amines) protonés en acide → ammonium hydrosoluble ; sites acides (OH/NH) déprotonés en base → anion hydrosoluble ; forme neutre non chargée → insoluble dans l'eau.

$$\boxed{\text{amphotère (ampholyte)}}$$

> [!PIEGE]
> « Soluble en acide et en base » ne signifie pas soluble dans l'eau neutre : c'est la forme **neutre** (non ionisée) qui est insoluble dans l'eau et soluble dans les solvants organiques.

### Q25
> [!INDICATION]
> CO₂ solide + eau : quel acide faible se forme, quel couple tampon apparaît (pKa ≈ 6,4) ?

> [!INDICATION]
> Pourquoi pH 8 (et pas un acide fort) : que devient l'haplophytine à pH 8 ?

#### Solution
CO₂ + H₂O ⇌ H₂CO₃ ⇌ HCO₃⁻ + H⁺ : acidification **douce et tamponnée** jusqu'à pH ≈ 8, sans risque d'excès d'acide ; à pH 8, l'haplophytine repasse sous forme neutre (précipite) et est extraite au CHCl₃. Le CO₂ solide se sublime (pas d'eau liquide ajoutée).

### Q26
> [!INDICATION]
> Suivre l'haplophytine étape par étape dans le protocole du document 6 : après lavage acide, où est-elle (forme protonée) ? Après ajustement à pH 8 et extraction CHCl₃ ? Après lavage NaOH ? Après nouvel ajustement à pH 8 ?

> [!INDICATION]
> Présenter le résultat sous forme de tableau (étape / phase / forme).

#### Solution

| Étape | Phase | Forme |
|---|---|---|
| Lavage de l'extrait CHCl₃ par HCl 2 mol·L⁻¹ | aqueuse acide | protonée (ammonium) |
| pH 8 (Na₂CO₃) + extraction CHCl₃ | organique (CHCl₃) | neutre |
| Lavage NaOH aqueux | aqueuse basique | déprotonée (anion Na⁺) |
| pH 8 (carboglace + HCl) + extraction CHCl₃ | organique (CHCl₃) | neutre |
| Concentration (≈ 5 mL) | organique (CHCl₃, 5 mL) | neutre |

### Q27
> [!INDICATION]
> Décomposer la notation [α]²⁵_D : que signifient [α], l'exposant 25, l'indice D, le signe +, et la mention entre parenthèses ?

> [!INDICATION]
> [α] ≠ 0 : quelle propriété de la molécule, et quel lien avec les centres stéréogènes de l'haplophytine ?

#### Solution
[α] = pouvoir rotatoire spécifique ; 25 = 25 °C ; D = raie D du Na (589 nm) ; +109° = dextrogyre ; (1–3 % chloroforme) = concentration dans le solvant CHCl₃. [α] ≠ 0 → molécule **chirale** : cohérent avec les 6 centres stéréogènes (dont 5 quaternaires) de l'haplophytine (échantillon énantiopur, optiquement actif).

### Q28
> [!INDICATION]
> Relire les solubilités du document 6 (très soluble dans CHCl₃ ; peu soluble dans EtOH 95 %, acétone) : quel rôle joue chaque solvant de recristallisation (bon solvant à chaud / mauvais solvant à froid) ?

#### Solution
Le couple éthanol–chloroforme est un couple **bon solvant (CHCl₃) / mauvais solvant (EtOH)** : dissolution à chaud dans CHCl₃, cristallisation par refroidissement lent (1 mois) et ajout d'EtOH/acétone qui abaisse la solubilité. Choix justifié a posteriori par le profil de solubilité donné.

### Q29
> [!INDICATION]
> Quel montage chauffe un solvant à l'ébullition sans perdre de vapeurs ? Quels accessoires pour la filtration des cristaux ?

#### Solution
Montage à reflux (ballon + réfrigérant à eau + chauffe-ballon) ; dissolution à chaud du solide dans le minimum de solvant ; refroidissement lent ; filtration sur Büchner, lavage au solvant froid, séchage.

```text
     réfrigérant à eau
     ┌──────────────┐
     │  ↑ vapeurs   │
     │  ↓ condensat │
     └──────┬───────┘
            │
     ┌──────┴───────┐
     │    ballon    │
     └──────────────┘
       chauffe-ballon
```

### Q30
> [!INDICATION]
> Quelle transition électronique est mise en jeu en spectroscopie UV ? Quelles structures de la molécule abaissent l'écart HOMO–LUMO dans l'UV ?

#### Solution
Transitions **π → π*** (et n → π*). L'haplophytine absorbe à 220 et 265 nm grâce à ses **chromophores conjugués** (C=C et C=O conjugués) : transitions permises, intenses (E¹%₁cm = 580 à 220 nm).

### Q31
> [!INDICATION]
> Quelles vibrations d'élongation manquent dans la zone 3 700–3 000 cm⁻¹, et que conclut-on ?

> [!INDICATION]
> Que représente la zone 1 850–1 620 cm⁻¹, et pourquoi une absorption « complexe » suggère-t-elle deux carbonyles ?

#### Solution
Zone 3 700–3 000 cm⁻¹ = ν(O–H) et ν(N–H) : absence totale → pas de OH ni NH. Zone 1 850–1 620 cm⁻¹ = ν(C=O) : absorption complexe → plusieurs C=O d'environnements différents → « probablement **deux groupes carbonyles** ».

#### Compléments de cours — Partie I du problème 2 (extraction, spectroscopies)

**Caractère amphotère et extractions L/L.** Une molécule amphotère possède des sites acides et basiques ; les formes ionisées (ammonium en acide, carboxylate/alcoolate en base) sont hydrosolubles, la forme neutre est soluble dans les solvants organiques (CHCl₃). Le protocole de Snyder enchaîne : HCl (protonation → phase aqueuse), ajustement à pH 8 (forme neutre → CHCl₃), NaOH (déprotonation → phase aqueuse), ajustement à pH 8 (forme neutre → CHCl₃).

**Pouvoir rotatoire.** [α]_λ^T = α/(l·c) ; raie D du sodium (589 nm) ; [α] ≠ 0 caractérise une molécule chirale (ici 6 centres stéréogènes, molécule dissymétrique).

**Recristallisation.** Dissolution à chaud dans un bon solvant, précipitation par refroidissement et/ou ajout d'un mauvais solvant ; montage à reflux ; filtration sur Büchner. Choix du couple solvant/non-solvant guidé par les solubilités (doc 6 : très soluble CHCl₃, peu soluble EtOH/acétone).

**Spectroscopies.** UV : transitions π→π* de chromophores conjugués (C=C, C=O conjugués). IR : ν(O–H)/ν(N–H) vers 3 700–3 000 cm⁻¹ (absence = pas de OH/NH) ; ν(C=O) vers 1 850–1 620 cm⁻¹ (bande complexe = plusieurs carbonyles).

## Problème 2 — L'haplophytine · Partie II — Synthèse totale (Q32–Q50)

**Rappel de cours** : thioester = analogue soufré d'un ester (S et O, même groupe 16). Auxiliaire chiral : imine chirale, addition diastéréosélective, puis hydrolyse. Réaction de Mannich : aldéhyde + amine + composé à H acide → β-aminocarbonylé. Organométalliques : R–Zn moins basique que R–Mg (chimiosélectivité, tolère les esters) ; les fonctions à H acide (NH₂, OH) détruisent les organométalliques (quench acido-basique) → protection. Mésylate OMs = excellent groupe partant. PCC = oxydation ménagée anhydre alcool → aldéhyde (vérification IR/RMN/2,4-DNPH). CIP : priorités par Z, groupe 4 à l'arrière, sens 1→2→3 = R/S.

### Q32
> [!INDICATION]
> Écrire les formules du thioacrylate d'éthyle et de l'acrylate d'éthyle : que change-t-on ?

> [!INDICATION]
> Où se trouvent O et S dans le tableau périodique (même groupe ? mêmes électrons de valence ?) ?

#### Solution
Thioacrylate : $\mathrm{CH_2{=}CH{-}C({=}O){-}SEt}$ ; acrylate : $\mathrm{CH_2{=}CH{-}C({=}O){-}OEt}$. On remplace O par S (thioester). O et S : **groupe 16** (chalcogènes), 6 e⁻ de valence, deux liaisons ; S sous O (rayon plus grand, χ un peu plus faible) mais mêmes liaisons ; squelette conjugué C=C–C=O conservé.

> [!METHODE]
> « Analogue soufré » = remplacement de O par S, son voisin de colonne dans le tableau périodique : même nombre d'électrons de valence, mêmes liaisons possibles (thioéther, thioester, thiol…).

### Q33
> [!INDICATION]
> Quel est le composé 3 (aldéhyde 2 + (S)-1-phényléthylamine) ? Quel type de réaction ajoute un composé à H acide (le thioacrylate) sur une imine, avec formation d'une liaison C–C en α de l'azote ?

#### Solution
3 = **imine chirale**. L'addition du thioacrylate sur cette imine est une **réaction de Mannich** (variante thia-Mannich) :

$$\boxed{\text{réaction de Mannich}}$$

### Q34
> [!INDICATION]
> Rappeler la méthode CIP : priorités des 4 substituants du C* (Z décroissant, règle des séquences), groupe 4 à l'arrière, sens 1→2→3.

> [!INDICATION]
> La configuration du centre créé est fixée par l'auxiliaire (S) (addition diastéréosélective) ; lire le descripteur sur la structure de 5 du document 7.

#### Solution
Méthode CIP : classer les substituants du C* de 5 par priorité décroissante ; orienter le groupe 4 vers l'arrière ; 1→2→3 horaire = **R**, trigonométrique = **S**. La configuration absolue est celle induite par l'auxiliaire (S) lors de l'addition diastéréosélective (Q35–Q36) ; le descripteur exact se lit sur la structure de 5 (document 7, figure non OCRisée — limite signalée dans la revue).

### Q35
> [!INDICATION]
> Sans l'amine, le thioacrylate réagirait directement sur quel groupe de 2 (aldéhyde), par quelle addition (1,2) ?

> [!INDICATION]
> Et le nouveau centre stéréogène serait formé comment (présence ou non d'induction asymétrique) ?

#### Solution
Addition 1,2 du thioacrylate sur l'aldéhyde 2 → **β-hydroxy thioester**, mais sans auxiliaire chiral : centre formé **sans induction asymétrique** → produit **racémique**.

### Q36
> [!INDICATION]
> Quel rôle joue la (S)-1-phényléthylamine dans la séquence 2 → 3 → 4 (imine chirale, face masquée) ?

> [!INDICATION]
> Que devient l'auxiliaire après hydrolyse acide (H₃O⁺, passage à 5) ?

#### Solution
**Auxiliaire chiral** : l'imine 3 est chirale ; l'addition du thioacrylate a lieu préférentiellement sur une face (l'autre masquée par Ph/Me) → adduit 4 diastéréoenrichi ; l'hydrolyse acide élimine l'auxiliaire → 5 **énantiomériquement enrichi**. Intérêt : contrôle de la configuration absolue du centre créé.

### Q37
> [!INDICATION]
> 5 possède un centre de configuration fixée ; les deux isomères de 6 diffèrent par combien de centres ?

> [!INDICATION]
> Deux molécules chirales différant par la configuration d'un seul centre (les autres identiques) : énantiomères ou diastéréoisomères ?

#### Solution
Un seul centre inversé, les autres (celui de 5) identiques → **diastéréoisomères (épimères)**, pas des énantiomères.

$$\boxed{\text{diastéréoisomères (épimères)}}$$

### Q38
> [!INDICATION]
> Polarités : C–OMs (dans 7) et C–Zn (dans l'organozincique) — qui est électrophile, qui est nucléophile, quels sites exacts ?

> [!INDICATION]
> Mécanisme : attaque SN2, départ de quel groupe ?

#### Solution
Électrophile = 7 au **carbone du mésylate** (C^δ+–OMs, OMs⁻ groupe partant) ; nucléophile = organozincique au **carbone lié à Zn** (C^δ−–Zn^δ+). Attaque SN2 → liaison C–C (8), départ de OMs⁻.

### Q39
> [!INDICATION]
> Un organozincique est un carbanion : que font les protons N–H d'une amine primaire (acidité) sur ce carbanion ?

> [!INDICATION]
> Quelle réaction acido-basique en résulte, et que devient le réactif ? Pourquoi protéger l'amine (Gp) ?

#### Solution
Les N–H de l'amine primaire protonent le carbanion : R–Zn + NH₂ → R–H + amidure de Zn → **destruction de l'organozincique** ; de plus l'amine libre N-alkylerait 7. Gp (sans N–H acide) supprime ces protons acides.

> [!PIEGE]
> Toute fonction à proton acide (OH, NH₂) est incompatible avec un organométallique basique : elle le « quench » (protonation). D'où les protections (Gp) et la mésylation des OH (Q46).

### Q40
> [!INDICATION]
> Quelles autres fonctions électrophiles de 7 (ester, thioester, amine protégée) pourraient réagir : pourquoi l'organozincique ne les attaque-t-il pas (comparer C–Zn et C–Mg) ?

#### Solution
L'organozincique ne réagit qu'avec le mésylate : la liaison C–Zn, moins polarisée/moins basique que C–Mg, **n'attaque pas les carbonyles d'ester/thioester** → couplage uniquement au site mésylé : **chimiosélectif**.

### Q41
> [!INDICATION]
> Schéma : RMgX attaque le carbonyle de l'ester → intermédiaire tétraédrique → départ de ⁻OR″ : quel produit (cétone), et avec un excès de RMgX ?

> [!INDICATION]
> Deuxième intérêt de l'organozincique : que devient l'ester CO₂Et de 7 (le magnésien l'aurait-il attaqué ?) ?

#### Solution
$$\mathrm{RMgX + R'{-}C({=}O){-}OR'' \to R'{-}C(R)(OMgX){-}OR'' \to R'{-}C({=}O){-}R + Mg(OR'')X}$$

(1 eq → cétone ; excès → alcool tertiaire.) L'organozincique n'attaque pas l'ester de 7 : l'ester est **préservé** (pas de double addition), d'où la chimiosélectivité.

### Q42
> [!INDICATION]
> D'après le document 7, quelle fonction de 8 disparaît dans 9 (comparer les formules) : thioester SEt → ?

> [!INDICATION]
> Proposer un réactif d'hydrolyse (base aqueuse) et les conditions (chauffage), puis l'acidification.

#### Solution
Passage 8 → 9 = **hydrolyse du thioester** en acide carboxylique : réactif NaOH (ou LiOH) aqueux, chauffage ; acidification (H₃O⁺) en fin de réaction.

### Q43
> [!INDICATION]
> Pour chauffer un milieu réactionnel longtemps à l'ébullition sans perte de vapeurs, quel montage standard (ballon + ?) ?

> [!INDICATION]
> Quel est l'intérêt : température, durée, complétude.

#### Solution
**Montage à reflux** (ballon + réfrigérant à eau + chauffe-ballon) : chauffer à l'ébullition du solvant sans perdre de vapeurs (condensées et renvoyées), T constante, réaction menée à complétude.

```text
     réfrigérant à eau
     ┌──────────────┐
     └──────┬───────┘
            │
     ┌──────┴───────┐
     │    ballon    │
     └──────────────┘
       chauffe-ballon
```

### Q44
> [!INDICATION]
> Mécanisme générique de l'hydrolyse basique d'un thioester R–C(=O)–SR′ : attaque de HO⁻ sur C=O, intermédiaire tétraédrique, départ de quel groupe ?

#### Solution
$$\mathrm{HO^- + R{-}C({=}O){-}SR' \to R{-}C(OH)(O^-){-}SR' \to R{-}CO_2^- + {}^-SR' \to R{-}CO_2H}$$

(addition-élimination, intermédiaire tétraédrique, thiolate ⁻SR′ bon groupe partant.)

### Q45
> [!INDICATION]
> 9 → 10 avec la base B : la base déprotonne un site nucléophile qui attaque intramoléculairement un carbone électrophile de la même molécule : quel type de réaction (famille) ?

#### Solution
**Cyclisation intramoléculaire** par substitution nucléophile intramoléculaire (SN2) :

$$\boxed{\text{famille des substitutions nucléophiles intramoléculaires (formation de cycle)}}$$

### Q46
> [!INDICATION]
> Pourquoi transformer OH en OMs avant le couplage (Q38) : OMs groupe partant, et le proton acide O–H ?

#### Solution
Deux intérêts : (1) **OMs⁻ excellent groupe partant** → SN2 par l'organozincique possible (OH ne partirait pas) ; (2) **masquage du O–H acide**, qui sinon détruirait l'organométallique (quench, cf. Q39).

### Q47
> [!INDICATION]
> MesSO₂Cl + alcool libère HCl : quel rôle de la pyridine (base) ? Et la catalyse nucléophile (N-mésylpyridinium) ?

#### Solution
La pyridine est une **base** : elle capte le HCl formé (déplace l'équilibre, protège les fonctions sensibles), facilite la déprotonation de l'alcool, et catalyse la mésylation (N-mésylpyridinium).

> [!PIEGE]
> Pyridine = base organique usuelle en mésylation/acylation : ne pas oublier son rôle de **piège à HCl** (sinon l'acide formé dégraderait les substrats sensibles et déplacerait l'équilibre en arrière).

### Q48
> [!INDICATION]
> 11 possède plusieurs sites réactifs (OH, éventuellement N–H) : lequel réagit sélectivement avec MesSO₂Cl, et pourquoi (stérisme) ?

> [!INDICATION]
> Cohérence : l'autre OH subsiste (oxydé par le PCC en 12→13).

#### Solution
Mésylation sélective du site **le moins encombré** (alcool primaire plutôt que secondaire) : contrôle **stérique** ; l'autre OH reste libre puis est oxydé (Q49–Q50). (Site exact sur le document 7, image non OCRisée.)

### Q49
> [!INDICATION]
> 12 → 13 au PCC : quelle transformation subit un alcool avec un oxydant ?

#### Solution
**Oxydation ménagée d'un alcool en aldéhyde** (ou cétone) :

$$\boxed{\text{oxydation (oxydoréduction) alcool → aldéhyde/cétone}}$$

### Q50
> [!INDICATION]
> Pourquoi le PCC (milieu anhydre, CH₂Cl₂) oxyde-t-il l'alcool primaire en aldéhyde sans suroxydation en acide (rôle de l'absence d'eau) ?

> [!INDICATION]
> Comment vérifier l'obtention de 13 : quelles bandes en IR, quel signal en RMN ¹H, quel test chimique classique (2,4-DNPH) ?

#### Solution
PCC = oxydant doux **anhydre** : alcool primaire → aldéhyde, pas d'hydrate (pas d'eau) donc pas de suroxydation en acide ; tolère les autres fonctions (OMs, ester, carbamate). Vérification : IR (disparition ν(O–H) 3 200–3 600 cm⁻¹ ; apparition ν(C=O) ≈ 1 730 cm⁻¹ et C–H aldéhyde 2 700–2 850 cm⁻¹), RMN ¹H (H–CHO ≈ 9–10 ppm), test à la **2,4-DNPH** (précipité orangé).

#### Compléments de cours — Partie II du problème 2 (synthèse organique)

**Thioesters.** S et O (groupe 16) forment des analogues : thioester R–C(=O)–SR′ vs ester R–C(=O)–OR′ ; thioacrylate CH₂=CH–C(=O)–SEt = analogue soufré de l'acrylate, même conjugaison α,β.

**Auxiliaire chiral et Mannich.** Imine chirale (aldéhyde + (S)-1-phényléthylamine) ; addition diastéréosélective du thioacrylate (réaction de Mannich) sur une face de l'imine → adduit énantioenrichi après hydrolyse acide. Sans auxiliaire : produit racémique. Deux isomères différant d'un seul centre en présence d'un centre fixé = diastéréoisomères (épimères).

**Organométalliques.** R–Zn (organozincique) : nucléophile au carbone lié à Zn, mais moins basique que R–Mg → chimiosélectif (ne touche pas aux esters/thioesters ; SN2 sur les halogénures/mésylates). Fonctions à H acide (OH, NH₂) incompatibles (quench acido-basique) → protections (Gp) et mésylation (OMs = bon groupe partant, masque O–H). RMgX + ester → cétone (1 eq) puis alcool tertiaire (excès).

**Fonctionnalisations.** Mésylation (MesSO₂Cl/pyridine, base qui capte HCl, régiosélectivité stérique : site le moins encombré) ; hydrolyse de thioester (reflux, addition-élimination) ; cyclisation intramoléculaire (base B, SN2) ; PCC (anhydre) : alcool → aldéhyde sans suroxydation (vérification IR/RMN ¹H/2,4-DNPH).

## Bilan

**Méthodes à retenir** :

- Cristallographie/masse volumique : comptage par maille, ρ = M/(N_A·V) (Q1–Q2).
- Thermochimie : Δ_rH°, Δ_rS° (grandeurs de formation), K° = exp(−Δ_rG°/RT) à T quelconque (Ellingham), van't Hoff (Q4–Q5), Le Chatelier (Δν_gaz = 0 → P sans effet d'équilibre, Q6), catalyseur sans effet sur K° (Q7).
- Distillation binaire : courbe d'équilibre (x, y) à partir de T_e/T_r, α, Fenske/McCabe–Thiele (Q8–Q10).
- Cinétique de coordination : SN2 vs SN1/dissociatif, AEQS, k_obs = k₁k₂[L]/(k₋₁+k₂[L]), test k_obs/[L], palier → k₁, grand excès de ligand (Q11–Q15).
- Catalyse au Co : cycle de l'hydroformylation (HCo(CO)₄, insertions 1,2/1,1, addition oxydante/élimination réductrice, n.o. Co(III)), échange de ligands dissociatif, CO π-accepteur et activé par coordination (Q16–Q23).
- Extraction L/L d'un amphotère, carboglace (tampon pH 8), [α]_D, recristallisation, UV (π→π*) et IR (ν O–H/N–H, ν C=O) (Q24–Q31).
- Synthèse : thioester, Mannich, auxiliaire chiral (diastéréosélectivité), diastéréoisomérie, organozincique chimiosélectif (protection des H acides), OMs, hydrolyse (reflux), cyclisation intramoléculaire, mésylation (pyridine), PCC (Q32–Q50).

**Pré-requis à revoir** : comptage cristallin, thermochimie (K°, van't Hoff, Le Chatelier), distillation (McCabe–Thiele, Fenske), cinétique formelle (AEQS, mécanismes SN1/SN2), chimie de coordination (n.o., ligands L/X, rétrodonation π), techniques de séparation (extraction L/L, recristallisation), spectroscopies UV/IR, chimie organique de synthèse (Mannich, organométalliques, protections, oxydations sélectives).

**Questions classiques transposables** : Q4 (K° à T fixée), Q9–Q10 (lecture de courbes T_e/T_r, Fenske), Q12–Q15 (loi de vitesse à deux étapes, AEQS), Q18–Q20 (cycle catalytique, insertions, n.o.), Q24–Q26 (amphotère, extractions), Q33–Q41 (Mannich asymétrique, organozincique), Q46–Q50 (mésylation, PCC).

**Limites** : les figures 1–3 et les schémas des documents 1, 4, 5 et 7 sont des images non OCRisées ; pour les questions qui s'y appuient (notamment Q1, Q10, Q18, Q22, Q33–Q50), la méthode est donnée et la réponse déductible du texte, sans aucune valeur graphique inventée — le détail est dans la revue.
