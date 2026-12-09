# CCINP PC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2022 (PC3C, **durée 4 h**, calculatrices autorisées, deux problèmes indépendants, données en fin de chaque problème). **50 questions** au total (Q1–Q50) :

- **Problème 1 — Le dioxyde de carbone** (Q1–Q25), en quatre parties : (1) datation au carbone 14 — cinétique nucléaire, période, âge de la grotte Chauvet (Q1–Q4) ; (2) structure électronique de CO₂ par la **méthode des fragments** — OA du carbone, OM du fragment O₂ « étiré », symétries, diagramme π, orbitales frontalières et formation de H₂CO₃ (Q5–Q10) ; (3) **stockage océanique** — équilibre hétérogène gaz/solution, solubilité, loi de Van't Hoff, relargage au NaCl, effet du pH, diagramme d'état du CO₂, injection en profondeur (Q11–Q21) ; (4) **stockage géologique et minéralisation** — ions silicatés, diagramme binaire diopside/anorthite, courbes d'analyse thermique, constante d'équilibre de la carbonatation (Q22–Q25) ;
- **Problème 2 — Synthèse d'analogues du péloruside A** (Q26–Q50), en deux parties : (1) rétrosynthèse — trois coupures ①②③, dont une métathèse cyclisante avec dégagement d'éthène (Q26–Q29) ; (2) synthèse des fragments — organomagnésien allylique, orthoformiate, époxydation au m-CPBA, RMN ¹H, lavages redox, recyclage d'une bromohydrine, stéréochimie et résolution cinétique (catalyseur de Jacobsen), estérification au DCC/DMAP et mesure d'excès énantiomérique, protections silylées TBS/TBDPS, hydrolyse d'acétal en aldéhyde, aldolisation, cyclisation en dihydropyrane via cations oxonium/oxocarbénium et orbitales frontalières, procédé Wacker (Q30–Q50).

**Difficulté et gestion du temps** : 4 h pour 50 questions, soit ~5 min par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul rapide rapportent vite et sûrement : Q1–Q4 (datation), Q13, Q17, Q21, Q25 (chiffres clés à calculer posément). Les questions de cours se rédigent directement : Q5–Q8 (OA/OM), Q11–Q12 (interactions, potentiels chimiques), Q22 (Lewis). Le problème 2 est très guidé par les données spectrales (RMN ¹H, IR) et les tableaux fournis (pKa, E°, orbitales frontalières) : les utiliser explicitement. **Questions abordables à ne pas laisser passer** : Q2–Q4, Q9–Q10, Q14, Q17, Q25, Q31–Q35, Q43–Q47, Q49. **Pièges** : unités (µg, bar, m³, kJ/mol), coefficients stœchiométriques (2 SiO₂ en Q25), variance dans le diagramme binaire (Q24), sens de l'attaque nucléophile (Q10, Q46).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (1 à 18) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1, partie 1 — Le carbone 14C

**Rappel de cours** : une désintégration radioactive est une cinétique d'ordre 1 : $\frac{dN}{dt} = -\lambda N$, d'où $N(t) = N_0 e^{-\lambda t}$. L'activité est $A = -\frac{dN}{dt} = \lambda N$, donc $A(t) = A_0 e^{-\lambda t}$ avec $A_0 = \lambda N_0$. La période (temps de demi-vie) T vérifie $N(T) = N_0/2$, d'où $T = \ln 2/\lambda$. Pour dater un échantillon : $t = \frac{T}{\ln 2}\ln\frac{A_0}{A(t)}$.

### Q1
> [!INDICATION]
> Le numéro atomique du carbone est Z = 6 ; le nombre de masse de l'isotope 14 est A = 14.

> [!INDICATION]
> Un noyau contient Z protons et A − Z neutrons ; l'atome neutre contient Z électrons.

#### Solution
Le noyau du carbone 14 contient **6 protons** et **A − Z = 14 − 6 = 8 neutrons** :

$$\boxed{\text{6 protons, 8 neutrons}}$$

(L'atome neutre possède en outre 6 électrons.)

### Q2
> [!INDICATION]
> La désintégration suit une cinétique d'ordre 1 : écrire $\frac{dN}{dt} = -\lambda N$ et résoudre cette équation différentielle.

> [!INDICATION]
> L'activité est définie par $A = -\frac{dN}{dt}$ ; l'exprimer avec la solution N(t) trouvée.

#### Solution
$$\frac{dN}{dt} = -\lambda N \ \Rightarrow\ N(t) = N_0 e^{-\lambda t}$$

$$A(t) = -\frac{dN}{dt} = \lambda N(t)$$

$$\boxed{N(t) = N_0 e^{-\lambda t} \quad\text{et}\quad A(t) = A_0\, e^{-\lambda t},\ \ A_0 = \lambda N_0}$$

### Q3
> [!INDICATION]
> « Période » = durée au bout de laquelle il reste la moitié des noyaux : poser N(T) = N₀/2 dans la loi de Q2.

#### Solution
$$N(T) = N_0 e^{-\lambda T} = \frac{N_0}{2} \ \Rightarrow\ e^{-\lambda T} = \frac{1}{2}$$

$$\boxed{T = \frac{\ln 2}{\lambda}}$$

### Q4
> [!INDICATION]
> Ramener l'activité actuelle (13,6 désintégrations min⁻¹ par gramme de carbone) à la masse de l'échantillon (10 µg = 10⁻⁵ g) pour obtenir A₀.

> [!INDICATION]
> Inverser A(t) = A₀ e^(−λt) avec T = ln2/λ : t = (T/ln2)·ln(A₀/A).

> [!INDICATION]
> Pour les critiques, observer la figure 1 : Δ¹⁴C est-il constant au cours du temps ? Quelles en sont les causes (production de ¹⁴C, échanges océan/atmosphère) ? Autres limites : contamination, fractionnement isotopique, masse de l'échantillon.

#### Solution
$A_0 = 13{,}6 \times 10^{-5} = 1{,}36\times10^{-4}\ \text{min}^{-1}$ et $A(t) = 0{,}25\times10^{-5} = 2{,}5\times10^{-6}\ \text{min}^{-1}$ :

$$t = \frac{5730}{\ln 2}\ln\frac{1{,}36\times10^{-4}}{2{,}5\times10^{-6}} = \frac{5730}{0{,}693}\ln(54{,}4)$$

$$\boxed{t \approx 3{,}3\times10^{4}\ \text{ans} \approx 33\,000\ \text{ans}}$$

**Critiques** : la méthode suppose A₀ = activité actuelle du carbone vivant. Or la figure 1 (image non OCRisée) montre que **Δ¹⁴C a varié au cours du temps** (oscillations de la production de ¹⁴C dans la haute atmosphère — flux de rayonnement cosmique, activité solaire, champ magnétique terrestre — et des échanges océan/atmosphère) : la teneur initiale en ¹⁴C n'est pas constante, l'âge brut est à corriger par une **courbe d'étalonnage**. S'y ajoutent : contamination de l'échantillon (carbone récent ou « mort »), fractionnement isotopique lors de la photosynthèse, et la très faible masse prélevée (10 µg), qui amplifie toute contamination.

> [!METHODE]
> Datation radioactive : exprimer A₀ à partir de l'activité massique actuelle et de la masse de l'échantillon, puis inverser la loi de décroissance avec T = ln2/λ ; toujours discuter l'hypothèse A₀ constante.

#### Compléments de cours — Cinétique nucléaire

**Loi de décroissance radioactive.** Pour un radionucléide, $\frac{dN}{dt} = -\lambda N$ (processus du premier ordre, sans mémoire) : $N(t) = N_0 e^{-\lambda t}$. L'activité $A(t) = -\frac{dN}{dt} = \lambda N(t)$ décroît comme N. La période T = ln2/λ est le temps au bout duquel la moitié des noyaux a disparu ; l'âge d'un échantillon se déduit de $t = \frac{T}{\ln 2}\ln\frac{A_0}{A}$.

**Validité de la datation au ¹⁴C.** Elle repose sur l'hypothèse que l'activité spécifique initiale A₀ (par gramme de carbone) est la même que l'actuelle (13,6 min⁻¹·g⁻¹). La courbe de Δ¹⁴C en fonction du temps (figure 1) montre des oscillations : la production de ¹⁴C varie (modulation du flux cosmique par le champ magnétique terrestre et l'activité solaire) et les échanges avec les océans tamponnent le réservoir atmosphérique. Il faut donc **calibrer** les âges ¹⁴C par des méthodes indépendantes (dendrochronologie, sédiments, coraux). Les effets de fractionnement isotopique (la photosynthèse enrichit légèrement en ¹²C) et les contaminations (carbone récent : effet « bombe » ; carbone fossile : effet « réservoir ») déplacent aussi l'âge apparent.

## Problème 1, partie 2 — Structure électronique du CO₂

**Rappel de cours** : méthode des fragments — on fragmente la molécule (ici CO₂ en C + O₂ « étiré » d'axe Oz), on construit les OM du fragment, puis on combine les orbitales de **même symétrie** (mêmes caractères s/a sous chaque plan de symétrie). Une OM liante est stabilisée par rapport aux OA parentes, une antiliante (*) est déstabilisée et comporte un plan nodal supplémentaire entre les atomes ; une OM π a un plan nodal contenant l'axe internucléaire. Nombres quantiques d'une OA : n, l, m_l.

### Q5
> [!INDICATION]
> Configuration électronique du carbone (Z = 6) : quelles OA pour n = 2 ?

> [!INDICATION]
> Nombres quantiques de chaque OA de valence : n, l, m_l (et m_s = ±1/2). Énergies du tableau 1.

#### Solution
Configuration $1s^2 2s^2 2p^2$ ; OA de valence :

- **2s** : $n = 2$, $l = 0$, $m_l = 0$ ; énergie −19,3 eV ; allure sphérique ;
- **2p** : $n = 2$, $l = 1$, $m_l \in \{-1, 0, +1\}$ (2px, 2py, 2pz) ; énergie −11,7 eV ; allures en haltères selon x, y, z.

### Q6
> [!INDICATION]
> Fragment O₂ étiré, axe Oz, sans interaction s–p : les deux 2s donnent σ et σ* ; les 2pz (axiales) donnent σ, les 2px/2py (latérales) donnent π (×2) et π* (×2), les 2pz donnent aussi σ*. Ranger selon les énergies du tableau 2.

> [!INDICATION]
> Caractère liant/antiliant : liant = recouvrement constructif (pas de plan nodal entre les atomes) ; * = plan nodal supplémentaire entre les atomes ; π = un plan nodal contenant l'axe.

#### Solution
| OM | Énergie (eV) | Dégénérescence | Caractère |
|---|---|---|---|
| σ(2s) | −34,2 | 1 | liant |
| σ*(2s) | −33,0 | 1 | antiliant |
| σ(2p) | −18,5 | 1 | liant |
| π(2p) | −17,1 | 2 | liant |
| π*(2p) | −16,3 | 2 | antiliant |
| σ*(2p) | −14,2 | 1 | antiliant |

Allure : σ = symétrie de révolution autour de Oz ; π = un plan nodal contenant Oz ; * = plan nodal perpendiculaire à Oz en plus.

### Q7
> [!INDICATION]
> Comparer l'énergie d'une OM à celle des OA dont elle est issue (liante plus basse, antiliante plus haute).

> [!INDICATION]
> Comparer l'écart énergétique σ à l'écart π : quel recouvrement est le plus fort, axial ou latéral ?

#### Solution
OM liantes **plus basses** que les OA parentes, OM antiliantes **plus hautes** que les OA parentes. L'écart σ (recouvrement axial, fort) est supérieur à l'écart π (recouvrement latéral, plus faible) ; σ*(2p) est le niveau le plus élevé. Ordre global : E(σ2s) < E(2s des O) < E(σ*2s) < E(2p des O) < E(π) < E(π*) < E(σ*2p).

### Q8
> [!INDICATION]
> Tester chaque orbitale sous les réflexions (Oxy), (Oxz), (Oyz) : une pz est antisymétrique par (Oxy) ; une px est antisymétrique par (Oyz) ; une py par (Oxz) ; une s est toujours symétrique.

> [!INDICATION]
> Deux orbitales interagissent si elles ont la même symétrie (mêmes s/a pour les trois plans) : apparier C 2s, 2pz, 2px, 2py avec les OM du fragment de même ligne.

#### Solution
| Orbitale | (Oxy) | (Oxz) | (Oyz) |
|---|---|---|---|
| C 2s | s | s | s |
| C 2pz | a | s | s |
| C 2px | s | s | a |
| C 2py | s | a | s |
| O₂ σ(2s), σ*(2s) | s | s | s |
| O₂ σ(2pz), σ*(2pz) | a | s | s |
| O₂ πx, π*x | s | s | a |
| O₂ πy, π*y | s | a | s |

Interactions possibles (mêmes symétries) : C 2s ↔ σ(2s)/σ*(2s) ; C 2pz ↔ σ(2pz)/σ*(2pz) ; C 2px ↔ πx/π*x ; C 2py ↔ πy/π*y.

> [!METHODE]
> Règle de symétrie : seules des orbitales de même symétrie (même comportement sous tous les éléments de symétrie) peuvent interagir ; c'est ce qui structure tout le diagramme d'OM.

### Q9
> [!INDICATION]
> Pour chaque direction x et y, combiner C 2p avec π liant et π* du fragment (Q8) → 3 OM π par direction. Lesquelles sont remplies par les 8 électrons π du CO₂ ?

> [!INDICATION]
> Ordre de liaison π = (électrons liants − antiliants)/2, réparti sur les deux liaisons C–O. Que devient-il si on arrache un électron à CO₂ (CO₂⁺) ?

#### Solution
OM π de CO₂ (tableau 3) : **π liantes** −21,5 eV (dégénérées ×2), **π non liantes** −16,3 eV (dégénérées ×2, localisées sur les O = HOMO), **π* antiliantes** +4,85 eV (×2, vides = LUMO). Les 8 électrons π remplissent liantes (4 e⁻) et non liantes (4 e⁻).

Ordre de liaison π = (4 − 0)/2 = 2 pour la molécule, soit **1 par liaison C–O** ; avec la σ, chaque liaison C–O est **double** (ordre 2), cohérent avec 118 pm. Dans CO₂⁺ (noté « CO⁺² » dans le texte extrait), l'électron arraché part de la π **non liante** (HOMO), qui n'a pas de caractère C–O : l'ordre de liaison est inchangé → longueur très comparable (116 pm).

> [!METHODE]
> L'ordre de liaison ne compte que les électrons des OM liantes et antiliantes ; vider une OM non liante (HOMO) ne change pas les longueurs de liaison.

### Q10
> [!INDICATION]
> H₂CO₃ se forme par attaque de l'eau (nucléophile) sur CO₂ (électrophile) : côté CO₂, quelle orbitale frontalière est impliquée ? (La LUMO, π* C=O.)

> [!INDICATION]
> Mécanisme en deux temps : attaque du doublet de H₂O sur le carbone via la π* (les électrons π partent sur O), puis transfert de proton.

#### Solution
Orbitale frontalière du CO₂ : sa **LUMO, la π* C=O** (+4,85 eV). Mécanisme : le doublet non liant de H₂O attaque le carbone électrophile de CO₂ (recouvrement HOMO(H₂O) – LUMO(CO₂)) → liaison C–OH formée et électrons π déplacés sur O → alcoolate HO–C(=O)–O⁻ → transfert de proton → H₂CO₃ :

$$CO_2 + H_2O \rightarrow H_2CO_3$$

> [!PIEGE]
> C'est l'eau qui attaque (HOMO de H₂O interagit avec la LUMO du CO₂), et non l'inverse ; le carbone de CO₂ est le site électrophile (coefficient de la π* maximal sur C).

#### Compléments de cours — Méthode des fragments et orbitales frontalières

**Construction pas à pas.** (1) Choisir les fragments et leurs OM (ici O₂ étiré, sans interaction s–p car les OA 2s et 2p de O sont très espacées). (2) Repérer les symétries (ici D∞h simplifié en trois plans miroir) et n'associer que les orbitales de même symétrie. (3) Remplir par les électrons de valence (CO₂ : 16 e⁻). (4) Lire les propriétés : HOMO/LUMO (orbitales frontalières), ordres de liaison.

**Orbitales frontalières (théorie de Fukui simplifiée).** Une réaction entre un nucléophile et un électrophile est gouvernée par l'interaction HOMO(nucléophile) – LUMO(électrophile) : plus l'écart est faible et plus les coefficients se recouvrent, plus la réaction est favorisée. Ici : HOMO = doublet n de H₂O, LUMO = π* C=O de CO₂, recouvrement sur le carbone.

## Problème 1, partie 3 — Stockage océanique du CO₂

**Rappel de cours** : à l'équilibre, les potentiels chimiques des espèces d'une réaction sont égaux ; gaz parfait : $\mu = \mu^\circ + RT\ln(P/P^\circ)$ ; soluté dilué : $\mu = \mu^\circ + RT\ln(c/c^\circ)$. Loi de Van't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ (Le Chatelier). Loi de Setchenov : un sel dissous diminue la solubilité des solutés moléculaires neutres (relargage, « salting out »). Diagramme d'état (P, T) : point triple, point critique, fluide supercritique au-delà.

### Q11
> [!INDICATION]
> Quels groupes fonctionnels de H₂CO₃ peuvent interagir avec l'eau ? Penser liaisons hydrogène : donneur (O–H) et accepteurs (C=O, C–O).

#### Solution
Interactions principales : **liaisons hydrogène** entre H₂CO₃ (donneur via O–H, accepteur via C=O et C–O–) et les molécules d'eau ; secondairement interactions de Keesom (dipôle–dipôle) et de London. H₂CO₃ est donc très soluble dans l'eau.

### Q12
> [!INDICATION]
> À l'équilibre de (1), égalité des potentiels chimiques de CO₂(g) et H₂CO₃(aq) ; développer chaque potentiel (gaz parfait, solution diluée).

#### Solution
$$\mu^\circ_{CO_2(g)} + RT\ln\frac{P_{CO_2}}{P^\circ} = \mu^\circ_{H_2CO_3(aq)} + RT\ln\frac{c}{c^\circ}$$

### Q13
> [!INDICATION]
> K° de (1) = (c/c°)/(P_CO₂/P°) ; isoler la solubilité s = c. Application numérique avec c° = 1 mol/L, P° = 1 bar, K° = 10^(−1,6).

#### Solution
$$\boxed{s = c = c^\circ K^\circ \frac{P_{CO_2}}{P^\circ}}$$

soit $s\ (\text{mol}\cdot\text{L}^{-1}) = 10^{-1{,}6} \times P_{CO_2}\ (\text{bar})$ (ex. à PCO₂ = 4,0×10⁻⁴ bar : s ≈ 1,0×10⁻⁵ mol/L).

### Q14
> [!INDICATION]
> Calculer ΔrH° de (1) avec le tableau 4 ; quel signe ? Conséquence par Van't Hoff sur K°(T), donc sur la solubilité.

> [!INDICATION]
> Quantifier entre 323 K et 373 K : ln(K₂/K₁) = −ΔrH°/R·(1/T₂ − 1/T₁).

> [!INDICATION]
> Vérifier sur le tableau 5 (colonnes CNaCl = 0, à pressions comparables) : x diminue-t-il de 50 °C à 100 °C ?

#### Solution
$$\Delta_r H^\circ = -700 - (-394 - 285) = \boxed{-21\ \text{kJ}\cdot\text{mol}^{-1}}$$

dissolution **exothermique** → K° diminue quand T augmente → **s diminue**. Quantitativement :

$$\ln\frac{K^\circ(373)}{K^\circ(323)} = \frac{21\,000}{8{,}31}\times\frac{50}{323\times373} \approx 1{,}05 \ \Rightarrow\ \frac{K^\circ(373)}{K^\circ(323)} \approx 0{,}35$$

K° divisée par ≈ 2,9 entre 50 °C et 100 °C. Tableau 5 (CNaCl = 0) : x passe de 0,014 à 0,008 (≈ 50 bar), de 0,020 à 0,014 (≈ 100 bar), de 0,023 à 0,020 (≈ 200 bar) → **accord** avec la prédiction.

> [!METHODE]
> Van't Hoff : le signe de ΔrH° donne le sens de variation de K° avec T ; le tableau expérimental sert de vérification (attention à comparer à pression et salinité comparables).

### Q15
> [!INDICATION]
> Relargage = ajout de sel (NaCl) dans la phase aqueuse → diminution de la solubilité des espèces neutres (loi de Setchenov) → chasse du soluté vers la phase organique en extraction liquide–liquide.

> [!INDICATION]
> Comparer les colonnes CNaCl = 0 et CNaCl = 3 mol/L du tableau 5 à 100 °C et pressions comparables.

#### Solution
Le relargage consiste à saturer la phase aqueuse en NaCl pour **diminuer la solubilité du CO₂ dissous** (espèce neutre) : en extraction liquide–liquide, cela chasse le soluté organique vers la phase organique et améliore le rendement. Tableau 5 à 100 °C : x passe de 0,008 à 0,004 (≈ 50 bar), de 0,014 à 0,008 (≈ 100 bar), de 0,020 à 0,011 (≈ 200 bar) quand CNaCl passe de 0 à 3 mol/L → solubilité divisée par ≈ 2 → **accord avec le relargage**.

### Q16
> [!INDICATION]
> pH élevé → déprotonation de H₂CO₃ (pKa₁ = 6,4, pKa₂ = 10,3) : H₂CO₃ est consommé → l'équilibre (1) est déplacé dans le sens direct.

#### Solution
À pH croissant, H₂CO₃ est converti en HCO₃⁻ puis CO₃²⁻ ; comme H₂CO₃(aq) est consommé, l'équilibre (1) se déplace vers la dissolution de CO₂(g) : **la solubilité totale du CO₂ augmente avec le pH** (à PCO₂ fixée), nettement au-delà de pH 6,4 puis de pH 10,3. (C'est le mécanisme de l'acidification des océans par le CO₂, en sens inverse.)

### Q17
> [!INDICATION]
> pH = 8,3 : entre pKa₁ = 6,4 et pKa₂ = 10,3 → espèce dominante HCO₃⁻. Écrire la dissolution de CO₂ donnant HCO₃⁻ + H₃O⁺.

> [!INDICATION]
> K° de cette réaction = K°(1) × Ka₁ (somme de deux réactions).

> [!INDICATION]
> Exprimer [HCO₃⁻] avec K°, PCO₂/P° et [H₃O⁺]/c° = 10^(−8,3) ; conclure sur s.

#### Solution
$$CO_2(g) + 2\,H_2O(l) \rightleftharpoons HCO_3^-(aq) + H_3O^+(aq)$$

$$K^\circ = K^\circ(1)\,K_{a1} = 10^{-1{,}6}\times10^{-6{,}4} = \boxed{10^{-8{,}0}}$$

$$s = [HCO_3^-] = K^\circ\frac{P_{CO_2}}{P^\circ}\frac{c^{\circ 2}}{[H_3O^+]} = 10^{-8}\times4{,}0\times10^{-4}\times\frac{1}{10^{-8{,}3}}\ \text{mol}\cdot\text{L}^{-1}$$

$$\boxed{s \approx 8{,}0\times10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q18
> [!INDICATION]
> Associer chaque domaine I–IV à un état physique grâce aux masses volumiques du tableau 6 (gaz ≈ 1,8 ; liquide ≈ 10³ ; solide 1 560 ; supercritique 379–480 kg/m³).

> [!INDICATION]
> Points remarquables d'un diagramme (P, T) : point triple et point critique (valeurs usuelles du CO₂ : 5,18 bar / −56,6 °C ; 73,8 bar / 31,1 °C).

#### Solution
**I = gaz**, **II = liquide**, **III = solide**, **IV = fluide supercritique** (d'après le tableau 6). **A = point triple** (5,18 bar ; −56,6 °C), **B = point critique** (73,8 bar ; 31,1 °C). (Figure 3 image ; valeurs usuelles du CO₂.)

### Q19
> [!INDICATION]
> 4 °C, 300 bar : position par rapport au point triple et au point critique → état liquide (domaine II).

> [!INDICATION]
> Comparer ρ(CO₂ liquide, tableau 6) à ρ(eau de mer) = 1 020–1 030 kg/m³ : le CO₂ reste-t-il au fond ?

#### Solution
T = 4 °C > T(triple) et P = 300 bar très supérieure à la pression de vapeur saturante à 4 °C → CO₂ **liquide** (domaine II). ρ(CO₂ liq) = 920–1 100 kg/m³, **comparable à celle de l'eau de mer** (1 020–1 030 kg/m³), souvent inférieure : le CO₂ injecté aurait tendance à remonter plutôt que de former des « lacs » stables → **alternative peu intéressante** (sauf formation d'hydrates, hors sujet).

### Q20
> [!INDICATION]
> Lire les isothermes d'adsorption à 40 °C (figure 4, image) : à pression égale, quel gaz est le plus adsorbé sur le charbon ? (Ordre d'affinité CO₂ > CH₄ > N₂.)

> [!INDICATION]
> Conséquence de l'injection de CO₂ dans une veine de charbon inexploitée : déplacement compétitif du gaz adsorbé → quel gaz est récupéré en surface ?

#### Solution
Affinité d'adsorption sur charbon : **CO₂ > CH₄ > N₂** (isothermes de la figure 4). L'injection de CO₂ déplace le CH₄ adsorbé : **oui, alternative intéressante** (récupération assistée du méthane de houille, ECBM) ; le gaz récupéré en surface est du **méthane CH₄** (gaz naturel), plus ou moins mélangé de N₂ et de CO₂.

### Q21
> [!INDICATION]
> 100 bar, 40 °C : comparer T = 40 °C à Tc = 31,1 °C → état supercritique (domaine IV) ; masse volumique du tableau 6.

> [!INDICATION]
> Volume initial : gaz parfait à 15 °C, 1 bar, V = nRT/P avec n = m/M (attention aux unités : 1 bar = 10⁵ Pa, M = 44 g/mol). Volume final : V = m/ρ.

#### Solution
T = 40 °C > Tc = 31,1 °C (et P > Pc) → **fluide supercritique** (domaine IV, ρ = 379–480 kg/m³). Pour 1 t : n = 1 000/0,044 = 2,27×10⁴ mol :

$$V_i = \frac{nRT}{P} = \frac{2{,}27\times10^{4}\times8{,}31\times288}{10^{5}} \approx 5{,}4\times10^{2}\ \text{m}^{3}$$

$$V_f = \frac{1000}{379\ \text{à}\ 480} \approx 2{,}1\ \text{à}\ 2{,}6\ \text{m}^{3}$$

$$\boxed{\Delta V \approx -5{,}4\times10^{2}\ \text{m}^{3} \quad\text{(volume divisé par ≈ 200 à 260)}}$$

> [!PIEGE]
> Conversions : 1 t = 1 000 kg, M(CO₂) = 44 g/mol = 0,044 kg/mol, 1 bar = 10⁵ Pa, T(K) = T(°C) + 273. Le « 1 bar » de l'énoncé est la pression initiale, pas P° mal placée.

#### Compléments de cours — Solubilité des gaz et stockage du CO₂

**Loi de Henry généralisée.** Pour un gaz en équilibre avec une solution diluée, la solubilité est proportionnelle à la pression partielle (ici modulée par K° = 10⁻¹·⁶ pour la réaction CO₂(g) + H₂O ⇌ H₂CO₃). La dissolution est exothermique (ΔrH° = −21 kJ/mol) : chauffer un soda le « dégaze ».

**Relargage (salting out).** L'ajout d'un électrolyte fort (NaCl) diminue l'activité de l'eau et la solubilité des espèces neutres (Setchenov) : principe des extractions liquide–liquide « salées ».

**Effet du pH.** H₂CO₃ étant un diacide (pKa₁ = 6,4, pKa₂ = 10,3), la solubilité totale du carbone dissous augmente fortement avec le pH : c'est pourquoi l'absorption du CO₂ atmosphérique acidifie les océans (pH ≈ 8,3, espèce dominante HCO₃⁻).

**Diagramme d'état du CO₂.** Point triple (5,18 bar ; −56,6 °C) : en dessous, sublimation directe solide ↔ gaz (d'où la « glace carbonique »). Point critique (73,8 bar ; 31,1 °C) : au-delà, fluide supercritique, dense comme un liquide et diffusant comme un gaz — utilisé pour l'extraction (CO₂ supercritique) et le stockage géologique profond.

## Problème 1, partie 4 — Stockage géologique et minéralisation

**Rappel de cours** : neutralité d'un ion = somme des degrés d'oxydation égale à la charge ; Lewis + mésomérie → ordre de liaison ; diagramme binaire isobare (liquidus, eutectique) ; variance isobare v = C − φ + 1 (règle des phases) ; thermochimie : ΔrG° = ΔrH° − TΔrS°, K° = exp(−ΔrG°/RT).

### Q22
> [!INDICATION]
> Neutralité de l'ion : Si(+4) + x·O(−2) = charge ; résoudre pour SiOₓ³⁻ (x = 3) puis SiO₄ʸ (y = 4).

> [!INDICATION]
> Lewis + mésomérie : combien de formes pour SiO₃²⁻ (un Si=O, deux Si–O⁻) et SiO₄⁴⁻ (4 Si–O simples) ? En déduire l'ordre de liaison, puis comparer les longueurs.

#### Solution
**x = 3** (SiO₃²⁻, métasilicate), **y = 4** (SiO₄⁴⁻, orthosilicate). SiO₃²⁻ : 24 e⁻ de valence, 3 formes mésomères équivalentes → ordre de liaison Si–O = **4/3**. SiO₄⁴⁻ : 32 e⁻, 4 liaisons simples (mésomérie) → ordre **1**. Les liaisons Si–O sont donc **plus courtes dans SiO₃²⁻** que dans SiO₄⁴⁻.

### Q23
> [!INDICATION]
> Diagramme (T, w en diopside) : liquidus reliant les deux températures de fusion (1 390 °C à w = 1 ; 1 550 °C à w = 0), aboutissant au point eutectique E (1 270 °C, w = 0,60). Nommer les domaines.

#### Solution
Liquidus : branche diopside (1 390 °C → E) et branche anorthite (E → 1 550 °C), E = (1 270 °C, w = 0,60). Domaines : **L** au-dessus du liquidus ; **L + diopside(s)** pour w > 0,60 et **L + anorthite(s)** pour w < 0,60 (entre liquidus et 1 270 °C) ; **diopside(s) + anorthite(s)** en dessous de 1 270 °C.

### Q24
> [!INDICATION]
> Courbe de refroidissement : utiliser la variance isobare v = C − φ + 1 = 3 − φ. φ = 3 (L + 2 solides, eutectique) → v = 0 → palier ; φ = 2 (L + 1 solide) → v = 1 → rupture de pente seule.

#### Solution
**w = 0,60 (eutectique)** : refroidissement de L sans accident jusqu'à 1 270 °C, puis **palier** (cristallisation eutectique L → diopside + anorthite, v = 0), puis refroidissement du solide.
**w = 0,20** : refroidissement de L ; au liquidus (branche anorthite, T₁ > 1 270 °C) **rupture de pente** (cristallisation primaire de l'anorthite, v = 1 : T continue de baisser, plus lentement, à cause de la chaleur latente) ; à 1 270 °C **palier eutectique** jusqu'à épuisement du liquide ; puis refroidissement du solide (anorthite + diopside).

> [!METHODE]
> Courbe d'analyse thermique : palier ⇔ variance nulle (transformation invariante, eutectique ici) ; simple rupture de pente ⇔ apparition/disparition d'une phase (v = 1).

### Q25
> [!INDICATION]
> ΔrH° et ΔrS° de (2) avec le tableau 4 (attention au coefficient 2 devant SiO₂) ; ΔrG° = ΔrH° − TΔrS° ; K° = exp(−ΔrG°/RT).

#### Solution
$$\Delta_r H^\circ = [-1210 + 2(-905) + (-1675)] - [-394 + (-4245)] = -56\ \text{kJ}\cdot\text{mol}^{-1}$$

$$\Delta_r S^\circ = [91{,}7 + 2\times46{,}9 + 50{,}9] - [214 + 199] = -176{,}6\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}$$

$$\Delta_r G^\circ = -56\,000 - 298\times(-176{,}6) \approx -3{,}4\times10^{3}\ \text{J}\cdot\text{mol}^{-1}$$

$$K^\circ = \exp\!\left(\frac{3377}{8{,}31\times298}\right) \approx \boxed{3{,}9}$$

K° de l'ordre de l'unité, légèrement > 1 : à 298 K, la minéralisation du CO₂ par l'anorthite est **thermodynamiquement possible mais peu déplacée** (ΔrG° < 0 faible) ; cinétiquement, elle est lente.

#### Compléments de cours — Diagrammes binaires et thermochimie

**Diagramme binaire isobare solide–liquide.** Deux solides non miscibles (diopside, anorthite) : liquidus entre les deux températures de fusion, se rejoignant à l'eutectique (T_e = 1 270 °C, liquide à 60 % en masse de diopside). En dessous de T_e, le solide est un mélange des deux cristaux. La variance isobare v = C − φ + 1 (C = 2) gouverne les courbes de refroidissement : v = 0 → palier (eutectique), v = 1 → simple changement de pente.

**Constante d'équilibre.** ΔrG° = ΔrH° − TΔrS° (les grandeurs standard étant supposées indépendantes de T) ; K° = exp(−ΔrG°/RT). Ici ΔrG° ≈ −3,4 kJ/mol → K° ≈ 3,9 : réaction équilibrée, peu déplacée dans un sens.

## Problème 2, partie 1 — Rétrosynthèse d'analogues du péloruside A

**Rappel de cours** : une rétrosynthèse coupe la molécule cible en fragments accessibles, chaque coupure correspondant à une réaction connue. Ici, la coupure ③ est une **métathèse d'oléfines** (fermeture de cycle, RCM) : deux doubles liaisons terminales CH₂=CH– réagissent pour donner le cycle + de l'éthène CH₂=CH₂.

### Q26
> [!INDICATION]
> Le texte nomme explicitement la réaction de la liaison ③ (métathèse). Pour ① (couplage fragments 1 + 2) et ② (fixation de l'épingle), quelles fonctions des fragments synthétisés plus loin (alcools, aldéhyde, cétone, acide) suggèrent quelles réactions connues ?

> [!INDICATION]
> Le fragment 1 vient de la séquence alcool benzylique + propanal → α-méthylcinnamaldéhyde → Wacker (Q47–Q50) : quel groupe fonctionnel l'oxydation de Wacker apporte-t-elle (cétone méthylique) ?

#### Solution
③ = **métathèse** (énoncé). ① = couplage des fragments 1 et 2 ; ② = fixation de l'épingle (figure 6 image, natures exactes non lisibles dans le texte ; au vu des fonctions disponibles dans la suite du problème, les couplages usuels sont l'**estérification** — cf. DCC/DMAP en Q40–Q42 — ou la **formation d'éther (Williamson)**). Le **fragment 1** est un motif aromatique porteur d'une **cétone méthylique** (produit de l'oxydation de Wacker) et d'une **fonction alcool** (figure 17).

### Q27
> [!INDICATION]
> La métathèse cyclisante libère de l'éthène H₂C=CH₂ : quelles doubles liaisons faut-il au départ ? L'épingle doit donc porter un groupe CH₂=CH– terminal.

#### Solution
$$\boxed{\text{épingle} = CH_2=CH-(CH_2)_n-X \quad (n \geq 1)}$$

où X est le groupe assurant la liaison ② (ester, éther…).

### Q28
> [!INDICATION]
> Selon la structure retenue pour l'épingle : acide ω-alcénoïque + alcool du substrat → quelles conditions (Steglich : DCC/DMAP) ? Ou halogénure allylique + alcoolate → quelles conditions (Williamson : NaH puis halogénure) ?

#### Solution
- Épingle = **acide ω-alcénoïque** CH₂=CH–(CH₂)ₙ–CO₂H et substrat alcool → **estérification de Steglich** : DCC (1,1 éq), DMAP catalytique, CH₂Cl₂ anhydre, TA (mécanisme en Q41–Q42) ;
- Épingle = **halogénure allylique** CH₂=CH–(CH₂)ₙ–X et substrat alcool → **Williamson** : NaH (1 éq), THF anhydre, 0 °C, puis ajout de l'halogénure.

### Q29
> [!INDICATION]
> La métathèse ferme le macrocycle : elle intervient nécessairement en dernier, sur le précurseur linéaire porteur des deux doubles liaisons terminales.

> [!INDICATION]
> Dans quel ordre réaliser ① et ②, et pourquoi faut-il préserver les doubles liaisons terminales pendant ces étapes ?

#### Solution
**① puis ②, et ③ en dernier** : on assemble d'abord les deux fragments principaux (①), on fixe l'épingle (②) sur le substrat assemblé, puis la métathèse cyclisante (③) ferme le macrocycle en libérant l'éthène. Les doubles liaisons terminales indispensables à la métathèse doivent être préservées (choix de protections orthogonales, conditions douces) pendant ① et ②. (Figure 6 image : ordre déduit de la logique de la rétrosynthèse décrite dans le texte.)

## Problème 2, partie 2 — Synthèse des fragments

**Rappel de cours** : réactif de Grignard RMgX = carbanion R⁻ (nucléophile et basique), préparé dans l'éther anhydre sous atmosphère inerte ; réaction secondaire de Wurtz (2 RBr + Mg → R–R + MgBr₂). Les époxydes s'ouvrent par SN2 au carbone le moins encombré. Les peracides (m-CPBA) époxydent les C=C. RMN ¹H : un signal par groupe de protons équivalents, multiplicité = couplages avec les voisins. Silylation des alcools par R₃SiCl + base (imidazole). Hydrolyse acide des acétals → aldéhyde/cétone. Tautomérie céto-énolique en milieu basique. Wacker : alcène terminal → méthylcétone (Pd(II)/CuCl₂/O₂).

### Q30
> [!INDICATION]
> « Allyle » = groupe CH₂=CH–CH₂– ; avec MgBr, quel réactif organomagnésien obtient-on ?

> [!INDICATION]
> Préparation d'un Grignard : solvant anhydre (Et₂O ou THF), atmosphère inerte, amorçage (I₂), ajout goutte à goutte du bromure, verrerie sèche, exclusion de l'eau, du CO₂ et des acides.

#### Solution
$$\boxed{CH_2=CH-CH_2-MgBr}$$

Préparation : Mg en copeaux + bromure d'allyle CH₂=CH–CH₂Br dans l'éther anhydre, sous Ar/N₂, amorçage (I₂ ou 1,2-dibromoéthane), ajout goutte à goutte du bromure pour entretenir un reflux doux.

### Q31
> [!INDICATION]
> L'orthoformiate HC(OEt)₃ a un carbone acétalique électrophile : addition du carbanion R⁻ puis départ d'un groupe → substitution nucléophile. Lequel part ?

> [!INDICATION]
> Comparer les nucléofuges OEt (→ EtO⁻, pKa EtOH ≈ 16) et H (→ H⁻, pKa H₂ ≈ 35) : lequel est le meilleur ?

#### Solution
Addition nucléophile de R⁻ sur HC(OEt)₃, élimination, hydrolyse NH₄Cl (qui ne touche pas à l'acétal formé) → 5 = CH₂=CH–CH₂–CH(OEt)₂. **OEt est le meilleur nucléofuge** : la rupture C–O libère EtO⁻ (charge sur O électronégatif), alors que C–H libérerait H⁻, base beaucoup trop forte.

### Q32
> [!INDICATION]
> Un signal par groupe de protons équivalents ; utiliser le tableau RMN (–CH–C– : 0,9–1,3 ; –CH–C=C– : 1,6–2,5 ; –CH–OR : 3,3–3,7 ; –CH=C– : 4,5–6,0 ppm) et la numérotation de la figure 7.

> [!INDICATION]
> Multiplicités : H3 (CH₂ allylique) a deux voisins non équivalents (H2 et H5) → dd ; H5 (CH acétal) a deux voisins équivalents (les 2 H de H3) → triplet ; OCH₂ ↔ CH₃ → q/t.

#### Solution
| δ (ppm) | mult. | int. | attribution |
|---|---|---|---|
| 1,20 | triplet | 6H | 2 CH₃ des groupes éthoxy |
| 2,40 | dd (J = 7,0 ; 5,8 Hz) | 2H | H3, CH₂ allylique (couplé à H2 et H5) |
| 3,45–3,70 | quadruplet | 4H | 2 OCH₂ |
| 4,52 | triplet (J = 5,8 Hz) | 1H | H5, CH acétalique (couplé aux 2 H de H3) |
| 5,09 | multiplet | 2H | H1, =CH₂ |
| 5,80 | multiplet | 1H | H2, =CH– |

Les déplacements sont cohérents avec le tableau RMN fourni.

### Q33
> [!INDICATION]
> Le m-CPBA est un peracide : quelle réaction subit une C=C avec un peracide ? (Époxydation.) Dessiner l'époxyde de 5.

> [!INDICATION]
> Rôle de NaHCO₃ : tamponner l'acide formé — comparer pKa(m-CPBA) = 7,6 et pKa₁(H₂CO₃) = 6,4 ; protéger l'époxyde d'une ouverture acide.

#### Solution
Époxydation de la C=C de 5 :

```
          O
         / \
       CH2—CH—CH2—CH(OEt)2
```

(6 = 2-[(diéthoxyméthyl)méthyl]oxirane, C₈H₁₆O₃). NaHCO₃ neutralise l'acide m-chlorobenzoïque formé et évite l'ouverture acide de l'époxyde.

### Q34
> [!INDICATION]
> Lavages liquide–liquide → quelle verrerie (ampoule à décanter) ? Le thiosulfate est un réducteur : comparer les E° du tableau 8 (S₄O₆²⁻/S₂O₃²⁻ = 0,09 V ; I₂/I⁻ = 0,63 V ; H₂O₂/H₂O = 1,77 V, pouvoir oxydant du m-CPBA).

> [!INDICATION]
> Le papier iodo-amidonné révèle quoi ? (I₂, formé par oxydation de I⁻ par l'oxydant résiduel : H₂O₂ + 2 I⁻ + 2 H⁺ → I₂ + 2 H₂O ; le complexe amidon–I₂ est bleu.)

#### Solution
**Ampoule à décanter**. Lavage au Na₂S₂O₃ : réduit l'excès d'oxydant et I₂ :

$$S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2\,I^-$$

(possible car E°(I₂/I⁻) = 0,63 V > E°(S₄O₆²⁻/S₂O₃²⁻) = 0,09 V). Le test iodo-amidonné révèle la présence de **I₂** (ou d'oxydant résiduel) → coloration bleue ; on lave jusqu'à test négatif.

> [!METHODE]
> Après une oxydation (peracide, H₂O₂…), laver au thiosulfate (réducteur) et contrôler au papier iodo-amidonné : le bleu disparaît quand l'oxydant est consommé.

### Q35
> [!INDICATION]
> Ouverture d'un époxyde par un organomagnésien : SN2, attaque au carbone le moins encombré ; écrire le mécanisme fléché (attaque → ouverture du cycle → alcoolate → protonation par NH₄Cl).

#### Solution
Attaque SN2 de CH₂=CH–CH₂⁻ au **CH₂ primaire** de l'époxyde, ouverture du cycle (inversion sur ce carbone), alcoolate, protonation lors de l'hydrolyse :

$$\boxed{7 = CH_2=CH-CH_2-CH_2-CH(OH)-CH_2-CH(OEt)_2}$$

**Sélectivités** : **régiosélectivité** (carbone le moins substitué) ; **stéréosélectivité** (SN2 stéréospécifique ; le centre stéréogène de l'époxyde, dont aucune liaison n'est rompue, **conserve sa configuration** — rétention).

> [!METHODE]
> Ouverture des époxydes par les nucléophiles forts (RMgX, LiAlH₄) : attaque au carbone le moins encombré (effet stérique), SN2.

### Q36
> [!INDICATION]
> 8 est la bromohydrine (ouverture de l'époxyde par Br⁻, issu de MgBr₂). Comment reformer l'époxyde ? Williamson intramoléculaire : base forte → alcoolate → SN2 intramoléculaire sur le C–Br.

#### Solution
8 = Br–CH₂–CH(OH)–CH₂–CH(OEt)₂. Recyclage en 6 : **NaH (ou KOtBu), THF anhydre, 0 °C → TA** → alcoolate → substitution nucléophile **intramoléculaire** → époxyde 6 + Br⁻.

### Q37
> [!INDICATION]
> Réaction secondaire classique de la préparation des Grignard : couplage de Wurtz (2 RBr + Mg → R–R + MgBr₂). Comment la limiter expérimentalement ?

> [!INDICATION]
> Addition lente (goutte à goutte) du bromure d'allyle sur le magnésium en excès, agitation vigoureuse, refroidissement modéré, solvant anhydre.

#### Solution
$$2\ CH_2=CH-CH_2Br + Mg \rightarrow CH_2=CH-CH_2-CH_2-CH=CH_2 + MgBr_2$$

Dispositif limitant : ajout **goutte à goutte** du bromure sur le **Mg en excès**, sous agitation, avec contrôle de la température — la formation de RMgBr au contact du métal est alors favorisée par rapport au couplage.

### Q38
> [!INDICATION]
> Combien de centres stéréogènes dans 7 (carbinol) ? Combien de stéréoisomères de configuration (2^n) ? Sont-ils séparables physiquement (énantiomères : mêmes propriétés en milieu achiral) ?

#### Solution
7 possède **un seul carbone stéréogène** → **2 stéréoisomères de configuration** (énantiomères R et S), tous deux formés (l'époxyde 6 de départ est racémique). Ils **ne sont pas séparables physiquement** par des moyens achiraux (mêmes températures de changement d'état, mêmes spectres en solvant achiral) ; il faut une méthode chirale (HPLC sur phase chirale, ou dérivatisation avec un réactif énantiopur — cf. Q40).

### Q39
> [!INDICATION]
> (2R)-6 + allylMgBr : SN2 au CH₂ terminal → inversion sur ce carbone (non stéréogène) ; aucune liaison du centre stéréogène n'est rompue → rétention. Le 7 majoritaire conserve la configuration du (2R)-6.

#### Solution
Ouverture SN2 au CH₂ terminal de l'oxirane ; rétention au centre stéréogène → 7 majoritaire de **configuration conservée** (réaction stéréospécifique) :

$$7 = CH_2=CH-CH_2-CH_2-\underset{*}{CH}(OH)-CH_2-CH(OEt)_2$$

avec le descripteur du carbone * identique à celui du (2R)-6 (formules spatiales de type Cram ; figure 10 image).

## Problème 2, partie 3 — Estérification, déprotection, cyclisation, Wacker

**Rappel de cours** : estérification activée par DCC/DMAP (O-acylisourée puis ion acylium, électrophile fort). Dérivatisation d'un alcool racémique par un acide énantiopur → diastéréoisomères, distinguables en RMN → mesure de l'ee. Silylation d'un alcool (TBSCl/imidazole) ; hydrolyse acide d'un acétal → carbonylé (aldéhyde : RMN ~9,7 ppm, IR ~1 725 cm⁻¹). Aldolisation (énolate + carbonylé). Cyclisation par hémiacétal → oxonium → oxocarbénium (stabilisé par +M de O) → addition de Michaël. Wacker : RCH=CH₂ + ½O₂ → RCOCH₃ (Pd(II)/CuCl₂/O₂).

### Q40
> [!INDICATION]
> Acide (R) énantiopur + alcool racémique → quels stéréoisomères d'esters (diastéréoisomères) ? Ont-ils les mêmes propriétés physiques ?

> [!INDICATION]
> En RMN ¹H, les diastéréoisomères ont des déplacements chimiques différents : que donne le rapport des intégrations ?

#### Solution
Esters **diastéréoisomères** (R)-acide–(R)-7 et (R)-acide–(S)-7 : non images dans un miroir → propriétés physiques différentes, notamment des **signaux RMN ¹H distincts et intégrables** → le rapport des intégrations donne le rapport des énantiomères de 7, donc l'**excès énantiomérique** $ee = |R-S|/(R+S)$.

### Q41
> [!INDICATION]
> Site basique de la DMAP : quel azote (pyridinique, doublet sp² hors du sextet aromatique, ou amino conjugué au cycle) ?

> [!INDICATION]
> Mécanisme : la DMAP déprotonne RCO₂H → carboxylate ; attaque nucléophile du carboxylate sur le carbone central (C=N) du DCC → O-acylisourée.

#### Solution
Site basique : **l'azote de la pyridine** de la DMAP. Mécanisme : DMAP déprotonne RCO₂H → RCO₂⁻ attaque le carbone central électrophile du DCC (C=N) → intermédiaire tétraédrique → transfert de proton → **O-acylisourée** R–C(=O)–O–C(=N–Cy)–NH–Cy.

### Q42
> [!INDICATION]
> O-acylisourée → ion acylium : quelles étapes (attaque nucléophile de la DMAP sur le carbonyle, puis élimination de la dicyclohexylurée, bon groupe partant) ?

> [!INDICATION]
> Comparer l'électrophilie de l'acide RCO₂H et de l'ion acylium RCO⁺ : lequel réagit avec un alcool faible ?

#### Solution
(i) **Attaque nucléophile de la DMAP** sur le carbonyle de l'O-acylisourée (addition) ; (ii) **élimination** de la dicyclohexylurée (DCU) → **ion acylium R–C≡O⁺**. L'acylium est un électrophile **beaucoup plus fort** que l'acide carboxylique (charge positive sur le carbone carbonyle) : c'est lui qui réagit avec l'alcool.

### Q43
> [!INDICATION]
> Silylation d'un alcool par un chlorosilane ; rôle de l'imidazole (base : piège le HCl formé, catalyse).

#### Solution
$$\boxed{7\ (ROH) + TBSCl \xrightarrow{\text{imidazole, DMF}} 8\ (ROTBS) + HCl}$$

### Q44
> [!INDICATION]
> Le TFA aqueux (10 %) hydrolyse quel groupe de 8 (l'acétal → aldéhyde), sans toucher au TBS ? Quelles données spectrales caractérisent –CHO (RMN : –CH=O à 9,5–10,0 ppm ; IR : C=O à 1 710–1 750 cm⁻¹) ?

> [!INDICATION]
> Mécanisme de l'hydrolyse acide d'un acétal : protonation d'un OEt → départ d'EtOH → ion oxocarbénium → attaque de H₂O → hémiacétal → protonation → départ d'EtOH → aldéhyde.

#### Solution
$$\boxed{9 = OHC-CH_2-CH(OTBS)-CH_2-CH_2-CH=CH_2}$$

RMN ¹H : triplet à **9,71 ppm (1H)** = proton aldéhyde –CHO, couplé au CH₂ voisin. IR : bande intense à **1 725 cm⁻¹** = ν(C=O) aldéhyde. Mécanisme : hydrolyse acide de l'acétal (protonation de OEt → départ d'EtOH → ion oxocarbénium → attaque de H₂O → hémiacétal → départ d'un second EtOH → aldéhyde).

### Q45
> [!INDICATION]
> En milieu basique, une cétone s'isomérise en son énol : comment nomme-t-on cette isomérisation (tautomérie céto-énolique) ?

> [!INDICATION]
> Quel aldéhyde simple (composé 10 = HCHO) réagit avec l'énolate de la 3-méthylbutanone pour donner 11, porteur d'un OH (aldolisation/hydroxyméthylation) ? Puis protection par TBDPSCl.

#### Solution
Isomérisation = **tautomérie céto-énolique** (via l'énolate). **10 = formaldéhyde HCHO** ; l'énolate de la 3-méthylbutanone (côté isopropyle, énolate le plus substitué) s'additionne sur HCHO → 11 = CH₃–CO–C(CH₃)₂–CH₂OH (4-hydroxy-4-méthylpentan-2-one), dont l'OH est protégé par TBDPSCl (imidazole, DMF) → 12.

### Q46
> [!INDICATION]
> CSA/MeOH : déprotection sélective de quel groupe silylé (TBS, plus labile que TBDPS) → diol. Puis protonation de la cétone et attaque intramoléculaire de l'OH → hémiacétal cyclique (6 chaînons) → départ d'eau → oxonium cyclique.

> [!INDICATION]
> « Élément moteur » de la formation de l'oxocarbénium : la stabilisation par mésomérie du doublet de l'oxygène du cycle (effet +M, formes oxonium ↔ oxocarbénium).

> [!INDICATION]
> Addition de Michaël du MeOH : interaction HOMO(MeOH, doublet n_O) – LUMO(cation = OF2, −14,6 eV, tableau 9) ; coefficients de OF2 maximaux en C3 (0,71) et C4 (0,62) → attaque sur C4.

#### Solution
Mécanisme : déprotection TBS (CSA catalytique, MeOH) → diol ; protonation de la cétone (CSA) ; attaque intramoléculaire de l'OH libéré sur le carbone carbonyle → **hémiacétal cyclique** (6 chaînons) ; protonation de l'OH hémiacétalique et départ d'eau → **cation oxonium cyclique** ; stabilisation par le doublet de l'oxygène du cycle (effet +M : oxonium ↔ **oxocarbénium cyclique**, modélisé par le propénal–H⁺) — c'est l'élément moteur de la perte d'eau. Le méthanol s'additionne alors (**addition de type Michaël**) → dihydropyrane 14 (OMe).

**Orbitales frontalières** (tableau 9) : l'interaction dominante est HOMO(MeOH) – **LUMO du cation = OF2** (−14,6 eV). Coefficients de OF2 : O1 = −0,33 ; C2 = −0,05 ; C3 = 0,71 ; C4 = 0,62 → recouvrement maximal sur **C4** (signe compatible) → attaque nucléophile du méthanol sur C4 → liaison C4–OMe du dihydropyrane 14.

> [!PIEGE]
> Ne pas confondre OF1 (−4,2 eV, HOMO du cation) et OF2 (−14,6 eV, LUMO) : c'est la **LUMO (OF2)** qui gouverne l'attaque du nucléophile (MeOH), via ses gros coefficients en C3/C4.

### Q47
> [!INDICATION]
> Alcool benzylique → benzaldéhyde : quelle oxydation douce (MnO₂, DMP, Swern) ? Le benzaldéhyde n'a pas de H α : il ne s'autocondanse pas en aldol.

> [!INDICATION]
> Aldolisation croisée avec le propanal (base diluée, basse température, ajout lent du propanal) → aldol, puis déshydratation (chauffage) → α-méthylcinnamaldéhyde.

#### Solution
1. **Oxydation** de PhCH₂OH en PhCHO (MnO₂ ou DMP, CH₂Cl₂, TA) ;
2. **Aldolisation croisée** avec CH₃CH₂CHO (NaOH dilué, 0–10 °C, propanal ajouté lentement) → Ph–CH(OH)–CH(CH₃)–CHO ;
3. **Déshydratation** (chauffage, catalyse acide ou basique) → :

$$\boxed{Ph-CH=C(CH_3)-CHO \quad \text{(α-méthylcinnamaldéhyde)}}$$

### Q48
> [!INDICATION]
> Cycle Wacker : quelles espèces catalytiques (Pd(II) = [PdCl₄]²⁻ ; co-oxydant CuCl₂ qui réoxyde Pd(0) ; oxydant terminal O₂) ?

> [!INDICATION]
> Nommer les étapes du cycle : attaque nucléophile de l'eau sur l'alcène coordiné (oxypalladation, A→B), β-élimination d'hydrure (C→D), élimination réductrice (D→E) libérant la méthylcétone et Pd(0).

#### Solution
Catalyse : **[PdCl₄]²⁻ (Pd II)** + CuCl₂ + O₂. A→B = **attaque nucléophile de l'eau** sur l'alcène coordiné (oxypalladation ; l'eau attaque le carbone le plus substitué de la C=C) ; C→D = **β-élimination d'hydrure** (formation de l'énol coordiné) ; D→E = **élimination réductrice** libérant la méthylcétone et Pd(0), réoxydé in situ en Pd(II) par CuCl₂. (Figure 18 image ; cycle standard du procédé Wacker.)

### Q49
> [!INDICATION]
> Bilan du cycle catalytique : alcène + oxydant → cétone méthylique ; équilibrer avec ½ O₂ (l'eau intervient comme nucléophile mais n'apparaît pas dans le bilan).

#### Solution
$$\boxed{R-CH=CH_2 + \frac{1}{2}\,O_2 \rightarrow R-CO-CH_3}$$

### Q50
> [!INDICATION]
> Isomère de fonction d'une cétone = aldéhyde (mêmes atomes, fonction différente). Quelle position de l'attaque de l'eau donne l'énol de l'aldéhyde linéaire ?

#### Solution
L'**aldéhyde linéaire** $R-CH_2-CHO$, isomère de fonction de la méthylcétone R–CO–CH₃. Il provient du régioisomère minoritaire de l'étape **A→B** : attaque nucléophile de l'eau sur le **carbone terminal** (le moins substitué) de la double liaison → après β-élimination, énol R–CH=CH–OH, tautomère de R–CH₂–CHO.

#### Compléments de cours — Chimie organique de la synthèse

**Organomagnésiens.** Préparation anhydre (éther/THF, atmosphère inerte, amorçage à l'iode, ajout goutte à goutte du bromure sur Mg en excès pour limiter le couplage de Wurtz). Le carbanion R⁻ est nucléophile et basique : attaque des dérivés carbonylés (addition nucléophile) et des époxydes (SN2 au carbone le moins encombré), et des orthoformiates (substitution sur le carbone acétalique, OEt meilleur nucléofuge que H).

**Époxydation et ouverture.** Peracide (m-CPBA) + C=C → époxyde (NaHCO₃ tamponne l'acide formé). Ouverture par RMgX : SN2 au C le moins encombré, rétention au centre stéréogène ; par Br⁻ (MgBr₂ présent) → bromohydrine, recyclable en époxyde par Williamson intramoléculaire (base forte).

**Spectroscopies.** RMN ¹H : un signal par groupe de protons équivalents ; multiplicité donnée par les voisins non équivalents (dd, t, q, m) ; déplacements caractéristiques (–CH=O 9,5–10 ; –CH=C– 4,5–6 ; –CH–OR 3,3–3,7 ; –CH–C=C– 1,6–2,5 ; –CH–C– 0,9–1,3). IR : C=O vers 1 710–1 750 cm⁻¹. L'ester d'un alcool racémique avec un acide énantiopur donne des diastéréoisomères : leurs signaux RMN distincts permettent de mesurer l'excès énantiomérique.

**Estérification activée (DCC/DMAP).** L'acide + DCC → O-acylisourée (la DMAP, base, déprotonne l'acide dont le carboxylate attaque le C central du DCC) ; la DMAP attaque ensuite le carbonyle de l'O-acylisourée → élimination de la dicyclohexylurée → ion acylium RCO⁺, électrophile fort, qui réagit avec l'alcool.

**Protecteurs et déprotections.** TBSCl/imidazole silyle un alcool (TBS) ; TBDPSCl en silyle un autre (TBDPS, plus résistant) ; hydrolyse acide (TFA 10 %) d'un acétal → aldéhyde (sans toucher au TBS) ; CSA/MeOH déprotège sélectivement le TBS en présence de TBDPS.

**Cyclisations par cations oxocarbénium.** Diol + cétone (acide catalytique) → hémiacétal cyclique → protonation → départ d'eau → oxonium → oxocarbénium (stabilisé par +M de l'oxygène du cycle : c'est l'élément moteur) → addition de Michaël d'un nucléophile (ici MeOH) sur le carbone au plus gros coefficient de la LUMO → dihydropyrane.

**Procédé Wacker.** Alcène terminal RCH=CH₂ + ½O₂ → méthylcétone RCOCH₃, catalysé par Pd(II) ([PdCl₄]²⁻) réoxydé par CuCl₂ (lui-même réoxydé par O₂). Cycle : coordination de l'alcène, oxypalladation (attaque de H₂O sur le C le plus substitué), β-élimination d'hydrure (énol), élimination réductrice (cétone + Pd(0)). Le régioisomère d'attaque sur le carbone terminal donne l'aldéhyde linéaire (isomère de fonction).

## Bilan

**Méthodes à retenir** :

- **Cinétique nucléaire** : $A = A_0 e^{-\lambda t}$, $T = \ln2/\lambda$, datation $t = \frac{T}{\ln2}\ln(A_0/A)$ (âge ≈ 33 000 ans pour Chauvet), avec la critique essentielle de l'hypothèse A₀ constante (calibration Δ¹⁴C, figure 1) — Q1–Q4.
- **OM par la méthode des fragments** : appariement par symétrie (s/a sous les trois plans), OM liantes/antiliantes, écart σ > écart π ; CO₂ : 8 e⁻ π (2 liantes + 2 non liantes), HOMO non liante (longueur C–O inchangée dans CO₂⁺), LUMO π* attaquée par H₂O → H₂CO₃ — Q5–Q10.
- **Équilibres hétérogènes et thermodynamique** : égalité des potentiels chimiques, $s = c^\circ K^\circ P_{CO_2}/P^\circ$ ; Van't Hoff (ΔrH° = −21 kJ/mol → K° ×0,35 de 50 à 100 °C, accord tableau 5) ; relargage au NaCl (Setchenov, tableau 5) ; effet du pH (diacide) ; Q17 : K° = 10⁻⁸, s ≈ 8×10⁻⁴ mol/L — Q11–Q17.
- **Changements d'état et diagrammes** : point triple (5,18 bar ; −56,6 °C) et point critique (73,8 bar ; 31,1 °C) du CO₂ ; liquide à 4 °C/300 bar (ρ comparable à l'eau de mer → lacs peu stables) ; supercritique à 100 bar/40 °C, compression d'environ ×240 pour 1 t — Q18–Q21 ; ions silicatés (ordres 4/3 vs 1) ; diagramme binaire diopside/anorthite (eutectique 1 270 °C, w = 0,60) et variance v = 3 − φ (paliers/ruptures de pente) ; K° = exp(−ΔrG°/RT) ≈ 3,9 — Q22–Q25.
- **Chimie organique** : Grignard (préparation anhydre, Wurtz, attaque de l'orthoformiate et de l'époxyde) ; époxydation au m-CPBA ; lavages redox (E°, papier iodo-amidonné) ; RMN ¹H (multiplicités, déplacements) ; stéréochimie (SN2, rétention, énantiomères/diastéréoisomères, ee par dérivatisation chirale) ; DCC/DMAP et ion acylium ; silylations TBS/TBDPS et hydrolyse d'acétal (aldéhyde : RMN 9,71 ppm, IR 1 725 cm⁻¹) ; tautomérie céto-énolique, aldolisation ; cyclisation par oxonium/oxocarbénium avec les OF (HOMO nucléophile – LUMO cation, coefficients en C3/C4) ; Wacker (alcène terminal → méthylcétone, régioisomère aldéhyde) — Q26–Q50.

**Pré-requis à revoir** : lois de décroissance radioactive ; construction d'OM par symétrie et orbitales frontalières ; potentiels chimiques, loi de Van't Hoff, variance ; diagrammes d'état et binaires ; mécanismes de la chimie organique (SN2, additions nucléophiles, estérification, époxydation, protections/déprotections, Wacker).

**Questions classiques transposables à d'autres sujets** : Q4 (datation), Q9 (ordre de liaison π), Q14 (Van't Hoff quantitatif), Q17 (solubilité à pH fixé), Q21 (gaz parfait puis supercritique), Q24 (variance et courbes de refroidissement), Q25 (K° d'une réaction), Q32 (attribution RMN), Q35 (ouverture d'époxyde), Q40 (mesure d'ee), Q44 (hydrolyse d'acétal), Q46 (OF et cyclisation), Q49 (bilan du Wacker).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 1, 3, 4, 6, 7, 10, 17, 18 notamment) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques et les natures exactes de certaines liaisons (Q26–Q29) sont signalées dans la revue.
