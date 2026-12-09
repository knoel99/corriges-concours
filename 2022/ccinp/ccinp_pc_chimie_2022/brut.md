# CCINP PC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2022 (PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, pour **50 questions** au total (Q1–Q50) :

- **Problème 1 — Le dioxyde de carbone** (Q1–Q25) : datation au carbone 14 (cinétique nucléaire, Q1–Q4) ; structure électronique de CO₂ par la méthode des fragments (OA/OM, symétries, orbitales frontalières, Q5–Q10) ; stockage océanique (équilibre hétérogène gaz/solution, solubilité, influence de T et du sel, pH, diagramme d'état, Q11–Q21) ; stockage géologique et minéralisation (ions silicatés, diagramme binaire solide–liquide, courbes d'analyse thermique, constante d'équilibre, Q22–Q25) ;
- **Problème 2 — Synthèse d'analogues du péloruside A** (Q26–Q50) : rétrosynthèse (coupures ①②③, métathèse, Q26–Q29) ; synthèse des fragments (organomagnésien, orthoformiate, époxydation, RMN, lavages redox, recyclage, stéréochimie et résolution cinétique, Q30–Q39) ; estérification (DCC/DMAP, mécanisme, mesure d'excès énantiomérique, Q40–Q42) ; protection silylée et déprotection de l'acétal (Q43–Q44) ; aldolisation, cyclisation en dihydropyrane par cations oxonium/oxocarbénium et orbitales frontalières (Q45–Q46) ; préparation du fragment 1 et procédé Wacker (Q47–Q50).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (1 à 18) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1, partie 1 — Le carbone 14C

### Q1
#### Solution
Le carbone a pour numéro atomique Z = 6. Le noyau du carbone 14 a pour nombre de masse A = 14, donc :

$$\boxed{\text{6 protons et } 14-6 = 8 \text{ neutrons}}$$

(L'atome neutre possède en outre 6 électrons.)

### Q2
#### Solution
La désintégration du ¹⁴C suit une cinétique d'ordre 1 :

$$\frac{dN}{dt} = -\lambda N$$

$$\boxed{N(t) = N_0\, e^{-\lambda t}}$$

L'activité vaut $A(t) = -\dfrac{dN}{dt} = \lambda N(t)$, donc :

$$\boxed{A(t) = A_0\, e^{-\lambda t} \quad \text{avec} \quad A_0 = \lambda N_0}$$

### Q3
#### Solution
La période (ou temps de demi-vie) T est la durée au bout de laquelle la moitié des noyaux initialement présents s'est désintégrée : $N(T) = N_0/2$. Avec $N(t) = N_0 e^{-\lambda t}$ :

$$e^{-\lambda T} = \frac{1}{2}$$

$$\boxed{T = \frac{\ln 2}{\lambda}}$$

### Q4
#### Solution
Activité initiale de l'échantillon de 10 µg (10⁻⁵ g), à partir des 13,6 désintégrations par minute et par gramme de carbone actuel :

$$A_0 = 13{,}6 \times 10^{-5} = 1{,}36\times 10^{-4}\ \text{min}^{-1}$$

Activité mesurée : $A(t) = 0{,}25\times 10^{-5} = 2{,}5\times 10^{-6}\ \text{min}^{-1}$. Avec $A(t) = A_0 e^{-\lambda t}$ et $T = \ln 2/\lambda$ :

$$t = \frac{T}{\ln 2}\ln\frac{A_0}{A(t)} = \frac{5730}{0{,}693}\ln\frac{1{,}36\times10^{-4}}{2{,}5\times10^{-6}} = \frac{5730}{0{,}693}\ln(54{,}4)$$

$$\boxed{t \approx 3{,}3\times 10^{4}\ \text{ans} \approx 33\,000\ \text{ans}}$$

**Critiques** : la méthode suppose que l'activité initiale A₀ est égale à l'activité actuelle du carbone en équilibre avec l'atmosphère. Or la figure 1 (image non OCRisée) montre que l'écart relatif Δ¹⁴C a **varié au cours du temps** (oscillations de la production de ¹⁴C dans la haute atmosphère — flux de rayonnement cosmique, activité solaire, champ magnétique terrestre — et des échanges océan/atmosphère) : la teneur initiale en ¹⁴C n'est donc pas constante, ce qui fausse l'âge brut (il faut une courbe d'étalonnage). S'y ajoutent : le risque de contamination de l'échantillon (carbone récent ou « mort »), le fractionnement isotopique lors de la photosynthèse, et la très faible masse prélevée (10 µg), qui amplifie l'effet d'une contamination.

## Problème 1, partie 2 — Structure électronique du dioxyde de carbone

### Q5
#### Solution
Le carbone (Z = 6) a pour configuration électronique $1s^2 2s^2 2p^2$ ; ses **OA de valence** sont la 2s et les trois 2p :

- **2s** : $n = 2$, $l = 0$, $m_l = 0$ (et $m_s = \pm 1/2$) ; énergie −19,3 eV ; allure sphérique ;
- **2p** : $n = 2$, $l = 1$, $m_l \in \{-1, 0, +1\}$ (2px, 2py, 2pz) ; énergie −11,7 eV ; allures en « haltères » dirigées selon x, y, z.

### Q6
#### Solution
Le fragment O₂ « étiré » (axe internucléaire confondu avec Oz, sans interaction s–p) donne les OM suivantes (tableau 2), par recouvrement des OA 2s et 2p des deux atomes d'oxygène :

| OM | Énergie (eV) | Dégénérescence | Caractère |
|---|---|---|---|
| σ(2s) | −34,2 | 1 | liant |
| σ*(2s) | −33,0 | 1 | antiliant |
| σ(2p) | −18,5 | 1 | liant |
| π(2p) | −17,1 | 2 | liant |
| π*(2p) | −16,3 | 2 | antiliant |
| σ*(2p) | −14,2 | 1 | antiliant |

Allure conventionnelle : les OM σ sont à symétrie de révolution autour de Oz (sans plan nodal contenant l'axe) ; les OM π ont un plan nodal contenant l'axe ; le symbole * ajoute un plan nodal perpendiculaire à l'axe (entre les deux atomes).

### Q7
#### Solution
Qualitativement, par rapport aux OA dont elles sont issues : **une OM liante est plus basse en énergie que les OA parentes, une OM antiliante est plus haute**. L'écart énergétique σ (recouvrement axial, fort) est plus grand que l'écart π (recouvrement latéral, plus faible) ; σ*(2p) est le niveau le plus haut. On a par exemple E(σ liant) < E(2s des O) < E(σ*2s) et E(2p des O) < E(π liant) < E(π*) < E(σ*).

### Q8
#### Solution
Symétrie des orbitales par rapport aux trois plans (s = symétrique, a = antisymétrique) :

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

Deux orbitales peuvent interagir si elles ont **la même symétrie** par rapport aux trois plans (même « nombre quantique » de symétrie) : ainsi C 2s interagit avec σ(2s)/σ*(2s) du fragment ; C 2pz avec σ(2pz)/σ*(2pz) ; C 2px avec πx/π*x ; C 2py avec πy/π*y.

### Q9
#### Solution
Pour chaque direction x et y, les trois orbitales de même symétrie (C 2p + π liant et π* du fragment O₂) donnent trois OM π de CO₂ (tableau 3) :

- **π liantes** : −21,5 eV (dégénérées ×2) ;
- **π non liantes** : −16,3 eV (dégénérées ×2), essentiellement localisées sur les atomes d'oxygène (HOMO) ;
- **π* antiliantes** : +4,85 eV (dégénérées ×2), vides (LUMO).

Les 8 électrons π remplissent les OM liantes (4 e⁻) et non liantes (4 e⁻). L'ordre de liaison π vaut $(4-0)/2 = 2$ pour la molécule, soit **1 par liaison C–O**, qui s'ajoute à la liaison σ : chaque liaison C–O est double (ordre 2), ce qui est cohérent avec la longueur 118 pm. Dans CO₂⁺ (noté « CO⁺² » dans le texte extrait), l'électron arraché provient de la **HOMO π non liante**, qui n'a pas de caractère liant C–O : l'ordre de liaison est inchangé, d'où une longueur de liaison très comparable (116 pm).

### Q10
#### Solution
La formation de H₂CO₃ par dissolution de CO₂ dans l'eau est une **attaque nucléophile de l'eau sur le carbone de CO₂** : l'orbitale frontalière du CO₂ à considérer est sa **LUMO, l'OM π* C=O** (à +4,85 eV). Le recouvrement HOMO(H₂O, doublet n de l'oxygène)–LUMO(CO₂) commande la réaction.

Mécanisme : le doublet non liant de H₂O attaque le carbone électrophile de CO₂ (via la π*), les électrons de la liaison π C=O se déplacent sur l'oxygène, ce qui donne l'intermédiaire $HO-C(=O)-O^-$ (alcoolate) ; un transfert de proton conduit à l'acide carbonique :

$$CO_2 + H_2O \rightarrow H_2CO_3$$

## Problème 1, partie 3 — Stockage océanique du dioxyde de carbone

### Q11
#### Solution
H₂CO₃ est une molécule polaire possédant des groupes O–H (donneurs de liaison hydrogène) et C=O / C–O (accepteurs). Les interactions intermoléculaires principales entre H₂CO₃ et l'eau sont donc des **liaisons hydrogène** (H₂CO₃ à la fois donneur et accepteur), auxquelles s'ajoutent des interactions de Keesom (dipôle–dipôle) et de London.

### Q12
#### Solution
À l'équilibre, à T et P fixées, les potentiels chimiques des réactifs et produits de la réaction (1) sont égaux. Pour CO₂(g) gaz parfait et H₂CO₃(aq) en solution infiniment diluée :

$$\mu^\circ_{CO_2(g)} + RT\ln\frac{P_{CO_2}}{P^\circ} = \mu^\circ_{H_2CO_3(aq)} + RT\ln\frac{c}{c^\circ}$$

### Q13
#### Solution
La constante d'équilibre de (1) s'écrit, avec les activités usuelles :

$$K^\circ = \frac{c/c^\circ}{P_{CO_2}/P^\circ}$$

La solubilité s (concentration molaire de H₂CO₃(aq) à l'équilibre) vaut donc :

$$\boxed{s = c = c^\circ\, K^\circ\, \frac{P_{CO_2}}{P^\circ}}$$

soit numériquement $s\ (\text{mol}\cdot\text{L}^{-1}) = 10^{-1{,}6} \times P_{CO_2}\ (\text{bar})$ (avec $c^\circ = 1\ \text{mol}\cdot\text{L}^{-1}$ et $P^\circ = 1$ bar).

### Q14
#### Solution
D'après le tableau 4, pour la réaction (1) :

$$\Delta_r H^\circ = \Delta_f H^\circ(H_2CO_3 aq) - \Delta_f H^\circ(CO_2 g) - \Delta_f H^\circ(H_2O\ l) = -700 + 394 + 285$$

$$\boxed{\Delta_r H^\circ = -21\ \text{kJ}\cdot\text{mol}^{-1} < 0}$$

La dissolution est **exothermique**. Par la loi de Van't Hoff, $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_r H^\circ}{RT^2} < 0$ : K° **diminue** lorsque T augmente, donc la solubilité diminue. Quantitativement, entre 50 °C (323 K) et 100 °C (373 K) :

$$\ln\frac{K^\circ(373)}{K^\circ(323)} = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{373}-\frac{1}{323}\right) = \frac{21\,000}{8{,}31}\times\frac{50}{323\times373} \approx 1{,}05$$

$$\frac{K^\circ(373)}{K^\circ(323)} \approx e^{-1{,}05} \approx 0{,}35$$

K° est divisée par environ 2,9 entre 50 °C et 100 °C. C'est en **accord avec le tableau 5** (à CNaCl = 0 et pressions comparables, la fraction molaire dissoute passe de 0,014 à 0,008 à ≈ 50 bar, de 0,020 à 0,014 à ≈ 100 bar, de 0,023 à 0,020 à ≈ 200 bar) : la solubilité du CO₂ diminue bien quand la température augmente.

### Q15
#### Solution
Le **relargage** (salting out) consiste à ajouter un sel (ici NaCl) dans la phase aqueuse : la force ionique élevée diminue la solubilité des espèces moléculaires **neutres** dissoutes (loi de Setchenov), ce qui « chasse » le soluté organique vers la phase organique lors d'une extraction liquide–liquide et améliore le rendement d'extraction.

D'après le tableau 5, à 100 °C et pressions comparables, la fraction molaire dissoute passe de 0,008 (CNaCl = 0) à 0,004 (CNaCl = 3 mol·L⁻¹) à ≈ 50 bar, de 0,014 à 0,008 à ≈ 100 bar, de 0,020 à 0,011 à ≈ 200 bar : la solubilité est environ **divisée par 2** par ajout de NaCl → **accord avec l'opération de relargage**.

### Q16
#### Solution
En tenant compte du caractère diacide de H₂CO₃(aq) (pKa₁ = 6,4 ; pKa₂ = 10,3), une augmentation du pH déplace les équilibres de déprotonation $H_2CO_3 \rightleftharpoons HCO_3^- + H^+$ et $HCO_3^- \rightleftharpoons CO_3^{2-} + H^+$ vers la droite : H₂CO₃(aq) est consommé, donc l'équilibre de dissolution (1) est déplacé dans le sens direct. **La solubilité totale du CO₂ augmente avec le pH** (à PCO₂ fixée), surtout au-delà de pH ≈ 6,4 puis de pH ≈ 10,3.

### Q17
#### Solution
À pH = 8,3 (entre pKa₁ = 6,4 et pKa₂ = 10,3), l'espèce carbonatée dominante est HCO₃⁻. L'équation de dissolution du CO₂(g) dans ces conditions s'écrit :

$$\boxed{CO_2(g) + 2\,H_2O(l) \rightleftharpoons HCO_3^-(aq) + H_3O^+(aq)}$$

C'est la somme de la réaction (1) et de la première acidité de H₂CO₃, donc :

$$K^\circ = K^\circ(1) \times K_{a1} = 10^{-1{,}6} \times 10^{-6{,}4}$$

$$\boxed{K^\circ = 10^{-8{,}0}}$$

La solubilité s est la concentration en espèces dissoutes (HCO₃⁻ dominante) :

$$K^\circ = \frac{[HCO_3^-]/c^\circ \cdot [H_3O^+]/c^\circ}{P_{CO_2}/P^\circ}$$

$$s = [HCO_3^-] = K^\circ\,\frac{P_{CO_2}}{P^\circ}\,\frac{c^{\circ 2}}{[H_3O^+]} = 10^{-8} \times 4{,}0\times10^{-4} \times \frac{1}{10^{-8{,}3}}\ \text{mol}\cdot\text{L}^{-1}$$

$$\boxed{s \approx 8{,}0\times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q18
#### Solution
D'après les masses volumiques du tableau 6 : **I = gaz** (1,75–1,84 kg·m⁻³), **II = liquide** (920–1100 kg·m⁻³), **III = solide** (1 560 kg·m⁻³), **IV = fluide supercritique** (379–480 kg·m⁻³). Sur le diagramme (P, T) du CO₂ (figure 3, image) : **A = point triple** (5,18 bar ; −56,6 °C) et **B = point critique** (73,8 bar ; 31,1 °C) — valeurs usuelles du CO₂.

### Q19
#### Solution
À 3 000 m de profondeur : T ≈ 4 °C et P ≈ 300 bar. Comme T > T(triple) et P très supérieure à la pression de vapeur saturante à 4 °C, le CO₂ injecté est à l'état **liquide** (domaine II). Or la masse volumique du CO₂ liquide (920–1 100 kg·m⁻³) est **comparable à celle de l'eau de mer** (1 020–1 030 kg·m⁻³), souvent inférieure : le CO₂ injecté aurait tendance à remonter plutôt que de constituer des « lacs » stables au fond. **L'injection à de telles profondeurs ne semble donc pas une alternative très intéressante** (sauf à compter sur la formation d'hydrates de CO₂, hors programme de l'énoncé).

### Q20
#### Solution
Sur les isothermes d'adsorption à 40 °C (figure 4, image), à pression égale la quantité adsorbée de CO₂ est nettement supérieure à celle de CH₄, elle-même supérieure à celle de N₂ : le charbon a une **affinité d'adsorption CO₂ > CH₄ > N₂**. L'injection de CO₂ dans une veine de charbon inexploitée déplace donc le méthane adsorbé : **oui, c'est une alternative intéressante** (récupération assistée du méthane de houille). Le gaz récupéré en surface est du **méthane CH₄** (gaz naturel), plus ou moins mélangé de N₂ et de CO₂.

### Q21
#### Solution
À 100 bar et 40 °C : T = 40 °C > Tc = 31,1 °C (et P > Pc = 73,8 bar) → le CO₂ est à l'état de **fluide supercritique** (domaine IV), de masse volumique ρ = 379–480 kg·m⁻³.

Pour 1 tonne (1 000 kg) de CO₂, initialement à 15 °C (288 K) et 1 bar, gaz parfait : n = 1 000/44,0×10⁻³ = 2,27×10⁴ mol, donc :

$$V_i = \frac{nRT}{P} = \frac{2{,}27\times10^{4} \times 8{,}31 \times 288}{10^{5}} \approx 5{,}4\times10^{2}\ \text{m}^{3}$$

Volume final supercritique :

$$V_f = \frac{m}{\rho} = \frac{1000}{379\ \text{à}\ 480} \approx 2{,}1\ \text{à}\ 2{,}6\ \text{m}^{3}$$

$$\boxed{\Delta V \approx -5{,}4\times10^{2}\ \text{m}^{3} \quad\text{(volume divisé par environ 200 à 260)}}$$

### Q22
#### Solution
Par neutralité électrique (Si : +4 ; O : −2) : pour SiOₓ³⁻, $4 - 2x = -2$ donc **x = 3** (ion métasilicate SiO₃²⁻) ; pour SiO₄ʸ, $4 - 8 = -4$ donc **y = 4** (ion orthosilicate SiO₄⁴⁻).

Lewis et mésomérie : SiO₃²⁻ possède 24 électrons de valence, avec 3 formes mésomères équivalentes (un Si=O et deux Si–O⁻) → chaque liaison Si–O a un **ordre 4/3**. SiO₄⁴⁻ possède 32 électrons de valence, avec 4 liaisons simples Si–O⁻ (mésomérie) → ordre **1**. Les liaisons Si–O sont donc **plus courtes dans SiO₃²⁻** (ordre 4/3) que dans SiO₄⁴⁻ (ordre 1).

## Problème 1, partie 4 — Stockage géologique et minéralisation

### Q23
#### Solution
Diagramme isobare binaire (T, fraction massique en diopside w) : deux branches de liquidus partant des températures de fusion des corps purs — **1 390 °C** pour la diopside (w = 1) et **1 550 °C** pour l'anorthite (w = 0) — se rejoignant au **point eutectique E (1 270 °C, w = 0,60)**. Domaines :

- au-dessus du liquidus : liquide homogène L ;
- entre le liquidus et 1 270 °C : L + diopside(s) pour w > 0,60 ; L + anorthite(s) pour w < 0,60 ;
- en dessous de 1 270 °C : solide = mélange des deux cristaux diopside(s) + anorthite(s).

### Q24
#### Solution
**w = 0,60 (composition eutectique)** : le liquide refroidit sans changement jusqu'à 1 270 °C, puis **palier à 1 270 °C** pendant la cristallisation eutectique simultanée (L → diopside + anorthite), puis refroidissement du solide mélange. Une seule rupture de pente, suivie d'un palier.

**w = 0,20** : le liquide refroidit jusqu'au liquidus (T₁ > 1 270 °C, branche anorthite puisque w < 0,60) : **rupture de pente** (début de la cristallisation primaire de l'anorthite ; le liquide s'appauvrit en anorthite) ; à 1 270 °C, **palier eutectique** (L + anorthite + diopside) jusqu'à épuisement du liquide ; puis refroidissement du solide (anorthite + diopside).

Justification par la variance isobare $v = C - \varphi + 1 = 3 - \varphi$ (C = 2) : liquide seul (φ = 1) → v = 2, refroidissement libre ; L + un solide (φ = 2) → v = 1, T peut encore varier → rupture de pente seulement (la chaleur latente de cristallisation ralentit le refroidissement) ; eutectique (φ = 3) → v = 0, T fixée à 1 270 °C → palier.

### Q25
#### Solution
Pour la réaction (2) à 298 K, d'après le tableau 4 :

$$\Delta_r H^\circ = [-1210 + 2(-905) + (-1675)] - [-394 + (-4245)] = -4695 + 4639$$

$$\Delta_r H^\circ = -56\ \text{kJ}\cdot\text{mol}^{-1}$$

$$\Delta_r S^\circ = [91{,}7 + 2\times46{,}9 + 50{,}9] - [214 + 199] = 236{,}4 - 413 = -176{,}6\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -56\,000 - 298\times(-176{,}6) \approx -3{,}4\times10^{3}\ \text{J}\cdot\text{mol}^{-1}$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{3377}{8{,}31\times298}\right) \approx e^{1{,}36}$$

$$\boxed{K^\circ \approx 3{,}9}$$

**Commentaire** : K° est de l'ordre de l'unité (légèrement supérieure à 1) : à 298 K, la minéralisation du CO₂ par l'anorthite est thermodynamiquement **possible mais peu déplacée** (ΔrG° < 0 et faible) ; cinétiquement, la réaction reste lente.

## Problème 2, partie 1 — Rétrosynthèse d'analogues du péloruside A

### Q26
#### Solution
D'après l'énoncé, la liaison **③** est formée par une **réaction de métathèse** (métathèse cyclisante). La liaison **①** couple les fragments 1 et 2, et la liaison **②** fixe « l'épingle » sur le substrat. La figure 6 étant une image non OCRisée, la nature exacte (ester, éther, C–C) des liaisons ① et ② n'est pas lisible dans le texte ; au vu des fonctions disponibles dans la suite du problème (fragment 2 porteur d'alcools protégés et d'une double liaison terminale, fragment 1 porteur d'une fonction alcool et obtenu par oxydation de Wacker), les couplages usuels pour de telles liaisons sont l'**estérification** (cf. DCC/DMAP, Q40–Q42) ou la **formation d'éther (Williamson)**.

Le **fragment 1** est préparé (figure 17) à partir de l'alcool benzylique et du propanal, via l'α-méthylcinnamaldéhyde et le procédé Wacker (Q47–Q50) : c'est un motif aromatique porteur d'une **cétone méthylique** (produit de l'oxydation de Wacker) et d'une **fonction alcool**.

### Q27
#### Solution
La métathèse cyclisante qui ferme le macrocycle s'accompagne d'un **dégagement d'éthène H₂C=CH₂** : « l'épingle » doit donc porter une **double liaison C=C terminale** CH₂=CH–, par exemple :

$$\boxed{\text{épingle} = CH_2=CH-(CH_2)_n-X \quad (n \geq 1)}$$

où X est le groupe de liaison (ester, éther…) assurant la fixation ②.

### Q28
#### Solution
Les conditions optimales dépendent de la structure retenue pour l'épingle. Si l'épingle est un **acide ω-alcénoïque** CH₂=CH–(CH₂)ₙ–CO₂H et que le substrat porte un alcool, la liaison ② est une **estérification de Steglich** : DCC (1,1 éq), DMAP catalytique, CH₂Cl₂ anhydre, température ambiante (mécanisme détaillé en Q41–Q42). Si l'épingle est un **halogénure allylique** CH₂=CH–(CH₂)ₙ–X et que le substrat porte un alcool, la liaison ② est une **étherification de Williamson** : NaH (1 éq) dans le THF anhydre à 0 °C, puis ajout de l'halogénure.

### Q29
#### Solution
Il convient de réaliser les formations des liaisons **① puis ② avant la ③** : la métathèse ③ **ferme le macrocycle en dernier**, sur le précurseur linéaire diène (elle libère alors l'éthène). Entre ① et ②, on assemble d'abord les deux fragments principaux (①), puis on fixe l'épingle (②) sur le substrat assemblé, de manière à préserver les doubles liaisons terminales nécessaires à la métathèse et à ne pas les exposer aux conditions des couplages précédents. (Figure 6 image : ordre déduit de la logique de la rétrosynthèse décrite dans le texte.)

## Problème 2, partie 2 — Synthèse des fragments

### Q30
#### Solution
Le bromure d'allylmagnésium est :

$$\boxed{CH_2=CH-CH_2-MgBr}$$

**Préparation** : magnésium en copeaux et bromure d'allyle CH₂=CH–CH₂Br dans le diéthyléther (ou le THF) **anhydre**, sous **atmosphère inerte** (argon ou azote), verrerie sèche ; amorçage (diiode I₂ ou 1,2-dibromoéthane, léger chauffage) ; ajout **goutte à goutte** du bromure d'allyle pour entretenir un reflux doux ; exclusion stricte de l'eau, du CO₂ et des acides. Le réactif est utilisé in situ.

### Q31
#### Solution
L'orthoformiate HC(OEt)₃ possède un carbone « acétalique » électrophile. Le carbanion allylique du réactif de Grignard l'attaque (addition nucléophile), puis un groupe part : il y a **substitution nucléophile sur le carbone acétalique** (addition–élimination), et l'hydrolyse par NH₄Cl saturé (qui ne touche pas à l'acétal formé) donne le composé 5, acétal CH₂=CH–CH₂–CH(OEt)₂.

Parmi les groupes portés par le carbone de l'orthoformiate, c'est **OEt qui est le meilleur nucléofuge** (et non H) : la rupture de la liaison C–O libère un alcoolate EtO⁻ (charge stabilisée sur l'oxygène électronégatif, pKa de EtOH ≈ 16), alors que la rupture C–H libérerait un hydrure H⁻ (pKa de H₂ ≈ 35), base extrêmement forte et donc nucléofuge quasi impossible.

### Q32
#### Solution
Attribution des signaux (numérotation de la figure 7 : C1=C2 double liaison, C3 = CH₂ allylique, C5 = CH acétalique, C6 = OCH₂ des éthoxy) :

| δ (ppm) | Multiplicité | Intégration | Attribution |
|---|---|---|---|
| 1,20 | triplet | 6H | 2 CH₃ des groupes éthoxy |
| 2,40 | doublet de doublets (J = 7,0 ; 5,8 Hz) | 2H | H3, CH₂ allylique |
| 3,45–3,70 | quadruplet | 4H | 2 OCH₂ |
| 4,52 | triplet (J = 5,8 Hz) | 1H | H5, CH acétalique |
| 5,09 | multiplet | 2H | H1, =CH₂ |
| 5,80 | multiplet | 1H | H2, =CH– |

Justification des multiplicités : H3 (CH₂) est couplé à H2 (³J = 7,0 Hz) et à H5 (³J = 5,8 Hz) → dd ; H5 (CH) est couplé aux deux protons de H3 → triplet (J = 5,8 Hz) ; les OCH₂ sont couplés aux CH₃ → quadruplet ; les CH₃ aux OCH₂ → triplet ; les protons vinyliques H1 et H2 forment un système couplé → multiplets. Les déplacements chimiques sont cohérents avec le tableau RMN fourni (–CH–C– : 0,9–1,3 ; –CH–C=C– : 1,6–2,5 ; –CH–OR : 3,3–3,7 ; –CH=C– : 4,5–6,0 ppm).

### Q33
#### Solution
Le m-CPBA est un peracide : il **époxyde la double liaison C=C** de 5. Le composé 6 est l'époxyde correspondant, de formule C₈H₁₆O₃ :

```
          O
         / \
       CH2—CH—CH2—CH(OEt)2
```

(2-[(diéthoxyméthyl)méthyl]oxirane).

**Rôle de NaHCO₃** : base faible tampon, il neutralise l'acide m-chlorobenzoïque formé (pKa du m-CPBA = 7,6 > pKa₁ de H₂CO₃ = 6,4) et évite ainsi l'ouverture acide de l'époxyde formé.

### Q34
#### Solution
- **Verrerie** : une **ampoule à décanter** pour les lavages successifs (phases aqueuse et organique).
- **Rôle du lavage au thiosulfate de sodium** : réduire et éliminer l'oxydant résiduel (m-CPBA, pouvoir oxydant comparable à H₂O₂, E° = 1,77 V) et le diiode éventuellement formé :

$$S_2O_3^{2-} + I_2 \rightarrow S_4O_6^{2-} + 2\,I^-$$

rendu possible par les potentiels standard (E°(I₂/I⁻) = 0,63 V > E°(S₄O₆²⁻/S₂O₃²⁻) = 0,09 V).
- **Test au papier iodo-amidonné** : il révèle la présence de **diiode I₂** (ou de tout oxydant résiduel assez fort) : l'oxydant oxyde I⁻ en I₂ (H₂O₂ + 2 I⁻ + 2 H⁺ → I₂ + 2 H₂O, E° = 1,77 V > 0,63 V), et I₂ forme avec l'amidon un complexe bleu. On poursuit les lavages au thiosulfate jusqu'à test négatif.

### Q35
#### Solution
Mécanisme de 6 → 7 : attaque nucléophile de type SN2 du carbanion allylique CH₂=CH–CH₂⁻ (du réactif de Grignard) sur le **carbone le moins encombré** (primaire) de l'époxyde, avec ouverture du cycle (inversion sur ce carbone) ; l'alcoolate formé est protoné lors de l'hydrolyse (NH₄Cl) :

$$\boxed{7 = CH_2=CH-CH_2-CH_2-CH(OH)-CH_2-CH(OEt)_2}$$

**Sélectivités** : **régiosélectivité** (attaque au carbone le moins substitué de l'époxyde, règle usuelle d'ouverture par les organomagnésiens) et **stéréosélectivité** (SN2 stéréospécifique : inversion au carbone attaqué ; le centre stéréogène de l'époxyde, dont aucune liaison n'est rompue, **conserve sa configuration** — rétention).

### Q36
#### Solution
Le composé 8 est la **bromohydrine** Br–CH₂–CH(OH)–CH₂–CH(OEt)₂ (ouverture de l'époxyde par Br⁻, issu de MgBr₂). Pour le recycler en 6 : traitement par une **base forte anhydre** (NaH ou KOtBu, THF, 0 °C → température ambiante) → alcoolate → **substitution nucléophile intramoléculaire (Williamson intramoléculaire)** → reformation de l'époxyde 6, avec départ de Br⁻.

### Q37
#### Solution
Lors de la préparation d'un réactif de Grignard, la formation de MgBr₂ provient d'une **réaction de Wurtz** (couplage oxydant de deux halogénures par le magnésium) :

$$\boxed{2\ CH_2=CH-CH_2Br + Mg \rightarrow CH_2=CH-CH_2-CH_2-CH=CH_2 + MgBr_2}$$

**Dispositif limitant** : ajouter le bromure d'allyle **lentement (goutte à goutte)** sur le magnésium en **excès**, sous agitation vigoureuse et en contrôlant la température (refroidissement modéré), dans le solvant anhydre : la réaction au contact du métal (formation de RMgBr) est alors favorisée par rapport au couplage.

### Q38
#### Solution
Le composé 7 possède **un seul carbone stéréogène** (le carbone porteur de OH). Il existe donc **2 stéréoisomères de configuration** (les énantiomères R et S), et tous deux sont formés (l'époxyde 6 de départ est racémique). Ces énantiomères ont les mêmes propriétés physiques dans un environnement achiral : ils **ne sont pas séparables physiquement** par des moyens achiraux (chromatographie usuelle, distillation, RMN en solvant achiral) ; une séparation nécessite une méthode chirale (HPLC sur phase stationnaire chirale, ou dérivatisation avec un réactif énantiopur, cf. Q40).

### Q39
#### Solution
Le (2R)-6 est l'énantiomère R de l'époxyde 2-[(diéthoxyméthyl)méthyl]oxirane (substituant CH₂CH(OEt)₂ et H sur le carbone stéréogène du cycle, O reliant les deux carbones du cycle). L'ouverture par CH₂=CH–CH₂MgBr se fait par SN2 au **CH₂ terminal** du cycle (inversion sur ce carbone, non stéréogène) ; le centre stéréogène **conserve sa configuration** (aucune de ses liaisons n'est rompue). Le stéréoisomère majoritaire de 7 est donc celui de **configuration conservée** (réaction stéréospécifique) :

$$7 = CH_2=CH-CH_2-CH_2-\underset{*}{CH}(OH)-CH_2-CH(OEt)_2$$

avec le descripteur du carbone marqué * égal à celui du (2R)-6 (figure 10 image : formules spatiales de type Cram, OH et chaîne en représentation perspective).

### Q40
#### Solution
La dérivatisation de l'alcool 7 (mélange d'énantiomères) par l'acide **(R)-acétylmandélique énantiomériquement pur** conduit, par estérification, à un mélange de **diastéréoisomères** (R)-acide–(R)-7 et (R)-acide–(S)-7. Deux diastéréoisomères n'étant pas images l'un de l'autre dans un miroir, ils ont des propriétés physiques différentes, notamment des **déplacements chimiques RMN ¹H différents** : chaque énantiomère de 7 donne un jeu de signaux distinct et intégrable. Le rapport des intégrations donne le rapport des énantiomères, donc l'**excès énantiomérique** $ee = \frac{|R-S|}{R+S}$.

### Q41
#### Solution
Le site à caractère basique de la DMAP est **l'azote de la pyridine** (doublet non liant de type sp², hors du sextet aromatique ; l'azote amino est moins basique à cause de sa conjugaison avec le cycle). Mécanisme de formation de la O-acylisourée : la DMAP déprotonne l'acide RCO₂H → carboxylate RCO₂⁻ ; celui-ci attaque le **carbone central électrophile du DCC** (C=N) → intermédiaire tétraédrique → transfert de proton → **O-acylisourée** R–C(=O)–O–C(=N–Cy)–NH–Cy.

### Q42
#### Solution
Étapes de la transformation de l'O-acylisourée en ion acylium : (i) **attaque nucléophile de la DMAP** sur le carbone carbonyle de l'O-acylisourée (addition nucléophile) ; (ii) **élimination** de la dicyclohexylurée (DCU), bon groupe partant, ce qui libère l'**ion acylium** R–C≡O⁺.

Réactivité comparée : l'ion acylium est un **électrophile beaucoup plus fort** que l'acide carboxylique (charge positive délocalisée sur le carbone carbonyle, très électrodéficient), tandis que l'acide RCO₂H est un électrophile faible : c'est pourquoi l'alcool (nucléophile faible) réagit sur l'acylium formé, et non directement sur l'acide.

### Q43
#### Solution
Silylation de l'alcool de 7 par le chlorure de tert-butyldiméthylsilane, l'imidazole servant de base (piège le HCl formé et catalyse la silylation) :

$$\boxed{7\ (ROH) + TBSCl \xrightarrow{\text{imidazole, DMF}} 8\ (ROTBS) + HCl}$$

### Q44
#### Solution
Le TFA aqueux hydrolyse sélectivement l'**acétal** de 8 (le groupe TBS, plus résistant, est conservé) : le composé 9 est l'**aldéhyde** :

$$\boxed{9 = OHC-CH_2-CH(OTBS)-CH_2-CH_2-CH=CH_2}$$

**Preuves spectrales** : en RMN ¹H, le triplet à 9,71 ppm (1H) est caractéristique du proton aldéhyde –CHO (tableau : –CH=O à 9,5–10,0 ppm), couplé au CH₂ voisin ; en IR, la bande intense à 1 725 cm⁻¹ est la vibration ν(C=O) de l'aldéhyde (tableau : C=O à 1 710–1 750 cm⁻¹).

**Mécanisme** (hydrolyse acide de l'acétal) : protonation d'un oxygène de OEt → départ d'éthanol → ion oxocarbénium → attaque nucléophile de l'eau → hémiacétal → protonation → départ d'un second éthanol → aldéhyde.

### Q45
#### Solution
En milieu basique, la 3-méthylbutanone subit une **isomérisation céto-énolique** (tautomérie, via l'énolate formé par la base). Le composé **10 = formaldéhyde HCHO** : l'énolate de la 3-méthylbutanone (côté isopropyle, énolate le plus substitué) s'additionne sur HCHO (aldolisation / hydroxyméthylation) pour donner 11 = CH₃–CO–C(CH₃)₂–CH₂OH (4-hydroxy-4-méthylpentan-2-one), dont l'alcool est ensuite protégé par le TBDPSCl (imidazole, DMF) → 12.

### Q46
#### Solution
**Mécanisme 13 → 14** : le CSA (acide camphosulfonique) catalytique dans le méthanol anhydre déprotonne sélectivement le groupe **TBS** (plus labile que le TBDPS) → diol. La cétone est protonée (CSA) ; l'OH libéré attaque intramoléculairement le carbone carbonyle → **hémiacétal cyclique** (6 chaînons) ; protonation de l'OH hémiacétalique puis **départ d'eau** → **cation oxonium cyclique**. L'**élément moteur** de la formation du cation oxocarbénium cyclique est la **stabilisation par mésomérie du doublet non liant de l'oxygène du cycle** (effet +M : formes oxonium ↔ oxocarbénium), qui facilite la perte d'eau. Le méthanol s'additionne alors (**addition de type Michaël**) sur le cation oxocarbénium cyclique (modélisé par le propénal–H⁺) → dihydropyrane 14 porteur du groupe OMe.

**Orbitales frontalières** (tableau 9, propénal–H⁺) : l'interaction dominante est HOMO(MeOH, doublet n de O) – **LUMO du cation (OF2, −14,6 eV)**. Les coefficients de OF2 valent −0,33 (O1), −0,05 (C2), 0,71 (C3), 0,62 (C4) : le recouvrement est maximal sur **C4** (coefficient 0,62, signe compatible avec la HOMO du méthanol) → l'attaque nucléophile du méthanol se fait sur C4, ce qui forme la liaison C4–OMe du dihydropyrane 14.

### Q47
#### Solution
Séquence proposée (figure 17) :
1. **Oxydation** de l'alcool benzylique en benzaldéhyde : MnO₂ (ou DMP), CH₂Cl₂, température ambiante ;
2. **Aldolisation croisée** avec le propanal : base diluée (NaOH aqueux/éthanol), basse température, ajout lent du propanal (le benzaldéhyde, sans H α, ne s'autocondanse pas) → aldol Ph–CH(OH)–CH(CH₃)–CHO ;
3. **Déshydratation** (chauffage, catalyse acide ou basique) → **α-méthylcinnamaldéhyde** :

$$\boxed{Ph-CH=C(CH_3)-CHO}$$

### Q48
#### Solution
**Espèces catalytiques** : le complexe **[PdCl₄]²⁻ (Pd(II))** est le catalyseur ; **CuCl₂** est le co-oxydant (il réoxyde Pd(0) en Pd(II)) et O₂ l'oxydant terminal. Étapes du cycle (figure 18) :

- **A → B** : attaque nucléophile de l'eau sur l'alcène coordiné au Pd(II) (oxypalladation ; l'eau attaque le carbone le plus substitué de la double liaison) ;
- **C → D** : **β-élimination d'hydrure** (formation de l'énol coordiné) ;
- **D → E** : **élimination réductrice** libérant la méthylcétone et Pd(0) (puis réoxydation de Pd(0) en Pd(II) par CuCl₂).

### Q49
#### Solution
Équation bilan du procédé Wacker (notations de la figure 18) :

$$\boxed{R-CH=CH_2 + \frac{1}{2}\,O_2 \rightarrow R-CO-CH_3}$$

### Q50
#### Solution
L'isomère de fonction de la cétone méthylique R–CO–CH₃ est l'**aldéhyde linéaire** :

$$\boxed{R-CH_2-CHO}$$

Il provient du régioisomère minoritaire de l'étape **A → B** : attaque nucléophile de l'eau sur le **carbone terminal** (le moins substitué) de la double liaison, conduisant après β-élimination à l'énol R–CH=CH–OH, tautomère de l'aldéhyde R–CH₂–CHO.

## Bilan

- **Cinétique nucléaire** : loi d'ordre 1, $N(t) = N_0 e^{-\lambda t}$, $A = A_0 e^{-\lambda t}$, $T = \ln2/\lambda$ ; datation au ¹⁴C (âge ≈ 33 000 ans pour Chauvet) avec l'hypothèse A₀ constante à critiquer (calibration nécessaire, figure 1).
- **OM par la méthode des fragments** : appariement par symétrie (mêmes caractères s/a sous les plans de symétrie), OM liantes/antiliantes, 8 électrons π de CO₂ (2 liantes + 2 non liantes), ordre de liaison, HOMO non liante (CO₂⁺) ; attaque nucléophile de H₂O sur la LUMO π* de CO₂ → H₂CO₃.
- **Thermodynamique des équilibres hétérogènes** : égalité des potentiels chimiques, $s = c^\circ K^\circ P_{CO_2}/P^\circ$, Van't Hoff (ΔrH° = −21 kJ/mol → solubilité décroissante avec T, accord tableau 5), relargage par NaCl (Setchenov), effet du pH (diacide, Q17 : K° = 10⁻⁸, s ≈ 8×10⁻⁴ mol/L), diagramme d'état du CO₂ (triple, critique, supercritique), diagramme binaire et variance (eutectique 1 270 °C, paliers et ruptures de pente), K° d'une réaction solide/gaz (Q25 : K° ≈ 3,9).
- **Chimie organique** : organomagnésiens (préparation anhydre, Wurtz, attaque sur orthoformiate et époxyde), peracides (époxydation), lavages redox (thiosulfate, test iodo-amidonné), RMN ¹H (multiplicités, déplacements), stéréochimie (SN2, énantiomères/diastéréoisomères, ee par dérivatisation chirale), estérification activée (DCC/DMAP, ion acylium), protections silylées (TBS/TBDPS) et hydrolyse d'acétal (TFA → aldéhyde), tautomérie céto-énolique, aldolisation, cyclisation par cations oxonium/oxocarbénium et orbitales frontalières (HOMO nucléophile – LUMO cation), procédé Wacker (alcène terminal → méthylcétone).
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 1, 3, 4, 6, 7, 10, 17, 18 notamment) traitées par la méthode et les réponses déductibles du texte ; voir la revue pour le détail.
