# CCINP PC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3422716b404f62d32930b9283575ad6ababe9331#diff-fa6cf4e72244248954847caf280d27ba4a94cf1d35ce68c4016b253693d9dfea) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2022 (PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, pour **50 questions** au total (Q1–Q50) :

- **Problème 1 — Le dioxyde de carbone** (Q1–Q25) : datation au carbone 14 (cinétique nucléaire, Q1–Q4) ; structure électronique de CO₂ par la méthode des fragments (OA/OM, symétries, orbitales frontalières, Q5–Q10) ; stockage océanique (équilibre hétérogène gaz/solution, solubilité, influence de T et du sel, pH, diagramme d'état, Q11–Q19) ; stockage géologique et minéralisation (adsorption sur le charbon, compression, ions silicatés, diagramme binaire solide–liquide, courbes d'analyse thermique, constante d'équilibre, Q20–Q25) ;
- **Problème 2 — Synthèse d'analogues du péloruside A** (Q26–Q50) : rétrosynthèse (coupures ①②③, métathèse, Q26–Q29) ; synthèse des fragments (organomagnésien, orthoformiate, époxydation, RMN, lavages redox, recyclage, stéréochimie et résolution cinétique, Q30–Q39) ; estérification (DCC/DMAP, mécanisme, mesure d'excès énantiomérique, Q40–Q42) ; protection silylée et déprotection de l'acétal (Q43–Q44) ; aldolisation, cyclisation en dihydropyrane par cations oxonium/oxocarbénium et orbitales frontalières (Q45–Q46) ; préparation du fragment 1 et procédé Wacker (Q47–Q50).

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

$$\boxed{A(t) = A_0\,e^{-\lambda t}}$$

avec $A_0 = \lambda N_0$.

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

$$
\begin{aligned}
t &= \frac{T}{\ln 2}\ln\frac{A_0}{A(t)}\\
&=\frac{5730}{\ln 2}\ln(54{,}4)
\end{aligned}
$$

$$\boxed{t \approx 3{,}3\times 10^{4}\ \text{ans} \approx 33\,000\ \text{ans}}$$

**Critiques** : la méthode suppose que l'activité initiale A₀ est égale à l'activité actuelle du carbone en équilibre avec l'atmosphère. Or la figure 1 montre que l'écart relatif Δ¹⁴C a **varié au cours du temps** (oscillations de la production de ¹⁴C dans la haute atmosphère — flux de rayonnement cosmique, activité solaire, champ magnétique terrestre — et des échanges océan/atmosphère) : la teneur initiale en ¹⁴C n'est donc pas constante, ce qui fausse l'âge brut (il faut une courbe d'étalonnage). La courbe ne remonte qu'à 8 000 av. J.-C. et ne permet donc pas de corriger directement cet âge. S'y ajoutent : le risque de contamination de l'échantillon (carbone récent ou « mort »), le fractionnement isotopique lors de la photosynthèse, et la très faible masse prélevée (10 µg), qui amplifie l'effet d'une contamination.

## Problème 1, partie 2 — Structure électronique du dioxyde de carbone

### Q5
#### Solution
Le carbone (Z = 6) a pour configuration électronique $1s^2 2s^2 2p^2$ ; ses **OA de valence** sont la 2s et les trois 2p :

- **2s** ($n=2$, $l=0$, $m_l=0$, −19,3 eV) de symétrie sphérique, avec un nœud radial séparant deux régions de signes opposés.
- **2p** ($n=2,\ l=1$, −11,7 eV) en haltères à deux lobes de signes opposés. Pour l'axe de quantification Oz, $2p_z$ correspond à $m_l=0$. Les orbitales réelles $2p_x$ et $2p_y$ combinent les états $m_l=\pm1$.

```text
2s       ( − ( + ) − )     coupe par le centre
2p_x     ( − ) · ( + )     axe x, plan nodal yOz
2p_y     ( − ) · ( + )     axe y, plan nodal xOz
2p_z     ( − ) · ( + )     axe z, plan nodal xOy
```

Le nombre quantique de spin $m_s=\pm 1/2$ caractérise l'électron.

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

Allure conventionnelle : les OM σ sont à symétrie de révolution autour de Oz (sans plan nodal contenant l'axe) ; les OM π ont un plan nodal contenant l'axe ; le symbole $\ast$ ajoute un plan nodal perpendiculaire à l'axe (entre les deux atomes).

Les oxygènes A et B sont placés dans cet ordre sur Oz. Les lobes positifs des deux OA p d'un même type pointent dans le même sens. Voici le diagramme et les phases relatives des lobes, à un signe global près.

```text
 E (eV) ↑     OM             Occupation     Combinaison
 −14,2        σ*(2pz)          [  ]         pz(A) + pz(B)
 −16,3        π*(2px,2py)     [↑ ] [↑ ]     p_i(A) − p_i(B)
 −17,1        π (2px,2py)     [↑↓] [↑↓]     p_i(A) + p_i(B)
 −18,5        σ (2pz)          [↑↓]         pz(A) − pz(B)
 −33,0        σ*(2s)           [↑↓]          s(A) −  s(B)
 −34,2        σ (2s)           [↑↓]          s(A) +  s(B)
```

Ici $p_i$ désigne $2p_x$ ou $2p_y$. Pour les deux $2p_z$, les lobes qui se font face sont de signes opposés avant combinaison. Leur différence donne donc l'OM liante. Les 12 électrons de valence laissent deux électrons célibataires dans les deux OM $\pi^\ast$.

Les signes des lobes se lisent ainsi, Oz horizontal. Pour les OM π, les deux rangées représentent les lobes situés de part et d'autre de l'axe selon x ou y.

```text
              liante              antiliante
               A    B               A    B
  σ(2s)       (+)  (+)             (+)  (−)
  σ(2pz)     − A +  + B −         − A +  − B +
               +    +               +    −
  π(2pᵢ)       A    B               A    B
               −    −               −    +
```

### Q7
#### Solution
Qualitativement, par rapport aux OA dont elles sont issues : **une OM liante est plus basse en énergie que les OA parentes, une OM antiliante est plus haute**. L'écart énergétique σ (recouvrement axial, fort) est plus grand que l'écart π (recouvrement latéral, plus faible) ; σ*(2p) est le niveau le plus haut. Les niveaux des OA s'intercalent ainsi entre ceux des OM du tableau 2.

$$E(\sigma_{2s}) < E(2s_{\mathrm O}) < E(\sigma_{2s}^\ast)$$

$$E(\sigma_{2p_z}) < E(\pi) < E(2p_{\mathrm O}) < E(\pi^\ast) < E(\sigma_{2p_z}^\ast)$$

### Q8
#### Solution
Symétrie des orbitales par rapport aux trois plans (s = symétrique, a = antisymétrique) :

| Orbitale | (Oxy) | (Oxz) | (Oyz) |
|---|---|---|---|
| C 2s | s | s | s |
| C 2pz | a | s | s |
| C 2px | s | s | a |
| C 2py | s | a | s |
| O₂ $\sigma(2s)$ et $\sigma(2p_z)$ | s | s | s |
| O₂ $\sigma^\ast(2s)$ et $\sigma^\ast(2p_z)$ | a | s | s |
| O₂ $\pi_x$ | s | s | a |
| O₂ $\pi_x^\ast$ | a | s | a |
| O₂ $\pi_y$ | s | a | s |
| O₂ $\pi_y^\ast$ | a | a | s |

La réflexion dans (Oxy) échange A et B et inverse le signe de chaque $2p_z$. Elle conserve donc $2p_z(A)-2p_z(B)$, mais change le signe de $2p_z(A)+2p_z(B)$. Les deux autres réflexions conservent les centres et inversent respectivement les $2p_y$ et les $2p_x$.

Les interactions permises par les trois symétries sont les suivantes.

- C $2s$ avec $\sigma(2s)$ et $\sigma(2p_z)$.
- C $2p_z$ avec $\sigma^\ast(2s)$ et $\sigma^\ast(2p_z)$.
- C $2p_x$ avec $\pi_x$ et C $2p_y$ avec $\pi_y$.

Les deux $\pi_i^\ast$ du fragment ne trouvent aucune OA de valence du carbone de même symétrie.

### Q9
#### Solution
Pour chaque direction $i=x,y$, l'OM $\pi_i$ du fragment (−17,1 eV) interagit avec $2p_i$ du carbone (−11,7 eV). On obtient une OM liante et une antiliante. L'OM $\pi_i^\ast$ du fragment reste à −16,3 eV et est **non liante pour C–O**.

```text
 E (eV) ↑         CO₂              x     y
  +4,85           π* antiliantes  [  ]  [  ]   BV
 −16,3            π non liantes   [↑↓]  [↑↓]   HO
 −21,5            π liantes       [↑↓]  [↑↓]
```

Les 8 électrons π remplissent les OM liantes (4 e⁻) et non liantes (4 e⁻). Dans le décompte formel, l'ordre de liaison π vaut $(4-0)/2 = 2$ pour la molécule, soit **1 par liaison C–O**, qui s'ajoute à la liaison σ : chaque liaison C–O est double (ordre 2), ce qui est cohérent avec la longueur 118 pm. Dans CO₂⁺, l'électron arraché provient de la **HOMO π non liante**, qui n'a pas de caractère liant C–O : l'ordre de liaison est inchangé, d'où une longueur de liaison très comparable (116 pm).

### Q10
#### Solution
La formation de H₂CO₃ par dissolution de CO₂ dans l'eau est une **attaque nucléophile de l'eau sur le carbone de CO₂** : l'orbitale frontalière du CO₂ à considérer est sa **LUMO, l'OM $\pi^\ast$ C=O** (à +4,85 eV). Le recouvrement HOMO(H₂O, doublet n de l'oxygène)–LUMO(CO₂) commande la réaction.

Mécanisme : le doublet non liant de H₂O attaque le carbone électrophile de CO₂ (via la π*), les électrons de la liaison π C=O se déplacent sur l'oxygène, ce qui donne l'intermédiaire à charges opposées $\mathrm{H_2O^+{-}C(=O){-}O^-}$. Un proton passe ensuite du groupe $\mathrm{OH_2^+}$ à $\mathrm{O^-}$, éventuellement par l'intermédiaire de l'eau. On obtient ainsi l'acide carbonique.

$$CO_2 + H_2O \rightarrow H_2CO_3$$

## Problème 1, partie 3 — Stockage océanique du dioxyde de carbone

### Q11
#### Solution
H₂CO₃ et H₂O portent des liaisons O–H polarisées et des doublets libres sur les oxygènes. Chaque molécule peut donner et recevoir des **liaisons hydrogène**, par exemple entre un groupe O–H de l'eau et l'oxygène du carbonyle, ou entre un O–H de l'acide et l'oxygène de l'eau. Les deux molécules sont polaires et polarisables. Il existe aussi des interactions de Keesom (dipôles permanents), de Debye (induction) et de London (dispersion).

### Q12
#### Solution
À l'équilibre de (1), à T et P fixées, $\Delta_r G=0$, donc

$$\boxed{\mu_{\mathrm{CO_2(g)}}+\mu_{\mathrm{H_2O(\ell)}}=\mu_{\mathrm{H_2CO_3(aq)}}}$$

À 1 bar, l'activité du solvant est assimilée à 1, d'où $\mu_{\mathrm{H_2O(\ell)}}\simeq\mu^\circ_{\mathrm{H_2O(\ell)}}$. Pour le gaz parfait et le soluté infiniment dilué de concentration $c$, il vient

$$\mu^\circ_{\mathrm{CO_2(g)}} + RT\ln\frac{P_{CO_2}}{P^\circ} +\mu^\circ_{\mathrm{H_2O(\ell)}} = \mu^\circ_{\mathrm{H_2CO_3(aq)}} + RT\ln\frac{c}{c^\circ}$$

### Q13
#### Solution
En regroupant les potentiels standard de Q12 et en posant $s=c$, on obtient

$$\ln\frac{s}{c^\circ}=\ln\frac{P_{CO_2}}{P^\circ}-\frac{\Delta_r G^\circ(T)}{RT}$$

Avec $K^\circ(T)=\exp[-\Delta_r G^\circ(T)/(RT)]$, on en déduit

$$\boxed{s(T,P_{CO_2})=c^\circ K^\circ(T)\frac{P_{CO_2}}{P^\circ}}$$

À 298 K, on trouve $s\ (\text{mol}\cdot\text{L}^{-1}) = 10^{-1{,}6} \times P_{CO_2}\ (\text{bar})$ (avec $c^\circ = 1\ \text{mol}\cdot\text{L}^{-1}$ et $P^\circ = 1$ bar).

### Q14
#### Solution
D'après le tableau 4, pour la réaction (1) :

$$\Delta_r H^\circ = \Delta_f H^\circ(H_2CO_3 aq) - \Delta_f H^\circ(CO_2 g) - \Delta_f H^\circ(H_2O\ l) = -700 + 394 + 285$$

$$\boxed{\Delta_r H^\circ = -21\ \text{kJ}\cdot\text{mol}^{-1} < 0}$$

La dissolution est **exothermique**. Par la loi de Van't Hoff, $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_r H^\circ}{RT^2} < 0$ : K° **diminue** lorsque T augmente, donc la solubilité diminue à pression partielle de CO₂ fixée. Quantitativement, entre 50 °C (323 K) et 100 °C (373 K) :

$$\ln\frac{K^\circ(373)}{K^\circ(323)} = -\frac{\Delta_r H^\circ}{R}\left(\frac{1}{373}-\frac{1}{323}\right) = -\frac{21\,000}{8{,}31}\times\frac{50}{323\times373} \approx -1{,}05$$

$$\frac{K^\circ(373)}{K^\circ(323)} \approx e^{-1{,}05} \approx 0{,}35$$

K° est divisée par environ 2,9 entre 50 °C et 100 °C. C'est en **accord qualitatif avec le tableau 5** (à CNaCl = 0 et pressions comparables, la fraction molaire dissoute passe de 0,014 à 0,008 à ≈ 50 bar, de 0,020 à 0,014 à ≈ 100 bar, de 0,023 à 0,020 à ≈ 200 bar) : la solubilité du CO₂ diminue bien quand la température augmente. Les rapports des fractions molaires valent environ 0,57, 0,70 et 0,87. Aux fortes pressions du tableau, on ne peut pas attendre un accord quantitatif avec le modèle de gaz parfait et de solution infiniment diluée.

### Q15
#### Solution
Le **relargage** (salting out) consiste à ajouter un sel (ici NaCl) dans la phase aqueuse : cela diminue la solubilité de nombreux solutés organiques neutres, ce qui « chasse » le soluté organique vers la phase organique lors d'une extraction liquide–liquide et améliore le rendement d'extraction.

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

La concentration de l'espèce dominante vérifie

$$K^\circ = \frac{[HCO_3^-]/c^\circ \cdot [H_3O^+]/c^\circ}{P_{CO_2}/P^\circ}$$

$$
\begin{aligned}
{}[HCO_3^-]&=K^\circ\frac{P_{CO_2}}{P^\circ}\frac{(c^\circ)^2}{[H_3O^+]}\\
&=10^{-8}\times4{,}0\times10^{-4}\times10^{8{,}3}\ \mathrm{mol\,L^{-1}}\\
&\simeq 7{,}98\times10^{-4}\ \mathrm{mol\,L^{-1}}
\end{aligned}
$$

En ne retenant que l'hydrogénocarbonate, on trouverait $s\simeq8{,}0\times10^{-4}\ \mathrm{mol\,L^{-1}}$. Les rapports $[H_2CO_3]/[HCO_3^-]=10^{6{,}4-8{,}3}$ et $[CO_3^{2-}]/[HCO_3^-]=10^{8{,}3-10{,}3}$ permettent de calculer la solubilité totale.

$$s=[HCO_3^-]\left(1+10^{-1{,}9}+10^{-2}\right)$$

$$\boxed{s\simeq 8{,}2\times10^{-4}\ \mathrm{mol\,L^{-1}}}$$

### Q18
#### Solution
D'après les masses volumiques du tableau 6 : **I = gaz** (1,75–1,84 kg·m⁻³), **II = liquide** (920–1100 kg·m⁻³), **III = solide** (1 560 kg·m⁻³), **IV = fluide supercritique** (379–480 kg·m⁻³). Sur le diagramme (P, T) du CO₂ (figure 3) : **A = point triple** (5,18 bar ; −56,6 °C) et **B = point critique** (73,8 bar ; 31,1 °C) — valeurs usuelles du CO₂.

### Q19
#### Solution
Le point (4 °C, 300 bar) appartient au domaine II de la figure 3. Le CO₂ est donc **liquide**. La plage de masses volumiques du CO₂ liquide (920 à 1 100 kg·m⁻³) recouvre celle de l'eau de mer (1 020 à 1 030 kg·m⁻³). Si le CO₂ est localement plus dense que l'eau, il peut s'accumuler au fond et le stockage est alors envisageable. S'il est moins dense, il remonte. **Le tableau 6 ne suffit pas à garantir la stabilité des lacs** à cette profondeur.

## Problème 1, partie 4 — Stockage géologique et minéralisation

### Q20
#### Solution
Sur les isothermes d'adsorption à 40 °C (figure 4), à pression égale la quantité adsorbée de CO₂ est nettement supérieure à celle de CH₄, elle-même supérieure à celle de N₂ : le charbon a une **affinité d'adsorption CO₂ > CH₄ > N₂**. L'injection de CO₂ dans une veine de charbon inexploitée déplace donc le méthane adsorbé : **oui, c'est une alternative intéressante** (récupération assistée du méthane de houille). Le gaz récupéré en surface est du **méthane CH₄** (gaz naturel), plus ou moins mélangé de N₂ et de CO₂. Vers 60 bar, on lit environ 26, 15 et 6 m³ par tonne de charbon pour CO₂, CH₄ et N₂ respectivement. La courbe du CO₂ s'arrête avant 100 bar.

### Q21
#### Solution
À 100 bar et 40 °C : T = 40 °C > Tc = 31,1 °C (et P > Pc = 73,8 bar) → le CO₂ est à l'état de **fluide supercritique** (domaine IV), de masse volumique ρ = 379–480 kg·m⁻³.

Pour 1 tonne (1 000 kg) de CO₂, initialement à 15 °C (288 K) et 1 bar, gaz parfait : n = 1 000/(44,0×10⁻³) = 2,27×10⁴ mol, donc :

$$V_i = \frac{nRT}{P} = \frac{2{,}27\times10^{4} \times 8{,}31 \times 288}{10^{5}} \approx 5{,}4\times10^{2}\ \text{m}^{3}$$

Volume final supercritique :

$$V_f = \frac{m}{\rho} = \frac{1000}{379\ \text{à}\ 480} \approx 2{,}1\ \text{à}\ 2{,}6\ \text{m}^{3}$$

$$\boxed{\Delta V \approx -5{,}4\times10^{2}\ \text{m}^{3} \quad\text{(volume divisé par environ 200 à 260)}}$$

### Q22
#### Solution
L'électroneutralité de la diopside puis de l'anorthite impose, avec Ca²⁺, Mg²⁺ et Al³⁺,

$$
\begin{aligned}
2+2+2x&=0\\
2+2\times3+2y&=0
\end{aligned}
$$

On obtient **x = −2 pour SiO₃²⁻** et **y = −4 pour SiO₄⁴⁻**.

```text
      O                 O⁻
      ║                 │
 ⁻O ─ Si ─ O⁻      ⁻O ─ Si ─ O⁻
                        │
                        O⁻
```

Chaque O⁻ porte trois doublets libres et l'oxygène doublement lié en porte deux. Dans SiO₃²⁻ (24 électrons de valence), la double liaison peut être placée sur chacun des trois oxygènes. Les trois formes mésomères équivalentes donnent un ordre moyen de **4/3**. Dans SiO₄⁴⁻ (32 électrons), l'octet du silicium est satisfait par quatre liaisons simples d'ordre **1**. Les liaisons Si–O sont donc **plus courtes dans SiO₃²⁻**.

### Q23
#### Solution
Diagramme isobare binaire (T, fraction massique en diopside w) : deux branches de liquidus partant des températures de fusion des corps purs — **1 390 °C** pour la diopside (w = 1) et **1 550 °C** pour l'anorthite (w = 0) — se rejoignant au **point eutectique E (1 270 °C, w = 0,60)**. Domaines :

- au-dessus du liquidus : liquide homogène L ;
- entre le liquidus et 1 270 °C : L + diopside(s) pour w > 0,60 ; L + anorthite(s) pour w < 0,60 ;
- en dessous de 1 270 °C : solide = mélange des deux cristaux diopside(s) + anorthite(s).

On note A l'anorthite solide et D la diopside solide. La température et la composition communes des premières gouttes de liquide caractérisent un eutectique simple.

```text
T (°C)
     ↑
1550 ●
     │╲
     │  ╲           L
     │     ╲
1390 │        ╲                   ●
     │           ╲             ╱  │
     │  L + A       ╲       ╱     │
     │                ╲ E ╱  L + D│
1270 ├─────────────────●──────────┤
     │          A + D             │
     └────────────────────────────┴──→ w
     0               0,60         1
```

Les solides sont purs, de fractions massiques en diopside $w_A=0$ et $w_D=1$. Dans le domaine liquide, $w_L=w$. Dans chaque domaine biphasé liquide–solide, l'intersection de l'horizontale à la température considérée avec la branche du liquidus donne $w_L$. Le liquide est enrichi en diopside par rapport au mélange dans L + A et appauvri dans L + D. Sur le palier à 1 270 °C, le liquide de composition $w_L=0{,}60$ coexiste avec A et D.

### Q24
#### Solution
```text
  w = 0,60                       w = 0,20
  T (°C)                         T (°C)
       ↑                              ↑
       │╲ L                           │╲ L
       │ ╲                         T₁ │ ●
       │  ╲                           │   ╲    L + A
       │   ╲  L + A + D               │      ╲     L + A + D
  1270 │    ●───────────●        1270 │         ●──────●
       │                 ╲ A + D      │                 ╲ A + D
       └────────────────────→ t       └────────────────────→ t
```

**w = 0,60 (composition eutectique)** : le liquide refroidit sans changement jusqu'à 1 270 °C, puis **palier à 1 270 °C** pendant la cristallisation eutectique simultanée (L → diopside + anorthite), puis refroidissement du mélange des deux solides.

**w = 0,20** : le liquide refroidit jusqu'au liquidus (T₁ > 1 270 °C, branche anorthite puisque w < 0,60) : **rupture de pente** (début de la cristallisation primaire de l'anorthite ; le liquide s'appauvrit en anorthite) ; à 1 270 °C, **palier eutectique** (L + anorthite + diopside) jusqu'à épuisement du liquide ; puis refroidissement du solide (anorthite + diopside).

À pression fixée, les deux paramètres intensifs du liquide sont $T$ et $w_L$. L'équilibre avec A impose $\mu_A^\ell=\mu_A^s$, donc il reste un degré de liberté.

À puissance de refroidissement constante, la chaleur libérée par la cristallisation ralentit la baisse de température à partir de $T_1$. Quand D apparaît, la condition supplémentaire $\mu_D^\ell=\mu_D^s$ fixe à la fois $T$ et $w_L$. La température reste à 1 270 °C tant que les trois phases coexistent, puis redescend dès que le liquide est épuisé.

### Q25
#### Solution
Pour la réaction (2) à 298 K, d'après le tableau 4 :

$$\Delta_r H^\circ = [-1210 + 2(-905) + (-1675)] - [-394 + (-4245)] = -4695 + 4639$$

$$\Delta_r H^\circ = -56\ \text{kJ}\cdot\text{mol}^{-1}$$

$$
\begin{aligned}
\Delta_r S^\circ&=[91{,}7+2\times46{,}9+50{,}9]-[214+199]\\
&=236{,}4-413\\
&=-176{,}6\ \mathrm{J\,K^{-1}\,mol^{-1}}
\end{aligned}
$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -56\,000 - 298\times(-176{,}6) \approx -3{,}4\times10^{3}\ \text{J}\cdot\text{mol}^{-1}$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{3373{,}2}{8{,}31\times298}\right) \approx e^{1{,}36}$$

$$\boxed{K^\circ \approx 3{,}9}$$

Les solides purs ont une activité égale à 1. En assimilant le CO₂ à un gaz parfait, on a $Q_r=P^\circ/P_{CO_2}$. La coexistence des phases impose donc

$$P_{\mathrm{CO_2},\text{éq}}=\frac{P^\circ}{K^\circ}\simeq 0{,}26\ \mathrm{bar}.$$

**Au-dessus de cette pression partielle**, $Q_r<K^\circ$ et la minéralisation est favorisée. La constante seule ne donne ni le taux de conversion ni la vitesse.

## Problème 2, partie 1 — Rétrosynthèse d'analogues du péloruside A

### Q26
#### Solution
La liaison **①** est une liaison C–C formée par **aldolisation croisée**. L'énolate de la méthylcétone du fragment 1, formé du côté méthyle, attaque le carbone de l'aldéhyde du fragment 2. Après protonation, on obtient la β-hydroxycétone de la figure 6. La liaison **②** est la liaison O–C(=O) formée par **estérification** de l'alcool du fragment 1.

Le **fragment 1** est donc le suivant, avec R₄ = Ph pour la synthèse de la figure 17. Dans les schémas topologiques, chaque point ● représente un carbone avec ses hydrogènes implicites.

```text
R₄      ●
  ╲    ╱
   ●══●   ●   ●
       ╲ ╱ ╲ ╱
        ●   ●
        │   ║
        OH  O
```

$$\boxed{\mathrm{R_4{-}CH{=}C(CH_3){-}CH(OH){-}CH_2{-}CO{-}CH_3}}$$

### Q27
#### Solution
Le départ d'éthène lors de la métathèse ③ indique que chaque partenaire apporte une double liaison terminale. Sur la figure 6, le carbone vinylique de l'épingle est directement lié au carbonyle. On peut donc choisir **l'acide acrylique**.

```text
      O
      ║
●══●──●──OH
```

$$\boxed{\mathrm{CH_2{=}CH{-}CO_2H}}$$

### Q28
#### Solution
On fait réagir le fragment 1 avec l'acide acrylique en présence de **DCC** (environ 1,1 équivalent) et de **DMAP** en quantité catalytique dans CH₂Cl₂ anhydre, à température ambiante. Cette **estérification de Steglich** (Q41–Q42) active l'acide et permet de former l'acrylate CH₂=CH–C(=O)–O–R sans chauffage en milieu fortement acide. R–OH désigne ici le fragment 1.

### Q29
#### Solution
On privilégie **② puis ①**, avant la fermeture du cycle par métathèse ③. La fixation de l'épingle sur l'unique OH du fragment 1 évite la concurrence de l'alcool supplémentaire que formerait l'aldolisation. Elle évite aussi que l'alcool libre consomme la base destinée à former l'énolate. L'aldolisation doit alors être conduite sélectivement sur la méthylcétone en préservant l'acrylate.

## Problème 2, partie 2 — Synthèse des fragments

### Q30
#### Solution
Le bromure d'allylmagnésium est :

```text
●══●
    ╲
     ●──MgBr
```

$$\boxed{CH_2=CH-CH_2-MgBr}$$

**Préparation** : magnésium en copeaux et bromure d'allyle CH₂=CH–CH₂Br dans le diéthyléther (ou le THF) **anhydre**, sous **atmosphère inerte** (argon ou azote), verrerie sèche ; amorçage (diiode I₂ ou 1,2-dibromoéthane, léger chauffage) ; ajout **goutte à goutte** du bromure d'allyle pour entretenir un reflux doux ; exclusion stricte de l'eau, du CO₂ et des acides. Le réactif est utilisé in situ.

### Q31
#### Solution
L'orthoformiate **4** de la figure 7 est **HC(OEt)₂(OPh)**. Le groupe allyle nucléophile du magnésien remplace le groupe phénoxy sur le carbone central électrophile. C'est une **substitution nucléophile** sur un carbone saturé. Après traitement par NH₄Cl aqueux, on isole 5, CH₂=CH–CH₂–CH(OEt)₂.

**Le phénolate PhO⁻ est meilleur nucléofuge que l'éthanolate EtO⁻.** Sa charge négative est délocalisée par mésomérie sur le cycle aromatique, alors que celle de l'éthanolate reste localisée sur l'oxygène. Le phénolate est donc plus stable et moins basique.

### Q32
#### Solution
Attribution des signaux (numérotation de la figure 7 : C1=C2 double liaison, C3 = CH₂ allylique, C4 = CH acétalique, C5 = OCH₂ et C6 = CH₃ des éthoxy) :

| δ (ppm) | Multiplicité | Intégration | Attribution |
|---|---|---|---|
| 1,20 | triplet | 6H | H6, deux CH₃ des groupes éthoxy |
| 2,40 | doublet de doublets (J = 7,0 ; 5,8 Hz) | 2H | H3, CH₂ allylique |
| 3,45–3,70 | quadruplet | 4H | H5, deux OCH₂ |
| 4,52 | triplet (J = 5,8 Hz) | 1H | H4, CH acétalique |
| 5,09 | multiplet | 2H | H1, =CH₂ |
| 5,80 | multiplet | 1H | H2, =CH– |

Justification des multiplicités : H3 (CH₂) est couplé à H2 (³J = 7,0 Hz) et à H4 (³J = 5,8 Hz) → dd ; H4 (CH) est couplé aux deux protons de H3 → triplet (J = 5,8 Hz) ; les OCH₂ sont couplés aux CH₃ → quadruplet ; les CH₃ aux OCH₂ → triplet. Les déplacements chimiques sont cohérents avec le tableau RMN fourni (–CH–C– : 0,9–1,3 ; –CH–C=C– : 1,6–2,5 ; –CH–OR : 3,3–3,7 ; –CH=C– : 4,5–6,0 ppm).

Les deux H1 ne sont pas équivalents. Ils sont couplés entre eux et l'un est cis, l'autre trans par rapport à H2, d'où deux couplages vicinaux différents. H2 est aussi couplé aux deux H3. Cela rend compte des multiplets à 5,09 et 5,80 ppm.

### Q33
#### Solution
Le m-CPBA est un peracide : il **époxyde la double liaison C=C** de 5. Le composé 6 est l'époxyde correspondant, de formule C₈H₁₆O₃ :

```text
  O           OEt
 ╱ ╲          │
●───●────●────●
              │
              OEt
```

Il s'agit du 2-(2,2-diéthoxyéthyl)oxirane.

L'hydrogénocarbonate neutralise l'acide m-chlorobenzoïque formé, avec dégagement de CO₂. Il limite ainsi l'ouverture acide de l'époxyde et l'hydrolyse de l'acétal. Le pKa de 7,6 est celui du **peracide**. Pour le transfert de son proton à HCO₃⁻, la constante vaut $10^{6{,}4-7{,}6}\simeq0{,}063$. Ce transfert est donc défavorisé dans les conditions standard.

### Q34
#### Solution
Les lavages des phases organique et aqueuse se font dans une **ampoule à décanter**.

Le **thiosulfate** réduit l'excès de m-CPBA. Le pouvoir oxydant de ce dernier est comparable à celui de H₂O₂ (1,77 V), très supérieur à celui du couple S₄O₆²⁻/S₂O₃²⁻ (0,09 V). En notant Ar le groupe m-chlorophényle, le bilan écrit en milieu acide est

$$\mathrm{ArCO_3H + 2\,S_2O_3^{2-} + 2\,H^+ \longrightarrow ArCO_2H + S_4O_6^{2-} + H_2O}.$$

Le **papier iodo-amidonné** apporte les ions iodure. Un oxydant résiduel tel que le peracide peut les oxyder en diiode car $1{,}77>0{,}63$ pour les potentiels en volts du tableau 8.

$$\mathrm{ArCO_3H + 2\,I^- + 2\,H^+ \longrightarrow ArCO_2H + I_2 + H_2O}.$$

En présence d'iodure, le diiode forme notamment I₃⁻, à l'origine de la coloration bleue avec l'amidon. Un test positif signale donc un **excès d'oxydant**. On renouvelle les lavages jusqu'à un test négatif.

### Q35
#### Solution
Le carbone allylique lié au magnésium est nucléophile. Le doublet de la liaison C–Mg forme une liaison C–C avec le **CH₂ primaire C1** de l'époxyde, par attaque arrière de type $\mathrm{S_N2}$. Simultanément, le doublet de la liaison C1–O se déplace sur l'oxygène. L'alcoolate magnésien obtenu est protoné par NH₄⁺ lors de l'hydrolyse.

$$\boxed{7 = CH_2=CH-CH_2-CH_2-CH(OH)-CH_2-CH(OEt)_2}$$

L'ouverture est **régiosélective** (attaque en C1, le carbone le moins encombré) et **chimiosélective** (l'acétal reste intact). La géométrie du centre stéréogène C2 est conservée. Le carbone attaqué porte deux hydrogènes identiques et l'ouverture du mélange racémique ne privilégie aucun énantiomère de 7.

### Q36
#### Solution
Le composé 8 est la **bromohydrine** Br–CH₂–CH(OH)–CH₂–CH(OEt)₂ (ouverture de l'époxyde par Br⁻, issu de MgBr₂). Pour le recycler en 6 : traitement par une **base forte anhydre** (NaH ou KOtBu, THF, 0 °C → température ambiante) → alcoolate → **substitution nucléophile intramoléculaire (Williamson intramoléculaire)** → reformation de l'époxyde 6, avec départ de Br⁻.

### Q37
#### Solution
La réaction parasite est le **couplage de Wurtz** entre le magnésien déjà formé et le bromure d'allyle encore présent, avec $\mathrm{R=CH_2{=}CH{-}CH_2}$ pour le groupe allyle.

$$\boxed{\mathrm{RMgBr + RBr \longrightarrow R{-}R + MgBr_2}}$$

En incluant la formation de RMgBr à partir de Mg et de RBr, le bilan est le suivant.

$$\mathrm{2\,RBr+Mg\longrightarrow CH_2{=}CH{-}CH_2{-}CH_2{-}CH{=}CH_2+MgBr_2}$$

**Dispositif limitant** : utiliser une **ampoule de coulée** pour ajouter le bromure d'allyle **lentement (goutte à goutte)** sur le magnésium en **excès**, sous agitation vigoureuse et en contrôlant la température (refroidissement modéré), dans le solvant anhydre : la réaction au contact du métal (formation de RMgBr) est alors favorisée par rapport au couplage.

### Q38
#### Solution
Le composé 7 possède **un seul carbone stéréogène** (le carbone porteur de OH). Il existe donc **2 stéréoisomères de configuration** (les énantiomères R et S), et tous deux sont formés (l'époxydation des deux faces de 5 en milieu achiral donne 6 racémique). Ces énantiomères ont les mêmes températures de changement d'état et la même affinité pour une phase stationnaire achirale : ils **ne sont pas séparables physiquement** par des moyens achiraux (chromatographie usuelle, distillation) ; une séparation nécessite une méthode chirale (HPLC sur phase stationnaire chirale, ou dérivatisation avec un réactif énantiopur, cf. Q40).

### Q39
#### Solution
On pose $\mathrm{X=CH_2{-}CH(OEt)_2}$, chaîne commençant en C3 de la figure 7. Dans les deux représentations de Cram, le triangle plein dirige X vers l'observateur et les pointillés dirigent H vers l'arrière. Les deux liaisons supérieures sont dans le plan.

```text
    (2R)-6                      7 majoritaire

   O─────CH₂                 HO       CH₂─CH₂─CH═CH₂
    ╲   ╱                      ╲     ╱
      C*                          C*
     ▲  ⋱                        ▲  ⋱
    X     H                     X     H
```

Dans **(2R)-6**, les priorités en C2 sont O > C1 > C3 > H. En effet, C1 est lié à (O, H, H) et C3 à (C, H, H). Avec H à l'arrière, le sens O → C1 → C3 est horaire.

L'attaque en C1 rompt C1–O et **conserve la disposition spatiale en C2**. Dans 7, les deux CH₂ voisins du centre portent chacun (C, H, H). Au rang suivant, on compare (O, O, H) côté acétal à (C, H, H) côté alcène. Les priorités deviennent OH > C3 > C1 > H. La permutation des priorités 2 et 3 donne donc **le descripteur S pour le centre de 7**.

### Q40
#### Solution
La dérivatisation de l'alcool 7 (mélange d'énantiomères) par l'acide **(R)-acétylmandélique énantiomériquement pur** conduit, par estérification, à un mélange de **diastéréoisomères** (R)-acide–(R)-7 et (R)-acide–(S)-7. Deux diastéréoisomères n'étant pas images l'un de l'autre dans un miroir, ils ont des propriétés physiques différentes, notamment des **déplacements chimiques RMN ¹H différents** : chaque énantiomère de 7 donne un jeu de signaux distinct et intégrable.

Si l'estérification est quantitative et sans racémisation, les intégrales $I_R$ et $I_S$ de deux signaux résolus correspondant au même nombre de protons donnent les proportions des deux énantiomères initiaux de 7. L'**excès énantiomérique** vaut alors

$$\boxed{ee=\frac{|I_R-I_S|}{I_R+I_S}}$$

### Q41
#### Solution
Le site basique de la DMAP est **l'azote du cycle pyridinique**. Son doublet est extérieur au sextet aromatique, tandis que le doublet de l'autre azote est délocalisé par conjugaison avec le cycle.

1. La DMAP capte le proton de RCO₂H et donne DMAPH⁺ et RCO₂⁻.
2. Un doublet de l'oxygène du carboxylate attaque le carbone central électrophile de Cy–N=C=N–Cy. Le doublet π d'une liaison C=N passe sur l'azote. On obtient $\mathrm{R{-}C(=O){-}O{-}C(=N{-}Cy){-}N^-{-}Cy}$, dont le carbone attaqué est trigonal.
3. L'azote chargé négativement capte le proton de DMAPH⁺. La DMAP est régénérée et on obtient l'**O-acylisourée** $\mathrm{R{-}C(=O){-}O{-}C(=N{-}Cy){-}NH{-}Cy}$.

### Q42
#### Solution
L'espèce appelée « ion acylium » dans la figure 12 est un **ion acylpyridinium** $\mathrm{[R{-}C(=O){-}DMAP]^+}$, lié par l'azote du cycle.

1. **Addition nucléophile** de la DMAP sur le carbonyle de l'O-acylisourée, avec formation d'un intermédiaire tétraédrique.
2. **Élimination** avec reformation du carbonyle et départ de l'anion $\mathrm{{}^{-}O{-}C(=N{-}Cy){-}NH{-}Cy}$, qui donnera la dicyclohexylurée après protonation et tautomérie.

Le groupe pyridinium chargé positivement appauvrit le carbone du carbonyle en électrons. L'alcool peut l'attaquer, puis la DMAP peut partir sous forme neutre. Dans l'acide carboxylique, le groupe OH stabilise le carbonyle par donation d'un doublet et HO⁻ est un mauvais groupe partant. **L'acylpyridinium est donc beaucoup plus réactif envers l'alcool.**

### Q43
#### Solution
Le numéro **8** désigne ici l'éther silylé de la figure 13, distinct de la bromohydrine de la figure 8. On note ROH l'alcool 7 et ROTBS l'éther 8. L'imidazole, noté Im, capte le proton libéré lors de la silylation.

$$\boxed{\mathrm{ROH + TBSCl + Im}\xrightarrow{\mathrm{DMF}}\mathrm{ROTBS + ImH^+ + Cl^-}}$$

### Q44
#### Solution
Le TFA aqueux hydrolyse sélectivement l'**acétal** de 8 (le maintien du groupe OTBS est confirmé par la structure de 13, figure 15) : le composé 9 est l'**aldéhyde** :

$$\boxed{9 = OHC-CH_2-CH(OTBS)-CH_2-CH_2-CH=CH_2}$$

```text
O   OTBS
║   │
●   ●   ●
 ╲ ╱ ╲ ╱ ╲
  ●   ●   ●══●
```

**Preuves spectrales** : en RMN ¹H, le triplet apparent à 9,71 ppm (1H) est caractéristique du proton aldéhyde –CHO (tableau : –CH=O à 9,5–10,0 ppm), couplé au CH₂ voisin ; en IR, la bande intense à 1 725 cm⁻¹ est la vibration ν(C=O) de l'aldéhyde (tableau : C=O à 1 710–1 750 cm⁻¹). Le triplet observé s'explique par deux constantes de couplage voisines avec les protons du CH₂ adjacent.

**Mécanisme.** Sur l'acétal R–CH(OEt)₂, la protonation d'un oxygène éthoxy permet le départ d'éthanol. L'eau attaque le carbone de l'ion oxocarbénium $\mathrm{R{-}CH{=}O^+{-}Et}$. Une déprotonation donne l'hémiacétal R–CH(OH)(OEt). La protonation du groupe éthoxy restant permet le départ d'une seconde molécule d'éthanol, tandis qu'un doublet de l'oxygène du OH reforme le carbonyle. L'aldéhyde protoné $\mathrm{R{-}CH{=}OH^+}$ perd un proton, ce qui régénère le catalyseur acide.

### Q45
#### Solution
En milieu basique, la 3-méthylbutanone subit une **isomérisation céto-énolique** (tautomérie, via l'énolate formé par la base). Le composé **10 = formaldéhyde HCHO** : l'énolate de la 3-méthylbutanone (côté isopropyle, énolate le plus substitué) s'additionne sur HCHO (aldolisation / hydroxyméthylation) pour donner 11 = CH₃–CO–C(CH₃)₂–CH₂OH (4-hydroxy-3,3-diméthylbutan-2-one), dont l'alcool est ensuite protégé par le TBDPSCl (imidazole, DMF) → 12.

### Q46
#### Solution
**Formation de l'oxonium.** Le CSA dans le méthanol permet de déprotéger le groupe OTBS de 13 en conservant le groupe OTBDPS. Dans le diol ainsi obtenu, la protonation du carbonyle rend son carbone plus électrophile. Un doublet de l'oxygène du OH en position δ, sur le carbone portant R₂, attaque ce carbone. Les électrons π de C=O passent sur l'oxygène du carbonyle. Une déprotonation donne un **hémicétal à six chaînons**. La protonation du OH issu du carbonyle permet le départ de H₂O. Un doublet de l'oxygène du cycle forme alors la liaison double O₁⁺=C₂ de l'oxonium de la figure 16.

**Formation de l'oxocarbénium.** Avec la numérotation du modèle du tableau 9, une seconde déshydratation enlève H en C3 et OH en C4. Une déprotonation en C3 peut d'abord donner l'éther d'énol O₁–C₂=C₃–C₄(OH). Après protonation du OH en C4 et départ d'eau, le cation obtenu est **stabilisé par conjugaison**. La délocalisation de la charge est le moteur de cette étape.

Les deux principales formes mésomères du motif conjugué sont $\mathrm{O_1{-}C_2{=}C_3{-}C_4^+}\ \longleftrightarrow\ \mathrm{O_1^+{=}C_2{-}C_3{=}C_4}$.

**Addition de Michaël.** Des deux orbitales frontalières du cation, **OF₂ est la HO** (−14,6 eV) et **OF₁ la BV** (−4,2 eV). Le doublet de l'oxygène du méthanol, sa HO, interagit avec cette BV. Dans OF₁, les valeurs absolues des coefficients en O1, C2, C3 et C4 sont respectivement 0,42, 0,56, 0,24 et **0,65**. L'attaque en **C4** est donc favorisée sous contrôle orbitalaire. Les électrons π de C3=C4 forment la liaison C2=C3 et ceux de O1=C2 reviennent sur O1. Après déprotonation du groupe méthanol fixé, on retrouve le groupe OMe en C4 et la double liaison du dihydropyrane **14**.

### Q47
#### Solution
Séquence proposée (figure 17) :
1. **Oxydation** de l'alcool benzylique en benzaldéhyde : MnO₂ activé, CH₂Cl₂, température ambiante ;
2. **Aldolisation croisée** avec le propanal : base diluée (NaOH aqueux/éthanol), basse température, ajout lent du propanal (le benzaldéhyde, sans H α, ne s'autocondanse pas) → aldol Ph–CH(OH)–CH(CH₃)–CHO ;
3. **Déshydratation** (chauffage, catalyse acide ou basique) → **α-méthylcinnamaldéhyde** :

$$\boxed{Ph-CH=C(CH_3)-CHO}$$

La double liaison représentée figure 17 est de géométrie E, avec Ph et CHO de part et d'autre de la double liaison.

### Q48
#### Solution
Le complexe **[PdCl₄]²⁻** est le catalyseur au palladium(II). **CuCl₂** joue le rôle de cocatalyseur d'oxydoréduction. Il réoxyde Pd(0) en Pd(II) et le CuCl formé est réoxydé en CuCl₂ par O₂, l'oxydant terminal consommé.

- **A → B** est une **substitution de ligand**. Une molécule d'eau remplace un ligand chlorure. L'alcène reste coordonné au palladium.
- Après déprotonation de l'eau coordonnée en B, **C → D** est l'**insertion de l'alcène dans la liaison Pd–OH**. Le groupe OH se fixe sur le carbone portant R et Pd sur le CH₂ terminal.
- **D → E** est une **β-élimination d'hydrure**. Le transfert au palladium du H porté par le carbone en β forme une liaison Pd–H et l'énol coordonné. La méthylcétone n'est libérée qu'après la réinsertion E → F.

### Q49
#### Solution
Équation bilan du procédé Wacker (notations de la figure 18) :

$$\boxed{R-CH=CH_2 + \frac{1}{2}\,O_2 \rightarrow R-CO-CH_3}$$

### Q50
#### Solution
L'isomère de fonction de la méthylcétone R–CO–CH₃ est **l'aldéhyde R–CH₂–CHO**. En reprenant toute la chaîne de la figure 17, on obtient

```text
Ph      ●     O
  ╲    ╱      ║
   ●══●   ●   ●─H
       ╲ ╱ ╲ ╱
        ●   ●
        │
        OH
```

$$\boxed{\mathrm{Ph{-}CH{=}C(CH_3){-}CH(OH){-}CH_2{-}CH_2{-}CHO}}$$

C'est à l'étape **C → D** que l'insertion peut se faire dans l'autre sens. Le groupe OH se fixe alors sur le CH₂ terminal et Pd sur le carbone portant R. La β-élimination conduit à l'énol R–CH=CH–OH, tautomère de l'aldéhyde.

## Bilan

- **Cinétique nucléaire** : loi d'ordre 1, $N(t) = N_0 e^{-\lambda t}$, $A = A_0 e^{-\lambda t}$, $T = \ln2/\lambda$ ; datation au ¹⁴C (âge ≈ 33 000 ans pour Chauvet) avec l'hypothèse A₀ constante à critiquer (calibration nécessaire, figure 1).
- **OM par la méthode des fragments** : appariement par symétrie (mêmes caractères s/a sous les plans de symétrie), OM liantes/antiliantes, 8 électrons π de CO₂ (2 liantes + 2 non liantes), ordre de liaison, ionisation de la HOMO non liante de CO₂ ; attaque nucléophile de H₂O sur la LUMO π* de CO₂ → H₂CO₃.
- **Thermodynamique des équilibres hétérogènes** : condition $\sum_i\nu_i\mu_i=0$, $s = c^\circ K^\circ P_{CO_2}/P^\circ$, Van't Hoff (ΔrH° = −21 kJ/mol → solubilité décroissante avec T, accord qualitatif avec le tableau 5), relargage par NaCl, effet du pH (diacide, Q17 : K° = 10⁻⁸, s ≈ 8,2×10⁻⁴ mol/L), diagramme d'état du CO₂ (triple, critique, supercritique), diagramme binaire et variance (eutectique 1 270 °C, paliers et ruptures de pente), K° d'une réaction solide/gaz (Q25 : K° ≈ 3,9).
- **Chimie organique** : organomagnésiens (préparation anhydre, Wurtz, attaque sur orthoformiate et époxyde), peracides (époxydation), lavages redox (thiosulfate, test iodo-amidonné), RMN ¹H (multiplicités, déplacements), stéréochimie (SN2, énantiomères/diastéréoisomères, ee par dérivatisation chirale), estérification activée (DCC/DMAP, ion acylpyridinium), protections silylées (TBS/TBDPS) et hydrolyse d'acétal (TFA → aldéhyde), tautomérie céto-énolique, aldolisation, cyclisation par cations oxonium/oxocarbénium et orbitales frontalières (HOMO nucléophile – LUMO cation), procédé Wacker (alcène terminal → méthylcétone).
