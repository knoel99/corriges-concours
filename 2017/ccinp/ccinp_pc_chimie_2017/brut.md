# CCINP PC — Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2017 (jeudi 4 mai, 14 h–18 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données en fin de sujet (constantes, températures de fusion, conductivités, enthalpies et capacités thermiques standard, potentiels standard, pKa, déplacements chimiques RMN).

- **Problème 1 — Le sodium (Q1 à Q23)** : configuration électronique et noyau, radioactivité et demi-vie (mesure d'un volume sanguin par dilution de ²⁴Na), cristal cubique centré et masse volumique, réaction avec l'eau (constante d'équilibre, bilan thermique), stockage, électrolyse du NaCl fondu (cellule Downs, diagramme binaire NaCl–CaCl₂, tension minimale), accumulateur soufre–sodium (diagramme E–pH du soufre, fem et enthalpie standard de formation de Na₂S₃) et diagramme d'orbitales moléculaires de NaH.
- **Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine (Q24 à Q50)** : stéréochimie (chiralité, règles de Cahn-Ingold-Prelog), chimie organique de synthèse (époxydation, acétylures, mécanisme d'ouverture d'époxyde, RMN ¹H, lavages et rendement, stéréosélectivité, silylation, groupe Boc, activation du pont disulfure, hydrolyse de l'éther silylé, réaction de Mitsunobu et macrolactonisation) et catalyse au palladium (aminocarbonylation, cycle catalytique, liaison Pd–CO par les orbitales moléculaires).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les structures (figures 1 à 13) et le diagramme E–pH (figure 14) sont des images. Pour les questions qui s'y appuient directement, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Problème 1 — Le sodium

### Q1
#### Solution
Z(Na) = 11. Configuration électronique dans l'état fondamental :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^1 \quad\text{soit}\quad [\mathrm{Ne}]\,3s^1}$$

Un seul électron de valence (3s¹), colonne 1 de la classification : le sodium appartient à la **famille des métaux alcalins**.

Composition du noyau de $^{23}_{11}\mathrm{Na}$ : A = 23, Z = 11, donc **11 protons et N = A − Z = 12 neutrons**.

### Q2
#### Solution
**Demi-vie** t₁/₂ (notée aussi T) : durée au bout de laquelle la moitié des noyaux d'un radionucléide initialement présents se sont désintégrés.

En médecine nucléaire, on utilise le ²⁴Na plutôt que le ²²Na parce que sa demi-vie est **courte (15 h)** : le traceur disparaît rapidement de l'organisme, l'irradiation du patient reste limitée, et la mesure reste possible 6 h après l'injection (il reste environ 76 % du ²⁴Na). Le ²²Na (t₁/₂ = 2,6 ans) constituerait une source radioactive durable dans le sang : dose délivrée beaucoup trop élevée.

### Q3
#### Solution
Transformations nucléaires (émetteur β⁺ pour le ²²Na, émetteur β⁻ pour le ²⁴Na) :

$$\mathrm{^{22}_{11}Na \rightarrow ^{22}_{10}Ne + ^{0}_{+1}e + \nu}$$

$$\mathrm{^{24}_{11}Na \rightarrow ^{24}_{12}Mg + ^{0}_{-1}e + \bar{\nu}}$$

Loi de vitesse (désintégration du premier ordre) :

$$\frac{dN}{dt} = -k\,N$$

par intégration :

$$N(t) = N_0\,e^{-kt}$$

Demi-vie (N(T) = N₀/2) :

$$\boxed{T = \frac{\ln 2}{k}}$$

### Q4
#### Solution
Quantité de ²⁴Na injectée à t = 0 :

$$n_0 = C_0 V_0 = 1{,}0\times10^{-3}\,\mathrm{mol\,L^{-1}} \times 10\times10^{-3}\,\mathrm{L} = 1{,}0\times10^{-5}\,\mathrm{mol}$$

Après t = 6 h, en tenant compte de la décroissance radioactive (T = 15 h, l'élimination biologique étant négligée) :

$$n(6\,\mathrm{h}) = n_0\,2^{-t/T} = 1{,}0\times10^{-5}\times 2^{-6/15} \approx 7{,}6\times10^{-6}\,\mathrm{mol}$$

Concentration mesurée dans le sang à cet instant :

$$C = \frac{1{,}5\times10^{-8}\,\mathrm{mol}}{10\times10^{-3}\,\mathrm{L}} = 1{,}5\times10^{-6}\,\mathrm{mol\,L^{-1}}$$

Le ²⁴Na étant uniformément réparti dans le sang :

$$\boxed{V_{\mathrm{sang}} = \frac{n(6\,\mathrm{h})}{C} = \frac{7{,}6\times10^{-6}}{1{,}5\times10^{-6}} \approx 5{,}1\,\mathrm{L}}$$

Commentaire : pour un homme de 80 kg, la valeur moyenne annoncée (75 mL/kg) donne 6,0 L. La valeur mesurée, ≈ 5 L, est du même ordre de grandeur, légèrement inférieure : la mesure par dilution est cohérente (sans la correction de décroissance radioactive, on trouverait 6,7 L).

### Q5
#### Solution
Structure cubique centrée : le paramètre de maille vaut $a = \dfrac{4R_{\mathrm{Na}}}{\sqrt{3}}$ avec $R_{\mathrm{Na}} = 186$ pm, et la maille contient 2 atomes. D'où la masse volumique :

$$a = \frac{4\times186}{\sqrt{3}}\,\mathrm{pm} \approx 430\,\mathrm{pm} = 4{,}30\times10^{-8}\,\mathrm{cm}$$

$$\rho_{\mathrm{Na}} = \frac{2\,M_{\mathrm{Na}}/N_A}{a^3} = \frac{2\times23/(6{,}02\times10^{23})}{(4{,}30\times10^{-8})^3}\,\mathrm{g\,cm^{-3}}$$

$$\boxed{\rho_{\mathrm{Na}} \approx 0{,}96\,\mathrm{g\,cm^{-3}} < \rho_{\mathrm{eau}} = 1{,}0\,\mathrm{g\,cm^{-3}}}$$

La grandeur caractéristique est la **masse volumique** : le sodium flotte sur l'eau.

### Q6
#### Solution
Réaction du sodium métallique avec l'eau :

$$\mathrm{2\,Na_{(s)} + 2\,H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)} + H_{2(g)}}$$

À 298 K, en milieu standard basique ($[\mathrm{HO^-}] = 1$ mol/L, pH = 14), le potentiel du couple de l'eau se déduit de $E^\circ(\mathrm{H^+/H_2}) = 0$ et de $K_e = 10^{-14}$ :

$$E^\circ(\mathrm{H_2O/H_2}) = E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{F}\ln K_e \approx 0 - 0{,}06\times14 = -0{,}84\,\mathrm{V}$$

La f.é.m. standard de la pile associée (n = 2 électrons échangés) est :

$$E^\circ_{\mathrm{pile}} = E^\circ(\mathrm{H_2O/H_2}) - E^\circ(\mathrm{Na^+/Na}) = -0{,}84 - (-2{,}71) = 1{,}87\,\mathrm{V}$$

D'où la constante d'équilibre :

$$\log K = \frac{n\,E^\circ_{\mathrm{pile}}}{0{,}06} = \frac{2\times1{,}87}{0{,}06} \approx 62$$

$$\boxed{K \approx 10^{62} \gg 1}$$

La constante d'équilibre est énorme : la réaction est **quantitative (totale)**.

### Q7
#### Solution
À pression fixée (1 bar), la grandeur thermodynamique à considérer est l'**enthalpie** (la chaleur échangée à P constante est $Q_P = \Delta H$).

Pour $\mathrm{Na_{(s)} + H_2O_{(l)} \rightarrow Na^+_{(aq)} + HO^-_{(aq)} + \tfrac12\,H_{2(g)}}$, avec les enthalpies standard de formation :

$$\Delta_r H^\circ = (-240) + (-230) + 0 - (-290) = -180\,\mathrm{kJ\,mol^{-1}}$$

Quantité de sodium introduite : $n = \dfrac{0{,}230\,\mathrm{g}}{23\,\mathrm{g\,mol^{-1}}} = 1{,}0\times10^{-2}\,\mathrm{mol}$, d'où :

$$\Delta H = n\,\Delta_r H^\circ = 1{,}0\times10^{-2}\times(-180\times10^{3}) = \boxed{-1{,}8\,\mathrm{kJ}}$$

La réaction est fortement **exothermique**.

Température maximale : bilan thermique à P constante pour un système adiabatique (hypothèses : système isolé thermiquement, réaction totale, capacités thermiques constantes, pas de vaporisation de l'eau). La chaleur dégagée échauffe le milieu final (eau restante, ions, H₂) :

$$C_P^{\mathrm{milieu}} \approx \underbrace{(100/18 - 0{,}01)\times80}_{\text{eau restante}} + \underbrace{0{,}01\times50}_{\mathrm{Na^+}} + \underbrace{0{,}01\times(-150)}_{\mathrm{HO^-}} + \underbrace{0{,}005\times30}_{\mathrm{H_2}} \approx 443\,\mathrm{J\,K^{-1}}$$

$$\Delta T = \frac{|\Delta H|}{C_P^{\mathrm{milieu}}} = \frac{1800}{443} \approx 4{,}1\,\mathrm{K}$$

$$\boxed{T_{\max} \approx 298 + 4{,}1 \approx 302\,\mathrm{K}\quad(\approx 29\,^\circ\mathrm{C})}$$

Commentaire : l'élévation de température reste modeste (≈ 4 K) ; le danger signalé dans le document vient surtout du **dégagement de dihydrogène**, que la chaleur libérée peut enflammer au contact de l'air (explosion).

### Q8
#### Solution
L'oxyde de sodium est $\boxed{\mathrm{Na_2O}}$ (Na au degré d'oxydation +I). Formation à partir du métal :

$$\mathrm{4\,Na_{(s)} + O_{2(g)} \rightarrow 2\,Na_2O_{(s)}}$$

Dissolution dans l'eau :

$$\mathrm{Na_2O_{(s)} + H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)}}$$

La solution obtenue contient des ions hydroxyde HO⁻ : elle est fortement basique (pH > 10). La phénolphtaléine, incolore en milieu acide et rose en milieu basique (zone de virage pH 8,2–10,0), vire au **rose fuchsia**.

### Q9
#### Solution
Conserver le sodium métallique au laboratoire **sous une couche d'huile de paraffine** (huile minérale, hydrocarbure liquide) ou d'un autre solvant inerte anhydre, à l'abri de l'air et de l'humidité, éventuellement sous atmosphère inerte (argon) : il ne doit ni s'oxyder à l'air ni réagir avec l'eau.

### Q10
#### Solution
- **NaCl solide pur** : impossible. Un conducteur ionique à l'état solide a une conductivité très faible ($\sigma \approx 10^{-16}$ à $10^{-2}$ S/cm) : les ions sont immobilisés dans le réseau cristallin, aucun courant ne circule.
- **NaCl en solution aqueuse** : impossible pour obtenir Na. À la cathode, l'eau est réduite bien avant Na⁺ : $E(\mathrm{H_2O/H_2}) \approx -0{,}83$ V (pH 14) $\gg E^\circ(\mathrm{Na^+/Na}) = -2{,}71$ V ; on recueillerait du dihydrogène (et le sodium éventuellement formé réagirait violemment avec l'eau).
- **NaCl liquide (fondu)** : c'est la seule voie. À l'état liquide, $\sigma \approx 10^{-1}$ à $10^{3}$ S/cm : la conduction ionique est assurée. Il faut dépasser 800 °C (fusion de NaCl), d'où l'ajout de CaCl₂ (et BaCl₂) qui abaisse la température de travail vers 600 °C.

### Q11
#### Solution
Construction simplifiée du diagramme binaire NaCl–CaCl₂ (solides non miscibles, sans composé défini ni solution solide), en température en fonction de $x_{\mathrm{NaCl}}$ : liquidus partant de 800 °C (NaCl pur) et de 772 °C (CaCl₂ pur), se rejoignant à l'**eutectique** E ($x_{\mathrm{NaCl}} = 0{,}48$ ; $T_E = 500$ °C) ; solidus horizontal à 500 °C.

Nature des phases par domaine :

- au-dessus du liquidus : **une seule phase liquide L** (sel fondu homogène) ;
- entre liquidus et 500 °C, pour $x_{\mathrm{NaCl}} > 0{,}48$ : **L + NaCl(s)** ; pour $x_{\mathrm{NaCl}} < 0{,}48$ : **L + CaCl₂(s)** ;
- en dessous de 500 °C : **NaCl(s) + CaCl₂(s)** (deux solides non miscibles).

**Point représentatif** : $x_{\mathrm{NaCl}} = 0{,}48$, $T = 600$ °C — point situé au-dessus du liquidus (500 °C) : le système y est **entièrement liquide** (une seule phase L). Ainsi, vers 600 °C, le mélange eutectique est un sel fondu homogène, bien en dessous des 800 °C nécessaires pour NaCl pur : c'est tout l'intérêt d'ajouter CaCl₂.

### Q12
#### Solution
Le gaz verdâtre formé à l'anode est le **dichlore** $\boxed{\mathrm{Cl_{2(g)}}}$ (couleur verdâtre caractéristique).

Cathode (réduction) :

$$\mathrm{Na^+ + e^- \rightarrow Na_{(l)}}$$

Anode (oxydation) :

$$\mathrm{2\,Cl^- \rightarrow Cl_{2(g)} + 2\,e^-}$$

Bilan de l'électrolyse :

$$\mathrm{2\,NaCl_{(l)} \rightarrow 2\,Na_{(l)} + Cl_{2(g)}}$$

### Q13
#### Solution
Pour déposer Na à la cathode et dégager Cl₂ à l'anode, la tension minimale théorique (à 298 K, pH = 0) est :

$$U_{\min} = E^\circ(\mathrm{Cl_2/Cl^-}) - E^\circ(\mathrm{Na^+/Na}) = 1{,}36 - (-2{,}71) = \boxed{4{,}07\,\mathrm{V}}$$

Comparaison : la cellule Downs fonctionne sous **7 V**, valeur supérieure à 4,07 V — l'écart sert à vaincre la chute ohmique dans le bain fondu et les surtensions aux électrodes (et l'effet Joule entretient la fusion du sel). Mais en solution aqueuse, même 4,07 V ne produiraient pas de sodium métallique : l'eau se réduit à ≈ −0,83 V, bien avant Na⁺ (−2,71 V) ; on n'obtiendrait que H₂ à la cathode. D'où l'électrolyse du sel **fondu**.

### Q14
#### Solution
Le bain contient CaCl₂ (et BaCl₂) : les potentiels $E^\circ(\mathrm{Ca^{2+}/Ca}) = -2{,}87$ V et $E^\circ(\mathrm{Ba^{2+}/Ba}) = -2{,}91$ V sont très voisins de $E^\circ(\mathrm{Na^+/Na}) = -2{,}71$ V. Une **co-réduction partielle** de Ca²⁺ (et Ba²⁺) a donc lieu à la cathode : les impuretés (0,5 à 1 %) du sodium liquide sont essentiellement du **calcium métallique** (accessoirement du baryum), éliminées ensuite facilement.

### Q15
#### Solution
Attribution des domaines du diagramme E–pH du soufre (espèces : S(s), HSO₄⁻, SO₄²⁻, H₂S, HS⁻, S²⁻ ; frontières verticales à pH ≈ 7,0 pour H₂S/HS⁻ et 12,9 pour HS⁻/S²⁻) :

- **A** (haut, acide) : $\mathrm{HSO_4^-_{(aq)}}$
- **F** (haut, basique) : $\mathrm{SO_4^{2-}_{(aq)}}$
- **B** (milieu, acide) : $\mathrm{S_{(s)}}$
- **C** (bas, acide) : $\mathrm{H_2S_{(aq)}}$
- **D** (bas, neutre) : $\mathrm{HS^-_{(aq)}}$
- **E** (bas, basique) : $\mathrm{S^{2-}_{(aq)}}$

Justification : à pH fixé (par exemple acide), oxyder H₂S signifie augmenter E ; on passe alors du domaine C au domaine B, c'est-à-dire que $\mathrm{H_2S \rightarrow S + 2H^+ + 2e^-}$ est favorisée dès que E dépasse la frontière S/H₂S (vers +0,1 V d'après le diagramme). Or le dioxygène de l'air a $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V, très supérieur : le H₂S d'origine volcanique ou bactérienne s'oxyde spontanément en **soufre solide**.

### Q16
#### Solution
En milieu alcalin, le soufre se **disproportionne** (demi-réactions : réduction $S + 2e^- \rightarrow S^{2-}$ ; oxydation $S + 8HO^- \rightarrow SO_4^{2-} + 4H_2O + 6e^-$) :

$$\boxed{\mathrm{4\,S_{(s)} + 8\,HO^-_{(aq)} \rightarrow 3\,S^{2-}_{(aq)} + SO_4^{2-}_{(aq)} + 4\,H_2O_{(l)}}}$$

Le soufre passe du degré 0 à −II (S²⁻) et +VI (SO₄²⁻) : transformation nommée **disproportionation**.

### Q17
#### Solution
L'anion acyclique $\mathrm{S_3^{2-}}$ compte 3×6 + 2 = 20 électrons de valence. Schéma de Lewis : chaîne $\mathrm{^-S-S-S^-}$ — atomes terminaux : 3 doublets non liants + 1 liaison (charge formelle −1) ; atome central : 2 doublets non liants + 2 liaisons (charge formelle 0).

Autour de l'atome central : 2 doublets liants + 2 doublets non liants (notation VSEPR AX₂E₂, géométrie tétraédrique des électrons) → géométrie **coudée (angulaire)**, analogue à H₂O, angle voisin de 109°.

### Q18
#### Solution
En mode décharge, le sodium est oxydé (compartiment 2) et le soufre est réduit en anions trisulfure (compartiment 1) :

$$\boxed{\mathrm{2\,Na_{(l)} + 3\,S_{(l)} \rightarrow Na_2S_3_{(s)}}}$$

Schéma des porteurs de charge : dans le **circuit extérieur**, les électrons circulent de la borne − (compartiment sodium, anode) vers la borne + (compartiment soufre, cathode) ; à travers la **paroi d'alumine**, les cations Na⁺ migrent du compartiment (2) vers le compartiment (1).

### Q19
#### Solution
Les réactifs et le produit sont des corps purs condensés (Na(l), S(l), Na₂S₃(s)) : leurs activités valent 1. La formule de Nernst donne alors $E = E^\circ - \dfrac{RT}{nF}\ln 1 = E^\circ$ : **la fem mesurée (1,79 V à 350 °C) est la fem standard**, avec n = 2 électrons.

$$
\Delta_r G^\circ = -nFE^\circ = -2\times9{,}65\times10^{4}\times1{,}79 \approx -3{,}45\times10^{5}\,\mathrm{J\,mol^{-1}}
$$

Les réactifs étant des éléments dans leur état standard, $\Delta_f G^\circ(\mathrm{Na_2S_3}) = \Delta_r G^\circ$.

La variation de la fem avec la température, $\dfrac{dE^\circ}{dT} = -0{,}90\,\mathrm{mV\,K^{-1}}$, donne (relation de Gibbs-Helmholtz) :

$$
\Delta_r S^\circ = nF\frac{dE^\circ}{dT} = 2\times9{,}65\times10^{4}\times(-0{,}90\times10^{-3}) \approx -174\,\mathrm{J\,K^{-1}\,mol^{-1}}
$$

À T = 350 °C = 623 K, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ :

$$
\Delta_f H^\circ(\mathrm{Na_2S_3}, 623\,\mathrm{K}) = -3{,}45\times10^{5} + 623\times(-174) \approx \boxed{-4{,}5\times10^{5}\,\mathrm{J\,mol^{-1}}\ (\approx -454\,\mathrm{kJ\,mol^{-1}})}
$$

### Q20
#### Solution
Capacité du prototype : $Q = 240\,\mathrm{A\,h} = 240\times3600 = 8{,}64\times10^{5}\,\mathrm{C}$, soit une quantité d'électrons :

$$
n_e = \frac{Q}{F} = \frac{8{,}64\times10^{5}}{9{,}65\times10^{4}} \approx 8{,}95\,\mathrm{mol}
$$

Bilan $\mathrm{2Na + 3S \rightarrow Na_2S_3}$ (n = 2) : $n_{\mathrm{Na}} = n_e$ et $n_{\mathrm{S}} = \dfrac{3}{2}n_e$, d'où :

$$
m_{\mathrm{Na}} = 8{,}95\times23 \approx \boxed{206\,\mathrm{g}\ (\approx 0{,}21\,\mathrm{kg})}
$$

$$
m_{\mathrm{S}} = \frac{3}{2}\times8{,}95\times32 \approx \boxed{430\,\mathrm{g}\ (\approx 0{,}43\,\mathrm{kg})}
$$

Commentaire : la masse de matières actives (≈ 0,64 kg) est inférieure à la masse totale du prototype (1,75 kg) — le reste correspond au boîtier, à la paroi d'alumine et aux collecteurs, ce qui est cohérent. (La densité d'énergie vaut environ 240 × 1,65 / 1,75 ≈ 226 Wh/kg, ce qui est élevé.)

### Q21
#### Solution
Schéma de Lewis de NaH : $\mathrm{Na^+\;[H:]^-}$ (couple ionique). L'hydrogène étant plus électronégatif que le sodium (χ(H) ≈ 2,2 > χ(Na) ≈ 0,9), la liaison est polarisée :

$$\mathrm{Na^{\delta+} - H^{\delta-}}$$

Réactif transformant NaH en dihydrogène : l'**eau** (ou un alcool, ou un acide au sens large) :

$$\mathrm{NaH + H_2O \rightarrow NaOH + H_2\uparrow}$$

Exemple de transformation organique avec NaH comme base forte : déprotonation d'un alcool en alcoolate (première étape d'une synthèse de Williamson) :

$$\mathrm{ROH + NaH \rightarrow RO^-Na^+ + H_2\uparrow}$$

### Q22
#### Solution
Écarts énergétiques entre OA : H(1s) à −13,6 eV et Na(3s) à −5,2 eV : Δ = 8,4 eV < 10 eV → **interaction possible** ; H(1s) et Na(3p) à −3,1 eV : Δ = 10,5 eV > 10 eV → interaction **négligée** (ainsi que toute interaction avec les OA profondes du cœur de Na).

Interactions retenues : H(1s) + Na(3s) donnent une OM **σ liante** et une OM **σ\*** (antiliaison) ; les trois OA 3p du sodium restent **non liantes** (vides).

Diagramme d'énergie (du bas vers le haut) : σ (liante, surtout caractère H 1s) < Na 3s (−5,2 eV) < Na 3p non liantes (−3,1 eV) < σ* (antiliaison, surtout caractère Na 3s).

### Q23
#### Solution
NaH possède 2 électrons de valence (H 1s¹ + Na 3s¹) : configuration électronique $(\sigma)^2$. Ordre de liaison = (2 − 0)/2 = 1.

Oui, le diagramme rend compte de la polarité et du caractère ionique : l'OM liante σ est plus proche en énergie de H(1s) (−13,6 eV) que de Na(3s), donc la paire électronique est principalement localisée sur l'hydrogène → liaison polarisée $\mathrm{Na^{\delta+}-H^{\delta-}}$, limite ionique $\mathrm{Na^+H^-}$.

## Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine

### Q24
#### Solution
La griséoviridine possède plusieurs atomes de carbone asymétriques (au moins C3 et C24) et sa structure macrocyclique ne présente **aucun élément de symétrie** (ni plan ni centre) : la molécule est **chirale**.

Configurations absolues de C3 et C24 : appliquer les règles de **Cahn-Ingold-Prelog** — classer les quatre substituants de chaque centre stéréogène par numéro atomique décroissant (O > N > C > H, puis comparer les atomes au rang suivant en cas d'égalité), orienter le substituant de priorité 4 à l'arrière, puis lire le parcours 1 → 2 → 3 : sens horaire = **R**, antihoraire = **S**. La lecture proprement dite des configurations sur la représentation de la figure 1 exige la figure, image non lisible dans l'extraction textuelle : la méthode est donnée ici et la limite est signalée dans la revue.

### Q25
#### Solution
Voie classique : **époxydation de Prilezhaev** du propène par un peracide (par exemple le MCPBA) :

$$\mathrm{CH_3-CH=CH_2 + RCO_3H \rightarrow CH_3-CH(O)CH_2\ (5) + RCO_2H}$$

L'alcène étant plan, l'attaque du peracide a lieu sur les deux faces avec la même probabilité : le produit 5 est obtenu **sous forme racémique**. (Autre voie possible : halohydrine du propène — propène + Cl₂/H₂O — puis cyclisation par NaOH, SN2 intramoléculaire.)

### Q26
#### Solution
L'acétylure de lithium $\mathrm{HC\equiv C^-Li^+}$ est un **carbanion** : c'est une **base forte** (l'acétylène a pKa ≈ 25, donc sa base conjuguée est très forte) et un bon **nucléophile**.

L'opération sous atmosphère de diazote sert à exclure l'air : la vapeur d'eau protonerait l'acétylure (retour à HC≡CH), le CO₂ le carboxylerait, et le dioxygène oxyderait le carbanion et le complexe. Le milieu doit donc être anhydre, décarbonaté et à l'abri de O₂.

### Q27
#### Solution
Réactif analogue, hors famille du lithium : le **bromure d'éthynylmagnésium** $\mathrm{HC\equiv C-MgBr}$ (réactif de Grignard), carbanion de réactivité et de structure analogues (basique et nucléophile).

Préparation à partir d'acétylène : réaction acido-basique avec un Grignard alkyle, par exemple :

$$\mathrm{HC\equiv CH + CH_3CH_2MgBr \xrightarrow[THF]{} HC\equiv C-MgBr + CH_3CH_3\uparrow}$$

(l'éthane formé, acide très faible avec pKa ≈ 50, est le produit de la réaction acido-basique.)

### Q28
#### Solution
Le DMSO, $\mathrm{(CH_3)_2SO}$, est un **solvant polaire aprotique** (constante diélectrique ε ≈ 47, température d'ébullition ≈ 189 °C) : il dissout à la fois le complexe ionique acétylure de lithium–éthylènediamine (solvatation des cations Li⁺) et l'oxyde de propylène (substrat organique). Étant aprotique, il ne possède pas d'hydrogène acide et ne protone pas le carbanion basique. Enfin, dans une SN2, il solvate fortement le cation Li⁺ et laisse l'anion « nu », donc très réactif.

### Q29
#### Solution
Le composé 6, de formule C₅H₈O, est le **pent-4-yn-2-ol** :

$$\boxed{\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}}$$

Mécanisme simplifié : attaque nucléophile de type SN2 de l'acétylure $\mathrm{HC\equiv C^-}$ sur le carbone le moins encombré (CH₂) de l'époxyde, avec ouverture du cycle par rupture de la liaison C–O (formation d'un alcoolate) :

$$\mathrm{HC\equiv C^- + CH_3-CH(O)CH_2\ (\text{époxyde}) \rightarrow HC\equiv C-CH_2-CH(O^-)-CH_3}$$

puis protonation de l'alcoolate lors du traitement par NH₄Cl :

$$\mathrm{HC\equiv C-CH_2-CH(O^-)-CH_3 + H^+ \rightarrow HC\equiv C-CH_2-CH(OH)-CH_3\ (6)}$$

### Q30
#### Solution
Les lavages à l'acide chlorhydrique froid protonent l'éthylènediamine (base) en ammonium hydrosoluble et dissolvent les sels de lithium : ils éliminent de la phase organique les composés azotés basiques et les sels minéraux. Le lavage à la saumure (NaCl saturé) diminue la solubilité des traces d'eau (et de DMSO) dans la phase organique (relargage).

Séchage de la phase organique : agitation avec un desséchant solide anhydre, typiquement **MgSO₄ anhydre** (ou Na₂SO₄), puis filtration et évaporation des solvants. Purification du composé 6 (obtenu sous forme d'huile) : **distillation sous pression réduite** (ou chromatographie sur gel de silice).

### Q31
#### Solution
Structure de 6 : $\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}$. Attribution :

- **Ha** (1,26 ppm, doublet, 3H) = groupe **CH₃**, couplé au seul proton voisin CH → doublet ;
- **Hb** (1,98 ppm, singulet large, 1H) = proton **OH** échangeable, d'où l'élargissement du signal ;
- **Hc** (2,04 ppm, triplet, 1H) = proton acétylénique **H–C≡C–** (table : δ 1,8–3,1 ppm), couplé au CH₂ voisin (J ≈ 1–3 Hz) → triplet ;
- **Hd** (2,29–2,39 ppm, multiplet, 2H) = groupe **CH₂** entre C≡C et CH(OH) (table : –CH–C≡C– à 1,6–2,5 ppm), couplé à Hc et à He → multiplet ;
- **He** (3,96 ppm, multiplet, 1H) = proton **CH–OH** (table : –CH–OR à 3,3–3,7 ppm, ici un peu déplacé par le voisin alcyne), couplé à CH₃ (3H) et CH₂ (2H) → multiplet.

### Q32
#### Solution
n(acétylure de lithium) = 0,17 mol pour n(oxyde de propylène) = 0,100 mol : l'acétylure est introduit en **excès** (1,7 équivalent), l'époxyde étant le réactif limitant ; l'excès assure la conversion complète de 5 en 6.

Rendement brut de l'étape 5 → 6 :

$$\eta = \frac{n_6}{n_5} = \frac{80\times10^{-3}}{100\times10^{-3}} = \boxed{80\,\%}$$

### Q33
#### Solution
Non. Un mélange racémique d'oxyde de propylène 5 conduirait, à l'issue des deux étapes, à un **mélange racémique** de 4a (les deux énantiomères de 5 donnent les deux énantiomères de 4a en proportions égales) : aucune sélectivité n'est obtenue. Pour former sélectivement un stéréoisomère de 4a, il faut engager l'**oxyde de propylène énantiopur** (R ou S) correspondant à la configuration visée pour 4a (le choix de l'énantiomère découle de la représentation de la figure 3, image non lisible dans l'extraction — méthode donnée, limite signalée dans la revue).

### Q34
#### Solution
L'imidazole est basique grâce à son atome d'azote de type **pyridinique** (azote =N– du cycle) : son doublet non liant, situé dans le plan de la molécule, n'intervient pas dans l'aromaticité et reste disponible pour capter un proton (pKa de l'acide conjugué imidazolium ≈ 7, à comparer aux 9–10 d'une amine du table).

Rôle dans l'étape 2 : **base** (elle capte le HCl libéré) et **catalyseur nucléophile** de la silylation : l'imidazole attaque TESCl pour former un intermédiaire N-silylimidazolium, qui transfère le groupe triéthylsilyle (TES) à l'alcool, puis est régénéré.

### Q35
#### Solution
Deux cystéines s'oxydent en cystine avec formation d'un **pont disulfure** :

$$\mathrm{2\,RSH \rightarrow RSSR + 2\,H^+ + 2\,e^-}$$

C'est une **oxydation** des fonctions thiol : le degré d'oxydation du soufre passe de −II (dans RSH) à −I (dans RSSR).

### Q36
#### Solution
Le composé 7b est le **diester méthylique de la cystine** :

$$\boxed{\mathrm{(MeO_2C-CH(NH_2)-CH_2-S)_2}}$$

Rôle de l'APTS (acide para-toluènesulfonique) : **catalyseur acide** de l'estérification de Fischer. Son intérêt : acide organique soluble dans le milieu organique, doux et peu nucléophile (moins de réactions parasites qu'un acide minéral fort). Les **2,2 équivalents** introduits servent à protoner les deux fonctions amine basiques (2 équivalents consommés en ammonium) tout en conservant un rôle catalytique pour l'estérification.

Mécanisme (par groupe COOH) : protonation du carbonyle → attaque nucléophile de MeOH → intermédiaire tétraédrique → perte d'une molécule d'eau → déprotonation → ester méthylique.

### Q37
#### Solution
L'estérification de Fischer étant un **équilibre**, deux protocoles permettent de déplacer la réaction vers 7b :

1. **large excès de méthanol** (jouant aussi le rôle de solvant) **et élimination de l'eau formée** (tamis moléculaire 4 Å, ou montage de Dean-Stark avec un co-solvant) : retirer l'eau déplace l'équilibre vers l'ester ;
2. **activer l'acide carboxylique** pour rendre la réaction totale et irréversible : par exemple formation du chlorure d'acyle (SOCl₂) puis méthanolyse, couplage au DCC/DMAP, ou estérification par le diazométhane CH₂N₂.

### Q38
#### Solution
Le composé 8 est la cystine dont les **deux amines sont protégées par un groupe Boc** (diester méthylique N,N′-bis-Boc) :

$$\boxed{\mathrm{(MeO_2C-CH(NHBoc)-CH_2-S)_2}}$$

Mécanisme (par amine, écriture simplifiée) : l'amine attaque l'un des carbonyles de Boc₂O (addition nucléophile) → intermédiaire tétraédrique → départ de l'ion tert-butylcarbonate $\mathrm{^tBuOCO_2^-}$, qui se fragmente en **CO₂ + tert-butanol** (2-méthylpropan-2-ol, après protonation du tert-butoxyde) → carbamate :

$$\mathrm{RNH_2 + Boc_2O \rightarrow RNHBoc + CO_2\uparrow + ^tBuOH}$$

### Q39
#### Solution
Le traitement de 8 par Br₂ (puis PhSO₂Na) dans CH₂Cl₂ convertit le pont disulfure en deux **thiosulfonates** $\mathrm{R-S-SO_2Ph}$ (via les sulfenyl bromures RSBr formés par Br₂). Le groupe sulfonyle –SO₂Ph est très attracteur d'électrons (−I, −M) : il polarise fortement l'atome de soufre, qui devient **électrophile (δ+)**, et l'ion $\mathrm{PhSO_2^-}$ est un excellent groupe partant. Le soufre de la cystéine est donc **activé** vis-à-vis d'une attaque nucléophile (formation de la liaison S–C à l'étape suivante).

### Q40
#### Solution
Le gaz dégagé est le **méthane** $\boxed{\mathrm{CH_4}}$. La transformation mise en jeu est une réaction **acido-basique** : MeLi (base très forte ; son acide conjugué CH₄ a pKa ≈ 50) déprotonne le proton acétylénique terminal de 4a (RC≡CH, pKa ≈ 25) :

$$\mathrm{RC\equiv CH + MeLi \rightarrow RC\equiv CLi + CH_4\uparrow}$$

L'acétylure de lithium formé attaque ensuite le soufre électrophile du synthon 3 (formation de la liaison S–C du synthon 2).

### Q41
#### Solution
Le monomère conduisant à l'Amberlyst 15 est le **styrène** (éthénylbenzène) :

$$\mathrm{C_6H_5-CH=CH_2}$$

Polymérisé (réticulé par du divinylbenzène), puis sulfoné sur les noyaux aromatiques, il porte les motifs –SO₃H de la résine.

Rôle dans l'étape 2 → 9 : **catalyseur acide hétérogène** (résine échangeuse d'ions H⁺) qui hydrolyse l'éther silylé (groupe TES) en alcool 9 dans le méthanol. Intérêt : catalyseur solide, séparé par simple filtration, recyclable, sans neutralisation aqueuse ni sels à éliminer.

### Q42
#### Solution
- **9** est l'alcool obtenu par hydrolyse de l'éther silylé du synthon 2 (formule brute C₁₄H₂₃O₅NS : alcool libre, ester et carbamate présents).
- **10** est le **carboxylate de lithium** correspondant (solide ionique), obtenu par action de la lithine LiOH.
- La transformation 9 → 10 est une **saponification** (hydrolyse basique de la fonction ester).

Les étapes 6 → 4a (silylation de l'OH) et 2 → 9 (déprotection) sont nécessaires : l'alcool libre de 6 réagirait avec MeLi (pKa de ROH ≈ 16–19, inférieur au pKa ≈ 25 de l'alcyne terminal) — MeLi déprotonerait l'OH et non l'alcyne. La protection par le groupe TES permet de déprotoner sélectivement l'alcyne terminal et de former la liaison S–C ; on déprotège ensuite pour régénérer l'alcool libre, indispensable à la macrolactonisation de Mitsunobu (Q44).

### Q43
#### Solution
Le DEAD possède **deux types de sites électrophiles** : les deux atomes d'azote de la liaison azo N=N (activés par les deux groupes ester électro-attracteurs), site d'une addition 1,4 de type Michael ; et les deux **carbones des carbonyles C=O** des esters, sites d'attaque nucléophile par le carboxylate.

Mécanisme des quatre étapes : (1) addition 1,4 de Ph₃P sur N=N → phosphonium-aza-ylide ; (2) équilibre acido-basique : RCO₂H protonne l'azote basique → RCO₂⁻ ; (3) l'alcool attaque le phosphore → alcoxyphosphonium, avec libération de la diéthyldicarboxylate hydrazine ; (4) macrolactonisation : le carboxylate attaque le carbone de l'alcool (SN2) en déplaçant Ph₃P=O → ester (lactone).

**Moteur** de la réaction : formation de la liaison P=O très forte de l'oxyde de triphénylphosphine Ph₃P=O — par analogie avec la **réaction de Wittig**. L'étape 4 est une **substitution nucléophile d'ordre 2 (SN2)** : elle est stéréospécifique, avec **inversion de configuration** au carbone portant l'alcool.

### Q44
#### Solution
12 est la **macrolactone** obtenue par estérification intramoléculaire de l'hydroxy-acide 11 (réaction de Mitsunobu à haute dilution) : la fonction acide carboxylique et la fonction alcool de 11 se condensent en un ester cyclique qui referme le macrocycle, avec inversion de configuration au carbone portant OH :

$$\mathrm{11\ (-COOH,\ -CH(OH)-) \rightarrow 12\ (macrocycle\ -C(=O)-O-)}$$

(La topologie exacte de 11 et de 12 dépend de la figure 9, image non lisible dans l'extraction — limite signalée dans la revue.)

### Q45
#### Solution
Équation de l'aminocarbonylation (l'acide HI formé est piégé par la triéthylamine) :

$$\mathrm{R'-I + CO + H_2N-CH_2-C\equiv CH + Et_3N \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH + Et_3NHI}$$

Nature de la catalyse : **catalyse homogène par un complexe de palladium** (catalyse organométallique de type Heck).

### Q46
#### Solution
- **Précurseur** : $\mathrm{PdCl_2L_2 = PdCl_2(PPh_3)_2}$ (palladium au degré +II) ; **catalyseur** : $\mathrm{PdL_2 = Pd(PPh_3)_2}$, Pd(0) engendré in situ.
- Étape 0 : réduction du précurseur $\mathrm{Pd^{II} \rightarrow Pd^0}$, soit **ΔDO = −2**.
- Étape i : **addition oxydante** de R'–I sur Pd(0) (Pd⁰ → Pd^II) ;
- étape ii : **insertion migratoire** de CO dans la liaison Pd–C (coordination de CO puis formation du ligand acyle ; degré d'oxydation inchangé) ;
- étape iv : **élimination réductrice** de HI (piégé par Et₃N sous forme de Et₃NHI), avec régénération du catalyseur Pd(0)L₂.

### Q47
#### Solution
Le fragment Nord-Est est l'iodolactone 13 dans laquelle l'iode est remplacé par le groupe **amide propargylique** :

$$\boxed{\mathrm{13\ (R'-I) \xrightarrow{CO,\ H_2NCH_2C\equiv CH} R'-C(=O)-NH-CH_2-C\equiv CH}}$$

Représentation topologique : la lactone soufrée portant la fonction $\mathrm{-C(=O)-NH-CH_2-C\equiv CH}$ à la place de l'atome d'iode. (Topologie exacte selon la figure 11, image non lisible — limite signalée dans la revue.)

### Q48
#### Solution
L'oxygène (Z = 8) exerce sur ses électrons de valence (couche n = 2) une charge nucléaire effective supérieure à celle du carbone (Z = 6) : ses OA 2s et 2p sont plus fortement liées, donc **plus basses en énergie** que celles du carbone.

CO possède 14 électrons ; configuration électronique dans l'état fondamental :

$$\boxed{(\mathrm{1\sigma})^2(\mathrm{2\sigma})^2(\mathrm{3\sigma})^2(\mathrm{4\sigma})^2(\mathrm{1\pi})^4(\mathrm{5\sigma})^2}$$

(1σ, 2σ : orbitales de cœur ; 5σ = HOMO, doublet localisé sur C ; 2π* vides.) Les électrons liants sont ceux de 3σ et 1π (2 + 4 = 6), les OM 4σ et 5σ étant essentiellement non liantes :

$$\text{Ordre de liaison} = \frac{6-0}{2} = \boxed{3}$$

### Q49
#### Solution
Schéma de Lewis cohérent avec un ordre de liaison 3 (octets respectés) :

$$\boxed{\mathrm{:C\equiv O:}}$$

avec un doublet non liant sur chaque atome (charges formelles : −1 sur C, +1 sur O).

C'est l'atome de **carbone** qui se lie au métal : la HOMO (5σ) est le doublet non liant localisé sur C, dirigé suivant l'axe Oz vers le palladium.

### Q50
#### Solution
OM frontalières de CO : **HOMO = 5σ** (symétrie σ, doublet localisé sur C) et **LUMO = 2π\***, double ment dégénérées (symétrie π, vides).

- **Donation** (ligand → métal) : recouvrement de l'OM 5σ de CO (HOMO) avec une OA d vide du palladium selon Oz → liaison σ de donation ;
- **Rétro-donation** (métal → ligand) : recouvrement des OA dπ pleines du palladium (d_xz, d_yz) avec les OM 2π* vides de CO → liaisons π de rétro-donation.

Ces deux effets sont **synergiques** : la donation charge le métal, la rétro-donation le décharge tout en renforçant la liaison Pd–C et en affaiblissant la liaison C≡O.

## Bilan

- **Problème 1 (sodium)** : configuration électronique et noyau (Z, N = A − Z) ; décroissance radioactive $N = N_0 e^{-kt}$, $T = \ln2/k$, dilution avec correction de décroissance (Q4 : V_sang ≈ 5,1 L) ; maille cubique centrée $a = 4R/\sqrt3$, 2 atomes/maille → ρ ≈ 0,96 g/cm³ (Q5) ; constante d'équilibre électrochimique $\log K = nE^\circ/0{,}06$ (Q6 : K ≈ 10⁶², réaction totale) ; bilan enthalpique à P constante, $Q_P = \Delta H$ (Q7 : −1,8 kJ, ΔT ≈ 4 K, T_max ≈ 302 K) ; électrolyse du sel fondu uniquement (conductivités, potentiels), diagramme binaire avec eutectique à x_NaCl = 0,48 et 500 °C (Q11), U_min = 4,07 V en aqueux théorique mais H₂O réduit avant Na⁺ (Q13) ; accumulateur Na/S : E = E° car phases pures (Q19), $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,dE^\circ/dT$, $\Delta_f H^\circ(\mathrm{Na_2S_3}, 623\,\mathrm{K}) \approx -454$ kJ/mol ; masses actives pour 240 A·h : m_Na ≈ 206 g, m_S ≈ 430 g (Q20) ; OM de NaH : interaction H(1s)–Na(3s) seule (écart < 10 eV), config (σ)², caractère ionique (Q22–Q23).
- **Problème 2 (griséoviridine)** : chiralité et règles CIP (Q24, configurations lisibles sur la figure uniquement) ; époxydation de Prilezhaev (Q25) ; acétylures = bases fortes/nucléophiles, milieu anhydre sous N₂ (Q26), Grignard éthynylé alternatif (Q27) ; ouverture SN2 des époxydes côté moins encombré (Q29 : pent-4-yn-2-ol) ; RMN ¹H (déplacements, multiplicités, couplages) (Q31) ; protections/déprotections (TES, Boc) et activation du pont disulfure en thiosulfonate (Q34–Q39, Q41–Q42) ; réaction de Mitsunobu : moteur = Ph₃P=O (analogie Wittig), étape 4 = SN2 avec inversion (Q43), macrolactonisation (Q44) ; catalyse au palladium : étape 0 réduction Pd^II→Pd^0, addition oxydante, insertion migratoire de CO, élimination réductrice (Q45–Q46) ; OM de CO : HOMO 5σ (donation sur C), LUMO 2π* (rétro-donation), ordre de liaison 3 (Q48–Q50).
- **Limites** : les questions appuyées sur les figures 1, 3, 9 et 11 (images non OCRisées) — configurations R/S de C3/C24 (Q24), choix de l'énantiomère de 5 (Q33), topologies exactes de 12 et du fragment Nord-Est (Q44, Q47) — ont été traitées par la méthode, sans inventer de lecture de figure ; voir la revue.
