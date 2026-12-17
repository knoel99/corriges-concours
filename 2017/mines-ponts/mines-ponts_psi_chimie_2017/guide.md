# Mines-Ponts PSI — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2017 : durée 1 h 30, **calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages de texte. Le sujet, intitulé « Autour du silicium », est un seul problème de **23 questions** en quatre parties :

- **A — Structure électronique et cristallographie (Q1–Q5)** : configuration électronique, molécules hypervalentes [SiF₅]⁻ et [SiF₆]²⁻, structure diamant (coordinence, paramètre de maille, compacité) ;
- **B — Diagramme binaire Si-Au (Q6–Q10)** : diagramme liquide-solide à eutectique, variance, courbe d'analyse thermique, règle des moments ;
- **C — Diagramme potentiel-pH (Q11–Q15)** : loi de Nernst appliquée au silicium, concentration de tracé, pKa, pentes des frontières ;
- **D — Oxydation du silicium (Q16–Q23)** : thermodynamique de Si + O₂ = SiO₂, cinétique de croissance de SiO₂ (diffusion + réaction d'interface), oxydation passive/active de SiC.

**Notions mobilisées** : structure électronique de l'atome (règles de remplissage), théorie VSEPR, cristallographie (maille CFC, sites tétraédriques, compacité), règle des phases, diagrammes binaires à eutectique, loi de Nernst et diagrammes E-pH, thermochimie ($\Delta_r G^\circ$, loi de van't Hoff), loi de Fick et régime stationnaire.

**Difficulté et gestion du temps** : 1 h 30 pour 23 questions, soit environ 4 minutes par question — il faut avancer sans s'arrêter. Les questions rapides et sûres : Q1–Q5 (cours direct), Q7 (règle des phases), Q12–Q15 (Nernst mécanique), Q16 (calcul d'enthalpie libre), Q17–Q20 (modèle guidé par l'énoncé). **Questions à ne pas manquer** : Q5, Q7, Q10, Q13, Q16, Q20. Les questions Q6, Q8–Q10, Q11 s'appuient sur des figures : retenir la méthode même si la lecture graphique est incertaine.

**Limite de la source** : extraction texte sans OCR ; la maille diamant, les deux diagrammes et le schéma cinétique sont des images. Pour ces questions, la méthode est donnée et la réponse déductible des points chiffrés et des conventions usuelles de tracé, avec la limite signalée.

## A — Structure électronique et cristallographie

Cette partie enchaîne la structure de l'atome isolé (Q1–Q2) et la structure du cristal (Q3–Q5). **Rappels de cours** : remplissage des orbitales (Pauli, Klechkowski, Hund) ; représentation de Lewis et charge formelle $CF = V - N - \frac{L}{2}$ ; VSEPR (géométrie AX₅ bipyramide trigonale, AX₆ octaèdre) ; dans une maille, un atome de coin compte 1/8, de face 1/2, d'arête 1/4, interne 1 ; la compacité vaut $C = \frac{Z\,\frac{4}{3}\pi r^3}{a^3}$.

### Q1
> [!INDICATION]
> Quelle position dans la classification donne le numéro atomique ? Quelles sont les trois règles de remplissage des orbitales ?

> [!INDICATION]
> 3ᵉ ligne signifie $n = 3$ ; compter les électrons et ne garder que la couche externe pour les électrons de valence.

#### Solution
3ᵉ ligne, 14ᵉ colonne → $Z = 14$. Règles appliquées : principe d'exclusion de **Pauli** (deux électrons au plus par orbitale, spins opposés), règle de **Klechkowski** (remplissage par $(n+l)$ croissants, à $(n+l)$ égal par $n$ croissant) et règle de **Hund** (orbitales dégénérées d'abord avec spins parallèles). D'où :

$$\boxed{\mathrm{Si} : 1s^2\,2s^2\,2p^6\,3s^2\,3p^2}$$

Les électrons de valence sont ceux de la couche $n = 3$ :

$$\boxed{n_{\text{valence}} = 4}$$

### Q2
> [!INDICATION]
> Dans [SiF₅]⁻, combien de liaisons Si–F faut-il tracer pour que chaque F ait un octet ? Combien d'électrons entourent alors Si ?

> [!INDICATION]
> Calculer la charge formelle de Si ($CF = V - N - L/2$) et vérifier qu'elle correspond à la charge de l'ion. Géométrie VSEPR du type AX₅ puis AX₆.

#### Solution
Si (4 électrons de valence) peut engager plus de 8 électrons (hypervalence, « octet étendu ») :

```text
[SiF5]− :  Si central, 5 liaisons simples Si–F → 10 électrons autour de Si ;
           chaque F porte 3 doublets non liants.
           CF(Si) = 4 − 0 − 5 = −1  (cohérent avec la charge −1 de l'ion).
           VSEPR AX5 : bipyramide trigonale.

                F(ax)
                 |
        F — Si — F        (3 F équatoriaux)
                 |
                F(ax)

[SiF6]2− : Si central, 6 liaisons simples Si–F → 12 électrons autour de Si ;
           CF(Si) = 4 − 6 = −2  (cohérent avec 2−).
           VSEPR AX6 : octaèdre.
```

> [!PIEGE]
> Ne pas refuser la molécule « parce que Si dépasse l'octet » : l'hypervalence est admise pour Si (3ᵉ ligne, orbitales 3d disponibles dans le modèle classique).

### Q3
> [!INDICATION]
> La coordinence est le nombre de plus proches voisins. Dans la structure diamant, quelle est la géométrie locale autour de chaque atome ?

> [!INDICATION]
> Pour le nombre d'atomes : compter les atomes du réseau CFC (coins + faces) puis ceux des sites tétraédriques occupés (un sur deux, soit 4).

#### Solution
Chaque atome de Si est au centre d'un tétraèdre de 4 atomes de Si :

$$\boxed{\text{coordinence} = 4}$$

Maille cubique conventionnelle : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ atomes du réseau CFC, plus 4 atomes dans les sites tétraédriques occupés :

$$\boxed{N = 4 + 4 = 8\ \text{atomes par maille}}$$

### Q4
> [!INDICATION]
> Dans la structure diamant, quels atomes sont en contact ? Exprimer la distance coin → site (1/4, 1/4, 1/4) en fonction du paramètre de maille a.

> [!INDICATION]
> Cette distance vaut 2rSi (contact entre atomes voisins). Utiliser l'approximation √3 ≈ 7/4 fournie en données.

#### Solution
L'atome de coin $(0,0,0)$ et son voisin tétraédrique $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$ sont en contact à la distance $\frac{a\sqrt{3}}{4} = 2r_{Si}$ :

$$a = \frac{8r_{Si}}{\sqrt{3}} = \frac{8 \times 118\ \text{pm}}{\sqrt{3}}$$

$$\boxed{a \approx \frac{8 \times 118 \times 4}{7} \approx 539\ \text{pm} \approx 5{,}4\times10^{-10}\ \text{m}}$$

> [!METHODE]
> Dans une structure covalente ( diamant, ZnS blende), le paramètre de maille s'obtient toujours par « distance de contact = plus courte distance interatomique ».

### Q5
> [!INDICATION]
> Compacité = volume des atomes de la maille / volume de la maille. Combien d'atomes (Q3) de rayon rSi dans une maille de paramètre a (Q4) ?

> [!INDICATION]
> Remplacer a par 8r/√3 pour obtenir une valeur exacte indépendante de r ; comparer à 0,74.

#### Solution
$$C = \frac{8 \times \frac{4}{3}\pi r_{Si}^3}{a^3}$$

Avec $a = \frac{8r_{Si}}{\sqrt{3}}$ :

$$\boxed{C = \frac{\pi\sqrt{3}}{16} \approx 0{,}34}$$

**Commentaire** : très inférieure à 0,74 (CFC/HC compacts) — la structure diamant est **ouverte**, à cause du caractère directionnel des 4 liaisons covalentes tétraédriques.

#### Compléments de cours — Partie A

**Remplissage électronique.** Pauli : 2 électrons max par orbitale ; Klechkowski : ordre $1s, 2s, 2p, 3s, 3p, 4s, 3d\dots$ ; Hund : spins parallèles d'abord dans les cases dégénérées. Les électrons de valence sont ceux de la couche de $n$ maximal (ici $3s^2 3p^2$ : 4 électrons, d'où le caractère tétravalent de Si).

**Lewis et VSEPR.** Charge formelle $CF = V - N - L/2$ (V : électrons de valence de l'atome isolé ; N : électrons non liants ; L : électrons des liaisons). Les éléments de la 3ᵉ ligne (Si, P, S, Cl) peuvent être hypervalents. VSEPR : AX₅ → bipyramide trigonale, AX₆ → octaèdre.

**Cristallographie.** Dans une maille : coin = 1/8, arête = 1/4, face = 1/2, centre = 1. Le réseau CFC compte 4 atomes ; les 8 sites tétraédriques d'une maille CFC, occupés pour moitié dans le diamant, ajoutent 4 atomes. Distance coin–site $(\frac14,\frac14,\frac14)$ : $\frac{a\sqrt3}{4}$. Compacité du diamant : $\frac{\pi\sqrt3}{16} \approx 0{,}34$, à comparer à 0,74 pour les empilements compacts d'atomes identiques.

## B — Diagramme binaire Si-Au

Cette partie lit un diagramme liquide-solide à eutectique (Q6–Q7) puis l'applique au refroidissement et au chauffage d'alliages (Q8–Q10). **Rappels de cours** : règle des phases $v = C - \varphi + 2$, réduite à $v = C - \varphi + 1$ à pression fixée ; liquidus = courbe de première cristallisation ; eutectique = point invariant où L, Si(s) et Au(s) coexistent ; règle des moments (levier) : $f_{solide} = \frac{x_L - x_0}{x_L - x_S}$ ; courbe d'analyse thermique : cassure de pente au liquidus (chaleur latente), palier à l'eutectique ($v = 0$).

### Q6
> [!INDICATION]
> Un diagramme à eutectique comporte quatre zones : une au-dessus des deux liquidus, deux entre liquidus et eutectique (une de chaque côté), une sous l'eutectique. Placer L, L+Si, L+Au, Si+Au en vous appuyant sur les points A (Si pur), C (Au pur) et B (eutectique).

#### Solution
| Zone | Espèces présentes |
|---|---|
| 1 | liquide L seul |
| 2 | L + Si(s) |
| 3 | L + Au(s) |
| 4 | Si(s) + Au(s) |

Au-dessus des liquidus [AB] et [BC] : L seul. Sous l'horizontale passant par B : les deux solides. Entre les deux, à gauche de B : L + Si(s) ; à droite de B : L + Au(s).

### Q7
> [!INDICATION]
> Appliquer la règle des phases à pression fixée : combien vaut v quand il y a 1 phase, 2 phases, 3 phases ? Que se passe-t-il au point B ?

#### Solution
Système binaire ($C = 2$), pression fixée : $v = C - \varphi + 1 = 3 - \varphi$.

- zone 1 : $\varphi = 1$ → $\boxed{v = 2}$ ;
- zones 2, 3, 4 : $\varphi = 2$ → $\boxed{v = 1}$ ;
- point B : L + Si(s) + Au(s), $\varphi = 3$ → $\boxed{v = 0}$ : point invariant à pression fixée ($T = 363{,}5\ ^\circ\text{C}$, $x_{Au} = 0{,}8$).

> [!METHODE]
> « Variance nulle » = palier obligatoire sur une courbe d'analyse thermique : c'est le critère qui explique le palier de Q8 et Q10.

### Q8
> [!INDICATION]
> À 1300 °C et xAu = 0,25, dans quelle zone démarre-t-on ? Que se passe-t-il quand on traverse le liquidus, puis l'horizontale eutectique ?

> [!INDICATION]
> Allure : courbe décroissante, cassure de pente au liquidus (dégagement de chaleur latente), palier horizontal à 363,5 °C (v = 0). Température du liquidus : lecture sur la figure, ou segment [AB] si on modélise le liquidus rectiligne.

#### Solution
Allure de la courbe de refroidissement :

```text
θ (°C)
1300 ┤●─╮
     │  ╲   zone 1 : L seul (pente forte)
 ≈1090┤    ●  cassure de pente au liquidus : cristallisation primaire de Si(s)
     │     ╲ zone 2 : L + Si(s) (pente affaiblie)
 363,5┤───────┴──────────  palier eutectique : L → Si + Au
     │       ╲ zone 4 : Si(s) + Au(s)
   0 ┼────────────────────────────► t
```

Au liquidus ($v = 1$), la chaleur latente de cristallisation de Si ralentit le refroidissement : cassure de pente. À l'eutectique ($v = 0$), palier à 363,5 °C tant que du liquide reste. Avec le liquidus rectiligne [AB], $\theta_l \approx 1416{,}2 + (363{,}5 - 1416{,}2)\times\frac{0{,}25}{0{,}8} \approx 1090\ ^\circ\text{C}$ (lecture figure).

### Q9
> [!INDICATION]
> À 1000 °C, x0 = 0,25 est-il au-dessus ou en dessous du liquidus ? Dans quelle zone est-on ? Quelles sont les deux phases et leurs compositions (solide quasi pur ; liquide sur le liquidus) ?

> [!INDICATION]
> Règle des moments : f_Si = (x_L − x0)/(x_L − x_S) avec x_S ≈ 0.

#### Solution
1000 °C est entre le liquidus et 363,5 °C : **zone 2, L + Si(s)**. Le solide est Si quasi pur. Liquide sur le liquidus à 1000 °C (segment [AB]) : $x_L \approx 0{,}32$. Règle des moments :

$$f_{Si} = \frac{x_L - x_0}{x_L} = \frac{0{,}32 - 0{,}25}{0{,}32} \approx 0{,}21$$

$$\boxed{\text{À 1000 °C : ≈ 79\,\% de liquide } (x_{Au} \approx 0{,}32)\text{ et ≈ 21\,\% de Si(s)}}$$

> [!PIEGE]
> La règle des moments s'applique aux **fractions de matière** (ou de masse si x est une fraction massique) ; ici x est une fraction molaire, on obtient des fractions molaires.

### Q10
> [!INDICATION]
> En chauffant depuis l'ambiante, quel changement d'état produit un palier ? À quelle température (point B) ?

> [!INDICATION]
> À la fin du palier, quelle phase solide a disparu (x0 = 0,5 < xB = 0,8) ? Le liquide restant a la composition eutectique ; appliquer la règle des moments entre x = 0 (Si pur) et x = 0,8.

#### Solution
Le palier est la fusion eutectique :

$$\boxed{\theta_{\text{palier}} = 363{,}5\ ^\circ\text{C}}$$

Comme $x_0 = 0{,}5 < x_B = 0{,}8$, à la fin du palier tout l'or est fondu dans le liquide eutectique et il reste du Si(s) :

$$f_L = \frac{x_0}{x_B} = \frac{0{,}5}{0{,}8} = 0{,}625$$

$$\boxed{\text{Fin du palier : 62,5 \% de liquide } (x_{Au} = 0{,}8)\text{ et 37,5 \% de Si(s)}}$$

#### Compléments de cours — Partie B

**Règle des phases.** $v = C - \varphi + 2$ en variables intensives ($T$, $P$, compositions) ; à pression fixée (diagramme isobare), $v = C - \varphi + 1$. Un point invariant ($v = 0$) impose $T$ et les compositions des phases : c'est l'eutectique, d'où le palier en analyse thermique.

**Diagramme binaire à eutectique.** Liquidus (première cristallisation), solidus/eutectique (dernière goutte de liquide). Alliage hypoeutectique ($x_0 < x_B$) : solide primaire = Si, puis eutectique. Règle des moments : $f_1 = \frac{x_2 - x_0}{x_2 - x_1}$ entre les compositions $x_1$, $x_2$ des deux phases.

**Analyse thermique.** Pente forte en une phase ; cassure de pente au liquidus (chaleur latente à $v = 1$) ; palier à l'eutectique ($v = 0$).

## C — Diagramme potentiel-pH du silicium

Cette partie construit le diagramme E-pH du silicium dissous : affectation des domaines (Q11), loi de Nernst (Q12–Q13), acidité (Q14), pentes des frontières redox (Q15). **Rappels de cours** : loi de Nernst $E = E^\circ + \frac{0{,}06}{n}\log\frac{[\text{ox}]}{[\text{red}]}$ à 298 K ; pour une demi-équation à $m$ protons et $n$ électrons, la pente de la frontière redox est $-\frac{m}{n}\times0{,}06$ V/pH ; à la frontière acido-basique tracée à concentration $C$, $[\text{acide}] = [\text{base}]$ donc pH = pKa.

### Q11
> [!INDICATION]
> À pH fixé, quel domaine (haut/bas) correspond à l'espèce la plus oxydée ? Le silicium dissous est-il sous forme protonée à bas pH ?

> [!INDICATION]
> L'énoncé dit que C₆ est la concentration de l'espèce 6, voisine de la droite (DE) : la lecture de (DE) comme frontière Si/H₄SiO₄ fixe les domaines 5 et 6. Les verticales en E et F séparent les formes successivement déprotonées.

#### Solution
- domaine 5 : **Si(s)** (sous la ligne brisée D-E-F-G) ;
- domaine 6 : **H₄SiO₄** (au-dessus de (DE), pH < 9,8) ;
- domaine 7 : **H₃SiO₄⁻** (9,8 < pH < 13,1) ;
- domaine 8 : **H₂SiO₄²⁻** (pH > 13,1).

Justification : à E croissant, le degré d'oxydation de Si augmente (0 → +IV) ; à pH croissant, H₄SiO₄ se déprotonne en H₃SiO₄⁻ puis H₂SiO₄²⁻ aux verticales passant par E et F.

### Q12
> [!INDICATION]
> Écrire la demi-équation du couple H₄SiO₄/Si (Si passe de +IV à 0 : combien d'électrons, combien de protons ?). Appliquer la loi de Nernst avec [H⁺] = 10^(−pH).

> [!INDICATION]
> Identifier a, b, c avec E°(H₄SiO₄/Si) = −0,951 V fourni en données et 0,06 V = (RT/F)ln10.

#### Solution
$$\mathrm{H_4SiO_4 + 4H^+ + 4e^- = Si(s) + 4H_2O}$$

$$E = E^\circ + \frac{0{,}06}{4}\log\left(C_6\,[\mathrm{H^+}]^4\right) = E^\circ - 0{,}06\,\mathrm{pH} + \frac{0{,}06}{4}\log C_6$$

$$\boxed{a = -0{,}951\ \text{V}}$$

$$\boxed{b = -0{,}06\ \text{V}}$$

$$\boxed{c = +0{,}015\ \text{V}}$$

### Q13
> [!INDICATION]
> Le point D(0 ; −0,996 V) est sur la droite : écrire l'équation en ce point et isoler log C₆.

#### Solution
$$-0{,}996 = -0{,}951 + 0{,}015\log C_6$$

$$\boxed{C_{\text{tracé}} = 10^{-3}\ \text{mol}\cdot\text{L}^{-1}}$$

(Contrôle avec E : $-0{,}951 - 0{,}588 - 0{,}045 = -1{,}584$ V.)

> [!METHODE]
> « Concentration de tracé » = concentration choisie pour tracer les frontières entre espèces dissoutes ; elle se retrouve toujours en injectant un point chiffré de la droite redox dans la loi de Nernst.

### Q14
> [!INDICATION]
> Quelles verticales séparent les couples acido-basiques ? À quelle condition sur les concentrations a-t-on pH = pKa sur une frontière tracée à concentration C ?

#### Solution
Les verticales passant par E (pH = 9,8) et F (pH = 13,1) ; à la frontière, $[\text{acide}] = [\text{base}]$, donc :

$$\boxed{\mathrm{p}K_{a1} = 9{,}8 \quad (\mathrm{H_4SiO_4/H_3SiO_4^-})}$$

$$\boxed{\mathrm{p}K_{a2} = 13{,}1 \quad (\mathrm{H_3SiO_4^-/H_2SiO_4^{2-}})}$$

### Q15
> [!INDICATION]
> (EF) borde Si et H₃SiO₄⁻, (FG) borde Si et H₂SiO₄²⁻ : écrire les deux demi-équations (combien de protons pour 4 électrons ?) et en déduire les pentes −(m/4)×0,06.

> [!INDICATION]
> Vérifier par le calcul direct (ΔE/ΔpH) avec les coordonnées de E, F, G.

#### Solution
(EF) : $\mathrm{H_3SiO_4^- + 5H^+ + 4e^- = Si + 4H_2O}$ (5 protons, 4 électrons) :

$$\boxed{p_{EF} = -\frac{5}{4}\times0{,}06 = -0{,}075\ \text{V/pH}}$$

(FG) : $\mathrm{H_2SiO_4^{2-} + 6H^+ + 4e^- = Si + 4H_2O}$ (6 protons, 4 électrons) :

$$\boxed{p_{FG} = -\frac{6}{4}\times0{,}06 = -0{,}09\ \text{V/pH}}$$

Contrôle numérique : $\frac{-1{,}832+1{,}584}{13{,}1-9{,}8} = -0{,}075$ V/pH ; $\frac{-1{,}913+1{,}832}{14{,}0-13{,}1} = -0{,}09$ V/pH.

> [!PIEGE]
> Ne pas écrire « pente = −0,06 » pour toutes les droites redox : le coefficient est $-\frac{m}{n}\times0{,}06$ avec $m$ = nombre de H⁺ et $n$ = nombre d'électrons de la demi-équation ; ici n = 4 mais m = 4, 5 puis 6.

#### Compléments de cours — Partie C

**Construction d'un diagramme E-pH.** Frontières redox : loi de Nernst ; pour $\mathrm{Ox + mH^+ + ne^- = Red}$, pente $-\frac{m}{n}\times0{,}06$ V/pH à 298 K, ordonnée à l'origine liée à $E^\circ$ et à la concentration de tracé $C$ des espèces dissoutes. Frontières acido-basiques : verticales à pH = pKa (à concentration de tracé). L'espèce la plus oxydée est en haut, la plus déprotonée à droite.

**Concentration de tracé.** Les frontières entre espèces dissoutes dépendent de $C$ ; on fixe $C$ (souvent $10^{-3}$ ou $10^{-2}$ mol/L) et on retrouve cette valeur en injectant un point chiffré dans la loi de Nernst (Q13).

## D — Oxydation du silicium

Cette partie fait d'abord le bilan thermodynamique de l'oxydation (Q16), puis construit le modèle cinétique de croissance de SiO₂ par diffusion de O₂ et réaction à l'interface (Q17–Q20), et termine sur l'oxydation passive/active de SiC (Q21–Q23). **Rappels de cours** : $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; loi de van't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; loi de Fick $j = -D\,\frac{\partial C}{\partial x}$ ; en régime stationnaire le flux est uniforme (profil linéaire).

### Q16
> [!INDICATION]
> Calculer ΔrH° et ΔrS° de Si + O₂ = SiO₂ à partir des données (attention aux signes : ΔfH° de Si et O₂ est nul), puis ΔrG° = ΔrH° − TΔrS°.

> [!INDICATION]
> log₁₀ K° = −ΔrG°/(RT ln 10) avec RT ln 10 ≈ 5,7 kJ/mol à 298 K. Signe de la variation avec T : loi de van't Hoff et signe de ΔrH°.

#### Solution
$$\Delta_r H^\circ = -904\ \text{kJ}\cdot\text{mol}^{-1}$$

$$\Delta_r S^\circ = 47 - 19 - 205 = -177\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}$$

$$\Delta_r G^\circ = -904\,000 + 298\times177 \approx -8{,}51\times10^{5}\ \text{J}\cdot\text{mol}^{-1}$$

$$\log_{10} K^\circ = \frac{851\,254}{8{,}3\times298\times2{,}303} \approx 149{,}5$$

$$\boxed{K^\circ(298\ \text{K}) \approx 10^{149{,}5} \approx 3\times10^{149}}$$

**Commentaire** : oxydation quasi totale à 298 K. Van't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$ (exothermique), donc $K^\circ$ **diminue** quand $T$ augmente, tout en restant énorme.

> [!PIEGE]
> ΔrS° est **négative** (un gaz O₂ est consommé) : le terme −TΔrS° est positif et réduit |ΔrG°|, mais ΔrG° reste très négatif.

### Q17
> [!INDICATION]
> Loi de Fick : j = −D ∂C/∂x. Quelle hypothèse sur le profil de concentration de O₂ dans la couche d'oxyde rend le calcul simple (profil linéaire) ?

#### Solution
Hypothèse de régime stationnaire → profil linéaire de O₂ entre la surface ($C_0$) et l'interface ($C_i$) :

$$\boxed{j_1 = D\,\frac{C_0 - C_i}{x}}$$

### Q18
> [!INDICATION]
> En régime stationnaire, le flux est le même partout : j₂ = j₁. Poser j₂ = kCᵢ, éliminer Cᵢ entre les deux équations.

#### Solution
$$kC_i = D\frac{C_0 - C_i}{x} \ \Rightarrow\ C_i = \frac{DC_0}{D+kx}$$

$$\boxed{j_2 = \frac{kDC_0}{D+kx} = \frac{C_0}{\dfrac{x}{D}+\dfrac{1}{k}}}$$

> [!METHODE]
> L'écriture $j_2 = \frac{C_0}{x/D + 1/k}$ fait apparaître deux « résistances » en série : la diffusion à travers la couche ($x/D$) et la réaction à l'interface ($1/k$). Celle qui domine fixe le régime (Q20).

### Q19
> [!INDICATION]
> Stœchiométrie : combien de molécules de O₂ pour une unité SiO₂ formée ? L'interface avance de dx en dt : quel volume de SiO₂ est formé par unité de surface, et combien d'unités SiO₂ cela représente-t-il (N unités par unité de volume) ?

#### Solution
La réaction consomme **1 molécule de O₂ par unité SiO₂** formée. L'avancée $dx$ forme $N\,dx$ unités par unité de surface :

$$\boxed{j_2 = N\frac{dx}{dt}}$$

### Q20
> [!INDICATION]
> Égaler les deux expressions de j₂ (Q18 et Q19), puis intégrer dt en fonction de dx (condition x = 0 à t = 0).

> [!INDICATION]
> Discuter selon l'épaisseur : comparer kx et D. Petit x → terme en x dominant ; grand x → terme en x² dominant. Quels régimes de croissance (linéaire, parabolique) ?

#### Solution
$$N\frac{dx}{dt} = \frac{kDC_0}{D+kx} \ \Rightarrow\ dt = \frac{N(D+kx)}{kDC_0}\,dx$$

$$\boxed{t = \frac{N}{C_0}\left(\frac{x}{k}+\frac{x^2}{2D}\right)}$$

- $kx \ll D$ (couche mince) : $t \approx \frac{ND}{kC_0}x$ → croissance **linéaire** $x \propto t$ (réaction d'interface limitante) ;
- $kx \gg D$ (couche épaisse) : $t \approx \frac{Nx^2}{2DC_0}$ → **loi parabolique** $x \propto \sqrt{t}$ (diffusion limitante, modèle de Deal et Grove).

### Q21
> [!INDICATION]
> La passivation exige une couche protectrice : laquelle des deux réactions produit un solide qui reste en surface ?

#### Solution
L'oxydation **passive** est la réaction (2) : $\mathrm{SiC + \frac{3}{2}O_2 = SiO_2(s) + CO}$, car la silice solide forme une barrière protectrice. La réaction (1), qui ne donne que des gaz (SiO, CO), laisse la surface à nu : oxydation **active**.

### Q22
> [!INDICATION]
> Quels paramètres contrôlent la stabilité de SiO(g) par rapport à SiO₂(s) ? Penser à l'effet de la température et de la pression partielle de O₂.

#### Solution
Les deux paramètres déterminants sont la **température** $T$ et la **pression partielle de dioxygène** $p_{O_2}$ : haute $T$ et faible $p_{O_2}$ favorisent SiO(g) (oxydation active) ; $T$ modérée et $p_{O_2}$ élevée favorisent la couche de SiO₂ (passivation).

### Q23
> [!INDICATION]
> Schéma en couches : gaz en haut, SiO₂ au milieu, SiC en bas. Quels gaz traversent la couche de SiO₂, dans quel sens, et où a lieu la réaction ?

#### Solution
```text
        phase gaz
   O2 ───────────────►  interface gaz / SiO2
   ◄──────────────  CO (et CO2)
   ───────────  couche de SiO2 (épaisseur x)  ───────────
        j(O2) = D(C0 − Ci)/x vers l'interface ; CO repart vers le gaz
   ───────────  interface SiO2 / SiC  ───────────
        SiC + 3/2 O2 → SiO2 + CO
   ───────────  substrat SiC  ───────────
```

O₂ diffuse vers l'interface SiO₂/SiC où il oxyde SiC ; le CO formé diffuse en sens inverse à travers la silice. La couche de SiO₂ s'épaissit par consommation du substrat à l'interface interne.

#### Compléments de cours — Partie D

**Thermochimie d'une réaction.** $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ avec $\Delta_r H^\circ = \sum\nu_i\Delta_f H_i^\circ$ et $\Delta_r S^\circ = \sum\nu_i S_{m,i}^\circ$ ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$, soit $\log_{10}K^\circ = \frac{-\Delta_r G^\circ}{2{,}303\,RT}$. Van't Hoff : le signe de $\frac{d\ln K^\circ}{dT}$ est celui de $\Delta_r H^\circ$ (exothermique → K diminue quand T augmente).

**Croissance d'une couche d'oxyde (modèle de Deal et Grove).** O₂ diffuse dans SiO₂ (flux de Fick, profil linéaire en régime stationnaire) et réagit à l'interface Si/SiO₂ ($j_2 = kC_i$). Conservation du flux : $j = \frac{C_0}{x/D + 1/k}$. Bilan de matière à l'interface : $j = N\,dx/dt$. D'où $t = \frac{N}{C_0}(\frac{x}{k} + \frac{x^2}{2D})$ : régime **linéaire** à faible épaisseur (réaction limitante), régime **parabolique** $x^2 = 2kt$... c'est-à-dire $x \propto \sqrt{t}$ à grande épaisseur (diffusion limitante).

**Oxydation passive/active de SiC.** Passive si une couche de SiO₂ solide se forme et protège (réaction (2)) ; active si seuls des gaz se forment (réaction (1), SiO(g) + CO). Le régime dépend essentiellement de $T$ et de $p_{O_2}$ : à haute température et basse $p_{O_2}$, SiO(g) est stable (active) ; sinon la silice passivante se forme.

## Bilan

**Méthodes à retenir** :

- Structure électronique : règles de remplissage → $Z$ donne la configuration ; électrons de valence = couche $n$ max (Q1). Lewis + charge formelle + VSEPR pour l'hypervalence (Q2). Cristallographie : coordinence, comptage dans la maille, contact le long de la liaison tétraédrique $a\sqrt3/4 = 2r$, compacité $C = Z\frac{4}{3}\pi r^3/a^3$ (Q3–Q5).
- Règle des phases à $P$ fixée ($v = C - \varphi + 1$) ; lecture d'un diagramme à eutectique ; règle des moments ; analyse thermique (cassure de pente au liquidus, palier à $v = 0$) (Q6–Q10).
- Diagramme E-pH : loi de Nernst, pente $-\frac{m}{n}\times0{,}06$ V/pH, concentration de tracé, pH = pKa aux verticales (Q11–Q15).
- Thermochimie ($\Delta_r G^\circ$, $K^\circ$, van't Hoff) ; cinétique de croissance d'oxyde : flux de Fick + réaction d'interface, $t = \frac{N}{C_0}(\frac{x}{k}+\frac{x^2}{2D})$, régimes linéaire puis parabolique (Q16–Q20) ; passivation de SiC par SiO₂, paramètres $T$ et $p_{O_2}$ (Q21–Q23).

**Pré-requis à revoir** : règles de remplissage et VSEPR, mailles cristallines et compacité, règle des phases et diagrammes binaires, loi de Nernst et diagrammes E-pH, enthalpie libre et loi de van't Hoff, loi de Fick et régime stationnaire.

**Questions classiques transposables** : Q4–Q5 (paramètre de maille et compacité d'une structure covalente), Q7 (variance et point invariant), Q9–Q10 (règle des moments), Q12–Q13 (Nernst et concentration de tracé), Q15 (pente m/n d'une frontière redox), Q16 (K° et van't Hoff), Q20 (croissance d'oxyde, Deal–Grove), Q21–Q23 (passivation).

**Limites** : les questions appuyées sur les figures non OCRisées (diagrammes binaire et E-pH, schéma cinétique) ont été traitées par la méthode et les points chiffrés ; le liquidus a été modélisé rectiligne [AB]/[BC] faute de tracé. Voir la revue pour le détail.
