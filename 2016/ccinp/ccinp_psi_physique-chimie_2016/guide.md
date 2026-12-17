# CCINP PSI — Physique-chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-Chimie du concours CCINP, filière PSI, session 2016 (épreuve PSIPC03, mercredi 4 mai 2016, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Thème unique : « Utilisation des métaux, corrosion et contrôle non destructif », avec les données numériques et constantes rassemblées en page 16 du sujet.

**Découpage et notions mobilisées** — 35 questions en deux parties :

- **Chimie (Q1–Q7)** : cristallographie (maille cubique centrée, masse volumique) ; cinétique de la corrosion uniforme via la loi de Faraday ($v_{cor} = K j$) ; diagramme E-pH du magnésium, produit de solubilité, protection cathodique par anode sacrificielle (pile fonte/Mg, réaction de réduction de O₂ dissous à pH neutre).
- **Physique (Q8–Q35)** : trois blocs suivis de questions d'analyse courte. (i) Courants de Foucault dans un tube conducteur placé dans une bobine : induction (Maxwell-Faraday), puissance dissipée, résistance et inductance apparentes, loi de Lenz, influence de l'orientation d'une fissure (Q8–Q12). (ii) Diffusion du champ magnétique dans un conducteur semi-infini : équation de diffusion, épaisseur de peau, puissance Joule, tableau de valeurs (Q13–Q16). (iii) Électronique du contrôle non destructif : convertisseur courant-tension à A.Li. (stabilité), déphaseur, puis validation expérimentale sur deux bobines couplées (fonction de transfert passe-haut, diagrammes de Bode, loi en cos θ) (Q17–Q25). Enfin **Q26–Q35** : dix réponses courtes (30 mots max, mots-clés à souligner) sur les phénomènes du préambule.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 6–7 minutes par question. Les questions rapides à ne pas manquer : Q1–Q2 (cristallographie classique), Q3 (Faraday + conversion d'unités), Q4 (produit de solubilité), Q9–Q10 (calcul de circulation puis puissance), Q13–Q14 (équation de diffusion standard), Q16 (lois d'échelle), Q17 (transmittance d'un montage à A.Li.), Q19 (passe-tout), Q22 (transformateur ouvert), Q26–Q35 (questions courtes mais exigeantes : un critère analytique précis par réponse). Les questions Q11–Q12 et Q23–Q25 demandent du recul physique plus que du calcul.

**Limite de la source** : extraction texte sans OCR ; les figures (structure CC, diagramme E-pH, schémas, Bode, courbe F0(cos θ)) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir aussi la revue).

## Chimie — Structure du fer et vitesse de corrosion (Q1–Q3)

Cette partie introduit le fer (maille CC) puis quantifie la corrosion uniforme par la loi de Faraday. **Rappel de cours** : dans une maille cubique centrée, les atomes se touchent suivant la grande diagonale du cube ; la masse volumique s'obtient par $\rho = \text{masse de la maille}/\text{volume de la maille}$. Pour la corrosion, la demi-réaction $\mathrm{X = X^{2+} + 2e^-}$ lie la quantité de métal dissous à la charge ayant circulé : $n_X = q/(2F)$.

### Q1
> [!INDICATION]
> Compter les atomes de la maille : sommets (partagés entre 8 mailles) et centre (entier).

> [!INDICATION]
> Dans une maille cubique centrée, le contact atomique se fait suivant la grande diagonale du cube ; exprimer cette diagonale en fonction de $a$ et de $R_{Fe}$.

#### Solution
Maille cubique centrée : 8 atomes aux sommets, chacun partagé entre 8 mailles, plus 1 atome au centre :

$$N = 8\times\frac{1}{8} + 1$$

$$\boxed{N = 2\ \text{atomes par maille}}$$

Le contact atomique se fait suivant la grande diagonale du cube, de longueur $\sqrt{3}\,a$, qui vaut $4R_{Fe}$ (deux rayons au centre, un à chaque extrémité) :

$$\sqrt{3}\,a = 4R_{Fe}$$

$$\boxed{R_{Fe} = \frac{\sqrt{3}}{4}\,a}$$

> [!METHODE]
> Maille CC : $N = 2$ et contact suivant la diagonale $\sqrt{3}a = 4R$ (à ne pas confondre avec la maille CFC : $N = 4$ et contact suivant la face $\sqrt{2}a = 4R$).

### Q2
> [!INDICATION]
> Écrire la masse d'une maille ($N M_{Fe}/N_A$) et son volume ($a^3$), puis $\rho_{Fe} = m/a^3$.

> [!INDICATION]
> Éliminer $a$ grâce à la relation de Q1, puis lire l'exposant de $7{,}9\times10^n$.

#### Solution
La masse d'une maille vaut $2M_{Fe}/N_A$ et son volume $a^3$ ; avec $a = 4R_{Fe}/\sqrt{3}$ :

$$\rho_{Fe} = \frac{2M_{Fe}}{N_A a^3}$$

$$\rho_{Fe} = \frac{2M_{Fe}}{N_A}\cdot\frac{3\sqrt{3}}{64R_{Fe}^3}$$

$$\boxed{\rho_{Fe} = \frac{3\sqrt{3}\,M_{Fe}}{32\,N_A\,R_{Fe}^3}}$$

Application numérique : $\rho_{Fe} = 7{,}9\times10^{n}\ \text{kg}\cdot\text{m}^{-3}$ ; comme $7{,}9\times10^3 \approx 7900\ \text{kg}\cdot\text{m}^{-3}$ :

$$\boxed{n = 3}$$

### Q3
> [!INDICATION]
> La masse corrodée occupe le volume $S\,e(t)$ : écrire $m(t) = \rho_X S e(t)$.

> [!INDICATION]
> Relier la masse de métal dissous à la charge $q = I_{cor}t$ par la demi-réaction (2 électrons par ion $\mathrm{X^{2+}}$) : $n_X = I_{cor}t/(2F)$, puis $m = M_X n_X$. Égaler les deux expressions.

> [!INDICATION]
> Pour l'application numérique : $j = I_{cor}/S$, puis convertir m·s⁻¹ en mm·an⁻¹ (1 an $\approx 3{,}156\times10^7$ s). Enfin, comparer à la tolérance de 1 µm·an⁻¹ avec $j = 10^{-2}$ A·m⁻².

#### Solution
Masse de métal corrodé à la date $t$ :

$$m(t) = \rho_X\,S\,e(t)$$

Demi-réaction $\mathrm{X = X^{2+} + 2e^-}$ : la quantité d'électrons ayant circulé vaut $n_e = I_{cor}t/F$, d'où $n_X = n_e/2$ et :

$$m(t) = M_X\,\frac{I_{cor}t}{2F}$$

En égalant et avec $j = I_{cor}/S$ :

$$\frac{e(t)}{t} = \frac{M_X\,I_{cor}}{2F\,\rho_X\,S}$$

$$\boxed{v_{cor} = \frac{e(t)}{t} = \frac{M_X}{2F\rho_X}\,j = K\,j}$$

$$\boxed{K = \frac{M_X}{2F\rho_X}}$$

Conversion pour $v_{cor}$ en mm·an⁻¹ et $j$ en A·m⁻² :

$$K[\text{mm}\cdot\text{an}^{-1}/(\text{A}\cdot\text{m}^{-2})] = \frac{M_X}{2F\rho_X}\times10^{3}\times3{,}156\times10^{7}$$

Cuivre ($M_{Cu} = 63{,}5\times10^{-3}$ kg·mol⁻¹, $\rho_{Cu} = 8900$ kg·m⁻³, $F = 96500$ C·mol⁻¹) :

$$K_{Cu} = \frac{63{,}5\times10^{-3}}{2\times96500\times8900}\times3{,}156\times10^{10}$$

$$\boxed{K_{Cu} \approx 1{,}17\ \text{mm}\cdot\text{an}^{-1}\ \text{pour}\ 1\ \text{A}\cdot\text{m}^{-2}}$$

Fonte à l'air libre ou enterrée ($j \approx 10^{-2}$ A·m⁻², $K \approx 1{,}16$ d'après le tableau 1) :

$$v_{cor} = K j \approx 1{,}16\times10^{-2}\ \text{mm}\cdot\text{an}^{-1}$$

$$\boxed{v_{cor} \approx 10^{-2}\ \text{mm}\cdot\text{an}^{-1} = 10\ \mu\text{m}\cdot\text{an}^{-1}}$$

C'est dix fois la vitesse tolérée ($\approx 1\ \mu$m·an⁻¹ $= 10^{-3}$ mm·an⁻¹) : **la corrosion de la fonte nue est d'un ordre de grandeur trop rapide**, d'où la nécessité d'une protection (anode sacrificielle, Q7).

> [!PIEGE]
> Ne pas oublier le facteur 2 de la demi-réaction ($\mathrm{X^{2+} + 2e^-}$) ni la conversion d'unités (m·s⁻¹ → mm·an⁻¹ : $\times 10^3 \times 3{,}156\times10^7$). Le résultat $K \approx 1$ mm·an⁻¹ par A·m⁻² est universel quel que soit le métal (ordre de grandeur métallurgique annoncé dans l'énoncé).

#### Compléments de cours — cristallographie et corrosion uniforme

**Compacité et masse volumique d'une maille.** Masse de la maille $= N M/N_A$ ; volume $= a^3$ ; d'où $\rho = N M/(N_A a^3)$. En maille CC ($N=2$, $a = 4R/\sqrt{3}$) : $\rho = 3\sqrt{3}M/(32N_A R^3)$ (Q1–Q2).

**Loi de Faraday et corrosion.** Pour une oxydation $\mathrm{X = X^{z+} + z e^-}$, la masse dissoute vaut $m = M_X I t/(zF)$. La vitesse de perte d'épaisseur $v_{cor} = e/t$ s'exprime en fonction de la densité de courant $j = I/S$ : $v_{cor} = \dfrac{M_X}{zF\rho_X} j$ (Q3, avec $z = 2$). Ordre de grandeur : $K = v_{cor}/j \approx 1$ mm·an⁻¹ par A·m⁻² pour la plupart des métaux.

## Chimie — Diagramme E-pH du magnésium et protection de la canalisation (Q4–Q7)

Cette partie construit le diagramme E-pH de Mg (espèces Mg, Mg²⁺, Mg(OH)₂) et l'applique à la protection d'une canalisation enterrée. **Rappel de cours** : frontière de précipitation d'un hydroxyde $M(OH)_z$ : $K_s = [M^{z+}][OH^-]^z$ ; diagramme E-pH lu en domaines d'existence (immunité en bas, corrosion quand l'espèce oxydée est dissoute, passivation quand elle est solide) ; pile de corrosion : le métal le plus réducteur (potentiel standard le plus bas) est l'anode.

### Q4
> [!INDICATION]
> Écrire le produit ionique $Q = [\mathrm{Mg^{2+}}][\mathrm{OH^-}]^2$ de la dissolution de $\mathrm{Mg(OH)_2}$ et le comparer à $K_s$.

> [!INDICATION]
> $[\mathrm{Mg^{2+}}] = 10^{-2}$ mol·L⁻¹ (solution de chlorure de magnésium) ; en déduire $[\mathrm{OH^-}]$ minimal, puis $pOH$ et $pH$ ($pH + pOH = 14$).

#### Solution
$\mathrm{Mg(OH)_2 \rightleftharpoons Mg^{2+} + 2OH^-}$, $K_s = [\mathrm{Mg}^{2+}][\mathrm{OH}^-]^2 = 10^{-10{,}7}$. Le précipité apparaît dès que $Q \geq K_s$, avec $[\mathrm{Mg}^{2+}] = 10^{-2}$ mol·L⁻¹ :

$$[\mathrm{OH}^-]^2 \geq \frac{K_s}{[\mathrm{Mg}^{2+}]} = \frac{10^{-10{,}7}}{10^{-2}} = 10^{-8{,}7}$$

$$[\mathrm{OH}^-] \geq 10^{-4{,}35}\ \text{mol}\cdot\text{L}^{-1}$$

soit $pOH \leq 4{,}35$ :

$$\boxed{pH_1 = 14 - 4{,}35 \approx 9{,}65}$$

### Q5
> [!INDICATION]
> Rappeler la règle de calcul du nombre d'oxydation (somme des NO = charge de l'espèce).

> [!INDICATION]
> Lire le diagramme : pour $pH < pH_1$, pas de solide ; la frontière horizontale sépare le métal (bas) de l'ion dissous (haut). Pour $pH > pH_1$, la frontière inclinée borde le domaine du solide.

#### Solution
Nombres d'oxydation de Mg : $\mathrm{Mg}$ : 0 ; $\mathrm{Mg}^{2+}$ : +II ; $\mathrm{Mg(OH)_2}$ : +II.

Attribution des domaines (figure 3, image) :

$$\boxed{D1 = \mathrm{Mg}\ \text{(métal)}}$$

$$\boxed{D2 = \mathrm{Mg}^{2+}\ \text{(ion dissous)}}$$

$$\boxed{D3 = \mathrm{Mg(OH)_2}\ \text{(solide)}}$$

### Q6
> [!INDICATION]
> Définir chaque phénomène par le devenir du métal : oxydé dissous (corrosion), recouvert d'un film solide protecteur (passivation), stable (immunité). Relier chacun à un domaine de la figure 3.

#### Solution
- **Corrosion** : domaine où le métal est oxydé sous forme d'espèce dissoute, ici $\mathrm{Mg}^{2+}$ (domaine **D2**) : le métal est consommé.
- **Passivation** : domaine où le métal se recouvre d'un film solide d'hydroxyde, ici $\mathrm{Mg(OH)_2}$ (domaine **D3**), qui le protège.
- **Immunité** : domaine où le métal est thermodynamiquement stable (domaine **D1**, bas potentiel) : aucune oxydation, typiquement assuré par une protection cathodique.

### Q7
> [!INDICATION]
> Comparer les potentiels standard des couples Fe²⁺/Fe et Mg²⁺/Mg : le métal le plus réducteur (E° le plus bas) est l'anode de la pile.

> [!INDICATION]
> Le circuit est fermé par le sol (électrolyte) : migration des ions dans le sol ; dans le fil, les électrons vont de l'anode vers la cathode, le courant conventionnel en sens inverse.

> [!INDICATION]
> À la cathode, en milieu neutre aéré ($pH \approx 7$), c'est O₂ dissous qui se réduit : écrire la demi-réaction, puis le bilan global (multiplier l'oxydation de Mg par 2).

#### Solution
Schéma (à reproduire) : canalisation en fonte et électrode de magnésium enterrées, reliées par un fil conducteur ; le sol humide joue le rôle d'électrolyte.

- $E°(\mathrm{Mg^{2+}/Mg}) = -2{,}36$ V $< E°(\mathrm{Fe^{2+}/Fe}) = -0{,}44$ V : **le magnésium est l'anode** (il s'oxyde : $\mathrm{Mg \rightarrow Mg^{2+} + 2e^-}$), **la canalisation en fonte est la cathode**.
- Dans le fil conducteur, le courant de corrosion $I$ circule de la cathode (fonte) vers l'anode (Mg) ; les électrons se déplacent en sens inverse, de l'anode (Mg) vers la cathode (fonte). Dans le sol, le courant circule de l'anode vers la cathode par migration des ions : **le circuit est fermé par le sol (électrolyte)**.
- À la cathode, en milieu neutre aéré, **le dioxygène dissous** se réduit : $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$.
- Bilan global (anode ×2 + cathode) :

$$2\,\mathrm{Mg} + \mathrm{O_2} + 2\,\mathrm{H_2O} \rightarrow 2\,\mathrm{Mg^{2+}} + 4\,\mathrm{OH^-}$$

$$\boxed{2\,\mathrm{Mg} + \mathrm{O_2} + 2\,\mathrm{H_2O} \rightarrow 2\,\mathrm{Mg(OH)_2}\downarrow}$$

La fonte, cathode, ne s'oxyde pas : elle est protégée tant que l'anode de magnésium n'est pas consommée.

> [!METHODE]
> Protection cathodique par anode sacrificielle : relier la structure à un métal plus réducteur (E° plus bas) ; c'est ce métal qui s'oxyde à la place de la structure, qui devient cathode. En milieu neutre aéré, l'oxydant réduit à la cathode est O₂ dissous (et non H⁺, négligeable à pH 7).

#### Compléments de cours — diagrammes E-pH et piles de corrosion

**Frontières du diagramme E-pH.** Frontière verticale de précipitation (pH₁ de Q4) ; frontières horizontales (couples redox sans H⁺/OH⁻) et inclinées (avec H⁺/OH⁻, pente $-0{,}059 z_{H^+}/n$ V/pH). Lecture : en dessous d'une frontière redox, c'est la forme réduite qui existe ; le domaine d'un solide surplombe les espèces dissoutes à haut pH.

**Pile de corrosion.** Anode = métal le plus réducteur (E° le plus faible) ; cathode = site de réduction de l'oxydant du milieu (O₂ dissous en milieu neutre aéré : $\mathrm{O_2 + 2H_2O + 4e^- \to 4OH^-}$ ; en milieu acide : $2\mathrm{H^+ + 2e^- \to H_2}$). Le circuit est fermé par l'électrolyte (sol, eau de mer) où migrent les ions. La fonte est ainsi protégée par l'anode sacrificielle de magnésium (Q7) ; en milieu marin, la forte conductivité de l'eau de mer accélère la corrosion (Q30).

## Physique — Bobine et courants de Foucault dans un tube (Q8–Q12)

Cette partie modélise le capteur à courants de Foucault : une bobine parcourue par un courant alternatif crée $\vec{B}(t) = \mu_0 n i_e(t)\vec{e_z}$, qui induit des courants dans un tube conducteur coaxial. **Rappel de cours** : loi de Faraday $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$ ; loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ ; puissance Joule volumique $p = j^2/\gamma$ ; loi de Lenz (les effets des courants induits s'opposent à leur cause).

### Q8
> [!INDICATION]
> Le courant $i_e(t)$ est alternatif : le champ $\vec{B}(t)$ qu'il crée est variable, donc le flux à travers une section du tube varie — que dit la loi de Faraday dans un conducteur ?

> [!INDICATION]
> Symétrie cylindrique autour de l'axe $z$ et invariance selon $z$ (effets de bord négligés) : quelle direction pour le champ électrique induit, donc pour les lignes de courant ?

#### Solution
Le courant $i_e(t) = I_{eff}\sqrt{2}\cos(\omega t)$ crée dans la bobine un champ magnétique variable $\vec{B}(t) = \mu_0 n\, i_e(t)\,\vec{e_z}$ ; le flux de $\vec{B}$ à travers toute section droite du tube varie au cours du temps. D'après la loi de Faraday, un champ électrique induit apparaît dans le tube conducteur, qui y développe des **courants induits (courants de Foucault)**.

Par symétrie de révolution et invariance selon $\theta$ et $z$, le champ électrique induit est orthoradial : **les lignes de courants induits sont colinéaires à $\vec{e_\theta}$** (boucles circulaires fermées autour de l'axe $z$).

### Q9
> [!INDICATION]
> Unité d'une densité de courant : A·m⁻². Écrire Maxwell-Faraday.

> [!INDICATION]
> Calculer la circulation de $\vec{E}$ sur un cercle de rayon $r$ centré sur l'axe (dans un plan ⊥ $z$) ; le flux coupé vaut $\Phi = B(t)\pi r^2$. En déduire $E(r,t)$, puis $\vec{j_e} = \gamma\vec{E}$.

#### Solution
Unité de $\vec{j_e}$ : $\mathrm{A\cdot m^{-2}}$.

Maxwell-Faraday :

$$\boxed{\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}}$$

Circulation sur le cercle de rayon $r$ (effets de bord négligés, $B$ uniforme) :

$$\oint\vec{E}\cdot\vec{dl} = 2\pi r\,E(r,t) = -\frac{d\Phi}{dt} = -\pi r^2\,\frac{dB}{dt}$$

$$\boxed{E(r,t) = -\frac{r}{2}\,\frac{dB}{dt}\quad\text{selon}\ \vec{e_\theta}}$$

Loi d'Ohm locale :

$$\boxed{\vec{j_e}(r,t) = -\gamma\,\frac{r}{2}\,\frac{dB}{dt}\,\vec{e_\theta}}$$

> [!METHODE]
> Champ induit par un solénoïde : par symétrie, $\vec{E} = E(r,t)\vec{e_\theta}$ ; la circulation sur un cercle de rayon $r$ donne $E(r,t) = -(r/2)\,dB/dt$ (champ nul sur l'axe, maximal au bord).

### Q10
> [!INDICATION]
> Puissance Joule volumique $p = j_e^2/\gamma$ ; le tube est mince ($r = R_t$) de volume $2\pi R_t e H_t$. Écrire $P_{c.f.}(t)$ en fonction de $dB/dt$.

> [!INDICATION]
> Moyenne de $\sin^2(\omega t)$ sur une période : 1/2. Identifier $C$ dans $P_{c.f.} = C\omega^2 I_{eff}^2$. La résistance apparente $R'$ est définie par $P = R'I_{eff}^2$ : comparer $R'$ et $R$.

#### Solution
$P_{c.f.}(t) = \int_V \gamma E^2\,dV$ avec $V = 2\pi R_t e H_t$ :

$$P_{c.f.}(t) = \gamma\left(\frac{R_t}{2}\frac{dB}{dt}\right)^{2} 2\pi R_t e H_t$$

$$\boxed{P_{c.f.}(t) = \frac{\pi}{2}\,\gamma\,R_t^3\,e\,H_t\left(\frac{dB}{dt}\right)^{2}}$$

Avec $B(t) = \mu_0 n I_{eff}\sqrt{2}\cos(\omega t)$ : $\left(\dfrac{dB}{dt}\right)^{2} = 2\mu_0^2n^2\omega^2I_{eff}^2\sin^2(\omega t)$, et $\langle\sin^2\rangle = 1/2$ :

$$\boxed{P_{c.f.} = C\,\omega^2 I_{eff}^2}$$

$$\boxed{C = \frac{\pi}{2}\,\mu_0^2\,n^2\,\gamma\,e\,H_t\,R_t^3}$$

La puissance dissipée dans une résistance $R'$ parcourue par $i_e$ vaut $R'I_{eff}^2$, d'où la résistance apparente :

$$\boxed{R' = R + C\omega^2 = R + \frac{\pi}{2}\mu_0^2n^2\gamma e H_t R_t^3\,\omega^2}$$

Le terme ajouté croît en $\omega^2$ : aux fréquences de travail $C\omega^2 \gg R$, donc **$R' \gg R$** — les pertes par courants de Foucault dominent les pertes Joule du fil.

### Q11
> [!INDICATION]
> Rappel : les lignes de courant de Foucault sont des cercles selon $\vec{e_\theta}$. Une fissure modifie les courants seulement si elle coupe ces lignes.

> [!INDICATION]
> Fissure orthoradiale (figure 6a, ⊥ à $z$) : parallèle ou perpendiculaire aux lignes de courant ? Fissure axiale (figure 6b, ∥ à $z$) : même question. En déduire l'effet sur la distribution puis sur $P_{c.f.}$ (section effective, longueur des lignes).

#### Solution
- **Fissure orthoradiale (figure 6a), parallèle au plan $(\vec{e_r},\vec{e_\theta})$** : parallèle aux lignes de courant (selon $\vec{e_\theta}$) → elle ne les coupe pas. Distribution **non modifiée**, $P_{c.f.}$ **inchangée** (défaut indétectable).
- **Fissure axiale (figure 6b), parallèle à $z$** : perpendiculaire aux lignes de courant → les boucles doivent la contourner. Distribution **modifiée**, section conductrice effective diminuée, $P_{c.f.}$ **diminue** (défaut détectable).

> [!PIEGE]
> Ne pas confondre orientation de la fissure et orientation des lignes de courant : c'est la fissure **perpendiculaire aux boucles** (axiale, selon $z$) qui perturbe, pas celle qui leur est parallèle (orthoradiale). C'est pourquoi les piqûres normales à la surface, micrométriques, sont quasi indétectables (Q33).

### Q12
> [!INDICATION]
> Énoncer la loi de Lenz. Quel champ magnétique créent les courants de Foucault par rapport au champ excitateur ?

> [!INDICATION]
> Le flux total à travers la bobine en est-il augmenté ou diminué ? Conclure sur $L'_H$ par rapport à $L_H$.

#### Solution
**Loi de Lenz** : les courants induits s'opposent par leurs effets à la cause qui leur donne naissance. Ici, le champ magnétique créé par les courants de Foucault s'oppose à la variation du champ excitateur $\vec{B}$.

Le flux total à travers la bobine est donc réduit : **l'inductance apparente diminue** :

$$\boxed{L'_H < L_H}$$

#### Compléments de cours — induction dans un conducteur cylindrique

**Champ électrique induit.** Pour un solénoïde infini parcouru par $i(t)$ ($\vec{B} = \mu_0 n i\,\vec{e_z}$ uniforme), le champ induit dans le conducteur est orthoradial : $E(r,t) = -(r/2)\,dB/dt$ (Q9), d'où $\vec{j} = \gamma\vec{E}$.

**Bilan de puissance.** Puissance Joule volumique $p = j^2/\gamma = \gamma E^2$ ; pour un tube mince ($R_t$, $e$, $H_t$) : $P_{c.f.}(t) = \frac{\pi}{2}\gamma R_t^3 e H_t (dB/dt)^2$, soit en moyenne $P_{c.f.} = C\omega^2 I_{eff}^2$ avec $C = \frac{\pi}{2}\mu_0^2 n^2\gamma e H_t R_t^3$ (Q10). Le tube se comporte comme une résistance supplémentaire $C\omega^2$ en parallèle... vue de la bobine, d'où $R' = R + C\omega^2 \gg R$.

**Effet d'un défaut et loi de Lenz.** Seul un défaut qui coupe les lignes de courant (fissure axiale) modifie la distribution et diminue $P_{c.f.}$ (Q11) ; la réaction des courants induits s'oppose au flux excitateur (Lenz), donc $L'_H < L_H$ (Q12).

## Physique — Diffusion du champ magnétique dans un conducteur semi-infini (Q13–Q16)

Cette partie établit l'équation de diffusion du champ magnétique dans un conducteur (ARQS) et en déduit l'épaisseur de peau. **Rappel de cours** : équations de Maxwell en ARQS (div $\vec{B}$ = 0, rot $\vec{E}$ = $-\partial\vec{B}/\partial t$, rot $\vec{H}$ = $\vec{j}$) + loi d'Ohm locale ; en régime sinusoïdal, notation complexe $e^{j\omega t}$ ; épaisseur de peau $\delta = \sqrt{2/(\gamma\mu\omega)}$.

### Q13
> [!INDICATION]
> Écrire les quatre équations locales de l'ARQS dans le conducteur : div $\vec{B}$ = 0, Maxwell-Faraday, Maxwell-Ampère sans courant de déplacement, loi d'Ohm locale.

> [!INDICATION]
> Appliquer le rotationnel à Maxwell-Ampère, utiliser $\vec{B} = \mu\vec{H}$ et la formule du double rotationnel (donnée en annexe) ; faire apparaître $D$. Donner l'unité de $D$ (homogénéité) et le nom de l'équation.

#### Solution
Les quatre équations locales (ARQS) :

$$\overrightarrow{\mathrm{div}}\,\vec{B} = 0$$

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\overrightarrow{\mathrm{rot}}\,\vec{H} = \vec{j}$$

$$\vec{j} = \gamma\vec{E}$$

En combinant : $\overrightarrow{\mathrm{rot}}(\overrightarrow{\mathrm{rot}}\,\vec{B}) = \mu\gamma\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu\gamma\,\partial\vec{B}/\partial t$, et avec $\mathrm{div}\,\vec{B} = 0$, le double rotationnel vaut $-\Delta\vec{B}$ :

$$\boxed{D\,\Delta\vec{B} - \frac{\partial\vec{B}}{\partial t} = 0}$$

$$\boxed{D = \frac{1}{\gamma\mu}}$$

Unité de $D$ : $\mathrm{m^2\cdot s^{-1}}$. C'est une **équation de diffusion** ; on la rencontre aussi en **conduction thermique** (équation de la chaleur) et en diffusion de particules.

### Q14
> [!INDICATION]
> Poser $\vec{B}(x,t) = \underline{B}(x)e^{j\omega t}\vec{e_y}$ ; l'équation de diffusion devient une équation différentielle du 2nd ordre en $x$ à coefficients constants.

> [!INDICATION]
> Définir l'épaisseur de peau $\delta$ par $1/\delta^2 = \gamma\mu\omega/2$ ; écrire la solution générale et ne garder que la solution décroissante. Condition aux limites en $x = 0^+$ : pas de courant superficiel → composante tangentielle de $\vec{H}$ continue.

> [!INDICATION]
> Critère du milieu semi-infini : l'épaisseur $e$ du matériau doit être grande devant $\delta$. Donner enfin $\vec{B}(x,t)$ et $\vec{H}(x,t)$.

#### Solution
Avec $\vec{B}(x,t) = \underline{B}(x)e^{j\omega t}\vec{e_y}$ (géométrie unidirectionnelle) :

$$D\frac{d^2\underline{B}}{dx^2} - j\omega\underline{B} = 0$$

$$\boxed{\frac{d^2\underline{B}}{dx^2} = j\gamma\mu\omega\,\underline{B}}$$

On pose $\dfrac{1}{\delta^2} = \dfrac{\gamma\mu\omega}{2}$, soit l'**épaisseur de peau** :

$$\boxed{\delta = \sqrt{\frac{2}{\gamma\mu\omega}}}$$

Solutions $\exp(\pm(1+j)x/\delta)$ ; seule la décroissante convient :

$$\underline{B}(x) = \underline{B_0}\,e^{-(1+j)x/\delta}$$

**Condition aux limites en $x = 0^+$** : pas de courant superficiel à l'interface, donc $H_y$ continue : $H_y(0^+) = H_0$, d'où $\underline{B_0} = \mu H_0$.

**Milieu semi-infini** : il faut $e \gg \delta$ (typiquement $e \gtrsim 5\delta$) pour que le champ soit annulé avant l'autre face.

D'où :

$$\boxed{\underline{B}(x) = \mu H_0\,e^{-x/\delta}\,e^{-jx/\delta}}$$

$$\vec{B}(x,t) = \mu H_0\,e^{-x/\delta}\cos\left(\omega t - \frac{x}{\delta}\right)\vec{e_y}$$

$$\boxed{\vec{H}(x,t) = H_0\,e^{-x/\delta}\cos\left(\omega t - \frac{x}{\delta}\right)\vec{e_y}}$$

Le champ pénètre seulement sur $\delta$ : c'est le **blindage électromagnétique** par épaisseur de peau.

> [!METHODE]
> Équation de diffusion + géométrie 1D : poser $\underline{B}(x)e^{j\omega t}$, résoudre $\underline{B}'' = j\omega\mu\gamma\,\underline{B}$, rejeter la solution divergente, fixer la constante par la continuité de la composante tangentielle de $\vec{H}$ (pas de courant superficiel).

### Q15
> [!INDICATION]
> Obtenir $\vec{j}$ par Maxwell-Ampère ($\vec{j} = \overrightarrow{\mathrm{rot}}\,\vec{H}$) à partir du $\vec{H}$ de Q14 ; c'est cohérent avec le $\vec{E}$ donné en énoncé via $\vec{j} = \gamma\vec{E}$.

> [!INDICATION]
> Puissance Joule moyenne volumique $\langle p\rangle = \frac{1}{2}\frac{|\underline{j}|^2}{\gamma}$ ; intégrer sur $x$ de 0 à $+\infty$ (milieu semi-infini) et multiplier par la surface $S$. Utiliser $\delta^2 = 2/(\gamma\mu\omega)$ pour simplifier.

#### Solution
$\vec{j} = \overrightarrow{\mathrm{rot}}\,\vec{H}$ donne, en complexe :

$$\underline{j_z}(x) = -\frac{d\underline{H_y}}{dx} = \frac{1+j}{\delta}H_0\,e^{-(1+j)x/\delta}$$

$$|\underline{j}(x)| = \frac{\sqrt{2}\,H_0}{\delta}\,e^{-x/\delta}$$

(amplitude du champ électrique : $|\underline{E}(x)| = |\underline{j}|/\gamma = \dfrac{\sqrt{2}H_0}{\gamma\delta}e^{-x/\delta} = \dfrac{\mu\omega\delta}{\sqrt{2}}H_0 e^{-x/\delta}$, conforme à l'expression de l'énoncé).

Puissance moyenne volumique : $\langle p\rangle = \dfrac{1}{2}\dfrac{|\underline{j}|^2}{\gamma} = \dfrac{H_0^2}{\gamma\delta^2}e^{-2x/\delta}$. Pour une surface $S$ :

$$P_J = S\int_0^{+\infty}\langle p\rangle\,dx = \frac{S H_0^2}{\gamma\delta^2}\cdot\frac{\delta}{2}$$

$$\boxed{P_J = \frac{H_0^2\,S}{2\gamma\delta}}$$

$$\boxed{P_J = H_0^2 S\sqrt{\frac{\mu\omega}{8\gamma}}}$$

### Q16
> [!INDICATION]
> Lois d'échelle : $\delta \propto 1/\sqrt{f}$ et $P_J/(H_0^2S) = 1/(2\gamma\delta) \propto \sqrt{f}$. Appliquer entre 100 kHz et 2 kHz pour le fer (δ) et pour l'aluminium ($P_J/H_0^2S$).

#### Solution
- $x = \delta_{Fe}(2\ \mathrm{kHz}) = \delta_{Fe}(100\ \mathrm{kHz})\times\sqrt{\dfrac{100}{2}} = 5\ \mu\mathrm{m}\times\sqrt{50}$ :

$$\boxed{x \approx 35\ \mu\mathrm{m} \approx 3{,}5\times10^{-5}\ \mathrm{m}}$$

- $y = \left(\dfrac{P_J}{H_0^2S}\right)_{Al}(2\ \mathrm{kHz}) = 5{,}1\times10^{-5}\times\sqrt{\dfrac{2}{100}}$ :

$$\boxed{y \approx 7{,}2\times10^{-6}\ \mathrm{W\cdot A^{-2}}}$$

Vérification : avec $\delta_{Al}(2\ \mathrm{kHz}) = 1{,}8$ mm, $\dfrac{1}{2\gamma\delta} \approx 7{,}3\times10^{-6}$ W·A⁻², cohérent.

> [!PIEGE]
> Ne pas oublier que $\delta$ varie en $1/\sqrt{f}$ (et non en $1/f$) : entre 100 kHz et 2 kHz, le rapport de fréquences est 50, le rapport de $\delta$ est $\sqrt{50} \approx 7$.

#### Compléments de cours — diffusion et épaisseur de peau

**Équation de diffusion.** En ARQS, tout champ (magnétique ici, thermique en conduction) satisfait $D\Delta\vec{u} - \partial\vec{u}/\partial t = 0$ avec $D = 1/(\gamma\mu)$ en électromagnétisme (m²·s⁻¹), $D = \lambda/(\rho c)$ en thermique. Conséquence : un champ sinusoïdal extérieur pénètre dans un conducteur en s'amortissant sur l'épaisseur de peau $\delta = \sqrt{2/(\gamma\mu\omega)}$ (Q14).

**Ordre de grandeur.** $\delta$ diminue quand $\gamma$, $\mu$ ou $f$ augmentent. Acier ($\mu = 10^4\mu_0$, $\gamma = 10^7$ S·m⁻¹) à 100 kHz : $\delta \approx 5\ \mu$m (les courants de Foucault restent superficiels : c'est pourquoi le CND pénètre mal l'acier, Q32). Cuivre ou aluminium ($\mu \approx \mu_0$) : $\delta \approx 0{,}2$ mm à 100 kHz.

**Puissance Joule associée.** $P_J = H_0^2S/(2\gamma\delta) = H_0^2S\sqrt{\mu\omega/(8\gamma)}$ (Q15) : les pertes croissent avec $\sqrt{f}$ et avec $\sqrt{\mu/\gamma}$.

## Physique — Détection synchrone : convertisseur courant-tension et déphaseur (Q17–Q19)

Cette partie étudie l'électronique de la détection synchrone : un convertisseur courant-tension à A.Li. et un déphaseur à A.Li. **Rappel de cours** : A.Li. en régime linéaire, $u_A = K_0\varepsilon/(1+j\omega/\omega_0)$ avec $\varepsilon = V_+ - V_-$ ; impédance d'entrée infinie (aucun courant dans les entrées) ; loi des nœuds ; transmittance d'un passe-bas du premier ordre $K/(1+j\omega/\omega_c)$ ; stabilité d'un système rebouclé (signe de la contre-réaction).

### Q17
> [!INDICATION]
> Loi des nœuds au nœud d'entrée de l'A.Li. (aucun courant ne pénètre dans l'A.Li.) : le courant $i(t)$ est évacué par $R_1$ ; avec $V_+ = 0$, $\varepsilon = -V_-$. Relier $u_A$, $i$, $R_1$, $\varepsilon$.

> [!INDICATION]
> Éliminer $\varepsilon$ grâce à $\dfrac{u_A}{\varepsilon} = \dfrac{K_0}{1+j\omega/\omega_0}$ pour obtenir $\dfrac{u_A}{i} = \dfrac{G_0}{1+j\omega/\omega_c}$ ; exprimer $G_0$ et $\omega_c$.

> [!INDICATION]
> Avec $K_0 = 10^6$ et $\omega_0 = 200$ rad·s⁻¹, calculer $\omega_c$ ; pour $f \leq 200$ kHz, comparer $\omega$ à $\omega_c$ et conclure.

#### Solution
Aucun courant ne pénètre dans l'A.Li. ; avec $V_+ = 0$ ($\varepsilon = -V_-$), la loi des nœuds donne :

$$\boxed{u_A(t) = -R_1\,i(t) - \varepsilon(t)}$$

Avec $\dfrac{u_A}{\varepsilon} = \dfrac{K_0}{1+j\omega/\omega_0}$, on élimine $\varepsilon$ :

$$u_A = -R_1 i - \frac{u_A}{K_0}\left(1+\frac{j\omega}{\omega_0}\right)$$

$$\frac{u_A}{i} = -\frac{R_1 K_0}{K_0 + 1 + j\omega/\omega_0}$$

$$\boxed{\frac{u_A(t)}{i(t)} = \frac{G_0}{1+j\omega/\omega_c}}$$

$$\boxed{G_0 = -\frac{R_1K_0}{K_0+1}}\qquad\boxed{\omega_c = (K_0+1)\omega_0}$$

Avec $K_0 = 10^6$, $\omega_0 = 200$ rad·s⁻¹ : $\omega_c \approx 2\times10^8$ rad·s⁻¹ ($f_c \approx 32$ MHz). Pour $f \leq 200$ kHz, $\omega/\omega_c \lesssim 6\times10^{-3} \ll 1$ :

$$\boxed{\frac{u_A}{i} \approx G_0 \approx -R_1\ \text{(transmittance réelle, indépendante de la fréquence)}}$$

> [!METHODE]
> Montage transimpédance à A.Li. : $u_A \approx -R_1 i$ dès que le gain statique $K_0$ est grand et la fréquence très inférieure à $K_0\omega_0/2\pi$ — le courant est « converti » en tension par $R_1$.

### Q18
> [!INDICATION]
> Si l'on inverse $V_+$ et $V_-$, la relation de l'A.Li. change de signe : $\dfrac{u_A}{\varepsilon} = -\dfrac{K_0}{1+j\omega/\omega_0}$. La loi des nœuds est inchangée. En déduire la nouvelle transmittance $\dfrac{u_A}{i}$.

> [!INDICATION]
> Avec $K_0 \gg 1$, passer en temporel ($p = d/dt$) pour obtenir l'équation différentielle liant $u_A$ et $i$. Quel est le signe du terme en $u_A$ dans l'équation homogène ? Quelle forme de régime transitoire ?

#### Solution
Entrées inversées : $\dfrac{u_A}{\varepsilon} = -\dfrac{K_0}{1+j\omega/\omega_0}$, et toujours $u_A = -R_1 i - \varepsilon$, d'où :

$$\frac{u_A}{i} = -\frac{R_1K_0}{K_0 - 1 - j\omega/\omega_0}$$

Avec $K_0 \gg 1$ : $\dfrac{u_A}{i} \approx -\dfrac{R_1}{1 - j\omega/(K_0\omega_0)}$, soit en temporel :

$$\left(1-\frac{p}{K_0\omega_0}\right)u_A = -R_1 i$$

$$\boxed{\frac{du_A}{dt} - K_0\omega_0\,u_A = R_1K_0\omega_0\,i(t)}$$

Régime transitoire : $u_{A,h}(t) = U_0\,e^{+K_0\omega_0 t}$ — **exponentielle divergente** ($\tau = 1/(K_0\omega_0) \approx 5$ ns). **Le système rebouclé sur la borne $+$ est instable** : la contre-réaction est devenue positive, toute perturbation fait diverger la sortie jusqu'à saturation.

> [!PIEGE]
> Le signe de la contre-réaction décide de la stabilité : rebouclage sur l'entrée $-$ → stable (passe-bas, pôle négatif) ; sur l'entrée $+$ → instable (pôle positif, exponentielle $e^{+t/\tau}$).

### Q19
> [!INDICATION]
> Module de $D = \dfrac{1-jR_aC\omega}{1+jR_aC\omega}$ : comparer les modules du numérateur et du dénominateur. Pourquoi « déphaseur » ?

> [!INDICATION]
> Phase de $D$ : $\varphi = -2\arctan(R_aC\omega)$. Quadrature ($\varphi = -\pi/2$) : résoudre $R_aC\omega = 1$ avec $f = 2$ kHz et $C = 2{,}2$ nF. Puis, à la quadrature, $D = -j$ : appliquer à $u_A(t) = -R_1I_0\cos(\omega t - \phi)$ en complexe.

#### Solution
Avec $x = R_aC\omega$ :

$$|D| = \frac{|1-jx|}{|1+jx|} = \frac{\sqrt{1+x^2}}{\sqrt{1+x^2}}$$

$$\boxed{|D| = 1}$$

Gain unité à toute fréquence : le circuit ne fait que déphaser, d'où le nom de **déphaseur** (passe-tout du premier ordre), de phase $\varphi = -2\arctan(R_aC\omega)$.

Quadrature ($\varphi = -\pi/2$) : $\arctan(R_aC\omega) = \pi/4$, soit $R_aC\omega = 1$ :

$$R_a = \frac{1}{C\omega} = \frac{1}{2{,}2\times10^{-9}\times2\pi\times2000}$$

$$\boxed{R_a \approx 3{,}6\times10^{4}\ \Omega \approx 36\ \mathrm{k}\Omega}$$

À la quadrature, $D = \dfrac{1-j}{1+j} = -j$. Pour $u_A(t) = -R_1I_0\cos(\omega t-\phi)$ ($\underline{u_A} = -R_1I_0 e^{j(\omega t-\phi)}$) :

$$\underline{u_D} = -j\times(-R_1I_0)e^{j(\omega t-\phi)} = R_1I_0\,e^{j(\omega t-\phi+\pi/2)}$$

$$\boxed{u_D(t) = R_1I_0\cos\left(\omega t - \phi + \frac{\pi}{2}\right) = -R_1I_0\sin(\omega t - \phi)}$$

#### Compléments de cours — A.Li. en régime linéaire et filtres actifs

**Convertisseur courant-tension (transimpédance).** A.Li. inverseur de gain $K_0/(1+j\omega/\omega_0)$, résistance de feedback $R_1$ : $u_A = -R_1 i - \varepsilon$ (loi des nœuds, aucun courant dans l'A.Li.) ; d'où $\dfrac{u_A}{i} = \dfrac{G_0}{1+j\omega/\omega_c}$ avec $G_0 = -R_1K_0/(K_0+1)$ et $\omega_c = (K_0+1)\omega_0$ (Q17). Si $K_0$ est grand et $f \ll K_0\omega_0/2\pi$, $u_A \approx -R_1 i$. En inversant les entrées, le rebouclage devient positif : pôle en $+K_0\omega_0$, transitoire en $e^{+K_0\omega_0 t}$, système instable (Q18).

**Déphaseur passe-tout.** $D = \dfrac{1-jR_aC\omega}{1+jR_aC\omega}$ : module 1, phase $-2\arctan(R_aC\omega)$ ; quadrature pour $R_aC\omega = 1$ (Q19). C'est ce qui permet de mesurer séparément $\mathrm{Re}(Z)$ et $\mathrm{Im}(Z)$ en détection synchrone (Q34).

## Physique — Validation sur deux bobines couplées (Q20–Q25)

Cette partie valide expérimentalement le principe de la sonde à deux fonctions séparées avec deux bobines couplées. **Rappel de cours** : transformateur à vide (bobine 2 ouverte) : $\underline{v_1} = (r+j\omega L)\underline{i_1} + j\omega M\underline{i_2}$, $\underline{v_2} = j\omega M\underline{i_1} + (r+j\omega L)\underline{i_2}$ ; fonction de transfert passe-haut du premier ordre ; diagramme de Bode (pente +20 dB/déc puis plateau) ; couplage de deux bobines d'axes faisant un angle $\theta$ : $M \propto \cos\theta$.

### Q20
> [!INDICATION]
> Dans la sonde réelle, quelle bobine crée le champ excitateur (et induit les courants de Foucault dans la pièce) ? Quelle bobine mesure le champ de réaction ?

#### Solution
- **Bobine de gauche** (alimentée par le GBF, tension $v_1(t)$) : **sonde excitatrice** — le courant alternatif qui la traverse crée le champ magnétique variable ; ce courant s'assimile au courant d'excitation qui induirait les courants de Foucault dans la pièce réelle.
- **Bobine de droite** : **sonde de détection (réceptrice)** — soumise au champ magnétique (ici le champ direct de la bobine de gauche ; dans la sonde réelle, le champ de réaction des courants de Foucault), elle est le siège d'une **tension induite $v_2(t)$** mesurée à l'oscilloscope.

### Q21
> [!INDICATION]
> Modéliser chaque bobine par $r$ et $L$ en série, coupler les deux par l'inductance mutuelle $M$ ; faire figurer le GBF (tension $v_1$) et l'oscilloscope (voie 2 aux bornes de la bobine 2, impédance d'entrée infinie).

#### Solution
Schéma équivalent :

```
   GBF v1(t) ── r ── L ──┐          ┌── L ── r ──┐
                          M         │              ├──●── v2(t)
   GBF ───────────────────┘          └──────────────┘  │
   (voie 1 : v1)                                    oscilloscope voie 2 (Ze infinie)
```

Le GBF alimente la bobine 1 (voie 1 de l'oscilloscope sur $v_1$) ; la tension $v_2$ est mesurée aux bornes de la bobine 2 (voie 2), d'impédance d'entrée supposée infinie.

### Q22
> [!INDICATION]
> Écrire les équations du transformateur. L'oscilloscope a une impédance d'entrée infinie : que vaut $\underline{i_2}$ ? En déduire $F(j\omega) = \underline{v_2}/\underline{v_1}$.

> [!INDICATION]
> Mettre sous la forme canonique $F_0\,\dfrac{j\omega/\omega_0}{1+j\omega/\omega_0}$ et identifier $F_0$ et $\omega_0$.

#### Solution
Équations du transformateur :

$$\underline{v_1} = (r + j\omega L)\underline{i_1} + j\omega M\underline{i_2}$$

$$\underline{v_2} = j\omega M\underline{i_1} + (r+j\omega L)\underline{i_2}$$

Bobine 2 ouverte ($\underline{i_2} = 0$) : $\underline{v_2} = j\omega M\underline{i_1}$ et $\underline{v_1} = (r+j\omega L)\underline{i_1}$, d'où :

$$F(j\omega) = \frac{j\omega M}{r+j\omega L}$$

$$\boxed{F(j\omega) = F_0\,\frac{j\omega/\omega_0}{1+j\omega/\omega_0}}$$

$$\boxed{F_0 = \frac{M}{L}}\qquad\boxed{\omega_0 = \frac{r}{L}}$$

### Q23
> [!INDICATION]
> Allure du diagramme de Bode du modèle : pente à basse fréquence, plateau à haute fréquence (valeur $20\log_{10}F_0$) ; comparer à la figure 12.

> [!INDICATION]
> Quelles hypothèses du modèle peuvent être mises en défaut expérimentalement (impédance de l'oscilloscope, capacités entre spires, effet de peau) ?

#### Solution
Le modèle est un **passe-haut du premier ordre** : $+20$ dB/décade en dessous de $f_0 = \omega_0/2\pi$, plateau à $20\log_{10}F_0 = 20\log_{10}(M/L)$ au-delà. C'est l'allure de la figure 12 : **le diagramme est compatible avec le modèle**.

Limites du modèle : $i_2 = 0$ suppose une impédance d'entrée infinie de l'oscilloscope ; $r$, $L$, $M$ supposés constants négligent les **capacités parasites entre spires** (couplage capacitif direct $v_1 \to v_2$ croissant avec $f$), l'**effet de peau** à haute fréquence, et tout couplage avec l'environnement. (Figure 12 : image non OCRisée ; allure déduite du texte et du modèle.)

### Q24
> [!INDICATION]
> Quand $\theta$ varie, quel paramètre du schéma (parmi $r$, $L$, $M$) est modifié ? Lequel de $F_0$ ou $\omega_0$ est affecté ?

> [!INDICATION]
> Lire le plateau du Bode à 25° (figure 13) ou utiliser la loi $F_0 \approx 0{,}1\cos\theta$ déduite de la figure 14.

#### Solution
C'est l'**inductance mutuelle $M$** qui varie avec $\theta$ ($M = M_0\cos\theta$) ; c'est donc **$F_0 = M/L$** qui est affecté (hauteur du plateau), pas $\omega_0 = r/L$.

Lecture (figures 13–14, images) :

$$F_0(25°) \approx 0{,}1\times\cos 25°$$

$$\boxed{F_0(25°) \approx 0{,}09}$$

### Q25
> [!INDICATION]
> Pourquoi $M$ (donc $F_0 = M/L$) devrait-il être proportionnel à $\cos\theta$ ? (Flux du champ dipolaire créé par la bobine 1 à travers la bobine 2.)

> [!INDICATION]
> Quelle allure doit avoir le graphe $F_0(\cos\theta)$ si le modèle est bon ? Commenter la linéarité par partie observée (figure 14).

#### Solution
Le flux créé par la bobine 1 à travers la bobine 2 est proportionnel à $\cos\theta$ (couplage dipolaire), donc $M = M_0\cos\theta$ et $F_0 = M/L$ : le graphe $F_0(\cos\theta)$ doit être une **droite passant par l'origine**, de pente $M_0/L$.

La courbe observée est bien linéaire par partie, avec $F_0 \approx 0{,}1\cos\theta$ (coefficient de couplage $k = M_0/L \approx 0{,}1$) : le modèle dipolaire est confirmé. Un éventuel décalage aux petits $\cos\theta$ traduirait un couplage résiduel direct (capacitif) ou un défaut d'alignement. (Figure 14 : image non OCRisée.)

#### Compléments de cours — couplage de deux bobines

**Transformateur à vide.** Bobine 2 ouverte : $F(j\omega) = \dfrac{j\omega M}{r+j\omega L} = F_0\dfrac{j\omega/\omega_0}{1+j\omega/\omega_0}$, passe-haut de plateau $F_0 = M/L$ et de pulsation de coupure $\omega_0 = r/L$ (Q22). Bode : +20 dB/déc puis plateau à $20\log_{10}(M/L)$ (Q23).

**Dépendance angulaire.** Pour deux bobines identiques d'axes faisant un angle $\theta$, $M(\theta) = M_0\cos\theta$ : $F_0 \propto \cos\theta$ (Q24–Q25). C'est la base du CND : l'inclinaison de la sonde fait chuter le couplage (Q35).

## Analyses des phénomènes physiques et chimiques (Q26–Q35)

Consigne de l'énoncé : réponse en **30 mots maximum**, avec les **mots-clés ou critères analytiques** soulignés (gras ici). Une réponse sans le critère physique attendu ne rapporte pas les points.

### Q26
> [!INDICATION]
> Quel phénomène détruit les objets en fer au fil des siècles ? Quelles propriétés des métaux nobles (or, argent) les rendent persistants ? (Potentiels standard.)

#### Solution
L'acier **se corrode** à l'air humide (rouille) et les vestiges disparaissent ; l'**or** et l'**argent** sont des métaux **nobles** (potentiels standards élevés), donc **inoxydables**.

### Q27
> [!INDICATION]
> Quel critère numérique (donnée du sujet) favorise l'aluminium et les composites pour alléger un véhicule ?

#### Solution
Critère : la **masse volumique** — $\rho_{Al} = 2700$ kg·m⁻³ $\ll \rho_{acier} \approx 7900$ kg·m⁻³. Alliages d'aluminium et composites **allègent** les véhicules (économie de carburant) avec de bonnes propriétés mécaniques.

### Q28
> [!INDICATION]
> Pourquoi le cuivre répartit-il bien la chaleur (donnée $\lambda$) ? Pourquoi une plaque à induction exige-t-elle un matériau ferromagnétique (donnée $\mu$) ?

#### Solution
Le cuivre a une excellente **conductivité thermique** ($\lambda_{Cu} = 401$ W·m⁻¹·K⁻¹) : cuisson **homogène**. À induction, il faut un matériau **ferromagnétique** ($\mu \gg \mu_0$) ; le cuivre, **amagnétique** ($\mu \approx \mu_0$), couple mal et n'est pas détecté.

### Q29
> [!INDICATION]
> Comparer les potentiels standard de Fe, Zn, Al : le fer est-il le plus réducteur ? Pourtant il corrode plus. Quel phénomène (couche d'oxyde) explique la différence ? (Passivation.)

#### Solution
Malgré $E°(\mathrm{Fe^{2+}/Fe}) > E°(\mathrm{Zn^{2+}/Zn})$ et $E°(\mathrm{Al^{3+}/Al})$, Zn et Al se couvrent d'une couche d'**oxyde protectrice et adhérente** (**passivation**) ; la **rouille** du fer est **poreuse et non adhérente**, la corrosion continue.

### Q30
> [!INDICATION]
> Pourquoi l'eau de mer accélère-t-elle la corrosion (rôle des ions, électrolyte) ? Dans un sol très résistif, quelle grandeur de la pile faut-il maximiser ? Comparer $E°(Mg^{2+}/Mg)$ et $E°(Zn^{2+}/Zn)$.

#### Solution
L'**eau de mer**, riche en ions Cl⁻, est un excellent **électrolyte** : elle ferme les cellules de corrosion et accroît les courants. Sol très **résistif** : il faut une grande f.é.m. ; $E°(\mathrm{Mg^{2+}/Mg}) = -2{,}36$ V $\ll E°(\mathrm{Zn^{2+}/Zn}) = -0{,}76$ V, le magnésium débite davantage.

### Q31
> [!INDICATION]
> Le courant de corrosion $I_{cor}$ est le même, mais sur quelle surface est-il concentré dans une piqûre ? Relier à $v_{cor} = K j$.

#### Solution
Le même courant $I_{cor}$ est concentré sur la surface minuscule de la piqûre : la **densité de courant locale $j$** y est énorme, donc la vitesse de dissolution $v_{cor} = K j$ est très grande : **perforation rapide**.

### Q32
> [!INDICATION]
> Rôle de la perméabilité $\mu$ de l'acier ($10^4\mu_0$) sur l'épaisseur de peau $\delta = \sqrt{2/(\gamma\mu\omega)}$ (tableau 2) ? Comparer avec Cu et Al ($\mu \approx \mu_0$).

#### Solution
L'acier est **ferromagnétique** ($\mu = 10^4\mu_0$) : l'**épaisseur de peau** $\delta = \sqrt{2/(\gamma\mu\omega)}$ y est très faible ($\approx 5\ \mu$m à 100 kHz) ; les courants de Foucault restent **superficiels**. Cu et Al ($\mu \approx \mu_0$) : $\delta$ beaucoup plus grand.

### Q33
> [!INDICATION]
> Quelle est la direction des lignes de courants de Foucault près de la surface ? Une piqûre normale à la surface, micrométrique, coupe quelle fraction des lignes de courant ?

#### Solution
Les courants de Foucault bouclent **parallèlement à la surface** (lignes selon $\vec{e_\theta}$) ; une piqûre **micrométrique normale à la surface** ne coupe qu'une fraction négligeable des lignes de courant : la perturbation de l'impédance est **indétectable**.

### Q34
> [!INDICATION]
> Que traduisent $\mathrm{Re}(Z) = R$ et $\mathrm{Im}(Z)$ (loi de Lenz) ? Pourquoi $|Z| = \sqrt{R^2+X^2}$ peut-il masquer un défaut (compensation entre $R$ et $X$) ?

#### Solution
$\mathrm{Re}(Z) = R$ traduit l'**énergie dissipée** par les courants de Foucault ; $\mathrm{Im}(Z)$ traduit la modification du **flux** (inductance, loi de Lenz). $|Z| = \sqrt{R^2+X^2}$ peut rester quasi constant si $R$ et $X$ varient en sens opposés : séparer Re et Im apporte **plus d'information** et une meilleure **sensibilité**.

### Q35
> [!INDICATION]
> L'inclinaison de la sonde change l'angle entre les axes des bobines : rappeler la loi $M \propto \cos\theta$ (Q25). Conséquence sur les courants induits et le signal $v_2$ ?

#### Solution
L'inclinaison réduit le **couplage** sonde-pièce : le flux émis et reçu varie comme $\cos\theta$ ($M \propto \cos\theta$) ; les courants induits diminuent, donc le **champ de réaction** et le signal $v_2$ diminuent : **sensibilité dégradée**.

## Bilan

**Méthodes à retenir**

- **Cristallographie** : compter les atomes d'une maille (CC : $N=2$, contact selon $\sqrt{3}a = 4R$) ; masse volumique $\rho = NM/(N_A a^3)$ (Q1–Q2).
- **Corrosion uniforme** : loi de Faraday ($n_X = It/(zF)$) + masse volumique → $v_{cor} = K j$ avec $K = M_X/(zF\rho_X)$, conversion mm·an⁻¹/(A·m⁻²) (Q3).
- **Diagramme E-pH** : frontière de précipitation via $K_s$ (pH₁ ≈ 9,65 pour Mg(OH)₂ à 10⁻² mol·L⁻¹) ; domaines immunité/corrosion/passivation ; pile de corrosion (anode = E° le plus bas), réduction de O₂ dissous à pH neutre (Q4–Q7).
- **Induction et courants de Foucault** : Maxwell-Faraday + circulation sur un cercle → $E = -(r/2)dB/dt$ selon $\vec{e_\theta}$ ; $P = \int j^2/\gamma\,dV$ ; résistance apparente $R' = R + C\omega^2$ ; seul un défaut coupant les lignes de courant (fissure axiale) est détecté ; Lenz → $L'_H < L_H$ (Q8–Q12).
- **Diffusion et épaisseur de peau** : ARQS → $D\Delta\vec{B} - \partial\vec{B}/\partial t = 0$, $D = 1/(\gamma\mu)$ ; $\delta = \sqrt{2/(\gamma\mu\omega)}$ ; $\vec{H} = H_0 e^{-x/\delta}\cos(\omega t - x/\delta)\vec{e_y}$ ; $P_J = H_0^2S/(2\gamma\delta)$ ; lois d'échelle $\delta \propto 1/\sqrt{f}$, $P_J \propto \sqrt{f}$ (Q13–Q16).
- **Électronique** : A.Li. en transimpédance ($u_A/i \approx -R_1$ si $K_0$ grand et $f \ll K_0\omega_0/2\pi$) ; stabilité = signe de la contre-réaction (entrée + → instable) ; déphaseur passe-tout $|D|=1$, quadrature pour $R_aC\omega = 1$ (Q17–Q19).
- **Couplage de bobines** : transformateur à vide → passe-haut, $F_0 = M/L$, $\omega_0 = r/L$ ; $M \propto \cos\theta$ (Q20–Q25).
- **Questions courtes (Q26–Q35)** : un critère analytique chiffré par réponse — noblesse (E°), masse volumique, conductivités $\lambda$ et $\gamma$, perméabilité $\mu$ (ferromagnétisme, épaisseur de peau), passivation, électrolyte, concentration du courant (piqûre), orientation des lignes de courant, séparation Re/Im de Z.

**Pré-requis à revoir** : mailles cristallines et masse volumique ; loi de Faraday et produits de solubilité ; diagrammes E-pH et piles ; Maxwell en ARQS et loi d'Ohm locale ; équation de diffusion et épaisseur de peau ; A.Li. en régime linéaire (montages inverseur/transimpédance, stabilité) ; transformateur et inductance mutuelle ; diagrammes de Bode.

**Questions classiques transposables à d'autres sujets** : Q3 (Faraday + unités), Q4 (pKs), Q9–Q10 (circulation de E, puissance Joule), Q14 (épaisseur de peau), Q16 (lois d'échelle), Q17–Q18 (transmittance et stabilité d'un A.Li.), Q19 (passe-tout), Q22 (transformateur à vide), Q25 (M ∝ cos θ).

**Limites** : les questions appuyées sur des figures extraites en images non OCR (figures 1–14 : diagramme E-pH figure 3, Bode figures 12–13, courbe F0(cos θ) figure 14, schémas électriques) ont été traitées par la méthode et les valeurs déductibles du texte ; la formule du champ $\vec{E}$ de Q15, partiellement illisible dans l'extraction, a été retraduite par le calcul et recoupée avec le tableau 2. Voir la revue pour le détail.
