# CCINP TPC — Chimie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2025 (code TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **51 questions** ; les données sont rassemblées en fin de sujet.

- **Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie (Q1 à Q26)** : cristallographie et densité de la chaux vive CaO (structure type NaCl), décomposition thermique de la calcite (thermochimie, variance, pression de CO₂ à l'équilibre), extinction de la chaux (bilan thermique, solubilité de Ca(OH)₂), diagramme E–pH du zinc et précipitation de Zn(OH)₂ en réacteur ouvert parfaitement agité (bilan de matière, temps de passage), adsorption des métaux sur plantes broyées (modèle de Langmuir), puis osmose à pression retardée (potentiels chimiques, pression osmotique, limite des 29 bars) et pile à électrodialyse inverse (couple AgCl/Ag, réactions d'électrodes).
- **Problème 2 — Synthèse du (−)-spirangien A (Q27 à Q51)** : stéréochimie (pouvoir rotatoire, centres stéréogènes, descripteurs CIP), estérification de Fischer de l'acide malique, réduction sélective d'un ester par le borane (mécanisme, chimiosélectivité, contrôle orbitalaire puis contrôle de charge), protection/déprotection (TBS, méthylation), oxydation de Swern, formation du iodure vinylique (Z) et attribution RMN, puis réactifs organométalliques (magnésien), ligands (TMEDA, AsPh₃), couplage croisé catalysé au fer (cycle catalytique) et proposition de synthèse multi-étapes.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (diagramme E–pH, schémas d'installation, isothermes d'adsorption, structures topologiques, schémas réactionnels, spectre RMN, cycle catalytique) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie

**Partie I — Le traitement de l'eau usée**

**I.1 — Traitement par chaulage**

**I.1.1 — Étude de la chaux vive**

### Q1
#### Solution
La chaux vive adopte la structure **type NaCl (roche sel)** : les anions O²⁻ forment le réseau cubique faces centrées et les cations Ca²⁺ occupent tous les sites octaédriques.

```text
        O²⁻ aux sommets et aux centres des faces (cubique F)
        Ca²⁺ aux milieux des 12 arêtes et au centre du cube (sites octaédriques)

              O²⁻ ─────────── O²⁻
             /│              /│
            / │             / │
         O²⁻ ─────────── O²⁻ │
         │   │           │   │
         │   Ca²⁺        │   O²⁻   (Ca²⁺ au centre ; O²⁻ au centre des faces)
         │  /            │  /
         │ /             │ /
         O²⁻ ─────────── O²⁻
        (Ca²⁺ aux milieux des arêtes, non dessinés ici)
```

### Q2
#### Solution
Chaque ion est entouré de 6 contre-ions disposés aux sommets d'un octaèdre : la **coordinence est 6** (structure 6:6).

Population d'une maille : anions : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; cations : $12\times\frac{1}{4} + 1 = 4$.

$$\boxed{Z = 4\ \text{unités CaO par maille}}$$

### Q3
#### Solution
Dans cette structure, les ions se touchent suivant une arête de la maille : $a = 2\,(r_{\mathrm{Ca^{2+}}} + r_{\mathrm{O^{2-}}})$.

$$a = 2\times(100 + 140)\ \mathrm{pm} = 480\ \mathrm{pm} = 4{,}80\times10^{-10}\ \mathrm{m}$$

La masse volumique vaut $\rho = \dfrac{ZM}{N_A a^3}$ :

$$\rho = \frac{4\times56{,}1\times10^{-3}}{6{,}02\times10^{23}\times(4{,}80\times10^{-10})^3} = 3{,}37\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d = \frac{\rho}{\rho_{\mathrm{eau}}} \approx 3{,}37 \approx 3{,}4}$$

cohérent avec la valeur annoncée.

### Q4
#### Solution
La calcination de la calcite est la décomposition thermique :

$$\boxed{\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}}$$

### Q5
#### Solution
$$\Delta_r H^\circ(298\ \mathrm{K}) = \Delta_f H^\circ(\mathrm{CaO}) + \Delta_f H^\circ(\mathrm{CO_2}) - \Delta_f H^\circ(\mathrm{CaCO_3})$$

$$\Delta_r H^\circ(298\ \mathrm{K}) = -635 - 393 + 1208$$

$$\boxed{\Delta_r H^\circ(298\ \mathrm{K}) = +180\ \mathrm{kJ\cdot mol^{-1}}}$$

La réaction est **fortement endothermique** : il faut fournir de l'énergie, d'où le chauffage à environ 900 °C et le coût énergétique important de l'opération industrielle.

### Q6
#### Solution
Constituants : $C = 3$ (CaCO₃, CaO, CO₂) ; phases : $\varphi = 3$ (deux solides + gaz) ; réactions indépendantes : $r = 1$. Variance :

$$v = C + 2 - \varphi - r = 3 + 2 - 3 - 1$$

$$\boxed{v = 1}$$

Le système est **monovariant** : à température fixée, la pression de CO₂ à l'équilibre est imposée (et réciproquement).

### Q7
#### Solution
**Approximations** : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de la température (approximation d'Ellingham), CO₂ assimilé à un gaz parfait, solides purs d'activité 1, pression standard $p^\circ = 1$ bar.

$$\Delta_r S^\circ = 213{,}6 + 39{,}7 - 92{,}9 = 160{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(T) \approx \Delta_r H^\circ - T\,\Delta_r S^\circ$$

À $T = 900\ ^\circ\mathrm{C} = 1173\ \mathrm{K}$ :

$$\Delta_r G^\circ(1173\ \mathrm{K}) = 180\,000 - 1173\times160{,}4 = -8{,}1\times10^{3}\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ(1173\ \mathrm{K}) = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{8\,149}{8{,}31\times1173}\right) \approx 2{,}3$$

$$\boxed{p_{\mathrm{CO_2},\acute{eq}} = K^\circ\,p^\circ \approx 2{,}3\ \mathrm{bar}}$$

À 900 °C, $p_{\acute{eq}}(\mathrm{CO_2}) \approx 2{,}3$ bar $> 1$ bar : à la pression opératoire $P = 1$ bar, $Q_r = p_{\mathrm{CO_2}}/p^\circ \le 1 < K^\circ$, donc $\Delta_r G < 0$ : la réaction est spontanée dans le sens direct. **L'état final n'est pas un état d'équilibre** : le réacteur étant balayé (CO₂ évacué), la calcite se décompose entièrement. C'est le choix des industriels : porter le four à environ 900 °C garantit qu'à 1 bar la pression d'équilibre de CO₂ est dépassée, donc une décomposition complète et rapide (le CO₂ formé étant entraîné, l'équilibre est déplacé — principe de Le Chatelier).

**I.1.2 — Obtention de la chaux éteinte**

### Q8
#### Solution
Quantités : $n_{\mathrm{CaO}} = \dfrac{100\times10^{3}}{56{,}1} = 1782$ mol ; $n_{\mathrm{H_2O}} = \dfrac{600\times10^{3}}{18{,}0} = 3{,}33\times10^{4}$ mol : l'eau est en grand excès, CaO est le réactif limitant.

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{Ca(OH)_2}) - \Delta_f H^\circ(\mathrm{CaO}) - \Delta_f H^\circ(\mathrm{H_2O(l)}) = -986 + 635 + 285$$

$$\Delta_r H^\circ = -66\ \mathrm{kJ\cdot mol^{-1}}$$

Bilan enthalpique : transformation monobare et adiabatique (malaxeur calorifugé), donc $\Delta H = 0$. La réaction a lieu à 298 K, puis le milieu formé [1782 mol de Ca(OH)₂ + $(33333-1782)$ mol d'eau restante] est porté de 298 K à $T_f$ :

$$n_{\mathrm{CaO}}\,\Delta_r H^\circ + \Big[n_{\mathrm{Ca(OH)_2}}C_p^\circ(\mathrm{Ca(OH)_2}) + n_{\mathrm{H_2O,rest}}C_p^\circ(\mathrm{H_2O})\Big](T_f - 298) = 0$$

$$T_f = 298 + \frac{1782\times66\times10^{3}}{1782\times87{,}5 + 31551\times33{,}6}$$

$$T_f = 298 + \frac{1{,}176\times10^{8}}{1{,}216\times10^{6}} \approx 298 + 96{,}7$$

$$\boxed{T_f \approx 395\ \mathrm{K} \approx 122\ ^\circ\mathrm{C}}$$

**Régulation de température** : refroidir le malaxeur (serpentin ou échangeur parcouru par de l'eau froide), ou introduire la chaux progressivement dans l'eau, ou opérer avec un excès d'eau froide.

### Q9
#### Solution
Équilibre de dissolution : $\mathrm{Ca(OH)_2(s) \rightleftharpoons Ca^{2+} + 2\,OH^-}$, $K_s = 10^{-5{,}3} = 5{,}0\times10^{-6}$.

Avec $s = [\mathrm{Ca^{2+}}]$ et $[\mathrm{OH^-}] = 2s$ : $K_s = 4s^3$, donc :

$$s = \left(\frac{K_s}{4}\right)^{1/3} = \left(\frac{5{,}0\times10^{-6}}{4}\right)^{1/3} = 1{,}08\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$\boxed{s \approx 1{,}1\times10^{-2}\ \mathrm{mol\cdot L^{-1}} \ \approx 0{,}80\ \mathrm{g\cdot L^{-1}}}$$

pH de la solution saturée : $[\mathrm{OH^-}] = 2s = 2{,}16\times10^{-2}$ mol/L, $\mathrm{pOH} = 1{,}67$ :

$$\boxed{\mathrm{pH} = 14 - \mathrm{pOH} \approx 12{,}3}$$

**I.1.3 — Chaulage d'une eau usée**

### Q10
#### Solution
Lecture du diagramme E–pH (espèces : Zn(s), Zn²⁺(aq), Zn(OH)₄²⁻(aq), Zn(OH)₂(s)) :

- ① = $\mathrm{Zn^{2+}(aq)}$ (domaine acide, haut potentiel) ;
- ② = $\mathrm{Zn(OH)_2(s)}$ (hydroxyde solide) ;
- ③ = $\mathrm{Zn(OH)_4^{2-}(aq)}$ (complexe amphotère, pH élevé) ;
- ④ = $\mathrm{Zn(s)}$ (métal, bas potentiel).

**Conclusion** : ① = Zn²⁺(aq), ② = Zn(OH)₂(s), ③ = Zn(OH)₄²⁻(aq), ④ = Zn(s).

### Q11
#### Solution
La frontière horizontale Zn²⁺/Zn(s) est tracée pour $c = 1{,}0\times10^{-3}$ mol/L à $-0{,}85$ V. Pour le couple $\mathrm{Zn^{2+}/Zn}$ (2 électrons) :

$$E = E^\circ + \frac{0{,}06}{2}\log[\mathrm{Zn^{2+}}] = E^\circ + 0{,}03\times(-3) = -0{,}85\ \mathrm{V}$$

$$\boxed{E^\circ(\mathrm{Zn^{2+}/Zn}) = -0{,}76\ \mathrm{V}}$$

### Q12
#### Solution
Les deux frontières échangent $n = 2$ électrons.

Frontière ②/④ : $\mathrm{Zn(OH)_2(s) + 2H^+ + 2e^- \rightleftharpoons Zn(s) + 2H_2O}$ ; la loi de Nernst donne $E = a - \dfrac{0{,}06}{2}\times 2\times\mathrm{pH}$ :

$$\boxed{b = -0{,}06\ \mathrm{V}\ \text{par unité de pH}}$$

Frontière ③/④ : $\mathrm{Zn(OH)_4^{2-} + 2e^- \rightleftharpoons Zn(s) + 4OH^-}$ ; avec $[\mathrm{OH^-}] = 10^{\mathrm{pH}-14}$, $E = c + d\,\mathrm{pH}$ avec :

$$\boxed{d = -0{,}12\ \mathrm{V}\ \text{par unité de pH}}$$

(Cohérence : $a = -0{,}43$ V à pH 0 correspond à $pK_s(\mathrm{Zn(OH)_2}) \approx 17$ ; $c = +0{,}40$ V correspond à $E^\circ(\mathrm{Zn(OH)_4^{2-}/Zn}) \approx -1{,}2$ V.)

### Q13
#### Solution
Le chaulage rend l'eau usée basique (pH ≈ 12) : dans ces conditions, l'ion Zn²⁺ précipite. L'espèce contenant le zinc une fois le chaulage effectué est :

$$\boxed{\mathrm{Zn(OH)_2(s)}\ \text{(hydroxyde de zinc précipité)}}$$

### Q14
#### Solution
Bilan de matière en régime permanent sur Zn²⁺ dans le décanteur (réacteur ouvert parfaitement agité, volume $V$, concentration uniforme égale à celle de sortie $[\mathrm{Zn^{2+}}]_s$) :

$$D_V[\mathrm{Zn^{2+}}]_e - D_V[\mathrm{Zn^{2+}}]_s - V\,k\,[\mathrm{Zn^{2+}}]_s = 0$$

avec $\alpha = \dfrac{[\mathrm{Zn^{2+}}]_e - [\mathrm{Zn^{2+}}]_s}{[\mathrm{Zn^{2+}}]_e}$ et le **temps de passage** $\tau = \dfrac{V}{D_V}$ :

$$D_V\,\alpha\,[\mathrm{Zn^{2+}}]_e = V\,k\,(1-\alpha)[\mathrm{Zn^{2+}}]_e$$

$$\boxed{\alpha = \frac{k\tau}{1 + k\tau}}$$

avec le temps de passage $\boxed{\tau = \dfrac{V}{D_V}}$.

### Q15
#### Solution
$\alpha = 0{,}99$ donne $k\tau = \dfrac{\alpha}{1-\alpha} = 99$, donc $\tau = \dfrac{99}{40} = 2{,}475$ h (avec $k = 4{,}0\times10^{1}$ h⁻¹) :

$$V = \tau\,D_V = 2{,}475\times5{,}0$$

$$\boxed{V \approx 12\ \mathrm{m^3}\ (12{,}4\ \mathrm{m^3})}$$

**I.2 — Traitement par adsorption (modèle de Langmuir)**

### Q16
#### Solution
À l'équilibre, $v_{ads} = v_{des}$ : $k_a\,C_e\,[S_{libre}] = k_d\,C_{occ}$, soit $\dfrac{C_{occ}}{[S_{libre}]} = K\,C_e$ avec $K = \dfrac{k_a}{k_d}$ (constante de l'équilibre d'adsorption). Alors :

$$q_e = \frac{C_{occ}}{[S_{libre}] + C_{occ}} = \frac{K\,C_e}{1 + K\,C_e}$$

$$\boxed{q_e = \frac{K\,C_e}{1 + K\,C_e}}$$

avec $K = \dfrac{k_a}{k_d}$ (constante de l'équilibre d'adsorption).

### Q17
#### Solution
$$\frac{1}{q_e} = \frac{1 + K\,C_e}{K\,C_e} = 1 + \frac{1}{K}\cdot\frac{1}{C_e}$$

$$\boxed{\frac{1}{q_e} = a' + \frac{b'}{C_e}}$$

avec $a' = 1$ et $b' = \dfrac{1}{K}$.

(sur la figure 4, $q_e$ est exprimée par gramme de plantes broyées : $a' = 1/q_m$ et $b' = 1/(q_m K)$, la méthode de lecture étant la même.)

### Q18
#### Solution
Sur la représentation linéaire $1/q_e = f(1/C_e)$, le cation le plus efficacement adsorbé est celui dont la droite est **la plus basse** : à $C_e$ donnée, $q_e$ est le plus grand, et la pente $b' = 1/(q_m K)$ est la plus faible donc $K$ le plus grand. La lecture graphique de la figure 4 (1 g/L de plantes broyées, pH = 6, 24 °C, [M²⁺] = 1 à 7 mg/L) donne ainsi le cation dont la droite est située au-dessous des deux autres.

(Figure 4 en image non OCRisée dans la source texte : le critère de lecture est donné ci-dessus ; l'identification exacte du cation se fait sur le graphique — limite signalée dans la revue.)

**Partie II — L'eau comme source d'énergie**

**II.1 — L'osmose à pression retardée**

### Q19
#### Solution
Eau douce (corps pur liquide) à la pression $P_2$ (liquide incompressible) :

$$\mu_{\text{eau douce}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_2 - p^\circ)$$

Eau de mer (solution idéale, activité de l'eau = sa fraction molaire) à la pression $P_1$ :

$$\mu_{\text{eau de mer}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_1 - p^\circ) + RT\ln x(\mathrm{H_2O(l)})$$

### Q20
#### Solution
Initialement $P_1 = P_2$, donc :

$$\mu_{\text{eau de mer}} - \mu_{\text{eau douce}} = RT\ln x(\mathrm{H_2O(l)}) < 0$$

car $x(\mathrm{H_2O(l)}) < 1$. L'eau migre spontanément du potentiel chimique le plus élevé vers le plus faible : **de l'eau douce vers l'eau de mer**, à travers la membrane semi-perméable (qui ne laisse passer que l'eau).

### Q21
#### Solution
À l'équilibre, $\mu_{\text{eau de mer}} = \mu_{\text{eau douce}}$ :

$$V^*(\mathrm{H_2O(l)})\,(P_1 - P_2) = -RT\ln x(\mathrm{H_2O(l)})$$

La différence de pression atteinte, $\pi = P_1 - P_2$, est la **pression osmotique** :

$$\boxed{\pi = -\frac{RT}{V^*(\mathrm{H_2O(l)})}\,\ln x(\mathrm{H_2O(l)})}$$

### Q22
#### Solution
En solution diluée, $x(\mathrm{H_2O}) \approx 1 - \dfrac{n_{solutés}}{n_{\mathrm{H_2O}}}$ donc $\ln x(\mathrm{H_2O}) \approx -\dfrac{n_{solutés}}{n_{\mathrm{H_2O}}}$, et $V^*\,n_{\mathrm{H_2O}} \approx V_{solution}$ :

$$\pi = \frac{RT}{V^*}\cdot\frac{n_{solutés}}{n_{\mathrm{H_2O}}} = RT\,C_{ions}$$

Pour NaCl dissocié, $C_{ions} = [\mathrm{Na^+}] + [\mathrm{Cl^-}] = 2C$ avec $C = [\mathrm{Cl^-}]$ :

$$\boxed{\pi = 2RT\,C}\qquad(C = [\mathrm{Cl^-}]\ \text{en mol·m}^{-3})$$

### Q23
#### Solution
Eau de mer à 34 g/L de NaCl : $C = \dfrac{34}{58{,}4} = 0{,}582$ mol/L $= 582$ mol·m⁻³. À $T = 20\ ^\circ\mathrm{C} = 293$ K :

$$\pi = 2\times8{,}31\times293\times582 = 2{,}83\times10^{6}\ \mathrm{Pa}$$

$$\boxed{\pi \approx 28\ \text{bars} \approx 29\ \text{bars}}$$

Si la différence de pression dépassait $\pi$, le flux d'eau s'inverserait (osmose inverse : l'eau passerait de la mer vers l'eau douce) et la turbine ne serait plus entraînée : la différence de pression utile maximale est précisément la pression osmotique, soit ≈ 29 bars à 20 °C (c'est aussi la limite mécanique pratique de la membrane).

**II.2 — L'électrodialyse inverse**

### Q24
#### Solution
$\mathrm{AgCl(s) \rightleftharpoons Ag^+ + Cl^-}$, $K_s = 10^{-9{,}7}$. Pour le couple $\mathrm{AgCl/Ag}$ : $\mathrm{AgCl(s) + e^- \rightleftharpoons Ag(s) + Cl^-}$, avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ et $E = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ ; à l'état standard du couple AgCl/Ag ($[\mathrm{Cl^-}] = 1$ mol/L) :

$$E^\circ(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log K_s$$

$$E^\circ(\mathrm{AgCl/Ag}) = 0{,}80 + 0{,}06\times(-9{,}7)$$

$$\boxed{E^\circ(\mathrm{AgCl/Ag}) = 0{,}22\ \mathrm{V}}$$

### Q25
#### Solution
- **Anode** (électrode d'argent, en contact avec la solution concentrée) : $\mathrm{Ag(s) + Cl^-(aq) \rightarrow AgCl(s) + e^-}$ (oxydation) ;
- **cathode** (électrode de chlorure d'argent) : $\mathrm{AgCl(s) + e^- \rightarrow Ag(s) + Cl^-(aq)}$ (réduction).

Bilan : Ag et AgCl se régénèrent aux électrodes ; la réaction globale de la pile est le **transfert des ions de la solution concentrée (eau de mer) vers la solution diluée (eau douce)** à travers les membranes AEM/CEM :

$$\boxed{\mathrm{NaCl(conc) \rightarrow NaCl(dil)}}$$

**Sens des électrons** : dans le circuit extérieur, les électrons circulent de l'anode (électrode d'argent, où a lieu l'oxydation) vers la cathode (électrode AgCl). Justification : $E(\mathrm{AgCl/Ag}) = E^\circ - 0{,}06\log[\mathrm{Cl^-}]$ diminue quand $[\mathrm{Cl^-}]$ augmente ; c'est du côté le plus concentré que le potentiel du couple est le plus bas, donc l'oxydation de Ag en AgCl s'y produit.

### Q26
#### Solution
La f.é.m. mesurée est inférieure à la valeur théorique à cause des **irréversibilités** : chute ohmique $RI$ (résistance des solutions et des membranes), surtensions d'activation aux électrodes (cinétique des réactions Ag/AgCl), polarisation de concentration aux membranes (couches de déplétion en ions), permselectivité imparfaite des membranes (passage de co-ions) et potentiels de jonction. Ainsi $E_{\text{réelle}} = E_{\text{réversible}} - RI - \sum|\eta|$.

## Problème 2 — Synthèse du (−)-spirangien A

### Q27
#### Solution
Le symbole (−) désigne le **signe du pouvoir rotatoire** : la molécule est chirale et **lévogyre**, elle fait tourner le plan de polarisation d'une lumière polarisée rectilignement vers la gauche (angle de rotation $\alpha < 0$), mesuré à la raie D du sodium (589 nm), à température et concentration données. C'est une propriété physique de l'échantillon, qui ne préjuge pas de la configuration absolue (R/S) des centres stéréogènes.

### Q28
#### Solution
Un **centre stéréogène** est un atome de carbone portant quatre substituants différents (carbone asymétrique) : on les compte sur la figure 7 en excluant les carbones sp² (C=O, C=C) et les groupes CH₂/CH₃. En notant $n$ ce nombre, et la molécule étant dépourvue de plan de symétrie (pas de forme méso) :

$$\boxed{\text{nombre de stéréoisomères} = 2^{n}}$$

($n$ se lit directement sur la représentation topologique de la figure 7 — image non OCRisée dans la source texte, limite signalée dans la revue.)

### Q29
#### Solution
Les groupes fonctionnels présents sur la figure 7 (et encadrés sur le sujet) sont :

- la fonction **ester** $\mathrm{-C(=O)-O-}$ (groupe méthoxycarbonyle) ;
- les fonctions **alcool** $\mathrm{-OH}$ ;
- les fonctions **éther** $\mathrm{-O-}$ (dont les oxygènes du motif spiroacétal).

### Q30
#### Solution
Au carbone stéréogène du malate de diméthyle $\mathrm{MeO_2C{-}CH_2{-}CH(OH){-}CO_2Me}$, les priorités CIP sont : 1 = $\mathrm{-OH}$ ; 2 = $\mathrm{-CO_2Me}$ (C lié à O, O, O) ; 3 = $\mathrm{-CH_2CO_2Me}$ (C lié à C, H, H) ; 4 = $\mathrm{-H}$. La lecture de la configuration représentée (énantiomère naturel, acide L-malique) donne, H placé derrière :

$$\boxed{\text{descripteur stéréochimique} = (S)}$$

### Q31
#### Solution
Estérification de **Fischer** poussée vers les produits : méthanol en **large excès** (réactif et solvant), **catalyse acide** (H₂SO₄ concentré catalytique, ou APTS), chauffage au **reflux**, et **élimination de l'eau formée** (montage Dean-Stark, ou tamis moléculaire) pour déplacer l'équilibre : on obtient le malate de diméthyle avec un rendement quasi quantitatif.

### Q32
#### Solution
Mécanisme de l'estérification de Fischer (un seul groupe acide traité) :

1. **Protonation** de l'oxygène du carbonyle par H⁺ (catalyseur acide) → oxonium, le carbone carbonyle devient plus électrophile ;
2. **Attaque nucléophile** du méthanol sur ce carbone → intermédiaire tétraédrique ;
3. **Transfert de proton** (du groupe $\mathrm{-OH^+Me}$ vers le $\mathrm{-OH}$) ;
4. **Départ de H₂O** (le $\mathrm{-OH}$ protoné est un bon groupe partant) → ester protoné ;
5. **Déprotonation** → ester + régénération de H⁺ (catalyseur).

### Q33
#### Solution
Mécanisme de la réduction d'un ester en alcool primaire, le nucléophile étant assimilé à un ion hydrure H⁻ :

1. **Coordination** de BH₃ (libéré par le complexe BH₃·SMe₂) sur l'oxygène du carbonyle de l'ester (acide de Lewis) : activation du C=O ;
2. **Transfert d'un hydrure** (de l'ion BH₄⁻, apporté en quantité catalytique par NaBH₄) sur le carbone carbonyle → intermédiaire tétraédrique ;
3. **Effondrement** de l'intermédiaire avec départ de MeO⁻ → formation d'un **aldéhyde** (lié au bore) ;
4. **Second transfert d'hydrure** sur cet aldéhyde → alcoolate ;
5. **Hydrolyse** (H₂O, 20 °C) → **alcool primaire** B et dérivés du bore.

B = $\mathrm{HOCH_2{-}CH(OH){-}CH_2{-}CO_2Me}$ : un seul des deux esters est réduit.

### Q34
#### Solution
Il s'agit d'une **chimiosélectivité** : parmi les deux groupes ester de A, seul celui situé en α de l'alcool libre est réduit — le bore se chélate sur l'hydroxyle voisin et délivre l'hydrure de manière intramoléculaire.

### Q35
#### Solution
Sous contrôle orbitalaire, l'interaction dominante est **HO du nucléophile – BV de l'électrophile** : la HO de l'ion BH₄⁻ ($-4{,}0$ eV) interagit avec la BV π*(C=O) de l'aldéhyde (éthanal : 0,82 eV) ou de la cétone (propanone : 0,84 eV). L'écart énergétique est faible (≈ 4,8 eV), l'interaction est forte : la réduction est rapide.

### Q36
#### Solution
La BV de l'ester (éthanoate de méthyle : 1,1 eV) est **plus haute** que celle des aldéhydes/cétones (0,82–0,84 eV) : l'écart HO(BH₄⁻)–BV(ester) vaut 5,1 eV > 4,8 eV, l'interaction est plus faible, la réaction est lente. De plus, la mésomérie du groupe alcoxy ($n_{\mathrm{O}} \rightarrow \pi^*_{\mathrm{C=O}}$) relève la BV et diminue la charge δ+ du carbone carbonyle, moins électrophile. NaBH₄, hydrure doux, ne réduit donc **pas** les esters.

### Q37
#### Solution
Si la réduction était purement sous contrôle orbitalaire, AlH₄⁻ (HO = −5,4 eV) présenterait avec l'ester un écart de 6,5 eV, supérieur à celui de BH₄⁻ (5,1 eV) : LiAlH₄ devrait être moins réactif que NaBH₄, ce qui est contraire à l'expérience. La réduction par LiAlH₄ relève donc d'un **contrôle de charge** : Al (d'électronégativité 1,61, inférieure à celle de B : 2,04), la liaison Al–H est plus polarisée, l'hydrure est plus chargé négativement et interagit électrostatiquement avec le carbone δ+ du carbonyle ; de plus AlH₃ (BV = 8,1 eV < 11,5 eV) est un meilleur acide de Lewis, qui coordonne et active le carbonyle.

### Q38
#### Solution
Silylation de l'alcool primaire de B par le chlorure de tert-butyldiméthylsilyle :

$$\mathrm{ROH + (CH_3)_3C(CH_3)_2SiCl \xrightarrow{imidazole} RO{-}Si(CH_3)_2C(CH_3)_3 + HCl}$$

**Rôle de l'imidazole** : base (pKa du couple $\mathrm{RNH^+/RN} \approx 7$) qui piège le HCl formé (chlorure d'imidazolium), déplace l'équilibre et catalyse la réaction.

### Q39
#### Solution
Ces étapes réalisent une **protection orthogonale** des deux alcools de B : l'alcool primaire est protégé en éther de silyle (TBS, stable en milieu basique, clivable sélectivement par TBAF), puis l'alcool secondaire est méthylé (Me₃OBF₄) en éther méthylique (stable). Après déprotection (TBAF/AcOH), le composé E possède un **alcool primaire libre** et un **alcool secondaire protégé** : on peut alors transformer sélectivement l'alcool primaire (oxydation en aldéhyde à l'étape suivante) sans toucher l'autre.

### Q40
#### Solution
E → F est une **oxydation** (conversion de groupe fonctionnel) : oxydation ménagée de l'alcool primaire de E en **aldéhyde** par la réaction de **Swern** ((COCl)₂/DMSO/Et₃N, −78 °C), sans sur-oxydation en acide carboxylique. F = $\mathrm{OHC{-}CH(OMe){-}CH_2{-}CO_2Me}$.

### Q41
#### Solution
L'aldéhyde F (obtenu à partir de E par oxydation de Swern de son alcool primaire) est oxydé par l'eau oxygénée en **acide carboxylique** F' :

$$\boxed{\mathrm{F' = HO_2C{-}CH(OMe){-}CH_2{-}CO_2Me}}$$

La bande large observée vers 3 000 cm⁻¹ est la vibration d'élongation $\nu(\mathrm{O{-}H})$ de l'acide carboxylique, élargie (2 500–3 300 cm⁻¹) par les liaisons hydrogène intermoléculaires.

### Q42
#### Solution
Le composé G est $\mathrm{MeO_2C{-}CH_2{-}CH(OMe){-}CH{=}CH{-}I}$ (double liaison (Z)). Attributions (notations de la figure 9 : Ha et Hb = H vinyliques, Hc = H du CH–OMe, Hd = CH₂) :

- $\delta = 6{,}77$ ppm (dd, $J = 8{,}0$ et 6,0 Hz, 1H) → **Hb** : couplé à Ha (cis, 8,0 Hz) et à Hc (vicinal, 6,0 Hz) ;
- $\delta = 6{,}37$ ppm (d, $J = 8{,}0$ Hz, 1H) → **Ha** (H vinylique porté par le carbone lié à I) : couplé seulement à Hb (cis, 8,0 Hz) ;
- $\delta = 4{,}16$ ppm (td, $J = 7{,}0$ et 6,0 Hz, 1H) → **Hc** (CH–OMe) : triplet (2H de Hd, 7,0 Hz) de doublets (Hb, 6,0 Hz) ;
- $\delta = 2{,}42$ ppm (d, $J = 7{,}0$ Hz, 2H) → **Hd** ($\mathrm{CH_2}$ entre l'ester et Hc), couplé à Hc (7,0 Hz).

Justifications : déplacements chimiques conformes aux tables (H vinyliques ~6,4–6,8 ppm ici, déplacés par I ; $\mathrm{CH_2{-}CO}$ à 2,0–3,0 ppm ; CH–O à ~4,2 ppm) ; multiplicités et couplages conformes aux constantes données ($^{3}J_{cis} = 8{,}0$ Hz, $^{3}J$ vicinal $\mathrm{CH_2{-}CH} = 7{,}0$ Hz, $\mathrm{CH{=}CH{-}CH} = 6{,}0$ Hz).

**Stéréochimie de la double liaison** : $^{3}J(\mathrm{Ha{-}Hb}) = 8{,}0$ Hz correspond au couplage **cis** (trans = 15 Hz) : la double liaison est de configuration $\boxed{(Z)}$.

### Q43
#### Solution
L'ion $\mathrm{R_2N^-}$ (pKa de $\mathrm{R_2NH}$ ≈ 26) arrache le proton α de l'aldéhyde F porté par le carbone stéréogène voisin de OMe (pKa ≈ 17) : il se forme l'**énolate**

$$\mathrm{OHC{-}C^{-}(OMe){-}CH_2{-}CO_2Me \ \leftrightarrow\ \ ^{-}O{-}CH{=}C(OMe){-}CH_2{-}CO_2Me}$$

**Stabilité relative** : la charge négative est délocalisée par mésomérie sur l'oxygène du carbonyle (forme énolate), ce qui stabilise fortement l'anion, renforcé par les effets inductifs attracteurs de OMe et de CO₂Me. C'est précisément cette facilité de déprotonation qui peut provoquer l'épimérisation du centre stéréogène de F (énolate plan) — d'où les conditions opératoires maîtrisées (−100 °C, HMPA).

### Q44
#### Solution
Regard critique sur cette synthèse multi-étapes :

- **Longueur et rendement** : la séquence A → G compte plusieurs étapes pour un rendement global d'environ $0{,}91\times0{,}96\times0{,}53 \approx 46\ \%$ ; l'économie d'atomes est perfectible (protections/déprotections, ester méthylique) ;
- **Chimiosélectivités remarquables** : réduction sélective d'un seul des deux esters (BH₃/NaBH₄ cat.), protection orthogonale des deux alcools (TBS vs méthyle), formation stéréocontrôlée du iodure vinylique (Z) ;
- **Coût et dangers des réactifs** (FDS) : chlorure d'oxalyle toxique (dégage des gaz toxiques au contact de l'eau), NaHMDS inflammable et cancérigène suspecté, HMPA, complexe borane–diméthylsulfure reprotoxique ; le couplage de Stille (étape suivante) utilise du palladium et de l'étain, coûteux et à impact environnemental marqué — d'où la recherche de catalyseurs au fer (Q48–Q50) ;
- **Stéréocontrôle délicat** : risque d'épimérisation via l'énolate (Q43), d'où les basses températures (−100 °C).

### Q45
#### Solution
**Synthèse magnésienne** : on fait réagir un dérivé halogéné R–X avec le magnésium métal Mg° (copeaux) dans un **éther anhydre** (THF ou diéthyléther), sous **atmosphère inerte** (N₂ ou Ar), éventuellement après activation du magnésium (I₂ ou 1,2-dibromoéthane) :

$$\mathrm{R{-}X + Mg^\circ \xrightarrow{THF\ anhydre} R{-}MgX}$$

Pour l'organomagnésien figuré (bromure vinylique/aryle portant MgBr) : réactifs = le **bromure (ou iodure) organique correspondant** et les **copeaux de magnésium**, dans le THF anhydre.

### Q46
#### Solution
L'arsenic (Z = 33) possède 5 électrons de valence. Dans AsPh₃, il forme **3 liaisons σ As–C** avec les trois groupes phényles et porte **un doublet non liant** :

```text
        Ph
         |
    Ph — As :      (doublet non liant sur As)
         |
        Ph
```

VSEPR (type AX₃E₁) : géométrie **pyramidale trigonale** autour de l'atome d'arsenic (angles < 109,5°, ≈ 100° à cause du doublet).

### Q47
#### Solution
- **TMEDA** : deux atomes d'azote donneurs → ligand **bidentate** (chélate à 5 chaînons avec le métal) ;
- **AsPh₃** : un seul site donneur (le doublet de l'arsenic) → ligand **monodentate**, encombré.

Toutes choses égales par ailleurs, les complexes formés avec le **TMEDA sont plus stables** que ceux formés avec AsPh₃ : c'est l'**effet chélate** (avantage entropique + coordination simultanée des deux azotes).

### Q48
#### Solution
Le couplage croisé catalysé par le fer (type Kumada) a pour équation :

$$\boxed{\mathrm{R{-}MgBr + Ph{-}Br \xrightarrow{FeL_2\ cat.} R{-}Ph + MgBr_2}}$$

### Q49
#### Solution
T est le complexe de fer(II) porteur des deux groupes organiques, formé par transmétallation après l'addition oxydante :

$$\boxed{\mathrm{T = (Ph)(R)FeL_2}}$$

(Fe au degré +II, lié à Ph, à R et à deux ligands L.)

### Q50
#### Solution
- étape **(a)** : **addition oxydante** de la liaison C–Br du bromure sur Fe(0)L₂ → Ph–Fe(II)L₂–Br ;
- étape **(c)** : **élimination réductrice** → formation de la liaison C–C Ph–R et retour à Fe(0)L₂.

(L'étape (b) est la **transmétallation** avec R–MgBr.)

### Q51
#### Solution
Proposition de synthèse multi-étapes pour coupler J (diène-ester issu du couplage de Stille G + H) et K (alcool porteur d'un acétal et d'un ester) et obtenir le squelette du (−)-spirangien A :

1. **Activation de K** : K–OH → K–Br (PBr₃, ou CBr₄/PPh₃ — réaction d'Appel) ;
2. **Magnésiation** : K–Br + Mg° dans le THF anhydre → K–MgBr (cf. Q45) ;
3. **Fonctionnalisation de J** : la double liaison terminale de J est convertie en halogénure (ex. hydrozirconation puis I₂ → J–CH₂CH₂–I) ;
4. **Couplage C–C** : K–MgBr + J–I en présence du catalyseur FeL₂ (cycle de Q48–Q50 : addition oxydante, transmétallation, élimination réductrice) → squelette carboné J–K (alternative « chimie plus durable » : couplage de Stille entre un stannane dérivé de K et J–I, au palladium) ;
5. **Déprotections finales** : hydrolyse acide de l'acétal de K (H₃O⁺) → diol ; saponification des esters → acide carboxylique ; on obtient le (−)-spirangien A.

(Autre voie possible, en s'inspirant de F → G : réduire l'ester de J en aldéhyde (DIBAL) et réaliser un réaction de Wittig avec un ylide dérivé de K pour créer la liaison C=C.)

## Bilan

- **Problème 1, I.1 (chaulage)** : CaO = structure type NaCl (coordinence 6, Z = 4, $a = 2(r_+ + r_-) = 480$ pm, $d \approx 3{,}4$) ; calcination $\mathrm{CaCO_3 \rightarrow CaO + CO_2}$, $\Delta_r H^\circ = +180$ kJ/mol, $v = 1$, $p_{\mathrm{CO_2},eq}(1173\ \mathrm{K}) \approx 2{,}3$ bar (approximation d'Ellingham) → décomposition complète à 1 bar ; extinction : $\Delta_r H^\circ = -66$ kJ/mol, $T_f \approx 395$ K (Q8) ; solubilité de Ca(OH)₂ : $s = (K_s/4)^{1/3} = 1{,}1\times10^{-2}$ mol/L = 0,80 g/L, pH ≈ 12,3.
- **Problème 1, I.1.3–I.2 (zinc et adsorption)** : diagramme E–pH du zinc (① Zn²⁺, ② Zn(OH)₂(s), ③ Zn(OH)₄²⁻, ④ Zn ; $E^\circ = -0{,}76$ V ; pentes $-0{,}06$ et $-0{,}12$ V/pH) ; chaulage → précipité de Zn(OH)₂(s) ; réacteur ouvert agité : $\alpha = k\tau/(1+k\tau)$, $V \approx 12$ m³ pour 99 % ; Langmuir : $q_e = KC_e/(1+KC_e)$, $K = k_a/k_d$, linéarisation $1/q_e = 1 + (1/K)(1/C_e)$.
- **Problème 1, II (énergie osmotique)** : $\mu_{\text{mer}} = \mu^\circ + V^*(P_1 - p^\circ) + RT\ln x_{\mathrm{H_2O}}$ ; migration de l'eau douce vers l'eau de mer ; $\pi = -(RT/V^*)\ln x \approx 2RT[\mathrm{Cl^-}]$ ; $\pi(34\ \mathrm{g/L}, 293\ \mathrm{K}) \approx 28$ bars ≈ 29 bars (limite de fonctionnement) ; pile RED : $E^\circ(\mathrm{AgCl/Ag}) = 0{,}22$ V, anode Ag + Cl⁻ → AgCl + e⁻, cathode AgCl + e⁻ → Ag + Cl⁻, bilan = dilution de l'eau de mer ; écart à la théorie = chutes ohmiques et surtensions.
- **Problème 2 (synthèse organique)** : (−) = lévogyre ; $2^n$ stéréoisomères ; malate de diméthyle (S) ; estérification de Fischer (MeOH excès + H⁺ + élimination d'eau) ; réduction sélective d'un ester par BH₃/NaBH₄ cat. (chimiosélectivité, mécanisme via aldéhyde) ; contrôle orbitalaire (HO(BH₄⁻)–BV(C=O), écart 4,8 eV) vs contrôle de charge pour LiAlH₄ ; protection TBS/imidazole, méthylation, déprotection TBAF ; oxydation de Swern ; H₂O₂ : aldéhyde → acide (ν(O–H) large ~3000 cm⁻¹) ; RMN de G : Ha 6,37 (d, 8,0), Hb 6,77 (dd, 8,0/6,0), Hc 4,16 (td, 7,0/6,0), Hd 2,42 (d, 7,0), $J_{cis} = 8$ Hz → double liaison (Z) ; énolate de F (stabilisé par mésomérie, risque d'épimérisation) ; magnésien (R–X + Mg, THF anhydre, inerte) ; AsPh₃ pyramidal (AX₃E), TMEDA bidentate (effet chélate) ; couplage de Kumada au fer : R–MgBr + Ph–Br → R–Ph + MgBr₂, cycle = addition oxydante / transmétallation (T = (Ph)(R)FeL₂) / élimination réductrice.
- **Limites** : questions appuyées sur des figures en images non OCRisées (figures 1–11, schémas 1–2) → méthode donnée et réponse déductible du texte ; lectures graphiques (Q18) et comptages stéréochimiques (Q28) à faire sur les figures ; ces limites sont détaillées dans la revue.
