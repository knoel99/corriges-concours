# Mines-Ponts PSI — Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2017 : durée 1 h 30, calculatrice et tout dispositif électronique interdits, énoncé de 6 pages de texte. Le sujet, intitulé « Autour du silicium », est un seul problème de **23 questions** en quatre parties :

- **A — Structure électronique et cristallographie** (Q1–Q5) : configuration électronique de Si, molécules hypervalentes [SiF₅]⁻ et [SiF₆]²⁻, structure diamant (coordinence, paramètre de maille, compacité) ;
- **B — Diagramme binaire Si-Au** (Q6–Q10) : diagramme liquide-solide à eutectique (points A, B, C chiffrés), variance, courbe d'analyse thermique, règle des moments ;
- **C — Diagramme potentiel-pH du silicium** (Q11–Q15) : espèces Si(s), H₄SiO₄, H₃SiO₄⁻, H₂SiO₄²⁻, loi de Nernst, concentration de tracé, pKa, pentes des frontières redox ;
- **D — Oxydation du silicium** (Q16–Q23) : constante d'équilibre de Si + O₂ = SiO₂, modèle cinétique de croissance de la couche de SiO₂ (régimes linéaire puis parabolique), oxydation passive/active de SiC.

Toutes les données nécessaires figurent en fin d'énoncé ($N_A$, $R$, $F$, $(RT/F)\ln 10 = 0{,}06$ V à 298 K, $r_{Si} = 118$ pm, $E^\circ(\mathrm{H_4SiO_4/Si}) = -0{,}951$ V, enthalpies et entropies standard, $\sqrt{2} \approx 10/7$, $\sqrt{3} \approx 7/4$).

**Limite de la source** : la maille diamant, le diagramme binaire Si-Au, le diagramme E-pH et le schéma du modèle cinétique sont des figures non OCRisées dans l'extraction texte. Pour les questions qui s'y appuient (Q6, Q8–Q10, Q11), la méthode est donnée et la réponse déductible des points chiffrés et des conventions usuelles de tracé ; la limite est signalée dans la revue.

## A — Structure électronique et cristallographie

### Q1
#### Solution
Le silicium est en 3ᵉ ligne et 14ᵉ colonne de la classification à 18 colonnes, donc $Z = 14$. Règles appliquées : principe d'exclusion de Pauli (deux électrons au plus par orbitale, de spins opposés), règle de Klechkowski (remplissage des sous-couches par $(n+l)$ croissants, à $(n+l)$ égal par $n$ croissant) et règle de Hund (les orbitales dégénérées se remplissent d'abord avec des spins parallèles). D'où :

$$\boxed{\mathrm{Si} : 1s^2\,2s^2\,2p^6\,3s^2\,3p^2}$$

Les électrons de valence sont ceux de la couche externe $n = 3$ :

$$\boxed{n_{\text{valence}} = 4}$$

### Q2
#### Solution
Le silicium possède 4 électrons de valence mais peut engager plus de 8 électrons (hypervalence) :

```text
[SiF5]− :  Si central lié à 5 atomes F par 5 liaisons simples (10 électrons autour
           de Si) ; chaque F porte 3 doublets non liants.
           Charge formelle de Si : CF = 4 − 0 − 5 = −1 (cohérent avec la charge −1).
           VSEPR AX5 : bipyramide trigonale (3 F équatoriaux, 2 F axiaux).

                F(ax)
                 |
        F — Si — F        (3 F dans le plan équatorial)
                 |
                F(ax)

[SiF6]2− : Si central lié à 6 atomes F par 6 liaisons simples (12 électrons autour
           de Si) ; charge formelle de Si : CF = 4 − 6 = −2 (cohérent avec 2−).
           VSEPR AX6 : octaèdre.
```

### Q3
#### Solution
**Coordinence** : nombre de plus proches voisins d'un atome dans la structure. Dans la structure diamant, chaque atome de Si est lié tétraédriquement à 4 atomes de Si :

$$\boxed{\text{coordinence} = 4}$$

La maille cubique conventionnelle contient les 4 atomes du réseau cubique à faces centrées (8 coins × 1/8 + 6 faces × 1/2) plus les 4 atomes occupant un site tétraédrique sur deux :

$$\boxed{N = 4 + 4 = 8\ \text{atomes par maille}}$$

### Q4
#### Solution
Méthode : dans la structure diamant, les atomes les plus proches sont en contact le long de la liaison tétraédrique. Un atome du réseau CFC (coin de la maille) et son voisin du site tétraédrique (position $(1/4, 1/4, 1/4)$) sont à la distance $a\sqrt{3}/4$, égale à $2r_{Si}$ :

$$2r_{Si} = \frac{a\sqrt{3}}{4}$$

$$a = \frac{8r_{Si}}{\sqrt{3}} = \frac{8 \times 118\ \text{pm}}{\sqrt{3}}$$

Avec l'approximation $\sqrt{3} \approx 7/4$ fournie en données :

$$\boxed{a \approx \frac{8 \times 118 \times 4}{7} \approx 539\ \text{pm} \approx 5{,}4\times10^{-10}\ \text{m}}$$

### Q5
#### Solution
La compacité est le rapport du volume des atomes au volume de la maille, avec 8 atomes de rayon $r_{Si}$ par maille de paramètre $a$ :

$$C = \frac{8 \times \frac{4}{3}\pi r_{Si}^3}{a^3}$$

En remplaçant $a = 8r_{Si}/\sqrt{3}$ :

$$\boxed{C = \frac{\pi\sqrt{3}}{16} \approx 0{,}34}$$

**Commentaire** : cette compacité est très inférieure à 0,74 (structures compactes CFC ou hexagonale compacte). La structure diamant est une structure **ouverte**, due au caractère directionnel des liaisons covalentes tétraédriques.

## B — Diagramme binaire Si-Au

Points remarquables : A$(0\,;\,1416{,}2\ ^\circ\text{C})$ (fusion de Si pur), B$(0{,}8\,;\,363{,}5\ ^\circ\text{C})$ (eutectique) et C$(1\,;\,1064{,}2\ ^\circ\text{C})$ (fusion de Au pur).

### Q6
#### Solution
Affectation usuelle des zones du diagramme à eutectique (lecture de la figure) :

| Zone | Espèces présentes |
|---|---|
| 1 | liquide L seul |
| 2 | L + Si(s) |
| 3 | L + Au(s) |
| 4 | Si(s) + Au(s) |

Justification : au-dessus des branches de liquidus [AB] et [BC], une seule phase liquide ; sous l'horizontale eutectique, les deux solides coexistent ; entre les deux, le liquide coexiste avec le solide primaire (Si à gauche de B, Au à droite de B).

### Q7
#### Solution
Règle des phases à pression fixée pour un système binaire ($C = 2$) : $v = C - \varphi + 1 = 3 - \varphi$, où $\varphi$ est le nombre de phases.

- zone 1 (une phase L) : $\varphi = 1$ → $\boxed{v = 2}$ ($T$ et $x_{Au}$ ajustables indépendamment) ;
- zones 2, 3 et 4 (deux phases) : $\varphi = 2$ → $\boxed{v = 1}$ ($T$ et la composition du liquide sont liées par le liquidus) ;
- point B : trois phases L + Si(s) + Au(s) coexistent, $\varphi = 3$ → $\boxed{v = 0}$ : à pression fixée, le point B est **invariant** ($T = 363{,}5\ ^\circ\text{C}$ et $x_{Au} = 0{,}8$ imposés).

### Q8
#### Solution
Pour $x_{Au} = 0{,}25$ à 1300 °C, le système démarre en zone 1 (liquide seul). Allure de la courbe de refroidissement $T = f(t)$ :

```text
θ (°C)
1300 ┤●─╮
     │  ╲   zone 1 : L seul (pente forte)
     │   ╲
 ≈1090┤    ●  cassure de pente au liquidus : cristallisation primaire de Si(s)
     │     ╲ zone 2 : L + Si(s) (pente affaiblie par la chaleur latente)
     │      ╲
 363,5┤───────┴──────────  palier eutectique (v = 0) : L → Si + Au
     │       ╲ zone 4 : Si(s) + Au(s) (pente forte)
   0 ┼────────────────────────────► t
```

Justification des changements de pente : lors d'un changement de phase à $v = 1$ (liquidus), la chaleur latente libérée ralentit le refroidissement (cassure de pente) ; à l'eutectique ($v = 0$), la température reste constante tant que du liquide eutectique reste : palier horizontal à 363,5 °C.

La température du liquidus à $x = 0{,}25$ se lit sur la figure ; en modélisant le liquidus par le segment [AB] (seuls points chiffrés fournis), $\theta_l \approx 1416{,}2 + (363{,}5 - 1416{,}2)\times\frac{0{,}25}{0{,}8} \approx 1090\ ^\circ\text{C}$.

### Q9
#### Solution
À 1000 °C, pour $x_0 = 0{,}25$ : on est entre le liquidus et l'eutectique, donc en **zone 2 : L + Si(s)**. La phase solide est Si quasi pur (solubilité négligeable). La composition du liquide se lit sur le liquidus à 1000 °C ; avec le modèle rectiligne [AB] :

$$x_{L} = 0{,}8 \times \frac{1416{,}2 - 1000}{1416{,}2 - 363{,}5} \approx 0{,}32$$

Règle des moments (les compositions s'entendent en fraction de Au) :

$$f_{Si} = \frac{x_L - x_0}{x_L - 0} = \frac{0{,}32 - 0{,}25}{0{,}32} \approx 0{,}21$$

$$\boxed{\text{À 1000 °C : environ 79\,\% de liquide } (x_{Au} \approx 0{,}32)\text{ et 21\,\% de Si(s) pur}}$$

### Q10
#### Solution
En chauffant le mélange $x_{Au} = 0{,}5$ depuis l'ambiante (zone 4 : Si(s) + Au(s)), le palier intervient à la température **eutectique** :

$$\boxed{\theta_{\text{palier}} = 363{,}5\ ^\circ\text{C}}$$

À la fin du palier, la phase solide Au est entièrement consommée et il reste du Si(s) (car $x_0 = 0{,}5 < x_B = 0{,}8$) ; le liquide a la composition eutectique $x_{Au} = 0{,}8$. Règle des moments :

$$f_L = \frac{x_0}{x_B} = \frac{0{,}5}{0{,}8} = 0{,}625$$

$$\boxed{\text{Fin du palier : 62,5 \% de liquide } (x_{Au} = 0{,}8)\text{ et 37,5 \% de Si(s)}}$$

## C — Diagramme potentiel-pH du silicium

Espèces : Si(s), H₄SiO₄, H₃SiO₄⁻, H₂SiO₄²⁻. Points : D$(0{,}0\,;\,-0{,}996\ \text{V})$, E$(9{,}8\,;\,-1{,}584\ \text{V})$, F$(13{,}1\,;\,-1{,}832\ \text{V})$, G$(14{,}0\,;\,-1{,}913\ \text{V})$.

### Q11
#### Solution
À pH fixé, l'espèce la plus oxydée (Si au degré +IV) occupe le domaine supérieur et Si(s) le domaine inférieur à la ligne brisée D-E-F-G ; en pH croissant, H₄SiO₄ se déprotonne successivement. Affectation :

- domaine 5 : **Si(s)** ;
- domaine 6 : **H₄SiO₄** (au-dessus de (DE), pH < 9,8 — cohérent avec l'énoncé : $C_6$ est la concentration de l'espèce 6) ;
- domaine 7 : **H₃SiO₄⁻** (9,8 < pH < 13,1) ;
- domaine 8 : **H₂SiO₄²⁻** (pH > 13,1).

### Q12
#### Solution
Demi-équation du couple H₄SiO₄/Si :

$$\mathrm{H_4SiO_4 + 4H^+ + 4e^- = Si(s) + 4H_2O}$$

Loi de Nernst à 298 K (activité de Si(s) et de l'eau égales à 1) :

$$E = E^\circ + \frac{0{,}06}{4}\log\left([\mathrm{H_4SiO_4}]\,[\mathrm{H^+}]^4\right)$$

$$E = E^\circ - 0{,}06\,\mathrm{pH} + \frac{0{,}06}{4}\log C_6$$

Par identification avec $E = a + b\,\mathrm{pH} + c\log C_6$ :

$$\boxed{a = E^\circ(\mathrm{H_4SiO_4/Si}) = -0{,}951\ \text{V}}$$

$$\boxed{b = -0{,}06\ \text{V}}$$

$$\boxed{c = +\frac{0{,}06}{4} = +0{,}015\ \text{V}}$$

### Q13
#### Solution
Le point D$(0\,;\,-0{,}996\ \text{V})$ appartient à la droite (DE) :

$$-0{,}996 = -0{,}951 + 0{,}015\log C_6$$

$$\log C_6 = \frac{-0{,}045}{0{,}015} = -3$$

$$\boxed{C_{\text{tracé}} = 10^{-3}\ \text{mol}\cdot\text{L}^{-1}}$$

(Contrôle avec E : $-0{,}951 - 0{,}06\times9{,}8 + 0{,}015\times(-3) = -1{,}584$ V.)

### Q14
#### Solution
Les verticales passant par E (pH = 9,8) et F (pH = 13,1) séparent les domaines acido-basiques tracés à la concentration $C = 10^{-3}$ mol/L. À la frontière entre deux espèces acido-basiques, $[\text{acide}] = [\text{base}]$, donc $\mathrm{pH} = \mathrm{p}K_a$ :

$$\boxed{\mathrm{p}K_{a1}(\mathrm{H_4SiO_4/H_3SiO_4^-}) = 9{,}8}$$

$$\boxed{\mathrm{p}K_{a2}(\mathrm{H_3SiO_4^-/H_2SiO_4^{2-}}) = 13{,}1}$$

### Q15
#### Solution
La droite (EF) borde les domaines de Si(s) et de H₃SiO₄⁻ : couple H₃SiO₄⁻/Si, de demi-équation $\mathrm{H_3SiO_4^- + 5H^+ + 4e^- = Si + 4H_2O}$ (5 protons échangés pour 4 électrons), d'où une pente de $-\frac{5}{4}\times0{,}06$ :

$$\boxed{p_{EF} = -0{,}075\ \text{V par unité de pH}}$$

La droite (FG) borde les domaines de Si(s) et de H₂SiO₄²⁻ : couple H₂SiO₄²⁻/Si, de demi-équation $\mathrm{H_2SiO_4^{2-} + 6H^+ + 4e^- = Si + 4H_2O}$ (6 protons pour 4 électrons) :

$$\boxed{p_{FG} = -0{,}09\ \text{V par unité de pH}}$$

Contrôle numérique avec les coordonnées : pente de (EF) $= \frac{-1{,}832+1{,}584}{13{,}1-9{,}8} = -0{,}075$ V/pH ; pente de (FG) $= \frac{-1{,}913+1{,}832}{14{,}0-13{,}1} = -0{,}09$ V/pH.

## D — Oxydation du silicium

### Q16
#### Solution
Pour $\mathrm{Si(s) + O_2(g) = SiO_2(s)}$ :

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{SiO_2}) = -904\ \text{kJ}\cdot\text{mol}^{-1}$$

$$\Delta_r S^\circ = S_m^\circ(\mathrm{SiO_2}) - S_m^\circ(\mathrm{Si}) - S_m^\circ(\mathrm{O_2}) = 47 - 19 - 205 = -177\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -904\,000 - 298\times(-177) \approx -8{,}51\times10^{5}\ \text{J}\cdot\text{mol}^{-1}$$

$$
\log_{10} K^\circ = \frac{-\Delta_r G^\circ}{RT\ln 10} = \frac{851\,254}{8{,}3 \times 298 \times 2{,}303} \approx 149{,}5$$

$$\boxed{K^\circ(298\ \text{K}) \approx 10^{149{,}5} \approx 3\times10^{149}}$$

**Commentaire** : $K^\circ$ est énorme, l'oxydation de Si en SiO₂ est quasi totale à 298 K. Variation avec la température : d'après van't Hoff, $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; la réaction étant exothermique ($\Delta_r H^\circ < 0$), $K^\circ$ **diminue** quand $T$ augmente, tout en restant gigantesque.

### Q17
#### Solution
Hypothèse simple : régime stationnaire, donc profil de concentration de O₂ **linéaire** dans la couche d'oxyde (loi de Fick) :

$$\boxed{j_1 = D\,\frac{C_0 - C_i}{x}}$$

### Q18
#### Solution
En régime stationnaire, le flux de molécules est conservé : $j_2 = j_1$, avec $j_2 = kC_i$ :

$$kC_i = D\frac{C_0 - C_i}{x}$$

$$C_i = \frac{DC_0}{D + kx}$$

$$\boxed{j_2 = kC_i = \frac{kDC_0}{D + kx} = \frac{C_0}{\dfrac{x}{D} + \dfrac{1}{k}}}$$

### Q19
#### Solution
La réaction $\mathrm{Si + O_2 \to SiO_2}$ consomme **une molécule de O₂ par unité SiO₂ formée**. L'avancée $dx$ de l'interface en $dt$ forme un volume $dx$ par unité de surface, contenant $N\,dx$ unités SiO₂, donc consomme $N\,dx$ molécules de O₂ :

$$\boxed{j_2 = N\,\frac{dx}{dt}}$$

### Q20
#### Solution
En égalant les deux expressions de $j_2$ :

$$N\frac{dx}{dt} = \frac{kDC_0}{D + kx}$$

$$dt = \frac{N(D + kx)}{kDC_0}\,dx$$

Intégration avec $x = 0$ à $t = 0$ :

$$\boxed{t = f(x) = \frac{N}{C_0}\left(\frac{x}{k} + \frac{x^2}{2D}\right)}$$

Comportements selon l'épaisseur :

- couche mince ($kx \ll D$) : $t \approx \dfrac{ND}{kC_0}\,x$, donc $x$ croît **linéairement** en $t$ (régime cinétique, limité par la réaction à l'interface Si/SiO₂) ;
- couche épaisse ($kx \gg D$) : $t \approx \dfrac{Nx^2}{2DC_0}$, donc $x^2 \propto t$, soit $x \propto \sqrt{t}$ (régime diffusionnel, **loi parabolique** de Deal et Grove).

### Q21
#### Solution
L'oxydation **passive** est la réaction (2) :

$$\mathrm{SiC(s) + \frac{3}{2}O_2(g) = SiO_2(s) + CO(g)}$$

Justification : elle produit une couche **solide** de SiO₂ qui recouvre la surface et la protège (passivation) ; la réaction (1) ne produit que des espèces gazeuses (SiO, CO), qui s'échappent : la surface reste vive, c'est l'oxydation **active**.

### Q22
#### Solution
Les deux paramètres déterminants du régime d'oxydation observé sont :

- la **température** $T$ ;
- la **pression partielle de dioxygène** $p_{O_2}$.

À haute température et faible $p_{O_2}$, SiO est stable et l'oxydation est active ; à température modérée et $p_{O_2}$ suffisante, la couche de SiO₂ se forme et l'oxydation est passive.

### Q23
#### Solution
Mode d'oxydation passif de SiC : O₂ diffuse de la phase gazeuse à travers la couche de SiO₂ jusqu'à l'interface SiO₂/SiC où il réagit ; le CO formé diffuse en sens inverse vers la surface. Schéma :

```text
        phase gaz
   O2 ───────────────►  interface gaz / SiO2
   ◄──────────────  CO (et CO2)   ← CO formé à l'interface, rejeté vers le gaz
   ───────────  couche de SiO2 (épaisseur x)  ───────────
        flux de O2 dans SiO2 :  j = D(C0 − Ci)/x  (vers le bas)
        flux de CO dans SiO2  :  vers le haut
   ───────────  interface SiO2 / SiC  ───────────
        réaction : SiC + 3/2 O2 → SiO2 + CO
   ───────────  substrat SiC  ───────────
```

La couche de SiO₂ croît donc par consommation de SiC à l'interface interne, tandis que O₂ arrive et CO repart à travers elle.

## Bilan

- **A (structure)** : Si : $1s^2 2s^2 2p^6 3s^2 3p^2$, 4 électrons de valence ; hypervalence ([SiF₅]⁻ : 10 e⁻, bipyramide trigonale ; [SiF₆]²⁻ : 12 e⁻, octaèdre) ; structure diamant : coordinence 4, 8 atomes/maille, $a = 8r_{Si}/\sqrt{3} \approx 539$ pm, compacité $C = \pi\sqrt{3}/16 \approx 0{,}34$ (structure ouverte).
- **B (diagramme Si-Au)** : variance à $P$ fixée $v = 3 - \varphi$ ; eutectique en B$(0{,}8\,;\,363{,}5\ ^\circ\text{C})$, $v = 0$ ; refroidissement de $x = 0{,}25$ : cassure de pente au liquidus, palier à 363,5 °C ; à 1000 °C : liquide ($x_{Au} \approx 0{,}32$) + ≈ 21 % de Si(s) ; chauffage de $x = 0{,}5$ : palier à 363,5 °C, fin du palier : 62,5 % de liquide ($x = 0{,}8$) + 37,5 % de Si(s).
- **C (E-pH)** : $E = -0{,}951 - 0{,}06\,\mathrm{pH} + 0{,}015\log C_6$ ; concentration de tracé $10^{-3}$ mol/L ; $\mathrm{p}K_{a1} = 9{,}8$, $\mathrm{p}K_{a2} = 13{,}1$ ; pentes des frontières redox : $-\frac{m}{4}\times0{,}06$ V/pH avec $m$ protons échangés ($-0{,}075$ puis $-0{,}09$ V/pH).
- **D (oxydation)** : $K^\circ(298\ \text{K}) \approx 10^{149{,}5}$, décroît avec $T$ (van't Hoff, réaction exothermique) ; $j_2 = \dfrac{C_0}{x/D + 1/k}$ ; $t = \dfrac{N}{C_0}\left(\dfrac{x}{k} + \dfrac{x^2}{2D}\right)$ : croissance linéaire (interface) puis parabolique $x \propto \sqrt{t}$ (diffusion) ; oxydation passive de SiC = réaction (2), pilotée par $T$ et $p_{O_2}$.
- **Limites** : figures non OCRisées (diagrammes binaire et E-pH, schéma cinétique) → zones affectées par lecture usuelle, liquidus modélisé rectiligne [AB]/[BC] à partir des seuls points chiffrés ; détail dans la revue.
