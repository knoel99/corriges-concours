# CCINP PC — Chimie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2231872e8b15bbb6b47be18ca0f7a475312c1b97#diff-e8d400223b17e383609931d59f9494b276f272adc502fd4cc884e98bd531670a) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2024 (épreuve PC3C, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données en fin de chaque problème :

- **Problème 1 — Le zirconium et la zircone (Q1 à Q25)** : atomistique (règles de remplissage, configuration du zirconium, hafnium) ; structure CFC du zirconium et hydrure $\mathrm{ZrH_x}$ (sites interstitiels, capacité volumique de stockage du dihydrogène) ; interaction Zr–H₂ modélisée par les orbitales moléculaires (donation et rétrodonation) ; complexe métallocène et polymérisation par coordination du propylène ; thermodynamique de la synthèse du méthanol CO₂ + 3 H₂ → CH₃OH + H₂O (variance, $\Delta_r H^\circ$, $\Delta_r S^\circ$, $\Delta_r G^\circ$, rendement, constante d'équilibre, influences de P et T, sélectivité, réaction secondaire) ; rectification continue du mélange eau/méthanol (diagramme binaire isobare, bilans de matière, taux de reflux) ;
- **Problème 2 — Synthèse des salicylihalamides A et B (Q26 à Q50)** : chimie organique de synthèse — groupes fonctionnels et stéréochimie du (−)-salicylihalamide A ; cycle catalytique du couplage de Stille ; préparation du vinylstannane 2 (allylboration, protections/déprotections, ozonolyse, tosylation, acétylure de magnésium, DIBAl-H) ; préparation du dérivé bromé 3 (IR, RMN ¹H, formation d'un ester cyclique, bromation radicalaire, énergie de liaison, AEQS et loi de vitesse, comparaison Br₂/NBS) ; macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1.

## Problème 1 — Le zirconium et la zircone

## Partie I — Le zirconium métallique

**I.1 — Atomistique**

### Q1
#### Solution
Les trois règles de construction de la configuration électronique d'un atome dans son état fondamental :

- **Règle de Klechkowski**. On remplit les sous-couches par $n+\ell$ croissant, puis par $n$ croissant en cas d'égalité.
- **Principe d'exclusion de Pauli**. Deux électrons d'un même atome ne peuvent avoir les quatre mêmes nombres quantiques. Une orbitale contient donc au plus deux électrons de spins opposés ($m_s = \pm 1/2$).
- **Règle de Hund**. Lorsque des orbitales sont dégénérées, on les occupe d'abord chacune par un électron, avec des spins parallèles, avant d'apparier les électrons.

### Q2
#### Solution
Le zirconium a pour numéro atomique $Z = 40$. Sa configuration électronique dans l'état fondamental est :

$$\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^6\,4d^2\,5s^2} \quad\text{soit}\quad \boxed{[\mathrm{Kr}]\,4d^2\,5s^2}$$

Dans le modèle où le zirconium cède de zéro à quatre électrons, ses nombres d'oxydation extrêmes sont **0** (métal, $\mathrm{Zr}$) et **+IV** : le zirconium peut perdre ses quatre électrons de valence $4d^2 5s^2$ pour donner $\mathrm{Zr^{4+}}$ (exemple : la zircone $\mathrm{ZrO_2}$, où Zr est au NO +IV).

### Q3
#### Solution
Le zirconium appartient au groupe 4. À la période 6, l'hafnium doit donc avoir la configuration de valence $5d^2\,6s^2$. Pour atteindre le xénon à partir de Zr, il faut ajouter huit électrons dans $4d$ et six dans $5p$, soit $Z(\mathrm{Xe})=40+8+6=54$.

Après le xénon, le remplissage de $6s$ et de $4f$ précède celui de $5d$ dans l'ordre de Klechkowski. On obtient $[\mathrm{Xe}]\,4f^{14}\,5d^2\,6s^2$, d'où

$$Z(\mathrm{Hf})=54+2+14+2=\boxed{72}.$$

**I.2 — Hydrure de zirconium $\mathrm{ZrH_x}$**

### Q4
#### Solution
La formation de l'hydrure $\mathrm{ZrH_x}$ à partir de $\mathrm{Zr}$ et de $\mathrm{H_2}$ est une réaction **d'oxydoréduction** (accompagnée d'une addition) : le zirconium est oxydé (NO 0 → +x) et le dihydrogène est réduit (NO 0 → −I, sous forme d'hydrure $\mathrm{H^-}$) :

$$\mathrm{Zr \rightarrow Zr^{x+} + x\,e^-}$$

$$\mathrm{H_2 + 2\,e^- \rightarrow 2\,H^-}$$

### Q5
#### Solution
Dans la maille conventionnelle CFC du zirconium, les atomes de Zr occupent les 8 sommets et les centres des 6 faces (4 atomes par maille). Les sites interstitiels :

- **sites octaédriques O** : le centre de la maille et les milieux des 12 arêtes, soit $1 + 12\times\frac14 = 4$ sites O par maille ; chaque site O est entouré de 6 atomes de Zr formant un octaèdre ;
- **sites tétraédriques T** : les 8 positions de coordonnées $(x,y,z)$, où chaque coordonnée vaut $a/4$ ou $3a/4$ à partir d'un sommet, soit 8 sites T par maille ; chaque site T est entouré de 4 atomes de Zr formant un tétraèdre.

Coupes de la maille parallèles à la face de base. Les lignes et colonnes de chaque carré sont espacées de $a/4$. Le symbole ● désigne Zr et les points marquent les positions vides.

```text
 z = 0 ou a      z = a/4 ou 3a/4     z = a/2
 ● · O · ●           · · · · ·       O · ● · O
 · · · · ·           · T · T ·       · · · · ·
 O · ● · O           · · · · ·       ● · O · ●
 · · · · ·           · T · T ·       · · · · ·
 ● · O · ●           · · · · ·       O · ● · O
```

### Q6
#### Solution
Dans une maille CFC, les atomes sont en contact le long de la diagonale de face : $a\sqrt{2} = 4\,r(\mathrm{Zr})$, donc $a = 2\sqrt{2}\,r(\mathrm{Zr})$.

**Site octaédrique** (centre de la maille) : la distance au Zr le plus proche (centre d'une face) vaut $a/2$, d'où :

$$r_O = \frac{a}{2} - r(\mathrm{Zr}) = a\left(\frac12 - \frac{\sqrt2}{4}\right)$$

$$\boxed{\frac{r_O}{r(\mathrm{Zr})} = \sqrt2 - 1 \approx 0{,}41}$$

**Site tétraédrique** (position $(a/4,a/4,a/4)$) : la distance au sommet le plus proche vaut $a\sqrt3/4$, d'où :

$$r_T = a\left(\frac{\sqrt3}{4} - \frac{\sqrt2}{4}\right)$$

$$\boxed{\frac{r_T}{r(\mathrm{Zr})} = \frac{\sqrt3-\sqrt2}{\sqrt2} = \sqrt{\frac32} - 1 \approx 0{,}22}$$

### Q7
#### Solution
Les atomes H occupent la totalité des sites tétraédriques : 8 sites T pour 4 atomes de Zr par maille, d'où :

$$x=\frac{8}{4}=2.$$

La formule de l'hydrure est donc $\boxed{\mathrm{ZrH_2}}$.

### Q8
#### Solution
La capacité volumique d'absorption est $C_{va}(\mathrm{Zr}) = \dfrac{m(\mathrm{H})}{V}$, où $m(\mathrm{H})$ est la masse des atomes H absorbés dans la maille conventionnelle et $V = a^3$ son volume. La maille contient 8 atomes H (Q7), donc $m(\mathrm{H}) = \dfrac{8\,M(\mathrm{H})}{N_A}$, et $a = 2\sqrt2\,r(\mathrm{Zr})$ :

$$
\begin{aligned}
V&=a^3\\
&=\left(2\sqrt2\,r(\mathrm{Zr})\right)^3\\
&=16\sqrt2\;r(\mathrm{Zr})^3.
\end{aligned}
$$

$$\boxed{C_{va}(\mathrm{Zr}) = \frac{8\,M(\mathrm{H})}{N_A \times 16\sqrt2\;r(\mathrm{Zr})^3} = \frac{M(\mathrm{H})}{2\sqrt2\;N_A\;r(\mathrm{Zr})^3}}$$

**I.3 — Étude de la liaison zirconium – dihydrogène**

### Q9
#### Solution
Le diagramme énergétique des OM de $\mathrm{H_2}$ (modèle LCAO sur les OA $1s$) comporte deux niveaux, de symétrie $\sigma$ par rapport à l'axe internucléaire H–H :

- **$\sigma_g(1s) \propto 1s_A + 1s_B$** : OM **liante**, d'énergie $-18$ eV, occupée par les 2 électrons de $\mathrm{H_2}$ (symétrie $\sigma$, recouvrement constructif, densité entre les deux noyaux) ;
- **$\sigma_u^*(1s) \propto 1s_A - 1s_B$** : OM **antiliante**, d'énergie $+4{,}2$ eV, vide (symétrie $\sigma$, recouvrement destructif, plan nodal entre les deux noyaux).

Il n'y a pas d'OM non liante. L'OM liante est plus stabilisée que les OA $1s$ initiales, l'OM antiliante est déstabilisée : la liaison H–H résulte des 2 électrons placés dans $\sigma_g$.

Les signes dans les lobes indiquent les phases. Le trait vertical entre les lobes de $\sigma_u^*$ représente le plan nodal.

```text
 E ↑      H(A)                H₂                   H(B)
                       ─────────────   +4,2 eV
                     ╱   σu* (+)│(−)  ╲
          1s ── ↑  ╱                    ╲  ↑ ── 1s
                   ╲                    ╱
                     ╲   σg  ( + + )  ╱
                       ──────↑↓─────   −18 eV
```

### Q10
#### Solution
Les deux conditions d'interaction (recouvrement efficace) entre deux orbitales sont :

1. **recouvrement non nul** : les deux orbitales doivent avoir la même symétrie par rapport aux éléments de symétrie communs au système ;
2. **énergies voisines** : plus les niveaux sont proches, plus l'interaction est forte.

Ici, $\mathrm{H_2}$ approche selon $Oz$, l'axe H–H étant parallèle à $Oy$. Les OA $4d$ de Zr ont pour énergie $-8{,}3$ eV.

Les deux H sont dans le plan $Oyz$. Les deux OM sont donc symétriques par réflexion dans ce plan. On exclut $d_{xz}$ et $d_{xy}$, qui changent de signe quand $x$ change de signe.

La réflexion dans $Oxz$ échange les deux H.

- $\sigma_g$ conserve son signe, comme **$d_{z^2}$ et $d_{x^2-y^2}$**. Le recouvrement avec $d_{z^2}$ est privilégié pour l'approche axiale. Celui avec $d_{x^2-y^2}$ est permis car les deux H sont décalés de part et d'autre de l'axe, vers les deux lobes de même signe dirigés selon $Oy$.
- $\sigma_u^*$ change de signe, comme **$d_{yz}$**, seule OA restante de cette symétrie.

### Q11
#### Solution
Dans le modèle de l'atome de zirconium $4d^2$, on peut choisir $d_{z^2}$ vacante et $d_{yz}$ simplement occupée. Le second électron $4d$ occupe une autre OA conformément à la règle de Hund. On ne représente que les deux orbitales qui interagissent dans chaque cas.

**Donation $\mathrm{H_2\rightarrow Zr}$.** Le doublet de $\sigma_g$ occupe la combinaison liante, qui a une composante sur Zr. La densité électronique de la liaison H–H diminue.

```text
 E ↑      H₂               H₂–Zr                 Zr
                         ─────────  antiliante, vide
                       ·           ·
                     ·               ·
                    ·                 ─────  dz² (−8,3 eV)
                   ·                 ·
 σg (−18 eV) ──↑↓──                 ·
                    ·              ·
                       ·          ·
                         ────↑↓───  liante
```

**Rétrodonation $\mathrm{Zr\rightarrow H_2}$.** L'électron de $d_{yz}$ occupe la combinaison liante entre les fragments. Celle-ci contient une contribution de $\sigma_u^*$, antiliante pour H–H.

```text
 E ↑      H₂               H₂–Zr                 Zr
                         ─────────  antiliante, vide
                       ·          ·
                    ·              ·
 σu* (+4,2 eV) ────                 ·
                   ·                 ·
                    ·                 ──↑──  dyz (−8,3 eV)
                     ·               ·
                       ·           ·
                         ────↑────  liante
```

La donation dépeuple partiellement $\sigma_g$ et la rétrodonation peuple partiellement $\sigma_u^*$. Les deux effets diminuent l'ordre de liaison. **La liaison H–H est affaiblie, voire rompue**, ce qui permet la formation de l'hydrure.

**I.4 — Complexe du zirconium**

### Q12
#### Solution
Numérotons les sommets du cycle $\mathrm{C_5H_5^-}$ de 1 à 5, chaque carbone portant un H. Voici les **cinq formes mésomères limites**. Les liaisons du cycle non indiquées dans le tableau sont simples.

$$
\begin{array}{c|cc}
\text{Carbone portant la charge }- & \text{Liaison double 1} & \text{Liaison double 2}\\ \hline
\mathrm{C1} & \mathrm{C2{=}C3} & \mathrm{C4{=}C5}\\
\mathrm{C3} & \mathrm{C4{=}C5} & \mathrm{C1{=}C2}\\
\mathrm{C5} & \mathrm{C1{=}C2} & \mathrm{C3{=}C4}\\
\mathrm{C2} & \mathrm{C3{=}C4} & \mathrm{C5{=}C1}\\
\mathrm{C4} & \mathrm{C5{=}C1} & \mathrm{C2{=}C3}
\end{array}
$$

Par exemple, le doublet de C1 forme la liaison $\pi$ entre C1 et C2 tandis que celui de C2=C3 se reporte sur C3. Les cinq formes sont équivalentes. La délocalisation des six électrons $\pi$ répartit la charge négative sur les cinq carbones et **stabilise l'anion**.

### Q13
#### Solution
L'étape iii est une **insertion migratoire** du propène coordiné dans la liaison Zr–C de la chaîne en croissance. L'insertion du propène $\mathrm{CH_2=CH-CH_3}$ peut se faire selon deux régiochimies, conduisant aux **deux complexes régioisomères** suivants à l'issue de l'étape iii(3) :

D'après la figure 2, après deux insertions le groupe lié au zirconium est $R=\mathrm{-CH_2-CH(CH_3)-CH_2-CH(CH_3)-X}$. Le propène peut présenter l'un ou l'autre de ses carbones éthyléniques au métal.

```text
[Cp₂Zr–CH₂–CH(CH₃)–R]⁺    insertion 1,2, liaison Zr–C primaire
[Cp₂Zr–CH(CH₃)–CH₂–R]⁺    insertion 2,1, liaison Zr–C secondaire
```

### Q14
#### Solution
Après $n$ insertions régulières, le complexe est $[\mathrm{Cp_2Zr{-}[CH_2{-}CH(CH_3)]}_n\mathrm{{-}X}]^+$. Le H du carbone $\beta$ est transféré au zirconium. Il se forme une double liaison entre les carbones $\alpha$ et $\beta$ ainsi que l'hydrure $[\mathrm{Cp_2Zr{-}H}]^+$, sans changement du nombre d'oxydation du métal. La macromolécule à **extrémité vinylidène** est donc

$$\boxed{\mathrm{CH_2{=}C(CH_3){-}[CH_2{-}CH(CH_3)]}_{n-1}\mathrm{{-}X}}.$$

## Partie II — Le dioxyde de zirconium, co-catalyseur dans la synthèse du méthanol

**II.1 — Étude thermodynamique de la synthèse du méthanol**

### Q15
#### Solution
L'état intensif de la phase gazeuse est décrit par $T$, $P$ et les quatre fractions molaires. Deux relations indépendantes les lient, $\sum_i x_i=1$ et $Q_r=K^\circ(1)$. La variance générale est donc $v=6-2=\boxed{4}$.

Si l'on introduit **seulement les deux réactifs en proportions stœchiométriques**, les quantités restantes de dihydrogène et de dioxyde de carbone sont toujours dans le rapport 3. Le méthanol et l'eau se forment en quantités égales. On a donc deux contraintes supplémentaires.

$$
\begin{aligned}
x_{\mathrm{H_2}}&=3x_{\mathrm{CO_2}},\\
x_{\mathrm{CH_3OH}}&=x_{\mathrm{H_2O}}.
\end{aligned}
$$

Il reste $\boxed{v_{\text{réduite}}=2}$ degrés de liberté. À $T$ et $P$ fixées, la composition à l'équilibre est déterminée. Si l'on imposait uniquement le rapport des réactifs en autorisant des quantités initiales quelconques des deux produits, seule la première contrainte subsisterait et la variance réduite vaudrait 3.

### Q16
#### Solution
Par la loi de Hess :

$$\Delta_r H^\circ(1) = \Delta_f H^\circ(\mathrm{CH_3OH,g}) + \Delta_f H^\circ(\mathrm{H_2O,g}) - \Delta_f H^\circ(\mathrm{CO_2,g}) - 3\,\Delta_f H^\circ(\mathrm{H_2,g})$$

$$
\begin{aligned}
\Delta_r H^\circ(1)&=(-200-240+400-3\times 0)\ \mathrm{kJ\cdot mol^{-1}}\\
&=\boxed{-40\ \mathrm{kJ\cdot mol^{-1}}}.
\end{aligned}
$$

$$\Delta_r S^\circ(1) = S_m^\circ(\mathrm{CH_3OH,g}) + S_m^\circ(\mathrm{H_2O,g}) - S_m^\circ(\mathrm{CO_2,g}) - 3\,S_m^\circ(\mathrm{H_2,g})$$

$$
\begin{aligned}
\Delta_r S^\circ(1)&=(240+190-220-3\times130)\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}\\
&=\boxed{-180\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}.
\end{aligned}
$$

**Commentaires** : $\Delta_r H^\circ(1) < 0$, la réaction (1) est **exothermique** ; $\Delta_r S^\circ(1) < 0$, l'entropie standard de réaction est négative car le nombre de moles de gaz diminue ($\Delta\nu_{\mathrm{gaz}} = 2 - 4 = -2$), ce qui diminue le désordre.

### Q17
#### Solution
$$
\begin{aligned}
\Delta_r G^\circ(1)&=\Delta_r H^\circ(1)-T\,\Delta_r S^\circ(1)\\
&=(-40\,000-300\times(-180))\ \mathrm{J\cdot mol^{-1}}\\
&=\boxed{+14\ \mathrm{kJ\cdot mol^{-1}}}.
\end{aligned}
$$

À 300 K, $\Delta_r G^\circ(1)>0$. La constante d'équilibre est donc inférieure à 1.

$$
\begin{aligned}
K^\circ(1)&=\exp\!\left(-\frac{\Delta_r G^\circ(1)}{RT}\right)\\
&=\exp\!\left(-\frac{14\,000}{8{,}3\times300}\right)\approx\boxed{3{,}6\times10^{-3}}.
\end{aligned}
$$

Pour $Q_r=1$, l'évolution spontanée se fait dans le sens inverse. Le sens direct reste possible si $Q_r<K^\circ(1)$, en particulier à partir des seuls réactifs. **Un catalyseur accélère l'établissement de l'équilibre sans en modifier la position.**

### Q18
#### Solution
En notant $n_0$ la quantité initiale de $\mathrm{CO_2}$ (avec $3n_0$ de H₂) et $\xi$ l'avancement de la réaction (1), le **rendement en méthanol** $\alpha$ (noté $\mathcal R$ dans l'énoncé) est le rapport de la quantité formée à la quantité maximale :

$$\boxed{\alpha = \frac{n_{\mathrm{CH_3OH}}}{n_0} = \frac{\xi}{n_0}}$$

Le rendement vaut au plus 1. À l'équilibre, $n_{\mathrm{CO_2}} = n_0 - \xi$, $n_{\mathrm{H_2}} = 3n_0 - 3\xi$, $n_{\mathrm{CH_3OH}} = n_{\mathrm{H_2O}} = \xi$, et $n_{tot} = 4n_0 - 2\xi = 2n_0(2-\alpha)$.

Les fractions molaires gazeuses sont $x_{\mathrm{CH_3OH}} = x_{\mathrm{H_2O}} = \dfrac{\alpha}{2(2-\alpha)}$, $x_{\mathrm{CO_2}} = \dfrac{1-\alpha}{2(2-\alpha)}$, $x_{\mathrm{H_2}} = \dfrac{3(1-\alpha)}{2(2-\alpha)}$.

Avec $p_i = x_i P$ et $\Delta\nu_{\mathrm{gaz}} = -2$ :

$$K^\circ(1) = \frac{x_{\mathrm{CH_3OH}}\,x_{\mathrm{H_2O}}}{x_{\mathrm{CO_2}}\,x_{\mathrm{H_2}}^3}\left(\frac{P^\circ}{P}\right)^{\!2}$$

$$\boxed{K^\circ(1) = \frac{4\,\alpha^2(2-\alpha)^2}{27\,(1-\alpha)^4}\left(\frac{P^\circ}{P}\right)^{\!2}}$$

### Q19
#### Solution
D'après Q18, on peut écrire

$$K^\circ(1)\left(\frac{P}{P^\circ}\right)^2=f(\alpha)$$

avec

$$f(\alpha)=\frac{4}{27}\left[\frac{1}{(1-\alpha)^2}-1\right]^2.$$

Sur $[0,1[$, le terme entre crochets est positif ou nul et strictement croissant. Sa valeur au carré croît donc aussi. À température fixée, $K^\circ(1)$ est constante. Si $P$ augmente, **le rendement à l'équilibre augmente**.

Interprétation (principe de Le Chatelier) : la réaction (1) s'accompagne d'une diminution du nombre de moles de gaz ($\Delta\nu_{\mathrm{gaz}} = -2 < 0$) ; une augmentation isotherme de la pression déplace l'équilibre dans le **sens direct** (sens qui diminue le nombre de moles de gaz), donc $\alpha$ augmente. C'est ce que montre la figure 3 : à $T$ donnée, les courbes correspondant aux pressions les plus élevées sont au-dessus.

### Q20
#### Solution
À $P$ fixée, la loi de van't Hoff $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_r H^\circ}{RT^2}$ avec $\Delta_r H^\circ(1) = -40\ \mathrm{kJ\cdot mol^{-1}} < 0$ montre que $K^\circ(1)$ **diminue** quand $T$ augmente.

D'après Q19, $f(\alpha) = K^\circ(P/P^\circ)^2$ diminue donc, et comme $f$ est croissante en $\alpha$ : **le rendement $\alpha$ diminue quand $T$ augmente**.

Interprétation (Le Chatelier) : la réaction (1) étant exothermique, une augmentation isobare de la température déplace l'équilibre dans le **sens endothermique**, c'est-à-dire le sens indirect : $\alpha$ diminue. C'est conforme à la figure 3 : à $P$ donnée, $\alpha$ décroît lorsque $T$ croît.

### Q21
#### Solution
À 30 bar, le rendement après une heure passe d'environ 4 % à 453 K à **un maximum voisin de 7 % à 493 K**, puis retombe à environ 2 % à 553 K (figure 4).

- À basse température, la cinétique est lente. Le chauffage accélère la réaction (loi d'Arrhenius) et permet de former davantage de méthanol en une heure.
- À plus haute température, la vitesse augmente encore, mais le rendement d'équilibre diminue (Q20). Cette limitation thermodynamique peut expliquer la décroissance observée.

Le maximum traduit un **compromis entre cinétique et thermodynamique**. L'interprétation reste qualitative. À 493 K et 30 bar, la figure 3 donne environ 4 % à l'équilibre, moins que les 7 % de la figure 4. Ces valeurs sont incompatibles avec une approche monotone de l'équilibre de la seule réaction (1). Elles ne permettent donc pas d'affirmer que l'équilibre est atteint en une heure.

### Q22
#### Solution
Le **taux de conversion du dioxyde de carbone** est :

$$X_{\mathrm{CO_2}} = \frac{n_0 - n_{\mathrm{CO_2}}}{n_0} = \frac{\xi(1) + \xi(2)}{n_0}$$

La figure 5 donne la **conversion** en bleu. Elle passe d'environ 68 % à 373 K à un **minimum de 22 % vers 540 K**, puis remonte à environ 36 % à 673 K. À basse température, la réaction (1), exothermique, domine et son avancement diminue quand on chauffe. À haute température, la formation de CO par (2) compense puis dépasse la baisse de production de méthanol.

En fractions, les deux sélectivités tracées ont pour somme 1. La figure normalise donc sur les **produits carbonés** uniquement, sans compter l'eau. Posons $X=X_{\mathrm{CO_2}}$ et $S=S_{\mathrm{CO}}$. On a $\xi(2)=n_0XS$ et $\xi(1)=n_0X(1-S)$.

La quantité d'eau vaut $n_0X$ et celle de dihydrogène restant vaut $n_0[3-(3-2S)X]$. Les facteurs de pression se simplifient dans le quotient de (2) car cette réaction conserve la quantité totale de gaz.

$$
\begin{aligned}
K^\circ(2)&=\frac{n_{\mathrm{CO}}\,n_{\mathrm{H_2O}}}{n_{\mathrm{CO_2}}\,n_{\mathrm{H_2}}}\\
&=\frac{S X^2}{(1-X)[3-(3-2S)X]}.
\end{aligned}
$$

Vers 530 K, $X\simeq 0{,}22$ et $S\simeq 0{,}50$ donnent $K^\circ(2)\simeq 0{,}012$. À 673 K, $X\simeq 0{,}36$ et $S\simeq 1$ donnent $K^\circ(2)\simeq 0{,}077$.

La constante augmente avec la température. D'après la loi de van't Hoff, **la réaction (2) est endothermique** ($\Delta_r H^\circ(2)>0$).

**II.2 — Étude du procédé industriel de rectification continue**

### Q23
#### Solution
Le méthanol est plus volatil que l'eau ($T_{\text{éb}} = 65$ °C contre 100 °C à $P^\circ$). Le diagramme isobare binaire eau/méthanol (miscibles en toutes proportions, sans azéotrope) a l'allure suivante (abscisse : fraction molaire en méthanol $x_M$ ; ordonnée : $T$) :

À la pression standard, les deux courbes décroissent de l'eau pure au méthanol pur et se rejoignent seulement aux corps purs.

```text
 T (°C)
   ↑                      Vapeur
100●────╮
   │╲   ╰────╮
   │ ╲       ╰─────╮  rosée
   │  ╲    L + V   ╰────╮
 T₀│   ●─────────────────●
   │    ╰──╮              ╲
   │       ╰────╮          ╲
   │ ébullition ╰─────╮     ╲
   │                  ╰────╮ ╲
 65│      Liquide          ╰──●
   └──────────────────────────┴──→ x_M
   0                          1
```

- Sous la **courbe d'ébullition**, le liquide seul a la composition globale $x_M$.
- Au-dessus de la **courbe de rosée**, la vapeur seule a la composition globale $x_M$.
- Dans le fuseau, une horizontale à $T_0$ coupe la courbe d'ébullition à gauche (composition $x_M^L$ du liquide) et la courbe de rosée à droite (composition $x_M^V$ de la vapeur). On a $x_M^L<x_M<x_M^V$. La vapeur est plus riche en méthanol.

### Q24
#### Solution
À partir du liquide équimolaire, on monte à la courbe d'ébullition, puis on lit horizontalement sur la courbe de rosée la composition de la vapeur. Après condensation, on repart de cette nouvelle composition sur la courbe d'ébullition. Ces marches tendent vers le méthanol pur.

La distillation fractionnée (rectification) enchaîne, à chaque étage de la colonne, un équilibre liquide-vapeur : la vapeur qui monte s'enrichit en composé le plus volatil (le **méthanol**), le liquide qui descend s'appauvrit en méthanol (s'enrichit en eau). En tête de colonne, on recueille le **distillat**, en bas le **résidu**. Dans la limite d'une séparation complète, on obtient les deux corps purs.

- **distillat = méthanol pur** (composé 1, le plus volatil) ;
- **résidu = eau pure** (composé 2).

Dans le procédé décrit, le distillat titre 95 % en masse de méthanol (composé 1) et le résidu 99 % en masse d'eau (composé 2).

### Q25
#### Solution
Le mélange d'entrée $E = 5\,000$ kg/h est **équimolaire** eau/méthanol ; sa fraction massique en méthanol est $\dfrac{32}{32+18} = 0{,}64$, soit 3 200 kg/h de méthanol et 1 800 kg/h d'eau. En régime permanent, les bilans globaux sur la colonne s'écrivent :

$$E = D + R$$

$$3\,200 = 0{,}95\,D + 0{,}01\,R$$

La résolution donne $0{,}94\,D = 3\,150$, soit :

$$\boxed{D \approx 3{,}35\times10^{3}\ \mathrm{kg\cdot h^{-1}}}$$

$$\boxed{R = E - D \approx 1{,}65\times10^{3}\ \mathrm{kg\cdot h^{-1}}}$$

Au condenseur, $C = D + X$ avec $C = 7\,000$ kg/h, donc $X \approx 3{,}65\times10^3$ kg/h, et le taux de reflux vaut :

$$\boxed{\tau_{\mathrm{reflux}} = \frac{X}{D} \approx \frac{3\,649}{3\,351} \approx 1{,}1 \;\approx\; 1}$$

**Ordres de grandeur** : $D \sim 3\times10^3$ kg/h, $R \sim 2\times10^3$ kg/h, $\tau_{\mathrm{reflux}} \sim 1$.

## Problème 2 — Synthèse des salicylihalamides A et B

**1 — Structure du (−)-salicylihalamide A**

### Q26
#### Solution
Les quatre groupes fonctionnels encadrés sur la figure 7 sont :

- sur A, un **amide secondaire** $\mathrm{-C(=O)-NH-}$ de la chaîne latérale et un **ester cyclique** (lactone) dans le macrocycle, en C1,
- sur B, un **alcool secondaire** en C13 et un **diène conjugué** $\mathrm{-C=C-C=C-}$ dans la chaîne latérale.

### Q27
#### Solution
**Méthode (règles de Cahn-Ingold-Prelog)** : pour chaque centre stéréogène C13 et C15, classer les quatre substituants par priorité décroissante (numéro atomique décroissant du premier atome rencontré, puis règles d'arbitrage en cas d'égalité) ; orienter la molécule pour placer le substituant de priorité 4 (H) à l'arrière ; le sens de parcours 1 → 2 → 3 vu de face donne **R** (horaire) ou **S** (anti-horaire).

**En C13**, les priorités sont $\mathrm{OH}>\mathrm{C12}>\mathrm{C14}>\mathrm H$. En effet, C12 est lié à (C, C, H) et C14 à (C, H, H), une fois C13 exclu. Le trajet 1 → 2 → 3 est antihoraire sur la figure 7. La liaison vers OH étant hachurée, H est vers l'observateur. Il faut inverser le sens lu, ce qui donne **13R**.

**En C15**, l'oxygène de l'ester est prioritaire et H est dernier. C14 et C16 présentent tous deux (C, H, H). Au rang suivant, C13 présente (O, C, H) et C17 présente (C, C, H) en comptant deux fois le carbone de la double liaison. On a donc $\mathrm O>\mathrm{C14}>\mathrm{C16}>\mathrm H$. Le trajet est antihoraire avec H à l'arrière, d'où **15S**.

Le couple demandé est **(13R, 15S)**.

**2 — Réaction de couplage de Stille**

### Q28
#### Solution
- **étape a** : **addition oxydante** de $\mathrm{R'-Br}$ sur le complexe de palladium(0) $\mathrm{Pd(PPh_3)_2}$ : insertion du Pd dans la liaison C–Br, le palladium passant de Pd(0) à Pd(II) — d'où $\mathrm{R'-Pd^{II}(Br)(PPh_3)_2}$ ;
- **étape d** : **élimination réductrice** à partir du complexe $\mathrm{R'-Pd^{II}(CH=CHR)(PPh_3)_2}$ : formation de la liaison C–C et retour du palladium à l'état Pd(0), ce qui régénère l'espèce active.

### Q29
#### Solution
Le **catalyseur** de la réaction de Stille est le complexe de palladium(0) **$\mathrm{Pd(PPh_3)_2}$** (espèce active du cycle, ici à 14 électrons avec les deux phosphines). Le diacétate de palladium $\mathrm{Pd(OAc)_2}$ est un **pré-catalyseur** : c'est la source de palladium, réduit *in situ* en Pd(0) en présence de $\mathrm{PPh_3}$ à l'étape 0 pour engendrer l'espèce active $\mathrm{Pd(PPh_3)_2}$.

### Q30
#### Solution
L'étape d (élimination réductrice) conduit à l'alcène issu du couplage croisé, sans tenir compte de la stéréochimie :

$$\boxed{\mathrm{R'-CH=CH-R}}$$

### Q31
#### Solution
L'équation-bilan de la réaction de couplage de Stille s'obtient en écrivant que le cycle catalytique se referme sur lui-même (le catalyseur $\mathrm{Pd(0)}$ est régénéré) :

$$\boxed{\mathrm{R'-Br + R-CH=CH-SnBu_3 \xrightarrow{Pd(0)/PPh_3} R'-CH=CH-R + Bu_3SnBr}}$$

### Q32
#### Solution
La nouvelle liaison de 4 est C8–C9. Pour retrouver **2**, on remplace en C9 le fragment issu de 3 par $\mathrm{SnBu_3}$. Le groupe $\mathrm{SnBu_3}$ et R sont de part et d'autre de C9=C10 (configuration **E**, figures 8 et 10).

```text
                     OPMB  OH
                     ┆     ▼
               ╱╲    ╱╲    ╱╲    ╱╲ ╲
              ╱  ╲  ╱  ╲  ╱  ╲  ╱  ╲ ╲
       ══════╱    ╲╱    ╲╱    ╲╱    ╲ ╲
      ╱           ▲
     ╱            Me
Bu₃Sn
```

Dans ce zigzag, les coins pleins placent Me et OH vers l'avant et la liaison hachurée place OPMB vers l'arrière. En partant de C11, on lit

$$\boxed{R=\mathrm{{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}CH(OH){-}CH_2{-}CH{=}CH_2}}.$$

Le groupe PMB est le para-méthoxybenzyle défini page 15. C'est ce même groupe qui est désigné par « BMP » dans les figures 11 et 14.

**3 — Préparation du composé 11, précurseur du vinylstannane 2**

### Q33
#### Solution
Les **deux H du groupe $\mathrm{CH_2}$ directement lié au bore** sont particulièrement acides. Le carbanion obtenu est allylique. De plus, le doublet peut se délocaliser vers l'orbitale vacante du bore. En notant L chacun des deux autres groupes liés au bore, on peut écrire les formes limites

$$
\begin{aligned}
&\mathrm{L_2B{-}CH{=}CH{-}CH^{-}{-}CH_3}\\
{}\leftrightarrow{}&\mathrm{L_2B{-}CH^{-}{-}CH{=}CH{-}CH_3}\\
{}\leftrightarrow{}&\mathrm{L_2B^{-}{=}CH{-}CH{=}CH{-}CH_3}.
\end{aligned}
$$

Les H du méthyle terminal sont également allyliques, mais leur arrachement ne permet pas cette délocalisation supplémentaire sur le bore.

### Q34
#### Solution
L'aldéhyde 5 est achiral et l'allylborane de la figure 12 est chiral. L'addition crée deux centres stéréogènes. Parmi les quatre stéréoisomères possibles, la figure 11 en représente un seul. La transformation est **stéréosélective**.

Dans le zigzag de 6, Me est en avant et OH en arrière. Le choix de cette configuration relative *anti* traduit une **diastéréosélectivité**. La préférence pour le produit dessiné par rapport à son image dans un miroir traduit une **énantiosélectivité**.

On observe aussi une **régiosélectivité** sur le fragment allylique. La liaison au carbone de l'aldéhyde se forme avec le carbone qui porte le méthyle, ce qui donne une double liaison terminale dans 6.

### Q35
#### Solution
L'ion fluorure $\mathrm{F^-}$ (de $\mathrm{Bu_4NF}$) attaque le silicium (affinité Si–F très forte) et coupe la liaison Si–O : le composé **6′** est le composé 6 dont l'éther de silyle TBS est remplacé par un alcool :

$$\boxed{\mathrm{CH_2{=}CH{-}CH(Me){-}CH(OH){-}CH_2{-}CH_2OH}}$$

Dans le zigzag de 6, Me reste en avant et le OH secondaire en arrière. **6′ est un diol-1,3**. Dans 7, les deux oxygènes sont reliés par un groupe $\mathrm{CH(PMP)}$. Le composé carbonylé à employer est donc le **4-méthoxybenzaldéhyde** $\mathrm{PMP{-}CHO}$.

Chauffer le diol et cet aldéhyde dans le **toluène à reflux**, en présence d'une quantité catalytique d'acide para-toluènesulfonique (APTS). Un **appareil de Dean-Stark surmonté d'un réfrigérant** permet d'éliminer l'eau au fur et à mesure de sa formation et de déplacer l'équilibre vers l'acétal cyclique 7.

### Q36
#### Solution
Notons $A=\mathrm{CH_2{=}CH{-}CH(Me){-}}$. Le diol s'écrit $\mathrm{A{-}CH(OH){-}CH_2{-}CH_2OH}$.

1. La protonation de l'oxygène du carbonyle de $\mathrm{PMP{-}CHO}$ augmente l'électrophilie du carbone.
2. Le doublet de l'oxygène du OH primaire attaque ce carbone et les électrons $\pi$ du carbonyle se déplacent vers l'oxygène. Une déprotonation donne l'hémiacétal $\mathrm{A{-}CH(OH){-}CH_2{-}CH_2{-}O{-}CH(OH){-}PMP}$.
3. Le OH porté par le carbone de l'ancien aldéhyde est protoné. L'eau part et laisse un cation stabilisé par le doublet de l'oxygène voisin, de formes limites $\mathrm{{-}O{-}CH^+{-}PMP}\leftrightarrow\mathrm{{-}O^+{=}CH{-}PMP}$.
4. L'oxygène du OH secondaire attaque ce carbone. La déprotonation de l'oxonium cyclique régénère le catalyseur et donne **7**, sans modifier les deux centres stéréogènes de 6′.

```text
              CH(PMP)
             /       \
            O         O
            |         |
         A–CH───CH₂──CH₂
```

### Q37
#### Solution
**L'ozone est polaire.** Ses deux formes mésomères principales sont

$$\mathrm{O{=}O^+{-}O^-}\ \leftrightarrow\ \mathrm{O^-{-}O^+{=}O}.$$

L'oxygène central possède deux voisins et un doublet non liant. La molécule est donc coudée (type $\mathrm{AX_2E}$). La charge négative se répartit entre les deux extrémités et le centre est chargé positivement. Les barycentres des charges ne coïncident pas, d'où un moment dipolaire non nul suivant la bissectrice de l'angle O–O–O.

### Q38
#### Solution
Le chlorure de tosyle transforme l'alcool en **tosylate** $\mathrm{R-OTs}$ : le groupe $\mathrm{OTs^-}$ (base conjuguée de l'acide para-toluènesulfonique, acide fort) est un **excellent groupe partant**, bien meilleur que $\mathrm{HO^-}$ ; l'alcool, mauvais groupe partant, est ainsi « activé » pour subir la substitution nucléophile SN2 par l'ion acétylure.

La pyridine capte le proton libéré lors de la tosylation. **8′** conserve le cycle acétal de 8 et la configuration des centres stéréogènes.

```text
                     CH(PMP)
                    /       \
                   O         O
                   |         |
    TsO–CH₂–CH(Me)–CH───CH₂──CH₂
```

Dans l'orientation de la figure 11, Me est vers l'avant et la liaison du CH voisin à l'oxygène du cycle est vers l'arrière.

### Q39
#### Solution
L'ion acétylure $\mathrm{HC{\equiv}C^-}$ (pKa de $\mathrm{HC{\equiv}CH}$ ≈ 25) est formé par déprotonation de l'éthyne par une base dont l'acide conjugué a un pKa **supérieur à 25**, par exemple :

$$\mathrm{HC{\equiv}CH + BuMgBr \longrightarrow HC{\equiv}C{-}MgBr + BuH}$$

On emploie le bromure de butylmagnésium dans un éther anhydre avec de l'éthyne en excès pour favoriser la monosubstitution. D'après les données, le $pK_a$ du butane (40 à 44 pour un alcane) est très supérieur à celui de l'éthyne (environ 25). La déprotonation est donc très favorisée et donne directement le **bromure d'acétylure de magnésium**.

### Q40
#### Solution
Notons $A=\mathrm{HC{\equiv}C{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}}$. La transformation allonge la chaîne de trois carbones et transforme l'alcool primaire de 10 en alcool secondaire.

1. Oxyder $\mathrm{A{-}CH_2OH}$ en **aldéhyde** $\mathrm{A{-}CHO}$ par $\mathrm{CrO_3}$ dans la pyridine (données page 15). Isoler l'aldéhyde.
2. Dans l'éther anhydre, additionner le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2MgBr}$ au carbonyle. Après hydrolyse acide douce, on obtient le squelette $\mathrm{A{-}CH(OH){-}CH_2{-}CH{=}CH_2}$.

**Inconvénients.** Comme en Q39, l'organomagnésien peut déprotoner l'alcyne terminal. Il faut prévoir un excès de réactif pour compenser cette consommation. L'hydrolyse reprotone l'acétylure, mais celui-ci peut aussi attaquer un aldéhyde et donner des produits parasites.

L'attaque peut se faire sur les deux faces du carbonyle plan. Les centres stéréogènes existants rendent les deux alcools possibles diastéréoisomères. Il peut donc être nécessaire d'isoler **11**, dont le OH en C15 est dirigé vers l'avant sur la figure 11.

**4 — Préparation du dérivé bromé 3**

### Q41
#### Solution
- **1 748 cm⁻¹** : vibration d'élongation $\nu(\mathrm{C=O})$ (ester/lactone ; plage de l'énoncé 1 710–1 750 cm⁻¹) ;
- **1 608 cm⁻¹** : vibration d'élongation $\nu(\mathrm{C=C})$ du cycle aromatique (plage 1 580–1 620 cm⁻¹).

### Q42
#### Solution
Attribution des signaux (numérotation de la figure 13 pour le composé 3) :

$$
\begin{array}{c|c|c|c|l}
\delta\ (\mathrm{ppm}) & \text{Multiplicité} & J\ (\mathrm{Hz}) & \text{Intégration} & \text{Attribution proposée}\\ \hline
1{,}69 & \text{singulet} & - & 6\,\mathrm H & \mathrm{H1'}\ \text{et}\ \mathrm{H3'}\ (\mathrm{O{-}C(Me)_2{-}O})\\
2{,}67 & \text{singulet} & - & 2\,\mathrm H & \mathrm{H8}\ (\mathrm{CH_2Br})\\
6{,}79 & \text{doublet} & 8{,}0 & 1\,\mathrm H & \mathrm{H4}\\
6{,}91 & \text{doublet} & 8{,}0 & 1\,\mathrm H & \mathrm{H6}\\
7{,}37 & \text{triplet} & 8{,}0 & 1\,\mathrm H & \mathrm{H5}
\end{array}
$$

Les deux méthyles équivalents et l'unique groupe $\mathrm{CH_2}$ n'ont pas de proton vicinal. L'intégration impose l'attribution du singulet de 2H à H8, bien que la valeur de 2,67 ppm indiquée dans le sujet soit inhabituellement basse pour un $\mathrm{CH_2Br}$ benzylique.

H5 a deux voisins en position ortho, avec des constantes de couplage identiques, d'où le triplet apparent. H4 et H6 ont chacun un seul voisin ortho. L'effet donneur par mésomérie de l'oxygène en C3 peut blinder H4 en position ortho, ce qui suggère le doublet à 6,79 ppm. **Les données ne permettent pas de lever avec certitude l'ambiguïté entre les deux doublets.**

### Q43
#### Solution
Le **chlorure d'acyle est beaucoup plus réactif (électrophile) que l'acide carboxylique** : le carbone du C=O y porte une charge partielle plus positive (Cl très électroattracteur), et surtout $\mathrm{Cl^-}$ est un excellent groupe partant, alors que $\mathrm{HO^-}$ est un très mauvais groupe partant (et le doublet de l'OH de l'acide participe par mésomérie, diminuant l'électrophilie du carbone).

**Formation de 13 à partir du chlorure d'acyle issu de 12**

1. La DMAP peut déprotoner la fonction phénol du chlorure d'acyle. Les $pK_a$ de l'acide conjugué de la DMAP et du phénol sont voisins (10,1 et 10). Une fraction du phénol est donc sous forme de phénolate.
2. Ce phénolate attaque le carbone du carbonyle de la propanone. Les électrons $\pi$ se reportent sur l'oxygène et donnent l'alcoolate $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$. Le noyau aromatique porte toujours le groupe $\mathrm{{-}COCl}$ en ortho.
3. L'alcoolate attaque **intramoléculairement** le carbone du chlorure d'acyle. Le doublet $\pi$ de la liaison C=O se déplace sur l'oxygène. Le doublet de l'oxygène de l'intermédiaire tétraédrique reforme alors la liaison C=O avec départ de $\mathrm{Cl^-}$. On obtient **13**, dont le cycle à six chaînons contient le pont $\mathrm{{-}O{-}C(Me)_2{-}O{-}C(=O){-}}$ entre deux carbones aromatiques voisins.

### Q44
#### Solution
L'énergie de rupture molaire de Br–Br vaut $D=190\ \mathrm{kJ\cdot mol^{-1}}$. Un photon absorbé doit fournir au moins l'énergie $D/N_A$ d'une liaison. La condition $hc/\lambda\geq D/N_A$ impose $\lambda\leq\lambda_{\max}$, avec

$$
\begin{aligned}
\lambda_{\max}&=\frac{N_A h c}{D}\\
&=\frac{6{,}0\times10^{23}\times6{,}6\times10^{-34}\times3{,}0\times10^{8}}{190\times10^3}\ \mathrm{m}.
\end{aligned}
$$

$$\boxed{\lambda_{\max}\approx 6{,}3\times10^{-7}\ \mathrm{m}\approx 630\ \mathrm{nm}}$$

Une longueur d'onde du visible, inférieure à ce seuil et absorbée par le dibrome, convient du point de vue énergétique.

### Q45
#### Solution
Mécanisme : (1) $\mathrm{Br_2 \rightleftharpoons 2\,Br\bullet}$ ($k_1, k_{-1}$) ; (2) $\mathrm{Br\bullet + RH \rightarrow HBr + R\bullet}$ ($k_2$) ; (3) $\mathrm{R\bullet + Br_2 \rightarrow RBr + Br\bullet}$ ($k_3$).

**AEQS sur $\mathrm{Br\bullet}$** :

$$2k_1[\mathrm{Br_2}] - 2k_{-1}[\mathrm{Br\bullet}]^2 - k_2[\mathrm{Br\bullet}][\mathrm{RH}] + k_3[\mathrm{R\bullet}][\mathrm{Br_2}] = 0$$

**AEQS sur $\mathrm{R\bullet}$** :

$$k_2[\mathrm{Br\bullet}][\mathrm{RH}] - k_3[\mathrm{R\bullet}][\mathrm{Br_2}] = 0$$

En combinant : $2k_1[\mathrm{Br_2}] = 2k_{-1}[\mathrm{Br\bullet}]^2$, d'où $[\mathrm{Br\bullet}] = \sqrt{k_1[\mathrm{Br_2}]/k_{-1}}$. La vitesse de formation de $\mathrm{RBr}$ vaut $v = k_3[\mathrm{R\bullet}][\mathrm{Br_2}] = k_2[\mathrm{Br\bullet}][\mathrm{RH}]$ :

$$\boxed{v = k_2\sqrt{\frac{k_1}{k_{-1}}}\;[\mathrm{RH}]\;[\mathrm{Br_2}]^{1/2}}$$

La réaction est d'ordre **1 en RH** et **1/2 en $\mathrm{Br_2}$** (réaction en chaîne radicalaire).

### Q46
#### Solution
À 20 °C, le **dibrome** est un liquide volatil. Sa pression de vapeur saturante atteint 23,3 kPa. Il expose donc à des vapeurs mortelles par inhalation (H330). Il est aussi corrosif (H314) et très toxique pour les organismes aquatiques (H400).

Le **NBS** est solide à cette température (fusion à 175 °C). Il se dose par pesée et permet d'éviter la manipulation directe du dibrome liquide. Dans la bromation benzylique, il réagit avec HBr et fournit progressivement du dibrome à faible concentration.

Cet avantage ne rend pas le NBS inoffensif. Le tableau de la page 16 signale notamment son caractère comburant (H272) et un risque d'anomalies génétiques (H341). Il ne permet pas de conclure à l'absence de risque respiratoire.

**5 — Macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1**

### Q47
#### Solution
$\mathrm{NaH}$ est une base très forte (pKa de $\mathrm{H_2}$ ≈ 35, très supérieur au pKa 16–18 d'un alcool) : il déprotonne quantitativement l'alcool de 4 en **alcoolate** $\mathrm{RO^-}$, nucléophile qui attaque intramoléculairement le carbone de l'ester (transestérification intramoléculaire) pour former le macrocycle.

La réaction est menée à **forte dilution** car la vitesse de cyclisation intramoléculaire est du premier ordre en substrat, tandis que l'oligomérisation intermoléculaire est du second ordre : diluer fortement favorise la première voie et donc la formation du **macrocycle** plutôt que des oligomères.

### Q48
#### Solution
Mécanisme de la macrolactonisation de 4 en 1 :

1. L'hydrure déprotone le OH de C15 selon $\mathrm{ROH+H^-\longrightarrow RO^-+H_2}$.
2. Le doublet de l'alcoolate attaque **C1**, carbone du carbonyle de l'ester cyclique de 4. Les électrons $\pi$ vont sur l'oxygène du carbonyle. La nouvelle liaison entre C1 et l'oxygène de C15 ferme le cycle à **douze atomes**.
3. Le doublet de l'oxygène chargé reforme C1=O. La liaison entre C1 et l'oxygène de l'ester initial se rompt, ce qui ouvre le petit cycle. On obtient la macrolactone portant en ortho le groupe $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$.
4. Ce dernier alcoolate reforme un carbonyle en rompant la liaison entre $\mathrm{C(Me)_2}$ et l'oxygène phénolique. Il se libère de la propanone et il reste un phénolate. Le traitement acide le protone pour donner le **phénol de 1**. Le groupe OPMB en C13 est conservé.

### Q49
#### Solution
L'étape 1 → 14 **protège le phénol en C3** sous forme d'éther de silyle $\mathrm{Ar{-}O{-}TIPS}$. On évite ainsi que le proton phénolique ne consomme le réactif d'hydroboration employé ensuite. L'éther de PMB en C13 reste intact.

L'ion triflate $\mathrm{CF_3SO_3^-}$ est stabilisé par délocalisation de la charge sur les trois oxygènes et par l'effet inductif attracteur de $\mathrm{CF_3}$. C'est un meilleur groupe partant que $\mathrm{Cl^-}$. **TIPSOTf** permet ainsi de transférer plus facilement le groupe silyle encombré que TIPSCl.

### Q50
#### Solution
La figure 15 montre la transformation de la chaîne $\mathrm{{-}CH_2{-}CH{=}CH_2}$ en $\mathrm{{-}CH_2{-}CH_2{-}CH_2OH}$. Une **hydroboration suivie d'une hydrolyse oxydante** place le OH sur le carbone terminal.

1. Dans le THF anhydre, appliquer le principe de l'addition du borane $\mathrm{BH_3}$ en choisissant ici un dialkylborane encombré $\mathrm{R_2BH}$ (par exemple le 9-BBN) à raison d'un équivalent de liaison B–H. L'encombrement favorise l'addition sur la double liaison terminale, plus accessible que C9=C10. Le bore se fixe préférentiellement sur le carbone terminal, le moins substitué.
2. Traiter par $\mathrm{H_2O_2}$ en milieu aqueux basique ($\mathrm{NaOH}$). La liaison C–B est remplacée par une liaison C–OH. On obtient **l'alcool primaire 15**, en conservant la double liaison du macrocycle et les protections TIPS et PMB.

## Bilan

- **Problème 1 (zirconium/zircone)** : configuration électronique (Klechkowski, Pauli, Hund), Zr $[\mathrm{Kr}]4d^25s^2$, NO 0/+IV, Hf $Z=72$ (remplissage de $4f$).
- CFC : $r_O/r(\mathrm{Zr}) = \sqrt2-1 \approx 0{,}41$, $r_T/r(\mathrm{Zr}) = \sqrt{3/2}-1 \approx 0{,}22$, 8 sites T → $\mathrm{ZrH_2}$, $C_{va} = M(\mathrm{H})/(2\sqrt2 N_A r(\mathrm{Zr})^3)$.
- OM de H₂ : $\sigma_g$ (−18 eV, liante) et $\sigma_u^*$ (+4,2 eV, antiliante), interaction avec $d_{z^2}$, $d_{x^2-y^2}$ et $d_{yz}$, donation H₂→Zr et rétrodonation Zr→H₂ (peuplement de $\sigma_u^*$ → affaiblissement de H–H).
- Polymérisation du propylène (insertion 1,2/2,1, β-élimination → bout vinylidène).
- Thermodynamique de CO₂ + 3H₂ → CH₃OH + H₂O : $v = 4$ (2 si seuls les réactifs sont introduits en proportions stœchiométriques), $\Delta_rH^\circ = -40$ kJ/mol, $\Delta_rS^\circ = -180$ J/K/mol, $\Delta_rG^\circ(300\ \mathrm{K}) = +14$ kJ/mol ($K^\circ \approx 3{,}6\times10^{-3}$), $K^\circ = \dfrac{4\alpha^2(2-\alpha)^2}{27(1-\alpha)^4}(P^\circ/P)^2$.
- $P\uparrow \Rightarrow \alpha\uparrow$ (Le Chatelier, $\Delta\nu_{gaz}=-2$), $T\uparrow \Rightarrow \alpha\downarrow$ (van't Hoff, exothermique), maximum cinétique/thermodynamique de la figure 4 ; réaction (2) endothermique.
- Rectification eau/méthanol : méthanol plus volatil, distillat = méthanol, résidu = eau, bilans : $D \approx 3{,}35\times10^3$ kg/h, $R \approx 1{,}65\times10^3$ kg/h, $\tau_{\mathrm{reflux}} \approx 1{,}1$.
- **Problème 2 (salicylihalamides)** : groupes fonctionnels (amide secondaire, lactone, alcool secondaire, diène conjugué) et configuration (13R, 15S) ; couplage de Stille : addition oxydante, transmétallation, élimination réductrice, catalyseur Pd(0)/PPh₃ (Pd(OAc)₂ = pré-catalyseur), bilan $\mathrm{R'-Br + RCH=CHSnBu_3 \rightarrow R'CH=CHR + Bu_3SnBr}$ ; synthèse du précurseur 11 (allylboration stéréosélective, acétal cyclique, ozonolyse puis réduction, tosylation, acétylure, oxydation puis allylation) ; dérivé bromé 3 : IR (1 748 = C=O, 1 608 = C=C aromatique), RMN (1,69 s 6H ; 2,67 s 2H ; aromatiques d/d/t J = 8 Hz), cyclisation après addition sur la propanone, bromation radicalaire : $\lambda_{\max} \approx 630$ nm, $v = k_2\sqrt{k_1/k_{-1}}\,[\mathrm{RH}][\mathrm{Br_2}]^{1/2}$, NBS préféré à Br₂ (toxicité, sélectivité) ; macrolactonisation (NaH, dilution) puis protection du phénol par TIPSOTf et hydroboration suivie d’oxydation de l’alcène terminal.
