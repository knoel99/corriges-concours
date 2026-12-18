# Mines-Ponts MP — Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/01e2d02548718d14551f6425ab9d8a4f11703775#diff-4d37ebd36bfffa61079d3a41baa43cea9719a27fd62c37280f065c5219026752) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière MP, session 2020 (durée 1 h 30, calculatrice et tout dispositif électronique interdits). Le sujet, « Le gadolinium », comporte **22 questions** réparties en trois parties :

- **Partie A — L'ion Gd³⁺ (Q1 à Q11)** : structure électronique de l'atome et de l'ion, acidobasicité du chrome azurol S (diagramme de prédominance), complexation suivie par spectrophotométrie UV-visible (loi de Beer-Lambert, détermination de la stœchiométrie), constante d'équilibre et constante conditionnelle ;
- **Partie B — Le gadolinium métal (Q12 à Q18)** : maille cubique centrée (coordinence, masse volumique, rayon atomique), préparation du chlorure mixte puis du chlorure anhydre, réduction par le calcium et enthalpie libre standard (approximation d'Ellingham), purification sous vide ;
- **Partie C — Électrodéposition cathodique d'hydroxyde de gadolinium (Q19 à Q22)** : produit de solubilité et pH de précipitation, électrolyse de l'eau à la cathode, cellule à trois électrodes, comparaison de potentiels standard.

**Lectures graphiques** : les valeurs tirées des figures 1 et 2 du sujet (bande du ligand vers 430 nm, bande du complexe vers 545 nm, absorbance 0,23 à q = 0 et palier vers 1,12, droites qui se coupent en q = 1,5) sont lues à la précision du tracé.

## Partie A — L'ion Gd³⁺

### Q1
#### Solution
Après le xénon ([Xe], Z = 54), la règle de Klechkowski (n + l croissant, puis n croissant) fait remplir d'abord la sous-couche 6s (n + l = 6), puis la 4f (n + l = 7). Les 10 électrons à placer après [Xe] donnent :

$$\boxed{[\mathrm{Xe}]\,4f^{8}\,6s^{2}}$$

(La configuration réelle, donnée dans l'énoncé, est $[\mathrm{Xe}]\,4f^{7}\,5d^{1}\,6s^{2}$ : un électron 4f est promu en 5d.)

### Q2
#### Solution
L'ion Gd³⁺ s'obtient en retirant les trois électrons les plus externes (les deux électrons 6s et l'électron 5d) :

$$\mathrm{Gd^{3+}} : [\mathrm{Xe}]\,4f^{7}$$

La sous-couche 4f à moitié remplie (sept électrons célibataires, énergie d'échange maximale, répartition à symétrie sphérique) est particulièrement stable. Perdre un quatrième électron casserait cette structure (énergie de quatrième ionisation très élevée) : **le degré d'oxydation +3, qui laisse la demi-couche 4f⁷ intacte, est le plus fréquemment observé**.

### Q3
#### Solution
Le chrome azurol S est un tétra-acide H₄Ch dont la première acidité est forte dans l'eau : H₄Ch est totalement dissocié et n'est jamais prédominant sur l'échelle usuelle de pH. Les trois autres équilibres ont pour constantes pKa1 = 2,2, pKa2 = 4,7 et pKa3 = 11,8 :

$$
\begin{aligned}
\mathrm{H_3Ch^-} &\rightleftharpoons \mathrm{H_2Ch^{2-}} + \mathrm{H^+} \quad (\mathrm pK_{a1}=2{,}2) \\
\mathrm{H_2Ch^{2-}} &\rightleftharpoons \mathrm{HCh^{3-}} + \mathrm{H^+} \quad (\mathrm pK_{a2}=4{,}7) \\
\mathrm{HCh^{3-}} &\rightleftharpoons \mathrm{Ch^{4-}} + \mathrm{H^+} \quad (\mathrm pK_{a3}=11{,}8)
\end{aligned}
$$

Diagramme de prédominance (les frontières sont à pH = pKa) :

```
pH      0        2,2         4,7                   11,8        14
        ├────────┼──────────┼──────────────────────┼───────────┤
       H₃Ch⁻    H₂Ch²⁻       HCh³⁻                  Ch⁴⁻
```

À pH 5,9 (tampon utilisé ensuite), l'espèce prédominante est **HCh³⁻** (4,7 < 5,9 < 11,8).

### Q4
#### Solution
La courbe n°1 (chrome azurol S seul) présente une bande intense vers 430 nm et n'absorbe que peu à 545 nm. Au fil des ajouts de Gd³⁺, cette bande diminue (le ligand libre est consommé) et le maximum se décale vers les grandes longueurs d'onde (courbe 3), puis une bande centrée sur **545 nm** apparaît et croît (courbes 4 à 7) : c'est la bande du complexe qui se forme. Les spectres 3 à 7 se croisent à peu près en un même point vers 510 nm (point isosbestique approché) : sur cette série, seules deux espèces absorbantes coexistent, le ligand libre et le complexe. Les spectres 1 et 2 passent nettement plus bas : il n'y a pas de point isosbestique commun à toute la série.

Le complexe absorbe à 545 nm, dans le **vert** ; il apparaît donc de la couleur complémentaire, **rouge violacé (magenta)**. C'est pourquoi le dosage est suivi à 545 nm : à cette longueur d'onde le ligand libre absorbe peu et le complexe absorbe fortement, d'où une absorbance qui croît avec la quantité de gadolinium ajoutée (figure 2).

### Q5
#### Solution
À pH 5,9, l'espèce prédominante du ligand est HCh³⁻ (Q3). L'équation de formation du complexe s'écrit :

$$x\,\mathrm{Gd^{3+}} + y\,\mathrm{HCh^{3-}} \rightleftharpoons [\mathrm{Gd}_x(\mathrm{HCh})_y]^{3x-3y}$$

Lorsque le ligand est en excès (q < x/y) et la réaction quantitative, tout le gadolinium apporté est complexé :

$$
\begin{aligned}
[\mathrm{C}] &= \frac{q\,C_L}{x} \\
[\mathrm{L}] &= C_L - y\,[\mathrm{C}] = C_L\left(1-\frac{y}{x}q\right)
\end{aligned}
$$

Par la loi de Beer-Lambert à 545 nm, avec $A = l\,(\varepsilon_L[\mathrm{L}] + \varepsilon_c[\mathrm{C}])$ :

$$\boxed{A = l\,C_L\left[\varepsilon_L\left(1-\frac{y}{x}q\right)+\frac{\varepsilon_c}{x}\,q\right]}$$

Les ions Gd³⁺ n'absorbant pas, A est une fonction affine de q tant que le ligand est en excès : ordonnée à l'origine $l\,\varepsilon_L\,C_L$ (ligand seul : A ≈ 0,23 pour q = 0 sur la figure 2, le ligand absorbant un peu à 545 nm) et pente $l\,C_L\,(\varepsilon_c - y\,\varepsilon_L)/x$, positive ici puisque l'absorbance croît.

### Q6
#### Solution
Sur la figure 2, l'absorbance à 545 nm croît d'abord linéairement avec q (depuis A ≈ 0,23 à q = 0), puis devient **constante** (palier A ≈ 1,12) au-delà d'un point anguleux : tant que le ligand est en excès, tout le Gd³⁺ ajouté est complexé et $[\mathrm{C}] \propto q$ ; une fois le ligand entièrement consommé, $[\mathrm{C}] = C_L/y$ ne dépend plus de q. Le point anguleux est l'intersection de la droite initiale et du palier tracés sur la figure 2 ; il se lit en q = 1,5 (la courbe expérimentale s'arrondit autour de ce point, la réaction n'étant pas rigoureusement totale). Il correspond au rapport stœchiométrique, où les deux réactifs sont en proportions exactes :

$$
\begin{aligned}
q_{\text{anguleux}} &= \frac{x}{y} \\
&= 1{,}5
\end{aligned}
$$

$$\boxed{2x = 3y}$$

### Q7
#### Solution
Avec les protons, la réaction s'écrit :

$$x\,\mathrm{Gd^{3+}} + y\,\mathrm{HCh^{3-}} + z\,\mathrm{H^+} \rightleftharpoons [\mathrm{Gd}_x(\mathrm{HCh})_y\mathrm{H}_z]^{3(x-y)+z}$$

Tableau d'avancement (volume V, pH maintenu constant par tampon, q = 1,5 = x/y d'après Q6) :

| Espèce | $x\,\mathrm{Gd^{3+}}$ | $y\,\mathrm{HCh^{3-}}$ | $z\,\mathrm{H^+}$ | $[\mathrm{Gd}_x(\mathrm{HCh})_y\mathrm{H}_z]^{3(x-y)+z}$ |
|---|---|---|---|---|
| État initial | $1{,}5\,C_L V$ | $C_L V$ | tampon | 0 |
| Équilibre | $1{,}5\,C_L V - x\xi$ | $C_L V - y\xi$ | tampon | $\xi$ |

L'avancement maximal vaut $\xi_{\max} = C_L V/y = 1{,}5\,C_L V/x$ (les réactifs sont en proportions stœchiométriques puisque q = x/y) ; avec le taux de formation $\alpha = \xi/\xi_{\max}$ et x/y = 1,5, les concentrations à l'équilibre sont :

$$
\begin{aligned}
[\mathrm{Gd^{3+}}] &= 1{,}5\,C_L - \frac{x\,\alpha\,C_L}{y} \\
&= 1{,}5\,C_L\,(1-\alpha) \\
[\mathrm{HCh^{3-}}] &= C_L - y\,\frac{\alpha\,C_L}{y} \\
&= C_L\,(1-\alpha) \\
[\mathrm{C}] &= \frac{\alpha\,C_L}{y}
\end{aligned}
$$

La constante d'équilibre $K_{xyz} = \dfrac{[\mathrm{C}]}{[\mathrm{Gd^{3+}}]^x\,[\mathrm{HCh^{3-}}]^y\,[\mathrm{H^+}]^z}$ devient :

$$
\begin{aligned}
K_{xyz} &= \frac{\alpha\,C_L/y}{\left[1{,}5\,C_L(1-\alpha)\right]^{x}\left[C_L(1-\alpha)\right]^{y}[\mathrm{H^+}]^{z}} \\
&= \alpha\,y^{-1}\,C_L^{\,1-x-y}\,(1{,}5)^{-x}\,(1-\alpha)^{-(x+y)}\,[\mathrm{H^+}]^{-z}
\end{aligned}
$$

Comme $x = 1{,}5\,y$, donc $x+y = 2{,}5\,y$ :

$$\boxed{K_{xyz} = (1{,}5)^{-1{,}5y}\,\alpha\,(1-\alpha)^{-2{,}5y}\,y^{-1}\,C_L^{\,1-2{,}5y}\,[\mathrm{H^+}]^{-z}}$$

### Q8
#### Solution
Avec $x = 3$ et $y = 2$ (plus petits entiers tels que x/y = 1,5), la relation de Q7 donne :

$$K_{32z} = K'_{32z}\,[\mathrm{H^+}]^{-z}$$

$$K'_{32z} = \frac{(1{,}5)^{-3}\,\alpha\,(1-\alpha)^{-5}}{2\,C_L^{4}}$$

**Protocole expérimental** : à q = 1,5 et $C_L$ fixés, on tamponne la solution à différentes valeurs de pH et on mesure l'absorbance A à 545 nm à l'équilibre. Le ligand libre absorbant aussi à cette longueur d'onde, A n'est pas proportionnelle à $\alpha$ mais affine en $\alpha$ (avec $[\mathrm{C}] = \alpha\,C_L/y$ et $[\mathrm{HCh^{3-}}] = C_L(1-\alpha)$) :

$$
\begin{aligned}
A &= A_L + \alpha\,(A_C - A_L) \\
\alpha &= \frac{A - A_L}{A_C - A_L}
\end{aligned}
$$

où $A_L = l\,\varepsilon_L\,C_L$ est l'absorbance du ligand seul et $A_C = l\,\varepsilon_c\,C_L/y$ celle de la complexation totale (palier obtenu avec un excès de Gd³⁺). Chaque mesure fournit $\alpha$, donc une valeur de $K'_{32z}$. Comme :

$$\log K'_{32z} = \log K_{32z} - z\,\mathrm{pH}$$

le graphe $\log K'_{32z} = f(\mathrm{pH})$ est une droite de **pente −z** (d'où z = 3) et d'**ordonnée à l'origine log K₃₂z** (pH = 0), ce qui donne ici (résultats fournis par l'énoncé) :

$$\boxed{z = 3}$$

$$\boxed{\log K_{323} = 16{,}27}$$

Le complexe est $[\mathrm{Gd_3(HCh)_2H_3}]^{6+}$, noté (3,2,3).

### Q9
#### Solution
L'acide malique forme avec Gd³⁺ un complexe **incolore** et beaucoup plus stable que le complexe avec le chrome azurol S (Q11) : dès les premiers ajouts, le malate arrache le Gd³⁺ au complexe (3,2,3), libérant le ligand HCh³⁻ qui absorbe peu à 545 nm. L'absorbance à 545 nm **décroît** donc linéairement dès le premier ajout, depuis sa valeur initiale $A_0$ (complexe seul), jusqu'à un point anguleux à l'équivalence (tout le Gd³⁺ est passé dans le complexe malique), puis reste sur un **palier** non nul (absorbance résiduelle du ligand libre) :

```
    A ↑
      │
   A₀ ●
      │  ╲
      │    ╲    décroissance linéaire (déplacement quasi total)
      │      ╲
      │        ╲
      │          ●──────────────  palier (ligand libre)
      │          ┊
      └──────────┴──────────────► n(acide malique) ajouté
               n_éq
```

### Q10
#### Solution
Par analogie avec le chrome azurol, $K_{x'y'z'} = K''_{x'y'z'}\,[\mathrm{H^+}]^{-z'}$, donc :

$$\log K''_{x'y'z'} = \log K_{x'y'z'} - z'\,\mathrm{pH}$$

Les points du tableau sont alignés ; la pente vaut :

$$
\begin{aligned}
\frac{18{,}38-20{,}21}{6{,}54-5{,}63} &= \frac{-1{,}83}{0{,}91} \\
&\approx -2{,}0
\end{aligned}
$$

C'est la pente $-z'$, donc $\boxed{z' = 2}$. L'ordonnée à l'origine (pH = 0) donne la constante de formation :

$$
\begin{aligned}
\log K_{322} &= 20{,}21 + 2\times5{,}63 \\
&= 31{,}47 \\
&\approx 31{,}5
\end{aligned}
$$

À pH 6,5, la forme prédominante du malate est $\mathrm{Mal^{2-}}$ (pH > pKa2' = 5,2). Avec $x' = 3$, $y' = 2$, $z' = 2$, le complexe est :

$$3\,\mathrm{Gd^{3+}} + 2\,\mathrm{Mal^{2-}} + 2\,\mathrm{H^+} \rightleftharpoons [\mathrm{Gd_3(Mal)_2H_2}]^{7+}$$

$$\boxed{[\mathrm{Gd_3(Mal)_2H_2}]^{7+}}$$

$$
\begin{aligned}
\log K_{322} &\approx 31{,}5 \\
K &\approx 3\times10^{31}
\end{aligned}
$$

### Q11
#### Solution
$$
\begin{aligned}
\log K_{\text{malique}} &\approx 31{,}5 \\
\log K_{\text{CAS}} &= 16{,}27
\end{aligned}
$$

$$
\begin{aligned}
\frac{K_{\text{malique}}}{K_{\text{CAS}}} &\approx 10^{31{,}5-16{,}27} \\
&\approx 10^{15{,}2} \\
&\approx 2\times10^{15}
\end{aligned}
$$

**Oui, le résultat est cohérent avec la méthode du complexe sacrificiel** : la constante de formation du complexe malique est environ 10¹⁵ fois plus grande que celle du complexe CAS, donc l'addition d'acide malique déplace quasi totalement le Gd³⁺ du complexe (3,2,3) ; le ligand coloré est libéré et l'absorbance à 545 nm chute brutalement (Q9), ce qui rend le dosage spectrophotométrique possible.

## Partie B — Le gadolinium métal

### Q12
#### Solution
Dans une structure cubique centrée, chaque atome a **8 plus proches voisins** (les 8 atomes des sommets de la maille) :

$$\boxed{\text{coordinence} = 8}$$

### Q13
#### Solution
Une maille cubique centrée contient $8\times\frac18 + 1 = 2$ atomes. La masse d'une maille est $2M/N_A$ et son volume $a^3$, d'où :

$$\boxed{\rho = \frac{2M}{N_A\,a^{3}}}$$

$$
\begin{aligned}
\rho &= \frac{2\times157{,}25\times10^{-3}}{6{,}0\times10^{23}\times(406\times10^{-12})^{3}} \\
&\approx 7{,}8\times10^{3}\ \mathrm{kg\,m^{-3}}
\end{aligned}
$$

Cohérent avec la masse volumique de référence $\rho(\mathrm{Gd,s}) = 7900\ \mathrm{kg\,m^{-3}}$.

### Q14
#### Solution
Dans la maille cubique centrée, le contact entre atomes se fait selon la **diagonale du cube** : $\sqrt{3}\,a = 4r$, donc :

$$\boxed{r = \frac{\sqrt{3}\,a}{4}}$$

$$
\begin{aligned}
r &= \frac{1{,}73\times406}{4}\ \mathrm{pm} \\
&\approx 176\ \mathrm{pm}
\end{aligned}
$$

(avec l'approximation $\sqrt{3} \approx 7/4$ fournie : $r \approx 178$ pm). La valeur de référence $r(\mathrm{Gd}) = 180$ pm est cohérente : l'écart, de 1 à 2 %, reste dans la précision du modèle des sphères dures. Le rayon apparent d'un atome métallique dépend d'ailleurs un peu de sa coordinence : la valeur de référence se rapporte à la phase α, stable à température ambiante (hexagonale compacte, coordinence 12), où il est légèrement plus grand qu'en coordinence 8.

### Q15
#### Solution
Les autres produits ne contenant ni gadolinium ni chlore, ce sont l'eau et l'ammoniac. En ajustant :

$$\boxed{\mathrm{Gd_2O_3} + 10\,\mathrm{NH_4Cl} \longrightarrow 2\,(\mathrm{NH_4})_2[\mathrm{GdCl_5}] + 3\,\mathrm{H_2O} + 6\,\mathrm{NH_3}}$$

(Vérification : Gd 2 = 2 ; Cl 10 = 10 ; N 10 = 4 + 6 ; H 40 = 16 + 6 + 18 ; O 3 = 3.)

### Q16
#### Solution
$$\boxed{(\mathrm{NH_4})_2[\mathrm{GdCl_5}]_{\mathrm{(s)}} \longrightarrow \mathrm{GdCl_3}_{\mathrm{(s)}} + 2\,\mathrm{NH_4Cl}_{\mathrm{(g)}}}$$

Au-dessus de 350 °C, température supérieure à la température de sublimation de NH₄Cl (338 °C), le chlorure d'ammonium formé est **gazeux** ; c'est le seul gaz du système, et le quotient de réaction vaut $Q = (p_{\mathrm{NH_4Cl}}/P^\circ)^2$. Le pompage sous vide élimine ce gaz au fur et à mesure et maintient $p_{\mathrm{NH_4Cl}}$ très faible, donc $Q < K^\circ$ en permanence : la réaction évolue dans le **sens direct** jusqu'à disparition du chlorure mixte (rupture d'équilibre), vers la formation de $\mathrm{GdCl_3}$ anhydre. Le chauffage y contribue aussi : la réaction crée un gaz ($\Delta_\mathrm r S^\circ > 0$), donc $\Delta_\mathrm r G^\circ = \Delta_\mathrm r H^\circ - T\,\Delta_\mathrm r S^\circ$ diminue et $K^\circ$ augmente quand T croît.

### Q17
#### Solution
À 1350 °C = 1623 K, d'après les températures de fusion/ébullition du tableau : Ca est liquide (Tf = 1112 K, ébullition 1757 K), $\mathrm{GdCl_3}$ liquide (Tf = 875 K, ébullition 1853 K), Gd liquide (Tf = 1585 K) et $\mathrm{CaCl_2}$ liquide (Tf = 1045 K). L'équation avec états physiques est :

$$\boxed{2\,\mathrm{GdCl_3}_{\mathrm{(l)}} + 3\,\mathrm{Ca}_{\mathrm{(l)}} \longrightarrow 2\,\mathrm{Gd}_{\mathrm{(l)}} + 3\,\mathrm{CaCl_2}_{\mathrm{(l)}}}$$

Par l'approximation d'Ellingham ($\Delta_\mathrm r H^\circ$ et $\Delta_\mathrm r S^\circ$ supposées constantes entre 298 K et 1623 K, valeurs du tableau pour les états liquides) :

$$
\begin{aligned}
\Delta_\mathrm r H^\circ &= \left[2\times10+3\times(-768)\right]-\left[2\times(-967)+3\times9\right] \\
&= -2284+1907 \\
&= -377\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\Delta_\mathrm r S^\circ &= \left[2\times74+3\times131\right]-\left[2\times198+3\times50\right] \\
&= 541-546 \\
&= -5\ \mathrm{J\,K^{-1}\,mol^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\Delta_\mathrm r G^\circ(1623\ \mathrm K) &\approx \Delta_\mathrm r H^\circ - T\,\Delta_\mathrm r S^\circ \\
&= -377000 - 1623\times(-5) \\
&\approx -3{,}69\times10^{5}\ \mathrm{J\,mol^{-1}}
\end{aligned}
$$

$$\boxed{\Delta_\mathrm r G^\circ(1350\,^{\circ}\mathrm C) \approx -369\ \mathrm{kJ\,mol^{-1}} < 0}$$

**Commentaire** : l'enthalpie libre standard de réaction est largement négative à 1350 °C ; la réduction de $\mathrm{GdCl_3}$ par le calcium est thermodynamiquement très favorisée (quasi totale) à cette température, ce qui justifie le choix du calcium comme réducteur.

### Q18
#### Solution
La dernière étape (chauffage bref à 1350 °C sous vide de 0,1 Pa) sert à **éliminer par évaporation l'excès de calcium** dissous ou entraîné dans le bloc de gadolinium. En effet, la pression de vapeur saturante du calcium atteint 0,1 Pa dès 790 K : à 1623 K, $P_{\mathrm{sat}}(\mathrm{Ca}) \gg 0{,}1$ Pa, le calcium s'évapore et le vide l'entraîne. Celle du gadolinium n'atteint 0,1 Pa qu'à 1680 K : à 1623 K, elle reste inférieure à 0,1 Pa et le gadolinium s'évapore beaucoup moins. Si près de 1680 K, elle n'est cependant pas négligeable : le chauffage est **bref** pour limiter la perte de gadolinium. On purifie ainsi le métal (la solubilité de Ca dans Gd solide étant de toute façon < 0,2 %).

## Partie C — Électrodéposition cathodique d'hydroxyde de gadolinium

### Q19
#### Solution
La précipitation de $\mathrm{Gd(OH)_3}$ débute dès que le produit de solubilité est atteint, avec $[\mathrm{Gd^{3+}}] = 0{,}01\ \mathrm{mol\,L^{-1}}$ :

$$
\begin{aligned}
[\mathrm{HO^-}] &= \left(\frac{K_s}{[\mathrm{Gd^{3+}}]}\right)^{1/3} \\
&= \left(\frac{2\times10^{-23}}{10^{-2}}\right)^{1/3} \\
&= (2\times10^{-21})^{1/3} \\
&\approx 1{,}3\times10^{-7}\ \mathrm{mol\,L^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\mathrm{pOH} &\approx 6{,}9 \\
\mathrm{pH} &= 14 - \mathrm{pOH}
\end{aligned}
$$

$$\boxed{\mathrm{pH} \approx 7{,}1}$$

La précipitation de l'hydroxyde a lieu au niveau de la cathode dès que le pH local dépasse environ 7,1.

### Q20
#### Solution
À la cathode, la réduction de l'eau produit du dihydrogène et des ions hydroxyde :

$$2\,\mathrm{H_2O} + 2\,e^- \longrightarrow \mathrm{H_2}_{\mathrm{(g)}} + 2\,\mathrm{HO^-}$$

suivie de la précipitation :

$$\mathrm{Gd^{3+}} + 3\,\mathrm{HO^-} \longrightarrow \mathrm{Gd(OH)_3}_{\mathrm{(s)}}$$

Le bilan de l'électrodéposition s'obtient en combinant (3× la première + 2× la seconde) :

$$\boxed{2\,\mathrm{Gd^{3+}} + 6\,\mathrm{H_2O} + 6\,e^- \longrightarrow 2\,\mathrm{Gd(OH)_3}_{\mathrm{(s)}} + 3\,\mathrm{H_2}_{\mathrm{(g)}}}$$

soit, par mole de Gd déposé : $\mathrm{Gd^{3+}} + 3\,\mathrm{H_2O} + 3\,e^- \longrightarrow \mathrm{Gd(OH)_3}_{\mathrm{(s)}} + \frac32\,\mathrm{H_2}_{\mathrm{(g)}}$.

### Q21
#### Solution
On réalise une cellule à **trois électrodes** pilotée par un potentiostat, dans une solution de $\mathrm{GdCl_3}$ à 0,01 mol/L :

- **électrode de travail (cathode)** : le substrat à recouvrir (ex. lame de platine), où se dégage $\mathrm{H_2}$ et se dépose $\mathrm{Gd(OH)_3}$ ;
- **électrode de référence** (ex. électrode au calomel saturé, ECS), placée au voisinage de la cathode via un capillaire de Luggin, qui mesure le potentiel de la cathode ;
- **contre-électrode (anode, fil de Pt)**, qui assure le passage du courant (oxydation de l'eau en $\mathrm{O_2}$ ; les ions Cl⁻ ne sont pas électroactifs ici) ;
- le **potentiostat**, relié aux trois électrodes, impose la différence de potentiel entre cathode et référence et fait passer le courant entre cathode et contre-électrode.

```
        ┌────────────────── potentiostat ───────────────────┐
        │ travail             référence             contre  │
        └────┬────────────────────┬────────────────────┬────┘
             │                    │                    │
     │       │                    │                    │       │
     │   ┌───┴───┐            ┌───┴───┐            ┌───┴───┐   │
     │   │cathode│◄─ Luggin ──│  ECS  │            │  Pt   │   │
     │   └───────┘            └───────┘            └───────┘   │
     │   (travail)           (référence)            (anode)    │
     │      solution aqueuse de GdCl₃ à 0,01 mol/L             │
     └─────────────────────────────────────────────────────────┘
```

### Q22
#### Solution
Le potentiel du couple $\mathrm{Gd^{3+}/Gd}$ dans l'électrolyte vaut, à 298 K avec $\frac{RT\ln10}{F} = 0{,}06$ V :

$$
\begin{aligned}
E(\mathrm{Gd^{3+}/Gd}) &= E^\circ + \frac{0{,}06}{3}\log[\mathrm{Gd^{3+}}] \\
&= -2{,}40 + \frac{0{,}06}{3}\times(-2) \\
&\approx -2{,}44\ \mathrm V
\end{aligned}
$$

Celui du couple de l'eau à pH 7 vaut $E(\mathrm{H_2O/H_2}) = -0{,}06\times7 \approx -0{,}42$ V (et même à pH 14, −0,84 V). Même en tenant compte de la surtension de dégagement de H₂, le potentiel de la cathode reste très supérieur à −2,44 V :

$$\boxed{E(\mathrm{Gd^{3+}/Gd}) \approx -2{,}44\ \mathrm V \ll E(\mathrm{H_2O/H_2}) \approx -0{,}42\ \mathrm V}$$

**Non, on ne risque pas d'observer un dépôt de gadolinium métallique** : dans l'eau, c'est l'eau qui est réduite bien avant $\mathrm{Gd^{3+}}$ (le gadolinium est un métal très électropositif, non réductible en solution aqueuse) ; la cathode produit H₂ et HO⁻, et c'est la précipitation de $\mathrm{Gd(OH)_3}$ qui se produit.

## Bilan

- **Partie A** : configuration réelle $[\mathrm{Xe}]\,4f^{7}\,5d^{1}\,6s^{2}$ contre $[\mathrm{Xe}]\,4f^{8}\,6s^{2}$ « usuel » ; Gd³⁺ = $4f^{7}$ (demi-couche stable). Diagramme de prédominance du tétra-acide (pH = 2,2 ; 4,7 ; 11,8), forme HCh³⁻ à pH 5,9. Dosage à 545 nm (complexe rouge violacé, complémentaire du vert absorbé). Stœchiométrie lue au point anguleux de A = f(q) : x/y = 1,5. Tableau d'avancement à pH fixé avec taux de formation α, d'où la relation de Q7. Pente de log K′ = f(pH) = −z : z = 3, log K₃₂₃ = 16,27. Pour le malate : pente −2 → z′ = 2, log K₃₂₂ ≈ 31,5, complexe $[\mathrm{Gd_3(Mal)_2H_2}]^{7+}$ ; K malique ≈ 10¹⁵ fois K CAS, ce qui fonde la méthode du complexe sacrificiel.
- **Partie B** : maille cubique centrée → coordinence 8, 2 atomes/maille, $\rho = 2M/(N_Aa^3) \approx 7{,}8\times10^3\ \mathrm{kg\,m^{-3}}$, $r = \sqrt3\,a/4 \approx 176$ pm (cohérent avec 180 pm). $\mathrm{Gd_2O_3} + 10\,\mathrm{NH_4Cl} \to 2\,(\mathrm{NH_4})_2[\mathrm{GdCl_5}] + 3\,\mathrm{H_2O} + 6\,\mathrm{NH_3}$ ; déshydrochloruration sous vide : $(\mathrm{NH_4})_2[\mathrm{GdCl_5}] \to \mathrm{GdCl_3} + 2\,\mathrm{NH_4Cl}_{\mathrm{(g)}}$ (Le Chatelier). Réduction à 1623 K, tous liquides : $\Delta_\mathrm r G^\circ \approx -369\ \mathrm{kJ\,mol^{-1}} < 0$. Le chauffage sous vide à 1350 °C évapore l'excès de Ca (0,1 Pa dès 790 K) sans évaporer Gd (0,1 Pa à 1680 K).
- **Partie C** : précipitation de $\mathrm{Gd(OH)_3}$ dès pH ≈ 7,1 pour $[\mathrm{Gd^{3+}}] = 10^{-2}$ M. Cathode : $2\,\mathrm{H_2O} + 2e^- \to \mathrm{H_2} + 2\,\mathrm{HO^-}$ puis $\mathrm{Gd^{3+}} + 3\,\mathrm{HO^-} \to \mathrm{Gd(OH)_3}$, bilan $2\,\mathrm{Gd^{3+}} + 6\,\mathrm{H_2O} + 6e^- \to 2\,\mathrm{Gd(OH)_3} + 3\,\mathrm{H_2}$. Cellule à trois électrodes + potentiostat. Pas de dépôt de Gd métal : $E(\mathrm{Gd^{3+}/Gd}) \approx -2{,}44$ V $\ll$ $E(\mathrm{H_2O/H_2}) \approx -0{,}42$ V à pH 7.
- **Lectures graphiques** : les valeurs tirées des figures 1 et 2 (bandes vers 430 nm et 545 nm, A ≈ 0,23 à q = 0, palier ≈ 1,12, intersection en q = 1,5) sont lues à la précision du tracé ; l'allure de la Q9 est déduite du raisonnement, sans courbe expérimentale fournie.
