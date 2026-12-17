# CCINP PC — Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ffe0f2573c606bcd8ffecb5d3e1b75109a21c84d#diff-649b20bffda41041af5aaaf0b74b85fddb3b8d8263e71a6b631ac5979f667a7d) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2017 (jeudi 4 mai, 14 h–18 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données en fin de sujet (constantes, températures de fusion, conductivités, enthalpies et capacités thermiques standard, potentiels standard, pKa, déplacements chimiques RMN).

- **Problème 1 — Le sodium (Q1 à Q23)** : configuration électronique et noyau, radioactivité et demi-vie (mesure d'un volume sanguin par dilution de ²⁴Na), cristal cubique centré et masse volumique, réaction avec l'eau (constante d'équilibre, bilan thermique), stockage, électrolyse du NaCl fondu (cellule Downs, diagramme binaire NaCl–CaCl₂, tension minimale), accumulateur soufre–sodium (diagramme E–pH du soufre, fem et enthalpie standard de formation de Na₂S₃) et diagramme d'orbitales moléculaires de NaH.
- **Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine (Q24 à Q50)** : stéréochimie (chiralité, règles de Cahn-Ingold-Prelog), chimie organique de synthèse (époxydation, acétylures, mécanisme d'ouverture d'époxyde, RMN ¹H, lavages et rendement, stéréosélectivité, silylation, groupe Boc, activation du pont disulfure, hydrolyse de l'éther silylé, réaction de Mitsunobu et macrolactonisation) et catalyse au palladium (aminocarbonylation, cycle catalytique, liaison Pd–CO par les orbitales moléculaires).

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

La demi-vie de ²⁴Na (15 h) permet encore la mesure à 6 h, avec $2^{-6/15}\simeq 76\,\%$ des noyaux initiaux. À activité initiale égale et en l'absence d'élimination biologique, son activité décroît ensuite bien plus vite que celle de ²²Na (demi-vie de 2,6 ans), ce qui limite la durée d'irradiation.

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

$$
\begin{aligned}
n_0 &= C_0 V_0 \\
&= 1{,}0\times10^{-3}\,\mathrm{mol\,L^{-1}} \times 10\times10^{-3}\,\mathrm{L} \\
&= 1{,}0\times10^{-5}\,\mathrm{mol}
\end{aligned}
$$

Après t = 6 h, en tenant compte de la décroissance radioactive (T = 15 h, l'élimination biologique étant négligée) :

$$n(6\,\mathrm{h}) = n_0\,2^{-t/T} = 1{,}0\times10^{-5}\times 2^{-6/15} \approx 7{,}6\times10^{-6}\,\mathrm{mol}$$

Concentration mesurée dans le sang à cet instant :

$$C = \frac{1{,}5\times10^{-8}\,\mathrm{mol}}{10\times10^{-3}\,\mathrm{L}} = 1{,}5\times10^{-6}\,\mathrm{mol\,L^{-1}}$$

On néglige les 10 mL injectés devant le volume sanguin. Après répartition uniforme du traceur, on obtient

$$\boxed{V_{\mathrm{sang}} = \frac{n(6\,\mathrm{h})}{C} = \frac{7{,}6\times10^{-6}}{1{,}5\times10^{-6}} \approx 5{,}1\,\mathrm{L}}$$

Commentaire : pour un homme de 80 kg, la valeur moyenne annoncée (75 mL/kg) donne 6,0 L. La valeur mesurée, ≈ 5 L, est du même ordre de grandeur, légèrement inférieure : la mesure par dilution est cohérente (sans la correction de décroissance radioactive, on trouverait 6,7 L).

### Q5
#### Solution
Les huit sommets partagés et le centre apportent $8\times\tfrac18+1=2$ atomes par maille. Les atomes se touchent le long d'une grande diagonale du cube, d'où $a\sqrt{3}=4R_{\mathrm{Na}}$. Avec $R_{\mathrm{Na}}=186\,\mathrm{pm}$, on obtient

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

$$
\begin{aligned}
E^\circ_{\mathrm{pile}} &= E^\circ(\mathrm{H_2O/H_2})-E^\circ(\mathrm{Na^+/Na})\\
&= -0{,}84\,\mathrm V-(-2{,}71\,\mathrm V)\\
&=1{,}87\,\mathrm V
\end{aligned}
$$

D'où la constante d'équilibre :

$$\log_{10} K = \frac{n\,E^\circ_{\mathrm{pile}}}{(RT/F)\ln 10} \simeq \frac{2\times1{,}87}{0{,}06} \simeq 62{,}3$$

$$\boxed{K \simeq 2\times10^{62} \gg 1}$$

La constante d'équilibre est énorme : la réaction est **quantitative (totale)**.

### Q7
#### Solution
À pression fixée (1 bar), la grandeur thermodynamique à considérer est l'**enthalpie** (la chaleur échangée à P constante est $Q_P = \Delta H$).

Pour $\mathrm{Na_{(s)} + H_2O_{(l)} \rightarrow Na^+_{(aq)} + HO^-_{(aq)} + \tfrac12\,H_{2(g)}}$, avec les enthalpies standard de formation :

$$\Delta_r H^\circ = (-240) + (-230) + 0 - (-290) = -180\,\mathrm{kJ\,mol^{-1}}$$

Quantité de sodium introduite : $n = \dfrac{0{,}230\,\mathrm{g}}{23\,\mathrm{g\,mol^{-1}}} = 1{,}0\times10^{-2}\,\mathrm{mol}$, d'où :

$$
\begin{aligned}
\Delta H_{\text{réaction},298}&=n\,\Delta_r H^\circ \\
&=0{,}010\times(-180)\,\mathrm{kJ} \\
&=\boxed{-1{,}8\,\mathrm{kJ}}
\end{aligned}
$$

La réaction est **exothermique**. Pour obtenir la température maximale, on suppose la transformation totale, adiabatique et à pression constante, sans autre travail que celui des forces de pression. On néglige le récipient et la vaporisation, et on prend les capacités thermiques constantes. La variation d'enthalpie **totale** est nulle. On décompose le bilan en une réaction à 298 K et un échauffement du milieu final (eau restante, ions, dihydrogène).

$$0=\Delta H_{\text{réaction},298}+C_P^{\mathrm{milieu}}(T_{\max}-298\,\mathrm K)$$

$$C_P^{\mathrm{milieu}} \approx \underbrace{(100/18 - 0{,}01)\times80}_{\text{eau restante}} + \underbrace{0{,}01\times50}_{\mathrm{Na^+}} + \underbrace{0{,}01\times(-150)}_{\mathrm{HO^-}} + \underbrace{0{,}005\times30}_{\mathrm{H_2}} \approx 443\,\mathrm{J\,K^{-1}}$$

$$\Delta T = \frac{-\Delta H_{\text{réaction},298}}{C_P^{\mathrm{milieu}}} = \frac{1800}{443} \approx 4{,}1\,\mathrm{K}$$

$$\boxed{T_{\max} \approx 298 + 4{,}1 \approx 302\,\mathrm{K}\quad(\approx 29\,^\circ\mathrm{C})}$$

L'élévation moyenne d'environ 4 K reste modeste. Elle ne décrit pas l'échauffement local au contact du métal, où le dihydrogène dégagé peut s'enflammer.

### Q8
#### Solution
L'oxyde de sodium est $\boxed{\mathrm{Na_2O}}$ (Na au degré d'oxydation +I). Formation à partir du métal :

$$\mathrm{4\,Na_{(s)} + O_{2(g)} \rightarrow 2\,Na_2O_{(s)}}$$

Dissolution dans l'eau :

$$\mathrm{Na_2O_{(s)} + H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)}}$$

Les ions hydroxyde rendent la solution basique. Le rose fuchsia observé indique que la forme basique de la phénolphtaléine prédomine, en accord avec sa zone de virage de pH 8,2 à 10,0.

### Q9
#### Solution
Conserver le sodium métallique au laboratoire **sous une couche d'huile de paraffine** (huile minérale, hydrocarbure liquide) ou d'un autre solvant inerte anhydre, à l'abri de l'air et de l'humidité, éventuellement sous atmosphère inerte (argon) : il ne doit ni s'oxyder à l'air ni réagir avec l'eau.

### Q10
#### Solution
- **NaCl solide pur**. La conductivité est très faible ($10^{-16}$ à $10^{-2}\,\mathrm{S\,cm^{-1}}$). La très faible mobilité des ions rend l'électrolyse impraticable aux intensités industrielles.
- **NaCl en solution aqueuse** : impossible pour obtenir Na. À la cathode, l'eau est réduite bien avant Na⁺ : $E(\mathrm{H_2O/H_2}) \approx -0{,}84$ V (pH 14) $\gg E^\circ(\mathrm{Na^+/Na}) = -2{,}71$ V ; on recueillerait du dihydrogène (et le sodium éventuellement formé réagirait violemment avec l'eau).
- **NaCl liquide (fondu)** : c'est la seule voie. À l'état liquide, $\sigma \approx 10^{-1}$ à $10^{3}$ S/cm : la conduction ionique est assurée. Il faut dépasser 800 °C (fusion de NaCl), d'où l'ajout de CaCl₂ (et BaCl₂) qui abaisse la température de travail vers 600 °C.

### Q11
#### Solution
À pression fixée, on suppose les sels miscibles à l'état liquide. Pour le tracé simplifié, on assimile le mélange qui fond à 500 °C pour $x=x_{\mathrm{NaCl}}=0{,}48$ à l'eutectique E. Les branches du liquidus issues des deux corps purs s'y rejoignent. L'isotherme à 500 °C forme le solidus des mélanges.

```text
 T (°C)
   ↑                                  800
772│╲                                ╱
   │  ╲            L               ╱
   │    ╲                        ╱
600│      ╲        P           ╱
   │ CaCl₂  ╲              ╱   NaCl
   │ (s) + L  ╲         ╱    (s) + L
   │            ╲    ╱
500│───────────────E────────────────────
   │          CaCl₂(s) + NaCl(s)
   └───────────────┬───────────────────→ x
   0             0,48                  1
```

Le schéma est qualitatif. Dans le domaine liquide, $x_L=x$. Chaque solide est pur ($x_s=0$ pour CaCl₂ et $x_s=1$ pour NaCl). En présence d'un liquide et d'un solide, la composition du liquide se lit à l'intersection de l'isotherme avec le liquidus. À 500 °C, le liquide de composition $x_E$ peut coexister avec les deux solides.

Nature des phases par domaine :

- au-dessus du liquidus : **une seule phase liquide L** (sel fondu homogène) ;
- entre liquidus et 500 °C, pour $x_{\mathrm{NaCl}} > 0{,}48$ : **L + NaCl(s)** ; pour $x_{\mathrm{NaCl}} < 0{,}48$ : **L + CaCl₂(s)** ;
- en dessous de 500 °C, pour $0<x<1$, **NaCl(s) + CaCl₂(s)** (deux solides non miscibles).

**Point représentatif P** : $x_{\mathrm{NaCl}} = 0{,}48$, $T = 600$ °C — point situé au-dessus du liquidus (500 °C) : le système y est **entièrement liquide** (une seule phase L). Ainsi, vers 600 °C, le mélange eutectique est un sel fondu homogène, bien en dessous des 800 °C nécessaires pour NaCl pur : c'est tout l'intérêt d'ajouter CaCl₂.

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
À 298 K, on peut calculer un **seuil formel** pour les produits de Q12 en utilisant les potentiels standard aqueux fournis et en faisant abstraction de l'eau.

$$
\begin{aligned}
U_{\mathrm{Na,Cl_2}}^\circ
 &= E^\circ(\mathrm{Cl_2/Cl^-})-E^\circ(\mathrm{Na^+/Na})\\
 &= 1{,}36\,\mathrm V-(-2{,}71\,\mathrm V)\\
 &= \boxed{4{,}07\,\mathrm V}
\end{aligned}
$$

En solution aqueuse, **aucune tension ne permet de recueillir du sodium métallique** dans ces conditions (Q10). À pH 0, le potentiel standard de réduction des protons en H₂ est de 0 V. Si l'anode produit Cl₂, le seuil réversible pour Cl₂ et H₂ vaut alors 1,36 V. Plus généralement, pour les autres activités unitaires, la réduction de l'eau impose $E_{\mathrm{cathode}}\simeq-0{,}06\,\mathrm{pH}\,\mathrm V$. Le seuil pour Cl₂ et H₂ passe donc à 2,20 V si la cathode est à pH 14. L'électrolyse de l'eau avec dégagement de dioxygène est aussi possible dès 1,23 V à pH identique aux deux électrodes. La compétition à l'anode dépend notamment des surtensions et de la concentration en chlorure.

Les **7 V** de la cellule Downs dépassent 4,07 V. Le bain fondu vers 600 °C a sa propre tension réversible, inaccessible avec les seules données aqueuses à 298 K. À fort courant s'ajoutent les surtensions et la chute ohmique, l'effet Joule contribuant au maintien en fusion.

### Q14
#### Solution
Les impuretés métalliques attendues sont le **calcium** et, éventuellement, le **baryum**, issus d'une réduction concurrente des cations du bain. Les potentiels standard aqueux de Ca²⁺/Ca (−2,87 V) et Ba²⁺/Ba (−2,91 V) sont proches de celui de Na⁺/Na (−2,71 V). Ces valeurs suggèrent une codéposition possible, sans en fixer les proportions dans le bain fondu.

### Q15
#### Solution
Attribution des domaines du diagramme E–pH du soufre (espèces : S(s), HSO₄⁻, SO₄²⁻, H₂S, HS⁻, S²⁻ ; frontières verticales à pH ≈ 7,0 pour H₂S/HS⁻ et 12,9 pour HS⁻/S²⁻) :

- **A** (haut, acide) : $\mathrm{{HSO_4^-}_{(aq)}}$
- **F** (haut, pH croissant) : $\mathrm{{SO_4^{2-}}_{(aq)}}$
- **B** (potentiel intermédiaire, jusqu'à pH voisin de 7,5) : $\mathrm{S_{(s)}}$
- **C** (bas, acide) : $\mathrm{H_2S_{(aq)}}$
- **D** (bas, de pH 7,0 à 12,9) : $\mathrm{HS^-_{(aq)}}$
- **E** (bas, basique) : $\mathrm{S^{2-}_{(aq)}}$

À pH fixé, le degré d'oxydation du soufre augmente avec le potentiel, de −II à 0 puis à +VI lorsqu'on traverse le domaine B. À degré d'oxydation constant, les formes les plus protonées sont à gauche.

En milieu acide, on peut passer de C à B. La droite en pointillé du couple O₂/H₂O se trouve au-dessus de la frontière S/H₂S au même pH. Le dioxygène peut donc oxyder H₂S selon

$$\mathrm{2\,H_2S+O_2\longrightarrow 2\,S_{(s)}+2\,H_2O}.$$

Le soufre solide peut s'accumuler si l'oxydation reste partielle, par exemple lorsque l'apport de dioxygène est limité. À potentiel plus élevé, les espèces de degré +VI sont stables.

### Q16
#### Solution
Le domaine B du soufre solide disparaît vers pH 7,5 (figure 14). Au-delà, le soufre de degré 0 subit une **dismutation** en soufre de degrés −II et +VI. L'oxydation en sulfate libère six électrons.

$$\mathrm{S+8\,HO^-\longrightarrow SO_4^{2-}+4\,H_2O+6\,e^-}$$

On lui associe trois fois la demi-équation de réduction. Pour $7{,}5<\mathrm{pH}<12{,}9$ (domaines D et F), on utilise $\mathrm{S+H_2O+2\,e^-\longrightarrow HS^-+HO^-}$, d'où

$$\boxed{\mathrm{4\,S_{(s)}+5\,HO^-_{(aq)}\longrightarrow 3\,HS^-_{(aq)}+{SO_4^{2-}}_{(aq)}+H_2O_{(l)}}}.$$

Pour $\mathrm{pH}>12{,}9$ (domaines E et F), la réduction s'écrit $\mathrm{S+2\,e^-\longrightarrow S^{2-}}$. On obtient

$$\boxed{\mathrm{4\,S_{(s)} + 8\,HO^-_{(aq)} \longrightarrow 3\,S^{2-}_{(aq)} + {SO_4^{2-}}_{(aq)} + 4\,H_2O_{(l)}}}.$$

### Q17
#### Solution
L'anion acyclique $\mathrm{S_3^{2-}}$ compte 3×6 + 2 = 20 électrons de valence. Schéma de Lewis : chaîne $\mathrm{^-S-S-S^-}$ — atomes terminaux : 3 doublets non liants + 1 liaison (charge formelle −1) ; atome central : 2 doublets non liants + 2 liaisons (charge formelle 0).

$$\left[\,{:}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{-}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{-}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{:}\,\right]^{2-}$$

Autour de l'atome central : 2 doublets liants + 2 doublets non liants (notation VSEPR AX₂E₂, géométrie tétraédrique des électrons) → géométrie **coudée (angulaire)**, analogue à H₂O.

### Q18
#### Solution
En mode décharge, le sodium est oxydé (compartiment 2) et le soufre est réduit en anions trisulfure (compartiment 1) :

$$\boxed{\mathrm{2\,Na_{(l)} + 3\,S_{(l)} \rightarrow {Na_2S_3}_{(s)}}}$$

```text
                   e⁻ →  circuit extérieur
           ┌────────────────────────────────────┐
    (2) Na(l)  (−)       │ alumine │       (+) S(l)  (1)
         anode           │  Na⁺ →  │         cathode
```

Schéma des porteurs de charge : dans le **circuit extérieur**, les électrons circulent de la borne − (compartiment sodium, anode) vers la borne + (compartiment soufre, cathode) ; à travers la **paroi d'alumine**, les cations Na⁺ migrent du compartiment (2) vers le compartiment (1).

### Q19
#### Solution
Les réactifs et le produit sont des corps purs condensés (Na(l), S(l), Na₂S₃(s)) : leurs activités valent 1. La formule de Nernst donne alors $E = E^\circ - \dfrac{RT}{nF}\ln 1 = E^\circ$ : **la fem mesurée (1,79 V à 350 °C) est la fem standard**, avec n = 2 électrons.

$$
\Delta_r G^\circ = -nFE^\circ = -2\times9{,}65\times10^{4}\times1{,}79 \approx -3{,}45\times10^{5}\,\mathrm{J\,mol^{-1}}
$$

Les réactifs étant des éléments dans leur état standard, $\Delta_f G^\circ(\mathrm{Na_2S_3}) = \Delta_r G^\circ$.

À pression fixée, $\Delta_r S^\circ=-\mathrm d\Delta_r G^\circ/\mathrm dT$. En dérivant $\Delta_r G^\circ=-nFE^\circ$ et en utilisant la pente de $-0{,}90\,\mathrm{mV\,K^{-1}}$, on obtient

$$
\Delta_r S^\circ = nF\frac{dE^\circ}{dT} = 2\times9{,}65\times10^{4}\times(-0{,}90\times10^{-3}) \approx -174\,\mathrm{J\,K^{-1}\,mol^{-1}}
$$

À T = 350 °C = 623 K, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ :

$$
\Delta_f H^\circ(\mathrm{Na_2S_3},623\,\mathrm K) \simeq (-345{,}47-623\times0{,}1737)\,\mathrm{kJ\,mol^{-1}} \approx \boxed{-454\,\mathrm{kJ\,mol^{-1}}}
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

Commentaire : la masse de matières actives (≈ 0,64 kg) est inférieure à la masse totale du prototype (1,75 kg) — la différence peut couvrir le boîtier, la paroi d'alumine, les collecteurs et un éventuel excès de réactifs, ce qui est cohérent. (La densité d'énergie vaut environ 240 × 1,65 / 1,75 ≈ 226 Wh/kg, ce qui est élevé.)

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
L'écart entre H(1s) et Na(3s) vaut $8{,}4\,\mathrm{eV}$. Ces deux OA, de symétrie $\sigma$, se recouvrent le long de Oz. Leur combinaison en phase donne une **OM liante** et leur combinaison en opposition de phase une **OM antiliante**.

Les OA $3p_x$ et $3p_y$ de Na sont de symétrie $\pi$ et leur recouvrement avec H(1s) est nul. L'OA $3p_z$ est de symétrie $\sigma$, mais l'écart entre H(1s) et Na(3p) vaut $10{,}5\,\mathrm{eV}>10\,\mathrm{eV}$. Les trois OA 3p restent donc **non liantes** dans ce modèle.

```text
Énergie ↑       Na                  NaH                       H
 −3,1 eV    3p ── ── ──      ── σz    ── πx    ── πy
                              ── σ*  (surtout Na 3s)
 −5,2 eV    3s ──
                         ⋮
−13,6 eV                                                   ── 1s
                              ── σ   (surtout H 1s)
```

Le niveau $\sigma$ est en dessous de H(1s) et $\sigma^\ast$ au-dessus de Na(3s). On a représenté un faible déplacement du niveau 3s. Les données ne fixent pas la position exacte de $\sigma^\ast$ par rapport aux niveaux 3p.

### Q23
#### Solution
NaH possède 2 électrons de valence (H 1s¹ + Na 3s¹) : configuration électronique $(\sigma)^2$. Ordre de liaison = (2 − 0)/2 = 1.

Oui, le diagramme rend compte de la polarité et du caractère ionique : l'OM liante σ est plus proche en énergie de H(1s) (−13,6 eV) que de Na(3s), donc la paire électronique est principalement localisée sur l'hydrogène → liaison polarisée $\mathrm{Na^{\delta+}-H^{\delta-}}$, limite ionique $\mathrm{Na^+H^-}$.

## Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine

### Q24
#### Solution
La griséoviridine est **chirale**. Son image dans un miroir inverse notamment la configuration de C3. Aucun autre carbone asymétrique n'a le même environnement que C3 et ne peut lui être superposé pour compenser cette inversion.

- **C3**. Les priorités sont $\mathrm{O}>\mathrm{CH_2}$ du cycle $>\mathrm{CH_3}>\mathrm H$, car le carbone du cycle porte ensuite (C, H, H) et celui du méthyle (H, H, H). Sur la figure 1, le parcours 1 → 2 → 3 est antihoraire. Le méthyle est en arrière et H en avant, donc on inverse la lecture. **C3 est R**.
- **C24**. L'azote est prioritaire et H est dernier. Le carbone du groupe $\mathrm{CH_2{-}S}$ présente (S, H, H), qui l'emporte sur (O, O, O) pour le carbone carbonylé C1. Le parcours N → CH₂ → C1 est antihoraire, avec H en arrière puisque la liaison vers N est en avant. **C24 est S**.

$$\boxed{(3R,24S)}$$

### Q25
#### Solution
Voie classique : **époxydation de Prilezhaev** du propène par un peracide (par exemple le MCPBA) :

$$\mathrm{CH_3{-}CH{=}CH_2 + RCO_3H \longrightarrow C_3H_6O\ (5) + RCO_2H}$$

```text
        O
       ╱ ╲
     CH₂─CH─CH₃     (5)
```

En milieu achiral, les deux faces du propène plan sont attaquées avec la même probabilité. Les deux énantiomères de **5** sont donc obtenus **sous forme racémique**.

### Q26
#### Solution
L'acétylure de lithium $\mathrm{HC\equiv C^-Li^+}$ est un **carbanion** : c'est une **base forte** (l'acétylène a pKa ≈ 25, donc sa base conjuguée est très forte) et un bon **nucléophile**.

L'opération sous atmosphère de diazote sert à exclure l'air : la vapeur d'eau protonerait l'acétylure (retour à HC≡CH), le CO₂ le carboxylerait, et le dioxygène oxyderait le carbanion et le complexe. Le milieu doit donc être anhydre, décarbonaté et à l'abri de O₂.

### Q27
#### Solution
Réactif analogue, hors famille du lithium : le **bromure d'éthynylmagnésium** $\mathrm{HC\equiv C-MgBr}$ (réactif de Grignard), dont la liaison C–Mg polarisée confère au carbone un caractère basique et nucléophile.

On peut déprotoner l'acétylène, en excès pour favoriser la monodéprotonation, par un organomagnésien dans le THF anhydre.

$$\mathrm{HC\equiv CH + CH_3CH_2MgBr \xrightarrow[THF]{} HC\equiv C-MgBr + CH_3CH_3\uparrow}$$

(l'éthane formé, acide très faible avec pKa ≈ 50, est le produit de la réaction acido-basique.)

### Q28
#### Solution
Le DMSO, $\mathrm{(CH_3)_2SO}$, est **polaire et aprotique**. L'oxygène du groupe S–O solvate le cation Li⁺, ce qui facilite la dissociation des paires d'ions de la fraction dissoute du complexe. Le protocole décrit une suspension. Le DMSO dissout aussi l'époxyde organique. Sans groupe O–H ou N–H, il ne protone pas l'acétylure dans ces conditions et le solvate peu par liaison hydrogène. L'anion reste donc nucléophile.

### Q29
#### Solution
Le composé 6, de formule C₅H₈O, est le **pent-4-yn-2-ol** :

$$\boxed{\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}}$$

Dans le squelette de **6**, chaque point représente un carbone portant ses hydrogènes implicites.

```text
              OH
              │
              •
            ╱   ╲
   •≡•────•       •
```

Le doublet du carbone chargé de $\mathrm{HC{\equiv}C^-}$ attaque par l'arrière le CH₂ de **5**, moins encombré que le carbone substitué. Simultanément, le doublet de la liaison CH₂–O passe sur O. Cette ouverture de type $\mathrm{S_N2}$ laisse intacte la liaison entre O et le carbone asymétrique.

$$\mathrm{HC{\equiv}C^- + 5 \longrightarrow HC{\equiv}C{-}CH_2{-}CH(O^-){-}CH_3}$$

Lors du traitement par NH₄Cl, l'alcoolate capte un proton de l'ion ammonium.

$$\mathrm{HC{\equiv}C{-}CH_2{-}CH(O^-){-}CH_3 + NH_4^+ \longrightarrow HC{\equiv}C{-}CH_2{-}CH(OH){-}CH_3 + NH_3}$$

### Q30
#### Solution
Les lavages à l'acide chlorhydrique froid protonent l'éthylènediamine. Les ions ammonium ainsi formés et les sels de lithium passent en phase aqueuse. Les lavages aqueux extraient aussi le DMSO. Le lavage final à l'eau salée favorise le maintien de l'alcool en phase organique par relargage et contribue au préséchage de cette phase.

Séchage de la phase organique : agitation avec un desséchant solide anhydre, typiquement **MgSO₄ anhydre** (ou Na₂SO₄), puis filtration et évaporation des solvants. Purification du composé 6 (obtenu sous forme d'huile) : **distillation sous pression réduite** (ou chromatographie sur gel de silice).

### Q31
#### Solution
Structure de 6 : $\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}$. Attribution :

- **Ha** (1,26 ppm, doublet, 3H) = groupe **CH₃**, couplé au seul proton voisin CH → doublet ;
- **Hb** (1,98 ppm, singulet large, 1H) = proton **OH** échangeable, d'où l'élargissement du signal ;
- **Hc** (2,04 ppm, triplet, 1H) est le proton acétylénique **H–C≡C–** (1,8 à 3,1 ppm). Son couplage à quatre liaisons avec chacun des deux Hd est faible (1 à 3 Hz selon la table 3). Les deux constantes sont voisines, d'où un triplet apparent.
- **Hd** (2,29–2,39 ppm, multiplet, 2H) correspond au **CH₂** entre l'alcyne et CH(OH). Les deux protons de ce CH₂ ne sont pas équivalents. Remplacer l'un ou l'autre par du deutérium donnerait deux diastéréoisomères, car le carbone portant OH est déjà asymétrique. Ils se couplent entre eux et avec He et Hc, ce qui explique le multiplet.
- **He** (3,96 ppm, multiplet, 1H) est le proton de **CH(OH)**, déblindé par l'oxygène. Ses couplages avec les trois Ha et les deux Hd donnent un multiplet.

### Q32
#### Solution
n(acétylure de lithium) = 0,17 mol pour n(oxyde de propylène) = 0,100 mol : l'acétylure est introduit en **excès** (1,7 équivalent), l'époxyde étant le réactif limitant ; cet excès favorise la consommation de 5 sans garantir une conversion totale.

Les quantités de matière indiquées donnent

$$
\begin{aligned}
\eta &= \frac{n_6}{n_{5,0}}\\
&=\frac{80\,\mathrm{mmol}}{100\,\mathrm{mmol}}\\
&=\boxed{80\,\%}.
\end{aligned}
$$

**Incohérence du document 5.** Pour $\mathrm{C_5H_8O}$, $M_6\simeq84\,\mathrm{g\,mol^{-1}}$. Les 80 mmol correspondent à 6,72 g de **6** pur. Même à conversion totale, on n'en obtiendrait que 8,40 g. Si les 10 g sont la masse du brut, le rapport massique apparent est $10/8{,}40\simeq119\,\%$, ce qui suggère des impuretés ou du solvant résiduel. Une erreur de l'énoncé est aussi possible. On retient les 80 mmol pour calculer le rendement en produit.

### Q33
#### Solution
Non. Le milieu est achiral et les deux énantiomères de **5** réagissent de la même manière. Un mélange racémique donne **4a et son énantiomère en proportions égales**.

Dans **4a** (figure 3), l'ordre de priorité est OTES > CH₂–C≡CH > CH₃ > H. Le méthyle est en avant, H en arrière et le parcours des trois premiers groupes est antihoraire. **4a est S**.

L'ouverture de **5** a lieu sur le CH₂ (Q29) et la silylation ne modifie que la liaison O–H. La géométrie du carbone asymétrique est conservée. Dans l'époxyde, le CH₂ du cycle est encore prioritaire sur CH₃, car il est lié à O. Il faut donc partir du **(S)-2-méthyloxirane** représenté ci-dessous, avec CH₃ en avant et H en arrière.

```text
       CH₃
        ▼
        CH
      ╱    ╲
     O─────CH₂
```

### Q34
#### Solution
L'imidazole est basique grâce à son azote **pyridinique** (=N–). Son doublet libre, situé dans le plan du cycle, peut fixer un proton sans perturber le système conjugué. Le doublet de l'azote N–H participe, lui, à la délocalisation des électrons du cycle.

Lors de la silylation, l'imidazole sert de **base** en captant le proton cédé par l'alcool, ce qui neutralise le HCl formé globalement. Il peut aussi activer TESCl par attaque nucléophile sur le silicium et faciliter ainsi le transfert de TES à l'alcool.

### Q35
#### Solution
Deux cystéines s'oxydent en cystine avec formation d'un **pont disulfure** :

$$\mathrm{2\,RSH \rightarrow RSSR + 2\,H^+ + 2\,e^-}$$

C'est une **oxydation** des fonctions thiol : le degré d'oxydation du soufre passe de −II (dans RSH) à −I (dans RSSR).

### Q36
#### Solution
Le composé **7b** est le **diester méthylique de la cystine**. Dans le milieu acide, les deux amines sont protonées. On obtient le ditosylate suivant, avec $\mathrm{TsO^-}$ pour l'anion para-toluènesulfonate.

```text
       O                               O
       ║                               ║
  MeO──•       •───S───────S───•       •──OMe
         ╲   ╱                   ╲   ╱
           •                       •          + 2 TsO⁻
           ▲                       ┆
           NH₃⁺                    NH₃⁺
```

Les points représentent les carbones du squelette. Le triangle indique une liaison vers l'avant, le trait discontinu une liaison vers l'arrière. Les deux centres conservent la configuration **S** de la figure 6.

L'APTS est un acide fort soluble dans le méthanol, dont la base conjuguée est peu nucléophile. Deux équivalents protonent les deux fonctions amine, ce qui limite leur nucléophilie. L'excès de 0,2 équivalent assure la catalyse acide de l'estérification de Fischer.

Pour chaque fonction acide, la protonation de l'oxygène du carbonyle facilite l'addition du méthanol. Son oxygène attaque le carbone du carbonyle et le doublet π passe sur l'oxygène protoné.

$$
\begin{aligned}
\mathrm{R{-}C(=O)OH + H^+} &\rightleftharpoons \mathrm{R{-}C(=OH^+)OH}\\
\mathrm{R{-}C(=OH^+)OH + MeOH} &\rightleftharpoons \mathrm{R{-}C(OH)_2(O^+HMe)}
\end{aligned}
$$

Un transfert de proton par le solvant transforme un OH en groupe partant. Le carbonyle se reforme avec départ d'eau, puis la déprotonation régénère le catalyseur.

$$
\begin{aligned}
\mathrm{R{-}C(OH)_2(O^+HMe)} &\rightleftharpoons \mathrm{R{-}C(OH)(OH_2^+)(OMe)}\\
&\rightleftharpoons \mathrm{R{-}C(=OH^+)OMe+H_2O}\\
&\rightleftharpoons \mathrm{R{-}CO_2Me+H^++H_2O}
\end{aligned}
$$

### Q37
#### Solution
L'estérification est réversible. On peut diminuer le quotient de réaction de deux façons.

1. **Employer un réactif en excès.** Chauffer à reflux la cystine avec les 2,2 équivalents d'APTS dans un large excès de méthanol sec, qui sert aussi de solvant.
2. **Retirer l'eau formée.** Effectuer l'estérification avec le même catalyseur en faisant passer le condensat du reflux sur un tamis moléculaire de 3 Å avant son retour au ballon. Le tamis retient l'eau et laisse revenir le méthanol.

### Q38
#### Solution
Dans **8**, les deux amines ont été converties en carbamates. Les triangles et traits discontinus indiquent respectivement les liaisons vers l'avant et vers l'arrière. Les deux esters méthyliques, le pont disulfure et les configurations **(S,S)** sont conservés.

```text
       O                               O
       ║                               ║
  MeO──•       •───S───────S───•       •──OMe
         ╲   ╱                   ╲   ╱
           •                       •
           ▲                       ┆
           NHBoc                   NHBoc
```

On note $\mathrm{Boc={-}C(=O)O^{t}Bu}$. Pour chaque ammonium de **7b**, la triéthylamine libère d'abord l'amine nucléophile.

$$\mathrm{RNH_3^+ + Et_3N \rightleftharpoons RNH_2+Et_3NH^+}$$

Le doublet de l'azote attaque un carbone carbonylé de Boc₂O. Le doublet π se déplace sur l'oxygène, puis le carbonyle se reforme en expulsant le mono-tert-butylcarbonate.

$$
\begin{aligned}
\mathrm{RNH_2+Boc_2O}
&\longrightarrow \mathrm{RNH_2^+{-}C(O^-)(O^{t}Bu){-}O{-}C(=O)O^{t}Bu}\\
&\longrightarrow \mathrm{RNH_2^+{-}C(=O)O^{t}Bu+{}^-O{-}C(=O)O^{t}Bu}
\end{aligned}
$$

La décarboxylation fournit un ion tert-butoxyde qui peut déprotoner le carbamate protoné.

$$
\begin{aligned}
\mathrm{{}^-O{-}C(=O)O^{t}Bu} &\longrightarrow \mathrm{CO_2+{}^{t}BuO^-}\\
\mathrm{RNH_2^+{-}C(=O)O^{t}Bu+{}^{t}BuO^-}
&\longrightarrow \mathrm{RNHBoc+{}^{t}BuOH}
\end{aligned}
$$

$$\mathrm{RNH_2 + Boc_2O \rightarrow RNHBoc + CO_2\uparrow + ^tBuOH}$$

### Q39
#### Solution
Dans **8**, l'attaque d'un nucléophile sur le pont disulfure libérerait un thiolate $\mathrm{RS^-}$. Dans le thiosulfonate **3**, le groupe attracteur $\mathrm{{-}SO_2Ph}$ favorise l'attaque sur le soufre lié à la chaîne de la cystéine.

$$\mathrm{Nu^- + R{-}S{-}SO_2Ph\longrightarrow R{-}S{-}Nu+PhSO_2^-}$$

La charge du **sulfinate** partant est délocalisée sur les deux oxygènes. Il est donc meilleur nucléofuge que le thiolate, ce qui explique l'activation électrophile du soufre.

### Q40
#### Solution
Le gaz dégagé est le **méthane** $\boxed{\mathrm{CH_4}}$. La transformation mise en jeu est une réaction **acido-basique** : MeLi (base très forte ; son acide conjugué CH₄ a pKa ≈ 50) déprotonne le proton acétylénique terminal de 4a (RC≡CH, pKa ≈ 25) :

$$\mathrm{RC\equiv CH + MeLi \rightarrow RC\equiv CLi + CH_4\uparrow}$$

L'acétylure de lithium formé attaque ensuite le soufre électrophile du synthon 3 (formation de la liaison S–C du synthon 2).

### Q41
#### Solution
En rétablissant la double liaison entre les deux carbones du motif de la figure 8, on obtient l'**acide 4-vinylbenzènesulfonique** (acide para-styrènesulfonique).

$$\boxed{\mathrm{CH_2{=}CH{-}C_6H_4{-}SO_3H}\quad\text{(para)}}$$

```text
           •────•
         ╱╱      ╲╲
 •═•────•          •──SO₃H
          ╲      ╱
           •════•
```

Une autre voie est de polymériser le styrène, avec réticulation par du divinylbenzène, puis de sulfoner les noyaux aromatiques.

Rôle dans l'étape 2 → 9 : **catalyseur acide hétérogène** (résine échangeuse d'ions H⁺) qui hydrolyse l'éther silylé (groupe TES) en alcool 9 dans le méthanol. Intérêt : catalyseur solide, séparé par simple filtration, recyclable, sans neutralisation aqueuse ni sels à éliminer.

### Q42
#### Solution
Dans le synthon **2**, les groupes $\mathrm{GP^1}$, $\mathrm{GP^2}$ et $\mathrm{GP^3}$ sont respectivement TES, Boc et Me. La coupure de l'éther silylé restitue l'alcool **9** ($\mathrm{C_{14}H_{23}O_5NS}$). La lithine transforme ensuite l'ester méthylique en **carboxylate de lithium 10**.

```text
       O
       ║
  MeO──•       •──S──•≡•──•       OH
         ╲   ╱              ╲   ╱
           •                  •        9
           ▲                  ▲
           NHBoc              CH₃

       O
       ║
Li⁺ ⁻O─•       •──S──•≡•──•       OH
         ╲   ╱              ╲   ╱
           •                  •        10
           ▲                  ▲
          NHBoc               CH₃
```

Les deux liaisons en triangle pointent vers l'observateur. Les deux centres restent **S**. La transformation **9 → 10** est une **saponification**.

$$\mathrm{RCO_2Me+LiOH\longrightarrow RCO_2^-Li^+ + MeOH}$$

Les étapes 6 → 4a (silylation de l'OH) et 2 → 9 (déprotection) sont nécessaires : l'alcool libre de 6 réagirait avec MeLi (pKa de ROH ≈ 16–19, inférieur au pKa ≈ 25 de l'alcyne terminal) — un équivalent de MeLi déprotonerait préférentiellement l'OH. La protection par le groupe TES permet de déprotoner sélectivement l'alcyne terminal et de former la liaison S–C ; on déprotège ensuite pour régénérer l'alcool libre, indispensable à la macrolactonisation de Mitsunobu (Q44).

### Q43
#### Solution
Le DEAD possède deux types de sites électrophiles. Les **carbones des carbonyles** portent une charge partielle positive par polarisation des liaisons C=O. La conjugaison de chaque carbonyle avec N=N rend aussi **les deux azotes** électrophiles, comme le montre cette forme mésomère et son équivalent par symétrie. On note $\mathrm{A=CO_2Et}$.

$$
\begin{aligned}
&\mathrm{EtO{-}C(=O){-}N{=}N{-}A}\\
&\longleftrightarrow \mathrm{EtO{-}C(O^-){=}N{-}N^+{-}A}
\end{aligned}
$$

On écrit les deux fonctions de **11** sous les formes simplifiées $\mathrm{RCO_2H}$ et $\mathrm{R'OH}$. Elles appartiennent à la même molécule.

1. **Addition 1,4.** Le doublet de Ph₃P attaque l'azote terminal du système O=C–N=N. Les électrons π de N=N se déplacent vers C–N et ceux de C=O vers O. La charge négative de la bétaïne est délocalisée.

$$\mathrm{EtO{-}C(O^-){=}N{-}N(P^+Ph_3){-}A \longleftrightarrow A{-}N^-{-}N(P^+Ph_3){-}A}$$

2. **Activation de l'acide.** L'azote chargé capte le proton de l'acide carboxylique. Le carboxylate obtenu est nucléophile.

$$\mathrm{A{-}N^-{-}N(P^+Ph_3){-}A+RCO_2H \rightleftharpoons A{-}NH{-}N(P^+Ph_3){-}A+RCO_2^-}$$

3. **Activation de l'alcool.** L'oxygène de l'alcool attaque P. La liaison P–N se rompt en cédant son doublet à N, qui reçoit le proton de l'alcool. On obtient l'alcoxyphosphonium et le dérivé de l'hydrazine.

$$\mathrm{A{-}NH{-}N(P^+Ph_3){-}A+R'OH \longrightarrow A{-}NH{-}NH{-}A+R'O{-}P^+Ph_3}$$

4. **Cyclisation.** L'oxygène du carboxylate attaque par l'arrière le carbone porteur de $\mathrm{{-}O{-}P^+Ph_3}$. Simultanément, le doublet de la liaison C–O revient sur l'oxygène lié au phosphore. Il se forme la lactone et $\mathrm{Ph_3P{=}O}$. L'oxygène endocyclique provient donc du carboxylate.

Cette substitution intramoléculaire concertée de type **SN2** est **stéréospécifique**. Elle impose une inversion de Walden au carbone de l'alcool. Comme dans la **réaction de Wittig**, la formation de la liaison P–O très stable de l'oxyde de triphénylphosphine est un moteur de la réaction.

### Q44
#### Solution
La fermeture de **11** relie l'oxygène du carboxylate au carbone de l'alcool secondaire. La **lactone 12** possède un cycle à neuf atomes, avec la triple liaison intacte et le groupe Boc conservé.

```text
                         CH₃
                          ┆
      O                   •
      ║                 ╱   ╲
      •───────────────O       ╲
      │                         ╲
BocHN▶•                           ╲
        ╲                           ╲
          •────S──────•≡•─────────────•
```

Chaque point est un carbone. La liaison vers NHBoc est en avant (centre issu de la cystine, **S**). La liaison vers CH₃ est en arrière dans cette projection. Le carbone de l'alcool passe de **S à R** par inversion, l'ordre des priorités restant O > CH₂ > CH₃ > H.

### Q45
#### Solution
Équation de l'aminocarbonylation (l'acide HI formé est piégé par la triéthylamine) :

$$\mathrm{R'-I + CO + H_2N-CH_2-C\equiv CH + Et_3N \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH + Et_3NHI}$$

Le complexe de palladium, les substrats organiques et le CO dissous réagissent dans la même phase liquide. Il s'agit d'une **catalyse homogène**.

### Q46
#### Solution
Les phosphines sont neutres et chaque chlorure porte la charge −1. Le précurseur $\mathrm{PdCl_2(PPh_3)_2}$ contient donc Pd(II). À l'étape 0, il est réduit en $\mathrm{Pd(PPh_3)_2}$, le catalyseur au degré 0, soit **ΔDO = −2**.

- Étape i. **Addition oxydante** de R'–I sur Pd(0) qui passe au degré +II.
- étape ii : **insertion migratoire** de CO dans la liaison Pd–C (coordination de CO puis formation du ligand acyle ; degré d'oxydation inchangé) ;
- étape iv : **élimination réductrice** de HI (piégé par Et₃N sous forme de Et₃NHI), avec régénération du catalyseur Pd(0)L₂.

### Q47
#### Solution
Le fragment Nord-Est est l'iodolactone 13 dans laquelle l'iode est remplacé par le groupe **amide propargylique** :

$$\boxed{\mathrm{13\ (R'-I) \xrightarrow{CO,\ H_2NCH_2C\equiv CH} R'-C(=O)-NH-CH_2-C\equiv CH}}$$

Le carbone vinylique de **13** adjacent au soufre reçoit le carbone du CO, qui devient le carbonyle de l'amide. On conserve la disposition des substituants de la double liaison et les deux centres asymétriques.

```text
                         CH₃
                          ┆
      O                   •
      ║                 ╱   ╲
      •───────────────O       •
      │                       │
BocHN▶•       S               │
        ╲   ╱   ╲             │
          •       •═══════════•
                  │
                O═•──NH──•──•≡•
```

Les points sont des carbones, NHBoc est en avant et CH₃ en arrière. Sur la double liaison du cycle, le soufre et le CH₂ du cycle sont du même côté. Ils sont prioritaires sur le carbone de l'amide et sur H, respectivement, d'où la configuration **Z** du produit.

### Q48
#### Solution
L'oxygène (Z = 8) exerce sur ses électrons de valence (couche n = 2) une charge nucléaire effective supérieure à celle du carbone (Z = 6) : ses OA 2s et 2p sont plus fortement liées, donc **plus basses en énergie** que celles du carbone.

Sur les 14 électrons de CO, quatre occupent les orbitales de cœur issues des OA 1s, absentes de la figure 13. On place donc $4+6=10$ électrons de valence sur ce diagramme, par énergie croissante. Le niveau $1\pi$ comporte deux OM dégénérées.

$$\boxed{(1\sigma)^2(2\sigma)^2(1\pi)^4(3\sigma)^2}$$

Les deux OM liantes $1\pi$ sont pleines et les deux antiliantes $2\pi$ sont vides, soit deux liaisons π. Pour le décompte formel des liaisons σ, on peut partir des couples d'OA 2s et $2p_z$ sans mélange s–p. La paire liante et la paire antiliante issues des 2s se compensent, tandis que la paire liante issue des $2p_z$ ajoute une liaison. Le mélange des OA de symétrie σ modifie la forme des OM sans changer ce bilan de trois niveaux σ occupés sur quatre.

$$\boxed{\text{Ordre de liaison}=\frac{8-2}{2}=3}$$

### Q49
#### Solution
Schéma de Lewis cohérent avec un ordre de liaison 3 (octets respectés) :

$$\boxed{{}^{-}{:}\mathrm{C}{\equiv}\mathrm{O}{:}^{+}}$$

Chaque atome possède un doublet libre. Les charges formelles sont $4-(2+3)=-1$ sur C et $6-(2+3)=+1$ sur O. C'est donc le **carbone**, porteur de la charge négative, qui est le site donneur privilégié. La figure 13 le confirme par le grand lobe de $3\sigma$ dirigé vers l'extérieur du côté de C.

### Q50
#### Solution
D'après Q48 et la figure 13, la **haute occupée** de CO est $3\sigma$ et les deux **basses vacantes** sont les $2\pi$ dégénérées, de caractère antiliant $\pi^\ast$.

Ces deux OM sont formées par recouvrement latéral en opposition de phase des OA $2p_x$ ou $2p_y$. Leurs lobes sont plus grands sur C, dont les OA 2p sont les plus proches en énergie des OM antiliantes. Les signes indiquent les phases.

```text
         2πx (plan xOz)            2πy (plan yOz)
   +x     (  +  )   (−)      +y     (  +  )   (−)
             C ───── O   → z           C ───── O   → z
   −x     (  −  )   (+)      −y     (  −  )   (+)
```

Pour l'alignement Pd–C–O selon Oz, seules les orbitales de même symétrie ont un recouvrement non nul. Les flèches vont du donneur vers l'accepteur.

$$
\begin{array}{rccc}
&\mathrm{Pd} && \mathrm{CO}\\
\text{Donation axiale } \sigma & d_{z^2} &\longleftarrow&3\sigma\\
\text{Rétro-donation latérale } \pi & d_{xz} &\longrightarrow& 2\pi_x\\
&d_{yz} &\longrightarrow& 2\pi_y
\end{array}
$$

Le grand lobe de $3\sigma$ dirigé vers le palladium recouvre axialement le lobe de même phase de l'orbitale acceptrice, de symétrie $d_{z^2}$ dans le modèle imposé. En retour, les orbitales occupées $d_{xz}$ et $d_{yz}$ du palladium peuvent céder de la densité électronique aux deux OM vacantes du ligand. Au-dessus et au-dessous de l'axe, les lobes de chaque OA du métal et ceux du carbone se font face avec les mêmes signes, ce qui permet un recouvrement latéral.

Ces deux effets sont **synergiques** : la donation charge le métal, la rétro-donation le décharge tout en renforçant la liaison Pd–C et en affaiblissant la liaison C≡O.

## Bilan

- **Problème 1 (sodium)** : configuration électronique et noyau (Z, N = A − Z) ; décroissance radioactive $N = N_0 e^{-kt}$, $T = \ln2/k$, dilution avec correction de décroissance (Q4 : $V_{\mathrm{sang}}$ ≈ 5,1 L) ; maille cubique centrée $a = 4R/\sqrt3$, 2 atomes/maille → ρ ≈ 0,96 g/cm³ (Q5) ; constante d'équilibre électrochimique $\log K \simeq nE^\circ/(0{,}06\,\mathrm V)$ (Q6 : K ≈ 2 × 10⁶², réaction totale).

  Bilan enthalpique à P constante, $Q_P = \Delta H$ (Q7 : −1,8 kJ pour la réaction à 298 K, ΔT ≈ 4 K, $T_{\max}$ ≈ 302 K) ; électrolyse du sel fondu uniquement (conductivités, potentiels), diagramme binaire avec eutectique à $x_{\mathrm{NaCl}}$ = 0,48 et 500 °C (Q11), seuil formel de 4,07 V pour Na et Cl₂, avec réduction préférentielle de l'eau en solution aqueuse (Q13).

  Accumulateur Na/S : E = E° car phases pures (Q19), $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,dE^\circ/dT$, $\Delta_f H^\circ(\mathrm{Na_2S_3}, 623\,\mathrm{K}) \approx -454$ kJ/mol ; masses actives pour 240 A·h : $m_{\mathrm{Na}}$ ≈ 206 g, $m_{\mathrm{S}}$ ≈ 430 g (Q20) ; OM de NaH : interaction H(1s)–Na(3s) seule (écart < 10 eV), config (σ)², caractère ionique (Q22–Q23).
- **Problème 2 (griséoviridine)** : chiralité et règles CIP (Q24, 3R et 24S) ; époxydation de Prilezhaev (Q25) ; acétylures = bases fortes/nucléophiles, milieu anhydre sous N₂ (Q26), Grignard éthynylé alternatif (Q27) ; ouverture SN2 des époxydes côté moins encombré (Q29 : pent-4-yn-2-ol) ; RMN ¹H (déplacements, multiplicités, couplages) (Q31) ; protections/déprotections (TES, Boc) et activation du pont disulfure en thiosulfonate (Q34–Q39, Q41–Q42) ; réaction de Mitsunobu : moteur = Ph₃P=O (analogie Wittig), étape 4 = SN2 avec inversion (Q43), macrolactonisation (Q44) ; catalyse au palladium : étape 0 réduction Pd(II) → Pd(0), addition oxydante, insertion migratoire de CO, élimination réductrice (Q45–Q46) ; OM de CO : HO 3σ (donation sur C), BV $2\pi$ de caractère $\pi^\ast$ (rétro-donation), ordre de liaison 3 (Q48–Q50).
