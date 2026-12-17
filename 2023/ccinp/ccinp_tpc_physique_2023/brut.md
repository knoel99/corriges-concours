# CCINP TPC — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3f581c2676cf937d96c0c8f0f1d491590f72313#diff-fa8f91b8e00c469d8280d50eaf625c1453d0e446b902c3e2984454781936574a) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2023 (épreuve TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **54 questions** au total (Q1–Q54).

- **Problème 1 — Des oiseaux haut en couleur** (Q1–Q32) : optique géométrique (microscope : grandissement, grossissement commercial, limite de résolution angulaire), couleurs structurales (diffusion de Rayleigh, réseau plan par réflexion, lame à faces parallèles), puis modèle quantique de l'électron π dans le β-carotène (puits infini, inégalité de Heisenberg, niveaux quantifiés, longueur d'onde d'absorption et couleur perçue).
- **Problème 2 — Suspension de voiture** (Q33–Q54) : oscillateur harmonique amorti (équation, facteur de qualité, régimes, résonance), origine de la force d'amortissement (force de pression, écoulement de Poiseuille, force de viscosité), puis électromagnétisme (équation de Maxwell-flux, conservation du flux, principe de l'amortisseur rhéomagnétique).

## Problème 1 — Partie I : Les couleurs structurales

Cette partie comporte trois sous-parties : I.1 « Le bleu de la perruche » (Q1–Q12, microscope puis diffusion de Rayleigh), I.2 « Du vert clair au violet pour le canard colvert » (Q13–Q17, réseau par réflexion) et I.3 « Le colibri aux mille couleurs » (Q18–Q20, lame à faces parallèles et résolution de problème).

### Q1
#### Solution
Pour qu'un œil emmétrope observe **sans fatigue**, l'image finale A2B2 doit être rejetée **à l'infini** en sortie de l'oculaire L2 (l'œil est alors au repos, réglé sur l'infini). L'image intermédiaire A1B1 doit donc se trouver dans le **plan focal objet de L2**. Seul $A_1$ coïncide avec $F_2$, tandis que $B_1$ est hors de l'axe.

### Q2
#### Solution
Construction depuis l'extrémité B de l'objet :

- le rayon issu de B **parallèle à l'axe optique** traverse L1 en passant par le foyer image F1' de l'objectif ;
- le rayon issu de B et passant par le centre O1 de L1 **n'est pas dévié**.

Ces deux rayons émergents se coupent en B1, image de B par L1 ; A1 est l'image de A (même plan perpendiculaire à l'axe). Comme A1B1 est dans le plan focal objet de L2, les rayons issus de B1 émergent de L2 **parallèles entre eux** ; ils font avec l'axe un angle α', qui est le **diamètre angulaire de l'image finale** vue par l'œil placé derrière L2.

On prolonge les deux rayons jusqu'à $L_2$. Ils en ressortent parallèles à la droite $B_1O_2$ (en pointillés), car le rayon passant par $O_2$ ne serait pas dévié. Le schéma est hors échelle.

```text
           L1                            L2
            ↑ I                           ↑       ·
 B ●────→───●                             │     ·
   │  ↘     │ ╲                           │   ·
   │     ╲  │   ╲           A1=F2      O2 │ · α′     F2′
 A ┼──┼─────●─────╲───────────┼───────────●───────────┼────────→
     F1  O1 │  ╲    ╲ F1′     │         · │                   ↗    œil
            │     ╲   ╲       │       ·   │                 ╱   ↗
            │        ╲  ╲     │     ·     │               ╱   ╱
            │           ╲ ╲   │   ·       │             ╱   ╱
            │              ╲╲ │ ·         │           ╱   ╱
            │                 ●           │         ╱   ╱
            │             B1    ╲╲        │       ╱   ╱
            │                     ╲ ╲     │     ╱   ╱
            │                       ╲  ╲  │   ╱   ╱
            │                         ╲   ● ╱   ╱
            │                           ╲ │   ╱
            │                             ● ╱
            ↓                             ↓
```

### Q3
#### Solution
Soit $I$ le point où le rayon horizontal issu de $B$ atteint $L_1$.

Les triangles $F'_1O_1I$ et $F'_1A_1B_1$ sont semblables. On a $\overline{O_1I}=\overline{AB}$ et $B_1$ est sous l'axe, d'où

$$\gamma_1 = \frac{\overline{A_1B_1}}{\overline{AB}} = -\frac{\overline{F_1'A_1}}{f_1'}$$

D'après Q1, $A_1$ coïncide avec $F_2$. On a donc $\overline{F'_1A_1}=\Delta$, d'où

$$\boxed{\gamma_1 = -\frac{\Delta}{f_1'}}$$

### Q4
#### Solution
Le point $B_1$ est dans le plan focal objet de $L_2$. Le rayon $B_1O_2$ donne la direction du faisceau émergent. Dans le triangle rectangle $A_1B_1O_2$, l'approximation des petits angles donne

$$\alpha' \simeq \frac{\lvert\overline{A_1B_1}\rvert}{f_2'} = \frac{\lvert\gamma_1\rvert\, h}{f_2'}$$

$$\boxed{\alpha' = \frac{\Delta\, h}{f_1'\, f_2'}}$$

### Q5
#### Solution
Le point objet correspondant à d_m est le **punctum proximum (PP)** ; celui correspondant à d_M est le **punctum remotum (PR)**. Pour un œil emmétrope :

$$\boxed{d_m \approx 25\ \text{cm}}$$

$$\boxed{d_M = +\infty}$$

### Q6
#### Solution
En petits angles, le diamètre angulaire de l'objet AB vu à l'œil nu depuis la distance d_m est :

$$\boxed{\alpha \simeq \tan\alpha = \frac{h}{d_m}}$$

### Q7
#### Solution
Par définition du grossissement commercial :

$$G_C = \frac{\alpha'}{\alpha}$$

Avec les résultats de Q4 et Q6 (α' = Δh/(f1'f2') et α = h/d_m) :

$$\boxed{G_C = \frac{d_m\,\Delta}{f_1'\, f_2'}}$$

Application numérique avec d_m = 25 cm = 0,25 m, Δ = 16 cm = 0,16 m, f1' = 1,2 cm = 1,2×10⁻² m, f2' = 2,0 cm = 2,0×10⁻² m :

$$\boxed{G_C = \frac{0{,}25 \times 0{,}16}{1{,}2\times10^{-2} \times 2{,}0\times10^{-2}} \approx 1{,}7\times10^{2}}$$

(soit environ 167, sans unité).

### Q8
#### Solution
L'œil résout deux images à la limite $\alpha'=\varepsilon=1'$. Si $\alpha_m$ désigne l'angle sous lequel on verrait à l'œil nu à $d_m$ la plus petite séparation résolue avec le microscope, alors $G_C\alpha_m=\varepsilon$.

$$\alpha_m = \frac{\varepsilon}{G_C}$$

Avec ε = 1' = π/10800 rad ≈ 2,91×10⁻⁴ rad et G_C ≈ 167 :

$$\boxed{\alpha_m = \frac{2{,}91\times10^{-4}}{167} \approx 1{,}7\times10^{-6}\ \text{rad} \ \approx 0{,}36'' }$$

### Q9
#### Solution
Au centre gauche de la photo 3, on repère trois crochets successifs sur une même barbule. Du pied du premier au pied du troisième, on mesure environ $0{,}4$ fois la flèche de $100\ \mu\mathrm{m}$. Pour un seul intervalle, on obtient donc

$$\boxed{d_c \simeq \frac{0{,}4\times100\ \mu\mathrm{m}}{2} \simeq 20\ \mu\mathrm{m}}$$

### Q10
#### Solution
Pour deux points vus à l'œil nu depuis $d_m=25\ \mathrm{cm}$, la séparation limite est

$$d_{\text{œil}} = \varepsilon\, d_m = 2{,}91\times10^{-4} \times 0{,}25 \approx 7{,}3\times10^{-5}\ \text{m} \approx 73\ \mu\text{m}$$

Au travers du microscope, la limite objet vaut α_m·d_m = ε·d_m/G_C :

$$d_{micro} = \frac{7{,}3\times10^{-5}}{167} \approx 4{,}4\times10^{-7}\ \text{m} \approx 0{,}44\ \mu\text{m}$$

La distance mesurée en Q9 est comprise entre ces deux seuils ($0{,}44 < 20 < 73$ en micromètres). Les crochets sont donc **indiscernables à l'œil nu et distincts au microscope** dans le modèle géométrique du sujet.

### Q11
#### Solution
La puissance diffusée par une microgranule vaut P = αω⁴ : elle croît très vite avec la pulsation. En lumière blanche, les radiations de **grande fréquence (bleu, violet) sont beaucoup plus diffusées** que les rouges. Le plumage apparaît donc **bleu** en lumière diffusée. Les radiations non diffusées sont **transmises** à travers la barbe et sont **absorbées par la couche de mélanine noire** située en dessous (figure 4), ce qui évite qu'une lumière complémentaire ne masque le bleu diffusé.

### Q12
#### Solution
En transmission, le faisceau transmis est appauvri en hautes fréquences optiques (bleu/violet diffusés latéralement) et conserve les basses fréquences (rouge/orange). Par analogie avec un **filtre passe-bas électronique** (qui laisse passer les basses fréquences et atténue les hautes — de même qu'un mur transmet les basses fréquences sonores et arrête les aiguës), la première épaisseur de la barbe se comporte comme un **filtre passe-bas en transmission**.

### Q13
#### Solution
Les microlamelles sont des petits miroirs séparés par de la mélanine **absorbante** : la lumière sélectionnée est la lumière **réfléchie** par les lamelles successives. La structure constitue donc un **réseau plan par réflexion** (figure 6b).

### Q14
#### Solution
Sur la figure 6a, $O_{n+1}$ est au-dessus de $O_n$. La source et le point d'observation étant à l'infini, on projette $\overrightarrow{O_nO_{n+1}}$ sur les directions de propagation. Le déplacement du point d'arrivée allonge le trajet incident, tandis que celui du point de départ raccourcit le trajet émergent pour les angles dessinés.

$$\begin{aligned}
(SO_{n+1})-(SO_n)&=a\sin\theta_0,\\
(O_{n+1}M)-(O_nM)&=-a\sin\theta.
\end{aligned}$$

Dans l'ordre de soustraction imposé par l'énoncé,

$$\boxed{\delta(M)=a(\sin\theta_0-\sin\theta)}$$

### Q15
#### Solution
Les interférences sont totalement constructives lorsque la différence de marche est un multiple entier de la longueur d'onde :

$$\boxed{\delta(M) = k\,\lambda_0}$$

avec $k \in \mathbb{Z}$.

### Q16
#### Solution
Sur la figure 6b, la normale servant à mesurer $\theta$ pointe vers la gauche. Avec le sens positif indiqué, la composante verticale du vecteur unitaire du rayon réfléchi vaut $-\sin\theta$. La contribution du trajet émergent devient donc $+a\sin\theta$, celle du trajet incident reste $a\sin\theta_0$. D'après Q15, un maximum vérifie $a(\sin\theta_0+\sin\theta_k)=k\lambda_0$, soit

$$\boxed{\sin\theta_k + \sin\theta_0 = k\,\frac{\lambda_0}{a}}$$

avec $k \in \mathbb{Z}$.

### Q17
#### Solution
En incidence normale, θ0 = 0, la condition du réseau par réflexion devient :

$$\sin\theta_k = k\,\frac{\lambda_0}{a}$$

L'ordre zéro renvoie toutes les couleurs vers le Soleil. Ni A ni B ne se trouvent dans cette direction. Pour $|k|\geq 2$, on aurait $\lambda_0\leq a/2=280\ \mathrm{nm}$, hors du visible. Il reste donc **les ordres $k=\pm1$**, avec $\lambda_0=a|\sin\theta|$.

Les angles se mesurent depuis la direction du Soleil sur la figure 7. La direction de A lui est perpendiculaire et celle de B est la bissectrice.

$$\begin{aligned}
\lambda_A &= 560\ \mathrm{nm}\times\sin 90^\circ = 560\ \mathrm{nm},\\
\lambda_B &= 560\ \mathrm{nm}\times\sin 45^\circ \simeq 396\ \mathrm{nm}.
\end{aligned}$$

D'après le tableau du sujet, **A voit du vert et B du violet**. Cette variation de teinte avec la direction d'observation explique l'iridescence visible sur la photo 4.

### Q18
#### Solution
Sur la figure 8, on note $A$ le point d'incidence sur la face supérieure, $B$ le point de réflexion sur la face inférieure et $C$ le point de sortie sur la face supérieure.

Soit $D$ le projeté orthogonal de $C$ sur le rayon réfléchi en $A$. Les chemins de $C$ et $D$ vers $M$ à l'infini sont égaux, car ces points sont dans un même plan perpendiculaire aux rayons émergents.

Dans le modèle de lame d'air du sujet, l'angle intérieur est $i$. On a $AB+BC=2e/\cos i$ et $AC=2e\tan i$. Il faut retrancher au trajet dans la lame la longueur $AD=AC\sin i$.

$$\delta(M) = (AB+BC) - AD = \frac{2e}{\cos i} - 2e\tan i\,\sin i$$

$$\boxed{\delta(M) = 2e\cos i}$$

### Q19
#### Solution
Sur la photo 7 à la taille du sujet A4, les microlamelles fléchées mesurent environ $4$ à $5\ \mathrm{mm}$ d'épaisseur, perpendiculairement à leur grand axe, bords sombres compris. En retenant $4{,}5\ \mathrm{mm}$ et le grandissement indiqué, on obtient

$$\boxed{e \simeq \frac{4{,}5\ \mathrm{mm}}{6000} \simeq 0{,}75\ \mu\mathrm{m}}$$

### Q20
#### Solution
Résolution de problème, en combinant bilan énergétique et condition d'interférence.

**Énergie.** L'alimentation procure environ $10\ \mathrm{kcal}$ par jour, soit $E_j\simeq4{,}18\times10^4\ \mathrm{J}$. La fraction indiquée pour la rotation vaut

$$E = 10^{-5} \times 4{,}18\times10^{4} \approx 0{,}42\ \text{J}$$

**Angle de rotation.** À l'ordre $p=1$, Q18 donne $\lambda=2e\cos i$. On suppose que la variation de l'incidence correspond à la rotation de la tête dans le plan de la figure. Avec $e\simeq 750\ \mathrm{nm}$ (Q19), on choisit deux longueurs d'onde représentatives.

$$\begin{aligned}
i_R &= \arccos\!\left(\frac{700}{2\times750}\right) \simeq 1{,}09\ \mathrm{rad},\\
i_B &= \arccos\!\left(\frac{475}{2\times750}\right) \simeq 1{,}25\ \mathrm{rad},\\
\Delta i &= i_B-i_R \simeq 0{,}16\ \mathrm{rad}.
\end{aligned}$$

**Durée.** Pour un couple moteur constant $\Gamma=10^{-5}\ \mathrm{N\,m}$, le travail pendant ce balayage vaut $\Gamma\Delta i\simeq1{,}6\times10^{-6}\ \mathrm{J}$. Attribuer les $0{,}42\ \mathrm{J}$ à ce seul geste imposerait un angle $E/\Gamma\simeq4{,}2\times10^4\ \mathrm{rad}$, incompatible avec ce balayage.

On interprète donc le cent millième comme la part de l'énergie quotidienne consacrée à l'ensemble des rotations. On estime la puissance mécanique pendant le geste par sa moyenne sur une journée et on applique $P=\Gamma\Omega$ pour un couple parallèle à l'axe de rotation.

$$\begin{aligned}
P &\simeq \frac{0{,}418\ \mathrm{J}}{86\,400\ \mathrm{s}} \simeq 4{,}8\times10^{-6}\ \mathrm{W},\\
\Omega &\simeq \frac{P}{\Gamma} \simeq 0{,}48\ \mathrm{rad\,s^{-1}}.
\end{aligned}$$

$$\boxed{\Delta t\simeq\frac{\Delta i}{\Omega}\simeq 0{,}34\ \mathrm{s}}$$

On trouve **quelques dixièmes de seconde**, en accord avec la description du sujet. Cette estimation dépend de l'hypothèse sur la puissance. Les seules données d'énergie et de couple ne fixent pas la vitesse de rotation.

## Problème 1 — Partie II : Les couleurs pigmentaires

Le flamant rose doit sa couleur au pigment caroténoïde (β-carotène) de son alimentation ; on modélise l'électron π de cette molécule par une particule dans un puits infini.

### Q21
#### Solution
La figure 10 montre neuf doubles liaisons C=C sur la chaîne et une dans chacun des deux cycles. Chacune apporte deux électrons $\pi$.

$$\boxed{N = 22\ \text{électrons } \pi}$$

### Q22
#### Solution
Sur la figure 10, deux liaisons simples successives séparent la double liaison du cycle droit de la dernière double liaison de la chaîne. Pour modéliser les 22 électrons dans un seul puits comme le demande la suite, on rétablit l'alternance du β-carotène en décalant cette double liaison d'un cran vers la chaîne, comme dans le cycle gauche.

La chaîne conjuguée comporte 22 atomes de carbone, donc 21 intervalles C–C de 0,14 nm. La longueur sur laquelle les électrons π sont libres de se déplacer est :

$$\boxed{L = 21 \times 0{,}14\ \text{nm} \approx 2{,}94\ \text{nm} \approx 2{,}9\ \text{nm}}$$

### Q23
#### Solution
Au fond du puits infini, l'énergie de l'électron est purement cinétique :

$$\boxed{E = \frac{p_x^2}{2m_e}}$$

### Q24
#### Solution
D'après Q23 et la définition de la variance donnée dans l'énoncé,

$$\begin{aligned}
\langle E\rangle &= \frac{\langle p_x^2\rangle}{2m_e}\\
&=\frac{(\Delta p_x)^2+\langle p_x\rangle^2}{2m_e}.
\end{aligned}$$

À dispersion fixée, le minimum est atteint pour $\langle p_x\rangle=0$. Ainsi

$$\boxed{\langle E\rangle\geq\frac{(\Delta p_x)^2}{2m_e}}$$

### Q25
#### Solution
L'inégalité de Heisenberg sous la forme donnée dans le sujet impose $\Delta p_x\gtrsim\hbar/\Delta x$. En élevant au carré et en appliquant Q24, on obtient

$$\boxed{\langle E\rangle \gtrsim \frac{\hbar^2}{2m_e\,(\Delta x)^2}}$$

### Q26
#### Solution
Classiquement, la particule peut être **au repos au fond du puits** : E_min = 0. Pour une particule quantique, le confinement impose Δp_x > 0, donc une **énergie cinétique minimale non nulle** : E_min > 0 (énergie de confinement) — c'est une conséquence purement quantique du confinement.

### Q27
#### Solution
Les extrémités fixes de la corde sont des nœuds de l'onde stationnaire. Deux nœuds consécutifs étant séparés de $\lambda/2$, la corde contient un nombre entier de demi-longueurs d'onde. La fonction d'onde de l'électron s'annule elle aussi aux deux parois du puits infini. Dans les deux cas,

$$L = n\,\frac{\lambda}{2}$$

$$\lambda = \frac{2L}{n}$$

avec $n \in \mathbb{N}^*$.

La longueur d'onde associée à l'électron π est donc **quantifiée** (n entier > 0).

### Q28
#### Solution
Relation de Louis de Broglie p = h/λ avec λ = 2L/n :

$$p = \frac{nh}{2L}$$

L'énergie cinétique de l'électron est alors quantifiée :

$$E_n = \frac{p^2}{2m_e} = \frac{n^2 h^2}{8m_e L^2}$$

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2m_e L^2}}$$

avec $n \in \mathbb{N}^*$.

### Q29
#### Solution
On remplit les niveaux par énergie croissante, avec deux électrons de spins opposés par niveau. Voici le diagramme de l'état fondamental, énergie croissante vers le haut et espacements hors échelle.

$$\begin{array}{rc}
E_{12} & \underline{\phantom{\uparrow\;\downarrow}}\ \text{vide}\\
E_{11} & \underline{\uparrow\;\downarrow}\\
E_{10} & \underline{\uparrow\;\downarrow}\\
E_{9} & \underline{\uparrow\;\downarrow}\\
E_{8} & \underline{\uparrow\;\downarrow}\\
E_{7} & \underline{\uparrow\;\downarrow}\\
E_{6} & \underline{\uparrow\;\downarrow}\\
E_{5} & \underline{\uparrow\;\downarrow}\\
E_{4} & \underline{\uparrow\;\downarrow}\\
E_{3} & \underline{\uparrow\;\downarrow}\\
E_{2} & \underline{\uparrow\;\downarrow}\\
E_{1} & \underline{\uparrow\;\downarrow}
\end{array}$$

Les 22 électrons occupent les 11 premiers niveaux. L'excitation la moins coûteuse fait passer un électron du dernier niveau occupé au premier niveau vide, soit **$n=11\longrightarrow n=12$**.

$$\begin{aligned}
\Delta E &= E_{12}-E_{11}\\
&= \frac{(12^2-11^2)\pi^2\hbar^2}{2m_e L^2}\\
&= \frac{23\,\pi^2\hbar^2}{2m_e L^2}.
\end{aligned}$$

### Q30
#### Solution
Le photon susceptible d'être absorbé vérifie hc/λ = ΔE, donc :

$$\boxed{\lambda = \frac{hc}{\Delta E} = \frac{8\,m_e c\, L^2}{23\,h}}$$

### Q31
#### Solution
Application numérique avec L = 2,94×10⁻⁹ m, m_e = 9,1×10⁻³¹ kg, c = 3,0×10⁸ m/s, h = 6,6×10⁻³⁴ J·s :

$$\lambda = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (2{,}94\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 1{,}2\times10^{-6}\ \text{m} \approx 1{,}2\ \mu\text{m}$$

$$\boxed{\lambda \approx 1{,}2\ \mu\text{m} :\ \text{domaine infrarouge}}$$

**Ce n'est pas cohérent** avec le spectre d'absorbance de la figure 9 (bandes à 400–500 nm, dans le violet et le bleu) : le modèle du puits infini de largeur L = 2,94 nm est trop grossier.

### Q32
#### Solution
Avec la longueur corrigée L_cor = 1,8 nm (λ ∝ L²) :

$$\lambda_{cor} = \frac{8\,m_e c\, L_{cor}^2}{23\,h} = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (1{,}8\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 4{,}7\times10^{-7}\ \text{m}$$

$$\boxed{\lambda_{cor} \approx 470\ \text{nm} :\ \text{bleu (450–500 nm), cohérent avec la figure 9}}$$

Le caroténoïde absorbe surtout dans le bleu et le violet. La lumière diffusée par les plumes est donc enrichie en teintes chaudes. La part de lumière blanche également diffusée éclaircit la teinte rougeâtre, ce qui peut donner le **rose** observé.

## Problème 2 — Suspension de voiture

### Q33
#### Solution
Exemple de référentiel galiléen : le **référentiel terrestre** (du laboratoire), supposé galiléen pendant la durée de l'expérience car la rotation de la Terre y est négligeable. Deux référentiels galiléens sont en **translation rectiligne uniforme l'un par rapport à l'autre** (leur vecteur vitesse relative est constant) : les lois de la mécanique y ont la même forme.

### Q34
#### Solution
Le véhicule repose de façon équivalente sur quatre amortisseurs identiques :

$$\boxed{m = \frac{M}{4}}$$

## Problème 2 — Partie I : Suspension passive

### Q35
#### Solution
La masse repose sur le ressort (figure 13), qui est donc **comprimé**. En projection vers le haut, l'équilibre s'écrit

$$k\,(\ell_0-\ell_{\text{éq}})-mg=0$$

$$\boxed{\ell_{\text{éq}}=\ell_0-\frac{mg}{k}}$$

### Q36
#### Solution
En notant z = ℓ − ℓ_éq le déplacement depuis l'équilibre, le PFD s'écrit m z̈ = −kz, soit z̈ + (k/m)z = 0 :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

**Analyse dimensionnelle** : [k] = N/m = kg·s⁻², donc [k/m] = s⁻² et [ω0] = s⁻¹ = rad/s, conforme à une pulsation.

### Q37
#### Solution
En **parallèle**, les deux ressorts ont le **même allongement** x ; les forces qu'ils exercent s'ajoutent :

$$F = k_1 x + k_2 x = (k_1 + k_2)\,x$$

La constante de raideur équivalente est donc :

$$\boxed{k_p = k_1 + k_2}$$

### Q38
#### Solution
Les quatre amortisseurs identiques sont en parallèle pour le véhicule entier (chacun supporte m = M/4) :

$$\boxed{k_v = 4k}$$

### Q39
#### Solution
La pulsation propre de la voiture vaut Ω0 = √(k_v/M). Avec k_v = 4k et m = M/4 :

$$\begin{aligned}
\Omega_0 &= \sqrt{\frac{4k}{M}}\\
&= \sqrt{\frac{k}{M/4}}\\
&= \sqrt{\frac{k}{m}}.
\end{aligned}$$

$$\boxed{\Omega_0 = \omega_0}$$

### Q40
#### Solution
Sur l'axe vertical ascendant, le poids a pour composante $-mg$. Avec $z=\ell-\ell_{\text{éq}}=\ell-\ell_0+mg/k$ d'après Q35, la deuxième loi de Newton donne

$$\begin{aligned}
m\ddot z &=-mg-k(\ell-\ell_0)-h\dot z\\
&=-kz-h\dot z.
\end{aligned}$$

$$m\,\ddot{z} + h\,\dot{z} + k\,z = 0$$

$$\boxed{\ddot{z} + \frac{\omega_0}{Q}\,\dot{z} + \omega_0^2\, z = 0}$$

avec, par identification :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{m\omega_0}{h} = \frac{\sqrt{km}}{h}}$$

### Q41
#### Solution
Le régime critique (retour le plus rapide sans oscillation) correspond au discriminant nul, soit Q = 1/2. Avec Q = √(km)/h :

$$\sqrt{k_c m} = \frac{h}{2}$$

$$\boxed{k_c = \frac{h^2}{4m}}$$

### Q42
#### Solution
En chargeant le véhicule, la masse m supportée par chaque amortisseur **augmente**, donc Q = √(km)/h augmente (k et h fixés). Le régime devient **pseudopériodique** dès que Q > 1/2, c'est-à-dire dès que :

$$\boxed{m > \frac{h^2}{4k}}$$

**Oui**, il existe un risque de passer en régime pseudopériodique si l'on charge trop le véhicule (masse totale M > h²/k).

### Q43
#### Solution
On peut porter en abscisse la **pulsation réduite** $x=\omega/\omega_0$, où $\omega_0=\sqrt{k/m}$ dépend de la masse, et en ordonnée l'**amplitude du déplacement** $Z$ en mètres, éventuellement divisée par sa valeur statique $Z(0)$. Les quatre courbes de la figure 16 partent de la même ordonnée.

### Q44
#### Solution
Supposons une force sinusoïdale d'amplitude $F_0$ fixée. En régime forcé, l'équation de Q40 donne pour l'amplitude complexe $\underline Z$

$$\left(k-m\omega^2+\mathrm{i}h\omega\right)\underline Z=F_0.$$

En prenant le module et en divisant par $Z(0)=F_0/k$, on obtient

$$\frac{Z(x)}{Z(0)}=\frac{1}{\sqrt{(1-x^2)^2+x^2/Q^2}}.$$

À $x>0$ fixé, cette amplitude croît avec $Q=\sqrt{km}/h$, donc avec $m$ pour $k$ et $h$ fixés. La **courbe 4**, en trait mixte, est au-dessus des autres et présente le pic le plus haut. Elle correspond à **la masse la plus élevée**.

## Problème 2 — Partie II : Origine de la force de l'amortisseur

### Q45
#### Solution
Si le piston se déplace vers la droite (v > 0), la cavité de droite est comprimée et celle de gauche détendue : P2 > P1, donc ΔP = P1 − P2 < 0. v et ΔP sont de signes contraires :

$$\boxed{\alpha < 0}$$

### Q46
#### Solution
La force de pression sur le piston vaut $\vec{F}_p = \Delta P\, S\, \vec{e_z}$. Avec v = αΔP, on a ΔP = v/α, donc :

$$\vec{F}_p = \frac{S}{\alpha}\, v\, \vec{e_z}$$

Comme α < 0 (Q45), on peut écrire :

$$\boxed{\vec{F}_p = -h_1\, v\, \vec{e_z}}$$

avec $h_1 = -S/\alpha > 0$ (puisque $\alpha < 0$).

### Q47
#### Solution
Loin des extrémités, la symétrie de révolution de la conduite et des conditions d'écoulement exclut une dépendance en $\theta$. L'écoulement étant axial, un tube de courant élémentaire à rayon fixé a une section constante $\mathrm dS$. Son débit volumique $v_f\,\mathrm dS$ se conserve par incompressibilité. Ainsi $v_f$ ne dépend pas de $z$.

$$\boxed{\vec{v}_f = v_f(r)\, \vec{e_z}}$$

### Q48
#### Solution
Les pressions sur les bases du cylindre de fluide donnent la résultante $\Delta P\,\pi r^2\vec e_z$. Les pressions latérales se compensent. Pour choisir le signe du terme visqueux, considérons un profil qui décroît avec $r$. Le fluide extérieur, plus lent, freine alors le cylindre intérieur. La composante de la force sur celui-ci a donc le même signe que $\mathrm dv_f/\mathrm dr$.

Sur la surface latérale $2\pi rL$, cette force vaut $\eta\,2\pi rL\,(\mathrm dv_f/\mathrm dr)\,\vec e_z$. La deuxième loi de Newton appliquée au système fermé pendant $\mathrm dt$ donne

$$\boxed{\vec{p}(t+dt) - \vec{p}(t) = \left[\Delta P\,\pi r^2 + \eta\, 2\pi r L\, \frac{dv_f}{dr}\right] dt\, \vec{e_z}}$$

### Q49
#### Solution
En régime stationnaire, la quantité de mouvement du volume commun est la même aux deux dates. Il reste à comparer les tranches 1 et 2 de la figure 18.

À chaque rayon, elles ont la même vitesse $v_f(r)\vec e_z$ d'après Q47. Pour un élément de section $\mathrm dS$, la masse qui passe à chaque extrémité dans le sens de la figure vaut $\rho\,v_f(r)\,\mathrm dt\,\mathrm dS$, où $\rho$ est la masse volumique. Les deux tranches ont donc la même quantité de mouvement. Ainsi

$$\vec{p}(t+dt) - \vec{p}(t) = \vec{0}$$

En combinant avec Q48 :

$$\Delta P\,\pi r^2 + \eta\, 2\pi r L\, \frac{dv_f}{dr} = 0$$

$$\boxed{\frac{dv_f}{dr} = -\frac{\Delta P}{2\eta L}\, r}$$

### Q50
#### Solution
D'après (2) : $(dv_f/dr)_{r_1} = -\Delta P\, r_1/(2\eta L)$ et $(dv_f/dr)_{r_2} = -\Delta P\, r_2/(2\eta L)$. En injectant dans (3) :

$$\begin{aligned}
\vec F_v&=\left(-\Delta P\,\pi r_1^2+\Delta P\,\pi r_2^2\right)\vec e_z\\
&=\Delta P\,\pi(r_2^2-r_1^2)\,\vec e_z.
\end{aligned}$$

Avec (1), ΔP = v/α, donc :

$$\boxed{\vec{F}_v = -h_2\, v\, \vec{e_z}}$$

avec :

$$h_2 = \frac{\pi\,(r_2^2 - r_1^2)}{\lvert\alpha\rvert} > 0$$

La force de viscosité est bien proportionnelle à la vitesse du piston.

## Problème 2 — Partie III : Suspension active

### Q51
#### Solution
L'équation locale de Maxwell-flux (Maxwell-Thomson) est

$$\boxed{\operatorname{div}\vec B=0}$$

Par le théorème de la divergence, pour toute surface fermée $\Sigma$ délimitant un volume $V$,

$$\oiint_{\Sigma}\vec B\cdot\mathrm d\vec S
=\iiint_V\operatorname{div}\vec B\,\mathrm dV=0.$$

Le flux magnétique est **conservatif**. En particulier, il est identique à travers deux sections d'un même tube de champ orientées dans le sens du champ.

### Q52
#### Solution
Sur la figure 19, les lignes de champ vont vers la gauche dans la bobine et reviennent vers la droite dans le canal annulaire. Elles font demi-tour sur une courte distance **aux extrémités gauche et droite de la bobine**. La direction de $\vec B$ y change rapidement et les lignes se resserrent à l'entrée du canal étroit, où le champ est plus intense.

```text
               canal
         ╭───────→───────╮
         ↑               ↓
         ╰───────←───────╯
               bobine
```

### Q53
#### Solution
On note $B_{\mathrm{int}}$ et $B_c$ les normes des champs, supposés uniformes sur chaque section. On ferme un tube de champ par une section de la bobine et une section du canal. Le flux latéral est nul car le champ est tangent aux parois du tube. Les deux sections ont des flux sortants de signes opposés. La forme intégrale de Maxwell-flux donne donc

$$-B_{\mathrm{int}}\pi r_1^2+B_c\pi(r_2^2-r_1^2)=0.$$

$$\boxed{B_c=\frac{r_1^2}{r_2^2-r_1^2}\,B_{\mathrm{int}}}$$

Le canal assure le retour du flux (figure 19). Les deux champs sont de **sens opposés**. Comme $\vec B_{\mathrm{int}}=-Kni\,\vec e_z$, on a

$$\vec B_c=+\frac{r_1^2}{r_2^2-r_1^2}\,Kni\,\vec e_z.$$

### Q54
#### Solution
Quand l'intensité du courant augmente, le champ dans le canal se renforce (Q53). Les dipôles s'orientent dans le sens du champ. La force $\vec F_m=(\vec m\cdot\vec\nabla)\vec B$ est particulièrement sensible aux variations du champ près des extrémités de la bobine. Pour les dipôles alignés, elle tend à les attirer vers les régions de champ plus intense.

Les particules peuvent s'organiser en chaînes qui gênent l'écoulement dans le canal. La viscosité apparente et le coefficient $h$ augmentent. À vitesse donnée du piston, la force de freinage est alors plus grande. **Le courant permet ainsi de régler l'amortissement.**

## Bilan

- **Problème 1 (couleurs des oiseaux)** : microscope — image intermédiaire dans le plan focal objet de l'oculaire, γ1 = −Δ/f1', G_C = d_mΔ/(f1'f2') ≈ 167, limite de résolution α_m = ε/G_C ≈ 1,7×10⁻⁶ rad ; diffusion de Rayleigh P = αω⁴ (le bleu est diffusé, le transmis est filtré passe-bas et absorbé par la mélanine) ; réseau par réflexion : sinθ_k + sinθ0 = kλ0/a, colvert : 560 nm (vert) pour A à 90° et 396 nm (violet) pour B à 45° (a = 0,56 μm) ; lame à faces parallèles : δ = 2e cos i ; modèle quantique de l'électron π : E_n = n²π²ℏ²/(2m_eL²), 22 électrons → HOMO n = 11, LUMO n = 12, λ = 8m_ecL²/(23h) ≈ 1,2 μm (IR, non cohérent) puis λ_cor ≈ 470 nm (bleu) avec L_cor = 1,8 nm — le caroténoïde absorbe le bleu, le flamant paraît rose.
- **Problème 2 (suspension)** : oscillateur amorti z̈ + (ω0/Q)ż + ω0²z = 0 avec ω0 = √(k/m), Q = √(km)/h ; régime critique Q = 1/2, k_c = h²/(4m) ; chargement → m augmente → risque pseudopériodique si m > h²/(4k) ; résonance : pic le plus haut pour la masse la plus élevée (courbe 4) ; force d'amortissement = force de pression (h1 = −S/α, α < 0) + force de viscosité de Poiseuille (h2 = π(r2²−r1²)/|α|) ; Maxwell-flux : $\operatorname{div}\vec B=0$ → flux de B conservatif ; $B_c=r_1^2B_{\mathrm{int}}/(r_2^2-r_1^2)$ en norme, champs de sens opposés ; l'amortisseur rhéomagnétique règle h par le courant i via l'alignement des particules ferromagnétiques dans le canal.
