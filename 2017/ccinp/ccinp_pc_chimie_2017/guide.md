# CCINP PC — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ffe0f2573c606bcd8ffecb5d3e1b75109a21c84d#diff-2e523cf0162d043d04803e70581a84513fd065ef22f65cfb4c3294bcea2f87dc) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2017 (jeudi 4 mai, 14 h–18 h, **calculatrices autorisées**, 4 h). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données regroupées en fin de sujet : constantes usuelles ($N_A$, $R$, $F$, $(RT/F)\ln 10 \approx 0{,}06\,\mathrm V$ à 298 K), énergies d'OA, températures de fusion (dont le mélange CaCl₂–NaCl à $x_{\mathrm{NaCl}}=0{,}48$ qui fond à 500 °C), masses molaires et masse volumique de l'eau, conductivités de NaCl selon l'état physique, enthalpies et capacités thermiques standard, $K_e$, potentiels standard, caractéristiques de la phénolphtaléine, pKa usuels, tables RMN ¹H (δ et J).

**Découpage et notions mobilisées** :

- **Problème 1 — Le sodium (Q1–Q23)** : structure électronique et noyau ; radioactivité (loi de décroissance, demi-vie, dilution du ²⁴Na pour mesurer un volume sanguin) ; cristal cubique centré et masse volumique ; réaction Na/eau (potentiels standard, constante d'équilibre, bilan thermique à P constante) ; stockage ; électrolyse du NaCl fondu (cellule Downs, conductivités, diagramme binaire NaCl–CaCl₂, tension minimale) ; accumulateur soufre–sodium (diagramme E–pH du soufre, fem = fem°, Gibbs-Helmholtz, masses actives) ; diagramme d'OM de NaH.
- **Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine (Q24–Q50)** : stéréochimie (chiralité, règles CIP) ; chimie organique (époxydation, acétylures et Grignard, ouverture d'époxyde, RMN ¹H, lavages/séchage/rendement, stéréosélectivité, silylation TES, protection Boc, activation du pont disulfure en thiosulfonate, déprotection acide hétérogène, réaction de Mitsunobu et macrolactonisation) ; catalyse au palladium (aminocarbonylation, cycle catalytique, liaison Pd–CO par les OM frontalières).

**Difficulté et gestion du temps** : 4 h pour 50 questions (~5 min/question en moyenne) ; les deux problèmes sont indépendants, on peut les aborder dans l'ordre. Questions « rapportant vite » : Q1–Q6, Q8–Q9, Q12–Q13, Q15–Q17, Q25–Q26, Q29, Q31–Q32, Q35, Q40, Q45–Q46, Q48–Q50. Questions plus délicates : Q7 (bilan thermique avec $C_p$ des ions), Q11 (diagramme binaire), Q19 (Gibbs-Helmholtz), Q36–Q38 (mécanismes), Q43 (mécanisme de Mitsunobu).

## Problème 1 — Le sodium

**Rappel de cours — atome et noyau.** Configuration électronique : remplir les sous-couches par énergie croissante (1s, 2s, 2p, 3s…), Z électrons pour l'atome neutre. Noyau $^{A}_{Z}X$ : Z protons, N = A − Z neutrons. Radioactivité : loi du premier ordre $N(t) = N_0 e^{-kt}$, demi-vie $T = \ln2/k$ ; la dilution d'un traceur radioactif se corrige par le facteur de décroissance $2^{-t/T}$.

**Rappel de cours — thermochimie et électrochimie.** À P constante, si seul le travail des forces de pression intervient, $Q_P = \Delta H$ ; bilan adiabatique : $\Delta H_{\text{réaction}} + C_P^{\text{milieu}}\,\Delta T = 0$.

Pour une pile, $E = E_{\text{cathode}} - E_{\text{anode}}$, $\Delta_r G^\circ = -nFE^\circ$, $\log K \simeq nE^\circ/(0{,}06\,\mathrm V)$ à 298 K.

Couple de l'eau à pH 14 : $E^\circ(\mathrm{H_2O/H_2}) = E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{F}\ln K_e$. Capacité d'un accumulateur : $Q = n_e F$.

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
> Quelle fraction de noyaux reste-t-il au bout d'une demi-vie ?

> [!INDICATION]
> Pour le choix du traceur : comparer les demi-vies (15 h contre 2,6 ans) et la conséquence sur l'irradiation du patient et la durée de validité de la mesure.

#### Solution
**Demi-vie** t₁/₂ : durée au bout de laquelle la moitié des noyaux d'un radionucléide initialement présents se sont désintégrés.

La demi-vie de ²⁴Na (15 h) permet encore la mesure à 6 h, avec $2^{-6/15}\simeq 76\,\%$ des noyaux initiaux. À activité initiale égale et en l'absence d'élimination biologique, son activité décroît ensuite bien plus vite que celle de ²²Na (demi-vie de 2,6 ans), ce qui limite la durée d'irradiation.

### Q3
> [!INDICATION]
> Écrire les équations de désintégration en conservant Z et A : le positon a Z = +1, l'électron Z = −1.

> [!INDICATION]
> Partir d'une probabilité de désintégration constante par unité de temps. Intégrer la loi obtenue, puis appliquer la définition de la demi-vie.

#### Solution
Émetteur β⁺ (²²Na) :

$$\mathrm{^{22}_{11}Na \rightarrow ^{22}_{10}Ne + ^{0}_{+1}e + \nu}$$

Émetteur β⁻ (²⁴Na) :

$$\mathrm{^{24}_{11}Na \rightarrow ^{24}_{12}Mg + ^{0}_{-1}e + \bar{\nu}}$$

Loi de vitesse du premier ordre :

$$\frac{dN}{dt} = -k\,N$$

par intégration :

$$N(t) = N_0\,e^{-kt}$$

En posant $N(T)=N_0/2$, on obtient $e^{-kT}=1/2$, d'où

$$\boxed{T = \frac{\ln 2}{k}}$$

### Q4
> [!INDICATION]
> Il s'agit d'une dilution. Déduire la concentration sanguine du prélèvement, puis tenir compte de la décroissance du traceur entre l'injection et la mesure.

> [!INDICATION]
> Comparer au volume sanguin moyen annoncé (75 mL/kg pour 80 kg).

#### Solution
Quantité injectée : $n_0 = C_0 V_0 = 1{,}0\times10^{-3} \times 10\times10^{-3} = 1{,}0\times10^{-5}$ mol.

Restant à t = 6 h (T = 15 h, élimination biologique négligée) :

$$n(6\,\mathrm{h}) = n_0\,2^{-6/15} = 1{,}0\times10^{-5}\times0{,}758 \approx 7{,}6\times10^{-6}\,\mathrm{mol}$$

Concentration mesurée : $C = \dfrac{1{,}5\times10^{-8}}{10\times10^{-3}} = 1{,}5\times10^{-6}$ mol/L.

On néglige les 10 mL injectés devant le volume sanguin. Après répartition uniforme du traceur, on obtient

$$\boxed{V_{\mathrm{sang}} = \frac{n(6\,\mathrm{h})}{C} = \frac{7{,}6\times10^{-6}}{1{,}5\times10^{-6}} \approx 5{,}1\,\mathrm{L}}$$

Commentaire : la valeur moyenne pour 80 kg est 75 mL/kg × 80 kg = 6,0 L ; la valeur mesurée (≈ 5 L) est du même ordre, légèrement inférieure — la dilution est cohérente (sans correction de décroissance, on trouverait 6,7 L).

> [!PIEGE]
> Oublier la décroissance radioactive du ²⁴Na pendant les 6 h (facteur $2^{-6/15} \approx 0{,}76$) fausse le résultat d'environ 30 %.

### Q5
> [!INDICATION]
> Comparer la masse d'une maille à celle du même volume d'eau. Sur quelle diagonale les atomes de la maille cubique centrée se touchent-ils ?

#### Solution
Les huit sommets partagés et le centre apportent $8\times\tfrac18+1=2$ atomes par maille. Les atomes se touchent le long d'une grande diagonale du cube, d'où $a\sqrt{3}=4R_{\mathrm{Na}}$.

$$a=\frac{4R_{\mathrm{Na}}}{\sqrt{3}}\approx 430\,\mathrm{pm}=4{,}30\times10^{-8}\,\mathrm{cm}$$

$$\rho_{\mathrm{Na}} = \frac{2\,M_{\mathrm{Na}}/N_A}{a^3} = \frac{2\times23/(6{,}02\times10^{23})}{(4{,}30\times10^{-8})^3}\,\mathrm{g\,cm^{-3}}$$

$$\boxed{\rho_{\mathrm{Na}} \approx 0{,}96\,\mathrm{g\,cm^{-3}} < 1{,}0\,\mathrm{g\,cm^{-3}}}$$

Le sodium flotte sur l'eau.

> [!METHODE]
> La masse volumique d'un cristal cubique est $\rho=ZM/(N_A a^3)$, où $Z$ désigne le nombre d'atomes par maille pour ce métal. La relation entre $a$ et le rayon dépend du type de maille.

### Q6
> [!INDICATION]
> Écrire les demi-équations puis le bilan avec l'eau. Le couple de l'eau en milieu basique s'obtient à partir de $E^\circ(\mathrm{H^+/H_2}) = 0$ et de $K_e = 10^{-14}$.

> [!INDICATION]
> Relier la constante d'équilibre à la différence des potentiels standard via l'enthalpie libre standard de réaction.

#### Solution
$$\mathrm{2\,Na_{(s)} + 2\,H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)} + H_{2(g)}}$$

À pH 14 : $E^\circ(\mathrm{H_2O/H_2}) = 0 + \frac{RT}{F}\ln K_e \approx -0{,}06\times14 = -0{,}84$ V.

Le bilan échange deux électrons. On a donc $n=2$ et

$$E^\circ_{\mathrm{pile}} = -0{,}84\,\mathrm V - (-2{,}71\,\mathrm V) = 1{,}87\,\mathrm{V}.$$

En identifiant $-RT\ln K$ et $-nFE^\circ_{\mathrm{pile}}$, avec l'approximation fournie $(RT/F)\ln 10\simeq 0{,}06\,\mathrm V$, on obtient

$$\log_{10} K \simeq \frac{2\times1{,}87}{0{,}06} \simeq 62{,}3.$$

$$\boxed{K \simeq 2\times10^{62} \gg 1}$$

La réaction est **quantitative (totale)**.

### Q7
> [!INDICATION]
> Quel bilan énergétique s'écrit simplement à pression constante ? Partir des grandeurs standard de formation fournies.

> [!INDICATION]
> Pour majorer la température, envisager une évolution sans perte thermique et recenser toutes les espèces présentes à la fin.

#### Solution
Pour $\mathrm{Na + H_2O \rightarrow Na^+ + HO^- + \tfrac12 H_2}$ :

$$\Delta_r H^\circ = (-240) + (-230) + 0 - (-290) = -180\,\mathrm{kJ\,mol^{-1}}$$

n(Na) = 0,230/23 = 1,0×10⁻² mol :

$$
\begin{aligned}
\Delta H_{\text{réaction},298}&=n\,\Delta_r H^\circ \\
&=0{,}010\times(-180)\,\mathrm{kJ} \\
&=\boxed{-1{,}8\,\mathrm{kJ}}
\end{aligned}
$$

La réaction est **exothermique**. Pour obtenir la température maximale, on suppose la transformation totale, adiabatique et à pression constante, sans autre travail que celui des forces de pression. On néglige le récipient et la vaporisation, et on prend les capacités thermiques constantes. La variation d'enthalpie **totale** est nulle. On décompose le bilan en une réaction à 298 K et un échauffement du milieu final (eau restante, ions, dihydrogène).

$$0=\Delta H_{\text{réaction},298}+C_P^{\mathrm{milieu}}(T_{\max}-298\,\mathrm K)$$

$$C_P^{\mathrm{milieu}} \approx (100/18-0{,}01)\times80 + 0{,}01\times50 + 0{,}01\times(-150) + 0{,}005\times30 \approx 443\,\mathrm{J\,K^{-1}}$$

$$\Delta T=-\frac{\Delta H_{\text{réaction},298}}{C_P^{\mathrm{milieu}}} \simeq \frac{1800}{443}\,\mathrm K\approx 4{,}1\,\mathrm{K}$$

$$\boxed{T_{\max} \approx 302\,\mathrm{K}\ (\approx 29\,^\circ\mathrm{C})}$$

L'élévation moyenne d'environ 4 K reste modeste. Elle ne décrit pas l'échauffement local au contact du métal, où le dihydrogène dégagé peut s'enflammer.

> [!PIEGE]
> Respecter le signe de la capacité thermique molaire standard donnée pour HO⁻ ($-150\,\mathrm{J\,K^{-1}\,mol^{-1}}$) et retrancher les 0,01 mol d'eau consommées.

### Q8
> [!INDICATION]
> Chercher la formule électriquement neutre associant les ions sodium et oxyde. Écrire ensuite l'action du dioxygène sur le métal.

> [!INDICATION]
> Comparer le pH de la solution obtenue au domaine de virage de la phénolphtaléine.

#### Solution
Oxyde : $\boxed{\mathrm{Na_2O}}$. Formation : $\mathrm{4\,Na_{(s)} + O_{2(g)} \rightarrow 2\,Na_2O_{(s)}}$.

Dissolution : $\mathrm{Na_2O_{(s)} + H_2O_{(l)} \rightarrow 2\,Na^+_{(aq)} + 2\,HO^-_{(aq)}}$.

Les ions hydroxyde rendent la solution basique. Le rose fuchsia observé indique que la forme basique de la phénolphtaléine prédomine, en accord avec sa zone de virage de pH 8,2 à 10,0.

### Q9
> [!INDICATION]
> Quels constituants de l'air faut-il empêcher d'atteindre le métal ?

#### Solution
Conserver le sodium métallique **sous huile de paraffine** (huile minérale / hydrocarbure anhydre), à l'abri de l'air et de l'humidité, éventuellement sous atmosphère inerte (argon).

### Q10
> [!INDICATION]
> Utiliser les conductivités données selon l'état physique et, pour la solution aqueuse, comparer les potentiels de réduction de l'eau et de Na⁺.

#### Solution
- **Solide**. Sa conductivité très faible (10⁻¹⁶ à 10⁻² S/cm) rend l'électrolyse impraticable à l'échelle industrielle.
- **Solution aqueuse** : non — l'eau est réduite avant Na⁺ ($E(\mathrm{H_2O/H_2}) \approx -0{,}84$ V à pH 14 ≫ −2,71 V) : on obtiendrait H₂ ; et Na formé réagirait avec l'eau.
- **Liquide fondu** : oui (σ ≈ 10⁻¹–10³ S/cm) ; il faut T > 800 °C, d'où l'ajout de CaCl₂/BaCl₂ pour travailler vers 600 °C.

### Q11
> [!INDICATION]
> Placer les températures de fusion des deux sels purs et du mélange indiqué dans les données. Quel type de diagramme obtient-on si les solides sont non miscibles ?

> [!INDICATION]
> À 600 °C, chercher un point situé au-dessus du liquidus.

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

Domaines : au-dessus du liquidus, **L seul** ; entre liquidus et 500 °C : **L + NaCl(s)** (x > 0,48) ou **L + CaCl₂(s)** (x < 0,48) ; sous 500 °C pour un mélange : **NaCl(s) + CaCl₂(s)**.

Le point P à $x=0{,}48$ et $T=600\,^\circ\mathrm C$ se situe au-dessus du liquidus à 500 °C. Le mélange forme donc **une seule phase liquide**, alors que le chlorure de sodium pur ne fond qu'à 800 °C.

> [!METHODE]
> Tracer les deux branches du liquidus et l'isotherme de l'eutectique. L'abscisse d'un point représente la composition globale du mélange. Dans un domaine biphasé, lire les compositions des phases aux deux extrémités de l'horizontale passant par ce point.

### Q12
> [!INDICATION]
> Identifier l'ion du bain qui peut s'oxyder en un gaz verdâtre. Distinguer les réactions à l'anode et à la cathode.

#### Solution
Gaz anodique : $\boxed{\mathrm{Cl_{2(g)}}}$.

$$
\begin{aligned}
\text{Cathode}\quad &\mathrm{Na^+ + e^- \rightarrow Na_{(l)}}\\
\text{Anode}\quad &\mathrm{2\,Cl^- \rightarrow Cl_{2(g)} + 2\,e^-}
\end{aligned}
$$

$$\mathrm{Bilan :\ 2\,NaCl_{(l)} \rightarrow 2\,Na_{(l)} + Cl_{2(g)}}$$

### Q13
> [!INDICATION]
> Tension minimale théorique = différence des potentiels standard des deux couples mis en jeu (Cl₂/Cl⁻ et Na⁺/Na).

> [!INDICATION]
> Reprendre la conclusion de Q10. Le milieu, la température et le courant sont-ils les mêmes pour le calcul et pour la cellule industrielle ?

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
> [!INDICATION]
> Le bain contient CaCl₂ (et BaCl₂) : comparer E°(Ca²⁺/Ca) et E°(Ba²⁺/Ba) à E°(Na⁺/Na) — que se passe-t-il à la cathode ?

#### Solution
Les impuretés métalliques attendues sont le **calcium** et, éventuellement, le **baryum**, issus d'une réduction concurrente des cations du bain. Les potentiels standard aqueux de Ca²⁺/Ca (−2,87 V) et Ba²⁺/Ba (−2,91 V) sont proches de celui de Na⁺/Na (−2,71 V). Ces valeurs suggèrent une codéposition possible, sans en fixer les proportions dans le bain fondu.

### Q15
> [!INDICATION]
> Classer les espèces selon le degré d'oxydation du soufre puis, pour chaque degré, selon leur protonation.

> [!INDICATION]
> Comparer la frontière S/H₂S à la droite du couple O₂/H₂O au même pH.

#### Solution
Attribution : **A** = HSO₄⁻, **F** = SO₄²⁻, **B** = S(s), **C** = H₂S, **D** = HS⁻, **E** = S²⁻.

À pH fixé, le degré d'oxydation du soufre augmente avec le potentiel, de −II à 0 puis à +VI lorsqu'on traverse le domaine B. À degré d'oxydation constant, les formes les plus protonées sont à gauche.

En milieu acide, on peut passer de C à B. La droite en pointillé du couple O₂/H₂O se trouve au-dessus de la frontière S/H₂S au même pH. Le dioxygène peut donc oxyder H₂S selon

$$\mathrm{2\,H_2S+O_2\longrightarrow 2\,S_{(s)}+2\,H_2O}.$$

Le soufre solide peut s'accumuler si l'oxydation reste partielle, par exemple lorsque l'apport de dioxygène est limité. À potentiel plus élevé, les espèces de degré +VI sont stables.

> [!PIEGE]
> Franchir la frontière S/H₂S ne garantit pas que l'oxydation s'arrête au soufre. Examiner aussi la limite supérieure du domaine B.

### Q16
> [!INDICATION]
> À quel pH le domaine B disparaît-il ? Repérer ensuite le changement d'espèce réduite le long de la frontière avec F et équilibrer chaque bilan en milieu basique.

#### Solution
Le domaine B du soufre solide disparaît vers pH 7,5 (figure 14). Au-delà, le soufre de degré 0 subit une **dismutation** en soufre de degrés −II et +VI. L'oxydation en sulfate libère six électrons.

$$\mathrm{S+8\,HO^-\longrightarrow SO_4^{2-}+4\,H_2O+6\,e^-}$$

On lui associe trois fois la demi-équation de réduction. Pour $7{,}5<\mathrm{pH}<12{,}9$ (domaines D et F), on utilise $\mathrm{S+H_2O+2\,e^-\longrightarrow HS^-+HO^-}$, d'où

$$\boxed{\mathrm{4\,S_{(s)}+5\,HO^-_{(aq)}\longrightarrow 3\,HS^-_{(aq)}+{SO_4^{2-}}_{(aq)}+H_2O_{(l)}}}.$$

Pour $\mathrm{pH}>12{,}9$ (domaines E et F), la réduction s'écrit $\mathrm{S+2\,e^-\longrightarrow S^{2-}}$. On obtient

$$\boxed{\mathrm{4\,S_{(s)} + 8\,HO^-_{(aq)} \longrightarrow 3\,S^{2-}_{(aq)} + {SO_4^{2-}}_{(aq)} + 4\,H_2O_{(l)}}}.$$

### Q17
> [!INDICATION]
> Compter les électrons de valence, les répartir sur une chaîne S–S–S et calculer les charges formelles.

> [!INDICATION]
> Pour appliquer la méthode VSEPR, distinguer les directions de liaison des doublets libres du soufre central.

#### Solution
Les 20 électrons de valence forment deux liaisons simples et huit doublets libres.

$$\left[\,{:}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{-}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{-}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm S}}{:}\,\right]^{2-}$$

Chaque soufre terminal porte trois doublets libres et une charge formelle −1. Le soufre central, neutre, possède deux doublets liants et deux doublets libres. La géométrie AX₂E₂ est **coudée**.

### Q18
> [!INDICATION]
> En décharge, Na est oxydé (anode) et S réduit en S₃²⁻ (cathode) : écrire les demi-équations et le bilan.

> [!INDICATION]
> Distinguer les porteurs de charge du fil et ceux de la paroi. Quel déplacement assure l'électroneutralité dans chaque compartiment ?

#### Solution
Deux atomes de sodium cèdent les deux électrons nécessaires pour réduire trois atomes de soufre en un ion trisulfure. Avec les deux ions Na⁺, il précipite sous forme de trisulfure de sodium.

$$\boxed{\mathrm{2\,Na_{(l)} + 3\,S_{(l)} \rightarrow {Na_2S_3}_{(s)}}}$$

```text
                   e⁻ →  circuit extérieur
           ┌────────────────────────────────────┐
    (2) Na(l)  (−)       │ alumine │       (+) S(l)  (1)
         anode           │  Na⁺ →  │         cathode
```

Schéma : e⁻ circulent dans le fil de la borne − (Na, anode) vers la borne + (S, cathode) ; Na⁺ migrent à travers l'alumine de (2) vers (1).

### Q19
> [!INDICATION]
> Écrire le quotient de réaction du bilan de Q18 en tenant compte de l'état physique et de la miscibilité des espèces.

> [!INDICATION]
> Relier la fem à l'enthalpie libre de réaction. Quelle grandeur thermodynamique tire-t-on de sa dérivée par rapport à la température ?

#### Solution
Na(l), S(l) et Na₂S₃(s) forment des phases condensées pures d'activité unité. Le quotient de réaction vaut 1. Pour $n=2$ électrons échangés, la relation de Nernst donne

$$E=E^\circ-\frac{RT}{2F}\ln 1=E^\circ.$$

La fem à vide de 1,79 V à 350 °C donne donc

$$\Delta_r G^\circ = -2\times9{,}65\times10^{4}\times1{,}79 \approx -3{,}45\times10^{5}\,\mathrm{J\,mol^{-1}}$$

À pression fixée, $\Delta_r S^\circ=-\mathrm d\Delta_r G^\circ/\mathrm dT$. En dérivant $\Delta_r G^\circ=-nFE^\circ$ et en utilisant la pente de $-0{,}90\,\mathrm{mV\,K^{-1}}$, on obtient

$$\Delta_r S^\circ = nF\frac{dE^\circ}{dT} = 2\times9{,}65\times10^{4}\times(-0{,}90\times10^{-3}) \approx -174\,\mathrm{J\,K^{-1}\,mol^{-1}}$$

À 623 K, les réactifs sont les éléments dans leurs états standard de référence et le bilan forme une mole de Na₂S₃. On utilise donc $\Delta_f H^\circ=\Delta_r H^\circ=\Delta_r G^\circ+T\Delta_r S^\circ$.

$$\Delta_f H^\circ(\mathrm{Na_2S_3})\simeq (-345{,}47-623\times0{,}1737)\,\mathrm{kJ\,mol^{-1}} \approx \boxed{-454\,\mathrm{kJ\,mol^{-1}}}$$

> [!METHODE]
> Pour exploiter une mesure de fem à différentes températures, dériver $\Delta_r G^\circ=-nFE^\circ$ pour obtenir $\Delta_r S^\circ=nF\,\mathrm dE^\circ/\mathrm dT$. En déduire $\Delta_r H^\circ=\Delta_r G^\circ+T\Delta_r S^\circ$.

### Q20
> [!INDICATION]
> Convertir la capacité en coulombs, puis en moles d'électrons avec $Q=n_e F$. Relier $n_e$ aux quantités de Na et de S grâce au bilan de décharge.

#### Solution
$Q = 240\times3600 = 8{,}64\times10^{5}$ C, d'où $n_e = Q/F = \dfrac{8{,}64\times10^{5}}{9{,}65\times10^{4}} \approx 8{,}95$ mol.

Bilan n = 2 : $n_{\mathrm{Na}} = n_e$, $n_{\mathrm{S}} = \frac32 n_e$ :

$$
\begin{aligned}
m_{\mathrm{Na}} &= n_e M_{\mathrm{Na}}\approx \boxed{206\,\mathrm{g}}\\
m_{\mathrm{S}} &= \tfrac32 n_e M_{\mathrm S}\approx\boxed{430\,\mathrm{g}}
\end{aligned}
$$

Commentaire : matières actives ≈ 0,64 kg < masse totale 1,75 kg (boîtier, paroi d'alumine, collecteurs et éventuel excès de réactifs) — cohérent ; densité d'énergie ≈ 226 Wh/kg.

### Q21
> [!INDICATION]
> NaH est ionique : quel ion porte la charge négative ? Comparer les électronégativités pour la polarité.

> [!INDICATION]
> Comparer les acidités du dihydrogène et de différents donneurs de proton à l'aide du tableau des constantes d'acidité.

#### Solution
Lewis : $\mathrm{Na^+\;[H:]^-}$ ; polarité $\mathrm{Na^{\delta+}-H^{\delta-}}$ (χ(H) > χ(Na)).

Réactif : l'eau — $\mathrm{NaH + H_2O \rightarrow NaOH + H_2\uparrow}$. Exemple organique : $\mathrm{ROH + NaH \rightarrow RO^-Na^+ + H_2}$ (alcoolate, synthèse de Williamson).

### Q22
> [!INDICATION]
> Comparer les symétries par rapport à Oz, puis appliquer le seuil de 10 eV à l'aide des énergies données.

> [!INDICATION]
> Chaque interaction donne une OM liante et une OM antiliante ; les OA non impliquées restent non liantes. Placer les niveaux sur un diagramme.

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
> [!INDICATION]
> Deux électrons de valence (H 1s¹ + Na 3s¹) à placer dans les OM du diagramme de Q22.

> [!INDICATION]
> À quelle OA le niveau liant est-il le plus proche en énergie ? En déduire où se concentre la densité électronique.

#### Solution
Configuration : $(\sigma)^2$, ordre de liaison 1. L'OM σ étant surtout sur H, la paire est localisée sur H → liaison polarisée $\mathrm{Na^{\delta+}-H^{\delta-}}$, caractère **ionique** Na⁺H⁻.

#### Compléments de cours — Problème 1 (thermochimie, électrochimie, diagrammes, OM)

**Masse volumique d'un cristal.** En maille cubique centrée (cc), le contact atomique a lieu sur la diagonale du cube : $a\sqrt{3} = 4R$, et la maille contient Z = 2 atomes. La masse volumique vaut $\rho = ZM/(N_A a^3)$ (Q5 : ρ(Na) ≈ 0,96 g/cm³, d'où la flottaison sur l'eau).

**Réaction redox et constante d'équilibre.** Pour une pile de f.é.m. standard $E^\circ$ échangeant n électrons, $\Delta_r G^\circ = -nFE^\circ$ et, à 298 K, $\log K = \dfrac{nE^\circ}{RT\ln 10/F} \approx \dfrac{nE^\circ}{0{,}06\,\mathrm{V}}$ (Q6). Le couple de l'eau en milieu basique se ramène au couple H⁺/H₂ par $K_e$ : $E^\circ(\mathrm{H_2O/H_2}) = E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{F}\ln K_e$ (pH 14 → ≈ −0,84 V). Conséquence pratique (Q10, Q13) : en solution aqueuse, la réduction de l'eau (≈ −0,84 V à pH 14) est thermodynamiquement favorisée par rapport à celle de Na⁺ (−2,71 V) — d'où l'électrolyse du sel fondu.

**Bilan thermique à pression constante.** À pression constante, si le seul travail est celui des forces de pression, la chaleur échangée vaut la variation d'enthalpie : $Q_P = \Delta H$. Pour un système adiabatique siège d'une réaction totale, $\Delta H_{\text{réaction}} + C_P^{\text{milieu final}}\,\Delta T = 0$ (Q7). On assemble la capacité thermique de **tout** le milieu final (eau restante, ions, gaz formé) à partir des $C_P$ molaires données — attention aux signes (ici $C_P(\mathrm{HO^-})$ est négative).

**Diagramme binaire solide–liquide à eutectique.** Pour deux solides non miscibles sans composé défini, avec miscibilité totale à l'état liquide, les branches du liquidus partent des températures de fusion des corps purs et se rejoignent en E. Le solidus des mélanges est l'isotherme de l'eutectique. Au-dessus du liquidus le liquide est homogène. Entre liquidus et solidus, il coexiste avec le solide pur en excès. Sous le solidus les deux solides coexistent (Q11).

**Pile et accumulateur.** Fem à vide E ; si toutes les espèces sont des corps purs condensés, les activités valent 1 et E = E° (Q19). Relations de Gibbs-Helmholtz appliquées à la pile : $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,\dfrac{dE^\circ}{dT}$, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$. Capacité : $Q = n_e F$ (Q20 : 240 A·h → 8,95 mol d'électrons, puis masses via le bilan de la réaction de décharge).

**Diagramme E–pH.** Les frontières verticales correspondent ici aux équilibres acido-basiques. Une frontière rédox dépend du pH si la demi-équation fait intervenir des protons. À pH fixé, l'espèce oxydée prédomine sur l'espèce réduite au-dessus de leur frontière. Pour prévoir la formation de S(s), il faut aussi repérer la limite supérieure de son domaine et sa disparition à pH voisin de 7,5 (Q15–Q16).

**Orbitales moléculaires d'une diatomique hétéronucléaire (NaH).** Règle pratique de l'énoncé : deux OA d'écart énergétique supérieur à 10 eV n'interagissent pas. Seules H(1s) et Na(3s) (écart 8,4 eV) forment $\sigma$ et $\sigma^\ast$ ; Na(3p) reste non liant. Dans une OM liante, l'OA la plus basse domine : la paire de (σ)² est surtout sur H → caractère ionique Na⁺H⁻ (Q22–Q23).

## Problème 2 — Synthèse du fragment Nord-Est de la griséoviridine

**Rappel de cours — stéréochimie.** Une molécule est chirale si elle n'est pas superposable à son image dans un miroir ; un carbone porteur de 4 substituants différents est un centre stéréogène. Règles de Cahn-Ingold-Prelog (CIP) : priorités par numéro atomique décroissant (O > N > C > H), départage des ex æquo au rang suivant ; substituant 4 à l'arrière ; 1→2→3 horaire = R, antihoraire = S.

**Rappel de cours — réactivité.** Avec un nucléophile fort en milieu basique, l'ouverture d'un époxyde dissymétrique suit généralement un mécanisme SN2 du côté le moins encombré. Un carbanion (acétylure RC≡C⁻, pKa de RC≡CH ≈ 25) est base forte et nucléophile : milieu anhydre, aprotique, sous gaz inerte. Un alcool (pKa 16–19) est un acide plus fort qu'un alcyne terminal : protéger l'OH (éther silylé TES) avant d'employer MeLi si l'on veut déprotoner l'alcyne. Réaction de Mitsunobu : activation de l'alcool par Ph₃P/DEAD, attaque du carboxylate en SN2 (inversion), moteur = formation de Ph₃P=O (analogie Wittig). Catalyse au Pd : addition oxydante, insertion migratoire, élimination réductrice.

### Q24
> [!INDICATION]
> Chercher si un autre centre pourrait se superposer à C3 après réflexion dans un miroir.

> [!INDICATION]
> Appliquer les règles CIP. Pour départager deux carbones, comparer les atomes du rang suivant en comptant les liaisons multiples. Vérifier la position de H avant de conclure.

#### Solution
La griséoviridine est **chirale**. Son image dans un miroir inverse notamment la configuration de C3. Aucun autre carbone asymétrique n'a le même environnement que C3 et ne peut lui être superposé pour compenser cette inversion.

- **C3**. Les priorités sont $\mathrm{O}>\mathrm{CH_2}$ du cycle $>\mathrm{CH_3}>\mathrm H$, car le carbone du cycle porte ensuite (C, H, H) et celui du méthyle (H, H, H). Sur la figure 1, le parcours 1 → 2 → 3 est antihoraire. Le méthyle est en arrière et H en avant, donc on inverse la lecture. **C3 est R**.
- **C24**. L'azote est prioritaire et H est dernier. Le carbone du groupe $\mathrm{CH_2{-}S}$ présente (S, H, H), qui l'emporte sur (O, O, O) pour le carbone carbonylé C1. Le parcours N → CH₂ → C1 est antihoraire, avec H en arrière puisque la liaison vers N est en avant. **C24 est S**.

$$\boxed{(3R,24S)}$$

> [!PIEGE]
> La présence de plusieurs centres stéréogènes ne suffit pas à prouver la chiralité, comme le montrent les formes méso. À C24, le rang du soufre est décisif, même si le carbone carbonylé est lié à plusieurs oxygènes.

### Q25
> [!INDICATION]
> Quel alcène a le squelette carboné de 5 ? Comparer ses deux faces vis-à-vis d'un réactif achiral.

#### Solution
On réalise l'**époxydation du propène** par un peracide achiral, par exemple l'acide méta-chloroperbenzoïque.

$$\mathrm{CH_3{-}CH{=}CH_2 + RCO_3H \longrightarrow C_3H_6O\ (5) + RCO_2H}$$

```text
        O
       ╱ ╲
     CH₂─CH─CH₃     (5)
```

Les deux faces du propène plan sont équivalentes vis-à-vis du peracide achiral. Leur attaque donne en proportions égales les deux énantiomères de **5**, donc un mélange **racémique**.

### Q26
> [!INDICATION]
> Examiner la polarisation de la liaison carbone–lithium et chercher le pKa de l'acide conjugué dans les données.

> [!INDICATION]
> Quels constituants de l'air pourraient réagir avec l'acétylure ?

#### Solution
L'acétylure de lithium est un **carbanion : base forte et nucléophile** (pKa de HC≡CH ≈ 25). L'atmosphère de diazote exclut H₂O (protonation), CO₂ (carboxylation) et O₂ (oxydation) : milieu anhydre et inerte requis.

### Q27
> [!INDICATION]
> Chercher, en dehors de la famille des alcalins, un métal donnant une liaison carbone–métal fortement polarisée. Comment substituer ce métal au proton acide de l'acétylène ?

#### Solution
Le bromure d'éthynylmagnésium $\mathrm{HC{\equiv}C{-}MgBr}$ possède un carbone nucléophile et basique grâce à la polarisation de la liaison C–Mg. On l'obtient dans le THF anhydre en faisant réagir un organomagnésien sur l'acétylène en excès, pour favoriser la monodéprotonation. L'éthane formé est un acide bien plus faible que l'acétylène.

$$\mathrm{HC\equiv CH + CH_3CH_2MgBr \xrightarrow{THF} HC\equiv C-MgBr + CH_3CH_3\uparrow}$$

### Q28
> [!INDICATION]
> Quels rôles joue un solvant polaire aprotique (ε élevée) dans une SN2 impliquant un sel de lithium ?

#### Solution
Le DMSO, $\mathrm{(CH_3)_2SO}$, est **polaire et aprotique**. L'oxygène du groupe S–O solvate le cation Li⁺, ce qui facilite la dissociation des paires d'ions de la fraction dissoute du complexe. Le protocole décrit une suspension. Le DMSO dissout aussi l'époxyde organique. Sans groupe O–H ou N–H, il ne protone pas l'acétylure dans ces conditions et le solvate peu par liaison hydrogène. L'anion reste donc nucléophile.

### Q29
> [!INDICATION]
> Comparer l'encombrement des deux carbones du cycle à trois atomes. Suivre le doublet de la liaison qui se rompt puis identifier le rôle du chlorure d'ammonium.

#### Solution
$$\boxed{\mathrm{HC\equiv C-CH_2-CH(OH)-CH_3}\ \text{(pent-4-yn-2-ol)}}$$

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

> [!METHODE]
> Avec un nucléophile fort en milieu basique, l'ouverture d'un époxyde dissymétrique suit en général un mécanisme SN2 du côté le moins encombré.

### Q30
> [!INDICATION]
> À quoi servent les lavages acides (base organique à éliminer : l'éthylènediamine) et à la saumure ? Comment sécher une phase organique ?

#### Solution
Les lavages à l'acide chlorhydrique froid protonent l'éthylènediamine. Les ions ammonium ainsi formés et les sels de lithium passent en phase aqueuse. Les lavages aqueux extraient aussi le DMSO. Le lavage final à l'eau salée favorise le maintien de l'alcool en phase organique par relargage et contribue au préséchage de cette phase.

On sèche la phase organique sur **MgSO₄ anhydre** ou Na₂SO₄ anhydre, puis on filtre et on évapore le solvant. Le composé 6 peut être purifié par distillation sous pression réduite ou par chromatographie sur silice.

### Q31
> [!INDICATION]
> Relier chaque signal à un proton de HC≡C–CH₂–CH(OH)–CH₃ en utilisant les tables de δ et de J : intégration, multiplicité (nombre de voisins), déplacement.

> [!INDICATION]
> Rechercher un proton échangeable et consulter la table 3 pour repérer un couplage à quatre liaisons.

#### Solution
- **Ha** (1,26 ppm, doublet, 3H) = CH₃ (voisin CH) ;
- **Hb** (1,98 ppm, singulet large, 1H) = **OH** échangeable ;
- **Hc** (2,04 ppm, triplet, 1H) est le proton acétylénique **H–C≡C–** (1,8 à 3,1 ppm). Son couplage à quatre liaisons avec chacun des deux Hd est faible (1 à 3 Hz selon la table 3). Les deux constantes sont voisines, d'où un triplet apparent.
- **Hd** (2,29–2,39 ppm, multiplet, 2H) correspond au **CH₂** entre l'alcyne et CH(OH). Les deux protons de ce CH₂ ne sont pas équivalents. Remplacer l'un ou l'autre par du deutérium donnerait deux diastéréoisomères, car le carbone portant OH est déjà asymétrique. Ils se couplent entre eux et avec He et Hc, ce qui explique le multiplet.
- **He** (3,96 ppm, multiplet, 1H) est le proton de **CH(OH)**, déblindé par l'oxygène. Ses couplages avec les trois Ha et les deux Hd donnent un multiplet.

> [!METHODE]
> En RMN du proton, l'intégration est proportionnelle au nombre de protons. En couplage faible, $n$ voisins équivalents donnent $n+1$ raies. Des groupes de voisins présentant des constantes de couplage différentes peuvent donner des multiplets plus complexes.

### Q32
> [!INDICATION]
> Comparer les quantités introduites à la stœchiométrie de l'ouverture. Contrôler aussi la compatibilité de la masse annoncée avec la formule brute de 6.

#### Solution
L'ouverture consomme une mole d'acétylure par mole d'époxyde. Avec 0,17 mol d'acétylure pour 0,100 mol de **5**, l'acétylure est en excès (1,7 équivalent) et l'époxyde est limitant.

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
> [!INDICATION]
> Repérer le carbone de 5 sur lequel a lieu l'attaque. Suivre les quatre liaisons du carbone asymétrique et vérifier si les priorités CIP changent entre 5 et 4a.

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
> [!INDICATION]
> Comparer les doublets libres des deux azotes de l'imidazole. Lequel participe à la conjugaison du cycle ?

> [!INDICATION]
> Faire le bilan des atomes H et Cl entre l'alcool, TESCl et le produit protégé.

#### Solution
L'imidazole est basique grâce à son azote **pyridinique** (=N–). Son doublet libre, situé dans le plan du cycle, peut fixer un proton sans perturber le système conjugué. Le doublet de l'azote N–H participe, lui, à la délocalisation des électrons du cycle.

Lors de la silylation, l'imidazole sert de **base** en captant le proton cédé par l'alcool, ce qui neutralise le HCl formé globalement. Il peut aussi activer TESCl par attaque nucléophile sur le silicium et faciliter ainsi le transfert de TES à l'alcool.

### Q35
> [!INDICATION]
> Comparer le degré d'oxydation du soufre dans RSH et RSSR et équilibrer la demi-équation correspondante.

#### Solution
$$\mathrm{2\,RSH \rightarrow RSSR + 2\,H^+ + 2\,e^-}$$

**Oxydation** des thiols (DO de S : −II → −I), formation d'un **pont disulfure**.

### Q36
> [!INDICATION]
> Compter séparément les fonctions acides et les fonctions basiques de la cystine. Sous quelle forme se trouvent ces dernières dans le milieu réactionnel ?

> [!INDICATION]
> Pour chaque fonction carboxyle, suivre le doublet du méthanol puis rechercher le transfert de proton qui permet le départ de l'eau.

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
> [!INDICATION]
> Écrire le quotient de la réaction d'estérification et examiner l'effet des quantités initiales sur l'équilibre.

> [!INDICATION]
> Quel coproduit peut-on éliminer pendant le chauffage malgré la miscibilité de l'eau et du méthanol ?

#### Solution
L'estérification est réversible. On peut diminuer le quotient de réaction de deux façons.

1. **Employer un réactif en excès.** Chauffer à reflux la cystine avec les 2,2 équivalents d'APTS dans un large excès de méthanol sec, qui sert aussi de solvant.
2. **Retirer l'eau formée.** Effectuer l'estérification avec le même catalyseur en faisant passer le condensat du reflux sur un tamis moléculaire de 3 Å avant son retour au ballon. Le tamis retient l'eau et laisse revenir le méthanol.

### Q38
> [!INDICATION]
> Quel est le rôle de la triéthylamine sur 7b ? Traiter ensuite le dicarbonate comme un anhydride et suivre le devenir du groupe partant.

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

### Q39
> [!INDICATION]
> Comparer les deux fragments attachés au soufre de la cystéine dans 8 et dans le synthon 3.

> [!INDICATION]
> Écrire les anions qui partiraient lors de l'attaque de ce soufre et comparer leur stabilisation par mésomérie.

#### Solution
Dans **8**, l'attaque d'un nucléophile sur le pont disulfure libérerait un thiolate $\mathrm{RS^-}$. Dans le thiosulfonate **3**, le groupe attracteur $\mathrm{{-}SO_2Ph}$ favorise l'attaque sur le soufre lié à la chaîne de la cystéine.

$$\mathrm{Nu^- + R{-}S{-}SO_2Ph\longrightarrow R{-}S{-}Nu+PhSO_2^-}$$

La charge du **sulfinate** partant est délocalisée sur les deux oxygènes. Il est donc meilleur nucléofuge que le thiolate, ce qui explique l'activation électrophile du soufre.

### Q40
> [!INDICATION]
> Repérer le proton le plus acide de 4a. Quelle espèce obtient-on en transférant ce proton au groupe méthyle de MeLi ?

#### Solution
Le méthyllithium, base très forte, arrache le proton de l'alcyne terminal de 4a (pKa voisin de 25). Son acide conjugué, le **méthane** $\mathrm{CH_4}$, beaucoup moins acide, se dégage. La réaction est **acido-basique**.

$$\mathrm{RC\equiv CH + MeLi \rightarrow RC\equiv CLi + CH_4\uparrow}$$

L'acétylure formé attaque ensuite le soufre électrophile du synthon 3 (liaison S–C).

> [!PIEGE]
> Ne pas confondre avec une déprotonation de l'alcool : 4a est protégé (éther silylé), c'est bien l'alcyne terminal qui est déprotoné (voir Q42).

### Q41
> [!INDICATION]
> Où rétablir une double liaison dans le motif de la figure 8 ? Repérer aussi les positions des substituants du cycle aromatique.

> [!INDICATION]
> Quelle fonction de la résine fournit des protons ? Comment la séparer du milieu à la fin de la réaction ?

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

Rôle : catalyseur acide **hétérogène** (H⁺) pour l'hydrolyse de l'éther silylé de 2 en alcool 9 dans le méthanol. Intérêt : séparation par filtration, recyclable, pas de sels à éliminer.

### Q42
> [!INDICATION]
> Retrouver les trois groupes protecteurs à partir des figures 3, 6 et 7. Remonter de l'acide 11 au solide ionique 10.

> [!INDICATION]
> Comparer les pKa de ROH et de l'alcyne terminal. Quelle fonction doit-on ensuite retrouver pour refermer le cycle ?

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

6 → 4a (silylation TES) : indispensable car MeLi déprotonerait l'OH (pKa 16–19) avant l'alcyne (pKa 25) ; 2 → 9 (déprotection Amberlyst) : régénère l'alcool libre nécessaire à la macrolactonisation de Mitsunobu (Q44).

### Q43
> [!INDICATION]
> Écrire une forme mésomère du motif O=C–N=N du DEAD. Sur quel atome apparaît une charge positive ?

> [!INDICATION]
> Suivre les deux protons de l'hydroxy-acide et les doublets de la liaison P–N puis de la liaison C–O. Quelle réaction connue fournit le même sous-produit phosphoré ?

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

> [!METHODE]
> Réaction de Mitsunobu : retenir « activation de l'alcool par Ph₃P/DEAD + attaque du nucléophile en SN2 (inversion) + moteur Ph₃P=O ».

### Q44
> [!INDICATION]
> Reprendre la figure 9. Compter les atomes de l'anneau qui se ferme et appliquer le résultat stéréochimique de Q43 au seul carbone concerné.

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
> [!INDICATION]
> Additionner les étapes i à iv de la figure 12. Identifier les espèces qui disparaissent du bilan et la phase où s'effectue le cycle.

#### Solution
$$\mathrm{R'-I + CO + H_2N-CH_2-C\equiv CH + Et_3N \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH + Et_3NHI}$$

Le complexe de palladium, les substrats organiques et le CO dissous réagissent dans la même phase liquide. Il s'agit d'une **catalyse homogène**.

### Q46
> [!INDICATION]
> Distinguer le complexe introduit de celui qui se régénère à chaque tour. Déterminer les charges des ligands pour comparer les degrés d'oxydation.

> [!INDICATION]
> Nommer les étapes du cycle : i (R'–I sur Pd⁰), ii (CO), iv (retour à PdL₂ avec HI piégé par Et₃N).

#### Solution
Les phosphines sont neutres et chaque chlorure porte la charge −1. Le précurseur $\mathrm{PdCl_2(PPh_3)_2}$ contient donc Pd(II). À l'étape 0, il est réduit en $\mathrm{Pd(PPh_3)_2}$, le catalyseur au degré 0, soit **ΔDO = −2**.

- À l'étape i, la rupture de R'–I crée les liaisons Pd–R' et Pd–I. C'est une **addition oxydante** de Pd(0) à Pd(II).
- À l'étape ii, la coordination du CO puis son **insertion migratoire** dans la liaison Pd–R' donnent l'acyle sans changement du degré d'oxydation.
- À l'étape iv, l'**élimination réductrice** de HI ramène le palladium au degré 0. Et₃N piège HI sous forme d'iodure de triéthylammonium.

> [!METHODE]
> Reconnaître les étapes par les liaisons rompues et formées, puis vérifier la variation du degré d'oxydation du métal.

### Q47
> [!INDICATION]
> Repérer le carbone porteur de l'iode sur la figure 11. Distinguer le carbone apporté par CO de ceux de l'amine propargylique.

#### Solution
$$\boxed{\mathrm{13\ (R'-I) \rightarrow R'-C(=O)-NH-CH_2-C\equiv CH}}$$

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
> [!INDICATION]
> Comparer les charges nucléaires et l'effet d'écran pour deux atomes d'une même période.

> [!INDICATION]
> Quelles couches électroniques la figure 13 représente-t-elle ? Tenir compte de la dégénérescence des niveaux π.

#### Solution
Dans la deuxième période, la charge du noyau augmente de C (Z = 6) à O (Z = 8). Les électrons ajoutés sur la même couche n'écrantent que partiellement cette augmentation. Les électrons de valence de O sont donc plus liés et ses OA 2s et 2p plus basses en énergie.

Sur les 14 électrons de CO, quatre occupent les orbitales de cœur issues des OA 1s, absentes de la figure 13. On place donc $4+6=10$ électrons de valence sur ce diagramme, par énergie croissante. Le niveau $1\pi$ comporte deux OM dégénérées.

$$\boxed{(1\sigma)^2(2\sigma)^2(1\pi)^4(3\sigma)^2}$$

Les deux OM liantes $1\pi$ sont pleines et les deux antiliantes $2\pi$ sont vides, soit deux liaisons π. Pour le décompte formel des liaisons σ, on peut partir des couples d'OA 2s et $2p_z$ sans mélange s–p. La paire liante et la paire antiliante issues des 2s se compensent, tandis que la paire liante issue des $2p_z$ ajoute une liaison. Le mélange des OA de symétrie σ modifie la forme des OM sans changer ce bilan de trois niveaux σ occupés sur quatre.

$$\boxed{\text{Ordre de liaison}=\frac{8-2}{2}=3}$$

### Q49
> [!INDICATION]
> À partir de l'ordre de liaison, compléter les octets puis calculer les charges formelles.

> [!INDICATION]
> Quel est le meilleur site donneur d'un doublet d'après les charges du schéma de Lewis ?

#### Solution
$$\boxed{{}^{-}{:}\mathrm{C}{\equiv}\mathrm{O}{:}^{+}}$$

Chaque atome possède un doublet libre. Les charges formelles sont $4-(2+3)=-1$ sur C et $6-(2+3)=+1$ sur O. C'est donc le **carbone**, porteur de la charge négative, qui est le site donneur privilégié. La figure 13 le confirme par le grand lobe de $3\sigma$ dirigé vers l'extérieur du côté de C.

### Q50
> [!INDICATION]
> Reprendre le remplissage de Q48. Pour la première paire d'OM vides, examiner la phase relative des lobes des deux atomes du même côté de l'axe.

> [!INDICATION]
> Classer les OA d du palladium selon leur symétrie autour de Oz. Pour chaque interaction, repérer l'orbitale occupée et l'orbitale acceptrice.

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

Effet **synergique** : la donation charge le métal, la rétro-donation le décharge, renforce Pd–C et affaiblit C≡O.

> [!METHODE]
> Une donation et une rétro-donation s'identifient par le sens du transfert de densité électronique. La symétrie des lobes face à face permet de sélectionner les couples d'orbitales.

#### Compléments de cours — Problème 2 (chimie organique de synthèse, catalyse, OM)

**Époxydation et ouverture des époxydes.** Avec un peracide achiral, l'époxydation du propène fournit un mélange racémique, car les deux faces sont équivalentes (Q25). En milieu basique, l'acétylure ouvre l'époxyde par attaque SN2 du carbone le moins encombré. L'alcoolate est protoné lors du traitement aqueux (Q29).

**Carbanions.** Acétylure (pKa RC≡CH ≈ 25) et organomagnésiens (Grignard) sont des bases fortes et des nucléophiles ; ils exigent un milieu anhydre, aprotique et à l'abri de CO₂/O₂ (d'où l'atmosphère de N₂, Q26–Q27). Un alcool (pKa 16–19) est déprotoné avant un alcyne terminal : protéger l'OH (éther silylé TES, Q34) avant d'employer MeLi (Q40–Q42).

**RMN ¹H.** Le déplacement chimique renseigne sur l'environnement du proton. L'intégration est proportionnelle au nombre de protons. Pour $n$ voisins équivalents en couplage faible, on attend $n+1$ raies. Les couplages multiples et les échanges de protons expliquent les écarts observés à cette règle en Q31.

**Protections et activations.** Silylation (TESCl/imidazole : l'imidazole, basique par son azote pyridinique, sert de base et de catalyseur nucléophile, Q34) ; protection Boc (Boc₂O + amine → carbamate + CO₂ + tert-butanol, Q38) ; estérification de Fischer (APTS catalyseur acide, équilibre déplacé par excès de MeOH et élimination de l'eau, Q36–Q37) ; activation du pont disulfure en thiosulfonate R–S–SO₂Ph (groupe partant PhSO₂⁻, soufre rendu électrophile, Q39) ; hydrolyse de l'éther silylé par catalyse acide hétérogène (Amberlyst 15 = polystyrène sulfoné, Q41).

**Réaction de Mitsunobu.** Ph₃P + DEAD activent respectivement l'alcool (alcoxyphosphonium) et l'acide carboxylique ; l'étape de cyclisation est une SN2 (inversion de configuration au carbone de l'alcool) ; le moteur est la formation de la liaison P=O de Ph₃P=O, par analogie avec la réaction de Wittig (Q43–Q44).

**Catalyse au palladium (aminocarbonylation de Heck).** Cycle : réduction du précurseur Pd(II) → Pd(0) (étape 0) ; addition oxydante de R'–I (Pd⁰ → Pd(II)) ; insertion migratoire de CO (ligand acyle) ; attaque de l'amine sur l'acyle → amide ; élimination réductrice de HI (piégé par Et₃N) et régénération de Pd(0) (Q45–Q46).

**Orbitales moléculaires de CO et liaison métal–CO.** Les dix électrons de valence de CO occupent les niveaux (1σ)²(2σ)²(1π)⁴(3σ)² de la figure 13. L'ordre de liaison vaut 3 (Q48). Le carbone porte la charge formelle −1 et l'oxygène +1 (Q49). La donation σ de CO par le carbone fait intervenir 3σ. La rétro-donation du métal peuple partiellement les deux orbitales antiliantes 2π du ligand (Q50).

## Bilan

**Méthodes à retenir**

- Atome/noyau : configuration par énergie croissante ; N = A − Z. Radioactivité : $N = N_0e^{-kt}$, $T = \ln2/k$ ; dilution d'un traceur radioactif avec correction $2^{-t/T}$ (Q4).
- Cristal : $\rho=ZM/(N_Aa^3)$, maille cc : a = 4R/√3, Z = 2 (Q5). Électrochimie : $\log K \simeq nE^\circ/(0{,}06\,\mathrm V)$, $E^\circ_{\text{pile}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$, couple de l'eau à pH 14 via $K_e$ (Q6, Q13).
- Thermochimie à P constante : $Q_P = \Delta H$ ; bilan adiabatique $\Delta H_{\text{réac}} + C_P\Delta T = 0$ (Q7). Diagramme binaire à eutectique (Q11). Pile/accumulateur : phases pures → E = E° ; $\Delta_r G^\circ = -nFE^\circ$, $\Delta_r S^\circ = nF\,dE^\circ/dT$, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ (Q19) ; capacité $Q=n_eF$ (Q20). OM diatomique hétéronucléaire : règle des 10 eV, (σ)² pour NaH (Q22–Q23).
- Stéréochimie : chiralité (non-superposabilité à l'image dans un miroir), règles CIP (Q24). Époxydes : SN2 côté moins encombré en milieu basique (Q29). RMN ¹H : δ, intégration, multiplicité n+1 pour n voisins équivalents en couplage faible (Q31). Protections : TES (silylation, imidazole catalyseur), Boc (Boc₂O, CO₂ + tBuOH) (Q34, Q36, Q38). Activation du soufre : thiosulfonate R–S–SO₂Ph (Q39). Mitsunobu : SN2 + inversion, moteur Ph₃P=O, analogie Wittig (Q43–Q44). Catalyse au Pd : addition oxydante / insertion migratoire / élimination réductrice (Q46). OM de CO : HO 3σ (donation sur C), BV $2\pi$ de caractère $\pi^\ast$ (rétro-donation), ordre de liaison 3 (Q48–Q50).

**Pré-requis à revoir** : configurations électroniques et radioactivité ; masse volumique d'un cristal ; oxydoréduction en solution aqueuse et constante d'équilibre ; premier principe à P constante ; diagrammes binaires ; piles et accumulateurs (Nernst, Gibbs-Helmholtz) ; théorie VSEPR et OM des diatomiques ; règles CIP ; mécanismes de la chimie organique (SN2, estérification de Fischer, protection/déprotection, réaction de Mitsunobu) ; catalyse organométallique au palladium ; RMN ¹H.

**Questions classiques transposables** : Q4 (dilution d'un traceur), Q6 (constante d'équilibre d'une réaction redox), Q7 (température maximale d'une réaction exothermique), Q11 (diagramme à eutectique), Q13 (tension d'électrolyse), Q19 (fem et enthalpie d'un accumulateur), Q20 (capacité et masses actives), Q29/Q31 (ouverture d'époxyde et spectre RMN), Q43 (Mitsunobu), Q46 (cycle catalytique), Q50 (liaison métal–CO).
