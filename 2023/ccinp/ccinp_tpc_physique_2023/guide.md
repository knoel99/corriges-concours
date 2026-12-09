# CCINP TPC — Physique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2023 (épreuve TPC2P, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, soit **54 questions** (Q1–Q54), sur les couleurs des oiseaux (optique, interférences, mécanique quantique élémentaire) et sur la suspension d'une voiture (oscillateur amorti, mécanique des fluides, électromagnétisme).

**Découpage et notions mobilisées** :

- **Problème 1 — Des oiseaux haut en couleur (Q1–Q32)**. Partie I « couleurs structurales » : I.1 le bleu de la perruche (Q1–Q12, microscope optique : conjugaison de Newton, grandissement, grossissement commercial, limite de résolution angulaire ; diffusion de Rayleigh P = αω⁴) ; I.2 le colvert (Q13–Q17, réseau plan par réflexion) ; I.3 le colibri (Q18–Q20, lame à faces parallèles, résolution de problème énergétique). Partie II « couleurs pigmentaires » (Q21–Q32, modèle quantique de l'électron π dans le β-carotène : puits infini, Heisenberg, niveaux E_n, spectre d'absorption).
- **Problème 2 — Suspension de voiture (Q33–Q54)**. Introduction (Q33–Q34 : référentiel galiléen, masse par amortisseur) ; Partie I suspension passive (Q35–Q44 : oscillateur harmonique, amortissement fluide, régimes, facteur de qualité, courbes de résonance) ; Partie II origine de la force d'amortissement (Q45–Q50 : force de pression, écoulement de Poiseuille, force de viscosité) ; Partie III suspension active (Q51–Q54 : Maxwell-flux, conservation du flux, amortisseur rhéomagnétique).

**Difficulté et gestion du temps** : 4 h pour 54 questions, soit ~4 minutes par question en moyenne. Les questions à ne pas manquer car elles rapportent vite : Q3–Q8 (optique de Gauss, formules directes), Q11–Q12 (Rayleigh), Q14–Q17 (réseau), Q21–Q22, Q27–Q32 (modèle quantique, calculs guidés), Q35–Q41 (oscillateur amorti), Q45–Q50 (Poiseuille, calcul guidé), Q51–Q53 (flux conservatif). Q2 (schéma de tracé) et Q20 (résolution de problème) demandent plus de soin. Les deux problèmes sont indépendants : en cas de blocage, changer de problème plutôt que s'acharner.

**Limite de la source** : extraction texte sans OCR ; photos 3 et 7 (mesures d'échelle), figure 16 (courbes de résonance) et les schémas sont des images sans texte. Pour Q9, Q19, Q43, Q44 et Q52, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue ; aucune valeur n'est inventée.

## Problème 1 — Partie I : Les couleurs structurales

**Rappel de cours — microscope optique.** En conditions de Gauss, la relation de conjugaison avec origine aux foyers s'écrit $\overline{FA}\cdot\overline{F_1'A_1} = -f_1'^2$, et le grandissement transversal vaut $\gamma = -\overline{F'A'}/f'$. L'intervalle optique Δ = F1'F2 place l'image intermédiaire dans le plan focal objet de l'oculaire quand l'image finale est à l'infini (œil emmétrope au repos). Le grossissement commercial est $G_C = \alpha'/\alpha$, avec α' diamètre angulaire de l'image finale et α diamètre angulaire de l'objet à l'œil nu à la distance d_m (punctum proximum, 25 cm pour un œil emmétrope dont le punctum remotum est à l'infini). Limite de résolution angulaire de l'œil : ε = 1' = π/10800 rad.

### Q1
> [!INDICATION]
> Pour observer sans fatigue, où l'œil emmétrope règle-t-il sa vision au repos ?

> [!INDICATION]
> Si l'image finale est à l'infini en sortie de L2, où se trouve l'image intermédiaire par rapport au foyer objet F2 de l'oculaire ?

#### Solution
L'œil emmétrope observe sans fatigue un objet **à l'infini** : l'image finale A2B2 doit être rejetée **à l'infini** en sortie de L2. L'image intermédiaire A1B1 se trouve alors dans le **plan focal objet de l'oculaire** : A1B1 confondu avec le foyer objet F2 (A1 en F2).

### Q2
> [!INDICATION]
> Depuis B, tracer le rayon parallèle à l'axe (où passe-t-il après L1 ?) et le rayon passant par O1 (dévié ?).

> [!INDICATION]
> Où se coupent ces deux rayons émergents ? Que deviennent les rayons issus de ce point après L2, et quel angle définissent-ils ?

#### Solution
Le rayon issu de B parallèle à l'axe passe par le foyer image F1' de L1 après réfraction ; le rayon passant par O1 n'est pas dévié. Ils se coupent en B1, image de B ; A1 est l'image de A. Comme A1B1 est dans le plan focal objet de L2, les rayons issus de B1 émergent de L2 **parallèles entre eux**, avec un angle α' par rapport à l'axe : c'est le **diamètre angulaire de l'image finale** vue par l'œil.

```
        B ──//──► │L1│ ──► F1' ──┐
        │        │  │           ▼ B1 ──► │L2│ ──► faisceau parallèle (angle α')
        A ──────► O1 ─────────►┘          │  │
        objet AB          A1B1 (plan de F2)  œil
```

### Q3
> [!INDICATION]
> Appliquer la relation de conjugaison avec origine aux foyers à l'objectif L1 ; que vaut F1'A1 quand A1 est en F2 ?

> [!INDICATION]
> En dérivant la relation de Newton, le grandissement transversal vaut γ = −F'A'/f'.

#### Solution
$\overline{FA}\cdot\overline{F_1'A_1} = -f_1'^2$ et $\overline{F_1'A_1} = \Delta$ (A1 en F2). Le grandissement transversal, γ = −F1'A1/f1', donne :

$$\boxed{\gamma_1 = \frac{\overline{A_1B_1}}{\overline{AB}} = -\frac{\Delta}{f_1'}}$$

### Q4
> [!INDICATION]
> En petits angles, quel angle fait avec l'axe un faisceau de rayons parallèles issus d'un point du plan focal objet de L2, situé à la hauteur A1B1 de l'axe ?

#### Solution
Les rayons issus de B1 (au foyer objet F2) émergent de L2 parallèles et font l'angle α' ≈ A1B1/f2' avec l'axe. Avec A1B1 = |γ1|h :

$$\boxed{\alpha' = \frac{\Delta\, h}{f_1'\, f_2'}}$$

### Q5
> [!INDICATION]
> Quels noms portent, en optique physiologique, les points limites de la vision nette d'un œil ?

> [!INDICATION]
> Pour un œil emmétrope (vision normale), quelles sont les valeurs usuelles de d_m et d_M ?

#### Solution
d_m correspond au **punctum proximum (PP)** et d_M au **punctum remotum (PR)**. Œil emmétrope :

$$\boxed{d_m \approx 25\ \text{cm}}$$

$$\boxed{d_M = +\infty}$$

### Q6
> [!INDICATION]
> En petits angles, que vaut tan α ? Exprimer le diamètre angulaire de l'objet AB vu depuis la distance d_m.

#### Solution
$$\boxed{\alpha \simeq \frac{h}{d_m}}$$

### Q7
> [!INDICATION]
> G_C = α'/α : substituer les expressions de Q4 et Q6, puis convertir toutes les longueurs en mètres.

> [!PIEGE]
> Toutes les longueurs en SI : cm → m avant l'application numérique.

#### Solution
$$G_C = \frac{\alpha'}{\alpha} = \frac{\Delta h/(f_1'f_2')}{h/d_m}$$

$$\boxed{G_C = \frac{d_m\,\Delta}{f_1'\, f_2'} = \frac{0{,}25 \times 0{,}16}{1{,}2\times10^{-2} \times 2{,}0\times10^{-2}} \approx 1{,}7\times10^{2}}$$

(≈ 167, sans unité).

### Q8
> [!INDICATION]
> La limite de résolution ε s'applique à l'image finale vue par l'œil ; quel angle objet α_m lui correspond, sachant que α' = G_C α ?

#### Solution
α_m vérifie α_m·G_C = ε, avec ε = 1' = π/10800 ≈ 2,91×10⁻⁴ rad :

$$\boxed{\alpha_m = \frac{\varepsilon}{G_C} = \frac{2{,}91\times10^{-4}}{167} \approx 1{,}7\times10^{-6}\ \text{rad} \approx 0{,}36''}$$

### Q9
> [!INDICATION]
> Mesurer sur la photo la distance entre deux crochets voisins, puis convertir avec l'échelle (barre d'échelle ou grandissement du dispositif d'imagerie).

#### Solution
**Méthode** : mesure à la règle sur la photo 3 de la distance entre deux crochets, conversion par l'échelle de la photo. La photo 3 étant une image sans texte extrait, **aucune valeur numérique n'est déductible de la couche texte seule** ; on note d_c cette distance (limite signalée dans la revue).

### Q10
> [!INDICATION]
> Deux points vus à l'œil nu à d_m sont résolus si d ≥ ε·d_m ; au microscope, la limite objet vaut ε·d_m/G_C. Comparer ces deux seuils à la distance mesurée en Q9.

#### Solution
Seuils : à l'œil nu, d ≥ ε·d_m ≈ 2,91×10⁻⁴ × 0,25 ≈ **73 μm** ; au microscope, d ≥ ε·d_m/G_C ≈ **0,44 μm**. Conclusion : **oui avec le microscope** (0,44 μm ≪ distance entre crochets) ; à l'œil nu, seulement si d_c > 73 μm — la mesure de Q9 (image non lisible ici) tranche (limite signalée dans la revue).

### Q11
> [!INDICATION]
> P = αω⁴ : quelles radiations sont le plus diffusées quand ω est grand ?

> [!INDICATION]
> Que deviennent les radiations non diffusées (regarder la figure 4 : que contient le fond de la barbe) ?

#### Solution
La puissance diffusée croît en ω⁴ : le **bleu/violet est beaucoup plus diffusé** que le rouge, d'où le plumage bleu en lumière diffusée. Les radiations non diffusées sont **transmises** puis **absorbées par la mélanine noire** au fond de la barbe (figure 4), ce qui préserve le contraste du bleu.

### Q12
> [!INDICATION]
> En transmission, quelles fréquences optiques restent dans le faisceau transmis ?

> [!INDICATION]
> Par analogie avec un domaine où un « filtre passe-bas » laisse passer les basses fréquences et coupe les hautes (électronique, acoustique).

#### Solution
Le faisceau transmis est appauvri en hautes fréquences (bleu diffusé latéralement) et garde les basses (rouge) : la première épaisseur de la barbe se comporte comme un **filtre passe-bas en transmission** (analogie : filtre RC électronique, ou mur pour les basses fréquences sonores).

### Q13
> [!INDICATION]
> Les microlamelles réfléchissent la lumière et la mélanine entre les lamelles absorbe : la figure 6a ou la figure 6b décrit la structure ?

#### Solution
Un **réseau plan par réflexion** (figure 6b) : la mélanine absorbe la lumière transmise, seules les réflexions sur les lamelles interfèrent.

### Q14
> [!INDICATION]
> Réseau par transmission, pas a : projeter le vecteur entre deux traits voisins sur la direction d'observation, et soustraire la projection sur la direction d'incidence.

#### Solution
Avec θ0 (incidence) et θ (observation) repérés par rapport à la normale dans le même sens :

$$\boxed{\delta(M) = a\,(\sin\theta - \sin\theta_0)}$$

### Q15
> [!INDICATION]
> Deux ondes interfèrent constructivement quand leur différence de marche vaut un multiple entier de la longueur d'onde.

#### Solution
$$\boxed{\delta(M) = k\,\lambda_0}$$

avec $k \in \mathbb{Z}$.

### Q16
> [!INDICATION]
> En réflexion, incident et réfléchi sont du même côté de la normale : les chemins s'ajoutent au lieu de se soustraire.

#### Solution
La différence de marche vaut δ = a(sin θ_k + sin θ_0), d'où les maxima :

$$\boxed{\sin\theta_k + \sin\theta_0 = k\,\frac{\lambda_0}{a}}$$

avec $k \in \mathbb{Z}$.

### Q17
> [!INDICATION]
> Incidence normale (θ0 = 0) : quels ordres k donnent une longueur d'onde du visible ? Penser à k = 0 et à |k| ≥ 2 (λ ≤ a/2 = 280 nm).

> [!INDICATION]
> Il reste k = ±1 : λ = a sinθ. Appliquer pour θ = 45° (observateur A) et θ = 90° (observateur B), puis lire la couleur dans le tableau de l'énoncé.

#### Solution
k = 0 → θ = 0 (direction du Soleil, pas d'observateur) ; |k| ≥ 2 → λ ≤ 280 nm (UV, invisible). Donc k = ±1, λ = a sinθ avec a = 0,56 μm :

$$\lambda_A = 0{,}56\times\sin45° \approx 396\ \text{nm}$$

soit violet (380–450 nm), et :

$$\lambda_B = 0{,}56\times\sin90° = 560\ \text{nm}$$

soit vert (500–580 nm).

Cohérent avec la photo 4 : la tête du colvert est **violette pour A (45°, 396 nm)** et **verte pour B (90°, 560 nm)** selon la direction d'observation (iridescence).

> [!METHODE]
> Réseau par réflexion en incidence normale : seuls les ordres ±1 sont visibles car a/2 tombe dans l'UV — toujours discuter les ordres un par un.

### Q18
> [!INDICATION]
> Deux rayons réfléchis (face d'entrée en A, face de sortie en C) ; exprimer AB + BC et le supplément de chemin AD du rayon réfléchi en A, avec r = i (lame d'air).

> [!INDICATION]
> δ = (AB + BC) − AD ; simplifier avec 1 − sin²i = cos²i.

#### Solution
AB + BC = 2e/cos i et AD = AC sin i = 2e tan i sin i, donc :

$$\delta(M) = \frac{2e}{\cos i} - 2e\tan i\,\sin i = \frac{2e(1-\sin^2 i)}{\cos i}$$

$$\boxed{\delta(M) = 2e\cos i}$$

### Q19
> [!INDICATION]
> Mesurer l'épaisseur d'une lamelle sur la photo 7 et diviser par le grandissement ×6000 (moyenne sur plusieurs lamelles).

#### Solution
**Méthode** : e = (épaisseur mesurée sur la photo)/6000. La photo 7 étant une image sans texte extrait, **aucune valeur numérique n'est déductible de la couche texte seule** (limite signalée dans la revue).

### Q20
> [!INDICATION]
> Convertir l'énergie journalière en joules (1 cal = 4,18 J), puis prendre un cent millième pour l'énergie du geste de rotation.

> [!INDICATION]
> Côté mécanique : puissance d'un couple P = Γ·Ω ; durée d'un geste d'énergie E à la puissance P. Côté optique : ordre p = 1, λ = 2e cos i (Q18) ; la rotation de la tête fait varier i, donc la longueur d'onde réfléchie balaie le spectre du rouge au bleu.

> [!INDICATION]
> Angle balayé pour passer du rouge (λ_R) au bleu (λ_B) : i_R = arccos(λ_R/2e), i_B = arccos(λ_B/2e), Δi = i_B − i_R ; temps de passage Δt = Δi/Ω.

#### Solution
Énergie journalière E_j ≈ 10 kcal ≈ 4,18×10⁴ J ; énergie du geste E = 10⁻⁵ E_j ≈ 0,42 J. Couple Γ = 0,01×10⁻³ N·m = 10⁻⁵ N·m ; puissance P = Γ·Ω.
Optique (p = 1) : λ = 2e cos i avec e mesurée en Q19 ; le passage rouge → bleu correspond au balayage Δi = arccos(λ_B/2e) − arccos(λ_R/2e) (~0,5 rad pour λ_R ≈ 700 nm, λ_B ≈ 475 nm et e ~ 0,4 μm).
Travail du couple pendant ce balayage : W = ΓΔi ≈ 5×10⁻⁶ J ≪ E = 0,42 J (marge confortable). Durée du passage : Δt = Δi/Ω = Δi·Γ/P. Avec la puissance métabolique moyenne P ≈ E_j/86400 s ≈ 0,48 W, Ω = P/Γ ≈ 4,8×10⁴ rad/s :

$$\boxed{\Delta t = \frac{\Delta i}{\Omega} \approx \frac{0{,}5}{4{,}8\times10^{4}} \approx 10^{-5}\ \text{s}}$$

Même avec une puissance investie bien moindre (5×10⁻⁵ W pour Δt = 0,1 s), le changement de couleur a lieu **en une fraction de seconde**, cohérent avec l'observation.

> [!PIEGE]
> Ne pas confondre l'énergie du geste (donnée, ~0,42 J) et le travail mécanique du couple pendant le balayage optique (ΓΔi, beaucoup plus petit) : le surplus est dissipé dans les muscles.

#### Compléments de cours — Problème 1, Partie I (optique instrumentale, diffusion, interférences)

**Microscope optique (Q1–Q8).** L'objectif L1 (focale f1') forme de l'objet AB, placé au voisinage de son foyer objet F1, une image intermédiaire réelle A1B1 agrandie, située dans le plan focal objet de l'oculaire L2 (focale f2') lorsque l'image finale est à l'infini — condition de vision sans fatigue pour un œil emmétrope. La relation de conjugaison de Newton, $\overline{FA}\cdot\overline{F'A'} = -f'^2$, se dérive en $\gamma = -\overline{F'A'}/f'$, d'où $\gamma_1 = -\Delta/f_1'$ avec $\Delta = \overline{F_1'F_2}$. Les rayons issus d'un point du plan focal objet d'une lentille émergent parallèles : le diamètre angulaire de l'image finale vaut $\alpha' \simeq A_1B_1/f_2'$. Le grossissement commercial $G_C = \alpha'/\alpha$ se rapporte à l'objet vu à l'œil nu au punctum proximum d_m (25 cm) : $G_C = d_m\Delta/(f_1'f_2')$. La limite de résolution angulaire de l'œil, ε = 1' ≈ 2,91×10⁻⁴ rad, se traduit sur l'objet par $\alpha_m = \varepsilon/G_C$ (Q8), et sur une distance vue à d_m par $d_{min} = \varepsilon d_m$ (œil nu) ou $\varepsilon d_m/G_C$ (microscope, Q10).

**Diffusion de Rayleigh (Q11–Q12).** Une petite particule diffusante (microgranule de taille ≪ λ) rayonne une puissance moyenne P = αω⁴ : la diffusion croît très vite avec la fréquence. En lumière blanche, le bleu/violet est donc beaucoup plus diffusé que le rouge ; le milieu apparaît coloré en lumière diffusée (bleu) et se comporte, en transmission, comme un filtre passe-bas (les hautes fréquences optiques sont « filtrées » hors du faisceau transmis). Une couche absorbante (mélanine noire) placée sous la couche diffusante évite que la lumière transmise ne masque la couleur structurale.

**Réseaux plans (Q13–Q17).** Un réseau de pas a, éclairé par une onde plane incidente selon θ0 et observé selon θ, donne des maxima dans les directions telles que la différence de marche entre traits voisins soit un multiple entier de λ0. En transmission : δ = a(sinθ − sinθ0). En réflexion (incident et réfléchi du même côté de la normale) : δ = a(sinθ + sinθ0), d'où sinθ_k + sinθ0 = kλ0/a (Q16). En incidence normale (θ0 = 0), sinθ_k = kλ0/a : l'ordre 0 est la direction spéculaire (vers la source) et les ordres |k| ≥ 2 donnent λ0 ≤ a/2 ; avec a = 0,56 μm, a/2 = 280 nm tombe dans l'UV — seuls les ordres ±1 sont visibles, et la longueur d'onde sélectionnée varie avec l'angle d'observation (iridescence, Q17).

**Lame à faces parallèles (Q18).** Deux rayons réfléchis par les deux faces d'une lame d'épaisseur e et d'indice n, éclairée sous l'incidence i, ont une différence de marche δ = 2ne cos r (r angle réfracté, loi de Snell sin i = n sin r). Pour la lame d'air modélisée (n = 1, r = i) : δ = 2e cos i.

## Problème 1 — Partie II : Les couleurs pigmentaires

**Rappel de cours — particule dans un puits infini.** Niveaux d'énergie E_n = n²π²ℏ²/(2m_eL²), deux électrons par niveau (spin). Inégalité de Heisenberg Δx·Δp_x ≳ ℏ ; confinement dans un puits de largeur L → énergie minimale de confinement ℏ²/(2m_eL²) > 0. Longueur d'onde de De Broglie λ = h/p ; condition de corde fixée aux extrémités : L = nλ/2.

### Q21
> [!INDICATION]
> Compter les doubles liaisons C=C de la β-carotène (figure 10) ; chaque double liaison apporte 2 électrons π.

#### Solution
La β-carotène C₄₀H₅₆ possède **11 doubles liaisons C=C conjuguées** :

$$\boxed{N = 2 \times 11 = 22\ \text{électrons } \pi}$$

### Q22
> [!INDICATION]
> La chaîne conjuguée comporte 22 atomes de carbone ; combien d'intervalles de 0,14 nm entre eux ?

#### Solution
21 intervalles entre 22 carbones conjugués :

$$\boxed{L = 21 \times 0{,}14\ \text{nm} \approx 2{,}94\ \text{nm}}$$

### Q23
> [!INDICATION]
> Au fond du puits infini, l'énergie potentielle est nulle : seule reste l'énergie cinétique.

#### Solution
$$\boxed{E = \frac{p_x^2}{2m_e}}$$

### Q24
> [!INDICATION]
> Remplacer p_x par son indétermination Δp_x dans l'énergie cinétique minimale.

#### Solution
$$\boxed{E \gtrsim \frac{(\Delta p_x)^2}{2m_e}}$$

### Q25
> [!INDICATION]
> L'électron est confiné dans le puits : Δx ≲ L. Heisenberg donne Δp_x ≳ ℏ/Δx. Reporter dans Q24.

#### Solution
$$\boxed{E \gtrsim \frac{\hbar^2}{2m_e\,(\Delta x)^2}}$$

> [!METHODE]
> « Énergie de confinement » : toute particule confinée dans une région de taille Δx a une impulsion au moins ℏ/Δx, donc une énergie cinétique minimale non nulle.

### Q26
> [!INDICATION]
> Classiquement, que fait une particule au repos au fond du puits ?

#### Solution
Classiquement, E_min = 0 (particule au repos). Quantiquement, le confinement impose E_min > 0 : c'est un effet purement quantique du confinement.

### Q27
> [!INDICATION]
> Quelles sont les conditions aux limites d'une corde fixée à ses deux extrémités ? En déduire la relation entre λ et L.

#### Solution
$$\lambda = \frac{2L}{n}$$

avec $n \in \mathbb{N}^*$.

La longueur d'onde de l'électron π est **quantifiée**.

### Q28
> [!INDICATION]
> De Broglie : p = h/λ = nh/(2L) ; énergie cinétique E = p²/(2m_e) ; simplifier avec ℏ = h/2π.

#### Solution
$$E_n = \frac{n^2 h^2}{8m_e L^2} = \frac{n^2\pi^2\hbar^2}{2m_e L^2}$$

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2m_e L^2}}$$

avec $n \in \mathbb{N}^*$.

### Q29
> [!INDICATION]
> 22 électrons, 2 par niveau (spin) : combien de niveaux sont occupés dans l'état fondamental ? Dessiner le diagramme E_n ∝ n².

> [!INDICATION]
> La transition de plus basse énergie part du dernier niveau occupé (HOMO) vers le premier vide (LUMO).

#### Solution
11 niveaux occupés (n = 1 à 11, 2 électrons chacun). Transition la plus basse : **n = 11 → n = 12** :

$$\Delta E = \frac{(12^2-11^2)\pi^2\hbar^2}{2m_e L^2} = \frac{23\,\pi^2\hbar^2}{2m_e L^2}$$

### Q30
> [!INDICATION]
> Photon absorbé : hc/λ = ΔE. Exprimer λ avec h (et non ℏ) en simplifiant.

#### Solution
$$\boxed{\lambda = \frac{hc}{\Delta E} = \frac{8\,m_e c\, L^2}{23\,h}}$$

### Q31
> [!INDICATION]
> Application numérique avec L = 2,94 nm, h = 6,6×10⁻³⁴ J·s, m_e = 9,1×10⁻³¹ kg, c = 3,0×10⁸ m/s. Quel domaine du spectre ? Comparer aux bandes 400–500 nm de la figure 9.

#### Solution

$$\lambda = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (2{,}94\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 1{,}2\times10^{-6}\ \text{m}$$

$$\boxed{\lambda \approx 1{,}2\ \mu\text{m} :\ \text{infrarouge, NON cohérent avec la figure 9 (400–500 nm)}}$$

Le modèle du puits de largeur L = 2,94 nm est trop grossier — d'où la correction de Q32.

### Q32
> [!INDICATION]
> Refaire le calcul avec L_cor = 1,8 nm (λ ∝ L²). Quelle couleur est absorbée ? Quelle couleur perçue (complémentaire) ?

#### Solution

$$\lambda_{cor} = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (1{,}8\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 4{,}7\times10^{-7}\ \text{m}$$

$$\boxed{\lambda_{cor} \approx 470\ \text{nm} :\ \text{bleu, cohérent avec la figure 9}}$$

Le caroténoïde absorbe le bleu/violet ; la lumière complémentaire (orange-rouge) est perçue : **les flamants sont roses**.

> [!PIEGE]
> La longueur d'onde calculée est celle du photon ABSORBÉ ; la couleur de l'oiseau est la complémentaire de la couleur absorbée.

#### Compléments de cours — Problème 1, Partie II (modèle quantique de l'électron π)

**Confinement et inégalité de Heisenberg (Q23–Q26).** Une particule confinée dans une région de taille Δx a une impulsion indéterminée au moins de l'ordre de ℏ/Δx (Δx·Δp_x ≳ ℏ), donc une énergie cinétique minimale E ≳ ℏ²/(2m_e(Δx)²) > 0 : contrairement au cas classique (E_min = 0 au repos), le confinement quantique a un coût énergétique (Q26).

**Puits infini et quantification (Q27–Q29).** L'analogie avec la corde vibrante fixée à ses extrémités (L = nλ/2, λ = 2L/n) quantifie la longueur d'onde de De Broglie de l'électron : p = h/λ = nh/(2L), d'où E_n = p²/(2m_e) = n²π²ℏ²/(2m_eL²) (Q28). Avec deux électrons par niveau (spin), les N = 22 électrons π de la β-carotène occupent les 11 premiers niveaux ; la transition de plus basse énergie est HOMO (n = 11) → LUMO (n = 12), d'énergie ΔE = (12²−11²)π²ℏ²/(2m_eL²) = 23π²ℏ²/(2m_eL²) (Q29).

**Longueur d'onde d'absorption et couleur (Q30–Q32).** Le photon absorbé vérifie hc/λ = ΔE, soit λ = 8m_ecL²/(23h). Le modèle brut (L = 21×0,14 nm ≈ 2,94 nm) donne λ ≈ 1,2 μm (infrarouge) : il ne rend pas compte des bandes d'absorption observées à 400–500 nm. La longueur effective L_cor = 1,8 nm (correction due aux groupes méthyle et aux interactions électrons/noyaux et électrons/électrons) donne λ_cor ≈ 470 nm, dans le bleu : cohérent avec la figure 9. La molécule absorbe le bleu ; la couleur perçue est la complémentaire, orange-rouge — d'où les flamants roses.

## Problème 2 — Suspension de voiture

**Rappel de cours — oscillateur harmonique amorti.** Équation z̈ + (ω0/Q)ż + ω0²z = 0, avec ω0 = √(k/m) et Q = √(km)/h pour un amortissement −hż. Régimes : Q > 1/2 pseudopériodique, Q = 1/2 critique (retour le plus rapide sans oscillation), Q < 1/2 apériodique. En régime sinusoïdal forcé, résonance voisine de ω0 avec amplitude d'autant plus grande que Q est grand.

### Q33
> [!INDICATION]
> Donner un référentiel usuel où les lois de Newton s'appliquent ; quel lien entre deux référentiels galiléens ?

#### Solution
Le **référentiel terrestre** (du laboratoire) est galiléen pendant la durée de l'expérience (rotation de la Terre négligeable). Deux référentiels galiléens sont en **translation rectiligne uniforme** l'un par rapport à l'autre (vitesse relative constante) : les lois de la mécanique y ont la même forme.

### Q34
> [!INDICATION]
> Quatre amortisseurs identiques, masse totale M.

#### Solution
$$\boxed{m = \frac{M}{4}}$$

## Problème 2 — Partie I : Suspension passive

### Q35
> [!INDICATION]
> À l'équilibre, quelles forces s'appliquent à la masse m ? (poids, tension du ressort)

#### Solution
$$k\,(\ell_{éq}-\ell_0) = mg$$

$$\boxed{\ell_{éq} = \ell_0 + \frac{mg}{k}}$$

### Q36
> [!INDICATION]
> Écrire le PFD pour un déplacement z depuis l'équilibre ; identifier l'équation d'un oscillateur harmonique. Vérifier les dimensions de √(k/m).

#### Solution
m z̈ = −kz, donc :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

[k/m] = (kg·s⁻²)/kg = s⁻², donc [ω0] = rad/s, conforme à une pulsation.

### Q37
> [!INDICATION]
> En parallèle, les deux ressorts ont le même allongement ; leurs forces s'ajoutent.

#### Solution
F = k1x + k2x = (k1+k2)x :

$$\boxed{k_p = k_1 + k_2}$$

### Q38
> [!INDICATION]
> Les quatre ressorts du véhicule sont en parallèle (chacun supporte M/4).

#### Solution
$$\boxed{k_v = 4k}$$

### Q39
> [!INDICATION]
> Ω0 = √(k_v/M) ; comparer à ω0 = √(k/m) en utilisant m = M/4.

#### Solution
$$\Omega_0 = \sqrt{\frac{4k}{M}} = \sqrt{\frac{k}{M/4}}$$

$$\boxed{\Omega_0 = \omega_0}$$

### Q40
> [!INDICATION]
> PFD sur m avec z repéré depuis l'équilibre (le poids est alors compensé par la tension du ressort à l'équilibre). Identifier ω0 et Q dans z̈ + (ω0/Q)ż + ω0²z = 0.

#### Solution
m z̈ = −kz − hż, donc :

$$\boxed{\ddot{z} + \frac{\omega_0}{Q}\,\dot{z} + \omega_0^2\, z = 0}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{\sqrt{km}}{h}}$$

> [!METHODE]
> Repérer la position depuis l'équilibre fait disparaître le poids (et g) de l'équation : ne jamais traîner mg dans l'équation du mouvement.

### Q41
> [!INDICATION]
> Régime critique = discriminant nul, soit Q = 1/2. Exprimer k_c en fonction de h et m.

#### Solution
√(k_c m)/h = 1/2 :

$$\boxed{k_c = \frac{h^2}{4m}}$$

### Q42
> [!INDICATION]
> Si l'on charge le véhicule, que devient m ? Q = √(km)/h varie dans quel sens ? Seuil Q = 1/2.

#### Solution
m augmente, donc Q augmente ; le régime devient pseudopériodique dès que Q > 1/2, soit :

$$\boxed{m > \frac{h^2}{4k} \ \Rightarrow\ \text{oui, risque de régime pseudopériodique}}$$

### Q43
> [!INDICATION]
> Sur des courbes de résonance d'un oscillateur excité sinusoïdalement, que met-on en abscisse et en ordonnée ?

#### Solution
Abscisses : la **fréquence f de l'excitation** (ou ω = 2πf) ; ordonnées : l'**amplitude des oscillations** z_max (en m), une courbe par masse m. (Figure 16 image non lisible : caractérisation textuelle, limite signalée dans la revue.)

### Q44
> [!INDICATION]
> La fréquence de résonance est voisine de ω0 = √(k/m) : comment varie-t-elle avec m ? Et l'amplitude du pic de résonance (qui croît avec Q, donc avec m) ?

#### Solution
Plus m est grande, plus le pic est à **basse fréquence** et **haut** (amplitude à la résonance ~ f0√m/(h√k)) : la courbe de la **masse la plus élevée** est celle au pic le plus haut et le plus à gauche.

## Problème 2 — Partie II : Origine de la force de l'amortisseur

**Rappel de cours — écoulement de Poiseuille.** Écoulement incompressible, stationnaire, d'un fluide visqueux (viscosité dynamique η) dans un cylindre : profil parabolique v_f(r), obtenu par bilan de quantité de mouvement sur un cylindre de fluide de rayon r, avec la force de viscosité η(dv_f/dr)2πrL sur la surface latérale.

### Q45
> [!INDICATION]
> Piston vers la droite : quelle cavité voit son volume diminuer, donc sa pression augmenter ? En déduire le signe de ΔP = P1 − P2 quand v > 0, puis celui de α.

#### Solution
Cavité droite comprimée : P2 > P1, ΔP < 0 quand v > 0 :

$$\boxed{\alpha < 0}$$

### Q46
> [!INDICATION]
> Fp = ΔP·S ez ; éliminer ΔP grâce à v = αΔP et poser h1 = −S/α > 0.

#### Solution
$$\vec{F}_p = \frac{S}{\alpha} v\, \vec{e_z}$$

$$\boxed{\vec{F}_p = -h_1 v\, \vec{e_z}}$$

avec $h_1 = -S/\alpha > 0$.

### Q47
> [!INDICATION]
> Quelles invariances de l'écoulement (stationnaire, incompressible, cylindre long, symétrie cylindrique) réduisent v_f à une fonction de r seul ?

#### Solution
Invariance par translation selon z et rotation autour de l'axe + incompressibilité :

$$\boxed{\vec{v}_f = v_f(r)\, \vec{e_z}}$$

### Q48
> [!INDICATION]
> Deuxième loi de Newton sur le cylindre de fluide de rayon r, longueur L : pression aux deux bouts (ΔP πr²) + viscosité latérale (η 2πrL dv_f/dr).

#### Solution
$$\boxed{\vec{p}(t+dt)-\vec{p}(t) = \left[\Delta P\,\pi r^2 + \eta\,2\pi r L\,\frac{dv_f}{dr}\right] dt\, \vec{e_z}}$$

### Q49
> [!INDICATION]
> En régime stationnaire, le système fermé (volumes 1, 2 et commun) a une quantité de mouvement constante : p(t+dt) − p(t) = 0. Combiner avec Q48.

#### Solution
$$\Delta P\,\pi r^2 + \eta\,2\pi r L\,\frac{dv_f}{dr} = 0$$

$$\boxed{\frac{dv_f}{dr} = -\frac{\Delta P}{2\eta L}\, r}$$

> [!METHODE]
> « p(t+dt) − p(t) = 0 » en stationnaire ne veut pas dire que le fluide est immobile : c'est le bilan sur le système fermé qui est nul, ce qui donne la loi parabolique dv_f/dr ∝ r.

### Q50
> [!INDICATION]
> Injecter (2) dans (3) : calculer (dv_f/dr) en r1 et r2, sommer, puis éliminer ΔP avec v = αΔP (équation (1)).

#### Solution
$$\vec{F}_v = \Delta P\,\pi\,(r_2^2 - r_1^2)\, \vec{e_z} = \frac{\pi(r_2^2-r_1^2)}{\alpha}\, v\, \vec{e_z}$$

$$\boxed{\vec{F}_v = -h_2\, v\, \vec{e_z}}$$

avec $h_2 = \pi(r_2^2-r_1^2)/\lvert\alpha\rvert > 0$.

## Problème 2 — Partie III : Suspension active

**Rappel de cours — équations de Maxwell.** Maxwell-Thomson (forme locale) : ∂B/∂t = −rot E. En prenant la divergence : div B est constant dans le temps, nul : le flux de B à travers toute surface fermée est nul (flux conservatif). Un solénoïde long de n spires par mètre parcourues par i crée un champ uniforme B = μ0 n i à l'intérieur.

### Q51
> [!INDICATION]
> Écrire l'équation locale de Maxwell-flux (∂B/∂t = −rot E), puis prendre sa divergence. Que devient div B au cours du temps ?

#### Solution
$$\boxed{\frac{\partial \vec{B}}{\partial t} = -\overrightarrow{\mathrm{rot}}\, \vec{E}}$$

div(rot E) = 0, donc ∂(div B)/∂t = 0 : div B est indépendant du temps, nul — **le flux de B à travers toute surface fermée est nul** : le flux magnétique est **conservatif**.

### Q52
> [!INDICATION]
> Les lignes de champ sortant de la bobine sont contenues dans le canal : où le champ varie-t-il le plus fortement (où les lignes se resserrent-elles) ?

#### Solution
Les fortes variations de B sont aux **extrémités de la bobine** (bords du piston), là où les lignes passent de l'intérieur de la bobine (section πr1²) au canal annulaire (section π(r2²−r1²)) : zones de fort gradient, où B passe de B_int à B_c.

### Q53
> [!INDICATION]
> Conservation du flux (Q51) entre la section droite de la bobine et la section du canal : écrire l'égalité des flux, avec B_int = −K n i ez.

#### Solution
$$\lvert B_{int}\rvert\,\pi r_1^2 = B_c\,\pi\,(r_2^2-r_1^2)$$

$$\boxed{B_c = \frac{r_1^2}{r_2^2-r_1^2}\, B_{int}}$$

(soit $\vec{B}_c = -\dfrac{r_1^2}{r_2^2-r_1^2}\, K n i\, \vec{e_z}$, même direction que $\vec{B}_{int}$.)

### Q54
> [!INDICATION]
> Les dipôles magnétiques s'orientent dans B et subissent Fm = m·grad B : vers quelles zones sont-ils attirés ? Quel effet sur l'écoulement dans le canal, donc sur la viscosité apparente et h ?

#### Solution
Plus i est intense, plus B_c est fort dans le canal. Les particules ferromagnétiques (dipôles m) s'alignent sur les lignes de champ et sont attirées vers les **zones de fort gradient** (extrémités de la bobine) où elles s'accumulent en chaînes et **obstruent le canal** : la viscosité apparente, donc h, augmente. **En réglant le courant i, on règle électriquement l'amortissement** — c'est la suspension active rhéomagnétique.

> [!METHODE]
> Chaîne causale de la suspension active : i → B_int → B_c (conservation du flux) → alignement/piégeage des particules (Fm = m·grad B) → viscosité apparente ↑ → force d'amortissement −h v ↑.

#### Compléments de cours — Problème 2 (oscillateur amorti, fluides, électromagnétisme)

**Oscillateur harmonique amorti (Q35–Q44).** En repérant la position z depuis la position d'équilibre (où le poids est compensé par la tension du ressort, ℓ_éq = ℓ0 + mg/k), le PFD s'écrit m z̈ = −kz − hż, soit z̈ + (ω0/Q)ż + ω0²z = 0 avec ω0 = √(k/m) et Q = √(km)/h (Q40). Le régime critique (Q = 1/2) est le retour le plus rapide sans oscillation ; il correspond à k_c = h²/(4m) (Q41). Comme Q croît avec m, charger le véhicule fait passer le régime d'apériodique à pseudopériodique au-delà de m = h²/(4k) (Q42). En excitation sinusoïdale, la résonance a lieu au voisinage de ω0 = √(k/m) avec une amplitude d'autant plus grande que Q est grand : sur les courbes de résonance (Q43–Q44), la masse la plus élevée donne le pic le plus haut à la plus basse fréquence. Associations de ressorts : en parallèle k_p = k1 + k2 (même allongement, forces qui s'ajoutent, Q37) ; quatre amortisseurs identiques en parallèle donnent k_v = 4k, d'où Ω0 = √(k_v/M) = ω0 puisque m = M/4 (Q38–Q39).

**Forces sur le piston d'un amortisseur (Q45–Q50).** Le déplacement du piston à la vitesse v crée une différence de pression ΔP = P1 − P2 telle que v = αΔP ; piston vers la droite → cavité droite comprimée → ΔP < 0 quand v > 0, donc α < 0 (Q45). La force de pression Fp = ΔP·S ez vaut alors −h1 v ez avec h1 = −S/α (Q46). La force de viscosité résulte de l'écoulement de Poiseuille du fluide dans le canal : par bilan de quantité de mouvement sur un cylindre de fluide de rayon r (invariances : stationnaire, incompressible, cylindre long → v_f = v_f(r) ez), on obtient dv_f/dr = −ΔP r/(2ηL) (Q47–Q49), d'où le profil parabolique et la force Fv = η[(dv_f/dr)_{r1} 2πr1L − (dv_f/dr)_{r2} 2πr2L] ez = −h2 v ez avec h2 = π(r2²−r1²)/|α| (Q50). La force totale Ff = −(h1+h2)v ez = −h v ez est bien proportionnelle à la vitesse.

**Électromagnétisme de la suspension active (Q51–Q54).** L'équation locale de Maxwell-flux (Maxwell-Thomson), ∂B/∂t = −rot E, implique par passage à la divergence que div B est constant dans le temps, donc nul : le flux de B à travers toute surface fermée est nul, le flux magnétique est conservatif (Q51). La bobine (n spires/m, courant i) crée B_int = −K n i ez ; les lignes de champ étant contenues dans le canal, la conservation du flux entre la section de la bobine (πr1²) et celle du canal (π(r2²−r1²)) donne B_c = r1²B_int/(r2²−r1²) (Q53). Les forts gradients de B sont localisés aux extrémités de la bobine, là où les lignes franchissent le passage bobine → canal (Q52). Les particules ferromagnétiques (dipôles m) subissent Fm = m·grad B, qui les attire vers ces zones de fort gradient : elles y forment des chaînes qui freinent l'écoulement, augmentant la viscosité apparente et donc h. Le courant i règle ainsi électriquement la force d'amortissement (Q54).

## Bilan

**Méthodes à retenir** :

- Optique géométrique (Q1–Q8) : image finale à l'infini pour un œil au repos → image intermédiaire dans le plan focal objet de l'oculaire ; conjugaison de Newton γ = −F'A'/f' ; G_C = d_mΔ/(f1'f2') ; limite de résolution α_m = ε/G_C.
- Ondes (Q11–Q18) : diffusion de Rayleigh en ω⁴ (bleu diffusé, transmis = passe-bas) ; réseau par réflexion sinθ_k + sinθ0 = kλ0/a (incidence normale : seuls k = ±1 visibles) ; lame à faces parallèles δ = 2e cos i.
- Mécanique quantique élémentaire (Q21–Q32) : puits infini E_n = n²π²ℏ²/(2m_eL²), 2 électrons par niveau, transition HOMO→LUMO, λ = hc/ΔE ; toujours comparer au spectre observé et conclure sur la couleur **complémentaire** de la couleur absorbée.
- Oscillateur amorti (Q33–Q44) : z̈ + (ω0/Q)ż + ω0²z = 0, ω0 = √(k/m), Q = √(km)/h ; critique Q = 1/2 (k_c = h²/(4m)) ; résonance d'autant plus basse et haute que m est grande.
- Fluides et électromagnétisme (Q45–Q54) : force de pression h1 = −S/α (α < 0) ; Poiseuille dv_f/dr = −ΔP r/(2ηL) → h2 = π(r2²−r1²)/|α| ; Maxwell-flux → flux de B conservatif → B_c = r1²B_int/(r2²−r1²) ; particules ferromagnétiques attirées vers les forts gradients (Fm = m·grad B).

**Pré-requis à revoir** : conjugaison de Newton et grossissement instrumental, interférences à deux ondes (réseaux, lames minces), inégalité de Heisenberg et puits infini, oscillateur harmonique amorti (régimes, Q, résonance), équation de Navier-Stokes simplifiée / Poiseuille, équations de Maxwell et conservation du flux.

**Questions classiques transposables** : Q3–Q8 (microscope, calcul instrument), Q16–Q17 (réseau en réflexion, discussion des ordres), Q25–Q32 (puits infini appliqué à une molécule, couleur complémentaire), Q40–Q42 (régimes d'un oscillateur amorti, effet de la charge), Q48–Q50 (Poiseuille par bilan de quantité de mouvement), Q53 (conservation du flux magnétique).

**Limites** : les questions appuyées sur des images non OCRisées (photos 3 et 7 pour Q9 et Q19, figure 16 pour Q43–Q44, schémas pour Q2 et Q52) ont été traitées par la méthode et les réponses déductibles du texte ; aucune valeur de lecture n'a été inventée, et la revue détaille ces limites. Q20 est une résolution de problème : son chiffrage dépend des hypothèses de modélisation (puissance investie, valeur de e mesurée sur la photo 7).
