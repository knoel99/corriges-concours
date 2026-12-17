# CCINP PC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3422716b404f62d32930b9283575ad6ababe9331#diff-fd54a180e0742dd02481f96d1d2be5606c1893fdfed42de0ceeec7161b74fed0) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2022 (PC3C, **durée 4 h**, calculatrices autorisées, deux problèmes indépendants, données en fin de chaque problème). **50 questions** au total (Q1–Q50) :

- **Problème 1 — Le dioxyde de carbone** (Q1–Q25), en quatre parties : (1) datation au carbone 14 — cinétique nucléaire, période, âge de la grotte Chauvet (Q1–Q4) ; (2) structure électronique de CO₂ par la **méthode des fragments** — OA du carbone, OM du fragment O₂ « étiré », symétries, diagramme π, orbitales frontalières et formation de H₂CO₃ (Q5–Q10) ; (3) **stockage océanique** — équilibre hétérogène gaz/solution, solubilité, loi de Van't Hoff, relargage au NaCl, effet du pH, diagramme d'état du CO₂, injection en profondeur (Q11–Q19) ; (4) **stockage géologique et minéralisation** — adsorption sur le charbon, compression, ions silicatés, diagramme binaire diopside/anorthite, courbes d'analyse thermique, constante d'équilibre de la carbonatation (Q20–Q25) ;
- **Problème 2 — Synthèse d'analogues du péloruside A** (Q26–Q50), en deux parties : (1) rétrosynthèse — trois coupures ①②③, dont une métathèse cyclisante avec dégagement d'éthène (Q26–Q29) ; (2) synthèse des fragments — organomagnésien allylique, orthoformiate, époxydation au m-CPBA, RMN ¹H, lavages redox, recyclage d'une bromohydrine, stéréochimie et résolution cinétique (catalyseur de Jacobsen), estérification au DCC/DMAP et mesure d'excès énantiomérique, protections silylées TBS/TBDPS, hydrolyse d'acétal en aldéhyde, aldolisation, cyclisation en dihydropyrane via cations oxonium/oxocarbénium et orbitales frontalières, procédé Wacker (Q30–Q50).

**Difficulté et gestion du temps** : 4 h pour 50 questions, soit ~5 min par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul rapide rapportent vite et sûrement : Q1–Q4 (datation), Q13, Q17, Q21, Q25 (chiffres clés à calculer posément). Les questions de cours se rédigent directement : Q5–Q8 (OA/OM), Q11–Q12 (interactions, potentiels chimiques), Q22 (Lewis). Le problème 2 est très guidé par les données spectrales (RMN ¹H, IR) et les tableaux fournis (pKa, E°, orbitales frontalières) : les utiliser explicitement. **Questions abordables à ne pas laisser passer** : Q2–Q4, Q9–Q10, Q14, Q17, Q25, Q31–Q35, Q43–Q47, Q49. **Pièges** : unités (µg, bar, m³, kJ/mol), coefficients stœchiométriques (2 SiO₂ en Q25), variance dans le diagramme binaire (Q24), sens de l'attaque nucléophile (Q10, Q46).

## Problème 1, partie 1 — Le carbone 14C

**Rappel de cours** : une désintégration radioactive est une cinétique d'ordre 1 : $\frac{dN}{dt} = -\lambda N$, d'où $N(t) = N_0 e^{-\lambda t}$. L'activité est $A = -\frac{dN}{dt} = \lambda N$, donc $A(t) = A_0 e^{-\lambda t}$ avec $A_0 = \lambda N_0$.

La période (temps de demi-vie) T vérifie $N(T) = N_0/2$, d'où $T = \ln 2/\lambda$. Pour dater un échantillon : $t = \frac{T}{\ln 2}\ln\frac{A_0}{A(t)}$.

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
En intégrant $dN/N=-\lambda\,dt$ entre 0 et $t$, on obtient $\ln(N(t)/N_0)=-\lambda t$.

$$A(t) = -\frac{dN}{dt} = \lambda N(t)$$

$$\boxed{\begin{aligned}N(t)&=N_0 e^{-\lambda t}\\ A(t)&=A_0 e^{-\lambda t}\end{aligned}}$$

avec $A_0=\lambda N_0$.

### Q3
> [!INDICATION]
> Quelle fraction des noyaux reste-t-il après une demi-vie ? Introduire cette condition dans la loi de Q2.

#### Solution
La période est la durée nécessaire pour que la population initiale soit divisée par deux.

$$N(T) = N_0 e^{-\lambda T} = \frac{N_0}{2}$$

Ainsi $e^{-\lambda T}=1/2$ et $\lambda T=\ln 2$.

$$\boxed{T = \frac{\ln 2}{\lambda}}$$

### Q4
> [!INDICATION]
> Ramener l'activité actuelle (13,6 désintégrations min⁻¹ par gramme de carbone) à la masse de l'échantillon (10 µg = 10⁻⁵ g) pour obtenir A₀.

> [!INDICATION]
> Diviser l'activité mesurée par l'activité initiale et utiliser le logarithme pour isoler la durée.

> [!INDICATION]
> Pour les critiques, observer la figure 1 : Δ¹⁴C est-il constant au cours du temps ? Quelles en sont les causes (production de ¹⁴C, échanges océan/atmosphère) ? Autres limites : contamination, fractionnement isotopique, masse de l'échantillon.

#### Solution
$A_0 = 13{,}6 \times 10^{-5} = 1{,}36\times10^{-4}\ \text{min}^{-1}$ et $A(t) = 0{,}25\times10^{-5} = 2{,}5\times10^{-6}\ \text{min}^{-1}$ :

$$t = \frac{5730}{\ln 2}\ln\frac{1{,}36\times10^{-4}}{2{,}5\times10^{-6}} = \frac{5730}{\ln 2}\ln(54{,}4)$$

$$\boxed{t \approx 3{,}3\times10^{4}\ \text{ans} \approx 33\,000\ \text{ans}}$$

**Critiques** : la méthode suppose A₀ = activité actuelle du carbone vivant. Or la figure 1 montre que **Δ¹⁴C a varié au cours du temps** (oscillations de la production de ¹⁴C dans la haute atmosphère — flux de rayonnement cosmique, activité solaire, champ magnétique terrestre — et des échanges océan/atmosphère) : la teneur initiale en ¹⁴C n'est pas constante, l'âge brut est à corriger par une **courbe d'étalonnage**. La courbe ne remonte qu'à 8 000 av. J.-C. et ne permet donc pas de corriger directement cet âge. S'y ajoutent : contamination de l'échantillon (carbone récent ou « mort »), fractionnement isotopique lors de la photosynthèse, et la très faible masse prélevée (10 µg), qui amplifie toute contamination.

> [!METHODE]
> Datation radioactive : exprimer A₀ à partir de l'activité massique actuelle et de la masse de l'échantillon, puis inverser la loi de décroissance avec T = ln2/λ ; toujours discuter l'hypothèse A₀ constante.

#### Compléments de cours — Cinétique nucléaire

**Loi de décroissance radioactive.** Pour un radionucléide, $\frac{dN}{dt} = -\lambda N$ (processus du premier ordre, sans mémoire) : $N(t) = N_0 e^{-\lambda t}$. L'activité $A(t) = -\frac{dN}{dt} = \lambda N(t)$ décroît comme N. La période T = ln2/λ est le temps au bout duquel la moitié des noyaux a disparu ; l'âge d'un échantillon se déduit de $t = \frac{T}{\ln 2}\ln\frac{A_0}{A}$.

**Validité de la datation au ¹⁴C.** Elle repose sur l'hypothèse que l'activité initiale par gramme de carbone est la même que l'actuelle (13,6 min⁻¹·g⁻¹). La courbe de Δ¹⁴C en fonction du temps (figure 1) montre des oscillations : la production de ¹⁴C varie (modulation du flux cosmique par le champ magnétique terrestre et l'activité solaire) et les échanges avec les océans tamponnent le réservoir atmosphérique. Il faut donc **calibrer** les âges ¹⁴C par des méthodes indépendantes (dendrochronologie, sédiments, coraux). Les effets de fractionnement isotopique (la photosynthèse enrichit légèrement en ¹²C) et les contaminations déplacent aussi l'âge apparent. Un apport de carbone récent rajeunit l'échantillon, un apport de carbone dépourvu de ¹⁴C le vieillit.

## Problème 1, partie 2 — Structure électronique du CO₂

**Rappel de cours** : méthode des fragments — on fragmente la molécule (ici CO₂ en C + O₂ « étiré » d'axe Oz), on construit les OM du fragment, puis on combine les orbitales de **même symétrie** (mêmes caractères s/a sous chaque plan de symétrie). Une OM liante est stabilisée par rapport aux OA parentes, une antiliante (*) est déstabilisée et comporte un plan nodal supplémentaire entre les atomes ; une OM π a un plan nodal contenant l'axe internucléaire. Une OA de la base usuelle est repérée par $n$, $l$ et $m_l$.

### Q5
> [!INDICATION]
> Configuration électronique du carbone (Z = 6) : quelles OA pour n = 2 ?

> [!INDICATION]
> Distinguer les nombres quantiques de l'orbitale de celui de spin de l'électron. Pour l'axe Oz, quelle orbitale p correspond à $m_l=0$ ?

#### Solution
Configuration $1s^2 2s^2 2p^2$ ; OA de valence :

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
> [!INDICATION]
> Pour chaque type d'OA, distinguer le recouvrement axial du recouvrement latéral. Utiliser les dégénérescences du tableau 2 pour classer les niveaux.

> [!INDICATION]
> Représenter les signes des lobes en regard. Que se passe-t-il lorsqu'un plan nodal sépare les deux noyaux ?

#### Solution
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
> [!INDICATION]
> Quel est l'effet d'un recouvrement constructif ou destructif sur la densité électronique entre les deux noyaux ?

> [!INDICATION]
> Comparer l'écart énergétique σ à l'écart π : quel recouvrement est le plus fort, axial ou latéral ?

#### Solution
Qualitativement, par rapport aux OA dont elles sont issues : **une OM liante est plus basse en énergie que les OA parentes, une OM antiliante est plus haute**. L'écart énergétique σ (recouvrement axial, fort) est plus grand que l'écart π (recouvrement latéral, plus faible) ; σ*(2p) est le niveau le plus haut. Les niveaux des OA s'intercalent ainsi entre ceux des OM du tableau 2.

$$E(\sigma_{2s}) < E(2s_{\mathrm O}) < E(\sigma_{2s}^\ast)$$

$$E(\sigma_{2p_z}) < E(\pi) < E(2p_{\mathrm O}) < E(\pi^\ast) < E(\sigma_{2p_z}^\ast)$$

### Q8
> [!INDICATION]
> Pour les OA centrées sur C, tester le signe de la coordonnée x, y ou z après réflexion. Pour le fragment, la réflexion dans (Oxy) échange aussi les deux atomes.

> [!INDICATION]
> Si une réflexion conserve une orbitale et change le signe de l'autre, que vaut leur recouvrement ?

#### Solution
On note s une orbitale symétrique par rapport au plan considéré et a une orbitale antisymétrique.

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

> [!METHODE]
> Règle de symétrie : seules des orbitales de même symétrie (même comportement sous tous les éléments de symétrie) peuvent interagir ; c'est ce qui structure tout le diagramme d'OM.

### Q9
> [!INDICATION]
> Pour chaque direction x et y, quelle OM du fragment peut interagir avec l’OA 2p du carbone ? Quel niveau d'énergie du tableau 2 retrouve-t-on tel quel dans le tableau 3 ?

> [!INDICATION]
> Placer les huit électrons π par ordre d'énergie croissante. Quel est le rôle de l'OM qui perd un électron lors de l'ionisation ?

#### Solution
Pour chaque direction $i=x,y$, l'OM $\pi_i$ du fragment (−17,1 eV) interagit avec $2p_i$ du carbone (−11,7 eV). On obtient une OM liante et une antiliante. L'OM $\pi_i^\ast$ du fragment reste à −16,3 eV et est **non liante pour C–O**.

```text
 E (eV) ↑         CO₂              x     y
  +4,85           π* antiliantes  [  ]  [  ]   BV
 −16,3            π non liantes   [↑↓]  [↑↓]   HO
 −21,5            π liantes       [↑↓]  [↑↓]
```

Ordre de liaison π formel = (4 − 0)/2 = 2 pour la molécule, soit **1 par liaison C–O** ; avec la σ, chaque liaison C–O est **double** (ordre 2), cohérent avec 118 pm. Dans CO₂⁺, l'électron arraché part de la π **non liante** (HOMO), qui n'a pas de caractère C–O : l'ordre de liaison est inchangé → longueur très comparable (116 pm).

> [!METHODE]
> L'ordre de liaison ne compte que les électrons des OM liantes et antiliantes ; retirer un électron d'une OM non liante laisse l'ordre de liaison inchangé et modifie peu les longueurs de liaison.

### Q10
> [!INDICATION]
> Identifier la molécule qui apporte le doublet d'électrons et celle qui le reçoit. Chercher l'orbitale frontalière correspondante sur le diagramme de Q9.

> [!INDICATION]
> Lors de la création de la liaison C–O, respecter l'octet du carbone et conserver la charge totale. Quel transfert de proton permet de neutraliser les charges formelles ?

#### Solution
Orbitale frontalière du CO₂ : sa **LUMO, la $\pi^\ast$ C=O** (+4,85 eV). Mécanisme : le doublet non liant de H₂O attaque le carbone électrophile de CO₂ (recouvrement HOMO(H₂O) – LUMO(CO₂)) → liaison C–OH₂⁺ formée et électrons π déplacés sur O. Dans l'intermédiaire $\mathrm{H_2O^+{-}C(=O){-}O^-}$, le transfert d'un proton de l'oxygène positif à l'oxygène négatif, éventuellement relayé par l'eau, donne H₂CO₃.

$$CO_2 + H_2O \rightarrow H_2CO_3$$

> [!PIEGE]
> C'est l'eau qui attaque (HOMO de H₂O interagit avec la LUMO du CO₂), et non l'inverse ; le carbone de CO₂ est le site électrophile (coefficient de la π* maximal sur C).

#### Compléments de cours — Méthode des fragments et orbitales frontalières

**Construction pas à pas.** (1) Choisir les fragments et leurs OM (ici O₂ étiré, sans interaction s–p car les OA 2s et 2p de O sont très espacées). (2) Repérer les symétries (ici, utiliser les trois plans indiqués) et n'associer que les orbitales de même symétrie. (3) Remplir par les électrons de valence (CO₂ : 16 e⁻). (4) Lire les propriétés : HOMO/LUMO (orbitales frontalières), ordres de liaison.

**Orbitales frontalières (théorie de Fukui simplifiée).** Une réaction entre un nucléophile et un électrophile est gouvernée par l'interaction HOMO(nucléophile) – LUMO(électrophile) : plus l'écart est faible et meilleur est le recouvrement des orbitales, plus la réaction est favorisée. Ici : HOMO = doublet n de H₂O, LUMO = π* C=O de CO₂, recouvrement sur le carbone.

## Problème 1, partie 3 — Stockage océanique du CO₂

**Rappel de cours** : à l'équilibre, la somme des potentiels chimiques pondérés par les nombres stœchiométriques algébriques est nulle, $\sum_i\nu_i\mu_i=0$ ; gaz parfait : $\mu = \mu^\circ + RT\ln(P/P^\circ)$ ; soluté dilué : $\mu = \mu^\circ + RT\ln(c/c^\circ)$. Loi de Van't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ (Le Chatelier). Le relargage exploite la baisse de solubilité de certains solutés dans l'eau salée. Diagramme d'état (P, T) : point triple, point critique, fluide supercritique au-delà.

### Q11
> [!INDICATION]
> Repérer les liaisons O–H et les doublets libres de chaque molécule. Quelles interactions sont possibles entre deux molécules polaires et polarisables ?

#### Solution
H₂CO₃ et H₂O portent des liaisons O–H polarisées et des doublets libres sur les oxygènes. Chaque molécule peut donner et recevoir des **liaisons hydrogène**, par exemple entre un groupe O–H de l'eau et l'oxygène du carbonyle, ou entre un O–H de l'acide et l'oxygène de l'eau. Les deux molécules sont polaires et polarisables. Il existe aussi des interactions de Keesom (dipôles permanents), de Debye (induction) et de London (dispersion).

### Q12
> [!INDICATION]
> Écrire $\Delta_r G=0$ en tenant compte des trois espèces de (1). Une activité égale à 1 implique-t-elle un potentiel chimique nul ?

#### Solution
À l'équilibre de (1), à T et P fixées, $\Delta_r G=0$, donc

$$\boxed{\mu_{\mathrm{CO_2(g)}}+\mu_{\mathrm{H_2O(\ell)}}=\mu_{\mathrm{H_2CO_3(aq)}}}$$

À 1 bar, l'activité du solvant est assimilée à 1, d'où $\mu_{\mathrm{H_2O(\ell)}}\simeq\mu^\circ_{\mathrm{H_2O(\ell)}}$. Pour le gaz parfait et le soluté infiniment dilué de concentration $c$, il vient

$$\mu^\circ_{\mathrm{CO_2(g)}} + RT\ln\frac{P_{CO_2}}{P^\circ} +\mu^\circ_{\mathrm{H_2O(\ell)}} = \mu^\circ_{\mathrm{H_2CO_3(aq)}} + RT\ln\frac{c}{c^\circ}$$

### Q13
> [!INDICATION]
> Regrouper les potentiels standard dans $\Delta_r G^\circ(T)$ puis isoler $\ln(s/c^\circ)$.

#### Solution
En regroupant les potentiels standard de Q12 et en posant $s=c$, on obtient

$$\ln\frac{s}{c^\circ}=\ln\frac{P_{CO_2}}{P^\circ}-\frac{\Delta_r G^\circ(T)}{RT}$$

Avec $K^\circ(T)=\exp[-\Delta_r G^\circ(T)/(RT)]$, on en déduit

$$\boxed{s(T,P_{CO_2})=c^\circ K^\circ(T)\frac{P_{CO_2}}{P^\circ}}$$

À 298 K, on trouve $s\ (\text{mol}\cdot\text{L}^{-1}) = 10^{-1{,}6} \times P_{CO_2}\ (\text{bar})$ (ex. à PCO₂ = 4,0×10⁻⁴ bar : s ≈ 1,0×10⁻⁵ mol/L).

### Q14
> [!INDICATION]
> Calculer ΔrH° de (1) avec le tableau 4 ; quel signe ? Conséquence par Van't Hoff sur K°(T), donc sur la solubilité.

> [!INDICATION]
> Quantifier entre 323 K et 373 K : ln(K₂/K₁) = −ΔrH°/R·(1/T₂ − 1/T₁).

> [!INDICATION]
> Vérifier sur le tableau 5 (colonnes CNaCl = 0, à pressions comparables) : x diminue-t-il de 50 °C à 100 °C ?

#### Solution
$$\Delta_r H^\circ = -700 - (-394 - 285) = \boxed{-21\ \text{kJ}\cdot\text{mol}^{-1}}$$

La dissolution est **exothermique**. Comme $d\ln K^\circ/dT=\Delta_r H^\circ/(RT^2)<0$, K° et donc **s diminuent** quand T augmente à pression partielle de CO₂ fixée. L'intégration entre 323 et 373 K donne

$$\ln\frac{K^\circ(373)}{K^\circ(323)} = -\frac{21\,000}{8{,}31}\times\frac{50}{323\times373} \approx -1{,}05 \ \Rightarrow\ \frac{K^\circ(373)}{K^\circ(323)} \approx 0{,}35$$

K° divisée par ≈ 2,9 entre 50 °C et 100 °C. Tableau 5 (CNaCl = 0) : x passe de 0,014 à 0,008 (≈ 50 bar), de 0,020 à 0,014 (≈ 100 bar), de 0,023 à 0,020 (≈ 200 bar) → **accord qualitatif** avec la prédiction. Les rapports des fractions molaires valent environ 0,57, 0,70 et 0,87. Aux fortes pressions du tableau, on ne peut pas attendre un accord quantitatif avec le modèle de gaz parfait et de solution infiniment diluée.

> [!METHODE]
> Van't Hoff : le signe de ΔrH° donne le sens de variation de K° avec T ; le tableau expérimental sert de vérification (attention à comparer à pression et salinité comparables).

### Q15
> [!INDICATION]
> Dans quelle phase souhaite-t-on retrouver le soluté organique après ajout de NaCl à la phase aqueuse ?

> [!INDICATION]
> Comparer les colonnes CNaCl = 0 et CNaCl = 3 mol/L du tableau 5 à 100 °C et pressions comparables.

#### Solution
Le relargage consiste à ajouter du sel à la phase aqueuse pour **diminuer la solubilité du soluté organique** : en extraction liquide–liquide, cela chasse le soluté organique vers la phase organique et améliore le rendement. Tableau 5 à 100 °C : x passe de 0,008 à 0,004 (≈ 50 bar), de 0,014 à 0,008 (≈ 100 bar), de 0,020 à 0,011 (≈ 200 bar) quand CNaCl passe de 0 à 3 mol/L → solubilité divisée par ≈ 2 → **accord avec le relargage**.

### Q16
> [!INDICATION]
> À pression partielle fixée, quelle espèce a sa concentration imposée par (1) ? Examiner ensuite ses deux équilibres d'acidité quand le pH augmente.

#### Solution
À pH croissant, H₂CO₃ est converti en HCO₃⁻ puis CO₃²⁻ ; comme H₂CO₃(aq) est consommé, l'équilibre (1) se déplace vers la dissolution de CO₂(g) : **la solubilité totale du CO₂ augmente avec le pH** (à PCO₂ fixée), nettement au-delà de pH 6,4 puis de pH 10,3.

### Q17
> [!INDICATION]
> Situer 8,3 par rapport aux deux pKa et repérer l'espèce prédominante. Quel équilibre faut-il combiner avec (1) ?

> [!INDICATION]
> Comment relier la constante d'une somme de réactions aux constantes de chacune ?

> [!INDICATION]
> Commencer par la concentration de l'espèce dominante avec $[H_3O^+]/c^\circ=10^{-8{,}3}$, puis estimer les deux autres concentrations.

#### Solution
Comme 6,4 < 8,3 < 10,3, l'hydrogénocarbonate prédomine. On additionne (1) et la première dissociation de l'acide carbonique.

$$CO_2(g) + 2\,H_2O(l) \rightleftharpoons HCO_3^-(aq) + H_3O^+(aq)$$

$$K^\circ=K^\circ(1)\,K_{a1}=10^{-1{,}6}\times10^{-6{,}4}$$

$$\boxed{K^\circ=10^{-8{,}0}}$$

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
> [!INDICATION]
> Repérer d'abord sur la figure 3 le domaine à basse pression, puis celui à basse température. Vérifier les attributions avec les masses volumiques du tableau 6.

> [!INDICATION]
> Combien de frontières se rejoignent en A ? Quelle courbe se termine en B ?

#### Solution
**I = gaz**, **II = liquide**, **III = solide**, **IV = fluide supercritique** (d'après le tableau 6). **A = point triple** (5,18 bar ; −56,6 °C), **B = point critique** (73,8 bar ; 31,1 °C). Ce sont les valeurs usuelles du CO₂. Sur la figure 3, trois courbes se rejoignent en A et la courbe de vaporisation se termine en B.

### Q19
> [!INDICATION]
> Placer le point à 4 °C et 300 bar sur le diagramme de la figure 3 en tenant compte de l'échelle logarithmique des pressions.

> [!INDICATION]
> Comparer ρ(CO₂ liquide, tableau 6) à ρ(eau de mer) = 1 020–1 030 kg/m³ : le CO₂ reste-t-il au fond ?

#### Solution
Le point (4 °C, 300 bar) appartient au domaine II de la figure 3. Le CO₂ est donc **liquide**. La plage de masses volumiques du CO₂ liquide (920 à 1 100 kg·m⁻³) recouvre celle de l'eau de mer (1 020 à 1 030 kg·m⁻³). Si le CO₂ est localement plus dense que l'eau, il peut s'accumuler au fond et le stockage est alors envisageable. S'il est moins dense, il remonte. **Le tableau 6 ne suffit pas à garantir la stabilité des lacs** à cette profondeur.

#### Compléments de cours — Solubilité des gaz et stockage du CO₂

**Loi de Henry généralisée.** Pour un gaz en équilibre avec une solution diluée, la solubilité est proportionnelle à la pression partielle (ici modulée par $K^\circ=10^{-1{,}6}$ à 298 K pour la réaction CO₂(g) + H₂O ⇌ H₂CO₃). La dissolution est exothermique (ΔrH° = −21 kJ/mol) : chauffer un soda le « dégaze ».

**Relargage.** Le NaCl peut réduire la solubilité d'un composé neutre dans l'eau, ce qui facilite son extraction par un solvant organique.

**Effet du pH.** H₂CO₃ étant un diacide (pKa₁ = 6,4, pKa₂ = 10,3), la solubilité totale du carbone dissous augmente fortement avec le pH. En l'absence de pH imposé, la dissociation de l'acide carbonique libère des ions H₃O⁺ et contribue à l'acidification de l'eau.

**Diagramme d'état du CO₂.** Point triple (5,18 bar ; −56,6 °C) : sous la pression du point triple, sublimation directe solide ↔ gaz (d'où la « glace carbonique »). Point critique (73,8 bar ; 31,1 °C) : au-delà des deux coordonnées critiques, fluide supercritique, dense comme un liquide et diffusant comme un gaz — utilisé pour l'extraction (CO₂ supercritique) et le stockage géologique profond.

## Problème 1, partie 4 — Stockage géologique et minéralisation

**Rappel de cours** : la somme des nombres d'oxydation d'un ion est égale à sa charge ; Lewis + mésomérie → ordre de liaison ; diagramme binaire isobare (liquidus, eutectique) ; décompte des variables intensives indépendantes à pression fixée ; thermochimie : ΔrG° = ΔrH° − TΔrS°, K° = exp(−ΔrG°/RT).

### Q20
> [!INDICATION]
> Lire les isothermes d'adsorption à 40 °C (figure 4) : à pression égale, quel gaz est le plus adsorbé sur le charbon ?

> [!INDICATION]
> Conséquence de l'injection de CO₂ dans une veine de charbon inexploitée : déplacement compétitif du gaz adsorbé → quel gaz est récupéré en surface ?

#### Solution
Affinité d'adsorption sur charbon : **CO₂ > CH₄ > N₂** (isothermes de la figure 4). L'injection de CO₂ déplace le CH₄ adsorbé : **oui, alternative intéressante** (récupération assistée du méthane de houille, ECBM) ; le gaz récupéré en surface est du **méthane CH₄** (gaz naturel), plus ou moins mélangé de N₂ et de CO₂. Vers 60 bar, on lit environ 26, 15 et 6 m³ par tonne de charbon pour CO₂, CH₄ et N₂ respectivement. La courbe du CO₂ s'arrête avant 100 bar.

### Q21
> [!INDICATION]
> Comparer les deux coordonnées du point (40 °C, 100 bar) à celles du point B pour choisir la ligne du tableau 6.

> [!INDICATION]
> Volume initial : gaz parfait à 15 °C, 1 bar, V = nRT/P avec n = m/M (attention aux unités : 1 bar = 10⁵ Pa, M = 44 g/mol). Volume final : V = m/ρ.

#### Solution
T = 40 °C > Tc = 31,1 °C (et P > Pc) → **fluide supercritique** (domaine IV, ρ = 379–480 kg/m³). Pour 1 t : n = 1 000/0,044 = 2,27×10⁴ mol :

$$V_i = \frac{nRT}{P} = \frac{2{,}27\times10^{4}\times8{,}31\times288}{10^{5}} \approx 5{,}4\times10^{2}\ \text{m}^{3}$$

$$V_f = \frac{1000}{379\ \text{à}\ 480} \approx 2{,}1\ \text{à}\ 2{,}6\ \text{m}^{3}$$

$$\boxed{\Delta V \approx -5{,}4\times10^{2}\ \text{m}^{3} \quad\text{(volume divisé par environ 200 à 260)}}$$

> [!PIEGE]
> Conversions : 1 t = 1 000 kg, M(CO₂) = 44 g/mol = 0,044 kg/mol, 1 bar = 10⁵ Pa, T(K) = T(°C) + 273,15. Le « 1 bar » de l'énoncé est la pression initiale.

### Q22
> [!INDICATION]
> Utiliser l'électroneutralité de chaque minéral avec Ca²⁺, Mg²⁺ et Al³⁺. Les exposants x et y sont les charges algébriques des ions.

> [!INDICATION]
> Répartir les électrons de valence en respectant l'octet. Peut-on déplacer une double liaison entre des oxygènes équivalents ?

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
> [!INDICATION]
> Placer les deux corps purs aux extrémités de l'axe des compositions. Où les branches du liquidus doivent-elles se rejoindre pour retrouver les premières gouttes décrites ?

#### Solution
Liquidus : branche diopside (1 390 °C → E) et branche anorthite (E → 1 550 °C), E = (1 270 °C, w = 0,60). Domaines : **L** au-dessus du liquidus ; **L + diopside(s)** pour w > 0,60 et **L + anorthite(s)** pour w < 0,60 (entre liquidus et 1 270 °C) ; **diopside(s) + anorthite(s)** en dessous de 1 270 °C.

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
> [!INDICATION]
> Suivre une verticale du diagramme à chaque composition. Quelle phase apparaît en premier ? Combien de paramètres intensifs restent libres lorsque le liquide coexiste avec les deux solides ?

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

**w = 0,20** : refroidissement de L ; au liquidus (branche anorthite, T₁ > 1 270 °C) **rupture de pente** (cristallisation primaire de l'anorthite, v = 1 : T continue de baisser, plus lentement, à cause de la chaleur latente) ; à 1 270 °C **palier eutectique** jusqu'à épuisement du liquide ; puis refroidissement du solide (anorthite + diopside).

À pression fixée, les deux paramètres intensifs du liquide sont $T$ et $w_L$. L'équilibre avec A impose $\mu_A^\ell=\mu_A^s$, donc il reste un degré de liberté.

À puissance de refroidissement constante, la chaleur libérée par la cristallisation ralentit la baisse de température à partir de $T_1$. Quand D apparaît, la condition supplémentaire $\mu_D^\ell=\mu_D^s$ fixe à la fois $T$ et $w_L$. La température reste à 1 270 °C tant que les trois phases coexistent, puis redescend dès que le liquide est épuisé.

> [!METHODE]
> À 20 % de diopside, toute la diopside est encore dans le liquide juste avant le palier. Il reste donc une fraction massique de liquide de 0,20/0,60 = 1/3. À 60 %, tout le mélange est encore liquide à l'entrée du palier.

### Q25
> [!INDICATION]
> ΔrH° et ΔrS° de (2) avec le tableau 4 (attention au coefficient 2 devant SiO₂) ; ΔrG° = ΔrH° − TΔrS° ; K° = exp(−ΔrG°/RT).

#### Solution
$$\Delta_r H^\circ = [-1210 + 2(-905) + (-1675)] - [-394 + (-4245)] = -56\ \text{kJ}\cdot\text{mol}^{-1}$$

$$\Delta_r S^\circ = [91{,}7 + 2\times46{,}9 + 50{,}9] - [214 + 199] = -176{,}6\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}$$

$$\Delta_r G^\circ = -56\,000 - 298\times(-176{,}6) \approx -3{,}4\times10^{3}\ \text{J}\cdot\text{mol}^{-1}$$

$$K^\circ = \exp\!\left(\frac{3373{,}2}{8{,}31\times298}\right) \approx \boxed{3{,}9}$$

Les solides purs ont une activité égale à 1. En assimilant le CO₂ à un gaz parfait, on a $Q_r=P^\circ/P_{CO_2}$. La coexistence des phases impose donc

$$P_{\mathrm{CO_2},\text{éq}}=\frac{P^\circ}{K^\circ}\simeq 0{,}26\ \mathrm{bar}.$$

**Au-dessus de cette pression partielle**, $Q_r<K^\circ$ et la minéralisation est favorisée. La constante seule ne donne ni le taux de conversion ni la vitesse.

#### Compléments de cours — Diagrammes binaires et thermochimie

**Diagramme binaire isobare solide–liquide.** Deux solides non miscibles (diopside, anorthite) : liquidus entre les deux températures de fusion, se rejoignant à l'eutectique (T_e = 1 270 °C, liquide à 60 % en masse de diopside). En dessous de T_e, le solide est un mélange des deux cristaux. Compter les paramètres intensifs du liquide et retrancher une contrainte par solide pur en équilibre avec lui. L'apparition du premier solide change la pente hors eutectique. La coexistence des trois phases impose le palier.

**Constante d'équilibre.** ΔrG° = ΔrH° − TΔrS° (ici ΔrH° et ΔrS° sont supposées indépendantes de T) ; K° = exp(−ΔrG°/RT). Ici ΔrG° ≈ −3,4 kJ/mol → K° ≈ 3,9 : il faut comparer le quotient de réaction à K° pour prévoir le sens d'évolution.

## Problème 2, partie 1 — Rétrosynthèse d'analogues du péloruside A

**Rappel de cours** : une rétrosynthèse coupe la molécule cible en fragments accessibles, chaque coupure correspondant à une réaction connue. Ici, la coupure ③ est une **métathèse d'oléfines** (fermeture de cycle, RCM) : deux doubles liaisons terminales CH₂=CH– réagissent pour donner le cycle + de l'éthène CH₂=CH₂.

### Q26
> [!INDICATION]
> Repérer sur la figure 6 la fonction β-hydroxycétone autour de ① et le groupe O–C(=O) autour de ②. Quelles fonctions retrouve-t-on en remontant ces deux transformations ?

> [!INDICATION]
> Le fragment 2 contient un aldéhyde. Retrouver dans l'analogue le carbone issu de ce groupe, puis restituer un hydrogène sur le carbone du fragment 1 qui lui était lié.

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
> [!INDICATION]
> Remplacer la double liaison ③ par deux doubles liaisons terminales pour retrouver l'éthène libéré. Compter les carbones entre la double liaison et le carbonyle de l'ester.

#### Solution
Le départ d'éthène lors de la métathèse ③ indique que chaque partenaire apporte une double liaison terminale. Sur la figure 6, le carbone vinylique de l'épingle est directement lié au carbonyle. On peut donc choisir **l'acide acrylique**.

```text
      O
      ║
●══●──●──OH
```

$$\boxed{\mathrm{CH_2{=}CH{-}CO_2H}}$$

### Q28
> [!INDICATION]
> Chercher dans la suite du sujet une estérification qui active un acide carboxylique en milieu doux. Quelle fonction du fragment 1 doit réagir ?

#### Solution
On fait réagir le fragment 1 avec l'acide acrylique en présence de **DCC** (environ 1,1 équivalent) et de **DMAP** en quantité catalytique dans CH₂Cl₂ anhydre, à température ambiante. Cette **estérification de Steglich** (Q41–Q42) active l'acide et permet de former l'acrylate CH₂=CH–C(=O)–O–R sans chauffage en milieu fortement acide. R–OH désigne ici le fragment 1.

### Q29
> [!INDICATION]
> Compter les groupes OH libres avant et après la formation de ①. Quelle difficulté cela pose-t-il pour fixer l'épingle sur le bon oxygène ?

> [!INDICATION]
> Un alcool libre peut aussi réagir avec la base forte utilisée pour former un énolate.

#### Solution
On privilégie **② puis ①**, avant la fermeture du cycle par métathèse ③. La fixation de l'épingle sur l'unique OH du fragment 1 évite la concurrence de l'alcool supplémentaire que formerait l'aldolisation. Elle évite aussi que l'alcool libre consomme la base destinée à former l'énolate. L'aldolisation doit alors être conduite sélectivement sur la méthylcétone en préservant l'acrylate.

## Problème 2, partie 2 — Synthèse des fragments

**Rappel de cours** : réactif de Grignard RMgX = équivalent de carbanion R⁻ (nucléophile et basique), préparé dans l'éther anhydre sous atmosphère inerte ; réaction secondaire de Wurtz (2 RBr + Mg → R–R + MgBr₂). Avec RMgX, les époxydes s'ouvrent par SN2 au carbone le moins encombré. Les peracides (m-CPBA) époxydent les C=C. RMN ¹H : un signal par groupe de protons équivalents, multiplicité = couplages avec les voisins. Silylation des alcools par R₃SiCl + base (imidazole). Hydrolyse acide des acétals → aldéhyde/cétone. Tautomérie céto-énolique en milieu basique. Wacker : alcène terminal → méthylcétone (Pd(II)/CuCl₂/O₂).

### Q30
> [!INDICATION]
> « Allyle » = groupe CH₂=CH–CH₂– ; avec MgBr, quel réactif organomagnésien obtient-on ?

> [!INDICATION]
> De quels réactifs et de quel solvant a-t-on besoin pour insérer Mg dans une liaison C–Br ? Repérer les espèces qui détruiraient l'organomagnésien.

#### Solution
```text
●══●
    ╲
     ●──MgBr
```

$$\boxed{CH_2=CH-CH_2-MgBr}$$

Préparation : Mg en copeaux + bromure d'allyle CH₂=CH–CH₂Br dans l'éther anhydre, sous Ar/N₂, avec verrerie sèche, à l'abri de l'eau, de l'oxygène et du CO₂, amorçage (I₂ ou 1,2-dibromoéthane), ajout goutte à goutte du bromure pour entretenir un reflux doux.

### Q31
> [!INDICATION]
> Comparer les substituants du carbone central de 4 et ceux de C4 dans 5 (figure 7). Quelle liaison a été remplacée ?

> [!INDICATION]
> Dessiner les bases conjuguées du phénol et de l'éthanol. Dans laquelle la charge peut-elle être délocalisée sur un cycle ?

#### Solution
L'orthoformiate **4** de la figure 7 est **HC(OEt)₂(OPh)**. Le groupe allyle nucléophile du magnésien remplace le groupe phénoxy sur le carbone central électrophile. C'est une **substitution nucléophile** sur un carbone saturé. Après traitement par NH₄Cl aqueux, on isole 5, CH₂=CH–CH₂–CH(OEt)₂.

**Le phénolate PhO⁻ est meilleur nucléofuge que l'éthanolate EtO⁻.** Sa charge négative est délocalisée par mésomérie sur le cycle aromatique, alors que celle de l'éthanolate reste localisée sur l'oxygène. Le phénolate est donc plus stable et moins basique.

### Q32
> [!INDICATION]
> Un signal par groupe de protons équivalents ; utiliser le tableau RMN (–CH–C– : 0,9–1,3 ; –CH–C=C– : 1,6–2,5 ; –CH–OR : 3,3–3,7 ; –CH=C– : 4,5–6,0 ppm) et la numérotation de la figure 7.

> [!INDICATION]
> Identifier les deux couplages distincts du CH₂ allylique. Les deux protons du CH₂ terminal de la double liaison ont-ils la même position par rapport à H2 ?

#### Solution
| δ (ppm) | mult. | int. | attribution |
|---|---|---|---|
| 1,20 | triplet | 6H | H6, deux CH₃ des groupes éthoxy |
| 2,40 | dd (J = 7,0 ; 5,8 Hz) | 2H | H3, CH₂ allylique (couplé à H2 et H4) |
| 3,45–3,70 | quadruplet | 4H | H5, deux OCH₂ |
| 4,52 | triplet (J = 5,8 Hz) | 1H | H4, CH acétalique (couplé aux 2 H de H3) |
| 5,09 | multiplet | 2H | H1, =CH₂ |
| 5,80 | multiplet | 1H | H2, =CH– |

Chaque CH₃ en C6 est couplé aux deux H5 voisins (triplet) et chaque OCH₂ en C5 aux trois H6 voisins (quadruplet apparent). Les H3 sont couplés à H2 à 7,0 Hz et à H4 à 5,8 Hz, d'où le doublet de doublets. Le couplage de H4 avec les deux H3 équivalents produit un triplet.

Les deux H1 ne sont pas équivalents. Ils sont couplés entre eux et l'un est cis, l'autre trans par rapport à H2, d'où deux couplages vicinaux différents. H2 est aussi couplé aux deux H3. Cela rend compte des multiplets à 5,09 et 5,80 ppm.

### Q33
> [!INDICATION]
> Repérer la liaison π de 5 sur laquelle le peracide transfère un atome d'oxygène.

> [!INDICATION]
> Distinguer le peracide initial de l'acide carboxylique qui en dérive. Quelles fonctions de 6 sont sensibles à l'acidité ?

#### Solution
Époxydation de la C=C de 5 :

```text
  O           OEt
 ╱ ╲          │
●───●────●────●
              │
              OEt
```

On obtient le 2-(2,2-diéthoxyéthyl)oxirane (6, C₈H₁₆O₃).

L'hydrogénocarbonate neutralise l'acide m-chlorobenzoïque formé, avec dégagement de CO₂. Il limite ainsi l'ouverture acide de l'époxyde et l'hydrolyse de l'acétal. Le pKa de 7,6 est celui du **peracide**. Pour le transfert de son proton à HCO₃⁻, la constante vaut $10^{6{,}4-7{,}6}\simeq0{,}063$. Ce transfert est donc défavorisé dans les conditions standard.

### Q34
> [!INDICATION]
> Quel récipient permet de séparer deux couches liquides après agitation ? Comparer les potentiels standard du tableau 8 pour identifier le réducteur.

> [!INDICATION]
> À quel moment rencontre-t-on l'iodure pour la première fois ? Quel produit de son oxydation colore l'amidon ?

#### Solution
On utilise une **ampoule à décanter**.

Le **thiosulfate** réduit l'excès de m-CPBA. Le pouvoir oxydant de ce dernier est comparable à celui de H₂O₂ (1,77 V), très supérieur à celui du couple S₄O₆²⁻/S₂O₃²⁻ (0,09 V). En notant Ar le groupe m-chlorophényle, le bilan écrit en milieu acide est

$$\mathrm{ArCO_3H + 2\,S_2O_3^{2-} + 2\,H^+ \longrightarrow ArCO_2H + S_4O_6^{2-} + H_2O}.$$

Le **papier iodo-amidonné** apporte les ions iodure. Un oxydant résiduel tel que le peracide peut les oxyder en diiode car $1{,}77>0{,}63$ pour les potentiels en volts du tableau 8.

$$\mathrm{ArCO_3H + 2\,I^- + 2\,H^+ \longrightarrow ArCO_2H + I_2 + H_2O}.$$

En présence d'iodure, le diiode forme notamment I₃⁻, à l'origine de la coloration bleue avec l'amidon. Un test positif signale donc un **excès d'oxydant**. On renouvelle les lavages jusqu'à un test négatif.

Le diiode se forme sur le papier. Si on le mettait en présence de thiosulfate, il serait lui aussi réduit car $0{,}63>0{,}09$.

$$\mathrm{I_2+2\,S_2O_3^{2-}\longrightarrow 2\,I^-+S_4O_6^{2-}}$$

> [!METHODE]
> Après une oxydation (peracide, H₂O₂…), laver au thiosulfate (réducteur) et contrôler au papier iodo-amidonné : le bleu disparaît quand l'oxydant est consommé.

### Q35
> [!INDICATION]
> Comparer l'encombrement des deux carbones de l'époxyde. Suivre la liaison C–Mg et la liaison C–O qui se rompt, puis identifier le site protoné lors du traitement aqueux.

#### Solution
Le carbone allylique lié au magnésium est nucléophile. Le doublet de la liaison C–Mg forme une liaison C–C avec le **CH₂ primaire C1** de l'époxyde, par attaque arrière de type $\mathrm{S_N2}$. Simultanément, le doublet de la liaison C1–O se déplace sur l'oxygène. L'alcoolate magnésien obtenu est protoné par NH₄⁺ lors de l'hydrolyse.

$$\boxed{7 = CH_2=CH-CH_2-CH_2-CH(OH)-CH_2-CH(OEt)_2}$$

L'ouverture est **régiosélective** (attaque en C1, le carbone le moins encombré) et **chimiosélective** (l'acétal reste intact). La géométrie du centre stéréogène C2 est conservée. Le carbone attaqué porte deux hydrogènes identiques et l'ouverture du mélange racémique ne privilégie aucun énantiomère de 7.

> [!METHODE]
> Ouverture des époxydes par les nucléophiles forts (RMgX, LiAlH₄) : attaque au carbone le moins encombré (effet stérique), SN2.

### Q36
> [!INDICATION]
> Quel nucléophile peut-on former à partir de l'alcool de la bromohydrine 8 pour déplacer le bromure par voie intramoléculaire ?

#### Solution
8 = Br–CH₂–CH(OH)–CH₂–CH(OEt)₂. Recyclage en 6 : **NaH (ou KOtBu), THF anhydre, 0 °C → TA** → alcoolate → substitution nucléophile **intramoléculaire** → époxyde 6 + Br⁻.

### Q37
> [!INDICATION]
> Quelle réaction parasite d'un organomagnésien avec l'halogénure de départ forme une liaison C–C ?

> [!INDICATION]
> Comment maintenir une faible concentration en bromure d'allyle pendant la préparation ?

#### Solution
La réaction parasite est le **couplage de Wurtz** entre le magnésien déjà formé et le bromure d'allyle encore présent, avec $\mathrm{R=CH_2{=}CH{-}CH_2}$ pour le groupe allyle.

$$\boxed{\mathrm{RMgBr + RBr \longrightarrow R{-}R + MgBr_2}}$$

En incluant la formation de RMgBr à partir de Mg et de RBr, le bilan est le suivant.

$$\mathrm{2\,RBr+Mg\longrightarrow CH_2{=}CH{-}CH_2{-}CH_2{-}CH{=}CH_2+MgBr_2}$$

Dispositif limitant : ajout **goutte à goutte** du bromure à l'aide d'une ampoule de coulée sur le **Mg en excès**, sous agitation, avec contrôle de la température — la formation de RMgBr au contact du métal est alors favorisée par rapport au couplage.

### Q38
> [!INDICATION]
> Compter les substituants différents du carbone de l'acétal. La double liaison terminale admet-elle deux configurations ? Comparer ensuite les produits obtenus en milieu achiral.

#### Solution
Dans 7, l'acétal porte deux groupes OEt identiques et la double liaison terminale n'admet pas d'isomérie E/Z. Il reste **un seul carbone stéréogène**, celui portant OH → **2 stéréoisomères de configuration** (énantiomères R et S), tous deux formés (l'époxydation des deux faces de 5 en milieu achiral donne 6 racémique). Ils **ne sont pas séparables physiquement** par des moyens achiraux (mêmes températures de changement d'état et même affinité pour une phase stationnaire achirale) ; il faut une méthode chirale (HPLC sur phase chirale, ou dérivatisation avec un réactif énantiopur — cf. Q40).

### Q39
> [!INDICATION]
> Distinguer la conservation des liaisons en C2 et celle du descripteur. Reclasser les deux chaînes carbonées selon les règles de Cahn, Ingold et Prelog après l'ouverture en C1.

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

**Rappel de cours** : estérification activée par DCC/DMAP (O-acylisourée puis ion acylpyridinium, électrophile fort). Dérivatisation d'un mélange d'énantiomères d'un alcool par un acide énantiopur → diastéréoisomères, distinguables en RMN → mesure de l'ee. Silylation d'un alcool (TBSCl/imidazole) ; hydrolyse acide d'un acétal → carbonylé (aldéhyde : RMN ~9,7 ppm, IR ~1 725 cm⁻¹). Aldolisation (énolate + carbonylé). Cyclisation par hémicétal → oxonium → déshydratation en oxocarbénium conjugué → addition de Michaël. Wacker : RCH=CH₂ + ½O₂ → RCOCH₃ (Pd(II)/CuCl₂/O₂).

### Q40
> [!INDICATION]
> Après la résolution cinétique, l'alcool 7 est enrichi en un énantiomère. Quelle relation de stéréoisomérie lie les deux esters formés avec un même acide énantiopur ?

> [!INDICATION]
> Choisir deux signaux bien séparés représentant chacun le même nombre de protons. Que mesurent leurs intégrales ?

#### Solution
Esters **diastéréoisomères** (R)-acide–(R)-7 et (R)-acide–(S)-7 : non images dans un miroir → propriétés physiques différentes, notamment des **signaux RMN ¹H distincts et intégrables**.

Si l'estérification est quantitative et sans racémisation, les intégrales $I_R$ et $I_S$ de deux signaux résolus correspondant au même nombre de protons donnent les proportions des deux énantiomères initiaux de 7. L'**excès énantiomérique** vaut alors

$$\boxed{ee=\frac{|I_R-I_S|}{I_R+I_S}}$$

### Q41
> [!INDICATION]
> Comparer la disponibilité des doublets libres des deux azotes de la DMAP. Lequel participe à la conjugaison avec le cycle ?

> [!INDICATION]
> Après la réaction acido-basique, identifier le site électrophile du motif N=C=N et suivre le doublet d'une liaison π au cours de l'addition.

#### Solution
Le site basique de la DMAP est **l'azote du cycle pyridinique**. Son doublet est extérieur au sextet aromatique, tandis que le doublet de l'autre azote est délocalisé par conjugaison avec le cycle.

1. La DMAP capte le proton de RCO₂H et donne DMAPH⁺ et RCO₂⁻.
2. Un doublet de l'oxygène du carboxylate attaque le carbone central électrophile de Cy–N=C=N–Cy. Le doublet π d'une liaison C=N passe sur l'azote. On obtient $\mathrm{R{-}C(=O){-}O{-}C(=N{-}Cy){-}N^-{-}Cy}$, dont le carbone attaqué est trigonal.
3. L'azote chargé négativement capte le proton de DMAPH⁺. La DMAP est régénérée et on obtient l'**O-acylisourée** $\mathrm{R{-}C(=O){-}O{-}C(=N{-}Cy){-}NH{-}Cy}$.

### Q42
> [!INDICATION]
> Sur la figure 12, quel atome de la DMAP est lié au carbone de l'acyle ? Identifier la liaison formée puis celle qui doit se rompre.

> [!INDICATION]
> Comparer l'effet électronique des groupes liés au carbonyle et la facilité de leur départ après l'attaque de l'alcool.

#### Solution
L'espèce appelée « ion acylium » dans la figure 12 est un **ion acylpyridinium** $\mathrm{[R{-}C(=O){-}DMAP]^+}$, lié par l'azote du cycle.

1. **Addition nucléophile** de la DMAP sur le carbonyle de l'O-acylisourée, avec formation d'un intermédiaire tétraédrique.
2. **Élimination** avec reformation du carbonyle et départ de l'anion $\mathrm{{}^{-}O{-}C(=N{-}Cy){-}NH{-}Cy}$, qui donnera la dicyclohexylurée après protonation et tautomérie.

Le groupe pyridinium chargé positivement appauvrit le carbone du carbonyle en électrons. L'alcool peut l'attaquer, puis la DMAP peut partir sous forme neutre. Dans l'acide carboxylique, le groupe OH stabilise le carbonyle par donation d'un doublet et HO⁻ est un mauvais groupe partant. **L'acylpyridinium est donc beaucoup plus réactif envers l'alcool.**

### Q43
> [!INDICATION]
> Quel groupe remplace le proton de l'alcool dans la figure 13 ? Tenir compte du devenir de ce proton en présence d'un excès d'imidazole.

#### Solution
Le numéro **8** désigne ici l'éther silylé de la figure 13, distinct de la bromohydrine de la figure 8. On note ROH l'alcool 7 et ROTBS l'éther 8. L'imidazole, noté Im, capte le proton libéré lors de la silylation.

$$\boxed{\mathrm{ROH + TBSCl + Im}\xrightarrow{\mathrm{DMF}}\mathrm{ROTBS + ImH^+ + Cl^-}}$$

### Q44
> [!INDICATION]
> Croiser le déplacement chimique du proton à 9,71 ppm avec la bande IR. Que révèle le triplet sur le carbone voisin ? La figure 15 renseigne sur la protection qui subsiste.

> [!INDICATION]
> Inverser les étapes de l'acétalisation en milieu acide. Sous quelle forme chaque groupe éthoxy peut-il partir ?

#### Solution
$$\boxed{9 = OHC-CH_2-CH(OTBS)-CH_2-CH_2-CH=CH_2}$$

```text
O   OTBS
║   │
●   ●   ●
 ╲ ╱ ╲ ╱ ╲
  ●   ●   ●══●
```

RMN ¹H : triplet apparent à **9,71 ppm (1H)** = proton aldéhyde –CHO, couplé au CH₂ voisin. IR : bande intense à **1 725 cm⁻¹** = ν(C=O) aldéhyde. La présence du groupe OTBS dans 13 (figure 15) confirme qu'il a été conservé lors de la formation de 9.

**Mécanisme.** Sur l'acétal R–CH(OEt)₂, la protonation d'un oxygène éthoxy permet le départ d'éthanol. L'eau attaque le carbone de l'ion oxocarbénium $\mathrm{R{-}CH{=}O^+{-}Et}$. Une déprotonation donne l'hémiacétal R–CH(OH)(OEt). La protonation du groupe éthoxy restant permet le départ d'une seconde molécule d'éthanol, tandis qu'un doublet de l'oxygène du OH reforme le carbonyle. L'aldéhyde protoné $\mathrm{R{-}CH{=}OH^+}$ perd un proton, ce qui régénère le catalyseur acide. Le triplet observé s'explique par deux constantes de couplage voisines avec les protons du CH₂ adjacent.

### Q45
> [!INDICATION]
> Quelle espèce forme la base en retirant un proton en α du carbonyle ? Sur quels atomes cette espèce peut-elle être reprotonée ?

> [!INDICATION]
> Couper dans 11 la liaison entre le carbone portant OH et le carbone voisin. Quel composé carbonylé apporte le groupe –CH₂OH ?

#### Solution
Isomérisation = **tautomérie céto-énolique** (via l'énolate). **10 = formaldéhyde HCHO** ; l'énolate de la 3-méthylbutanone (côté isopropyle, énolate le plus substitué) s'additionne sur HCHO → 11 = CH₃–CO–C(CH₃)₂–CH₂OH (4-hydroxy-3,3-diméthylbutan-2-one), dont l'OH est protégé par TBDPSCl (imidazole, DMF) → 12.

### Q46
> [!INDICATION]
> Dans le diol de la figure 16, quel OH peut former un cycle à six chaînons en attaquant la cétone protonée ? Suivre le devenir de l'oxygène du carbonyle.

> [!INDICATION]
> Comparer les deux cations de la figure 16. Quels atomes disparaissent et quel système de doubles liaisons se forme ?

> [!INDICATION]
> Classer les deux orbitales du tableau 9 par énergie. Identifier celle qui reçoit le doublet du méthanol, puis comparer les valeurs absolues de ses coefficients.

#### Solution
**Formation de l'oxonium.** Le CSA dans le méthanol permet de déprotéger le groupe OTBS de 13 en conservant le groupe OTBDPS. Dans le diol ainsi obtenu, la protonation du carbonyle rend son carbone plus électrophile. Un doublet de l'oxygène du OH en position δ, sur le carbone portant R₂, attaque ce carbone. Les électrons π de C=O passent sur l'oxygène du carbonyle. Une déprotonation donne un **hémicétal à six chaînons**. La protonation du OH issu du carbonyle permet le départ de H₂O. Un doublet de l'oxygène du cycle forme alors la liaison double O₁⁺=C₂ de l'oxonium de la figure 16.

**Formation de l'oxocarbénium.** Avec la numérotation du modèle du tableau 9, une seconde déshydratation enlève H en C3 et OH en C4. Une déprotonation en C3 peut d'abord donner l'éther d'énol O₁–C₂=C₃–C₄(OH). Après protonation du OH en C4 et départ d'eau, le cation obtenu est **stabilisé par conjugaison**. La délocalisation de la charge est le moteur de cette étape.

Les deux principales formes mésomères du motif conjugué sont $\mathrm{O_1{-}C_2{=}C_3{-}C_4^+}\ \longleftrightarrow\ \mathrm{O_1^+{=}C_2{-}C_3{=}C_4}$.

**Addition de Michaël.** Des deux orbitales frontalières du cation, **OF₂ est la HO** (−14,6 eV) et **OF₁ la BV** (−4,2 eV). Le doublet de l'oxygène du méthanol, sa HO, interagit avec cette BV. Dans OF₁, les valeurs absolues des coefficients en O1, C2, C3 et C4 sont respectivement 0,42, 0,56, 0,24 et **0,65**. L'attaque en **C4** est donc favorisée sous contrôle orbitalaire. Les électrons π de C3=C4 forment la liaison C2=C3 et ceux de O1=C2 reviennent sur O1. Après déprotonation du groupe méthanol fixé, on retrouve le groupe OMe en C4 et la double liaison du dihydropyrane **14**.

> [!PIEGE]
> L'orbitale vacante est la plus haute en énergie des deux orbitales frontalières du cation. Le signe global d'une orbitale est arbitraire. Ici, c'est la valeur absolue du coefficient sur chaque site qui compte.

### Q47
> [!INDICATION]
> Quel composé carbonylé peut-on préparer par oxydation ménagée de l'alcool benzylique ? Possède-t-il un hydrogène en α du carbonyle ?

> [!INDICATION]
> Quel partenaire peut s'autocondenser ? Adapter l'ordre d'ajout pour limiter cette réaction, puis chercher comment obtenir la double liaison conjuguée.

#### Solution
1. **Oxydation** de PhCH₂OH en PhCHO (MnO₂ activé, CH₂Cl₂, TA) ;
2. **Aldolisation croisée** avec CH₃CH₂CHO (NaOH dilué, 0–10 °C, propanal ajouté lentement au benzaldéhyde sans H en α pour limiter l'autoaldolisation du propanal) → Ph–CH(OH)–CH(CH₃)–CHO ;
3. **Déshydratation** (chauffage, catalyse acide ou basique) pour former l'α-méthylcinnamaldéhyde.

$$\boxed{Ph-CH=C(CH_3)-CHO}$$

La double liaison représentée figure 17 est de géométrie E, avec Ph et CHO de part et d'autre de la double liaison.

### Q48
> [!INDICATION]
> Repérer les espèces régénérées dans les deux boucles de la figure 18 et l'oxydant consommé dans le bilan.

> [!INDICATION]
> Suivre d'abord les ligands chlorure et eau, puis les liaisons Pd–O et Pd–C. À quelle étape apparaît la liaison Pd–H ?

#### Solution
Le complexe **[PdCl₄]²⁻** est le catalyseur au palladium(II). **CuCl₂** joue le rôle de cocatalyseur d'oxydoréduction. Il réoxyde Pd(0) en Pd(II) et le CuCl formé est réoxydé en CuCl₂ par O₂, l'oxydant terminal consommé.

- **A → B** est une **substitution de ligand**. Une molécule d'eau remplace un ligand chlorure. L'alcène reste coordonné au palladium.
- Après déprotonation de l'eau coordonnée en B, **C → D** est l'**insertion de l'alcène dans la liaison Pd–OH**. Le groupe OH se fixe sur le carbone portant R et Pd sur le CH₂ terminal.
- **D → E** est une **β-élimination d'hydrure**. Le transfert au palladium du H porté par le carbone en β forme une liaison Pd–H et l'énol coordonné. La méthylcétone n'est libérée qu'après la réinsertion E → F.

### Q49
> [!INDICATION]
> Additionner les étapes des deux boucles et simplifier les espèces régénérées. Quel coefficient de O₂ faut-il pour une molécule d'alcène ?

#### Solution
$$\boxed{R-CH=CH_2 + \frac{1}{2}\,O_2 \rightarrow R-CO-CH_3}$$

### Q50
> [!INDICATION]
> Inverser la répartition des groupes OH et Pd sur les deux carbones de la double liaison à l'étape d'insertion. Quelle fonction obtient-on après réarrangement de l'énol ?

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

#### Compléments de cours — Chimie organique de la synthèse

**Organomagnésiens.** Préparation anhydre (éther/THF, atmosphère inerte, amorçage à l'iode, ajout goutte à goutte du bromure sur Mg en excès pour limiter le couplage de Wurtz). Le carbone lié au magnésium a un caractère nucléophile et basique : attaque des dérivés carbonylés (addition nucléophile) et des époxydes (SN2 au carbone le moins encombré), et des orthoformiates (substitution sur le carbone acétalique, PhO⁻ meilleur nucléofuge qu'EtO⁻ dans 4).

**Époxydation et ouverture.** Peracide (m-CPBA) + C=C → époxyde (NaHCO₃ tamponne l'acide formé). Ouverture par RMgX : SN2 au C le moins encombré, géométrie conservée en C2 avec changement de descripteur pour 6 → 7 ; par Br⁻ (MgBr₂ présent) → bromohydrine, recyclable en époxyde par Williamson intramoléculaire (base forte).

**Spectroscopies.** RMN ¹H : un signal par groupe de protons équivalents ; multiplicité liée aux couplages avec les groupes de protons voisins (dd, t, q, m) ; déplacements caractéristiques (–CH=O 9,5–10 ; –CH=C– 4,5–6 ; –CH–OR 3,3–3,7 ; –CH–C=C– 1,6–2,5 ; –CH–C– 0,9–1,3). IR : C=O vers 1 710–1 750 cm⁻¹. L'estérification des deux énantiomères d'un alcool par un acide énantiopur donne des diastéréoisomères : leurs signaux RMN distincts permettent de mesurer l'excès énantiomérique.

**Estérification activée (DCC/DMAP).** L'acide + DCC → O-acylisourée (la DMAP, base, déprotonne l'acide dont le carboxylate attaque le C central du DCC) ; la DMAP attaque ensuite le carbonyle de l'O-acylisourée → élimination de l'anion dérivé de l'isourée → ion acylpyridinium, électrophile fort, qui réagit avec l'alcool.

**Protecteurs et déprotections.** TBSCl/imidazole silyle un alcool (TBS) ; TBDPSCl en silyle un autre (TBDPS, plus résistant) ; hydrolyse acide (TFA 10 %) d'un acétal → aldéhyde (sans toucher au TBS) ; CSA/MeOH déprotège sélectivement le TBS en présence de TBDPS.

**Cyclisations par cations oxocarbénium.** Diol portant une cétone (acide catalytique) → hémicétal cyclique → protonation → départ d'eau → oxonium → seconde déshydratation → oxocarbénium stabilisé par conjugaison → addition de Michaël d'un nucléophile (ici MeOH) sur le carbone au plus gros coefficient de la LUMO → dihydropyrane.

**Procédé Wacker.** Alcène terminal RCH=CH₂ + ½O₂ → méthylcétone RCOCH₃, catalysé par Pd(II) ([PdCl₄]²⁻) réoxydé par CuCl₂ (le CuCl obtenu est réoxydé par O₂). Cycle : coordination de l'alcène, substitution d'un chlorure par l'eau puis déprotonation, insertion de l'alcène dans Pd–OH, β-élimination d'hydrure (énol), réinsertion puis libération de la cétone et de Pd(0). L'insertion avec fixation de OH sur le carbone terminal donne l'aldéhyde linéaire (isomère de fonction).

## Bilan

**Méthodes à retenir** :

- **Cinétique nucléaire** : $A = A_0 e^{-\lambda t}$, $T = \ln2/\lambda$, datation $t = \frac{T}{\ln2}\ln(A_0/A)$ (âge ≈ 33 000 ans pour Chauvet), avec la critique essentielle de l'hypothèse A₀ constante (calibration Δ¹⁴C, figure 1) — Q1–Q4.
- **OM par la méthode des fragments** : appariement par symétrie (s/a sous les trois plans), OM liantes/antiliantes, écart σ > écart π ; CO₂ : 8 e⁻ π (2 liantes + 2 non liantes), HOMO non liante (longueur C–O peu modifiée dans CO₂⁺), LUMO π* attaquée par H₂O → H₂CO₃ — Q5–Q10.
- **Équilibres hétérogènes et thermodynamique** : condition $\sum_i\nu_i\mu_i=0$, $s = c^\circ K^\circ P_{CO_2}/P^\circ$ ; Van't Hoff (ΔrH° = −21 kJ/mol → K° ×0,35 de 50 à 100 °C, accord qualitatif avec le tableau 5) ; relargage au NaCl (tableau 5) ; effet du pH (diacide) ; Q17 : K° = 10⁻⁸, s ≈ 8,2×10⁻⁴ mol/L — Q11–Q17.
- **Changements d'état et diagrammes** : point triple (5,18 bar ; −56,6 °C) et point critique (73,8 bar ; 31,1 °C) du CO₂ ; liquide à 4 °C/300 bar (stabilité des lacs conditionnée par les masses volumiques locales) ; supercritique à 100 bar/40 °C, compression d'environ ×240 pour 1 t — Q18–Q21 ; ions silicatés (ordres 4/3 vs 1) ; diagramme binaire diopside/anorthite (eutectique 1 270 °C, w = 0,60) et décompte des degrés de liberté (paliers/ruptures de pente) ; K° = exp(−ΔrG°/RT) ≈ 3,9 — Q22–Q25.
- **Chimie organique** : Grignard (préparation anhydre, Wurtz, attaque de l'orthoformiate et de l'époxyde) ; époxydation au m-CPBA ; lavages redox (E°, papier iodo-amidonné) ; RMN ¹H (multiplicités, déplacements) ; stéréochimie (SN2, géométrie conservée en C2 mais R devient S, énantiomères/diastéréoisomères, ee par dérivatisation chirale) ; DCC/DMAP et ion acylpyridinium ; silylations TBS/TBDPS et hydrolyse d'acétal (aldéhyde : RMN 9,71 ppm, IR 1 725 cm⁻¹) ; tautomérie céto-énolique, aldolisation ; cyclisation par oxonium/oxocarbénium avec les OF (HOMO nucléophile – LUMO cation, coefficient maximal en valeur absolue en C4 de OF₁) ; Wacker (alcène terminal → méthylcétone, régioisomère aldéhyde) — Q26–Q50.

**Pré-requis à revoir** : lois de décroissance radioactive ; construction d'OM par symétrie et orbitales frontalières ; potentiels chimiques, loi de Van't Hoff, variance ; diagrammes d'état et binaires ; mécanismes de la chimie organique (SN2, additions nucléophiles, estérification, époxydation, protections/déprotections, Wacker).

**Questions classiques transposables à d'autres sujets** : Q4 (datation), Q9 (ordre de liaison π), Q14 (Van't Hoff quantitatif), Q17 (solubilité à pH fixé), Q21 (gaz parfait puis supercritique), Q24 (variance et courbes de refroidissement), Q25 (K° d'une réaction), Q32 (attribution RMN), Q35 (ouverture d'époxyde), Q40 (mesure d'ee), Q44 (hydrolyse d'acétal), Q46 (OF et cyclisation), Q49 (bilan du Wacker).
