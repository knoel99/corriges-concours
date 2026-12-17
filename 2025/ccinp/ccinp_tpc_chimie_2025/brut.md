# CCINP TPC — Chimie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a931e54ea953bab417b8b339238749d934b78fe7#diff-729bf8032c3fbee5b6bac3522c9c30540b9b541d5a7071bd424d7295c705acf6) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2025 (code TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **51 questions** ; les données sont rassemblées en fin de sujet.

- **Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie (Q1 à Q26)** : cristallographie et densité de la chaux vive CaO (structure type NaCl), décomposition thermique de la calcite (thermochimie, variance, pression de CO₂ à l'équilibre), extinction de la chaux (bilan thermique, solubilité de Ca(OH)₂), diagramme E–pH du zinc et précipitation de Zn(OH)₂ en réacteur ouvert parfaitement agité (bilan de matière, temps de passage), adsorption des métaux sur plantes broyées (modèle de Langmuir), puis osmose à pression retardée (potentiels chimiques, pression osmotique, limite des 29 bars) et pile à électrodialyse inverse (couple AgCl/Ag, réactions d'électrodes).
- **Problème 2 — Synthèse du (−)-spirangien A (Q27 à Q51)** : stéréochimie (pouvoir rotatoire, centres stéréogènes, descripteurs CIP), estérification de Fischer de l'acide malique, réduction sélective d'un ester par le borane (mécanisme, régiosélectivité, contrôle orbitalaire puis contrôle de charge), protection/déprotection (TBS, méthylation), oxydation de Swern, formation de l'iodure vinylique (Z) et attribution RMN, puis réactifs organométalliques (magnésien), ligands (TMEDA, AsPh₃), couplage croisé catalysé au fer (cycle catalytique) et proposition de synthèse multi-étapes.

## Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie

**Partie I — Le traitement de l'eau usée**

**I.1 — Traitement par chaulage**

**I.1.1 — Étude de la chaux vive**

### Q1
#### Solution
La chaux vive adopte la structure **type NaCl (roche sel)** : les anions O²⁻ forment le réseau cubique faces centrées et les cations Ca²⁺ occupent tous les sites octaédriques.

```text
      z = 0          z = a/2         z = a
      O  Ca  O       Ca  O  Ca       O  Ca  O
      Ca  O  Ca      O  Ca  O        Ca  O  Ca
      O  Ca  O       Ca  O  Ca       O  Ca  O

O = O²⁻, Ca = Ca²⁺. Les trois coupes sont vues dans le même sens.
Les lignes et les colonnes sont espacées de a/2.
```

### Q2
#### Solution
Chaque ion est entouré de 6 contre-ions disposés aux sommets d'un octaèdre : la **coordinence est 6** (structure 6:6).

Population d'une maille : anions : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; cations : $12\times\frac{1}{4} + 1 = 4$.

$$\boxed{Z = 4\ \text{unités CaO par maille}}$$

### Q3
#### Solution
Dans cette structure, les ions se touchent suivant une arête de la maille.

$$\begin{aligned}
a &= 2\,(r_{\mathrm{Ca^{2+}}}+r_{\mathrm{O^{2-}}})\\
  &= 2\times(100+140)\ \mathrm{pm}\\
  &= 480\ \mathrm{pm}\\
  &= 4{,}80\times10^{-10}\ \mathrm{m}.
\end{aligned}$$

La masse volumique vaut $\rho = \dfrac{ZM}{N_A a^3}$ :

$$\rho = \frac{4\times56{,}1\times10^{-3}}{6{,}02\times10^{23}\times(4{,}80\times10^{-10})^3} = 3{,}37\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d = \frac{\rho}{\rho_{\mathrm{eau}}} \approx 3{,}37 \approx 3{,}4}$$

Cette densité est cohérente avec la valeur annoncée.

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

Le système est **monovariant**. Le CO₂ est le seul gaz et les deux solides sont purs. Les deux paramètres intensifs $T$ et $P$ sont donc liés par l'unique relation $P/p^\circ=K^\circ(T)$ à l'équilibre. Une fois la pression fixée à 1 bar, il ne reste aucun degré de liberté pour la coexistence des trois phases.

### Q7
#### Solution
**Approximations** : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de la température (approximation d'Ellingham), CO₂ assimilé à un gaz parfait, solides purs d'activité 1, pression standard $p^\circ = 1$ bar.

$$\Delta_r S^\circ = 213{,}6 + 39{,}7 - 92{,}9 = 160{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(T) \approx \Delta_r H^\circ - T\,\Delta_r S^\circ$$

À $T = 900\ ^\circ\mathrm{C} = 1173\ \mathrm{K}$ :

$$\Delta_r G^\circ(1173\ \mathrm K)\simeq (180\,000-1173\times160{,}4)\ \mathrm{J\cdot mol^{-1}}\simeq -8\,149\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ(1173\ \mathrm{K}) = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{8\,149}{8{,}31\times1173}\right) \approx 2{,}3$$

$$\boxed{p_{\mathrm{CO_2},\text{éq}} = K^\circ\,p^\circ \approx 2{,}3\ \mathrm{bar}}$$

À 900 °C, la pression d'équilibre de 2,3 bar est supérieure à la pression imposée. Dans le réacteur initialement vide, le CO₂ est le seul gaz. Tant que les deux solides coexistent à 1 bar, $Q_r=p_{\mathrm{CO_2}}/p^\circ=1<K^\circ$, donc $\Delta_r G<0$.

La décomposition se poursuit jusqu'à épuisement de la calcite. Il y a **rupture de l'équilibre** par disparition d'une phase solide. Le choix de 900 °C permet ainsi une conversion complète à 1 bar. Ce calcul thermodynamique ne renseigne pas sur la vitesse.

**I.1.2 — Obtention de la chaux éteinte**

### Q8
#### Solution
Avec $\rho_{\mathrm{eau}}\simeq 1\ \mathrm{kg\cdot L^{-1}}$, on obtient $n_{\mathrm{H_2O}}=600\,000/18{,}0\simeq 33\,333\ \mathrm{mol}$ et $n_{\mathrm{CaO}}=100\,000/56{,}1\simeq 1\,783\ \mathrm{mol}$. La réaction étant équimolaire, CaO est limitant.

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{Ca(OH)_2}) - \Delta_f H^\circ(\mathrm{CaO}) - \Delta_f H^\circ(\mathrm{H_2O(l)}) = -986 + 635 + 285$$

$$\Delta_r H^\circ = -66\ \mathrm{kJ\cdot mol^{-1}}$$

La transformation est monobare et adiabatique, donc $\Delta H=0$ en négligeant tout travail autre que celui des forces de pression. On choisit un chemin fictif où la réaction se déroule à 298 K, puis le milieu final, constitué de Ca(OH)₂ et de l'eau en excès, s'échauffe à capacités thermiques constantes, sans vaporisation.

$$n_{\mathrm{CaO}}\,\Delta_r H^\circ + \Big[n_{\mathrm{Ca(OH)_2}}C_p^\circ(\mathrm{Ca(OH)_2}) + n_{\mathrm{H_2O,rest}}C_p^\circ(\mathrm{H_2O})\Big](T_f - 298\ \mathrm K) = 0$$

$$T_f \simeq 298 + \frac{1\,783\times66\times10^{3}}{1\,783\times87{,}5 + 31\,551\times33{,}6}\quad\text{(en K)}$$

$$T_f-298\ \mathrm K\simeq 96{,}7\ \mathrm K$$

$$\boxed{T_f \approx 395\ \mathrm{K} \approx 122\ ^\circ\mathrm{C}}$$

Ce résultat utilise la valeur imprimée $C_p^\circ(\mathrm{H_2O}(\ell))=33{,}6\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$. Il suppose une pression suffisante pour maintenir l'eau liquide. À 1 bar, avec cette donnée, le mélange atteindrait l'ébullition vers 373 K et une partie de l'eau se vaporiserait. Avec la valeur usuelle de l'eau liquide, environ $75{,}3\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, le même bilan donnerait environ 344 K.

**Régulation** — Faire circuler de l'eau froide dans un serpentin et ajuster son débit à la température mesurée. L'ajout progressif de chaux limite la puissance à évacuer mais ne modifie pas à lui seul le bilan adiabatique.

### Q9
#### Solution
Équilibre de dissolution : $\mathrm{Ca(OH)_2(s) \rightleftharpoons Ca^{2+} + 2\,OH^-}$, $K_s = 10^{-5{,}3} = 5{,}0\times10^{-6}$.

En négligeant l'autoprotolyse de l'eau, on a $s=[\mathrm{Ca^{2+}}]$ et $[\mathrm{OH^-}]=2s$. Pour des concentrations en mol/L, il vient $K_s=4s^3$.

$$\begin{aligned}
s &= \left(\frac{K_s}{4}\right)^{1/3}\\
  &\simeq \left(\frac{5{,}0\times10^{-6}}{4}\right)^{1/3}\ \mathrm{mol\cdot L^{-1}}\\
  &\simeq 1{,}08\times10^{-2}\ \mathrm{mol\cdot L^{-1}}.
\end{aligned}$$

$$\boxed{s_m=s\,M(\mathrm{Ca(OH)_2})\simeq 0{,}80\ \mathrm{g\cdot L^{-1}}}$$

pH de la solution saturée : $[\mathrm{OH^-}] = 2s = 2{,}16\times10^{-2}$ mol/L, $\mathrm{pOH} = 1{,}67$ :

$$\boxed{\mathrm{pH} = 14 - \mathrm{pOH} \approx 12{,}3}$$

**I.1.3 — Chaulage d'une eau usée**

### Q10
#### Solution
Lecture du diagramme E–pH (espèces : Zn(s), Zn²⁺(aq), Zn(OH)₄²⁻(aq), Zn(OH)₂(s)) :

- ① = $\mathrm{Zn^{2+}(aq)}$ (domaine acide, haut potentiel) ;
- ② = $\mathrm{Zn(OH)_2(s)}$ (hydroxyde solide) ;
- ③ = $\mathrm{Zn(OH)_4^{2-}(aq)}$ (complexe soluble formé en excès d'ions hydroxyde) ;
- ④ = $\mathrm{Zn(s)}$ (métal, bas potentiel).

Le zinc est au degré 0 dans le métal et au degré +II dans les trois autres espèces. Quand le pH augmente, l'hydroxyde de zinc précipite puis se redissout en milieu très basique en raison de son caractère amphotère.

### Q11
#### Solution
La frontière horizontale Zn²⁺/Zn(s) est tracée pour $c = 1{,}0\times10^{-3}$ mol/L à $-0{,}85$ V. Pour le couple $\mathrm{Zn^{2+}/Zn}$ (2 électrons) :

$$\begin{aligned}
E &= E^\circ + \frac{0{,}06}{2}\log\!\left(\frac{[\mathrm{Zn^{2+}}]}{c^\circ}\right)\\
  &= E^\circ - 0{,}09\ \mathrm V\\
  &= -0{,}85\ \mathrm V.
\end{aligned}$$

$$\boxed{E^\circ(\mathrm{Zn^{2+}/Zn}) = -0{,}76\ \mathrm{V}}$$

### Q12
#### Solution
Les deux frontières échangent $n = 2$ électrons.

Frontière ②/④ : $\mathrm{Zn(OH)_2(s) + 2H^+ + 2e^- \rightleftharpoons Zn(s) + 2H_2O}$ ; la loi de Nernst donne $E = a - \dfrac{0{,}06}{2}\times 2\times\mathrm{pH}$ :

$$\boxed{b = -0{,}06\ \mathrm{V}\ \text{par unité de pH}}$$

Frontière ③/④ — Pour $\mathrm{Zn(OH)_4^{2-} + 2e^- \rightleftharpoons Zn(s) + 4OH^-}$, l'activité du complexe est fixée. Le terme variable vaut $-(0{,}06/2)\times 4\log a(\mathrm{OH^-})$ avec $\log a(\mathrm{OH^-})=\mathrm{pH}-14$.

$$\boxed{d = -0{,}12\ \mathrm{V}\ \text{par unité de pH}}$$

Les données de la figure 1 et les coefficients fournis sont légèrement discordants. À pH 6,50, la droite ②/④ donne $-0{,}82\ \mathrm V$ au lieu des $-0{,}85\ \mathrm V$ de la frontière ①/④. Cet écart ne change pas les pentes déduites des demi-équations.

### Q13
#### Solution
À la jonction des deux frontières obliques, $a+b\,\mathrm{pH}=c+d\,\mathrm{pH}$. Avec les coefficients fournis, la limite entre ② et ③ vaut donc

$$\mathrm{pH}_{2/3}=\frac{c-a}{b-d}\simeq 13{,}8.$$

Le pH de l'effluent dépend de la dose de chaux. Le chaulage vise à dépasser 6,50 pour entrer dans le domaine ②. Même la solution saturée de Q9, de pH 12,3, reste en dessous du seuil de redissolution. L'espèce formée est donc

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
À l'équilibre, $v_{\mathrm{ads}}=v_{\mathrm{des}}$, donc

$$k_{\mathrm{ads}}\,C_e[S_{\mathrm{libre}}]=k_{\mathrm{des}}\,C_{\mathrm{ads}}.$$

Le rapport $C_{\mathrm{ads}}/[S_{\mathrm{libre}}]$ vaut donc $K C_e$, où $K=k_{\mathrm{ads}}/k_{\mathrm{des}}$. On divise les deux termes de la fraction $q_e=C_{\mathrm{ads}}/([S_{\mathrm{libre}}]+C_{\mathrm{ads}})$ par la densité de sites libres.

$$\boxed{q_e = \frac{K\,C_e}{1 + K\,C_e}}$$

Si $C_e$ est exprimée en mg/L, $K$ s'exprime en L/mg.

### Q17
#### Solution
$$\frac{1}{q_e} = \frac{1 + K\,C_e}{K\,C_e} = 1 + \frac{1}{K}\cdot\frac{1}{C_e}$$

$$\boxed{\frac{1}{q_e} = a' + \frac{b'}{C_e}}$$

avec $a' = 1$ et $b' = \dfrac{1}{K}$.

### Q18
#### Solution
À même concentration résiduelle $C_e$, l'adsorption est maximale pour la plus petite valeur de $1/q_e$. À $1/C_e=1\ \mathrm{L\cdot mg^{-1}}$, la droite des disques noirs (Zn) passe au-dessous de celle des carrés vides (Cd), elle-même sous celle des carrés pleins (Cu). Le cation le plus efficacement adsorbé dans ces essais est donc **Zn²⁺**.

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
Notons $n_e$ la quantité d'eau et $n_i$ la quantité totale d'ions. Dans la limite diluée, $n_i\ll n_e$, donc

$$\begin{aligned}
\ln x(\mathrm{H_2O})&=-\ln(1+n_i/n_e)\\
&\simeq -n_i/n_e.
\end{aligned}$$

Avec $V\simeq V^* n_e$, la Q21 donne $\pi\simeq RT\,n_i/V$. Le chlorure de sodium est totalement dissocié. Chaque ion chlorure s'accompagne d'un ion sodium, donc $n_i/V=2C$, où $C=[\mathrm{Cl^-}]$ est exprimée en mol·m⁻³. Dans cette approximation,

$$\boxed{\pi = 2RT\,C}$$

### Q23
#### Solution
Eau de mer à 34 g/L de NaCl : $C = \dfrac{34}{58{,}4} = 0{,}582$ mol/L $= 582$ mol·m⁻³. À $T = 20\ ^\circ\mathrm{C} = 293$ K :

$$\pi \simeq 2\times8{,}31\times293\times\frac{34\,000}{58{,}4}\ \mathrm{Pa}$$

$$\boxed{\pi \simeq 2{,}84\times10^{6}\ \mathrm{Pa}\simeq 28{,}4\ \mathrm{bar}}$$

Cette estimation est proche des 29 bar annoncés pour une salinité approximative. Pour que l'eau migre vers l'eau de mer, il faut $P_1-P_2<\pi$. À l'égalité, le débit net s'annule. Au-delà, le flux s'inverse (osmose inverse). La limite est donc d'origine osmotique.

**II.2 — L'électrodialyse inverse**

### Q24
#### Solution
$\mathrm{AgCl(s) \rightleftharpoons Ag^+ + Cl^-}$, $K_s = 10^{-9{,}7}$.

Pour le couple $\mathrm{AgCl/Ag}$ : $\mathrm{AgCl(s) + e^- \rightleftharpoons Ag(s) + Cl^-}$, avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ et $E = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ ; à l'état standard du couple AgCl/Ag ($[\mathrm{Cl^-}] = 1$ mol/L) :

$$E^\circ(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log K_s$$

$$E^\circ(\mathrm{AgCl/Ag}) = 0{,}80 + 0{,}06\times(-9{,}7)$$

$$\boxed{E^\circ(\mathrm{AgCl/Ag}) = 0{,}22\ \mathrm{V}}$$

### Q25
#### Solution
Notons A le compartiment de droite (anode), C celui de gauche (cathode) et D la solution diluée centrale de la figure 6.

- **Anode (−)** — L'argent s'oxyde au contact des ions chlorure.

$$\mathrm{Ag_{A}(s)+Cl^-_{A}(aq)\longrightarrow AgCl_{A}(s)+e^-}$$

- **Cathode (+)** — Le chlorure d'argent se réduit.

$$\mathrm{AgCl_{C}(s)+e^-\longrightarrow Ag_{C}(s)+Cl^-_{C}(aq)}$$

L'oxydation libère les électrons à droite et la réduction les consomme à gauche. Les électrons circulent donc **de l'anode Ag vers la cathode AgCl** dans le circuit extérieur.

La somme des demi-équations donne

$$\mathrm{Ag_A+Cl^-_A+AgCl_C\longrightarrow AgCl_A+Ag_C+Cl^-_C}.$$

Pour chaque électron échangé, un ion Cl⁻ va de C vers D par l'AEM et un ion Na⁺ de A vers D par la CEM. Le chlorure libéré à la cathode compense donc celui qui quitte C. Les quantités totales de Ag et de AgCl sont conservées, mais le dépôt de AgCl croît à l'anode et diminue à la cathode. Le bilan global en solution est

$$\boxed{\mathrm{Na^+_A+Cl^-_A\longrightarrow Na^+_D+Cl^-_D}}.$$

Les deux compartiments extérieurs contiennent initialement la même solution concentrée. Ce sont les passages sélectifs d'anions à gauche et de cations à droite vers l'eau douce qui tendent à rendre la gauche positive et la droite négative.

### Q26
#### Solution
Lorsque la pile débite, la résistance interne $R$ des solutions et des membranes provoque une **chute ohmique** $RI$. Les surpotentiels d'activation et de concentration diminuent aussi la tension aux bornes. Pour une tension à vide $E_{\mathrm{vide}}$, on peut écrire en décharge

$$U\simeq E_{\mathrm{vide}}-RI-|\eta_{\mathrm{anode}}|-|\eta_{\mathrm{cathode}}|.$$

Même à courant nul, une sélectivité imparfaite des membranes peut réduire la tension à vide par rapport au modèle idéal.

## Problème 2 — Synthèse du (−)-spirangien A

### Q27
#### Solution
Le symbole (−) indique un **pouvoir rotatoire négatif**. Le composé est **lévogyre**. Pour un observateur qui regarde vers la source, le plan de polarisation d'une lumière polarisée rectilignement tourne vers la gauche ($\alpha<0$), dans les conditions de mesure (solvant, température, concentration et longueur d'onde donnés). Ce signe ne préjuge pas de la configuration absolue des centres stéréogènes.

### Q28
#### Solution
La figure 7 comporte **14 carbones tétraédriques à quatre substituants différents**. On en compte 3 sur la chaîne en haut à gauche, 3 dans chacun des deux cycles en dehors du carbone spiro, 1 au centre spiro (les deux chemins par les oxygènes sont différents) et 4 sur la chaîne de droite, dont 3 avant le polyène et 1 portant OMe après celui-ci.

Les **6 doubles liaisons C=C** (une isolée et cinq conjuguées) admettent chacune deux configurations $E/Z$. C'est aussi le cas de la double liaison isolée, dont un carbone porte H et un méthyle, et l'autre un méthyle et le reste de la chaîne.

On a donc **20 sites stéréogènes**. Sans symétrie identifiant deux configurations, le nombre théorique de stéréoisomères de configuration est

$$\boxed{2^{14}\times 2^6=2^{20}=1\,048\,576}.$$

À géométrie des six doubles liaisons fixée, il ne resterait que $2^{14}=16\,384$ configurations.

### Q29
#### Solution
Les trois encadrés de la figure 7 montrent, de gauche à droite,

- un **alcool secondaire** $\mathrm{{-}CH(OH){-}}$,
- un **acétal cyclique** (spirocétal), dont le carbone commun aux deux cycles est lié à deux oxygènes d'éther et à deux carbones,
- un **acide carboxylique** $\mathrm{{-}C(=O)OH}$.

### Q30
#### Solution
Au carbone stéréogène du malate de diméthyle $\mathrm{MeO_2C{-}CH_2{-}CH(OH){-}CO_2Me}$, les priorités CIP sont : 1 = $\mathrm{-OH}$ ; 2 = $\mathrm{-CO_2Me}$ (C lié à O, O, O) ; 3 = $\mathrm{-CH_2CO_2Me}$ (C lié à C, H, H) ; 4 = $\mathrm{-H}$. Sur la figure 8, OH pointe vers l'avant et H vers l'arrière. Le parcours 1 → 2 → 3 est antihoraire, ce qui donne :

$$\boxed{\text{descripteur stéréochimique} = (S)}$$

### Q31
#### Solution
On chauffe l'acide malique à reflux dans un **large excès de méthanol** anhydre, en présence d'une quantité catalytique d'acide sulfurique. La catalyse acide et le chauffage accélèrent l'estérification de Fischer. L'excès de méthanol déplace les deux équilibres vers le diester.

On peut aussi piéger l'eau formée à l'aide d'un tamis moléculaire adapté. L'eau et le méthanol étant miscibles, on ne peut pas les séparer par simple décantation du condensat.

### Q32
#### Solution
On traite le groupe $\mathrm{R{-}CO_2H}$ avec $\mathrm{R=HOOC{-}CH_2{-}CH(OH){-}}$. Chaque étape de l'estérification de Fischer est réversible.

1. **Protonation** du carbonyle. Un doublet libre de son oxygène capte un proton du catalyseur acide. Le carbone de l'ion $\mathrm{R{-}C(=OH^+){-}OH}$ est alors plus électrophile.
2. **Addition** du méthanol. Un doublet de son oxygène attaque le carbone du carbonyle et le doublet $\pi$ se déplace vers l'oxygène. On obtient $\mathrm{R{-}C(OH)_2{-}O^+(H)Me}$.
3. **Transferts de protons** par l'intermédiaire du solvant. Le groupe méthoxy protoné perd un proton et un groupe OH est protoné, donnant $\mathrm{R{-}C(OH)(OH_2^+){-}OMe}$.
4. **Élimination** d'eau. Un doublet de l'oxygène de OH reforme la liaison $\pi$ et le doublet de la liaison C–OH₂⁺ part avec l'eau. Il reste $\mathrm{R{-}C(=OH^+){-}OMe}$.
5. **Déprotonation** par le solvant. On obtient l'ester $\mathrm{R{-}CO_2Me}$ et le catalyseur acide est régénéré.

### Q33
#### Solution
On note $\mathrm{R=MeO_2C{-}CH_2{-}CH(OH){-}}$. Dans le modèle demandé, on représente les transferts d'hydrure par l'action formelle de H⁻, sans attribuer les deux hydrures au NaBH₄ présent en quantité catalytique.

1. **Addition** d'un hydrure sur le carbone de l'ester voisin du groupe OH. Le doublet $\pi$ de C=O se déplace sur l'oxygène.
2. **Élimination** du méthanolate. Un doublet de O⁻ reforme C=O, tandis que le doublet de la liaison C–OMe part avec MeO⁻.

$$\begin{aligned}
\mathrm{R{-}C(=O)OMe+H^-}&\longrightarrow\mathrm{R{-}CH(O^-)(OMe)}\\
\mathrm{R{-}CH(O^-)(OMe)}&\longrightarrow\mathrm{R{-}CHO+MeO^-}.
\end{aligned}$$

3. **Seconde addition** d'hydrure sur le carbonyle de l'aldéhyde, selon le même déplacement des doublets.
4. **Protonation** de l'alcoolate lors du traitement aqueux.

$$\begin{aligned}
\mathrm{R{-}CHO+H^-}&\longrightarrow\mathrm{R{-}CH_2O^-}\\
\mathrm{R{-}CH_2O^-+H_2O}&\longrightarrow\mathrm{R{-}CH_2OH+OH^-}.
\end{aligned}$$

On retrouve **B**, $\mathrm{HOCH_2{-}CH(OH){-}CH_2{-}CO_2Me}$, avec conservation de la configuration au carbone porteur de OH.

### Q34
#### Solution
La réduction est **régiosélective**. Les deux fonctions ester sont de même nature, mais seule celle dont le carbonyle est directement lié au carbone porteur de OH est réduite. L'autre ester reste intact.

### Q35
#### Solution
Sous contrôle orbitalaire, l'interaction dominante est **HO du nucléophile – BV de l'électrophile** : la HO de l'ion BH₄⁻ ($-4{,}0$ eV) interagit avec la BV π*(C=O) de l'aldéhyde (éthanal : 0,82 eV) ou de la cétone (propanone : 0,84 eV). Les écarts valent respectivement 4,82 et 4,84 eV, contre 22,2 et 22,1 eV pour l'interaction inverse. À recouvrements comparables, la première interaction est donc favorisée.

### Q36
#### Solution
La BV de l'ester (éthanoate de méthyle : 1,1 eV) est **plus haute** que celle des aldéhydes/cétones (0,82–0,84 eV) : l'écart HO(BH₄⁻)–BV(ester) vaut 5,1 eV > 4,8 eV, le modèle prévoit une interaction plus faible à recouvrement comparable. De plus, la mésomérie du groupe alcoxy ($n_{\mathrm{O}} \rightarrow \pi^*_{\mathrm{C=O}}$) relève la BV et diminue la charge δ+ du carbone carbonyle, moins électrophile. Ainsi, dans les conditions usuelles de réduction des aldéhydes et des cétones, NaBH₄ seul réduit très difficilement les esters.

### Q37
#### Solution
L'écart entre la HO de AlH₄⁻ et la BV de l'ester vaut $1{,}1-(-5{,}4)=6{,}5\ \mathrm{eV}$, contre 5,1 eV pour BH₄⁻. À recouvrements comparables, le seul critère énergétique prévoirait une interaction moins favorable pour AlH₄⁻, alors que LiAlH₄ réduit efficacement les esters.

On peut proposer un **contrôle de charge**. L'aluminium étant moins électronégatif que le bore, la liaison Al–H est davantage polarisée vers H. L'attraction électrostatique entre cet hydrogène de caractère hydrure et le carbone $\delta^+$ du carbonyle favorise le transfert.

### Q38
#### Solution
On note $\mathrm{R'{-}OH}$ l'alcool primaire de B, avec $\mathrm{R'=MeO_2C{-}CH_2{-}CH(OH){-}CH_2{-}}$. L'équation de la silylation s'écrit

$$\boxed{\mathrm{R'{-}OH+TBSCl+RN\longrightarrow R'{-}O{-}TBS+RNH^++Cl^-}}.$$

Le composé C conserve l'alcool secondaire. L'imidazole RN agit comme **base** en captant l'équivalent de HCl libéré. Il se retrouve sous forme d'ion imidazolium RNH⁺.

### Q39
#### Solution
L'étape B → C **protège sélectivement l'alcool primaire** sous forme d'éther silylé. Ainsi, seul l'alcool secondaire peut être méthylé par Me₃OBF₄ lors de C → D. Le groupe OMe ainsi installé figure dans la cible.

L'étape D → E **libère l'alcool primaire** par action de TBAF/AcOH sans cliver l'éther méthylique. L'alcool primaire peut alors être oxydé en aldéhyde.

### Q40
#### Solution
E → F est une **oxydation** (conversion de groupe fonctionnel) : oxydation ménagée de l'alcool primaire de E en **aldéhyde** par la réaction de **Swern** ((COCl)₂/DMSO/Et₃N, −78 °C), sans sur-oxydation en acide carboxylique. F = $\mathrm{OHC{-}CH(OMe){-}CH_2{-}CO_2Me}$.

### Q41
#### Solution
Le traitement de **E** par l'eau oxygénée conduit, d'après la bande IR, à l'oxydation de l'alcool primaire jusqu'au groupe carboxyle. L'ester méthylique est conservé, de même que la configuration du carbone portant OMe.

$$\boxed{\mathrm{F' = HO_2C{-}CH(OMe){-}CH_2{-}CO_2Me}}$$

La bande large observée vers 3 000 cm⁻¹ est la vibration d'élongation $\nu(\mathrm{O{-}H})$ de l'acide carboxylique, élargie (2 500–3 300 cm⁻¹) par les liaisons hydrogène intermoléculaires.

### Q42
#### Solution
Le composé G est $\mathrm{MeO_2C{-}CH_2{-}CH(OMe){-}CH{=}CH{-}I}$ (double liaison (Z)). Attributions (notations de la figure 9 : Ha et Hb = H vinyliques, Hc = H du CH–OMe, Hd = CH₂) :

- $\delta = 6{,}77$ ppm (dd, $J = 8{,}0$ et 6,0 Hz, 1H) → **Hb** : couplé à Ha (cis, 8,0 Hz) et à Hc (vicinal, 6,0 Hz) ;
- $\delta = 6{,}37$ ppm (d, $J = 8{,}0$ Hz, 1H) → **Ha** (H vinylique porté par le carbone lié à I) : couplé seulement à Hb (cis, 8,0 Hz) ;
- $\delta = 4{,}16$ ppm (td, $J = 7{,}0$ et 6,0 Hz, 1H) → **Hc** (CH–OMe) : triplet (2H de Hd, 7,0 Hz) de doublets (Hb, 6,0 Hz) ;
- $\delta = 2{,}42$ ppm (d, $J = 7{,}0$ Hz, 2H) → **Hd** ($\mathrm{CH_2}$ entre l'ester et Hc), couplé à Hc (7,0 Hz).

Les deux signaux vinyliques dépassent la plage indicative de 4,5 à 6,0 ppm de la table. Ce sont les couplages communs qui lèvent l'ambiguïté. Le signal à 2,42 ppm est dans la plage du CH₂ voisin d'un carbonyle. Les deux Hd sont traités comme un seul groupe de 2 H dans le tableau 2.

**Stéréochimie de la double liaison** : $^{3}J(\mathrm{Ha{-}Hb}) = 8{,}0$ Hz correspond au couplage **cis** (trans = 15 Hz) : la double liaison est de configuration $\boxed{(Z)}$.

### Q43
#### Solution
La base forte $\mathrm{R_2N^-}$ peut arracher le proton du carbone stéréogène en position $\alpha$ de l'aldéhyde de F. On obtient $\mathrm{R_2NH}$ et l'**énolate** représenté par les deux formes mésomères suivantes.

$$\mathrm{OHC{-}C^{-}(OMe){-}CH_2{-}CO_2Me \ \leftrightarrow\ \ ^{-}O{-}CH{=}C(OMe){-}CH_2{-}CO_2Me}$$

La délocalisation de la charge négative entre le carbone et l'oxygène électronégatif du carbonyle stabilise l'anion. Le carbone déprotoné devient trigonal plan. Sa reprotonation peut se faire sur les deux faces et redonner les deux énantiomères de F. Il y a donc un risque de **racémisation**.

### Q44
#### Solution
Regard critique sur cette synthèse multi-étapes :

- **Longueur et rendement** — Sur les six étapes de A à G, le rendement global vaut $0{,}91\times0{,}96\times0{,}53\simeq 46\,\%$. La séquence E → G, à 53 %, occasionne la perte principale. La pose et le retrait du groupe TBS consomment des réactifs sans ajouter d'atomes au produit final.
- **Sélectivité** — La réduction distingue deux esters et la silylation distingue les deux alcools de B. On obtient l'iodure vinylique de configuration (Z).
- **Dangers** — D'après les fiches de la page 15, le chlorure d'oxalyle dégage des gaz toxiques au contact de l'eau, la solution de NaHMDS est très inflammable et suspectée d'être cancérogène, et le complexe borane–diméthylsulfure est reprotoxique.
- **Stéréochimie et coût énergétique** — L'énolisation de F menace sa pureté énantiomérique (Q43). Le maintien des deux dernières étapes à −78 °C puis −100 °C impose un refroidissement coûteux.

### Q45
#### Solution
**Synthèse magnésienne** : on fait réagir un dérivé halogéné R–X avec le magnésium métal Mg° (copeaux) dans un **éther anhydre** (THF ou diéthyléther), sous **atmosphère inerte** (N₂ ou Ar), éventuellement après activation du magnésium (I₂ ou 1,2-dibromoéthane) :

Pour obtenir $\mathrm{CH_2{=}C(CH_3){-}MgBr}$, on emploie du **2-bromoprop-1-ène** et des **copeaux de magnésium**.

$$\mathrm{CH_2{=}C(CH_3){-}Br + Mg \xrightarrow{THF\ anhydre} CH_2{=}C(CH_3){-}MgBr}$$

On ajoute progressivement le bromure au magnésium sous agitation, dans de la verrerie sèche munie d'un réfrigérant, sous atmosphère inerte. Le THF anhydre coordonne le magnésium. Toute trace d'eau risquerait de protoner l'organomagnésien.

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

Selon le modèle VSEPR, les trois liaisons et le doublet non liant donnent le type AX₃E et une géométrie **pyramidale trigonale** autour de l'arsenic.

### Q47
#### Solution
- **TMEDA** : deux atomes d'azote donneurs → ligand **bidentate** (chélate à 5 chaînons avec le métal) ;
- **AsPh₃** : un seul site donneur (le doublet de l'arsenic) → ligand **monodentate**, encombré.

Toutes choses égales par ailleurs, les complexes formés avec le **TMEDA sont plus stables** que ceux formés avec AsPh₃ : c'est l'**effet chélate** (avantage entropique + coordination simultanée des deux azotes).

### Q48
#### Solution
La figure 11 met en jeu $\mathrm{Br{-}CH_2{-}CH_2{-}Ph}$ et le magnésien de la Q45. Le fer est régénéré. Le bilan du couplage est

$$\boxed{\begin{aligned}
&\mathrm{CH_2{=}C(CH_3){-}MgBr+Br{-}CH_2{-}CH_2{-}Ph}\\
&\quad\xrightarrow{\mathrm{FeL_2\ (cat.)}}\mathrm{CH_2{=}C(CH_3){-}CH_2{-}CH_2{-}Ph+MgBr_2}.
\end{aligned}}$$

### Q49
#### Solution
T est formé à l'étape (a), avant l'arrivée du magnésien. Le fer s'insère dans la liaison C–Br. Il porte donc un ligand bromure et le groupe 2-phényléthyle en plus des deux ligands L.

$$\boxed{\mathrm{T=[Fe^{II}L_2(Br)(CH_2CH_2Ph)]}}$$

Les deux ligands L sont neutres. Le bromure et le groupe alkyle comptent chacun pour une charge formelle −1, d'où le degré d'oxydation +II du fer.

### Q50
#### Solution
- **(a) Addition oxydante** de la liaison C–Br sur le fer(0). Le fer passe au degré +II dans T.
- À l'étape (b), la transmétallation remplace le bromure de T par le groupe $\mathrm{{-}C(CH_3){=}CH_2}$ et libère $\mathrm{MgBr_2}$.
- **(c) Élimination réductrice**. Les deux groupes carbonés portés par le fer se lient, ce qui libère le produit de Q48 et régénère le complexe de fer(0) $\mathrm{FeL_2}$.

### Q51
#### Solution
J porte encore une liaison carbone–étain. En écrivant $\mathrm{J=Bu_3Sn{-}R'}$, on a

$$\mathrm{R'={-}(CH{=}CH)_4{-}CH(OMe){-}CH_2{-}CO_2Me}.$$

Depuis l'extrémité portant l'étain, les quatre doubles liaisons de J sont de configurations (E), (Z), (E), (Z). Il faut former la cinquième, de configuration (Z), à partir de l'alcool primaire de K.

1. **Différencier les alcools de K.** On peut protéger temporairement l'alcool primaire par TBSCl et imidazole comme pour B → C, puis acétyler les trois alcools secondaires avec l'anhydride éthanoïque en présence de pyridine. Le traitement par TBAF/AcOH comme pour D → E libère l'alcool primaire. On note cet intermédiaire $\mathrm{R{-}CH_2OH}$.
2. **Former l'aldéhyde** $\mathrm{R{-}CHO}$ par l'oxydation de Swern de E → F, avec chlorure d'oxalyle, DMSO et triéthylamine à −78 °C.
3. **Former l'iodure vinylique** $\mathrm{(Z){-}R{-}CH{=}CH{-}I}$ par analogie avec F → G. Le sel $\mathrm{[Ph_3PCH_2I]^+I^-}$ et NaHMDS dans le mélange THF/HMPA à −100 °C permettent d'ajouter le carbone manquant. Comme en Q43, il faut limiter l'énolisation de l'aldéhyde pour préserver le centre voisin. On retient l'isomère (Z).
4. **Coupler avec J** dans les conditions de Stille du schéma 2, avec $\mathrm{Pd_2(dba)_3}$ et $\mathrm{AsPh_3}$ dans DMF/THF à 20 °C. Les deux carbones vinyliques qui portaient I et SnBu₃ se lient avec conservation de la géométrie des doubles liaisons. En partant du fragment issu de K, on retrouve ainsi la séquence (Z), (E), (Z), (E), (Z) de la figure 7.

$$\mathrm{R{-}CH{=}CH{-}I+Bu_3Sn{-}R'\longrightarrow R{-}CH{=}CH{-}R'+Bu_3SnI}$$

5. **Libérer les alcools et l'acide.** Une hydrolyse basique des trois acétates et de l'ester méthylique, suivie d'une acidification douce du carboxylate, donne le **(−)-spirangien A**. On conserve le spirocétal et les deux éthers méthyliques de la figure 7.

## Bilan

- **Problème 1, I.1 (chaulage)** : CaO = structure type NaCl (coordinence 6, Z = 4, $a = 2(r_+ + r_-) = 480$ pm, $d \approx 3{,}4$) ; calcination $\mathrm{CaCO_3 \rightarrow CaO + CO_2}$, $\Delta_r H^\circ = +180$ kJ/mol, $v = 1$, $p_{\mathrm{CO_2},eq}(1173\ \mathrm{K}) \approx 2{,}3$ bar (approximation d'Ellingham) → décomposition complète à 1 bar.
- **Extinction et solubilité** — $\Delta_r H^\circ = -66$ kJ/mol, $T_f \approx 395$ K (Q8, donnée imprimée, sans vaporisation) ; solubilité de Ca(OH)₂ : $s = (K_s/4)^{1/3} = 1{,}1\times10^{-2}$ mol/L, soit 0,80 g/L, pH ≈ 12,3.
- **Problème 1, I.1.3–I.2 (zinc et adsorption)** : diagramme E–pH du zinc (① Zn²⁺, ② Zn(OH)₂(s), ③ Zn(OH)₄²⁻, ④ Zn ; $E^\circ = -0{,}76$ V ; pentes $-0{,}06$ et $-0{,}12$ V/pH) ; chaulage → précipité de Zn(OH)₂(s) ; réacteur ouvert agité : $\alpha = k\tau/(1+k\tau)$, $V \approx 12$ m³ pour 99 %.
- **Adsorption** — $q_e = KC_e/(1+KC_e)$, $K = k_{\mathrm{ads}}/k_{\mathrm{des}}$, linéarisation $1/q_e = 1 + (1/K)(1/C_e)$. L'ion le plus adsorbé est Zn²⁺.
- **Problème 1, II (énergie osmotique)** : $\mu_{\text{mer}} = \mu^\circ + V^*(P_1 - p^\circ) + RT\ln x_{\mathrm{H_2O}}$ ; migration de l'eau douce vers l'eau de mer ; $\pi = -(RT/V^*)\ln x \approx 2RT[\mathrm{Cl^-}]$ ; $\pi(34\ \mathrm{g/L}, 293\ \mathrm{K}) \approx 28{,}4$ bar (débit net nul) ; pile RED : $E^\circ(\mathrm{AgCl/Ag}) = 0{,}22$ V, anode Ag + Cl⁻ → AgCl + e⁻, cathode AgCl + e⁻ → Ag + Cl⁻, transfert d'ions de l'eau de mer vers l'eau douce, pertes en décharge par chute ohmique et surpotentiels.
- **Problème 2 (synthèse organique)** : (−) = lévogyre ; 14 centres tétraédriques et 6 doubles liaisons stéréogènes, soit $2^{20}$ stéréoisomères ; malate de diméthyle (S) ; estérification de Fischer (MeOH excès + H⁺ + élimination d'eau) ; réduction sélective d'un ester par BH₃/NaBH₄ cat. (régiosélectivité, mécanisme via aldéhyde) ; contrôle orbitalaire (HO(BH₄⁻)–BV(C=O), écart 4,8 eV) vs contrôle de charge pour LiAlH₄ ; protection TBS/imidazole, méthylation, déprotection TBAF ; oxydation de Swern ; H₂O₂ sur E, alcool primaire → acide (ν(O–H) large ~3000 cm⁻¹) ; RMN de G : Ha 6,37 (d, 8,0), Hb 6,77 (dd, 8,0/6,0), Hc 4,16 (td, 7,0/6,0), Hd 2,42 (d, 7,0), $J_{cis} = 8$ Hz → double liaison (Z) ; énolate de F (stabilisé par mésomérie, risque de racémisation) ; magnésien (R–X + Mg, THF anhydre, inerte) ; AsPh₃ pyramidal (AX₃E), TMEDA bidentate (effet chélate) ; couplage de Kumada au fer entre CH₂=C(CH₃)MgBr et BrCH₂CH₂Ph par addition oxydante (T = [FeL₂(Br)(CH₂CH₂Ph)]), transmétallation puis élimination réductrice. En Q51, l'iodure vinylique dérivé de K est couplé à J par réaction de Stille.
