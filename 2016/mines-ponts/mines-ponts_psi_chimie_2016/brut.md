# Mines-Ponts PSI — Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de chimie du concours Mines-Ponts, filière PSI, session 2016 (durée 1 h 30, ordinateur et calculatrice interdits, énoncé de 8 pages). Le problème, en quatre parties, porte sur le **béton** et le **béton armé** :

- **Partie A — Prise d'un béton** (Q1–Q2) : stœchiométrie de la réaction simplifiée de « prise » du ciment modélisé par Ca₃SiO₅, puis bilan thermique en calorimètre adiabatique pour estimer l'enthalpie standard de réaction ;
- **Partie B — Basicité d'un béton** (Q3–Q6) : titrage de la solution interstitielle (ions Ca²⁺ et HO⁻) par l'acide chlorhydrique, suivi conductimétrique ; pH de la solution, allure des courbes σ(v) et pH(v) ;
- **Partie C — Carbonatation d'un béton** (Q7–Q14) : configuration électronique du calcium, diagramme de prédominance des espèces du carbone en solution, justification thermodynamique de la carbonatation, évolution du produit de solubilité de la calcite, structure de Lewis de l'ion carbonate, volumes formulaires de la calcite et de la portlandite ;
- **Partie D — Corrosion d'un béton armé** (Q15–Q22) : degrés d'oxydation du fer, lecture du diagramme potentiel-pH, passivation, courbes densité de courant–potentiel, loi de Tafel, vitesse de réduction d'épaisseur de l'armature.

Notions mobilisées : stœchiométrie et thermochimie, acido-basicité et produits de solubilité, conductimétrie, configurations électroniques, structures de Lewis/VSEPR, cristallographie (maille, volume formulaire), oxydoréduction, diagrammes potentiel-pH, cinétique électrochimique (courbes j–E, Tafel). 22 questions en 1 h 30, soit environ 4 minutes par question : de nombreuses questions de cours rapportent directement des points (Q1, Q3, Q4, Q7, Q8, Q11, Q12, Q15, Q18).

**Limite de la source** : l'énoncé fourni est une extraction texte dont les figures sont illisibles (courbe conductimétrique σ(v), diagramme E–pH du fer, courbes j–E, libellé partiel de la relation de Tafel). Pour ces questions, la méthode est donnée et la réponse déductible des données chiffrées du texte est indiquée ; la limite est signalée dans la revue.

## Partie A — Prise d'un béton

### Q1
#### Solution
Masse molaire du ciment modélisé :

$$M(\mathrm{Ca_3SiO_5}) = 3\times 40 + 28 + 5\times 16 = 228\ \mathrm{g\cdot mol^{-1}}$$

$$n_1 = \frac{228}{228} = 1{,}00\ \mathrm{mol}\qquad n(\mathrm{H_2O}) = \frac{90}{18} = 5{,}00\ \mathrm{mol}$$

La stœchiométrie de (1) exige 6 mol d'eau pour 2 mol de ciment, soit 3 mol d'eau par mole de Ca₃SiO₅ : 1,00 mol de ciment exigerait 3,00 mol d'eau, on en dispose de 5,00.

$$\boxed{\text{Le réactif limitant est } \mathrm{Ca_3SiO_5(s)} \text{ ; l'eau est en excès}}$$

Avancement maximal : $\xi_{max} = n_1/2 = 0{,}500$ mol. État final :

| Espèce | Ca₃SiO₅(s) | H₂O(l) | Ca₃Si₂O₇·3H₂O(s) | Ca(OH)₂(s) |
|---|---|---|---|---|
| $n_f$ (mol) | 0 | 2,00 | 0,500 | 1,50 |

### Q2
#### Solution
Le calorimètre est adiabatique et la transformation a lieu à pression constante : l'enthalpie du contenu est conservée, $\Delta H = 0$. Par le cycle de Hess (réaction à la température initiale $\theta_0$, puis chauffage des espèces présentes en fin d'évolution jusqu'à $\theta_0 + \Delta\theta$) :

$$\xi\,\Delta_r H^\circ + \left(\sum n_f\,C_{p,m}\right)\Delta\theta = 0$$

$$\sum n_f\,C_{p,m} = 1{,}50\times 80 + 0{,}500\times 340 + 2{,}00\times 75 = 440\ \mathrm{J\cdot K^{-1}}$$

$$\Delta_r H^\circ = -\frac{440\times 15{,}0}{0{,}500} = -1{,}32\cdot 10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ(1) \approx -13\ \mathrm{kJ\cdot mol^{-1}}}$$

La « prise » est exothermique (soit environ −6,6 kJ par mole de Ca₃SiO₅ consommée).

## Partie B — Basicité d'un béton

### Q3
#### Solution
Réaction de titrage (acide fort H₃O⁺ sur base forte HO⁻) :

$$\mathrm{HO^-(aq) + H_3O^+(aq) = 2\,H_2O(l)}$$

Sa constante d'équilibre est l'inverse du produit ionique de l'eau à 298 K :

$$K^\circ = \frac{1}{K_e} = \frac{1}{10^{-14}}$$

$$\boxed{K^\circ = 10^{14}\ \text{à } 298\ \mathrm{K}}$$

### Q4
#### Solution
La solution recueillie à la surface du béton est modélisée par une solution saturée d'hydroxyde de calcium. Avec $s = [\mathrm{Ca^{2+}}]$ et $[\mathrm{HO^-}] = 2s$ :

$$K_s(\mathrm{Ca(OH)_2}) = [\mathrm{Ca^{2+}}]\,[\mathrm{HO^-}]^2 = 4s^3 = 5\cdot 10^{-6}$$

$$s = \left(\frac{5\cdot 10^{-6}}{4}\right)^{1/3} \approx 1{,}08\cdot 10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$[\mathrm{HO^-}] = 2s \approx 2{,}2\cdot 10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$\mathrm{pH} = 14 + \log[\mathrm{HO^-}] = 14 - 1{,}66$$

$$\boxed{\mathrm{pH} \approx 12{,}3}$$

### Q5
#### Solution
La conductivité s'écrit $\sigma = \sum_i \lambda_i\,c_i$ (loi de Kohlrausch, $\lambda_i \approx \Lambda_i^\circ$ en solution diluée). Avant l'équivalence, chaque H₃O⁺ apporté consomme un HO⁻ et ajoute un Cl⁻ : l'ion HO⁻ ($\Lambda^\circ = 19{,}8$ mS·m²·mol⁻¹) est remplacé par Cl⁻ ($\Lambda^\circ = 7{,}6$), donc $\sigma$ diminue (branche de pente négative). Après l'équivalence, H₃O⁺ ($\Lambda^\circ = 35{,}0$, le plus mobile) et Cl⁻ s'accumulent sans réagir : $\sigma$ croît fortement (branche de pente positive, plus raide). La courbe $\sigma(v)$ est donc constituée de deux droites se coupant en un minimum atteint au volume équivalent $V_e$. (La dilution des ions Ca²⁺ atténue légèrement les pentes.)

### Q6
#### Solution
Suivi pH-métrique d'un titrage base forte–acide fort : le pH vaut ≈ 12,3 au départ, décroît lentement, puis chute brutalement (saut de pH) au voisinage de l'équivalence. À l'équivalence, la solution ne contient plus que CaCl₂ (sel neutre) :

$$\boxed{\mathrm{pH}_{eq} = 7{,}00}$$

Au-delà, le pH tend vers celui du titrant : $\mathrm{pH} = -\log 0{,}50 = 0{,}30$. Allure : sigmoïde décroissante, avec une quasi-verticalité à $V_e$.

## Partie C — Carbonatation d'un béton

### Q7
#### Solution
Règles générales de remplissage de l'état fondamental : (1) les orbitales atomiques se remplissent par énergie croissante (règle de Klechkowski : 1s, 2s, 2p, 3s, 3p, 4s, 3d, …) ; (2) principe d'exclusion de Pauli : au plus deux électrons par orbitale, de spins opposés ; (3) règle de Hund : dans des orbitales dégénérées, les électrons occupent le maximum d'orbitales avec des spins parallèles.

Calcium ($Z = 20$) :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2}$$

Les deux électrons 4s sont les moins liés ; en les cédant, Ca forme Ca²⁺ de configuration $[\mathrm{Ar}]$ (1s²2s²2p⁶3s²3p⁶), configuration de gaz noble très stable. Perdre un troisième électron (couche 3p) coûterait beaucoup plus cher ($EI_3 \gg EI_1 + EI_2$) : **Ca²⁺ est donc l'ion privilégié**.

### Q8
#### Solution
Pour chaque couple acide/base, la frontière du diagramme de prédominance est la droite verticale $\mathrm{pH} = \mathrm{p}K_a$ (à $\mathrm{pH} = \mathrm{p}K_a$, les deux formes ont même concentration). D'où :

- $\mathrm{pH} < 6{,}4$ : H₂CO₃(aq) (CO₂, H₂O) prédomine ;
- $6{,}4 < \mathrm{pH} < 10{,}4$ : HCO₃⁻ prédomine ;
- $\mathrm{pH} > 10{,}4$ : CO₃²⁻ prédomine.

Dans le béton, la solution interstitielle a $\mathrm{pH} \approx 12{,}3$ (Q4), supérieur à $\mathrm{p}K_{a2} = 10{,}4$ : le dioxyde de carbone dissous en surface se trouve bien sous la forme d'ions carbonate CO₃²⁻.

### Q9
#### Solution
En milieu basique, la carbonatation correspond à la précipitation de la calcite à partir des ions présents :

$$\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) = CaCO_3(s)}$$

$$\Delta_r H^\circ = -1207 - (-543) - (-677) = +13\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = 93 - (-53) - (-57) = +203\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = 13\,000 - 298\times 203 \approx -47{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{47\,500}{8{,}3\times 298}\right) = e^{19{,}2} \approx 2\cdot 10^{8}$$

$$\boxed{K^\circ \approx 2\cdot 10^{8} \gg 1 \text{ : la carbonatation est thermodynamiquement favorisée}}$$

Complément : $K_s(\mathrm{CaCO_3}) = 3\cdot 10^{-9} \ll K_s(\mathrm{Ca(OH)_2}) = 5\cdot 10^{-6}$, donc $\mathrm{Ca(OH)_2(s) + CO_3^{2-} = CaCO_3(s) + 2\,HO^-}$ a pour constante $K = K_s(\mathrm{Ca(OH)_2})/K_s(\mathrm{CaCO_3}) \approx 1{,}7\cdot 10^{3} \gg 1$ : les ions carbonate remplacent bien les ions hydroxyde.

### Q10
#### Solution
Hypothèse simple : $\Delta_r H^\circ$ de dissolution de la calcite est indépendant de la température ($\Delta_r C_p^\circ \approx 0$, justifié par Kirchhoff : espèces condensées et ions en solution diluée, de capacités thermiques comparables). Dissolution :

$$\mathrm{CaCO_3(s) = Ca^{2+}(aq) + CO_3^{2-}(aq)}\qquad \Delta_r H^\circ_{diss} = -543 - 677 + 1207 = -13\ \mathrm{kJ\cdot mol^{-1}}$$

Par la loi de Van't Hoff, $\mathrm{d}\ln K_s/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$, d'où en intégrant :

$$\ln\frac{K_s(T)}{K_s(T_0)} = -\frac{\Delta_r H^\circ_{diss}}{R}\left(\frac{1}{T} - \frac{1}{T_0}\right)$$

Comme $\Delta_r H^\circ_{diss} < 0$, $K_s$ diminue lorsque $T$ augmente :

$$\boxed{\text{La calcite est plus soluble à froid}}$$

### Q11
#### Solution
Exemple : mise en évidence des ions Ca²⁺ en solution aqueuse — l'ajout d'une solution d'ions carbonate (par exemple Na₂CO₃) provoque un **précipité blanc de CaCO₃**, très peu soluble, alors que Ca(OH)₂ reste en solution à ces concentrations. (Autre exemple classique : l'adoucissement des eaux dures, qui élimine les ions Ca²⁺ par précipitation de CaCO₃ à la chaux.)

### Q12
#### Solution
L'ion carbonate CO₃²⁻ possède 4 + 3×6 + 2 = 24 électrons de valence. Le carbone central est lié aux trois oxygènes ; il existe **trois formes de résonance équivalentes**, chacune avec une liaison C=O et deux liaisons C–O⁻ (charges formelles : C = 0, O doublement lié = 0, chaque O simplement lié = −1). Par résonance, les trois liaisons C–O sont identiques (longueur intermédiaire).

VSEPR : entité AX₃, géométrie **trigonale plane**, angles d'environ 120°.

Moment dipolaire : les trois moments de liaison, égaux et orientés à 120° dans le plan, se compensent par symétrie :

$$\boxed{\mu = 0 \text{ : l'ion carbonate n'a pas de moment dipolaire permanent}}$$

### Q13
#### Solution
Le volume formulaire est le volume occupé par une unité de formule :

$$V_{\text{formulaire}} = \frac{M}{\rho\,N_A} = \frac{0{,}100}{2{,}7\cdot 10^{3}\times 6{,}0\cdot 10^{23}}$$

$$\boxed{V_{\text{formulaire}}(\text{calcite}) \approx 6{,}2\cdot 10^{-29}\ \mathrm{m^{3}} \;(\approx 62\ \mathrm{\AA^{3}})}$$

### Q14
#### Solution
Dans chaque feuillet, les atomes de Ca dessinent un maillage hexagonal de paramètre $a = 0{,}36$ nm. La maille primitive est un losange de côté $a$ et d'angle 60°, d'aire $\frac{\sqrt{3}}{2}a^2$, et elle contient un atome de Ca. Avec la distance inter-feuillets $d = 0{,}49$ nm :

$$V_{\text{par Ca}} = \frac{\sqrt{3}}{2}\,a^2\,d = 0{,}866\times (0{,}36\cdot 10^{-9})^2\times 0{,}49\cdot 10^{-9}$$

$$\boxed{V_{\text{formulaire}}(\text{portlandite}) \approx 5{,}5\cdot 10^{-29}\ \mathrm{m^{3}}}$$

La transformation en calcite, $\mathrm{Ca(OH)_2(s) + CO_2 \to CaCO_3(s) + H_2O}$, conserve un atome de Ca par unité de formule : le volume par Ca passe de $5{,}5\cdot 10^{-29}$ à $6{,}2\cdot 10^{-29}$ m³, soit une **augmentation d'environ 12 %**. Cette expansion volumique du solide engendre des contraintes internes, puis une fissuration : c'est la fragilisation du béton carbonaté.

## Partie D — Corrosion d'un béton armé

### Q15
#### Solution
Avec O à −II et H à +I dans ces composés : Fe(s) : 0 ; FeOOH(s) : +III ; Fe₃O₄(s) : +8/3 en moyenne, oxyde mixte FeO·Fe₂O₃ contenant un Fe(II) et deux Fe(III).

### Q16
#### Solution
Attribution usuelle des domaines (concentration de tracé 10⁻² mol·L⁻¹) : Fe(s) en bas du diagramme (faibles potentiels, **immunité**) ; Fe²⁺ à gauche (pH acides, potentiels modérés, **corrosion**) ; Fe³⁺ en haut à gauche (pH acides, potentiels élevés) ; Fe₃O₄(s) en bas à droite (pH basiques, faibles potentiels) ; FeOOH(s) en haut à droite (pH basiques, potentiels élevés, **passivation**). Raisonnement : les frontières horizontales correspondent aux couples ne mettant pas en jeu H⁺ (Fe²⁺/Fe, Fe³⁺/Fe²⁺) ; les frontières inclinées ont une pente de $-0{,}06\,(m/n)$ V/pH (m H⁺, n e⁻), par exemple FeOOH/Fe²⁺ (−0,18 V/pH) ou Fe₃O₄/Fe²⁺ (−0,06 V/pH) ; les oxydes solides sont stables en milieu basique, les ions dissous en milieu acide. (Figure du diagramme non lisible dans le texte extrait : attribution standard, justifiée par ces pentes.)

### Q17
#### Solution
En milieu fortement basique et en l'absence de dioxygène dissous, le fer métallique réagit avec l'eau en donnant la magnétite et du dihydrogène :

$$\boxed{3\,\mathrm{Fe(s)} + 4\,\mathrm{H_2O(l)} = \mathrm{Fe_3O_4(s)} + 4\,\mathrm{H_2(g)}}$$

(Demi-équations en milieu basique : $3\,\mathrm{Fe} + 8\,\mathrm{HO^-} = \mathrm{Fe_3O_4} + 4\,\mathrm{H_2O} + 8\,e^-$ et $8\,\mathrm{H_2O} + 8\,e^- = 4\,\mathrm{H_2} + 8\,\mathrm{HO^-}$.)

### Q18
#### Solution
Dans un béton armé sain (non carbonaté), la solution interstitielle est fortement basique ($\mathrm{pH} \approx 12{,}3$) : le fer s'y trouve dans son domaine de passivation (FeOOH(s)), recouvert d'un film mince d'oxyde/hydroxyde adhérent et protecteur qui isole le métal du milieu aqueux. La corrosion des armatures est alors négligeable. **Phénomène : la passivation de l'acier par le béton alcalin.**

### Q19
#### Solution
Deux courbes sur la figure : la **branche anodique** ($j > 0$), croissante avec $E$, correspond à l'oxydation du fer :

$$\mathrm{Fe = Fe^{2+} + 2\,e^-}$$

la **branche cathodique** ($j < 0$), d'autant plus négative que $E$ est faible, correspond à la réduction de l'eau :

$$\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,HO^-}$$

Le potentiel de corrosion $E_{cor}$ et la densité de courant de corrosion $j_{cor}$ se lisent à l'**intersection des deux courbes**, où les courants anodique et cathodique se compensent : $j_a(E_{cor}) = |j_c(E_{cor})| = j_{cor}$. (Figure non lisible dans le texte extrait : construction décrite ci-dessus.)

### Q20
#### Solution
Construction : porter $\log j$ en fonction de $E$. Les trois premiers points (−0,7 ; −5,7), (−0,6 ; −5,5), (−0,5 ; −5,3) sont alignés sur la droite de Tafel anodique, de pente $+2$ V⁻¹ :

$$\log j = 2E - 4{,}3$$

Les trois derniers (−0,2 ; −5,7), (−0,1 ; −6,1), (0,0 ; −6,5) sont alignés sur la droite de Tafel cathodique, de pente $-4$ V⁻¹ :

$$\log j = -4E - 6{,}5$$

Le point de corrosion est l'intersection des deux droites : $2E - 4{,}3 = -4E - 6{,}5$, soit $E = -0{,}37$ V, puis $\log j = -5{,}03$.

$$\boxed{E_{cor} \approx -0{,}37\ \mathrm{V}}$$

$$\boxed{j_{cor} \approx 9\cdot 10^{-6}\ \mathrm{A\cdot m^{-2}} \approx 1\cdot 10^{-5}\ \mathrm{A\cdot m^{-2}}}$$

### Q21
#### Solution
La corrosion du fer s'écrit $\mathrm{Fe \to Fe^{2+} + 2\,e^-}$ : une densité de courant $j_{cor}$ correspond à un flux molaire de fer dissous $j_{cor}/(2F)$ (mol·m⁻²·s⁻¹). La perte de masse surfacique vaut $M\,j_{cor}/(2F)$ et la perte de volume surfacique (donc d'épaisseur) s'en déduit par la masse volumique :

$$-\frac{de}{dt} = \frac{M\,j_{cor}}{2F\rho}$$

$$\boxed{\frac{de}{dt} = -\frac{M\,j_{cor}}{2F\rho}}$$

### Q22
#### Solution
Avec $j_{cor} = 1{,}0\cdot 10^{-5}$ A·m⁻², $M = 55$ g·mol⁻¹ $= 0{,}055$ kg·mol⁻¹, $\rho = 8000$ kg·m⁻³, $F = 96\,500$ C·mol⁻¹ :

$$\frac{de}{dt} = -\frac{0{,}055\times 1{,}0\cdot 10^{-5}}{2\times 96\,500\times 8000} = -3{,}6\cdot 10^{-16}\ \mathrm{m\cdot s^{-1}}$$

Par an (1 an ≈ 3,15·10⁷ s) :

$$\boxed{\frac{de}{dt} \approx -1{,}1\cdot 10^{-8}\ \mathrm{m\cdot an^{-1}} \approx -11\ \mathrm{nm\cdot an^{-1}} \approx -0{,}011\ \mathrm{\mu m\cdot an^{-1}}}}$$

## Bilan

- **Partie A (prise)** : tableau d'avancement et réactif limitant (Ca₃SiO₅ limitant, ξ = 0,500 mol) ; en calorimètre adiabatique à pression constante, $\Delta H = 0$ et le cycle de Hess donne $\Delta_r H^\circ(1) \approx -13$ kJ·mol⁻¹ (prise exothermique).
- **Partie B (basicité)** : titrage HO⁻/H₃O⁺, $K^\circ = 10^{14}$ ; pH d'une solution saturée de Ca(OH)₂ : $K_s = 4s^3$, pH ≈ 12,3 ; courbe σ(v) en V (HO⁻ remplacé par Cl⁻ avant $V_e$, accumulation de H₃O⁺ après) ; pH-métrie : saut de pH à $V_e$, pH_eq = 7,00.
- **Partie C (carbonatation)** : configuration de Ca (…4s²) et stabilité de Ca²⁺ ([Ar]) ; diagramme de prédominance du carbone (pKa 6,4 et 10,4, CO₃²⁻ au-delà de 10,4) ; $\mathrm{Ca^{2+} + CO_3^{2-} = CaCO_3}$, $\Delta_r G^\circ \approx -47{,}5$ kJ·mol⁻¹, $K^\circ \approx 2\cdot 10^{8}$ ; Van't Hoff avec dissolution exothermique → calcite plus soluble à froid ; Lewis de CO₃²⁻ (3 formes de résonance, trigonale plane, μ = 0) ; volumes formulaires : calcite 6,2·10⁻²⁹ m³, portlandite 5,5·10⁻²⁹ m³ → +12 % à la carbonatation (fragilisation).
- **Partie D (corrosion)** : d.o. du fer (0, +III, +8/3) ; diagramme E–pH (immunité, corrosion Fe²⁺/Fe³⁺, passivation FeOOH, Fe₃O₄ en basique) ; réaction $3\,\mathrm{Fe} + 4\,\mathrm{H_2O} = \mathrm{Fe_3O_4} + 4\,\mathrm{H_2}$ en milieu basique sans O₂ ; passivation du béton sain (pH ≈ 12,3) ; courbes j–E et point de corrosion (intersection, ou droites de Tafel en log j = f(E)) : $E_{cor} \approx -0{,}37$ V, $j_{cor} \approx 10^{-5}$ A·m⁻² ; vitesse de perte d'épaisseur $de/dt = -M j_{cor}/(2F\rho) \approx -11$ nm/an pour $j_{cor} = 10^{-5}$ A·m⁻².
- **Limites** : courbe σ(v), diagramme E–pH et courbes j–E non lisibles dans le texte extrait → méthodes données, réponses déductibles des données chiffrées (revue détaillée dans `revue_mines-ponts_psi_chimie_2016.md`).
