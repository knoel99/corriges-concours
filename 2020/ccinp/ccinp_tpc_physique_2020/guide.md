# CCINP TPC — Physique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2020 (lundi 4 mai, 14 h–18 h, durée **4 h**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **50 questions** au total :

- **Problème 1 — « Canal de la paix » mer Rouge → mer Morte (Q1–Q31)** : ce problème en trois parties enchaîne un bilan hydrologique de la mer Morte (Q1–Q3), un modèle cinétique simplifié de l'évaporation à l'interface eau/air (Q4–Q11), une étude de l'écoulement laminaire de Poiseuille dans le pipeline avec sa limite de validité (Q12–Q19), puis un bilan énergétique complet : Bernoulli, pertes de charge et diagramme de Moody (Q20–Q26), enfin l'étude de la turbine hydroélectrique et l'optimisation de sa puissance (Q27–Q31).
- **Problème 2 — Le four à micro-ondes (Q32–Q50)** : lecture des spécifications et longueur d'onde (Q32–Q33) ; étude du réseau métallique de la porte, qui réfléchit les micro-ondes mais laisse passer la lumière visible (Q34–Q38) ; confinement des ondes dans la cavité : équations de Maxwell, équation de d'Alembert, ondes stationnaires et modes propres (Q39–Q45) ; pénétration de l'onde dans le métal (ARQS, profondeur de peau, vecteur de Poynting) (Q46–Q50).

**Notions du programme mobilisées** : bilans de masse et d'énergie, modèle cinétique des gaz parfaits, pression de vapeur saturante et loi de Clausius-Clapeyron, écoulement visqueux de Poiseuille et nombre de Reynolds, premier principe en système ouvert et relation de Bernoulli, pertes de charge (Darcy-Weisbach, Moody), équations de Maxwell, propagation et équation de d'Alembert, ondes stationnaires dans une cavité, régime quasi-stationnaire et effet de peau dans un conducteur, vecteur de Poynting.

**Difficulté et gestion du temps** : 4 h pour 50 questions, soit environ 4–5 minutes par question en moyenne : il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite (Q1–Q3, Q6–Q7, Q15–Q18, Q23, Q25–Q26, Q30–Q31, Q33, Q48, Q50) ; les questions de démonstration (Q14, Q21, Q27–Q29, Q36, Q40, Q42) demandent de la méthode mais sont guidées par l'énoncé. **Questions abordables à ne pas manquer** : Q1–Q3 (bilan volumique), Q8–Q11 (lecture de formules), Q16–Q17 (définitions), Q22–Q23 (interprétation), Q32–Q33 (lecture de doc + λ = c/f), Q34–Q35, Q41–Q42 (conditions aux limites), Q46–Q47 (ARQS et forme réelle).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 17 et le document 3 sont des images sans texte. Pour les questions qui s'y appuient (Q24, Q37, Q44 principalement), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée.

## Problème 1, partie I — Modèle dynamique de l'évaporation de l'eau de la mer Morte (Q1–Q11)

Cette partie commence par un bilan volumique concret sur la mer Morte (Q1–Q3), puis construit un modèle cinétique microscopique du flux d'évaporation à l'interface liquide/vapeur (Q4–Q11). **Rappel de cours** : bilan d'une grandeur extensive sur un volume de contrôle fixe ; gaz parfait $p = n k_B T$ ; à l'équilibre liquide-vapeur, la pression partielle de la vapeur vaut la pression de vapeur saturante $p_S(T)$, qui croît exponentiellement avec $T$ (loi de Clausius-Clapeyron).

### Q1
> [!INDICATION]
> Quelles données du document 1 faut-il combiner (surface actuelle de la mer Morte, baisse de niveau annuelle) ?

> [!INDICATION]
> Un volume perdu s'obtient en multipliant une hauteur par une surface : convertir les km² en m².

#### Solution
Le document 1 donne une baisse d'environ 1 m par an et une surface actuelle de 637 km². Le volume d'eau perdu en un an est :

$$V_{\text{perdu}} = 1\ \text{m} \times 637\times10^{6}\ \text{m}^{2} = 6{,}37\times10^{8}\ \text{m}^{3}$$

$$\boxed{V_{\text{perdu}} \approx 6{,}4\times10^{8}\ \text{m}^{3}\ \text{par an}}$$

### Q2
> [!INDICATION]
> Faire un bilan volumique annuel complet : variation du volume = apports (Jourdain + pluie) − évaporation.

> [!INDICATION]
> Convertir le débit du Jourdain (m³/s) en volume annuel (1 an = 3,156×10⁷ s), et la pluviométrie (mm/an) en volume (hauteur × surface).

> [!INDICATION]
> Le volume perdu net (Q1) est la différence évaporation − apports : en déduire le volume évaporé, puis la hauteur évaporée (diviser par la surface).

#### Solution
Bilan volumique annuel sur la mer Morte (surface $S = 6{,}37\times10^{8}\ \text{m}^{2}$). L'apport du Jourdain sur un an ($T_{an} = 3{,}156\times10^{7}$ s) :

$$V_{J} = D_V T_{an} = 16 \times 3{,}156\times10^{7} = 5{,}05\times10^{8}\ \text{m}^{3}\ \text{par an}$$

La pluviométrie ($h_p = 60$ mm $= 6{,}0\times10^{-2}$ m) apporte :

$$V_{p} = h_p S = 6{,}0\times10^{-2} \times 6{,}37\times10^{8} = 3{,}8\times10^{7}\ \text{m}^{3}\ \text{par an}$$

Le volume évaporé vaut donc :

$$V_{\text{évap}} = V_{perdu} + V_{J} + V_{p} = 6{,}37\times10^{8} + 5{,}05\times10^{8} + 3{,}8\times10^{7} = 1{,}18\times10^{9}\ \text{m}^{3}\ \text{par an}$$

soit une hauteur d'eau évaporée :

$$\boxed{h_{\text{évap}} = \frac{V_{\text{évap}}}{S} = \frac{1{,}18\times10^{9}}{6{,}37\times10^{8}} \approx 1{,}85\ \text{m} \approx 1{,}9\ \text{m par an}}$$

> [!METHODE]
> Bilan volumique annuel systématique : écrire « ce qui entre − ce qui sort = variation du stock », avec des volumes (m³/an), jamais des hauteurs mélangées à des débits.

### Q3
> [!INDICATION]
> Reprendre le bilan de Q2 en supprimant l'apport du Jourdain : la baisse vaut alors évaporation − pluie.

> [!INDICATION]
> Comparer à la baisse actuelle (1 m/an) et conclure sur le phénomène dominant.

#### Solution
Sans apport du Jourdain, la baisse annuelle vaut :

$$\Delta h = h_{\text{évap}} - h_{p} = 1{,}85 - 0{,}06 = 1{,}79\ \text{m}$$

$$\boxed{\Delta h \approx 1{,}8\ \text{m par an}}$$

**Commentaire** : la baisse passerait de 1 m/an à ~1,8 m/an (presque le double) : l'évaporation est le phénomène dominant, le Jourdain ne compensait qu'environ 0,8 m/an.

### Q4
> [!INDICATION]
> $j_L$ est une densité de courant de masse : la masse traversant un élément de surface pendant $dt$ s'obtient par le flux de $\vec{j_L}$.

#### Solution
$$\boxed{\text{d}m = \vec{j_L}\cdot\text{d}\vec{S}\, \text{d}t}$$

Avec $\vec{j_L} = j_L\,\vec{u}$ normale à l'interface vers le gaz : $\text{d}m = j_L\, \text{d}S\, \text{d}t$.

### Q5
> [!INDICATION]
> Dans la colonne de vapeur de hauteur $u\,dt$ et de section dS, quelle fraction des molécules se dirige vers le bas (hypothèses 1/3 par direction, moitié par sens) ?

> [!INDICATION]
> Pourquoi la hauteur $u\,dt$ ? Une molécule se déplaçant vers le bas à la vitesse $u$ parcourt $u\,dt$ pendant $dt$ : seules les molécules à moins de $u\,dt$ de l'interface peuvent l'atteindre.

#### Solution
Le nombre de molécules arrivant sur la surface $\text{d}S$ pendant $dt$ vaut (fraction 1/6 se dirigeant vers le bas) :

$$\text{d}N = \frac{1}{6}\, n_V\, \text{d}S\, u\, \text{d}t$$

et leur masse :

$$\boxed{\text{d}m_{G} = m\,\text{d}N = \frac{1}{6}\, m\, n_V\, u\, \text{d}S\, \text{d}t}$$

### Q6
> [!INDICATION]
> $j_G = \text{d}m_G/(\text{d}S\,\text{d}t)$ ; éliminer $n_V$ grâce au gaz parfait ($p_V = n_V k_B T$) et $m/k_B$ grâce à $m = M/N_A$, $k_B = R/N_A$.

> [!INDICATION]
> Remplacer enfin $u$ par $\sqrt{3RT/M}$ et simplifier la racine.

#### Solution
$$j_G = \frac{1}{6}\, m\, n_V\, u = \frac{p_V M u}{6 R T}$$

$$\boxed{j_G = \frac{p_V}{2}\sqrt{\frac{M}{3RT}}}$$

> [!PIEGE]
> Le passage $m/k_B = M/R$ fait intervenir $N_A$ au numérateur et au dénominateur : ne pas écrire $j_G$ avec $N_A$ ou $k_B$ restants.

### Q7
> [!INDICATION]
> À l'équilibre diphasique, que valent $j_L$ par rapport à $j_G$, et $p_V$ par rapport à $p_S$ ?

#### Solution
À l'équilibre, évaporation et condensation se compensent ($j_L = j_G$) et $p_V = p_S$. D'après Q6 :

$$\boxed{j_L = \frac{p_S}{2}\sqrt{\frac{M}{3RT}}}$$

### Q8
> [!INDICATION]
> Dans la formule $p_S(T) = p_{S0}\exp[\frac{L_V}{R}(\frac{1}{T_0}-\frac{1}{T})]$, que vaut $p_S$ lorsque $T = T_0$ ?

#### Solution
$$\boxed{p_{S0} = p_S(T_0)\ :\ \text{pression de vapeur saturante à la température de référence } T_0}$$

### Q9
> [!INDICATION]
> Étudier le sens de variation de $j_L \propto p_S(T)/\sqrt{T}$ : que fait $p_S(T)$ quand $T$ augmente (exponentielle) ? et $1/\sqrt{T}$ ?

#### Solution
$p_S(T)$ croît exponentiellement avec $T$ tandis que $1/\sqrt{T}$ décroît lentement :

$$\boxed{\text{quand } T \text{ augmente, } j_L \text{ augmente fortement}}$$

### Q10
> [!INDICATION]
> Hors équilibre, le flux net est $j_T = j_L - j_G$, avec $j_L$ lié à $p_S(T)$ (température du liquide) et $j_G$ à $p_V$ (air ambiant).

> [!INDICATION]
> Discuter le signe de $p_S - p_V$ : évaporation nette, équilibre, condensation.

#### Solution
$$\boxed{j_T = j_L - j_G = \frac{p_S(T) - p_V}{2}\sqrt{\frac{M}{3RT}}}$$

**Commentaire** : $j_T > 0$ si $p_V < p_S$ (évaporation nette), $j_T = 0$ si $p_V = p_S$, $j_T < 0$ si $p_V > p_S$ (condensation). L'évaporation est d'autant plus rapide que l'air est chaud et sec.

### Q11
> [!INDICATION]
> Relire l'expression de $j_T$ : sur quels facteurs jouer (température du liquide, pression partielle de vapeur au-dessus, surface d'échange) ?

#### Solution
On accélère l'évaporation en **chauffant** le liquide (augmente $p_S$), en **ventilant** (diminue $p_V$), en **augmentant la surface** d'échange, ou en **abaissant la pression** au-dessus du liquide.

#### Compléments de cours — Problème 1, partie I (bilan hydrologique et évaporation)

**Bilan volumique d'un lac.** Pour un volume de contrôle fixe (le lac), la variation du volume stocké vaut la somme des débits volumiques entrants (fleuve, pluie) moins les sortants (évaporation, pompage). Attention aux unités : un débit en m³/s devient un volume annuel en multipliant par $T_{an} = 365\times24\times3600 = 3{,}156\times10^{7}$ s ; une pluviométrie en mm/an est une hauteur : son volume vaut hauteur × surface.

**Modèle cinétique simplifié de l'interface liquide-vapeur.** Dans un gaz parfait à la température $T$, on remplace la distribution des vitesses par une vitesse unique $u = \sqrt{3RT/M}$ (vitesse quadratique moyenne) répartie également selon les trois directions, la moitié des molécules allant dans chaque sens : la fraction se dirigeant vers l'interface est donc $1/6$. Le flux de molécules frappant une paroi vaut $\frac{1}{6} n_V u$ (par unité de surface et de temps) — à comparer au résultat exact de Maxwell $\frac{1}{4} n_V \bar{v}$. En masse, avec $p_V = n_V k_B T$ et $m = M/N_A$ : $j_G = \frac{p_V}{2}\sqrt{M/(3RT)}$.

**Pression de vapeur saturante.** À l'équilibre liquide-vapeur, la pression partielle de vapeur vaut $p_S(T)$ ; la loi de Clausius-Clapeyron linéarisée en enthalpie $p_S(T) = p_{S0}\exp[\frac{L_V}{R}(\frac{1}{T_0}-\frac{1}{T})]$ montre que $p_S$ croît exponentiellement avec $T$. Hors équilibre, le flux net d'évaporation vaut $j_T = \frac{p_S(T)-p_V}{2}\sqrt{M/(3RT)}$ : il est nul à l'équilibre, positif si l'air est « sec » ($p_V < p_S$), négatif en cas de condensation (rosée).

## Problème 1, partie II — Analyse de l'écoulement dans le pipeline (Q12–Q19)

Cette partie établit le profil de Poiseuille par un bilan de quantité de mouvement sur un cylindre de fluide (Q12–Q14), puis la loi de Hagen-Poiseuille et la résistance hydraulique (Q15–Q17), et enfin l'application numérique qui montre la limite du modèle laminaire (Q18–Q19). **Rappel de cours** : écoulement stationnaire incompressible ; force de viscosité entre veines $\eta\frac{\text{d}v_x}{\text{d}y}S$ ; théorème de la résultante dynamique ; nombre de Reynolds $Re = \rho V d/\eta$ ( $d$ = diamètre), transition laminaire/turbulent vers $Re \sim 2\times10^{3}$.

Données : $\rho = 1{,}1\times10^{3}\ \text{kg·m}^{-3}$ ; $\eta = 1{,}1\times10^{-3}\ \text{Pa·s}$ ; $l = 2{,}0\times10^{5}\ \text{m}$ ; $d = 3{,}0\ \text{m}$ ( $R = 1{,}5\ \text{m}$) ; $g = 9{,}8\ \text{m·s}^{-2}$.

### Q12
> [!INDICATION]
> Que signifie « régime stationnaire » pour le champ de vitesse ? Que vaut alors l'intégrale de $\rho\vec{v}$ sur le volume fixe du cylindre ?

#### Solution
En régime stationnaire, $\vec{v}(M)$ ne dépend pas du temps : la quantité de mouvement $\iiint\rho\vec{v}\,\text{d}\tau$ du fluide contenu dans le cylindre fixe est constante (ce qui entre compense ce qui sort).

### Q13
> [!INDICATION]
> Lister les actions mécaniques sur le cylindre de fluide : pression aux deux extrémités, viscosité sur la face latérale (loi donnée dans l'énoncé).

#### Solution
- pression en $x=0$ : $P_1\pi r^{2}\,\vec{u_x}$ ; en $x=l$ : $-P_2\pi r^{2}\,\vec{u_x}$ ;
- viscosité latérale (veine extérieure plus lente, force frenatrice) : $\vec{F}_{visq} = \eta\frac{\text{d}v_x}{\text{d}r}\big|_r 2\pi r l\, \vec{u_x}$ avec $\text{d}v_x/\text{d}r < 0$ ;
- la pesanteur est négligée.

### Q14
> [!INDICATION]
> Appliquer le théorème de la résultante dynamique : la quantité de mouvement étant constante (Q12), la somme des forces est nulle.

> [!INDICATION]
> En déduire $\text{d}v_x/\text{d}r$, puis intégrer de $r$ à $R$ avec la condition d'adhérence $v_x(R) = 0$ au paroi.

#### Solution
$$\pi r^{2}(P_1-P_2) + 2\pi r l\,\eta\,\frac{\text{d}v_x}{\text{d}r} = 0 \quad\Rightarrow\quad \frac{\text{d}v_x}{\text{d}r} = -\frac{r(P_1-P_2)}{2\eta l}$$

$$\boxed{v(r) = \frac{R^{2}-r^{2}}{4\eta l}(P_1-P_2)}$$

(profil parabolique, nul en $r=R$, maximal en $r=0$.)

> [!METHODE]
> Poiseuille par bilan de forces : choisir un cylindre de fluide de rayon $r$, écrire TRD (somme des forces nulle en stationnaire), intégrer avec $v(R)=0$. Le profil parabolique et la loi de Hagen-Poiseuille en découlent toujours.

### Q15
> [!INDICATION]
> Le débit volumique est le flux de $\vec{v}$ à travers la section droite : intégrer $v(r)$ sur le disque de rayon $R$.

#### Solution
$$D_V = \int_0^R v(r)\,2\pi r\,\text{d}r = \frac{\pi R^{4}}{8\eta l}(P_1-P_2)$$

$$\boxed{D_V = \frac{S R^{2}}{8\eta l}(P_1-P_2)}\quad (S = \pi R^{2})$$

(loi de Hagen-Poiseuille).

### Q16
> [!INDICATION]
> Quelle loi de l'électrocinétique relie une « tension » à un « courant » par une résistance (loi d'Ohm) ? Écrire $\Delta P = R_{hyd} D_V$ par analogie.

> [!INDICATION]
> Comparer la dépendance en $R$ de $R_{hyd}$ et d'une résistance électrique $\rho_{el} l/S$.

#### Solution
Par analogie avec la **loi d'Ohm** $U = RI$ :

$$\boxed{R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8\eta l}{S R^{2}}}$$

**Commentaire** : $R_{hyd} \propto R^{-4}$ alors que $R_{el} \propto R^{-2}$ : la résistance hydraulique est beaucoup plus sensible au rayon.

> [!PIEGE]
> Ne pas écrire $R_{hyd} \propto 1/R^{2}$ : le débit volumique d'un profil parabolique fait intervenir $R^{4}$ (la vitesse moyenne dépend déjà de $R^{2}$).

### Q17
> [!INDICATION]
> La vitesse débitante est définie par $D_V = V S$ : la relier à $v(0)$.

#### Solution
$$\boxed{V = \frac{D_V}{S} = \frac{R^{2}}{8\eta l}(P_1-P_2) = \frac{v(0)}{2}}$$

### Q18
> [!INDICATION]
> Calculer $R_{hyd}$ avec les données ; estimer $\Delta P$ par la chute hydrostatique $\rho g \times 423$ m (document 1).

> [!INDICATION]
> En déduire $D_V = \Delta P/R_{hyd}$ puis $V = D_V/S$ ( $S = \pi R^{2}$ ).

#### Solution
$$R_{hyd} = \frac{8 \times 1{,}1\times10^{-3} \times 2{,}0\times10^{5}}{\pi \times (1{,}5)^{4}} = \frac{1760}{15{,}90} \approx 1{,}1\times10^{2}\ \text{Pa·s·m}^{-3}$$

$$\Delta P = \rho g \Delta z = 1{,}1\times10^{3} \times 9{,}8 \times 423 \approx 4{,}6\times10^{6}\ \text{Pa}$$

$$D_V = \frac{\Delta P}{R_{hyd}} \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s} \qquad V = \frac{D_V}{\pi R^{2}} = \frac{4{,}1\times10^{4}}{7{,}07} \approx 5{,}8\times10^{3}\ \text{m/s}$$

$$\boxed{R_{hyd} \approx 1{,}1\times10^{2}\ \text{Pa·s·m}^{-3},\quad \Delta P \approx 4{,}6\times10^{6}\ \text{Pa},\quad D_V \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s},\quad V \approx 5{,}8\times10^{3}\ \text{m/s}}$$

### Q19
> [!INDICATION]
> Le nombre de Reynolds d'une conduite se calcule avec le **diamètre** : $Re = \rho V d/\eta$. Le comparer au seuil de transition (~2×10³).

#### Solution
$$Re = \frac{1{,}1\times10^{3} \times 5{,}8\times10^{3} \times 3{,}0}{1{,}1\times10^{-3}} \approx 1{,}7\times10^{10}$$

$$\boxed{Re \approx 1{,}7\times10^{10} \gg 2\times10^{3}}$$

L'écoulement est **très turbulent** : la loi de Hagen-Poiseuille (qui suppose le régime laminaire) **n'est pas applicable** — la vitesse de ~5,8 km/s obtenue est d'ailleurs absurde, ce qui le confirme.

> [!PIEGE]
> Le nombre de Reynolds d'une conduite utilise le diamètre $d$, pas la longueur $l$ ; et le seuil de turbulence est de l'ordre de $2\times10^{3}$, pas $10^{5}$.

#### Compléments de cours — Problème 1, partie II (Poiseuille et limite de validité)

**Profil de Poiseuille.** Pour un écoulement stationnaire incompressible d'un fluide newtonien viscosité $\eta$ dans une conduite cylindrique de rayon $R$, le bilan de quantité de mouvement sur un cylindre de fluide de rayon $r$ (TRD, somme des forces nulle) donne $\frac{\text{d}v_x}{\text{d}r} = -\frac{r\Delta P}{2\eta l}$, d'où avec $v_x(R)=0$ :

$$v_x(r) = \frac{R^{2}-r^{2}}{4\eta l}\Delta P$$

**Loi de Hagen-Poiseuille et résistance hydraulique.** $D_V = \iint v_x\,\text{d}S = \frac{\pi R^{4}}{8\eta l}\Delta P$. Par analogie avec la loi d'Ohm, $\Delta P = R_{hyd}D_V$ avec $R_{hyd} = \frac{8\eta l}{\pi R^{4}}$ : en série comme des résistances électriques, en parallèle les débits s'ajoutent. La vitesse débitante $V = D_V/(\pi R^{2}) = v_x(0)/2$.

**Validité : nombre de Reynolds.** $Re = \frac{\rho V d}{\eta}$ (diamètre $d$) ; écoulement laminaire tant que $Re \lesssim 2\times10^{3}$, turbulent au-delà. Ici, le modèle laminaire prédit $V \approx 5{,}8$ km/s et $Re \approx 1{,}7\times10^{10}$ : contradiction, le modèle laminaire ne s'applique pas — c'est l'objet de la partie III (pertes de charge turbulentes).

## Problème 1, partie III — Bilan énergétique (Q20–Q31)

Cette partie remplace le modèle laminaire par une étude énergétique globale : premier principe en système ouvert (Q20), relation de Bernoulli et pression totale (Q21–Q22), pertes de charge du pipeline (Q23), loi de Darcy-Weisbach et diagramme de Moody (Q24–Q26), puis turbine : bilan de $P_{tot}$ par tronçons (Q27–Q29) et maximisation de la puissance (Q30–Q31). **Rappel de cours** : premier principe pour un système ouvert en régime stationnaire, par unité de masse : $\Delta h + \Delta e_c + \Delta e_p = w_u + q$ ; pour un fluide incompressible parfait, $h = u + p/\rho$ avec $\Delta u = 0$, d'où Bernoulli ; en présence de pertes, $P_{tot} = p + \rho v^{2}/2 + \rho gz$ diminue le long de l'écoulement (Darcy-Weisbach : $\Delta P_{tot} = f\frac{l}{d}\frac{\rho V^{2}}{2}$).

### Q20
> [!INDICATION]
> Schéma : système ouvert $\Sigma$ = tronçon fixe de canalisation entre les sections 1 (entrée) et 2 (sortie) ; le système fermé étudié entre $t$ et $t+\text{d}t$ est le fluide contenu dans $\Sigma$ à $t$. En régime stationnaire, son énergie varie de (sortant − entrant).

> [!INDICATION]
> Le premier principe sur ce système fermé, divisé par la masse $D_m\,\text{d}t$ échangée, donne la relation par unité de masse entre entrée et sortie.

#### Solution
```text
   section d'entrée (1)          section de sortie (2)
        |                             |
   ┌───────────────────────────────────┐   <- système ouvert Σ (volume fixe)
   │         canalisation              │      débit massique Dm = ρ D_V
   └───────────────────────────────────┘
```

En régime stationnaire, l'énergie du contenu de $\Sigma$ est constante ; le bilan du système fermé entre $t$ et $t+\text{d}t$ s'écrit, par unité de masse traversant le système :

$$\boxed{\Delta h + \Delta e_c + \Delta e_p = w_u + q}$$

### Q21
> [!INDICATION]
> Avec $q = 0$ (calorifugé) et $w_u = 0$ (pas de machine), que devient le premier principe ? Exprimer $h$ pour un fluide incompressible ($h = u + p/\rho$) et utiliser $\Delta u = 0$ (fluide parfait, adiabatique).

#### Solution
$$\Delta\left(h + \frac{v^{2}}{2} + gz\right) = 0$$

$$\Delta\left(\frac{p}{\rho} + \frac{v^{2}}{2} + gz\right) = 0$$

$$\boxed{\Delta p + \frac{\rho}{2}\Delta(v^{2}) + \rho g\,\Delta z = 0}\quad\text{(Bernoulli)}$$

> [!METHODE]
> Bernoulli = premier principe en système ouvert + fluide incompressible parfait + adiabatique + sans machine : à retenir sous la forme $\Delta(p/\rho + v^{2}/2 + gz) = 0$.

### Q22
> [!INDICATION]
> $P_{tot} = p + \rho v^{2}/2 + \rho gz$ : reconnaître trois énergies par unité de volume (les lesquelles ?).

> [!INDICATION]
> Si expérimentalement $\Delta P_{tot} \neq 0$ le long de l'écoulement, que peut-on conclure sur la validité de Bernoulli ?

#### Solution
$P_{tot}$ est l'énergie mécanique totale **par unité de volume** (J/m³) : énergie de pression $p$, cinétique $\rho v^{2}/2$, potentielle de pesanteur $\rho gz$. Si $\Delta P_{tot} \neq 0$, la relation de Bernoulli n'est pas vérifiée : il y a des **pertes de charge** (dissipation visqueuse) ou un échange avec une machine.

### Q23
> [!INDICATION]
> Aux extrémités du pipeline (surfaces libres des deux mers), que valent $p$ et $v$ ? En négligeant les variations de $v$ et $p$ entre entrée et sortie, que reste-t-il de $\Delta P_{tot}$ ?

#### Solution
Aux surfaces libres, $p = p_{atm}$ et $v \approx 0$, donc :

$$\Delta P_{tot} = \rho g(Z_{mor}-Z_{rou}) = -\rho g \times 423\ \text{m}$$

$$\boxed{\Delta P_{tot} = -1{,}1\times10^{3} \times 9{,}8 \times 423 \approx -4{,}6\times10^{6}\ \text{Pa}}$$

**Commentaire** : la pression totale chute de ~4,6 MPa le long du pipeline : ce sont les pertes de charge dissipées par viscosité/turbulence.

### Q24
> [!INDICATION]
> Rugosité absolue usuelle d'une conduite d'eau potable : $\varepsilon \approx 0{,}1$ mm ; calculer la rugosité relative $\varepsilon/d$. Sur le diagramme de Moody (figure 9, image), en régime très turbulent la courbe devient horizontale : lire $f$.

#### Solution
$$\frac{\varepsilon}{d} = \frac{1\times10^{-4}}{3{,}0} \approx 3{,}3\times10^{-5}$$

$$\boxed{f \approx 1{,}0\times10^{-2}\ \text{(plateau rugueux du diagramme de Moody)}}$$

> [!PIEGE]
> En zone très turbulente, $f$ ne dépend plus de $Re$ (asymptote horizontale) : ne pas lire $f$ sur la partie « lisse » du diagramme. (Vérification : asymptote rugueuse de Colebrook $1/\sqrt{f} = 2\log_{10}(3{,}7d/\varepsilon) \approx 10$.)

### Q25
> [!INDICATION]
> Inverser la définition de $f$ donnée dans l'énoncé ($f = 2d\,\Delta P_{tot}/(\rho V^{2}l)$) pour obtenir $V$, puis $D_V = VS$.

#### Solution
$$V^{2} = \frac{2d\,|\Delta P_{tot}|}{f\rho l} = \frac{2 \times 3{,}0 \times 4{,}6\times10^{6}}{10^{-2} \times 1{,}1\times10^{3} \times 2{,}0\times10^{5}} \approx 12{,}5\times10^{3}$$

$$\boxed{V \approx 1{,}1\times10^{2}\ \text{m/s} \qquad D_V = VS \approx 7{,}9\times10^{2}\ \text{m}^{3}/\text{s}}$$

### Q26
> [!INDICATION]
> Reprendre le bilan volumique annuel de Q2 en ajoutant l'apport du pipeline ($D_V \times T_{an}$) ; conclure sur le signe de la variation de niveau.

#### Solution
Apport annuel du pipeline : $V_{pipe} = 7{,}9\times10^{2} \times 3{,}156\times10^{7} = 2{,}49\times10^{10}\ \text{m}^{3}/\text{an}$.

$$\Delta h = \frac{V_{pipe} + V_J + V_p - V_{\text{évap}}}{S} = \frac{2{,}49\times10^{10} + 5{,}05\times10^{8} + 3{,}8\times10^{7} - 1{,}18\times10^{9}}{6{,}37\times10^{8}}$$

$$\boxed{\Delta h \approx +38\ \text{m par an}}$$

**Commentaire** : le niveau **remonterait** d'environ 38 m/an : le pipeline apporte beaucoup plus que les pertes (en pratique le débit serait régulé).

### Q27
> [!INDICATION]
> Premier principe entre E (entrée turbine) et S (sortie), adiabatique, avec $w_u = -P_u/(\rho D_V)$ (la turbine prélève de l'énergie). Négliger $\Delta p$ et $\Delta v^{2}$ à la traversée ; la perte interne de la turbine s'écrit $K V^{2}/2$ (d'où la formule de l'énoncé).

> [!INDICATION]
> Exprimer $P_{tot}(E) - P_{tot}(S)$ en fonction de $P_u$, $D_V$, $K$, $\rho$ et $d$ (utiliser $V = 4D_V/(\pi d^{2})$).

#### Solution
$$\frac{\Delta p}{\rho} + g\Delta z + \frac{K V^{2}}{2} = -\frac{P_u}{\rho D_V}$$

$$\boxed{P_{tot}(E) - P_{tot}(S) = \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2} = \frac{P_u}{D_V} + \frac{8\rho K D_V^{2}}{\pi^{2} d^{4}}}$$

### Q28
> [!INDICATION]
> Sur un tronçon de canalisation sans machine, la perte de charge est de Darcy-Weisbach : $\Delta P_{tot} = f\rho V^{2}l_{tronçon}/(2d)$. Appliquer entre A et E, puis entre S et B, avec $l_{AE}+l_{SB} = l$.

#### Solution
$$\boxed{P_{tot}(A)-P_{tot}(E) = \frac{f\rho V^{2}l_{AE}}{2d} = \frac{8f\rho l_{AE}D_V^{2}}{\pi^{2}d^{5}}}$$

$$\boxed{P_{tot}(S)-P_{tot}(B) = \frac{f\rho V^{2}l_{SB}}{2d} = \frac{8f\rho l_{SB}D_V^{2}}{\pi^{2}d^{5}}}$$

### Q29
> [!INDICATION]
> Écrire $P_{tot}(A)-P_{tot}(B)$ comme la somme des trois tronçons (A→E, E→S, S→B) ; aux surfaces libres, $P_{tot}(A)-P_{tot}(B) = \rho g(Z_{rou}-Z_{mor})$. Isoler $P_u$.

#### Solution
$$\rho g(Z_{rou}-Z_{mor}) = \frac{f\rho V^{2}l}{2d} + \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2}$$

$$\boxed{P_u = D_V\left[\rho g(Z_{rou}-Z_{mor}) - \frac{\rho D_V^{2}}{2S^{2}}\left(K + \frac{fl}{d}\right)\right]}$$

> [!METHODE]
> Bilan de pression totale par morceaux (tronçons de conduite + machine) : c'est la généralisation de Bernoulli avec pertes de charge et machine. Toujours exprimer $V$ en fonction de $D_V$ et de $S$ à la fin.

### Q30
> [!INDICATION]
> $P_u(D_V)$ est de la forme $aD_V - bD_V^{3}$ : dériver et annuler. Exprimer $D_{V,opt}$ avec $S$, $g\Delta Z$, $K+fl/d$.

> [!INDICATION]
> Au maximum, le terme de pertes vaut le tiers du terme moteur : $P_{u,max} = \frac{2}{3}\rho g\Delta Z\,D_{V,opt}$. Application numérique.

#### Solution
$$D_{V,\text{opt}} = S\sqrt{\frac{2g\Delta Z}{3(K+fl/d)}}$$

Avec $S = 7{,}07\ \text{m}^{2}$, $K + fl/d = 400 + 667 = 1067$, $2g\Delta Z = 8291$ :

$$\boxed{D_{V,\text{opt}} = 7{,}07\sqrt{\frac{8291}{3201}} \approx 11{,}4\ \text{m}^{3}/\text{s}}$$

$$P_{u,\max} = \frac{2}{3} \times 1{,}1\times10^{3} \times 9{,}8 \times 423 \times 11{,}4$$

$$\boxed{P_{u,\max} \approx 3{,}5\times10^{7}\ \text{W} \approx 35\ \text{MW}}$$

> [!METHODE]
> Maximiser $P = aQ - bQ^{3}$ (débit $Q$) : le maximum est atteint quand la perte (terme en $Q^{3}$) vaut le tiers de la puissance motrice totale ; $P_{max} = \frac{2}{3}aQ_{opt}$.

### Q31
> [!INDICATION]
> Bilan volumique annuel avec $D_{V,opt}$ (apport = $D_{V,opt} T_{an}$) ; comparer au débit du Jourdain (16 m³/s).

#### Solution
Apport annuel : $11{,}4 \times 3{,}156\times10^{7} = 3{,}6\times10^{8}\ \text{m}^{3}/\text{an}$.

$$\Delta h = \frac{3{,}6\times10^{8} + 5{,}05\times10^{8} + 3{,}8\times10^{7} - 1{,}18\times10^{9}}{6{,}37\times10^{8}} \approx \frac{-2{,}8\times10^{8}}{6{,}37\times10^{8}}$$

$$\boxed{\Delta h \approx -0{,}44\ \text{m par an}}$$

**Commentaire** : même au débit optimal, l'apport du pipeline (~11 m³/s) reste inférieur à celui du Jourdain (16 m³/s) et l'évaporation domine : le niveau baisserait encore d'environ 0,4 m/an (au lieu de 1 m/an).

#### Compléments de cours — Problème 1, partie III (énergétique des écoulements)

**Premier principe en système ouvert.** Pour un système ouvert en régime stationnaire, par unité de masse traversant entre l'entrée (1) et la sortie (2) : $\Delta h + \Delta e_c + \Delta e_p = w_u + q$, où $h$ est l'enthalpie massique, $e_c = v^{2}/2$, $e_p = gz$, $w_u$ le travail massique utile reçu (négatif pour une turbine) et $q$ le transfert thermique massique reçu.

**Bernoulli et pression totale.** Pour un fluide incompressible parfait, adiabatique, sans machine : $h = u + p/\rho$ avec $\Delta u = 0$, d'où $\Delta(p + \rho v^{2}/2 + \rho gz) = 0$. La pression totale $P_{tot} = p + \rho v^{2}/2 + \rho gz$ est l'énergie mécanique par unité de volume ; elle se conserve le long d'une ligne de courant en l'absence de pertes.

**Pertes de charge.** En écoulement réel (visqueux/turbulent), $P_{tot}$ diminue : $\Delta P_{tot} = -f\frac{l}{d}\frac{\rho V^{2}}{2}$ (loi de Darcy-Weisbach), avec le coefficient de friction $f$ lu sur le diagramme de Moody en fonction de $Re = \rho Vd/\eta$ et de la rugosité relative $\varepsilon/d$. En régime très turbulent rugueux, $f$ devient constant (asymptote $1/\sqrt{f} = 2\log_{10}(3{,}7d/\varepsilon)$).

**Turbine et puissance maximale.** Avec une machine, $P_{tot}$ varie aussi par échange de travail : entre deux points, $P_{tot,amont} - P_{tot,aval} = \rho(-w_u) + \text{pertes}$. Pour une turbine de hauteur manométrique $\Delta Z_{tu}$ et de perte interne $KV^{2}/2$ : $P_u = \rho g D_V(\Delta Z_{tu} - KV^{2}/(2g))$. Sur un circuit fermé par gravité ( $\Delta Z$ fixé), $P_u(D_V) = \rho g\Delta Z\, D_V - \frac{\rho D_V^{3}}{2S^{2}}(K + fl/d)$ est maximale pour $D_V = S\sqrt{2g\Delta Z/(3(K+fl/d))}$ et vaut alors $\frac{2}{3}\rho g\Delta Z D_{V,opt}$.

## Problème 2, partie I — Généralités (Q32–Q33)

Cette partie courte lit les spécifications techniques du four (document 2) pour en extraire les dimensions de la cavité et la longueur d'onde de fonctionnement. **Rappel de cours** : relation $\lambda = c/f$ entre longueur d'onde, célérité et fréquence, et propagation des incertitudes $\Delta\lambda/\lambda = \Delta f/f$.

### Q32
> [!INDICATION]
> Dans le document 2, la ligne « dimensions de la cavité L × H × P » donne 373 × 233 × 370 mm ; la légende précise L = largeur, H = hauteur, P = profondeur. Associer $d_x$ (largeur), $d_y$ (profondeur), $d_z$ (hauteur).

#### Solution
$$\boxed{d_x = 373\ \text{mm}, \quad d_y = 370\ \text{mm}, \quad d_z = 233\ \text{mm}}$$

### Q33
> [!INDICATION]
> $\lambda = c/f$ avec $f = 2{,}450\ \text{GHz}$ ; l'incertitude relative se propage : $\Delta\lambda = \lambda\,\Delta f/f$.

#### Solution
$$\lambda = \frac{3{,}00\times10^{8}}{2{,}450\times10^{9}} = 12{,}24\ \text{cm} \qquad \Delta\lambda = 12{,}24 \times \frac{50}{2450} = 0{,}25\ \text{cm}$$

$$\boxed{\lambda = (12{,}2 \pm 0{,}3)\ \text{cm}}$$

## Problème 2, partie II — La porte (Q34–Q38)

La porte du four contient une grille métallique percée d'ouvertures régulièrement espacées, modélisée par un réseau 1D de pas $a$. Cette partie montre que le réseau réfléchit les micro-ondes comme une paroi pleine (Q36–Q37) tout en laissant passer la lumière visible (Q38). **Rappel de cours** : condition d'interférences constructives pour un réseau $a(\sin i' + \sin i) = n\lambda$ (angles orientés) ; ordre de grandeur des longueurs d'onde (visible ~0,5 µm, micro-onde ~12 cm).

### Q34
> [!INDICATION]
> Quel est l'indice usuel d'un verre ordinaire ? Peut-il différer ici (composition, traitements) ?

#### Solution
$$\boxed{n_{verre} \approx 1{,}5}\quad (1{,}4\text{–}1{,}6\text{ selon la composition ; éventuellement différent ici, mais même ordre de grandeur})$$

### Q35
> [!INDICATION]
> Indice du vide ?

#### Solution
$$\boxed{n = 1}$$

### Q36
> [!INDICATION]
> Avec les angles orientés de la figure 13, écrire la différence de marche entre les ondes passant par deux fentes consécutives (terme incident + terme émergent) ; les interférences constructives correspondent à une différence de marche multiple entier de $\lambda$.

#### Solution
$$\delta = a\sin i + a\sin i'$$

$$\boxed{a(\sin i' + \sin i) = n\lambda \qquad n \in \mathbb{Z}}$$

### Q37
> [!INDICATION]
> Mesurer le pas $a$ sur le document 3 à l'échelle de la règle graduée (ordre de grandeur ~1 mm). Le terme $a(\sin i'+\sin i)/\lambda$ est maximal quand $\sin i' = \sin i = \pm 1$ : comparer $2a/\lambda$ à 1.

> [!INDICATION]
> Si seul $n = 0$ est possible, quelle relation entre $i'$ et $i$ ? Interpréter (miroir).

#### Solution
Avec $a \approx 1$ mm (lecture doc 3, image) et $\lambda = 12{,}2$ cm :

$$\left|\frac{a(\sin i'+\sin i)}{\lambda}\right|_{max} = \frac{2a}{\lambda} \approx \frac{2\times10^{-3}}{0{,}122} \approx 1{,}6\times10^{-2} \ll 1$$

$$\boxed{n = 0 \text{ seul possible} \quad\Rightarrow\quad \sin i' = -\sin i \ \Rightarrow\ i' = -i}$$

**Conclusion** : la grille réfléchit l'onde symétriquement par rapport à sa normale, **comme un miroir métallique plein** : aucune onde transmise, les micro-ondes restent confinées dans le four.

> [!PIEGE]
> C'est $2a/\lambda$ (et non $a/\lambda$) qui borne $|n|$ ; avec $a \ll \lambda$, seul l'ordre 0 (réflexion spéculaire) existe.

### Q38
> [!INDICATION]
> Comparer le diamètre des trous (~1 mm) aux longueurs d'onde de la lumière visible (~0,5 µm) et des micro-ondes (12 cm) : dans quel cas l'optique géométrique s'applique (transmission) ?

#### Solution
Les trous (~1 mm) sont **grands devant la lumière visible** ($\lambda_{vis} \sim 0{,}5\ \mu$m) : la lumière passe sans diffraction notable, on voit l'intérieur du four. Ils sont **petits devant les micro-ondes** (12,2 cm) : celles-ci sont réfléchies (Q37). Numériquement : $a/\lambda_{vis} \sim 2000 \gg 1$ (transmission), $a/\lambda_{micro} \sim 10^{-2} \ll 1$ (réflexion).

#### Compléments de cours — Problème 2, partie II (réseau et filtrage spatial)

**Condition d'accord d'un réseau.** Pour un réseau de pas $a$ éclairé en incidence orientée $i$, les ondes diffractées dans la direction orientée $i'$ interfèrent constructivement si $a(\sin i' + \sin i) = n\lambda$, $n \in \mathbb{Z}$ (angles orientés, convention de la figure 13). Le nombre d'ordres observés est limité par $|n| \leq 2a/\lambda$.

**Filtrage passe-bas spatial de la grille de porte.** Si $a \ll \lambda$, seul $n=0$ existe : l'onde est réfléchie spéculairement ($i' = -i$), le réseau se comporte comme un miroir parfait. C'est le cas des micro-ondes ($a \sim 1$ mm $\ll \lambda = 12{,}2$ cm). À l'inverse, la lumière visible ( $\lambda \sim 0{,}5\ \mu$m $\ll$ trous) traverse les ouvertures en optique géométrique : la porte est opaque aux micro-ondes et transparente au visible.

## Problème 2, partie III — Confinement des ondes électromagnétiques dans le four (Q39–Q45)

Cette partie justifie le confinement des ondes dans la cavité métallique : équations de Maxwell (Q39), équation de d'Alembert (Q40), forme de l'onde stationnaire entre deux plans conducteurs (Q41–Q43), modes propres tridimensionnels de la cavité (Q44), et limites de l'interprétation de l'image thermique (Q45). **Rappel de cours** : équations de Maxwell dans le vide ; identité $\operatorname{rot}\operatorname{rot} = \overrightarrow{\operatorname{grad}}\operatorname{div} - \Delta$ ; à la surface d'un conducteur parfait, la composante tangentielle de $\vec{E}$ est nulle ; modes propres d'une cavité parallélépipédique : $1/\lambda^{2} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$.

### Q39
> [!INDICATION]
> Écrire les quatre équations de Maxwell avec densité de charges $\rho_e$ et densité de courant $\vec{j}$ (Maxwell-Gauss, Maxwell-flux, Maxwell-Faraday, Maxwell-Ampère).

#### Solution
$$\boxed{\operatorname{div}\vec{E} = \frac{\rho_e}{\varepsilon_0}} \qquad \boxed{\operatorname{div}\vec{B} = 0}$$

$$\boxed{\operatorname{rot}\vec{E} = -\frac{\partial\vec{B}}{\partial t}} \qquad \boxed{\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}}$$

### Q40
> [!INDICATION]
> Sans charges ni courants, $\operatorname{div}\vec{E} = 0$. Appliquer $\operatorname{rot}$ à Maxwell-Faraday, utiliser Maxwell-Ampère, et l'identité $\operatorname{rot}\operatorname{rot}\vec{E} = \overrightarrow{\operatorname{grad}}(\operatorname{div}\vec{E}) - \Delta\vec{E}$.

#### Solution
$$-\Delta\vec{E} = -\mu_0\varepsilon_0\frac{\partial^{2}\vec{E}}{\partial t^{2}}$$

$$\boxed{\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}}$$

C'est l'**équation de d'Alembert** tridimensionnelle.

### Q41
> [!INDICATION]
> Lire la forme proposée $\vec{E} = E_0\cos(kx-\varphi)\cos(\omega t)\vec{e_z}$ : dépendance spatiale, direction de $\vec{E}$ par rapport à $\vec{u_x}$, structure temporelle (produit de deux cosinus).

#### Solution
L'onde est : **plane** (amplitude uniforme dans les plans $x = cte$), **transverse** ( $\vec{E} \perp \vec{u_x}$ ), **polarisée rectilignement** (direction fixe $\vec{e_z}$ ), **stationnaire** et **monochromatique** (nœuds et ventres fixes, une seule pulsation $\omega$).

### Q42
> [!INDICATION]
> Dans un conducteur parfait, $\vec{E} = \vec{0}$ dans le métal ; la composante tangentielle de $\vec{E}$ est continue à l'interface : $\vec{E} = 0$ en $x=0$ et $x=d_x$. Poser ces deux conditions.

> [!INDICATION]
> En $x=0$ : $\cos\varphi = 0$ donne $\varphi$ (plus petite valeur positive). En $x=d_x$ : $\cos(kd_x - \varphi) = 0$ donne $k = n\pi/d_x$ ; discuter les valeurs de $n$.

#### Solution
$$\boxed{\varphi = \frac{\pi}{2} \qquad k = \frac{n\pi}{d_x},\ n \in \mathbb{N}^{*}}$$

( $n = 0$ donnerait $\vec{E} = \vec{0}$, exclu.) D'où $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\,\vec{e_z}$.

> [!PIEGE]
> $n$ est un entier **strictement positif** : $n=0$ est exclu (champ nul), et les valeurs négatives redonnent le même mode au signe près.

### Q43
> [!INDICATION]
> Tracer $E(x) \propto \sin(n\pi x/d_x)$ pour $n = 1, 2, 3$ entre les nœuds $x=0$ et $x=d_x$.

> [!INDICATION]
> Deux analogies possibles avec d'autres domaines de la physique (ondes stationnaires) ?

#### Solution
```text
n = 1 :   0 /\ 0          -> 1 ventre   (fondamental)
n = 2 :   0 /\/\ 0        -> 2 ventres  (1re harmonique)
n = 3 :   0 /\/\/\ 0      -> 3 ventres  (2e harmonique)
          └──── d_x ────┘
```

**Analogies** : modes propres d'une **corde vibrante fixée à ses deux extrémités** (corde de Melde) ; modes propres acoustiques d'un **tuyau sonore fermé aux deux extrémités**.

### Q44
> [!INDICATION]
> Sur la figure 15 (image), compter les ventres du mode selon $x$ et selon $y$ : ce sont $m$ et $p$. Retrouver le triplet $(m,p,q)$ dans le tableau.

> [!INDICATION]
> Un mode est « possible dans le four » s'il est excité par le magnétron, c'est-à-dire si sa fréquence est à $2{,}450\ \text{GHz} \pm 50\ \text{MHz}$ près : vérifier avec le tableau.

#### Solution
La lecture de la figure 15 donne $m$ et $p$ (nombre de ventres selon $x$ et $y$) ; les triplets du tableau ont tous une fréquence entre 2,42 et 2,44 GHz, donc à moins de 50 MHz de 2,450 GHz :

$$\boxed{\text{le mode de la figure 15 est un mode propre possible du four (excité par le magnétron)}}$$

Vérification avec la relation des modes de la cavité $1/\lambda^{2} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$ : ex. (1,5,2) donne $\lambda = 12{,}3$ cm et $f = 2{,}43$ GHz, conformes au tableau.

> [!PIEGE]
> La tolérance sur la fréquence du four est $\Delta f = 50$ MHz, pas 50 GHz : tous les modes du tableau (2,42–2,44 GHz) sont dans la bande.

### Q45
> [!INDICATION]
> Le tableau de Q44 montre que plusieurs modes (2,42–2,44 GHz) coexistent : l'image thermique superpose leurs $|\vec{E}|^{2}$.

> [!INDICATION]
> À cote $z$ fixée, le motif dépend de $x$ et de $y$ (nombres $m$, $p$) : la distance nœud-ventre n'est $\lambda/2$ que pour une onde stationnaire plane 1D pure. Le chauffage est en $\langle|\vec{E}|^{2}\rangle$.

#### Solution
Il est difficile de déduire $\lambda$ de l'image thermique car le four excite **plusieurs modes simultanément** (six modes entre 2,42 et 2,44 GHz d'après le tableau) : le motif observé est une superposition bidimensionnelle de leurs $|\vec{E}|^{2}$, pas le profil 1D d'une onde stationnaire pure pour lequel la distance nœud-ventre vaut $\lambda/2$.

#### Compléments de cours — Problème 2, partie III (ondes dans une cavité)

**Équations de Maxwell dans le vide et équation de d'Alembert.** Sans charges ni courants, $\operatorname{div}\vec{E} = 0$, $\operatorname{div}\vec{B} = 0$, $\operatorname{rot}\vec{E} = -\partial\vec{B}/\partial t$, $\operatorname{rot}\vec{B} = \mu_0\varepsilon_0\partial\vec{E}/\partial t$. En combinant : $\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}$ (d'Alembert), idem pour $\vec{B}$, avec $c = 1/\sqrt{\mu_0\varepsilon_0}$.

**Ondes stationnaires entre deux plans conducteurs parfaits.** La composante tangentielle de $\vec{E}$ s'annule sur les plans métalliques ($x=0$ et $x=d_x$) : pour $\vec{E} = E_0\cos(kx-\varphi)\cos(\omega t)\vec{e_z}$, on obtient $\varphi = \pi/2$ et $k = n\pi/d_x$ ( $n \in \mathbb{N}^{*}$ ), soit $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\vec{e_z}$ : $n$ ventres, des nœuds aux parois. Analogie : corde fixée aux deux extrémités, tuyau sonore.

**Modes propres d'une cavité parallélépipédique.** En 3D, chaque composante du champ est produit de trois sinus ; les modes sont indexés par $(m,p,q) \in (\mathbb{N}^{*})^{3}$ avec :

$$\frac{1}{\lambda^{2}} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}} \qquad f = \frac{c}{\lambda}$$

Seuls les modes dont la fréquence tombe dans la bande du magnétron (2,450 GHz ± 50 MHz) sont excités : c'est pourquoi plusieurs modes coexistent dans le four, ce qui rend l'image thermique difficile à interpréter en termes de $\lambda$.

## Problème 2, partie IV — Pénétration de l'onde dans le métal (Q46–Q50)

Dernière partie : l'onde pénètre en réalité dans le métal sur une épaisseur très faible (effet de peau). Après la définition de l'ARQS (Q46), on établit la forme amortie du champ (Q47), la profondeur de peau $\delta$ (Q48), le vecteur de Poynting moyen (Q49), et le facteur d'atténuation à travers les 2 mm de paroi (Q50). **Rappel de cours** : en ARQS dans un conducteur, $\Delta\vec{E} = \mu_0\sigma\partial\vec{E}/\partial t$, d'où $k^{2} = -i\mu_0\sigma\omega$ ; avec $k = k'-ik''$ : $k' = k'' = 1/\delta$, $\delta = \sqrt{2/(\mu_0\sigma\omega)}$ ; vecteur de Poynting $\vec{R} = \vec{E}\times\vec{B}/\mu_0$, valeur moyenne $\frac{1}{2}\mathrm{Re}(\vec{E}\times\vec{B}^{*})$.

### Q46
> [!INDICATION]
> ARQS = négliger le courant de déplacement $\mu_0\varepsilon_0\partial\vec{E}/\partial t$ devant le courant de conduction $\vec{j} = \sigma\vec{E}$ dans Maxwell-Ampère. Le critère s'écrit $\omega \ll \sigma/\varepsilon_0$ : le vérifier numériquement.

#### Solution
L'ARQS consiste à négliger les temps de propagation (courant de déplacement négligeable devant $\vec{j}$). Critère : $\omega = 2\pi f \approx 1{,}5\times10^{10}\ \text{rad/s} \ll \sigma/\varepsilon_0 = 38{,}0\times10^{6}/8{,}85\times10^{-12} \approx 4{,}3\times10^{18}\ \text{rad/s}$ : **l'ARQS est largement valable**.

### Q47
> [!INDICATION]
> Poser $k = k' - ik''$ dans $\exp[i(\omega t - kx)]$ et développer : $\exp[-i(k'-ik'')x] = \exp(-k''x)\exp(-ik'x)$. Prendre la partie réelle.

#### Solution
$$\boxed{\vec{E}(M,t) = E_0\, e^{-k''x}\cos(\omega t - k'x)\,\vec{e_z}}$$

Le facteur $e^{-k''x}$ traduit l'**atténuation** ; la phase $k'x$ traduit la **propagation** (onde progressive amortie).

### Q48
> [!INDICATION]
> En ARQS, l'équation de propagation dans le métal donne $k^{2} = -i\mu_0\sigma\omega$. Développer $k^{2} = (k'-ik'')^{2}$ et identifier parties réelle et imaginaire.

> [!INDICATION]
> En déduire $k' = k'' = 1/\delta$ avec $\delta = \sqrt{2/(\mu_0\sigma\omega)}$, puis l'application numérique ($\omega = 2\pi f$).

#### Solution
$$k'^{2} - k''^{2} = 0 \qquad 2k'k'' = \mu_0\sigma\omega$$

$$\boxed{k' = k'' = \frac{1}{\delta} \quad\text{avec}\quad \delta = \sqrt{\frac{2}{\mu_0\sigma\omega}}}$$

Application numérique ( $\omega = 2\pi \times 2{,}450\times10^{9} = 1{,}54\times10^{10}\ \text{rad/s}$ ) :

$$\delta = \sqrt{\frac{2}{4\pi\times10^{-7} \times 38{,}0\times10^{6} \times 1{,}54\times10^{10}}} = \sqrt{\frac{2}{7{,}35\times10^{11}}}$$

$$\boxed{\delta \approx 1{,}6\times10^{-6}\ \text{m} \approx 1{,}6\ \mu\text{m} \qquad k' = k'' \approx 6{,}1\times10^{5}\ \text{m}^{-1}}$$

> [!PIEGE]
> Le signe dans la relation de dispersion est $k^{2} = -i\mu_0\sigma\omega$ (le $-i$ vient de la dérivée temporelle en convention $\exp(i\omega t)$).

### Q49
> [!INDICATION]
> $\vec{R} = \frac{1}{\mu_0}\vec{E}\times\vec{B}$ ; pour la valeur moyenne, ne garder que les termes en $\cos^{2}$ (moyenne 1/2), les termes en $\cos\sin$ ont une moyenne nulle. Utiliser $k' = k'' = 1/\delta$.

#### Solution
$$\vec{R}(M,t) = \frac{1}{\mu_0} E B\, \vec{u}_{prop}$$

$$\boxed{\langle\vec{R}\rangle = \frac{E_0^{2}k'}{2\mu_0\omega} e^{-2k''x}\,\vec{u}_{prop} = \frac{E_0^{2}}{2\mu_0\omega\delta} e^{-2x/\delta}\,\vec{u}_{prop}}$$

### Q50
> [!INDICATION]
> Le facteur d'atténuation à travers l'épaisseur $e = 2{,}00$ mm est $e^{-2e/\delta}$ : calculer $2e/\delta \approx 2{,}4\times10^{3}$ et utiliser les données $\exp(-10^{3}) \approx 5\times10^{-435}$, $\exp(-2\times10^{3}) \approx 3\times10^{-869}$.

> [!INDICATION]
> Comparer à la norme sanitaire ( $10{,}0\ \text{W·m}^{-2}$ à l'extérieur) et conclure sur le rôle des parois.

#### Solution
$$\frac{\langle R\rangle(e)}{\langle R\rangle(0)} = e^{-2e/\delta} = \exp\left(-\frac{4{,}00\times10^{-3}}{1{,}65\times10^{-6}}\right) = \exp(-2{,}4\times10^{3})$$

$$\boxed{e^{-2e/\delta} \approx 10^{-1053}\ \text{(atténuation quasi totale)}}$$

**Commentaire** : $e/\delta \approx 1200 \gg 1$ : les 2 mm de paroi arrêtent totalement l'onde ; la puissance surfacique extérieure est négligeable devant la norme de $10{,}0\ \text{W·m}^{-2}$. Les parois assurent seules un blindage parfait (les fuites réelles proviennent des joints de porte).

#### Compléments de cours — Problème 2, partie IV (effet de peau)

**ARQS dans un conducteur.** Si $\omega \ll \sigma/\varepsilon_0$, le courant de déplacement est négligeable : Maxwell-Ampère devient $\operatorname{rot}\vec{B} = \mu_0\sigma\vec{E}$, et l'équation de propagation du champ dans le métal s'écrit $\Delta\vec{E} = \mu_0\sigma\frac{\partial\vec{E}}{\partial t}$ (équation de diffusion). Pour une onde $\exp[i(\omega t - kx)]$, la relation de dispersion est $k^{2} = -i\mu_0\sigma\omega$.

**Profondeur de peau.** Avec $k = k' - ik''$ : $k' = k'' = 1/\delta$, $\delta = \sqrt{2/(\mu_0\sigma\omega)}$, et le champ réel vaut $\vec{E} = E_0 e^{-x/\delta}\cos(\omega t - x/\delta)\vec{e_z}$ : l'onde pénètre dans le métal en étant atténuée sur l'échelle $\delta$ (effet de peau). Ici $\delta \approx 1{,}6\ \mu$m à 2,45 GHz dans l'aluminium ( $\sigma = 38{,}0\times10^{6}\ \text{S/m}$ ).

**Vecteur de Poynting et blindage.** $\vec{R} = \frac{1}{\mu_0}\vec{E}\times\vec{B}$ ; en moyenne, $\langle\vec{R}\rangle = \frac{E_0^{2}}{2\mu_0\omega\delta}e^{-2x/\delta}\,\vec{u}_{prop}$ : la densité de puissance décroît comme $e^{-2x/\delta}$. À travers une épaisseur $e$, le facteur d'atténuation est $e^{-2e/\delta}$ : pour $e = 2{,}00$ mm et $\delta \approx 1{,}6\ \mu$m, $e^{-2e/\delta} \approx 10^{-1053}$ — le métal est un blindage parfait, très en dessous des normes sanitaires ( $10\ \text{W/m}^{2}$ ).

## Bilan

**Méthodes à retenir** :

- **Bilans sur un volume de contrôle** (Q1–Q3, Q26, Q31) : convertir tous les termes en volumes annuels (m³/an) avant de diviser par la surface ; un bilan bien posé donne directement la hauteur de baisse ou de remontée.
- **Modèle cinétique de l'interface liquide-vapeur** (Q4–Q11) : fraction 1/6 des molécules vers le bas, flux $\frac{1}{6}n_V m u$, gaz parfait $p_V = n_V k_B T$, $m/k_B = M/R$ ; à l'équilibre $j_L = \frac{p_S}{2}\sqrt{M/(3RT)}$, hors équilibre $j_T = \frac{p_S-p_V}{2}\sqrt{M/(3RT)}$.
- **Poiseuille** (Q12–Q19) : TRD sur un cylindre de fluide, $v(R)=0$ → profil parabolique ; $D_V = \frac{SR^{2}}{8\eta l}\Delta P$ ; $R_{hyd} = \frac{8\eta l}{\pi R^{4}} \propto R^{-4}$ ; validité testée par $Re = \rho Vd/\eta$ (ici $Re \sim 10^{10}$ : laminaire non applicable).
- **Énergétique des écoulements** (Q20–Q31) : premier principe ouvert $\Delta h + \Delta e_c + \Delta e_p = w_u + q$ ; Bernoulli si fluide parfait ; sinon $P_{tot} = p + \rho v^{2}/2 + \rho gz$ diminue (Darcy-Weisbach $f\frac{l}{d}\frac{\rho V^{2}}{2}$, $f$ lu sur Moody en zone rugueuse) ; turbine : bilan de $P_{tot}$ par tronçons, $P_u = D_V[\rho g\Delta Z - \frac{\rho D_V^{2}}{2S^{2}}(K+fl/d)]$, maximum à $D_{V,opt} = S\sqrt{2g\Delta Z/(3(K+fl/d))}$ avec $P_{max} = \frac{2}{3}\rho g\Delta Z D_{V,opt}$.
- **Réseau et confinement d'ondes** (Q36–Q44) : condition d'accord $a(\sin i'+\sin i) = n\lambda$, seul $n=0$ si $a \ll \lambda$ (miroir) ; Maxwell → d'Alembert ; conducteur parfait → $\vec{E}_{tangentiel} = 0$ aux parois, d'où $\varphi = \pi/2$, $k = n\pi/d_x$ ; modes de la cavité $1/\lambda^{2} = \sum \frac{m^{2}}{4d_i^{2}}$, excités si $f \approx 2{,}45\ \text{GHz} \pm 50\ \text{MHz}$.
- **Effet de peau** (Q46–Q50) : ARQS ( $\omega \ll \sigma/\varepsilon_0$ ), $k^{2} = -i\mu_0\sigma\omega$, $k' = k'' = 1/\delta$, $\delta = \sqrt{2/(\mu_0\sigma\omega)} \approx 1{,}6\ \mu$m ; $\langle\vec{R}\rangle \propto e^{-2x/\delta}$ ; atténuation $e^{-2e/\delta} \approx 10^{-1053}$ à travers 2 mm de métal.

**Pré-requis à revoir** : bilans de masse et d'énergie, gaz parfait et vapeur saturante (Clausius-Clapeyron), mécanique des fluides visqueux (Poiseuille, Reynolds, pertes de charge, Moody), thermodynamique des systèmes ouverts (Bernoulli, turbines), électromagnétisme (Maxwell, d'Alembert, ondes stationnaires, ARQS, effet de peau, Poynting).

**Questions classiques transposables à d'autres sujets** : Q2/Q26/Q31 (bilan volumique annuel), Q6–Q7 (flux cinétique à une interface), Q14–Q15 (Poiseuille par bilan de forces), Q16 (analogie résistance hydraulique/électrique), Q19 (validité du laminaire), Q21–Q23 (Bernoulli et pression totale), Q24–Q25 (Moody et Darcy-Weisbach), Q30 (optimisation $aQ - bQ^{3}$), Q36–Q37 (condition de réseau, ordres limités), Q42 (conditions aux limites d'un conducteur parfait), Q44 (modes d'une cavité), Q48 (profondeur de peau), Q50 (atténuation exponentielle).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 9, 12, 15, document 3) ont été traitées par la méthode, avec les réponses déductibles du texte (Q24 : $f \approx 10^{-2}$ ; Q37 : $a \approx 1$ mm et $n=0$ ; Q44 : mode excitable à 2,45 GHz ± 50 MHz) ; la revue détaille ces limites. Aucune valeur de figure n'a été inventée.
