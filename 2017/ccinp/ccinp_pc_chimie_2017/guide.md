# CCINP PC — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2017 (jeudi 4 mai, 14 h–18 h, **calculatrices autorisées**, 4 h). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données regroupées en fin de sujet : constantes usuelles (N_A, R, F, RT ln10/F ≈ 0,06 V à 298 K), énergies d'OA, températures de fusion (dont l'eutectique CaCl₂–NaCl à x_NaCl = 0,48 et 500 °C), masses molaires et masse volumique de l'eau, conductivités de NaCl selon l'état physique, enthalpies et capacités thermiques standard, K_e, potentiels standard, caractéristiques de la phénolphtaléine, pKa usuels, tables RMN ¹H (δ et J).

**Découpage et notions mobilisées** :

- **Problème 1 — Le sodium (Q1–Q23)** : structure électronique et noyau ; radioactivité (loi de décroissance, demi-vie, dilution du ²⁴Na pour mesurer un volume sanguin) ; cristal cubique centré et masse volumique ; réaction Na/eau (potentiels standard, constante d'équilibre, bilan thermique à P constante) ; stockage ; électrolyse du NaCl fondu (cellule Downs, conductivités, diagramme binaire NaCl–CaCl₂, tension minimale) ; accumulateur soufre–sodium (diagramme E–pH du soufre, fem = fem°, Gibbs-Helmholtz, masses actives) ; diagramme d'OM de NaH.
- **Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine (Q24–Q50)** : stéréochimie (chiralité, règles CIP) ; chimie organique (époxydation, acétylures et Grignard, ouverture d'époxyde, RMN ¹H, lavages/séchage/rendement, stéréosélectivité, silylation TES, protection Boc, activation du pont disulfure en thiosulfonate, déprotection acide hétérogène, réaction de Mitsunobu et macrolactonisation) ; catalyse au palladium (aminocarbonylation, cycle catalytique, liaison Pd–CO par les OM frontalières).

**Difficulté et gestion du temps** : 4 h pour 50 questions (~5 min/question en moyenne) ; les deux problèmes sont indépendants, on peut les aborder dans l'ordre. Questions « rapportant vite » : Q1–Q6, Q8–Q9, Q12–Q13, Q15–Q17, Q25–Q26, Q29, Q31–Q32, Q35, Q40, Q45–Q46, Q48–Q50. Questions plus délicates : Q7 (bilan thermique avec C_p des ions), Q11 (diagramme binaire), Q19 (Gibbs-Helmholtz), Q36–Q38 (mécanismes), Q43 (mécanisme de Mitsunobu).

**Limite de la source** : extraction texte sans OCR des figures ; les structures (figures 1 à 13) et le diagramme E–pH (figure 14) sont des images. Pour les questions qui s'y appuient (Q24, Q33, Q44, Q47 principalement), la méthode est donnée et la réponse déductible du texte, sans inventer de lecture de figure.

## Problème 1 — Le sodium

**Rappel de cours — atome et noyau.** Configuration électronique : remplir les sous-couches par énergie croissante (1s, 2s, 2p, 3s…), Z électrons pour l'atome neutre. Noyau $^{A}_{Z}X$ : Z protons, N = A − Z neutrons. Radioactivité : loi du premier ordre $N(t) = N_0 e^{-kt}$, demi-vie $T = \ln2/k$ ; la dilution d'un traceur radioactif se corrige par le facteur de décroissance $2^{-t/T}$.

**Rappel de cours — thermochimie et électrochimie.** À P constante, $Q_P = \Delta H$ ; bilan adiabatique : $\Delta H_{\text{réaction}} + C_P^{\text{milieu}}\,\Delta T = 0$. Pile : $E = E_{\text{cathode}} - E_{\text{anode}}$, $\Delta_r G^\circ = -nFE^\circ$, $\log K = nE^\circ/0{,}06$ à 298 K. Couple de l'eau à pH 14 : $E^\circ(\mathrm{H_2O/H_2}) = E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{F}\ln K_e$. Capacité d'un accumulateur : $Q = n_e F$.

### Q1
> [!INDICATION]
> Z(Na) = 11 : écrire la configuration en remplissant les sous-couches ; la famille se lit sur l'électron de valence (colonne de la classification).

> [!INDICATION]
> Pour le noyau $^{23}\mathrm{Na}$ : A = Z + N, donc N = A − Z.

#### Solution
Configuration électronique dans l'état fondamental :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^1 \quad\text{soit}\quad [\mathrm{Ne}]\,3s^1}$$

Un seul électron de valence (3s¹), colonne 1 : le sodium appartient à la **famille des métaux alcalins**.

Noyau de $^{23}_{11}\mathrm{Na}$ : **11 protons et N = 23 − 11 = 12 neutrons**.

### Q2
> [!INDICATION]
> Demi-vie : définition en une phrase (moitié des noyaux désintégrés).

> [!INDICATION]
> Pour le choix du traceur : comparer les demi-vies (15 h contre 2,6 ans) et la conséquence sur l'irradiation du patient et la durée de validité de la mesure.

#### Solution
**Demi-vie** t₁/₂ : durée au bout de laquelle la moitié des noyaux d'un radionucléide initialement présents se sont désintégrés.

On utilise le ²⁴Na (t₁/₂ = 15 h) plutôt que le ²²Na (t₁/₂ = 2,6 ans) : le traceur s'élimine rapidement, l'irradiation du patient reste limitée, et la mesure reste possible 6 h après l'injection (il reste ≈ 76 % du ²⁴Na). Le ²²Na constituerait une source radioactive durable dans le sang : dose délivrée beaucoup trop élevée.

### Q3
> [!INDICATION]
> Écrire les équations de désintégration en conservant Z et A : le positon a Z = +1, l'électron Z = −1.

> [!INDICATION]
> Loi de vitesse : la désintégration est du premier ordre ; intégrer dN/dt = −kN, puis définir T par N(T) = N₀/2.

#### Solution
Émetteur β⁺ (²²Na) :

$$\mathrm{^{22}_{11}Na \rightarrow ^{22}_{10}Ne + ^{0}_{+1}e + \nu}$$

Émetteur β⁻ (²⁴Na) :

$$\mathrm{^{24}_{11}Na \rightarrow ^{24}_{12}Mg + ^{0}_{-1}e + \bar{\nu}}$$

Loi de vitesse du premier ordre :

$$\frac{dN}{dt} = -k\,N$$

par intégration :

$$N(t) = N_0\,e^{-kt}$$

Demi-vie :

$$\boxed{T = \frac{\ln 2}{k}}$$

### Q4
> [!INDICATION]
> C'est un problème de dilution : n(t) = C × V_sang. Attention : la quantité mesurée à 6 h est ce qui reste après décroissance radioactive — appliquer le facteur 2^(−t/T) à n₀.

> [!INDICATION]
> Comparer au volume sanguin moyen annoncé (75 mL/kg pour 80 kg).

#### Solution
Quantité injectée : $n_0 = C_0 V_0 = 1{,}0\times10^{-3} \times 10\times10^{-3} = 1{,}0\times10^{-5}$ mol.

Restant à t = 6 h (T = 15 h, élimination biologique négligée) :

$$n(6\,\mathrm{h}) = n_0\,2^{-6/15} = 1{,}0\times10^{-5}\times0{,}758 \approx 7{,}6\times10^{-6}\,\mathrm{mol}$$

Concentration mesurée : $C = \dfrac{1{,}5\times10^{-8}}{10\times10^{-3}} = 1{,}5\times10^{-6}$ mol/L.

$$\boxed{V_{\mathrm{sang}} = \frac{n(6\,\mathrm{h})}{C} = \frac{7{,}6\times10^{-6}}{1{,}5\times10^{-6}} \approx 5{,}1\,\mathrm{L}}$$

Commentaire : la valeur moyenne pour 80 kg est 75 mL/kg × 80 kg = 6,0 L ; la valeur mesurée (≈ 5 L) est du même ordre, légèrement inférieure — la dilution est cohérente (sans correction de décroissance, on trouverait 6,7 L).

> [!PIEGE]
> Oublier la décroissance radioactive du ²⁴Na pendant les 6 h (facteur 2^(−6/15) ≈ 0,76) fausse le résultat d'environ 30 %.

### Q5
> [!INDICATION]
> La grandeur qui décide si un solide flotte est sa masse volumique, comparée à celle de l'eau. La calculer à partir de la maille cubique centrée : paramètre a = 4R/√3 et Z = 2 atomes par maille.

#### Solution
$$a = \frac{4R_{\mathrm{Na}}}{\sqrt{3}} = \frac{4\times186\,\mathrm{pm}}{\sqrt3} \approx 430\,\mathrm{pm} = 4{,}30\times10^{-8}\,\mathrm{cm}$$

$$\rho_{\mathrm{Na}} = \frac{2\,M_{\mathrm{Na}}/N_A}{a^3} = \frac{2\times23/(6{,}02\times10^{23})}{(4{,}30\times10^{-8})^3}\,\mathrm{g\,cm^{-3}}$$

$$\boxed{\rho_{\mathrm{Na}} \approx 0{,}96\,\mathrm{g\,cm^{-3}} < 1{,}0\,\mathrm{g\,cm^{-3}}}$$

Le sodium flotte sur l'eau.

> [!METHODE]
> Masse volumique d'un cristal : ρ = Z·M/(N_A·a³), avec le paramètre de maille relié au rayon métallique selon le type de maille (cubique centrée : a√3 = 4R).

### Q6
> [!INDICATION]
> Écrire la demi-équations puis le bilan avec l'eau. Le couple de l'eau en milieu basique s'obtient à partir de E°(H⁺/H₂) = 0 et de K_e = 10⁻¹⁴.

> [!INDICATION]
> Constante d'équilibre d'une réaction d'oxydoréduction : log K = nE°pile/(RT ln10/F) ≈ nE°pile/0,06 V.

#### Solution
$$\mathrm{2\,Na_{(s)} + 2\,H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)} + H_{2(g)}}$$

À pH 14 : $E^\circ(\mathrm{H_2O/H_2}) = 0 + \frac{RT}{F}\ln K_e \approx -0{,}06\times14 = -0{,}84$ V.

$$E^\circ_{\mathrm{pile}} = -0{,}84 - (-2{,}71) = 1{,}87\,\mathrm{V}, \qquad n = 2$$

$$\log K = \frac{2\times1{,}87}{0{,}06} \approx 62 \quad\Rightarrow\quad \boxed{K \approx 10^{62} \gg 1}$$

La réaction est **quantitative (totale)**.

### Q7
> [!INDICATION]
> À P constante (1 bar), la chaleur échangée est l'enthalpie : Q_P = ΔH. Calculer Δ_rH° de la réaction Na + H₂O à partir des Δ_fH° données.

> [!INDICATION]
> Pour T_max : bilan adiabatique — la chaleur de réaction sert à élever la température du milieu final ; assembler la capacité thermique du milieu (eau restante + ions + H₂) avec les C°P données.

#### Solution
Pour $\mathrm{Na + H_2O \rightarrow Na^+ + HO^- + \tfrac12 H_2}$ :

$$\Delta_r H^\circ = (-240) + (-230) + 0 - (-290) = -180\,\mathrm{kJ\,mol^{-1}}$$

n(Na) = 0,230/23 = 1,0×10⁻² mol :

$$\Delta H = 1{,}0\times10^{-2}\times(-180\times10^{3}) = \boxed{-1{,}8\,\mathrm{kJ}}$$

(exothermique). Bilan adiabatique à P constante (hypothèses : système isolé, réaction totale, C_p constantes, pas de vaporisation) :

$$C_P^{\mathrm{milieu}} \approx (100/18-0{,}01)\times80 + 0{,}01\times50 + 0{,}01\times(-150) + 0{,}005\times30 \approx 443\,\mathrm{J\,K^{-1}}$$

$$\Delta T = \frac{1800}{443} \approx 4{,}1\,\mathrm{K} \quad\Rightarrow\quad \boxed{T_{\max} \approx 302\,\mathrm{K}\ (\approx 29\,^\circ\mathrm{C})}$$

Commentaire : élévation modeste (≈ 4 K) ; le danger vient surtout du H₂ dégagé (inflammation possible, explosion).

> [!PIEGE]
> Ne pas oublier que HO⁻ a une C°P **négative** (−150 J/K/mol) dans les données, et que l'eau consommée (0,01 mol) ne participe plus au chauffage.

### Q8
> [!INDICATION]
> Na est au degré +I : l'oxyde est Na₂O. L'oxyder par O₂, puis le dissoudre dans l'eau.

> [!INDICATION]
> La coloration vient des ions formés en solution : comparer le pH au domaine de virage de la phénolphtaléine (donné en données).

#### Solution
Oxyde : $\boxed{\mathrm{Na_2O}}$. Formation : $\mathrm{4\,Na_{(s)} + O_{2(g)} \rightarrow 2\,Na_2O_{(s)}}$.

Dissolution : $\mathrm{Na_2O_{(s)} + H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)}}$.

La solution est fortement basique (HO⁻, pH > 10) : la phénolphtaléine (incolore en acide, rose en basique, virage pH 8,2–10,0) vire au **rose fuchsia**.

### Q9
> [!INDICATION]
> Le sodium réagit avec l'eau et s'oxyde à l'air : le conserver immergé dans un liquide inerte anhydre.

#### Solution
Conserver le sodium métallique **sous huile de paraffine** (huile minérale / hydrocarbure anhydre), à l'abri de l'air et de l'humidité, éventuellement sous atmosphère inerte (argon).

### Q10
> [!INDICATION]
> Utiliser les conductivités données selon l'état physique (solide : isolant ; liquide : conducteur ionique) et, pour l'aqueux, comparer les potentiels de réduction de l'eau et de Na⁺.

#### Solution
- **Solide** : non (σ ≈ 10⁻¹⁶–10⁻² S/cm, ions immobilisés).
- **Solution aqueuse** : non — l'eau est réduite avant Na⁺ ($E(\mathrm{H_2O/H_2}) \approx -0{,}83$ V ≫ −2,71 V) : on obtiendrait H₂ ; et Na formé réagirait avec l'eau.
- **Liquide fondu** : oui (σ ≈ 10⁻¹–10³ S/cm) ; il faut T > 800 °C, d'où l'ajout de CaCl₂/BaCl₂ pour travailler vers 600 °C.

### Q11
> [!INDICATION]
> Construire le diagramme simplifié T = f(x_NaCl) : deux liquidus depuis 800 °C et 772 °C se rejoignant à l'eutectique E (x = 0,48 ; 500 °C, donné en données), solidus horizontal à 500 °C. Non-miscibilité des solides → deux domaines solides.

> [!INDICATION]
> Placer le point (x = 0,48 ; 600 °C) : que vaut la température par rapport au liquidus ? Quelle phase obtient-on ?

#### Solution
Domaines : au-dessus du liquidus, **L seul** ; entre liquidus et 500 °C : **L + NaCl(s)** (x > 0,48) ou **L + CaCl₂(s)** (x < 0,48) ; sous 500 °C : **NaCl(s) + CaCl₂(s)**.

Point représentatif : $x_{\mathrm{NaCl}} = 0{,}48$, T = 600 °C > 500 °C → **une seule phase liquide L** : sel fondu homogène. L'ajout de CaCl₂ abaisse la température de fusion de 800 °C à ≈ 500–600 °C.

> [!METHODE]
> Diagramme binaire simple avec eutectique : repérer E (donné), tracer les liquidus, l'isotherme du solidus ; un point au-dessus du liquidus = liquide homogène.

### Q12
> [!INDICATION]
> « Gaz verdâtre » = dichlore. À l'anode a lieu l'oxydation des ions présents (Cl⁻), à la cathode la réduction de Na⁺.

#### Solution
Gaz anodique : $\boxed{\mathrm{Cl_{2(g)}}}$.

$$\mathrm{Cathode :\ Na^+ + e^- \rightarrow Na_{(l)}} \qquad \mathrm{Anode :\ 2\,Cl^- \rightarrow Cl_{2(g)} + 2\,e^-}$$

$$\mathrm{Bilan :\ 2\,NaCl_{(l)} \rightarrow 2\,Na_{(l)} + Cl_{2(g)}}$$

### Q13
> [!INDICATION]
> Tension minimale théorique = différence des potentiels standard des deux couples mis en jeu (Cl₂/Cl⁻ et Na⁺/Na).

> [!INDICATION]
> Comparer à 7 V : que paie l'écart ? Et pourquoi l'aqueux ne convient-il pas malgré tout (penser au couple de l'eau) ?

#### Solution
$$U_{\min} = E^\circ(\mathrm{Cl_2/Cl^-}) - E^\circ(\mathrm{Na^+/Na}) = 1{,}36 - (-2{,}71) = \boxed{4{,}07\,\mathrm{V}}$$

La cellule Downs fonctionne sous 7 V > 4,07 V : l'écart couvre la chute ohmique et les surtensions (et l'effet Joule entretient la fusion). En solution aqueuse, même 4,07 V ne donneraient pas Na : l'eau se réduit à ≈ −0,83 V, bien avant Na⁺ (−2,71 V).

### Q14
> [!INDICATION]
> Le bain contient CaCl₂ (et BaCl₂) : comparer E°(Ca²⁺/Ca) et E°(Ba²⁺/Ba) à E°(Na⁺/Na) — que se passe-t-il à la cathode ?

#### Solution
$E^\circ(\mathrm{Ca^{2+}/Ca}) = -2{,}87$ V et $E^\circ(\mathrm{Ba^{2+}/Ba}) = -2{,}91$ V sont très voisins de −2,71 V : co-réduction partielle → les impuretés du sodium liquide sont essentiellement du **calcium métallique** (un peu de baryum).

### Q15
> [!INDICATION]
> Classer les six espèces selon leur degré d'oxydation du soufre (+VI, 0, −II) et selon le pH (formes acides/basiques, frontières verticales à pH ≈ 7,0 et 12,9 d'après les pKa).

> [!INDICATION]
> Pour H₂S → S : à pH fixé, augmenter E (oxydation) fait changer de domaine ; comparer la frontière S/H₂S à E°(O₂/H₂O) = 1,23 V.

#### Solution
Attribution : **A** = HSO₄⁻, **F** = SO₄²⁻, **B** = S(s), **C** = H₂S, **D** = HS⁻, **E** = S²⁻.

Justification : à pH acide, oxyder H₂S (E croissant) fait passer du domaine C au domaine B dès E ≈ +0,1 V (frontière S/H₂S du diagramme) ; l'air (E°(O₂/H₂O) = 1,23 V) oxyde donc spontanément H₂S en soufre solide.

> [!PIEGE]
> Ne pas confondre oxydation de H₂S en S (E ≈ +0,1 V) et en sulfate (E plus élevé, domaine A/F) : la formation naturelle de soufre correspond au premier palier.

### Q16
> [!INDICATION]
> En milieu alcalin, S(0) peut être à la fois réduit (en S²⁻) et oxydé (en SO₄²⁻, seule espèce oxydée du diagramme) : écrire les deux demi-équations en milieu basique et les combiner.

#### Solution
Demi-réactions : $S + 2e^- \rightarrow S^{2-}$ (réduction) ; $S + 8HO^- \rightarrow SO_4^{2-} + 4H_2O + 6e^-$ (oxydation). Combinaison (×3 + ×1) :

$$\boxed{\mathrm{4\,S_{(s)} + 8\,HO^-_{(aq)} \rightarrow 3\,S^{2-}_{(aq)} + SO_4^{2-}_{(aq)} + 4\,H_2O_{(l)}}}$$

C'est une **disproportionation** de S (0 → −II et +VI).

### Q17
> [!INDICATION]
> Compter les électrons de valence (3×6 + 2), répartir en liaisons et doublets sur une chaîne S–S–S (charges formelles −1 aux extrémités).

> [!INDICATION]
> Géométrie autour de l'atome central : méthode VSEPR (2 doublets liants + 2 non liants).

#### Solution
Chaîne $\mathrm{^-S-S-S^-}$ : terminaux avec 3 doublets + 1 liaison (−1) ; central avec 2 doublets + 2 liaisons (0). VSEPR AX₂E₂ → géométrie **coudée**, angle ≈ 109°.

### Q18
> [!INDICATION]
> En décharge, Na est oxydé (anode) et S réduit en S₃²⁻ (cathode) : écrire les demi-équations et le bilan.

> [!INDICATION]
> Porteurs de charge : électrons dans le circuit extérieur (− vers +), Na⁺ à travers la paroi perméable aux seuls cations (compartiment 2 → 1).

#### Solution
$$\boxed{\mathrm{2\,Na_{(l)} + 3\,S_{(l)} \rightarrow Na_2S_3_{(s)}}}$$

Schéma : e⁻ circulent dans le fil de la borne − (Na, anode) vers la borne + (S, cathode) ; Na⁺ migrent à travers l'alumine de (2) vers (1).

### Q19
> [!INDICATION]
> Pourquoi E = E° ? Toutes les espèces de la réaction sont des corps purs condensés (activité 1) — formule de Nernst.

> [!INDICATION]
> Δ_rG° = −nFE° ; puis Δ_rS° = nF·dE°/dT (pente donnée : −0,90 mV/K) ; enfin Δ_rH° = Δ_rG° + TΔ_rS° à 623 K. Les réactifs sont des éléments : Δ_fH°(Na₂S₃) = Δ_rH°.

#### Solution
Phases pures → $E = E^\circ = 1{,}79$ V, n = 2.

$$\Delta_r G^\circ = -2\times9{,}65\times10^{4}\times1{,}79 \approx -3{,}45\times10^{5}\,\mathrm{J\,mol^{-1}}$$

$$\Delta_r S^\circ = nF\frac{dE^\circ}{dT} = 2\times9{,}65\times10^{4}\times(-0{,}90\times10^{-3}) \approx -174\,\mathrm{J\,K^{-1}\,mol^{-1}}$$

À T = 623 K :

$$\Delta_f H^\circ(\mathrm{Na_2S_3}) = \Delta_r H^\circ = -3{,}45\times10^{5} + 623\times(-174) \approx \boxed{-4{,}5\times10^{5}\,\mathrm{J\,mol^{-1}}\ (-454\,\mathrm{kJ\,mol^{-1}})}$$

> [!METHODE]
> Gibbs-Helmholtz appliqué à une pile : Δ_rS° = nF(dE°/dT) et Δ_rH° = Δ_rG° + TΔ_rS°, avec Δ_rG° = −nFE°. Classique pour les accumulateurs (fem mesurée à vide, phases pures).

### Q20
> [!INDICATION]
> Convertir la capacité en coulombs, puis en moles d'électrons (Q = n_e F). Relier n_e aux quantités de Na et de S via le bilan (n = 2).

#### Solution
$Q = 240\times3600 = 8{,}64\times10^{5}$ C → $n_e = 8{,}64\times10^{5}/9{,}65\times10^{4} \approx 8{,}95$ mol.

Bilan n = 2 : $n_{\mathrm{Na}} = n_e$, $n_{\mathrm{S}} = \frac32 n_e$ :

$$m_{\mathrm{Na}} = 8{,}95\times23 \approx \boxed{206\,\mathrm{g}} \qquad m_{\mathrm{S}} = \tfrac32\times8{,}95\times32 \approx \boxed{430\,\mathrm{g}}$$

Commentaire : matières actives ≈ 0,64 kg < masse totale 1,75 kg (boîtier, paroi d'alumine, collecteurs) — cohérent ; densité d'énergie ≈ 226 Wh/kg.

### Q21
> [!INDICATION]
> NaH est ionique : quel ion porte la charge négative ? Comparer les électronégativités pour la polarité.

> [!INDICATION]
> Un réactif protique (H₂O, ROH) libère H₂. En organique, NaH sert à déprotoner les acides faibles (alcools, pKa 16–19).

#### Solution
Lewis : $\mathrm{Na^+\;[H:]^-}$ ; polarité $\mathrm{Na^{\delta+}-H^{\delta-}}$ (χ(H) > χ(Na)).

Réactif : l'eau — $\mathrm{NaH + H_2O \rightarrow NaOH + H_2\uparrow}$. Exemple organique : $\mathrm{ROH + NaH \rightarrow RO^-Na^+ + H_2}$ (alcoolate, synthèse de Williamson).

### Q22
> [!INDICATION]
> Règle des 10 eV : seules les paires d'OA d'écart < 10 eV interagissent. Comparer −13,6 eV (H 1s) à −5,2 eV (Na 3s) et −3,1 eV (Na 3p).

> [!INDICATION]
> Chaque interaction donne une OM liante et une OM antiliante ; les OA non impliquées restent non liantes. Placer les niveaux sur un diagramme.

#### Solution
H(1s)–Na(3s) : Δ = 8,4 eV < 10 eV → interaction → **σ** et **σ\***. H(1s)–Na(3p) : Δ = 10,5 eV > 10 eV → négligée. Les 3 OA 3p de Na restent **non liantes** (vides).

Diagramme (bas → haut) : σ (liante, surtout H 1s) < Na 3s (−5,2 eV) < Na 3p non liantes (−3,1 eV) < σ* (antiliaison, surtout Na 3s).

### Q23
> [!INDICATION]
> Deux électrons de valence (H 1s¹ + Na 3s¹) à placer dans les OM du diagramme de Q22.

> [!INDICATION]
> La polarité se lit sur la localisation de l'OM liante occupée : l'OA la plus basse (H 1s) domine l'OM liante.

#### Solution
Configuration : $(\sigma)^2$, ordre de liaison 1. L'OM σ étant surtout sur H, la paire est localisée sur H → liaison polarisée $\mathrm{Na^{\delta+}-H^{\delta-}}$, caractère **ionique** Na⁺H⁻.

#### Compléments de cours — Problème 1 (thermochimie, électrochimie, diagrammes, OM)

**Masse volumique d'un cristal.** En maille cubique centrée (cc), le contact atomique a lieu sur la diagonale du cube : $a\sqrt{3} = 4R$, et la maille contient Z = 2 atomes. La masse volumique vaut $\rho = ZM/(N_A a^3)$ (Q5 : ρ(Na) ≈ 0,96 g/cm³, d'où la flottaison sur l'eau).

**Réaction redox et constante d'équilibre.** Pour une pile de f.é.m. standard $E^\circ$ échangeant n électrons, $\Delta_r G^\circ = -nFE^\circ$ et, à 298 K, $\log K = \dfrac{nE^\circ}{RT\ln 10/F} \approx \dfrac{nE^\circ}{0{,}06\,\mathrm{V}}$ (Q6). Le couple de l'eau en milieu basique se ramène au couple H⁺/H₂ par $K_e$ : $E^\circ(\mathrm{H_2O/H_2}) = E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{F}\ln K_e$ (pH 14 → ≈ −0,84 V). Conséquence pratique (Q10, Q13) : en solution aqueuse, l'eau (≈ −0,83 V) est toujours réduite avant Na⁺ (−2,71 V) — d'où l'électrolyse du sel fondu.

**Bilan thermique à pression constante.** À P fixée, la chaleur échangée vaut l'enthalpie : $Q_P = \Delta H$. Pour un système adiabatique siège d'une réaction totale, $\Delta H_{\text{réaction}} + C_P^{\text{milieu final}}\,\Delta T = 0$ (Q7). On assemble la capacité thermique de **tout** le milieu final (eau restante, ions, gaz formé) à partir des $C_P$ molaires données — attention aux signes (ici $C_P(\mathrm{HO^-})$ est négative).

**Diagramme binaire solide–liquide à eutectique.** Deux corps purs non miscibles à l'état solide, sans composé défini : liquidus issus des températures de fusion des corps purs, se rejoignant à l'eutectique E (donné ici : x_NaCl = 0,48, 500 °C) ; solidus = isotherme de l'eutectique. Au-dessus du liquidus : liquide homogène L ; entre liquidus et solidus : L + solide du corps pur en excès ; sous le solidus : les deux solides (Q11).

**Pile et accumulateur.** Fem à vide E ; si toutes les espèces sont des corps purs condensés, les activités valent 1 et E = E° (Q19). Relations de Gibbs-Helmholtz appliquées à la pile : $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,\dfrac{dE^\circ}{dT}$, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$. Capacité : $Q = n_e F$ (Q20 : 240 A·h → 8,95 mol d'électrons, puis masses via le bilan de la réaction de décharge).

**Diagramme E–pH.** Frontières verticales aux pKa des couples acide/base (ici H₂S/HS⁻ à pH ≈ 7,0 et HS⁻/S²⁻ à pH ≈ 12,9) ; frontières inclinées pour les couples redox (loi de Nernst). Un point au-dessus d'une frontière redox signifie que la forme oxydée est stable : oxyder H₂S à pH acide conduit au domaine de S(s) dès E ≈ +0,1 V, bien en dessous de E°(O₂/H₂O) = 1,23 V (Q15).

**Orbitales moléculaires d'une diatomique hétéronucléaire (NaH).** Règle pratique de l'énoncé : deux OA d'écart énergétique supérieur à 10 eV n'interagissent pas. Seules H(1s) et Na(3s) (écart 8,4 eV) forment σ et σ* ; Na(3p) reste non liant. Dans une OM liante, l'OA la plus basse domine : la paire de (σ)² est surtout sur H → caractère ionique Na⁺H⁻ (Q22–Q23).

## Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine

**Rappel de cours — stéréochimie.** Une molécule est chirale si elle n'est superposable à aucun de ses images dans un miroir (pas de plan ni de centre de symétrie) ; un carbone porteur de 4 substituants différents est un centre stéréogène. Règles de Cahn-Ingold-Prelog (CIP) : priorités par numéro atomique décroissant (O > N > C > H), ex-aequo au rang suivant ; substituant 4 à l'arrière ; 1→2→3 horaire = R, antihoraire = S.

**Rappel de cours — réactivité.** Un époxyde s'ouvre par SN2 côté le moins encombré. Un carbanion (acétylure RC≡C⁻, pKa de RC≡CH ≈ 25) est base forte et nucléophile : milieu anhydre, aprotique, sous gaz inerte. Un alcool (pKa 16–19) est un acide plus fort qu'un alcyne terminal : protéger l'OH (éther silylé TES) avant d'employer MeLi si l'on veut déprotoner l'alcyne. Réaction de Mitsunobu : activation de l'alcool par Ph₃P/DEAD, attaque du carboxylate en SN2 (inversion), moteur = formation de Ph₃P=O (analogie Wittig). Catalyse au Pd : addition oxydante, insertion migratoire, élimination réductrice.

### Q24
> [!INDICATION]
> Chiralité : compter les centres stéréogènes et chercher un éventuel élément de symétrie de la macrocycle.

> [!INDICATION]
> Pour R/S : appliquer CIP à C3 et C24 (priorités O > N > C > H, substituant 4 à l'arrière, sens 1→2→3).

#### Solution
La griséoviridine possède plusieurs atomes de carbone asymétriques (au moins C3 et C24) et aucun élément de symétrie dans sa structure macrocyclique : elle est **chirale**.

Configurations de C3 et C24 : méthode CIP (classer les 4 substituants par Z décroissant, priorité 4 à l'arrière, lecture 1→2→3 : horaire = R, antihoraire = S). La lecture des configurations sur la figure 1 exige l'image (non OCRisée dans la source textuelle) : méthode donnée, limite signalée dans la revue.

> [!PIEGE]
> « Chirale » ne se déduit pas de la seule présence de centres stéréogènes s'il existe un élément de symétrie (cas des formes méso) — ici la macrocycle complexe exclut toute symétrie.

### Q25
> [!INDICATION]
> Penser époxydation d'alcène : peracide (réaction de Prilezhaev). Le produit est-il formé sélectivement d'un côté ?

#### Solution
$$\mathrm{CH_3-CH=CH_2 + RCO_3H \rightarrow CH_3-CH(O)CH_2\ (5) + RCO_2H}$$

L'alcène plan est attaqué sur les deux faces : 5 est obtenu **racémique**. (Variante : halohydrine + NaOH.)

### Q26
> [!INDICATION]
> Nature de HC≡C⁻ : base conjuguée d'un acide faible (pKa ≈ 25, table des pKa) → base forte, nucléophile.

> [!INDICATION]
> Pourquoi N₂ : quels composés de l'air détruiraient le carbanion (H₂O, CO₂, O₂) ?

#### Solution
L'acétylure de lithium est un **carbanion : base forte et nucléophile** (pKa de HC≡CH ≈ 25). L'atmosphère de diazote exclut H₂O (protonation), CO₂ (carboxylation) et O₂ (oxydation) : milieu anhydre et inerte requis.

### Q27
> [!INDICATION]
> Hors famille du lithium : penser aux organomagnésiens (Grignard). Préparation : réaction acido-basique entre HC≡CH et un Grignard alkyle (alcane formé, pKa ≈ 50).

#### Solution
Réactif : $\mathrm{HC\equiv C-MgBr}$. Préparation :

$$\mathrm{HC\equiv CH + CH_3CH_2MgBr \xrightarrow{THF} HC\equiv C-MgBr + CH_3CH_3\uparrow}$$

### Q28
> [!INDICATION]
> Quels rôles joue un solvant polaire aprotique (ε élevée) dans une SN2 impliquant un sel de lithium ?

#### Solution
DMSO : solvant **polaire aprotique** (ε ≈ 47) dissolvant le complexe ionique (solvatation de Li⁺) et l'époxyde ; sans H acide il ne protone pas le carbanion ; en SN2 il laisse l'anion « nu » et réactif.

### Q29
> [!INDICATION]
> Addition de l'acétylure sur l'époxyde : SN2, attaque du carbone le moins encombré, ouverture du cycle, puis protonation (NH₄Cl). Vérifier la formule C₅H₈O du produit.

#### Solution
$$\boxed{\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}\ \text{(pent-4-yn-2-ol)}}$$

Mécanisme : $\mathrm{HC\equiv C^-}$ attaque le CH₂ de l'époxyde (SN2, ouverture du cycle, alcoolate) → protonation → 6.

> [!METHODE]
> Ouverture d'époxyde par un nucléophile : SN2, attaque du côté le moins encombré (ici CH₂ et non CH(CH₃)).

### Q30
> [!INDICATION]
> À quoi servent les lavages acides (base organique à éliminer : l'éthylènediamine) et à la saumure ? Comment sécher une phase organique ?

#### Solution
Lavages HCl froid : protonent l'éthylènediamine (ammonium hydrosoluble) et dissolvent les sels de Li. Saumure : relargage des traces d'eau/DMSO. Séchage : **MgSO₄ anhydre** (ou Na₂SO₄), filtration, évaporation. Purification : distillation sous pression réduite (ou chromatographie sur silice).

### Q31
> [!INDICATION]
> Relier chaque signal à un proton de HC≡C–CH₂–CH(OH)–CH₃ en utilisant les tables de δ et de J : intégration, multiplicité (nombre de voisins), déplacement.

> [!INDICATION]
> Le singulet large à ~2 ppm est typique d'un OH échangeable ; le triplet à ~2 ppm d'un H–C≡C couplé au CH₂ (J ≈ 2–3 Hz).

#### Solution
- **Ha** (1,26 ppm, doublet, 3H) = CH₃ (voisin CH) ;
- **Hb** (1,98 ppm, singulet large, 1H) = **OH** échangeable ;
- **Hc** (2,04 ppm, triplet, 1H) = **H–C≡C–** (δ 1,8–3,1 ; J ≈ 2–3 Hz avec CH₂) ;
- **Hd** (2,29–2,39 ppm, multiplet, 2H) = **CH₂** (entre C≡C et CH, δ 1,6–2,5) ;
- **He** (3,96 ppm, multiplet, 1H) = **CH–OH** (δ –CH–OR 3,3–3,7, déplacé par l'alcyne ; couplé à CH₃ et CH₂).

> [!METHODE]
> RMN ¹H : intégration = nombre de H ; multiplicité = n+1 voisins équivalents (règle de couplage) ; δ = environnement chimique (tables données).

### Q32
> [!INDICATION]
> Comparer les quantités introduites (0,17 mol contre 0,100 mol) : quel réactif est en excès, lequel limite ? Rendement = n_produit/n_limitant.

#### Solution
Acétylure en excès (1,7 éq.) ; époxyde limitant. Rendement brut : $\eta = 80/100 = \boxed{80\,\%}$.

### Q33
> [!INDICATION]
> Un réactif racémique donne un produit racémique (mélange 50/50) : quelle sélectivité ? Que faut-il changer (époxyde énantiopur) ?

#### Solution
Non : le racémique de 5 donne un mélange racémique de 4a, sans sélectivité. Il faut l'oxyde de propylène **énantiopur** (R ou S) correspondant à la configuration visée pour 4a (choix selon la figure 3, image non lisible — limite signalée dans la revue).

### Q34
> [!INDICATION]
> Dans l'imidazole, quel atome d'azote a un doublet disponible (type pyridinique) ? pKa de l'acide conjugué ≈ 7.

> [!INDICATION]
> Rôle dans la silylation : base (capte HCl) et catalyseur nucléophile (N-silylimidazole transférant TES).

#### Solution
L'imidazole est basique par son azote **=N–** (doublet dans le plan, non engagé dans l'aromaticité ; pKa conjugué ≈ 7). Dans l'étape 2 : base + catalyseur nucléophile de la silylation par TESCl (intermédiaire N-silylimidazolium transférant le groupe TES à l'alcool).

### Q35
> [!INDICATION]
> Passer de RSH à RSSR : écrire la demi-équation rédox (perte de 2 H⁺ + 2 e⁻) et suivre le degré d'oxydation du soufre.

#### Solution
$$\mathrm{2\,RSH \rightarrow RSSR + 2\,H^+ + 2\,e^-}$$

**Oxydation** des thiols (DO de S : −II → −I), formation d'un **pont disulfure**.

### Q36
> [!INDICATION]
> MeOH + APTS sur un diacide aminé = estérification de Fischer des deux COOH → diester méthylique. Pourquoi 2,2 éq d'APTS (deux NH₂ à protoner + catalyse) ?

> [!INDICATION]
> Mécanisme de Fischer : protonation du carbonyle, attaque de MeOH, intermédiaire tétraédrique, perte d'eau.

#### Solution
7b = **diester méthylique de la cystine** : $\mathrm{(MeO_2C-CH(NH_2)-CH_2-S)_2}$.

APTS : catalyseur acide de Fischer, soluble en organique et peu nucléophile. 2,2 éq = 2 éq pour protoner les deux NH₂ + 0,2 éq catalytique. Mécanisme : protonation de C=O → attaque de MeOH → intermédiaire tétraédrique → −H₂O → ester.

### Q37
> [!INDICATION]
> L'estérification de Fischer est un équilibre : que faire pour déplacer vers l'ester (excès de réactif, élimination d'un produit) ?

> [!INDICATION]
> Autre stratégie : rendre la réaction irréversible en activant l'acide (chlorure d'acyle + MeOH, DCC/DMAP, diazométhane).

#### Solution
1. **Large excès de MeOH** (solvant) + **élimination de l'eau** formée (tamis moléculaire 4 Å ou Dean-Stark) : déplace l'équilibre vers 7b ;
2. **Activation de l'acide** : SOCl₂ puis MeOH (via le chlorure d'acyle), couplage DCC/DMAP, ou CH₂N₂ — réaction totale.

### Q38
> [!INDICATION]
> Boc₂O + amine → carbamate : attaque nucléophile de l'amine sur un carbonyle de Boc₂O ; quel est le groupe partant, et en quoi se fragmente-t-il (CO₂ + tert-butanol) ?

#### Solution
8 = cystine **N,N′-bis-Boc**, diester méthylique : $\mathrm{(MeO_2C-CH(NHBoc)-CH_2-S)_2}$.

Mécanisme : $\mathrm{RNH_2 + Boc_2O \rightarrow RNHBoc + ^tBuOCO_2^- \rightarrow RNHBoc + CO_2\uparrow + ^tBuOH}$.

### Q39
> [!INDICATION]
> PhSO₂Na + Br₂ sur un disulfure : Br₂ coupe S–S en sulfenyl bromures RSBr, que PhSO₂Na transforme en thiosulfonates R–S–SO₂Ph.

> [!INDICATION]
> Quel effet a le groupe –SO₂Ph (très attracteur −I/−M) sur l'atome de soufre, et pourquoi PhSO₂⁻ est-il un bon groupe partant ?

#### Solution
8 → synthon 3 convertit le pont disulfure en deux thiosulfonates $\mathrm{R-S-SO_2Ph}$. Le sulfonyle polarise fortement S (δ+ = électrophile) et $\mathrm{PhSO_2^-}$ est un excellent groupe partant : le soufre de la cystéine est **activé** pour une attaque nucléophile (formation de la liaison S–C à l'étape suivante).

### Q40
> [!INDICATION]
> 4a porte un alcyne terminal (pKa ≈ 25) : MeLi (base forte, acide conjugué CH₄ pKa ≈ 50) le déprotonne. Quel gaz se dégage et quelle est la nature de la réaction ?

#### Solution
Gaz = **méthane** $\mathrm{CH_4}$ ; réaction **acido-basique** :

$$\mathrm{RC\equiv CH + MeLi \rightarrow RC\equiv CLi + CH_4\uparrow}$$

L'acétylure formé attaque ensuite le soufre électrophile du synthon 3 (liaison S–C).

> [!PIEGE]
> Ne pas confondre avec une déprotonation de l'alcool : 4a est protégé (éther silylé), c'est bien l'alcyne terminal qui est déprotoné (voir Q42).

### Q41
> [!INDICATION]
> Une résine –SO₃H sur squelette polymère : quel monomère aromatique polymérisé puis sulfoné ?

> [!INDICATION]
> Rôle : catalyse acide hétérogène de la déprotection de l'éther silylé (TES → OH) dans MeOH. Intérêt d'un catalyseur solide.

#### Solution
Monomère : le **styrène** $\mathrm{C_6H_5-CH=CH_2}$ (polymérisé, réticulé au divinylbenzène, puis sulfoné).

Rôle : catalyseur acide **hétérogène** (H⁺) pour l'hydrolyse de l'éther silylé de 2 en alcool 9 dans le méthanol. Intérêt : séparation par filtration, recyclable, pas de sels à éliminer.

### Q42
> [!INDICATION]
> 9 (C₁₄H₂₃O₅NS) = alcool libre après déprotection ; LiOH saponifie l'ester → carboxylate de lithium 10 (sel ionique). Nommer la transformation 9 → 10.

> [!INDICATION]
> Pourquoi protéger l'OH de 6 avant MeLi (comparer pKa ROH ≈ 16–19 et RC≡CH ≈ 25), et pourquoi déprotéger après couplage (besoin de l'OH pour la lactonisation) ?

#### Solution
9 = alcool (éther silylé hydrolysé), 10 = **carboxylate de lithium** (sel ionique). 9 → 10 = **saponification** (hydrolyse basique de l'ester par LiOH).

6 → 4a (silylation TES) : indispensable car MeLi déprotonerait l'OH (pKa 16–19) avant l'alcyne (pKa 25) ; 2 → 9 (déprotection Amberlyst) : régénère l'alcool libre nécessaire à la macrolactonisation de Mitsunobu (Q44).

### Q43
> [!INDICATION]
> Le DEAD a deux sites électrophiles : la liaison azo N=N (addition 1,4 de Ph₃P) et les deux carbonyles C=O des esters (attaque du carboxylate).

> [!INDICATION]
> Enchaîner les 4 étapes du document 7. Moteur : quelle liaison très forte se forme (analogie Wittig) ? Étape 4 : quelle substitution, quelle stéréosélectivité ?

#### Solution
Mécanisme : (1) addition 1,4 de Ph₃P sur N=N → phosphonium-aza-ylide ; (2) RCO₂H protonne l'azote basique → RCO₂⁻ ; (3) l'alcool attaque P → alcoxyphosphonium + diéthyldicarboxylate hydrazine ; (4) le carboxylate attaque le carbone de l'alcool en SN2, déplaçant Ph₃P=O → lactone.

Moteur : formation de la liaison **P=O** de Ph₃P=O (analogie avec la **réaction de Wittig**). Étape 4 = **SN2** → inversion de configuration au carbone de l'alcool (stéréosélectivité de la réaction de Mitsunobu).

> [!METHODE]
> Réaction de Mitsunobu : retenir « activation de l'alcool par Ph₃P/DEAD + attaque du nucléophile en SN2 (inversion) + moteur Ph₃P=O ».

### Q44
> [!INDICATION]
> 12 = estérification intramoléculaire de l'hydroxy-acide 11 (Mitsunobu à haute dilution) : fermer le cycle entre COOH et OH, avec inversion au carbone alcool.

#### Solution
12 = **macrolactone** : $\mathrm{11\ (-COOH,\ -CH(OH)-) \rightarrow 12\ (macrocycle\ -C(=O)-O-)}$, inversion de configuration au C–OH. (Topologie exacte selon la figure 9, image non lisible — limite signalée dans la revue.)

### Q45
> [!INDICATION]
> Aminocarbonylation : R'–I + CO + amine → amide, avec HI piégé par Et₃N. Nature de la catalyse (complexe de Pd) ?

#### Solution
$$\mathrm{R'-I + CO + H_2N-CH_2-C\equiv CH + Et_3N \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH + Et_3NHI}$$

**Catalyse homogène par un complexe de palladium** (type Heck).

### Q46
> [!INDICATION]
> Précurseur = PdCl₂L₂ (Pd^II) ; catalyseur = PdL₂ (Pd^0) engendré à l'étape 0 : variation de DO ?

> [!INDICATION]
> Nommer les étapes du cycle : i (R'–I sur Pd⁰), ii (CO), iv (retour à PdL₂ avec HI piégé par Et₃N).

#### Solution
Précurseur : $\mathrm{PdCl_2(PPh_3)_2}$ (Pd^II) ; catalyseur : $\mathrm{Pd(PPh_3)_2}$ (Pd⁰). Étape 0 : $\mathrm{Pd^{II} \rightarrow Pd^0}$, **ΔDO = −2**. Étape i : **addition oxydante** de R'–I ; étape ii : **insertion migratoire** de CO (ligand acyle) ; étape iv : **élimination réductrice** de HI (piégé par Et₃N) avec régénération de Pd(0)L₂.

> [!METHODE]
> Cycle catalytique au Pd : retenir la séquence addition oxydante (Pd⁰→Pd^II) → insertion migratoire → élimination réductrice (retour à Pd⁰).

### Q47
> [!INDICATION]
> Le fragment Nord-Est = iodolactone 13 dont l'iode est remplacé par l'amide propargylique (Q45) : –C(=O)–NH–CH₂–C≡CH.

#### Solution
$$\boxed{\mathrm{13\ (R'-I) \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH}}$$

Lactone soufrée portant la fonction amide propargylique à la place de I. (Topologie exacte selon la figure 11, image non lisible — limite signalée dans la revue.)

### Q48
> [!INDICATION]
> Pourquoi les OA de O sont-elles plus basses que celles de C (même couche n = 2, Z_eff plus grand pour O) ?

> [!INDICATION]
> 14 électrons à placer dans les OM de CO ; l'ordre de liaison se compte sur les OM de valence (liantes vs antiliantes).

#### Solution
Z_eff(O) > Z_eff(C) sur n = 2 → OA 2s, 2p de O plus basses que celles de C.

$$\boxed{(\mathrm{1\sigma})^2(\mathrm{2\sigma})^2(\mathrm{3\sigma})^2(\mathrm{4\sigma})^2(\mathrm{1\pi})^4(\mathrm{5\sigma})^2}$$

Électrons liants : 3σ (2) + 1π (4) = 6 ; 2π* vides → ordre de liaison = (6−0)/2 = **3**.

### Q49
> [!INDICATION]
> Lewis avec ordre de liaison 3 et octets respectés : triple liaison + un doublet sur chaque atome (charges formelles −1 sur C, +1 sur O).

> [!INDICATION]
> Quel atome porte la HOMO (doublet donneur vers le métal) ?

#### Solution
$$\boxed{\mathrm{:C\equiv O:}}$$

(charges formelles C −1, O +1). C'est le **carbone** qui se lie au métal (HOMO 5σ = doublet sur C, selon Oz).

### Q50
> [!INDICATION]
> OM frontalières de CO : HOMO = 5σ (σ, sur C), LUMO = 2π* (π dégénérées, vides).

> [!INDICATION]
> Donation : 5σ → OA d vide du Pd (selon Oz). Rétro-donation : OA dπ pleines du Pd → 2π* de CO. Effet synergique.

#### Solution
- **Donation** (ligand → métal) : recouvrement 5σ(CO) – d(z²)(Pd) → liaison σ ;
- **Rétro-donation** (métal → ligand) : d(xz), d(yz) pleines du Pd → 2π*(CO) → liaisons π.

Effet **synergique** : la donation charge le métal, la rétro-donation le décharge, renforce Pd–C et affaiblit C≡O.

> [!METHODE]
> Liaison métal–carbonyle : modèle de Dewar-Chatt-Duncanson = donation σ (HOMO 5σ de CO, sur C) + rétro-donation π (d du métal → 2π* de CO).

#### Compléments de cours — Problème 2 (chimie organique de synthèse, catalyse, OM)

**Époxydation et ouverture des époxydes.** Époxydation de Prilezhaev : alcène + peracide → époxyde (stéréospécifique, syn) ; sur un alcène plan non symétrique, produit racémique (Q25). Ouverture d'un époxyde par un nucléophile : SN2, attaque du carbone le moins encombré, ouverture du cycle avec formation d'un alcoolate, protonation au workup (Q29).

**Carbanions.** Acétylure (pKa RC≡CH ≈ 25) et organomagnésiens (Grignard) sont des bases fortes et des nucléophiles ; ils exigent un milieu anhydre, aprotique et à l'abri de CO₂/O₂ (d'où l'atmosphère de N₂, Q26–Q27). Un alcool (pKa 16–19) est déprotoné avant un alcyne terminal : protéger l'OH (éther silylé TES, Q34) avant d'employer MeLi (Q40–Q42).

**RMN ¹H.** Déplacement chimique δ selon l'environnement (tables fournies : H–C≡C à 1,8–3,1 ppm, –CH–OR à 3,3–3,7 ppm, etc.) ; intégration = nombre de protons ; multiplicité = règle des n+1 voisins (couplage J, tables fournies) ; OH échangeable = singulet large (Q31).

**Protections et activations.** Silylation (TESCl/imidazole : l'imidazole, basique par son azote pyridinique, sert de base et de catalyseur nucléophile, Q34) ; protection Boc (Boc₂O + amine → carbamate + CO₂ + tert-butanol, Q38) ; estérification de Fischer (APTS catalyseur acide, équilibre déplacé par excès de MeOH et élimination de l'eau, Q36–Q37) ; activation du pont disulfure en thiosulfonate R–S–SO₂Ph (groupe partant PhSO₂⁻, soufre rendu électrophile, Q39) ; hydrolyse de l'éther silylé par catalyse acide hétérogène (Amberlyst 15 = polystyrène sulfoné, Q41).

**Réaction de Mitsunobu.** Ph₃P + DEAD activent respectivement l'alcool (alcoxyphosphonium) et l'acide carboxylique ; l'étape de cyclisation est une SN2 (inversion de configuration au carbone de l'alcool) ; le moteur est la formation de la liaison P=O de Ph₃P=O, par analogie avec la réaction de Wittig (Q43–Q44).

**Catalyse au palladium (aminocarbonylation de Heck).** Cycle : réduction du précurseur Pd^II → Pd^0 (étape 0) ; addition oxydante de R'–I (Pd⁰ → Pd^II) ; insertion migratoire de CO (ligand acyle) ; attaque de l'amine sur l'acyle → amide ; élimination réductrice de HI (piégé par Et₃N) et régénération de Pd^0 (Q45–Q46).

**Orbitales moléculaires de CO et liaison métal–CO.** 14 électrons : (1σ)²(2σ)²(3σ)²(4σ)²(1π)⁴(5σ)², ordre de liaison 3 (Q48). Lewis :C≡O: (charges formelles −1 sur C, +1 sur O) ; le métal se lie sur C (Q49). OM frontalières : HOMO 5σ (donation σ du ligand vers le métal) et LUMO 2π* (rétro-donation π du métal vers le ligand) — modèle synergique de Dewar-Chatt-Duncanson (Q50).

## Bilan

**Méthodes à retenir**

- Atome/noyau : configuration par énergie croissante ; N = A − Z. Radioactivité : $N = N_0e^{-kt}$, $T = \ln2/k$ ; dilution d'un traceur radioactif avec correction $2^{-t/T}$ (Q4).
- Cristal : ρ = Z·M/(N_A·a³), maille cc : a = 4R/√3, Z = 2 (Q5). Électrochimie : $\log K = nE^\circ/0{,}06$ V, $E^\circ_{\text{pile}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$, couple de l'eau à pH 14 via K_e (Q6, Q13).
- Thermochimie à P constante : $Q_P = \Delta H$ ; bilan adiabatique $\Delta H_{\text{réac}} + C_P\Delta T = 0$ (Q7). Diagramme binaire à eutectique (Q11). Pile/accumulateur : phases pures → E = E° ; $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,dE^\circ/dT$, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ (Q19) ; capacité Q = n_eF (Q20). OM diatomique hétéronucléaire : règle des 10 eV, (σ)² pour NaH (Q22–Q23).
- Stéréochimie : chiralité (pas d'élément de symétrie), règles CIP (Q24). Époxydes : SN2 côté moins encombré (Q29). RMN ¹H : δ, intégration, multiplicité n+1 (Q31). Protections : TES (silylation, imidazole catalyseur), Boc (Boc₂O, CO₂ + tBuOH) (Q34, Q36, Q38). Activation du soufre : thiosulfonate R–S–SO₂Ph (Q39). Mitsunobu : SN2 + inversion, moteur Ph₃P=O, analogie Wittig (Q43–Q44). Catalyse au Pd : addition oxydante / insertion migratoire / élimination réductrice (Q46). OM de CO : HOMO 5σ (donation sur C), LUMO 2π* (rétro-donation), ordre de liaison 3 (Q48–Q50).

**Pré-requis à revoir** : configurations électroniques et radioactivité ; masse volumique d'un cristal ; oxydoréduction en solution aqueuse et constante d'équilibre ; premier principe à P constante ; diagrammes binaires ; piles et accumulateurs (Nernst, Gibbs-Helmholtz) ; théorie VSEPR et OM des diatomiques ; règles CIP ; mécanismes de la chimie organique (SN2, estérification de Fischer, protection/déprotection, réaction de Mitsunobu) ; catalyse organométallique au palladium ; RMN ¹H.

**Questions classiques transposables** : Q4 (dilution d'un traceur), Q6 (constante d'équilibre d'une réaction redox), Q7 (température maximale d'une réaction exothermique), Q11 (diagramme à eutectique), Q13 (tension d'électrolyse), Q19 (fem et enthalpie d'un accumulateur), Q20 (capacité et masses actives), Q29/Q31 (ouverture d'époxyde et spectre RMN), Q43 (Mitsunobu), Q46 (cycle catalytique), Q50 (liaison métal–CO).

**Limites** : questions appuyées sur des figures non OCRisées (figures 1, 3, 9, 11 principalement : Q24, Q33, Q44, Q47) traitées par la méthode, sans inventer de lecture de figure ; la revue détaille ces limites.


